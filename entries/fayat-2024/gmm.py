"""Gaussian mixtures as scikit-learn fits them, faster for many fits on the same data.

The paper fits scikit-learn's GaussianMixture (S1 Text 4.2). `fit` runs the same algorithm with its
defaults (start from one k-means run, EM until the mean log-likelihood gains less than 1e-3 or 100
iterations, 1e-6 added to the variances). The log density of a Gaussian is linear in the products
x_i x_j, so both steps become one matrix product with the table of these products, which all fits
share. `check_against_sklearn` compares the two.
"""
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor

import numba as nb
import numpy as np
from sklearn.cluster import KMeans
from sklearn.mixture import GaussianMixture
from threadpoolctl import threadpool_limits

DATA = {}                       # name -> (X, table of products), shared with the workers by fork


def pairs(d, cov):
    "Products x_i x_j in the table: all for full covariances, the squares otherwise."
    return np.triu_indices(d) if cov == "full" else (np.arange(d), np.arange(d))


def add(name, X, dtype=np.float64):
    "Register a data set: the tables hold the products, then x, then 1. Single precision fails for narrow components."
    X = np.asarray(X, float)
    tables = {}
    for cov in ("full", "diag"):
        i, j = pairs(X.shape[1], cov)
        P = np.empty((len(X), len(i) + X.shape[1] + 1), dtype)
        P[:, :len(i)] = X[:, i] * X[:, j]
        P[:, len(i):-1] = X
        P[:, -1] = 1
        tables[cov] = P
    DATA[name] = (X, tables)


@nb.njit(cache=True, fastmath=True)
def _normalise(L):
    "Responsibilities in place from the weighted log densities; returns the mean log-likelihood."
    tot = 0.0
    for t in range(L.shape[0]):
        m = L[t, 0]
        for k in range(1, L.shape[1]):
            m = max(m, L[t, k])
        s = 0.0
        for k in range(L.shape[1]):
            L[t, k] = np.exp(L[t, k] - m)
            s += L[t, k]
        tot += m + np.log(s)
        for k in range(L.shape[1]):
            L[t, k] /= s
    return tot / L.shape[0]


def _maximise(M, cov, XX, d, reg):
    "Weights, means and covariances from the weighted sums of the table; XX is X'X."
    i, j = pairs(d, cov)
    M = M.astype(float)
    N = M[-1] + 10 * np.finfo(float).eps
    mu = (M[len(i):-1] / N).T
    if cov in ("diag", "spherical"):
        v = (M[:d] / N).T - mu ** 2 + reg
        C = v if cov == "diag" else np.repeat(v.mean(1, keepdims=True), d, 1)
        return N / N.sum(), mu, C
    if cov == "tied":
        return N / N.sum(), mu, (XX - (mu.T * N) @ mu) / N.sum() + reg * np.eye(d)
    S = np.empty((len(N), d, d))
    S[:, i, j] = S[:, j, i] = M[:len(i)].T / N[:, None]
    S -= mu[:, :, None] * mu[:, None, :]
    S[:, np.arange(d), np.arange(d)] += reg
    return N / N.sum(), mu, S


def _coefficients(w, mu, C, cov, XX, n):
    """Weighted log density of each component as coefficients on the columns of the table.

    With one tied covariance the quadratic term is the same for all components; its mean over the
    samples is put in the constant, which leaves the responsibilities and the mean unchanged.
    """
    d = mu.shape[1]
    i, j = pairs(d, cov)
    const = 0.0
    if cov in ("diag", "spherical"):
        quad, h, logdet = -0.5 / C.T, mu / C, np.log(C).sum(1)
    elif cov == "tied":
        Q = np.linalg.inv(C)
        quad, h, logdet = np.zeros((d, len(w))), mu @ Q, np.linalg.slogdet(C)[1]
        const = -0.5 * (Q * XX).sum() / n
    else:
        Q = np.linalg.inv(C)
        quad = -0.5 * Q[:, i, j].T * np.where(i == j, 1, 2)[:, None]
        h, logdet = np.einsum("kij,kj->ki", Q, mu), np.linalg.slogdet(C)[1]
    c = np.log(w) - 0.5 * (d * np.log(2 * np.pi) + logdet + (h * mu).sum(1)) + const
    return np.vstack([quad, h.T, c])


def score(P, p, cov, XX):
    "Mean log-likelihood in double precision, by blocks of samples."
    B = _coefficients(*p, cov, XX, len(P))
    return sum(_normalise(P[s:s + 5000].astype(float) @ B) * len(P[s:s + 5000]) for s in range(0, len(P), 5000)) / len(P)


def n_parameters(K, d, cov):
    c = {"full": K * d * (d + 1) / 2, "diag": K * d, "tied": d * (d + 1) / 2, "spherical": K}[cov]
    return int(c + K * d + K - 1)


def fit(name, K, seed, cov="full", tol=1e-3, iters=100, reg=1e-6, params=False):
    X, tables = DATA[name]
    P = tables["full" if cov == "full" else "diag"]
    (n, d), XX = X.shape, X.T @ X
    lab = KMeans(K, n_init=1, random_state=np.random.RandomState(seed % 2 ** 32)).fit(X).labels_
    R = np.zeros((n, K), P.dtype)
    R[np.arange(n), lab] = 1
    last, it = -np.inf, 0
    p = _maximise(P.T @ R, cov, XX, d, reg)
    for it in range(1, iters + 1):
        np.dot(P, _coefficients(*p, cov, XX, n).astype(P.dtype), out=R)
        ll = _normalise(R)
        p = _maximise(P.T @ R, cov, XX, d, reg)
        if abs(ll - last) < tol:
            break
        last = ll
    ll = score(P, p, cov, XX)
    # S1 Text equation 3: larger is better (scikit-learn's BIC with the opposite sign)
    out = dict(K=K, cov=cov, seed=seed, ll=ll, bic=2 * n * ll - n_parameters(K, d, cov) * np.log(n), iters=it,
               converged=it < iters)
    if params:
        out["params"] = p
    return out


def _job(a):
    with threadpool_limits(1):
        return dict(fit(*a), data=a[0])


def run(jobs, workers=4):
    "Fits (name, K, seed, cov) in parallel, the largest first."
    jobs = sorted(jobs, key=lambda j: -j[1] * (j[3] == "full" or 0.3))
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        return list(ex.map(_job, jobs))


def check_against_sklearn(name, K, seed, cov="full"):
    "Mean log-likelihood and number of iterations of this module and of scikit-learn, same start."
    X = DATA[name][0]
    g = GaussianMixture(K, covariance_type=cov, random_state=np.random.RandomState(seed % 2 ** 32)).fit(X)
    m = fit(name, K, seed, cov)
    return (g.score(X), m["ll"]), (g.n_iter_, m["iters"]), (-g.bic(X), m["bic"])
