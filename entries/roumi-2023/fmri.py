"""The fMRI recordings of Al Roumi et al. (2023), OpenNeuro ds004482: preprocessing, models, group tests.

The paper used SPM12 and FSL's TOPUP, which a locked Python environment cannot install. The same steps are
made here with other software (a declared deviation), each named below by its step in the claims file's
opening comment (F1, F2) and the passage of the Methods it follows ("fMRI acquisition and preprocessing",
"General linear model", "Cross-validated ROI plots and analyses").

To fit the time limit every volume is interpolated once: smoothed on its own grid, then read at the places
where the voxels of a 2.5 mm template grid fall in it, all the transforms being combined. Nothing is
written to disk. "standard" marks a choice that is not expected to change a result, "assumption" one that
could.
"""

import gzip
import io
import json
import resource
import time
import warnings

import nibabel as nib
import numpy as np
import pandas as pd
from scipy import ndimage, optimize, stats

import behaviour as bh
from abseq import fetch

DATASET, TAG = "ds004482", "1.0.0"
TR, N_SLICES = 1.81, 69  # Methods; the JSON files agree
FWHM = 5.0  # mm (Methods)
GRID = 2.5  # mm, standard: half the width of the smoothing kernel
HIGH_PASS = 1 / 0.01  # s (Methods: 0.01 Hz)
FD_LIMIT = 0.5  # mm (Methods)
SPHERES = {  # Methods, Cross-validated ROI plots and analyses; 20 mm in diameter
    "SMA": (-1, 5, 65), "R-preCG": (46, 2, 44), "L-preCG": (-47, 0, 45), "R-IPS": (36, -46, 56),
    "L-IPS": (-31, -42, 44), "R-STG": (48, -32, 3), "L-STG": (-68, -23, 5), "L-CER6": (-29, -56, -28),
    "R-CER8": (22, -68, -51),
}
ORDER = list(bh.SEQUENCES)
COMPLEXITY = np.array([bh.SEQUENCES[s][1] for s in ORDER], float)
KINDS = ["hab", "test", "dev", "hit", "std"]


# ---------------------------------------------------------------- the template grid


def template():
    """The MNI152 template of nilearn (skull-stripped) at 2 mm, its tissue maps, and the analysis grid."""
    from nilearn import datasets, image

    t1 = datasets.load_mni152_template(resolution=2)
    brain = datasets.load_mni152_brain_mask(resolution=2)
    gm = datasets.load_mni152_gm_template(resolution=2)
    wm = datasets.load_mni152_wm_template(resolution=2)
    affine = np.diag([GRID, GRID, GRID, 1.0])
    affine[:3, 3] = [-75, -110, -70]
    shape = (61, 77, 64)
    mask = image.resample_img(brain, affine, shape, interpolation="nearest", force_resample=True, copy_header=True).get_fdata() > 0
    b = brain.get_fdata() > 0
    g, w = gm.get_fdata(), wm.get_fdata()
    white = ndimage.binary_erosion(w > 0.9 * w.max(), iterations=2)
    fluid = ndimage.binary_erosion(b, iterations=6) & (g < 0.15 * g.max()) & (w < 0.15 * w.max())
    fluid = ndimage.binary_erosion(fluid)
    points = lambda m, a: np.argwhere(m) @ a[:3, :3].T + a[:3, 3]
    return {"t1": t1.get_fdata().astype("f4"), "t1_affine": t1.affine, "brain": b, "affine": affine, "shape": shape,
            "mask": mask, "xyz": points(mask, affine), "white": points(white, t1.affine), "fluid": points(fluid, t1.affine)}


def apply(affine, xyz):
    return xyz @ affine[:3, :3].T + affine[:3, 3]


def image_of(data):
    """A NIfTI file held in memory, or None when the file in the archive is cut short."""
    try:
        return nib.Nifti1Image.from_bytes(gzip.decompress(data))
    except EOFError:
        return None


# ---------------------------------------------------------------- anatomy and distortion (F1)


