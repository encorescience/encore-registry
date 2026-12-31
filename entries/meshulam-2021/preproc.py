"""Streaming and preprocessing of OpenNeuro ds003233 (snapshot 1.2.1) for Meshulam et al. (2021).

The dataset holds raw images, and the paper's preprocessing used FSL 6.0.1 and AFNI, which cannot be installed from
a locked Python environment. This module does the same steps with numpy, numba and SimpleITK. Labels M1 to M9 are
those of the opening comment of claims/meshulam-2021.yaml.

Steps for each run, and where each comes from:

1. Motion correction, rigid, to one reference volume. Methods, "fMRI preprocessing" (M1). Here a Gauss-Newton fit of
   each volume to the middle volume of the session's first run, in place of MCFLIRT (FEAT uses the middle volume of
   each run). Trilinear resampling.
2. Slice time correction (M1), to the middle of the TR, by windowed sinc, with the slice times of each run's JSON
   sidecar. The code's rough_match.fsf sets FSL's "interleaved" order (st = 5), which takes slices 0, 2, 4, ... as
   first; the sidecars say slices 1, 3, 5, ... came first. The sidecars are followed.
3. Gaussian smoothing, 6 mm FWHM (M1), within a brain mask of the run, normalised by the smoothed mask.
4. Registration, functional to T1 (rigid, mutual information; FEAT uses boundary-based registration) and T1 to MNI152
   (12-parameter affine: "affine transformed to a template brain (MNI 152)", Methods). A smooth demons warp added
   to the affine stands for the nonlinear warp of the paper's code (rough_match.fsf, slurm_warp.sh), as the variant M1
   names. Sampled at the 3 mm voxels of the code repository's masks.
5. High-pass filter, 100 s: FSL's Gaussian-weighted running-line fit, sigma = 100 / (2 TR) volumes (M1). It also takes
   out a linear trend ("linear detrending").
6. The six motion parameters and the mean regressed out (M1; slurm_3dTproject.sh, -polort 0 -ort).
7. Each voxel z-scored over the run, ddof 1 (M3, M5; the code's load functions). Voxels with no signal are 0, as in the
   code (nan_to_num).

The deposited runs hold no filler clips (README), so M3's reading (b), z-score the whole run and then trim, cannot be
run in full: reading (a) is the main result. The Methods also leave out the first 12 s of each video ("scan data collected
during fillers, as well as during the first 12 s of each video, were omitted from analysis"). The deposited runs still hold
them (the notebook's cell finding-video-trim), so the first 6 TRs of each video run are dropped and the rest is z-scored
again. Two variants are kept: the runs as deposited, and without the first 4 TRs, which matches the values the paper
published for its students best (the notebook's cell check-published-videos).
"""
from __future__ import annotations

import ctypes
import hashlib
import io
import json
import os
import re
import time
import urllib.request
import zipfile

import nibabel as nib
import numba as nb
import numpy as np
import pandas as pd
import SimpleITK as sitk
from isal import igzip
from scipy import ndimage

DATASET, VERSION = "ds003233", "1.2.1"          # openneuro:ds003233/1.2.1
CODE = ("https://raw.githubusercontent.com/me-sh/think_like_an_expert_paper/"
        "318c793/")                              # the paper's analysis code, masks/
TEMPLATEFLOW = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_"
TF_FILES = {   # S3 object versions; their MD5 are the git-annex keys of templateflow/tpl-MNI152NLin6Asym at 318c81a
    "head": "res-2_T1w.nii.gz?versionId=k17v4zc1SWAY0fKwyh0..k0xu4l60uUn",
    "brain_mask": "res-1_desc-brain_mask.nii.gz?versionId=dxhyzKHucdlItYKrWyu4smaops.DqfTM",
    "cortical_atlas": "atlas-HOCPA_res-2_probseg.nii.gz?versionId=N2Ltp9Y7QF4aqnC9dYAOtE7GSc4M1AJV",
}
TR = 2.0
CUT = 6                                         # TRs, the first 12 s of a video (Methods, Participants and stimuli)
VIDEO = [(0, CUT), (1, CUT), (0, 0), (0, 4)]    # versions of the video runs: (0 affine or 1 warp, TRs dropped at the start)
SOURCE_DATA = ("https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-021-22202-3/MediaObjects/"
               "41467_2021_22202_MOESM4_ESM.xlsx", "6e9965ab69758b6b2b61e3a761fd8d3d")      # the paper's Source Data, MD5
ROI_FILES = {"Angular gyrus": "Angular_G", "ACC": "Cingulate-ant", "Hippocampus": "Hippocampus",
             "Posterior STG": "STG-post", "Precuneus": "Precuneous_C", "Amygdala": "Amygdala",
             "Early auditory": "Heschls_G", "Early visual": "Intracalcarine_C"}      # M2; order of the paper's Table 2
ROIS = list(ROI_FILES)
VIDEOS = [(1, 5), (2, 3), (3, 4), (4, 4), (5, 5)]           # week, number of lecture segments (README; 21 in all)
SEGMENTS = [f"wk{w}_vid{v}" for w, n in VIDEOS for v in range(1, n + 1)]
RECAPS = [f"wk6_wk{w}recap" for w in range(1, 6)]
EXAM = "wk6_placement"
EXAM_SHIFT = -10                                # TRs added to the students' question times (an assumption: the notebook's
                                                # cells finding-exam-timing-offset and -shift give its basis)


# --- reading ------------------------------------------------------------------------------------------------------

def get(url: str, tries: int = 5) -> bytes:
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                data = r.read()
                want = r.headers.get("Content-Length")
            if want is None or len(data) == int(want):
                return data
        except Exception:
            if k == tries - 1:
                raise
        time.sleep(2 ** k)
    raise OSError(f"could not read {url}")


