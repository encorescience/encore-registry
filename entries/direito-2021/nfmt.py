"""Loading, preprocessing and measures for OpenNeuro ds004142 (Direito et al. 2021), snapshot 1.0.1.

Everything is streamed from the snapshot's pinned URLs into memory. Where a parameter comes from:

- "M1" to "M6" are the shared methods in the opening comment of claims/direito-2021.yaml, which cite
  the paper's Methods.
- Slice timing, motion correction to the first volume of the session, linear trend removal, high pass
  with 2 Fourier cycles, Talairach space and 8 mm smoothing: Methods, Data Processing (M1).
- GLM with a constant, six realignment parameters and spike predictors: Methods, Statistical Analysis
  (M3). The two-gamma function is BrainVoyager's default (peak 5 s, undershoot 15 s, ratio 6).
- BrainVoyager and Turbo-BrainVoyager cannot run in a locked Python environment. Their steps are
  written here (slice timing, motion correction, filter, GLM) or done with ANTs (registration).
- Standard choices that the paper does not state: cubic interpolation, a 3 mm analysis grid,
  Juelich and Harvard-Oxford outlines (files of the atlasreader package, pinned by the lock file).
- Choices that could matter are arguments, and the notebook runs each reading: smoothing of the
  target region's data, region rule, spike rule, serial correlation.
- The alignment amplifies differences in the last digit of its input, and those depend on the
  processor: with another OpenBLAS kernel the same seed gives an alignment turned by about half a
  degree. The notebook therefore fixes the kernel (PIN) before numpy is imported.
"""
import functools
import importlib.util
import io
import json
import os
import tempfile
import time
import urllib.request
import zlib

import nibabel as nib
import numpy as np
import pandas as pd
from scipy import ndimage, stats

DATASET, TAG = "ds004142", "1.0.1"  # openneuro:ds004142/1.0.1
SUBS = [f"sub-{i:02d}" for i in range(1, 11)]
RUNS = ["loc", "nf1", "nf2", "nf3", "nf4"]
RUN_LABEL = {"loc": "localizer", "nf1": "training", "nf2": "NF1", "nf3": "NF2", "nf4": "transfer"}
TR = 2.0
FWHM = 8.0        # mm, Methods, Data Processing
T_LOC = 5.0       # Methods, Neurofeedback Target Delineation
FD_SPIKE = 0.5    # mm, a stated framewise-displacement rule (Power et al. 2012); reading of M3

# Every claim rests on the registration, which draws voxels at random. Its seed is that of the first
# claim that uses it, kept to 31 bits for ANTs, and SEEDS adds the four the protocol asks for.
SEED = zlib.crc32(b"direito-2021/fig2-target-identified") % 2 ** 31
SEEDS = [(SEED + 1000 * k) % 2 ** 31 for k in range(5)]

# Talairach coordinates of Table 1 (x, y, z, size in mm3, label)
TABLE1 = [
    (60, -40, 19, 1172, "R superior temporal"),
    (24, -13, 49, 9436, "R precentral / IFG / ant. insula"),
    (18, -67, 46, 13485, "R precuneus"),
    (45, 35, 34, 739, "R middle frontal"),
    (15, -7, 4, 325, "R thalamus / putamen"),
    (3, -52, 28, 1239, "R posterior cingulate"),
    (-24, -13, 52, 10913, "L precentral"),
    (-3, 14, -2, 581, "L caudate / accumbens"),
    (-18, -82, 40, 19627, "L precuneus / cuneus"),
    (-21, -4, 13, 1553, "L putamen"),
    (-15, -25, 13, 629, "L thalamus"),
    (-36, 44, 37, 1820, "L middle frontal"),
    (-41, -1, -20, 1165, "L temporopolar / STG"),
    (-48, 5, 19, 901, "L IFG / ant. insula"),
    (-48, -16, -17, 1527, "L middle temporal"),
]


# ---------------------------------------------------------------- files
def _post(query):
    req = urllib.request.Request("https://openneuro.org/crn/graphql",
                                 data=json.dumps({"query": query}).encode(),
                                 headers={"Content-Type": "application/json", "User-Agent": "python"})
    return json.load(urllib.request.urlopen(req, timeout=120))["data"]


def list_files(tag=TAG):
    """{filename: {size, id, url}} of one snapshot."""
    q = f'{{ snapshot(datasetId: "{DATASET}", tag: "{tag}") {{ files(recursive: true) {{ filename size annexed id urls }} }} }}'
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0]}
            for f in _post(q)["snapshot"]["files"] if f.get("urls")}


def read_bytes(url, tries=4):
    for k in range(tries):
        try:
            return urllib.request.urlopen(url, timeout=300).read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def stem(sub, run):
    task = "task-loc_run-01" if run == "loc" else f"task-nf_run-0{run[2]}"
    return f"{sub}/ses-01/func/{sub}_ses-01_{task}"


def read_events(files, sub, run):
    return pd.read_csv(io.BytesIO(read_bytes(files[stem(sub, run) + "_events.tsv"]["url"])), sep="\t")


def read_sidecar(files, sub, run):
    return json.loads(read_bytes(files[stem(sub, run) + "_bold.json"]["url"]))


def gunzip(raw):
    """(bytes, complete): what a gzip stream holds, and whether it reaches its end marker."""
    d = zlib.decompressobj(31)
    return d.decompress(raw), d.eof


def read_nifti(url):
    """(data, affine). A file whose compressed stream is cut off gives its complete volumes only."""
    b, complete = gunzip(read_bytes(url))
    if complete:
        img = nib.Nifti1Image.from_bytes(b)
        return np.asarray(img.dataobj, dtype=np.float32), img.affine
    h = nib.Nifti1Header(b[:348])
    off, shape = int(h["vox_offset"]), h.get_data_shape()
    vol = int(np.prod(shape[:3]))
    n = (len(b) - off) // (vol * h.get_data_dtype().itemsize)
    d = np.frombuffer(b, h.get_data_dtype(), vol * n, off).reshape(shape[:3] + (n,), order="F")
    slope, inter = h.get_slope_inter()
    return d.astype(np.float32) * (slope or 1) + (inter or 0), h.get_best_affine()


P_ATLAS = 25  # percent, the usual threshold of the probabilistic atlases


def atlas(name, wanted):
    return _atlas(name, tuple(wanted))


@functools.lru_cache(maxsize=None)
def _atlas(name, wanted):
    """(boolean volume, affine) of the labels whose name contains any of `wanted`, MNI152 space.

    Files of the atlasreader package. Juelich and Harvard-Oxford are probability maps, one volume
    per label, and are thresholded at P_ATLAS; the Talairach ones are label volumes."""
    d = os.path.join(importlib.util.find_spec("atlasreader").submodule_search_locations[0], "data", "atlases")
    img = nib.load(os.path.join(d, f"atlas_{name}.nii.gz"))
    lab = pd.read_csv(os.path.join(d, f"labels_{name}.csv"))
    keep = [int(i) for i, l in zip(lab.iloc[:, 0], lab.iloc[:, 1]) if any(w in l for w in wanted)]
    assert keep, wanted
    data = np.asanyarray(img.dataobj)
    if data.ndim == 4:
        return np.any([data[..., i] >= P_ATLAS for i in keep], axis=0), img.affine
    return np.isin(np.rint(data).astype(int), keep), img.affine


