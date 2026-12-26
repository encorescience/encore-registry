"""Loading, preprocessing, group ICA, network correlations, seed analysis and block-design GLM for
the bat fMRI of OpenNeuro ds005233.

Washington et al. (2024), PNAS, doi:10.1073/pnas.2306029121. Files are streamed into memory from the
pinned snapshot; nothing is written to disk except the small temporary transforms ANTs makes.

Units. The files' headers scale lengths by ten (an EPI voxel of 0.469 x 0.469 x 1.1 mm is written as
4.69 x 4.69 x 11 mm), and the paper's coordinates (Figure 4 legend) use the same scale. "smm" below
is a scaled millimetre, 0.1 mm of tissue. All coordinates are in smm in the authors' template space.

Where the method comes from (letters as in the header of claims/washington-2024.yaml):

- P, preprocessing (Methods, Preprocessing and Registration): first five volumes removed; two-pass
  rigid realignment, to the first image and then to the mean; normalization to the study template;
  0.8 mm (8 smm) FWHM Gaussian smoothing. The realignment is written here (least squares, as SPM's),
  since SPM needs MATLAB.
  Assumption: the study template is not in the dataset, so the nonlinear step to it cannot be made. Its
  space is there: the noise runs were deposited on its 2 smm grid with its brain mask, and the rest runs'
  headers put them in the same space. The main analysis, `norm="N1"`, places each rest run by its header
  alone, the state in which the authors deposited their normalized noise runs. The variant, `norm="N2"`,
  adds a nonlinear step to the group mean EPI in that space (ANTs SyN, a diffeomorphic registration like
  the paper's geodesic shooting). A mean EPI with 1.1 mm slices is a poor target for such a step.
- I, networks (same section): spatial group ICA, Infomax, 15 components, GIFT's defaults. The defaults
  of GIFT written here are from its manual and code: removal of the mean at each time point, 23
  (1.5 x 15) and then 15 principal components with whitening, runica's Infomax settings, GICA3 back
  reconstruction, Z scaling. The mask is GIFT's default (voxels above the mean of the volume in every
  bat), inside the authors' brain mask.
- Labels by reading I-b: `EXPECTED_PEAKS`, from the Figure 4 legend, the Figure S26 legend and the
  slices of Figures S1 to S15. Assumption: a label is "found" by the rule in `found`.
- Detrending of time courses (same section): mean, slope, sines and cosines of period pi, 2 pi, 4 pi
  "over the full time course", as GIFT's detrend option 3.
- F, correlations: Pearson, Fisher Z, two-sided one-sample t test over bats, Benjamini-Hochberg at 0.05.
- S, seed analysis: spheres of 4 mm diameter (Results, paragraph 6; Figure S23 legend). Assumption: 4 mm
  in the units of the files' headers and the paper's coordinates, 0.4 mm of tissue. 4 mm of tissue is run
  as well. The cochlear nucleus is placed at the strongest response to the noise in the ventrolateral
  brainstem of each side.
- G, block design (Figure 4 legend; Methods, Stimuli): SPM12 defaults for what is not given
  (canonical HRF, 128 s high-pass, AR(1)). Assumption: the first noise block starts after 16 s of silence
  (`timing_fit`); starts at 0 and 32 s are run as well.
"""
from __future__ import annotations

import os
import tempfile
import time
import zlib
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")

import nibabel as nib
import numpy as np
import requests
from scipy import stats
from scipy.ndimage import gaussian_filter, map_coordinates, spline_filter

DATASET, TAG = "ds005233", "1.0.2"
API = "https://openneuro.org/crn/graphql"
SHAPE = (81, 101, 71)
AFF = np.array([[2, 0, 0, -80], [0, 2, 0, -130], [0, 0, 2, -60], [0, 0, 0, 1.0]])
# README of the dataset: the paper's bat number -> the subject
BAT_TO_SUB = {1: 2, 2: 6, 3: 9, 4: 10, 5: 11, 6: 12, 7: 13, 8: 14, 9: 1}
SUB_TO_BAT = {s: b for b, s in BAT_TO_SUB.items()}
REST_BATS = [1, 2, 3, 5, 6, 7, 8, 9]
NOISE_BATS = [1, 2, 4, 5, 6, 8]
N_DROP = 5
FWHM = 8.0      # smm
NCOMP, NPC1 = 15, 23

NETWORKS = ["ACC", "PCC-RSC-IC-Hpc", "MidCC-Amy", "BG", "Cb-IC-LL", "IC-SC", "PCC-PPC-RAC", "SC-CG-Hpc",
            "LAPC", "Te-OC-IC", "L-Hpc-MGB", "BG-Hpc-LAC", "RAPC", "MGB-Dien", "CG-CN-LL"]