def list_files(tag: str = VERSION) -> pd.DataFrame:
    """The snapshot's files, with the address pinned to it (docs/archives/openneuro.md)."""
    q = f'{{ snapshot(datasetId: "{DATASET}", tag: "{tag}") {{ files(recursive: true) {{ filename size annexed id urls }} }} }}'
    req = urllib.request.Request("https://openneuro.org/crn/graphql", data=json.dumps({"query": q}).encode(),
                                 headers={"Content-Type": "application/json"})
    files = json.load(urllib.request.urlopen(req, timeout=120))["data"]["snapshot"]["files"]
    df = pd.DataFrame(files)
    df["url"] = [u[0] for u in df.urls]
    return df.set_index("filename")


def read_table(files, name):
    return pd.read_csv(io.BytesIO(get(files.url[name])), sep="\t")


def read_nifti(url: str):
    """A NIfTI file read into memory: header and values, as (x, y, z[, t]) in Fortran order."""
    raw = get(url)
    if raw[:2] == b"\x1f\x8b":
        raw = igzip.decompress(raw)
    hdr = nib.Nifti1Header(raw[:348])
    shape = hdr.get_data_shape()
    data = np.frombuffer(raw, hdr.get_data_dtype(), int(np.prod(shape)), int(hdr["vox_offset"])).reshape(shape, order="F")
    slope, inter = float(hdr["scl_slope"]), float(hdr["scl_inter"])
    if np.isfinite(slope) and slope != 0 and (slope, inter) != (1.0, 0.0):      # the T1 images are stored scaled
        data = (data * np.float32(slope) + np.float32(inter)).astype(np.float32)
    return hdr, data


def source_data():
    """The sheets of the paper's Source Data workbook, each {row: {column letter: value}}. Used for comparison only."""
    raw = get(SOURCE_DATA[0])
    assert hashlib.md5(raw).hexdigest() == SOURCE_DATA[1], "the Source Data file has changed"
    z = zipfile.ZipFile(io.BytesIO(raw))
    read = lambda name: z.read("xl/" + name).decode()
    words = [re.sub("<.*?>", "", s) for s in re.findall(r"<si>(.*?)</si>", read("sharedStrings.xml"), re.S)]
    out = {}
    for k, name in enumerate(re.findall(r'sheet name="(.*?)"', read("workbook.xml")), 1):
        rows = {}
        for col, row, attr, body in re.findall(r'<c r="([A-Z]+)(\d+)"(.*?)>(.*?)</c>', read(f"worksheets/sheet{k}.xml"), re.S):
            v = re.search("<v>(.*?)</v>", body)
            if v:
                rows.setdefault(int(row), {})[col] = words[int(v[1])] if 't="s"' in attr else float(v[1])
        out[name] = rows
    return out


def bold_name(sub, task):
    ses, name = task.split("_")
    return f"sub-{sub}/ses-{ses}/func/sub-{sub}_ses-{ses}_task-{name}_bold.nii.gz"


def t1_name(sub, ses):
    return f"sub-{sub}/ses-{ses}/anat/sub-{sub}_ses-{ses}_T1w.nii.gz"


class Space:
    """The 3 mm MNI grid of the paper's masks: the cortex mask, the eight ROIs, and the voxels the analysis uses."""

    def __init__(self):
        def mask(name):
            hdr, d = read_nifti(CODE + "masks/" + name)
            return hdr.get_best_affine(), np.asarray(d, float)
        self.affine, cortex = mask("MNI152_T1_3mm_cortex_mask.nii.gz")
        self.shape = cortex.shape
        self.cortex = cortex > 0.05                      # similarity_searchlight.py: load_boolean_mask(..., x > 0.05)
        self.rois = {r: mask(f"{f}_3mm_thr20_bin.nii.gz")[1] > 0 for r, f in ROI_FILES.items()}
        self.used = self.cortex | np.any(list(self.rois.values()), axis=0)
        self.ijk = np.argwhere(self.used)
        self.index = np.full(self.shape, -1)
        self.index[tuple(self.ijk.T)] = np.arange(len(self.ijk))
        self.xyz = self.ijk @ self.affine[:3, :3].T + self.affine[:3, 3]
        self.roi_idx = {r: self.index[m] for r, m in self.rois.items()}
        self.roi_union = np.unique(np.concatenate(list(self.roi_idx.values())))
        self.roi_sub = {r: np.searchsorted(self.roi_union, i) for r, i in self.roi_idx.items()}      # within the union


# --- registration -------------------------------------------------------------------------------------------------

LPS = np.diag([-1.0, -1.0, 1.0, 1.0])


def to_sitk(data, affine):
    img = sitk.GetImageFromArray(np.ascontiguousarray(np.asarray(data, np.float32).T))
    a = LPS @ affine
    zooms = np.linalg.norm(a[:3, :3], axis=0)
    img.SetSpacing(zooms.tolist())
    img.SetOrigin(a[:3, 3].tolist())
    img.SetDirection((a[:3, :3] / zooms).ravel().tolist())
    return img


def matrix_of(tx):
    """The 4 x 4 matrix (RAS mm, fixed to moving) of a linear SimpleITK transform."""
    o = np.array(tx.TransformPoint((0.0, 0.0, 0.0)))
    m = np.eye(4)
    m[:3, 3] = o
    for i in range(3):
        e = [0.0] * 3
        e[i] = 1.0
        m[:3, i] = np.array(tx.TransformPoint(e)) - o
    return LPS @ m @ LPS


