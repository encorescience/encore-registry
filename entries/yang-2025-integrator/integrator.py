"""Loading and shared measures for dandiset 001610 (Yang, Inagaki and colleagues, Nature 2025).

Where each parameter comes from:

- VERSION: the only published version of the dandiset (the paper cites the dandiset without a
  version; Data availability, "ID 001610").
- Spike times in the files are per trial, in a window of about +/-7 s around a trial reference,
  with the trial of each spike in `trialsID`. They are aligned to the cue by subtracting the
  trial's `CueOnset`, as the paper's example reader does (CodesToPlotNWBfile/plotNWBdata.m,
  "algin to cue", github.com/inagaki-lab/Yang_et_al_2024 at 1d500d7). `FirstLick` is already
  relative to the cue (the same script plots it on the "Time from cue" axis; the notebook checks it
  against the reward flags).
- A unit's trials are those from the first to the last trial in which it fired, as in the same
  script (`first_trial:last_trial`).
- BIN = 50 ms: the bin of the paper's single-session analyses (Methods, Single-session analyses).
  Windows of 200 ms are built from four bins (the paper's 200-ms causal boxcar, Methods,
  Single-cell analyses); the paper smooths 1-ms PSTHs, a standard choice that changes only the
  resolution.
- Engaged trials: the files' `GoodTrials` column, read as the Methods' engagement rule
  (Behavioural analysis, paragraph 1), as the claims file states.
- PhotostimulationType codes: 0 control, 1 precue, 2 delay (0.6 s after the cue, 0.6 s), 3 a
  stimulation starting near the cue that the paper does not describe. The files do not define
  them; the paper's script names 0 and 2 (2 is "Delay silencing", onset 0.6 s, duration 0.6 s) and
  the notebook shows the timing of 1, 2 and 3 from the silencing of ALM activity (an assumption,
  stated in the record).
- Unit selection (Methods, Spike sorting and cell-type classification; claims file header): at
  least 75 trials; ALM putative pyramidal cells have spike width >= 0.5 ms and mean rate > 0.5 Hz;
  striatal units lie in "Caudoputamen", "Striatum" or "Fundus of striatum" with mean rate > 0.1 Hz.
  The mean rate is taken over the unit's cue trials, 3 s before to 4 s after the cue (the paper
  does not give the window; a standard choice, shown to change few units).
- Hierarchical bootstrap (Methods, Behavioural analysis, paragraph 2): mice, then sessions within
  mouse, then trials within session, each with replacement, 1,000 iterations; the CI is the 2.5 and
  97.5 percentiles (claims file, reading (a)).
"""
from __future__ import annotations

import zlib
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests

DANDISET = "001610"
VERSION = "0.251125.0504"
API = "https://api.dandiarchive.org/api"
BIN = 0.05
T0, T1 = -3.0, 4.0
EDGES = np.round(np.arange(T0, T1 + BIN / 2, BIN), 6)
NBIN = len(EDGES) - 1
CENTERS = EDGES[:-1] + BIN / 2
STRIATAL_ONTOLOGY = {"Caudoputamen", "Striatum", "Fundus of striatum"}
WARP_WINDOWS = np.arange(0, 1.0001, 0.2)  # five 200-ms windows after the cue (Methods, Single-cell analyses)


SEED_OFFSET = 0  # 0 in the main notebook; 1000 to 4000 in the seed notebooks (protocol, step 3)


def seed(paper_claim: str, extra: int = 0) -> int:
    """Seed of a claim's generator, zlib.crc32(b"<paper key>/<claim id>") (protocol, step 3), plus
    `extra` for a claim's second or third generator, plus SEED_OFFSET."""
    return zlib.crc32(paper_claim.encode()) + extra + SEED_OFFSET


def list_assets() -> pd.DataFrame:
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    rows = requests.get(url, timeout=60).json()["results"]
    df = pd.DataFrame([{"path": r["path"], "asset_id": r["asset_id"], "size": r["size"]} for r in rows])
    df["subject"] = df.path.str.extract(r"sub-([A-Za-z0-9]+)/")[0]
    df["date"] = df.path.str.extract(r"ses-[A-Za-z0-9]+-(\d{8})")[0]
    df["area"] = np.where(df.path.str.endswith("Striatum.nwb"), "Striatum", "ALM")
    df["neuropixels"] = df.path.str.contains("NP")
    return df.sort_values("path").reset_index(drop=True)


