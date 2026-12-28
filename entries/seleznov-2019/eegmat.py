"""Loading PhysioNet eegmat 1.0.0 and the measures of Seleznov et al. (2019).

Dataset: physionet:eegmat/1.0.0 (doi:10.13026/c2jq1p), read from
https://physionet.org/files/eegmat/1.0.0/<path> (or, when physionet.org does not answer, from
the same path in PhysioNet's open-data bucket physionet-open on S3), each file checked against
the SHA-256 that the version's SHA256SUMS.txt gives.

Where each parameter comes from:

- Channels, 19 sites of the 10-20 scheme: paper, Methods, EEG Recordings and Preprocessing.
- Last minute of rest, first minute of count: paper, Methods, Experiment Design ("we analyzed EEG
  during the last minute of rest state and the first minute of the mental arithmetic").
- Bands theta1 4.1-5.8, theta2 5.9-7.4, beta1 13-19.9, beta2 20-25 Hz: paper, Methods, EEG
  Frequency Ranges. A bin is in a band when its frequency is within the closed interval (a
  standard choice; at the 0.1 Hz resolution of 10 s segments the bounds fall on bins, at the
  1.95 Hz of 256 samples no bin lies in either theta band whichever way the bounds are taken).
- Welch PSD: paper, Methods, Power Spectral Density Maps. Segment length is open (claims file
  header): readings 256 samples with a Hann window (scipy default) and 10 s Hamming segments.
  Both are computed. Where they give different outcomes, the 10 s Hamming reading is adopted as
  an assumption: the paper gives its band edges to 0.1 Hz (4.1, 5.8, 5.9, 7.4, 19.9 Hz, Methods,
  EEG Frequency Ranges), the resolution of 10 s segments, it reports theta power, which has no
  bin at 256 samples, and it uses 10 s Hamming windows for its spectrogram (Methods, Detrended
  Fluctuation Analysis). Normalization: the claims file header's reading (a), tests on raw band
  power, is adopted as an assumption where the readings differ, as the Methods tie the
  normalization to plotting the maps. Band power is the sum of the bins in the band (claims file
  header: sum or mean cannot change a test).
- Spectrogram for DFA, 10 s Hamming windows advanced by 0.1 s: paper, Methods, Detrended
  Fluctuation Analysis, with the reading of "0.1 s overlap" the claims file header takes.
- DFA of order k on the band power series, crossover by AIC, alpha the slope above the
  crossover: paper, Methods, Detrended Fluctuation Analysis. Window sizes and the crossover fit
  are open; the claims file header fixes window sizes log-spaced from 4 samples to a quarter of
  the series (half as a variant) and the fit as a continuous two-segment line against one line,
  AIC from the residual sum of squares. Fixed here (standard choices): 20 log-spaced sizes,
  rounded to integers and made unique; at least 3 sizes on each side of a candidate crossover;
  AIC = m ln(RSS/m) + 2p with p = 2 for one line and p = 4 for the broken line (two slopes, an
  intercept and the crossover).
- Coherence, magnitude-squared (Bendat and Piersol), Welch-averaged cross-spectra, mean over the
  band's bins: paper, Methods, Coherence. Segment length open, as for the PSD. Surrogates: the
  Fourier phases of one signal of the pair shifted by a uniform random number in -pi..pi, 100
  times: paper, Methods, Coherence. Fixed here: the second signal of each pair (j in i < j) is
  the one randomized, and one set of 100 surrogates is drawn per channel and used for every pair
  it is the second signal of, under both segment readings (the paper draws per pair; the surrogate coherence of independent
  signals has the same distribution either way). Validity: the claims file header's one-sample
  t-test of the 100 surrogate coherences against the observed one, observed higher, p < 0.05.
"""
import hashlib
import io
import zlib

import fsspec
import numpy as np
import pandas as pd
from scipy import signal, stats

