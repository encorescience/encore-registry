"""Loading and measures for Epp et al. (2025) on OpenNeuro ds004873, snapshot 2.0.7.

Everything is read into memory from the pinned S3 object versions that OpenNeuro's API lists
for the snapshot. Nothing is written to disk.

Where the parameters come from
------------------------------
Letters A to I are the shared methods in the opening comment of claims/epp-2025.yaml. "code" is
https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics at commit 1b22c2c, which the
paper links.

- Volumes of each condition: 20 volumes per block after the first 5 or 6 (Methods, PLS analysis;
  the index lists are those of the preprocessing notebook, cells 15 and 19).
- CBF / 0.75, CMRO2 and OEF formulas, R2' from BOLD (equation 4): methods D and E, preprocessing
  notebook cell 23.
- T2 space to MNI: FLIRT matrix (T2 to T1w, trilinear onto the 1 mm T1w grid), then the fMRIPrep
  transform (linear), as in preprocessing notebook cell 27. `Warp` repeats these two steps at the
  voxels of the group mask only.
- Mean-centred PLS: the arithmetic of the pyls package (github.com/rmarkello/pyls) for one group and
  two conditions, where it reduces to the mean paired difference (see `PLS`).
- 6-connected clusters: nilearn.glm.threshold_stats_img, which the code calls.
"""
import gzip
import io
import json
import os
import re
import threading
import time
import zlib

import h5py
import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import ndimage, stats

# ANTs repeats a registration exactly with one thread and its seed in the environment. The seed given
# to ants.registration alone does not do it.
os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"] = "1"
os.environ["ANTS_RANDOM_SEED"] = "1"

DATASET, TAG = "ds004873", "2.0.7"
API = "https://openneuro.org/crn/graphql"
_numbers = [*range(19, 22), 23, *range(26, 41), 43, 44, *range(46, 53), 54, 55, *range(58, 62),
            *range(63, 69)]
P40 = [f"p{i:03d}" for i in _numbers]
P30, P10 = P40[:30], P40[30:]
REPL = ["r%03d" % i for i in range(70, 80)]
CTRLSTUDY = ["dp%03d" % i for i in range(7, 25)]
MASK = "derivatives/task-all_space-MNI152_res-2_SNR_YEO_group_mask.nii.gz"
NETS = ["VIS", "SMN", "DAN", "VAN", "FPN", "DMN"]
TE = 0.030          # s, Methods, MRI acquisition parameters
CBF_CODE, CBF_TEXT = 1 / 0.75, 1.25   # method E


def blocks(starts):
    return np.concatenate([np.arange(s, s + 20) for s in starts])


# volumes of each condition, first 6 s (5 volumes) of each block left out (code, cells 15 and 19)
VOL4 = dict(rest=blocks([5, 130, 230, 330]), control=blocks([80, 205, 280, 355]),
            calc=blocks([55, 155, 255, 305]), mem=blocks([30, 105, 180, 380]))
VOL2 = dict(control=blocks([5, 55, 105, 155]), calc=blocks([30, 80, 130, 180]))


def vols(sub):
    return VOL4 if int(re.sub(r"\D", "", sub)) < 56 else VOL2


def seed(claim, k=0):
    return zlib.crc32(f"epp-2025/{claim}".encode()) + k


# ---------------------------------------------------------------- files
_files, _local = {}, threading.local()


def session():
    if not hasattr(_local, "s"):
        _local.s = requests.Session()
    return _local.s


def listing(tag=TAG):
    if tag not in _files:
        q = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true)'
             '{filename size annexed directory id urls}}}' % (DATASET, tag))
        for k in range(5):
            try:
                r = requests.post(API, json={"query": q}, timeout=300)
                r.raise_for_status()
                fs = r.json()["data"]["snapshot"]["files"]
                break
            except Exception:
                if k == 4:
                    raise
                time.sleep(5 * (k + 1))
        _files[tag] = {f["filename"]: f for f in fs if not f["directory"]}
    return _files[tag]


def has(name):
    return name in listing()


def fetch(name):
    url = listing()[name]["urls"][0]
    for k in range(5):
        try:
            r = session().get(url, timeout=120)
            r.raise_for_status()
            return r.content
        except Exception:
            if k == 4:
                raise
            time.sleep(3 * (k + 1))


def table(name):
    return pd.read_csv(io.BytesIO(fetch(name)), sep="\t")


def nii(name):
    """(array as float32 with NaN kept, affine, zooms)"""
    b = fetch(name)
    if b[:2] == b"\x1f\x8b":
        b = gzip.decompress(b)
    i = nib.Nifti1Image.from_bytes(b)
    a = np.asarray(i.dataobj, np.float32)
    if a.ndim == 4 and a.shape[3] == 1:
        a = a[..., 0]
    return a, i.affine, np.array(i.header.get_zooms()[:3], float)


def first(*names):
    for n in names:
        if has(n):
            return n
    raise KeyError(names[0])


def qmri(sub, rest):
    b = f"derivatives/sub-{sub}/qmri/sub-{sub}_{rest}"
    return first(b + ".nii", b + ".nii.gz")


def stream4d(name, chunk=20):
    """Read a 4D gzipped NIfTI volume by volume: yields (first index, array x,y,z,t)."""
    g = gzip.GzipFile(fileobj=io.BytesIO(fetch(name)))     # compressed file held in memory
    head = g.read(352)
    h = nib.Nifti1Header(head[:348])
    off = int(h["vox_offset"])
    if off > 352:
        g.read(off - 352)
    shape, dt = h.get_data_shape(), h.get_data_dtype()
    slope, inter = h.get_slope_inter()
    nv = int(np.prod(shape[:3]))
    yield h, shape
    t = 0
    while t < shape[3]:
        n = min(chunk, shape[3] - t)
        buf = g.read(nv * n * dt.itemsize)
        a = np.frombuffer(buf, dt).reshape((*shape[:3], n), order="F")
        if slope is not None and (slope != 1 or inter != 0):
            a = a * np.float32(slope) + np.float32(inter or 0)
        yield t, np.asarray(a, np.float32)
        t += n


# ---------------------------------------------------------------- group mask and MNI grid
class Grid:
    """The group mask on the 2 mm MNI grid, in the orientation of the BOLD and parameter maps."""

    def __init__(self):
        m, aff, _ = nii(MASK)
        if aff[0, 0] < 0:          # the mask is stored with x reversed
            m = m[::-1]
            aff = aff.copy()
            aff[0, 3] = aff[0, 3] + aff[0, 0] * (m.shape[0] - 1)
            aff[0, 0] = -aff[0, 0]
        self.mask, self.affine, self.shape = m > 0.5, aff, m.shape
        self.ijk = np.argwhere(self.mask)
        self.xyz = nib.affines.apply_affine(aff, self.ijk)
        self.n = len(self.ijk)
        self.net = np.zeros(self.n, int)
        for k, n in enumerate(NETS, 1):
            self.net[self.load(
                f"derivatives/Yeo2011_7Networks_MNI152_FreeSurferConformed2mm_MNI_{n}.nii.gz",
                order=0) > 0.5] = k

    def orient(self, a, aff):
        """Bring a map on the same grid to this orientation."""
        if aff[0, 0] < 0:
            a = a[::-1]
            x0 = aff[0, 3] + aff[0, 0] * (a.shape[0] - 1)
        else:
            x0 = aff[0, 3]
        assert a.shape[:3] == self.shape and abs(x0 - self.affine[0, 3]) < 0.1, (a.shape, x0)
        return a

    def load(self, name, order=None):
        a, aff, _ = nii(name)
        if a.shape[:3] == self.shape and abs(abs(aff[0, 0]) - 2) < 1e-3:
            return self.orient(a, aff)[self.mask]
        return self.sample(a, aff, 0 if order == 0 else 1)

    def sample(self, a, aff, order=1):
        v = nib.affines.apply_affine(np.linalg.inv(aff), self.xyz)
        return ndimage.map_coordinates(np.nan_to_num(a), v.T, order=order, mode="constant")

    def vol(self, v, fill=0.0):
        o = np.full(self.shape, fill, np.float32)
        o[self.mask] = v
        return o


# ---------------------------------------------------------------- T2 space to MNI
def fsl_vox2mm(affine, zooms, shape):
    """FSL's own mm coordinates of a voxel: scaled voxels, x reversed if the affine is not
    left-handed (positive determinant)."""
    m = np.diag([*zooms, 1.0])
    if np.linalg.det(affine[:3, :3]) > 0:
        m[0, 0], m[0, 3] = -zooms[0], zooms[0] * (shape[0] - 1)
    return m


def trilinear(a, v):
    return ndimage.map_coordinates(a, v.T, order=1, mode="constant", cval=0.0, prefilter=False)


