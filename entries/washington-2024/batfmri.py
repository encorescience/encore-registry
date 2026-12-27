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
  Three normalizations. `N3`, the main analysis, follows the paper's route. The template is not deposited, but the
  T2 scans of all 13 bats it was made from are, so it is made again (`build_template`), each mean EPI is
  coregistered to its own bat's T2 scan (`coregister`), and the two steps are applied in one interpolation
  (`template_warp`). ANTs SyN stands in for SPM's geodesic shooting; both are diffeomorphic. Assumption: the
  rebuilt template is put in the authors' coordinates by fitting it to the average mean EPI, which the rest
  runs' headers put there. SyN enlarges rounding errors: poses that differ by 1e-7 mm give warps that differ by about
  0.02 mm, and by more in some bats, and the networks found then differ. So the arithmetic is held to one instruction
  set (`PINNED`), and N3 is repeated from poses shifted by such amounts (`repeat_template`). `N2` has no T2 step: SyN of each mean EPI to the group mean EPI. `N1` has no normalization:
  each run stays where its header puts it.
- I, networks (same section): spatial group ICA, Infomax, 15 components, GIFT's defaults. The defaults
  of GIFT written here are from its manual and code: removal of the mean at each time point, 23
  (1.5 x 15) and then 15 principal components with whitening, runica's Infomax settings, GICA3 back
  reconstruction, Z scaling. The mask is GIFT's default (voxels above the mean of the volume in every
  bat), inside the authors' brain mask.
- Labels by reading I-b: `EXPECTED_PEAKS`, from the Figure 4 legend and the slices of
  Figures S1 to S15 (`figure_positions` shows the scaling). Assumption: a label is "found" by the rule in `found`.
- Detrending (same section, "voxelwise time course detrending"): from every voxel before the ICA, and again from the
  component time courses, which changes little; mean, slope, sines and cosines of period pi, 2 pi, 4 pi
  "over the full time course", as GIFT's detrend option 3. A variant leaves out the voxelwise step.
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

# The arithmetic is held to AVX2, which every x86-64 runner has, so that all of them round alike. This only works when it
# is set before numpy is first imported: a notebook that imports numpy earlier must set the last two itself.
PINNED = {"OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "OPENBLAS_CORETYPE": "Haswell",
          "NPY_DISABLE_CPU_FEATURES": "AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR"}
for _k, _v in PINNED.items():
    os.environ.setdefault(_k, _v)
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
# smm. "legend": printed as a peak in the Figure 4 legend. "slices": read from the slices of Figures S1 to S15,
# good to about 10 smm (1 mm); `figure_positions` shows the scaling. The Figure S26 legend prints (-34, -62, 33) for
# IC-SC, but as the plane where the network meets auditory field PDF, "at the fringes, as opposed to the loci, of
# network activity", so its peak is read from Figure S6.
EXPECTED_PEAKS = {
    "ACC": ((0, -12, 41), "slices"), "PCC-RSC-IC-Hpc": ((0, -49, 35), "slices"),
    "MidCC-Amy": ((0, -28, 50), "slices"), "BG": ((22, -3, 25), "slices"),
    "Cb-IC-LL": ((30, -60, 5), "slices"), "IC-SC": ((-21, -66, 33), "slices"),
    "PCC-PPC-RAC": ((24, -41, 44), "legend"), "SC-CG-Hpc": ((8, -33, 18), "slices"),
    "LAPC": ((-28, -18, 43), "legend"), "Te-OC-IC": ((31, -66, 19), "slices"),
    "L-Hpc-MGB": ((-37, -52, -5), "slices"), "BG-Hpc-LAC": ((-43, -37, 18), "legend"),
    "RAPC": ((28, -22, 44), "legend"), "MGB-Dien": ((17, -38, -6), "slices"),
    "CG-CN-LL": ((0, -72, 18), "slices"),
}
BILATERAL = {"BG", "Te-OC-IC"}    # two lateral peaks of near equal height in Figures S4 and S10: either may be the maximum

# Pixel readings in Figures S1 to S15, from the supplement's PDF drawn at 288 dpi, inside each black box: centre of the
# brightest spot as (sagittal column, sagittal row, coronal column, axial column). None: two spots, or not separable.
FIGURE_PIXELS = {
    "ACC": (337, 140, 295, None), "PCC-RSC-IC-Hpc": (232, 153, 304, 306), "MidCC-Amy": (292, 108, None, 303),
    "BG": (358, 194, None, None), "Cb-IC-LL": (194, 295, 400, 401), "IC-SC": (176, 186, 236, 242),
    "PCC-PPC-RAC": (236, 142, 358, 375), "SC-CG-Hpc": (281, 221, 336, 337), "LAPC": (328, 137, 209, 207),
    "Te-OC-IC": (156, 253, 375, 408), "L-Hpc-MGB": (258, 277, 182, 174), "BG-Hpc-LAC": (315, 209, 157, 156),
    "RAPC": (314, None, 393, 395), "MGB-Dien": (250, 297, 364, 359), "CG-CN-LL": (149, 228, 293, 310)}


