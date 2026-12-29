"""The tests the paper ran in Prism (Methods, Statistical analysis), written out with numpy and scipy.

Repeated-measures ANOVA has the Geisser-Greenhouse correction; its multiple comparisons are paired t-tests on the
pair's own differences with Sidak's correction, as Prism does when sphericity is not assumed (the paper's
t(39) for each pair shows this). Dunn's comparisons after a Friedman test use rank sums with a Bonferroni factor.
"""
from __future__ import annotations

from itertools import combinations

import numpy as np
from scipy import stats


def sidak(p, m):
    return 1 - (1 - np.asarray(p)) ** m


def paired(a, b) -> dict:
    a, b = np.asarray(a), np.asarray(b)
    r = stats.ttest_rel(a, b)
    return dict(diff=float((a - b).mean()), t=float(r.statistic), df=len(a) - 1, p=float(r.pvalue))


def unpaired(a, b) -> dict:
    r = stats.ttest_ind(a, b)
    return dict(diff=float(np.mean(a) - np.mean(b)), t=float(r.statistic), df=len(a) + len(b) - 2, p=float(r.pvalue))


def rm_anova(Y, names) -> dict:
    """One-way repeated measures over the columns of Y (subjects by conditions)."""
    n, k = Y.shape
    m = Y.mean()
    ss_c = n * ((Y.mean(0) - m) ** 2).sum()
    ss_e = ((Y - Y.mean(0) - Y.mean(1, keepdims=True) + m) ** 2).sum()
    F = (ss_c / (k - 1)) / (ss_e / ((n - 1) * (k - 1)))
    C = np.eye(k) - 1 / k
    S = C @ np.cov(Y.T) @ C
    eps = np.trace(S) ** 2 / ((k - 1) * (S ** 2).sum())
    d1, d2 = eps * (k - 1), eps * (k - 1) * (n - 1)
    pairs = {}
    for i, j in combinations(range(k), 2):
        r = paired(Y[:, i], Y[:, j])
        r["p_sidak"] = float(sidak(r["p"], k * (k - 1) // 2))
        pairs[f"{names[i]}-{names[j]}"] = r
    return dict(F=float(F), df=(round(float(d1), 2), round(float(d2), 2)), p=float(stats.f.sf(F, d1, d2)), pairs=pairs)


def friedman_dunn(Y, names) -> dict:
    n, k = Y.shape
    chi, p = stats.friedmanchisquare(*Y.T)
    R = np.apply_along_axis(stats.rankdata, 1, Y).sum(0)
    se = np.sqrt(n * k * (k + 1) / 6)
    pairs = {f"{names[i]}-{names[j]}": float(min(1, k * (k - 1) / 2 * 2 * stats.norm.sf(abs(R[i] - R[j]) / se)))
             for i, j in combinations(range(k), 2)}
    return dict(chi2=float(chi), p=float(p), dunn=pairs)


def mixed_2x2(within, group) -> dict:
    """Two-way design, a factor of two levels within session (columns) and two groups of sessions. With two levels
    the group effect is a t-test on session means and the interaction a t-test on session differences, F = t squared."""
    g = np.asarray(group, bool)
    out = {}
    for name, v in (("region", within.mean(1)), ("interaction", within[:, 0] - within[:, 1])):
        r = stats.ttest_ind(v[~g], v[g])
        out[name] = dict(F=float(r.statistic ** 2), df=(1, len(g) - 2), p=float(r.pvalue))
    return out


def show(r: dict) -> str:
    def f(v):
        if isinstance(v, dict):
            return "{" + show(v) + "}"
        return f"{v:.4g}" if isinstance(v, float) else str(v)
    return ", ".join(f"{k} {f(v)}" for k, v in r.items())