class Warp:
    """T2-space maps of one subject at the group-mask voxels: trilinear onto the 1 mm T1w grid
    (flirt -applyxfm), then linear at the points the fMRIPrep transform gives (ants)."""

    def __init__(self, sub, grid, t2aff, t2zoom, t2shape, mat=None):
        d = f"derivatives/sub-{sub}/anat/sub-{sub}_"
        name = d + "desc-fmriprep_T2_to_T1w.mat"
        if mat is None:
            mat = np.loadtxt(io.StringIO(fetch(name).decode()))
        b = fetch(d + "desc-fmriprep_brain_mask.nii.gz")
        i = nib.Nifti1Image.from_bytes(gzip.decompress(b))
        t1aff, t1shape = i.affine, i.shape
        t1zoom = np.array(i.header.get_zooms()[:3], float)
        self.t1 = (t1aff, t1zoom, t1shape)
        pts = self.mni_to_t1(fetch(d + "from-T1w_to-MNI152NLin6Asym_mode-image_xfm.h5"), grid.xyz)
        v1 = nib.affines.apply_affine(np.linalg.inv(t1aff), pts)
        self.v1 = v1
        base = np.floor(v1).astype(int)
        f = v1 - base
        self.w, self.v2 = [], []
        t1_to_t2 = (np.linalg.inv(fsl_vox2mm(t2aff, t2zoom, t2shape)) @ np.linalg.inv(mat)
                    @ fsl_vox2mm(t1aff, t1zoom, t1shape))
        for c in np.ndindex(2, 2, 2):
            c = np.array(c)
            inside = np.all((base + c >= 0) & (base + c < t1shape), 1)
            self.w.append(np.prod(np.where(c, f, 1 - f), 1) * inside)
            self.v2.append(nib.affines.apply_affine(t1_to_t2, base + c))

    @staticmethod
    def mni_to_t1(raw, xyz):
        h = h5py.File(io.BytesIO(raw), "r")["TransformGroup"]
        p = xyz * [-1, -1, 1]                       # RAS to LPS
        for k in sorted(h, key=int)[::-1]:          # ITK applies the last transform first
            kind = h[k]["TransformType"][0].decode()
            if kind.startswith("Displacement"):
                fx, par = h[k]["TransformFixedParameters"][:], h[k]["TransformParameters"][:]
                size = fx[:3].astype(int)
                org, sp, dr = fx[3:6], fx[6:9], fx[9:18].reshape(3, 3)
                disp = par.reshape(*size[::-1], 3)
                v = (p - org) @ np.linalg.inv(dr).T / sp
                p = p + np.stack([ndimage.map_coordinates(disp[..., c], v[:, ::-1].T, order=1,
                                                          mode="nearest") for c in range(3)], 1)
            elif kind.startswith(("Affine", "MatrixOffset", "Euler", "Rigid")):
                a, c = h[k]["TransformParameters"][:], h[k]["TransformFixedParameters"][:3]
                A, t = a[:9].reshape(3, 3), a[9:12]
                p = (p - c) @ A.T + t + c
        return p * [-1, -1, 1]

    def __call__(self, a):
        a = np.nan_to_num(np.asarray(a, np.float32))
        return sum(w * trilinear(a, v) for w, v in zip(self.w, self.v2)).astype(np.float32)


# ---------------------------------------------------------------- PLS
class PLS:
    """Mean-centred PLS for one group and two conditions.

    pyls centres the two condition means on their average and decomposes the 2 x voxels matrix.
    That matrix has rank one: the voxel weights of the first latent variable are the mean paired
    difference d (task minus baseline), its singular value is |d|/sqrt(2). A permutation swaps the
    two conditions within subjects; p = (1 + number of permuted singular values at least as large)
    / (1 + permutations). A bootstrap resamples subjects, aligns the sign, and the bootstrap ratio
    is d over the bootstrap standard error. Signed so that positive means task above baseline."""

    def __init__(self, diff, rng, n_perm=3000, n_boot=3000):
        D = np.asarray(diff, np.float32)
        n = len(D)
        self.d = D.mean(0)
        G = (D.astype(np.float64) @ D.T.astype(np.float64)) / n ** 2
        s = rng.choice([-1.0, 1.0], (n_perm, n))
        self.sv = np.sqrt(np.einsum("ij,jk,ik->i", s, G, s) / 2)
        self.s0 = np.sqrt(G.sum() / 2)
        self.p = (1 + np.sum(self.sv >= self.s0 * (1 - 1e-12))) / (1 + n_perm)
        su = np.zeros(D.shape[1])
        sq = np.zeros(D.shape[1])
        for k in range(0, n_boot, 500):
            m = min(500, n_boot - k)
            w = rng.multinomial(n, np.full(n, 1 / n), m).astype(np.float32) / n
            b = w @ D
            b *= np.sign(b @ self.d)[:, None]
            su += b.sum(0, dtype=np.float64)
            sq += (b.astype(np.float64) ** 2).sum(0)
        se = np.sqrt(np.abs(sq - su ** 2 / n_boot) / (n_boot - 1))
        with np.errstate(divide="ignore", invalid="ignore"):
            self.bsr = np.where(se > 0, self.d / se, 0.0)


def clusters(grid, stat, thr, minvox):
    """+1 and -1 where stat is beyond +-thr in 6-connected clusters of more than minvox voxels."""
    out = np.zeros(grid.n, int)
    for s in (1, -1):
        lab, n = ndimage.label(grid.vol(s * stat > thr) > 0)
        size = np.bincount(lab.ravel())
        keep = size > minvox
        keep[0] = False
        out[keep[lab][grid.mask]] = s
    return out


def pct(task, base):
    with np.errstate(divide="ignore", invalid="ignore"):
        x = (task - base) / base * 100
    x[~np.isfinite(x)] = np.nan
    return x


def nmed(a, axis=0):
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return np.nanmedian(a, axis)


# ---------------------------------------------------------------- semi-quantitative CMRO2
def oef_const(hct):
    return 4 / 3 * 267.61918 * np.pi * 0.264 * (hct / 100) * 0.85 * 3    # code, cell 23


def semi(r2base, bold, cbv, cbf, brmask, hct, o2):
    """OEF and CMRO2 of a task from baseline R2', BOLD change in percent and the task's CBV and CBF
    (equations 2 to 4; caps as in the preprocessing notebook, cell 23). CBF as stored."""
    r2 = np.nan_to_num(r2base - bold / 100 / TE)
    oef = r2 / (oef_const(hct) * np.maximum(cbv, 0) / 100 + 2.2204e-16) * brmask
    cap = max(1.5, 5 * np.nanmedian(oef[brmask]))
    oef = np.where(np.abs(oef) > cap, cap, oef) * brmask
    ca = 0.334 * hct * 55.6 * o2 / 100
    return oef, cbf / 0.75 * oef * ca / 100 * brmask


def implied_bold(r2base, r2task, bold, br):
    """BOLD change in percent that gives the stored semi-quantitative task R2' from the baseline R2'
    (equation 4 inverted), against the change in the deposited BOLD: r, the spread of each, the
    median difference, and every 40th voxel of both."""
    x, y = bold[br], ((r2base - r2task) * 100 * TE)[br]
    k = np.isfinite(x) & np.isfinite(y) & (np.abs(x) < 8) & (np.abs(y) < 8) & (y != 0)
    x, y = x[k], y[k]
    return dict(r=float(np.corrcoef(x, y)[0, 1]), sd_deposited=float(x.std()), sd_implied=float(y.std()),
                median_abs_difference=float(np.median(np.abs(x - y))), points=(x[::40], y[::40]))


def source_of_semi(implied, bold, bold6, z, br):
    """Where does the BOLD change behind the stored CALC semi-quantitative R2' come from? Correlations
    over brain voxels of that implied change with the deposited change (`bold`) and with the change of
    the deposited series smoothed by 6 mm (`bold6`), and, where the stored first-level map has values
    (z > 0), of that z map with each of the three. Returns them and the maps, cut at 8%."""
    ok = br & (implied != 0) & (np.abs(implied) < 8)
    def r(a, b, k):
        k = k & np.isfinite(a) & np.isfinite(b) & (np.abs(b) < 8)
        return float(np.corrcoef(a[k], b[k])[0, 1])
    pos = ok & (z > 0)
    return ({"implied, deposited": r(implied, bold, ok), "implied, smoothed": r(implied, bold6, ok),
             "z, implied": r(z, implied, pos), "z, deposited": r(z, bold, pos),
             "z, smoothed": r(z, bold6, pos)},
            {"implied": np.clip(implied, -8, 8), "smoothed": np.clip(bold6, -8, 8), "z": np.maximum(z, 0)})


# ---------------------------------------------------------------- first-level GLM
def glover(tr, over=16, length=32.0):
    """Glover's haemodynamic response (nilearn's default parameters), sampled at tr / over."""
    t = np.arange(0, length, tr / over)
    h = stats.gamma.pdf(t, 6 / 0.9, scale=0.9) - 0.35 * stats.gamma.pdf(t, 12 / 0.9, scale=0.9)
    return h / h.sum()


def design(onsets, n, tr=1.2, over=16, cutoff=100.0):
    """Block regressors (dict name -> list of (onset, duration)) convolved with Glover's HRF, and a
    cosine basis for the 100 s high-pass filter (Methods, General linear modeling)."""
    h, X, names = glover(tr, over), [], []
    for k, ev in onsets.items():
        u = np.zeros(n * over)
        for o, d in ev:
            u[int(round(o / tr * over)):int(round((o + d) / tr * over))] = 1
        X.append(np.convolve(u, h)[:n * over][::over])
        names.append(k)
    nc = int(np.floor(2 * n * tr / cutoff))
    k = np.arange(1, nc + 1)
    C = np.cos(np.pi / n * (np.arange(n)[:, None] + 0.5) * k)
    return np.column_stack(X), names, np.column_stack([C, np.ones(n)])


