"""Loading and preprocessing for OpenNeuro ds005518 (Ntoumanis et al. 2024), in memory.

The dataset holds raw BOLD and T1 images only. The paper preprocessed them with fMRIPrep 22.0.2
(container, hours per participant), which cannot be installed in a locked Python environment or run
for 50 participants in the time limit. `preprocess` repeats its steps with Python code. Where each
parameter comes from:

- slice timing to the middle of the TR, 1 s (Methods, FMRI Data Preprocessing), by Fourier
  interpolation, the default of AFNI's 3dTshift, which fMRIPrep runs;
- rigid realignment to one reference volume (Methods, "head motion correction"); the algorithm is a
  Gauss-Newton least squares fit, in place of mcflirt (substitute);
- normalisation to MNI152NLin6Asym at 2 mm by a nonlinear registration of the T1 image (Methods;
  step4_fmriprep.sh), with ANTs SyN, the tool fMRIPrep uses, at a lower resolution (substitute);
- 6 mm FWHM smoothing (Methods), Gaussian within the brain mask, in place of SUSAN (substitute);
- ICA-AROMA, non-aggressive (Methods; fMRIPrep's smoothAROMAnonaggr output in post_fmriprep.py), with
  200 components, the cap fMRIPrep 22.0.2 applies by default, the features and the decision rule of
  Pruim et al. (2015) as in the ICA-AROMA code, written again here (substitute);
- regression of 6 motion parameters, squares, derivatives and squared derivatives, linear detrending
  and unit variance over the whole scan (Methods, FMRI Data Preprocessing, paragraph 2);
- ROI means over AAL3v1 (Methods, Temporal ISC; atlas file of the paper's repository).
Interpolation kernels, sampling of voxels for the realignment and the ICA, and iteration limits are
standard choices.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS",
           "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_v, "1")
# One instruction set on every machine (AVX2), so that the last digits, which the ICA and the
# registration amplify, do not depend on the processor. The L2 size avoids OpenMathLib/OpenBLAS#6021.
os.environ.update(OPENBLAS_CORETYPE="Haswell", OPENBLAS_L2_SIZE="2048", NUMBA_CPU_NAME="haswell",
                  NUMBA_CPU_FEATURES="+avx2,+fma",
                  NPY_DISABLE_CPU_FEATURES="AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR")
import gzip, io, time, zlib
import numpy as np
import pandas as pd
import requests
import nibabel as nib
from numba import njit
from scipy import ndimage
from scipy.fft import irfft, next_fast_len, rfft

DATASET, TAG = "ds005518", "1.0.1"
CODE_COMMIT = "c7b0b80caa4aa7414710247c009785e3e9ea3bf1"
CODE = f"https://raw.githubusercontent.com/intoumanis/fMRI_persuasion/{CODE_COMMIT}/"
AROMA_COMMIT = "302f30db73759725002f1dcc07e8e0194de6c561"
AROMA = f"https://raw.githubusercontent.com/maartenmennes/ICA-AROMA/{AROMA_COMMIT}/"
TEMPLATE = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
TR = 2.0
VARIANTS = ("main", "published_aroma", "no_aroma", "code_confounds")
SPATIAL = VARIANTS[:3]                       # variants whose voxel series are kept for the spatial ISC


def fetch(url, tries=5):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def code_file(path):
    return fetch(CODE + path.replace(" ", "%20"))


def snapshot(tag=TAG):
    """File listing of a snapshot: {path: {size, id, url}}."""
    q = ('{ snapshot(datasetId:"%s", tag:"%s"){ files(recursive:true)'
         '{ filename size directory id urls } } }' % (DATASET, tag))
    for k in range(5):
        try:
            r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
            r.raise_for_status()
            files = r.json()["data"]["snapshot"]["files"]
            return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
                    for f in files if not f["directory"]}
        except (requests.RequestException, KeyError, TypeError):
            if k == 4:
                raise
            time.sleep(5 * (k + 1))


def read_nifti(raw):
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    return nib.Nifti1Image.from_bytes(raw)


def stream_bold(url, n_vols=None):
    """The BOLD run as int16 [time, z, y, x], decompressed as it arrives, with its header."""
    for k in range(4):
        try:
            z, head, arr, pos = zlib.decompressobj(31), b"", None, 0
            with requests.get(url, stream=True, timeout=120) as r:
                r.raise_for_status()
                for chunk in r.iter_content(2 ** 22):
                    d = z.decompress(chunk)
                    if arr is None:
                        head += d
                        if len(head) < 352:
                            continue
                        hdr = nib.Nifti1Header.from_fileobj(io.BytesIO(head[:348]))
                        nx, ny, nz, nt = hdr.get_data_shape()
                        assert hdr.get_data_dtype() == np.dtype("int16")
                        nt = nt if n_vols is None else min(nt, n_vols)
                        arr = np.empty(nt * nz * ny * nx, np.int16)
                        buf = arr.view(np.uint8)
                        d = head[int(hdr["vox_offset"]):]
                    m = min(len(d), buf.size - pos)
                    buf[pos:pos + m] = np.frombuffer(d, np.uint8, m)
                    pos += m
                    if pos == buf.size:
                        break
            assert pos == buf.size, "stream ended early"
            return arr.reshape(nt, nz, ny, nx), hdr
        except (requests.RequestException, AssertionError, zlib.error):
            if k == 3:
                raise
            time.sleep(5 * (k + 1))


# ---------------------------------------------------------------- interpolation
@njit(fastmath=True, cache=False)
def _linear(vol, M, P, out):
    nz, ny, nx = vol.shape
    for i in range(P.shape[0]):
        x, y, z = P[i, 0], P[i, 1], P[i, 2]
        a = M[0, 0]*x + M[0, 1]*y + M[0, 2]*z + M[0, 3]
        b = M[1, 0]*x + M[1, 1]*y + M[1, 2]*z + M[1, 3]
        c = M[2, 0]*x + M[2, 1]*y + M[2, 2]*z + M[2, 3]
        a = min(max(a, 0.0), nx - 1.001); b = min(max(b, 0.0), ny - 1.001); c = min(max(c, 0.0), nz - 1.001)
        i0, j0, k0 = int(a), int(b), int(c)
        fa, fb, fc = a - i0, b - j0, c - k0
        v = 0.0
        for dk in range(2):
            wc = fc if dk else 1 - fc
            for dj in range(2):
                wb = fb if dj else 1 - fb
                v += wc*wb*((1 - fa)*vol[k0+dk, j0+dj, i0] + fa*vol[k0+dk, j0+dj, i0+1])
        out[i] = v


@njit(fastmath=True, cache=False)
def _cubic(vol, M, P, out):
    """Cubic convolution (a = -0.5) at the points P (x, y, z) mapped by M to voxels; edges clamped."""
    nz, ny, nx = vol.shape
    w = np.empty((3, 4), np.float32)
    idx = np.empty((3, 4), np.int64)
    dims = (nx, ny, nz)
    for i in range(P.shape[0]):
        x, y, z = P[i, 0], P[i, 1], P[i, 2]
        for d in range(3):
            c = M[d, 0]*x + M[d, 1]*y + M[d, 2]*z + M[d, 3]
            c = min(max(c, 0.0), dims[d] - 1.0)
            j = int(c); f = c - j
            w[d, 0] = -0.5*f*(1-f)**2
            w[d, 1] = 1 + f*f*(1.5*f - 2.5)
            w[d, 2] = f*(0.5 + f*(2 - 1.5*f))
            w[d, 3] = -0.5*f*f*(1-f)
            for t in range(4):
                idx[d, t] = min(max(j - 1 + t, 0), dims[d] - 1)
        v = 0.0
        for c_ in range(4):
            for b_ in range(4):
                row = vol[idx[2, c_], idx[1, b_]]
                v += w[2, c_]*w[1, b_]*(w[0, 0]*row[idx[0, 0]] + w[0, 1]*row[idx[0, 1]]
                                        + w[0, 2]*row[idx[0, 2]] + w[0, 3]*row[idx[0, 3]])
        out[i] = v


@njit(fastmath=True, cache=False)
def _smooth3(a, k):
    """Separable convolution with the symmetric kernel k (half, k[0] the centre), zero outside."""
    n0, n1, n2 = a.shape
    r = len(k) - 1
    b = np.zeros_like(a); c = np.zeros_like(a); d = np.zeros_like(a)
    for i in range(n0):
        for j in range(n1):
            for t in range(-r, r + 1):
                w = k[abs(t)]
                lo, hi = max(0, -t), min(n2, n2 - t)
                for l in range(lo, hi):
                    b[i, j, l] += w*a[i, j, l + t]
    for i in range(n0):
        for j in range(n1):
            for t in range(max(-r, -j), min(r, n1 - 1 - j) + 1):
                w = k[abs(t)]
                for l in range(n2):
                    c[i, j, l] += w*b[i, j + t, l]
    for i in range(n0):
        for t in range(max(-r, -i), min(r, n0 - 1 - i) + 1):
            w = k[abs(t)]
            for j in range(n1):
                for l in range(n2):
                    d[i, j, l] += w*c[i + t, j, l]
    return d


def half_kernel(sigma_vox):
    r = int(np.ceil(3 * sigma_vox))
    k = np.exp(-0.5*(np.arange(r + 1)/sigma_vox)**2)
    return (k/(k[0] + 2*k[1:].sum())).astype(np.float32)


# ---------------------------------------------------------------- steps
def slice_timing(data, times, ref=1.0):
    """Shift every slice to `ref` s within the TR, in place: a phase shift in the Fourier domain after a
    linear trend is taken out, with mirrored ends, as AFNI's 3dTshift (the tool of fMRIPrep) does by
    default. A short windowed kernel damps fast signals in the outer slices."""
    nt = data.shape[0]
    pad = 32
    n = next_fast_len(nt + 2*pad, real=True)
    freq = np.fft.rfftfreq(n).astype(np.float32)
    line = np.linspace(-1, 1, nt, dtype=np.float32)
    for z, st in enumerate(times):
        s = data[:, z].reshape(nt, -1).T.astype(np.float32)
        m = s.mean(1, keepdims=True)
        slope = ((s @ line)/(line @ line))[:, None]
        s -= m + slope*line
        p = np.concatenate([s[:, pad:0:-1], s, s[:, -2:-2 - (n - nt - pad):-1]], 1)
        shift = (ref - st)/TR                                   # value at t + shift volumes
        q = irfft(rfft(p, axis=1)*np.exp(2j*np.pi*freq*shift).astype(np.complex64), n, axis=1)
        q = q[:, pad:pad + nt] + m + slope*(line + shift*(line[1] - line[0]))
        info = np.iinfo(np.int16)
        data[:, z] = np.clip(np.rint(q), info.min, info.max).T.reshape(nt, *data.shape[2:]).astype(np.int16)
    return data


def rot(rx, ry, rz):
    cx, sx, cy, sy, cz, sz = np.cos(rx), np.sin(rx), np.cos(ry), np.sin(ry), np.cos(rz), np.sin(rz)
    X = np.array([[1, 0, 0], [0, cx, sx], [0, -sx, cx]])
    Y = np.array([[cy, 0, -sy], [0, 1, 0], [sy, 0, cy]])
    Z = np.array([[cz, sz, 0], [-sz, cz, 0], [0, 0, 1]])
    return X @ Y @ Z


def rigid(p):
    T = np.eye(4); T[:3, :3] = rot(*p[3:]); T[:3, 3] = p[:3]
    return T


def realign(data, zooms, n_iter=6):
    """Rigid parameters of each volume (mm, radians; rotation about the volume centre), mapping the
    reference (mean of volumes 5 to 14) to the volume."""
    nt, nz, ny, nx = data.shape
    V = np.diag([*zooms, 1.0]); V[:3, 3] = -0.5*np.array([nx - 1, ny - 1, nz - 1])*zooms
    Vi = np.linalg.inv(V)
    sig = [2.0/zooms[2], 2.0/zooms[1], 2.0/zooms[0]]
    filt = lambda v: ndimage.gaussian_filter(v.astype(np.float32), sig, truncate=2.5)
    ref = filt(data[5:15].mean(0))
    mask = ref > 0.35*np.percentile(ref, 98)
    mask = ndimage.binary_opening(mask, iterations=2)
    g = np.gradient(ref)
    zz, yy, xx = np.nonzero(mask)
    keep = (xx + yy) % 2 == 0
    zz, yy, xx = zz[keep], yy[keep], xx[keep]
    P = np.c_[xx, yy, zz].astype(np.float64)*zooms + V[:3, 3]
    G = np.c_[g[2][zz, yy, xx]/zooms[0], g[1][zz, yy, xx]/zooms[1], g[0][zz, yy, xx]/zooms[2]]
    r0 = ref[zz, yy, xx].astype(np.float64)
    eps = 1e-5
    J = np.empty((len(P), 7))
    J[:, :3] = G
    for a in range(3):
        q = np.zeros(6); q[3 + a] = eps
        J[:, 3 + a] = (G*((P @ rigid(q)[:3, :3].T - P)/eps)).sum(1)
    J[:, 6] = r0
    A = np.linalg.solve(J.T @ J, J.T)
    T, pars, out = np.eye(4), np.zeros((nt, 6)), np.empty(len(P))
    mean_img, n_mean = np.zeros_like(ref), 0
    for t in range(nt):
        v = filt(data[t])
        for _ in range(n_iter):
            _linear(v, Vi @ T, P, out)
            d = A @ (out - r0)
            if d[6] != 0:
                d[:6] /= (1 + d[6])
            T = T @ np.linalg.inv(rigid(d[:6]))
            if np.abs(d[:3]).max() < 5e-4 and np.abs(d[3:6]).max() < 1e-5:
                break
        R = T[:3, :3]
        ry = -np.arcsin(R[0, 2]); rx = np.arctan2(R[1, 2], R[2, 2]); rz = np.arctan2(R[0, 1], R[0, 0])
        pars[t] = [*T[:3, 3], rx, ry, rz]
    return pars, V


def fd_power(pars):
    """Framewise displacement: sum of absolute changes, rotations on a 50 mm sphere (Methods,
    Technical Validation; fMRIPrep). The first volume has none (NaN)."""
    d = np.abs(np.diff(pars, axis=0))
    return np.r_[np.nan, d[:, :3].sum(1) + 50*d[:, 3:].sum(1)]


def to_ants(arr_xyz, affine):
    import ants
    A = np.diag([-1., -1., 1., 1.]) @ affine          # RAS to LPS
    sp = np.linalg.norm(A[:3, :3], axis=0)
    return ants.from_numpy(np.asarray(arr_xyz, np.float32), origin=list(A[:3, 3]),
                           spacing=list(sp), direction=A[:3, :3]/sp)


def assets():
    """Template, brain mask, atlas and AROMA masks, on the 2 mm MNI grid (x, y, z)."""
    a = {}
    t = read_nifti(fetch(TEMPLATE + "T1w.nii.gz?versionId=wP4Tq34fGSO9geHNnPvjHqyakULe6puk"))
    a["affine"], a["t1"] = t.affine, t.get_fdata(dtype=np.float32)
    a["brain"] = np.asarray(read_nifti(fetch(TEMPLATE + "desc-brain_mask.nii.gz?versionId=EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL")).dataobj) > 0
    ij = np.indices(a["brain"].shape).reshape(3, -1)
    mm = a["affine"] @ np.r_[ij, np.ones((1, ij.shape[1]))]

    def on_grid(im):
        """Nearest-voxel lookup of an image on the template grid (the files differ in x direction)."""
        v = np.rint(im.get_fdata()).astype(np.int16)
        q = np.rint(np.linalg.inv(im.affine) @ mm)[:3].astype(int)
        ok = np.all((q >= 0) & (q < np.array(v.shape[:3])[:, None]), axis=0)
        o = np.zeros(ij.shape[1], np.int16)
        o[ok] = v[q[0, ok], q[1, ok], q[2, ok]]
        return o.reshape(a["brain"].shape)

    a["atlas"] = on_grid(read_nifti(code_file("templates/AAL3v1.nii")))
    for m in ("csf", "edge", "out"):
        a["m_" + m] = on_grid(read_nifti(fetch(AROMA + f"mask_{m}.nii.gz"))) > 0
    return a


def register(t1_img, epi_mean, epi_aff, ast, points):
    """The voxels of the template mask `points` in the voxel-centre mm of the EPI reference, the
    correlation of the normalised T1 with the template, and the brain in the EPI reference (threshold,
    largest part, holes filled)."""
    import ants
    ants.config.set_ants_deterministic(True, seed_value=1)   # one thread; the same result every run
    t1 = to_ants(t1_img.get_fdata(dtype=np.float32), t1_img.affine)
    t1 = ants.resample_image(t1, (1.5, 1.5, 1.5), use_voxels=False, interp_type=0)
    t1 = ants.n4_bias_field_correction(t1, shrink_factor=4, convergence={"iters": [30, 30], "tol": 1e-6})
    tpl = to_ants(ast["t1"], ast["affine"])
    syn = ants.registration(tpl, t1, "SyN", grad_step=0.2, syn_metric="mattes",
                            reg_iterations=(40, 20, 8))
    bm = to_ants(ndimage.binary_dilation(ast["brain"], iterations=1).astype(np.float32), ast["affine"])
    t1mask = ants.apply_transforms(t1, bm, syn["invtransforms"], interpolator="nearestNeighbor",
                                   whichtoinvert=[True, False])
    m = epi_mean > 0.35*np.percentile(epi_mean, 98)
    lab, n = ndimage.label(ndimage.binary_opening(m, iterations=2))
    m = lab == 1 + np.argmax(ndimage.sum(m, lab, range(1, n + 1)))
    head = ndimage.binary_fill_holes(m)
    m = ndimage.binary_dilation(head, iterations=2)
    epi = to_ants((epi_mean*m).transpose(2, 1, 0), epi_aff)
    rig = ants.registration(epi, t1*t1mask, "Rigid", aff_metric="mattes",
                            aff_random_sampling_rate=0.5)
    # template points -> T1 -> EPI. Points go the opposite way to images.
    ijk = np.argwhere(points)
    mm = (ast["affine"] @ np.c_[ijk, np.ones(len(ijk))].T)[:3].T*[-1, -1, 1]
    df = pd.DataFrame(mm, columns=list("xyz"))
    p = ants.apply_transforms_to_points(3, df, syn["fwdtransforms"])
    p = ants.apply_transforms_to_points(3, p[list("xyz")], rig["fwdtransforms"], whichtoinvert=[True])
    ras = p[list("xyz")].to_numpy()*[-1, -1, 1]
    w = syn["warpedmovout"].numpy()
    b = ast["brain"]
    t1cc = np.corrcoef(w[b], ast["t1"][b])[0, 1]
    for f in {*syn["fwdtransforms"], *syn["invtransforms"], *rig["fwdtransforms"]}:
        if os.path.exists(f):
            os.remove(f)
    return ras, t1cc, head


def variance_normalise(Y, k=30, level=2.3):
    """MELODIC's voxelwise normalisation: the SD of what is left of each series after the first k
    components, where a voxel's weight on them is above `level`, are taken out."""
    Z = Y/(Y.std(0) + 1e-6)
    _, U = np.linalg.eigh(Z @ Z.T/Z.shape[1])
    U = U[:, -k:]
    W = U.T @ Z
    B = U.T @ Y
    B[np.abs(W/W.std(1, keepdims=True)) < level] = 0
    return Y/np.maximum((Y - U @ B).std(0), 1e-2*np.median(Y.std(0)))


