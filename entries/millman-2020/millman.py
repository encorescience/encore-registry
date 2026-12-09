"""Loading and measures for Millman et al. (2020), eLife 9:e55130, on dandiset 000039.

Every parameter says where it comes from:
- "criterion": the claims file (claims/millman-2020.yaml), which cites the paper or its code;
- "Methods" or "legend": a passage of the paper, taken by the author (protocol, author step 1.6);
- "code": AllenInstitute/Contrast_Analysis at commit 2994d41 (CODE_COMMIT), the paper's code;
- "assumption": a choice the paper leaves open, stated in the attempt record;
- "standard": a choice that cannot change a result.

The trial table of every file gives start_time and stop_time in imaging frames, though its
description says seconds (see the notebook, cell finding-epoch-times-in-frames). The paper's code
uses them as frame indices (contrast_utils.load_mean_sweep_events), and so does this module.
"""
from __future__ import annotations

import io
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile

DANDISET_ID = "000039"
DANDISET_VERSION = "0.230223.1216"
API = "https://api.dandiarchive.org/api"

# The paper's code, at the commit that holds targeted_manifest.csv and duplicate_rois.csv.
CODE_REPO = "AllenInstitute/Contrast_Analysis"
CODE_COMMIT = "2994d41e793a06b293a0e8fcecd6722ad2fd3585"

DIRECTIONS = np.arange(0, 360, 45)  # Methods, Visual stimulus: eight directions, 0 = front-to-back
CONTRASTS = np.array([0.05, 0.1, 0.2, 0.4, 0.6, 0.8])  # Methods, Visual stimulus
CRES = ["Vip-IRES-Cre", "Sst-IRES-Cre", "Cux2-CreERT2", "Rorb-IRES2-Cre", "Rbp4-Cre_KL100",
        "Ntsr1-Cre_GN220"]  # code, contrast_utils.dataset_params
SHORT = {"Vip-IRES-Cre": "Vip", "Sst-IRES-Cre": "Sst", "Cux2-CreERT2": "Cux2",
         "Rorb-IRES2-Cre": "Rorb", "Rbp4-Cre_KL100": "Rbp4", "Ntsr1-Cre_GN220": "Ntsr1"}
LINES = [SHORT[c] for c in CRES]
RUN_THRESHOLD = 1.0  # cm/s, Methods, Stimulus tuning conditioned on locomotion behavior
SIG_THRESH = 0.01  # Methods, Statistical test for responsiveness; criterion
PRE_FRAMES, STIM_FRAMES, POST_FRAMES = 30, 60, 30  # code, get_mean_condition_dff (1 s, 2 s, 1 s)


def code_file(name: str) -> bytes:
    """A file of the paper's code repository at CODE_COMMIT."""
    url = f"https://raw.githubusercontent.com/{CODE_REPO}/{CODE_COMMIT}/{name}"
    with urllib.request.urlopen(url) as r:
        return r.read()


def manifest() -> pd.DataFrame:
    """targeted_manifest.csv of the paper's code (one row per session after dropping repeats,
    as contrast_utils.get_analysis_QCd does)."""
    m = pd.read_csv(io.BytesIO(code_file("targeted_manifest.csv")))
    return m.drop(columns="Unnamed: 0")


def duplicate_rois() -> pd.DataFrame:
    """duplicate_rois.csv of the paper's code: ROIs of a session already imaged in an earlier one
    (Methods, Two-photon imaging: only the first session of each cell is analysed)."""
    d = pd.read_csv(io.BytesIO(code_file("duplicate_rois.csv")))
    d["session_ID"] = d["session_ID"].astype(int)
    d["cell_idx"] = d["cell_idx"].astype(int)
    return d


def assets() -> pd.DataFrame:
    """The assets of the pinned version, from the DANDI API."""
    import json
    rows, url = [], f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=200"
    while url:
        with urllib.request.urlopen(url) as r:
            page = json.load(r)
        rows += page["results"]
        url = page["next"]
    a = pd.DataFrame(rows)[["asset_id", "path", "size"]]
    a["session"] = a.path.str.extract(r"ses-(\d+)")[0].astype(int)
    a["subject"] = a.path.str.extract(r"sub-(\d+)")[0].astype(int)
    return a.sort_values("path").reset_index(drop=True)


