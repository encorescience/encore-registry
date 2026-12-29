"""Load OPENNEURO:ds005340 (snapshot 1.0.4) and derive ABRs to clicks and peaky speech.

The dataset holds raw EEG (BrainVision, 10 kHz, two channels) of 15 participants and, for each of
the 810 ten-second stimuli, an HDF5 file with the audio, the click or glottal pulse times and the
output of an auditory nerve model. Everything is streamed from the pinned snapshot into memory.

Where each parameter comes from:

- "claims A", "B", "C": the methods common to the claims, at the top of
  claims/polonenko-2024.yaml, which cite the paper's Methods and its code.
- "code": github.com/polonenkolab/peaky_pitchshift at commit
  052235eaf000754ef1899ab59ad8398b0d439568, by file name.
- choices of this attempt are marked "standard choice" or "assumption".
"""

from __future__ import annotations

import hashlib
import importlib
import io
import json
import pathlib
import subprocess
import sys
import tarfile
import time
import types
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import requests
from scipy import signal, stats
from scipy.fft import irfft, next_fast_len, rfft

DATASET = "ds005340"
VERSION = "1.0.4"
API = "https://openneuro.org/crn/graphql"
CODE = ("https://raw.githubusercontent.com/polonenkolab/peaky_pitchshift/"
        "052235eaf000754ef1899ab59ad8398b0d439568/")

STIMULI = ["clicks", "male", "female"]
F0S = ["low", "mid", "high"]
RATES = np.array([123, 150, 183])       # Hz; Methods, Stimuli
N_TRIALS = {"clicks": 30, "male": 120, "female": 120}   # Methods, Data collection

FS = 10_000            # EEG sampling rate, Hz (Methods, Data collection)
FS_STIM = 48_000       # audio sampling rate, Hz (Methods, Stimuli)
DUR = 10               # s per trial (Methods, Stimuli)
STAMP = 9.98           # s from start to end trigger (claims A; code, analysis_eeg.py)
PAD = FS               # 1 s before and after each trial (Methods, Preprocessing)
N_EPOCH = DUR * FS + 2 * PAD
BAND = (150.0, 2000.0)                  # Hz (Methods, Preprocessing)
BAND_CODE = (1.0, 2000.0)               # Hz, the raw filter of the code (claims A)
NOTCHES = (60, 180, 300, 420)           # Hz (claims A; the highest is from the code)
NOTCH_WIDTH = 5.0                       # Hz (Methods, Preprocessing)
TUBE_SAMPLES = 8       # 0.8 ms, already added to events.tsv (claims A; README of the dataset)

SATURATED = 8000.0     # uV; the recordings clip near 8150 (standard choice, for a data check only)

KEEP = (-200.0, 40.0)  # ms of each ABR kept in memory (standard choice; all windows lie inside)
T_MS = np.round(np.arange(int(KEEP[0] * 10), int(KEEP[1] * 10)) / 10.0, 1)


# ---------------------------------------------------------------- files

def _get(url, headers=None, tries=6):
    for k in range(tries):
        try:
            r = requests.get(url, headers=headers, timeout=120)
            if r.status_code in (200, 206):
                return r.content
            err = f"HTTP {r.status_code}"
        except requests.RequestException as e:
            err = repr(e)
        time.sleep(2 ** k)
    raise RuntimeError(f"{url}: {err}")


def read_code(name):
    """A file of the paper's code at the pinned commit, as a list of lines."""
    return _get(CODE + name).decode("utf-8-sig").splitlines()


