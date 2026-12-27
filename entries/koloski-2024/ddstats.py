"""Statistics for the tests of Koloski et al. (2024), as the claims file names them (N7, N9).

- `VarianceModel`: linear mixed model with independent random effects (variance components) and scaled-identity
  residuals, fitted by REML or ML, with Satterthwaite degrees of freedom for t and F tests, as SPSS MIXED and
  lmerTest compute them (the Methods name REML, the Satterthwaite approximation and the scaled identity).
- `two_way`: fixed-effects ANOVA of two factors with interaction.
- `fdr`: Benjamini-Hochberg adjusted p-values.
- the discounting models: negative log-likelihood and fits by truncated Newton from 20 starts (Methods).
"""

import numpy as np
import pandas as pd
from scipy import optimize, stats
from scipy.special import expit


def effect_columns(levels, values):
    """Sum-to-zero columns of a factor."""
    codes = np.array([levels.index(v) for v in values])
    out = np.zeros((len(codes), len(levels) - 1))
    for k in range(len(levels) - 1):
        out[codes == k, k] = 1
    out[codes == len(levels) - 1] = -1
    return out


def factorial(frame, factors):
    """Full factorial design in sum-to-zero coding. `factors` maps a column to its levels.

    Returns the matrix and, for each term, its columns, so that a type III test of a term is that its
    columns' coefficients are 0 (every cell must hold data).
    """
    blocks, terms = [np.ones((len(frame), 1))], {"Intercept": slice(0, 1)}
    position = 1
    pieces = {"": np.ones((len(frame), 1))}
    for name, levels in factors.items():
        e = effect_columns(list(levels), frame[name])
        for old, block in list(pieces.items()):
            new = np.einsum("ni,nj->nij", block, e).reshape(len(frame), -1)
            pieces[(old + ":" + name).strip(":")] = new
    for term in sorted((t for t in pieces if t), key=lambda t: t.count(":")):
        blocks.append(pieces[term])
        terms[term] = slice(position, position + pieces[term].shape[1])
        position += pieces[term].shape[1]
    return np.hstack(blocks), terms