def evened(d, affine):
    """An image with the coil's slow intensity gradient taken out (N4), and bright skin and vessels clipped."""
    img = to_sitk(np.maximum(d, 0), affine)
    small = coarse(img, 4.0)
    head = sitk.OtsuThreshold(small, 0, 1, 200)
    n4 = sitk.N4BiasFieldCorrectionImageFilter()
    n4.SetMaximumNumberOfIterations([40, 40, 40])
    n4.Execute(small + 1.0, head)
    field = np.exp(sitk.GetArrayFromImage(sitk.Resample(n4.GetLogBiasFieldAsImage(small), img, sitk.Transform(), sitk.sitkLinear, 0.0)))
    x = sitk.GetArrayFromImage(img) / field
    out = sitk.GetImageFromArray(np.clip(x, 0, np.percentile(x[x > np.percentile(x, 60)], 97)).astype(np.float32))
    out.CopyInformation(img)
    return out


def coarse(img, mm):
    """The image smoothed and resampled to `mm` voxels, so that each registration level is cheap."""
    size = [max(1, int(round(n * s / mm))) for n, s in zip(img.GetSize(), img.GetSpacing())]
    f = sitk.SmoothingRecursiveGaussian(img, mm / 2)
    return sitk.Resample(f, size, sitk.Transform(), sitk.sitkLinear, img.GetOrigin(), [mm] * 3, img.GetDirection(), 0.0)


def _method(frac=1.0, mask=None):
    r = sitk.ImageRegistrationMethod()
    r.SetMetricAsMattesMutualInformation(40)
    if frac < 1:
        r.SetMetricSamplingStrategy(r.REGULAR)
        r.SetMetricSamplingPercentage(frac, 1)
    if mask is not None:
        r.SetMetricFixedMask(mask)
    r.SetInterpolator(sitk.sitkLinear)
    return r


def _register(fixed, moving, tx, mm, mask=None, rate=1.0, frac=1.0, iters=100):
    """Mutual-information fit of `tx` (changed in place) at one resolution."""
    f, m = coarse(fixed, mm), coarse(moving, min(mm, 3.0))
    if mask is not None:
        mask = sitk.Resample(mask, f, sitk.Transform(), sitk.sitkNearestNeighbor, 0)
    r = _method(frac, mask)
    r.SetOptimizerAsRegularStepGradientDescent(rate, 1e-3, iters, 0.6)
    r.SetOptimizerScalesFromPhysicalShift()
    r.SetInitialTransform(tx, inPlace=True)
    r.Execute(f, m)
    return tx, r.GetMetricValue()


def _start(fixed, moving, shifts, tilts, mask=None):
    """A rigid start: the best of a grid of shifts up and down and forward and back, and of nodding tilts, about the
    alignment of the image centres, each scored by mutual information at 8 mm, the best three then fitted."""
    f, m = coarse(fixed, 8.0), coarse(moving, 8.0)
    if mask is not None:
        mask = sitk.Resample(mask, f, sitk.Transform(), sitk.sitkNearestNeighbor, 0)
    init = sitk.Euler3DTransform(sitk.CenteredTransformInitializer(f, m, sitk.Euler3DTransform(),
                                                                   sitk.CenteredTransformInitializerFilter.GEOMETRY))
    base, tried = np.array(init.GetTranslation()), []
    for tilt in tilts:
        for dz in shifts:
            for dy in (-20, 0, 20):
                t = sitk.Euler3DTransform(init)
                t.SetRotation(np.radians(tilt), 0, 0)
                t.SetTranslation((base + [0, dy, dz]).tolist())
                r = _method(1.0, mask)
                r.SetInitialTransform(t)
                tried.append((r.MetricEvaluate(f, m), len(tried), t))
    tried.sort(key=lambda v: v[:2])
    fitted = [_register(fixed, moving, sitk.Euler3DTransform(t), 6.0, mask, rate=4.0) for _, _, t in tried[:3]]
    return min(fitted, key=lambda v: v[1])[0]


def template():
    h, head = read_nifti(TEMPLATEFLOW + TF_FILES["head"])
    b, brain = read_nifti(TEMPLATEFLOW + TF_FILES["brain_mask"])
    head_img = to_sitk(head, h.get_best_affine())
    brain_img = sitk.Resample(to_sitk(brain, b.get_best_affine()), head_img, sitk.Transform(), sitk.sitkNearestNeighbor)
    brain_img = sitk.Cast(brain_img > 0.5, sitk.sitkUInt8)
    return head_img, brain_img


