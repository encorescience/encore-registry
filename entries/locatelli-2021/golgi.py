"""Loading and measures for EBRAINS:JNFA-HDP (Golgi cell patch clamp, Locatelli et al. 2021).

The dataset version is pinned by its Knowledge Graph id (v1, doi:10.25493/JNFA-HDP, the only
published version). Files are streamed from the EBRAINS data proxy with fsspec into memory and
parsed with pyabf's header readers; nothing is written to disk.

Where each parameter comes from:

- STIM_DIGITAL_EPOCH: the stimulus time is the start of the epoch whose digital output is on in
  the files' own protocol (epoch 3 of the EPSC protocol, sample 2451 of 12900 at 50 kHz). Read
  from the files.
- BASAL_LIMIT_PA = -150: "recordings were discarded when the basal current at -70mV was negative
  to -150pA" (paper, Materials and Methods, Electrophysiological recordings; the claims file's
  criterion for golgi-passive-properties).
- LOWPASS_HZ = 1500: "EPSCs ... were averaged and digitally filtered at 1.5 kHz off-line" (paper,
  Materials and Methods, EPSC and TBS analysis). Used for event detection too; the paper gives no
  separate filter for detection (assumption, stated as such in the notebook).
- WINDOW_MS = 15: "synaptic currents were detected in the 15-ms window after a stimulus using a
  threshold-above-baseline detector" (same section; the claims file's criterion).
- Detection threshold k times the baseline noise SD, k = 3 or 5, and histogram bins of 0.2 ms:
  standard choices named in the claims file (fig1c-isolated-mepsc-latency, sepsc-frequency-poisson).
- Local baseline of the detector (median over 1 to 3 ms before each sample), minimum separation of
  peaks (0.5 ms in the evoked window, 1 ms for spontaneous events), the onset as the 20% point of
  the rise, and the blanking of the stimulus artefact (0.5 ms from the stimulus): standard choices
  for details the paper does not give; they are varied in the notebook where they could matter.
- The number of Gaussians: the peaks of the smoothed histogram that reach a quarter of the
  tallest (and 3 events), 1 ms apart, a standard automatic stand-in for "the number of peaks
  visible" (claims file); the number with the lowest BIC is a variant.
- The noise SD of the evoked-event detector (`detect`) is that of the trace less its 5 ms running
  median, with samples beyond 3 SD left out: a standard choice. Its baseline is the highest point
  in the 2 ms before a peak, as MiniAnalysis takes a local baseline, which suits overlapping evoked
  events but makes the amplitude of noise a peak-to-peak span.
- Spontaneous events are counted with `detect_spont`: the baseline is the median 4 to 1.5 ms
  before the peak, and the noise SD 1.4826 times the MAD of the trace less its 20 ms running median
  (10 and 50 ms shown as variants). Standard choices, checked on white noise and on synthetic EPSCs
  added to the recordings (`inject_events`, `recovered_rate`; amplitude and kinetics of the
  synthetic events are standard choices). Detection is shown on the inverted trace too, as the null
  for false detections.
"""
from __future__ import annotations

import io
import os
import time

import fsspec
import numpy as np
import pyabf
import requests
from scipy import ndimage, optimize, signal

KG_ID = "17196b79-04db-4ea4-bb69-d20aab6f1d62"  # EBRAINS JNFA-HDP v1
VERSION = "v1"
DOI = "10.25493/JNFA-HDP"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"

BASAL_LIMIT_PA = -150.0
LOWPASS_HZ = 1500.0
WINDOW_MS = 15.0
BLANK_MS = 0.4
MIN_LAT_MS = 1.0


def list_files():
    """The version's file list from the data proxy, as dicts (name, bytes, hash)."""
    for i in range(6):
        try:
            r = requests.get(BASE, params={"limit": 500}, timeout=60)
            r.raise_for_status()
            return r.json()["objects"]
        except Exception:
            if i == 5:
                raise
            time.sleep(2 * (i + 1))


def kg_document():
    """The version's public Knowledge Graph record (no account needed)."""
    r = requests.get(f"https://search.kg.ebrains.eu/api/groups/public/documents/{KG_ID}", timeout=60)
    r.raise_for_status()
    return r.json()


