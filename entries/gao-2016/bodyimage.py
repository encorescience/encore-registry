"""Loading, preprocessing and measures for OPENNEURO:ds000213 (Gao et al. 2016), snapshot 00002.

Images are streamed into memory from the snapshot's pinned addresses; nothing is written to disk.

Where each parameter comes from:
- The claims file (criteria of `wholebrain-perceptive-both-groups` and `roi-acc-group-effect`, which cite the
  paper's "Imaging data analysis"): the order realignment, co-registration to the participant's anatomical image,
  normalisation, 3 x 3 x 3 mm voxels, 6 mm FWHM smoothing; one predictor per condition, 14 s blocks convolved with a
  canonical response; the two processing readings (a) no added step and (b) high-pass filter and six motion
  parameters; random-effects group maps, two-sided, FDR 0.05, clusters of at least 10 voxels; the ROI centres,
  the readings of "10 mm" as radius or diameter; percent signal change, z-scores as a variant.
- Standard choices (stated as such in the attempt record, as the paper does not give them): the realignment cost
  (least squares, volumes smoothed by 5 mm), mutual information for the co-registration, affine plus symmetric
  diffeomorphic normalisation to the ICBM152 2009a template that ships inside nilearn (an affine-only
  normalisation, closer to BrainVoyager's piecewise linear Talairach transform, is a variant), a 128 s cosine
  high-pass filter, the difference of two gamma functions with peaks near 5 and 15 s as canonical response, the
  Benjamini-Hochberg FDR over the voxels of the template's brain mask that have signal in every participant
  (the paper does not name its mask), and clusters joined by faces.
- Coordinates: the paper's Talairach coordinates are converted to MNI space with the inverse of the pooled
  icbm2tal transform of Lancaster et al. (2007), Hum Brain Mapp 28:1194.
The processing draws no random numbers: the registrations use every voxel, not a random sample. Two runs of a participant
on one machine are identical; full runs at different times have differed in the third decimal of the registration
measures, which moves an F value of the ROI analysis by a few per cent. The one use of
random numbers is `noise_share`, a reference for how much of pure noise a schedule explains; its generator is given.
"""
import gzip
import json
import urllib.request

import nibabel as nib
import numpy as np
import pandas as pd
import SimpleITK as sitk
from nilearn.datasets import load_mni152_brain_mask, load_mni152_template
from scipy import ndimage, stats

DATASET, SNAPSHOT = "ds000213", "00002"
TR = 2.0
TASK = "task-socialcomparison"
CONDITIONS = ["fat", "thin", "control"]
LABELS = {"fat_image": "fat", "thin_image": "thin", "scramble_image": "control"}
FWHM = 6.0
RAS2LPS = np.diag([-1.0, -1.0, 1.0, 1.0])

# Talairach centres (Methods, Imaging data analysis), right side; the left has the opposite x.
ROI_CENTRES = {"MPFC": (6, 48, 18), "IPL": (51, -30, 40), "EBA": (45, -65, 2), "FBA": (40, -43, -17),
               "DLPFC": (48, 7, 36), "ACC": (11, 23, 23), "AMYG": (29, -7, -20), "INS": (29, 19, 7)}
ROIS = {f"{side}_{name}": np.array([sign * c[0], c[1], c[2]], float)
        for name, c in ROI_CENTRES.items() for side, sign in (("L", -1), ("R", 1))}
# Lancaster et al. (2007), pooled ("other") MNI to Talairach transform.
ICBM_TO_TAL = np.array([[0.9357, 0.0029, -0.0072, -1.0423], [-0.0065, 0.9396, -0.0726, -1.3940],
                        [0.0103, 0.0752, 0.8967, 3.6475], [0, 0, 0, 1]])


def tal_to_mni(xyz):
    return apply_affine(np.linalg.inv(ICBM_TO_TAL), np.atleast_2d(np.asarray(xyz, float)))


def apply_affine(A, pts):
    return pts @ A[:3, :3].T + A[:3, 3]


# --- reading ---------------------------------------------------------------------------------------------------

def list_files():
    """filename -> {size, id, url} for every file of the pinned snapshot."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, SNAPSHOT))
    request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    for attempt in range(4):
        try:
            files = json.load(urllib.request.urlopen(request, timeout=60))["data"]["snapshot"]["files"]
            break
        except OSError:
            if attempt == 3:
                raise
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0]}
            for f in files if not f["directory"]}


def read_bytes(url):
    for attempt in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}),
                                          timeout=180).read()
        except OSError:
            if attempt == 3:
                raise


def read_table(files, name):
    import io
    return pd.read_csv(io.BytesIO(read_bytes(files[name]["url"])), sep="\t")


def read_image(files, name):
    return nib.Nifti1Image.from_bytes(gzip.decompress(read_bytes(files[name]["url"])))


# --- timing ----------------------------------------------------------------------------------------------------

def block_onsets(events):
    """{condition: onsets in s} as the events file gives them."""
    return {LABELS[k]: events.onset[events.trial_type == k].to_numpy(float) for k in LABELS}


def regular_onsets(events):
    """The same block order on the paper's schedule: 20 s of rest, then a block every 30 s (14 s and 16 s)."""
    blocks = events[events.trial_type.isin(LABELS)].sort_values("onset")
    times = 20.0 + 30.0 * np.arange(len(blocks))
    return {LABELS[k]: times[(blocks.trial_type == k).to_numpy()] for k in LABELS}