def register_anatomy(files, sub, space, nonlinear=True):
    """T1 to MNI for one participant. Returns the affine (MNI mm to T1 mm), the T1 positions of the analysed voxels under
    the affine and under affine plus warp, and checks, with the T1 on the 3 mm grid."""
    xyz = space.xyz
    sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)
    head, brain = template()
    ses = "wk6" if sub.startswith("s2") else "wk2"         # the 1 mm T1 (README: ses-wk2 students, ses-wk6 experts)
    h, d = read_nifti(files.url[t1_name(sub, ses)])
    t1 = evened(d, h.get_best_affine())
    inside = sitk.GetArrayFromImage(brain) > 0
    ref = sitk.GetArrayFromImage(head)[inside]

    def similarity(t):
        w = sitk.GetArrayFromImage(sitk.Resample(t1, head, t, sitk.sitkLinear, 0.0))[inside]
        return float(np.corrcoef(ref, w)[0, 1])
    # the skull and the air around it are in the first fits, so that the brain's edge is not matched to the skull's;
    # three starting sizes are fitted, and the one whose brain correlates best with the template is kept
    wide = sitk.BinaryDilate(brain, [12, 12, 12])
    first = _start(head, t1, range(-60, 61, 15), (-20, 0, 20), wide)
    fits = []
    for size in (0.9, 1.0, 1.1):
        t = sitk.AffineTransform(3)
        t.SetCenter(first.GetCenter())
        t.SetMatrix((np.array(first.GetMatrix()) * size).tolist())
        t.SetTranslation(first.GetTranslation())
        _register(head, t1, t, 6.0, wide, rate=4.0)
        _register(head, t1, t, 4.0, sitk.BinaryDilate(brain, [5, 5, 5]), rate=1.0)
        fits.append((similarity(t), size, t))
    fits.sort(key=lambda v: -v[0])
    tx = fits[0][2]
    _register(head, t1, tx, 3.0, sitk.BinaryDilate(brain, [2, 2, 2]), rate=0.5, frac=0.5)
    out = {"sub": sub, "affine": matrix_of(tx)}
    out["r_starts"] = [round(v[0], 3) for v in sorted(fits, key=lambda v: v[1])]
    out["r_affine"] = similarity(tx)
    grid = to_sitk(np.zeros(space.shape), space.affine)
    out["t1_grid"] = sitk.GetArrayFromImage(sitk.Resample(t1, grid, tx, sitk.sitkLinear, 0.0)).T
    lps = xyz * [-1, -1, 1]
    out["pos_affine"] = (np.c_[xyz, np.ones(len(xyz))] @ out["affine"].T)[:, :3].astype(np.float32)
    if nonlinear:
        # a smooth displacement field on the 3 mm grid: symmetric demons between the brains, at 6 and then 3 mm
        f3 = coarse(head, 3.0)
        inner = sitk.Cast(sitk.Resample(sitk.BinaryDilate(brain, [1, 1, 1]), f3, sitk.Transform(), sitk.sitkNearestNeighbor, 0), sitk.sitkFloat32)
        fix = f3 * inner
        mov = sitk.HistogramMatching(sitk.Resample(coarse(t1, 2.0), f3, tx, sitk.sitkLinear, 0.0) * inner, fix, 256, 12, True)
        field = None
        for mm, iters in ((6.0, 60), (3.0, 40)):
            d = sitk.FastSymmetricForcesDemonsRegistrationFilter()
            d.SetNumberOfIterations(iters)
            d.SetStandardDeviations(2.0)                   # of the field, in voxels
            a, b = (coarse(fix, mm), coarse(mov, mm)) if mm > 3 else (fix, mov)
            field = d.Execute(a, b) if field is None else d.Execute(a, b, sitk.Resample(field, a))
        warp = sitk.DisplacementFieldTransform(sitk.Cast(field, sitk.sitkVectorFloat64))
        full = sitk.CompositeTransform(3)
        full.AddTransform(tx)
        full.AddTransform(warp)                            # applied first: MNI, then the field, then the affine
        out["r_warp"] = similarity(full)
        out["pos_warp"] = (np.array([full.TransformPoint(p) for p in lps.tolist()]) * [-1, -1, 1]).astype(np.float32)
    # the brain in T1 space, for the functional registration
    inv = tx.GetInverse()
    out["t1_ses"] = ses
    out["brain_t1"] = np.packbits(sitk.GetArrayFromImage(sitk.Resample(brain, t1, inv, sitk.sitkNearestNeighbor, 0)).astype(bool))
    return out


def register_function(files, sub, ses, epi, epi_affine, anat):
    """The session's functional reference to the 1 mm T1: rigid. Starts from the session's own low-resolution T1,
    which shares the functional images' scanner coordinates, when there is one."""
    h, d = read_nifti(files.url[t1_name(sub, anat["t1_ses"])])
    t1 = evened(d, h.get_best_affine())
    shape = tuple(reversed(t1.GetSize()))
    brain = np.unpackbits(anat["brain_t1"], count=int(np.prod(shape))).reshape(shape)
    mask = sitk.GetImageFromArray(brain.astype(np.uint8))
    mask.CopyInformation(t1)
    wide = sitk.BinaryDilate(mask, [4, 4, 4])
    tx = sitk.Euler3DTransform()
    centre = [float(v) for v in np.array(t1.TransformContinuousIndexToPhysicalPoint([s / 2 for s in t1.GetSize()]))]
    tx.SetCenter(centre)
    start = "same session"
    epi_img = to_sitk(epi, epi_affine)
    if ses != anat["t1_ses"]:
        name = t1_name(sub, ses)
        if name in files.index:
            h2, d2 = read_nifti(files.url[name])
            low = evened(d2, h2.get_best_affine())
            tx = _start(t1, low, range(-30, 31, 15), (-10, 0, 10), wide)
            _register(t1, low, tx, 3.0, wide, rate=0.5, frac=0.5)
            start = "session T1"
        else:
            tx = _start(t1, epi_img, range(-60, 61, 15), (-20, 0, 20), wide)
            start = "search"
    before, fits = matrix_of(tx), []
    # fitted from that start and from the best of a grid of starts, first with the skull and scalp in view, then on the
    # contrast inside the brain alone; the better fit of the two is kept
    other = _start(t1, epi_img, range(-30, 31, 15), (-10, 0, 10), wide)
    for name, t in ((start, tx), ("search", other)):
        _register(t1, epi_img, t, 3.0, wide, rate=0.5)
        _, metric = _register(t1, epi_img, t, 2.5, mask, rate=0.5)
        fits.append((metric, name, t))
    metric, start, tx = min(fits, key=lambda v: v[0])
    after = matrix_of(tx)
    # displacement the last step made at the brain's centre, in mm
    c = np.r_[np.array(centre) * [-1, -1, 1], 1]
    return after, metric, start, float(np.linalg.norm((after @ c - before @ c)[:3]))


