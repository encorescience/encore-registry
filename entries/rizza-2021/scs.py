"""Loading and measures for the stellate cell recordings of EBRAINS dataset M1AQ-3AC.

Dataset: "Whole cell patch-clamp recordings of cerebellar stellate cells", EBRAINS
doi:10.25493/M1AQ-3AC, version v1 (Knowledge Graph id 3ca4af33-64bd-437a-9c53-2dac19e10168),
the only published version. Files are Axon ABF files, streamed from the EBRAINS data proxy
with fsspec into memory; pyabf reads them from an in-memory file (memfd), never from disk.

Where each parameter comes from is said beside it:
- "criterion": the claim's criterion in claims/rizza-2021.yaml;
- "Methods": the paper's Methods (Rizza et al. 2021, Sci Rep 11:3873), passage quoted;
- "standard choice": a detail the paper does not fix and that should not change an outcome;
- "assumption": a choice the paper leaves open that could matter, stated as such.
"""
import json
import os
import urllib.parse
import urllib.request

import fsspec
import numpy as np
import pyabf
from scipy.optimize import curve_fit

KG_ID = "3ca4af33-64bd-437a-9c53-2dac19e10168"
DOI = "10.25493/M1AQ-3AC"
VERSION = "v1"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"

# Spike detection: upward crossing of -20 mV (criterion header of the claims file: "spikes are
# detected as upward crossings of -20 mV (the eFEL default; a standard choice)").
SPIKE_THRESHOLD = -20.0


def list_files():
    """Every object of the dataset version, as (name, bytes)."""
    d = json.load(urllib.request.urlopen(BASE + "?limit=500"))
    return [(o["name"], o["bytes"]) for o in d["objects"]]


def read_bytes(name):
    with fsspec.open(BASE + "/" + urllib.parse.quote(name), "rb") as f:
        return f.read()


def load(name):
    """Open one ABF file of the dataset in memory and return a pyabf.ABF."""
    data = read_bytes(name)
    fd = os.memfd_create("abf")
    try:
        os.write(fd, data)
        abf = pyabf.ABF(f"/proc/self/fd/{fd}")
    finally:
        os.close(fd)
    return abf


def sweeps(abf, channel=0):
    """All sweeps of a channel as a 2-D float array (sweep, sample)."""
    out = []
    for s in range(abf.sweepCount):
        abf.setSweep(s, channel)
        out.append(abf.sweepY.astype(float))
    return np.array(out)


def subject_of(name):
    return name.split("/")[0]


def protocol_of(name):
    low = name.lower()
    for key, label in [("gapfree", "gapfree"), ("ccstep", "ccstep"), ("iv.abf", "iv"),
                       ("epsc", "epsc"), ("epsp", "epsp")]:
        if key in low:
            return label
    return "other"


# ---------------------------------------------------------------- spikes

def spike_indices(v, threshold=SPIKE_THRESHOLD):
    """Indices of upward crossings of `threshold` (mV)."""
    return np.where((v[:-1] < threshold) & (v[1:] >= threshold))[0] + 1


