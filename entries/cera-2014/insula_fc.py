"""Streaming, preprocessing and group maps for OpenNeuro ds000133 (Cera, Tartaro & Sensi 2014).

Where each parameter comes from is given in brackets.

  [P] [S] [F] [W] [B] [R]  the shared details of claims/cera-2014.yaml, which cite the paper
  [paper: ...]             a passage of the paper, or of the original study it refers to for the
                           acquisition (Esposito et al. 2013, doi:10.1371/journal.pone.0069224)
  [assumption]             a choice the paper leaves open that could matter
  [deviation]              a step that differs from the paper's
  [standard choice]        a choice that is not expected to change an outcome

The paper's analysis was made in BrainVoyager QX 2.3. This module does the same steps with ANTs
(registration, segmentation) and numpy/scipy (everything else).
"""

import gzip
import hashlib
import io
import os
import re
import tempfile
import time

os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import nibabel as nib
import numpy as np
import requests
from scipy import ndimage, stats
from scipy.interpolate import CubicSpline

DATASET, TAG = "ds000133", "00001"
API = "https://openneuro.org/crn/graphql"

SUBJECTS = [f"{i:02d}" for i in range(1, 27)]
SESSIONS = ["pre", "post"]  # T0 and T1 of the paper
RUNS = [1, 2, 3]

# [S] seeds, Talairach mm, and the radius of the sphere
SEEDS = {"AIlh": (-38, 15, -2), "AIrh": (37, 16, 3), "PIlh": (-42, -9, 4), "PIrh": (39, -9, 9)}
SEED_RADIUS = 2.5

# [P] 3 mm voxels, 6 mm FWHM. The box holds the whole brain in Talairach space.
VOX = 3.0
FWHM = 6.0
GRID_X = np.arange(-75, 76, 3.0)
GRID_Y = np.arange(-111, 79, 3.0)
GRID_Z = np.arange(-54, 85, 3.0)
SHAPE = (len(GRID_X), len(GRID_Y), len(GRID_Z))
GRID = np.stack(np.meshgrid(GRID_X, GRID_Y, GRID_Z, indexing="ij"), -1).reshape(-1, 3)

# MNI (FSL/ICBM152) to Talairach, Lancaster et al. 2007, Hum Brain Mapp 28:1194 (doi:10.1002/hbm.20345),
# the "icbm_fsl2tal" matrix of the authors' icbm2tal transform. [P] asks for the conversion to be stated.
MNI2TAL = np.array(
    [
        [0.9464, 0.0034, -0.0026, -1.0680],
        [-0.0083, 0.9479, -0.0580, -1.0239],
        [0.0053, 0.0617, 0.9010, 3.1883],
        [0, 0, 0, 1],
    ]
)
LPS = np.diag([-1.0, -1.0, 1.0, 1.0])

ATLAS_URL = "https://www.talairach.org/talairach.nii"
ATLAS_SHA256 = "2c8a842d9106fe0b1785c2544527187424600e587e1cc338e84462102a0fb71f"

# The target of the normalization: MNI152NLin2009cAsym with the head, from TemplateFlow. The paper
# normalized by landmarks and needs no template [deviation].
TEMPLATE_URL = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_"
TEMPLATE_SHA256 = {
    "T1w.nii.gz": "e7e3fbdd4ea56da4bfb0eed3aaab6cf0b689b3dee7a22cf02bad19b5cf7c4a4f",
    "desc-brain_mask.nii.gz": "b9c0c51465ed3a8aac2878923ca3fde123d100ee1e4ac05d127f5e16803722b2",
}


# ---------------------------------------------------------------- reading


def _get(url, tries=5):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=180)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def list_files():
    """The files of the pinned snapshot: {name: {size, id, urls}}."""
    q = (
        '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
        "{ filename size annexed directory id urls } } }" % (DATASET, TAG)
    )
    r = requests.post(API, json={"query": q}, timeout=120)
    r.raise_for_status()
    files = r.json()["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files if not f["directory"]}


def bold_name(sub, ses, run):
    return f"sub-{sub}/ses-{ses}/func/sub-{sub}_ses-{ses}_task-rest_run-{run:02d}_bold.nii.gz"


def t1_name(sub, ses):
    return f"sub-{sub}/ses-{ses}/anat/sub-{sub}_ses-{ses}_T1w.nii.gz"


def read_text(files, name):
    return _get(files[name]["urls"][0]).decode()


def read_nifti(files, name):
    """A NIfTI file of the snapshot, read into memory. Returns the image and the file's checksum."""
    raw = _get(files[name]["urls"][0])
    md5 = hashlib.md5(raw).hexdigest()
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw)), md5


# ---------------------------------------------------------------- atlas


