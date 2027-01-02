"""fMRI part of the reproduction of Sable-Meyer et al. (2025): from the raw BIDS files of ds006010 to
first-level maps in MNI space.

The dataset holds raw images only. The paper preprocessed them with fMRIPrep 20.0.5 (claims file, M1),
which needs FreeSurfer, FSL, AFNI and about ten hours of computing per participant, and cannot be
installed from PyPI. This module replaces it with a short pipeline that does the same steps in the same
order, and then runs the GLM of the paper (M2). What replaces what:

  slice timing      cubic spline interpolation to the middle of the TR (3dTshift in fMRIPrep)
  head motion       rigid least-squares realignment to the middle volume of the run, then between runs
  EPI to T1         rigid, mutual information, ANTs (bbregister in fMRIPrep)
  T1 to template    N4, affine and SyN, ANTs, to MNI152NLin2009cAsym (the same template, M1)
  resampling        one cubic B-spline interpolation to the 2 mm grid fMRIPrep writes (M1)
  CSF, WM signals   mean over the template's tissue maps, eroded (individual tissue maps in fMRIPrep)
  no distortion correction, as in the paper (M1; Methods, Functional data)

GLM settings are those of M2 (fMRI/01_compute_glm/01_compute_glm.py in the paper's code), and the
participant maps that enter the group test are z maps, as the code computes them
(fMRI/03_bootstrap/03a_bootstrap.py, compute_contrast with its default output) and as the Methods say
("randomly swapping the sign of each participant's statistical map").
"""
import contextlib
import csv
import gzip
import io
import json
import os
import time
import urllib.request

os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")
os.environ.setdefault("ANTS_RANDOM_SEED", "1")

import nibabel as nib
import numba as nb
import numpy as np
from scipy import ndimage
from scipy.interpolate import make_interp_spline
from scipy.stats import norm
from scipy.stats import t as tdist

DATASET, TAG = "ds006010", "1.0.1"
TPL = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_"
CODE = ("https://raw.githubusercontent.com/mathias-sm/AGeometricShapeRegularityEffectHumanBrain/"
        "133669b577b5ae341cd0842dfb0e7f0af85c0020/")
CATS = ["shape1", "shape3", "number", "word", "Chinese", "face", "house", "tool", "star"]
SHAPES = ["square", "rectangle", "isoTrapezoid", "losange", "hinge", "random"]
TR = 1.81
GRID = (97, 115, 97)
AFF = np.array([[2, 0, 0, -96.5], [0, 2, 0, -132.5], [0, 0, 2, -78.5], [0, 0, 0, 1.0]])
# M4: online error rates printed in fMRI/contrasts.py (geom_behavior_online)
ONLINE = dict(square=0.0747863247863248, rectangle=0.0651709401709402, isoTrapezoid=0.150793650793651,
              parallelogram=0.178266178266178, losange=0.214285714285714, kite=0.230006105006105,
              rightKite=0.256715506715507, rustedHinge=0.284696784696785, hinge=0.302808302808303,
              trapezoid=0.357244607244607, random=0.421560846560847)
# M3: contrasts of fMRI/contrasts.py
CONTRASTS = {
    "shape1": dict(shape1=3, face=-1, tool=-1, house=-1),
    "shape1b": dict(shape1=4, face=-1, tool=-1, house=-1, Chinese=-1),
    "shape3": dict(shape3=1, word=-1),
    "shape3b": dict(shape3=2, word=-1, number=-1),
    "number": dict(number=1, word=-1),
    "word": dict(word=3, face=-1, tool=-1, house=-1),
    "face": dict(face=3, word=-1, tool=-1, house=-1),
    "tool": dict(tool=3, face=-1, word=-1, house=-1),
    "house": dict(house=3, face=-1, word=-1, tool=-1),
}
_o = np.array([ONLINE[s] for s in SHAPES])
REGULARITY = dict(zip(SHAPES, (_o - _o.mean()) / _o.std()))   # M4: positive means less regular


