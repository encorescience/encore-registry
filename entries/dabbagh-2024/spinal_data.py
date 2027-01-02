"""Reading OpenNeuro ds004926 (snapshot 1.3.1) and the peripheral measures of Dabbagh et al. (2024).

Every file is opened at the address OpenNeuro gives for the snapshot, which is pinned to an object version, and
is read into memory. Parameters come from METHOD P of claims/dabbagh-2024.yaml (the paper's Methods, "Peripheral
physiological data analysis", and its code, github.com/eippertlab/pain-reliability-spinalcord at 9d49bcd), except
where a comment says otherwise.
"""
import functools
import io
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy import signal, stats

DATASET, VERSION = "ds004926", "1.3.1"
SUBJECTS = [f"{s:02d}" for s in range(1, 41)]
SESSIONS = ["01", "02"]
# Participants the paper leaves out, by number, from its code (claims file, header).
EXCLUDED = {"rating": {"03", "31"}, "scr": {"16", "39"},
            "pdr": {"11", "13", "16", "22", "28", "30"}, "hpr": set()}


@functools.lru_cache(maxsize=4)
def catalogue(tag=VERSION):
    """Files of a snapshot: {name: {size, id, urls}}."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, tag))
    for attempt in range(6):
        try:
            reply = requests.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=300)
            reply.raise_for_status()
            return {f["filename"]: f for f in reply.json()["data"]["snapshot"]["files"]}
        except Exception:
            if attempt == 5:
                raise
            time.sleep(5 * 2 ** attempt)


def fetch(name=None, url=None, size=None):
    """Contents of a file of the snapshot (or of a pinned address), in memory, with retries."""
    if url is None:
        record = catalogue()[name]
        url, size = record["urls"][0], record["size"]
    for attempt in range(7):
        try:
            reply = requests.get(url, timeout=180)
            reply.raise_for_status()
            if size is not None and len(reply.content) != size:
                raise OSError(f"{name}: {len(reply.content)} bytes, expected {size}")
            return reply.content
        except Exception:
            if attempt == 6:
                raise
            time.sleep(2 ** attempt)


def read_tsv(name):
    return pd.read_csv(io.BytesIO(fetch(name)), sep="\t", na_values=["n/a"])


def read_json(name):
    return json.loads(fetch(name))


def runs():
    """One row per EPI run: subject, session, acquisition label, run number, and the names of its files."""
    files, rows = catalogue(), []
    for name in sorted(files):
        m = re.fullmatch(r"sub-(\d+)/ses-(\d+)/func/(sub-\d+_ses-\d+_task-heat_acq-(\w+?)_(run-\d+))_bold\.nii\.gz", name)
        if not m:
            continue
        sub, ses, stem, acq, run = m.groups()
        base = f"derivatives/sub-{sub}/ses-{ses}/physio/{stem}"
        row = dict(sub=sub, ses=ses, acq=acq, run=run, reliability="Reliability" in acq, bold=name,
                   events=name.replace("_bold.nii.gz", "_events.tsv"), sidecar=name.replace(".nii.gz", ".json"))
        for kind in ("physio", "scr", "eyetrack", "eyetrack_events"):
            row[kind] = f"{base}_{kind}.tsv" if f"{base}_{kind}.tsv" in files else None
        rows.append(row)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- peripheral responses (METHOD P)

def _epochs(trace, onsets, rate, start=-1, stop=10):
    """Epochs (trial x time) from `start` to `stop` s around onsets given in samples. NaN where not recorded."""
    n = int(round((stop - start) * rate))
    out = np.full((len(onsets), n), np.nan)
    for i, onset in enumerate(onsets):
        first = int(round(onset + start * rate))
        index = np.arange(first, first + n)
        ok = (index >= 0) & (index < len(trace))
        out[i, ok] = trace[index[ok]]
    return out


def heart_period(rpeaks, n_samples, rate, limits=(0.5, 1.6)):
    """Interbeat interval (ms) sampled at `rate` Hz, band-passed.

    Each interval belongs to its later R-peak; linear interpolation; second-order Butterworth 0.01 to 0.5 Hz
    (Methods, HPR). Intervals outside `limits` (s) are dropped and the filter runs both ways (03_heart.py).
    """
    beats = np.asarray(rpeaks) / 1000.0
    ibi = np.diff(beats)
    ok = (ibi > limits[0]) & (ibi < limits[1])
    x, y = beats[1:][ok], ibi[ok] * 1000
    t = np.arange(1 / rate, (n_samples - 1) / 1000, 1 / rate)
    trace = np.interp(t, x, y)
    # Linear extrapolation beyond the first and last beat, as the code's interpolator does.
    early, late = t < x[0], t > x[-1]
    trace[early] = y[0] + (t[early] - x[0]) * (y[1] - y[0]) / (x[1] - x[0])
    trace[late] = y[-1] + (t[late] - x[-1]) * (y[-1] - y[-2]) / (x[-1] - x[-2])
    b, a = signal.butter(2, (0.01, 0.5), btype="bandpass", fs=rate)
    return signal.filtfilt(b, a, trace)


def heart_epochs(rpeaks, stims, n_samples, rate=10, rezero=False):
    """Heart period epochs, -1 to 10 s, minus the mean of the 5 s before onset. `rezero` is the code's extra step."""
    trace = heart_period(rpeaks, n_samples, rate)
    onsets = np.asarray(stims) / 1000.0 * rate
    epochs = _epochs(trace, onsets, rate)
    base = np.array([trace[max(0, int(o - 5 * rate)):int(o)].mean() for o in onsets])
    epochs = epochs - base[:, None]
    return epochs - epochs[:, [rate]] if rezero else epochs