def load_atlas():
    """Talairach Daemon labels [R], at the voxel each 3 mm grid point falls in.

    Returns a dict of string arrays over GRID: hemisphere, gyrus (level 3), cell (level 5, the
    Brodmann area or nucleus).
    """
    raw = _get(ATLAS_URL)
    sha = hashlib.sha256(raw).hexdigest()
    if ATLAS_SHA256 and sha != ATLAS_SHA256:
        raise ValueError(f"the atlas has changed: sha256 {sha}")
    img = nib.Nifti1Image.from_bytes(raw)
    text = img.header.extensions[0].get_content().decode("iso-8859-1").strip("\x00")
    lab = np.array([(l.strip().split(".") + ["*"] * 5)[:5] for l in text.strip().split("\n")])
    vol = np.asarray(img.dataobj).squeeze().astype(int)
    ijk = np.rint(nib.affines.apply_affine(np.linalg.inv(img.affine), GRID)).astype(int)
    ok = np.all((ijk >= 0) & (ijk < vol.shape), axis=1)
    idx = np.zeros(len(GRID), int)
    idx[ok] = vol[tuple(ijk[ok].T)]
    return {"sha256": sha, "hemisphere": lab[idx, 0], "lobe": lab[idx, 1], "gyrus": lab[idx, 2],
            "tissue": lab[idx, 3], "cell": lab[idx, 4]}


# ---------------------------------------------------------------- anatomy


