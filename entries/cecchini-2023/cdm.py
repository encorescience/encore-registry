"""Consequential decision-making task of Cecchini et al. (EBRAINS A6JP-E63, v1): loading and measures.

Where each choice comes from
- Learning rule and its readings: claims/cecchini-2023.yaml, LEARNING RULE (paper, Results 2.2,
  paragraph 4, and 2.5.3).
- Mixed models: the same file, MIXED MODELS (paper, Results 2.2, Methods 5.5, Table 2).
- Learning point: the count of episodes before the streak ("before"), or the number of the episode at
  which the streak starts ("at", one more). Both are readings of the claims file (table1-learning-times).
- Fitting by the Laplace approximation of the likelihood: a standard choice for "maximum likelihood"
  in a logistic mixed model; the paper names no approximation.
- Presentation order: the event columns the data descriptor calls first and second stimulus hold the
  left and the right stimulus (shown in the notebook, tag finding-event-labels), so the side shown
  first is the one with the earlier onset.
"""
import io
import json
import zlib
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numba as nb
import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import optimize, stats

DATASET = "ebrains:a6jp-e63/v1"  # 10.25493/A6JP-E63, as named in entry.yaml
KG_ID = "0d145ebe-3ecd-4b3c-9400-913a8cd21a6a"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
VARS = ["MT", "OrderTask", "Performance", "RT", "Stimuli", "TrialDiff", "allEvents", "block_withinH",
        "choice", "decision", "err_trial", "eventsTime", "mvOn", "mvOff"]
SAMPLE = {1: 89, 2: 75, 3: 76}  # the paper's participants 1, 2, 3: numbers 20, 6, 7 in file order


def seed(claim, add=0):
    return zlib.crc32(f"cecchini-2023/{claim}".encode()) + add


def list_files():
    with fsspec.open(BASE + "?limit=500") as f:
        return json.loads(f.read())["objects"]


def read(name, variables=None):
    """A file of the dataset, streamed into memory (MATLAB files as a dict)."""
    for attempt in range(4):
        try:
            with fsspec.open(f"{BASE}/{name}", "rb") as f:
                raw = f.read()
            break
        except Exception:
            if attempt == 3:
                raise
    if not name.endswith(".mat"):
        return raw
    return sio.loadmat(io.BytesIO(raw), simplify_cells=True, variable_names=variables)


def _table(name):
    m = read(name, [v + "_s" for v in VARS])
    out = []
    for h in range(3):
        g = lambda v: np.asarray(m[v + "_s"][h], float)
        ev = g("allEvents")
        d = pd.DataFrame(dict(
            subj=int(name[5:8]), nH=h, trial=np.arange(len(g("RT"))), order=g("OrderTask").astype(int),
            blk=g("block_withinH").astype(int), choice=g("choice"), decision=g("decision"),
            err=g("err_trial"), RT=g("RT"), MT=g("MT"), PF=g("Performance"), sL=g("Stimuli")[:, 0],
            sR=g("Stimuli")[:, 1], diff=g("TrialDiff"), mvOn=g("mvOn"), mvOff=g("mvOff")))
        for k in range(10):
            d[f"ev{k + 1}"] = ev[:, k]
        out.append(d)
    return pd.concat(out)


