"""Loading and model fitting for van den Berg & Ma (2018), eLife 7:e34963, on DRYAD:nf5dr6c.

Where each choice comes from. "Code" is the Matlab code in the deposit (fit_model.m,
create_fig_*.m). "Methods" is the paper's Materials and methods. [M], [F], [A], [N], [B] are the
method notes at the top of claims/berg-2018.yaml.

- Model (Equations 10 to 13): Von Mises errors, J = kappa*I1(kappa)/I0(kappa), J gamma distributed
  with mean Jbar and scale tau (code, discretize_gamma: gaminv(X, Jbar/tau, tau)).
- Gamma discretised at the probability midpoints of 50 equal bins (Methods; code, discretize_gamma).
- Expected cost in Equation 11: the claims file leaves open whether the integral is taken finely or
  with the same 50 bins. The code uses the 50 bins (cost_function), so that is the main reading,
  arm "code"; arm "fine" evaluates the integral by quadrature.
- Cost integral over the error: 359 bins on the circle, as the code (n_VM_bins = 360).
- Jbar_optimal: a port of Matlab's fminsearch from Jbar = 1 (Methods; code, LLH_function). Arm
  "fine" takes the minimum of a convex function by golden section, and 0 when p <= p0.
- Trial likelihoods are floored at 1e-3 in the code (LLH_function), which the Methods do not say.
  Main results have no floor, as the Methods (assumption), and every AIC claim is repeated with it.
- Bounds of tau, lambda and beta: the code's lb and ub (get_initpars), beta from 1e-4 as a log scale
  is searched.
- Optimiser: a coarse grid, then Nelder-Mead from the best grid points (Methods: starting points from
  a coarse grid; claims file [F]: any optimiser that reaches the maximum likelihood).
- The saturating cost (a stand-in for that of Sims 2015, not claimed to be it) is divided by its value
  at pi, so that it tends to (|e|/pi)^beta as s grows and holds the power cost as a limit. One of its
  starts is the power-cost fit at that limit (nested_start).
- Standard numerical choices without effect on results: J is tabulated on 1000 points and
  interpolated.
"""
import io
import math
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import scipy.io
import scipy.special as sp
from numba import njit

# where the workflow stages the pinned version (docs/archives/dryad.md)
ZIP = Path("/tmp") / "dryad" / "nf5dr6c" / "3987" / "VandenBerg_Ma_2018_data_and_code.zip"
# Table 1 of the paper: number of subjects per experiment
TABLE1_N = {1: 15, 2: 8, 3: 12, 4: 6, 5: 13, 6: 13, 7: 7}
BENCH = ("https://raw.githubusercontent.com/WeiJiMaLab/delayed_estimation_benchmark/"
         "2f7332282fd9e5fd66a15922a6c454d75bbea511/data/")


# ---------------------------------------------------------------- data
def read_zip_member(name):
    with zipfile.ZipFile(ZIP) as z:
        return z.read(name)


def load_all_entries(exp):
    """Every element of the cell array `data` in data_E<exp>.mat, as deposited."""
    m = scipy.io.loadmat(io.BytesIO(read_zip_member(f"data/data_E{exp}.mat")),
                         squeeze_me=True, struct_as_record=False)
    return [dict(exp=exp, sub=i + 1, p=np.asarray(d.p_i, float), N=np.asarray(d.N, int),
                 err=np.asarray(d.error, float)) for i, d in enumerate(m["data"])]


def load_experiment(exp):
    """The experiment's own subjects: the first Table 1 entries (the rest are copies of others)."""
    return load_all_entries(exp)[:TABLE1_N[exp]]


# ---------------------------------------------------------------- tables
NU = 1000
UMAX = math.log1p(math.sqrt(19999.0))
DU = UMAX / (NU - 1)
U_J = np.expm1(np.arange(NU) * DU) ** 2


def j_of_kappa(k):
    k = np.asarray(k, float)
    return k * sp.ive(1, k) / sp.ive(0, k)


def kappa_of_j(j):
    """Numerical inverse of J(kappa), Newton from a good start."""
    j = np.atleast_1d(np.asarray(j, float))
    k = np.where(j < 1, np.sqrt(2 * j), j + 0.5)
    for _ in range(60):
        r = sp.ive(1, k) / sp.ive(0, k)
        d = np.where(k > 0, k * (1 - r * r), 1)
        step = np.where(k > 0, (k * r - j) / np.where(d > 0, d, 1), 0)
        k = np.where(k - step > 0, k - step, k / 2)
    return k