# ------------------------------------------------------------------------------------------ archive
def fetch(url, tries=5):
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def list_files(dataset=DATASET, tag=TAG):
    """The snapshot's files: {path: {url, size, id}}, each url pinned to the snapshot."""
    q = ('query{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
         % (dataset, tag))
    req = urllib.request.Request("https://openneuro.org/crn/graphql", data=json.dumps({"query": q}).encode(),
                                 headers={"Content-Type": "application/json"})
    for k in range(5):
        try:
            d = json.load(urllib.request.urlopen(req, timeout=120))["data"]["snapshot"]["files"]
            return {x["filename"]: dict(url=x["urls"][0], size=x["size"], id=x["id"]) for x in d}
        except Exception:
            if k == 4:
                raise
            time.sleep(5)


def load_nii(url):
    b = gzip.decompress(fetch(url))
    img = nib.Nifti1Image.from_bytes(b)
    return np.asanyarray(img.dataobj), img.affine


def load_events(url):
    return list(csv.DictReader(io.StringIO(fetch(url).decode("utf-8-sig")), delimiter="\t"))


def template():
    """Template images on the 2 mm grid: T1w, brain mask, tissue masks, and the atlases used for regions."""
    out = {}
    for k, n in dict(T1="T1w", brain="desc-brain_mask", csf="label-CSF_probseg", wm="label-WM_probseg",
                     aseg="seg-aseg_dseg", dkt="desc-DKT31_dseg",
                     ho="atlas-HOCPAL_desc-th25_dseg").items():
        a, aff = load_nii(TPL + n + ".nii.gz")
        assert a.shape[:3] == GRID and np.allclose(aff, AFF), (n, a.shape, aff)
        out[k] = np.asarray(a, np.float32)
    out["brain"] = out["brain"] > 0
    core = ndimage.binary_erosion(out["brain"], iterations=3)
    out["csf"] = (out["csf"] > 0.9) & core
    out["wm"] = ndimage.binary_erosion(out["wm"] > 0.95, iterations=2)
    return out


# --------------------------------------------------------------------------------- interpolation
@nb.njit(fastmath=True, cache=False)
def trilinear(vol, ijk, out):
    nx, ny, nz = vol.shape
    for n in range(ijk.shape[1]):
        x, y, z = ijk[0, n], ijk[1, n], ijk[2, n]
        if not (0 <= x <= nx - 1 and 0 <= y <= ny - 1 and 0 <= z <= nz - 1):
            out[n] = np.nan
            continue
        i, j, k = min(int(x), nx - 2), min(int(y), ny - 2), min(int(z), nz - 2)
        a, b, c = x - i, y - j, z - k
        out[n] = ((1 - a) * ((1 - b) * ((1 - c) * vol[i, j, k] + c * vol[i, j, k + 1])
                             + b * ((1 - c) * vol[i, j + 1, k] + c * vol[i, j + 1, k + 1]))
                  + a * ((1 - b) * ((1 - c) * vol[i + 1, j, k] + c * vol[i + 1, j, k + 1])
                         + b * ((1 - c) * vol[i + 1, j + 1, k] + c * vol[i + 1, j + 1, k + 1])))


@nb.njit(fastmath=True, cache=False)
def cubic(co, ijk, out):
    """Cubic B-spline interpolation from spline coefficients (scipy.ndimage.spline_filter)."""
    nx, ny, nz = co.shape
    wx, wy, wz = np.zeros(4, np.float32), np.zeros(4, np.float32), np.zeros(4, np.float32)
    for n in range(ijk.shape[1]):
        x, y, z = ijk[0, n], ijk[1, n], ijk[2, n]
        if not (0 <= x <= nx - 1 and 0 <= y <= ny - 1 and 0 <= z <= nz - 1):
            out[n] = np.nan
            continue
        i, j, k = int(x), int(y), int(z)
        for w, f in ((wx, x - i), (wy, y - j), (wz, z - k)):
            g = 1 - f
            w[0], w[3] = g * g * g / 6, f * f * f / 6
            w[1] = (4 - 6 * f * f + 3 * f * f * f) / 6
            w[2] = (4 - 6 * g * g + 3 * g * g * g) / 6
        s = 0.0
        for a in range(4):
            ia = abs(i - 1 + a)
            ia = ia if ia < nx else 2 * nx - 2 - ia
            for b in range(4):
                jb = abs(j - 1 + b)
                jb = jb if jb < ny else 2 * ny - 2 - jb
                r = 0.0
                for c in range(4):
                    kc = abs(k - 1 + c)
                    kc = kc if kc < nz else 2 * nz - 2 - kc
                    r += wz[c] * co[ia, jb, kc]
                s += wx[a] * wy[b] * r
        out[n] = s


