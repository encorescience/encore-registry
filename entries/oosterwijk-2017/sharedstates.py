"""Loading, single-trial and condition GLMs, spatial normalization, MVPA and group statistics for
OpenNeuro ds002547 (SharedStates), snapshot 1.1.0, as used by Oosterwijk et al. (2017),
doi:10.1093/scan/nsx037.

Where the parameters come from. "Header" is the opening comment of claims/oosterwijk-2017.yaml, which cites the
paper and its code.

- Motion correction: already applied in the deposited fMRIPrep 1.5.8 output (FSL MCFLIRT, the paper's tool),
  derivatives/fmriprep, space-T1w, on the functional grid of 3 x 3 x 3.3 mm. The paper used native functional
  space. fMRIPrep also applied a fieldmap-less distortion correction, which the paper does not mention and whose effect on
  the results is not known.
- Slice timing correction: Methods, Preprocessing and single-trial modeling. fMRIPrep was run without it
  (code/run_fmriprep.sh, --ignore slicetiming), so it is done here, after motion correction as in FSL, to the middle
  of the TR. The slice a voxel was acquired in is found by a rigid registration of the run's
  T1w-space reference to the first volume of the raw run, whose sidecar gives SliceTiming.
- Smoothing: Gaussian, 5 mm FWHM (Methods), normalized inside the brain mask.
- Response: FSL's canonical double gamma (Methods, "double gamma"; lags 6 and 16 s, SDs 2.449 and 4 s, ratio 6).
- High-pass filter: FSL's Gaussian-weighted running line, sigma = cutoff / (2 TR). Reading O1 (Header).
- Prewhitening: FILM's scheme (Woolrich et al. 2001), a Tukey-tapered autocorrelation of the residuals with
  M = sqrt(T). Standard choice for speed: voxels are grouped in 30 bins of lag-1 autocorrelation, and each
  bin uses its mean autocorrelation.
- MVPA: Methods, MVPA pipeline and Cross-validation scheme (Header, shared method, steps 3 and 4).
- Group level: FLAME stage 1 (Methods; Woolrich et al. 2004), restricted maximum likelihood for the between-subject variance.
- Cluster correction: FSL's Gaussian random field formulas, after smoothest.cc and infer.cc of FSL 5.0.9, with the correction
  of the smoothness for degrees of freedom.
- Standard space: the paper's is MNI152, 2 mm (Methods), the space of FSL and of the Harvard-Oxford, gray-matter and brain masks.
  fMRIPrep normalized to another template, MNI152NLin2009cAsym. A point of MNI152 is therefore taken to MNI152NLin2009cAsym with
  TemplateFlow's transform between the two templates (MNI152NLin6Asym is FSL's MNI152), and from there to the subject. The file
  maps points of MNI152NLin2009cAsym to MNI152, so it is inverted; the third notebook checks the direction.
"""
import hashlib
import io
import json
import re
import tarfile
import time
import zlib

import h5py
import nibabel as nib
import numpy as np
import pandas as pd
import requests
from isal import isal_zlib
from scipy import ndimage, optimize, special, stats
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

DATASET, TAG = "ds002547", "1.1.0"          # openneuro:ds002547/1.1.0, doi:10.18112/openneuro.ds002547.v1.1.0
API = "https://openneuro.org/crn/graphql"
SKBOLD = "https://raw.githubusercontent.com/lukassnoek/skbold/8f791d725ca0ed4c7519e6480bc5bb98433b2a7c/skbold/data/ROIs/"
CODE = "https://raw.githubusercontent.com/lukassnoek/SharedStates/8be60c7cfe271ec3bbbcaa73b5a1da704feab1b7/"
# TemplateFlow's transform between the two templates, pinned by the version of the object and its MD5.
TEMPLATE = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_from-MNI152NLin6Asym_mode-image_xfm.h5?versionId=12I4TcxX.7j.IpUsizjOlWeIRHGCXKC."
TEMPLATE_MD5 = "1f9b29f2d5cb898cc97243fe92ee9304"
CLASSES = ["action", "interoception", "situation"]
TR = 2.0
PERM_TOL = .05      # solver tolerance in permuted fits (scikit-learn's default is 1e-3), for speed; see the notebook's check
RUNS = ["self_run-1", "self_run-2", "other"]
MNI_SHAPE = (91, 109, 91)
MNI_AFFINE = np.array([[-2., 0, 0, 90], [0, 2, 0, -126], [0, 0, 2, -72], [0, 0, 0, 1]])


def seed(claim, k=0):
    """The protocol's seed of a claim's generator (author, step 3)."""
    return zlib.crc32(f"oosterwijk-2017/{claim}".encode()) + k


# ---------------------------------------------------------------- archive
def get(url, headers=None):
    for i in range(6):
        try:
            r = requests.get(url, headers=headers, timeout=180)
            if r.status_code in (200, 206):
                return r.content
        except requests.RequestException:
            pass
        time.sleep(2 ** i)
    raise IOError(f"cannot read {url}")


def list_files():
    q = '{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed directory id urls}}}' % (DATASET, TAG)
    r = requests.post(API, json={"query": q}, timeout=300)
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def read_bytes(files, name):
    return get(files[name]["urls"][0])


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(read_bytes(files, name)), sep="\t", na_values="n/a")


def nifti(raw):
    """A gzipped NIfTI in memory as (data array in file order, header, affine). Float32 files are not copied."""
    d = isal_zlib.decompress(raw, 31)
    h = nib.Nifti1Header(d[:348])
    off = int(h["vox_offset"])
    x = np.frombuffer(d, h.get_data_dtype(), int(np.prod(h.get_data_shape())), off).reshape(h.get_data_shape(), order="F")
    sl, it = h.get_slope_inter()
    if (sl not in (None, 1.0)) or (it not in (None, 0.0)):
        x = x.astype("f4") * (1 if sl is None else sl) + (0 if it is None else it)
    return x, h, h.get_best_affine()


def first_volume(files, name):
    """The first volume of a raw BOLD run, from the first bytes of the file."""
    raw = get(files[name]["urls"][0], {"Range": "bytes=0-3000000"})
    d = zlib.decompressobj(31).decompress(raw)
    h = nib.Nifti1Header(d[:348])
    s = h.get_data_shape()[:3]
    x = np.frombuffer(d, h.get_data_dtype(), int(np.prod(s)), int(h["vox_offset"])).reshape(s, order="F")
    return x.astype("f4"), h, h.get_best_affine()


# ---------------------------------------------------------------- slice timing
def _rigid(p, c):
    from scipy.spatial.transform import Rotation
    m = np.eye(4)
    m[:3, :3] = Rotation.from_euler("xyz", p[3:], degrees=True).as_matrix()
    m[:3, 3] = c + p[:3] - m[:3, :3] @ c
    return m