class VarianceModel:
    """y = X b + sum over k of Z_k u_k + e, with u_k ~ N(0, s_k I) and e ~ N(0, s I)."""

    def __init__(self, y, X, groups, reml=True):
        """`groups` is a list with one entry per random effect: an array of labels (an intercept per label),
        or a pair (labels, x) for a random slope on x."""
        self.y, self.X, self.reml = np.asarray(y, float), np.asarray(X, float), reml
        self.n, self.p = self.X.shape
        z = []
        for g in groups:
            labels, x = g if isinstance(g, tuple) else (g, np.ones(self.n))
            z.append(pd.get_dummies(pd.Series(list(map(str, labels)))).to_numpy(float) * np.asarray(x)[:, None])
        self.which = np.concatenate([np.full(b.shape[1], k) for k, b in enumerate(z)]) if z else np.array([], int)
        self.k = len(z)
        Z = np.hstack(z)
        self.ZZ, self.ZX, self.Zy = Z.T @ Z, Z.T @ self.X, Z.T @ self.y
        self.XX, self.Xy, self.yy = self.X.T @ self.X, self.X.T @ self.y, self.y @ self.y
        self._fit()

    def _solve(self, theta):
        """Cross-products with V^-1 for theta = (residual variance, component variances)."""
        s, d = theta[0], np.sqrt(np.maximum(theta[1:], 0))[self.which]
        M = np.eye(len(d)) + d[:, None] * self.ZZ * d / s
        L = np.linalg.cholesky(M)
        A = np.linalg.solve(L, d[:, None] * self.ZX)
        b = np.linalg.solve(L, d * self.Zy)
        XVX = (self.XX - A.T @ A / s) / s
        XVy = (self.Xy - A.T @ b / s) / s
        yVy = (self.yy - b @ b / s) / s
        return XVX, XVy, yVy, self.n * np.log(s) + 2 * np.log(np.diag(L)).sum()

    def deviance(self, theta):
        """-2 log-likelihood (restricted when reml), constants included."""
        XVX, XVy, yVy, logdet = self._solve(theta)
        beta = np.linalg.solve(XVX, XVy)
        out = logdet + yVy - XVy @ beta
        if self.reml:
            return out + np.linalg.slogdet(XVX)[1] + (self.n - self.p) * np.log(2 * np.pi)
        return out + self.n * np.log(2 * np.pi)

    def _profile(self, ratios):
        """Deviance with the residual variance profiled out, for component / residual ratios."""
        XVX, XVy, yVy, logdet = self._solve(np.r_[1.0, ratios])
        rss = yVy - XVy @ np.linalg.solve(XVX, XVy)
        df = self.n - self.p if self.reml else self.n
        s = rss / df
        out = logdet + df * np.log(s) + (np.linalg.slogdet(XVX)[1] if self.reml else 0)
        return out, s

    def _fit(self):
        best = None
        for start in (0.05, 0.5, 2.0):
            r = optimize.minimize(lambda q: self._profile(q ** 2)[0], np.full(self.k, np.sqrt(start)),
                                  method="L-BFGS-B", bounds=[(0, None)] * self.k,
                                  options={"ftol": 1e-13, "gtol": 1e-8})
            if best is None or r.fun < best.fun:
                best = r
        ratios = best.x ** 2
        ratios[ratios < 1e-7] = 0
        s = self._profile(ratios)[1]
        self.theta = np.r_[s, ratios * s]
        XVX, XVy, _, _ = self._solve(self.theta)
        self.cov = np.linalg.inv(XVX)
        self.beta = self.cov @ XVy
        self.minus2ll = self.deviance(self.theta)
        self._theta_cov()

    def _theta_cov(self):
        """Covariance of the free variance parameters, from the Hessian of the deviance.

        A component estimated at 0 is held there, as SPSS does."""
        free = np.flatnonzero(self.theta > 0)
        h = 1e-3 * self.theta[free]

        def shifted(steps):
            t = self.theta.copy()
            t[free] = t[free] + steps
            return t

        q = len(free)
        H = np.empty((q, q))
        E = np.diag(h)
        f0 = self.minus2ll
        for i in range(q):
            H[i, i] = (self.deviance(shifted(E[i])) - 2 * f0 + self.deviance(shifted(-E[i]))) / h[i] ** 2
            for j in range(i):
                H[i, j] = H[j, i] = (self.deviance(shifted(E[i] + E[j])) - self.deviance(shifted(E[i] - E[j]))
                                     - self.deviance(shifted(E[j] - E[i])) + self.deviance(shifted(-E[i] - E[j]))
                                     ) / (4 * h[i] * h[j])
        self.A = 2 * np.linalg.inv(H)
        self.dcov = [(np.linalg.inv(self._solve(shifted(E[i]))[0]) - np.linalg.inv(self._solve(shifted(-E[i]))[0]))
                     / (2 * h[i]) for i in range(q)]

    def t_test(self, contrast):
        """Estimate, standard error, df, t and two-sided p of a contrast of the coefficients."""
        c = np.asarray(contrast, float)
        var = c @ self.cov @ c
        g = np.array([c @ d @ c for d in self.dcov])
        df = 2 * var ** 2 / (g @ self.A @ g)
        est = c @ self.beta
        t = est / np.sqrt(var)
        return {"estimate": est, "se": np.sqrt(var), "df": df, "t": t, "p": 2 * stats.t.sf(abs(t), df)}

    def f_test(self, columns):
        """F test that the coefficients of `columns` (a slice) are 0, with Satterthwaite df."""
        L = np.eye(self.p)[columns]
        q = len(L)
        value, vector = np.linalg.eigh(L @ self.cov @ L.T)
        rows = vector.T @ L
        F = np.sum((rows @ self.beta) ** 2 / value) / q
        df = np.array([2 * v ** 2 / (g @ self.A @ g) for v, g in
                       ((value[i], np.array([rows[i] @ d @ rows[i] for d in self.dcov])) for i in range(q))])
        if q == 1:
            ddf = df[0]
        else:
            E = np.sum(df[df > 2] / (df[df > 2] - 2))
            ddf = 2 * E / (E - q) if E > q else np.nan
        return {"F": F, "df1": q, "df2": ddf, "p": stats.f.sf(F, q, ddf)}

    def information(self, count_variances=True):
        """AIC and BIC. SPSS's REML criteria count the variance parameters only (and n - p in BIC); the
        usual ones for ML count the fixed effects too."""
        k = len(self.theta) + (0 if self.reml else self.p)
        n = self.n - self.p if self.reml else self.n
        return self.minus2ll + 2 * k, self.minus2ll + k * np.log(n)

    def r_squared(self):
        """Marginal and conditional R2 (Nakagawa and Schielzeth)."""
        fixed = np.var(self.X @ self.beta)
        random = self.theta[1:].sum()
        total = fixed + random + self.theta[0]
        return fixed / total, (fixed + random) / total

    def random_effects(self):
        """Predicted random effects (BLUPs), all components in order."""
        s, d = self.theta[0], self.theta[1:][self.which]
        M = np.eye(len(d)) + self.ZZ * d / s
        return d * np.linalg.solve(M.T, (self.Zy - self.ZX @ self.beta) / s)


