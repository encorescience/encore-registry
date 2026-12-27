"""Loading and measures for CRCNS ac-7 (Baratham et al., 2022).

Letters in brackets, such as [S], are the shared methods in the header of
claims/baratham-2022.yaml, which cites the paper and its code for each. Choices that the
claims file and the paper leave open are marked ASSUMPTION here and in the notebook.
Choices that cannot change a result are marked STANDARD.
"""
import concurrent.futures as cf
import time
import zlib

import fsspec
import h5py
import numpy as np
import requests
from scipy import fft as sfft
from scipy.interpolate import CubicSpline

DATASET, VERSION = "crcns:ac-7", "unversioned"   # CRCNS keeps one copy; the notebook gives MD5 sums
BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/ac-7/live/"
RECS = ["R6_B10", "R6_B16", "R18_B12", "R32_B7"]
ECOG = {"R6_B10": "acquisition/Raw/ECoG", "R6_B16": "acquisition/ECoG",
        "R18_B12": "acquisition/ECoG", "R32_B7": "acquisition/ECoG"}
FS = 12207.03125          # Hz, the files' rate for the recordings
FR = 400                  # Hz, output rate of the spectral amplitudes (code, preprocess.py)
CFS = 2.6308 * 2 ** (np.arange(54) / 6)   # [S] bin centres (code, bands.py)
SDS = CFS / 8                             # [S] bin widths
COMPS = ["beta", "gamma", "high gamma", "ultra-high gamma", "tMuA"]
LIMS = [(10, 27), (30, 57), (65, 170), (180, 450), (500, 1100)]   # [B], Methods
CIDX = [np.where((CFS >= a) & (CFS <= b))[0] for a, b in LIMS]
K94 = 31                                  # the bin centred at 94 Hz
PRE, POST = 2, 22                         # samples kept around the 0 to 50 ms stimulus (+/-5 ms)
MUA_BANDS = [(500, 1100), (500, 5000)]    # [M](b): Methods, and preprocess.py
MUA_THR = [3, 4, 5]                       # ASSUMPTION: multiples of the noise SD


def seed(claim, extra=0):
    return zlib.crc32(b"baratham-2022/" + claim.encode()) + extra


# ---------------------------------------------------------------- reading
def get_range(name, start, n, tries=6):
    """Bytes [start, start + n) of a file in the bucket. Raises when it cannot be read."""
    err = None
    for k in range(tries):
        try:
            r = requests.get(BASE + "data/" + name + ".nwb", timeout=60,
                             headers={"Range": f"bytes={start}-{start + n - 1}"})
            r.raise_for_status()
            if len(r.content) != n:
                raise OSError("short read")
            return r.content
        except Exception as e:
            err = e
            time.sleep(1 + k)
    raise err


def open_nwb(name, block=2 ** 17):
    f = fsspec.open(BASE + "data/" + name + ".nwb", block_size=block, cache_type="blockcache",
                    cache_options={"maxblocks": 2000}).open()
    return h5py.File(f, "r")


def read_contiguous(name, h, path, threads=8):
    """A whole contiguous (unchunked) dataset, read with parallel range requests."""
    d = h[path]
    off, n, step = d.id.get_offset(), d.size * d.dtype.itemsize, 2 ** 23
    with cf.ThreadPoolExecutor(threads) as ex:
        b = b"".join(ex.map(lambda a: get_range(name, off + a, min(step, n - a)),
                            range(0, n, step)))
    return np.frombuffer(b, d.dtype).reshape(d.shape)


def marks_to_onsets(m, fs=FS, thr=0.5):
    """Onsets (s) from the mark track, by the rule of the code's wn_tokenize.py: upward
    crossings more than twice the 50 ms stimulus apart. Its threshold is set in a file that is
    not published; the mark is a pulse near 1 on a baseline near 0, so any value between
    gives the same onsets (shown in the notebook)."""
    o = np.where(np.diff((m > thr).astype(np.int8)) > 0)[0] + 1
    keep = [o[0]]
    for x in o[1:]:
        if x > keep[-1] + 0.1 * fs:
            keep.append(x)
    return np.array(keep) / fs


