"""Loading, preprocessing, seed connectivity and SPM-style cluster inference for OPENNEURO:ds003114, snapshot 1.0.1
(Wang et al. 2020, PLoS ONE 15(8), e0237032, doi:10.1371/journal.pone.0237032).

Everything is read into memory from openneuro:ds003114/1.0.1; the only files written are the registration
transforms ANTs makes, in a temporary directory that is removed.

Where the parameters come from
- Claims file, "SHARED IMAGING METHOD" (citing Methods, Preprocessing): order of steps, Friston 24 regressors, white
  matter and CSF signals, linear and quadratic trends, 4 mm FWHM smoothing, 0.001 to 0.08 Hz, seeds of 6 mm radius.
- Methods, Image acquisition: the first ten volumes are discarded.
- Claims file, O1 to O4: the readings that are run (cluster-forming threshold, normalisation, covariates, ROI pairs).
- Substitution (a deviation): SPM8 and DPABI need MATLAB, which a locked Python environment cannot hold. Slice timing,
  realignment, coregistration, regression, smoothing, filtering, the regressions and the cluster inference are written here after SPM's
  algorithms; the nonlinear registrations and the segmentation are made with ANTs in place of SPM's.
- Standard choices the paper does not state (claims file, O7): slice timing to the slice acquired in the middle of the
  TR; 3 mm grid of 61 x 73 x 61 voxels (all printed peaks are multiples of 3 mm); white matter and CSF masks from
  SPM8's tissue priors at 0.9 and 0.7, and analysis mask from SPM's brain prior at 0.5 (these are DPABI's own
  masks); Fisher Z maps; no global signal regression.
"""
import functools
import gzip
import io
import os
import tarfile
import tempfile
import zlib

os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import ndimage as ndi
from scipy import stats
from scipy.special import gamma

DATASET, VERSION = "ds003114", "1.0.1"          # openneuro:ds003114/1.0.1
REG_SEED = zlib.crc32(b"wang-2020-ovarian/registration") % 2**31   # ANTs' sampling of voxels for its metric
SPM = "https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8/"
TEMPLATE = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
AAL_URL = "https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz"

TR, DROP = 2.0, 10
GRID = np.array([[-3., 0, 0, 90], [0, 3, 0, -126], [0, 0, 3, -72], [0, 0, 0, 1]])
SHAPE = (61, 73, 61)
SEEDS = {"VTA": (0, -15, -12), "R SN": (12, -12, -12), "L SN": (-12, -12, -12)}
TARGETS = {"L OFC": (-3, 51, -6), "R dlPFC": (45, 42, 27)}
# The deciding series and its variants: another filter band, smaller spheres, and the global signal partialled out. The
# paper names no global signal regression; the last is a check on how specific an effect is, not a reading of the paper.
BANDS = {"main": (0.001, 0.08), "0.01-0.08": (0.01, 0.08), "27 voxels": (0.001, 0.08), "no global": (0.001, 0.08)}


# ---------------------------------------------------------------- reading

def get(url):
    for attempt in range(5):
        try:
            r = requests.get(url, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if attempt == 4:
                raise


@functools.lru_cache
def files():
    """The snapshot's files, {name: {size, id, url}}; the addresses are pinned to the snapshot."""
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size directory id urls } } }'
    for attempt in range(5):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q % (DATASET, VERSION)}, timeout=120)
        if r.ok and r.json().get("data"):
            break
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
            for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def participants():
    d = pd.read_csv(io.BytesIO(get(files()["participants.tsv"]["url"])), sep="\t")
    return d.rename(columns={"participant_id": "sub", "Progesterone (pg/ml)": "PROG", "Estrogen (pg/ml)": "E2",
                             "BAS-rewards": "BASr", "BAS-drive": "BASd", "BAS-fun seeking": "BASf"})


def nifti(content):
    if content[:2] == b"\x1f\x8b":
        content = gzip.decompress(content)
    return nib.Nifti1Image.from_bytes(content)


