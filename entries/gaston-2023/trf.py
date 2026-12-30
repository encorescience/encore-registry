"""Boosting of temporal response functions, and mass-univariate tests with TFCE, fast enough for a notebook.

The algorithm is `boost` of Eelbrain 0.34 (eelbrain/_trf/_boosting.py, commit
dc8b464d9a649abfc649860fd46dfdc31e35ef0e), the software and version the Methods name. Parameters are those of the
claims file ("TRF"): lags -100 to 1000 ms (end excluded) at 100 Hz, 50 ms Hamming basis, y and x centred and divided by
the mean absolute value, step (delta) 0.005, selective stopping after the first increase of the validation error, one
test partition and one validation partition at a time.

Two solvers follow the same steps and differ in the error they minimise:

- `boost_l1`, the l1 error of the paper. The change of the error with each possible step is kept up to date from the
  samples whose residual changes sign, where Eelbrain computes it again over all samples. The second-order part of the
  change is estimated from the density of the residual at 0 to rank the steps, and the `N_EXACT` best steps are then
  compared by their exact error, so the chosen step can differ from Eelbrain's only between near ties.
- `boost_l2`, the squared error, from the covariance matrices of the predictors and the response. It is some hundred times
  faster and is a substitution for the paper's l1 error (a deviation).

`reference_boost` is a plain transcription of Eelbrain's loop, to check both.
"""
import numpy as np
from numba import njit, prange
from scipy.signal import get_window

LAG0, LAG1 = -10, 100  # samples at 100 Hz: -100 to 1000 ms, end excluded (Methods, mTRF analysis)
N_LAGS = LAG1 - LAG0
DELTA = 0.005          # default of Eelbrain 0.34 and of TRF-Tools (claims file, TRF)
N_EXACT = 6            # candidates compared by exact error in boost_l1 (numerical choice)
PAD = N_LAGS + 10      # samples between segments, longer than the longest lag


class Design:
    """Predictors on a time axis where each continuous segment is followed by a gap, so that a lag never reaches from
    one segment into the next. As in Eelbrain, samples outside a segment hold the value of an absent stimulus (0 before
    centring)."""

    def __init__(self, xs, n_parts):
        """xs: list (segments) of arrays (n_predictors, n_times). Partitions are contiguous parts of equal length."""
        w = get_window("hamming", 5, False)
        w /= w.sum()
        xs = [np.array([np.convolve(row, w, "same") for row in x]) for x in xs]
        full = np.concatenate(xs, 1)
        self.mean = full.mean(1)
        self.scale = np.abs(full - self.mean[:, None]).mean(1)
        self.scale[self.scale == 0] = 1
        self.pads = -self.mean / self.scale
        starts, n = [], PAD
        for x in xs:
            starts.append(n)
            n += x.shape[1] + PAD
        self.n = n
        self.x = np.repeat(self.pads[:, None], n, 1).astype(np.float32)
        self.segments = [(s, s + x.shape[1]) for s, x in zip(starts, xs)]
        for (a, b), x in zip(self.segments, xs):
            self.x[:, a:b] = (x - self.mean[:, None]) / self.scale[:, None]
        # partitions: contiguous parts of equal length of the data laid end to end
        lengths = [b - a for a, b in self.segments]
        edges = np.round(np.linspace(0, sum(lengths), n_parts + 1)).astype(int)
        self.parts = []
        for lo, hi in zip(edges[:-1], edges[1:]):
            rng, off = [], 0
            for (a, b), L in zip(self.segments, lengths):
                i, j = max(lo - off, 0), min(hi - off, L)
                if j > i:
                    rng.append((a + i, a + j))
                off += L
            self.parts.append(rng)
        self.n_parts = n_parts

    def place(self, K, xs):
        """Responses K @ x (sources x times) of each segment on the padded axis, centred and divided by the mean
        absolute value; made in blocks of sources, to hold them once in memory. Also returns the divisor."""
        out = np.zeros((len(K), self.n), np.float32)
        scale = np.empty(len(K))
        for i in range(0, len(K), 256):
            ys = [K[i:i + 256] @ x for x in xs]
            n = sum(y.shape[1] for y in ys)
            m = (sum(y.sum(1, dtype=np.float64) for y in ys) / n)[:, None]
            s = sum(np.abs(y - m).sum(1) for y in ys) / n
            for (a, b), y in zip(self.segments, ys):
                out[i:i + 256, a:b] = (y - m) / s[:, None]
            scale[i:i + 256] = s
        return out, scale

    def lagged(self, part, rows):
        """(n_times, n_rows * n_lags) for the samples of a partition."""
        idx = np.concatenate([np.arange(a, b) for a, b in self.parts[part]])
        out = np.empty((len(idx), len(rows) * N_LAGS), np.float32)
        for k, r in enumerate(rows):
            for j in range(N_LAGS):
                out[:, k * N_LAGS + j] = self.x[r, idx - (LAG0 + j)]
        return idx, out


