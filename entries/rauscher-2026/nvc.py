"""Loading and measures for Rauscher et al. (2026) on dandiset 001543.

Streams the NWB files of DANDI:001543 at a pinned version and reduces each
imaging series to 2x2-binned float32 frames as it loads. The models follow the
paper's Methods and its code (NIL-NeuroScience/Neuromodulation, commit d7e38e8);
each parameter says where it comes from:

- [C] the claims file's criterion or its opening comment (letters P, M, F, S, W,
  N, R, H there);
- [M] a passage of the paper's Methods, named where it is used;
- [code] the paper's code at d7e38e8, file named;
- [A] an assumption of this attempt (said what and why);
- [S] a standard choice for a detail that cannot change a result.
"""
import json
import threading
import time
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import remfile
import requests
from scipy import optimize, signal
from scipy import fft as sfft
from scipy.fft import next_fast_len as fft_len

DANDISET = "001543"
VERSION = "0.260130.1715"
API = "https://api.dandiarchive.org/api"
FS = 10.0  # Hz, the files' rate and the Methods' 10 Hz

# The 12 masks are stored in this order; the paper's Methods ("Alignment with the
# Allen Mouse Brain Atlas") list them in this order, and the code (MAIN.m) takes
# masks 4 and 5 as SSp-tr and SSp-ll. The files' own `region` labels differ
# (see the notebook's finding-region-labels cell).
REGIONS = ["MOp", "MOs", "SSp-bfd", "SSp-tr", "SSp-ll", "SSp-ul", "SSp-un",
           "VISpm", "VISrl", "VISam", "VISa", "VISp"]
BIN = 2  # [A] spatial binning applied while streaming (memory); the paper evaluates at full resolution,
# which in two runs gives performance 0.002 to 0.008 lower (runs notebook, check-binning)


def list_assets():
    """All assets of the pinned version, with their DANDI metadata path and id."""
    out, url = [], f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    while url:
        d = requests.get(url, timeout=60).json()
        out += d["results"]
        url = d["next"]
    return out


def s3_url(asset_id):
    r = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60)
    return r.url


def open_nwb(asset_id):
    url = s3_url(asset_id)
    return url, h5py.File(remfile.File(url), "r")


_local = threading.local()


def _session():
    if not hasattr(_local, "s"):
        _local.s = requests.Session()
    return _local.s


def _get(url, start, stop):
    for k in range(6):
        try:
            r = _session().get(url, headers={"Range": f"bytes={start}-{stop - 1}"}, timeout=120)
            if r.status_code in (200, 206) and len(r.content) == stop - start:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(2 * (k + 1))
    raise IOError(f"range read failed: {url} {start}-{stop}")


def read_series(url, f, name, scale, b=BIN, block=25, threads=16, keep=None):
    """Stream an uncompressed contiguous (T, H, W) float64 series, binned b x b.

    NaN is set to 0 before binning, as f_extractNWB.m does; `scale` is the
    code's factor (100 for dF/F to percent, 1e6 for Hb, f_extractNWB.m). With
    `keep`, a full-resolution (H, W) boolean image, also returns the unbinned
    values of those pixels, (T, keep.sum()).
    """
    ds = f[name]
    assert ds.chunks is None and ds.compression is None and ds.dtype == np.float64
    T, H, W = ds.shape
    off = ds.id.get_offset()
    fr = H * W * 8
    h, w = H // b, W // b
    out = np.empty((T, h, w), np.float32)
    full = None if keep is None else np.empty((T, int(keep.sum())), np.float32)

    def job(t0):
        n = min(block, T - t0)
        a = np.frombuffer(_get(url, off + t0 * fr, off + (t0 + n) * fr), "<f8").reshape(n, H, W)
        a = np.nan_to_num(a, nan=0.0)
        if full is not None:
            full[t0:t0 + n] = (a[:, keep] * scale).astype(np.float32)
        a = a[:, :h * b, :w * b]
        out[t0:t0 + n] = (a.reshape(n, h, b, w, b).mean((2, 4)) * scale).astype(np.float32)

    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(job, range(0, T, block)))
    return out if keep is None else (out, full)


def bin_mask(m, b=BIN):
    """Bin a full-resolution 0/1 (or 1/NaN) mask: a bin belongs when half its pixels do."""
    m = np.nan_to_num(np.asarray(m, float), nan=0.0)
    H, W = m.shape
    h, w = H // b, W // b
    return m[:h * b, :w * b].reshape(h, b, w, b).mean((1, 3)) >= 0.5


def load_masks(f):
    seg = f["processing/ophys/ImageSegmentation"]
    brain = bin_mask(seg["brain_mask/image_mask"][0])
    vessel_free = bin_mask(seg["vessel_mask/image_mask"][0])  # 1 off the vessels, NaN on them
    allen = np.stack([bin_mask(m) for m in seg["allen_masks/image_mask"][:]])
    return dict(brain=brain, novessel=vessel_free & brain, allen=allen,
                labels=[x.decode() for x in seg["allen_masks/region"][:]])


def hemisphere_split(masks):
    """Column dividing the two hemispheres (the gap between the two groups of Allen
    masks), or None when the masks form one group (one hemisphere).

    [A] The standard FOV of the Methods is the right hemisphere after registration
    to the Allen atlas, which the files do not hold. The right hemisphere is taken
    to be the right side of the image: the code keeps columns 301 onwards of its
    registered frame as the right hemisphere (MAIN_plotFigures.m), and in the
    single-sided mice the medial masks lie on the side that Supplementary Table 1's
    hemisphere implies for an unmirrored dorsal view (notebook, orientation check).
    """
    cols = masks["allen"].any(0).any(0)
    idx = np.nonzero(cols)[0]
    gaps = np.nonzero(np.diff(idx) > 1)[0]
    if len(gaps) == 0:
        return None
    g = gaps[np.argmax(np.diff(idx)[gaps])]
    return (idx[g] + idx[g + 1]) / 2.0


def std_fov(masks):
    """[A] The standard FOV read as the 12 Allen masks in the right hemisphere,
    or in the only hemisphere a run holds (the Methods mirror left-only subjects)."""
    a = masks["allen"].copy()
    mid = hemisphere_split(masks)
    W = a.shape[2]
    side = "single"
    if mid is not None:
        a[:, :, : int(np.floor(mid)) + 1] = False
        side = "right"
    return a.any(0) & masks["brain"], a & masks["brain"][None], side


# ----------------------------------------------------------------------------
# Signal processing


def lowpass(x, fc=0.5, axis=0):
    """[M] 6th-order Butterworth applied forward and backward (Methods, Global IRF
    and SSp IRF model; f_bpf.m: butter(6) and filtfilt)."""
    b, a = signal.butter(6, fc / (FS / 2))
    if x.ndim == 2 and axis == 0 and x.shape[1] > 2000:
        out = np.empty(x.shape, np.float32)

        def job(j):
            out[:, j:j + 2000] = signal.filtfilt(b, a, x[:, j:j + 2000], axis=0)

        with ThreadPoolExecutor(4) as ex:
            list(ex.map(job, range(0, x.shape[1], 2000)))
        return out
    return signal.filtfilt(b, a, x, axis=axis).astype(np.float32)


def bandpass(x, lo, hi, axis=0):
    """[code] f_bpf.m for a band [lo, hi]: x minus its low-pass at lo, then low-passed at hi."""
    high = x - lowpass(x, lo, axis)
    return lowpass(high, hi, axis)


def norm(x):
    """[M] each pixel divided by its standard deviation in time."""
    return (x / x.std(0, ddof=1, keepdims=True)).astype(np.float32)


def corr_cols(a, b):
    """Pearson r per column (f_corr.m)."""
    a = a - a.mean(0)
    b = b - b.mean(0)
    return (a * b).sum(0) / np.sqrt((a * a).sum(0) * (b * b).sum(0))