def _to_ants(vol, affine):
    """An ANTs image from an array and its RAS affine (ANTs works in LPS)."""
    import ants

    a = LPS @ affine
    sp = np.sqrt((a[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.ascontiguousarray(vol, np.float32), origin=[float(x) for x in a[:3, 3]],
                           spacing=[float(x) for x in sp], direction=a[:3, :3] / sp)


def _affine(img):
    a = np.eye(4)
    a[:3, :3] = np.asarray(img.direction) * np.asarray(img.spacing)
    a[:3, 3] = img.origin
    return LPS @ a


def load_template():
    """The template and its brain mask, as (array, RAS affine) pairs, checked against their SHA-256."""
    out = []
    for name, sha in TEMPLATE_SHA256.items():
        raw = _get(TEMPLATE_URL + name)
        if hashlib.sha256(raw).hexdigest() != sha:
            raise ValueError(f"{name} has changed")
        img = nib.Nifti1Image.from_bytes(gzip.decompress(raw))
        out.append((np.asarray(img.dataobj, np.float32), img.affine))
    return out


def tal2mni(points):
    return nib.affines.apply_affine(np.linalg.inv(MNI2TAL), points)


def brain_voxels(template):
    """Grid points (indices into GRID) inside the template's brain mask."""
    mask, aff = template[1]
    return np.flatnonzero(_sample(mask, aff, tal2mni(GRID), 1) > 0.5)


def _register(fixed, moving, stages):
    """antsRegistration with every voxel sampled, so that the result has no random part.

    (ants.registration always samples the linear stages at random.) Returns the output prefix.
    """
    import ants
    from ants.internal import get_lib_fn, get_pointer_string, process_arguments

    fixed, moving = fixed.clone("float"), moving.clone("float")
    out = tempfile.mkdtemp() + "/r"
    f, m = get_pointer_string(fixed), get_pointer_string(moving)
    a, b = moving.clone(), fixed.clone()
    args = ["-d", "3", "-r", f"[{f},{m},1]"]
    for transform, iterations, sigmas, shrink in stages:
        args += ["-m", f"mattes[{f},{m},1,32]", "-t", transform, "-c", f"[{iterations},1e-7,8]", "-s", sigmas,
                 "-f", shrink]
    args += ["-u", "1", "-z", "1", "-o", f"[{out},{get_pointer_string(b)},{get_pointer_string(a)}]"]
    args += ["--float", "1"]
    if get_lib_fn("antsRegistration")(process_arguments(args)) != 0:
        raise RuntimeError("registration failed")
    return out


def _n4_2mm(img):
    import ants

    a = _to_ants(np.asarray(img.dataobj, np.float32), img.affine)
    a = ants.resample_image(a, (2, 2, 2), False, 0)
    return ants.n4_bias_field_correction(a, shrink_factor=4, convergence={"iters": [20, 20, 10], "tol": 1e-6})


def _lps(p):
    return p * [-1, -1, 1]


def _apply_points(points_ras, transforms, invert=None):
    """Map points (RAS mm) from the fixed image of a registration to its moving image."""
    import ants
    import pandas as pd

    q = _lps(points_ras)
    df = pd.DataFrame(q, columns=["x", "y", "z"])
    kw = {} if invert is None else {"whichtoinvert": invert}
    out = ants.apply_transforms_to_points(3, df, transforms, **kw)
    return _lps(out[["x", "y", "z"]].to_numpy())


def tissue_classes(x, brain):
    """k-means with three classes (1 CSF, 2 grey, 3 white matter) on the brain's T1w intensities.

    Intensities are clipped to their 0.5th and 99.5th percentiles, so that a few bright voxels at the
    brain's edge cannot take a class of their own. Started from fixed percentiles: nothing is random.
    """
    v = x[brain]
    v = np.clip(v, *np.percentile(v, [0.5, 99.5]))
    c = np.percentile(v, [5, 40, 80])
    for _ in range(100):
        k = np.abs(v[:, None] - c).argmin(1)
        new = np.array([v[k == i].mean() for i in range(3)])
        if np.abs(new - c).max() < 1e-4 * c[2]:
            break
        c = new
    out = np.zeros(x.shape, np.uint8)
    out[brain] = k + 1
    return out


def anatomy(files, sub, ses, template):
    """Normalization and tissue masks from one T1w image.

    Normalization is an affine and a SyN warp to the MNI template, then the conversion to
    Talairach. The paper's was piecewise affine [deviation, see P].
    """
    import ants

    img, md5 = read_nifti(files, t1_name(sub, ses))
    t1 = _n4_2mm(img)
    fixed, fmask = (_to_ants(*t) for t in template)
    out = _register(fixed, t1, [("Rigid[0.25]", "200x100", "3x2", "8x4"),
                                ("Affine[0.25]", "200x100x10", "3x2x1", "8x4x2"),
                                ("SyN[0.2,3,0]", "40x20", "2x1", "4x2")])
    fwd = [out + "1Warp.nii.gz", out + "0GenericAffine.mat"]
    inv = [out + "0GenericAffine.mat", out + "1InverseWarp.nii.gz"]
    in_t1 = _apply_points(tal2mni(GRID), fwd)  # grid point -> T1 (RAS mm)
    # tissue classes: k-means on the brain voxels of the subject's own image [paper: FC analysis,
    # masks "generated by the segmentation process of each subject brain"; method: standard choice]
    bmask = ants.apply_transforms(t1, fmask, inv, whichtoinvert=[True, False],
                                  interpolator="nearestNeighbor")
    sd, sa = tissue_classes(t1.numpy(), bmask.numpy() > 0), _affine(t1)
    prob = {}
    for name, k in (("csf", 1), ("gm", 2), ("wm", 3)):
        f = ndimage.gaussian_filter((sd == k).astype(np.float32), 0.6)
        prob[name] = _sample(f, sa, in_t1, 1)
    t1n = _sample(t1.numpy(), _affine(t1), in_t1, 1)
    r = np.corrcoef(ants.apply_transforms(fixed, t1, fwd).numpy()[fmask.numpy() > 0],
                    fixed.numpy()[fmask.numpy() > 0])[0, 1]
    return {"t1": t1, "bmask": bmask, "in_t1": in_t1, "prob": prob, "t1_norm": t1n, "md5": md5, "r_template": r,
            "fractions": [float((sd == k).sum() / (sd > 0).sum()) for k in (1, 2, 3)], "brain_ml": float((sd > 0).sum() * 0.008)}


def _sample(vol, affine, pts, order):
    ijk = nib.affines.apply_affine(np.linalg.inv(affine), pts).T
    return ndimage.map_coordinates(vol, ijk, order=order, mode="constant", cval=0.0, prefilter=order > 1)


# ---------------------------------------------------------------- functional runs


# The orders in which the slices could have been read. The paper names "slice scan time correction"
# (MRI/fMRI data analysis) without the order, and the files do not give it. Every claim is run with each of
# these [assumption]. Slice 1 is the lowest. Interleaved reading takes every other slice, then the rest.
#
# "none" leaves the data as they are. It is the main setting, because the lags between pairs of slices are nearer
# to zero than to those of any order (slice_lag), and it changes the deposited images least. With turns of the head
# allowed for (rigid_lag), no shift and descending order are not separated. See the notebook's data check.
ORDERS = ("none", "descending", "ascending", "interleaved descending", "interleaved ascending")


def slice_rank(n, order):
    """The place of each slice in the order of reading, 0 for the first."""
    up = np.arange(n)
    seq = np.r_[up[::2], up[1::2]] if order.startswith("interleaved") else up
    if order.endswith("descending"):
        seq = n - 1 - seq
    elif not order.endswith("ascending"):
        raise ValueError(order)
    return np.argsort(seq)


def slice_time(d, order):
    """Shift every slice to the middle of the volume, with a cubic spline in time (d: x, y, z, t)."""
    if order == "none":
        return d
    n, nt = d.shape[2], d.shape[3]
    rank, t, out = slice_rank(n, order), np.arange(nt), np.empty_like(d)
    for z in range(n):
        shift = 0.5 - (rank[z] + 0.5) / n  # in volumes; the slice was read at rank/n of the volume
        w = CubicSpline(t, np.eye(nt), axis=-1)(np.clip(t + shift, 0, nt - 1))  # the spline is linear in the data
        out[:, :, z] = (d[:, :, z].reshape(-1, nt) @ w.astype(d.dtype)).reshape(d[:, :, z].shape)
    return out


def _rot(rx, ry, rz):
    cx, sx, cy, sy, cz, sz = np.cos(rx), np.sin(rx), np.cos(ry), np.sin(ry), np.cos(rz), np.sin(rz)
    return (np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
            @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]))


def _rigid(p):
    M = np.eye(4)
    M[:3, :3] = _rot(*p[:3])
    M[:3, 3] = p[3:]
    return M


def _params(M):
    R = M[:3, :3]
    ry = np.arcsin(R[0, 2])
    return np.array([np.arctan2(-R[1, 2], R[2, 2]), ry, np.arctan2(-R[0, 1], R[0, 0]), *M[:3, 3]])


