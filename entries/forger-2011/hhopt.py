"""Minimum-norm stimuli for the Hodgkin and Huxley model, as Forger, Paydarfar and Clay (2011) define them."""
import math
import numpy as np
from numba import njit

DT = 0.05          # msec, step of the stimulus and of the integration (checked against 0.025 in the notebook)
T_OPT = 20.0       # msec, "to find the optimal stimulus over 20 msec in duration" (Methods, Calculus of variations)
SPIKE_V = 60.0     # mV above rest: the paper plots V - 60, so this is the shared rule, a peak above 0 mV


@njit(cache=True)
def _vtrap(x, y):
    return y * (1 - x / y / 2) if abs(x / y) < 1e-6 else x / (math.exp(x / y) - 1)


@njit(cache=True)
def rhs(s, I, phi, kn):
    """Equations 1 and 2; kn is 80 in the original model and 20 in the revised one (Methods)."""
    V, m, n, h = s
    am = 0.1 * phi * _vtrap(25 - V, 10.0); bm = 4 * phi * math.exp(-V / 18)
    ah = 0.07 * phi * math.exp(-V / 20); bh = phi / (math.exp(0.1 * (30 - V)) + 1)
    an = 0.01 * phi * _vtrap(10 - V, 10.0); bn = 0.125 * phi * math.exp(-V / kn)
    out = np.empty(4)
    out[0] = I - 120 * m**3 * h * (V - 115) - 36 * n**4 * (V + 12) - 0.3 * (V - 10.613)
    out[1] = am * (1 - m) - bm * m
    out[2] = an * (1 - n) - bn * n
    out[3] = ah * (1 - h) - bh * h
    return out


@njit(cache=True)
def step(s, I, dt, phi, kn):
    k1 = rhs(s, I, phi, kn); k2 = rhs(s + dt / 2 * k1, I, phi, kn)
    k3 = rhs(s + dt / 2 * k2, I, phi, kn); k4 = rhs(s + dt * k3, I, phi, kn)
    return s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


@njit(cache=True)
def run(s0, I, dt, phi, kn):
    out = np.empty((len(I) + 1, 4)); out[0] = s0
    for k in range(len(I)):
        out[k + 1] = step(out[k], I[k], dt, phi, kn)
    return out


@njit(cache=True)
def rest(phi, kn):
    s = np.array([0.0, 0.053, 0.318, 0.596])
    for _ in range(40000):
        s = step(s, 0.0, 0.025, phi, kn)
    return s


@njit(cache=True)
def peak_after(s, phi, kn, t=25.0, dt=0.05):
    """Highest V in the 25 msec after the stimulus ends at state s."""
    top = s[0]
    for _ in range(int(t / dt)):
        s = step(s, 0.0, dt, phi, kn)
        if s[0] > top: top = s[0]
        if not (abs(s[0]) < 500): return -1.0
    return top


@njit(cache=True)
def _syn(g, V, esyn, z):
    """Current and its slopes for a conductance kept from being negative (Text S1)."""
    x = z * g
    f = 1 / (1 + math.exp(-x)) if x > -700 else 0.0
    return g * f * (esyn - V), (f + x * f * (1 - f)) * (esyn - V), -g * f