def template_path():
    d = importlib.util.find_spec("atlasreader").submodule_search_locations[0]
    return os.path.join(d, "data", "templates", "MNI152_T1_1mm_brain.nii.gz")


# ---------------------------------------------------------------- conditions
def blocks(ev, run):
    """Blocks of a run as (onset s, duration s, condition). Conditions are named as in the paper.

    The files name the four-direction condition "two_directions" or "CrossMoving" and the
    two-direction one "vertical" or "VerticalMoving". The localizer's only imagery condition is
    four-direction (Methods, Localizer Run) and is called two_directions_imagery, which fixes the
    mapping. Feedback runs list only the cues, at 10 and 18 s of every block after the first
    (Methods, Imagery Runs), so their blocks are rebuilt from the cues' names."""
    if run == "loc":
        m = {"rest_stim": "SS", "vertical_stim": "2OMS", "two_directions_stim": "4OMS",
             "two_directions_imagery": "4OMI"}
        return [(o, d, m[t]) for o, d, t in zip(ev.onset, ev.duration, ev.trial_type)]
    if ev.trial_type.isin(["rest", "vertical", "two_directions"]).all():
        m = {"rest": "SI", "vertical": "2OMI", "two_directions": "4OMI"}
        return [(o, d, m[t]) for o, d, t in zip(ev.onset, ev.duration, ev.trial_type)]
    out = [(0, 22, "SI")]
    for o, t in zip(ev.onset, ev.trial_type):
        if int(o) % 22 == 10:
            c = "SI" if t.startswith("Stationary") else "4OMI" if t.startswith("Cross") else "2OMI"
            out.append((int(o) - 10, 22, c))
    return out


def cues(ev):
    """Feedback cues of a feedback run: onset, condition, valence (1, 0, -1)."""
    t = ev.trial_type
    return pd.DataFrame({
        "onset": ev.onset.astype(float),
        "cond": np.where(t.str.startswith("Stationary"), "SI", np.where(t.str.startswith("Cross"), "4OMI", "2OMI")),
        "valence": np.where(t.str.endswith("Positive"), 1, np.where(t.str.endswith("Negative"), -1, 0))})


# ---------------------------------------------------------------- preprocessing (M1)
def slice_time(data, slice_times):
    """Cubic interpolation of every slice to the start of its volume."""
    n = data.shape[3]
    out = np.empty_like(data)
    for z, st in enumerate(slice_times):
        W = ndimage.shift(np.eye(n), (st / TR, 0), order=3, mode="nearest").astype(np.float32)
        out[:, :, z] = data[:, :, z] @ W.T
    return out


def rigid(p, c):
    """4x4 world transform: rotations p[3:] (rad) about c, then shifts p[:3] (mm)."""
    from scipy.spatial.transform import Rotation
    m = np.eye(4)
    m[:3, :3] = Rotation.from_euler("xyz", p[3:]).as_matrix()
    m[:3, 3] = c + p[:3] - m[:3, :3] @ c
    return m


def rigid_params(m, c):
    from scipy.spatial.transform import Rotation
    r = Rotation.from_matrix(m[:3, :3]).as_euler("xyz")
    return np.r_[m[:3, 3] - c + m[:3, :3] @ c, r]


class Motion:
    """Rigid least-squares alignment of volumes to one reference volume (Gauss-Newton)."""

    def __init__(self, ref, aff):
        self.aff, self.shape, self.ref = aff, ref.shape, ref
        r = ndimage.gaussian_filter(ref, 1.0)
        mask = r > 0.35 * np.percentile(r, 98)
        idx = np.array(np.nonzero(mask))
        self.ijk = idx
        self.xyz = (aff[:3, :3] @ idx).T + aff[:3, 3]
        self.c = self.xyz.mean(0)
        g = np.stack([np.gradient(r, axis=a)[mask] for a in range(3)], 1) @ np.linalg.inv(aff[:3, :3])
        d = self.xyz - self.c
        J = np.c_[g, g[:, 2] * d[:, 1] - g[:, 1] * d[:, 2], g[:, 0] * d[:, 2] - g[:, 2] * d[:, 0],
                  g[:, 1] * d[:, 0] - g[:, 0] * d[:, 1], r[mask]]
        self.r = r[mask]
        self.P = np.linalg.pinv(J)

    def fit(self, vol, aff, T0=None, n=12):
        v = ndimage.gaussian_filter(vol, 1.0)
        inv = np.linalg.inv(aff)
        T = np.eye(4) if T0 is None else T0.copy()
        for _ in range(n):
            M = inv @ T
            s = ndimage.map_coordinates(v, (M[:3, :3] @ self.xyz.T) + M[:3, 3:4], order=1, mode="nearest")
            dp = -(self.P @ (s * (self.r.mean() / s.mean()) - self.r))
            T = T @ rigid(dp[:6], self.c)
            if np.abs(dp[:3]).max() < 1e-3 and np.abs(dp[3:6]).max() < 2e-5:
                break
        return T

    def resample(self, vol, aff, T):
        M = np.linalg.inv(aff) @ T @ self.aff
        return ndimage.affine_transform(vol, M[:3, :3], M[:3, 3], output_shape=self.shape, order=3, mode="nearest")


def realign(mot, data, aff):
    """(aligned data, n x 6 parameters in mm and rad, the n transforms)."""
    out = np.empty(mot.shape + (data.shape[3],), np.float32)
    par, Ts, T = [], [], None
    for k in range(data.shape[3]):
        T = mot.fit(data[..., k], aff, T)
        out[..., k] = mot.resample(data[..., k], aff, T)
        par.append(rigid_params(T, mot.c))
        Ts.append(T)
    return out, np.array(par), Ts


def motion_check(mot, before, aff, after, par):
    """How well a run's volumes match the session's reference volume: correlation over the brain before
    and after alignment, per volume, and the middle slice of the reference and of the volume that moved
    furthest (its index, reference, before, after)."""
    ijk = mot.ijk
    ref = mot.ref[tuple(ijk)]
    ref = ref - ref.mean()
    world = np.linalg.inv(aff) @ np.r_[np.c_[mot.aff[:3, :3], mot.aff[:3, 3]], [[0, 0, 0, 1]]]
    vox = (world[:3, :3] @ ijk) + world[:3, 3:4]
    def corr(v):
        v = v - v.mean()
        return (v @ ref) / np.sqrt((v @ v) * (ref @ ref))
    c0 = [corr(ndimage.map_coordinates(before[..., k], vox, order=1, mode="nearest")) for k in range(before.shape[3])]
    c1 = [corr(after[..., k][tuple(ijk)]) for k in range(after.shape[3])]
    k, z = int(np.linalg.norm(par[:, :3], axis=1).argmax()), after.shape[2] // 2
    return {"before": np.array(c0), "after": np.array(c1), "worst": k,
            "slices": [mot.ref[:, :, z].copy(), mot.resample(before[..., k], aff, np.eye(4))[:, :, z], after[:, :, z, k].copy()]}


def fd(par):
    """Framewise displacement (Power et al. 2012), mm, rotations on a 50 mm sphere."""
    d = np.abs(np.diff(par, axis=0))
    return np.r_[0, d[:, :3].sum(1) + 50 * d[:, 3:].sum(1)]


def smooth(data, aff, fwhm=FWHM):
    s = fwhm / 2.3548 / np.sqrt((aff[:3, :3] ** 2).sum(0))
    return ndimage.gaussian_filter(data, tuple(s) + (0,))


