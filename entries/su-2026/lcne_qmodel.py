"""Hierarchical Q-learning model of aind_stan_fit_sim (89371ee, stan_qLearning_5params.stan),
fitted per mouse by a Metropolis-within-Gibbs sampler written here in place of Stan.

Same likelihood and priors: separate learning rates for negative (aN) and positive (aP) prediction
errors, forgetting (aF) of the unchosen side, inverse temperature (beta), side bias. Session values
are Phi_approx(mu + sigma z), z ~ N(0,1), mu ~ N(0,1), sigma ~ half-Cauchy(0, 0.2), bias ~ N(0,20).
"""
from concurrent.futures import ProcessPoolExecutor

import numba as nb
import numpy as np


@nb.njit(cache=False, fastmath=True)
def phi(x):
    return 1.0 / (1.0 + np.exp(-(0.07056 * x ** 3 + 1.5976 * x)))


@nb.njit(cache=False)
def loglik(c, o, th):
    """th = aN, aP, aF, beta, bias in natural units."""
    ql = qr = ll = 0.0
    for t in range(len(c)):
        x = th[3] * (qr - ql) + th[4]
        if c[t] == 1:
            ll -= np.log1p(np.exp(-x)) if x > -30 else -x
            pe = o[t] - qr
            qr += (th[0] if pe < 0 else th[1]) * pe
            ql *= th[2]
        else:
            ll -= np.log1p(np.exp(x)) if x < 30 else x
            pe = o[t] - ql
            ql += (th[0] if pe < 0 else th[1]) * pe
            qr *= th[2]
    return ll


@nb.njit(cache=False)
def trajectory(c, o, th, out):
    """Adds Ql, Qr, Q chosen, prediction error and p(choice made) of one draw to `out`."""
    ql = qr = 0.0
    for t in range(len(c)):
        p = 1.0 / (1.0 + np.exp(-(th[3] * (qr - ql) + th[4])))
        out[0, t] += ql
        out[1, t] += qr
        if c[t] == 1:
            pe = o[t] - qr
            out[2, t] += qr
            out[4, t] += p
            qr += (th[0] if pe < 0 else th[1]) * pe
            ql *= th[2]
        else:
            pe = o[t] - ql
            out[2, t] += ql
            out[4, t] += 1 - p
            ql += (th[0] if pe < 0 else th[1]) * pe
            qr *= th[2]
        out[3, t] += pe


@nb.njit(cache=False)
def natural(eta):
    r = np.empty(5)
    r[0], r[1], r[2] = phi(eta[0]), phi(eta[1]), phi(eta[2])
    r[3] = 10 * phi(eta[3])
    r[4] = eta[4]
    return r


