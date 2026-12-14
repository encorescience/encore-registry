"""Loading and measures for Millman et al. (2020), eLife 9:e55130, on DANDI:000039.

Each NWB file of the dandiset is streamed from the archive's S3 store at the pinned version
(VERSION). Nothing is written to disk.

Where parameters come from:
- The trial response is the mean of the cell's L0 event series over the frames of the trial,
  from the epoch's start frame to its stop frame (claims file, shared method; paper, Results
  paragraph 2, "mean event magnitude per second"; code 2994d41 load_mean_sweep_events). The
  code reads `l0_events/true_false_events`, which holds the event magnitudes despite its name;
  `dff_events` holds a dense signal with negative values (see the notebook's finding cells).
- The epoch table's start_time and stop_time are frame indices into the imaging series, as the
  code uses them (load_mean_sweep_events takes int(Start) as a frame), although the table says
  seconds.
- Running trials: mean running speed over the trial frames >= 1 cm/s (Methods, Stimulus tuning
  conditioned on locomotion behavior).
- Responsiveness: the chi-square test of the Methods (Statistical test for responsiveness), with
  O the mean response per condition and E the grand mean per presentation, p against shuffles
  drawn with replacement across all presentations, p < 0.01; the code's variant sums responses
  per condition with E scaled to the trial count and uses 1000 shuffles (chisq_categorical.py).
  The Methods' 200,000 shuffles are run in two stages (a standard choice that cannot change the
  outcome beyond a negligible probability): 10,000 shuffles for every cell, then 200,000 for
  each cell whose 10,000-shuffle p is not clearly on one side of 0.01 (its 99.99% binomial
  interval contains 0.01). A cell with no event in any trial is given p = 1 (not responsive); the
  code's compute_chi gives it p = 0 (see chisq_pvalues).
- Duplicate ROIs: dropped as the code's duplicate_rois.csv flags them (Methods, Two-photon
  imaging: "only data from the first imaging session for each cell was analyzed").
- Suppression by contrast: code contrast_metrics.py test_SbC and compute_blank_subtracted_NLL
  (200,000 bootstrap draws); the legend's reading tests the mean over all directions at 80%.
- Preferred direction at a contrast with ties split equally (code
  calc_pref_direction_dist_by_contrast); null bound for the vector sum as in code 2994d41
  uniform_direction_vector_sum, and the c7ddda1 95th percentile as a variant.
- Model selection: code 2994d41 contrast_model_selection.py, ported as it is (slope 10, bounds,
  starting values, bootstrapped likelihood with 1000 shuffles per contrast, AIC with k = 3, 3, 4).
- Running split: code contrast_metrics.py condition_response_running (at least four running and
  four stationary trials per condition) and contrast_analysis.py plot_tuning_split_by_run_state
  (at least three responsive cells per session, three sessions per line).
"""

import json
import time
import urllib.request
import io

import h5py
import numpy as np
import pandas as pd
import remfile
from scipy.optimize import least_squares
from scipy.stats import beta

DANDISET = "000039"
VERSION = "0.230223.1216"
API = "https://api.dandiarchive.org/api"
S3 = "https://dandiarchive.s3.amazonaws.com/blobs"

CODE_COMMIT = "2994d41e793a06b293a0e8fcecd6722ad2fd3585"
CODE_RAW = f"https://raw.githubusercontent.com/AllenInstitute/Contrast_Analysis/{CODE_COMMIT}"

DIRECTIONS = np.arange(0, 360, 45)
CONTRASTS = np.array([0.05, 0.1, 0.2, 0.4, 0.6, 0.8])
LINES = ["Vip", "Sst", "Cux2", "Rorb", "Rbp4", "Ntsr1"]
CRE = {"Vip": "Vip-IRES-Cre", "Sst": "Sst-IRES-Cre", "Cux2": "Cux2-CreERT2",
       "Rorb": "Rorb-IRES2-Cre", "Rbp4": "Rbp4-Cre_KL100", "Ntsr1": "Ntsr1-Cre_GN220"}
PIPE = "processing/brain_observatory_pipeline/"
RUN_THRESHOLD = 1.0  # cm/s, Methods
SIG = 0.01  # Methods, chi-square p threshold
LAGS = (-90, -60, -30, 0, 15, 30, 60, 90)  # frames, for the clock check (a standard choice)


def _get(url, tries=8):
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception as e:  # the archive's API is sometimes unavailable for a while
            if i == tries - 1:
                raise
            time.sleep(15 * (i + 1))