def highpass(Y):
    """Remove a linear trend and 2 Fourier cycles, keep the mean. Y: time in the last axis."""
    n = Y.shape[-1]
    t = np.arange(n) / n
    X = np.c_[t, np.sin(2 * np.pi * t), np.cos(2 * np.pi * t), np.sin(4 * np.pi * t), np.cos(4 * np.pi * t)]
    X = X - X.mean(0)
    X = X.astype(np.float32)
    return Y - (Y @ np.linalg.pinv(X).T) @ X.T


# ---------------------------------------------------------------- GLM (M3)
def hrf(dt=0.1):
    t = np.arange(0, 32, dt)
    h = stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6
    return h / h.sum()


def regressor(onsets, durations, n, dt=0.1):
    """Two-gamma response to boxcars (duration 0: a brief event), sampled at the volume starts."""
    x = np.zeros(int(round(n * TR / dt)))
    for o, d in zip(onsets, durations):
        a = int(round(o / dt))
        x[a:a + max(1, int(round(d / dt)))] += 1 if d > 0 else 1 / dt
    return np.convolve(x, hrf(dt))[:len(x)][::int(round(TR / dt))]


def nuisance(par, spikes):
    """Constant, six realignment parameters and, when asked, one predictor per spike volume."""
    n = len(par)
    X = [np.ones(n)[:, None], par - par.mean(0)]
    if spikes:
        X.append(np.eye(n)[:, fd(par) > FD_SPIKE])
    return np.hstack(X)


def design(bl, conds, par, spikes=False):
    """Condition predictors (the baseline is implicit) and the nuisance predictors."""
    n = len(par)
    C = [regressor([b[0] for b in bl if b[2] == c], [b[1] for b in bl if b[2] == c], n) for c in conds]
    return np.c_[np.array(C).T, nuisance(par, spikes)]


def glm(Y, X, ar=False):
    """Least squares of Y (voxels x time). Returns betas, residual variance, covariance factors and df.

    ar: second-order autoregressive prewhitening, coefficients from the OLS residuals, rounded to
    0.05 so that voxels share a whitening."""
    Y = np.atleast_2d(Y).astype(float)
    n, k = X.shape
    k = np.linalg.matrix_rank(X)
    B = Y @ np.linalg.pinv(X).T
    R = Y - B @ X.T
    if not ar:
        return B, (R ** 2).sum(1) / (n - k), np.broadcast_to(np.linalg.pinv(X.T @ X), (len(Y),) + (X.shape[1],) * 2), n - k
    g = np.stack([(R[:, j:] * R[:, :n - j]).sum(1) for j in range(3)], 1) / (R ** 2).sum(1)[:, None]
    den = 1 - g[:, 1] ** 2
    a = np.round(np.c_[g[:, 1] * (1 - g[:, 2]) / den, (g[:, 2] - g[:, 1] ** 2) / den] / 0.05) * 0.05
    S, V = np.empty(len(Y)), np.empty((len(Y),) + (X.shape[1],) * 2)
    for u in np.unique(a, axis=0):
        i = (a == u).all(1)
        w = lambda M: M[2:] - u[0] * M[1:-1] - u[1] * M[:-2]
        Xw, Yw = w(X), w(Y[i].T).T
        B[i] = Yw @ np.linalg.pinv(Xw).T
        S[i] = ((Yw - B[i] @ Xw.T) ** 2).sum(1) / (n - 2 - k)
        V[i] = np.linalg.pinv(Xw.T @ Xw)
    return B, S, V, n - 2 - k


def tcontrast(fit, c):
    B, S, V, df = fit
    c = np.r_[c, np.zeros(B.shape[1] - len(c))]
    return (B @ c) / np.sqrt(S * np.einsum("i,nij,j->n", c, V, c)), df


# ---------------------------------------------------------------- space
def tal2mni(xyz):
    """Talairach to MNI152, inverse of Lancaster et al. (2007), 'other' (pooled) transform."""
    m = np.array([[0.9357, 0.0029, -0.0072, -1.0423], [-0.0065, 0.9396, -0.0726, -1.3940],
                  [0.0103, 0.0752, 0.8967, 3.6475], [0, 0, 0, 1]])
    return (np.linalg.inv(m) @ np.c_[np.atleast_2d(xyz), np.ones(len(np.atleast_2d(xyz)))].T).T[:, :3]


def mni_grid(mm=3.0):
    """Centers of a grid (3 mm unless given) inside the MNI152 brain: (xyz n x 3, mask, affine)."""
    t = nib.load(template_path())
    aff = np.array([[mm, 0, 0, -78.0], [0, mm, 0, -111.0], [0, 0, mm, -69.0], [0, 0, 0, 1]])
    shape = tuple(int(k * 3 / mm) + 1 for k in (52, 63, 52))
    ijk = np.indices(shape).reshape(3, -1)
    xyz = (aff[:3, :3] @ ijk).T + aff[:3, 3]
    v = np.linalg.inv(t.affine)
    d = ndimage.gaussian_filter((np.asarray(t.dataobj) > 0).astype(np.float32), 1)
    m = ndimage.map_coordinates(d, (v[:3, :3] @ xyz.T) + v[:3, 3:4], order=1) > 0.5
    return xyz[m], m.reshape(shape), aff


def sample(vol, aff, xyz, order=3, mode="constant"):
    v = np.linalg.inv(aff)
    return ndimage.map_coordinates(vol, (v[:3, :3] @ xyz.T) + v[:3, 3:4], order=order, mode=mode)


def atlas_mask(name, wanted, xyz):
    """True at the points xyz (MNI) that lie in any label whose name contains any of `wanted`."""
    vol, aff = atlas(name, wanted)
    return sample(vol.astype(np.float32), aff, xyz, order=0) > 0.5


def to_ants(vol, aff):
    import ants
    d = np.diag([-1, -1, 1, 1]) @ aff
    sp = np.sqrt((d[:3, :3] ** 2).sum(0))
    return ants.from_numpy(vol.astype(np.float32), origin=list(d[:3, 3]), spacing=list(sp), direction=d[:3, :3] / sp)


def ants_points(xyz, tx):
    """Map RAS points through ANTs transforms (fixed space to moving space)."""
    import ants
    p = pd.DataFrame(np.asarray(xyz) * [-1, -1, 1], columns=["x", "y", "z"])
    q = ants.apply_transforms_to_points(3, p, tx)
    return q[["x", "y", "z"]].values * [-1, -1, 1]