class Realigner:
    """Six-parameter least-squares realignment to a reference volume (inverse compositional).

    Works in scanner mm about the centre of the brain. [paper: MRI/fMRI data analysis, "three-dimensional
    motion correction"; the algorithm is a standard choice]
    """

    SMOOTH = 1.0  # voxels, applied to both images for the estimate only

    def __init__(self, ref, affine):
        self.inv = np.linalg.inv(affine)
        ref = ndimage.gaussian_filter(ref, self.SMOOTH)
        self.mask = ref > 0.25 * np.percentile(ref, 99)
        edge = np.zeros(ref.shape, bool)
        edge[3:-3, 3:-3, 3:-3] = True  # a voxel near the edge can leave the image
        self.mask &= edge
        ijk = np.argwhere(self.mask)
        self.xyz = nib.affines.apply_affine(affine, ijk)
        self.c = self.xyz.mean(0)
        self.p = self.xyz - self.c
        g = np.stack(np.gradient(ref), -1)[self.mask] @ self.inv[:3, :3]  # d ref / d mm
        self.r = ref[self.mask]
        x, y, z = self.p.T
        gx, gy, gz = g.T
        J = np.column_stack([gz * y - gy * z, gx * z - gz * x, gy * x - gx * y, gx, gy, gz, self.r])
        self.pinv = np.linalg.pinv(J)

    def fit(self, vol, M, n=6):
        co = ndimage.spline_filter(ndimage.gaussian_filter(vol, self.SMOOTH), order=3, output=np.float32)
        for _ in range(n):
            q = self.p @ M[:3, :3].T + M[:3, 3] + self.c
            v = ndimage.map_coordinates(co, nib.affines.apply_affine(self.inv, q).T, order=3, mode="nearest", prefilter=False)
            v = v * (self.r.mean() / v.mean())
            d = self.pinv @ (v - self.r)
            M = M @ np.linalg.inv(_rigid(d[:6]))
            if np.abs(d[3:6]).max() < 0.002 and np.abs(d[:3]).max() < 5e-5:
                break
        return M


def _seed_weights():
    """[S] weights that average the 3 mm data, interpolated linearly at the 1 mm points of each sphere."""
    r = np.arange(-3, 4)
    b = np.stack(np.meshgrid(r, r, r, indexing="ij"), -1).reshape(-1, 3)
    b = b[(b**2).sum(1) <= SEED_RADIUS**2]
    W = {}
    o = np.array([GRID_X[0], GRID_Y[0], GRID_Z[0]])
    for name, c in SEEDS.items():
        w = np.zeros(SHAPE)
        for p in (np.array(c) + b - o) / VOX:
            i = np.floor(p).astype(int)
            f = p - i
            for k in np.ndindex(2, 2, 2):
                w[tuple(i + k)] += np.prod(np.where(k, f, 1 - f))
        W[name] = (w / len(b)).ravel()
    return W


def _z(x):
    x = x - x.mean(0)
    return (x / x.std(0)).astype(np.float32)


def seed_maps(Y, nuis, seeds, runs, drop=0):
    """[F] the maps of each reading, for one session.

    Y (time x voxels) is in percent of each run's mean, linearly detrended. nuis is time x 8, seeds
    is time x 4, runs gives the run of each volume. Returns {(F, K): seeds x voxels}.
    nuis holds the mean WM and CSF signals and the six motion parameters. The paper averages "voxel time
    courses in each subject whole brain WM/CSF masks" (FC analysis) and does not say whether before or
    after smoothing, or how the masks were drawn. N1 takes them from the preprocessed, smoothed data, as
    the seeds are (main reading). N2 takes them before smoothing, with the WM mask eroded by a voxel, so
    that they carry less grey matter signal. "unsmoothed" and "eroded" make one of these two changes
    each. All are run [assumption].
    F1 is Fisher z of the correlation after the nuisance covariates are regressed out of both time
    courses. F2 is the weight of the z-normalized seed, in percent signal change (BrainVoyager's
    usual scaling of the data; the paper gives no scale [assumption]).
    """
    vol = np.concatenate([np.arange((runs == r).sum()) for r in np.unique(runs)])
    keep = vol >= drop
    Y, nuis, seeds, runs = Y[keep], nuis[keep], seeds[keep], runs[keep]

    def fit(parts):
        y = np.concatenate([Y[p] - Y[p].mean(0) for p in parts])
        n = np.concatenate([_z(nuis[p]) for p in parts])  # z within run; the run's constant is removed
        s = np.concatenate([_z(seeds[p]) for p in parts])
        q, _ = np.linalg.qr(n)
        y = y - q @ (q.T @ y)
        sr = s - q @ (q.T @ s)
        cov = sr.T @ y
        ss = (sr**2).sum(0)[:, None]
        with np.errstate(invalid="ignore", divide="ignore"):
            r = cov / np.sqrt(ss * (y**2).sum(0))
            return np.arctanh(np.clip(r, -0.999999, 0.999999)), cov / ss

    parts = [np.flatnonzero(runs == r) for r in np.unique(runs)]
    z1, b1 = fit([p for p in parts])
    k2 = [fit([p]) for p in parts]
    z2, b2 = np.mean([k[0] for k in k2], 0), np.mean([k[1] for k in k2], 0)
    return {("F1", "K1"): z1, ("F2", "K1"): b1, ("F1", "K2"): z2, ("F2", "K2"): b2}


SERIES = ("mean signal", "shift along i", "shift along j")