def find_brain(t1, affine, tpl):
    """The brain in a T1 image at 2 mm, by thresholds, erosion and the largest piece in the middle of the
    head. Settings are tried in turn until the piece has a brain's volume and, laid on the template's
    centre, its shape (standard; the notebook prints the fit of the registration that follows)."""
    head = t1 > 0.15 * np.percentile(t1, 99)
    pieces, _ = ndimage.label(head)
    at = apply(affine, np.argwhere(pieces == np.bincount(pieces.ravel())[1:].argmax() + 1))
    top = np.percentile(at[:, 2], 99.9)
    near = at[at[:, 2] > top - 120]
    middle = np.array([(near[:, 0].min() + near[:, 0].max()) / 2, (near[:, 1].min() + near[:, 1].max()) / 2, top - 72])
    grid = np.stack(np.meshgrid(*[np.arange(n) for n in t1.shape], indexing="ij"), -1)
    ball = ((grid - apply(np.linalg.inv(affine), middle[None])) ** 2).sum(-1) < 17**2
    slow = ndimage.gaussian_filter(np.where(head, t1, 0), 12) / np.maximum(ndimage.gaussian_filter(head.astype("f4"), 12), 0.1)
    flat = t1 / np.maximum(slow, 1e-3)
    flat = flat / np.median(flat[ball & head])
    best = (-1, None, None)
    for steps, low in ((2, 0.55), (2, 0.62), (3, 0.55), (3, 0.62), (4, 0.55), (4, 0.62), (5, 0.62)):
        core = ndimage.binary_erosion((flat > low) & (flat < 1.45), iterations=steps)
        pieces, _ = ndimage.label(core)
        size = np.bincount(pieces[ball].ravel(), minlength=2)
        size[0] = 0
        brain = ndimage.binary_dilation(pieces == size.argmax(), iterations=steps + 1) & (flat < 1.45) if size.any() else core
        brain = ndimage.binary_fill_holes(ndimage.binary_closing(brain, iterations=3))
        volume = brain.sum() * 8 / 1000
        if volume < 500:
            continue
        start = np.eye(4)
        centre = lambda m, a: apply(a, np.array(ndimage.center_of_mass(m))[None])[0]
        start[:3, 3] = centre(brain, affine) - centre(tpl["brain"], tpl["t1_affine"])
        r = np.corrcoef(tpl["t1"].ravel(), carry(np.where(brain, flat, 0), affine, start, tpl).ravel())[0, 1]
        r -= 0 if 850 < volume < 1600 else 0.1
        if r > best[0]:
            best = (r, brain, start)
        if r > 0.72:
            break
    return best[1], best[2], flat.astype("f4")


def carry(image, affine, transform, tpl, order=1):
    """An image read at the template's 2 mm voxels through an affine transform from template to image."""
    m = np.linalg.inv(affine) @ transform @ tpl["t1_affine"]
    return ndimage.affine_transform(image.astype("f4"), m[:3, :3], m[:3, 3], tpl["t1"].shape, order=order)


