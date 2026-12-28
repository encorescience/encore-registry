"""Statistics used across the entry, after the tests Lensjo et al. (2025) name.

`Mixed` is the claims file's shared method [G]: the paper's "generalized linear mixed-effects model"
read as Gaussian with identity link, fixed effects and their interaction, and a random intercept per
mouse, fitted by restricted maximum likelihood. The paper used GraphPad Prism 10 and gives no
degrees of freedom. Choices that are this entry's (standard ones): F tests take the containment
degrees of freedom (mice for an effect that varies only between mice, residual for the rest), and
contrasts between means take Satterthwaite's.
"""

from __future__ import annotations

import itertools
import zlib

import numpy as np
import pandas as pd
from patsy import build_design_matrices, dmatrix
from scipy import stats
from scipy.optimize import minimize_scalar

ALPHA = 0.05


def seeds(claim: str) -> list[int]:
    """The claim's own seed and the four more the protocol asks for."""
    s = zlib.crc32(f"lensj-2024/{claim}".encode())
    return [s + k for k in (0, 1000, 2000, 3000, 4000)]


class Mixed:
    """y ~ formula + (1 | unit). Factors must be sum coded in the formula, e.g. 'C(group, Sum)'."""

    def __init__(self, data: pd.DataFrame, y: str, formula: str, unit: str = "mouse"):
        data = data.dropna(subset=[y]).reset_index(drop=True)
        self.y = data[y].to_numpy(float)
        self.design = dmatrix(formula, data)
        X = self.X = np.asarray(self.design)
        self.n, self.p = X.shape
        if np.linalg.matrix_rank(X) < self.p:
            raise ValueError("a combination of the factors has no data")
        units, idx = np.unique(data[unit].to_numpy(), return_inverse=True)
        self.idx, self.m, self.sizes = idx, len(units), np.bincount(idx)
        Z = np.eye(self.m)[idx]
        between = [j for j in range(self.p)
                   if all(np.ptp(X[idx == u, j]) < 1e-9 for u in range(self.m))]
        self.between = set(between)
        self.df_between = self.m - np.linalg.matrix_rank(X[:, between]) if between else self.m
        self.df_within = self.n - np.linalg.matrix_rank(np.hstack([X, Z]))
        # Profile the REML criterion over the ratio of the mouse variance to the residual one.
        r = minimize_scalar(lambda v: self._fit(np.exp(v))[0], bounds=(-14, 9), method="bounded",
                            options={"xatol": 1e-6})
        ratio = np.exp(r.x) if r.fun < self._fit(0.0)[0] - 1e-9 else 0.0
        _, self.beta, xvx, self.s2 = self._fit(ratio)
        self.su2, self.cov = ratio * self.s2, self.s2 * np.linalg.inv(xvx)

    def _xvx(self, ratio):
        w = ratio / (1 + ratio * self.sizes)
        sx = np.array([self.X[self.idx == u].sum(0) for u in range(self.m)])
        sy = np.array([self.y[self.idx == u].sum() for u in range(self.m)])
        a = self.X.T @ self.X - (sx * w[:, None]).T @ sx
        b = self.X.T @ self.y - (sx * w[:, None]).T @ sy
        return a, b, self.y @ self.y - (w * sy) @ sy

    def _fit(self, ratio):
        a, b, c = self._xvx(ratio)
        beta = np.linalg.solve(a, b)
        s2 = max((c - b @ beta) / (self.n - self.p), 1e-300)
        ll = ((self.n - self.p) * np.log(s2) + np.log(1 + ratio * self.sizes).sum()
              + np.linalg.slogdet(a)[1])
        return ll, beta, a, s2

    def term(self, name: str) -> dict:
        """F test of one term of the formula (type III, sum coding)."""
        s = self.design.design_info.term_name_slices[name]
        b, v = self.beta[s], self.cov[s, s]
        q = len(b)
        F = b @ np.linalg.solve(v, b) / q
        df = self.df_between if set(range(s.start, s.stop)) <= self.between else self.df_within
        return {"F": F, "df1": q, "df2": df, "p": stats.f.sf(F, q, df)}

    def slope(self, name: str) -> tuple:
        s = self.design.design_info.term_name_slices[name]
        return self.beta[s.start], np.sqrt(self.cov[s.start, s.start])

    def _neg2ll(self, su2, se2):
        a, b, c = self._xvx(su2 / se2)
        beta = np.linalg.solve(a, b)
        return ((self.n - self.p) * np.log(se2) + np.log(1 + su2 / se2 * self.sizes).sum()
                + np.linalg.slogdet(a)[1] + (c - b @ beta) / se2)

    def _satterthwaite(self, L):
        if self.su2 < 1e-9 * self.s2:
            return float(self.n - self.p)
        th = np.array([self.su2, self.s2])
        h = th * 1e-3
        var = lambda t: L @ (t[1] * np.linalg.inv(self._xvx(t[0] / t[1])[0])) @ L
        e = np.eye(2)
        g = np.array([(var(th + e[i] * h) - var(th - e[i] * h)) / (2 * h[i]) for i in range(2)])
        H = np.array([[(self._neg2ll(*(th + e[i]*h + e[j]*h)) - self._neg2ll(*(th + e[i]*h - e[j]*h))
                        - self._neg2ll(*(th - e[i]*h + e[j]*h)) + self._neg2ll(*(th - e[i]*h - e[j]*h)))
                       / (4 * h[i] * h[j]) for j in range(2)] for i in range(2)])
        d = 2 * var(th) ** 2 / (g @ (2 * np.linalg.pinv(H)) @ g)
        return float(np.clip(d, 1, self.n - self.p)) if np.isfinite(d) and d > 0 else float(self.df_between)

    def contrast(self, a: dict, b: dict, family: int = 2) -> dict:
        """Mean at settings `a` minus mean at `b`; `family` means compared, for Tukey's correction."""
        rows = [np.asarray(build_design_matrices([self.design.design_info], pd.DataFrame([z]))[0])[0]
                for z in (a, b)]
        L = rows[0] - rows[1]
        d, se = L @ self.beta, np.sqrt(L @ self.cov @ L)
        df = self._satterthwaite(L)
        t = d / se
        p = stats.studentized_range.sf(abs(t) * np.sqrt(2), family, df) if family > 2 \
            else 2 * stats.t.sf(abs(t), df)
        return {"diff": d, "t": t, "df": df, "p": float(p)}


