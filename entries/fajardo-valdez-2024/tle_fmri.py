"""Loading and preprocessing of OPENNEURO:ds004469 (snapshot 1.2.0) for Fajardo-Valdez et al. (2024).

Everything is read into memory from the URLs that OpenNeuro pins to the snapshot; nothing is written
except the small transform files that ANTs keeps in a temporary directory.

Where each choice comes from ("criterion" is the claims file, which cites the paper):

- slice timing, motion correction, alignment to T1, warp to MNI152 at 2 mm, 6 mm smoothing, 12 motion
  terms, mean WM and CSF, 6 aCompCor components, linear and quadratic trends, FD > 0.25 spikes, 0.01 to
  0.08 Hz: criterion, "shared RS method" (Methods, Resting-state fMRI preprocessing).
- right-TLE images flipped on x, 4 mm spheres at the Table 1 coordinates: criterion, same place.
- three stage regressors with FSL's gamma response, high-pass, 6 motion terms, top 10 aCompCor:
  criterion, "shared task method" (Methods, General linear model of fMRI during Sternberg's task).
- ASSUMPTIONS, for software that cannot be pip-installed (C-PAC, fMRIPrep, FSL): rigid motion correction
  is a Gauss-Newton least-squares fit written here; registration is ANTs (rigid EPI to T1, SyN T1 to
  MNI152NLin6Asym), with a second pass for EPI to T1 written here (`refine_epi`); the tissue masks are Harvard-Oxford white matter and lateral ventricles cut by the
  subject's T1 intensity; the first-level noise model is AR(1), not FILM's.
- standard choices that the paper leaves open: linear interpolation, mask erosion, points used for
  motion estimation.
"""
import gzip
import io
import json
import os
import tempfile