VERSION = "1.0.0"
BASES = (f"https://physionet.org/files/eegmat/{VERSION}/",
         # PhysioNet's open-data bucket, to which physionet.org/files redirects for most projects;
         # used only when physionet.org does not answer. Same version path, same SHA-256 checks.
         f"https://physionet-open.s3.amazonaws.com/eegmat/{VERSION}/")
_BASE = []
FS = 500


def base():
    """The first of BASES that serves the version's SHA256SUMS.txt (checked once per process)."""
    if not _BASE:
        import urllib.request
        for b in BASES:
            try:
                with urllib.request.urlopen(b + "SHA256SUMS.txt", timeout=20) as r:
                    if r.status == 200:
                        _BASE.append(b)
                        break
            except OSError:
                continue
        else:
            raise OSError("neither physionet.org nor the physionet-open bucket answered")
    return _BASE[0]
CHANNELS = ["Fp1", "Fp2", "F3", "F4", "Fz", "F7", "F8", "C3", "C4", "Cz",
            "P3", "P4", "Pz", "O1", "O2", "T3", "T4", "T5", "T6"]
BANDS = {"theta1": (4.1, 5.8), "theta2": (5.9, 7.4), "beta1": (13.0, 19.9), "beta2": (20.0, 25.0)}
STATES = ("rest", "count")
PAIRS = [(i, j) for i in range(19) for j in range(i + 1, 19)]


def fetch(path, sha256=None):
    """Read one file of the pinned version whole into memory, checking its SHA-256."""
    with fsspec.open(base() + path, "rb", block_size=2**20) as fh:
        data = fh.read()
    digest = hashlib.sha256(data).hexdigest()
    if sha256 is not None and digest != sha256:
        raise ValueError(f"{path}: SHA-256 {digest} differs from the list ({sha256})")
    return data, digest


def checksums():
    """The version's SHA256SUMS.txt as a dict path -> sha256."""
    data, _ = fetch("SHA256SUMS.txt")
    out = {}
    for line in data.decode().splitlines():
        if line.strip():
            h, p = line.split(maxsplit=1)
            out[p.strip()] = h
    return out


def parse_edf(data):
    """Parse EDF bytes: header fields and physical signals (dict label -> float array)."""
    h = data[:256]
    ns = int(h[252:256])
    nrec = int(h[236:244])
    off = 256

    def field(width):
        nonlocal off
        vals = [data[off + i * width: off + (i + 1) * width].decode("ascii").strip() for i in range(ns)]
        off += ns * width
        return vals

    labels = field(16); field(80); units = field(8)
    pmin = np.array(field(8), float); pmax = np.array(field(8), float)
    dmin = np.array(field(8), float); dmax = np.array(field(8), float)
    prefilter = field(80); nsamp = np.array(field(8), int); field(32)
    header = dict(start=h[168:184].decode(), n_records=nrec, record_s=float(h[244:252]),
                  labels=labels, units=units, prefilter=prefilter, samples_per_record=nsamp,
                  header_bytes=int(h[184:192]))
    rec = np.frombuffer(data[off: off + nrec * nsamp.sum() * 2], dtype="<i2").reshape(nrec, nsamp.sum())
    edges = np.concatenate([[0], np.cumsum(nsamp)])
    sigs = {}
    for k, lab in enumerate(labels):
        raw = rec[:, edges[k]:edges[k + 1]]
        if lab == "EDF Annotations":
            header["annotations"] = raw.astype("<i2").tobytes()
            continue
        gain = (pmax[k] - pmin[k]) / (dmax[k] - dmin[k])
        sigs[lab] = (raw.reshape(-1).astype(float) - dmin[k]) * gain + pmin[k]
    return header, sigs


def subject_info():
    data, digest = fetch("subject-info.csv")
    return pd.read_csv(io.BytesIO(data)), digest