def figure_positions():
    """Positions from FIGURE_PIXELS. A box is 601 pixels for the grid's 101 columns of 2 smm, 0.336 smm a pixel, with
    the midline at its centre. The offsets of y and z are the mean over the peaks printed in the Figure 4 legend."""
    k = 202 / 601
    raw = {n: (np.mean([v for v in p[2:] if v is not None] or [np.nan]) * k - 101, p[0] * k, np.nan if p[1] is None else -p[1] * k)
           for n, p in FIGURE_PIXELS.items()}
    cal = [n for n in NETWORKS if EXPECTED_PEAKS[n][1] == "legend"]
    off = [np.nanmean([EXPECTED_PEAKS[n][0][i] - raw[n][i] for n in cal]) for i in (1, 2)]
    return {n: (r[0], r[1] + off[0], r[2] + off[1]) for n, r in raw.items()}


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


def resample_series(x, aff, mats, warp, box, smooth=True, brain=None):
    """Volumes on the template grid in one interpolation (cubic), smoothed, inside the bounding box. With `brain`,
    points over 5 voxels (three SD of the smoothing kernel) from it are left at zero, to save time."""
    w = np.r_[warp[(slice(None),) + box].reshape(3, -1), np.ones((1, int(np.prod([b.stop - b.start for b in box]))))]
    w = np.where(np.isfinite(w), w, -9999)
    ai, shape = np.linalg.inv(aff), tuple(b.stop - b.start for b in box)
    out = np.zeros(shape + (x.shape[-1],), "f4")
    use = np.ones(shape, bool)
    if brain is not None:
        from scipy.ndimage import distance_transform_edt
        use = distance_transform_edt(~brain[box]) <= 5
    w = w[:, use.ravel()]
    for t, m in enumerate(mats):
        v = np.zeros(shape)
        v[use] = map_coordinates(spline_filter(x[..., t].astype("f8"), 3), (ai @ m @ w)[:3], order=3, prefilter=False,
                                 mode="constant", cval=0)
        out[..., t] = gaussian_filter(v, FWHM / 2.3548 / 2) if smooth else v
    return out


# ---------------------------------------------------------------- the study template, from the T2 scans
# The paper's route (Methods, Preprocessing and Registration): a template from the T2 scans of 13 bats; each
# bat's mean EPI coregistered to its own T2 scan; the T2 scan normalized to the template without rigidity.
T2_SUBS = [11, 2, 6, 9, 12, 13, 14, 1, 10, 4, 5, 7, 15]      # the first only sets the starting pose


def t2_path(sub):
    """The scan with the paper's geometry (30 x 30 x 18 mm). It is labelled axial, but coronal for sub-2 (labels
    swapped). For sub-6 both files are the other scan, the only one there is."""
    return f"sub-{sub}/ses-1/anat/sub-{sub}_ses-1_acq-{'coronal' if sub == 2 else 'axial'}_T2w.nii"


class Grid:
    """A regular grid of world points (smm)."""
    def __init__(self, origin, n, step):
        self.o, self.n, self.d = np.array(origin, float), tuple(n), float(step)
        self.w = np.stack(np.meshgrid(*[np.arange(k) * step + q for k, q in zip(n, origin)], indexing="ij"), 0).astype("f4")

    def sample(self, img, pts):
        v = (np.asarray(pts).reshape(3, -1) - self.o[:, None]) / self.d
        return map_coordinates(img, np.where(np.isfinite(v), v, -99), order=1, cval=0).reshape(np.shape(pts)[1:])

    def ants(self, x):
        import ants
        return ants.from_numpy(np.asarray(x, "f4"), origin=self.o.tolist(), spacing=[self.d] * 3)

    def ellipsoid(self, radii, centre=(0, -15, 0)):
        return np.linalg.norm((self.w - np.array(centre)[:, None, None, None]) / np.array(radii)[:, None, None, None], axis=0) < 1


G4 = Grid((-84, -134, -74), (43, 58, 39), 4)         # for poses
G3 = Grid((-78, -130, -66), (53, 82, 46), 3)         # for the nonlinear step; an EPI voxel is 4.7 x 4.7 x 11
_RAMP = Grid((-160, -200, -140), (41, 51, 36), 8)


def _apply(m, pts):
    pts = np.asarray(pts)
    return (m[:3, :3] @ pts.reshape(3, -1) + m[:3, 3:]).reshape(pts.shape)


def _sample_world(d, aff, pts):
    v = _apply(np.linalg.inv(aff), pts)
    return map_coordinates(d, np.where(np.isfinite(v), v, -99), order=1, cval=0)


def load_t2(url):
    """A T2 scan with the slow shading divided out and light smoothing, its affine, and its centre."""
    im = load_nifti(url)
    d, z = np.asarray(im.dataobj, "f4"), np.sqrt((im.affine[:3, :3] ** 2).sum(0))
    d = d / (gaussian_filter(d, 25 / z) + 0.1 * np.percentile(d, 99))
    d = gaussian_filter(d, np.maximum(0, 3 / z - 0.3))
    centre = np.eye(4)
    centre[:3, 3] = (im.affine @ np.r_[(np.array(d.shape) - 1) / 2, 1])[:3]
    return np.clip(d, 0, 3), im.affine, centre


def _affine(p):
    """12 parameters of order one: shift (10 smm), rotation (10 deg), log zoom (0.1), shear (0.1)."""
    m = np.eye(4)
    m[0, 0], m[1, 1], m[2, 2] = np.exp(p[6:9] / 10)
    m[0, 1], m[0, 2], m[1, 2] = p[9:12] / 10
    return _rigid(np.r_[p[:3] * 10, np.radians(p[3:6] * 10)]) @ m