def native_slices(ref, ref_aff, mask, raw, raw_aff):
    """The (fractional) native slice of every masked voxel, and the correlation of the two images after rigid registration."""
    ijk = np.array(np.nonzero(ndimage.binary_dilation(mask, iterations=2)))
    pts = nib.affines.apply_affine(ref_aff, ijk.T)
    a = ndimage.gaussian_filter(ref.astype("f4"), 1.3)[tuple(ijk)]
    b = ndimage.gaussian_filter(raw, 1.3)
    c, inv = pts.mean(0), np.linalg.inv(raw_aff)
    sub = slice(None, None, 7)

    def cost(p, s=sub):
        q = nib.affines.apply_affine(inv @ _rigid(p, c), pts[s])
        v = ndimage.map_coordinates(b, q.T, order=1, mode="constant")
        return -np.corrcoef(v, a[s])[0, 1] if v.std() > 0 else 0.       # no overlap: no correlation
    w = b > np.percentile(b, 75)
    com = nib.affines.apply_affine(raw_aff, np.array(np.nonzero(w)).mean(1)) - nib.affines.apply_affine(ref_aff, np.array(np.nonzero(mask)).mean(1))
    best = None
    for start in ([0, 0, 0, 0, 0, 0], [*com, 0, 0, 0], [*com, -12, 0, 0], [*com, 12, 0, 0]):
        r = optimize.minimize(cost, start, method="Powell", options=dict(xtol=.02, ftol=1e-5, maxiter=6))
        if best is None or r.fun < best.fun:
            best = r
        if best.fun < -.93:
            break
    q = nib.affines.apply_affine(inv @ _rigid(best.x, c), nib.affines.apply_affine(ref_aff, np.array(np.nonzero(mask)).T))
    return q[:, 2], -cost(best.x, slice(None)), best.x


def shift_time(Y, shift):
    """Y (voxels x time) resampled at t + shift (in volumes, one value a voxel), by Fourier interpolation with mirrored ends."""
    n, pad = Y.shape[1], 16
    slope = np.linspace(0, 1, n, dtype="f4")
    a, b = Y[:, :1], Y[:, -1:] - Y[:, :1]
    Z = np.pad(Y - a - b * slope, ((0, 0), (pad, pad)), mode="symmetric")
    f = np.fft.rfftfreq(Z.shape[1]).astype("f4")
    out = np.empty_like(Y)
    for i in range(0, len(Y), 8000):
        s = slice(i, i + 8000)
        out[s] = np.fft.irfft(np.fft.rfft(Z[s], axis=1) * np.exp(2j * np.pi * f * shift[s, None]), Z.shape[1], axis=1)[:, pad:-pad]
    return out + a + b * slope


# ---------------------------------------------------------------- GLM
def hrf(dt):
    """FSL's canonical double gamma."""
    t = np.arange(0, 32, dt)
    g = lambda m, s: stats.gamma.pdf(t, (m / s) ** 2, scale=s ** 2 / m)
    h = g(6, 2.449) - g(16, 4) / 6
    return h / h.sum()


def regressors(events, n, derivative=False):
    """One column per (onset, duration), convolved, sampled at the middle of each volume (the reference of the slice
    timing correction)."""
    dt = .05
    m = int((n * TR + 40) / dt)
    X = []
    for on, du in events:
        u = np.zeros(m)
        for o, d in zip(np.atleast_1d(on), np.atleast_1d(du)):
            u[int(round(o / dt)):int(round((o + d) / dt))] = 1
        c = np.convolve(u, hrf(dt))[:m]
        X.append(c)
        if derivative:
            X.append(np.gradient(c, dt))
    X = np.array(X)
    return X[:, np.round((np.arange(n) + .5) * TR / dt).astype(int)].T


def highpass(n, cutoff):
    """The matrix that subtracts FSL's Gaussian-weighted running line (cutoff in s), or the mean when cutoff is None."""
    if cutoff is None:
        return np.eye(n) - 1 / n
    s, t = cutoff / (2 * TR), np.arange(n)
    S = np.zeros((n, n))
    for i in range(n):
        w = np.exp(-.5 * ((t - i) / s) ** 2) * (np.abs(t - i) <= 3 * s)
        d = t - i
        a, b, c = w.sum(), (w * d).sum(), (w * d * d).sum()
        S[i] = w * (c - b * d) / (a * c - b * b)
    H = np.eye(n) - S
    return H - H.mean(0)


def lowpass(n, cutoff):
    """FSL's Gaussian low-pass (cutoff in s), sigma = cutoff / (2 TR) volumes, as for the high-pass filter."""
    t = np.arange(n)
    W = np.exp(-.5 * ((t[:, None] - t) / (cutoff / (2 * TR))) ** 2)
    return W / W.sum(1, keepdims=True)


def glm(Y, X, filt, contrasts, nbins=30):
    """Prewhitened GLM. Y voxels x time, X time x regressors, contrasts k x regressors. Returns copes and varcopes (k x voxels)."""
    n = len(X)
    Y = Y @ filt.T.astype("f4")
    X = filt @ X
    X = X[:, X.std(0) > 1e-8 * X.std(0).max()] if contrasts is None else X
    U = np.linalg.svd(X, full_matrices=False)
    Q = U[0][:, U[1] > 1e-8 * U[1][0]].astype("f4")
    R = Y - (Y @ Q) @ Q.T
    M = int(round(np.sqrt(n)))
    v = (R * R).sum(1)
    ac = np.stack([(R[:, k:] * R[:, :n - k]).sum(1) / v for k in range(1, M)], 1)
    order = np.argsort(ac[:, 0])
    C = contrasts
    cope, var = np.empty((len(C), len(Y)), "f4"), np.empty((len(C), len(Y)), "f4")
    taper = .5 * (1 + np.cos(np.pi * np.arange(1, M) / M))
    for ix in np.array_split(order, nbins):
        r = np.zeros(2 * n)
        r[0] = 1
        r[1:M] = np.nanmean(ac[ix], 0) * taper
        r[-(M - 1):] = r[1:M][::-1]
        S = np.maximum(np.fft.rfft(r).real, 1e-2)
        w = np.fft.irfft(1 / np.sqrt(S), 2 * n)
        W = w[(np.arange(n)[:, None] - np.arange(n)) % (2 * n)]
        WX = W @ X
        P = np.linalg.pinv(WX)
        WY = Y[ix] @ W.T.astype("f4")
        B = WY @ P.T.astype("f4")
        s2 = ((WY - B @ WX.T.astype("f4")) ** 2).sum(1) / (n - np.linalg.matrix_rank(WX))
        cope[:, ix] = (B @ C.T.astype("f4")).T
        var[:, ix] = np.einsum("ij,jk,ik->i", C, P @ P.T, C)[:, None] * s2
    return cope, var


def smooth(D, mask, fwhm, zooms):
    """Gaussian smoothing of a 4D array inside the mask. Returns voxels x time."""
    if fwhm == 0:
        return D[mask]
    s = [fwhm / 2.3548 / z for z in zooms]
    m = ndimage.gaussian_filter(mask.astype("f4"), s)[mask]
    out = np.empty((mask.sum(), D.shape[3]), "f4")
    for t in range(D.shape[3]):
        out[:, t] = ndimage.gaussian_filter(D[..., t] * mask, s)[mask] / m
    return out


MOTION = ["trans_x", "trans_y", "trans_z", "rot_x", "rot_y", "rot_z"]
BASE = "derivatives/fmriprep/{sub}/{ses}/func/{sub}_{ses}_task-{run}_"


