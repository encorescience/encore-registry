"""Load DRYAD:c89124p (version 23836) and compute the measures of Ewell et al. (2019).

The dataset is one zip of MATLAB files, processed by the authors: for each rest or foraging period, 500 ms of LFP around
every candidate high-frequency oscillation (HFO) with its features, class and running speed, and one structure per neuron
(rate maps, map measures, spikes around each HFO). It has no continuous LFP, no positions and no spike waveforms.

Where each choice comes from (M and O numbers are those of the claims file's header):
- Detected events, their inclusion (peak FFT power test of M1) and their classes: as deposited. O1 (channel), O2 (stretch
  for the mean and SD) and O3 (time of the event) are therefore the authors' own.
- bandpass, moving_rms, detect: M1 (Methods, "Detection of high-frequency oscillations") with the deposited code
  (code/+detectHFOs/bp.m and detectHFO.m) where they differ: an RMS window of 6 samples (3 ms; the Methods say 5 points,
  2.5 ms), a minimum duration of 6 ms, merging within 10 ms (the Methods say 6 ms), 10 peaks of the rectified trace (five
  cycles). The recovered thresholds (recover_threshold) fit 6 samples better than 5, which supports following the code.
  detect takes the Methods' window and merging as arguments (METHODS), so that they can be run as a variant.
- fft_rule: the last step of M1 (Methods, "Detection of high-frequency oscillations"), which the deposited code does not
  hold: an event is kept when its peak FFT power above 150 Hz exceeds that at 75 to 125 Hz. The Methods do not name the
  taper. The deposited spectra (CL_eegfft) are those of the raw 500 ms segment averaged over nine Slepian tapers
  (time-bandwidth 5), found by comparison with the traces, so spectrum does the same.
- cluster: M2 (Methods, "Classification of high-frequency oscillations"), k-means with k = 2 on features over their maximum.
- signed_rank: MATLAB's signrank, which the Methods imply by naming Matlab: zero differences dropped, exact for 15 or fewer
  differences, else the normal approximation with tie correction and no continuity correction. It returns the
  deposited p-values, which is how the choice was checked.
- modulation windows: M3; bins 23 to 27 (from 1) are "during", as the deposited README says; bins 1 to 5 are 500 to 400 ms before.
- kruskal_tukey: Kruskal-Wallis, then Tukey-Kramer on mean ranks (MATLAB's multcompare after kruskalwallis), as the Results name.
- Peak rate of 2 Hz for a map to count: M5.
"""

from __future__ import annotations

import functools
import hashlib
import io
import itertools
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.io
from scipy import signal, stats

DATASET = "dryad:c89124p/23836"
# Dryad files need a token, so the registry stages the pinned version here before a run (docs/archives/dryad.md).
FOLDER = Path("/tmp") / "dryad" / "c89124p" / "23836"
ZIP = "Ewell et al 2019.zip"
MD5 = "4460e58246fbb39f928e45293f1ee5ce"  # from https://datadryad.org/api/v2/versions/23836/files
ROOT = "Ewell et al 2019/"
PERIODS = ["sleep1", "begin1", "begin2", "begin3", "begin4", "sleep2"]
CA3_SESSION = 13
ONSET = 500  # sample of the 1001-sample segment at which the event starts (see recover_threshold)
WINDOW = 6  # samples of the RMS window, detectHFO.m: floor(0.003 * Fs)
METHODS = dict(window=5, merge=0.006)  # what the Methods say instead, for detect
PHFO, RIPPLE_LIKE = 1, 2  # clustInfo codes, README


class Data:
    """The zip, checked against Dryad's MD5 and read in place."""

    def __init__(self):
        path = FOLDER / ZIP
        with open(path, "rb") as f:
            if hashlib.file_digest(f, "md5").hexdigest() != MD5:
                raise ValueError(f"{ZIP} is not the file of {DATASET}")
        self.zip = zipfile.ZipFile(path)
        self.names = set(self.zip.namelist())

    def mat(self, name):
        """The variables of one .mat file."""
        raw = scipy.io.loadmat(io.BytesIO(self.zip.read(ROOT + name)), squeeze_me=True, struct_as_record=False)
        return {k: v for k, v in raw.items() if not k.startswith("__")}

    def struct(self, session, period, name):
        """FvsAmp, SW or speedHFO of one period, or None when the file is absent."""
        path = f"data/LFP Data/{session}/{period}/{name}.mat"
        if ROOT + path not in self.names:
            return None
        return next(iter(self.mat(path).values()))

    def sessions(self) -> pd.DataFrame:
        """SessionDetails.mat, one row per session, numbered from 1."""
        table = pd.DataFrame(self.mat("data/LFP Data/SessionDetails.mat"))
        table.index = np.arange(1, len(table) + 1)
        return table

    def neurons(self):
        """N2019.mat without the CA3 session, which the README says is not in the study."""
        return [n for n in self.mat("data/Single Unit Data/N2019.mat")["N"] if n.dataDef != CA3_SESSION]