def glm(Y, X, contrasts):
    """Least squares with one AR(1) coefficient per voxel, rounded to 0.05 (as nilearn does by
    default to 0.01). Y is time x voxels. Returns {name: (effect, z)}."""
    n, p = X.shape
    pin = np.linalg.pinv(X)
    R = Y - X @ (pin @ Y)
    den = np.einsum("ij,ij->j", R, R)
    with np.errstate(divide="ignore", invalid="ignore"):
        rho = np.nan_to_num(np.einsum("ij,ij->j", R[1:], R[:-1]) / den)
    rho = np.clip(np.round(rho / 0.05) * 0.05, -0.5, 0.95)
    out = {k: (np.zeros(Y.shape[1], np.float32), np.zeros(Y.shape[1], np.float32))
           for k in contrasts}
    for r in np.unique(rho):
        j = rho == r
        W = lambda A: np.vstack([A[:1], A[1:] - r * A[:-1]])
        Xw, Yw = W(X), W(Y[:, j])
        XtX = np.linalg.inv(Xw.T @ Xw)
        B = XtX @ (Xw.T @ Yw)
        E = Yw - Xw @ B
        df = n - np.linalg.matrix_rank(Xw)
        s2 = np.einsum("ij,ij->j", E, E) / df
        for k, c in contrasts.items():
            e = c @ B
            with np.errstate(divide="ignore", invalid="ignore"):
                t = e / np.sqrt(s2 * (c @ XtX @ c))
            t = np.nan_to_num(t)
            z = np.sign(t) * stats.norm.isf(np.maximum(stats.t.sf(np.abs(t), df), 1e-300))
            out[k][0][j], out[k][1][j] = e, z
    return out


def events(sub):
    """Task blocks as (onset, duration); sub-p028 has no events file and takes the order that the
    29 other subjects with four conditions share, which is also the one in the code."""
    n = f"sub-{sub}/func/sub-{sub}_task-all_events.tsv"
    if not has(n):
        n = "sub-p027/func/sub-p027_task-all_events.tsv"
    e = table(n)
    return {k: list(zip(g.onset, g.duration)) for k, g in e.groupby("trial_type")}


def smooth_mask(vol, sig, mask):
    return ndimage.gaussian_filter(np.nan_to_num(vol), sig, truncate=3)[mask]


def contrasts_for(names, extra):
    c = {}
    def v(**k):
        w = np.zeros(len(names) + extra)
        for a, b in k.items():
            w[names.index(a)] = b
        return w
    c["calccontrol"] = v(calc=1)          # CTRL blocks are not modelled: the implicit baseline
    if "mem" in names:
        c["memcontrol"] = v(mem=1)
        c["calcrest"] = v(calc=1, rest=-1)
    return c


def run_glm(Ys, sub, confounds):
    X, names, N = design(events(sub), len(Ys))
    C = np.column_stack(confounds)
    C = (C - C.mean(0)) / (C.std(0) + 1e-9)
    X = np.column_stack([X, C, N])
    return glm(Ys, X, contrasts_for(names, X.shape[1] - len(names)))


def stream_bold(name, mask, sub, sig, wm, csf):
    """Series at the mask's voxels, smoothed series for the GLM, and the CSF, WM and dvars
    confounds. `name` is a file, or a generator like stream4d."""
    g = stream4d(name) if isinstance(name, str) else name
    h, shape = next(g)
    nt, nv = shape[3], int(mask.sum())
    Y, S = np.empty((nt, nv), np.float32), np.empty((nt, nv), np.float32)
    cw, cc = np.zeros(nt), np.zeros(nt)
    for t0, a in g:
        for k in range(a.shape[3]):
            v = np.nan_to_num(a[..., k])
            Y[t0 + k] = v[mask]
            S[t0 + k] = smooth_mask(v, sig, mask)
            cw[t0 + k], cc[t0 + k] = v[wm].mean(), v[csf].mean()
    dv = np.r_[0, np.sqrt(np.mean(np.diff(Y, axis=0) ** 2, 1))]
    return Y, S, [cw, cc, dv]


def put(v, mask):
    o = np.zeros(mask.shape, np.float32)
    o[mask] = v
    return o


def bold_changes(Y, sub, med=None):
    """Percent change per voxel from the baseline's median (method B, voxelwise baseline)."""
    if med is None:
        med = {k: np.median(Y[v], 0) for k, v in vols(sub).items()}
    out = {}
    for task, base in [("calc", "control"), ("mem", "control"), ("calc", "rest")]:
        if task in med and base in med:
            with np.errstate(divide="ignore", invalid="ignore"):
                out[task + base] = np.nan_to_num(100 * (med[task] - med[base]) / med[base])
    return out, med


def nilearn_z(Ys, sub, confounds, cutoff=100.0, tr=1.2):
    """z maps of the same contrasts from nilearn's own design (Glover response, cosine drift) and
    its AR(1) model, as a check of `design` and `glm`."""
    from nilearn.glm.contrasts import compute_contrast
    from nilearn.glm.first_level import make_first_level_design_matrix, run_glm as nl_glm
    ev = pd.DataFrame([dict(onset=o, duration=d, trial_type=k) for k, v in events(sub).items()
                       for o, d in v])
    C = np.column_stack(confounds)
    C = (C - C.mean(0)) / (C.std(0) + 1e-9)
    X = make_first_level_design_matrix(np.arange(len(Ys)) * tr, ev, hrf_model="glover",
                                       drift_model="cosine", high_pass=1 / cutoff, add_regs=C)
    con, out = contrasts_for(list(X.columns), 0), {}
    for i in range(0, Ys.shape[1], 10000):          # in parts, to save memory
        lab, est = nl_glm(Ys[:, i:i + 10000], X.values, noise_model="ar1")
        for k, w in con.items():
            out.setdefault(k, []).append(np.nan_to_num(
                compute_contrast(lab, est, w, stat_type="t").z_score()).astype(np.float32))
    return {k: np.concatenate(v) for k, v in out.items()}


# ---------------------------------------------------------------- rigid motion
class Realign:
    """Rigid head motion of a BOLD series against one reference volume: Gauss-Newton on 15,000
    voxels with strong gradients (inverse compositional, so the Jacobian is computed once). The
    dataset has no motion parameters, which the paper's first-level GLM includes."""

    def __init__(self, ref, zooms, sig=1.0, npts=15000):
        self.z, self.sig = np.asarray(zooms, float), sig
        r = ndimage.gaussian_filter(np.asarray(ref, np.float32), sig)
        g = np.stack(np.gradient(r), -1) / self.z
        self.brain = r > 0.4 * np.percentile(r, 95)
        m = ndimage.binary_dilation(self.brain)
        e = np.zeros_like(m)
        e[2:-2, 2:-2, 2:-2] = True
        idx = np.argwhere(m & e)
        w = np.linalg.norm(g[tuple(idx.T)], axis=1)
        idx = idx[np.argsort(-w)[:npts]]
        self.c = (np.array(r.shape) - 1) / 2 * self.z
        self.x = idx * self.z - self.c                 # mm from the centre
        self.r = r[tuple(idx.T)]
        G = g[tuple(idx.T)]
        J = np.column_stack([G, np.cross(self.x, G)])
        self.J = np.linalg.pinv(np.column_stack([J, self.r]))

    def fit(self, vol, T=None, it=6):
        from scipy.spatial.transform import Rotation
        v = ndimage.gaussian_filter(np.asarray(vol, np.float32), self.sig)
        T = np.eye(4) if T is None else T
        for _ in range(it):
            y = self.x @ T[:3, :3].T + T[:3, 3]
            s = ndimage.map_coordinates(v, ((y + self.c) / self.z).T, order=1, mode="nearest")
            d = self.J @ (s - self.r)
            D = np.eye(4)
            D[:3, :3], D[:3, 3] = Rotation.from_rotvec(d[3:6]).as_matrix(), d[:3]
            T = T @ np.linalg.inv(D)
            if np.abs(d[:3]).max() < 0.002 and np.abs(d[3:6]).max() < 4e-5:
                break
        return T

    def params(self, T):
        from scipy.spatial.transform import Rotation
        return np.r_[T[:3, 3], Rotation.from_matrix(T[:3, :3]).as_rotvec()]

    def sample(self, vol, idx, T, order=1):
        y = (idx * self.z - self.c) @ T[:3, :3].T + T[:3, 3]
        return ndimage.map_coordinates(vol, ((y + self.c) / self.z).T, order=order, mode="nearest")


def motion(name, ref=5):
    """Six motion parameters (mm, rad) and framewise displacement (Power, 50 mm) of a raw series."""
    g = stream4d(name)
    h, shape = next(g)
    R, T, P = None, np.eye(4), []
    for t0, a in g:
        if R is None:
            R = Realign(a[..., ref], h.get_zooms()[:3])
        for k in range(a.shape[3]):
            T = R.fit(a[..., k], T)
            P.append(R.params(T))
    P = np.array(P)
    d = np.abs(np.diff(P, axis=0))
    return P, np.r_[0, d[:, :3].sum(1) + 50 * d[:, 3:].sum(1)]


def raw_in_t2(sub, aff, shape):
    """The raw BOLD series of a subject on its T2-space grid, as a generator like stream4d: each
    volume is realigned to the sixth and sampled once, linearly, through a rigid transform of that
    volume to the T1w image in T2 space (ANTs, mutual information). No distortion or slice-time
    correction. For sub-p067, whose preprocessed BOLD is not in the dataset."""
    import ants
    name = f"sub-{sub}/func/sub-{sub}_task-all_bold.nii.gz"
    t1, t1aff, _ = nii(f"derivatives/sub-{sub}/anat/sub-{sub}_space-T2_T1w.nii")
    g = stream4d(name)
    h, full = next(g)
    eaff, R, T = h.get_best_affine(), None, np.eye(4)
    head = nib.Nifti1Header()
    head.set_data_shape((*shape, full[3]))
    yield head, (*shape, full[3])
    for t0, a in g:
        if R is None:
            ref = a[..., 5]
            R = Realign(ref, h.get_zooms()[:3])
            r = ants.registration(to_ants(t1, t1aff), to_ants(ref, eaff), "Rigid", random_seed=1)
            tx = ants.read_transform(r["fwdtransforms"][0])
            f = np.diag([-1.0, -1.0, 1.0])               # RAS to LPS
            o = np.array(tx.apply_to_point((0, 0, 0)))
            A = np.stack([np.array(tx.apply_to_point(tuple(e))) - o for e in np.eye(3)], 1)
            x = nib.affines.apply_affine(aff, np.argwhere(np.ones(shape)))
            idx = nib.affines.apply_affine(np.linalg.inv(eaff), ((x @ f) @ A.T + o) @ f)
            inside = np.all((idx >= 0) & (idx <= np.array(full[:3]) - 1), 1)
        out = np.zeros((int(np.prod(shape)), a.shape[3]), np.float32)
        for k in range(a.shape[3]):
            T = R.fit(a[..., k], T)
            out[inside, k] = R.sample(a[..., k], idx[inside], T)
        yield t0, out.reshape(*shape, a.shape[3])


