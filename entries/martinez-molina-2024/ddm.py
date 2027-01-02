"""Hierarchical drift diffusion models of Martinez-Molina et al. (2024), fitted with NUTS.

The paper fits them in JAGS (Gibbs and Metropolis sampling). JAGS is a system library that the locked Python
environment cannot hold, so the same posterior is sampled here with the No-U-Turn sampler of `nutpie`, from a
log density and gradient written below. Model and priors follow the claims file (BAYES, which cites the Methods,
Equations 1 to 14, and the JAGS files of Zenodo 10.5281/zenodo.13919426):

- RT ~ Wiener(boundary, tau, 0.5, drift), drift and tau common to the group;
- boundary = b0 + sum of regressors, participant-level betas normal around group means;
- group means normal(0, precision 0.001), group SDs uniform(0.001, 10), drift normal(0, precision 1);
- learning rate alpha per participant beta(mu k, (1 - mu) k), mu uniform(0, 1), k uniform(0.001, 10);
- tau uniform on the range the model file gives. A tau above the shortest fitted RT has likelihood zero, so the
  range is cut there, which leaves the posterior as it is.
The Bernoulli variable A of Equation 14 is summed out, which gives the same posterior for theta.
Chains: 3, as the paper; 200 to 1000 kept samples each, as the notebook states (Methods: 3000 samples in all). NUTS samples are close to independent, so
they are not thinned. Standard choices that cannot change a result: the number of tuning steps, the parameterisation.
"""
import math

import numpy as np
from numba import njit

LOG2PI = math.log(2 * math.pi)


@njit(cache=False, nogil=True, error_model="numpy")
def _digamma(x):
    r = 0.0
    while x < 6.0:
        r -= 1.0 / x
        x += 1.0
    f = 1.0 / (x * x)
    return r + math.log(x) - 0.5 / x - f * (1 / 12.0 - f * (1 / 120.0 - f * (1 / 252.0 - f * (1 / 240.0 - f / 132.0))))


@njit(cache=False, nogil=True, error_model="numpy")
def _logf0(u):
    """log of the first-passage density for unit boundary, no drift, start in the middle, and its derivative in u."""
    if u < 0.05:                                  # the next term of the series is below 1e-8 of the first
        return -0.5 * LOG2PI - 1.5 * math.log(u) - 0.125 / u + math.log(0.5), -1.5 / u + 0.125 / (u * u)
    if u < 0.3:                                   # series for short times
        s = 0.0
        ds = 0.0
        for k in range(-2, 2):
            w = 0.5 + 2 * k
            e = math.exp(-(w * w - 0.25) / (2 * u))    # 0.25 taken out to avoid underflow
            s += w * e
            ds += w * e * (w * w - 0.25) / (2 * u * u)
        return -0.5 * LOG2PI - 1.5 * math.log(u) - 0.125 / u + math.log(s), -1.5 / u + 0.125 / (u * u) + ds / s
    s = 0.0
    ds = 0.0
    p2 = math.pi * math.pi / 2
    for j in range(3):                            # series for long times, odd terms only
        k = 2 * j + 1
        sg = 1.0 if j % 2 == 0 else -1.0
        e = math.exp(-(k * k - 1) * p2 * u)
        s += sg * k * e
        ds += -sg * k * (k * k - 1) * p2 * e
    return math.log(math.pi) - p2 * u + math.log(s), -p2 + ds / s


@njit(cache=False, nogil=True, error_model="numpy")
def wiener(rt, a, tau, v):
    """log density of an RT (negative: lower boundary) and its derivatives in a, tau and v; start 0.5."""
    sg = 1.0 if rt > 0 else -1.0
    t = abs(rt) - tau
    if a <= 1e-6 or t <= 0:
        return -1e10, 0.0, 0.0, 0.0
    l0, d0 = _logf0(t / (a * a))
    lp = -2 * math.log(a) + sg * v * a / 2 - v * v * t / 2 + l0
    return lp, -2 / a + sg * v / 2 - 2 * t / (a * a * a) * d0, v * v / 2 - d0 / (a * a), sg * a / 2 - v * t


@njit(cache=False, nogil=True, error_model="numpy")
def lognormal(rt, m, sd):
    """log density of an RT with log RT normal(m, sd), and its derivatives in m and sd (Supplementary Table 1 models)."""
    z = (math.log(rt) - m) / sd
    return -math.log(rt) - math.log(sd) - 0.5 * LOG2PI - 0.5 * z * z, z / sd, (z * z - 1) / sd