def register(t1, t1aff, epi, epiaff, seed):
    """ANTs: MNI152 brain to T1, and T1 to the mean EPI (rigid, 6 parameters).

    The T1 includes the skull and the template does not. So the first pass is rigid (fitted scaling
    could stretch the template to the skull) from a template shrunk to 0.9, as the MNI brain is about
    10% larger than most, and its brain mask is used for two affine passes (12 parameters), each of
    which sees only the brain given by the pass before. Returns the 4x4 matrix
    from MNI to EPI world coordinates, and the matrix from MNI to T1 and the brain-masked T1, for the
    check of the alignment.

    ANTs draws the voxels it compares at random. It reads its seed from ANTS_RANDOM_SEED, and with
    one thread the result is then repeatable (the random_seed argument alone does not make it so)."""
    import ants
    os.environ["ANTS_RANDOM_SEED"] = str(seed)
    tpl = ants.resample_image(ants.image_read(template_path()), (2, 2, 2), False, 0)
    tmask = ants.threshold_image(tpl, 1, 1e9)
    T = ants.resample_image(to_ants(t1, t1aff), (2, 2, 2), False, 0)
    T = ants.n4_bias_field_correction(T, shrink_factor=3, convergence={"iters": [30, 30, 20], "tol": 1e-6})
    kw = dict(random_seed=seed, aff_metric="mattes")
    # start from the brain's position: the EPI, in the same scanner space, shows brain only
    e = ndimage.gaussian_filter(epi, 1)
    c = apply(epiaff, np.argwhere(e > 0.35 * np.percentile(e, 98)))
    top = np.percentile(c, 99, axis=0), np.percentile(c, 1, axis=0)
    shift = (top[0] + top[1]) / 2 - np.array([0, -17, 8])  # the template brain's middle
    lps, mid = np.array([-1, -1, 1]), np.array([0, -17, 8])
    init = ants.create_ants_transform(transform_type="AffineTransform", matrix=0.9 * np.eye(3), center=list(mid * lps * 1.0),
                                      translation=list(shift * lps))
    f = os.path.join(tempfile.mkdtemp(), "init.mat")
    ants.write_transform(init, f)
    mk = lambda tx, k: ants.iMath(ants.apply_transforms(T, tmask, tx, "nearestNeighbor", whichtoinvert=[True] * len(tx)), "MD", k)
    r = ants.registration(tpl, T, "Rigid", initial_transform=f, mask=tmask, **kw)
    for grow in (2, 1):
        r = ants.registration(tpl, T * mk(r["fwdtransforms"], grow), "Affine", initial_transform=r["fwdtransforms"], **kw)
    r2 = r
    m2 = mk(r2["fwdtransforms"], 1)
    Tb = T * m2
    E = ants.n4_bias_field_correction(to_ants(epi, epiaff), shrink_factor=2, convergence={"iters": [30, 20], "tol": 1e-6})
    r3 = ants.registration(Tb, E, "Rigid", mask=ants.iMath(m2, "MD", 2), **kw)
    p = np.array([[0, 0, 0], [50, 0, 0], [0, 50, 0], [0, 0, 50.]])
    q = ants_points(p, r2["fwdtransforms"])
    e = ants_points(q, r3["fwdtransforms"])
    mat = lambda q: np.r_[np.c_[((q[1:] - q[0]) / 50).T, q[0]], [[0, 0, 0, 1]]]
    return mat(e), mat(q), Tb


# ---------------------------------------------------------------- one participant
SIDES = ("L", "R")


def apply(m, xyz):
    return xyz @ m[:3, :3].T + m[:3, 3]


def process(sub, files):
    """Stream and preprocess one participant. Returns, all in memory:

    par, blocks, cues: motion parameters, blocks and logged cues per run;
    ts: per run and smoothing, filtered time courses of the voxels near hMT+/V5 (`near`);
    online: the same voxels with motion correction only, for the localizer, NF1 and NF2;
    aud: filtered mean time course of primary auditory cortex (Juelich), imagery runs;
    qc: motion_check() of every run;
    native: smoothed NF1 and NF2 data in the participant's space; mean: mean localizer volume;
    and what align() adds for the first seed."""
    out = {"sub": sub, "par": {}, "blocks": {}, "cues": {}, "ts": {}, "aud": {}, "online": {}, "native": {}, "qc": {}}
    t1, t1aff = read_nifti(files[f"{sub}/ses-01/anat/{sub}_ses-01_run-01_T1w.nii.gz"]["url"])
    grid = mni_grid()[0]
    aud = atlas_mask("juelich", ["Primary_auditory"], grid)
    for run in RUNS:
        raw, aff = read_nifti(files[stem(sub, run) + "_bold.nii.gz"]["url"])
        d = slice_time(raw, read_sidecar(files, sub, run)["SliceTiming"])
        if run == "loc":
            mot = Motion(d[..., 0], aff)
        before = d
        d, out["par"][run], T = realign(mot, d, aff)
        out["qc"][run] = motion_check(mot, before, aff, d, out["par"][run])
        ev = read_events(files, sub, run)
        out["blocks"][run] = blocks(ev, run)
        if run in ("nf2", "nf3"):
            out["cues"][run] = cues(ev)
        if run == "loc":
            mean = d.mean(-1)
            out.update(aff=mot.aff, mean=mean, t1=t1.astype(np.int16), t1aff=t1aff)
            out["M"], out["M_t1"], _ = register(t1, t1aff, mean, mot.aff, SEED)
            ijk = np.indices(mot.shape).reshape(3, -1)
            nat = apply(mot.aff, ijk.T)
            brain = sample((mean > brain_threshold(mean)).astype(np.float32), mot.aff, nat, 0) > 0
            near = brain & (v5_distance(apply(np.linalg.inv(out["M"]), nat)) < NEAR + 6)
            out["near"] = ijk[:, near].T
            idx = tuple(ijk[:, near])
            vox = apply(np.linalg.inv(mot.aff) @ out["M"], grid[aud]).T
        if run in ("loc", "nf2", "nf3"):   # the online steps: motion correction only
            inv, world = np.linalg.inv(aff), apply(mot.aff, out["near"])
            out["online"][run] = np.stack([ndimage.map_coordinates(raw[..., k], apply(inv @ T[k], world).T, order=3,
                                                                   mode="nearest") for k in range(len(T))], 1)
        out["ts"][run, False] = highpass(d[idx]).astype(np.float32)
        d = smooth(d, mot.aff)
        out["ts"][run, True] = highpass(d[idx]).astype(np.float32)
        if run != "loc":
            out["aud"][run] = highpass(np.array([ndimage.map_coordinates(d[..., k], vox, order=1).mean() for k in range(d.shape[3])]))
        if run in ("nf2", "nf3"):
            out["native"][run] = d
    return out


NEAR = 30.0  # mm: voxels this close to the atlas center of V5, either side, are searched for the target


def brain_threshold(mean):
    return 0.35 * np.percentile(mean, 98)


def v5_distance(xyz):
    return np.minimum(*[np.linalg.norm(xyz - v5_center(s), axis=1) for s in SIDES])


def to_grid(r, run, xyz):
    """Filtered, smoothed series of NF1 or NF2 at MNI points (linear interpolation)."""
    d = r["native"][run]
    vox = apply(np.linalg.inv(r["aff"]) @ r["M"], xyz).T
    return highpass(np.stack([ndimage.map_coordinates(d[..., k], vox, order=1, mode="constant") for k in range(d.shape[3])], 1)).astype(np.float32)


def align(r, full):
    """What depends on the alignment: the target region, and the first-level betas and mean signal on
    the MNI grid. full: under every reading of the GLM, not only the primary one."""
    from itertools import product
    r["near_mni"] = apply(np.linalg.inv(r["M"]), apply(r["aff"], r["near"]))
    prepare(r)
    r["loc_maps"] = {k: loc_map(r, *k) for k in (product((True, False), repeat=3) if full else [(True, True, True)])}
    mni = {q: to_grid(r, q, mni_grid()[0]) for q in ("nf2", "nf3")}
    r["beta"] = {k: first_level({**r, "mni": mni}, *k) for k in (product((True, False), repeat=2) if full else [(True, True)])}
    r["grid_mean"] = np.min([mni[q].mean(1) for q in mni], 0)
    return r


