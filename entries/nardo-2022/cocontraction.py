"""Loading and measures for Di Nardo et al. (2022) on PhysioNet semg 1.0.1.

Dataset: PHYSIONET:semg, version 1.0.1, DOI 10.13026/grdj-qx06, read with wfdb from
pn_dir="semg/1.0.1". Paper: doi:10.3390/s22134886.

The files are read from PhysioNet's public bucket physionet-open on S3, where
https://physionet.org/files/<slug>/<version>/ redirects for most projects (docs/archives/physionet.md);
physionet.org itself did not answer from the runner during the revision of this attempt. The files
read whole are checked against the version's SHA256SUMS.txt.

Where each parameter comes from is said beside it:
  [claims]   the claims file, claims/nardo-2022.yaml (its header or a criterion);
  [paper]    the passage of the paper quoted (author, step 1.6);
  [assumed]  an assumption, with the reason;
  [standard] a standard choice for a detail that cannot change a result.
"""

from __future__ import annotations

import hashlib
import io
import urllib.request

import numpy as np
import pandas as pd
import pywt
import wfdb
from scipy import optimize, signal, stats

SLUG, VERSION, DOI = "semg", "1.0.1", "10.13026/grdj-qx06"
PN_DIR = f"{SLUG}/{VERSION}"
ARCHIVE = "https://physionet-open.s3.amazonaws.com/"
BASE = f"{ARCHIVE}{SLUG}/{VERSION}/"
wfdb.io.download.set_db_index_url(ARCHIVE)  # wfdb's pn_dir reads from the same bucket
FS = 2000.0  # [paper] Methods 2.3, "A sampling rate of 2000 Hz"; checked against each header

# SHA-256 of the files read whole, from the version's SHA256SUMS.txt (target list).
SHA256 = {
    "RECORDS": "3fa7f21e9d564a3dae89c35e9e2a40ab2b9c1b34145851504802dbc36a702e25",
    "Subject_info.csv": "3076c0c3d076fc176664788321494dedf4e501eb2b5fec91e811f730ed444cc7",
    "SHA256SUMS.txt": "3f662005d82543bb2c6369ccf6137174d1be39e8dbdab230ba035f5f2c470aba",
}


def read_bytes(path: str, version: str = VERSION) -> bytes:
    """Read one file of the pinned version whole; check its SHA-256 when it is known."""
    data = urllib.request.urlopen(f"{ARCHIVE}{SLUG}/{version}/{path}").read()
    if version == VERSION and path in SHA256:
        assert hashlib.sha256(data).hexdigest() == SHA256[path], f"checksum of {path} differs"
    return data


def checksums(version: str = VERSION) -> pd.DataFrame:
    """The version's SHA256SUMS.txt as a table (path, sha256)."""
    text = read_bytes("SHA256SUMS.txt", version).decode()
    rows = [line.split(maxsplit=1)[::-1] for line in text.splitlines() if line.strip()]
    return pd.DataFrame(rows, columns=["path", "sha256"])


def subject_info() -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(read_bytes("Subject_info.csv")), sep=";", encoding="utf-8-sig")


def record_names() -> list[str]:
    """Records as the files name them. RECORDS lists S1, but version 1.0.1 holds S01.hea and S01.dat."""
    sums = checksums()
    return sorted((p[:-4] for p in sums.path if p.endswith(".hea")), key=lambda r: int(r[1:]))


# ---------------------------------------------------------------- channels

def classify_channels(d: np.ndarray) -> list[str]:
    """Kind of each channel from its values, independent of the header labels.

    A footswitch (basographic) channel holds a few steady levels, so most successive
    samples are equal and the signal changes slowly; a goniometer changes slowly; sEMG
    changes fast. hf is the SD of the first difference over the SD of the signal.
    """
    kinds = []
    for x in d.T.astype(float):
        hf = np.std(np.diff(x)) / (np.std(x) + 1e-12)
        # A coded footswitch spends most of the time on a few levels: the four fullest of 100
        # equal bins between its 0.5th and 99.5th percentiles hold most samples.
        h, _ = np.histogram(x, bins=100, range=tuple(np.percentile(x, [0.5, 99.5])))
        steps = np.sort(h)[-4:].sum() / len(x)
        if hf > 0.1:
            kinds.append("semg")
        elif hf > 0.015 and steps > 0.5:
            kinds.append("baso")
        else:
            kinds.append("gonio")
    return kinds


