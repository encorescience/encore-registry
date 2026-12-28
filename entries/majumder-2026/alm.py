"""Loading and reusable measures for DANDI:001848 (Majumder et al. 2026).

Where parameters come from. "M1".."M13" and "O1".."O11" are the shared methods and open details
listed at the head of claims/majumder-2026.yaml, which cite the paper. Details taken from the paper
here, or chosen, are marked at the function that uses them:

- [paper]      a passage of the paper (Methods unless said otherwise)
- [code]       plotNWBdata.m or Two_attarctors_model.m, inagaki-lab/Majumder_et_al at b9a84be5
- [assumption] a choice the paper leaves open and that could change a result
- [standard]   a choice that cannot change a result

Time is in seconds from the cue. The files hold spikes per trial, -7 to 7 s around the trial start,
on a made-up clock with one trial every 20 s (stated in plotNWBdata.m); spike time minus start_time
minus CueOnset is the time from the cue, and FirstLick is already measured from the cue.
"""
import multiprocessing as mp
import os
import time
import zlib
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy import stats

DANDISET = "001848"
VERSION = "0.260705.1606"
API = "https://api.dandiarchive.org/api"
PAPER = "majumder-2026"
BINS = np.round(np.arange(0.15, 1.36, 0.15), 2)           # lick-time bin edges, M3
CENTERS = np.round((BINS[:-1] + BINS[1:]) / 2, 3)         # bin position in line fits, O11 (bin centre)
NOLICK = len(CENTERS)                                      # index of the no-lick trial type
SPLIT = {"PTupper_paAIP2": "PTupper", "PTlower_paAIP2": "PTlower", "IT_paAIP2": "IT",
         "WT during learning": "control", "WT fixed delay 0.75": "expert", "WT fixed delay 1": "expert",
         "WT fixed delay 1.5": "expert 1.5 s"}
WORKERS = 4


