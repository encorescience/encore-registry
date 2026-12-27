"""Avalanche statistics for the claims of Curic et al. 2024 (claims/curic-2024.yaml, M2 to M6).

Sizes: maximum likelihood of a power law bounded on both sides (Equation 5), the fitting domain being the
largest one in which a one-sample KS test gives p > 0.1. Durations: the truncated zeta distribution
(Equation S1) with the same rule. Standard choices, which the paper leaves open and the claims file asks
to state: candidate bounds on a logarithmic grid of factor 1.2 (the bin factor of loadAvalanches.m), 500
surrogates for durations, and for sizes a table of the KS statistic's 90th percentile from 4000
surrogates of 1000 events per value of the shape parameter.
"""
import math
from collections import Counter

import numba as nb
import numpy as np
import scipy.optimize
import scipy.special
import scipy.stats

FACTOR = 1.2


# ------------------------------------------------------------------ sizes, continuous
# With u = ln(S/Smin)/L and L = ln(Smax/Smin), a bounded power law is a truncated exponential on [0, 1]
# with rate k = (tau - 1) L. The mean of u gives k, and the null distribution of the KS statistic with k
# estimated (Clauset et al. 2009, the paper's reference for its method) depends on k alone.

def _mean_u(k):
    k = np.asarray(k, float)
    small = np.abs(k) < 1e-3
    kk = np.where(small, 1.0, k)
    return np.where(small, 0.5 - k / 12, 1 / kk - 1 / np.expm1(kk))


K_GRID = np.linspace(-60, 200, 26001)
M_GRID = _mean_u(K_GRID)


@nb.njit(cache=True)
def _interp_desc(x, xs, ys):
    """Linear interpolation where xs falls."""
    lo, hi = 0, len(xs) - 1
    if x >= xs[0]:
        return ys[0]
    if x <= xs[hi]:
        return ys[hi]
    while hi - lo > 1:
        m = (lo + hi) // 2
        if xs[m] >= x:
            lo = m
        else:
            hi = m
    return ys[lo] + (ys[hi] - ys[lo]) * (xs[lo] - x) / (xs[lo] - xs[hi])


@nb.njit(cache=True)
def _ks_u(u, k):
    n, d = len(u), 0.0
    z = 1.0 if abs(k) < 1e-6 else -np.expm1(-k)
    for i in range(n):
        F = u[i] if abs(k) < 1e-6 else -np.expm1(-k * u[i]) / z
        d = max(d, abs((i + 1) / n - F), abs(F - i / n))
    return d


@nb.njit(cache=True)
def _null_table(ks, unif, mg, kg):
    out = np.zeros(len(ks))
    reps, n = unif.shape[1], unif.shape[2]
    for a in range(len(ks)):
        k, st = ks[a], np.zeros(reps)
        for r in range(reps):
            v = unif[a % unif.shape[0], r]
            u = v.copy() if abs(k) < 1e-6 else -np.log1p(v * np.expm1(-k)) / k
            u = np.sort(u)
            kh = _interp_desc(u.mean(), mg, kg)
            st[r] = np.sqrt(n) * _ks_u(u, kh)
        out[a] = np.quantile(st, 0.9)
    return out


TABLE_K = np.r_[-20, -10, -5, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 8, 10, 13, 17, 25, 40, 80].astype(float)


def null_table(seed, reps=4000, n=1000):
    """sqrt(n) D above which p < 0.1, for a bounded power law whose exponent is estimated."""
    return _null_table(TABLE_K, np.random.default_rng(seed).random((1, reps, n)), M_GRID, K_GRID)