def canonical_response(dt=0.1, length=32.0):
    t = np.arange(0, length, dt)
    h = stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6
    return h / h.sum()


def predictors(onsets, n, dt=0.1, duration=14.0):
    """n x conditions, each the blocks convolved with the canonical response, sampled at the volume starts."""
    out = []
    for c in onsets:
        box = np.zeros(int(round((n * TR + 40) / dt)))
        for o in onsets[c]:
            box[int(round(o / dt)):int(round((o + duration) / dt))] = 1
        out.append(np.convolve(box, canonical_response(dt))[: len(box)][(np.arange(n) * TR / dt).round().astype(int)])
    return np.column_stack(out)


def cosines(n, cutoff=128.0):
    k = int(np.floor(2 * n * TR / cutoff))
    t = np.arange(n)
    return np.column_stack([np.cos(np.pi * (2 * t + 1) * j / (2 * n)) for j in range(1, k + 1)])


# --- realignment -----------------------------------------------------------------------------------------------

def rigid(p):
    """4 x 4 from three translations (mm) and three rotations (radians)."""
    cx, cy, cz, sx, sy, sz = *np.cos(p[3:]), *np.sin(p[3:])
    M = np.eye(4)
    M[:3, :3] = (np.array([[1, 0, 0], [0, cx, sx], [0, -sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
                 @ np.array([[cz, sz, 0], [-sz, cz, 0], [0, 0, 1]]))
    M[:3, 3] = p[:3]
    return M


def rigid_parameters(M):
    ry = np.arcsin(np.clip(M[0, 2], -1, 1))
    return np.array([*M[:3, 3], np.arctan2(M[1, 2], M[2, 2]), ry, np.arctan2(M[0, 1], M[0, 0])])


def realign(data, affine, iterations=12):
    """Rigid motion of every volume against the mean image, by least squares (inverse compositional
    Gauss-Newton, two passes: to the first volume, then to the mean of the realigned volumes).
    Returns 4 x 4 matrices mapping reference mm to the volume's mm, about the centre of the image."""
    n = data.shape[3]
    sigma = 5 / 2.3548 / np.sqrt((affine[:3, :3] ** 2).sum(0))
    smooth = [ndimage.gaussian_filter(data[..., t].astype(np.float32), sigma) for t in range(n)]
    centre = apply_affine(affine, (np.array(data.shape[:3]) - 1)[None] / 2)[0]
    C, Ci = np.eye(4), np.eye(4)
    C[:3, 3], Ci[:3, 3] = centre, -centre
    inv = np.linalg.inv(affine)
    mats = [np.eye(4)] * n
    reference = smooth[0]
    for sweep in range(2):
        mask = reference > 0.4 * np.percentile(reference, 95)
        mask[:2], mask[-2:], mask[:, :2], mask[:, -2:], mask[:, :, :1], mask[:, :, -1:] = [False] * 6
        ijk = np.argwhere(mask)[::3]
        mm = apply_affine(affine, ijk) - centre
        grad = np.stack([g[tuple(ijk.T)] for g in np.gradient(reference)], 1) @ inv[:3, :3]
        columns = []
        for k in range(6):
            e = np.zeros(6)
            e[k] = 1e-4
            columns.append((grad * ((apply_affine(rigid(e), mm) - mm) / 1e-4)).sum(1))
        r = reference[tuple(ijk.T)]
        J = np.column_stack(columns + [r])
        solve = np.linalg.pinv(J)
        current = np.eye(4)
        for t in range(n):
            current = mats[t] if sweep else current
            for _ in range(iterations):
                xyz = apply_affine(inv, apply_affine(current, mm) + centre)
                v = ndimage.map_coordinates(smooth[t], xyz.T, order=1, mode="nearest")
                step = solve @ (v - r)
                current = current @ np.linalg.inv(rigid(step[:6]))
                if np.abs(step[:3]).max() < 1e-3 and np.abs(step[3:6]).max() < 1e-5:
                    break
            mats[t] = current
        if sweep == 0:
            total = np.zeros(data.shape[:3])
            grid = np.indices(data.shape[:3]).reshape(3, -1).T
            for t in range(0, n, 4):
                V = inv @ C @ mats[t] @ Ci @ affine
                total += ndimage.map_coordinates(smooth[t], apply_affine(V, grid).T, order=1,
                                                 mode="nearest").reshape(total.shape)
            reference = total / len(range(0, n, 4))
    full = np.array([C @ M @ Ci for M in mats])
    return full, np.array([rigid_parameters(M) for M in mats])


def resample_mean(data, affine, motion):
    """Mean of the realigned volumes (every fourth), in the reference grid."""
    grid = np.indices(data.shape[:3]).reshape(3, -1).T
    inv, total, steps = np.linalg.inv(affine), 0, range(0, data.shape[3], 4)
    for t in steps:
        total = total + ndimage.map_coordinates(data[..., t].astype(np.float32),
                                                apply_affine(inv @ motion[t] @ affine, grid).T, order=1, mode="nearest")
    return (total / len(steps)).reshape(data.shape[:3])


# --- registration ----------------------------------------------------------------------------------------------

def to_sitk(array, affine):
    A = RAS2LPS @ affine
    spacing = np.sqrt((A[:3, :3] ** 2).sum(0))
    image = sitk.GetImageFromArray(np.asarray(array, np.float32).T)
    image.SetSpacing([float(s) for s in spacing])
    image.SetOrigin([float(o) for o in A[:3, 3]])
    image.SetDirection([float(d) for d in (A[:3, :3] / spacing).ravel()])
    return image


def orthogonal(img):
    """Array and an affine without shear, in the closest canonical orientation."""
    img = nib.as_closest_canonical(nib.Nifti1Image(img.dataobj, img.affine))   # drops a qform rounded out of range
    A = img.affine.copy()
    s = np.sqrt((A[:3, :3] ** 2).sum(0))
    u, _, vt = np.linalg.svd(A[:3, :3] / s)
    A[:3, :3] = (u @ vt) * s
    return img, A


def linear_register(fixed, moving, start, kind, fixed_mask=None, shrink=(4, 2, 1), blur=(4, 2, 1)):
    """RAS 4 x 4 mapping fixed mm to moving mm, by Mattes mutual information over every voxel."""
    if kind == "rigid":
        tx = sitk.Euler3DTransform()
    else:
        tx = sitk.AffineTransform(3)
    centre = fixed.TransformContinuousIndexToPhysicalPoint([(s - 1) / 2 for s in fixed.GetSize()])
    L = RAS2LPS @ start @ RAS2LPS
    tx.SetCenter(centre)
    tx.SetMatrix([float(v) for v in L[:3, :3].ravel()])
    c = np.array(centre)
    tx.SetTranslation([float(v) for v in L[:3, 3] + L[:3, :3] @ c - c])
    R = sitk.ImageRegistrationMethod()
    R.SetMetricAsMattesMutualInformation(32)
    R.SetMetricSamplingStrategy(R.NONE)
    if fixed_mask is not None:
        R.SetMetricFixedMask(fixed_mask)
    R.SetInterpolator(sitk.sitkLinear)
    R.SetOptimizerAsRegularStepGradientDescent(1.0, 1e-3, 100, 0.5, 1e-6)
    R.SetOptimizerScalesFromPhysicalShift()
    R.SetShrinkFactorsPerLevel(list(shrink))
    R.SetSmoothingSigmasPerLevel(list(blur))
    R.SmoothingSigmasAreSpecifiedInPhysicalUnitsOn()
    R.SetInitialTransform(tx, inPlace=True)
    R.Execute(fixed, moving)
    M = np.eye(4)
    M[:3, :3] = np.array(tx.GetMatrix()).reshape(3, 3)
    M[:3, 3] = np.array(tx.GetTranslation()) + c - M[:3, :3] @ c
    return RAS2LPS @ M @ RAS2LPS, R.GetMetricValue()


def best_start(fixed, moving, start, kind, fixed_mask, about, shrink, blur):
    """The best of three coarse fits, from starts pitched by -15, 0 and 15 degrees, the same for everyone."""
    fits = []
    for pitch in (0.0, -0.26, 0.26):
        C, Ci = np.eye(4), np.eye(4)
        C[:3, 3], Ci[:3, 3] = about, -np.asarray(about)
        M = start @ C @ rigid(np.array([0, 0, 0, pitch, 0, 0])) @ Ci
        fits.append(linear_register(fixed, moving, M, kind, fixed_mask, (shrink,), (blur,)))
    return min(fits, key=lambda f: f[1])[0]


def unbias(array, affine, mask, shrink):
    """The image without its smooth intensity gradient (N4)."""
    n4 = sitk.N4BiasFieldCorrectionImageFilter()
    n4.SetMaximumNumberOfIterations([30, 30, 20])
    image = to_sitk(array + 1, affine)
    inside = sitk.Cast(to_sitk(mask, affine), sitk.sitkUInt8)
    n4.Execute(sitk.Shrink(image, [shrink] * 3), sitk.Shrink(inside, [shrink] * 3))
    return sitk.GetArrayFromImage(image / sitk.Exp(n4.GetLogBiasFieldAsImage(image))).T


def sample(array, affine, mm, order=1, cval=0.0):
    return ndimage.map_coordinates(array, apply_affine(np.linalg.inv(affine), mm).T, order=order,
                                   mode="constant", cval=cval)


def grid_mm(shape, affine):
    return apply_affine(affine, np.indices(shape).reshape(3, -1).T)


def epi_mask(mean):
    """Brain in the mean functional image: above a fraction of the bright level, opened, largest part, filled."""
    s = ndimage.gaussian_filter(mean, 0.7)
    m = ndimage.binary_opening(s > 0.35 * np.percentile(s, 97), iterations=2)
    lab, k = ndimage.label(m)
    m = lab == 1 + np.argmax(ndimage.sum(m, lab, range(1, k + 1)))
    return ndimage.binary_fill_holes(ndimage.binary_closing(np.pad(m, 4), iterations=3))[4:-4, 4:-4, 4:-4]


TEMPLATE = {}


def template():
    if not TEMPLATE:
        for mm in (2, 3):
            t, m = load_mni152_template(resolution=mm), load_mni152_brain_mask(resolution=mm)
            TEMPLATE[mm] = (np.asarray(t.dataobj, np.float32), np.asarray(m.dataobj) > 0, t.affine)
    return TEMPLATE


def register(mean, affine, t1_img):
    """EPI to T1 (rigid) and T1 to MNI (affine, then symmetric diffeomorphic).
    Returns {normalisation: MNI 3 mm voxel centres in the EPI reference's mm}, and quality measures."""
    from dipy.align.imwarp import SymmetricDiffeomorphicRegistration
    from dipy.align.metrics import CCMetric
    T, Tm, TA = template()[2]
    t1c, t1A = orthogonal(t1_img)
    t1 = np.asarray(t1c.dataobj, np.float32)
    # T1 on a 2 mm grid is enough for every fit
    f = 2.0 / np.sqrt((t1A[:3, :3] ** 2).sum(0))
    small = ndimage.gaussian_filter(t1, 0.4 * f)
    shape = np.floor((np.array(t1.shape) - 1) / f).astype(int) + 1
    A2 = t1A @ np.diag([*f, 1])
    t2 = sample(small, t1A, grid_mm(shape, A2)).reshape(shape).astype(np.float32)
    mask = epi_mask(mean)
    fixed = to_sitk(unbias(mean, affine, mask, 1), affine)     # shading otherwise misleads the fit (sub-27)
    wide = sitk.Cast(to_sitk(ndimage.binary_dilation(mask, iterations=2), affine), sitk.sitkUInt8)
    middle = apply_affine(affine, np.argwhere(mask)).mean(0)
    rough = best_start(fixed, to_sitk(t2, A2), np.eye(4), "rigid", wide, middle, 4, 6)
    epi2t1, mi1 = linear_register(fixed, to_sitk(t2, A2), rough, "rigid", wide, (2, 1), (3, 1))
    # first brain mask of the T1: the EPI mask, widened
    mm2 = grid_mm(shape, A2)
    brain = sample(mask.astype(np.float32), affine, apply_affine(np.linalg.inv(epi2t1), mm2)).reshape(shape) > 0.5
    brain = ndimage.binary_dilation(brain, iterations=2)
    t2 = unbias(t2, A2, brain, 2)
    tfix = to_sitk(T, TA)
    start = np.eye(4)
    start[:3, 3] = (mm2[brain.ravel()].mean(0) - grid_mm(T.shape, TA)[Tm.ravel()].mean(0))
    rough = best_start(tfix, to_sitk(t2 * brain, A2), start, "affine", None, grid_mm(T.shape, TA)[Tm.ravel()].mean(0),
                       6, 6)
    A, _ = linear_register(tfix, to_sitk(t2 * brain, A2), rough, "affine", None, (4, 2), (6, 3))
    inside = sample(Tm.astype(np.float32), TA, apply_affine(np.linalg.inv(A), mm2)).reshape(shape) > 0.5
    brain = ndimage.binary_dilation(inside, iterations=2) & brain
    tmask = sitk.Cast(to_sitk(ndimage.binary_dilation(Tm, iterations=3), TA), sitk.sitkUInt8)
    A, mi2 = linear_register(tfix, to_sitk(t2 * brain, A2), A, "affine", tmask, (3, 2), (4, 2))
    # nonlinear, on the template's grid
    tm = grid_mm(T.shape, TA)
    moved = sample(t2 * brain, A2, apply_affine(A, tm)).reshape(T.shape).astype(np.float32)
    moved = moved / np.percentile(moved[Tm], 98)
    static = T * Tm / np.percentile(T[Tm], 98)
    sdr = SymmetricDiffeomorphicRegistration(CCMetric(3, sigma_diff=2.0, radius=3),
                                           level_iters=[30, 20, 8])
    mapping = sdr.optimize(static.astype(np.float32), moved)
    warped = mapping.transform(moved)
    ijk = np.indices(T.shape).astype(np.float32)
    where = np.stack([mapping.transform(ijk[k] + 1000) - 1000 for k in range(3)])   # moved voxel at each voxel
    outside = where.min(0) < -5
    where = np.where(outside, ijk, where)
    _, m3, A3 = template()[3]
    mm3 = grid_mm(m3.shape, A3)
    v3 = apply_affine(np.linalg.inv(TA), mm3).T
    nonlinear = np.stack([ndimage.map_coordinates(where[k], v3, order=1, mode="nearest") for k in range(3)], 1)
    back = np.linalg.inv(epi2t1)
    points = {"nonlinear": apply_affine(back @ A @ TA, nonlinear), "affine": apply_affine(back @ A, mm3)}
    corr = lambda x: float(np.corrcoef(x[Tm], static[Tm])[0, 1])
    t1_in_epi = sample(mask.astype(np.float32), affine, points["nonlinear"]).reshape(m3.shape) > 0.5
    quality = {"r_template_affine": corr(moved), "r_template_nonlinear": corr(warped), "mi_epi_t1": -mi1,
               "epi_mask_dice": 2 * (t1_in_epi & m3).sum() / (t1_in_epi.sum() + m3.sum()),
               "affine_scale": float(np.cbrt(np.linalg.det(A[:3, :3])))}
    view = {"t1": warped, "epi": sample(mean, affine, points["nonlinear"]).reshape(m3.shape)}
    return points, quality, view


def normalise(data, affine, motion, points):
    """n x 3 mm voxels: each volume sampled once, through motion and normalisation, then smoothed 6 mm FWHM."""
    brain = template()[3][1]
    near = ndimage.binary_dilation(brain, iterations=5)      # all the smoothing kernel reaches from the brain
    points = points[near.ravel()]
    inv = np.linalg.inv(affine)
    out = np.empty((data.shape[3], brain.size), np.float32)
    for t in range(data.shape[3]):
        v = np.zeros(brain.shape, np.float32)
        v[near] = ndimage.map_coordinates(data[..., t], apply_affine(inv @ motion[t], points).T,
                                          order=3, mode="constant", cval=0.0)
        out[t] = ndimage.gaussian_filter(v, FWHM / 2.3548 / 3.0).ravel()
    return out


# --- first level -----------------------------------------------------------------------------------------------

def fit(Y, onsets, motion=None, highpass=False):
    """Ordinary least squares betas (conditions x voxels)."""
    n = len(Y)
    X = [predictors(onsets, n), np.ones((n, 1))]
    if motion is not None:
        X.append(motion - motion.mean(0))
    if highpass:
        X.append(cosines(n))
    return (np.linalg.pinv(np.hstack(X)) @ Y)[: len(onsets)]


# --- group level ----------------------------------------------------------------------------------------------

def group_map(contrast, mask, q=0.05, k=10):
    """One-sample t over subjects; two-sided Benjamini-Hochberg FDR over the voxels of `mask`; clusters of at least k voxels,
    positive and negative apart. `contrast` is subjects x voxels in the mask. Returns t and the surviving mask,
    as volumes, and the threshold."""
    n = len(contrast)
    t = contrast.mean(0) / (contrast.std(0, ddof=1) / np.sqrt(n))
    p = 2 * stats.t.sf(np.abs(t), n - 1)
    s = np.sort(p)
    ok = np.flatnonzero(s <= q * np.arange(1, len(s) + 1) / len(s))
    pcut = s[ok[-1]] if len(ok) else 0.0
    T = np.zeros(mask.shape)
    T[mask] = t
    P = np.ones(mask.shape)
    P[mask] = p
    keep = np.zeros(mask.shape, bool)
    for sign in (1, -1):
        lab, m = ndimage.label((P <= pcut) & (T * sign > 0) & mask)
        sizes = np.bincount(lab.ravel())
        big = np.flatnonzero(sizes >= k)
        keep |= np.isin(lab, big[big > 0])
    return T, keep, (stats.t.isf(pcut / 2, n - 1) if pcut else np.inf)


def sphere(centre_mni, radius):
    """Voxels of the 3 mm grid whose centres lie within `radius` mm."""
    key = (*np.round(np.asarray(centre_mni, float), 6), radius)
    if key not in SPHERES:
        _, m3, A3 = template()[3]
        SPHERES[key] = (((grid_mm(m3.shape, A3) - centre_mni) ** 2).sum(1) <= radius ** 2).reshape(m3.shape)
    return SPHERES[key]


SPHERES = {}


# --- one participant --------------------------------------------------------------------------------------------

def prepare(files, participant):
    """Stream, realign, co-register, normalise and smooth one participant's run. Returns the normalised time
    courses in the template's brain mask (volumes x voxels, one array per normalisation) and the checks."""
    sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)
    bold = f"{participant}/func/{participant}_{TASK}_bold.nii.gz"
    anat = f"{participant}/anat/{participant}_T1w.nii.gz"
    img = read_image(files, bold)
    info = {"participant": participant, "shape": img.shape, "zooms": tuple(float(z) for z in img.header.get_zooms()),
            "description": bytes(img.header["descrip"]).split(b"\0")[0].decode("latin1"),
            "slice_code": int(img.header["slice_code"]), "bold_id": files[bold]["id"], "t1_id": files[anat]["id"]}
    canonical, affine = orthogonal(img)
    data = np.asarray(canonical.dataobj, np.float32)
    info["global"] = data.reshape(-1, data.shape[3]).mean(0)
    motion, parameters = realign(data, affine)
    mean = resample_mean(data, affine, motion)
    points, quality, view = register(mean, affine, read_image(files, anat))
    mask = template()[3][1].ravel()
    Y = {k: normalise(data, affine, motion, p)[:, mask] for k, p in points.items()}
    return {**info, **quality, "motion": parameters, "Y": Y, "t1": view["t1"], "epi": view["epi"]}


def first_level(prepared, schedules):
    """Betas of one participant for every schedule, normalisation and processing reading.
    {(schedule, normalisation, processing): conditions x voxels, raw units}, with each normalisation's voxel mean
    and standard deviation over time, to express them as percent signal change or on z-scored time courses."""
    betas, scale = {}, {}
    for norm, Y in prepared["Y"].items():
        scale[norm] = Y.mean(0), Y.std(0)
        for name, onsets in schedules.items():
            betas[name, norm, "a"] = fit(Y, onsets)
            betas[name, norm, "b"] = fit(Y, onsets, prepared["motion"], True)
    return betas, scale


def reduce(files, participant, schedules):
    """What the notebook keeps of a participant: checks, betas, and the time courses as percent change."""
    r = prepare(files, participant)
    r["betas"], r["scale"] = first_level(r, schedules)
    r["percent"] = {}
    for norm, Y in r.pop("Y").items():
        m = Y.mean(0)
        r["percent"][norm] = np.where(m > 0, 100 * (Y / np.where(m > 0, m, 1) - 1), 0).astype(np.float16)
    r.pop("t1")
    return r


# --- schedule of the images -------------------------------------------------------------------------------------

def residual_maker(n, cutoff=128.0):
    H = np.column_stack([cosines(n, cutoff), np.ones(n)])
    return np.eye(n) - H @ np.linalg.pinv(H)


def free_blocks(onsets, duration, n):
    """One predictor per block, so that a schedule is judged on its timing alone, whatever each block showed."""
    return residual_maker(n) @ np.column_stack([predictors({"block": [o]}, n, duration=duration)[:, 0] for o in onsets])


def explained(X, y):
    return 1 - ((y - X @ (np.linalg.pinv(X) @ y)) ** 2).sum() / (y ** 2).sum()


def noise_share(designs, rng, draws=2000):
    """Share of pure noise that each schedule explains: white noise smoothed by the canonical response, so that it is
    as slow as a response in the brain, and high-pass filtered like the data. {design: share of each draw}. It gives the
    value that the number of free amplitudes alone would produce."""
    n = len(next(iter(designs.values())))
    h = canonical_response(dt=TR)
    noise = rng.standard_normal((draws, n + len(h)))
    y = residual_maker(n) @ np.array([np.convolve(e, h, "valid")[:n] for e in noise]).T
    return {k: ((X @ (np.linalg.pinv(X) @ y)) ** 2).sum(0) / (y ** 2).sum(0) for k, X in designs.items()}


def displaced_registration(files, participant, shift=(6.0, -8.0, 5.0), degrees=(6.0, -4.0, 5.0)):
    """End-to-end check of `register`: the functional image is registered as it is, and again after its header has been
    moved by a known rigid displacement. Both must send a template voxel to the same place in the image.
    {normalisation: distance in mm between the two answers, per voxel of the brain mask}, and the displacement's size."""
    sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)      # threads change the last digits of a fit
    img, affine = orthogonal(read_image(files, f"{participant}/func/{participant}_{TASK}_bold.nii.gz"))
    data = np.asarray(img.dataobj[..., :40], np.float32)
    motion, _ = realign(data, affine)
    mean = resample_mean(data, affine, motion)
    t1 = read_image(files, f"{participant}/anat/{participant}_T1w.nii.gz")
    move = rigid(np.array([*shift, *np.deg2rad(degrees)]))
    here, there = register(mean, affine, t1)[0], register(mean, move @ affine, t1)[0]
    brain = template()[3][1].ravel()
    back = np.linalg.inv(move)
    size = np.linalg.norm(apply_affine(move, here["affine"][brain]) - here["affine"][brain], axis=1)
    return {k: np.linalg.norm(apply_affine(back, there[k][brain]) - here[k][brain], axis=1) for k in here}, size


# --- ROI statistics ---------------------------------------------------------------------------------------------

def mixed_anova(fat, thin, overweight):
    """2 (group, between) x 2 (condition, within) ANOVA on fat minus control and thin minus control.
    With two levels each F is a squared t. F and p of the group effect and of the interaction."""
    g = overweight.astype(bool)
    group = stats.ttest_ind(((fat + thin) / 2)[g], ((fat + thin) / 2)[~g])
    inter = stats.ttest_ind((fat - thin)[g], (fat - thin)[~g])
    return {"F_group": group.statistic ** 2, "p_group": group.pvalue,
            "F_inter": inter.statistic ** 2, "p_inter": inter.pvalue}


def simple_effect(fat, thin, overweight, group):
    """Fat against thin within one group: (i) paired t, 12 df; (ii) pooled error of the mixed ANOVA, 24 df."""
    d = fat - thin
    g = overweight.astype(bool)
    x = d[g] if group == "O-W" else d[~g]
    df = len(d) - 2
    pooled = np.sqrt((((d[g] - d[g].mean()) ** 2).sum() + ((d[~g] - d[~g].mean()) ** 2).sum()) / df)
    return {"diff": x.mean(), "p_i": stats.ttest_1samp(x, 0).pvalue,
            "p_ii": 2 * stats.t.sf(abs(x.mean() / (pooled / np.sqrt(len(x)))), df)}


# --- the claims' criteria, applied to one reading ----------------------------------------------------------------

# Peaks of S1 Table (O-W) and S2 Table (A-W), Talairach, for the regions that the criteria judge.
PEAKS = {
    ("O-W", "fat-control"): {
        "FFG": [(-40, -45, -17), (35, -51, -14)], "MOG": [(-33, -88, 8), (33, -85, 13)],
        "IOG": [(-32, -88, -5), (30, -88, -8)], "IPL": [(-33, -57, 48), (33, -56, 45)],
        "DLPFC": [(-48, 7, 36), (49, 4, 31)], "AMYG": [(-31, -4, -22), (30, -2, -22)]},
    ("O-W", "thin-control"): {
        "FFG": [(-40, -40, -13), (38, -37, -13)], "MOG": [(-32, -87, -1), (31, -81, 3)],
        "IOG": [(-32, -88, -5), (30, -87, -5)], "IPL": [(-33, -56, 52), (30, -56, 49)],
        "DLPFC": [(-48, 8, 30), (41, 21, 27)], "AMYG": [(-34, -2, -21), (30, -2, -20)]},
    ("A-W", "fat-control"): {
        "FFG": [(-40, -46, -18), (33, -33, -18)], "MOG": [(-39, -63, 6), (39, -63, 4)],
        "IOG": [(-39, -73, -3), (39, -73, -5)], "IPL": [(-33, -58, 47)],
        "DLPFC": [(48, 8, 31)], "AMYG": [(33, -4, -25)]},
    ("A-W", "thin-control"): {
        "DLPFC": [(-50, 6, 32), (53, 6, 32), (40, 29, 19)], "AMYG": [(-31, -2, -25), (28, -2, -24)]},
    ("A-W", "thin-fat"): {
        "MFC": [(0, 24, 43), (2, 22, 43)], "FFG": [(-30, -41, -12), (33, -33, -16)], "IPL": [(-30, -40, 39)],
        "IOG": [(-30, -86, -9)], "PCUN": [(-10, -59, 45)], "ACC": [(-4, 36, -6), (17, 39, -8)],
        "AMYG": [(-34, -7, -21), (30, -2, -25)]},
    ("O-W", "fat-thin"): {
        "SPL": [(-26, -64, 48), (30, -64, 48)], "PCUN": [(-22, -65, 37), (25, -61, 32)], "MFG46": [(47, 34, 22)]},
}
BONFERRONI = 0.003            # Methods: 0.05/16
FULL, PART, NO = "reproduced", "partially_reproduced", "not_reproduced"


def roi_criteria(fc, tc, ow):
    """Every ROI claim's criterion on one combination of readings. `fc`, `tc`: ROI -> 26 values of fat minus
    control and thin minus control. Returns {claim: outcome} and the ANOVA table."""
    ow = ow.astype(bool)
    A = pd.DataFrame({r: mixed_anova(fc[r], tc[r], ow) for r in ROIS}).T
    A["fat-thin O-W"] = [(fc[r] - tc[r])[ow].mean() for r in ROIS]
    A["fat-thin A-W"] = [(fc[r] - tc[r])[~ow].mean() for r in ROIS]
    A["group O-W minus A-W"] = [((fc[r] + tc[r]) / 2)[ow].mean() - ((fc[r] + tc[r]) / 2)[~ow].mean() for r in ROIS]
    out = {}
    direction = {r: fc[r][~ow].mean() > fc[r][ow].mean() and tc[r][~ow].mean() > tc[r][ow].mean() for r in ROIS}

    def grade(rois, p, good):
        strict = [good[r] and p[r] < BONFERRONI for r in rois]
        loose = [good[r] and p[r] < 0.05 for r in rois]
        return FULL if all(strict) else PART if any(strict) or all(loose) else NO

    out["roi-acc-group-effect"] = grade(["L_ACC", "R_ACC"], A.p_group, direction)
    larger = (A["fat-thin O-W"] > A["fat-thin A-W"]).to_dict()
    for claim, rois in {"roi-eba-interaction": ["L_EBA", "R_EBA"], "roi-fba-interaction": ["L_FBA", "R_FBA"],
                        "roi-right-ipl-interaction": ["R_IPL"], "roi-dlpfc-interaction": ["L_DLPFC", "R_DLPFC"],
                        "roi-left-amygdala-interaction": ["L_AMYG"], "roi-left-mpfc-interaction": ["L_MPFC"]}.items():
        out[claim] = grade(rois, A.p_inter, larger)
    nine = ["L_EBA", "R_EBA", "L_FBA", "R_FBA", "R_IPL", "L_DLPFC", "R_DLPFC", "L_AMYG", "L_MPFC"]
    best = lambda grades: min(grades, key=[FULL, PART, NO].index)
    aw = {r: simple_effect(fc[r], tc[r], ow, "A-W") for r in nine}
    fat = {r: simple_effect(fc[r], tc[r], ow, "O-W") for r in nine}
    grades = []
    for p in ("p_i", "p_ii"):
        k = sum(aw[r]["diff"] < 0 and aw[r][p] < BONFERRONI for r in nine)
        grades.append(FULL if k == 9 else PART if k >= 5 else NO)
    out["simple-average-weight-thin-over-fat"] = best(grades)
    grades = []
    for p in ("p_i", "p_ii"):
        k = sum(fat[r]["diff"] > 0 and fat[r][p] < BONFERRONI for r in ("L_EBA", "L_FBA"))
        grades.append([NO, PART, FULL][k])
    out["simple-overweight-fat-over-thin"] = best(grades)
    grades = []
    three = ["L_AMYG", "L_DLPFC", "R_DLPFC"]
    for p in ("p_i", "p_ii"):
        up, sig = sum(fat[r]["diff"] > 0 for r in three), any(fat[r][p] < BONFERRONI for r in three)
        grades.append(FULL if up == 3 and not sig else PART if up >= 2 else NO)
    out["overweight-amygdala-dlpfc-trend"] = best(grades)
    return out, A


def map_criteria(maps, radius, reading):
    """Every whole-brain claim's criterion on one reading. `maps`: (group, contrast) -> (t volume, surviving mask);
    contrasts fat-control, thin-control and fat-thin. reading "i": the ROI spheres; "ii": the tables' peaks."""
    def active(key, centre, sign=1, r=10):
        T, keep, _ = maps[key]
        return bool((keep & (T * sign > 0) & sphere(tal_to_mni(centre)[0], r)).any())

    def roi(key, name, sign=1):
        return [active(key, ROIS[f"{h}_{name}"], sign, radius) for h in "LR"]

    four = [(g, c) for g in ("O-W", "A-W") for c in ("fat-control", "thin-control")]
    half = lambda cells: FULL if all(cells) else PART if np.mean(cells) >= 0.5 else NO
    out = {}
    if reading == "i":
        out["wholebrain-perceptive-both-groups"] = half([x for k in four for x in (
            all(roi(k, "FBA")), any(roi(k, "EBA")), any(roi(k, "IPL")))])
        out["wholebrain-affective-both-groups"] = half([any(roi(k, n)) for k in four for n in ("DLPFC", "AMYG")])
        m = {k: roi(k, "MPFC") for k in four}
        on, absent = [m[k] for k in four if k != ("A-W", "fat-control")], not any(m["A-W", "fat-control"])
        out["wholebrain-mpfc-by-group"] = (FULL if absent and all(all(x) for x in on) else
                                           PART if absent and all(any(x) for x in on) else NO)
        k = ("A-W", "fat-thin")
        n = sum([any(roi(k, r, -1)) for r in ("MPFC", "FBA", "IPL", "EBA", "ACC", "AMYG")] + [roi(k, "DLPFC", -1)[1]])
    else:
        out["wholebrain-perceptive-both-groups"] = half([active(k, c) for k in four for r in ("FFG", "MOG", "IOG", "IPL")
                                                         for c in PEAKS[k].get(r, [])])
        out["wholebrain-affective-both-groups"] = half([any(active(k, c) for c in PEAKS[k][r])
                                                        for k in four for r in ("DLPFC", "AMYG")])
        n = sum(any(active(("A-W", "fat-thin"), c, -1) for c in v) for v in PEAKS["A-W", "thin-fat"].values())
    out["fig2-average-weight-thin-over-fat"] = FULL if n == 7 else PART if n >= 3 else NO
    P = PEAKS["O-W", "fat-thin"]
    k = ("O-W", "fat-thin")
    base = sum(active(k, c) for r in ("SPL", "PCUN") for c in P[r])
    n = base + max(active(k, ROIS["R_DLPFC"], 1, radius), active(k, P["MFG46"][0]))
    out["fig2-overweight-fat-over-thin"] = FULL if n == 5 else PART if n >= 2 else NO
    return out