def list_assets(version=VERSION):
    """Asset list of the pinned version, with each file's S3 address."""
    url = f"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=200"
    rows = []
    while url:
        d = json.loads(_get(url))
        rows += d["results"]
        url = d["next"]
    df = pd.DataFrame(rows)
    df["url"] = [f"{S3}/{b[:3]}/{b[3:6]}/{b}" for b in df["blob"]]
    return df[["path", "asset_id", "blob", "size", "url"]]


def code_table(name):
    """A CSV of the paper's code repository, at commit CODE_COMMIT."""
    return pd.read_csv(io.BytesIO(_get(f"{CODE_RAW}/{name}")))


def _str(f, key):
    v = f[key][()]
    return v.decode() if isinstance(v, bytes) else v


def read_metadata(url):
    """Session metadata and array shapes, without reading the data."""
    with h5py.File(remfile.File(url), "r") as f:
        loc = _str(f, "general/optophysiology/imaging_plane_1/location")
        area, depth = [s.split(":")[1].strip() for s in loc.split(",")]
        ev = f[PIPE + "l0_events/true_false_events/data"]
        return dict(session=int(_str(f, "general/session_id")),
                    experiment=int(_str(f, "identifier")),
                    subject=int(_str(f, "general/subject/subject_id")),
                    genotype=_str(f, "general/subject/genotype"),
                    description=_str(f, "general/subject/description"),
                    area=area, depth=int(depth), n_frames=ev.shape[0], n_cells=ev.shape[1],
                    n_trials=f["intervals/epochs/start_time"].shape[0])


def line_of(genotype):
    for k, v in CRE.items():
        if genotype.startswith(v):
            return k
    return None


def _trial_means(x, start, stop):
    """Mean of x (frames x cells, or frames) over each trial's frames [start, stop)."""
    c = np.concatenate([np.zeros((1,) + x.shape[1:]), np.nancumsum(x, axis=0)], axis=0)
    n = np.concatenate([[0], np.cumsum(np.isfinite(x if x.ndim == 1 else x[:, 0]))])
    return (c[stop] - c[start]) / np.maximum(n[stop] - n[start], 1).reshape((-1,) + (1,) * (x.ndim - 1))


def load_session(url, dff_window=False, duplicate=None):
    """Trial table, trial responses (trials x cells), trial running speed, cell ids.

    dff_window: also return dF/F from 30 frames before to 90 after each trial's onset (code
    2994d41 fluorescence_suppression). duplicate: boolean mask of the code's duplicate ROIs.
    """
    with h5py.File(remfile.File(url), "r") as f:
        ep = f["intervals/epochs"]
        trials = pd.DataFrame({"start": ep["start_time"][:], "stop": ep["stop_time"][:],
                               "contrast": ep["contrast"][:], "direction": ep["direction"][:]})
        trials["blank"] = trials["contrast"].isna()
        ev = f[PIPE + "l0_events/true_false_events/data"][:]
        run = f[PIPE + "RunningBehavior/running_speed/data"][:]
        ts = f[PIPE + "Fluorescence/DfOverF/timestamps"][:]
        cell_id = f["units/cell_id"][:]
        dff = f[PIPE + "Fluorescence/DfOverF/data"][:] if dff_window else None
    start = trials["start"].astype(int).values
    stop = trials["stop"].astype(int).values
    out = dict(trials=trials, cell_id=cell_id, n_frames=ev.shape[0], frame_rate=1 / np.median(np.diff(ts)))
    keep = np.ones(ev.shape[1], bool) if duplicate is None else ~np.asarray(duplicate, bool)
    ev = ev[:, keep]
    out["cell_id"] = cell_id[keep]
    out["n_duplicates"] = int((~keep).sum())
    out["mse"] = _trial_means(ev, start, stop)
    out["running"] = _trial_means(run, start, stop)
    out["run_nan_frac"] = float(np.isnan(run).mean())
    out["run_range"] = (float(np.nanmin(run)), float(np.nanmax(run)))
    out["event_range"] = (float(ev.min()), float(ev.max()), float((ev > 0).mean()))
    # the same response measured with the trial windows shifted in time (clock check)
    lagged = {}
    for lag in LAGS:
        s, e = start + lag, stop + lag
        ok = (s >= 0) & (e <= ev.shape[0])
        m = np.full((len(start), ev.shape[1]), np.nan)
        m[ok] = _trial_means(ev, s[ok], e[ok])
        lagged[lag] = m
    out["lagged"] = lagged
    if dff_window:
        dff = dff[:, keep]
        idx = start[:, None] + np.arange(-30, 90)[None, :]
        idx = np.clip(idx, 0, dff.shape[0] - 1)
        out["dff_sweeps"] = dff[idx]  # trials x 120 frames x cells
    return out


