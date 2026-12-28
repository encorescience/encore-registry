"""Loading and measures for OPENNEURO:ds004015, the cEEGrid data of Holtze et al. (2022).

The names PREP, ASR, DECODE, ISC and ENTROPY are those of claims/holtze-2022.yaml, whose header gives each
method and the passage of the paper or its code it comes from. "Code" below is the paper's MATLAB code,
https://github.com/BjoernHoltze/EarEEGAuditoryAttentionMeasures at commit 95debb0 (files cited without their
prefix bjh_). The code calls three toolboxes, whose algorithms are written again here in Python from their
sources:

- clean_rawdata 2.4 (https://github.com/sccn/clean_rawdata at commit 718fa3c, the last whose plugin file says
  2.4): clean_drifts, clean_windows, asr_calibrate, asr_process, clean_channels, with the defaults of
  clean_artifacts (reference windows: at most 7.5% of channels above 5.5 SD, no lower limit; 64 MB of memory,
  which sets the block sizes).
- firfilt and pop_resample of EEGLAB 2020.0: windowed sinc filters, applied once and centred, with each block
  padded with its first and last sample. eeg_epoch2continuous puts a boundary between blocks, so filters and
  resampling run within blocks; clean_rawdata ignores boundaries and runs over the concatenated blocks.
- mTRF-Toolbox 2.1 (https://github.com/mickcrosse/mTRF-Toolbox at tag v2.1): mTRFattncrossval, mTRFtrain,
  mTRFpredict. Correlations and errors are computed from covariance matrices, which gives the same numbers.

pmtm is MATLAB's multitaper spectrum with adaptive weights (Thomson 1982; Percival and Walden 1993, 7.4).
"""
import ctypes
import io
import json
import multiprocessing
import urllib.request
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numba
import numpy as np
import pandas as pd
import scipy.io
import scipy.io.wavfile
from numba.extending import get_cython_function_address
from scipy import fft as sfft
from scipy import linalg, signal, special, stats
from scipy.interpolate import PchipInterpolator
from threadpoolctl import threadpool_limits

DATASET = "ds004015"
VERSION = "1.0.2"          # doi:10.18112/openneuro.ds004015.v1.0.2
PAPER = "holtze-2022"
FS = 500                   # Hz
N_REC = 18                 # channels in the files, float32, interleaved
PRE, POST = 5, 605         # s around the block onset (01_AAD_01)
BLOCK = (PRE + POST) * FS  # samples per block
DELAY_MS = {"jaeger2020": 54, "holtze2021": 70}  # Methods, Preprocessing; for reading (b) of D1
STUDIES = {"jaeger2020": "Jaeger", "holtze2021": "Holtze"}