def load():
    """One row per trial, all participants."""
    names = [o["name"] for o in list_files() if o["name"].startswith("subj_")]
    with ThreadPoolExecutor(8) as pool:
        d = pd.concat(pool.map(_table, names), ignore_index=True)
    d["P"] = d.subj.map({s: i + 1 for i, s in enumerate(sorted(d.subj.unique()))})
    d["ep"] = d.trial // (d.nH + 1)
    d["TE"] = d.trial % (d.nH + 1) + 1
    d["dS"] = (1 - d["diff"]).round(2)
    d["dS"] = d.groupby(["nH", "ep"]).dS.transform("median")  # six aborted trials have no TrialDiff
    d["error"] = (d.err != 0) | (d.choice == 0) | d.choice.isna()
    d.loc[d.error, "decision"] = np.nan
    last = (d.TE == d.nH + 1).astype(float)
    d["optimal"] = np.where(d.error, np.nan, d.decision == last)
    # side shown first: the earlier of the two onsets (left is event 4, right is event 6)
    d["first"] = np.where(d.ev4 < d.ev6, -1.0, np.where(d.ev6 < d.ev4, 1.0, np.nan))
    # episode counters: within the horizon, through the session, within the block
    d["E_h"] = d.ep + 1
    d["E_b"] = d.groupby(["subj", "order"]).ep.transform(lambda x: x - x.min()) + 1
    size = d.groupby(["subj", "order"]).ep.nunique()
    before = size.groupby("subj").cumsum() - size
    d["E_s"] = d.E_b + before.reindex(pd.MultiIndex.from_frame(d[["subj", "order"]])).values
    return d


def floored(d):
    """Trials whose movement onset is at the end of the second stimulus (within 3 ms), 183 ms before the GO signal,
    and trials of blocks where more than a tenth are (behaviour.ipynb, tag finding-rt-floor)."""
    trial = (d.RT + d.ev8 - d[["ev5", "ev7"]].max(axis=1)).abs() <= 3
    share = trial[d.RT.notna()].groupby([d.subj, d.order]).mean()
    return trial, pd.MultiIndex.from_frame(d[["subj", "order"]]).isin(share[share > .1].index)


def episodes(d):
    e = d.groupby(["subj", "P", "nH", "ep"]).agg(
        order=("order", "first"), blk=("blk", "first"), dS=("dS", "first"), error=("error", "any"),
        optimal=("optimal", lambda x: float(x.eq(1).all())), PF=("PF", "last"),
        E_b=("E_b", "first"), E_s=("E_s", "first")).reset_index()
    return e


# ---------------------------------------------------------------- learning rule
HARD = {"a": "hard episodes removed first", "b": "hard episodes kept in place"}
ERR = {"a": "error episode not optimal", "b": "error episode left out"}
READINGS = [(h, r) for h in "ab" for r in "ab"]
ADOPTED = ("a", "b")


def learn_point(opt, dS, err, hard="a", error="a", rest=False):
    """Episodes before the rule is first met, or nan. 9 of the following 10, then 75% of the rest. When no
    episode is left after the 10 the paper does not say what holds; the rule is then met, or with `rest` not."""
    use = ~err if error == "b" else np.ones(len(opt), bool)
    easy = use & (dS > 0.011)
    ix = np.flatnonzero(easy if hard == "a" else use)
    for i in range(len(ix) - 9):
        w, r = ix[i:i + 10], ix[i + 10:]
        w, r = w[easy[w]], r[easy[r]]
        if len(w) and opt[w].mean() >= 0.9 - 1e-9 and (not rest if len(r) == 0 else opt[r].mean() >= 0.75):
            return float(ix[i])
    return np.nan


def block_learning(e, reading, rest=False):
    rows = []
    for (s, p, o), g in e.groupby(["subj", "P", "order"]):
        t = learn_point(g.optimal.values, g.dS.values, g.error.values, *reading, rest)
        rows.append((s, p, o, g.nH.iloc[0], g.blk.iloc[0], len(g), t))
    return pd.DataFrame(rows, columns="subj P order nH blk n tL".split())


def learners(t):
    return sorted(t[(t.nH > 0) & t.tL.notna()].subj.unique())


def session_learning(t, horizons=(1, 2)):
    """Episodes before the rule is first met in an nH 1 or 2 block; counted over `horizons`."""
    out = {}
    for s, g in t.sort_values("order").groupby("subj"):
        n, out[s] = 0, np.nan
        for r in g.itertuples():
            if r.nH > 0 and r.tL == r.tL:
                out[s] = n + r.tL
                break
            n += r.n if r.nH in horizons else 0
    return pd.Series(out)