U_K = kappa_of_j(U_J)


def vm_bins(n_bins=360):
    x = np.linspace(-np.pi, np.pi, n_bins)
    x = x[1:] - np.diff(x[:2]) / 2
    x = np.abs(x[(n_bins - 1) // 2:])            # half circle, by symmetry
    w = np.full(x.size, 2.0)
    if (n_bins - 1) % 2:
        w[0] = 1.0
    y = w * np.exp(U_K[:, None] * (np.cos(x) - 1))
    return x, y / y.sum(1, keepdims=True)


VX, VY = vm_bins()
LOGA0, DLA, NLA = -14.0, 0.005, 4200              # log shape grid of the gamma quantile table


def _quantile_table():
    a = np.exp(LOGA0 + DLA * np.arange(NLA))[:, None]
    u = ((np.arange(50) + 0.5) / 50)[None, :]
    small = (np.log(u) + sp.gammaln(a + 1)) / a
    q = np.log(np.maximum(sp.gammaincinv(np.broadcast_to(a, (NLA, 50)), u), 1e-300))
    return np.maximum(np.where(small < -20, small, q), -700.0)


LQ = _quantile_table()
Z50 = sp.ndtri((np.arange(50) + 0.5) / 50)

# cost kinds: 0 power |e|^beta; 1 minus cosine; 2 saturating 1-exp(-(|e|/s)^beta), over its value at pi; 3 binary threshold


@njit(nogil=True, cache=False)
def cost_table(kind, beta, s, vx, vy):
    n = vx.size
    c = np.empty(n)
    for i in range(n):
        e = vx[i]
        if kind == 0:
            c[i] = e ** beta
        elif kind == 1:
            c[i] = -math.cos(e)
        elif kind == 2:
            c[i] = math.expm1(-(e / s) ** beta) / math.expm1(-(math.pi / s) ** beta)
        else:
            c[i] = 1.0 if e >= s else 0.0
    return vy @ c


@njit(nogil=True, cache=False)
def gamma_bins(Jbar, tau, out, LQ, Z50):
    """Quantiles of gamma(mean Jbar, scale tau) at 50 probability midpoints, as table positions."""
    a = Jbar / tau
    if a > 1000.0:
        r = 1.0 / (9 * a)
        for k in range(50):                        # Wilson-Hilferty, for near-fixed precision
            v = 1 - r + Z50[k] * math.sqrt(r)
            out[k] = Jbar * v * v * v
    else:
        pos = (math.log(max(a, 1e-300)) - LOGA0) / DLA
        if pos <= 0:
            out[:] = 0.0
            return
        i = min(int(pos), NLA - 2)
        f = pos - i
        for k in range(50):
            out[k] = tau * math.exp(LQ[i, k] * (1 - f) + LQ[i + 1, k] * f)
    for k in range(50):
        J = min(out[k], 19998.9)
        out[k] = math.log1p(math.sqrt(J)) / DU


@njit(nogil=True, cache=False)
def ecost50(Jbar, tau, C, buf, LQ, Z50):
    if Jbar < 0:
        return np.inf
    if Jbar == 0:
        return C[0]
    gamma_bins(Jbar, tau, buf, LQ, Z50)
    t = 0.0
    for k in range(50):
        i = int(buf[k])
        f = buf[k] - i
        t += C[i] * (1 - f) + C[i + 1] * f
    return t / 50


@njit(nogil=True, cache=False)
def jopt_fminsearch(p, lam, tau, C, buf, LQ, Z50):
    """Port of Matlab's fminsearch (n = 1) from Jbar = 1 with its default tolerances."""
    def_f = lambda x: p * ecost50(x, tau, C, buf, LQ, Z50) + lam * x
    x0, x1 = 1.0, 1.05
    f0, f1 = def_f(x0), def_f(x1)
    if f1 < f0:
        x0, x1, f0, f1 = x1, x0, f1, f0
    for _ in range(200):
        if abs(f0 - f1) <= 1e-4 and abs(x0 - x1) <= 1e-4:
            break
        xr = 2 * x0 - x1
        fr = def_f(xr)
        if fr < f0:
            xe = 3 * x0 - 2 * x1
            fe = def_f(xe)
            if fe < fr:
                x1, f1 = xe, fe
            else:
                x1, f1 = xr, fr
        else:                                      # n = 1: fr >= f0 is never better than second best
            if fr < f1:
                xc = 1.5 * x0 - 0.5 * x1
                fc = def_f(xc)
                ok = fc <= fr
            else:
                xc = 0.5 * x0 + 0.5 * x1
                fc = def_f(xc)
                ok = fc < f1
            if ok:
                x1, f1 = xc, fc
            else:
                x1 = x0 + 0.5 * (x1 - x0)
                f1 = def_f(x1)
        if f1 < f0:
            x0, x1, f0, f1 = x1, x0, f1, f0
    return x0


@njit(nogil=True, cache=False)
def cub(C, pos):
    """Cubic (4 point Lagrange) interpolation in the cost table."""
    i = min(max(int(pos), 1), NU - 3)
    f = pos - i
    return (-f * (f - 1) * (f - 2) / 6 * C[i - 1] + (f + 1) * (f - 1) * (f - 2) / 2 * C[i]
            - (f + 1) * f * (f - 2) / 2 * C[i + 1] + (f + 1) * f * (f - 1) / 6 * C[i + 2])


@njit(nogil=True, cache=False)
def ecost_fine(Jbar, tau, C):
    """Integral of Equation 12 over the gamma by the trapezoid rule in log J."""
    if Jbar <= 0:
        return C[0]
    a = Jbar / tau
    w = 1 / math.sqrt(a)
    lo = max(math.log(a) - 10 * w - (0 if a > 1 else 5), -45.0)
    hi = math.log(a + 10 * math.sqrt(a) + 40)
    if a > 25:
        hi = min(hi, math.log(a) + 10 * w)
    h = min(0.12, 0.25 * w)
    n = int((hi - lo) / h) + 1
    lg = math.lgamma(a)
    t = 0.0
    for i in range(n + 1):
        s = lo + i * h
        e = math.exp(s)
        d = math.exp(a * s - e - lg)
        t += d * (cub(C, math.log1p(math.sqrt(min(tau * e, 19998.0))) / DU) - C[0])
    return C[0] + t * h


@njit(nogil=True, cache=False)
def slope0_fine(tau, C):
    """d/dJbar of the expected cost at Jbar = 0 (limit of ecost_fine): (1/tau) int (c(J)-c(0)) e^-t/t dt."""
    t = 0.0
    h = 0.05
    for i in range(1100):
        s = -50 + i * h
        e = math.exp(s)
        if e > 60:
            break
        t += math.exp(-e) * (cub(C, math.log1p(math.sqrt(min(tau * e, 19998.0))) / DU) - C[0])
    return t * h / tau


@njit(nogil=True, cache=False)
def jopt_fine(p, lam, tau, C):
    if p * abs(slope0_fine(tau, C)) <= lam:
        return 0.0
    g = 0.6180339887498949
    a, b = math.log(1e-7), math.log(5000.0)
    x1, x2 = b - g * (b - a), a + g * (b - a)
    f1 = p * ecost_fine(math.exp(x1), tau, C) + lam * math.exp(x1)
    f2 = p * ecost_fine(math.exp(x2), tau, C) + lam * math.exp(x2)
    for _ in range(36):
        if f1 <= f2:
            b, x2, f2 = x2, x1, f1
            x1 = b - g * (b - a)
            f1 = p * ecost_fine(math.exp(x1), tau, C) + lam * math.exp(x1)
        else:
            a, x1, f1 = x1, x2, f2
            x2 = a + g * (b - a)
            f2 = p * ecost_fine(math.exp(x2), tau, C) + lam * math.exp(x2)
    return math.exp((a + b) / 2)


# ---------------------------------------------------------------- likelihood
def pack(p, err):
    """Group trials by probing probability; equal |error| values are merged with a count."""
    ps = np.unique(p)[::-1]
    dens, cnt, start = [], [], [0]
    for q in ps:
        e, n = np.unique(np.round(np.abs(err[p == q]), 9), return_counts=True)
        dens.append(np.exp(U_K[:, None] * (np.cos(e) - 1)) / (2 * np.pi * sp.ive(0, U_K))[:, None])
        cnt.append(n)
        start.append(start[-1] + e.size)
    return ps, np.ascontiguousarray(np.hstack(dens)), np.concatenate(cnt).astype(float), np.array(start)


@njit(nogil=True, cache=False, fastmath=True)
def cond_ll(Jbar, tau, D, cnt, i0, i1, floor, buf, LQ, Z50):
    gamma_bins(max(Jbar, 0.0), tau, buf, LQ, Z50)
    n = i1 - i0
    pr = np.zeros(n)
    for k in range(50):
        i = int(buf[k])
        f = buf[k] - i
        r0, r1 = D[i, i0:i1], D[i + 1, i0:i1]
        for j in range(n):
            pr[j] += (1 - f) * r0[j] + f * r1[j]
    t = 0.0
    for j in range(n):
        t += cnt[i0 + j] * math.log(max(pr[j] / 50, floor))
    return t


# models: 0 rational; 1 power law; 2 fixed resource / proportional; 3 Bays (E7 displays)
@njit(nogil=True, cache=False)
def predict(model, kind, fixb, x, taufix, ps, arm, vx, vy, buf, LQ, Z50, out):
    """Fill out[c] with Jbar per condition; return tau, and beta, lambda, s (nan when unused).
    fixb > 0 fixes the exponent of the power cost."""
    n = ps.size
    beta = lam = s = np.nan
    if model in (0, 3):
        i = 0
        beta, s = 1.0, 1.0
        if kind == 0:
            if fixb > 0:
                beta = fixb
            else:
                beta = math.exp(x[0]); i = 1
        elif kind == 2:
            beta, s = math.exp(x[0]), math.exp(x[1]); i = 2
        tau = taufix if taufix > 0 else math.exp(x[i + 1])
        if not (1e-4 <= beta <= 10 and 1e-4 <= tau <= 200 and 1e-3 <= s <= 1e290):
            return np.nan, beta, lam, s
        C = cost_table(kind, beta, s, vx, vy)
        if model == 0:
            lam = math.exp(x[i]) * (C[0] - C[342])        # table point nearest J = 20
            if not (1e-8 <= lam <= 1):
                return np.nan, beta, lam, s
            for c in range(n):
                if arm == 0:
                    out[c] = jopt_fminsearch(ps[c], lam, tau, C, buf, LQ, Z50)
                else:
                    out[c] = jopt_fine(ps[c], lam, tau, C)
        else:
            Jt = math.exp(x[i])
            if Jt > 5000:
                return np.nan, beta, lam, s
            lam = Jt
            # E7 displays: one cued item (p = 3/(N+2)) and N-1 uncued (p = 1/(N+2)), N = 2, 4, 8
            for N in (2, 4, 8):
                pc, pu = 3.0 / (N + 2), 1.0 / (N + 2)
                best, fb = 0.0, np.inf
                lo, hi = 0.0, 1.0
                for rep in range(4):
                    st = (hi - lo) / 20
                    for g in range(21):
                        w = lo + g * st
                        f = (pc * ecost50(w * Jt, tau, C, buf, LQ, Z50)
                             + (N - 1) * pu * ecost50((1 - w) * Jt / (N - 1), tau, C, buf, LQ, Z50))
                        if f < fb:
                            fb, best = f, w
                    lo, hi = max(0.0, best - st), min(1.0, best + st)
                for c in range(n):
                    if abs(ps[c] - pc) < 1e-6:
                        out[c] = best * Jt
                    if abs(ps[c] - pu) < 1e-6:
                        out[c] = (1 - best) * Jt / (N - 1)
        return tau, beta, lam, s
    k = 2 if model == 1 else 1
    tau = taufix if taufix > 0 else math.exp(x[k])
    if not 1e-4 <= tau <= 200:
        return np.nan, beta, lam, s
    a = x[1] if model == 1 else -1.0
    for c in range(n):
        out[c] = min(math.exp(min(x[0], 20.0)) * (1 / ps[c]) ** a, 19000.0)
    return tau, beta, lam, s


@njit(nogil=True, cache=False)
def nll(model, kind, fixb, x, taufix, arm, floor, ps, D, cnt, st, vx, vy, LQ, Z50):
    buf = np.empty(50)
    J = np.empty(ps.size)
    tau, b, l, s = predict(model, kind, fixb, x, taufix, ps, arm, vx, vy, buf, LQ, Z50, J)
    if not tau > 0:
        return 1e10
    t = 0.0
    for c in range(ps.size):
        t -= cond_ll(J[c], tau, D, cnt, st[c], st[c + 1], floor, buf, LQ, Z50)
    return t


@njit(nogil=True, cache=False)
def nelder_mead(x0, step, maxit, tol, model, kind, fixb, taufix, arm, floor, ps, D, cnt, st, vx, vy, LQ, Z50):
    n = x0.size
    f = lambda x: nll(model, kind, fixb, x, taufix, arm, floor, ps, D, cnt, st, vx, vy, LQ, Z50)
    X = np.empty((n + 1, n))
    F = np.empty(n + 1)
    X[0] = x0
    F[0] = f(x0)
    for i in range(n):
        X[i + 1] = x0
        X[i + 1, i] += step
        F[i + 1] = f(X[i + 1])
    for it in range(maxit):
        o = np.argsort(F)
        X, F = X[o], F[o]
        if F[-1] - F[0] < tol and np.abs(X - X[0]).max() < 0.02:
            break
        m = np.zeros(n)
        for i in range(n):
            m += X[i] / n
        xr = 2 * m - X[-1]
        fr = f(xr)
        if fr < F[0]:
            xe = 3 * m - 2 * X[-1]
            fe = f(xe)
            if fe < fr:
                X[-1], F[-1] = xe, fe
            else:
                X[-1], F[-1] = xr, fr
        elif fr < F[-2]:
            X[-1], F[-1] = xr, fr
        else:
            xc = 1.5 * m - 0.5 * X[-1] if fr < F[-1] else 0.5 * (m + X[-1])
            fc = f(xc)
            if fc < min(fr, F[-1]):
                X[-1], F[-1] = xc, fc
            else:
                for i in range(1, n + 1):
                    X[i] = X[0] + 0.5 * (X[i] - X[0])
                    F[i] = f(X[i])
    i = np.argmin(F)
    return X[i], F[i]


# ---------------------------------------------------------------- coarse grid of starting points
LJ = np.linspace(math.log(1e-3), math.log(400), 45)
LT = np.linspace(math.log(0.05), math.log(150), 14)


@njit(nogil=True, cache=False)
def ll_table(ps, D, cnt, st, taus, LJ, floor, LQ, Z50):
    """Log likelihood of each condition on a grid of tau and Jbar."""
    buf = np.empty(50)
    T = np.empty((taus.size, ps.size, LJ.size))
    for t in range(taus.size):
        for c in range(ps.size):
            for j in range(LJ.size):
                T[t, c, j] = cond_ll(math.exp(LJ[j]), taus[t], D, cnt, st[c], st[c + 1], floor, buf, LQ, Z50)
    return T


@njit(nogil=True, cache=False)
def grid_J(model, kind, fixb, X, taufix, ps, vx, vy, LQ, Z50):
    """Jbar per grid point and condition, under the 50-bin cost."""
    buf = np.empty(50)
    out = np.empty((X.shape[0], ps.size))
    for i in range(X.shape[0]):
        J = np.empty(ps.size)
        tau, b, l, s = predict(model, kind, fixb, X[i], taufix, ps, 0, vx, vy, buf, LQ, Z50, J)
        if not tau > 0:
            J[:] = np.nan
        out[i] = J
    return out


# name: (model, cost kind, fixed exponent, fixed tau, number of free parameters)
MODELS = {
    "rational": (0, 0, 0.0, 0.0, 3),
    "power law": (1, 0, 0.0, 0.0, 3),
    "fixed resource": (2, 0, 0.0, 0.0, 2),
    "EP rational": (0, 0, 0.0, 1e-3, 2),
    "EP power law": (1, 0, 0.0, 1e-3, 2),
    "EP fixed resource": (2, 0, 0.0, 1e-3, 1),
    "cost |e|": (0, 0, 1.0, 0.0, 2),
    "cost e^2": (0, 0, 2.0, 0.0, 2),
    "cost -cos": (0, 1, 0.0, 0.0, 2),
    "cost saturating": (0, 2, 0.0, 0.0, 4),
    "Bays": (3, 0, 0.0, 0.0, 3),
}
_LB = np.log([1e-3, 0.02, 0.1, 0.25, 0.5, 0.8, 1.2, 1.8, 2.5, 4.0, 7.0])
_LR = np.linspace(math.log(1e-4), math.log(1.0), 13)
_grids = {}


def nested_start(res):
    """A start for the saturating cost at a rational fit: s so large that the cost is the power cost."""
    ls = min(math.log(math.pi) + 12 / res["beta"], 660.0)      # (pi/s)^beta = exp(-12)
    return np.array([res["x"][0], ls, res["x"][1], res["x"][2]])


def start_grid(name, ps):
    """Grid of search vectors with the Jbar they predict; the same for all subjects."""
    key = (name, tuple(np.round(ps, 9)))
    if key not in _grids:
        model, kind, fixb, taufix, _ = MODELS[name]
        tauax = [] if taufix else [LT]
        if model == 0:
            ax = ([_LB] if kind == 0 and not fixb else [_LB[2:9:2], np.log([0.3, 0.7, 1.5, 4, 20])]
                  if kind == 2 else []) + [_LR]
        elif model == 1:
            ax = [np.linspace(-2, 6, 25), np.linspace(-3, 0.5, 15)]
        elif model == 2:
            ax = [np.linspace(-2, 6, 40)]
        else:
            ax = [_LB[::2], np.linspace(0, 6, 10)]
            tauax = [LT[::2]]
        X = np.stack([g.ravel() for g in np.meshgrid(*(ax + tauax), indexing="ij")], 1)
        J = grid_J(model, kind, fixb, X, taufix, ps, VX, VY, LQ, Z50)
        ok = np.isfinite(J).all(1)
        _grids[key] = (X[ok], J[ok])
    return _grids[key]


def fit(name, pk, floor=1e-3, arm=0, n_start=4, extra=()):
    """Maximum likelihood fit of one model to packed data. Returns nll, parameters, Jbar."""
    ps, D, cnt, st = pk
    if name == "non-parametric":
        return fit_np(pk, floor)
    model, kind, fixb, taufix, k = MODELS[name]
    X, J = start_grid(name, ps)
    taus = np.array([taufix]) if taufix else np.exp(LT)
    T = ll_table(ps, D, cnt, st, taus, LJ, floor, LQ, Z50)
    ti = np.zeros(len(X), int) if taufix else np.abs(X[:, -1][:, None] - LT).argmin(1)
    pos = np.clip((np.log(np.maximum(J, 1e-9)) - LJ[0]) / (LJ[1] - LJ[0]), 0, LJ.size - 1.001)
    j = pos.astype(int)
    f = pos - j
    c = np.arange(ps.size)[None, :]
    G = -((1 - f) * T[ti[:, None], c, j] + f * T[ti[:, None], c, j + 1]).sum(1)
    order = np.argsort(G)
    starts = [np.asarray(e, float) for e in extra]
    chosen = []
    for i in order:                                  # best grid points that are not neighbours
        if all(np.abs(X[i] - c_).max() > 1.0 for c_ in chosen):
            chosen.append(X[i])
        if len(chosen) == n_start:
            break
    args = (model, kind, fixb, taufix, arm, floor, ps, D, cnt, st, VX, VY, LQ, Z50)
    res = [nelder_mead(s, 0.3, 400, 1e-3, *args) for s in starts + chosen]
    fs = np.array([r[1] for r in res])
    x, _ = res[int(fs.argmin())]
    x, fb = nelder_mead(x, 0.15, 400, 1e-4, *args)   # restart from the best
    Jout = np.empty(ps.size)
    tau, beta, lam, s = predict(model, kind, fixb, x, taufix, ps, arm, VX, VY, np.empty(50), LQ, Z50, Jout)
    return dict(nll=fb, x=x, tau=tau, beta=beta, lam=lam, s=s, J=Jout, k=k, ps=ps, starts=fs)


@njit(nogil=True, cache=False)
def np_profile(tau, ps, D, cnt, st, floor, LQ, Z50, J):
    """Best Jbar of each condition at a given tau; returns the summed negative log likelihood."""
    buf = np.empty(50)
    tot = 0.0
    g = 0.6180339887498949
    lo0, hi0, m = math.log(1e-3), math.log(2000.0), 30
    for c in range(ps.size):
        best, jb = -np.inf, 0
        for j in range(m):
            v = cond_ll(math.exp(lo0 + j * (hi0 - lo0) / (m - 1)), tau, D, cnt, st[c], st[c + 1], floor, buf, LQ, Z50)
            if v > best:
                best, jb = v, j
        a = lo0 + max(jb - 1, 0) * (hi0 - lo0) / (m - 1)
        b = lo0 + min(jb + 1, m - 1) * (hi0 - lo0) / (m - 1)
        x1, x2 = b - g * (b - a), a + g * (b - a)
        f1 = cond_ll(math.exp(x1), tau, D, cnt, st[c], st[c + 1], floor, buf, LQ, Z50)
        f2 = cond_ll(math.exp(x2), tau, D, cnt, st[c], st[c + 1], floor, buf, LQ, Z50)
        for _ in range(16):
            if f1 >= f2:
                b, x2, f2 = x2, x1, f1
                x1 = b - g * (b - a)
                f1 = cond_ll(math.exp(x1), tau, D, cnt, st[c], st[c + 1], floor, buf, LQ, Z50)
            else:
                a, x1, f1 = x1, x2, f2
                x2 = a + g * (b - a)
                f2 = cond_ll(math.exp(x2), tau, D, cnt, st[c], st[c + 1], floor, buf, LQ, Z50)
        J[c] = math.exp((a + b) / 2)
        tot -= max(f1, f2)
    return tot


def fit_np(pk, floor=1e-3):
    """Non-parametric model: one free Jbar per condition and a common tau."""
    ps, D, cnt, st = pk
    J = np.empty(ps.size)
    f = lambda lt: np_profile(math.exp(lt), ps, D, cnt, st, floor, LQ, Z50, J)
    grid = np.linspace(math.log(1e-3), math.log(200), 26)
    v = [f(t) for t in grid]
    i = int(np.argmin(v))
    a, b = grid[max(i - 1, 0)], grid[min(i + 1, 25)]
    g = 0.6180339887498949
    x1, x2 = b - g * (b - a), a + g * (b - a)
    f1, f2 = f(x1), f(x2)
    for _ in range(14):
        if f1 <= f2:
            b, x2, f2 = x2, x1, f1
            x1 = b - g * (b - a); f1 = f(x1)
        else:
            a, x1, f1 = x1, x2, f2
            x2 = a + g * (b - a); f2 = f(x2)
    lt = (a + b) / 2
    fb = f(lt)
    return dict(nll=fb, tau=math.exp(lt), J=J.copy(), k=ps.size + 1, ps=ps, x=None,
                beta=np.nan, lam=np.nan)


def heldout_ll(res, pk, floor=1e-3):
    """Log likelihood of packed trials under a fit made on other trials of the same conditions."""
    ps, D, cnt, st = pk
    t = 0.0
    for c, p in enumerate(ps):
        J = res["J"][int(np.abs(res["ps"] - p).argmin())]
        t += cond_ll(J, res["tau"], D, cnt, st[c], st[c + 1], floor, np.empty(50), LQ, Z50)
    return t


def run_parallel(fn, jobs, workers=4):
    """The fits release the GIL, so threads run them in parallel."""
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda j: fn(*j), jobs))