def seed(claim, k=0):
    """Seed k (0 = the claim's own, 1..4 = the four more) of a claim, as the protocol sets it."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + 1000 * k


def seeds(claim, extra=0):
    return [seed(claim, k) + extra for k in range(5)]


# ---------------------------------------------------------------- loading

def _get(url, **kw):
    for attempt in range(6):
        try:
            r = requests.get(url, timeout=60, **kw)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if attempt == 5:
                raise
            time.sleep(2 ** attempt)


def assets():
    url, out = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=200", []
    while url:
        page = _get(url).json()
        out += page["results"]
        url = page["next"]
    return sorted(out, key=lambda a: a["path"])


def open_nwb(asset):
    r = _get(f"{API}/assets/{asset['asset_id']}/download/", stream=True)
    url = r.url
    r.close()
    return h5py.File(remfile.File(url), "r")


def _text(x):
    x = x[()]
    if isinstance(x, np.ndarray):
        x = x.ravel()[0]
    return x.decode() if isinstance(x, bytes) else x


def load_session(asset, tries=4):
    """One file: metadata, trial table, unit table and, for the groups the paper analyses, the spikes
    from -1.05 s before the cue. Spikes of the 1.5 s expert files are not read (no claim uses them)."""
    for attempt in range(tries):
        try:
            return _load_session(asset)
        except OSError:
            if attempt == tries - 1:
                raise
            time.sleep(2 ** attempt)


def _load_session(asset):
    f = open_nwb(asset)
    g = f["general"]
    ogen = g["optogenetics/photostim"]
    s = dict(path=asset["path"], session=_text(g["session_id"]), animal=_text(g["subject/subject_id"]),
             strain=_text(g["subject/strain"]), sex=_text(g["subject/sex"]),
             group=SPLIT[_text(g["experiment_description"])], label=_text(g["experiment_description"]),
             stimulus=_text(g["stimulus"]), ogen=_text(ogen["description"]), wavelength=float(ogen["excitation_lambda"][()]),
             date=_text(f["session_start_time"])[:10], sections=[k for k in ("acquisition", "analysis", "processing",
             "stimulus/presentation") if k in f and len(f[k])])
    t = f["intervals/trials"]
    tr = {k: t[k][()] for k in t}
    s["trial_columns"] = list(tr)
    s["unit_columns"] = [k for k in f["units"]]
    e = f["general/extracellular_ephys/electrodes"]
    s["width"], s["cell_type"] = e["spike_width"][()], np.array([c.decode() for c in e["cell_type"][()]])
    s["n_units"] = len(s["width"])
    s["nocue"], s["nolick"] = tr["NoCue"].astype(bool), tr["NoLick"].astype(bool)
    s["stim"], s["good"] = tr["StimTrials"].astype(bool), tr["GoodTrials"] == 1
    s["fl"], s["delay"], s["cue_on"] = tr["FirstLick"], tr["DelayDuration"], tr["CueOnset"]
    s["rewarded"], s["actual"], s["start"] = tr["Rewarded"].astype(bool), tr["ActualTrialOnsetTime"], tr["start_time"]
    n = len(s["fl"])
    s["n_trials"] = n
    if s["group"] == "expert 1.5 s":
        return s
    u = f["units"]
    st, tid, index = u["spike_times"][()], u["trialsID"][()].astype(int) - 1, u["spike_times_index"][()].astype(int)
    unit = np.repeat(np.arange(s["n_units"]), np.diff(np.r_[0, index]))
    s["row"] = np.arange(s["n_units"])
    lo = np.full(s["n_units"], n)
    hi = np.full(s["n_units"], -1)
    ok = (s["good"] & ~np.isnan(s["cue_on"]))[tid]
    np.minimum.at(lo, unit[ok], tid[ok])
    np.maximum.at(hi, unit[ok], tid[ok])
    s["lo"], s["hi"] = lo, hi                               # first and last good trial with a spike [code], M3
    s["rate"] = np.bincount(unit, minlength=s["n_units"]) / (14.0 * np.maximum(hi - lo + 1, 1))
    s["fingerprint"] = [hash(np.round(st[a:a + 300], 4).tobytes()) for a in np.r_[0, index[:-1]]]
    s["span"] = (float((st - s["start"][tid]).min()), float((st - s["start"][tid]).max()))   # recorded window around the trial start
    rel = st - s["start"][tid] - s["cue_on"][tid]
    # Spikes are kept to 2.2 s after the cue (3.4 s without a cue) or to the first lick, whichever is later. The files
    # hold them to 7 s after the trial's start, so a lick after s["rec_end"] has no spikes before it.
    s["rec_end"] = 7.0 - s["cue_on"]
    end = np.fmax(np.where(s["nocue"], 3.4, 2.2), s["fl"] + 0.02)
    keep = (rel >= -1.05) & (rel < end[tid])
    s["u"], s["tr"], s["t"] = unit[keep].astype(np.uint8), tid[keep].astype(np.uint16), rel[keep].astype(np.float32)
    s["mua_raw"] = [np.histogram(rel[m[tid]], np.arange(-0.2, 0.301, 0.02))[0] / max(m.sum(), 1) / 0.02
                    for m in (~s["nocue"] & ~s["stim"], s["nocue"] & ~s["stim"], ~s["nocue"] & s["stim"])]
    return s


def load_all(workers=8):
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as pool:
        S = list(pool.map(load_session, assets(), chunksize=1))
    set_days(S)
    return S


def set_days(S):
    """Training day of each session, M2. A cue-association session keeps the delay at 0.1 s
    throughout; day 0 is the last of them and the later sessions are days 1, 2, ..."""
    by = {}
    for s in S:
        by.setdefault(s["animal"], []).append(s)
    for L in by.values():
        L.sort(key=lambda s: s["date"])
        cue_only = sum(np.nanmax(s["delay"]) < 0.11 for s in L)
        for i, s in enumerate(L):
            s["day"] = -9 if s["group"].startswith("expert") else i - cue_only + 1
            s["stage"] = ("expert" if s["group"] == "expert" else "expert 1.5 s" if s["group"] == "expert 1.5 s"
                          else {0: "day 0", 1: "days 1-2", 2: "days 1-2", 3: "day 3"}.get(s["day"], "other"))


# ---------------------------------------------------------------- features per cell and trial

def count(s, t0, t1):
    """Spikes per unit and trial with t0 <= t < t1; t0 and t1 are scalars or one value per trial."""
    a = t0 if np.isscalar(t0) else np.asarray(t0)[s["tr"]]
    b = t1 if np.isscalar(t1) else np.asarray(t1)[s["tr"]]
    m = (s["t"] >= a) & (s["t"] < b)
    n = s["n_units"] * s["n_trials"]
    return np.bincount(s["u"][m].astype(np.int64) * s["n_trials"] + s["tr"][m], minlength=n).reshape(s["n_units"], s["n_trials"])


def features(s):
    """Rates per unit and trial (spikes/s). M5: base1, task. M6: r02 (100 ms causal boxcar at 0.2 s,
    so 0.1 to 0.2 s), base05. M7: cue. Pre-lick rate 0 to 0.1 s before the lick, which is also the
    100 ms boxcar at the lick. A lick after the last recorded spike time has its task rate up to that time."""
    fl = np.where(np.isnan(s["fl"]), 0.0, s["fl"])
    end = np.maximum(np.fmin(fl, s["rec_end"]), 0.051)
    s["base1"] = count(s, -1.0, 0.0).astype(np.float32)
    s["base05"] = (count(s, -0.5, 0.0) / 0.5).astype(np.float32)
    s["cue"] = (count(s, 0.05, 0.2) / 0.15).astype(np.float32)
    s["r02"] = (count(s, 0.1, 0.2) / 0.1).astype(np.float32)
    s["task"] = (count(s, 0.05, end) / (end - 0.05)).astype(np.float32)
    s["pre"] = (count(s, fl - 0.1, fl) / 0.1).astype(np.float32)
    # Warped 0.1 to 0.2 s window of the time-scaled spikes, M-warp [paper, "To temporally warp"]
    k = np.maximum(fl - 0.1, 0.001) / 0.9                    # real seconds per warped second after 0.1 s
    s["w02"] = (count(s, 0.1, 0.1 + 0.1 * k) / 0.1).astype(np.float32)
    s["warp_k"] = k
    n = np.arange(s["n_trials"])
    inrange = (n >= s["lo"][:, None]) & (n <= s["hi"][:, None])
    # Light trials (StimTrials; only mouse ZY93 among the loaded files) are left out [assumption]
    s["valid"] = inrange & s["good"] & ~np.isnan(s["cue_on"]) & ~s["stim"]
    s["cuelick"] = ~s["nocue"] & ~np.isnan(s["fl"]) & ~s["nolick"]
    ty = np.full(s["n_trials"], -1)
    for b in range(len(CENTERS)):
        ty[s["cuelick"] & (s["fl"] >= BINS[b]) & (s["fl"] < BINS[b + 1])] = b
    ty[~s["nocue"] & s["nolick"]] = NOLICK
    s["type"] = ty
    s["trial01"] = n / max(s["n_trials"] - 1, 1)              # first to last trial scaled 0 to 1, M7
    return s


def cell_table(S):
    """One row per unit of the loaded sessions, in the order of S. pyr and fs by spike width, M1."""
    rows = []
    for i, s in enumerate(S):
        rows.append(pd.DataFrame(dict(s=i, u=np.arange(s["n_units"]), group=s["group"], stage=s["stage"], day=s["day"],
                    animal=s["animal"], session=s["session"], width=s["width"], rate=s["rate"],
                    n_valid=(s["valid"] & s["cuelick"]).sum(1))))
    c = pd.concat(rows, ignore_index=True)
    c["pyr"], c["fs"] = c.width > 0.5, c.width < 0.35
    return c


_S = None


def pmap(fn, args, S=None, workers=WORKERS):
    """Run fn(*a) for each a in args in forked workers that share the loaded sessions."""
    global _S
    if S is not None:
        _S = S
    args = list(args)
    if len(args) == 1:
        return [fn(*args[0])]
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as pool:
        return list(pool.map(_star, [(fn, a) for a in args]))


def _star(x):
    return x[0](*x[1])


# ---------------------------------------------------------------- task modulation, random trial draws

def signed_rank(d):
    """Two-sided signed-rank p per row (NaN = no trial), normal approximation with zeros dropped and
    the variance taken from the ranks, which corrects for ties. Also the sign (rank sum up or down)."""
    a = np.abs(d)
    a[np.isnan(d)] = np.inf
    r = stats.rankdata(a, axis=1)
    zero = (d == 0).sum(1, keepdims=True)
    r = np.where(np.isfinite(a) & (a > 0), r - zero, 0.0)
    w = np.where(d > 0, r, 0).sum(1)
    mean, sd = r.sum(1) / 2, np.sqrt((r ** 2).sum(1) / 4)
    z = np.where(sd > 0, (np.abs(w - mean) - 0.5) / np.where(sd > 0, sd, 1), 0)
    return 2 * stats.norm.sf(np.maximum(z, 0)), np.sign(w - mean)


def pick(rng, allowed, k):
    """k random columns per row among the allowed ones (fewer where there are fewer), as a mask."""
    key = np.where(allowed, rng.random(allowed.shape), np.inf)
    k = min(k, key.shape[1])
    idx = np.argpartition(key, k - 1, axis=1)[:, :k]
    out = np.zeros(allowed.shape, bool)
    np.put_along_axis(out, idx, True, axis=1)
    return out & allowed


def modulation(s, rng):
    """M5: 100 random cue trials with a lick, task against baseline. +1, -1 or 0 per unit."""
    sel = pick(rng, s["valid"] & s["cuelick"] & (s["fl"] > 0.051), 100)
    p, sign = signed_rank(np.where(sel, s["task"] - s["base1"], np.nan).astype(float))
    return np.where(p < 0.05, sign, 0)


FEATS = ("r02", "base05", "pre", "w02")


def _draw(seed_, nper):
    """M4 for one seed: per unit and trial type, the mean of each rate over 10 random trials
    (NaN where there are fewer than 10), and the M5 class. nper=None takes all trials, at least 30 [code]."""
    out, mod = [], []
    for i, s in enumerate(_S):
        rng = np.random.default_rng([seed_, i])
        mod.append(modulation(s, rng))
        x = np.full((s["n_units"], NOLICK + 1, len(FEATS) + 1), np.nan, np.float32)
        for b in range(NOLICK + 1):
            allowed = s["valid"] & (s["type"] == b)
            enough = allowed.sum(1) >= (nper or 30)
            if not enough.any():
                continue
            sel = pick(rng, allowed, nper) if nper else allowed
            n = np.maximum(sel.sum(1), 1)
            for j, k in enumerate(FEATS):
                x[enough, b, j] = ((s[k] * sel).sum(1) / n)[enough]
            # warped rate corrected for the time scale: spikes per real second
            x[enough, b, -1] = (((s["w02"] / s["warp_k"]) * sel).sum(1) / n)[enough]
        out.append(x)
    return np.concatenate(out), np.concatenate(mod)


def draws(S, seed_list, nper=10):
    return pmap(_draw, [(sd, nper) for sd in seed_list], S)


# ---------------------------------------------------------------- hierarchical bootstrap

def boot_weights(rng, animal, session, n=1000):
    """M8: how often each cell is drawn in each of n iterations, when animals, then sessions of each
    drawn animal, then cells of each drawn session are drawn with replacement. A multinomial count
    over c draws of an animal equals c separate draws, so the counts are made level by level."""
    animal, session = np.asarray(animal), np.asarray(session)
    W = np.zeros((n, len(animal)), np.float32)
    A = pd.unique(animal)
    ca = rng.multinomial(len(A), np.full(len(A), 1 / len(A)), size=n)
    for j, a in enumerate(A):
        ses = pd.unique(session[animal == a])
        cs = rng.multinomial(ca[:, j] * len(ses), np.full(len(ses), 1 / len(ses)))
        for q, x in enumerate(ses):
            idx = np.flatnonzero((animal == a) & (session == x))
            W[:, idx] = rng.multinomial(cs[:, q] * len(idx), np.full(len(idx), 1 / len(idx)))
    return W


def wmean(W, x):
    """Weighted mean of x (cells, or cells by columns) per iteration, leaving NaN cells out."""
    ok = np.isfinite(x)
    den = W @ ok.astype(np.float32)
    return (W @ np.where(ok, x, 0).astype(np.float32)) / np.where(den > 0, den, np.nan)


def wmad(W, x):
    """Median absolute deviation from the median per iteration."""
    def wmedian(v, w):
        o = np.argsort(v)
        c = np.cumsum(w[o])
        return v[o][np.searchsorted(c, c[-1] / 2)]
    out = np.empty(len(W))
    for i, w in enumerate(W):
        m = wmedian(x, w)
        out[i] = wmedian(np.abs(x - m), w)
    return out


def mad(x):
    return np.median(np.abs(x - np.median(x)))


def p_two(diff):
    """Two-sided bootstrap p: twice the smaller tail, at least 2/n (M8)."""
    d = diff[np.isfinite(diff)]
    return min(1.0, max(2 * min((d <= 0).mean(), (d >= 0).mean()), 2 / len(d)))


def ci(x, level=95):
    return np.nanpercentile(x, [(100 - level) / 2, 100 - (100 - level) / 2])


def line(y, x=CENTERS):
    """Least-squares slope and intercept over the last axis, leaving NaN out."""
    ok = np.isfinite(y)
    n = ok.sum(-1)
    y0 = np.where(ok, y, 0)
    sx, sy = (ok * x).sum(-1), y0.sum(-1)
    slope = (n * (y0 * x).sum(-1) - sx * sy) / (n * (ok * x * x).sum(-1) - sx ** 2)
    return slope, (sy - slope * sx) / n


def shown_bins(x):
    """Trial types present in more than two thirds of the cells (Fig. 3b-f legend)."""
    return np.isfinite(x).mean(0) > 2 / 3


# ---------------------------------------------------------------- regression, M7

def ols_cv(y, m, lt, tr, rng, folds=20):
    """Per unit: coefficients of y on lick time and trial number over the trials in mask m, and the
    one-sided p that dropping each regressor worsens the held-out RMSE over 20 random folds,
    paired across folds (O2 a) and two-sample (O2 b)."""
    U, T = m.shape
    X = np.stack([np.ones(T), lt, tr], 1)
    full = _fit(np.einsum("ut,ti,tj->uij", m, X, X), np.einsum("ut,ut,ti->ui", m, y, X))
    bias = (y * m).sum(1) / m.sum(1)                          # value at the mean of both regressors
    if rng is None:
        return dict(bias=bias, lick=full[:, 1], trial=full[:, 2])
    order = np.argsort(np.where(m, rng.random((U, T)), np.inf), axis=1)
    fold = np.empty((U, T), int)
    np.put_along_axis(fold, order, np.broadcast_to(np.arange(T) % folds, (U, T)).copy(), axis=1)
    fold[~m] = -1
    XX = np.einsum("ut,ti,tj->uij", m, X, X)
    Xy = np.einsum("ut,ut,ti->ui", m, y, X)
    rm = np.empty((3, U, folds))
    for k in range(folds):
        h = (fold == k)
        A = XX - np.einsum("ut,ti,tj->uij", h, X, X)
        b = Xy - np.einsum("ut,ut,ti->ui", h, y, X)
        for q, cols in enumerate(([0, 1, 2], [0, 2], [0, 1])):
            beta = _fit(A[:, cols][:, :, cols], b[:, cols])
            e = (y - beta @ X[:, cols].T) ** 2
            rm[q, :, k] = np.sqrt((e * h).sum(1) / np.maximum(h.sum(1), 1))
    out = dict(bias=bias, lick=full[:, 1], trial=full[:, 2])
    for q, name in ((1, "lick"), (2, "trial")):
        d = rm[q] - rm[0]
        out["p_" + name] = stats.t.sf(d.mean(1) / (d.std(1, ddof=1) / np.sqrt(folds)), folds - 1)
        v = (rm[q].var(1, ddof=1) + rm[0].var(1, ddof=1)) / folds
        out["p2_" + name] = stats.t.sf(d.mean(1) / np.sqrt(v), 2 * folds - 2)
    return out


def _fit(A, b):
    return np.linalg.solve(A + 1e-9 * np.eye(A.shape[-1]), b[..., None])[..., 0]


MIN_REG_TRIALS = 60   # [standard] three trials per fold; the cells dropped are counted in the notebook


def _regress(seed_, response, shuffle, cv):
    parts = []
    for i, s in enumerate(_S):
        rng = np.random.default_rng([seed_, i])
        m = s["valid"] & s["cuelick"] & (s["fl"] >= 0.1) & (s["fl"] <= 2.0)
        y = {"cue": s["cue"] - s["base1"], "baseline": s["base1"], "prelick": s["pre"] - s["base1"]}[response].astype(float)
        lt = np.where(np.isnan(s["fl"]), 0, s["fl"])
        ok = m.sum(1) >= MIN_REG_TRIALS
        res = {k: np.full(s["n_units"], np.nan) for k in ("bias", "lick", "trial", "cv") + (("p_lick", "p_trial", "p2_lick", "p2_trial") if cv else ())}
        if ok.any():
            yy, mm = y[ok], m[ok]
            if shuffle:                                       # trial order of the responses shuffled within the cell
                yy = yy.copy()
                for q in range(len(yy)):
                    idx = np.flatnonzero(mm[q])
                    yy[q, idx] = yy[q, rng.permutation(idx)]
            r = ols_cv(yy, mm.astype(float) if not cv else mm, lt, s["trial01"], rng if cv else None)
            for k, v in r.items():
                res[k][ok] = v
            mean = (yy * mm).sum(1) / mm.sum(1)
            sd = np.sqrt((((yy - mean[:, None]) * mm) ** 2).sum(1) / (mm.sum(1) - 1))
            res["cv"][ok] = sd / np.where(mean == 0, np.nan, mean)
        parts.append(pd.DataFrame(res))
    return pd.concat(parts, ignore_index=True)


def regressions(S, seed_list, response="cue", shuffle=False, cv=True):
    return pmap(_regress, [(sd, response, shuffle, cv) for sd in seed_list], S)


def _mod_only(seed_):
    return np.concatenate([modulation(s, np.random.default_rng([seed_, i])) for i, s in enumerate(_S)])


def modulations(S, seed_list):
    return pmap(_mod_only, [(sd,) for sd in seed_list], S)


def wasserstein_perm(rng, x, g, unit, n=2000):
    """M9: area between the CDFs of x in groups g (0/1) and its p when the group labels of the units
    (animals, or animal by stage sets) are permuted."""
    names = pd.unique(unit)
    lab = np.array([g[unit == a][0] for a in names])
    code = pd.Categorical(unit, categories=names).codes
    o = np.argsort(x)
    xs, cs = x[o], code[o]
    dx = np.diff(xs)
    M = np.zeros((len(xs), len(names)), np.float32)
    M[np.arange(len(xs)), cs] = 1
    C = np.cumsum(M, 0)[:-1]                                  # counts per unit up to each value
    size = M.sum(0)

    def dist(L):                                              # L: permutations by units, 0/1
        f1 = C @ L.T / (size @ L.T)
        f0 = C @ (1 - L).T / (size @ (1 - L).T)
        return (np.abs(f1 - f0) * dx[:, None]).sum(0)
    obs = dist(lab[None].astype(np.float32))[0]
    P = np.array([rng.permutation(lab) for _ in range(n)], np.float32)
    null = np.concatenate([dist(P[i:i + 200]) for i in range(0, n, 200)])
    return obs, max((null >= obs - 1e-9).mean(), 1 / n), null


# ---------------------------------------------------------------- PSTHs

STEP = 0.01   # [standard] 10 ms grid; the paper's example code uses 1 ms


def psth(s, sel, align, grid, box=0.1, warp=None):
    """Mean rate per unit at the grid times from the trials in sel (units by trials), with a causal
    boxcar. align is the time taken as 0 in each trial. warp='raw' or 'rate' scales the spike times
    after 0.1 s to a lick at 1 s [paper]; 'raw' counts spikes per scaled second, 'rate' per real second."""
    nb = int(round(box / STEP))
    lo = grid[0] - box
    n = len(grid) + nb - 1
    m = sel[s["u"], s["tr"]]
    u, tr, t = s["u"][m], s["tr"][m], s["t"][m].astype(float) - np.broadcast_to(align, s["n_trials"])[s["tr"][m]]
    w = None
    if warp:
        k = s["warp_k"][tr]
        late = t > 0.1
        t = np.where(late, 0.1 + (t - 0.1) / k, t)
        w = np.where(late, 1 / k, 1.0) if warp == "rate" else None
    b = np.floor((t - lo) / STEP + 1e-6).astype(int)
    ok = (b >= 0) & (b < n)
    h = np.bincount(u[ok].astype(np.int64) * n + b[ok], weights=None if w is None else w[ok], minlength=s["n_units"] * n).reshape(-1, n)
    c = np.cumsum(np.c_[np.zeros(len(h)), h], 1)
    return ((c[:, nb:] - c[:, :-nb]) / np.maximum(sel.sum(1), 1)[:, None] / box).astype(np.float32)


def grid(a, b):
    return np.round(np.arange(round((b - a) / STEP) + 1) * STEP + a, 3)


def _psth_all(i, seed_, bins, a, b, box, warp, align):
    s = _S[i]
    rng = np.random.default_rng([seed_, i])
    g = grid(a, b)
    out = np.full((s["n_units"], len(bins), len(g)), np.nan, np.float32)
    for j, q in enumerate(bins):
        allowed = s["valid"] & (s["type"] == q)
        ok = allowed.sum(1) >= 10
        if ok.any():
            al = np.where(np.isnan(s["fl"]), 0, s["fl"]) if align == "lick" else 0.0
            out[ok, j] = psth(s, pick(rng, allowed, 10), al, g, box, warp)[ok]
    return out


def psths(S, seed_, bins, a, b, box=0.1, warp=None, align="cue", which=None):
    """M4 PSTHs, units by lick bins by time, of the sessions in which (indices), concatenated."""
    which = range(len(S)) if which is None else which
    return np.concatenate(pmap(_psth_all, [(i, seed_, tuple(bins), a, b, box, warp, align) for i in which], S))


# ---------------------------------------------------------------- modes, M10 and M11

MBINS = (0, 1, 2, 3)                 # 0.15 to 0.75 s
MTYPES = MBINS + (NOLICK,)
CGRID = grid(-0.5, 0.75)             # from the cue
LGRID = grid(-0.6, 0.0)              # from the lick
MIN_TYPE = 10                        # least trials of every type, O6; the notebook raises it in one variant only


def mode_rules(s):
    """Per unit: MIN_TYPE trials of every type (O6); at least 20 cue trials with a lick left for the regression once 10 per
    lick bin are held out; at least one no-cue trial with a lick, for the lick state. The last two are the attempt's
    own [standard]; the notebook counts the cells they leave out. Also the usable uncued licks (units by trials)."""
    n = np.array([(s["valid"] & (s["type"] == q)).sum(1) for q in MTYPES])
    reg = s["valid"] & s["cuelick"] & (s["fl"] >= 0.1) & (s["fl"] <= 2.0)
    unc = s["valid"] & s["nocue"] & (s["fl"] > 0.0) & (s["fl"] < s["rec_end"])
    return (n >= MIN_TYPE).all(0), reg.sum(1) - 10 * len(MBINS) >= 20, unc.sum(1) >= 1, unc


def mode_session(s, rng):
    """One session: held-out PSTHs (10 random trials per type) and, from the other trials, the
    lick-time coefficient and the mean cue response of each cell. Cells need 10 trials of every type
    (O6) and enough others for the regression. The random order of trials is shared by the session's
    cells, so that they use the same trials except where a cell was lost early or found late."""
    U, T = s["n_units"], s["n_trials"]
    key = rng.random(T)
    held = np.zeros((len(MTYPES), U, T), bool)
    for j, q in enumerate(MTYPES):
        allowed = s["valid"] & (s["type"] == q)
        o = np.argsort(np.where(allowed, key, np.inf), axis=1)[:, :10]
        np.put_along_axis(held[j], o, True, axis=1)
        held[j] &= allowed
    train = s["valid"] & s["cuelick"] & (s["fl"] >= 0.1) & (s["fl"] <= 2.0) & ~held.any(0)
    r10, r20, r1, unc = mode_rules(s)
    ok = r10 & r20 & r1
    if not ok.any():
        return None
    lt = np.where(np.isnan(s["fl"]), 0, s["fl"])
    y = (s["cue"] - s["base1"]).astype(float)
    r = ols_cv(y[ok], train[ok].astype(float), lt, s["trial01"], None)
    cue = np.stack([psth(s, held[j], 0.0, CGRID)[ok] for j in range(len(MTYPES))], 1)
    lick = np.stack([psth(s, held[j], lt, LGRID)[ok] for j in range(len(MBINS))] + [psth(s, unc, lt, LGRID)[ok]], 1)
    base_unc = ((s["base05"] * unc).sum(1) / np.maximum(unc.sum(1), 1))[ok]
    base = np.stack([((s["base05"] * held[j]).sum(1) / 10)[ok] for j in range(len(MTYPES))] + [base_unc], 1)
    # Cued (0.60 to 0.75 s) and uncued licks at 0.5 s before the lick, from equal numbers of trials in each cell
    nm = np.minimum(unc.sum(1), 10)[:, None]
    rank = lambda a: np.where(a, np.argsort(np.argsort(np.where(a, key, np.inf), axis=1), axis=1), T)
    two = [rank(a) < nm for a in (held[3], unc)]
    match = np.stack([psth(s, a, lt, grid(-0.5, -0.5))[ok, 0] for a in two], 1)
    match_base = np.stack([((s["base05"] * a).sum(1) / np.maximum(a.sum(1), 1))[ok] for a in two], 1)
    return dict(u=np.flatnonzero(ok), beta=r["lick"], sr=r["bias"], cue=cue, lick=lick, base=base, n_unc=unc.sum(1)[ok],
                match=match, match_base=match_base)


def _modes(seed_, which):
    out = []
    for i in which:
        m = mode_session(_S[i], np.random.default_rng([seed_, i]))
        if m is not None:
            m["s"] = np.full(len(m["u"]), i)
            out.append(m)
    keys = out[0].keys()
    return {k: np.concatenate([m[k] for m in out]) for k in keys}


def modes(S, seed_list, which):
    return pmap(_modes, [(sd, tuple(which)) for sd in seed_list], S)


def projector(W, beta, sr):
    """Per iteration, a function that projects cells-by-x data on the predictive and invariant modes
    built from the drawn cells (Gram-Schmidt)."""
    bb, sb, ss = W @ beta ** 2, W @ (beta * sr), W @ sr ** 2
    nv = np.sqrt(np.maximum(ss - sb ** 2 / bb, 1e-12))

    def f(R):
        a = W @ (beta[:, None] * R)
        b = W @ (sr[:, None] * R)
        return a / np.sqrt(bb)[:, None], (b - (sb / bb)[:, None] * a) / nv[:, None]
    return f


def project(m, W, sessions=True):
    """Normalised projections (M10) per iteration. sessions=True: projected and scaled in each session,
    then averaged over the drawn sessions, as the Methods' normalisation paragraph says. False: all
    drawn cells pooled into one pseudo-population and scaled once (Fig. 4a legend, "pooled").
    Returns pred, inv: iterations by types by CGRID; pred_l, inv_l: iterations by bins (and uncued) by LGRID."""
    nC, nL = m["cue"].shape, m["lick"].shape
    i15 = np.argmin(np.abs(CGRID - 0.15))
    cue = (m["cue"] - m["base"][:, :len(MTYPES), None]).reshape(len(W[0]), -1).astype(np.float64)
    lb = np.c_[m["base"][:, :len(MBINS)], m["base"][:, -1]]
    lick = (m["lick"] - lb[:, :, None]).reshape(len(W[0]), -1).astype(np.float64)

    def one(idx):
        f = projector(W[:, idx].astype(np.float64), m["beta"][idx], m["sr"][idx])
        pc, vc = (x.reshape(-1, *nC[1:]) for x in f(cue[idx]))
        pl, vl = (x.reshape(-1, *nL[1:]) for x in f(lick[idx]))
        kp, kv = pl[:, 0, -1][:, None, None], vc[:, 0, i15][:, None, None]
        return pc / kp, vc / kv, pl / kp, vl / kv
    if not sessions:
        return one(np.arange(len(m["s"])))
    tot, den = None, 0
    for q in np.unique(m["s"]):
        idx = np.flatnonzero(m["s"] == q)
        w = W[:, idx].sum(1)
        k = np.round(w / len(idx))                             # times the session was drawn
        with np.errstate(all="ignore"):
            r = one(idx)
        r = [np.where((k > 0)[:, None, None], x, 0) * k[:, None, None] for x in r]
        tot = r if tot is None else [a + b for a, b in zip(tot, r)]
        den = den + k
    return [x / den[:, None, None] for x in tot]


def normalisers(m, W):
    """The two values each session's projections are divided by in project(sessions=True): the predictive projection at
    the lick and the invariant one at 0.15 s, both in the earliest bin. Per session, over the iterations that draw it."""
    i15, out = np.argmin(np.abs(CGRID - 0.15)), []
    for q in np.unique(m["s"]):
        i = np.flatnonzero(m["s"] == q)
        w = W[:, i].astype(np.float64)
        w = w[w.sum(1) > 0]
        f = projector(w, m["beta"][i], m["sr"][i])
        out.append((q, len(i), f((m["lick"][i, 0, -1] - m["base"][i, 0])[:, None])[0][:, 0],
                    f((m["cue"][i, 0, i15] - m["base"][i, 0])[:, None])[1][:, 0]))
    return out


def explained(m, W, idx=None):
    """Activity explained by each mode (O7), pooled cells. Returns a dict of iterations by 2 (predictive,
    invariant) for (a) the mean over time from cue to lick and over the lick bins of the ratio, (b) the
    ratio of the sums, each for rates (i) as they are and (ii) minus baseline; and for (c), at 0.5 s
    before the lick in the 0.60 to 0.75 s bin and in uncued licks. "matched" is (c) for cued and then uncued licks, each
    cell's rates taken from the same number of trials in both."""
    out = {}
    f = projector(W.astype(np.float64), m["beta"], m["sr"])
    lb = np.c_[m["base"][:, :len(MBINS)], m["base"][:, -1]]
    for name, bc, bl in (("i", 0, 0), ("ii", m["base"][:, :len(MTYPES), None], lb[:, :, None])):
        R = (m["cue"] - bc)[:, :len(MBINS)].astype(np.float64)
        use = np.array([(CGRID > 0) & (CGRID <= CENTERS[b]) for b in MBINS])   # cue to the bin centre
        flat = R[:, use]
        p, v = f(flat)
        tot = W.astype(np.float64) @ flat ** 2
        bin_of = np.repeat(np.arange(len(MBINS)), use.sum(1))
        ra = [np.mean([(x ** 2 / tot)[:, bin_of == b].mean(1) for b in range(len(MBINS))], 0) for x in (p, v)]
        out["a", name] = 100 * np.stack(ra, 1)
        out["b", name] = 100 * np.stack([(x ** 2).sum(1) / tot.sum(1) for x in (p, v)], 1)
        k = np.argmin(np.abs(LGRID + 0.5))
        L = (m["lick"] - bl)[:, :, k].astype(np.float64)
        p, v = f(L)
        tot = W.astype(np.float64) @ L ** 2
        out["c", name] = 100 * np.stack([p[:, 3] ** 2 / tot[:, 3], v[:, 3] ** 2 / tot[:, 3]], 1)
        out["uncued", name] = 100 * np.stack([p[:, 4] ** 2 / tot[:, 4], v[:, 4] ** 2 / tot[:, 4]], 1)
        L = (m["match"] - (m["match_base"] if name == "ii" else 0)).astype(np.float64)
        p, v = f(L)
        tot = W.astype(np.float64) @ L ** 2
        out["matched", name] = 100 * np.stack([p ** 2 / tot, v ** 2 / tot], 1)   # iterations by mode by (cued, uncued)
    return out