@njit(cache=True)
def solve(s0, target, u0, dt, phi, kn, esyn, z, iters, tol):
    """Smallest sum of u**2 that takes the model from s0 to target. u is the current, or, with z > 0, the
    conductance of Text S1. Each iteration takes the minimum-norm solution of the linearised end condition,
    whose fixed points satisfy the Euler equations of the constrained problem (u proportional to the
    costate of V). Returns u, the current, the end error, and the change in the last step."""
    N = len(u0); u = u0.copy(); eps = 1e-6
    sc = np.array([1.0, 0.01, 0.01, 0.01])
    err = 1e9; dn = 1e9
    J = np.empty((4, N)); x = np.empty((N + 1, 4)); I = np.empty(N)
    A = np.empty((N, 4, 4)); B = np.empty((N, 4))
    for it in range(iters):
        x[0] = s0
        for k in range(N):
            if z > 0:
                I[k], di, dv = _syn(u[k], x[k, 0], esyn, z)
            else:
                I[k] = u[k]; di = 1.0; dv = 0.0
            x[k + 1] = step(x[k], I[k], dt, phi, kn)
            for j in range(4):
                h = eps * (1.0 if j == 0 else 0.01)
                p = x[k].copy(); p[j] += h; q = x[k].copy(); q[j] -= h
                A[k, :, j] = (step(p, I[k], dt, phi, kn) - step(q, I[k], dt, phi, kn)) / (2 * h)
            b = (step(x[k], I[k] + 1e-4, dt, phi, kn) - step(x[k], I[k] - 1e-4, dt, phi, kn)) / 2e-4
            A[k, :, 0] += b * dv
            B[k] = b * di
        if not np.all(np.isfinite(x[N])): return u, I, 1e9, 1e9
        err = np.max(np.abs((x[N] - target) / sc))
        P = np.eye(4)
        for k in range(N - 1, -1, -1):
            J[:, k] = P @ B[k]
            P = P @ A[k]
        r = target - x[N] + J @ u
        M = np.empty((4, 4)); rr = r / sc
        for a in range(4):
            for c in range(4): M[a, c] = np.dot(J[a], J[c]) / (sc[a] * sc[c])
        lam = np.linalg.solve(M, rr)
        new = np.zeros(N)
        for a in range(4): new += J[a] / sc[a] * lam[a]
        d = new - u; dn = np.sqrt(np.sum(d * d) / max(np.sum(new * new), 1e-12))
        if err < tol and dn < tol * 10: return u, I, err, dn
        w = min(1.0, 0.5 / dn)
        u = u + w * d
    return u, I, err, dn


def optimum(s0, target, phi, kn=80.0, guess=None, dt=DT, T=T_OPT, esyn=0.0, z=0.0, iters=300, tol=1e-6):
    N = int(round(T / dt)); g = np.zeros(N) if guess is None else guess
    u, I, err, dn = solve(s0, np.asarray(target, float), g, dt, phi, kn, esyn, z, iters, tol)
    return dict(u=u, I=I, err=err, change=dn, ok=bool(err < 1e-4 and dn < 1e-3),
                rms=float(np.sqrt(np.mean(I**2))), x=run(s0, I, dt, phi, kn))


def pulse(dur, sign, phi, kn=80.0, above=1.001, dt=0.01):
    """Threshold of a rectangular pulse, and the state at the end of one `above` times it."""
    s0 = rest(phi, kn); n = int(round(dur / dt))
    f = lambda a: peak_after(run(s0, np.full(n, sign * a), dt, phi, kn)[-1], phi, kn) > SPIKE_V
    lo, hi = 0.0, 1.0
    while not f(hi):
        hi *= 1.5
        if hi > 500: return None
    for _ in range(40):
        mid = (lo + hi) / 2; lo, hi = (lo, mid) if f(mid) else (mid, hi)
    a = hi * above; x = run(s0, np.full(n, sign * a), dt, phi, kn)
    return dict(amp=sign * a, thr=hi, end=x[-1], s0=s0, dur=dur)


def reach(s0, target, phi, kn=80.0, start=None, **kw):
    """`optimum` by continuation: the target is moved in steps from an end state already solved (`start`, a
    result of this function) or from rest, and a step that fails is halved."""
    target = np.asarray(target, float)
    a = s0 if start is None else start['x'][-1]; u = None if start is None else start['u']
    f, df, o = 0.0, 1.0, None
    while f < 1:
        g = min(1.0, f + df)
        new = optimum(s0, a + g * (target - a), phi, kn, guess=u, **kw)
        if new['ok']: f, u, o, df = g, new['u'], new, df * 2
        else: df /= 2
        if df < 1e-3: return new
    return o