def rigid(p):
    """4x4 matrix of x-y-z rotations (radians) and translations (mm)."""
    cx, sx, cy, sy, cz, sz = np.cos(p[3]), np.sin(p[3]), np.cos(p[4]), np.sin(p[4]), np.cos(p[5]), np.sin(p[5])
    R = (np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
         @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]))
    M = np.eye(4)
    M[:3, :3], M[:3, 3] = R, p[:3]
    return M


class Realign:
    """Rigid registration to a reference volume by inverse-compositional Gauss-Newton least squares,
    with a free intensity scale and offset. Images are smoothed (sd 1 voxel) and sampled every other voxel
    where the reference is bright. Returns the matrix from reference mm to moving mm."""

    def __init__(self, ref, aff, step=2, sd=1.0):
        self.sd = sd
        s = ndimage.gaussian_filter(ref.astype(np.float32), sd)
        ok = s > 0.35 * np.percentile(s, 95)
        g = np.zeros(s.shape, bool)
        g[3:-3:step, 3:-3:step, 2:-2:step] = True
        ijk = np.array(np.nonzero(ok & g))
        self.c = (aff @ np.r_[ijk.mean(1), 1])[:3]
        self.p = (aff[:3, :3] @ ijk + aff[:3, 3:]) - self.c[:, None]
        self.r = s[tuple(ijk)].astype(np.float64)
        gr = np.array([x[tuple(ijk)] for x in np.gradient(s)])
        gr = np.linalg.inv(aff[:3, :3]).T @ gr
        x, y, z = self.p
        J = np.stack([gr[0], gr[1], gr[2], -gr[1] * z + gr[2] * y, gr[0] * z - gr[2] * x,
                      -gr[0] * y + gr[1] * x, self.r, np.ones(len(x))], 1)
        self.P = np.linalg.pinv(J)

    def __call__(self, vol, aff, init=None, iters=12):
        v = ndimage.gaussian_filter(vol.astype(np.float32), self.sd, truncate=3)
        T = np.eye(4) if init is None else init.copy()
        iA = np.linalg.inv(aff)
        C = np.eye(4)
        C[:3, 3] = self.c
        out = np.empty(self.p.shape[1], np.float32)
        T = np.linalg.inv(C) @ T @ C
        for _ in range(iters):
            M = iA @ C @ T
            trilinear(v, (M[:3, :3] @ self.p + M[:3, 3:]).astype(np.float32), out)
            ok = np.isfinite(out)
            d = self.P @ np.where(ok, out - self.r, 0)
            T = T @ np.linalg.inv(rigid(d[:6]))
            if np.abs(d[:3]).max() < 0.002 and np.abs(d[3:6]).max() < 4e-5:
                break
        return C @ T @ np.linalg.inv(C)


def motion_params(M):
    R = M[:3, :3]
    return np.r_[M[:3, 3], np.arctan2(R[2, 1], R[2, 2]), -np.arcsin(np.clip(R[2, 0], -1, 1)),
                 np.arctan2(R[1, 0], R[0, 0])]


def slice_time(data, times, ref=0.5):
    """Shift each slice to ref * TR by cubic spline interpolation in time, edges held constant."""
    T = data.shape[3]
    out = np.empty(data.shape, np.float32)
    for st in np.unique(times):
        x = np.arange(T) + st / TR
        W = make_interp_spline(x, np.eye(T), k=3)(np.clip(np.arange(T) + ref, x[0], x[-1])).astype(np.float32)
        for k in np.flatnonzero(times == st):
            out[:, :, k] = (data[:, :, k].astype(np.float32).reshape(-1, T) @ W.T).reshape(data.shape[0], -1, T)
    return out


# ------------------------------------------------------------------------------------ registration
def _ants_img(a, aff):
    import ants
    L = np.diag([-1, -1, 1]) @ aff[:3]                            # ITK uses LPS coordinates
    sp = np.linalg.norm(L[:, :3], axis=0)
    return ants.from_numpy(np.asarray(a, np.float32), origin=list(L[:, 3]), spacing=list(sp),
                           direction=L[:, :3] / sp)