def ica(Y, n=200, max_iter=100, tol=1e-4):
    """Spatial FastICA (symmetric, cubic) of Y [time, voxels]; returns the time courses [time, n].
    It starts from the principal components, so it draws no random numbers."""
    Y = variance_normalise(Y - Y.mean(0))
    Y = Y - Y.mean(1, keepdims=True)
    e, U = np.linalg.eigh((Y @ Y.T).astype(np.float64)/Y.shape[1])
    U, e = U[:, ::-1][:, :n], e[::-1][:n]
    X = ((U/np.sqrt(e)).T.astype(np.float32)) @ Y
    W = np.eye(n, dtype=np.float32)
    for it in range(max_iter):
        S = W @ X
        W1 = (S**3) @ X.T/X.shape[1] - 3*W
        u, _, vt = np.linalg.svd(W1, full_matrices=False)
        W1 = u @ vt
        lim = np.abs(np.abs((W1*W).sum(1)) - 1)
        W = W1
        if np.median(lim) < tol:
            break
    return (U*np.sqrt(e)) @ W.T.astype(np.float64), W @ X, it + 1


def aroma_classify(mix, maps, pars, csf, edge):
    """ICA-AROMA's four features and its decision rule (Pruim et al. 2015; ICA_AROMA_functions.py).
    The correlation uses all volumes at once in place of 1000 random splits; the maps are
    thresholded at |z| > 2.3 in place of MELODIC's mixture model."""
    rp = np.c_[pars, np.r_[np.zeros((1, 6)), np.diff(pars, axis=0)]]
    lag = np.r_[np.zeros((1, 12)), rp[:-1]]; lead = np.r_[rp[1:], np.zeros((1, 12))]
    R = np.c_[rp, lag, lead]
    z = lambda a: (a - a.mean(0))/(a.std(0) + 1e-12)
    c = np.maximum(np.abs(z(mix).T @ z(R)).max(1), np.abs(z(mix**2).T @ z(R**2)).max(1))/len(mix)
    F = np.abs(np.fft.rfft(mix, axis=0))**2
    f = np.fft.rfftfreq(len(mix), TR)
    sel = f > 0.01
    F, f = F[sel], f[sel]
    frac = np.cumsum(F, 0)/F.sum(0)
    hfc = (f[np.argmin((frac - 0.5)**2, 0)] - 0.01)/(0.5/TR - 0.01)
    a = np.abs(maps)*(np.abs(maps) > 2.3)
    tot = a.sum(1) + 1e-9
    fc = a[:, csf].sum(1)/tot
    fe = a[:, edge].sum(1)/(tot - a[:, csf].sum(1) + 1e-9)
    hyp = -19.9751070082159 + 9.95127547670627*c + 24.8333160239175*fe
    rules = np.c_[hyp > 0, hfc > 0.35, fc > 0.10]            # motion and edge; high frequency; CSF
    return rules.any(1), rules