def load_run(files, sub, ses, run):
    """A run in T1w space: 4D data with slice timing corrected, brain mask, affine, events, motion, and checks."""
    b = BASE.format(sub=sub, ses=ses, run=run)
    D, h, aff = nifti(read_bytes(files, b + "space-T1w_desc-preproc_bold.nii.gz"))
    mask = nifti(read_bytes(files, b + "space-T1w_desc-brain_mask.nii.gz"))[0] > 0
    ref = nifti(read_bytes(files, b + "space-T1w_boldref.nii.gz"))[0]
    rawname = f"{sub}/{ses}/func/{sub}_{ses}_task-{run}_bold"
    raw, rh, raff = first_volume(files, rawname + ".nii.gz")
    side = json.loads(read_bytes(files, rawname + ".json"))
    ev = read_tsv(files, f"{sub}/{ses}/func/{sub}_{ses}_task-{run}_events.tsv")
    conf = read_tsv(files, b + "desc-confounds_regressors.tsv")
    sl, r, p = native_slices(ref, aff, mask, raw, raff)
    st = np.array(side["SliceTiming"])
    t = np.interp(sl, np.arange(len(st)), st)
    Y = shift_time(np.asarray(D[mask], "f4"), (TR / 2 - t).astype("f4") / TR)
    D = np.zeros(D.shape, "f4")
    D[mask] = Y
    info = dict(sub=sub, ses=ses, run=run, volumes=D.shape[3], raw_volumes=int(rh["dim"][4]), tr_header=float(h["pixdim"][4]),
                raw_shape=raw.shape, raw_zooms=tuple(np.round(rh.get_zooms()[:3], 2).tolist()), slices=len(st),
                registration_r=r, tilt=p[3], max_fd=float(conf.framewise_displacement.max()),
                mean_fd=float(conf.framewise_displacement.mean()),
                range_mm=float(np.ptp(conf[MOTION[:3]].values, axis=0).max()), brain_voxels=int(mask.sum()))
    return D, mask, aff, ev, conf[MOTION].values, info


def design(ev, n, kind, confound, motion):
    """Design matrix, the number of columns of interest and their labels. kind 'trial': a regressor for each trial; 'condition':
    one for each class. The OF-task cue is a regressor in both (Header, shared method step 2; for the
    condition model an assumption, as the paper does not say). confound: 'none', 'motion', 'derivative' (reading O2)."""
    task = ev[ev.trial_type != "cue"]
    cue = ev[ev.trial_type == "cue"]
    if kind == "trial":
        E = [(o, d) for o, d in zip(task.onset, task.duration)]
        lab = task.trial_type.map(CLASSES.index).values
    else:
        E = [(task.onset[task.trial_type == c].values, task.duration[task.trial_type == c].values) for c in CLASSES]
        lab = np.arange(3)
    k = len(E)
    if len(cue):
        E = E + [(cue.onset.values, cue.duration.values)]
    X = regressors(E, n)
    if confound == "derivative":
        X = np.hstack([X, regressors(E, n, True)[:, 1::2]])
    if confound == "motion":
        X = np.hstack([X, motion])
    return X, k, lab


# contrasts of the condition model: the three classes, then the three pairwise differences
CON = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, -1, 0], [1, 0, -1], [0, 1, -1]], float)


SHIFTS = np.arange(-8, 9, 2)


def clock(Y, ev, n):
    """Variance explained by the class differences (two regressors) when the events are moved by each of SHIFTS seconds, averaged over the
    1% of voxels best explained at any shift: a check that events and volumes share a clock."""
    H = highpass(n, 100)
    Y = Y @ H.T.astype("f4")
    Y /= np.linalg.norm(Y, axis=1, keepdims=True) + 1e-9
    R = []
    for d in SHIFTS:
        e = ev[ev.trial_type != "cue"]
        X = np.stack([regressors([(np.maximum(e.onset[e.trial_type == c].values + d, 0), e.duration[e.trial_type == c].values)], n)[:, 0] for c in CLASSES], 1)
        X = H @ (X - X.mean(1, keepdims=True))[:, :2]
        Q = np.linalg.qr(X)[0].astype("f4")
        R.append(((Y @ Q) ** 2).sum(1))
    R = np.array(R)
    top = R.max(0) >= np.percentile(R.max(0), 99)
    return R[:, top].mean(1)


def session(files, sub, ses, specs, gm=None):
    """All GLMs of one session. specs: list of dicts (name, kind, hp, confound, fwhm, lp). Returns
    {name: {run: ...}} with single-trial t-values (trials x GM voxels) and labels, or condition copes and varcopes
    (brain voxels), the run checks, the grid."""
    out, infos, grid = {s["name"]: {} for s in specs}, [], None
    masks = []
    for run in RUNS:
        D, mask, aff, ev, motion, info = load_run(files, sub, ses, run)
        infos.append(info)
        if grid is None:
            grid = dict(shape=mask.shape, affine=aff)
        assert mask.shape == grid["shape"] and np.allclose(aff, grid["affine"], atol=1e-3)
        n = D.shape[3]
        zooms = np.sqrt((aff[:3, :3] ** 2).sum(0))
        cache = {}
        masks.append(mask)
        info["clock"] = clock(smooth(D, mask, 5, zooms), ev, n)
        for s in specs:
            f = s.get("fwhm", 5)
            if f not in cache:
                cache = {f: smooth(D, mask, f, zooms)}
            Y = cache[f]
            X, k, lab = design(ev, n, s["kind"], s.get("confound", "none"), motion)
            H = highpass(n, s.get("hp"))
            if s.get("lp"):
                H = lowpass(n, s["lp"]) @ H
            C = np.eye(k, X.shape[1]) if s["kind"] == "trial" else np.hstack([CON, np.zeros((6, X.shape[1] - 3))])
            if s["kind"] == "trial":
                keep = gm[mask]
                c, v = glm(Y[keep], X, H, C)
                T = np.zeros((k, gm.sum()), "f4")
                T[:, mask[gm]] = np.nan_to_num(c / np.sqrt(v))
                out[s["name"]][run] = (T, lab)
            else:
                c, v = glm(Y, X, H, C)
                out[s["name"]][run] = (c, v, mask)
        del D
    vox = None
    if gm is not None:                      # gray-matter voxels inside the brain mask of all three runs
        vox = gm & np.all(masks, 0)
        for s in specs:
            if s["kind"] == "trial":
                out[s["name"]] = {r: (T[:, vox[gm]], lab) for r, (T, lab) in out[s["name"]].items()}
    grid["vox"] = vox
    return out, infos, grid


