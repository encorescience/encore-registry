"""Loading and measures for Wang et al. (2025) on DANDI:000363 (Mesoscale Activity Map Dataset).

Paper: Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), "Brain-wide
analysis reveals movement encoding structured across and within brain areas", Nature
Neuroscience, doi:10.1038/s41593-025-02114-x.

Every file is streamed from the archive (remfile + h5py); nothing is written to disk.

Where each parameter comes from:
- VERSION, 0.230822.0128: the version the paper cites (Data availability, "publicly available
  via the DANDI archive at https://doi.org/10.48324/dandi.000363/0.230822.0128").
- VIDEO_VERSION, 0.231012.2129: the newest published version, the only one with the raw video;
  used only to measure how long reading the video would take (no claim's result uses it).
- Trial exclusions (photoinhibition, free water, early licks, no response): Methods, Trial
  selection and cross-validation, "trials with photoinhibition, water administration regardless
  of the animals' choice (free water trials), early licks and trials where the animal ignores the
  lick-spouts. These were excluded from all analyses." Free water is read from both the
  `free_water` and the `auto_water` columns (assumption: the files' two columns for water given
  without a choice; neither has a description).
- Correct trials only and 20-fold stratified cross-validation for behavioural prediction:
  Methods, same section, "For analyses involving behavioral prediction (Figs. 6 and 7 ...) we
  selected only correct trials and used 20-fold stratified cross-validation."
- Epochs relative to the go cue, delay -1.2 to 0 s, with 150 ms trimmed at each edge
  (-1.05 to -0.15 s): claims file opening comment (code), and Methods, Epoch-averaged explained
  variance, "we excluded the first and last 150 ms of each epoch when taking the average".
- Five-frame feature window t-6.8, t-3.4, t, t+3.4, t+6.8 ms: Methods, Prediction of neural
  activity using embedding or markers. The video frames are at 300 Hz (3.33 ms), so the window
  is the frame at t and the two frames on each side.
- Five-sigma velocity outliers imputed from nearby frames: Methods, Videography and markers
  ("We identified outliers by a five-sigma threshold on velocity across frames and imputed
  outliers from nearby frames"). Imputation by linear interpolation is a standard choice.
- Decoder: L2 logistic regression (Newton's method on scikit-learn's objective, fit_logistic)
  with the penalty chosen by inner fivefold cross-validation on ROC AUC over C in 0.01, 0.1, 1,
  10, 100 (claims file, fig6a-choice-from-video reading (a); the grid is
  that of the paper's code, functions_for_r2.calculate_auc, cited in the claims file under
  edfig10-subtraction-consistent). Features standardized within each training fold (standard
  choice).
- Time bins for the delay-epoch decoding: every 30th frame (100 ms) from -1.05 to -0.15 s, ten
  bins. A deviation for run time: the paper decodes at every 3.4 ms bin.
"""

from __future__ import annotations

import json
import re
from functools import lru_cache

import h5py
import numpy as np
import remfile
import requests

DANDISET = "000363"
VERSION = "0.230822.0128"
VIDEO_VERSION = "0.231012.2129"
API = "https://api.dandiarchive.org/api"

ZENODO_DEPOSIT = "https://zenodo.org/records/16740783/files/MapVideoAnalysisProcessedData.zip?download=1"
ZENODO_DOI = "10.5281/zenodo.16740783"

FRAME_RATE = 300.0
DELAY = (-1.2, 0.0)
DELAY_TRIM = (-1.05, -0.15)
C_GRID = (0.01, 0.1, 1.0, 10.0, 100.0)


# ---------------------------------------------------------------- archive access
@lru_cache(maxsize=None)
def list_assets(version: str = VERSION) -> list[dict]:
    """All assets of a version: path, size, asset_id."""
    out, url = [], f"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=200"
    while url:
        d = requests.get(url, timeout=60).json()
        out += d["results"]
        url = d.get("next")
    return sorted(out, key=lambda a: a["path"])


def s3_url(asset_id: str) -> str:
    r = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60)
    return r.url


def open_nwb(asset: dict) -> h5py.File:
    """Stream one NWB file (h5py over remfile; nothing is downloaded to disk)."""
    return h5py.File(remfile.File(s3_url(asset["asset_id"])), "r")


def _s(x):
    return x.decode() if isinstance(x, bytes) else str(x)


