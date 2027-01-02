"""Loading and analysis of OPENNEURO:ds005009 (Reddy et al. 2024, doi:10.1093/cercor/bhae273).

The paper's tools (AFNI 23.2.12, FSL 6.0.7.2) cannot be installed from a Python lock file, so their
methods are written here. Where each part comes from:

- realign: rigid realignment of echo 1 to the scan's Single Band reference (Methods, Functional MRI
  preprocessing; AFNI 3dvolreg). Least squares, cubic interpolation.
- shift_map, unwarp: distortion correction from the field map (Methods; fsl_prepare_fieldmap and
  fugue). Used only for what the dataset does not hold already corrected (echo images).
- gls: 3dREMLfit, that is, restricted maximum likelihood of an ARMA(1,1) noise model per voxel on
  AFNI's default grid (a from 0 to 0.8, b from -0.8 to 0.8, step 0.1, lag-1 correlation not
  negative), noise independent between runs (Methods, Subject-level model; x.GLM_REML_ICA.sh).
- design: x.GLM_REML_ICA.sh, run by run Legendre polynomials to order 4, motion, rejected components
  padded with zeros, and the task.
- bbr: boundary-based registration, the method of FSL's epi_reg (Methods, Whole-brain analysis), on the
  functional image unwarped with the field map, as the paper's "epi_reg with field map unwarping". Direction
  -y: the scans' metadata give it (j-), and the authors' script (PreProc_BRAIN, x.PreProc_TissueReg_func2anat_fmap.sh)
  says to try y and -y and keep the one that registers better, which is -y here (notebook, finding-distortion-direction).
- y_warp, inverse_shift: that unwarping as a displacement field, so that maps are interpolated once (applywarp).
- anat_to_mni: ANTs affine and SyN in place of flirt and fnirt (a deviation: fnirt is not in Python).
- mema: port of the one-sample path of AFNI's 3dMEMA.R (rmaB, AFNI_23.2.12) with the options of
  x.GLM_Group_WholeBrain.sh (-max_zeros 0.25 -model_outliers, Knapp-Hartung on by default).
- tfce, randomise: FSL randomise -1 -T -n 1024 (x.GLM_Group_Brainstem.sh): H = 2, E = 0.5,
  neighbours by faces (randomise's default), steps of a hundredth of the observed maximum, all 1024
  sign flips of ten subjects.
- smoothness, clustsim: 3dFWHMx and 3dClustSim.

Rounding. numpy, OpenBLAS and numba choose their instructions by the processor, so the last digits of a sum differ between
machines. Motion correction, registration and the choice of a noise model per voxel pass such differences on to the maps, and
voxel counts near a threshold then change although every seed is fixed. PINNED makes all three use the same instructions
(AVX2 and FMA) on every machine. It works only when this module is imported before numpy.
"""
import os, sys
PINNED = dict(OPENBLAS_CORETYPE="Haswell", OPENBLAS_L2_SIZE="2048", NUMBA_CPU_NAME="haswell", NUMBA_CPU_FEATURES="",
              NPY_DISABLE_CPU_FEATURES="AVX512F AVX512CD AVX512_KNL AVX512_KNM AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR")
if "numpy" in sys.modules and any(os.environ.get(k) != v for k, v in PINNED.items()):
    raise ImportError("import sensory before numpy, so that the instruction set can be fixed")
os.environ.update(PINNED)
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS",
           "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_k, "1")
import bz2, gzip, hashlib, io, json, math, resource, tarfile, tempfile, time, zlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import pandas as pd
import requests
import nibabel as nib
import numba as nb
from scipy import ndimage, optimize, stats, fft as sfft
from nibabel.affines import apply_affine

DATASET, TAG = "ds005009", "1.0.0"
TR, NDROP, NVOL = 2.2, 10, 225
STIMS = {"RH": "righthand", "LH": "lefthand", "RF": "rightfoot"}
HAND = [f"sub-{i:02d}" for i in range(1, 11)]
FOOT = [f"sub-{i:02d}" for i in range(6, 16)]
SUBJECTS = {"RH": HAND, "LH": HAND, "RF": FOOT}
ALL = [f"sub-{i:02d}" for i in range(1, 16)]

# ---------------------------------------------------------------- reading
_files = None
_session = requests.Session()


def _http(url, headers=None, tries=5, post=None):
    for i in range(tries):
        try:
            r = _session.post(url, json=post, timeout=120) if post else \
                _session.get(url, headers=headers, timeout=120)
            r.raise_for_status()
            return r
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(2 ** i)


def files():
    """Files of the pinned snapshot: path -> {size, id, url}."""
    global _files
    if _files is None:
        q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, TAG))
        d = _http("https://openneuro.org/crn/graphql", post={"query": q}).json()
        _files = {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
                  for f in d["data"]["snapshot"]["files"] if not f["directory"]}
    return _files


def fetch(path, parts=4):
    """One file of the snapshot, into memory, checked against its size."""
    f = files()[path]
    url, size = f["url"], f["size"]
    if size < 2 ** 22:
        b = _http(url).content
    else:
        step = size // parts + 1
        with ThreadPoolExecutor(parts) as ex:
            b = b"".join(ex.map(lambda a: _http(
                url, {"Range": f"bytes={a}-{min(size, a + step) - 1}"}).content, range(0, size, step)))
    assert len(b) == size, path
    return b


def nifti(b):
    return nib.Nifti1Image.from_bytes(gzip.decompress(b))


def image(path):
    return nifti(fetch(path))


def series(path, skip=0, step=1):
    """4D image as float32, time first and volumes in C order (t, z, y, x)."""
    im = image(path)
    a = np.asarray(im.dataobj.get_unscaled() if hasattr(im.dataobj, "get_unscaled") else im.dataobj)
    return a.transpose(3, 2, 1, 0)[skip::step].astype(np.float32), im.affine


def volume(path):
    im = image(path)
    return np.asarray(im.dataobj, dtype=np.float32), im.affine


def tsv(path):
    return pd.read_csv(io.BytesIO(fetch(path)), sep="\t")


def scans(sub):
    return [(st, r) for st in STIMS for r in (1, 2)
            if f"{sub}/func/{sub}_task-{STIMS[st]}_run-{r}_echo-1_bold.nii.gz" in files()]


def func_path(sub, st, run, echo, kind="bold"):
    return f"{sub}/func/{sub}_task-{STIMS[st]}_run-{run}_echo-{echo}_{kind}.nii.gz"


def oc_path(sub, st, run):
    return f"derivatives/optimally_combined/{sub}/{sub}_task-{STIMS[st]}_run-{run}_desc-oc.nii.gz"


def components(sub, st, run):
    """(time courses of rejected components, number of components)."""
    stem = f"{sub}/{sub}_task-{STIMS[st]}_run-{run}_desc-"
    lab = tsv(f"derivatives/manual_ica/{stem}icaclassification.tsv")
    ts = tsv(f"derivatives/ica_components/{stem}ica.tsv")
    assert list(ts.columns) == list(lab.Component) and len(ts) == NVOL
    return ts.loc[:, (lab.classification == "rejected").values].values, len(lab)


# ---------------------------------------------------------------- outside inputs (places, no measurements)
FSL_ATLASES = ("https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/"
               "fsl-data_atlases-2103.0-0.tar.bz2",
               "3ac89f5f67de84054e1e576c9ad5f7ef6f562cef7b2504a3fa992c079cf72f8c")
TEMPLATE = ("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_%s"
            ".nii.gz?versionId=%s")
TEMPLATE_V = {"T1w": "NzW5B7UVDfPGGb6xHTgg0YYfCMzuvusS",
              "desc-brain_mask": "NrTjeufazpyuZm_OD1NIUQeWkaVWM4hr"}
THOMAS = ("https://raw.githubusercontent.com/netstim/leaddbs/8f6c40057a9c5094ef5ef2a9333c4eda7d7e2e69/"
          "ext_libs/dsi_studio/atlas/human/THOMAS.nii.gz")


def template(which):
    im = nifti(_http(TEMPLATE % (which, TEMPLATE_V[which])).content)
    im = nib.as_closest_canonical(im)
    return np.asarray(im.dataobj, dtype=np.float32), im.affine