def _get(path, tries=6):
    """The bytes of one file, streamed into memory with fsspec; retried with a growing pause, as
    the data proxy now and then answers 500."""
    for i in range(tries):
        try:
            with fsspec.open(f"{BASE}/{path}", "rb") as f:
                return f.read()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))


def read_text(path):
    return _get(path).decode("utf-8", errors="replace")


class MemABF(pyabf.ABF):
    """pyabf.ABF read from bytes in memory (pyabf itself only opens paths)."""

    def __init__(self, data: bytes, name: str):
        self._preLoadData = True
        self._cacheStimulusFiles = False
        self.abfFilePath = "memory:" + name
        self.abfFolderPath = "memory:"
        self.stimulusFileFolder = "memory:"
        self.abfID = os.path.splitext(os.path.basename(name))[0]
        fb = io.BytesIO(data)
        self.abfVersion = {}
        sig = fb.read(4).decode("ascii", errors="ignore")
        if sig == "ABF2":
            self.abfVersion["major"] = 2
            self._readHeadersV2(fb)
        else:
            self.abfVersion["major"] = 1
            self._readHeadersV1(fb)
        self._makeAdditionalVariables()
        self._fileSize = len(data)
        raw = np.frombuffer(data, dtype=self._dtype, count=self.dataPointCount,
                            offset=self.dataByteStart)
        raw = raw.reshape(-1, self.channelCount).T
        self.data = raw.astype(np.float32)
        if self._dtype == np.int16:
            for i in range(self.channelCount):
                self.data[i] = self.data[i] * self._dataGain[i] + self._dataOffset[i]
        self.setSweep(0)


def read_abf(path) -> MemABF:
    return MemABF(_get(path), path)


def header_dump(abf):
    """Every field of every header section pyabf reads (pyabf's own headerText reads the file again
    from a path, which a file in memory does not have)."""
    lines = []
    for name in sorted(vars(abf)):
        sec = getattr(abf, name)
        if not name.startswith("_") or not hasattr(sec, "__dict__") or isinstance(sec, (np.ndarray,)):
            continue
        fields = {k: v for k, v in vars(sec).items() if not k.startswith("_")}
        if not fields:
            continue
        lines.append(f"[{name.strip('_')}]")
        lines += [f"  {k} = {v}" for k, v in fields.items()]
    return "\n".join(lines)


def sweeps(abf, channel=0):
    """Array (sweeps, samples) of one channel."""
    return abf.data[channel].reshape(abf.sweepCount, abf.sweepPointCount).astype(float)


def epoch_table(abf):
    """Epochs of DAC 0 as (start sample, end sample, level, digital output), from the header.

    pyabf places the first epoch after a pre-epoch holding of 1/64 of the sweep."""
    ep = abf._epochPerDacSection
    dig = abf._epochSection.nEpochDigitalOutput
    start = abf.sweepPointCount // 64
    rows = []
    for i, dac in enumerate(ep.nDACNum):
        if dac != 0:
            continue
        n = ep.lEpochInitDuration[i]
        rows.append((start, start + n, ep.fEpochInitLevel[i], dig[i] if i < len(dig) else 0))
        start += n
    return rows


def stimulus_sample(abf):
    """Sample at which the digital output (stimulus trigger) turns on."""
    for s, e, lev, d in epoch_table(abf):
        if d:
            return s
    return None


def step_sample(abf):
    """(start, end) samples of the -10 mV test step."""
    for s, e, lev, d in epoch_table(abf):
        if lev < 0:
            return s, e
    return None


def lowpass(y, fs, fc=LOWPASS_HZ):
    b, a = signal.bessel(4, fc / (fs / 2), btype="low")
    return signal.filtfilt(b, a, y, axis=-1)


# ---------------------------------------------------------------- passive properties

def _exp1(t, a, tau, c):
    return a * np.exp(-t / tau) + c


def _exp2(t, a1, t1, a2, t2, c):
    return a1 * np.exp(-t / t1) + a2 * np.exp(-t / t2) + c


