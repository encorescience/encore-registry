"""Loading, preprocessing, first-level models, searchlight decoding and group tests for
OPENNEURO:ds004562, snapshot 1.0.4 (Song et al. 2023, doi:10.3389/fnhum.2023.1221944).

Where a parameter comes from. Letters S, O, P, G, D, T, R are the shared methods in the header of
claims/song-2023.yaml, which cite the paper's Methods and its code (github.com/YJ-0000/
Multi-context_Representation_during_VisuomotorAdaptation, commit 81be0e3a). "Code" below is that code.

The paper used SPM12, CONN and The Decoding Toolbox in MATLAB. This module is a Python implementation
of the same steps. What differs from SPM12 is marked DIFFERS and listed in the attempt's deviations.
Everything is read into memory from the pinned snapshot; nothing is written to disk except the
temporary transform files ANTs makes.
"""
import io
import multiprocessing as mp
import os
import time
import zlib
from concurrent.futures import ProcessPoolExecutor

for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS",
           "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_k, "1")
# One instruction set (AVX2) for OpenBLAS, numba and numpy on every processor, so that the last digits, and with them the
# voxel counts, do not depend on the machine: with the native settings two processor types gave counts that differed by up
# to 63 voxels. Set before numpy is imported and inherited by the workers. A standard choice that changes no method.
for _k, _v in (("OPENBLAS_CORETYPE", "Haswell"), ("OPENBLAS_L2_SIZE", "2048"), ("NUMBA_CPU_NAME", "haswell"), ("NUMBA_CPU_FEATURES", ""),
               ("NPY_DISABLE_CPU_FEATURES", "AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR")):
    os.environ[_k] = _v

import numpy as np
import pandas as pd
import requests
import nibabel as nib
import numba as nb
from scipy import ndimage, special, stats
from scipy.io import loadmat
from scipy.linalg import toeplitz

DATASET, VERSION = "ds004562", "1.0.4"
SUBJECTS = list(range(1, 24))
EXCLUDED = 16                       # incomplete scan (README of the dataset; paper, Subjects)
ANALYSED = [s for s in SUBJECTS if s != EXCLUDED]
CONTEXTS = ["rotation+90", "rotation-90", "mirror"]
DIRECTIONS = ["leftward", "rightward", "upward", "downward"]
TR, N_SLICES = 2.3, 41

# Inputs that are not in the dataset, each at a fixed version.
CONN = "https://raw.githubusercontent.com/alfnie/conn/3b8513a9d1b9cfe85c4f82eeddf16e60c4bc57d9/"
SPM = "https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8/"
FSL = "https://git.fmrib.ox.ac.uk/fsl/data_atlases/-/raw/b3ad6133f723052d8295c48c68bbc8ab05961874/"
TEMPLATEFLOW = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
TEMPLATE_VERSIONS = {}              # filled by template(): the S3 version ids that were read

_session = requests.Session()


def arithmetic():
    """The instruction sets in force, as the libraries report them."""
    from threadpoolctl import threadpool_info
    off = np.show_config(mode="dicts")["SIMD Extensions"].get("found", [])
    return {"OpenBLAS": sorted({i["architecture"] for i in threadpool_info() if i["internal_api"] == "openblas"}), "numba": nb.config.CPU_NAME, "numpy uses": off}


def get(url, **kw):
    for attempt in range(5):
        try:
            r = _session.get(url, timeout=120, **kw)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if attempt == 4:
                raise


def file_table():
    """Every file of the pinned snapshot: name, size, id (checksum) and its versioned url."""
    q = '{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": q % (DATASET, VERSION)}, timeout=120)
    r.raise_for_status()
    t = pd.DataFrame(r.json()["data"]["snapshot"]["files"])
    t["url"] = t.urls.str[0]
    return t.set_index("filename")


def func_name(s, kind):
    return f"sub-{s:02d}/ses-02fmri/func/sub-{s:02d}_ses-02fmri_task-adaptation_{kind}"


def read_events(files, s, day):
    name = func_name(s, "events.tsv") if day == 2 else \
        f"sub-{s:02d}/ses-01pre/beh/sub-{s:02d}_ses-01pre_task-adaptation_events.tsv"
    return pd.read_csv(io.StringIO(get(files.url[name]).text), sep="\t")


def raw_names(files, day):
    """Raw behaviour files of a day, in name order: the code pairs the nth with the nth subject."""
    d = "derivatives/rawdata/" + ("ses-01pre/" if day == 1 else "ses-02fmri/")
    return sorted(n for n in files.index if n.startswith(d) and n.endswith(".mat"))


def read_raw(files, name):
    m = loadmat(io.BytesIO(get(files.url[name]).content))
    return {"points": m["thePointsAll"], "start": m["startTimeScanning"].ravel(), "times": m["theTimesAll"],
            "duration": np.array([np.ravel(d) for d in m["durationTrial"].ravel()], float)}


CENTRE = {1: (500, 375), 2: (400, 300)}    # O: Step1_Behavior_analysis.m, midX and midY
LIMIT = 1.5 * 7 * 16                       # O: one and a half line lengths, 168 pixels


def outlier_trial(points, day, rule="main"):
    d = np.asarray(points, float) - CENTRE[day]
    dist = np.sqrt((d ** 2).sum(1)) if rule == "main" else np.sqrt((d ** 2).mean(1))
    return bool((dist > LIMIT).any())


def read_bold(url):
    """(x, y, z, t) int16 array and affine, decompressed as it streams."""
    d, buf, pos = zlib.decompressobj(31), None, 0
    for attempt in range(4):
        try:
            d, head, buf, pos = zlib.decompressobj(31), b"", None, 0
            with requests.get(url, stream=True, timeout=120) as r:
                r.raise_for_status()
                for c in r.iter_content(1 << 20):
                    c = d.decompress(c)
                    if buf is None:
                        head += c
                        if len(head) < 352:
                            continue
                        h = nib.Nifti1Header.from_fileobj(io.BytesIO(head[:348]), check=False)
                        off, shape = int(h["vox_offset"]), h.get_data_shape()
                        buf = np.empty(int(np.prod(shape)) * 2, np.uint8)
                        c = head[off:]
                    buf[pos:pos + len(c)] = np.frombuffer(c, np.uint8)
                    pos += len(c)
            assert pos == len(buf)
            return buf.view("<i2").reshape(shape, order="F"), h.get_best_affine()
        except (requests.RequestException, AssertionError):
            if attempt == 3:
                raise


def read_nifti(url, **kw):
    b = get(url, **kw).content
    if b[:2] == b"\x1f\x8b":
        b = zlib.decompress(b, 31)
    im = nib.Nifti1Image.from_bytes(b)
    return np.asarray(im.dataobj), im.affine


# --- P: realignment, slice timing, outlier scans ------------------------------------------------------

def rigid(p):
    """spm_matrix for a rigid transform: translations in mm, rotations in radians."""
    cx, cy, cz = np.cos(p[3:6]); sx, sy, sz = np.sin(p[3:6])
    T = np.eye(4); T[:3, 3] = p[:3]
    X = np.array([[1, 0, 0, 0], [0, cx, sx, 0], [0, -sx, cx, 0], [0, 0, 0, 1.]])
    Y = np.array([[cy, 0, sy, 0], [0, 1, 0, 0], [-sy, 0, cy, 0], [0, 0, 0, 1.]])
    Z = np.array([[cz, sz, 0, 0], [-sz, cz, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1.]])
    return T @ X @ Y @ Z


def rigid_params(M):
    """Inverse of rigid(), as spm_imatrix."""
    ry = np.arcsin(np.clip(M[0, 2], -1, 1)); c = np.cos(ry)
    return np.array([*M[:3, 3], np.arctan2(M[1, 2] / c, M[2, 2] / c), ry, np.arctan2(M[0, 1] / c, M[0, 0] / c)])