def seed(claim, offset=0):
    """The claim's seed (docs/protocol.md, Author, step 3)."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + offset


# ---------------------------------------------------------------- reading the snapshot

def _open(url, headers=None, tries=5):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers or {}), timeout=120) as r:
                return r.read()
        except OSError:
            if k == tries - 1:
                raise


def list_files(version=VERSION):
    """Every file of a snapshot, by name."""
    query = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
             % (DATASET, version))
    request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=120) as r:
        files = json.load(r)["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files}


def eeg_name(sub, suffix):
    return f"{sub}/eeg/{sub}_task-AttendedSpeakerParadigmcEEGridAttention_{suffix}"


def read(files, name):
    return _open(files[name]["urls"][0])


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(read(files, name)), sep="\t")


def read_mat(files, name):
    return scipy.io.loadmat(io.BytesIO(read(files, name)), squeeze_me=True)


def read_samples(files, sub, start, stop):
    """Samples start to stop (0-based) of a recording, as samples by channels, in microvolts."""
    url = files[eeg_name(sub, "eeg.fdt")]["urls"][0]
    raw = _open(url, {"Range": f"bytes={start * N_REC * 4}-{stop * N_REC * 4 - 1}"})
    x = np.frombuffer(raw, "<f4").reshape(-1, N_REC)
    if len(x) != stop - start:
        raise ValueError(f"{sub}: asked for {stop - start} samples, got {len(x)}")
    return x


def load_metadata(files):
    """participants.tsv, the events and channel names of every recording, and the envelopes."""
    people = read_tsv(files, "participants.tsv").set_index("participant_id")
    with ThreadPoolExecutor(8) as pool:
        events = dict(zip(people.index, pool.map(lambda s: read_tsv(files, eeg_name(s, "events.tsv")), people.index)))
        channels = dict(zip(people.index, pool.map(
            lambda s: read_tsv(files, eeg_name(s, "channels.tsv")).name.tolist(), people.index)))
        names = [(a, b) for a in (1, 2) for b in range(1, 6)]
        env = dict(zip(names, pool.map(
            lambda k: read_mat(files, "stimuli/Mirkovic2016_%d_%d.mat" % k)["env_resampled"], names)))
    return people, events, channels, env


def load_blocks(files, sub, onsets, channels):
    """PREP: 16 channels by blocks by samples, linked-mastoid reference (01_AAD_01_select_and_reref)."""
    with ThreadPoolExecutor(3) as pool:
        raw = list(pool.map(lambda o: read_samples(files, sub, o - PRE * FS, o + POST * FS), onsets))
    x = np.stack(raw).astype(float)
    x -= x[:, :FS // 2 + 1].mean(1, keepdims=True)       # -5000 to -4500 ms
    x -= 0.5 * x[:, :, [channels.index("L04b")]]
    keep = [i for i, c in enumerate(channels) if c not in ("L04b", "L04a")]
    return x[:, :, keep].transpose(2, 0, 1), [channels[i] for i in keep]


# ---------------------------------------------------------------- ASR (clean_rawdata 2.4)

def _design_fir(n, f, a, nfft, w):
    grid = PchipInterpolator(np.round(np.asarray(f) * nfft), a)(np.arange(nfft + 1))
    spec = grid * np.exp(-0.5j * n * np.pi * np.arange(nfft + 1) / nfft)
    b = np.fft.ifft(np.concatenate([spec, np.conj(spec[-2:0:-1])])).real
    return b[:n + 1] * w


def _filtfilt_fast(b, x):
    """Zero-phase FIR filter along the last axis, with the ends reflected about their value."""
    w = len(b)
    y = np.concatenate([2 * x[..., :1] - x[..., w:0:-1], x, 2 * x[..., -1:] - x[..., -2:-w - 2:-1]], -1)
    n = y.shape[-1]
    nfft = sfft.next_fast_len(n + w - 1, real=True)
    spec = sfft.rfft(b, nfft)
    for _ in range(2):
        y = sfft.irfft(sfft.rfft(y, nfft) * spec, nfft)[..., :n][..., ::-1]
    return y[..., w:-w]


def clean_drifts(x, band=(0.25, 0.75), atten=80):
    lo, hi = 2 * band[0] / FS, 2 * band[1] / FS
    n = int(np.floor((atten - 7.95) / (2 * np.pi * 2.285 * (hi - lo)) + 0.5)) + 1
    n += 1 - n % 2
    w = np.kaiser(n, 0.1102 * (atten - 8.7))
    nfft = max(512, 2 ** int(np.ceil(np.log2(n - 1))))
    return _filtfilt_fast(_design_fir(n - 1, [0, lo, hi, 1], [0, 0, 1, 1], nfft, w), x)


_BETAS = 1.7 + 0.15 * np.arange(13)


def _round(v):
    return np.floor(np.asarray(v) + 0.5).astype(int)


def fit_eeg_distribution(x, min_clean=0.25, max_dropout=0.1, quants=(0.022, 0.6), step=0.01):
    """Mean and SD of the clean part of a distribution of window amplitudes (truncated generalized Gaussian)."""
    x = np.sort(x)
    n = len(x)
    q = np.array(quants)
    bounds, scale = [], []
    for b in _BETAS:
        bounds.append(np.sign(q - 0.5) * special.gammaincinv(1 / b, np.sign(q - 0.5) * (2 * q - 1)) ** (1 / b))
        scale.append(b / (2 * special.gamma(1 / b)))
    width = q[1] - q[0]
    starts = _round(n * (q[0] + step * np.arange(int(round(max_dropout / step)) + 1)))
    grid = x[np.arange(_round(n * width))[:, None] + starts]
    first = grid[0]
    grid = grid - first
    best = np.inf
    n_width = int(np.floor((width - min_clean * width) / step + 1e-9)) + 1
    for m in _round(n * (width - step * np.arange(n_width))):
        nbins = int(_round(3 * np.log2(1 + m / 2)))
        h = grid[:m] * (nbins / grid[m - 1])
        counts = np.empty((nbins, h.shape[1]))
        for c in range(h.shape[1]):
            edge = np.searchsorted(h[:, c], np.arange(nbins), side="left")
            counts[:, c] = np.diff(np.append(edge, m))
        logq = np.log(counts + 0.01)
        for b, bd, sc in zip(_BETAS, bounds, scale):
            p = np.exp(-np.abs(bd[0] + (np.arange(nbins) + 0.5) / nbins * (bd[1] - bd[0])) ** b) * sc
            p /= p.sum()
            kl = (p[:, None] * (np.log(p)[:, None] - logq)).sum(0) + np.log(m)
            i = int(kl.argmin())
            if kl[i] < best:
                best, beta, bd_opt = kl[i], b, bd
                lo, hi = first[i], first[i] + grid[m - 1, i]
    alpha = (hi - lo) / (bd_opt[1] - bd_opt[0])
    return lo - bd_opt[0] * alpha, np.sqrt(alpha ** 2 * special.gamma(3 / beta) / special.gamma(1 / beta))


def _window_rms(x, n, step):
    offsets = _round(np.arange(1, x.shape[-1] - n + 1e-9, step)) - 1
    total = np.concatenate([np.zeros((len(x), 1)), np.cumsum(x ** 2, 1)], 1)
    return np.sqrt((total[:, offsets + n] - total[:, offsets]) / n), offsets


def clean_window_mask(x, max_bad=0.075, limit=5.5):
    """Samples of the windows used to calibrate ASR (clean_windows)."""
    n = FS
    rms, offsets = _window_rms(x, n, n * (1 - 0.66))
    z = []
    for r in rms:
        mu, sd = fit_eeg_distribution(r)
        z.append((r - mu) / sd)
    z = np.sort(np.array(z), 0)
    mask = np.ones(x.shape[1], bool)
    for o in offsets[z[len(x) - 1 - int(_round(len(x) * max_bad))] > limit]:
        mask[o:o + n] = False
    return mask


# The Yule-Walker spectral weighting for 500 Hz stored in asr_calibrate.m
_YW_B = np.array([2.3133520086975823, -11.9471223009159130, 29.1067166493384340, -43.7550171007238190,
                  44.3385767452216370, -30.9965523846388000, 14.6209883020737190, -4.2743412400311449,
                  0.5982553583777899])
_YW_A = np.array([1.0000000000000000, -4.6893329084452580, 10.5989986701080210, -14.9691518101365230,
                  14.3320358399731820, -9.4924317069169977, 4.2425899618982656, -1.1715600975178280,
                  0.1538048427717476])


def _geometric_median(x, tol=1e-5, max_iter=500):
    y = np.median(x, 0)
    for _ in range(max_iter):
        w = 1 / np.sqrt(((x - y) ** 2).sum(1))
        old, y = y, (x * w[:, None]).sum(0) / w.sum()
        if np.linalg.norm(y - old) / np.linalg.norm(y) < tol:
            break
    return y


def asr(x, cutoff=10, memory=64):
    """Artifact subspace reconstruction of high-pass filtered data (channels by samples).

    memory (MB) sets the block lengths of calibration and processing: 64 in version 2.4; earlier versions took the
    computer's free memory. Returns the data and the share of samples used for calibration."""
    c, s = x.shape
    mask = clean_window_mask(x)
    ref = x[:, mask]
    # calibration (asr_calibrate)
    sr = ref.shape[1]
    size = max(10, int(np.ceil(c * c * sr * 8 * 3 * 2 / (memory * 2 ** 21))))
    y, zi = signal.lfilter(_YW_B, _YW_A, ref, axis=1, zi=np.zeros((c, len(_YW_A) - 1)))
    n_u = len(range(0, sr, size))
    padded = np.concatenate([y, np.repeat(y[:, -1:], n_u * size - sr, 1)], 1).reshape(c, n_u, size)
    u = np.einsum("ink,jnk->nij", padded, padded, optimize=True).reshape(n_u, -1) / size
    m = linalg.sqrtm(_geometric_median(u).reshape(c, c)).real
    _, v = np.linalg.eigh((m + m.T) / 2)
    n = FS // 2
    rms, _ = _window_rms(v.T @ y, n, n * (1 - 0.66))
    limits = np.array([(lambda f: f[0] + cutoff * f[1])(fit_eeg_distribution(r)) for r in rms])
    t = limits[:, None] * v.T
    # processing (asr_process), window 0.5 s, step 0.25 s, at most 66% of dimensions
    p, step = n // 2, int(np.floor(FS * 0.5 / 2))
    max_dims = int(_round(c * 0.66))
    data = np.concatenate([x, 2 * x[:, -1:] - x[:, -2:-p - 2:-1]], 1)
    s = data.shape[1]
    data = np.concatenate([2 * data[:, :1] - data[:, p:0:-1], data], 1)
    splits = int(np.ceil((c * c * s * 64 + c * c * 8 * s / step + c * s * 16 + s * 40)
                         / (memory * 1024 * 1024 - c * c * p * 24)))
    f, _ = signal.lfilter(_YW_B, _YW_A, data[:, p:], axis=1, zi=zi)
    f = np.concatenate([np.zeros((c, n)), f], 1)
    keep_low = np.arange(1, c + 1) < c - max_dims
    last_r, last_trivial, first = np.eye(c), True, True
    for i in range(splits):
        a, b = (i * s) // splits, min(s, ((i + 1) * s) // splits)
        length = b - a
        updates = np.minimum(np.arange(step, length + step, step), length)
        if first:
            updates, first = np.concatenate([[1], updates]), False
        covs = np.stack([(lambda w: w @ w.T / n)(f[:, a + k:a + k + n]) for k in updates])
        d_all, v_all = np.linalg.eigh(covs)
        ok = (d_all < ((t @ v_all) ** 2).sum(1)) | keep_low
        last_n = 0
        for j, k in enumerate(updates):
            trivial = ok[j].all()
            r = np.eye(c) if trivial else (m @ np.linalg.pinv(ok[j][:, None] * (v_all[j].T @ m)) @ v_all[j].T)
            if (not trivial or not last_trivial) and k > last_n:
                blend = (1 - np.cos(np.pi * np.arange(1, k - last_n + 1) / (k - last_n))) / 2
                seg = data[:, a + last_n:a + k]
                data[:, a + last_n:a + k] = blend * (r @ seg) + (1 - blend) * (last_r @ seg)
            last_n, last_r, last_trivial = k, r, trivial
    return data[:, p:p + x.shape[1]], mask.mean()