def fit_affine(args):
    """Pose of a T2 scan on a reference by Gauss-Newton on the correlation inside a mask, with a weak pull towards
    unit size and no shear, as in SPM. The best of several starts. Returns (correlation, parameters)."""
    (d, aff, centre), ref, mask, starts, npar = args
    pts, y = G4.w[:, mask], ref[mask]
    y = (y - y.mean()) / y.std()
    prior = np.r_[np.zeros(3), np.full(3, .05), np.full(3, .6), np.full(3, 1.2)]
    lam = prior[:npar] * len(y) * .02
    f = lambda q: _sample_world(d, aff, _apply(centre @ _affine(q), pts))
    cost = lambda q: 1 - np.corrcoef(f(q), y)[0, 1] + .02 * (prior * q * q).sum()
    best = None
    for p in starts:
        p, mu = np.array(p, float), .01
        c = cost(p)
        for _ in range(25):
            v = f(p)
            jac = np.stack([(f(p + e) - f(p - e)) / .1 for e in np.eye(12)[:npar] * .05], 1)
            sd = v.std() + 1e-6
            jac = (jac - jac.mean(0)) / sd
            h, g = jac.T @ jac + np.diag(lam), jac.T @ (y - (v - v.mean()) / sd) - lam * p[:npar]
            for _ in range(6):
                q = p.copy()
                q[:npar] += np.linalg.solve(h + mu * np.diag(np.diag(h)), g)
                cq = cost(q)
                if cq < c:
                    break
                mu *= 5
            else:
                break
            done = c - cq < 1e-5
            p, c, mu = q, cq, mu / 3
            if done:
                break
        if best is None or 1 - c > best[0]:
            best = (1 - c, p)
    return best


def _syn3(args):
    """SyN of one scan to the average on G3: for each point of the average, the point of the scan."""
    import ants
    ants.config.set_ants_deterministic(True, 1)
    mov, fix, mask = args
    tmp = tempfile.mkdtemp(dir=os.environ.get("TMPDIR"))
    r = ants.registration(G3.ants(fix), G3.ants(mov), "SyN", mask=G3.ants(mask), outprefix=tmp + "/r", syn_metric="CC",
                          syn_sampling=2, reg_iterations=(40, 20, 0), flow_sigma=3, total_sigma=0.5, grad_step=0.15)
    w = np.stack([ants.apply_transforms(G3.ants(fix), _RAMP.ants(_RAMP.w[i] + 1000), r["fwdtransforms"],
                                        interpolator="linear", defaultvalue=0).numpy() - 1000 for i in range(3)])
    w[:, (w < -500).any(0)] = np.nan
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)
    return w.astype("f4")


def build_template(urls, workers=4):
    """The 13-bat template: poses from the image centres (tilt and front to back starts), then the average is
    refined three times with 12-parameter poses and twice with SyN. The mean displacement is removed each time."""
    start = [np.r_[0, y, z, t, np.zeros(8)] for t in (-2.5, 0, 2.5) for y in (-2, 0, 2) for z in (-.8, .8)]
    mask = G4.ellipsoid((58, 78, 42))
    with ProcessPoolExecutor(workers) as p:
        t2 = list(p.map(load_t2, urls))
        at = lambda t, q, g: _sample_world(t[0], t[1], _apply(t[2] @ _affine(q), g.w)).reshape(g.n)
        ref = at(t2[0], np.zeros(12), G4)
        fits = list(p.map(fit_affine, [(t, ref, mask, start, 7) for t in t2], chunksize=1))
        for k in range(3):
            c = np.array([f[0] for f in fits])
            ref = np.mean([at(t, f[1], G4) for t, f in zip(t2, fits) if k or f[0] >= np.sort(c)[4]], 0)
            fits = list(p.map(fit_affine, [(t, ref, mask, [f[1]], 12) for t, f in zip(t2, fits)], chunksize=1))
        out = _nonlinear(t2, [t[2] @ _affine(f[1]) for t, f in zip(t2, fits)], p)
    return dict(out, zoom=[np.exp(f[1][6:9] / 10) for f in fits])


def _nonlinear(t2, pose, p):
    """The two SyN rounds of the template, from each scan's affine pose."""
    mask3 = G3.ellipsoid((68, 92, 52))
    img = [_sample_world(t[0], t[1], _apply(m, G3.w)).reshape(G3.n) for t, m in zip(t2, pose)]
    average = np.mean(img, 0)
    for _ in range(2):
        w = list(p.map(_syn3, [(x, average, mask3) for x in img], chunksize=1))
        shift = np.mean([[np.nanmean((v - G3.w)[i][mask3]) for i in range(3)] for v in w], 0)
        w = [v - shift[:, None, None, None].astype("f4") for v in w]
        average = np.mean([G3.sample(x, v) for x, v in zip(img, w)], 0)
    cc = lambda a: float(np.corrcoef(a[mask3], average[mask3])[0, 1])
    return dict(average=average, t2=t2, warp=w, pose=pose, r_affine=[cc(x) for x in img],
                r_syn=[cc(G3.sample(x, v)) for x, v in zip(img, w)])


def repeat_template(tmpl, rng, workers=4, size=1e-6):
    """The nonlinear step again, from poses shifted at random by `size` smm (1e-7 mm), the amount by which the poses
    of two processors differ through rounding alone. Everything else is as in `build_template`."""
    pose = []
    for m in tmpl["pose"]:
        q = m.copy()
        q[:3, 3] += rng.normal(0, size, 3)
        pose.append(q)
    with ProcessPoolExecutor(workers) as p:
        return _nonlinear(tmpl["t2"], pose, p)


_PIVOT = np.array([0, -40, 5.])


