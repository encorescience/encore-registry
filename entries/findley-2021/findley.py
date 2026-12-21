"""Loading and sniff measures for the behavioral data of dandiset 000217.

Findley, Wyrick, Cramer et al. (2021), eLife 10, e58523, doi:10.7554/elife.58523.

Each NWB file holds one session of one mouse: a trials table (`start_time`, `stop_time`,
`level`, `side`, `chosen`) and, in 122 of 1121 files, the thermistor signal
(`acquisition/sniff_signal`). The experiment type (the folder of the authors' data, such as
`100-0`, `80-20`, `interleaved`) and the session number are only in `session_description`
("Experiment type: interleaved, Mouse 2054, Session 01"). No file holds tracking, nose-poke
events or the session notes. Files are streamed from the archive at the pinned version; nothing
is written to disk.

Where the parameters come from:

- Codes of the trials table, from the paper's code (https://github.com/Smear-Lab/Olfactory_Search
  at commit a53d1c7af85a24aa0586c1c3a8cd88e1a64963b9, as the claims file reads it):
  "FMOS Protocol -Data Key.txt" gives condition 0 = 100:0, 1 = 80:20, 2 = 60:40, 3 = 0:0 control,
  active valve 1 = right and 2 = left, response 1 = correct and 0 = incorrect. The files name these
  columns `level`, `side` and `chosen`. Fig2C-F-performance_stats.py gives the thresholding codes,
  1 = 90:30 and 2 = 30:10.
- The first row of every trials table is all NaN (the header line of the authors' text files,
  which their code skips with `skip_header = 1`); it is dropped.
- Sampling rate of the sniff signal, 800 Hz: the file stores 0.00125 under `rate`, which is the
  sampling interval in seconds. The notebook checks the clock against the trials.
- Sniff detection follows the Methods (Data analysis): "Inhalation and exhalation times were
  extracted by finding peaks and troughs in the temperature signal after smoothing with a 25 ms
  moving window." The prominence a peak needs (`PROMINENCE`, in the file's volts) is not given; an
  assumption, as every local maximum of the smoothed signal includes quantization steps a few
  samples apart. 0.01 V is used, and 0.005 and 0.02 are shown as variants. Inhalation onset is a
  peak of the signal (the Methods give peaks first, and the signal falls fast after a peak, as air
  at room temperature cools the thermistor); the trough as onset is the claims file's variant.
  Exhalation onset is the extremum of the other sign between two onsets.
- The 5th and 95th percentile exclusion of sniff durations is the Methods'; the pool it is taken
  over is open (`exclude_sniffs`).
"""

from __future__ import annotations

import hashlib
import re
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy.signal import find_peaks

DANDISET_ID = "000217"
DANDISET_VERSION = "0.220125.2004"

SNIFF_FS = 800.0          # Hz; the files' `rate` attribute holds the interval, 0.00125 s
SMOOTH_S = 0.025          # Methods, Data analysis: 25 ms moving window
PROMINENCE = 0.01         # V, assumption (see the docstring)
PERCENTILES = (5, 95)     # Methods, Data analysis
TRIAL_TIME_LIMIT = 10.0   # s, Methods (Figure 2): trials longer than 10 s excluded
MIN_TRIALS = 80           # Methods (Figure 2): sessions under 80 trials excluded
MIN_PERFORMANCE = 0.60    # Methods (Figure 2): sessions under 60% correct on 80:20 (90:30) excluded

CONDITION = {0: "100:0", 1: "80:20", 2: "60:40", 3: "0:0"}
THRESHOLDING = {1: "90:30", 2: "30:10", 3: "0:0"}

_DESC = re.compile(r"Experiment type: (?P<exp>[^,]+), Mouse (?P<mouse>\d+), Session (?P<session>\d+)")


API = "https://api.dandiarchive.org/api"


def list_assets() -> pd.DataFrame:
    """Every asset of the pinned version: path, asset id, size and S3 address (from the asset
    metadata's `contentUrl`)."""
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000&metadata=true"
    rows = []
    while url:
        page = requests.get(url, timeout=60)
        page.raise_for_status()
        page = page.json()
        for a in page["results"]:
            s3 = [u for u in a["metadata"]["contentUrl"] if "s3.amazonaws.com" in u][0]
            rows.append(dict(path=a["path"], asset_id=a["asset_id"], size=a["size"], url=s3))
        url = page["next"]
    return pd.DataFrame(rows).sort_values("path").reset_index(drop=True)


def _open(url: str) -> h5py.File:
    return h5py.File(remfile.File(url), "r")


def read_session(path: str, asset_id: str, url: str) -> tuple[dict, pd.DataFrame]:
    """Session metadata and its trials (first, all-NaN row dropped) from one file."""
    for attempt in range(4):
        try:
            with _open(url) as f:
                desc = f["session_description"][()].decode()
                m = _DESC.match(desc)
                t = f["intervals/trials"]
                cols = {k: t[k][:] for k in ["start_time", "stop_time", "level", "side", "chosen"]}
                meta = dict(
                    path=path, asset_id=asset_id, url=url, description=desc,
                    exp=m["exp"], mouse=int(m["mouse"]), session=int(m["session"]),
                    subject_id=f["general/subject/subject_id"][()].decode(),
                    start_date=f["session_start_time"][()].decode()[:10],
                    n_rows=len(cols["level"]),
                    first_row_nan=bool(all(np.isnan(cols[k][0]) for k in cols)),
                    other_nan_rows=int(np.isnan(cols["level"][1:]).sum()),
                    contents=";".join(sorted(f"{g}/{k}" for g in ["acquisition", "analysis", "processing",
                                                                   "stimulus/presentation", "intervals"]
                                             if g in f for k in f[g].keys())),
                    n_sniff=(f["acquisition/sniff_signal/data"].shape[0]
                             if "acquisition/sniff_signal" in f else 0),
                    sniff_rate_attr=(float(f["acquisition/sniff_signal/starting_time"].attrs["rate"])
                                     if "acquisition/sniff_signal" in f else np.nan),
                )
            break
        except (OSError, KeyError, RuntimeError):
            if attempt == 3:
                raise
    trials = pd.DataFrame({k: v[1:] for k, v in cols.items()})
    trials = trials.rename(columns={"chosen": "correct"})
    trials.insert(0, "trial", np.arange(len(trials)))
    meta["n_trials"] = len(trials)
    meta["table_hash"] = hashlib.md5(trials[["start_time", "stop_time", "level", "side", "correct"]]
                                     .to_numpy().tobytes()).hexdigest()
    for k in ["path", "exp", "mouse", "session"]:
        trials[k] = meta[k]
    return meta, trials