# smm. "legend": printed in the Figure 4 or S26 legend. "slices": read from the slices of Figures S1 to
# S15 by scaling them to the printed peaks; good to about 10 smm (1 mm).
EXPECTED_PEAKS = {
    "ACC": ((0, -12, 41), "slices"), "PCC-RSC-IC-Hpc": ((0, -49, 35), "slices"),
    "MidCC-Amy": ((0, -28, 50), "slices"), "BG": ((22, -3, 25), "slices"),
    "Cb-IC-LL": ((30, -60, 5), "slices"), "IC-SC": ((-34, -62, 33), "legend"),
    "PCC-PPC-RAC": ((24, -41, 44), "legend"), "SC-CG-Hpc": ((8, -33, 18), "slices"),
    "LAPC": ((-28, -18, 43), "legend"), "Te-OC-IC": ((31, -66, 19), "slices"),
    "L-Hpc-MGB": ((-37, -52, -5), "slices"), "BG-Hpc-LAC": ((-43, -37, 18), "legend"),
    "RAPC": ((28, -22, 44), "legend"), "MGB-Dien": ((17, -38, -6), "slices"),
    "CG-CN-LL": ((0, -72, 18), "slices"),
}
BILATERAL = {"BG"}    # two peaks of near equal height in Figure S4: either side may hold the maximum


def seed_for(claim, extra=0):
    return zlib.crc32(f"washington-2024/{claim}".encode()) + extra


# ---------------------------------------------------------------- files
def list_files(tag=TAG):
    q = ('{ snapshot(datasetId:"%s", tag:"%s") { files(recursive:true) '
         "{ filename size annexed id urls } } }" % (DATASET, tag))
    r = requests.post(API, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def rest_path(bat):
    s = BAT_TO_SUB[bat]
    return f"sub-{s}/ses-1/func/sub-{s}_ses-1_task-restingstate_run-1_bold.nii"


def noise_path(bat):
    s = BAT_TO_SUB[bat]
    return f"sub-{s}/ses-1/func/sub-{s}_ses-1_task-ultrasonicnoise_run-1_bold.nii"


def _get(url, headers=None, tries=5):
    for i in range(tries):
        try:
            r = requests.get(url, headers=headers, timeout=300)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if i == tries - 1:
                raise
            time.sleep(3 * (i + 1))


def load_nifti(url):
    return nib.Nifti1Image.from_bytes(_get(url))


def noise_chunks(url, n_vols, step=68):
    """The noise series in blocks of volumes (int16, slope 1, 352-byte header), read by range request."""
    vs = int(np.prod(SHAPE)) * 2
    for i in range(0, n_vols, step):
        j = min(i + step, n_vols)
        b = _get(url, {"Range": f"bytes={352 + i * vs}-{352 + j * vs - 1}"})
        yield i, np.frombuffer(b, "<i2").reshape(SHAPE + (j - i,), order="F")


# ---------------------------------------------------------------- geometry
def grid_world():
    g = np.stack(np.meshgrid(*[np.arange(n) for n in SHAPE], indexing="ij"), 0).reshape(3, -1)
    return AFF @ np.r_[g, np.ones((1, g.shape[1]))]


def to_vox(xyz):
    return (np.asarray(xyz, float) - AFF[:3, 3]) / 2


def _rigid(p):
    (cx, cy, cz), (sx, sy, sz) = np.cos(p[3:]), np.sin(p[3:])
    rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    m = np.eye(4)
    m[:3, :3], m[:3, 3] = rx @ ry @ rz, p[:3]
    return m


def realign(data, aff, ref):
    """Rigid motion of every volume to `ref` by least squares (Gauss-Newton with an intensity scale)."""
    zoom = np.sqrt((aff[:3, :3] ** 2).sum(0))
    sm = lambda v: gaussian_filter(np.asarray(v, "f8"), [4 / z for z in zoom])
    ref = sm(ref)
    g = np.stack(np.meshgrid(*[np.arange(n) for n in ref.shape], indexing="ij"), -1).reshape(-1, 3)
    keep = (ref.ravel() > 0.25 * np.percentile(ref, 99)) & (g[:, 2] > 0) & (g[:, 2] < ref.shape[2] - 1)
    w = aff @ np.c_[g[keep], np.ones(keep.sum())].T
    c = np.eye(4)
    c[:3, 3] = w[:3].mean(1)
    ci, ai = np.linalg.inv(c), np.linalg.inv(aff)
    samp = lambda f, p: map_coordinates(f, (ai @ c @ _rigid(p) @ ci @ w)[:3], order=3, prefilter=False,
                                        mode="nearest")
    rf = spline_filter(ref, 3)
    eps = np.array([0.1] * 3 + [0.002] * 3)
    jac = np.stack([(samp(rf, e) - samp(rf, -e)) / (2 * x) for x, e in zip(eps, np.diag(eps))], 1)
    inv = np.linalg.pinv(np.c_[jac, samp(rf, np.zeros(6))])
    out, p = np.zeros((data.shape[-1], 6)), np.zeros(6)
    for t in range(data.shape[-1]):
        f = spline_filter(sm(data[..., t]), 3)
        for _ in range(12):
            d = inv @ samp(f, p)
            d = d[:6] / d[6]
            p = p - d
            if np.abs(d[:3]).max() < 0.005 and np.abs(d[3:]).max() < 1e-4:
                break
        out[t] = p
    return [c @ _rigid(p) @ ci for p in out], out


def _native_world(shape, aff):
    g = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij"), 0).reshape(3, -1)
    return aff @ np.r_[g, np.ones((1, g.shape[1]))]


def realigned_mean(x, aff, mats):
    w, ai = _native_world(x.shape[:3], aff), np.linalg.inv(aff)
    return np.mean([map_coordinates(x[..., t], (ai @ m @ w)[:3], order=1, mode="nearest")
                    for t, m in enumerate(mats)], 0).reshape(x.shape[:3])


# ---------------------------------------------------------------- nonlinear normalization
def _ants(a):
    import ants
    return ants.from_numpy(np.asarray(a, "f4"), origin=[0, 0, 0], spacing=[2, 2, 2])


def _register(args):
    """Displacement of one mean EPI to the group mean, as the source world coordinate of each grid voxel."""
    import ants
    ants.config.set_ants_deterministic(True, 1)     # one thread and a fixed seed; registration() ignores random_seed
    mov, cov, fix, fcov, kind = args
    tmp = tempfile.mkdtemp(dir=os.environ.get("TMPDIR"))
    kw = {} if kind == "Affine" else dict(syn_metric="CC", syn_sampling=3, reg_iterations=(40, 20, 0),
                                          flow_sigma=3, total_sigma=0.5, grad_step=0.1)
    r = ants.registration(_ants(fix), _ants(mov), kind, mask=_ants(fcov), moving_mask=_ants(cov),
                          mask_all_stages=True, outprefix=tmp + "/r", **kw)
    idx = grid_world()[:3].reshape(3, *SHAPE)
    w = np.stack([ants.apply_transforms(_ants(fix), _ants(idx[i] + 500), r["fwdtransforms"],
                                        interpolator="linear", defaultvalue=0).numpy() - 500 for i in range(3)])
    w[:, (w < -300).any(0)] = np.nan
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)
    return w.astype("f4")