def _turn(p):
    """Rigid motion about the middle of the EPI slab; parameters in 4 smm and 4 degrees."""
    c = np.eye(4)
    c[:3, 3] = _PIVOT
    return c @ _rigid(np.r_[p[:3] * 4, np.radians(np.asarray(p[3:]) * 4)]) @ np.linalg.inv(c)


def _unshade(e, brain):
    top = np.percentile(e[brain], 95)
    return e / (gaussian_filter(e, 10) + .08 * top)


def coregister(args):
    """Rigid transform (6 parameters) from template-space coordinates, where a mean EPI sits, to a T2 image, about a
    first guess. Correlation of the two, both with the shading divided out: cortex is the bright rim in both.
    `sample(points)` gives the T2 image. Returns transform, correlation, the spread (smm) over the starts, the parameters, and how many starts failed (the
    search left the image, so that no correlation could be computed; they are left out)."""
    from scipy.ndimage import distance_transform_edt
    from scipy.optimize import minimize
    e, cov, brain, kind, target, first, wide = args
    pts = np.stack(np.meshgrid(np.arange(-72, 73, 4.), np.arange(-100, 24, 4.), np.arange(-60, 70, 4.), indexing="ij"), 0).reshape(3, -1)
    on = lambda a: map_coordinates(a, (pts - AFF[:3, 3:]) / 2, order=1, cval=0)
    near = (distance_transform_edt(~brain) <= 2) & cov
    pts_in = on(near.astype("f4")) > .5
    v = on(gaussian_filter(_unshade(e, brain), 1))[pts_in]
    pts = pts[:, pts_in]
    v = np.minimum(v, np.percentile(v, 99.5))
    sample = (lambda q: _sample_world(target[0], target[1], q)) if kind == "scan" else (lambda q: G3.sample(target, q))
    f = lambda p: -np.corrcoef(v, np.clip(sample(_apply(first @ _turn(p), pts)), 0, 2.2))[0, 1]
    starts = [np.zeros(6)] + [np.eye(6)[i] * s for i, s in ((1, 2.5), (1, -2.5), (2, 2), (2, -2), (3, 2.5), (3, -2.5))]
    if wide:
        starts = [np.r_[0, y / 4, z / 4, t / 4, 0, 0] for y in (-15, 0, 15) for z in (-12, 0, 12) for t in (-10, 5)]
    r = [minimize(f, s, method="Powell", options=dict(xtol=.02, ftol=1e-6, maxiter=12)) for s in starts]
    n_starts, r = len(r), [q for q in r if np.isfinite(q.fun) and np.isfinite(q.x).all()]
    best = min(r, key=lambda q: q.fun)
    corner = np.array([[x, y, z] for x in (-50, 50) for y in (-80, 0) for z in (-20, 45)], float).T
    far = [np.linalg.norm(_apply(_turn(q.x), corner) - _apply(_turn(best.x), corner), axis=0).mean() for q in r]
    return first @ _turn(best.x), -best.fun, float(np.median(far)), best.x, n_starts - len(r)


def anchor_template(tmpl, means, covs, brain, workers=4):
    """Rigid transform from the authors' space to the rebuilt template: the average of the mean EPIs, which their
    headers put in the authors' space, is fitted to the template. So the group stays where the authors put it. The
    first guess (3 cm range in tilt and shift searched) is the fit of the brain mask of the noise runs."""
    m = np.mean([_unshade(e, brain) for e in means], 0)
    first = _turn(np.r_[0, 6.4, -2.4, -1.3, 0, 0])      # found by fitting the authors' brain mask to the template's brain
    return coregister((m, np.all(covs, 0), brain, "grid", tmpl["average"], first, True))


def template_warp(tmpl, i, anchor, epi_to_t2):
    """For each voxel of the authors' grid, the point of the mean EPI (header coordinates) that belongs there:
    authors' space -> rebuilt template -> this bat's T2 scan (nonlinear) -> its EPI (rigid)."""
    q = _apply(anchor, grid_world()[:3])
    v = (q - G3.o[:, None]) / G3.d
    disp = np.nan_to_num(tmpl["warp"][i] - G3.w)
    q = q + np.stack([map_coordinates(disp[k], v, order=1, mode="nearest") for k in range(3)])
    return _apply(np.linalg.inv(epi_to_t2), _apply(tmpl["pose"][i], q)).reshape(3, *SHAPE).astype("f4")


def nearest_rigid(m):
    """The rigid transform closest to an affine one, exact at the middle of the EPI slab."""
    u, _, vt = np.linalg.svd(m[:3, :3])
    r = np.eye(4)
    r[:3, :3] = u @ vt
    r[:3, 3] = (_apply(m, _PIVOT[:, None]) - r[:3, :3] @ _PIVOT[:, None])[:, 0]
    return r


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


def _drifts(n):
    ph = np.linspace(0, 2 * np.pi, n)
    return np.c_[np.ones(n), np.linspace(-1, 1, n), *[f(k * ph) for k in (2, 1, 0.5) for f in (np.sin, np.cos)]]


def detrend_voxels(y):
    """detrend3 for voxels x time, with each voxel's mean put back."""
    q = np.linalg.qr(_drifts(y.shape[1]))[0].astype("f4")
    m = y.mean(1, keepdims=True)
    return y - (y @ q) @ q.T + m


