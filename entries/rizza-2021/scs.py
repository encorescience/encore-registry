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
    AHP_depth_abs, AP_begin_voltage, mean_frequency, Spikecount.
    """
    import efel
    efel.reset()
    efel.set_setting("Threshold", threshold)
    t = np.arange(len(v)) / sr * 1000.0
    trace = {"T": t, "V": v, "stim_start": [t_start_ms], "stim_end": [t_end_ms]}
    names = ["AP_amplitude", "AP_duration_half_width", "AHP_depth_abs", "AP_begin_voltage",
             "mean_frequency", "Spikecount"]
    r = efel.get_feature_values([trace], names, raise_warnings=False)[0]
    out = {}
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
    after onset (standard choice: the slow time constant is 2 to 5 ms, so the transient has
    ended; some cells drift slowly later in the pulse, so the end of the pulse is shown as a
    variant, `ss_ms=(80, 100)`). Charge: the integral of the current above the steady state
    over the transient, onset to 10 ms (criterion: "charge above the steady-state current").
    Fits from the transient's peak to 10 ms (standard choice).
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
    res = dict(base=base, iss=iss, cm_pF=cm, rin_MOhm=rin, peak_pA=seg[pk])
    try:
        p1, _ = curve_fit(_exp1, tt, yy, p0=[yy[0], 0.3, 0], maxfev=20000)
        res["tau1_ms"] = abs(p1[1])
    except RuntimeError:
        res["tau1_ms"] = np.nan
    try:
        p2, _ = curve_fit(_exp2, tt, yy, p0=[yy[0] * 0.8, 0.1, yy[0] * 0.2, 1.5, 0],
                          maxfev=50000)
        taus = sorted([abs(p2[1]), abs(p2[3])])
        res["tau_fast_ms"], res["tau_slow_ms"] = taus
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
    """Stimulus artefact onsets: the largest jumps of the current, grouped 1 ms apart."""
    d = np.abs(np.diff(y))
    order = np.argsort(d)[::-1]
    picked = []
    for i in order:
        if all(abs(i - j) > int(0.001 * sr) for j in picked):
            picked.append(i)
        if len(picked) == n_expected:
            break
    return np.sort(np.array(picked))


def epsc_amplitudes(y, sr, stims, base_reading="a", blank_ms=1.0, pre_ms=0.3):
    """EPSC amplitudes along a train (Methods: "EPSC amplitude value was calculated as the
    difference between peak and base").

    Peak: the most negative current from `blank_ms` after each stimulus to the next
    stimulus (or 10 ms for the last), after a 0.3 ms running mean (standard choice); the
    artefact is blanked for 1 ms (standard choice, the artefacts last under 1 ms).
    Base: reading (a) the mean of the `pre_ms` before each stimulus; (b) the mean of the 100 ms
    before the train (criterion).
    """
    k = max(1, int(round(0.0003 * sr)))
    ys = np.convolve(y, np.ones(k) / k, mode="same")
    blank = int(blank_ms * sr / 1000)
    pre = int(pre_ms * sr / 1000)
    train_base = y[max(0, stims[0] - int(0.1 * sr)):stims[0] - pre].mean()
    isi = int(np.median(np.diff(stims)))
    amps = []
    for k_, s in enumerate(stims):
        end = stims[k_ + 1] - 2 if k_ + 1 < len(stims) else s + max(isi, int(0.01 * sr))
        pk = ys[s + blank:end].min()
        b = y[s - pre - 2:s - 2].mean() if base_reading == "a" else train_base
        amps.append(b - pk)
    return np.array(amps)
