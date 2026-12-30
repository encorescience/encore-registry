"""Neural RDMs and the Bayesian correlation models of Taylor et al. (2025).

"N", "B", "T", "V1" and "V2" are the definitions in the opening comment of claims/taylor-2025.yaml (Methods, Neural RDMs
and Correlation Estimation; Supplement E). The sampler is a standard choice: instead of Stan's Hamiltonian chains, the
same posterior (zero-mean multivariate Gaussian, sigma fixed at 125.5734, LKJ prior on the correlation matrix) is sampled
by an independence Metropolis chain whose proposal is a t distribution around the posterior mode.
"""
import zlib

import numpy as np
from scipy.optimize import minimize
from scipy.stats import rankdata, spearmanr

SIGMA = np.sqrt((435 ** 2 - 1) / 12)                               # 125.5734
PAIRS = [(i, j) for i in range(30) for j in range(i)]
I, J = np.array(PAIRS).T
V2_ORDER = np.array(list(range(26)) + [29, 26, 27, 28])            # code: sharp s sorted before the umlauts, labelled after
WINDOWS = {"150-225": (150, 225), "80-130": (80, 130)}
BINS = np.arange(-200, 1000, 10)                                   # starts of the 120 bins of 10 samples


def seed_of(claim, k=0):
    return zlib.crc32(f"taylor-2025/{claim}".encode()) + k


def neural_rdm(erp, channels, t0, t1, v1=False, v2=False, shift=0):
    """435 ranked correlation distances between the letters' ERPs, samples t0 to t1 - 1 ms (erp starts at -200 ms).
    `shift` moves the window by whole samples (T: the code's bins start one sample later)."""
    x = erp[:, channels, t0 + 200 + shift:t1 + 200 + shift].astype(float)
    x = x.mean(2) if v1 else x.reshape(30, -1)
    if v2:
        x = x[V2_ORDER]
    return rankdata(1 - np.corrcoef(x)[I, J])


def group_rdms(erps, channels, t0, t1, **kw):
    return np.array([neural_rdm(e, channels, t0, t1, **kw) for e in erps])


def noise_ceiling(R):
    """Mean rank correlation of each RDM with the mean ranked RDM of the others (lower) and of all (upper)."""
    s = R.sum(0)
    return (np.mean([spearmanr(r, s - r)[0] for r in R]), np.mean([spearmanr(r, s)[0] for r in R]))


def scatter(R, models):
    """Z'Z / sigma^2 of the centred ranks: the neural RDM first, then the models, over participants x pairs."""
    Z = np.column_stack([R.ravel()] + [np.tile(rankdata(np.round(m, 10)), len(R)) for m in models])
    Z = Z - 218.0
    return Z.T @ Z / SIGMA ** 2, len(Z)


def _logpost(z, S, n, eta, iu):
    d = len(S)
    r = np.tanh(z)
    C = np.broadcast_to(np.eye(d), (len(z), d, d)).copy()
    C[:, iu[0], iu[1]] = r
    C[:, iu[1], iu[0]] = r
    if d == 2:
        det = 1 - r[:, 0] ** 2
        tr = (S[0, 0] + S[1, 1] - 2 * r[:, 0] * S[0, 1]) / det
        ok, logdet = det > 0, np.log(np.maximum(det, 1e-300))
    else:
        ev = np.linalg.eigvalsh(C)
        ok = ev[:, 0] > 1e-9
        C[~ok] = np.eye(d)
        logdet = np.log(np.maximum(ev, 1e-300)).sum(1)
        tr = np.einsum("kij,ji->k", np.linalg.inv(C), S)
    lp = (eta - 1 - n / 2) * logdet - tr / 2 + np.log1p(-r ** 2).sum(1)   # last term: change of variable to atanh(r)
    return np.where(ok, lp, -np.inf)


def posterior(S, n, eta=1.5, draws=40000, seed=0):
    """Draws of the correlation matrix (draws x d x d) and the acceptance rate."""
    rng = np.random.default_rng(seed)
    d = len(S)
    iu = np.triu_indices(d, 1)
    sd = np.sqrt(np.diag(S))
    z0 = np.arctanh(np.clip((S / sd[:, None] / sd)[iu], -0.99, 0.99))
    f = lambda z: -_logpost(z[None], S, n, eta, iu)[0]
    if eta > 20 or eta < 0.1:                                      # a strong prior moves the mode away from the data
        z0 = minimize(f, z0, method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-7, maxiter=8000, maxfev=8000)).x
    p, h = len(z0), 2e-3
    E = np.eye(p) * h
    for _ in range(4):                                             # Newton steps to the mode, with the Hessian by differences
        pts = np.concatenate([[z0], z0 + E, z0 - E] + [[z0 + E[a] + E[b] for b in range(p)] for a in range(p)])
        v = _logpost(pts, S, n, eta, iu)
        g = (v[1:p + 1] - v[p + 1:2 * p + 1]) / (2 * h)
        H = np.array([[v[2 * p + 1 + a * p + b] - v[1 + a] - v[1 + b] + v[0] for b in range(p)] for a in range(p)]) / h ** 2
        cov = np.linalg.inv(-(H + H.T) / 2)
        z0 = z0 + cov @ g
    Lc, nu = np.linalg.cholesky(cov * 1.1), 8
    x = rng.standard_normal((draws, p)) / np.sqrt(rng.chisquare(nu, draws) / nu)[:, None]
    z = z0 + x @ Lc.T
    lw = _logpost(z, S, n, eta, iu) + (nu + p) / 2 * np.log1p((x ** 2).sum(1) / nu)
    u = np.log(rng.random(draws))
    keep, k = np.empty(draws, int), int(np.argmax(lw[:100]))
    for i in range(draws):
        if u[i] < lw[i] - lw[k]:
            k = i
        keep[i] = k
    C = np.broadcast_to(np.eye(d), (draws, d, d)).copy()
    r = np.tanh(z[keep])
    C[:, iu[0], iu[1]] = r
    C[:, iu[1], iu[0]] = r
    return C, len(np.unique(keep)) / draws


def partial(C):
    """Partial correlations of each draw (corpcor's cor2pcor)."""
    P = np.linalg.inv(C)
    d = np.sqrt(np.einsum("kii->ki", P))
    return -P / d[:, :, None] / d[:, None, :]


def hdi(x, mass=0.89):
    x = np.sort(x)
    k = int(np.floor(mass * len(x)))
    i = np.argmin(x[k:] - x[:-k])
    return x[i], x[i + k]


def bf(cond):
    """Draws that agree with the hypothesis over those that do not."""
    a, b = int(np.sum(cond)), int(np.sum(~cond))
    return a / b if b else np.inf


def fit(R, models, names, eta=1.5, draws=40000, seed=0):
    """Medians, HDIs and draws of the correlation and partial correlation of the neural RDM with each model."""
    S, n = scatter(R, models)
    C, acc = posterior(S, n, eta, draws, seed)
    out = dict(accept=acc, C=C)
    P = partial(C) if len(models) > 1 else C
    for k, m in enumerate(names, 1):
        out[m] = dict(r=C[:, 0, k], p=P[:, 0, k], med=np.median(C[:, 0, k]), pmed=np.median(P[:, 0, k]),
                      hdi=hdi(C[:, 0, k]), phdi=hdi(P[:, 0, k]))
    return out