# --- motion correction, slice timing, smoothing, sampling --------------------------------------------------------

@nb.njit(fastmath=True, cache=False)
def _sample(vol, m, pts, out):
    """Trilinear values of vol[z, y, x] at m @ (x, y, z) for the reference voxels pts; 0 outside."""
    nz, ny, nx = vol.shape
    for i in range(pts.shape[0]):
        x, y, z = pts[i, 0], pts[i, 1], pts[i, 2]
        u = m[0, 0] * x + m[0, 1] * y + m[0, 2] * z + m[0, 3]
        v = m[1, 0] * x + m[1, 1] * y + m[1, 2] * z + m[1, 3]
        w = m[2, 0] * x + m[2, 1] * y + m[2, 2] * z + m[2, 3]
        if w < 0 and w > -1:            # hold the end slices for shifts under one voxel
            w = 0.0
        if w > nz - 1 and w < nz:
            w = nz - 1.0
        i0, j0, k0 = int(np.floor(u)), int(np.floor(v)), int(np.floor(w))
        if k0 == nz - 1 and w == nz - 1:
            k0 -= 1
        if i0 < 0 or j0 < 0 or k0 < 0 or i0 >= nx - 1 or j0 >= ny - 1 or k0 >= nz - 1:
            out[i] = 0.0
            continue
        a, b, c = u - i0, v - j0, w - k0
        out[i] = ((1 - c) * ((1 - b) * ((1 - a) * vol[k0, j0, i0] + a * vol[k0, j0, i0 + 1])
                             + b * ((1 - a) * vol[k0, j0 + 1, i0] + a * vol[k0, j0 + 1, i0 + 1]))
                  + c * ((1 - b) * ((1 - a) * vol[k0 + 1, j0, i0] + a * vol[k0 + 1, j0, i0 + 1])
                         + b * ((1 - a) * vol[k0 + 1, j0 + 1, i0] + a * vol[k0 + 1, j0 + 1, i0 + 1])))


@nb.njit(fastmath=True, cache=False)
def _smooth(vol, k, tmp, out):
    """Separable smoothing of vol[z, y, x] with the half kernel k (k[0] the centre); zeros beyond the edges."""
    nz, ny, nx = vol.shape
    r = len(k) - 1
    for z in range(nz):
        for y in range(ny):
            for x in range(nx):
                s = k[0] * vol[z, y, x]
                for d in range(1, r + 1):
                    if x - d >= 0:
                        s += k[d] * vol[z, y, x - d]
                    if x + d < nx:
                        s += k[d] * vol[z, y, x + d]
                out[z, y, x] = s
    for z in range(nz):
        for y in range(ny):
            for x in range(nx):
                tmp[z, y, x] = k[0] * out[z, y, x]
            for d in range(1, r + 1):
                if y - d >= 0:
                    for x in range(nx):
                        tmp[z, y, x] += k[d] * out[z, y - d, x]
                if y + d < ny:
                    for x in range(nx):
                        tmp[z, y, x] += k[d] * out[z, y + d, x]
    for z in range(nz):
        for y in range(ny):
            for x in range(nx):
                out[z, y, x] = k[0] * tmp[z, y, x]
            for d in range(1, r + 1):
                if z - d >= 0:
                    for x in range(nx):
                        out[z, y, x] += k[d] * tmp[z - d, y, x]
                if z + d < nz:
                    for x in range(nx):
                        out[z, y, x] += k[d] * tmp[z + d, y, x]


def half_kernel(fwhm_vox):
    s = fwhm_vox / np.sqrt(8 * np.log(2))
    k = np.exp(-np.arange(int(np.ceil(3.5 * s)) + 1) ** 2 / (2 * s * s))
    return (k / (k[0] + 2 * k[1:].sum())).astype(np.float32)


@nb.njit(fastmath=True, cache=False)
def _accumulate(vals, ref, jac, g):
    """J' (gain * vals - ref), with the gain that matches the two."""
    a = b = 0.0
    for i in range(len(ref)):
        a += vals[i] * ref[i]
        b += vals[i] * vals[i]
    gain = a / b if b > 0 else 1.0
    g[:] = 0
    for i in range(len(ref)):
        e = gain * vals[i] - ref[i]
        for j in range(6):
            g[j] += jac[i, j] * e


def rigid(p, centre):
    """The 4 x 4 matrix, in voxel units, of rotations p[3:] (radians) about `centre` and translations p[:3]."""
    a, b, c = p[3:]
    rx = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
    ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
    rz = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
    m = np.eye(4)
    m[:3, :3] = rz @ ry @ rx
    m[:3, 3] = centre - m[:3, :3] @ centre + p[:3]
    return m


def parameters(m, centre):
    r = m[:3, :3]
    b = -np.arcsin(np.clip(r[2, 0], -1, 1))
    a = np.arctan2(r[2, 1], r[2, 2])
    c = np.arctan2(r[1, 0], r[0, 0])
    return np.r_[m[:3, 3] - centre + r @ centre, a, b, c]


