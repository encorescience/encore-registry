"""Load OPENNEURO:ds001541 (snapshot 1.1.3) and measure the responses of Grandjean et al. (2019).

Where each choice comes from ("M1" to "M8" are the shared methods in the header of
claims/grandjean-2019.yaml, which cite the paper's Methods and supplement):

- Realignment: Methods, Data processing, "temporally realigned (3dVolreg)". AFNI cannot be put in a
  locked Python environment, so `realign` repeats its algorithm: iterated linear least squares on
  the six derivative images of the base volume, weighted by the smoothed base, base = first volume,
  stop below 0.03 voxel and 0.02 degree. Motion sizes for the criterion of fmri-minimal-motion.
- Template and normalisation: Methods, "linearly aligned ..., flipped and merged to generate a
  symmetrical reference template. Linear and non-linear transformations were estimated between the
  anatomical images and the reference template using FLIRT and FNIRT", then applied to the functional
  images. `_fit_linear` (nine parameters, by correlation) and ANTs SyN stand in for FLIRT and FNIRT.
  The optic fibre is not given to the fit as a landmark and serves to check it (`fibre_track`), though its
  dark track is in the images. Neither draws random numbers. The scan the template starts from is arbitrary, a detail the paper does
  not give; the notebook draws it at random and repeats the analysis from four others.
- Regions: M4. No masks are in the dataset, so Allen CCFv3 (2017) structures with the legend's
  names are used, an assumption. `REGIONS` holds the mapping.
- Smoothing: M1, 0.45 mm. Taken as a Gaussian kernel of 0.45 mm FWHM inside the brain, as the text
  prints; 3dBlurToFWHM would add less. Results without smoothing are kept as the other bound.
- First level: M3, from the Methods and the defaults of BROCCOLI at commit 90da158: six block
  regressors, SPM two-gamma response sampled at the TR and normalised to sum 1, one-step-difference
  derivatives, constant to cubic trends, one pass of voxel-wise AR(4) whitening. The COPE is the
  mean of the six block weights in % of the baseline (M2), with the sign inverted for CBV.
- Second level: M5, M6 and BROCCOLI's RandomiseGroupLevel: nuisance covariates are regressed out of
  the data, the design rows are permuted, clusters are formed at t > 2.5 with 26 neighbours, and a
  cluster's p is the share of permutations whose largest cluster is at least as large.
- Where the defaults stand in BROCCOLI (commit 90da158, under code/): threshold 2.5 and 5000 permutations
  in Bash_Wrapper/RandomiseGroupLevel.cpp, lines 96 and 97; one direction per contrast ("Data > threshold")
  in Kernels/kernelClusterize.cpp, line 59; response function in BROCCOLI_LIB/broccoli_lib.cpp, `CreateHRF`,
  line 17803; four detrending regressors in Bash_Wrapper/FirstLevelAnalysis.cpp, line 96.
"""
import concurrent.futures
import gzip
import io
import itertools
import json
import math
import os
import tempfile
import time
import urllib.request

import ants
import nibabel as nib
import numpy as np
import pandas as pd
from scipy import ndimage, sparse, stats
from scipy.special import gammaln

DATASET, TAG = "ds001541", "1.1.3"
DATASET_DOI = "10.18112/openneuro.ds001541.v1.1.3"
CCF = "https://download.alleninstitute.org/informatics-archive/current-release/mouse_ccf"
ALLEN_API = "http://api.brain-map.org"
TR = 2.0
ANAT_SPACING = (0.166667, 0.65, 0.145833)  # mm, from the image headers (x, y = slices, z)
FUNC_SPACING = (0.3125, 0.65, 0.273438)

# --------------------------------------------------------------------------- files


def _get(url, data=None, tries=6):
    headers = {"User-Agent": "python-urllib"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data, headers), timeout=180) as r:
                return r.read()
        except OSError:
            if i == tries - 1:
                raise
            time.sleep(3 * (i + 1))


