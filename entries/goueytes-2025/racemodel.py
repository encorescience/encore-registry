"""The race model of Goueytes et al. 2025 (Methods, Evidence accumulation model; Method I of the claims file).

A port of the authors' MATLAB (gitlab.com/nfaivre/meta_rdk_public, Model/, commit
4c3c988e42e806398381a059e947b43f9f5c262f). Two accumulators with unit noise per 1 ms step and
correlation -sqrt(0.5), means -v and +v, floor 0. The first to pass the bound decides. Every
function below names the file it follows.
"""

import numba as nb
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binom, rankdata

DT = 1e-3                # s, config.m (opts.dt)
K = 7000                 # steps simulated, config.m (opts.L = 7 s)
N = 1000                 # simulated trials, Methods
RHO = -np.sqrt(0.5)      # Methods
ND_SD = 0.06             # s, Methods
LO, HI = 0.1, 2.5        # s, config.m (opts.cens, cens2)
POST = 2000              # steps kept after the decision (evacc.m, tpostdecacc = 2 s)
DRIFT0, BOUND0, ND0 = (0.001, 0.01, 0.1), (30.0, 60.0), (0.1, 0.3, 0.5, 0.7)   # paramset.m, 24 starts
READOUT0 = np.arange(11) / 10     # s, paramset.m; the first stays at 0
EPS = np.finfo(float).eps


def noise(seed):
    """Correlated noise for N trials of K steps, and the draws of the non-decision time.

    The same noise serves every evaluation of a fit, as the code resets its generator each time."""
    g = np.random.default_rng(seed)
    a = g.standard_normal((N, K, 2), dtype=np.float32)
    a[:, :, 1] = RHO * a[:, :, 0] + np.sqrt(1 - RHO**2) * a[:, :, 1]
    return a, g.standard_normal(N)


@nb.njit(cache=True, fastmath=True)
def _decide(e, v, B):
    """evacc.m up to the decision: step of the decision (1-based, 0 if none) and the winner."""
    n, k, _ = e.shape
    step = np.zeros(n, np.int64)
    right = np.zeros(n, np.bool_)
    for i in range(n):
        a = 0.0
        b = 0.0
        for j in range(1, k):
            a = max(a + e[i, j - 1, 0] - v, 0.0)
            b = max(b + e[i, j - 1, 1] + v, 0.0)
            if a > B or b > B:
                step[i] = j + 1
                right[i] = b > a
                break
    return step, right


@nb.njit(cache=True, fastmath=True)
def _traces(e, v, before, after, step):
    """Both accumulators from `before` steps before to `after` steps after each decision (NaN outside)."""
    n, k, _ = e.shape
    out = np.full((n, before + after + 1, 2), np.nan, np.float32)
    for i in range(n):
        if step[i] == 0:
            continue
        a = 0.0
        b = 0.0
        d = step[i] - 1
        for j in range(0, min(k, d + after + 1)):
            if j > 0:
                a = max(a + e[i, j - 1, 0] - v, 0.0)
                b = max(b + e[i, j - 1, 1] + v, 0.0)
            t = j - d + before
            if t >= 0:
                out[i, t, 0] = a
                out[i, t, 1] = b
    return out


@nb.njit(cache=True)
def ks_p(x, y):
    """p value of MATLAB's kstest2 (asymptotic)."""
    x = np.sort(x)
    y = np.sort(y)
    n1, n2 = len(x), len(y)
    i = j = 0
    d = 0.0
    while i < n1 and j < n2:
        t = min(x[i], y[j])
        while i < n1 and x[i] <= t:
            i += 1
        while j < n2 and y[j] <= t:
            j += 1
        d = max(d, abs(i / n1 - j / n2))
    n = n1 * n2 / (n1 + n2)
    lam = (np.sqrt(n) + 0.12 + 0.11 / np.sqrt(n)) * d
    p = 0.0
    for q in range(1, 102):
        p += 2 * (-1) ** (q - 1) * np.exp(-2 * lam * lam * q * q)
    return min(max(p, 0.0), 1.0)


def _fminsearch(f, x0):
    """MATLAB's fminsearch: Nelder-Mead from a simplex 5% away, tolerances 1e-4."""
    x0 = np.asarray(x0, float)
    S = np.tile(x0, (len(x0) + 1, 1))
    for i in range(len(x0)):
        S[i + 1, i] = S[i + 1, i] * 1.05 if S[i + 1, i] != 0 else 0.00025
    return minimize(f, x0, method="Nelder-Mead",
                    options=dict(initial_simplex=S, xatol=1e-4, fatol=1e-4, maxiter=200 * len(x0),
                                 maxfev=200 * len(x0)))