def load_record(subject, state, sums):
    """The 19 EEG channels (19 x 30000, microvolts) of the analysed minute of one record.

    Rest: last 60 s of the _1 file; count: first 60 s of the _2 file (Methods, Experiment Design).
    """
    path = f"{subject}_{1 if state == 'rest' else 2}.edf"
    data, digest = fetch(path, sums[path])
    header, sigs = parse_edf(data)
    x = np.vstack([sigs["EEG " + c] for c in CHANNELS])
    n = 60 * FS
    seg = x[:, -n:] if state == "rest" else x[:, :n]
    return seg, header, digest, x.shape[1]


def band_mask(f, band):
    lo, hi = BANDS[band]
    return (f >= lo - 1e-9) & (f <= hi + 1e-9)


WELCH = {"a_256_hann": dict(window="hann", nperseg=256),
         "b_10s_hamming": dict(window="hamming", nperseg=10 * FS)}


def band_power(x, reading):
    """Welch band power (sum of bins), array channels x bands; NaN where a band has no bin."""
    f, p = signal.welch(x, fs=FS, **WELCH[reading], axis=-1)
    out = np.full((x.shape[0], len(BANDS)), np.nan)
    for b, band in enumerate(BANDS):
        m = band_mask(f, band)
        if m.any():
            out[:, b] = p[:, m].sum(axis=1)
    return out