def spike_features(v, sr, threshold=SPIKE_THRESHOLD, thr_window_ms=3.0):
    """Per-spike features by the Methods' definitions (reading (b) of spike-shape).

    Methods, Stellate cell excitability: "The AP thr was identified at the flexus starting the
    regenerative process (a procedure that was improved by taking the second derivative of
    membrane potential). ... (AP HW) was measured at the midpoint between the threshold and the
    peak. The amplitude ... as the difference between the threshold and the maximum reached
    potential. ... (AP AHP) ... the lowest potential after the peak."
    Threshold is the maximum of the second derivative in the `thr_window_ms` before the
    crossing (criterion, reading (b); the 3 ms window is a standard choice, spikes rise in
    under 1 ms). The AHP is the minimum between the peak and the next spike's threshold window
    (or 50 ms, standard choice), given as an absolute potential as the claims file reads
    Supplementary Tables 4 and 5.
    """
    idx = spike_indices(v, threshold)
    w = int(round(thr_window_ms * sr / 1000))
    d2 = np.gradient(np.gradient(v))
    feats = []
    for k, i in enumerate(idx):
        if i - w < 1:
            continue
        pk_end = min(len(v), i + int(0.003 * sr))
        p = i + int(np.argmax(v[i:pk_end]))
        t0 = i - w
        th_i = t0 + int(np.argmax(d2[t0:i]))
        thr = v[th_i]
        peak = v[p]
        half = (thr + peak) / 2
        # half-width: linear interpolation of the crossings of `half`
        j0 = th_i
        while j0 < p and v[j0] < half:
            j0 += 1
        j1 = p
        while j1 < len(v) - 1 and v[j1] > half:
            j1 += 1
        if j1 >= len(v) - 1 or j0 == th_i:
            continue
        a0 = (j0 - 1) + (half - v[j0 - 1]) / (v[j0] - v[j0 - 1])
        a1 = (j1 - 1) + (v[j1 - 1] - half) / (v[j1 - 1] - v[j1])
        nxt = idx[k + 1] - w if k + 1 < len(idx) else min(len(v), p + int(0.05 * sr))
        if nxt <= p + 1:
            continue
        ahp = v[p:nxt].min()
        feats.append(dict(t=i / sr, thr=thr, peak=peak, amp=peak - thr,
                          hw=(a1 - a0) / sr * 1000, ahp=ahp))
    return feats


def efel_features(v, sr, t_start_ms, t_end_ms, threshold=SPIKE_THRESHOLD):
    """eFEL features with default settings except the threshold (reading (a)).

    Feature names as the claims file lists them: AP_amplitude, AP_duration_half_width,
    AHP_depth_abs, AP_begin_voltage, mean_frequency, Spikecount. Pass only the segment to be
    analysed (the 10 s, or the 2 s step) with the stimulus window covering it: eFEL finds peaks
    over the whole trace but spike onsets only inside the stimulus window, and when the counts
    differ it returns no AP_amplitude or AP_duration_half_width. eFEL's reason for each feature
    it does not return is kept under "errors".
    """
    import warnings
    import efel
    efel.reset()
    efel.set_setting("Threshold", threshold)
    t = np.arange(len(v)) / sr * 1000.0
    trace = {"T": t, "V": v, "stim_start": [t_start_ms], "stim_end": [t_end_ms]}
    names = ["AP_amplitude", "AP_duration_half_width", "AHP_depth_abs", "AP_begin_voltage",
             "mean_frequency", "Spikecount"]
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        r = efel.get_feature_values([trace], names, raise_warnings=True)[0]
    out = {"errors": sorted({str(w.message).split("feature is not found. ")[-1][:160]
                             for w in caught if "Error while calculating" in str(w.message)})}
    for n in names:
        x = r[n]
        out[n] = np.nan if x is None or len(x) == 0 else float(np.mean(x))
    return out


# ---------------------------------------------------------------- passive properties

def _exp1(t, a, tau, c):
    return a * np.exp(-t / tau) + c


def _exp2(t, a1, tau1, a2, tau2, c):
    return a1 * np.exp(-t / tau1) + a2 * np.exp(-t / tau2) + c


