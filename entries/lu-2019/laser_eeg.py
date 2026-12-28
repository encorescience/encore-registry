"""Loading OpenNeuro ds005284 ("26 By Biosemi") at snapshot 1.0.0, and simple laser-evoked potentials.

Every file is read into memory from the address the snapshot gives for it, never written to disk.

Where the parameters come from:
- average reference, high-pass 0.1 Hz, low-pass 30 Hz, epochs of -500 to 1000 ms, baseline the
  prestimulus interval: the paper, "EEG Preprocessing".
- N2 and P2, the most negative and most positive values between 150 and 500 ms at Cz: the paper,
  "Time-Domain Analysis".
- filter design: the paper gives none. EEGLAB's default (Hamming-windowed sinc FIR, zero phase, the
  transition width of pop_eegfiltnew) is a standard choice. No claim's outcome uses it.
- no channel is interpolated and no component removed here, unlike the paper: this is a check that the
  recordings hold laser-evoked potentials on the events' clock, not a test of a claim.
"""
import functools
import io
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import scipy.io
from scipy.signal import fftconvolve, firwin

DATASET_ID = "ds005284"
VERSION = "1.0.0"
TASK = "26ByBiosemi"
LASER = "condition 54"  # task-26ByBiosemi_events.json: "condition54", "Laser stimli"


@functools.lru_cache(None)
def files():
    """The snapshot's files: name -> {size, id, urls}."""
    query = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
             % (DATASET_ID, VERSION))
    request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=120) as r:
        return {f["filename"]: f for f in json.load(r)["data"]["snapshot"]["files"]}


_small = {}  # small files already read, by name


def read(name, first=None):
    """A file's bytes, or its first bytes (a range request)."""
    if name in _small:
        return _small[name]
    headers = {} if first is None else {"Range": f"bytes=0-{first - 1}"}
    with urllib.request.urlopen(urllib.request.Request(files()[name]["urls"][0], headers=headers), timeout=300) as r:
        return r.read()


@functools.lru_cache(None)
def table(name):
    return pd.read_csv(io.BytesIO(read(name)), sep="\t")


def subjects():
    return sorted({n.split("/")[0] for n in files() if n.startswith("sub-")})


def raw(subject, suffix):
    return f"{subject}/eeg/{subject}_task-{TASK}_{suffix}"


def over_subjects(function, workers=4):
    """function(subject) for every subject, in order. Four at a time: each holds under 0.6 GB."""
    with ThreadPoolExecutor(workers) as pool:
        return dict(zip(subjects(), pool.map(function, subjects())))


@functools.lru_cache(None)
def eeglab(folder, subject):
    """The EEG structure of a derivative's .set file, without its data."""
    m = scipy.io.loadmat(io.BytesIO(read(f"derivatives/{folder}/{subject}_{TASK}.set")), squeeze_me=True,
                         struct_as_record=False)
    return vars(m["EEG"]) if "EEG" in m else m


def prefetch(workers=8):
    """Read the small files (text files, and the .set files of the three derivative folders, 0.2 to 5.5 MB each)
    together, for speed. The .fdt files, which hold the derivatives' signals, are not read. Every function here
    reads what it needs without it."""
    names = [n for n in files() if n.endswith((".tsv", ".json", ".m", ".set")) or n in ("README", "CHANGES")]
    with ThreadPoolExecutor(workers) as pool:
        _small.update(zip(names, pool.map(read, names)))


def eeglab_text(folder, subject):
    """The text a .set file carries about itself: names, comments, history, and the condition, group and session."""
    eeg = eeglab(folder, subject)
    return {k: "\n".join(str(line).rstrip() for line in np.atleast_1d(eeg[k])) if np.size(eeg[k]) else ""
            for k in ("setname", "filename", "filepath", "comments", "history", "subject", "condition", "group", "session")}