class Motion:
    """Rigid fit of volumes to a reference by inverse-compositional Gauss-Newton (voxels are 3 mm cubes)."""

    def __init__(self, ref, mask):
        self.k = half_kernel(4.0 / 3.0)                 # light smoothing of both, 4 mm (a choice of this module)
        self.tmp = np.empty(ref.shape, np.float32)
        r = np.empty(ref.shape, np.float32)
        _smooth(ref.astype(np.float32), self.k, self.tmp, r)
        gz, gy, gx = np.gradient(r)
        z, y, x = np.nonzero(mask)
        keep = (z > 0) & (z < ref.shape[0] - 1)
        z, y, x = z[keep][::2], y[keep][::2], x[keep][::2]
        self.pts = np.c_[x, y, z].astype(np.float32)
        self.centre = self.pts.mean(0).astype(float)
        self.ref = r[z, y, x]
        g = np.c_[gx[z, y, x], gy[z, y, x], gz[z, y, x]]
        q = self.pts - self.centre
        self.jac = np.c_[g, g[:, 2] * q[:, 1] - g[:, 1] * q[:, 2], g[:, 0] * q[:, 2] - g[:, 2] * q[:, 0],
                         g[:, 1] * q[:, 0] - g[:, 0] * q[:, 1]].astype(np.float32)
        self.hinv = np.linalg.inv(self.jac.T.astype(float) @ self.jac)
        self.sm = np.empty(ref.shape, np.float32)
        self.vals = np.empty(len(self.pts), np.float32)

    def fit(self, vol, m, max_iter=20, tol=5e-3):
        _smooth(vol, self.k, self.tmp, self.sm)
        g = np.empty(6)
        for it in range(max_iter):
            _sample(self.sm, m, self.pts, self.vals)
            _accumulate(self.vals, self.ref, self.jac, g)
            dp = self.hinv @ g * (1.0 if it < 4 else 0.5)      # shorter steps when the fit has begun to swing
            m = m @ np.linalg.inv(rigid(dp, self.centre))
            if np.abs(dp[:3]).max() < tol and np.abs(dp[3:]).max() * 25 < tol:
                break
        return m, it + 1


def slice_weights(times, half=4):
    """Hanning-windowed sinc weights that move each slice's samples to the middle of the TR (FSL's reference)."""
    w = np.zeros((len(times), 2 * half + 1), np.float32)
    for z, s in enumerate(times):
        shift = (TR / 2 - s) / TR                       # target time minus sampled time, in TRs
        k = np.arange(-half, half + 1)
        v = np.sinc(shift - k) * (0.5 + 0.5 * np.cos(np.pi * np.clip((shift - k) / (half + 1), -1, 1)))
        w[z] = v / v.sum()
    return w


@nb.njit(fastmath=True, cache=False)
def _slice_time(data, w, t, out):
    n, nz, ny, nx = data.shape
    half = (w.shape[1] - 1) // 2
    out[:] = 0
    for z in range(nz):
        for j in range(-half, half + 1):
            s = min(max(t + j, 0), n - 1)               # hold the end volumes
            f = w[z, j + half]
            for y in range(ny):
                for x in range(nx):
                    out[z, y, x] += f * data[s, z, y, x]


def highpass_matrix(n, sigma):
    """I minus FSL's Gaussian-weighted running-line fit (fslmaths -bptf)."""
    t = np.arange(n, dtype=float)
    d = t[None] - t[:, None]
    w = np.exp(-0.5 * (d / sigma) ** 2) * (np.abs(d) <= int(3 * sigma))
    a, b, c = w.sum(1), (w * d).sum(1), (w * d * d).sum(1)
    fit = w * (c[:, None] - b[:, None] * d) / (a * c - b * b)[:, None]
    return np.eye(n) - fit


def brain_mask(mean):
    """Voxels of a mean functional volume above 30% of its typical brain value: largest piece, filled, grown by one."""
    top = np.percentile(mean, 98)
    typical = np.median(mean[mean > 0.2 * top])
    m = ndimage.binary_opening(mean > 0.3 * typical)
    lab, n = ndimage.label(m)
    if n > 1:
        m = lab == 1 + np.argmax(ndimage.sum(m, lab, range(1, n + 1)))
    return ndimage.binary_dilation(ndimage.binary_fill_holes(m))