# --- condition responses -------------------------------------------------------------------


def condition_index(trials):
    """Condition of each trial: direction index * 6 + contrast index, 48 for blank."""
    d = np.searchsorted(DIRECTIONS, trials["direction"].fillna(0).values)
    c = np.searchsorted(np.round(CONTRASTS, 3), np.round(trials["contrast"].fillna(0.05).values, 3))
    k = d * 6 + c
    k[trials["blank"].values] = 48
    return k


def condition_responses(mse, trials):
    """Mean response per condition (cells x 8 x 6) and blank mean (cells)."""
    k = condition_index(trials)
    out = np.zeros((mse.shape[1], 49))
    for i in range(49):
        out[:, i] = mse[k == i].mean(axis=0)
    return out[:, :48].reshape(-1, 8, 6), out[:, 48]


def peak_conditions(cr, rng):
    """Peak direction and contrast index per cell; ties broken at random (code get_peak_conditions)."""
    pd_, pc = np.zeros(len(cr), int), np.zeros(len(cr), int)
    for n in range(len(cr)):
        w = np.argwhere(cr[n] == np.nanmax(cr[n]))
        j = 0 if len(w) == 1 else rng.integers(len(w))
        pd_[n], pc[n] = w[j]
    return pd_, pc


# --- responsiveness ------------------------------------------------------------------------


def _chi(sums, counts, grand, mean_form):
    if mean_form:  # Methods: O_i mean per condition, E grand mean per presentation
        O = sums / counts
        E = grand
    else:  # code: O_i sum per condition, E_i = count * grand mean
        O = sums
        E = counts * grand
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.nansum((E - O) ** 2 / E, axis=-1)


def chisq_pvalues(mse, trials, rng, n_shuffles=1000, mean_form=True, cells=None, batch=50):
    """p of the chi-square statistic against shuffles drawn with replacement across all trials."""
    k = condition_index(trials)
    T = len(k)
    onehot = np.zeros((T, 49), np.float32)
    onehot[np.arange(T), k] = 1
    counts = onehot.sum(0)
    X = mse if cells is None else mse[:, cells]
    X32 = X.astype(np.float32)
    obs = _chi((X32.T @ onehot), counts, X32.mean(0)[:, None], mean_form)
    exceed = np.zeros(X.shape[1])
    done = 0
    while done < n_shuffles:
        b = min(batch, n_shuffles - done)
        idx = rng.integers(T, size=(b, T))
        R = X32[idx]  # b x T x C
        sums = (R.transpose(0, 2, 1).reshape(-1, T) @ onehot).reshape(b, -1, 49)
        grand = R.mean(axis=1)[:, :, None]
        chi = _chi(sums, counts, grand, mean_form)
        exceed += (chi > obs[None, :]).sum(0)
        done += b
    p = exceed / n_shuffles
    # a cell with no event in any trial has an undefined statistic (0/0 in every condition); the
    # code's compute_chi sets it to 0, so every shuffle ties and p is 0. Such a cell shows no
    # response at all and is not counted as responsive (p = 1).
    p[~(X != 0).any(axis=0)] = 1.0
    return p


def chisq_methods(mse, trials, rng, first=10000, full=200000, conf=0.9999):
    """The Methods' test (mean form, 200,000 shuffles), run in two stages (see module docstring)."""
    p = chisq_pvalues(mse, trials, rng, n_shuffles=first, mean_form=True)
    e = np.round(p * first)
    a = (1 - conf) / 2
    lo = np.where(e > 0, beta.ppf(a, e, first - e + 1), 0.0)
    hi = np.where(e < first, beta.ppf(1 - a, e + 1, first - e), 1.0)
    ambiguous = np.where((lo <= SIG) & (hi >= SIG))[0]
    if len(ambiguous):
        p[ambiguous] = chisq_pvalues(mse, trials, rng, n_shuffles=full, mean_form=True,
                                     cells=ambiguous, batch=20)
    return p, len(ambiguous)


# --- suppression by contrast ---------------------------------------------------------------