def bdf_header(data):
    n = int(data[252:256])
    h = data[256:256 * (n + 1)]
    return {"patient": data[8:88].decode("latin-1").strip(), "recording": data[88:168].decode("latin-1").strip(),
            "start": data[168:184].decode(), "records": int(data[236:244]), "record_s": float(data[244:252]),
            "n": n, "labels": [h[16 * k:16 * (k + 1)].decode().strip() for k in range(n)],
            "units": h[96 * n:96 * n + 8].decode().strip(), "per_record": int(h[216 * n:216 * n + 8]),
            "gain": (float(h[112 * n:112 * n + 8]) - float(h[104 * n:104 * n + 8]))
            / (float(h[128 * n:128 * n + 8]) - float(h[120 * n:120 * n + 8]))}


def _sinc(fs, cutoff, width, high):
    order = int(np.ceil(3.3 / (width / fs) / 2) * 2)
    return firwin(order + 1, cutoff, window="hamming", fs=fs, pass_zero=not high)


def recording(subject):
    """One raw recording, reduced as it loads: its header, its trigger onsets, the spread of each channel,
    and Cz, C4, T8 and Fz against the average of the 64 channels, filtered 0.1 to 30 Hz."""
    data = read(raw(subject, "eeg.bdf"))
    head = bdf_header(data)
    n, per = head["n"], head["per_record"]
    fs = per / head["record_s"]
    x = np.frombuffer(data, np.uint8, offset=256 * (n + 1)).reshape(head["records"], n, per, 3)
    trigger = x[:, -1, :, 0].astype(int) + 256 * x[:, -1, :, 1].astype(int)
    trigger = trigger.ravel()
    start = np.flatnonzero((np.diff(trigger, prepend=0) != 0) & (trigger != 0))
    names = table(raw(subject, "channels.tsv")).name.tolist()  # same order as the BDF's A1 to B32
    total, keep, spread = 0, {}, {}
    for k, name in enumerate(names):
        c = x[:, k].astype(np.int32)
        v = (((c[..., 0] << 8) | (c[..., 1] << 16) | (c[..., 2] << 24)) >> 8).ravel() * head["gain"]
        v = v - np.median(v)
        total = total + v
        spread[name] = float(np.diff(np.percentile(np.diff(v), [25, 75]))[0])
        if name in ("CZ", "C4", "T8", "FZ"):
            keep[name] = v
    high = _sinc(fs, 0.05, 0.1, True)
    low = _sinc(fs, 33.75, 7.5, False)
    kernel = fftconvolve(high, low)
    half = len(kernel) // 2
    signals = {}
    for name, v in keep.items():
        v = v - total / len(names)
        v = np.concatenate([np.full(half, v[0]), v, np.full(half, v[-1])])
        signals[name] = fftconvolve(v, kernel, mode="valid")
    return {"subject": subject, "fs": fs, "head": head, "spread": spread, "signals": signals,
            "triggers": [(int(s), int(trigger[s])) for s in start]}


def average(rec, signal, onsets):
    """Mean epoch, -500 to 1000 ms around the onsets (s), prestimulus baseline, on a 1 ms grid."""
    t = np.arange(-500, 1001) / 1000
    clock = np.arange(len(signal)) / rec["fs"]
    e = np.stack([np.interp(o + t, clock, signal) for o in onsets])
    e -= e[:, t < 0].mean(1, keepdims=True)
    return e.mean(0)


def lag(rec, signal, onsets, template):
    """The shift (ms, -500 to 500) at which a recording's mean response best matches a template, an average() waveform
    of other recordings, by correlation over 100 to 600 ms; and the correlations at that shift and at no shift. The
    window holds N2 and P2; it and the range of shifts are choices for this check, which no claim uses."""
    clock = np.arange(len(signal)) / rec["fs"]
    t = np.arange(-400, 1101) / 1000
    wave = np.mean([np.interp(o + t, clock, signal) for o in onsets], 0)
    r = [np.corrcoef(template[600:1101], wave[500 + k:1001 + k])[0, 1] for k in range(-500, 501)]
    return {"lag_ms": int(np.argmax(r)) - 500, "r_at_lag": max(r), "r_unshifted": r[500]}


def n2_p2(wave):
    """Amplitude (uV) and latency (ms) of N2 and P2 in an average() waveform."""
    w = wave[650:1001]  # 150 to 500 ms
    return {"N2": w.min(), "N2_ms": 150 + int(w.argmin()), "P2": w.max(), "P2_ms": 150 + int(w.argmax())}