# ---------------------------------------------------------------- session metadata
def session_meta(asset: dict) -> dict:
    """Metadata of one session, units table columns needed, trial table, tracking presence.

    Reads only small arrays (no spike times, no tracking samples)."""
    f = open_nwb(asset)
    m = {"path": asset["path"], "size": asset["size"]}
    m["subject_id"] = _s(f["general/subject/subject_id"][()])
    m["mouse"] = _s(f["general/subject/description"][()])
    m["identifier"] = _s(f["identifier"][()])
    m["start"] = _s(f["session_start_time"][()])
    # units
    u = f["units"]
    m["n_units"] = int(u["id"].shape[0])
    m["classification"] = [_s(x) for x in u["classification"][:]]
    m["unit_quality"] = [_s(x) for x in u["unit_quality"][:]]
    m["anno_name"] = [_s(x) for x in u["anno_name"][:]]
    m["rate"] = u["avg_firing_rate"][:].astype(float).tolist()
    # probe target of each unit, through its electrode
    el = f["general/extracellular_ephys/electrodes"]
    gname = [_s(x) for x in el["group_name"][:]]
    eidx = u["electrodes"][:]
    eind = u["electrodes_index"][:]
    first = np.concatenate([[0], eind[:-1]]).astype(int)
    loc = {}
    for g in set(gname):
        loc[g] = json.loads(_s(f["general/extracellular_ephys"][g].attrs["location"]))["brain_regions"]
    m["unit_group"] = [gname[int(eidx[i])] for i in first]
    m["unit_target"] = [loc[g] for g in m["unit_group"]]
    ex, ey, ez = el["x"][:], el["y"][:], el["z"][:]
    m["unit_ccf"] = [[float(ex[int(eidx[i])]), float(ey[int(eidx[i])]), float(ez[int(eidx[i])])] for i in first]
    # trials
    t = f["intervals/trials"]
    cols = ["start_time", "stop_time", "outcome", "early_lick", "trial_instruction", "photostim_onset",
            "free_water", "auto_water", "task", "trial"]
    m["trials"] = {c: [(_s(x) if t[c].dtype == object else x.item()) for x in t[c][:]] for c in cols}
    m["trial_desc"] = {c: _s(t[c].attrs.get("description", "")) for c in cols}
    # tracking
    bts = f["acquisition"].get("BehavioralTimeSeries")
    m["tracking"] = {}
    if bts is not None:
        for k in bts:
            ts = bts[k]["timestamps"]
            m["tracking"][k] = {"n": int(ts.shape[0]), "t0": float(ts[0]), "t1": float(ts[-1])}
    m["has_video"] = any(f["acquisition"][k].attrs.get("neurodata_type") in ("ImageSeries", b"ImageSeries")
                         for k in f["acquisition"])
    f.close()
    return m


def session_name(m: dict) -> str:
    """The authors' session name, mouse_MMDDYY (claims file, link-authors-deposit)."""
    mo = re.match(r"(\d{4})-(\d{2})-(\d{2})", m["start"])
    y, mth, d = mo.groups()
    return f"{m['mouse']}_{mth}{d}{y[2:]}"


def good_trials(tr: dict) -> np.ndarray:
    """Trials kept by the paper's exclusions (see module docstring)."""
    oc = np.array(tr["outcome"])
    ok = (oc != "ignore")
    ok &= np.array(tr["early_lick"]) != "early"
    ok &= np.array([p in ("N/A", "", "nan") for p in tr["photostim_onset"]])
    ok &= np.array(tr["free_water"]) == 0
    ok &= np.array(tr["auto_water"]) == 0
    return ok


# ---------------------------------------------------------------- events and markers
def go_cues(f: h5py.File, tr: dict) -> np.ndarray:
    """Go-cue time of each trial: the go_start event inside [start_time, stop_time)."""
    ev = f["acquisition/BehavioralEvents/go_start_times/timestamps"][:]
    st, sp = np.array(tr["start_time"]), np.array(tr["stop_time"])
    out = np.full(len(st), np.nan)
    j = np.searchsorted(ev, st)
    for i in range(len(st)):
        if j[i] < len(ev) and ev[j[i]] < sp[i]:
            out[i] = ev[j[i]]
    return out


def clean_marker(xy: np.ndarray, sigma: float = 5.0) -> np.ndarray:
    """Five-sigma velocity outliers set to NaN and linearly interpolated (Methods)."""
    xy = xy.astype(float).copy()
    for c in range(xy.shape[1]):
        v = np.diff(xy[:, c], prepend=xy[0, c])
        mu, sd = np.nanmean(v), np.nanstd(v)
        bad = np.abs(v - mu) > sigma * sd
        bad |= ~np.isfinite(xy[:, c])
        if bad.any() and (~bad).sum() > 2:
            idx = np.arange(len(xy))
            xy[bad, c] = np.interp(idx[bad], idx[~bad], xy[~bad, c])
    return xy


