"""The race model, the robust correlation and the mediation test of Gherman & Philiastides (2018).

Parameters are those of the paper's Methods, "Modelling decision confidence" and "Exploratory mediation analysis"
(claims/gherman-2018.yaml, M5, M9, O14); choices the paper leaves open are said where they are made.
"""
import numba as nb
import numpy as np
from scipy import stats

SIGMA = np.array([0.6, 0.7, 0.8, 0.9, 1.0])
THETA = np.arange(55, 98, 7).astype(float)
NDT = np.arange(250, 451, 50).astype(float)
RATIO = np.round(np.arange(1.2, 1.601, 0.05), 2)
NTRIAL, MU = 500, 0.1


@nb.njit(cache=False, fastmath=True)
def _simulate(rng, sigma, theta, ratio, n):
    """Decision time (ms), correct, and delta-e of n races of two independent accumulators, 1 ms steps."""
    rt, ok, de = np.empty(n), np.empty(n, nb.boolean), np.empty(n)
    m2 = MU / ratio
    for i in range(n):
        a = b = 0.0
        t = 0
        while a < theta and b < theta:
            a += MU + sigma * rng.standard_normal()
            b += m2 + sigma * rng.standard_normal()
            t += 1
        rt[i], ok[i], de[i] = t, a >= b, abs(a - b)       # both past the threshold in one step: the larger wins
    return rt, ok, de


@nb.njit(cache=False)
def _ks(x, y):
    """Largest distance between the distribution functions of two sorted samples."""
    i = j = 0
    d = 0.0
    while i < len(x) and j < len(y):
        v = min(x[i], y[j])
        while i < len(x) and x[i] <= v:
            i += 1
        while j < len(y) and y[j] <= v:
            j += 1
        d = max(d, abs(i / len(x) - j / len(y)))
    return d


def ks_logp(d, n, m):
    """Log p of the two-sample test in its large-sample form, as Matlab's kstest2."""
    e = n * m / (n + m)
    lam = max((np.sqrt(e) + 0.12 + 0.11 / np.sqrt(e)) * d, 0)
    if lam < 0.3:
        return 0.0
    k = np.arange(1, 102)
    # the first term is taken out so that very small p keep a finite logarithm
    s = 2 * np.sum((-1.0) ** (k - 1) * np.exp(-2 * lam ** 2 * (k ** 2 - 1)))
    return min(0.0, float(np.log(s) - 2 * lam ** 2)) if s > 0 else 0.0


def fit_race(rt, correct, seed, limit=None):
    """Grid search of one subject: the simulated trials of the point with the highest log(KS p) - (d accuracy / 0.1)^2.

    limit: trials with a longer simulated RT are left out (the 1.5 s variant of O14)."""
    rng = np.random.default_rng(seed)
    x = np.sort(np.where(correct, rt, -rt).astype(float))
    acc, best = correct.mean(), (-np.inf,)
    for s in SIGMA:
        for th in THETA:
            for r in RATIO:
                t, ok, de = _simulate(rng, s, th, r, NTRIAL)
                for nd in NDT:
                    keep = np.ones(NTRIAL, bool) if limit is None else t + nd <= limit
                    if keep.sum() < 50 or ok[keep].all() or not ok[keep].any():
                        continue
                    z = np.sort(np.where(ok, t + nd, -(t + nd))[keep])
                    ll = ks_logp(_ks(x, z), len(x), len(z)) - ((acc - ok[keep].mean()) / 0.1) ** 2
                    if ll > best[0]:
                        best = ll, dict(sigma=s, theta=th, ratio=r, ndt=nd), (t + nd)[keep], ok[keep], de[keep]
    return dict(ll=best[0], par=best[1], rt=best[2], ok=best[3], de=best[4])


Q = [0.1, 0.3, 0.5, 0.7, 0.9]             # Figure 3C legend


def summary(fit, rt, correct):
    """Accuracy, the correct minus error difference of delta-e, and the fit of the ten RT quantiles."""
    ok = fit["ok"]
    a = np.r_[np.quantile(rt[correct], Q, method="hazen"), np.quantile(rt[~correct], Q, method="hazen")]      # Matlab's quantile
    b = np.r_[np.quantile(fit["rt"][ok], Q, method="hazen"), np.quantile(fit["rt"][~ok], Q, method="hazen")]
    r, p = bend(a, b)
    return dict(acc=ok.mean(), de=fit["de"][ok].mean() - fit["de"][~ok].mean(), q_r=r, q_p=p)


def bend(x, y, beta=0.2):
    """Percentage bend correlation (Wilcox, 1994) and its p-value (claims M9)."""
    def score(v):
        n, med = len(v), np.median(v)
        w = np.sort(np.abs(v - med))[int(np.floor((1 - beta) * n + 0.5)) - 1]
        psi = (v - med) / w
        lo, hi = (psi < -1).sum(), (psi > 1).sum()
        s = v[(psi >= -1) & (psi <= 1)].sum()
        phi = (w * (hi - lo) + s) / (n - lo - hi)
        return np.clip((v - phi) / w, -1, 1)
    a, b = score(np.asarray(x, float)), score(np.asarray(y, float))
    r = float((a * b).sum() / np.sqrt((a ** 2).sum() * (b ** 2).sum()))
    n = len(a)
    t = r * np.sqrt((n - 2) / (1 - r * r)) if abs(r) < 1 else np.inf
    return r, float(2 * stats.t.sf(abs(t), n - 2))


def mediation(x, m, y, rng, n=5000):
    """Paths a (x to m), b (m to y given x) and ab, with bias-corrected and percentile bootstrap p-values, two-sided."""
    def paths(x, m, y):
        x, m, y = (v - v.mean(-1, keepdims=True) for v in (x, m, y))
        sx, sm, xm = (x * x).sum(-1), (m * m).sum(-1), (x * m).sum(-1)
        a = xm / sx
        b = ((m * y).sum(-1) * sx - (x * y).sum(-1) * xm) / (sm * sx - xm ** 2)
        return np.stack([a, b, a * b])
    est = paths(x, m, y)
    i = rng.integers(0, len(x), (n, len(x)))
    bt = paths(x[i], m[i], y[i])
    low = np.clip((bt < 0).mean(1), 1 / n, 1 - 1 / n)
    pct = 2 * np.minimum(low, 1 - low)
    z0 = stats.norm.ppf(np.clip((bt < est[:, None]).mean(1), 1 / n, 1 - 1 / n))
    zc = stats.norm.ppf(low) - 2 * z0
    bc = 2 * np.minimum(stats.norm.cdf(zc), stats.norm.sf(zc))
    return dict(est=est, bc=bc, pct=pct)
