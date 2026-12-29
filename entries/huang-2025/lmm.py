"""The paper's tests T1 and T2 for Huang et al. (2025): mixed models with a case bootstrap.

Written from the repository's R code (EdnaHuang/SubnetworkAssembley2024 at commit 28e1b6d,
Statistical_Script_Data): Develop_Function_20230219.R (T1), WT_Dlx_GsDREADD_Function_20230211_caseboot.R
(T2) and VGAT_Syt2_Function_20230319.R (Figure S9). The steps are those of `model_select`,
`case_bootstrap` and `lm_bootstrap` there:

1. y ~ a + sex + layer + (1 | subject) + (1 | subject:location) by REML. When the fit is singular
   (lme4's isSingular, a relative standard deviation below 1e-4) the subject:location intercept is
   dropped, then the subject intercept, which leaves a linear model.
2. The lowest AIC of eight nested models (maximum likelihood, as anova() refits them).
3. Comparisons with the simplest and the full model, by Kenward-Roger F tests (pbkrtest::KRmodcomp)
   for mixed models and F tests for linear models.
4. 10,000 bootstrap replicates of the selected model: subjects resampled and the mixed model refitted
   by REML in each (lmeresampler, resample = c(TRUE, FALSE, FALSE)); rows resampled for a linear
   model (simpleboot::lm.boot, rows = TRUE).
5. Contrasts of cell predictions, p = 2 (1 - pd).

The REML and ML criteria are lme4's profiled ones, minimized here over the two relative standard
deviations by a bounded search from several starts, so no fit fails with an optimizer error.
The random seed of each test is fixed (a standard choice).
"""

import itertools

import numba as nb
import numpy as np
import pandas as pd
from scipy.stats import f as fdist

FACTORS_T1 = ("age", "sex", "layer")
FACTORS_T2 = ("cno", "sex", "layer")
SINGULAR = 1e-4  # lme4's isSingular tolerance


# ---------------------------------------------------------------- designs

def _dummies(d, col, levels):
    return np.column_stack([(d[col].values == lv).astype(float) for lv in levels[1:]])


def _inter(A, B):
    return np.column_stack([A[:, i] * B[:, j] for i in range(A.shape[1]) for j in range(B.shape[1])])


TERMS = {0: "", 1: "layer:sex", 2: "a:sex", 3: "a:layer", 4: "layer:sex + a:sex", 5: "layer:sex + a:layer",
         6: "a:sex + a:layer", 7: "all interactions"}


def design(d, factors, levels, model):
    """Design matrix of one of the eight models of model_select (treatment coding)."""
    a, s, l = (_dummies(d, f, levels[f]) for f in factors)
    parts = [np.ones((len(d), 1)), a, s, l]
    if model in (1, 4, 5, 7):
        parts.append(_inter(l, s))
    if model in (2, 4, 6, 7):
        parts.append(_inter(a, s))
    if model in (3, 5, 6, 7):
        parts.append(_inter(a, l))
    if model == 7:
        parts.append(_inter(_inter(a, s), l))
    return np.column_stack(parts)


def model_name(factors, model):
    t = TERMS[model].replace("a:", factors[0] + ":")
    return " + ".join(factors) + (" + " + t if t else "")


# ---------------------------------------------------------------- the profiled criterion

@nb.njit(cache=True)
def _dev(t1, t2, w, XX, gs, gm, gx, ns, reml, A, u, beta):
    """-2 log likelihood (up to a constant) at relative SDs t1 (subject) and t2 (subject:location),
    with subject weights w (copies of each subject). XX (S, q, q) and gx (G, q) hold y as the last
    column. Returns the criterion; beta and A[-1, -1] (residual sum of squares) are filled."""
    S, q = XX.shape[0], XX.shape[1]
    p = q - 1
    g1, g2 = t1 * t1, t2 * t2
    A[:] = 0
    logdet, n = 0.0, 0.0
    g, G = 0, len(gs)
    for s in range(S):
        if w[s] == 0:
            while g < G and gs[g] == s:
                g += 1
            continue
        for i in range(q):
            for j in range(i + 1):
                A[i, j] += w[s] * XX[s, i, j]
        n += w[s] * ns[s]
        u[:] = 0
        tot = 0.0
        while g < G and gs[g] == s:
            r = 1 + gm[g] * g2
            c = g2 / r
            logdet += w[s] * np.log(r)
            tot += gm[g] / r
            for i in range(q):
                u[i] += gx[g, i] / r
                for j in range(i + 1):
                    A[i, j] -= w[s] * c * gx[g, i] * gx[g, j]
            g += 1
        r = 1 + g1 * tot
        logdet += w[s] * np.log(r)
        k = g1 / r
        for i in range(q):
            for j in range(i + 1):
                A[i, j] -= w[s] * k * u[i] * u[j]
    # Cholesky in place
    ldx = 0.0
    for i in range(q):
        d0 = A[i, i]
        for j in range(i + 1):
            v = A[i, j]
            for m in range(j):
                v -= A[i, m] * A[j, m]
            if i == j:
                if i < p and v <= 1e-10 * max(d0, 1e-300):
                    return np.nan
                A[i, i] = np.sqrt(max(v, 1e-300))
            else:
                A[i, j] = v / A[j, j]
        if i < p:
            ldx += 2 * np.log(A[i, i])
    rss = A[p, p] ** 2
    for i in range(p - 1, -1, -1):
        v = A[p, i]
        for m in range(i + 1, p):
            v -= A[m, i] * beta[m]
        beta[i] = v / A[i, i]
    if reml:
        return logdet + ldx + (n - p) * np.log(rss)
    return logdet + n * np.log(rss)