def _url(asset_id: str) -> str:
    return f"{API}/assets/{asset_id}/download/"


def _text(v) -> str:
    return v.decode() if isinstance(v, bytes) else str(v)


def read_metadata(asset_id: str) -> dict:
    """Metadata and array shapes of one file, without reading its traces."""
    with h5py.File(remfile.File(_url(asset_id)), "r") as f:
        pm = "processing/brain_observatory_pipeline/"
        ep = f["intervals/epochs"]
        loc = _text(f["general/optophysiology/imaging_plane_1/location"][()])
        return dict(
            identifier=int(_text(f["identifier"][()])),
            session_id=int(_text(f["general/session_id"][()])),
            subject_id=int(_text(f["general/subject/subject_id"][()])),
            genotype=_text(f["general/subject/genotype"][()]),
            area=loc.split("area: ")[1].split(",")[0],
            depth=int(loc.split("depth: ")[1]),
            imaging_rate=float(f["general/optophysiology/imaging_plane_1/imaging_rate"][()]),
            n_rois=f[pm + "l0_events/true_false_events/data"].shape[1],
            n_frames=f[pm + "l0_events/true_false_events/data"].shape[0],
            n_trials=len(ep["start_time"]),
            cell_ids=f["units/cell_id"][:],
        )


def load_session(asset_id: str, with_dff: bool = False) -> dict:
    """One session reduced to what the analysis needs, read as a stream.

    Trial response: the mean of the L0 event magnitudes (l0_events/true_false_events, the series
    the code reads) over the trial's frames start_time to stop_time (criterion, shared method;
    code load_mean_sweep_events). Trial running speed: the mean over the same frames (Methods,
    Stimulus tuning conditioned on locomotion behavior; code load_mean_sweep_running).
    With with_dff, the dF/F of each trial from 30 frames before to 90 after the start (code
    get_mean_condition_dff)."""
    pm = "processing/brain_observatory_pipeline/"
    with h5py.File(remfile.File(_url(asset_id)), "r") as f:
        ep = f["intervals/epochs"]
        start = ep["start_time"][:].astype(int)
        stop = ep["stop_time"][:].astype(int)
        trials = pd.DataFrame({"start": start, "stop": stop, "contrast": ep["contrast"][:],
                               "direction": ep["direction"][:]})
        events = f[pm + "l0_events/true_false_events/data"][:]
        ts = f[pm + "l0_events/true_false_events/timestamps"][:]
        dff_ts = f[pm + "Fluorescence/DfOverF/timestamps"][:]
        run = f[pm + "RunningBehavior/running_speed/data"][:]
        run_ts = f[pm + "RunningBehavior/running_speed/timestamps"][:]
        cell_ids = f["units/cell_id"][:]
        dff_windows = None
        if with_dff:
            dff = f[pm + "Fluorescence/DfOverF/data"][:]
            offs = np.arange(-PRE_FRAMES, STIM_FRAMES + POST_FRAMES)
            dff_windows = dff[start[:, None] + offs[None, :]].transpose(0, 2, 1).astype(np.float32)
            del dff
    csum = np.vstack([np.zeros((1, events.shape[1])), np.cumsum(events, axis=0)])
    mse = (csum[stop] - csum[start]) / (stop - start)[:, None]
    rsum = np.concatenate([[0.0], np.nancumsum(run)])
    running = (rsum[stop] - rsum[start]) / (stop - start)
    return dict(trials=trials, mse=mse, running=running, cell_ids=cell_ids, n_frames=len(ts),
                same_clock=bool(np.array_equal(ts, dff_ts) and np.array_equal(ts, run_ts)),
                frame_interval=float(np.median(np.diff(ts))), t_first=float(ts[0]),
                t_last=float(ts[-1]), events_max=float(events.max()),
                events_min=float(events.min()), run_range=(float(np.nanmin(run)), float(np.nanmax(run))),
                run_nan=int(np.isnan(run).sum()),
                run_nan_trials=int(sum(np.isnan(run[a:b]).any() for a, b in zip(start, stop))),
                dff_windows=dff_windows,
                lag_profile=lag_profile(events, trials))