def anat_to_template(t1, t1aff, tpl):
    """Transforms for template points -> T1 points. Affine on the whole head; a coarse SyN to find the brain
    (the template's brain mask carried to the T1); then SyN between the two brains."""
    import ants
    t1i = ants.reorient_image2(_ants_img(t1, t1aff), "RAS")
    lo = ants.resample_image(t1i, (2, 2, 2), False, 0)
    lo = ants.n4_bias_field_correction(lo, shrink_factor=4, convergence=dict(iters=[30, 20, 10], tol=1e-5))
    fix, brain = _ants_img(tpl["T1"], AFF), _ants_img(tpl["brain"].astype(np.float32), AFF)
    a = ants.registration(fix, lo, "Affine", aff_metric="mattes", random_seed=1)
    syn = dict(type_of_transform="SyNOnly", initial_transform=a["fwdtransforms"][0], syn_metric="mattes",
               syn_sampling=32, random_seed=1)

    def to_t1(r):
        return ants.apply_transforms(lo, brain, r["invtransforms"], interpolator="nearestNeighbor",
                                     whichtoinvert=[True, False])
    m = ants.apply_transforms(lo, brain, a["fwdtransforms"], interpolator="nearestNeighbor", whichtoinvert=[True])
    d4 = _ants_img(ndimage.binary_dilation(tpl["brain"], iterations=3).astype(np.float32), AFF)
    c = ants.registration(fix * d4, lo * ants.iMath(m, "MD", 3), reg_iterations=(40, 20, 0), **syn)
    s = ants.registration(fix * brain, lo * ants.iMath(to_t1(c), "MD", 1), reg_iterations=(40, 25, 6), **syn)
    b = tpl["brain"]
    warped = ants.apply_transforms(fix, lo, s["fwdtransforms"]).numpy()
    q = float(np.corrcoef(warped[b], tpl["T1"][b])[0, 1])
    return s["fwdtransforms"], lo, to_t1(s), q, warped


def template_points(fwd):
    """T1 world coordinates (RAS mm) of every voxel of the template grid."""
    import ants
    import pandas as pd
    ijk = np.array(np.unravel_index(np.arange(np.prod(GRID)), GRID))
    ras = (AFF[:3, :3] @ ijk + AFF[:3, 3:]).T
    lps = ras * [-1, -1, 1]
    q = ants.apply_transforms_to_points(3, pd.DataFrame(lps, columns=list("xyz")), fwd)[list("xyz")].values
    return (q * [-1, -1, 1]).T


def wm_boundary(lo, brain_t1, n=30000):
    """Points on the white matter surface of the T1 (mm) and their outward normals. White matter is the
    brightest of three intensity classes inside the brain (k-means), largest component, above the brain
    stem's level being left in, as FreeSurfer's surfaces are not available."""
    import ants
    from sklearn.cluster import KMeans
    v, b = lo.numpy(), ndimage.binary_erosion(brain_t1.numpy() > 0, iterations=1)
    x = np.clip(v[b], *np.percentile(v[b], [1, 99]))[:, None]
    c = np.sort(KMeans(3, n_init=3, random_state=0).fit(x[::7]).cluster_centers_[:, 0])
    w = b & (v > (c[1] + c[2]) / 2)
    lab, k = ndimage.label(w)
    w = lab == 1 + np.argmax(np.bincount(lab.ravel())[1:])
    f = ndimage.gaussian_filter(w.astype(np.float32), 0.7)
    g = np.array(np.gradient(f))
    m = np.sqrt((g ** 2).sum(0))
    ok = ndimage.binary_erosion(b, iterations=2) & (m > 0.15) & (np.abs(f - 0.5) < 0.35)
    ijk = np.array(np.nonzero(ok))
    nrm = -g[:, ok] / m[ok]
    ijk = ijk + nrm * (f[ok] - 0.5) / m[ok]                 # move each voxel centre onto the 0.5 level
    A = np.diag([-1, -1, 1]) @ (np.asarray(lo.direction) * np.asarray(lo.spacing))
    o = np.array([-1, -1, 1]) * np.asarray(lo.origin)
    N = A @ nrm
    sel = np.random.default_rng(0).permutation(ijk.shape[1])[:n]
    return (A @ ijk + o[:, None])[:, sel], (N / np.linalg.norm(N, axis=0))[:, sel]


