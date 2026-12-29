"""Trial tables, unit selection, regressions and spatial tests for the 001950 claims."""
import itertools
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

# The authors' notebook F_ephys_behavior_action&outcome.ipynb, cell 66 (aind-beh-ephys-analysis,
# commit 971c1ca), prints the units identified as projecting to cortex by antidromic stimulation.
# The dataset does not hold this label.
CORTEX_UNITS = {
    ("751769-2025-01-17-11-37-39", "288"), ("751769-2025-01-18-10-15-25", "29"),
    ("751181-2025-02-26-11-51-19", "39"), ("751181-2025-02-26-11-51-19", "273"),
    ("751181-2025-02-27-11-24-47", "46"), ("751181-2025-02-27-11-24-47", "244"),
    ("754897-2025-03-13-11-20-42", "49"), ("752014-2025-03-26-11-18-57", "46"),
    ("752014-2025-03-28-11-04-59", "27"), ("782394-2025-04-23-10-51-17", "7"),
    ("781166-2025-05-16-14-16-34", "70"), ("791691-2025-06-27-13-54-30", "366"),
    ("784803-2025-07-02-13-41-41", "27")}
# F_spatial-axis-comparison.ipynb, same commit: unit axes in the order ML, AP, DV.
AXIS_PROJECTION = np.array([0.024, 0.332, 0.943])
AXIS_EXPRESSION = np.array([-0.248, 0.499, 0.830])
BREGMA = np.array([-5.7, 5.4, -0.45])


# ---------------------------------------------------------------- trials
def trial_table(s):
    """Go cues (CSplus) of one session; no-go cues belong to the inter-trial interval (Methods)."""
    t = s["trials"]
    if "trial_type" in t:
        t = t[t.trial_type != "CSminus"]
    d = pd.DataFrame({"go": t.goCue_start_time.to_numpy(float),
                      "resp": t.animal_response.to_numpy(float)})
    d["rew"] = (t.rewarded_historyL.astype(bool) | t.rewarded_historyR.astype(bool)).to_numpy()
    d["hit"] = d.resp != 2
    d["right"] = d.resp == 1
    d["t_choice"] = np.where(d.hit, t.reward_outcome_time.to_numpy(float), np.nan)
    delay = t.reward_delay.dropna().round(2)
    s["delays"] = sorted(delay.unique().tolist())
    # the most common one; the code takes the smallest, which is negative in one session
    s["delay"] = float(delay.mode().iloc[0]) if len(delay) else np.nan
    d["t_out"] = d.t_choice + s["delay"]
    bad = (t.auto_manual_trial.astype(bool) | t.extra_reward.astype(bool)).to_numpy()
    lo, best, i = 0, 0, 0
    for v, g in itertools.groupby(bad):
        n = len(list(g))
        if not v and n > best:
            lo, best = i, n
        i += n
    d["cut"] = (np.arange(len(d)) >= lo) & (np.arange(len(d)) < lo + best)
    # switch (a) against the immediately preceding go cue, 0 when either is ignored
    r = d.resp.to_numpy()
    prev = np.r_[np.nan, r[:-1]]
    d["svs_adj"] = ((r != 2) & (prev != 2) & ~np.isnan(prev) & (r != prev)).astype(float)
    # switch (b) against the preceding responded go cue
    d["svs"] = np.nan
    c = r[r != 2]
    d.loc[d.hit, "svs"] = np.r_[0.0, (c[1:] != c[:-1]).astype(float)]
    return d


def attach_model(s, par, traj):
    s["par"] = dict(zip(["aN", "aP", "aF", "beta", "bias"], par))
    d = s["T"]
    for k, name in enumerate(["Ql", "Qr", "Qch", "pe", "pch"]):
        d[name] = np.nan
        d.loc[d.hit, name] = traj[k]


def lagged(x, n):
    m = np.full((len(x), n), np.nan)
    for k in range(1, n + 1):
        m[k:, k - 1] = x[:-k]
    return m


def logit_fit(y, X, max_iter=60):
    """Unpenalised logistic regression by Newton's method: coefficients, standard errors, p(y=1)."""
    b = np.zeros(X.shape[1])
    for _ in range(max_iter):
        p = 1 / (1 + np.exp(-np.clip(X @ b, -30, 30)))
        H = (X * (p * (1 - p))[:, None]).T @ X
        step = np.linalg.lstsq(H, X.T @ (y - p), rcond=None)[0]
        n = np.abs(step).max()
        b += step * min(1, 5 / n) if n > 0 else 0
        if n < 1e-8:
            break
    p = 1 / (1 + np.exp(-np.clip(X @ b, -30, 30)))
    se = np.sqrt(np.clip(np.diag(np.linalg.pinv((X * (p * (1 - p))[:, None]).T @ X)), 0, None))
    return b, se, p