def lag_profile(events: np.ndarray, trials: pd.DataFrame, lags=range(-90, 121, 15)) -> dict:
    """Clock check: for windows of 60 frames shifted by each lag from the trial start, the mean over
    cells of the fraction of event variance explained by the 49 stimulus conditions (an F-like
    ratio, no shuffles). If the trial table shares the clock of the events, the ratio is largest
    for lags near 0 (calcium responses lag the stimulus by a few frames) and falls away beyond the
    2 s presentation. Standard check, it decides no claim."""
    cond = condition_index(trials)
    out = {}
    n = events.shape[0]
    csum = np.vstack([np.zeros((1, events.shape[1])), np.cumsum(events, axis=0)])
    for lag in lags:
        a = np.clip(trials.start.values + lag, 0, n - 60)
        x = (csum[a + 60] - csum[a]) / 60.0
        means = np.zeros((49, x.shape[1]))
        np.add.at(means, cond, x)
        cnt = np.bincount(cond, minlength=49)[:, None]
        means /= cnt
        between = (cnt * (means - x.mean(0)) ** 2).sum(0)
        total = ((x - x.mean(0)) ** 2).sum(0)
        out[lag] = float(np.nanmean(np.where(total > 0, between / total, np.nan)))
    return out


def condition_index(trials: pd.DataFrame) -> np.ndarray:
    """0 to 47 for direction index * 6 + contrast index, 48 for blank (NaN contrast)."""
    d = trials.direction.values
    c = trials.contrast.values
    idx = np.full(len(trials), 48)
    ok = ~np.isnan(c)
    di = np.searchsorted(DIRECTIONS, d[ok])
    ci = np.argmin(np.abs(c[ok, None] - CONTRASTS[None, :]), axis=1)
    idx[ok] = di * 6 + ci
    return idx


def load_all(sessions: pd.DataFrame, dff_lines=("Vip",), workers: int = 4) -> dict:
    """Load the sessions (rows with asset_id and line) in parallel; dF/F only for dff_lines."""
    def one(r):
        return r.session, load_session(r.asset_id, with_dff=r.line in dff_lines)
    with ThreadPoolExecutor(workers) as ex:
        return dict(ex.map(one, list(sessions.itertuples())))


# ---------------------------------------------------------------- condition responses

def condition_means(mse: np.ndarray, trials: pd.DataFrame, mask=None):
    """Mean trial response per (cell, direction, contrast), and the blank mean per cell.
    mask restricts the trials (for run states). Condition response as in the criterion's shared
    method (code compute_mean_condition_responses)."""
    cond = condition_index(trials)
    if mask is None:
        mask = np.ones(len(trials), bool)
    sums = np.zeros((49, mse.shape[1]))
    np.add.at(sums, cond[mask], mse[mask])
    cnt = np.bincount(cond[mask], minlength=49).astype(float)
    with np.errstate(invalid="ignore", divide="ignore"):
        means = sums / cnt[:, None]
    resp = means[:48].T.reshape(mse.shape[1], 8, 6)
    return resp, means[48], cnt


def peak_conditions(resp: np.ndarray, rng: np.random.Generator):
    """Peak direction and contrast index per cell; ties broken at random (criterion; code
    get_peak_conditions)."""
    pd_, pc_ = np.zeros(len(resp), int), np.zeros(len(resp), int)
    n_ties = 0
    for i, r in enumerate(resp):
        m = np.nanmax(r)
        where = np.argwhere(r == m)
        if len(where) > 1:
            n_ties += 1
            where = where[[rng.integers(len(where))]]
        pd_[i], pc_[i] = where[0]
    return pd_, pc_, n_ties


# ---------------------------------------------------------------- responsiveness (chi-square)

def _chi(means, grand, counts, reading):
    """Chi-square statistic per cell. reading 'methods': O_i the condition mean, E the grand mean
    per presentation (Methods, Statistical test for responsiveness). reading 'code': O_i the
    condition sum and E the trial count times the grand mean (code chisq_categorical.compute_chi).
    Terms with E = 0 count 0, as in the code."""
    if reading == "methods":
        o, e = means, np.broadcast_to(grand, means.shape)
    else:
        o, e = means * counts[..., None], counts[..., None] * grand
    with np.errstate(invalid="ignore", divide="ignore"):
        t = np.where(e > 0, (o - e) ** 2 / e, 0.0)
    return t.sum(axis=-2)