@nb.njit(cache=True, fastmath=True)
def _trilinear(v, M, pts, out):
    nx, ny, nz = v.shape
    for i in range(pts.shape[0]):
        a, b, c = pts[i, 0], pts[i, 1], pts[i, 2]
        x = M[0, 0] * a + M[0, 1] * b + M[0, 2] * c + M[0, 3]
        y = M[1, 0] * a + M[1, 1] * b + M[1, 2] * c + M[1, 3]
        z = M[2, 0] * a + M[2, 1] * b + M[2, 2] * c + M[2, 3]
        if x < 0 or y < 0 or z < 0 or x >= nx - 1 or y >= ny - 1 or z >= nz - 1:
            out[i] = np.nan
            continue
        i0, j0, k0 = int(x), int(y), int(z)
        fx, fy, fz = x - i0, y - j0, z - k0
        s = 0.0
        for di in range(2):
            wx = fx if di else 1 - fx
            for dj in range(2):
                wy = fy if dj else 1 - fy
                s += wx * wy * (v[i0 + di, j0 + dj, k0] * (1 - fz) + v[i0 + di, j0 + dj, k0 + 1] * fz)
        out[i] = s


@nb.njit(cache=True)
def _clip(i, n):
    if i < 0:
        i = -i
    if i >= n:
        i = 2 * n - 2 - i
    return i


@nb.njit(cache=True, fastmath=True)
def _cubic(c, M, pts, out):
    """Cubic B-spline interpolation of prefiltered coefficients c at M*pts (mirror boundary)."""
    nx, ny, nz = c.shape
    w = np.empty((3, 4)); ix = np.empty((3, 4), np.int64)
    dims = (nx, ny, nz)
    for i in range(pts.shape[0]):
        for d in range(3):
            x = M[d, 0] * pts[i, 0] + M[d, 1] * pts[i, 1] + M[d, 2] * pts[i, 2] + M[d, 3]
            x = min(max(x, 0.0), dims[d] - 1.0)
            k = int(x); f = x - k; g = 1 - f
            w[d, 0] = g * g * g / 6
            w[d, 1] = 2 / 3 - 0.5 * f * f * (2 - f)
            w[d, 2] = 2 / 3 - 0.5 * g * g * (2 - g)
            w[d, 3] = f * f * f / 6
            for q in range(4):
                ix[d, q] = _clip(k - 1 + q, dims[d])
        s = 0.0
        for a in range(4):
            for b in range(4):
                wab = w[0, a] * w[1, b]
                t = 0.0
                for e in range(4):
                    t += w[2, e] * c[ix[0, a], ix[1, b], ix[2, e]]
                s += wab * t
        out[i] = s


def _smooth(v, fwhm, vox):
    return ndimage.gaussian_filter(v, np.asarray(fwhm) / 2.3548 / np.asarray(vox), mode="nearest", truncate=3)


def realign(bold, A):
    """Rigid motion of every volume against the first (code: quality 0.9, separation 4 mm, FWHM 5 mm,
    register to first). Least squares with an intensity scale, by inverse-compositional Gauss-Newton.
    Returns the transforms from first-volume world space to each volume's, and SPM-style parameters."""
    vox = np.linalg.norm(A[:3, :3], axis=0); Ai = np.linalg.inv(A)
    ref = _smooth(bold[..., 0].astype(np.float32), 5, vox)
    grid = np.stack(np.meshgrid(*[np.arange(2, n - 2, 4 / h) for n, h in zip(ref.shape, vox)], indexing="ij"), -1).reshape(-1, 3)
    I4 = np.eye(4)
    r0 = np.empty(len(grid)); _trilinear(ref, I4, grid, r0)
    keep = r0 > ref.mean()
    grid, r0 = grid[keep], r0[keep]
    w = grid @ A[:3, :3].T + A[:3, 3]
    g = [np.empty(len(grid)) for _ in range(3)]
    for d, G in enumerate(np.gradient(ref)):
        _trilinear(G.astype(np.float32), I4, grid, g[d])
    g = np.stack(g, 1) @ Ai[:3, :3]
    J = np.empty((len(grid), 7)); e = 1e-5
    for k in range(6):
        p = np.zeros(6); p[k] = e
        J[:, k] = (g * (((w @ rigid(p)[:3, :3].T + rigid(p)[:3, 3]) - w) / e)).sum(1)
    J[:, 6] = r0
    P = np.linalg.pinv(J)
    nt = bold.shape[3]; out = np.empty((nt, 4, 4)); T = np.eye(4); y = np.empty(len(grid))
    for t in range(nt):
        v = _smooth(bold[..., t].astype(np.float32), 5, vox)
        for _ in range(12):
            _trilinear(v, Ai @ T @ A, grid, y)
            r = np.where(np.isfinite(y), y - r0, 0)
            d = P @ r
            T = T @ np.linalg.inv(rigid(d[:6]))
            if np.abs(d[:3]).max() < 2e-3 and np.abs(d[3:6]).max() < 2e-5:
                break
        out[t] = T
    return out, np.array([rigid_params(np.linalg.inv(T)) for T in out])


def reslice(bold, A, T, region):
    """Every volume resampled onto the first one's grid, in the voxels of region. DIFFERS: cubic B-spline
    where the code uses 7th degree, and no unwarping of the movement-by-susceptibility field."""
    pts = np.argwhere(region).astype(np.float64); Ai = np.linalg.inv(A)
    Y = np.empty((len(pts), bold.shape[3]), np.float32); o = np.empty(len(pts))
    for t in range(bold.shape[3]):
        c = ndimage.spline_filter(bold[..., t].astype(np.float32), order=3, output=np.float32, mode="mirror")
        _cubic(c, Ai @ T[t] @ A, pts, o)
        Y[:, t] = o
    return Y


def slice_timing(Y, z, times, ref=TR / 2):
    """spm_slice_timing: each slice shifted to the middle of the TR by a phase shift of its Fourier transform,
    with the series padded by a line from its last to its first value."""
    n = Y.shape[1]; m = int(2 ** np.ceil(np.log2(n + 100)))
    ramp = np.linspace(0, 1, m - n, endpoint=False, dtype=np.float32)
    f = np.fft.rfftfreq(m)
    for k in np.unique(z):
        i = np.flatnonzero(z == k)
        pad = Y[i, -1:] + (Y[i, :1] - Y[i, -1:]) * ramp
        F = np.fft.rfft(np.concatenate([Y[i], pad], 1), axis=1)
        F *= np.exp(2j * np.pi * f * (ref - times[k]) / TR)
        Y[i] = np.fft.irfft(F, m, axis=1)[:, :n]
    return Y


def outlier_scans(g, params):
    """ART as CONN runs it (alfnie/conn, art.m): robust z of the scan-to-scan change of the global signal above 5,
    or largest scan-to-scan movement of six control points above 0.9 mm; both scans of the pair are flagged."""
    d = np.diff(g); d0 = np.r_[0, d]
    z = np.r_[0, (d - np.median(d0)) / (0.7413 * np.diff(np.percentile(d0, [25, 75]))[0])]
    c = np.array([[70, 0, 0], [0, 70, 0], [0, 0, 75], [-70, 0, 0], [0, -110, 0], [0, 0, -45]], float)
    q = np.array([(rigid(p)[:3, :3] @ c.T + rigid(p)[:3, 3:]).T for p in params])
    fd = np.r_[0, np.linalg.norm(np.diff(q, axis=0), axis=2).max(1)]
    hit = lambda x, lim: (np.abs(x) > lim) | (np.abs(np.r_[x[1:], 0]) > lim)
    return hit(z, 5) | hit(fd, 0.9), fd, z


# --- G: first-level models ----------------------------------------------------------------------------

