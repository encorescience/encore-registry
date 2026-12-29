"""Loading and measures for Panichello et al. (2024), DRYAD kkwh70sct, version 475316.

Every parameter comes from the claims file (claims/panichello-2024.yaml), whose header defines
RATES, DECODER, STATES, SPLIT, CCG and MANHATTAN from the paper's Methods and its code
(github.com/panichem/SingleTrialDynamics, commit 06492ac). O1 to O11 are the open details it lists.
Choices made here are marked "assumption" or "standard choice".
"""
import glob
import os
import zlib
from pathlib import Path

import numba as nb
import numpy as np
import scipy.io
from scipy import stats

DATASET, VERSION = "kkwh70sct", "475316"
DATA = str(Path("/tmp") / "dryad" / DATASET / VERSION)            # where the registry stages the pinned version
PAPER = "panichello-2024"
T0 = -400                                   # first sample; the baseline of Fig 4e starts here
TIMES = np.arange(T0, 1401, 10)             # RATES: one sample every 10 ms
DELAY = (TIMES >= 500) & (TIMES <= 1400)    # the memory delay
SPAN = (TIMES >= 0) & (TIMES <= 1400)       # O3 (a): states are found from the cue to 1,400 ms
NSHUF = 50                                  # STATES: 50 label shuffles