def warp_image(img, w, order=1):
    v = (w.reshape(3, -1) - AFF[:3, 3:]) / 2
    v = np.where(np.isfinite(v), v, -99)
    return map_coordinates(np.asarray(img, "f8"), v, order=order, mode="constant", cval=0).reshape(SHAPE)


def group_normalize(means, covs, brain, workers=4):
    """Groupwise affine, then two rounds of SyN, of mean EPIs in template space. The mean displacement over
    images is removed at each round, so that the group stays where the authors' alignment put it."""
    idx = grid_world()[:3].reshape(3, *SHAPE)
    keys = list(means)
    img = {k: means[k] / np.percentile(means[k][brain & covs[k]], 90) for k in keys}
    warps = {k: idx.astype("f4") for k in keys}

    def average(ws):
        num, den = np.zeros(SHAPE), np.zeros(SHAPE)
        for k in keys:
            c = warp_image(covs[k].astype("f4"), ws[k]) > 0.99
            num += np.where(c, warp_image(img[k], ws[k]), 0)
            den += c
        return np.where(den > 0, num / np.maximum(den, 1), 0), (den >= 0.7 * len(keys)) & brain

    fix, fcov = average(warps)
    for kind in ("Affine", "SyN", "SyN"):
        jobs = [(img[k], covs[k].astype("f4"), fix, fcov.astype("f4"), kind) for k in keys]
        with ProcessPoolExecutor(workers) as p:
            res = list(p.map(_register, jobs))
        shift = np.nanmean([[np.nanmean(w[i][fcov] - idx[i][fcov]) for i in range(3)] for w in res], 0)
        warps = {k: w - shift[:, None, None, None].astype("f4") for k, w in zip(keys, res)}
        fix, fcov = average(warps)
    return warps, fix, fcov


def resample_series(x, aff, mats, warp, box, smooth=True):
    """Volumes on the template grid in one interpolation (cubic), smoothed, inside the bounding box."""
    w = np.r_[warp[(slice(None),) + box].reshape(3, -1), np.ones((1, int(np.prod([b.stop - b.start for b in box]))))]
    w = np.where(np.isfinite(w), w, -9999)
    ai, shape = np.linalg.inv(aff), tuple(b.stop - b.start for b in box)
    out = np.zeros(shape + (x.shape[-1],), "f4")
    for t, m in enumerate(mats):
        v = map_coordinates(spline_filter(x[..., t].astype("f8"), 3), (ai @ m @ w)[:3], order=3, prefilter=False,
                            mode="constant", cval=0).reshape(shape)
        out[..., t] = gaussian_filter(v, FWHM / 2.3548 / 2) if smooth else v
    return out