def after_learning(e, t):
    """Mask of the episodes from the session's learning point on."""
    first = {}
    for s, g in t[(t.nH > 0) & t.tL.notna()].sort_values("order").groupby("subj"):
        first[s] = (g.order.iloc[0], g.tL.iloc[0])
    o = e.subj.map({s: v[0] for s, v in first.items()})
    k = e.subj.map({s: v[1] for s, v in first.items()})
    return (e.order > o) | ((e.order == o) & (e.E_b - 1 >= k))


# ---------------------------------------------------------------- strategies
def _runs(x):
    cut = np.flatnonzero(np.diff(x) != 0) + 1
    n = np.diff(np.r_[0, cut, len(x)])
    return np.repeat(n, n)


def strategy_shares(q, reading):
    """Shares of size, location and order for one participant's trials of one condition."""
    q = q[~q.error & q["first"].notna()]
    if not len(q):
        return np.full(3, np.nan)
    f = np.c_[q.decision, q.choice > 0, q.choice == q["first"]].astype(float)
    if reading == "a":
        dep = np.abs(f.mean(0) - 0.5)
        best = np.isclose(dep, dep.max())
        return best / best.sum()
    r = np.c_[_runs(f[:, 0]), _runs(f[:, 1]), _runs(f[:, 2])]
    best = r == r.max(1, keepdims=True)
    return (best / best.sum(1, keepdims=True)).mean(0)


# ---------------------------------------------------------------- mixed models
TERMS = ["Intercept", "TE", "nH", "E", "dS", "L1", "TE:nH", "TE:L1", "nH:L1", "E:L1", "dS:L1", "TE:nH:L1"]
BASE_TERMS = [0, 1, 2, 3, 4, 6]


def design(q, learn, E="E_h", te0=1, standard=False):
    """Fixed effects L*E + L*dS + L*nH*TE. TE is reversed; the last trial is `te0`. With `standard`, E and dS are
    standardised over the trials used, the scale on which the RT coefficients of Table 2 are printed (shown in
    behaviour.ipynb); this moves the L1 and intercept rows to the mean episode and dS and changes no slope test."""
    L = q.subj.isin(learn).values.astype(float)
    te = (q.nH + 1 - q.TE + te0).values.astype(float)
    nH, dS, ep = q.nH.values.astype(float), q.dS.values, q[E].values / 100.0
    if standard:
        dS, ep = (dS - dS.mean()) / dS.std(), (ep - ep.mean()) / ep.std()
    one = np.ones(len(q))
    X = np.c_[one, te, nH, ep, dS, L, te * nH, te * L, nH * L, ep * L, dS * L, te * nH * L]
    return X, np.c_[one, ep], pd.factorize(q.subj)[0]


@nb.njit(cache=True, nogil=True)
def _laplace(y, eta0, Z, start, l11, l21, l22, U):
    """Laplace log likelihood of a logistic model with a random intercept and slope per group."""
    tot = 0.0
    for g in range(len(start) - 1):
        a, b = start[g], start[g + 1]
        u0, u1 = U[g, 0], U[g, 1]
        for it in range(60):
            g0, g1, h00, h01, h11, ll = -u0, -u1, 1.0, 0.0, 1.0, -0.5 * (u0 * u0 + u1 * u1)
            for i in range(a, b):
                z0 = Z[i, 0] * l11 + Z[i, 1] * l21
                z1 = Z[i, 1] * l22
                eta = eta0[i] + z0 * u0 + z1 * u1
                p = 1.0 / (1.0 + np.exp(-eta))
                ll += y[i] * eta - (np.log1p(np.exp(eta)) if eta < 30 else eta)
                w = p * (1 - p)
                g0 += (y[i] - p) * z0
                g1 += (y[i] - p) * z1
                h00 += w * z0 * z0
                h01 += w * z0 * z1
                h11 += w * z1 * z1
            det = h00 * h11 - h01 * h01
            d0, d1 = (h11 * g0 - h01 * g1) / det, (h00 * g1 - h01 * g0) / det
            if abs(d0) + abs(d1) < 1e-9:
                break
            m = max(abs(d0), abs(d1))
            f = 1.0 if m < 3 else 3 / m
            u0 += f * d0
            u1 += f * d1
        U[g, 0], U[g, 1] = u0, u1
        tot += ll - 0.5 * np.log(det)
    return tot


