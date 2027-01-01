"""A random forest like MATLAB's TreeBagger, compiled, with the paper's cross-validation around it.

From the paper (Methods, Multivariate Pattern Classification) and its code
(Pap_Classification_of_channels_usampling_pooled_trials_epchs.m): 50 trees, k-fold cross-validation with
class-stratified folds, the smaller class repeated to equal size in the training folds only, training and
test folds z-scored apart, AUC averaged over folds, and the contribution of a feature taken as
OOBPermutedPredictorDeltaError averaged over folds. From TreeBagger's documented defaults for
classification: bootstrap of the full training size, sqrt(p) features tried per split (9 of 78), Gini
impurity, leaves of one observation. Features that are undefined (nan) are set to the fold mean.
"""
import numpy as np
from numba import njit, prange

N_TREES = 50


@njit(cache=True)
def _tree(X, y, w, order, mtry, feat, thr, left, right, prob):
    """Grow one tree on rows with weight w > 0; order[j] sorts column j. Returns the node count."""
    n, p = X.shape
    idx = np.nonzero(w > 0)[0]
    node_of = np.full(n, -1)
    node_of[idx] = 0
    start, stop = np.zeros(2 * n + 1, np.int64), np.zeros(2 * n + 1, np.int64)
    stop[0] = idx.size
    cols = np.arange(p)
    count, cur = 1, 0
    while cur < count:
        a, b = start[cur], stop[cur]
        W = W1 = 0.0
        for k in range(a, b):
            W += w[idx[k]]
            W1 += w[idx[k]] * y[idx[k]]
        prob[cur] = W1 / W
        feat[cur] = -1
        if W1 > 0 and W1 < W:
            best, bf, bt = W1 * W1 / W + (W - W1) ** 2 / W + 1e-12, -1, 0.0
            m = b - a
            for t in range(mtry):
                r = t + int(np.random.random() * (p - t))
                cols[t], cols[r] = cols[r], cols[t]
                j = cols[t]
                if m * 8 < n:
                    sub = idx[a:b]
                    seq = sub[np.argsort(X[sub, j])]
                else:
                    seq = order[j]
                L = L1 = 0.0
                prev = np.nan
                for i in seq:
                    if node_of[i] != cur:
                        continue
                    v = X[i, j]
                    if L > 0 and v > prev:
                        R, R1 = W - L, W1 - L1
                        s = (L1 * L1 + (L - L1) ** 2) / L + (R1 * R1 + (R - R1) ** 2) / R
                        if s > best:
                            best, bf, bt = s, j, 0.5 * (v + prev)
                            if bt >= v:
                                bt = prev
                    L += w[i]
                    L1 += w[i] * y[i]
                    prev = v
            if bf >= 0:
                lo, hi = a, b - 1
                while lo <= hi:
                    if X[idx[lo], bf] <= bt:
                        lo += 1
                    else:
                        idx[lo], idx[hi] = idx[hi], idx[lo]
                        hi -= 1
                feat[cur], thr[cur], left[cur], right[cur] = bf, bt, count, count + 1
                start[count], stop[count] = a, lo
                start[count + 1], stop[count + 1] = lo, b
                for k in range(a, lo):
                    node_of[idx[k]] = count
                for k in range(lo, b):
                    node_of[idx[k]] = count + 1
                count += 2
        cur += 1
    return count


@njit(cache=True)
def _walk(X, i, feat, thr, left, right, swap=-1, val=0.0):
    k = 0
    while feat[k] >= 0:
        v = val if feat[k] == swap else X[i, feat[k]]
        k = left[k] if v <= thr[k] else right[k]
    return k