def tukey_pairs(model: Mixed, factor: str, levels, fixed: dict, family: int | None = None) -> pd.DataFrame:
    """Tukey's comparisons between levels of `factor` with the other factors held at `fixed`."""
    k = family or len(levels)
    return pd.DataFrame([{**fixed, "pair": f"{a} - {b}",
                          **model.contrast({**fixed, factor: a}, {**fixed, factor: b}, k)}
                         for a, b in itertools.combinations(levels, 2)])


def two_way(data, y, a, b):
    """Ordinary two-way ANOVA with interaction; Tukey's comparisons of `a` within each level of `b`."""
    d = data.dropna(subset=[y])
    X = np.asarray(dmatrix(f"C({a}):C({b}) - 1", d))
    if np.linalg.matrix_rank(X) < X.shape[1]:
        raise ValueError("a combination of the factors has no data")
    g = d.groupby([a, b], observed=True)[y].agg(["mean", "count"])
    resid = d[y] - d.groupby([a, b], observed=True)[y].transform("mean")
    dfe = len(d) - len(g)
    mse = (resid ** 2).sum() / dfe
    k = d[a].nunique()
    rows = []
    for lb in d[b].drop_duplicates():
        for la, lc in itertools.combinations(list(d[a].drop_duplicates()), 2):
            m1, m2 = g.loc[(la, lb)], g.loc[(lc, lb)]
            q = abs(m1["mean"] - m2["mean"]) / np.sqrt(mse / 2 * (1 / m1["count"] + 1 / m2["count"]))
            rows.append({b: lb, "pair": f"{la} - {lc}", "diff": m1["mean"] - m2["mean"],
                         "df": dfe, "p": stats.studentized_range.sf(q, k, dfe)})
    return pd.DataFrame(rows)