class Fit:
    """Coefficients, covariance and tests of a mixed model."""

    def __init__(self, terms, beta, cov, n, converged, extra=None):
        self.terms, self.beta, self.cov, self.n = list(terms), beta, cov, n
        self.converged, self.extra = converged, extra or {}

    def test(self, **w):
        """Estimate, SE and p of a sum of terms, given as name=weight (':' written as '_')."""
        c = np.zeros(len(self.terms))
        for k, v in w.items():
            c[self.terms.index(k.replace("_", ":"))] = v
        est, se = c @ self.beta, np.sqrt(c @ self.cov @ c)
        return est, se, 2 * stats.t.sf(abs(est / se), self.n - len(self.terms))


def _logit_start(X, y):
    b = np.zeros(X.shape[1])
    for _ in range(30):
        p = 1 / (1 + np.exp(-X @ b))
        step = np.linalg.solve((X * (p * (1 - p))[:, None]).T @ X + 1e-6 * np.eye(len(b)), X.T @ (y - p))
        b += step
        if np.abs(step).max() < 1e-8:
            break
    return b


def glmm(y, X, Z, grp, terms):
    """Logistic mixed model, (1 + E | participant), by maximum (Laplace) likelihood."""
    o = np.argsort(grp, kind="stable")
    y, X, Z, grp = np.asarray(y, float)[o], X[o], Z[o], grp[o]
    start = np.r_[0, np.flatnonzero(np.diff(grp)) + 1, len(grp)].astype(np.int64)
    U = np.zeros((len(start) - 1, 2))
    # orthogonal columns for the optimiser; coefficients are mapped back after it
    Q, R = np.linalg.qr(X)
    Q, R = Q * np.sqrt(len(y)), R / np.sqrt(len(y))
    k = X.shape[1]

    def nll(v):
        val = _laplace(y, Q @ v[:k], Z, start, v[k], v[k + 1], v[k + 2], U)
        return -val if np.isfinite(val) else 1e12

    def grad(v, h=1e-5):
        g = np.empty(len(v))
        for i in range(len(v)):
            e = np.zeros(len(v))
            e[i] = h
            g[i] = (nll(v + e) - nll(v - e)) / (2 * h)
        return g

    v0 = np.r_[R @ _logit_start(X, y), 0.7, 0.0, 0.7]
    r = optimize.minimize(nll, v0, jac=grad, method="BFGS", options=dict(gtol=1e-2, maxiter=300))
    v, m = r.x, len(r.x)
    H = np.empty((m, m))
    for i in range(m):
        e = np.zeros(m)
        e[i] = 1e-3
        H[i] = (grad(v + e) - grad(v - e)) / 2e-3
    C = np.linalg.pinv((H + H.T) / 2)[:k, :k]
    Ri = np.linalg.inv(R)
    return Fit(terms, Ri @ v[:k], Ri @ C @ Ri.T, len(y), np.abs(grad(v)).max() < 0.1,
               dict(loglik=-r.fun, L=v[k:]))