def scipy_optimum(s0, target, phi, kn, guess):
    """The same problem as a boundary value problem on the Euler equations, with scipy's solve_bvp, the
    counterpart of Matlab's bvp4c that the paper used. The stimulus is half the costate of V."""
    from scipy.integrate import solve_bvp
    def f8(t, y):
        out = np.empty_like(y)
        for k in range(y.shape[1]):
            s, l = y[:4, k], y[4:, k]
            out[:4, k] = rhs(s, l[0] / 2, phi, kn)
            for j in range(4):
                h = 1e-5 * (1.0 if j == 0 else 0.01); p = s.copy(); p[j] += h; q = s.copy(); q[j] -= h
                out[4 + j, k] = -l @ (rhs(p, 0.0, phi, kn) - rhs(q, 0.0, phi, kn)) / (2 * h)
        return out
    t = np.linspace(0, T_OPT, len(guess['x'])); dt = t[1]
    lam = np.empty((4, len(t))); I = guess['I']
    # costates along the guess, from the end condition that reproduces its current
    P = np.eye(4); G = np.empty((len(t), 4, 4)); G[-1] = P
    for k in range(len(t) - 2, -1, -1):
        A = np.empty((4, 4))
        for j in range(4):
            h = 1e-5 * (1.0 if j == 0 else 0.01); p = guess['x'][k].copy(); p[j] += h; q = guess['x'][k].copy(); q[j] -= h
            A[:, j] = (step(p, I[k], dt, phi, kn) - step(q, I[k], dt, phi, kn)) / (2 * h)
        P = P @ A; G[k] = P
    end = np.linalg.lstsq(G[:-1, :, 0], 2 * I, rcond=None)[0]
    for k in range(len(t)): lam[:, k] = end @ G[k]
    r = solve_bvp(f8, lambda a, b: np.r_[a[:4] - s0, b[:4] - target], t, np.vstack([guess['x'].T, lam]), tol=1e-4,
                  max_nodes=20000)
    ts = np.linspace(0, T_OPT, 4001); i = r.sol(ts)[4] / 2
    return dict(ok=r.success, t=ts, I=i, rms=float(np.sqrt(np.trapezoid(i**2, ts) / T_OPT)))


SCALE = np.array([1.0, 0.01, 0.01, 0.01])      # one step unit of V (mV), m, n, h


@njit(cache=True)
def _search(s0, e, u, phi, kn, moves, size, smallest, dt, limit, spike_v):
    u, I, err, dn = solve(s0, e, u, dt, phi, kn, 0.0, 0.0, 100, 1e-6)
    best = np.sum(u * u); evals = 0
    sc = np.array([1.0, 0.01, 0.01, 0.01])
    while size > smallest and evals < limit:
        moved = False
        for k in range(len(moves)):
            while evals < limit:
                t = e + size * moves[k] * sc
                if peak_after(t, phi, kn) <= spike_v: break
                v, I, err, dn = solve(s0, t, u, dt, phi, kn, 0.0, 0.0, 60, 1e-6)
                evals += 1
                if err < 1e-5 and dn < 1e-4 and np.sum(v * v) < best * (1 - 1e-9):
                    best = np.sum(v * v); u = v; e = t; moved = True
                else: break
        if not moved: size /= 2
    return e, u, best, evals


def refine(s0, start, phi, kn=80.0, moves='any', size=0.4, smallest=1e-3, dt=0.1, limit=40000, guess=None,
           spike_v=SPIKE_V):
    """The search of Figure 5A over the end state: a change that still gives a spike and lowers the RMS current
    is kept, and the step is halved when none does. moves='one' changes one variable at a time (Methods,
    Calculus of variations); 'any' changes one or more (Results, Comparison ..., paragraph 1: "small changes
    in one or more of the four parameters"). `guess` is a stimulus to start from in place of continuation from rest."""
    M = np.array([[a, b, c, d] for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1) for d in (-1, 0, 1)], float)
    k = np.abs(M).sum(1); M = M[(k == 1) if moves == 'one' else (k > 0)]
    o = reach(s0, start, phi, kn, dt=dt) if guess is None else optimum(s0, start, phi, kn, guess=guess, dt=dt)
    e, u, best, evals = _search(s0, np.asarray(start, float), o['u'], phi, kn, M, size, smallest, dt, limit, spike_v)
    r = optimum(s0, e, phi, kn, guess=u, dt=dt); r.update(end=e, evals=evals); return r


def follow(found, phi, kn_to=20.0, steps=31):
    """Carry an optimum of the original model (kn 80, a result of `refine`) to the revised one in small steps of
    kn, refining the end state at each, for a phi at which the revised model has no 4 msec pulse to start from."""
    cur = found
    for kn in np.linspace(80.0, kn_to, steps)[1:]:
        e = cur["end"].copy()
        while peak_after(e, phi, kn) <= SPIKE_V: e[0] += 0.02
        cur = refine(rest(phi, kn), e, phi, kn, "one", 0.1, smallest=0.02, limit=300, guess=cur["u"])
        if not cur["ok"]: raise RuntimeError(f"no solution at kn {kn}")
    return cur