def block_bin(X, pix, k, sub=None):
    """Average (T, P) columns (the pixels of the image mask `pix`) over k x k blocks,
    keeping blocks fully inside `sub` (default `pix`), as f_downsample.m does (a
    block touching a NaN of the mask is NaN)."""
    h, w = pix.shape
    T = X.shape[0]
    sub = pix if sub is None else (sub & pix)
    img = np.full((h, w), -1, int)
    img[pix] = np.arange(pix.sum())
    img[~sub] = -1
    hb, wb = h // k, w // k
    blocks = img[: hb * k, : wb * k].reshape(hb, k, wb, k).transpose(0, 2, 1, 3).reshape(hb * wb, k * k)
    keep = (blocks >= 0).all(1)
    blocks = blocks[keep]
    out = np.empty((T, len(blocks)), np.float32)
    for j in range(0, len(blocks), 512):
        out[:, j:j + 512] = X[:, blocks[j:j + 512]].mean(2)
    return out


def conv_win(X, h, w0):
    """out(t) = sum_m h[m] X(t - w0 - m), X zero outside the run (f_3Dconvolve.m with
    the kernel window [w0, w0 + len(h) - 1] in samples)."""
    T = X.shape[0]
    n = fft_len(T + len(h))
    y = sfft.irfft(sfft.rfft(X, n, axis=0, workers=-1) * sfft.rfft(np.asarray(h, float), n)[:, None], n, axis=0, workers=-1)
    return y[-w0: -w0 + T].astype(np.float32)


def shift_cols(X, s):
    """Z(t) = X(t + s), zero beyond the run; used to turn a window [w0, w1] into a causal one."""
    Z = np.zeros_like(X)
    if s > 0:
        Z[:-s] = X[s:]
    else:
        Z[:] = X
    return Z


def gram(X, Y, K, summed=True):
    """Exact normal equations of the causal convolution model Y(t) = sum_k h[k] X(t-k),
    k = 0..K-1, over columns: G = X_lag' X_lag, c = X_lag' Y, yy = Y'Y (summed over
    columns, or per column when summed=False)."""
    T, P = X.shape
    n = fft_len(T + K)
    FX = sfft.rfft(X, n, axis=0, workers=-1)
    FY = sfft.rfft(Y, n, axis=0, workers=-1)
    if summed:
        ac = sfft.irfft((FX * FX.conj()).real.sum(1), n)[:K]
        cc = sfft.irfft((FY * FX.conj()).sum(1), n)[:K]
        yy = float((Y.astype(np.float64) ** 2).sum())
        tail = X[T - K:].astype(np.float64)
        G = np.empty((K, K))
        for d in range(K):
            prod = (tail[d:] * tail[: K - d]).sum(1)
            cs = np.concatenate([[0.0], np.cumsum(prod)])
            for j in range(d, K):
                G[j - d, j] = G[j, j - d] = ac[d] - (cs[K - d] - cs[K - j])
        return G, cc, yy
    ac = sfft.irfft(FX * FX.conj(), n, axis=0)[:K].real.T  # (P, K)
    cc = sfft.irfft(FY * FX.conj(), n, axis=0)[:K].T
    yy = (Y.astype(np.float64) ** 2).sum(0)
    tail = X[T - K:].astype(np.float64)
    G = np.empty((P, K, K))
    for d in range(K):
        prod = tail[d:] * tail[: K - d]  # (K-d, P)
        cs = np.concatenate([np.zeros((1, P)), np.cumsum(prod, 0)])
        for j in range(d, K):
            G[:, j - d, j] = G[:, j, j - d] = ac[:, d] - (cs[K - d] - cs[K - j])
    return G, cc, yy


def alpha(t0, tau, w0, K):
    """[M] Eq. 2, 5, 6 alpha function ((t - t0)/tau)^3 exp(-(t - t0)/tau), zero before
    t0, on the kernel samples w0..w0+K-1 (f_alpha_IRF in f_1xIRF.m; time in samples)."""
    tr = np.arange(w0, w0 + K) - t0
    out = np.where(tr >= 0, (np.clip(tr, 0, None) / tau) ** 3 * np.exp(-np.clip(tr, 0, None) / tau), 0.0)
    return out


def delta(t, w0, K):
    """[M] Eq. 3 delta kernel at a fractional lag t, split between the two
    neighbouring samples (f_LR_IRF in f_LR_varWeights.m)."""
    h = np.zeros(K)
    lo = int(np.floor(t))
    fr = t - lo
    if 0 <= lo - w0 < K:
        h[lo - w0] += 1 - fr
    if fr > 0 and 0 <= lo + 1 - w0 < K:
        h[lo + 1 - w0] += fr
    return h


def _multistart(fun, starts, bounds):
    """Bounded local search (L-BFGS-B, then Nelder-Mead on the cost with any point
    outside the bounds, or any non-finite cost, set to 10) from each start; the
    best end point is kept."""
    lo = np.array([b[0] for b in bounds], float)
    hi = np.array([b[1] for b in bounds], float)

    def safe(p):
        p = np.asarray(p, float)
        if np.any(p < lo) or np.any(p > hi):
            return 10.0
        v = fun(p)
        return float(v) if np.isfinite(v) else 10.0

    best = None
    for s in starts:
        r = optimize.minimize(safe, np.clip(s, lo, hi), method="L-BFGS-B", bounds=bounds)
        r2 = optimize.minimize(safe, r.x, method="Nelder-Mead",
                               options=dict(xatol=1e-3, fatol=1e-9, maxiter=500))
        for x in (r.x, r2.x):
            v = safe(x)
            if best is None or v < best[1]:
                best = (np.clip(x, lo, hi), v)
    return best


# ----------------------------------------------------------------------------
# Models


CODE_STARTS = dict(irf=(1, 5, 5.3), lr=(9, 1), dbl=(1, -10, 5, 5.3))  # [code] f_1xIRF.m, f_1xIRF_varWeights.m,
# f_LR_varWeights.m, f_2alphaDeconvolve.m default initialParam(s), in samples
MORE_STARTS = [(0, 10, 30), (5, 15, 40), (0, 20, 8), (10, 8, 25)]


def fit_global_irf(G, c, yy, multistart=True):
    """[M] Global IRF (Eq. 2), fitted by least squares on the sum over pixels (MSE),
    kernel 0 to 10 s (101 samples, f_1xIRF.m win = [0, 100]). A and B are solved
    exactly for each timing (t0, tauD, tauC); the timing is searched by a bounded
    local search from the code's start (1, 5, 5.3 samples; f_1xIRF.m runs fmincon
    from it) and [A] four more starts, keeping the best fit, as the Methods ask for
    the least-squares fit and a local search from one start can stop short of it (a
    Variant fit worse than the Global fit it contains shows that it did);
    multistart=False gives the code-start-only variant. Bounds as f_1xIRF.m (t0,
    tau in [0, 100] and [0.01, 100] samples)."""
    K = len(c)

    def solve(p):
        D = alpha(p[0], p[1], 0, K)
        C = alpha(p[0], p[2], 0, K)
        Z = np.stack([D, C])
        M = Z @ G @ Z.T
        v = Z @ c
        if not np.all(np.isfinite(M)):
            return None, np.inf
        det = M[0, 0] * M[1, 1] - M[0, 1] ** 2
        if det <= 1e-8 * M[0, 0] * M[1, 1]:  # the two alpha functions (nearly) coincide: one regressor
            s = (v[0] + v[1]) / (M[0, 0] + 2 * M[0, 1] + M[1, 1])
            return np.array([s, s]), yy - s * (v[0] + v[1])
        ab = np.linalg.solve(M, v)
        return ab, yy - v @ ab

    fun = lambda p: solve(p)[1] / yy
    starts = [CODE_STARTS["irf"]] + (MORE_STARTS if multistart else [])
    x, v = _multistart(fun, starts, [(0, 100), (0.01, 100), (0.01, 100)])
    ab, _ = solve(x)
    irf = ab[0] * alpha(x[0], x[1], 0, K) + ab[1] * alpha(x[0], x[2], 0, K)
    return dict(t0=x[0], tauD=x[1], tauC=x[2], A=ab[0], B=ab[1], irf=irf, cost=v)