def angle_amplitude(P):
    """M11 from the output of project: per iteration and lick bin, the angle from the 0.2 s state to the
    lick state of uncued licks (positive towards the invariant axis [code]) and the length."""
    pc, vc, pl, vl = P
    k0, k2 = np.argmin(np.abs(CGRID)), np.argmin(np.abs(CGRID - 0.2))
    bx, by = vc[:, :, k0].mean(1), pc[:, :, k0].mean(1)        # mean state at the cue over cue trial types
    ux, uy = vc[:, :len(MBINS), k2] - bx[:, None], pc[:, :len(MBINS), k2] - by[:, None]
    lx, ly = (vl[:, -1, -1] - bx)[:, None], (pl[:, -1, -1] - by)[:, None]
    return np.arctan2(ux * ly - uy * lx, ux * lx + uy * ly), np.hypot(ux, uy)


# ---------------------------------------------------------------- PCA, M12

def pca_measures(Z, animal, rng, n=1000, ncell=500, frac=(0.8, 0.9)):
    """Z: cells by time, already Z-scored per cell. Each iteration draws animals, then cells of each
    drawn animal, with replacement, and keeps 500 of them at random. Returns PC1 variance (%), PCs
    for 90%, participation ratio, per iteration."""
    names = pd.unique(animal)
    idx = {a: np.flatnonzero(animal == a) for a in names}
    out = np.empty((n, 3))
    for i in range(n):
        pool = np.concatenate([rng.choice(idx[a], len(idx[a])) for a in rng.choice(names, len(names))])
        c = rng.choice(pool, ncell, replace=len(pool) < ncell)
        X = Z[c]                                              # times are the observations; each cell has mean 0
        ev = np.maximum(np.linalg.eigvalsh(X.T @ X)[::-1], 0)
        f = ev / ev.sum()
        out[i] = 100 * f[0], np.searchsorted(np.cumsum(f), 0.9) + 1, ev.sum() ** 2 / (ev ** 2).sum()
    return out


