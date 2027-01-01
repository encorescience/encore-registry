"""Loading and measures for OPENNEURO:ds002336 (dataset XP1), snapshot 2.0.2, as used by
Perronnet et al. (2017), doi:10.3389/fnhum.2017.00193.

Everything is streamed from the snapshot's version-pinned addresses into memory.

Where each parameter comes from is written next to it, as one of
  [paper]       the claim's criterion, which cites the Methods, or a Methods passage quoted here
  [dataset]     read from the dataset's files
  [assumption]  the paper leaves it open and it could matter; the notebook shows the other readings
  [standard]    a standard choice for a detail the paper does not give (mostly SPM8's default)

The paper's fMRI pipeline is AutoMRI, a proprietary wrapper of SPM8, which cannot be run here. The
same steps are written in Python: Fourier slice-time correction, rigid least-squares realignment,
rigid coregistration to the T1 and nonlinear normalization to MNI with ANTs, Gaussian smoothing, a
GLM with the canonical HRF and its two derivatives, and random field theory (RFT) thresholds.
"""
import gzip
import importlib.util
import io
import json
import os
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy import linalg, ndimage, optimize, signal, stats
from scipy.special import gamma, gammaln

DATASET, TAG = "ds002336", "2.0.2"          # openneuro:ds002336/2.0.2
SUBJECTS = [f"xp{i}" for i in range(101, 111)]
COND = {"A": "eegNF", "B": "fmriNF", "C": "eegfmriNF"}      # [paper] Methods, Protocol
TR = 2.0                                                    # [paper] and [dataset]
NBLOCK = {"motorloc": 8, "MIpre": 5, "MIpost": 5, "eegNF": 10, "fmriNF": 10, "eegfmriNF": 10}


# --- files --------------------------------------------------------------------------------------

