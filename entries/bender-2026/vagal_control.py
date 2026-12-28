"""Loading and measures for SPARC dataset 655 (rat heart rate under closed-loop vagal control).

Bender, Green, Thakkar, Zimmerman, Elazab, Kilgore & Vrabec (2026), IEEE Trans Neural Syst Rehabil
Eng, doi:10.1109/tnsre.2026.3663907. Files are read from the public S3 bucket at the object versions
of dataset version 1. The Spike2 files (.smrx) are opened from memory; nothing is written to disk.

Where the parameters come from:

- Target zone 40 to 60%, 840 s of control, time to the zone (first time under 60%), time in the zone:
  the claims' criteria (Results, Time to Setpoint, Time at Setpoint, Behavior).
- Heart rate signals. "rolling": the controller's, the mean R-R interval of the preceding 2 s
  (Methods, Controller). "beat": one value per beat, no smoothing (the claims' stand-in for a Spike2
  heart rate). "spike2": the mean of the beat-by-beat rate within 2 s either side, which is the
  smoothing saved with the recordings (channel process 9, argument 2, of the heart rate channel in
  the .s2rx files) and the one that gives back the deposited traces of derivative/HR.
- Normalization. 0% is the lowest heart rate in the last 30 Hz test stimulation before the controller
  is turned on; 100% is (i) the value when the controller is turned on, (ii) the mean from 2 min after
  the test stimulation to that moment, or (iii) the levels the experimenters saved with the recording
  (cursors "VS", "BL" and "50%" in the .s2rx files), which define the setpoint (Methods, Data
  Collection: the setpoint is halfway between 0% and 100%).
- Block current. The amplitude channel, labelled "mAp", is read as mA peak-to-peak, an assumption: it is
  the controller's output, which the Methods define in mA peak-to-peak (Calibration, paragraph 2). The
  notebook shows the result if it is peak.
- Sampling interval 0.5 s: the controller's, and that of the deposited traces.
- `code_category` follows files/derivative/Classification/trialClassify.m, the authors' deposited code.
- Output of the control electrode: the frequency envelope is -10 while the 10 kHz block is on and the
  stimulation frequency in Hz otherwise. For subject Bimodal01, recorded with another stimulator, the
  pulse times take the place of the frequency envelopes.
- Standard choices that cannot change a result: envelopes are reduced to 0.5 s medians; a frequency
  below 0.5 Hz counts as no stimulation.
"""

from __future__ import annotations

import io
import json
import os
import re
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
import sonpy

BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/655/"
MANIFEST_VERSION = "DGhj8q1f.Oi6okJK3KSoK0AILqsaIR7A"
GAINS = [2, 5, 10]
DT = 0.5
CONTROL_S = 840.0
GRID = np.arange(0, CONTROL_S + DT / 2, DT)
LOW, HIGH = 0.4, 0.6
HALF_WINDOW_S = 2.0


def _read(url: str) -> bytes:
    with fsspec.open(url, block_size=2**20) as f:
        return f.read()


def manifest() -> dict[str, dict]:
    files = json.loads(_read(f"{BUCKET}manifest.json?versionId={MANIFEST_VERSION}"))["files"]
    return {f["path"]: f for f in files}


def read_file(files: dict, path: str) -> bytes:
    """One file of the pinned version, into memory."""
    return _read(BUCKET + urllib.parse.quote(path) + "?versionId=" + files[path]["s3VersionId"])


def read_header(files: dict, path: str) -> str:
    """The first line of a text file."""
    url = BUCKET + urllib.parse.quote(path) + "?versionId=" + files[path]["s3VersionId"]
    with fsspec.open(url, block_size=2**16) as f:
        return f.read(200).split(b"\n")[0].decode().strip()


