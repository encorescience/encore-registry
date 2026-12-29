"""Statistics of Ribeiro & Castelo-Branco (2022), each as the claims header (claims/ribeiro-2022.yaml) gives it.

- tmax1, tmax2, tmaxr: permutation tests with the maximum statistic over channels or frequencies, two-sided, 5000
  permutations ([tmax]; Methods, Single-trial amplitude; the functions of D. Groppe the code calls).
- skipped_r: Pearson's skipped correlation ([Skipped r]; Methods, Correlation between single trial amplitude and reaction
  time). As bivariate_outliers.m of the Robust Correlation toolbox: centre from the minimum covariance determinant with
  h = floor((n + 5) / 2), projections on the line through the centre and each point, outliers beyond the median plus
  sqrt(chi2(0.975, 2)) times the interquartile range of idealf.m. The determinant is minimised from one start per trial
  (its h nearest trials) in place of LIBRA's 500 random starts, so no random number is drawn.
- mixed_anova: repeated measures ANOVA with one between-subjects factor of two groups, type III sums of squares, as SPSS.
"""
import numba
import numpy as np
from scipy import stats

N_PERM = 5000


# ---------------------------------------------------------------- tests
def t1(x):
    r = stats.ttest_1samp(x, 0)
    return float(r.statistic), float(r.pvalue), int(r.df)


def t2(a, b):
    """First group minus second, equal variances (Matlab ttest2)."""
    r = stats.ttest_ind(a, b)
    return float(r.statistic), float(r.pvalue), int(r.df)


def _tstat1(s, ss, n):
    m = s / n
    return m / np.sqrt((ss - n * m ** 2) / (n - 1) / n)


def tmax1(x, rng, n_perm=N_PERM):
    """x: participants by channels. Sign flips. Returns t and corrected p."""
    n = len(x)
    ss = (x ** 2).sum(0)
    t = _tstat1(x.sum(0), ss, n)
    flips = rng.choice([-1.0, 1.0], (n_perm, n))
    m = np.abs(_tstat1(flips @ x, ss, n)).max(1)
    return t, (m[:, None] >= np.abs(t) - 1e-12).mean(0)


def tmax2(a, b, rng, n_perm=N_PERM):
    """a, b: participants by channels. Shuffled group labels. Returns t (a minus b) and corrected p."""
    x = np.r_[a, b]
    x = x - x.mean(0)
    n1, n = len(a), len(x)
    n2 = n - n1
    ss = (x ** 2).sum(0)

    def tt(sa):
        m1, m2 = sa / n1, -sa / n2
        sp = (ss - n1 * m1 ** 2 - n2 * m2 ** 2) / (n - 2)
        return (m1 - m2) / np.sqrt(sp * (1 / n1 + 1 / n2))
    t = tt(x[:n1].sum(0))
    lab = np.zeros((n_perm, n))
    order = np.argsort(rng.random((n_perm, n)), 1)[:, :n1]
    np.put_along_axis(lab, order, 1.0, 1)
    m = np.abs(tt(lab @ x)).max(1)
    return t, (m[:, None] >= np.abs(t) - 1e-12).mean(0)


def tmaxr(x, y, rng, n_perm=N_PERM):
    """Pearson r between the columns of x and y (y may be one column). Participants of y are shuffled together."""
    y = np.broadcast_to(np.asarray(y).reshape(len(x), -1), x.shape)
    z = lambda v: (v - v.mean(0)) / np.sqrt(((v - v.mean(0)) ** 2).sum(0))
    with np.errstate(invalid="ignore", divide="ignore"):
        zx, zy = np.nan_to_num(z(x)), np.nan_to_num(z(y))
    r = (zx * zy).sum(0)
    m = np.array([np.abs((zx * zy[rng.permutation(len(x))]).sum(0)).max() for _ in range(n_perm)])
    return r, (m[:, None] >= np.abs(r) - 1e-12).mean(0)


# ---------------------------------------------------------------- skipped correlation
@numba.njit(cache=False)
def _mcd_center(x, y, h):
    n = len(x)
    best = np.inf
    bm = np.zeros(2)
    bc = np.zeros(3)
    sx, sy = np.std(x), np.std(y)
    for s in range(n):
        d = ((x - x[s]) / sx) ** 2 + ((y - y[s]) / sy) ** 2
        det_old = np.inf
        for _ in range(100):
            k = np.argsort(d)[:h]
            mx, my = x[k].mean(), y[k].mean()
            a = ((x[k] - mx) ** 2).sum() / (h - 1)
            b = ((y[k] - my) ** 2).sum() / (h - 1)
            c = ((x[k] - mx) * (y[k] - my)).sum() / (h - 1)
            det = a * b - c * c
            if det <= 0 or det >= det_old * (1 - 1e-12):
                break
            det_old = det
            u, v = x - mx, y - my
            d = (b * u * u - 2 * c * u * v + a * v * v) / det
        if det < best:
            best = det
            bm[0], bm[1] = mx, my
            bc[0], bc[1], bc[2] = a, b, c
    return bm, bc


