"""Load DANDI:001789 (Pressler & Strowbridge 2025) and measure synaptic responses.

Files are streamed into memory from the archive, never written to disk. Voltages are in mV,
currents in pA, times in ms unless a name says otherwise. Sweeps stored at 5 kHz (two cells) are
interpolated to 10 kHz on loading, so that every sample index is 0.1 ms.

Where the parameters come from
- EARLY, LATE (4 to 24 and 50 to 70 ms): Results, "Adenosine modulation of granule cell excitation",
  paragraphs 3 and 4, and the claims file.
- LANDD (750 mV/s) and the 5 to 50% slope: legends of Figures 3A and 3B; Data analysis and statistics.
- UPJERK (1 ms moving average, derivative, second-order Savitzky-Golay filter of 1.4 ms, up-only
  cumulative derivative, threshold 0.1 mV): the paper cites Larimer and Strowbridge 2008
  (doi:10.1523/jneurosci.3612-08.2008) for its "up-jerk" detector; these are the settings in that paper's
  Methods. A 1.4 ms window is 15 samples here, since the filter needs an odd number.
- detector_noise and noise_threshold: an ASSUMPTION, a stand-in for the paper's "All detected events were
  verified by visual inspection", which cannot be repeated. See their docstrings.
- The peak search windows, the 1 ms blanked after a stimulus and the 10 ms onset window for evoked EPSPs
  are choices made here; the notebook shows how results change with them.
"""
import io
import re
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import get_context

import h5py
import numpy as np
import requests
from scipy.signal import savgol_filter

DANDISET, VERSION = "001789", "0.260423.1609"
API = "https://api.dandiarchive.org/api"
FS = 10  # samples per ms
EARLY, LATE = (4, 24), (50, 70)
LANDD = 750.0
UPJERK = 0.1


# ---------------------------------------------------------------- loading
def list_assets():
    """{cell: asset id}; a cell is '<date>_ses-<letter>', from the file name."""
    url, out = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000", {}
    while url:
        page = requests.get(url, timeout=60).json()
        for a in page["results"]:
            name = a["path"].split("/")[-1]
            out[name.replace("sub-rat-", "").replace("_icephys.nwb", "")] = a["asset_id"]
        url = page["next"]
    return out


def _to_10k(x, rate):
    if rate == 10000:
        return x
    assert rate == 5000, rate
    return np.interp(np.arange(2 * len(x)) / 2, np.arange(len(x)), x)


def _segments(x):
    """[(first sample, value)] of a stimulus made of a few constant steps; None if it is a waveform."""
    i = np.flatnonzero(np.diff(x)) + 1
    return [(int(a), float(x[a])) for a in np.r_[0, i]] if len(i) < 50 else None


def _longest_pulse(x):
    """Longest stretch (ms) for which a stimulus stays above half its maximum; 0 if it never goes above zero."""
    if x.max() <= 0:
        return 0.0
    e = np.diff(np.r_[0, (x > x.max() / 2).astype(int), 0])
    return float((np.flatnonzero(e == -1) - np.flatnonzero(e == 1)).max() / FS)