def list_files(tag=TAG):
    """Files of a snapshot: {path: {size, id, urls}}, each URL pinned to the snapshot."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             "{ filename size directory id urls } } }" % (DATASET, tag))
    r = json.loads(_get("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode()))
    return {f["filename"]: f for f in r["data"]["snapshot"]["files"] if not f["directory"]}


def read_text(files, name):
    return _get(files[name]["urls"][0]).decode()


def read_tsv(files, name, **kw):
    return pd.read_csv(io.StringIO(read_text(files, name)), sep="\t", **kw)


def read_nifti(files, name):
    """One image, streamed into memory. Checks the size the archive states."""
    raw = _get(files[name]["urls"][0])
    if len(raw) != files[name]["size"]:
        raise OSError(f"{name}: {len(raw)} bytes, archive states {files[name]['size']}")
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw))


def scan_table(files):
    """One row per functional scan: file, session, condition code, contrast, onsets."""
    p = read_tsv(files, "participants.tsv", dtype=str, keep_default_na=False)
    names = sorted(f for f in files if f.endswith(("_cbv.nii.gz", "_bold.nii.gz")))
    ev = {n: n.rsplit("_", 1)[0] + "_events.tsv" for n in names}
    ev = {n: e if e in files else e.replace("_run-1", "") for n, e in ev.items()}
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        events = dict(zip(names, pool.map(lambda n: read_tsv(files, ev[n]), names)))
    rows = []
    for n in names:
        sub, ses = n.split("/")[0][4:], n.split("/")[1][4:]
        run = int(n.split("_run-")[1][0])
        q = p[(p.participant_id == sub) & (p.session == ses)]
        if len(q) > 1:  # sub-562 session 2 is listed twice; the caller sees which
            q = q[q.run4 != "n/a"]
        q = q.iloc[0]
        rows.append(dict(file=n, sub=sub, ses=int(ses), session=f"{sub}-{ses}", run=run,
                         code=q[f"run{run}"], runs="/".join(q[["run1", "run2", "run3", "run4"]]),
                         contrast="bold" if "_bold" in n else "cbv", vector=q.viral_vector,
                         gender=q.gender, date=q.MRI_acquisition_date,
                         onsets=events[n].onset.to_numpy(float), durations=events[n].duration.to_numpy(float),
                         events_file=ev[n]))
    return pd.DataFrame(rows), p


# --------------------------------------------------------------------------- anatomy


def _img(a, spacing=ANAT_SPACING):
    return ants.from_numpy(np.ascontiguousarray(a).astype("float32"), spacing=tuple(spacing))


def prepare_anat(a):
    """Bias-corrected anatomical scan, scaled to its 99th percentile."""
    mask = _img(a > 0.12 * np.percentile(a, 99.5))
    b = np.clip(ants.n4_bias_field_correction(_img(a), mask=mask, shrink_factor=4).numpy(), 0, None)
    return b / np.percentile(b, 99)


def _rotation(deg):
    a, b, c = np.deg2rad(deg)
    rx = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    ry = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]])
    rz = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]])
    return rz @ ry @ rx


IMAGE_CENTRE = (np.array([120, 14, 120]) - 1) / 2 * np.array(ANAT_SPACING)


def _linear(p):
    """Template mm to scan mm, about the image centre: 3 shifts (mm), 3 rotations (deg), 3 log scales."""
    m = _rotation(p[3:6]) @ np.diag(np.exp(p[6:9]))
    return m, IMAGE_CENTRE - m @ IMAGE_CENTRE + p[:3]


def _apply_linear(x, p):
    m, t = _linear(p)
    s = np.array(ANAT_SPACING)
    return ndimage.affine_transform(x, m * s / s[:, None], t / s, order=1, mode="constant")


def _fit_linear(job):
    """Nine-parameter fit of a scan to a target by correlation over a box of brain and skull.

    Every front-to-back shift up to 4 slices is tried and the three best are refined. Scales and
    rotations are pulled weakly to none: the images have thick slices, and without this the fits
    stretch front to back (ANTs' affine did, by a fifth on average and by half in two sessions).
    """
    from scipy.optimize import minimize

    x, target = [ndimage.gaussian_filter(v, (1.2, 0, 1.2)) for v in job]
    s = np.array(ANAT_SPACING)
    idx = np.stack(np.meshgrid(np.arange(20, 101, 4), np.arange(1, 13), np.arange(58, 112, 4), indexing="ij"), -1).reshape(-1, 3)
    ref = target[tuple(idx.T)]
    idx, ref = idx[ref > 0], ref[ref > 0]

    def cost(p):
        m, t = _linear(p)
        q = ((idx * s) @ m.T + t) / s
        ok = (q[:, 1] >= -0.5) & (q[:, 1] <= x.shape[1] - 0.5)
        if ok.mean() < 0.6:
            return 1.0
        v = ndimage.map_coordinates(x, q[ok].T, order=1, mode="nearest")
        return 0.002 * (((p[6:9] / 0.05) ** 2).sum() + ((p[3:6] / 5) ** 2).sum()) - np.corrcoef(v, ref[ok])[0, 1]

    first = []
    for y in np.arange(-4, 4.01, 0.5) * s[1]:
        r = minimize(lambda q: cost(np.array([q[0], y, q[1], 0, 0, 0, 0, 0, 0])), [0, 0], method="Nelder-Mead",
                     options=dict(xatol=0.05, fatol=1e-3, maxiter=60, initial_simplex=[[0, 0], [1, 0], [0, 1]]))
        first.append((r.fun, y, *r.x))
    starts, best = [], None
    for _, y, a, b in sorted(first):
        if len(starts) == 3 or any(abs(y - u) < 1 for u in starts):
            continue
        starts.append(y)
        r = minimize(cost, [a, y, b, 0, 0, 0, 0, 0, 0], method="Powell", options=dict(maxiter=4, xtol=1e-3, ftol=1e-5),
                     bounds=[(a - 1.5, a + 1.5), (y - 1.3, y + 1.3), (b - 1.5, b + 1.5), (-15, 15), (-10, 10), (-10, 10)] + [(-0.2, 0.2)] * 3)
        if best is None or r.fun < best.fun:
            best = r
    return best.x


def _merge(images):
    """Median of the images that cover each voxel, where at least half do; 0 elsewhere."""
    v = np.where(np.stack(images) > 0, images, np.nan)
    few = np.isfinite(v).mean(0) < 0.5
    v[:, few] = 0
    return np.nan_to_num(np.nanmedian(v, 0)).astype("float32")


def build_template(prep, pool, start, rounds=3):
    """Symmetric template of the anatomical scans, begun from one of them, and each scan's linear fit to it."""
    keys, target = list(prep), prep[start]
    for _ in range(rounds):
        par = np.array(list(pool.map(_fit_linear, [(prep[k], target) for k in keys], chunksize=1)))
        par -= par.mean(0)  # mean position and size of the group, so that rounds do not drift
        t = _merge([_apply_linear(prep[k], p) for k, p in zip(keys, par)])
        tilt = _fit_linear((t[::-1], t))  # its mirror image: twice the sideways shift, roll and yaw
        t = _apply_linear(t, -tilt * np.array([1, 0, 0, 0, 1, 1, 0, 0, 0]) / 2)
        target = _merge([t, t[::-1]])
    par = list(pool.map(_fit_linear, [(prep[k], target) for k in keys], chunksize=1))
    return target, dict(zip(keys, par))


def _write_affine(m, t, name):
    f = f"{tempfile.gettempdir()}/{name}_{os.getpid()}.mat"
    tx = ants.create_ants_transform(transform_type="AffineTransform", dimension=3, matrix=m, translation=tuple(map(float, t)))
    ants.write_transform(tx, f)
    return f


def _register(job):
    """Non-linear fit from the linear one. Returns the warped scan and, per template voxel, where it
    comes from in functional voxel indices (header origin 0 for both); -99 outside the scan."""
    x, target, par = job
    init = _write_affine(*_linear(par), "session")
    inside = _img((target > 0) & (_apply_linear(np.ones_like(x), par) > 0.5))
    r = ants.registration(_img(target), _img(x), type_of_transform="SyNOnly", initial_transform=init, mask=inside)
    warped = ants.apply_transforms(_img(target), _img(x), r["fwdtransforms"]).numpy()
    grid = np.meshgrid(*[np.arange(n) * s for n, s in zip(x.shape, ANAT_SPACING)], indexing="ij")
    where = np.stack([ants.apply_transforms(_img(target), _img(g), r["fwdtransforms"], defaultvalue=-99).numpy() / f
                      for g, f in zip(grid, FUNC_SPACING)], -1).astype("float32")
    for f in set(r["fwdtransforms"] + r["invtransforms"] + [init]):
        if os.path.exists(f):
            os.remove(f)
    return warped, where


def warp_scans(prep, target, linear, pool):
    """Every scan's map to the template, the warped scans, and their correlation with the template."""
    keys = list(prep)
    out = list(pool.map(_register, [(prep[k], target, linear[k]) for k in keys], chunksize=1))
    cc = {}
    for k, (w, _) in zip(keys, out):
        ok = (w > 0) & (target > 0.3)
        cc[k] = float(np.corrcoef(w[ok], target[ok])[0, 1])
    return {k: o[1] for k, o in zip(keys, out)}, {k: o[0] for k, o in zip(keys, out)}, cc


def fit_affine_ants(job):
    """ANTs' affine fit of a scan to a target, which `_fit_linear` replaced: kept to compare the two.

    Returns the moved scan, its front-to-back scale, and its front-to-back shift at the image centre (mm).
    """
    x, target, seed = job
    os.environ["ANTS_RANDOM_SEED"] = str(seed % 2**31)  # ANTs draws the points its metric is sampled at
    r = ants.registration(_img(target), _img(x), type_of_transform="Affine")
    tx = ants.read_transform(r["fwdtransforms"][0])
    m, centre = tx.parameters[:9].reshape(3, 3), tx.fixed_parameters
    shift = m @ (IMAGE_CENTRE - centre) + tx.parameters[9:] + centre - IMAGE_CENTRE
    for f in set(r["fwdtransforms"] + r["invtransforms"]):
        os.remove(f)
    return r["warpedmovout"].numpy(), float(np.linalg.norm(m, axis=0)[1]), float(shift[1])


def mirror_mean(t, seed):
    """Mean of a template and its mirror image after a rigid fit by ANTs, as the first version made it."""
    os.environ["ANTS_RANDOM_SEED"] = str(seed % 2**31)
    return (t + ants.registration(_img(t), _img(t[::-1]), type_of_transform="Rigid")["warpedmovout"].numpy()) / 2


def fibre_track(warped, slices=range(4)):
    """Slice that holds most of the optic fibre and the depth of its tip (template voxel z).

    The fibre is a dark line at the midline. Per depth, darkness is 1 minus the darkest of the 10
    midline voxels over the mean 1.2 to 2 mm to the sides. The track runs down from the brain's top
    while darkness is above 0.25.
    """
    c, best = warped.shape[0] // 2, (0, None, None)
    for s in slices:
        v = ndimage.gaussian_filter(warped[:, s], (0.7, 1))
        side = (v[c - 12:c - 7].mean(0) + v[c + 7:c + 12].mean(0)) / 2
        dark = 1 - v[c - 5:c + 5].min(0) / np.maximum(side, 1e-3)
        run = np.flatnonzero((dark > 0.25) & (side > 0.5) & (np.arange(len(dark)) > 70))
        if not len(run):
            continue
        down = run[::-1]
        gap = np.flatnonzero(np.diff(down) < -3)
        track = down[: gap[0] + 1] if len(gap) else down
        total = float(dark[track].sum())
        if total > best[0]:
            best = (total, s, int(track.min()))
    return best[1], best[2]


def read_nrrd(url):
    import nrrd

    f = io.BytesIO(_get(url))
    header = nrrd.read_header(f)
    return nrrd.read_data(header, f)


def load_ccf():
    """Allen CCFv3 average template and 2017 annotation at 50 um, axes left-right, back-front, up."""
    flip = lambda v: np.transpose(v, (2, 0, 1))[:, ::-1, ::-1]
    avg = flip(read_nrrd(f"{CCF}/average_template/average_template_50.nrrd")).astype("float32")
    lab = flip(read_nrrd(f"{CCF}/annotation/ccf_2017/annotation_50.nrrd")).astype("int64")
    return np.where(lab > 0, avg, 0), lab


def structure_tree():
    """Allen ontology: {acronym: ids of the structure and everything below it}."""
    out = {}

    def walk(n):
        ids = [n["id"]]
        for c in n["children"]:
            ids += walk(c)
        out[n["acronym"]] = ids
        return ids

    walk(json.loads(_get(f"{ALLEN_API}/api/v2/structure_graph_download/1.json"))["msg"][0])
    return out


# The 39 regions of the Supplementary Figure 9 legend as Allen structures, an assumption (M4).
# "-X" takes X out. MBd and MBv, whose full names the legend looks to have swapped, are read by
# their abbreviations, as the dorsal and ventral midbrain structures that have no name of their own.
REGIONS = {
    "DRN": "DR", "MBd": "IC PRT CUN NB SAG PBG", "MBv": "MRN VTA RR RN PPN", "MnR": "CS", "PAG": "PAG",
    "RtTg": "TRN", "SC": "SCs SCm", "SN": "SNr SNc SNl", "HT": "HY -LPO -MPO -MPN -MEPO -PS -VLPO -PVpo -AVP -ADP -PD -AVPV",
    "Pa": "LPO MPO MPN MEPO PS VLPO PVpo AVP ADP PD AVPV", "Tons": "TH", "CA1": "CA1", "CA3": "CA3", "DG": "DG",
    "PaS": "PAR", "Post": "POST", "PrS": "PRE", "Str": "SUB ProS HATA", "Amy": "LA BLA BMA PA sAMY",
    "Cpu": "CP", "NAc": "ACB", "Pal": "PALd PALv", "Sep": "LSX PALm", "AC": "AUD", "Cg": "ACA", "Ect": "ECT",
    "Ent": "ENT", "FC": "FRP", "IC": "AI GU VISC", "MC": "MO", "mPFC": "PL ILA", "OC": "ORB", "ON": "AON",
    "PC": "PIR", "PRh": "PERI", "PtA": "PTLp", "SSC": "SS", "TeA": "TEa", "VC": "VIS -PTLp",
}
NAMES = list(REGIONS)
GROUPS = {"hippocampal formation": "HPF", "amygdala": "LA BLA BMA PA sAMY", "striatum": "CP ACB", "isocortex": "Isocortex"}
SUBCORTEX = "CNU CTXsp BS"  # used only to say where clusters lie


def ids_of(spec, tree):
    keep, drop = set(), set()
    for a in spec.split():
        (drop if a[0] == "-" else keep).update(tree[a.lstrip("-")])
    return sorted(keep - drop)


CCF_CENTRE = np.array([5.7, 6.6, 3.9])  # mm in the CCF, the point the fit turns about
SP = np.array(ANAT_SPACING)


def _seven(p):
    """Template mm to CCF mm: position of the CCF centre (3), scales (3), pitch in degrees."""
    a = np.deg2rad(p[6])
    m = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]]) @ np.diag(p[3:6])
    return m, CCF_CENTRE - m @ p[:3]