# ---------------------------------------------------------------- group ICA (GIFT's defaults)
def bounding_box(mask, pad=8):
    lo = [max(0, int(np.where(mask.any(tuple(j for j in range(3) if j != i)))[0].min()) - pad) for i in range(3)]
    hi = [min(SHAPE[i], int(np.where(mask.any(tuple(j for j in range(3) if j != i)))[0].max()) + 1 + pad)
          for i in range(3)]
    return tuple(slice(a, b) for a, b in zip(lo, hi))


def reduce_subject(y, n=NPC1):
    """y: voxels x time. GIFT step 1: mean of every image removed, PCA to n whitened components."""
    y = (y - y.mean(0)).astype("f8")
    val, vec = np.linalg.eigh(y.T @ y / (y.shape[0] - 1))
    val, vec = val[::-1][:n], vec[:, ::-1][:, :n]
    return (y @ vec / np.sqrt(val)).astype("f8"), vec * np.sqrt(val)      # whitened (V x n), dewhitening (T x n)


def infomax(x, rng, max_steps=512, stop=1e-6):
    """runica's logistic Infomax with bias and sphering (GIFT's default settings). x: comps x voxels."""
    n, nv = x.shape
    x = x - x.mean(1, keepdims=True)
    val, vec = np.linalg.eigh(np.cov(x))
    sph = 2 * vec @ np.diag(val ** -0.5) @ vec.T
    x = sph @ x
    block = int(np.floor(np.sqrt(nv / 3)))
    lrate = 0.015 / np.log(n)
    w, bias, old, olddelta, oldchange = np.eye(n), np.zeros((n, 1)), np.eye(n), None, 0.0
    step, eye = 0, np.eye(n)
    starts = np.arange(0, nv - block, block)
    while step < max_steps:
        perm = rng.permutation(nv)
        xp, blow = x[:, perm], False
        for s in starts:
            u = w @ xp[:, s:s + block] + bias
            y = 1 / (1 + np.exp(-u))
            w = w + lrate * (block * eye + (1 - 2 * y) @ u.T) @ w
            bias = bias + lrate * (1 - 2 * y).sum(1, keepdims=True)
            if np.abs(w).max() > 1e8 or not np.isfinite(w).all():
                blow = True
                break
        if blow:
            w, bias, old, olddelta, step, lrate = np.eye(n), np.zeros((n, 1)), np.eye(n), None, 0, lrate * 0.9
            if lrate < 1e-10:
                raise RuntimeError("Infomax did not converge")
            continue
        delta = (w - old).ravel()
        change, old = delta @ delta, w.copy()
        step += 1
        if step > 2:
            ang = np.degrees(np.arccos(np.clip(delta @ olddelta / np.sqrt(change * oldchange), -1, 1)))
            if ang > 60:
                lrate, olddelta, oldchange = lrate * 0.9, delta, change
        if step <= 2:
            olddelta, oldchange = delta, change
        if step > 2 and change < stop:
            break
    return w @ sph, step, change


def group_ica(reduced, seed, ncomp=NCOMP):
    """Spatial group ICA of whitened subject data [(V x n, T x n), ...]. Returns subject z maps
    (bats x comps x voxels), subject time courses (bats x time x comps), and the group mean of the z maps."""
    x = np.concatenate([r[0] for r in reduced], 1)
    val, vec = np.linalg.eigh(x.T @ x / (x.shape[0] - 1))
    val, vec = val[::-1][:ncomp], vec[:, ::-1][:, :ncomp]
    xg = (x @ vec / np.sqrt(val)).T
    unmix, steps, change = infomax(xg, np.random.default_rng(seed))
    mix = np.linalg.pinv(unmix)
    s = unmix @ xg
    sign = np.sign(stats.skew(s, axis=1))
    mix, s = mix * sign, s * sign[:, None]
    dew, n1 = vec * np.sqrt(val), reduced[0][0].shape[1]
    maps, tcs = [], []
    for i, (xi, di) in enumerate(reduced):
        ai = dew[i * n1:(i + 1) * n1] @ mix            # GIFT's "GICA" back reconstruction
        si = np.linalg.pinv(ai) @ xi.T
        maps.append((si - si.mean(1, keepdims=True)) / si.std(1, keepdims=True))
        tcs.append(di @ ai)
    maps = np.array(maps, "f4")
    return dict(maps=maps, tcs=np.array(tcs), mean=maps.mean(0), group=s, steps=steps, change=change)


