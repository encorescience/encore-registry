"""The Navigation model of Balakrishnan & Haesemeyer (2025): swim-mode transitions and swim emissions fitted
to the bouts of DANDI:000707 and DANDI:000708, and simulated fish that swim by it.

Model from the header blocks MODEL, EMISSION and SIMULATION of claims/balakrishnan-2025.yaml and from the
Stan files of https://github.com/haesemeyer/thermonavi_stan at 47c9ac0 ("Stan code") and the simulation code
named in tn_simulate.py. The paper samples the posteriors with Stan. Here the same posteriors are sampled with
four chains of an independence Metropolis sampler whose proposal is a multivariate t distribution
around the posterior mode; `fit` returns the acceptance rate and R-hat of every fit.
"""
import math

import numba as nb
import numpy as np
from scipy import optimize, stats
from scipy.special import digamma, gammainc, gammaln

import tn_simulate as V

MODES = {-1: "reversal", 0: "general", 1: "persistent"}      # index 0, 1, 2 below
DRAWS, CHAINS = 4000, 4
DISP_MAX, IBI_MAX = 10.0, 3000.0          # upper limits of the mean displacement (mm) and interval (ms)


# ------------------------------------------------------------------------------------------- designs

def x_transition(T, dT):
    return np.stack([T, dT, abs(dT), abs(T), T * dT, T * abs(dT), abs(T) * dT], -1)


def x_turn(T, dT, a):
    return np.stack([T, dT, T * dT, abs(T), abs(dT), a, a * T, a * dT, abs(a)], -1)


def x_ibi(T, dT):
    return np.stack([T, dT, T * dT, abs(T), abs(dT)], -1)


def x_disp(T, dT, p):
    return np.stack([T, dT, T * dT, abs(T), abs(dT), p, p * T, p * dT], -1)


def split(t, min_len=3, drop_first=False, thin=False, test_first=False):
    """Training and test masks: of every five trajectories in file order, four to train and one to test
    (Methods). Variants of the Stan code: drop the first bout before the length cut, thin the short
    trajectories of 24 to 26 C to one in six, put the first of each five in the test set."""
    t = t.copy()
    if drop_first:
        t = t[t.traj.values == np.r_[-1, t.traj.values[:-1]]]
        t["len"] = t.groupby("traj").traj.transform("size")
    t = t[t.len >= min_len].reset_index(drop=True)
    k = (t.traj.values != np.r_[-1, t.traj.values[:-1]]).cumsum() - 1
    test = k % 5 == (0 if test_first else 4)
    train = ~test
    if thin:
        m = t.groupby("traj").temp.transform("mean").values
        short = (m > 24) & (m < 26) & (t.len.values < 15)
        order = np.unique(k[train & short])
        train &= ~short | np.isin(k, order[::6])
    return t, train, test


# -------------------------------------------------------------------------------- likelihoods (numba)

@nb.njit(parallel=True, cache=False)
def _ll_softmax(P, X, y):
    """Log-likelihood of target modes y (0, 1; 2 is the reference) for every parameter row
    [7 + 1 values for target 0, 7 + 1 for target 1]."""
    m = X.shape[1]
    out = np.zeros(P.shape[0])
    for d in nb.prange(P.shape[0]):
        s = 0.0
        for i in range(X.shape[0]):
            a, b = P[d, m], P[d, 2 * m + 1]
            for j in range(m):
                a += X[i, j] * P[d, j]
                b += X[i, j] * P[d, m + 1 + j]
            s += (a if y[i] == 0 else b if y[i] == 1 else 0.0) - math.log(1 + math.exp(a) + math.exp(b))
        out[d] = s
    return out


@nb.njit(parallel=True, cache=False)
def _ll_turn(P, X, dens):
    """Mixture of left turns, straight swims and right turns; dens holds the three densities."""
    m = X.shape[1]
    out = np.zeros(P.shape[0])
    for d in nb.prange(P.shape[0]):
        s, c = 0.0, P[d, 2 * m]
        for i in range(X.shape[0]):
            a = b = c
            for j in range(m):
                a += X[i, j] * P[d, j]
                b += X[i, j] * P[d, m + j]
            ea, eb = math.exp(a), math.exp(b)
            s += math.log((ea * dens[i, 0] + dens[i, 1] + eb * dens[i, 2]) / (1 + ea + eb))
        out[d] = s
    return out


