"""Loading and measures for OpenNeuro ds002543 (snapshot 1.0.1), used to test Jahfari et al. 2019.

Everything is read over HTTP into memory. Where a parameter comes from is said at each function:
"M1".."M10" and "O1".."O7" are the lettered methods and open readings at the top of
claims/jahfari-2019.yaml, which cite the paper and its two code repositories. "Assumption" marks a
choice neither fixes, and "standard choice" one that is not expected to change a result.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")          # one linear-algebra thread per process; four processes run
import bz2
import gzip
import hashlib
import io
import tarfile
import time

import nibabel as nib
import numpy as np
import pandas as pd
import requests
import SimpleITK as sitk
from scipy import ndimage, signal, stats

sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)

DATASET, TAG = "ds002543", "1.0.1"
# ProcesslogfilesLearn_Pearl3T_N43.R names the six participants left out (claims file, opening comment).
EXCLUDED = ["sub-004", "sub-012", "sub-017", "sub-018", "sub-033", "sub-046"]
SUBJECTS = [f"sub-{i:03d}" for i in range(1, 50) if f"sub-{i:03d}" not in EXCLUDED]
PAIRS = ["AB", "CD", "EF"]
RUNS = {"learn": ["RLlearningphase_run-01", "RLlearningphase_run-02"],
        "test": ["RLtestphase_run-01", "RLtestphase_run-02", "RLtestphase_run-03"]}

PEARL = "https://raw.githubusercontent.com/tknapen/pearl_3T/1bf97ee3814d7e78316bffeba59f0c512b948128/"
PEARL3T = "https://raw.githubusercontent.com/sarajahfari/Pearl3T/b9570f97d2d2859ecf852ff8813e1f657045e802/"
FSL_ATLASES = ("https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/"
               "fsl-data_atlases-2103.0-0.tar.bz2")
FSL_SHA = "3ac89f5f67de84054e1e576c9ad5f7ef6f562cef7b2504a3fa992c079cf72f8c"
TFLOW = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-"
ROIS = ["Caudate", "Putamen", "Accumbens", "FFA", "OC", "vmPFC", "M1", "DLPFC", "preSMA"]


def fetch(url, tries=6):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=180)
            if r.status_code == 200:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(2 * k + 1)
    raise IOError("could not read " + url)


def list_files():
    """The snapshot's files: {path: {size, id, url}}. urls[0] is pinned to the snapshot."""
    q = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed directory id urls}}}'
         % (DATASET, TAG))
    for k in range(6):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=180)
        if r.ok and r.json().get("data"):
            break
        time.sleep(3 * k + 1)
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
            for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def nifti(content):
    return nib.Nifti1Image.from_bytes(gzip.decompress(content) if content[:2] == b"\x1f\x8b" else content)


def bold_name(sub, run):
    return f"{sub}/func/{sub}_task-{run}_bold.nii.gz"


def events_name(sub, run):
    return f"{sub}/func/{sub}_task-{run}_events.tsv"


def read_events(files, sub, runs):
    out = []
    for i, r in enumerate(runs):
        d = pd.read_csv(io.BytesIO(fetch(files[events_name(sub, r)]["url"])), sep="\t")
        out.append(d.assign(run=i))
    return pd.concat(out, ignore_index=True)


# ---------------------------------------------------------------- templates

def templates():
    """MNI templates of the nine ROIs, on the 2 mm grid (M3), as {name: (binary, weight)}.

    Caudate, putamen, FFA, OC (file V1), DLPFC and preSMA: the authors' own files (pearl_3T,
    pearl/mni_masks). Accumbens, vmPFC and M1 are not in it. They are rebuilt from the FSL atlases the
    Methods name (Methods, fMRI Analysis Learning Phase; ROI Selection and RF Procedure), following the
    file names in the authors' code. Assumption: "Accumbens" is the Harvard-Oxford accumbens where it is
    the most probable structure, at 40% or more like the authors' caudate and putamen ("40exc");
    "VMPFC31thr" is the Harvard-Oxford frontal medial cortex at 31% or more; "MotorBA4" is the Juelich
    BA4a and BA4p at 25% or more (FSL's own lower threshold).
    The weight is the atlas probability where there is one (O3 b); elsewhere it is the binary mask.
    """
    b = fetch(FSL_ATLASES)
    assert hashlib.sha256(b).hexdigest() == FSL_SHA
    want = {"sub": "HarvardOxford-sub-prob-2mm.nii.gz", "cort": "HarvardOxford-cort-prob-2mm.nii.gz",
            "jue": "Juelich-prob-2mm.nii.gz", "juexml": "atlases/Juelich.xml",
            "subxml": "HarvardOxford-Subcortical.xml", "cortxml": "HarvardOxford-Cortical.xml"}
    got = {}
    with tarfile.open(fileobj=io.BytesIO(bz2.decompress(b))) as t:
        for m in t:
            for k, w in want.items():
                if m.name.endswith(w):
                    got[k] = t.extractfile(m).read()
    import re
    lab = {k: {name: int(i) for i, name in re.findall(r'<label index="(\d+)"[^>]*>([^<]+)</label>',
                                                       got[k + "xml"].decode("latin1"))}
           for k in ("sub", "cort", "jue")}
    vol = {k: nifti(got[k]) for k in ("sub", "cort", "jue")}
    dat = {k: np.asarray(v.dataobj, dtype=np.float32) for k, v in vol.items()}
    aff = vol["sub"].affine

    def pick(k, words):
        idx = [i for n, i in lab[k].items() if all(w.lower() in n.lower() for w in words)]
        assert idx, words
        return dat[k][..., idx].sum(-1), idx

    def winner(name):
        gm = [i for n, i in lab["sub"].items() if not any(
            w in n for w in ("White Matter", "Cerebral Cortex", "Ventri"))]
        idx = [i for n, i in lab["sub"].items() if name in n]
        best = np.array(gm)[dat["sub"][..., gm].argmax(-1)]
        return np.isin(best, idx)

    P = {"Caudate": pick("sub", ["Caudate"])[0], "Putamen": pick("sub", ["Putamen"])[0],
         "Accumbens": pick("sub", ["Accumbens"])[0], "vmPFC": pick("cort", ["Frontal Medial"])[0],
         "M1": pick("jue", ["Primary motor cortex"])[0]}
    B = {"Accumbens": (P["Accumbens"] >= 40) & winner("Accumbens"), "vmPFC": P["vmPFC"] >= 31,
         "M1": P["M1"] >= 25}
    for roi, f in {"Caudate": "Caudate40exc", "Putamen": "Putamen40exc", "FFA": "FFA23", "OC": "V1",
                   "DLPFC": "DLPFCposterior", "preSMA": "preSMAsmall"}.items():
        im = nifti(fetch(PEARL + f"pearl/mni_masks/{f}.nii.gz"))
        assert np.allclose(im.affine, aff)
        B[roi] = np.asarray(im.dataobj) > 0
    W = {r: np.where(B[r], P[r], 0) if r in P else B[r].astype(np.float32) for r in ROIS}
    head = nifti(fetch(TFLOW + "02_T1w.nii.gz"))
    brain = nifti(fetch(TFLOW + "02_desc-brain_mask.nii.gz"))
    return dict(affine=aff, binary={r: B[r].astype(np.float32) for r in ROIS},
                weight={r: W[r].astype(np.float32) for r in ROIS}, prob=P,
                head=np.asarray(head.dataobj, dtype=np.float32), head_affine=head.affine,
                brain=np.asarray(brain.dataobj, dtype=np.float32))