def epi_to_t1(epi, aff, lo, brain_t1):
    """Rigid transform taking T1 mm to EPI mm by boundary-based registration (Greve and Fischl, 2009, the
    method of the paper's bbregister): grey matter should be brighter than white matter across the
    boundary in the EPI. Searched from a grid of starts around the scanner coordinates; the cost is one
    minus tanh of the per cent contrast 2 mm to each side, with a softer slope for the search. Also returns the cost at the start and end."""
    from scipy.optimize import minimize
    P, N = wm_boundary(lo, brain_t1)
    G, W = P + 2.0 * N, P - 2.0 * N
    e = ndimage.gaussian_filter(epi.astype(np.float32), 0.5)
    iA = np.linalg.inv(aff)
    c = np.eye(4)
    c[:3, 3] = P.mean(1)
    ci = np.linalg.inv(c)

    def cost(p, k=1):
        M = iA @ c @ rigid(np.r_[p[:3], np.array(p[3:]) / 50]) @ ci
        n = len(range(0, P.shape[1], k))
        a, b = np.empty(n, np.float32), np.empty(n, np.float32)
        trilinear(e, (M[:3, :3] @ G[:, ::k] + M[:3, 3:]).astype(np.float32), a)
        trilinear(e, (M[:3, :3] @ W[:, ::k] + M[:3, 3:]).astype(np.float32), b)
        q = 200 * (a - b) / np.maximum(a + b, 1e-3)
        q = np.where(np.isfinite(q) & (a + b > 0.1 * 2 * bright), q, 0)
        return float(np.mean(1 - np.tanh((0.05 if k > 1 else 0.125) * q)))
    bright = np.percentile(e, 90)
    z = np.zeros(6)
    starts = [np.array([x, y, w, r, 0, 0], float) for x in (-4, 0, 4) for y in (-8, -4, 0, 4, 8) for w in (-8, -4, 0, 4, 8)
              for r in (-8, -4, 0, 4, 8)]
    sc = [cost(s_, 15) for s_ in starts]
    top = [starts[k] for k in np.argsort(sc)[:5]] + [z]
    fits = [minimize(cost, s_, args=(8,), method="Powell", options=dict(xtol=0.05, ftol=1e-4, maxiter=6)) for s_ in top]
    best = min(fits, key=lambda r: r.fun).x
    f = minimize(cost, best, method="Powell", options=dict(xtol=0.01, ftol=1e-5, maxiter=6))
    M = c @ rigid(np.r_[f.x[:3], f.x[3:] / 50]) @ ci
    return M, (cost(z), float(f.fun))


# -------------------------------------------------------------------------------------------- GLM
def spm_hrf_regressor(onsets, dur, frame_times):
    from nilearn.glm.first_level import compute_regressor
    return compute_regressor((np.array(onsets), np.array(dur), np.ones(len(onsets))), "spm", frame_times)[0][:, 0]


def ar2_glm(Y, X, step=0.04):
    """OLS, AR(2) coefficients of each voxel's residuals (Yule-Walker), then GLS with the coefficients
    grouped on a grid of `step` (nilearn groups them into 100 clusters; a standard choice).
    Y is time x voxel. Returns betas, and for each group its voxels, covariance and residual variance."""
    n, p = X.shape
    R = Y - X @ (np.linalg.pinv(X) @ Y)
    r0, r1, r2 = (R * R).sum(0), (R[1:] * R[:-1]).sum(0), (R[2:] * R[:-2]).sum(0)
    r0, r1, r2 = r0 / n, r1 / (n - 1), r2 / (n - 2)
    det = r0 * r0 - r1 * r1
    a1, a2 = r1 * (r0 - r2) / det, (r0 * r2 - r1 * r1) / det
    key = np.round(a1 / step).astype(int) * 1000 + np.round(a2 / step).astype(int)
    u, inv = np.unique(key, return_inverse=True)
    order = np.argsort(inv, kind="stable")
    bounds = np.r_[0, np.cumsum(np.bincount(inv))]
    beta = np.empty((p, Y.shape[1]), np.float32)
    s2 = np.empty(Y.shape[1], np.float32)
    cov = np.empty((len(u), p, p))
    for g, k in enumerate(u):
        v = order[bounds[g]:bounds[g + 1]]
        b2 = ((k + 500) % 1000) - 500
        c1, c2 = (k - b2) / 1000 * step, b2 * step

        def wh(M):
            W = M.copy()
            W[1:] -= c1 * M[:-1]
            W[2:] -= c2 * M[:-2]
            return W
        Xw = wh(X)
        Pi = np.linalg.pinv(Xw)
        Yw = wh(Y[:, v])
        b = Pi @ Yw
        beta[:, v] = b
        s2[v] = ((Yw - Xw @ b) ** 2).sum(0) / (n - p)
        cov[g] = Pi @ Pi.T
    return beta, inv, cov, s2, n - p