# ---------------------------------------------------------------- time-resolved pCASL
def asl_course(sub, cond, cbf, br, aff, masks, warp=None):
    """Median perfusion signal per control-label pair in masks of the T2 space. The series holds 39
    control and then 39 label volumes, and the first of each set is the proton-density image, so 38
    pairs remain. The series is laid on the stored CBF map of the same condition by the translation
    that gives the highest correlation (the headers alone leave an offset of about one slice), and
    each course is scaled so that its mean is the stored map's median in the mask."""
    from scipy.optimize import minimize
    n = [f"derivatives/sub-{sub}/{q}/sub-{sub}_task-{cond}_acq-epi_asl.nii.gz" for q in
         ("qmri", "perf")]
    n = [x for x in n if has(x)]
    if not n:
        return None
    a, aa, _ = nii(n[0])
    if a.ndim != 4 or a.shape[3] != 78:
        return None
    d = np.nan_to_num(a[..., 1:39] - a[..., 40:78])
    mean = d.mean(-1)
    idx = np.argwhere(br)
    v = nib.affines.apply_affine(np.linalg.inv(aa) @ aff, idx)
    y = np.nan_to_num(cbf[br])
    sm = ndimage.gaussian_filter(mean, [1, 1, 0.3])
    f = lambda t, im=sm: -np.corrcoef(ndimage.map_coordinates(im, (v + t).T, order=1,
                                                             mode="nearest"), y)[0, 1]
    g = min(((f(np.array([0, 0, z])), z) for z in np.arange(-2, 2.5, 0.5)))[1]
    t = minimize(f, [0, 0, g], method="Nelder-Mead", options=dict(maxiter=60, xatol=0.02)).x
    out = {"r": -f(t, mean), "shift": t}
    for k, m in masks.items():
        w = m[br]
        if w.sum() < 20:
            continue
        c = np.array([np.median(ndimage.map_coordinates(d[..., i], (v[w] + t).T, order=1,
                                                        mode="nearest")) for i in range(38)])
        out[k] = c / c.mean() * np.median(cbf[br][w]) / 0.75
    if warp is not None:           # every second voxel of the group mask, for group-level areas
        out["mni"] = np.stack([warp(put(ndimage.map_coordinates(d[..., i], (v + t).T, order=1,
                     mode="nearest"), br))[::2] for i in range(38)]).astype(np.float16)
    return out


# ---------------------------------------------------------------- one subject
def participants():
    return table("participants.tsv").set_index("participant_id")


def tissue(grid):
    """White matter and central CSF in MNI space from the template the dataset holds, for the two
    confound series of the first-level GLM."""
    a, aff, _ = nii("derivatives/MNI152_T1_2mm.nii.gz")
    a = grid.orient(a, aff)
    x = np.stack(np.meshgrid(*[np.arange(s) for s in a.shape], indexing="ij"), -1)
    x = nib.affines.apply_affine(grid.affine, x)
    mid = (abs(x[..., 0]) < 50) & (abs(x[..., 1] + 15) < 60) & (x[..., 2] > 0) & (x[..., 2] < 50)
    wm = ndimage.binary_erosion((a > 7600) & (a < 9000) & mid, iterations=2)
    csf = (a < 4200) & (abs(x[..., 0]) < 28) & (x[..., 1] > -45) & (x[..., 1] < 32) & (
        x[..., 2] > 4) & (x[..., 2] < 28)
    return wm, ndimage.binary_erosion(csf)


def grey_matter(sub, t2aff, t2zoom, t2shape, mat, br):
    """Grey matter in T2 space (probability of at least 0.5). 23 subjects have the map in the
    dataset. For the other 17, three intensity classes of the brain-extracted T1w image, which the
    dataset holds, after a smooth bias correction, at a threshold of 0.7, where the mask has the
    same size as the stored ones in the subjects that have both (the notebook prints both sizes and
    the Dice of each). Returns (mask, 'stored' or 'segmented', (Dice, stored size, segmented size) in the brain)."""
    b = f"derivatives/sub-{sub}/qmri/sub-{sub}_space-T2_GM"
    seg = segment_gm(sub, t2aff, t2zoom, t2shape, mat) >= 0.7
    if has(b + ".nii"):
        g = np.nan_to_num(nii(b + ".nii")[0]) >= 0.5
        x, y = g & br, seg & br
        return g, "stored", (2 * (x & y).sum() / (x.sum() + y.sum()), int(x.sum()), int(y.sum()))
    return seg, "segmented", None


def segment_gm(sub, t2aff, t2zoom, t2shape, mat):
    a, aff, zoom = nii(f"derivatives/sub-{sub}/anat/sub-{sub}_desc-fmriprep_T1w_brain.nii.gz")
    m = a > 0
    s2 = (slice(None, None, 2),) * 3
    bias = np.ones_like(a[s2])
    x, mm = a[s2], m[s2]
    for _ in range(4):
        y = x / bias
        p, mu = gmm3(y[mm])
        full = np.zeros((3, *x.shape), np.float32)
        full[:, mm] = p
        pred = np.tensordot(mu, full, 1)
        w = (full[1] + full[2]) * mm
        num = ndimage.gaussian_filter(np.where(mm, x, 0) * w, 12)
        den = ndimage.gaussian_filter(pred * w, 12)
        bias = np.where(den > 1e-3 * den.max(), num / np.maximum(den, 1e-9), 1)
    big = ndimage.zoom(bias, np.array(a.shape) / bias.shape, order=1)
    y = a / np.maximum(big, 1e-3)
    p, _ = gmm3(y[m])
    gm = np.zeros(a.shape, np.float32)
    gm[m] = p[1]
    v = np.stack(np.meshgrid(*[np.arange(s) for s in t2shape], indexing="ij"), -1).reshape(-1, 3)
    M = np.linalg.inv(fsl_vox2mm(aff, zoom, a.shape)) @ mat @ fsl_vox2mm(t2aff, t2zoom, t2shape)
    gm = ndimage.gaussian_filter(gm, 0.7)
    return trilinear(gm, nib.affines.apply_affine(M, v)).reshape(t2shape)


def gmm3(y, it=40):
    """Three Gaussians fitted to an intensity histogram; class probabilities of each value."""
    lo, hi = np.percentile(y, [0.5, 99.5])
    h, e = np.histogram(np.clip(y, lo, hi), 256)
    x = (e[1:] + e[:-1]) / 2
    mu = np.percentile(y, [8, 40, 80])
    sd = np.full(3, (hi - lo) / 10)
    w = np.array([0.2, 0.45, 0.35])
    for _ in range(it):
        L = w[:, None] * stats.norm.pdf(x, mu[:, None], sd[:, None]) + 1e-12
        L /= L.sum(0)
        N = (L * h).sum(1)
        mu = (L * h * x).sum(1) / N
        sd = np.sqrt((L * h * (x - mu[:, None]) ** 2).sum(1) / N) + 1e-6
        w = N / N.sum()
    idx = np.clip(((np.clip(y, lo, hi) - lo) / (hi - lo) * 255).astype(int), 0, 255)
    return L[:, idx], mu


def fit_mat(sub, t2):
    """FLIRT matrix for sub-p029, whose file is missing: the rigid transform that turns the T2-space
    T2 map into the T1w-space one, both of which the dataset holds."""
    from scipy.optimize import least_squares
    a, aff, zoom = t2
    b, baff, bz = nii(qmri(sub, "space-T1w_T2map"))
    rng = np.random.default_rng(seed("sub-p029-matrix"))
    cand = np.argwhere((b > 40) & (b < 120))
    v = cand[rng.choice(len(cand), 20000, replace=False)]
    y = b[tuple(v.T)]
    F2, F1 = fsl_vox2mm(aff, zoom, a.shape), fsl_vox2mm(baff, bz, b.shape)
    m0 = F1 @ np.linalg.inv(baff) @ aff @ np.linalg.inv(F2)        # both images in scanner space
    a = np.nan_to_num(a)
    c = (F1 @ np.r_[v.mean(0), 1])[:3]

    def mat(p):
        from scipy.spatial.transform import Rotation
        M = np.eye(4)
        M[:3, :3] = Rotation.from_rotvec(p[:3] / 50).as_matrix()
        M[:3, 3] = p[3:] + c - M[:3, :3] @ c
        return M @ m0

    def res(p, img):
        w = nib.affines.apply_affine(np.linalg.inv(F2) @ np.linalg.inv(mat(p)) @ F1, v)
        return trilinear(img, w) - y
    p = np.zeros(6)
    for s in (2.0, 1.0, 0):
        img = ndimage.gaussian_filter(a, s) if s else a
        p = least_squares(res, p, args=(img,), loss="soft_l1", f_scale=5, diff_step=1e-2).x
    return mat(p), np.corrcoef(res(p, a) + y, y)[0, 1]