def detrend3(tc):
    """GIFT's detrend option 3: mean, slope, sines and cosines of period pi, 2 pi and 4 pi over the run,
    where the run spans 2 pi (two cycles, one cycle and half a cycle)."""
    n = len(tc)
    t = np.linspace(-1, 1, n)
    ph = np.linspace(0, 2 * np.pi, n)
    d = np.c_[np.ones(n), t, *[f(k * ph) for k in (2, 1, 0.5) for f in (np.sin, np.cos)]]
    return tc - d @ np.linalg.lstsq(d, tc, rcond=None)[0]


def fnc(tcs):
    """Fisher z of the correlations between component time courses: bats x comps x comps."""
    out = []
    for tc in tcs:
        r = np.corrcoef(detrend3(tc).T)
        np.fill_diagonal(r, 0)
        out.append(np.arctanh(r))
    return np.array(out)


def bh(p, q=0.05):
    p = np.asarray(p)
    o = np.argsort(p)
    ok = p[o] <= q * np.arange(1, len(p) + 1) / len(p)
    k = np.where(ok)[0].max() + 1 if ok.any() else 0
    out = np.zeros(len(p), bool)
    out[o[:k]] = True
    return out


# ---------------------------------------------------------------- labels, reading I-b
def assign_labels(zmaps, mask_xyz, rule="peak"):
    """One to one assignment of components to the 15 labels.
    rule "peak": least total distance (capped at 40 smm) from a component's peak to the paper's peak.
    rule "value": greatest total of the component's mean value within 6 smm of the paper's peak.
    Returns, per network, the component, the distance of its peak and its value at the paper's peak."""
    from scipy.optimize import linear_sum_assignment
    nc = len(zmaps)
    dist, val = np.zeros((len(NETWORKS), nc)), np.zeros((len(NETWORKS), nc))
    pk = mask_xyz[zmaps.argmax(1)]
    for i, n in enumerate(NETWORKS):
        p = np.array(EXPECTED_PEAKS[n][0], float)
        sides = [p, p * [-1, 1, 1]] if n in BILATERAL else [p]
        dist[i] = np.min([np.linalg.norm(pk - q, axis=1) for q in sides], 0)
        val[i] = np.mean([zmaps[:, np.linalg.norm(mask_xyz - q, axis=1) <= 6].mean(1) for q in sides], 0)
    cost = np.minimum(dist, 40) if rule == "peak" else -val
    r, c = linear_sum_assignment(cost)
    comp = dict(zip(r, c))
    return {n: dict(comp=int(comp[i]), dist=float(dist[i, comp[i]]), value=float(val[i, comp[i]]),
                    peak=pk[comp[i]].astype(int).tolist(), z=float(zmaps[comp[i]].max()))
            for i, n in enumerate(NETWORKS) if i in comp}


# ---------------------------------------------------------------- block design
def hrf_spm(dt=0.125):
    t = np.arange(0, 32 + dt, dt)
    h = stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6
    return h / h.sum()


def hrf_scaled(scale, undershoot, dt=0.125):
    """SPM's double gamma with its time axis multiplied by `scale` and a free undershoot."""
    t = np.arange(0, 32 + dt, dt)
    h = stats.gamma.pdf(t, 6, scale=scale) - undershoot * stats.gamma.pdf(t, 16, scale=scale)
    return h / h.sum()


def block_regressor(n_scans, first_onset, tr=2.0, block=16.0, n_blocks=50, dt=0.125, hrf=None):
    """Noise blocks of 16 s every 32 s from `first_onset` (s), convolved with SPM's canonical HRF unless
    another is given. Scans 0 to 4 are then dropped, which shifts the onsets."""
    t = np.zeros(int(round(n_scans * tr / dt)))
    for k in range(n_blocks):
        a = int(round((first_onset + 2 * block * k) / dt))
        t[a:a + int(round(block / dt))] = 1
    x = np.convolve(t, hrf_spm(dt) if hrf is None else hrf)[:len(t)]
    return x[(np.arange(n_scans) * tr / dt).astype(int) + int(round(tr / 2 / dt))]     # mid-scan, SPM's reference slice


def dct_highpass(n, tr=2.0, cut=128.0):
    k = int(np.fix(2 * n * tr / cut + 1))
    return np.cos(np.pi * np.outer(2 * np.arange(n) + 1, np.arange(1, k)) / (2 * n))