def two_way(frame, y, a, b, interaction=True, extra=None):
    """Fixed-effects ANOVA. Type III when every cell holds data, by comparison of models otherwise (type II).

    `extra` is a further factor without interactions (a block)."""
    d = frame.dropna(subset=[y])
    la, lb = sorted(d[a].unique()), sorted(d[b].unique())
    A, B = effect_columns(la, d[a]), effect_columns(lb, d[b])
    AB = np.einsum("ni,nj->nij", A, B).reshape(len(d), -1)
    block = effect_columns(sorted(d[extra].unique()), d[extra]) if extra else np.empty((len(d), 0))
    one, v = np.ones((len(d), 1)), d[y].to_numpy(float)
    filled = d.groupby([a, b]).ngroups

    def rss(*parts):
        X = np.hstack([one, block, *parts])
        coef, _, rank, _ = np.linalg.lstsq(X, v, rcond=None)
        return np.sum((v - X @ coef) ** 2), rank

    full, rank = rss(A, B, AB) if interaction else rss(A, B)
    dfe = len(d) - rank
    complete = filled == len(la) * len(lb)
    out = {"n": len(d), "cells": filled, "df_error": dfe, "ss_error": full, "type": "III" if complete else "II"}
    if interaction and complete:
        tests = {a: ((B, AB), full, rank), b: ((A, AB), full, rank), a + ":" + b: ((A, B), full, rank)}
    else:
        add, r_add = rss(A, B)
        tests = {a: ((B,), add, r_add), b: ((A,), add, r_add)}
        if interaction:
            tests[a + ":" + b] = ((A, B), full, rank)
    for name, (parts, larger, r1) in tests.items():
        ss, r0 = rss(*parts)
        df = r1 - r0
        F = (ss - larger) / df / (full / dfe)
        out[name] = {"F": F, "df1": df, "df2": dfe, "p": stats.f.sf(F, df, dfe),
                     "partial_eta2": (ss - larger) / (ss - larger + full)}
    return out


def _row(factors, **values):
    return factorial(pd.DataFrame([values]), factors)[0][0]


def model_1(table, bands, subject_intercept=False):
    """Model 1 of N7: band x trial type on lOFC power, with subject-by-band and session effects."""
    factors = {"band": list(bands), "choice": [2, 4]}
    X, terms = factorial(table, factors)
    m = VarianceModel(table.z, X, [table.rat + table.band, table.path] + ([table.rat] if subject_intercept else []))
    out = {t: m.f_test(terms[t]) for t in ("choice", "band", "band:choice")}
    out["pairs"] = {b: m.t_test(_row(factors, band=b, choice=4) - _row(factors, band=b, choice=2)) for b in bands}
    return out


def model_2(table, delays, sites, session=True):
    """Model 2 of N7: delay x trial type x electrode on beta power, with subject and session effects (without the
    latter when `session` is false, a variant). The pairwise comparisons are those of lOFC. `lofc` holds the F tests of a model of lOFC alone."""
    factors = {"delay": list(delays), "choice": [2, 4], "site": list(sites)}
    X, terms = factorial(table, factors)
    m = VarianceModel(table.z, X, [table.rat, table.path] if session else [table.rat])
    out = {t: m.f_test(c) for t, c in terms.items() if t != "Intercept"}
    out["pairs"] = {d: m.t_test(_row(factors, delay=d, choice=4, site="lOFC")
                                - _row(factors, delay=d, choice=2, site="lOFC")) for d in delays}
    one = table[table.site == "lOFC"]
    X, terms = factorial(one, {"delay": list(delays), "choice": [2, 4]})
    m = VarianceModel(one.z, X, [one.rat, one.path])
    out["lofc"] = {t: m.f_test(c) for t, c in terms.items() if t != "Intercept"}
    return out