def _spline_weights(src, dest, lam=1e-5, order=4, n_max=500):
    """Spherical spline interpolation from src to dest (3 by points)."""
    src, dest = src / np.linalg.norm(src, axis=0), dest / np.linalg.norm(dest, axis=0)
    n = np.arange(1, n_max + 1)
    coef = np.concatenate([[0], (2 * n + 1) / (n * n + n) ** order / (4 * np.pi)])

    def g(cosines):
        return np.polynomial.legendre.legval(cosines, coef)
    k = src.shape[1]
    system = np.ones((k + 1, k + 1))
    system[:k, :k] = g(src.T @ src) + lam * np.eye(k)
    system[k, k] = 0
    return np.hstack([g(dest.T @ src), np.ones((dest.shape[1], 1))]) @ np.linalg.pinv(system)[:, :k]


def bad_channels(x, positions, rng, min_corr=0.6, noise_limit=100, window=5, max_broken=0.4, samples=50, subset=0.25):
    """clean_channels on high-pass filtered data. Returns the flags and the share of windows below min_corr."""
    c, s = x.shape
    b = _design_fir(100, [0, 90 / FS, 100 / FS, 1], [1, 1, 0, 0], 512,
                    0.54 - 0.46 * np.cos(2 * np.pi * np.arange(101) / 100))
    y = _filtfilt_fast(b, x)

    def mad(v):
        return np.median(np.abs(v - np.median(v, 1, keepdims=True)), 1)
    noise = mad(x - y) / mad(y)
    z = (noise - np.median(noise)) / (np.median(np.abs(noise - np.median(noise))) * 1.4826)
    size = int(_round(subset * c))
    weights = np.zeros((c, c, samples), np.float32)      # from channel, to channel, subset
    for k in range(samples):
        pick = rng.permutation(c)[:size]
        weights[pick, :, k] = _spline_weights(positions[:, pick], positions).T
    weights = weights.reshape(c, -1)
    n = window * FS
    starts = np.arange(0, s - n, n)
    corr = np.empty((c, len(starts)))
    for i, o in enumerate(starts):
        xx = y[:, o:o + n]
        guess = (xx.T.astype(np.float32) @ weights).reshape(n, c, samples)
        yy = np.partition(guess, samples // 2 - 1, -1)[..., samples // 2 - 1].T.astype(float)
        corr[:, i] = (xx * yy).sum(1) / np.sqrt((xx ** 2).sum(1) * (yy ** 2).sum(1))
    low = (corr < min_corr).sum(1)
    return (low * n > s * max_broken) | (z > noise_limit), low / len(starts)


# ---------------------------------------------------------------- filters and resampling (EEGLAB)

def _sinc(order, cutoff, window, high=False):
    k = np.arange(-order // 2, order // 2 + 1)
    b = np.sinc(cutoff * k) * window
    b /= b.sum()
    if high:
        b = -b
        b[order // 2] += 1
    return b


def firws(x, cutoff, order, high=False, fs=FS):
    """Hann-windowed sinc filter (pop_firws), applied once and centred, along the last axis."""
    b = _sinc(order, cutoff / (fs / 2), np.hanning(order + 1), high)
    pad = [(0, 0)] * (x.ndim - 1) + [(order // 2, order // 2)]
    return signal.oaconvolve(np.pad(x, pad, mode="edge"), b.reshape((1,) * (x.ndim - 1) + (-1,)), "valid", axes=-1)


def resample(x, up, down):
    """pop_resample from 500 Hz: Kaiser anti-aliasing filter, cutoff 0.9 and transition 0.2 of the new Nyquist."""
    nyq = 1 / max(up, down)
    m = int(np.ceil((1 + (-20 * np.log10(0.002) - 8) / (2.285 * 2 * np.pi * (0.2 * nyq / 2))) / 2)) * 2
    b = _sinc(m, 0.9 * nyq, np.kaiser(m + 1, 5))
    n_pad = int(np.ceil(m / 2 / down)) * down
    y = signal.resample_poly(np.pad(x, [(0, 0)] * (x.ndim - 1) + [(n_pad, n_pad)], mode="edge"), up, down, axis=-1,
                             window=b)
    k = n_pad * up // down
    return y[..., k:-k]


# ---------------------------------------------------------------- speech envelope tracking (mTRF-Toolbox 2.1)

FS_AAD = 64
SEG = 60 * FS_AAD
TLAG_MIN = np.arange(-115, 576, 15)
TLAG_MAX = TLAG_MIN + 45
LAMBDAS = 10.0 ** np.arange(-5, 6)
WINDOWS = [(int(np.floor(b / 1e3 * FS_AAD * -1)), int(np.ceil(a / 1e3 * FS_AAD * -1)))
           for a, b in zip(TLAG_MIN, TLAG_MAX)]
LAG0, LAG1 = min(w[0] for w in WINDOWS), max(w[1] for w in WINDOWS)


def aad_filter(x, band=(2, 8)):
    return firws(firws(x, band[1], 100), band[0], 500, high=True)


def aad_prepare(x, delay_ms=0):
    """01_AAD_03: 2 to 8 Hz, one standard deviation, 64 Hz, 0 to 600 s of each block. x: channels, blocks, samples.

    delay_ms moves the block onset later, for reading (b) of D1."""
    y = aad_filter(x)
    y /= y.std(ddof=1)
    k = int(round(delay_ms / 1e3 * FS))
    if k:   # the resampled grid starts at the shifted onset
        y = np.concatenate([y[..., k:], np.repeat(y[..., -1:], k, -1)], -1)
    y = resample(y, 16, 125)
    a = PRE * FS_AAD
    return y[..., a:a + 600 * FS_AAD].reshape(len(x), -1, SEG).astype(np.float32)   # channels, segments, samples


def select_envelopes(env, attended, blocks):
    """Attended and ignored envelopes as segments by samples. Stream 1 is the left one (01_AAD_05)."""
    att, ign = (1, 2) if attended == "left" else (2, 1)
    return tuple(np.concatenate([env[k, b][:600 * FS_AAD] for b in blocks]).reshape(-1, SEG) for k in (att, ign))


def _regmat(n):
    m = np.eye(n) - 0.5 * (np.eye(n, k=1) + np.eye(n, k=-1))
    m[1, 1] = m[-1, -1] = 0.5
    m[0, 0] = m[0, 1] = m[1, 0] = 0
    return m * FS_AAD


def segment_covariances(x, att, ign):
    """Per time lag window: covariances of the lagged data with itself and with both envelopes, per segment.

    x: channels, segments, samples. The second set leaves out the zero-padded rows (mTRFpredict, zeropad 0)."""
    c, n_seg, n = x.shape
    n_lag = LAG1 - LAG0 + 1
    full = np.zeros((n_seg, 1 + c * n_lag, 1 + c * n_lag))
    fxy = np.zeros((2, n_seg, 1 + c * n_lag))
    lagged = np.zeros((n_seg, n, 1 + c * n_lag))
    for s in range(n_seg):
        m = lagged[s]
        m[:, 0] = 1
        for i, lag in enumerate(range(LAG0, LAG1 + 1)):
            cols = slice(1 + c * i, 1 + c * (i + 1))
            if lag < 0:
                m[:lag, cols] = x[:, s, -lag:].T
            elif lag > 0:
                m[lag:, cols] = x[:, s, :-lag].T
            else:
                m[:, cols] = x[:, s].T
        full[s] = m.T @ m
        fxy[0, s], fxy[1, s] = m.T @ att[s], m.T @ ign[s]
    out = []
    for lo, hi in WINDOWS:
        idx = np.concatenate([[0], np.arange(1 + c * (lo - LAG0), 1 + c * (hi + 1 - LAG0))])
        cxx, cxy = full[:, idx[:, None], idx], fxy[:, :, idx]
        a, b = max(0, hi), n + min(0, lo)
        drop = np.r_[0:a, b:n]
        md = lagged[:, drop][:, :, idx]
        env = np.stack([att, ign])
        ctxx = cxx - np.einsum("sti,stj->sij", md, md)
        ctxy = cxy - np.einsum("sti,est->esi", md, env[:, :, drop])
        part = env[:, :, a:b]
        out.append(dict(cxx=cxx, cxy=cxy, n=n, sy=env.sum(2), syy=(env ** 2).sum(2),
                        t_cxx=ctxx, t_cxy=ctxy, t_n=b - a, t_sy=part.sum(2), t_syy=(part ** 2).sum(2)))
    return out


_dposv = ctypes.CFUNCTYPE(None, *[ctypes.c_void_p] * 8)(get_cython_function_address("scipy.linalg.cython_lapack",
                                                                                    "dposv"))


@numba.njit
def _solve(a, b, reg, lams):
    """(a + lam * reg) w = b for every lam, by Cholesky (LAPACK dposv). Returns n by lams, and success."""
    n = len(b)
    w, f, x = np.empty((n, len(lams))), np.empty((n, n)), np.empty(n)
    up, size, one = np.array([85], np.uint8), np.array([n], np.int32), np.array([1], np.int32)
    info, ok = np.zeros(1, np.int32), True
    for q in range(len(lams)):
        for i in range(n):
            x[i] = b[i]
            for j in range(n):
                f[i, j] = a[i, j] + lams[q] * reg[i, j]
        _dposv(up.ctypes, size.ctypes, one.ctypes, f.ctypes, size.ctypes, x.ctypes, size.ctypes, info.ctypes)
        ok &= info[0] == 0
        w[:, q] = x
    return w, ok


@numba.njit
def _score(w, cxx, cxy, n, sy, syy):
    """Correlation of the prediction with both envelopes, and the error against the attended one, per lam."""
    p, k = w.shape
    cw = np.dot(cxx, w)
    r = np.empty((2, k))
    err = np.empty(k)
    for q in range(k):
        pp = 0.0
        for i in range(p):
            pp += w[i, q] * cw[i, q]
        for e in range(2):
            py = 0.0
            for i in range(p):
                py += w[i, q] * cxy[e, i]
            r[e, q] = (py - cw[0, q] * sy[e] / n) / np.sqrt((pp - cw[0, q] ** 2 / n) * (syy[e] - sy[e] ** 2 / n))
            if e == 0:
                err[q] = (syy[0] - 2 * py + pp) / n
    return r, err


@numba.njit
def _crossval(train, cxx, cxy, n, sy, syy, reg, lams):
    """Leave one out over the segments in train. Returns correlations and errors, segments by lams."""
    p, k, m = cxx.shape[1], len(lams), len(train)
    tot, toty = np.zeros((p, p)), np.zeros(p)
    for s in train:
        tot += cxx[s]
        toty += cxy[0, s]
    r, err = np.empty((2, m, k)), np.empty((m, k))
    good = True
    for i in range(m):
        s = train[i]
        w, ok = _solve(tot - cxx[s], toty - cxy[0, s], reg, lams)
        good &= ok
        r[:, i], err[i] = _score(w, cxx[s], cxy[:, s], n, sy[:, s], syy[:, s])
    w, ok = _solve(tot, toty, reg, lams)
    return r, err, w, good and ok


def crossval(covs):
    """DECODE with standard cross-validation: correlations (2, windows, lambdas, segments) and errors."""
    n_seg = len(covs[0]["cxx"])
    r = np.empty((2, len(WINDOWS), len(LAMBDAS), n_seg))
    err = np.empty(r.shape[1:])
    for t, v in enumerate(covs):
        rr, ee, _, ok = _crossval(np.arange(n_seg), np.ascontiguousarray(v["cxx"]), np.ascontiguousarray(v["cxy"]),
                                  v["n"], v["sy"], v["syy"], _regmat(v["cxx"].shape[1]), LAMBDAS)
        if not ok:
            raise ValueError("a training covariance was not positive definite")
        r[:, t], err[t] = rr.transpose(0, 2, 1), ee.T
    return r, err


@numba.njit
def _nested_window(draws, cxx, cxy, n, sy, syy, txx, txy, tn, tsy, tsyy, reg, lams):
    n_rep, n_seg, k = len(draws), len(cxx), len(lams)
    n_test = draws.shape[1]
    hits = np.zeros((n_rep, k), np.int64)
    test_hits = np.zeros((n_rep, k), np.int64)
    errs = np.empty((n_rep, n_seg - n_test, k))
    good = True
    for d in range(n_rep):
        held = np.zeros(n_seg, np.bool_)
        for s in draws[d]:
            held[s] = True
        train = np.flatnonzero(~held)
        r, err, w, ok = _crossval(train, cxx, cxy, n, sy, syy, reg, lams)
        good &= ok
        errs[d] = err
        for q in range(k):
            for i in range(len(train)):
                hits[d, q] += r[0, i, q] > r[1, i, q]
        for s in draws[d]:
            rt, _ = _score(w, txx[s], txy[:, s], tn, tsy[:, s], tsyy[:, s])
            for q in range(k):
                test_hits[d, q] += rt[0, q] > rt[1, q]
    return hits, test_hits, errs, good


def nested(covs, draws):
    """01_AAD_06_backward_mTRF_val_test_sep for one participant. draws: repeats by held-out segments.

    Returns, repeats by windows by lambdas: segments right in the inner cross-validation, held-out segments right
    after training on all others, the mean inner error, and the error of the segment the code's index takes."""
    n_rep = len(draws)
    shape = (n_rep, len(WINDOWS), len(LAMBDAS))
    hits, test, err, first = np.zeros(shape, int), np.zeros(shape, int), np.zeros(shape), np.zeros(shape)
    for t, v in enumerate(covs):
        h, th, e, ok = _nested_window(draws, np.ascontiguousarray(v["cxx"]), np.ascontiguousarray(v["cxy"]), v["n"],
                                      v["sy"], v["syy"], np.ascontiguousarray(v["t_cxx"]),
                                      np.ascontiguousarray(v["t_cxy"]), v["t_n"], v["t_sy"], v["t_syy"],
                                      _regmat(v["cxx"].shape[1]), LAMBDAS)
        if not ok:
            raise ValueError("a training covariance was not positive definite")
        hits[:, t], test[:, t], err[:, t] = h, th, e.mean(1)
        n_in = e.shape[1]        # err.att(s,t,l,n) with a missing index: segment n of repeat 1, then of repeat 2 ...
        first[:, t] = np.stack([e[d // n_in, d % n_in] for d in range(n_rep)])
    return hits, test, err, first


def group_choice(hits):
    """Window and lambda with the most segments right over participants; ties: smallest lambda, earliest window."""
    total = hits.sum(0) if hits.ndim == 3 else hits
    lam, win = np.unravel_index(total.T.argmax(), total.T.shape)
    return int(win), int(lam)


def individual_choice(hits, err):
    """The participant's window and lambda with the most segments right; ties: lowest prediction error."""
    masked = np.where(hits == hits.max(), err, np.inf)
    lam, win = np.unravel_index(masked.T.argmin(), masked.T.shape)
    return int(win), int(lam)


def adjusted_wald(n, alpha=0.05):
    """The chance level check_classifier.m draws in Figure 2."""
    p = (n / 2 + 2) / (n + 4)
    return p + stats.norm.ppf(1 - alpha) * np.sqrt(p * (1 - p) / (n + 4))


def signed_rank(a, b):
    """Wilcoxon signed rank test of b against a, normal approximation with tie correction (MATLAB signrank).

    Zero differences are left out, and there is no continuity correction. z is positive when b is larger."""
    d = np.round(np.asarray(b, float) - np.asarray(a, float), 9)
    d = d[d != 0]
    n = len(d)
    ranks = stats.rankdata(np.abs(d))
    w = ranks[d > 0].sum()
    _, counts = np.unique(np.abs(d), return_counts=True)
    sd = np.sqrt((n * (n + 1) * (2 * n + 1) - ((counts ** 3 - counts).sum() / 2)) / 24)
    z = (w - n * (n + 1) / 4) / sd
    return z, 2 * stats.norm.sf(abs(z)), n


# ---------------------------------------------------------------- effect of ASR on power (Supplementary Figure 1)

def power_change(raw, clean, bands=((2, 8), (8, 12))):
    """dB change of FFT power per 1 s segment, 0 to 600 s of each block (01_AAD_02_comp_raw_and_clean).

    The code cuts 0 to 600 s, joins the blocks and removes the boundaries, and then filters 2 to 8 Hz. For the 8 to 12 Hz variant the filter edges move
    with the band."""
    out = {}
    for lo, hi in bands:
        power = []
        for x in (raw, clean):
            y = aad_filter(x[..., PRE * FS:(PRE + 600) * FS].reshape(len(x), -1), (lo, hi)).reshape(len(x), -1, FS)
            spec = np.abs(np.fft.rfft(y, axis=-1)[..., lo:hi + 1]) ** 2
            power.append(spec.mean(0).sum(-1).ravel())
        out[f"{lo}-{hi} Hz"] = 10 * np.log10(power[1] / power[0])
    return out


# ---------------------------------------------------------------- intersubject correlation

FS_ISC = 250
GAMMA = 0.4      # 00_0_main_cEEGrid


def isc_prepare(x, methods_order=True):
    """1 to 40 Hz at 250 Hz, 0 to 600 s. Methods: low-pass, high-pass, down-sample; code: high-pass last."""
    y = firws(x, 40, 100)
    if methods_order:
        y = resample(firws(y, 1, 500, high=True), 1, 2)
    else:
        y = firws(resample(y, 1, 2), 1, 500, high=True, fs=FS_ISC)
    return y[:, PRE * FS_ISC:(PRE + 600) * FS_ISC].astype(np.float32)


def isc_covariance(data, shifts=None):
    """Covariance between all channels of all participants, as participants, channels, participants, channels.

    data: participants, channels, samples. shifts: circular shift of each participant, in samples."""
    n, c, s = data.shape
    x = np.empty((n * c, s), np.float32)
    for i in range(n):
        k = 0 if shifts is None else int(shifts[i]) % s
        block = x[i * c:(i + 1) * c]
        block[:, k:], block[:, :k] = data[i][:, :s - k], data[i][:, s - k:]
    x -= x.mean(1, keepdims=True)
    return (x @ x.T).astype(float).reshape(n, c, n, c) / (s - 1)


def _within_between(r, who):
    sub = r[np.ix_(who, range(r.shape[1]), who, range(r.shape[1]))]
    n = len(who)
    rw = np.einsum("iaib->ab", sub) / n
    rb = (sub.sum((0, 2)) - n * rw) / (n * (n - 1))
    return rw, rb


def projection(r, who):
    """Correlated components of the participants in who, strongest first, and their unshrunk Rw."""
    rw, rb = _within_between(r, np.asarray(who))
    shrunk = (1 - GAMMA) * rw + GAMMA * np.trace(rw) / len(rw) * np.eye(len(rw))
    _, w = linalg.eigh((rb + rb.T) / 2, shrunk)
    return w[:, ::-1], rw


def isc_scores(r, subj, refs, w):
    """ISC of one participant with those in refs, per component."""
    refs = [j for j in refs if j != subj]
    rw = sum(r[subj, :, subj] + r[j, :, j] for j in refs)
    rb = sum(r[subj, :, j] + r[j, :, subj] for j in refs)
    return np.einsum("ik,ij,jk->k", w, rb, w) / np.einsum("ik,ij,jk->k", w, rw, w)


def isc_same_other(r, side):
    """ISC with participants attending to the same and to the other story: 2, participants, components."""
    n = len(side)
    out = np.empty((2, n, r.shape[1]))
    for s in range(n):
        w, _ = projection(r, [j for j in range(n) if j != s])
        out[0, s] = isc_scores(r, s, np.flatnonzero(side == side[s]), w)
        out[1, s] = isc_scores(r, s, np.flatnonzero(side != side[s]), w)
    return out


_SHAM = None        # data and sides for the processes of isc_chance, which inherit them


def _sham_scores(shifts):
    with threadpool_limits(1):
        return isc_same_other(isc_covariance(_SHAM[0], shifts), _SHAM[1])[..., :3]


def isc_chance(data, side, rng, repeats=100):
    """Chance levels: each participant's data shifted circularly by a random amount, all channels together.

    Returns the 95th percentile over participants and repeats of the three component scores (same or other by
    components) and of their sum (same or other), as in 02_ISC_05_plot_ISC_figure."""
    global _SHAM
    _SHAM = data, side
    shifts = [rng.integers(1, data.shape[2] + 1, len(data)) for _ in range(repeats)]
    sham = np.stack(run_pool(_sham_scores, shifts))
    _SHAM = None
    return np.percentile(sham, 95, axis=(0, 2)), np.percentile(sham.sum(-1), 95, axis=(0, 2))


def isc_by_story(r, side, story):
    """ISC of every participant with those attending to one story, projection from those participants."""
    group = np.flatnonzero(side == story)
    return np.array([isc_scores(r, s, group, projection(r, [j for j in group if j != s])[0]) for s in range(len(side))])


def patterns(r, who):
    """Spatial patterns A = Rw W (W' Rw W)^-1 (02_ISC_04_fmodel)."""
    w, rw = projection(r, who)
    return rw @ w @ np.linalg.inv(w.T @ rw @ w)


def auc(scores, positive):
    ranks = stats.rankdata(scores)
    n1, n0 = positive.sum(), (~positive).sum()
    return (ranks[positive].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


# ---------------------------------------------------------------- spectral entropy

_NFFT = 2 * FS
_N = 60 * FS
_TAPERS, _RATIOS = signal.windows.dpss(_N, 4, 7, return_ratios=True)


def pmtm(x):
    """MATLAB pmtm(x, 4, 1000, 500): 7 tapers, adaptive weights, at 0.5 Hz steps. x: channels by 60 s of samples."""
    spec = np.empty((7, len(x), _NFFT))
    for k, taper in enumerate(_TAPERS):      # a transform shorter than the data: every 30th bin of the full one
        half = np.abs(sfft.rfft(x * taper, axis=1)[:, ::_N // _NFFT]) ** 2
        spec[k] = np.concatenate([half, half[:, -2:0:-1]], 1)
    out = np.empty((len(x), _NFFT))
    v = _RATIOS[:, None]
    for c in range(len(x)):
        sk = spec[:, c]
        power = (x[c] ** 2).sum() / _N
        s, s1 = (sk[0] + sk[1]) / 2, np.zeros(_NFFT)
        while np.abs(s - s1).sum() / _NFFT > 0.0005 * power / _NFFT:
            wk = (s / (s * v + power * (1 - v))) ** 2 * v
            s1, s = s, (wk * sk).sum(0) / wk.sum(0)
        out[c] = s
    return out[:, :_NFFT // 2 + 1]


def entropy_prepare(x):
    """03_SpE_03: 1 to 40 Hz, 0 to 600 s of each block, as channels, segments of 60 s, samples."""
    y = firws(firws(x, 40, 100), 1, 776, high=True)
    return y[..., PRE * FS:(PRE + 600) * FS].reshape(len(x), -1, _N)


def spectral_entropy(x):
    """Normalized spectrum, 8 to 32 Hz in 0.5 Hz steps (channels, segments, 49), and its entropy."""
    spec = np.stack([pmtm(x[:, s])[:, 16:65] for s in range(x.shape[1])], 1)
    p = spec / spec.sum(-1, keepdims=True)
    return p, (p * np.log(1 / p)).sum(-1) / np.log(p.shape[-1])


# ---------------------------------------------------------------- one participant, for a pool of processes

MEMORY_VARIANTS = (512, 100000)      # MB, for asr; the second leaves the data in one piece


def block_onsets(events):
    """Sample (0-based) of each StartTrigger."""
    return np.round(events.onset[events.value == "StartTrigger"].values * FS).astype(int)


def process(job):
    """Everything that needs a participant's recording, from one pass over the three selected blocks."""
    files, sub, person, events, channels, seeds = job
    with threadpool_limits(1):
        blocks = [int(person.first_bl), int(person.second_bl), int(person.third_bl)]
        raw, names = load_blocks(files, sub, block_onsets(events)[np.array(blocks) - 1], channels)
        out = {"sub": sub, "blocks": blocks, "channels": names, "sd_raw": raw.std((1, 2)),
               "max_abs": np.abs(raw).max((1, 2)), "flat": (np.diff(raw, axis=-1) == 0).mean((1, 2))}
        shift = DELAY_MS[person.orig_study]
        out["aad_raw"] = {0: aad_prepare(raw), 1: aad_prepare(raw, shift)}
        drift = clean_drifts(raw.reshape(16, -1))
        clean, out["calibration"] = asr(drift)
        out["changed"] = (np.abs(clean - drift).max(0) > 1e-6).mean()
        clean = clean.reshape(raw.shape)
        out["aad_asr"] = {0: aad_prepare(clean), 1: aad_prepare(clean, shift)}
        out["power"] = power_change(raw, clean)
        out["p"], out["entropy"] = spectral_entropy(entropy_prepare(clean))
        xyz = read_tsv(files, eeg_name(sub, "electrodes.tsv")).set_index("name").loc[names, ["x", "y", "z"]].values.T
        found = [bad_channels(drift, xyz, np.random.default_rng(s)) for s in seeds]
        out["bad"], out["low"] = np.array([f[0] for f in found]), np.array([f[1] for f in found])
        first, out["calibration_first"] = asr(clean_drifts(raw[:, 0]))
        out["isc"], out["isc_code"] = isc_prepare(first), isc_prepare(first, methods_order=False)
        for memory in MEMORY_VARIANTS:
            other, _ = asr(clean_drifts(raw[:, 0]), memory=memory)
            out[f"isc_{memory}"], out[f"isc_code_{memory}"] = isc_prepare(other), isc_prepare(other, False)
    return out


def decode(job):
    """Decoding for one participant. data: channels, segments, samples. draws: sets of held-out segments, or None."""
    data, att, ign, draws = job
    with threadpool_limits(1):
        covs = segment_covariances(data.astype(float), att, ign)
        r, err = crossval(covs)
        out = {"r": r, "err": err, "hits": (r[0] > r[1]).sum(-1), "mse": err.mean(-1)}
        if draws is not None:
            out["nested"] = [nested(covs, d) for d in draws]
    return out


def gain(job):
    """Attended and ignored correlations per segment for one window and lambda, Pearson and Spearman, from the
    reconstructions themselves. data: channels, segments, samples."""
    data, att, ign, (window, lam) = job
    x, (lo, hi) = data.astype(float), WINDOWS[window]
    c, n_seg, n = x.shape
    lagged = np.zeros((n_seg, n, 1 + c * (hi - lo + 1)))
    lagged[:, :, 0] = 1
    for i, lag in enumerate(range(lo, hi + 1)):
        rows, src = slice(max(lag, 0), n + min(lag, 0)), slice(max(-lag, 0), n - max(lag, 0))
        lagged[:, rows, 1 + c * i:1 + c * (i + 1)] = x[:, :, src].transpose(1, 2, 0)
    with threadpool_limits(1):
        cxx, cxy = np.einsum("sti,stj->sij", lagged, lagged, optimize=True), np.einsum("sti,st->si", lagged, att)
        reg = LAMBDAS[lam] * _regmat(lagged.shape[2])
        out = np.empty((2, 2, n_seg))        # Pearson or Spearman; attended or ignored; segment
        for s in range(n_seg):
            pred = lagged[s] @ np.linalg.solve(cxx.sum(0) - cxx[s] + reg, cxy.sum(0) - cxy[s])
            for e, env in enumerate((att[s], ign[s])):
                out[:, e, s] = np.corrcoef(pred, env)[0, 1], stats.spearmanr(pred, env).statistic
    return out


def beep_response(job):
    """Mean response to the beeps before the experiment, 1 to 20 Hz, linked mastoids, -200 to 500 ms at 500 Hz.

    Beeps with any channel above 100 uV are left out. Returns the mean (samples, channels) and the number kept."""
    files, sub, events, channels = job
    onsets = np.round(events.onset[events.value == "beep"].values * FS).astype(int)
    first = onsets[0] - 3 * FS
    x = read_samples(files, sub, first, onsets[-1] + 3 * FS).astype(float)
    x -= 0.5 * x[:, [channels.index("L04b")]]
    x = signal.sosfiltfilt(signal.butter(3, [1, 20], "band", fs=FS, output="sos"), x, axis=0)
    epochs = np.stack([x[o - first - 100:o - first + 250] for o in onsets])
    epochs -= epochs[:, 50:100].mean(1, keepdims=True)
    good = np.abs(epochs).max((1, 2)) < 100
    return epochs[good].mean(0) if good.sum() >= 5 else np.full(epochs.shape[1:], np.nan), int(good.sum())


def audio_envelope(files, name):
    """01_AAD_04: the envelope of one audio file of an earlier snapshot, at 64 Hz."""
    rate, wav = scipy.io.wavfile.read(io.BytesIO(read(files, name)))
    wav = wav.astype(float)
    env = np.abs(signal.hilbert(wav / wav.std(ddof=1), sfft.next_fast_len(len(wav)))[:len(wav)])
    return signal.resample_poly(signal.filtfilt(*signal.butter(3, 8 / (rate / 2)), env), 1, rate // FS_AAD), rate


def run_pool(func, jobs, workers=4):
    """Map over processes, in order."""
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:
        return list(pool.map(func, jobs))
