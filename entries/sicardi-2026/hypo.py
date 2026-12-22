"""Loading and measures for the rs-fMRI of Sicardi et al. (2026) on EBRAINS:YWYK-MGF (v1).

Every file is streamed into memory from the EBRAINS data proxy (docs/archives/ebrains.md); nothing
is written to disk.

Sources of the parameters (the paper is the Nature Communications text under paper/, "Methods"):
- Atlas: the HypoAtlas segmentation (EBRAINS doi:10.25493/2SN7-JH7, v1) merged into the DSURQE
  40 um labels ("Segmentations of the hypothalamic nuclei (HypoAtlas) were integrated into the
  DSURQE MRI atlas", Results, Atlas integration). Both are on the same 40 um grid (checked in the
  notebook). HypoAtlas labels replace DSURQE labels where they overlap: an assumption, as the paper
  does not say how the two were merged; it is the reading that keeps the 24 nuclei whole.
- The non-hypothalamic ROIs are the DSURQE structures Table 1 lists (numbers 101 to 243), matched by
  name; the claims file names this list (fig8a, figs3, fc-subiculum-mpoa).
- Resampling of the atlas to the functional grid by nearest neighbour: the claims file
  (fig8b-excluded-nuclei criterion).
- Exclusion of nuclei with < 6 voxels (left plus right) within the intersection of all subjects'
  masks: Methods, fMRI processing. The intersection is of the voxels nonzero in every run (the
  claims file's reading; the RS2-Net masks are not deposited).
- Smoothing 0.3 mm FWHM, band-pass 0.01-0.1 Hz, linear detrending, six motion parameters and mean
  CSF regressed, edge volumes removed (20 volumes, Methods; or 20 s, Reporting Summary): the claims
  file's "FC pipeline" (Methods, fMRI processing; Reporting Summary).
- Frame censoring at framewise displacement 0.05 mm: the Reporting Summary lists it under "Volume
  censoring" ("RABIES 0.5.1: 0.05 mm framewise displacement threshold"). FD is computed here as the
  mean displacement of the brain voxels between frames from the deposited rigid parameters
  (translations in mm, rotations in radians about the brain centroid): an assumption that
  approximates RABIES's voxelwise FD, which is not deposited.
- Order of the temporal steps follows RABIES 0.5.1 confound correction: censoring, detrending,
  band-pass (censored frames interpolated linearly before filtering: a standard choice, RABIES uses
  Lomb-Scargle), edge cut, censored frames removed, confound regression. The filter is a
  Butterworth band-pass of order 5 applied forward and backward (nilearn's default order, used by
  RABIES; a standard choice).
- The CSF regressor is the mean over the DSURQE ventricle labels (lateral, third, fourth ventricles,
  cerebral aqueduct) within the run's nonzero voxels: an assumption standing for RABIES's
  commonspace CSF mask, which is derived from the DSURQE labels and is not deposited.
- Spatial smoothing is linear and the temporal steps are linear for a fixed censoring pattern, so
  ROI means of the smoothed data are taken first and the temporal steps are applied to the ROI
  series. This gives the same ROI series as cleaning every voxel and then averaging.
"""
import gzip
import hashlib
import io
import re

import fsspec
import nibabel as nib
import numpy as np
import pandas as pd
from scipy import ndimage, signal

PROXY = "https://data-proxy.ebrains.eu/api/v1/public/datasets/"
FMRI_KG = "44a0194f-febb-425a-ae6a-dd1321f586d3"  # EBRAINS:YWYK-MGF v1
ATLAS_KG = "3162a2f8-54a9-4389-80c0-7fb0097d1db4"  # EBRAINS:2SN7-JH7 v1, HypoAtlas segmentation
DSURQE = ("https://www.mouseimaging.ca/repo/DSURQE_40micron/"
          "Dorr_2008_Steadman_2013_Ullmann_2013_Richards_2011_Qiu_2016_Egan_2015_40micron/")
TR = 1.5
# DSURQE has no DOI or versioned release; the files read are pinned by their SHA-256
# (Last-Modified 2025-05-16 on www.mouseimaging.ca), and the loader refuses any other content.
DSURQE_SHA256 = {
    "nifti/DSURQE_40micron_labels.nii":
        "410bac00b9cb91a3d0d9376f17c2dfbbe36f37a2d100aeca8c60912cd59dd320",
    "mappings/DSURQE_40micron_itksnap_mapping.txt":
        "c19eaf378a1adebb060b6739ecc817289efedadad34f7d1bd934d809dc46c4a4",
}