def peak(epochs, rate, stop, sign=1, start=0):
    """Extreme of each epoch from `start` to `stop` s after onset (maximum, or minimum for sign=-1)."""
    part = epochs[:, int((1 + start) * rate):int((1 + stop) * rate)]
    return np.nanmax(part, axis=1) if sign > 0 else np.nanmin(part, axis=1)


def scr_fluctuation(scr, onsets):
    """Mean height above its minimum of the residual of a skin conductance GLM (fig6bc).

    The GLM is PsPM's default (pspm_glm, pspm_bf_scrf, v6.1): onsets convolved with the canonical response
    function (Gaussian with mean 3.0745 s and SD 0.7013 s convolved with two exponentials, rates 0.3176 and
    0.0708 per s, 90 s long) and its time derivative, and a constant. The data are z-scored in the model and the
    residual is returned in data units. The area under the curve is pspm_sf_auc: mean(x - min(x)).
    """
    t = np.arange(0, 90, 0.01)
    gauss = np.exp(-(t - 3.0745) ** 2 / (2 * 0.7013 ** 2))
    f = signal.fftconvolve(gauss, np.exp(-0.3176 * t) + np.exp(-0.0708 * t))[:len(t)]
    f /= f.max()
    d = np.r_[0, np.diff(f)]
    d = d - f * (f @ d) / (f @ f)
    stick = np.zeros(len(scr))
    index = np.round(np.asarray(onsets)).astype(int)
    stick[index[(index >= 0) & (index < len(scr))]] = 1
    design = np.column_stack([signal.fftconvolve(stick, b)[:len(scr)] for b in (f, d)] + [np.ones(len(scr))])
    residual = scr - design @ np.linalg.lstsq(design, scr, rcond=None)[0]
    return float(np.mean(residual - residual.min()))


def peripheral(row):
    """Everything the peripheral claims need from one run."""
    events = read_tsv(row["events"])
    out = {k: row[k] for k in ("sub", "ses", "acq", "run", "reliability")}
    out["rating"] = float(events["rating"].iloc[0]) if "rating" in events else np.nan
    out["rating_values"] = events["rating"].dropna().unique().tolist() if "rating" in events else []
    out["onsets"] = events["onset"].to_numpy(float)
    out["patch"] = events["patch"].iloc[0] if "patch" in events else np.nan
    out["te"] = events["TE"].iloc[0] if "TE" in events else np.nan
    if isinstance(row["physio"], str):
        physio = read_tsv(row["physio"])
        out["physio_columns"] = list(physio.columns)
        out["n_physio"] = len(physio)
        for key in ("Rpeak", "TR", "stim"):
            out[key] = np.flatnonzero(physio[key].to_numpy() == 1)
        out["resp"] = physio["resp"].to_numpy(float)[::10].astype("f4")      # 100 Hz is enough for breathing
        out["resp_range"] = (float(physio["resp"].min()), float(physio["resp"].max()))
        if len(out["Rpeak"]) > 10:
            stims = out["stim"]
            out["hpr"] = heart_epochs(out["Rpeak"], stims, len(physio))
            out["hpr_code"] = heart_epochs(out["Rpeak"], stims, len(physio), rate=100, rezero=True)
    if isinstance(row["scr"], str):
        scr = read_tsv(row["scr"]).iloc[:, 0].to_numpy(float)
        onset = events["onset_scr"].to_numpy(float) - 1                       # the code's indices start at 1
        out["n_scr"], out["scr_onsets"], out["scr_nan"] = len(scr), onset, int(np.isnan(scr).sum())
        out["scr_trace"] = scr
        out["scr_range"] = (float(np.nanmin(scr)), float(np.nanmax(scr)))
        if np.isfinite(onset).all():
            epochs = _epochs(scr, onset, 100)
            out["scr"] = epochs - epochs[:, [100]]
            if row["reliability"] and not out["scr_nan"]:
                out["scf"] = scr_fluctuation(scr, onset)
    if isinstance(row["eyetrack"], str):
        eye = read_tsv(row["eyetrack"])
        onset = read_tsv(row["eyetrack_events"])["onset_eyetrackfile"].to_numpy(float) - 1
        out["n_eye"], out["eye_onsets"] = len(eye), onset
        out["eye_columns"] = list(eye.columns)
        out["eye_bad"] = float(((eye["blinks"] > 0) | (eye["artifacts_manual"] > 0)).mean())
        epochs = _epochs(eye["pupil_size"].to_numpy(float), onset, 100)
        out["pdr"] = epochs - epochs[:, [100]]
    return repair(out)


