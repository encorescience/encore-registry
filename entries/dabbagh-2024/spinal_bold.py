"""A Python version of the BOLD pipeline of Dabbagh et al. (2024), METHOD B of claims/dabbagh-2024.yaml.

The paper used MATLAB (MP-PCA), FSL 6.0.3 and the Spinal Cord Toolbox (SCT) 5.5. None can be installed from PyPI, so
each step is written here in numpy and scipy, with the parameters of the Methods and of the paper's code
(github.com/eippertlab/pain-reliability-spinalcord at 9d49bcd). What is the same and what is not:

  MP-PCA            same algorithm as MPnonlocal.m (kernel 7, nonlocal patches of 274 voxels, exponent 3), near the cord.
  Motion            slice-wise x and y translations, mean squares in a 41-voxel cylinder, 2nd-degree polynomial along z,
                    spline interpolation, two passes (01_DenoiseMoco.sh). Own Gauss-Newton search in place of ANTs.
  Segmentation      SCT's own 2D networks (deepseg_sc, t2s and t2, ONNX release), with its crops, scaling and thresholds.
  Vertebral levels  SUBSTITUTE. The paper used sct_label_vertebrae with manual labels for some sessions. Here the
                    discs C2/C3 to T1/T2 are found in a strip in front of the cord by dynamic programming
                    (find_discs), and the PAM50 level of each point of the cord is interpolated between them.
  Normalization     SUBSTITUTE for sct_register_to_template and sct_register_multimodal: per level, the centre, the
                    rotation (T2w) and the outline (EPI) of the cord are matched to the PAM50 cord.
  GLM               FEAT's steps: SUSAN 2 mm FWHM, scaling to a median of 10000, 100 s high-pass, double-gamma response
                    and its derivative, no prewhitening (design.fsf), 32 PNM and 1 CSF regressors per slice, x and y
                    motion per slice, one regressor per outlier volume (3 SD, as the Methods say; the 2 SD of
                    m_03_MotionOutliers.m is a variant of every claim).
  Group test        sign flipping, 5000 permutations, as FSL's randomise (see group_test). Counts at uncorrected
                    p < 0.001 rest on a million permutations (see uncorrected), as 5000 leave them unstable.

Two shortcuts keep to the time limit. MP-PCA is applied only within 11 mm of the cord's centre, and in single precision.
The motion cylinder (41 voxels wide) therefore mixes denoised and raw voxels in the fit of the translations and in dVARS
and refRMS; the notebook shows both metrics within the denoised part alone.
"""
import functools
import gzip
import io
import multiprocessing
import zipfile
from concurrent.futures import ProcessPoolExecutor

import nibabel as nib
import numpy as np
from scipy import linalg, ndimage, special, stats

import spinal_data as sd

PAM50 = "https://raw.githubusercontent.com/spinalcordtoolbox/PAM50/r20201104/"    # the template SCT 5.5 downloads
NETWORKS = ("https://github.com/spinalcordtoolbox/deepseg_sc_models/releases/download/r20180610/"
            "20220325_deepseg_sc_models_onnx.zip")
N_VOLUMES, TR = 160, 1.8
Z0, Z1 = 740, 900                                         # PAM50 slices handled; the group test uses 763 to 876
SEGMENTS = {"C5": (850, 882), "C6": (819, 849), "C7": (788, 818), "C8": (756, 787)}         # claims file, MASKS
HALF = 30                                                 # half width (voxels) of the EPI box around the cord


def nifti(content):
    return nib.Nifti1Image.from_bytes(gzip.decompress(content))


@functools.lru_cache(maxsize=None)
def template(name):
    return np.asarray(nifti(sd.fetch(url=PAM50 + name)).dataobj)


@functools.lru_cache(maxsize=None)
def network(name):
    import onnxruntime
    archive = zipfile.ZipFile(io.BytesIO(_network_zip()))
    options = onnxruntime.SessionOptions()
    options.enable_cpu_mem_arena = options.enable_mem_pattern = False       # gives memory back after each call
    options.intra_op_num_threads = options.inter_op_num_threads = 1
    session = onnxruntime.InferenceSession(archive.read(name + ".onnx"), options, providers=["CPUExecutionProvider"])
    key = session.get_inputs()[0].name
    return lambda x: session.run(None, {key: x.astype("f4")})[0]


@functools.lru_cache(maxsize=1)
def _network_zip():
    return sd.fetch(url=NETWORKS)


# ---------------------------------------------------------------- masks (02_Masks.sh), slices Z0 to Z1 of PAM50

@functools.lru_cache(maxsize=1)
def masks():
    """Boolean masks (141 x 141 x Z1-Z0). Keys: cord, dilated, dh_left, ..., quadrants dl, dr, vl, vr (shared midline)."""
    pad = 8
    cord = template("template/PAM50_cord.nii.gz")[:, :, Z0 - pad:Z1 + pad] > 0
    ball = np.sum(np.indices((13, 13, 13)) ** 2 - 12 * np.indices((13, 13, 13)) + 36, axis=0) <= 36
    disk = ball[:, :, 6][:, :, None]
    cut = slice(pad, -pad)
    out = {"cord": cord[:, :, cut], "dilated": ndimage.binary_dilation(cord, ball)[:, :, cut],
           "dilated_2d": ndimage.binary_dilation(cord, disk)[:, :, cut]}
    for key, number in dict(dh_left=34, dh_right=35, vh_left=30, vh_right=31).items():
        out[key] = template(f"atlas/PAM50_atlas_{number}.nii.gz")[:, :, Z0:Z1] > 0
    x, y = np.indices(cord.shape[:2])
    for key, where in dict(dl=(x >= 70) & (y <= 70), dr=(x <= 70) & (y <= 70), vl=(x >= 70) & (y >= 70),
                           vr=(x <= 70) & (y >= 70)).items():
        out[key] = np.repeat(where[:, :, None], Z1 - Z0, axis=2)
    for key, (a, b) in SEGMENTS.items():
        z = np.arange(Z0, Z1)
        out[key] = np.broadcast_to((z >= a) & (z <= b), out["cord"].shape)
    z = np.arange(Z0, Z1)
    out["range"] = np.broadcast_to((z >= 763) & (z <= 876), out["cord"].shape)
    return out


# ---------------------------------------------------------------- EPI: loading, denoising, motion

def load_epi(name):
    """First 160 volumes of a run as float32, its affine, and the number of volumes in the file."""
    image = nifti(sd.fetch(name))
    return np.asarray(image.dataobj[..., :N_VOLUMES]).astype("f4"), image.affine, image.shape[3]


def mppca(data, where, dtype="f8"):
    """MPnonlocal.m (patchtype nonlocal, exponent 3) at the voxels of `where`. Other voxels are left as they are.

    For each voxel the 274 voxels of its 7 x 7 x 7 neighbourhood with the smallest product of squared distance and
    mean squared difference are decomposed, components below the Marchenko-Pastur edge are removed, and the voxel's
    own series is kept. Slices are padded circularly, as in MPnonlocal.m. The result is truncated to integers.
    `dtype` f4 is a fifth faster; 1% of the values then differ by more than one unit (used to keep to the time limit).
    """
    k, size = 3, 274
    nt = data.shape[3]
    padded = np.pad(data, ((k, k), (k, k), (k, k), (0, 0)), mode="wrap").astype(dtype)
    grid = np.indices((7, 7, 7)).reshape(3, -1).T - k
    distance = (grid ** 2).sum(1) / 343.0
    flat = padded.reshape(-1, nt)
    strides = np.array([padded.shape[1] * padded.shape[2], padded.shape[2], 1])
    offsets = grid @ strides
    power = np.einsum("ij,ij->i", flat, flat)
    n, m = size, nt                                       # Np = 274, Mp = 160
    p = np.arange(m)
    edge = 4 * np.sqrt(n * m)
    out = data.copy()
    decompose = linalg.lapack.dsyevd if dtype == "f8" else linalg.lapack.ssyevd
    for x, y, z in np.argwhere(where):
        centre = (np.array([x, y, z]) + k) @ strides
        index = centre + offsets
        block, own = flat[index], flat[centre]
        gap = (power[index] + power[centre] - 2 * block @ own) * distance
        gap[171] = -1                                     # the voxel itself comes first
        block = block[np.argpartition(gap, size - 1)[:size]]
        values, vectors, info = decompose(block.T @ block)
        values, vectors = np.maximum(values[::-1], 0), vectors[:, ::-1]
        tail = np.cumsum(values[::-1])[::-1]
        below = np.flatnonzero((values - values[-1]) / edge < tail / ((m - p) * (n - p)))
        if len(below):
            kept = vectors[:, :below[0]]
            out[x, y, z] = kept @ (kept.T @ own)
    return np.trunc(out)