def detrend3(tc):
    """GIFT's detrend option 3: mean, slope, sines and cosines of period pi, 2 pi and 4 pi over the run,
    where the run spans 2 pi (two cycles, one cycle and half a cycle)."""
    d = _drifts(len(tc))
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
        del res                                       # arrays of voxels x time are freed as soon as they are used
        wh = lambda a: np.concatenate([a[..., :1] * np.sqrt(1 - rho ** 2), a[..., 1:] - rho * a[..., :-1]], -1)
        dw = wh(d.T).T
        yw = wh(y)
        pin = np.linalg.pinv(dw)
        b = yw @ pin.T
        res = yw - b @ dw.T
        del yw
        df = n - np.linalg.matrix_rank(dw)
        s2 = (res ** 2).sum(1) / df
        out[f0] = dict(con=b[:, 0], s2=s2, c=float((pin @ pin.T)[0, 0]), df=df, rho=rho,
                       smooth=_lambda(res[ok] / np.sqrt(np.maximum(s2[ok], 1e-12) * df)[:, None], _unmask(ok, brain)))
        del res
        if f0 == first_onsets[0]:
            tc = y - b[:, 2:] @ d[:, 2:].T            # drift removed, for the block averages
            lag = np.arange(-1, 16)
            avg = np.zeros((len(y), len(lag)), "f4")
            on = (np.arange(50) * 16 - N_DROP).astype(int)
            on = on[(on - 1 >= 0) & (on + 15 < n)]
            for k in on:
                avg += tc[:, k - 1:k + 16]
            out["avg"], out["n_blocks_avg"] = avg / len(on), len(on)
            del tc
    return out


def warp_first_level(fit, brain, warp, first_onsets=(0.0, 16.0, 32.0)):
    """The first-level maps of one noise run carried to the rebuilt template (linear interpolation)."""
    go = lambda v: warp_image(_unmask(np.asarray(v, "f4"), brain), warp)[brain]
    out = {"ok": go(fit["ok"].astype("f4")) > .99, "avg": np.stack([go(v) for v in fit["avg"].T], 1)}
    for f in first_onsets:
        out[f] = dict(fit[f], con=go(fit[f]["con"]), s2=np.maximum(go(fit[f]["s2"]), 1e-9))
    return out


def null_clusters(args):
    """Smallest cluster P of smooth pure noise in `mask`, for a T field of `df`, at two heights: a check of cluster_table."""
    seed, n, mask, df, fwhm = args
    rng, out = np.random.default_rng(seed), []
    for _ in range(n):
        z = np.array([gaussian_filter(rng.standard_normal(mask.shape), np.asarray(fwhm) / 2.3548)[mask] for _ in range(df + 1 if df < 30 else 1)])
        t = z.mean(0) / (z.std(0, ddof=1) / np.sqrt(len(z))) if df < 30 else z[0] / z[0].std()
        out.append([min([c["p_fwe"] for c in cluster_table(t, mask, df, fwhm, u)[0]] or [1.0]) for u in (stats.t.isf(.001, df), 1.0)])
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
    r = raw[inside].astype("f8")
    tsnr["drift removed (variant)"] = float(np.mean(r.mean(1) / np.maximum((r - r @ (q := np.linalg.qr(_drifts(r.shape[1]))[0]) @ q.T).std(1, ddof=1), 1e-6)))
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
    return resample_series(x, im.affine, prep["mats"], warp, box, brain=brain)[brain[box]]


def gift_mask(series):
    """GIFT's default mask: voxels above the mean of the first volume in every bat. The mean is over the whole
    grid with zeros outside the brain mask, which is how the noise runs were deposited."""
    return np.all([y[:, 0] > y[:, 0].sum() / np.prod(SHAPE) for y in series], 0)


_SERIES = {}      # shared with forked workers: normalization -> bat -> brain voxels x time


def ica_run(args):
    """Group ICA of the bats in `bats` (from _SERIES[norm]), with GIFT's mask for those bats. Each voxel's slope, sines
    and cosines are removed first ("voxelwise time course detrending", Methods) unless `detrend` is False."""
    norm, bats, seed, brain_xyz, detrend = args
    s = [_SERIES[norm][b] for b in bats]
    m = gift_mask(s)
    g = group_ica([reduce_subject(detrend_voxels(y[m]) if detrend else np.asarray(y[m])) for y in s], seed)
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


CLAIM_PAIRS = {      # pairs of each correlation claim, with the paper's mean and the claims file's tolerance
    "fig3-acc-pcc-rsc-connectivity": [("ACC", "PCC-RSC-IC-Hpc", .3029, .21)],
    "fig3-acc-lapc-connectivity": [("ACC", "LAPC", .2803, .12)],
    "fig3-strongest-correlations": [("PCC-RSC-IC-Hpc", "IC-SC", .4838, .21), ("ACC", "PCC-PPC-RAC", .4086, .16)],
    "fig3-dmln-auditory-networks": [("PCC-RSC-IC-Hpc", "PCC-PPC-RAC", .2782, .16), ("PCC-RSC-IC-Hpc", "BG-Hpc-LAC", .2631, .16),
                                    ("ACC", "BG-Hpc-LAC", .1881, .1), ("ACC", "IC-SC", .1284, .09)],
    "fig3-pcc-rsc-lapc": [("PCC-RSC-IC-Hpc", "LAPC", .1296, .12)],
    "fig3-midcc-amy-correlations": [("MidCC-Amy", "LAPC", .1823, .09), ("MidCC-Amy", "RAPC", .1451, .12),
                                    ("MidCC-Amy", "BG", .1185, .11), ("MidCC-Amy", "IC-SC", -.1856, .09)],
    "fig3-left-networks-not-interconnected": [("PCC-PPC-RAC", "BG-Hpc-LAC", .2336, .18), ("PCC-PPC-RAC", "LAPC", .1897, .17),
                                              ("BG-Hpc-LAC", "LAPC", -.0196, 9.)],
    "fig3-icsc-bghpclac-connectivity": [("IC-SC", "BG-Hpc-LAC", .2305, .11)]}