def normalise(t1_image, tpl):
    """The place in the T1 image of every voxel of the template at 2 mm (F1, MNI normalisation).

    dipy's affine registration by mutual information, then its symmetric diffeomorphic registration by
    local correlation, in place of SPM12's unified segmentation. Returns also the brain at 2 mm with its
    affine matrix, and the correlation with the template before and after the second step.
    """
    from dipy.align.imaffine import AffineRegistration, MutualInformationMetric
    from dipy.align.imwarp import SymmetricDiffeomorphicRegistration
    from dipy.align.metrics import CCMetric
    from dipy.align.transforms import AffineTransform3D, RigidTransform3D

    full = nib.as_closest_canonical(t1_image)
    t1 = ndimage.zoom(ndimage.gaussian_filter(full.get_fdata().astype("f4"), 1.0), 0.5, order=1, grid_mode=True, mode="nearest")
    affine = full.affine @ np.diag([2, 2, 2, 1.0])
    affine[:3, 3] = apply(full.affine, np.full((1, 3), 0.5))[0]
    brain, start, flat = find_brain(t1, affine, tpl)
    static, a = tpl["t1"], tpl["t1_affine"]
    for kind, steps in ((RigidTransform3D(), [60, 20]), (AffineTransform3D(), [60, 30])):
        reg = AffineRegistration(metric=MutualInformationMetric(nbins=32), level_iters=steps, sigmas=[3, 1.5], factors=[4, 2], verbosity=0)
        start = reg.optimize(static, np.where(brain, flat, 0).astype("f4"), kind, None, static_grid2world=a, moving_grid2world=affine, starting_affine=start).affine
    # the template's own mask, one voxel wider, gives back the gyri that the thresholds cut
    wide = ndimage.binary_dilation(tpl["brain"])
    moved = np.where(wide, np.clip(carry(flat, affine, start, tpl), 0, 1.45), 0).astype("f4")
    warp = SymmetricDiffeomorphicRegistration(CCMetric(3, sigma_diff=2.0, radius=3), level_iters=[40, 30, 10])
    warp.verbosity = 0
    mapping = warp.optimize((static / static.max()).astype("f4"), moved / 1.45, static_grid2world=a, moving_grid2world=a)
    axes = np.meshgrid(*[np.arange(n, dtype="f4") for n in static.shape], indexing="ij")
    moving = np.stack([mapping.transform(g) for g in axes], -1)  # voxels of `moved`
    where = apply(start @ a, moving.reshape(-1, 3)).reshape(moving.shape)
    inside = tpl["brain"]
    r = [float(np.corrcoef(static[inside], v[inside])[0, 1]) for v in (moved, mapping.transform(moved))]
    m = np.linalg.inv(a) @ np.linalg.inv(start) @ affine
    mine = ndimage.affine_transform(wide.astype("f4"), m[:3, :3], m[:3, 3], t1.shape, order=1) > 0.5
    return where, np.where(mine, np.minimum(flat, 1.45), 0).astype("f4"), affine, r