_V5 = {}


def v5_center(side):
    """Center of gravity of the Juelich outline of hOc5 (V5/MT+), MNI mm."""
    if side not in _V5:
        vol, aff = atlas("juelich", [f"GM_Visual_cortex_V5_{side}"])
        _V5[side] = apply(aff, np.argwhere(vol)).mean(0)
    return _V5[side]


# ---------------------------------------------------------------- target region (M2) and its measures
def loc_map(r, sm, spikes=False, ar=False):
    """t of 2OMS + 4OMS > SS (balanced) in the localizer, for the voxels near hMT+/V5."""
    X = design(r["blocks"]["loc"], ["2OMS", "4OMS", "4OMI"], r["par"]["loc"], spikes)
    return tcontrast(glm(r["ts"]["loc", sm], X, ar), [1, 1, 0])[0]


LOT = ["Lateral_Occipital_Cortex_inferior", "Middle_Temporal_Gyrus_temporooccipital",
       "Inferior_Temporal_Gyrus_temporooccipital"]   # Harvard-Oxford, lateral occipito-temporal patch


def region(r, rule, box=(2, 2, 3)):
    """Indices (into r['near']) of the rebuilt target region, both sides, and the peak of each side.

    The authors drew a box by hand over the strongest motion cluster around the middle temporal area
    on the online map, which had motion correction only. Here the box is centered on the largest t
    of the unsmoothed map inside the lateral occipito-temporal patch of each side (a choice, M2).
    rule "t5" (reading a): voxels with t > 5 in a box of 5 x 5 x 7 voxels (20 x 20 x 21 mm; the half
    sizes are `box`; the size is a choice, and the notebook varies it). rule "box" (reading b): every
    voxel of a box of 3 x 3 x 3 voxels, with a fourth slice, the one of higher t next to it, on the
    side with the higher peak, which gives 63 voxels = 3,024 mm3, the paper's mean volume."""
    t, m, ijk = r["loc_t"], r["near_mni"], r["near"]
    lot = r["lot"]
    out, peaks = [], {}
    for h in SIDES:
        q = ((m[:, 0] < 0) == (h == "L")) & lot
        peaks[h] = np.flatnonzero(q)[t[q].argmax()]
    best = max(SIDES, key=lambda h: t[peaks[h]])
    for h in SIDES:
        d = ijk - ijk[peaks[h]]
        if rule == "t5":
            i = (np.abs(d) <= box).all(1) & (t > T_LOC)
        else:
            i = (np.abs(d) <= 1).all(1)
            if h == best:
                flat = (np.abs(d[:, :2]) <= 1).all(1)
                dz = max((-2, 2), key=lambda z: t[flat & (d[:, 2] == z)].max(initial=-9))
                i |= flat & (d[:, 2] == dz)
        out.append(np.flatnonzero(i))
    return out, peaks


def prepare(r):
    r["lot"] = atlas_mask("harvard_oxford", LOT, r["near_mni"]) & (v5_distance(r["near_mni"]) < NEAR)
    r["loc_t"] = loc_map(r, False)
    r["roi"] = {rule: region(r, rule)[0] for rule in ("t5", "box")}
    r["peaks"] = region(r, "box")[1]
    return r


def roi_ts(r, run, sm, rule):
    return r["ts"][run, sm][np.concatenate(r["roi"][rule])].mean(0)


def base_index(bl, cond, n, shift=0):
    """Volumes inside the blocks of a condition as timed, moved by `shift` volumes, below n."""
    k = np.concatenate([np.arange(int(o / TR), int((o + d) / TR)) + shift for o, d, c in bl if c == cond])
    return k[(k >= 0) & (k < n)]


def psc(y, bl, base="SI"):
    """Percent change from the mean signal of the baseline condition's volumes (M5)."""
    return 100 * (y / y[base_index(bl, base, len(y))].mean() - 1)


def pct(y):
    return 100 * (y / y.mean() - 1)


IMAG = ["2OMI", "4OMI"]


def stack(Xs, k):
    """Designs of several runs in one GLM: the first k columns shared, the rest separate per run."""
    from scipy.linalg import block_diag
    return np.c_[np.vstack([X[:, :k] for X in Xs]), block_diag(*[X[:, k:] for X in Xs])]


def modulation(r, runs, sm, rule, spikes, ar):
    """(t, df, betas of 2OMI and 4OMI in percent) of 4OMI + 2OMI > SI on the region's mean (M4).

    Several runs: one GLM on percent-transformed runs with separate nuisance predictors. With `ar`,
    the whitening crosses the one boundary between the runs, which touches two volumes."""
    y = np.concatenate([pct(roi_ts(r, q, sm, rule)) for q in runs])
    X = stack([design(r["blocks"][q], IMAG, r["par"][q], spikes) for q in runs], 2)
    f = glm(y, X, ar)
    t, df = tcontrast(f, [1, 1])
    return t[0], df, f[0][0, :2]


# ---------------------------------------------------------------- whole brain
def first_level(r, spikes=False, ar=False):
    """Percent betas of 2OMI and 4OMI (against SI) per voxel, averaged over NF1 and NF2."""
    b = []
    for q in ("nf2", "nf3"):
        Y = r["mni"][q]
        m = np.maximum(Y.mean(1, keepdims=True), 1)
        b.append(glm(100 * (Y / m - 1), design(r["blocks"][q], IMAG, r["par"][q], spikes), ar)[0][:, :2])
    return np.mean(b, 0)


def rm_anova(Y):
    """One-way repeated-measures ANOVA. Y: participants x levels x voxels. Returns F, p."""
    n, k = Y.shape[:2]
    g = Y.mean((0, 1))
    ssc = n * ((Y.mean(0) - g) ** 2).sum(0)
    sse = ((Y - Y.mean(1, keepdims=True) - Y.mean(0, keepdims=True) + g) ** 2).sum((0, 1))
    F = (ssc / (k - 1)) / (sse / ((n - 1) * (k - 1)))
    return F, stats.f.sf(F, k - 1, (n - 1) * (k - 1))


def fdr_threshold(p, q=0.05):
    """Largest p that passes Benjamini-Hochberg at q (0 when none does)."""
    s = np.sort(p)
    ok = s <= q * np.arange(1, len(s) + 1) / len(s)
    return s[ok].max() if ok.any() else 0.0


def clusters(sig, mask, min_vox):
    """Label volume of the clusters (faces or edges touching) of at least min_vox voxels, on the grid."""
    vol = np.zeros(mask.shape, bool)
    vol[mask] = sig
    lab, n = ndimage.label(vol, ndimage.generate_binary_structure(3, 2))
    size = np.bincount(lab.ravel(), minlength=n + 1)
    lab[np.isin(lab, np.flatnonzero(size < min_vox))] = 0
    return lab[mask]