# HypoAtlas label values (HypoAtlas_labels.txt) to Table 1 abbreviations; side None for midline.
HYPO = {400: ("VOLT", None), 401: ("MPOA", "L"), 402: ("MPOA", "R"), 403: ("LPO", "L"),
        404: ("LPO", "R"), 405: ("VMPO", "L"), 406: ("VMPO", "R"), 407: ("MnPO", None),
        408: ("AVPV", "L"), 409: ("AVPV", "R"), 410: ("VLPO", "L"), 411: ("VLPO", "R"),
        412: ("MPN", "L"), 413: ("MPN", "R"), 414: ("PeVN", "L"), 415: ("PeVN", "R"),
        416: ("PVH", "L"), 417: ("PVH", "R"), 418: ("SCN", "L"), 419: ("SCN", "R"),
        420: ("SO", "L"), 421: ("SO", "R"), 422: ("AHA", "L"), 423: ("AHA", "R"),
        424: ("LA", "L"), 425: ("LA", "R"), 426: ("LHA", "L"), 427: ("LHA", "R"),
        428: ("VMH", "L"), 429: ("VMH", "R"), 430: ("ARH", "L"), 431: ("ARH", "R"),
        432: ("DMH", "L"), 433: ("DMH", "R"), 434: ("ME", None), 435: ("PH", "L"),
        436: ("PH", "R"), 437: ("PMv", "L"), 438: ("PMv", "R"), 439: ("PMd", "L"),
        440: ("PMd", "R"), 441: ("SuM", None), 442: ("MBs", "L"), 443: ("MBs", "R"),
        444: ("ZI", "L"), 445: ("ZI", "R")}
TABLE1_HYPO = ["AHA", "ARH", "AVPV", "DMH", "LA", "LHA", "LPO", "MBs", "ME", "MnPO", "MPN", "MPOA",
               "PeVN", "PH", "PMd", "PMv", "PVH", "SCN", "SO", "SuM", "VLPO", "VMH", "VMPO", "VOLT"]

# Table 1, numbers 101 to 243: the non-hypothalamic regions "used and present in the analyses",
# by their DSURQE names. The ventral tegmental area (117) and substantia nigra (118) have no DSURQE
# label; they are kept here so that the notebook reports them as missing.
TABLE1_OTHER = [
    "CA1Or", "LMol", "CA1Rad", "CA2Py", "CA2Or", "CA2Rad", "CA3Or", "CA3Rad",
    "SLu", "MoDG", "GrDG", "PoDG", "CA1Py",
    "ventral tegmental area", "substantia nigra", "amygdala", "striatum", "nucleus accumbens",
    "basal forebrain", "bed nucleus of stria terminalis", "colliculus: inferior",
    "colliculus: superior", "globus pallidus", "interpedunclar nucleus", "lateral septum",
    "midbrain", "olfactory peduncle", "olfactory tubercle", "periaqueductal grey", "pons",
    "pontine nucleus", "pre-para subiculum", "stria medullaris", "stria terminalis", "thalamus",
    "anterior lobule (lobules 4-5)", "simple lobule (lobule 6)", "flocculus (FL)",
    "Cingulate cortex: area 24a", "Cingulate cortex: area 24a'", "Cingulate cortex: area 24b",
    "Cingulate cortex: area 25", "Cingulate cortex: area 29a", "Cingulate cortex: area 29b",
    "Cingulate cortex: area 29c", "Cingulate cortex: area 30", "Cingulate cortex: area 32",
    "Primary auditory cortex", "Secondary auditory cortex: dorsal area",
    "Secondary auditory cortex: ventral area", "Caudomedial entorhinal cortex", "Claustrum",
    "Dorsal nucleus of the endopiriform", "Dorsolateral entorhinal cortex", "Dorsal tenia tecta",
    "Frontal cortex: area 3", "Intermediate nucleus of the endopiriform claustrum",
    "Insular region: not subdivided", "Lateral parietal association cortex",
    "Primary motor cortex", "Medial entorhinal cortex", "Piriform cortex",
    "Primary somatosensory cortex: barrel field", "Primary somatosensory cortex: dysgranular zone",
    "Primary somatosensory cortex: forelimb region", "Primary somatosensory cortex: trunk region",
    "Secondary somatosensory cortex", "Temporal association area", "Primary visual cortex",
    "Primary visual cortex: monocular area", "Secondary visual cortex: lateral area",
    "Secondary visual cortex: mediomedial area",
    "Ventral nucleus of the endopiriform claustrum", "Ventral tenia tecta",
    "Anterior olfactory nucleus", "Subiculum", "Medial amygdala"]