def hrf(dt):
    """Canonical HRF of SPM (spm_hrf, default parameters)."""
    u = np.arange(int(32 / dt) + 1)
    h = stats.gamma.pdf(u, 6, scale=1 / dt) - stats.gamma.pdf(u, 16, scale=1 / dt) / 6
    return h / h.sum()


def regressor(onsets, durations, n, weights=None):
    """Box-cars convolved with the HRF on 16 bins per TR, sampled at bin 8 (code: fmri_t 16, fmri_t0 8)."""
    dt = TR / 16; u = np.zeros(n * 16 + 400)
    w = np.ones(len(onsets)) if weights is None else weights
    for o, d, a in zip(onsets, durations, w):
        i = int(round(o / dt)); u[i:i + max(1, int(round(d / dt)))] += a
    return np.convolve(u, hrf(dt))[:n * 16][7::16]


def cosines(n, cut=128):
    """Discrete cosine set of the 128 s high-pass filter (spm_filter)."""
    k = int(np.fix(2 * n * TR / cut + 1)); t = (2 * np.arange(n) + 1) * np.pi / (2 * n)
    return np.stack([np.sqrt(2 / n) * np.cos(j * t) for j in range(1, k)], 1)


def confounds(params, bad):
    """Six motion parameters with their gradients, and one regressor per outlier scan."""
    n = len(params)
    return np.column_stack([params, np.gradient(params, axis=0), np.eye(n)[:, bad]])


def model_g1(ev, outlier, n, switch=False):
    """G1. Columns: erasing +90, -90, mirror; preparation; score; block end; outlier trials (one each).
    switch adds the code's context-switch modulator of the preparation regressor."""
    e = ev[ev.trial_type == "erasing"].reset_index(drop=True); out = outlier.ravel()
    X = [regressor(*e.loc[(e.session_type == c) & ~out, ["onset", "duration"]].T.values, n) for c in CONTEXTS]
    for k in ("start_session", "score", "end_session"):
        X.append(regressor(*ev.loc[ev.trial_type == k, ["onset", "duration"]].T.values, n))
    X += [regressor([e.onset[i]], [e.duration[i]], n) for i in np.flatnonzero(out)]
    if switch:
        s = ev[ev.trial_type == "start_session"]; t = s.session_type.values
        m = np.r_[0, np.where(t[1:] == t[:-1], -1, 1)].astype(float)
        X.append(regressor(s.onset.values, s.duration.values, n, m - m.mean()))
    return np.stack(X, 1)


def model_g2(ev, outlier, n):
    """G2. Returns the design and, for each context (row), direction and occurrence, the column of its beta
    (-1 when the block has no valid trial in that direction), and the preparation columns."""
    X, era, prep, seen = [], -np.ones((3, 4, 5), int), -np.ones((3, 5), int), [0, 0, 0]
    for b in range(1, 16):
        d = ev[ev.session_number == b].reset_index(drop=True)
        c = CONTEXTS.index(d.session_type[0]); k = seen[c]; seen[c] += 1
        prep[c, k] = len(X); X.append(regressor([d.onset[0]], [d.duration[0]], n))
        X.append(regressor([d.onset[1]], [d.duration[1]], n))          # first trial, not used
        e = d.iloc[2:18]; out = outlier[b - 1, 1:]
        for j, name in enumerate(DIRECTIONS):
            i = (e.stimulus_direction.values == name) & ~out
            if i.any():
                era[c, j, k] = len(X)
                X.append(regressor(e.onset.values[i], e.duration.values[i], n))
        for i in np.flatnonzero(out):
            X.append(regressor([e.onset.values[i]], [e.duration.values[i]], n))
        for r in (18, 19):
            X.append(regressor([d.onset[r]], [d.duration[r]], n))
    return np.stack(X, 1), era, prep


def _reml_ar1(C, X):
    """spm_reml with SPM's AR(1) components (an AR(0.2) correlation and its derivative), on the pooled
    covariance C of the voxels. Returns the correlation matrix."""
    n = len(C); k = np.arange(n); Q = [toeplitz(0.2 ** k), toeplitz(k * 0.2 ** np.maximum(k - 1, 0))]
    h = np.array([1.0, 0.0])
    for _ in range(8):
        iV = np.linalg.inv(h[0] * Q[0] + h[1] * Q[1])
        iVX = iV @ X
        P = iV - iVX @ np.linalg.pinv(X.T @ iVX) @ iVX.T
        PQ = [P @ q for q in Q]; PC = P @ C
        g = np.array([-0.5 * np.trace(a) + 0.5 * (a * PC.T).sum() for a in PQ])
        H = np.array([[0.5 * (a * b.T).sum() for b in PQ] for a in PQ])
        d = np.linalg.solve(H, g); h = h + d
        if abs(d).max() < 1e-3:
            break
    V = h[0] * Q[0] + h[1] * Q[1]
    return V * n / np.trace(V)