NATIVE_PARS = ["cbf", "cmro2", "oef", "T2Smap", "cbv", "R2prime"]


def load_subject(sub, grid, wm, csf, part):
    """Everything the analyses need from one main-study subject, as small arrays."""
    t0 = time.time()
    row = part.loc["sub-" + sub]
    hct, o2 = float(row.Hct), float(row.O2sat)
    conds = ["rest", "control", "mem", "calc"] if sub in P30 else ["control", "calc"]
    T = {}
    T2map, aff, zoom = nii(qmri(sub, "space-T2_T2map"))
    T["T2map"] = T2map
    for c in conds:
        for p in ["cbf", "R2prime", "oef", "T2Smap"]:
            T[c, p] = nii(qmri(sub, f"task-{c}_space-T2_{p}"))[0]
        if c == "calc":
            T[c, "cmro2"] = nii(qmri(sub, "task-calc_space-T2_desc-CBV_cmro2"))[0]
            T[c, "cbv"] = nii(qmri(sub, "task-calc_space-T2_cbv"))[0]
            if sub in P30:          # OEF with the surrogate CALC blood volume
                T[c, "oef"] = nii(qmri(sub, "task-calc_space-T2_desc-CBV_oef"))[0]
        else:
            n = f"derivatives/sub-{sub}/qmri/sub-{sub}_task-{c}_space-T2_desc-orig_cmro2"
            if has(n + ".nii") or has(n + ".nii.gz"):
                T[c, "cmro2"] = nii(first(n + ".nii", n + ".nii.gz"))[0]
            if c == "control":
                T[c, "cbv"] = nii(qmri(sub, "task-control_space-T2_cbv"))[0]
    br = nii(f"derivatives/sub-{sub}/anat/sub-{sub}_BrMsk_CSF.nii")[0] > 0.5
    ca = 0.334 * hct * 55.6 * o2 / 100
    for c in conds:                 # sub-p058 has no T2-space CTRL CMRO2: same formula
        if (c, "cmro2") not in T:
            T[c, "cmro2"] = T[c, "cbf"] / 0.75 * T[c, "oef"] * ca / 100 * br
    out = dict(sub=sub, hct=hct, o2=o2, check={})
    mat = None
    if not has(f"derivatives/sub-{sub}/anat/sub-{sub}_desc-fmriprep_T2_to_T1w.mat"):
        mat, out["check"]["mat_r"] = fit_mat(sub, (T2map, aff, zoom))
    else:
        mat = np.loadtxt(io.StringIO(
            fetch(f"derivatives/sub-{sub}/anat/sub-{sub}_desc-fmriprep_T2_to_T1w.mat").decode()))
    warp = Warp(sub, grid, aff, zoom, T2map.shape, mat)
    out["warp"], out["mat"] = None, mat

    # BOLD in T2 space
    tb = f"derivatives/sub-{sub}/func/sub-{sub}_task-all_space-T2_desc-preproc_bold.nii.gz"
    gm, out["gm_source"], out["gm_dice"] = grey_matter(sub, aff, zoom, T2map.shape, mat, br)
    flat = {}
    if has(tb):
        m = br
        # confound regions in T2 space: long T2 for CSF, white matter from the T2 map and GM
        csf2 = ndimage.binary_erosion(np.nan_to_num(T2map) > 130) & br
        wm2 = ndimage.binary_erosion(br & ~gm & (T2map < 80) & (T2map > 40), iterations=2)
        if csf2.sum() < 20:
            csf2 = (np.nan_to_num(T2map) > 120) & br
        sig = 6 / 2.3548 / zoom
        Y, S, conf = stream_bold(tb, m, sub, sig, wm2, csf2)
        ch, med = bold_changes(Y, sub)
        P, fd = motion(f"sub-{sub}/func/sub-{sub}_task-all_bold.nii.gz")
        moving = [*P.T, fd]
        out["fd"], out["n_vols"] = float(fd.mean()), len(Y)
        g = run_glm(S, sub, conf + moving)
        NL = {"nilearn": nilearn_z(S, sub, conf + moving), "nilearn, no motion": nilearn_z(S, sub, conf)}
        del S
        t2med, scale2 = med, np.median(Y, 0)
        B = {k: np.zeros(T2map.shape, np.float32) for k in ch}
        Z = {k: np.zeros(T2map.shape, np.float32) for k in g}
        for k in ch:
            B[k][m] = ch[k]
        for k in g:
            Z[k][m] = g[k][1]
    else:                          # sub-p067: BOLD change from the stored R2' of CALC (equation 4)
        r2s = nii(qmri(sub, "task-calc_space-T2_desc-semi-quant_R2prime"))[0]
        B = {"calccontrol": np.nan_to_num((T["control", "R2prime"] - r2s) * 100 * TE)}
        Z, Y, NL = {}, None, {}
    # semi-quantitative maps ("semi"): computed for every contrast with equations 2 to 4 from the
    # deposited BOLD. The stored ones against CTRL ("storedsemi") rest on another BOLD change in
    # all subjects but sub-p029 (finding-semi-maps), and are kept as a second reading.
    for c, d in [("calc", "-corrected"), ("mem", "")]:
        if c in conds:
            o, cm = semi(T["control", "R2prime"], B[c + "control"],
                         T["calc" if c == "calc" else "control", "cbv"], T[c, "cbf"], br, hct, o2)
            b = (f"derivatives/sub-{sub}/qmri/sub-{sub}_task-{c}_base-control_space-T2_"
                 f"desc-semi-quant{d}_")
            for p, x in [("oef", o), ("cmro2", cm)]:
                n = [b + p + e for e in (".nii", ".nii.gz") if has(b + p + e)]
                T["semi", c + "control", p] = x
                T["storedsemi", c + "control", p] = nii(n[0])[0] if n else x
                if n:
                    y = T["storedsemi", c + "control", p]
                    k = gm & br & np.isfinite(x) & np.isfinite(y)
                    out["check"][f"semi_{c}_{p}"] = (float(np.corrcoef(x[k], y[k])[0, 1]),
                                                     float(np.median(np.abs(x[k] - y[k]))))
            # the BOLD change that the stored task R2' implies (equation 4), against the deposited BOLD
            n = f"derivatives/sub-{sub}/qmri/sub-{sub}_task-{c}_space-T2_desc-semi-quant_R2prime"
            n = [n + e for e in (".nii", ".nii.gz") if has(n + e)]
            if n and Y is not None:
                out.setdefault("implied", {})[c] = implied_bold(
                    T["control", "R2prime"], nii(n[0])[0], B[c + "control"], br)
                if c == "calc":        # is it a smoothed BOLD, or the one of the stored z maps?
                    b_ = {q: ndimage.gaussian_filter(put(med[q], br), sig) for q in ("calc", "control")}
                    d6 = bold_changes(None, sub, b_)[0]["calccontrol"] * br
                    y_ = np.nan_to_num((T["control", "R2prime"] - nii(n[0])[0]) * 100 * TE) * br
                    z_ = nii(f"derivatives/sub-{sub}/func/sub-{sub}_1stlevel_calccontrol_space-T2.nii.gz")[0]
                    out["source"], src = source_of_semi(y_, B["calccontrol"], d6, z_, br)
    if sub in P30:
        o, cm = semi(T["rest", "R2prime"], B["calcrest"], T["calc", "cbv"], T["calc", "cbf"], br,
                     hct, o2)
        T["semi", "calcrest", "cmro2"], T["semi", "calcrest", "oef"] = cm, o
    # Davis model in T2 space needs M per subject (figs7): venous R2' of CTRL
    excl = native_exclusion(T, conds)
    good = gm & br & ~excl["control"]
    k = oef_const(hct)
    Mf = TE * k * T["control", "cbv"] * 0.7 / 100 * T["control", "oef"]
    out["M"] = float(np.nanmedian(Mf[good & (Mf > 0)]) * 100)

    # ---- MNI, group-mask voxels
    M = {}
    for key, a in T.items():
        M[key] = warp(a)
    M["kept"] = warp((br & ~excl["control"]).astype(np.float32))    # method G's exclusions, CTRL
    for k_, b in B.items():
        M["boldT2", k_] = warp(b)
    # Davis: ratio computed in T2 space for a few alphas around the group value (see notebook)
    with np.errstate(divide="ignore", invalid="ignore"):
        fr = T["calc", "cbf"] / T["control", "cbf"]
        for al in DAVIS_ALPHA:
            r = (((out["M"] - B["calccontrol"]) / (out["M"] * fr ** (al - 1.3))) ** (1 / 1.3))
            M["davis", round(al, 3)] = warp(np.nan_to_num(T["control", "cmro2"] * r * br,
                                                          posinf=0, neginf=0))
    if "source" in out:                # the same maps in MNI space, to compare subjects with each other
        for q, a in src.items():
            M["source", q] = warp(a)
    for p in ["cbf", "R2prime", "oef", "cbv", "T2Smap"]:
        M["stored", p] = grid.load(qmri(sub, f"task-control_space-MNI152_{p}"))
        out["check"]["warp_" + p] = float(np.corrcoef(M["stored", p], M["control", p])[0, 1])
        del M["stored", p]

    # ---- native space summaries
    out["native"] = native(sub, T, B, Z, Y, br, gm & br, excl, conds)
    out["zcheck"], Zs = {}, {}
    for c in Z:
        z0 = nii(f"derivatives/sub-{sub}/func/sub-{sub}_1stlevel_{c}_space-T2.nii.gz")[0]
        a_, b_ = z0 > 2.5, Z[c] > 2.5
        Zs[c] = z0
        out["zcheck"][c] = (float(np.corrcoef(z0[br & (z0 > 0)], Z[c][br & (z0 > 0)])[0, 1]),
                            float(2 * (a_ & b_).sum() / max(1, a_.sum() + b_.sum())),
                            float(z0.min()), int(a_.sum()), int(b_.sum()))
    out["native"] += native(sub, T, B, Zs, Y, br, gm & br, excl, conds, signs=[(1, "storedpos")])
    for lab, thr in [("neg3.1", 3.1), ("neg4", 4.0)]:          # stricter negative masks
        out["native"] += native(sub, T, B, Z, Y, br, gm & br, excl, conds, signs=[(-1, lab)],
                                thr=thr)
    out["shared"] = {}
    for lab, z in NL.items():                                   # the same areas from nilearn's GLM
        zv = {c: put(v, br) for c, v in z.items()}
        r = [(1, lab + " pos"), (-1, lab + " neg")]
        for q in r:
            out["native"] += native(sub, T, B, zv, Y, br, gm & br, excl, conds, signs=[q])
        for c in zv:
            out["shared"][c, lab + ", own"] = (float(np.corrcoef(zv[c][br], Z[c][br])[0, 1]), *overlap(
                (zv[c] < -2.5) & br, (Z[c] < -2.5) & br))
    for c in Z:                    # my negative areas against the stored positive ones
        g_ = gm & br
        out["shared"][c, "stored pos, own neg"] = (int(((Zs[c] > 2.5) & (Z[c] < -2.5) & g_).sum()),
            int(((Z[c] < -2.5) & g_).sum()), int(((Zs[c] > 2.5) & g_).sum()))
    if sub in RAW_BOLD:            # sub-p067 from its raw BOLD; the others to check the procedure
        csf2 = ndimage.binary_erosion(np.nan_to_num(T2map) > 130) & br
        wm2 = ndimage.binary_erosion(br & ~gm & (T2map < 80) & (T2map > 40), iterations=2)
        if csf2.sum() < 20:
            csf2 = (np.nan_to_num(T2map) > 120) & br
        Yr, Sr, cr = stream_bold(raw_in_t2(sub, aff, T2map.shape), br, sub, 6 / 2.3548 / zoom, wm2, csf2)
        P, fd = motion(f"sub-{sub}/func/sub-{sub}_task-all_bold.nii.gz")
        chr_, medr = bold_changes(Yr, sub)
        zr = {k: put(v[1], br) for k, v in run_glm(Sr, sub, cr + [*P.T, fd]).items()}
        del Sr
        Br = {k: put(v, br) for k, v in chr_.items()}
        rr = {"fd": float(fd.mean())}
        for q in [(1, "rawpos"), (-1, "rawneg")]:
            rr.setdefault("native", []).extend(native(sub, T, Br, zr, Yr, br, gm & br, excl, conds, signs=[q]))
        for c in medr:
            M["rawmed", c] = warp(put(medr[c], br))
        M["rawbold", "calccontrol"] = warp(Br["calccontrol"])
        rr["single"] = {c: float(np.median(M["rawmed", c])) for c in medr}
        k = gm & br & (np.abs(B["calccontrol"]) < 10) & (np.abs(Br["calccontrol"]) < 10)
        rr["r_change"] = float(np.corrcoef(Br["calccontrol"][k], B["calccontrol"][k])[0, 1])
        if Z:
            rr["r_z"] = float(np.corrcoef(zr["calccontrol"][br], Z["calccontrol"][br])[0, 1])
            rr["dice_neg"] = overlap((zr["calccontrol"] < -2.5) & br, (Z["calccontrol"] < -2.5) & br)[0]
            rr["dice_pos"] = overlap((zr["calccontrol"] > 2.5) & br, (Z["calccontrol"] > 2.5) & br)[0]
        out["raw"] = rr
        del Yr
    if Z:
        good = lambda c: gm & br & ~excl["control"] & ~excl[c]
        mk = {"CALC-positive": good("calc") & (Zs["calccontrol"] > 2.5),
              "CALC-negative": good("calc") & (Z["calccontrol"] < -2.5)}
        if "mem" in conds:
            mk["MEM-positive"] = good("mem") & (Zs["memcontrol"] > 2.5)
        out["asl"] = {c: asl_course(sub, c, T[c, "cbf"], br, aff, mk, warp) for c in conds
                      if c != "rest"}
        out["zmap"] = (Zs["calccontrol"].astype(np.float16), Z["calccontrol"].astype(np.float16))
    del Y
    # ---- MNI BOLD
    mb = f"derivatives/sub-{sub}/func/sub-{sub}task-all_space-MNI152_res-2_desc-preproc_bold.nii.gz"
    try:
        mni = stream_bold(mb, grid.mask, sub, 6 / 2.3548 / 2, wm, csf) if has(mb) else None
    except EOFError:               # sub-p051: the gzip file in the snapshot is cut short
        mni = None
        out["truncated"] = mb
    if mni:
        Y, S, conf = mni
        ch, med = bold_changes(Y, sub)
        V = vols(sub)
        for k_, b in ch.items():
            M["bold", k_] = b.astype(np.float32)
        for c, v in V.items():
            M["boldmed", c] = med[c].astype(np.float32)
        out["single"] = {c: float(np.median(Y[v])) for c, v in V.items() if c in ("control", "rest")}
        g = run_glm(S, sub, conf + moving)
        scale = np.median(Y, 0)
        for k_, (e, z) in g.items():
            M["beta", k_] = e / np.where(scale > 0, scale, np.nan) * 100
        sd = Y.std(0)
        out["tsnr_med"] = float(np.nanmedian(Y.mean(0) / np.where(sd > 0, sd, np.nan)))
    elif Z:                        # sub-p051: condition medians and effects of the T2-space series
        up = lambda v: warp(put(v, br))
        for c in t2med:
            M["boldmed", c] = up(t2med[c])
        ch, _ = bold_changes(None, sub, {c: M["boldmed", c] for c in t2med})
        for k_, b in ch.items():
            M["bold", k_] = b.astype(np.float32)
        out["single"] = {c: float(np.median(M["boldmed", c])) for c in t2med
                         if c in ("control", "rest")}
        for k_, (e, z) in g.items():
            M["beta", k_] = up(np.nan_to_num(e / np.where(scale2 > 0, scale2, np.nan) * 100))
    else:
        M["bold", "calccontrol"] = M["boldT2", "calccontrol"]
    out["mni"] = {k: np.asarray(v, np.float32) for k, v in M.items()}
    out["seconds"] = time.time() - t0
    return out