@njit(cache=False, nogil=True, error_model="numpy")
def _sigmoid(x):
    return 1 / (1 + math.exp(-x)) if x > -700 else 0.0


@njit(cache=False, nogil=True, error_model="numpy")
def _subject(lo, hi, b, al, A, v, tau, ver, d, pw, g, gA, out):
    """Log likelihood of one participant's trials lo..hi; adds to gradients g (betas, alpha, drift, tau) and gA."""
    rt, fit, conf, first, nseq, F, isex, exfix, q0, acc, G, logn = d
    K = F.shape[1]
    KA = G.shape[1]
    Q = q0
    dQ = 0.0
    L = 0.0
    for i in range(lo, hi):
        if exfix.shape[0] == 0:
            if first[i] or i == lo:
                Q = q0
                dQ = 0.0
            else:
                c = conf[i - 1]
                dQ = dQ * (1 - al) + (c - Q)
                Q = Q + al * (c - Q)
            if not fit[i]:
                continue
            if ver == 0:                          # Ex by Equation 3
                m = nseq[i] - 1
                base = max(1 - Q, 1e-12)
                ex = 1 - base ** m
                dex = m * base ** (m - 1) * dQ if m > 0 else 0.0
            else:                                 # Ex = Q
                ex = Q
                dex = dQ
        else:
            if not fit[i]:
                continue
            ex = exfix[i]
            dex = 0.0
        y = 0.0
        sl = 0.0
        cc = 0.0
        for k in range(K):
            x = F[i, k] * (ex if isex[k] else 1.0)
            y += b[k] * x
            if isex[k]:
                sl += b[k] * F[i, k]
            if pw[k]:
                cc += b[k] * x
        if logn:                                  # tau holds the SD of log RT, the drift is unused
            l, ga, gt = lognormal(rt[i], y, tau)
            gv = 0.0
        else:
            l, ga, gt, gv = wiener(rt[i], y, tau, v)
        gcc = 0.0
        if KA > 0 and acc[i] >= 0:                # accuracy of the next Nogo (Equations 9 and 13)
            z = A[0] + A[1] * cc
            for k in range(2, KA):
                z += A[k] * G[i, k]
            p = _sigmoid(z)
            l += -math.log1p(math.exp(-z)) if acc[i] == 1 else -math.log1p(math.exp(z))
            r = acc[i] - p
            gA[0] += r
            gA[1] += r * cc
            for k in range(2, KA):
                gA[k] += r * G[i, k]
            gcc = r * A[1]
        L += l
        if out.shape[0] > 0:
            out[i] = l
        for k in range(K):
            x = F[i, k] * (ex if isex[k] else 1.0)
            g[k] += ga * x + (gcc * x if pw[k] else 0.0)
        g[K] += ga * sl * dex + gcc * sl * dex
        g[K + 1] += gv
        g[K + 2] += gt
    return L


@njit(cache=False, nogil=True, error_model="numpy")
def _unpack(x, S, K, KA, nsig):
    """Natural parameters from the unconstrained vector. Participant 0th beta centred, the others as mean + SD * z."""
    M = K + KA
    mu = x[:M].copy()
    sig = np.empty(M)
    for k in range(M):
        sig[k] = 0.001 + 9.999 * _sigmoid(x[M + k])
    B = np.empty((S, M))
    o = 2 * M
    for s in range(S):
        for k in range(M):
            z = x[o + s * M + k]
            B[s, k] = z if k == 0 else mu[k] + sig[k] * z
    return mu, sig, B, o + S * M