def session_metrics(s):
    """The session measures of metrics/beh_only.json, on the stretch without extra water."""
    d = s["T"]
    c = d[d.cut & d.hit]
    m = {"ses": s["ses"], "mouse": s["mouse"], "kind": s["kind"], "sex": s["sex"], "tt": s["tt"],
         "n_choice": len(c), "n_choice_all": int(d.hit.sum()), "n_go": int(d.cut.sum()),
         "n_go_all": len(d)}
    if len(c) < 10:
        return m | {"p_sw_L": np.nan, "diff_1": np.nan} | s.get("par", {})
    ch, o = 2.0 * c.right.to_numpy() - 1, c.rew.to_numpy(float)
    sw = ch[1:] != ch[:-1]
    m["p_sw_L"] = sw[o[:-1] == 0].mean() if (o[:-1] == 0).any() else np.nan
    m["p_st_w"] = 1 - sw[o[:-1] == 1].mean() if (o[:-1] == 1).any() else np.nan
    for k in (5, 1):
        X = np.c_[np.ones(len(ch)), lagged(ch * o, k), lagged(ch * (1 - o), k)]
        ok = np.isfinite(X).all(1)
        if ok.sum() < 3 * k:
            continue
        b, se, _ = logit_fit((ch[ok] > 0).astype(float), X[ok])
        if se[1] * 3.92 < 1000 and se[1 + k] * 3.92 < 1000:
            m["diff_1"] = b[1] - b[1 + k]
            break
    if m.get("p_st_w") == 1 or "diff_1" not in m:
        m["diff_1"] = 5.0
    return m | s.get("par", {})


def beh_only(M):
    return ((M.n_choice >= 90) & (M.p_sw_L >= .04) & (M.aN >= .15) & (M.diff_1 >= 0)
            & M.bias.between(-1.25, 1.25))


# ---------------------------------------------------------------- units
def rate(spk, t, a, b):
    """Spikes per second between t+a and t+b."""
    t = np.asarray(t, float)
    return (np.searchsorted(spk, t + b) - np.searchsorted(spk, t + a)) / (b - a)


def slow_drift(spk, t0, t1):
    """SD over mean of the rate in 300 s windows stepped by 100 s (code, make_combined_unit_tbl)."""
    c = np.arange(t0, max(t1 - 100, t0 + 1), 100.0)
    lo, hi = np.clip(c - 100, t0, t1), np.clip(c + 200, t0, t1)
    r = (np.searchsorted(spk, hi) - np.searchsorted(spk, lo)) / np.maximum(hi - lo, 1)
    return r.std() / r.mean() if r.mean() > 0 else np.nan


def unit_table(S):
    rows = []
    for i, s in enumerate(S):
        if "units" not in s or not len(s["units"]):
            continue
        for j, u in s["units"].iterrows():
            r = {k: u[k] for k in ("unit", "tagged", "device", "p_max", "lat", "eu", "corr", "n_pass", "isi", "peak", "loc",
                                   "presence", "ampcut", "lratio", "x", "y", "z")}
            r |= {"si": i, "ui": j, "ses": s["ses"], "mouse": s["mouse"], "tt": s["tt"], "sex": s["sex"],
                  "n_go": int(s["T"].cut.sum()) if "T" in s else 0}
            if "T" in s:
                g = s["T"].go
                r["sd"] = slow_drift(u.spikes, g.iloc[0] - 5, g.iloc[-1] + 5)
            rows.append(r)
    U = pd.DataFrame(rows)
    U["ctx"] = [(a, b) in CORTEX_UNITS for a, b in zip(U.ses, U.unit)]
    # The ratio is not deposited for tetrode units. A missing value counts as passing, so no tetrode unit
    # is tested against the ISI rule here
    isi = U.isi.fillna(0)
    loc = U.tt | (U["loc"] <= 2000)
    pk = U.peak.between(-1000, 500)
    U["q_ephys"] = loc & pk & (isi <= .2)                                   # basic_ephys.json
    U["q_strict"] = loc & pk & (isi <= np.where(U.ctx, .2, .1))
    U["q_beh"] = U.q_strict & (U.sd <= .3) & U.n_go.between(100, 2000)      # beh_all.json
    U["q_ephys_all"] = U.q_strict & (U.sd <= .3) & (U.p_max >= .6)          # basic_ephys_all.json
    U["q_wave"] = ~U.tt & (U["loc"] <= 2000) & (isi <= .5) & (U.lat >= .005) & (U.peak < -50)
    # one neuron that the code removes as a duplicate
    dup = (U.ses == "ZS062-2021-03-28-17-40-42") & (U.unit == "TT8_SS_01")
    U["dup"] = dup
    for q in ("q_ephys", "q_strict", "q_beh", "q_ephys_all", "q_wave"):
        U[q] &= U.tagged
    U.loc[dup, ["q_beh", "q_ephys_all"]] = False
    xyz = U[["x", "y", "z"]].to_numpy(float) - BREGMA
    U["ML"], U["AP"], U["DV"] = np.abs(xyz[:, 0]), xyz[:, 1], xyz[:, 2]
    # recording side, +1 right. Tetrodes were in the right LC (Methods); probes by CCF x, which
    # grows to the left (LPS). It only sets the sign of the ipsilateral regressor
    U["side"] = np.where(U.tt | np.isnan(xyz[:, 0]), 1.0, -np.sign(xyz[:, 0]))
    return U


