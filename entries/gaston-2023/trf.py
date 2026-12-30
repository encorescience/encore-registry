"""Boosting of temporal response functions, and mass-univariate tests with TFCE, fast enough for a notebook.

The algorithm is `boost` of Eelbrain 0.34 (eelbrain/_trf/_boosting.py, commit
dc8b464d9a649abfc649860fd46dfdc31e35ef0e), the software and version the Methods name. Parameters are those of the
claims file ("TRF"): lags -100 to 1000 ms (end excluded) at 100 Hz, 50 ms Hamming basis, y and x centred and divided by
the mean absolute value, step (delta) 0.005, selective stopping after the first increase of the validation error, one
test partition and one validation partition at a time.

Two solvers follow the same steps and differ in the error they minimise:

- `boost_l1` (`_paths`), the l1 error of the paper. Every step is the one with the lowest exact training error, as in
  Eelbrain. The change of the error with a step is -|d g|, where g is the correlation of the predictor with the sign of
  the residual, plus terms >= 0 from the samples whose residual the step carries across 0. Steps whose lower bound (the
  first part, plus the terms of the samples nearest 0) is not below the best step found are left out; the others are
  computed in full. Models that differ in a few predictors take the same path until one of them chooses a predictor that
  another lacks, so they are fitted together and the common part is computed once. Neither changes a result.
- `_l2`, the squared error, from the covariance matrices of the predictors and the response. It is far faster and is a
  substitution for the paper's l1 error (a deviation).

`reference_boost` is a plain transcription of Eelbrain's loop, to check both.
"""
import numpy as np
from numba import njit, prange
from scipy.signal import get_window

LAG0, LAG1 = -10, 100  # samples at 100 Hz: -100 to 1000 ms, end excluded (Methods, mTRF analysis)
N_LAGS = LAG1 - LAG0
DELTA = 0.005          # default of Eelbrain 0.34 and of TRF-Tools (claims file, TRF)
NEAR, EVERY = np.float32(0.04), 4   # samples used for the lower bound in the l1 solver, and steps between their updates
                       # (they change the speed, not the result)
BIG = np.float32(1e30)  # in place of infinity, which the compiler may assume away under fastmath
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
    ev, prev_ev = ev0, np.float64(BIG)
    best = np.float64(BIG)
    improved = False
    last_j, last_d = -1, 0.0
    n_active = n_x
    d2 = delta * delta
    low = np.empty(n_x)            # the lowest value of the diagonal for each predictor
    for p in range(n_x):
        low[p] = G[p * n_l, p * n_l]
        for i in range(p * n_l, (p + 1) * n_l):
            low[p] = min(low[p], G[i, i])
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
        bj, bv = -1, np.float64(BIG)
        for p in range(n_x):
            if active[p]:
                m, mj = np.float32(0), p * n_l
                gp = g[p * n_l:(p + 1) * n_l]
                # the diagonal is close to constant within a predictor, so the largest |g| gives the step
                for i in range(n_l):
                    m = max(m, abs(gp[i]))
                if -2 * delta * m + d2 * low[p] >= bv:      # not better than the best so far, wherever its lag
                    continue
                while abs(g[mj]) != m:
                    mj += 1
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
def _step(r, x, xr, train, val, lag, d, g, n_x, n_l, lag0, at, sg):
    """Add d * x[t - lag] to the prediction; update the residual and the sign correlations. Returns the change of the
    validation error. `at` and `sg` are space for the samples whose residual changes sign."""
    T, m = xr.shape[1], 0
    for k in range(train.shape[0]):
        a, b = train[k]
        for i0 in range(a, b, 64):
            i1 = min(i0 + 64, b)
            rb, xb = r[i0:i1], x[i0 - lag:i1 - lag]
            c = np.int32(0)
            for i in range(rb.shape[0]):
                c += np.int32(rb[i] * (rb[i] - d * xb[i]) < 0)
            if c > 0:
                for i in range(rb.shape[0]):
                    new = rb[i] - d * xb[i]
                    # xr holds the predictors reversed in time: x[p, t - l] = xr[p, T - 1 - t + l]
                    at[m] = T - 1 - (i0 + i) + lag0
                    sg[m] = np.float32(2) if new > 0 else np.float32(-2)
                    m += rb[i] * new < 0
            for i in range(rb.shape[0]):
                rb[i] -= d * xb[i]
    for p in range(n_x):
        gp, xp, q = g[p], xr[p], 0
        while q + 4 <= m:
            s0, s1, s2, s3 = sg[q], sg[q + 1], sg[q + 2], sg[q + 3]
            x0, x1 = xp[at[q]:at[q] + n_l], xp[at[q + 1]:at[q + 1] + n_l]
            x2, x3 = xp[at[q + 2]:at[q + 2] + n_l], xp[at[q + 3]:at[q + 3] + n_l]
            for l in range(n_l):
                gp[l] += s0 * x0[l] + s1 * x1[l] + s2 * x2[l] + s3 * x3[l]
            q += 4
        while q < m:
            s0, x0 = sg[q], xp[at[q]:at[q] + n_l]
            for l in range(n_l):
                gp[l] += s0 * x0[l]
            q += 1
    out = 0.0
    for k in range(val.shape[0]):
        a, b = val[k]
        rb, xb = r[a:b], x[a - lag:b - lag]
        s = np.float32(0)
        for i in range(rb.shape[0]):
            new = rb[i] - d * xb[i]
            s += abs(new) - abs(rb[i])
            rb[i] = new
        out += s
    return out