def _fit_start(job):
    """Fit the seven parameters by mutual information from one front-to-back start."""
    from scipy.optimize import minimize

    x0, y, z0, ref, idx, avg = job

    def info(p):
        m, t = _seven(p)
        o = 0
        for d in (-0.22, 0, 0.22):  # through the thickness of a slice
            o = o + ndimage.map_coordinates(avg, ((m @ (idx * SP + [0, d, 0]).T).T + t).T / 0.1, order=1, mode="constant")
        h = np.histogram2d(ref, o / 3, (32, 32), ((0, 1.2), (0, avg.max())))[0] + 1e-9
        h /= h.sum()
        return (h * np.log(h / h.sum(1, keepdims=True) / h.sum(0, keepdims=True))).sum()

    def cost(p):  # weak pull to a size 3% over the image's and to no pitch
        return ((np.array(p[3:6]) - 1.03) ** 2).sum() / 0.06**2 * 0.004 + (p[6] / 6) ** 2 * 0.004 - info(p)

    r = minimize(cost, [x0, y, z0, 1.03, 1.0, 1.03, 0], method="Powell", options=dict(maxiter=4, xtol=1e-2, ftol=1e-4),
                 bounds=[(x0 - 1.2, x0 + 1.2), (y - 0.5, y + 0.5), (z0 - 1.5, z0 + 1.5), (0.9, 1.18), (0.88, 1.12), (0.9, 1.18), (-12, 12)])
    return info(r.x), r.x