def chisq_pvalues(mse: np.ndarray, trials: pd.DataFrame, n_shuffles: int, reading: str,
                  rng: np.random.Generator, batch: int | None = None) -> np.ndarray:
    """p-value per cell: the fraction of shuffle statistics above the observed one, the shuffles
    drawn with replacement across all presentations (Methods; code compute_chi_shuffle, which uses
    the same resampled trials for every cell of a session, as done here). n_shuffles: 200,000 in
    the Methods, 1000 in the code (criterion O1)."""
    cond = condition_index(trials)
    order = np.argsort(cond, kind="stable")
    counts = np.bincount(cond, minlength=49).astype(float)
    bounds = np.concatenate([[0], np.cumsum(counts).astype(int)[:-1]])
    x = mse.astype(np.float64)
    T = len(x)
    if batch is None:  # about 30 million values per batch (a standard choice of no consequence)
        batch = int(np.clip(3e7 / (T * x.shape[1]), 50, 20000))

    def stat(xs):  # xs: (..., T, N) in condition-sorted order
        sums = np.add.reduceat(xs, bounds, axis=-2)
        means = sums / counts[:, None]
        grand = xs.mean(axis=-2, keepdims=True)
        return _chi(means, grand, counts, reading)

    observed = stat(x[order])
    exceed = np.zeros(x.shape[1])
    xf = x.astype(np.float32)
    done = 0
    while done < n_shuffles:
        b = min(batch, n_shuffles - done)
        idx = rng.integers(0, T, size=(b, T))
        exceed += (stat(xf[idx].astype(np.float64)) > observed).sum(axis=0)
        done += b
    return exceed / n_shuffles


# ---------------------------------------------------------------- blank-subtracted percentiles

def blank_subtracted_percentiles(mse: np.ndarray, trials: pd.DataFrame, n_shuffles: int,
                                 rng: np.random.Generator, batch: int = 5000) -> np.ndarray:
    """Percentile of each condition's mean blank-subtracted response within a bootstrapped null of
    such differences, drawn with replacement from all of the cell's trials (Methods, Response
    significance by stimulus condition; code compute_blank_subtracted_NLL, 200,000 draws, one null
    per trial count, the blank null shared). Returns (cells, 8, 6) percentiles, clipped to
    [1/n, 1 - 1/n] as the code's percentile_to_NLL does."""
    resp, blank, counts = condition_means(mse, trials)
    n_blank = int(counts[48])
    T, N = mse.shape
    x = mse.astype(np.float32)
    blank_null = np.empty((n_shuffles, N), np.float32)
    for s in range(0, n_shuffles, batch):
        b = min(batch, n_shuffles - s)
        blank_null[s:s + b] = x[rng.integers(0, T, size=(b, n_blank))].mean(axis=1)
    pct = np.zeros((N, 8, 6))
    cnt48 = counts[:48].reshape(8, 6).astype(int)
    actual = resp - blank[:, None, None]
    for m in np.unique(cnt48):
        null = np.empty((n_shuffles, N), np.float32)
        for s in range(0, n_shuffles, batch):
            b = min(batch, n_shuffles - s)
            null[s:s + b] = x[rng.integers(0, T, size=(b, m))].mean(axis=1) - blank_null[s:s + b]
        null.sort(axis=0)
        sel = cnt48 == m
        for c in range(N):
            vals = actual[c][sel]
            pct[c][sel] = np.searchsorted(null[:, c], vals, side="left") / n_shuffles
    return np.clip(pct, 1.0 / n_shuffles, 1.0 - 1.0 / n_shuffles)


# ---------------------------------------------------------------- tuning metrics