@njit(fastmath=True)
def _change(r, x, train, lag, d, base, limit):
    """Exact change of the training error with a step, or a value >= limit once it is known not to be below limit."""
    out = base
    for k in range(train.shape[0]):
        a, b = train[k]
        for i0 in range(a, b, 4096):
            i1 = min(i0 + 4096, b)
            rr, xx = r[i0:i1], x[i0 - lag:i1 - lag]
            s = np.float32(0)
            for i in range(rr.shape[0]):
                q = d * xx[i]
                s += abs(rr[i] - q) - abs(rr[i]) + (q if rr[i] > 0 else -q)
            out += s
            if out >= limit:
                return out
    return out


@njit(fastmath=True)
def _bound(rn, x, near, n, lag, d, base, limit):
    """Lower bound of the change, from the samples `near` 0 (residuals rn)."""
    out = base
    for i0 in range(0, n, 128):
        s = np.float32(0)
        for i in range(i0, min(i0 + 128, n)):
            q, v = d * x[near[i] - lag], rn[i]
            s += max(np.float32(0), (q if v > 0 else -q) - abs(v))
        out += 2 * s
        if out >= limit:
            return out
    return out


@njit(fastmath=True)
def _best(r, rn, x, g, corr, use, train, near, n_near, n_l, lag0, delta, be):
    """Best step over the predictors `use`, if below `be`."""
    bp, bl = -1, -1
    fd = np.float32(delta)
    m, mp, ml = BIG, -1, 0
    for p in range(x.shape[0]):
        if use[p]:
            gp, cp, mm = g[p], corr[p], BIG
            for l in range(n_l):
                mm = min(mm, cp[l] - fd * abs(gp[l]))
            if mm < m:
                m, mp = mm, p
    if mp < 0:
        return be, bp, bl
    for l in range(n_l):
        if corr[mp, l] - fd * abs(g[mp, l]) <= m:
            ml = l
    for first in (True, False):
        for p in range(x.shape[0]):
            if not use[p] or (first and p != mp):
                continue
            gp, mm = g[p], np.float32(0)
            for l in range(n_l):
                mm = max(mm, abs(gp[l]))
            if -delta * mm >= be:
                continue
            for l in range(n_l):
                if first and l != ml:
                    continue
                base = -delta * float(abs(gp[l]))
                if base < be and (first or p != mp or l != ml):
                    d = fd if gp[l] > 0 else -fd
                    v = _bound(rn, x[p], near, n_near, l + lag0, d, base, be)
                    if v < be:
                        v = _change(r, x[p], train, l + lag0, d, base, be)
                    corr[p, l] = v - base
                    if v < be:
                        be, bp, bl = v, p, l
    return be, bp, bl