def register_ccf(template, avg, lab, pool, drn_id=872):
    """CCF labels on the template grid: per voxel, the label at 5 depths through the 0.65 mm slice.

    The template is symmetric with thick slices, so the affine part has seven parameters, fitted
    by mutual information over a fixed box of brain and skull from eight front-to-back starts; the
    best is refined by SyN. ANTs' own affine drifted to wrong fits from most starts here.
    """
    res = (0.05,) * 3
    flat = ants.n4_bias_field_correction(_img(template), mask=_img(template > 0.15), shrink_factor=2).numpy()
    flat /= np.percentile(flat[template > 0.5], 95)
    prof = [np.corrcoef(flat[:, 3:9].ravel(), np.roll(flat[::-1], s, 0)[:, 3:9].ravel())[0, 1] for s in range(-40, 41)]
    x0 = (len(flat) - 1 + int(np.argmax(prof)) - 40) / 2 * SP[0]  # the symmetry axis
    c = int(round(x0 / SP[0]))
    idx = np.argwhere(np.ones(flat.shape, bool))
    idx = idx[(np.abs(idx[:, 0] - c) <= 37) & (idx[:, 2] >= 62) & (idx[:, 2] < 117) & (template > 0).ravel()][::3]
    coarse = ndimage.zoom(ndimage.gaussian_filter(avg, 1), 0.5, order=1)
    starts = (3.0, 3.4, 3.8, 4.2, 4.6, 5.0, 5.4, 5.8)
    fits = list(pool.map(_fit_start, [(x0, y, 88 * SP[2], flat[tuple(idx.T)], idx, coarse) for y in starts]))
    where_drn = np.argwhere(lab == drn_id).mean(0) * 0.05
    rows = []
    for y, (mi, p) in zip(starts, fits):
        m, t = _seven(p)
        rows.append([y, mi, *(np.linalg.inv(m) @ (where_drn - t) / SP)])
    starts_table = pd.DataFrame(rows, columns=["start (mm)", "mutual information", "DRN x", "DRN slice", "DRN z"])
    m, t = _seven(max(fits, key=lambda f: f[0])[1])
    fixed, moving = _img(np.minimum(flat, 1.15)), _img(avg, res)
    init = _write_affine(m, t, "atlas")
    brain = ants.apply_transforms(fixed, _img(lab > 0, res), [init]).numpy() > 0.5
    rim = _img(ndimage.binary_dilation(brain, np.ones((3, 1, 3)), iterations=3) & (template > 0))
    chain = ants.registration(fixed, moving, type_of_transform="SyNOnly", initial_transform=init, mask=rim,
                              syn_metric="mattes", flow_sigma=3, total_sigma=0.5, reg_iterations=(40, 40, 20))["fwdtransforms"]
    grid = np.meshgrid(*[np.arange(n) * 0.05 for n in lab.shape], indexing="ij")
    nx, ny, nz = template.shape
    fine = ants.from_numpy(np.zeros((nx, ny * 5, nz), "float32"), spacing=(ANAT_SPACING[0], 0.13, ANAT_SPACING[2]), origin=(0, -0.26, 0))
    where = [ants.apply_transforms(fine, _img(g, res), chain, defaultvalue=-99).numpy() / 0.05 for g in grid]
    sub = ndimage.map_coordinates(lab, where, order=0, mode="constant", cval=0)
    return sub.reshape(nx, ny, 5, nz).transpose(0, 1, 3, 2), starts_table