def bold_name(sub):
    return f"{sub}/func/{sub}_task-rest_bold.nii.gz"


def t1_name(sub):
    return f"{sub}/anat/{sub}_T1w.nii.gz"


def grid_xyz():
    ijk = np.indices(SHAPE).reshape(3, -1)
    return GRID[:3, :3] @ ijk + GRID[:3, 3:]


def on_grid(img, order=1):
    """An MNI image sampled on the 3 mm grid."""
    a = np.linalg.inv(img.affine)
    v = a[:3, :3] @ grid_xyz() + a[:3, 3:]
    return ndi.map_coordinates(np.asarray(img.dataobj, float), v, order=order).reshape(SHAPE)


@functools.lru_cache
def masks():
    p = {k: on_grid(nifti(get(SPM + f))) for k, f in dict(
        wm="toolbox/OldSeg/white.nii", csf="toolbox/OldSeg/csf.nii", brain="toolbox/FieldMap/brainmask.nii").items()}
    return dict(wm=p["wm"] > 0.9, csf=p["csf"] > 0.7, brain=p["brain"] > 0.5,
                wide=ndi.binary_dilation(p["brain"] > 0.5, iterations=3))


def sphere(centre, radius=6.0, edge=True):
    """Voxels within the radius: 33 of the 3 mm grid, or 27 without those whose centre is exactly at 6 mm (edge=False).
    The paper prints 28, which no sphere centred on a voxel of this grid holds."""
    d = np.linalg.norm(grid_xyz() - np.array(centre, float)[:, None], axis=0)
    return (d <= radius + 1e-6 if edge else d < radius - 1e-6).reshape(SHAPE)


@functools.lru_cache
def aal():
    """AAL labels on the 3 mm grid and their names (Tzourio-Mazoyer et al. 2002), which the paper names regions with."""
    with tarfile.open(fileobj=io.BytesIO(get(AAL_URL))) as t:
        names = {os.path.basename(m.name): m for m in t.getmembers() if m.isfile()}
        img = nifti(t.extractfile(next(m for n, m in names.items() if n.upper().startswith("ROI_MNI_V4.NII"))).read())
        txt = t.extractfile(names["ROI_MNI_V4.txt"]).read().decode()
    lab = {int(r.split()[2]): r.split()[1] for r in txt.splitlines() if len(r.split()) >= 3}
    return on_grid(img, order=0).round().astype(int), lab


# ---------------------------------------------------------------- time series steps

def slice_timing(y, times, ref):
    """Shift each slice (3rd axis) to the reference time by a phase shift, as spm_slice_timing does (mirror padded)."""
    n = y.shape[-1]
    pad = np.concatenate([y, y[..., ::-1]], -1)
    f = np.fft.rfftfreq(2 * n, TR)
    F = np.fft.rfft(pad, axis=-1)
    shift = np.asarray(ref - np.asarray(times))[None, None, :, None]
    return np.fft.irfft(F * np.exp(2j * np.pi * f * shift), 2 * n, axis=-1)[..., :n].astype(np.float32)