def one_way_tukey(groups: dict) -> tuple:
    """One-way ANOVA (F, p) and Tukey's comparisons (Tukey-Kramer for unequal sizes)."""
    names = list(groups)
    x = [np.asarray(groups[n], float) for n in names]
    F, p = stats.f_oneway(*x)
    dfe = sum(map(len, x)) - len(x)
    mse = sum(((v - v.mean()) ** 2).sum() for v in x) / dfe
    rows = [{"pair": f"{names[i]} - {names[j]}", "diff": x[i].mean() - x[j].mean(),
             "p": stats.studentized_range.sf(abs(x[i].mean() - x[j].mean())
                                             / np.sqrt(mse / 2 * (1 / len(x[i]) + 1 / len(x[j]))), len(x), dfe)}
            for i, j in itertools.combinations(range(len(x)), 2)]
    return F, p, pd.DataFrame(rows)


def dunn(groups: dict) -> tuple:
    """Kruskal-Wallis test and Dunn's comparisons, Bonferroni corrected as Prism does."""
    names = list(groups)
    x = [np.asarray(groups[n], float) for n in names]
    H, p = stats.kruskal(*x)
    allx = np.concatenate(x)
    r = stats.rankdata(allx)
    N = len(allx)
    _, ties = np.unique(allx, return_counts=True)
    s2 = N * (N + 1) / 12 - (ties ** 3 - ties).sum() / (12 * (N - 1))
    ranks = np.split(r, np.cumsum([len(v) for v in x])[:-1])
    m = len(x) * (len(x) - 1) / 2
    rows = []
    for i, j in itertools.combinations(range(len(x)), 2):
        z = (ranks[i].mean() - ranks[j].mean()) / np.sqrt(s2 * (1 / len(x[i]) + 1 / len(x[j])))
        rows.append({"pair": f"{names[i]} - {names[j]}", "rank diff": ranks[i].mean() - ranks[j].mean(),
                     "p": min(1.0, m * 2 * stats.norm.sf(abs(z)))})
    return H, p, pd.DataFrame(rows)


def two_groups(a, b) -> tuple:
    """t test, or Mann-Whitney U when Shapiro-Wilk rejects normality in either sample (Methods, Data
    reporting and statistics: tests were chosen after a normality test; the test is not named)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    if min(stats.shapiro(a).pvalue, stats.shapiro(b).pvalue) < ALPHA:
        return "Mann-Whitney", stats.mannwhitneyu(a, b).pvalue
    return "t test", stats.ttest_ind(a, b).pvalue


def paired(a, b) -> tuple:
    """Paired t test, or Wilcoxon signed-rank when the differences are not normal."""
    d = np.asarray(a, float) - np.asarray(b, float)
    if np.allclose(d, 0):
        return "no differences", 1.0
    if len(d) > 2 and stats.shapiro(d).pvalue < ALPHA:
        return "Wilcoxon", stats.wilcoxon(d).pvalue
    return "paired t", stats.ttest_1samp(d, 0).pvalue


def rm_dunnett(M, control: int) -> dict:
    """Repeated measures ANOVA over the columns of M (rows are the matched units), then Dunnett's test of
    each column against the control column with the ANOVA's error term."""
    M = np.asarray(M, float)
    n, k = M.shape
    res = M - M.mean(0) - M.mean(1, keepdims=True) + M.mean()
    df = (n - 1) * (k - 1)
    mse = (res ** 2).sum() / df
    F = n * ((M.mean(0) - M.mean()) ** 2).sum() / (k - 1) / mse
    out = {"F": F, "p": stats.f.sf(F, k - 1, df), "n": n}
    R = np.full((k - 1, k - 1), 0.5) + 0.5 * np.eye(k - 1)
    for j in range(k):
        if j != control:
            t = abs(M[:, j].mean() - M[:, control].mean()) / np.sqrt(2 * mse / n)
            box = stats.multivariate_t.cdf(np.full(k - 1, t), shape=R, df=df, lower_limit=np.full(k - 1, -t), random_state=0)
            out[j] = float(np.clip(1 - box, 0, 1))
    return out
