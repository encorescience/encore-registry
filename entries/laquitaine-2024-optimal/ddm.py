"""Hierarchical drift diffusion models, for the claims of Laquitaine et al. (2024) on starting points.

The paper fits its models with Python 2.7 and the HDDM module (Methods, "HDDM with behavioral data"). That
module needs PyMC 2, which has no build for a current Python, so its model is written out here: the same
likelihood, priors and outlier mixture, sampled with an adaptive Metropolis sampler in place of HDDM's.

Where each part comes from:
- upper boundary for hits, lower for errors; the models a, t, v or z ~ 1 + C(condition); the neural models
  z ~ 1 + power:C(condition); models compared by DIC (Methods, both HDDM sections; claims file, M7);
- priors and the 5% outlier mixture with density 0.1: the defaults of the HDDM module
  (github.com/hddm-devs/hddm, commit 19feaa98, hddm/models/hddm_info.py, base.py and hddm_regression.py).
  The paper does not state them; the claims file (M7) takes the module's defaults as a standard choice;
- what has a subject level. The behavioral fits give every parameter one, the coefficient of trial type included
  (shared="none"), since the Methods compute their posteriors "for each subject and for the group". This is not the
  module's default, group_only_regressors=True, which gives the regressed parameter a group level only
  (shared="regressor"); the notebook runs that as a variant. For the neural models the Methods have "the posterior of
  all parameters for the group only" (shared="all"), with shared="regressor" as the second reading;
- first-passage density: Navarro and Fuss (2009), as in HDDM, truncation error 1e-4;
- chain length: shorter than the paper's 150000 samples, because each sweep here updates a subject's
  parameters jointly. Convergence is shown by comparing chains from five seeds;
- the same chain on every machine. A chain takes another path when one number differs in its last digit, and the
  linear algebra library rounds differently from one processor to another. The sampler therefore uses its own Cholesky
  factor and is compiled for a generic processor, so that a seed gives the same numbers wherever it runs.
"""
import math
import os

os.environ["NUMBA_CPU_NAME"] = "generic"  # before numba is imported

import numpy as np
from numba import njit

A, V, T, Z = 0, 1, 2, 3
P_OUTLIER, W_OUTLIER, ERR = 0.05, 0.1, 1e-4