def judge(g, claim, limit=15.0, supply=None):
    """The outcomes the claim's criterion allows for one ICA run. A pair whose network was not found is unknown: it is
    given the paper's value and a strong opposite one in turn, and every outcome that can follow is returned. With
    `supply` (pair -> values of (mean z, P, survives FDR) from runs that find both networks), those are tried instead."""
    import itertools
    l, (ci, cj, m, p, f) = g["labels"]["peak"], all_pairs(g)
    look = {frozenset((int(a), int(b))): (z, q, bool(k)) for a, b, z, q, k in zip(ci, cj, m, p, f)}
    spec, known, top = CLAIM_PAIRS[claim], [], sorted(m)[-2]
    for a, b, v, t in spec:
        ok = found(l[a], limit) and found(l[b], limit)
        known.append([look[frozenset((l[a]["comp"], l[b]["comp"]))]] if ok else (supply or {}).get((a, b)) or [(v, 1e-4, True), (-np.sign(v) * .5, 1e-4, True), (v, .5, False), (-.5, .5, False), (.5, .5, False)])
    out = set()
    for r in itertools.product(*known):
        z, q, k = map(np.array, zip(*r))
        v, t = np.array([s[2] for s in spec]), np.array([s[3] for s in spec])
        near, sig = np.abs(z - v) <= t, q < .05
        if claim == "fig3-acc-pcc-rsc-connectivity" or claim == "fig3-pcc-rsc-lapc":
            full, part = near[0] and z[0] > 0 and sig[0], near[0] and z[0] > 0
        elif claim in ("fig3-acc-lapc-connectivity", "fig3-icsc-bghpclac-connectivity"):
            full, part = near[0] and k[0], z[0] > 0 and sig[0]
        elif claim == "fig3-strongest-correlations":
            full, part = near.all() and k.all() and (z >= top).all(), near.all() and sig.all()
        elif claim == "fig3-dmln-auditory-networks":
            full, part = near.all() and sig.all() and k[:3].all(), ((z > 0) & sig).sum() >= 2
        elif claim == "fig3-midcc-amy-correlations":
            ends = [0, 3]
            full, part = near.all() and sig.all() and k[ends].all(), (np.sign(z) == np.sign(v))[ends].all() and sig[ends].all()
        else:
            order = z[2] < min(z[0], z[1])
            full, part = near[:2].all() and sig[:2].all() and not sig[2] and order, order
        out.add("reproduced" if full else "partial" if part else "not reproduced")
    return sorted(out), sum(found(l[a], limit) and found(l[b], limit) for a, b, _, _ in spec)


def supplied(runs, claim):
    """For `judge`: each pair of the claim in every run that finds both of its networks."""
    out = {}
    for g in runs:
        l, (ci, cj, m, p, f) = g["labels"]["peak"], all_pairs(g)
        look = {frozenset((int(a), int(b))): (float(z), float(q), bool(k)) for a, b, z, q, k in zip(ci, cj, m, p, f)}
        for a, b, _, _ in CLAIM_PAIRS[claim]:
            if found(l[a]) and found(l[b]):
                out.setdefault((a, b), []).append(look[frozenset((l[a]["comp"], l[b]["comp"]))])
    return out


def judge_negative(g, limit=15.0, runs=()):
    """fig3-cgcn-mgb-negative: the mean of each network's correlations over (a) its pairs with P < 0.05, (b) all 14.
    A network that was not found may have either sign, or, with `runs`, the means it has in those that find it."""
    import itertools
    l, (ci, cj, m, p, _) = g["labels"]["peak"], all_pairs(g)
    r = {}
    for n in ("CG-CN-LL", "MGB-Dien"):
        k = (ci == l[n]["comp"]) | (cj == l[n]["comp"])
        s = k & (p < .05)
        r[n] = dict(found=found(l[n], limit), a=float(m[s].mean()) if s.any() else np.nan, n=int(s.sum()), b=float(m[k].mean()))
    names = {0: "not reproduced", 1: "partial", 2: "reproduced"}
    others = [judge_negative(q, limit)[1] for q in runs]
    options = [[(v["a"], v["b"])] if v["found"] else [(o[n]["a"], o[n]["b"]) for o in others if o[n]["found"]] or [(-1, -1), (1, 1)]
               for n, v in r.items()]
    out = {max(sum(v[k] < 0 for v in combo) for k in (0, 1)) for combo in itertools.product(*options)}
    return [names[i] for i in sorted(out)], r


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


# ---------------------------------------------------------------- every claim judged on one run, for the repeats of N3
# A "preparation" is a dict: g (an ICA run), series (its bats' voxel series, in order), cn (its cochlear nucleus ROIs).
OVERLAPS = ((2, 3), (2, 7), (3, 7), (2, 3, 7))
NUMBERED = {2: "PCC-RSC-IC-Hpc", 3: "MidCC-Amy", 7: "PCC-PPC-RAC"}
CENTRES = ("centre of mass, T-a", "centre of mass, T-b", "lowest Z highest")
FIVE = {"PCC-RSC-IC-Hpc": True, "MidCC-Amy": True, "overlap 2+3": True, "PCC-PPC-RAC": False, "Te-OC-IC": False}      # Figure S24: True, at least half of the comparisons are specific


