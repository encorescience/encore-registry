"""The models of Brands et al. (2024) and their fits: (M) and (R) of claims/brands-2024.yaml.

DN: Methods, Equations 2 to 7, with the category factors on the stimulus. L+Q (TTC17) and A+S (TTC19): the paper's
code, models/Models_TTC17.py and Models_TTC19.py at commit 09cd778f. Start values and bounds:
modelling_utils_paramInit.py. scipy.optimize.least_squares, at most 500 evaluations (code).

Residual, two readings of the claims file:
  "vector"  the errors at all samples of all time courses, the usual least squares. The shift is continuous
            (linear interpolation between samples).
  "sum"     the code's: the summed squared error as one residual, and the shift truncated to whole samples, so its
            gradient is zero and it keeps its start value.
A variant, to separate the two things "sum" changes: "fixed", the errors at all samples with the shift held at its start
value of 30 samples. It minimizes the same summed error under the same constraint as "sum", and converges within 500
evaluations in most electrodes.
least_squares only uses the residual r and Jacobian J through r'r, J'r and J'J. For "vector" these are summed in
compiled code and handed over as an equivalent small system (`compress`), which gives the same steps as the
59,000-element residual (checked in the notebook) in a fraction of the time. Derivatives are analytic, and by
finite difference of the filters for the shift and the time constants.

A stimulus is a sum of boxes, so its convolution with a kernel is a difference of cumulative sums of the kernel.
"""
import math

import numpy as np
from numba import njit
from scipy.optimize import least_squares
from threadpoolctl import threadpool_limits

from ecog_adaptation import FS, NT, ON, ONE, TWO

BOX = np.zeros((12, 4), np.int64)              # 6 durations, then 6 ISIs: onset, offset, second onset, second offset
BOX[:6, :2] = ONE
BOX[6:] = TWO
MODELS = {
    "DN": dict(names=["shift", "scale", "tau1", "n", "sigma", "tau2"],
               x0=[30, 1, 0.01, 1.5, 0.15, 0.07], lb=[0, 0.01, 0.001, 0.1, 0, 0.01], ub=[70, 200, 1, 5, 1, 2]),
    "L+Q": dict(names=["shift", "scale", "weight"], x0=[30, 1, 0.5], lb=[0, 0.0001, 0], ub=[70, 200, 1]),
    "A+S": dict(names=["shift", "scale", "weight", "tau", "k_on", "k_off", "alpha", "lamb"],
                x0=[30, 2, 0.5, 4.93, 0.1, 0.1, 60000, 0.1], lb=[0, 0.01, 0, 0, 0.01, 0.01, 1, 0.001],
                ub=[50, 200, 1, 100, 10, 10, 100000, 100]),
}
SF0, SFL, SFU = 1.0, 0.01, 200.0               # category factors (modelling_utils_paramInit.py)
TINY = 1e-300


@njit(cache=True, fastmath=False)
def _box(kernel, shift, out):
    """Stimulus boxes convolved with a kernel and delayed by `shift` samples (linear interpolation)."""
    c = np.empty(NT + 1)
    c[0] = 0.0
    for i in range(NT):
        c[i + 1] = c[i] + kernel[i]
    k = int(shift)
    f = shift - k
    for j in range(12):
        for t in range(NT):
            v = 0.0
            for b in range(0, 4, 2):
                on, off = BOX[j, b], BOX[j, b + 1]
                if off == 0:
                    continue
                for part in range(2):
                    g = (1 - f) if part == 0 else f
                    if g == 0.0:
                        continue
                    a = t - on - k - part + 1
                    if a > 0:
                        e = t - off - k - part + 1
                        v += g * (c[a] - (c[e] if e > 0 else 0.0))
            out[j, t] = v


@njit(cache=True)
def _dn_filters(shift, tau1, tau2, L, P):
    h = np.empty(NT)
    s = 0.0
    for i in range(NT):
        x = i / FS / tau1
        h[i] = x * math.exp(-x)
        s += h[i]
    for i in range(NT):
        h[i] /= s
    _box(h, shift, L)
    d = math.exp(-1.0 / FS / tau2)
    s = 0.0
    q = 1.0
    for i in range(NT):
        s += q
        q *= d
    for j in range(12):                         # recursive form of the convolution with exp(-t/tau2)/sum
        y = 0.0
        for t in range(NT):
            y = y * d + L[j, t]
            P[j, t] = y / s