def fit_decision(dt, correct, noise_):
    """fitrt.m from the 24 starts of step1_fitrt.m. Returns the best fit and every start's log likelihood."""
    e, z = noise_
    obs = np.where(correct, dt, -dt)

    def f(p):
        with np.errstate(over="ignore"):
            B, v, nd = np.exp(p + 1)
        if not np.isfinite([B, v, nd]).all():
            return 1e6
        step, right = _decide(e, v, B)
        rt = step * DT + nd + ND_SD * z
        ok = (step > 0) & (rt >= LO) & (rt <= HI)
        p_ = EPS if ok.sum() < 10 else ks_p(np.where(right, rt, -rt)[ok], obs)
        return -np.log(max(p_, 1e-300))

    fits = []
    for v0 in DRIFT0:
        for b0 in BOUND0:
            for n0 in ND0:
                r = _fminsearch(f, np.log([b0, v0, n0]) - 1)
                fits.append((-r.fun, *np.exp(r.x + 1)))
    fits = np.array(fits)
    i = int(np.argmax(fits[:, 0]))
    return dict(ll=fits[i, 0], bound=fits[i, 1], drift=fits[i, 2], nd=fits[i, 3], all=fits)


def simulate(par, noise_, before=0, after=POST):
    """Simulated trials with a decision time from 0.1 to 2.5 s, and their accumulators around the decision."""
    e, z = noise_
    step, right = _decide(e, par["drift"], par["bound"])
    rt = step * DT + par["nd"] + ND_SD * z
    ok = (step > 0) & (rt >= LO) & (rt <= HI)
    step2 = np.where(ok, step, 0)
    tr = _traces(e, par["drift"], before, after, step2)[ok]
    w = right[ok]
    win, lose = np.where(w[:, None], tr[:, :, 1], tr[:, :, 0]), np.where(w[:, None], tr[:, :, 0], tr[:, :, 1])
    return dict(rt=rt[ok], dect=step[ok] * DT, z=z[ok], correct=w, win=win, lose=lose, before=before)


def balance(sim, readout):
    """Winner minus loser `readout` s after the decision (dv2conf.m, 'balance'); 0 from 2 s on (evacc.m)."""
    t = int(np.floor(readout / DT + 1e-9))
    if t >= POST:
        return np.zeros(len(sim["rt"]))
    x = (sim["win"] - sim["lose"])[:, sim["before"] + t]
    return np.nan_to_num(x.astype(float))


def fit_confidence(dt, correct, high, sim, times="dect"):
    """fitconf.m from the 11 starts of step2_fitconf.m, balance of evidence model.

    times: what the Kolmogorov-Smirnov terms compare with the observed decision times. 'dect' is the
    code's, the simulated time of the bound; 'rt' adds the non-decision time."""
    ok = (sim["dect"] >= LO) & (sim["dect"] <= HI)
    S = {k: (v[ok] if isinstance(v, np.ndarray) else v) for k, v in sim.items()}
    st, sc, n = S[times], S["correct"], int(ok.sum())
    cells = [(c, h) for c in (False, True) for h in (False, True)]
    share = [np.mean((correct == c) & (high == h)) for c, h in cells]
    obs = [dt[(correct == c) & (high == h)] for c, h in cells]

    def f(c1, readout):
        hi = balance(S, readout) > c1
        sel = [(sc == c) & (hi == h) for c, h in cells]
        ll = sum(np.log(binom.pmf(s.sum(), n, q) + EPS) for s, q in zip(sel, share))
        if all(s.any() for s in sel) and all(len(o) for o in obs):
            ll += sum(np.log(max(ks_p(st[s], o), 1e-300)) for s, o in zip(sel, obs))
        else:
            ll -= 4000
        return -ll

    out = []
    for r0 in READOUT0:
        c0 = balance(S, r0).mean()
        if r0 == 0:
            r = _fminsearch(lambda p: f(p[0], 0.0), [c0])
            out.append((-r.fun, r.x[0], 0.0))
        else:
            r = _fminsearch(lambda p: f(p[0], float(np.exp(min(1 + p[1], 5)))), [c0, np.log(r0) - 1])
            out.append((-r.fun, r.x[0], float(np.exp(min(1 + r.x[1], 5)))))
    out = np.array(out)
    i = int(np.argmax(out[:, 0]))
    return dict(ll=out[i, 0], thr=out[i, 1], readout=out[i, 2], start=i, all=out)


def auroc(score, label):
    """Area under the ROC curve of `score` for `label`, ties counted half."""
    label = np.asarray(label, bool)
    r = rankdata(score)
    n1, n0 = label.sum(), (~label).sum()
    return np.nan if n1 == 0 or n0 == 0 else (r[label].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)



# --- What a fitted model predicts --------------------------------------------------------------------
BINS = np.arange(0, 5.01, 0.25)      # s, centres of the CoM histogram (step4_analyse.m)


def com_histogram(t):
    """Share of `t` in the bins of step4_analyse.m; MATLAB's hist puts values outside in the end bins."""
    if len(t) == 0:
        return np.full(len(BINS), np.nan)
    k = np.clip(np.floor((np.asarray(t) + 0.125) / 0.25), 0, len(BINS) - 1).astype(int)
    return np.bincount(k, minlength=len(BINS)) / len(t)