# ---------------------------------------------------------------- normalization
class Warp:
    """fMRIPrep's composite transform from-T1w_to-MNI152NLin2009cAsym: maps a point of MNI space to T1w space
    (ITK convention, LPS). linear=True keeps its affine part alone (reading O6 b)."""

    def __init__(self, raw):
        with h5py.File(io.BytesIO(raw), "r") as f:
            g = f["TransformGroup"]
            for k in g:
                t = g[k]["TransformType"][()][0].decode()
                if "Displacement" in t:
                    fx = g[k]["TransformFixedParameters" if "TransformFixedParameters" in g[k] else "TranformFixedParameters"][()]
                    pa = g[k]["TransformParameters" if "TransformParameters" in g[k] else "TranformParameters"][()]
                    self.size, self.origin, self.spacing = fx[:3].astype(int), fx[3:6], fx[6:9]
                    self.dir = fx[9:18].reshape(3, 3)
                    self.disp = pa.astype("f4").reshape(*self.size[::-1], 3)
                elif "Affine" in t or "Matrix" in t:
                    fx = g[k]["TransformFixedParameters" if "TransformFixedParameters" in g[k] else "TranformFixedParameters"][()]
                    pa = g[k]["TransformParameters" if "TransformParameters" in g[k] else "TranformParameters"][()]
                    self.A, self.t, self.c = pa[:9].reshape(3, 3), pa[9:12], fx[:3]

    def __call__(self, ras, linear=False):
        """MNI points (n x 3, RAS mm) to T1w points (RAS mm)."""
        p = ras * [-1, -1, 1]
        if not linear:
            q = (np.linalg.inv(self.dir) @ (p - self.origin).T).T / self.spacing
            p = p + np.stack([ndimage.map_coordinates(self.disp[..., i], q[:, ::-1].T, order=1, mode="nearest") for i in range(3)], 1)
        p = (p - self.c) @ self.A.T + self.c + self.t
        return p * [-1, -1, 1]


def mni_points(mask):
    return nib.affines.apply_affine(MNI_AFFINE, np.array(np.nonzero(mask)).T)


def sample(vol, affine, pts, order=1, mode="constant"):
    return ndimage.map_coordinates(vol, nib.affines.apply_affine(np.linalg.inv(affine), pts).T, order=order, mode=mode)


def warp_file(files, sub):
    return Warp(read_bytes(files, f"derivatives/fmriprep/{sub}/anat/{sub}_from-T1w_to-MNI152NLin2009cAsym_mode-image_xfm.h5"))


def standard_points(gm, brain=None, template=None):
    """Voxel centres of the masks (FSL's MNI152, 2 mm) as points of MNI152NLin2009cAsym, where fMRIPrep's transforms start.
    gm: gray matter; gm8: the same sampled at 1 mm, for gm_in_t1w; brain: brain mask; brain_linear: with the affine part of the
    template transform alone (reading O6 b); brain_direct: without the template transform, as if the two templates were one."""
    raw = get(TEMPLATE)
    assert hashlib.md5(raw).hexdigest() == TEMPLATE_MD5
    forward = Warp(raw)

    def t(p, linear=False):
        """The inverse of the file's transform, by fixed-point iteration, to better than 0.05 mm."""
        q = p.copy()
        for _ in range(12):
            e = p - forward(q, linear)
            if np.abs(e).max() < .05:
                return q
            q = q + e
        raise ValueError("the inverse of the template transform did not converge")
    ijk = np.array(np.nonzero(gm)).T
    q = np.concatenate([nib.affines.apply_affine(MNI_AFFINE, ijk + np.array([a, b, c])) for a in (-.25, .25) for b in (-.25, .25) for c in (-.25, .25)])
    P = dict(gm=t(mni_points(gm)), gm8=t(q))
    if brain is not None:
        b = mni_points(brain)
        P.update(brain=t(b), brain_linear=t(b, True), brain_direct=b, template=template[brain].astype("f4"))
    return P


def gm_in_t1w(warp, gm8, grid):
    """The code's gray-matter mask (values above 0) on the functional grid: the voxels that hold a mask voxel's centre, sampled at
    1 mm so that no functional voxel is skipped."""
    q = np.round(nib.affines.apply_affine(np.linalg.inv(grid["affine"]), warp(gm8))).astype(int)
    q = q[((q >= 0) & (q < grid["shape"])).all(1)]
    m = np.zeros(grid["shape"], bool)
    m[tuple(q.T)] = True
    return m


# ---------------------------------------------------------------- MVPA
def merge(o):
    """The two SF runs merged into 120 trials (Header, step 2), and the OF trials."""
    X = np.vstack([o["self_run-1"][0], o["self_run-2"][0]])
    return X, np.r_[o["self_run-1"][1], o["self_run-2"][1]], o["other"][0], o["other"][1]


def draw(y, n_test, rng):
    return np.concatenate([rng.choice(np.nonzero(y == c)[0], n_test, replace=False) for c in range(3)])


class Selector:
    """Standardization and voxel selection on the train trials of an iteration, from running totals (the same numbers as
    recomputing them on the train set, but only the test trials are read)."""

    def __init__(self, X, y):
        self.X = np.ascontiguousarray(X, dtype="f4")            # trials x voxels
        self.V = np.ascontiguousarray(X.T, dtype="f4")          # voxels x trials
        self.y, self.cq = y, None
        self.cs = np.stack([self.X[y == c].sum(0) for c in range(3)])
        self.s, self.q = self.X.sum(0), (self.X ** 2).sum(0)

    def scores(self, test, order="methods"):
        """Differentiation score of each voxel. order 'methods': standardize, then select (Methods, MVPA pipeline); 'code':
        select first, each class mean divided by the class's SD over trials (variant V1)."""
        y, T = self.y, self.X[test]
        yt = y[test]
        n = len(y) - len(test)
        nc = np.array([(y == c).sum() - (yt == c).sum() for c in range(3)])
        self.mean = (self.s - T.sum(0)) / n
        var = (self.q - np.einsum("ij,ij->j", T, T)) / n - self.mean ** 2
        self.sd = np.sqrt(np.where(var > 1e-8, var, 1))
        m = np.stack([(self.cs[c] - T[yt == c].sum(0)) / nc[c] for c in range(3)])
        if order == "methods":
            m /= self.sd
        else:
            if self.cq is None:
                self.cq = np.stack([(self.X[y == c] ** 2).sum(0) for c in range(3)])
            cv = np.stack([(self.cq[c] - (T[yt == c] ** 2).sum(0)) / nc[c] for c in range(3)]) - m ** 2
            m /= np.sqrt(np.where(cv > 1e-8, cv, 1))
        out = np.zeros(len(self.s), "f4")
        for i, j in ((0, 1), (0, 2), (1, 2)):
            d = m[i] - m[j]
            out += np.abs((d - d.mean(dtype="f8")) / d.std(dtype="f8")).astype("f4")
        return out / 3

    def scaled(self, sel, V=None):
        V = self.V if V is None else V
        return (V[sel] - self.mean[sel, None]) / self.sd[sel, None]


def svc(K, y, rs, tol=1e-3):
    """scikit-learn's SVC: linear (kernel given), C = 1, one-vs-one, probability output, otherwise default (Methods)."""
    return SVC(kernel="precomputed", C=1.0, probability=True, tol=tol, random_state=rs).fit(K, y)


def confusion(P, y):
    """Raw confusion matrix (true x predicted) by soft voting. P: trials x 3 summed probabilities. A trial never drawn for
    testing is left out (mvp_results.py, compute_score)."""
    p = np.where(P.sum(-1) > 0, P.argmax(-1), -1)
    return np.array([[np.sum((y == a) & (p == b)) for b in range(3)] for a in range(3)])