def _get(url, data=None, tries=5):
    for k in range(tries):
        try:
            head = {"Content-Type": "application/json"} if data else {}
            with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=head), timeout=300) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def list_files(tag=TAG):
    """{path: {size, id, urls}} of a snapshot."""
    q = f'{{snapshot(datasetId:"{DATASET}",tag:"{tag}"){{files(recursive:true){{filename size annexed id urls}}}}}}'
    out = json.loads(_get("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode()))
    return {f["filename"]: f for f in out["data"]["snapshot"]["files"]}


def read(files, path):
    return _get(files[path]["urls"][0])


def read_many(files, paths, n=12):
    with ThreadPoolExecutor(n) as ex:
        return dict(zip(paths, ex.map(lambda p: read(files, p), paths)))


def bold_path(s, task):
    return f"sub-{s}/func/sub-{s}_task-{task}_bold.nii.gz"


def markers(vmrk):
    """BrainVision marker file as [(type, description, 0-based sample)]."""
    rows = re.findall(r"Mk\d+=([^,]*),([^,]*),(\d+),", vmrk.decode("latin1"))
    return [(t, d.strip(), int(p) - 1) for t, d, p in rows]


def task_onsets(vmrk, fs=5000):
    """Task block onsets in s after the first scanner trigger, from a raw recording's markers."""
    m = markers(vmrk)
    r = [p for t, d, p in m if d == "R128"]
    task = np.array([p for t, d, p in m if re.fullmatch(r"S +[12]", d)])
    rest = np.array([p for t, d, p in m if d == "S 99"])
    return {"task": (task - r[0]) / fs, "rest": (rest - r[0]) / fs, "triggers": len(r),
            "gaps": int(np.rint(np.diff(r) / fs / TR - 1).sum()),              # triggers missing between two others
            "tail": (max(p for t, d, p in m) - r[-1]) / fs}                    # s from the last trigger to the last marker


# --- fMRI preprocessing -------------------------------------------------------------------------

def slice_time_correct(d, slice_times, ref=1.0):
    """Shift every slice's series to the time `ref` (s, the middle of the TR) by a Fourier phase shift."""
    n = d.shape[3]
    nfft = 2 ** int(np.ceil(np.log2(n + 32)))
    f = np.fft.rfftfreq(nfft, TR)
    ramp = np.linspace(0, 1, nfft - n, dtype=np.float32)
    for z in range(d.shape[2]):
        x = d[:, :, z]
        pad = x[..., -1:] * (1 - ramp) + x[..., :1] * ramp            # joins the end to the start
        X = np.fft.rfft(np.concatenate([x, pad], -1), axis=-1)
        X *= np.exp(2j * np.pi * f * (ref - slice_times[z]))
        d[:, :, z] = np.fft.irfft(X, nfft, axis=-1)[..., :n]
    return d


def _expm(p):
    """Rigid 4x4 from (tx, ty, tz, rx, ry, rz), mm and radians."""
    m = np.zeros((4, 4))
    m[:3, 3] = p[:3]
    m[0, 1], m[0, 2], m[1, 2] = -p[5], p[4], -p[3]
    m[1, 0], m[2, 0], m[2, 1] = p[5], -p[4], p[3]
    return linalg.expm(m)


class Realigner:
    """Least-squares rigid registration to one reference volume, on 5 mm smoothed images sampled about
    every 4 mm, as spm_realign does [standard]."""

    def __init__(self, ref, affine, fwhm=5.0):
        self.A = affine
        self.vox = np.sqrt((affine[:3, :3] ** 2).sum(0))
        self.sig = fwhm / 2.3548 / self.vox
        r = ndimage.gaussian_filter(ref.astype(np.float32), self.sig)
        mask = np.zeros(r.shape, bool)
        mask[3:-3:2, 3:-3:2, 2:-2] = True
        mask &= r > 0.3 * np.percentile(r, 98)
        ijk = np.array(np.nonzero(mask))
        g = np.array([np.gradient(r, axis=a)[mask] for a in range(3)])
        gw = np.linalg.inv(affine[:3, :3]).T @ g                          # gradient in world mm
        w = affine[:3, :3] @ ijk + affine[:3, 3:4]
        self.c = w.mean(1)
        x = w - self.c[:, None]
        J = np.vstack([gw, gw[2] * x[1] - gw[1] * x[2], gw[0] * x[2] - gw[2] * x[0],
                       gw[1] * x[0] - gw[0] * x[1]])
        self.X = np.vstack([J, -r[mask]]).T
        self.P = np.linalg.pinv(self.X)
        self.xh = np.vstack([x, np.ones(x.shape[1])])

    def fit(self, vol, affine, T=None, iters=20):
        """World-space rigid matrix (about the reference's centre) taking reference points to `vol`."""
        T = np.eye(4) if T is None else T
        v = ndimage.gaussian_filter(vol, self.sig)
        iA = np.linalg.inv(affine)
        for _ in range(iters):
            w = (T @ self.xh)[:3] + self.c[:, None]
            m = ndimage.map_coordinates(v, iA[:3, :3] @ w + iA[:3, 3:4], order=1, mode="nearest")
            b = self.P @ m                                              # last entry is minus the gain
            d = -b[:6] / max(-b[6], 0.2)
            T = T @ _expm(d)
            if np.abs(d[:3]).max() < 0.005 and np.abs(d[3:]).max() < 1e-4:
                break
        return T

    def voxmap(self, T, affine):
        C = np.eye(4)
        C[:3, 3] = self.c
        return np.linalg.inv(affine) @ C @ T @ np.linalg.inv(C) @ self.A


def realign_run(d, affine, ra, mask):
    """Realign a 4D run to the reference and return the series of the mask's voxels (T x V, float32),
    the same after 8 mm smoothing [paper], the mean image, and the motion in mm and radians."""
    n = d.shape[3]
    out = np.empty((n, mask.sum()), np.float32)
    smo = np.empty_like(out)
    sig8 = 8.0 / 2.3548 / ra.vox
    T, mean, par = None, 0, []
    for v in range(n):
        vol = d[..., v].astype(np.float32)
        T = ra.fit(vol, affine, T, iters=60 if v == 0 else 12)
        M = ra.voxmap(T, affine)
        r = ndimage.affine_transform(vol, M[:3, :3], M[:3, 3], order=3, mode="nearest", output=np.float32)
        out[v] = r[mask]
        smo[v] = ndimage.gaussian_filter(r, sig8)[mask]
        mean = mean + r / n
        par.append(np.r_[T[:3, 3], (T[2, 1] - T[1, 2]) / 2, (T[0, 2] - T[2, 0]) / 2, (T[1, 0] - T[0, 1]) / 2])
    return out, smo, mean, np.array(par)


def brain_mask(mean):
    """Brain of a mean EPI (fat is suppressed): Otsu-like threshold, largest component, holes filled."""
    x = ndimage.gaussian_filter(mean, 1)
    h, e = np.histogram(x[x > 0], 256)
    c = (e[1:] + e[:-1]) / 2
    w0 = np.cumsum(h)
    w1 = w0[-1] - w0
    m0 = np.cumsum(h * c) / np.maximum(w0, 1)
    m1 = (np.sum(h * c) - np.cumsum(h * c)) / np.maximum(w1, 1)
    m = x > c[np.argmax(w0 * w1 * (m0 - m1) ** 2)] * 0.8
    m = ndimage.binary_opening(m, iterations=2)
    lab, n = ndimage.label(m)
    m = lab == 1 + np.argmax(ndimage.sum(m, lab, range(1, n + 1)))
    m = ndimage.binary_closing(np.pad(m, 6), iterations=4)[6:-6, 6:-6, 6:-6]
    return np.stack([ndimage.binary_fill_holes(m[:, :, k]) for k in range(m.shape[2])], 2)


# --- GLM ----------------------------------------------------------------------------------------

def design(onsets, n, hp=128.0):
    """[paper] "canonical HRF for the task as well as its temporal and dispersion derivatives"; the
    128 s high-pass set is SPM's default [standard]. Volumes are timed at the middle of the TR, the
    reference of the slice-time correction. Column 0 is the canonical regressor."""
    from nilearn.glm.first_level import make_first_level_design_matrix
    ev = pd.DataFrame({"onset": onsets, "duration": 20.0, "trial_type": "task"})
    ev = ev[ev.onset < n * TR - 4]
    X = make_first_level_design_matrix(np.arange(n) * TR + TR / 2, ev, hrf_model="spm + derivative + dispersion",
                                       drift_model="cosine", high_pass=1 / hp)
    names = list(X.columns)
    first = [i for i, c in enumerate(names) if c.startswith("task")]
    return X.values[:, first + [i for i in range(len(names)) if i not in first]]


def glm(Ys, Xs):
    """GLM on one or more runs, each with its own regressors and baseline, whitened with one AR(1)
    coefficient per run pooled over voxels [standard, as SPM's global AR(1)]. The contrast is the mean
    of the canonical columns. Returns effect, its variance, df and unit-norm residuals."""
    eff = var = 0
    rss = 0
    df = 0
    R = []
    for Y, X in zip(Ys, Xs):
        r = Y - X @ (np.linalg.pinv(X) @ Y)
        rho = float((r[1:] * r[:-1]).sum() / (r ** 2).sum())
        rho = min(max(rho + (1 + 3 * rho) / len(Y) * X.shape[1] / 3, 0), 0.9)
        w = lambda a: np.vstack([a[:1] * np.sqrt(1 - rho ** 2), a[1:] - rho * a[:-1]])
        yw, xw = w(Y), w(X)
        P = np.linalg.pinv(xw)
        b = P @ yw
        res = (yw - xw @ b).astype(np.float32)
        eff = eff + b[0] / len(Ys)
        var = var + (P[0] @ P[0]) / len(Ys) ** 2
        rss = rss + (res ** 2).sum(0)
        df += len(Y) - np.linalg.matrix_rank(xw)
        R.append(res)
    s2 = rss / df
    R = np.vstack(R) / np.sqrt(rss + 1e-20)
    return eff, var * s2, df, R


# --- random field theory, as SPM8 uses it ---------------------------------------------------------

def resels_per_voxel(R, mask):
    """Resel density from unit-norm residuals (n x V in `mask`), Kiebel et al. (1999)."""
    L = np.zeros((3, 3) + mask.shape, np.float32)
    inner = mask.copy()
    for a in range(3):
        inner &= np.roll(mask, -1, a)
    vol = np.zeros(mask.shape, np.float32)
    for r in R:
        vol[mask] = r
        g = [np.roll(vol, -1, a) - vol for a in range(3)]
        for i in range(3):
            for j in range(i, 3):
                L[i, j] += g[i] * g[j]
    a, b, c, d, e, f = (L[i, j][inner].astype(float) for i, j in [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)])
    det = a * (d * f - e * e) - b * (b * f - e * c) + c * (b * e - d * c)
    rpv = np.sqrt(np.maximum(det, 0) / (4 * np.log(2)) ** 3)
    fw = [np.sqrt(4 * np.log(2) / np.mean(x)) for x in (a, d, f)]
    return float(np.mean(rpv)), fw


def resel_counts(mask, rpv):
    """R0..R3 of a mask, with an isotropic FWHM in voxels equal to rpv ** (-1/3)."""
    m = np.pad(mask, 1).astype(np.int8)
    P = m.sum()
    e = [(m & np.roll(m, -1, a)) for a in range(3)]
    E = [x.sum() for x in e]
    F = [(e[a] & np.roll(e[a], -1, b)).sum() for a, b in [(0, 1), (0, 2), (1, 2)]]
    q = e[0] & np.roll(e[0], -1, 1)
    C = (q & np.roll(q, -1, 2)).sum()
    r = rpv ** (1 / 3)
    return np.array([P - sum(E) + sum(F) - C, (sum(E) - 2 * sum(F) + 3 * C) * r,
                     (sum(F) - 3 * C) * r ** 2, C * r ** 3], float)


def ec_density(t, v):
    a = 4 * np.log(2)
    b = np.exp(gammaln((v + 1) / 2) - gammaln(v / 2))
    c = (1 + t ** 2 / v) ** ((1 - v) / 2)
    return np.array([stats.t.sf(t, v), a ** .5 / (2 * np.pi) * c,
                     a / (2 * np.pi) ** 1.5 * c * t / (v / 2) ** .5 * b,
                     a ** 1.5 / (2 * np.pi) ** 2 * c * ((v - 1) * t ** 2 / v - 1)])


def fwe_height(R, v, nvox, alpha=0.05):
    """Voxel-level FWE threshold: the lower of the RFT and Bonferroni ones, as spm_uc."""
    f = lambda t: float(R @ ec_density(t, v)) - alpha
    rft = optimize.brentq(f, 3, 1000)
    return min(rft, stats.t.isf(alpha / nvox, v)), rft


def cluster_p(k_vox, R, v, u, rpv):
    """FWE p of a cluster of k voxels above height u (Friston et al. 1994), as spm_P_RF: the expected size
    of a cluster is the expected volume above u over the three-dimensional term of the expected number of
    clusters, and the p-value uses that number summed over all dimensions."""
    ec = ec_density(u, v)
    Em = max(float(R @ ec), 1e-12)
    size = ec[0] / ec[3]                      # in resels, as R[3] is in both terms
    k = k_vox * rpv
    beta = (gamma(2.5) / size) ** (2 / 3)
    return 1 - np.exp(-Em * np.exp(-beta * k ** (2 / 3)))


def clusters(t, u, kmin):
    """Boolean map of voxels above u in clusters (18-connected, as SPM) of more than kmin voxels."""
    lab, n = ndimage.label(t > u, ndimage.generate_binary_structure(3, 2))
    size = np.bincount(lab.ravel())
    size[0] = 0
    keep = size > kmin
    return keep[lab], np.sort(size[keep])[::-1], lab, size


def mixed_effects_t(b, s2, iters=100):
    """One-sample mixed effects t (REML between-participant variance, first-level variances known)."""
    tau = np.maximum(b.var(0, ddof=1) - s2.mean(0), 0)
    for _ in range(iters):
        w = 1 / (s2 + tau + 1e-12)
        W = w.sum(0)
        mu = (w * b).sum(0) / W
        new = np.maximum((w ** 2 * ((b - mu) ** 2 - s2)).sum(0) / (w ** 2).sum(0) + 1 / W, 0)
        if np.nanmax(np.abs(new - tau)) < 1e-6:
            tau = new
            break
        tau = new
    w = 1 / (s2 + tau + 1e-12)
    return (w * b).sum(0) / np.sqrt(w.sum(0))


# --- normalization and atlases --------------------------------------------------------------------

def _ants(data, affine):
    """An ANTs image from an array and a nibabel affine (RAS to LPS)."""
    import ants
    A = np.diag([-1, -1, 1, 1]) @ affine
    sp = np.sqrt((A[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(data, np.float32), origin=list(A[:3, 3]), spacing=list(sp),
                           direction=A[:3, :3] / sp)


def template():
    """nilearn's bundled skull-stripped ICBM152 2009a T1 at 2 mm, SPM8's default voxel size."""
    from nilearn.datasets import load_mni152_template
    im = load_mni152_template(resolution=2)
    return np.asarray(im.dataobj, np.float32), im.affine


def prepare_t1(t1, t1_affine):
    """The T1 at 2 mm, corrected for the bias field."""
    import ants
    T1 = ants.resample_image(_ants(t1, t1_affine), (2, 2, 2), False, 0)
    return ants.n4_bias_field_correction(T1, shrink_factor=2)


def normalize(mean, mask, affine, T1, seed):
    """Rigid T1 to mean EPI, then affine and SyN of the T1's brain to the template. Returns functions
    taking arrays from EPI to MNI space and back, and the transform files ANTs wrote.

    ANTs samples the images at random points for its rigid and affine steps, so the result depends on
    `seed`. The seed has to be set for the whole package: ants.registration ignores one it is given."""
    import ants
    ants.config.set_ants_deterministic(True, seed)
    tpl, tA = template()
    fix = _ants(tpl, tA)
    epi, em = _ants(mean, affine), _ants(ndimage.binary_dilation(mask, iterations=1), affine)
    rig = ants.registration(ants.iMath(epi * em, "Normalize"), T1, "Rigid", aff_metric="mattes")
    m = ants.apply_transforms(T1, em, rig["invtransforms"], "nearestNeighbor", whichtoinvert=[True])
    # an affine pass with the EPI's brain mask carries the template's own brain mask to the T1
    aff = ants.registration(fix, T1 * m, "Affine")
    m = ants.apply_transforms(T1, _ants(tpl > 0.05, tA), aff["invtransforms"], "nearestNeighbor", whichtoinvert=[True])
    reg = ants.registration(fix, T1 * ants.iMath(m, "MD", 1), "SyN")
    fwd = reg["fwdtransforms"] + rig["fwdtransforms"]
    # EPI -> T1 is the inverse of the rigid T1 -> EPI transform
    to_mni = lambda x, how="linear": ants.apply_transforms(
        fix, _ants(x, affine), fwd, how, whichtoinvert=[False, False, True]).numpy()
    to_epi = lambda x, how="nearestNeighbor": ants.apply_transforms(
        epi, _ants(x, tA), rig["fwdtransforms"] + reg["invtransforms"], how,
        whichtoinvert=[False, True, False]).numpy()
    return to_mni, to_epi, {f for x in (rig, aff, reg) for f in x["fwdtransforms"] + x["invtransforms"]}


def atlas(name):
    """An atlas bundled with the atlasreader package, on the 2 mm template grid, with its labels."""
    import nibabel as nib
    d = os.path.join(importlib.util.find_spec("atlasreader").submodule_search_locations[0], "data", "atlases")
    im = nib.load(os.path.join(d, f"atlas_{name}.nii.gz"))
    lab = pd.read_csv(os.path.join(d, f"labels_{name}.csv")).set_index("name")["index"]
    tpl, tA = template()
    x = np.asarray(im.dataobj).squeeze()
    ijk = np.indices(tpl.shape).reshape(3, -1)
    M = np.linalg.inv(im.affine) @ tA
    q = np.rint(M[:3, :3] @ ijk + M[:3, 3:4]).astype(int)
    ok = np.all((q >= 0) & (q < np.array(x.shape[:3])[:, None]), 0)
    out = np.zeros(ijk.shape[1], int) - 1
    out[ok] = x[tuple(q[:, ok])]
    return out.reshape(tpl.shape), lab


# --- regions --------------------------------------------------------------------------------------
# The paper names regions and Brodmann areas without an atlas. [assumption] Reading (a) is the AAL
# atlas; reading (b) is the Brodmann labelling of the Talairach atlas, with the areas the paper prints
# (and BA4, BA6 for M1 and premotor cortex). BA6 is split into SMA (within 15 mm of the midline) and
# premotor cortex. In AAL the premotor cortex is the precentral gyrus with the parts of the superior and
# middle frontal gyri behind y = 10 mm, since AAL has no premotor region.

def regions():
    """{reading: {region: {side: mask}}} on the 2 mm template grid."""
    tpl, tA = template()
    ijk = np.indices(tpl.shape)
    X = tA[0, 0] * ijk[0] + tA[0, 3]
    Y = tA[1, 1] * ijk[1] + tA[1, 3]
    a, la = atlas("aal")
    b, lb = atlas("talairach_ba")
    side = {"L": X < 0, "R": X > 0}
    out = {"a": {}, "b": {}}
    A = lambda names, s: np.isin(a, [la[f"{n}_{s}"] for n in names])
    B = lambda ns, s: np.isin(b, [lb[f"Brodmann_area_{n}"] for n in ns]) & side[s]
    aal = {"M1": ["Precentral"], "SMA": ["Supp_Motor_Area"], "IFG": ["Frontal_Inf_Oper"], "IPL": ["Parietal_Inf"],
           "insula": ["Insula"], "SMG": ["SupraMarginal"], "STG": ["Temporal_Sup"], "MTG": ["Temporal_Mid"],
           "visual": ["Calcarine", "Cuneus", "Lingual", "Occipital_Sup", "Occipital_Mid", "Occipital_Inf"],
           "postcentral": ["Postcentral"],
           "cerebellum": [n[:-2] for n in la.index if n.startswith("Cerebelum") and n.endswith("_L")]}
    ba = {"M1": [4], "IFG": [44], "IPL": [40], "insula": [47], "SMG": [2], "STG": [42], "MTG": [37],
          "visual": [19], "postcentral": [3]}
    for s in "LR":
        for k, n in aal.items():
            out["a"].setdefault(k, {})[s] = A(n, s)
        back = A(["Frontal_Sup_2", "Frontal_Mid_2"], s) & (Y <= 10)
        out["a"].setdefault("PMC", {})[s] = A(["Precentral"], s) | back
        for k, n in ba.items():
            out["b"].setdefault(k, {})[s] = B(n, s)
        out["b"].setdefault("PMC", {})[s] = B([6], s) & (np.abs(X) > 15)
        out["b"].setdefault("SMA", {})[s] = B([6], s) & (np.abs(X) <= 15)
        out["b"].setdefault("cerebellum", {})[s] = out["a"]["cerebellum"][s]
    return out


# --- one participant ------------------------------------------------------------------------------

def _box(ijk, half, mask):
    m = np.zeros(mask.shape, bool)
    m[tuple(slice(max(c - h, 0), c + h + 1) for c, h in zip(ijk, half))] = True
    return m & mask


def process_subject(job):
    """The whole fMRI pipeline for one participant. `job` is (subject, {task: block onsets in s after
    volume 0 starts}, {path: file}, [registration seeds]). Returns, for each seed, contrast images in MNI
    space and region series. Everything before the registration is the same for all seeds."""
    import nibabel as nib
    s, onsets, files, seeds = job
    nii = lambda p: nib.Nifti1Image.from_bytes(gzip.decompress(read(files, p)))
    raw, smo, motion, mask, ra, shapes = {}, {}, {}, None, None, {}
    for task, on in onsets.items():                                      # motorloc comes first
        im = nii(bold_path(s, task))
        side = json.loads(read(files, bold_path(s, task).replace(".nii.gz", ".json")))
        d = slice_time_correct(np.asarray(im.dataobj, np.float32), side["SliceTiming"])
        if ra is None:
            affine = im.affine
            mask = brain_mask(d[..., ::10].mean(-1))
            ra = Realigner(d[..., 5], affine)                            # one reference for all runs
        raw[task], smo[task], mean, motion[task] = realign_run(d, im.affine, ra, mask)
        shapes[task] = d.shape
        if task == "motorloc":
            mean_epi = mean
        del d, im
    t1 = nii(f"sub-{s}/anat/sub-{s}_T1w.nii.gz")
    T1 = prepare_t1(np.asarray(t1.dataobj, np.float32), t1.affine)
    vol = lambda x: (lambda v: (v.__setitem__(mask, x), v)[1])(np.zeros(mask.shape, np.float32))

    # first level, one model per run, in percent of the run's grand mean
    X = {k: design(onsets[k], len(smo[k])) for k in smo}
    Y = {k: smo[k] * (100 / smo[k].mean()) for k in smo}
    tmaps, con, var = {}, {}, {}
    for k in smo:
        e, v, df, R = glm([Y[k]], [X[k]])
        tmaps[k] = vol(e / np.sqrt(v))
        if k in ("motorloc", *COND.values()):
            con[k], var[k] = vol(e), vol(v)

    # [paper] GLM on the concatenation of the imagery runs, p < 0.05 FWE, k > 10
    im_runs = [k for k in ("MIpre", *COND.values(), "MIpost") if k in smo]
    e, v, df, R = glm([Y[k] for k in im_runs], [X[k] for k in im_runs])
    tc = vol(e / np.sqrt(v))
    rpv, fw = resels_per_voxel(R, mask)
    u = fwe_height(resel_counts(mask, rpv), df, mask.sum())[0]
    keep = clusters(tc, u, 10)[0]
    concat = {"runs": im_runs, "threshold": u, "df": df, "voxels": int(keep.sum()), "fwhm_vox": fw}
    # not in the paper: the same GLM without one run, so that a region can be tested on a run it was not picked on
    del R
    held = {}
    for k in im_runs:
        rest = [q for q in im_runs if q != k]
        held[k] = vol((lambda e, v, *_: e / np.sqrt(v))(*glm([Y[q] for q in rest], [X[q] for q in rest])))

    return [_in_mni(s, seed, T1, mean_epi, mask, affine, raw, smo, con, var, tmaps, tc, keep, held)
            | {"subject": s, "shapes": shapes, "motion": motion, "concat": concat} for seed in seeds]


def _in_mni(s, seed, T1, mean_epi, mask, affine, raw, smo, con, var, tmaps, tc, keep, held):
    """What depends on the registration: contrast images in MNI space, and the regions and their series."""
    to_mni, to_epi, tmp = normalize(mean_epi, mask, affine, T1, seed)
    out = {"seed": seed, "con": {k: to_mni(x) for k, x in con.items()}, "var": {k: to_mni(x) for k, x in var.items()},
           "roi": {}, "runs": {}, "mask": to_mni(mask.astype(np.float32)) > 0.5, "epi": to_mni(mean_epi)}
    # regions in the participant's space
    reg = regions()["a"]
    back = lambda m: (to_epi(m.astype(np.float32)) > 0.5) & mask
    pre, post = back(reg["M1"]["L"]), back(reg["postcentral"]["L"])
    motor = pre | back(reg["PMC"]["L"]) | back(reg["SMA"]["L"])
    tpl, tA = template()
    grid = np.indices(tpl.shape).astype(np.float32)
    mni = np.stack([to_epi(tA[a, a] * grid[a] + tA[a, 3], "linear") for a in range(3)], -1)
    series = {}
    peak = lambda t, area: np.unravel_index(np.argmax(np.where(area, t, -np.inf)), t.shape)
    for name, area in {"pre": pre, "prepost": pre | post}.items():        # laterality ROI, 9 x 9 x 3 [paper]
        p = peak(tmaps["motorloc"], area)
        q_grid = (mask.shape[0] - 1 - p[0], p[1], p[2])
        want = mni[p] * [-1, 1, 1]
        dist = np.where(mask, ((mni - want) ** 2).sum(-1), np.inf)
        q_anat = np.unravel_index(np.argmin(dist), mask.shape)
        series[f"lat-left-{name}"] = _box(p, (4, 4, 1), mask)
        series[f"lat-right-grid-{name}"] = _box(q_grid, (4, 4, 1), mask)
        series[f"lat-right-anat-{name}"] = _box(q_anat, (4, 4, 1), mask)
        out["roi"][f"lat-{name}"] = {"t": float(tmaps["motorloc"][p]), "left": mni[p].round(1).tolist(),
                                     "right_grid": mni[q_grid].round(1).tolist(),
                                     "right_anat": mni[q_anat].round(1).tolist()}
    for name, area in {"pre": pre, "motor": motor}.items():               # post-hoc ROI, 3 x 3 x 3 [paper]
        p = peak(tc, area)
        series[f"post-{name}"] = _box(p, (1, 1, 1), mask)
        out["roi"][f"post-{name}"] = {"t": float(tc[p]), "above": bool(keep[p]), "mni": mni[p].round(1).tolist()}
    for k, m in series.items():
        sel = m[mask]
        out["roi"].setdefault("size", {})[k] = int(sel.sum())
        for task in raw:
            out["runs"][k, "raw", task] = raw[task][:, sel].mean(1)
            out["runs"][k, "smooth", task] = smo[task][:, sel].mean(1)
    out["boxes"] = {k: to_mni(series[k].astype(np.float32), "nearestNeighbor") > 0.5
                    for k in ("lat-left-pre", "lat-right-grid-pre", "post-pre")}
    for task, t in held.items():                      # the post-hoc box picked without the run it is read from
        sel = _box(peak(t, pre), (1, 1, 1), mask)[mask]
        out["runs"]["post-held", "raw", task] = raw[task][:, sel].mean(1)
    # not in the paper: the post-hoc box picked without the EEG-NF run, as it has to be for xp102, whose image of that run is missing
    p = peak(held.get("eegNF", tc), pre)
    sel = _box(p, (1, 1, 1), mask)[mask]
    out["roi"]["post-without-A"] = {"mni": mni[p].round(1).tolist()}
    for task in raw:
        out["runs"]["post-without-A", "raw", task] = raw[task][:, sel].mean(1)
    for task in raw:
        out["runs"]["brain", "raw", task] = raw[task].mean(1)
    for f in tmp:
        if os.path.exists(f):
            os.remove(f)
    return out


# --- fMRI measures from the region series -----------------------------------------------------------

def block_start(onset):
    """First volume whose middle falls in a block that starts at `onset`."""
    return int(np.ceil((onset - TR / 2) / TR - 1e-9))


def laterality(left, right, onsets, avg3=False):
    """[paper] Bleft(v)/mean Bleft(previous rest) - Bright(v)/mean Bright(previous rest), with the rest
    mean over the last six volumes of the previous rest block, averaged over the last six of the ten
    volumes of each task block, then over blocks. In percent. Returns (index, left term, right term)."""
    out = []
    for on in onsets:
        v0 = block_start(on)
        v = np.arange(v0 + 4, v0 + 10)
        rest = np.arange(max(v0 - 6, 0), v0)
        if v[-1] >= len(left):
            continue
        v = np.concatenate([v, v - 1, v - 2]) if avg3 else v        # mean over the current and two previous
        out.append([100 * (x[v].mean() / x[rest].mean() - 1) for x in (left, right)])
    l, r = np.mean(out, 0)
    return l - r, l, r


def psc(x, onsets, cutoff=100.0):
    """[paper] High-pass filtered (100 s), (B - m)/m with m the mean over the run, averaged over the
    last six volumes of each task block, then over blocks. In percent."""
    n = len(x)
    k = int(np.floor(2 * n * TR / cutoff))                            # SPM's discrete cosine set
    C = np.array([np.cos(np.pi * (2 * np.arange(n) + 1) * j / (2 * n)) for j in range(1, k + 1)]).T
    y = x - C @ (np.linalg.pinv(C) @ (x - x.mean()))
    y = 100 * (y / y.mean() - 1)
    b = [y[block_start(o) + 4:block_start(o) + 10].mean() for o in onsets if block_start(o) + 10 <= n]
    return float(np.mean(b))


# --- tests ------------------------------------------------------------------------------------------

def one_sample(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    t, p = stats.ttest_1samp(x, 0)
    return {"mean": x.mean(), "sd": x.std(ddof=1), "n": len(x), "t": float(t), "p": float(p)}


def paired(x, y):
    return one_sample(np.asarray(x, float) - np.asarray(y, float))


def rm_anova(M):
    """One-way repeated measures ANOVA of a participants x conditions table, complete rows only."""
    M = np.asarray(M, float)
    M = M[np.isfinite(M).all(1)]
    n, k = M.shape
    g = M.mean()
    c = n * ((M.mean(0) - g) ** 2).sum()
    e = ((M - M.mean(0) - M.mean(1, keepdims=True) + g) ** 2).sum()
    F = (c / (k - 1)) / (e / ((k - 1) * (n - 1)))
    return {"F": F, "df": (k - 1, (k - 1) * (n - 1)), "p": stats.f.sf(F, k - 1, (k - 1) * (n - 1)), "n": n}


def zscore_rows(df):
    return df.sub(df.mean(1), axis=0).div(df.std(1, ddof=1), axis=0)


# --- EEG --------------------------------------------------------------------------------------------

FS = 200
CSP_CHANNELS = "C3 C4 FC1 FC2 CP1 CP2 FC5 FC6 CP5 CP6 C1 C2 FC3 FC4 CP3 CP4 C5 C6".split()     # [paper]


def load_eeg(files, s, task):
    """The authors' corrected EEG (channels x samples, microvolt), channel names and the block onsets in
    samples. The file starts at the first rest marker; task blocks start at the S 2 markers."""
    base = f"derivatives/sub-{s}/eeg_pp/sub-{s}_task-{task}_eeg_pp"
    hdr = read(files, base + ".vhdr").decode("utf8", "replace")
    names = re.findall(r"^Ch\d+=([^,\r\n]+),[^,]*,[^,]*,\S*V", hdr, re.M)
    d = np.frombuffer(read(files, base + ".dat"), "<f4").reshape(-1, len(names)).T
    m = markers(read(files, base + ".vmrk"))
    return d, names, np.array([p for t, x, p in m if re.fullmatch(r"S +2", x)])


def bandpass(x, lo=8.0, hi=30.0):
    """[paper] 8 to 30 Hz zero-phase Butterworth, 48 dB slope: order 4 run forwards and backwards."""
    return signal.sosfiltfilt(signal.butter(4, [lo, hi], "bandpass", fs=FS, output="sos"), x, axis=-1)


def band_power(x, lo=8.0, hi=12.0):
    """Mean periodogram power from 8 to 12 Hz along the last axis."""
    f, p = signal.periodogram(x, FS, axis=-1)
    return p[..., (f >= lo) & (f <= hi)].mean(-1)


def segments(x, onsets, first, last, win=1.0, step=1.0):
    """Windows of `win` s inside [first, last] s of each block: blocks x windows x channels x samples.
    Windows outside the recording are NaN and fail every amplitude limit (the blocks last a little over
    20 s, so the last second or two of the last block is cut in some files)."""
    starts = np.arange(first, last - win + 1e-9, step)
    n = int(win * FS)
    out = np.full((len(onsets), len(starts), len(x), n), np.nan)
    for i, o in enumerate(onsets):
        for j, a in enumerate(starts):
            k = int(o + a * FS)
            if 0 <= k and k + n <= x.shape[1]:
                out[i, j] = x[:, k:k + n]
    return out


DERIVATION = {"pair": (("FC1", "CP1"), ("FC2", "CP2")), "side": (("C3", "Cz"), ("C4", "Cz")), "mono": (("C1",), ("C2",))}


def eeg_laterality(d, names, onsets, derivation="pair", win=1.0, limit=100.0):
    """[paper] eeg_lat(t) = (nL - nR)/(nL + nR), nL = mean Lbp(previous rest)/Lbp(t), rest without its
    first and last second, task from its first to its nineteenth second, averaged over segments, then
    over blocks. A segment is dropped when either derivation exceeds `limit` microvolt peak to peak.
    Returns the index and the fraction of segments dropped."""
    f = {c: bandpass(d[names.index(c)].astype(float)) for pair in DERIVATION[derivation] for c in pair}
    x = np.stack([f[p[0]] - (f[p[1]] if len(p) == 2 else 0) for p in DERIVATION[derivation]])
    step = 1.0 if win == 1 else 0.25                       # online the 2 s window moved every 125 or 250 ms
    task = segments(x, onsets, 1, 19, win, step)
    rest = segments(x, np.maximum(onsets - 20 * FS, 0), 1, 19, win, step)
    out, bad = [], []
    for t, r in zip(task, rest):
        gt = np.ptp(t, -1).max(-1) <= limit
        gr = np.ptp(r, -1).max(-1) <= limit
        bad += [1 - gt.mean(), 1 - gr.mean()]
        if gt.sum() == 0 or gr.sum() == 0:
            continue
        n = band_power(r)[gr].mean(0) / band_power(t)[gt]
        out.append(((n[:, 0] - n[:, 1]) / (n[:, 0] + n[:, 1])).mean())
    return (np.mean(out) if out else np.nan), float(np.mean(bad))


def csp_erd(runs, band=(8, 12), win=1.0, limit=100.0, trace=False):
    """[paper] The post-hoc EEG measure of one participant. `runs` is {task: (data, names, onsets)}. CSP
    filters from the rest and task blocks of all runs together, choice of filter by the eigenvalue rule,
    8 to 12 Hz periodogram power, and the change from the mean over the run's rest blocks, positive for
    a desynchronization with the first filter and for a synchronization with the second."""
    seg, cov = {}, {"rest": [], "task": []}
    dropped = []
    for k, (d, names, on) in runs.items():
        raw = d[[names.index(c) for c in CSP_CHANNELS]].astype(float)
        x = bandpass(raw)
        y = bandpass(raw, *band) if band != (8, 30) else x
        for kind, o in (("rest", on - 20 * FS), ("task", on)):
            s = segments(x, np.maximum(o, 0), 0, 20)
            good = np.ptp(s, -1).max(-1) <= limit
            dropped.append(1 - good.mean())
            c = segments(y, np.maximum(o, 0), 0, 20)[good]
            C = c @ c.transpose(0, 2, 1) / c.shape[-1]
            cov[kind].append(C / np.trace(C, axis1=1, axis2=2)[:, None, None] if trace else C)
            if win == 1:
                seg[k, kind] = (s, good)
            else:
                s2 = segments(x, np.maximum(o, 0), 0, 20, win, 0.25)
                seg[k, kind] = (s2, np.ptp(s2, -1).max(-1) <= limit)
    Cr, Ct = (np.concatenate(cov[k]).mean(0) for k in ("rest", "task"))
    lam, W = linalg.eigh(Cr, Ct)                                       # ratios of rest to task variance
    first = lam[-1] > 1 / lam[0]
    w = W[:, -1] if first else W[:, 0]
    out = {}
    for k in runs:
        p, g = {}, {}
        for kind in ("rest", "task"):
            s, g[kind] = seg[k, kind]
            p[kind] = band_power(np.einsum("c,bwcn->bwn", w, s))
        REST = p["rest"][g["rest"]].mean()
        q = (REST - p["task"]) / REST * (1 if first else -1)
        a = np.arange(q.shape[1]) * (1.0 if win == 1 else 0.25)
        inside = (a >= 1) & (a + win <= 19)
        b = [q[i, inside & g["task"][i]].mean() for i in range(len(q)) if (inside & g["task"][i]).any()]
        out[k] = float(np.mean(b)) if b else np.nan
    return out, {"filter": "rest>NF" if first else "NF>rest", "lambda_max": lam[-1], "1/lambda_min": 1 / lam[0],
                 "dropped": float(np.mean(dropped)), "weights": w}


def load_mat73(blob, field):
    """One numeric field of a stored score file (MATLAB 7.3)."""
    import h5py
    with h5py.File(io.BytesIO(blob)) as h:
        g = [k for k in h if not k.startswith("#")][0]
        return h[f"{g}/{field}"][()]


# --- group maps -------------------------------------------------------------------------------------

def group_map(R, task, exclude, model="t", coarse=False, only=None):
    """Second-level TASK > REST map. `model` is "t" (one-sample t-test on the contrast images), "mfx"
    (mixed effects with the first-level variances) or "ffx" (fixed effects, outside the paper's
    description, for scale). `coarse` averages pairs of slices, giving the acquired 2 x 2 x 4 mm. Returns
    maps of the voxels that survive at voxel level (k > 10) and at cluster level (p < 0.001 uncorrected,
    SPM's usual height, then cluster p < 0.05 FWE)."""
    S = [s for s in R if s != exclude and task in R[s]["con"] and (only is None or s in only)]
    half = (lambda x: x[:, :, :x.shape[2] // 2 * 2].reshape(*x.shape[:2], -1, 2).mean(-1)) if coarse else (lambda x: x)
    tpl = template()[0]
    m = np.all([half(R[s]["mask"].astype(float)) == 1 for s in S], 0) & (half(tpl) > 0.05)
    b = np.array([half(R[s]["con"][task])[m] for s in S])
    v = np.array([np.maximum(half(R[s]["var"][task])[m], 1e-6) for s in S])
    n, df = len(S), len(S) - 1
    r = b - b.mean(0)
    rpv, fw = resels_per_voxel(r / np.sqrt((r ** 2).sum(0)), m)
    rc = resel_counts(m, rpv)
    if model == "t":
        t = b.mean(0) / b.std(0, ddof=1) * np.sqrt(n)
    elif model == "mfx":
        t = mixed_effects_t(b, v)
    else:
        t, df = b.sum(0) / np.sqrt(v.sum(0)), 150 * n
    T = np.zeros(m.shape)
    T[m] = t
    u, rft = fwe_height(rc, df, m.sum())
    keep, sizes, _, _ = clusters(T, u, 10)
    h = stats.t.isf(0.001, df)
    _, _, lab, size = clusters(T, h, 0)
    cp = [cluster_p(k, rc, df, h, rpv) for k in size[1:]]
    good = np.array([False] + [p < 0.05 for p in cp])
    unc, usizes, _, _ = clusters(T, h, 10)
    return {"n": n, "t": T, "mask": m, "u": u, "rft": rft, "fwhm": fw, "max": float(t.max()), "above": int((T > u).sum()),
            "voxel": keep, "voxel_n": len(sizes), "cluster": good[lab], "cluster_n": int(good.sum()),
            "unc": unc, "unc_n": len(usizes), "labels": lab, "sizes": size[1:], "cluster_p": np.array(cp)}


# --- a reference for the CSP measure ------------------------------------------------------------------

def csp_blocks(runs, limit=100.0):
    """Mean 8 to 12 Hz covariance of every rest and task block: {run: (blocks x 2 x 18 x 18)}."""
    out = {}
    for k, (d, names, on) in runs.items():
        raw = d[[names.index(c) for c in CSP_CHANNELS]].astype(float)
        x, y = bandpass(raw), bandpass(raw, 8, 12)
        both = []
        for o in (np.maximum(on - 20 * FS, 0), on):
            good = np.ptp(segments(x, o, 0, 20), -1).max(-1) <= limit
            c = segments(y, o, 0, 20)
            both.append([(lambda z: (z @ z.transpose(0, 2, 1)).mean(0) / FS)(c[i][good[i]]) if good[i].any()
                         else np.full((18, 18), np.nan) for i in range(len(o))])
        C = np.array(both).transpose(1, 0, 2, 3)
        out[k] = C[np.isfinite(C).all((1, 2, 3))]
    return out


def csp_from_blocks(B, rng=None, held_out=False):
    """The post-hoc measure from block covariances. With `rng`, rest and task are swapped at random within
    each pair of neighbouring blocks first, which leaves no true difference between them. With `held_out`,
    which is not in the paper, each run is measured with the filter computed on the other runs only."""
    if rng is not None:
        B = {k: np.where(rng.random(len(C))[:, None, None, None] < 0.5, C, C[:, ::-1]) for k, C in B.items()}
    out = {}
    for k, C in B.items():
        A = np.concatenate([x for q, x in B.items() if not (held_out and q == k)]).mean(0)
        lam, W = linalg.eigh(A[0], A[1])
        first = lam[-1] > 1 / lam[0]
        w = W[:, -1] if first else W[:, 0]
        p = np.einsum("i,bkij,j->bk", w, C, w)
        out[k] = float((p[:, 0].mean() - p[:, 1].mean()) / p[:, 0].mean() * (1 if first else -1))
    return out