def timing_fit(ys, first_onset, cut=128.0, n_vols=816):
    """Log likelihood gain, over drift alone, of 50 noise blocks from `first_onset`, for one region's percent
    signal in each bat (scans 5 on). AR(1) noise per bat, from the residuals of a free 32 s cycle. The size of
    the response is free in each bat; its speed and undershoot are free but shared. Its sign is not used."""
    n = n_vols - N_DROP
    nuis = np.c_[np.ones(n), dct_highpass(n, cut=cut)]
    free = np.c_[np.eye(16)[np.arange(N_DROP, n_vols) % 16], nuis]
    best = None
    prep = []
    for y in ys:
        r = y - free @ np.linalg.lstsq(free, y, rcond=None)[0]
        rho = (r[1:] @ r[:-1]) / (r @ r)
        q = np.linalg.qr(nuis[1:] - rho * nuis[:-1])[0]
        w = lambda a, rho=rho, q=q: (lambda v: v - q @ (q.T @ v))(a[1:] - rho * a[:-1])
        prep.append((w, w(y)))
    for scale in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0):
        for under in (0, 1 / 6, 0.4):
            x = block_regressor(n_vols, first_onset, hrf=hrf_scaled(scale, under))[N_DROP:]
            ll, eff = [], []
            for w, y in prep:
                v = w(x)
                b = y @ v / (v @ v)
                ll.append((n - 1) / 2 * np.log((y @ y) / ((y - b * v) @ (y - b * v))))
                eff.append(b)
            if best is None or sum(ll) > best["ll"].sum():
                best = dict(ll=np.array(ll), effect=np.array(eff), scale=scale, undershoot=under)
    return best


def first_level(url, brain, first_onsets=(0.0, 16.0, 32.0), n_vols=816):
    """Stream one noise run, smooth it, and fit the block model with SPM12's default high-pass filter and a
    pooled AR(1). Returns contrast, variance and block averages at every brain voxel."""
    box = bounding_box(brain, pad=0)
    br = brain[box]
    y = np.zeros((int(brain.sum()), n_vols - N_DROP), "f4")
    head, zero = [], 0
    for i, v in noise_chunks(url, n_vols):
        for j in range(v.shape[-1]):
            t = i + j
            if t < N_DROP:
                continue
            y[:, t - N_DROP] = gaussian_filter(v[..., j][box].astype("f4"), FWHM / 2.3548 / 2)[br]
    base = y.mean(1)
    ok = base > 0.1 * np.median(base)
    y = 100 * y / np.maximum(base, 1e-3)[:, None]                                    # percent of the voxel's mean
    y[~ok] = 0
    n = y.shape[1]
    out = {"ok": ok, "base": base}
    for f0 in first_onsets:
        x = block_regressor(n_vols, f0)[N_DROP:]
        d = np.c_[x, np.ones(n), dct_highpass(n)].astype("f4")
        pin = np.linalg.pinv(d)
        res = y - (y @ pin.T) @ d.T
        rho = float((res[ok, 1:] * res[ok, :-1]).sum() / (res[ok] ** 2).sum())
        wh = lambda a: np.concatenate([a[..., :1] * np.sqrt(1 - rho ** 2), a[..., 1:] - rho * a[..., :-1]], -1)
        dw = wh(d.T).T
        yw = wh(y)
        pin = np.linalg.pinv(dw)
        b = yw @ pin.T
        res = yw - b @ dw.T
        df = n - np.linalg.matrix_rank(dw)
        s2 = (res ** 2).sum(1) / df
        out[f0] = dict(con=b[:, 0], s2=s2, c=float((pin @ pin.T)[0, 0]), df=df, rho=rho,
                       smooth=_lambda(res[ok] / np.sqrt(np.maximum(s2[ok], 1e-12) * df)[:, None], _unmask(ok, brain)))
        if f0 == first_onsets[0]:
            del yw, res
            tc = y - b[:, 2:] @ d[:, 2:].T            # drift removed, for the block averages
            lag = np.arange(-1, 16)
            avg = np.zeros((len(y), len(lag)), "f4")
            on = (np.arange(50) * 16 - N_DROP).astype(int)
            on = on[(on - 1 >= 0) & (on + 15 < n)]
            for k in on:
                avg += tc[:, k - 1:k + 16]
            out["avg"], out["n_blocks_avg"] = avg / len(on), len(on)
    return out


def _unmask(v, mask, fill=0):
    out = np.full(mask.shape, fill, dtype=np.asarray(v).dtype)
    out[mask] = v
    return out


def _lambda(r, mask):
    """Roughness (sum of squared first differences of unit-norm residuals), per axis, mean over voxels."""
    return [_lam_axis(r, mask, ax) for ax in range(3)]


def _lam_axis(r, mask, ax):
    ids = np.full(mask.shape, -1)
    ids[mask] = np.arange(len(r))
    a, b = np.moveaxis(ids, ax, 0)[:-1].ravel(), np.moveaxis(ids, ax, 0)[1:].ravel()
    k = (a >= 0) & (b >= 0)
    return float(np.mean([((r[b[k][i::9]] - r[a[k][i::9]]) ** 2).sum(1).mean() for i in range(9)]))


