"""Loading CRCNS mt-1 and fitting the MT models of Cui et al. (2013).

Where each choice comes from ("claims" is claims/cui-2013.yaml, whose header, THE FIT and O1 to O13,
cites the paper; "paper" is J Neurosci 33:16715):

- 25-ms bins, 10-s segments, 80/20 split, reserved 20%, fixation rule, Eqs. 1 to 12: claims, THE FIT.
- Velocity field on a 15 x 15 grid at 2 degrees centred on RFloc, the aperture centre being relative
  to it: claims O5 (a), and the data set's own DemoScript.m and GetVelField.m.
- Speed on a log(1 + speed) scale: the data set's LogSpeedTune.m; the ticks of the paper's Figure 3B
  (0, 1, 2, 4, 8, 16) are spaced this way. Ten tents equally spaced on it up to the 99th percentile of
  the unit's stimulus speed, and zero output at zero speed: standard choice (claims O5, O6).
- The kernel is taken as zero outside its range, before lag 0 and after the last lag, in its curvature
  penalty; without this the penalty leaves a linear trend free: standard choice.
- Penalties: kernel and speed curvature and sparseness common to all units (claims O3 a), values are
  assumptions, stated in PEN below; smoothness from SMOOTH, per unit and component, on the reserved 20%.
- Alternation: at most MAXIT rounds, stopped when a round gains under TOL nats: standard choice;
  fit_checks.ipynb repeats the fit with 30 rounds.
- Signs: only the spatial weights are constrained (paper, Modeling of MT neurons, "rectified spatial
  weighting functions"). Kernels and speed tunings are free in sign, so a component with weights <= 0 can
  raise the rate at some lags; mtsim.main_sign says which do. pos_speed=True bounds the speed tunings at
  zero, a variant.
"""
import io
import os
import zipfile
import zlib

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import fsspec
import numba as nb
import numpy as np
import scipy.io as sio
from scipy.stats import norm

BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/mt-1/"
DATA_ZIP = BASE + "crcns-mt1-data.zip"
BIN = 25.0  # ms
NG, RES = 15, 2.0
NX = NG * NG
NSP = 10
NLAG = 40
PEN = dict(kernel=300.0, speed=300.0, sparse=30.0)
SMOOTH = (10.0, 100.0, 1000.0)
SPARSE = (3.0, 30.0, 100.0)
MAXIT, TOL = 8, 2.0
ax = (np.arange(NG) - (NG - 1) / 2) * RES
GX, GY = [a.ravel() for a in np.meshgrid(ax, ax)]


def seed_of(claim, k=0):
    """The protocol's seed for a claim, plus k."""
    return zlib.crc32(f"cui-2013/{claim}".encode()) + k


# ---------------------------------------------------------------- loading
def read_member(name):
    with fsspec.open(DATA_ZIP, block_size=2**21).open() as f:
        return zipfile.ZipFile(f).read(name)


def load_raw(i):
    """The mtdata struct of Cell<i>.mat, streamed from the bucket, as a dict."""
    d = sio.loadmat(io.BytesIO(read_member(f"crcns-mt1-data/Cell{i}.mat")), struct_as_record=False,
                    squeeze_me=True)["mtdata"]
    o = {k: getattr(d, k) for k in d._fieldnames}
    o["cell"] = i
    o["dt"] = float(o["dt"])
    for k in ("opticflows", "aperturecenter", "eyeloc", "spkbinned"):
        o[k] = np.asarray(o[k], float)
    o["channels"] = [np.asarray(s, float) for s in o["spkt"]] if o["spkt"].dtype == object else None
    if o["channels"] is not None:
        o["spkt"] = o["channels"][0]
    o["spkt"] = np.asarray(o["spkt"], float)
    return o


def fixation_mask(eye, dt, radius=1.5):
    """Frames kept: gaze within 1.5 deg, minus 100 ms before a break to 500 ms after recovery, and
    only fixations longer than 1 s (paper, Data analyses, paragraph 1)."""
    ok = np.hypot(eye[:, 0], eye[:, 1]) <= radius
    n = len(ok)
    e = np.flatnonzero(np.diff(np.r_[0, ok.astype(int), 0]))
    keep = np.zeros(n, bool)
    for a, b in zip(e[::2], e[1::2]):
        if (b - a) * dt <= 1000:
            continue
        a2 = a if a == 0 else a + int(np.ceil(500 / dt))
        b2 = b if b == n else b - int(np.ceil(100 / dt))
        keep[a2:b2] = True
    return keep