def atlases():
    """Region masks on the 1 mm MNI152 grid (182 x 218 x 182, x increasing to the right)."""
    b = _http(FSL_ATLASES[0]).content
    assert hashlib.sha256(b).hexdigest() == FSL_ATLASES[1]
    want = {"cort": "HarvardOxford/HarvardOxford-cort-prob-1mm.nii.gz",
            "sub": "HarvardOxford/HarvardOxford-sub-prob-1mm.nii.gz",
            "jul": "Juelich/Juelich-prob-1mm.nii.gz",
            "cblprob": "Cerebellum/Cerebellum-MNIfnirt-prob-1mm.nii.gz",
            "cblmax": "Cerebellum/Cerebellum-MNIfnirt-maxprob-thr0-1mm.nii.gz"}
    R = {}
    with tarfile.open(fileobj=io.BytesIO(bz2.decompress(b))) as tf:
        def get(k, idx=None):
            im = nib.as_closest_canonical(nifti(tf.extractfile("data/atlases/" + want[k]).read()))
            d = im.dataobj
            return (np.asarray(d) if idx is None else {i: np.asarray(d[..., i]) for i in idx}), im.affine
        cort, aff = get("cort", (1, 6, 16))
        sub, _ = get("sub", (3, 5, 7, 14, 16))
        jul, _ = get("jul", range(58, 66))
        cp, _ = get("cblprob", range(0, 28))
        cm, _ = get("cblmax")
    pre, post = cort[6], cort[16]
    R["S1"] = (post >= 25) & (post >= pre)          # a voxel in both gyri counts for the likelier one
    R["M1"] = (pre >= 25) & (pre > post)
    R["S1all"], R["M1all"] = post >= 25, pre >= 25
    R["insula"] = cort[1] >= 50
    R["S2"] = np.any([jul[i] >= 50 for i in jul], 0)              # each OP area at 50%
    R["S2sum"] = np.sum([jul[i].astype(int) for i in jul], 0) >= 50   # the four areas together at 50%
    R["putamen"] = (sub[5] >= 50) | (sub[16] >= 50)
    R["HOthal"] = (sub[3] >= 50) | (sub[14] >= 50)
    R["brainstem50"] = sub[7] >= 50
    names = {"I-IV": (0, 1), "V": (2, 3), "VI": (4, 6), "VIIIa": (16, 18), "VIIIb": (19, 21)}
    for n, (l, r) in names.items():
        R["cbl_a_" + n] = (cm == l + 1) | (cm == r + 1)
        R["cbl_b_" + n] = (cp[l] >= 50) | (cp[r] >= 50)
    R["cbl_any"] = cm > 0                                         # any lobule or vermis part of the SUIT atlas
    R["cbl_any50"] = np.any([cp[i] >= 50 for i in cp], 0)
    shape = post.shape
    th = nib.as_closest_canonical(nifti(_http(THOMAS).content))
    grid = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij"), 0).reshape(3, -1)
    ijk = apply_affine(np.linalg.inv(th.affine) @ aff, grid.T).T
    lab = ndimage.map_coordinates(np.asarray(th.dataobj).astype(np.float32), ijk, order=0).reshape(shape)
    lab = lab.astype(int)
    R["thal"] = lab > 0
    R["VPL"] = np.isin(lab, (9, 10))
    R["pulvinar"] = np.isin(lab, (11, 12))
    X = apply_affine(aff, np.c_[np.arange(shape[0]), np.zeros((shape[0], 2))])[:, 0]
    R["_left"] = np.broadcast_to((X < 0)[:, None, None], shape)
    R["_right"] = np.broadcast_to((X > 0)[:, None, None], shape)
    im = nib.as_closest_canonical(image(
        "derivatives/medulla_mask/space-MNI152NLin6ASym_desc-lowermedulla_mask.gz"))
    assert np.allclose(im.affine, aff)
    R["medulla"] = np.asarray(im.dataobj) > 0
    return R, aff


# ---------------------------------------------------------------- task, motion, design
def hrf(dt=0.1, kind="spm"):
    """Canonical double gamma. SPM: gamma(6, 1) - gamma(16, 1) / 6 over 32 s. FSL: gamma with mean lag 6 s and
    sd 2.449 s minus a gamma with mean 16 s and sd 4 s, divided by 6."""
    t = np.arange(0, 32 + dt / 2, dt)
    if kind == "spm":
        h = stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6
    else:
        a = lambda m, s: stats.gamma.pdf(t, (m / s) ** 2, scale=s ** 2 / m)
        h = a(6, 2.449) - a(16, 4) / 6
    return h / h.sum()


def task(events, kind="spm", dt=0.1, n=NVOL):
    """Task regressor of one run, sampled at the start of each kept volume (the 10 removed volumes are 22 s)."""
    T = np.arange(0, (NDROP + n) * TR + 40, dt)
    box = np.zeros(len(T))
    for o, d in zip(events.onset, events.duration):
        box[(T >= o - 1e-6) & (T < o + d - 1e-6)] = 1
    y = np.convolve(box, hrf(dt, kind))[:len(T)]
    return np.interp((np.arange(n) + NDROP) * TR, T, y)


def design(tasks, motions, rejected):
    """Design of x.GLM_REML_ICA.sh; the task is column 0."""
    n = [len(t) for t in tasks]
    N, s = sum(n), np.cumsum([0] + n)
    cols = [np.concatenate(tasks) - np.mean(np.concatenate(tasks))]
    for k in range(6):
        cols.append(np.concatenate([m[:, k] - m[:, k].mean() for m in motions]))
    for r in range(len(n)):
        x = np.linspace(-1, 1, n[r])
        for p in range(5):
            c = np.zeros(N); c[s[r]:s[r + 1]] = np.polynomial.legendre.Legendre.basis(p)(x); cols.append(c)
        for j in range(rejected[r].shape[1] if rejected is not None else 0):
            c = np.zeros(N); c[s[r]:s[r + 1]] = rejected[r][:, j]; cols.append(c)
    X = np.array(cols).T
    return X