def open_asset(asset_id: str) -> h5py.File:
    return h5py.File(remfile.File(f"{API}/assets/{asset_id}/download/"), "r")


def _s(x):
    return x.decode() if isinstance(x, bytes) else str(x)


def read_trials(h: h5py.File) -> pd.DataFrame:
    g = h["intervals/trials"]
    t = pd.DataFrame({k: g[k][:] for k in g.keys()}).set_index("id")
    t["cue_trial"] = t.CueOnset.notna() & ~t.NoCue
    t["lick"] = t.FirstLick  # relative to the cue
    return t


def load_session(asset: pd.Series) -> dict:
    """Trial table, unit table, and per-trial binned spike counts aligned to the cue.

    counts: uint8 array (cue trials x units x NBIN), 50-ms bins from -3 to 4 s around the cue.
    present: bool (cue trials x units), trial within the unit's trial range.
    warp: float32 (cue trials x units x 2 x 5), spike counts in the five 200-ms windows after the
    cue, original [.., 0, :] and with spike times after the cue divided by the trial's lick time
    (target 1 s; Methods, Single-cell analyses) [.., 1, :]; NaN for trials without a lick.
    """
    for attempt in range(4):
        try:
            h = open_asset(asset.asset_id)
            trials = read_trials(h)
            e = h["general/extracellular_ephys/electrodes"]
            units = pd.DataFrame({
                "cell_type": [_s(x) for x in e["cell_type"][:]],
                "ontology": [_s(x) for x in e["ontology"][:]],
                "spike_width": e["spike_width"][:],
                "unit_name": e["unit_name"][:],
            })
            g = h["general"]
            meta = {
                "experiment": _s(g["experiment_description"][()]),
                "strain": _s(g["subject/strain"][()]),
                "sex": _s(g["subject/sex"][()]),
            }
            st = h["units/spike_times"][:]
            tid = h["units/trialsID"][:].astype(np.int64)
            idx = h["units/spike_times_index"][:].astype(np.int64)
            break
        except Exception:
            if attempt == 3:
                raise
    nunit = len(idx)
    unit = np.repeat(np.arange(nunit), np.diff(np.r_[0, idx]))
    cue_ids = trials.index[trials.cue_trial].values
    pos = pd.Series(np.arange(len(cue_ids)), index=cue_ids)
    cue = trials.CueOnset.reindex(tid).values
    rel = st - cue
    tpos = pos.reindex(tid).values
    ok = ~np.isnan(tpos) & (rel >= T0) & (rel < T1)
    b = np.floor((rel[ok] - T0) / BIN).astype(np.int64)
    flat = (tpos[ok].astype(np.int64) * nunit + unit[ok]) * NBIN + b
    counts = np.bincount(flat, minlength=len(cue_ids) * nunit * NBIN)
    counts = np.minimum(counts, 255).astype(np.uint8).reshape(len(cue_ids), nunit, NBIN)
    # warped and original counts in five 200-ms windows after the cue
    lick = trials.lick.reindex(tid).values
    ok2 = ~np.isnan(tpos) & (rel >= 0)
    warp = np.full((len(cue_ids), nunit, 2, 5), np.nan, np.float32)
    for k, tt in enumerate([rel, rel / lick]):
        m = ok2 & (tt < 1.0)
        w = np.floor(tt[m] / 0.2).astype(np.int64)
        f = (tpos[m].astype(np.int64) * nunit + unit[m]) * 5 + w
        c = np.bincount(f, minlength=len(cue_ids) * nunit * 5).reshape(len(cue_ids), nunit, 5)
        warp[:, :, k, :] = c
    has_lick = trials.lick.reindex(cue_ids).notna().values
    warp[~has_lick, :, 1, :] = np.nan
    # unit trial range
    first = np.array([tid[a:z].min() if z > a else -1 for a, z in zip(np.r_[0, idx[:-1]], idx)])
    last = np.array([tid[a:z].max() if z > a else -1 for a, z in zip(np.r_[0, idx[:-1]], idx)])
    present = (cue_ids[:, None] >= first[None, :]) & (cue_ids[:, None] <= last[None, :])
    units["first_trial"], units["last_trial"] = first, last
    units["n_trials"] = last - first + 1
    tot = counts.sum(axis=2).astype(float)
    units["rate"] = np.where(present.sum(0) > 0, (tot * present).sum(0) / np.maximum(present.sum(0), 1) / (T1 - T0), 0)
    units["area"] = asset.area
    if asset.area == "ALM":
        units["selected"] = (units.n_trials >= 75) & (units.spike_width >= 0.5) & (units.rate > 0.5)
    else:
        units["selected"] = (units.n_trials >= 75) & units.ontology.isin(STRIATAL_ONTOLOGY) & (units.rate > 0.1)
    return {"path": asset.path, "subject": asset.subject, "date": asset.date, "area": asset.area,
            "neuropixels": asset.neuropixels, "meta": meta, "trials": trials, "cue_ids": cue_ids,
            "units": units, "counts": counts, "present": present, "warp": warp}


