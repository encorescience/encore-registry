"""Load OpenNeuro ds004711 (AgeRisk) and repeat the image analysis of Tisdall & Mata (2023).

The paper used SPM12, which needs MATLAB and cannot be installed in a locked Python environment.
This module follows the same steps in the same order (Supplement, "Preprocessing of neuroimaging
data" and "Individual-level contrast analyses"), written from SPM12's documented algorithms:

  realign (two passes, to the first image and then to the mean) -> slice timing -> coregister the mean
  image to the T1w by normalized mutual information -> normalize to MNI space through the T1w ->
  smooth with a 4 mm FWHM Gaussian -> GLM (canonical HRF, 128 s high-pass, pooled AR(1) by ReML).

Where parameters come from
--------------------------
- Order of steps, mean image as target, NMI, 4 mm FWHM, boxcars of the reaction time, regressors,
  six motion parameters: the Supplement, as cited in the claims file (shared methods A to C).
- Slice times and TR: task-*_bold.json of the dataset.
- ASSUMPTION, normalization: ANTs SyN from the (already skull-stripped) T1w to the MNI152 template
  bundled with nilearn replaces SPM12's unified segmentation.
- Standard choices the paper does not state (claims file, "Open, standard choice"): SPM12 defaults for
  the reference time (middle of the TR), voxel size (2 mm), HRF, high-pass cut-off, AR(1), grand mean
  scaling to 100, and demeaning a modulator over the events of its condition (SPM12's default
  orthogonalization).
- ASSUMPTION, analysis mask: SPM12's default keeps voxels above 0.8 of the global mean in every scan.
  That default is meant for whole-head images. Here skull-stripping took the dark voxels out of the
  global mean, and 0.8 would drop about two thirds of nucleus accumbens. Voxels above 0.2 are kept, so
  that a VOI value is the mean over the VOI, as the Supplement describes; 0.8 is shown as a variant.
- Explosion events last 2 s, the `duration_explosion` of the dataset. The paper gives no duration.
- The realignment cost uses voxels at least two voxels inside the brain mask, because the deposited
  images were skull-stripped with a mask that is fixed in space, whose edge does not move with the head.
- A coregistration that moves the T1w brain out of the functional brain is rejected and the scanner's
  coordinates are kept (`coregister`). The 3% limit is a choice: the one participant it rejects
  (sub-013) loses 9 to 19%, and the largest loss among the others is 1.5%. The rule was added after a
  first full run. The notebook shows every imaging outcome with the rule turned off.
- The registration to MNI space uses random sampling. Its seed comes from the paper key and the word
  "normalization", since the result serves every imaging claim (`normalize`).
"""
import gzip
import io
import json
import os
import struct
import time
import warnings
import zipfile
import zlib

for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
           "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
# The same instructions on every machine, for numba, OpenBLAS and numpy. Without this the images differ in their last
# digits from one processor to the next, and counts of specifications near p = 0.05 differ by a few. It works only
# when this module is imported before numpy, so the notebooks import it first.
os.environ.setdefault("NUMBA_CPU_NAME", "haswell")
os.environ.setdefault("NUMBA_CPU_FEATURES", "+avx2,+fma,+bmi,+bmi2,+f16c,+popcnt,+sse4.2")
os.environ.setdefault("OPENBLAS_CORETYPE", "Haswell")
os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")      # avoids a crash on AMD Zen 4 and 5 (OpenBLAS#6021)
os.environ.setdefault("NPY_DISABLE_CPU_FEATURES", "AVX512F AVX512CD AVX512_KNL AVX512_KNM AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR")

import numba as nb
import numpy as np
import pandas as pd
import requests
import scipy.fft
import scipy.linalg
import scipy.ndimage as ndi
import scipy.optimize
import scipy.stats
from scipy.special import gammaln
from concurrent.futures import ThreadPoolExecutor

MASK_THRESHOLD = 0.2      # of the global mean, in every scan; see the docstring
DATASET, TAG = "ds004711", "1.0.0"
TR = 2.01
GRID_LO = np.array([-78, -112, -70])          # SPM12's default bounding box, 2 mm voxels
GRID_SHAPE = (79, 95, 79)
HO_URL = ("https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_atlases/repository/files/"
          "HarvardOxford%2F{}/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true")
SPM_URL = "https://raw.githubusercontent.com/spm/spm12/3085dac00ac804adb190a7e82c6ef11866c8af02/tpm/{}"
OSF_TABLE = "https://osf.io/download/aj5v4/?version=1"          # cabn_wide_175.Rdata, version 1
# the same file at OSF's storage service, alone and in a zip of its folder, for when the first address answers with a
# server error; OSF_MD5 makes sure that it is version 1
OSF_TABLE_STORE = "https://files.osf.io/v1/resources/fwezy/providers/osfstorage/63973e3c4cc86c06ba115b0a?version=1"
OSF_FOLDER = "https://files.osf.io/v1/resources/fwezy/providers/osfstorage/63973e276647da0660d366c4/?zip="     # /data, zipped
OSF_MD5 = "e1c659c4ca1a0ea9d4ef2a62d1e2f016"


# ---------------------------------------------------------------- reading
def fetch(url, tries=6):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=180)
            r.raise_for_status()
            return r.content
        except Exception as e:
            err = e
            time.sleep(2 * (k + 1))
    raise RuntimeError(f"{url}: {err}")


def list_files():
    """Every file of the pinned snapshot: name -> dict(size, id, urls)."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (DATASET, TAG))
    for k in range(6):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
        if r.ok and r.json().get("data"):
            return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}
        time.sleep(3 * (k + 1))
    raise RuntimeError(r.text[:300])


def read_tsv(files, name):
    d = pd.read_csv(io.BytesIO(fetch(files[name]["urls"][0])), sep="\t")
    if name.startswith("sub-"):
        d.insert(0, "sub", name[:7])
        if "_run-" in name:
            d.insert(1, "run", int(name.split("_run-")[1][:2]))
    return d


def load_events(files):
    """All BART displays, all delay discounting trials, and participants.tsv."""
    names = sorted(n for n in files if n.endswith("_events.tsv"))
    with ThreadPoolExecutor(16) as ex:
        parts = list(ex.map(lambda n: read_tsv(files, n), names))
    bart = pd.concat([p for n, p in zip(names, parts) if "task-bart" in n], ignore_index=True)
    dd = pd.concat([p for n, p in zip(names, parts) if "task-delay" in n], ignore_index=True)
    return bart, dd, read_tsv(files, "participants.tsv").rename(columns={"participant_id": "sub"})


def load_osf_table():
    """The paper's table with one row per participant (OSF fwezy, /data/cabn_wide_175.Rdata)."""
    import hashlib
    import warnings
    import rdata
    until, raw = time.time() + 720, b""                # OSF answers with server errors for minutes at a time
    while hashlib.md5(raw).hexdigest() != OSF_MD5:
        for read in (lambda: fetch(OSF_TABLE, tries=1), lambda: fetch(OSF_TABLE_STORE, tries=1),
                     lambda: zipfile.ZipFile(io.BytesIO(fetch(OSF_FOLDER, tries=1))).read("cabn_wide_175.Rdata")):
            try:
                raw = read()
                break
            except (RuntimeError, zipfile.BadZipFile, KeyError) as e:
                error = e
        else:
            if time.time() > until:
                raise error
            time.sleep(15)
            continue
        assert hashlib.md5(raw).hexdigest() == OSF_MD5
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        d = rdata.conversion.convert(rdata.parser.parse_data(raw))["cabn_osf_df"].reset_index(drop=True)
    for c in ("education", "income"):                  # as.numeric(<factor>) in the paper's code: the level's rank
        d[c] = pd.Series(d[c].cat.codes, index=d.index).astype(float).where(d[c].notna()) + 1
    for c in ("numeracy", "ospan", "gender"):
        d[c] = pd.to_numeric(d[c].astype(object).where(d[c].notna()), errors="coerce").astype(float)
    return d


def read_nifti(raw):
    """A float32 NIfTI-1 (.nii.gz bytes) as an array [t,] z, y, x and its voxel-to-world matrix."""
    try:
        from isal import isal_zlib
        b = isal_zlib.decompress(raw, 31)
    except Exception:
        b = gzip.decompress(raw)
    dim = struct.unpack("<8h", b[40:56])
    code = struct.unpack("<h", b[70:72])[0]
    dt = {2: "u1", 4: "<i2", 8: "<i4", 16: "<f4", 64: "<f8", 256: "i1", 512: "<u2"}[code]
    off = int(struct.unpack("<f", b[108:112])[0])
    slope, inter = struct.unpack("<2f", b[112:120])
    A = np.vstack([np.frombuffer(b[280:328], "<f4").reshape(3, 4), [0, 0, 0, 1]]).astype(float)
    shape = list(dim[1:1 + dim[0]])[::-1]
    a = np.frombuffer(b, dt, count=int(np.prod(shape)), offset=off).reshape(shape)
    if slope not in (0, 1) or inter:
        a = a * slope + inter
    return np.asarray(a, np.float32), A