SCR_LEAD = 5.391      # s the skin conductance files start before the first volume: onset_scr / 100 - onset, same in all runs


def repair(p):
    """Stimulus times of a run where its files disagree, by what most of them say. Keys added:

    onsets_stored  the `onset` column of events.tsv, always kept
    onsets         the same, or the physio markers when (a) physio and eyetrack agree on the intervals and events.tsv
                   does not, or (b) the intervals agree but events.tsv is shifted as a whole against the physio file,
                   whose clock is the scanner's (heartbeat test in spinal_bold.heartbeat_fit)
    hpr, scr       epochs at these onsets when the stored marker is more than 0.1 s off; *_stored hold the epochs at
                   the markers as stored
    changed        what was changed
    """
    events, changed = p["onsets"], []
    p["onsets_stored"] = events
    same = lambda a, b: len(a) == len(b) and np.abs(np.diff(a) - np.diff(b)).max() < 0.1
    stim = p.get("stim", np.array([])) / 1000.0
    eye = p["eye_onsets"] / 100.0 if "eye_onsets" in p else np.array([])
    if len(stim) == len(events):
        wrong_order = same(stim, eye) and not same(stim, events)
        shifted = same(stim, events) and np.abs(stim - events).max() > 0.5
        if wrong_order or shifted:
            p["onsets"] = stim
            changed.append("events")
    onsets = p["onsets"]
    for key in ("hpr", "hpr_code", "scr"):
        if key in p:
            p[key + "_stored"] = p[key]
    if len(p.get("Rpeak", [])) > 10 and (len(stim) != len(onsets) or np.abs(stim - onsets).max() > 0.1):
        p["hpr"] = heart_epochs(p["Rpeak"], onsets * 1000, p["n_physio"])
        p["hpr_code"] = heart_epochs(p["Rpeak"], onsets * 1000, p["n_physio"], rate=100, rezero=True)
        changed.append("physio markers")
    if "scr_onsets" in p:
        right = np.round((onsets + SCR_LEAD) * 100)
        if np.nanmax(np.abs(p["scr_onsets"] - right)) > 10 or not np.isfinite(p["scr_onsets"]).all():
            epochs = _epochs(p["scr_trace"], right, 100)
            p["scr"] = epochs - epochs[:, [100]]
            if "scf" in p:
                p["scf_stored"], p["scf"] = p["scf"], scr_fluctuation(p["scr_trace"], right)
            changed.append("onset_scr")
    p.pop("scr_trace", None)
    p["changed"] = changed
    return p


def load_peripheral(table, workers=8):
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(peripheral, table.to_dict("records")))


# ---------------------------------------------------------------- statistics

def icc31(a, b):
    """ICC(3,1) of two measurements per participant, with its 95% interval (Shrout and Fleiss 1979), as Pingouin."""
    x = np.column_stack([a, b]).astype(float)
    x = x[np.isfinite(x).all(axis=1)]
    n, k = x.shape
    grand = x.mean()
    between = k * ((x.mean(1) - grand) ** 2).sum() / (n - 1)
    residual = x - x.mean(1, keepdims=True) - x.mean(0, keepdims=True) + grand
    error = (residual ** 2).sum() / ((n - 1) * (k - 1))
    f, df1, df2 = between / error, n - 1, (n - 1) * (k - 1)
    low, high = f / stats.f.ppf(0.975, df1, df2), f * stats.f.ppf(0.975, df2, df1)
    return dict(icc=(between - error) / (between + (k - 1) * error), low=(low - 1) / (low + k - 1),
                high=(high - 1) / (high + k - 1), n=n)


def band(icc):
    """Cicchetti (1994), as the Methods give it."""
    return "poor" if icc < 0.4 else "fair" if icc < 0.6 else "good" if icc < 0.75 else "excellent"


BANDS = ["poor", "fair", "good", "excellent"]
