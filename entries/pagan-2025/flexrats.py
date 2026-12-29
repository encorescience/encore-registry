"""Loading and measures for the rat behaviour of dandiset 001550, with the paper's published tables.

Pagan, Tang, Aoi, Pillow, Mante, Sussillo & Brody (2025), Nature 639, 421-429,
doi:10.1038/s41586-024-08433-6.

Each NWB file holds one behavioural session: a trials table (context, evidence strengths, outcome,
pulse times relative to the centre poke) and, in some TaskSwitch6 sessions, `opto_epochs`. The files
are 1.3 MB on average and nearly every trial column is used, so each is streamed whole into memory;
nothing is written to disk.

Where the parameters come from (the claims file is claims/pagan-2025.yaml; "code" is
https://github.com/Brody-Lab/flexible_decision_making_rats at the commit in `CODE_COMMIT`):

- Valid trials (outcome codes 1, 2, 5, 6), choice, the session selection (100 valid trials, fraction
  correct 0.7, feature selection index 0.7), the 26 bins of 50 ms, the log ratio of counts plus
  machine epsilon, the penalty on squared differences of neighbouring weights, its candidate weights
  and the slope index: the claims file, which cites the Methods and the code.
- `RIDGE_LAMBDAS` and the "ridge" fits: the Methods' wording ("ridge regression", its weight chosen by
  cross-validation), shown beside the claims file's fit. The paper gives no grid.
- `smoothed_index`: save_training_all.m and ExtDataFigure2g.m.
- `CODE_LAMBDA = 200` and the scaling of the penalty against the mean log loss: costFunction.m and
  compute_logistic_regression.m.
- The looser selection `EPHYS_*` (0.65, 0.6): compute_logistic_regression_all_ephys_rats.m.
- `neural_slopes`: get_neural_slope.m. `context_axis_angles`: ExtDataFigure5ag.m.
- `match_cells`: the contiguous run is the criterion's rule (claims file, neural-link), which has no source
  in the paper or its code. The match by centre poke times, with its 2 ms tolerance, is this attempt's
  variant and decides no outcome; the times are `behav.tim` in the paper's cell files.
- Numerical details that cannot change a result (standard choices): logistic regressions are solved
  by Newton's method on the same objective the code gives to fminunc; the session index is fitted on
  the counts of right choices per combination of evidence strengths, which has the same likelihood
  as fitting single trials.
"""

from __future__ import annotations

import datetime as dt
import io
import re
import tarfile
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import requests
import scipy.io as sio

DANDISET_ID = "001550"
DANDISET_VERSION = "0.261214.1353"
API = "https://api.dandiarchive.org/api"
CODE_REPO = "Brody-Lab/flexible_decision_making_rats"
CODE_COMMIT = "0ea8fdb7c56d755d99155171cc314dbbc24393ac"

TASK_PROTOCOLS = ("TaskSwitch4", "TaskSwitch4new", "TaskSwitch6")   # claims file
MIN_VALID, MIN_HIT, MIN_INDEX = 100, 0.7, 0.7                       # Methods, Analysis of behaviour
EPHYS_HIT, EPHYS_INDEX = 0.65, 0.6                                  # code, variant for Figure 5d
N_BINS, BIN_S, STIM_S = 26, 0.05, 1.3                               # Methods
CODE_LAMBDA = 200.0                                                 # code
LAMBDAS = (20.0, 200.0, 2000.0)                                     # claims file
EPHYS_RATS = ("P049", "P055", "P059", "P095", "P100", "P101", "P102")   # Figure5d.m
EPS = np.finfo(float).eps


# ---------------------------------------------------------------- fetching

def fetch(url: str, tries: int = 6) -> bytes:
    """The bytes at a URL, tried again on a network error; raises when every try fails."""
    for k in range(tries):
        try:
            r = requests.get(url, timeout=60)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(2 ** k)