# ---------------------------------------------------------------- behaviour, M13

def engaged(s):
    """M13: the cue trials from the first run of 5 with licks to 20 before the last run of 3 without a response."""
    c = np.flatnonzero(~s["nocue"] & ~np.isnan(s["cue_on"]))
    nr = s["nolick"][c]
    run5 = [i for i in range(len(c) - 4) if not nr[i:i + 5].any()]
    run3 = [i for i in range(len(c) - 2) if nr[i:i + 3].all()]
    a = run5[0] if run5 else 0
    found = not run3 or run3[-1] - 20 > a
    b = run3[-1] - 20 if run3 and found else len(c)
    return c[a:b], found


def engaged_lick_times(s, last=100):
    """M13: the last 100 cue trials between the first run of 5 cue trials with licks and 20 trials
    before the last run of 3 no-response trials; median lick time without no-response trials."""
    c, found = engaged(s)
    k = c[-last:]
    return float(np.nanmedian(s["fl"][k])), float(s["nolick"][k].mean()), len(k), found


def boot_mean_diff(rng, a, b, n=10000):
    """Two-sided bootstrap of the difference of means over mice (Supplementary Table 3)."""
    d = rng.choice(a, (n, len(a))).mean(1) - rng.choice(b, (n, len(b))).mean(1)
    return min(1.0, max(2 * min((d <= 0).mean(), (d >= 0).mean()), 2 / n))