def channel_map(names: list[str], kinds: list[str]) -> dict:
    """TA and GL channels of each leg and the footswitch of each leg, from the data.

    The layout found in every record is: footswitch LT, then the left-leg channels, then
    footswitch RT, then right-leg channels; sEMG channels come in the order TIB.A, LAT.G,
    REC.F, HAM, LAT.V within each leg (the order the headers give). The footswitch of
    each leg is the first `baso` channel of its half; TA and GL are the first two sEMG
    channels after it.
    """
    baso = [i for i, k in enumerate(kinds) if k == "baso"]
    assert len(baso) == 2, (names, kinds)
    out = {}
    for leg, start, stop in (("LT", baso[0], baso[1]), ("RT", baso[1], len(kinds))):
        emg = [i for i in range(start, stop) if kinds[i] == "semg"]
        # Five sEMG channels per leg; a near-silent one can read as slow, so only the first
        # two, TA and GL, must be there and must follow the footswitch and the goniometers.
        assert len(emg) >= 2 and all(kinds[i] != "semg" for i in range(start, emg[0])), (leg, names, kinds)
        out[leg] = {"baso": start, "TA": emg[0], "GL": emg[1], "n_semg": len(emg)}
    return out


def load(record: str, sampto: int | None = None):
    """Read one record of the pinned version with wfdb (digital values and header)."""
    rec = wfdb.rdrecord(record, pn_dir=PN_DIR, physical=False, sampto=sampto)
    return rec


def physical(rec, i: int) -> np.ndarray:
    return (rec.d_signal[:, i].astype(float) - rec.baseline[i]) / rec.adc_gain[i]


# ---------------------------------------------------------------- footswitches and strides

PHASES = ("H", "F", "P", "S")


def foot_levels(rec, i: int) -> np.ndarray:
    """Eight-level code (0 to 7) of a footswitch channel.

    [paper] Methods 2.3: "An eight-level coded basographic signal was acquired from three
    foot switches ... beneath the heel, first, and fifth metatarsal heads". The level is
    read as the signal over 1/7 of its range (swing, no switch closed, is the top level).
    """
    x = rec.d_signal[:, i].astype(float)
    lo, hi = np.percentile(x, 0.5), np.percentile(x, 99.5)
    return np.clip(np.round(7 * (x - lo) / (hi - lo)), 0, 7).astype(int)


def phases_from_levels(lv: np.ndarray) -> np.ndarray:
    """Levels to H, F, P, S coded 0 to 3.

    [paper] Methods 2.3: "Foot-switch signals were converted to the following four levels:
    heel contact (H), flat foot contact (F), push off (P), and swing (S)." The bit of each
    switch is read from the data: level = 7 - (4 heel + 2 fifth met + 1 first met), as level 3
    (heel alone) follows swing and level 4 (both metatarsals, no heel) precedes swing in every
    stride. [standard] the usual reduction of Agostini et al. (the paper's ref. 35): H heel
    alone, F heel with any metatarsal, P metatarsal without heel, S none.
    """
    closed = 7 - lv
    heel = (closed & 4) > 0
    met = (closed & 3) > 0
    ph = np.full(lv.shape, 3)
    ph[heel & ~met] = 0
    ph[heel & met] = 1
    ph[~heel & met] = 2
    return ph


def strides(ph: np.ndarray, fs: float = FS, min_phase_ms: float = 20.0):
    """Strides as (start, stop) sample pairs, heel strike to next heel strike.

    A heel strike is the first sample of a stance (H or F) after a swing. Phases shorter
    than min_phase_ms are merged into the one before them first ([standard] debouncing of
    switch chatter). [paper] ref. 35 (Agostini et al.) also drops strides that do not run
    in the order H, F, P, S or whose duration is an outlier; the paper does not say whether
    that was done here, so two counts are given: all heel-strike-to-heel-strike cycles,
    and those that keep the order H(F)P S with a duration within the [assumed] range
    0.6 to 2.0 s and within 3 median absolute deviations of the subject's median.
    """
    ph = ph.copy()
    n_min = int(min_phase_ms * fs / 1000)
    change = np.flatnonzero(np.diff(ph)) + 1
    bounds = np.r_[0, change, len(ph)]
    for a, b in zip(bounds[:-1], bounds[1:]):
        if b - a < n_min and a > 0:
            ph[a:b] = ph[a - 1]
    stance = ph < 3
    hs = np.flatnonzero(stance[1:] & ~stance[:-1]) + 1
    cyc = np.c_[hs[:-1], hs[1:]]
    ok = []
    for a, b in cyc:
        seq = ph[a:b]
        runs = seq[np.r_[0, np.flatnonzero(np.diff(seq)) + 1]]
        ok.append(runs[0] in (0, 1) and runs[-1] == 3 and np.all(np.diff(runs) >= 0))
    ok = np.array(ok, bool)
    dur = (cyc[:, 1] - cyc[:, 0]) / fs
    if len(dur):
        med = np.median(dur[ok]) if ok.any() else np.median(dur)
        mad = stats.median_abs_deviation(dur[ok] if ok.any() else dur, scale="normal")
        ok &= (dur >= 0.6) & (dur <= 2.0) & (np.abs(dur - med) <= 3 * mad)
    return cyc, ok, ph