def prepare(o, use_fix=True):
    """Bin a unit's data at 25 ms and lay the velocity field on the model grid (sparse)."""
    dt, of, ac = o["dt"], o["opticflows"], o["aperturecenter"]
    n = len(of)
    nb_ = int(n * dt // BIN)
    tc = (np.arange(nb_) + 0.5) * BIN
    tf = (np.arange(n) + 0.5) * dt
    O = np.stack([np.interp(tc, tf, of[:, k]) for k in range(6)], 1)
    A = np.stack([np.interp(tc, tf, ac[:, k]) for k in range(2)], 1)
    sp = o["spkt"] * 1000
    y = np.histogram(sp - o.get("offset_ms", 0.0), np.arange(nb_ + 1) * BIN)[0].astype(np.float32)
    kf = fixation_mask(o["eyeloc"], dt) if use_fix else np.ones(n, bool)
    keep = np.interp(tc, tf, kf.astype(float)) > 0.999
    ptr, idx, spd, th = field(O, A, float(np.max(o["aperturediameter"])))
    ls = np.log1p(spd)
    top = np.percentile(ls, 99)
    return dict(cell=o["cell"], y=y, keep=keep, ptr=ptr, idx=idx, ls=(ls / top).astype(np.float32), th=th,
                top=float(top), flow=O, T=nb_, diam=float(np.max(o["aperturediameter"])),
                spd_q=np.percentile(spd, [5, 50, 95]))


def field(O, A, diam):
    """Speed and direction at the grid points inside the aperture, one row per time bin (CSR)."""
    X = GX[None] - A[:, :1]
    Y = GY[None] - A[:, 1:]
    M = X**2 + Y**2 <= (diam / 2) ** 2
    o = [O[:, k:k + 1] for k in range(6)]
    vx = o[0] + X * o[2] - Y * o[3] + X * o[4] + Y * o[5]
    vy = o[1] + Y * o[2] + X * o[3] - Y * o[4] + X * o[5]
    ptr = np.r_[0, np.cumsum(M.sum(1))].astype(np.int64)
    idx = np.nonzero(M)[1].astype(np.int32)
    vx, vy = vx[M], vy[M]
    return ptr, idx, np.hypot(vx, vy).astype(np.float32), np.arctan2(vy, vx).astype(np.float32)


# ---------------------------------------------------------------- subunits
NTAB = 2048  # speed and direction are looked up in tables of this many steps (0.18 deg; 0.05% of range)


def speed_table(c):
    """Speed tuning on the table: tents at (j+1)/NSP, zero at zero speed, flat above the last."""
    return np.interp(np.arange(NTAB) / (NTAB - 1), np.arange(NSP + 1) / NSP, np.r_[0.0, c]).astype(np.float32)


def direction_table(b, tp):
    """exp[b cos(theta - theta_p)] of Eq. 6, divided by its peak."""
    return np.exp(b * (np.cos(np.arange(NTAB) * 2 * np.pi / NTAB - tp) - 1)).astype(np.float32)


@nb.njit(fastmath=True, cache=False)
def _design(ptr, idx, si, di, st, dt, k):
    T = len(ptr) - 1
    L = len(k)
    out = np.zeros((NX, T + L), np.float32)
    for t in range(T):
        for q in range(ptr[t], ptr[t + 1]):
            v = st[si[q]] * dt[di[q]]
            o = out[idx[q], t:t + L]
            for l in range(L):
                o[l] += v * k[l]
    return out[:, :T]


@nb.njit(fastmath=True, cache=False)
def _pooled(ptr, idx, si, di, st, dt, w):
    T = len(ptr) - 1
    out = np.zeros(T, np.float32)
    for t in range(T):
        s = np.float32(0)
        for q in range(ptr[t], ptr[t + 1]):
            s += w[idx[q]] * st[si[q]] * dt[di[q]]
        out[t] = s
    return out


@nb.njit(fastmath=True, cache=False)
def _bybin(ptr, idx, ai, bi, bt, w, n, circ):
    """T x n: weights times table bt[bi], spread linearly on n tents of the variable indexed by ai."""
    T = len(ptr) - 1
    out = np.zeros((T, n + 1), np.float32)
    sc = np.float32(n / NTAB) if circ else np.float32(n / (NTAB - 1))
    for t in range(T):
        for q in range(ptr[t], ptr[t + 1]):
            v = w[idx[q]]
            if v != 0:
                v *= bt[bi[q]]
                u = ai[q] * sc
                j = min(int(u), n - 1)
                f = u - j
                out[t, j] += v * (1 - f)
                out[t, j + 1] += v * f
    return out


@nb.njit(fastmath=True, cache=False)
def _tfilt(S, k):
    p, T = S.shape
    L = len(k)
    out = np.zeros((p, T + L), np.float32)
    for j in range(p):
        for t in range(T):
            v = S[j, t]
            o = out[j, t:t + L]
            for l in range(L):
                o[l] += v * k[l]
    return out[:, :T]


def tfilt(S, k):
    """Causal temporal filter of each column of S by k."""
    return _tfilt(np.ascontiguousarray(S.T), k).T


def lagged(s, L):
    X = np.zeros((len(s), L), np.float32)
    for l in range(L):
        X[l:, l] = s[:len(s) - l]
    return X


# ---------------------------------------------------------------- penalised Poisson regression
def softplus(g):
    return np.logaddexp(0, g)


def negll(g, y):
    r = np.maximum(softplus(g), 1e-9)
    return float((r - y * np.log(r)).sum())


def _deriv(g, y):
    s = 1 / (1 + np.exp(-g))
    r = np.maximum(softplus(g), 1e-9)
    s1 = s * (1 - s)
    return s - y * s / r, np.maximum(s1 - y * (s1 / r - (s / r) ** 2), 1e-7)


@nb.njit(fastmath=True, cache=False)
def _cd(H, grad, w, l1, sign, nit):
    """Coordinate descent on 1/2 d'Hd + grad'd + l1|w+d|, w+d >= 0 (sign 1), <= 0 (-1) or free (0)."""
    p = len(w)
    v = w.copy()
    q = grad.copy()
    for it in range(nit):
        mx = 0.0
        for j in range(p):
            h = H[j, j]
            if h <= 0:
                continue
            z = v[j] - q[j] / h
            th = l1[j] / h
            if sign[j] > 0:
                z = max(z - th, 0.0)
            elif sign[j] < 0:
                z = min(z + th, 0.0)
            elif z > th:
                z -= th
            elif z < -th:
                z += th
            else:
                z = 0.0
            d = z - v[j]
            if d != 0:
                v[j] = z
                for i in range(p):
                    q[i] += H[i, j] * d
                mx = max(mx, abs(d) * np.sqrt(h))
        if mx < 1e-3:
            break
    return v


def fit_glm(X, y, w, b0, P=None, l1=None, sign=None, off=None, nit=8, tol=0.05):
    """Minimise -LL + 1/2 w'Pw + l1|w| with sign bounds by proximal Newton on a working set.
    g = off + Xw + b0. Returns w, b0, penalised objective."""
    p = X.shape[1]
    w = np.asarray(w, float).copy()
    P = np.zeros((p, p)) if P is None else P
    l1 = np.zeros(p) if l1 is None else l1
    sign = np.zeros(p) if sign is None else sign
    off = np.zeros(len(y)) if off is None else off
    g = off + X @ w.astype(np.float32) + b0
    f = negll(g, y) + 0.5 * w @ P @ w + l1 @ np.abs(w)
    for _ in range(nit):
        d1, d2 = _deriv(g, y)
        gr = X.T @ d1.astype(np.float32) + P @ w
        A = (w != 0) | ((sign >= 0) & (gr < -l1)) | ((sign <= 0) & (gr > l1))
        A = np.flatnonzero(A)
        XA = X[:, A] if len(A) < p else X
        sw = np.sqrt(d2).astype(np.float32)[:, None]
        Z = np.concatenate([XA * sw, sw], 1)
        H = (Z.T @ Z).astype(float)
        H[:-1, :-1] += P[np.ix_(A, A)]
        H[np.diag_indices(len(H))] *= 1 + 1e-5
        v = _cd(H, np.r_[gr[A], d1.sum()], np.r_[w[A], b0], np.r_[l1[A], 0.0], np.r_[sign[A], 0.0], 200)
        dw, db = v[:-1] - w[A], v[-1] - b0
        dg = XA @ dw.astype(np.float32) + db
        s, done = 1.0, True
        for _ in range(12):
            wn = w.copy()
            wn[A] += s * dw
            gn = g + s * dg
            fn = negll(gn, y) + 0.5 * wn @ P @ wn + l1 @ np.abs(wn)
            if fn < f:
                done = f - fn < tol
                w, b0, g, f = wn, b0 + s * db, gn, fn
                break
            s /= 2
        if done:
            break
    return w, b0, f


def _curv(n, zero_start=False, circular=False, zero_ends=False):
    """D'D of the second difference; with zero_start a zero sits before the first point; with
    zero_ends the function is zero outside its range (two zeros on each side)."""
    if zero_ends:
        D = np.zeros((n + 2, n + 4))
        for i in range(n + 2):
            D[i, i:i + 3] = 1, -2, 1
        D = D[:, 2:-2]
        return D.T @ D
    if circular:
        D = -2 * np.eye(n) + np.roll(np.eye(n), 1, 1) + np.roll(np.eye(n), -1, 1)
        return D.T @ D
    m = n + int(zero_start)
    D = np.zeros((m - 2, m))
    for i in range(m - 2):
        D[i, i:i + 3] = 1, -2, 1
    if zero_start:
        D = D[:, 1:]
    return D.T @ D


def _lap():
    """Sum of squared slopes to the four neighbours, as a quadratic form on the 225 weights."""
    L = np.zeros((NX, NX))
    for i in range(NG):
        for j in range(NG):
            a = i * NG + j
            for b in ([a + 1] if j < NG - 1 else []) + ([a + NG] if i < NG - 1 else []):
                L[a, a] += 1; L[b, b] += 1; L[a, b] -= 1; L[b, a] -= 1
    return 2 * L


LAP = _lap()
CURV_SPEED = 2 * _curv(NSP, True)


# ---------------------------------------------------------------- the model
class Comp:
    """One component: kind E, S (DS-Sup) or N (NS-Sup). Weights w, kernel k, speed c, b, tp."""
    def __init__(self, kind, tp, L, smooth=100.0, sign=None):
        self.kind, self.tp, self.b = kind, tp, (0.0 if kind == "N" else 1.0)
        self.k = np.zeros(L, np.float32)
        self.k[2:7] = 1.0  # unity over 50 to 150 ms
        self.c = (np.arange(1, NSP + 1) / NSP).astype(np.float32)  # linear on the log scale
        self.w = np.zeros(NX)
        self.smooth, self.sparse = smooth, None
        self.sign = (1 if kind == "E" else -1) if sign is None else sign

    def copy(self):
        o = object.__new__(Comp)
        o.__dict__.update({k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in self.__dict__.items()})
        return o


class Fitter:
    def __init__(self, d, train, L=NLAG, pen=PEN, sparse_grid=None, smooth_grid=SMOOTH, res=None, maxit=MAXIT, pos_speed=False):
        self.d, self.L, self.pen, self.maxit, self.pos_speed = d, L, pen, maxit, pos_speed
        si = (np.minimum(d["ls"], 1) * (NTAB - 1) + 0.5).astype(np.int32)
        di = np.round(d["th"] / (2 * np.pi) * NTAB).astype(np.int32) % NTAB
        self.a = (d["ptr"], d["idx"], si, di)
        self.spd = np.expm1(d["ls"] * d["top"]).astype(np.float32)
        self.tr = np.flatnonzero(train)
        self.res = res
        self.y = d["y"].astype(float)
        self.CK = 2 * _curv(L, zero_ends=True)
        self.sparse_grid, self.smooth_grid = sparse_grid, smooth_grid

    def tables(self, c):
        """Speed and direction tables of a component; `dcurve`, if set, replaces Eq. 6 by direction tents."""
        if getattr(c, "dcurve", None) is not None:
            n = len(c.dcurve)
            dt = np.interp(np.arange(NTAB) * n / NTAB, np.arange(n + 1), np.r_[c.dcurve, c.dcurve[0]])
        else:
            dt = direction_table(c.b, c.tp)
        return speed_table(c.c), dt.astype(np.float32)

    def arrays(self, c):
        """Table indices of a component. For Eq. 4 (c.proj) the speed index is that of the velocity
        projected on theta_p, on the same log scale: 'signed' spreads the ten tents over negative and
        positive projections, 'rect' gives negative projections no output (assumption, the paper does
        not describe f of Eq. 4)."""
        pr = getattr(c, "proj", None)
        if pr is None:
            return self.a
        u = self.spd * np.cos(self.d["th"] - np.float32(c.tp))
        x = np.minimum(np.log1p(np.abs(u)) / np.float32(self.d["top"]), 1)
        x = (np.where(u < 0, -x, x) + 1) / 2 if pr == "signed" else np.where(u < 0, 0, x)
        return self.a[0], self.a[1], (x * (NTAB - 1) + 0.5).astype(np.int32), self.a[3]

    def design(self, c, rows=None):
        """Subunit output of Eq. 3 filtered by the component's kernel: rows x 225."""
        X = _design(*self.arrays(c), *self.tables(c), c.k)
        return (X if rows is None else X[:, rows]).T

    def pool(self, c):
        return _pooled(*self.arrays(c), *self.tables(c), c.w.astype(np.float32))

    def sig(self, c):
        return tfilt(self.pool(c)[:, None], c.k)[:, 0].astype(float)

    def speed_design(self, c):
        p, i, si, di = self.arrays(c)
        return _bybin(p, i, si, di, self.tables(c)[1], c.w.astype(np.float32), NSP, False)[:, 1:]

    def direction_design(self, c, nd):
        p, i, si, di = self.arrays(c)
        D = _bybin(p, i, di, si, self.tables(c)[0], c.w.astype(np.float32), nd, True)
        D[:, 0] += D[:, nd]
        return D[:, :nd]

    def gen(self, m):
        return sum(self.sig(c) for c in m["comps"]) + m["b0"]

    def rate(self, m):
        return softplus(self.gen(m))

    def ll(self, m, rows):
        return -negll(self.gen(m)[rows], self.y[rows])

    def penalty(self, c):
        """Penalties are applied at the component's natural scale: weights times column scale."""
        return self.pen["sparse"] if c.sparse is None else c.sparse

    def _spatial(self, m, which, rows, nit=8, Xs=None):
        """Joint fit of the spatial weights of components `which`, the others held fixed."""
        cs = m["comps"]
        Xs = [self.design(cs[i], rows) for i in which] if Xs is None else Xs
        sc = [float(X.std(0).max()) + 1e-9 for X in Xs]
        X = np.concatenate([x / np.float32(s) for x, s in zip(Xs, sc)], 1) if len(Xs) > 1 else Xs[0] / np.float32(sc[0])
        off = np.zeros(len(rows))
        for j, c in enumerate(cs):
            if j not in which:
                off += self.sig(c)[rows]
        p = NX * len(which)
        P = np.zeros((p, p))
        l1, sg, w0 = np.zeros(p), np.zeros(p), np.zeros(p)
        for q, i in enumerate(which):
            sl = slice(q * NX, (q + 1) * NX)
            P[sl, sl] = cs[i].smooth * LAP
            l1[sl] = self.penalty(cs[i])
            sg[sl] = cs[i].sign
            w0[sl] = cs[i].w * sc[q]
        w, b0, f = fit_glm(X, self.y[rows], w0, m["b0"], P, l1, sg, off, nit)
        out = [w[q * NX:(q + 1) * NX] / sc[q] for q in range(len(which))]
        return out, b0, f

    def spatial(self, m, which=None):
        which = list(range(len(m["comps"]))) if which is None else which
        ws, m["b0"], f = self._spatial(m, which, self.tr)
        for w, i in zip(ws, which):
            m["comps"][i].w = w

    def normalise(self, c):
        """Kernel and speed tuning to unit peak, the scale carried by the weights."""
        a = np.abs(c.k).max()
        e = np.abs(c.c).max()
        if a > 0 and e > 0:
            if c.k[np.abs(c.k).argmax()] < 0 and c.c[np.abs(c.c).argmax()] < 0:
                a, e = -a, -e
            c.k = (c.k / a).astype(np.float32)
            c.c = (c.c / e).astype(np.float32)
            c.w = c.w * a * e

    def _linear(self, m, Xs, get, CP, lam, sign=0):
        """Joint fit of all components' kernels, or speed tunings, given their pooled designs."""
        live = [i for i, c in enumerate(m["comps"]) if np.any(c.w)]
        if not live:
            return
        n = Xs[0].shape[1]
        X = np.concatenate([Xs[i][self.tr] for i in live], 1)
        sc = [float(Xs[i][self.tr].std(0).max()) + 1e-9 for i in live]
        P = np.zeros((n * len(live),) * 2)
        w0 = np.zeros(n * len(live))
        for q, i in enumerate(live):
            sl = slice(q * n, (q + 1) * n)
            X[:, sl] /= sc[q]
            P[sl, sl] = lam * CP
            w0[sl] = get(m["comps"][i]) * sc[q]
        w, m["b0"], _ = fit_glm(X, self.y[self.tr], w0, m["b0"], P, sign=np.full(len(w0), sign))
        return [(i, (w[q * n:(q + 1) * n] / sc[q]).astype(np.float32)) for q, i in enumerate(live)]

    def kernel(self, m):
        Xs = [lagged(self.pool(c), self.L) for c in m["comps"]]
        for i, k in self._linear(m, Xs, lambda c: c.k, self.CK, self.pen["kernel"]) or []:
            m["comps"][i].k = k
            self.normalise(m["comps"][i])

    def speed(self, m):
        Xs = [tfilt(self.speed_design(c), c.k) for c in m["comps"]]
        for i, k in self._linear(m, Xs, lambda c: c.c, CURV_SPEED, self.pen["speed"], int(self.pos_speed)) or []:
            m["comps"][i].c = k
            self.normalise(m["comps"][i])

    def direction(self, m, nd=36):
        """b and theta_p of each direction-tuned component, by Newton-like search on a direction table."""
        from scipy.optimize import minimize, minimize_scalar
        ang = np.arange(nd) * 2 * np.pi / nd
        y = self.y[self.tr]
        for i, c in enumerate(m["comps"]):
            if getattr(c, "proj", None) and np.any(c.w):
                def h(tp, c=c):
                    q = c.copy()
                    q.tp = tp
                    return negll(self.sig(q)[self.tr] + m["b0"], y)
                r = minimize_scalar(h, bounds=(c.tp - 0.5, c.tp + 0.5), method="bounded",
                                    options=dict(maxiter=10, xatol=0.01))
                if r.fun < h(c.tp):
                    c.tp = float(r.x) % (2 * np.pi)
                continue
            if c.kind == "N" or not np.any(c.w) or getattr(c, "dcurve", None) is not None:
                continue
            D = tfilt(self.direction_design(c, nd), c.k)[self.tr].astype(float)
            off = sum((self.sig(o)[self.tr] for j, o in enumerate(m["comps"]) if j != i), np.zeros(len(y)))

            def fg(p):
                u = ang - p[1]
                e = np.exp(p[0] * (np.cos(u) - 1))
                a = np.exp(p[3])
                s = D @ e
                g = off + a * s + p[2]
                d1 = _deriv(g, y)[0]
                gr = np.array([a * (d1 @ (D @ (e * (np.cos(u) - 1)))), a * (d1 @ (D @ (e * p[0] * np.sin(u)))),
                               d1.sum(), a * (d1 @ s)])
                return negll(g, y), gr
            r = minimize(fg, [c.b, c.tp, m["b0"], 0.0], jac=True, method="L-BFGS-B",
                         bounds=[(0.05, 8), (None, None), (None, None), (-3, 3)], options=dict(maxiter=25))
            c.b, c.tp, m["b0"] = float(r.x[0]), float(r.x[1]) % (2 * np.pi), float(r.x[2])
            c.w = c.w * np.exp(r.x[3])

    def choose_smooth(self, m, i):
        """Smoothness (and sparseness, reading O3 b) of component i on the reserved 20% of segments."""
        c = m["comps"][i]
        a, b = self.tr[~self.res[self.tr]], self.tr[self.res[self.tr]]
        X = self.design(c)
        Xa, Xb = X[a], X[b]
        off = sum((self.sig(o) for j, o in enumerate(m["comps"]) if j != i), np.zeros(self.d["T"]))
        best = (np.inf, c.smooth, None)
        for sp in (self.sparse_grid or [None]):
            for sm in self.smooth_grid:
                c2 = c.copy()
                c2.smooth, c2.sparse = sm, sp
                mm = dict(comps=[c2 if j == i else o for j, o in enumerate(m["comps"])], b0=m["b0"])
                ws, b0, _ = self._spatial(mm, [i], a, nit=5, Xs=[Xa])
                v = negll(off[b] + Xb @ ws[0].astype(np.float32) + b0, self.y[b])
                if v < best[0]:
                    best = (v, sm, sp)
        c.smooth, c.sparse = best[1], best[2]

    def objective(self, m):
        f = negll(self.gen(m)[self.tr], self.y[self.tr])
        return f

    def refine(self, m):
        f = self.objective(m)
        for it in range(self.maxit):
            self.direction(m)
            self.kernel(m)
            self.speed(m)
            self.spatial(m)
            fn = self.objective(m)
            if f - fn < TOL:
                break
            f = fn
        m["rounds"] = it + 1
        m["converged"] = bool(it + 1 < self.maxit)
        return m

    def excitation(self, sign=1, proj=None):
        """Excitation only (MO model): best of 8 directions, then alternation."""
        ybar = max(self.y[self.tr].mean(), 1e-4)
        best = None
        for j in range(8):
            m = dict(comps=[Comp("E", j * np.pi / 4, self.L, sign=sign)], b0=float(np.log(np.expm1(ybar))))
            if proj:
                m["comps"][0].proj, m["comps"][0].b = proj, 0.0
            ws, b0, f = self._spatial(m, [0], self.tr, nit=4)
            if best is None or f < best[0]:
                m["comps"][0].w, m["b0"] = ws[0], b0
                best = (f, m)
        m = best[1]
        self.kernel(m)
        self.choose_smooth(m, 0)
        self.spatial(m)
        return self.refine(m)

    def add(self, m0, kind):
        """Add DS-Sup (direction that most improves the model) or NS-Sup, then refine everything."""
        best = None
        for j in range(8 if kind == "S" else 1):
            m = dict(comps=[c.copy() for c in m0["comps"]] + [Comp(kind, j * np.pi / 4, self.L)], b0=m0["b0"])
            i = len(m["comps"]) - 1
            ws, b0, f = self._spatial(m, [i], self.tr, nit=4)
            if best is None or f < best[0]:
                m["comps"][i].w, m["b0"] = ws[0], b0
                best = (f, m)
        m = best[1]
        self.choose_smooth(m, i)
        self.spatial(m, [i])
        return self.refine(m)


def split(d, seed, frac=0.2):
    """10-s segments at random: 80% to fit, 20% to test; and 20% of the fitting segments reserved."""
    rng = np.random.default_rng([seed, d["cell"]])
    seg = (np.arange(d["T"]) * BIN // 10000).astype(int)
    n = seg.max() + 1
    p = rng.permutation(n)
    nt = int(round(frac * n))
    test = np.isin(seg, p[:nt])
    rest = p[nt:]
    res = np.isin(seg, rng.permutation(rest)[:int(round(0.2 * len(rest)))])
    return d["keep"] & ~test, d["keep"] & test, res


def llx(F, m, rows, null_rate):
    """Gain over the null model that predicts the mean rate, bits per spike (O1 a)."""
    y = F.y[rows]
    n0 = null_rate - y * np.log(null_rate)
    return (n0.sum() - negll(F.gen(m)[rows], y)) / max(y.sum(), 1) / np.log(2)


def refit_direction(F, m0, nd=12, alternate=0):
    """Direction tuning of every component refitted with nd circular tents, values >= 0 (paper, Measurement
    of the properties of suppressive components). The other parts are held fixed, or, with alternate > 0,
    refined for that many rounds in turn. Returns circular variance (Eq. 9) per component."""
    m = dict(comps=[c.copy() for c in m0["comps"]], b0=m0["b0"])
    ang = np.arange(nd) * 2 * np.pi / nd
    for c in m["comps"]:
        c.dcurve = np.ones(nd) if c.kind == "N" else np.exp(c.b * (np.cos(ang - c.tp) - 1))
    for it in range(1 + alternate):
        X = np.concatenate([tfilt(F.direction_design(c, nd), c.k)[F.tr] for c in m["comps"]], 1)
        w, m["b0"], _ = fit_glm(X, F.y[F.tr], np.concatenate([c.dcurve for c in m["comps"]]), m["b0"],
                                sign=np.ones(X.shape[1]), nit=15)
        for q, c in enumerate(m["comps"]):
            v = w[q * nd:(q + 1) * nd]
            if v.max() > 0:
                c.w, c.dcurve = c.w * v.max(), v / v.max()
        if it < alternate:
            F.kernel(m)
            F.speed(m)
            F.spatial(m)
    return [float(1 - np.abs((c.dcurve * np.exp(1j * ang)).sum()) / c.dcurve.sum()) if c.dcurve.sum() > 0 else np.nan
            for c in m["comps"]]


def flow_correlations(F, m, test, nshift=200):
    """Correlation of the six flow components with the measured response and the MO, ES, EN prediction, for
    three lags (claims, fig7a-flow-correlations), on the cross-validation bins ('test') and on all bins that
    pass the fixation rule ('all'). For the measured response on all bins, also two p-values per component:
    'pearson' takes the bins as independent, 'shift' compares |r| with that of the response shifted in a
    circle by nshift equally spaced times of at least 20 s, which keeps the slow structure of both."""
    O = F.d["flow"]
    kE = m["ESN"]["comps"][0].k
    lag = int(np.argmax(np.abs(kE)))
    sig = dict(peak=np.concatenate([np.zeros((lag, 6)), O[:len(O) - lag]]),
               kernel=tfilt(O.astype(np.float32), kE), zero=O)
    R = [F.y] + [F.rate(m[k]) for k in ("E", "ESN", "ES", "EN")]
    out = {}
    unit = lambda v: (v - v.mean(0)) / (np.linalg.norm(v - v.mean(0), axis=0) + 1e-12)
    for data, rows in (("test", test), ("all", np.flatnonzero(F.d["keep"]))):
        r = np.stack([unit(x[rows]) for x in R])
        for nme, S in sig.items():
            Z = unit(S[rows])
            out[data, nme] = r @ Z
            if data == "all":
                c = out[data, nme][0]
                t = c * np.sqrt((len(rows) - 2) / (1 - c**2))
                sh = np.linspace(800, len(O) - 800, nshift).astype(int)
                n0 = np.abs(np.stack([unit(np.roll(F.y, h)[rows]) @ Z for h in sh]))
                out["p", nme] = dict(pearson=2 * norm.sf(np.abs(t)), shift=(1 + (n0 >= np.abs(c)).sum(0)) / (1 + nshift))
    return out


def fit_unit(d, seed, L=NLAG, sparse_grid=None, free=False, eq4=(), tents=False, pen=PEN, maxit=MAXIT, pos_speed=False):
    """The four models of one unit on one split, with what the claims need from the data: LLx of each
    model, circular variances after the direction refit, and flow correlations."""
    tr, te, res = split(d, seed)
    F = Fitter(d, tr, L, pen, sparse_grid, res=res, maxit=maxit, pos_speed=pos_speed)
    m = {"E": F.excitation()}
    m["ES"] = F.add(m["E"], "S")
    m["EN"] = F.add(m["E"], "N")
    m["ESN"] = F.add(m["ES"], "N")
    if free:
        m["free"] = F.excitation(sign=0)
    for p in eq4:
        m["eq4" + p] = F.excitation(proj=p)
    te = np.flatnonzero(te)
    nr = max(F.y[tr].mean(), 1e-6)
    out = dict(cell=d["cell"], seed=seed, models=m, llx={k: llx(F, v, te, nr) for k, v in m.items()},
               nspk_test=float(F.y[te].sum()), ntrain=int(tr.sum()), ntest=len(te))
    if tents:
        out["cv"] = {("fixed", 12): refit_direction(F, m["ESN"], 12),
                     ("alternated", 12): refit_direction(F, m["ESN"], 12, 3)}
        if tents == "all":
            for nd in (8, 16):
                out["cv"][("fixed", nd)] = refit_direction(F, m["ESN"], nd)
    out["flow"] = flow_correlations(F, m, te)
    return out


# ---------------------------------------------------------------- the whole data set
# Cell64 to Cell84 are 21 files of five multisite recordings, and the files of a recording are identical;
# spkbinned holds the first channel in all of them. One file of each is used.
ARRAY_FIRST = {64: 7, 71: 1, 72: 5, 77: 5, 82: 3}
UNITS = list(range(1, 64)) + list(ARRAY_FIRST)
# Cell6: spkbinned and the stimulus start 57504 frames into the spike times (shown in the data check).
OFFSET_FRAMES = {6: 57504}
FIT_CLAIM = "suppression-improves-most"  # the claim whose seed the shared fits take


def unit_data(i, use_fix=True):
    o = load_raw(i)
    if i in OFFSET_FRAMES:
        o["offset_ms"] = OFFSET_FRAMES[i] * o["dt"]
    return prepare(o, use_fix)


def unit_job(a):
    """All fits of one unit: a = (unit, configs), configs = {name: keyword arguments of fit_unit, with
    'k' added to the seed and use_fix for the fixation rule}. The data are streamed once."""
    i, configs = a
    D, out = {}, {}
    for name, kw in configs.items():
        kw = dict(kw)
        uf = kw.pop("use_fix", True)
        if uf not in D:
            D[uf] = unit_data(i, uf)
        d = D[uf]
        r = fit_unit(d, seed_of(FIT_CLAIM, kw.pop("k", 0)), **kw)
        r.update(top=d["top"], sd=d["flow"].std(0), diam=d["diam"], T=d["T"], kept=float(d["keep"].mean()))
        out[name] = r
    return i, out


def run_units(configs, units=UNITS, procs=4):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(procs) as ex:
        R = dict(ex.map(unit_job, [(i, configs) for i in units]))
    return {n: [R[i][n] for i in units] for n in configs}