def precision(C, undefined=0.):
    """Diagonal precision of raw matrices (... true x predicted); a class never predicted gets `undefined` (Figure 3 legend: 0)."""
    s = C.sum(-2).astype(float)
    d = np.diagonal(C, axis1=-2, axis2=-1)
    return np.where(s > 0, d / np.where(s > 0, s, 1), undefined)


def recall(C):
    return np.diagonal(C, axis1=-2, axis2=-1) / C.sum(-1)


def mvpa(Xs, ys, Xo, yo, iterations, rng, n_test=4, thresholds=(2.3,), order="methods", n_perm=0, weights=False,
         full_train=False, perm_whole=False, halves=False,
         perm_weights=0, classify=True, snapshots=()):
    """The bagged pipeline of one subject: trained on (Xs, ys), tested on held-out trials of it and on trials of (Xo, yo).

    n_perm > 0 adds the permutation scheme of the code (ArrayPermuter): after voxel selection the rows of the pattern matrix are
    shuffled, anew in every iteration, for training and for test trials. All permutations share an iteration's split and selection,
    which saves computation and leaves each permutation's shuffles independent of the others'.
    perm_whole: the labels given are shuffled once before the pipeline (variant V3).
    snapshots: numbers of iterations after which the running averages of the weights are kept too.
    full_train: fit on all trials (variant of the other-to-self claims; no within-task test).
    Returns a dict of raw confusion matrices (thresholds x 3 x 3; permutations x 3 x 3) and the mean number of voxels."""
    if perm_whole:
        ys, yo = rng.permutation(ys), rng.permutation(yo)
    S = Selector(Xs, ys)
    Vo = np.ascontiguousarray(Xo.T, dtype="f4")
    nt = len(thresholds)
    Ps, Po = np.zeros((nt, len(ys), 3)), np.zeros((nt, len(yo), 3))
    Qs, Qo = np.zeros((n_perm, len(ys), 3)), np.zeros((n_perm, len(yo), 3))
    nv = np.zeros(nt)
    W, Wa, Wn = (np.zeros((3, Xs.shape[1]), "f4") for _ in range(3)) if weights else (None,) * 3
    U = np.zeros((perm_weights, 2, 3, Xs.shape[1]), "f4")
    half, kept = None, {}
    for it in range(iterations):
        ts, to = draw(ys, n_test, rng), draw(yo, n_test, rng)
        tr = np.arange(len(ys)) if full_train else np.setdiff1d(np.arange(len(ys)), ts)
        sc = S.scores(ts[:0] if full_train else ts, order)
        cand = np.nonzero(sc > thresholds[0])[0]
        shell = np.searchsorted(thresholds, sc[cand]) - 1     # the highest threshold each voxel passes (thresholds ascend)
        G, GO = np.zeros((len(ys), len(ys)), "f4"), np.zeros((len(to), len(ys)), "f4")
        for j in range(nt)[::-1]:                           # from the highest threshold down, so that each voxel enters the kernel once
            sel = cand[shell == j]
            nv[:j + 1] += len(sel)
            if len(sel):
                Z = S.scaled(sel)
                G += Z.T @ Z
                GO += ((Vo[np.ix_(sel, to)] - S.mean[sel, None]) / S.sd[sel, None]).T @ Z
            if not (shell >= j).any():                      # no voxel passes: the test trials get no prediction
                continue
            K = G[np.ix_(tr, tr)].astype(float)
            Ks, Ko = G[np.ix_(ts, tr)].astype(float), GO[:, tr].astype(float)
            if classify:
                m = svc(K, ys[tr], int(rng.integers(2 ** 31 - 1)))
                Ps[j, ts] += m.predict_proba(Ks)
                Po[j, to] += m.predict_proba(Ko)
            else:                                           # weights alone: the same machines without the sigmoid
                m = SVC(kernel="precomputed", C=1.0).fit(K, ys[tr])
            if weights:
                w = ovo_weights(m, Z[:, tr])
                W[:, sel] += w
                Wa[:, sel] += np.abs(w)
                Wn[:, sel] += 1
        for p in range(n_perm if len(sel) else 0):
            m = svc(K, ys[tr][rng.permutation(len(tr))], int(rng.integers(2 ** 31 - 1)), PERM_TOL)
            Q = m.predict_proba(np.vstack([Ks, Ko]))
            Qs[p, rng.permutation(ts)] += Q[:len(ts)]
            Qo[p, rng.permutation(to)] += Q[len(ts):]
        for p in range(perm_weights if len(sel) else 0):                       # weights of models with shuffled rows (Spatial representation)
            a = rng.permutation(len(tr))
            w = ovo_weights(SVC(kernel="precomputed", C=1.0).fit(K[np.ix_(a, a)], ys[tr]), Z[:, tr[a]])
            U[p, 0][:, sel] += w
            U[p, 1][:, sel] += np.abs(w)
        if it + 1 in snapshots:
            kept[it + 1] = weight_averages(W, Wa, Wn, U)
        if halves and it == iterations // 2 - 1:
            half = np.stack([confusion(Ps[0], ys), confusion(Po[0], yo)])
    r = dict(self=np.stack([confusion(P, ys) for P in Ps]), cross=np.stack([confusion(P, yo) for P in Po]), voxels=nv / iterations,
             votes=(Ps[0], Po[0]), labels=(ys, yo))          # votes: class probabilities summed over iterations, first threshold
    if n_perm:
        r["perm_self"] = np.stack([confusion(P, ys) for P in Qs])
        r["perm_cross"] = np.stack([confusion(P, yo) for P in Qo])
    if halves:
        r["half"] = half
    if weights:
        r["chosen"] = Wn[0] / iterations            # fraction of iterations that selected each voxel
        r["weights"] = {**kept, iterations: weight_averages(W, Wa, Wn, U)}
    return r


def weight_averages(W, Wa, Wn, U):
    """Averages over the iterations that selected a voxel (mvp_results.py): of the signed weights, of their absolute values (second
    reading), and of the same from the permuted runs, each pairs x voxels."""
    with np.errstate(invalid="ignore", divide="ignore"):
        d = dict(signed=W / Wn, absolute=Wa / Wn)
        for p in range(len(U)):
            d[f"perm{p + 1}_signed"], d[f"perm{p + 1}_absolute"] = U[p, 0] / Wn, U[p, 1] / Wn
    return {k: np.nan_to_num(v) for k, v in d.items()}


def weight_sizes(weights):
    """How the size of the averaged weights changes with the iterations, before any interpolation. weights: iterations -> weight_averages.
    Per length: the share of voxels selected at least once, the mean size of the permuted and of the true signed average in the voxels
    already selected at the shortest length, and of the permuted one in the voxels first selected since the length before."""
    r, first, before = {}, None, None
    for m in sorted(weights):
        size = {q: np.abs(weights[m][q]).mean(0) for q in ("signed", "perm1_signed")}
        v = weights[m]["absolute"].any(0)
        first, before = (v, np.zeros_like(v)) if first is None else (first, before)
        new = v & ~before
        r[m] = dict(share=v.mean(), permuted=size["perm1_signed"][first].mean(), true=size["signed"][first].mean(),
                    new=size["perm1_signed"][new].mean() if new.any() else np.nan)
        before = v
    return r