# ---------------------------------------------------------------- filtering and denoising

def bandpass(x: np.ndarray, fs: float = FS, lo: float = 20.0, hi: float = 450.0) -> np.ndarray:
    """[paper] Methods 2.3, "bandpass filtered (20-450 Hz)"; [claims] header, a zero-phase
    fourth-order Butterworth, stated there as an assumption (type and order not given)."""
    sos = signal.butter(4, [lo, hi], btype="band", fs=fs, output="sos")
    return signal.sosfiltfilt(sos, x)


def denoise(x: np.ndarray, mode: str = "sln", wavelet: str = "db4", level: int = 6) -> np.ndarray:
    """Wavelet denoising with the soft Donoho threshold.

    [paper] Methods 2.1: "CWT denoising [28]. The soft Donoho threshold was employed ...
    The sEMG signal was reconstructed by revised CWT coefficients." [claims] header,
    readings (a) mode "sln": 6-level db4 decomposition, universal threshold
    sigma*sqrt(2 ln N), sigma from the median absolute deviation of the finest detail over
    0.6745, soft, on every detail level (MATLAB wden sqtwolog, s, sln); (b) mode "mln":
    sigma estimated on each level. Reading (c), thresholding CWT coefficients and an inverse
    CWT, is not run: a db4 CWT has no inverse in PyWavelets.
    """
    coeffs = pywt.wavedec(x, wavelet, level=level)
    thr_all = np.sqrt(2 * np.log(len(x)))
    sigma1 = np.median(np.abs(coeffs[-1])) / 0.6745
    out = [coeffs[0]]
    for c in coeffs[1:]:
        sigma = sigma1 if mode == "sln" else np.median(np.abs(c)) / 0.6745
        out.append(pywt.threshold(c, sigma * thr_all, mode="soft"))
    return pywt.waverec(out, wavelet)[: len(x)]


# ---------------------------------------------------------------- CWT with db4

_PSI = {}


def _db4_psi():
    """db4 wavelet function. [paper] Methods 2.1: "the Daubechies of order 4 (factorization
    in 6 levels) as the mother wavelet"; the 6 levels are read as the cascade iterations
    that give the wavelet's shape."""
    if "db4" not in _PSI:
        _, psi, t = pywt.Wavelet("db4").wavefun(level=6)
        _PSI["db4"] = (psi, t)
    return _PSI["db4"]


def scales_for(fs: float, fmin: float = 20.0, fmax: float = 450.0, n: int = 32):
    """Scales whose db4 pseudo-frequency (centre frequency times fs over scale, as MATLAB
    scal2frq) spans fmin to fmax, log-spaced. [claims] header, a standard choice."""
    cf = pywt.central_frequency("db4")
    freqs = np.geomspace(fmax, fmin, n)
    return cf * fs / freqs, freqs


def cwt_db4(x: np.ndarray, scales: np.ndarray, nfft: int | None = None) -> np.ndarray:
    """C[a, b] = 1/sqrt(a) sum_n x[n] psi((n - b)/a), the wavelet centred on b, by FFT
    (linear, zero-padded convolution)."""
    psi, t = _db4_psi()
    kernels = []
    for a in scales:
        tt = np.arange(0, t[-1] * a + 1) / a
        kernels.append((np.interp(tt, t, psi) / np.sqrt(a))[::-1])
    longest = max(len(k) for k in kernels)
    n = nfft or int(2 ** np.ceil(np.log2(len(x) + longest)))
    X = np.fft.rfft(x, n)
    out = np.empty((len(scales), len(x)))
    for i, k in enumerate(kernels):
        y = np.fft.irfft(X * np.fft.rfft(k, n), n)
        h = (len(k) - 1) // 2
        out[i] = y[h:h + len(x)]
    return out


class CWTBank:
    """The db4 kernels for a set of scales, transformed once for a fixed FFT length."""

    def __init__(self, scales: np.ndarray, nfft: int):
        psi, t = _db4_psi()
        self.nfft = nfft
        self.K, self.h = [], []
        for a in scales:
            tt = np.arange(0, t[-1] * a + 1) / a
            k = (np.interp(tt, t, psi) / np.sqrt(a))[::-1]
            self.K.append(np.fft.rfft(k, nfft))
            self.h.append((len(k) - 1) // 2)
        self.K = np.array(self.K)
        self.longest = max(int(t[-1] * a + 1) for a in scales)

    def __call__(self, x: np.ndarray) -> np.ndarray:
        assert len(x) + self.longest <= self.nfft
        y = np.fft.irfft(np.fft.rfft(x, self.nfft)[None, :] * self.K, self.nfft, axis=1)
        return np.array([y[i, h:h + len(x)] for i, h in enumerate(self.h)])


# ---------------------------------------------------------------- co-contraction by CWT

def runs(mask: np.ndarray) -> list[tuple[int, int]]:
    """Contiguous runs of True as (start, stop) with stop exclusive."""
    m = np.r_[False, mask, False].astype(int)
    d = np.diff(m)
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))