def fwhm_from_lambda(lam):
    return np.sqrt(4 * np.log(2) / np.asarray(lam))        # voxels


def cluster_table(t, mask, df, fwhm, height):
    """Clusters above `height` (18-connected, as SPM) with cluster-level FWE P by random field theory for a
    T field (the formulas of spm_P_RF)."""
    from math import gamma, log, pi
    from scipy.ndimage import generate_binary_structure, label
    vol = _unmask(t, mask, np.float64(0))
    n = mask.sum()
    ex = [np.logical_and(np.moveaxis(mask, a, 0)[1:], np.moveaxis(mask, a, 0)[:-1]).sum() for a in range(3)]
    m = mask
    fxy = (m[1:, 1:] & m[:-1, 1:] & m[1:, :-1] & m[:-1, :-1]).sum()
    fxz = (m[1:, :, 1:] & m[:-1, :, 1:] & m[1:, :, :-1] & m[:-1, :, :-1]).sum()
    fyz = (m[:, 1:, 1:] & m[:, :-1, 1:] & m[:, 1:, :-1] & m[:, :-1, :-1]).sum()
    q = m[1:, 1:, 1:] & m[:-1, 1:, 1:] & m[1:, :-1, 1:] & m[1:, 1:, :-1] & m[:-1, :-1, 1:] & m[:-1, 1:, :-1] \
        & m[1:, :-1, :-1] & m[:-1, :-1, :-1]
    c = q.sum()
    r = 1 / np.asarray(fwhm)
    resels = [n - sum(ex) + fxy + fxz + fyz - c,
              (ex[0] - fxy - fxz + c) * r[0] + (ex[1] - fxy - fyz + c) * r[1] + (ex[2] - fxz - fyz + c) * r[2],
              (fxy - c) * r[0] * r[1] + (fxz - c) * r[0] * r[2] + (fyz - c) * r[1] * r[2], c * r.prod()]
    a, b = 4 * log(2), np.exp(gammaln_((df + 1) / 2) - gammaln_(df / 2))
    u = height
    k = (1 + u * u / df) ** ((1 - df) / 2)
    ec = [stats.t.sf(u, df), a ** 0.5 / (2 * pi) * k, a / (2 * pi) ** 1.5 * k * u / (df / 2) ** 0.5 * b,
          a ** 1.5 / (2 * pi) ** 2 * k * ((df - 1) * u * u / df - 1)]
    em = max(sum(x * y for x, y in zip(resels, ec)), 1e-12)
    en = ec[0] * n * r.prod()
    beta = (gamma(2.5) / (en / em)) ** (2 / 3)
    lab, k = label(vol > height, generate_binary_structure(3, 2))
    out, size = [], np.bincount(lab.ravel())
    for i in np.argsort(size[1:])[::-1][:8] + 1:
        s = size[i]
        pk = np.unravel_index(np.where(lab == i, vol, -np.inf).argmax(), vol.shape)
        pn = np.exp(-beta * (s * r.prod()) ** (2 / 3))
        out.append(dict(k=int(s), p_fwe=float(-np.expm1(-em * pn)), t=float(vol[pk]),
                        peak=(np.array(pk) * 2 + AFF[:3, 3]).astype(int).tolist(), label=int(i)))
    return out, lab


def gammaln_(x):
    from scipy.special import gammaln
    return gammaln(x)


# ---------------------------------------------------------------- whole-run drivers
def prepare_rest(args):
    """Load one rest run, realign it (two passes), and return what later steps need. Also the raw tSNR."""
    bat, url, brain = args
    im = load_nifti(url)
    raw, aff = im.get_fdata(dtype="f4"), im.affine
    x = raw[..., N_DROP:]
    m, _ = realign(x, aff, x[..., 0])
    m, p = realign(x, aff, realigned_mean(x, aff, m))
    mean = realigned_mean(x, aff, m)
    v = (np.linalg.inv(aff) @ grid_world())[:3]
    e = map_coordinates(mean, v, order=1, cval=0).reshape(SHAPE)
    cov = map_coordinates(np.ones_like(mean), v, order=1, cval=0).reshape(SHAPE) > 0.99
    # the authors' brain mask at every native voxel, for the tSNR of the raw series
    w = (np.linalg.inv(AFF) @ _native_world(raw.shape[:3], aff))[:3]
    inside = map_coordinates(brain.astype("f4"), w, order=0, cval=0).reshape(raw.shape[:3]) > 0.5
    tsnr = {}
    for name, y in (("all 300 volumes", raw), ("first five left out", x)):
        r = y[inside].astype("f8")
        sd = r.std(1, ddof=1)
        tsnr[name] = float((r.mean(1)[sd > 0] / sd[sd > 0]).mean())
    sm = np.stack([gaussian_filter(raw[..., t], FWHM / 2.3548 / np.array(im.header.get_zooms()[:3]))
                   for t in range(raw.shape[-1])], -1)[inside]             # a variant: smoothed as in P
    tsnr["smoothed (variant)"] = float((sm.mean(1) / np.maximum(sm.std(1, ddof=1), 1e-6)).mean())
    return dict(bat=bat, aff=aff, mats=m, params=p, mean=e, cov=cov, tsnr=tsnr, n_inside=int(inside.sum()),
                shape=raw.shape, zooms=im.header.get_zooms())