def fit_glm(Y, X, conf, mask, n_interest):
    """Generalised least squares as SPM does it: one AR(1) structure for the brain, estimated by ReML from the
    voxels of mask responding to the task (F test, p < 0.001; at most 6000 of them, evenly spaced), then
    whitening, then the high-pass filter. Returns the betas of X (voxels, columns) and the lag-1 autocorrelation."""
    n = Y.shape[1]; D = cosines(n)
    F = np.column_stack([X, conf, np.ones(n)])
    F = F / np.maximum(np.abs(F).max(0), 1e-12)
    full = np.column_stack([F, D]); red = np.column_stack([F[:, n_interest:], D])
    idx = np.flatnonzero(mask); y = Y[idx[::max(1, len(idx) // 12000)]]
    def rss(M):
        q = np.linalg.svd(M, full_matrices=False); q = q[0][:, q[1] > 1e-8 * q[1][0]].astype(np.float32)
        return ((y ** 2).sum(1) - ((y @ q) ** 2).sum(1)).astype(float), q.shape[1]
    yc = y.mean(1, keepdims=True); y = y - yc
    (r1, k1), (r0, k0) = rss(full), rss(red)
    f = ((r0 - r1) / (k1 - k0)) / (r1 / (n - k1))
    sel = f > stats.f.isf(0.001, k1 - k0, n - k1)
    ys = (y[sel] / np.sqrt(r1[sel] / (n - k1))[:, None].astype(np.float32))[:6000]
    C = (ys.T @ ys).astype(float) / len(ys)
    V = _reml_ar1(C, full)
    ev, E = np.linalg.eigh(V); W = (E / np.sqrt(ev)) @ E.T
    K = lambda M: M - D @ (D.T @ M)
    B = np.linalg.pinv(K(W @ F)) @ K(W)
    scale = np.abs(np.column_stack([X])).max(0)
    return (Y @ B[:X.shape[1]].T.astype(np.float32)) / np.maximum(scale, 1e-12).astype(np.float32), V[0, 1], int(sel.sum())


# --- D: decoding --------------------------------------------------------------------------------------

def designs(era, prep):
    """Training and test sets of every decoding analysis, as lists of (training, labels, test, labels) over beta
    columns. Directions: 0 left, 1 right, 2 up, 3 down; contexts: 0 +90, 1 -90, 2 mirror.
    Figures 2 and 3 of the paper; Step3_mvpa02 to 08 of the code."""
    L, R, U, D = range(4); P90, N90, MIR = range(3)
    # visual direction that a hand movement (left, right, up, down) gives in each context
    hand = {P90: [U, D, R, L], N90: [D, U, L, R], MIR: [R, L, U, D]}
    hand_of = {c: {v: h for h, v in enumerate(hand[c])} for c in hand}
    def part(a, b, folds=None):
        """a and b are (context, direction) for the two classes; folds picks block occurrences."""
        x = [(era[c][d][k], lab) for (c, d), lab in ((a, 1), (b, -1)) for k in (range(5) if folds is None else folds)]
        x = [(i, l) for i, l in x if i >= 0]
        return [i for i, _ in x], [l for _, l in x]
    out = {"visual": [], "movement": []}
    for c1 in range(3):
        for c2 in range(3):
            if c1 == c2:
                continue
            for pair in ((U, D), (L, R)):
                tr, te = [(c1, d) for d in pair], [(c2, d) for d in pair]
                if all(hand_of[c1][d] != hand_of[c2][d] for d in pair):
                    out["visual"].append((*part(*tr), *part(*te)))
                tr, te = [(c1, hand[c1][h]) for h in pair], [(c2, hand[c2][h]) for h in pair]
                if all(hand[c1][h] != hand[c2][h] for h in pair):
                    out["movement"].append((*part(*tr), *part(*te)))
    rot = []
    for v in (U, L, R, D):        # Step3_mvpa04, pairs 1 to 4; 5 to 8 swap training and test
        t = {U: (R, L), L: (U, D), R: (D, U), D: (L, R)}[v]
        rot.append((((N90, v), (P90, v)), ((N90, t[0]), (P90, t[1]))))
    rvm = [(((N90, U), (MIR, U)), ((N90, R), (MIR, D))), (((P90, U), (MIR, U)), ((P90, L), (MIR, D))),
           (((N90, L), (MIR, L)), ((N90, D), (MIR, R))), (((P90, L), (MIR, L)), ((P90, U), (MIR, R))),
           (((N90, L), (MIR, U)), ((N90, D), (MIR, D))), (((P90, R), (MIR, U)), ((P90, D), (MIR, D))),
           (((N90, U), (MIR, L)), ((N90, R), (MIR, R))), (((P90, D), (MIR, L)), ((P90, R), (MIR, R)))]
    for name, pairs in (("rotations", rot), ("rot_mirror", rvm)):
        pairs = pairs + [(b, a) for a, b in pairs]
        out[name + "_all"] = [(*part(*a), *part(*b)) for a, b in pairs]
        out[name + "_cv"] = [(*part(*a, folds=[k for k in range(5) if k != j]), *part(*b, folds=[j]))
                             for a, b in pairs for j in range(5)]
    def prep_folds(c1, c2):
        return [([prep[c][k] for c in (c1, c2) for k in range(5) if k != j], [1] * 4 + [-1] * 4,
                 [prep[c1][j], prep[c2][j]], [1, -1]) for j in range(5)]
    out["prep_rotations"] = prep_folds(P90, N90)
    out["prep_rot_mirror"] = prep_folds(P90, MIR) + prep_folds(N90, MIR)
    return out


@nb.njit(cache=True, fastmath=True)
def _svm(K, y, n, C, a, G):
    """libsvm's SMO for C-SVC (second-order working set, tolerance 0.001) on a small kernel. Returns rho."""
    for i in range(n):
        a[i] = 0.0; G[i] = -1.0
    for _ in range(10000):
        gmax = -1e30; gmax2 = -1e30; i = -1
        for t in range(n):
            if (y[t] > 0 and a[t] < C) or (y[t] < 0 and a[t] > 0):
                v = -y[t] * G[t]
                if v >= gmax:
                    gmax = v; i = t
        j = -1; best = 1e30
        for t in range(n):
            if (y[t] > 0 and a[t] > 0) or (y[t] < 0 and a[t] < C):
                v = y[t] * G[t]
                if v >= gmax2:
                    gmax2 = v
                b = gmax + v
                if b > 0 and i >= 0:
                    q = K[i, i] + K[t, t] - 2 * K[i, t]
                    if q <= 0:
                        q = 1e-12
                    o = -b * b / q
                    if o <= best:
                        best = o; j = t
        if gmax + gmax2 < 1e-3 or j < 0:
            break
        q = K[i, i] + K[j, j] - 2 * K[i, j]
        if q <= 0:
            q = 1e-12
        ai, aj = a[i], a[j]
        s = (-y[i] * G[i] + y[j] * G[j]) / q            # step along y_i a_i up, y_j a_j down
        hi = C - ai if y[i] > 0 else ai
        hj = aj if y[j] > 0 else C - aj
        s = min(s, hi, hj)
        a[i] = ai + y[i] * s; a[j] = aj - y[j] * s
        if s == hi:
            a[i] = C if y[i] > 0 else 0.0
        if s == hj:
            a[j] = 0.0 if y[j] > 0 else C
        di = (a[i] - ai) * y[i]; dj = (a[j] - aj) * y[j]
        for t in range(n):
            G[t] += y[t] * (K[t, i] * di + K[t, j] * dj)
    ub = 1e30; lb = -1e30; sf = 0.0; nf = 0
    for t in range(n):
        v = y[t] * G[t]
        if a[t] >= C:
            if y[t] < 0:
                ub = min(ub, v)
            else:
                lb = max(lb, v)
        elif a[t] <= 0:
            if y[t] > 0:
                ub = min(ub, v)
            else:
                lb = max(lb, v)
        else:
            nf += 1; sf += v
    return sf / nf if nf else (ub + lb) / 2


@nb.njit(cache=True, fastmath=True)
def _kernel(B, nbr, nv, Z, K):
    """Linear kernel of the searchlight's betas, each voxel scaled to 0..1 over all betas of the analysis."""
    n = B.shape[0]
    for v in range(nv):
        c = nbr[v]; lo = B[0, c]; hi = lo
        for i in range(1, n):
            lo = min(lo, B[i, c]); hi = max(hi, B[i, c])
        s = np.float32(1.0) / (hi - lo) if hi > lo else np.float32(0.0)
        for i in range(n):
            Z[i, v] = (B[i, c] - lo) * s
    for i in range(n):
        for j in range(i + 1):
            t = np.float32(0.0)
            for v in range(nv):
                t += Z[i, v] * Z[j, v]
            K[i, j] = t; K[j, i] = t


@nb.njit(cache=True)
def _neighbours(index, x, y, z, off, nbr):
    nx, ny, nz = index.shape; m = 0
    for o in range(off.shape[0]):
        a, b, c = x + off[o, 0], y + off[o, 1], z + off[o, 2]
        if 0 <= a < nx and 0 <= b < ny and 0 <= c < nz and index[a, b, c] >= 0:
            nbr[m] = index[a, b, c]; m += 1
    return m


@nb.njit(cache=True)
def _searchlight(B, index, xyz, off, tr, ytr, ntr, te, yte, nte, group, out):
    """Accuracy of each group of splits at every centre. tr, te hold row numbers of B."""
    n = B.shape[0]; nbr = np.empty(off.shape[0], np.int64)
    Z = np.empty((n, off.shape[0]), np.float32); K = np.empty((n, n))
    k = np.empty((20, 20)); a = np.empty(20); G = np.empty(20)
    hit = np.empty(out.shape[1]); tot = np.empty(out.shape[1])
    for c in range(xyz.shape[0]):
        nv = _neighbours(index, xyz[c, 0], xyz[c, 1], xyz[c, 2], off, nbr)
        _kernel(B, nbr, nv, Z, K)
        hit[:] = 0; tot[:] = 0
        for s in range(tr.shape[0]):
            m = ntr[s]
            for i in range(m):
                for j in range(m):
                    k[i, j] = K[tr[s, i], tr[s, j]]
            rho = _svm(k, ytr[s], m, 1.0, a, G)
            for i in range(nte[s]):
                f = -rho
                for j in range(m):
                    f += a[j] * ytr[s, j] * K[te[s, i], tr[s, j]]
                hit[group[s]] += (f > 0) == (yte[s, i] > 0); tot[group[s]] += 1
        for g in range(out.shape[1]):
            out[c, g] = hit[g] / tot[g] - 0.5


@nb.njit(cache=True)
def _searchlight4(B, lab, fold, index, xyz, off, out):
    """Four-class accuracy minus 25%: one-against-one SVMs with voting, leaving one block out at a time."""
    n = B.shape[0]; nbr = np.empty(off.shape[0], np.int64)
    Z = np.empty((n, off.shape[0]), np.float32); K = np.empty((n, n))
    k = np.empty((20, 20)); a = np.empty(20); G = np.empty(20); y = np.empty(20)
    idx = np.empty(20, np.int64); votes = np.empty((n, 4))
    for c in range(xyz.shape[0]):
        nv = _neighbours(index, xyz[c, 0], xyz[c, 1], xyz[c, 2], off, nbr)
        _kernel(B, nbr, nv, Z, K)
        votes[:] = 0
        for f in range(5):
            for p in range(4):
                for q in range(p + 1, 4):
                    m = 0
                    for i in range(n):
                        if fold[i] != f and (lab[i] == p or lab[i] == q):
                            idx[m] = i; y[m] = 1.0 if lab[i] == p else -1.0; m += 1
                    for i in range(m):
                        for j in range(m):
                            k[i, j] = K[idx[i], idx[j]]
                    rho = _svm(k, y, m, 1.0, a, G)
                    for i in range(n):
                        if fold[i] == f:
                            d = -rho
                            for j in range(m):
                                d += a[j] * y[j] * K[i, idx[j]]
                            votes[i, p if d > 0 else q] += 1
        h = 0
        for i in range(n):
            b = 0
            for p in range(1, 4):
                if votes[i, p] > votes[i, b]:
                    b = p
            h += b == lab[i]
        out[c] = h / n - 0.25


SPHERE = np.array([(i, j, k) for i in range(-3, 4) for j in range(-3, 4) for k in range(-3, 4)
                   if i * i + j * j + k * k <= 9])       # D: radius of 3 voxels, 123 voxels


def _pack(splits, rows):
    w = max(max(len(s[0]), len(s[2])) for s in splits)
    tr, te = (np.zeros((len(splits), w), np.int64) for _ in range(2)); ya, yb = np.zeros((len(splits), w)), np.zeros((len(splits), w))
    for i, (a, la, b, lb) in enumerate(splits):
        tr[i, :len(a)] = [rows[j] for j in a]; ya[i, :len(a)] = la
        te[i, :len(b)] = [rows[j] for j in b]; yb[i, :len(b)] = lb
    return tr, ya, np.array([len(s[0]) for s in splits]), te, yb, np.array([len(s[2]) for s in splits])


def decode(betas, mask, era, prep, four=True):
    """All searchlight maps of a subject, in native space, accuracy minus chance, zero outside the mask.
    betas: (columns, x, y, z)."""
    xyz = np.argwhere(mask); index = -np.ones(mask.shape, np.int64); index[mask] = np.arange(len(xyz))
    B = betas[:, mask].astype(np.float32); des = designs(era, prep); maps = {}
    sets = [(["visual", "movement", "rot_mirror_cv", "rot_mirror_all"], era.ravel()),       # scaled over all 60 betas
            (["rotations_cv", "rotations_all"], era[:2].ravel()),                           # over the 40 rotation betas
            (["prep_rot_mirror"], prep.ravel()), (["prep_rotations"], prep[:2].ravel())]
    for names, cols in sets:
        cols = cols[cols >= 0]; rows = {c: i for i, c in enumerate(cols)}
        splits = [s for n in names for s in des[n]]
        group = np.array([g for g, n in enumerate(names) for _ in des[n]])
        out = np.empty((len(xyz), len(names)))
        _searchlight(B[cols], index, xyz, SPHERE, *_pack(splits, rows), group, out)
        for g, n in enumerate(names):
            maps[n] = np.zeros(mask.shape, np.float32); maps[n][mask] = out[:, g]
    for c, name in enumerate(CONTEXTS) if four else []:
        d, k = np.nonzero(era[c] >= 0); out = np.empty(len(xyz))
        _searchlight4(B[era[c][d, k]], d, k, index, xyz, SPHERE, out)
        maps["four_" + name] = np.zeros(mask.shape, np.float32); maps["four_" + name][mask] = out
    return maps


# --- P: normalisation ---------------------------------------------------------------------------------

GRID_SHAPE = (79, 95, 78)                                 # P: bounding box -78 -112 -70 to 78 76 85, 2 mm
GRID = np.array([[2, 0, 0, -78], [0, 2, 0, -112], [0, 0, 2, -70], [0, 0, 0, 1.]])


def grid_points():
    return np.stack(np.meshgrid(*map(np.arange, GRID_SHAPE), indexing="ij"), -1) @ GRID[:3, :3].T + GRID[:3, 3]


def on_grid(vol, A, order=0):
    """A volume in MNI space resampled to the analysis grid."""
    p = (grid_points() - A[:3, 3]) @ np.linalg.inv(A[:3, :3]).T
    return ndimage.map_coordinates(vol, np.moveaxis(p, -1, 0), order=order, mode="constant")


def _ants(a, A):
    import ants
    B = np.diag([-1, -1, 1, 1.]) @ A; h = np.linalg.norm(B[:3, :3], axis=0)
    return ants.from_numpy(np.asarray(a, np.float32), origin=list(B[:3, 3]), spacing=list(h), direction=B[:3, :3] / h)


def normalise(t1, At, mean, Ab, tpl, Atp, tpl_mask):
    """Where each point of the MNI grid lies in the functional image, in voxels: (3, x, y, z).
    DIFFERS: ANTs in place of SPM12's unified segmentation. Bias correction, affine and SyN registration of the
    head to the MNI152NLin6Asym T1 template (the space of the FSL atlases), the template's brain mask carried back,
    the same registration of the brain alone, and a rigid registration of the mean functional image to the T1
    image by mutual information, all at 2 mm."""
    import ants
    # fixed seed of the rigid and affine metrics, a standard choice; registration()'s own random_seed argument is
    # ignored by antspyx 0.6.3, and without this every run starts from the clock
    ants.config.set_ants_deterministic(on=True, seed_value=1)
    head = ants.resample_image(_ants(np.clip(t1, 0, np.percentile(t1, 99.7)), At), (2, 2, 2), False, 0)
    head = ants.n4_bias_field_correction(head, shrink_factor=4, convergence={"iters": [20, 20, 10], "tol": 1e-4})
    T, TM = _ants(tpl, Atp), _ants(tpl_mask, Atp)
    r = ants.registration(T, head, "SyN", reg_iterations=(40, 20, 0), syn_metric="mattes")
    bm = ants.apply_transforms(head, TM, r["invtransforms"], whichtoinvert=[True, False], interpolator="nearestNeighbor")
    brain = ants.mask_image(head, bm)
    r2 = ants.registration(ants.mask_image(T, TM), brain, "SyN", reg_iterations=(60, 40, 10), syn_metric="mattes")
    e = ants.registration(brain, _ants(mean, Ab), "Rigid", aff_metric="mattes")
    # coordinate images: LPS position in T1 space, pulled back to the grid by the template-to-T1 warp
    B = np.array([[4, 0, 0, -160], [0, 4, 0, -200], [0, 0, 4, -200], [0, 0, 0, 1.]])
    xyz = np.stack(np.meshgrid(*[np.arange(n) for n in (81, 101, 101)], indexing="ij"), -1) @ B[:3, :3].T + B[:3, 3]
    grid = _ants(np.zeros(GRID_SHAPE), GRID)
    p = np.stack([ants.apply_transforms(grid, _ants(xyz[..., d] * (-1 if d < 2 else 1), B), r2["fwdtransforms"]).numpy()
                  for d in range(3)], -1)
    tx = ants.read_transform(e["fwdtransforms"][0]); q = np.asarray(tx.parameters); c = np.asarray(tx.fixed_parameters)
    p = (p - c) @ q[:9].reshape(3, 3).T + c + q[9:12]                       # T1 to functional, LPS
    p = p * [-1, -1, 1]
    for f in {*r["fwdtransforms"], *r["invtransforms"], *r2["fwdtransforms"], *r2["invtransforms"], *e["fwdtransforms"]}:
        if os.path.exists(f):
            os.remove(f)
    m = tpl_mask > 0
    quality = np.corrcoef(r2["warpedmovout"].numpy()[m], tpl[m])[0, 1]
    vox = (p - Ab[:3, 3]) @ np.linalg.inv(Ab[:3, :3]).T
    return np.moveaxis(vox, -1, 0).astype(np.float32), quality


def warp(vol, coords, order=4):
    """P and D: 4th degree B-spline, as the code's normalise step; zero outside the image."""
    return ndimage.map_coordinates(np.asarray(vol, np.float32), coords, order=order, mode="constant").astype(np.float32)


def smooth8(v):
    return ndimage.gaussian_filter(v, 8 / 2.3548 / 2, mode="constant", truncate=3.5)


# --- one subject --------------------------------------------------------------------------------------

def process(s, outliers, url_bold, url_json, url_t1, url_events, template, icv, four=True):
    """Everything from the raw images of one subject to the maps in MNI space. outliers maps the name of an
    outlier-trial rule to a (15, 17) array; the first is the main one, and only it gets the context-switch variant of G1."""
    times = np.array(get(url_json).json()["SliceTiming"])
    ev = pd.read_csv(io.StringIO(get(url_events).text), sep="\t")
    bold, A = read_bold(url_bold); n = bold.shape[3]
    vox = np.linalg.norm(A[:3, :3], axis=0)
    T, params = realign(bold, A)
    mean = bold.mean(3); g0 = mean.mean()
    region = ndimage.binary_dilation(ndimage.binary_fill_holes(mean > g0 / 2), iterations=2)
    Y = reslice(bold, A, T, region); z = np.argwhere(region)[:, 2]
    like_first = np.array([[np.corrcoef(bold[..., 0][region], bold[..., t][region])[0, 1], np.corrcoef(Y[:, 0], Y[:, t])[0, 1]]
                           for t in range(n)])          # each volume against the first, before and after realignment
    del bold
    Y = slice_timing(Y, z, times)
    g = Y[mean[region] > g0 / 2].mean(0)
    bad, fd, zg = outlier_scans(g, params)
    conf = confounds(params, bad)
    Y *= np.float32(100 / g.mean()); gn = g * 100 / g.mean()
    vol = np.zeros(region.shape, np.float32); S = np.empty_like(Y); keep = np.ones(len(Y), bool)
    for t in range(n):                                  # P: 2 mm smoothing for decoding
        vol[region] = Y[:, t]; S[:, t] = _smooth(vol, 2, vox)[region]
        keep &= S[:, t] > 0.8 * gn[t]                   # code: mthresh 0.8, SPM's implicit first-level mask
    mask = np.zeros(region.shape, bool); mask[region] = keep
    mean3 = np.zeros(region.shape, np.float32); mean3[region] = Y.mean(1)
    t1, At = read_nifti(url_t1)
    coords, quality = normalise(t1, At, mean3, A, *template)
    wmean = warp(mean3, coords)
    res = {"subject": s, "params": params, "fd": fd, "bad": bad, "zg": zg, "quality": quality, "n": n,
           "mask_voxels": int(mask.sum()), "mean": wmean, "like_first": like_first, "mask1": (smooth8(wmean) > 80)[icv], "slice_times": times,
           "wmask": warp(mask, coords, 0) > 0.5, "maps": {}, "raw": {}, "con": {}, "rho": {}, "empty": {}}
    # lag check: fit of the task regressors with the events shifted in time, in the 5% of voxels it fits best at any lag
    idx = np.flatnonzero(keep)[::5]; y = S[idx] - S[idx].mean(1, keepdims=True)
    Q = np.linalg.qr(np.column_stack([cosines(n), conf, np.ones(n)]))[0].astype(np.float32); y = y - (y @ Q) @ Q.T
    res["lags"] = np.arange(-15, 15.1, 1.0); r2 = []
    for lag in res["lags"]:
        X = model_g1(ev.assign(onset=ev.onset + lag), np.zeros((15, 17), bool), n)[:, :6]
        q = np.linalg.qr(X - Q @ (Q.T @ X))[0].astype(np.float32)
        r2.append(((y @ q) ** 2).sum(1) / (y ** 2).sum(1))
    r2 = np.array(r2); best = r2.max(0); res["lag_r2"] = r2[:, best >= np.percentile(best, 95)].mean(1)
    for k, (rule, out) in enumerate(outliers.items()):
        for name, sw in ([("main", False), ("switch", True)] if k == 0 else [("main", False)]):
            X = model_g1(ev, out, n, sw)
            b, rho, nsel = fit_glm(Y, X, conf, keep, 6)
            for j, c in enumerate(CONTEXTS + ["preparation"]):
                vol[:] = 0; vol[region] = b[:, j]
                res["con"][rule, name, c] = smooth8(warp(vol, coords))[icv]
            res["rho"][rule, name] = rho
        X, era, prep = model_g2(ev, out, n)
        b, rho, nsel = fit_glm(S, X, conf, keep, X.shape[1])
        res["rho"][rule, "g2"] = rho; res["empty"][rule] = int((era < 0).sum())
        betas = np.zeros((X.shape[1], *region.shape), np.float32); betas[:, region] = b.T
        for name, m in decode(betas, mask, era, prep, four).items():
            w = warp(m, coords); res["maps"][rule, name] = smooth8(w)[icv]
            if name == "rot_mirror_cv" or name.startswith("four"):
                res["raw"][rule, name] = w[icv]
    return res


def _process(job):
    t = time.time(); s, kw = job
    r = process(s, **kw); r["seconds"] = time.time() - t
    return r


def process_all(files, outliers, tpl, icv, subjects=ANALYSED, workers=4):
    """process() for every subject, in parallel. outliers: {subject: {rule: array}}."""
    jobs = [(s, dict(outliers=outliers[s], url_bold=files.url[func_name(s, "bold.nii.gz")], url_json=files.url[func_name(s, "bold.json")],
                     url_t1=files.url[f"sub-{s:02d}/ses-02fmri/anat/sub-{s:02d}_ses-02fmri_T1w.nii.gz"],
                     url_events=files.url[func_name(s, "events.tsv")], template=tpl, icv=icv)) for s in subjects]
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        return {r["subject"]: r for r in ex.map(_process, jobs)}


# --- T: group tests -----------------------------------------------------------------------------------

@nb.njit(cache=True)
def _order(v):
    """Indices of v (positive float32) in descending order, by radix sort."""
    n = len(v); k = np.empty(n, np.uint32); b = v.view(np.uint32)
    for i in range(n):
        k[i] = ~b[i]
    a = np.arange(n).astype(np.int32); c = np.empty(n, np.int32)
    for sh in (0, 11, 22):
        cnt = np.zeros(2049, np.int64)
        for i in range(n):
            cnt[((k[a[i]] >> np.uint32(sh)) & np.uint32(2047)) + 1] += 1
        for i in range(2048):
            cnt[i + 1] += cnt[i]
        for i in range(n):
            q = (k[a[i]] >> np.uint32(sh)) & np.uint32(2047)
            c[cnt[q]] = a[i]; cnt[q] += 1
        a, c = c, a
    return a


@nb.njit(cache=True)
def tfce(t, nbr, E=0.5, H=2.0):
    """Threshold-free cluster enhancement of the positive part of t (Smith and Nichols 2009; E = 0.5, H = 2
    unless given), integrated exactly over height. nbr: (voxels, k) neighbours within the mask, -1 for none.
    Voxels join from the highest down; each cluster is a tree, and node = (sum added to the cluster since the
    voxel's branch joined, power H + 1 of the height down to which it is counted)."""
    n = len(t); out = np.zeros(n, np.float32); pos = np.flatnonzero(t > 0).astype(np.int32)
    o = _order(t[pos].astype(np.float32)); half = E == 0.5; cube = H == 2.0
    parent = -np.ones(n, np.int32); size = np.ones(n, np.int32); node = np.zeros((n, 2))
    for q in range(len(o)):
        v = pos[o[q]]; h = float(t[v]) ** 3 if cube else float(t[v]) ** (H + 1)
        parent[v] = v; node[v, 1] = h; r = v
        for d in range(nbr.shape[1]):
            u = nbr[v, d]
            if u < 0:
                continue
            p = parent[u]
            if p < 0 or p == r:                                    # not reached yet, or already joined
                continue
            while True:
                p = parent[u]
                if p == u:
                    break
                g = parent[p]
                if g == p:
                    u = p
                    break
                node[u, 0] += node[p, 0]; parent[u] = g; u = g     # path halving
            if u == r:
                continue
            su, sr = size[u], size[r]
            node[u, 0] += (np.sqrt(su) if half else su ** E) * (node[u, 1] - h); node[u, 1] = h      # bring the older cluster down to h
            if su < sr:
                u, r = r, u
            parent[r] = u; node[r, 0] -= node[u, 0]; size[u] = su + sr; r = u
    for v in pos:
        if parent[v] == v:
            node[v, 0] += (np.sqrt(size[v]) if half else size[v] ** E) * node[v, 1]
    for v in pos:
        u = v; a = node[v, 0]
        while parent[u] != u:
            u = parent[u]; a += node[u, 0]
        out[v] = a / (H + 1)
    return out


def neighbours(mask, faces=True):
    """Neighbours of every voxel of mask: the 6 that share a face, the default of FSL's randomise for volumes, or
    all 26."""
    ix = -np.ones(np.array(mask.shape) + 2, np.int32); q = np.argwhere(mask) + 1; ix[tuple(q.T)] = np.arange(len(q))
    steps = [d for d in np.ndindex(3, 3, 3) if (np.abs(np.array(d) - 1).sum() == 1 if faces else d != (1, 1, 1))]
    steps = np.array(steps) - 1
    return np.stack([ix[tuple((q + d).T)] for d in steps], 1)


class Model:
    """A one-sided t-test of one regressor x beside the covariates Z (possibly none), at every voxel.
    how: "flip" for a test of the constant (sign flips), "freedman-lane" or "draper-stoneman" for a regressor.
    variance: None, or (mask, sigma in mm) to smooth the residual variance within the mask before t is formed (a pseudo-t)."""

    def __init__(self, Y, x, Z=None, how="flip", sign=1, variance=None):
        n = len(x); x = np.asarray(x, float); Z = np.zeros((n, 0)) if Z is None else np.asarray(Z, float).reshape(n, -1)
        self.Q = np.linalg.qr(Z)[0] if Z.shape[1] else Z
        self.x, self.n, self.how, self.sign = x, n, how, sign
        self.df = n - 1 - Z.shape[1]
        R = np.eye(n) - self.Q @ self.Q.T
        self.R = R; self.Y = (R @ Y).astype(np.float32)               # residuals of the model without x
        self.ss = (self.Y ** 2).sum(0)
        self.variance = variance
        if variance is not None:
            self.weight = self._smooth(np.ones(Y.shape[1], np.float32))

    def _smooth(self, v):
        m, sigma = self.variance; o = np.zeros(m.shape, np.float32); o[m] = v
        return ndimage.gaussian_filter(o, sigma / 2, mode="constant", truncate=3)[m]          # 2 mm voxels

    def t(self, rng=None):
        Y, n = self.Y, self.n; x = self.x; Q = self.Q; lost = 0.0
        if rng is not None and self.how == "draper-stoneman":
            x = x[rng.permutation(n)]
        x = self.R @ x; x = x / np.linalg.norm(x)
        if rng is not None and self.how != "draper-stoneman":          # x'PY = (P'x)'Y
            if self.how == "flip":
                f = rng.integers(0, 2, n) * 2 - 1; x = f * x; Q = f[:, None] * Q
            else:
                p = np.argsort(rng.permutation(n)); x = x[p]; Q = Q[p]
            if Q.shape[1]:
                lost = ((Q.T.astype(np.float32) @ Y) ** 2).sum(0)
        b = x.astype(np.float32) @ Y
        rss = self.ss - lost - b * b
        if self.variance is not None:
            rss = self._smooth(rss) / self.weight
        return self.sign * b * np.sqrt(self.df / np.maximum(rss, 1e-20)).astype(np.float32)


def tfce_test(model, nbr, seed, n_perm=5000, E=0.5, H=2.0):
    """T: familywise p of every voxel from the maximum TFCE over permutations, and its uncorrected permutation p."""
    t = model.t(); obs = tfce(t, nbr, E, H); rng = np.random.default_rng(seed)
    top = np.empty(n_perm); count = np.zeros(len(obs), np.int32)
    for i in range(n_perm):
        e = tfce(model.t(rng), nbr, E, H); top[i] = e.max(); count += e >= obs * (1 - 1e-6)
    return {"t": t, "obs": obs, "top": top, "count": count, **p_values(obs, top, count)}


def p_values(obs, top, count):
    """Familywise p and Benjamini-Hochberg q from the permutations' maxima and each voxel's count of exceedances."""
    n = len(top); above = n - np.searchsorted(np.sort(top), obs * (1 - 1e-6), side="left")
    return {"fwe": ((1 + above) / (n + 1)).astype(np.float32), "q": fdr_bh((1 + count) / (n + 1)).astype(np.float32)}


def pool(tests):
    """One test from several runs of the same model under different seeds, all their permutations taken together."""
    obs = tests[0]["obs"]; top = np.concatenate([r["top"] for r in tests]); count = np.sum([r["count"] for r in tests], 0)
    return {"t": tests[0]["t"], "obs": obs, "top": top, "count": count, **p_values(obs, top, count)}


def _test(job):
    key, model, nbr, seed, n_perm, *power = job
    return key, tfce_test(model, nbr, seed, n_perm, *power)


def test_all(jobs, workers=4):
    """jobs: (key, Model, neighbours, seed, permutations[, E, H]). Runs them in parallel."""
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        return dict(ex.map(_test, jobs))


def fdr_bh(p):
    """Benjamini-Hochberg q values."""
    o = np.argsort(p); q = p[o] * len(p) / np.arange(1, len(p) + 1)
    r = np.empty(len(p)); r[o] = np.minimum(np.minimum.accumulate(q[::-1])[::-1], 1)
    return r


def cluster_rft(Y, x, Z, mask, p_voxel=0.001):
    """SPM12's cluster-level inference for a one-sided t-test: clusters (18-neighbour) at p_voxel uncorrected, and
    their familywise p by random-field theory (spm_est_smoothness, spm_resels_vol, spm_P_RF). Returns the t map,
    the map of voxels in clusters with pFWE < 0.05, and a table of clusters."""
    X = np.column_stack([x] + ([] if Z is None else [Z])); n = len(X); df = n - X.shape[1]
    P = np.linalg.pinv(X); b = P @ Y; e = Y - X @ b; rss = (e ** 2).sum(0)
    t = b[0] / np.sqrt(np.maximum(rss, 1e-20) / df * (P @ P.T)[0, 0])
    u = np.zeros((n, *mask.shape), np.float32); u[:, mask] = e / np.sqrt(np.maximum(rss, 1e-20))
    G, ok = [], mask.copy()
    for d in range(3):
        m2 = np.roll(mask, -1, d); ok &= m2; G.append(np.roll(u, -1, d + 1) - u)
    L = np.array([[(G[i][:, ok] * G[j][:, ok]).sum(0) for j in range(3)] for i in range(3)])
    rpv = np.sqrt(np.clip(np.linalg.det(np.moveaxis(L, -1, 0)), 0, None) / (4 * np.log(2)) ** 3).mean()
    fw = np.sqrt(4 * np.log(2) / np.array([L[i, i].mean() for i in range(3)])); fw *= (1 / (rpv * fw.prod())) ** (1 / 3)
    m = mask; c = lambda *ax: int(np.logical_and.reduce([np.roll(m, [-a for a in s], (0, 1, 2)) for s in ax]).sum())
    O = (0, 0, 0); ex, ey, ez = (1, 0, 0), (0, 1, 0), (0, 0, 1); xy, xz, yz, al = (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)
    p0 = int(m.sum()); Ex, Ey, Ez = c(O, ex), c(O, ey), c(O, ez)
    Fxy, Fxz, Fyz = c(O, ex, ey, xy), c(O, ex, ez, xz), c(O, ey, ez, yz); C = c(O, ex, ey, ez, xy, xz, yz, al)
    rx, ry, rz = 1 / fw
    R = np.array([p0 - (Ex + Ey + Ez) + (Fxy + Fxz + Fyz) - C,
                  (Ex - Fxy - Fxz + C) * rx + (Ey - Fxy - Fyz + C) * ry + (Ez - Fxz - Fyz + C) * rz,
                  (Fxy - C) * rx * ry + (Fxz - C) * rx * rz + (Fyz - C) * ry * rz, C * rx * ry * rz])
    h = stats.t.isf(p_voxel, df); a = 4 * np.log(2); k = (1 + h * h / df) ** ((1 - df) / 2)
    ec = np.array([p_voxel, a ** .5 / (2 * np.pi) * k,
                   a / (2 * np.pi) ** 1.5 * np.exp(special.gammaln((df + 1) / 2) - special.gammaln(df / 2)) / np.sqrt(df / 2) * h * k,
                   a ** 1.5 / (2 * np.pi) ** 2 * k * ((df - 1) * h * h / df - 1)])
    em = R * ec; beta = (special.gamma(2.5) / (ec[0] * R[3] / em[3])) ** (2 / 3)
    T = np.zeros(mask.shape, np.float32); T[mask] = t
    lab, nc = ndimage.label(T > h, ndimage.generate_binary_structure(3, 2)); size = np.bincount(lab.ravel())[1:]
    p = 1 - np.exp(-em.sum() * np.exp(-beta * (size * rpv) ** (2 / 3)))
    sig = np.isin(lab, np.flatnonzero(p < 0.05) + 1)
    return T, sig, pd.DataFrame({"voxels": size, "p_fwe": p}).sort_values("voxels", ascending=False), fw * 2


# --- R: regions ---------------------------------------------------------------------------------------

def template():
    """The MNI152NLin6Asym T1 template and brain mask at 2 mm (TemplateFlow), with the versions read."""
    out = []
    for k in ("T1w.nii.gz", "desc-brain_mask.nii.gz"):
        r = get(TEMPLATEFLOW + k); TEMPLATE_VERSIONS[k] = r.headers.get("x-amz-version-id")
        im = nib.Nifti1Image.from_bytes(zlib.decompress(r.content, 31)); out.append((np.asarray(im.dataobj), im.affine))
    return out[0][0], out[0][1], out[1][0]


def icv_mask():
    """T: SPM12's intracranial mask, the explicit mask of the code's group models."""
    return on_grid(*read_nifti(SPM + "tpm/mask_ICV.nii")) > 0


def _analyze(stem):
    """An Analyze image pair (.hdr, .img)."""
    fm = nib.Spm99AnalyzeImage.make_file_map({"header": io.BytesIO(get(stem + ".hdr").content), "image": io.BytesIO(get(stem + ".img").content)})
    im = nib.Spm99AnalyzeImage.from_file_map(fm); return np.asarray(im.dataobj), im.affine


def regions():
    """R: {atlas: {region: mask on the grid}}. "HO" is reading (a), CONN's atlas (Harvard-Oxford maximum
    probability maps with the AAL cerebellum); "AAL" is reading (b), with "HO" serving for the regions AAL lacks."""
    names = get(CONN + "rois/atlas.txt").text.strip().splitlines(); v = on_grid(*read_nifti(CONN + "rois/atlas.nii"))
    a_names = get(CONN + "utils/otherrois/aal.txt").text.strip().splitlines(); w = on_grid(*read_nifti(CONN + "utils/otherrois/aal.nii"))
    def pick(vol, labels, *keys):
        i = [k + 1 for k, l in enumerate(labels) if any(q.lower() in l.lower() for q in keys)]
        assert i, keys
        return np.isin(vol, i)
    h = lambda *k: pick(v, names, *k); a = lambda *k: pick(w, a_names, *k)
    HO = {"OP": h("Occipital Pole"), "LOC": h("Lateral Occipital Cortex"), "S1": h("Postcentral"), "M1": h("Precentral"),
          "SMA": h("Juxtapositional"), "SPL": h("Superior Parietal"), "SMG": h("Supramarginal"),
          "PPA": h("Superior Parietal", "Supramarginal", "Angular Gyrus", "Precuneous"), "precuneus": h("Precuneous"),
          "ACC": h("Cingulate Gyrus, anterior"), "SFG": h("Superior Frontal Gyrus"), "DLPFC": h("Middle Frontal Gyrus"),
          "IFG": h("Inferior Frontal Gyrus"), "MTG": h("Middle Temporal Gyrus"),
          "temporal": h("Superior Temporal Gyrus", "Middle Temporal Gyrus", "Inferior Temporal Gyrus"), "TP": h("Temporal Pole"),
          "BG": h("Caudate", "Putamen", "Pallidum"), "thalamus": h("Thalamus"), "hippocampus": h("Hippocampus"),
          "cerebellum": h("Cerebelum", "Vermis"), "FP": h("Frontal Pole")}
    HO["PM"] = HO["M1"]
    A = {**HO, "S1": a("Postcentral"), "M1": a("Precentral"), "PM": a("Precentral"), "SMA": a("Supp Motor"), "SPL": a("Parietal Sup"),
         "SMG": a("SupraMarginal"), "PPA": a("Parietal Sup", "Parietal Inf", "SupraMarginal", "Angular", "Precuneus"),
         "precuneus": a("Precuneus"), "ACC": a("Cingulum Ant"), "SFG": a("Frontal Sup L", "Frontal Sup R"),
         "DLPFC": a("Frontal Mid L", "Frontal Mid R"), "IFG": a("Frontal Inf Oper", "Frontal Inf Tri"),
         "MTG": a("Temporal Mid"), "temporal": a("Temporal Sup", "Temporal Mid", "Temporal Inf"), "TP": a("Temporal Pol"),
         "BG": a("Caudate", "Putamen", "Pallidum"), "thalamus": a("Thalamus"), "hippocampus": a("Hippocampus L", "Hippocampus R") & ~a("ParaHippocampal"),
         "cerebellum": a("Cerebelum", "Vermis")}
    ju = on_grid(*read_nifti(FSL + "Juelich/Juelich-maxprob-thr25-2mm.nii.gz")); x = grid_points()[..., 0]
    extra = {"PM_BA6": np.isin(ju, [91, 92]) & ~HO["SMA"] & (np.abs(x) > 10),         # labels 90 and 91, stored plus one
             "occipital": h("Occipital Pole", "Lateral Occipital", "Intracalcarine", "Cuneal", "Lingual", "Occipital Fusiform", "Supracalcarine"),
             "frontal": h("Frontal Pole", "Superior Frontal", "Middle Frontal", "Inferior Frontal", "Precentral", "Frontal Medial",
                          "Juxtapositional", "Subcallosal", "Paracingulate", "Frontal Orbital", "Frontal Operculum"),
             "labelled": v > 0}
    return {"HO": HO, "AAL": A}, extra, v, names