@njit(cache=True)
def _dn(p, use, data, grad, M, pred, num, den, parts):
    """Sums of r'r, J'r, J'J of the DN model over the used conditions. p: 6 parameters and 6 factors."""
    shift, scale, tau1, n, sigma, tau2 = p[0], p[1], p[2], p[3], max(p[4], 1e-12), p[5]
    L, P = np.empty((12, NT)), np.empty((12, NT))
    _dn_filters(shift, tau1, tau2, L, P)
    nd = 3 if grad else 0
    dL, dP = np.empty((3, 12, NT)), np.empty((3, 12, NT))
    if grad:
        hs, h1, h2 = 1e-4, 1e-5 * tau1, 1e-5 * tau2
        if shift + hs > 70:
            hs = -hs
        a, b = np.empty((12, NT)), np.empty((12, NT))
        for q in range(3):
            h = hs if q == 0 else (h1 if q == 1 else h2)
            _dn_filters(shift + (h if q == 0 else 0), tau1 + (h if q == 1 else 0), tau2 + (h if q == 2 else 0), a, b)
            for j in range(12):
                for t in range(NT):
                    dL[q, j, t] = (a[j, t] - L[j, t]) / h / L[j, t] if L[j, t] > TINY else 0.0
                    dP[q, j, t] = (b[j, t] - P[j, t]) / h / P[j, t] if P[j, t] > TINY else 0.0
    sn = sigma ** n
    lsn = sn * math.log(sigma)
    sfn, lsf = np.empty(6), np.empty(6)
    for c in range(6):
        lsf[c] = math.log(p[6 + c])
        sfn[c] = math.exp(n * lsf[c])
    g = np.zeros(13)
    for j in range(12):
        for t in range(NT):
            has = L[j, t] > TINY
            ll = math.log(L[j, t]) if has else 0.0
            lp = math.log(P[j, t]) if P[j, t] > TINY else 0.0
            ln = math.exp(n * ll) if has else 0.0
            pn = math.exp(n * lp) if P[j, t] > TINY else 0.0
            for c in range(6):
                if not use[c, j]:
                    continue
                N, D0 = sfn[c] * ln, sfn[c] * pn
                D = sn + D0
                y = scale * N / D
                pred[c, j, t] = y
                if parts:
                    num[c, j, t], den[c, j, t] = N, D
                r = y - data[c, j, t]
                M[12, 12] += r * r
                if grad and has:
                    s2 = D0 / D
                    g[1] = y / scale
                    g[3] = y * (ll + lsf[c]) - y * (lsn + D0 * (lp + lsf[c])) / D
                    g[4] = -y * n * sn / sigma / D
                    g[0] = y * n * (dL[0, j, t] - s2 * dP[0, j, t])
                    g[2] = y * n * (dL[1, j, t] - s2 * dP[1, j, t])
                    g[5] = -y * n * s2 * dP[2, j, t]
                    gc = y * n / p[6 + c] * (1 - s2)
                    for u in range(6):
                        gu = g[u]
                        if grad == 2:
                            for v in range(u, 6):
                                M[u, v] += gu * g[v]
                            M[u, 6 + c] += gu * gc
                        M[u, 12] += gu * r
                    M[6 + c, 6 + c] += gc * gc
                    M[6 + c, 12] += gc * r


@njit(cache=True)
def _gamma(tau, n, h):
    """Gamma function of Models_TTC17/19.gammaPDF, time in milliseconds."""
    f = 1.0
    for i in range(2, n):
        f *= i
    for i in range(NT):
        x = i / FS * 1000 / tau
        h[i] = x ** (n - 1) * math.exp(-x) / (tau * f)