@nb.njit(cache=True)
def _search(w, XX, gs, gm, gx, ns, reml, nre, x0, y0, step, A, u, beta):
    """Compass search with step halving over relative SDs >= 0, from (x0, y0)."""
    x, y = x0, (y0 if nre == 2 else 0.0)
    f = _dev(x, y, w, XX, gs, gm, gx, ns, reml, A, u, beta)
    if np.isnan(f):
        return np.nan, x, y
    while step > 2e-5:
        moved = False
        for k in range(4 if nre == 2 else 2):
            xn, yn = x, y
            if k == 0:
                xn = x + step
            elif k == 1:
                xn = max(0.0, x - step)
            elif k == 2:
                yn = y + step
            else:
                yn = max(0.0, y - step)
            if xn == x and yn == y:
                continue
            fn = _dev(xn, yn, w, XX, gs, gm, gx, ns, reml, A, u, beta)
            if fn < f - 1e-12:
                x, y, f, moved = xn, yn, fn, True
        if moved:
            step *= 1.5
        else:
            step *= 0.4
    f = _dev(x, y, w, XX, gs, gm, gx, ns, reml, A, u, beta)
    return f, x, y


@nb.njit(cache=True, parallel=True)
def _boot_mixed(W, XX, gs, gm, gx, ns, nre, x0, y0):
    B, q = W.shape[0], XX.shape[1]
    out = np.full((B, q - 1), np.nan)
    for b in nb.prange(B):
        A, u, beta = np.empty((q, q)), np.empty(q), np.empty(q - 1)
        f, x, y = _search(W[b], XX, gs, gm, gx, ns, True, nre, x0, y0, 0.2, A, u, beta)
        if not np.isnan(f):
            out[b] = beta
    return out


class Fit:
    """A mixed model with nre random intercepts (2 subject and subject:location, 1 subject)."""

    def __init__(self, X, y, subject, location, nre, reml=True):
        self.X, self.y, self.nre = X, np.asarray(y, float), nre
        self.subjects, sc = np.unique(subject, return_inverse=True)
        self.sc = sc
        key = pd.DataFrame({"s": sc, "l": np.asarray(location)})
        self.gc = key.groupby(["s", "l"], sort=True).ngroup().values
        G = self.gc.max() + 1
        Xy = np.column_stack([X, self.y])
        self.gm = np.bincount(self.gc).astype(float)
        self.gs = np.array([sc[self.gc == g][0] for g in range(G)])
        self.gx = np.array([Xy[self.gc == g].sum(0) for g in range(G)])
        self.XX = np.array([Xy[sc == s].T @ Xy[sc == s] for s in range(len(self.subjects))])
        self.ns = np.bincount(sc).astype(float)
        q = Xy.shape[1]
        w = np.ones(len(self.subjects))
        best = (np.inf, 0, 0)
        for x0, y0 in ((0.0, 0.0), (0.5, 0.5), (1.5, 0.2), (0.2, 1.5)):
            A, u, beta = np.empty((q, q)), np.empty(q), np.empty(q - 1)
            r = _search(w, self.XX, self.gs, self.gm, self.gx, self.ns, reml, nre, x0, y0, 0.5, A, u, beta)
            if r[0] < best[0] - 1e-9:
                best = r
                self.beta, rss = beta.copy(), A[-1, -1] ** 2
        self.dev, self.t1, self.t2 = best
        n, p = X.shape
        self.s2 = rss / (n - p if reml else n)
        self.loglik = -0.5 * (self.dev + n * (1 + np.log(2 * np.pi / n))) if not reml else np.nan
        self.aic = -2 * self.loglik + 2 * (p + nre + 1) if not reml else np.nan

    def singular(self):
        return min(self.t1, self.t2 if self.nre == 2 else np.inf) < SINGULAR