# ---------------------------------------------------------------- registration

LPS = np.diag([-1.0, -1.0, 1.0, 1.0])


def to_sitk(vol, affine):
    im = sitk.GetImageFromArray(np.ascontiguousarray(vol.T.astype(np.float32)))
    a = LPS @ affine
    sp = np.linalg.norm(a[:3, :3], axis=0)
    # SimpleITK needs orthonormal directions; the affines here are rigid with voxel sizes
    u, _, vt = np.linalg.svd(a[:3, :3] / sp)
    im.SetSpacing(sp.tolist())
    im.SetDirection((u @ vt).ravel().tolist())
    im.SetOrigin(a[:3, 3].tolist())
    return im


def register(fixed, moving, kind, mask=None, init=None, stage="both"):
    """Matrix taking world (RAS, mm) points of `fixed` to `moving`. Mattes mutual information,
    linear only: the authors' settings have do_fnirt = 0 (analysis_settings.json), so MNI
    templates reach native space by an affine. SimpleITK stands in for FLIRT and BBR (a deviation)."""
    n = 6 if kind == "rigid" else 12
    tx = sitk.Euler3DTransform() if n == 6 else sitk.AffineTransform(3)
    size = np.array(fixed.GetSize()) / 2.0
    c = fixed.TransformContinuousIndexToPhysicalPoint(size.tolist())
    tx.SetCenter(c)
    if init is not None:
        a = LPS @ init @ LPS
        if n == 12:
            tx.SetMatrix(a[:3, :3].ravel().tolist())
        else:
            tx.SetMatrix(a[:3, :3].ravel().tolist(), 1e-4)
        c = np.array(c)
        tx.SetTranslation((a[:3, 3] + a[:3, :3] @ c - c).tolist())
    R = sitk.ImageRegistrationMethod()
    R.SetNumberOfThreads(1)
    R.SetMetricAsMattesMutualInformation(40)
    R.SetMetricSamplingStrategy(R.NONE)         # every voxel: ITK's sampling draws random points, seeded by the clock
    # (shrink factor, smoothing in mm) per level
    lev = {"coarse": [(4, 4), (2, 2)], "fine": [(1, 0)], "both": [(4, 4), (2, 1)]}[stage]
    if mask is not None:
        R.SetMetricFixedMask(sitk.Cast(mask > 0.5, sitk.sitkUInt8))
    R.SetInterpolator(sitk.sitkLinear)
    R.SetOptimizerAsRegularStepGradientDescent(0.3 if stage == "fine" else 1.0, 2e-3, 100, 0.6, 1e-6)
    R.SetOptimizerScalesFromPhysicalShift()
    R.SetShrinkFactorsPerLevel([v[0] for v in lev])
    R.SetSmoothingSigmasPerLevel([v[1] for v in lev])
    R.SmoothingSigmasAreSpecifiedInPhysicalUnitsOn()
    R.SetInitialTransform(tx, inPlace=True)
    R.Execute(fixed, moving)
    A = np.eye(4)
    A[:3, :3] = np.array(tx.GetMatrix()).reshape(3, 3)
    c = np.array(tx.GetCenter())
    A[:3, 3] = np.array(tx.GetTranslation()) + c - A[:3, :3] @ c
    return LPS @ A @ LPS, R.GetMetricValue()


def tilted(A, centre, degrees=10.0):
    """A after a turn about the left-right axis through `centre` (mm), as when the head nods between scans."""
    return [A @ shift(centre) @ rigid(np.array([0, 0, 0, np.deg2rad(d), 0, 0])) @ shift(-np.asarray(centre)) for d in (degrees, -degrees)]