def fit_variant_irf(Gp, cp, yyp, multistart=True):
    """[M] Variant IRF: timing (t0, tauD, tauC) shared, weights A and B per 32 x 32 bin
    (Methods, Variant IRF Model; f_1xIRF_varWeights.m), least squares summed over bins;
    started as fit_global_irf."""
    K = cp.shape[1]

    def cost(p):
        D = alpha(p[0], p[1], 0, K)
        C = alpha(p[0], p[2], 0, K)
        Z = np.stack([D, C])
        M = np.einsum("ik,pkl,jl->pij", Z, Gp, Z)
        v = cp @ Z.T
        det = M[:, 0, 0] * M[:, 1, 1] - M[:, 0, 1] ** 2
        ok = det > 1e-8 * M[:, 0, 0] * M[:, 1, 1]
        q2 = (M[:, 1, 1] * v[:, 0] ** 2 - 2 * M[:, 0, 1] * v[:, 0] * v[:, 1] + M[:, 0, 0] * v[:, 1] ** 2) / np.where(ok, det, 1)
        # where the two alpha functions (nearly) coincide, the fit has one regressor
        q1 = (v[:, 0] + v[:, 1]) ** 2 / (M[:, 0, 0] + 2 * M[:, 0, 1] + M[:, 1, 1])
        q = np.where(ok, q2, q1)
        if not np.all(np.isfinite(q)):
            return np.inf
        return (yyp.sum() - q.sum()) / yyp.sum()

    starts = [CODE_STARTS["irf"]] + (MORE_STARTS if multistart else [])
    x, v = _multistart(cost, starts, [(0, 100), (0.01, 100), (0.01, 100)])
    return dict(t0=x[0], tauD=x[1], tauC=x[2], cost=v)


def pixel_regress(Y, regs):
    """[M] Per-pixel least squares without intercept (MATLAB backslash, f_hemRegress.m).
    Y (T, P); regs list of (T, P). Returns weights (P, n) and prediction (T, P)."""
    n = len(regs)
    M = np.empty((Y.shape[1], n, n))
    v = np.empty((Y.shape[1], n))
    for i in range(n):
        v[:, i] = (regs[i] * Y).sum(0, dtype=np.float64)
        for j in range(i, n):
            M[:, i, j] = M[:, j, i] = (regs[i] * regs[j]).sum(0, dtype=np.float64)
    w = np.linalg.solve(M + 1e-12 * np.eye(n), v[..., None])[..., 0]
    pred = sum(regs[i] * w[:, i].astype(np.float32) for i in range(n))
    return w, pred


def fit_lr(HbTb, Cab, NEb, multistart=True):
    """[M] Linear regression model (Eq. 3): lags tA in [0, 10] s and tB in [-5, 10] s
    (samples 0..100 and -50..100), kernel window [-50, 100] samples (MAIN.m win =
    [-5, 10] s). Started from the code's start (9, 1 samples; f_LR_varWeights.m)
    and [A] the best point of a grid every 0.5 s, keeping the better fit;
    multistart=False gives the code-start-only variant."""
    w0, K = -50, 151
    k1 = lambda p: delta(p[0], w0, K)
    k2 = lambda p: delta(p[1], w0, K)
    costf = _two_reg_cost(HbTb, Cab, NEb, k1, k2, w0, K)
    starts = [CODE_STARTS["lr"]]
    if multistart:
        grid = [(a, b) for a in range(0, 101, 5) for b in range(-50, 101, 5)]
        starts.append(min((costf(np.array(g, float)), g) for g in grid)[1])
    x, v = _multistart(costf, starts, [(0, 100), (-50, 100)])
    return dict(tA=x[0], tB=x[1], cost=v)


def _two_reg_cost(Yb, Xb1, Xb2, kern1, kern2, w0, K):
    """Fit cost of a two-regressor model with the weights per bin solved exactly
    (variable projection of the code's fmincon over timing and weights jointly;
    f_LR_varWeights.m, f_2alphaDeconvolve.m)."""
    yy = float((Yb.astype(np.float64) ** 2).sum())
    T = Yb.shape[0]
    n = fft_len(T + K)
    F1 = sfft.rfft(Xb1.astype(np.float64), n, axis=0, workers=-1)
    F2 = sfft.rfft(Xb2.astype(np.float64), n, axis=0, workers=-1)  # one column when the regressor is global
    Y = Yb.astype(np.float64)

    def cost(p):
        r1 = sfft.irfft(F1 * sfft.rfft(kern1(p), n)[:, None], n, axis=0, workers=-1)[-w0: -w0 + T]
        r2 = sfft.irfft(F2 * sfft.rfft(kern2(p), n)[:, None], n, axis=0, workers=-1)[-w0: -w0 + T]
        a11 = (r1 * r1).sum(0); a22 = (r2 * r2).sum(0); a12 = (r1 * r2).sum(0)
        b1 = (r1 * Y).sum(0); b2 = (r2 * Y).sum(0)
        det = a11 * a22 - a12 ** 2
        ok = det > 1e-9 * a11 * a22
        q = np.where(ok, (a22 * b1 ** 2 - 2 * a12 * b1 * b2 + a11 * b2 ** 2) / np.where(ok, det, 1), 0)
        return (yy - q.sum()) / yy

    return cost


def fit_double_irf(HbTb, Cab, NEb, multistart=True):
    """[M] Double IRF model (Eq. 4 to 6): one alpha function each for Ca2+ and NE on
    a kernel from -5 to 10 s, t0A in [0, 10] s, t0B in [-5, 10] s and tau in
    [0.01, 100] samples (f_2alphaDeconvolve.m bounds). Started from the code's
    start (1, -10, 5, 5.3 samples) and [A] the two best points of a coarse grid,
    keeping the best fit; multistart=False gives the code-start-only variant."""
    w0, K = -50, 151
    k1 = lambda p: alpha(p[0], p[2], w0, K)
    k2 = lambda p: alpha(p[1], p[3], w0, K)
    costf = _two_reg_cost(HbTb, Cab, NEb, k1, k2, w0, K)
    starts = [CODE_STARTS["dbl"]]
    if multistart:
        grid = [(a, b, ta, tb) for a in (0, 5, 15) for b in (-30, -10, 0, 10) for ta in (3, 8) for tb in (5, 15)]
        starts += [v[1] for v in sorted((costf(np.array(g, float)), g) for g in grid)[:2]]
    x, v = _multistart(costf, starts, [(0, 100), (-50, 100), (0.01, 100), (0.01, 100)])
    return dict(t0A=x[0], t0B=x[1], tauA=x[2], tauB=x[3], cost=v,
                irfCa=alpha(x[0], x[2], w0, K), irfNE=alpha(x[1], x[3], w0, K))


# ----------------------------------------------------------------------------
# Windows, connectivity, spectra


def windows(T, n, step):
    """Window starts as f_HemCorrGram.m and f_funConGram.m (1 : step : T - n + 1)."""
    return np.arange(0, T - n + 1, step)


def window_mean(x, n, step):
    """[C W] the Methods reading: the mean of x within each window."""
    st = windows(len(x), n, step)
    return np.array([x[s:s + n].mean() for s in st])