def load_all(assets: pd.DataFrame, workers: int = 6) -> list[dict]:
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(load_session, [r for _, r in assets.iterrows()]))


def cue_trials(s: dict) -> pd.DataFrame:
    """The session's cue trials, in the order of `counts`."""
    return s["trials"].loc[s["cue_ids"]]


def hboot_index(groups: dict, rng: np.random.Generator):
    """One hierarchical-bootstrap draw. groups: {mouse: {session: n_trials}}.

    Returns a list of (session, trial index array) with repetition."""
    out = []
    mice = list(groups)
    for m in rng.choice(len(mice), len(mice)):
        sess = list(groups[mice[m]])
        for s in rng.choice(len(sess), len(sess)):
            n = groups[mice[m]][sess[s]]
            out.append((sess[s], rng.integers(0, n, n)))
    return out


def hboot_median_shift(data: dict, rng: np.random.Generator, n_iter: int = 1000, per_session: bool = False):
    """Hierarchical bootstrap of the change in median lick time (stim minus control).

    data: {mouse: {session: (control lick times, stim lick times)}}. Control and stim trials are
    resampled separately within each drawn session. per_session False pools the resampled trials
    (claims file reading (c), first); True averages per-session medians (second reading)."""
    mice = list(data)
    out = np.empty(n_iter)
    for i in range(n_iter):
        c_all, s_all, diffs = [], [], []
        for m in rng.choice(len(mice), len(mice)):
            sess = list(data[mice[m]])
            for k in rng.choice(len(sess), len(sess)):
                c, s = data[mice[m]][sess[k]]
                cc = c[rng.integers(0, len(c), len(c))]
                ss = s[rng.integers(0, len(s), len(s))]
                c_all.append(cc); s_all.append(ss)
                diffs.append(np.median(ss) - np.median(cc))
        out[i] = np.mean(diffs) if per_session else np.median(np.concatenate(s_all)) - np.median(np.concatenate(c_all))
    return out


def hboot_stat(data: dict, stat, rng: np.random.Generator, n_iter: int = 1000):
    """Hierarchical bootstrap of stat(list of resampled per-session tuples of arrays).

    data: {mouse: {session: tuple of arrays, each resampled independently}}."""
    mice = list(data)
    out = np.empty(n_iter)
    for i in range(n_iter):
        draws = []
        for m in rng.choice(len(mice), len(mice)):
            sess = list(data[mice[m]])
            for k in rng.choice(len(sess), len(sess)):
                draws.append(tuple(a[rng.integers(0, len(a), len(a))] for a in data[mice[m]][sess[k]]))
        out[i] = stat(draws)
    return out


def pvals(boot: np.ndarray, observed: float | None = None) -> dict:
    """p-values from a bootstrap distribution: one-sided fraction <= 0 and >= 0, and two-sided
    (twice the smaller fraction), claims file reading (b)."""
    lo, hi = np.mean(boot <= 0), np.mean(boot >= 0)
    return {"p_le0": lo, "p_ge0": hi, "p_two": min(1.0, 2 * min(lo, hi)),
            "ci": (np.percentile(boot, 2.5), np.percentile(boot, 97.5)), "mean": boot.mean()}


def window_rate(s: dict, t_start: float, t_end: float) -> np.ndarray:
    """Spike rate (cue trials x units) in [t_start, t_end) s from the cue, on the 50-ms grid."""
    a = int(round((t_start - T0) / BIN)); z = int(round((t_end - T0) / BIN))
    return s["counts"][:, :, a:z].sum(axis=2) / (t_end - t_start)


def boxcar200(x: np.ndarray, axis: int = -1) -> np.ndarray:
    """200-ms causal boxcar on 50-ms bins (rate in spikes/s from counts)."""
    c = np.cumsum(np.moveaxis(x, axis, -1).astype(float), axis=-1)
    out = c.copy()
    out[..., 4:] = c[..., 4:] - c[..., :-4]
    out = out / 0.2
    return np.moveaxis(out, -1, axis)