def splits(n_parts):
    """(test, validate, train parts), each partition the test once, and each other one the validation once."""
    return [(t, v, [p for p in range(n_parts) if p not in (t, v)])
            for t in range(n_parts) for v in range(n_parts) if v != t]


@njit(fastmath=True, cache=False)
def _l2(G, Gv, c, cv, ev0, n_x, n_l, delta, h):
    n = n_x * n_l
    g, gv = c.copy(), cv.copy()
    active = np.ones(n_x, np.bool_)
    h[:] = 0
    ev, prev_ev = ev0, np.inf
    best = np.inf
    improved = False
    last_j, last_d = -1, 0.0
    n_active = n_x
    d2 = delta * delta
    for it in range(100000):
        if ev < best:
            best = ev
            improved = it > 0
        elif it >= 2 and ev > prev_ev:
            j, d = last_j, last_d
            h[j] -= d
            ev = prev_ev
            row, rowv, fd = G[j], Gv[j], np.float32(d)
            for i in range(n):
                g[i] += fd * row[i]
                gv[i] += fd * rowv[i]
            active[j // n_l] = False
            n_active -= 1
            last_j, last_d = -1, 0.0
            if n_active == 0:
                break
        bj, bv = -1, np.inf
        for p in range(n_x):
            if active[p]:
                m, mj = np.float32(-1.0), 0
                # the diagonal is close to constant within a predictor, so the largest |g| gives the step
                for i in range(p * n_l, (p + 1) * n_l):
                    a = abs(g[i])
                    if a > m:
                        m, mj = a, i
                val = -2 * delta * m + d2 * G[mj, mj]
                if val < bv:
                    bv, bj = val, mj
        if bv > 0:
            break
        d = delta if g[bj] > 0 else -delta
        if bj == last_j and d == -last_d:
            break
        prev_ev = ev
        ev += -2 * d * gv[bj] + d2 * Gv[bj, bj]
        h[bj] += d
        row, rowv, fd = G[bj], Gv[bj], np.float32(d)
        for i in range(n):
            g[i] -= fd * row[i]
            gv[i] -= fd * rowv[i]
        last_j, last_d = bj, d
    return improved


@njit(parallel=True, fastmath=True)
def _l2_all(G, Gv, C, Cv, Ev, n_x, n_l, delta, H, ok):
    for s in prange(C.shape[0]):
        ok[s] = _l2(G, Gv, C[s], Cv[s], Ev[s], n_x, n_l, delta, H[s])


@njit(fastmath=True)
def _abs_sum(r, a, b):
    s = np.float32(0)
    for i in range(a, b):
        s += abs(r[i])
    return s


@njit(fastmath=True)
def _exact_change(r, x, train, lag, d):
    out = 0.0
    for k in range(train.shape[0]):
        a, b = train[k]
        s = np.float32(0)
        rr, xx = r[a:b], x[a - lag:b - lag]
        for i in range(rr.shape[0]):
            s += abs(rr[i] - d * xx[i]) - abs(rr[i])
        out += s
    return out


@njit(fastmath=True)
def _step(r, x, xr, train, val, lag, d, g, n_x, n_l, lag0):
    """Add d * x[t - lag] to the prediction; update the residual and the sign correlations. Returns the change of the
    validation error."""
    T = xr.shape[1]
    xx = x
    for k in range(train.shape[0]):
        a, b = train[k]
        for i0 in range(a, b, 64):
            i1 = min(i0 + 64, b)
            rb, xb = r[i0:i1], xx[i0 - lag:i1 - lag]
            c = np.float32(0)
            for i in range(rb.shape[0]):
                new = rb[i] - d * xb[i]
                c += np.float32(1) if rb[i] * new < 0 else np.float32(0)
            if c > 0:
                for i in range(rb.shape[0]):
                    new = rb[i] - d * xb[i]
                    if rb[i] * new < 0:
                        sg = np.float32(2.0) if new > 0 else np.float32(-2.0)
                        # xr holds the predictors reversed in time: x[p, t - l] = xr[p, T - 1 - t + l]
                        o = T - 1 - (i0 + i) + lag0
                        for p in range(n_x):
                            gp, xp = g[p], xr[p, o:o + n_l]
                            for l in range(n_l):
                                gp[l] += sg * xp[l]
            for i in range(rb.shape[0]):
                rb[i] -= d * xb[i]
    out = 0.0
    for k in range(val.shape[0]):
        a, b = val[k]
        rb, xb = r[a:b], xx[a - lag:b - lag]
        s = np.float32(0)
        for i in range(rb.shape[0]):
            new = rb[i] - d * xb[i]
            s += abs(new) - abs(rb[i])
            rb[i] = new
        out += s
    return out


@njit(fastmath=True)
def _l1(y, x, xr, train, val, g, S, n_l, lag0, delta, n_exact, h):
    n_x = x.shape[0]
    r = y.copy()
    ev = 0.0
    for k in range(val.shape[0]):
        ev += _abs_sum(r, val[k, 0], val[k, 1])
    # density of the residual at 0, for the second-order part of the change
    n_near, n_tot = 0, 0
    for k in range(train.shape[0]):
        for i in range(train[k, 0], train[k, 1]):
            n_near += abs(r[i]) < 0.2
        n_tot += train[k, 1] - train[k, 0]
    p0 = n_near / n_tot / 0.4
    active = np.ones(n_x, np.bool_)
    h[:] = 0
    prev_ev, best = np.inf, np.inf
    improved = False
    lp, ll, ld = -1, -1, np.float32(0)
    n_active = n_x
    n_steps = 0
    cand_v = np.empty(n_exact)
    cand_p = np.empty(n_exact, np.int64)
    cand_l = np.empty(n_exact, np.int64)
    for it in range(100000):
        if ev < best:
            best = ev
            improved = it > 0
        elif it >= 2 and ev > prev_ev:
            _step(r, x[lp], xr, train, val, ll + lag0, -ld, g, n_x, n_l, lag0)
            h[lp, ll] -= ld
            ev = prev_ev
            active[lp] = False
            n_active -= 1
            lp, ll, ld = -1, -1, np.float32(0)
            if n_active == 0:
                break
        cand_v[:] = np.inf
        worst = np.inf
        for p in range(n_x):
            if active[p]:
                pen = 2 * p0 * delta * delta * S[p]
                gp = g[p]
                m = np.float32(0)
                for l in range(n_l):
                    m = max(m, abs(gp[l]))
                if -delta * m + pen >= worst:
                    continue
                for l in range(n_l):
                    v = -delta * abs(gp[l]) + pen
                    if v < worst:
                        k = n_exact - 1
                        while k > 0 and cand_v[k - 1] > v:
                            cand_v[k], cand_p[k], cand_l[k] = cand_v[k - 1], cand_p[k - 1], cand_l[k - 1]
                            k -= 1
                        cand_v[k], cand_p[k], cand_l[k] = v, p, l
                        worst = cand_v[n_exact - 1]
        be, bp, bl, bd = np.inf, -1, -1, np.float32(0)
        for k in range(n_exact):
            if cand_v[k] == np.inf:
                break
            p, l = cand_p[k], cand_l[k]
            d = np.float32(delta if g[p, l] > 0 else -delta)
            v = _exact_change(r, x[p], train, l + lag0, d)
            if v < be:
                be, bp, bl, bd = v, p, l, d
        if be > 0 or bp < 0:
            break
        if bp == lp and bl == ll and bd == -ld:
            break
        prev_ev = ev
        ev += _step(r, x[bp], xr, train, val, bl + lag0, bd, g, n_x, n_l, lag0)
        h[bp, bl] += bd
        lp, ll, ld = bp, bl, bd
        n_steps += 1
    return improved, n_steps


@njit(parallel=True, fastmath=True)
def _l1_all(Y, x, xr, train, val, C, S, n_l, lag0, delta, n_exact, H, ok, steps):
    for s in prange(Y.shape[0]):
        ok[s], steps[s] = _l1(Y[s], x, xr, train, val, C[s], S, n_l, lag0, delta, n_exact, H[s])


def reference_boost(y, x, train, val, delta=DELTA, error="l1"):
    """Eelbrain's loop, written out: every step is judged by its exact error over the training samples."""
    f = np.abs if error == "l1" else np.square
    n_x = len(x)
    tr = np.concatenate([np.arange(a, b) for a, b in train])
    va = np.concatenate([np.arange(a, b) for a, b in val])
    lag = np.arange(LAG0, LAG1)
    Xt = np.stack([x[p][tr[:, None] - lag] for p in range(n_x)])   # (n_x, n_times, n_lags)
    r = y.astype(np.float64).copy()
    h, active = np.zeros((n_x, N_LAGS)), np.ones(n_x, bool)
    hist, step = [], None
    improved, best = False, np.inf
    for it in range(100000):
        e_tr, e_va = f(r[tr]).sum(), f(r[va]).sum()
        hist.append((step, e_va, e_tr))
        if e_va < best:
            best, improved = e_va, it > 0
        elif it >= 2 and e_va > hist[-2][1]:
            (p, l, d), _, _ = hist.pop()
            h[p, l] -= d
            for i in (tr, va):
                r[i] += d * x[p][i - lag[l]]
            active[p] = False
            if not active.any():
                break
        err = np.full((2, n_x, N_LAGS), np.inf)
        for p in np.flatnonzero(active):
            for k, d in enumerate((delta, -delta)):
                err[k, p] = f(r[tr][:, None] - d * Xt[p]).sum(0)
        k, p, l = np.unravel_index(err.argmin(), err.shape)
        d = delta if k == 0 else -delta
        last, _, e_last = hist[-1]
        if err[k, p, l] > e_last or (last and last[:2] == (p, l) and last[2] == -d):
            break
        step = (p, l, d)
        h[p, l] += d
        for i in (tr, va):
            r[i] -= d * x[p][i - lag[l]]
    return h if improved else np.full_like(h, np.nan)


@njit(parallel=True, fastmath=True)
def _evaluate(H, Y, x, ranges, n_l, lag0, out):
    """Sums over the samples of a test partition: |y - q|, |y|, (y - q)^2, y^2, q y, q^2, y, q, for the prediction q."""
    n_t = 0
    for k in range(ranges.shape[0]):
        n_t = max(n_t, ranges[k, 1] - ranges[k, 0])
    for s in prange(H.shape[0]):
        q = np.empty(n_t, np.float32)
        for k in range(ranges.shape[0]):
            a, b = ranges[k]
            n = b - a
            q[:] = 0
            for c in range(H.shape[1]):
                w = H[s, c]
                if w != 0:
                    lag = c % n_l + lag0
                    xx = x[c // n_l, a - lag:b - lag]
                    for i in range(n):
                        q[i] += w * xx[i]
            y = Y[s, a:b]
            s0 = s1 = s2 = s3 = s4 = s5 = s6 = s7 = np.float32(0)
            for i in range(n):
                e = y[i] - q[i]
                s0 += abs(e)
                s1 += abs(y[i])
                s2 += e * e
                s3 += y[i] * y[i]
                s4 += q[i] * y[i]
                s5 += q[i] * q[i]
                s6 += y[i]
                s7 += q[i]
            for j, v in enumerate((s0, s1, s2, s3, s4, s5, s6, s7)):
                out[s, j] += v


class Fit:
    """Cross-validated models of many responses, for one participant. Matrices are prepared once for all predictor rows
    of the design; `exact` lists the responses for which the l1 solver is prepared."""

    def __init__(self, design, Y, exact=()):
        self.d, self.Y = design, Y
        self.exact = np.asarray(exact, int)
        rows = np.arange(len(design.x))
        self.G, self.C, self.E, self.A = [], [], [], []
        for p in range(design.n_parts):
            idx, L = design.lagged(p, rows)
            y = Y[:, idx]
            self.G.append(L.T @ L)
            self.C.append(y @ L)
            self.E.append((y ** 2).sum(1, dtype=np.float64))
            if len(self.exact):
                self.A.append(np.sign(y[self.exact]) @ L)
        self.S = [np.array([sum((design.x[r, a:b].astype(float) ** 2).sum() for a, b in part) for r in rows])
                  for part in design.parts]

    def model(self, rows, solver="l2", sources=None, keep_h=()):
        """Fit the model with the given predictor rows. Returns the proportion of the l1 norm and of the squares
        explained and the correlation, in held-out data over all partitions, and the mean TRF of the rows `keep_h`."""
        d, rows = self.d, np.asarray(rows)
        if solver == "l1":
            src = self.exact
        else:
            src = np.arange(len(self.Y)) if sources is None else np.asarray(sources)
        cols = (rows[:, None] * N_LAGS + np.arange(N_LAGS)).ravel()
        n_x, n_src = len(rows), len(src)
        x = np.ascontiguousarray(d.x[rows])
        Y = self.Y if n_src == len(self.Y) else self.Y[src]
        if solver == "l2":
            G = [g[np.ix_(cols, cols)] for g in self.G]
            C = [c[np.ix_(src, cols)] for c in self.C]
            Gsum, Csum = sum(G), sum(C)
        else:
            xr = np.ascontiguousarray(x[:, ::-1])
            A = [np.ascontiguousarray(a[:, cols]) for a in self.A]
        H = np.zeros((d.n_parts, n_src, n_x * N_LAGS), np.float32)
        count = np.zeros((d.n_parts, n_src))
        self.steps = []
        for t, v, tr in splits(d.n_parts):
            ok, steps = np.zeros(n_src, bool), np.zeros(n_src, np.int64)
            if solver == "l2":
                h = np.empty((n_src, n_x * N_LAGS), np.float32)
                _l2_all(Gsum - G[t] - G[v], G[v], Csum - C[t] - C[v], C[v], self.E[v][src], n_x, N_LAGS, DELTA, h, ok)
            else:
                h = np.empty((n_src, n_x, N_LAGS), np.float32)
                train = np.array([s for p in tr for s in d.parts[p]], np.int64)
                c = np.ascontiguousarray(sum(A[p] for p in tr).reshape(n_src, n_x, N_LAGS), np.float32)
                _l1_all(Y, x, xr, train, np.array(d.parts[v], np.int64), c, sum(self.S[p][rows] for p in tr), N_LAGS,
                        LAG0, DELTA, N_EXACT, h, ok, steps)
                h = h.reshape(n_src, -1)
                self.steps.append(steps)
            H[t] += np.where(ok[:, None], h, 0)
            count[t] += ok
        H /= np.maximum(count, 1)[:, :, None]      # mean over the validation partitions whose fit did not fail
        a, n = np.zeros((n_src, 8)), 0
        for t in range(d.n_parts):
            _evaluate(H[t], Y, x, np.array(d.parts[t], np.int64), N_LAGS, LAG0, a)
            n += sum(j - i for i, j in d.parts[t])
        with np.errstate(invalid="ignore", divide="ignore"):
            r = (a[:, 4] - a[:, 6] * a[:, 7] / n) / np.sqrt(
                (a[:, 3] - a[:, 6] ** 2 / n) * (a[:, 5] - a[:, 7] ** 2 / n))
        out = {"det_l1": 1 - a[:, 0] / a[:, 1], "det_l2": 1 - a[:, 2] / a[:, 3], "r": np.nan_to_num(r),
               "failed": int((count == 0).sum())}
        if len(keep_h):
            k = [list(rows).index(i) for i in keep_h]
            out["h"] = H.mean(0).reshape(n_src, n_x, N_LAGS)[:, k]
        return out


# --- tests over participants ------------------------------------------------------------------------------------

@njit(fastmath=True)
def _tfce(t, start, neighbour, out, parent, size):
    """Threshold-free cluster enhancement of the positive values (Smith & Nichols 2009; E = 0.5, H = 2, step 0.1, the
    values of Eelbrain 0.34). Returns the largest value."""
    n = len(t)
    out[:] = 0
    order = np.argsort(-t)
    parent[:] = -1
    k, top = 0, 0.0
    for lev in range(int(t[order[0]] / 0.1), 0, -1):
        h = lev * 0.1
        while k < n and t[order[k]] >= h:
            v = order[k]
            parent[v], size[v] = v, 1
            for q in range(start[v], start[v + 1]):
                u = neighbour[q]
                if parent[u] >= 0:
                    a, b = v, u
                    while parent[a] != a:
                        parent[a] = parent[parent[a]]
                        a = parent[a]
                    while parent[b] != b:
                        parent[b] = parent[parent[b]]
                        b = parent[b]
                    if a != b:
                        if size[a] < size[b]:
                            a, b = b, a
                        parent[b] = a
                        size[a] += size[b]
            k += 1
        for i in range(k):
            a = order[i]
            while parent[a] != a:
                a = parent[a]
            out[order[i]] += np.sqrt(size[a]) * h * h
    for i in range(k):
        top = max(top, out[order[i]])
    return top


@njit(parallel=True, fastmath=True)
def _null(D, signs, start, neighbour, out):
    n_s, n_v = D.shape
    ss = (D ** 2).sum(0)
    for p in prange(signs.shape[0]):
        t = np.zeros(n_v)
        for i in range(n_s):
            for v in range(n_v):
                t[v] += signs[p, i] * D[i, v]
        for v in range(n_v):
            m = t[v] / n_s
            t[v] = m / np.sqrt((ss[v] / n_s - m * m) / (n_s - 1))
        e, par, siz = np.empty(n_v), np.empty(n_v, np.int64), np.empty(n_v, np.int64)
        out[p, 0] = _tfce(t, start, neighbour, e, par, siz)
        out[p, 1] = max(out[p, 0], _tfce(-t, start, neighbour, e, par, siz))


def map_test(D, adjacency, seed, n_perm=10000):
    """Related measures (or one-sample) t test at each source or time of D (participants x places), with TFCE and the
    largest value over places in 10,000 random sign changes, which are exchanges of the two models ("a null distribution
    based on 10,000 random permutations of condition (model) labels"). All sign changes are used when there are fewer.
    Returns t, and p for D > 0 (one-tailed) and for either direction (two-tailed)."""
    D = np.ascontiguousarray(D, np.float64)
    n = len(D)
    if 2 ** n <= n_perm:
        signs = 1.0 - 2 * ((np.arange(2 ** n)[:, None] >> np.arange(n)) & 1)
    else:
        rng = np.random.default_rng(seed)
        signs = np.concatenate([np.ones((1, n)), rng.choice([-1.0, 1.0], (n_perm, n))])
    adj = adjacency.tocsr()
    start, nb = adj.indptr.astype(np.int64), adj.indices.astype(np.int64)
    null = np.empty((len(signs), 2))
    _null(D, signs, start, nb, null)
    t = D.mean(0) / (D.std(0, ddof=1) / np.sqrt(n))
    e, b = np.empty(len(t)), [np.empty(len(t), np.int64) for _ in range(2)]
    _tfce(t, start, nb, e, *b)
    pos = e.copy()
    _tfce(-t, start, nb, e, *b)
    both = pos + e
    null.sort(0)
    p1, p2 = ((len(null) - np.searchsorted(null[:, k], v * (1 - 1e-9))) / len(null) for k, v in enumerate((pos, both)))
    return {"t": t, "p1": p1, "p2": p2, "min_p1": p1.min(), "min_p2": p2.min()}


def line_adjacency(n):
    from scipy.sparse import diags
    return diags([np.ones(n - 1), np.ones(n - 1)], [-1, 1]).tocsr()


def basis(h):
    """TRF from the weights of the basis functions: each lag's weight spread by the 50 ms Hamming window."""
    w = get_window("hamming", 5, False)
    return np.apply_along_axis(np.convolve, -1, h, w / w.sum(), "same")