@njit(cache=False, nogil=True, error_model="numpy")
def logp_grad(x, grad, starts, S, K, KA, lr, nver, tlo, thi, d, pw, lik_only, out):
    """Log posterior density (up to a constant) and gradient. lr: learning rates are sampled. nver 2: Equation 14."""
    M = K + KA
    grad[:] = 0.0
    mu, sig, B, o = _unpack(x, S, K, KA, 0)
    lp = 0.0
    # drift, tau
    v = x[o]
    st = _sigmoid(x[o + 1])
    tau = tlo + (thi - tlo) * st
    jo = o
    o += 2
    lp += -0.5 * v * v + math.log(max(st, 1e-300)) + math.log(max(1 - st, 1e-300))
    grad[jo] = -v
    grad[jo + 1] = 1 - 2 * st
    lth = 0.0
    th = 0.5
    if nver == 2:
        th = _sigmoid(x[o])
        lth = o
        lp += math.log(max(th, 1e-300)) + math.log(max(1 - th, 1e-300))
        grad[o] = 1 - 2 * th
        o += 1
    al = np.zeros(S)
    if lr:
        m = _sigmoid(x[o])
        sk = _sigmoid(x[o + 1])
        kk = 0.001 + 9.999 * sk
        lp += math.log(max(m, 1e-300)) + math.log(max(1 - m, 1e-300)) + math.log(max(sk, 1e-300)) + math.log(max(1 - sk, 1e-300))
        a, bb = m * kk, (1 - m) * kk
        c = math.lgamma(kk) - math.lgamma(a) - math.lgamma(bb)
        da = S * (_digamma(kk) - _digamma(a))
        db = S * (_digamma(kk) - _digamma(bb))
        lp += S * c
        for s in range(S):
            z = x[o + 2 + s]
            al[s] = _sigmoid(z)
            l1 = -math.log1p(math.exp(-z)) if z > -30 else z
            l2 = -math.log1p(math.exp(z)) if z < 30 else -z
            lp += a * l1 + bb * l2                     # beta density with the logit Jacobian
            grad[o + 2 + s] += a * (1 - al[s]) - bb * al[s]
            da += l1
            db += l2
        grad[o] += 1 - 2 * m + (da - db) * kk * m * (1 - m)
        grad[o + 1] += 1 - 2 * sk + (da * m + db * (1 - m)) * 9.999 * sk * (1 - sk)
    for k in range(M):
        lp += -0.0005 * mu[k] ** 2
        grad[k] += -0.001 * mu[k]
        ss = (sig[k] - 0.001) / 9.999
        lp += math.log(max(ss, 1e-300)) + math.log(max(1 - ss, 1e-300))
        grad[M + k] += 1 - 2 * ss
    Lt = 0.0
    g = np.zeros((2, K + 3))
    gA = np.zeros((2, max(KA, 1)))
    for s in range(S):
        g[:] = 0.0
        gA[:] = 0.0
        L0 = _subject(starts[s], starts[s + 1], B[s, :K], al[s], B[s, K:], v, tau, 0 if nver == 2 else nver, d, pw, g[0], gA[0], out)
        r0 = 1.0
        if nver == 2:
            L1 = _subject(starts[s], starts[s + 1], B[s, :K], al[s], B[s, K:], v, tau, 1, d, pw, g[1], gA[1], out)
            h0, h1 = math.log(th) + L0, math.log(1 - th) + L1
            mx = max(h0, h1)
            L = mx + math.log(math.exp(h0 - mx) + math.exp(h1 - mx))
            r0 = math.exp(h0 - L)
            grad[int(lth)] += r0 * (1 - th) - (1 - r0) * th
        else:
            L = L0
        Lt += L
        for k in range(M):
            if k < K:
                gg = r0 * g[0, k] + (1 - r0) * g[1, k]
            else:
                gg = r0 * gA[0, k - K] + (1 - r0) * gA[1, k - K]
            j = 2 * M + s * M + k
            dsig = (sig[k] - 0.001) * (1 - (sig[k] - 0.001) / 9.999)
            if k == 0:
                e = (B[s, 0] - mu[0]) / sig[0]
                lp += -0.5 * e * e - math.log(sig[0])
                grad[j] += gg - e / sig[0]
                grad[0] += e / sig[0]
                grad[M] += (e * e - 1) / sig[0] * dsig
            else:
                z = x[j]
                lp += -0.5 * z * z
                grad[j] += -z + gg * sig[k]
                grad[k] += gg
                grad[M + k] += gg * z * dsig
        if lr:
            grad[o + 2 + s] += (r0 * g[0, K] + (1 - r0) * g[1, K]) * al[s] * (1 - al[s])
        grad[jo] += r0 * g[0, K + 1] + (1 - r0) * g[1, K + 1]
        grad[jo + 1] += (r0 * g[0, K + 2] + (1 - r0) * g[1, K + 2]) * (thi - tlo) * st * (1 - st)
    return Lt if lik_only else lp + Lt