# Regions of the named areas for matching rule (b), Harvard-Oxford (ho) and Talairach gyrus (tg)
_ho = lambda *w: ("harvard_oxford", list(w))
NAMED = [
    [_ho("Right_Superior_Temporal_Gyrus")],
    [_ho("Right_Precentral_Gyrus")],
    [_ho("Right_Precuneous_Cortex")],
    [_ho("Right_Middle_Frontal_Gyrus")],
    [_ho("Right_Thalamus", "Right_Putamen")],
    [("talairach_gyrus", ["Posterior_Cingulate"]), _ho("Right_Cingulate_Gyrus_posterior")],
    [_ho("Left_Precentral_Gyrus")],
    [_ho("Left_Caudate", "Left_Accumbens")],
    [_ho("Left_Precuneous_Cortex", "Left_Cuneal_Cortex")],
    [_ho("Left_Putamen")],
    [_ho("Left_Thalamus")],
    [_ho("Left_Middle_Frontal_Gyrus")],
    [_ho("Left_Temporal_Pole", "Left_Superior_Temporal_Gyrus")],
    [_ho("Left_Inferior_Frontal_Gyrus", "Left_Insular_Cortex")],
    [_ho("Left_Middle_Temporal_Gyrus")],
]
IFG_INS = {"L": _ho("Left_Inferior_Frontal_Gyrus", "Left_Insular_Cortex", "Left_Frontal_Operculum"),
           "R": _ho("Right_Inferior_Frontal_Gyrus", "Right_Insular_Cortex", "Right_Frontal_Operculum")}


def named_masks(grid):
    """One boolean mask on the grid per Table 1 cluster: the region its name gives, on its side."""
    out = []
    for (x, *_), parts in zip(TABLE1, NAMED):
        m = np.any([atlas_mask(a, w, grid) for a, w in parts], axis=0)
        out.append(m & (grid[:, 0] * np.sign(x) > 0))
    return out


def ifg_insula(side, grid):
    """Inferior frontal gyrus, frontal operculum and anterior (y > 0) insula of one side."""
    return atlas_mask(*IFG_INS[side], grid) & (grid[:, 1] > 0)


def curves(ys, onsets, conds, pre, post):
    """Windows of a series around onsets, by condition: {cond: windows x (pre + post + 1)}. Windows
    that leave the run (or its truncated part) are dropped."""
    k = np.rint(np.asarray(onsets) / TR).astype(int)
    out = {}
    for c in set(conds):
        w = [ys[i - pre:i + post + 1] for i, d in zip(k, conds) if d == c and i - pre >= 0 and i + post < len(ys)]
        out[c] = np.array(w).reshape(len(w), pre + post + 1)
    return out


def nanmean(x, axis):
    """Mean over the values present; NaN where there is none."""
    x = np.asarray(x, float)
    n = (~np.isnan(x)).sum(axis)
    return np.where(n > 0, np.nansum(x, axis) / np.maximum(n, 1), np.nan)


def average(per_sub, pooled):
    """Mean curve over participants' means, or over all windows pooled (M5). per_sub: list of arrays."""
    per_sub = [w for w in per_sub if len(w)]
    return nanmean(np.concatenate(per_sub), 0) if pooled else nanmean([nanmean(w, 0) for w in per_sub], 0)


def first_peak(y):
    """Index of the first local maximum of a curve after its first point."""
    for i in range(1, len(y) - 1):
        if y[i] > y[i - 1] and y[i] >= y[i + 1]:
            return i
    return int(np.argmax(y))


def valence_design(r, q, active_only, with_conditions, spikes):
    """Brief events at the logged cues (positive, negative, neutral), with or without the imagery
    conditions, and the nuisance predictors (reading list of fig9-valence-betas)."""
    c, n = r["cues"][q], len(r["par"][q])
    if active_only:
        c = c[c.cond != "SI"]
    X = [regressor(c.onset[c.valence == v], [0] * int((c.valence == v).sum()), n) for v in (1, -1, 0)]
    if with_conditions:
        X += [regressor([b[0] for b in r["blocks"][q] if b[2] == k], [b[1] for b in r["blocks"][q] if b[2] == k], n)
              for k in IMAG]
    return np.c_[np.array(X).T, nuisance(r["par"][q], spikes)]


# ---------------------------------------------------------------- threshold (text-threshold-tau)
def last_baseline_psc(y, bl, base, smooth3, tail=0):
    """Percent change of every volume of an active block from the mean of the baseline block before
    it; `tail` more volumes after the block use the same baseline. Other volumes are NaN."""
    ys = three_point(y) if smooth3 else y
    p = np.full(len(y), np.nan)
    for (o0, d0, c0), (o1, d1, c1) in zip(bl[:-1], bl[1:]):
        if c0 == base:
            b = y[int(o0 / TR):int((o0 + d0) / TR)]
            k = np.arange(int(o1 / TR), min(len(y), int((o1 + d1) / TR) + tail))
            if len(b) and len(k):
                p[k] = 100 * (ys[k] / b.mean() - 1)
    return p


def three_point(y):
    return np.convolve(np.pad(y, 1, mode="edge"), np.ones(3) / 3, "valid")


SHIFT = 3  # volumes (6 s), the delay to the two-gamma peak (5 s) rounded up to whole volumes


def tau(r, prep, rule, base, shift):
    """Half of the largest smoothed percent change of the region during 4OMI in the localizer.
    prep: "online" (motion correction only) or "smoothed" (M1)."""
    i = np.concatenate(r["roi"][rule])
    y = (r["online"]["loc"] if prep == "online" else r["ts"]["loc", True])[i].mean(0)
    bl = r["blocks"]["loc"]
    if base == "all":
        p = 100 * (three_point(y) / y[base_index(bl, "SS", len(y))].mean() - 1)
    else:
        p = last_baseline_psc(y, bl, "SS", True, SHIFT)
    return 0.5 * np.nanmax(p[base_index(bl, "4OMI", len(y), shift)])


# ---------------------------------------------------------------- all participants
def _job(a):
    return align(process(*a), True)


def load_all(files, workers=4):
    """process() and align() for every participant, in parallel processes."""
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_job, [(s, files) for s in SUBS]))


_SHARED = {}   # participants' data, inherited by forked workers without a copy


def _realign_job(a):
    i, seed = a
    r = dict(_SHARED["R"][i])
    r["M"], r["M_t1"], _ = register(r["t1"].astype(np.float32), r["t1aff"], r["mean"], r["aff"], seed)
    r = align(r, True)
    return {k: r[k] for k in ("M", "near_mni", "lot", "loc_t", "roi", "peaks", "loc_maps", "beta", "grid_mean")}


def _series_job(a):
    i, M, masks = a
    r = {**_SHARED["R"][i], "M": M}
    grid = mni_grid()[0]
    u = np.any(list(masks.values()), axis=0)
    y = {q: to_grid(r, q, grid[u]) for q in ("nf2", "nf3")}
    return {k: {q: y[q][m[u]].mean(0) for q in y} for k, m in masks.items()}


def fork_map(f, jobs, R, workers=4):
    import multiprocessing as mp
    _SHARED["R"] = R
    with mp.get_context("fork").Pool(workers) as p:
        return p.map(f, jobs, chunksize=1)


def reseed(R, seed):
    """The participants with the alignment drawn again under another seed."""
    new = fork_map(_realign_job, [(i, seed) for i in range(len(R))], R)
    return [{**r, **n} for r, n in zip(R, new)]


def region_series(R, masks):
    """{region: [{run: mean series} per participant]} of boolean masks on the MNI grid."""
    out = fork_map(_series_job, [(i, r["M"], masks) for i, r in enumerate(R)], R)
    return {k: [o[k] for o in out] for k in masks}