def regressors(p):
    d = np.r_[np.zeros((1, p.shape[1])), np.diff(p, axis=0)]
    return np.c_[p, p**2, d, d**2]


def basis(X, nt):
    """Orthonormal basis of the regressors with a constant and a linear trend."""
    X = np.c_[np.ones(nt), np.linspace(-1, 1, nt), X]
    X = np.c_[X[:, :1], X[:, 1:] - X[:, 1:].mean(0)]
    X = X/(np.linalg.norm(X, axis=0) + 1e-12)
    u, s, _ = np.linalg.svd(X, full_matrices=False)
    return u[:, s > 1e-8*s[0]].astype(np.float32)


_A = None


def preprocess(sub, bold_url, t1_url, slice_times, onset, out_dir, verbose=False):
    """One participant. Returns ROI series, motion and quality measures; writes the voxel series of
    the narrative window (derived data) to a temporary directory for the spatial ISC."""
    global _A
    tm = [("start", time.time())]
    mark = lambda s: tm.append((s, time.time()))
    if _A is None:
        _A = assets()
    A = _A
    data, hdr = stream_bold(bold_url); mark("download")
    nt = data.shape[0]
    zooms = np.array(hdr.get_zooms()[:3], float)
    aff = hdr.get_best_affine()
    pars, V = realign(data, zooms); mark("realign")
    slice_timing(data, slice_times); mark("slice timing")
    nz, ny, nx = data.shape[1:]
    g = np.indices((nz, ny, nx)).reshape(3, -1)[::-1].T.astype(np.float64)*zooms + V[:3, 3]
    Vi, mean, buf = np.linalg.inv(V), np.zeros(nz*ny*nx), np.empty(nz*ny*nx, np.float32)
    for t in range(5, nt, max(1, nt//30)):
        _linear(data[t].astype(np.float32), Vi @ rigid(pars[t]), g, buf); mean += buf
    mean = (mean/mean.max()*1000).reshape(nz, ny, nx).astype(np.float32)
    wide = ndimage.binary_dilation(A["brain"], iterations=2)
    ras, t1cc, head = register(read_nifti(fetch(t1_url)), mean, aff, A, wide); mark("register")
    P = (np.linalg.inv(aff) @ np.c_[ras, np.ones(len(ras))].T)[:3].T
    fovw = np.all((P > -0.5) & (P < np.array([nx, ny, nz]) - 0.5), axis=1)
    # An EPI brain mask as fMRIPrep's: the brain of the reference, dilated by one voxel (its last step,
    # AFNI's 3dAutomask, dilates by one). Level 3: without dilation; 2: by one voxel; 1: by two.
    level = head.astype(np.uint8)
    for _ in range(2):
        level += ndimage.binary_dilation(level > 0)
    q = np.rint(P).astype(int)
    epi_mask = np.zeros(len(P), np.uint8)
    epi_mask[fovw] = level[q[fovw, 2], q[fovw, 1], q[fovw, 0]]
    P = (P*zooms + V[:3, 3]).astype(np.float64)
    # `brain` holds the template brain, which every claim uses; `rim` the two voxels around it, for the
    # tSNR within the EPI mask only. Columns of Y: the brain, then the rim.
    b = A["brain"]
    isb = b[wide]
    fov = fovw[isb]
    box = tuple(slice(i.min(), i.max() + 1) for i in np.nonzero(wide))
    bb, wb = b[box], wide[box]
    k = half_kernel(6/2.3548/2)
    norm, normw = _smooth3(bb.astype(np.float32), k)[bb], _smooth3(wb.astype(np.float32), k)[wb][~isb]
    n, nw = int(isb.sum()), len(P)
    Y = np.empty((nt, nw), np.float32)
    s1, s2 = np.zeros(nw), np.zeros(nw)
    cube, cubew, buf = np.zeros(bb.shape, np.float32), np.zeros(bb.shape, np.float32), np.empty(nw, np.float32)
    for t in range(nt):
        _cubic(data[t].astype(np.float32), Vi @ rigid(pars[t]), P, buf)
        s1 += buf; s2 += buf.astype(np.float64)**2
        cubew[wb] = buf
        cube[bb] = buf[isb]
        Y[t, :n] = _smooth3(cube, k)[bb]/norm
        Y[t, n:] = _smooth3(cubew, k)[wb][~isb]/normw
    del data; mark("resample, smooth")
    order = np.r_[np.flatnonzero(isb), np.flatnonzero(~isb)]
    s1, s2, epi_mask, fovw = s1[order], s2[order], epi_mask[order], fovw[order]
    mu, sd = s1/nt, np.sqrt(np.maximum(s2/nt - (s1/nt)**2, 0))
    goodw = mu > 0.1*np.median(mu[:n])
    good = goodw[:n]
    ratio = lambda m, s, g: np.where(g & (s > 0), m/np.maximum(s, 1e-6), np.nan)
    tsnr = {"c": ratio(mu, sd, goodw)}
    ym = Y.mean(0); Y -= ym
    ijk = np.argwhere(b)
    sub2 = np.flatnonzero((ijk % 2 == 0).all(1) & good)
    csf, edge = A["m_csf"][b][sub2], (A["m_edge"] | A["m_out"])[b][sub2]
    y = Y[:, sub2]
    mix, maps, n_it = ica(y)
    noise, rules = aroma_classify(mix, maps, pars, csf, edge)
    mark("ICA")
    conf = pd.read_csv(io.BytesIO(code_file(
        f"Behavioral/movements/sub-{sub}_task-narrative_desc-confounds_timeseries.tsv")), sep="\t",
        usecols=lambda c: not any(s in c for s in ("comp_cor", "cosine", "global"))).fillna(0)
    assert len(conf) == nt
    pub = conf[[c for c in conf if c.startswith("aroma_motion")]].to_numpy()
    mp = ["trans_x", "trans_y", "trans_z", "rot_x", "rot_y", "rot_z"]
    cw = [v + s for v in ("csf", "white_matter") for s in
          ("", "_derivative1", "_power2", "_derivative1_power2")]
    cc = conf[cw + [c for c in conf if c.startswith("motion_outlier")]].to_numpy()
    # The same features for the paper's noise components, with maps from a joint regression
    pz = (pub - pub.mean(0))/pub.std(0)
    y = y/(y.std(0) + 1e-6)
    beta = np.linalg.pinv(pz).astype(np.float32) @ y
    beta /= (y - pz.astype(np.float32) @ beta).std(0)
    rules_pub = aroma_classify(pz, beta/beta.std(1, keepdims=True), conf[mp].to_numpy(), csf, edge)[1]
    del y, maps
    mark("confounds")
    lab = A["atlas"][b]
    ids = np.unique(lab[lab > 0])
    use = good & fov
    first = int(round(onset/TR))
    win = slice(first, first + 220)
    M24 = regressors(pars)
    Qs = {"main": basis(M24, nt), "no_aroma": basis(M24, nt),
          "published_aroma": basis(M24, nt), "code_confounds": basis(np.c_[M24, cc], nt)}
    B = np.linalg.pinv(mix).astype(np.float32)[noise]
    N = mix[:, noise].astype(np.float32)
    # The paper's own noise components, removed non-aggressively. Its other components are not
    # public; the 200 - n of ours that the published noise explains least stand in for them.
    qp, mz = basis(pub, nt), mix - mix.mean(0)
    r2 = ((qp.T @ mz)**2).sum(0)/(mz**2).sum(0)
    sig = np.argsort(r2)[:max(200 - pub.shape[1], 1)]
    pubz = (pub - pub.mean(0))/pub.std(0)
    Bp = np.linalg.pinv(np.c_[pubz, mz[:, sig]/mz[:, sig].std(0)])[:pub.shape[1]].astype(np.float32)
    Np = pubz.astype(np.float32)
    hot = [(lab == i) & use for i in ids]
    sums = {v: np.zeros((nt, len(ids))) for v in VARIANTS}
    tsnr.update({k_: np.full(nw, np.nan) for k_ in ("a", "b", "a_published")})
    keep = np.cumsum(lab > 0) - 1
    V_ = {v: np.empty((220, int((lab > 0).sum())), np.float16) for v in SPATIAL}
    cuts = sorted({*range(0, nw, 15000), n, nw})            # no piece holds both brain and rim
    for c in map(slice, cuts[:-1], cuts[1:]):
        y0 = Y[:, c]
        y1 = y0 - N @ (B @ y0)                      # non-aggressive removal of the noise ICs
        y2 = y0 - Np @ (Bp @ y0)
        tsnr["a"][c] = ratio(ym[c], y1.std(0), goodw[c])
        tsnr["a_published"][c] = ratio(ym[c], y2.std(0), goodw[c])
        if c.start >= n:                            # the rim: tSNR only
            tsnr["b"][c] = ratio(ym[c], (y1 - Qs["main"] @ (Qs["main"].T @ y1)).std(0), goodw[c])
            continue
        for v in VARIANTS:
            y = y0 if v == "no_aroma" else y2 if v == "published_aroma" else y1
            y = y - Qs[v] @ (Qs[v].T @ y)
            sb = y.std(0)
            y /= np.maximum(sb, 1e-6)
            if v == "main":
                tsnr["b"][c] = ratio(ym[c], sb, goodw[c])
            if v in SPATIAL:
                l = lab[c] > 0
                V_[v][:, keep[c][l]] = y[win][:, l]
            for j, h in enumerate(hot):
                if h[c].any():
                    sums[v][:, j] += y[:, h[c]].sum(1)
    cnt = np.array([h.sum() for h in hot], float)
    cnt[cnt == 0] = np.nan
    roi = {v: sums[v]/cnt for v in VARIANTS}
    # [voxel, time], voxels sorted by ROI, so that the series of one ROI are read in one piece
    by_roi = np.argsort(lab[lab > 0], kind="stable")
    for v in SPATIAL:
        np.save(f"{out_dir}/sub-{sub}_{v}.npy", np.ascontiguousarray(V_[v].T[by_roi]))
    mark("denoise")
    qn = basis(N, nt)[:, 1:]
    inside = {"template brain": np.arange(nw) < n, "EPI mask": epi_mask >= 2,
              "EPI mask, not dilated": epi_mask == 3, "EPI mask, dilated twice": epi_mask >= 1}
    out = dict(sub=sub, nt=nt, zooms=zooms, tr=float(hdr.get_zooms()[3]), pars=pars,
               fd=fd_power(pars), roi=roi, roi_ids=ids, t1cc=t1cc, in_view=use[lab > 0], n_it=n_it,
               fov=np.array([use[lab == i].mean() for i in ids]),
               epi_cc=np.corrcoef(mu[:n][use], A["t1"][b][use])[0, 1],
               rules=rules, rules_pub=rules_pub,
               tsnr_mean={m: {k_: float(np.nanmean(v[w])) for k_, v in tsnr.items()} for m, w in inside.items()},
               mask_size={m: int((w & goodw).sum()) for m, w in inside.items()},
               mask_dice=float(2*(inside["EPI mask"] & inside["template brain"]).sum()/(inside["EPI mask"].sum() + n)),
               n_noise=int(noise.sum()), n_pub=pub.shape[1],
               noise_overlap=float(((qp.T @ qn)**2).sum()/qn.shape[1]),
               pub_max=max(int(c.split("_")[-1]) for c in conf if c.startswith("aroma_motion")),
               pub_pars=conf[mp].to_numpy(), pub_fd=conf["framewise_displacement"].to_numpy(),
               tsnr={k_: v[:n].astype(np.float32) for k_, v in tsnr.items()}, mean=ym[:n].astype(np.float32),
               time={q: round(y - x, 1) for (_, x), (q, y) in zip(tm[:-1], tm[1:])})
    if verbose:
        print(sub, out["time"], "noise", out["n_noise"], "published", out["n_pub"], "overlap",
              round(out["noise_overlap"], 2), "t1cc", round(t1cc, 2), "iter", n_it, flush=True)
    return out