def com_times(par, sim, share):
    """Times of simulated changes of mind (step4_analyse.m): a threshold on winner minus loser is the first of
    200 from -10 to 1 bound whose share of trials falling below it within 2 s exceeds the observed share."""
    d = (sim["win"] - sim["lose"])[:, sim["before"]:]
    low = np.nanmin(d, axis=1)
    thr = np.linspace(-10 * par["bound"], par["bound"], 200)
    over = np.array([(low < t).mean() for t in thr]) > share
    thr = thr[np.argmax(over)]
    hit = d[low < thr] < thr
    return thr, hit.argmax(1) * DT


def traces(par, conf, sim, cut, offset=None):
    """High minus low confidence difference of winner minus loser, -0.5 to 0.5 s around movement, correct trials.

    Movement follows the decision by the non-decision time less the 100 ms spent before accumulation
    (Methods). offset: a fixed delay used instead, such as the code's 0.05 s. cut: accumulation is set to 0
    after the decision, confidence still being read at the fitted time (step5_simulate.m, cutpostdec)."""
    b0, n = sim["before"], len(sim["rt"])
    high = balance(sim, conf["readout"]) > conf["thr"]
    d = np.array(sim["win"] - sim["lose"], float)
    keep_ = int(round(((conf["readout"] + 0.01) if cut else max(2.0, conf["readout"] + 0.01)) / DT))
    # scale: the largest mean of either accumulator over trials, aligned to the stimulus
    S = np.zeros((2, K + POST + 1))
    step = np.round(sim["dect"] / DT).astype(int)
    for i in range(n):
        a, b = (sim["lose"][i], sim["win"][i]) if sim["correct"][i] else (sim["win"][i], sim["lose"][i])
        lo = max(0, b0 - step[i] + 1)
        hi = min(b0 + keep_, a.size)
        at = np.arange(lo, hi) - b0 + step[i]
        S[0, at] += np.nan_to_num(a[lo:hi])
        S[1, at] += np.nan_to_num(b[lo:hi])
    z = (S / n).max()
    if cut:
        d[:, b0 + 1:] = np.where(np.isfinite(d[:, b0 + 1:]), 0, np.nan)
    delay = (par["nd"] - 0.1 if offset is None else offset) + ND_SD * sim["z"]
    at = b0 + np.round(delay / DT).astype(int)[:, None] + np.arange(-500, 501)
    ok = (at >= 0) & (at < d.shape[1])
    w = np.where(ok, d[np.arange(n)[:, None], np.clip(at, 0, d.shape[1] - 1)], np.nan) / z
    c = sim["correct"]
    with np.errstate(all="ignore"):
        return np.nanmean(w[c & high], 0), np.nanmean(w[c & ~high], 0)


def predict(par, conf, sim):
    """Simulated values of Figures 1C and S1, and AUROCs from the balance of evidence and from the two bins."""
    b = balance(sim, conf["readout"])
    h, c = b > conf["thr"], sim["correct"]
    return dict(dt_correct=sim["rt"][c].mean(), dt_error=sim["rt"][~c].mean(), accuracy=c.mean(),
                high_correct=h[c].mean(), high_error=h[~c].mean(), auroc=auroc(b, c), auroc_bins=auroc(h, c))


def observe(dt, correct, high):
    return dict(dt_correct=dt[correct].mean(), dt_error=dt[~correct].mean(), accuracy=correct.mean(),
                high_correct=high[correct].mean(), high_error=high[~correct].mean())


_NOISE = {}


def fit_person(job):
    """Both stages for one person, in a worker process.

    job: key, dt, correct, splits {name: high confidence}, seed, times (see fit_confidence), and, for
    patients, com = observed share of changes of mind. Everything but the fits is computed for every split."""
    seed = job["seed"]
    if seed not in _NOISE:
        _NOISE.clear()
        _NOISE[seed] = noise(seed)
    nz, dt, correct = _NOISE[seed], job["dt"], job["correct"]
    par = fit_decision(dt, correct, nz)
    sim = simulate(par, nz)
    full = simulate(par, nz, before=2500)
    out = dict(key=job["key"], n=len(dt), errors=int((~correct).sum()), **{k: par[k] for k in ("ll", "bound", "drift", "nd")},
               kept=len(sim["rt"]), conf={})
    if "com" in job:
        out["com_thr"], out["com_times"] = com_times(par, sim, job["com"])
    for name, high in job["splits"].items():
        for times in job["times"]:
            c = fit_confidence(dt, correct, high, sim, times)
            r = dict(thr=c["thr"], readout=c["readout"], post=c["start"] > 0, ll=c["ll"], ll0=c["all"][0, 0],
                     sim=predict(par, c, sim), obs=observe(dt, correct, high))
            r["traces"] = {k: traces(par, c, full, cut, off) for k, cut, off in
                           (("cut", True, None), ("cont", False, None), ("cut_code", True, 0.05), ("cont_code", False, 0.05))}
            out["conf"][name, times] = r
    return out