def ovo_weights(m, Z):
    """Primal weights (3 pairs x voxels) of a fitted one-vs-one SVC with a precomputed linear kernel. Z: voxels x train trials."""
    A = np.zeros((3, Z.shape[1]), "f4")
    d, sv = m.dual_coef_, m.support_
    st = np.r_[0, np.cumsum(m.n_support_)]
    for k, (i, j) in enumerate([(0, 1), (0, 2), (1, 2)]):
        a, b = slice(st[i], st[i + 1]), slice(st[j], st[j + 1])
        A[k, sv[a]] = d[j - 1, a]
        A[k, sv[b]] = d[i, b]
    return A @ Z.T


# ---------------------------------------------------------------- maps in standard space
def to_mni(values, vox, affine, pts, order=1):
    """Maps (n x voxels of the mask vox) sampled at T1w-space points pts, by trilinear interpolation. Returns n x points."""
    out = np.empty((len(values), len(pts)), "f4")
    V = np.zeros(vox.shape, "f4")
    c = nib.affines.apply_affine(np.linalg.inv(affine), pts).T
    for i, v in enumerate(values):
        V[vox] = v
        out[i] = ndimage.map_coordinates(V, c, order=order, mode="constant")
    return out


def atlas(brain_shape=MNI_SHAPE):
    """The Harvard-Oxford masks of the authors' package (skbold, unilateral, MNI152 2 mm), thresholded at 20 (percent)."""
    # One archive of the pinned commit: listing the folder through GitHub's API fails when its hourly limit for anonymous calls is used up.
    commit = SKBOLD.split("/")[5]
    with tarfile.open(fileobj=io.BytesIO(get(f"https://codeload.github.com/lukassnoek/skbold/tar.gz/{commit}")), mode="r:gz") as tar:
        return {m.name.split("/")[-1][:-7]: nifti(tar.extractfile(m).read())[0] > 20 for m in tar
                if "/harvard_oxford/unilateral/" in m.name and m.name.endswith(".nii.gz")}


# ---------------------------------------------------------------- group level
def flame1(y, v):
    """FLAME stage 1 for a one-sample mean: y, v subjects x voxels (copes, varcopes). The between-subject variance maximizes the
    restricted likelihood; returns z (from t with n - 1 df), and standardized residuals for the smoothness."""
    n = len(y)

    def g(t):
        w = 1 / (v + t)
        W = w.sum(0)
        m = (w * y).sum(0) / W
        return -W + (w * w).sum(0) / W + (w * w * (y - m) ** 2).sum(0)
    lo, hi = np.zeros(y.shape[1]), y.var(0) * 20 + 1e-12
    pos = g(lo) > 0
    for _ in range(45):
        mid = (lo + hi) / 2
        up = g(mid) > 0
        lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
    t2 = np.where(pos, (lo + hi) / 2, 0)
    w = 1 / (v + t2)
    m = (w * y).sum(0) / w.sum(0)
    t = m * np.sqrt(w.sum(0))
    z = np.where(t > 0, -stats.norm.ppf(np.maximum(stats.t.sf(t, n - 1), 1e-300)), stats.norm.ppf(np.maximum(stats.t.cdf(t, n - 1), 1e-300)))
    return z, (y - m) * np.sqrt(w)


# smoothest.cc's table of the correction for degrees of freedom, from 15 to 20
DOF_TABLE = {15: 1.0913060, 16: 1.0839261, 17: 1.0776276, 18: 1.0721920, 19: 1.0674553, 20: 1.0632924}


def dof_factor(v):
    """The factor smoothest puts on |Lambda|^(1/2): the square root of an interpolation in its table, as its code computes it (at a
    tabulated v that is the table's value plus its last step)."""
    a, b = DOF_TABLE[v - 1], DOF_TABLE[v]
    return ((b - a) + b) ** .5


def smoothness(res, mask):
    """FSL smoothest: |Lambda|^(1/2) (dlh) and FWHM in voxels from the correlation of neighbouring standardized residuals, over the
    voxels whose lower neighbours on all three axes are in the mask, with the correction for n - 1 degrees of freedom."""
    r = res - res.mean(0)
    r = r / r.std(0)
    V = np.zeros((len(r), *mask.shape), "f4")
    V[:, mask] = r
    c = (slice(1, None),) * 3
    near = [tuple(slice(0, -1) if k == ax else slice(1, None) for k in range(3)) for ax in range(3)]
    use = mask[c] & np.all([mask[n] for n in near], 0)
    a = V[(slice(None), *c)][:, use].astype(float)
    s = []
    for n in near:
        b = V[(slice(None), *n)][:, use]
        s.append(np.sqrt(-1 / (4 * np.log((a * b).sum() / (.5 * (a * a + b * b)).sum()))))
    return 8 ** -.5 / np.prod(s) * dof_factor(len(res) - 1), np.array(s) * 2.3548


def cluster_p(V, thr, dlh):
    """FSL's infer.cc: the p of a cluster of k voxels above thr in a search volume of V voxels."""
    Em = V * dlh * (2 * np.pi) ** -2 * (thr ** 2 - 1) * np.exp(-thr ** 2 / 2)
    beta = (special.gamma(2.5) * Em / (V * stats.norm.sf(thr))) ** (2 / 3)
    return lambda k: 1 - np.exp(-Em * np.exp(-beta * k ** (2 / 3)))


def label_clusters(z, mask, thr):
    """26-connected clusters of voxels above thr: the labels and the sizes (label 0 is the background)."""
    Z = np.zeros(mask.shape)
    Z[mask] = z
    lab, n = ndimage.label(Z > thr, np.ones((3, 3, 3)))
    return lab, np.bincount(lab.ravel())


def clusters(z, mask, thr, dlh, alpha=.05):
    """FSL cluster: clusters above thr with a Gaussian random field p below alpha. Returns the map of significant voxels and the
    smallest significant size."""
    p = cluster_p(mask.sum(), thr, dlh)
    lab, size = label_clusters(z, mask, thr)
    ok = p(size) < alpha
    ok[0] = False
    k = np.arange(1, 5000)
    return ok[lab], int(k[p(k) < alpha][0])


# ---------------------------------------------------------------- condition-average decoding (Supplementary Figure 8)
def condition_decoding(Xs, ys, Xo, yo, folds, rng=None):
    """Fold confusion matrices (folds x 3 x 3) of the self- and the cross-analysis. folds: a fold number for each SF sample. With rng, train
    rows are shuffled after voxel selection and test rows are shuffled too (conditionwise_mvpa_perm.py)."""
    S = Xs if isinstance(Xs, Selector) else Selector(Xs, ys)
    A, B = [], []
    for f in np.unique(folds):
        te, tr = np.nonzero(folds == f)[0], np.nonzero(folds != f)[0]
        sel = np.nonzero(S.scores(te) > 2.3)[0]
        Z, ZO = S.scaled(sel), S.scaled(sel, Xo)
        y = ys[tr] if rng is None else ys[tr][rng.permutation(len(tr))]
        m = SVC(kernel="precomputed", C=1.0).fit((Z[:, tr].T @ Z[:, tr]).astype(float), y)
        ps, po = m.predict((Z[:, te].T @ Z[:, tr]).astype(float)), m.predict((ZO.T @ Z[:, tr]).astype(float))
        if rng is not None:
            ps, po = rng.permutation(ps), rng.permutation(po)
        A.append([[np.sum((ys[te] == a) & (ps == b)) for b in range(3)] for a in range(3)])
        B.append([[np.sum((yo == a) & (po == b)) for b in range(3)] for a in range(3)])
    return np.array(A), np.array(B)