def blank_subtracted_percentiles(mse, trials, rng, conditions, n_shuffles=200000, batch=4000):
    """Percentile of each condition's blank-subtracted mean within its bootstrapped null.

    The null draws, with replacement from all of the cell's trials, as many trials as the
    condition has and as many as the blank has, and takes the difference of their means (code
    compute_blank_subtracted_NLL). conditions: list of boolean trial masks. Returns cells x
    len(conditions) fractions of null values below the observed difference.
    """
    T, C = mse.shape
    blank = trials["blank"].values
    nb = int(blank.sum())
    X = mse.astype(np.float32)
    obs = np.stack([X[m].mean(0) - X[blank].mean(0) for m in conditions], axis=1)
    below = np.zeros((C, len(conditions)))
    sizes = [int(m.sum()) for m in conditions]
    done = 0
    while done < n_shuffles:
        b = min(batch, n_shuffles - done)
        bnull = X[rng.integers(T, size=(b, nb))].mean(1)  # b x C
        cache = {}
        for j, n in enumerate(sizes):
            if n not in cache:
                cache[n] = X[rng.integers(T, size=(b, n))].mean(1) - bnull
            below[:, j] += (cache[n] < obs[None, :, j]).sum(0)
        done += b
    return below / n_shuffles


# --- direction preference ------------------------------------------------------------------


def pref_direction_counts(cr_at_contrast):
    """Count of cells preferring each direction, ties split equally (code
    calc_pref_direction_dist_by_contrast)."""
    counts = np.zeros(8)
    for row in cr_at_contrast:
        w = np.where(row == row.max())[0]
        counts[w] += 1.0 / len(w)
    return counts


def vector_sum(counts):
    """Direction (degrees, -180 to 180) and length of the mean unit vector of preferred directions."""
    th = np.deg2rad(DIRECTIONS)
    n = counts.sum()
    x, y = (counts * np.cos(th)).sum() / n, (counts * np.sin(th)).sum() / n
    return np.rad2deg(np.arctan2(y, x)), np.hypot(x, y)


def null_bound(n_cells, rng, familywise=True):
    """Upper bound of the vector sum of n cells with directions uniform over the eight.

    familywise: code 2994d41 (one-tailed, per-contrast alpha 1 - 0.95^(1/6), int(100/alpha)
    draws). Otherwise code c7ddda1: the 95th percentile of 1000 draws.
    """
    if familywise:
        a = 1 - 0.95 ** (1 / 6)
        n = int(100 / a)
        ub = int(n * (1 - a))
    else:
        n, ub = 1000, 950
    d = np.deg2rad(DIRECTIONS[rng.integers(8, size=(n, n_cells))])
    m = np.hypot(np.cos(d).mean(1), np.sin(d).mean(1))
    return np.sort(m)[ub]


def selectivity(cr, pdir, pcon):
    """gOSI (two readings) and DSI at each cell's peak contrast (Methods; code calc_OSI, calc_DSI)."""
    th = np.deg2rad(DIRECTIONS)
    R = cr[np.arange(len(cr)), :, pcon]  # cells x 8
    s = R.sum(1)
    with np.errstate(divide="ignore", invalid="ignore"):
        g2 = np.abs((R * np.exp(2j * th)).sum(1)) / s
        g1 = np.abs((R * np.exp(1j * th)).sum(1)) / s
        pref = R[np.arange(len(R)), pdir]
        null = R[np.arange(len(R)), (pdir + 4) % 8]
        dsi = (pref - null) / (pref + null)
    return g2, g1, dsi


# --- contrast response model selection (code contrast_model_selection.py) -------------------


def _sigmoid(x, bias, slope=10.0):
    return 1.0 / (1.0 + np.exp(-slope * (x - bias)))


def high_pass(lc, c50, base, height):
    return base + height * _sigmoid(lc, np.log(c50))


def low_pass(lc, c50, base, height):
    return base + height * (1.0 - _sigmoid(lc, np.log(c50)))


def band_pass(lc, rise_c50, bandwidth, base, height):
    return base + height * _sigmoid(lc, np.log(rise_c50)) * (1.0 - _sigmoid(lc, np.log(rise_c50) + bandwidth))


MODELS = {"LP": (low_pass, 3), "HP": (high_pass, 3), "BP": (band_pass, 4)}


def _bootstrap_loglik(contrasts_used, sweep_c, obs, pred, rng, n=1000):
    ll = 0.0
    pop_var = np.var(obs)
    for i, c in enumerate(contrasts_used):
        sample = obs[sweep_c == c]
        sh = obs[rng.integers(len(obs), size=(len(sample), n))]
        s_chi = np.sum((sample - pred[i]) ** 2) / pop_var
        h_chi = np.sum((sh - pred[i]) ** 2, axis=0) / pop_var
        p = np.mean(h_chi > s_chi)
        p = 1.0 / n if p == 0 else (1 - 1.0 / n if p == 1 else p)
        ll += np.log(p)
    return ll