def kenward_roger(fit, L):
    """Kenward-Roger F test of L beta = 0 in a REML fit (pbkrtest::KRmodcomp and vcovAdj)."""
    X, n = fit.X, len(fit.y)
    Z = [(fit.sc[:, None] == fit.sc[None]).astype(float)]
    gam = [fit.s2 * fit.t1 ** 2]
    if fit.nre == 2:
        Z.append((fit.gc[:, None] == fit.gc[None]).astype(float))
        gam.append(fit.s2 * fit.t2 ** 2)
    Z.append(np.eye(n))
    gam.append(fit.s2)
    V = sum(g * z for g, z in zip(gam, Z))
    Vi = np.linalg.inv(V)
    Phi = np.linalg.inv(X.T @ Vi @ X)
    TT = Vi @ X
    H = [z @ Vi for z in Z]
    O = [h @ X for h in H]
    P = [-(o.T @ TT) for o in O]
    r = len(Z)
    Q = [[O[i].T @ Vi @ O[j] for j in range(r)] for i in range(r)]
    IE = np.empty((r, r))
    for i in range(r):
        for j in range(r):
            IE[i, j] = np.sum(H[i] * H[j].T) - 2 * np.sum(Phi * Q[i][j]) + np.sum((Phi @ P[i]) * (P[j] @ Phi))
    W = 2 * np.linalg.pinv((IE + IE.T) / 2)
    U = sum(W[i, j] * (Q[i][j] - P[i] @ Phi @ P[j]) for i in range(r) for j in range(r))
    PhiA = Phi + 2 * Phi @ U @ Phi
    Th = L.T @ np.linalg.solve(L @ Phi @ L.T, L)
    M = [Th @ Phi @ p @ Phi for p in P]
    A1 = sum(W[i, j] * np.trace(M[i]) * np.trace(M[j]) for i in range(r) for j in range(r))
    A2 = sum(W[i, j] * np.sum(M[i] * M[j].T) for i in range(r) for j in range(r))
    q = len(L)
    B = (A1 + 6 * A2) / (2 * q)
    g = ((q + 1) * A1 - (q + 4) * A2) / ((q + 2) * A2)
    c1, c2, c3 = (v / (3 * q + 2 * (1 - g)) for v in (g, q - g, q + 2 - g))
    rho = ((1 - A2 / q) / (1 - c2 * B)) ** 2 * (1 + c1 * B) / (1 - c3 * B) / q
    ddf = 4 + (q + 2) / (q * rho - 1)
    scale = 1.0 if abs(ddf - 2) < 1e-2 else ddf * (1 - A2 / q) / (ddf - 2)
    b = L @ fit.beta
    F = scale * float(b @ np.linalg.solve(L @ PhiA @ L.T, b)) / q
    return {"F": F, "df": q, "ddf": float(ddf), "p": float(fdist.sf(F, q, ddf))}


def _restriction(big, small):
    """L with L beta = 0 giving the smaller model: the columns of big outside the span of small."""
    n0 = small.shape[1]
    cols = [j for j in range(big.shape[1]) if np.linalg.norm(
        big[:, j] - small @ np.linalg.lstsq(small, big[:, j], rcond=None)[0]) > 1e-8]
    assert len(cols) == big.shape[1] - n0
    return np.eye(big.shape[1])[cols]


def _ols(X, y):
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    return beta, float(((y - X @ beta) ** 2).sum())


# ---------------------------------------------------------------- model_select and the bootstrap

def structure_of(X, y, subject, location):
    """Random structure of model_select, with the relative variances found on the way."""
    f2 = Fit(X, y, subject, location, 2)
    trail = {"subject/residual": f2.t1 ** 2, "location/residual": f2.t2 ** 2}
    if not f2.singular():
        return 2, trail
    f1 = Fit(X, y, subject, location, 1)
    trail["subject/residual, subject only"] = f1.t1 ** 2
    return (0, trail) if f1.singular() else (1, trail)


NAMES = {2: "subject+location", 1: "subject", 0: "linear model"}