def gosi(resp: np.ndarray, peak_con: np.ndarray, factor: float) -> np.ndarray:
    """Global orientation selectivity at each cell's peak contrast, |sum R e^{i f theta}| / sum R.
    factor 2 is the code's calc_OSI; factor 1 the flattened Methods formula (criterion O3)."""
    th = np.deg2rad(DIRECTIONS) * factor
    r = resp[np.arange(len(resp)), :, peak_con]
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.abs((r * np.exp(1j * th)).sum(1)) / r.sum(1)


def dsi(resp: np.ndarray, peak_dir: np.ndarray, peak_con: np.ndarray) -> np.ndarray:
    """(R_pref - R_null) / (R_pref + R_null) at the peak contrast (Methods; code calc_DSI)."""
    i = np.arange(len(resp))
    pref = resp[i, peak_dir, peak_con]
    null = resp[i, (peak_dir + 4) % 8, peak_con]
    with np.errstate(invalid="ignore", divide="ignore"):
        return (pref - null) / (pref + null)


def pref_direction_fractions(resp: np.ndarray) -> np.ndarray:
    """(8, 6) fraction of cells preferring each direction at each contrast, a tie split equally
    across the tied directions (criterion; code calc_pref_direction_dist_by_contrast)."""
    out = np.zeros((8, 6))
    for c in range(6):
        r = resp[:, :, c]
        is_max = r == r.max(axis=1, keepdims=True)
        out[:, c] = (is_max / is_max.sum(axis=1, keepdims=True)).sum(axis=0)
    return out / out.sum(axis=0, keepdims=True)


def vector_sum(fractions: np.ndarray):
    """Length and direction (degrees, -180 to 180) of the vector sum of direction fractions
    (Methods, Bias in population direction preference). The direction uses arctan2, where the
    code's calc_vector_sum uses arctan, which cannot tell opposite directions apart; this changes
    no length."""
    th = np.deg2rad(DIRECTIONS)
    x, y = (fractions * np.cos(th)).sum(), (fractions * np.sin(th)).sum()
    return float(np.hypot(x, y)), float(np.rad2deg(np.arctan2(y, x)))


def uniform_null_bound(n_cells: int, rng: np.random.Generator, corrected: bool = True) -> float:
    """Upper bound of the vector-sum length for n cells with directions uniform over the eight.
    corrected: code 2994d41 uniform_direction_vector_sum, one-tailed at family-wise alpha 0.05
    over six contrasts, int(100 / alpha) draws. Not corrected: the 95th percentile of 1000 draws
    (code c7ddda1). Criterion O4."""
    if corrected:
        alpha = 1.0 - 0.95 ** (1.0 / 6)
        n = int(100 / alpha)
        q = int(n * (1.0 - alpha))
    else:
        n, q = 1000, 950
    th = np.deg2rad(DIRECTIONS[rng.integers(0, 8, size=(n, n_cells))])
    mag = np.hypot(np.cos(th).mean(1), np.sin(th).mean(1))
    return float(np.sort(mag)[q])


def contrast_center_of_mass(resp: np.ndarray, peak_dir: np.ndarray) -> np.ndarray:
    """exp(sum R_c ln c / sum R_c) at the peak direction, contrast in percent (Methods, Contrast
    preference metric)."""
    r = resp[np.arange(len(resp)), peak_dir, :]
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.exp((r * np.log(100 * CONTRASTS)).sum(1) / r.sum(1))


# ---------------------------------------------------------------- contrast response model selection

def _sig(x, bias, slope=10.0):
    return 1.0 / (1.0 + np.exp(-slope * (x - bias)))


def _predict(model, p, logc):
    if model == "LP":
        return p[1] + p[2] * (1.0 - _sig(logc, np.log(p[0])))
    if model == "HP":
        return p[1] + p[2] * _sig(logc, np.log(p[0]))
    return p[2] + p[3] * _sig(logc, np.log(p[0])) * (1.0 - _sig(logc, np.log(p[0]) + p[1]))


