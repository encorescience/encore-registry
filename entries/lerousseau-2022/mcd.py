"""The Multisensory Correlation Detector, its fit to behavior, and the mixed models.

Equations 1 to 7 and the fitting procedure are the paper's (Methods, Multisensory correlation
detector model; Methods, Multisensory Correlation Detector model fitting). Choices of this attempt
are marked as such where they are made.
"""
import numpy as np
import pandas as pd
from numba import njit
from scipy import optimize, stats
from scipy.special import expit, log_ndtr, ndtr

# Supplementary Table 1, ms, (sound, flash). The photodiode confirms the second row as the flashes.
SEQ = {1: ((53, 194, 372, 511, 800), (288, 494, 601, 731, 834)),
       2: ((118, 214, 693, 752, 807), (163, 364, 524, 614, 940)),
       3: ((338, 397, 534, 734, 844), (104, 188, 262, 442, 807)),
       4: ((65, 184, 238, 646, 883), (117, 184, 322, 413, 469)),
       5: ((108, 298, 489, 739, 900), (128, 278, 505, 783, 879)),
       6: ((64, 165, 491, 587, 645), (58, 130, 363, 624, 788))}
FIRST = {k: min(a + v) for k, (a, v) in SEQ.items()}
# Last digit of the event code to sequence, read from the photodiode (notebook, data check).
CODE_SEQ = {1: 4, 2: 6, 3: 5, 4: 1, 5: 2, 6: 3}
# Table 1, in its ID order, ms: visual, auditory, audiovisual.
TABLE1 = np.array([(130, 84, 519), (137, 80, 490), (120, 58, 562), (152, 110, 1147), (142, 92, 882),
                   (141, 73, 1087), (122, 50, 748), (123, 53, 372), (114, 52, 764), (109, 52, 779),
                   (103, 54, 799), (119, 64, 779), (122, 74, 770)], float)


def impulses(fs=1000, dur=4.2):
    """Sound and flash signals of the six sequences, 10 ms pulses (Methods, Stimuli), from the trigger."""
    n = int(dur * fs)
    s = np.zeros((6, 2, n))
    for k, av in SEQ.items():
        for m in (0, 1):
            for t in av[m]:
                i = int(round(t * fs / 1000))
                s[k - 1, m, i:i + int(round(0.01 * fs))] = 1
    return s


_IMP = impulses()
_I0 = np.array([FIRST[k] for k in range(1, 7)])


@njit(cache=False, fastmath=True)
def _lp(x, tau):
    """x convolved with t exp(-t / tau), t in seconds sampled at 1 kHz."""
    a = np.exp(-0.001 / tau)
    y = np.empty_like(x)
    u = v = 0.0
    for i in range(len(x)):       # h[n] = n a^n: two first-order filters in series
        v = a * (v + u)
        u = a * u + x[i]
        y[i] = v
    return y


@njit(cache=False, fastmath=True)
def _units(sa, sv, tv, ta, tav):
    A, V = _lp(sa, ta), _lp(sv, tv)
    s1, s2 = _lp(A, tav) * V, _lp(V, tav) * A
    return A, V, s1 * s2, s2 - s1


@njit(cache=False, fastmath=True)
def _means(imp, i0, tv, ta, tav):
    out = np.empty((2, 6))
    for k in range(6):
        _, _, c, l = _units(imp[k, 0], imp[k, 1], tv, ta, tav)
        out[0, k] = c[i0[k]:i0[k] + 3000].mean()  # 3 s from the first impulse (Methods, model fitting)
        out[1, k] = l[i0[k]:i0[k] + 3000].mean()
    return out


def units(tau):
    """Time courses at 1 kHz from the trigger, (sequence, [A, V, CORR, LAG], time). tau in ms: V, A, AV."""
    return np.array([_units(_IMP[k, 0], _IMP[k, 1], *(np.asarray(tau) / 1000)) for k in range(6)])


def zmeans(tau):
    """Time-averaged CORR and LAG, z-scored over the six sequences: (2, 6), sequence 1 first."""
    m = _means(_IMP, _I0, *(np.asarray(tau, float) / 1000))
    return (m - m.mean(1, keepdims=True)) / m.std(1, keepdims=True)