def passive(abf, dv_mv=-10.0, transient_ms=10.0, ss_ms=(10.0, 20.0)):
    """Passive properties from the -10 mV test pulse at the start of every IV sweep.

    Methods, Whole-cell recording properties: "the current transients elicited by 10 mV
    hyperpolarizing pulses from the holding potential of -70 mV ... showed a biexponential
    relaxation. Membrane capacitance ... was measured from the capacitive charge (the area
    underlying current transients) and series resistance ... was calculated as Rs = tau VC/Cm.
    The input resistance ... was computed from the steady-state current flowing after
    termination of the transient. ... fVC = (2 pi 2 tau VC)^-1."
    The pulse is the IV protocol's first epoch (100 ms at -10 mV, identical in the 8 sweeps,
    which are averaged). Baseline: the holding segment before the pulse. Steady state: the
    current "after termination of the transient" (Methods), taken as the mean from 10 to 20 ms
    after onset (standard choice; the slow time constant is 0.7 to 6.4 ms, so in the cells with
    the slowest relaxation the transient has not fully ended by 10 ms, and some cells drift
    later in the pulse: the end of the pulse, `ss_ms=(80, 100)`, and a 30 ms charge window,
    `transient_ms=30`, are shown as variants). Charge: the integral of the current above the
    steady state over the transient, onset to `transient_ms` (criterion: "charge above the
    steady-state current"). Fits from the transient's peak to `transient_ms` (standard
    choice); the fitted parameters are returned (`fit1`, `fit2`, from `fit_start_ms`) so that
    the notebook can draw them.
    """
    y = sweeps(abf).mean(axis=0)
    sr = abf.dataRate
    ep = abf.sweepEpochs
    on = ep.p1s[1]
    base = y[:on].mean()
    iss = y[on + int(ss_ms[0] * sr / 1000):on + int(ss_ms[1] * sr / 1000)].mean()
    seg = y[on:on + int(transient_ms * sr / 1000)] - iss
    q = np.trapezoid(seg, dx=1 / sr)  # pA*s
    cm = q / dv_mv * 1e3  # pA*s/mV = nF -> pF (*1e3)
    rin = dv_mv / (iss - base) * 1e3  # mV/pA = GOhm -> MOhm (*1e3)
    pk = int(np.argmax(np.abs(seg[:int(0.002 * sr)])))
    tt = np.arange(len(seg) - pk) / sr * 1000  # ms
    yy = seg[pk:pk + len(tt)]
    res = dict(base=base, iss=iss, cm_pF=cm, rin_MOhm=rin, peak_pA=seg[pk], fit_start_ms=pk / sr * 1000,
               fit1=None, fit2=None)
    try:
        p1, _ = curve_fit(_exp1, tt, yy, p0=[yy[0], 0.3, 0], maxfev=20000)
        res["tau1_ms"] = abs(p1[1]); res["fit1"] = p1
    except RuntimeError:
        res["tau1_ms"] = np.nan
    try:
        p2, _ = curve_fit(_exp2, tt, yy, p0=[yy[0] * 0.8, 0.1, yy[0] * 0.2, 1.5, 0],
                          maxfev=50000)
        taus = sorted([abs(p2[1]), abs(p2[3])])
        res["tau_fast_ms"], res["tau_slow_ms"] = taus
        res["fit2"] = p2
    except RuntimeError:
        res["tau_fast_ms"] = res["tau_slow_ms"] = np.nan
    for key, lab in [("tau_fast_ms", "a"), ("tau1_ms", "b")]:
        tau = res[key]
        res[f"rs_MOhm_{lab}"] = tau / cm * 1e3 if cm > 0 else np.nan  # ms/pF = GOhm
        res[f"fvc_printed_kHz_{lab}"] = 1 / (2 * np.pi * 2 * tau)
        res[f"fvc_single_kHz_{lab}"] = 1 / (2 * np.pi * tau)
    return res


# ---------------------------------------------------------------- current steps

def step_window(abf):
    """Sample indices of the 2 s current step: the protocol's epoch B (pyabf lists the
    holding segment before epoch A first, so the step is its third epoch)."""
    ep = abf.sweepEpochs
    return ep.p1s[2], ep.p2s[2]


def step_levels(abf):
    out = []
    for s in range(abf.sweepCount):
        abf.setSweep(s)
        out.append(abf.sweepEpochs.levels[2])
    return out


# ---------------------------------------------------------------- EPSCs

def stim_times(y, sr, n_expected):
    """Stimulus artefact onsets: the first sample of each artefact.

    The largest jumps of the trace, grouped 1 ms apart, locate the artefacts. Each stimulus is
    a 0.2 ms pulse (Methods, "0.2 ms") whose artefact has a leading and a trailing edge of
    similar size; the onset is the earliest jump within the 0.3 ms before the largest one that
    is at least half its size, so that the leading edge is returned whichever edge is larger
    (standard choice; checked on a synthetic square artefact in the notebook, and on the real
    traces against the protocol's train epoch).
    """
    d = np.abs(np.diff(y))
    order = np.argsort(d)[::-1]
    picked = []
    for i in order:
        if all(abs(i - j) > int(0.001 * sr) for j in picked):
            picked.append(i)
        if len(picked) == n_expected:
            break
    back = int(round(0.0003 * sr))
    onsets = []
    for j in picked:
        lo = max(0, j - back)
        onsets.append(lo + int(np.argmax(d[lo:j + 1] >= 0.5 * d[j])) + 1)
    return np.sort(np.array(onsets))