# ---------------------------------------------------------------- summary statistics
def moments(res):
    """First and second trigonometric moments of the fitted error distribution per condition."""
    a1, a2 = sp.ive(1, U_K) / sp.ive(0, U_K), sp.ive(2, U_K) / sp.ive(0, U_K)
    m1, m2 = [], []
    for J in res["J"]:
        b = np.empty(50)
        gamma_bins(max(J, 0.0), res["tau"], b, LQ, Z50)
        m1.append(np.interp(b, np.arange(NU), a1).mean())
        m2.append(np.interp(b, np.arange(NU), a2).mean())
    return np.array(m1), np.array(m2)


def model_stats(res):
    """Circular variance, kurtosis E[cos 2e], and kurtosis normalised by the resultant length."""
    r, m2 = moments(res)
    return 1 - r, m2, (m2 - r ** 4) / (1 - r) ** 2


def data_stats(err):
    """The same three statistics of data (Circular Statistics Toolbox definitions, about the mean)."""
    z = np.exp(1j * err).mean()
    z2 = np.exp(2j * err).mean()
    r, mu = abs(z), np.angle(z)
    k = np.cos(2 * (err - mu)).mean()
    k0 = (abs(z2) * np.cos(np.angle(z2) - 2 * mu) - r ** 4) / (1 - r) ** 2
    return 1 - r, k, k0