def load_cell(asset_id):
    """Stream one file. {'info': ..., 'sweeps': [{'fig','cond','sweep','y','steps',...}]}"""
    for attempt in range(4):
        r = requests.get(f"{API}/assets/{asset_id}/download/", timeout=120)
        if r.ok:
            break
    r.raise_for_status()
    sweeps = []
    with h5py.File(io.BytesIO(r.content), "r") as f:
        sub = f["general/subject"]
        info = dict(description=f["session_description"][()].decode(), subject=sub["subject_id"][()].decode(),
                    sex=sub["sex"][()].decode(), age=sub["age"][()].decode(), start=f["session_start_time"][()].decode(),
                    cell=sorted({e["cell_id"][()].decode() for e in f["general/intracellular_ephys"].values()
                                 if isinstance(e, h5py.Group) and "cell_id" in e}))
        stim = f["stimulus/presentation"]
        for name, s in f["acquisition"].items():
            rate = float(s["starting_time"].attrs["rate"])
            cond = s.attrs["description"].split("condition: ")[1]
            sn = name.replace("response", "stimulus", 1)
            command = _to_10k(stim[sn]["data"][()], rate) if sn in stim else None
            sweeps.append(dict(
                fig=cond.split()[1], cond=cond, sweep=re.match(r"response_(.*?)_Figure", name).group(1),
                y=_to_10k(s["data"][()], rate).astype("f4"),
                n_stored=s["data"].shape[0], steps=_segments(command) if sn in stim else None,
                longest_pulse=_longest_pulse(command) if sn in stim else None, has_stimulus=sn in stim, series=s.attrs["neurodata_type"], unit=s["data"].attrs["unit"],
                conversion=float(s["data"].attrs["conversion"]), rate=rate,
                stimulus_description=str(s.attrs.get("stimulus_description", ""))))
        arrays = []                                      # every dataset in the file that has a shape: (path, shape)
        f.visititems(lambda path, o: arrays.append((path, o.shape)) if isinstance(o, h5py.Dataset) and o.shape else None)
    return dict(info=info, sweeps=sweeps, arrays=arrays)


def load_all(assets, workers=8):
    with ThreadPoolExecutor(workers) as ex:
        return dict(zip(assets, ex.map(load_cell, assets.values())))


def sweeps(data, cell, cond):
    return [s for s in data[cell]["sweeps"] if s["cond"] == cond]


def cells_with(data, cond):
    return sorted(c for c in data if sweeps(data, c, cond))


# ---------------------------------------------------------------- evoked responses
def stim_sample(sw):
    """Sample of the first extracellular stimulus, from its artifact. The files do not state it. It is the
    nominal time (1, 2 or 4 s) plus 2 samples, the delay the current steps also have, or 1.0021 or 2.0042 s in two
    cells of Figure 3C."""
    def size(i):
        return np.median([np.abs(np.diff(s["y"][i - 6:i + 8])).max() for s in sw])
    return max((i for i in (10002, 10021, 20002, 20042, 40002) if i + 100 < len(sw[0]["y"])), key=size)


def baseline(y, t0, reading):
    """BASELINE readings: 'whole' = the period before the stimulus without the test current pulse and 0.5 s
    after it; 'whole+pulse' = all of it; '10ms' = the 10 ms before the stimulus."""
    if reading == "whole":
        return float(np.r_[y[:1000], y[10000:t0 - 10]].mean(dtype=float))
    if reading == "whole+pulse":
        return float(y[:t0 - 10].mean(dtype=float))
    return float(y[t0 - 100:t0 - 2].mean(dtype=float))