def lmm(y, X, Z, grp, terms):
    """Linear mixed model, (1 + E | participant) or (1 | participant), by maximum likelihood."""
    y = np.asarray(y, float)
    k, n, G = X.shape[1], len(y), []
    for g in range(grp.max() + 1):
        i = grp == g
        A = np.c_[X[i], y[i]]
        G.append((A.T @ A, Z[i].T @ A, Z[i].T @ Z[i]))

    def parts(th):
        L = np.array([[th[0], 0], [th[1], th[2]]]) if Z.shape[1] == 2 else np.array([[th[0]]])
        S, ld = np.zeros((k + 1, k + 1)), 0.0
        for AA, ZA, ZZ in G:
            M = np.eye(len(L)) + L.T @ ZZ @ L
            W = L.T @ ZA
            S += AA - W.T @ np.linalg.solve(M, W)
            ld += np.linalg.slogdet(M)[1]
        b = np.linalg.solve(S[:k, :k], S[:k, k])
        rss = S[k, k] - S[:k, k] @ b
        return b, rss, S, ld

    def nll(th):
        _, rss, _, ld = parts(th)
        return 0.5 * (n * np.log(2 * np.pi * rss / n) + n + ld)

    best = min((optimize.minimize(nll, x0, method="Nelder-Mead",
                                  options=dict(xatol=1e-7, fatol=1e-8, maxiter=4000))
                for x0 in (([.5, 0, .5], [.2, -.1, .2]) if Z.shape[1] == 2 else ([.5], [2.]))), key=lambda r: r.fun)
    b, rss, S, _ = parts(best.x)
    return Fit(terms, b, rss / n * np.linalg.inv(S[:k, :k]), n, best.success,
               dict(loglik=-best.fun, L=best.x))


def fit_models(q, y, learn, E="E_h", family="logit"):
    """The full model, and one model per group (learners, non-learners)."""
    f = glmm if family == "logit" else lmm
    X, Z, g = design(q, learn, E)
    full = f(y, X, Z, g, TERMS)
    sep = {}
    for name, L in (("L", 1), ("N", 0)):
        i = X[:, 5] == L
        sep[name] = f(np.asarray(y)[i], X[i][:, BASE_TERMS], Z[i], pd.factorize(g[i])[0],
                      [TERMS[j] for j in BASE_TERMS])
    return full, sep


def linear_on_ds(tab):
    """tab: participants by dS levels. Slope, F, p of a linear regression, and with a random intercept."""
    x = np.tile(np.array(tab.columns, float), len(tab))
    y = tab.values.ravel()
    s = np.repeat(np.arange(len(tab)), tab.shape[1])
    ok = ~np.isnan(y)
    r = stats.linregress(x[ok], y[ok])
    F = (r.slope / r.stderr) ** 2
    X, one = np.c_[np.ones(ok.sum()), x[ok]], np.ones((ok.sum(), 1))
    m = lmm(y[ok], X, one, s[ok], ["Intercept", "dS"])
    est, se, p = m.test(dS=1)
    return dict(slope=r.slope, F=F, df=int(ok.sum() - 2), p=r.pvalue, ri_slope=est, ri_F=(est / se) ** 2, ri_p=p)


# ---------------------------------------------------------------- quantities the model is fitted to
def initial_bias(d, s, nH, blk, skip=True):
    """(1 + f) / 3 for each trial within episode (2.5.2): f is the share of larger choices in the first three
    episodes. `skip` leaves out episodes with an error trial before counting three."""
    q = d[(d.subj == s) & (d.nH == nH) & (d.blk == blk)]
    if skip:
        q = q[~q.groupby("ep").error.transform("any")]
    q = q[q.ep.isin(q.ep.unique()[:3])]
    return ((1 + q.groupby("TE").decision.mean()) / 3).values


def fit_targets(d, e, s, blk, reading):
    """What the fit of 2.5 compares for one participant: RTs of nH 0, visual discrimination at dS 0.01 over the
    last 80 trials of nH 0 without an error, and for one block of nH 1 the initial bias, the performance in the
    first five episodes (nan for an episode with an error) and the learning time (nan when not learned)."""
    z = d[(d.subj == s) & (d.nH == 0) & ~d.error].sort_values("trial")
    last = z.iloc[-80:]
    g = e[(e.subj == s) & (e.nH == 1) & (e.blk == blk)].sort_values("ep")
    return dict(rt=z.RT.values, vd=last[last.dS < 0.011].decision.mean(), phi0=initial_bias(d, s, 1, blk),
                pf5=np.where(g.error, np.nan, g.PF)[:5], pf5_zero=g.PF.values[:5].astype(float),
                tl=learn_point(g.optimal.values, g.dS.values, g.error.values, *reading) + 1)