def band_power_series(x):
    """Spectrogram (10 s Hamming, step 0.1 s) band power series, array channels x bands x frames."""
    f, t, s = signal.spectrogram(x, fs=FS, window="hamming", nperseg=10 * FS,
                                 noverlap=10 * FS - FS // 10, axis=-1, mode="psd")
    return np.stack([s[:, band_mask(f, band), :].sum(axis=1) for band in BANDS], axis=1)


def scales(n_points, top=4):
    """Window sizes, log-spaced from 4 to n_points // top."""
    return np.unique(np.round(np.logspace(np.log10(4), np.log10(n_points // top), 20)).astype(int))


def dfa_fluct(y, ns, order):
    """F(n) of DFA of the given order (polynomial degree of the detrending fit)."""
    prof = np.cumsum(y - y.mean())
    out = []
    for n in ns:
        m = len(prof) // n
        segs = prof[: m * n].reshape(m, n)
        t = np.arange(n)
        v = np.vander(t, order + 1)
        coef, *_ = np.linalg.lstsq(v, segs.T, rcond=None)
        res = segs.T - v @ coef
        out.append(np.sqrt(np.mean(res ** 2)))
    return np.array(out)


def crossover(lx, ly, min_side=3):
    """Index of the crossover by AIC (one line against a continuous broken line), or 0."""
    m = len(lx)
    a1 = np.polyfit(lx, ly, 1)
    rss1 = np.sum((ly - np.polyval(a1, lx)) ** 2)
    aic1 = m * np.log(rss1 / m) + 2 * 2
    best, best_aic = 0, aic1
    for k in range(min_side - 1, m - min_side):
        xk = lx[k]
        design = np.column_stack([np.ones(m), lx, np.maximum(0, lx - xk)])
        coef, *_ = np.linalg.lstsq(design, ly, rcond=None)
        rss = np.sum((ly - design @ coef) ** 2)
        aic = m * np.log(rss / m) + 2 * 4
        if aic < best_aic:
            best, best_aic = k, aic
    return best


def dfa_alpha(y, order=2, top=4, cross_from=None):
    """Long-range DFA exponent: slope of log F(n) on log n above the AIC crossover.

    cross_from, a tuple (ns, index), imposes another series' crossover (used for DFA1 and DFA3
    with the DFA2 crossover, claim dfa-orders-converge). Returns (alpha, crossover window size).
    """
    ns = scales(len(y), top)
    lx = np.log10(ns)
    ly = np.log10(dfa_fluct(y, ns, order))
    k = crossover(lx, ly) if cross_from is None else cross_from
    return np.polyfit(lx[k:], ly[k:], 1)[0], ns[k], k


def phase_surrogates(x, n_sur, rng):
    """Phase-randomized surrogates (n_sur x len) of one signal (Methods, Coherence)."""
    fx = np.fft.rfft(x)
    ph = rng.uniform(-np.pi, np.pi, size=(n_sur, fx.size))
    ph[:, 0] = 0
    if x.size % 2 == 0:
        ph[:, -1] = 0
    rot = np.empty(ph.shape, complex)  # exp(i ph)
    rot.real, rot.imag = np.cos(ph), np.sin(ph)
    rot *= fx
    return np.fft.irfft(rot, n=x.size, axis=-1)


def _segment_ffts(x, nperseg, window):
    """Windowed, detrended (constant) segment FFTs with 50% overlap, as scipy.signal.csd does."""
    step = nperseg - nperseg // 2
    nseg = (x.shape[-1] - nperseg) // step + 1
    idx = np.arange(nperseg)[None, :] + step * np.arange(nseg)[:, None]
    seg = x[..., idx]  # a copy, so the steps below can work in place
    seg -= seg.mean(axis=-1, keepdims=True)
    seg *= signal.get_window(window, nperseg)
    return np.fft.rfft(seg, axis=-1), np.fft.rfftfreq(nperseg, 1 / FS)


def coherence_with_surrogates(x, readings, rng, n_sur=100, chunk=10):
    """Band coherence of all 171 pairs, the 100 surrogate coherences, and validity, per reading.

    Returns a dict reading -> (coh (pairs x bands), sur (pairs x bands x n_sur), valid (pairs x
    bands, bool)), with NaN for bands with no bin at this segment length. The coherence equals
    scipy.signal.coherence with the same window and segment length. One set of surrogates serves
    every reading. They are made a few at a time, which keeps the arrays small and the random
    stream the same as drawing all at once.
    """
    nb = len(BANDS)
    spec, bins, sur_spec = {}, {}, {}
    for r in readings:
        X, f = _segment_ffts(x, WELCH[r]["nperseg"], WELCH[r]["window"])  # ch x seg x freq
        keep = np.any([band_mask(f, b) for b in BANDS], axis=0)
        spec[r] = X[..., keep]
        bins[r] = (keep, [band_mask(f[keep], b) for b in BANDS])
        sur_spec[r] = []
    for j in range(x.shape[0]):
        parts = {r: [] for r in readings}
        for start in range(0, n_sur, chunk):
            s = phase_surrogates(x[j], min(chunk, n_sur - start), rng)
            for r in readings:
                S, _ = _segment_ffts(s, WELCH[r]["nperseg"], WELCH[r]["window"])
                parts[r].append(S[..., bins[r][0]])
        for r in readings:
            sur_spec[r].append(np.concatenate(parts[r]))  # n_sur x seg x freq
    out = {}
    for r in readings:
        X, bm = spec[r], bins[r][1]
        pxx = np.mean(np.abs(X) ** 2, axis=1)  # ch x freq
        pss = [np.mean(np.abs(S) ** 2, axis=1) for S in sur_spec[r]]
        coh = np.full((len(PAIRS), nb), np.nan)
        sur = np.full((len(PAIRS), nb, n_sur), np.nan)
        for p, (i, j) in enumerate(PAIRS):
            cxy = np.abs(np.mean(X[i] * np.conj(X[j]), axis=0)) ** 2 / (pxx[i] * pxx[j])
            cs = np.abs(np.mean(X[i][None] * np.conj(sur_spec[r][j]), axis=1)) ** 2 / (pxx[i][None] * pss[j])
            for b in range(nb):
                if bm[b].any():
                    coh[p, b] = cxy[bm[b]].mean()
                    sur[p, b] = cs[:, bm[b]].mean(axis=1)
        t, pv = stats.ttest_1samp(sur, coh[..., None], axis=-1, alternative="less")
        out[r] = (coh, sur, (pv < 0.05) & np.isfinite(coh))
    return out


def seed(paper_claim):
    return zlib.crc32(paper_claim.encode())


def dfa_record(x):
    """DFA exponents of one record, dict name -> array channels x bands.

    'o1', 'o2', 'o3': orders 1 to 3 with window sizes up to a quarter of the series and the
    order-2 crossover for all three (claim dfa-orders-converge); 'o2_half': order 2 with window
    sizes up to half the series (variant of the claims file header); 'cross': the order-2
    crossover window size.
    """
    bp = band_power_series(x)
    out = {k: np.zeros(bp.shape[:2]) for k in ("o1", "o2", "o3", "o2_half", "cross")}
    for c in range(bp.shape[0]):
        for b in range(bp.shape[1]):
            y = bp[c, b]
            a2, n2, k2 = dfa_alpha(y, 2)
            out["o2"][c, b], out["cross"][c, b] = a2, n2
            out["o1"][c, b] = dfa_alpha(y, 1, cross_from=k2)[0]
            out["o3"][c, b] = dfa_alpha(y, 3, cross_from=k2)[0]
            out["o2_half"][c, b] = dfa_alpha(y, 2, top=2)[0]
    return out


def coherence_task(args):
    """Worker for a process pool: (x, seed) -> dict reading -> (coh, valid, mean surrogate coherence)."""
    x, sd = args
    res = coherence_with_surrogates(x, list(WELCH), np.random.default_rng(sd))
    return {r: (coh, valid, sur.mean(axis=-1)) for r, (coh, sur, valid) in res.items()}


def wilcoxon_sites(rest, count):
    """Rest against count per site, Wilcoxon signed-rank (two-sided, SciPy default).

    rest, count: subjects x sites. Returns p (sites) and the difference of the medians, count
    minus rest (the direction, claims file header). Sites with all differences zero get p = 1.
    """
    p = np.ones(rest.shape[1])
    for k in range(rest.shape[1]):
        r, c = rest[:, k], count[:, k]
        ok = np.isfinite(r) & np.isfinite(c)
        if ok.sum() >= 2 and np.any(r[ok] != c[ok]):
            p[k] = stats.wilcoxon(r[ok], c[ok]).pvalue
    return p, np.nanmedian(count, axis=0) - np.nanmedian(rest, axis=0)


def signed_rank_direction(rest, count):
    """Matched-pairs rank-biserial correlation per site or pair, and the numbers of subjects up and down.

    (sum of the ranks of the increases minus that of the decreases) / sum of all ranks, on the
    subjects and nonzero differences the Wilcoxon test uses; its sign is the direction the test
    itself finds. A check only: the outcomes take the direction from the group medians
    (wilcoxon_sites), as the paper and the claims file header do.
    """
    n = rest.shape[1]
    r, up, down = np.zeros(n), np.zeros(n, int), np.zeros(n, int)
    for k in range(n):
        d = count[:, k] - rest[:, k]
        d = d[np.isfinite(d) & (d != 0)]
        up[k], down[k] = np.sum(d > 0), np.sum(d < 0)
        if len(d):
            ranks = stats.rankdata(np.abs(d))
            r[k] = (ranks[d > 0].sum() - ranks[d < 0].sum()) / ranks.sum()
    return r, up, down


def mwu_sites(a, b):
    """Mann-Whitney U per site between two groups (two-sided); a variant, not in the paper."""
    p = np.ones(a.shape[1])
    for k in range(a.shape[1]):
        x, y = a[:, k], b[:, k]
        x, y = x[np.isfinite(x)], y[np.isfinite(y)]
        if len(x) >= 2 and len(y) >= 2:
            p[k] = stats.mannwhitneyu(x, y).pvalue
    return p


def site_rule(shows, opposite):
    """The claims file's site rule over the named sites (boolean arrays over them).

    reproduced: more than half show it and none shows a significant change the other way;
    partially_reproduced: at least one shows it but not more than half;
    not_reproduced: otherwise, which includes more than half showing it with a significant change
    the other way at a named site (the header's "otherwise not reproduced").
    """
    n, k = len(shows), int(np.sum(shows))
    if k > n / 2:
        return "reproduced" if not np.any(opposite) else "not_reproduced"
    if k >= 1:
        return "partially_reproduced"
    return "not_reproduced"