@nb.njit(parallel=True, cache=False)
def _ll_gamma(P, X, y, logy, rate, top, m0, s0):
    m = X.shape[1]
    out = np.zeros(P.shape[0])
    lr = math.log(rate)
    for d in nb.prange(P.shape[0]):
        s = 0.0
        for i in range(X.shape[0]):
            e = P[d, m]
            for j in range(m):
                e += X[i, j] * P[d, j]
            mu = top / (1 + math.exp(-e))
            k = mu * rate
            s += k * lr - math.lgamma(k) + (k - 1) * logy[i] - rate * y[i]
            if s0 > 0:
                s -= 0.5 * ((mu - m0) / s0) ** 2
        out[d] = s
    return out


# ------------------------------------------------------------------------------------------- sampling

def sample(logpost, grad, dim, rng, start=None, draws=DRAWS):
    """Posterior mode by BFGS, then `CHAINS` chains of independence Metropolis. `logpost` takes an array
    of parameter rows."""
    r = optimize.minimize(lambda p: -logpost(p[None])[0], np.zeros(dim) if start is None else start,
                          jac=lambda p: -grad(p), method="BFGS", options={"gtol": 1e-2, "maxiter": 500})
    p0, h = r.x, 1e-4
    H = np.array([(grad(p0 + h * e) - grad(p0 - h * e)) / (2 * h) for e in np.eye(dim)])
    C = np.linalg.inv(-(H + H.T) / 2)
    L, df = np.linalg.cholesky(C), 10
    n = draws + CHAINS
    z = rng.normal(size=(n, dim)) / np.sqrt(rng.chisquare(df, n) / df)[:, None]
    prop = p0 + z @ L.T
    logq = -(df + dim) / 2 * np.log1p((z ** 2).sum(1) / df)
    w = (logpost(prop) - logq).reshape(CHAINS, -1)
    prop = prop.reshape(CHAINS, -1, dim)
    u = np.log(rng.uniform(size=w.shape))
    chains, acc = np.zeros((CHAINS, draws // CHAINS, dim)), 0
    for c in range(CHAINS):
        cur = 0
        for i in range(1, w.shape[1]):
            if u[c, i] < w[c, i] - w[c, cur]:
                cur, acc = i, acc + 1
            chains[c, i - 1] = prop[c, cur]
    n_ = chains.shape[1]
    W, B_ = chains.var(1, ddof=1).mean(0), n_ * chains.mean(1).var(0, ddof=1)
    rhat = np.sqrt(((n_ - 1) / n_ * W + B_ / n_) / W).max()
    return chains.reshape(-1, dim), {"acceptance": acc / draws, "rhat": rhat}


def whiten(X):
    """Stan's QR step: X = Q R with Q scaled to unit variance; returns Q and the inverse of R."""
    n = len(X)
    Q, R = np.linalg.qr(X)
    sg = np.sign(np.diag(R))
    return Q * sg * np.sqrt(n - 1), np.linalg.inv(R * sg[:, None] / np.sqrt(n - 1))


def fit_transitions(t, train, rng, constant=False, draws=DRAWS):
    """Coefficients (draws x source mode x 7 inputs x 2 targets) and intercepts (draws x source x 2) in the
    units of the inputs. The three source modes have separate parameters, so they are fitted apart; the QR
    step is over all training bouts, as in the Stan code."""
    X = x_transition(t.temp.values - 25, t.dT.values)[train]
    traj, mode = t.traj.values[train], t.state.values[train] + 1
    Q, Ri = whiten(X)
    go = np.r_[False, traj[1:] == traj[:-1]]
    src = np.r_[0, mode[:-1]]
    coef, icept, info = np.zeros((draws, 3, 7, 2)), np.zeros((draws, 3, 2)), {}
    m = 0 if constant else 7
    for s in range(3):
        k = go & (src == s)
        q, y = np.ascontiguousarray(Q[k][:, :m]), mode[k]

        def lp(P):
            return _ll_softmax(P, q, y) - (P ** 2).sum(1) / 200

        def grad(p):
            e = np.stack([q @ p[:m] + p[m], q @ p[m + 1:2 * m + 1] + p[2 * m + 1]], 1)
            pr = np.exp(e) / (1 + np.exp(e).sum(1, keepdims=True))
            r = np.stack([y == 0, y == 1], 1) - pr
            return np.r_[r[:, 0] @ q, r[:, 0].sum(), r[:, 1] @ q, r[:, 1].sum()] - p / 100
        P, info[MODES[s - 1]] = sample(lp, grad, 2 * (m + 1), rng, draws=draws)
        icept[:, s] = P[:, [m, 2 * m + 1]]
        if m:
            coef[:, s, :, 0], coef[:, s, :, 1] = P[:, :7] @ Ri.T, P[:, 8:15] @ Ri.T
    return coef, icept, info


def transition_matrix(coef, icept, T, dT):
    """Transition probabilities (..., 3 sources, 3 targets) for one draw at temperatures T and changes dT."""
    x = x_transition(np.asarray(T, float) - 25, np.asarray(dT, float))
    e = np.einsum("...j,sjk->...sk", x, coef) + icept
    e = np.concatenate([e, np.zeros(e.shape[:-1] + (1,))], -1)
    p = np.exp(e - e.max(-1, keepdims=True))
    return p / p.sum(-1, keepdims=True)


def turn_densities(a, bg):
    with np.errstate(divide="ignore", invalid="ignore"):
        g = np.exp(stats.gamma.logpdf(np.abs(a), bg["alpha"], scale=1 / bg["beta"]))
    return np.stack([np.where(a < 0, g, 0), stats.norm.pdf(a, 0, bg["sd"]), np.where(a > 0, g, 0)], 1)


def background_turn(a):
    """Mixture of a zero-mean Gaussian and two mirrored Gammas, without inputs (turn_GMM.stan), by maximum
    likelihood; at tens of thousands of bouts this is the posterior mean the paper uses."""
    def nll(p):
        mu, sd, var, w = np.exp(p[0]), np.exp(p[1]), np.exp(p[2]), 1 / (1 + np.exp(-p[3]))
        d = turn_densities(a, {"alpha": mu * mu / var, "beta": mu / var, "sd": sd})
        return -np.log((1 - w) * (d[:, 0] + d[:, 2]) / 2 + w * d[:, 1]).sum()
    r = optimize.minimize(nll, [np.log(30), np.log(5), np.log(500), 0], method="Nelder-Mead",
                          options={"maxiter": 2000, "xatol": 1e-4, "fatol": 1e-2})
    mu, sd, var, w = np.exp(r.x[0]), np.exp(r.x[1]), np.exp(r.x[2]), 1 / (1 + np.exp(-r.x[3]))
    return {"alpha": mu * mu / var, "beta": mu / var, "sd": sd, "mix": np.array([(1 - w) / 2, w, (1 - w) / 2])}


def background_gamma(y):
    a, _, scale = stats.gamma.fit(y, floc=0)
    return {"alpha": a, "beta": 1 / scale}


def fit_turn(X, a, rng):
    bg = background_turn(a)
    dens = turn_densities(a, bg)
    Q, Ri = whiten(X)
    Q = np.ascontiguousarray(Q)

    def lp(P):
        return _ll_turn(P, Q, dens) - (P ** 2).sum(1) / 8

    def grad(p):
        ea, eb = np.exp(Q @ p[:9] + p[18]), np.exp(Q @ p[9:18] + p[18])
        num, den = ea * dens[:, 0] + dens[:, 1] + eb * dens[:, 2], 1 + ea + eb
        ga, gb = ea * dens[:, 0] / num - ea / den, eb * dens[:, 2] / num - eb / den
        return np.r_[ga @ Q, gb @ Q, (ga + gb).sum()] - p / 4
    P, info = sample(lp, grad, 19, rng)
    return {**bg, "coef": np.stack([P[:, :9] @ Ri.T, P[:, 9:18] @ Ri.T], 1), "icept": P[:, 18], "info": info}


def fit_gamma(X, y, top, rng, bout_prior=None):
    """Gamma GLM with mean top / (1 + exp(-input)) and the rate of the fit without inputs. `bout_prior`
    (mean, SD) adds the Stan code's normal density on the mean of every bout (variant)."""
    bg = background_gamma(y)
    Q, Ri = whiten(X)
    Q, ly, m = np.ascontiguousarray(Q), np.log(y), X.shape[1]
    m0, s0 = bout_prior or (0.0, 0.0)

    def lp(P):
        return _ll_gamma(P, Q, y, ly, bg["beta"], top, m0, s0) - (P ** 2).sum(1) / 2

    def grad(p):
        mu = top / (1 + np.exp(-(Q @ p[:m] + p[m])))
        g = bg["beta"] * (np.log(bg["beta"]) - digamma(mu * bg["beta"]) + ly)
        if s0:
            g -= (mu - m0) / s0 ** 2
        g *= mu * (1 - mu / top)
        return np.r_[g @ Q, g.sum()] - p
    q = np.clip(y.mean() / top, .01, .99)
    P, info = sample(lp, grad, m + 1, rng, start=np.r_[np.zeros(m), np.log(q / (1 - q))])
    return {**bg, "coef": P[:, :m] @ Ri.T, "icept": P[:, m], "info": info}


def flip(a, prev, rng):
    s = np.where(rng.uniform(size=len(a)) > 0.5, -1, 1)
    return a * s, prev * s


def fit_emissions(t, train, rng, bout_prior=False):
    out = {}
    for s in range(3):
        d = t[train & (t.state.values == s - 1)]
        T, dT = d.temp.values - 25, d.dT.values
        a, pa = flip(d.angle.values, d.prev_angle.values, rng)
        ok = np.isfinite(d.last_disp.values) & (d.disp.values > 0)
        out[s] = {"turn": fit_turn(x_turn(T, dT, pa), a, rng),
                  "disp": fit_gamma(x_disp(T, dT, d.last_disp.values - 2)[ok], d.disp.values[ok], DISP_MAX, rng,
                                    (2.0, 4.0) if bout_prior else None),
                  "ibi": fit_gamma(x_ibi(T, dT), d.ibi.values, IBI_MAX, rng, (1000.0, 1000.0) if bout_prior else None)}
    return out


# ------------------------------------------------------------------------------- held-out likelihood

def transition_ll(t, test, train, coef, icept, const, rng, n=100):
    """Log-likelihood per transition of the test modes under chance, constant and stimulus models for n
    posterior draws; plain mean (Methods, up to the number of transitions) and the Stan code's mean weighted by the
    inverse training frequency of the mode."""
    d = t[test]
    go = np.r_[False, d.traj.values[1:] == d.traj.values[:-1]]
    y = d.state.values + 1
    src = np.r_[0, y[:-1]][go]
    y, T, dT = y[go], d.temp.values[go], d.dT.values[go]
    f = np.bincount(t.state.values[train] + 1) / train.sum()
    w = 1 / f[y]
    i = np.arange(len(y))
    rows = {"chance": [np.log(f[y])] * n, "constant": [], "stimulus": []}
    for k in rng.integers(0, DRAWS, n):
        p = transition_matrix(np.zeros((3, 7, 2)), const[k], T, dT)
        rows["constant"].append(np.log(p[i, src, y]))
    for k in rng.integers(0, DRAWS, n):
        p = transition_matrix(coef[k], icept[k], T, dT)
        rows["stimulus"].append(np.log(p[i, src, y]))
    return ({m: np.array([v.mean() for v in r]) for m, r in rows.items()},
            {m: np.array([(v * w).sum() / w.sum() for v in r]) for m, r in rows.items()}, len(y))


def gamma_logpdf(y, mu, rate, half=None):
    """Log density, or (half given, Stan code) log probability of y plus or minus `half`."""
    k = mu * rate
    if half is None:
        return k * np.log(rate) - gammaln(k) + (k - 1) * np.log(y) - rate * y
    p = gammainc(k, rate * (y + half)) - gammainc(k, rate * np.maximum(y - half, 0))
    return np.log(np.maximum(p, np.exp(-16)))


def emission_ll(t, test, fits, rng, n=100, interval=False):
    """Mean log-likelihood per held-out bout, minus that of the chance model, per draw."""
    out = {}
    for s in range(3):
        d = t[test & (t.state.values == s - 1)]
        d = d[np.isfinite(d.last_disp) & (d.disp > 0)]
        T, dT = d.temp.values - 25, d.dT.values
        a, pa = flip(d.angle.values, d.prev_angle.values, rng)
        f = fits[s]["turn"]
        dens, X = turn_densities(a, f), x_turn(T, dT, pa)
        base = np.log(dens @ f["mix"]).mean()
        r = []
        for k in rng.integers(0, DRAWS, n):
            ea, eb = np.exp(X @ f["coef"][k, 0] + f["icept"][k]), np.exp(X @ f["coef"][k, 1] + f["icept"][k])
            r.append(np.log((ea * dens[:, 0] + dens[:, 1] + eb * dens[:, 2]) / (1 + ea + eb)).mean() - base)
        out[MODES[s - 1], "turn"] = np.array(r)
        for name, X, y, top, half in (("disp", x_disp(T, dT, d.last_disp.values - 2), d.disp.values, DISP_MAX, .14),
                                      ("ibi", x_ibi(T, dT), d.ibi.values, IBI_MAX, 10.0)):
            f = fits[s][name]
            half = half if interval else None
            base = gamma_logpdf(y, f["alpha"] / f["beta"], f["beta"], half).mean()
            out[MODES[s - 1], name] = np.array([
                gamma_logpdf(y, top / (1 + np.exp(-(X @ f["coef"][k] + f["icept"][k]))), f["beta"], half).mean() - base
                for k in rng.integers(0, DRAWS, n)])
    return out


# ------------------------------------------------------------------------------------------ simulation

@nb.njit(cache=False)
def _simulate(seed, front, back, end, C, I, tc, ti, ta, tb, tsd, dc, di, drate, ic, ii, irate, lo, width, nbins, table):
    np.random.seed(seed)
    hist = np.zeros(nbins)
    nd = I.shape[0]
    y, x, heading = np.random.randint(0, end) * 1.0, np.random.randint(0, 300) * 1.0, np.random.uniform(0, 2 * np.pi)
    T = front + (back - front) * y / end
    dT, frame, mode, pa, pd_ = 0.0, 0, 1, 0.0, 2.0
    n = 0
    while frame < V.FRAMES:
        t = T - 25
        k = np.random.randint(nd)
        X = np.array([t, dT, abs(dT), abs(t), t * dT, t * abs(dT), abs(t) * dT])
        e0, e1 = I[k, mode, 0], I[k, mode, 1]
        for j in range(7):
            e0 += C[k, mode, j, 0] * X[j]
            e1 += C[k, mode, j, 1] * X[j]
        m = max(e0, e1, 0.0)
        p0, p1, p2 = math.exp(e0 - m), math.exp(e1 - m), math.exp(-m)
        u = np.random.random() * (p0 + p1 + p2)
        mode = 0 if u < p0 else 1 if u < p0 + p1 else 2
        base = np.array([t, dT, t * dT, abs(t), abs(dT)])
        # interbout interval
        k = np.random.randint(nd)
        e = ii[mode, k]
        for j in range(5):
            e += ic[mode, k, j] * base[j]
        mu = 3000.0 / (1 + math.exp(-e))
        ibi = 1e9
        for _ in range(11):
            ibi = np.random.gamma(mu * irate[mode], 1 / irate[mode])
            if ibi <= 4500:
                break
        if ibi > 4500:
            ibi = 1500.0
        # displacement
        k = np.random.randint(nd)
        q = pd_ - 2
        e = di[mode, k] + dc[mode, k, 5] * q + dc[mode, k, 6] * q * t + dc[mode, k, 7] * q * dT
        for j in range(5):
            e += dc[mode, k, j] * base[j]
        mu = 10.0 / (1 + math.exp(-e))
        disp = 1e9
        for _ in range(11):
            disp = np.random.gamma(mu * drate[mode], 1 / drate[mode])
            if disp <= 15:
                break
        if disp > 15:
            disp = 5.0
        # turn
        k = np.random.randint(nd)
        A = np.array([t, dT, t * dT, abs(t), abs(dT), pa, pa * t, pa * dT, abs(pa)])
        e0 = e1 = ti[mode, k]
        for j in range(9):
            e0 += tc[mode, k, 0, j] * A[j]
            e1 += tc[mode, k, 1, j] * A[j]
        m = max(e0, e1, 0.0)
        p0, p1, p2 = math.exp(e0 - m), math.exp(-m), math.exp(e1 - m)
        u = np.random.random() * (p0 + p1 + p2)
        sg = -1.0 if u < p0 else 0.0 if u < p0 + p1 else 1.0
        angle = 1e9
        for _ in range(11):
            angle = np.random.normal(0, tsd[mode]) if sg == 0 else sg * np.random.gamma(ta[mode], 1 / tb[mode])
            if abs(angle) <= 150:
                break
        if abs(angle) > 150:
            angle = 75.0 * np.sign(angle)
        x2, y2, heading = V.move(x, y, heading, angle, disp, end)
        T2 = front + (back - front) * y2 / end
        wait = int(ibi / 10)
        V.add_path(hist, frame, wait, T, T2, lo, width)
        if n < table.shape[0]:
            table[n, 0], table[n, 1], table[n, 2], table[n, 3] = frame + wait, math.hypot(x2 - x, y2 - y) / V.PX, angle, ibi
            table[n, 4], table[n, 5], table[n, 6], table[n, 7], table[n, 8] = T, dT, x, y, mode - 1
            n += 1
        frame += wait + V.MOVE
        dT, x, y, T, pa, pd_ = T2 - T, x2, y2, T2, angle, disp
    return hist, n


@nb.njit(parallel=True, cache=False)
def _many(seeds, front, back, end, C, I, tc, ti, ta, tb, tsd, dc, di, drate, ic, ii, irate, lo, width, nbins, tables):
    H, N = np.zeros((seeds.size, nbins)), np.zeros(seeds.size, np.int64)
    for i in nb.prange(seeds.size):
        H[i], N[i] = _simulate(seeds[i], front, back, end, C, I, tc, ti, ta, tb, tsd, dc, di, drate, ic, ii, irate,
                               lo, width, nbins, tables[np.int64(i) if tables.shape[0] > 1 else np.int64(0)])
    return H, N


def simulate(regime, bins, coef, icept, em, rng, n=200, keep=False):
    """n simulated fish: histograms of temperature over the frames 12,000 to 180,000, and, if `keep`, the
    bouts. Every bout takes separate random posterior draws for its mode, interval, displacement and turn."""
    front, back, end = V.REGIMES[regime]
    g = lambda part, key: np.array([em[s][part][key] for s in range(3)])
    tables = np.zeros((n if keep else 1, V.MAX_BOUTS if keep else 0, 9))
    H, N = _many(rng.integers(0, 2 ** 31, n), front, back, end, np.ascontiguousarray(coef), np.ascontiguousarray(icept),
                 g("turn", "coef"), g("turn", "icept"), g("turn", "alpha"), g("turn", "beta"), g("turn", "sd"),
                 g("disp", "coef"), g("disp", "icept"), g("disp", "beta"), g("ibi", "coef"), g("ibi", "icept"),
                 g("ibi", "beta"), bins[0], bins[1] - bins[0], len(bins) - 1, tables)
    return (H, [tables[i, :N[i]] for i in range(n)]) if keep else H


def test_between(P, Ha, Hb, rng, n=10000):
    """Permutation of simulations between two models; p that the difference in KL is as large by chance."""
    obs = V.kl(P, Ha.sum(0)) - V.kl(P, Hb.sum(0))
    H = np.vstack([Ha, Hb])
    tot, c = H.sum(0), 0
    for _ in range(n):
        s = H[rng.permutation(len(H))[:len(Ha)]].sum(0)
        c += abs(V.kl(P, s) - V.kl(P, tot - s)) >= abs(obs)
    return obs, (c + 1) / (n + 1)


def test_uniform(P, H, rng, n=10000):
    """Bootstrap of simulations: how often their KL divergence is not below that of a uniform distribution."""
    u = V.kl(P, np.ones(len(P)))
    b = np.array([V.kl(P, H[rng.integers(0, len(H), len(H))].sum(0)) for _ in range(n)])
    return u, (np.sum(b >= u) + 1) / (n + 1), np.percentile(b, [2.5, 97.5])