def density(res, c, x):
    """Fitted error density of condition c at the angles x."""
    b = np.empty(50)
    gamma_bins(max(res["J"][c], 0.0), res["tau"], b, LQ, Z50)
    k = np.interp(b, np.arange(NU), U_K)[:, None]
    return (np.exp(k * (np.cos(x) - 1)) / (2 * np.pi * sp.ive(0, k))).mean(0)


def power_cost(beta, kind=0, s=1.0, bins=None):
    x, y = bins if bins else (VX, VY)
    return cost_table(kind, float(beta), float(s), x, y)


def p0_formula(lam, tau, beta):
    """p0 = lambda / |derivative of the expected behavioural cost at 0| (Theory; Appendix 1)."""
    return lam / abs(slope0_fine(tau, power_cost(beta)))


def p0_search(lam, tau, beta, arm=1, grid=np.linspace(0.001, 1, 1000)):
    """Smallest p on a grid at which minimising Equation 11 gives a resource above 0 (1e-3)."""
    C = power_cost(beta)
    for p in grid:
        J = jopt_fine(p, lam, tau, C) if arm else jopt_fminsearch(p, lam, tau, C, np.empty(50), LQ, Z50)
        if J > 1e-3:
            return p
    return np.nan


# ---------------------------------------------------------------- Bayes factors
def jzs_bf10(t, n, df, r=0.707, side=0):
    """Default (JZS) Bayes factor with a Cauchy(0, r) prior on effect size; side = 1 for a one-sided
    prior on positive effects (as JASP's BF+0). n is the effective sample size."""
    from scipy.integrate import quad
    from scipy.stats import cauchy, nct, t as tdist
    f = lambda d: nct.pdf(t, df, d * math.sqrt(n)) * cauchy.pdf(d, 0, r)
    c = t / math.sqrt(n)
    w = 12 / math.sqrt(n)
    pts = [max(c - w, -8), c, min(c + w, 8)]
    if side:
        pts = [max(p, 0) for p in pts]
        f1 = sum(quad(f, a, b, limit=200)[0] for a, b in zip(pts[:-1], pts[1:]) if b > a) * 2
    else:
        f1 = sum(quad(f, a, b, limit=200)[0] for a, b in zip(pts[:-1], pts[1:]))
    return f1 / tdist.pdf(t, df)