def average_response(sw, base="whole", which="all", pre=20, post=600):
    """Average baseline-subtracted response from `pre` ms before the stimulus. SWEEPS readings: all sweeps,
    or the last half (rounded up) of the condition's sweeps."""
    t0 = stim_sample(sw)
    if which == "last half":
        sw = sorted(sw, key=lambda s: int(s["sweep"].split("E")[1]))[len(sw) // 2:]
    return np.mean([s["y"][t0 - pre * FS:t0 + post * FS].astype(float) - baseline(s["y"], t0, base) for s in sw], 0)


def window(m, a, b, pre=20):
    return m[(pre + a) * FS:(pre + b) * FS + 1]


def epsp_measures(m, peak_to=200):
    """Peak (mV), integrals (mV ms), and the slope over 4 to 24 ms (mV/s) by regression and by end points."""
    w = window(m, *EARLY)
    return dict(peak=window(m, 3, peak_to).max(), early=w.mean() * 20, late=window(m, *LATE).mean() * 20,
                slope_fit=np.polyfit(np.arange(len(w)) / 1e4, w, 1)[0], slope_ends=(w[-1] - w[0]) / 0.020)


def onset_latency(m, pre=20):
    """(a) time of 5% of the peak in the first 50 ms; (b) where the line through the 5 to 50% rise meets baseline."""
    w = m[int((pre + 1.5) * FS):(pre + 50) * FS]
    i = int(np.argmax(w))
    p = w[i]
    under = np.flatnonzero(w[:i] < .05 * p)  # none when the baseline reading leaves an offset above 5%
    lo, hi = under[-1] + 1 if len(under) else 0, np.flatnonzero(w[:i] < .5 * p)[-1] + 1
    slope, icpt = np.polyfit(np.arange(lo, hi + 1), w[lo:hi + 1], 1)
    return lo / FS + 1.5, -icpt / slope / FS + 1.5


# ---------------------------------------------------------------- EPSP detection and slope
def box(x, n):
    x = np.pad(np.asarray(x, float), (n // 2, n - 1 - n // 2), mode="edge")
    return np.convolve(x, np.ones(n) / n, "valid")


def rise_slope(w, amp):
    """5 to 50% slope (mV/s) of w (mV from the foot), up to its peak: (a) straight line between the
    interpolated crossings, (b) regression on the samples between. When w already starts above 5%, both run
    from its first sample, and (a) divides the rise from there, not the full 45%, by the time it takes."""
    r = w / amp
    j = np.flatnonzero(r >= .5)
    if amp <= 0 or not len(j) or j[0] == 0:
        return np.nan, np.nan
    j = j[0]
    below = np.flatnonzero(r[:j] < .05)
    i = below[-1] if len(below) else 0
    t50 = j - 1 + (.5 - r[j - 1]) / (r[j] - r[j - 1])
    crosses = r[i] < .05 and r[i + 1] != r[i]
    t05, low = (i + (.05 - r[i]) / (r[i + 1] - r[i]), .05) if crosses else (i, r[i])
    n = np.arange(i, j + 1)
    return (.5 - low) * amp / (max(t50 - t05, .1) / 1e4), np.polyfit(n / 1e4, w[i:j + 1], 1)[0]


def up_jerk(y, threshold=UPJERK):
    """Larimer and Strowbridge 2008: events are runs of positive smoothed dV/dt whose cumulative sum exceeds
    the threshold. Returns (onset sample, run end, run height, smoothed trace)."""
    v = box(y, 11)
    d = savgol_filter(np.gradient(v), 15, 2)
    e = np.diff(np.r_[0, (d > 0).astype(int), 0])
    a, b = np.flatnonzero(e == 1), np.flatnonzero(e == -1)
    c = np.r_[0, np.cumsum(d)]
    h = c[b] - c[a]
    k = h > threshold
    return a[k], b[k], h[k], v


def epsps(y, threshold=UPJERK, peak_within=20):
    """One row per event: onset sample, amplitude (mV, peak before the next event and within 20 ms, from the
    value at onset), slope by reading (a) and (b) (mV/s), run height (mV)."""
    a, _, h, v = up_jerk(y, threshold)
    v3, rows = box(y, 3), []
    for i, p in enumerate(a):
        stop = min(p + peak_within * FS, a[i + 1] if i + 1 < len(a) else len(v))
        if stop - p < 5:
            continue
        k = int(np.argmax(v[p:stop]))
        if k >= 2:
            amp = v[p + k] - v[p]
            rows.append((p, amp, *rise_slope(v3[p:p + k + 1] - v[p], amp), h[i]))
    return np.array(rows).reshape(-1, 5)


def _job(args):
    key, y, keep, thresholds = args
    out, sec = [], keep.sum() / 1e4
    for t in thresholds:
        e = epsps(y, t)
        out.append(e[keep[e[:, 0].astype(int)]])
    return key, sec, dict(zip(thresholds, out))


def detect_many(jobs, thresholds):
    """jobs: [(key, y, keep mask)]. {key: (seconds, {threshold: events})}, events of a key's sweeps pooled."""
    out = {}
    with get_context("fork").Pool(4) as p:
        for key, sec, ev in p.imap(_job, [(k, y, m, thresholds) for k, y, m in jobs], chunksize=2):
            s0, e0 = out.get(key, (0, {t: np.empty((0, 5)) for t in thresholds}))
            out[key] = (s0 + sec, {t: np.vstack([e0[t], ev[t]]) for t in thresholds})
    return out


def quiet_mask(s, after=500):
    """True where a sweep has no injected current, from `after` ms after each step ends (test pulse, spikes)."""
    keep = np.ones(len(s["y"]), bool)
    st = (s["steps"] or [(0, 0.0)]) + [(len(keep), 0.0)]  # interpolation adds a half-height sample at an edge
    for (a, v), (b, _) in zip(st[:-1], st[1:]):
        if v != 0:
            keep[a:b + after * FS] = False
    return keep


def detector_noise(y, keep):
    """Noise in the signal the detector sums (smoothed dV/dt, mV per sample): SD in 10 ms windows, 10th percentile
    over the windows where `keep` holds. The low percentile picks windows without large events; small unresolved
    synaptic potentials still add to it, so in a cell with synaptic activity it is an upper bound on the noise."""
    d = savgol_filter(np.gradient(box(y, 11)), 15, 2)
    m = len(d) // 100
    w = d[:m * 100].reshape(m, 100)[keep[:m * 100].reshape(m, 100).all(1)]
    return float(np.percentile(w.std(1), 10))


def noise_threshold(rates, limit=0.25):
    """ASSUMPTION. The published 0.1 mV setting was followed by visual rejection of false events. The stand-in is
    one higher threshold for every cell: the lowest (0.05 mV steps) at which noise alone gives on average fewer
    than 0.25 events/s, the rate the paper itself treats as detectable (Data analysis and statistics).
    `rates`: {threshold: false events/s}, counted in recordings with synaptic transmission blocked (Figure 7C
    control: DNQX, APV, gabazine) after scaling their noise to that of the granule cells (detector_noise). The
    detector is linear, so counting at threshold t with noise scaled by k is counting at t / k."""
    return min(t for t, r in rates.items() if r < limit)


def pulse_samples(y, t0, within=350):
    """Samples of every pulse of a train: t0, then each later artifact (a fall of more than 1.5 mV in 0.3 ms that
    reverses by more than 1.2 mV within 3 ms), up to `within` ms after t0."""
    y, out = y.astype(float), [t0]
    d = y[3:] - y[:-3]
    for i in np.flatnonzero(d < -1.5):
        if out[-1] + 80 < i < t0 + within * FS and y[i + 3:i + 30].max() - y[i:i + 6].min() > 1.2:
            out.append(int(i) + 1)
    return out


# ---------------------------------------------------------------- unitary evoked EPSPs
def evoked_epsp(y, t0, threshold, latest=10, blank=1.0):
    """First EPSP with onset `blank` to `latest` ms after a stimulus, or None for a failure: (latency ms,
    amplitude mV, slope a, slope b). When the onset falls within 2.5 ms, where the artifact is still decaying,
    the foot is the mean of the 5 ms before the stimulus."""
    s = t0 + int(blank * FS)
    e = epsps(y[s:s + 400], threshold)
    e = e[e[:, 0] < (latest - blank) * FS]
    if not len(e):
        return None
    p = int(e[0, 0])
    lat = p / FS + blank
    if lat > 2.5:
        return lat, *e[0, 1:4]
    z, z3 = box(y[s:s + 200], 11), box(y[s:s + 200], 3)
    foot = y[t0 - 50:t0 - 5].mean(dtype=float)
    k = int(np.argmax(z))
    amp = z[k] - foot
    if amp < threshold:
        return None
    return lat, amp, *rise_slope(z3[:k + 1] - foot, amp)