def ols(y, X):
    """Ordinary least squares: coefficients, t, two-sided p, whole-model F-test p. X has a constant."""
    n, k = X.shape
    XtX = np.linalg.pinv(X.T @ X)
    b = XtX @ X.T @ y
    res = y - X @ b
    df = n - np.linalg.matrix_rank(X)
    s2 = res @ res / df
    with np.errstate(all="ignore"):
        t = b / np.sqrt(np.diag(XtX) * s2)
        sst = ((y - y.mean()) ** 2).sum()
        F = ((sst - res @ res) / (k - 1)) / s2 if k > 1 else np.nan
    return b, t, 2 * stats.t.sf(np.abs(t), df), stats.f.sf(F, k - 1, df)


def z(x):
    s = np.nanstd(x)
    return (x - np.nanmean(x)) / s if s > 0 else x * np.nan


def paired_t(a, b):
    d = a - b
    t = d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if d.std() > 0 else np.nan
    return t, 2 * stats.t.sf(abs(t), len(d) - 1)


def go_measures(spk, d):
    """Go-cue responses over all go cues (basic_ephys_generation.py)."""
    go, hit = d.go.to_numpy(), d.hit.to_numpy()
    bl, bs, re = rate(spk, go, -2, -.01), rate(spk, go, -.5, -.01), rate(spk, go, .01, .3)
    r = {"bl": bl.mean(), "resp": re.mean()}
    r["t_go"], r["p_go"] = paired_t(re, bl)
    r["r_tonic"] = np.corrcoef(re, bs)[0, 1] if re.std() > 0 and bs.std() > 0 else np.nan
    r["norm_resp"] = (re.mean() - bl.mean()) / bl.mean() if bl.mean() > 0 else np.nan
    if hit.sum() > 2 and (~hit).sum() > 2 and bl[~hit].mean() > 0:
        r["resp_diff"] = ((re[hit].mean() - bl[hit].mean()) / bl[hit].mean()
                          - (re[~hit].mean() - bl[~hit].mean()) / bl[~hit].mean())
        r["resp_diff_raw"] = (re[hit] - bl[hit]).mean() - (re[~hit] - bl[~hit]).mean()
    return r


def choice_measures(spk, d, side):
    """Engagement and switch regressions on the stretch without extra water."""
    d = d[d.cut]
    r = {}
    bl = rate(spk, d.go, -2, -.01)
    hit = d.hit.to_numpy(float)
    one = np.ones(len(d))
    if (hit == 0).sum() >= 2 and hit.sum() >= 2:
        _, t, p, _ = ols(bl, np.c_[one, hit])
        r["T_hit"], r["p_hit"] = t[1], p[1]
        _, t, p, _ = ols(bl, np.c_[one, hit, d.svs_adj])
        r["T_hit_v"], r["p_hit_v"] = t[1], p[1]
        r["bl_hit"], r["bl_ign"] = bl[hit == 1].mean(), bl[hit == 0].mean()
        nr = (hit == 1) & ~d.rew.to_numpy()
        r["bl_hit_unrew"] = bl[nr].mean() if nr.any() else np.nan
    h = d[d.hit]
    re = rate(spk, h.go, .01, .5)
    ips = (2.0 * h.right.to_numpy() - 1) * side
    for k, c in (("a", "svs_adj"), ("b", "svs")):
        s = h[c].to_numpy(float)
        if s.sum() >= 2:
            _, t, p, _ = ols(re, np.c_[np.ones(len(h)), s])
            r[f"T_sw_{k}"], r[f"p_sw_{k}"] = t[1], p[1]
            _, t, p, _ = ols(re, np.c_[np.ones(len(h)), s, ips, ips * s])
            r[f"T_sw_{k}_v"] = t[1]
    return r