# ---------------------------------------------------------------- simulations without data
def total_cost_curve(tau, C, js):
    """Expected behavioural cost (fine integral) at each resource in js."""
    return np.array([ecost_fine(j, tau, C) for j in js])


def brute_optimum(p, lam, tau, C, js, cj):
    """Global minimum of Equation 11 by exhaustive search over js (js[0] = 0), then golden section
    between the neighbours. Uses no p0 formula, so it can test that formula."""
    i = int(np.argmin(p * cj + lam * js))
    if i == 0:
        return 0.0
    a, b = js[i - 1], js[min(i + 1, js.size - 1)]
    g = 0.6180339887498949
    f = lambda x: p * ecost_fine(x, tau, C) + lam * x
    for _ in range(45):
        x1, x2 = b - g * (b - a), a + g * (b - a)
        if f(x1) <= f(x2):
            b = x2
        else:
            a = x1
    return (a + b) / 2


class ChangeDetection:
    """Monte Carlo model of whole-display change detection (Equation 14; Appendix 1, Optimal decision
    rule). Fixed precision, the same resource for an item in both displays, a change on half of the
    trials, uniform change size (readings fixed in the claim's criterion). The same uniform draws
    serve every resource value."""

    def __init__(self, seed, js, n_items, m):
        rng = np.random.default_rng(seed)
        grid = np.linspace(-np.pi, np.pi, 2001)
        self.js, self.m = js, m
        self.L0 = np.empty((n_items, js.size, m), np.float32)     # likelihood ratio, no change
        self.L1 = np.empty_like(self.L0)                          # and with a change
        for it in range(n_items):
            u1, u2, ch = rng.random(m), rng.random(m), rng.uniform(-np.pi, np.pi, m)
            for a, k in enumerate(kappa_of_j(js)):
                pdf = np.exp(k * (np.cos(grid) - 1))
                cdf = np.concatenate([[0], np.cumsum((pdf[1:] + pdf[:-1]) / 2)])
                cdf /= cdf[-1]
                d = np.interp(u2, cdf, grid) - np.interp(u1, cdf, grid)
                for L, dd in ((self.L0, d), (self.L1, d + ch)):
                    kk = k * np.sqrt(np.maximum(2 + 2 * np.cos(dd), 0))
                    L[it, a] = np.exp(np.minimum(2 * np.log(sp.ive(0, k)) + 2 * k
                                                 - np.log(sp.ive(0, kk)) - kk, 80))

    def perr_pair(self):
        """Error probability for two items on the grid js x js."""
        n = self.js.size
        P = np.empty((n, n))
        for a in range(n):
            for b in range(n):
                fa = (self.L0[0, a] + self.L0[1, b] > 2).mean()
                hit = ((self.L1[0, a] + self.L0[1, b] > 2).mean()
                       + (self.L0[0, a] + self.L1[1, b] > 2).mean()) / 2
                P[a, b] = 0.5 * fa + 0.5 * (1 - hit)
        P[0, 0] = 0.5                              # both ratios are exactly 1: always "no change"
        return P

    def rates(self, K):
        """False alarm and hit rates per resource, K encoded items, change in an encoded item."""
        s0 = self.L0[:K].sum(0)
        s1 = s0 - self.L0[0] + self.L1[0]
        return (s0 > K).mean(1), (s1 > K).mean(1)