def slice_series(d):
    """Three time courses of every slice, to measure when each was read: slices x time x 3.

    The mean signal of the head, and the in-plane shift of the slice (mm) along each axis, from the
    linear fit of every image to the run's mean image, its two in-plane gradients and a constant. A
    movement of the head reaches all slices at the same moment, so the series
    of two slices are offset by the time between their readings. Slices with little head are zero.
    """
    m = d.mean(3)
    mask = m > 0.25 * m.max()
    ms = ndimage.gaussian_filter(m, (1, 1, 0))
    gx, gy = np.gradient(ms, axis=(0, 1))
    out = np.zeros((d.shape[2], d.shape[3], 3))
    for z in range(d.shape[2]):
        if mask[:, :, z].sum() <= 150:
            continue
        out[z, :, 0] = d[:, :, z][mask[:, :, z]].mean(0) / m[:, :, z][mask[:, :, z]].mean()
        k = ndimage.binary_dilation(mask[:, :, z], iterations=2)
        y = ndimage.gaussian_filter(d[:, :, z], (1, 1, 0))[k] - ms[:, :, z][k][:, None]
        X = np.column_stack([gx[:, :, z][k], gy[:, :, z][k], ms[:, :, z][k], np.ones(k.sum())])
        out[z, :, 1:] = -4 * np.linalg.lstsq(X, y, rcond=None)[0][:2].T  # 4 mm voxels
    return out


def slice_lag(series, tr, apart, parity=None, band=(0.05, 0.2), lowest=4, highest=26):
    """The time by which a slice was read after the one `apart` slices below it, and their coherence.

    series is runs x slices x time. A slice read later shows an event earlier in its own series. The time
    is the one that best aligns the two slices' cross-spectrum over the band, pooled over runs and over
    pairs. parity keeps the pairs whose lower slice has an even (0)
    or odd (1) index; in interleaved reading the two have times of opposite sign.
    The band stops short of the highest frequency (0.3 Hz), where a shift in time cannot be made or
    measured well; slower than 0.05 Hz, drift and noise weigh more than the lag.
    """
    nt = series.shape[-1]
    t = np.arange(nt) - (nt - 1) / 2
    x = series - series.mean(-1, keepdims=True)
    x = x - (x @ t)[..., None] * t / (t @ t)
    f = np.fft.rfftfreq(nt, tr)
    b = (f > band[0]) & (f < band[1])
    F = np.fft.rfft(x * np.hanning(nt), axis=-1)[..., b]
    z = np.arange(lowest, highest - apart)
    if parity is not None:
        z = z[z % 2 == parity]
    lo, hi = F[:, z], F[:, z + apart]
    c = (hi * lo.conj()).sum((0, 1))
    tau = np.linspace(-1.2, 1.2, 2401)
    best = tau[(c[:, None] * np.exp(-2j * np.pi * f[b][:, None] * tau)).real.sum(0).argmax()]
    coh = np.abs(c).sum() / np.sqrt((np.abs(lo) ** 2).sum((0, 1)) * (np.abs(hi) ** 2).sum((0, 1))).sum()
    return best, coh


def order_lag(n, tr, order, apart, parity=None, lowest=4, highest=26):
    """The mean time by which a slice is read after the one `apart` slices below it, in a given order."""
    rank = slice_rank(n, order)
    z = np.arange(lowest, highest - apart)
    if parity is not None:
        z = z[z % 2 == parity]
    return (rank[z + apart] - rank[z]).mean() * tr / n


def rigid_lag(shifts, tr, times, band, lowest=4, highest=26):
    """How badly a set of slice times fits the in-plane shifts of one axis: a share per run and set.

    A turn of the head moves each slice by an amount that grows with its height, so a turn and a shift
    with different time courses can look like a lag between slices. Here each run's shifts (runs x slices
    x time) are put back by the slice times under test (sets x slices, seconds). At the true times, a
    rigid head gives every slice one common course plus its height times another. The share of the shifts'
    power that is not of this form is returned.
    """
    nt, z = shifts.shape[-1], np.arange(lowest, highest)
    t = np.arange(nt) - (nt - 1) / 2
    x = shifts[:, z] - shifts[:, z].mean(-1, keepdims=True)
    x = x - (x @ t)[..., None] * t / (t @ t)
    f = np.fft.rfftfreq(nt, tr)
    b = (f > band[0]) & (f < band[1])
    F = np.fft.rfft(x * np.hanning(nt), axis=-1)[..., b]
    q, _ = np.linalg.qr(np.column_stack([np.ones(len(z)), z - z.mean()]))
    rest = np.eye(len(z)) - q @ q.T
    out = [(np.abs(np.einsum("zw,nwf->nzf", rest, F * np.exp(-2j * np.pi * f[b] * s[z][:, None]))) ** 2).sum((1, 2)) for s in times]
    return np.array(out).T / (np.abs(F) ** 2).sum((1, 2))[:, None]