def group_map(R, spikes, ar, grid, mask, ok, min_vox):
    """Whole-brain ANOVA over SI, 2OMI and 4OMI. Returns F on the grid, FDR p threshold, clusters."""
    B = np.stack([r["beta"][spikes, ar] for r in R])
    Y = np.stack([0 * B[..., 0], B[..., 0], B[..., 1]], 1)[:, :, ok]
    F, p = rm_anova(Y)
    th = fdr_threshold(p)
    FF, sig = np.zeros(len(grid)), np.zeros(len(grid), bool)
    FF[ok], sig[ok] = F, p <= th
    return FF, th, {m: clusters(sig, mask, m) for m in min_vox}


def group_map_1mm(R, spikes, ar, grid, mask, ok, fine):
    """group_map() on a 1 mm grid (`fine`: points and mask), for the 1 mm reading of the 10-voxel rule.
    The first-level betas of the 3 mm grid, smooth at 8 mm, are interpolated linearly; only points
    whose neighbors are all covered are kept. Returns F, FDR p threshold, clusters of ten 1 mm voxels."""
    def fill(v):
        vol = np.zeros(mask.shape, np.float32)
        vol[mask] = np.where(ok, v, 0)
        return vol
    pts, fmask = fine
    vox = (pts - np.array([-78.0, -111.0, -69.0])).T / 3
    at = lambda v: ndimage.map_coordinates(fill(v), vox, order=1)
    keep = at(np.ones(len(grid))) > 0.999
    vox = vox[:, keep]
    Y = np.stack([np.stack([np.zeros(keep.sum(), np.float32), *(at(r["beta"][spikes, ar][:, j]) for j in (0, 1))]) for r in R])
    F, p = rm_anova(Y)
    th = fdr_threshold(p)
    FF, sig = np.zeros(len(pts), np.float32), np.zeros(len(pts), bool)
    FF[keep], sig[keep] = F, p <= th
    return FF, th, clusters(sig, fmask, 10)


def chance_overlap(region, sig, ok, mask):
    """Share of all shifts of a region over the grid that touch a surviving voxel, among the shifts that
    keep at least 90% of the region's covered voxels covered. A reference for matching rule (b)."""
    from scipy.signal import fftconvolve
    def vol(v):
        x = np.zeros(mask.shape, np.float32)
        x[mask] = v
        return x
    k = vol(region & ok)[::-1, ::-1, ::-1]
    n = (region & ok).sum()
    hit, cov = (fftconvolve(vol(v), k) for v in (sig, ok))
    use = cov >= 0.9 * n
    return float((hit[use] > 0.5).mean()), int(use.sum())


def block_curves(series, R, subs=None, pre=1, post=12):
    """{condition: list over participants of block windows} from series[i][run], percent of SI (M5)."""
    W = {c: [] for c in IMAG}
    for i in subs if subs is not None else range(len(R)):
        w = {c: [] for c in IMAG}
        for q in ("nf2", "nf3"):
            b = R[i]["blocks"][q]
            c = curves(psc(series[i][q], b), [x[0] for x in b], [x[2] for x in b], pre, post)
            for k in IMAG:
                w[k].append(c[k])
        for k in IMAG:
            W[k].append(np.concatenate(w[k]))
    return W


def clean(y, par):
    """A series without what the six realignment parameters explain, its spike volumes set to NaN."""
    X = nuisance(par, True)
    b = np.linalg.pinv(X) @ y
    y = y - X[:, 1:7] @ b[1:7]
    return np.where(fd(par) > FD_SPIKE, np.nan, y)


def cue_curves(series, R, pre=2, post=8, motion=False, baseline=False):
    """{valence: list over participants of windows} around cues in 2OMI and 4OMI blocks, percent of
    the run's mean (Results, Interpreting the Valence of the Feedback, paragraph 1).

    Two variants the paper does not describe, for checks only: `motion` removes the realignment
    parameters and leaves out spike volumes; `baseline` takes each window's mean before the cue away."""
    W = {1: [], -1: []}
    for i, r in enumerate(R):
        w = {1: [], -1: []}
        for q in ("nf2", "nf3"):
            cu = r["cues"][q]
            cu = cu[cu.cond != "SI"]
            y = pct(series[i][q])
            c = curves(clean(y, r["par"][q]) if motion else y, cu.onset, list(cu.valence), pre, post)
            if baseline:
                c = {v: w - nanmean(w[:, :pre], 1)[:, None] for v, w in c.items()}
            for v in w:
                w[v].append(c.get(v, np.zeros((0, pre + post + 1))))
        for v in w:
            W[v].append(np.concatenate(w[v]))
    return W


def valence_betas(series, R, active_only, with_conditions, spikes, ar):
    """Positive and negative beta per participant (NaN without positive cues) and, for the fixed-effects
    test, the contrast and its variance."""
    out = []
    for i, r in enumerate(R):
        X = stack([valence_design(r, q, active_only, with_conditions, spikes) for q in ("nf2", "nf3")],
                  5 if with_conditions else 3)
        if not (np.abs(X[:, 0]).sum() and np.abs(X[:, 1]).sum()):
            out.append([np.nan] * 4)
            continue
        B, S, V, _ = glm(np.concatenate([pct(series[i][q]) for q in ("nf2", "nf3")]), X, ar)
        c = np.r_[1, -1, np.zeros(X.shape[1] - 2)]
        out.append([B[0, 0], B[0, 1], c @ B[0], S[0] * (c @ V[0] @ c)])
    return np.array(out)


def valence_tests(b):
    """(mean positive beta, mean negative beta, paired t, its p, fixed-effects z, its p)."""
    b = b[~np.isnan(b[:, 0])]
    t = stats.ttest_rel(b[:, 0], b[:, 1])
    z = b[:, 2].sum() / np.sqrt(b[:, 3].sum())
    return b[:, 0].mean(), b[:, 1].mean(), t.statistic, t.pvalue, z, 2 * stats.norm.sf(abs(z))


# ---------------------------------------------------------------- network regions and Table 1
REGION = {"Lput": 9, "Rput": 4, "Lins": 13, "Rins": 1, "Lmtg": 14, "Rpcc": 5, "Lnac": 7}   # index in TABLE1


def coverage(R):
    """Voxels of the grid with signal in every participant, in both feedback runs."""
    return np.all([r["grid_mean"] > brain_threshold(r["mean"]) for r in R], axis=0)


def nearest_cluster(lab, grid, xyz):
    """(distance, label) of the surviving voxel nearest to a point."""
    k = np.flatnonzero(lab > 0)
    d = np.linalg.norm(grid[k] - xyz, axis=1)
    return d.min(), lab[k[d.argmin()]]


def network_regions(lab, grid, covered):
    """Masks per (region, reading): "cluster", the cluster within 8 mm of the Table 1 position (None
    when there is none), "sphere", covered voxels within 8 mm, and "part" of the right insula."""
    P = tal2mni(np.array([t[:3] for t in TABLE1], float))
    out = {}
    for n, i in REGION.items():
        out[n, "sphere"] = covered & (np.linalg.norm(grid - P[i], axis=1) <= 8)
        d, l = nearest_cluster(lab, grid, P[i])
        out[n, "cluster"] = lab == l if d <= 8 else None
    if out["Rins", "cluster"] is not None:
        out["Rins", "part"] = out["Rins", "cluster"] & ifg_insula("R", grid)
    return out


def outcomes(R):
    """(measured value as text, outcome) of every tested claim under the primary readings (the table of
    the notebook's first cell). The notebook uses it to compare the five seeds of the alignment and to
    leave participants out; the claims' own cells apply the criteria to every reading."""
    return {**target_outcomes(R), **network_outcomes(R)}