# ---------------------------------------------------------------- the entry's jobs, one subject each, run in parallel by the notebooks
OFFSETS = (0, 1000, 2000, 3000, 4000)       # the protocol's five seeds
READINGS = {"a: 100 s, no confounds": dict(hp=100, confound="none"), "O1 b: no high-pass": dict(hp=None, confound="none"),
            "O2 b: motion": dict(hp=100, confound="motion"), "O2 c: derivatives": dict(hp=100, confound="derivative")}
MAIN = "a: 100 s, no confounds"


def rng_for(claim, subject, offset=0, stream=0):
    """A generator for one subject of a claim: the claim's seed plus the offset, spawned by subject number (and by stream when a claim
    needs a second generator, whose seed is the claim's plus 1, and so on)."""
    return np.random.default_rng([seed(claim, offset + stream), int(subject[-2:])])


def sessions(files):
    """participants.tsv, and the validation and optimization sessions: the validation session is given by the column
    validation_session; the optimization session is the other one of a subject with two. sub-21 has no validation session and its session 1
    lacks a run, so its session 2 is taken as the optimization session (the Methods count 13)."""
    P = read_tsv(files, "participants.tsv")
    have = {}
    for n in files:
        m = re.match(r"(sub-\d+)/(ses-\d)/func/.*_bold\.nii\.gz$", n)
        if m:
            have.setdefault(m[1], {}).setdefault(m[2], []).append(n.split("task-")[1].replace("_bold.nii.gz", ""))
    val = {r.participant_id: f"ses-{int(r.validation_session)}" for r in P.itertuples() if r.validation_session == r.validation_session}
    opt = {s: next(x for x in v if x != val.get(s, "ses-1")) for s, v in sorted(have.items()) if len(v) == 2}
    return P, have, val, opt


def subject_space(files, sub, ses, pts):
    w = warp_file(files, sub)
    m, _, a = nifti(read_bytes(files, BASE.format(sub=sub, ses=ses, run="other") + "space-T1w_desc-brain_mask.nii.gz"))
    return w, gm_in_t1w(w, pts["gm8"], dict(shape=m.shape, affine=a))


def job_validation(files, sub, ses, pts, n):
    """Every within-subject analysis of the validation set for one subject. pts: standard_points. n: numbers of iterations and permutations."""
    w, gm = subject_space(files, sub, ses, pts)
    o, infos, grid = session(files, sub, ses, [dict(name=k, kind="trial", **v) for k, v in READINGS.items()], gm)
    D = {k: merge(v) for k, v in o.items()}
    del o
    Xs, ys, Xo, yo = D[MAIN]
    a, b = "fig3-self-above-chance", "figs7-other-to-self-precision"
    R = dict(sub=sub, ses=ses, infos=infos, voxels=int(grid["vox"].sum()))
    R["main"] = [mvpa(Xs, ys, Xo, yo, n["main"] if k == 0 else n["main_seed"], rng_for(a, sub, k)) for k in OFFSETS]
    R["readings"] = {k: R["main"][0] if k == MAIN else mvpa(*D[k], n["reading"], rng_for(a, sub)) for k in D}
    R["V1"] = mvpa(Xs, ys, Xo, yo, n["V1"], rng_for(a, sub), order="code")
    R["perm"] = {k: mvpa(*D[k], n["perm_iter"], rng_for(a, sub, stream=1), n_perm=n["perm"] if k == MAIN else n["perm_reading"]) for k in D}
    R["perm_V1"] = mvpa(Xs, ys, Xo, yo, n["perm_iter"], rng_for(a, sub, stream=1), order="code", n_perm=n["perm_reading"])
    g = rng_for(a, sub, stream=2)
    R["V3"] = [mvpa(Xs, ys, Xo, yo, n["perm_iter"], g, perm_whole=True) for _ in range(n["perm_whole"])]
    R["long"] = mvpa(Xs, ys, Xo, yo, 4 * n["perm_iter"], g, n_perm=60) if int(sub[-2:]) <= 4 else None
    back = lambda d: (d[2], d[3], d[0], d[1])           # the roles of the tasks exchanged
    R["o2s"] = [mvpa(Xo, yo, Xs, ys, n["o2s"], rng_for(b, sub, k)) for k in OFFSETS]
    R["o2s_readings"] = {k: R["o2s"][0] if k == MAIN else mvpa(*back(D[k]), n["o2s"], rng_for(b, sub)) for k in D}
    R["o2s_full"] = mvpa(Xo, yo, Xs, ys, n["o2s"], rng_for(b, sub), full_train=True)
    R["o2s_perm"] = {k: mvpa(*back(D[k]), n["perm_iter"], rng_for(b, sub, stream=1), n_perm=n["o2s_perm"] if k == MAIN else n["perm_reading"]) for k in D}
    if sub == "sub-02":                 # checks of the running totals and of the solver tolerance used in permuted fits
        S, te = Selector(Xs, ys), draw(ys, 4, g)
        tr = np.setdiff1d(np.arange(len(ys)), te)
        Z = StandardScaler().fit_transform(Xs[tr].astype("f8"))
        m = np.stack([Z[ys[tr] == c].mean(0) for c in range(3)])
        d = np.stack([m[0] - m[1], m[0] - m[2], m[1] - m[2]])
        d = np.abs(stats.zscore(d, axis=1)).mean(0)
        sel = d > 2.3
        K, Kt = Z[:, sel] @ Z[:, sel].T, StandardScaler().fit(Xs[tr].astype("f8")).transform(Xs[te].astype("f8"))[:, sel] @ Z[:, sel].T
        lab = [g.permutation(ys[tr]) for _ in range(40)]
        q = [np.array([svc(K, l, r + s, t).predict_proba(Kt) for r, l in enumerate(lab)]) for s, t in ((0, 1e-3), (0, PERM_TOL), (500, 1e-3))]
        R["check"] = dict(score=float(np.abs(d - S.scores(te)).max()), tol=float(np.abs(q[1] - q[0]).mean()), folds=float(np.abs(q[2] - q[0]).mean()))
    return R


KERNELS = (0, 2, 5, 10)
THRESHOLDS = (1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0)