def _bootstrap_loglik(contrast_of_trial, y, pred_by_contrast, used, rng, n_shuffles=1000):
    """Sum over contrasts of log(fraction of shuffled sums of squares above the observed one),
    the trials drawn with replacement from all of the cell's trials at this direction, clipped to
    [1/n, 1 - 1/n] (code bootstrap_likelihood and bootstrap_chi; Methods, 1000 shuffles)."""
    var = np.var(y)
    ll = 0.0
    for c, pred in zip(used, pred_by_contrast):
        sample = y[contrast_of_trial == c]
        sh = y[rng.integers(0, len(y), size=(len(sample), n_shuffles))]
        obs = np.sum((sample - pred) ** 2) / var
        shc = np.sum((sh - pred) ** 2, axis=0) / var
        p = np.mean(shc > obs)
        p = min(max(p, 1.0 / n_shuffles), 1.0 - 1.0 / n_shuffles)
        ll += np.log(p)
    return ll


def fit_contrast_models(y: np.ndarray, contrast_pct: np.ndarray, used: list, rngs: list):
    """AIC of the falling (LP), rising (HP) and band-pass (BP) sigmoids for one cell's trial
    responses at its peak direction, one dict per generator in rngs (the bootstrap likelihood is
    the only random part, so the fits are made once). Slope fixed at 10 on log contrast (Methods);
    bounds, starting values and the four starting c50 values as in code contrast_model_selection.py
    (select_over_initial_conditions, fit_LP/HP/BP with scipy least_squares); AIC = 2(k - ln L) with
    k = 3, 3, 4 and the bootstrapped likelihood (Methods; code); for each model the start with the
    lowest AIC is kept, as in the code."""
    from scipy.optimize import least_squares
    logc = np.log(contrast_pct)
    lo_h, hi_h = float(np.mean(y)), float(np.max(y))
    out = [dict() for _ in rngs]
    for model in ("LP", "HP", "BP"):
        if model == "BP":
            lb, ub = [8.0, np.log(2.0), 0.0, lo_h], [50.0, np.log(8.0), lo_h, hi_h]
            guess = [10.0, np.log(2.0), 0.0, (lo_h + hi_h) / 2]
        else:
            lb, ub = [8.0, 0.0, lo_h], [50.0, lo_h, hi_h]
            guess = [10.0, 0.0, (lo_h + hi_h) / 2]
        k = 4 if model == "BP" else 3
        preds = []
        for c50 in np.exp(np.linspace(np.log(8.0), np.log(50.0), 5))[1:]:
            g = list(guess)
            g[0] = c50
            res = least_squares(lambda p: _predict(model, p, logc) - y, g, bounds=(lb, ub))
            preds.append(_predict(model, res.x, np.log(np.array(used, float))))
        for o, rng in zip(out, rngs):
            o[model] = min(2.0 * (k - _bootstrap_loglik(contrast_pct, y, p, used, rng)) for p in preds)
    return out


def chisq_pvalues_two_stage(mse, trials, rng, n_full: int = 200_000, n_first: int = 10_000,
                            band=(0.004, 0.025)):
    """The Methods' 200,000-shuffle test, computed in two stages to save time: 10,000 shuffles for
    every cell, then 200,000 new shuffles for the cells whose first-stage p lies in band (more than
    five standard errors of a 10,000-shuffle p either side of 0.01 for cells outside it). A cell
    outside the band is decided as 200,000 shuffles would decide it, except with negligible
    probability. Returns p-values (200,000-shuffle values for the band cells)."""
    p = chisq_pvalues(mse, trials, n_first, "methods", rng)
    near = (p >= band[0]) & (p <= band[1])
    if near.any():
        p[near] = chisq_pvalues(mse[:, near], trials, n_full, "methods", rng)
    return p, int(near.sum())


# ---------------------------------------------------------------- hierarchical bootstrap

def resample_fraction(num_pass: int, total: int, n: int, rng) -> np.ndarray:
    """code resample_fraction: n resampled fractions of total cells, num_pass of which pass."""
    return (rng.integers(0, total, size=(total, n)) < num_pass).mean(axis=0)