DAVIS_ALPHA = [0.30, 0.34, 0.38, 0.42, 0.46]


RAW_BOLD = ("p067", "p066", "p068")       # the last two have both the raw and the preprocessed BOLD


def overlap(a, b):
    """Dice, and the sizes of the two masks."""
    return float(2 * (a & b).sum() / max(1, a.sum() + b.sum())), int(a.sum()), int(b.sum())


def native_exclusion(T, conds):
    """Voxels left out in native space, per condition (method G): T2 > 90 ms, R2' > 9 per s,
    CBV > 10%, OEF > 0.9, CBF > 90 ml/100g/min (after the code's scaling), T2* > 90 ms. Values at or
    below zero and missing values are left out too, as the code keeps values above zero."""
    ex = {}
    for c in conds:
        cbv = T["calc", "cbv"] if c == "calc" else T["control", "cbv"]
        with np.errstate(invalid="ignore"):
            ex[c] = ~((T["T2map"] <= 90) & (T[c, "R2prime"] <= 9) & (cbv <= 10)
                      & (T[c, "oef"] <= 0.9) & (T[c, "cbf"] / 0.75 <= 90) & (T[c, "T2Smap"] <= 90)
                      & (T[c, "cbf"] > 0) & (T[c, "R2prime"] > 0) & (cbv > 0))
    return ex


def native(sub, T, B, Z, Y, br, gm, excl, conds, signs=((1, "pos"), (-1, "neg")),
           thr=2.5):
    """Rows of native-space summaries: grey matter means (Table 1) and ROI medians (method G)."""
    rows = []
    for c in conds if len(signs) == 2 else []:
        ok = gm & ~excl[c]
        for p in NATIVE_PARS:
            if (c, p) in T:
                x = T[c, p][ok]
                rows.append(dict(sub=sub, roi="GM", cond=c, par=p, median=float(np.nanmedian(x)),
                                 mean=float(np.nanmean(x[x > 0])), n=int(ok.sum())))
    V = vols(sub)
    for con in Z:
        task, base = ("calc", "control") if con == "calccontrol" else (
            ("mem", "control") if con == "memcontrol" else ("calc", "rest"))
        for sgn, name in signs:
            # voxels valid in both conditions of the contrast
            ok = gm & ~excl[task] & ~excl[base] & (sgn * Z[con] > thr)
            n = int(ok.sum())
            for c in (base, task):
                for p in NATIVE_PARS:
                    if (c, p) in T:
                        rows.append(dict(sub=sub, roi=con + "_" + name, cond=c, par=p, n=n,
                                         median=float(np.nanmedian(T[c, p][ok])) if n else np.nan,
                                         mean=float(np.nanmean(T[c, p][ok])) if n else np.nan))
            rows.append(dict(sub=sub, roi=con + "_" + name, cond=task, par="bold_vox", n=n,
                             median=float(np.median(B[con][ok])) if n else np.nan, mean=np.nan))
            r = np.nan
            if n:                     # median over the ROI at each volume first (code)
                ts = np.median(Y[:, ok[br]], 1)
                b0 = np.median(ts[V[base]])
                r = float(np.median(100 * (ts[V[task]] - b0) / b0))
            rows.append(dict(sub=sub, roi=con + "_" + name, cond=task, par="bold_roi", n=n,
                             median=r, mean=np.nan))
    return rows