def crop(runs, As, pad=3):
    """Cut the empty margin that skull-stripping left around the brain; same crop for every run."""
    m = np.any([r[:: max(1, len(r) // 8)].any(0) for r in runs], 0)
    s = []
    for ax in range(3):
        i = np.flatnonzero(m.any(tuple(a for a in range(3) if a != ax)))
        s.append(slice(max(0, i[0] - pad), min(m.shape[ax], i[-1] + pad + 1)))
    Bs = [A.copy() for A in As]
    for B, A in zip(Bs, As):
        B[:3, 3] = A[:3, :3] @ [s[2].start, s[1].start, s[0].start] + A[:3, 3]
    return [np.ascontiguousarray(r[:, s[0], s[1], s[2]]) for r in runs], Bs, s[0]


# ---------------------------------------------------------------- kernels
def gauss_kernel(fwhm_vox):
    s = fwhm_vox / np.sqrt(8 * np.log(2))
    r = int(np.ceil(3.5 * s))
    x = np.arange(-r, r + 1)
    k = np.exp(-x ** 2 / (2 * s ** 2))
    return (k / k.sum()).astype(np.float32)


@nb.njit(fastmath=True, cache=True)
def smooth3(v, kz, ky, kx, out, tmp):
    """Separable convolution with zeros outside the volume."""
    nz, ny, nx = v.shape
    r = len(kx) // 2
    for z in range(nz):
        for y in range(ny):
            for x in range(nx):
                out[z, y, x] = 0
            for j in range(-r, r + 1):
                w = kx[j + r]
                for x in range(max(0, -j), min(nx, nx - j)):
                    out[z, y, x] += w * v[z, y, x + j]
    r = len(ky) // 2
    for z in range(nz):
        for y in range(ny):
            for x in range(nx):
                tmp[z, y, x] = 0
            for j in range(max(-r, -y), min(r, ny - 1 - y) + 1):
                w = ky[j + r]
                for x in range(nx):
                    tmp[z, y, x] += w * out[z, y + j, x]
    r = len(kz) // 2
    for z in range(nz):
        for y in range(ny):
            for x in range(nx):
                out[z, y, x] = 0
        for j in range(max(-r, -z), min(r, nz - 1 - z) + 1):
            w = kz[j + r]
            for y in range(ny):
                for x in range(nx):
                    out[z, y, x] += w * tmp[z + j, y, x]


@nb.njit(fastmath=True, cache=True)
def sample_linear(v, M, pts, out):
    """v at M @ pts (x, y, z voxel coordinates); out is -1e9 outside the volume."""
    nz, ny, nx = v.shape
    for i in range(pts.shape[0]):
        px, py, pz = pts[i, 0], pts[i, 1], pts[i, 2]
        x = M[0, 0] * px + M[0, 1] * py + M[0, 2] * pz + M[0, 3]
        y = M[1, 0] * px + M[1, 1] * py + M[1, 2] * pz + M[1, 3]
        z = M[2, 0] * px + M[2, 1] * py + M[2, 2] * pz + M[2, 3]
        if x < 0 or y < 0 or z < 0 or x >= nx - 1 or y >= ny - 1 or z >= nz - 1:
            out[i] = -1e9
            continue
        a, b, c = int(x), int(y), int(z)
        fx, fy, fz = x - a, y - b, z - c
        out[i] = ((1 - fz) * ((1 - fy) * ((1 - fx) * v[c, b, a] + fx * v[c, b, a + 1])
                              + fy * ((1 - fx) * v[c, b + 1, a] + fx * v[c, b + 1, a + 1]))
                  + fz * ((1 - fy) * ((1 - fx) * v[c + 1, b, a] + fx * v[c + 1, b, a + 1])
                          + fy * ((1 - fx) * v[c + 1, b + 1, a] + fx * v[c + 1, b + 1, a + 1])))


@nb.njit(fastmath=True, cache=True)
def sample_cubic(c, M, pts, idx, out):
    """Cubic B-spline interpolation from coefficients c; written to out.flat[idx], 0 outside."""
    nz, ny, nx = c.shape
    o = out.ravel()
    wx = np.empty(4, np.float32)
    wy = np.empty(4, np.float32)
    wz = np.empty(4, np.float32)
    for i in range(pts.shape[0]):
        px, py, pz = pts[i, 0], pts[i, 1], pts[i, 2]
        x = M[0, 0] * px + M[0, 1] * py + M[0, 2] * pz + M[0, 3]
        y = M[1, 0] * px + M[1, 1] * py + M[1, 2] * pz + M[1, 3]
        z = M[2, 0] * px + M[2, 1] * py + M[2, 2] * pz + M[2, 3]
        if x < 0 or y < 0 or z < 0 or x > nx - 1 or y > ny - 1 or z > nz - 1:
            o[idx[i]] = 0
            continue
        a, b, d = int(x), int(y), int(z)
        for w, f in ((wx, x - a), (wy, y - b), (wz, z - d)):
            g = 1 - f
            w[0] = g * g * g / 6
            w[1] = (4 - 6 * f * f + 3 * f * f * f) / 6
            w[2] = (4 - 6 * g * g + 3 * g * g * g) / 6
            w[3] = f * f * f / 6
        s = 0.0
        if 1 <= a < nx - 2 and 1 <= b < ny - 2 and 1 <= d < nz - 2:
            for k in range(4):
                for j in range(4):
                    row = c[d - 1 + k, b - 1 + j]
                    s += wz[k] * wy[j] * (wx[0] * row[a - 1] + wx[1] * row[a]
                                          + wx[2] * row[a + 1] + wx[3] * row[a + 2])
        else:
            for k in range(4):
                zz = d - 1 + k
                zz = -zz if zz < 0 else (2 * nz - 2 - zz if zz >= nz else zz)
                for j in range(4):
                    yy = b - 1 + j
                    yy = -yy if yy < 0 else (2 * ny - 2 - yy if yy >= ny else yy)
                    for q in range(4):
                        xx = a - 1 + q
                        xx = -xx if xx < 0 else (2 * nx - 2 - xx if xx >= nx else xx)
                        s += wz[k] * wy[j] * wx[q] * c[zz, yy, xx]
        o[idx[i]] = s


# ---------------------------------------------------------------- realignment
def rigid(p):
    """Translations (mm) and rotations (rad) to a 4 x 4 matrix, SPM12's order T Rx Ry Rz."""
    cx, cy, cz = np.cos(p[3:]); sx, sy, sz = np.sin(p[3:])
    Rx = np.array([[1, 0, 0], [0, cx, sx], [0, -sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, sz, 0], [-sz, cz, 0], [0, 0, 1]])
    M = np.eye(4); M[:3, :3] = Rx @ Ry @ Rz; M[:3, 3] = p[:3]
    return M


def rigid_params(M):
    R = M[:3, :3]
    ry = np.arcsin(np.clip(R[0, 2], -1, 1))
    return np.array([*M[:3, 3], np.arctan2(R[1, 2], R[2, 2]), ry, np.arctan2(R[0, 1], R[0, 0])])


def brain_mask(mean_img):
    return ndi.binary_fill_holes(mean_img > 0.2 * np.percentile(mean_img[mean_img > 0], 90))


class Realigner:
    """Gauss-Newton rigid registration to a reference image, smoothed at 5 mm like spm_realign."""

    def __init__(self, ref, A, mask):
        self.A, self.iA = A, np.linalg.inv(A)
        self.run_iA = self.iA
        vox = np.sqrt((A[:3, :3] ** 2).sum(0))
        self.k = [gauss_kernel(5 / v) for v in vox[::-1]]
        self.set_run(A, mask)
        inner = ndi.binary_erosion(mask, np.ones((3, 3, 3)), iterations=2)
        z, y, x = np.nonzero(inner)
        keep = np.arange(len(z)) % max(1, len(z) // 12000) == 0
        vx = np.c_[x, y, z, np.ones(len(x))][keep].astype(float)
        self.vx = vx[:, :3]
        w = (vx @ A.T)[:, :3]
        g = self.prep(ref)
        gz, gy, gx = np.gradient(g)
        zi, yi, xi = vx[:, 2].astype(int), vx[:, 1].astype(int), vx[:, 0].astype(int)
        gv = np.c_[gx[zi, yi, xi], gy[zi, yi, xi], gz[zi, yi, xi]] @ self.iA[:3, :3]
        self.G = g[zi, yi, xi].astype(float)
        D = []
        for j in range(6):                             # derivative of the reference for each parameter
            e = np.zeros(6); e[j] = 1e-4
            dM = (rigid(e) - np.eye(4)) / 1e-4
            D.append(((w @ dM[:3, :3].T + dM[:3, 3]) * gv).sum(1))
        self.X = np.column_stack([self.G] + D)
        self.buf = np.empty(len(self.G), np.float64)

    def set_run(self, A, mask):
        """The voxel-to-world matrix and brain mask of the volumes to be registered."""
        self.run_iA = np.linalg.inv(A)
        self.mask = mask.astype(np.float32)
        n = self._sm(self.mask)
        self.norm = np.where(n > 0.05, n, np.inf).astype(np.float32)

    def _sm(self, v):
        o = np.empty_like(v); t = np.empty_like(v)
        smooth3(v, *self.k, o, t)
        return o

    def prep(self, v):
        return self._sm(v * self.mask) / self.norm

    def fit(self, v, M, tol=2e-3):
        """Matrix that takes the reference's world coordinates to this volume's, started at M."""
        s = self.prep(v)
        pinv = None
        for it in range(20):
            sample_linear(s, self.run_iA @ M @ self.A, self.vx, self.buf)
            ok = self.buf > -1e8
            if ok.all():
                if pinv is None:
                    pinv = np.linalg.pinv(self.X)
                b = pinv @ self.buf
            else:
                b = np.linalg.lstsq(self.X[ok], self.buf[ok], rcond=None)[0]
            d = b[1:] / b[0]
            M = M @ np.linalg.inv(rigid(d))
            if np.abs(d[:3]).max() < tol and np.abs(d[3:]).max() < tol / 100:
                break
        return M


def realign(runs, As):
    """Two passes over one or more runs of a task. Returns matrices [run][t] and the mean image.

    A matrix takes world coordinates of the first run to those of the volume. Runs start from the same
    position, except when their slice positions differ (sub-112, who left the scanner between the two
    BART runs): then from the assumption that the slices were placed on the same part of the brain.
    """
    A = As[0]
    moved = [np.abs(a - A).max() > 0.1 for a in As]
    quick = [r[:: max(1, len(r) // 20)].mean(0) for r in runs]
    shared = brain_mask(np.mean([q for q, m in zip(quick, moved) if not m], 0))
    masks = [brain_mask(q) if m else shared for q, m in zip(quick, moved)]
    R = Realigner(runs[0][0], A, shared)
    Ms = []
    for r, a, k, m in zip(runs, As, masks, moved):
        R.set_run(a, k)
        M, out = a @ np.linalg.inv(A) if m else np.eye(4), []
        for v in r[::3]:                               # every third volume is enough for the mean image
            M = R.fit(v, M, 0.01)
            out.append(M)
        Ms.append(out)
    vx = np.stack(np.meshgrid(*[np.arange(n) for n in runs[0].shape[1:]], indexing="ij"), -1)
    pts = vx.reshape(-1, 3)[:, ::-1].astype(float)
    acc = np.zeros(len(pts)); n = np.zeros(len(pts)); buf = np.empty(len(pts))
    for r, M, a in zip(runs, Ms, As):
        for v, m in zip(r[::3], M):
            sample_linear(v, np.linalg.inv(a) @ m @ A, pts, buf)
            ok = buf > -1e8
            acc[ok] += buf[ok]; n += ok
    mean = (acc / np.maximum(n, 1)).reshape(runs[0].shape[1:]).astype(np.float32)
    R = Realigner(mean, A, shared)
    out = []
    for r, Mr, a, k in zip(runs, Ms, As, masks):
        R.set_run(a, k)
        out.append([R.fit(v, Mr[t // 3]) for t, v in enumerate(r)])
    return out, mean


# ---------------------------------------------------------------- slice timing
def slice_time(run, times, ref=TR / 2):
    """Shift each slice to the middle of the TR in Fourier space, padded as spm_slice_timing does."""
    T = len(run)
    n = 2 ** (int(np.floor(np.log2(T))) + 1)
    f = np.arange(n // 2 + 1) / n
    out = np.zeros_like(run)
    w = np.linspace(0, 1, n - T + 2, dtype=np.float32)[1:-1, None]
    for z, st in enumerate(times):
        use = run[:, z].any(0)
        x = run[:, z][:, use]
        if not use.any():
            continue
        p = np.concatenate([x, x[-1:] * (1 - w) + x[:1] * w])
        ph = np.exp(2j * np.pi * f * (ref - st) / TR).astype(np.complex64)
        ph[-1] = ph[-1].real
        y = scipy.fft.irfft(scipy.fft.rfft(p, axis=0) * ph[:, None], n, axis=0)[:T]
        o = out[:, z]; o[:, use] = y
    return out


# ---------------------------------------------------------------- coregistration (NMI)
@nb.njit(fastmath=True, cache=True)
def joint_hist(v, M, pts, gbin, nbin):
    nz, ny, nx = v.shape
    H = np.zeros((nbin, nbin))
    for i in range(pts.shape[0]):
        px, py, pz = pts[i, 0], pts[i, 1], pts[i, 2]
        x = M[0, 0] * px + M[0, 1] * py + M[0, 2] * pz + M[0, 3]
        y = M[1, 0] * px + M[1, 1] * py + M[1, 2] * pz + M[1, 3]
        z = M[2, 0] * px + M[2, 1] * py + M[2, 2] * pz + M[2, 3]
        if x < 0 or y < 0 or z < 0 or x >= nx - 1 or y >= ny - 1 or z >= nz - 1:
            continue
        a, b, c = int(x), int(y), int(z)
        fx, fy, fz = x - a, y - b, z - c
        f = ((1 - fz) * ((1 - fy) * ((1 - fx) * v[c, b, a] + fx * v[c, b, a + 1])
                         + fy * ((1 - fx) * v[c, b + 1, a] + fx * v[c, b + 1, a + 1]))
             + fz * ((1 - fy) * ((1 - fx) * v[c + 1, b, a] + fx * v[c + 1, b, a + 1])
                     + fy * ((1 - fx) * v[c + 1, b + 1, a] + fx * v[c + 1, b + 1, a + 1])))
        k = int(f)
        w = f - k
        if k >= nbin - 1:
            k, w = nbin - 2, 1.0
        H[gbin[i], k] += 1 - w
        H[gbin[i], k + 1] += w
    return H


def coregister(mean, A, t1, At, start=None, nbin=32, reject=True):
    """Rigid matrix from T1w world coordinates to the mean image's, maximizing NMI (spm_coreg).

    The deposited images are skull-stripped, and the mask of the functional images is looser than that
    of the T1w, so matching whole images pulls the brain's edges together and shifts the functional
    image down by several mm. Only points at least 6 mm inside the T1w brain are used, and the coil's
    intensity gradient is divided out of both images first.

    A result that moves more than 3% of those points out of the functional brain, compared with the
    scanner's own coordinates, is a wrong optimum: the scanner's coordinates are kept. reject=False turns
    this rule off. Returns the matrix, the NMI, the parameters, whether the rule applied, and the change in
    the share of inner T1w points with functional signal.
    """
    def flat(v, vox, fwhm):
        """Local intensity: v over its 40 mm neighbourhood mean, lightly smoothed, in 0 to nbin - 1."""
        m = (v > 0).astype(np.float32)
        sm = lambda x, f: ndi.gaussian_filter(x, [f / 2.355 / u for u in vox[::-1]], mode="constant")
        r = np.where(m > 0, v / np.maximum(sm(v, 40) / np.maximum(sm(m, 40), 1e-3), 1e-3), 0)
        r = sm(r.astype(np.float32), fwhm)
        lo, hi = np.percentile(r[m > 0], [2, 98])
        return (np.clip((r - lo) / (hi - lo), 0, 1) * (nbin - 1)).astype(np.float32)
    sub = ndi.uniform_filter(t1, 2, origin=-1)[::2, ::2, ::2]
    As = At @ np.array([[2, 0, 0, .5], [0, 2, 0, .5], [0, 0, 2, .5], [0, 0, 0, 1.0]])
    F = flat(mean, np.sqrt((A[:3, :3] ** 2).sum(0)), 2.0)
    G = flat(sub, np.array([2.0, 2, 2]), 4.0)
    inner = ndi.binary_erosion(ndi.binary_fill_holes(sub > 0.05 * sub.max()), iterations=3)
    iA = np.linalg.inv(A)
    zyx = np.argwhere(inner)
    C = np.eye(4); C[:3, 3] = As[:3, :3] @ zyx.mean(0)[::-1] + As[:3, 3]       # rotate about the centre
    iC = np.linalg.inv(C)
    sm = gauss_kernel(2.0).astype(float)
    p = np.zeros(6)
    unit = np.array([1, 1, 1, 0.02, 0.02, 0.02])
    if start is not None:                              # the other task's result
        p = rigid_params(iC @ start @ C) / unit
    for step in (8, 2):
        g = zyx[::step]
        gb = np.rint(G[g[:, 0], g[:, 1], g[:, 2]]).astype(np.int64)
        pts = g[:, ::-1].astype(float)

        def cost(q):
            H = joint_hist(F, iA @ C @ rigid(q * unit) @ iC @ As, pts, gb, nbin)
            H = ndi.convolve1d(ndi.convolve1d(H, sm, axis=0, mode="constant"), sm, axis=1, mode="constant") + 1e-12
            H /= H.sum()
            a, b = H.sum(0), H.sum(1)
            return ((a * np.log(a)).sum() + (b * np.log(b)).sum()) / -(H * np.log(H)).sum()
        r = scipy.optimize.minimize(cost, p, method="Powell",
                                    options=dict(xtol=0.02, ftol=1e-6, maxiter=8))
        p = r.x
    signal = (mean > 0.1 * np.percentile(mean, 98)).astype(np.float32)
    q = zyx[::20, ::-1].astype(float)

    def kept(M):
        """Share of the inner T1w points, among those in the field of view, that have functional signal."""
        m = iA @ M @ As
        v = (q @ m[:3, :3].T + m[:3, 3])[:, ::-1]
        v = v[((v >= 1) & (v <= np.array(mean.shape) - 2)).all(1)]
        return ndi.map_coordinates(signal, v.T, order=0).mean()
    M = C @ rigid(p * unit) @ iC
    gain = float(kept(M) - kept(np.eye(4)))
    if reject and gain < -0.03:
        return np.eye(4), -r.fun, np.zeros(6), True, gain
    return M, -r.fun, p * unit, False, gain


# ---------------------------------------------------------------- normalization
def template():
    """nilearn's MNI152 (ICBM 2009a) brain at 2 mm, as an ANTs image."""
    import ants
    import nibabel as nib
    from nilearn.datasets import load_mni152_template
    im = nib.as_closest_canonical(load_mni152_template(resolution=2))
    a = np.array(im.dataobj, np.float32)
    a[a < 0.05] = 0                                    # interpolation residue outside the brain
    return _ants_image(a, im.affine)


def _ants_image(a, A):
    """ANTs image from an x, y, z array and a RAS matrix."""
    import ants
    L = np.diag([-1, -1, 1, 1.0]) @ A
    sp = np.sqrt((L[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.ascontiguousarray(a, np.float32), origin=list(L[:3, 3]), spacing=list(sp),
                           direction=L[:3, :3] / sp)


def normalize(t1, At, tmpl, seed_add=0):
    """SyN from T1w to MNI. Returns, for each voxel of the 2 mm output grid, its T1w world coordinate.

    The registration samples the images with a random jitter. The step serves every imaging claim, so its
    seed is made from the step's name in the way the protocol makes a claim's. seed_add is added to it.
    """
    import ants
    ants.config.set_ants_deterministic(True, seed_value=zlib.crc32(b"tisdall-2023/normalization") % 2 ** 31 + seed_add)
    # 2 mm version of the T1w
    sm = ndi.uniform_filter(t1, 2, origin=-1)[::2, ::2, ::2]
    A2 = At @ np.array([[2, 0, 0, .5], [0, 2, 0, .5], [0, 0, 2, .5], [0, 0, 0, 1.0]])
    mov = _ants_image(sm.transpose(2, 1, 0), A2)
    mov = ants.n4_bias_field_correction(mov, mask=ants.get_mask(mov, cleanup=0, low_thresh=1), shrink_factor=4,
                                        convergence={"iters": [20, 20, 10], "tol": 1e-6})
    reg = ants.registration(tmpl, mov, type_of_transform="SyN", syn_metric="mattes", syn_sampling=32,
                            reg_iterations=(30, 20, 0), singleprecision=True,
                            aff_random_sampling_rate=0.2, aff_iterations=(200, 100, 50, 0))
    Ag = np.diag([2.0, 2, 2, 1]); Ag[:3, 3] = GRID_LO
    out = _ants_image(np.zeros(GRID_SHAPE, np.float32), Ag)
    ijk = np.stack(np.meshgrid(*[np.arange(n) for n in sm.shape[::-1]], indexing="ij"), -1)
    world = ijk @ A2[:3, :3].T + A2[:3, 3]
    co = []
    for d in range(3):                                 # warp the coordinates themselves, offset so 0 = outside
        w = ants.apply_transforms(out, _ants_image(world[..., d] + 1000, A2), reg["fwdtransforms"],
                                  interpolator="linear")
        co.append(w.numpy() - 1000)
    warped = ants.apply_transforms(out, mov, reg["fwdtransforms"], interpolator="linear").numpy()
    for f in set(reg["fwdtransforms"] + reg["invtransforms"]):
        if os.path.exists(f):
            os.remove(f)
    return np.stack(co, -1), warped


def grid_atlas(name_or_bytes, vol=None):
    """An atlas on the output grid (x, y, z), by nearest voxel of its own grid."""
    import nibabel as nib
    b = name_or_bytes
    im = nib.Nifti1Image.from_bytes(gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b)
    g = np.stack(np.meshgrid(*[np.arange(n) for n in GRID_SHAPE], indexing="ij"), -1) * 2 + GRID_LO
    v = np.rint(np.c_[g.reshape(-1, 3), np.ones(g[..., 0].size)] @ np.linalg.inv(im.affine).T).astype(int)[:, :3]
    a = np.asarray(im.dataobj)
    ok = ((v >= 0) & (v < a.shape[:3])).all(1)
    out = np.zeros((len(v),) + a.shape[3:], a.dtype)
    out[ok] = a[v[ok, 0], v[ok, 1], v[ok, 2]]
    return out.reshape(GRID_SHAPE + a.shape[3:])


def load_rois():
    """The four VOIs (Supplement, Volumes of Interest) and the Neuromorphometrics labels."""
    cort = grid_atlas(fetch(HO_URL.format("HarvardOxford-cort-prob-2mm.nii.gz")))
    sub = grid_atlas(fetch(HO_URL.format("HarvardOxford-sub-prob-2mm.nii.gz")))
    import re
    lab = lambda x: re.findall(r'<label index="(\d+)"[^>]*>([^<]+)</label>', x)
    base = HO_URL.replace("HarvardOxford%2F{}", "{}")
    cl = {n: int(i) for i, n in lab(fetch(base.format("HarvardOxford-Cortical.xml")).decode())}
    sl = {n: int(i) for i, n in lab(fetch(base.format("HarvardOxford-Subcortical.xml")).decode())}
    y = np.arange(GRID_SHAPE[1]) * 2 + GRID_LO[1]
    t = lambda a, n: a[..., n] >= 20
    roi = {"nacc": t(sub, sl["Left Accumbens"]) | t(sub, sl["Right Accumbens"]),
           "ains": t(cort, cl["Insular Cortex"]) & (y >= 0)[None, :, None],
           "mpfc": t(cort, cl["Frontal Medial Cortex"]),
           "thal": t(sub, sl["Left Thalamus"]) | t(sub, sl["Right Thalamus"])}
    nm = np.rint(grid_atlas(fetch(SPM_URL.format("labels_Neuromorphometrics.nii")))).astype(int)
    xml = fetch(SPM_URL.format("labels_Neuromorphometrics.xml")).decode()
    names = {int(i): n for i, n in re.findall(r"<index>(\d+)</index><name>([^<]+)</name>", xml)}
    return roi, nm, names


# ---------------------------------------------------------------- GLM
def hrf(dt):
    """spm_hrf with default parameters."""
    u = np.arange(0, int(32 / dt) + 1) * dt
    g = lambda a: np.exp((a - 1) * np.log(np.maximum(u, 1e-12)) - u - gammaln(a)) * (u > 0)
    h = g(6.0) - g(16.0) / 6
    return h / h.sum()


def regressor(on, dur, amp, T):
    """Boxcars convolved with the HRF, 16 bins per TR, sampled at the middle of each TR (SPM12)."""
    dt = TR / 16
    n = T * 16 + 32
    u = np.zeros(n + 1)
    for o, d, a in zip(on, dur, amp):
        i = int(round(o / dt)) + 32
        j = int(round((o + d) / dt)) + 32
        i, j = max(i, 0), max(j, 0)
        if i <= n:
            u[i] += a
            u[min(max(j, i + 1), n)] -= a
    u = np.cumsum(u[:-1])
    return np.convolve(u, hrf(dt))[32 + 7:][: T * 16: 16]


def dct_basis(T, cut=128.0):
    k = int(np.floor(2 * (T * TR) / cut + 1))
    X = scipy.fft.dct(np.eye(T), axis=1, norm="ortho")
    return X[:, 1:k]


def reml_ar1(C, X, iters=32):
    """spm_reml with SPM12's 'AR(0.2)' covariance components; C is the pooled covariance of one run."""
    n = len(C)
    a = 0.2
    lag = np.arange(n)
    Q = [scipy.linalg.toeplitz(a ** lag), scipy.linalg.toeplitz(np.where(lag > 0, lag * a ** np.maximum(lag - 1, 0), 0.0))]
    X = scipy.linalg.orth(X)
    C = C / np.trace(C) * n
    h = np.array([1.0, 0.0])
    for it in range(iters):
        V = h[0] * Q[0] + h[1] * Q[1]
        iV = np.linalg.inv(V)
        iVX = iV @ X
        P = iV - iVX @ np.linalg.solve(X.T @ iVX, iVX.T)
        PQ = [P @ q for q in Q]
        PC = P @ C
        g = np.array([-0.5 * np.trace(pq) + 0.5 * (pq * PC.T).sum() for pq in PQ])
        H = np.array([[0.5 * (p * q.T).sum() for q in PQ] for p in PQ])
        d = np.linalg.solve(H, g)
        new = h + d
        k = 1.0
        while k > 1e-3 and (new[0] <= 0 or np.linalg.eigvalsh(new[0] * Q[0] + new[1] * Q[1])[0] <= 0):
            k /= 2                                     # keep the covariance positive definite
            new = h + k * d
        h = new
        if np.abs(d).max() < 1e-4:
            break
    V = h[0] * Q[0] + h[1] * Q[1]
    w, U = np.linalg.eigh(V)
    w = np.maximum(w, w.max() * 1e-4)
    V = (U * w) @ U.T
    s = n / np.trace(V)
    W = (U / np.sqrt(w * s)) @ U.T
    return W, h[1] / h[0]


def contrast_weights(X, cons, WK):
    """Row vectors that turn a voxel's time course into contrast estimates; WK filters and whitens."""
    KX = WK @ X
    return np.array([c @ np.linalg.pinv(KX) @ WK for c in cons])


def estimable(X, c):
    """Largest error in writing c as a combination of the rows of X."""
    return np.abs(c - c @ np.linalg.pinv(X) @ X).max()


# ---------------------------------------------------------------- models
BART_MODELS = [(b1, b2) for b2 in "ab" for b1 in "abc"]        # B1 (c) is a variant, see bart_designs
DD_MODELS = [(c1, c2) for c1 in "abc" for c2 in "ab"]
IMAGES = ([f"{k}|B1{m[0]}|B2{m[1]}" for m in BART_MODELS for k in ("avg", "par", "lex")]
          + [f"{k}|C1{m[0]}|C2{m[1]}" for m in DD_MODELS for k in ("imm", "del")])
MAIN = {"avg": "avg|B1a|B2a", "par": "par|B1a|B2a", "lex": "lex|B1a|B2a",
        "imm": "imm|C1c|C2b", "del": "del|C1c|C2b"}            # the deciding readings of the claims file


def bart_columns(ev, T, b1):
    """Display, modulator and explosion regressors of one run: lin, exp, con, 3 modulators, explosions.

    b1 = a: pump number of the display in its trial, demeaned over the displays of that balloon type.
    b1 = b: the same number demeaned within each trial.
    b1 = c: a variant from the dataset, not named in the claims file. Only the displays that have a
            value in the dataset's `pumps_demean_type`, which is missing on cash-out displays and on
            the pump that explodes, are in the balloon regressors.
    Returns raw events so that the caller can demean over one run or both.
    """
    e = ev.copy()
    e["n"] = e.balloon_idx.astype(float)
    if b1 == "b":
        e["n"] -= e.groupby("balloon_number").n.transform("mean")
    if b1 == "c":
        e = e[e.pumps_demean_type.notna()]
    return e, ev[ev.onset_explosion.notna()]


def bart_designs(evs, Ts, motion, b1):
    """Condition columns per run, demeaned over both runs (one session) and per run (two sessions)."""
    parts = [bart_columns(ev, T, b1) for ev, T in zip(evs, Ts)]
    means = pd.concat([p[0] for p in parts]).groupby("balloon_type").n.mean()
    one, two = [], []
    for (e, x), T, m in zip(parts, Ts, motion):
        main, mods = [], []
        for b in ("linear", "exponential", "control"):
            q = e[e.balloon_type == b]
            main.append(regressor(q.onset, q.duration, np.ones(len(q)), T))
            mods.append(regressor(q.onset, q.duration, q.n, T))
        expl = regressor(x.onset_explosion, x.duration_explosion, np.ones(len(x)), T)
        run_means = [e[e.balloon_type == b].n.mean() for b in ("linear", "exponential", "control")]
        for store, mu in ((one, [means[b] for b in ("linear", "exponential", "control")]), (two, run_means)):
            store.append(np.column_stack(main + [p - c * a for p, c, a in zip(mods, mu, main)] + [expl, m]))
    return one, two


BART_CON = np.array([[1, 1, -2, 0, 0, 0], [0, 0, 0, 1, 1, -2], [1, -1, 0, 0, 0, 0]], float)


def dd_design(ev, T, motion, c1, c2):
    """Design matrices and contrasts (imm, del) for one reading of the delay discounting model."""
    pair = list(zip(ev.delay_sooner, ev.delay_later))
    col = lambda keep: (lambda q: regressor(q.onset, q.duration, np.ones(len(q)), T))(ev[[p in keep for p in pair]])
    P = {"02": (0, 2), "04": (0, 4), "24": (2, 4), "26": (2, 6), "46": (4, 6)}
    S = lambda *k: {P[i] for i in k}
    rest = ([col(S("46"))] if c2 == "a" else []) + [motion, np.ones(T)]
    pad = lambda c, X: np.r_[c, np.zeros(X.shape[1] - len(c))]
    imm, non, two, four = S("02", "04"), S("24", "26"), S("02", "24"), S("04", "26")
    if c1 == "a":
        X = np.column_stack([col(S(k)) for k in ("02", "04", "24", "26")] + rest)
        return [(X, pad([.5, .5, -.5, -.5], X)), (X, pad([.5, -.5, .5, -.5], X))]
    if c1 == "b":
        X1 = np.column_stack([col(imm), col(non)] + rest)
        X2 = np.column_stack([col(two), col(four)] + rest)
        return [(X1, pad([1, -1], X1)), (X2, pad([1, -1], X2))]
    X = np.column_stack([col(imm), col(non), col(two), col(four)] + rest)
    return [(X, pad([1, -1, 0, 0], X)), (X, pad([0, 0, 1, -1], X))]


def whitener(Y, X, ntest):
    """High-pass filter and AR(1) whitening of one run, pooled over voxels that respond (SPM12)."""
    T = len(Y)
    X0 = dct_basis(T)
    Xf = np.column_stack([X, X0])
    X0f = np.column_stack([X[:, ntest:], X0])
    U, Un = scipy.linalg.orth(Xf), scipy.linalg.orth(X0f)
    Yf = Y.astype(np.float32)
    tot = (Yf ** 2).sum(0)
    rss = tot - ((U.T.astype(np.float32) @ Yf) ** 2).sum(0)
    rs0 = tot - ((Un.T.astype(np.float32) @ Yf) ** 2).sum(0)
    d1, d2 = U.shape[1] - Un.shape[1], T - U.shape[1]
    F = (rs0 - rss) / d1 / np.maximum(rss / d2, 1e-9)
    sel = F > scipy.stats.f.isf(0.001, d1, d2)
    if sel.sum() < 500:
        sel = F >= np.sort(F)[-500]
    Z = Yf[:, sel] / np.sqrt(rss[sel] / d2)
    W, ar = reml_ar1((Z @ Z.T).astype(float) / sel.sum(), Xf)
    return W - X0 @ (X0.T @ W), ar


class Grid:
    """The output grid: voxels of the brain, and the wider set to sample so that smoothing is right."""

    def __init__(self, tmpl):
        t = tmpl.numpy()
        g = np.stack(np.meshgrid(*[np.arange(n) for n in GRID_SHAPE], indexing="ij"), -1) * 2 + GRID_LO
        o = np.array(tmpl.origin); D = np.array(tmpl.direction); L = g * [-1, -1, 1]
        v = np.rint(((L - o) @ D) / np.array(tmpl.spacing)).astype(int)
        ok = ((v >= 0) & (v < t.shape)).all(-1)
        b = np.zeros(GRID_SHAPE, bool)
        b[ok] = t[tuple(v[ok].T)] > 0
        self.brain = ndi.binary_fill_holes(b)                  # x, y, z
        wide = ndi.binary_dilation(self.brain, iterations=4)
        self.k = gauss_kernel(4 / 2)
        zyx = lambda m: np.flatnonzero(m.transpose(2, 1, 0))
        self.ib, self.iw = zyx(self.brain), zyx(wide)          # indices into z, y, x order
        self.shape = GRID_SHAPE[::-1]
        # left motor cortex, for the check that events and images share a clock (responses were made with
        # the right hand); an 8 mm sphere at the hand area, a standard choice
        d = np.sqrt(((g - [-38, -24, 56]) ** 2).sum(-1))
        self.hand = np.flatnonzero((d <= 8).transpose(2, 1, 0).ravel()[self.ib])
        # and early visual cortex on both sides, which answers to the display and not to the button
        d = np.minimum(*[np.sqrt(((g - [x, -94, -2]) ** 2).sum(-1)) for x in (-12, 12)])
        self.visual = np.flatnonzero((d <= 8).transpose(2, 1, 0).ravel()[self.ib])

    def vector(self, vol_xyz):
        return vol_xyz.transpose(2, 1, 0).ravel()[self.ib]

    def volume(self, vec, fill=np.nan):
        o = np.full(self.shape, fill, np.float32)
        o.ravel()[self.ib] = vec
        return o.transpose(2, 1, 0)


def to_mni(run, Ms, A, C, warp_xyz, grid):
    """Resample each volume once (cubic B-spline) through motion, coregistration and warp; smooth."""
    pts = warp_xyz.transpose(2, 1, 0, 3).reshape(-1, 3)[grid.iw].astype(np.float32)
    Y = np.empty((len(run), len(grid.ib)), np.float32)
    g = np.empty(len(run))
    vol = np.zeros(grid.shape, np.float32); o = np.empty_like(vol); t = np.empty_like(vol)
    iA = np.linalg.inv(A)
    for i, (v, M) in enumerate(zip(run, Ms)):
        c = ndi.spline_filter(v, 3, output=np.float32, mode="mirror")
        sample_cubic(c, (iA @ M @ C).astype(np.float32), pts, grid.iw, vol)
        smooth3(vol, grid.k, grid.k, grid.k, o, t)
        g[i] = o[o > o.mean() / 8].mean()
        Y[i] = o.ravel()[grid.ib]
    return Y, g


def motion_regressors(Ms):
    p = np.array([rigid_params(M) for M in Ms])
    return p


def process_subject(sub, files, ev_bart, ev_dd, slice_times, tmpl, grid, seeds=(0,), reject=True):
    """Contrast images of one participant for every reading, and quality measures.

    seeds: what is added to the registration's seed. The results of the first are returned in the
    dictionary itself and those of any other under out["alt"][seed]. reject: see `coregister`.
    """
    tick = time.time()
    log = {}

    def lap(k):
        nonlocal tick
        log[k] = log.get(k, 0) + time.time() - tick
        tick = time.time()
    f = lambda s: f"{sub}/func/{sub}_task-{s}_bold.nii.gz"
    t1s = sorted(n for n in files if n.startswith(f"{sub}/anat/"))
    names = [f("bart_run-01"), f("bart_run-02")] + ([f("delaydiscounting")] if f("delaydiscounting") in files else [])
    with ThreadPoolExecutor(4) as ex:
        raw = list(ex.map(lambda n: fetch(files[n]["urls"][0]), names + t1s[-1:]))
    lap("fetch")
    t1, At = read_nifti(raw.pop())
    out = {"sub": sub, "t1": t1s[-1], "alt": {k: {} for k in seeds[1:]}}
    res = {seeds[0]: out, **out["alt"]}
    warps = {}
    for k, o in res.items():
        warps[k], warped = normalize(t1, At, tmpl, k)
        wt = warped.transpose(2, 1, 0).ravel()[grid.ib]; tv = grid_template(tmpl, grid)
        ok = (wt > 0) & (tv > 0)
        o["norm_r"] = float(np.corrcoef(wt[ok], tv[ok])[0, 1])
        o["t1_mni"] = (wt / np.percentile(wt[ok], 99)).astype(np.float16)
        o["images"] = np.full((len(IMAGES), len(grid.ib)), np.nan, np.float32)
    lap("normalize")
    for task in ("bart", "dd")[: 2 if len(names) == 3 else 1]:
        raws = [raw.pop(0) for _ in range(2 if task == "bart" else 1)]
        runs, As = [], []
        for r in raws:
            d, A = read_nifti(r); runs.append(d); As.append(A)
        runs, As, zs = crop(runs, As)
        A = As[0]
        del raws, d
        lap("read")
        Ms, mean = realign(runs, As)
        lap("realign")
        start = None if task == "bart" else C
        if task == "bart" and np.abs(As[1] - A).max() > 0.1:
            start = np.linalg.inv(Ms[1][0])            # the T1w used was taken just before run 2
        if task == "dd" and np.abs(bart_A - As_last).max() > 0.1:
            start = None                               # the same session position as the T1w
        C, nmi, cp, out[f"coreg_rejected_{task}"], out[f"coreg_gain_{task}"] = coregister(mean, A, t1, At, start=start, reject=reject)
        if task == "bart":
            bart_A, As_last = A, As[1]
        out[f"nmi_{task}"], out[f"coreg_{task}"] = nmi, cp
        lap("coregister")
        mot = [motion_regressors(M) for M in Ms]
        out[f"motion_{task}"] = mot
        for i in range(len(runs)):
            runs[i] = slice_time(runs[i], np.asarray(slice_times)[zs])
        lap("slice timing")
        for k, o in res.items():
            first_level(o, task, runs, Ms, As, C, warps[k], grid, mot, ev_bart, ev_dd, lap)
    for o in res.values():
        o["images"] = o["images"].astype(np.float16)
    out["log"] = log
    return out


def first_level(out, task, runs, Ms, As, C, warp, grid, mot, ev_bart, ev_dd, lap):
    """Resample one task's runs to MNI space through one warp, fit every model, store the contrasts in out."""
    images = out["images"]
    Ys, gs = [], []
    for i in range(len(runs)):
        Y, g = to_mni(runs[i], Ms[i], As[i], C, warp, grid)
        Ys.append(Y); gs.append(g)
    lap("resample+smooth")
    low = np.min([(Y / g[:, None]).min(0) for Y, g in zip(Ys, gs)], 0)   # lowest value over scans, in global means
    keep = low > MASK_THRESHOLD
    out[f"low_{task}"] = low.astype(np.float16)
    out[f"epi_{task}"] = (Ys[0].mean(0) / gs[0].mean()).astype(np.float16)
    out[f"nvox_{task}"] = int(keep.sum())
    Ts = [len(Y) for Y in Ys]
    out[f"ts_{task}"] = [Y[:, grid.hand].mean(1) / g.mean() * 100 for Y, g in zip(Ys, gs)]
    out[f"vis_{task}"] = [Y[:, grid.visual].mean(1) / g.mean() * 100 for Y, g in zip(Ys, gs)]
    Ys = [Y[:, keep] for Y in Ys]
    lap("mask")
    if task == "bart":
        evs = [ev_bart[ev_bart.run == r] for r in (1, 2)]
        WK = None
        for b1 in "abc":
            one, two = bart_designs(evs, Ts, mot, b1)
            if WK is None:
                res = [whitener(Y, np.column_stack([X, np.ones(len(X))]), 7) for Y, X in zip(Ys, two)]
                WK, out["ar_bart"] = [r[0] for r in res], [r[1] for r in res]
                lap("reml")
            # one session: shared columns, a constant per run
            X = np.vstack([np.column_stack([x, np.eye(2)[[i] * len(x)]]) for i, x in enumerate(one)])
            KX = np.vstack([w @ X[s] for w, s in zip(WK, (slice(0, Ts[0]), slice(Ts[0], None)))])
            cw = np.hstack([BART_CON, np.zeros((3, X.shape[1] - 6))]) @ np.linalg.pinv(KX)
            sc = 100 / np.concatenate(gs).mean()
            im = sc * ((cw[:, :Ts[0]] @ WK[0]).astype(np.float32) @ Ys[0] + (cw[:, Ts[0]:] @ WK[1]).astype(np.float32) @ Ys[1])
            for k, v in zip(("avg", "par", "lex"), im):
                images[IMAGES.index(f"{k}|B1{b1}|B2a"), keep] = v
            # two sessions, contrasts averaged over them
            im = 0
            for x, w, Y, g in zip(two, WK, Ys, gs):
                X = np.column_stack([x, np.ones(len(x))])
                c = np.hstack([BART_CON, np.zeros((3, X.shape[1] - 6))])
                im = im + 0.5 * 100 / g.mean() * contrast_weights(X, c, w).astype(np.float32) @ Y
            for k, v in zip(("avg", "par", "lex"), im):
                images[IMAGES.index(f"{k}|B1{b1}|B2b"), keep] = v
    else:
        Y, g, T = Ys[0], gs[0], Ts[0]
        m = mot[0]
        WK, out["ar_dd"] = whitener(Y, dd_design(ev_dd, T, m, "c", "b")[0][0], 4)
        lap("reml")
        for c1, c2 in DD_MODELS:
            for k, (X, c) in zip(("imm", "del"), dd_design(ev_dd, T, m, c1, c2)):
                w = contrast_weights(X, [c], WK).astype(np.float32)
                images[IMAGES.index(f"{k}|C1{c1}|C2{c2}"), keep] = 100 / g.mean() * (w @ Y)[0]
    lap("glm")


_TV = None


def grid_template(tmpl, grid):
    global _TV
    if _TV is None:
        t = tmpl.numpy()
        g = np.stack(np.meshgrid(*[np.arange(n) for n in GRID_SHAPE], indexing="ij"), -1) * 2 + GRID_LO
        v = np.rint(((g * [-1, -1, 1] - np.array(tmpl.origin)) @ np.array(tmpl.direction)) / np.array(tmpl.spacing)).astype(int)
        ok = ((v >= 0) & (v < t.shape)).all(-1)
        b = np.zeros(GRID_SHAPE, np.float32); b[ok] = t[tuple(v[ok].T)]
        _TV = grid.vector(b)
    return _TV


# ---------------------------------------------------------------- all participants
_W = {}


def _init(files, bart, dd, slice_times):
    tm = template()
    _W.update(files=files, bart=bart, dd=dd, st=slice_times, tmpl=tm, grid=Grid(tm))


def _run(job):
    w = _W
    sub, seeds, reject = job
    try:
        return process_subject(sub, w["files"], w["bart"][w["bart"]["sub"] == sub], w["dd"][w["dd"]["sub"] == sub],
                               w["st"], w["tmpl"], w["grid"], seeds, reject)
    except Exception as e:
        import traceback
        return {"sub": sub, "error": traceback.format_exc()}


def process_all(subs, files, bart, dd, slice_times, workers=4, seeds=(0,), more_seeds=None, reject=True):
    """process_subject over participants in parallel; yields results in the order given.

    more_seeds: participant -> seeds, for those that take others than `seeds`.
    """
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), initializer=_init,
                             initargs=(files, bart, dd, slice_times)) as ex:
        yield from ex.map(_run, [(s, (more_seeds or {}).get(s, seeds), reject) for s in subs])


# ---------------------------------------------------------------- statistics over participants
COVARIATES = ["gender", "education", "income", "numeracy", "ospan"]


def covariate_sets():
    """The 32 subsets of the five covariates (specr's all.comb = T, with "no covariates")."""
    from itertools import combinations
    return [c for k in range(6) for c in combinations(COVARIATES, k)]


def spec_curve(Y, age, cov):
    """OLS of each z-scored outcome on z-scored age plus each covariate set (sca_permutation.R).

    Y: participants x outcomes. age: participants, or participants x shuffles. Returns arrays
    (sets, outcomes[, shuffles]) of the age coefficient and its p-value, and the model's adjusted R2
    (for a single age vector).
    """
    z = lambda a: (a - np.nanmean(a, 0)) / np.nanstd(a, 0, ddof=1)
    Yz = z(np.asarray(Y, float))
    one = np.ndim(age) == 1
    Az = np.asarray(age, float).reshape(len(Yz), -1)
    Az = z(Az) if one else Az                          # shuffles are drawn from ages already z-scored
    Cz = {c: z(cov[c].to_numpy(float)) for c in COVARIATES}
    B, P, R2 = [], [], []
    have = np.isfinite(Yz)
    patterns = np.unique(have, axis=1).T                 # outcomes that lack the same participants are fitted together
    for cs in covariate_sets():
        X = np.column_stack([np.ones(len(Yz))] + [Cz[c] for c in cs])
        b_, p_, r_ = (np.full((Yz.shape[1], Az.shape[1]), np.nan) for _ in range(3))
        for pat in patterns:
            cols = np.flatnonzero((have == pat[:, None]).all(0))
            ok = np.isfinite(X).all(1) & pat
            Q = np.linalg.qr(X[ok])[0]
            y, a = Yz[np.ix_(ok, cols)], Az[ok]
            sst = ((y - y.mean(0)) ** 2).sum(0)
            y = y - Q @ (Q.T @ y); a = a - Q @ (Q.T @ a)
            sa = (a ** 2).sum(0)
            b = (y.T @ a) / sa
            rss = (y ** 2).sum(0)[:, None] - b ** 2 * sa
            df = ok.sum() - X.shape[1] - 1
            b_[cols] = b; p_[cols] = 2 * scipy.stats.t.sf(np.abs(b / np.sqrt(rss / df / sa)), df)
            r_[cols] = 1 - (rss / df) / (sst / (ok.sum() - 1))[:, None]
        B.append(b_); P.append(p_); R2.append(r_)
    B, P, R2 = np.array(B), np.array(P), np.array(R2)
    return (B[..., 0], P[..., 0], R2[..., 0]) if one else (B, P, R2)


def group_test(X, grid, alpha=0.05):
    """Voxel-wise one-sample t-test and SPM12's peak-level FWE threshold.

    X: participants x brain voxels; voxels with a value in every participant are tested. Smoothness is
    estimated from the standardized residuals (spm_est_smoothness), resels from the mask
    (spm_resels_vol), and the threshold is the smaller of random field theory's and Bonferroni's (spm_uc).
    """
    X = np.asarray(X, np.float32)
    ok = np.isfinite(X).all(0)
    n, df = len(X), len(X) - 1
    m = X[:, ok].mean(0); r = X[:, ok] - m
    sd = np.sqrt((r ** 2).sum(0) / df)
    t = np.full(X.shape[1], np.nan); t[ok] = m / (sd / np.sqrt(n))
    r /= sd
    vol = grid.volume(np.where(ok, 1, 0), 0).astype(bool)            # x, y, z
    pos = np.full(GRID_SHAPE, -1); inv = np.full(len(ok), -1); inv[ok] = np.arange(ok.sum())
    pos = grid.volume(np.arange(len(ok)), -1).astype(int)
    pos = np.where((pos >= 0) & vol, inv[np.maximum(pos, 0)], -1)
    base = pos[:-1, :-1, :-1]
    nb_ = [pos[1:, :-1, :-1], pos[:-1, 1:, :-1], pos[:-1, :-1, 1:]]
    good = (base >= 0) & np.all([q >= 0 for q in nb_], 0)
    b0 = r[:, base[good]]
    D = [r[:, q[good]] - b0 for q in nb_]
    L = np.array([[(D[i] * D[j]).sum(0) / df for j in range(3)] for i in range(3)]).transpose(2, 0, 1).astype(float)
    k4 = 4 * np.log(2)
    rx = np.sqrt(np.maximum(np.stack([L[:, i, i] for i in range(3)], 1), 0) / k4).mean(0)
    rv = np.sqrt(np.maximum(np.linalg.det(L), 0) / k4 ** 3).mean()
    f = 1 / (rv ** (1 / 3) * rx / np.prod(rx) ** (1 / 3))             # FWHM in voxels
    v = vol
    P = v.sum(); e = [v[1:] & v[:-1], v[:, 1:] & v[:, :-1], v[:, :, 1:] & v[:, :, :-1]]
    Ex, Ey, Ez = [q.sum() for q in e]
    Fxy = (e[0][:, 1:] & e[0][:, :-1]).sum(); Fxz = (e[0][:, :, 1:] & e[0][:, :, :-1]).sum()
    Fyz = (e[1][:, :, 1:] & e[1][:, :, :-1]).sum()
    c = e[0][:, 1:] & e[0][:, :-1]; C = (c[:, :, 1:] & c[:, :, :-1]).sum()
    a, b, g = 1 / f
    R = [P - (Ex + Ey + Ez) + (Fyz + Fxz + Fxy) - C,
         (Ex - Fxy - Fxz + C) * a + (Ey - Fxy - Fyz + C) * b + (Ez - Fxz - Fyz + C) * g,
         (Fxy - C) * a * b + (Fxz - C) * a * g + (Fyz - C) * b * g, C * a * b * g]

    def p_fwe(u):
        w = (1 + u * u / df) ** ((1 - df) / 2)
        ec = [scipy.stats.t.sf(u, df), np.sqrt(k4) / (2 * np.pi) * w,
              k4 / (2 * np.pi) ** 1.5 * np.exp(gammaln((df + 1) / 2) - gammaln(df / 2)) / np.sqrt(df / 2) * u * w,
              k4 ** 1.5 / (2 * np.pi) ** 2 * ((df - 1) * u * u / df - 1) * w]
        return 1 - np.exp(-sum(x * y for x, y in zip(R, ec)))
    u_rf = scipy.optimize.brentq(lambda u: p_fwe(u) - alpha, 3, 12)
    u_bf = scipy.stats.t.isf(alpha / P, df)
    return dict(t=t, u=min(u_rf, u_bf), u_rft=u_rf, u_bonferroni=u_bf, fwhm_mm=f * 2, resels=R[3], n_vox=int(P), p_fwe=p_fwe)


def mni_of(grid, i):
    """MNI coordinates of brain voxel i."""
    z, y, x = np.unravel_index(grid.ib[i], grid.shape)
    return np.array([x, y, z]) * 2 + GRID_LO


# ---------------------------------------------------------------- every imaging claim under one variation
CONTRASTS, VOIS = ("avg", "par", "lex", "imm", "del"), ("nacc", "ains", "mpfc", "thal")
BEHAVIOUR = ["pumps", "pumps_lin", "pumps_exp", "immediate"]
OUTCOMES = BEHAVIOUR + [f"{k}_{c}" for c in CONTRASTS for k in VOIS]           # the 24 of the specification curve
LABELS = {"accumbens": (23, 30), "anterior insula": (102, 103), "anterior cingulate": (100, 101),
          "medial frontal cortex + gyrus rectus": (140, 141, 124, 125), "posterior cingulate": (166, 167),
          "precuneus": (168, 169), "angular gyrus": (106, 107), "occipital pole": (156, 157)}


def behaviour(bart, dd):
    """The four task indices of the specification curve under the deciding readings (E1 a, E3 b)."""
    b = bart.assign(pump=bart.response == "pump").groupby(["sub", "run", "balloon_number"]).agg(
        type=("balloon_type", "first"), outcome=("balloon_outcome", "first"), pumps=("pump", "sum")).reset_index()
    b = b[(b.outcome != "explosion") & (b.type != "control")]
    m = lambda d: d.groupby("sub").pumps.mean()
    now = dd[dd.delay_sooner == 0]
    return pd.DataFrame({"pumps": m(b), "pumps_lin": m(b[b.type == "linear"]), "pumps_exp": m(b[b.type == "exponential"]),
                         "immediate": (now.choice == "SS").groupby(now["sub"]).mean()})


def link(osf, bart, dd, people):
    """Participants of the dataset in the order of the paper's table (claim osf-participant-link)."""
    b = bart.assign(pump=bart.response == "pump").groupby(["sub", "run", "balloon_number"]).agg(
        type=("balloon_type", "first"), outcome=("balloon_outcome", "first"), pumps=("pump", "sum")).reset_index()
    b = b[b.outcome != "explosion"].groupby(["sub", "type", "run"]).pumps.mean().groupby(["sub", "type"]).mean().unstack()
    p = people.set_index("sub")
    hit = [[s for s in b.index if (p.gender[s] == "female") == r.gender and abs(p.age[s] - r.age) < .5
            and abs(b.linear[s] - r.adjmean_pumps_lin) < 1e-3 and abs(b.exponential[s] - r.adjmean_pumps_exp) < 1e-3]
           for r in osf.itertuples()]
    assert all(len(h) == 1 for h in hit)
    return [h[0] for h in hit]


def imaging_outcomes(maps, beh, age, cov, grid, rv, av, seed):
    """Numbers and outcomes of all claims that rest on the images, for one set of contrast images.

    maps: contrast -> participants x brain voxels under one reading, NaN where a voxel is left out. beh, age,
    cov: rows in the same order. rv: VOI masks. av: atlas labels of the brain voxels. seed: for the 500 ages
    drawn with replacement. Every rule is the one of the claim's own cell. table1-significant-effects is judged
    here under the one reading given, where its criterion allows any combination.
    """
    num, out = {}, {}
    reg = {k: np.isin(av, v) for k, v in LABELS.items()}
    vm = "medial frontal cortex + gyrus rectus"
    three = lambda n: "reproduced" if n == 4 else "partially_reproduced" if n >= 2 else "not_reproduced"
    for c in CONTRASTS:
        r = group_test(maps[c], grid); t, u = r["t"], r["u"]
        up, down = (lambda k: int(np.nanmax(t[reg[k]], initial=-np.inf) > u)), (lambda k: int(np.nanmin(t[reg[k]], initial=np.inf) < -u))
        if c == "avg":
            out["figb5-bart-average-map"] = three(up("accumbens") + up("anterior insula") + up("anterior cingulate") + down(vm))
        if c == "par":
            full = up("accumbens") and up("anterior cingulate") and (up(vm) or down(vm))
            out["figb5-bart-parametric-map"] = "not_reproduced" if not up("anterior insula") else "reproduced" if full else "partially_reproduced"
        if c == "imm":
            out["figb5-immediacy-map"] = three(up("posterior cingulate") + up("precuneus") + up("angular gyrus") + down("occipital pole"))
        if c in ("avg", "par"):
            a = t[reg["accumbens"]]; num[f"accumbens max t, {c}"] = np.nanmax(a) if np.isfinite(a).any() else np.nan
        if c in ("lex", "del"):
            n = int((np.abs(np.nan_to_num(t)) > u).sum())
            num[f"voxels beyond FWE, {c}"], num[f"largest |t|, {c}"] = n, np.nanmax(np.abs(t))
            num[f"FWE p, {c}"] = r["p_fwe"](np.nanmax(np.abs(t)))
            out["figb5-linear-exponential-no-difference" if c == "lex" else "figb5-delay-no-difference"] = "not_reproduced" if n else "reproduced"
    X = beh[BEHAVIOUR].copy()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")                # a participant can lack every accumbens voxel at mask 0.8
        for c in CONTRASTS:
            for k in VOIS:
                X[f"{k}_{c}"] = np.nanmean(maps[c][:, rv[k]], 1)
    R = X.assign(age=np.asarray(age)).corr()
    near = lambda a, b, tol: bool(abs(a - b) <= tol + 1e-9)
    q = {k: R.loc[f"{k}_avg", f"{k}_par"] for k in VOIS}
    big = all(max(R.loc[f"{k}_lex", f"{k}_avg"], R.loc[f"{k}_lex", f"{k}_par"]) < q[k] for k in VOIS)
    printed = dict(zip(VOIS, (.41, .62, .31, .50)))
    num["smallest avg-par r"] = min(q.values())
    out["fig5-average-and-parametric-similar"] = ("reproduced" if big and all(near(q[k], v, .1 * v) for k, v in printed.items())
                                                  else "partially_reproduced" if big and min(q.values()) >= .15 else "not_reproduced")
    I, D = [f"{k}_imm" for k in VOIS], [f"{k}_del" for k in VOIS]
    iu = np.triu_indices(4, 1); inside = min(R.loc[I, I].to_numpy()[iu].min(), R.loc[D, D].to_numpy()[iu].min())
    num["imm-del pairs below 0.15 (of 16)"] = int((R.loc[I, D].abs() < .15).to_numpy().sum())
    out["fig5-dd-contrasts-separate"] = "not_reproduced" if inside < .15 else "reproduced" if num["imm-del pairs below 0.15 (of 16)"] >= 12 else "partially_reproduced"
    n1 = int((R.loc[BEHAVIOUR[:3], [f"{k}_{c}" for c in CONTRASTS[:3] for k in VOIS]].abs() >= .15).to_numpy().sum())
    n2 = int((R.loc["immediate", I + D].abs() >= .15).sum())
    out["fig5-pumps-sporadic-dd-choice-uncorrelated"] = ("not_reproduced", "partially_reproduced", "reproduced")[(0 < n1 < 36) + (n2 < 4)]
    a = [-R.age["ains_avg"], R.age["mpfc_avg"], -R.age["ains_par"], R.age["mpfc_par"]]
    num["smallest of the 4 age-BART |r|"] = min(a); n = sum(x >= .15 for x in a)
    out["fig5-age-bart-activation"] = "reproduced" if n == 4 else "partially_reproduced" if n >= 2 else "not_reproduced"
    num["largest |r| of age, behaviour and DD"] = R.age[BEHAVIOUR + I + D].abs().max()
    out["fig5-age-no-association"] = "reproduced" if num["largest |r| of age, behaviour and DD"] < .15 else "not_reproduced"
    Y = X[OUTCOMES].to_numpy(float); B, P, A2 = spec_curve(Y, np.asarray(age, float), cov); S = P <= .05
    pos, neg = int((S & (B > 0)).sum()), int((S & (B < 0)).sum()); seen = pos + neg
    num.update({"positive": pos, "negative": neg, "null": 768 - seen})
    out["table1-mostly-null"] = "reproduced" if near(768 - seen, 624, 62.4) else "partially_reproduced" if seen < 384 else "not_reproduced"
    out["table1-significant-effects"] = ("not_reproduced", "partially_reproduced", "reproduced")[near(pos, 58, 5.8) + near(neg, 86, 8.6)]
    age = np.asarray(age, float); za = (age - age.mean()) / age.std(ddof=1); rng = np.random.default_rng(seed)
    sh = np.column_stack([rng.choice(za, len(za)) for _ in range(500)])
    num["permutation p"] = float(((spec_curve(Y, sh, cov)[1] <= .05).sum((0, 1)) > seen).mean())
    out["table1-permutation"] = "reproduced" if num["permutation p"] < .05 else "not_reproduced"
    for claim, k, sign, n, tn, r2, tr in (("insula-average", "ains_avg", -1, 8, .8, .02, .005), ("insula-parametric", "ains_par", -1, 24, 2.4, .07, .007),
                                          ("mpfc-average", "mpfc_avg", 1, 22, 2.2, .05, .005), ("mpfc-parametric", "mpfc_par", 1, 32, 3.2, .12, .012),
                                          ("nacc-average", "nacc_avg", -1, 6, .6, .01, .005), ("mpfc-linear-exponential", "mpfc_lex", -1, 16, 1.6, .01, .005),
                                          ("mpfc-delay", "mpfc_del", -1, 32, 3.2, .03, .005)):
        j = OUTCOMES.index(k); s = S[:, j]; num[f"{k} (of 32)"] = int(s.sum()); good = s.any() and (np.sign(B[s, j]) == sign).all()
        ok = good and near(s.sum(), n, tn) and near(np.median(A2[s, j]), r2, tr)
        out[f"fig6-age-{claim}"] = "reproduced" if ok else "partially_reproduced" if good else "not_reproduced"
    for claim, ks in (("immediacy", I), ("nacc-dd", ["nacc_imm", "nacc_del"]), ("nacc-parametric", ["nacc_par"]), ("thalamus", [f"thal_{c}" for c in CONTRASTS])):
        p = P[:, [OUTCOMES.index(k) for k in ks]]; out[f"fig6-no-age-effect-{claim}"] = "not_reproduced" if (p <= .05).any() else "reproduced"
        if claim == "thalamus":
            num["thalamus (of 160)"], num["thalamus, smallest p"] = int((p <= .05).sum()), p.min()
    wide = [B.mean(0).std() > B.mean(1).std(), S.mean(0).std() > S.mean(1).std()]
    out["fig6-outcome-matters-more-than-covariates"] = "reproduced" if all(wide) else "differs" if any(wide) else "not_reproduced"
    return num, out


def compare_outcomes(rows):
    """Two tables from variation -> (numbers, outcomes): the numbers, and the outcomes that are not the same in all."""
    num = pd.DataFrame({k: v[0] for k, v in rows.items()}); out = pd.DataFrame({k: v[1] for k, v in rows.items()})
    return num, out[out.nunique(axis=1) > 1], int((out.nunique(axis=1) == 1).sum())


def reading_table(voi, beh, age, cov, seeds, bart_readings, dd_readings, n=500):
    """Counts of significant effects and the permutation p-value under every combination of readings.

    voi: mask -> VOI values, columns region_image. beh: name of a reading of the task indices -> the four
    indices. One row per mask, BART reading, delay discounting reading and reading of the indices. For each
    seed, the same n ages drawn with replacement serve every row, as a count is a sum over outcomes.
    """
    cols, blocks = [], {}
    for h, d in beh.items():
        blocks["beh", h] = list(range(len(cols), len(cols) + 4)); cols += [d[k].to_numpy(float) for k in BEHAVIOUR]
    for m, V in voi.items():
        for rd, cs in [(r, CONTRASTS[:3]) for r in bart_readings] + [(r, CONTRASTS[3:]) for r in dd_readings]:
            new = [V[f"{k}_{c}|{rd}"].to_numpy(float) for c in cs for k in VOIS]
            blocks[m, rd] = list(range(len(cols), len(cols) + len(new))); cols += new
    Y = np.column_stack(cols); age = np.asarray(age, float); za = (age - age.mean()) / age.std(ddof=1)
    B, P, _ = spec_curve(Y, age, cov); pos, neg = ((P <= .05) & (B > 0)).sum(0), ((P <= .05) & (B < 0)).sum(0)
    null = []
    for sd in seeds:
        rng = np.random.default_rng(sd)
        null.append((spec_curve(Y, np.column_stack([rng.choice(za, len(za)) for _ in range(n)]), cov)[1] <= .05).sum(0))
    rows = []
    for m in voi:
        for b in bart_readings:
            for d in dd_readings:
                for h in beh:
                    j = blocks["beh", h] + blocks[m, b] + blocks[m, d]; a, z = int(pos[j].sum()), int(neg[j].sum())
                    rows.append([m, b, d, h, a, z, 768 - a - z] + [float((q[j].sum(0) > a + z).mean()) for q in null])
    return pd.DataFrame(rows, columns=["mask", "BART", "DD", "indices", "positive", "negative", "null"] + [f"p, seed {k + 1}" for k in range(len(seeds))])
