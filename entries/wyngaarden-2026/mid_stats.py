"""Group statistics of Wyngaarden et al. (2026). Letters refer to the shared methods of claims/wyngaarden-2026.yaml.

- rm_anova, tukey: one-way repeated-measures ANOVA and all pairs with Tukey's HSD on the pooled error (A).
- decile_score: the reward sensitivity score of composite_scores.m (Q); MATLAB's prctile is numpy's "hazen".
- contrast: contrast of first-level estimates, two runs combined with fixed effects (F), as z.
- term, slopes: least squares models, and simple slopes at 100 moderator values with normal p (J).
"""
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import special, stats

CONDITIONS = ["LG", "SG", "N", "SL", "LL"]
COLUMN = {"LG": 0, "SG": 1, "LL": 2, "SL": 3, "HIT": 4, "MISS": 5, "N": 6}  # order of the task regressors


def weights(**w):
    v = np.zeros(7)
    for k, x in w.items():
        v[COLUMN[k]] = x
    return v


def t_to_z(t, dof):
    return -np.sign(t) * special.ndtri(special.stdtr(dof, -np.abs(t)))


def contrast(fits, w):
    """Estimate and z per voxel of contrast w; `fits` has one (betas, covariances, dof) per run."""
    c = np.stack([B @ w for B, _, _ in fits])
    v = np.stack([np.einsum("i,vij,j->v", w, C, w) for _, C, _ in fits])
    var = 1 / (1 / v).sum(0)
    cope = (c / v).sum(0) * var
    return cope, t_to_z(cope / np.sqrt(var), sum(d for *_, d in fits))


def rm_anova(Y):
    Y = np.asarray(Y, float)
    n, k = Y.shape
    resid = Y - Y.mean(0) - Y.mean(1, keepdims=True) + Y.mean()
    d1, d2 = k - 1, (k - 1) * (n - 1)
    mse = (resid ** 2).sum() / d2
    F = n * ((Y.mean(0) - Y.mean()) ** 2).sum() / d1 / mse
    return dict(F=F, df1=d1, df2=d2, p=stats.f.sf(F, d1, d2), mse=mse)


def tukey(Y, names=CONDITIONS):
    Y = np.asarray(Y, float)
    n, k = Y.shape
    a = rm_anova(Y)
    se = np.sqrt(2 * a["mse"] / n)
    half = stats.studentized_range.ppf(0.95, k, a["df2"]) / np.sqrt(2) * se
    rows = []
    for i in range(k):
        for j in range(i + 1, k):
            d = Y[:, i].mean() - Y[:, j].mean()
            p = stats.studentized_range.sf(abs(d / se) * np.sqrt(2), k, a["df2"])
            rows.append((f"{names[i]}-{names[j]}", d, d / se, p, d - half, d + half))
    return pd.DataFrame(rows, columns=["pair", "diff", "t", "p_tukey", "ci_low", "ci_high"]).set_index("pair")


def decile_score(bas, sr):
    z = lambda v: (v - v.mean()) / v.std()
    x = (z(bas) + z(sr)).sort_index()
    cuts = np.percentile(x, np.arange(10, 100, 10), method="hazen")
    d = 1 + np.searchsorted(cuts, x.values, side="right")
    return pd.Series(d - d.mean(), x.index)


def term(formula, df, name):
    r = smf.ols(formula, df).fit()
    return dict(b=r.params[name], se=r.bse[name], t=r.tvalues[name], p=r.pvalues[name]), r


def slopes(r, x, m, values):
    """Simple slope of x over the moderator m (Johnson-Neyman), 100 points over its observed range."""
    g = np.linspace(values.min(), values.max(), 100)
    V, k = r.cov_params(), f"{x}:{m}"
    s = r.params[x] + g * r.params[k]
    se = np.sqrt(V.loc[x, x] + g ** 2 * V.loc[k, k] + 2 * g * V.loc[x, k])
    return pd.DataFrame({"moderator": g, "slope": s, "se": se, "p": 2 * stats.norm.sf(np.abs(s / se))})