CSF_NAMES = ["lateral ventricle", "third ventricle", "fourth ventricle", "cerebral aqueduct"]


def open_url(url):
    return fsspec.open(url, "rb", block_size=2**22).open()


def fmri_files():
    """List the dataset's files from the data proxy: {(subject, run): (bold path, motion path)}."""
    with open_url(PROXY + FMRI_KG + "?limit=500") as f:
        objs = pd.read_json(f, typ="series")["objects"]
    names = [o["name"] for o in objs]
    out = {}
    for n in names:
        m = re.search(r"sub-(\w+?)_task-rest_run-(\d+)_bold_combined\.nii\.gz$", n)
        if m:
            sub, run = m.group(1), int(m.group(2))
            mot = n.replace("/fMRI/", "/motCorrTables/").replace("_bold_combined.nii.gz",
                                                                   "_bold_motion_params.csv")
            assert mot in names, mot
            out[(sub, run)] = (n, mot)
    return out, objs


def fetch(url, sha256=None):
    """Read a whole file into memory; check its SHA-256 when one is given."""
    with open_url(url) as f:
        raw = f.read()
    if sha256 is not None:
        assert hashlib.sha256(raw).hexdigest() == sha256, url
    return raw


def load_nifti(url, sha256=None):
    raw = fetch(url, sha256)
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw) if url.endswith(".gz") else raw)


def dsurqe(path):
    return fetch(DSURQE + path, DSURQE_SHA256[path])


def load_dsurqe_names():
    """DSURQE label value -> (structure name, side) from the ITK-SNAP mapping."""
    txt = dsurqe("mappings/DSURQE_40micron_itksnap_mapping.txt").decode("latin1")
    out = {}
    for line in txt.splitlines():
        if line.startswith("#") or not line.strip():
            continue
        val = int(line.split()[0])
        name = " ".join(line.split('"')[1].split())
        side = None
        if name.endswith(" left"):
            name, side = name[:-5], "L"
        elif name.endswith(" right"):
            name, side = name[:-6], "R"
        out[val] = (name, side)
    return out


def load_atlas():
    """Merged atlas on the 40 um grid: (label array, affine, {label: (name, side, group)})."""
    hyp = load_nifti(PROXY + ATLAS_KG + "/HypoAtlas.nii.gz")
    p = "nifti/DSURQE_40micron_labels.nii"
    dsq = load_nifti(DSURQE + p, DSURQE_SHA256[p])
    h = np.asarray(hyp.dataobj).astype(np.int32)
    d = np.rint(np.asarray(dsq.dataobj)).astype(np.int32)
    assert h.shape == d.shape and np.allclose(hyp.affine, dsq.affine)
    names = {k: (v[0], v[1], "other") for k, v in load_dsurqe_names().items()}
    for k, v in HYPO.items():
        names[k] = (v[0], v[1], "hypo")
    merged = np.where(h > 0, h, d)
    return merged, h, d, hyp.affine, names


def func_index(atlas_shape, atlas_affine, func_shape, func_affine):
    """Nearest-neighbour index of each functional voxel centre into the atlas grid."""
    ijk = np.indices(func_shape[:3]).reshape(3, -1)
    xyz = func_affine[:3, :3] @ ijk + func_affine[:3, 3:4]
    a = np.linalg.inv(atlas_affine)
    aijk = np.rint(a[:3, :3] @ xyz + a[:3, 3:4]).astype(int)
    ok = np.all((aijk >= 0) & (aijk < np.array(atlas_shape)[:, None]), axis=0)
    return aijk, ok


