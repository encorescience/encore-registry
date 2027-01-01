"""From the raw images of ds002608 to regional time series, after the Methods of Spisak et al. (2020).

The paper used FSL (bet, fast, flirt BBR, mcflirt), AFNI (despike, bandpass) and ANTs. FSL and AFNI cannot be pinned
in a Python lock file, so each of their steps is replaced by a Python equivalent, named in the function that does it.
"Methods" is the paper's section fMRI preprocessing; "PUMI" is the authors' library, spisakt/PUMI at commit bea2969,
followed where the Methods are silent (thresholds of the tissue masks, order of the steps).
"""

import gzip
import io
import json
import os
import urllib.request

# The arithmetic of OpenBLAS and numpy depends on the processor, and the registrations amplify differences in the last
# digit. Both are held to what every x86-64 processor with AVX2 has. This works only if it is set before numpy loads.
os.environ.setdefault("OPENBLAS_CORETYPE", "Haswell")
os.environ.setdefault("NPY_DISABLE_CPU_FEATURES", "AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR")

import nibabel as nib
import numpy as np
from scipy import linalg, ndimage, optimize

from rpn import REPO, fetch

SEEDS = (1, 1001, 2001, 3001, 4001)  # of ANTs; the first, a standard choice, decides the outcomes

DATASET, TAG = "ds002608", "1.0.2"  # doi:10.18112/openneuro.ds002608.v1.0.2
TR = 2.5  # s (Table 4 and the image headers)
BAND = (0.008, 0.08)  # Hz (Methods)
SYN_ITERATIONS = (40, 20, 10)  # at 8, 4 and 2 mm; the paper gives none
N_COMPCOR = 6  # Methods; the code takes 5, a variant
SLOPE_MM = 2.0  # mm on either side of the white-matter surface, FLIRT's BBR default