def session(files, sub, ses, template, orders=ORDERS):
    """Preprocess one session [P] and return its seed maps and quality measures.

    Steps: slice timing; realignment of the three runs to the first volume of run 1; rigid
    coregistration of the mean image to the session's T1w image; normalization; one cubic
    resampling to the 3 mm Talairach grid; 6 mm smoothing; linear detrending; nuisance regression.
    """
    import ants

    t0 = time.time()
    anat_ses = ses if t1_name(sub, ses) in files else "pre"  # sub-08 has no post T1w image
    A = anatomy(files, sub, anat_ses, template)
    vox = brain_voxels(template)
    t_anat = time.time() - t0
    raw, info = [], []
    for run in RUNS:
        img, md5 = read_nifti(files, bold_name(sub, ses, run))
        d = np.asarray(img.dataobj, np.float32)
        raw.append((d, img.affine, float(img.header["pixdim"][4])))
        info.append({"sub": sub, "ses": ses, "run": run, "md5": md5, "shape": d.shape, "tr": raw[-1][2],
                     "data_md5": hashlib.md5(d.tobytes()).hexdigest(),
                     "affine_same": bool(np.allclose(img.affine, raw[0][1])),
                     "first5": (d[..., :5].mean() / d[..., 5:].mean()),
                     "slices": slice_series(d)})
    aff = raw[0][1]
    W = _seed_weights()
    wm, csf = A["prob"]["wm"], A["prob"]["csf"]

    def realign(st):
        ra, Ms = Realigner(st[0][..., 0], aff), []
        for d in st:
            M, L = Ms[-1][-1] if Ms else np.eye(4), []
            for k in range(d.shape[3]):
                M = ra.fit(d[..., k], M)
                L.append(M)
            Ms.append(L)
        return ra, Ms, np.array([_params(M) for L in Ms for M in L])

    # As in the paper, motion is estimated after the slice timing correction, so each order has its own
    # estimate. The coregistration and the tissue masks are those of the first (main) order.
    st = [slice_time(d, orders[0]) for d, _, _ in raw]
    ra, Ms, par = realign(st)
    par0 = par

    def moved(p, M):
        return (p - ra.c) @ M[:3, :3].T + M[:3, 3] + ra.c

    g = nib.affines.apply_affine(aff, np.argwhere(np.ones(st[0].shape[:3], bool)))
    mean = np.mean([_sample(d[..., k], aff, moved(g, L[k]), 1) for d, L in zip(st, Ms)
                    for k in range(0, d.shape[3], 12)], axis=0).reshape(st[0].shape[:3]).astype(np.float32)
    brain = _to_ants(A["t1"].numpy() * A["bmask"].numpy(), _affine(A["t1"]))
    out = _register(_to_ants(mean, aff), brain, [("Rigid[0.1]", "200x100x50", "2x1x0", "3x2x1")])
    in_epi = _apply_points(A["in_t1"], [out + "0GenericAffine.mat"], [True])  # T1 -> EPI
    shift = np.median((in_epi - A["in_t1"])[vox], axis=0)  # where the headers disagree
    epi_n = _sample(mean, aff, in_epi, 1)
    inbrain = epi_n > 0.25 * np.percentile(epi_n[vox], 95)
    mw, mc = (wm > 0.9) & inbrain, (csf > 0.9) & inbrain  # [standard choice] voxels of one tissue
    mw2 = ndimage.binary_erosion(mw.reshape(SHAPE)).ravel()  # see seed_maps
    runs = np.repeat(RUNS, [d.shape[3] for d in st])
    near = np.zeros(SHAPE, bool)
    near.ravel()[vox] = True
    near = ndimage.binary_dilation(near, iterations=4).ravel()  # beyond the reach of the smoothing kernel
    maps = {}
    for order in orders:
        if order != orders[0]:
            st = [slice_time(d, order) for d, _, _ in raw]
            ra, Ms, par = realign(st)
        # the lags left in run 1 after a correction for this order: near zero if the order is the true one
        info[0].setdefault("slices_after", {})[order] = slice_series(st[0])
        Y, raw_tissue = [], []
        for d, L in zip(st, Ms):
            nt = d.shape[3]
            out = np.zeros((nt, len(GRID)), np.float32)
            v = np.zeros(len(GRID), np.float32)
            tis = np.empty((nt, 3))
            for k in range(nt):
                v[near] = _sample(d[..., k], aff, moved(in_epi[near], L[k]), 3)
                tis[k] = v[mw].mean(), v[mw2].mean(), v[mc].mean()
                out[k] = ndimage.gaussian_filter(v.reshape(SHAPE), FWHM / 2.3548 / VOX).ravel()
            t = np.arange(nt) - (nt - 1) / 2
            mu = out.mean(0)
            out -= np.outer(t, (t @ out) / (t @ t)).astype(np.float32)
            with np.errstate(invalid="ignore", divide="ignore"):
                out = (out / mu - 1) * 100
            tis = tis / tis.mean(0) * 100
            raw_tissue.append(tis - np.outer(t, (t @ tis) / (t @ t)))
            Y.append(np.nan_to_num(out, nan=0, posinf=0, neginf=0))
        Y = np.concatenate(Y)
        tis = np.concatenate(raw_tissue)
        nuis = {"N1": np.column_stack([Y[:, mw].mean(1), Y[:, mc].mean(1), par]),
                "N2": np.column_stack([tis[:, 1:], par]),
                "unsmoothed": np.column_stack([tis[:, [0, 2]], par]),
                "eroded": np.column_stack([Y[:, mw2].mean(1), Y[:, mc].mean(1), par])}
        S = np.column_stack([Y @ W[s].astype(np.float32) for s in SEEDS])
        Yv = Y[:, vox]
        del Y
        # the main reading, and each variant on its own
        for drop, n in ((0, "N1"), (5, "N1"), (0, "N2"), (0, "unsmoothed"), (0, "eroded")) if order == orders[0] else ((0, "N1"),):
            for key, m in seed_maps(Yv, nuis[n], S, runs, drop).items():
                maps[(order, drop, n) + key] = m.astype(np.float32)
        if order == orders[0]:
            seed_r = np.corrcoef(S.T)
    return {"sub": sub, "ses": ses, "anat_ses": anat_ses, "fractions": A["fractions"], "brain_ml": A["brain_ml"], "t1_md5": A["md5"], "r_template": A["r_template"],
            "t1_norm": A["t1_norm"][vox].astype(np.float32), "maps": maps, "info": info, "seconds": time.time() - t0,
            "seconds_anat": t_anat, "params": par0, "n_wm": int(mw.sum()), "n_wm2": int(mw2.sum()), "n_csf": int(mc.sum()), "shift": shift,
            "t1_grid": A["t1_norm"].astype(np.float32), "epi_grid": epi_n.astype(np.float32), "inbrain": inbrain[vox], "seed_r": seed_r,
            "epi_seed": [float(epi_n @ W[s] / np.median(epi_n[vox][inbrain[vox]])) for s in SEEDS],  # over the brain's median
            "gm_seed": [float(A["prob"]["gm"] @ W[s]) for s in SEEDS]}