def contrast(fit, names, weights):
    """Effect and variance of a contrast in one run."""
    beta, inv, cov, s2, dof = fit
    c = np.array([weights.get(x, 0) for x in names], float)
    k = len(c)
    return c @ beta[:k], np.einsum("i,gij,j->g", c, cov[:, :k, :k], c)[inv] * s2, dof


def zmap(effs, vars_, dof):
    """Fixed effects over runs as nilearn: effects and variances summed, t turned into z."""
    t = np.sum(effs, 0) / np.sqrt(np.sum(vars_, 0))
    return np.where(t > 0, -norm.ppf(np.clip(tdist.sf(np.abs(t), dof), 1e-300, 1)),
                    norm.ppf(np.clip(tdist.sf(np.abs(t), dof), 1e-300, 1))).astype(np.float32)


def high_variance(vol2d, n=5, pct=1.0):
    """nilearn.image.high_variance_confounds(percentile=1): first components of the 1% of voxels of the
    whole image with the highest variance, after linear detrending."""
    from nilearn.signal import high_variance_confounds
    return high_variance_confounds(vol2d, n_confounds=n, percentile=pct, detrend=True)


def acompcor(Y, n=5):
    """First components of white matter and CSF voxels after 128 s high-pass (reading O3b)."""
    T = len(Y)
    k = int(np.floor(2 * T * TR / 128)) + 1
    D = np.cos(np.pi * (np.arange(T)[:, None] + 0.5) * np.arange(k) / T)
    Z = Y - D @ (np.linalg.pinv(D) @ Y)
    Z = Z / np.maximum(Z.std(0), 1e-6)
    return np.linalg.svd(Z, full_matrices=False)[0][:, :n]


# --------------------------------------------------------------------------------------- pipeline
HV = None          # a semaphore set by run_all: at most two processes take the step that needs most memory