@nb.njit(cache=True)
def _search(logs, edges, tk, tc, mg, kg, nmin):
    """All candidate domains: ratio (in grid steps), count, exponent, sqrt(n) D, its limit under the Monte
    Carlo reading, and the statistic of the analytic one-sample test (Stephens' small-sample form)."""
    E, rows, m = len(edges), np.zeros((len(edges) * (len(edges) - 1) // 2, 8)), 0
    cs = np.zeros(len(logs) + 1)
    for i in range(len(logs)):
        cs[i + 1] = cs[i] + logs[i]
    for i in range(E):
        a = np.searchsorted(logs, edges[i] - 1e-9)
        for j in range(i + 1, E):
            b = np.searchsorted(logs, edges[j] + 1e-9)
            n = b - a
            if n < nmin:
                continue
            L = edges[j] - edges[i]
            u = (cs[b] - cs[a]) / n - edges[i]
            k = _interp_desc(u / L, mg, kg)
            d = _ks_u((logs[a:b] - edges[i]) / L, k)
            q = np.sqrt(n)
            rows[m] = np.array([i, j, n, 1 + k / L, q * d, np.interp(k, tk, tc), (q + 0.12 + 0.11 / q) * d, k])
            m += 1
    return rows[:m]


def size_fits(S, table, factor=FACTOR, nmin=50):
    """Fits under the readings of M2: the largest domain by ratio or by number of avalanches, and the p-value.
    "pvcalc": the paper's code calls pvcalc of the NCC toolbox, whose surrogates are compared with the exponent
    of the data and not refitted (pvcalc.m, 2016-04-25, lines "cdfFit = ..." and "sampleKS = ..."). For
    continuous data that null is the one-sample KS test's own, so its p and the analytic p are the same.
    "refit": surrogates refitted, the procedure of Clauset et al. 2009, which the Methods cite."""
    logs = np.sort(np.log(S))
    n = int(np.floor((logs[-1] - logs[0]) / np.log(factor)))
    edges = np.r_[logs[0] + np.arange(n + 1) * np.log(factor), logs[-1]]
    if edges[-1] - edges[-2] < 1e-9:
        edges = edges[:-1]
    R = _search(logs, edges, TABLE_K, table, M_GRID, K_GRID, nmin)
    out = {}
    for p, ok in (("pvcalc", R[:, 6] < 1.2238), ("refit", R[:, 4] < R[:, 5])):
        q = R[ok]
        ratio = edges[q[:, 1].astype(int)] - edges[q[:, 0].astype(int)] if len(q) else q[:, 0]
        for rule, key in (("ratio", (q[:, 2], np.round(ratio, 6))), ("count", (ratio, q[:, 2]))):
            if not len(q):
                out[rule, p] = None
                continue
            b = q[np.lexsort(key)[-1]]
            lo, hi = np.exp(edges[int(b[0])]), np.exp(edges[int(b[1])])
            out[rule, p] = dict(tau=b[3], lo=lo, hi=hi, n=int(b[2]), ratio=hi / lo, se=tau_se(b[3], lo, hi, b[2]))
    return out


def tau_mle(S, lo, hi):
    s = S[(S >= lo * (1 - 1e-9)) & (S <= hi * (1 + 1e-9))]
    L = np.log(hi / lo)
    return 1 + _interp_desc(np.mean(np.log(s / lo)) / L, M_GRID, K_GRID) / L


def tau_se(tau, lo, hi, n):
    """Standard error of the maximum likelihood exponent, from the Fisher information."""
    L = np.log(hi / lo)
    k = (tau - 1) * L
    v = 1 / 12 if abs(k) < 1e-2 else 1 / k**2 - 1 / (4 * np.sinh(k / 2) ** 2)
    return 1 / np.sqrt(n * v) / L


# ------------------------------------------------------------------ durations, discrete

A_GRID = np.linspace(-3, 12, 1501)


def duration_fits(T, rng, factor=FACTOR, surrogates=500, nmin=50, tmin_max=20):
    """As size_fits for durations in frames, with the truncated zeta distribution of Equation S1."""
    T = np.asarray(T, int)
    h = np.bincount(T)
    top = len(h) - 1
    his = np.unique(np.r_[np.arange(2, 21), np.round(20 * factor ** np.arange(0, 60)).astype(int), top])
    his = his[his <= top]
    cand = []
    lt = np.log(np.arange(1, top + 1))
    for lo in range(1, min(tmin_max, top) + 1):
        w = np.exp(-A_GRID[:, None] * lt[None, lo - 1:])          # A x support
        Z, ZL = np.cumsum(w, 1), np.cumsum(w * lt[None, lo - 1:], 1)
        for hi in his[his >= lo + 2]:                             # three values at least
            c = h[lo:hi + 1]
            n = c.sum()
            if n < nmin:
                continue
            k = hi - lo
            mean = ZL[:, k] / Z[:, k]                             # falls with the exponent
            m = (c * lt[lo - 1:hi]).sum() / n
            a = np.interp(-m, -mean, A_GRID)
            p = np.exp(-a * lt[lo - 1:hi])
            p /= p.sum()
            D = np.abs(np.cumsum(c) / n - np.cumsum(p)).max()
            q = np.sqrt(n)
            v = (p * lt[lo - 1:hi] ** 2).sum() - (p * lt[lo - 1:hi]).sum() ** 2
            cand.append(dict(alpha=a, lo=lo, hi=int(hi), n=int(n), ratio=hi / lo, D=D, se=1 / np.sqrt(n * v),
                             analytic=(q + 0.12 + 0.11 / q) * D < 1.2238, mean=mean, p=p, l=lt[lo - 1:hi]))

    def monte_carlo(c, refit):
        if np.sqrt(c["n"]) * c["D"] > 1.3:                        # beyond even the untouched null
            return False
        x = rng.multinomial(c["n"], c["p"], surrogates)
        if refit:
            a = np.interp(-(x @ c["l"]) / c["n"], -c["mean"], A_GRID)
            q = np.exp(-a[:, None] * c["l"])
            q = np.cumsum(q / q.sum(1, keepdims=True), 1)
        else:
            q = np.cumsum(c["p"])
        d = np.abs(np.cumsum(x, 1) / c["n"] - q).max(1)
        return np.mean(d >= c["D"] - 1e-12) > 0.1

    out = {}
    for rule, key in (("ratio", lambda c: (-c["ratio"], -c["n"])), ("count", lambda c: (-c["n"], -c["ratio"]))):
        order = sorted(cand, key=key)
        for p, test in (("pvcalc", lambda c: monte_carlo(c, False)), ("analytic", lambda c: c["analytic"]),
                        ("refit", lambda c: monte_carlo(c, True))):
            b = next((c for c in order if test(c)), None)
            out[rule, p] = b and {k: b[k] for k in ("alpha", "lo", "hi", "n", "ratio", "se")}
    return out


# ------------------------------------------------------------------ scaling relation (M4)

def log_bins(X, factor=FACTOR):
    """logbinning.m, continuous: bin centres (geometric mean of the extremes) and densities."""
    X = np.asarray(X, float)
    lo = X.min()
    j = np.floor(np.log(X / lo) / np.log(factor) + 1e-9).astype(int)
    md, fq = [], []
    for b in np.unique(j):
        x = X[j == b]
        md.append(np.sqrt(x.min() * x.max()))
        fq.append(len(x) / (lo * (factor ** (b + 1) - factor**b) * len(X)))
    return np.array(md), np.array(fq)


def density(X, edges):
    return np.histogram(X, edges)[0] / np.diff(edges) / len(X)


def robust_line(x, y):
    """MATLAB robustfit: bisquare weights, tuning 4.685, leverage-adjusted residuals. Slope, stats.s, slope SE."""
    X = np.c_[np.ones(len(x)), x]
    h = np.clip((X @ np.linalg.pinv(X.T @ X) * X).sum(1), 0, 0.9999)
    adj = 1 / np.sqrt(1 - h)
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    ols = np.sqrt(((y - X @ b) ** 2).sum() / max(len(x) - 2, 1))
    mad = lambda r: np.sort(np.abs(r))[1:].mean() if len(r) < 3 else np.median(np.sort(np.abs(r))[1:]) / 0.6745
    for _ in range(50):
        r = (y - X @ b) * adj
        s = max(mad(r), 1e-6 * y.std(), 1e-12)
        u = r / (4.685 * s)
        w = (np.abs(u) < 1) * (1 - u**2) ** 2
        new = np.linalg.lstsq(X * np.sqrt(w)[:, None], y * np.sqrt(w), rcond=None)[0]
        done = np.abs(new - b).max() < 1e-8
        b = new
        if done:
            break
    n, p = len(x), 2
    r = (y - X @ b) * adj
    s = max(mad(r), 1e-6 * y.std(), 1e-12)
    u = r / (4.685 * s)
    psi, dpsi = u * (np.abs(u) < 1) * (1 - u**2) ** 2, (np.abs(u) < 1) * (1 - u**2) * (1 - 5 * u**2)
    m = dpsi.mean()
    K = 1 + p / n * (1 - m) / m if m > 0 else np.nan
    robust = K * np.sqrt((psi**2 * (1 - h)).sum() / (n - p)) * (4.685 * s) / m if m > 0 else np.nan
    s_all = max(robust, np.sqrt((ols**2 * p**2 + robust**2 * n) / (p**2 + n))) if np.isfinite(robust) else ols
    return b[1], s_all, s_all * np.sqrt(np.linalg.pinv(X.T @ X)[1, 1])


def fitted_gamma(S, T, f, a=None, factor=FACTOR, bins="S2"):
    """Slope of log mean duration against log size (M4): slope, stats.s, standard error of the slope.

    bins="S2": every avalanche inside the size domain f enters the mean of its bin [Si, Si+1), whatever its
    duration (S2, "the mean duration of avalanches in size bins [Si, Si+1)"). The bins start at Smin, the last
    ends at Smax; the factor 1.2 is that of the code, and 1.5 is about that of Figure S2b.
    bins="code": the binning of loadAvalanches.m, whose edges are the centres that logbinning.m returns and whose
    inequalities are strict, so that avalanches on an edge and in the outer half bins are left out.
    a: the duration domain, for the code's cut to both domains; None for no cut on duration.
    A bin is placed at the middle of its edges, as in the code."""
    if bins == "S2":
        k = (S >= f["lo"] * (1 - 1e-9)) & (S <= f["hi"] * (1 + 1e-9))
    else:
        k = (S > f["lo"]) & (S < f["hi"])
    if a is not None:
        k &= (T > a["lo"]) & (T < a["hi"])
    if k.sum() < 10:
        return np.nan, np.nan, np.nan
    s, d = S[k], T[k] / 50.0
    if bins == "S2":
        last = int(np.ceil(np.log(f["hi"] / f["lo"]) / np.log(factor) - 1e-6)) - 1
        j = np.minimum(np.floor(np.log(s / f["lo"]) / np.log(factor) + 1e-9).astype(int), last)
        edges = np.minimum(f["lo"] * factor ** np.arange(last + 2), f["hi"])
        n = np.bincount(j)
        b = np.flatnonzero(n)
        x, y = (edges[b] + edges[b + 1]) / 2, np.bincount(j, d)[b] / n[b]
    else:
        md = log_bins(s, factor)[0]
        x, y = [], []
        for lo, hi in zip(md[:-1], md[1:]):
            q = (s > lo) & (s < hi)
            if q.any():
                x.append((lo + hi) / 2)
                y.append(d[q].mean())
    if len(x) < 4 or np.ptp(y) == 0:
        return np.nan, np.nan, np.nan
    return robust_line(np.log10(x), np.log10(y))


def predicted_gamma(tau, alpha, dtau, dalpha, formula="code"):
    g = (tau - 1) / (alpha - 1)
    if formula == "code":                                          # getdgamma in loadAvalanches.m
        return g, np.sqrt(dtau**2 / (alpha - 1) ** 2 + (tau - 1) ** 2 / (alpha - 1) ** 4 * dalpha**2)
    return g, np.sqrt((alpha - 1) ** 2 / (tau - 1) ** 4 * dtau**2 + dalpha**2 / (tau - 1) ** 2)   # S2 as printed


# ------------------------------------------------------------------ KS distance and tests (M5, M6)

def ks_distance(x, ref, domain=None):
    """Two-sample KS statistic over a common domain: by default from the larger minimum to the smaller
    maximum (M5, reading a); otherwise the bounds given (reading b)."""
    lo, hi = domain or (max(x.min(), ref.min()), min(x.max(), ref.max()))
    x, ref = x[(x >= lo) & (x <= hi)], ref[(ref >= lo) & (ref <= hi)]
    return scipy.stats.ks_2samp(x, ref, method="asymp").statistic


def rank_sum(x, y):
    """MATLAB ranksum: exact when the smaller sample is under 10 and both together under 20 (its default)."""
    x, y = np.asarray(x), np.asarray(y)
    exact = min(len(x), len(y)) < 10 and len(x) + len(y) < 20 and len(np.unique(np.r_[x, y])) == len(x) + len(y)
    return scipy.stats.mannwhitneyu(x, y, alternative="two-sided", method="exact" if exact else "asymptotic").pvalue


def holm(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = np.minimum(1, np.maximum.accumulate(p[o] * (len(p) - np.arange(len(p)))))
    out = np.empty(len(p))
    out[o] = q
    return out


def gini(x):
    """Equation 3."""
    x = np.sort(np.asarray(x, float))
    n = len(x)
    return ((2 * np.arange(1, n + 1) - n - 1) * x).sum() / (n * x.sum())


# ------------------------------------------------------------------ alternative distributions (M2, S8)

BETAS = np.exp(np.linspace(np.log(0.01), np.log(5), 160))


LOG_BETAS = np.log(BETAS)


@nb.njit(cache=True)
def _stretched(q0, q1, N, l1, n, lo, hi, lb, lp):
    """Negative log likelihood of the stretched exponential normalised on each recording's bounds."""
    if not lb[0] <= q0 <= lb[-1]:
        return 1e12
    be, r = np.exp(q0), np.exp(min(max(q1, -50.0), 50.0))
    out = -N * (q0 + q1) - (be - 1) * l1 + r * np.exp(np.interp(q0, lb, lp))
    for i in range(len(n)):
        a = lo[i] ** be
        out += n[i] * (np.log(-np.expm1(-r * (hi[i] ** be - a))) - r * a)
    return out


@nb.njit(cache=True)
def _log_ndtr(z):
    """Log of the standard normal distribution function."""
    if z > -30:
        return math.log(0.5 * math.erfc(-z / math.sqrt(2)))
    t = 1 / (z * z)              # asymptotic series, relative error under 1e-12 here
    return -0.5 * z * z - math.log(-z) - 0.5 * math.log(2 * math.pi) + math.log1p(-t * (1 - 3 * t * (1 - 5 * t * (1 - 7 * t))))


@nb.njit(cache=True)
def _lognormal(m, q1, N, l1, l2, n, a, b):
    """Negative log likelihood of the log-normal normalised on each recording's bounds (a, b: their logs)."""
    s = np.exp(q1)
    out = N * q1 + 0.5 * np.log(2 * np.pi) * N + l1 + (l2 - 2 * m * l1 + N * m * m) / (2 * s * s)
    for i in range(len(n)):
        za, zb = (a[i] - m) / s, (b[i] - m) / s
        if za > 0:
            za, zb = -zb, -za
        u, v = _log_ndtr(za), _log_ndtr(zb)
        out += n[i] * (v + np.log1p(-np.exp(min(u - v, -1e-12))))
    return out


@nb.njit(cache=True)
def _nelder_mead(which, x0, x1, xatol, fatol, maxiter, N, l1, l2, n, lo, hi, lb, lp):
    """Nelder-Mead in two dimensions, the steps of scipy.optimize.minimize (not adaptive), compiled for speed.
    which: 0 the log-normal, 1 the stretched exponential. Returns the point and the value."""
    def f(p, q):
        return _lognormal(p, q, N, l1, l2, n, lo, hi) if which == 0 else _stretched(p, q, N, l1, n, lo, hi, lb, lp)
    X = np.array([[x0, x1], [x0, x1], [x0, x1]])
    for k in (0, 1):
        X[k + 1, k] = 1.05 * X[k + 1, k] if X[k + 1, k] != 0 else 0.00025
    F = np.array([f(X[k, 0], X[k, 1]) for k in range(3)])
    o = np.argsort(F, kind="mergesort")
    X, F = X[o], F[o]
    calls, it = 3, 1
    while calls < 400 * maxiter and it < maxiter:
        if np.abs(X[1:] - X[0]).max() <= xatol and np.abs(F[0] - F[1:]).max() <= fatol:
            break
        c = (X[0] + X[1]) / 2
        xr = 2 * c - X[2]
        fr = f(xr[0], xr[1])
        shrink = False
        if fr < F[0]:
            xe = 3 * c - 2 * X[2]
            fe = f(xe[0], xe[1])
            if fe < fr:
                X[2], F[2] = xe, fe
            else:
                X[2], F[2] = xr, fr
        elif fr < F[1]:
            X[2], F[2] = xr, fr
        elif fr < F[2]:
            xc = 1.5 * c - 0.5 * X[2]
            fc = f(xc[0], xc[1])
            if fc <= fr:
                X[2], F[2] = xc, fc
            else:
                shrink = True
        else:
            xc = 0.5 * c + 0.5 * X[2]
            fc = f(xc[0], xc[1])
            if fc < F[2]:
                X[2], F[2] = xc, fc
            else:
                shrink = True
        if shrink:
            for j in (1, 2):
                X[j] = X[0] + 0.5 * (X[j] - X[0])
                F[j] = f(X[j, 0], X[j, 1])
        it += 1
        o = np.argsort(F, kind="mergesort")
        X, F = X[o], F[o]
    return X[0, 0], X[0, 1], F.min()


class Alternatives:
    """AIC of alternatives minus AIC of the power law, for sizes pooled over drawn recordings. Each
    recording enters inside its own bounds (all equal under the pooled-domain reading) and every model is
    normalised on those bounds unless said otherwise. Parameters are common to the pooled recordings."""

    def __init__(self, sizes, bounds):
        self.lo, self.hi = np.array(bounds, float).T
        inside = [s[(s >= a * (1 - 1e-9)) & (s <= b * (1 + 1e-9))] for s, a, b in zip(sizes, self.lo, self.hi)]
        self.n = np.array([len(s) for s in inside], float)
        self.x1 = np.array([s.sum() for s in inside])
        self.l1 = np.array([np.log(s).sum() for s in inside])
        self.l2 = np.array([(np.log(s) ** 2).sum() for s in inside])
        self.pw = np.array([[(s**b).sum() for b in BETAS] for s in inside])

    def delta(self, draw):
        c = Counter(draw)
        k = np.array([i for i in c if self.n[i] > 0])
        w = np.array([c[i] for i in k], float)
        n, lo, hi = self.n[k] * w, self.lo[k], self.hi[k]
        N, l1, l2, x1 = n.sum(), (self.l1[k] * w).sum(), (self.l2[k] * w).sum(), (self.x1[k] * w).sum()
        a, b = np.log(lo), np.log(hi)

        def pl(t):
            q = 1 - t
            z = (b - a) if abs(q) < 1e-9 else (np.exp(q * b) - np.exp(q * a)) / q
            return t * l1 + (n * np.log(z)).sum()
        f = scipy.optimize.minimize_scalar(pl, bounds=(-3, 6), method="bounded", options=dict(xatol=1e-7))
        aic = 2 + 2 * f.fun

        m0, s0 = l1 / N, np.sqrt(max(l2 / N - (l1 / N) ** 2, 1e-9))
        best = min((_nelder_mead(0, m, np.log(s), 1e-4, 1e-5, 2000, N, l1, l2, n, a, b, LOG_BETAS, LOG_BETAS)
                    for m, s in ((m0, s0), (m0 - 4 * s0, 3 * s0))), key=lambda r: r[2])
        plain = N * np.log(s0) + 0.5 * np.log(2 * np.pi) * N + l1 + N / 2

        def expo(q):
            r = np.exp(q)
            return -N * q + r * x1 - (n * r * lo).sum() + (n * np.log1p(-np.exp(-r * (hi - lo)))).sum()
        e = scipy.optimize.minimize_scalar(expo, bounds=(-20, 15), method="bounded", options=dict(xatol=1e-7))
        lp = np.log((self.pw[k] * w[:, None]).sum(0))

        g = min((_nelder_mead(1, np.log(be), l0, 1e-4, 1e-4, 3000, N, l1, l2, n, lo, hi, LOG_BETAS, lp)
                 for be, l0 in ((0.5, 0.0), (0.1, 1.5))), key=lambda r: r[2])
        return dict(lognormal=4 + 2 * best[2] - aic, lognormal_plain=4 + 2 * plain - aic, exponential=2 + 2 * e.fun - aic,
                    stretched=4 + 2 * g[2] - aic, beta=np.exp(g[0]))

    def bootstrap(self, rng, trials=1000):
        """Half of the recordings, drawn with replacement, per trial (Methods); equal draws are computed once."""
        m = len(self.n)
        draws = [tuple(sorted(rng.integers(0, m, max(m // 2, 1)))) for _ in range(trials)]
        memo = {d: self.delta(d) for d in set(draws)}
        return {k: np.array([memo[d][k] for d in draws]) for k in ("lognormal", "lognormal_plain", "exponential", "stretched")}


# ------------------------------------------------------------------ claims shared by several conditions

READINGS = [(e, f, g, a) for e in ("SD", "ML") for f in ("code", "S2") for g in ("s", "SE") for a in ("overlap", "quadrature")]


# How gamma is fitted. The first is M4 and S2; the others are variants.
GAMMA = {"size alone": dict(), "size alone, bins of factor 1.5 (Figure S2b)": dict(factor=1.5),
         "size alone, the code's bins": dict(bins="code"), "cut to both domains, as the code": dict(bins="code", cut=True)}


def scaling(recs, sizes, durs, how="size alone", single=False):
    """Scaling relation over a condition's recordings, under every reading of M4: errors of tau and alpha (SD
    over recordings, or each fit's own error; 1.96 standard errors for a single recording, Table 1), the
    error formula, the error of the fitted gamma, and agreement. Testable: tau > 1."""
    kw = dict(GAMMA[how])
    cut = kw.pop("cut", False)
    g = np.array([fitted_gamma(r["S"], r["T"], f, a if cut else None, **kw) for r, f, a in zip(recs, sizes, durs)])
    t, al = np.array([f["tau"] for f in sizes]), np.array([a["alpha"] for a in durs])
    ok = t > 1
    pred = (t - 1) / (al - 1)
    z = 1.96 if single else 1.0
    err = {"SD": (np.full(len(t), t.std(ddof=1)), np.full(len(t), al.std(ddof=1))) if not single else None,
           "ML": (z * np.array([f["se"] for f in sizes]), z * np.array([a["se"] for a in durs]))}
    holds = {}
    for e, f, ge, ag in READINGS:
        if err[e] is None:
            continue
        with np.errstate(all="ignore"):
            d = predicted_gamma(t, al, *err[e], f)[1]
        eg, gap = g[:, 1 if ge == "s" else 2], np.abs(g[:, 0] - pred)
        for k in (1, 2):
            lim = k * (d + eg) if ag == "overlap" else k * np.hypot(d, eg)
            holds[e, f, ge, ag, k] = int((gap[ok] <= lim[ok]).sum())
    sd = lambda x: float(np.std(x, ddof=1)) if len(x) > 1 else 0.0
    return dict(gamma=float(np.nanmean(g[:, 0])), gamma_sd=sd(g[np.isfinite(g[:, 0]), 0]), pred=float(pred[ok].mean()) if ok.any() else np.nan,
                pred_sd=sd(pred[ok]), testable=int(ok.sum()), n=len(t), holds=holds, no_gamma=int(np.isnan(g[:, 0]).sum()),
                each=[(round(float(x), 2), round(float(q), 2) if u else None) for x, q, u in zip(g[:, 0], pred, ok)])


def mean_sd(x):
    x = np.asarray([v for v in x if v is not None and np.isfinite(v)], float)
    return f"{x.mean():.3f} ({x.std(ddof=1):.3f})" if len(x) > 1 else f"{x.mean():.3f}"