# ---------------------------------------------------------------- replication study
def to_ants(a, aff):
    import ants
    z = np.linalg.norm(aff[:3, :3], axis=0)
    f = np.diag([-1.0, -1.0, 1.0])
    return ants.from_numpy(np.nan_to_num(np.asarray(a, np.float32)), origin=list(f @ aff[:3, 3]),
                           spacing=list(z), direction=f @ aff[:3, :3] / z)


def load_replication(sub, grid, k=1):
    """Maps of one replication subject (own low-resolution space, as deposited) at the group mask's
    voxels. The dataset holds no T1w-to-MNI transform for these subjects: the raw T1w image is
    registered to the dataset's MNI152 2 mm template with ANTs (rigid, affine, SyN), the
    low-resolution T1w to the raw one with a rigid transform, and both are applied in one linear
    interpolation. sub-r079's raw T1w cannot be read, so its low-resolution T1w goes straight to MNI.
    `k` is the seed of the registration."""
    import ants
    os.environ["ANTS_RANDOM_SEED"] = str(k)
    t0 = time.time()
    b = f"derivatives/sub-{sub}/"
    q = b + f"qmri/sub-{sub}_task-"
    M, maff, _ = nii("derivatives/MNI152_T1_2mm.nii.gz")
    fixed = to_ants(M, maff)
    L, laff, _ = nii(b + f"anat/sub-{sub}_space-lowres_T1w.nii.gz")
    low = to_ants(L, laff)
    raw = f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"
    try:
        T, taff, _ = nii(raw)
        mov, used = ants.resample_image(to_ants(T, taff), (1.5, 1.5, 1.5)), "raw"
    except requests.HTTPError:
        mov, used = low, "lowres"
    mov = ants.n4_bias_field_correction(mov, shrink_factor=4)
    r = ants.registration(fixed, mov, "SyN", random_seed=k)
    tf = list(r["fwdtransforms"])
    if used == "raw":
        tf += ants.registration(mov, low, "Rigid", random_seed=k)["fwdtransforms"]
    warp = lambda a: grid.orient(ants.apply_transforms(fixed, to_ants(a, laff), tf).numpy(),
                                 maff)[grid.mask].astype(np.float32)
    o = {}
    for c in ("control", "calc"):
        for p in ("cbf", "cmro2"):
            o[c, p] = warp(nii(q + f"{c}_space-lowres_{p}.nii.gz")[0])
    o["semi", "cmro2"] = warp(nii(q + "calc_base-control_space-lowres_desc-semi-quant_cmro2.nii.gz")[0])
    o["bold", "deposited"] = warp(nii(b + f"func/sub-{sub}_task-calccontrol_space-lowres_BOLD_"
                                      "percchange.nii.gz")[0])
    g = stream4d(b + f"func/sub-{sub}_task-locmem_space-lowres_desc-preproc_bold.nii.gz")
    next(g)
    V = {c: VOL4[c] for c in ("control", "calc")}
    Y = {c: [] for c in V}
    cut = None
    try:
        for t, a in g:
            for k in range(a.shape[3]):
                for c, v in V.items():
                    if t + k in v:
                        Y[c].append(a[..., k])
    except EOFError:               # sub-r076: the gzip file in the snapshot is cut short
        cut = t + a.shape[3]
    o["boldmed", "control"] = warp(np.median(np.stack(Y["control"]), 0))
    if cut:                        # level from the CTRL volumes that can be read, change as deposited
        o["boldmed", "calc"] = o["boldmed", "control"] * (1 + o["bold", "deposited"] / 100)
    else:
        o["boldmed", "calc"] = warp(np.median(np.stack(Y["calc"]), 0))
    t1 = grid.orient(r["warpedmovout"].numpy(), maff)[grid.mask]
    return dict(sub=sub, maps=o, t1=used, cut=cut, t1_r=float(np.corrcoef(
        t1, grid.orient(M, maff)[grid.mask])[0, 1]), seconds=time.time() - t0)


# ---------------------------------------------------------------- control study
def _aligned(name, R=None, idx=None):
    """One raw series at the brain voxels of a reference volume, after rigid realignment."""
    g = stream4d(name)
    h, shape = next(g)
    T, P, Y = np.eye(4), [], None
    for t0, a in g:
        if R is None:
            R = Realign(a[..., 5], h.get_zooms()[:3])
            idx = np.argwhere(ndimage.binary_fill_holes(ndimage.binary_opening(R.brain)))
        if Y is None:
            Y = np.empty((shape[3], len(idx)), np.float32)
        for k in range(a.shape[3]):
            T = R.fit(a[..., k], T)
            P.append(R.params(T))
            Y[t0 + k] = R.sample(a[..., k], idx, T)
    return Y, np.array(P), R, idx


def task_blocks(name):
    """Blocks of an events file, by condition, without CTRL (the implicit baseline)."""
    e = table(name)
    return {k: list(zip(g.onset.astype(float), g.duration.astype(float)))
            for k, g in e.groupby("trial_type")}


LONG_CUTOFF = 480.0      # s; the paper's 100 s would remove 3-min blocks, whose cycle is 240 s