@njit(cache=True)
def _ttc_filters(shift, tau, S, C):
    """Monophasic (S) and biphasic (C, gain 1.44, k 1.33) channel of both two-channel models."""
    a, b = np.empty(NT), np.empty(NT)
    _gamma(tau, 9, a)
    _gamma(1.33 * tau, 10, b)
    _box(a, shift, S)
    for i in range(NT):
        b[i] = 1.44 * (a[i] - b[i])
    _box(b, shift, C)


@njit(cache=True)
def _as(p, use, data, grad, M, pred, restart):
    """A+S model. p: 8 parameters and 6 factors. restart: sample at which the decay restarts per condition."""
    shift, scale, w, tau, kon, koff, alpha, lam = p[0], p[1], p[2], max(p[3], 1e-3), p[4], p[5], p[6], p[7]
    S, C = np.empty((12, NT)), np.empty((12, NT))
    _ttc_filters(shift, tau, S, C)
    dS, dC = np.zeros((2, 12, NT)), np.zeros((2, 12, NT))
    if grad:
        a, b = np.empty((12, NT)), np.empty((12, NT))
        for q in range(2):
            h = 1e-4 if q == 0 else 1e-6 * tau
            if q == 0 and shift + h > 50:
                h = -h
            _ttc_filters(shift + (h if q == 0 else 0), tau + (h if q == 1 else 0), a, b)
            dS[q] = (a - S) / h
            dC[q] = (b - C) / h
    g = np.zeros(8)
    llam = math.log(lam)
    lsf = np.log(p[8:14])
    first = ON + 1                                  # first sample with t > 0 (Models_TTC19.exponential_decay)
    for j in range(12):
        for t in range(NT):
            s0, c0 = S[j, t], C[j, t]
            age = 0.0 if t < first else float(t - first)
            if restart[j] > 0 and t >= restart[j]:
                age = float(t - restart[j])
            ad = math.exp(-age / alpha) if t >= first else 0.0
            mag = abs(c0)
            k = kon if c0 > 0 else koff
            lc = math.log(mag) - llam if mag > TINY else 0.0
            for c in range(6):
                if not use[c, j]:
                    continue
                sf = p[8 + c]
                sus = sf * s0 * ad
                u = math.exp(k * (lc + lsf[c])) if mag > TINY else 0.0
                e = math.exp(-u)
                tr = 1 - e
                y = scale * (w * tr + (1 - w) * sus)
                pred[c, j, t] = y
                r = y - data[c, j, t]
                M[14, 14] += r * r
                if grad:
                    eu = e * u
                    g[1] = y / scale
                    g[2] = scale * (tr - sus)
                    g[4] = scale * w * eu * (lc + lsf[c]) if c0 > 0 else 0.0
                    g[5] = scale * w * eu * (lc + lsf[c]) if c0 < 0 else 0.0
                    g[6] = scale * (1 - w) * sus * age / (alpha * alpha)
                    g[7] = -scale * w * eu * k / lam
                    for q in range(2):
                        v = scale * (1 - w) * sf * ad * dS[q, j, t]
                        if mag > TINY:
                            v += scale * w * eu * k * dC[q, j, t] / c0
                        g[0 if q == 0 else 3] = v
                    gc = scale * (w * eu * k + (1 - w) * sus) / sf
                    for a1 in range(8):
                        if grad == 2:
                            for b1 in range(a1, 8):
                                M[a1, b1] += g[a1] * g[b1]
                            M[a1, 8 + c] += g[a1] * gc
                        M[a1, 14] += g[a1] * r
                    M[8 + c, 8 + c] += gc * gc
                    M[8 + c, 14] += gc * r