@numba.njit(cache=False)
def _outliers(x, y, cx, cy, gval):
    n = len(x)
    out = np.zeros(n, np.bool_)
    j = int(np.floor(n / 4 + 5 / 12))
    g = n / 4 - j + 5 / 12
    k = n - j + 1
    for i in range(n):
        b0, b1 = x[i] - cx, y[i] - cy
        bot = b0 * b0 + b1 * b1
        if bot == 0:
            continue
        dis = np.abs((x - cx) * b0 + (y - cy) * b1) / np.sqrt(bot)
        z = np.sort(dis)
        ql = (1 - g) * z[j - 1] + g * z[j]
        qu = (1 - g) * z[k - 1] + g * z[k - 2]
        lim = np.median(dis) + gval * (qu - ql)
        out |= dis > lim
    return out


_GVAL = float(np.sqrt(stats.chi2.ppf(0.975, 2)))


def skipped_r(x, y):
    """Pearson r of the trials that are not bivariate outliers. NaN with fewer than 10 trials."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    n = len(x)
    if n < 10 or np.std(x) == 0 or np.std(y) == 0:
        return np.nan
    h = (n + 5) // 2
    m, c = _mcd_center(x, y, h)
    # one reweighting step, as mcdcov.m: consistency factor, then the mean of the trials within the 97.5% ellipse
    a = h / n
    f = a / stats.chi2.cdf(stats.chi2.ppf(a, 2), 4)
    det = c[0] * c[1] - c[2] ** 2
    if det > 0:
        u, v = x - m[0], y - m[1]
        w = (c[1] * u * u - 2 * c[2] * u * v + c[0] * v * v) / det / f <= _GVAL ** 2
        m = np.array([x[w].mean(), y[w].mean()])
    keep = ~_outliers(x, y, m[0], m[1], _GVAL)
    return float(np.corrcoef(x[keep], y[keep])[0, 1])


def skipped_columns(X, y):
    """skipped_r of every column of X with y (or with the same column of y)."""
    y = np.asarray(y)
    return np.array([skipped_r(X[:, c], y if y.ndim == 1 else y[:, c]) for c in range(X.shape[1])])


# ---------------------------------------------------------------- regression
def ols(y, X):
    """Least squares with a constant added last. Returns coefficients, residuals and ordinary R2."""
    Z = np.c_[X, np.ones(len(y))]
    b = np.linalg.lstsq(Z, y, rcond=None)[0]
    e = y - Z @ b
    return b, e, 1 - (e ** 2).sum() / ((y - y.mean()) ** 2).sum()


def polar(z):
    """r cos(theta) and r sin(theta) of an analytic signal: its real and imaginary part."""
    return np.c_[z.real, z.imag]


# ---------------------------------------------------------------- ANOVA
def _contrast(k):
    h = np.linalg.qr(np.c_[np.ones(k), np.eye(k)[:, :-1]])[0][:, 1:]
    return h


def mixed_anova(Y, group, factors, names):
    """Y: participants by cells, cells in C order of `factors` (levels of each within-subjects factor).
    Returns {effect: (F, df1, df2, p, Greenhouse-Geisser p)}, with 'group' and 'group x ...' effects."""
    Y, group = np.asarray(Y, float), np.asarray(group)
    g = [group == v for v in np.unique(group)]
    n1, n2 = g[0].sum(), g[1].sum()
    out = {}
    for mask in range(2 ** len(factors)):
        C = np.ones((1, 1))
        lab = []
        for i, k in enumerate(factors):
            on = mask >> i & 1
            C = np.kron(C, _contrast(k) if on else np.ones((k, 1)) / np.sqrt(k))
            if on:
                lab.append(names[i])
        D = Y @ C
        q = D.shape[1]
        m1, m2 = D[g[0]].mean(0), D[g[1]].mean(0)
        E = np.r_[D[g[0]] - m1, D[g[1]] - m2]
        S = E.T @ E
        dfe = len(Y) - 2
        eps = np.trace(S) ** 2 / (q * (S ** 2).sum())
        mse = np.trace(S) / (q * dfe)
        tests = {"group x " + " x ".join(lab) if lab else "group": ((m1 - m2) ** 2).sum() / (1 / n1 + 1 / n2)}
        if lab:
            tests[" x ".join(lab)] = (((m1 + m2) / 2) ** 2).sum() / ((1 / n1 + 1 / n2) / 4)
        for k, ss in tests.items():
            F = ss / q / mse
            out[k] = (F, q, q * dfe, stats.f.sf(F, q, q * dfe), stats.f.sf(F, q * eps, q * dfe * eps))
    return out