def marker_windows(f: h5py.File, name: str, go: np.ndarray, rel_times: np.ndarray, half: int = 2):
    """Marker x, y around each go cue.

    Returns an array (trials, len(rel_times), 2*half+1, 2): for each trial and each time bin, the
    x and y of the frame nearest to go + rel_time and of `half` frames on each side.
    Reads the timestamps and the samples of the trial windows only."""
    g = f[f"acquisition/BehavioralTimeSeries/Camera0_side_{name}Tracking"]
    ts = g["timestamps"][:]
    lo_t, hi_t = rel_times.min() - 0.05, rel_times.max() + 0.05
    out = np.full((len(go), len(rel_times), 2 * half + 1, 2), np.nan)
    data = g["data"]
    for i, t in enumerate(go):
        if not np.isfinite(t):
            continue
        a, b = np.searchsorted(ts, [t + lo_t, t + hi_t])
        if b - a < 10:
            continue
        seg = clean_marker(data[a:b, :2])
        tt = ts[a:b]
        k = np.searchsorted(tt, t + rel_times)
        k = np.clip(k, half, len(tt) - half - 1)
        for o in range(-half, half + 1):
            out[i, :, o + half, :] = seg[k + o]
    return out


# ---------------------------------------------------------------- decoding
def fit_logistic(X: np.ndarray, y: np.ndarray, C: float, n_iter: int = 25) -> np.ndarray:
    """L2 logistic regression by Newton's method, the objective of scikit-learn's
    LogisticRegression: C * sum(log-loss) + 0.5 * |w|^2, intercept not penalized.
    Returns [w..., b]. Checked against scikit-learn in the notebook's data-check section."""
    n, p = X.shape
    Z = np.hstack([X, np.ones((n, 1))])
    beta = np.zeros(p + 1)
    R = np.eye(p + 1) / C
    R[p, p] = 0.0
    for _ in range(n_iter):
        eta = Z @ beta
        mu = 1.0 / (1.0 + np.exp(-eta))
        g = Z.T @ (mu - y) + R @ beta
        H = (Z * (mu * (1 - mu))[:, None]).T @ Z + R + 1e-9 * np.eye(p + 1)
        step = np.linalg.solve(H, g)
        beta -= step
        if np.max(np.abs(step)) < 1e-8:
            break
    return beta