def auroc(x, g):
    """Area under the ROC curve of x for g true against false."""
    rk = stats.rankdata(x)
    n1 = g.sum()
    n0 = len(g) - n1
    return (rk[g].sum() - n1 * (n1 + 1) / 2) / (n1 * n0) if n1 and n0 else np.nan


def outcome_fit(spk, h, side, lo, hi):
    """z-scored count on outcome, side, their interaction and chosen value; needs the model."""
    y = z(rate(spk, h.t_out, lo, hi))
    if not np.isfinite(y).all():
        return None
    ips = (2.0 * h.right.to_numpy() - 1) * side
    o = h.rew.to_numpy(float)
    b, t, p, pf = ols(y, np.c_[np.ones(len(h)), o, h.Qch, ips, o * ips])
    return {"b_out": b[1], "b_q": b[2], "T_out": t[1], "p_out": p[1], "T_q": t[2], "p_q": p[2], "pF": pf,
            "lo": lo, "hi": hi}


def best_window(spk, h, side, windows):
    f = [w for w in (outcome_fit(spk, h, side, *w) for w in windows) if w]
    if not f:
        return {}
    k = max(f, key=lambda r: abs(r["T_out"]))
    k["p_any"] = min(r["p_out"] for r in f)
    return k


def kde_mode(x):
    x = np.asarray(x, float)
    if len(x) < 3 or x.std() == 0:
        return np.nan
    g = np.linspace(x.min(), x.max(), 1000)
    return g[np.argmax(stats.gaussian_kde(x)(g))]


# ---------------------------------------------------------------- space
def spatial(X, y, k=20, n_perm=5000, seed=0, fold_seed=0):
    """Linear trend and distance-weighted kNN (5 shuffled folds), one-sided permutation p."""
    from sklearn.model_selection import KFold
    from sklearn.neighbors import NearestNeighbors
    X, y = np.asarray(X, float).reshape(len(y), -1), np.asarray(y, float)
    ok = np.isfinite(y) & np.isfinite(X).all(1)
    X, y = X[ok], y[ok]
    n = len(y)
    rng = np.random.default_rng(seed)
    Y = np.stack([y] + [rng.permutation(y) for _ in range(n_perm)], 1)
    C = Y - Y.mean(0)
    sst = (C ** 2).sum(0)
    Q, _ = np.linalg.qr(np.c_[np.ones(n), X])
    r2 = ((Q.T @ C) ** 2).sum(0) / sst
    W = np.zeros((n, n))
    for tr, te in KFold(5, shuffle=True, random_state=fold_seed).split(X):
        dist, idx = NearestNeighbors(n_neighbors=min(k, len(tr))).fit(X[tr]).kneighbors(X[te])
        zero = dist == 0
        w = np.where(zero.any(1, keepdims=True), zero, 1 / np.where(zero, 1, dist))
        w = w / w.sum(1, keepdims=True)
        for i, a in enumerate(te):
            W[a, tr[idx[i]]] = w[i]
    kn = 1 - ((Y - W @ Y) ** 2).sum(0) / sst
    b = np.linalg.lstsq(np.c_[np.ones(n), X], y, rcond=None)[0][1:]
    return {"n": n, "coef": b, "r2": r2[0], "p_lin": (np.sum(r2[1:] >= r2[0] - 1e-12) + 1) / (n_perm + 1),
            "r2_knn": kn[0], "p_knn": (np.sum(kn[1:] >= kn[0] - 1e-12) + 1) / (n_perm + 1), "null_r2": r2[1:].mean()}


def axis_r(X, y, axis):
    p = np.asarray(X, float) @ axis
    ok = np.isfinite(p) & np.isfinite(y)
    return stats.pearsonr(p[ok], np.asarray(y)[ok])


# ---------------------------------------------------------------- groups and angles
def label_perm(x, g, stat, n_perm, seed):
    rng = np.random.default_rng(seed)
    o = stat(x[g], x[~g])
    null = np.empty(n_perm)
    for i in range(n_perm):
        q = rng.permutation(x)
        null[i] = stat(q[:g.sum()], q[g.sum():])
    return o, null