def with_box(r, rule, box=(2, 2, 3)):
    """The participant with another box for the target region, used as its "t5" region."""
    return {**r, "roi": {"t5": region(r, rule, box)[0]}}


def target_outcomes(R):
    """outcomes() of the claims on the target region."""
    o, n = {}, len(R)
    v5 = [[(r["loc_maps"][True, True, True][atlas_mask("juelich", [f"GM_Visual_cortex_V5_{h}"], r["near_mni"])] > T_LOC).sum() for h in SIDES] for r in R]
    k = int((np.array(v5) > 0).all(1).sum())
    o["fig2-target-identified"] = f"{k} of {n}", "reproduced" if k == n else "partially" if k > n / 2 else "not"
    ta = np.array([tau(r, "online", "t5", "all", 0) for r in R])
    ok = abs(ta.mean() - .52) <= .16 and abs(ta.min() - .34) <= .034 and abs(ta.max() - .74) <= .074
    o["text-threshold-tau"] = f"{ta.mean():.2f}, {ta.min():.2f}, {ta.max():.2f}", "reproduced" if ok else "not"
    m = [[modulation(r, q, True, "t5", True, True) for q in (("nf1",), ("nf2",), ("nf3",), ("nf4",), ("nf2", "nf3"))] for r in R]
    t = np.array([[x[0] for x in row] for row in m])
    b = np.array([[0, *np.mean([x[2] for x in row[1:3]], 0)] for row in m])
    F, p = rm_anova(b[..., None])
    o["text-target-no-condition-difference"] = f"F {F[0]:.2f}, p {p[0]:.2f}", "reproduced" if p[0] >= .05 else "not"
    g = t[:, :4].mean(0)
    o["fig4-success-declines"] = " ".join(f"{x:.2f}" for x in g), "reproduced" if (np.diff(g) < 0).all() else "partially" if g[3] < g[0] else "not"
    win = [i for i in range(n) if t[i, 4] > stats.t.ppf(.95, m[i][4][1])]
    o["text-four-of-ten-modulate"] = f"{len(win)} ({' '.join(R[i]['sub'][-2:] for i in win)})", "reproduced" if len(win) == 4 else "not"
    W = block_curves([{q: roi_ts(r, q, True, "t5") for q in ("nf2", "nf3")} for r in R], R, win)
    c = {k: average(W[k], False)[1:13] for k in IMAG}
    h = [bool(0 < y.argmax() < 10 and y[0] < y[7:11].mean() < y.max()) for y in c.values()]
    o["fig5-response-shape"] = f"2OMI {h[0]}, 4OMI {h[1]}", "reproduced" if all(h) else "partially" if any(h) else "not"
    x = c["4OMI"].max() - c["2OMI"].max()
    o["fig5-peak-4omi-higher"] = f"{x:+.4f}", "reproduced" if x > 0 else "not"
    rr = [stats.pearsonr(ta, t[:, j]) for j in (1, 2)]
    o["fig6-threshold-unrelated-to-success"] = f"r {rr[0].statistic:.2f}, {rr[1].statistic:.2f} (p {rr[0].pvalue:.3f}, {rr[1].pvalue:.3f})", "reproduced" if min(x.pvalue for x in rr) >= .05 else "not"
    return o


def network_outcomes(R):
    """outcomes() of the claims on the whole-brain map and its regions."""
    o = {}
    grid, mask, _ = mni_grid()
    cov = coverage(R)
    _, _, L = group_map(R, True, True, grid, mask, cov, (10,))
    lab, P = L[10], tal2mni(np.array([t[:3] for t in TABLE1], float))
    near = np.array([nearest_cluster(lab, grid, q)[0] for q in P]) <= 8
    k = int(near.sum())
    o["table1-condition-clusters"] = f"{k} of 15", "reproduced" if k >= 12 else "partially" if k >= 8 else "not"
    reg = network_regions(lab, grid, cov)
    f = {n: reg[n, "cluster"] is not None for n in ("Lnac", "Lput", "Rput", "Lins", "Rins")}
    f["Rins"] = f["Rins"] and bool(reg["Rins", "part"].any())
    k = sum(f.values())
    o["fig3-reward-salience-clusters"] = f"{k} of 5", "reproduced" if k == 5 else "partially" if (f["Lnac"] or f["Lput"] or f["Rput"]) and (f["Lins"] or f["Rins"]) else "not"
    use = {n: reg[n, "cluster"] if reg[n, "cluster"] is not None else reg[n, "sphere"] for n in REGION}
    S = region_series(R, use)
    B = {n: [average(w, False)[1:13] for w in block_curves(S[n], R).values()] for n in REGION}
    mean = {n: [y.mean() for y in B[n]] for n in REGION}
    up = [min(mean[n]) > 0 for n in ("Lput", "Rput")]
    o["fig7ab-putamen-active"] = ", ".join(f"{min(mean[n]):+.3f}" for n in ("Lput", "Rput")), "reproduced" if all(up) else "partially" if any(up) else "not"
    D = {n: mean[n][1] - mean[n][0] for n in REGION}
    up = [D[n] > 0 for n in ("Lput", "Rput")]
    o["fig7ab-putamen-4omi-greater"] = f"{D['Lput']:+.3f}, {D['Rput']:+.3f}", "reproduced" if all(up) else "partially" if any(up) else "not"
    up, ins, put = [D[n] > 0 for n in ("Lins", "Rins")], (D["Lins"] + D["Rins"]) / 2, (D["Lput"] + D["Rput"]) / 2
    act = min(min(mean[n]) for n in ("Lins", "Rins")) > 0
    o["fig7cd-insula-4omi-greater"] = f"insula {ins:+.3f}, putamen {put:+.3f}", "reproduced" if act and all(up) and ins < put else "partially" if any(up) else "not"
    up = [max(mean[n]) < 0 for n in ("Rpcc", "Lmtg")]
    o["fig7ef-dmn-deactivation"] = f"{max(mean['Rpcc']):+.3f}, {max(mean['Lmtg']):+.3f}", "reproduced" if all(up) else "partially" if any(up) else "not"
    E = {n: [average(w, False)[2:].mean() for w in cue_curves(S[n], R).values()] for n in REGION}
    k = sum(E[n][0] > E[n][1] for n in ("Lput", "Rput", "Lins", "Rins"))
    o["fig8-positive-stronger"] = f"{k} of 4", "reproduced" if k == 4 else "partially" if k >= 2 else "not"
    V = {n: valence_tests(valence_betas(S[n], R, True, False, True, True)) for n in REGION}
    six = ("Lput", "Rput", "Lins", "Rins", "Lmtg", "Rpcc")
    hi, sg = sum(V[n][0] > V[n][1] for n in six), sum(V[n][0] > V[n][1] and V[n][3] < .05 for n in six)
    o["fig9-valence-betas"] = f"higher {hi}, significant {sg} of 6", "reproduced" if sg == 6 else "partially" if hi == 6 or sg >= 3 else "not"
    v = V["Lnac"]
    up = E["Lnac"][0] > E["Lnac"][1] and v[0] > v[1]
    o["text-ventral-striatum-valence"] = f"{v[0]:+.2f}/{v[1]:+.2f}, p {v[3]:.3f}", "reproduced" if up and v[3] < .05 else "partially" if up else "not"
    return o