def load_meta(name):
    """Everything about a recording but the voltages: grid, chunk addresses, marks, trials."""
    h = open_nwb(name)
    p = ECOG[name]
    d = h[p + "/data"]
    el = h["general/extracellular_ephys/electrodes"]
    idx = h[p + "/electrodes"][:]
    out = dict(name=name, shape=d.shape, chunk=d.chunks[0], fs=float(h[p + "/starting_time"].attrs["rate"]),
               unit=d.attrs["unit"], x=el["x"][:][idx], y=el["y"][:][idx],
               location=[s.decode() if isinstance(s, bytes) else s for s in el["location"][:][idx]],
               pharmacology=h["general/pharmacology"][()], description=h["session_description"][()],
               has_subject="general/subject" in h, start=h["session_start_time"][()],
               has_trials="intervals/trials" in h)
    addr = np.zeros((int(np.ceil(d.shape[0] / d.chunks[0])), d.shape[1]), np.int64)
    d.id.chunk_iter(lambda s: addr.__setitem__((s.chunk_offset[0] // d.chunks[0], s.chunk_offset[1]),
                                               s.byte_offset))
    out["addr"] = addr
    m = read_contiguous(name, h, "stimulus/presentation/recorded_mark/data")[:, 0]
    out["onsets"] = marks_to_onsets(m)
    out["n_onsets_thr"] = {t: len(marks_to_onsets(m, thr=t)) for t in (0.25, 0.5, 0.75)}
    out["mark_range"] = (float(m.min()), float(m.max()))
    p = "stimulus/presentation/recorded_stim/data"
    out["stim_equals_mark"] = bool((read_contiguous(name, h, p)[:, 0] == m).all()) if p in h else None
    if out["has_trials"]:
        t = h["intervals/trials"]
        s = t["sb"][:] == b"s"
        out["t"] = t["start_time"][:][s]
        out["frq"] = t["frq"][:][s].astype(int)
        out["amp"] = t["amp"][:][s].astype(int)
        b = ~s
        out["baseline"] = (np.median(t["start_time"][:][b][1:-1] - out["t"][:b.sum() - 2]),
                           np.median(t["stop_time"][:][b][1:-1] - out["t"][:b.sum() - 2]))
    return out


def read_channel(meta, ch, threads=4):
    """One ECoG channel over the whole recording. A channel's chunks lie one after another in the
    file, so it is read as a few contiguous ranges."""
    a, nb = meta["addr"][:, ch], meta["chunk"] * 4
    assert (np.diff(a) >= nb).all()
    lo, hi = a[0], a[-1] + nb
    step = 2 ** 24
    with cf.ThreadPoolExecutor(threads) as ex:
        b = b"".join(ex.map(lambda s: get_range(meta["name"], int(s), int(min(step, hi - s))),
                            range(int(lo), int(hi), step)))
    x = np.concatenate([np.frombuffer(b, "<f4", meta["chunk"], int(o - lo)) for o in a])
    return x[:meta["shape"][0]]


# ---------------------------------------------------------------- spectra [S]
def fast_length(n):
    """A length holding a whole number of 400 Hz samples (12207.03125 Hz is 15625/512 times
    400 Hz) and quick to transform. The tail is padded with zeros."""
    return 15625 * sfft.next_fast_len(int(np.ceil(n / 15625)))


def notch(X, df):
    """60 Hz and harmonics, +/-1 Hz with a Hamming window (code, linenoise_notch.py)."""
    f = 60.0
    while f < df * (len(X) - 1):
        i = np.arange(int(np.floor((f - 1) / df)) + 1, int(np.ceil((f + 1) / df)))
        X[i] *= (1 - np.hamming(len(i))).astype("f4")
        f += 60
    return X


def band_amplitude(X, df, m400, k):
    """Amplitude in bin k at 400 Hz, from the one-sided spectrum X (spacing df Hz) of the whole
    signal. The code's filter is a Gaussian in frequency applied to the analytic signal; its
    magnitude is low-passed at 200 Hz by resampling in the frequency domain. Here only the
    band's own bins are transformed back, at a multiple of 400 Hz above the band's width,
    which gives the same magnitude."""
    c, s = CFS[k], SDS[k]
    q = 1 if c < 133 else 2 if c < 266 else 4 if c < 533 else 8
    n = m400 * q
    lo, hi = max(1, int((c - 6 * s) / df)), min(len(X) - 1, int((c + 6 * s) / df))
    i = np.arange(lo, hi + 1)
    g = np.exp(-((i * df - c) ** 2) / (2 * s * s))
    g /= g.sum()                          # scale only; every use divides by the baseline
    Y = np.zeros(n, np.complex64)
    Y[(i - lo) % n] = X[lo:hi + 1] * g
    a = np.abs(sfft.ifft(Y, overwrite_x=True))
    if q > 1:
        a = sfft.irfft(sfft.rfft(a)[:m400 // 2 + 1], m400) / q
    return a


def windows(onsets, a, b, n):
    i = np.rint(np.asarray(onsets) * FR).astype(int)[:, None] + np.arange(a, b)
    assert i.min() >= 0 and i.max() < n
    return i


def spike_counts(X, n, band, m400):
    """Upward crossings of |x| over multiples of the noise SD (median |x| / 0.6745) in the
    band-passed signal, counted in 2.5 ms bins, for each threshold in MUA_THR. The gain is that of
    an order 8 Butterworth band-pass (preprocess.py), applied without phase shift."""
    f = np.arange(len(X), dtype="f4") * (FS / n)
    lo, hi = band
    with np.errstate(divide="ignore", over="ignore"):
        g = 1 / np.sqrt(1 + ((f * f - lo * hi) / (np.maximum(f, 1e-6) * (hi - lo))) ** 16)
    x = np.abs(sfft.irfft(X * g.astype("f4"), n))
    sd = np.median(x) / 0.6745
    out = []
    for t in MUA_THR:
        up = x > t * sd
        e = np.where(up[1:] & ~up[:-1])[0] + 1
        out.append(np.bincount((e * (FR / FS) + 0.5).astype(int), minlength=m400 + 1)[:m400])
    return out


def analyse_channel(x, onsets, cond, do_mua=True, do_notch=False, notch_too=False):
    """Reduce one channel to what the claims use.

    Returns: bl_mean, bl_sd per bin, baseline 100 to 300 ms after onset [Z]; bl2_mean, bl2_sd, the same
    for 100 to 180 ms, the baseline rows stored in R18_B12 and R32_B7; avg, the mean z-score
    for each of the 240 tones, -5 to 55 ms, 54 bins; per trial, for the five components of [B]:
    r20, the maximum 10 to 20 ms after onset [F], rpk, the mean +/-5 ms around the channel's
    peak time [P], taken from its high gamma averaged over all trials; hg50, the maximum of high
    gamma during the stimulus, and hg50_b2, the same against the second baseline; the same r20 and
    rpk for thresholded activity [M](b); and silent5, the share of trials in which high gamma
    exceeds 5 in a 50 ms window of silence, 150 to 200 ms after onset; and hgt, the time course of high
    gamma from -5 to 55 ms averaged over each of eight successive blocks of 600 trials. notch_too: also
    avg_n, bln_mean and bln_sd, computed after the 60 Hz notch of the code."""
    n = fast_length(len(x))
    m = int(round(n * FR / FS))
    df = FS / n
    sd_raw = float(x.std())
    X = sfft.rfft(np.concatenate([x - x.mean(), np.zeros(n - len(x), "f4")]).astype("f4"))
    if do_notch:
        X = notch(X, df)
    count = np.bincount(cond, minlength=240)[:, None]
    W = windows(onsets, -PRE, POST + 1, m)
    B = windows(onsets, 40, 120, m)
    nt = len(onsets)
    Z = np.empty((nt, PRE + POST + 1, 54), "f4")
    mu, sd, mu2, sd2 = np.empty((4, 54))
    hg2, quiet = np.zeros((nt, 21)), np.zeros((nt, 21))
    for k in range(54):
        a = band_amplitude(X, df, m, k)
        b = a[B]
        mu[k], sd[k] = b.mean(dtype="f8"), b.std(dtype="f8")
        mu2[k], sd2[k] = b[:, :32].mean(dtype="f8"), b[:, :32].std(dtype="f8")
        w = a[W]
        Z[:, :, k] = (w - mu[k]) / sd[k]
        if k in CIDX[2]:
            hg2 += (w[:, PRE:PRE + 21] - mu2[k]) / sd2[k] / len(CIDX[2])
            quiet += (b[:, 20:41] - mu[k]) / sd[k] / len(CIDX[2])
    C = np.stack([Z[:, :, i].mean(2) for i in CIDX], 2)
    avg = np.zeros((240, Z.shape[1], 54), "f4")
    np.add.at(avg, cond, Z)
    avg /= count[:, None]
    hg = C[:, PRE:PRE + 21, 2]
    pk = PRE + int(hg.mean(0).argmax())
    out = dict(bl_mean=mu, bl_sd=sd, bl2_mean=mu2, bl2_sd=sd2, hg50_b2=hg2.max(1),
               silent5=float((quiet.max(1) > 5).mean()), avg=avg, r20=C[:, PRE + 4:PRE + 9].max(1),
               rpk=C[:, pk - 2:pk + 3].mean(1), hg50=hg.max(1), pk=pk - PRE, sd_raw=sd_raw,
               hgt=np.stack([b.mean(0) for b in np.array_split(C[:, :, 2], 8)]))
    # SE over the trials of each tone at that tone's own peak time, for the best tones
    out["se"] = np.zeros((240, 54), "f4")
    pc = PRE + avg[:, PRE:PRE + 21][:, :, CIDX[2]].mean(2).argmax(1)
    for c in range(240):
        t = Z[cond == c][:, pc[c] - 2:pc[c] + 3].mean(1)
        out["se"][c] = t.std(0, ddof=1) / np.sqrt(len(t))
    if do_mua:
        r, p, tot = [], [], []
        for band in MUA_BANDS:
            for cnt in spike_counts(X, n, band, m):
                b = cnt[B]
                s = b.std()
                z = (cnt[W] - b.mean()) / s if s > 0 else np.full(W.shape, np.nan)
                r.append(z[:, PRE + 4:PRE + 9].max(1))
                p.append(z[:, pk - 2:pk + 3].mean(1))
                tot.append(cnt.sum() / (len(x) / FS))
        out["mua20"], out["muapk"] = np.stack(r, 1).astype("f4"), np.stack(p, 1).astype("f4")
        out["mua_rate"] = np.array(tot)
    if notch_too:
        X = notch(X, df)
        an, mn, sn = np.zeros_like(avg), np.empty(54), np.empty(54)
        for k in range(54):
            a = band_amplitude(X, df, m, k)
            mn[k], sn[k] = a[B].mean(dtype="f8"), a[B].std(dtype="f8")
            y = np.zeros((240, Z.shape[1]))
            np.add.at(y, cond, (a[W] - mn[k]) / sn[k])
            an[:, :, k] = y / count
        out.update(avg_n=an, bln_mean=mn, bln_sd=sn)
    return out


def job(args):
    meta, ch, onsets, cond, kw = args
    return ch, analyse_channel(read_channel(meta, ch), onsets, cond, **kw)


# ---------------------------------------------------------------- tuning [F] [T] [A] [Q]
def fras(resp, cond):
    """Frequency response area of each channel and measure: channels x measures x 30 x 8 [F]."""
    nc, _, nk = resp.shape
    n = np.bincount(cond, minlength=240)
    return np.stack([[np.bincount(cond, resp[i, :, k], 240) / n for k in range(nk)]
                     for i in range(nc)]).reshape(nc, nk, 30, 8)


def inflection(g, how):
    """[A]: the inflection point a_b of the response-amplitude function g, on the axis 0 (softest) to 7
    (loudest), where its second derivative is zero (Eq. 3). On eight points this is a reading:
    first: the softest zero of the second derivative of the cubic spline through the points;
    discrete: the softest sign change of the second difference, linearly interpolated;
    steepest: the steepest rise, the largest first difference refined by a parabola over its
    neighbours (at the edge the second derivative need not be zero there).
    ASSUMPTION: first is adopted. It is Eq. 3 as written, exists for nearly every electrode, and
    leaves about the share of electrodes at each attenuation that the paper's numbers give (Methods:
    206 at -50 dB, 289 at -30 dB, 299 from -20 dB). nan when there is no such point."""
    if how == "first":
        r = CubicSpline(np.arange(8), g).derivative(2).roots(extrapolate=False)
        r = r[np.isfinite(r) & (r >= 0) & (r <= 7)]
        return r[0] if len(r) else np.nan
    if how == "discrete":
        d = np.diff(g, 2)
        i = np.flatnonzero(d[:-1] * d[1:] < 0)
        return 1 + i[0] + d[i[0]] / (d[i[0]] - d[i[0] + 1]) if len(i) else np.nan
    d = np.diff(g)
    i = int(d.argmax())
    den = d[i - 1] - 2 * d[i] + d[i + 1] if 0 < i < 6 else 0
    return i + 0.5 + (0.5 * (d[i - 1] - d[i + 1]) / den if den < 0 else 0)


def boundary(fra, how, scale):
    """[A]: threshold B(f) on the amplitude axis 0 to 7 (Eq. 4). scale a: the normalized height spans a_b
    to the loudest amplitude; b: it spans the whole range of amplitudes, and what falls outside
    the FRA is removed (nan)."""
    g = fra.mean(1)
    if not np.isfinite(g).all() or np.ptp(g) == 0:
        return np.full(30, np.nan)
    ab = inflection(fra.mean(0), how)
    norm = (g.max() - g) / np.ptp(g)
    B = ab + norm * ((7 - ab) if scale == "a" else 7)
    return np.where(B > 7, np.nan, B)


def best_frequency(B, lf, weight, average):
    """Eq. 6 [Q]. weight a: height of the responsive region above the boundary; b: B(f) itself, in
    amplitude steps. average i: in Hz; ii: in octaves. Returns kHz."""
    if not np.isfinite(B).any():
        return np.nan
    w = np.nan_to_num(7 - B if weight == "a" else B)
    if w.sum() <= 0:
        return np.nan
    v = 2 ** lf if average == "i" else lf
    m = (v * w).sum() / w.sum()
    return (m if average == "i" else 2 ** m) / 1000


def bandwidth(B, lf):
    """Full width at half maximum (octaves) of the responsive region 7 - B(f) around its maximum,
    with linear interpolation; it stops at the lowest and highest tones."""
    if not np.isfinite(B).any():
        return np.nan
    h = np.nan_to_num(7 - B)
    p = int(h.argmax())
    t = h[p] / 2
    lo = hi = p
    while lo > 0 and h[lo - 1] >= t:
        lo -= 1
    while hi < len(h) - 1 and h[hi + 1] >= t:
        hi += 1
    a = lf[lo] - ((h[lo] - t) / (h[lo] - h[lo - 1]) * (lf[lo] - lf[lo - 1]) if lo > 0 else 0)
    b = lf[hi] + ((h[hi] - t) / (h[hi] - h[hi + 1]) * (lf[hi + 1] - lf[hi]) if hi < len(h) - 1 else 0)
    return b - a


# ---------------------------------------------------------------- linear model [G]
N_BOOT, N_LAMBDA, EPS = 24, 48, 1e-3      # ASSUMPTION: defaults of pyuoi 1.1.1, see uoi_lasso


def splits(n, rng):
    """One 10% test set and, in the other 90%, the resamples of UoI: N_BOOT for selection (90% of the
    rows each) and N_BOOT for estimation (8/9 train, 1/9 validation, so 80-10-10 overall)."""
    p = rng.permutation(n)
    test, dev = p[:n // 10], p[n // 10:]
    sel = [rng.choice(dev, len(dev) // 10, replace=False) for _ in range(N_BOOT)]
    est = [rng.choice(dev, len(dev) // 9, replace=False) for _ in range(N_BOOT)]
    return test, dev, sel, est


def moments(Y, test, dev, sel, est):
    """Cross products of the standardized responses, for each resample: Y is trials x channels."""
    Y = (Y - Y[dev].mean(0)) / Y[dev].std(0)
    G = Y[dev].T @ Y[dev]
    out = lambda i: Y[i].T @ Y[i]
    v = [out(i) for i in est]
    T = Y[test] - Y[test].mean(0)
    return [G - out(i) for i in sel], [G - a for a in v], v, T.T @ T, G


def uoi_lasso(M, t, reg):
    """UoI Lasso (Bouchard et al., 2017) of channel t on channels reg, no intercept, written on the
    cross products because the authors' package pyuoi does not build on this Python. The settings are
    the defaults of pyuoi 1.1.1, by the same laboratory: 24 selection and 24 estimation resamples,
    48 penalties down to 1e-3 of the largest, a support kept only when every selection resample has
    it, least squares on each support, the support with the best validation R2 in each estimation
    resample, and the median of those estimates. Returns the weights and R2 on the test set."""
    from sklearn.linear_model import lars_path_gram
    S, E, V, T, G = M
    top = np.abs(G[reg, t]).max()
    lam = top * np.logspace(0, np.log10(EPS), N_LAMBDA)
    keep = np.ones((N_LAMBDA, len(reg)), bool)
    f = 0.9                               # the resamples hold 90% of the rows
    for g in S:
        a, _, co = lars_path_gram(g[reg, t].copy(), g[np.ix_(reg, reg)].copy(), n_samples=1,
                                  alpha_min=lam[-1] * f, method="lasso")
        a, co = a[::-1], co[:, ::-1]
        j = np.clip(np.searchsorted(a, lam * f), 1, len(a) - 1)
        w = np.clip((lam * f - a[j - 1]) / np.maximum(a[j] - a[j - 1], 1e-12), 0, 1)
        keep &= (np.abs(co[:, j - 1] * (1 - w) + co[:, j] * w) > 1e-10).T
    sup = np.unique(keep, axis=0)
    est = np.zeros((N_BOOT, len(reg)))
    for b in range(N_BOOT):
        best = -np.inf
        A, c = E[b][np.ix_(reg, reg)], E[b][reg, t]
        Av, cv, yy = V[b][np.ix_(reg, reg)], V[b][reg, t], V[b][t, t]
        for s in sup:
            i = np.flatnonzero(s)
            be = np.linalg.solve(A[np.ix_(i, i)], c[i]) if len(i) else np.zeros(0)
            r2 = 1 - (yy - 2 * be @ cv[i] + be @ Av[np.ix_(i, i)] @ be) / yy
            if r2 > best:
                best = r2
                est[b] = 0
                est[b, i] = be
    be = np.median(est, 0)
    yy = T[t, t]
    return be, 1 - (yy - 2 * be @ T[reg, t] + be @ T[np.ix_(reg, reg)] @ be) / yy


def fit_component(args):
    """Fit every target of one recording and component. Y: trials x channels; reg: channels allowed as
    regressors; targets: channels to explain. Returns weights (targets x channels) and test R2. A
    channel that was a regressor and was not selected has weight 0. One that was not offered to the
    model has no weight: it is nan, as is the target."""
    import warnings
    from threadpoolctl import threadpool_limits
    # near-identical channels make the lasso path drop a duplicate regressor, with a warning each time
    warnings.filterwarnings("ignore", module="sklearn.linear_model")
    Y, reg, targets, sp = args
    nc = Y.shape[1]
    W, R2 = np.full((nc, nc), np.nan), np.full(nc, np.nan)
    y = np.nan_to_num(Y)
    varies = np.isfinite(Y).all(0) & (np.ptp(y[sp[1]], axis=0) > 0)
    testable = np.ptp(y[sp[0]], axis=0) > 0
    with threadpool_limits(1), np.errstate(invalid="ignore", divide="ignore"):
        M = moments(Y.astype("f8"), *sp)
        for t in targets:
            if not (varies[t] and testable[t]):   # no event in the responses: R2 undefined, left nan
                continue
            r = np.array([i for i in reg if i != t and varies[i]])
            W[t, r], R2[t] = uoi_lasso(M, t, r)
    return W, R2


def fit_models(resp, tuned, reading, sd, pool):
    """[G] for one component in all recordings. resp: recording -> channels x trials; tuned: recording ->
    channels. reading a: regressors tuned in the component; b: all other electrodes. One
    generator draws each recording's splits, so every component gets the same ones."""
    rng = np.random.default_rng(sd)
    jobs, keys = [], []
    for n in RECS:
        sp = splits(resp[n].shape[1], rng)
        tu = np.flatnonzero(tuned[n])
        for part in np.array_split(tu, int(np.ceil(len(tu) / 16))) if len(tu) >= 2 else []:
            jobs.append((resp[n].T, tu if reading == "a" else np.arange(len(tuned[n])), part, sp))
            keys.append((n, part))
    out = {}
    for (n, part), (W, R2) in zip(keys, pool.map(fit_component, jobs)):
        w, r2 = out.setdefault(n, (np.full_like(W, np.nan), np.full_like(R2, np.nan)))
        w[part], r2[part] = W[part], R2[part]
    return out


def tuned_sets(f, mode, sd):
    """[T] for one measure, f: channels x 30 x 8. The SD over frequency of the FRA averaged over
    amplitudes against the 95th percentile of the same SD in 100 shuffles. mode a: all entries
    shuffled together; b: along frequency within each amplitude, then along amplitude within
    each frequency. The second step of b cannot change the statistic, which averages over
    amplitudes, so b is in effect a shuffle along frequency within each amplitude."""
    rng = np.random.default_rng(sd)
    ok = np.isfinite(f).all((1, 2))
    x = np.broadcast_to(np.nan_to_num(f).astype("f4"), (100,) + f.shape)
    if mode == "a":
        x = rng.permuted(x.reshape(100, len(f), 240), axis=2).reshape(x.shape)
    else:
        x = rng.permuted(rng.permuted(x, axis=2), axis=3)
    return ok & (f.mean(2).std(1) > np.percentile(x.mean(3).std(2), 95, axis=0))


# ---------------------------------------------------------------- simulations
RATES = [20, 23, 26, 29, 32, 38, 44]
SIMS = [f"ampl_vary_{r}hz" for r in RATES] + ["simulation_ecp_layers", "simulation_ecp_slices"]


def load_simulation(name):
    """The surface electrode's potential in full (Raw) and by sub-population, the trials table, and
    the amplitudes the authors stored for Raw."""
    h = open_nwb(name)
    out = dict(parts={})
    for k in h["acquisition"]:
        g = h[f"acquisition/{k}/ECoG"]
        d = g["data"]
        x = np.frombuffer(get_range(name, d.id.get_offset(), d.size * 8), "<f8")
        out["rate"], out["unit"] = float(g["starting_time"].attrs["rate"]), d.attrs["unit"]
        if k == "Raw":
            out["raw"] = x
        else:
            out["parts"][k] = x
    t = h["intervals/trials"]
    s = t["sb"][:] == b"s"
    out["t"], out["stop"] = t["start_time"][:][s], t["stop_time"][:][s]
    out["b0"], out["b1"] = t["start_time"][:][~s], t["stop_time"][:][~s]
    out["stored"] = h["processing/Hilb_54bands/ECoG/data"][:, 0, :]
    return out


def fourier_resample(x, m):
    X = sfft.fft(x)
    n = min(m, len(x))
    Y = np.zeros(m, complex)
    Y[:(n + 1) // 2] = X[:(n + 1) // 2]
    Y[-((n - 1) // 2):] = X[-((n - 1) // 2):]
    return sfft.ifft(Y).real * m / len(x)


def sim_amplitude(x, rate, first=3200):
    """[S] for simulated signals, step by step as the code does it: resample to 3200 Hz
    (preprocess_layers.sh), Gaussian filters, magnitude, resample to 400 Hz."""
    y = fourier_resample(x, int(np.ceil(len(x) * first / rate)))
    X, f = sfft.fft(y), sfft.fftfreq(len(y), 1 / first)
    h = np.where(f > 0, 2.0, 0.0)
    h[0] = 1
    out = []
    for c, s in zip(CFS, SDS):
        g = np.exp(-(np.abs(f) - c) ** 2 / (2 * s * s))
        out.append(fourier_resample(np.abs(sfft.ifft(X * h * g / g.sum())),
                                    int(np.ceil(len(y) * FR / first))))
    return np.stack(out, 1)


def sim_baseline(A, onsets, stored=None):
    """Mean and SD per bin over the silence, 100 to 1000 ms after onset [Z]. The last stimulus is left
    out: its silence is cut by the end of the run, where the filters also wrap the transient at
    the start of the run around. stored: (start, stop) times to use instead."""
    if stored is None:
        i = windows(onsets[:-1], 40, 400, len(A)).ravel()
    else:
        i = np.concatenate([np.arange(round(a * FR), round(b * FR)) for a, b in zip(*stored)])
    return A[i].mean(0), A[i].std(0)


def hg_peak(W):
    """Sample of the high gamma peak within 0 to 50 ms; W: trials x samples (from -5 ms) x bins."""
    return int(W[:, PRE:PRE + 21][:, :, CIDX[2]].mean((0, 2)).argmax())


def around(W, pk, half=2):
    return W[:, PRE + pk - half:PRE + pk + half + 1].mean(1)


# ---------------------------------------------------------------- loading everything
def load_all(pool):
    """Metadata, then every channel of every recording reduced by analyse_channel."""
    meta = dict(zip(RECS, pool.map(load_meta, RECS)))
    seq = meta["R18_B12"]
    F = np.unique(seq["frq"])
    cond = np.searchsorted(F, seq["frq"]) * 8 + seq["amp"] - 1
    jobs = [(meta[n], ch, meta[n]["onsets"], cond, dict(notch_too=n == "R32_B7")) for n in RECS for ch in range(meta[n]["shape"][1])]
    D = {n: {} for n in RECS}
    for (m, ch, *_), (_, r) in zip(jobs, pool.map(job, jobs)):
        for k, v in r.items():
            D[m["name"]].setdefault(k, []).append(v)
    return meta, F, cond, {n: {k: np.stack(v) for k, v in d.items()} for n, d in D.items()}


_X = {}


def _variant(args):
    ch, onsets, cond, kw = args
    x = _X["x"][ch]
    if _X["car"] is not None:
        x = x - _X["car"]
    r = analyse_channel(x, onsets, cond, do_mua=False, **kw)
    return r["avg"], r["r20"], r["hg50"], r["bl_mean"], r["bl_sd"]


def preprocessing_variants(meta, cond):
    """One recording with the code's options (preprocess.py): 60 Hz notch as it runs, and the common
    average (the middle 95% of channels) actually subtracted. Holds the recording in memory once
    (4.6 GB for 64 channels), shared with forked workers."""
    import multiprocessing as mp
    nc, n = meta["shape"][1], meta["shape"][0]
    x = np.empty((nc, n), "f4")
    with cf.ThreadPoolExecutor(4) as ex:
        for ch, v in enumerate(ex.map(lambda c: read_channel(meta, c), range(nc))):
            x[ch] = v
    k = int(np.ceil(nc * 0.05 / 2))
    car = np.concatenate([np.sort(x[:, i:i + 500000], axis=0)[k:-k].mean(0) for i in range(0, n, 500000)])
    out = {}
    for name, c, kw in (("60 Hz notch", None, dict(do_notch=True)), ("common average subtracted", car, {})):
        _X.update(x=x, car=c)
        with mp.get_context("fork").Pool(4) as p:
            r = p.map(_variant, [(ch, meta["onsets"], cond, kw) for ch in range(nc)], chunksize=1)
        out[name] = [np.stack(v) for v in zip(*r)]
    _X.clear()
    return out