def distortion(up, down, blurs=(3.0, 1.5, 0.7), penalty=0.005):
    """Displacement along the phase-encoding axis (voxels) that brings two images with opposite phase
    encoding together (F1, in place of TOPUP): `up` read at y + d matches `down` read at y - d, each
    multiplied by the stretch of the axis, so that signal is kept.

    The squared difference and the squared slope of the displacement are minimised together (L-BFGS) at
    half resolution, from blurred to sharp images. The weight of the slope is a standard choice.
    """
    half = lambda v: v[:, :, : v.shape[2] // 2 * 2].reshape(v.shape[0] // 2, 2, v.shape[1] // 2, 2, -1, 2).mean((1, 3, 5))
    a0, b0 = half(up), half(down)
    scale = np.percentile(a0, 98)
    x, y, z = np.meshgrid(*[np.arange(n, dtype="f4") for n in a0.shape], indexing="ij")
    read = lambda v, at: ndimage.map_coordinates(v, np.stack([x, at, z]), order=1, mode="nearest")
    slope = lambda v: np.diff(v, axis=1, append=v[:, -1:])

    def back(v):  # the transpose of `slope`
        w = v.copy()
        w[:, -1] = 0
        return np.concatenate([-w[:, :1], w[:, :-1] - w[:, 1:]], 1)

    d = np.zeros(a0.shape)
    for blur in blurs:
        a, b = ndimage.gaussian_filter(a0 / scale, blur), ndimage.gaussian_filter(b0 / scale, blur)
        ga, gb = np.gradient(a, axis=1), np.gradient(b, axis=1)

        def cost(flat):
            d = flat.reshape(a.shape)
            s = slope(d)
            p, q = read(a, y + d), read(b, y - d)
            r = p * (1 + s) - q * (1 - s)
            g = r * (read(ga, y + d) * (1 + s) + read(gb, y - d) * (1 - s)) + back(r * (p + q))
            total = (r**2).sum() / 2
            for axis in range(3):
                e = np.diff(d, axis=axis)
                total += penalty * (e**2).sum() / 2
                pad = [(0, 0)] * 3
                pad[axis] = (1, 1)
                g = g - penalty * np.diff(np.pad(e, pad), axis=axis)
            return float(total), g.ravel().astype(float)

        d = optimize.minimize(cost, d.ravel(), jac=True, method="L-BFGS-B", options={"maxiter": 60}).x.reshape(a.shape)
    ijk = np.stack(np.meshgrid(*[np.arange(n) for n in up.shape], indexing="ij"))
    full = 2 * ndimage.map_coordinates(d, ijk / 2 - 0.25, order=1, mode="nearest").astype("f4")
    move = np.stack([0 * full, full, 0 * full])
    s = np.gradient(full, axis=1)
    p = ndimage.map_coordinates(up, ijk + move, order=1, mode="nearest") * (1 + s)
    q = ndimage.map_coordinates(down, ijk - move, order=1, mode="nearest") * (1 - s)
    r = lambda u, v: float(np.corrcoef(u.ravel(), v.ravel())[0, 1])
    return full, r(up, down), r(p, q)


def coregister(t1, t1_affine, epi, epi_affine):
    """Rigid transform from the anatomy to the functional image by mutual information (F1)."""
    from dipy.align.imaffine import AffineRegistration, MutualInformationMetric
    from dipy.align.transforms import RigidTransform3D

    reg = AffineRegistration(metric=MutualInformationMetric(nbins=32), level_iters=[60, 30], sigmas=[3, 1.5], factors=[4, 2], verbosity=0)
    return reg.optimize(epi.astype("f4"), t1.astype("f4"), RigidTransform3D(), None, static_grid2world=epi_affine, moving_grid2world=t1_affine, starting_affine=np.eye(4)).affine


# ---------------------------------------------------------------- the runs (F1)


def volumes(packed):
    """The volumes of a packed 4D file, one at a time (x, y, z).

    Some files are cut short in the archive (cell finding-files-cut-short): their complete volumes are read.
    """
    stream = gzip.GzipFile(fileobj=io.BytesIO(packed))
    head = nib.Nifti1Header.from_fileobj(stream)
    stream.read(int(head["vox_offset"]) - stream.tell())
    shape, kind = head.get_data_shape(), head.get_data_dtype()
    size = int(np.prod(shape[:3])) * kind.itemsize
    for _ in range(shape[3]):
        try:
            data = stream.read(size)
        except EOFError:
            return
        yield np.frombuffer(data, kind).reshape(shape[:3], order="F").astype("f4")


def first_volumes(packed, n=8):
    """The mean of the first volumes, or None when the file holds fewer."""
    out = [v for v, _ in zip(volumes(packed), range(n))]
    return np.ascontiguousarray(np.mean(out, 0)) if len(out) == n else None


def rigid(p):
    """Rotations (rad) and translations (voxels) as an affine matrix."""
    from scipy.spatial.transform import Rotation

    out = np.eye(4)
    out[:3, :3] = Rotation.from_euler("xyz", p[3:]).as_matrix()
    out[:3, 3] = p[:3]
    return out


def shrink(v):
    """Half resolution, then a light smoothing: the images on which motion is estimated (standard)."""
    v = v[:, :, : v.shape[2] // 2 * 2].reshape(v.shape[0] // 2, 2, v.shape[1] // 2, 2, -1, 2).mean((1, 3, 5))
    return ndimage.gaussian_filter(v, 0.8)


class Realign:
    """Rigid motion of each volume against a reference, by Gauss-Newton on the brain's points (F1)."""

    def __init__(self, reference):
        r = shrink(reference)
        strong = r > 0.4 * np.percentile(r, 95)
        self.centre = np.argwhere(strong).mean(0)
        at = np.argwhere(strong)[::3]
        self.points, self.values = at - self.centre, r[tuple(at.T)]
        g = np.stack([q[tuple(at.T)] for q in np.gradient(r)], 1)
        self.jac = np.c_[g, np.cross(self.points, g), self.values]
        self.solve = np.linalg.pinv(self.jac)
        self.now = np.eye(4)

    def __call__(self, v):
        """The matrix that takes a point of the reference (voxels of the full grid) to this volume."""
        s = shrink(v)
        m = self.now
        for _ in range(8):
            y = ndimage.map_coordinates(s, (apply(m, self.points) + self.centre).T, order=1, mode="nearest")
            p = self.solve @ (y - self.values)
            m = m @ np.linalg.inv(rigid(p[:6]))
            if np.abs(p[:3]).max() < 0.002 and np.abs(p[3:6]).max() < 1e-4:
                break
        self.now = m
        # from half-resolution voxels about the centre to voxels of the full grid
        half = np.diag([0.5, 0.5, 0.5, 1.0])
        half[:3, 3] = -0.25 - self.centre
        return np.linalg.inv(half) @ m @ half


def read_run(packed, slice_time, where, extra, realign, voxel):
    """One run at the template's voxels (time x voxels), unsmoothed at the points of `extra`, and the motion.

    Slice timing (F1, first slice as reference) is a linear interpolation between a volume and the one
    before it. `where` and `extra` are places in the reference volume, distortion included.
    """
    late = (np.asarray(slice_time) / TR).astype("f4")[None, None]
    out, raw, moves, last = [], [], [], None
    for v in volumes(packed):
        v = np.ascontiguousarray(v)
        now = v if last is None else (1 - late) * v + late * last
        last = v
        m = realign(now)
        smooth = ndimage.gaussian_filter(now, FWHM / 2.3548 / np.asarray(voxel), truncate=3)
        out.append(ndimage.map_coordinates(smooth, apply(m, where).T, order=1, mode="nearest"))
        raw.append(ndimage.map_coordinates(now, apply(m, extra).T, order=1, mode="nearest"))
        c = 2 * realign.centre + 0.5
        moves.append(np.r_[(apply(m, c[None])[0] - c) * voxel, _angles(m)])
    return np.array(out, "f4"), np.array(raw, "f4"), np.array(moves)


def motion(packed):
    """The motion of a recording against its own first volumes (mm, rad), without reading its values."""
    voxel = np.linalg.norm(nib.Nifti1Header.from_fileobj(gzip.GzipFile(fileobj=io.BytesIO(packed))).get_best_affine()[:3, :3], axis=0)
    realign = Realign(first_volumes(packed))
    c = 2 * realign.centre + 0.5
    out = []
    for v in volumes(packed):
        m = realign(np.ascontiguousarray(v))
        out.append(np.r_[(apply(m, c[None])[0] - c) * voxel, _angles(m)])
    return np.array(out)


def _angles(m):
    from scipy.spatial.transform import Rotation

    return Rotation.from_matrix(m[:3, :3]).as_euler("xyz")


# ---------------------------------------------------------------- first-level models (F2)


def hrf(t):
    """SPM's canonical response, with area 1 (F2)."""
    h = stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6
    return h


def regressor(onsets, n, dt=0.05):
    """Events convolved with the canonical response, at the time of the first slice of each volume."""
    if not len(onsets):
        return np.zeros(n)
    fine = np.zeros(int(n * TR / dt) + 800)
    onsets = np.asarray(onsets)
    np.add.at(fine, np.round(onsets[onsets < n * TR] / dt).astype(int), 1.0)
    k = np.arange(0, 32, dt)
    h = hrf(k)
    x = np.convolve(fine, h / (h.sum() * dt))[: len(fine)]
    return x[np.round(np.arange(n) * TR / dt).astype(int)]


def cosines(n):
    """SPM's high-pass set for a cut-off of 100 s, with the constant."""
    k = int(2 * n * TR / HIGH_PASS + 1)
    t = np.arange(n)
    return np.column_stack([np.cos(np.pi * i * (2 * t + 1) / (2 * n)) for i in range(k)])


def nuisance(raw, n_white, moves):
    """Six motion regressors, aCompCor (mean and five components in white matter and in fluid), and one
    regressor for each volume with a framewise displacement above 0.5 mm (Methods; Power et al., 2012)."""
    c = cosines(len(raw))
    parts = []
    for v in (raw[:, :n_white], raw[:, n_white:]):
        parts.append(v.mean(1, keepdims=True))
        r = v - c @ (np.linalg.pinv(c) @ v)
        r = r / np.maximum(r.std(0), 1e-6)
        parts.append(np.linalg.svd(r, full_matrices=False)[0][:, :5])
    step = np.abs(np.diff(moves, axis=0))
    fd = np.r_[0, step[:, :3].sum(1) + 50 * step[:, 3:].sum(1)]
    spikes = np.eye(len(raw))[:, fd > FD_LIMIT]
    x = np.column_stack([moves, *parts])
    return np.column_stack([(x - x.mean(0)) / x.std(0), spikes]), fd


def fit(y, x, n_keep, extra):
    """Least squares after whitening by one first-order autoregressive coefficient for the brain (as SPM's
    pooled estimate): the first `n_keep` coefficients (regressors that are all zero give nan)."""
    full = np.column_stack([x, extra])
    used = np.abs(full).sum(0) > 0
    d = full[:, used]
    r = y - d @ (np.linalg.pinv(d) @ y)
    rho = float((r[1:] * r[:-1]).sum() / (r**2).sum())
    whiten = lambda v: np.r_[v[:1] * np.sqrt(1 - rho**2), v[1:] - rho * v[:-1]]
    b = np.linalg.pinv(whiten(d)) @ whiten(y)
    out = np.full((full.shape[1], y.shape[1]), np.nan, "f4")
    out[used] = b
    return out[:n_keep], rho


def designs(table, trials, n):
    """The regressors of each mini-session of a run under the three models.

    main: items of the habituation phase, items of the test phase, deviant items (Methods, General linear
    model). hit: the same, with the deviants that were detected only. std: items of test trials without a
    deviant, items of those with one, deviant items (the second reading of fig3s1-standard-trials-network).
    """
    stim = table[table.event_type == "Stimulus"].sort_values("onset")
    found = {(r.mini, r.trial): r.hit for r in trials.itertuples()}
    out = []
    for mini, m in stim.groupby("semirun"):
        code = m.Presented_sequence[m.Position_Violation == 0].iloc[0]
        items = lambda q: (q.onset.to_numpy()[:, None] + 0.25 * np.arange(16)).ravel()
        hab, test = m[m.trialnum <= 10], m[m.trialnum > 10]
        dev = test[test.Position_Violation > 0]
        at = dev.onset.to_numpy() + 0.25 * (dev.Position_Violation.to_numpy() - 1)
        hit = np.array([found[int(mini), int(k)] == 1 for k in dev.trialnum], bool)
        out.append({"seq": ORDER.index(bh.name_of(code)), "first": int(code[0]), "onsets": m.groupby("block").onset.min().to_numpy(),
                    "end": float(m.onset.max() + 4), "hab": regressor(items(hab), n), "test": regressor(items(test), n), "dev": regressor(at, n),
                    "hit": regressor(at[hit], n), "std": regressor(items(test[test.Position_Violation == 0]), n),
                    "other": regressor(items(dev), n), "n_hit": int(hit.sum()), "n_dev": len(dev)})
    return out


LOCALIZER = {"math": ["Audio_Computation", "Video_Computation"], "sentence": ["Audio Sentences", "Video_Sentences"],
             "control": ["Rotated_Audio", "False_Font_Video"], "click": ["Right_Audio_Click", "Left_Audio_Click", "Right_Video_Click", "Left_Video_Click"]}


def prepare(subject, files, tpl):
    """Everything that is estimated once: the anatomy's normalisation, the distortion, the coregistration.

    Returns the places of the grid's voxels and of the tissue points in the first volumes of run 1,
    which are the reference of all recordings. (Run 1, or the first run with volumes.)
    """
    t0, log = time.time(), {"participant": subject}
    get = lambda part: fetch(files[f"{subject}/{part}"])
    t1 = image_of(get(f"anat/{subject}_T1w.nii.gz"))
    where, head, head_affine, (log["t1_r_affine"], log["t1_r_warped"]) = normalise(t1, tpl)
    log["anat_s"] = time.time() - t0
    inv = np.linalg.inv(tpl["t1_affine"])
    place = lambda xyz: np.stack([ndimage.map_coordinates(where[..., k], apply(inv, xyz).T, order=1, mode="nearest") for k in range(3)], 1)
    maps = {q: image_of(get(f"fmap/{subject}_dir-{q}_epi.nii.gz")) for q in ("ap", "pa")}
    for run in range(1, 6):  # the first run that has volumes (run 1, but for sub-11)
        packed = get(f"func/{subject}_task-abseq_run-{run:02d}_bold.nii.gz")
        reference = first_volumes(packed)
        if reference is not None:
            break
    affine = nib.Nifti1Header.from_fileobj(gzip.GzipFile(fileobj=io.BytesIO(packed))).get_best_affine()
    # the field map's displacement at the voxels of the recordings, which share its scanner space
    ijk = np.stack(np.meshgrid(*[np.arange(n) for n in reference.shape], indexing="ij"), -1).reshape(-1, 3)
    if maps["ap"] is None or maps["pa"] is None:  # cut short in the archive: no correction
        shift, log["fmap_r_before"], log["fmap_r_after"] = np.zeros(reference.shape, "f4"), np.nan, np.nan
    else:
        # the recordings have the phase encoding of the file named "ap" (JSON files: both "j")
        mean = {q: (m.get_fdata().mean(3) if m.ndim == 4 else m.get_fdata()).astype("f4") for q, m in maps.items()}
        for q in maps:  # a recording is distorted like the field map with the same phase encoding
            at = apply(np.linalg.inv(maps[q].affine) @ affine, ijk).T
            log[f"ref_r_dir-{q}"] = float(np.corrcoef(ndimage.map_coordinates(mean[q], at, order=1), reference.ravel())[0, 1])
        shift, log["fmap_r_before"], log["fmap_r_after"] = distortion(mean["ap"], mean["pa"])
        back = np.linalg.inv(maps["ap"].affine) @ affine
        shift = ndimage.map_coordinates(shift, apply(back, ijk).T, order=1, mode="nearest").reshape(reference.shape)
    move = np.c_[np.zeros(len(ijk)), shift.ravel(), np.zeros(len(ijk))]
    fixed = ndimage.map_coordinates(reference, (ijk + move).T, order=1).reshape(reference.shape)
    to_t1 = coregister(head, head_affine, fixed, affine)

    def in_reference(xyz, shifted=True):
        q = apply(np.linalg.inv(affine) @ np.linalg.inv(to_t1), xyz)
        if shifted:
            q[:, 1] += ndimage.map_coordinates(shift, q.T, order=1, mode="nearest")
        return q

    grid = in_reference(place(tpl["xyz"]))
    log["shift_mm"] = float(np.percentile(np.abs(shift[reference > reference.mean()]), 95) * abs(affine[1, 1]))
    log["outside"] = float(((grid < 0) | (grid > np.array(reference.shape) - 1)).any(1).mean())
    # how alike the functional image and the template are, with and without the distortion's correction
    seen = [ndimage.map_coordinates(reference, in_reference(place(tpl["xyz"]), k).T, order=1) for k in (False, True)]
    white = ndimage.map_coordinates(tpl["t1"], apply(inv, tpl["xyz"]).T, order=1)
    log["epi_r"], log["epi_r_unwarped"] = [float(np.corrcoef(v, white)[0, 1]) for v in seen]
    log["prepare_s"] = time.time() - t0
    return {"grid": grid, "tissue": in_reference(place(np.r_[tpl["white"], tpl["fluid"]])), "reference": reference,
            "voxel": np.linalg.norm(affine[:3, :3], axis=0), "log": log, "first": (run, packed)}


def reduce_participant(args):
    """One participant's coefficient maps on the template grid, and the time courses in the nine spheres."""
    from threadpoolctl import threadpool_limits

    subject, files, tpl, trials = args[:4]
    runs = args[4] if len(args) > 4 else range(1, 6)
    t0 = time.time()
    with threadpool_limits(1), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return recordings(subject, files, tpl, trials, prepare(subject, files, tpl), runs, t0)


def recordings(subject, files, tpl, trials, ready, runs, t0):
    get = lambda part: fetch(files[f"{subject}/{part}"])
    log, (first, packed), realign = ready["log"], ready.pop("first"), Realign(ready["reference"])
    n_white = len(tpl["white"])

    def load(task, run, packed=None):
        name = f"func/{subject}_task-{task}_run-{run:02d}"
        timing = json.loads(get(name + "_bold.json").decode("utf-8-sig"))["SliceTiming"]
        y, raw, moves = read_run(packed or get(name + "_bold.nii.gz"), timing, ready["grid"], ready["tissue"], realign, ready["voxel"])
        if len(y) < 85:  # shorter than one mini-session of 160 s: cut short in the archive
            return None
        x, fd = nuisance(raw, n_white, moves)
        return y * (100 / y.mean()), x, moves, fd  # SPM's grand mean scaling

    betas = {k: np.full((4 * len(runs), len(tpl["xyz"])), np.nan, "f4") for k in KINDS}
    info, courses, moves_all, fds, rhos = [], [], [], [], []
    spheres = np.unique(np.concatenate([sphere(tpl["xyz"], c) for c in SPHERES.values()]))
    mine = lambda t, run: t[(t.subject == subject) & (t.session == run)]
    models = {"main": ("hab", "test", "dev"), "hit": ("hab", "test", "hit"), "std": ("hab", "std", "other", "dev")}
    log["runs_read"] = 0
    for run in runs:
        if run < first:
            continue
        got = load("abseq", run, packed if run == first else None)
        packed = None
        if got is None:
            continue
        y, x, moves, fd = got
        log["runs_read"] += 1
        noise = np.column_stack([x, cosines(len(y))])
        d = designs(mine(trials["events"], run), mine(trials["scored"], run), len(y))
        for model, columns in models.items():
            design = np.column_stack([q[c] for q in d for c in columns])
            b, rho = fit(y, design, design.shape[1], noise)
            for c in KINDS:
                if c in columns and (model == "main" or c == model):
                    for j in range(len(d)):
                        if d[j]["end"] > len(y) * TR:
                            continue  # the recording stops before the end of this mini-session
                        betas[c][len(info) + j] = b[len(columns) * j + columns.index(c)]
        part = y[:, spheres]
        courses.append((part - x @ (np.linalg.pinv(noise) @ part)[: x.shape[1]]).astype("f4"))
        info += [{"run": run, **{k: q[k] for k in ("seq", "first", "onsets", "end", "n_hit", "n_dev")}} for q in d]
        moves_all.append(moves), fds.append(fd), rhos.append(rho)
    # the localizer: mental calculation, sentences, their controls, button presses
    y, x, moves, _ = load("loca", 1)
    t = pd.read_csv(io.BytesIO(get(f"func/{subject}_task-loca_run-01_events.tsv")), sep="\t", encoding="utf-8-sig")
    design = np.column_stack([regressor(t.onset[t.event_type == e], len(y)) for v in LOCALIZER.values() for e in v])
    b, _ = fit(y, design, design.shape[1], np.column_stack([x, cosines(len(y))]))
    math, sentence, control = b[:2].mean(0), b[2:4].mean(0), b[4:6].mean(0)
    log |= {"translation_mm": float(np.mean([np.linalg.norm(m[:, :3] - m[:, :3].mean(0), axis=1).mean() for m in moves_all])),
            "translation_range_mm": float(np.max([np.ptp(m[:, :3], axis=0).max() for m in moves_all])),
            "outliers_%": 100 * float(np.mean(np.concatenate(fds) > FD_LIMIT)), "rho": float(np.mean(rhos)),
            "volumes": sum(len(m) for m in moves_all), "s": time.time() - t0, "GB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6}
    return {"subject": subject, "log": log, "betas": betas, "info": info, "courses": courses, "spheres": spheres,
            "math": math - sentence, "language": sentence - control, "moves": moves_all}


def sphere(xyz, centre, radius=10.0):
    return np.where(((xyz - np.asarray(centre, float)) ** 2).sum(1) <= radius**2)[0]