def seed_of(claim, k=0):
    """Seed of a claim's generator (docs/protocol.md, author, step 3); k = 0 to 4 are the five seeds."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + 1000 * k


def files():
    return sorted(glob.glob(os.path.join(DATA, "*.mat")))


def monkey_of(name):
    """README: 10 sessions of A, 8 of H, 7 of J. The files name no monkey; the dates fall in three
    blocks of 10 (2021), 8 (2022) and 7 (2024), so the block gives the monkey (assumption). One thing in
    the paper conflicts with it: the legend of Fig 2a describes a session of monkey A with 480 units, and the
    only file with 480 is 221019, given to H here (see the decoding notebook's data check)."""
    return {"21": "A", "22": "H", "24": "J"}[name[:2]]


def load(path):
    m = scipy.io.loadmat(path)
    name = os.path.basename(path)[:-4]
    return {
        "name": name, "monkey": monkey_of(name), "spks": m["spks"], "tc": m["tc"].ravel(),
        "cue": m["cueAngIdx"].ravel().astype(int), "ang": m["cueAng"].ravel(),
        "correct": m["isCorr"].ravel().astype(bool),
        "stop": np.array([str(x[0][0]) if len(x[0]) else "" for x in m["stopCondition"]]),
    }


def rates(spks, align="centred"):
    """RATES in Hz, trials x samples x units: 100 ms boxcar, every 10 ms. O1: 'centred' is reading
    (a), 'preceding' is (b)."""
    c = np.zeros((spks.shape[0], spks.shape[1] + 1, spks.shape[2]), np.int32)
    np.cumsum(spks, axis=1, out=c[:, 1:], dtype=np.int32)
    hi = TIMES + 500 + (50 if align == "centred" else 0)      # bin i spans i-500 to i-499 ms
    return ((c[:, hi] - c[:, hi - 100]) * 10).astype(np.float32)


def zscore(r):
    """z-score across trials per unit and time point; constant columns become 0."""
    m = r.mean(0)
    s = r.std(0, ddof=1)
    return (r - m) / np.where(s > 0, s, np.inf)


# ---------------------------------------------------------------- random numbers for compiled code
@nb.njit(inline="always")
def _next(st):
    st[0] += np.uint64(0x9E3779B97F4A7C15)
    z = st[0]
    z = (z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    z = (z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    return z ^ (z >> np.uint64(31))


@nb.njit(inline="always")
def _below(st, n):
    return np.int64(((_next(st) >> np.uint64(32)) * np.uint64(n)) >> np.uint64(32))


@nb.njit
def _state(seed, a, b):
    st = np.empty(1, np.uint64)
    st[0] = (np.uint64(seed) * np.uint64(1000003) + np.uint64(a)) * np.uint64(1000003) + np.uint64(b)
    _next(st)
    st[0] = _next(st)
    return st


@nb.njit
def _shuffle(x, n, st):
    for i in range(n - 1, 0, -1):
        j = _below(st, i + 1)
        x[i], x[j] = x[j], x[i]


# ---------------------------------------------------------------- DECODER
@nb.njit(fastmath=True)
def _sgd(K, idx, y, n, test, m, prob, order, a, st):
    """One pass of ridge-penalised logistic SGD (O11 (a)): batches of 10 in random order, lambda
    1/n, rate g/(1 + lambda g t), g = 1/sqrt(1 + largest sum of squares), halved and restarted if
    the objective of the first batch rises after the first step. Written with the Gram matrix K, in which the
    iterates stay (w is a sum of training trials), so the cost does not depend on the units."""
    lam = 1.0 / n
    big = 0.0
    for i in range(n):
        order[i] = i
        d = K[idx[i], idx[i]]
        if d > big:
            big = d
    _shuffle(order, n, st)
    g0 = 1.0 / np.sqrt(1.0 + big)
    halved = 0
    while True:
        scale = 1.0
        bias = 0.0
        ok = True
        t = 0
        for s in range(0, n, 10):
            e = min(s + 10, n)
            rate = g0 / (1.0 + lam * g0 * t)
            shrink = 1.0 - rate * lam
            db = 0.0
            for q in range(s, e):
                row = K[idx[order[q]]]
                f = np.float32(0.0)
                for r in range(s):
                    f += a[r] * row[idx[order[r]]]
                res = 1.0 / (1.0 + np.exp(-(scale * f + bias))) - y[order[q]]
                a[q] = res
                db += res
            scale *= shrink
            per = rate / (e - s)
            for q in range(s, e):
                a[q] *= -per / scale
            bias -= per * db
            t += 1
            if s == 0:
                obj = 0.0
                w2 = 0.0
                for i in range(e):
                    row = K[idx[order[i]]]
                    f = np.float32(0.0)
                    for r in range(e):
                        f += a[r] * row[idx[order[r]]]
                    sg = 1.0 if y[order[i]] > 0.5 else -1.0
                    obj += np.log(1.0 + np.exp(-sg * (scale * f + bias)))
                for q in range(e):
                    row = K[idx[order[q]]]
                    for r in range(e):
                        w2 += a[q] * a[r] * row[idx[order[r]]]
                if halved < 10 and obj / e + 0.5 * lam * scale * scale * w2 > 0.6931471805599453:
                    ok = False
                    break
        if ok:
            break
        g0 *= 0.5
        halved += 1
    for i in range(m):
        row = K[test[i]]
        f = np.float32(0.0)
        for r in range(n):
            f += a[r] * row[idx[order[r]]]
        prob[i] = 1.0 / (1.0 + np.exp(-(scale * f + bias)))


@nb.njit(inline="always", fastmath=True)
def _logistic(x):
    """1 / (1 + exp(-x)) as a Taylor series raised to the 32nd power, which compiles to vector
    instructions; within 2e-5 of the exact value."""
    x = max(min(-x, np.float32(30.0)), np.float32(-30.0)) * np.float32(0.03125)
    e = np.float32(1.0) + x * (np.float32(1.0) + x * (np.float32(0.5) + x * (np.float32(1 / 6) + x * (
        np.float32(1 / 24) + x * (np.float32(1 / 120) + x * np.float32(1 / 720))))))
    e = e * e
    e = e * e
    e = e * e
    e = e * e
    e = e * e
    return np.float32(1.0) / (np.float32(1.0) + e)


@nb.njit(fastmath=True)
def _chol(H, m):
    for j in range(m):
        s = H[j, j]
        for k in range(j):
            s -= H[j, k] * H[j, k]
        d = np.sqrt(max(s, np.float32(1e-6)))
        H[j, j] = d
        for i in range(j + 1, m):
            s = H[i, j]
            ri = H[i]
            rj = H[j]
            for k in range(j):
                s -= ri[k] * rj[k]
            H[i, j] = s / d


@nb.njit(fastmath=True)
def _cholsolve(L, m, v):
    for i in range(m):
        s = v[i]
        r = L[i]
        for k in range(i):
            s -= r[k] * v[k]
        v[i] = s / L[i, i]
    for i in range(m - 1, -1, -1):
        v[i] /= L[i, i]
        c = v[i]
        r = L[i]
        for k in range(i):
            v[k] -= r[k] * c


@nb.njit(fastmath=True)
def _newton(X, idx, y, n, w, L, fresh, f, res, g, df, tol):
    """Converged minimum of the same objective (O11 (b), and fitclinear's BFGS at 100 or fewer
    predictors). X has a last column of ones for the free bias. Newton steps with a line search,
    reusing the last Hessian factor while the gradient keeps falling."""
    q = X.shape[1]
    last = np.float32(1e30)
    for i in range(n):
        row = X[idx[i]]
        s = np.float32(0.0)
        for k in range(q):
            s += row[k] * w[k]
        f[i] = s
    for i in range(n):
        res[i] = _logistic(f[i]) - y[i]
    for step in range(40):
        for k in range(q):
            g[k] = w[k]
        g[q - 1] = 0.0
        for i in range(0, n - 3, 4):
            r0, r1, r2, r3 = X[idx[i]], X[idx[i + 1]], X[idx[i + 2]], X[idx[i + 3]]
            for k in range(q):
                g[k] += res[i] * r0[k] + res[i + 1] * r1[k] + res[i + 2] * r2[k] + res[i + 3] * r3[k]
        for i in range(n - n % 4, n):
            row = X[idx[i]]
            for k in range(q):
                g[k] += res[i] * row[k]
        big = np.float32(0.0)
        for k in range(q):
            big = max(big, abs(g[k]))
        if big < tol * n:
            break
        if (not fresh) or big > np.float32(0.75) * last:
            for j in range(q):
                for k in range(j + 1):
                    L[j, k] = 0.0
                L[j, j] = 1.0
            L[q - 1, q - 1] = 1e-4
            for i in range(n):                    # weights of the Hessian, kept in df
                p = res[i] + y[i]
                df[i] = max(p * (np.float32(1.0) - p), np.float32(1e-5))
            for i in range(0, n - 3, 4):
                r0, r1, r2, r3 = X[idx[i]], X[idx[i + 1]], X[idx[i + 2]], X[idx[i + 3]]
                for j in range(q):
                    c0, c1, c2, c3 = df[i] * r0[j], df[i + 1] * r1[j], df[i + 2] * r2[j], df[i + 3] * r3[j]
                    lj = L[j]
                    for k in range(j + 1):
                        lj[k] += c0 * r0[k] + c1 * r1[k] + c2 * r2[k] + c3 * r3[k]
            for i in range(n - n % 4, n):
                r0 = X[idx[i]]
                for j in range(q):
                    c0 = df[i] * r0[j]
                    lj = L[j]
                    for k in range(j + 1):
                        lj[k] += c0 * r0[k]
            _chol(L, q)
            fresh = True
        last = big
        _cholsolve(L, q, g)
        for i in range(n):
            row = X[idx[i]]
            s = np.float32(0.0)
            for k in range(q):
                s += row[k] * g[k]
            df[i] = s
        start = np.float32(0.0)                       # slope of the objective along the step
        curve = np.float32(0.0)
        for i in range(n):
            start += res[i] * df[i]
        for k in range(q - 1):
            start += w[k] * g[k]
            curve += g[k] * g[k]
        rate = np.float32(1.0)
        for half in range(12):
            slope = np.float32(0.0)
            for i in range(n):
                slope += (_logistic(f[i] - rate * df[i]) - y[i]) * df[i]
            for k in range(q - 1):
                slope += w[k] * g[k]
            slope -= rate * curve
            if slope > np.float32(-0.9) * start:     # convex, so the step has not overshot
                break
            rate *= np.float32(0.5)
        if rate < 1:
            fresh = False
        for k in range(q):
            w[k] -= rate * g[k]
        for i in range(n):
            f[i] -= rate * df[i]
            res[i] = _logistic(f[i]) - y[i]
    return fresh


@nb.njit
def _draw(cue_tr, own, opp, test, y, idx, st, shuffled):
    """Training trials for one test trial: the other trials of its cue location and the opposite
    one, subsampled to equal counts; labels permuted when shuffled. y is 1 for the test location."""
    m1 = 0
    for i in own:
        if i != test:
            cue_tr[m1] = i
            m1 += 1
    m = min(m1, len(opp))
    _shuffle(cue_tr, m1, st)
    for i in range(m):
        idx[i] = cue_tr[i]
        y[i] = 1.0
    for i in range(len(opp)):
        cue_tr[i] = opp[i]
    _shuffle(cue_tr, len(opp), st)
    for i in range(m):
        idx[m + i] = cue_tr[i]
        y[m + i] = 0.0
    if shuffled:
        _shuffle(y, 2 * m, st)
    return 2 * m


@nb.njit(parallel=True, fastmath=True)
def _run(X, one, two, ids, nshuf, group, seed, per_time, newton, tol, want, out):
    """X: Gram matrices (SGD) or features (Newton) per time point; one and two: rows of the two
    locations; ids: their trial numbers; want: which trials to test. Real labels: one series of fits per
    test trial. Shuffled labels: one series per shuffle and group of held-out trials."""
    nt, ntr, q = X.shape
    n1, n2 = len(one), len(two)
    ngroup = (max(n1, n2) + group - 1) // group
    for jj in nb.prange(n1 + n2 + nshuf * ngroup):
        job = np.int64(jj)
        real = job < n1 + n2
        idx = np.empty(ntr + 10, np.int64)
        tmp = np.empty(ntr + 10, np.int64)
        order = np.empty(ntr + 10, np.int64)
        y = np.empty(ntr + 10, np.float32)
        a = np.empty(ntr + 10, np.float32)
        f = np.empty(ntr + 10, np.float32)
        res = np.empty(ntr + 10, np.float32)
        df = np.empty(ntr + 10, np.float32)
        test = np.empty(2 * group + 2, np.int64)
        prob = np.empty(2 * group + 2, np.float32)
        flip = np.zeros(2 * group + 2, np.uint8)
        keep = np.zeros(2 * group + 2, np.uint8)
        held = np.zeros(ntr, np.uint8)
        qn = q if newton else 1
        w = np.empty(qn, np.float32)
        g = np.empty(qn, np.float32)
        L = np.empty((qn, qn), np.float32)
        m = 0
        s = 0
        own, opp = one, two
        if real:
            if job >= n1:
                own, opp = two, one
            test[0] = own[job if job < n1 else job - n1]
            m = 1
            keep[0] = want[test[0]]
            st = _state(seed, ids[test[0]], 0)
        else:
            s = (job - n1 - n2) // ngroup + 1
            c = (job - n1 - n2) % ngroup
            st = _state(seed, ids[0] + 100000, s)
            for side in range(2):                       # this shuffle's grouping of the trials
                src = one if side == 0 else two
                n = len(src)
                for i in range(n):
                    tmp[i] = src[i]
                _shuffle(tmp, n, st)
                for i in range(c * group, (c + 1) * group):
                    r = tmp[i % n]
                    if held[r] == 0:
                        test[m] = r
                        flip[m] = side
                        keep[m] = want[r] and i < n       # a trial of the smaller set is tested once
                        held[r] = 1
                        m += 1
            st = _state(seed, ids[0] + 200000 + c, s)
        for i in range(m):
            held[test[i]] = 1
        if keep[:m].sum() == 0:
            continue
        n = 0
        fresh = False
        w[:] = 0
        for t in range(nt):
            if t == 0 or per_time:
                k1 = 0
                for i in own:
                    if held[i] == 0:
                        tmp[k1] = i
                        k1 += 1
                k2 = 0
                for i in opp:
                    k2 += held[i] == 0
                h = min(k1, k2)
                _shuffle(tmp, k1, st)
                for i in range(h):
                    idx[i] = tmp[i]
                    y[i] = 1.0
                k2 = 0
                for i in opp:
                    if held[i] == 0:
                        tmp[k2] = i
                        k2 += 1
                _shuffle(tmp, k2, st)
                for i in range(h):
                    idx[h + i] = tmp[i]
                    y[h + i] = 0.0
                n = 2 * h
                if not real:
                    _shuffle(y, n, st)
                fresh = False
                w[:] = 0
            if newton:
                fresh = _newton(X[t], idx, y, n, w, L, fresh, f, res, g, df, 1e-3 if real else tol)
                for i in range(m):
                    v = np.float32(0.0)
                    for k in range(q):
                        v += X[t, test[i], k] * w[k]
                    prob[i] = 1.0 / (1.0 + np.exp(-v))
            else:
                _sgd(X[t], idx, y, n, test, m, prob, order, a, st)
            for i in range(m):
                if keep[i]:
                    out[ids[test[i]], s, t] = 1.0 - prob[i] if flip[i] else prob[i]


def _space(x, newton):
    """Gram matrices for the SGD solver, or features with a column of ones for the converged one.
    With more units than trials the features are the coordinates of the trials in the space they span
    (the same fit), rotated to follow the previous time point so that a fit can start from the last."""
    if not newton:
        return np.ascontiguousarray(x @ x.transpose(0, 2, 1))
    if x.shape[2] >= x.shape[1]:
        v, U = np.linalg.eigh(x @ x.transpose(0, 2, 1))
        f = (U * np.sqrt(np.maximum(v, 0))[:, None]).astype(np.float32)
        for t in range(1, len(f)):
            A, _, B = np.linalg.svd(f[t].T @ f[t - 1])
            f[t] = f[t] @ (A @ B)
        x = f
    return np.ascontiguousarray(np.concatenate([x, np.ones(x.shape[:2] + (1,), np.float32)], 2))


def is_converged(nu, solver):
    """O11: 'default' (a), converged at 100 or fewer units; 'converged' (b), always."""
    return solver == "converged" or (solver == "default" and nu <= 100)


def decode(z, cue, seed, nshuf=0, solver="default", per_time=False, want=None, tol=1e-2, group=None):
    """DECODER on z-scored rates (trials x samples x units, correct trials only). Returns confidence,
    trials x (1 + nshuf) x samples; index 0 is the real labels. solver: 'default' is fitclinear's
    (O11 (a)): converged at 100 or fewer units, one SGD pass above; 'converged' is O11 (b). want: test
    only these trials (all others still train).

    Label shuffles: the Methods shuffle "the labels of the training set for each test trial", which
    "yielded, for each trial, a null distribution of 50 confidence time series", so one shuffle is
    drawn per test trial and series and kept over time (assumption); per_time=True draws a new one
    at every time point. For time, a shuffled converged fit leaves out `group` = 5 trials of each of the two
    locations and tests them all, so each trial still gets 50 fits that never saw it, on training sets a few
    trials smaller than leave-one-out. SGD fits leave out one: the size of the last, incomplete batch sets
    the noise of the fit, so shuffled and real training sets must have the same size. tol is the largest
    gradient left in a shuffled converged fit (1e-3 for real labels). The decoding notebook compares both
    shortcuts with the slower fits in one session."""
    ntr, nt, nu = z.shape
    out = np.zeros((ntr, nshuf + 1, nt), np.float32)
    want = np.ones(ntr, bool) if want is None else want
    newton = is_converged(nu, solver)
    group = group or (5 if newton else 1)
    for c in range(1, 5):
        rows = np.flatnonzero((cue == c) | (cue == c + 4))
        if not want[rows].any():
            continue
        x = _space(np.ascontiguousarray(z[rows].transpose(1, 0, 2)), newton)
        lab = cue[rows]
        _run(x, np.flatnonzero(lab == c), np.flatnonzero(lab != c), rows, nshuf, group, seed, per_time, newton, tol,
             want[rows], out)
    return out


@nb.njit(parallel=True, fastmath=True)
def _run_state(X, lab, one, two, ids, seed, newton, tol, least, out):
    nt, ntr, q = X.shape
    big = ntr + 10
    for jj in nb.prange(len(one) + len(two)):
        job = np.int64(jj)
        own, opp = (one, two) if job < len(one) else (two, one)
        u = own[job if job < len(one) else job - len(one)]
        idx = np.empty(big, np.int64)
        t1 = np.empty(big, np.int64)
        who = np.empty(1, np.int64)
        prob = np.empty(1, np.float32)
        t2 = np.empty(big, np.int64)
        order = np.empty(big, np.int64)
        y = np.empty(big, np.float32)
        a = np.empty(big, np.float32)
        f = np.empty(big, np.float32)
        res = np.empty(big, np.float32)
        df = np.empty(big, np.float32)
        qn = q if newton else 1
        w = np.empty(qn, np.float32)
        g = np.empty(qn, np.float32)
        L = np.empty((qn, qn), np.float32)
        for t in range(nt):
            if lab[u, t] < 1:
                continue
            for train in range(1, 3):
                st = _state(seed, ids[u], t * 4 + train)
                n1 = 0
                for i in own:
                    if i != u and lab[i, t] == train:
                        t1[n1] = i
                        n1 += 1
                n2 = 0
                for i in opp:
                    if lab[i, t] == train:
                        t2[n2] = i
                        n2 += 1
                m = min(n1, n2)
                if m < least:
                    continue
                _shuffle(t1, n1, st)
                _shuffle(t2, n2, st)
                for i in range(m):
                    idx[i] = t1[i]
                    y[i] = 1.0
                    idx[m + i] = t2[i]
                    y[m + i] = 0.0
                if newton:
                    w[:] = 0
                    _newton(X[t], idx, y, 2 * m, w, L, False, f, res, g, df, tol)
                    v = np.float32(0.0)
                    for k in range(q):
                        v += X[t, u, k] * w[k]
                    out[ids[u], train - 1, t] = 1.0 / (1.0 + np.exp(-v))
                else:
                    who[0] = u
                    _sgd(X[t], idx, y, 2 * m, who, 1, prob, order, a, st)
                    out[ids[u], train - 1, t] = prob[0]


def cross_state(z, cue, lab, seed, least=1, solver="default"):
    """DECODER with only trials labelled On (1) or Off (2) at a time point as training trials. Returns
    confidence, trials x training state x samples, NaN where the test trial is in neither state or a
    location has fewer than `least` training trials."""
    out = np.full((len(z), 2, z.shape[1]), np.nan, np.float32)
    newton = is_converged(z.shape[2], solver)
    for c in range(1, 5):
        rows = np.flatnonzero((cue == c) | (cue == c + 4))
        x = _space(np.ascontiguousarray(z[rows].transpose(1, 0, 2)), newton)
        one = cue[rows] == c
        _run_state(x, lab[rows], np.flatnonzero(one), np.flatnonzero(~one), rows, seed, newton, 1e-3, least, out)
    return out


@nb.njit(parallel=True, fastmath=True)
def _run_time(X, K, tr1, tr2, seed, tol, newton, W):
    nt, ntr, q = X.shape
    for t in nb.prange(nt):
        st = _state(seed, t, 0)
        big = ntr + 10
        idx = np.empty(big, np.int64)
        y = np.empty(big, np.float32)
        a, b = tr1.copy(), tr2.copy()
        _shuffle(a, len(a), st)
        _shuffle(b, len(b), st)
        m = min(len(a), len(b))
        for i in range(m):
            idx[i], idx[m + i] = a[i], b[i]
            y[i], y[m + i] = 1.0, 0.0
        if newton:
            f, res, df = np.empty(big, np.float32), np.empty(big, np.float32), np.empty(big, np.float32)
            w, g, L = np.zeros(q, np.float32), np.empty(q, np.float32), np.empty((q, q), np.float32)
            _newton(X[t], idx, y, 2 * m, w, L, False, f, res, g, df, tol)
            W[t] = w
        else:                         # the same one-pass SGD, then the weights from its coefficients
            order, c = np.empty(big, np.int64), np.empty(big, np.float32)
            who, prob = np.zeros(1, np.int64), np.empty(1, np.float32)
            _sgd(K[t], idx, y, 2 * m, who, 1, prob, order, c, st)
            p = prob[0]
            f0 = np.float32(0.0)
            for r in range(2 * m):
                f0 += c[r] * K[t, 0, idx[order[r]]]
            big_ = np.float32(0.0)
            for i in range(2 * m):
                big_ = max(big_, K[t, idx[i], idx[i]])
            W[t] = 0
            for r in range(2 * m):
                for k in range(q - 1):
                    W[t, k] += c[r] * X[t, idx[order[r]], k]
            W[t, q - 1] = np.log(p / (1 - p)) - f0      # bias on the scale of the sum


def cross_time(z, cue, seed, solver="default"):
    """Cross-temporal accuracy, training samples x test samples: classifiers trained on half of the
    trials of each location, tested on the other half, then swapped. solver: as in `decode`. A converged fit with
    more units than trials is made in the space the trials span (the same fit) and its weights mapped back to units."""
    rng = np.random.default_rng(seed)
    nt = z.shape[1]
    hit, n = np.zeros((nt, nt)), 0
    newton = is_converged(z.shape[2], solver)
    half = np.zeros(len(z), bool)
    for c in range(1, 9):
        r = rng.permutation(np.flatnonzero(cue == c))
        half[r[:len(r) // 2]] = True
    for c in range(1, 5):
        rows = np.flatnonzero((cue == c) | (cue == c + 4))
        x = np.ascontiguousarray(z[rows].transpose(1, 0, 2))
        X = np.ascontiguousarray(np.concatenate([x, np.ones(x.shape[:2] + (1,), np.float32)], 2))
        K = x[:, :1, :1] if newton else _space(x, False)
        fit, back = X, None
        if newton and x.shape[2] > x.shape[1]:
            v, U = np.linalg.eigh((x @ x.transpose(0, 2, 1)).astype(float))
            r = np.sqrt(np.maximum(v, 0))[:, None]
            fit = np.concatenate([U * r, np.ones(U.shape[:2] + (1,))], 2).astype(np.float32)
            back = x.transpose(0, 2, 1) @ (U / np.where(r > 1e-3 * r.max(2, keepdims=True), r, np.inf)).astype(np.float32)
        lab = cue[rows] == c
        for h in (True, False):
            tr = half[rows] == h
            W = np.zeros((nt, fit.shape[2]), np.float32)
            _run_time(fit, K, np.flatnonzero(tr & lab), np.flatnonzero(tr & ~lab), seed + int(h), 1e-3, newton, W)
            if back is not None:
                W = np.concatenate([(back @ W[:, :-1, None])[:, :, 0], W[:, -1:]], 1)
            f = X[:, ~tr] @ W.T                      # test samples x trials x training samples
            hit += ((f > 0) == lab[~tr][None, :, None]).sum(1).T
            n += (~tr).sum()
    return hit / n


# ---------------------------------------------------------------- STATES
@nb.njit
def _clusters(z, mass, first, last):
    n = 0
    inside = False
    for t in range(len(z)):
        if abs(z[t]) > 1.96:
            if not inside:
                n += 1
                mass[n - 1] = 0.0
                first[n - 1] = t
                inside = True
            mass[n - 1] += z[t]
            last[n - 1] = t
        else:
            inside = False
    return n


@nb.njit(parallel=True)
def _label(conf, two_sided, lab, zout):
    ntr, ns, nt = conf.shape
    for i in nb.prange(ntr):
        x = conf[i].astype(np.float64)
        tot = np.zeros(nt)
        sq = np.zeros(nt)
        for s in range(ns):
            for t in range(nt):
                tot[t] += x[s, t]
                sq[t] += x[s, t] ** 2
        z = np.empty(nt)
        mass, first, last = np.empty(nt), np.empty(nt, np.int64), np.empty(nt, np.int64)
        null = np.empty(ns - 1)
        m = ns - 1
        for s in range(ns - 1, -1, -1):
            for t in range(nt):
                mu = (tot[t] - x[s, t]) / m
                var = (sq[t] - x[s, t] ** 2 - m * mu * mu) / (m - 1)
                z[t] = (x[s, t] - mu) / np.sqrt(max(var, 1e-18))
            n = _clusters(z, mass, first, last)
            if s > 0:
                b = 0.0
                for k in range(n):
                    b = max(b, abs(mass[k]))
                null[s - 1] = b
        zout[i] = z
        for k in range(n):
            above = 0
            for s in range(m):
                above += null[s] >= abs(mass[k])
            if above / m < 0.05:
                lab[i, first[k]:last[k] + 1] = 1 if mass[k] > 0 else -1
        run = 0
        for t in range(nt + 1):
            low = t < nt and (abs(z[t]) < 1.2815515655 if two_sided else z[t] < 0.8416212336) and lab[i, t] == 0
            if low:
                run += 1
            else:
                if run >= 5:
                    lab[i, t - run:t] = 2
                run = 0


def label_states(conf, two_sided=False):
    """STATES from decode(..., nshuf=50): 1 On, 2 Off, -1 confidently incorrect, 0 neither. O2:
    one-sided threshold (a) or two-sided (b). Returns labels and z, trials x samples."""
    lab = np.zeros((conf.shape[0], conf.shape[2]), np.int8)
    z = np.zeros(lab.shape)
    _label(conf, two_sided, lab, z)
    return lab, z


def runs(lab, value):
    """Trial and length in samples of every run of a label."""
    p = np.pad(lab == value, ((0, 0), (1, 1))).astype(np.int8)
    d = np.diff(p, axis=1)
    tr, a = np.nonzero(d == 1)
    _, b = np.nonzero(d == -1)
    return tr, b - a, a


def signrank(x, exact=False):
    """Two-sided Wilcoxon signed-rank test as MATLAB's signrank: by default the normal approximation
    above 15 values and exact at 15 or fewer. No continuity correction is applied: with 25 of 25 sessions
    on one side the uncorrected formula gives the paper's 1.2e-5 and the corrected one 1.3e-5."""
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    if exact:
        return stats.wilcoxon(x, method="exact").pvalue
    return stats.wilcoxon(x, method="asymptotic", correction=False).pvalue


def anova_p(x, group):
    """P of a one-way ANOVA for each column of x (observations x variables)."""
    levels = np.unique(group)
    grand = x.mean(0)
    between = sum((group == g).sum() * (x[group == g].mean(0) - grand) ** 2 for g in levels)
    within = sum(((x[group == g] - x[group == g].mean(0)) ** 2).sum(0) for g in levels)
    d1, d2 = len(levels) - 1, len(x) - len(levels)
    with np.errstate(divide="ignore", invalid="ignore"):
        F = (between / d1) / (within / d2)
    return np.where(np.isfinite(F), stats.f.sf(F, d1, d2), 1.0)


# ---------------------------------------------------------------- SPLIT measures
def tuning(z, cue, on, off, null, rng):
    """Tuning curves: per held-out unit, mean z-scored delay rate per cue location over On and over Off
    samples, aligned to the location where their sum is greatest. z: trials x delay samples x units;
    on, off: trials x delay samples. Returns aligned functions, and the same less the mean of `null`
    functions with cue labels shuffled across trials, aligned the same way; units x 8 x (On, Off)."""
    sums = np.stack([np.einsum("ts,tsu->tu", m.astype(np.float32), z) for m in (on, off)], 2)
    n = np.stack([on.sum(1), off.sum(1)], 1).astype(float)

    def curves(c):
        S = np.stack([sums[c == k].sum(0) for k in range(1, 9)])
        N = np.stack([n[c == k].sum(0) for k in range(1, 9)])
        with np.errstate(invalid="ignore", divide="ignore"):
            f = (S / N[:, None]).transpose(1, 0, 2)
        best = np.argmax(np.nan_to_num(f.sum(2), nan=-np.inf), 1)
        shift = (best[:, None] + np.arange(8)) % 8
        return np.take_along_axis(f, shift[:, :, None], 1)
    true = curves(cue)
    zero = np.mean([curves(rng.permutation(cue)) for _ in range(null)], 0)
    return true, true - zero


def rm_anova(f):
    """Location x state interaction of a two-way repeated measures ANOVA; units x 8 x 2, no gaps."""
    n, a, b = f.shape
    g = f.mean()
    A, B, S = f.mean((0, 2)), f.mean((0, 1)), f.mean((1, 2))
    AB, AS, BS = f.mean(0), f.mean(2), f.mean(1)
    ss = n * ((AB - A[:, None] - B[None] + g) ** 2).sum()
    err = ((f - AB[None] - AS[:, :, None] - BS[:, None] + A[None, :, None] + B[None, None] + S[:, None, None] - g) ** 2).sum()
    d1, d2 = (a - 1) * (b - 1), (a - 1) * (b - 1) * (n - 1)
    F = (ss / d1) / (err / d2)
    return F, d1, d2, stats.f.sf(F, d1, d2)


def eta_squared(z, cue, m):
    """Per unit, share of the variance of single-trial means over the samples in m explained by cue."""
    n = m.sum(1)
    k = n > 0
    x = np.einsum("ts,tsu->tu", m[k].astype(np.float32), z[k]) / n[k, None]
    c = cue[k]
    tot = ((x - x.mean(0)) ** 2).sum(0)

    def eta(c):
        b = sum((c == g).sum() * (x[c == g].mean(0) - x.mean(0)) ** 2 for g in np.unique(c))
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(tot > 0, b / tot, np.nan)
    return eta, c


# ---------------------------------------------------------------- mixtures (edfig5)
CENTRES = np.arange(0.005, 1, 0.01)           # bmmPDF.m: densities at the centres of 0.01-wide bins


def _component(kind, p):
    """Density of one component at the bin centres and its derivatives by its two parameters. beta:
    mode and concentration, as bmmPDF.m; gauss: mean and log SD."""
    from scipy.special import betaln, digamma
    x = CENTRES
    if kind == "beta":
        w, c = p
        a, b = 1 + c * w, 1 + c * (1 - w)
        lx, l1 = np.log(x), np.log1p(-x)
        d = np.exp(c * w * lx + c * (1 - w) * l1 - betaln(a, b))
        dw = c * (lx - l1 - digamma(a) + digamma(b))
        dc = w * lx + (1 - w) * l1 - w * digamma(a) - (1 - w) * digamma(b) + digamma(a + b)
        return d, d * dw, d * dc
    m, ls = p
    s = np.exp(ls)
    u = (x - m) / s
    d = np.exp(-0.5 * u * u) / (s * np.sqrt(2 * np.pi))
    return d, d * u / s, d * (u * u - 1)


def fit_mixture(h, kind, two, shared, rng, starts=5):
    """Maximum likelihood on binned confidences h, best of five random starts (bmmFit.m). Parameters:
    first and second of component 1, the same of component 2, weight of component 1."""
    from scipy.optimize import minimize
    lo, hi = ((0, 0), (1, 400)) if kind == "beta" else ((-1, np.log(0.01)), (2, np.log(10)))
    slo, shi = ((0, 0), (1, 100)) if kind == "beta" else ((0, np.log(0.03)), (1, np.log(0.5)))
    keep = h > 0
    scale = h.sum()

    def cost(p):
        d1, a1, b1 = _component(kind, p[:2])
        if not two:
            f = d1 + 1e-300
            r = h / f
            return -(h[keep] @ np.log(f[keep])) / scale, -np.array([r @ a1, r @ b1]) / scale
        q = (p[2], p[1]) if shared else p[2:4]
        d2, a2, b2 = _component(kind, q)
        m = p[-1]
        f = m * d1 + (1 - m) * d2 + 1e-300
        r = h / f
        g = [m * (r @ a1), m * (r @ b1), (1 - m) * (r @ a2), (1 - m) * (r @ b2), r @ (d1 - d2)]
        if shared:
            g = [g[0], g[1] + g[3], g[2], g[4]]
        return -(h[keep] @ np.log(f[keep])) / scale, -np.array(g) / scale
    b = [(lo[0], hi[0]), (lo[1], hi[1])]
    sb = [(slo[0], shi[0]), (slo[1], shi[1])]
    if two:
        b += ([b[0]] if shared else b[:2]) + [(0, 1)]
        sb += ([sb[0]] if shared else sb[:2]) + [(0, 1)]
    best = None
    for _ in range(starts if two else 2):
        x0 = [rng.uniform(l, u) for l, u in sb]
        r = minimize(cost, x0, jac=True, method="L-BFGS-B", bounds=b, options={"maxiter": 500})
        if np.isfinite(r.fun) and (best is None or r.fun < best.fun):
            best = r
    p = best.x
    if shared:
        p = np.array([p[0], p[1], p[2], p[1], p[3]])
    return p


def loglik2(h, kind, p):
    f = _component(kind, p[:2])[0]
    if len(p) > 2:
        f = p[4] * f + (1 - p[4]) * _component(kind, p[2:4])[0]
    return h @ np.log2(f + 1e-300)


def mixture_gain(conf, cue, models, rng):
    """Cross-validated bits per trial of each two-component model over its one-component model, averaged
    over cue locations; conf: trials x delay samples. Four folds over trials."""
    gain = np.zeros((8, len(models)))
    for c in range(8):
        x = conf[cue == c + 1]
        hist = np.stack([np.bincount(np.clip((t * 100).astype(int), 0, 99), minlength=100) for t in x]).astype(float)
        fold = rng.permutation(np.arange(len(x)) % 4)
        for f in range(4):
            tr, te = hist[fold != f].sum(0), hist[fold == f].sum(0)
            one = {k: loglik2(te, k, fit_mixture(tr, k, False, False, rng)) for k in {m[0] for m in models}}
            for i, (k, shared) in enumerate(models):
                gain[c, i] += (loglik2(te, k, fit_mixture(tr, k, True, shared, rng)) - one[k]) / len(x)
    return gain.mean(0)


# ---------------------------------------------------------------- dPCA and single-unit ANOVA (edfig10)
def dpca(r, cue, ncomp):
    """dPCA of trial-averaged rates (units x 8 x samples), marginalisations cue, time and interaction,
    no regularisation (Kobak et al. 2016, the paper's ref. 50). Returns the share of variance explained
    by each marginalisation's components together, that of the leading components with their
    marginalisation (0 cue, 1 time, 2 interaction), and noise over trial-averaged variance."""
    psth = np.stack([r[cue == k].mean(0).T for k in range(1, 9)], 1).astype(float)
    psth -= psth.mean((1, 2), keepdims=True)
    time = np.broadcast_to(psth.mean(1, keepdims=True), psth.shape)
    loc = np.broadcast_to(psth.mean(2, keepdims=True), psth.shape)
    n = len(psth)
    X = psth.reshape(n, -1)
    total = (X ** 2).sum()
    inv = np.linalg.pinv(X, rcond=1e-6)
    share, comps = [], []
    for k, M in enumerate((loc, time, psth - time - loc)):
        C = M.reshape(n, -1) @ inv
        U, S, _ = np.linalg.svd(C @ X, full_matrices=False)
        q = min(ncomp, (S > 1e-6 * S[0]).sum())
        U = U[:, :q]
        D = U.T @ C
        Y = D @ X
        share.append(1 - ((X - U @ Y) ** 2).sum() / total)
        for i in range(q):
            comps.append((1 - ((X - np.outer(U[:, i], Y[i])) ** 2).sum() / total, k))
    comps.sort(reverse=True)
    noise = np.mean([r[cue == k].var(0, ddof=1).sum() for k in range(1, 9)])
    return np.array(share), comps[:3], noise / (total / 8)


def cue_time_anova(r, cue):
    """P per unit for cue, time and interaction; r: trials x time steps x units, single trials. Every
    trial has every time step, so the sums of squares are orthogonal."""
    ntr, nt, _ = r.shape
    g = r.mean((0, 1))
    cell = np.stack([r[cue == k].mean(0) for k in range(1, 9)])
    n = np.array([(cue == k).sum() for k in range(1, 9)])[:, None, None]
    A, T = cell.mean(1, keepdims=True), r.mean(0)[None]
    ss = [(n * nt * (A - g) ** 2).sum((0, 1)), ntr * ((T - g) ** 2).sum((0, 1)), (n * (cell - A - T + g) ** 2).sum((0, 1))]
    err = sum(((r[cue == k + 1] - cell[k]) ** 2).sum((0, 1)) for k in range(8))
    d2 = ntr * nt - 8 * nt
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.stack([np.nan_to_num(stats.f.sf((s / d) / (err / d2), d, d2), nan=1.0) for s, d in zip(ss, (7, nt - 1, 7 * (nt - 1)))])


def averaged_anova(r, cue):
    """Reading (b): trial-averaged rates, 8 locations x time steps, with time as a linear regressor."""
    y = np.stack([r[cue == k].mean(0) for k in range(1, 9)]).reshape(-1, r.shape[2]).astype(float)
    nt = r.shape[1]
    t = np.tile(np.arange(nt) - (nt - 1) / 2, 8)
    G = np.repeat(np.eye(8), nt, 0)
    fits = [np.ones((len(t), 1)), G, np.c_[G, t], np.c_[G, G * t[:, None]]]
    rss = [((y - m @ np.linalg.lstsq(m, y, rcond=None)[0]) ** 2).sum(0) for m in fits]
    d2 = len(t) - 16
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.stack([np.nan_to_num(stats.f.sf(((rss[i] - rss[i + 1]) / d) / (rss[3] / d2), d, d2), nan=1.0)
                         for i, d in enumerate((7, 1, 7))])


def cluster_test(x, rng, nperm=5000, thr=1.96):
    """Cluster-mass test over sessions (x: sessions x samples, or sessions x samples x samples) with sign
    flips; a point is a candidate when mean / SEM is above thr. Returns the map of cluster P-values."""
    from scipy.ndimage import label
    n = len(x)
    flat = x.reshape(n, -1)
    sq = (flat ** 2).sum(0)

    def stat(s):
        m = s @ flat / n
        return m / np.sqrt(np.maximum(sq / n - m * m, 1e-12) / (n - 1))
    def mass(t):
        t = t.reshape(x.shape[1:])
        lab, k = label(t > thr)
        return lab, np.bincount(lab.ravel(), np.where(lab > 0, t, 0).ravel(), k + 1)[1:]
    null = np.array([max(mass(stat(rng.choice([-1.0, 1.0], n)))[1], default=0) for _ in range(nperm)])
    lab, m = mass(stat(np.ones(n)))
    p = np.r_[1.0, [(1 + (null >= v).sum()) / (nperm + 1) for v in m]]
    return p[lab]