def clean_mask(mask: np.ndarray, n_min: int) -> np.ndarray:
    """Fill gaps shorter than n_min samples, then drop runs shorter than n_min."""
    m = mask.copy()
    r = runs(m)
    for (s0, e0), (s1, e1) in zip(r[:-1], r[1:]):
        if s1 - e0 < n_min:
            m[e0:s1] = True
    for s0, e0 in runs(m):
        if e0 - s0 < n_min:
            m[s0:e0] = False
    return m


def coscalogram_intervals(w1: np.ndarray, w2: np.ndarray, freqs: np.ndarray, reading: str = "a",
                          frac: float = 0.01, n_min: int = 0):
    """Co-contraction intervals in one stride from the coscalogram W1 * conj(W2).

    [paper] Methods 2.1: onset and offset are "the beginning ... and the end of the time
    interval when the coscalogram function surpassed 1% of the cross-energy-density peak in
    the selected stride". [claims] header readings: (a) the sum over scales of |C| at each
    time exceeds 1% of its stride maximum; (b) any time-frequency point with |C| above 1% of
    the stride's peak |C|; (c) as (b) on the signed C. Each contiguous run is one
    co-contraction. With n_min > 0, gaps and runs shorter than n_min samples are merged and
    dropped (clean_mask): [assumed] the coefficients of a real wavelet oscillate, so |C| dips
    to near zero within one burst and the raw rule splits a burst into many runs; the 30 ms
    used is the minimum activation length of the DT reference ([claims] header). Frequency content: (a) maximum and minimum frequency of the points
    above the 1% threshold inside the interval (for reading (a) of the time threshold, the
    points of |C| above 1% of the stride peak |C|); (b) of the scales whose |C| inside the
    interval exceeds 1% of the interval's own peak.
    Returns a list of (start, stop, fmax, fmin, fmax_b, fmin_b).
    """
    c = w1 * w2  # real wavelet: the conjugate changes nothing
    a = np.abs(c)
    if reading == "a":
        prof = a.sum(axis=0)
        mask = prof > frac * prof.max()
        tf = a > frac * a.max()
    elif reading == "b":
        tf = a > frac * a.max()
        mask = tf.any(axis=0)
    else:
        tf = c > frac * c.max()
        mask = tf.any(axis=0)
    if n_min:
        mask = clean_mask(mask, n_min)
    out = []
    for s, e in runs(mask):
        sub = tf[:, s:e].any(axis=1)
        f = freqs[sub] if sub.any() else np.array([np.nan])
        own = a[:, s:e]
        f2 = freqs[(own > frac * own.max()).any(axis=1)]
        out.append((s, e, np.nanmax(f), np.nanmin(f), f2.max(), f2.min()))
    return out


# ---------------------------------------------------------------- double threshold (Bonato et al.)

def noise_sigma(x: np.ndarray, fs: float = FS, win_ms: float = 50.0, frac: float = 0.10) -> float:
    """SD of the lowest-energy 10% of 50 ms windows: [assumed] the noise level for the
    detector and SNR reading (c) of the claims header."""
    n = int(win_ms * fs / 1000)
    k = len(x) // n
    e = (x[: k * n].reshape(k, n) ** 2).mean(axis=1)
    q = np.sort(e)[: max(1, int(frac * k))]
    return float(np.sqrt(q.mean()))