@njit(cache=True)
def _lq(p, use, data, grad, M, pred, square):
    """L+Q model as the code has it: scale * sf * (w |mono| + (1 - w) biphasic); its time constant is 4.94 ms.
    square: the transient (biphasic) channel squared and the sustained one linear, the model's name (variant)."""
    shift, scale, w = p[0], p[1], p[2]
    S, C = np.empty((12, NT)), np.empty((12, NT))
    _ttc_filters(shift, 4.94, S, C)
    a, b = np.empty((12, NT)), np.empty((12, NT))
    h = 1e-4 if shift + 1e-4 <= 70 else -1e-4
    if grad:
        _ttc_filters(shift + h, 4.94, a, b)
    g = np.zeros(3)
    for j in range(12):
        for t in range(NT):
            for c in range(6):
                if not use[c, j]:
                    continue
                sf = p[3 + c]
                if square:
                    A, B = (sf * C[j, t]) ** 2, sf * S[j, t]
                    dA, dB = 2 * sf * sf * C[j, t] * (b[j, t] - C[j, t]) / h, sf * (a[j, t] - S[j, t]) / h
                    gc = scale * (w * 2 * A + (1 - w) * B) / sf
                else:
                    A, B = sf * S[j, t], sf * C[j, t]
                    dA, dB = sf * (a[j, t] - S[j, t]) / h, sf * (b[j, t] - C[j, t]) / h
                    gc = scale * (w * A + (1 - w) * B) / sf
                y = scale * (w * A + (1 - w) * B)
                pred[c, j, t] = y
                r = y - data[c, j, t]
                M[9, 9] += r * r
                if grad:
                    g[0] = scale * (w * dA + (1 - w) * dB)
                    g[1] = y / scale
                    g[2] = scale * (A - B)
                    for u in range(3):
                        for v in range(u, 3):
                            M[u, v] += g[u] * g[v]
                        M[u, 3 + c] += g[u] * gc
                        M[u, 9] += g[u] * r
                    M[3 + c, 3 + c] += gc * gc
                    M[3 + c, 9] += gc * r


# Where the A+S decay restarts. The code takes the ISI of the condition before (tempCond[cond-1]), so the first ISI
# gets the last one. "fixed" uses the condition's own ISI.
def _restart(fixed):
    isi = np.array([17, 33, 67, 133, 267, 533]) / 1000
    t = (np.arange(NT) - ON) / FS
    out = np.zeros(12, np.int64)
    for i in range(6):
        out[6 + i] = int(np.argmax(t > 0.133 + isi[i if fixed else i - 1]))
    return out


RESTART, RESTART_FIXED = _restart(False), _restart(True)


def evaluate(model, x, data=None, use=None, grad=0, parts=False, variant=False):
    """Augmented normal matrix (parameters then residual) and predictions (category, condition, sample).
    grad: 0 only r'r, 1 also J'r, 2 also J'J."""
    k = len(MODELS[model]["names"])
    x = np.asarray(x, float)
    p = np.concatenate([x, np.ones(6)]) if len(x) == k else x
    data = np.zeros((6, 12, NT)) if data is None else data
    use = np.ones((6, 12), bool) if use is None else use
    M = np.zeros((k + 7, k + 7))
    pred = np.zeros((6, 12, NT))
    if model == "DN":
        num, den = (np.zeros((6, 12, NT)), np.zeros((6, 12, NT))) if parts else (np.zeros((1, 1, 1)),) * 2
        _dn(p, use, data, grad, M, pred, num, den, parts)
        if parts:
            return M, pred, num, den
    elif model == "A+S":
        _as(p, use, data, grad, M, pred, RESTART_FIXED if variant else RESTART)
    else:
        _lq(p, use, data, grad, M, pred, variant)
    return M, pred


def compress(M):
    """A small residual and Jacobian with the same r'r, J'r and J'J."""
    M = np.triu(M) + np.triu(M, 1).T
    w, v = np.linalg.eigh(M)
    a = np.sqrt(np.clip(w, 0, None))[:, None] * v.T
    return a[:, -1], a[:, :-1]