def load_periods(data: Data, drop_copy=True) -> list[dict]:
    """One dict per rest or foraging period with events. drop_copy leaves out session 6 sleep2, a copy of its sleep1."""
    rats = data.sessions().animal
    out = []
    for s in range(1, 19):
        for p in PERIODS:
            f = data.struct(s, p, "FvsAmp")
            if f is None or (drop_copy and (s, p) == (6, "sleep2")):
                continue
            w, v = data.struct(s, p, "SW"), data.struct(s, p, "speedHFO")
            n = np.size(f.include)
            include = np.atleast_1d(f.include).astype(bool)
            kind = np.zeros(n, int)
            if hasattr(f, "clustInfo") and np.size(f.clustInfo):
                kind[include] = np.atleast_1d(f.clustInfo)
            axis = w.CL_f.reshape(n, -1)[0]
            out.append(dict(
                session=s, period=p, rat=str(rats[s]), control=s < 5, include=include, kind=kind,
                freq=np.atleast_1d(f.FrequencyPeak).astype(float), env=np.abs(np.atleast_1d(f.slowWavePeak).astype(float)),
                cell=w.raw_CL.reshape(n, -1), rad=w.raw_R.reshape(n, -1), slow=w.SW_CL.reshape(n, -1),
                slow_rad=w.SW_R.reshape(n, -1), power=w.CL_eegfft.reshape(n, -1), axis=axis,
                fs=float(round((axis[1] - axis[0]) * w.raw_CL.reshape(n, -1).shape[1])),
                speed=None if v is None else np.atleast_1d(v.instSpeed).astype(float),
                around=None if v is None else v.VelAround.reshape(n, -1)))
    return out


def event_table(periods) -> pd.DataFrame:
    """One row per candidate event."""
    rows = []
    for x in periods:
        t = pd.DataFrame(dict(include=x["include"], kind=x["kind"], freq=x["freq"], env=x["env"],
                              env500=np.abs(x["slow"]).max(1)))
        t["speed"] = np.nan if x["speed"] is None else x["speed"]
        # O7 (b): mean over 500 ms centred on the event; camera frames are 1/30 s and frame 91 (from 0) is the event
        t["speed500"] = np.nan if x["around"] is None else np.nanmean(x["around"][:, 91 - 7:91 + 8], axis=1)
        t["session"], t["period"], t["rat"], t["control"] = x["session"], x["period"], x["rat"], x["control"]
        t["event"] = np.arange(len(t))
        rows.append(t)
    t = pd.concat(rows, ignore_index=True)
    t["type"] = np.where(~t.include, "not included", np.where(t.control, "control ripple",
                         np.where(t.kind == PHFO, "pHFO", "ripple-like")))
    return t


# --- detection -----------------------------------------------------------------------------------------------------

@functools.lru_cache
def bandpass(fs: float) -> np.ndarray:
    """The filter of bp.m: firpmord's order for its bands and ripples, then the equiripple design."""
    bands, dev = (140, 150, 800, 810), (0.00056234132519, 0.028774368332, 0.00056234132519)
    orders = []
    for lo, hi, a, b in ((bands[0], bands[1], dev[0], dev[1]), (bands[2], bands[3], dev[1], dev[2])):
        l1, l2 = np.log10(min(a, b)), np.log10(max(a, b))
        d = (5.309e-3 * l1**2 + 7.114e-2 * l1 - 4.761e-1) * l2 - (2.66e-3 * l1**2 + 5.941e-1 * l1 + 4.278e-1)
        width = (hi - lo) / fs
        orders.append(d / width - (11.01217 + 0.51244 * (l1 - l2)) * width + 1)
    n = int(np.ceil(max(orders)) - 1)
    n += n % 2
    return signal.remez(n + 1, [0, *bands, fs / 2], [0, 1, 0], weight=[dev[1] / dev[0], 1, dev[1] / dev[2]], fs=fs,
                        grid_density=20, maxiter=100)