# ---- fit of the time constants -------------------------------------------------------------------
def _glm(x, k, n, link):
    """Binomial fit of intercept and slope; returns the negative log likelihood and the two values."""
    if link == "logit":
        ll = lambda e: (k * -np.logaddexp(0, -e) + (n - k) * -np.logaddexp(0, e)).sum()
        b = np.zeros(2)
        for _ in range(60):
            e = b[0] + b[1] * x
            p = expit(e)
            w = n * p * (1 - p) + 1e-9
            g = np.array([(k - n * p).sum(), ((k - n * p) * x).sum()])
            H = np.array([[w.sum(), (w * x).sum()], [(w * x).sum(), (w * x * x).sum()]])
            d = np.linalg.solve(H, g)
            f = 1.0
            while f > 1e-3 and ll(b[0] + f * d[0] + (b[1] + f * d[1]) * x) < ll(e) - 1e-9:
                f /= 2
            b = b + f * d
            if np.abs(d).max() < 1e-7:
                break
        return -ll(b[0] + b[1] * x), b
    b = _glm(x, k, n, "logit")[1] * 0.6
    f = lambda b: -(k * log_ndtr(b[0] + b[1] * x) + (n - k) * log_ndtr(-b[0] - b[1] * x)).sum()
    for _ in range(60):          # Fisher scoring for the cumulative Gaussian
        e = np.clip(b[0] + b[1] * x, -8, 8)
        P, q = np.clip(ndtr(e), 1e-12, 1 - 1e-12), np.exp(-e * e / 2) / np.sqrt(2 * np.pi)
        w, r = n * q * q / (P * (1 - P)) + 1e-9, q * (k - n * P) / (P * (1 - P))
        d = np.linalg.solve([[w.sum(), (w * x).sum()], [(w * x).sum(), (w * x * x).sum()]], [r.sum(), (r * x).sum()])
        h = 1.0
        while h > 1e-3 and f(b + h * d) > f(b) + 1e-9:
            h /= 2
        b = b + h * d
        if np.abs(d).max() < 1e-7:
            break
    return f(b), b


# Search bounds (ms) for tau_V, tau_A, tau_AV. The paper gives none; these are this attempt's.
BOUNDS = np.array([(10, 400), (10, 400), (50, 3000)], float)
WIDE = np.array([(2, 1000), (2, 1000), (10, 20000)], float)   # a variant, to show what the bounds do


def nll(tau, k, n, link="logit", bounds=BOUNDS):
    """-log likelihood of both tasks for one participant. k, n: (2, 6), sequence 1 first."""
    if np.any(tau < bounds[:, 0]) or np.any(tau > bounds[:, 1]):
        return 1e9
    z = zmeans(tau)
    return sum(_glm(z[t], k[t], n[t], link)[0] for t in (0, 1))


def fit_tau(k, n, seed, link="logit", repeats=10, particles=16, iters=25, bounds=BOUNDS):
    """Particle swarm followed by a simplex search, `repeats` times, best kept (Methods, model fitting).
    The four regression parameters are solved exactly for each set of time constants."""
    rng = np.random.default_rng(seed)
    best = []
    lo, hi = np.log(bounds).T
    f = lambda q: nll(np.exp(q), k, n, link, bounds)
    for _ in range(repeats):
        x = rng.uniform(lo, hi, (particles, 3))
        v = np.zeros_like(x)
        pb, pf = x.copy(), np.array([f(q) for q in x])
        for _ in range(iters):
            g = pb[pf.argmin()]
            v = 0.72 * v + 1.49 * rng.random(x.shape) * (pb - x) + 1.49 * rng.random(x.shape) * (g - x)
            x = np.clip(x + v, lo, hi)
            fx = np.array([f(q) for q in x])
            m = fx < pf
            pb[m], pf[m] = x[m], fx[m]
        r = optimize.minimize(f, pb[pf.argmin()], method="Nelder-Mead",
                              options=dict(xatol=1e-4, fatol=1e-6, maxiter=600))
        best.append((r.fun, *np.exp(r.x)))
    best = np.array(sorted(best))
    return best[0, 1:], best[0, 0], best