def register_multi(fixed, moving, mask, inits, more=(), info=None):
    """Rigid registration from several starts, keeping the best mutual information. The T1 and the
    localizer were recorded after a break (Methods, Image Acquisition), so the headers can be off by
    centimetres. A start of `more` is taken only when its mutual information is better by over 0.01, that is when it
    found another place: starts that end in the same place differ by less. Without these, sub-031 stopped about
    4 mm short of the place that other starts agree on, or did not, depending on the processor. When a start of
    `more` is taken, info receives the mutual information without it and how far apart the two ends are, in mm."""
    best = None
    for A in inits:
        try:
            r = register(fixed, moving, "rigid", mask, A, "coarse")
        except RuntimeError:
            continue
        if best is None or r[1] < best[1]:
            best = r
    plain = best
    for A in more:
        try:
            r = register(fixed, moving, "rigid", mask, A, "coarse")
        except RuntimeError:
            continue
        if r[1] < best[1] - 0.01:
            best = r
    end = register(fixed, moving, "rigid", mask, best[0], "fine")
    if best is not plain and info is not None:
        old = register(fixed, moving, "rigid", mask, plain[0], "fine")
        c = np.r_[np.array(fixed.TransformContinuousIndexToPhysicalPoint((np.array(fixed.GetSize()) / 2.0).tolist())) * [-1, -1, 1], 1]
        info.update(without=old[1], apart=float(np.linalg.norm((end[0] @ c - old[0] @ c)[:3])))
    return end


def shift(d):
    A = np.eye(4)
    A[:3, 3] = d
    return A


def brain_of(vol):
    """Head/brain foreground of an EPI volume: above 25% of its 98th percentile, largest piece,
    holes filled (standard choice, in place of BET)."""
    v = ndimage.gaussian_filter(vol, 1.0)
    m = v > 0.25 * np.percentile(v, 98)
    m = ndimage.binary_opening(m, iterations=1)
    lab, n = ndimage.label(m)
    if n > 1:
        m = lab == (1 + np.argmax(ndimage.sum(m, lab, range(1, n + 1))))
    return ndimage.binary_fill_holes(m)


# ---------------------------------------------------------------- motion correction

def rigid(p):
    cx, cy, cz = np.cos(p[3:]); sx, sy, sz = np.sin(p[3:])
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    T = np.eye(4); T[:3, :3] = Rz @ Ry @ Rx; T[:3, 3] = p[:3]
    return T


class Realign:
    """Rigid realignment of EPI volumes to a reference by Gauss-Newton least squares with a gain term
    (stands in for MCFLIRT, M3). Points are in mm about the centre of the image."""

    def __init__(self, ref, zooms, step=2):
        self.z = np.array(zooms[:3], float)
        self.c = (np.array(ref.shape) - 1) / 2.0
        r = ndimage.gaussian_filter(ref.astype(np.float32), 0.8)
        m = ndimage.binary_erosion(brain_of(ref), iterations=1)
        g = np.zeros_like(m); g[::step, ::step, :] = True
        g[1::step, 1::step, :] = True
        idx = np.argwhere(m & g)
        idx = idx[(idx > 1).all(1) & (idx < np.array(ref.shape) - 2).all(1)]
        gr = [np.gradient(r, axis=a)[tuple(idx.T)] / self.z[a] for a in range(3)]
        self.x = ((idx - self.c) * self.z).T
        X, Y, Z = self.x
        J = np.stack([gr[0], gr[1], gr[2], gr[2] * Y - gr[1] * Z, gr[0] * Z - gr[2] * X,
                      gr[1] * X - gr[0] * Y, r[tuple(idx.T)]], 1)
        self.r = r[tuple(idx.T)]
        self.P = np.linalg.pinv(J.astype(np.float64))

    def fit(self, vol, T):
        v = ndimage.gaussian_filter(vol, 0.8)
        for _ in range(12):
            p = T[:3, :3] @ self.x + T[:3, 3:]
            s = ndimage.map_coordinates(v, p / self.z[:, None] + self.c[:, None], order=1, mode="nearest")
            d = self.P @ (s * (self.r.mean() / s.mean()) - self.r)
            T = T @ np.linalg.inv(rigid(d[:6]))
            if np.abs(d[:3]).max() < 0.003 and np.abs(d[3:6]).max() < 5e-5:
                break
        return T

    def sample(self, vol, T, pts):
        """Cubic-spline values of `vol` at reference points `pts` (3 x n, mm about the centre)."""
        p = (T[:3, :3] @ pts + T[:3, 3:]) / self.z[:, None] + self.c[:, None]
        # only the box around the points is spline-filtered (8 voxels of margin: no effect on the values)
        lo = np.maximum(np.floor(p.min(1)).astype(int) - 8, 0)
        hi = np.minimum(np.ceil(p.max(1)).astype(int) + 9, vol.shape)
        box = vol[lo[0]:hi[0], lo[1]:hi[1], lo[2]:hi[2]]
        return ndimage.map_coordinates(box, p - lo[:, None], order=3, mode="mirror")


def realign_series(rl, data, pts, known=None):
    """Series at pts. known: a list of the matrices of an earlier call on the same data, filled when empty, so that
    a repeat with other points does not fit the motion again."""
    n = data.shape[3]; known = [] if known is None else known
    out = np.empty((n, pts.shape[1]), np.float32)
    par = np.empty((n, 6))
    T = np.eye(4)
    for t in range(n):
        v = np.asarray(data[..., t], np.float32)
        if len(known) <= t:
            known.append(rl.fit(v, T))
        T = known[t]
        out[t] = rl.sample(v, T, pts)
        par[t, :3] = T[:3, 3]
        par[t, 3:] = [np.arctan2(T[2, 1], T[2, 2]), -np.arcsin(T[2, 0]), np.arctan2(T[1, 0], T[0, 0])]
    return out, par


def frame_displacement(par):
    d = np.abs(np.diff(par, axis=0))
    return d[:, :3].sum(1) + 50 * d[:, 3:].sum(1)


# ---------------------------------------------------------------- time series

def sg_window(tr, sec=120.0):
    w = int(sec / tr)
    return w + 1 - (w % 2)


def sg_highpass(x, tr):
    """Third-order Savitzky-Golay filter, 120 s window; the slow part is removed and its mean kept (M3)."""
    low = signal.savgol_filter(x, sg_window(tr), 3, axis=0)
    return x - low + low.mean(0)