def _shift_matrices(shift, n):
    """For each shift, the n x n matrix that evaluates a cubic spline of n coefficients at i + shift."""
    whole = np.floor(shift).astype(int)
    f = (shift - whole).astype("f4")
    weights = [(1 - f) ** 3 / 6, (4 - 6 * f ** 2 + 3 * f ** 3) / 6, (1 + 3 * f + 3 * f ** 2 - 3 * f ** 3) / 6, f ** 3 / 6]
    out, at, row = np.zeros((shift.size, n, n), "f4"), np.arange(shift.size)[:, None], np.arange(n)[None]
    for j, w in enumerate(weights):
        out[at, row, np.clip(row + whole.reshape(-1, 1) + j - 1, 0, n - 1)] += w.reshape(-1, 1)
    return out.reshape(*shift.shape, n, n)


def _bspline_shift(data, dx, dy):
    """Cubic spline resampling of (x, y, z, t) at x + dx, y + dy, with one shift per slice and volume."""
    before, after = (ndimage.spline_filter1d(np.eye(n, dtype="f4"), 3, axis=0, mode="mirror", output="f4") for n in data.shape[:2])
    images = before @ np.ascontiguousarray(data.transpose(2, 3, 0, 1), dtype="f4") @ after.T
    moved = _shift_matrices(dx, data.shape[0]) @ images @ _shift_matrices(dy, data.shape[1]).swapaxes(-1, -2)
    return np.ascontiguousarray(moved.transpose(2, 3, 0, 1))


def motion(data, target, mask, passes=4):
    """Translations (z x t) that bring each volume onto `target`, as a 2nd-degree polynomial of z (sct_fmri_moco)."""
    nz, nt = data.shape[2:]
    smooth = lambda a: ndimage.gaussian_filter1d(ndimage.gaussian_filter1d(a, 1, axis=0), 1, axis=1)
    reference, moving = smooth(target), smooth(data)
    basis = np.vander(np.linspace(-1, 1, nz), 3, increasing=True)
    dx, dy = np.zeros((nz, nt)), np.zeros((nz, nt))
    weight = mask.astype("f4")
    for _ in range(passes):
        current = _bspline_shift(moving, dx, dy) if _ else moving
        gx, gy = np.gradient(current, axis=0), np.gradient(current, axis=1)
        error = (reference[..., None] - current) * weight[..., None]
        a = [np.einsum("xyzt,xyzt,xyz->zt", u, v, weight) for u, v in ((gx, gx), (gx, gy), (gy, gy))]
        b = [np.einsum("xyzt,xyzt->zt", u, error) for u in (gx, gy)]
        normal, right = np.zeros((nt, 6, 6)), np.zeros((nt, 6))
        for i in range(3):
            right[:, i], right[:, 3 + i] = basis[:, i] @ b[0], basis[:, i] @ b[1]
            for j in range(3):
                w = basis[:, i] * basis[:, j]
                normal[:, i, j], normal[:, 3 + i, 3 + j] = w @ a[0], w @ a[2]
                normal[:, i, 3 + j] = normal[:, 3 + i, j] = w @ a[1]
        step = np.linalg.solve(normal, right[..., None])[..., 0]
        dx, dy = dx + basis @ step[:, :3].T, dy + basis @ step[:, 3:].T
    return dx, dy