@njit(cache=True)
def _forest(X, y, mult, Xt, mtry, importance):
    """mult[i]: copies of row i after up-sampling. Returns test scores and feature contributions."""
    n, p = X.shape
    up = np.repeat(np.arange(n), mult)
    N = up.size
    order = np.empty((p, n), np.int64)
    for j in range(p):
        order[j] = np.argsort(X[:, j])
    feat, left, right = np.empty(2 * n + 1, np.int64), np.empty(2 * n + 1, np.int64), np.empty(2 * n + 1, np.int64)
    thr, prob = np.empty(2 * n + 1), np.empty(2 * n + 1)
    score = np.zeros(Xt.shape[0])
    d1, d2 = np.zeros(p), np.zeros(p)
    for _ in range(N_TREES):
        w = np.zeros(n)
        inbag = np.zeros(N, np.bool_)
        for _k in range(N):
            r = int(np.random.random() * N)
            inbag[r] = True
            w[up[r]] += 1
        m = _tree(X, y, w, order, mtry, feat, thr, left, right, prob)
        for i in range(Xt.shape[0]):
            score[i] += prob[_walk(Xt, i, feat, thr, left, right)] / N_TREES
        if importance:
            oob = up[~inbag]
            if oob.size == 0:
                continue
            base = 0.0
            for i in oob:
                base += (prob[_walk(X, i, feat, thr, left, right)] > 0.5) != (y[i] > 0.5)
            used = np.zeros(p, np.bool_)
            for k in range(m):
                if feat[k] >= 0:
                    used[feat[k]] = True
            for j in range(p):
                if used[j]:
                    q = oob[np.random.permutation(oob.size)]
                    e = 0.0
                    for k in range(oob.size):
                        z = _walk(X, oob[k], feat, thr, left, right, j, X[q[k], j])
                        e += (prob[z] > 0.5) != (y[oob[k]] > 0.5)
                    d = (e - base) / oob.size
                    d1[j] += d
                    d2[j] += d * d
    imp = np.zeros(p)
    for j in range(p):
        mean = d1[j] / N_TREES
        var = (d2[j] - N_TREES * mean * mean) / (N_TREES - 1)
        if var > 0:
            imp[j] = mean / np.sqrt(var)
    return score, imp


@njit(cache=True)
def _auc(s, y):
    """Area under the ROC curve, ties counted half; nan without both classes."""
    num = n1 = n0 = 0.0
    for i in range(y.size):
        if y[i] > 0.5:
            n1 += 1
            for j in range(y.size):
                if y[j] < 0.5:
                    num += 1.0 if s[i] > s[j] else (0.5 if s[i] == s[j] else 0.0)
        else:
            n0 += 1
    return num / (n1 * n0) if n1 * n0 > 0 else np.nan


@njit(cache=True)
def _zscore(X):
    Z = np.empty_like(X)
    for j in range(X.shape[1]):
        m = s = c = 0.0
        for i in range(X.shape[0]):
            if np.isfinite(X[i, j]):
                m += X[i, j]
                c += 1
        m = m / c if c else 0.0
        for i in range(X.shape[0]):
            if np.isfinite(X[i, j]):
                s += (X[i, j] - m) ** 2
        s = np.sqrt(s / (c - 1)) if c > 1 else 0.0
        for i in range(X.shape[0]):
            Z[i, j] = (X[i, j] - m) / s if s > 0 and np.isfinite(X[i, j]) else 0.0
    return Z