def _auc(y: np.ndarray, s: np.ndarray) -> float:
    from scipy.stats import rankdata
    r = rankdata(s)
    n1 = y.sum()
    n0 = len(y) - n1
    return float((r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def _standardize(Xtr, Xte):
    mu, sd = Xtr.mean(0), Xtr.std(0)
    sd[sd == 0] = 1.0
    return (Xtr - mu) / sd, (Xte - mu) / sd


def fit_logistic_cv(X: np.ndarray, y: np.ndarray, seed: int, inner: int = 5) -> np.ndarray:
    """C chosen from C_GRID by inner stratified fivefold CV on ROC AUC, then refit on all of X."""
    from sklearn.model_selection import StratifiedKFold

    skf = StratifiedKFold(n_splits=inner, shuffle=True, random_state=seed)
    score = np.zeros(len(C_GRID))
    for tr, te in skf.split(X, y):
        for j, C in enumerate(C_GRID):
            b = fit_logistic(X[tr], y[tr], C)
            score[j] += _auc(y[te], X[te] @ b[:-1] + b[-1])
    return fit_logistic(X, y, C_GRID[int(np.argmax(score))])


def decode_auc(X: np.ndarray, y: np.ndarray, seed: int, n_folds: int = 20) -> tuple[float, float]:
    """Choice decoding AUC at one time bin.

    X: trials x features; y: 0/1 lick direction. 20-fold stratified CV (Methods); inside each
    training fold, features standardized on the training trials and L2 logistic regression with
    C chosen by fivefold CV over C_GRID. Returns (AUC of the pooled out-of-fold predictions, mean
    of the per-fold AUCs)."""
    from sklearn.model_selection import StratifiedKFold

    skf = StratifiedKFold(n_splits=n_folds, shuffle=True, random_state=seed)
    pred = np.full(len(y), np.nan)
    fold_auc = []
    for tr, te in skf.split(X, y):
        Xtr, Xte = _standardize(X[tr], X[te])
        b = fit_logistic_cv(Xtr, y[tr], seed)
        p = Xte @ b[:-1] + b[-1]
        pred[te] = p
        if len(np.unique(y[te])) == 2:
            fold_auc.append(_auc(y[te], p))
    return _auc(y, pred), float(np.mean(fold_auc))


def calinski_null(F: np.ndarray, labels: np.ndarray, rng: np.random.Generator, n: int = 1000):
    """Calinski-Harabasz score of the mouse labels, and a null from n random reassignments of
    the labels (Methods, Calinski-Harabasz clustering score). p is the fraction of null scores at
    or above the observed one (claims file)."""
    from sklearn.metrics import calinski_harabasz_score

    obs = calinski_harabasz_score(F, labels)
    null = np.array([calinski_harabasz_score(F, rng.permutation(labels)) for _ in range(n)])
    return float(obs), null, float(np.mean(null >= obs))


# ---------------------------------------------------------------- per-session work for fig6e
DELAY_BINS = np.round(np.arange(DELAY_TRIM[0], DELAY_TRIM[1] + 1e-9, 0.1), 3)


def tongue_clock(f: h5py.File, go: np.ndarray) -> dict:
    """Clock check: mean tongue likelihood in 0 to 0.5 s after the go cue against -0.5 to 0 s,
    with the true go cues and with go cues shifted 1 s earlier (inside the delay epoch, where
    licking is not allowed). Also the median frame interval of the tracking."""
    g = f["acquisition/BehavioralTimeSeries/Camera0_side_TongueTracking"]
    ts = g["timestamps"][:]
    lik = g["data"]
    out = {"frame_dt_ms": float(np.median(np.diff(ts[:5000])) * 1000)}
    for name, shift in (("true", 0.0), ("shifted", -1.0)):
        pre, post = [], []
        for t in go[np.isfinite(go)] + shift:
            a, b, c = np.searchsorted(ts, [t - 0.5, t, t + 0.5])
            if c - a < 100:
                continue
            seg = lik[a:c, 2]
            pre.append(np.nanmean(seg[: b - a]))
            post.append(np.nanmean(seg[b - a:]))
        out[name] = (float(np.mean(pre)), float(np.mean(post)), len(pre))
    out["go_range"] = (float(np.nanmin(go)), float(np.nanmax(go)))
    out["track_range"] = (float(ts[0]), float(ts[-1]))
    return out


def session_marker_aucs(asset: dict, meta: dict, seeds: list[int]) -> dict:
    """Delay-epoch choice AUC from the jaw marker alone and the nose marker alone, for one session.

    Correct trials after the paper's exclusions; label is the instructed (= licked) direction.
    Readings of the claims file (fig6a-choice-from-video): (a) five-frame window, x and y of the
    marker (10 features); (b) the single frame at t (2 features). The session value is the mean
    over the ten delay bins of the per-bin AUC; both the pooled out-of-fold AUC and the mean of
    the per-fold AUCs are kept. One value per seed (the seed of the 20 outer folds and the inner
    folds)."""
    import warnings

    warnings.filterwarnings("ignore")
    f = open_nwb(asset)
    tr = meta["trials"]
    go = go_cues(f, tr)
    keep = good_trials(tr) & (np.array(tr["outcome"]) == "hit") & np.isfinite(go)
    y = (np.array(tr["trial_instruction"])[keep] == "right").astype(int)
    out = {"n_trials": int(keep.sum()), "n_right": int(y.sum()), "clock": tongue_clock(f, go[keep])}
    W = {nm: marker_windows(f, nm, go[keep], DELAY_BINS) for nm in ("Jaw", "Nose")}
    f.close()
    out["nan_frac"] = {nm: float(np.isnan(W[nm]).mean()) for nm in W}
    res = {}
    for nm, w in W.items():
        for reading in ("a", "b"):
            vals = []
            for s in seeds:
                per_bin = []
                for b in range(len(DELAY_BINS)):
                    X = w[:, b].reshape(len(y), -1) if reading == "a" else w[:, b, 2, :]
                    ok = np.all(np.isfinite(X), axis=1)
                    per_bin.append(decode_auc(X[ok], y[ok], seed=s % (2**32)))
                vals.append(np.mean(per_bin, axis=0).tolist())
            res[(nm, reading)] = vals  # seeds x (pooled, per-fold)
    out["auc"] = res
    return out