def list_assets() -> pd.DataFrame:
    """Every NWB file of the pinned version, with its metadata as the archive holds it."""
    base = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000&metadata=true&page="
    first = requests.get(base + "1", timeout=120)
    first.raise_for_status()
    first = first.json()
    pages = [first]
    with ThreadPoolExecutor(4) as pool:
        def get(i):
            r = requests.get(base + str(i), timeout=120)
            r.raise_for_status()
            return r.json()
        pages += pool.map(get, range(2, first["count"] // 1000 + 2))
    rows = []
    for a in (x for p in pages for x in p["results"]):
        m = re.fullmatch(r"sub-(\w+)/sub-\w+_ses-(\w+)-(\d{6})([a-z]*)\.nwb", a["path"])
        md = a["metadata"]
        who = md["wasAttributedTo"][0]
        rows.append({"path": a["path"], "rat": m[1], "protocol": m[2], "date": m[3], "letter": m[4],
                     "session": f"{m[2]}-{m[3]}{m[4]}", "size": a["size"],
                     "url": next(u for u in md["contentUrl"] if "s3.amazonaws" in u),
                     "sha256": md["digest"].get("dandi:sha2-256"),
                     "sex": who.get("sex", {}).get("name"), "strain": who.get("strain", {}).get("name")})
    return pd.DataFrame(rows).sort_values(["rat", "date", "protocol", "letter"]).reset_index(drop=True)


# ---------------------------------------------------------------- logistic regressions

def logit_newton(X, y, n=None, P=None, start=None, max_iter=100, tol=1e-10):
    """Weights that minimise the mean log loss of y successes out of n, plus theta' P theta.

    X has its intercept column. Returns the weights and whether the steps converged.
    """
    n = np.ones(len(y)) if n is None else n
    m = n.sum()
    th = np.zeros(X.shape[1]) if start is None else start.copy()
    P2 = np.zeros((X.shape[1],) * 2) if P is None else 2 * P

    def loss(t):
        z = X @ t
        return (n * np.logaddexp(0, z) - y * z).sum() / m + 0.5 * t @ P2 @ t
    cur = loss(th)
    for _ in range(max_iter):
        h = 1 / (1 + np.exp(-(X @ th)))
        g = X.T @ (n * h - y) / m + P2 @ th
        H = (X * (n * h * (1 - h))[:, None]).T @ X / m + P2
        try:
            step = np.linalg.solve(H, g)
        except np.linalg.LinAlgError:
            return th, False
        s = 1.0
        while True:
            new = th - s * step
            val = loss(new)
            if val <= cur + 1e-15 or s < 1e-6:
                break
            s /= 2
        th, cur = new, val
        if np.abs(s * step).max() < tol * max(1.0, np.abs(th).max()):
            return th, True
    return th, False


def strength_weights(gdir, gfreq, right):
    """(w_loc, w_frq, converged): choice on the two generative strengths (Methods, equations 4 and 6).

    NaN where the fit is undefined: a strength that does not vary, or collinear strengths.
    """
    ok = np.isfinite(gdir) & np.isfinite(gfreq)
    gdir, gfreq, right = gdir[ok], gfreq[ok], right[ok]
    if len(right) < 3 or np.ptp(gdir) == 0 or np.ptp(gfreq) == 0 or right.min() == right.max():
        return np.nan, np.nan, False
    cells, inv = np.unique(np.c_[gdir, gfreq], axis=0, return_inverse=True)
    inv = inv.ravel()
    X = np.c_[np.ones(len(cells)), cells]
    if np.linalg.matrix_rank(X) < 3:
        return np.nan, np.nan, False
    th, ok = logit_newton(X, np.bincount(inv, right.astype(float)), np.bincount(inv).astype(float))
    return th[1], th[2], ok


def relative_weights(gdir, gfreq, right, loc_context):
    """Relative weight of location in the LOC context and of frequency in the FRQ context (eqs 5, 7)."""
    a = strength_weights(gdir[loc_context], gfreq[loc_context], right[loc_context])
    b = strength_weights(gdir[~loc_context], gfreq[~loc_context], right[~loc_context])
    with np.errstate(all="ignore"):
        return a[0] / (a[0] + a[1]), b[1] / (b[0] + b[1])


# ---------------------------------------------------------------- one session

def _text(x):
    return x.decode() if isinstance(x, bytes) else str(x)


def pulse_counts(trials, width: float, n_bins: int) -> np.ndarray:
    """Counts per trial of right, left, high and low pulses in bins from the centre poke, (4, trials, bins)."""
    n = len(trials["id"])
    out = np.zeros((4, n, n_bins), np.uint8)
    for name, kinds in (("right_hi", (0, 2)), ("right_lo", (0, 3)), ("left_hi", (1, 2)), ("left_lo", (1, 3))):
        if name not in trials:
            continue
        t = trials[name][:]
        owner = np.repeat(np.arange(n), np.diff(np.r_[0, trials[name + "_index"][:].astype(np.int64)]))
        b = np.floor(t / width + 1e-9)
        ok = (b >= 0) & (b < n_bins)
        c = np.bincount(owner[ok] * n_bins + b[ok].astype(int), minlength=n * n_bins).reshape(n, n_bins)
        for k in kinds:
            out[k] += c.astype(np.uint8)
    return out


def read_session(row: dict, fine: bool = False) -> dict:
    """One session, reduced to what the analyses use.

    `counts` (right, left, high, low per 50 ms bin, valid trials only) is kept for task sessions that
    pass the looser selection of the Figure 5d code, which contains the Methods' selection. With
    `fine`, the counts are per 10 ms, for every trial.
    """
    f = h5py.File(io.BytesIO(fetch(row["url"])), "r")
    tr = f["intervals/trials"]
    sub = f["general/subject"]
    col = lambda k: tr[k][:] if k in tr else None
    start = dt.datetime.fromisoformat(_text(f["session_start_time"][()]))
    born = dt.datetime.fromisoformat(_text(sub["date_of_birth"][()])) if "date_of_birth" in sub else None
    s = {"path": row["path"], "rat": row["rat"], "protocol": row["protocol"], "session": row["session"],
         "date": row["date"], "subject_id": _text(sub["subject_id"][()]), "session_id": _text(f["general/session_id"][()]),
         "sex": _text(sub["sex"][()]), "strain": _text(sub["strain"][()]), "start": start,
         "age_days": (start.replace(tzinfo=None) - born.replace(tzinfo=None)).total_seconds() / 86400 if born else np.nan,
         "born": born.date() if born else None, "t0": tr["start_time"][:], "t1": tr["stop_time"][:],
         "n": len(tr["id"]), "columns": sorted(tr), "counts": None, "opto": None,
         "ephys": "units" in f or "extracellular_ephys" in f["general"] or any(
             "ElectricalSeries" in k for g in ("acquisition", "processing") for k in f[g])}
    if row["protocol"] not in TASK_PROTOCOLS + ("TaskSwitch4repeat",):   # only dates, trial times and columns are used
        f.close()
        return s
    res = tr["HistorySection_result_history"][:].astype(np.uint8)
    task = np.array([_text(x) for x in tr["HistorySection_task_history"][:]])
    side = np.array([_text(x) for x in tr["HistorySection_side_history"][:]])
    s |= {"cpoke": col("cpoke_start_time"), "res": res,
          "loc": task == "d", "task_codes": sorted(set(task)), "side_codes": sorted(set(side)), "side_r": side == "r",
          "gdir": tr["HistorySection_gammadir_history"][:].astype(np.float32),
          "gfreq": tr["HistorySection_gammafreq_history"][:].astype(np.float32),
          "gen_dir": col("gamma_dir"), "gen_freq": col("gamma_freq"), "stim_s": col("duration"),
          "hit_col": col("HistorySection_hit_history")}
    valid = np.isin(res, (1, 2, 5, 6))
    s["valid"], s["right"] = valid, s["side_r"] == (res == 1)
    s["n_valid"] = int(valid.sum())
    s["hit"] = float((res[valid] == 1).mean()) if valid.any() else np.nan
    s["w_loc"], s["w_frq"] = relative_weights(s["gdir"][valid].astype(float), s["gfreq"][valid].astype(float),
                                              s["right"][valid], s["loc"][valid])
    s["index"] = (s["w_loc"] + s["w_frq"]) / 2
    if fine:
        s["fine"] = pulse_counts(tr, 0.01, 130)
    elif s["n_valid"] >= MIN_VALID and s["hit"] >= EPHYS_HIT and s["index"] >= EPHYS_INDEX:
        s["counts"] = pulse_counts(tr, BIN_S, N_BINS)[:, valid]
    if "opto_epochs" in f["intervals"]:
        o = f["intervals/opto_epochs"]
        sites = np.split(o["optogenetic_sites"][:], o["optogenetic_sites_index"][:-1].astype(int))
        s["opto"] = {"start": o["start_time"][:], "stop": o["stop_time"][:], "on": o["stimulation_on"][:],
                     "n_sites": np.array([len(set(x)) for x in sites]), "wavelength": o["wavelength_in_nm"][:],
                     "power": o["power_in_mW"][:]}
    for k in ("opto_left", "opto_right"):
        s[k] = col(f"HistorySection_{k}_history")
    f.close()
    return s


def _read_many(rows):
    with ThreadPoolExecutor(6) as pool:
        return list(pool.map(read_session, rows))


def load_sessions(assets: pd.DataFrame, workers: int = 4) -> list[dict]:
    """Every session, in the order of `assets`."""
    rows = assets.to_dict("records")
    parts = [rows[i:i + 60] for i in range(0, len(rows), 60)]
    with ProcessPoolExecutor(workers) as pool:
        return [s for part in pool.map(_read_many, parts) for s in part]


def passes(s: dict, min_hit: float = MIN_HIT, min_index: float = MIN_INDEX) -> bool:
    """The session selection (Methods, Analysis of behaviour)."""
    return s["n_valid"] >= MIN_VALID and s["hit"] >= min_hit and s["index"] >= min_index


def smoothed_index(sessions: list[dict], span: int = 13) -> tuple[list[dict], np.ndarray]:
    """The feature selection index as Extended Data Figure 2g plots it, and the sessions it is given for.

    save_training_all.m keeps sessions with more than 100 valid trials and passes each relative weight
    through MATLAB's smooth with a span of 14, which that function lowers to 13; near the ends the
    window shrinks symmetrically. ExtDataFigure2g.m averages the two. Undefined weights are left out.
    """
    q = [s for s in sessions if s["n_valid"] > MIN_VALID and np.isfinite(s["index"])]
    x = np.array([s["index"] for s in q])
    h = [min(span // 2, i, len(x) - 1 - i) for i in range(len(x))]
    return q, np.array([x[i - k:i + k + 1].mean() for i, k in enumerate(h)])


def block_starts(s: dict) -> np.ndarray:
    """Index of the first trial of every run of trials with one context, over all trials."""
    return np.flatnonzero(np.r_[True, s["loc"][1:] != s["loc"][:-1]])


def position_in_block(s: dict) -> tuple[np.ndarray, np.ndarray]:
    """Per trial, its position in its block (from 1, counting all trials) and its block number (from 0)."""
    b = block_starts(s)
    number = np.searchsorted(b, np.arange(s["n"]), side="right") - 1
    return np.arange(s["n"]) - b[number] + 1, number


def epoch_types(s: dict) -> np.ndarray:
    """Per trial, 'none' or the kind of optogenetic epoch that starts within it: 'bilateral full', 'left or right half'..."""
    o = s["opto"]
    i = np.searchsorted(s["t0"], o["start"], side="right") - 1
    if not ((o["start"] >= s["t0"][i]) & (o["start"] <= s["t1"][i])).all():
        raise ValueError(f"{s['path']}: an epoch lies in no trial")
    kind = np.full(s["n"], "none", object)
    kind[i] = [("bilateral " if n == 2 else "unilateral ") + ("full" if d > 1 else "half")
               for n, d in zip(o["n_sites"], o["stop"] - o["start"])]
    return kind


def read_pokes(row: dict) -> dict:
    """Port, poke-in and poke-out time of every stay in a port, from the events table."""
    with h5py.File(io.BytesIO(fetch(row["url"])), "r") as f:
        e = f["acquisition/task_recording/events"]
        names = np.array([_text(x) for x in f["general/task/event_types/event_name"][:]])
        return {"port": names[e["event_type"][:]], "in": e["timestamp"][:], "out": e["timestamp"][:] + e["duration"][:]}


# ---------------------------------------------------------------- cells and sessions

def _codes(loc, gdir, right) -> bytes:
    return (np.round((gdir + 4) * 2).astype(int) * 4 + loc * 2 + right).astype(np.uint8).tobytes()


def match_cells(cells: dict, sessions: list[dict]) -> pd.DataFrame:
    """Which sessions of its rat each published cell matches, by two rules.

    `run`: the cell's trials (context, location strength, choice) equal a contiguous run of the session's
    valid trials, the claim's rule. `time`: every centre poke time in the cell file (row 4 of `tim`) is
    within 2 ms of the centre poke of a valid trial of the session; `agree` is then the fraction of the
    cell's trials with the same context, both strengths and choice, and `skipped` the number of the
    session's valid trials between the cell's first and last that the cell leaves out.
    """
    by = {}
    for s in sessions:
        if s["n_valid"]:
            v = np.flatnonzero(s["valid"])
            by.setdefault(s["rat"], []).append((s, v, np.nan_to_num(s["cpoke"][v], nan=-1.0),
                                                _codes(s["loc"][v], s["gdir"][v], s["right"][v])))
    memo, rows = {}, []
    for number, c in sorted(cells.items()):
        code, t = _codes(c["loc"], c["gdir"], c["right"]), c["tim"][3]
        key = (c["rat"], code, t.tobytes())
        if key not in memo:
            run = [s["session"] for s, _, _, k in by[c["rat"]] if code in k]
            time_ = []
            for s, v, poke, _ in by[c["rat"]]:
                j = np.minimum(np.searchsorted(poke, t - 0.002), len(poke) - 1)
                if (np.abs(poke[j] - t) < 0.002).all():
                    i = v[j]
                    same = ((s["loc"][i] == c["loc"]) & (s["gdir"][i] == c["gdir"]) & (s["gfreq"][i] == c["gfreq"])
                            & (s["right"][i] == c["right"])).mean()
                    time_.append((s["session"], same, int(j[-1] - j[0] + 1 - len(j))))
            memo[key] = run, time_
        run, time_ = memo[key]
        first = time_[0] if time_ else (None, np.nan, np.nan)
        rows.append({"cell": number, "rat": c["rat"], "trials": len(c["loc"]), "n_run": len(run),
                     "run": run[0] if run else None, "n_time": len(time_), "time": first[0], "agree": first[1],
                     "skipped": first[2]})
    return pd.DataFrame(rows).set_index("cell")


# ---------------------------------------------------------------- the paper's repository

def read_paper_repository(sample: dict[str, set]) -> dict:
    """The paper's tables, read from one stream of its repository at the pinned commit.

    `sample` gives, per rat, the sessions whose per-trial tables are kept in full; of the others only
    the per-session table is kept. Each cell file is reduced to its rat, region and trial variables.
    """
    url = f"https://codeload.github.com/{CODE_REPO}/tar.gz/{CODE_COMMIT}"
    out = {"sessions": {}, "trials": {}, "cells": {}}
    with requests.get(url, stream=True, timeout=120) as r:
        r.raise_for_status()
        with tarfile.open(fileobj=r.raw, mode="r|gz") as tar:
            for member in tar:
                name = member.name.split("/", 1)[-1]
                m = re.fullmatch(r"data/(?:Sessions_trials/(\w+)_sessions|neural_data/cell_(\d+)|"
                                 r"(combined_kernels|combined_kernels_per_context|rat_for_each_neuron|numsessions_all_rats|"
                                 r"logistic_regression_results_ephys_rats|taskswitch_all_rats)|"
                                 r"logistic_regression_results/logreg_best_(\w+)_5)\.mat", name)
                if not m:
                    continue
                blob = io.BytesIO(tar.extractfile(member).read())
                if m[1]:
                    _paper_sessions(m[1], blob, sample.get(m[1], set()), out)
                elif m[2]:
                    out["cells"][int(m[2])] = _paper_cell(blob)
                elif m[3]:
                    out[m[3]] = sio.loadmat(blob, squeeze_me=True)
                else:
                    out.setdefault("logreg", {})[m[4]] = sio.loadmat(blob, squeeze_me=True)
    return out


def _paper_sessions(rat, blob, wanted, out):
    table = sio.loadmat(blob, variable_names=["sessions"], squeeze_me=True)["sessions"]
    rows = []
    for e in table:
        m = re.search(r"@(\w+?)_[A-Za-z]+_(\w+)_(\d{6})([a-z]*)\.mat", str(e["file"]))
        rows.append({"rat": rat, "file": str(e["file"]), "file_rat": m[2], "session": f"{m[1]}-{m[3]}{m[4]}",
                     **{k: float(e[k]) if np.size(e[k]) else np.nan for k in ("valid", "hit", "bdir", "bfreq", "good")}})
    out["sessions"][rat] = rows
    if wanted:
        blob.seek(0)
        trials = sio.loadmat(blob, variable_names=["trials"], squeeze_me=True)["trials"]
        for row, e in zip(rows, trials):
            if row["session"] in wanted:
                out["trials"][rat, row["session"]] = {
                    "loc": np.array(list(e["task_all"])) == "d", "side_r": np.array(list(e["side_all"])) == "r",
                    **{k: np.asarray(e[k]) for k in ("choice_all", "gfreq_all", "gdir_all", "hits_all", "nta_all")},
                    "fine": np.stack([e[k] for k in ("vecr_all", "vecl_all", "vechi_all", "veclo_all")])}


def _paper_cell(blob):
    d = sio.loadmat(blob, variable_names=["behav", "brain_region", "rat_name"], squeeze_me=True)
    b = d["behav"][()]
    return {"rat": str(d["rat_name"]), "region": str(d["brain_region"]),
            "loc": np.array(list(b["task"])) == "d", "gdir": np.atleast_1d(b["gdir"]).astype(np.float32),
            "gfreq": np.atleast_1d(b["gfreq"]).astype(np.float32), "right": np.atleast_1d(b["choice"]).astype(bool),
            "tim": np.asarray(b["tim"], float)}


# ---------------------------------------------------------------- behavioural kernels

def smoothness_penalty(n_bins: int = N_BINS) -> np.ndarray:
    """P with theta' P theta the squared differences of neighbouring weights, per feature (costFunction.m)."""
    D = np.diff(np.eye(n_bins), axis=0)
    P = np.zeros((2 * n_bins + 1,) * 2)
    P[1:n_bins + 1, 1:n_bins + 1] = P[n_bins + 1:, n_bins + 1:] = D.T @ D
    return P


def ridge_penalty(n_bins: int = N_BINS) -> np.ndarray:
    """A plain ridge: squared weights, without the intercept."""
    return np.diag(np.r_[0.0, np.ones(2 * n_bins)])


def design(counts: np.ndarray) -> np.ndarray:
    """Intercept, 26 location and 26 frequency regressors: log ratios of counts, each plus epsilon."""
    c = counts.astype(np.float64) + EPS
    return np.concatenate([np.ones((c.shape[1], 1)), np.log(c[0] / c[1]), np.log(c[2] / c[3])], axis=1)


def fit_kernel(X, right, lam, P, start=None):
    th, ok = logit_newton(X, right.astype(float), P=lam * P, start=start, tol=1e-7)
    if not ok:
        raise RuntimeError("logistic regression did not converge")
    return th


def choose_lambda(X, right, P, rng, lambdas=LAMBDAS, folds=3):
    """The penalty weight with the lowest cross-validated log loss, and the loss of each."""
    fold = rng.permutation(len(right)) % folds
    loss = np.zeros(len(lambdas))
    for k in range(folds):
        tr, te = fold != k, fold == k
        th = None
        for i, lam in enumerate(lambdas):
            th = fit_kernel(X[tr], right[tr], lam, P, start=th)
            z = X[te] @ th
            loss[i] += (np.logaddexp(0, z) - right[te] * z).sum()
    return lambdas[int(np.argmin(loss))], loss / len(right)


def slope_index(diff: np.ndarray, first: int = 0) -> float:
    """Slope (per s) of the line through a differential kernel divided by its largest absolute value."""
    t = (np.arange(N_BINS) + 0.5)[first:] * BIN_S
    y = diff[first:]
    return float(np.polyfit(t, y / np.abs(y).max(), 1)[0])


def differential(th_loc, th_frq):
    """Differential kernels: location (LOC minus FRQ context) and frequency (FRQ minus LOC context)."""
    a, b = th_loc[1:], th_frq[1:]
    return a[:N_BINS] - b[:N_BINS], b[N_BINS:] - a[N_BINS:]


def rat_trials(sessions: list[dict], min_hit: float = MIN_HIT, min_index: float = MIN_INDEX) -> dict:
    """Counts, context and choice of a rat's valid trials, over the sessions that pass a selection, in time order."""
    q = [s for s in sessions if s["counts"] is not None and s["hit"] >= min_hit and s["index"] >= min_index]
    return {"counts": np.concatenate([s["counts"] for s in q], axis=1),
            "loc": np.concatenate([s["loc"][s["valid"]] for s in q]),
            "right": np.concatenate([s["right"][s["valid"]] for s in q])}


RIDGE_LAMBDAS = (0.1, 1.0, 10.0, 100.0, 1000.0)     # the plain-ridge reading; a standard grid that contains every optimum


def rat_kernels(args) -> dict:
    """Every kernel fit of one rat. `args`: its trials, whether to fit halves, and {penalty: fold seeds}.

    For each penalty form, "smooth" (squared differences of neighbouring weights, the claims file's main
    fit) and "ridge" (squared weights, the Methods' wording), returns the weights for each candidate
    weight on all trials ("all") and on the first and second half of each context's trials ("half0",
    "half1"), and per fold seed the candidate with the lowest cross-validated log loss, per context.
    """
    data, halves, seeds = args
    forms = {"smooth": (smoothness_penalty(), LAMBDAS), "ridge": (ridge_penalty(), RIDGE_LAMBDAS)}
    out = {form: {"theta": {}, "chosen": {}} for form in seeds}
    for c in (True, False):
        k = data["loc"] == c
        X, y = design(data["counts"][:, k]), data["right"][k]
        half = np.arange(len(y)) < round(len(y) / 2)
        parts = {"all": slice(None), "half0": half, "half1": ~half} if halves else {"all": slice(None)}
        for form, form_seeds in seeds.items():
            P, lambdas = forms[form]
            for part, sel in parts.items():
                for lam in lambdas:
                    out[form]["theta"][part, c, lam] = fit_kernel(X[sel], y[sel], lam, P)
            for s in form_seeds:
                out[form]["chosen"][s, c] = choose_lambda(X, y, P, np.random.default_rng(s + (0 if c else 1)), lambdas)[0]
    return out


# ---------------------------------------------------------------- the paper's neural kernels

def first_pc(M: np.ndarray) -> np.ndarray:
    """First principal component over columns, as MATLAB's pca(M) (columns centred)."""
    return np.linalg.svd(M - M.mean(0), full_matrices=False)[2][0]


def neural_slopes(paper: dict, rat: str) -> tuple[float, float]:
    """Neural slope indices (location, frequency) of one rat, as get_neural_slope.m."""
    k = paper["combined_kernels"]["data_all_trials"][()]
    ind = paper["rat_for_each_neuron"]["rat_numbers"] == int(rat[1:])
    centers = -1 + 0.02 * np.arange(151)
    choice = k["glm_choice"][:, ind].astype(float)
    choice = choice[np.abs(centers).argmin():np.abs(centers - 1.3).argmin() + 1]
    axis = first_pc(choice)
    if choice[-1] @ axis < 0:
        axis = -axis
    t = 0.01 + 0.02 * np.arange(33)
    out = []
    for rel, irr in (("glm_dd", "glm_df"), ("glm_ff", "glm_fd")):
        y = ((k[rel][:, ind].astype(float) - k[irr][:, ind].astype(float)) @ axis)[::-1]
        out.append(float(np.polyfit(t, y / np.abs(y).max(), 1)[0]))
    return tuple(out)


def context_axis_angles(paper: dict, rat: str) -> dict:
    """Angle (degrees) between the choice axes of the two contexts, as ExtDataFigure5ag.m."""
    d = paper["combined_kernels_per_context"]
    a = d["data_all_trials_loc"][()]["glm_choice"][50:].astype(float)
    b = d["data_all_trials_freq"][()]["glm_choice"][50:].astype(float)
    good = ~np.isnan(a.mean(0)) & ~np.isnan(b.mean(0))
    keep = good & (paper["rat_for_each_neuron"]["rat_numbers"] == int(rat[1:]))
    a, b = a[:, keep], b[:, keep]
    u, v = first_pc(a[:66]), first_pc(b[:66])
    full = np.degrees(np.arccos(np.clip(u @ v, -1, 1)))
    M = np.r_[a / np.linalg.norm(a, 2), b / np.linalg.norm(b, 2)]
    pcs = np.linalg.svd(M - M.mean(0), full_matrices=False)[2][:3]
    pu, pv = pcs @ u, pcs @ v
    red = np.degrees(np.arccos(np.clip(pu @ pv / np.linalg.norm(pu) / np.linalg.norm(pv), -1, 1)))
    return {"units": int(keep.sum()), "angle_3pc": min(red, 180 - red), "angle_full": min(full, 180 - full),
            "angle_full_unfolded": full}