@njit(fastmath=True)
def _paths(y, x, xr, train, val, g0, n_l, lag0, delta, allow, H, ok, steps):
    """Fit the models `allow` (models x predictors) of one response. A state (residual, correlations, kernel) belongs to
    all models that have made the same steps so far, and is copied where their next steps differ."""
    n_m, n_x = allow.shape
    n_t = y.shape[0]
    R, G, C = np.empty((n_m, n_t), np.float32), np.empty((n_m, n_x, n_l), np.float32), np.zeros((n_m, n_x, n_l), np.float32)
    HH, active = np.zeros((n_m, n_x, n_l), np.float32), np.ones((n_m, n_x), np.bool_)
    F = np.empty((n_m, 3))                      # validation error, the one before, the best
    I = np.zeros((n_m, 6), np.int64)            # iteration, improved, last predictor, lag, sign; steps
    member = np.zeros((n_m, n_m), np.bool_)
    todo = np.zeros((n_m, 3), np.int64)         # a step chosen before the state was copied: predictor, lag, waiting
    todo_v = np.zeros(n_m)
    n_train = 0
    for k in range(train.shape[0]):
        n_train += train[k, 1] - train[k, 0]
    at, sg = np.empty(n_train + 64, np.int64), np.empty(n_train + 64, np.float32)
    near, far, rn = np.empty(n_train + 64, np.int64), np.empty(n_train + 64, np.int64), np.empty(n_train + 64, np.float32)
    R[0], G[0] = y, g0
    ev = 0.0
    for k in range(val.shape[0]):
        s = np.float32(0)
        for i in range(val[k, 0], val[k, 1]):
            s += abs(y[i])
        ev += s
    F[0, 0], F[0, 1], F[0, 2] = ev, np.float64(BIG), np.float64(BIG)
    I[0, 2] = -1
    member[0] = True
    top = 1
    common, use = np.empty(n_x, np.bool_), np.empty(n_x, np.bool_)
    cv, cp, cl = np.empty(n_m), np.empty(n_m, np.int64), np.empty(n_m, np.int64)
    rv, rl = np.empty(n_x), np.empty(n_x, np.int64)
    while top > 0:
        c = top - 1
        r, g, corr, h, act = R[c], G[c], C[c], HH[c], active[c]
        age = EVERY
        n_near = 0
        while True:
            if not todo[c, 2]:
                it = I[c, 0]
                if F[c, 0] < F[c, 2]:
                    F[c, 2] = F[c, 0]
                    I[c, 1] = it > 0
                elif it >= 2 and F[c, 0] > F[c, 1]:
                    p, l, ld = I[c, 2], I[c, 3], np.float32(delta * I[c, 4])
                    _step(r, x[p], xr, train, val, l + lag0, -ld, g, n_x, n_l, lag0, at, sg)
                    h[p, l] -= ld
                    F[c, 0] = F[c, 1]
                    act[p] = False
                    I[c, 2] = -1
                if age >= EVERY:
                    n_near = 0
                    for k in range(train.shape[0]):
                        for i in range(train[k, 0], train[k, 1]):
                            far[n_near] = i
                            n_near += abs(r[i]) < NEAR
                    age = 0
                    lo, hi = 0, 0           # the closest first, since they contribute most
                    for i in range(n_near):
                        near[lo] = far[i]
                        lo += abs(r[far[i]]) < NEAR / 4
                    hi = lo
                    for i in range(n_near):
                        near[hi] = far[i]
                        hi += abs(r[far[i]]) >= NEAR / 4
                age += 1
                for i in range(n_near):
                    rn[i] = r[near[i]]
                for p in range(n_x):
                    a, o = True, False
                    for m in range(n_m):
                        if member[c, m]:
                            a = a and allow[m, p]
                            o = o or allow[m, p]
                    common[p], use[p] = a and act[p], o and not a and act[p]
                be, bp, bl = _best(r, rn, x, g, corr, common, train, near, n_near, n_l, lag0, delta, np.float64(BIG))
                for p in range(n_x):
                    rv[p] = np.float64(BIG)
                    if use[p]:
                        common[:] = False
                        common[p] = True
                        rv[p], _, rl[p] = _best(r, rn, x, g, corr, common, train, near, n_near, n_l, lag0, delta, be)
                        if rl[p] < 0:
                            rv[p] = np.float64(BIG)
                # the choice of each model that shares this state
                fp, fl, fv = -2, -2, 0.0
                split = False
                for m in range(n_m):
                    if member[c, m]:
                        v, p, l = be, bp, bl
                        for q in range(n_x):
                            if use[q] and allow[m, q] and rv[q] < v:
                                v, p, l = rv[q], q, rl[q]
                        if p >= 0:
                            sign = 1 if g[p, l] > 0 else -1
                            if v > 0 or (p == I[c, 2] and l == I[c, 3] and sign == -I[c, 4]):
                                p, l = -1, -1
                        cv[m], cp[m], cl[m] = v, p, l
                        if fp == -2:
                            fp, fl, fv = p, l, v
                        elif p != fp or l != fl:
                            split = True
                if split:
                    left = True
                    while left:         # one copy for each different choice; the last one stays in place
                        left = False
                        fp = -2
                        for m in range(n_m):
                            if member[c, m]:
                                if fp == -2:
                                    fp, fl, fv = cp[m], cl[m], cv[m]
                                elif cp[m] != fp or cl[m] != fl:
                                    left = True
                        if left:
                            # `c` keeps the others; the copy goes above it
                            t = top
                            R[t], G[t], C[t], HH[t], active[t], F[t], I[t] = r, g, corr, h, act, F[c], I[c]
                            for m in range(n_m):
                                member[t, m] = member[c, m] and cp[m] == fp and cl[m] == fl
                                if member[t, m]:
                                    member[c, m] = False
                            todo[t, 0], todo[t, 1], todo[t, 2] = fp, fl, 1
                            top += 1
                    todo[c, 0], todo[c, 1], todo[c, 2] = fp, fl, 1
                    break
            else:
                fp, fl = todo[c, 0], todo[c, 1]
                todo[c, 2] = 0
            if fp < 0:
                for m in range(n_m):
                    if member[c, m]:
                        ok[m], steps[m] = I[c, 1], I[c, 5]
                        H[m] = h
                top -= 1
                break
            sign = 1 if g[fp, fl] > 0 else -1
            d = np.float32(delta * sign)
            F[c, 1] = F[c, 0]
            F[c, 0] += _step(r, x[fp], xr, train, val, fl + lag0, d, g, n_x, n_l, lag0, at, sg)
            h[fp, fl] += d
            I[c, 0] += 1
            I[c, 2], I[c, 3], I[c, 4] = fp, fl, sign
            I[c, 5] += 1