# ---------------------------------------------------------------- two-attractor model

def model_field():
    """Vector field of Two_attarctors_model.m, line by line [code]."""
    ys, yt = 1.5, 15.0
    a1, a2 = ys / 5, yt / 5
    ax = np.linspace(0.1, 8, 40)
    x, y = np.meshgrid(ax, ax)
    e1, e2 = np.exp(-((x - a1) ** 2 + (y - a1) ** 2)), np.exp(-((x - a2) ** 2 + (y - a2) ** 2))
    vx = -(x - a1) * e1 - (x - a2) * e2
    vy = -0.5 * (y - a1) * e1 - 0.5 * (y - a2) * e2
    vx = vx * np.linspace(0, 2, 40)[:, None]
    norm = np.sqrt(vx ** 2 + vy ** 2) + 1e-6
    return vx / norm * 30, vy / norm * 10


def model_run(field, amp, ang, ramp=True, dt=0.001, steps=3000, onset=0.5, dur=0.2):
    """Euler simulation of vf_simulation [code], several inputs at once. Grid indices are 1-based there.
    ramp=True: the input is full for the first 40 ms and then falls linearly to 0 at 200 ms, as the code
    has it (common_range = 0.2 is used there as a fraction of the 200 ms). ramp=False: constant for 200 ms,
    as the Methods say ("The amplitude was constant and lasted for 200 ms").
    Returns time from the cue, x (invariant axis) and y (predictive axis)."""
    U, V = field
    amp, ang = np.broadcast_arrays(np.atleast_1d(amp).astype(float), np.atleast_1d(ang).astype(float))
    x, y = np.full((steps, len(amp)), 1.5), np.full((steps, len(amp)), 1.5)

    def interp(F, xp, xq, yp, yq, xi, yi):
        lo = (xq - xi) * F[yp - 1, xp - 1] + (xi - xp) * F[yp - 1, xq - 1]
        hi = (xq - xi) * F[yq - 1, xp - 1] + (xi - xp) * F[yq - 1, xq - 1]
        return (yq - yi) * lo + (yi - yp) * hi
    for t in range(2, steps + 1):
        xi, yi = x[t - 2], y[t - 2]
        xq, yq = np.minimum(np.ceil(xi), 40).astype(int), np.minimum(np.ceil(yi), 40).astype(int)
        xp, yp = np.maximum(xq - 1, 1), np.maximum(yq - 1, 1)
        on = float(onset / dt <= t <= onset / dt + dur / dt)
        if ramp and on:
            on = 1 - max(t - (onset / dt + dur / dt * dur), 0) / (dur / dt * (1 - dur))
        x[t - 1] = np.maximum(xi + (interp(U, xp, xq, yp, yq, xi, yi) + on * amp * np.cos(ang)) * dt, 1)
        y[t - 1] = np.maximum(yi + (interp(V, xp, xq, yp, yq, xi, yi) + on * amp * np.sin(ang)) * dt, 1)
    return np.arange(1, steps + 1) * dt - onset, x, y