def _wave(son, channel: int, tick: float) -> tuple[np.ndarray, np.ndarray]:
    """Times and values of a waveform channel, which may have gaps."""
    step, last, pos, t, v = son.ChannelDivide(channel), son.ChannelMaxTime(channel), 0, [], []
    while pos <= last:
        first = son.FirstTime(channel, pos, last + 1)
        if first < 0:
            break
        x = np.array(son.ReadFloats(channel, int((last - first) // step) + 1, first), dtype="f4")
        if not len(x):
            break
        t.append((first + np.arange(len(x)) * step) * tick)
        v.append(x)
        pos = first + len(x) * step
    return np.concatenate(t), np.concatenate(v)


def _reduce(t, v, grid):
    """Median of the samples in each 0.5 s bin (nan where a bin has none)."""
    s = pd.Series(v).groupby(np.floor(t / DT).astype(int)).median()
    return s.reindex(range(len(grid))).to_numpy()


def _pulse_rate(events, grid):
    """Pulse frequency at the middle of each bin, from the interval around it; 0 when over 3 s."""
    mid, rate = grid + DT / 2, np.zeros(len(grid))
    j = np.searchsorted(events, mid)
    ok = (j > 0) & (j < len(events))
    gap = events[j[ok]] - events[j[ok] - 1]
    rate[ok] = np.where(gap < 3, 1 / gap, 0)
    return rate


def load_recording(files: dict, path: str) -> dict:
    """One recording: beat times, both electrodes' output in 0.5 s bins, and the saved cursors."""
    fd = os.memfd_create("smrx")
    try:
        os.write(fd, read_file(files, path))
        son = sonpy.SonFile(f"/proc/self/fd/{fd}", True)
        tick = son.GetTimeBase()
        names = {son.GetChannelTitle(c): c for c in range(son.MaxChannels())
                 if son.ChannelType(c) != sonpy.DataType.Off}
        units = {n: son.GetChannelUnits(c) for n, c in names.items()}
        channels = {n: {"unit": units[n], "scale": son.GetChannelScale(c), "offset": son.GetChannelOffset(c),
                        "comment": son.GetChannelComment(c) or "(none)"} for n, c in names.items() if n in ("StimAmp", "CtrlAmp")}
        h = son.GetTimeDate()
        beats = np.array(son.ReadEvents(names["ECG Peak"], 10_000_000, 0)) * tick
        grid = np.arange(0, son.ChannelMaxTime(names["ECG"]) * tick, DT)
        out = {}
        for key in ("StimAmp", "CtrlAmp", "StimFreq", "CtrlFreq"):
            if key in names:
                out[key] = _reduce(*_wave(son, names[key], tick), grid)
        for key, trig in (("StimFreq", "StimTrig"), ("CtrlFreq", "CtrlTrig")):
            if trig in names:
                pulses = np.array(son.ReadEvents(names[trig], 10_000_000, 0)) * tick
                if key == "StimFreq":
                    out["perturbation_pulses"] = pulses
                rate = _pulse_rate(pulses, grid)
                out[key] = np.where(rate > 1000, -10.0, rate)
        del son
    finally:
        os.close(fd)
    xml = read_file(files, path.replace(".smrx", ".s2rx")).decode()
    cursors = {label.split(":")[0].strip(): float(pos) for pos, label in
               re.findall(r'<HCur id="\d" Pos="([^"]+)"[^>]*LabStr="([^"]*)"', xml)}
    name = path.split("/")[-1][5:-5]
    subject, tset, trial, gain = name.split("-")
    return {"name": name, "subject": subject, "set": f"{subject}-{tset}", "trial": trial,
            "gain": int(gain[4:]), "units": units, "channels": channels, "t": grid, "beats": beats, **out,
            "start": pd.Timestamp(h[6], h[5], h[4], h[3], h[2], h[1]), "cursors": cursors}


def load_recordings(files: dict) -> dict[str, dict]:
    paths = sorted(p for p in files if p.endswith(".smrx"))
    with ThreadPoolExecutor(3) as pool:
        recordings = list(pool.map(lambda p: load_recording(files, p), paths))
    for r in recordings:
        r.update(timing(r))
    return {r["name"]: r for r in recordings}


def timing(r: dict) -> dict:
    """Start of the sweep, controller on, and the last 30 Hz test stimulation before it, in seconds.

    The sweep starts at the last 1 Hz step that is followed, 10 s later, by a 2 Hz step;
    controller on is the last onset of the control electrode's output in the 150 s before that.
    """
    f, t = r["StimFreq"], r["t"]
    level = np.round(f)
    k = int(10 / DT)
    if "perturbation_pulses" in r:
        # Bimodal01: one pulse when the controller is turned on, silence, then the sweep
        pulses = r["perturbation_pulses"]
        gap = np.flatnonzero(np.diff(pulses) > 20)[-1]
        start_on, start_sweep = pulses[gap], pulses[gap + 1]
    else:
        up = [i for i in range(1, len(f) - k - 1)
              if level[i] == 1 and level[i - 1] == 0 and level[i + k // 2] == 1 and level[i + k + 1] == 2]
        source = np.nan_to_num(r["CtrlAmp"]) > 0.1
        onsets = [i for i in range(max(up[-1] - int(150 / DT), 1), up[-1]) if source[i] and not source[i - 1]]
        start_on, start_sweep = t[onsets[-1]], t[up[-1]]
    on = int(np.searchsorted(t, start_on))
    test = np.zeros(len(f), bool)
    for key in ("StimFreq", "CtrlFreq"):
        test |= r[key] > 28
    test[on:] = False
    idx = np.flatnonzero(test)
    window = electrode = None
    if len(idx):
        runs = [b for b in np.split(idx, np.flatnonzero(np.diff(idx) > 4) + 1) if len(b) * DT >= 3]
        # an aborted start of the controller can hold the control electrode at 30 Hz: the test
        # stimulation is a run in which the other electrode is silent and the frequency jumps to 30 Hz
        runs = [b for b in runs if max(r["StimFreq"][max(b[0] - 3, 0)], r["CtrlFreq"][max(b[0] - 3, 0)]) < 15]
        if runs:
            b = runs[-1]
            window = (t[b[0]], t[b[-1]] + DT)
            electrode = "perturbation" if np.median(r["StimFreq"][b]) > 28 else "control"
    return {"sweep": float(start_sweep), "on": float(start_on), "test": window, "test_electrode": electrode}


def heart_rate(r: dict, times, signal: str) -> np.ndarray:
    """Heart rate in bpm at the given times (signals: see the module docstring)."""
    beats, times = r["beats"], np.asarray(times, float)
    end, rr = beats[1:], np.diff(beats)
    if signal == "beat":
        return 60 / rr[np.clip(np.searchsorted(end, times, side="right") - 1, 0, len(rr) - 1)]
    x = rr if signal == "rolling" else 60 / rr
    total = np.r_[0, np.cumsum(x)]
    lo = np.searchsorted(end, times - HALF_WINDOW_S)
    hi = np.searchsorted(end, times + (0 if signal == "rolling" else HALF_WINDOW_S))
    with np.errstate(invalid="ignore"):
        mean = (total[hi] - total[lo]) / np.where(hi > lo, hi - lo, np.nan)
    return 60 / mean if signal == "rolling" else mean


def reference(r: dict, signal: str, rest: str) -> tuple[float, float]:
    """The heart rates of 0% and 100% (rest: 'i', 'ii' or 'iii', see the module docstring)."""
    if rest == "iii":
        return r["cursors"]["VS"], r["cursors"]["BL"]
    if r["test"] is None:
        return np.nan, np.nan
    zero = np.nanmin(heart_rate(r, np.arange(*r["test"], 0.1), signal))
    if rest == "i":
        return zero, float(heart_rate(r, [r["on"]], signal)[0])
    begin = r["test"][1] + 120
    if begin >= r["on"]:
        return zero, np.nan
    return zero, float(np.nanmean(heart_rate(r, np.arange(begin, r["on"], 0.1), signal)))


def normalized(r: dict, signal: str, rest: str) -> np.ndarray:
    """Normalized heart rate on GRID, from controller on (1 = 100%)."""
    zero, full = reference(r, signal, rest)
    return (heart_rate(r, r["on"] + GRID, signal) - zero) / (full - zero)


def deposited_traces(files: dict) -> dict[str, np.ndarray]:
    """The authors' normalized heart rates of derivative/HR, keyed by '<rat id> t<number>'."""
    traces = {}
    for gain in GAINS:
        sheet = pd.read_excel(io.BytesIO(read_file(files, f"files/derivative/HR/{gain}x_HR.xlsx")))
        for column in sheet.columns[1:10]:
            rat, _, trial = column.split(" ")[1].split("_")
            traces[f"{rat} {trial}"] = (gain, sheet[column].to_numpy(float)[:len(GRID)])
    return traces


def time_to_zone(x):
    return np.argmax(x < HIGH) * DT if (x < HIGH).any() else np.nan


def time_in_zone(x):
    return np.sum((x > LOW) & (x < HIGH)) * DT


def excursions(x, start_counts=True, low=LOW, high=HIGH):
    """(alternating excursions, pairs of one above followed by one below) outside the zone."""
    side = np.where(x > high, 1, np.where(x < low, -1, 0))
    side = side[side != 0]
    seq = side[np.r_[True, np.diff(side) != 0]] if len(side) else side
    if not start_counts and len(seq) and seq[0] == 1:
        seq = seq[1:]
    return len(seq), int(np.sum((seq[:-1] == 1) & (seq[1:] == -1)))


def category(x, count="a", start_counts=True, first="oscillating"):
    """Category of a trial by the rules of Results, Behavior, under one reading of the criterion."""
    n, pairs = excursions(x, start_counts)
    oscillating = (pairs if count == "a" else n) >= 5
    slow = np.mean((x > LOW) & (x < HIGH)) < 0.5
    if oscillating and (first == "oscillating" or not slow):
        return "oscillating"
    return "slow" if slow else "stable"


def _matlab_smooth(x, span=20):
    """MATLAB smooth(x, 20): a centred moving average of 19 points, shorter at the ends."""
    half, n = (span - 1) // 2, len(x)
    w = [min(i, n - 1 - i, half) for i in range(n)]
    return np.array([x[i - k:i + k + 1].mean() for i, k in enumerate(w)])


def code_category(x, low=0.35, high=0.66):
    """trialClassify.m: at least 5 entries below 35% and 5 above 66% is oscillating."""
    s = _matlab_smooth(x)
    down, up = (np.sum(np.diff(m.astype(int)) > 0) for m in (s < low, s > high))
    if down >= 5 and up >= 5:
        return "oscillating"
    return "stable" if np.sum((s > LOW) & (s < HIGH)) > len(s) * 0.5 else "slow"


def control_output(r: dict) -> pd.DataFrame:
    """Control electrode output from controller on: mode (1 stimulation, -1 block, 0 none), amplitude."""
    i = np.searchsorted(r["t"], r["on"]) + np.arange(int(CONTROL_S / DT))
    i = i[i < len(r["t"])]
    f, a = r["CtrlFreq"][i], r["CtrlAmp"][i]
    return pd.DataFrame({"s": np.arange(len(i)) * DT, "mode": np.where(f < -5, -1, np.where(f >= 0.5, 1, 0)),
                         "amplitude": np.abs(a), "frequency": f, "sweep_hz": r["StimFreq"][i]})