def resample_labels(labels, atlas_affine, func_shape, func_affine):
    aijk, ok = func_index(labels.shape, atlas_affine, func_shape, func_affine)
    out = np.zeros(int(np.prod(func_shape[:3])), labels.dtype)
    out[ok] = labels[aijk[0, ok], aijk[1, ok], aijk[2, ok]]
    return out.reshape(func_shape[:3])


def smooth_sigma(zooms, fwhm=0.3):
    """Gaussian sigma in voxels for a FWHM in mm (claims file: 0.3 mm FWHM)."""
    return [fwhm / (2 * np.sqrt(2 * np.log(2))) / z for z in zooms]


def load_run(path):
    """Stream one BOLD run; return (float32 4D array, affine, zooms)."""
    img = load_nifti(PROXY + FMRI_KG + "/" + path)
    data = np.asarray(img.dataobj, dtype=np.float32)
    return data, img.affine, img.header.get_zooms()


def load_motion(path):
    with open_url(PROXY + FMRI_KG + "/" + path) as f:
        return pd.read_csv(f, index_col=0)


def framewise_displacement(mot, coords_mm):
    """Mean displacement (mm) of brain voxels between consecutive frames (assumption, see module).

    mot: DataFrame with mov1-3 (mm) and rot1-3 (radians); coords_mm: (n, 3) voxel positions
    relative to the brain centroid. Small-angle rigid motion: d = dt + dw x r.
    """
    t = mot[["mov1", "mov2", "mov3"]].to_numpy()
    w = mot[["rot1", "rot2", "rot3"]].to_numpy()
    dt, dw = np.diff(t, axis=0), np.diff(w, axis=0)
    sub = coords_mm[:: max(1, len(coords_mm) // 5000)]
    disp = dt[:, None, :] + np.cross(dw[:, None, :], sub[None, :, :])
    return np.concatenate([[0.0], np.linalg.norm(disp, axis=2).mean(axis=1)])


def bandpass(x, censor=None, low=0.01, high=0.1, order=5):
    """Linear detrend, then Butterworth band-pass forward and backward along axis 0.

    Censored frames (boolean mask, True = removed) are replaced by linear interpolation
    before filtering and are dropped later by the caller.
    """
    x = np.asarray(x, float)
    t = np.arange(len(x))
    keep = np.ones(len(x), bool) if censor is None else ~censor
    A = np.c_[np.ones(keep.sum()), t[keep]]
    beta, *_ = np.linalg.lstsq(A, x[keep], rcond=None)
    x = x - np.c_[np.ones(len(x)), t] @ beta
    if censor is not None and censor.any():
        for j in range(x.shape[1]):
            x[~keep, j] = np.interp(t[~keep], t[keep], x[keep, j])
    sos = signal.butter(order, [low, high], btype="band", fs=1 / TR, output="sos")
    return signal.sosfiltfilt(sos, x, axis=0)


def clean(roi_ts, confounds, censor, edge):
    """RABIES-order cleaning of ROI series (T x R) with confounds (T x C).

    Returns the cleaned series with edge frames and censored frames removed.
    """
    y = bandpass(roi_ts, censor)
    c = bandpass(confounds, censor)
    T = len(y)
    keep = np.zeros(T, bool)
    keep[edge:T - edge] = True
    if censor is not None:
        keep &= ~censor
    y, c = y[keep], c[keep]
    c = np.c_[np.ones(len(c)), c - c.mean(0)]
    beta, *_ = np.linalg.lstsq(c, y, rcond=None)
    return y - c @ beta


def fisher_z(ts):
    r = np.corrcoef(ts.T)
    np.fill_diagonal(r, np.nan)
    return np.arctanh(np.clip(r, -0.999999, 0.999999))


def bh(p):
    """Benjamini-Hochberg adjusted p-values (ignores NaN)."""
    p = np.asarray(p, float)
    out = np.full(p.shape, np.nan)
    ok = ~np.isnan(p)
    q = p[ok]
    n = len(q)
    order = np.argsort(q)
    adj = q[order] * n / np.arange(1, n + 1)
    adj = np.minimum.accumulate(adj[::-1])[::-1]
    res = np.empty(n)
    res[order] = np.minimum(adj, 1)
    out[ok] = res
    return out


def read_runs(files, labels_func, csf_func, extra=None, csf_extra=None, log=print):
    """Stream every run once and keep what the analyses need.

    labels_func: merged atlas on the functional grid (3D int); csf_func: 3D bool CSF mask.
    For each run returns a dict with the header values, the voxels nonzero in every frame,
    the smoothed series at the atlas voxels (T x V float32, V = voxels with any label), the CSF
    series of the unsmoothed data, the global mean series, the temporal mean at the atlas voxels
    and over the whole grid, and the motion table. extra (3D bool) adds the smoothed series of
    further voxels (ts_extra) and csf_extra a second CSF series (csf_extra), for an atlas placed
    with a shift.
    """
    vox = labels_func > 0
    out = {}
    for key in sorted(files):
        bold, mot = files[key]
        data, aff, zooms = load_run(bold)
        nonzero = (data != 0).all(axis=-1)
        csf = data[csf_func & nonzero].mean(axis=0)
        glob = data[nonzero].mean(axis=0)
        sm = ndimage.gaussian_filter(data, sigma=smooth_sigma(zooms[:3]) + [0])
        out[key] = dict(shape=data.shape, zooms=tuple(float(z) for z in zooms), affine=aff,
                        nonzero=nonzero, ts=sm[vox].T.copy(), csf=csf, glob=glob,
                        tmean=data[vox].mean(axis=-1), tmean3d=data.mean(axis=-1),
                        motion=load_motion(mot))
        if extra is not None:
            out[key]["ts_extra"] = sm[extra].T.copy()
        if csf_extra is not None:
            out[key]["csf_extra"] = data[csf_extra & nonzero].mean(axis=0)
        del data, sm
        log(key, out[key]["shape"])
    return out


# Dual-regression group test (ica-no-sex-difference) --------------------------------------------
# TFCE as FSL randomise -T: H = 2, E = 0.5, 26-connectivity (FSL defaults). The height step is the
# map maximum over `steps`; 50 steps is a standard choice (FSL uses a finer step), which changes the
# TFCE values slightly and not which voxels are enhanced.
_G = {}
_ST26 = np.ones((3, 3, 3), bool)


def tfce_max(vals, pidx, box, steps=50):
    m = float(vals.max())
    if m <= 0:
        return 0.0
    vol = np.zeros(box, np.float32)
    vol[pidx] = vals
    out = np.zeros(box, np.float64)
    dh = m / steps
    for h in np.arange(1, steps + 1) * dh:
        lab, n = ndimage.label(vol >= h, _ST26)
        if n == 0:
            break
        sz = np.bincount(lab.ravel()).astype(float)
        sz[0] = 0
        out += (sz[lab] ** 0.5) * (h ** 2) * dh
    return float(out.max())


def tstats(DR, lab):
    """Two-sample t (pooled variance, as the randomise GLM) of group lab against the rest."""
    a, b = DR[lab], DR[~lab]
    na, nb = len(a), len(b)
    sp = ((na - 1) * a.var(0, ddof=1) + (nb - 1) * b.var(0, ddof=1)) / (na + nb - 2)
    return (a.mean(0) - b.mean(0)) / np.sqrt(sp * (1 / na + 1 / nb))


def _perm_chunk(ix):
    DR, perms, pidx, box, steps = (_G[k] for k in ("DR", "perms", "pidx", "box", "steps"))
    nc = DR.shape[1]
    tf = np.zeros((len(ix), nc, 2))
    tm = np.zeros((len(ix), nc, 2))
    for r, i in enumerate(ix):
        T = tstats(DR, perms[i])
        for c in range(nc):
            for j, sg in enumerate((1, -1)):
                tm[r, c, j] = (sg * T[c]).max()
                tf[r, c, j] = tfce_max(sg * T[c], pidx, box, steps)
    return tf, tm


def perm_null(DR, perms, pidx, box, steps=50, workers=3):
    """Maximum TFCE and maximum t per relabeling, component and direction (both signs)."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    _G.update(DR=DR, perms=perms, pidx=pidx, box=box, steps=steps)
    chunks = np.array_split(np.arange(len(perms)), max(1, workers * 4))
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        res = list(ex.map(_perm_chunk, chunks))
    return np.concatenate([r[0] for r in res]), np.concatenate([r[1] for r in res])