def model_measures(t, x, y):
    """Lick time (y first above 99% of the lick state), and angle and amplitude at 0.2 s [code]."""
    lt = np.array([t[np.flatnonzero(c > 14.85)[0]] if (c > 14.85).any() else np.nan for c in y.T])
    k = np.flatnonzero(t >= 0.2 - 1e-9)[0]
    ux, uy = (x[k] - 1.5) / 13.5, (y[k] - 1.5) / 13.5
    return lt, np.arctan2(ux - uy, ux + uy), np.hypot(ux, uy)


# ---------------------------------------------------------------- outside inputs

SOURCE_DATA = "https://pmc-oa-opendata.s3.amazonaws.com/PMC13473605.1/41467_2026_74869_MOESM4_ESM.xlsx"
SOURCE_MD5 = "23478b817d6d56d54771f0e0ff1b6473"


def source_data():
    """The paper's Source Data workbook, streamed from the PMC Open Access bucket (article version 1)
    and checked against its MD5. One data frame per sheet."""
    import hashlib
    import io
    raw = _get(SOURCE_DATA).content
    if hashlib.md5(raw).hexdigest() != SOURCE_MD5:
        raise ValueError("the Source Data file is not the pinned one")
    return pd.read_excel(io.BytesIO(raw), sheet_name=None)


def by_group(sheet, days, label=None):
    """Mice by days per group of a Source Data sheet."""
    label = label or [c for c in sheet.columns if str(c).startswith("Genotype")][0]
    d = sheet[sheet[label].notna() & sheet[days[0]].notna()]
    return {k: v[days].astype(float).to_numpy() for k, v in d.groupby(label, sort=False)}