def fraction(sub, ids):
    return np.isin(sub, ids).mean(-1)


# --------------------------------------------------------------------------- one scan


def _rigid(par, shape, spacing):
    """Matrix and offset (voxel units) of a rigid move: 3 shifts (mm), 3 rotations (deg)."""
    s = np.asarray(spacing)
    centre = (np.asarray(shape) - 1) / 2 * s
    r = _rotation(par[3:])
    return r * s[None, :] / s[:, None], (centre - r @ centre + par[:3]) / s


PAD = 12


def _spline(vol):
    """Cubic spline coefficients of a volume with its edge repeated, for `_move`."""
    return ndimage.spline_filter(np.pad(vol.astype("float64"), PAD, mode="edge"), order=3)


def _move(coef, par, spacing):
    shape = tuple(n - 2 * PAD for n in coef.shape)
    m, o = _rigid(par, shape, spacing)
    return ndimage.affine_transform(coef, m, o + PAD, output_shape=shape, order=3, prefilter=False, mode="nearest")


def realign(d, spacing=FUNC_SPACING, max_iter=5):
    """Rigid realignment to the first volume. Returns the data and the parameters (mm, degrees)."""
    base = d[..., 0].astype("float64")
    w = np.sqrt(ndimage.gaussian_filter(base, (1, 0.5, 1)))
    step = np.array([0.02, 0.05, 0.02, 0.1, 0.1, 0.1])
    coef = _spline(base)
    deriv = [(_move(coef, step[i] * np.eye(6)[i], spacing) - _move(coef, -step[i] * np.eye(6)[i], spacing)) / (2 * step[i])
             for i in range(6)]
    x = np.stack([base] + deriv, -1).reshape(-1, 7) * w.reshape(-1, 1)
    solve = np.linalg.pinv(x)
    out, par = np.empty_like(d), np.zeros((d.shape[3], 6))
    for t in range(d.shape[3]):
        v = d[..., t].astype("float64")
        cur, coef = (v, _spline(v)) if t else (base, None)
        for _ in range(max_iter if t else 0):
            b = solve @ (cur * w).ravel()
            delta = b[1:] / b[0]
            par[t] -= delta
            cur = _move(coef, par[t], spacing)
            if np.abs(delta[:3] / np.asarray(spacing)).max() < 0.03 and np.abs(delta[3:]).max() < 0.02:
                break
        out[..., t] = cur
    return out, par