def list_files():
    """Files of the pinned snapshot: name, size, id and versioned address."""
    q = f'{{ snapshot(datasetId: "{DATASET}", tag: "{TAG}") {{ files(recursive: true) {{ filename size annexed id urls }} }} }}'
    req = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                                 {"content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return {f["filename"]: f for f in json.load(r)["data"]["snapshot"]["files"]}


def open_nifti(url):
    """A NIfTI image read into memory, in the closest canonical (RAS) orientation."""
    b = fetch(url)
    b = gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b
    return nib.as_closest_canonical(nib.Nifti1Image.from_bytes(b))


def standard_images():
    """The MNI152 template, brain, ventricle mask and MIST parcellation kept in the authors' repository."""
    p = dict(head="data/standard/MNI152_T1_2mm.nii.gz", brain="data/standard/MNI152_T1_2mm_brain.nii.gz",
             ventricles="data/standard/MNI152_T1_2mm_VentricleMask.nii.gz",
             atlas="data/atlas/MIST/Parcellations/MIST_122.nii.gz")
    return {k: open_nifti(REPO + v) for k, v in p.items()}


# ------------------------------------------------------------------ geometry

def to_ants(data, affine):
    """An ANTs image (which counts in LPS) from an array and a RAS affine."""
    import ants

    a = np.diag([-1, -1, 1, 1]) @ affine
    sp = np.linalg.norm(a[:3, :3], axis=0)
    return ants.from_numpy(np.ascontiguousarray(data, np.float32), origin=a[:3, 3].tolist(), spacing=sp.tolist(),
                           direction=a[:3, :3] / sp)


def points(affine, ijk):
    return ijk @ affine[:3, :3].T + affine[:3, 3]


def grid(shape):
    return np.stack(np.meshgrid(*map(np.arange, shape), indexing="ij"), -1).reshape(-1, 3).astype(float)


def rigid(p, centre):
    """Matrix of a rigid motion: rotations p[:3] (rad) about `centre`, then translations p[3:] (mm)."""
    (sx, sy, sz), (cx, cy, cz) = np.sin(p[:3]), np.cos(p[:3])
    r = (np.array([[1, 0, 0], [0, cx, sx], [0, -sx, cx]]) @ np.array([[cy, 0, -sy], [0, 1, 0], [sy, 0, cy]])
         @ np.array([[cz, sz, 0], [-sz, cz, 0], [0, 0, 1]]))
    m = np.eye(4)
    m[:3, :3], m[:3, 3] = r, centre + p[3:] - r @ centre
    return m


# ------------------------------------------------------------------ anatomical image

def _upsample(bias, img):
    """The bias field of the 2 mm image on the grid of the full one, 1 where it is not defined."""
    import ants

    b = ants.resample_image_to_target(bias, img, interp_type="linear")
    v = b.numpy()
    return b.new_image_like(np.where((v > 0.2) & (v < 5), v, 1).astype(np.float32))


def _box(mask, margin=5):
    """Slices around the non-zero voxels of an image, `margin` voxels wider."""
    at = np.argwhere(mask.numpy() > 0)
    return tuple(slice(max(a - margin, 0), b + margin + 1) for a, b in zip(at.min(0), at.max(0)))


def set_seed(seed):
    """Seed of the voxel sampling in ANTs' linear stages; antsRegistration reads this variable at each call."""
    os.environ["ANTS_RANDOM_SEED"] = str(seed)


def segment(t1, std, seed):
    """Brain extraction and tissue segmentation of the T1.

    In place of bet, the template's brain mask is carried to the T1 by a first ANTs registration of the whole heads.
    In place of fast, ANTs Atropos with three k-means classes and a Markov prior on the N4-corrected brain."""
    import ants

    ref = {k: to_ants(v.get_fdata(dtype=np.float32), v.affine) for k, v in std.items()}
    img = to_ants(t1.get_fdata(dtype=np.float32), t1.affine)
    low = ants.resample_image(img, (2, 2, 2), use_voxels=False, interp_type=0)
    set_seed(seed)
    lin = ants.registration(ref["head"], low, "Affine")["fwdtransforms"][0]
    first = ants.registration(ref["head"], low, "SyNOnly", initial_transform=lin, reg_iterations=(40, 20, 0))
    whole = ants.threshold_image(ref["brain"], 1, None)
    small, mask = (ants.apply_transforms(i, whole, first["invtransforms"], interpolator="nearestNeighbor") for i in (low, img))
    bias = ants.n4_bias_field_correction(low, mask=small, shrink_factor=4, return_bias_field=True,
                                         convergence=dict(iters=[20] * 3, tol=1e-4))
    n4 = img / _upsample(bias, img)
    # bright vessels would otherwise take one of the three classes in some participants
    v = n4.numpy()
    lo, hi = np.percentile(v[mask.numpy() > 0], [0.5, 98.5])
    n4 = n4.new_image_like(np.clip(v, lo, hi)) * mask
    box = _box(mask)  # the same segmentation without the empty space around the brain
    seg = ants.atropos(a=n4[box], x=mask[box], i="kmeans[3]", m="[0.1,1x1x1]", c="[5,0]", r=0)  # r=0: a fixed seed
    part = [q.numpy() for q in seg["probabilityimages"]]
    tissue = np.zeros((3, *mask.shape), np.float32)
    for v, q in zip(tissue, sorted(part, key=lambda q: (n4[box].numpy() * q).sum() / q.sum())):
        v[box] = q
    return dict(affine=t1.affine, brain=n4.numpy(), mask=mask.numpy() > 0, csf=tissue[0], gm=tissue[1], wm=tissue[2],
                images=(ref, img, low, low / bias * small), linear=lin)


def normalise(an, seed, again=True):
    """The MIST parcels and ventricles in the space of the T1, by ANTs (rigid, affine, SyN) as in the paper.

    At 2 mm where the paper used the 1 mm template. With `again` the linear stage is run anew with this seed."""
    import ants

    ref, img, low, brain = an["images"]
    set_seed(seed)
    lin = ants.registration(ref["head"], low, "Affine")["fwdtransforms"][0] if again else an["linear"]
    fixed = ref["brain"][_box(ref["brain"])]
    reg = ants.registration(fixed, brain, "SyNOnly", initial_transform=lin, reg_iterations=SYN_ITERATIONS)
    back = lambda im: ants.apply_transforms(img, im, reg["invtransforms"], interpolator="nearestNeighbor").numpy()
    m, w = fixed.numpy(), reg["warpedmovout"].numpy()
    both = (m > 0) | (w > 0)
    return {**an, "atlas": np.rint(back(ref["atlas"])).astype(np.int16), "ventricles": back(ref["ventricles"]) > 0.5,
            "mni_r": np.corrcoef(m[both], w[both])[0, 1]}


# ------------------------------------------------------------------ functional series

def realign(data, affine, iters=12):
    """Six-parameter realignment to the middle volume, in place of mcflirt's resampling and motion estimates.

    Gauss-Newton least squares on in-brain voxels with one intensity factor, cubic-spline interpolation. Returns
    the resampled series and the parameters: rotations (rad) about the centre of the grid, translations (mm)."""
    nt, shape = data.shape[3], data.shape[:3]
    ref = data[..., nt // 2].astype(np.float32)
    ijk = grid(shape)
    inv = np.linalg.inv(affine)
    centre = points(affine, (np.array(shape) - 1) / 2)
    smooth = ndimage.gaussian_filter(ref, 1)
    inside = ndimage.binary_dilation(smooth > 0.3 * np.percentile(smooth, 98))
    edge = np.zeros(shape, bool)
    edge[2:-2, 2:-2, 1:-1] = True
    use = np.flatnonzero((inside & edge).ravel())
    xyz = points(affine, ijk[use])
    g = np.stack(np.gradient(ref), -1).reshape(-1, 3)[use]
    g = g @ inv[:3, :3]  # per mm
    eps, base = 1e-4, rigid(np.zeros(6), centre)
    jac = []
    for k in range(6):
        p = np.zeros(6)
        p[k] = eps
        jac.append((g * ((points(rigid(p, centre), xyz) - points(base, xyz)) / eps)).sum(1))
    r0 = ref.ravel()[use]
    J = np.column_stack(jac + [r0])
    solve = np.linalg.pinv(J)
    pars, out = np.zeros((nt, 6)), np.zeros_like(data, dtype=np.float32)
    last = np.zeros(6)

    def sample(coef, m, pts):
        return ndimage.map_coordinates(coef, points(inv @ m, pts).T, order=3, prefilter=False, mode="nearest")

    keep = np.flatnonzero(ndimage.binary_dilation(inside, iterations=3).ravel())
    all_xyz = points(affine, ijk[keep])
    for run in (range(nt // 2, nt), range(nt // 2 - 1, -1, -1)):
        last = np.zeros(6)
        for t in run:
            coef = ndimage.spline_filter(data[..., t].astype(np.float64), 3, mode="nearest").astype(np.float32)
            m, scale = rigid(last, centre), 1.0
            for _ in range(iters):
                d = solve @ (sample(coef, m, xyz) * scale - r0)
                m = m @ np.linalg.inv(rigid(d[:6], centre))
                scale *= 1 - d[6]
                if np.abs(d[:3]).max() < 3e-5 and np.abs(d[3:6]).max() < 2e-3:
                    break
            r = m[:3, :3]
            last = np.r_[np.arctan2(r[1, 2], r[2, 2]), np.arcsin(-r[0, 2]), np.arctan2(r[0, 1], r[0, 0]),
                         m[:3, 3] - centre + r @ centre]
            pars[t] = last
            v = np.zeros(len(ijk), np.float32)
            v[keep] = sample(coef, m, all_xyz)
            out[..., t] = v.reshape(shape)
    return out, pars


def mcflirt_like(data, affine, start):
    """Motion estimated the way mcflirt does it, for framewise displacement only.

    The paper's limits of 0.15 mm are in units of mcflirt, which maximises the normalised correlation on a 4 mm grid
    with trilinear interpolation. That interpolation pulls the optimum towards whole voxels and makes small motion
    look smaller than the least-squares estimate of `realign`, which recovers a known motion exactly. So the same
    cost is optimised here: Gauss-Newton on that interpolant with a free scale and offset, which has the same optimum,
    from the least-squares estimate for the first volume and from the previous volume after that."""
    nt, shape = data.shape[3], data.shape[:3]
    inv, unit = np.linalg.inv(affine), np.array([0.02, 0.02, 0.02, 1, 1, 1])
    centre = points(affine, (np.array(shape) - 1) / 2)
    ref = data[..., nt // 2].astype(np.float32)
    smooth = ndimage.gaussian_filter(ref, 1)
    corners = points(affine, np.array([[i, j, k] for i in (0, shape[0]) for j in (0, shape[1]) for k in (0, shape[2])], float))
    lo, hi = corners.min(0), corners.max(0)
    xyz = grid(np.ceil((hi - lo) / 4).astype(int)) * 4 + lo
    at = points(inv, xyz).T
    p = xyz[ndimage.map_coordinates((smooth > 0.3 * np.percentile(smooth, 98)).astype(np.float32), at, order=0) > 0.5]
    r = ndimage.map_coordinates(ref, points(inv, p).T, order=1)
    out = np.zeros((nt, 6))
    for run in (range(nt // 2 + 1, nt), range(nt // 2 - 1, -1, -1)):
        q = start[run[0]] / unit
        for t in run:
            v = data[..., t].astype(np.float32)

            def at_points(q):
                return ndimage.map_coordinates(v, points(inv @ rigid(q * unit, centre), p).T, order=1, mode="nearest")

            for _ in range(8):
                x = at_points(q)
                jac = np.column_stack([(at_points(q + h) - at_points(q - h)) / 0.02 for h in 0.01 * np.eye(6)])
                full = np.column_stack([jac, x, np.ones(len(x))])
                sol = np.linalg.solve(full.T @ full, full.T @ r)
                step = sol[:6] / sol[6]
                q = q + step
                if np.abs(step).max() < 2e-3:
                    break
            out[t] = q * unit
    return out


def power_fd(pars):
    """Framewise displacement (Power), rotations on a 50 mm sphere; 0 for the first frame."""
    d = np.abs(np.diff(pars, axis=0))
    return np.r_[0, 50 * d[:, :3].sum(1) + d[:, 3:].sum(1)]


def despike(x, c1=2.5, c2=4.0, iters=8):
    """AFNI 3dDespike's default method on (frames, voxels).

    An L1 fit (here by reweighted least squares) of a quadratic and NT/30 sine and cosine pairs; residuals beyond c1
    robust SDs are squeezed towards c2."""
    n = len(x)
    t = np.arange(n) / n
    k = np.arange(1, n // 30 + 1)[:, None]
    b = np.vstack([np.ones(n), t - 0.5, (t - 0.5) ** 2, np.sin(2 * np.pi * k * t), np.cos(2 * np.pi * k * t)]).T
    b = np.linalg.qr(b)[0].astype(np.float32)
    out = np.empty_like(x)
    for s in range(0, x.shape[1], 4000):
        y = x[:, s:s + 4000]
        r = y - b @ (b.T @ y)
        for _ in range(iters):
            w = 1 / np.maximum(np.abs(r), 0.05 * np.abs(r).mean(0) + 1e-6)
            a = np.einsum("ti,tv,tj->vij", b, w, b, optimize=True)
            beta = np.linalg.solve(a, np.einsum("ti,tv->vi", b, w * y)[..., None])[..., 0]
            r = y - b @ beta.T
        sd = np.sqrt(np.pi / 2) * np.median(np.abs(r - np.median(r, 0)), 0) + 1e-6
        z = r / sd
        q = np.where(np.abs(z) > c1, np.sign(z) * (c1 + (c2 - c1) * np.tanh((np.abs(z) - c1) / (c2 - c1))), z)
        out[:, s:s + 4000] = y - r + q * sd
    return out


def coregister(mean_func, faff, an, seed):
    """Rigid registration of the EPI to the T1: ANTs mutual information at 2 mm, then boundary-based refinement at 1 mm.

    The second step is the cost of FLIRT's BBR, written here: the contrast across the white-matter surface. Returns
    the matrix from functional to anatomical world coordinates (RAS), and the cost before and after."""
    import ants

    taff = an["affine"]
    f, a = to_ants(mean_func, faff), to_ants(an["brain"], taff)
    a = ants.resample_image(a, (2, 2, 2), use_voxels=False, interp_type=0)
    set_seed(seed)
    reg = ants.registration(a, f, "Rigid", aff_metric="mattes")
    # the affine file maps fixed points to moving points, in LPS
    tx = ants.read_transform(reg["fwdtransforms"][0])
    corners = np.array([[0, 0, 0], [50, 0, 0], [0, 50, 0], [0, 0, 50.0]])
    lps = np.array([-1, -1, 1])
    moved = np.array([tx.apply_to_point((c * lps).tolist()) for c in corners]) * lps
    a2f = np.eye(4)
    a2f[:3, :3], a2f[:3, 3] = (moved[1:] - moved[0]).T / 50, moved[0]

    wm = an["wm"] > 0.5
    sm = ndimage.gaussian_filter(an["wm"].astype(np.float32), 1)
    edge = np.argwhere(wm & ~ndimage.binary_erosion(wm))
    normal = np.stack([ndimage.map_coordinates(np.gradient(sm, axis=i), edge.T, order=0) for i in range(3)], 1)
    normal = normal @ np.linalg.inv(taff[:3, :3])
    size = np.linalg.norm(normal, axis=1)
    edge, normal = edge[size > 0.05][::10], (normal / np.maximum(size, 1e-9)[:, None])[size > 0.05][::10]
    p = points(taff, edge.astype(float))
    inner, outer = p + SLOPE_MM * normal, p - SLOPE_MM * normal
    img, finv, centre = mean_func.astype(np.float32), np.linalg.inv(faff), p.mean(0)

    def cost(q):
        m = finv @ a2f @ rigid(np.r_[np.deg2rad(q[:3]), q[3:]], centre)
        w = ndimage.map_coordinates(img, points(m, inner).T, order=1, cval=np.nan)
        g = ndimage.map_coordinates(img, points(m, outer).T, order=1, cval=np.nan)
        c = 1 + np.tanh(-0.5 * 100 * (g - w) / (0.5 * (g + w) + 1e-3))
        return np.nanmean(c)

    start = cost(np.zeros(6))
    fit = optimize.minimize(cost, np.zeros(6), method="Powell", options=dict(xtol=0.02, ftol=1e-4, maxiter=6),
                            bounds=[(-6, 6)] * 6)
    m = a2f @ rigid(np.r_[np.deg2rad(fit.x[:3]), fit.x[3:]], centre)
    return np.linalg.inv(m), start, fit.fun, fit.x


def noise_components(x, n):
    """Anatomical CompCor: principal components of the detrended, standardised noise voxels."""
    t = np.linspace(-1, 1, len(x))
    b = np.linalg.qr(np.column_stack([np.ones(len(x)), t]))[0]
    x = x - b @ (b.T @ x)
    sd = x.std(0)
    x = x[:, sd > 1e-3] / sd[sd > 1e-3]
    return linalg.svd(x, full_matrices=False)[0][:, :n]


def friston24(p):
    """Motion, its derivatives and the squares of both (Methods)."""
    d = np.vstack([np.zeros(6), np.diff(p, axis=0)])
    return np.column_stack([p, p**2, d, d**2])


def clean(y, confounds):
    """One general linear model with the confounds and a linear trend, then the 0.008 to 0.08 Hz band.

    The band-pass follows AFNI 3dBandpass: quadratic detrending, then Fourier coefficients outside the band to 0."""
    n = len(y)
    t = np.linspace(-1, 1, n)
    c = (confounds - confounds.mean(0)) / confounds.std(0)
    for d in (np.column_stack([np.ones(n), t, c]), np.column_stack([np.ones(n), t, t**2])):
        q = linalg.orth(d)
        y = y - q @ (q.T @ y)
    f = np.fft.rfftfreq(n, TR)
    s = np.fft.rfft(y, axis=0)
    s[(f < BAND[0]) | (f > BAND[1])] = 0
    return np.fft.irfft(s, n, axis=0)


def regional(mc, pars, faff, an, f2a, order):
    """The cleaned regional signals of a realigned series, with the T1's masks and parcels taken to its grid."""
    # masks to the functional grid by nearest neighbour; thresholds and morphology as in PUMI (Func2Anat.py,
    # Compcor.py): GM 0.1, WM 0.5 eroded in functional space, ventricle CSF 0.8 eroded and dilated
    shape = mc.shape[:3]
    where = np.rint(points(np.linalg.inv(an["affine"]) @ f2a @ faff, grid(shape))).astype(int)
    ok = ((where >= 0) & (where < an["mask"].shape)).all(1)

    def pull(vol):
        o = np.zeros(len(where), vol.dtype)
        o[ok] = vol[tuple(where[ok].T)]
        return o.reshape(shape)

    cube = np.ones((3, 3, 3))
    vent = ndimage.binary_dilation(ndimage.binary_erosion(an["csf"] * an["ventricles"] > 0.8, cube), cube)
    gm, white = pull(an["gm"] > 0.1), pull(an["wm"] > 0.5)
    wm = ndimage.binary_erosion(white, cube)
    noise = wm | pull(vent)
    atlas = np.where(gm, pull(an["atlas"]), 0)
    brain = (gm | noise) & (mc.std(-1) > 1e-3)
    x = despike(mc[brain].T)
    comps = noise_components(x[:, noise[brain]], N_COMPCOR)
    lab, g = atlas[brain], gm[brain]
    size = np.array([(lab == r).sum() for r in order])
    # every later step is linear, so the regional means are taken first
    y = np.column_stack([x[:, g].mean(1)] + [x[:, lab == r].mean(1) if n else np.zeros(len(x)) for r, n in zip(order, size)])
    fr, mean = friston24(pars), mc.mean(-1)
    info = dict(gm_voxels=int(gm.sum()), noise_voxels=int(noise.sum()), empty=int((size == 0).sum()), smallest=int(size.min()),
                gm_wm_epi=float(mean[gm & ~noise].mean() / mean[wm].mean()))
    k = int(np.argwhere(gm).mean(0)[2]) + 4
    return dict(series=clean(y, np.column_stack([comps, fr])), series5=clean(y, np.column_stack([comps[:, :5], fr])),
                info=info, slice=dict(epi=mean[:, :, k], wm=white[:, :, k]))


def subject(func_url, anat_url, std, order, more_seeds=()):
    """The 123 cleaned signals of one participant (mean grey matter, then the parcels in `order`), its FD and checks.

    `more_seeds` runs the registrations to the template and to the T1 again with other seeds of ANTs in place of the
    first, on the same brain mask and tissue maps, and returns only the FD and the signals under each."""
    f = open_nifti(func_url)
    raw = np.asarray(f.dataobj, dtype=np.float32)
    faff = f.affine
    info = dict(shape=raw.shape, zooms=tuple(float(z) for z in f.header.get_zooms()))
    mc, pars = realign(raw, faff)
    out = dict(fd=power_fd(mcflirt_like(raw, faff, pars)), fd_ls=power_fd(pars))
    del raw, f
    mean = mc.mean(-1)
    t1 = open_nifti(anat_url)
    info.update(t1_shape=t1.shape, t1_zooms=tuple(float(z) for z in t1.header.get_zooms()[:3]))
    an = segment(t1, std, SEEDS[0])
    if more_seeds:
        for seed in more_seeds:
            one = normalise(an, seed)
            out[seed] = regional(mc, pars, faff, one, coregister(mean, faff, one, seed)[0], order)["series"]
        return out
    an = normalise(an, SEEDS[0], again=False)
    f2a, c0, c1, shift = coregister(mean, faff, an, SEEDS[0])
    got = regional(mc, pars, faff, an, f2a, order)
    info.update(got.pop("info"), mni_r=an["mni_r"], bbr_start=c0, bbr_end=c1,
                brain_ml=float(an["mask"].sum() * abs(np.linalg.det(an["affine"][:3, :3])) / 1000))
    return dict(**out, **got, info=info)


def run_all(ids, order, n_jobs=4, more_seeds=()):
    """`subject` for every participant, a few at a time (about 2 GB of memory each)."""
    from joblib import Parallel, delayed

    files, std = list_files(), standard_images()
    url = lambda i, kind: files[f"sub-{i:03d}/" + ("func/sub-%03d_task-rest_bold.nii" if kind == "f" else "anat/sub-%03d_T1w.nii") % i]["urls"][0]
    return Parallel(n_jobs=n_jobs, batch_size=1, pre_dispatch=n_jobs)(
        delayed(subject)(url(i, "f"), url(i, "a"), std, order, more_seeds) for i in ids)