def psc(x, tr):
    f = sg_highpass(x.astype(np.float64), tr)
    med = np.median(f, axis=0)
    return 100 * (f / med - 1)


def hrf(dt):
    """Double-gamma response (peak 6 s, undershoot 16 s, ratio 6), a standard choice."""
    t = np.arange(0, 32, dt)
    h = stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6
    return h / h.sum()


def convolved(onsets, durations, n, tr, dt=0.1, shift=0.0):
    """One regressor per event, sampled at volume times (+shift)."""
    m = int(np.ceil(n * tr / dt)) + 400
    h = hrf(dt)
    X = np.zeros((n, len(onsets)))
    at = np.clip(np.round((np.arange(n) * tr + shift) / dt).astype(int), 0, m - 1)
    for i, (o, d) in enumerate(zip(onsets, durations)):
        b = np.zeros(m)
        a = int(round(o / dt)); b[a:a + max(1, int(round(d / dt)))] = 1
        X[:, i] = np.convolve(b, h)[:m][at]
    return X


def localizer_t(Y, ev, tr=1.5):
    """t for faces > (houses and objects) (Methods, fMRI Analysis Learning Phase), with prewhitening by an
    AR(1) model per voxel. The high-pass (cosines to 100 s) is a standard choice."""
    n = len(Y)
    X = np.stack([convolved(ev.onset[ev.Stim == s].values, ev.duration[ev.Stim == s].values, n, tr).sum(1)
                  for s in ("Face", "House", "Object", "Scrambled")], 1)
    k = int(2 * n * tr / 100)
    C = np.cos(np.pi * np.outer(np.arange(n) + 0.5, np.arange(0, k + 1)) / n)
    X = np.c_[X, C]
    c = np.zeros(X.shape[1]); c[:3] = [1, -0.5, -0.5]
    R = Y - X @ np.linalg.lstsq(X, Y, rcond=None)[0]
    rho = (R[1:] * R[:-1]).sum(0) / (R ** 2).sum(0)
    t = np.full(Y.shape[1], np.nan)
    grid = np.round(np.clip(rho, -0.2, 0.9) / 0.02) * 0.02
    for r in np.unique(grid[np.isfinite(grid)]):
        j = grid == r
        Xw = np.r_[X[:1] * np.sqrt(1 - r * r), X[1:] - r * X[:-1]]
        Yw = np.r_[Y[:1, j] * np.sqrt(1 - r * r), Y[1:, j] - r * Y[:-1, j]]
        XX = np.linalg.inv(Xw.T @ Xw)
        b = XX @ (Xw.T @ Yw)
        s2 = ((Yw - Xw @ b) ** 2).sum(0) / (n - X.shape[1])
        t[j] = c @ b / np.sqrt(s2 * (c @ XX @ c))
    return t


def single_trials(Y, onsets, durations, tr=2.0, shift=0.0):
    """Single-trial estimates per voxel (O2). Returns {reading: trials x voxels} for one GLM with a
    regressor per trial (lsa) and one GLM per trial against all others (lss), each as percent signal
    change (Y is in percent) and as a t value. The regressors carry the filter the data had (M3)."""
    n = len(Y)
    X = convolved(onsets, durations, n, tr, shift=shift)
    pk = convolved([0.0], [np.median(durations)], n, tr).max()
    X = X - signal.savgol_filter(X, sg_window(tr), 3, axis=0)
    Y = Y - Y.mean(0)
    one = np.ones((n, 1))
    D = np.c_[X, one]
    XX = np.linalg.pinv(D.T @ D)
    b = XX @ (D.T @ Y)
    s2 = ((Y - D @ b) ** 2).sum(0) / (n - np.linalg.matrix_rank(D))
    k = X.shape[1]
    out = {"lsa_psc": b[:k] * pk, "lsa_t": b[:k] / np.sqrt(np.outer(np.diag(XX)[:k], s2))}
    tot = X.sum(1)
    B, T = np.empty((k, Y.shape[1])), np.empty((k, Y.shape[1]))
    yy = (Y ** 2).sum(0)
    for i in range(k):
        D = np.c_[X[:, i], tot - X[:, i], one[:, 0]]
        A = np.linalg.pinv(D.T @ D); g = D.T @ Y; q = A @ g
        rss = yy - (q * g).sum(0)
        B[i] = q[0] * pk; T[i] = q[0] / np.sqrt(A[0, 0] * rss / (n - 3))
    out["lss_psc"], out["lss_t"] = B, T
    return out


# ---------------------------------------------------------------- one participant

def sample_at(vol, affine, pts_world, order=1):
    p = np.linalg.inv(affine) @ np.vstack([pts_world, np.ones(pts_world.shape[1])])
    return ndimage.map_coordinates(vol, p[:3], order=order, mode="constant", cval=0.0)


def apply(A, p):
    return A[:3, :3] @ p + A[:3, 3:]


def centred_to_world(affine, shape, zooms):
    """Matrix from mm about the image centre (Realign's points) to world mm."""
    S = np.eye(4); S[:3, :3] = np.diag(1 / np.array(zooms[:3], float)); S[:3, 3] = (np.array(shape[:3]) - 1) / 2
    return affine @ S


def roi_mean(Y, w):
    """Weighted mean over the last axis; w is voxels, NaN voxels left out."""
    ok = np.isfinite(Y).all(0) & np.isfinite(w) & (w != 0)
    if ok.sum() < 3:
        return np.full(len(Y), np.nan)
    return Y[:, ok] @ w[ok] / np.abs(w[ok]).sum()


WEIGHTS = ["a", "b", "u"]
READINGS = ["lsa_psc", "lsa_t", "lss_psc", "lss_t"]