@njit(cache=True)
def _cv(X, y, unit, k, importance):
    """One k-fold run. unit[i] >= 0 assigns rows with the same value to one fold (folds by contact)."""
    n, p = X.shape
    nu = unit.max() + 1
    uy = np.zeros(nu)
    for i in range(n):
        uy[unit[i]] = y[i]
    fold_u = np.empty(nu, np.int64)
    c = int(np.random.random() * k)
    for cls in (0.0, 1.0):                       # stratified: each class dealt out over the folds
        u = np.nonzero(uy == cls)[0]
        for i in np.random.permutation(u.size):
            fold_u[u[i]] = c % k
            c += 1
    fold = fold_u[unit]
    a1 = a2 = m = 0.0
    last = np.nan
    imp, mi = np.zeros(p), 0
    for f in range(k):
        tr, te = np.nonzero(fold != f)[0], np.nonzero(fold == f)[0]
        ytr = y[tr]
        n1 = int(ytr.sum())
        n0 = tr.size - n1
        if n1 == 0 or n0 == 0 or te.size == 0:
            continue
        small = 1.0 if n1 < n0 else 0.0
        big, sm = max(n0, n1), min(n0, n1)
        mult = np.ones(tr.size, np.int64)        # repeat the smaller class in order, cut to size
        if n0 != n1:
            r = 0
            for i in range(tr.size):
                if ytr[i] == small:
                    mult[i] = big // sm + (1 if r < big % sm else 0)
                    r += 1
        both = np.repeat(np.arange(tr.size), mult)
        Xtr = X[tr]
        M, S = np.zeros(p), np.zeros(p)
        for j in range(p):                       # z-score with the up-sampled rows, as the code does
            v = Xtr[both, j]
            v = v[np.isfinite(v)]
            if v.size > 1:
                M[j], S[j] = v.mean(), v.std() * np.sqrt(v.size / (v.size - 1))
        Z = np.zeros_like(Xtr)
        for i in range(tr.size):
            for j in range(p):
                if S[j] > 0 and np.isfinite(Xtr[i, j]):
                    Z[i, j] = (Xtr[i, j] - M[j]) / S[j]
        s, im = _forest(Z, ytr, mult, _zscore(X[te]), int(np.ceil(np.sqrt(p))), importance)
        imp += im
        mi += 1
        a = _auc(s, y[te])
        last = _auc((s > 0.5).astype(np.float64), y[te])
        if np.isfinite(a):
            a1 += last
            a2 += a
            m += 1
    if m == 0:
        return np.nan, np.nan, np.nan, imp * np.nan
    return a1 / m, a2 / m, last, imp / mi


@njit(cache=True, parallel=True)
def _many(Xs, ys, units, labels, which, seeds, shuffle, k, importance):
    R = seeds.size
    out, imp = np.empty((R, 3)), np.empty((R, Xs.shape[2]))
    for r in prange(R):
        np.random.seed(seeds[r])
        d = which[r]
        y, u = ys[d].copy(), units[d]
        if shuffle[r]:                           # shuffle labels over rows, or over whole contacts
            g = labels[d]
            nu = g.max() + 1
            q = np.random.permutation(nu)
            uy = np.zeros(nu)
            for i in range(g.size):
                uy[g[i]] = y[i]
            for i in range(g.size):
                y[i] = uy[q[g[i]]]
        out[r, 0], out[r, 1], out[r, 2], imp[r] = _cv(Xs[d], y, u, k, importance and not shuffle[r])
    return out, imp


def classify(Xs, ys, rng, repeats=1, shuffles=1, k=10, units=None, importance=False, label_units=None):
    """Cross-validate every data set of Xs (draws, rows, features).

    units: rows that share a value share a fold. label_units: rows that share a value share a shuffled label;
    by default the same as units.

    Returns AUCs for true labels (draws, repeats, 3) and shuffled labels (draws, shuffles, 3): from
    predicted classes, from class scores, and from predicted classes in the last fold alone; and the contributions (draws, features) averaged over repeats.
    """
    Xs, ys = np.ascontiguousarray(Xs, np.float64), np.ascontiguousarray(ys, np.float64)
    D, n, _ = Xs.shape
    units = np.tile(np.arange(n), (D, 1)) if units is None else np.ascontiguousarray(units, np.int64)
    labels = units if label_units is None else np.ascontiguousarray(label_units, np.int64)
    which = np.repeat(np.arange(D), repeats + shuffles)
    shuf = np.tile(np.r_[np.zeros(repeats, bool), np.ones(shuffles, bool)], D)
    a, im = _many(Xs, ys, units, labels, which, rng.integers(0, 2 ** 31, which.size), shuf, k, importance)
    a = a.reshape(D, repeats + shuffles, 3)
    im = im.reshape(D, repeats + shuffles, -1)[:, :repeats]
    return a[:, :repeats], a[:, repeats:], im.mean(1)