def bonato_settings(x: np.ndarray, sigma_n: float, m: int, alpha: float, fs: float = FS,
                    min_ms: float = 30.0) -> tuple[float, int]:
    """First threshold zeta and r0 set from the noise variance and the SNR, as Bonato et al.
    (1998) design the detector ([claims] header: "m and r0 set from the measured noise
    variance and SNR"): for each r0 of 1 to m, zeta is the one that gives an overall false
    alarm alpha, and the pair with the largest detection probability at the signal's SNR is
    kept. Under signal the pair statistic is chi-square(2) scaled by 1 + SNR (linear). The
    SNR is estimated from a first pass of the fixed detector (p_zeta = 0.05): the variance
    inside its activations over sigma_n^2, less 1. [assumed] this estimate of the SNR."""
    first = double_threshold(x, sigma_n, fs, m, 0.05, alpha, min_ms)
    snr = max(np.var(x[first]) / sigma_n ** 2 - 1, 1e-3) if first.any() else 1.0
    best = (0.0, None, None)
    for r0 in range(1, m + 1):
        # per-test false alarm p with P(Binom(m, p) >= r0) = alpha
        p = optimize.brentq(lambda q: stats.binom.sf(r0 - 1, m, q) - alpha, 1e-12, 1 - 1e-12)
        zeta = -2 * np.log(p)
        pd_ = stats.binom.sf(r0 - 1, m, np.exp(-zeta / (2 * (1 + snr))))
        if pd_ > best[0]:
            best = (pd_, zeta, r0)
    return best[1], best[2]


def double_threshold(x: np.ndarray, sigma_n: float, fs: float = FS, m: int = 15, p_zeta=0.05,
                     alpha: float = 0.05, min_ms: float = 30.0) -> np.ndarray:
    """Bonato et al. (1998) double-threshold detector, the paper's ref. 36.

    The test statistic is the sum of squares of two successive samples over the noise
    variance, chi-square with 2 degrees of freedom under noise; the first threshold zeta
    gives a per-test false alarm p_zeta; an activation is declared where at least r0 of m
    successive tests exceed zeta, r0 the smallest giving a false alarm below alpha.
    [claims] header: Bonato's settings, false alarm 0.05, activations shorter than 30 ms
    discarded, stated there as an assumption; m = 15 pair tests (15 ms at 2 kHz) is
    [assumed], as the paper gives no value. p_zeta = "snr" sets zeta and r0 from the noise
    variance and the SNR (bonato_settings), the reading of the claims header; a number fixes
    the per-test false alarm (0.05 in the first round of this attempt, kept as a variant).
    sigma_n is the noise SD of the band-passed signal before denoising (noise_sigma): the
    denoised signal's quiet windows hold almost no noise, so a noise SD taken from them sets
    the threshold far too low. Returns a boolean mask.
    """
    n2 = len(x) // 2
    z = (x[: 2 * n2: 2] ** 2 + x[1: 2 * n2: 2] ** 2) / sigma_n ** 2
    if p_zeta == "snr":
        zeta, r0 = bonato_settings(x, sigma_n, m, alpha, fs, min_ms)
    else:
        zeta = -2 * np.log(p_zeta)
        r0 = next(r for r in range(1, m + 1) if stats.binom.sf(r - 1, m, p_zeta) < alpha)
    hit = (z > zeta).astype(int)
    cnt = np.convolve(hit, np.ones(m, int), mode="same")
    act2 = cnt >= r0
    act = np.repeat(act2, 2)
    act = np.r_[act, np.zeros(len(x) - len(act), bool)]
    n_min = int(min_ms * fs / 1000)
    for s, e in runs(act):
        if e - s < n_min:
            act[s:e] = False
    return act


# ---------------------------------------------------------------- SNR

def snr_db(x: np.ndarray, active: np.ndarray) -> float:
    """[paper] Equation 3, SNR = 10 log10(sigma_s^2 / sigma_n^2); sigma_s from samples inside
    activations and sigma_n from samples outside them ([claims] header, SNR reading (a))."""
    return float(10 * np.log10(np.var(x[active]) / np.var(x[~active])))


def snr_db_floor(x: np.ndarray, active: np.ndarray, fs: float = FS) -> float:
    """SNR reading (c): sigma_n from the lowest-energy 10% of 50 ms windows."""
    return float(10 * np.log10(np.var(x[active]) / noise_sigma(x, fs) ** 2))