def preprocess_run(data, times, motion, m0, positions):
    """One run: `data` (x, y, z, t) int16. `positions` are lists of functional voxel coordinates, one per warp, to
    sample. Returns the z-scored series (time by voxel) for each, the motion parameters, and counts."""
    n = data.shape[3]
    vols = data.T                                       # t, z, y, x: C order, no copy
    grid = np.stack(np.meshgrid(*[np.arange(s) for s in vols.shape[1:]], indexing="ij"), -1).reshape(-1, 3)[:, ::-1].astype(np.float32)
    moved = np.empty(vols.shape, np.float32)
    par = np.empty((n, 6))
    mats = [None] * n
    iters = np.zeros(n, int)
    order = list(range(n // 2, n)) + list(range(n // 2 - 1, -1, -1))        # from the middle outwards
    m = m0
    for t in order:
        if t == n // 2 - 1:
            m = mats[n // 2]
        v = vols[t].astype(np.float32)
        m, iters[t] = motion.fit(v, m)
        mats[t] = m
        par[t] = parameters(m, motion.centre)
        _sample(v, m, grid, moved[t].reshape(-1))
    mean = moved.mean(0)
    mask = brain_mask(mean).astype(np.float32)
    k = half_kernel(6.0 / 3.0)
    tmp, sm, st = (np.empty(mask.shape, np.float32) for _ in range(3))
    weight = np.empty(mask.shape, np.float32)
    _smooth(mask, k, tmp, weight)
    covered = [None] * len(positions)
    norm = [np.empty(len(p), np.float32) for p in positions]
    eye = np.eye(4)
    for i, p in enumerate(positions):
        _sample(weight, eye, p, norm[i])
        covered[i] = norm[i] > 0.25
        norm[i] = np.where(covered[i], norm[i], 1.0).astype(np.float32)
    series = [np.empty((n, len(p)), np.float32) for p in positions]
    w = slice_weights(times)
    for t in range(n):
        _slice_time(moved, w, t, st)
        st *= mask
        _smooth(st, k, tmp, sm)
        for i, p in enumerate(positions):
            _sample(sm, eye, p, series[i][t])
            series[i][t] /= norm[i]
    x = np.c_[np.ones(n), par - par.mean(0)]
    x[:, 1:] /= np.maximum(x[:, 1:].std(0), 1e-12)
    clean = ((np.eye(n) - x @ np.linalg.pinv(x)) @ highpass_matrix(n, 100 / (2 * TR))).astype(np.float32)
    out = []
    for i in range(len(positions)):
        level = series[i].mean(0)
        y = clean @ (series[i] - level)
        sd = y.std(0, ddof=1)
        good = covered[i] & (sd > 0)
        y -= y.mean(0)
        y /= np.where(good, sd, 1)
        y[:, ~good] = 0
        out.append(y)
    step = np.diff(par, axis=0) * np.r_[3.0, 3.0, 3.0, 50.0, 50.0, 50.0]      # mm; rotations on a 50 mm sphere
    qc = {"trs": n, "fd": float(np.abs(step).sum(1).mean()), "uncovered": [int((~c).sum()) for c in covered],
          "iterations": float(iters.mean()), "unconverged": int((iters == 20).sum()),
          "largest_shift_mm": float(np.abs(par[:, :3]).max() * 3),
          "tsnr": float(np.median(level[covered[-1]] / np.maximum(series[-1].std(0)[covered[-1]], 1e-6)))}
    return out, par, qc, mats[n // 2]


def bins(z, trs):
    """Means over non-overlapping bins of `trs` time points; a last partial bin is dropped (M4)."""
    n = len(z) // trs
    return z[:n * trs].reshape(n, trs, -1).mean(1)


def again(z):
    """A series (time by voxel) z-scored once more, after TRs were dropped; voxels without signal stay 0."""
    z = z - z.mean(0)
    sd = z.std(0, ddof=1)
    return np.divide(z, sd, out=np.zeros_like(z), where=sd > 0)


def session_reference(data):
    """The motion reference of a session, the middle volume of its first run, and a sharper image for the registration:
    the mean of 40 volumes of that run fitted to it."""
    ref = data[..., data.shape[3] // 2].T.astype(np.float32)
    motion = Motion(ref, brain_mask(ref))
    grid = np.stack(np.meshgrid(*[np.arange(s) for s in ref.shape], indexing="ij"), -1).reshape(-1, 3)[:, ::-1].astype(np.float32)
    acc, buf = np.zeros(ref.size), np.empty(ref.size, np.float32)
    for t in np.linspace(0, data.shape[3] - 1, 40).astype(int):
        v = data[..., t].T.astype(np.float32)
        m, _ = motion.fit(v, np.eye(4))
        _sample(v, m, grid, buf)
        acc += buf
    return motion, (acc / 40).reshape(ref.shape)


def process_session(files, sub, ses, anat, space):
    """All runs of one session. Per run: the pattern of each 30 s bin of a video, over the voxels of `space.used`, and each
    ROI's mean series, for every version in VIDEO; the ROI voxels' series at every TR (affine, as deposited). For the exam, the series in place of the bins, so that the question times can be checked: of
    all voxels for the affine and of the ROI voxels for the warp, with the warp's question patterns over all voxels. The registered functional reference is kept on the whole 3 mm grid, for the overlays."""
    sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)
    names = [t for t in SEGMENTS + RECAPS + [EXAM] if t.startswith(ses + "_") and bold_name(sub, t) in files.index]
    out, motion, m = {}, None, np.eye(4)
    for task in names:
        t0 = time.time()
        hdr, data = read_nifti(files.url[bold_name(sub, task)])
        side = json.loads(get(files.url[bold_name(sub, task).replace(".nii.gz", ".json")]))
        t1 = time.time()
        if motion is None:
            aff = hdr.get_best_affine()
            motion, mean = session_reference(data)
            even = sitk.GetArrayFromImage(evened(mean.T, aff))      # the coil's gradient misleads the registration
            t1_epi, metric, start, moved = register_function(files, sub, ses, even.T, aff, anat)
            inv = np.linalg.inv(aff) @ t1_epi
            positions = [(np.c_[anat[k], np.ones(len(anat[k]))] @ inv.T)[:, :3].astype(np.float32)
                         for k in ("pos_affine", "pos_warp") if k in anat]
            epi_mni = np.empty(len(positions[0]), np.float32)
            _sample(np.ascontiguousarray(even), np.eye(4), positions[0], epi_mni)
            whole = np.argwhere(np.ones(space.shape, bool))
            to_epi = inv @ anat["affine"] @ space.affine
            epi_grid = np.empty(len(whole), np.float32)
            _sample(np.ascontiguousarray(even), np.eye(4), (np.c_[whole, np.ones(len(whole))] @ to_epi.T)[:, :3].astype(np.float32), epi_grid)
        else:
            shift = np.linalg.inv(hdr.get_best_affine()) @ aff      # when the grid moved within the session
            m = shift if not np.allclose(shift, np.eye(4), atol=1e-3) else m
        z, par, qc, m = preprocess_run(data, side["SliceTiming"], motion, m, positions)
        del data
        r = {"qc": {**qc, "sub": sub, "task": task, "metric": metric, "start": start, "moved_mm": moved,
                    "read_s": t1 - t0, "work_s": time.time() - t1}, "epi": epi_mni, "epi_grid": epi_grid.reshape(space.shape)}
        means = lambda a: np.stack([a[:, i].mean(1) for i in space.roi_idx.values()], 1)
        if task == EXAM:
            r["roi_mean"] = [means(a) for a in z]
            r["series"] = [z[0].astype(np.float16), z[1][:, space.roi_union].astype(np.float16)]
            t = read_table(files, "sourcedata/exam_timing.tsv").query("participant_id == @sub").sort_values("question")
            r["questions_warp"] = question_patterns(z[1], t.response_onset_TR, t.response_offset_TR, EXAM_SHIFT if sub < "s2" else 0)
        else:
            r["pattern"], r["roi_mean"] = [], []
            for w, drop in VIDEO:
                a = again(z[w][drop:]) if drop else z[w]
                r["pattern"].append(bins(a, 15).astype(np.float16))
                r["roi_mean"].append(means(a))
            r["roi_series"] = z[0][:, space.roi_union].astype(np.float16)
        out[task] = r
    return sub, ses, out


# --- the whole dataset --------------------------------------------------------------------------------------------

_STATE = {}


def _init(files, space, anats):
    _STATE.update(files=files, space=space, anats=anats)


def _anatomy(sub):
    return register_anatomy(_STATE["files"], sub, _STATE["space"])


def _session(job):
    sub, ses = job
    return process_session(_STATE["files"], sub, ses, _STATE["anats"][sub], _STATE["space"])


def pool_map(func, jobs, files, space, anats=None, workers=4):
    """Run one job per participant or session in `workers` processes, one linear-algebra thread each, and yield the
    results as they finish."""
    import multiprocessing as mp
    keep = {k: os.environ.get(k) for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")}
    os.environ.update({k: "1" for k in keep})
    try:
        with mp.get_context("spawn").Pool(workers, _init, (files, space, anats)) as pool:
            yield from pool.imap_unordered(func, jobs, chunksize=1)
    finally:
        for k, v in keep.items():
            os.environ.pop(k) if v is None else os.environ.__setitem__(k, v)


def sessions_of(files, sub):
    return sorted({n.split("/")[1][4:] for n in files.index if n.startswith(f"sub-{sub}/") and n.endswith("_bold.nii.gz")})


def assemble(sessions, space, students, experts):
    """The runs of every session as arrays, students first and then, for the recaps, experts; missing runs are NaN.
    patterns[v][task]: participant, 30 s bin, voxel, and roi_mean[v][task]: participant, TR, ROI, for version v of VIDEO;
    roi_series[task]: participant, TR, ROI voxel (affine);
    exam[participant]: the exam's series for each w, its ROI means and the warp's question patterns; epi: each session's functional reference over the
    analysed voxels; epi_grid: the same on the whole grid. `sessions` is emptied as it is read."""
    patterns, roi_mean, roi_series, exam, qc, epi, epi_grid = [{} for _ in VIDEO], [{} for _ in VIDEO], {}, {}, [], {}, {}
    for (s, ses), runs in sessions.items():
        first = next(iter(runs.values()))
        epi[s, ses], epi_grid[s, ses] = first["epi"], first["epi_grid"]
        qc += [r["qc"] for r in runs.values()]
        if EXAM in runs:
            r = runs.pop(EXAM)
            exam[s] = {k: r[k] for k in ("series", "roi_mean", "questions_warp")}

    def stack(parts):
        first = next(a for a in parts if a is not None)
        gap = np.full(first.shape, np.nan, first.dtype)
        return np.stack([gap if a is None else a for a in parts])
    for task in SEGMENTS + RECAPS:
        ses = task.split("_")[0]
        people = students + (experts if ses == "wk6" else [])
        runs = [sessions.get((s, ses), {}).pop(task, None) for s in people]
        for v in range(len(VIDEO)):
            patterns[v][task] = stack([None if r is None else r["pattern"][v] for r in runs])
            roi_mean[v][task] = stack([None if r is None else r["roi_mean"][v] for r in runs])
        roi_series[task] = stack([None if r is None else r["roi_series"] for r in runs])
        del runs
        try:                                            # give the freed memory back, so that both copies are never held (Linux)
            ctypes.CDLL("libc.so.6").malloc_trim(0)
        except (OSError, AttributeError):
            pass
    return patterns, roi_mean, roi_series, exam, pd.DataFrame(qc), epi, epi_grid


def question_patterns(series, on, off, shift=0, skip=4):
    """Mean pattern of each exam question: from its start plus 8 s (4 TRs) up to, not including, its end TR (M5). `shift`
    is added to the times of the timing file, in TRs."""
    on, off = np.asarray(on) + shift + skip, np.asarray(off) + shift
    assert on.min() >= 0 and off.max() <= len(series) and (off > on).all()
    return np.stack([series[a:b].astype(np.float32).mean(0) for a, b in zip(on, off)])


def harvard_oxford(space, names):
    """Harvard-Oxford cortical regions at more than 20% probability on the 3 mm grid (M2, M9), from TemplateFlow's copy
    of the atlas: 2 mm probability maps, numbered as in tpl-MNI152NLin6Asym_atlas-HOCPA_dseg.tsv."""
    hdr, prob = read_nifti(TEMPLATEFLOW + TF_FILES["cortical_atlas"])
    ijk = np.argwhere(np.ones(space.shape, bool)) @ space.affine[:3, :3].T + space.affine[:3, 3]
    inv = np.linalg.inv(hdr.get_best_affine())
    at = (ijk @ inv[:3, :3].T + inv[:3, 3]).T
    return {n: ndimage.map_coordinates(np.asarray(prob[..., k - 1], float), at, order=1).reshape(space.shape) > 0.2
            for n, k in names.items()}
