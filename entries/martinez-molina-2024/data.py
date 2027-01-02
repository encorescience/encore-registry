"""Access to OpenNeuro ds005571, snapshot 1.0.1, and to the paper's behavioural tables on Zenodo. Everything is read into
memory; nothing is written to disk. Every address is the snapshot's own (`urls[0]` of the file list), pinned to it."""
import functools
import io
import json
import re
import time
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

DATASET, VERSION = "ds005571", "1.0.1"
SFREQ = 5000                      # Hz, EEG; checked against the .vhdr files
GO, NOGO, THETA, NOTHETA = 10, 21, 81, 82    # task-gnga_events.json
SHAM_C, THETA_C, NOTHETA_C = 50, 51, 52      # TMS column
ZENODO = "https://zenodo.org/api/records/13919426/files/neurocics/Martinez-Molina2024-paper.zip/content"   # commit 64662a1
NAMES = {"SFG": "gnga", "IFJ": "gngb"}       # participants.json: eega TMS over SFG, eegb TMS over IFJ


def _open(url, headers=None, tries=5, data=None):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers or {}, data=data), timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


@functools.lru_cache(None)
def files(tag=VERSION):
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed directory id urls } } }' % (DATASET, tag)
    d = json.loads(_open("https://openneuro.org/crn/graphql", {"Content-Type": "application/json"}, data=json.dumps({"query": q}).encode()))
    return {f["filename"]: f for f in d["data"]["snapshot"]["files"] if not f["directory"]}


def read(name, tag=VERSION):
    return _open(files(tag)[name]["urls"][0])


def read_range(name, start, stop, threads=8, chunk=2 ** 24):
    """Bytes start..stop of a file, by parallel range requests."""
    url, out = files()[name]["urls"][0], bytearray(stop - start)

    def get(a):
        b = min(a + chunk, stop)
        out[a - start:b - start] = _open(url, {"Range": f"bytes={a}-{b - 1}"})
    with ThreadPoolExecutor(threads) as p:
        list(p.map(get, range(start, stop, chunk)))
    return out


def table(name, tag=VERSION):
    return pd.read_csv(io.BytesIO(read(name, tag)), sep="\t", na_values=["n/a", "na"])


def many(fn, items, threads=8):
    with ThreadPoolExecutor(threads) as p:
        return list(p.map(fn, items))


def msit():
    """All MSIT trials of the 26 participants with fMRI, in file order."""
    names = sorted(f for f in files() if f.endswith("task-msit_events.tsv"))
    tabs = many(table, names)
    for n, t in zip(names, tabs):
        t["sub"] = n[:6]
    return pd.concat(tabs, ignore_index=True)


def markers(sub, site):
    """Markers of an EEG recording as (code, position in samples, counted from 1 as BrainVision does)."""
    txt = read(f"{sub}/eeg/{sub}_task-{NAMES[site]}_eeg.vmrk").decode("utf8", "replace")
    return [(m[1].replace(" ", ""), int(m[2])) for m in re.finditer(r"^Mk\d+=[^,]*,([^,]*),(\d+)", txt, re.M)]


def sessions():
    """(participant, site) of every EEG-TMS session in the snapshot."""
    return sorted((f[:6], s) for f in files() for s, t in NAMES.items() if f.endswith(f"task-{t}_events.tsv"))


def tms_session(key):
    """Stimuli of one EEG-TMS session: the events file, the pulse pattern before each run, and the responses.

    Most events files hold no responses, so the RT of a stimulus is taken from the recording's own markers: the first
    button press (S1 or S2, the two response keys) after it and before the next stimulus. No limit beyond that is set
    here. The `run` of 20 stimuli follows each train of pulses; `pulses` is 'rhythmic' when the train's intervals
    have an SD under 5 ms."""
    sub, site = key
    e = table(f"{sub}/eeg/{sub}_task-{NAMES[site]}_events.tsv")
    mk = markers(sub, site)
    st = np.array([s for c, s in mk if c in ("S10", "S21")])
    press = np.array([s for c, s in mk if c in ("S1", "S2")])
    isp = e.value.isin([THETA, NOTHETA]).to_numpy()
    train = np.cumsum(isp & ~np.r_[False, isp[:-1]])
    pat = {}
    for r in np.unique(train[isp]):
        o = e.onset.to_numpy()[isp & (train == r)]
        pat[r] = ("rhythmic" if np.diff(o).std() < .005 else "arrhythmic", o[0], o[-1], len(o))
    d = e[~isp].copy()
    d["run"] = train[~isp]
    d["pulses"] = [pat[r][0] for r in d.run]
    d["last_pulse"] = [pat[r][2] for r in d.run]
    d["first_pulse"] = [pat[r][1] for r in d.run]
    d["rt_file"] = pd.to_numeric(d.rt, errors="coerce")
    t = np.round(d.onset.to_numpy() * SFREQ).astype(int)
    end = int(files()[f"{sub}/eeg/{sub}_task-{NAMES[site]}_eeg.eeg"]["size"] // 128)
    near = np.array([np.abs(st - x).min() if len(st) else 10 ** 9 for x in t])
    rt = np.full(len(t), -99.0)
    for i, x in enumerate(t):
        j = np.searchsorted(press, x, side="right")
        if j < len(press) and press[j] < (t[i + 1] if i + 1 < len(t) else x + 2 * SFREQ):
            rt[i] = (press[j] - x) / SFREQ * 1000
    rt[t >= end] = np.nan                                  # no recording: response unknown
    d["rt"], d["recorded"], d["marker_gap"], d["sub"], d["site"], d["samples"] = rt, t < end, near, sub, site, end
    d["cond"] = d.TMS.astype(int)
    # the condition the pulses say: sham as labelled; active trains by their pattern
    d["cond_pulse"] = np.where(d.cond == SHAM_C, SHAM_C, np.where(d.pulses == "rhythmic", THETA_C, NOTHETA_C))
    d["sub_block"] = (d.run - 1) // 5                      # five runs per sub-block (Methods)
    d["run_in_block"] = (d.run - 1) % 5 + 1
    return d.drop(columns=[c for c in ("response", "delta", "fixed", "TMS") if c in d]).reset_index(drop=True)


def tms():
    return pd.concat(many(tms_session, sessions()), ignore_index=True)


@functools.lru_cache(None)
def zenodo():
    """The paper's behavioural tables (Zenodo 10.5281/zenodo.13919426), by file name."""
    z = zipfile.ZipFile(io.BytesIO(_open(ZENODO)))
    return {n.split("/")[-1]: pd.read_csv(z.open(n)) for n in z.namelist() if n.endswith(".csv")}
