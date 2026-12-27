"""The paper's tests (Methods, Statistical analysis: GraphPad Prism 9), written out where scipy lacks them.

Two-sided throughout, as the claims file states. Dunn's adjusted p is the z-test p times the number of comparisons,
as Prism computes it. After the repeated measures ANOVA the comparisons use the ANOVA's residual, as Prism does when
sphericity is assumed.
"""
from itertools import combinations

import numpy as np
from scipy import stats


def med(x):
    q = np.percentile(x, [25, 50, 75])
    return f"{q[1]:.1f} [{q[0]:.1f}/{q[2]:.1f}]"


def dunn_kw(groups, pairs=None):
    """Kruskal-Wallis p and Dunn's adjusted p, {(a, b): p}, for a dict of independent groups."""
    names = list(groups)
    x = np.concatenate([groups[k] for k in names])
    r = stats.rankdata(x)
    n = len(x)
    edges = np.cumsum([0] + [len(groups[k]) for k in names])
    mean = {k: r[edges[i]:edges[i + 1]].mean() for i, k in enumerate(names)}
    _, c = np.unique(x, return_counts=True)
    var = n * (n + 1) / 12 - (c**3 - c).sum() / (12 * (n - 1))
    pairs = pairs or list(combinations(names, 2))
    out = {}
    for a, b in pairs:
        z = abs(mean[a] - mean[b]) / np.sqrt(var * (1 / len(groups[a]) + 1 / len(groups[b])))
        out[a, b] = min(1.0, 2 * stats.norm.sf(z) * len(pairs))
    return stats.kruskal(*groups.values()).pvalue, out


def dunn_friedman(x, pairs):
    """Friedman p and Dunn's adjusted p for matched data x (blocks by conditions)."""
    n, k = x.shape
    s = np.apply_along_axis(stats.rankdata, 1, x).sum(0)
    out = {}
    for a, b in pairs:
        z = abs(s[a] - s[b]) / np.sqrt(n * k * (k + 1) / 6)
        out[a, b] = min(1.0, 2 * stats.norm.sf(z) * len(pairs))
    return stats.friedmanchisquare(*x.T).pvalue, out


def rm_anova(x):
    """Repeated measures ANOVA: p, Geisser-Greenhouse p, and Holm-Sidak adjusted p for all pairs."""
    n, k = x.shape
    res = x - x.mean(0) - x.mean(1, keepdims=True) + x.mean()
    df1, df2 = k - 1, (k - 1) * (n - 1)
    ms = (res**2).sum() / df2
    f = n * ((x.mean(0) - x.mean()) ** 2).sum() / df1 / ms
    s = np.cov(x.T)
    c = s - s.mean(0) - s.mean(1, keepdims=True) + s.mean()
    eps = np.trace(c) ** 2 / ((k - 1) * (c**2).sum())
    pairs = list(combinations(range(k), 2))
    raw = np.array([2 * stats.t.sf(abs(x[:, a].mean() - x[:, b].mean()) / np.sqrt(2 * ms / n), df2) for a, b in pairs])
    order, adj, run = np.argsort(raw), np.empty(len(raw)), 0.0
    for i, j in enumerate(order):
        run = max(run, 1 - (1 - raw[j]) ** (len(raw) - i))
        adj[j] = run
    return stats.f.sf(f, df1, df2), stats.f.sf(f, df1 * eps, df2 * eps), dict(zip(pairs, adj))


def paired(a, b, reading="D1"):
    """Paired t test or Wilcoxon, chosen by Shapiro-Wilk on the differences (D1) or on each condition (D2)."""
    if reading == "D1":
        normal = stats.shapiro(b - a).pvalue >= 0.05
    else:
        normal = min(stats.shapiro(a).pvalue, stats.shapiro(b).pvalue) >= 0.05
    return ("t", stats.ttest_rel(a, b).pvalue) if normal else ("W", stats.wilcoxon(a, b).pvalue)


def reductions(a, b, matched=True):
    """Per cent reduction from a to b by the readings of open E."""
    out = {"E1": 100 * (1 - np.median(b) / np.median(a)), "E3": 100 * (1 - np.mean(b) / np.mean(a))}
    if matched:
        each = 100 * (1 - b / a)
        out |= {"E2": np.median(each), "E4": np.mean(each)}
    return dict(sorted(out.items()))