@njit(cache=False, fastmath=False)
def wfpt_lower(t, v, a, w):
    """Density of a first passage at the lower boundary at time t (no non-decision time), start w * a."""
    if t <= 0 or a <= 0 or w <= 0 or w >= 1:
        return 0.0
    tt = t / (a * a)
    if math.pi * tt * ERR < 1:
        kl = max(math.sqrt(-2 * math.log(math.pi * tt * ERR) / (math.pi**2 * tt)), 1 / (math.pi * math.sqrt(tt)))
    else:
        kl = 1 / (math.pi * math.sqrt(tt))
    if 2 * math.sqrt(2 * math.pi * tt) * ERR < 1:
        ks = max(2 + math.sqrt(-2 * tt * math.log(2 * math.sqrt(2 * math.pi * tt) * ERR)), math.sqrt(tt) + 1)
    else:
        ks = 2.0
    p = 0.0
    if ks < kl:
        k = int(math.ceil(ks))
        for i in range(-((k - 1) // 2), int(math.ceil((k - 1) / 2)) + 1):
            p += (w + 2 * i) * math.exp(-((w + 2 * i) ** 2) / 2 / tt)
        p /= math.sqrt(2 * math.pi * tt**3)
    else:
        for i in range(1, int(math.ceil(kl)) + 1):
            p += i * math.exp(-(i * i) * math.pi**2 * tt / 2) * math.sin(i * math.pi * w)
        p *= math.pi
    return max(p, 0.0) * math.exp(-v * a * w - v * v * t / 2) / (a * a)


@njit
def trial_logp(rt, hit, a, v, t, z):
    """Log density of one trial, with HDDM's outlier mixture. hit = 1 is the upper boundary."""
    d = wfpt_lower(rt - t, -v, a, 1 - z) if hit else wfpt_lower(rt - t, v, a, z)
    return math.log((1 - P_OUTLIER) * d + P_OUTLIER * W_OUTLIER)


@njit
def loglik(rt, hit, X, which, th, i0, i1, logit):
    """Log likelihood of trials i0 to i1. th = (log a, v, log t, logit z, coefficients); `which` says which
    parameter each column of X acts on, on its natural scale (for z on the logit scale when logit is true)."""
    a0, v0, t0, z0 = math.exp(th[0]), th[1], math.exp(th[2]), 1 / (1 + math.exp(-th[3]))
    s = 0.0
    for i in range(i0, i1):
        a, v, t, z, lz = a0, v0, t0, z0, th[3]
        for k in range(X.shape[1]):
            d = th[4 + k] * X[i, k]
            if which[k] == A:
                a += d
            elif which[k] == V:
                v += d
            elif which[k] == T:
                t += d
            elif logit:
                lz += d
                z = 1 / (1 + math.exp(-lz))
            else:
                z += d
        if a <= 0 or t < 0:
            return -np.inf
        s += trial_logp(rt[i], hit[i], a, v, t, z)
    return s


@njit
def gamma_lp(x, m, s):
    al, be = m * m / (s * s), m / (s * s)
    return al * math.log(be) - math.lgamma(al) + (al - 1) * math.log(x) - be * x


@njit
def norm_lp(x, m, s):
    return -0.5 * ((x - m) / s) ** 2 - math.log(s)


@njit
def top_lp(p, x):
    """HDDM's informative prior on a group mean, or on a parameter with no subject level, on the sampled scale."""
    if p == A:
        return gamma_lp(math.exp(x), 1.5, 0.75) + x
    if p == T:
        return gamma_lp(math.exp(x), 0.4, 0.2) + x
    if p == V:
        return norm_lp(x, 2.0, 3.0)
    if p == Z:
        return norm_lp(x, 0.0, 0.5)
    return norm_lp(x, 0.0, 15.0)


@njit
def sub_lp(p, x, g, ls):
    """Prior of a subject's parameter given the group mean g and the log of the group SD."""
    s = math.exp(ls)
    if p == A or p == T:
        return gamma_lp(math.exp(x), math.exp(g), s) + x
    return norm_lp(x, g, s)


@njit
def sd_lp(p, ls):
    s = math.exp(ls)
    if p > Z:
        return ls if 1e-10 < s < 100 else -np.inf
    return -0.5 * (s / (2.0, 2.0, 1.0, 0.05)[p]) ** 2 + ls


@njit
def chol(C):
    """Lower Cholesky factor, written out so that it rounds in the same way on every processor."""
    n = len(C)
    L = np.zeros((n, n))
    for i in range(n):
        for j in range(i + 1):
            s = C[i, j]
            for k in range(j):
                s -= L[i, k] * L[j, k]
            L[i, j] = math.sqrt(s) if i == j else s / L[j, j]
    return L


@njit
def sample(rt, hit, X, which, start, shared, logit, n, burn, thin, seed, init):
    """Adaptive Metropolis within Gibbs. Trials are sorted by subject, start[s]:start[s+1]. shared[p] marks a
    parameter with one value for all subjects. Returns group means, subject parameters and the log likelihood."""
    np.random.seed(seed)
    S, P = len(start) - 1, len(shared)
    th = np.empty((S, P))
    for s in range(S):
        th[s] = init
    g, ls = init.copy(), np.full(P, math.log(0.1))
    ls[Z] = math.log(0.05)
    own, com = np.where(~shared)[0], np.where(shared)[0]
    L = np.array([loglik(rt, hit, X, which, th[s], start[s], start[s + 1], logit) for s in range(S)])
    # block 0..S-1: one subject's own parameters; block S: the shared ones
    mean, cov, lam, prop = np.zeros((S + 1, P)), np.zeros((S + 1, P, P)), np.zeros(S + 1), np.zeros((S + 1, P, P))
    for b in range(S + 1):
        idx = com if b == S else own
        for p in idx:
            cov[b, p, p] = 0.03**2
            mean[b, p] = init[p]
    w1 = np.full((2, P), math.log(0.1))
    keep = (n - burn) // thin
    G, U, D = np.empty((keep, P)), np.empty((keep, S, P)), np.empty(keep)
    for it in range(n):
        adapt = it < burn
        gain = 1.0 / (it + 10) ** 0.6
        for b in range(S + 1):
            idx = com if b == S else own
            d = len(idx)
            if d == 0:
                continue
            if it % 50 == 0 and adapt:
                C = np.empty((d, d))
                for i in range(d):
                    for j in range(d):
                        C[i, j] = cov[b, idx[i], idx[j]] + (1e-7 if i == j else 0.0)
                prop[b, :d, :d] = chol(C)
            e = np.random.standard_normal(d)
            scale = math.exp(lam[b]) * 2.4 / math.sqrt(d)
            step = np.zeros(P)
            for i in range(d):
                for j in range(i + 1):
                    step[idx[i]] += scale * prop[b, i, j] * e[j]
            if b < S:
                new = th[b] + step
                l1 = loglik(rt, hit, X, which, new, start[b], start[b + 1], logit)
                r = l1 - L[b]
                for p in own:
                    r += sub_lp(p, new[p], g[p], ls[p]) - sub_lp(p, th[b, p], g[p], ls[p])
                if math.log(np.random.random()) < r:
                    th[b], L[b] = new, l1
            else:
                r, L1 = 0.0, np.empty(S)
                for s in range(S):
                    L1[s] = loglik(rt, hit, X, which, th[s] + step, start[s], start[s + 1], logit)
                    r += L1[s] - L[s]
                for p in com:
                    r += top_lp(p, g[p] + step[p]) - top_lp(p, g[p])
                if math.log(np.random.random()) < r:
                    for s in range(S):
                        th[s] += step
                    g += step
                    L[:] = L1
            if adapt:
                acc = math.exp(min(0.0, r)) if r == r else 0.0
                lam[b] += gain * (acc - 0.27)
                cur = g if b == S else th[b]
                dv = cur - mean[b]
                mean[b] += gain * dv
                for i in idx:
                    for j in idx:
                        cov[b, i, j] += gain * (dv[i] * dv[j] - cov[b, i, j])
        for rep in range(5):
            for p in own:
                for q in range(2):
                    g1, l1 = g[p], ls[p]
                    if q == 0:
                        g1 += math.exp(w1[0, p]) * np.random.standard_normal()
                    else:
                        l1 += math.exp(w1[1, p]) * np.random.standard_normal()
                    r = top_lp(p, g1) - top_lp(p, g[p]) + sd_lp(p, l1) - sd_lp(p, ls[p])
                    for s in range(S):
                        r += sub_lp(p, th[s, p], g1, l1) - sub_lp(p, th[s, p], g[p], ls[p])
                    if math.log(np.random.random()) < r:
                        g[p], ls[p] = g1, l1
                    if adapt:
                        w1[q, p] += gain * ((math.exp(min(0.0, r)) if r == r else 0.0) - 0.4)
        if not adapt and (it - burn) % thin == 0:
            j = (it - burn) // thin
            if j < keep:
                G[j], U[j], D[j] = g, th, L.sum()
    return G, U, D


def natural(x):
    """Sampled scale to natural scale: a, v, t, z, then the coefficients unchanged."""
    y = np.array(x, float)
    y[..., 0], y[..., 2], y[..., 3] = np.exp(y[..., 0]), np.exp(y[..., 2]), 1 / (1 + np.exp(-y[..., 3]))
    return y


def fit(df, columns, seed, shared="none", logit=False, n=12000, burn=4000, thin=4):
    """Fit one model.

    df: one row per trial, with subj, hit and rt. columns: list of (parameter, values per trial), e.g.
    ("z", is_switch). shared: "none" (every parameter has a subject level), "regressor" (HDDM's
    group_only_regressors=True: the intercept and coefficients of the regressed parameter are group-level only)
    or "all" (one value of every parameter for all subjects)."""
    names = {"a": A, "v": V, "t": T, "z": Z}
    order = np.argsort(df.subj.values, kind="stable")
    subj = df.subj.values[order]
    start = np.append(np.unique(subj, return_index=True)[1], len(subj)).astype(np.int64)
    X = np.column_stack([np.asarray(c, float)[order] for _, c in columns])
    which = np.array([names[p] for p, _ in columns])
    P = 4 + len(which)
    sh = np.zeros(P, bool)
    if shared == "all":
        sh[:] = True
    elif shared == "regressor":
        sh[4:] = True
        sh[np.unique(which)] = True
    init = np.zeros(P)
    init[:4] = math.log(1.2), 2.5, math.log(0.15), 0.0
    G, U, D = sample(df.rt.values[order].astype(float), df.hit.values[order].astype(np.int64), X, which, start, sh,
                     logit, n, burn, thin, int(seed % 2**32), init)
    # DIC as PyMC 2 computes it for HDDM: mean deviance plus (mean deviance - deviance at the posterior mean)
    m = U.mean(0)
    at = sum(loglik(df.rt.values[order].astype(float), df.hit.values[order].astype(np.int64), X, which, m[s],
                    start[s], start[s + 1], logit) for s in range(len(start) - 1))
    dbar = -2 * D.mean()
    return dict(group=natural(G), subj=natural(U), dic=2 * dbar + 2 * at, dbar=dbar, pd=dbar + 2 * at)


@njit
def density_grid(grid, a, v, t, z):
    """Densities of hits (row 0) and errors (row 1) on a time grid, without the outlier mixture."""
    out = np.empty((2, len(grid)))
    for i in range(len(grid)):
        out[0, i] = wfpt_lower(grid[i] - t, -v, a, 1 - z)
        out[1, i] = wfpt_lower(grid[i] - t, v, a, z)
    return out


def _job(job):
    key, df, columns, seed, options = job
    return key, fit(df, columns, seed, **options)


def fit_many(jobs, workers=4):
    """Fit models in parallel. jobs: (key, df, columns, seed, options). The code is compiled once, then forked."""
    import multiprocessing as mp

    d = jobs[0][1].iloc[:50]
    fit(d.assign(subj=1), [("z", np.arange(len(d)) % 2)], 0, n=20, burn=10, thin=1)
    density_grid(np.arange(0.1, 1, 0.1), 1.2, 2.0, 0.1, 0.5)
    with mp.get_context("fork").Pool(workers) as pool:
        return dict(pool.imap_unordered(_job, jobs, chunksize=1))


def simulate(a, v, t, z, count, rng, step=0.002, top=4.0):
    """Mean RT of hits, mean RT of errors and hit rate of `count` trials drawn from the model, by inverting its
    distribution on a grid (no outliers)."""
    grid = np.arange(step / 2, top, step)
    d = density_grid(grid, a, v, t, z)
    p = np.append(*d)
    draw = np.searchsorted(np.cumsum(p) / p.sum(), rng.random(count))
    hit, rt = draw < len(grid), grid[np.minimum(draw % len(grid), len(grid) - 1)]
    return (rt[hit].mean() if hit.any() else np.nan), (rt[~hit].mean() if (~hit).any() else np.nan), hit.mean()