def bandpass_segments(x, fs, twice=True) -> np.ndarray:
    """Zero-phase band-pass of each row (forward and back, as filtfilt in detectHFO.m), ends reflected."""
    b = bandpass(fs)
    kernel = np.convolve(b, b) if twice else b
    pad = min(2 * len(b), x.shape[1] - 1)
    y = np.pad(x, ((0, 0), (pad, pad)), "reflect", reflect_type="odd")
    return signal.fftconvolve(y, kernel[None], mode="same", axes=1)[:, pad:-pad]


def moving_rms(x, n=WINDOW) -> np.ndarray:
    c = np.cumsum(np.pad(np.atleast_2d(x) ** 2, ((0, 0), (1, 0))), axis=1)
    return np.sqrt(np.maximum(c[:, n:] - c[:, :-n], 0) / n)


def recover_threshold(filtered, n=WINDOW, onset=ONSET):
    """The RMS threshold of a period, from its events: the value crossed between samples `onset` and `onset` + 1 by most
    of them. Returns it with the share of events that cross it there (NaN when under half do)."""
    r = moving_rms(filtered, n)
    lo, hi = r[:, onset], r[:, onset + 1]
    grid = np.unique(np.r_[lo, hi])
    count = ((lo[:, None] <= grid) & (hi[:, None] > grid)).sum(0)
    share = count.max() / len(lo)
    return (grid[count.argmax()] if share >= 0.5 else np.nan), share