def normalized_series(args):
    """One rest run on the template grid (brain voxels x 295), smoothed, one interpolation."""
    url, prep, warp, brain = args
    im = load_nifti(url)
    x = im.get_fdata(dtype="f4")[..., N_DROP:]
    warp = grid_world()[:3].reshape(3, *SHAPE) if warp is None else warp
    box = bounding_box(brain)
    return resample_series(x, im.affine, prep["mats"], warp, box)[brain[box]]


def gift_mask(series):
    """GIFT's default mask: voxels above the mean of the first volume in every bat. The mean is over the whole
    grid with zeros outside the brain mask, which is how the noise runs were deposited."""
    return np.all([y[:, 0] > y[:, 0].sum() / np.prod(SHAPE) for y in series], 0)


_SERIES = {}      # shared with forked workers: bat -> brain voxels x time


def ica_run(args):
    """Group ICA of the bats in `bats` (from _SERIES), with GIFT's mask for those bats."""
    bats, seed, brain_xyz = args
    s = [_SERIES[b] for b in bats]
    m = gift_mask(s)
    g = group_ica([reduce_subject(np.asarray(y[m])) for y in s], seed)
    g.update(mask=m, xyz=brain_xyz[m], z=fnc(g["tcs"]), bats=list(bats), seed=seed,
             rez=(g["mean"].max(1) - g["mean"].mean(1)) / g["mean"].std(1))
    g["labels"] = {r: assign_labels(g["mean"], g["xyz"], r) for r in ("peak", "value")}
    return g


def found(label, max_dist=15.0, min_value=1.0):
    """This attempt's rule for "the label found a component": its peak lies within 15 smm (1.5 mm, about one
    and a half EPI slices) of the paper's, and its map is at 1 or more (threshold T-b) at the paper's peak."""
    return label["dist"] <= max_dist and label["value"] >= min_value


def pair(g, a, b, rule="peak"):
    """Mean Fisher z of two networks over bats, its P (one-sample t), 95% half width, and the bats' values."""
    l = g["labels"][rule]
    v = g["z"][:, l[a]["comp"], l[b]["comp"]]
    n = len(v)
    return dict(z=float(v.mean()), p=float(stats.ttest_1samp(v, 0).pvalue),
                half=float(stats.t.ppf(0.975, n - 1) * v.std(ddof=1) / np.sqrt(n)), values=v)


def all_pairs(g, comps=None):
    comps = np.arange(g["z"].shape[1]) if comps is None else np.asarray(comps)
    i, j = np.triu_indices(len(comps), 1)
    v = g["z"][:, comps[i], comps[j]]
    p = stats.ttest_1samp(v, 0).pvalue
    return comps[i], comps[j], v.mean(0), p, bh(p)


# ---------------------------------------------------------------- seed analysis
def sphere(xyz, centre, radius, mask):
    return mask & (np.linalg.norm(xyz - np.asarray(centre, float), axis=1) <= radius + 1e-6)


def seed_z(series, xyz, mask, seed_xyz, target_xyz, radius, detrend=True):
    """Z of the connectivity of the seed sphere with a target sphere, per bat, by readings S-a and S-b."""
    a_, b_ = [], []
    ia, ib = sphere(xyz, seed_xyz, radius, mask), sphere(xyz, target_xyz, radius, mask)
    if not ia.any() or not ib.any():
        return np.full(len(series), np.nan), np.full(len(series), np.nan)
    for y in series:
        s, t = np.asarray(y[ia]).mean(0)[:, None].astype("f8"), np.asarray(y[ib]).T.astype("f8")
        if detrend:
            s, t = detrend3(s), detrend3(t)
        n = len(s)
        zs = lambda q: (q - q.mean(0)) / q.std(0)
        r = (zs(s) * zs(t)).mean(0)
        tt = r * np.sqrt((n - 2) / (1 - r ** 2))
        a_.append((np.sign(tt) * stats.norm.isf(stats.t.sf(np.abs(tt), n - 2))).mean())
        b_.append(np.arctanh(np.corrcoef(s[:, 0], t.mean(1))[0, 1]) * np.sqrt(n - 3))
    return np.array(a_), np.array(b_)