# ---- mixed models --------------------------------------------------------------------------------
def glmm(y, X, g, slope=None, n=None):
    """Logistic mixed model, random intercept per group (and a random slope, independent of it, on
    column `slope` of X), by the Laplace approximation, as lme4's glmer does by default. Wald z tests.
    y: successes, n: trials per row (default 1). Returns a dict with beta, se, p, loglik and the modes."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    n = np.ones(len(y)) if n is None else np.asarray(n, float)
    _, g = np.unique(g, return_inverse=True)
    G = g.max() + 1
    Z = np.ones((len(y), 1)) if slope is None else np.c_[np.ones(len(y)), X[:, slope]]
    q, px = Z.shape[1], X.shape[1]
    state = {"u": np.zeros((G, q))}

    def dev(par, full=False):
        b, sd = par[:px], np.exp(par[px:])
        ZS = Z * sd
        eta0, u = X @ b, state["u"]

        def pen(u):
            e = eta0 + (ZS * u[g]).sum(1)
            return e, np.bincount(g, n * np.logaddexp(0, e) - y * e, G) + 0.5 * (u ** 2).sum(1)
        e, f = pen(u)
        for _ in range(100):
            p = expit(e)
            w = n * p * (1 - p)
            H = np.empty((G, q, q))
            r = np.empty((G, q))
            for i in range(q):
                r[:, i] = np.bincount(g, ZS[:, i] * (y - n * p), G) - u[:, i]
                for j in range(q):
                    H[:, i, j] = np.bincount(g, ZS[:, i] * ZS[:, j] * w, G) + (i == j)
            d = np.linalg.solve(H, r[..., None])[..., 0]
            s = np.ones(G)
            for _ in range(30):
                e2, f2 = pen(u + s[:, None] * d)
                bad = f2 > f + 1e-10
                if not bad.any():
                    break
                s[bad] /= 2
            u, e, f = u + s[:, None] * d, e2, f2
            if np.abs(d).max() < 1e-8:
                break
        state["u"] = u
        out = f.sum() + 0.5 * np.linalg.slogdet(H)[1].sum()
        return (out, u * sd, e) if full else out

    b0 = np.zeros(px)
    for _ in range(25):
        p = expit(X @ b0)
        b0 = b0 + np.linalg.solve(X.T @ (X * (n * p * (1 - p))[:, None]) + 1e-9 * np.eye(px), X.T @ (y - n * p))
    r = optimize.minimize(dev, np.r_[b0, np.full(q, -1.0)], method="BFGS", options=dict(gtol=1e-4))
    par = r.x
    k = len(par)
    h = np.r_[1e-3 * np.maximum(1, np.abs(par[:px])), np.full(q, 1e-2)]
    # variance parameters at the boundary (sd near 0) leave the Hessian for the fixed effects
    keep = [i for i in range(k) if i < px or par[i] > -6]
    Hm = np.empty((len(keep),) * 2)
    f0 = dev(par)
    for a, i in enumerate(keep):
        for c, j in enumerate(keep[:a + 1]):
            ei, ej = np.eye(k)[i] * h[i], np.eye(k)[j] * h[j]
            if i == j:
                v = (dev(par + ei) - 2 * f0 + dev(par - ei)) / h[i] ** 2
            else:
                v = (dev(par + ei + ej) - dev(par + ei - ej) - dev(par - ei + ej) + dev(par - ei - ej)) / (4 * h[i] * h[j])
            Hm[a, c] = Hm[c, a] = v
    se = np.sqrt(np.diag(np.linalg.inv(Hm)))[:px]
    ll, u, eta = dev(par, True)
    return dict(beta=par[:px], se=se, p=2 * stats.norm.sf(np.abs(par[:px] / se)), sd=np.exp(par[px:]),
                loglik=-ll, u=u, fitted=expit(eta))


def lmm(y, X, g):
    """Linear mixed model with a random intercept per group, REML, with Satterthwaite p-values
    (Methods, model fitting: lmerTest). Returns beta, se, df, p."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    _, g = np.unique(g, return_inverse=True)
    G, n, px = g.max() + 1, len(y), X.shape[1]
    ng = np.bincount(g, minlength=G)
    gs = lambda M: np.stack([np.bincount(g, M[:, i], G) for i in range(M.shape[1])], 1)
    yX = np.c_[X, y]
    T, S = yX.T @ yX, gs(yX)
    sc = np.var(y)

    def parts(s2, t2):
        w = t2 / (s2 + ng * t2)
        M = (T - S.T @ (S * w[:, None])) / s2
        return M[:px, :px], M[:px, px], M[px, px], np.log(s2) * n + np.log1p(ng * t2 / s2).sum()

    def dev(v):
        s2, t2 = v[0], v[1]
        A, b, c, ld = parts(s2, t2)
        return ld + np.linalg.slogdet(A)[1] + c - b @ np.linalg.solve(A, b)

    r = min((optimize.minimize(lambda q: dev(np.exp(q) * sc), q0, method="Nelder-Mead",
                               options=dict(xatol=1e-7, fatol=1e-9, maxiter=2000))
             for q0 in ((-0.5, -1.5), (-0.1, -5.0))), key=lambda r: r.fun)
    v = np.exp(r.x) * sc
    A, b, _, _ = parts(*v)
    C = np.linalg.inv(A)
    beta, se = C @ b, np.sqrt(np.diag(C))
    if v[1] < 1e-6 * v[0]:      # singular fit: ordinary regression
        df = np.full(px, n - px, float)
    else:
        h = v * 1e-3
        E = np.diag(h)
        H = np.array([[(dev(v + E[i] + E[j]) - dev(v + E[i] - E[j]) - dev(v - E[i] + E[j]) + dev(v - E[i] - E[j]))
                       / (4 * h[i] * h[j]) for j in (0, 1)] for i in (0, 1)])
        W = 2 * np.linalg.inv(H)
        gr = np.array([(np.diag(np.linalg.inv(parts(*(v + E[i]))[0])) - np.diag(np.linalg.inv(parts(*(v - E[i]))[0])))
                       / (2 * h[i]) for i in (0, 1)])
        df = 2 * se ** 4 / np.einsum("ik,ij,jk->k", gr, W, gr)
    return dict(beta=beta, se=se, df=df, p=2 * stats.t.sf(np.abs(beta / se), df), var=v)


def ols(y, X):
    y, X = np.asarray(y, float), np.asarray(X, float)
    C = np.linalg.inv(X.T @ X)
    b = C @ X.T @ y
    df = len(y) - X.shape[1]
    se = np.sqrt(np.diag(C) * ((y - X @ b) ** 2).sum() / df)
    return dict(beta=b, se=se, df=np.full(len(b), df), p=2 * stats.t.sf(np.abs(b / se), df))


def z(x):
    x = np.asarray(x, float)
    return (x - x.mean()) / x.std()