def window_movmean(x, n, step):
    """[C W] the code's reading (MAIN.m): movmean over `step` samples taken at
    n/2 : step : T - n/2 (1-based), i.e. near each window's centre."""
    T = len(x)
    k = step
    # MATLAB movmean with an even window k spans [i - k/2, i + k/2 - 1]
    c = np.concatenate([[0.0], np.cumsum(x)])
    idx = np.arange(n // 2, T - n // 2 + 1, step) - 1  # 0-based
    lo = np.clip(idx - k // 2, 0, T)
    hi = np.clip(idx + k // 2, 0, T)
    return (c[hi] - c[lo]) / (hi - lo)


def windowed_r(Y, X, n, step):
    """Pixel-wise r in sliding windows (f_HemCorrGram.m), (n_windows, P)."""
    st = windows(Y.shape[0], n, step)
    out = np.empty((len(st), Y.shape[1]), np.float32)
    for i, s in enumerate(st):
        out[i] = corr_cols(Y[s:s + n], X[s:s + n])
    return out


def region_means(X, allen_cols):
    """Mean over each region's columns (f_parcellate.m); X (T, P), allen_cols (12, P)."""
    return np.stack([X[:, m].mean(1) if m.any() else np.full(X.shape[0], np.nan) for m in allen_cols], 1)


def fc_windows(R, n, step):
    """Sliding-window correlation matrices (f_funConGram.m), (n_windows, 12, 12)."""
    st = windows(R.shape[0], n, step)
    return np.stack([np.corrcoef(R[s:s + n].T) for s in st])


IU = np.triu_indices(12, 1)  # the 66 region pairs above the diagonal


def fc_similarity(FCa, FCb):
    """r between two connectivity matrices per window, over the 66 pairs (MAIN.m)."""
    return np.array([np.corrcoef(a[IU], b[IU])[0, 1] for a, b in zip(FCa, FCb)])


def multitaper_coherence(x, y, NW=5, K=9, fmax=None):
    """Chronux coherencyc with tapers [5, 9] (Methods, Spectral Analysis), per column,
    no padding beyond the next power of two (Chronux default pad = 0)."""
    T = x.shape[0]
    nfft = int(2 ** np.ceil(np.log2(T)))
    tap = signal.windows.dpss(T, NW, K) * np.sqrt(FS)
    f = np.fft.rfftfreq(nfft, 1 / FS)
    sel = f <= (fmax if fmax else FS / 2)
    Sxy = 0; Sxx = 0; Syy = 0
    for t in tap:
        X = sfft.rfft(x * t[:, None], nfft, axis=0)[sel] / FS
        Y = sfft.rfft(y * t[:, None], nfft, axis=0)[sel] / FS
        Sxy = Sxy + X * Y.conj(); Sxx = Sxx + (X * X.conj()).real; Syy = Syy + (Y * Y.conj()).real
    return f[sel], np.abs(Sxy) / np.sqrt(Sxx * Syy)


def xcorr_norm(x, y, maxlag):
    """Cross-correlation per column, detrended, normalised by sqrt(sum x^2 sum y^2),
    lags -maxlag..maxlag (f_hemLag.m with f_xcorr.m); r[lag] = sum_t x(t + lag) y(t)."""
    x = signal.detrend(x, axis=0)
    y = signal.detrend(y, axis=0)
    T = x.shape[0]
    n = fft_len(2 * T)
    c = sfft.irfft(sfft.rfft(x, n, axis=0) * sfft.rfft(y, n, axis=0).conj(), n, axis=0)
    c = np.concatenate([c[n - maxlag:], c[: maxlag + 1]])
    return c / np.sqrt((x ** 2).sum(0) * (y ** 2).sum(0))


def morlet(y, nf=300, fwin=(0.01, 5.0), fwhm=5.0):
    """Morlet spectrogram as f_morlet.m (morletFWHM = 5, 300 log-spaced frequencies,
    precision 3 sigma), power |P|^2, (T, nf). As in f_morlet.m, the Gaussian's width
    in time is sigma_tc / f, so the FWHM is 5 s at 1 Hz and 5 cycles at any frequency."""
    f = np.logspace(np.log10(fwin[0]), np.log10(fwin[1]), nf)
    sig_tc = fwhm / np.sqrt(8 * np.log(2))
    out = np.empty((len(y), nf))
    for i, fr in enumerate(f):
        st = sig_tc / fr
        xv = np.arange(-3 * st, 3 * st + 1e-9, 1 / FS)
        tt = fr * xv
        W = np.sqrt(fr) * (sig_tc * np.sqrt(np.pi)) ** -0.5 * np.exp(-tt ** 2 / (2 * sig_tc ** 2)) * np.exp(2j * np.pi * tt)
        P = signal.fftconvolve(y, W, mode="full")
        start = len(W) // 2  # conv2(..., 'same'): the central part
        out[:, i] = np.abs(P[start:start + len(y)] / FS) ** 2
    return f, out


def ne_events(ne, thr=0.05):
    """[M] NE events (Methods, Spectral Analysis): global NE low-passed below 0.02 Hz;
    times where its slope rises above 0.05 %/s and falls back below it; the midpoint
    of each pair is the event. Units of %/s assume NE in percent dF/F (f_extractNWB.m)."""
    lp = lowpass(ne.astype(np.float64), 0.02)
    slope = np.gradient(lp) * FS
    above = slope > thr
    up = np.nonzero(~above[:-1] & above[1:])[0] + 1
    ev = []
    for u in up:
        d = np.nonzero(~above[u:])[0]
        if len(d):
            ev.append(int(u + (u + d[0])) // 2)
    return np.array(ev, int)


# ----------------------------------------------------------------------------
# One run


def load_run(asset_id, channels=("rfp_HD", "gfp_HD", "HbO", "Hb")):
    """Stream one run: the imaging channels (2x2-binned, scaled as f_extractNWB.m),
    the behaviour series and the masks."""
    scale = {"rfp_HD": 100.0, "gfp_HD": 100.0, "HbO": 1e6, "Hb": 1e6}
    url, f = open_nwb(asset_id)
    arr = {c: read_series(url, f, f"acquisition/{c}/data", scale[c])
           for c in channels if f"acquisition/{c}" in f}
    beh = {k: f[f"processing/behavior/Behavior/{k}/data"][:] for k in ("Pupil diameter", "Whisking", "Accelerometer")}
    masks = load_masks(f)
    return arr, beh, masks


def load_run_fullres(asset_id, channels=("rfp_HD", "gfp_HD", "HbO", "Hb")):
    """As load_run, and also the unbinned values of the standard-FOV pixels
    (std_fov on the full-resolution masks), for the binning check."""
    scale = {"rfp_HD": 100.0, "gfp_HD": 100.0, "HbO": 1e6, "Hb": 1e6}
    url, f = open_nwb(asset_id)
    seg = f["processing/ophys/ImageSegmentation"]
    fm = dict(brain=bin_mask(seg["brain_mask/image_mask"][0], 1),
              allen=np.stack([bin_mask(m, 1) for m in seg["allen_masks/image_mask"][:]]))
    fov_full, fovreg_full, _ = std_fov(fm)
    arr, full = {}, {}
    for c in channels:
        if f"acquisition/{c}" in f:
            arr[c], full[c] = read_series(url, f, f"acquisition/{c}/data", scale[c], keep=fov_full)
    beh = {k: f[f"processing/behavior/Behavior/{k}/data"][:] for k in ("Pupil diameter", "Whisking", "Accelerometer")}
    return arr, beh, load_masks(f), full


def light_run(arr, beh, masks, full=None):
    """The per-run measures the checks notebook compares across runs: Global, SSp and
    Variant IRF performance, the windowed SSp IRF performance in MOs
    against NE (fig1g), the Linear regression weights, the NE and HbT cross-correlation,
    and the global traces; with `full` (load_run_fullres), the same performances over
    the unbinned standard-FOV pixels, the models fitted as in process_run."""
    pix = masks["brain"]
    nov_img = masks["novessel"]
    nov = nov_img[pix]
    allen = masks["allen"][:, pix]
    fov_img, fovreg_img, side = std_fov(masks)
    fov = fov_img[pix]
    Ca = arr.pop("rfp_HD")[:, pix]
    HbT = arr.pop("HbO")[:, pix]
    HbT += arr.pop("Hb")[:, pix]
    G = arr.pop("gfp_HD")[:, pix] if "gfp_HD" in arr else None
    HbT_low = lowpass(HbT)
    del HbT
    Can = norm(Ca)
    out = dict(side=side, T=Ca.shape[0])
    ssp_img = (masks["allen"][3] | masks["allen"][4]) & pix
    g = fit_global_irf(*gram(norm(block_bin(Ca, pix, 2)), norm(block_bin(HbT_low, pix, 2)), 101))
    s = fit_global_irf(*gram(norm(block_bin(Ca, pix, 2, ssp_img)), norm(block_bin(HbT_low, pix, 2, ssp_img)), 101))
    v = fit_variant_irf(*gram(norm(block_bin(Ca, pix, 16)), norm(block_bin(HbT_low, pix, 16)), 101, summed=False))
    perf = {}
    pred = conv_win(Can, g["irf"], 0)
    perf["global"] = _fov_mean(corr_cols(HbT_low, pred), fov)
    pred = conv_win(Can, s["irf"], 0)
    perf["ssp"] = _fov_mean(corr_cols(HbT_low, pred), fov)
    anyreg = allen.any(0)
    wr = windowed_r(HbT_low[:, anyreg], pred[:, anyreg], 150, 30)
    pdt = np.stack([wr[:, m].mean(1) for m in allen[:, anyreg]], 1)  # per region, as process_run
    del pred, wr
    kD, kC = alpha(v["t0"], v["tauD"], 0, 101), alpha(v["t0"], v["tauC"], 0, 101)
    w, pred = pixel_regress(norm(HbT_low), [conv_win(Can, kD, 0), conv_win(Can, kC, 0)])
    perf["variant"] = _fov_mean(corr_cols(HbT_low, pred), fov)
    del pred, w
    out["perf"] = perf
    out["params"] = dict(global_={k: g[k] for k in ("t0", "tauD", "tauC", "A", "B")},
                         ssp={k: s[k] for k in ("t0", "tauD", "tauC", "A", "B")},
                         variant={k: v[k] for k in ("t0", "tauD", "tauC")})
    out["global_Ca"] = Ca[:, nov].mean(1)
    out["global_HbT_low"] = HbT_low[:, nov].mean(1)
    if full is not None:
        Caf = full.pop("rfp_HD")
        Hf = full.pop("HbO")
        Hf += full.pop("Hb")
        Hf = lowpass(Hf)
        Canf = norm(Caf)
        pf = {}
        pf["global"] = float(np.nanmean(corr_cols(Hf, conv_win(Canf, g["irf"], 0))))
        pf["ssp"] = float(np.nanmean(corr_cols(Hf, conv_win(Canf, s["irf"], 0))))
        _, pred = pixel_regress(norm(Hf), [conv_win(Canf, kD, 0), conv_win(Canf, kC, 0)])
        pf["variant"] = float(np.nanmean(corr_cols(Hf, pred)))
        del pred
        out["perf_full"] = pf
        out["n_full"] = int(Caf.shape[1])
    if G is None:
        return out
    gNE_raw = G[:, nov].mean(1).astype(np.float64)
    out["global_GRAB"] = gNE_raw.astype(np.float32)
    ne15 = dict(methods=window_mean(gNE_raw, 150, 30), code=window_movmean(gNE_raw, 150, 30))
    out["fig1h_regions"] = {w: [float(np.corrcoef(pdt[:, k], ne)[0, 1]) for k in range(12)] for w, ne in ne15.items()}
    out["fig1g_mos"] = {w: v[1] for w, v in out["fig1h_regions"].items()}
    # connectivity as process_run (Figure 3)
    FCca = fc_windows(region_means(Can, allen & nov[None]), 300, 60)
    FChb = fc_windows(region_means(norm(HbT_low), allen), 300, 60)
    sim = fc_similarity(FCca, FChb)
    f3 = {}
    for w, ne in (("methods", window_mean(gNE_raw, 300, 60)), ("code", window_movmean(gNE_raw, 300, 60))):
        lo, hi = np.percentile(ne, [30, 70])
        L, H = ne < lo, ne > hi
        f3[w] = dict(r_fc_ca=float(np.corrcoef(FCca[:, 1, 4], ne)[0, 1]), r_fc_hbt=float(np.corrcoef(FChb[:, 1, 4], ne)[0, 1]),
                     r_sim=float(np.corrcoef(sim, ne)[0, 1]), low_Ca=FCca[L].mean(0), high_Ca=FCca[H].mean(0),
                     low_HbT=FChb[L].mean(0), high_HbT=FChb[H].mean(0))
    out["fig3"] = f3
    out["r_NE_pupil"] = float(np.corrcoef(gNE_raw, np.asarray(beh["Pupil diameter"], float)[:len(gNE_raw)])[0, 1])
    Ca_low = lowpass(Ca)
    out["r_Ca_GRAB_low"] = _fov_mean(corr_cols(Ca_low, lowpass(G)), fov)
    out["xcorr_NE_HbT"] = xcorr_norm(block_bin(G, pix, 2, nov_img).astype(np.float64),
                                     block_bin(HbT_low, pix, 2, nov_img).astype(np.float64), 100).mean(1)
    globalNE = norm(G)[:, nov].mean(1)
    del G
    NE_low = lowpass(globalNE[:, None])[:, 0]
    out["LR"] = _lr_full(HbT_low, Ca_low, NE_low, pix, fov)
    out["IRFx2"] = _dbl_full(HbT_low, Ca, globalNE, pix, fov)
    if full is not None:
        Gf = full.pop("gfp_HD")
        Caf_low = lowpass(Caf)
        out["perf_full"]["r_Ca_GRAB_low"] = float(np.nanmean(corr_cols(Caf_low, lowpass(Gf))))
        del Gf
        lr = out["LR"]
        rc = conv_win(norm(Caf_low), delta(lr["tA"] * FS, -50, 151), -50)
        rn = conv_win(norm(NE_low[:, None]), delta(lr["tB"] * FS, -50, 151), -50)
        _, pred = pixel_regress(norm(Hf), [rc, rn])
        out["perf_full"]["LR"] = float(np.nanmean(corr_cols(Hf, pred)))
        del rc, pred, Caf_low
        d = out["IRFx2"]
        rc = conv_win(Canf, d["irfCa"], -50)
        rn = conv_win(norm(globalNE[:, None]), d["irfNE"], -50)
        _, pred = pixel_regress(norm(Hf), [rc, rn])
        out["perf_full"]["IRFx2"] = float(np.nanmean(corr_cols(Hf, pred)))
    return out


def _fov_mean(r, fov):
    return float(np.nanmean(r[fov]))


def process_run(arr, beh, masks, ne_models=True):
    """Every per-run measure the claims use. `arr` is emptied as it is used."""
    pix = masks["brain"]
    nov_img = masks["novessel"]
    nov = nov_img[pix]
    allen = masks["allen"][:, pix]
    allen_nov = allen & nov[None]
    fov_img, fovreg_img, side = std_fov(masks)
    fov = fov_img[pix]
    fovreg = fovreg_img[:, pix]
    out = dict(side=side, n_pix=int(pix.sum()), n_fov=int(fov.sum()),
               n_region=[int(m.sum()) for m in fovreg], T=None)

    Ca = arr.pop("rfp_HD")[:, pix]
    T = Ca.shape[0]
    out["T"] = T
    HbO = arr.pop("HbO")[:, pix]
    HbR = arr.pop("Hb")[:, pix]
    G = arr.pop("gfp_HD")[:, pix] if "gfp_HD" in arr else None
    HbT = HbO + HbR
    HbT_low = lowpass(HbT)
    out["ranges"] = {k: (float(np.percentile(v, 1)), float(np.percentile(v, 99)))
                     for k, v in (("Ca", Ca), ("GRAB", G), ("HbO", HbO), ("HbR", HbR)) if v is not None}
    out["r_HbO_HbR_global"] = float(np.corrcoef(HbO.mean(1), HbR.mean(1))[0, 1])

    # ---- Figure 1: Ca2+-only IRF models (f_1xIRF.m, f_1xIRF_varWeights.m)
    Can = norm(Ca)
    HbTn = norm(HbT_low)
    ssp_img = (masks["allen"][3] | masks["allen"][4]) & pix
    G4 = gram(norm(block_bin(Ca, pix, 2)), norm(block_bin(HbT_low, pix, 2)), 101)
    GS = gram(norm(block_bin(Ca, pix, 2, ssp_img)), norm(block_bin(HbT_low, pix, 2, ssp_img)), 101)
    G32 = gram(norm(block_bin(Ca, pix, 16)), norm(block_bin(HbT_low, pix, 16)), 101, summed=False)
    anyreg = allen.any(0)
    sub = allen[:, anyreg]

    def fig1_models(multistart):
        g = fit_global_irf(*G4, multistart=multistart)
        pred = conv_win(Can, g["irf"], 0)
        r_g = corr_cols(HbT_low, pred)
        s = fit_global_irf(*GS, multistart=multistart)
        pred = conv_win(Can, s["irf"], 0)
        r_s = corr_cols(HbT_low, pred)
        res = {}
        if multistart:
            # windowed SSp IRF performance, 15 s windows stepped by 3 s ([C W], MAIN.m corrWin)
            wr = windowed_r(HbT_low[:, anyreg], pred[:, anyreg], 150, 30)
            res["perf_dt_regions"] = np.stack([wr[:, m].mean(1) for m in sub], 1)
            del wr
        del pred
        v = fit_variant_irf(*G32, multistart=multistart)
        D = conv_win(Can, alpha(v["t0"], v["tauD"], 0, 101), 0)
        C = conv_win(Can, alpha(v["t0"], v["tauC"], 0, 101), 0)
        w, pred = pixel_regress(HbTn, [D, C])
        del D, C
        r_v = corr_cols(HbT_low, pred)
        del pred
        irf_v = {}
        for name, m in (("SSp-tr/ll", fovreg[3] | fovreg[4]), ("MOs", fovreg[1]), ("SSp-bfd", fovreg[2])):
            A, B = w[m, 0].mean(), w[m, 1].mean()
            irf_v[name] = A * alpha(v["t0"], v["tauD"], 0, 101) + B * alpha(v["t0"], v["tauC"], 0, 101)
        rs = (("global", r_g), ("ssp", r_s), ("variant", r_v))
        res["fig1"] = dict(
            global_=dict(params={k: g[k] for k in ("t0", "tauD", "tauC", "A", "B")}, irf=g["irf"], cost=g["cost"]),
            ssp=dict(params={k: s[k] for k in ("t0", "tauD", "tauC", "A", "B")}, irf=s["irf"], cost=s["cost"]),
            variant=dict(params={k: v[k] for k in ("t0", "tauD", "tauC")}, irf_regions=irf_v, cost=v["cost"]),
            perf={k: _fov_mean(r, fov) for k, r in rs},
            perf_brain={k: float(np.nanmean(r)) for k, r in rs},
            perf_regions={k: [float(np.nanmean(r[m])) if m.any() else np.nan for m in fovreg] for k, r in rs},
            perf_sspmask={k: (float(np.nanmean(r[fov & (fovreg[3] | fovreg[4])])), float(np.nanmean(r[fov & ~(fovreg[3] | fovreg[4])])))
                          for k, r in (("global", r_g), ("ssp", r_s))},
            r_global_fov=r_g[fov].astype(np.float32),
        )
        return res

    main = fig1_models(True)
    out["perf_dt_regions"] = main["perf_dt_regions"]
    out["fig1"] = main["fig1"]
    out["fig1_codestart"] = fig1_models(False)["fig1"]
    del main, G4, GS, G32

    # ---- behaviour and signal relations (Extended Data Fig. 2)
    beh_sig = dict(Ca=Ca[:, nov].mean(1), HbT=HbT_low.mean(1))
    if G is not None:
        beh_sig["GRAB"] = G[:, nov].mean(1)
    out["beh_r"] = {sname: {bname: float(np.corrcoef(sv, np.asarray(beh[bname])[:T])[0, 1])
                            for bname in ("Pupil diameter", "Whisking", "Accelerometer")}
                    for sname, sv in beh_sig.items()}
    # clock check: lag of the peak cross-correlation of global Ca2+ with the behaviour
    out["clock_xcorr"] = {b: xcorr_norm(beh_sig["Ca"][:, None].astype(np.float64),
                                        np.asarray(beh[b], float)[:T, None], 100)[:, 0]
                          for b in ("Whisking", "Accelerometer", "Pupil diameter")}
    out["global_Ca"] = beh_sig["Ca"].astype(np.float32)
    out["global_HbT_low"] = beh_sig["HbT"].astype(np.float32)
    if G is None:
        return out
    gNE_raw = beh_sig["GRAB"].astype(np.float64)
    out["global_GRAB"] = gNE_raw.astype(np.float32)
    out["fig1"]["ne_window_methods"] = window_mean(gNE_raw, 150, 30)
    out["fig1"]["ne_window_code"] = window_movmean(gNE_raw, 150, 30)

    Ca_low = lowpass(Ca)
    G_low = lowpass(G)
    r_cg = corr_cols(Ca_low, G_low)
    out["r_Ca_GRAB_low"] = _fov_mean(r_cg, fov)
    del r_cg

    # coherence on 4 x 4 (full-resolution) bins of the brain mask without vessels [S]
    Gb = block_bin(G, pix, 2, nov_img)
    Cb = block_bin(Ca, pix, 2, nov_img)
    fq, coh = multitaper_coherence(Gb.astype(np.float64), Cb.astype(np.float64), fmax=1.0)
    out["coherence"] = dict(f=fq, C=coh.mean(1))
    # NE predicted from Ca2+ (f_directDeco.m, kernel -5 to 10 s, 4 x 4 bins)
    Yd = norm(block_bin(G_low, pix, 2, nov_img))
    Xd = norm(Cb)
    Gm, cm, _ = gram(shift_cols(Xd, 50), Yd, 151)
    irf_d = np.linalg.solve(Gm, cm)
    pred_d = conv_win(Ca, irf_d, -50)
    out["r_NE_pred"] = _fov_mean(corr_cols(G_low, pred_d), fov)
    del pred_d, Gb, Cb
    # GRAB correlation between regions (MAIN.m GRAB_FC)
    Rg = region_means(G, allen_nov)
    out["grab_fc"] = np.corrcoef(Rg.T)
    out["grab_fc_detrend"] = np.corrcoef(signal.detrend(Rg, axis=0).T)
    # lag cross-correlation NE and HbT (f_hemLag.m, +-10 s), 4 x 4 bins [S]
    xc = xcorr_norm(block_bin(G, pix, 2, nov_img).astype(np.float64),
                    block_bin(HbT_low, pix, 2, nov_img).astype(np.float64), 100)
    out["xcorr_NE_HbT"] = xc.mean(1)
    del xc

    if not ne_models:
        out["Ca_low_global"] = Ca_low[:, nov].mean(1)
        # discussion variant: the Linear regression model with global ACh in place of NE
        gn = norm(G)[:, nov].mean(1)
        out["lr_ach"] = _lr_full(HbT_low, Ca_low, lowpass(gn[:, None])[:, 0], pix, fov)
        return out

    # ---- Figure 2: NE models
    globalNE = norm(G)[:, nov].mean(1)  # MAIN.m: gfp_HD / std, averaged over brain mask without vessels
    del G
    NE_low = lowpass(globalNE[:, None])[:, 0]
    res = {}
    res["LR"] = _lr_full(HbT_low, Ca_low, NE_low, pix, fov, keep_maps=True, fovreg=fovreg)
    res["IRFx2"] = _dbl_full(HbT_low, Ca, globalNE, pix, fov, keep_maps=True, fovreg=fovreg)
    res["LR_codestart"] = _lr_full(HbT_low, Ca_low, NE_low, pix, fov, multistart=False)
    res["IRFx2_codestart"] = _dbl_full(HbT_low, Ca, globalNE, pix, fov, multistart=False)
    HbO_low = lowpass(HbO); del HbO
    res["HbO_LR"] = _lr_full(HbO_low, Ca_low, NE_low, pix, fov)
    res["HbO_IRFx2"] = _dbl_full(HbO_low, Ca, globalNE, pix, fov)
    del HbO_low
    HbR_low = lowpass(HbR); del HbR
    res["HbR_LR"] = _lr_full(HbR_low, Ca_low, NE_low, pix, fov)
    res["HbR_IRFx2"] = _dbl_full(HbR_low, Ca, globalNE, pix, fov)
    del HbR_low
    res["unf_LR"] = _lr_full(HbT, Ca_low, NE_low, pix, fov)
    res["unf_IRFx2"] = _dbl_full(HbT, Ca, globalNE, pix, fov)
    shift = int(round(T / 4))
    shl, shd = [], []
    for i in (1, 2, 3):
        ne_s = np.roll(globalNE, i * shift)
        shl.append(_lr_full(HbT_low, Ca_low, lowpass(ne_s[:, None])[:, 0], pix, fov))
        shd.append(_dbl_full(HbT_low, Ca, ne_s, pix, fov))
    res["shuf_LR"] = dict(perf=float(np.mean([x["perf"] for x in shl])),
                          tA=float(np.mean([x["tA"] for x in shl])), tB=float(np.mean([x["tB"] for x in shl])),
                          each=shl)
    res["shuf_IRFx2"] = dict(perf=float(np.mean([x["perf"] for x in shd])), each=shd)
    out["fig2"] = res
    del Ca_low

    # ---- Figure 3: connectivity (Methods, FC Analysis; MAIN.m)
    Rca = region_means(Can, allen_nov)
    Rhb = region_means(HbTn, allen)
    FCca = fc_windows(Rca, 300, 60)
    FChb = fc_windows(Rhb, 300, 60)
    sim = fc_similarity(FCca, FChb)
    ne_m = window_mean(gNE_raw, 300, 60)
    ne_c = window_movmean(gNE_raw, 300, 60)
    f3 = dict(ne_methods=ne_m, ne_code=ne_c, fc_ca_mos_sspll=FCca[:, 1, 4], fc_hbt_mos_sspll=FChb[:, 1, 4], sim=sim)
    for lab, ne in (("methods", ne_m), ("code", ne_c)):
        lo, hi = np.percentile(ne, [30, 70])
        L, H = ne < lo, ne > hi
        f3[f"low_{lab}"] = dict(Ca=FCca[L].mean(0), HbT=FChb[L].mean(0))
        f3[f"high_{lab}"] = dict(Ca=FCca[H].mean(0), HbT=FChb[H].mean(0))
        f3[f"masks_{lab}"] = (L, H)
    # frequency bands (MAIN.m FC_fr): < 0.1 Hz and 0.1 to 0.5 Hz
    bands = {}
    for bname, (lo_f, hi_f) in (("low", (0, 0.1)), ("mid", (0.1, 0.5))):
        fca = lowpass(Ca, hi_f) if lo_f == 0 else bandpass(Ca, lo_f, hi_f)
        fhb = lowpass(HbT, hi_f) if lo_f == 0 else bandpass(HbT, lo_f, hi_f)
        Fc = fc_windows(region_means(norm(fca), allen_nov), 300, 60)
        Fh = fc_windows(region_means(norm(fhb), allen_nov), 300, 60)
        # variant: HbT regions with the vessels, as the main FC (MAIN.m Fig3.HbT); FC_fr uses vessel_mask .* allen_masks
        Fv = fc_windows(region_means(norm(fhb), allen), 300, 60)
        del fca, fhb
        L, H = f3["masks_methods"]
        Lc, Hc = f3["masks_code"]
        bands[bname] = dict(low=dict(Ca=Fc[L].mean(0), HbT=Fh[L].mean(0), HbT_vessels=Fv[L].mean(0)),
                            high=dict(Ca=Fc[H].mean(0), HbT=Fh[H].mean(0), HbT_vessels=Fv[H].mean(0)),
                            low_code=dict(Ca=Fc[Lc].mean(0), HbT=Fh[Lc].mean(0)), high_code=dict(Ca=Fc[Hc].mean(0), HbT=Fh[Hc].mean(0)))
    f3["bands"] = bands
    # NE regression from HbT (Extended Data Fig. 9; MAIN.m NE_reg)
    B = res["LR"]["B_map"]
    hb_unl = HbTn - B[None, :].astype(np.float32) * globalNE[:, None].astype(np.float32)
    FCr_unl = fc_windows(region_means(hb_unl, allen), 300, 60)
    del hb_unl
    ne_lag = conv_win(norm(NE_low[:, None]), delta(res["LR"]["tB"], -50, 151), -50)[:, 0]
    hb_lag = HbTn - B[None, :].astype(np.float32) * ne_lag[:, None].astype(np.float32)
    FCr_lag = fc_windows(region_means(hb_lag, allen), 300, 60)
    del hb_lag
    # two more variants that change one thing at a time: low-passed normalised NE without the lag,
    # and the unfiltered NE of MAIN.m with the lag
    ne_low_n = norm(NE_low[:, None])[:, 0]
    FCr_low0 = fc_windows(region_means(HbTn - B[None, :].astype(np.float32) * ne_low_n[:, None].astype(np.float32), allen), 300, 60)
    ne_raw_lag = conv_win(globalNE[:, None], delta(res["LR"]["tB"], -50, 151), -50)[:, 0]
    FCr_rawlag = fc_windows(region_means(HbTn - B[None, :].astype(np.float32) * ne_raw_lag[:, None].astype(np.float32), allen), 300, 60)
    beta = np.linalg.lstsq(globalNE[:, None], Rhb, rcond=None)[0]
    FCr_glob = fc_windows(Rhb - globalNE[:, None] * beta, 300, 60)
    def pair_r(F1, F2):
        return np.array([np.corrcoef(F1[:, i, j], F2[:, i, j])[0, 1] for i, j in zip(*IU)])
    f3["pair_r"] = dict(before=pair_r(FCca, FChb), lagged=pair_r(FCca, FCr_lag), unlagged=pair_r(FCca, FCr_unl),
                        global_=pair_r(FCca, FCr_glob), lowpassed_unlagged=pair_r(FCca, FCr_low0),
                        unfiltered_lagged=pair_r(FCca, FCr_rawlag))
    # spectrogram of global HbT (Methods, Spectral Analysis; f_morlet.m)
    fr, spg = morlet(HbT.mean(1).astype(np.float64))
    spg = spg * fr[None, :]
    lo, hi = np.percentile(gNE_raw, [30, 70])
    f3["spec"] = dict(f=fr, low=spg[gNE_raw < lo].mean(0), high=spg[gNE_raw > hi].mean(0))
    ev = ne_events(gNE_raw)
    pre, post = [], []
    for e in ev:
        if e - 200 >= 0 and e + 200 <= T:
            pre.append(spg[e - 200:e].mean(0)); post.append(spg[e:e + 200].mean(0))
    f3["events"] = dict(n=len(ev), n_used=len(pre), pre=np.mean(pre, 0) if pre else None, post=np.mean(post, 0) if post else None)
    out["fig3"] = f3
    return out


def _lr_full(Y, Ca_low, NE_low, pix, fov, keep_maps=False, fovreg=None, multistart=True):
    """Linear regression model: fit on 32 x 32 bins, then per pixel (f_LR_varWeights.m)."""
    Yb = norm(block_bin(Y, pix, 16))
    Cb = norm(block_bin(Ca_low, pix, 16))
    Nb = norm(NE_low[:, None])
    p = fit_lr(Yb, Cb, Nb, multistart=multistart)
    rc = conv_win(norm(Ca_low), delta(p["tA"], -50, 151), -50)
    rn = conv_win(norm(NE_low[:, None]), delta(p["tB"], -50, 151), -50)
    w, pred = pixel_regress(norm(Y), [rc, rn])
    r = corr_cols(Y, pred)
    out = dict(tA=p["tA"] / FS, tB=p["tB"] / FS, perf=_fov_mean(r, fov),
               A=float(w[fov, 0].mean()), B=float(w[fov, 1].mean()),
               fracA_pos=float((w[fov, 0] > 0).mean()), fracB_neg=float((w[fov, 1] < 0).mean()))
    if keep_maps:
        out["B_map"] = w[:, 1]
        out["A_fov"] = w[fov, 0].astype(np.float32)
        out["B_fov"] = w[fov, 1].astype(np.float32)
        out["A_regions"] = [float(w[m, 0].mean()) for m in fovreg]
        out["B_regions"] = [float(w[m, 1].mean()) for m in fovreg]
    return out


def _dbl_full(Y, Ca, NE, pix, fov, keep_maps=False, fovreg=None, multistart=True):
    """Double IRF model: fit on 32 x 32 bins, then per pixel (f_2alphaDeconvolve.m).
    Ca2+ and NE are not low-passed here, as in the code; Y is the given HbT series."""
    Yb = norm(block_bin(Y, pix, 16))
    Cb = norm(block_bin(Ca, pix, 16))
    Nb = norm(NE[:, None])
    p = fit_double_irf(Yb, Cb, Nb, multistart=multistart)
    rc = conv_win(norm(Ca), p["irfCa"], -50)
    rn = conv_win(norm(NE[:, None]), p["irfNE"], -50)
    w, pred = pixel_regress(norm(Y), [rc, rn])
    r = corr_cols(Y, pred)
    out = dict(params={k: p[k] for k in ("t0A", "t0B", "tauA", "tauB")}, perf=_fov_mean(r, fov),
               A=float(w[fov, 0].mean()), B=float(w[fov, 1].mean()),
               fracA_pos=float((w[fov, 0] > 0).mean()), fracB_neg=float((w[fov, 1] < 0).mean()),
               irfCa=p["irfCa"], irfNE=p["irfNE"])
    if keep_maps:
        out["A_fov"] = w[fov, 0].astype(np.float32)
        out["B_fov"] = w[fov, 1].astype(np.float32)
        out["A_regions"] = [float(w[m, 0].mean()) for m in fovreg]
        out["B_regions"] = [float(w[m, 1].mean()) for m in fovreg]
    return out


def process_blocker(arr, masks):
    """Variant IRF model of one blocker-experiment run (Extended Data Fig. 6g,h;
    Methods, Variant IRF Model): performance per region and the region IRFs."""
    pix = masks["brain"]
    fov_img, fovreg_img, side = std_fov(masks)
    fov = fov_img[pix]
    fovreg = fovreg_img[:, pix]
    Ca = arr.pop("rfp_HD")[:, pix]
    HbT = arr.pop("HbO")[:, pix]
    HbT += arr.pop("Hb")[:, pix]
    HbT_low = lowpass(HbT)
    del HbT
    Can = norm(Ca)
    Gp = gram(norm(block_bin(Ca, pix, 16)), norm(block_bin(HbT_low, pix, 16)), 101, summed=False)
    HbTn = norm(HbT_low)
    out = dict(side=side)
    for key, ms in (("main", True), ("codestart", False)):
        v = fit_variant_irf(*Gp, multistart=ms)
        D = conv_win(Can, alpha(v["t0"], v["tauD"], 0, 101), 0)
        C = conv_win(Can, alpha(v["t0"], v["tauC"], 0, 101), 0)
        w, pred = pixel_regress(HbTn, [D, C])
        del D, C
        r = corr_cols(HbT_low, pred)
        del pred
        irf = {}
        for name, m in (("SSp-tr/ll", fovreg[3] | fovreg[4]), ("MOs", fovreg[1]), ("SSp-bfd", fovreg[2])):
            irf[name] = w[m, 0].mean() * alpha(v["t0"], v["tauD"], 0, 101) + w[m, 1].mean() * alpha(v["t0"], v["tauC"], 0, 101)
        res = dict(params=v, irf=irf, perf=_fov_mean(r, fov),
                   perf_regions=[float(np.nanmean(r[m])) if m.any() else np.nan for m in fovreg])
        if key == "main":
            out.update(res)
        else:
            out["codestart"] = res
    return out


# ----------------------------------------------------------------------------
# Statistics (Methods, Statistics & Reproducibility)


def kstest2(x, y):
    """[C S] Two-sample two-sided KS test with p as MATLAB kstest2 computes it
    (asymptotic, with the sqrt(n m / (n + m)) small-sample correction)."""
    from scipy import stats
    D = stats.ks_2samp(x, y).statistic
    n1, n2 = len(x), len(y)
    ne = n1 * n2 / (n1 + n2)
    lam = max((np.sqrt(ne) + 0.12 + 0.11 / np.sqrt(ne)) * D, 0)
    j = np.arange(1, 101)
    p = 2 * np.sum((-1.0) ** (j - 1) * np.exp(-2 * lam ** 2 * j ** 2))
    return float(D), float(min(max(p, 0), 1))


def signrank(x, y):
    """[C S] Paired two-sided Wilcoxon signed-rank test; MATLAB signrank uses the
    normal approximation for n > 15 and the exact distribution otherwise."""
    from scipy import stats
    d = np.asarray(x) - np.asarray(y)
    method = "approx" if len(d) > 15 else "exact"
    r = stats.wilcoxon(d, method=method, correction=False)
    return float(r.statistic), float(r.pvalue)


def lme_group(values_low, values_high, mouse, dist="t"):
    """[C S] Data ~ Group + (1|Mouse) per region pair (f_lme.m, fitlme); p of the
    group term. values_* are per run, mouse the run's subject. As fitlme by default
    (DFMethod 'residual'), p is from t with n - 2 degrees of freedom (n observations,
    2 fixed effects); dist="z" gives the Wald z p of statsmodels."""
    import warnings
    import pandas as pd
    import statsmodels.formula.api as smf
    df = pd.DataFrame(dict(y=np.r_[values_low, values_high],
                           g=np.r_[np.zeros(len(values_low)), np.ones(len(values_high))],
                           m=np.r_[mouse, mouse]))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        fit = smf.mixedlm("y ~ g", df, groups=df["m"]).fit(reml=True)
    if dist == "z":
        return float(fit.params["g"]), float(fit.pvalues["g"])
    from scipy import stats
    t = fit.params["g"] / fit.bse["g"]
    return float(fit.params["g"]), float(2 * stats.t.sf(abs(t), len(df) - 2))


# ----------------------------------------------------------------------------
# Survey


def file_meta(asset):
    """Metadata of one file, without its imaging data: identifiers, condition,
    array shapes, rates, units, mask labels, and a hash of the accelerometer trace
    (to find recordings deposited twice)."""
    import hashlib
    for k in range(4):
        try:
            url, f = open_nwb(asset["asset_id"])
            break
        except Exception:
            time.sleep(3)
    g = lambda k: (f[k][()].decode() if isinstance(f[k][()], bytes) else f[k][()]) if k in f else None
    acq = list(f["acquisition"].keys())
    beh = f["processing/behavior/Behavior"]
    acc = beh["Accelerometer/data"][:]
    return dict(
        path=asset["path"], asset_id=asset["asset_id"], size_gb=asset["size"] / 1e9,
        identifier=g("identifier"), subject=g("general/subject/subject_id"), genotype=g("general/subject/genotype"),
        surgery=g("general/subject/description"), condition=g("general/experiment_description"),
        start=g("session_start_time"), channels=",".join(acq),
        shape=tuple(f["acquisition/rfp_HD/data"].shape),
        rates=sorted({float(f[f"acquisition/{c}/starting_time"].attrs["rate"]) for c in acq} |
                     {float(beh[b]["starting_time"].attrs["rate"]) for b in beh}),
        starts=sorted({float(f[f"acquisition/{c}/starting_time"][()]) for c in acq} |
                      {float(beh[b]["starting_time"][()]) for b in beh}),
        beh_len=sorted({beh[b]["data"].shape[0] for b in beh}),
        hb_unit=f["acquisition/Hb/data"].attrs["unit"], hb_desc=f["acquisition/Hb"].attrs["description"],
        labels=",".join(x.decode() for x in f["processing/ophys/ImageSegmentation/allen_masks/region"][:]),
        acc_sha1=hashlib.sha1(acc.tobytes()).hexdigest(),
    )


def survey(assets, threads=16):
    with ThreadPoolExecutor(threads) as ex:
        return list(ex.map(file_meta, assets))