def job_optimization(files, sub, ses, pts, n, keys):
    """Every analysis of the optimization set for one subject: patterns in standard space (MNI, 2 mm) and, as a variant, in T1w space.
    The parameter search of Supplementary Table 2 is run under every reading. keys: the readings this job does."""
    w, gm = subject_space(files, sub, ses, pts)
    a, b = "figs3-optimization-self", "figs2-optimal-parameters"
    specs = [dict(name=(k, f"{f} mm"), kind="trial", fwhm=f, **v) for k, v in READINGS.items() if k in keys for f in KERNELS]
    specs += [dict(name=(k, "low-pass"), kind="trial", lp=2, **v) for k, v in READINGS.items() if k in keys]
    specs = sorted(specs, key=lambda s: s.get("fwhm", 5))           # equal kernels together, so that each smoothing is done once
    o, infos, grid = session(files, sub, ses, specs, gm)
    p = w(pts["gm"])
    R = dict(sub=sub, ses=ses, infos=infos, voxels=int(grid["vox"].sum()), readings={})
    if MAIN in keys:
        R["native"] = mvpa(*merge(o[MAIN, "5 mm"]), n["main_seed"], rng_for(a, sub))
    S2 = R["search"] = {(k, j): dict(grid={}, tests={}) for k in keys for j in range(5 if k == MAIN else 1)}
    for k, s in list(o):
        Xs, ys, Xo, yo = merge(o.pop((k, s)))
        D = to_mni(Xs, grid["vox"], grid["affine"], p), ys, to_mni(Xo, grid["vox"], grid["affine"], p), yo
        its = [n["grid"]] + [n["grid_seed"]] * 4 if k == MAIN else [n["grid_reading"]]
        if s == "5 mm":
            if k == MAIN:
                R["main"] = [mvpa(*D, n["main"] if j == 0 else n["main_seed"], rng_for(a, sub, j)) for j in OFFSETS]
            R["readings"][k] = R["main"][0] if k == MAIN else mvpa(*D, n["main"], rng_for(a, sub))
        for j, i in enumerate(its):
            g = lambda: rng_for(b, sub, OFFSETS[j])
            if s == "5 mm":
                S2[k, j]["tests"] = {t: mvpa(*D, i, g(), n_test=t) for t in (1, 2, 3, 4, 5)}
            if s == "low-pass":
                S2[k, j]["lowpass"] = mvpa(*D, i, g())
            else:
                S2[k, j]["grid"][s] = mvpa(*D, i, g(), thresholds=THRESHOLDS)
        del D, Xs, Xo
    return R


def job_group(files, sub, ses, pts, n):
    """Condition contrasts in standard space under every reading, condition t-values for Supplementary Figure 8, and SVM weights."""
    w, gm = subject_space(files, sub, ses, pts)
    specs = [dict(name=("trial", k), kind="trial", **v) for k, v in READINGS.items()] + [dict(name=k, kind="condition", **v) for k, v in READINGS.items()]
    o, infos, grid = session(files, sub, ses, specs, gm)
    A = grid["affine"]
    P = {"nonlinear": w(pts["brain"]), "linear": w(pts["brain_linear"], True), "direct": w(pts["brain_direct"])}
    R = dict(sub=sub, maps={}, cond={}, registration_r=min(i["registration_r"] for i in infos))
    t1, _, ta = nifti(read_bytes(files, f"derivatives/fmriprep/{sub}/anat/{sub}_desc-preproc_T1w.nii.gz"))
    R["t1_r"] = {k: float(np.corrcoef(sample(t1, ta, p), pts["template"])[0, 1]) for k, p in P.items()}      # the subject's T1w against FSL's MNI152 brain
    del t1
    for k, warp in [(k, "nonlinear") for k in READINGS] + [(MAIN, "linear"), (MAIN, "direct")]:
        for task, runs in (("self", RUNS[:2]), ("other", RUNS[2:])):
            c = [to_mni(o[k][r][0][3:], o[k][r][2], A, P[warp]) for r in runs]
            v = [to_mni(o[k][r][1][3:], o[k][r][2], A, P[warp]) for r in runs]
            m = [to_mni(np.ones((1, o[k][r][2].sum())), o[k][r][2], A, P[warp])[0] > .95 for r in runs]
            # O5: fixed-effects average over the two SF runs
            R["maps"][k, warp, task] = (np.mean(c, 0), np.sum(v, 0) / len(runs) ** 2, np.all(m, 0))
    g = w(pts["gm"])
    for k in READINGS:
        R["cond"][k] = [to_mni(np.nan_to_num(o[k][r][0][:3] / np.sqrt(o[k][r][1][:3])), o[k][r][2], A, g) for r in RUNS]
    R["w"] = {}
    for k in READINGS:
        D = merge(o["trial", k])
        for off in OFFSETS if k == MAIN else OFFSETS[:1]:
            i = n["weights"][-1] if (k, off) == (MAIN, 0) else n["weights_short"]
            r = mvpa(*D, i, rng_for("fig4-weight-regions", sub, off), weights=True, perm_weights=2, classify=False, snapshots=n["weights"])
            if (k, off) == (MAIN, 0):
                R["sizes"] = weight_sizes(r["weights"])
            R["w"][k, off] = {m: {q: np.abs(to_mni(x, grid["vox"], A, P["nonlinear"])).mean(0) for q, x in W.items()} for m, W in r["weights"].items()}
    return R


def job_events(files, name, designs):
    """How well one run's data fit every session's event file of the same task: variance explained by a regressor for all trials, averaged
    over the best 1% of brain voxels (every second sagittal plane)."""
    sub, ses, run = re.match(r"(sub-\d+)_(ses-\d)_task-(.+)", name).groups()
    b = BASE.format(sub=sub, ses=ses, run=run)
    D, _, _ = nifti(read_bytes(files, b + "space-T1w_desc-preproc_bold.nii.gz"))
    m = nifti(read_bytes(files, b + "space-T1w_desc-brain_mask.nii.gz"))[0] > 0
    m[::2] = False
    n = D.shape[3]
    H = highpass(n, 100)
    Y = np.asarray(D[m], "f4") @ H.T.astype("f4")
    Y /= np.linalg.norm(Y, axis=1, keepdims=True) + 1e-9
    r = {}
    for k, e in designs.items():
        e = e[e.trial_type != "cue"]
        q = H @ regressors([(e.onset.values, e.duration.values)], n)[:, 0]
        v = (Y @ (q / np.linalg.norm(q)).astype("f4")) ** 2
        r[k] = float(np.sort(v)[-len(v) // 100:].mean())
    return name, r


def condition_permutations(Xs, ys, Xo, yo, claim, offset, chunk, n):
    """n permutations of the condition-average analysis: shuffled stratified folds and shuffled rows (conditionwise_mvpa_perm.py). chunk numbers the
    pieces run in parallel. Returns fold confusion matrices, n x folds x 3 x 3, for the self- and the cross-analysis."""
    g = np.random.default_rng([seed(claim, offset), chunk])
    S = Selector(Xs, ys)
    A = [condition_decoding(S, ys, Xo, yo, shuffled_folds(ys, g), g) for _ in range(n)]
    return np.array([a for a, _ in A]), np.array([b for _, b in A])


def shuffled_folds(y, g, k=10):
    f = np.empty(len(y), int)
    for c in np.unique(y):
        i = g.permutation(np.nonzero(y == c)[0])
        f[i] = np.arange(len(i)) % k
    return f