def select_model(df, y, factors, levels):
    d = df.dropna(subset=[y]).reset_index(drop=True)
    v = d[y].astype(float).values
    Xs = [design(d, factors, levels, k) for k in range(8)]
    sub, loc = d.subject.values, d.location.values
    nre, trail = structure_of(Xs[0], v, sub, loc)
    n = len(v)
    if nre:
        aic = [Fit(X, v, sub, loc, nre, reml=False).aic for X in Xs]
    else:
        aic = [n * (np.log(2 * np.pi * _ols(X, v)[1] / n) + 1) + 2 * (X.shape[1] + 1) for X in Xs]
    best = int(np.argmin(aic))

    def p(big, small):
        if nre:
            return kenward_roger(Fit(Xs[big], v, sub, loc, nre), _restriction(Xs[big], Xs[small]))["p"]
        r1, r0 = _ols(Xs[big], v)[1], _ols(Xs[small], v)[1]
        a, b = Xs[big].shape[1] - Xs[small].shape[1], n - Xs[big].shape[1]
        return float(fdist.sf((r0 - r1) / a / (r1 / b), a, b))

    if best in (0, 7):
        chosen = 7 if p(7, 0) < 0.05 else 0
    else:
        p1, p2 = p(7, best), p(best, 0)
        if p1 > 0.05 and p2 < 0.05:
            chosen = best
        elif p1 < 0.05 and p2 < 0.05:
            chosen = 7
        elif p1 > 0.05 and p2 > 0.05:
            chosen = 0
        else:
            chosen = 7 if p(7, 0) < 0.05 else 0
    return {"data": d, "y": y, "X": Xs[chosen], "model": chosen, "aic_best": best, "nre": nre, "trail": trail,
            "formula": model_name(factors, chosen), "structure": NAMES[nre], "factors": factors, "levels": levels}


def bootstrap(sel, G, B=10000, seed=0, resample=None):
    """Predictions at the rows of G for the full data and for B replicates. `resample` is "subjects"
    (the paper's for mixed models) or "rows" (the paper's for linear models)."""
    X, v = sel["X"], sel["data"][sel["y"]].astype(float).values
    rng = np.random.default_rng(seed)
    resample = resample or ("subjects" if sel["nre"] else "rows")
    p = X.shape[1]
    if sel["nre"]:
        f = Fit(X, v, sel["data"].subject.values, sel["data"].location.values, sel["nre"])
        S = len(f.subjects)
        W = np.stack([np.bincount(rng.integers(0, S, S), minlength=S) for _ in range(B)]).astype(float)
        betas = _boot_mixed(W, f.XX, f.gs, f.gm, f.gx, f.ns, f.nre, f.t1, f.t2)
        return G @ f.beta, betas @ G.T
    beta, _ = _ols(X, v)
    unit = np.arange(len(v)) if resample == "rows" else np.unique(sel["data"].subject.values, return_inverse=True)[1]
    S = unit.max() + 1
    XX, Xy = np.zeros((S, p * p)), np.zeros((S, p))
    np.add.at(XX, unit, (X[:, :, None] * X[:, None, :]).reshape(len(v), -1))
    np.add.at(Xy, unit, X * v[:, None])
    betas = np.full((B, p), np.nan)
    for i in range(0, B, 1000):
        c = np.stack([np.bincount(rng.integers(0, S, S), minlength=S) for _ in range(min(1000, B - i))]).astype(float)
        A, b = (c @ XX).reshape(-1, p, p), c @ Xy
        ok = np.linalg.cond(A) < 1e10
        betas[i:i + len(c)][ok] = np.linalg.solve(A[ok], b[ok][..., None])[..., 0]
    return G @ beta, betas @ G.T


def run_test(df, y, factors, levels, B=10000, seed=0, resample=None):
    """T1 (factors age, sex, layer) or T2 (cno, sex, layer) on the per-dataset values y."""
    sel = select_model(df, y, factors, levels)
    grid = pd.DataFrame(list(itertools.product(*[levels[f] for f in factors])), columns=list(factors))
    est, boot = bootstrap(sel, design(grid, factors, levels, sel["model"]), B, seed, resample)
    return {"sel": sel, "grid": grid, "est": est, "boot": boot, "dropped": int(np.isnan(boot[:, 0]).sum()),
            "n": len(sel["data"]), "n_subjects": sel["data"].subject.nunique()}


def summary(est, bt):
    bt = bt[np.isfinite(bt)]
    pd_ = max(np.mean(bt > 0), np.mean(bt < 0))
    return {"estimate": float(est), "lo": float(np.percentile(bt, 2.5)), "hi": float(np.percentile(bt, 97.5)),
            "p": float(2 * (1 - pd_))}


def contrast(r, a, b):
    """Cell a minus cell b (dicts of factor levels): estimate, 95% percentile interval, p."""
    def row(cond):
        m = np.ones(len(r["grid"]), bool)
        for k, v in cond.items():
            m &= r["grid"][k].values == v
        assert m.sum() == 1
        return int(np.where(m)[0][0])
    i, j = row(a), row(b)
    return summary(r["est"][i] - r["est"][j], r["boot"][:, i] - r["boot"][:, j])