def fit_contrast_models(resp, sweep_c, contrasts_used, rng):
    """AIC of the LP, HP and BP models for one cell (code select_over_initial_conditions)."""
    lo_h, hi_h = np.mean(resp), np.max(resp)
    if hi_h <= lo_h:
        return {m: np.nan for m in MODELS}
    scale = max(0.005, np.std(resp[int(len(resp) / 5):int(4 * len(resp) / 5)]))
    out = {}
    lc = np.log(sweep_c)
    for name, (fn, k) in MODELS.items():
        if name == "BP":
            guess = [10.0, np.log(2.0), 0.0, (lo_h + hi_h) / 2]
            bounds = ([8.0, np.log(2.0), 0.0, lo_h], [50.0, np.log(8.0), lo_h, hi_h])
        else:
            guess = [10.0, 0.0, (lo_h + hi_h) / 2]
            bounds = ([8.0, 0.0, lo_h], [50.0, lo_h, hi_h])
        best = np.inf
        for c50 in np.exp(np.linspace(np.log(8.0), np.log(50.0), 5))[1:]:
            guess[0] = c50
            res = least_squares(lambda p: fn(lc, *p) - resp, guess, bounds=bounds, loss="linear", f_scale=scale)
            pred = fn(np.log(np.asarray(contrasts_used, float)), *res.x)
            aic = 2.0 * (k - _bootstrap_loglik(contrasts_used, sweep_c, resp, pred, rng))
            best = min(best, aic)
        out[name] = best
    return out


# --- running split (code condition_response_running) --------------------------------------


def run_split(mse, trials, is_run, min_trials=4):
    """Condition and blank means in running and stationary trials; NaN where a condition has
    fewer than four trials of either state."""
    k = condition_index(trials)
    C = mse.shape[1]
    run = np.full((C, 49), np.nan)
    stat = np.full((C, 49), np.nan)
    for i in range(49):
        r, s = (k == i) & is_run, (k == i) & ~is_run
        if r.sum() >= min_trials and s.sum() >= min_trials:
            run[:, i] = mse[r].mean(0)
            stat[:, i] = mse[s].mean(0)
    return run[:, :48].reshape(C, 8, 6), stat[:, :48].reshape(C, 8, 6), run[:, 48], stat[:, 48]


# --- Poisson GLM with an L1 penalty --------------------------------------------------------


def poisson_l1(X, y, alpha, maxit=20000, tol=1e-6, w0=None):
    """Minimise mean(exp(Xw) - y Xw) + alpha * sum|w| (statsmodels' elastic_net objective with
    L1_wt=1 and a scalar alpha, every column penalised, as code contrast_GLM.py calls it) by
    accelerated proximal gradient with backtracking, stopping when a step changes the weights by
    less than tol relative to their norm (a standard choice). w0: warm start. A faster solver of
    the same objective; the notebook compares its selected terms with statsmodels' at the chosen
    penalty."""
    n, p = X.shape
    def f(w):
        eta = np.clip(X @ w, -50, 50)
        return np.mean(np.exp(eta) - y * eta)
    w = np.zeros(p) if w0 is None else w0.copy()
    z = w.copy()
    t, L = 1.0, 1.0
    for _ in range(maxit):
        eta = np.clip(X @ z, -50, 50)
        g = X.T @ (np.exp(eta) - y) / n
        fz = f(z)
        while True:
            u = z - g / L
            wn = np.sign(u) * np.maximum(np.abs(u) - alpha / L, 0)
            dlt = wn - z
            if f(wn) <= fz + g @ dlt + 0.5 * L * dlt @ dlt + 1e-12:
                break
            L *= 2
        tn = (1 + np.sqrt(1 + 4 * t * t)) / 2
        z = wn + ((t - 1) / tn) * (wn - w)
        if np.linalg.norm(wn - w) < tol * max(1.0, np.linalg.norm(w)):
            w = wn
            break
        w, t = wn, tn
        L *= 0.9
    return w


def poisson_l1_check(X, y, w, alpha):
    """Objective of poisson_l1 at w and its largest violation of the optimality (KKT) conditions:
    for a zero weight the gradient must lie within plus or minus alpha, for a non-zero weight it must
    equal -alpha times the weight's sign. 0 at the optimum."""
    eta = np.clip(X @ w, -50, 50)
    obj = np.mean(np.exp(eta) - y * eta) + alpha * np.abs(w).sum()
    g = X.T @ (np.exp(eta) - y) / len(y)
    viol = np.where(w == 0, np.maximum(np.abs(g) - alpha, 0), np.abs(g + alpha * np.sign(w)))
    return obj, viol.max()