def resample_sessions(shuffle_pass: np.ndarray, specimen_ids: np.ndarray, rng) -> np.ndarray:
    """code resample_sessions, as written: mice drawn with replacement for each session slot, a
    session of the drawn mouse, then one of that session's resampled fractions; the mean over slots.
    The code's loop runs over sessions and compares the session index with the drawn mouse index;
    this is reproduced as written."""
    n_sess, n = shuffle_pass.shape
    n_mice = len(np.unique(specimen_ids))
    mice = rng.integers(0, n_mice, size=(n_sess, n))
    chosen = np.zeros((n_sess, n))
    for i, sp in enumerate(specimen_ids):
        ms = np.argwhere(specimen_ids == sp)[:, 0]
        pick = ms[rng.integers(0, len(ms), size=(n_sess, n))] if len(ms) > 1 else np.full((n_sess, n), ms[0])
        chosen = np.where(mice == i, pick, chosen)
    shuf = rng.integers(0, n, size=(n_sess, n))
    return shuffle_pass[chosen.astype(int), shuf].mean(axis=0)


def pairwise_p(a: np.ndarray, b: np.ndarray) -> float:
    """code pairwise_diff: the smaller tail of the resampled difference."""
    p = float((a - b < 0).mean())
    return 1.0 - p if p > 0.5 else p


# ---------------------------------------------------------------- run state

def run_split(mse, trials, running, min_trials: int = 4):
    """Condition and blank means by run state (running >= 1 cm/s), NaN where a condition has fewer
    than four running or four stationary trials (Methods, Stimulus tuning conditioned on locomotion
    behavior; code condition_response_running). Returns run, stat (cells, 8, 6), run_blank,
    stat_blank (cells)."""
    is_run = running >= RUN_THRESHOLD
    r, rb, rc = condition_means(mse, trials, is_run)
    s, sb, sc = condition_means(mse, trials, ~is_run)
    ok = (rc[:48] >= min_trials) & (sc[:48] >= min_trials)
    ok = ok.reshape(8, 6)
    r = np.where(ok[None], r, np.nan)
    s = np.where(ok[None], s, np.nan)
    if rc[48] < min_trials or sc[48] < min_trials:
        rb = np.full_like(rb, np.nan)
        sb = np.full_like(sb, np.nan)
    return r, s, rb, sb


# ---------------------------------------------------------------- GLM

def glm_term_names(with_blank_run: bool) -> list:
    """Column names of the GLM design. The paper's 126 terms (Figure 4a legend; Methods, Generalized
    linear model) plus the constant; with_blank_run adds the code's blank-by-running term (code
    condition_vars, 128 columns with the constant)."""
    names = ["blank"] + [f"dir{d}" for d in DIRECTIONS] + [f"con{int(100*c)}" for c in CONTRASTS]
    names += [f"dir{d}xcon{int(100*c)}" for d in DIRECTIONS for c in CONTRASTS]
    if with_blank_run:
        names += ["blankxrun"]
    names += [f"dir{d}xrun" for d in DIRECTIONS] + [f"con{int(100*c)}xrun" for c in CONTRASTS]
    names += [f"dir{d}xcon{int(100*c)}xrun" for d in DIRECTIONS for c in CONTRASTS]
    return names + ["run", "const"]


def glm_row(direction, contrast, run: bool, with_blank_run: bool) -> np.ndarray:
    """One design row (code condition_vars; direction and contrast None for a blank)."""
    blank = contrast is None
    row = [blank] + [direction == d for d in DIRECTIONS] + [contrast == c for c in CONTRASTS]
    row += [direction == d and contrast == c for d in DIRECTIONS for c in CONTRASTS]
    if with_blank_run:
        row += [blank and run]
    row += [direction == d and run for d in DIRECTIONS] + [contrast == c and run for c in CONTRASTS]
    row += [direction == d and contrast == c and run for d in DIRECTIONS for c in CONTRASTS]
    return np.array(row + [run, True], float)