def framewise(par, radius=5.0):
    """Mean frame-wise displacement: (a) six parameters, rotations as arc on `radius` mm; (b) translations."""
    dp = np.diff(par, axis=0)
    a = np.abs(dp[:, :3]).sum(1) + np.abs(np.deg2rad(dp[:, 3:])).sum(1) * radius
    return a.mean(), np.linalg.norm(dp[:, :3], axis=1).mean()


def hrf(tr=TR):
    dt, n = tr / 16, int(32 / (tr / 16))
    u = np.arange(n) * dt
    pdf = lambda h: np.where(u > 0, np.exp((h - 1) * np.log(np.maximum(u, 1e-12)) - u - gammaln(h)), 0) * dt
    h = (pdf(6) - pdf(16) / 6)[::16]
    return h / h.sum()


def design(onsets, durations, n):
    """Six block regressors, each followed by its derivative, then constant to cubic trends."""
    x = []
    for o, dur in zip(onsets, durations):
        box = np.zeros(n)
        box[int(round(o / TR)):int(round((o + dur) / TR))] = 1
        r = np.convolve(box, hrf())[:n]
        x += [r, np.r_[0, np.diff(r)]]
    u = np.linspace(-1, 1, n)
    x += [np.ones(n), u, u**2 - (u**2).mean(), u**3 - (u**3).mean()]
    return np.stack(x, 1)


def fit_glm(y, x):
    """Weights (regressor x voxel) by OLS and after one pass of voxel-wise AR(4) whitening."""
    n, p, v = x.shape[0], x.shape[1], y.shape[1]
    ols = np.linalg.pinv(x) @ y
    e = y - x @ ols
    c = np.stack([(e[k:] * e[: n - k]).sum(0) / (n - k) for k in range(5)])
    c = c / np.where(c[0] > 0, c[0], 1)
    r = np.stack([[c[abs(i - j)] for j in range(4)] for i in range(4)]).transpose(2, 0, 1) + 1e-6 * np.eye(4)
    a = np.concatenate([-np.ones((1, v)), np.linalg.solve(r, c[1:].T[..., None])[..., 0].T])  # -1, a1..a4
    xtx, xty = np.zeros((v, p, p)), np.zeros((p, v))
    xl, yl = [x[4 - k: n - k] for k in range(5)], [y[4 - k: n - k] for k in range(5)]
    for i in range(5):
        for j in range(5):
            w = a[i] * a[j]
            xtx += w[:, None, None] * (xl[i].T @ xl[j])
            xty += w * (xl[i].T @ yl[j])
    gls = np.linalg.solve(xtx, xty.T[..., None])[..., 0].T
    return ols, gls


def smooth(y, mask, fwhm=0.45):
    """Gaussian smoothing of (voxel x time) data inside the mask, on the template grid."""
    sig = [fwhm / 2.3548 / s for s in ANAT_SPACING]
    box = ndimage.find_objects(mask.astype(int))[0]
    m = mask[box]
    norm = ndimage.gaussian_filter(m.astype("float32"), sig)[m]
    vol = np.zeros(m.shape + (y.shape[1],), "float32")
    vol[m] = y
    return ndimage.gaussian_filter(vol, sig + [0])[m] / norm[:, None]


def resampler(where, mask, shape=(64, 14, 64)):
    """Sparse matrix that takes functional voxels to the template's brain voxels (trilinear)."""
    q = where[mask]
    lo = np.floor(q).astype(int)
    rows, cols, vals = [], [], []
    for c in itertools.product((0, 1), repeat=3):
        i = lo + c
        w = np.prod(np.where(np.array(c), q - lo, 1 - (q - lo)), 1)
        ok = ((i >= 0) & (i < shape)).all(1) & (w > 0)
        rows.append(np.where(ok)[0])
        cols.append(np.ravel_multi_index(i[ok].T, shape))
        vals.append(w[ok])
    m = sparse.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                          (len(q), int(np.prod(shape))), dtype="float32")
    s = np.asarray(m.sum(1)).ravel()  # below a half, the point lies outside the scan's outer slices or edges: left at 0
    return sparse.diags(np.where(s >= 0.5, 1 / np.maximum(s, 0.5), 0)).astype("float32") @ m