def control_tissue(sub, ref, eaff, grid, wm, csf):
    """Grey matter (the group mask), white matter and CSF at the BOLD voxels of a control-study
    subject: MNI to the raw T1w (ANTs SyN, as for the replication study), and T1w to the reference
    BOLD volume (rigid)."""
    import ants
    M, maff, _ = nii("derivatives/MNI152_T1_2mm.nii.gz")
    T, taff, _ = nii(f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz")
    mov = ants.n4_bias_field_correction(ants.resample_image(to_ants(T, taff), (1.5, 1.5, 1.5)),
                                        shrink_factor=4)
    r = ants.registration(to_ants(M, maff), mov, "SyN", random_seed=1)
    epi = to_ants(ref, eaff)
    q = ants.registration(epi, mov, "Rigid", random_seed=1)
    tf, inv = [*q["fwdtransforms"], *r["invtransforms"]], [False, True, False]
    get = lambda m: ants.apply_transforms(epi, to_ants(m.astype(np.float32), grid.affine), tf,
                                          whichtoinvert=inv).numpy()
    t1 = grid.orient(r["warpedmovout"].numpy(), maff)[grid.mask]
    return get(grid.mask) > 0.5, get(wm) > 0.5, get(csf) > 0.5, float(
        np.corrcoef(t1, grid.orient(M, maff)[grid.mask])[0, 1])


def load_control(sub, grid, wm, csf, pre=20, post=170):
    """Control study, one subject: z maps from the 30-s (localizer) and the 3-min (longblock) runs,
    and the median BOLD time course of the 3-min blocks in each mask. The dataset holds only raw
    data for this study, so the series are realigned here, without distortion correction. Masks
    "3-min" and "30-s" have no grey matter limit and no CSF and WM confounds. Those with "GM" have
    both (method G), and "3-min GM, 100 s" also the 100 s filter of the Methods. `pre` and `post` are in volumes around block onset."""
    t0 = time.time()
    b = f"sub-{sub}/func/sub-{sub}_task-"
    tr = 1.2
    Yl, Pl, R, idx = _aligned(b + "longblock_bold.nii.gz")
    runs = {"3-min": ("longblock", Yl, Pl, LONG_CUTOFF)}
    if has(b + "localizer_bold.nii.gz"):
        Ys, Ps, _, _ = _aligned(b + "localizer_bold.nii.gz", R, idx)
        runs["30-s"] = ("localizer", Ys, Ps, 100.0)
    sig = 6 / 2.3548 / R.z
    vol = np.zeros(R.brain.shape, np.float32)
    vol[tuple(idx.T)] = 1
    norm = ndimage.gaussian_filter(vol, sig)[tuple(idx.T)]
    out = dict(sub=sub, n_vols={k: len(v[1]) for k, v in runs.items()}, n_voxels=len(idx), masks={},
               course={}, blocks={}, fd={})
    masks = {}
    g = stream4d(b + "longblock_bold.nii.gz")
    h, _ = next(g)
    ref = next(g)[1][..., 5]
    g.close()
    gmv, wmv, csfv, out["t1_r"] = control_tissue(sub, ref, h.get_best_affine(), grid, wm, csf)
    gmv, wmv, csfv = [x[tuple(idx.T)] for x in (gmv, wmv, csfv)]
    out["tissue"] = dict(gm=int(gmv.sum()), wm=int(wmv.sum()), csf=int(csfv.sum()))
    for k, (task, Y, P, cut) in runs.items():
        ev = task_blocks(b + task + "_events.tsv")
        ev = {c: [(o, d) for o, d in v if o + d <= len(Y) * tr + 1] for c, v in ev.items()
              if c in ("calc", "mem")}
        d = np.abs(np.diff(P, axis=0))
        fd = np.r_[0, d[:, :3].sum(1) + 50 * d[:, 3:].sum(1)]
        out["fd"][k] = float(fd.mean())
        S = np.empty_like(Y)
        for t in range(len(Y)):
            vol[tuple(idx.T)] = Y[t]
            S[t] = ndimage.gaussian_filter(vol, sig)[tuple(idx.T)] / norm
        dv = np.r_[0, np.sqrt(np.mean(np.diff(Y, axis=0) ** 2, 1))]
        tis = [Y[:, x].mean(1) for x in (wmv, csfv) if x.sum() >= 10]
        todo = [(k, cut, []), (k + " GM", cut, tis)]
        if k == "3-min":
            todo.append((k + " GM, 100 s", 100.0, tis))
        for lab, cu, more in todo:
            X, names, N = design(ev, len(Y), cutoff=cu)
            C = np.column_stack([P, fd, dv, *more])
            C = (C - C.mean(0)) / (C.std(0) + 1e-9)
            X = np.column_stack([X, C, N])
            c = {n: (np.arange(X.shape[1]) == names.index(n)).astype(float) for n in names}
            z = {n: v[1] for n, v in glm(S, X, c).items()}
            masks[lab] = {"CALC-positive": z["calc"] > 2.5, "CALC-negative": z["calc"] < -2.5,
                          "MEM-positive": z["mem"] > 2.5}
            if lab != k:
                masks[lab] = {n: m & gmv for n, m in masks[lab].items()}
        del S
        out["blocks"][k] = {n: len(v) for n, v in ev.items()}
        if k == "3-min":
            long_ev = ev
    ctrl = [(o, d) for o, d in task_blocks(b + "longblock_events.tsv")["control"]
            if o + d <= len(Yl) * tr + 1]
    base = np.concatenate([np.arange(round(o / tr) + 5, round((o + d) / tr)) for o, d in ctrl])
    for k, mm in masks.items():
        for n, m in mm.items():
            out["masks"][k, n] = int(m.sum())
            if m.sum() < 20:
                continue
            ts = np.median(Yl[:, m], 1)
            ts = 100 * (ts / np.median(ts[base]) - 1)
            seg, loc = [], []
            for o, d in long_ev["calc" if n.startswith("CALC") else "mem"]:
                i = round(o / tr)
                if i - pre < 0 or i + post > len(ts):
                    continue
                s = ts[i - pre:i + post]
                seg.append(s)
                near = np.r_[ts[i - 40:i], ts[min(i + 155, len(ts) - 1):i + 200]]
                loc.append(s - np.median(near))
            if seg:
                out["course"][k, n] = np.mean(seg, 0)
                out["course"][k + " local", n] = np.mean(loc, 0)
    out["seconds"] = time.time() - t0
    return out


# ---------------------------------------------------------------- loading in parallel
_shared = {}


def _main(sub):
    return load_subject(sub, *_shared["main"])


def _repl(sub):
    return load_replication(sub, _shared["grid"], _shared["repeat"])


def load_all(grid, subs=P40, procs=4):
    """load_subject for every main-study subject, `procs` at a time (up to 2.8 GB each)."""
    from multiprocessing import get_context
    listing()
    _shared["main"] = (grid, *tissue(grid), participants())
    with get_context("fork").Pool(procs, maxtasksperchild=1) as p:
        return {r["sub"]: r for r in p.imap_unordered(_main, subs, chunksize=1)}


def load_replications(grid, subs=REPL, procs=4, k=1):
    from multiprocessing import get_context
    listing()
    _shared["grid"], _shared["repeat"] = grid, k
    with get_context("fork").Pool(procs, maxtasksperchild=1) as p:
        d = {r["sub"]: r for r in p.imap_unordered(_repl, subs, chunksize=1)}
    return {s: d[s] for s in subs}


def _ctrl(sub):
    return load_control(sub, *_shared["ctrl"])


def load_controls(subs=CTRLSTUDY, procs=4):
    from multiprocessing import get_context
    listing()
    grid = Grid()
    _shared["ctrl"] = (grid, *tissue(grid))
    with get_context("fork").Pool(procs, maxtasksperchild=1) as p:
        d = {r["sub"]: r for r in p.imap_unordered(_ctrl, subs, chunksize=1)}
    return {s: d[s] for s in subs}


# ---------------------------------------------------------------- outside inputs
INPUTS = {
    "glasser": ("https://raw.githubusercontent.com/brainspaces/glasser360/"
                "f6ebdcbb9c593ade50882ec98a466177e17cb9f8/glasser360MNI.nii.gz", None),
    "venat": ("https://ndownloader.figshare.com/files/15347951", "bf9dc2bd8333211bd0bd5d268ca982b5")}


def outside(key):
    """An input from outside the dataset: (array, affine). Checked against its md5 when known."""
    import hashlib
    url, md5 = INPUTS[key]
    for k in range(4):
        try:
            r = requests.get(url, timeout=180)
            r.raise_for_status()
            break
        except Exception:
            if k == 3:
                raise
            time.sleep(5)
    if md5:
        assert hashlib.md5(r.content).hexdigest() == md5, "the file has changed"
    i = nib.Nifti1Image.from_bytes(gzip.decompress(r.content))
    return np.asarray(i.dataobj, np.float32).squeeze(), i.affine


def flirt_blur(a, ratio):
    """The blur that FSL's flirt applies by default before it resamples to a coarser grid (option
    -noresampblur turns it off): make_blur_mask in newimagefns.cc of fsl/newimage at commit 4f2145a,
    called from flirt.cc. `ratio` is the output voxel size over the input one."""
    sigma = 0.85 * ratio / 2
    if ratio < 1.1 or sigma < 0.5:
        return a
    n = int(sigma - 0.001) * 2 + 3
    k = np.exp(-(np.arange(n) - n // 2) ** 2 / (4 * sigma ** 2))
    for ax in range(3):
        a = ndimage.convolve1d(a, k / k.sum(), axis=ax, mode="constant")
    return a


# ---------------------------------------------------------------- regions (Fig. 2d)
def regions(grid, bsr, sign, size_mm3):
    """Connected regions of a thresholded map, as the Fig. 2 notebook makes them: BSR beyond 3 in
    clusters of more than 10 voxels, then nilearn's connected_regions (connected components, 6 mm
    smoothing argument) with a minimum size in cubic mm. Returns a list of voxel index arrays."""
    from nilearn.regions import connected_regions
    k = clusters(grid, bsr, 3, 10) == sign
    if not k.any():
        return []
    img = nib.Nifti1Image(grid.vol(np.where(k, np.abs(bsr), 0)), grid.affine)
    try:
        r, _ = connected_regions(img, min_region_size=size_mm3, extract_type="connected_components",
                                 smoothing_fwhm=6)
    except (TypeError, ValueError):
        return []
    if r is None:                       # no region is large enough
        return []
    a = np.asarray(r.dataobj)
    return [np.flatnonzero(a[..., i][grid.mask] != 0) for i in range(a.shape[3])]


def fuse(grid, regs, mm=6.0):
    """Join regions whose voxels mostly belong to the same Yeo network and that lie within `mm`: the
    second reading of fusion in the criterion of fig2d-cluster-counts. The list in the code names
    its own 12 positive and 11 negative regions by number, and cannot be applied to other regions.
    The distance of 6 mm is an assumption (the smoothing width used to find the regions)."""
    from scipy.spatial import cKDTree
    net = [np.bincount(grid.net[r], minlength=7)[1:].argmax() + 1 for r in regs]
    lab = list(range(len(regs)))
    for i in range(len(regs)):
        for j in range(i):
            if net[i] == net[j] and cKDTree(grid.xyz[regs[i]]).query(grid.xyz[regs[j]])[0].min() <= mm:
                a, b = lab[i], lab[j]
                lab = [b if x == a else x for x in lab]
    return [np.concatenate([regs[i] for i in range(len(regs)) if lab[i] == u])
            for u in sorted(set(lab))]


def boot_median(x, rng, n=2000):
    """Median and 95% bootstrap interval over subjects."""
    x = np.asarray(x, float)
    b = np.median(x[rng.integers(0, len(x), (n, len(x)))], 1)
    return np.median(x), *np.percentile(b, [2.5, 97.5])


# ---------------------------------------------------------------- statistics
def perm_median(a, b, rng, n=2000, null=False):
    """Difference of medians (a minus b) and its two-sided permutation p (labels shuffled). With
    `null`, the differences under shuffled labels are returned too."""
    d = np.median(a) - np.median(b)
    x, m, v = np.r_[a, b], len(a), np.zeros(n)
    for i in range(n):
        rng.shuffle(x)
        v[i] = np.median(x[:m]) - np.median(x[m:])
    p = (1 + int((np.abs(v) >= abs(d)).sum())) / (1 + n)
    return (d, p, v) if null else (d, p)


def regress(y, X, names):
    """Least squares on mean-centred predictors; R squared, F, and each predictor's share of R
    squared averaged over the orders of entry (LMG), which is pingouin's `relimp`."""
    from itertools import combinations
    from math import factorial
    X = X - X.mean(0)
    n, p = X.shape
    r2 = lambda c: 0.0 if not c else 1 - np.sum(
        (y - y.mean() - X[:, c] @ np.linalg.lstsq(X[:, c], y - y.mean(), rcond=None)[0]) ** 2
    ) / np.sum((y - y.mean()) ** 2)
    R = {c: r2(list(c)) for k in range(p + 1) for c in combinations(range(p), k)}
    full = R[tuple(range(p))]
    share = []
    for i in range(p):
        s = 0
        for c in R:
            if i not in c:
                w = factorial(len(c)) * factorial(p - len(c) - 1) / factorial(p)
                s += w * (R[tuple(sorted((*c, i)))] - R[c])
        share.append(100 * s / full)
    A = np.column_stack([np.ones(n), X])
    b, *_ = np.linalg.lstsq(A, y, rcond=None)
    s2 = np.sum((y - A @ b) ** 2) / (n - p - 1)
    t = b / np.sqrt(s2 * np.diag(np.linalg.inv(A.T @ A)))
    return dict(r2=full, F=full / p / ((1 - full) / (n - p - 1)), df=(p, n - p - 1),
                b0=b[0], b=dict(zip(names, b[1:])), share=dict(zip(names, share)),
                p_max=float(2 * stats.t.sf(np.abs(t), n - p - 1).max()))