def compare(a, b):
    """[paper] Methods 2.4: Shapiro-Wilk on each; two-tailed non-paired t-test when both are
    normal, otherwise Mann-Whitney. Returns (test name, p)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    normal = all(len(v) >= 3 and stats.shapiro(v).pvalue > 0.05 for v in (a, b))
    if normal:
        return "t-test", float(stats.ttest_ind(a, b).pvalue)
    return "Mann-Whitney", float(stats.mannwhitneyu(a, b, alternative="two-sided").pvalue)


def compare_many(groups):
    """[paper] Methods 2.4: ANOVA when every group is normal, otherwise Kruskal-Wallis."""
    groups = [np.asarray(g, float) for g in groups]
    normal = all(stats.shapiro(g).pvalue > 0.05 for g in groups)
    if normal:
        return "ANOVA", float(stats.f_oneway(*groups).pvalue)
    return "Kruskal-Wallis", float(stats.kruskal(*groups).pvalue)


# ---------------------------------------------------------------- one leg of one record

def overlaps(a: np.ndarray, b: np.ndarray) -> list[tuple[int, int]]:
    """Co-contraction by DT: the runs where both activation masks are on ([paper] Methods 2.3,
    "the superimposition between the activation intervals, assessed by DT, for TA and GL in
    the same stride")."""
    return runs(a & b)


CWT_CONFIGS = {
    # label: (denoising, threshold reading, minimum run and gap in ms, scale grid)
    "cwt_a": ("sln", "a", 30.0, "base"),
    "cwt_b": ("sln", "b", 30.0, "base"),
    "cwt_c": ("sln", "c", 30.0, "base"),
    "cwt_a_mln": ("mln", "a", 30.0, "base"),
    "cwt_a_nomerge": ("sln", "a", 0.0, "base"),
    "cwt_a_wide": ("sln", "a", 30.0, "wide"),
    "cwt_b_wide": ("sln", "b", 30.0, "wide"),
    "cwt_c_wide": ("sln", "c", 30.0, "wide"),
}
# Scale grids, as (lowest, highest pseudo-frequency in Hz, number of scales): "base" covers the
# band-pass, 20 to 450 Hz ([claims] header); "wide" runs from 10 Hz to the Nyquist frequency, a
# variant to see whether the maximum and minimum frequencies are set by the edges of the grid.
GRIDS = {"base": (20.0, 450.0, 32), "wide": (10.0, 1000.0, 48)}
DT_CONFIGS = {
    # label: (denoising, where the noise SD comes from, first threshold)
    "dt": ("sln", "bandpassed", "snr"),
    "dt_fixed": ("sln", "bandpassed", 0.05),
    "dt_densigma": ("sln", "denoised", 0.05),
    "dt_mln": ("mln", "bandpassed", "snr"),
}


def process_leg(rec, leg: str, cmap: dict, fs: float = FS):
    """Everything the claims need from one leg of one record.

    Returns (snr, strides_df, cocos_df):
      snr: one row per muscle, denoising mode and DT setting (`dt`: "dt", "dt_fixed" or
        "dt_densigma" of DT_CONFIGS, run on that denoising), with SNR readings (a), (b), (c) of
        the raw (band-passed, not denoised) and of the denoised signal, all with the activation
        mask of the DT on that denoised signal ([assumed]: the same mask for raw and denoised,
        so that only the signal changes), and the share of samples inside activations;
      strides_df: one row per stride: start and stop (samples), the ends of H and F and the
        toe-off (samples from the heel strike), and whether the stride is kept;
      cocos_df: one row per co-contraction in a kept stride, by method (CWT_CONFIGS and
        DT_CONFIGS), with onset and offset in samples from the heel strike and, for CWT,
        the maximum and minimum frequency.
    """
    ch = cmap[leg]
    ph = phases_from_levels(foot_levels(rec, ch["baso"]))
    cyc, ok, ph = strides(ph, fs)
    sig = {m: bandpass(physical(rec, ch[m]), fs) for m in ("TA", "GL")}
    den = {(m, mode): denoise(sig[m], mode) for m in sig for mode in ("sln", "mln")}
    act = {}
    for mode in ("sln", "mln"):
        for label, (_, src, pz) in DT_CONFIGS.items():
            for m in sig:
                ref = den[(m, mode)] if src == "denoised" else sig[m]
                act[(label, mode, m)] = double_threshold(den[(m, mode)], noise_sigma(ref, fs), fs, p_zeta=pz)
    snr_rows = []
    for m in sig:
        for mode in ("sln", "mln"):
            d = den[(m, mode)]
            for label in ("dt", "dt_fixed", "dt_densigma"):
                a = act[(label, mode, m)]
                row = {"muscle": m, "denoise": mode, "dt": label, "active_frac": float(a.mean())}
                # share of each tenth of the kept strides inside activations, for the timing check
                prof = np.zeros(10)
                for s, e in cyc[ok]:
                    idx = np.arange(e - s) * 10 // (e - s)
                    prof += np.bincount(idx, a[s:e], 10) / np.bincount(idx, minlength=10)
                for i in range(10):
                    row[f"act_{10 * i}"] = float(prof[i] / max(ok.sum(), 1))
                for kind, x in (("raw", sig[m]), ("den", d)):
                    row[f"{kind}_a"] = snr_db(x, a)
                    per = [snr_db(x[s:e], a[s:e]) for s, e in cyc[ok] if 0.05 < a[s:e].mean() < 0.95]
                    row[f"{kind}_b"] = float(np.mean(per)) if per else np.nan
                    row[f"{kind}_c"] = snr_db_floor(x, a, fs)
                snr_rows.append(row)
    snr = pd.DataFrame(snr_rows)

    grids = {g: scales_for(fs, *GRIDS[g]) for g in GRIDS}
    lens = cyc[:, 1] - cyc[:, 0]
    nfft = int(2 ** np.ceil(np.log2(lens.max() + 7 * grids["wide"][0].max() + 2))) if len(lens) else 1024
    banks = {g: CWTBank(grids[g][0], nfft) for g in grids}
    rows, srows = [], []
    for k, (s, e) in enumerate(cyc):
        p = ph[s:e]
        first = {q: (int(np.flatnonzero(p >= q)[0]) if (p >= q).any() else e - s) for q in (1, 2, 3)}
        row = {"stride": k, "start": int(s), "stop": int(e), "h_end": first[1], "f_end": first[2],
               "toe_off": first[3], "ok": bool(ok[k])}
        # Clock check: RMS of each denoised muscle in stance and in swing, from the footswitch
        # times as they are and shifted by half the stride.
        half = (e - s) // 2
        for m in ("TA", "GL"):
            x = den[(m, "sln")]
            for tag, off in (("", 0), ("_shift", half)):
                a0, a1 = s + off, e + off
                if a1 <= len(x):
                    seg = x[a0:a1]
                    row[f"{m}_stance{tag}"] = float(np.sqrt(np.mean(seg[:first[3]] ** 2)))
                    row[f"{m}_swing{tag}"] = float(np.sqrt(np.mean(seg[first[3]:] ** 2)))
        srows.append(row)
        if not ok[k]:
            continue
        w = {(mode, g): (banks[g](den[("TA", mode)][s:e]), banks[g](den[("GL", mode)][s:e]))
             for mode, g in {(c[0], c[3]) for c in CWT_CONFIGS.values()}}
        for label, (mode, reading, min_ms, g) in CWT_CONFIGS.items():
            for j, iv in enumerate(coscalogram_intervals(*w[(mode, g)], grids[g][1], reading,
                                                          n_min=int(min_ms * fs / 1000))):
                rows.append((k, label, j, *iv))
        for label, (mode, _, _) in DT_CONFIGS.items():
            for j, (a0, a1) in enumerate(overlaps(act[(label, mode, "TA")][s:e], act[(label, mode, "GL")][s:e])):
                rows.append((k, label, j, a0, a1, np.nan, np.nan, np.nan, np.nan))
    cocos = pd.DataFrame(rows, columns=["stride", "method", "n", "on", "off", "fmax", "fmin", "fmax_b", "fmin_b"])
    return snr, pd.DataFrame(srows), cocos


def process_all(records: list[str], legs=("LT", "RT"), fs: float = FS):
    """process_leg over records and legs, read one record at a time. Adds `record` and `leg`."""
    snrs, strs, cos, chans = [], [], [], []
    for r in records:
        rec = load(r)
        assert rec.fs == fs, (r, rec.fs)
        kinds = classify_channels(rec.d_signal)
        cmap = channel_map(rec.sig_name, kinds)
        for leg in legs:
            snr, st, co = process_leg(rec, leg, cmap, fs)
            for df in (snr, st, co):
                df.insert(0, "leg", leg)
                df.insert(0, "record", r)
            snrs.append(snr), strs.append(st), cos.append(co)
            chans.append({"record": r, "leg": leg, **{f"{m}_label": rec.sig_name[cmap[leg][m]]
                                                       for m in ("baso", "TA", "GL")}})
        del rec
    return (pd.concat(snrs, ignore_index=True), pd.concat(strs, ignore_index=True),
            pd.concat(cos, ignore_index=True), pd.DataFrame(chans))


# ---------------------------------------------------------------- simulation (Methods 2.2)

SIM_FS = 1000.0  # [paper] Methods 2.2, "a sampling frequency of fs = 1000 Hz, and a time window of =1 s"
SIM_SNRS = (5, 10, 15, 20)  # [paper] Methods 2.2


def simulate_muscle(rng, snr: float, centre: float, sd: float, alpha: float, fs: float = SIM_FS,
                    T: float = 1.0, shape: str = "gauss"):
    """One simulated sEMG signal and its ground-truth onset and offset (samples).

    [paper] Methods 2.2: a zero-mean Gaussian series band-pass filtered at 80 and 120 Hz,
    "truncated to simulate the sEMG activity due to the muscle activation", with time
    support 2 x alpha x sigma, plus independent zero-mean Gaussian background noise; the
    level set by the SNR of Equation 3. Read here as: the band-limited series is modulated
    by a Gaussian function of time with SD `sd`, truncated at +-alpha*sd (the dashed red
    truncated Gaussian of Figure 2), so that the activity runs from centre - alpha*sd to
    centre + alpha*sd. [assumed] fourth-order zero-phase Butterworth band-pass; sigma_s is
    the SD of the activity over its support and sigma_n that of the background noise (1).

    shape "rect" is the other reading of the passage ("The variation in sigma was achieved
    according to the desired value of the SNR"): sigma is the amplitude SD of the band-limited
    process, set by the SNR, and the process is truncated in time by a rectangular window over
    the same support, centre +- alpha*sd. The ground truth is the same.
    """
    n = int(T * fs)
    t = np.arange(n) / fs
    sos = signal.butter(4, [80, 120], btype="band", fs=fs, output="sos")
    bl = signal.sosfiltfilt(sos, rng.standard_normal(n))
    bl /= bl.std()
    on, off = centre - alpha * sd, centre + alpha * sd
    env = ((t >= on) & (t <= off)).astype(float)
    if shape == "gauss":
        env *= np.exp(-0.5 * ((t - centre) / sd) ** 2)
    act = env * bl
    sup = (t >= on) & (t <= off)
    act *= 10 ** (snr / 20) / act[sup].std()
    x = act + rng.standard_normal(n)
    return x, int(np.ceil(on * fs)), int(np.floor(off * fs))


def simulate_pair(rng, snr: float, fs: float = SIM_FS, shape: str = "gauss"):
    """Two simulated muscles whose activities overlap; the overlap is the ground-truth
    co-contraction ([paper] Methods 2.2, the yellow area of Figure 2).

    [assumed] (the paper gives no values): activity SD uniform in 40 to 100 ms, alpha uniform
    in 1.5 to 2.5 (support 120 to 500 ms), first centre uniform in 0.30 to 0.45 s, the second
    after it by a uniform fraction 0.3 to 0.8 of the sum of the two half-supports, so that
    they always overlap, and both supports inside the 1 s window.
    """
    while True:
        sd1, sd2 = rng.uniform(0.04, 0.10, 2)
        a1, a2 = rng.uniform(1.5, 2.5, 2)
        c1 = rng.uniform(0.30, 0.45)
        c2 = c1 + rng.uniform(0.3, 0.8) * (a1 * sd1 + a2 * sd2)
        if c1 - a1 * sd1 > 0.02 and c2 + a2 * sd2 < 0.98:
            break
    x1, on1, off1 = simulate_muscle(rng, snr, c1, sd1, a1, fs, shape=shape)
    x2, on2, off2 = simulate_muscle(rng, snr, c2, sd2, a2, fs, shape=shape)
    return x1, x2, (max(on1, on2), min(off1, off2))


def run_simulation(seed: int, n_pairs: int = 100, reading: str = "a", n_min_ms: float = 30.0,
                   denoise_mode: str = "sln", fs: float = SIM_FS, shape: str = "gauss") -> pd.DataFrame:
    """The CWT method on simulated pairs at each SNR. One row per detected interval, and one
    per pair with no detection. A detection is a true positive when it overlaps the
    ground-truth interval ([claims] sim-detection-accuracy criterion); onset and offset
    errors are taken from the true positive that overlaps it most.
    The signals go through the experimental pipeline: band-pass 20 to 450 Hz, denoising,
    CWT over 20 to 450 Hz, the 1% rule over the whole 1 s window. shape is that of
    simulate_muscle."""
    rng = np.random.default_rng(seed)
    scales, freqs = scales_for(fs)
    bank = CWTBank(scales, 4096)
    n_min = int(n_min_ms * fs / 1000)
    rows = []
    for snr in SIM_SNRS:
        for k in range(n_pairs):
            x1, x2, (g_on, g_off) = simulate_pair(rng, snr, fs, shape)
            d1 = denoise(bandpass(x1, fs), denoise_mode)
            d2 = denoise(bandpass(x2, fs), denoise_mode)
            iv = coscalogram_intervals(bank(d1), bank(d2), freqs, reading, n_min=n_min)
            ov = [max(0, min(e, g_off) - max(s, g_on)) for s, e, *_ in iv]
            best = int(np.argmax(ov)) if iv and max(ov) > 0 else -1
            for j, (s, e, *_) in enumerate(iv):
                rows.append({"snr": snr, "pair": k, "gt_on": g_on, "gt_off": g_off, "on": s, "off": e,
                             "tp": ov[j] > 0, "matched": j == best})
            if not iv:
                rows.append({"snr": snr, "pair": k, "gt_on": g_on, "gt_off": g_off, "on": np.nan,
                             "off": np.nan, "tp": False, "matched": False})
    df = pd.DataFrame(rows)
    df["td_on"] = (df.on - df.gt_on) / fs * 1000
    df["td_off"] = (df.off - df.gt_off) / fs * 1000
    return df