def slopes(x, y, covariates=None):
    """Least-squares slope of y on each column of x, with its p-value."""
    out = []
    for column in np.asarray(x, float).T:
        X = np.column_stack([np.ones(len(column)), column] + ([covariates] if covariates is not None else []))
        coef, _, rank, _ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X @ coef
        df = len(y) - rank
        se = np.sqrt(e @ e / df * np.linalg.inv(X.T @ X)[1, 1])
        out.append((coef[1], 2 * stats.t.sf(abs(coef[1] / se), df)))
    return np.array(out).T


def fdr(p):
    """Benjamini-Hochberg adjusted p-values."""
    p = np.asarray(p, float)
    order = np.argsort(p)
    q = p[order] * len(p) / np.arange(1, len(p) + 1)
    out = np.empty(len(p))
    out[order] = np.minimum(np.minimum.accumulate(q[::-1])[::-1], 1)
    return out


# --- discounting models (N9) -----------------------------------------------------------------------

MODELS = ("exponential", "hyperbolic", "linear")


def model_delay(delay):
    """The 0.5 s sessions have D = 0 (Methods, Computational Modeling)."""
    return 0.0 if delay == 0.5 else float(delay)


def subjective_value(model, k, D, R=30.0):
    D = np.asarray(D, float)
    if model == "exponential":
        return R * np.exp(-k * D)
    if model == "hyperbolic":
        return R / (1 + k * D)
    return R * (1 - k * D)


def nll(params, model, D, large, small):
    """Negative log-likelihood of `large` and `small` choice counts at delays D under the softmax, and its
    gradient."""
    k, beta = params
    v = subjective_value(model, k, D)
    slope = {"exponential": -D * v, "hyperbolic": -D * v ** 2 / 30.0, "linear": -30.0 * D}[model]
    x = beta * (v - 10.0)
    dx = -large * expit(-x) + small * expit(x)
    return (float(np.sum(large * np.logaddexp(0, -x) + small * np.logaddexp(0, x))),
            np.array([np.sum(dx * beta * slope), np.sum(dx * (v - 10.0))]))


def fit_subject(model, D, large, small, rng, starts=20, k_max=None):
    """Best of `starts` truncated-Newton fits, k and beta at or above 0 (a standard choice). Starting
    points are uniform over 0 to 1 for both (over 0 to `k_max` for k where that is lower), a standard choice as the paper
    gives none. `k_max` is an upper bound on k, used for variants only."""
    D = np.asarray(D, float)
    best, values = None, []
    for k0, b0 in rng.uniform(0, 1, (starts, 2)) * [min(1, k_max or 1), 1]:
        r = optimize.minimize(nll, [k0, b0], args=(model, D, large, small), method="TNC", jac=True,
                              bounds=[(0, k_max), (0, None)], options={"maxfun": 2000})
        values.append(r.fun)
        if np.isfinite(r.fun) and (best is None or r.fun < best.fun):
            best = r
    return {"k": best.x[0], "beta": best.x[1], "nll": best.fun, "n": float(np.sum(large + small)),
            "hits": int(np.sum(np.array(values) < best.fun + 0.01))}


def aicc(fit):
    """Corrected AIC of a two-parameter fit."""
    return 2 * fit["nll"] + 4 + 12 / (fit["n"] - 3)


def choice_probability(k, beta, D):
    """Softmax probability of the large reward under the exponential model."""
    return expit(beta * (subjective_value("exponential", k, D) - 10.0))


def recover(task):
    """Parameter recovery: task is (list of (k, beta, delays, trials), seed, starts, upper bound on k). Simulates and
    refits each."""
    sets, seed, starts, k_max = task
    rng, out = np.random.default_rng(seed), []
    for k, beta, D, n in sets:
        large = rng.binomial(n.astype(int), choice_probability(k, beta, D))
        f = fit_subject("exponential", D, large, n - large, rng, starts=starts, k_max=k_max)
        out.append((k, f["k"], beta, f["beta"]))
    return np.array(out)