def list_files(version=VERSION):
    """Every file of the pinned snapshot, by name: size, id (checksum) and pinned address. Another
    version is listed only to compare the two."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             "{ filename size directory id urls } } }" % (DATASET, version))
    for k in range(6):
        try:
            r = requests.post(API, json={"query": query}, timeout=120)
            files = r.json()["data"]["snapshot"]["files"]
            return {f["filename"]: f for f in files if not f["directory"]}
        except (requests.RequestException, ValueError, TypeError, KeyError):
            time.sleep(2 ** k)
    raise RuntimeError("OpenNeuro did not list the snapshot")


def read_text(files, name):
    return _get(files[name]["urls"][0]).decode("utf-8-sig")


def read_table(files, name):
    return pd.read_csv(io.StringIO(read_text(files, name)), sep="\t")


def read_json(files, name):
    return json.loads(read_text(files, name))


def sub_file(sub, suffix):
    return f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-peakypitch_{suffix}"


# ---------------------------------------------------------------- stimuli

def read_stimulus(args):
    """One stimulus file: pulse times (one array per ear for clicks), the model output for the
    audio as stored, resampled to 10 kHz, and a few numbers for the data check."""
    url, stim = args
    with h5py.File(io.BytesIO(_get(url)), "r") as h:
        g = h["expyfun"]
        fs = int(g["key_fs"][0])
        x = np.atleast_2d(g["key_x"][()])
        anm = np.atleast_2d(g["key_anm"][0])        # row 0: audio as stored (create_regressors.py)
        if stim == "clicks":
            pinds = [g["key_pinds"][k][()] for k in ("idx_0", "idx_1")]
            info = [float(g["key_rate"][0])]
        else:
            pinds = [g["key_pinds"][()]]
            info = [float(g["key_f0_info"][f"idx_{i}"][0]) for i in range(4)]
    n = x.shape[-1]
    return dict(fs=fs, n=n, pinds=pinds, info=info, rms=np.sqrt((x ** 2).mean(-1)),
                rates=_model_rates(anm, fs))


def load_stimuli(files, workers=12):
    """All 810 stimuli, as {(stimulus, f0): [trial, ...]}."""
    keys = [(s, f, t) for s in STIMULI for f in F0S for t in range(N_TRIALS[s])]
    jobs = [(files[f"stimuli/{s}_{f}/{s}_{f}_{t:03d}_regress.hdf5"]["urls"][0], s)
            for s, f, t in keys]
    out = {(s, f): [] for s in STIMULI for f in F0S}
    with ProcessPoolExecutor(workers) as pool:
        for (s, f, _), d in zip(keys, pool.map(read_stimulus, jobs, chunksize=3)):
            out[s, f].append(d)
    return out


# ---------------------------------------------------------------- EEG

def read_events(files, sub):
    """The trial table and the raw markers of one participant (0-based samples)."""
    ev = read_table(files, sub_file(sub, "events.tsv"))
    rows = []
    for line in read_text(files, sub_file(sub, "eeg.vmrk")).splitlines():
        if line.startswith("Mk") and "=Stimulus" in line:
            _, desc, pos = line.split("=", 1)[1].split(",")[:3]
            rows.append((int(desc[1:]), int(pos) - 1))
    return ev, np.array(rows)


def clock_ratio(markers):
    """Nominal over recorded trial length, from the start and end triggers (code,
    analysis_eeg.py). Also the number of trials with both triggers."""
    starts = markers[markers[:, 0] == 1, 1]
    ends = markers[markers[:, 0] == 2, 1]
    nominal = np.median(np.diff(starts))
    d = (ends[:, None] - starts[None]).ravel()
    d = d[(d > 0) & (d < nominal)]
    return (STAMP * FS / d).mean(), len(d)


def decode_triggers(markers):
    """Stimulus, f0 and token of each trial from the trigger bits (code, analysis_eeg.py): after
    each start, 2 bits for the stimulus, 2 for the f0 and 7 for the token, 8 for one, 4 for zero."""
    out = []
    for i in np.flatnonzero(markers[:, 0] == 1):
        b = (markers[i + 1:i + 12, 0] == 8).astype(int)
        val = lambda bits: int("".join(map(str, bits)), 2)
        out.append((val(b[:2]), val(b[2:4]), val(b[4:])))
    return np.array(out)


def read_eeg(files, sub, threads=12, block=16 * 2 ** 20):
    """The whole recording of one participant in microvolts, float32, (channels, samples)."""
    f = files[sub_file(sub, "eeg.eeg")]
    size, url = int(f["size"]), f["urls"][0]
    buf = np.empty(size // 4, "<f4")
    view = memoryview(buf).cast("B")

    def part(a):
        b = min(a + block, size)
        view[a:b] = _get(url, {"Range": f"bytes={a}-{b - 1}"})

    with ThreadPoolExecutor(threads) as pool:
        list(pool.map(part, range(0, size, block)))
    return buf.reshape(-1, 2)


def bandpass(x, band):
    b, a = signal.butter(1, band, btype="bandpass", fs=FS)     # first order, causal (Methods)
    return signal.lfilter(b, a, x)


def filter_raw(x, band, chunk=2 ** 20):
    """Bandpass, then notches, over the whole recording in chunks that carry the filter state."""
    stages = [signal.butter(1, band, btype="bandpass", fs=FS)]
    stages += [signal.iirnotch(f, f / NOTCH_WIDTH, fs=FS) for f in NOTCHES]
    state = [np.zeros(max(len(b), len(a)) - 1) for b, a in stages]
    out = np.empty(len(x), "f4")
    for k in range(0, len(x), chunk):
        y = x[k:k + chunk].astype(float) - float(x[0])      # starts at zero, as in the code
        for i, (b, a) in enumerate(stages):
            y, state[i] = signal.lfilter(b, a, y, zi=state[i])
        out[k:k + chunk] = y
    return out


def pulse_train(pinds, ratio):
    """12 s train of unit impulses, 1 s of zeros at each end, pulse times corrected for drift."""
    x = np.zeros(N_EPOCH)
    x[((pinds / FS_STIM / ratio + 1) * FS).astype(int)] = 1.0
    return x


_NFFT = next_fast_len(N_EPOCH, real=True)
_IDX = np.arange(int(KEEP[0] * 10), int(KEEP[1] * 10))


def derive(xf, yf, var, n_pulses, stim):
    """ABR in the units of the EEG (claims A), over the full circle of the transform.

    xf: (trial, ear, freq), yf: (trial, channel, freq), var: (trial, channel). The channels are
    averaged. Speech: deconvolution; clicks: cross correlation over the mean pulse count per trial,
    averaged over ears."""
    w = 1.0 / var
    w = w / w.sum(0)
    num = np.einsum("tef,tcf,tc->ecf", np.conj(xf), yf, w).mean(1)          # (ear, freq)
    if stim == "clicks":
        return irfft(num, _NFFT).mean(0) / n_pulses
    return irfft(num[0] / (np.abs(xf[:, 0]) ** 2).mean(0), _NFFT)


def _window(w, post=None):
    """Cut the kept window out of a full-circle ABR; `post` filters the last and first second
    first, as the code does."""
    if post is not None:
        w = bandpass(np.concatenate([w[-PAD:], w[:PAD]]), post)
        return w[PAD + _IDX]
    return w[_IDX]


def subject_abrs(args):
    """All ABRs of one participant, in microvolts.

    Returns arrays over (stimulus, f0, ...): `all` (Methods: raw EEG filtered at 150 to 2000 Hz),
    `half` (even and odd trials in order of presentation), `null` (each trial paired with another
    trial's pulses, the code's shuffle), and `code_all`, `code_half` (the code's order of filters).
    `trial_sd` and `saturated` give, per condition and trial in order of presentation, the SD of each
    channel (the weights are its inverse square) and the seconds of the 12 s epoch and of the 10 s
    trial in which either channel is beyond SATURATED.
    """
    files, sub, pinds = args
    t0 = time.time()
    ev, mk = read_events(files, sub)
    ratio, n_pairs = clock_ratio(mk)
    raw = read_eeg(files, sub)
    t_read = time.time() - t0
    n = len(T_MS)
    out = {k: np.zeros((3, 3, n)) for k in ("all", "null", "code_all")}
    out |= {k: np.zeros((3, 3, 2, n)) for k in ("half", "code_half")}
    out["trial_sd"], out["saturated"] = {}, {}
    beyond = np.concatenate([[0], np.cumsum((np.abs(raw) > SATURATED).any(1))]) / FS
    out["saturated_total"] = float(beyond[-1])
    out["raw_range"] = [float(raw.min()), float(raw.max())]
    out["n_samples"] = len(raw)
    for kind, band, post in (("", BAND, None), ("code_", BAND_CODE, BAND)):
        y = np.stack([filter_raw(raw[:, c], band) for c in range(2)])
        for si, s in enumerate(STIMULI):
            for fi, f in enumerate(F0S):
                e = ev[ev.trial_type == f"{s}_{f}"].sort_values("sample")
                ep = np.stack([y[:, k - PAD:k - PAD + N_EPOCH] for k in e["sample"]]).astype(float)
                var = ep.var(-1)
                yf = rfft(ep, _NFFT)
                yf[..., 0] = 0
                x = np.stack([[pulse_train(p, ratio) for p in pinds[s, f][tok]]
                              for tok in e["token"]])
                npul = x.sum(-1).mean(0).mean()
                xf = rfft(x, _NFFT)
                out[kind + "all"][si, fi] = _window(derive(xf, yf, var, npul, s), post)
                for r in range(2):
                    h = slice(r, None, 2)
                    npul_h = x[h].sum(-1).mean(0).mean()
                    out[kind + "half"][si, fi, r] = _window(
                        derive(xf[h], yf[h], var[h], npul_h, s), post)
                if not kind:
                    out["trial_sd"][s, f] = np.sqrt(var)
                    k = e["sample"].values
                    out["saturated"][s, f] = np.stack([beyond[k - PAD + N_EPOCH] - beyond[k - PAD],
                                                       beyond[k + DUR * FS] - beyond[k]], 1)
                    out["null"][si, fi] = _window(derive(np.roll(xf, 2, 0), yf, var, npul, s), post)
        del y
    out |= dict(sub=sub, ratio=ratio, n_pairs=n_pairs, seconds=(t_read, time.time() - t0))
    return out


def all_subjects(files, stim, workers=3, subs=range(1, 16)):
    pinds = {k: [d["pinds"] for d in v] for k, v in stim.items()}
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(subject_abrs, [(files, s, pinds) for s in subs]))


# ---------------------------------------------------------------- wave V

def between(lo, hi):
    return np.flatnonzero((T_MS >= lo) & (T_MS <= hi))


def pick_b2(w, lo=6.5, hi=10.0):
    """Claims B2 (code, compile_peaks.py): maximum and minimum in the window."""
    i = between(lo, hi)
    return w[..., i].max(-1) - w[..., i].min(-1), T_MS[i[w[..., i].argmax(-1)]]


def pick_b3(w, lo=6.5, hi=10.0, end=12.0):
    """Claims B3: maximum in the window and the lowest point after it up to `end`."""
    i, j = between(lo, hi), between(lo, end)
    k = w[..., i].argmax(-1)
    after = np.arange(len(j)) >= k[..., None]
    return w[..., i].max(-1) - np.where(after, w[..., j], np.inf).min(-1), T_MS[i[k]]


def pick_window(w, lo=2.0, hi=12.0):
    """Maximum minus minimum strictly inside 2 to 12 ms (code, analysis_plotting.py)."""
    i = np.flatnonzero((T_MS > lo) & (T_MS < hi))
    return w[..., i].max(-1) - w[..., i].min(-1)


def pick_checks(w, lo=6.5, hi=10.0, end=12.0):
    """Is the picked wave V the most prominent peak of its window? For each waveform: the number of
    local maxima from `lo` to `hi`, whether the picked one has the largest prominence
    (scipy.signal.peak_prominences on 0 to 15 ms), and the prominence of the runner-up over its own
    (0 if there is none)."""
    j = between(0, 15)
    rows = []
    for v in w.reshape(-1, w.shape[-1]):
        x, t = v[j], T_MS[j]
        k = signal.find_peaks(x)[0]
        k = k[(t[k] >= lo) & (t[k] <= hi)]
        prom = signal.peak_prominences(x, k)[0]
        i = x[k].argmax()
        rest = np.delete(prom, i)
        rows.append((len(k), prom[i] >= prom.max(), rest.max() / prom[i] if len(rest) else 0.0))
    return np.array(rows, float).reshape(w.shape[:-1] + (3,))


def trough_checks(w, lo=6.5, hi=10.0, end=12.0):
    """Which trough does B3 take? For each waveform: the latency of the lowest point from the picked
    peak to `end` (B3), the latency of the first local minimum after the peak, and the amplitude from
    the peak to that first minimum, in the units of `w`. If there is no local minimum before `end`,
    the lowest point stands in for it."""
    i, j = between(lo, hi), between(lo, end)
    rows = []
    for v in w.reshape(-1, w.shape[-1]):
        top = i[v[i].argmax()]
        after = np.arange(top, j[-1] + 1)
        low = after[v[after].argmin()]
        dips = [n for n in after[1:] if v[n - 1] > v[n] <= v[n + 1]]
        first = dips[0] if dips else low
        rows.append((T_MS[low], T_MS[first], v[top] - v[first]))
    return np.array(rows, float).reshape(w.shape[:-1] + (3,))


def refine(w, lat):
    """Peak latency below the sampling step: the vertex of the parabola through the picked sample and
    its two neighbours (standard choice)."""
    k = np.rint((np.asarray(lat) - KEEP[0]) * 10).astype(int)[..., None]
    a, b, c = (np.take_along_axis(w, k + d, -1)[..., 0] for d in (-1, 0, 1))
    return lat + 0.1 * 0.5 * (a - c) / (a - 2 * b + c)


# ---------------------------------------------------------------- mixed models

TERMS = ["(Intercept)", "female", "clicks", "rate", "female:rate", "clicks:rate"]


def design():
    """Fixed effects of claims C for the 9 cells (stimulus, rate) in the order of STIMULI, F0S:
    treatment coding with male speech as the reference, and rate in Hz minus 150."""
    rows = []
    for s in STIMULI:
        for r in RATES - 150.0:
            f, c = float(s == "female"), float(s == "clicks")
            rows.append([1, f, c, r, f * r, c * r])
    return np.array(rows)


# Contrasts on the coefficients: each is tested with lmerTest's t (Satterthwaite).
CONTRASTS = {
    "male - female": [0, -1, 0, 0, 0, 0],
    "clicks - male": [0, 0, 1, 0, 0, 0],
    "clicks - mean speech": [0, -0.5, 1, 0, 0, 0],
    "slope male": [0, 0, 0, 1, 0, 0],
    "slope female": [0, 0, 0, 1, 1, 0],
    "slope clicks": [0, 0, 0, 1, 0, 1],
    "slope female - male": [0, 0, 0, 0, 1, 0],
    "slope clicks - male": [0, 0, 0, 0, 0, 1],
    "mean slope (ANOVA)": [0, 0, 0, 1, 1 / 3, 1 / 3],
}


def lmm(y):
    """The random intercept model of claims C, value ~ stimulus * rate + (1 | participant), by REML,
    for y of shape (participants, 3 stimuli, 3 rates).

    With one value per participant and cell the design is balanced: every effect is a contrast
    within participants, so REML gives the ordinary least squares coefficients, their standard
    errors use the residual variance after removing the participants' means, and Satterthwaite's
    degrees of freedom are those of that residual, 135 - 15 - 5 = 115. If the variance between
    participants is estimated as zero, the model is singular and the pooled residual is used."""
    n = len(y)
    X = design()
    Y = y.reshape(n, 9)
    beta = np.linalg.lstsq(X, Y.mean(0), rcond=None)[0]
    res = Y - X @ beta
    between_ss = 9 * (res.mean(1) ** 2).sum()
    within_ss = (res ** 2).sum() - between_ss
    df = 9 * n - n - 5
    s2 = within_ss / df
    s2_sub = (between_ss / (n - 1) - s2) / 9
    if s2_sub <= 0:
        df = 9 * n - 6
        s2 = (res ** 2).sum() / df
    cov = np.linalg.inv(X.T @ X) * s2 / n
    rows = {}
    for name, c in CONTRASTS.items():
        c = np.array(c, float)
        est, se = c @ beta, np.sqrt(c @ cov @ c)
        rows[name] = dict(estimate=est, se=se, t=est / se, df=df, p=2 * stats.t.sf(abs(est / se), df))
    tab = pd.DataFrame(rows).T
    tab.attrs = dict(sd_participant=np.sqrt(max(s2_sub, 0)), sd_residual=np.sqrt(s2), beta=beta)
    return tab


# ---------------------------------------------------------------- modeled ABRs

# Constants of the brainstem stage: ic_cn2018.py (Verhulst et al., 2018), copied in the paper's
# repository; shifts and the number of characteristic frequencies from amp_models.py.
M1, M3, M5 = 4.2767e-14, 5.1435e-14, 13.3093e-14
N_CF = 43
SHIFTS_MS = (1.0, 2.25, 3.5)
ANM_SHIFT_MS = 1.0          # amp_models.anm rolls its output by 1 ms


def _model_rates(anm, fs):
    """Undo the scale and the 1 ms shift of the stored model output, and resample it to 10 kHz.

    amp_models.anm stores M1 times the firing rate summed over characteristic frequencies. The
    stages after the auditory nerve are linear and the same for every frequency, so they can be
    applied to this sum. The resampling is by Fourier transform, as mne.filter.resample does."""
    k = int(fs * ANM_SHIFT_MS / 1000)
    r = np.roll(anm / M1, -k, axis=-1)
    r[..., -k:] = r[..., [-k - 1]]              # the last ms was overwritten by the roll
    return signal.resample(r, DUR * FS, axis=-1).astype("f4")


def _low(tau):
    m = 2 * tau * FS
    a = (m - 1) / (m + 1)
    return np.array([1, 2, 1]) / (m + 1) ** 2, np.array([1, -2 * a, a ** 2])


def _stage(x, gain, inhibition, delay_ms):
    d = int(round(delay_ms * 1e-3 * FS))
    late = np.zeros_like(x)
    late[..., d:] = x[..., :-d]
    ex, inh = _low(0.5e-3), _low(2e-3)
    return gain * (signal.lfilter(*ex, x) - inhibition * signal.lfilter(*inh, late))


def _shift(x, k):
    y = np.roll(x, k, axis=-1)
    if k > 0:
        y[..., :k] = y[..., [k + 1]]
    return y


def model_waves(rates):
    """Waves I, III and V of the simulated EEG, in volts, from the summed nerve rates
    (amp_models.model_abr with ic_cn2018.py). Shape (..., 3, samples)."""
    an = N_CF * np.asarray(rates, float)
    cn = _stage(an, 1.5, 0.6, 1.0)
    ic = _stage(cn, 1.0, 1.5, 2.0)
    return np.stack([_shift(w * m, int(FS * s / 1000)) for w, m, s in
                     zip((an, cn, ic), (M1, M3, M5), SHIFTS_MS)], -2)


def model_abr(waves, pinds, stim, gains=(1, 1, 1), shifts=(0, 0, 0)):
    """Unfiltered modeled ABR (3, or summed) in microvolts, without trial weights
    (create_model.derive_modeled_abrs): waves (trial, ear, wave, samples)."""
    n = waves.shape[-1]
    x = np.zeros(waves.shape[:2] + (n,))
    for t, ears in enumerate(pinds):
        for e, p in enumerate(ears):
            x[t, e, (p * FS / FS_STIM).astype(int)] = 1.0
    y = sum(_shift(waves[:, :, i] * g, int(round(FS * s * 1e-3)))
            for i, (g, s) in enumerate(zip(gains, shifts)))
    nfft = next_fast_len(n, real=True)
    xf, yf = rfft(x, nfft), rfft(y, nfft)
    num = (np.conj(xf) * yf).mean(0)
    if stim == "clicks":
        w = irfft(num, nfft).mean(0) / x.sum(-1).mean()
    else:
        w = irfft(num[0] / (np.abs(xf[:, 0]) ** 2).mean(0), nfft)
    w = np.concatenate([w[-PAD:], w[:PAD]]) * 1e6
    return bandpass(w, BAND)[PAD + _IDX]


# ---------------------------------------------------------------- the auditory nerve model itself

# The package the paper ran (README of its code: https://pypi.org/project/cochlea/), GPL v3 or later.
COCHLEA = ("https://files.pythonhosted.org/packages/2d/e1/6db5737d90d17354be5e4a13225ffc2264cc8ca142e672e552be2967d3e1/"
           "cochlea-2.tar.gz")
COCHLEA_SHA256 = "11aff75b69b853ce284341154f90894cd10f2b35110daef266cb4865fa0e9c87"
CFS = 2 ** np.arange(np.log2(125), np.log2(16e3 + 1), 1 / 6)     # amp_models.anm
FS_MODEL = 100_000                                              # amp_models.anm
LEVEL_DB, RMS_AT_LEVEL = 65, 0.01                               # create_regressors.py, amp_models.anm

_BUILD = """
from setuptools import Extension, setup
from Cython.Build import cythonize
import numpy
d = "cochlea/zilany2014/"
src = [d + f for f in ("_zilany2014.pyx", "model_IHC.c", "model_Synapse.c", "complex.c")]
ext = Extension("cochlea.zilany2014._zilany2014", src, include_dirs=[numpy.get_include()])
setup(name="z", packages=[], ext_modules=cythonize([ext], language_level=2), script_args=["build_ext", "--inplace"])
"""


def build_nerve_model(folder):
    """Compile the Zilany et al. (2014) model of cochlea 2 in `folder`, which needs a C compiler.

    The package does not install under a current Python: its complex.h hides the system's header of
    that name. The file is renamed; the model's code is not changed. Only this model is compiled."""
    blob = _get(COCHLEA)
    if hashlib.sha256(blob).hexdigest() != COCHLEA_SHA256:
        raise RuntimeError("the cochlea source is not the pinned one")
    with tarfile.open(fileobj=io.BytesIO(blob)) as t:
        t.extractall(folder, filter="data")
    root = pathlib.Path(folder) / "cochlea-2"
    d = root / "cochlea" / "zilany2014"
    (d / "_zilany2014.c").unlink()
    (d / "complex.h").rename(d / "zcomplex.h")
    for name in ("complex.c", "model_IHC.c", "model_Synapse.c"):
        f = d / name
        f.write_text(f.read_text(encoding="latin-1").replace('"complex.h"', '"zcomplex.h"'), encoding="latin-1")
    (root / "build_model.py").write_text(_BUILD)
    r = subprocess.run([sys.executable, "build_model.py"], cwd=root, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError("the nerve model did not compile: " + r.stderr[-500:])
    return str(root)


def _nerve_channel(args):
    """Rate of one high spontaneous rate fiber (cochlea's run_zilany2014_rate with the defaults and
    the settings of amp_models.get_rates), resampled to the rate of the audio."""
    root, x, cf = args
    for name in ("cochlea", "cochlea.zilany2014"):      # skip the package's own imports, which fail
        if name not in sys.modules:
            m = types.ModuleType(name)
            m.__path__ = [str(pathlib.Path(root, *name.split(".")))]
            sys.modules[name] = m
    z = importlib.import_module("cochlea.zilany2014._zilany2014")
    v = z.run_ihc(signal=x, cf=float(cf), fs=float(FS_MODEL), species="human", cohc=1.0, cihc=1.0)
    s = z.run_synapse(fs=float(FS_MODEL), vihc=v, cf=float(cf), anf_type="hsr", powerlaw="approximate",
                      ffGn=False)
    return signal.resample(s / (1 + 0.75e-3 * s), DUR * FS_STIM)


def compare_nerve_model(files, names, root, workers=4):
    """Run the nerve model anew on stimuli given by name (such as male_low_000) and set the result
    beside the stored output (anm, row 0), leaving out the first and last 0.1 s, where the paper's
    resampling pads. One row per stimulus and ear."""
    rows = []
    with ProcessPoolExecutor(workers) as pool:
        for name in names:
            url = files[f"stimuli/{name.rsplit('_', 1)[0]}/{name}_regress.hdf5"]["urls"][0]
            with h5py.File(io.BytesIO(_get(url)), "r") as h:
                x = np.atleast_2d(h["expyfun/key_x"][()])
                stored = np.atleast_2d(h["expyfun/key_anm"][0])
            for ear in range(len(x)):
                up = signal.resample(x[ear], DUR * FS_MODEL) * 20e-6 / RMS_AT_LEVEL * 10 ** (LEVEL_DB / 20)
                rate = sum(pool.map(_nerve_channel, [(root, up, cf) for cf in CFS]))
                new = np.roll(M1 * rate, int(FS_STIM * ANM_SHIFT_MS / 1000))
                a, b = (v[FS_STIM // 10:-FS_STIM // 10] for v in (new, stored[ear]))
                rows.append({"stimulus": name, "ear": ear, "correlation": np.corrcoef(a, b)[0, 1],
                             "slope new on stored": np.polyfit(b, a, 1)[0],
                             "rms difference / SD": np.sqrt(((a - b) ** 2).mean()) / b.std()})
    return pd.DataFrame(rows)