def load_sessions(workers: int = 16) -> tuple[pd.DataFrame, pd.DataFrame]:
    """All sessions and trials of the pinned version, streamed in parallel threads."""
    assets = list_assets()
    with ThreadPoolExecutor(workers) as ex:
        out = list(ex.map(lambda r: read_session(r.path, r.asset_id, r.url), assets.itertuples()))
    sessions = pd.DataFrame([m for m, _ in out])
    trials = pd.concat([t for _, t in out], ignore_index=True)
    trials["duration"] = trials["stop_time"] - trials["start_time"]
    # Files whose trials table is identical to another file's (see the notebook's findings).
    counts = sessions.groupby("table_hash")["path"].transform("count")
    sessions["shared_table"] = counts > 1
    return sessions, trials


def read_sniff(url: str) -> np.ndarray:
    """The thermistor signal of one session, in the file's units (V)."""
    for attempt in range(4):
        try:
            with _open(url) as f:
                return f["acquisition/sniff_signal/data"][:]
        except OSError:
            if attempt == 3:
                raise


def detect_sniffs(sig: np.ndarray, polarity: str = "peak", prominence: float = PROMINENCE,
                  fs: float = SNIFF_FS) -> pd.DataFrame:
    """Inhalation and exhalation onsets (s) from the thermistor signal.

    Smoothing with a 25 ms moving window and peaks and troughs, as the Methods give them;
    `polarity` "peak" takes peaks as inhalation onsets, "trough" the reverse. One row per sniff,
    from one inhalation onset to the next: `inh`, `exh` (the opposite extremum between them),
    `sniff_dur` and `inh_dur` (s).
    """
    n = int(round(SMOOTH_S * fs))
    # summed in a fixed order: np.convolve goes through BLAS, whose rounding differs between CPUs
    # and moves peaks whose prominence is near the threshold
    c = np.zeros(len(sig) - n + 1)
    for k in range(n):
        c += sig[k: len(sig) - n + 1 + k]
    sm = np.empty(len(sig))
    sm[n // 2: n // 2 + len(c)] = c / n
    sm[: n] = sm[n]
    sm[-n:] = sm[-n - 1]
    x = sm if polarity == "peak" else -sm
    on, _ = find_peaks(x, prominence=prominence)
    if len(on) < 2:
        return pd.DataFrame(columns=["inh", "exh", "sniff_dur", "inh_dur"])
    exh = np.array([a + np.argmin(x[a:b]) for a, b in zip(on[:-1], on[1:])])
    return pd.DataFrame(dict(inh=on[:-1] / fs, exh=exh / fs,
                             sniff_dur=np.diff(on) / fs, inh_dur=(exh - on[:-1]) / fs))


def exclude_sniffs(sniffs: pd.DataFrame, by: str | None) -> pd.DataFrame:
    """Drop sniffs shorter than the 5th or longer than the 95th percentile of sniff duration.

    The Methods do not say over which pool; `by` is "path" (per session), "mouse" (per mouse),
    or None (all sniffs of all mice).
    """
    lo, hi = PERCENTILES
    if by is None:
        a, b = np.percentile(sniffs["sniff_dur"], [lo, hi])
        return sniffs[(sniffs["sniff_dur"] >= a) & (sniffs["sniff_dur"] <= b)]
    q = sniffs.groupby(by)["sniff_dur"].quantile([lo / 100, hi / 100]).unstack()
    a = sniffs[by].map(q[lo / 100])
    b = sniffs[by].map(q[hi / 100])
    return sniffs[(sniffs["sniff_dur"] >= a) & (sniffs["sniff_dur"] <= b)]


def label_epochs(times: np.ndarray, trials: pd.DataFrame) -> tuple[np.ndarray, np.ndarray]:
    """For each time, the trial it falls in (start to stop) and the ITI it falls in (a stop to the
    next start), as trial indices, or -1. Times before the first start or after the last stop are
    in neither."""
    st = trials["start_time"].to_numpy()
    sp = trials["stop_time"].to_numpy()
    i = np.searchsorted(st, times, side="right") - 1
    ok = i >= 0
    in_trial = np.where(ok & (times < sp[np.clip(i, 0, None)]), i, -1)
    nxt = np.r_[st[1:], -np.inf]
    in_iti = np.where(ok & (times >= sp[np.clip(i, 0, None)]) & (times < nxt[np.clip(i, 0, None)]), i, -1)
    return in_trial, in_iti


def performance(trials: pd.DataFrame, level=None) -> float:
    """Percent correct over trials of `level` (one code or a list), or over non-omission trials."""
    if level is None:
        sel = trials["level"] != 3
    else:
        sel = trials["level"].isin(np.atleast_1d(level))
    return 100 * trials.loc[sel, "correct"].mean() if sel.any() else np.nan