def process(sub, files, tpl, events, loc_events, mask_threshold=0.001, keep=(), nudge=0.0, cache=None, phases=("learn", "test")):
    """ROI signals of one participant (M3) and single-trial estimates (O2).

    Voxel weights (O3): "a" is the claims file's reading (a): unweighted for the anatomical templates, the
    localizer t above 2.0 for FFA and OC. "b" is its reading (b): atlas probability, and all localizer
    t-values (the sum is divided by the sum of absolute weights, an assumption, since signed weights can
    cancel). Where a participant's localizer t-values are mostly negative, as they are for faces in OC, "b" turns
    the signal upside down. qc["w_sum"] holds the sum of the weights over the sum of their absolute values, so that
    the notebook can undo the sign. "u" is an unweighted mean of every template, shown for the single trials only.
    A voxel belongs to a template when the interpolated mask is above 0.001 (MNI_mask_threshold in
    analysis_settings.json). keep names images to return on the template's grid, to look at the registration:
    "epi" (the task runs' reference volume), "t1" and "loc" (the localizer's).

    nudge moves the starting point of every registration by that many mm along x. At 1e-9 mm it stands for a rounding
    difference, and shows how far the results depend on one (see repeats). cache holds the images and the motion
    of an earlier call on the same participant. phases limits the runs that are read after the registration.
    """
    t0 = time.time()
    cache = {} if cache is None else cache

    def image(name):
        if name not in cache:
            cache[name] = nifti(fetch(files[name]["url"]))
        return cache[name]

    runs = [(ph, i, r) for ph in ("learn", "test") for i, r in enumerate(RUNS[ph]) if bold_name(sub, r) in files]
    t1 = image(f"{sub}/anat/{sub}_T1w.nii.gz")
    # the T1 is halved to 2 mm for registration (EPI voxels are 3 mm, the template 2 mm)
    half = ndimage.gaussian_filter(np.nan_to_num(np.asarray(t1.dataobj, np.float32)), 0.7)[::2, ::2, ::2]
    T1 = to_sitk(half, t1.affine @ np.diag([2.0, 2.0, 2.0, 1.0]))
    mni = to_sitk(tpl["head"], tpl["head_affine"])
    bm = to_sitk(ndimage.binary_dilation(tpl["brain"] > 0.5, iterations=2).astype(np.float32), tpl["head_affine"])
    c = sitk.CenteredTransformInitializer(mni, T1, sitk.Euler3DTransform(),
                                          sitk.CenteredTransformInitializerFilter.MOMENTS)
    A0 = np.eye(4)
    A0[:3, 3] = np.array(c.GetTranslation()) + [nudge, 0, 0]
    A0 = LPS @ A0 @ LPS
    A1, _ = register(mni, T1, "rigid", bm, A0, "coarse")
    M2T, mi_mni = register(mni, T1, "affine", bm, A1)

    # reference volume: the middle volume of the middle run (which_file_is_EPI_space = "middle")
    im = image(bold_name(sub, runs[len(runs) // 2][2]))
    ref = np.asarray(im.dataobj[..., im.shape[3] // 2], np.float32)
    aff, zo = im.affine, im.header.get_zooms()
    refs = to_sitk(ref, aff)
    fg = brain_of(ref)
    com_e = nib.affines.apply_affine(aff, np.argwhere(fg)).mean(0)
    bT = nib.affines.apply_affine(M2T, nib.affines.apply_affine(tpl["head_affine"], np.argwhere(tpl["brain"] > 0.5)))
    d0 = bT.mean(0) - com_e; tilt = {}
    E2T, mi_t1 = register_multi(refs, T1, to_sitk(fg.astype(np.float32), aff),
                                [shift([nudge, 0, 0]) @ A for A in (np.eye(4), shift(d0), shift(d0 + [0, 0, 10]), shift(d0 - [0, 0, 10]))],
                                [shift([nudge, 0, 0]) @ A for A in tilted(shift(d0), com_e)], tilt)
    C2W = centred_to_world(aff, ref.shape, zo)
    ijk = np.argwhere(np.ones(ref.shape, bool))
    pts = ((ijk - (np.array(ref.shape) - 1) / 2) * np.array(zo[:3])).T
    world = apply(C2W, pts)
    in_mni = apply(np.linalg.inv(M2T), apply(E2T, world))
    bw = {r: sample_at(tpl["binary"][r], tpl["affine"], in_mni) for r in ROIS}
    pw = {r: sample_at(tpl["weight"][r], tpl["affine"], in_mni) for r in ROIS}
    any_ = np.any([bw[r] > mask_threshold for r in ROIS], axis=0)
    n_tpl = {r: int((bw[r] > mask_threshold).sum()) for r in ROIS}
    sel = any_ & fg.ravel()
    pts, world = pts[:, sel], world[:, sel]
    bw = {r: np.where(bw[r][sel] > mask_threshold, bw[r][sel], 0) for r in ROIS}
    pw = {r: np.where(bw[r] > 0, pw[r][sel], 0) for r in ROIS}
    cover = {r: float((bw[r] > 0).sum() / max(1, n_tpl[r])) for r in ROIS}
    qc = dict(mi_mni=mi_mni, mi_t1=mi_t1, tilt=tilt, move_t1=float(np.linalg.norm(apply(E2T, com_e[:, None])[:, 0] - com_e)), scale=float(np.cbrt(np.linalg.det(M2T[:3, :3]))), cover=cover,
              nvox={r: int((bw[r] > 0).sum()) for r in ROIS}, fd={}, nvol={})
    img = {}
    if keep:
        g = np.argwhere(np.ones(tpl["brain"].shape, bool)).T
        w = tpl["head_affine"][:3, :3] @ g + tpl["head_affine"][:3, 3:]
        inT = apply(M2T, w)
        if "t1" in keep:
            img["t1"] = sample_at(np.nan_to_num(np.asarray(t1.dataobj, np.float32)), t1.affine, inT).reshape(tpl["brain"].shape)
        img["epi"] = sample_at(ref, aff, apply(np.linalg.inv(E2T), inT)).reshape(tpl["brain"].shape).astype(np.float32)

    qc["s_reg"] = time.time() - t0
    # localizer t-values at the voxels of the task runs
    tval = np.full(pts.shape[1], np.nan)
    ln = bold_name(sub, "ppaffalomapper")
    if ln in files:
        li = image(ln)
        ld = np.asanyarray(li.dataobj)
        lref = np.asarray(ld[..., li.shape[3] // 2], np.float32)
        lfg = brain_of(lref)
        d1 = com_e - nib.affines.apply_affine(li.affine, np.argwhere(lfg)).mean(0)
        L2E, mi_loc = register_multi(to_sitk(lref, li.affine), refs, to_sitk(lfg.astype(np.float32), li.affine),
                                     [shift([nudge, 0, 0]) @ A for A in (np.eye(4), np.linalg.inv(E2T), shift(d1), shift(d1 + [0, 0, 15]))],
                                     [shift([nudge, 0, 0]) @ A for A in tilted(shift(d1), com_e - d1)])
        qc["mi_loc"] = mi_loc
        if "loc" in keep:
            img["loc"] = sample_at(lref, li.affine, apply(np.linalg.inv(L2E), apply(np.linalg.inv(E2T), inT))).reshape(tpl["brain"].shape)
        lz = li.header.get_zooms()
        lw = apply(np.linalg.inv(L2E), world)
        lp = apply(np.linalg.inv(centred_to_world(li.affine, lref.shape, lz)), lw)
        vis = (bw["FFA"] > 0) | (bw["OC"] > 0)
        Yl, par = realign_series(Realign(lref, lz), ld, lp[:, vis], cache.setdefault("motion " + ln, []))
        qc["fd"]["loc"] = float(frame_displacement(par).mean())
        # slice timing: ascending order; each voxel's series is moved to the start of the volume
        sl = (lp[2, vis] / lz[2] + (lref.shape[2] - 1) / 2).clip(0, lref.shape[2] - 1)
        tt = np.arange(len(Yl)) * 1.5
        for v in range(Yl.shape[1]):
            Yl[:, v] = np.interp(tt, tt + sl[v] / lref.shape[2] * 1.5, Yl[:, v])
        good = Yl.mean(0) > 0.2 * np.percentile(lref, 98)
        tv = np.full(vis.sum(), np.nan)
        tv[good] = localizer_t(100 * Yl[:, good] / Yl[:, good].mean(0), loc_events)
        tval[vis] = tv
        del ld, li, Yl
    W = {"a": {}, "b": {}, "u": {}}
    for r in ROIS:
        b1 = (bw[r] > 0).astype(float)
        W["u"][r] = b1
        if r in ("FFA", "OC"):
            W["a"][r] = np.where((b1 > 0) & (tval > 2.0), tval, 0.0)
            W["b"][r] = np.where(b1 > 0, tval, 0.0)
        else:
            W["a"][r] = b1
            W["b"][r] = pw[r]
    qc["n_t2"] = {r: int((W["a"][r] > 0).sum()) for r in ("FFA", "OC")}
    qc["t_med"] = {r: float(np.nanmedian(tval[bw[r] > 0])) if np.isfinite(tval[bw[r] > 0]).any() else np.nan
                   for r in ("FFA", "OC")}

    qc["w_sum"] = {r: float(np.nansum(W["b"][r]) / max(np.nansum(np.abs(W["b"][r])), 1e-12)) for r in ROIS}
    qc["s_loc"] = time.time() - t0
    rl = Realign(ref, zo)
    learn, test, trials = {}, {}, []
    for ph, i, r in runs:
        if ph not in phases:
            continue
        im = image(bold_name(sub, r)) if ph == "learn" else nifti(fetch(files[bold_name(sub, r)]["url"]))
        Y, par = realign_series(rl, np.asanyarray(im.dataobj), pts, cache.setdefault("motion " + r, []))
        qc["fd"][r] = float(frame_displacement(par).mean()); qc["nvol"][r] = im.shape[3]
        del im
        P = np.full(Y.shape, np.nan)
        ok = np.median(Y, 0) > 0.15 * np.percentile(ref, 98)      # voxels with signal
        P[:, ok] = psc(Y[:, ok], 2.0)
        if ph == "learn":
            learn[i] = {w: np.stack([roi_mean(P, W[w][q]) for q in ROIS], 1) for w in WEIGHTS}
        else:
            test[i] = np.stack([roi_mean(P, W["u"][q]) for q in ROIS], 1)
            e = events[(events.run == i)].reset_index(drop=True)
            est = {}
            S = single_trials(P[:, ok], e.onset.values, e.duration.values)
            for k, v in S.items():
                Z = np.full((len(v), P.shape[1]), np.nan); Z[:, ok] = v
                for w in WEIGHTS:
                    for q in ROIS:
                        est[(k, w, q)] = roi_mean(Z, W[w][q])
            d = pd.DataFrame(est); d["run"] = i; d["trial"] = np.arange(len(d))
            trials.append(d)
    qc["seconds"] = time.time() - t0
    out = dict(sub=sub, learn=learn, test=test, trials=pd.concat(trials, ignore_index=True) if trials else None, qc=qc)
    if keep:
        out["img"] = img
    return out


# ---------------------------------------------------------------- deconvolution (M4, M5)

FIR_NAMES = ["AB.gain", "AB.Qc", "AB.Qu", "CD.gain", "CD.Qc", "CD.Qu", "EF.gain", "EF.Qc", "EF.Qu",
             "fb.gain", "fb.RPE", "fb.uRPE"]


def fir_design(ev, q, n, freq, interval=(-2.0, 16.0), forward=False):
    """Design matrix as FIRDeconvolution builds it (create_design_matrix), with the events and covariates of
    pearl/rl/roi.py, fit_FIR_roi_train. ev has onsets on the concatenated clock; q is Qc, Qu, RPE per trial.

    An event of w samples is spread over w samples and divided by the mean w. The package spreads it towards
    earlier samples (over_durations_dm[d:] += dm[:-d]), so lag l covers onset + l - w + 1 to onset + l. That is
    the main result, since the Methods name the package; forward=True spreads it to later samples, as a
    convolution with the event's duration would (a variant)."""
    k = int(round((interval[1] - interval[0]) * freq))
    size = int(n * freq)
    z = lambda x: (x - x.mean()) / x.std()
    rpe = z(q[:, 2]); u = z(np.abs(rpe))
    blocks = []
    for code in (12, 34, 56):
        m = (ev.npair == code).values
        for cov in (np.ones(m.sum()), q[m, 0], q[m, 1]):
            blocks.append((ev.onset.values[m], ev.duration.values[m], cov))
    fb = ev.Feedback_Onset.values
    for cov in (np.ones(len(fb)), rpe, u):
        blocks.append((fb, np.full(len(fb), 1 / freq), cov))
    X = np.zeros((len(blocks) * k + 1, size))
    for b, (on, du, cov) in enumerate(blocks):
        at = ((on + interval[0]) * freq).astype(int)
        nd = np.round(du * freq).astype(int)
        md = nd.mean()
        for e, w, c in zip(at, nd, cov):
            if e < 0 or e + k > size or not np.isfinite(e):
                continue
            for d in range(max(1, w)):
                r = np.arange(k - d)
                if forward:
                    X[b * k + r, e + r + d] += c / (md if w > 1 else 1.0)
                else:
                    X[b * k + r + d, e + r] += c / (md if w > 1 else 1.0)
    X[-1] = 1
    return X.T


def ridge_cv(X, Y, folds=10, alphas=np.logspace(7, 0, 20)):
    """Ridge with the penalty chosen per signal by contiguous k-fold cross-validated R2, as
    FIRDeconvolution.ridge_regress does through scikit-learn's RidgeCV (penalties 10^7 to 1, no intercept)."""
    n = len(X); edge = np.r_[0, np.cumsum([n // folds + (i < n % folds) for i in range(folds)])]
    G, H = X.T @ X, X.T @ Y
    score = np.zeros((len(alphas), Y.shape[1]))
    for f in range(folds):
        a, b = edge[f], edge[f + 1]
        Xt, Yt = X[a:b], Y[a:b]
        w, V = np.linalg.eigh(G - Xt.T @ Xt)
        VH = V.T @ (H - Xt.T @ Yt); XV = Xt @ V
        ss = ((Yt - Yt.mean(0)) ** 2).sum(0)
        for i, al in enumerate(alphas):
            score[i] += 1 - ((Yt - XV @ (VH / (w + al)[:, None])) ** 2).sum(0) / ss
    best = score.argmax(0)
    w, V = np.linalg.eigh(G)
    VH = V.T @ H
    return np.stack([V @ (VH[:, j] / (w + alphas[best[j]])) for j in range(Y.shape[1])], 1), alphas[best]


def deconvolve(o, ev, q, freq=3, weights=("a", "b"), forward=False):
    """FIR courses of one participant: {weight: covariate x time x ROI}. ev and q cover the runs in o['learn']."""
    runs = sorted(o["learn"])
    n = [len(o["learn"][r]["a"]) for r in runs]
    off = dict(zip(runs, np.r_[0, np.cumsum(n)[:-1]] * 2.0))
    keep = ev.run.isin(runs).values
    e = ev[keep].copy(); s = e.run.map(off).values
    e["onset"] = e.onset + s; e["Feedback_Onset"] = e.Feedback_Onset + s
    N = sum(n) * 2.0
    X = fir_design(e, q[keep], N, freq, forward=forward)
    k = (X.shape[1] - 1) // len(FIR_NAMES)
    S = np.concatenate([np.concatenate([o["learn"][r][w] for r in runs]) for w in weights], 1)
    ok = np.isfinite(S).all(0)
    U = signal.resample(S[:, ok], int(N * freq), axis=0)
    B = np.full((X.shape[1], S.shape[1]), np.nan); al = np.full(S.shape[1], np.nan)
    B[:, ok], al[ok] = ridge_cv(X, U)
    C = B[:-1].reshape(len(FIR_NAMES), k, len(weights), len(ROIS))
    return {w: C[:, :, i] for i, w in enumerate(weights)}, al, fir_times(k)


def _deconvolve_jobs(args):
    o, ev, jobs = args
    return {name: deconvolve(dict(learn=o["repeats"][rep]["learn"]) if rep is not None else o, ev, q, freq, forward=fwd)[:2]
            for name, (q, freq, fwd, rep) in jobs.items()}


def deconvolve_all(P, events, jobs, workers=4):
    """deconvolve for every participant. jobs: per participant {name: (trial values, frequency, forward, number of the
    registration repeat or None)}. Returns per participant {name: (courses, penalties)}."""
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    small = [dict(learn=p["learn"], repeats=p.get("repeats", [])) for p in P]
    with ProcessPoolExecutor(workers, mp_context=get_context("spawn")) as ex:
        return list(ex.map(_deconvolve_jobs, [(o, events[p["sub"]], j) for o, p, j in zip(small, P, jobs)]))


def fir_times(k, package=False):
    """Times of the k samples of a course, in s after the event: 1/freq apart from -2 s, as the design matrix has
    them. FIRDeconvolution labels them np.linspace(-2, 16, k) instead, which runs late by up to one sample
    (package=True, a variant). Onsets are cut down to whole samples, as in the package, so that the true time of a
    sample is earlier than its label by 0 to 1/freq s, whichever labels are used."""
    return np.linspace(-2, 16, k) if package else -2 + 18 * np.arange(k) / k


def course_test(Y, cov=None):
    """Across-subject GLM at each time point (M5). Y is subjects x time; cov None gives the intercept-only
    model (O4 a), else z-scored covariates are added (O4 b). Returns mean, t, p and n of the intercept."""
    Y = Y[np.isfinite(Y).all(1)] if cov is None else Y
    if cov is not None:
        g = np.isfinite(Y).all(1); Y = Y[g]; c = cov[g]
        X = np.c_[np.ones(len(Y)), (c - c.mean(0)) / c.std(0)]
    else:
        X = np.ones((len(Y), 1))
    A = np.linalg.inv(X.T @ X); b = A @ X.T @ Y
    df = len(Y) - X.shape[1]
    se = np.sqrt(((Y - X @ b) ** 2).sum(0) / df * A[0, 0])
    t = b[0] / se
    return b[0], t, 2 * stats.t.sf(np.abs(t), df), len(Y)


def cluster_test(Y, seed, nperm=1000, alpha=0.05):
    """Cluster-based sign-flip permutation test against zero over the whole course (variant of M5; the code calls
    mne's permutation_cluster_1samp_test). Returns [(first index, last index, sign, p)] of the clusters."""
    Y = Y[np.isfinite(Y).all(1)]
    n = len(Y); th = stats.t.ppf(1 - alpha / 2, n - 1)
    rng = np.random.default_rng(seed)
    F = np.r_[np.ones((1, n)), rng.choice([-1.0, 1.0], (nperm, n))]
    m = F @ Y / n
    t = m / np.sqrt(((Y ** 2).sum(0) / n - m ** 2) / (n - 1))

    def clusters(row):
        out = []; a = 0
        lab = np.where(row > th, 1, np.where(row < -th, -1, 0))
        while a < len(row):
            if lab[a] == 0:
                a += 1; continue
            b = a
            while b + 1 < len(row) and lab[b + 1] == lab[a]:
                b += 1
            out.append((a, b, int(lab[a]), abs(row[a:b + 1].sum()))); a = b + 1
        return out
    null = np.array([max([c[3] for c in clusters(r)], default=0) for r in t])
    return [(a, b, s, float((null >= m_ - 1e-9).mean())) for a, b, s, m_ in clusters(t[0])]


def one_participant(args):
    """Worker for the pool: reads the events and processes one participant, then repeats the learning phase with the
    registrations started a hair's breadth away (repeats). Returns the result and the repeats' learning signals."""
    sub, files, tpl, keep, repeats = args
    ev = read_events(files, sub, RUNS["test"]); loc = read_events(files, sub, ["ppaffalomapper"]); cache = {}
    out = process(sub, files, tpl, ev, loc, keep=keep, cache=cache)
    more = [process(sub, files, tpl, ev, loc, nudge=d, cache=cache, phases=("learn",)) for d in repeats]
    out["repeats"] = [dict(learn={i: {"a": v["a"], "b": v["b"]} for i, v in m["learn"].items()}, n_t2=m["qc"]["n_t2"],
                           mi=[m["qc"].get(k) for k in ("mi_mni", "mi_t1", "mi_loc")]) for m in more]
    return out


def process_all(files, tpl, subjects=None, workers=4, keep=None, repeats=()):
    """All participants, four at a time (about 1.8 GB of memory each). keep: {participant: images to return}.

    OpenBLAS picks its code by the processor it finds, and the last digits of its results differ between them. The
    registrations follow a path that amplifies such differences, so that the same code gave region signals up to
    0.04% apart on processors with and without AVX-512. The workers therefore all use the code for Haswell, which any
    x86-64 processor with AVX2 can run. It is set for the workers only, as it takes effect when numpy is loaded (and
    the large matrix products of the deconvolution crash under it on processors with AVX-512)."""
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    subs = subjects or SUBJECTS
    before = os.environ.get("OPENBLAS_CORETYPE"); os.environ["OPENBLAS_CORETYPE"] = "Haswell"
    try:
        with ProcessPoolExecutor(workers, mp_context=get_context("spawn")) as ex:
            return list(ex.map(one_participant, [(s, files, tpl, (keep or {}).get(s, ()), tuple(repeats)) for s in subs]))
    finally:
        if before is None:
            del os.environ["OPENBLAS_CORETYPE"]
        else:
            os.environ["OPENBLAS_CORETYPE"] = before


REF_COL = dict(Caudate="Caudate40exc", Putamen="Putamen40exc", Accumbens="Accumbens", FFA="FFA23", OC="V1",
               vmPFC="VMPFC31thr", M1="MotorBA4", DLPFC="DLPFCposterior", preSMA="preSMAsmall")


def reference_matrix():
    """The authors' published single-trial matrix (Pearl3T, Data/RF_data/forestDat_N43.Rdat), used only as a
    reference. Row names give condition, side, correct or error, and 100 * run + occurrence."""
    import warnings

    import rdata
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        d = rdata.conversion.convert(rdata.parser.parse_data(fetch(PEARL3T + "Data/RF_data/forestDat_N43.Rdat")))
    d = d["forestinall"].copy()
    nm = pd.Series([str(i) for i in d.index]).str.extract(r"-\d+(error)?([A-Za-z]{2})([LR])_(\d+)$")
    up = lambda p: "".join(sorted(p, key=str.islower))        # the better face is the capital letter
    d["Pair"] = [up(p) if c == "L" else up(p)[::-1] for p, c in zip(nm[1], nm[2])]
    d["err"] = nm[0].notna().values
    k = nm[3].astype(int).values
    d["run"], d["k"] = k // 100, k % 100 - 1
    d["subject_id"] = d.subject_id.astype(str)
    return d.rename(columns={v: "ref_" + k for k, v in REF_COL.items()}).reset_index(drop=True)