def fit(model, data, use=None, scaling=True, residual="vector", variant=False, max_nfev=500):
    """Fit one electrode. data: (category, condition, sample). Returns the parameters and evaluations used."""
    spec = MODELS[model]
    k = len(spec["names"])
    use = np.ones((6, 12), bool) if use is None else use
    six = 6 if scaling else 0
    x0 = np.array(spec["x0"] + [SF0] * six, float)
    lb, ub = np.array(spec["lb"] + [SFL] * six, float), np.array(spec["ub"] + [SFU] * six, float)
    keep = np.r_[np.arange(k + six), k + 6]
    memo = {}

    def at(x):
        if memo.get("x") is None or not np.array_equal(memo["x"], x):
            y = np.r_[int(x[0]), x[1:]] if residual in ("sum", "fixed") else x
            M = evaluate(model, y, data, use, 1 if residual == "sum" else 2, variant=variant)[0][np.ix_(keep, keep)]
            if residual == "sum":
                g = 2 * M[:-1, -1]
                g[0] = 0
                memo["r"] = np.array([M[-1, -1]]), g[None]
            else:
                if residual == "fixed":                     # no gradient for the shift
                    M[0], M[:, 0] = 0, 0
                memo["r"] = compress(M)
            memo["x"] = x.copy()
        return memo["r"]

    with threadpool_limits(1):
        res = least_squares(lambda x: at(x)[0], x0, jac=lambda x: at(x)[1], bounds=(lb, ub), max_nfev=max_nfev)
    x = res.x.copy()
    if residual in ("sum", "fixed"):
        x[0] = int(x[0])
    return x, res.nfev


def r2(data, pred):
    """1 - SSres/SStot of each time course (code, r_squared)."""
    res = ((data - pred) ** 2).sum(-1)
    return 1 - res / ((data - data.mean(-1, keepdims=True)) ** 2).sum(-1)


def folds(rng):
    """(R) 12 folds, each with one condition of every category, drawn at random: (fold, category) -> condition."""
    return np.array([rng.permutation(12) for _ in range(6)]).T


def cross_validate(model, data, fold, scaling=True, residual="vector", variant=False):
    """Mean R2 over the held-out time courses, the number of folds whose fit stopped at 500 evaluations, and for each
    parameter of the model the number of folds in which it ended on a bound (within 1e-6 of the range)."""
    out, stop = [], 0
    k0 = len(MODELS[model]["names"])
    lb, ub = np.array(MODELS[model]["lb"], float), np.array(MODELS[model]["ub"], float)
    hit = np.zeros(k0, int)
    for f in fold:
        use = np.ones((6, 12), bool)
        use[np.arange(6), f] = False
        x, nfev = fit(model, data, use, scaling, residual, variant)
        stop += nfev >= 500
        hit += np.minimum(x[:k0] - lb, ub - x[:k0]) <= 1e-6 * (ub - lb)
        pred = evaluate(model, x, variant=variant)[1]
        k = np.arange(6)
        out.append(r2(data[k, f], pred[k, f]))
    return float(np.mean(out)), int(stop), hit


# ---------------------------------------------------------------- predictions as electrode time courses
def from_predictions(P, els, cats=None):
    """Area time courses from predictions P {electrode: (category, condition, sample)}, averaged over categories as in
    the code: all six, or for each electrode the list in `cats`. Returns one (electrode, duration, sample), two (electrode,
    ISI, sample) and first, the prediction for one 134 ms stimulus."""
    o = np.array([P[e][np.arange(6) if cats is None else cats[i]].mean(0) for i, e in enumerate(els)])
    return dict(one=o[:, :6], two=o[:, 6:], first=o[:, 3].copy())


def drive_and_pool(params, cond, cats=None):
    """Input drive, normalization pool without sigma^n (electrode, sample) and sigma^n of the DN fits, for one of
    the 12 conditions, averaged over categories (mkFigure7.py, mkFigure9.py)."""
    N, D, S = [], [], []
    for i, x in enumerate(params):
        _, _, num, den = evaluate("DN", x, parts=True)
        c = np.arange(6) if cats is None else cats[i]
        s = max(x[4], 1e-12) ** x[3]
        N.append(num[c, cond].mean(0))
        D.append(den[c, cond].mean(0) - s)
        S.append(s)
    return np.array(N), np.array(D), np.array(S)


# ---------------------------------------------------------------- jobs for a process pool
def fit_job(a):
    key, model, data, scaling, residual, variant, *most = a
    x, n = fit(model, data, None, scaling, residual, variant, *most)
    sse = evaluate(model, x, data, variant=variant)[0][-1, -1]
    return key, x, n, float(sse / ((data - data.mean(-1, keepdims=True)) ** 2).sum())


def cv_job(a):
    key, model, data, fold, scaling, residual, variant = a
    return key, cross_validate(model, data, fold, scaling, residual, variant)