def process(sub, files, tpl, want_resid=False, log=False):
    """All runs of one participant. Returns, over the voxels of the template brain mask, the betas of each
    run, the per-run z maps of each contrast and the fixed-effect z maps, for both readings of O3."""
    from threadpoolctl import threadpool_limits
    t0 = time.time()
    tick = []
    with threadpool_limits(1):
        t1, t1aff = load_nii(files[f"{sub}/anat/{sub}_T1w.nii.gz"]["url"])
        fwd, lo, brain_t1, q, warped = anat_to_template(np.squeeze(t1), t1aff, tpl)
        tick.append(("anat", time.time() - t0))
        pts = template_points(fwd)
        runs = sorted(f for f in files if f.startswith(f"{sub}/func/") and f.endswith("_bold.nii.gz"))
        brain = tpl["brain"].ravel()
        out = dict(sub=sub, reg_t1=q, t1=warped[:, :, 40].astype(np.float32), runs=[], used=[])
        sub_ref = None
        for f in runs:
            ev = f.replace("_bold.nii.gz", "_events.tsv")
            if ev not in files:
                continue
            task = "category" if "task-category" in f else "geometry"
            d, aff = load_nii(files[f]["url"])
            stimes = np.array(json.loads(fetch(files[f.replace(".nii.gz", ".json")]["url"]))["SliceTiming"])
            T = d.shape[3]
            mid = d[..., T // 2]
            ra = Realign(mid, aff)
            M, mats = np.eye(4), [None] * T
            for rng in (range(T // 2, T), range(T // 2 - 1, -1, -1)):
                M = np.eye(4)
                for k in rng:
                    M = ra(d[..., k], aff, M)
                    mats[k] = M
            mp = np.array([motion_params(m) for m in mats])
            d = slice_time(d, stimes)
            if sub_ref is None:
                # mean of the realigned first run, in the space of its middle volume
                ijk = np.indices(mid.shape).reshape(3, -1)
                w = aff[:3, :3] @ ijk + aff[:3, 3:]
                acc, buf = np.zeros(ijk.shape[1]), np.empty(ijk.shape[1], np.float32)
                for k in range(0, T, 6):
                    A = np.linalg.inv(aff) @ mats[k]
                    trilinear(np.ascontiguousarray(d[..., k]), (A[:3, :3] @ w + A[:3, 3:]).astype(np.float32), buf)
                    acc += np.nan_to_num(buf)
                mean = (acc / len(range(0, T, 6))).reshape(mid.shape)
                E, mi = epi_to_t1(mean, aff, lo, brain_t1)
                out['epi_t1'] = motion_params(E)
                out['epi_mi'] = mi
                sub_ref = Realign(mid, aff)
                between = np.eye(4)
            else:
                between = sub_ref(mid, aff, iters=40)
            out["used"].append(dict(file=f, between=float(np.abs(motion_params(between)[:3]).max()),
                                    motion=float(np.abs(mp[:, :3]).max()),
                                    fd=float(np.abs(np.diff(mp, axis=0) * [1, 1, 1, 50, 50, 50]).sum(1).mean())))
            full = np.empty((T, len(brain)), np.float32)
            base = between @ E
            bi = np.flatnonzero(brain)
            oi = np.flatnonzero(~brain)
            for k in range(T):
                A = np.linalg.inv(aff) @ mats[k] @ base
                xyz = (A[:3, :3] @ pts + A[:3, 3:]).astype(np.float32)
                v = np.ascontiguousarray(d[..., k])
                tmp = np.empty(len(bi), np.float32)
                cubic(ndimage.spline_filter(v, 3, output=np.float32, mode="mirror"), xyz[:, bi], tmp)
                full[k, bi] = tmp
                tmp = np.empty(len(oi), np.float32)
                trilinear(v, xyz[:, oi], tmp)
                full[k, oi] = tmp
            del d
            cover = np.isfinite(full).all(0)
            full = np.nan_to_num(full, copy=False)
            tick.append((f.split("task-")[1][:-12] + " resampled", time.time() - t0))
            csf = full[:, tpl["csf"].ravel() & cover].mean(1)
            wm = full[:, tpl["wm"].ravel() & cover].mean(1)
            with HV or contextlib.nullcontext():
                hv = high_variance(full[:, cover])
            cc = acompcor(full[:, (tpl["csf"] | tpl["wm"]).ravel() & cover])
            keep = brain & cover
            Y = np.empty((T, brain.sum()), np.float32)
            sd = 4.0 / 2.3548 / 2.0                               # 4 mm smoothing (M2)
            for k in range(T):
                Y[k] = ndimage.gaussian_filter(full[k].reshape(GRID), sd, truncate=4).ravel()[brain]
            if 'epi' not in out:
                out['epi'] = full.mean(0).reshape(GRID)[:, :, 40]
                out['epi_sag'] = full.mean(0).reshape(GRID)[48]
            del full
            mu = Y.mean(0)
            good = keep[brain] & (mu > 0.1 * np.median(mu[keep[brain]]))
            Y = 100 * (Y / np.where(good, mu, 1) - 1)             # percent signal change
            Y[:, ~good] = 0
            ft = np.linspace(0.5 * TR, (T - 0.5) * TR, T)         # slice_time_ref 0.5 (code)
            rows = load_events(files[ev]["url"])
            names = CATS if task == "category" else SHAPES
            cols = []
            for c in names:
                o = [float(r["onset"]) for r in rows if r["trial_type"] == c]
                du = [float(r["duration"]) for r in rows if r["trial_type"] == c]
                cols.append(spm_hrf_regressor(o, du, ft))
            x = np.linspace(-1, 1, T)
            drift = np.stack([x ** k for k in range(6)], 1)       # constant to fifth order
            zs = lambda a: (a - a.mean(0)) / np.maximum(a.std(0), 1e-12)
            res = {}
            for o3, extra in (("a", hv), ("b", cc)):
                X = np.column_stack([np.array(cols).T, zs(np.column_stack([mp, csf, wm, extra])), drift])
                fit = ar2_glm(Y[:, good].astype(np.float64), X)
                cons = CONTRASTS if task == "category" else {"regularity": REGULARITY}
                r = dict(beta=np.full((len(names), len(good)), np.nan, np.float32), con={}, dof=fit[4])
                r["beta"][:, good] = fit[0][:len(names)]
                for cn, cw in cons.items():
                    e, va, dof = contrast(fit, names, cw)
                    E_, V_ = np.full(len(good), np.nan, np.float32), np.full(len(good), np.nan, np.float32)
                    E_[good], V_[good] = e, va
                    r["con"][cn] = (E_, V_)
                if want_resid and task == "geometry" and o3 == "a":
                    Xw = X
                    r["resid"] = np.zeros(Y.shape, np.float32)
                    r["resid"][:, good] = Y[:, good] - (Xw @ fit[0]).astype(np.float32)
                res[o3] = r
            out["runs"].append(dict(task=task, run=int(f.split("run-")[1][:2]), res=res, n_scans=T,
                                    n_events={c: sum(r["trial_type"] == c for r in rows) for c in names}))
            tick.append((f.split("task-")[1][:-12] + " glm", time.time() - t0))
    out["seconds"] = time.time() - t0
    if log:
        out["tick"] = tick
    return out


ROI_CONTRASTS = ["shape1", "number", "word", "face", "tool", "house"]


def participant(sub, files, tpl, models, white=True):
    """process(), then the searchlight RSA (M7), reduced to what the group analyses need. models: {name:
    vector over the 15 pairs of SHAPES}. Kept as half-precision floats (relative error below 0.001)."""
    import geomstats as gs
    from threadpoolctl import threadpool_limits
    t0 = time.time()
    o = process(sub, files, tpl, want_resid=white, log=True)
    mask = tpl["brain"]
    f2 = np.float16
    out = {k: o[k] for k in ("sub", "reg_t1", "used", "epi_t1", "epi_mi", "seconds")}
    out["qc"] = {k: o[k].astype(f2) for k in ("t1", "epi", "epi_sag")}
    out["runs"] = [{k: r[k] for k in ("task", "run", "n_scans", "n_events")} for r in o["runs"]]
    out["beta"] = {"category": [], "geometry": []}
    out["runz"] = {"category": [], "geometry": []}
    out["z"] = {"a": {}, "b": {}}
    for r in o["runs"]:
        a = r["res"]["a"]
        nm = CATS[:-1] if r["task"] == "category" else SHAPES
        out["beta"][r["task"]].append(a["beta"][:len(nm)].astype(f2))
        out["runz"][r["task"]].append({c: zmap([a["con"][c][0]], [a["con"][c][1]], a["dof"]).astype(f2)
                                       for c in a["con"] if c in ROI_CONTRASTS + ["regularity"]})
    for task in ("category", "geometry"):
        R = [r["res"] for r in o["runs"] if r["task"] == task]
        for o3 in "ab" if R else "":
            for c in R[0][o3]["con"]:
                e, v = [x[o3]["con"][c][0] for x in R], [x[o3]["con"][c][1] for x in R]
                out["z"][o3][c] = zmap(e, v, sum(x[o3]["dof"] for x in R)).astype(f2)
    out["rsa"] = {}
    G = [r["res"] for r in o["runs"] if r["task"] == "geometry"]
    if len(G) == 2:
        with threadpool_limits(1):
            D = {k: gs.searchlight(G[0][k]["beta"], G[1][k]["beta"], mask) for k in "ab"}
            if white:
                D["white"], out["lam"] = gs.searchlight_white(
                    G[0]["a"]["beta"], G[1]["a"]["beta"], np.vstack([G[0]["a"]["resid"], G[1]["a"]["resid"]]),
                    G[0]["a"]["dof"] + G[1]["a"]["dof"], mask)
        for k, d in D.items():
            out["rsa"][k] = {m: gs.corr_cov(d, v, 6).astype(f2) for m, v in models.items()}
    out["tick"] = o["tick"] + [("rsa", time.time() - t0)]
    return out


def _init(sem):
    global HV
    HV = sem


def _one(sub):
    import geomstats as gs
    import warnings
    warnings.filterwarnings("ignore")
    with contextlib.redirect_stdout(io.StringIO()):
        models = {k: gs.model_vector(gs.load_matrix(CODE, p, fetch), SHAPES) for k, p in gs.MODEL_FILES.items()}
        return participant(sub, list_files(), template(), models)


def run_all(subs, n_proc=4):
    """participant() for every participant, in separate processes; results in the order of subs."""
    import multiprocessing as mp
    ctx = mp.get_context("spawn")
    with ctx.Pool(n_proc, _init, (ctx.Semaphore(2),), maxtasksperchild=6) as pool:
        return list(pool.imap(_one, subs))