def epsc_amplitudes(y, sr, stims, base_reading="a", blank_ms=0.5, pre_ms=0.3, smooth_ms=0.3,
                    shift_ms=0.0, return_times=False):
    """EPSC amplitudes along a train (Methods: "EPSC amplitude value was calculated as the
    difference between peak and base").

    `stims` are artefact onsets (`stim_times`). Each artefact is blanked from 1 sample before
    its onset to `blank_ms` after it (standard choice: the 0.2 ms pulse and its recovery are
    over by 0.5 ms in every train but Subject06's, whose recovery is outward; 1 ms is shown as
    a variant). Peak: the most negative current, after a 0.3 ms running mean (standard choice),
    in the window from `shift_ms` after a stimulus to `shift_ms` after the next one (the last:
    one interval, at least 10 ms). Window readings (an assumption the notebook shows both ways):
    (w1) `shift_ms` = 0, the interval that follows each stimulus; (w2) `shift_ms` set from the
    cell's response latency (`response_latency`), so that a response that peaks after the next
    stimulus, as at 200 Hz with a latency above 5 ms, is still given to its own stimulus.
    Base: reading (a) the mean of the `pre_ms` of unblanked current just before the window
    (just before each stimulus under w1); (b) the mean of the 100 ms before the train
    (criterion).
    """
    k = max(1, int(round(smooth_ms * sr / 1000)))
    ys = np.convolve(y, np.ones(k) / k, mode="same")
    blank = int(round(blank_ms * sr / 1000))
    pre = int(round(pre_ms * sr / 1000))
    shift = int(round(shift_ms * sr / 1000))
    clean = np.ones(len(y), bool)
    for s in stims:
        clean[max(0, s - 1 - k // 2):s + blank + k // 2] = False
    train_base = y[max(0, stims[0] - int(0.1 * sr)):stims[0] - 1].mean()
    isi = int(np.median(np.diff(stims))) if len(stims) > 1 else int(0.01 * sr)
    amps, tpk = [], []
    for j, s in enumerate(stims):
        w0 = s + shift
        w1 = stims[j + 1] + shift if j + 1 < len(stims) else w0 + max(isi, int(0.01 * sr))
        idx = np.arange(w0, min(w1, len(y)))
        idx = idx[clean[idx]]
        i = idx[int(np.argmin(ys[idx]))]
        if base_reading == "a":
            back = np.arange(max(0, w0 - 20 * pre), w0)
            b = y[back[clean[back]][-pre:]].mean()
        else:
            b = train_base
        amps.append(b - ys[i])
        tpk.append((i - s) / sr * 1000)
    return (np.array(amps), np.array(tpk)) if return_times else np.array(amps)


def response_latency(y, sr, stims):
    """A cell's response latency: the median, over the pulses of a train, of the time from the
    stimulus onset to the most negative current before the next stimulus (window w1). Taken
    from the cell's lowest-frequency train, where the interval is longest (standard choice)."""
    _, t = epsc_amplitudes(y, sr, stims, "a", return_times=True)
    return float(np.median(t))


def spike_indices_dvdt(v, sr, dvdt=10.0, min_rise=10.0, window_ms=2.0):
    """Spikes by their rate of rise, as a check on the -20 mV rule: upward crossings of
    `dvdt` mV/ms (eFEL's default DerivativeThreshold), each followed within `window_ms` by a
    peak at least `min_rise` mV above the potential at the crossing, at most one per
    `window_ms` (standard choices)."""
    d = np.diff(v) * sr / 1000.0
    up = np.where((d[:-1] < dvdt) & (d[1:] >= dvdt))[0] + 1
    w = int(round(window_ms * sr / 1000))
    out = []
    for i in up:
        if out and i - out[-1] < w:
            continue
        if v[i:i + w].max() - v[i] >= min_rise:
            out.append(i)
    return np.array(out, dtype=int)