@nb.njit(cache=False)
def chain(C, O, start, n_iter, n_warm, thin, seed):
    """C, O: concatenated trials; start: session borders. eta = mu + sigma z (first 4), bias."""
    np.random.seed(seed)
    S = len(start) - 1
    mu = np.random.normal(0.0, 0.5, 4)
    sg = np.full(4, 0.3)
    eta = np.empty((S, 5))
    ll = np.empty(S)
    L = np.zeros((S, 5, 5))
    mean = np.zeros((S, 5))
    cov = np.zeros((S, 5, 5))
    scale = np.full(S, 0.6)
    for s in range(S):
        for k in range(4):
            eta[s, k] = mu[k] + 0.3 * np.random.normal()
            L[s, k, k] = 0.3
        eta[s, 4] = 0.2 * np.random.normal()
        L[s, 4, 4] = 0.3
        ll[s] = loglik(C[start[s]:start[s + 1]], O[start[s]:start[s + 1]], natural(eta[s]))
    step_mu = np.full(4, 0.2)
    step_sg = np.full(4, 0.4)
    n_keep = (n_iter - n_warm) // thin
    keep = np.empty((n_keep, S, 5))
    keep_h = np.empty((n_keep, 8))
    lnew = np.empty(S)
    kk = 0
    for it in range(n_iter):
        g = 1.0 / np.sqrt(it + 1.0) if it < n_warm else 0.0
        # session parameters, adaptive random walk
        for rep in range(3 * S):
            s = rep % S
            # one step in six is three times longer, to leave local modes
            f = scale[s] * (3.0 if rep // S == 2 and it % 2 == 0 else 1.0)
            new = eta[s] + f * (L[s] @ np.random.standard_normal(5))
            l1 = loglik(C[start[s]:start[s + 1]], O[start[s]:start[s + 1]], natural(new))
            d = l1 - ll[s] - (new[4] ** 2 - eta[s, 4] ** 2) / 800.0
            for k in range(4):
                d -= ((new[k] - mu[k]) ** 2 - (eta[s, k] - mu[k]) ** 2) / (2 * sg[k] ** 2)
            a = min(1.0, np.exp(min(0.0, d)))
            if np.random.random() < a:
                eta[s] = new
                ll[s] = l1
            if it < n_warm and rep // S < 2:
                scale[s] = scale[s] * np.exp(min(0.3, 3 * g) * (a - 0.27))
                w = max(1.0 / (2 * it + 20.0), 0.002)
                dlt = eta[s] - mean[s]
                mean[s] += w * dlt
                for i in range(5):
                    for j in range(5):
                        cov[s, i, j] = (1 - w) * (cov[s, i, j] + w * dlt[i] * dlt[j])
                if it >= 200 and it % 50 == 0 and rep < S:
                    M = cov[s].copy()
                    for i in range(5):
                        M[i, i] += 1e-4
                    L[s] = np.linalg.cholesky(M)
        # group values given the sessions (centred)
        for k in range(4):
            v = 1.0 / (1.0 + S / sg[k] ** 2)
            mu[k] = v * eta[:, k].sum() / sg[k] ** 2 + np.sqrt(v) * np.random.normal()
            ss = ((eta[:, k] - mu[k]) ** 2).sum()
            for _ in range(3):
                s1 = sg[k] * np.exp(step_sg[k] * np.random.normal())
                d = (-(S - 1) * np.log(s1 / sg[k]) - ss / 2 * (1 / s1 ** 2 - 1 / sg[k] ** 2)
                     - np.log((1 + (s1 / 0.2) ** 2) / (1 + (sg[k] / 0.2) ** 2)))
                if np.log(np.random.random()) < d and s1 > 1e-3:
                    sg[k] = s1
        # group values with z held (non-centred), which mixes when sigma is small
        for k in range(it % 4, it % 4 + 1):
            for which in range((it // 4) % 2, (it // 4) % 2 + 1):
                m1, s1 = mu[k], sg[k]
                jac = 0.0
                if which == 0:
                    m1 = mu[k] + step_mu[k] * np.random.normal()
                else:
                    s1 = sg[k] * np.exp(step_sg[k] * np.random.normal())
                    jac = np.log(s1 / sg[k])
                d = jac - (m1 ** 2 - mu[k] ** 2) / 2 - np.log((1 + (s1 / 0.2) ** 2) / (1 + (sg[k] / 0.2) ** 2))
                for s in range(S):
                    e = eta[s].copy()
                    e[k] = m1 + s1 * (eta[s, k] - mu[k]) / sg[k]
                    lnew[s] = loglik(C[start[s]:start[s + 1]], O[start[s]:start[s + 1]], natural(e))
                    d += lnew[s] - ll[s]
                a = min(1.0, np.exp(min(0.0, d)))
                if np.random.random() < a and s1 > 1e-3:
                    for s in range(S):
                        eta[s, k] = m1 + s1 * (eta[s, k] - mu[k]) / sg[k]
                        ll[s] = lnew[s]
                    mu[k], sg[k] = m1, s1
                if it < n_warm:
                    if which == 0:
                        step_mu[k] *= np.exp(min(0.3, 3 * g) * (a - 0.4))
                    else:
                        step_sg[k] *= np.exp(min(0.3, 3 * g) * (a - 0.4))
        if it >= n_warm and (it - n_warm) % thin == 0 and kk < n_keep:
            keep[kk] = eta
            keep_h[kk, :4] = mu
            keep_h[kk, 4:] = sg
            kk += 1
    return keep, keep_h


def rhat(x):
    """Split R-hat over axis (chain, draw)."""
    n = x.shape[1] // 2
    y = np.concatenate([x[:, :n], x[:, n:2 * n]])
    w = y.var(1, ddof=1).mean(0)
    b = n * y.mean(1).var(0, ddof=1)
    return np.sqrt(((n - 1) / n * w + b / n) / np.where(w > 0, w, np.nan))


def phi_all(K):
    """Draws in natural units, the scale on which the values are used."""
    r = K.copy()
    x = np.clip(K[..., :4], -8, 8)
    r[..., :4] = 1 / (1 + np.exp(-(0.07056 * x ** 3 + 1.5976 * x)))
    r[..., 3] *= 10
    return r


def fit_mouse(job):
    """job = (mouse, [choice arrays], [outcome arrays], seed, n_iter)"""
    mouse, ch, ou, seed, n_iter = job
    start = np.r_[0, np.cumsum([len(c) for c in ch])]
    C = np.concatenate(ch).astype(np.float64)
    O = np.concatenate(ou).astype(np.float64)
    ks, hs = zip(*[chain(C, O, start, n_iter, n_iter // 3, 4, seed + 1000 * k) for k in range(4)])
    K, H = np.stack(ks), np.stack(hs)
    draws = K.reshape(-1, *K.shape[2:])
    pick = np.linspace(0, len(draws) - 1, 1000).astype(int)
    par, traj = [], []
    for s in range(len(ch)):
        nat = np.array([natural(d) for d in draws[:, s]])
        par.append(nat.mean(0))
        out = np.zeros((5, len(ch[s])))
        for i in pick:
            trajectory(ch[s].astype(np.float64), ou[s].astype(np.float64), nat[i], out)
        traj.append(out / len(pick))
    return mouse, np.array(par), traj, rhat(phi_all(K)), rhat(H)


def fit_all(sessions, seed=1, n_iter=6000, workers=4):
    """sessions: list of (mouse, choice, outcome). Returns per-session parameters, trajectories."""
    mice = sorted({m for m, _, _ in sessions})
    idx = {m: [i for i, s in enumerate(sessions) if s[0] == m] for m in mice}
    jobs = [(m, [sessions[i][1] for i in idx[m]], [sessions[i][2] for i in idx[m]], seed + j, n_iter)
            for j, m in enumerate(mice)]
    jobs.sort(key=lambda j: -sum(map(len, j[1])))
    par = np.full((len(sessions), 5), np.nan)
    rh = np.full((len(sessions), 5), np.nan)
    traj = [None] * len(sessions)
    group_rhat = {}
    with ProcessPoolExecutor(workers) as ex:
        for m, p, t, r, h in ex.map(fit_mouse, jobs):
            for k, i in enumerate(idx[m]):
                par[i], traj[i], rh[i] = p[k], t[k], r[k]
            group_rhat[m] = h
    return par, traj, rh, group_rhat