def measure_scan(job):
    """Everything the claims need from one functional scan.

    `views` lists the registrations to measure it under, each (map, brain mask, region of each brain
    voxel, list of further masks whose time series follow those of the regions). Returns the motion parameters and one result per registration: on the template's brain
    voxels, the baseline signal and the COPE maps, and per region the unsmoothed time series in % of
    baseline (sign inverted for CBV). The first registration also gets the variants of the COPE.
    """
    files, name, onsets, durations, sign, views, n_regions = job
    d = np.asarray(read_nifti(files, name).dataobj, dtype="float32")
    n = d.shape[3]
    d, par = realign(d)
    d = d.reshape(-1, n)
    out = []
    for i, (where, mask, region_of, more) in enumerate(views):
        masks = [region_of == r for r in range(n_regions)] + list(more)
        out.append(dict(name=name, par=par, n=n, **_measure(resampler(where, mask) @ d, onsets, durations, sign, mask, masks, i == 0)))
    return out


def _measure(y, onsets, durations, sign, mask, masks, variants):
    n, out = y.shape[1], {}
    first = int(round(onsets[0] / TR))
    # region traces (M2): mean of the region's voxels, linear detrending, % of baseline, sign
    bright = y.mean(1) > 0.2 * np.median(y.mean(1))
    tr = np.stack([y[r & bright].mean(0) if (r & bright).any() else np.full(n, np.nan) for r in masks])
    u = np.linspace(-1, 1, n)
    slope = (tr - tr.mean(1, keepdims=True)) @ u / (u @ u)
    tr = tr - slope[:, None] * u
    base = tr[:, :first].mean(1)
    out["trace"] = (sign * 100 * (tr / base[:, None] - 1)).astype("float32")
    out["trace_b"] = (sign * 100 * (tr / tr.mean(1, keepdims=True) - 1)).astype("float32")
    x = design(onsets, durations, n)
    out["mean"] = y.mean(1).astype("float32")
    for tag in ("cope", "cope_nosmooth") if variants else ("cope",):
        yy = (smooth(y, mask) if tag == "cope" else y).astype("float64").T
        ols, gls = fit_glm(yy, x)
        b0 = yy[:first].mean(0)
        b0 = np.where(b0 > 0, b0, np.nan)
        out[tag] = (sign * 100 * gls[0:12:2].mean(0) / b0).astype("float32")
        if tag == "cope" and variants:
            out["cope_ols"] = (sign * 100 * ols[0:12:2].mean(0) / b0).astype("float32")
            out["cope_meanbase"] = (sign * 100 * gls[0:12:2].mean(0) / np.where(b0 > 0, yy.mean(0), np.nan)).astype("float32")
    return out


# --------------------------------------------------------------------------- statistics


def fdr(p):
    """Benjamini-Hochberg adjusted p-values; NaN stays NaN."""
    p = np.asarray(p, float)
    q = np.full(p.shape, np.nan)
    ok = np.isfinite(p)
    q[ok] = stats.false_discovery_control(p[ok])
    return q


def region_tests(a, b, cov_a=None, cov_b=None):
    """Two-sided tests per region (columns) of rows a against rows b, FDR over regions (M7).

    q_t: two-sample t-test. q_perm: t with gender as covariate, by permutation of the rows, all
    group splits (or 5000 of them, which does not occur for animals or sessions here).
    """
    out = pd.DataFrame({"mean a": a.mean(0), "mean b": b.mean(0), "p_t": stats.ttest_ind(a, b).pvalue})
    out["q_t"] = fdr(out.p_t)
    if cov_a is not None:
        y, g = np.concatenate([a, b]).astype(float), np.r_[np.ones(len(a), int), np.zeros(len(b), int)]
        x, c, cov = np.c_[g, 1 - g].astype(float), [1.0, -1.0], np.r_[cov_a, cov_b].astype(float)
        if np.ptp(cov) > 0:
            x, c = np.c_[x, cov - cov.mean()], c + [0.0]
        base = np.c_[np.ones(len(y)), x[:, 2:]]
        t = _t_maker(y - base @ (np.linalg.pinv(base) @ y), x, np.array(c))
        orders = group_orders(g, np.random.default_rng(0))
        null = np.array([np.abs(t(o)) for o in orders])
        out["p_perm"] = (null >= null[0] - 1e-6).mean(0)
        out["q_perm"] = fdr(out.p_perm)
    out.index = NAMES
    return out


def _t_maker(yr, x, c):
    """t of contrast c for permuted design rows: function of the row order."""
    yr = np.asarray(yr, "float32")
    pinv = np.linalg.pinv(x)
    q = np.linalg.svd(x, full_matrices=False)
    q = q[0][:, q[1] > 1e-9 * q[1].max()]
    w, scale, total = (c @ pinv).astype("float32"), float(c @ pinv @ pinv.T @ c), (yr**2).sum(0)
    q32, dof = q.astype("float32"), len(yr) - q.shape[1]

    def t(order):
        rss = np.maximum(total - ((q32[order].T @ yr) ** 2).sum(0), 1e-12)
        return (w[order] @ yr) / np.sqrt(rss / dof * scale)

    return t