def overlap_centre(g, ids, how):
    """Where networks 2, 3 or 7 overlap, by the two readings of the criterion of figs23e-seed-overlap."""
    low = np.min([g["mean"][g["labels"]["peak"][NUMBERED[k]]["comp"]] for k in ids], 0)
    if how == "lowest Z highest":
        return g["xyz"][low.argmax()]
    q = low > {"centre of mass, T-a": 2, "centre of mass, T-b": 1}[how]
    return g["xyz"][q].mean(0) if q.any() else None


def prep_seeds(prep, xyz, target, radius=2.0, detrend=True):
    g = prep["g"]
    return seed_z(prep["series"], xyz, g["mask"], g["labels"]["peak"]["ACC"]["peak"], target, radius, detrend)


def occipital(prep, xyz, brain):
    """Seed analysis with controls over candidate positions in lateral occipital cortex: the outer 0.6 mm of the posterior
    dorsolateral brain, clear of every network found. For each target, specific comparisons of 16 for every pair of
    positions; None when a network was not found or the maps do not overlap."""
    from scipy.ndimage import binary_erosion
    g, l = prep["g"], prep["g"]["labels"]["peak"]
    reg = (brain & ~binary_erosion(brain, iterations=3))[brain] & (xyz[:, 1] <= -50) & (xyz[:, 2] >= 10) & (np.abs(xyz[:, 0]) >= 24)
    clear = np.zeros(len(xyz), bool)
    clear[g["mask"]] = (g["mean"][[l[n]["comp"] for n in NETWORKS if found(l[n])]] < 1).all(0)
    ctl = {s: np.array([prep_seeds(prep, xyz, c)[0] for c in xyz[reg & clear & (np.sign(xyz[:, 0]) == s)][::12]]) for s in (-1, 1)}
    out = {}
    for n in list(FIVE) + ["overlap 2+7", "overlap 3+7", "overlap 2+3+7"]:
        ids = tuple(int(k) for k in n.split()[1].split("+")) if n.startswith("overlap") else None
        if not all(found(l[q]) for q in ([NUMBERED[k] for k in ids] if ids else [n])):
            out[n] = None
            continue
        c = overlap_centre(g, ids, "centre of mass, T-b") if ids else l[n]["peak"]
        if c is None:
            out[n] = None
            continue
        t = prep_seeds(prep, xyz, c)[0] >= 2.3
        out[n] = (t & (ctl[-1] < 2.3)).sum(1)[:, None] + (t & (ctl[1] < 2.3)).sum(1)[None]
    return out, ctl, int((reg & clear).sum()), int(reg.sum())


def seed_facts(prep, xyz, brain):
    """What one preparation says of each seed claim, with 0.4 mm ROIs and detrended series: an outcome, or None when it
    lacks a network the claim needs. For figs24 and figs23cd, what it says of each ROI."""
    g, l = prep["g"], prep["g"]["labels"]["peak"]
    has = {n: found(l[n]) and found(l["ACC"]) for n in NETWORKS}
    cn = [prep_seeds(prep, xyz, prep["cn"][s]) for s in ("left", "right")]
    at = {n: prep_seeds(prep, xyz, l[n]["peak"]) for n in ("PCC-RSC-IC-Hpc", "MidCC-Amy", "PCC-PPC-RAC", "Te-OC-IC") if has[n]}
    spec = lambda t, k: int(((t[k] >= 2.3) & (cn[0][k] < 2.3) & (cn[1][k] < 2.3)).sum())
    near = lambda v, e, tol: abs(v - e) <= tol
    r = dict(a=None, b=None, e=None, cd={}, values={n: (float(t[0].mean()), spec(t, 0), int((t[0] < 2.3).sum())) for n, t in at.items()})
    if (t := at.get("PCC-RSC-IC-Hpc")) is not None:
        full = any(near(t[k].mean(), 2.83, .283) and spec(t, k) == 5 for k in (0, 1))
        part = any(t[k].mean() >= 2.3 and max(c[k].mean() for c in cn) < 2.3 for k in (0, 1))
        r["a"] = "reproduced" if full else "partial" if part else "not reproduced"
    if (t := at.get("MidCC-Amy")) is not None:
        full = any(near(t[k].mean(), 4.03, .403) and spec(t, k) == 7 for k in (0, 1)) and pair(g, "ACC", "MidCC-Amy")["p"] >= .05
        r["b"] = "reproduced" if full else "partial" if max(t[0].mean(), t[1].mean()) >= 2.3 else "not reproduced"
    if has["PCC-RSC-IC-Hpc"] and has["MidCC-Amy"]:
        full = part = False
        r["overlap"] = {}
        for how in CENTRES:
            z = {i: None if (c := overlap_centre(g, i, how)) is None else prep_seeds(prep, xyz, c) for i in OVERLAPS}
            if z[(2, 3)] is None:
                continue
            r["overlap"][how] = (float(z[(2, 3)][0].mean()), int((z[(2, 3)][0] >= 2.3).sum()))
            for k in (0, 1):
                m = {i: v[k].mean() for i, v in z.items() if v is not None}
                part |= m[(2, 3)] >= 2.3
                full |= near(m[(2, 3)], 4.25, .425) and spec(z[(2, 3)], k) == 7 and has["PCC-PPC-RAC"] and max(m, key=m.get) == (2, 3)
        r["e"] = "reproduced" if full else "partial" if part else "not reproduced"
    r["occipital"] = {n: None if v is None else bool((np.median(v) >= 8) == FIVE[n]) for n, v in occipital(prep, xyz, brain)[0].items() if n in FIVE}
    for n, v, count in (("PCC-PPC-RAC", .66, (7,)), ("Te-OC-IC", 1.32, (5, 6))):       # 8, and 6 or 7, of 9 bats, one bat fewer
        if n in at:
            low = [(at[n][k].mean() < 2.3) and (at[n][k] < 2.3).sum() > 4 for k in (0, 1)]
            r["cd"][n] = "partial" if any(low) else "not reproduced"
            if any(near(at[n][k].mean(), v, v / 10) and (at[n][k] < 2.3).sum() in count for k in (0, 1)):
                r["cd"][n] = "reproduced"
    return r