def passive(trace, fs, s0, s1, dv_mv=-10.0, fit_ms=None):
    """Passive measures from one current trace with a voltage step from sample s0 to s1.

    Returns holding current, steady-state current change, Rin (step / steady-state change),
    the peak transient, Rs estimated as step / (peak - holding), tau of a single exponential
    fitted from the peak to the end of the fit window (reading a), and the fast tau of a double
    exponential (reading b). Steady state is the mean of the last 20% of the step; holding the
    mean of the 5 ms before it. fit_ms limits the fit window (default: the whole step)."""
    dt = 1.0 / fs
    hold = trace[max(0, s0 - int(0.005 * fs)):s0].mean()
    n = s1 - s0
    ss = trace[s1 - n // 5:s1].mean()
    d_ss = ss - hold
    seg = trace[s0:s1]
    ipk = int(np.argmin(seg[: int(0.002 * fs)]))
    peak = seg[ipk]
    rin = dv_mv / d_ss * 1e3  # mV / pA -> GOhm *1e3 -> MOhm
    rs = dv_mv / (peak - hold) * 1e3
    end = n if fit_ms is None else min(n, ipk + int(fit_ms * 1e-3 * fs))
    y = seg[ipk:end]
    t = np.arange(len(y)) * dt
    out = dict(hold_pA=hold, dI_ss_pA=d_ss, rin_MOhm=rin, peak_pA=peak, rs_MOhm=rs,
               rin_minus_rs_MOhm=rin - rs)
    try:
        p, _ = optimize.curve_fit(_exp1, t, y, p0=(y[0] - ss, 3e-4, ss), maxfev=20000)
        out["tau1_us"] = p[1] * 1e6
    except Exception:
        out["tau1_us"] = np.nan
    try:
        p, _ = optimize.curve_fit(_exp2, t, y, p0=(0.7 * (y[0] - ss), 2e-4, 0.3 * (y[0] - ss), 2e-3, ss),
                                  bounds=([-np.inf, 1e-6, -np.inf, 1e-6, -np.inf],
                                          [0, 0.1, 0, 1.0, np.inf]), maxfev=40000)
        taus = sorted([p[1], p[3]])
        out["tau2_fast_us"] = taus[0] * 1e6
        out["tau2_slow_us"] = taus[1] * 1e6
    except Exception:
        out["tau2_fast_us"] = np.nan
        out["tau2_slow_us"] = np.nan
    return out


# ---------------------------------------------------------------- event detection

def noise_sd(y, fs):
    """Baseline noise SD: SD of a trace minus its 5 ms running median, after leaving out samples
    beyond 3 SD (three passes), so that events do not count as noise."""
    n = max(3, int(0.005 * fs) | 1)
    d = y - signal.medfilt(y, n)
    keep = np.ones(len(d), bool)
    for _ in range(3):
        sd = d[keep].std()
        keep = np.abs(d - d[keep].mean()) < 3 * sd
    return d[keep].std()


def detect(y, fs, k, sd, min_sep_ms=0.5, base_ms=2.0, onset_frac=0.2):
    """Threshold-above-baseline detection of inward events (MiniAnalysis-like).

    Candidates are local minima of the (filtered) trace with a prominence of at least one noise
    SD, at least min_sep_ms apart. An event's baseline is the mean over the 0.5 ms up to the
    highest point of the trace between the previous candidate and the peak, looking back at most
    base_ms; its amplitude is baseline
    minus peak, and it is kept when this is at least k noise SDs. The onset is the last sample
    before the peak where the trace is above baseline minus onset_frac (20%) of the amplitude.
    Returns (peak indices, onset indices, amplitudes)."""
    cand, _ = signal.find_peaks(-y, prominence=sd, distance=max(1, int(min_sep_ms * 1e-3 * fs)))
    W = int(base_ms * 1e-3 * fs)
    nb = int(0.0005 * fs)
    pks, ons, amps = [], [], []
    prev = 0
    for p in cand:
        a = max(prev, p - W)
        if p - a < 2:
            prev = p
            continue
        ib = a + int(np.argmax(y[a:p]))
        base = y[max(0, ib - nb):ib + 1].mean()
        amp = base - y[p]
        if amp >= k * sd:
            thr = base - onset_frac * amp
            j = p
            while j > ib and y[j] < thr:
                j -= 1
            pks.append(p); ons.append(j); amps.append(amp)
        prev = p
    return np.array(pks, dtype=int), np.array(ons, dtype=int), np.array(amps)


def blank_artifact(y, i0, n):
    """Replace samples i0 .. i0+n by a line between their neighbours (stimulus artefact)."""
    y = y.copy()
    a, b = max(i0 - 1, 0), min(i0 + n, len(y) - 1)
    y[a:b + 1] = np.linspace(y[a], y[b], b - a + 1)
    return y


def stimulus_onset(Y, fs, digital):
    """Stimulus onset: the first sample after the digital trigger where the mean current jumps by
    more than 50 pA between samples (the front of the 200 us pulse artefact)."""
    m = Y.mean(0)
    d = np.abs(np.diff(m[digital:digital + int(0.001 * fs)]))
    return digital + int(np.argmax(d > 50))


def evoked_latencies(Y, fs, stim, k, min_lat_ms=MIN_LAT_MS, blank_ms=BLANK_MS, filt=True,
                     min_sep_ms=0.5, onset_frac=0.2):
    """Events in the 15 ms after each stimulus: latency (ms from stimulus onset) of onset and of
    peak, and amplitude, pooled over sweeps, with the sweep index. The noise SD is measured per
    sweep on the stretch from 2 to 13 ms of the sweep (before the test step). Events whose peak
    is earlier than min_lat_ms are artefact tail and are dropped."""
    nb = int(blank_ms * 1e-3 * fs)
    rows = []
    sds = []
    for i, y in enumerate(Y):
        y = blank_artifact(y, stim, nb)
        if filt:
            y = lowpass(y, fs)
        s = noise_sd(y[int(0.002 * fs):int(0.013 * fs)], fs)
        sds.append(s)
        off = int(0.003 * fs)
        seg = y[stim - off: stim + int(WINDOW_MS * 1e-3 * fs) + 1]
        pk, on, am = detect(seg, fs, k, s, min_sep_ms, onset_frac=onset_frac)
        for p, o, a_ in zip(pk, on, am):
            lp, lo = (p - off) / fs * 1e3, (o - off) / fs * 1e3
            if min_lat_ms <= lp <= WINDOW_MS:
                rows.append((i, lo, lp, a_))
    rows = np.array(rows) if rows else np.zeros((0, 4))
    return rows, np.array(sds)


def noise_sd_robust(y, fs, trend_ms=20.0):
    """Baseline noise SD for spontaneous events: 1.4826 times the median absolute deviation of the
    trace less its running median over trend_ms (20 ms; 10 and 50 ms are shown as variants, as the
    rate depends on it). The MAD estimates the SD of Gaussian noise without bias, and events, which
    are sparse, barely move it; nothing is clipped. A standard choice."""
    n = max(3, int(trend_ms * 1e-3 * fs) | 1)
    r = y - ndimage.median_filter(y, n, mode="nearest")
    return 1.4826 * np.median(np.abs(r - np.median(r)))


def detect_spont(y, fs, k, sd, min_sep_ms=1.0, base_ms=(1.5, 4.0)):
    """Threshold-above-baseline detection of sparse inward events (sEPSCs). Candidates are local
    minima with a prominence of at least one noise SD, min_sep_ms apart; an event's baseline is the
    median of the trace from 4 to 1.5 ms before its peak (before the rise of an EPSC), and it is kept
    when baseline minus peak is at least k noise SDs. Unlike `detect`, the baseline is not the highest
    point before the peak, so the amplitude is not a peak-to-peak span of the noise. Windows are
    standard choices. Returns peak indices."""
    cand, _ = signal.find_peaks(-y, prominence=sd, distance=max(1, int(min_sep_ms * 1e-3 * fs)))
    b0, b1 = int(base_ms[0] * 1e-3 * fs), int(base_ms[1] * 1e-3 * fs)
    keep = [p for p in cand if p >= b1 and np.median(y[p - b1:p - b0]) - y[p] >= k * sd]
    return np.array(keep, dtype=int)


def spontaneous_rate(Y, fs, intervals_ms, k, min_sep_ms=1.0, filt=True, detector="window", trend_ms=20.0):
    """sEPSC rate (Hz) over the given sweep intervals [(start_ms, end_ms), ...]: events whose peak
    falls in an interval, over the summed duration. The noise SD is measured per interval. The
    first 4 ms of each interval only serve as baseline. detector "window" is `detect_spont` with
    `noise_sd_robust` (the main one); "local max" is `detect` with `noise_sd`, the detector of the
    first round, kept as a variant. Returns (rate, count, seconds)."""
    count, secs = 0, 0.0
    lead = int(0.004 * fs)
    for y in Y:
        if filt:
            y = lowpass(y, fs)
        for a, b in intervals_ms:
            i0, i1 = int(a * 1e-3 * fs), int(b * 1e-3 * fs)
            seg = y[i0:i1]
            if detector == "window":
                pk = detect_spont(seg, fs, k, noise_sd_robust(seg, fs, trend_ms), min_sep_ms)
            else:
                pk, _, _ = detect(seg, fs, k, noise_sd(seg, fs), min_sep_ms)
            count += int(np.sum(pk >= lead))
            secs += (i1 - i0 - lead) / fs
    return count / secs, count, secs


def epsc_shape(fs, rise_ms=0.2, decay_ms=1.5, length_ms=12.0):
    """A synthetic EPSC of unit peak (inward, negative): a difference of exponentials. The kinetics
    are a standard choice for a fast AMPA EPSC; the paper gives none for sEPSCs."""
    t = np.arange(int(length_ms * 1e-3 * fs)) / fs
    w = np.exp(-t / (decay_ms * 1e-3)) - np.exp(-t / (rise_ms * 1e-3))
    return -w / w.max()


def inject_events(Y, fs, intervals_ms, rate_hz, amp_pa, rng, decay_ms=1.5):
    """Add synthetic EPSCs of amplitude amp_pa at Poisson times (rate_hz) inside the intervals of
    every sweep, with their peak at least 4 ms after an interval's start. Returns (traces, number
    of events per sweep and interval, as a list)."""
    Y = np.array(Y, dtype=float, copy=True)
    w = epsc_shape(fs, decay_ms=decay_ms) * amp_pa
    ipk = int(np.argmin(w))
    counts = []
    for y in Y:
        for a, b in intervals_ms:
            lo, hi = a * 1e-3 + 0.004, b * 1e-3
            n = rng.poisson(rate_hz * (hi - lo))
            for tp in rng.uniform(lo, hi, n):
                i = int(tp * fs) - ipk
                j = min(len(y), i + len(w))
                y[i:j] += w[: j - i]
            counts.append(n)
    return Y, counts


def recovered_rate(Y, Y_inj, fs, intervals_ms, k, filt=True):
    """Rate of injected events that the detector finds: the rate on the traces with events added
    less the rate on the same traces without them."""
    r1, _, _ = spontaneous_rate(Y_inj, fs, intervals_ms, k, filt=filt)
    r0, _, _ = spontaneous_rate(Y, fs, intervals_ms, k, filt=filt)
    return r1 - r0


def poisson_p1(f_hz, window_s=0.0125):
    mu = f_hz * window_s
    return mu * np.exp(-mu)


# ---------------------------------------------------------------- latency histograms

def gauss_sum(x, *p):
    y = np.zeros_like(x, dtype=float)
    for i in range(0, len(p), 3):
        y += p[i] * np.exp(-0.5 * ((x - p[i + 1]) / p[i + 2]) ** 2)
    return y


def visible_peaks(h, x, min_frac=0.25, min_count=3, min_gap_ms=1.0):
    """Peaks of a histogram smoothed with a 3-bin kernel that reach min_frac of the tallest and
    min_count events, at least min_gap_ms apart (taller kept): a stand-in for "the number of
    peaks visible", a standard choice."""
    hs = np.convolve(h, [0.25, 0.5, 0.25], mode="same")
    pk, _ = signal.find_peaks(np.concatenate([[0], hs, [0]]))
    pk = [i - 1 for i in pk if hs[i - 1] >= max(min_frac * hs.max(), min_count)]
    pk = sorted(pk, key=lambda i: -hs[i])
    kept = []
    for i in pk:
        if all(abs(x[i] - x[j]) >= min_gap_ms for j in kept):
            kept.append(i)
    return sorted(kept)


def _fit_k(h, x, starts, bin_ms, lo, hi):
    p0, lb, ub = [], [], []
    for i in starts:
        p0 += [max(h[i], 1), x[i], 0.3]
        lb += [0, lo, bin_ms / 4]
        ub += [np.inf, hi, 5.0]
    p, _ = optimize.curve_fit(gauss_sum, x, h, p0=p0, bounds=(lb, ub), maxfev=20000)
    rss = np.sum((h - gauss_sum(x, *p)) ** 2)
    tss = np.sum((h - h.mean()) ** 2)
    n = len(x)
    comps = sorted([(p[i + 1], abs(p[i + 2]), p[i]) for i in range(0, len(p), 3)])
    return dict(centres=[c[0] for c in comps], sigmas=[c[1] for c in comps],
                heights=[c[2] for c in comps], r2=1 - rss / tss,
                bic=n * np.log(max(rss, 1e-9) / n) + 3 * len(starts) * np.log(n))


def fit_histogram(lat, bin_ms=0.2, kmax=4, lo=0.0, hi=WINDOW_MS, rule="visible"):
    """Histogram of latencies (0.2 ms bins over the 15 ms window) and a least-squares fit of a sum
    of Gaussians (OriginPro "Gauss" is a least-squares Gaussian fit). The number of Gaussians is
    the number of visible peaks (rule "visible", started at those peaks), or the number from 1 to
    kmax with the lowest BIC (rule "bic", started at the tallest smoothed peaks); both standard
    choices for "the number of peaks visible" (claims file)."""
    edges = np.arange(lo, hi + bin_ms / 2, bin_ms)
    h, _ = np.histogram(lat, edges)
    x = 0.5 * (edges[1:] + edges[:-1])
    vis = visible_peaks(h, x)[:kmax]
    if rule == "visible":
        out = _fit_k(h, x, vis, bin_ms, lo, hi)
        out["k"] = len(vis)
    else:
        hs = np.convolve(h, [0.25, 0.5, 0.25], mode="same")
        order = list(np.argsort(-hs))
        fits = {}
        for k in range(1, kmax + 1):
            starts, j = [], 0
            while len(starts) < k and j < len(order):
                if all(abs(x[order[j]] - x[s_]) >= 0.6 for s_ in starts):
                    starts.append(order[j])
                j += 1
            try:
                fits[k] = _fit_k(h, x, sorted(starts), bin_ms, lo, hi)
            except Exception:
                continue
        best = min(fits, key=lambda k: fits[k]["bic"])
        out = dict(fits[best])
        out["k"] = best
    out["hist"] = h
    out["x"] = x
    return out


def classify(fit, mono_range=(1.0, 3.0), narrow_ms=0.5, min_height_frac=0.1):
    """Class of a cell from its fitted histogram: 'isolated m-EPSC' (one narrow peak in the
    monosynaptic range, nothing later), 'multimodal' (a narrow first peak in that range and later
    peaks), 'isolated d-EPSC' (no narrow peak in that range). Components below min_height_frac of
    the tallest are ignored."""
    hmax = max(fit["heights"])
    comps = [(c, s, h) for c, s, h in zip(fit["centres"], fit["sigmas"], fit["heights"])
             if h >= min_height_frac * hmax]
    mono = [c for c in comps if mono_range[0] <= c[0] <= mono_range[1] and c[1] <= narrow_ms]
    later = [c for c in comps if c[0] > mono_range[1]]
    if mono and not later:
        return "isolated m-EPSC", comps
    if mono and later:
        return "multimodal", comps
    return "isolated d-EPSC", comps