@njit(parallel=True, fastmath=True)
def _paths_all(Y, x, xr, train, val, C, n_l, lag0, delta, allow, H, ok, steps):
    for s in prange(Y.shape[0]):
        _paths(Y[s], x, xr, train, val, C[s], n_l, lag0, delta, allow, H[s], ok[s], steps[s])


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
        q, used = np.empty(n_t, np.float32), np.flatnonzero(H[s])
        for k in range(ranges.shape[0]):
            a, b = ranges[k]
            n = b - a
            q[:] = 0
            for i0 in range(0, n, 2048):         # in blocks that stay in the fast memory, four weights at a time
                qq, j = q[i0:min(i0 + 2048, n)], 0
                m = len(qq)
                while j + 4 <= len(used):
                    c0, c1, c2, c3 = used[j], used[j + 1], used[j + 2], used[j + 3]
                    w0, w1, w2, w3 = H[s, c0], H[s, c1], H[s, c2], H[s, c3]
                    o0, o1, o2, o3 = (a + i0 - c0 % n_l - lag0, a + i0 - c1 % n_l - lag0,
                                      a + i0 - c2 % n_l - lag0, a + i0 - c3 % n_l - lag0)
                    x0, x1 = x[c0 // n_l, o0:o0 + m], x[c1 // n_l, o1:o1 + m]
                    x2, x3 = x[c2 // n_l, o2:o2 + m], x[c3 // n_l, o3:o3 + m]
                    for i in range(m):
                        qq[i] += w0 * x0[i] + w1 * x1[i] + w2 * x2[i] + w3 * x3[i]
                    j += 4
                while j < len(used):
                    c0 = used[j]
                    w0, o0 = H[s, c0], a + i0 - c0 % n_l - lag0
                    x0 = x[c0 // n_l, o0:o0 + m]
                    for i in range(m):
                        qq[i] += w0 * x0[i]
                    j += 1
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
    of the design; `exact` lists the responses for which the l1 solver is prepared, `l2` says whether the other is."""

    def __init__(self, design, Y, exact=(), l2=True):
        self.d, self.Y = design, Y
        self.exact = np.asarray(exact, int)
        rows = np.arange(len(design.x))
        self.G, self.C, self.E, self.A = [], [], [], []
        for p in range(design.n_parts):
            idx, L = design.lagged(p, rows)
            y = Y[:, idx]
            if l2:
                self.G.append(L.T @ L)
                self.C.append(y @ L)
                self.E.append((y ** 2).sum(1, dtype=np.float64))
            if len(self.exact):
                self.A.append(np.sign(y[self.exact]) @ L)

    def model(self, rows, solver="l2", sources=None, keep_h=()):
        """Fit the model with the given predictor rows. Returns the proportion of the l1 norm and of the squares
        explained and the correlation, in held-out data over all partitions, and the mean TRF of the rows `keep_h`."""
        if solver == "l1":
            return self.models_l1([rows], [keep_h])[0]
        d, rows = self.d, np.asarray(rows)
        src = np.arange(len(self.Y)) if sources is None else np.asarray(sources)
        cols = (rows[:, None] * N_LAGS + np.arange(N_LAGS)).ravel()
        n_x, n_src = len(rows), len(src)
        G = [g[np.ix_(cols, cols)] for g in self.G]
        C = [c[np.ix_(src, cols)] for c in self.C]
        Gsum, Csum = sum(G), sum(C)
        H = np.zeros((d.n_parts, n_src, n_x * N_LAGS), np.float32)
        count = np.zeros((d.n_parts, n_src))
        for t, v, tr in splits(d.n_parts):
            ok, h = np.zeros(n_src, bool), np.empty((n_src, n_x * N_LAGS), np.float32)
            _l2_all(Gsum - G[t] - G[v], G[v], Csum - C[t] - C[v], C[v], self.E[v][src], n_x, N_LAGS, DELTA, h, ok)
            H[t] += np.where(ok[:, None], h, 0)
            count[t] += ok
        return self._result(H, count, src, rows, keep_h)

    def models_l1(self, models, keep_h=None):
        """Fit several models (lists of predictor rows) on the l1 error, for the responses `exact`."""
        d, src = self.d, self.exact
        rows = np.array(sorted(set().union(*models)))
        allow = np.array([np.isin(rows, m) for m in models])
        cols = (rows[:, None] * N_LAGS + np.arange(N_LAGS)).ravel()
        n_m, n_x, n_src = len(models), len(rows), len(src)
        x = np.ascontiguousarray(d.x[rows])
        xr = np.ascontiguousarray(x[:, ::-1])
        Y = self.Y if n_src == len(self.Y) else self.Y[src]
        A = [a[:, cols] for a in self.A]
        H = np.zeros((d.n_parts, n_src, n_m, n_x * N_LAGS), np.float32)
        count = np.zeros((d.n_parts, n_src, n_m))
        self.steps = []
        for t, v, tr in splits(d.n_parts):
            h, ok = np.empty((n_src, n_m, n_x, N_LAGS), np.float32), np.zeros((n_src, n_m), bool)
            steps = np.zeros((n_src, n_m), np.int64)
            train = np.array([s for p in tr for s in d.parts[p]], np.int64)
            c = np.ascontiguousarray(sum(A[p] for p in tr).reshape(n_src, n_x, N_LAGS), np.float32)
            _paths_all(Y, x, xr, train, np.array(d.parts[v], np.int64), c, N_LAGS, LAG0, DELTA, allow, h, ok, steps)
            H[t] += np.where(ok[:, :, None], h.reshape(n_src, n_m, -1), 0)
            count[t] += ok
            self.steps.append(steps)
        out = []
        for i, m in enumerate(models):
            pick = [list(rows).index(q) for q in m]
            h = H[:, :, i].reshape(d.n_parts, n_src, n_x, N_LAGS)[:, :, pick].reshape(d.n_parts, n_src, -1)
            r = self._result(h, count[:, :, i], src, np.asarray(m), keep_h[i] if keep_h else ())
            r["steps"] = float(np.mean([s[:, i] for s in self.steps]))
            out.append(r)
        return out

    def _result(self, H, count, src, rows, keep_h):
        d, n_src, n_x = self.d, len(src), len(rows)
        H = np.ascontiguousarray(H / np.maximum(count, 1)[:, :, None], np.float32)   # mean over the validation
        x = np.ascontiguousarray(d.x[rows])                                          # partitions whose fit did not fail
        Y = self.Y if n_src == len(self.Y) else self.Y[src]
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