def compare_groups(a, b, seed=0, n_perm=5000):
    """Sign counts and means of the t-statistics of group a against group b."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    tab = [[(a > 0).sum(), (a <= 0).sum()], [(b > 0).sum(), (b <= 0).sum()]]
    odds, pf = stats.fisher_exact(tab)
    x, g = np.r_[a, b], np.r_[np.ones(len(a), bool), np.zeros(len(b), bool)]
    d, null = label_perm((x > 0).astype(float), g, lambda u, v: u.mean() - v.mean(), n_perm, seed)
    t, nt = label_perm(x, g, lambda u, v: (u.mean() - v.mean()) / np.sqrt(u.var(ddof=1) / len(u) + v.var(ddof=1) / len(v)),
                       n_perm, seed + 1)
    pool = (x > 0).mean()
    zz = d / np.sqrt(pool * (1 - pool) * (1 / len(a) + 1 / len(b)))
    return {"n": (len(a), len(b)), "pos": ((a > 0).mean(), (b > 0).mean()), "odds": odds, "p_fisher": pf,
            "p_fisher_perm": (np.sum(np.abs(null) >= abs(d) - 1e-12) + 1) / (n_perm + 1),
            "p_ztest": 2 * stats.norm.sf(abs(zz)), "mean": (a.mean(), b.mean()), "t_welch": t,
            "p_welch": stats.ttest_ind(a, b, equal_var=False).pvalue,
            "p_welch_perm": (np.sum(np.abs(nt) >= abs(t)) + 1) / (n_perm + 1)}


def rayleigh(th):
    n = len(th)
    R = np.abs(np.exp(1j * th).sum())
    z_ = R ** 2 / n
    return z_, np.exp(np.sqrt(1 + 4 * n + 4 * (n ** 2 - R ** 2)) - (1 + 2 * n)), np.angle(np.exp(1j * th).sum())


def mww(a, b):
    n = len(a) + len(b)
    e = np.exp(2j * np.pi * stats.rankdata(np.mod(np.r_[a, b], 2 * np.pi)) / n)
    return 2 / n * (abs(e[:len(a)].sum()) ** 2 / len(a) + abs(e[len(a):].sum()) ** 2 / len(b))


def mww_perm(a, b, n_perm=5000, seed=0):
    n, na = len(a) + len(b), len(a)
    e = np.exp(2j * np.pi * stats.rankdata(np.mod(np.r_[a, b], 2 * np.pi)) / n)
    rng = np.random.default_rng(seed)
    f = lambda q: 2 / n * (abs(q[:na].sum()) ** 2 / na + abs(q[na:].sum()) ** 2 / (n - na))
    o = f(e)
    null = np.array([f(rng.permutation(e)) for _ in range(n_perm)])
    return o, (np.sum(null >= o) + 1) / (n_perm + 1)


# ---------------------------------------------------------------- behaviour
def history_design(s, n=10):
    """Choice regressors of Fig. 4c: rewarded side and choice side over the past n choices."""
    c = s["T"][s["T"].cut & s["T"].hit]
    ch, o = 2.0 * c.right.to_numpy() - 1, c.rew.to_numpy(float)
    X = np.c_[np.ones(len(c)), lagged(ch * o, n), lagged(ch, n)]
    return X, (ch > 0).astype(float), c.index


def switch_design(s, n=10):
    """Switch regressors of Fig. 5e, relative to the side of the last choice."""
    c = s["T"][s["T"].cut & s["T"].hit]
    ch, o = 2.0 * c.right.to_numpy() - 1, c.rew.to_numpy(float)
    last = np.r_[np.nan, ch[:-1]]
    X = np.c_[np.ones(len(c)), lagged(ch * (1 - o), n) * last[:, None], lagged(ch, n + 1)[:, 1:] * last[:, None]]
    return X, (ch != last).astype(float), c.index


def engage_design(s, n=10):
    """Response regressors of Fig. 5a: any reward on the past n go cues, all go cues."""
    d = s["T"]
    return np.c_[np.ones(len(d)), lagged(d.rew.to_numpy(float), n)], d.hit.to_numpy(float), d.index


def pooled_logit(designs):
    X, y = np.vstack([d[0] for d in designs]), np.concatenate([d[1] for d in designs])
    ok = np.isfinite(X).all(1)
    X, y = X[ok], y[ok]
    b, se, p = logit_fit(y, X)
    ll = lambda q: np.sum(y * np.log(np.clip(q, 1e-12, 1)) + (1 - y) * np.log(np.clip(1 - q, 1e-12, 1)))
    l1, l0 = ll(p), ll(np.full(len(y), y.mean()))
    return {"b": b, "se": se, "n": len(y), "mcfadden": 1 - l1 / l0, "coxsnell": 1 - np.exp(2 * (l0 - l1) / len(y)),
            "r2": np.corrcoef(p, y)[0, 1] ** 2, "acc": np.mean((p >= .5) == (y == 1))}


def exp_fit(b, se):
    """A exp(-lag / tau) + C, weighted by standard errors."""
    from scipy.optimize import curve_fit
    x = np.arange(1, len(b) + 1.0)
    f = lambda t, A, tau, C: A * np.exp(-t / tau) + C
    try:
        return curve_fit(f, x, b, p0=[b[0] - b[-1], 2.0, b[-1]], sigma=se, bounds=([-np.inf, .05, -np.inf], [np.inf, 100, np.inf]),
                         maxfev=20000)[0]
    except RuntimeError:
        return np.full(3, np.nan)


# ---------------------------------------------------------------- licks
def clean_licks(s):
    """Crosstalk within 100 ms of a lick on the other side, rebound within 50 ms (lick_utils.py)."""
    L, R = s["licks"]["L"], s["licks"]["R"]
    def drop(a, b):
        if not len(a) or not len(b):
            return a
        i = np.searchsorted(b, a) - 1
        near = (i >= 0) & (a - b[np.maximum(i, 0)] <= .1)
        return a[~near]
    a, b = drop(L, R), drop(R, L)
    return tuple(x[np.r_[True, np.diff(x) > .05]] if len(x) else x for x in (a, b))


def video_licks(s, share=.95, sure=.8):
    """Onsets of left and right licks from the tongue movements tracked in video, or None without them.

    lick_video_analysis.py (plot_licks_from_video) and lick_utils.py (load_licks_video) at 971c1ca, after
    Methods, Lick bout detection. Movements last at least 0.02 s and lie below the 95th percentile, over
    movements with a lick contact, of duration, distance, mean speed, peak velocity and the distances of
    the start and of the furthest point from their centres. A mixture of two Gaussians on the furthest
    point gives the side, named by the lick sensor, and is kept at a probability of at least 0.8.
    """
    from sklearn.mixture import GaussianMixture
    if "tongue" not in s or len(s["tongue"]) < 50:
        return None
    m = s["tongue"].copy()                   # its clock starts at the first go cue, unlike every other table's
    m[["start_time", "end_time"]] += s["trials"].goCue_start_time.iloc[0]
    side = np.zeros(len(m))
    for v, x in zip((-1, 1), clean_licks(s)):
        side[np.searchsorted(x, m.end_time, side="right") > np.searchsorted(x, m.start_time)] = v
    if min((side < 0).sum(), (side > 0).sum()) < 10:
        return None
    mid = lambda c, q: (m[c][side < 0].mean() + m[c][side > 0].mean()) / 2 if q else m[c].mean()
    start = np.hypot(m.startpoint_x - m.startpoint_x[side != 0].mean(), m.startpoint_y - mid("startpoint_y", True))
    far = np.hypot(m.max_x_from_jaw - mid("max_y_from_jaw_x", False), m.max_y_from_jaw - mid("max_y_from_jaw", True))
    keep = np.array(m.duration >= .02)
    for x in (m.duration, m.total_distance, m.total_distance / m.duration, m.peak_velocity, start, far):
        keep &= (x <= x[m.has_lick == 1].quantile(share)).to_numpy()
    X = m[["max_y_from_jaw", "max_y_from_jaw_x"]].to_numpy()[keep]
    p = GaussianMixture(2, random_state=0).fit(X).predict_proba(X)
    k = p.argmax(1)
    y = side[keep]
    name = [y[(k == j) & (y != 0)].mean() if ((k == j) & (y != 0)).any() else 0 for j in (0, 1)]
    right, t = k == int(np.argmax(name)), m.start_time.to_numpy()[keep]
    good = p.max(1) >= sure
    return np.sort(t[good & ~right]), np.sort(t[good & right])


def bouts(x, gap=.5):
    """Start times of lick bouts separated by more than `gap` s and shorter than 3.5 s."""
    if not len(x):
        return x
    k = np.flatnonzero(np.r_[True, np.diff(x) > gap])
    end = x[np.r_[k[1:] - 1, len(x) - 1]]
    return x[k][end - x[k] < 3.5]


def in_trial(t, go, a, b):
    i = np.searchsorted(go, t - a, side="right") - 1
    return (i >= 0) & (t - go[np.maximum(i, 0)] <= b)


def psp_rate(spk, ev, grid, rise, decay, bin_=None):
    """Mean kernel-smoothed rate around events; bins that hold another event's 0 to 1.5 s are left out.
    With `bin_`, spikes are first counted in windows of that width centred on each step. The code passes
    0.2 s to get_spike_matrix, which leaves the width unused when a kernel is given (ephys_functions.py)."""
    from scipy.signal import lfilter
    dt = .005
    n = int(round(10 * decay / dt))
    k = (1 - np.exp(-np.arange(n) * dt / rise)) * np.exp(-np.arange(n) * dt / decay)
    k /= k.sum() * dt
    t0 = spk[0] - 1
    c = np.bincount(((spk - t0) / dt).astype(int), minlength=int((spk[-1] - t0) / dt) + 2).astype(float)
    y = lfilter(k, [1.0], c)
    if bin_:
        y = np.convolve(y, np.ones(int(bin_ / dt)) / int(bin_ / dt), "same")
    pos = ((ev[:, None] + grid - t0) / dt).astype(int)
    ok = (pos >= 0) & (pos < len(y))
    m = np.where(ok, y[np.clip(pos, 0, len(y) - 1)], np.nan)
    e = np.sort(ev)
    lo, hi = ev[:, None] + grid - 10 * decay, ev[:, None] + grid
    cnt = np.searchsorted(e, hi) - np.searchsorted(e, lo - 1.5)
    self_in = (ev[:, None] >= lo - 1.5) & (ev[:, None] < hi)
    m[cnt - self_in > 0] = np.nan
    with np.errstate(all="ignore"):
        return np.nanmean(m, 0)


# ---------------------------------------------------------------- photometry
def fp_means(ts, x, t, a, b):
    """Mean of the z-scored trace between t+a and t+b."""
    ok = np.isfinite(x)
    ts, x = ts[ok], z(x[ok])
    c = np.r_[0, np.cumsum(x)]
    i, j = np.searchsorted(ts, np.asarray(t) + a), np.searchsorted(ts, np.asarray(t) + b)
    with np.errstate(all="ignore"):
        return np.where(j > i, (c[j] - c[i]) / np.maximum(j - i, 1), np.nan)


def fit_ok(y, X, k=1):
    ok = np.isfinite(y) & np.isfinite(X).all(1)
    if ok.sum() < 20 or np.ptp(X[ok][:, k]) == 0 or min(np.sum(X[ok][:, k] == v) for v in np.unique(X[ok][:, k])[:2]) < 2:
        return [np.full(X.shape[1], np.nan)] * 2
    b, t, _, _ = ols(y[ok], X[ok])
    return b, t


def photometry(s):
    """Per-session regressions of prelimbic axonal dF/F."""
    d, go = s["T"], s["T"].go.to_numpy()
    F = lambda t, a, b: fp_means(*s["fp"], t, a, b)
    I = lambda t, a, b: fp_means(*s["iso"], t, a, b)
    r = {"ses": s["ses"], "mouse": s["mouse"]}
    r["go_up"] = np.nanmean(F(go, .1, 1)) - np.nanmean(F(go, -1, -.1))
    one = np.ones(len(d))
    hit = d.hit.to_numpy(float)
    y, i = F(go, -2, 0), I(go, -2, 0)
    r["T_hit"], r["T_hit_v"] = fit_ok(y, np.c_[one, hit, i])[1][1], fit_ok(y, np.c_[one, hit])[1][1]
    h = d[d.hit]
    one = np.ones(len(h))
    o = h.rew.to_numpy(float)
    ips = -(2.0 * h.right.to_numpy() - 1)            # fibre in the left hemisphere
    y, i = F(h.go, 0, .75), I(h.go, 0, .75)
    r["T_sw"], r["T_sw_v"] = fit_ok(y, np.c_[one, h.svs, i])[1][1], fit_ok(y, np.c_[one, h.svs, o])[1][1]
    r["T_sw_adj"] = fit_ok(y, np.c_[one, h.svs_adj, i])[1][1]
    for k, (ev, a, b) in {"a": (h.t_out, 0, 2), "b": (h.t_choice, 0, 2), "c": (h.t_out, .5, 2.5)}.items():
        y, i = F(ev, a, b), I(ev, a, b)
        c, t = fit_ok(y, np.c_[one, o, h.Qch, ips, o * ips, i])
        r |= {f"b_out_{k}": c[1], f"b_q_{k}": c[2], f"T_out_{k}": t[1], f"T_q_{k}": t[2]}
    return r


# ---------------------------------------------------------------- waveforms
WAVE_FEATURES = ["post_w", "trough_post_ratio", "post_trough_slope", "pre_slope", "sym_slope_log", "sym_trough_dis",
                 "sym_inte_log"]


def wave_features(w):
    """waveform_generation_np.py, for one 90-sample waveform at 30 kHz."""
    nan = dict.fromkeys(WAVE_FEATURES, np.nan)
    if w is None or not np.isfinite(w).all():
        return nan
    ms = 1000 / 30000
    w = w - w[:5].mean()
    k = int(np.argmin(w))
    if abs(w[0] - w[-1]) > 50 or k == 0:
        return nan
    pk = w[k]
    ip, ia = np.argmax(w[k:]) + 1, k - np.argmax(w[:k])
    post, pre = w[k:].max(), w[:k].max()
    ps, qs = (pk - post) / pk / (ip * ms), (pk - pre) / pk / (ia * ms)
    pi, qi = post / pk * ip * ms, pre / pk * ia * ms
    with np.errstate(all="ignore"):
        return {"post_w": ip * ms, "trough_post_ratio": post / pk, "post_trough_slope": post / pk / (ip * ms), "pre_slope": qs,
                "sym_slope_log": np.log(qs / ps + 1e-6), "sym_trough_dis": (ip - ia) * ms, "sym_inte_log": np.log(pi / qi + 1e-6)}


def pca(X, k=3):
    X = X - X.mean(0)
    u, sv, vt = np.linalg.svd(X, full_matrices=False)
    return u[:, :k] * sv[:k], vt[:k], sv ** 2 / (sv ** 2).sum()


def cca_axis(F, X):
    """First canonical weights of position X (n x 3) against features F, as a unit vector. Both are
    standardised, as scikit-learn's CCA does by default in the paper's code."""
    F, X = (F - F.mean(0)) / F.std(0), (X - X.mean(0)) / X.std(0)
    sx = np.linalg.cholesky(np.linalg.inv(X.T @ X))
    q, _ = np.linalg.qr(F)
    u, sv, _ = np.linalg.svd(sx.T @ X.T @ q, full_matrices=False)
    a = sx @ u[:, 0]
    return a / np.linalg.norm(a), sv[0]


# ---------------------------------------------------------------- correlograms and pupil
def binned_corr(x, y, lags):
    """Pearson correlation of x(t) and y(t + lag), leaving out bins where either is NaN."""
    out = np.empty(len(lags))
    for i, l in enumerate(lags):
        a, b = (x[:len(x) - l], y[l:]) if l >= 0 else (x[-l:], y[:l])
        ok = np.isfinite(a) & np.isfinite(b)
        out[i] = np.corrcoef(a[ok], b[ok])[0, 1] if ok.sum() > 2 else np.nan
    return out


def spont_counts(spk, t0, t1, go, bin_=.05, period=2.0):
    e = np.arange(t0, t1, bin_)
    c = np.histogram(spk, e)[0].astype(float)
    i, j = np.searchsorted(e[1:], go), np.searchsorted(e[:-1], go + period, side="right")
    for a, b in zip(i, j):
        c[a:b] = np.nan
    return c


def pupil_tau(ts, x, step=.1, win=.5, max_lag=20.0):
    """A exp(-t/tau) + C on the autocorrelation of pupil diameter in 0.5 s sliding windows."""
    from scipy.optimize import curve_fit
    ok = np.isfinite(x)
    if ok.sum() < 1000:
        return np.nan, None
    ts, x = ts[ok], x[ok]
    g = np.arange(ts[0], ts[-1] - win, step)
    c = np.r_[0, np.cumsum(x)]
    i, j = np.searchsorted(ts, g), np.searchsorted(ts, g + win)
    m = np.where(j > i, (c[j] - c[i]) / np.maximum(j - i, 1), np.nan)
    lags = np.arange(int(max_lag / step) + 1)
    r = binned_corr(m, m, lags)
    f = lambda t, A, tau, C: A * np.exp(-t / tau) + C
    try:
        p = curve_fit(f, lags * step, r, p0=[.8, 3, .1], bounds=([-5, .01, -5], [5, 1000, 5]), maxfev=20000)[0]
    except RuntimeError:
        return np.nan, r
    return p[1], r