# ---------------------------------------------------------------- group maps

F_READINGS, K_READINGS, B_READINGS = ("F1", "F2"), ("K1", "K2"), ("B1", "B2")
FK = [(f, k) for f in F_READINGS for k in K_READINGS]
Q_FDR, T_CUT, P_BONF = 0.02, 3.93, 0.05  # [B], [W]


class Region:
    """A set of grid voxels with their coordinates and atlas labels."""

    def __init__(self, atlas, vox):
        self.vox, self.xyz = vox, GRID[vox]
        self.atlas = {k: v[vox] for k, v in atlas.items() if k != "sha256"}


class Group(Region):
    """The sessions' seed maps and the group tests on them.

    Over the voxels every session covers, or, with `at_least`, over those covered in both sessions of at
    least that many subjects of each group. The tests then use the subjects each voxel has, and their t
    is turned into the t of the same p at the full number of subjects, so that one threshold serves.
    """

    def __init__(self, results, participants, atlas, vox, at_least=None):
        cover = {(r["sub"], r["ses"]): r["inbrain"] for r in results}
        g = participants.set_index("participant_id")["study_group"]
        self.groups = {n: [s for s in SUBJECTS if g[f"sub-{s}"] == n] for n in ("MODAFINIL", "PLACEBO")}
        self.cover = {s: cover[s, "pre"] & cover[s, "post"] for s in SUBJECTS}
        self.keep = np.all([np.sum([self.cover[s] for s in m], 0) >= (at_least or len(m)) for m in self.groups.values()], 0)
        self.partial = at_least is not None
        self.maps = {(r["sub"], r["ses"]): r["maps"] for r in results}
        super().__init__(atlas, vox[self.keep])

    def z(self, group, ses, seed, fk, order=ORDERS[0], drop=0, nuis="N1"):
        i = list(SEEDS).index(seed)
        x = np.array([self.maps[s, ses][(order, drop, nuis) + fk][i][self.keep] for s in self.groups[group]], dtype=float)
        if self.partial:
            x[~np.array([self.cover[s][self.keep] for s in self.groups[group]])] = np.nan
        return x

    def within(self, group, ses, seed, fk, **kw):
        """[W] one-sample t, and the threshold at p < 0.05, two-sided, Bonferroni over the mask."""
        return one_sample(self.z(group, ses, seed, fk, **kw))

    def drug_effect(self, seed, fk, **kw):
        """[B] t of T1(drug>placebo) > T0(drug>placebo), the group by time interaction."""
        d = [self.z(g, "post", seed, fk, **kw) - self.z(g, "pre", seed, fk, **kw) for g in ("MODAFINIL", "PLACEBO")]
        return two_sample(*d)

    def baseline(self, seed, fk, pooled=True, **kw):
        """T0(drug>placebo). pooled: against the ANOVA's between-subject and interaction errors together."""
        a, b = (self.z(g, "pre", seed, fk, **kw) for g in ("MODAFINIL", "PLACEBO"))
        if not pooled:
            return two_sample(a, b)
        a1, b1 = (self.z(g, "post", seed, fk, **kw) for g in ("MODAFINIL", "PLACEBO"))
        ss = sum(_ss(x) for x in (a, b, a1, b1))
        na, nb = _n(a), _n(b)
        df = 2 * (na + nb - 2)  # = the two error terms' df; in a balanced design their SS add to ss
        return _full((np.nanmean(a, 0) - np.nanmean(b, 0)) / np.sqrt(ss / df * (1 / na + 1 / nb)), df, 2 * (len(a) + len(b) - 2))