class Model:
    """One hierarchical model. `F` holds the boundary regressors of every trial (first column the intercept), `isex`
    says which are multiplied by Ex, `ver` how Ex is computed ('seq' Equation 3, 'Q', 'mix' Equation 14, or 'fixed'
    with `ex` given, where no learning rate is sampled unless the model has one)."""

    def __init__(self, sub, rt, fit, F, names, isex=None, ver="fixed", ex=None, conf=None, first=None, nseq=None, q0=0.25,
                 tau=(10, 100), acc=None, G=None, gnames=(), incc=None, lognormal=False):
        sub = np.asarray(sub)
        self.subjects = list(dict.fromkeys(sub))
        self.starts = np.r_[np.flatnonzero(np.r_[True, sub[1:] != sub[:-1]]), len(sub)].astype(np.int64)
        self.S, n, self.K = len(self.subjects), len(sub), F.shape[1]
        assert len(self.starts) == self.S + 1, "trials of a participant must be contiguous"
        z = np.zeros(n)
        self.names, self.gnames = list(names), list(gnames)
        self.KA = 0 if G is None else G.shape[1]
        self.lr = ver != "fixed"
        self.nver = {"seq": 0, "Q": 1, "mix": 2, "fixed": 0}[ver]
        isex = np.zeros(self.K, bool) if isex is None else np.asarray(isex, bool)
        self.pw = np.zeros(self.K, bool) if incc is None else np.asarray(incc, bool)
        self.fit = np.asarray(fit, bool)
        rt = np.asarray(rt, float)
        exf = np.empty(0) if self.lr else np.asarray(z if ex is None else ex, float)
        self.d = (rt, self.fit, np.asarray(z if conf is None else conf, float),
                  np.asarray(z if first is None else first).astype(bool), np.asarray(z + 1 if nseq is None else nseq, float),
                  np.ascontiguousarray(F, float), isex, exf, float(q0),
                  np.full(n, -1.0) if acc is None else np.asarray(acc, float),
                  np.zeros((n, 0)) if G is None else np.ascontiguousarray(G, float), bool(lognormal))
        self.tlo, self.thi = float(tau[0]), float(tau[1] if lognormal else min(tau[1], np.abs(rt[self.fit]).min()))
        self.M = self.K + self.KA
        self.ndim = 2 * self.M + self.S * self.M + 2 + (self.nver == 2) + (2 + self.S if self.lr else 0)

    def call(self, x, lik_only=False, out=None):
        g = np.empty(self.ndim)
        l = logp_grad(x, g, self.starts, self.S, self.K, self.KA, self.lr, self.nver, self.tlo, self.thi, self.d, self.pw,
                      lik_only, np.empty(0) if out is None else out)
        if not np.isfinite(l) or not np.isfinite(g).all():       # far outside the posterior; the sampler rejects the step
            return -1e15, np.nan_to_num(g, nan=1.0, posinf=1.0, neginf=-1.0)
        return l, g

    def start(self, rng, b0, v):
        x = rng.normal(0, 0.1, self.ndim)
        x[0] = b0
        x[2 * self.M:2 * self.M + self.S * self.M:self.M] = b0 + rng.normal(0, .1, self.S)
        x[2 * self.M + self.S * self.M] = v
        return x

    def natural(self, X):
        """Group parameters, participant betas and learning rates of draws X (n, ndim)."""
        M, S, out = self.M, self.S, {}
        sg = lambda z: 1 / (1 + np.exp(-np.maximum(z, -700)))
        nm = self.names + self.gnames
        for k, name in enumerate(nm):
            out[name] = X[:, k]
            out["sd_" + name] = 0.001 + 9.999 * sg(X[:, M + k])
        o = 2 * M + S * M
        out["drift"], out["tau"] = X[:, o], self.tlo + (self.thi - self.tlo) * sg(X[:, o + 1])
        o += 2
        if self.nver == 2:
            out["theta"] = sg(X[:, o])
            o += 1
        if self.lr:
            out["alpha"] = sg(X[:, o])
            out["alpha_s"] = sg(X[:, o + 2:o + 2 + S])
        return out

    def sample(self, seed, b0, v, draws=1000, tune=1000, chains=3, cores=3):
        import nutpie
        from nutpie.compiled_pyfunc import from_pyfunc
        rng = np.random.default_rng(seed)
        inits = [self.start(rng, b0, v) for _ in range(chains)]
        it = iter(range(10 ** 6))

        def make_logp():
            def f(x):
                l, g = self.call(np.ascontiguousarray(x))
                return l, g
            return f

        def make_expand(*_):
            return lambda x: {"x": np.asarray(x, dtype="float64")}
        m = from_pyfunc(self.ndim, make_logp, make_expand, [np.dtype("float64")], [(self.ndim,)], ["x"],
                        make_initial_point_fn=lambda s: inits[int(s) % chains])
        tr = nutpie.sample(m, draws=draws, tune=tune, chains=chains, cores=cores, seed=int(seed), progress_bar=False, save_warmup=False, maxdepth=8)
        X = np.asarray(tr.posterior["x"])
        p = self.natural(X.reshape(-1, self.ndim))
        rh = {k: rhat(v.reshape(chains, draws)) for k, v in p.items() if v.ndim == 1}
        p["_rhat"] = max(rh.values())
        p["_rhat_all"] = rh
        p["_div"] = int(np.asarray(tr.sample_stats["diverging"]).sum())
        p["_x"] = X
        return p

    def deviance(self, X):
        return np.array([-2 * self.call(np.ascontiguousarray(x), True)[0] for x in X.reshape(-1, self.ndim)])

    def pointwise(self, X):
        o = np.zeros(len(self.fit))
        r = []
        for x in X:
            self.call(np.ascontiguousarray(x), True, o)
            r.append(o[self.fit].copy())
        return np.array(r)