def _rigid(p):
    """Rotations (rad) about x, y, z and translations (mm) -> 4 x 4."""
    cx, sx, cy, sy, cz, sz = np.cos(p[0]), np.sin(p[0]), np.cos(p[1]), np.sin(p[1]), np.cos(p[2]), np.sin(p[2])
    M = np.eye(4)
    M[:3, :3] = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]) @ np.array(
        [[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    M[:3, 3] = p[3:]
    return M


@nb.njit(fastmath=True, cache=True)
def _cubic(vol, z, y, x, out):
    """Cubic (Lagrange) interpolation at points, the default final interpolation of 3dAllineate."""
    nz, ny, nx = vol.shape
    for i in range(len(z)):
        iz, iy, ix = int(np.floor(z[i])), int(np.floor(y[i])), int(np.floor(x[i]))
        fz, fy, fx = z[i] - iz, y[i] - iy, x[i] - ix
        wz = (-fz * (fz - 1) * (fz - 2) / 6, (fz + 1) * (fz - 1) * (fz - 2) / 2,
              -(fz + 1) * fz * (fz - 2) / 2, (fz + 1) * fz * (fz - 1) / 6)
        wy = (-fy * (fy - 1) * (fy - 2) / 6, (fy + 1) * (fy - 1) * (fy - 2) / 2,
              -(fy + 1) * fy * (fy - 2) / 2, (fy + 1) * fy * (fy - 1) / 6)
        wx = (-fx * (fx - 1) * (fx - 2) / 6, (fx + 1) * (fx - 1) * (fx - 2) / 2,
              -(fx + 1) * fx * (fx - 2) / 2, (fx + 1) * fx * (fx - 1) / 6)
        s = 0.0
        for a in range(4):
            jz = min(max(iz + a - 1, 0), nz - 1)
            for b in range(4):
                jy = min(max(iy + b - 1, 0), ny - 1)
                w = wz[a] * wy[b]
                for c in range(4):
                    jx = min(max(ix + c - 1, 0), nx - 1)
                    s += w * wx[c] * vol[jz, jy, jx]
        out[i] = s
    return out


def realign(ts, ref, aff, iters=6, step=2):
    """Rigid parameters (t x 6) that map reference to volume coordinates in scanner mm about the center of the reference.

    Gauss-Newton on the intensity difference, with the gradient of the reference and its smoothed
    intensity as weight (3dvolreg's scheme). `ts` is (t, z, y, x), `ref` (z, y, x)."""
    w = ndimage.gaussian_filter(ref, 1.5)
    sel = np.zeros(ref.shape, bool)
    sel[2:-2, 4:-4:step, 4:-4:step] = True
    sel &= w > 0.25 * np.percentile(w, 98)
    idx = np.argwhere(sel)                                   # z, y, x
    xyz = apply_affine(aff, idx[:, ::-1].astype(float))
    c = xyz.mean(0)
    r = xyz - c
    g = np.stack(np.gradient(ref), -1)[sel][:, ::-1]           # d/di, d/dj, d/dk
    g = g @ np.linalg.inv(aff[:3, :3])                         # per mm
    J = np.c_[g[:, 2] * r[:, 1] - g[:, 1] * r[:, 2], g[:, 0] * r[:, 2] - g[:, 2] * r[:, 0],
              g[:, 1] * r[:, 0] - g[:, 0] * r[:, 1], g]
    b = ref[sel]
    W = w[sel]
    A = np.c_[J, b]                                          # the last column takes the overall intensity scale
    pinv = np.linalg.solve(A.T @ (W[:, None] * A), (A * W[:, None]).T)
    inv = np.linalg.inv(aff)
    M, out, buf = np.eye(4), np.zeros((len(ts), 6)), np.zeros(len(idx))
    for t in range(len(ts)):
        for _ in range(iters):
            ijk = apply_affine(inv, apply_affine(M, r) + c)
            _cubic(ts[t], ijk[:, 2], ijk[:, 1], ijk[:, 0], buf)
            d = pinv @ (buf - b)
            M = M @ np.linalg.inv(_rigid(d[:6]))
            if np.abs(d[:3]).max() < 2e-5 and np.abs(d[3:6]).max() < 2e-3:
                break
        R = M[:3, :3]
        out[t] = [np.arctan2(-R[1, 2], R[2, 2]), np.arcsin(np.clip(R[0, 2], -1, 1)),
                  np.arctan2(-R[0, 1], R[0, 0]), *M[:3, 3]]
    return out, c


def resample_series(ts, aff, params, c, shift=None):
    """Apply realignment (cubic), then the distortion correction (linear along y), to every volume."""
    nz, ny, nx = ts.shape[1:]
    K, J, I = np.meshgrid(np.arange(nz), np.arange(ny), np.arange(nx), indexing="ij")
    ijk = np.stack([I.ravel(), J.ravel(), K.ravel()], 0).astype(float)
    inv = np.linalg.inv(aff)
    C, D = np.eye(4), np.eye(4)
    C[:3, 3], D[:3, 3] = c, -c
    out = np.empty_like(ts)
    buf = np.zeros(ijk.shape[1])
    for t in range(len(ts)):
        M = inv @ C @ _rigid(params[t]) @ D @ aff
        q = M[:3, :3] @ ijk + M[:3, 3:4]
        out[t] = _cubic(ts[t], q[2], q[1], q[0], buf).reshape(nz, ny, nx)
    return out if shift is None else unwarp(out, shift)


@nb.njit(cache=True)
def _along_y(ts, y0, f, o):
    one = np.float32(1)
    for t in range(ts.shape[0]):
        for k in range(ts.shape[1]):
            for j in range(ts.shape[2]):
                for i in range(ts.shape[3]):
                    a = y0[k, j, i]; w = f[k, j, i]
                    o[t, k, j, i] = ts[t, k, a, i] * (one - w) + ts[t, k, a + 1, i] * w
    return o


@nb.njit(cache=True)
def _trilinear(v, q):
    """scipy.ndimage.map_coordinates(v, q, order=1) for points inside the volume, which it equals bit for bit."""
    o = np.empty(q.shape[1], np.float32)
    for n in range(q.shape[1]):
        i, j, k = int(np.floor(q[0, n])), int(np.floor(q[1, n])), int(np.floor(q[2, n]))
        x, y, z = q[0, n] - i, q[1, n] - j, q[2, n] - k
        s = 0.0
        for a in range(2):
            for b in range(2):
                for c in range(2):
                    s += v[i + a, j + b, k + c] * (x if a else 1 - x) * (y if b else 1 - y) * (z if c else 1 - z)
        o[n] = s
    return o


def unwarp(ts, shift):
    """Sample each column at y + shift (voxels), linearly."""
    ny = shift.shape[1]
    y = np.clip(np.arange(ny)[None, :, None] + shift, 0, ny - 1.001)
    y0 = np.floor(y).astype(int)
    f = (y - y0).astype(np.float32)
    ts = ts if ts.ndim == 4 else ts[None]
    return _along_y(ts, y0, f, np.empty_like(ts))


def shift_map(sub, run, aff, shape, esp, sign=1):
    """Voxel shift along the phase-encoding axis from the field map (phase difference over 2.46 ms),
    on the functional grid (x, y, z shape); returned as (z, y, x)."""
    from skimage.restoration import unwrap_phase
    ph, fa = volume(f"{sub}/fmap/{sub}_run-{run}_phasediff.nii.gz")
    mag, _ = volume(f"{sub}/fmap/{sub}_run-{run}_magnitude1.nii.gz")
    m = ndimage.gaussian_filter(mag, 1)
    brain = ndimage.binary_opening(m > 0.35 * np.percentile(m, 95), iterations=1)
    lab, n = ndimage.label(brain)
    brain = lab == 1 + np.argmax(np.bincount(lab.ravel())[1:])
    rad = ph / 4096 * np.pi
    un = unwrap_phase(np.ma.array(rad, mask=~brain), rng=0).filled(0)
    un -= 2 * np.pi * np.round(np.median(un[brain]) / (2 * np.pi))
    hz = un / (2 * np.pi * 0.00246)
    hz -= np.median(hz[brain])
    i = ndimage.distance_transform_edt(~brain, return_distances=False, return_indices=True)
    hz = ndimage.gaussian_filter(hz[tuple(i)], 0.7)           # extended past the brain edge, lightly smoothed
    g = np.stack(np.meshgrid(*[np.arange(s) for s in shape], indexing="ij"), 0).reshape(3, -1)
    q = apply_affine(np.linalg.inv(fa) @ aff, g.T).T
    s = ndimage.map_coordinates(hz, q, order=1, mode="nearest").reshape(shape) * esp * shape[1] * sign
    return s.transpose(2, 1, 0).astype(np.float32)


# ---------------------------------------------------------------- 3dREMLfit
@nb.njit(fastmath=True, cache=True)
def _whiten(Y, a, b, starts, out):
    """Exact ARMA(1,1) prewhitening by the innovations recursion, each run on its own; returns log det."""
    n, V = Y.shape
    g0 = (1 + 2 * a * b + b * b) / (1 - a * a)
    ld = 0.0
    prev = np.zeros(V, Y.dtype)                                # innovation at t - 1
    for s in range(len(starts) - 1):
        r = g0
        th = 0.0
        for t in range(starts[s], starts[s + 1]):
            if t == starts[s]:
                r = g0
                k = 1 / np.sqrt(r / g0)
                for v in range(V):
                    prev[v] = Y[t, v]; out[t, v] = prev[v] * k
            else:
                th = b / r
                rn = 1 + b * b - th * th * r
                k = 1 / np.sqrt(rn / g0)
                for v in range(V):
                    e = Y[t, v] - a * Y[t - 1, v] - th * prev[v]
                    prev[v] = e; out[t, v] = e * k
                r = rn
            ld += np.log(r / g0)
    return ld


class _Point:
    def __init__(self, X, a, b, starts):
        self.a, self.b = a, b
        W = np.empty_like(X)
        ld = _whiten(X, a, b, starts, W)
        self.Q, R = np.linalg.qr(W)
        self.Ri = np.linalg.inv(R)
        self.const = ld + 2 * np.log(np.abs(np.diag(R))).sum()


def gls(Y, X, starts=(0, NVOL), chunk=4096, want=("t",)):
    """ARMA(1,1) REML fit per voxel. Y is (time, voxels) float32. Returns the task (column 0) beta and t,
    the residuals (`resid`, in place of Y's shape) if wanted, and the chosen (a, b)."""
    n, V = Y.shape
    p = X.shape[1]
    st = np.array(starts)
    grid = {}
    ok = lambda a, b: (b + a) * (1 + a * b) >= -1e-9
    def pt(i, j):                                             # a = i / 10, b = j / 10
        if (i, j) not in grid:
            grid[i, j] = _Point(X, i / 10, j / 10, st)
        return grid[i, j]
    coarse = [(i, j) for i in range(0, 9, 2) for j in range(-8, 9, 2) if ok(i / 10, j / 10)]
    beta, tv = np.zeros(V, np.float32), np.zeros(V, np.float32)
    ab = np.zeros((V, 2), np.int8)
    res = np.empty_like(Y) if "resid" in want else None
    for s in range(0, V, chunk):
        y = Y[:, s:s + chunk]
        m = y.shape[1]
        best = np.full(m, np.inf); arg = np.zeros((m, 2), int)
        buf = np.empty_like(y)
        def evaluate(i, j, idx):
            P = pt(i, j)
            yy = y if idx is None else np.ascontiguousarray(y[:, idx])
            w = buf if idx is None else np.empty_like(yy)
            _whiten(yy, P.a, P.b, st, w)
            q = P.Q.T.astype(np.float32) @ w
            ss = np.einsum("ij,ij->j", w, w, dtype=np.float64) - np.einsum("ij,ij->j", q, q, dtype=np.float64)
            L = (n - p) * np.log(np.maximum(ss, 1e-30)) + P.const
            k = np.arange(m) if idx is None else idx
            b = L < best[k] - 1e-9
            best[k[b]] = L[b]; arg[k[b]] = (i, j)
        for i, j in coarse:
            evaluate(i, j, None)
        c0 = arg.copy()
        todo = {}
        for (i, j) in np.unique(c0, axis=0):
            v = np.flatnonzero((c0 == (i, j)).all(1))
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    a, b = i + di, j + dj
                    if (di or dj) and 0 <= a <= 8 and -8 <= b <= 8 and ok(a / 10, b / 10):
                        todo.setdefault((a, b), []).append(v)
        for (a, b), v in todo.items():
            evaluate(a, b, np.concatenate(v))
        for (i, j) in np.unique(arg, axis=0):
            v = np.flatnonzero((arg == (i, j)).all(1))
            P = pt(i, j)
            yy = np.ascontiguousarray(y[:, v]).astype(np.float64)
            w = np.empty_like(yy)
            _whiten(yy, P.a, P.b, st, w)
            B = P.Ri @ (P.Q.T @ w)
            r = yy - X @ B
            s2 = ((w ** 2).sum(0) - ((P.Q.T @ w) ** 2).sum(0)) / (n - p)
            beta[s + v] = B[0]
            tv[s + v] = B[0] / np.sqrt(np.maximum(s2, 1e-30) * (P.Ri[0] ** 2).sum())
            if res is not None:
                res[:, s + v] = r
        ab[s:s + chunk] = arg
    return dict(beta=beta, t=tv, resid=res, ab=ab, dof=n - p)


# ---------------------------------------------------------------- registration
def _ants(vol, aff):
    import ants
    # antspyx takes the seed of its registrations from this setting only (an argument `random_seed` is ignored)
    ants.config.set_ants_deterministic(True, REG_SEED)
    im = nib.Nifti1Image(np.asarray(vol, np.float32), aff)
    im.header.set_xyzt_units("mm", "sec")
    return ants.from_nibabel_nifti(im) if hasattr(ants, "from_nibabel_nifti") else ants.from_nibabel(im)


LPS = np.diag([-1, -1, 1, 1.0])
REG_SEED = zlib.crc32(b"reddy-2024/s1-contralateral") % 2 ** 31      # an ITK seed is a signed 32-bit integer


def itk_affine(M, path):
    """Write a RAS matrix that maps fixed to moving points as an ITK affine (LPS)."""
    A = LPS @ M @ LPS
    with open(path, "w") as f:
        f.write("#Insight Transform File V1.0\n#Transform 0\nTransform: AffineTransform_double_3_3\n")
        f.write("Parameters: " + " ".join(repr(float(v)) for v in [*A[:3, :3].ravel(), *A[:3, 3]]) +
                "\nFixedParameters: 0 0 0\n")
    return path


def _ants_matrix(path):
    """Linear transform written by ants.registration -> RAS matrix mapping fixed to moving points."""
    import ants
    tx = ants.read_transform(path)
    p, c = np.asarray(tx.parameters), np.asarray(tx.fixed_parameters)
    A = np.eye(4)
    A[:3, :3] = p[:9].reshape(3, 3)
    A[:3, 3] = p[9:] + c - A[:3, :3] @ c
    return LPS @ A @ LPS


def anat_to_mni(t1, aff, tpl, tpl_aff, tpl_mask, tmp):
    """Bias correction, affine and SyN registration of the T1 to the MNI152 template, both with skull and at
    2 mm, the SyN metric (local cross-correlation) inside the dilated template brain. The bias field
    is estimated twice, the second time inside the brain mask the affine gives (fsl_anat iterates in the same
    way; the 64-channel coil of sub-11 to sub-14 needs it). Maps are moved to the 1 mm template."""
    import ants
    im = nib.as_closest_canonical(nib.Nifti1Image(t1, aff))
    t1, aff = np.asarray(im.dataobj, np.float32), im.affine
    two = lambda v, a, k=0: ants.resample_image(_ants(v, a), (2, 2, 2), False, k)
    raw, low, f2 = _ants(t1, aff), two(t1, aff), two(tpl, tpl_aff)
    head = low.new_image_like((ndimage.gaussian_filter(low.numpy(), 1) > 0.1 * np.percentile(low.numpy(), 98))
                              .astype(np.float32))
    c1 = ants.n4_bias_field_correction(low, mask=head, shrink_factor=3, convergence={"iters": [50, 50], "tol": 1e-5})
    a = ants.registration(f2, c1, "Affine", outprefix=tmp + "aff")
    lin = a["fwdtransforms"]
    b2 = ants.apply_transforms(low, two(tpl_mask.astype(np.float32), tpl_aff, 1), lin, whichtoinvert=[True],
                               interpolator="nearestNeighbor")
    inner = low.new_image_like(ndimage.binary_erosion(b2.numpy() > 0).astype(np.float32))
    bias = ants.n4_bias_field_correction(low, mask=inner, shrink_factor=2, spline_param=120, return_bias_field=True,
                                         convergence={"iters": [60, 60, 60, 40], "tol": 1e-7})
    full = ants.resample_image_to_target(bias, raw, interp_type="linear").numpy()
    mov = raw.new_image_like((t1 / np.maximum(full, 0.05)).astype(np.float32))
    k2 = two(ndimage.binary_dilation(tpl_mask > 0, iterations=6).astype(np.float32), tpl_aff, 1)
    s = ants.registration(f2, ants.resample_image(mov, (2, 2, 2), False, 0), "SyNOnly", initial_transform=lin[0],
                          mask=k2, outprefix=tmp + "syn", syn_metric="CC", syn_sampling=2, grad_step=0.15,
                          reg_iterations=(60, 40, 15))
    return dict(n4=mov.numpy(), aff=aff, fwd=s["fwdtransforms"], inv=s["invtransforms"], mov=mov,
                fix=_ants(tpl, tpl_aff))


def rigid_start(epi, eaff, brain2, tmp):
    """Mutual-information rigid registration, the start of the boundary-based one: functional -> T1 (RAS)."""
    import ants
    r = ants.registration(brain2, _ants(epi, eaff), "Rigid", outprefix=tmp + "rig")
    return np.linalg.inv(_ants_matrix(r["fwdtransforms"][0]))


def y_warp(shift, aff, path):
    """Displacement field (ITK, LPS mm) that adds `shift` voxels (z, y, x array) along the phase-encoding axis."""
    d = shift.transpose(2, 1, 0)[..., None, None] * (aff[:3, 1] * [-1, -1, 1]).astype(np.float32)
    im = nib.Nifti1Image(d.astype(np.float32), aff)
    im.header.set_intent(1007); im.header.set_xyzt_units("mm", "sec")
    nib.save(im, path)
    return path


def inverse_shift(shift, iters=40):
    """e with e(y) = -shift(y + e(y)): from distorted to undistorted position, by damped fixed-point iteration."""
    ny = shift.shape[1]
    e = -shift
    for _ in range(iters):
        y = np.clip(np.arange(ny)[None, :, None] + e, 0, ny - 1.001)
        k = np.floor(y).astype(int); f = y - k
        e = 0.5 * e - 0.5 * (np.take_along_axis(shift, k, 1) * (1 - f) + np.take_along_axis(shift, k + 1, 1) * f)
    return e.astype(np.float32)


def to_mni(vol, aff, A, func2t1, fix, tmp, interp="linear", shift=None):
    """Move a functional-space map to the 1 mm template through the concatenated transforms. `shift`: the unwarping,
    where the image is to be sampled relative to the undistorted position (voxels)."""
    import ants
    f = [itk_affine(np.linalg.inv(func2t1), tmp + "f2t.txt")]
    if shift is not None:
        f.append(y_warp(shift, aff, tmp + "unwarp.nii.gz"))
    return ants.apply_transforms(fix, _ants(vol, aff), A["fwd"] + f, interpolator=interp).numpy()


def from_mni(vol, tpl_aff, A, func2t1, ref, ref_aff, tmp, interp="linear", inv=None):
    """The other way; `inv` is the inverse_shift of the unwarping."""
    import ants
    f = [itk_affine(func2t1, tmp + "t2f.txt")]
    if inv is not None:
        f.insert(0, y_warp(inv, ref_aff, tmp + "warp.nii.gz"))
    return ants.apply_transforms(_ants(ref, ref_aff), _ants(vol, tpl_aff), f + A["inv"],
                                 whichtoinvert=[False] * len(f) + [True, False], interpolator=interp).numpy()


def mutual_info(a, b, bins=16):
    """Mutual information (nats) of two lists of intensities, each cut into bins of equal count."""
    q = lambda v: np.searchsorted(np.percentile(v, np.linspace(0, 100, bins + 1)[1:-1]), v)
    h = np.bincount(q(a) * bins + q(b), minlength=bins ** 2).reshape(bins, bins) / len(a)
    e = np.outer(h.sum(1), h.sum(0)); k = h > 0
    return float((h[k] * np.log(h[k] / e[k])).sum())


def wm_points(n4, aff, brain, n=40000):
    """White matter boundary of the T1: points, and unit normals that point out of the white matter."""
    from skimage.filters import threshold_multiotsu
    v = n4[brain]
    lo, hi = np.percentile(v, [1, 99.5])
    th = threshold_multiotsu(np.clip(v, lo, hi), 3)[1]
    wm = ndimage.binary_opening((n4 > th) & ndimage.binary_erosion(brain, iterations=3))
    lab, _ = ndimage.label(wm)
    wm = lab == 1 + np.argmax(np.bincount(lab.ravel())[1:])
    wm = ndimage.binary_fill_holes(wm)
    sm = ndimage.gaussian_filter(wm.astype(np.float32), 1)
    edge = wm & ~ndimage.binary_erosion(wm)
    idx = np.argwhere(edge)
    idx = idx[::max(1, len(idx) // n)]
    g = -np.stack([ndimage.map_coordinates(d, idx.T, order=1) for d in np.gradient(sm)], 1)
    g = g @ np.linalg.inv(aff[:3, :3])
    l = np.linalg.norm(g, axis=1)
    k = l > 0.05
    return apply_affine(aff, idx[k]), g[k] / l[k][:, None], wm


def bbr(epi, eaff, pts, nrm, init, d=2.0):
    """Boundary-based registration: returns the RAS matrix functional -> T1 and the cost before and after."""
    inv = np.linalg.inv(eaff)
    c = pts.mean(0)
    T = np.linalg.inv(init)
    e = epi.astype(np.float32)
    lim = np.array(epi.shape) - 1
    def cost(p, step=1):
        P = _rigid(np.r_[np.radians(p[:3]), p[3:]])
        q = lambda x: apply_affine(inv @ T, apply_affine(P, x - c) + c)
        w, g = q(pts[::step] - 0.5 * d * nrm[::step] * 1.5), q(pts[::step] + 0.5 * d * nrm[::step] * 1.5)
        ok = ((w > 0) & (w < lim) & (g > 0) & (g < lim)).all(1)
        W = _trilinear(e, w[ok].T); G = _trilinear(e, g[ok].T)
        k = (W > 0) & (G > 0)
        Q = 200 * (G[k] - W[k]) / (G[k] + W[k])
        return float(np.mean(1 + np.tanh(-0.5 * Q / 10 * 1.0)))
    p = np.zeros(6)
    c0 = cost(p)
    best = (cost(p, 8), p)
    for rx in (-3, 0, 3):
        for ty in (-3, 0, 3):
            for tz in (-3, 0, 3):
                q = np.array([rx, 0, 0, 0, ty, tz], float)
                v = cost(q, 8)
                if v < best[0]:
                    best = (v, q)
    r = optimize.minimize(cost, best[1], args=(4,), method="Powell", options=dict(xtol=1e-2, ftol=1e-5, maxiter=20))
    r = optimize.minimize(cost, r.x, args=(1,), method="Powell", options=dict(xtol=5e-3, ftol=1e-6, maxiter=10))
    P = _rigid(np.r_[np.radians(r.x[:3]), r.x[3:]])
    C, D = np.eye(4), np.eye(4)
    C[:3, 3], D[:3, 3] = c, -c
    t2f = np.linalg.inv(init) @ C @ P @ D                     # T1 -> functional
    return np.linalg.inv(t2f), c0, float(r.fun), r.x


def grid_matrix_resample(ts, M, shape):
    """Cubic resampling of every volume through one voxel matrix (target voxel -> source voxel, x, y, z order)."""
    nz, ny, nx = shape
    K, J, I = np.meshgrid(np.arange(nz), np.arange(ny), np.arange(nx), indexing="ij")
    q = M[:3, :3] @ np.stack([I.ravel(), J.ravel(), K.ravel()], 0) + M[:3, 3:4]
    buf = np.zeros(q.shape[1])
    return np.stack([_cubic(v, q[2], q[1], q[0], buf).reshape(shape).astype(np.float32) for v in ts])


# ---------------------------------------------------------------- smoothness and cluster sizes
def _acf_model(r, a, b, c):
    return a * np.exp(-r ** 2 / (2 * b ** 2)) + (1 - a) * np.exp(-r / c)


def smoothness(vols, mask, vox, rmax=14):
    """3dFWHMx on a few volumes of residuals (t, 3 axes): the (a, b, c) of the ACF model and the classic
    Gaussian FWHM (geometric mean over axes), in mm. Volumes are scaled to unit variance per voxel first (-unif)."""
    m = mask.astype(np.float32)
    off = [(i, j, k) for i in range(0, int(rmax / vox[0]) + 1) for j in range(0, int(rmax / vox[1]) + 1)
           for k in range(0, int(rmax / vox[2]) + 1) if 0 < np.linalg.norm(np.multiply((i, j, k), vox)) <= rmax
           and (min(vox) > 1.2 or (i % 2 == j % 2 == k % 2 == 0) or i + j + k <= 2)]
    lo, hi = np.argwhere(mask).min(0), np.argwhere(mask).max(0) + 1
    box = tuple(slice(p, q) for p, q in zip(lo, hi))
    V = [((v - v[mask].mean()) * m)[box].astype(np.float64) for v in vols]
    m, mask = m[box].astype(np.float64), mask[box]
    shape = [sfft.next_fast_len(n + int(np.ceil(rmax / h)) + 1, real=True) for n, h in zip(mask.shape, vox)]
    auto = lambda v: sfft.irfftn(np.abs(sfft.rfftn(v, shape)) ** 2, shape)     # sum over pairs at every offset
    pairs = auto(m)
    cross = [auto(v) for v in V]
    v0 = np.mean([(v[mask] ** 2).mean() for v in V])
    r, rho, fw = [], [], []
    for o in off:
        r.append(np.linalg.norm(np.multiply(o, vox)))
        rho.append(np.mean([c[o] / pairs[o] for c in cross]) / v0)
        if sum(o) == 1:
            A = tuple(slice(0, n - d) for n, d in zip(mask.shape, o)); B = tuple(slice(d, None) for d in o)
            both = mask[A] & mask[B]
            ax = int(np.argmax(o))
            d2 = np.mean([((v[B] - v[A])[both] ** 2).mean() for v in V]) / v0
            fw.append((ax, 2.35482 * vox[ax] * np.sqrt(-1 / (4 * np.log(max(1 - 0.5 * d2, 1e-3))))))
    r, rho = np.array(r), np.array(rho)
    p, _ = optimize.curve_fit(_acf_model, r, rho, p0=(0.7, 1.5, 4), bounds=([0, 0.3, 0.3], [1, 20, 40]))
    return p, float(np.exp(np.mean([np.log(f) for _, f in fw]))), (r, rho)


@nb.njit(cache=True)
def _largest(b, pos, reach):
    """Size of the largest cluster among the voxels listed in `pos` (the True voxels of b), neighbours within `reach` axis steps."""
    seen = np.zeros(b.shape, np.bool_); stack = np.empty((len(pos), 3), np.int64); best = 0
    for s in range(len(pos)):
        if seen[pos[s, 0], pos[s, 1], pos[s, 2]]:
            continue
        seen[pos[s, 0], pos[s, 1], pos[s, 2]] = True; stack[0] = pos[s]; top = 1; n = 0
        while n < top:
            x, y, z = stack[n]; n += 1
            for i in range(-1, 2):
                for j in range(-1, 2):
                    for k in range(-1, 2):
                        u, v, w = x + i, y + j, z + k
                        if abs(i) + abs(j) + abs(k) <= reach and 0 <= u < b.shape[0] and 0 <= v < b.shape[1] and 0 <= w < b.shape[2] \
                                and b[u, v, w] and not seen[u, v, w]:
                            seen[u, v, w] = True; stack[top, 0] = u; stack[top, 1] = v; stack[top, 2] = w; top += 1
        best = max(best, top)
    return best


def clustsim(mask, kernels, tcrit_p, n, seed, pad=14):
    """Largest cluster of smooth noise in the mask, per kernel, iteration and neighbour rule (1, 2, 3), at a one-sided
    voxel threshold. A kernel is ("acf", a, b, c) or ("fwhm", f). One noise field serves all kernels (3dClustSim)."""
    rng = np.random.default_rng(seed)
    idx = np.argwhere(mask); lo, hi = idx.min(0), idx.max(0) + 1
    m = mask[tuple(slice(a, b) for a, b in zip(lo, hi))]
    shape = [sfft.next_fast_len(s + pad, real=True) for s in m.shape]
    ax = [np.minimum(np.arange(s), s - np.arange(s)) for s in shape]
    R = np.sqrt(sum(np.square(a).astype(float) for a in np.ix_(*ax)))
    filt = []
    for k in kernels:
        acf = _acf_model(R, *k[1:]) if k[0] == "acf" else np.exp(-R ** 2 / (4 * (k[1] / 2.35482) ** 2))
        filt.append(np.sqrt(np.maximum(sfft.rfftn(acf).real, 0)).astype(np.float32))
    zc = stats.norm.isf(tcrit_p)
    out = np.zeros((len(kernels), n, 3), int)
    sl = tuple(slice(0, s) for s in m.shape)
    for i in range(n):
        F = sfft.rfftn(rng.standard_normal(shape, dtype=np.float32))
        for k, f in enumerate(filt):
            x = sfft.irfftn(F * f, s=shape)[sl]
            b = (x > zc * x[m].std()) & m
            pos = np.argwhere(b)
            for j in range(3):
                out[k, i, j] = _largest(b, pos, j + 1)
    return out


def extent(maxsizes, alpha=0.05):
    """Smallest cluster size whose chance of being reached by the largest noise cluster is below alpha."""
    s = np.sort(maxsizes)
    return int(s[int(np.ceil(len(s) * (1 - alpha))) - 1] + 1)


def clusters(tmap, mask, tcrit, size, nn):
    """Labels of the clusters of t > tcrit with at least `size` voxels (1 mm), 0 elsewhere."""
    lab, n = ndimage.label((tmap > tcrit) & mask, ndimage.generate_binary_structure(3, nn))
    c = np.bincount(lab.ravel())
    keep = c >= size
    keep[0] = False
    new = np.zeros(len(c), int); new[keep] = np.arange(1, keep.sum() + 1)
    return new[lab]


# ---------------------------------------------------------------- group tests
@nb.njit(cache=True, error_model="numpy")
def _mema1(y, v):
    n = len(y)
    def finish(tau2):
        w = 1 / (v + tau2); s = w.sum(); b = (w * y).sum() / s
        q = (w * (y - b) ** 2).sum()
        se = math.sqrt(max(q / (n - 1), 0) / s)
        return b, (b / se if se > 1e-8 else 0.0), w, s
    w = 1 / v; s = w.sum(); b0 = (w * y).sum() / s
    QE = (w * (y - b0) ** 2).sum()
    tau2 = max(0.0, (QE - (n - 1)) / (s - (w * w).sum() / s))
    b, t, w, s = finish(tau2)
    rz = np.abs(w * (y - b)) / np.sqrt(np.maximum(w - w * w / s, 1e-300))
    out = (b, t)
    if not (abs(t) > 1.3 or (rz > 1.3).any()):
        return out
    vy = ((y - y.mean()) ** 2).sum() / (n - 1)
    nu = math.sqrt(max(0.0, vy - v.mean())) / math.sqrt(2)
    if nu < 1e-10:
        nu = math.sqrt(max(0.0, vy - v.mean() / 3))
    w = 1 / (v + 2 * nu * nu); b = (w * y).sum() / w.sum()
    conv = nu > 1e-10
    it = 0
    while conv:
        it += 1
        if it > 200:
            conv = False; break
        h11 = h12 = h22 = g1 = g2 = 0.0
        for i in range(n):
            sd = math.sqrt(v[i]); e = y[i] - b
            E = math.exp(min(max(e / nu, -700), 700))
            t1, t2 = sd / nu, e / sd
            P1 = 0.5 * math.erfc((t1 + t2) / math.sqrt(2)); P2 = 0.5 * math.erfc((t1 - t2) / math.sqrt(2))
            d1 = math.exp(-0.5 * (t1 + t2) ** 2) / math.sqrt(2 * math.pi)
            d2 = math.exp(-0.5 * (t2 - t1) ** 2) / math.sqrt(2 * math.pi)
            G = P1 * E + P2 / E
            if not (G > 0):
                conv = False; break
            lb = (d1 * E / sd - E * P1 / nu + P2 / E / nu - d2 / sd / E) / G
            ln = -1 / nu - v[i] / nu ** 3 + (E * e * P1 / nu ** 2 + sd * E * d1 / nu ** 2
                                             - e * P2 / E / nu ** 2 + sd * d2 / E / nu ** 2) / G
            h11 += lb * lb; h12 += lb * ln; h22 += ln * ln; g1 += lb; g2 += ln
        det = h11 * h22 - h12 * h12
        if not conv or not np.isfinite(det) or abs(det) < 1e-16 * h11 * h22 or det == 0:
            conv = False; break
        a1, a2 = (h22 * g1 - h12 * g2) / det, (h11 * g2 - h12 * g1) / det
        b += a1; nu += a2
        if not (np.isfinite(b) and np.isfinite(nu)) or nu == 0:
            conv = False; break
        if abs(a1) / (abs(b) + 1e-6) <= 0.01:
            break
    if conv:
        b, t, w, s = finish(2 * nu * nu)
        return b, t
    if abs(t) > 1.3:                                        # REML, as 3dMEMA does when the Laplace model fails
        tau2 = max(0.0, vy - v.mean()); ok = True; it = 0; ch = 1e3
        while abs(ch) > 1e-3:
            it += 1
            if it > 200:
                ok = False; break
            w = 1 / (v + tau2); s = w.sum(); m = (w * y).sum() / s
            trP = s - (w * w).sum() / s
            w2, w3 = (w * w).sum(), (w ** 3).sum()
            trPP = w2 - 2 * w3 / s + (w2 / s) ** 2
            adj = (((w * (y - m)) ** 2).sum() - trP) / trPP
            if not np.isfinite(adj):
                ok = False; break
            if tau2 < 1e-12 and adj < 0:                      # the limit of halving the step at the bound
                adj = 0.0
            while tau2 + adj < 0:
                adj /= 2
            tau2 += adj; ch = abs(adj) / (abs(tau2) + 1e-8)
        if ok:
            b, t, w, s = finish(tau2)
            return b, t
    return out


@nb.njit(cache=True, error_model="numpy")
def _mema(Y, V, need):
    n, N = Y.shape
    out = np.zeros((2, N))
    for j in range(N):
        y, v = Y[:, j].astype(np.float64), V[:, j].astype(np.float64)
        if (np.abs(y) > 1e-16).sum() >= need:
            out[0, j], out[1, j] = _mema1(y, v)
    return out


def mema(betas, ts, mask, max_zeros=0.25):
    """One-sample 3dMEMA on beta and t maps (subjects first; volumes, or the values in the mask). Returns beta and t volumes (df = n - 1)."""
    Y, T = (np.stack([v if v.ndim == 1 else v[mask] for v in q]) for q in (betas, ts))
    bad = (np.abs(Y) < 1e-16) | (np.abs(T) < 1e-16)
    V = np.where(bad, 1e8, (Y / np.where(bad, 1, T)) ** 2)
    V[V < 1e-16] = 1e8
    n = len(Y)
    need = n - int(np.floor(max_zeros * n)) if max_zeros is not None else 1
    r = _mema(Y, V, need)
    out = [np.zeros(mask.shape, np.float32) for _ in range(2)]
    out[0][mask], out[1][mask] = r
    return out


@nb.njit(cache=True)
def _tfce(t, nbr, delta):
    """TFCE in a masked voxel list (H = 2, E = 0.5); nbr holds neighbour indices, -1 for none."""
    n = len(t)
    out = np.zeros(n); lab = np.zeros(n, np.int32); stack = np.empty(n, np.int32)
    mx = t.max(); k = 0
    while True:
        k += 1
        h = k * delta
        if h >= mx:
            break
        lab[:] = 0
        for s in range(n):
            if t[s] > h and lab[s] == 0:
                lab[s] = 1; stack[0] = s; top = 1; cnt = 0
                while cnt < top:
                    q = stack[cnt]; cnt += 1
                    for a in nbr[q]:
                        if a >= 0 and lab[a] == 0 and t[a] > h:
                            lab[a] = 1; stack[top] = a; top += 1
                e = math.sqrt(top) * h * h
                for i in range(top):
                    out[stack[i]] += e
    return out


@nb.njit(cache=True)
def _flips(Y, nbr):
    n, N = Y.shape
    K = 2 ** n
    ss = np.zeros(N)
    for i in range(n):
        ss += Y[i] ** 2
    mx = np.zeros(K); obs = np.zeros(N); tobs = np.zeros(N); cnt = np.zeros(N); d = 0.0
    for p in range(K):
        m = np.zeros(N)
        for i in range(n):
            m += -Y[i] if (p >> i) & 1 else Y[i]
        m /= n
        t = m / np.sqrt(np.maximum((ss / n - m * m) / (n - 1), 1e-30))
        for v in range(N):
            if ss[v] == 0:
                t[v] = 0
        if p == 0:
            tobs = t; d = t.max() / 100
            if d <= 0:
                break
        e = _tfce(t, nbr, d)
        if p == 0:
            obs = e
        mx[p] = e.max()
    return tobs, obs, mx


def randomise(maps, mask, connectivity=6):
    """FSL randomise -1 -T on maps (subjects first; volumes, or the values in the mask): t, and FWE-corrected p (TFCE) over all sign flips."""
    Y = np.stack([m if m.ndim == 1 else m[mask] for m in maps]).astype(np.float64)
    idx = np.argwhere(mask); num = -np.ones(np.add(mask.shape, 2), np.int32)
    num[tuple((idx + 1).T)] = np.arange(len(idx))
    lim = {6: 1, 18: 2, 26: 3}[connectivity]
    o = [(i, j, k) for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1) if 0 < abs(i) + abs(j) + abs(k) <= lim]
    nbr = np.stack([num[tuple((idx + 1 + np.array(d)).T)] for d in o], 1)
    t, obs, mx = _flips(Y, nbr)
    p = (mx[None, :] >= obs[:, None] * (1 - 1e-9)).mean(1)
    T, P = np.zeros(mask.shape), np.ones(mask.shape)
    T[mask], P[mask] = t, p
    return T, P


def fdr(t, dof):
    """Benjamini-Hochberg q of two-sided p values (AFNI's convention for a t map)."""
    p = 2 * stats.t.sf(np.abs(t), dof)
    o = np.argsort(p); q = np.empty(len(p))
    q[o] = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    return np.minimum(q, 1)


def t2star(e, tes=(13.4, 39.5, 65.6)):
    """T2* (ms) from the log-linear fit of three echoes, as tedana does by default. e is (echo, ...) mean signal."""
    x = -np.asarray(tes); x = x - x.mean()
    y = np.log(np.maximum(e, 0) + 1)
    r2 = np.tensordot(x, y - y.mean(0), 1) / (x ** 2).sum()
    return np.where(r2 > 1 / 500, 1 / np.maximum(r2, 1 / 500), 500).astype(np.float32)


# ---------------------------------------------------------------- one subject
def subject(sub, work):
    """Everything computed from one subject's recordings. `work` holds the template, its brain mask, the voxels to
    return (`keep`), the brainstem mask extended down, and the regions to move to functional space."""
    import warnings, logging
    logging.disable(logging.WARNING); warnings.filterwarnings("ignore")
    t0 = time.time()
    tpl, ta, tm, keep = work["tpl"], work["aff"], work["brain"], work["keep"]
    ev = {k: tsv(f"task-{v}_events.tsv") for k, v in STIMS.items()}
    out = dict(sub=sub, qc=[], tsnr=[], warp=[], maps={}, variants={"rigid": {}, "twice": {}}, native={}, t2s=[], t2v=[], smooth=[], time={}, reg={})
    ax_, sg_ = work["views"]                                     # an axial and a sagittal cut through the medulla
    with tempfile.TemporaryDirectory() as td:
        tmp = td + "/"
        t1, a1 = volume(f"{sub}/anat/{sub}_T1w.nii.gz")
        import ants
        A = anat_to_mni(t1, a1, tpl, ta, tm, tmp)
        brain = ants.apply_transforms(A["mov"], _ants(tm, ta), A["inv"], whichtoinvert=[True, False],
                                      interpolator="nearestNeighbor").numpy() > 0
        pts, nrm, _ = wm_points(A["n4"], A["aff"], brain)
        w = ants.apply_transforms(A["fix"], A["mov"], A["fwd"]).numpy()
        out["reg"]["T1"] = (w[ax_], w[sg_])
        out["reg"]["t1_corr"] = float(np.corrcoef(w[tm > 0], tpl[tm > 0])[0, 1])
        near = work["near"]                                      # the medulla mask and 6 mm around it
        out["reg"]["t1_corr_medulla"] = float(np.corrcoef(w[near], tpl[near])[0, 1])
        out["time"]["anat"] = time.time() - t0
        import ants
        brain2 = ants.resample_image(A["mov"].new_image_like((A["n4"] * brain).astype(np.float32)), (2, 2, 2), False, 0)
        S = {}
        seen = set()
        for st, run in scans(sub):
            t1_ = time.time()
            oc, aff = series(oc_path(sub, st, run))
            mean = oc.mean(0); mk = (oc > 0).all(0); shp = mk.shape
            oc = oc[:, mk]                                       # (time, voxels)
            e1, af1 = series(func_path(sub, st, run, 1), NDROP)
            sb1 = volume(func_path(sub, st, run, 1, "sbref"))[0].transpose(2, 1, 0)
            par, c = realign(e1, sb1, af1)
            js = json.loads(fetch(func_path(sub, st, run, 1).replace(".nii.gz", ".json")))
            sh = shift_map(sub, run, af1, shp[::-1], js["EffectiveEchoSpacing"])
            # the mean echo images for T2* use every fifth volume
            e1m = unwarp(resample_series(e1[::5], af1, par[::5], c).mean(0), sh)[0]; del e1
            e3, _ = series(func_path(sub, st, run, 3), NDROP, 5)
            e3m = unwarp(resample_series(e3, af1, par[::5], c).mean(0), sh)[0]; del e3
            e2, _ = series(func_path(sub, st, run, 2), NDROP)
            e2 = resample_series(e2, af1, par, c)
            img = np.where(mk, mean, 0).transpose(2, 1, 0)
            # epi_reg with field map unwarping, direction -y: the image is sampled at y - sh (M3)
            un = -sh; inv_un = inverse_shift(un)
            imu = unwarp(np.where(mk, mean, 0), un)[0].transpose(2, 1, 0)
            f2t, c0, c1, _ = bbr(imu, aff, pts, nrm, rigid_start(imu, aff, brain2, tmp))
            rigid, _, cr, _ = bbr(img, aff, pts, nrm, f2t)        # variant without unwarping
            full = None
            if run == 1:                                         # variant: twice the shift taken back (the deposited correction undone, then corrected)
                full, _, cf, _ = bbr(unwarp(np.where(mk, mean, 0), 2 * un)[0].transpose(2, 1, 0), aff, pts, nrm, f2t)
            # sign of the distortion correction: which one the deposited series carries
            tc = {}
            vx = np.flatnonzero(mk.ravel())[::5]
            z = lambda x: (x - x.mean(0)) / (x.std(0) + 1e-9)
            o = z(oc[:, ::5])
            for s in (-1, 0, 1):
                u = unwarp(e2, s * sh)
                tc[s] = float(np.median((z(u.reshape(len(u), -1)[:, vx]) * o).mean(0)))
            # ... and which one the anatomy supports (first scan of each session): boundary cost against extra shift
            if run not in seen:
                seen.add(run)
                big = ndimage.binary_dilation(mk, iterations=2)
                em = np.where(big, e2.mean(0), 0)
                for name, im_, als in (("deposited", mean, (-3, -2, -1, 0, 1)),
                                       ("echo 2", em, (-2, -1, 0, 1, 2))):
                    for al in als:
                        u_ = unwarp(im_, al * sh)[0].transpose(2, 1, 0)
                        out["warp"].append(dict(sub=sub, run=run, image=name, alpha=al,
                                                cost=bbr(u_, aff, pts[::4], nrm[::4], rigid)[2]))
            del e2
            e2m = u.mean(0); se = u[:, mk]; del u                  # sign +1, the deposited one (checked in the notebook)
            rej, nc = components(sub, st, run)
            bs = from_mni(work["brainstem"].astype(np.float32), ta, A, f2t, mean.transpose(2, 1, 0), aff, tmp,
                          "nearestNeighbor", inv_un).transpose(2, 1, 0) > 0
            row = dict(sub=sub, stim=st, run=run, n_comp=nc, n_rej=rej.shape[1])
            for name, yy, r in (("SE", se, None), ("ME-OC", oc, None), ("ME-ICA", oc, [rej])):
                mu = yy.mean(0); good = mu > 0
                g = gls(yy[:, good] / mu[good] * 100, design([task(ev[st])], [par], r), want=("t", "resid"))
                v = np.zeros(mk.sum()); v[good] = 100 / np.maximum(g["resid"].std(0), 1e-6)
                row[name + " brain"] = float(np.median(v)); row[name + " brainstem"] = float(np.median(v[bs[mk]]))
                row[name + " dof"] = g["dof"]
            row["clock"] = _clock(oc, ev[st], par, rej, g["t"])
            out["tsnr"].append(row)
            del se, g, yy
            ts = t2star(np.stack([e1m, e2m, e3m])) * mk
            out["t2s"].append((st, run, to_mni(ts.transpose(2, 1, 0), aff, A, f2t, A["fix"], tmp, shift=un)[keep].astype(np.float32)))
            if run == 1:
                out["t2v"].append((st, {k_: to_mni(ts.transpose(2, 1, 0), aff, A, m_, A["fix"], tmp, shift=s_)[keep].astype(np.float32)
                                        for k_, m_, s_ in (("rigid", rigid, None), ("twice", full, 2 * un))}))
                fm = {k: to_mni(img, aff, A, m_, A["fix"], tmp, shift=s_) for k, m_, s_ in
                      (("unwarped", f2t, un), ("rigid", rigid, None), ("twice", full, 2 * un))}
                out["reg"][st] = {k: (v[ax_], v[sg_]) for k, v in fm.items()}
                out["reg"][st]["mi"] = {k: mutual_info(v[near], w[near]) for k, v in fm.items()}
                out["reg"][st]["cost"] = dict(unwarped=c1, rigid=cr, twice=cf)
                del fm
            out["qc"].append(dict(sub=sub, stim=st, run=run, voxels=int(mk.sum()), vols=len(oc), bbr_start=c0, bbr=c1, bbr_rigid=cr,
                                  **{f"tcorr{s:+d}": tc[s] for s in tc},
                                  rot=float(np.degrees(np.ptp(par[:, :3], 0).max())), trans=float(np.ptp(par[:, 3:], 0).max()),
                                  bs_vox=int((bs & mk).sum()), bs_all=int(bs.sum()),
                                  shift99=float(np.percentile(np.abs(sh[mk]), 99)),
                                  sb_own=float(np.corrcoef(mean[mk], e2m[mk])[0, 1]), seconds=time.time() - t1_))
            S[st, run] = dict(oc=oc, mk=mk, aff=aff, f2t=f2t, rigid=rigid, full=full, un=un, inv_un=inv_un, par=par, rej=rej, mean=mean)
            if run == 1:
                continue
            a, b = S.pop((st, 1)), S.pop((st, 2))
            inv_b = np.linalg.inv(b["aff"])
            R = np.linalg.inv(b["f2t"]) @ a["f2t"]               # run-1 mm -> run-2 mm, through the T1
            first = grid_matrix_resample([b["mean"]], inv_b @ R @ a["aff"], shp)   # then refined on the mean images
            p, c = realign(first, a["mean"], a["aff"], iters=15)
            C, D = np.eye(4), np.eye(4); C[:3, 3], D[:3, 3] = c, -c
            R2 = R @ C @ _rigid(p[0]) @ D
            M = inv_b @ R2 @ a["aff"]
            m2 = grid_matrix_resample([b["mk"].astype(np.float32)], M, shp)[0] > 0.99
            m2mean = grid_matrix_resample([b["mean"]], M, shp)[0]
            mk = a["mk"] & m2 & (m2mean > 0)
            y2 = np.stack([grid_matrix_resample([_fill(b["mk"], v)], M, shp)[0][mk] for v in b["oc"]])
            y1 = a["oc"][:, mk[a["mk"]]]
            Y = np.concatenate([x / x.mean(0) * 100 for x in (y1, y2)]).astype(np.float32); del y1, y2
            X = design([task(ev[st])] * 2, [a["par"], b["par"]], [a["rej"], b["rej"]])
            g = gls(Y, X, (0, NVOL, 2 * NVOL), want=("t", "resid"))
            full = lambda v: _fill(mk, v)
            bm, tmn = full(g["beta"]), full(g["t"])
            q = lambda v: to_mni(v.transpose(2, 1, 0), a["aff"], A, a["f2t"], A["fix"], tmp, shift=a["un"]).astype(np.float32)
            out["maps"][st] = (q(bm)[keep], q(tmn)[keep])
            for k_, m_, s_ in (("rigid", a["rigid"], None), ("twice", a["full"], 2 * a["un"])):
                out["variants"][k_][st] = tuple(to_mni(v.transpose(2, 1, 0), a["aff"], A, m_, A["fix"], tmp, shift=s_)
                                                .astype(np.float32)[keep] for v in (bm, tmn))
            z = g["resid"] / g["resid"].std(0)
            pick = np.linspace(5, len(z) - 6, 6).astype(int)
            vols = [full(z[i]) for i in pick]
            vox = np.abs(nib.affines.voxel_sizes(a["aff"]))[::-1]
            sn = smoothness(vols, mk, vox)
            mv = [q(v) for v in vols[:3]]; mm = (q(mk.astype(np.float32)) > 0.99) & (tm > 0)
            sm = smoothness(mv, mm, (1, 1, 1))
            out["smooth"].append(dict(sub=sub, stim=st, **{f"native_{k}": v for k, v in zip("abc", sn[0])}, native_fwhm=sn[1],
                                      **{f"mni_{k}": v for k, v in zip("abc", sm[0])}, mni_fwhm=sm[1]))
            disp = apply_affine(R2, pts) - apply_affine(R, pts)
            out["native"][st] = dict(t=tmn, beta=bm, mask=mk, aff=a["aff"], f2t=a["f2t"], un=a["un"], inv_un=a["inv_un"], rigid=a["rigid"], full=a["full"], dof=g["dof"], npar=X.shape[1],
                                     run2_corr=(float(np.corrcoef(a["mean"][mk], b["mean"][mk])[0, 1]),
                                                float(np.corrcoef(a["mean"][mk], first[0][mk])[0, 1]),
                                                float(np.corrcoef(a["mean"][mk], m2mean[mk])[0, 1])),
                                     run2_refine=float(np.linalg.norm(disp, axis=1).max()))
            del Y, g, z
        # subject maps and atlas regions in the right-hand functional space (legend of Supplementary Figure 5)
        ref = "RH" if "RH" in out["native"] else None
        if ref and "RF" in out["native"]:
            N = out["native"][ref]
            sh_ = N["mask"].shape
            for st in ("LH", "RF"):
                P = out["native"][st]; P["near"] = {}
                for how in ("unwarped", "rigid", "twice"):
                    (mn, _, inv_n), (mp_, un_p, _) = _geometry(N, how), _geometry(P, how)
                    T = np.linalg.inv(P["aff"]) @ np.linalg.inv(mp_) @ mn @ N["aff"]
                    K, J, I = np.meshgrid(*[np.arange(n) for n in sh_], indexing="ij")
                    # from the right-hand scan to its undistorted position, to the other scan, and back to its distorted one
                    ijk = T[:3, :3] @ np.stack([I.ravel(), (J + inv_n).ravel(), K.ravel()]) + T[:3, 3:4]
                    ijk[1] += ndimage.map_coordinates(un_p, ijk[::-1], order=1, mode="nearest")
                    P["near"][how] = ijk.round().astype(np.int16)
            N["regions"] = {k: from_mni(v.astype(np.float32), ta, A, N["f2t"], np.zeros(sh_[::-1]), N["aff"], tmp,
                                        "nearestNeighbor", N["inv_un"]).transpose(2, 1, 0) > 0.5 for k, v in work["regions"].items()}
            x = from_mni(work["x"], ta, A, N["f2t"], np.zeros(sh_[::-1]), N["aff"], tmp, inv=N["inv_un"]).transpose(2, 1, 0)
            N["x"] = x
            N["medulla"] = {"unwarped": (N["regions"]["medulla"], x)}       # the medulla mask and MNI x under each registration
            for how in ("rigid", "twice"):
                mn, _, inv_n = _geometry(N, how); zero = np.zeros(sh_[::-1])
                N["medulla"][how] = (from_mni(work["regions"]["medulla"].astype(np.float32), ta, A, mn, zero, N["aff"], tmp, "nearestNeighbor", inv_n)
                                     .transpose(2, 1, 0) > 0.5, from_mni(work["x"], ta, A, mn, zero, N["aff"], tmp, inv=inv_n).transpose(2, 1, 0))
    out["time"]["all"] = time.time() - t0
    out["rss"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6
    return out


def _clock(oc, ev, par, rej, t, shifts=range(-20, 21, 2)):
    """Variance the task explains (median t over the 500 voxels that respond most) against a shift (s) of the events.
    The voxels are taken from the first half of the run and the shifted fit uses the second half."""
    h = NVOL // 2
    def fit(sel, sh, vox=None):
        e = ev.assign(onset=ev.onset + sh)
        X = design([task(e)[sel]], [par[sel]], [rej[sel][:, :20]])
        y = oc[sel] if vox is None else oc[sel][:, vox]
        Q, R = np.linalg.qr(X); B = np.linalg.solve(R, Q.T @ y)
        s2 = ((y - X @ B) ** 2).sum(0) / (len(X) - X.shape[1])
        return B[0] / np.sqrt(s2 * (np.linalg.inv(R)[0] ** 2).sum() + 1e-12)
    vox = np.argsort(-fit(np.arange(h), 0))[:500]
    return {int(s): float(np.median(fit(np.arange(h, NVOL), s, vox))) for s in shifts}


def _geometry(n, how):
    """Registration to the T1, unwarping and its inverse of one subject map, under the main registration or a variant."""
    if how == "unwarped":
        return n["f2t"], n["un"], n["inv_un"]
    if how == "rigid":
        return n["rigid"], np.zeros_like(n["un"]), np.zeros_like(n["un"])
    return n["full"], 2 * n["un"], inverse_shift(2 * n["un"])


def _fill(mask, v):
    o = np.zeros(mask.shape, np.float32); o[mask] = v
    return o


def to_reference(native, values, how="unwarped"):
    """Move a functional map of another stimulus to the right-hand functional grid, nearest voxel."""
    q = native["near"][how]; sh = native["mask"].shape
    ok = ((q >= 0) & (q < np.array(sh[::-1])[:, None])).all(0)
    o = np.zeros(q.shape[1], values.dtype)
    o[ok] = values[q[2, ok], q[1, ok], q[0, ok]]
    return o


_work = None


def _init(w):
    global _work
    _work = w


def _run(sub):
    return subject(sub, _work)


def run_subjects(subs, work, procs=4):
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(procs, mp_context=mp.get_context("spawn"), initializer=_init, initargs=(work,)) as ex:
        for r in ex.map(_run, subs):
            yield r


def workspace(R, aff):
    """What the subject runs need from the template and the atlases."""
    tpl, ta = template("T1w"); tm, _ = template("desc-brain_mask")
    assert np.allclose(ta, aff)
    tm = tm > 0
    bsx = R["brainstem50"] | R["medulla"]
    reg = {k: R[k] for k in ("S1", "M1", "S2", "thal", "HOthal", "putamen", "medulla", "insula")}
    reg["brainstem"] = bsx
    for v in "ab":
        reg["cbl_" + v] = np.any([R[f"cbl_{v}_{n}"] for n in ("I-IV", "V", "VI", "VIIIa", "VIIIb")], 0)
    x = apply_affine(aff, np.c_[np.arange(tpl.shape[0]), np.zeros((tpl.shape[0], 2))])[:, 0]
    vox = lambda ax, mm: int(round(mm - ta[ax, 3]))
    views = ((slice(vox(0, -36), vox(0, 37)), slice(vox(1, -72), vox(1, -9)), vox(2, -60)),
             (vox(0, 2), slice(vox(1, -80), vox(1, 1)), slice(0, vox(2, 0))))
    near = ndimage.binary_dilation(R["medulla"], iterations=6)
    return dict(tpl=tpl, aff=ta, brain=tm, keep=tm | bsx, brainstem=bsx, regions=reg, views=views, near=near,
                x=np.ascontiguousarray(np.broadcast_to(x[:, None, None], tpl.shape).astype(np.float32)))


def _sim(a):
    return clustsim(*a)


def _job(a):
    name, args = a
    return {"mema": mema, "randomise": randomise, "clustsim": clustsim}[name](*args)


def run_jobs(jobs, procs=4):
    """Group tests and noise simulations side by side; jobs are (name, arguments)."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(procs, mp_context=mp.get_context("spawn")) as ex:
        return list(ex.map(_job, jobs))


class Maps:
    """Significant voxels of the whole-brain maps under each reading of the cluster settings (O4)."""
    SMOOTH = ("native ACF", "native FWHM", "MNI ACF", "MNI FWHM")

    def __init__(self, tmaps, mask, maxsizes, aff, tcrit):
        self.t, self.mask, self.aff, self.tcrit, self.M = tmaps, mask, aff, tcrit, maxsizes
        self.cache = {}

    def size(self, smooth=0, nn=1, seed=0):
        return extent(self.M[seed][smooth][:, nn - 1])

    def lab(self, key, r=(0, 1, 0)):
        k = (key, r[1], self.size(*r))
        if k not in self.cache:
            self.cache[k] = clusters(self.t[key], self.mask, self.tcrit, k[2], r[1]).astype(np.int16)
        return self.cache[k]

    def sizes(self, key, region, nn=1, top=4):
        """Clusters above the voxel threshold, before any size threshold, with voxels in `region`:
        [(cluster size, voxels in region)], the ones with most voxels there first."""
        k = (key, "all", nn)
        if k not in self.cache:
            lab = ndimage.label((self.t[key] > self.tcrit) & self.mask, ndimage.generate_binary_structure(3, nn))[0]
            self.cache[k] = (lab.astype(np.int32), np.bincount(lab.ravel()))
        lab, size = self.cache[k]
        c = np.bincount(lab[region], minlength=len(size)); c[0] = 0
        return [(int(size[i]), int(c[i])) for i in np.argsort(-c, kind="stable")[:top] if c[i]]

    def n(self, key, region, r=(0, 1, 0)):
        return int((self.lab(key, r)[region] > 0).sum())

    def pos(self, key, region, r=(0, 1, 0), within=None):
        return position(self.t[key], (self.lab(key, r) > 0) & region if within is None else within & region, self.aff)


def position(t, sel, aff):
    """MNI position of the selected voxels: center of mass, and the voxel with the highest t (None if empty)."""
    if not sel.any():
        return None
    ijk = np.argwhere(sel)
    return apply_affine(aff, ijk.mean(0)), apply_affine(aff, ijk[np.argmax(t[sel])])


READINGS = [(s, n, 0) for s in range(4) for n in (1, 2, 3)]