def rigid(q):
    """Rigid matrix from 3 translations (mm) and 3 rotations (rad), as spm_matrix: T Rx Ry Rz."""
    T = np.eye(4); T[:3, 3] = q[:3]
    (a, b, c) = q[3:]
    X = np.eye(4); X[1:3, 1:3] = [[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]
    Y = np.eye(4); Y[0, 0] = Y[2, 2] = np.cos(b); Y[0, 2] = np.sin(b); Y[2, 0] = -np.sin(b)
    Z = np.eye(4); Z[:2, :2] = [[np.cos(c), np.sin(c)], [-np.sin(c), np.cos(c)]]
    return T @ X @ Y @ Z


def rigid_params(M):
    b = np.arcsin(np.clip(M[0, 2], -1, 1))
    return np.r_[M[:3, 3], np.arctan2(M[1, 2], M[2, 2]), b, np.arctan2(M[0, 1], M[0, 0])]


def realign(y, aff):
    """Least-squares rigid realignment (Friston et al. 1995, as spm_realign): to the first volume, then to the mean.
    Returns M (volume by 4 x 4), mapping world coordinates of the first volume's space to each volume."""
    vox = np.sqrt((aff[:3, :3] ** 2).sum(0))
    inv = np.linalg.inv(aff)
    sig = 5 / 2.3548 / vox
    sm = [ndi.spline_filter(ndi.gaussian_filter(y[..., i], sig), order=3, output=np.float32) for i in range(y.shape[-1])]
    ijk = np.stack(np.meshgrid(*[np.arange(2, s - 2, st) for s, st in zip(y.shape[:3], (2, 2, 1))], indexing="ij")
                   ).reshape(3, -1).astype(float)
    xyz = aff[:3, :3] @ ijk + aff[:3, 3:]

    def sample(c, M, pts):
        w = M[:3, :3] @ pts + M[:3, 3:]
        v = inv[:3, :3] @ w + inv[:3, 3:]
        return ndi.map_coordinates(c, v, order=3, prefilter=False, mode="nearest")

    def fit(ref, start):
        base = ref(xyz)
        keep = base > base.max() * 0.15
        pts, b = xyz[:, keep], base[keep]
        # derivative of the reference with respect to a small rigid motion of the points
        J = np.stack([(ref((lambda m: m[:3, :3] @ pts + m[:3, 3:])(rigid(e * h))) -
                       ref((lambda m: m[:3, :3] @ pts + m[:3, 3:])(rigid(-e * h)))) / (2 * h)
                      for e, h in zip(np.eye(6), [.5] * 3 + [.005] * 3)] + [b], 1)
        P = np.linalg.pinv(J)
        out, M = [], np.eye(4)
        for i, c in enumerate(sm):
            M = start[i] if start is not None else M
            for _ in range(20):
                d = P @ (sample(c, M, pts) - b)
                M = M @ np.linalg.inv(rigid(d[:6]))      # inverse compositional update
                if np.abs(d[:3]).max() < 1e-3 and np.abs(d[3:6]).max() < 1e-5:
                    break
            out.append(M)
        return out

    M = fit(lambda p: sample(sm[0], np.eye(4), p), None)
    M = fit(lambda p: np.mean([sample(c, m, p) for c, m in zip(sm, M)], 0), M)
    return np.array(M)


def friston24(q):
    prev = np.vstack([np.zeros(6), q[:-1]])
    return np.hstack([q, prev, q ** 2, prev ** 2])


def bandpass(y, low, high):
    """Ideal rectangular filter over time (axis 0), zero padded to a power of two, as DPABI's."""
    n = len(y)
    m = 2 ** int(np.ceil(np.log2(n)))
    f = np.fft.rfftfreq(m, TR)
    F = np.fft.rfft(y - y.mean(0), m, axis=0)
    F[(f < low) | (f > high)] = 0
    return np.fft.irfft(F, m, axis=0)[:n].astype(np.float32)


# ---------------------------------------------------------------- registration (ANTs)

def to_ants(data, aff):
    import ants
    lps = np.diag([-1., -1, 1, 1]) @ aff
    sp = np.sqrt((lps[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(data, np.float32), origin=tuple(lps[:3, 3]), spacing=tuple(sp),
                           direction=lps[:3, :3] / sp)


def coordinates(transforms, aff, shape, inverted=None):
    """World coordinates, in the image with this affine and shape, of every voxel of the 3 mm MNI grid."""
    import ants
    corner = np.array(aff)
    pad = 40                                                    # so that points outside the image keep coordinates
    corner[:3, 3] = aff[:3, 3] - aff[:3, :3] @ np.full(3, pad)
    big = tuple(np.array(shape) + 2 * pad)
    xyz = corner[:3, :3] @ np.indices(big).reshape(3, -1) + corner[:3, 3:]
    fixed = to_ants(np.zeros(SHAPE), GRID)
    return np.stack([ants.apply_transforms(fixed, to_ants(x.reshape(big), corner), transforms, interpolator="linear",
                                           whichtoinvert=inverted, defaultvalue=1e4).numpy().ravel() for x in xyz])


@functools.lru_cache
def templates():
    head, brain = (nifti(get(TEMPLATE + f)) for f in ("T1w.nii.gz", "desc-brain_mask.nii.gz"))
    spm = {k: nifti(get(SPM + f)) for k, f in dict(epi="toolbox/OldNorm/EPI.nii", csf="toolbox/OldSeg/csf.nii",
                                                   grey="toolbox/OldSeg/grey.nii", white="toolbox/OldSeg/white.nii").items()}
    return {k: (np.asarray(v.dataobj, np.float32), v.affine) for k, v in spm.items()} | dict(head=(np.asarray(head.dataobj, np.float32), head.affine),
                mask=(np.asarray(brain.dataobj, np.float32), brain.affine))


def coregister(ref, ref_aff, src, src_aff, start=np.zeros(6)):
    """Rigid matrix from the reference's world space (mean functional image) to the source's (T1), by normalised mutual
    information of a smoothed joint histogram and Powell's method at 4 and then 3 mm sampling, after spm_coreg. The images
    are of one session, so it starts from the positions in their headers. It draws no random numbers."""
    from scipy.optimize import minimize

    def scaled(v, aff):
        v = np.clip(v, 0, np.percentile(v[v > 0], 99.5))
        width = np.sqrt(np.maximum(3 ** 2 - (aff[:3, :3] ** 2).sum(0), 0)) / 2.3548
        v = ndi.gaussian_filter(v, width)
        return v * (63 / v.max())

    a, b = scaled(ref, ref_aff), scaled(src, src_aff)
    has = ndi.binary_erosion(np.asarray(ref) > 0)               # voxels removed by defacing are left out
    inv, vox = np.linalg.inv(src_aff), np.sqrt((ref_aff[:3, :3] ** 2).sum(0))
    q = np.array(start, float)
    for sep in (4.0, 3.0):
        g = np.stack(np.meshgrid(*[np.arange(0, n - 1, sep / v) for n, v in zip(ref.shape, vox)], indexing="ij")).reshape(3, -1)
        g = g[:, has[tuple(np.round(g).astype(int))]]
        va = ndi.map_coordinates(a, g, order=1)
        w = ref_aff[:3, :3] @ g + ref_aff[:3, 3:]

        def cost(x):
            M = inv @ rigid(np.r_[x[:3], x[3:] / 50])            # rotations in units of 1/50 rad, about 1 mm at 50 mm
            v = M[:3, :3] @ w + M[:3, 3:]
            vb = ndi.map_coordinates(b, v, order=1, mode="constant", cval=-1)
            ok = vb >= 0
            h = ndi.gaussian_filter(np.histogram2d(va[ok], vb[ok], bins=64, range=((0, 63.01), (0, 63.01)))[0], 1.8) + 1e-12
            h /= h.sum()
            ent = lambda p: -(p * np.log(p)).sum()
            return -(ent(h.sum(0)) + ent(h.sum(1))) / ent(h)

        x = minimize(cost, np.r_[q[:3], q[3:] * 50], method="Powell", options=dict(xtol=0.02, ftol=1e-6)).x
        q = np.r_[x[:3], x[3:] / 50]
    return rigid(q)


def seed_ants(seed=REG_SEED):
    """Seeds the registrations that follow. antspyx 0.6.3 accepts `random_seed` in `registration` and ignores it; only
    this setting reaches ANTs."""
    import ants
    ants.config.set_ants_deterministic(on=True, seed_value=seed)


def warp_t1(T1):
    """Reading (a) of O2, the T1-derived deformation to MNI space. In place of SPM8's unified segmentation: bias
    correction, a first registration of the whole head to bring the template's brain mask to the subject, a second of
    the brain (ANTs SyN, cross-correlation), and a segmentation into
    three classes started from SPM's tissue priors. All at 2 mm (the functional voxels are
    3.4 x 3.4 x 4.2 mm)."""
    import ants
    tp = templates()
    head, mask = to_ants(*tp["head"]), to_ants(*tp["mask"])
    t1 = ants.resample_image(to_ants(np.asarray(T1.dataobj, np.float32), T1.affine), (2, 2, 2))
    t1 = ants.n4_bias_field_correction(t1, shrink_factor=3, convergence=dict(iters=[20, 20], tol=1e-4))
    first = ants.registration(head, t1, "SyN", reg_iterations=(40, 20, 0))
    inside = ants.apply_transforms(t1, mask, first["invtransforms"], whichtoinvert=[True, False]) > 0.5
    brain = t1 * inside
    second = ants.registration(ants.crop_image(head * mask, mask), ants.crop_image(brain, inside), "SyN",
                               syn_metric="CC", syn_sampling=2, reg_iterations=(40, 20, 5))
    priors = [ants.apply_transforms(t1, to_ants(*tp[k]), second["invtransforms"], whichtoinvert=[True, False])
              for k in ("csf", "grey", "white")]
    top = np.percentile(brain.numpy()[inside.numpy() > 0], 99.5)
    seg = ants.atropos(brain * (brain < top) + top * inside * (brain >= top), inside, i=priors, priorweight=0.25,
                       c="[5,0]", m="[0.1,1x1x1]", r=0)    # r=0: a constant seed
    affine = ants.read_transform(second["fwdtransforms"][1])
    return dict(t1=t1, brain=brain, warp=second["fwdtransforms"], affine=affine, gm=seg["probabilityimages"][1],
                wm=seg["probabilityimages"][2], brain_ml=float(inside.sum() * 8 / 1000))


def warp_epi(mean, aff):
    """Reading (c) of O2, the mean functional image to SPM's EPI template. The mean image is bias corrected and
    smoothed at 8 mm, as SPM's old normalisation smooths its source, and only a coarse warp is allowed. The affine
    maximises gradient correlation. These settings were chosen on tissue overlap and on `z_offset`, not on any claim."""
    import ants
    epi = ants.resample_image(to_ants(*templates()["epi"]), (3, 3, 3))
    flat = ants.n4_bias_field_correction(mean, shrink_factor=2).numpy()
    smooth = to_ants(ndi.gaussian_filter(flat, 8 / 2.3548 / np.sqrt((aff[:3, :3] ** 2).sum(0))), aff)
    return ants.registration(epi, smooth, "SyN", aff_metric="GC", reg_iterations=(40, 20, 0), flow_sigma=6)["fwdtransforms"]


@functools.lru_cache
def _template_t1():
    head = on_grid(nib.Nifti1Image(*templates()["head"]))
    return head, ndi.binary_erosion(masks()["brain"], iterations=2)


def z_offset(mean):
    """Check of a normalisation: the shift along z (mm, steps of 3) at which a normalised mean functional image shares
    most mutual information with the T1 template inside the brain. It should be 0."""
    head, inner = _template_t1()
    top = np.percentile(mean[masks()["brain"]], 99.5)

    def nmi(v):
        h = ndi.gaussian_filter(np.histogram2d(np.clip(v[inner], 0, top), head[inner], 48)[0], 1) + 1e-9
        h /= h.sum()
        ent = lambda p: -(p * np.log(p)).sum()
        return (ent(h.sum(0)) + ent(h.sum(1))) / ent(h)

    steps = range(-12, 13, 3)
    return steps[int(np.argmax([nmi(ndi.shift(mean, (0, 0, k / 3), order=1)) for k in steps]))]


def prepare(sub):
    """Read a run, drop ten volumes, correct slice timing, realign. Returns the series, its affine and the
    fraction of voxels that are zero."""
    img = nifti(get(files()[bold_name(sub)]["url"]))
    side = requests.get(files()[bold_name(sub).replace(".nii.gz", ".json")]["url"], timeout=120).json()
    y = np.asarray(img.dataobj, np.float32)[..., DROP:]
    times = np.array(side["SliceTiming"])
    empty = float((y[..., 100] == 0).mean())             # voxels set to zero, by defacing for the most part
    y = slice_timing(y, times, np.sort(times)[len(times) // 2])
    return y, img.affine, empty


def connectivity(y, aff, M, q, xyz, bands=("main",)):
    """Resample to the MNI grid, regress, smooth, filter, and correlate with the seeds. `xyz` are the coordinates of
    the grid in the space of the first volume. Realignment and normalisation are applied in one interpolation; as the
    regression and filter act on time and the smoothing on space, applying them in MNI space changes nothing but the
    voxels the white matter and CSF signals come from."""
    mk = masks()
    wide = mk["wide"].ravel()
    pts, inv = xyz[:, wide], np.linalg.inv(aff)
    lim = np.array(y.shape[:3])[:, None] - 1
    v0 = inv[:3, :3] @ pts + inv[:3, 3:]
    covered = ((v0 >= 0) & (v0 <= lim)).all(0)
    n = y.shape[-1]
    Y = np.empty((n, wide.sum()), np.float32)
    for i in range(n):
        A = inv @ M[i]
        v = A[:3, :3] @ pts + A[:3, 3:]
        Y[i] = ndi.map_coordinates(y[..., i], v, order=3, mode="nearest")
    mean = Y.mean(0)
    covered &= mean > 0.05 * np.median(mean[mk["brain"][mk["wide"]]])      # voxels without signal (outside, or cut away)
    t = np.linspace(-1, 1, n)
    wm, csf = mk["wm"].ravel()[wide] & covered, mk["csf"].ravel()[wide] & covered
    X = np.column_stack([friston24(q), Y[:, wm].mean(1), Y[:, csf].mean(1), np.ones(n), t, t ** 2])
    X = X / np.abs(X).max(0).clip(1e-12)
    Y -= X @ (np.linalg.pinv(X) @ Y)
    box, sig = np.zeros(SHAPE, np.float32), 4 / 2.3548 / 3
    for i in range(n):
        box[mk["wide"]] = Y[i]
        Y[i] = ndi.gaussian_filter(box, sig)[mk["wide"]]
    out = dict(covered=np.zeros(SHAPE, bool), mean=np.zeros(SHAPE, np.float32), z={}, roi={})
    out["covered"][mk["wide"]], out["mean"][mk["wide"]] = covered, mean
    std = lambda a: (a - a.mean(0)) / a.std(0).clip(1e-12)
    for b in bands:
        ball = {k: sphere(c, edge=b != "27 voxels")[mk["wide"]] & covered for k, c in {**SEEDS, **TARGETS}.items()}
        F = bandpass(Y, *BANDS[b])
        S = {k: F[:, w].mean(1) if w.any() else np.full(n, np.nan) for k, w in ball.items()}   # nan: no signal there
        Fz = std(F)
        whole = std(F[:, mk["brain"].ravel()[wide] & covered].mean(1))      # the global signal
        rg = whole @ Fz / n
        for s in SEEDS:
            r = std(S[s]) @ Fz / n
            if b == "no global":                                            # partial correlation given the global signal
                sg = whole @ std(S[s]) / n
                r = (r - sg * rg) / np.sqrt((1 - sg ** 2) * (1 - rg ** 2)).clip(1e-6)
            z = np.arctanh(np.clip(r, -0.999999, 0.999999))
            vol = np.zeros(SHAPE, np.float32)
            vol[mk["wide"]] = z
            out["z"][b, s] = vol
            for g in TARGETS:
                out["roi"][b, s, g, "a"] = float(z[ball[g]].mean()) if ball[g].any() else np.nan
                out["roi"][b, s, g, "b"] = float(np.arctanh(np.corrcoef(S[s], S[g])[0, 1]))
    return out


def length_y(xyz):
    """Check of a normalisation: how many mm of the functional image one mm of the MNI grid covers from back to front,
    median over the brain. An image stretched to fill the template gives a small value."""
    step = np.linalg.norm(np.diff(xyz.reshape((3,) + SHAPE), axis=2), axis=0) / GRID[1, 1]
    return float(np.median(step[masks()["brain"][:, 1:] & masks()["brain"][:, :-1]]))


def first_pass(sub, seed=REG_SEED):
    """Everything for one participant except the group-template reading (b): readings (a) and (c) of O2. `gap` is the
    distance (mm) between the places in the functional image that (a) and (c) read for each voxel of the grid."""
    import ants
    seed_ants(seed)
    with tempfile.TemporaryDirectory() as tmp:
        tempfile.tempdir = tmp
        try:
            y, aff, empty = prepare(sub)
            M = realign(y, aff)
            q = np.array([rigid_params(m @ np.linalg.inv(M[0])) for m in M])
            step = y.shape[-1] // 40
            mean = np.mean([ndi.affine_transform(y[..., i], np.linalg.inv(aff) @ M[i] @ aff, order=1)
                            for i in range(0, y.shape[-1], step)], 0)
            t = warp_t1(nifti(get(files()[t1_name(sub)]["url"])))
            t1 = t["t1"]
            t1_aff = np.eye(4)
            t1_aff[:3, :3] = np.diag([-1., -1, 1]) @ t1.direction * np.array(t1.spacing)
            t1_aff[:3, 3] = np.diag([-1., -1, 1]) @ np.array(t1.origin)
            to_bold = np.linalg.inv(coregister(mean, aff, t1.numpy(), t1_aff))
            move = lambda xyz: to_bold[:3, :3] @ xyz + to_bold[:3, 3:]
            mean = to_ants(mean, aff)
            e = warp_epi(mean, aff)
            shape = y.shape[:3]
            out = dict(sub=sub, empty=empty, M=M, q=q, aff=aff, brain_ml=t["brain_ml"], to_bold=to_bold)
            xa, xc = move(coordinates(t["warp"], t1_aff, t1.shape)), coordinates(e, aff, shape)
            out["a"] = connectivity(y, aff, M, q, xa, tuple(BANDS))
            out["c"] = connectivity(y, aff, M, q, xc)
            out["gap"] = np.linalg.norm(xc - xa, axis=0).reshape(SHAPE).astype(np.float32)
            out["length_y"] = {k: length_y(x) for k, x in (("a", xa), ("c", xc))}
            grid = to_ants(np.zeros(SHAPE), GRID)
            for k in ("gm", "wm"):          # affine to MNI only, the start of the group template
                out[k] = ants.apply_transforms(grid, t[k], t["warp"][1:]).numpy().astype(np.float32)
            out["gm_warped"] = ants.apply_transforms(grid, t["gm"], t["warp"]).numpy().astype(np.float32)
            t2b = move(coordinates(t["warp"][1:], t1_aff, t1.shape))      # affine space to functional space
            out["affine_xyz"] = t2b.astype(np.float32)
            return out
        finally:
            tempfile.tempdir = None


# Reading (b) of O2, DARTEL. In its place: a template of the group's own grey and white matter, made by registering
# every participant's affinely aligned maps to their mean three times, then an affine from it to SPM's tissue prior.

def _to_template(args):
    import ants
    seed_ants()
    gm, wm, tgm, twm, keep = args
    tmp = tempfile.mkdtemp()
    tempfile.tempdir = tmp
    try:
        T, W = to_ants(tgm, GRID), to_ants(twm, GRID)
        g, w = to_ants(gm, GRID), to_ants(wm, GRID)
        r = ants.registration(T, g, "SyNOnly", initial_transform="Identity", syn_metric="meansquares", syn_sampling=0,
                              reg_iterations=(30, 20, 10), multivariate_extras=[("meansquares", W, w, 1, 0)])
        warp = r["fwdtransforms"][:1]
        out = [ants.apply_transforms(T, x, warp).numpy().astype(np.float32) for x in (g, w)]
        if keep:
            out.append(ants.image_read(warp[0]).numpy().astype(np.float32))
        return out
    finally:
        tempfile.tempdir = None
        import shutil
        shutil.rmtree(tmp, ignore_errors=True)


def group_template(results, pool, rounds=3):
    """Adds each participant's displacement field to the template under 'field'; returns the template and its affine."""
    import ants
    seed_ants()
    gm, wm = np.mean([r["gm"] for r in results], 0), np.mean([r["wm"] for r in results], 0)
    for i in range(rounds):
        out = pool.map(_to_template, [(r["gm"], r["wm"], gm, wm, i == rounds - 1) for r in results], chunksize=1)
        gm, wm = np.mean([o[0] for o in out], 0), np.mean([o[1] for o in out], 0)
    for r, o in zip(results, out):
        r["field"], r["gm_group"] = o[2], o[0]
    prior = on_grid(nifti(get(SPM + "toolbox/OldSeg/grey.nii"))).astype(np.float32)
    aff = ants.registration(to_ants(prior, GRID), to_ants(gm, GRID), "Affine")["fwdtransforms"]
    return gm, wm, ants.read_transform(aff[0]).parameters, ants.read_transform(aff[0]).fixed_parameters


def second_pass(args):
    """Connectivity under reading (b): re-reads the run and applies the motion estimates of the first pass."""
    r, parameters, centre = args
    y, aff, _ = prepare(r["sub"])
    lps = np.diag([-1., -1, 1])
    p = lps @ grid_xyz()                                                  # MNI grid points, LPS
    A, t, c = np.reshape(parameters[:9], (3, 3)), np.asarray(parameters[9:]), np.asarray(centre)
    p = A @ (p - c[:, None]) + c[:, None] + t[:, None]                    # to the group template
    inv = np.linalg.inv(GRID)
    vox = lambda q: inv[:3, :3] @ (lps @ q) + inv[:3, 3:]
    at = lambda vol, v: ndi.map_coordinates(vol, v, order=1, mode="nearest")
    p = p + np.stack([at(r["field"][..., k], vox(p)) for k in range(3)])  # to the participant's affine space
    v = vox(p)
    xyz = np.stack([at(x.reshape(SHAPE), v) for x in r["affine_xyz"]])    # to the functional space
    return r["sub"], connectivity(y, aff, r["M"], r["q"], xyz)


def run_all(subs, workers=4):
    """Every reading of O2 for these participants, {sub: {"a", "b", "c": connectivity, "q": motion, ...}}, the
    template fit, and one participant again with another seed for the registrations."""
    import multiprocessing as mp
    with mp.get_context("spawn").Pool(workers, maxtasksperchild=6) as pool:
        first = pool.starmap(first_pass, [(s,) for s in subs] + [(s, REG_SEED + 1000) for s in subs[1:2]], chunksize=1)
        results, again = first[:len(subs)], first[len(subs):]
        gm, _, parameters, centre = group_template(results, pool)
        R = {r["sub"]: r for r in results}
        for s, b in pool.imap_unordered(second_pass, [(r, parameters, centre) for r in results]):
            R[s]["b"] = b
    for r in results:
        r["template_fit"] = float(np.corrcoef(r["gm_group"].ravel(), gm.ravel())[0, 1])
        for k in ("field", "affine_xyz", "wm"):
            del r[k]
    return R, {r["sub"]: r for r in again}