def glm_condition_Xy(sessions: list, with_blank_run: bool, scale: float = 3000.0):
    """Code reading (construct_pooled_Xy): per run state and condition (blank first), the mean over
    responsive cells of each cell's condition mean in that run state (at least four trials, else
    missing), pooled over the sessions' cells, times 3000; conditions with no value are dropped.
    sessions: list of (mse of responsive cells, trials, running)."""
    rows, ys = [], []
    for run in (False, True):
        conds = [(None, None)] + [(d, c) for d in DIRECTIONS for c in CONTRASTS]
        for d, c in conds:
            vals = []
            for mse, trials, running in sessions:
                is_run = running >= RUN_THRESHOLD
                st = is_run if run else ~is_run
                if c is None:
                    sel = trials.contrast.isna().values & st
                else:
                    sel = (trials.direction.values == d) & np.isclose(trials.contrast.values, c) & st
                if sel.sum() >= 4:
                    vals.append(mse[sel].mean(axis=0))
                else:
                    vals.append(np.full(mse.shape[1], np.nan))
            v = np.concatenate(vals)
            rows.append(glm_row(d, c, run, with_blank_run))
            ys.append(np.nanmean(v) if np.isfinite(v).any() else np.nan)
    X, y = np.array(rows), np.array(ys) * scale
    ok = np.isfinite(y)
    return X[ok], y[ok]


def glm_trial_Xy(sessions: list, with_blank_run: bool, scale: float = 3000.0):
    """Methods reading: one row per trial, the response the mean over the session's responsive
    cells of the trial response, times 3000 as in the code (Methods, Generalized linear model: "the
    population response ... on each trial")."""
    Xs, ys = [], []
    for mse, trials, running in sessions:
        is_run = running >= RUN_THRESHOLD
        for i, t in enumerate(trials.itertuples()):
            c = None if np.isnan(t.contrast) else float(CONTRASTS[np.argmin(np.abs(CONTRASTS - t.contrast))])
            d = None if c is None else t.direction
            Xs.append(glm_row(d, c, bool(is_run[i]), with_blank_run))
        ys.append(mse.mean(axis=1))
    return np.array(Xs), np.concatenate(ys) * scale


def aggregate_rows(X: np.ndarray, y: np.ndarray):
    """Collapse identical design rows to their mean response and count. The Poisson log-likelihood
    of the rows, sum w (y eta - exp eta), is unchanged up to a constant, so a weighted fit on the
    collapsed rows gives the per-trial fit."""
    keys, inv = np.unique(X, axis=0, return_inverse=True)
    inv = inv.ravel()
    w = np.bincount(inv).astype(float)
    ym = np.bincount(inv, weights=y) / w
    return keys, ym, w


def poisson_lasso(X, y, lam, w=None, beta0=None, tol=1e-9, max_iter=200_000):
    """L1-penalised Poisson regression minimising
    -(1/n) sum_i w_i (y_i x_i.b - exp(x_i.b)) + lam * sum_j |b_j|, n = sum of w,
    the objective of statsmodels GLM.fit_regularized(method='elastic_net', L1_wt=1) that the
    paper's code uses (contrast_GLM.py; every column penalised, the constant too, as with a scalar
    alpha), solved to convergence by accelerated proximal gradient (FISTA with backtracking), a
    standard solver for this convex problem. Returns (coefficients, iterations)."""
    n_obs, p = X.shape
    w = np.ones(n_obs) if w is None else np.asarray(w, float)
    n = w.sum()

    def f(b):
        eta = X @ b
        return -(w * (y * eta - np.exp(np.clip(eta, -50, 50)))).sum() / n

    def grad(b):
        eta = X @ b
        return -(X.T @ (w * (y - np.exp(np.clip(eta, -50, 50))))) / n

    b = np.zeros(p) if beta0 is None else beta0.copy()
    z, t, L = b.copy(), 1.0, 1.0
    obj_old = f(b) + lam * np.abs(b).sum()
    for it in range(max_iter):
        g, fz = grad(z), f(z)
        while True:
            u = z - g / L
            nb = np.sign(u) * np.maximum(np.abs(u) - lam / L, 0.0)
            d = nb - z
            if f(nb) <= fz + g @ d + 0.5 * L * d @ d + 1e-15:
                break
            L *= 2.0
        t_new = 0.5 * (1 + np.sqrt(1 + 4 * t * t))
        z = nb + ((t - 1) / t_new) * (nb - b)
        obj = f(nb) + lam * np.abs(nb).sum()
        if obj > obj_old:  # restart the momentum when the objective rises
            z, t_new = nb.copy(), 1.0
        if np.max(np.abs(nb - b)) < tol and abs(obj_old - obj) < tol * 1e-3:
            b = nb
            break
        b, t, obj_old = nb, t_new, obj
        L *= 0.9
    return b, it