def _biggest(t, mask, cdt):
    vol = np.zeros(mask.shape, bool)
    vol[mask] = t > cdt
    lab, k = ndimage.label(vol, np.ones((3, 3, 3)))
    return (np.bincount(lab.ravel())[1:].max() if k else 0), lab


def group_orders(group, rng, n_perm=5000, blocks=None):
    """Row orders for a two-group permutation test: all group splits if at most n_perm, else random.

    With `blocks`, whole blocks of equal size (sessions of three scans) are exchanged.
    """
    n = len(group)
    if blocks is not None:
        u = list(dict.fromkeys(blocks))
        g = np.array([group[np.flatnonzero(blocks == b)[0]] for b in u])
        rows = [np.flatnonzero(blocks == b) for b in u]
        return [np.concatenate([rows[i] for i in o])[np.argsort(np.concatenate(rows))]
                for o in group_orders(g, rng, n_perm)]
    a, b = np.flatnonzero(group == 1), np.flatnonzero(group == 0)

    def order(chosen):
        o = np.empty(n, int)
        o[np.sort(chosen)] = a
        o[np.setdiff1d(np.arange(n), chosen)] = b
        return o

    if math.comb(n, len(a)) <= n_perm:
        combos = [np.array(c) for c in itertools.combinations(range(n), len(a))]
        combos.sort(key=lambda c: not np.array_equal(c, a))
        return [order(c) for c in combos]
    seen, out = {tuple(a)}, [order(a)]
    while len(out) < n_perm:
        c = tuple(np.sort(rng.permutation(n)[: len(a)]))
        if c not in seen:
            seen.add(c)
            out.append(order(np.array(c)))
    return out


def free_orders(n, rng, n_perm=5000):
    """The observed order and random orders of all rows, as the code permutes a general design."""
    return [np.arange(n)] + [rng.permutation(n) for _ in range(n_perm - 1)]


def cluster_test(y, x, c, mask, orders, cdt=2.5, alpha=0.05):
    """BROCCOLI's test of a contrast. y: row x voxel, x: design, c: contrast, orders: row orders.

    Returns (positive direction, negative direction), each its own one-sided test at alpha, as the
    code tests one direction per contrast.
    """
    c = np.asarray(c, float)
    basis = np.linalg.svd(np.eye(len(c)) - np.outer(c, c) / (c @ c))[0][:, : len(c) - 1]
    nuis = (x @ np.linalg.inv(np.vstack([c, basis.T])))[:, 1:]
    yr = y - nuis @ (np.linalg.pinv(nuis) @ y) if nuis.shape[1] else y
    t = _t_maker(yr, x, c)
    ts = (t(o) for o in orders)
    null = np.array([[_biggest(v, mask, cdt)[0], _biggest(-v, mask, cdt)[0]] for v in ts])
    t0 = t(np.arange(len(x)))
    return tuple(_finish(sg * t0, _biggest(sg * t0, mask, cdt)[1], null[:, i], mask, alpha) for i, sg in enumerate((1, -1)))


def sign_flip_test(y, mask, cdt=2.5, alpha=0.05):
    """One-sample version (group mean): every sign flip of the rows. Returns both directions."""
    n = len(y)
    f = lambda s: (y * np.array(s)[:, None]).mean(0) / ((y * np.array(s)[:, None]).std(0, ddof=1) / n**0.5)
    null = [f(s) for s in itertools.product((1, -1), repeat=n)]
    null = np.array([[_biggest(v, mask, cdt)[0], _biggest(-v, mask, cdt)[0]] for v in null])
    t0 = f((1,) * n)
    return tuple(_finish(sg * t0, _biggest(sg * t0, mask, cdt)[1], null[:, i], mask, alpha) for i, sg in enumerate((1, -1)))


def _finish(t0, lab, null, mask, alpha):
    sizes = np.bincount(lab.ravel())
    rows, sig = [], np.zeros(mask.shape, bool)
    for k in range(1, len(sizes)):
        p = float((null >= sizes[k]).mean())
        rows.append((k, int(sizes[k]), p))
        if p <= alpha:
            sig |= lab == k
    table = pd.DataFrame(rows, columns=["cluster", "voxels", "p"]).sort_values("voxels", ascending=False)
    vol = np.full(mask.shape, np.nan)
    vol[mask] = t0
    return dict(t=vol, sig=sig, clusters=table, labels=lab, null=null,
                critical=float(np.quantile(null, 1 - alpha, method="higher")))


# --------------------------------------------------------------------------- Allen maps


def allen_grid(experiment, measures):
    """Voxel grids (200 um, CCF) of an Allen experiment, axes as load_ccf; -1 (no data) as NaN."""
    import zipfile

    kind = "grid_data/download"
    z = zipfile.ZipFile(io.BytesIO(_get(f"{ALLEN_API}/{kind}/{experiment}?include={','.join(measures)}")))
    out = {}
    for m in measures:
        head = z.read(f"{m}.mhd").decode()
        size = [int(s) for s in head.split("DimSize = ")[1].split("\n")[0].split()]
        v = np.frombuffer(z.read(f"{m}.raw"), "<f4").reshape(size, order="F")
        out[m] = np.where(v < 0, np.nan, v)
    return out