# In the tests a missing subject is nan.


def _n(x):
    return np.isfinite(x).sum(0)


def _ss(x):
    return np.nansum((x - np.nanmean(x, 0)) ** 2, 0)


def _full(t, df, full):
    """t, and where subjects are missing (df < full) the t with the same p at the full df."""
    t, less = np.array(t), df < full
    t[less] = np.sign(t[less]) * stats.t.isf(stats.t.sf(np.abs(t[less]), df[less]), full)
    return t, full


def one_sample(x):
    n = _n(x)
    return _full(np.nanmean(x, 0) / np.sqrt(_ss(x) / (n - 1) / n), n - 1, len(x) - 1)


def two_sample(a, b):
    na, nb = _n(a), _n(b)
    s2 = (_ss(a) + _ss(b)) / (na + nb - 2)
    return _full((np.nanmean(a, 0) - np.nanmean(b, 0)) / np.sqrt(s2 * (1 / na + 1 / nb)), na + nb - 2, len(a) + len(b) - 2)


def bonferroni_t(df, n):
    return stats.t.isf(P_BONF / n / 2, df)


def fdr_t(t, df, q=Q_FDR):
    """The smallest |t| that passes Benjamini-Hochberg at q, two-sided; inf when nothing passes.

    The observed |t| itself is returned, not one computed back from its p, which rounding can put just
    above the voxel that sets it.
    """
    a = np.sort(np.abs(t))[::-1]
    ok = np.flatnonzero(2 * stats.t.sf(a, df) <= q * np.arange(1, len(a) + 1) / len(a))
    return np.inf if len(ok) == 0 else a[ok[-1]]


def cut(t, df, b):
    """[B] the |t| cut under B1 (FDR) or B2 (the printed t > 3.93)."""
    return fdr_t(t, df) if b == "B1" else T_CUT


def above(t, c):
    """Voxels whose |t| passes the cut c, by sign."""
    return (t >= c, t <= -c) if np.isfinite(c) else (np.zeros(len(t), bool),) * 2


def regions(g):
    """[R] the regions the criteria name, as masks over the voxels of a Region or Group."""
    a, xyz = g.atlas, g.xyz
    gy = lambda *n: np.isin(a["gyrus"], n)
    ba = lambda *n: np.isin(a["cell"], [f"Brodmann area {k}" for k in n])
    side = {"L": a["hemisphere"] == "Left Cerebrum", "R": a["hemisphere"] == "Right Cerebrum"}
    cing = gy("Cingulate Gyrus")
    base = {
        "IFG": gy("Inferior Frontal Gyrus"),
        "ant insula": gy("Insula") & (xyz[:, 1] >= 3),
        "post insula": gy("Insula") & (xyz[:, 1] < 3),
        "ACC": ba(24, 32),
        "dACC": ba(24),
        "aMCC": cing & ba(24, 32),
        "MCC": cing & ba(24, 31),
        "SFG": gy("Superior Frontal Gyrus"),
        "SFG BA6": gy("Superior Frontal Gyrus") & ba(6),
        "BA6": ba(6),
        "putamen": a["cell"] == "Putamen",
        "precentral": gy("Precentral Gyrus"),
        "postcentral": gy("Postcentral Gyrus"),
        "STG": ba(22, 41, 42),
        "dlPFC": ba(9),
        "PHG": gy("Parahippocampal Gyrus"),
        "PHG BA34": ba(34),
        "SPL": gy("Superior Parietal Lobule") & ba(7),
        "MTG": gy("Middle Temporal Gyrus"),
        "BA22": ba(22),
        "temporal pole": ba(38),
        "precuneus": gy("Precuneus"),
        "dPCC": ba(31),
        "aPFC": ba(10),
    }
    out = {}
    for n, m in base.items():
        m = m & (side["L"] | side["R"])
        out[n] = m
        out[n + " L"], out[n + " R"] = m & side["L"], m & side["R"]
    return out


def clusters(g, mask, diagonal=False):
    """Clusters of the voxels in mask: mean coordinates, number of 3 mm voxels, size in 1 mm voxels."""
    vol = np.zeros(len(GRID), bool)
    vol[g.vox[mask]] = True
    lab, n = ndimage.label(vol.reshape(SHAPE), np.ones((3, 3, 3)) if diagonal else None)
    lab = lab.ravel()
    return [(GRID[lab == i].mean(0), int((lab == i).sum()), int((lab == i).sum() * VOX**3)) for i in range(1, n + 1)]


def nearest(g, mask, point):
    """[R] the voxel in mask nearest to a coordinate, and its distance in mm; None when the mask is empty."""
    if not mask.any():
        return None
    d = np.linalg.norm(g.xyz[mask] - point, axis=1)
    return g.xyz[mask][d.argmin()].astype(int).tolist(), float(d.min())


def _one(job):
    return session(*job)


def load_all(files, template, workers=4):
    """Every session, preprocessed in parallel processes (about 1.6 GB of memory each)."""
    import multiprocessing
    from concurrent.futures import ProcessPoolExecutor

    jobs = [(files, sub, ses, template) for sub in SUBJECTS for ses in SESSIONS]
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn")) as pool:
        return list(pool.map(_one, jobs))