# one thread for each of the four processes; import this module before numpy, or its library keeps four
for _v in ("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
# One set of OpenBLAS kernels on every machine. Left to itself the library picks them by processor; they round differently, and
# the search in `refine_epi` then stops at slightly different places (about 0.1 mm), which moves the connectivity values.
# The L2 size avoids a crash of OpenBLAS on AMD Zen 4 and 5 (OpenMathLib/OpenBLAS#6021).
os.environ["OPENBLAS_CORETYPE"] = os.environ.get("TLE_CORETYPE", "Haswell")  # TLE_CORETYPE: for the check in the first notebook
os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")
os.environ.setdefault("ANTS_RANDOM_SEED", "1")  # fixes the points ANTs samples, so registration repeats exactly
import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import ndimage, special, stats

DATASET, TAG = "ds004469", "1.2.0"  # openneuro:ds004469/1.2.0
TEMPLATEFLOW = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
TEMPLATE_FILES = {  # S3 object versions, so the files cannot change under the entry
    "t1": "T1w.nii.gz?versionId=wP4Tq34fGSO9geHNnPvjHqyakULe6puk", "mask": "desc-brain_mask.nii.gz?versionId=EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL",
    "cort": "atlas-HOCPAL_desc-th25_dseg.nii.gz?versionId=F.6GFmOLEJsjamAyP66u1TTEADbETE5n", "sub": "atlas-HOSPA_desc-th50_dseg.nii.gz?versionId=xws3sAzLJjLYj4wqt.NKOu7uRRhaUN0T"}
REPO = ("https://raw.githubusercontent.com/alffajardo/TLE2023_fMRI/"
        "d853302c3b186bf72331034d0c998080f443840f/zstat_maps/")
TR = 2.0

# Table 1 of the paper, in its order: the first 8 are DMN, the other 13 TPN.
ROIS = {"C.HIPP": (26, -16, -16), "I.HIPP": (-24, -18, -16), "C.MTG": (62, -4, -16), "I.MTG": (-62, -8, -14),
        "C.PPL": (52, -60, 32), "I.PPL": (-50, -66, 34), "PCC": (-8, -56, 26), "VmPFC": (0, 54, -6),
        "I.MTG-TO": (-56, -62, 0), "C.MTG-TO": (60, -54, -4), "I.PrG": (-28, -6, 52), "I.POS": (-18, -70, 50),
        "C.POS": (18, -70, 54), "PCG": (4, 12, 52), "I.INS": (-32, 16, 8), "C.INS": (34, 18, 6),
        "I.FP": (-38, 42, 34), "C.FP": (38, 46, 30), "C.PrC": (14, -34, 44), "I.SMG": (-62, -36, 38),
        "C.SMG": (62, -32, 42)}
NODES = list(ROIS)
SEEDS = ["I.INS", "C.INS", "I.SMG", "I.FP", "C.HIPP", "I.HIPP"]
SCORES = ["AMI", "DMI", "IMI", "PR", "PS", "VCI", "VMI", "VWMI", "WMI"]


# ---------------------------------------------------------------- reading
def get(url, tries=5):
    import time
    for k in range(tries):
        try:
            r = requests.get(url, timeout=300)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def list_files(tag=TAG):
    q = ('query{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
         % (DATASET, tag))
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def participants(files):
    d = pd.read_csv(io.BytesIO(get(files["participants.tsv"]["urls"][0])), sep="\t")
    d["sub"] = d.participant_id.str[4:]
    return d.set_index("sub")


def nifti(content):
    return nib.Nifti1Image.from_bytes(gzip.decompress(content))


def template():
    """MNI152 (NLin6Asym, the FSL template) at 2 mm, its brain mask and the Harvard-Oxford labels, with x
    ascending (index 0 is x = -90), and the affine of that grid."""
    out = {}
    for k, f in TEMPLATE_FILES.items():
        im = nib.as_closest_canonical(nifti(get(TEMPLATEFLOW + f)))
        out[k] = np.asarray(im.dataobj).astype(np.float32 if k == "t1" else np.int16)
        out["affine"] = im.affine
    out["mask"] = out["mask"] > 0
    return out


def repo_map(path):
    return nib.as_closest_canonical(nifti(get(REPO + path))).get_fdata(dtype=np.float32)


def sphere(xyz, affine, shape, radius=4.0):
    """Voxels whose centre is within `radius` mm of xyz, as a boolean volume."""
    g = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij"), -1)
    return ((nib.affines.apply_affine(affine, g) - np.asarray(xyz)) ** 2).sum(-1) <= radius ** 2 + 1e-6


# ---------------------------------------------------------------- motion correction
def _rigid(p):
    """4 x 4 rigid transform in mm: translations p[:3], rotations p[3:] (rad)."""
    a, b, c = p[3:]
    rx = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
    ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
    rz = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
    m = np.eye(4)
    m[:3, :3] = rz @ ry @ rx
    m[:3, 3] = p[:3]
    return m


def _params(m):
    r = m[:3, :3]
    return np.array([*m[:3, 3], np.arctan2(r[2, 1], r[2, 2]), -np.arcsin(np.clip(r[2, 0], -1, 1)),
                     np.arctan2(r[1, 0], r[0, 0])])


def realign(data, zooms, passes=2, iters=12):
    """Rigid motion of every volume against the mean image. Inverse-compositional Gauss-Newton on images
    smoothed by 5 mm, at points 4 mm apart inside the head, with an intensity scale. Returns T rigid
    matrices that take a point (mm, from the volume's centre) of the reference to the volume."""
    shape, nt = data.shape[:3], data.shape[3]
    zooms = np.asarray(zooms, float)
    sig = 5 / 2.3548 / zooms
    sm = np.empty(data.shape, np.float32)
    for t in range(nt):
        sm[..., t] = ndimage.gaussian_filter(data[..., t], sig, mode="nearest")
    cen = (np.array(shape) - 1) / 2
    step = np.maximum(1, np.round(4 / zooms).astype(int))
    grid = np.stack(np.meshgrid(*[np.arange(1, n - 1, s) for n, s in zip(shape, step)], indexing="ij"), -1).reshape(-1, 3)
    mats = np.repeat(np.eye(4)[None], nt, 0)
    ref = sm[..., nt // 2]
    for _ in range(passes):
        keep = ref[tuple(grid.T)] > 0.3 * np.percentile(ref, 98)
        g = grid[keep]
        mm = (g - cen) * zooms
        grad = np.stack([np.gradient(ref, axis=k)[tuple(g.T)] / zooms[k] for k in range(3)], -1)
        r0 = ref[tuple(g.T)]
        # columns: d ref / d (tx, ty, tz, rx, ry, rz), and the reference itself for the scale
        jac = np.column_stack([grad, np.cross(mm, grad), r0])
        pinv = np.linalg.pinv(jac)
        for t in range(nt):
            vol, m = sm[..., t], mats[t]
            for _i in range(iters):
                pts = (mm @ m[:3, :3].T + m[:3, 3]) / zooms + cen
                v = ndimage.map_coordinates(vol, pts.T, order=1, mode="nearest")
                d = pinv @ (v * (r0 @ v) / (v @ v) - r0)
                m = m @ np.linalg.inv(_rigid(d[:6]))
                if np.abs(d[:3]).max() < 2e-3 and np.abs(d[3:6]).max() < 4e-5:
                    break
            mats[t] = m
        acc = np.zeros(shape, np.float32)
        full = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij"), -1).reshape(-1, 3)
        fmm = (full - cen) * zooms
        for t in range(0, nt, 4):  # every fourth volume is enough for the mean reference
            pts = (fmm @ mats[t][:3, :3].T + mats[t][:3, 3]) / zooms + cen
            acc += ndimage.map_coordinates(sm[..., t], pts.T, order=1, mode="nearest").reshape(shape)
        ref = acc / len(range(0, nt, 4))
    return mats


def framewise(mats):
    """FD of Power et al. (2012; 50 mm sphere) and of Jenkinson et al. (2002; 80 mm sphere), in mm."""
    p = np.array([_params(m) for m in mats])
    dp = np.abs(np.diff(p, axis=0, prepend=p[:1]))
    power = dp[:, :3].sum(1) + 50 * dp[:, 3:].sum(1)
    jen = np.zeros(len(mats))
    for t in range(1, len(mats)):
        a = mats[t] @ np.linalg.inv(mats[t - 1]) - np.eye(4)
        jen[t] = np.sqrt(80 ** 2 / 5 * np.trace(a[:3, :3].T @ a[:3, :3]) + a[:3, 3] @ a[:3, 3])
    return power, jen, p


def slice_time(data, times):
    """Shift each slice to the middle of the TR by linear interpolation in time."""
    nt = data.shape[3]
    for z, s in enumerate(times):
        x = np.arange(nt) + (TR / 2 - s) / TR
        i = np.clip(np.floor(x).astype(int), 0, nt - 2)
        w = np.clip(x - i, 0, 1).astype(np.float32)
        d = data[:, :, z]
        data[:, :, z] = d[..., i] * (1 - w) + d[..., i + 1] * w
    return data


# ---------------------------------------------------------------- registration (ANTs)
LPS = np.diag([-1.0, -1.0, 1.0, 1.0])


def to_ants(vol, affine):
    import ants
    a = LPS @ affine
    sp = np.sqrt((a[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(vol, np.float32), origin=a[:3, 3].tolist(), spacing=sp.tolist(),
                           direction=a[:3, :3] / sp)


def register_t1(content, tpl):
    """T1 to MNI152. Returns the T1 (N4 corrected, resampled to 2 mm), its brain mask, the T1-space point
    (RAS mm) of every voxel of the MNI grid, and the T1 warped to MNI."""
    import ants
    im = nib.as_closest_canonical(nifti(content))
    vol = np.nan_to_num(np.asarray(im.dataobj, np.float32))
    vol = np.clip(vol - np.percentile(vol, 1), 0, np.percentile(vol, 99.9) - np.percentile(vol, 1))
    t1 = ants.resample_image(to_ants(vol, im.affine), (2, 2, 2), False, 0)
    t1 = ants.n4_bias_field_correction(t1, shrink_factor=3, convergence={"iters": [30, 20, 10], "tol": 1e-6})
    fixed = to_ants(tpl["t1"], tpl["affine"])
    fmask = to_ants(ndimage.binary_dilation(tpl["mask"], iterations=3), tpl["affine"])
    with tempfile.TemporaryDirectory() as tmp:
        aff = ants.registration(fixed, t1, "Affine", outprefix=f"{tmp}/a", random_seed=1)
        reg = ants.registration(fixed, t1, "SyNOnly", initial_transform=aff["fwdtransforms"][0], mask=fmask,
                                outprefix=f"{tmp}/s", reg_iterations=(60, 40, 12), random_seed=1)
        shape = tpl["mask"].shape
        g = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij"), -1).reshape(-1, 3)
        # the coordinate of every MNI voxel, carried into T1 space by warping three coordinate images
        t1a = np.eye(4)
        t1a[:3, :3] = np.array(t1.direction) * np.array(t1.spacing)
        t1a[:3, 3] = t1.origin
        h = np.stack(np.meshgrid(*[np.arange(-40, n + 40) for n in t1.shape], indexing="ij"), -1)
        hh = nib.affines.apply_affine(t1a, h)
        org = nib.affines.apply_affine(t1a, [-40, -40, -40])
        pts = np.stack([ants.apply_transforms(
            fixed, ants.from_numpy(hh[..., k].astype(np.float32), origin=org.tolist(), spacing=t1.spacing,
                                   direction=t1.direction), reg["fwdtransforms"]).numpy() for k in range(3)], -1)
        brain = ants.apply_transforms(t1, to_ants(tpl["mask"], tpl["affine"]), reg["invtransforms"],
                                      interpolator="nearestNeighbor", whichtoinvert=[True, False])
        warped = reg["warpedmovout"].numpy()
    return t1, brain, pts * np.array([-1, -1, 1]), warped


def register_epi(ref, affine, t1, brain):
    """Rigid transform that takes a T1-space point (RAS mm) to the EPI reference's space."""
    import ants
    epi = to_ants(ref, affine)
    with tempfile.TemporaryDirectory() as tmp:
        m = ants.iMath(brain, "MD", 2)
        r = ants.registration(t1 * brain, epi, "Rigid", outprefix=f"{tmp}/e", mask=m, initial_transform="Identity",
                              aff_metric="mattes", random_seed=1)
        tx = ants.read_transform(r["fwdtransforms"][0])
        o = np.array(tx.apply_to_point((0.0, 0.0, 0.0)))
        m = np.eye(4)
        m[:3, :3] = np.stack([np.array(tx.apply_to_point(tuple(e))) - o for e in np.eye(3)], 1)
        m[:3, 3] = o
    return LPS @ m @ LPS


def refine_epi(ref, affine, e, anat, tpl):
    """Second pass of the alignment to T1: moves the rigid transform `e` so as to maximise the share of the EPI's
    variance explained by 30 levels of T1 intensity (the measure of `epi_check`), over the brain's voxels inside
    the slices, first on images smoothed by 6 mm and then as they are. The first pass alone, mutual information
    with a T1 cut to the brain, left the EPI too low in most runs; `registration_report` prints by how much."""
    from scipy import optimize
    m = ndimage.binary_erosion(tpl["mask"], iterations=2)
    w = anat["warped"]
    low = lambda y, k, s: ndimage.gaussian_filter(y * k, s) / np.maximum(ndimage.gaussian_filter(k.astype(np.float32), s), 1e-3)
    zooms = np.sqrt((affine[:3, :3] ** 2).sum(0))
    head = ref > 0.3 * np.percentile(ref, 90)
    flat = np.where(head, ref / np.maximum(low(ref, head, 8 / zooms), 1e-3), 1).astype(np.float32)
    t = w / np.maximum(low(w, tpl["mask"], 4), 1e-3)
    pts = anat["pts"][m][::3]
    c = pts.mean(0)
    inv = np.linalg.inv(affine)

    def move(q):
        d = _rigid(np.r_[q[:3], np.asarray(q[3:]) / 50])  # rotations in mm at 50 mm from the centre
        a = np.eye(4)
        a[:3, 3] = c
        b = np.eye(4)
        b[:3, 3] = -c
        return e @ a @ d @ b
    q = np.zeros(6)
    for s in (6 / 2.3548, 0):
        ts = ndimage.gaussian_filter(t, s / 2)[m][::3] if s else t[m][::3]
        f = ndimage.gaussian_filter(flat, s / zooms) if s else flat
        b = np.digitize(ts, np.percentile(ts, np.linspace(0, 100, 31)[1:-1]))

        def cost(q):
            p = nib.affines.apply_affine(inv @ move(q), pts)
            k = ((p >= 0) & (p <= np.array(ref.shape) - 1)).all(1)
            y = ndimage.map_coordinates(f, p[k].T, order=1)
            y = np.clip(y, *np.percentile(y, [1, 99])).astype(float)
            n = np.bincount(b[k], minlength=30)
            mu = np.bincount(b[k], y, minlength=30) / np.maximum(n, 1)
            return -float((n * (mu - y.mean()) ** 2).sum() / ((y - y.mean()) ** 2).sum())
        start = np.vstack([np.zeros(6), np.eye(6) * 3]) + q
        q = optimize.minimize(cost, q, method="Nelder-Mead", options=dict(initial_simplex=start, xatol=.05, fatol=1e-5, maxiter=600)).x
    return move(q), q


# ---------------------------------------------------------------- one subject
_TPL = {}


def _tpl():
    if not _TPL:
        _TPL.update(template())
    return _TPL


def anatomy(url, tpl, keep):
    """Registration of one T1. It takes two thirds of a subject's time and both notebooks need it, so the first leaves the
    result in the temporary directory (`keep`) and the second takes it from there and deletes it. The file's name holds
    a digest of this module, the image's address and the versions of the libraries, so no older result can be read.
    Without the file the registration is computed, with the same result."""
    import ants
    import hashlib
    from importlib.metadata import version
    with open(__file__, "rb") as f:
        key = hashlib.sha256(f.read() + f"{url} {version('antspyx')} {np.__version__}".encode()).hexdigest()[:24]
    path = os.path.join(tempfile.gettempdir(), f"tle-anatomy-{key}.npz")
    if os.path.exists(path):
        with np.load(path, allow_pickle=False) as z:
            a = {k: z[k] for k in z.files}
        if not keep:
            os.remove(path)
        t1, brain = [ants.from_numpy(a[k], origin=a["origin"].tolist(), spacing=a["spacing"].tolist(), direction=a["direction"])
                     for k in ("t1", "brain")]
        pts, warped = a["pts"], a["warped"]
    else:
        t1, brain, pts, warped = register_t1(get(url), tpl)
        if keep:
            part = f"{path[:-4]}-{os.getpid()}.part.npz"
            np.savez(part, t1=t1.numpy(), brain=brain.numpy(), pts=pts, warped=warped, origin=np.array(t1.origin),
                     spacing=np.array(t1.spacing), direction=np.array(t1.direction))
            os.replace(part, path)
    m = tpl["mask"]
    x = (warped - warped[m].mean()) / warped[m].std()
    y = (tpl["t1"] - tpl["t1"][m].mean()) / tpl["t1"][m].std()
    return dict(t1=t1, brain=brain, pts=pts, warped=warped, r_t1=float((x[m] * y[m]).mean()), hipp=native_hippocampi(pts, tpl))


def bold_to_mni(url, times, anat, tpl, flip):
    """Slice timing, realignment and one resampling to the MNI grid. Returns volumes (V voxels of the grid
    that matter x T), the index of those voxels, and the motion measures."""
    im = nifti(get(url))
    data = np.asarray(im.dataobj, np.float32)
    affine, zooms = im.affine, im.header.get_zooms()[:3]
    data = slice_time(data, times)
    mats = realign(data, zooms)
    power, jen, par = framewise(mats)
    shape = data.shape[:3]
    cen = (np.array(shape) - 1) / 2
    ref = np.zeros(shape, np.float32)
    full = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij"), -1).reshape(-1, 3)
    fmm = (full - cen) * np.asarray(zooms, float)
    sel = range(0, data.shape[3], 5)
    for t in sel:
        pts = (fmm @ mats[t][:3, :3].T + mats[t][:3, 3]) / np.asarray(zooms, float) + cen
        ref += ndimage.map_coordinates(data[..., t], pts.T, order=1, mode="nearest").reshape(shape)
    ref /= len(sel)
    e = register_epi(ref, affine, anat["t1"], anat["brain"])
    grid = ndimage.binary_dilation(tpl["mask"], iterations=3)
    at = lambda e: ndimage.map_coordinates(ref, nib.affines.apply_affine(np.linalg.inv(affine) @ e, anat["pts"][grid]).T, order=1)
    first = epi_check(at(e)[:, None], grid, anat, tpl, False)["here"]
    e, moved = refine_epi(ref, affine, e, anat, tpl)
    pts = anat["pts"][::-1] if flip else anat["pts"]  # the grid is symmetric in x, so this flips the image
    p = nib.affines.apply_affine(np.linalg.inv(affine) @ e, pts[grid])
    mm = (p - cen) * np.asarray(zooms, float)
    out = np.empty((grid.sum(), data.shape[3]), np.float32)
    for t in range(data.shape[3]):
        q = (mm @ mats[t][:3, :3].T + mats[t][:3, 3]) / np.asarray(zooms, float) + cen
        out[:, t] = ndimage.map_coordinates(data[..., t], q.T, order=1, mode="constant", cval=0)
    return out, grid, dict(power=power, jen=jen, par=par, n_vol=data.shape[3], zooms=zooms,
                           max_t=float(np.abs(par[:, :3]).max()), fit1=first, moved=moved)


def native_hippocampi(pts, tpl):
    """Volume (mm^3) in the subject's own T1 of the template's left and right hippocampus (Harvard-Oxford 9 and
    19), from the Jacobian of the MNI to T1 coordinates. Left and right are those of the image before any flip."""
    j = np.stack(np.gradient(pts, 2.0, axis=(0, 1, 2)), -1)
    d = np.abs(np.linalg.det(j)) * 8
    return float(d[tpl["sub"] == 9].sum()), float(d[tpl["sub"] == 19].sum())


def epi_check(vox, grid, anat, tpl, flip):
    """How well the mean EPI sits on the subject's T1, both on the MNI grid: the share of the EPI's variance that
    30 levels of T1 intensity explain (the correlation ratio), with the EPI in place and moved by 1 to 3 voxels
    along each axis, and one axial and one sagittal slice of both images to look at. Both images are divided by
    their own average over about 20 mm first, since the EPI's shading is stronger than its tissue contrast."""
    w = anat["warped"][::-1] if flip else anat["warped"]
    v = np.zeros(grid.shape, np.float32)
    v[grid] = vox.mean(1)
    m = ndimage.binary_erosion(tpl["mask"] & (v > 0.3 * np.median(v[tpl["mask"]])), iterations=3)
    level = lambda y: y / np.maximum(ndimage.gaussian_filter(y * tpl["mask"], 4) / np.maximum(ndimage.gaussian_filter(
        tpl["mask"].astype(np.float32), 4), 1e-3), 1e-3)
    raw = w, v
    w, v = level(w), level(v)
    b = np.digitize(w[m], np.percentile(w[m], np.linspace(0, 100, 31)[1:-1]))
    n = np.bincount(b, minlength=30)

    def ratio(y):
        y = np.clip(y, *np.percentile(y, [1, 99])).astype(float)
        mu = np.bincount(b, y, minlength=30) / n
        return float((n * (mu - y.mean()) ** 2).sum() / ((y - y.mean()) ** 2).sum())
    ratio_here = ratio(v[m])
    out = {(a, s): ratio(np.roll(v, s, a)[m]) for a in range(3) for s in (-3, -2, -1, 1, 2, 3)}
    w, v = raw
    return dict(here=ratio_here, moved=out, epi=(v[:, :, 40].copy(), v[40].copy()), t1=(w[:, :, 40].copy(), w[40].copy()))


def smooth(vox, grid, fwhm):
    """Gaussian smoothing on the 2 mm grid, normalised at the edge of the sampled voxels."""
    s = fwhm / 2.3548 / 2
    w = ndimage.gaussian_filter(grid.astype(np.float32), s)[grid]
    out = np.empty_like(vox)
    v = np.zeros(grid.shape, np.float32)
    for t in range(vox.shape[1]):
        v[grid] = vox[:, t]
        out[:, t] = ndimage.gaussian_filter(v, s)[grid] / w
    return out


def tissue(anat, tpl, flip):
    """White matter and ventricle masks on the MNI grid: Harvard-Oxford labels (1 and 12, cerebral white
    matter; 3 and 14, lateral ventricle), eroded, cut by the subject's T1 intensity."""
    w = anat["warped"][::-1] if flip else anat["warped"]
    wm = np.isin(tpl["sub"], [1, 12])
    gm = np.isin(tpl["sub"], [2, 13])
    hi, lo = np.median(w[ndimage.binary_erosion(wm, iterations=2)]), np.median(w[gm])
    wm = ndimage.binary_erosion(wm & (w > (hi + lo) / 2), iterations=2)
    csf = np.isin(tpl["sub"], [3, 14]) & (w < lo)
    c2 = ndimage.binary_erosion(csf)
    return wm, (c2 if c2.sum() >= 30 else csf)


def compcor(y, n):
    """First n principal components over time of the voxels (rows), each scaled to unit variance."""
    y = y - y.mean(1, keepdims=True)
    sd = y.std(1, keepdims=True)
    y = (y / np.where(sd > 0, sd, 1))[sd[:, 0] > 0]
    w, v = np.linalg.eigh(y.T @ y)
    return v[:, ::-1][:, :n]


# ---------------------------------------------------------------- resting state
def brick(nt, lo=0.01, hi=0.08):
    """Orthonormal Fourier basis of the frequencies inside [lo, hi] Hz for nt volumes."""
    f = np.arange(1, nt // 2 + 1) / (nt * TR)
    k = np.flatnonzero((f >= lo) & (f <= hi)) + 1
    t = np.arange(nt)
    b = np.column_stack([fn(2 * np.pi * t * i / nt) for i in k for fn in (np.cos, np.sin)])
    return b / np.sqrt((b ** 2).sum(0))


def rest_confounds(vox, grid, wm, csf, motion, fd="power"):
    """Nuisance matrix of the criterion's shared RS method, from the unsmoothed data."""
    nt = vox.shape[1]
    w, c = vox[wm[grid]], vox[csf[grid]]
    t = np.linspace(-1, 1, nt)
    par = motion["par"]
    spikes = np.eye(nt)[:, np.flatnonzero(motion[fd] > 0.25)]
    x = np.column_stack([np.ones(nt), t, t ** 2, w.mean(0), c.mean(0), compcor(np.vstack([w, c]), 6), par,
                         np.diff(par, axis=0, prepend=par[:1]), spikes])
    return (x - np.r_[0, x[:, 1:].mean(0)]) / np.r_[1, np.maximum(x[:, 1:].std(0), 1e-12)]


def clean(y, x, order="regress-filter"):
    """Residuals of y (V x T). `regress-filter`: nuisance regression, then the band-pass (the order of the
    Methods' list read as steps). `joint`: both filtered first, so that the band-pass is part of the model."""
    b = brick(y.shape[1])
    if order == "joint":
        y, x = (y @ b) @ b.T, b @ (b.T @ x)
        return y - (y @ np.linalg.pinv(x, rcond=1e-8).T) @ x.T
    y = y - (y @ np.linalg.pinv(x).T) @ x.T
    return y if order == "none" else (y @ b) @ b.T


def band_left(x):
    """Dimensions of the pass band that the filtered regressors x do not span: what the `joint` model leaves of a run.
    At 0 its residuals are rounding error and their correlations mean nothing."""
    b = brick(len(x))
    s = np.linalg.svd(b.T @ x, compute_uv=False)
    return int(b.shape[1] - (s > 1e-8 * s[0]).sum())


def corr_rows(a, b):
    a = a - a.mean(1, keepdims=True)
    b = b - b.mean(1, keepdims=True)
    a /= np.sqrt((a ** 2).sum(1, keepdims=True)) + 1e-12
    b /= np.sqrt((b ** 2).sum(1, keepdims=True)) + 1e-12
    return a @ b.T


# The Methods do not say which FD definition flags a volume, nor whether the band-pass is a step after the
# regression or part of it (they list it in the nuisance matrix). All four combinations are run, and every claim
# is shown under each. ASSUMPTION: "jenkinson" (Jenkinson's FD; regression, then filter) is the main one, because
# the Methods say C-PAC was "set with the default parameters with minimal adjustments", and these are C-PAC's
# defaults: `fdCalc : ['Jenkinson']` in CPAC/resources/configs/pipeline_config_template.yml of v1.1.0 and v1.2.0,
# and the band-pass node that takes the residuals of the regression in CPAC/pipeline/cpac_pipeline.py of v1.1.0
# (`frequency_filter`; `bandpass_filtering_order: 'After'` in v1.8.1). The paper names version 1.1.8, which is not
# among the tags of github.com/FCP-INDI/C-PAC. The authors' matrices do not decide between the two FD definitions.
PIPES = {"power": ("regress-filter", "power"), "jenkinson": ("regress-filter", "jen"),
         "joint": ("joint", "power"), "joint-jenkinson": ("joint", "jen")}

MAIN = "jenkinson"


def rest_measures(vox, grid, wm, csf, motion, tpl, maps=True):
    """ROI correlation matrices and, with `maps`, seed maps (seeds x brain voxels) under each pipeline reading."""
    sm = smooth(vox, grid, 6)
    inb = tpl["mask"][grid]
    roi = [sphere(ROIS[n], tpl["affine"], grid.shape)[grid] & inb for n in NODES]
    rt = np.stack([sm[r].mean(0) for r in roi])
    fc = {k: np.corrcoef(clean(rt, rest_confounds(vox, grid, wm, csf, motion, fd), o)) for k, (o, fd) in PIPES.items()}
    seeds = {}
    for k, (o, fd) in PIPES.items() if maps else ():
        x = rest_confounds(vox, grid, wm, csf, motion, fd)
        res = clean(sm[inb], x.astype(np.float32), o)
        seeds[k] = corr_rows(clean(rt, x, o)[[NODES.index(s) for s in SEEDS]].astype(np.float32), res).astype(np.float32)
    left = {k: band_left(rest_confounds(vox, grid, wm, csf, motion, fd)) for k, (o, fd) in PIPES.items() if o == "joint"}
    return dict(fc=fc, seeds=seeds, left=left)


def sidecar_times(files, sub, task):
    """Slice times of a run from its JSON sidecar."""
    return json.loads(get(files[f"sub-{sub}/func/sub-{sub}_task-{task}_bold.json"]["urls"][0]))["SliceTiming"]


def rest_subject(job):
    """Everything the analyses need from one resting run: (subject, files, flip on x)."""
    sub, files, flip = job
    tpl = _tpl()
    anat = anatomy(files[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["urls"][0], tpl, keep=True)
    wm, csf = tissue(anat, tpl, flip)
    vox, grid, motion = bold_to_mni(files[f"sub-{sub}/func/sub-{sub}_task-resting_bold.nii.gz"]["urls"][0],
                                    sidecar_times(files, sub, "resting"), anat, tpl, flip)
    return sub, dict(rest_measures(vox, grid, wm, csf, motion, tpl), m=motion, r=anat["r_t1"], hipp=anat["hipp"],
                     fit=epi_check(vox, grid, anat, tpl, flip))


def rest_again(job):
    """The connectivity matrices of one resting run, computed a second time from the kept registration of its T1, and where the
    alignment of EPI to T1 stopped. Run with other OpenBLAS kernels (`run_all(..., coretype=)`) it shows what rounding changes."""
    sub, files, flip = job
    tpl = _tpl()
    anat = anatomy(files[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["urls"][0], tpl, keep=True)
    wm, csf = tissue(anat, tpl, flip)
    vox, grid, motion = bold_to_mni(files[f"sub-{sub}/func/sub-{sub}_task-resting_bold.nii.gz"]["urls"][0],
                                    sidecar_times(files, sub, "resting"), anat, tpl, flip)
    return sub, dict(rest_measures(vox, grid, wm, csf, motion, tpl, maps=False), moved=motion["moved"])


def run_all(func, jobs, procs=4, coretype="Haswell"):
    """func over jobs in `procs` processes of one thread each; {subject: result} in the order of jobs. `coretype` is the
    set of OpenBLAS kernels that the processes load."""
    import multiprocessing as mp
    os.environ["TLE_CORETYPE"] = coretype  # read by this module when a new process imports it
    with mp.get_context("spawn").Pool(procs, maxtasksperchild=4) as pool:
        out = dict(pool.imap_unordered(func, jobs))
    return {j[0]: out[j[0]] for j in jobs}


def registration_report(R, P, ctl="#257de0", tle="#f47230"):
    """Printed and drawn checks, subject by subject, of left and right, of the flip and of the fit of EPI to T1."""
    import matplotlib.pyplot as plt
    subs = list(R)
    here = np.array([R[s]["hipp"] for s in subs])
    table = P.loc[subs, ["L.hipp Volume", "R.hipp Volume"]].astype(float).values
    a, b = [200 * (v[:, 1] - v[:, 0]) / v.sum(1) for v in (here, table)]
    k = np.isfinite(b)
    side = P.TLEside[subs].values
    print(f"hippocampal asymmetry 200 (R - L) / (R + L), from the T1 warp here against participants.tsv: r = "
          f"{np.corrcoef(a[k], b[k])[0, 1]:.2f} over {k.sum()} subjects (a left-right exchange would change its sign)")
    for n in ("Healthy", "Left-TLE", "Right-TLE"):
        print(f"  {n}: {(side == n).sum()} subjects, median asymmetry here {np.median(a[side == n]):.1f}%; right side smaller in {(a[side == n] < 0).sum()}")
    steps = (-3, -2, -1, 1, 2, 3)
    f0 = np.array([R[s]["fit"]["here"] for s in subs])
    mv = np.array([[[R[s]["fit"]["moved"][ax, q] for q in steps] for ax in range(3)] for s in subs])
    best = mv.reshape(len(subs), -1)
    far = np.abs(np.tile(steps, 3))
    at = np.where(f0 >= best.max(1), 0, far[best.argmax(1)])
    print(f"EPI on T1, correlation ratio: in place min {f0.min():.3f}, median {np.median(f0):.3f}; moved by 6 mm median {np.median(best[:, far == 3]):.3f}. "
          f"Best of all positions: in place in {(at == 0).sum()}, one voxel (2 mm) away in {(at == 1).sum()}, further in {(at > 1).sum()} {[s for s, q in zip(subs, at) if q > 1]}")
    f1 = np.array([R[s]["m"]["fit1"] for s in subs])
    q = np.array([R[s]["m"]["moved"] for s in subs])
    print(f"the second pass of the alignment raised the ratio in {(f0 > f1).sum()} of {len(subs)} runs (median {np.median(f1):.3f} before, {np.median(f0):.3f} after); it moved the sampling point by "
          f"median {np.round(np.median(q[:, :3], 0), 1)} mm (left-right, front-back, up-down), at most {np.abs(q[:, :3]).max():.1f} mm, and turned it by at most {np.degrees(np.abs(q[:, 3:]).max() / 50):.1f} degrees")
    z = q[:, 2]
    print(f"up-down shift of the sampling point by run: negative (the image was too low) in {(z < 0).sum()} of {len(z)}, between -1 and -3 mm in {((z <= -1) & (z >= -3)).sum()}, "
          f"quartiles {np.round(np.percentile(z, [25, 50, 75]), 1)} mm, range {z.min():.1f} to {z.max():.1f} mm")
    low = np.argsort(f0)[:4]
    print("lowest four:", {subs[i]: round(float(f0[i]), 3) for i in low})
    fig = plt.figure(figsize=(11, 6))
    ax = fig.add_subplot(2, 2, 1)
    for n, c in (("Healthy", ctl), ("Left-TLE", tle), ("Right-TLE", "#00b894")):
        ax.scatter(b[k & (side == n)], a[k & (side == n)], color=c, s=16, label=n)
    ax.axhline(0, color="#333333", lw=.8)
    ax.axvline(0, color="#333333", lw=.8)
    ax.set(xlabel="asymmetry in participants.tsv (%)", ylabel="asymmetry from the images (%)", title="Left and right agree with the table")
    ax.legend(fontsize=7)
    ax = fig.add_subplot(2, 2, 2)
    y = np.insert(mv, 3, f0[:, None], axis=2)
    for i, n in enumerate(("left-right", "front-back", "up-down")):
        ax.plot(np.arange(-3, 4) * 2, np.median(y[:, i], 0), marker="o", ms=4, label=n, color=[ctl, tle, "#00b894"][i])
    ax.axvline(0, color="#333333", lw=.8)
    ax.set(xlabel="EPI moved by (mm)", ylabel="correlation ratio with T1, median", ylim=(0, None), title="Fit of EPI to T1 against displacement")
    ax.legend(fontsize=7)
    for j, i in enumerate(low):
        for q, pos in ((0, 9 + 2 * j), (1, 10 + 2 * j)):
            ax = fig.add_subplot(2, 8, pos)
            e, t = R[subs[i]]["fit"]["epi"][q], R[subs[i]]["fit"]["t1"][q]
            ax.imshow(e.T, origin="lower", cmap="gray", vmax=np.percentile(e, 99))
            ax.contour(ndimage.gaussian_filter(t, 1).T, [np.percentile(t[e > 0], 25)], colors="orange", linewidths=.6)
            ax.set_title(f"sub-{subs[i]}" if q == 0 else "", fontsize=8)
            ax.axis("off")
    fig.suptitle("Below: mean EPI of the four lowest fits, with the contour of low T1 intensity (orange)", y=.5, fontsize=9)
    plt.subplots_adjust(hspace=.55, wspace=.25)
    plt.show()