def spectrum(raw, fs):
    """Power of each row (nine Slepian tapers, time-bandwidth 5) and its frequencies, as the deposited CL_eegfft."""
    raw = np.atleast_2d(raw)
    n = raw.shape[1]
    tapers = signal.windows.dpss(n, 5, 9)
    return (np.abs(np.fft.rfft(raw[:, None] * tapers[None], axis=2)) ** 2).mean(1), np.arange(n // 2 + 1) * fs / n


def fft_rule(raw, fs) -> np.ndarray:
    """The last step of M1 for each row: peak power above 150 Hz (to 600 Hz, M2) larger than at 75 to 125 Hz."""
    p, f = spectrum(raw, fs)
    return p[:, (f > 150) & (f <= 600)].max(1) > p[:, (f >= 75) & (f <= 125)].max(1)


def detect(trace, threshold, peak_threshold, fs, peaks=10, window=WINDOW, merge=0.010):
    """detectHFO.m on one filtered trace: (first sample, last sample, rectified peaks above peak_threshold) per event."""
    over = np.diff(np.r_[0, (moving_rms(trace, window)[0] > threshold).astype(int), 0])
    start, stop = np.flatnonzero(over == 1), np.flatnonzero(over == -1)
    long = stop - start >= 0.006 * fs
    start, stop = start[long], stop[long]
    if not len(start):
        return []
    apart = start[1:] - stop[:-1] >= round(merge * fs)
    start, stop = start[np.r_[True, apart]], stop[np.r_[apart, True]]
    out = []
    for i, j in zip(start, stop):
        a = np.abs(trace[i:j + 1])
        k = int((a[signal.find_peaks(a)[0]] > peak_threshold).sum())
        if k >= peaks:
            out.append((int(i), int(j), k))
    return out


def reconstruct(x):
    """Add to a period its filtered traces, recovered threshold and each event's length in samples (NaN if not found)."""
    x["filtered"] = bandpass_segments(x["cell"], x["fs"])
    x["threshold"], x["share"] = recover_threshold(x["filtered"])
    length, tenth = [], []
    for h in x["filtered"]:
        found = [e for e in detect(h, x["threshold"], 0, x["fs"], 1) if e[0] <= ONSET + 3 and e[1] > ONSET] \
            if np.isfinite(x["threshold"]) else []
        length.append(found[0][1] - ONSET if found else np.nan)
        a = np.abs(h[ONSET:ONSET + int(length[-1]) + 1]) if found else np.zeros(1)
        p = np.sort(a[signal.find_peaks(a)[0]])[::-1]
        tenth.append(p[9] if len(p) >= 10 else np.nan)
    x["length"], x["tenth_peak"] = np.array(length), np.array(tenth)


def raw_artifact(kind, fs, length) -> np.ndarray:
    """An artifact centred in `length` samples. kind: "step" (4000 uV on the second half) or the milliseconds per phase of
    a biphasic artifact from -3000 to 3000 uV (0 for one sample per phase, inf for the two halves of the trace)."""
    y = np.zeros(length)
    mid = length // 2
    if kind == "step":
        y[mid:] = 4000
    elif np.isinf(kind):
        y[:mid], y[mid:] = -3000, 3000
    else:
        n = max(1, int(kind * fs / 1000))
        y[mid - n:mid], y[mid:mid + n] = -3000, 3000
    return y


def artifact(kind, fs, length) -> np.ndarray:
    """raw_artifact after the zero-phase band-pass."""
    b = bandpass(fs)
    margin = 4000
    return signal.fftconvolve(raw_artifact(kind, fs, length + 2 * margin), np.convolve(b, b), mode="same")[margin:margin + length]


# --- classes ---------------------------------------------------------------------------------------------------------

def cluster(freq, env, max_freq, max_env, start):
    """k-means (k = 2, Lloyd) on the features over their maxima, from `start` [[Hz, uV], [Hz, uV]]. True for pHFO, the
    cluster with the higher frequency."""
    scale = np.array([max_freq, max_env])
    x, c = np.c_[freq, env] / scale, np.asarray(start, float) / scale
    for _ in range(500):
        label = ((x[:, None] - c) ** 2).sum(2).argmin(1)
        new = np.array([x[label == k].mean(0) if (label == k).any() else c[k] for k in (0, 1)])
        if np.allclose(new, c):
            break
        c = new
    return label == c[:, 0].argmax()


def density_peaks(freq, env, bandwidth=1.0, floor=0.1):
    """Local maxima of a Gaussian kernel density (Scott's rule times `bandwidth`) above `floor` of the highest."""
    k = stats.gaussian_kde(np.c_[freq, env].T, bw_method=len(freq) ** (-1 / 6) * bandwidth)
    f, e = np.arange(150, 400, 2.0), np.arange(0, 1500, 10.0)
    g = k(np.array([a.ravel() for a in np.meshgrid(f, e, indexing="ij")])).reshape(len(f), len(e))
    return _peaks(g, f, e, floor), (f, e, g)


def histogram_peaks(freq, env, bins, smooth, floor=0.1):
    """The same on a 2-D histogram (150 to 350 Hz, 0 to 1000 uV) smoothed by a Gaussian of `smooth` bins."""
    from scipy.ndimage import gaussian_filter
    h, f, e = np.histogram2d(freq, env, bins=[np.linspace(150, 350, bins + 1), np.linspace(0, 1000, bins + 1)])
    return _peaks(gaussian_filter(h, smooth, mode="constant"), (f[1:] + f[:-1]) / 2, (e[1:] + e[:-1]) / 2, floor)


def _peaks(g, f, e, floor):
    from scipy.ndimage import maximum_filter
    top = np.argwhere((g == maximum_filter(g, 3)) & (g > floor * g.max()))
    return sorted(((float(f[i]), float(e[j]), float(g[i, j] / g.max())) for i, j in top), key=lambda p: -p[2])


# --- neurons ---------------------------------------------------------------------------------------------------------

def vector(v) -> np.ndarray:
    return np.atleast_1d(np.asarray(v, float))


def event_rates(v) -> np.ndarray:
    """ratePHFO or rateSWR as events x 50 bins of 20 ms, in Hz."""
    v = np.asarray(v, float)
    return v.reshape(-1, 50) if v.size else np.zeros((0, 50))


def signed_rank(d) -> float:
    d = np.asarray(d, float)
    d = d[d != 0]
    n = len(d)
    if n == 0:
        return 1.0
    r = stats.rankdata(np.round(np.abs(d), 9))
    w = min(r[d > 0].sum(), r[d < 0].sum())
    if n <= 15:
        sums = np.zeros(1)
        for x in r:
            sums = np.concatenate([sums, sums + x])
        return float(min(1, 2 * np.mean(sums <= w + 1e-9)))
    ties = np.unique(r, return_counts=True)[1]
    sd = np.sqrt((n * (n + 1) * (2 * n + 1) - 0.5 * (ties**3 - ties).sum()) / 24)
    return float(2 * stats.norm.sf(abs((w - n * (n + 1) / 4) / sd)))


def modulation(rates, during=slice(22, 27), before=slice(0, 5)):
    """p of the signed-rank test (M3) and the mean change in rate (Hz)."""
    d = rates[:, during].mean(1) - rates[:, before].mean(1)
    return signed_rank(d), d.mean()


def neuron_table(neurons) -> pd.DataFrame:
    rows = []
    for i, n in enumerate(neurons):
        row = dict(neuron=i, session=int(n.dataDef), control=n.dataDef < 5, unit=n.t)
        for name, rates, stored in (("ripple", n.rateSWR, n.sigModSWR), ("phfo", n.ratePHFO, n.sigModPHFO)):
            r = event_rates(rates)
            row[f"n_{name}"] = len(r)
            row[f"stored_{name}"] = float(stored)
            row[f"p_{name}"], row[f"change_{name}"] = modulation(r) if len(r) else (np.nan, np.nan)
            row[f"p6_{name}"], row[f"change6_{name}"] = modulation(r, slice(22, 28)) if len(r) else (np.nan, np.nan)
        rows.append(row)
    return pd.DataFrame(rows)


def map_table(neurons) -> pd.DataFrame:
    """One row per neuron and analysed foraging period, with the authors' map measures."""
    rows = []
    for i, n in enumerate(neurons):
        k = len(vector(n.peakBinRate))
        maps = np.asarray(n.rateMap, float).reshape(np.shape(n.rateMap)[0], np.shape(n.rateMap)[1], -1)
        halves = np.asarray(n.rateMapSplit, dtype=object).reshape(k, 2) if k else []
        for j in range(k):
            v = maps[:, :, j][np.isfinite(maps[:, :, j])]
            a, b = (np.asarray(h, float).ravel() for h in halves[j])
            ok = np.isfinite(a) & np.isfinite(b)
            corr = np.corrcoef(a[ok], b[ok])[0, 1] if ok.sum() > 2 and a[ok].std() > 0 and b[ok].std() > 0 else np.nan
            flat = np.nan
            if v.size and v.mean() > 0:
                q = v[v > 0] / v.mean()
                flat = float((q * np.log2(q)).sum() / v.size)
            rows.append(dict(neuron=i, session=int(n.dataDef), control=n.dataDef < 5, map=j,
                             peak=vector(n.peakBinRate)[j], map_peak=v.max() if v.size else 0.0,
                             mean_rate=vector(n.avgRate)[j], information=vector(n.information)[j],
                             information_flat=flat, sparsity=vector(n.sparsity)[j], stability=vector(n.sessCorr)[j],
                             stability_recomputed=corr, n_phfo=int(vector(n.numHFO)[j]), stored_active=int(vector(n.active)[j])))
    return pd.DataFrame(rows)


def spikes_in_phfos(neurons) -> pd.DataFrame:
    """Spikes per epileptic neuron and analysed foraging period with pHFOs, and how many fell in pHFOs, as deposited."""
    rows = []
    for i, n in enumerate(neurons):
        if n.dataDef < 5:
            continue
        k = len(vector(n.numHFO))
        every, inside = (([a] if k == 1 else list(a)) for a in (n.allSpikeTimes, n.spikeDuringHFO))
        for j in range(k):
            if vector(n.numHFO)[j] > 0:
                rows.append(dict(neuron=i, session=int(n.dataDef), map=j, spikes=np.size(every[j]), inside=np.size(inside[j]),
                                 peak=vector(n.peakBinRate)[j]))
    return pd.DataFrame(rows)


# --- tests -----------------------------------------------------------------------------------------------------------

def kruskal_tukey(groups: dict):
    """Kruskal-Wallis over the groups, then Tukey-Kramer on mean ranks. Returns H, p and one row per pair."""
    names = list(groups)
    x = np.concatenate([groups[k] for k in names])
    n = len(x)
    ranks = np.split(stats.rankdata(x), np.cumsum([len(groups[k]) for k in names])[:-1])
    ties = np.unique(x, return_counts=True)[1]
    var = n * (n + 1) / 12 - (ties**3 - ties).sum() / (12 * (n - 1))
    h, p = stats.kruskal(*groups.values())
    rows = []
    for i, j in itertools.combinations(range(len(names)), 2):
        d = ranks[i].mean() - ranks[j].mean()
        q = abs(d) / np.sqrt(var / 2 * (1 / len(ranks[i]) + 1 / len(ranks[j])))
        rows.append(dict(a=names[i], b=names[j], median_a=np.median(groups[names[i]]), median_b=np.median(groups[names[j]]),
                         rank_difference=d, p=float(stats.studentized_range.sf(q, len(names), np.inf))))
    return h, p, pd.DataFrame(rows)


def chi2_shares(a, n_a, b, n_b):
    """Chi-square test of two shares, without continuity correction (claims file)."""
    r = stats.chi2_contingency([[a, n_a - a], [b, n_b - b]], correction=False)
    return r.statistic, r.pvalue


def auc(x, reference) -> float:
    """Area under the ROC of a sliding threshold: the chance that a value of x exceeds one of reference."""
    return float(stats.mannwhitneyu(x, reference).statistic / (len(x) * len(reference)))


def quartiles(x, digits=1) -> str:
    q = np.percentile(np.asarray(x, float), [50, 25, 75])
    return f"{q[0]:.{digits}f} [{q[1]:.{digits}f}, {q[2]:.{digits}f}]"