def outlier_metrics(data, mask):
    """dVARS and refRMS per volume (fsl_motion_outliers): RMS intensity difference in the mask over the median.

    As in the files fsl_motion_outliers writes, dVARS of the first volume and refRMS of the reference volume are 0."""
    inside = data[mask]
    median = np.median(inside)
    dvars = np.r_[0, np.sqrt(np.mean(np.diff(inside, axis=1) ** 2, axis=0)) / median]
    refrms = np.sqrt(np.mean((inside - inside[:, [inside.shape[1] // 2]]) ** 2, axis=0)) / median
    return dvars, refrms


def outlier_volumes(dvars, refrms, sd_limit=3, zeros=True):
    """Volumes with dVARS or refRMS at or above the mean plus `sd_limit` SD (Methods: 3; m_03_MotionOutliers.m: 2).

    The Methods do not say whether the two zeros that the metrics hold by construction enter the mean and SD. The code
    (m_03_MotionOutliers.m) takes them over the whole files, zeros included, and is followed. `zeros=False` leaves them out."""
    out = np.zeros(len(dvars), bool)
    for metric, own in ((dvars, 0), (refrms, len(refrms) // 2)):
        base = metric if zeros else np.delete(metric, own)
        out |= metric >= base.mean() + sd_limit * base.std(ddof=1)
    return np.flatnonzero(out)


# ---------------------------------------------------------------- segmentation (sct_deepseg_sc)

def _scale(a):
    low, high = np.percentile(a, (2, 98))
    return np.clip((a - low) / max(high - low, 1e-6), 0, 1) * 255


def _largest(mask, near=None):
    mask = ndimage.binary_fill_holes(mask)
    labels, n = ndimage.label(mask)
    if n < 2:
        return mask
    return labels == 1 + np.argmax(np.bincount(labels.flat)[1:])


def _crops(volume, centres, size=64):
    """Crops of `size` around a centre per slice, from a volume at 0.5 mm in plane."""
    half, out, starts = size // 2, [], []
    for z, (cx, cy) in enumerate(centres):
        x0 = int(np.clip(int(cx) - half + 1, 0, volume.shape[0] - size))
        y0 = int(np.clip(int(cy) - half + 1, 0, volume.shape[1] - size))
        out.append(volume[x0:x0 + size, y0:y0 + size, z])
        starts.append((x0, y0))
    return np.array(out), starts


def _steady(centres, limit=6.0):
    """Centres per slice, with missing ones and those over 3 mm from a robust curve along z replaced by the curve."""
    z = np.linspace(-1, 1, len(centres))
    out = centres.copy()
    fit = np.nanmedian(centres, axis=0)[None].repeat(len(z), 0)
    for degree, bound in ((1, 24), (1, 12), (2, 8), (2, limit)):
        ok = np.hypot(*(centres - fit).T) < bound
        if ok.sum() > degree + 2:
            fit = np.column_stack([np.polyval(np.polyfit(z[ok], centres[ok, i], degree), z) for i in range(2)])
    bad = ~(np.hypot(*(centres - fit).T) < limit)
    out[bad] = fit[bad]
    return out


def segment_epi(mean):
    """Cord mask of a mean EPI (128 x 128 x 16, 1 mm) with SCT's t2s networks, and the cord's centre per slice."""
    nx, ny, nz = mean.shape
    fine = ndimage.zoom(mean, (2, 2, 1), order=1, grid_mode=True, mode="nearest")
    scaled = _scale(fine)
    heat = np.zeros_like(fine)
    for x0 in range(8, fine.shape[0] - 80 + 1, 40):       # blocks of 80 x 80, half overlapping
        for y0 in range(8, fine.shape[1] - 80 + 1, 40):
            block = np.moveaxis(scaled[x0:x0 + 80, y0:y0 + 80], 2, 0)[..., None]
            p = network("t2s_ctr")((block - 68.8591) / 71.4659)[..., 0]
            heat[x0:x0 + 80, y0:y0 + 80] = np.maximum(heat[x0:x0 + 80, y0:y0 + 80], np.moveaxis(p, 0, 2))
    total = ndimage.gaussian_filter(heat.sum(2), 3)
    start = np.array(np.unravel_index(np.argmax(total), total.shape), float)
    gx, gy = np.indices(fine.shape[:2])
    near = np.hypot(gx - start[0], gy - start[1]) < 30
    centres = []
    for z in range(nz):
        w = np.where(near & (heat[..., z] > 0.5), heat[..., z], 0)
        centres.append([(w * gx).sum() / w.sum(), (w * gy).sum() / w.sum()] if w.sum() > 5 else start)
    centres = _steady(np.array(centres))
    for _ in range(3):                                    # later rounds are centred on the segmentation before
        crops, starts = _crops(fine, centres)
        prob = network("t2s_sc")(_scale(crops)[..., None])[..., 0]
        full = np.zeros_like(fine)
        for z, (x0, y0) in enumerate(starts):
            part = _largest(prob[z] > 0.89)
            full[x0:x0 + 64, y0:y0 + 64, z] = part
            centres[z] = np.array(ndimage.center_of_mass(part)) + (x0, y0) if part.sum() > 60 else np.nan
        centres = _steady(centres)
    coarse = full.reshape(nx, 2, ny, 2, nz).mean((1, 3))
    return coarse > 0.5, (centres - 0.5) / 2


def segment_t2w(volume, start_index, top, bottom):
    """Cord probability mask of a T2w volume (x, y at 0.5 mm; z in native slices) tracked up and down from a start."""
    nz = volume.shape[2]
    centres = np.full((nz, 2), np.nan)
    def one(z, centre, low=None):
        crop, starts = _crops(volume[:, :, [z]], [centre])
        scaled = _scale(crop)
        part = _largest(network("t2_sc")(scaled[..., None])[0, ..., 0] > 0.7)
        if part.sum() < 30 or part.sum() > 1200:
            return None
        return np.array(ndimage.center_of_mass(part)) + starts[0]
    # The head may have moved between the T2w scan and the EPI run: look around the expected place for the cord.
    first = int(start_index[2])
    found = [one(first, np.array(start_index[:2]) + (i, j)) for i in (0, -10, 10) for j in (0, -8, 8, -16, 16)]
    found = [f for f in found if f is not None]
    if found:                                             # the place most of the trials agree on
        votes = [sum(np.hypot(*(f - g)) < 4 for g in found) for f in found]
        start_index = np.r_[found[int(np.argmax(votes))], first]
    for step, stop in ((3, top), (-3, bottom)):       # every third slice; the last pass segments all
        centre, drift, lost = np.array(start_index[:2], float), np.zeros(2), 0
        for z in range(int(start_index[2]), stop, step):
            found = one(z, centre + drift)
            if found is None or np.hypot(*(found - centre - drift)) > 8:
                lost += 1
                centre = centre + drift
                if lost > 5:
                    break
                continue
            drift, centre, lost = 0.7 * drift + 0.3 * (found - centre), found, 0
            centres[z] = found
    zs = np.flatnonzero(np.isfinite(centres[:, 0]))
    zs = np.arange(zs[0], zs[-1] + 1)
    good = np.isfinite(centres[zs, 0])
    path = np.column_stack([np.interp(zs, zs[good], centres[zs[good], i]) for i in range(2)])
    crops, starts = _crops(volume[:, :, zs], path)
    prob = network("t2_sc")(_scale(crops)[..., None])[..., 0]
    parts = np.array([_largest(p > 0.7) for p in prob])
    return zs, path, parts, np.array(starts)


# ---------------------------------------------------------------- levels: the strip in front of the cord

STRIP = np.arange(-14, 26.1, 0.5)                         # mm in front of the cord's centre


@functools.lru_cache(maxsize=1)
def template_discs():
    """PAM50 z of the discs, by label (3 is C2/C3, 4 is C3/C4, ..., 8 is C7/T1)."""
    label = template("template/PAM50_label_disc.nii.gz")
    at = np.argwhere(label > 0)
    return {int(round(float(label[tuple(a)]))): int(a[2]) for a in at}


def disc_contrast(strip):
    """How disc-like each row of a strip is: darkness 9 to 17 mm in front of the cord, against its surroundings."""
    p = strip[:, (STRIP >= 9) & (STRIP <= 17)].mean(1)
    p = np.log(p + 0.05 * np.median(p))
    p = ndimage.gaussian_filter1d(p, 2) - ndimage.gaussian_filter1d(p, 14)
    return np.clip(-p / np.sqrt(ndimage.gaussian_filter1d(p ** 2, 40)), -2.5, 2.5)


STACK_LEVEL = 801           # PAM50 z of the C5/C6 disc, the 4th disc from C2/C3 (see find_discs)
OTHER_LEVEL = 834           # PAM50 z of the C4/C5 disc, the 4th disc if the count started one disc higher (a variant)


def find_discs(strip, middle, stack_level=STACK_LEVEL):
    """Rows of the discs C2/C3 to T1/T2 (labels 3 to 9) in a strip whose rows are 0.5 mm apart and run upwards.

    Dynamic programming over the seven discs: each should be dark, the vertebra between two discs should not, the
    spacings should be those of the PAM50 template times one scale (SD 1.5 mm each), and no disc should appear in
    the C2 vertebra and its dens above C2/C3. Which disc is which is settled by the Methods: the EPI stack was
    "centered rostrocaudally at level of 4th spinal disk", read as C5/C6 (the 4th from C2/C3). `middle` is the row of
    the stack's centre; its level has a Gaussian weight around that disc (SD 5 mm). `stack_level` is its PAM50 z. Returns
    the rows, the score, the scale, and the part of the score that comes from the image and the spacings alone.
    """
    d, n = disc_contrast(strip), len(strip)
    level = template_discs()
    gaps = -np.diff([level[k] for k in range(3, 10)])
    rows, best = np.arange(n), None
    for scale in np.arange(0.9, 1.36, 0.03):
        value, moves = d.copy(), []
        for gap in (gaps * scale)[::-1]:
            new, move = np.full(n, -1e9), np.zeros(n, int)
            for step in range(int(gap) - 8, int(gap) + 9):
                ok = rows >= step
                trial = np.full(n, -1e9)
                trial[ok] = (value[rows[ok] - step] - 0.5 * ((step - gap) / 3) ** 2
                             - 0.5 * d[rows[ok] - step // 2])
                better = trial > new
                new[better], move[better] = trial[better], step
            value = new + d
            moves.append(move)
        for i in np.flatnonzero(value > -1e8):
            above = d[i + 14:i + int(56 * scale)]
            if len(above) < 30:
                continue
            centre = level[3] + (middle - i) / scale
            total = (value[i] - 1.5 * max(above.max(), 0) - 0.5 * ((scale - 1.1) / 0.08) ** 2
                     - 0.5 * ((centre - stack_level) / 10) ** 2)
            if best is None or total > best[0]:
                best = (total, i, scale, moves, total + 0.5 * ((centre - stack_level) / 10) ** 2)
    if best is None:
        raise ValueError("no discs found")
    total, row, scale, moves, image = best
    found = [row]
    for move in moves[::-1]:
        found.append(found[-1] - move[found[-1]])
    return dict(zip(range(3, 10), (int(f) for f in found))), float(total), float(scale), float(image)


def levels(discs, n):
    """PAM50 z of each row, linear between discs and beyond them with the slope of the nearest pair."""
    level = template_discs()
    keys = sorted(discs, key=discs.get)
    x, y = np.array([discs[k] for k in keys], float), np.array([level[k] for k in keys], float)
    rows = np.arange(n)
    out = np.interp(rows, x, y)
    low, high = rows < x[0], rows > x[-1]
    out[low] = y[0] + (rows[low] - x[0]) * (y[1] - y[0]) / (x[1] - x[0])
    out[high] = y[-1] + (rows[high] - x[-1]) * (y[-1] - y[-2]) / (x[-1] - x[-2])
    return out


@functools.lru_cache(maxsize=2)
def t2w_bytes(name):
    return sd.fetch(name)


def relevel(a, stack_level):
    """The same centreline with the discs searched under another reading of the stack's level."""
    discs, score, scale, image = find_discs(a["strip"], a["middle"], stack_level)
    return dict(a, discs=discs, score=score, scale=scale, image=image, level=levels(discs, len(a["s"])))


def anatomy(sub, ses, epi_centres_mm):
    """The cord's centerline in the T2w image, and the PAM50 level of each point of it.

    `epi_centres_mm` are the cord centres of the EPI slices in scanner space; they start the tracking and give the
    prior for the level. Returns arrays by 0.5 mm of cord length: xyz (mm), level (PAM50 z), angle (rad), area of the cord
    (mm2), the strip, and `mask_gap`. The face is masked in these images by setting every coronal plane in front of a flat cut
    to zero; `mask_gap` is the smallest distance (mm) from the part of the strip that find_discs reads (up to 17 mm in
    front of the cord, T1/T2 to 28 mm above C2/C3) to that cut, negative if the strip reaches into it.
    """
    name = f"sub-{sub}/ses-{ses}/anat/sub-{sub}_ses-{ses}_T2w.nii.gz"
    image = nib.as_closest_canonical(nifti(t2w_bytes(name)))
    data, affine = np.asarray(image.dataobj).astype("f4")[::-1], image.affine.copy()    # x now runs right to left
    affine[:, 3] = affine @ [data.shape[0] - 1, 0, 0, 1]
    affine[:, 0] *= -1
    step = np.abs(np.diag(affine)[:3])
    inverse = np.linalg.inv(affine)
    to_index = lambda p: (inverse[:3, :3] @ np.atleast_2d(p).T).T + inverse[:3, 3]
    fine = ndimage.zoom(data, (step[0] / 0.5, step[1] / 0.5, 1), order=1, grid_mode=True, mode="nearest")
    ratio = np.array(fine.shape[:2]) / data.shape[:2]
    start = to_index(epi_centres_mm[len(epi_centres_mm) // 2])[0]
    begin = np.r_[(start[:2] + 0.5) * ratio - 0.5, round(start[2])]
    top = min(data.shape[2], int(start[2] + 110 / step[2]))
    zs, path, parts, starts = segment_t2w(fine, begin, top, max(-1, int(start[2] - 75 / step[2])))
    centre = np.array([np.array(ndimage.center_of_mass(p)) + s if p.sum() > 20 else c
                       for p, s, c in zip(parts, starts, path)])
    smooth = np.column_stack([ndimage.gaussian_filter1d(centre[:, i], 4 / step[2], mode="nearest") for i in range(2)])
    index = np.column_stack([(smooth + 0.5) / ratio - 0.5, zs])
    points = index @ affine[:3, :3].T + affine[:3, 3]
    # Rotation of the cord about its axis, from the second moments of the mask (centermassrot), smoothed along it.
    moments = []
    for p in parts:
        x, y = np.nonzero(p)
        c = np.cov(x, y) if len(x) > 20 else np.eye(2)
        moments.append([c[0, 0] - c[1, 1], 2 * c[0, 1]])
    moments = ndimage.gaussian_filter1d(np.array(moments), 10 / step[2], axis=0, mode="nearest")
    angle = 0.5 * np.arctan2(moments[:, 1], moments[:, 0])
    length = np.r_[0, np.cumsum(np.linalg.norm(np.diff(points, axis=0), axis=1))]
    s = np.arange(0, length[-1], 0.5)
    xyz = np.column_stack([np.interp(s, length, points[:, i]) for i in range(3)])
    angle = np.interp(s, length, angle)
    tangent = ndimage.gaussian_filter1d(np.gradient(xyz, axis=0), 6, axis=0, mode="nearest")
    front = np.column_stack([np.zeros(len(s)), tangent[:, 2], -tangent[:, 1]])
    front /= np.linalg.norm(front, axis=1, keepdims=True)
    strip = 0
    filled = np.flatnonzero((data != 0).mean((0, 2)) > 0.01)
    cut = affine[1, 1] * (filled[-1] + 0.5) + affine[1, 3]                  # front edge (mm) of the last plane with an image
    for side in np.linspace(-3, 3, 7):
        at = xyz[:, None] + front[:, None] * STRIP[None, :, None] + np.array([side, 0, 0])
        strip = strip + ndimage.map_coordinates(data, to_index(at.reshape(-1, 3)).T, order=1,
                                                mode="nearest").reshape(len(s), len(STRIP))
    middle = np.argmin(np.linalg.norm(xyz - epi_centres_mm.mean(0), axis=1))
    strip = strip / 7
    area = np.interp(s, length, parts.sum((1, 2)) * 0.25 * np.gradient(points[:, 2]) / np.maximum(np.gradient(length), 1e-6))
    out = relevel(dict(s=s, xyz=xyz, angle=angle, strip=strip, middle=int(middle), area=area), STACK_LEVEL)
    read = slice(max(out["discs"][9], 0), out["discs"][3] + 57)
    return dict(out, mask_gap=float(cut - (xyz[read, 1] + 17 * front[read, 1]).max()))


# ---------------------------------------------------------------- normalization

ANGLES = np.linspace(-np.pi, np.pi, 73)[:-1]


def outline(mask, centre):
    """Radius of a 2D mask at 72 angles around a centre, smoothed to its first four harmonics."""
    soft = ndimage.gaussian_filter(ndimage.zoom(mask.astype(float), 2, order=1, grid_mode=True, mode="nearest"), 1.0)
    r = np.arange(0, 14, 0.05) / 1.0
    x = ((centre[0] + 0.5) * 2 - 0.5)[..., None] + 2 * r * np.cos(ANGLES)[:, None]
    y = ((centre[1] + 0.5) * 2 - 0.5)[..., None] + 2 * r * np.sin(ANGLES)[:, None]
    inside = ndimage.map_coordinates(soft, [x, y], order=1) > 0.5
    radius = inside.sum(1) * 0.05
    wave = np.fft.rfft(radius)
    wave[5:] = 0
    return np.fft.irfft(wave, len(ANGLES))


@functools.lru_cache(maxsize=1)
def template_outline():
    cord = template("template/PAM50_cord.nii.gz")[:, :, Z0:Z1] > 0
    centres = np.array([ndimage.center_of_mass(cord[:, :, i]) for i in range(cord.shape[2])])
    radii = np.array([outline(cord[:, :, i], centres[i]) for i in range(cord.shape[2])]) * 0.5
    return ndimage.gaussian_filter1d(centres, 2, axis=0), ndimage.gaussian_filter1d(radii, 2, axis=0)


def warp(anatomy_, affine, seg, centres):
    """EPI voxel coordinates (3 x 141 x 141 x n) of every PAM50 voxel in slices Z0 to Z1."""
    level = ndimage.gaussian_filter1d(anatomy_["level"], 6, mode="nearest")      # no kinks at the discs
    z = np.arange(Z0, Z1)
    row = np.interp(z, level, np.arange(len(level)))
    at = np.column_stack([np.interp(row, np.arange(len(level)), anatomy_["xyz"][:, i]) for i in range(3)])
    turn = np.interp(row, np.arange(len(level)), anatomy_["angle"])
    inverse = np.linalg.inv(affine)
    k = (at @ inverse[:3, :3].T + inverse[:3, 3])[:, 2]
    nz = seg.shape[2]
    sizes = seg.sum((0, 1))
    good = np.flatnonzero(sizes > 15)
    radii = np.array([outline(seg[:, :, i], centres[i]) for i in good])
    centre = np.array([ndimage.center_of_mass(seg[:, :, i]) for i in good])
    at_k = np.clip(k, good[0], good[-1])
    c = np.column_stack([np.interp(at_k, good, centre[:, i]) for i in range(2)])
    radius = np.column_stack([np.interp(at_k, good, radii[:, i]) for i in range(len(ANGLES))])
    centre_t, radius_t = template_outline()
    x, y = np.indices((141, 141))
    out = np.empty((3, 141, 141, len(z)), "f4")
    for i in range(len(z)):
        dx, dy = (x - centre_t[i, 0]) * 0.5, (y - centre_t[i, 1]) * 0.5
        rho, theta = np.hypot(dx, dy), np.arctan2(dy, dx)
        inner = np.interp(theta, ANGLES, radius_t[i], period=2 * np.pi)
        theta = theta + turn[i]
        outer = np.interp(theta, ANGLES, radius[i], period=2 * np.pi)
        r = np.where(rho <= inner, rho * outer / inner, outer + rho - inner)
        out[0, :, :, i], out[1, :, :, i], out[2, :, :, i] = c[i, 0] + r * np.cos(theta), c[i, 1] + r * np.sin(theta), k[i]
    return out


def to_template(volume, coords):
    """Spline interpolation of an EPI map in PAM50 space; zero outside the slice stack."""
    nz = volume.shape[2]
    padded = np.pad(volume, ((0, 0), (0, 0), (4, 4)), mode="edge")
    out = ndimage.map_coordinates(padded, [coords[0], coords[1], coords[2] + 4], order=3, mode="nearest", output="f4")
    out[(coords[2] < -0.5) | (coords[2] > nz - 0.5)] = 0
    return out


# ---------------------------------------------------------------- GLM

def double_gamma(t):
    """FSL's double-gamma response: gamma of mean 6 s and SD 2.449 s minus a sixth of one of mean 16 s and SD 4 s."""
    g = lambda mean, sd_: stats.gamma.pdf(t, (mean / sd_) ** 2, scale=sd_ ** 2 / mean)
    return g(6, 2.449) - g(16, 4) / 6


def highpass(x, cutoff=100.0):
    """FSL's high-pass (fslmaths -bptf): subtract a Gaussian-weighted running line fit. Time on the first axis."""
    n, sigma = len(x), cutoff / 2 / TR
    lag = np.arange(n)[:, None] - np.arange(n)[None]
    w = np.exp(-0.5 * (lag / sigma) ** 2) * (np.abs(lag) <= int(sigma * 3))
    s0, s1, s2 = w.sum(0), (w * lag).sum(0), (w * lag ** 2).sum(0)
    fit = (w * (s2 - s1 * lag)) / (s0 * s2 - s1 ** 2)
    return x - fit.T @ x


def heat_regressors(onsets, fine=0.05):
    """Heat onsets (1 s) convolved with the response, and the temporal derivative, at each volume, high-passed."""
    t = np.arange(0, N_VOLUMES * TR, fine)
    box = np.zeros(len(t))
    for onset in onsets:
        box[(t >= onset) & (t < onset + 1)] = 1
    response = np.convolve(box, double_gamma(np.arange(0, 32, fine)))[:len(t)] * fine
    index = np.round((np.arange(N_VOLUMES) + 0.5) * TR / fine).astype(int)      # FEAT samples in mid-volume
    return highpass(np.column_stack([response[index], np.gradient(response, fine)[index]]))


def noise_regressors(rpeaks, resp, slice_times):
    """The 32 PNM regressors for each slice (z x t x 32): cardiac and respiratory order 4, interactions 2 by 2.

    Cardiac phase runs linearly from one R-peak to the next; respiratory phase is the histogram-equalised depth with
    the sign of its slope (Glover et al. 2000; Brooks et al. 2008). `resp` is at 100 Hz, smoothed by 0.1 s.
    """
    beats = np.asarray(rpeaks) / 1000.0
    period = np.median(np.diff(beats))
    beats = np.r_[np.arange(beats[0] - period, -2 * period, -period)[::-1], beats,
                  np.arange(beats[-1] + period, N_VOLUMES * TR + 2 * period, period)]
    breath = ndimage.gaussian_filter1d(resp.astype(float), 10)
    breath = breath - breath.min()
    depth = np.clip((breath / breath.max() * 100).astype(int), 0, 99)
    share = np.cumsum(np.bincount(depth, minlength=100)) / len(depth)
    slope = np.sign(np.gradient(ndimage.gaussian_filter1d(breath, 20)))
    phase = np.pi * share[depth] * np.where(slope == 0, 1, slope)
    times = np.arange(N_VOLUMES)[None] * TR + np.asarray(slice_times)[:, None]
    c = 2 * np.pi * np.interp(times, beats, np.arange(len(beats)))
    r = phase[np.clip((times * 100).astype(int), 0, len(phase) - 1)]
    out = [f(m * p) for p in (c, r) for m in range(1, 5) for f in (np.cos, np.sin)]
    out += [f(m * c + sign * n * r) for m in (1, 2) for n in (1, 2) for sign in (1, -1) for f in (np.cos, np.sin)]
    return np.stack(out, axis=-1)


def susan(data, mean, threshold, fwhm=2.0):
    """SUSAN smoothing (Smith and Brady 1997) with the mean image as the guide. Slices are 5 mm apart, so the 0.85 mm
    Gaussian has no weight between them."""
    sigma = fwhm / 2.3548
    total, weight = np.zeros_like(data), np.zeros(mean.shape, "f4")
    for i in range(-3, 4):
        for j in range(-3, 4):
            if np.hypot(i, j) > 3:
                continue
            near = np.roll(mean, (i, j), (0, 1))
            w = np.exp(-(i * i + j * j) / (2 * sigma ** 2) - ((near - mean) / threshold) ** 2).astype("f4")
            total += w[..., None] * np.roll(data, (i, j), (0, 1))
            weight += w
    return total / weight[..., None]


def glm(data, heat, nuisance, n_contrasts=1):
    """Least squares per slice. `heat`: t x p, `nuisance`: list of t x q per slice. Returns beta and z of the heat
    columns 0, 2, ... (one per contrast), each x, y, z, contrast."""
    nx, ny, nz, nt = data.shape
    beta, zmap = np.zeros((nx, ny, nz, n_contrasts), "f4"), np.zeros((nx, ny, nz, n_contrasts), "f4")
    for k in range(nz):
        design = np.column_stack([heat, nuisance[k]])
        design = design - design.mean(0)
        design = design[:, np.abs(design).sum(0) > 1e-9]
        y = data[:, :, k].reshape(-1, nt).T.astype(float)
        y = y - y.mean(0)
        inverse = np.linalg.pinv(design)
        b = inverse @ y
        df = nt - 1 - np.linalg.matrix_rank(design)
        variance = ((y - design @ b) ** 2).sum(0) / df
        spread = inverse @ inverse.T
        for c in range(n_contrasts):
            t = b[2 * c] / np.sqrt(np.maximum(variance * spread[2 * c, 2 * c], 1e-12))
            beta[:, :, k, c] = b[2 * c].reshape(nx, ny)
            zmap[:, :, k, c] = (np.sign(t) * -special.ndtri(special.stdtr(df, -np.abs(t)))).reshape(nx, ny)
    return beta, zmap


# ---------------------------------------------------------------- group test

def group_test(maps, rng, n_perm=5000):
    """One-sample t-test with sign flipping (FSL randomise -1 -x). `maps`: participants x voxels.

    Returns t, the uncorrected and the family-wise corrected p of each voxel (positive effect). The first
    permutation is the data themselves, as in randomise.
    """
    n = len(maps)
    x = np.asarray(maps, "f4")
    square = (x ** 2).sum(0)
    def tmap(signs):
        mean = signs @ x / n
        return mean / np.sqrt(np.maximum(square / n - mean ** 2, 1e-20) / (n - 1))
    observed = tmap(np.ones((1, n), "f4"))[0]
    count, count_max = np.ones(x.shape[1]), np.ones(x.shape[1])
    done = 1
    while done < n_perm:
        size = min(250, n_perm - done)
        t = tmap(rng.choice(np.array([-1, 1], "f4"), size=(size, n)))
        count += (t >= observed - 1e-6).sum(0)
        count_max += n_ge(t.max(1), observed)
        done += size
    return observed, count / n_perm, count_max / n_perm


def uncorrected(maps, rng, n_perm=1000000, screen=0.02):
    """Uncorrected p of each voxel from many more sign flips than randomise's 5000, otherwise as group_test.

    With 5000, p < 0.001 allows 3 exceedances beside the data themselves, so voxel counts move with the seed. For fixed
    squares t rises with the sum over participants, so the sums are compared. Voxels whose parametric p is above `screen`
    are far from 0.001; they keep that p and are not permuted."""
    x = np.asarray(maps, "f4")
    with np.errstate(all="ignore"):
        p = np.nan_to_num(stats.ttest_1samp(x.astype(float), 0, alternative="greater").pvalue, nan=1.0)
    near = p <= screen
    x = x[:, near]
    observed = x.sum(0) - 1e-5 * np.sqrt((x ** 2).sum(0) * len(x))
    count, done = np.ones(x.shape[1]), 1
    while done < n_perm:
        size = min(2000, n_perm - done)
        count += ((rng.integers(0, 2, size=(size, len(x)), dtype="i1") * 2 - 1).astype("f4") @ x >= observed).sum(0)
        done += size
    p[near] = count / n_perm
    return p


def n_ge(maxima, observed):
    order = np.sort(maxima)
    return len(order) - np.searchsorted(order, observed - 1e-6)


def dice(a, b):
    total = a.sum() + b.sum()
    return 2 * (a & b).sum() / total if total else np.nan


# ---------------------------------------------------------------- smoothness (AFNI 3dFWHMx)

def smoothness(data, mask, voxel=(1.0, 1.0, 5.0), option="none"):
    """Spatial smoothness (mm) in a mask as AFNI's 3dFWHMx gives it: the classic FWHM and the ACF's effective FWHM.

    Written from 3dFWHMx.c and mri_fwhm.c (github.com/afni/afni). `option`: "none" (the program's default), "demed" (each
    voxel's median removed) or "detrend" (what its help recommends for fMRI series: a quadratic and NT/30 sine and cosine
    pairs removed, then each series divided by its median absolute deviation).
    Classic: per volume and axis from the variance of first differences; geometric mean over volumes, then over axes.
    ACF: per volume at every 3D offset within max(3 x classic, 4 x cube root of the voxel volume) mm, averaged over
    volumes and over offsets of equal length; fitted with a exp(-r^2/2b^2) + (1-a) exp(-r/c); twice the radius at which
    the fitted curve, joined linearly between the radii sampled, crosses 0.5.
    """
    from scipy.optimize import least_squares
    where = np.argwhere(mask)
    series = data[mask].astype(float)
    nt = series.shape[1]
    if option == "demed":
        series = series - np.median(series, axis=1, keepdims=True)
    elif option == "detrend":
        t = np.arange(nt)
        basis = [np.ones(nt), t, t ** 2] + [f(2 * np.pi * k * t / nt) for k in range(1, nt // 30 + 1) for f in (np.cos, np.sin)]
        q = np.linalg.qr(np.column_stack(basis))[0]
        series = series - (series @ q) @ q.T
        series = series - np.median(series, axis=1, keepdims=True)
        series = series / np.maximum(np.median(np.abs(series), axis=1, keepdims=True), 1e-9)
    row = np.full(tuple(np.array(mask.shape) + 20), -1)                 # row of each voxel, with a margin for the offsets
    row[tuple(where.T + 10)] = np.arange(len(where))
    def pairs(offset):
        other = row[tuple(where.T + 10 + np.array(offset)[:, None])]
        return np.flatnonzero(other >= 0), other[other >= 0]
    variance = series.var(axis=0, ddof=1)
    widths = []
    for axis in range(3):
        i, j = pairs(np.eye(3, dtype=int)[axis])
        share = 1 - 0.5 * (series[j] - series[i]).var(axis=0, ddof=1) / variance
        ok = (share > 0) & (share < 1)
        if ok.any():
            widths.append(np.exp(np.log(2.35482 * np.sqrt(-1 / (4 * np.log(share[ok]))) * voxel[axis]).mean()))
    classic = float(np.exp(np.mean(np.log(widths)))) if widths else np.nan
    radius = np.nanmax([2.999 * classic, 3.999 * np.prod(voxel) ** (1 / 3)])
    reach = [int(radius // v) for v in voxel]
    centred = series - series.mean(0)
    found = {}
    for i in range(-min(reach[0], 9), min(reach[0], 9) + 1):
        for j in range(-min(reach[1], 9), min(reach[1], 9) + 1):
            for k in range(0, min(reach[2], 9) + 1):
                r = np.sqrt((i * voxel[0]) ** 2 + (j * voxel[1]) ** 2 + (k * voxel[2]) ** 2)
                if r == 0 or r > radius or (k == 0 and (i < 0 or (i == 0 and j < 0))):      # offsets and their opposites are equal
                    continue
                a, b = pairs((i, j, k))
                if len(a) > 5:
                    found.setdefault(round(r, 3), []).append(np.mean((centred[a] * centred[b]).sum(0) / variance / (len(a) - 1)))
    radii = np.array([0] + sorted(found))
    rho = np.array([1] + [np.mean(found[r]) for r in sorted(found)])
    curve = lambda p: p[0] * np.exp(-radii ** 2 / (2 * p[1] ** 2)) + (1 - p[0]) * np.exp(-radii / p[2])
    first = np.argmax(rho <= 0.5) or len(rho) - 1
    slope = 1 / np.log(min(max(rho[first], 1e-3), 0.99))
    b0, c0 = np.sqrt(-0.5 * slope) * radii[first], -radii[first] * slope
    fits = [least_squares(lambda p: curve(p) - rho, [a0, b0, c0], bounds=([0.006, 0.05 * b0, 0.05 * c0], [0.994, 5.55 * b0, 5.55 * c0]))
            for a0 in (0.1, 0.5, 0.9)]
    model = curve(min(fits, key=lambda f: f.cost).x)
    at = np.argmax(model < 0.5)
    acf = 2 * np.interp(0.5, model[[at, at - 1]], radii[[at, at - 1]]) if at else np.nan
    return dict(classic=classic, acf=float(acf))


# ---------------------------------------------------------------- one session

def tsnr(data, seg):
    """Temporal mean over SD, averaged in the cord, per slice."""
    ratio = data.mean(-1) / np.maximum(data.std(-1, ddof=1), 1e-6)
    return np.array([ratio[:, :, k][seg[:, :, k]].mean() if seg[:, :, k].any() else np.nan for k in range(seg.shape[2])])


def voxels():
    """Index of the PAM50 voxels maps are kept for: the dilated cord, slices 763 to 876 (03_GroupLevel.sh)."""
    return masks()["dilated"] & masks()["range"]


def preprocess(names, radius=11, dtype="f4"):
    """Denoise the runs singly, then correct motion over all of them together (one run for the Reliability Run).

    `radius` (mm) is the distance from the cord's centre within which voxels are denoised, to keep to the time limit.
    The motion mask is a cylinder of 41 voxels whatever the radius.
    """
    raw, affine, lengths, whole = [], None, [], []
    for name in names:
        data, affine, n = load_epi(name)
        lengths.append(n)
        whole.append(data[..., ::20].copy())
        if not raw:
            _, centres = segment_epi(data.mean(-1))
            low = np.maximum(np.floor(centres.min(0)).astype(int) - HALF, 0)
            high = np.minimum(np.ceil(centres.max(0)).astype(int) + HALF, data.shape[:2])
        raw.append(data[low[0]:high[0], low[1]:high[1]].copy())
        mean_full = data.mean(-1) if len(raw) == 1 else mean_full + data.mean(-1)
        del data
    mean_full /= len(names)
    local = centres - low
    x, y = np.indices(raw[0].shape[:2])
    away = np.stack([np.hypot(x - cx, y - cy) for cx, cy in local], axis=-1)
    cylinder = away <= 20.5
    clean = [mppca(r, away <= radius + 0.5, dtype) for r in raw]
    dx, dy, moved = correct_motion(clean, cylinder)
    box = (slice(low[0], high[0]), slice(low[1], high[1]))
    return dict(raw=raw, clean=clean, moved=moved, dx=dx, dy=dy, affine=affine, lengths=lengths, whole=whole, box=box,
                low=low, cylinder=cylinder, mean_full=mean_full, away=away)


def correct_motion(runs, cylinder):
    """The two passes of 01_DenoiseMoco.sh: onto the mean, then onto the mean of the corrected series. Volumes are
    aligned one by one to a common target, so runs are handled one after the other, which keeps memory low."""
    target = np.mean([r.mean(-1) for r in runs], axis=0)
    for _ in range(2):
        shifts = [motion(r, target, cylinder, passes=3) for r in runs]
        moved = [_bspline_shift(r, dx, dy) for r, (dx, dy) in zip(runs, shifts)]
        target = np.mean([m.mean(-1) for m in moved], axis=0)
    return (np.concatenate([a for a, _ in shifts], 1), np.concatenate([b for _, b in shifts], 1),
            np.concatenate(moved, axis=-1))


def heartbeat_fit(data, where, rpeaks, slice_times, shifts=(0,)):
    """How well heartbeats explain an EPI series: the 95th percentile, over the voxels of `where`, of the variance share
    of 8 cardiac regressors, after a cubic trend. One value per shift (s) of the R-peaks, which wrap around.

    Only the heartbeats recorded during this very run, on the scanner's clock, explain the series better than chance,
    so this tells whether a physiology file belongs to a run. No part of the paper's analysis."""
    trend = np.linalg.qr(np.vander(np.linspace(-1, 1, N_VOLUMES), 4))[0]
    series = [data[:, :, k][where[:, :, k]].T.astype(float) for k in range(data.shape[2])]
    series = [s - trend @ (trend.T @ s) for s in series]
    out = []
    for shift in shifts:
        beats = np.sort((np.asarray(rpeaks) + shift * 1000) % (N_VOLUMES * TR * 1000))
        pnm, share = noise_regressors(beats, np.sin(np.arange(28800) / 60.0), slice_times), []
        for k, s in enumerate(series):
            x = pnm[k][:, :8] - trend @ (trend.T @ pnm[k][:, :8])
            q = np.linalg.qr(x)[0]
            share.append(((q.T @ s) ** 2).sum(0) / np.maximum((s ** 2).sum(0), 1e-9))
        out.append(float(np.percentile(np.concatenate(share), 95)))
    return out


def normalization_dice(mean):
    """Dice of the segmented normalized mean EPI (Z0 to Z1 of PAM50) and the PAM50 cord, slices 763 to 876.

    2_segmentation_overlap.sh and 3_get_DCsegmentations_Moco.py: the normalized EPI is segmented with the t2s network.
    The network is run around the PAM50 cord's centre (x = y = 70) at the template's 0.5 mm."""
    volume = np.nan_to_num(mean)[:, :, 763 - Z0:877 - Z0]
    crops, starts = _crops(volume, np.full((volume.shape[2], 2), 70.0))
    prob = network("t2s_sc")(_scale(crops)[..., None])[..., 0]
    seg = np.zeros(volume.shape, bool)
    for z, (x0, y0) in enumerate(starts):
        if crops[z].std() > 0:
            seg[x0:x0 + 64, y0:y0 + 64, z] = _largest(prob[z] > 0.89)
    return dice(seg, masks()["cord"][:, :, 763 - Z0:877 - Z0])


@functools.lru_cache(maxsize=1)
def t2s_reference():
    return template("template/PAM50_t2s.nii.gz")[:, :, Z0:Z1].astype("f4")


def normalization_image(mean):
    """Agreement of the normalized mean EPI with the T2*-weighted image of PAM50 (Pearson's r over the voxels of the dilated
    cord, slice by slice, averaged over slices 763 to 876). A check of this attempt, not a measure of the paper: unlike
    normalization_dice it uses no segmentation."""
    reference, inside, out = t2s_reference(), masks()["dilated"], []
    for k in range(763 - Z0, 877 - Z0):
        a, b = mean[:, :, k][inside[:, :, k]], reference[:, :, k][inside[:, :, k]]
        if (a != 0).all() and a.std() > 0:
            out.append(np.corrcoef(a, b)[0, 1])
    return float(np.mean(out))


def segment_box(p, mean):
    full = p["mean_full"].copy()
    full[p["box"]] = mean
    seg, _ = segment_epi(full)
    return seg


# What goes in front of a map's name: SD limit, and whether the zeros of the metrics enter the mean and SD (outlier_volumes).
OUTLIER_RULES = {"": (3, True), "sd2_": (2, True), "nz_": (3, False)}


def noise_model(data, seg, rpeaks, resp, slice_times, dx, dy, cylinder):
    """Nuisance regressors per slice, one list for each rule in OUTLIER_RULES, and the motion metrics."""
    pnm = noise_regressors(rpeaks, resp, slice_times)
    ball = np.sum((np.indices((9, 9, 9)) - 4) ** 2, axis=0) <= 16
    around = ndimage.binary_dilation(seg, ball)           # sct_maths -dilate 4
    dvars, refrms = outlier_metrics(data, cylinder)
    common = []
    for k in range(seg.shape[2]):
        series = data[:, :, k][around[:, :, k]]
        variance = series.var(axis=1)
        csf = series[variance >= np.percentile(variance, 90)].mean(0)
        common.append(np.column_stack([pnm[k], csf, dx[k], dy[k]]))
    spikes = [np.eye(data.shape[3])[:, outlier_volumes(dvars, refrms, *rule)] for rule in OUTLIER_RULES.values()]
    return [[np.column_stack([c, s]) for c in common] for s in spikes], dict(dvars=dvars, refrms=refrms)


def feat_input(data, whole):
    """SUSAN smoothing, scaling to a median of 10000 and high-pass, as FEAT. `whole`: some whole volumes, for the
    2nd and 98th percentiles and the median of the image."""
    low, high = np.percentile(whole, (2, 98))
    inside = whole[whole.min(-1) > low + 0.01 * (high - low)]
    median = np.median(inside)
    smooth = susan(data, data.mean(-1), 0.75 * (median - low)) * (10000 / median)
    mean = smooth.mean(-1, keepdims=True)
    shape = smooth.shape
    return highpass(smooth.reshape(-1, shape[3]).T.astype(float)).T.reshape(shape).astype("f4") + mean


def right_horn_series(data, coords, low):
    """Mean of the right dorsal horn voxels of each slice (1_ExtractDHR.sh): z x t."""
    horn = masks()["dh_right"]
    at = coords[:, horn]
    near = np.abs(at[2] - np.round(at[2])) <= 0.05 + 1e-6
    index = np.unique(np.round(at[:, near]).astype(int), axis=1)
    out = np.zeros((data.shape[2], data.shape[3]))
    for k in range(data.shape[2]):
        here = index[:, index[2] == k]
        if here.shape[1]:
            out[k] = data[here[0] - low[0], here[1] - low[1], k].mean(0)
    return out


def epi_centres(seg, affine):
    centre = _steady(np.array([ndimage.center_of_mass(seg[:, :, k]) if seg[:, :, k].sum() > 15 else (np.nan, np.nan)
                               for k in range(seg.shape[2])]), 4.0)
    return centre, np.column_stack([centre, np.arange(seg.shape[2])]) @ affine[:3, :3].T + affine[:3, 3]


READINGS = ("main", "c45")              # levels as found, and with the 4th disc read as C4/C5


def registrations(row, affine, seg_full, mm, centres, low):
    """EPI coordinates of the PAM50 voxels under each reading of the levels, and the anatomy behind each."""
    a = anatomy(row["sub"], row["ses"], mm)
    each = {"main": a, "c45": relevel(a, OTHER_LEVEL)}
    coords = {key: warp(value, affine, seg_full, centres) for key, value in each.items()}
    local = {key: c[:, voxels()] - np.array([low[0], low[1], 0])[:, None] for key, c in coords.items()}
    return each, coords, local


def reliability_session(job):
    """Everything the claims need from one Reliability Run. `job`: the run's row and its peripheral record.

    Maps are named <design>_<beta or z>, with "sd2_" or "nz_" in front for the other rules on outlier volumes
    (OUTLIER_RULES) and "c45_" for the other reading of the levels (READINGS)."""
    row, physio = job
    p = preprocess([row["bold"]], radius=11, dtype="f4")
    data = p["moved"]
    seg_full = segment_box(p, data.mean(-1))
    seg = seg_full[p["box"]]
    centres, mm = epi_centres(seg_full, p["affine"])
    each, coords, local = registrations(row, p["affine"], seg_full, mm, centres, p["low"])
    a, main = each["main"], coords["main"]
    times = sd.read_json(row["sidecar"])["SliceTiming"]
    noises, metrics = noise_model(data, seg, physio["Rpeak"], physio["resp"], times, p["dx"], p["dy"], p["cylinder"])
    prepared = feat_input(data, p["whole"][0])
    onsets = physio["onsets"]
    horn = right_horn_series(data, main, p["low"])
    maps = {}
    other = right_horn_series(data, coords["c45"], p["low"])                         # the horn lies elsewhere under the other levels
    beta, z = glm(prepared, heat_regressors(onsets), [np.column_stack([n, h]) for n, h in zip(noises[0], other)])
    maps["c45_horn_beta"], maps["c45_horn_z"] = to_template(beta[..., 0], local["c45"]), to_template(z[..., 0], local["c45"])
    for prefix, noise in zip(OUTLIER_RULES, noises):
        designs = {"main": ([onsets], noise), "horn": ([onsets], [np.column_stack([n, h]) for n, h in zip(noise, horn)]),
                   "odd_even": ([onsets[::2], onsets[1::2]], noise), "early_late": ([onsets[:10], onsets[10:]], noise)}
        for key, (sets, nuisance) in designs.items():
            beta, z = glm(prepared, np.column_stack([heat_regressors(s) for s in sets]), nuisance, len(sets))
            for reading in READINGS if prefix == "" and key != "horn" else ("main",):
                start = prefix + ("" if reading == "main" else reading + "_") + key
                for c in range(len(sets)):
                    tag = start if len(sets) == 1 else f"{start}_{c + 1}"
                    maps[tag + "_beta"] = to_template(beta[..., c], local[reading])
                    if len(sets) == 1:
                        maps[tag + "_z"] = to_template(z[..., c], local[reading])
    if (row["sub"], row["ses"]) == ("18", "01"):          # the pupil file's markers follow another order of stimuli
        eye = physio["eye_onsets"] / 100.0
        beta, _ = glm(prepared, heat_regressors(onsets[0] + eye - eye[0]), noises[0])
        maps["eye_order_beta"] = to_template(beta[..., 0], local["main"])
    # Quality: tSNR per slice, smoothness before and after denoising, overlap of the normalized cord with PAM50.
    raw, clean = p["raw"][0], p["clean"][0]
    raw_moved = _bspline_shift(raw, p["dx"], p["dy"])
    quality = {"tsnr": tsnr(data, seg)}
    for key, series in dict(raw=raw, clean=clean, raw_moved=raw_moved, clean_moved=data).items():
        quality[f"tsnr_{key}"] = np.nanmean((series.mean(-1) / np.maximum(series.std(-1, ddof=1), 1e-6))[seg])
        for option in ("none", "demed", "detrend"):
            quality[f"smooth_{key}_{option}"] = smoothness(series, seg, option=option)
    mean_in_template = to_template(data.mean(-1), main - np.array([p["low"][0], p["low"][1], 0])[:, None, None, None])
    near = outlier_metrics(data, p["away"] <= 11.5)
    quality["refrms"], quality["refrms_near"] = metrics["refrms"], near[1]
    for limit in (3, 2):
        for zeros in (True, False):
            quality["outliers", limit, zeros] = len(outlier_volumes(metrics["dvars"], metrics["refrms"], limit, zeros))
        quality["outliers_near", limit] = len(outlier_volumes(*near, limit))
    quality["normalization"] = normalization_dice(mean_in_template)
    quality["normalization_image"] = normalization_image(mean_in_template)
    quality["heartbeat"] = heartbeat_fit(raw, p["cylinder"], physio["Rpeak"], times, shifts=(0, 50, 100, 150, 200, 250))
    z_index = np.round(np.interp(np.arange(16), main[2, 70, 70], np.arange(Z0, Z1))).astype(int)
    sizes = seg.sum((0, 1))
    small = []
    for k in np.flatnonzero(sizes < 15):                  # slices with hardly any cord found, to be looked at
        cx, cy = np.round(centres[k] - p["low"]).astype(int)
        part = slice(max(cx - 16, 0), cx + 16), slice(max(cy - 16, 0), cy + 16), k
        small.append((int(k), data.mean(-1)[part].astype("f4"), seg[part]))
    return dict(sub=row["sub"], ses=row["ses"], maps=maps, quality=quality, volumes=p["lengths"][0],
                motion=(np.abs(p["dx"]).max(), np.abs(p["dy"]).max()), cover=(main[2, 70, 70, 0], main[2, 70, 70, -1]),
                levels={key: {k: v[k] for k in ("discs", "score", "scale", "image", "middle")} |
                        {"centre": float(v["level"][v["middle"]])} for key, v in each.items()},
                strip=a["strip"].astype("f4"), level=a["level"], area=a["area"], codes="".join(nib.aff2axcodes(p["affine"])),
                mask_gap=a["mask_gap"],
                seg_voxels=sizes, small=small, slice_levels=z_index)


def main_maps(data, rows, physio, p, dx, dy, whole):
    """Registration from the mean of `data` and one GLM per run; maps averaged over the runs, in PAM50 space. Keys as in
    reliability_session: beta and z, and the same with sd2_, nz_ and c45_ in front."""
    seg_full = segment_box(p, data.mean(-1))
    centres, mm = epi_centres(seg_full, p["affine"])
    each, _, local = registrations(rows[0], p["affine"], seg_full, mm, centres, p["low"])
    beta, z = [0] * len(OUTLIER_RULES), [0] * len(OUTLIER_RULES)
    for i, (row, ph) in enumerate(zip(rows, physio)):
        part = slice(i * N_VOLUMES, (i + 1) * N_VOLUMES)
        run = data[..., part]
        seg = segment_box(p, run.mean(-1))[p["box"]]      # one CSF mask per run, as 01_DenoiseMocoCombined.sh
        times = sd.read_json(row["sidecar"])["SliceTiming"]
        known = ph["physio_ok"]
        noises, _ = noise_model(run, seg, ph["Rpeak"] if known else np.arange(0, 288000, 900),
                                ph["resp"] if known else np.sin(np.arange(28800) / 60.0), times,
                                dx[:, part], dy[:, part], p["cylinder"])
        prepared = feat_input(run, whole[i])
        for j, noise in enumerate(noises):
            b, s = glm(prepared, heat_regressors(ph["onsets"]), noise if known else [n[:, 32:] for n in noise])
            beta[j], z[j] = beta[j] + b[..., 0] / len(rows), z[j] + s[..., 0] / len(rows)
    out = dict(score=each["main"]["score"], smallest=int(seg_full.sum((0, 1)).min()), centre=float(each["main"]["level"][each["main"]["middle"]]))
    for prefix, b, s in zip(OUTLIER_RULES, beta, z):
        out[prefix + "beta"], out[prefix + "z"] = to_template(b, local["main"]), to_template(s, local["main"])
    out["c45_beta"], out["c45_z"] = to_template(beta[0], local["c45"]), to_template(z[0], local["c45"])
    return out


def combined_session(job):
    """Combined Runs of a day (Methods, Increasing the number of runs), and the same day's Reliability Run alone.

    Runs are denoised singly, motion-corrected together, and registered from the mean of all. One GLM per run; the
    maps are averaged over runs before the (shared, linear) interpolation to the template. `physio_ok` of a run's
    peripheral record is False when it has no physiology file of its own; the run is then fitted without the 32 PNM
    regressors.
    """
    rows, physio = job
    p = preprocess([r["bold"] for r in rows], radius=11, dtype="f4")
    out = dict(sub=rows[0]["sub"], ses=rows[0]["ses"], runs=[r["acq"] for r in rows], volumes=p["lengths"],
               motion=(float(np.abs(p["dx"]).max()), float(np.abs(p["dy"]).max())))
    out["heartbeat"] = [heartbeat_fit(raw, p["cylinder"], ph["Rpeak"], sd.read_json(r["sidecar"])["SliceTiming"], (0, 100))
                        if len(ph.get("Rpeak", [])) > 10 else [np.nan, np.nan] for raw, r, ph in zip(p["raw"], rows, physio)]
    out["combined"] = main_maps(p["moved"], rows, physio, p, p["dx"], p["dy"], p["whole"])
    i = [r["reliability"] for r in rows].index(True)
    dx, dy, moved = correct_motion([p["clean"][i]], p["cylinder"])
    out["single"] = main_maps(moved, [rows[i]], [physio[i]], p, dx, dy, [p["whole"][i]])
    return out


def run_sessions(function, jobs, workers=4):
    """`function` over the jobs in parallel processes, in order. Shared templates are loaded once, before the fork."""
    masks(), template_outline(), template_discs(), _network_zip(), voxels(), t2s_reference()
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:
        return list(pool.map(function, jobs))