def rhat(c):
    """Split Gelman-Rubin statistic of chains (chain, draw)."""
    n = c.shape[1] // 2
    c = np.concatenate([c[:, :n], c[:, n:2 * n]])
    w = c.var(1, ddof=1).mean()
    return float(np.sqrt((n - 1) / n + c.mean(1).var(ddof=1) / w)) if w > 0 else 1.0


def dic(dev):
    """Mean deviance plus half its variance (BEHAVIOR_control_models_.R)."""
    return float(dev.mean() + dev.var(ddof=1) / 2)


def looic(model, X, every=5):
    """LOOIC by Pareto-smoothed importance sampling, on 600 of the samples as the paper's code does."""
    import xarray as xr
    from arviz_stats.loo import loo
    L = np.stack([model.pointwise(c[::every]) for c in X])
    dt = xr.DataTree.from_dict({"log_likelihood": xr.Dataset({"y": (("chain", "draw", "obs"), L)}),
                                "posterior": xr.Dataset({"z": (("chain", "draw"), L[:, :, 0])})})
    return float(-2 * loo(dt).elpd)


def hdi(x, mass=0.95):
    x = np.sort(x)
    n = int(np.ceil(mass * len(x)))
    i = np.argmin(x[n - 1:] - x[:len(x) - n + 1])
    return float(x[i]), float(x[i + n - 1])


def pmcmc(x, null=0.0):
    """Twice the smaller posterior tail beyond the null value (R code of the paper)."""
    return float(2 * min((x < null).mean(), (x > null).mean()))


def post(x, null=0.0):
    lo, hi = hdi(x)
    return f"mean {x.mean():.3g}, HDI [{lo:.3g}, {hi:.3g}], pMCMC {pmcmc(x, null):.4g}"


def learned_q(alpha, conf, first, q0):
    """Q of Equation 4 for every trial, given each trial's learning rate."""
    q = np.empty(len(conf))
    for i in range(len(conf)):
        q[i] = q0 if (i == 0 or first[i]) else q[i - 1] + alpha[i] * (conf[i - 1] - q[i - 1])
    return q


def _one(job):
    import time
    name, m, seed, start, kw, loo = job
    t = time.time()
    p = m.sample(seed, **start, cores=1, **kw)
    X = p.pop("_x")
    dev = m.deviance(X[:, ::2]).reshape(len(X), -1)
    p["_dic"] = dic(dev.ravel())
    p["_dic_chain"] = [dic(d) for d in dev]                    # where chains settle in different modes, each has its own
    p["_looic"] = np.nan
    if loo:
        try:
            p["_looic"] = looic(m, X)
        except ValueError:                                     # a chain that stands still has no tail to smooth
            pass
    p["_s"] = time.time() - t
    return name, p


def run(jobs, draws=1000, tune=600, workers=4):
    """Fits several models at once, one process each. jobs: name -> (model, seed, start[, loo[, sampler options]])."""
    from multiprocessing import get_context
    J = [(k, v[0], v[1], v[2], dict(draws=draws, tune=tune) | (v[4] if len(v) > 4 else {}), v[3] if len(v) > 3 else False) for k, v in jobs.items()]
    J.sort(key=lambda j: -len(j[1].fit) * (j[4]["draws"] + j[4]["tune"]))
    with get_context("spawn").Pool(workers) as pool:          # new interpreters: a fork out of a notebook's threads can lock up
        out = dict(pool.imap_unordered(_one, J, chunksize=1))
    bad = {k: (round(p["_rhat"], 3), p["_div"]) for k, p in out.items() if p["_rhat"] > 1.05 or p["_div"]}
    print(f"{len(out)} models fitted; largest Gelman-Rubin statistic {max(p['_rhat'] for p in out.values()):.3f}; "
          f"above 1.05 or with divergent steps (statistic, steps): {bad or 'none'}")
    return {k: out[k] for k in jobs}