def _agree(values):
    """The one value a list agrees on, leaving out None; None when there is none or they differ."""
    v = {x for x in values if x is not None}
    return v.pop() if len(v) == 1 else None


def judge_run(g, facts, others, other_facts):
    """The outcome of every claim that rests on the networks of one run. What the run lacks is taken from the other
    preparations (`others`, their ICA runs, and `other_facts`), where they agree; otherwise the claim is blocked."""
    l, out = g["labels"]["peak"], {}
    top = [int(c) for c in np.argsort(-g["rez"])[:2]]
    ok = {n: found(l[n]) for n in NETWORKS}
    rez = {n: float(g["rez"][l[n]["comp"]]) for n in ("ACC", "PCC-RSC-IC-Hpc", "MidCC-Amy")}
    full = all(ok.values()) and all(abs(rez[n] - v) <= v / 10 for n, v in (("ACC", 11.7), ("PCC-RSC-IC-Hpc", 11.0), ("MidCC-Amy", 6.8)))
    part = ok["ACC"] and ok["PCC-RSC-IC-Hpc"] and {l["ACC"]["comp"], l["PCC-RSC-IC-Hpc"]["comp"]} == set(top)
    out["fig2a-fifteen-networks"] = "reproduced" if full else "partial" if part else "not reproduced"

    def side(n, th):
        x = g["xyz"][g["mean"][l[n]["comp"]] > th][:, 0]
        a, b = (x < 0).sum(), (x > 0).sum()
        return abs(a - b) / max(a + b, 1), abs(l[n]["peak"][0])
    three = ("ACC", "PCC-RSC-IC-Hpc", "MidCC-Amy")
    wins = {(n, th, q): ok[n] and ok[q] and all(u < v for u, v in zip(side(n, th), side(q, th))) for n in three for th in (2, 1) for q in ("LAPC", "RAPC")}
    out["results-top-three-midline-bilateral"] = "reproduced" if all(wins.values()) else "partial" if max(sum(wins[(n, th, "LAPC")] for n in three) for th in (2, 1)) >= 2 else "not reproduced"
    pk = g["mean"].argmax(1)
    n = {th: (g["maps"][:, np.arange(len(pk)), pk] > th).sum(0) for th in (2, 1)}
    for key, least in (("figs18-penetrance", 7), ("figs18-penetrance (at most two bats missing)", 6)):
        out[key] = "reproduced" if any(abs((v == 8).sum() - 10) <= 1 and v.min() >= least for v in n.values()) else "not reproduced"
    _, _, m, p, f = all_pairs(g)
    c = [int(((p < .05) & (m > 0)).sum()), int(((p < .05) & (m < 0)).sum()), int((f & (m > 0)).sum()), int((f & (m < 0)).sum())]
    full = all(abs(a - b) <= b / 10 for a, b in zip(c, (24, 13, 10, 6)))
    out["fig3-correlation-counts"] = "reproduced" if full else "partial" if c[0] > c[1] and c[2] > c[3] else "not reproduced"
    for claim in CLAIM_PAIRS:
        o = judge(g, claim)[0]
        if len(o) > 1:
            o = judge(g, claim, supply=supplied(others, claim))[0]
        out[claim] = o[0] if len(o) == 1 else "blocked"
    o = judge_negative(g)[0]
    if len(o) > 1:
        o = judge_negative(g, runs=others)[0]
    out["fig3-cgcn-mgb-negative"] = o[0] if len(o) == 1 else "blocked"
    for claim, k in (("figs23a-seed-pcc-rsc", "a"), ("figs23b-seed-midcc-amy", "b"), ("figs23e-seed-overlap", "e")):
        out[claim] = facts[k] or _agree([q[k] for q in other_facts]) or "blocked"
    cd = [facts["cd"].get(n) or _agree([q["cd"].get(n) for q in other_facts]) for n in ("PCC-PPC-RAC", "Te-OC-IC")]
    out["figs23cd-seed-below-threshold"] = "not reproduced" if "not reproduced" in cd else "blocked" if None in cd else "reproduced" if set(cd) == {"reproduced"} else "partial"
    five = [v if v is not None else _agree([q["occipital"][n] for q in other_facts]) for n, v in facts["occipital"].items()]
    yes, unknown = sum(v is True for v in five), sum(v is None for v in five)
    out["figs24-seed-occipital-control"] = "reproduced" if yes == 5 else "partial" if yes >= 3 else "blocked" if yes + unknown >= 3 else "not reproduced"
    return out, dict(peaks=rez, counts=c, penetrance={th: (int((v == 8).sum()), int(v.min())) for th, v in n.items()})
