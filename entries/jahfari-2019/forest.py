"""Random forest classifier after Breiman, following R's randomForest (M6 to M8 of
claims/jahfari-2019.yaml), compiled with numba because R cannot be locked in this environment.

The parts of randomForest the paper's scripts use are kept: Gini splits on `mtry` variables drawn without
replacement at each node, trees grown until pure (nodesize 1), a categorical predictor split on any
subset of its levels (for two classes the best subset is found by ordering the levels by class share),
a class-stratified draw with replacement of `sampsize` rows per class for each tree, majority votes,
out-of-bag (OOB) votes, and permutation importance on the OOB rows (mean over trees of the fall in accuracy,
not divided by its standard error: importance(scale = F, type = 1)).
"""
import numpy as np
from numba import njit, prange


@njit(cache=False)
def _tree(X, cat, y, order, w, mtry, nmax, feat, thr, left, right, lab, catset, seed):
    """Grow one tree on rows with weight w > 0. X is rows x variables; order holds each variable's sorted rows."""
    np.random.seed(seed)
    n, p = X.shape
    m = 0
    for i in range(n):
        if w[i] > 0:
            m += 1
    idx = np.empty((p, m), np.int32)
    for j in range(p):
        k = 0
        for q in range(n):
            i = order[j, q]
            if w[i] > 0:
                idx[j, k] = i
                k += 1
    tmp = np.empty(m, np.int32)
    go = np.zeros(n, np.uint8)
    start = np.zeros(nmax, np.int32)
    end = np.zeros(nmax, np.int32)
    end[0] = m
    nn = 1
    node = 0
    var = np.arange(p)
    cw0 = np.empty(64); cw1 = np.empty(64)
    while node < nn:
        a, b = start[node], end[node]
        n0 = 0.0; n1 = 0.0
        for q in range(a, b):
            i = idx[0, q]
            if y[i] == 0:
                n0 += w[i]
            else:
                n1 += w[i]
        feat[node] = -1
        lab[node] = 1 if n1 > n0 else (0 if n0 > n1 else np.random.randint(0, 2))
        if n0 > 0 and n1 > 0 and b - a > 1:
            tot = n0 + n1
            best = (n0 * n0 + n1 * n1) / tot + 1e-9
            bj = -1; bt = 0.0; bs = np.uint64(0)
            for r in range(mtry):
                s = r + np.random.randint(0, p - r)
                var[r], var[s] = var[s], var[r]
                j = var[r]
                if cat[j] == 0:
                    l0 = 0.0; l1 = 0.0
                    for q in range(a, b - 1):
                        i = idx[j, q]
                        if y[i] == 0:
                            l0 += w[i]
                        else:
                            l1 += w[i]
                        x0 = X[i, j]; x1 = X[idx[j, q + 1], j]
                        if x0 < x1:
                            nl = l0 + l1; r0 = n0 - l0; r1 = n1 - l1
                            c = (l0 * l0 + l1 * l1) / nl + (r0 * r0 + r1 * r1) / (tot - nl)
                            if c > best:
                                best = c; bj = j; bt = 0.5 * (x0 + x1)
                else:
                    L = cat[j]
                    cw0[:L] = 0; cw1[:L] = 0
                    for q in range(a, b):
                        i = idx[j, q]
                        if y[i] == 0:
                            cw0[int(X[i, j])] += w[i]
                        else:
                            cw1[int(X[i, j])] += w[i]
                    share = np.empty(L)
                    for v in range(L):
                        t = cw0[v] + cw1[v]
                        share[v] = cw1[v] / t if t > 0 else 2.0
                    o = np.argsort(share)
                    l0 = 0.0; l1 = 0.0; bits = np.uint64(0)
                    for v in range(L - 1):
                        z = o[v]
                        if share[z] > 1.5 or share[o[v + 1]] > 1.5:
                            break
                        l0 += cw0[z]; l1 += cw1[z]; bits |= np.uint64(1) << np.uint64(z)
                        nl = l0 + l1; r0 = n0 - l0; r1 = n1 - l1
                        c = (l0 * l0 + l1 * l1) / nl + (r0 * r0 + r1 * r1) / (tot - nl)
                        if c > best:
                            best = c; bj = j; bs = bits
            if bj >= 0:
                nl = 0
                for q in range(a, b):
                    i = idx[bj, q]
                    if cat[bj] == 0:
                        g = X[i, bj] <= bt
                    else:
                        g = ((bs >> np.uint64(int(X[i, bj]))) & np.uint64(1)) == 1
                    go[i] = g
                    nl += g
                for j in range(p):
                    u = a; k = 0
                    for q in range(a, b):
                        i = idx[j, q]
                        if go[i]:
                            idx[j, u] = i; u += 1
                        else:
                            tmp[k] = i; k += 1
                    for q in range(k):
                        idx[j, u + q] = tmp[q]
                feat[node] = bj; thr[node] = bt; catset[node] = bs
                left[node] = nn; right[node] = nn + 1
                start[nn] = a; end[nn] = a + nl
                start[nn + 1] = a + nl; end[nn + 1] = b
                nn += 2
        node += 1
    return nn


@njit(cache=False)
def _predict(X, i, cat, feat, thr, left, right, lab, catset, pj, pv, k=0):
    """Class of row i; variable pj (if >= 0) is read as pv instead of its own value. k is the node to start from."""
    while feat[k] >= 0:
        j = feat[k]
        v = pv if j == pj else X[i, j]
        if cat[j] == 0:
            g = v <= thr[k]
        else:
            g = ((catset[k] >> np.uint64(int(v))) & np.uint64(1)) == 1
        k = left[k] if g else right[k]
    return lab[k]


@njit(cache=False)
def _first_use(X, i, cat, feat, thr, left, right, lab, catset, first):
    """Class of row i. first[j] becomes the first node on its path that splits on variable j, or -1: above that node
    a permuted value of j changes nothing, so the importance loop starts there (same result, less work)."""
    first[:] = -1
    k = 0
    while feat[k] >= 0:
        j = feat[k]
        if first[j] < 0:
            first[j] = k
        if cat[j] == 0:
            g = X[i, j] <= thr[k]
        else:
            g = ((catset[k] >> np.uint64(int(X[i, j]))) & np.uint64(1)) == 1
        k = left[k] if g else right[k]
    return lab[k]


@njit(parallel=True, cache=False)
def _forest(X, cat, y, order, Xt, ntree, mtry, samp, seeds, importance):
    n, p = X.shape
    nt = Xt.shape[0]
    r0 = np.nonzero(y == 0)[0]; r1 = np.nonzero(y == 1)[0]
    B = 16
    vt = np.zeros((B, nt)); oob1 = np.zeros((B, n)); oobn = np.zeros((B, n))
    imp = np.zeros((ntree, p))
    for blk in prange(B):
        nmax = 4 * samp + 4
        feat = np.empty(nmax, np.int32); thr = np.empty(nmax); left = np.empty(nmax, np.int32)
        right = np.empty(nmax, np.int32); lab = np.empty(nmax, np.int8); cs = np.empty(nmax, np.uint64)
        for t in range(blk, ntree, B):
            np.random.seed(seeds[t])
            w = np.zeros(n)
            for _ in range(samp):
                w[r0[np.random.randint(0, len(r0))]] += 1
                w[r1[np.random.randint(0, len(r1))]] += 1
            _tree(X, cat, y, order, w, mtry, nmax, feat, thr, left, right, lab, cs, seeds[t] + 1)
            for i in range(nt):
                vt[blk, i] += _predict(Xt, i, cat, feat, thr, left, right, lab, cs, -1, 0.0)
            oob = np.nonzero(w == 0)[0]
            ok = 0
            first = np.empty((len(oob), p), np.int32); own = np.empty(len(oob), np.int64)
            for q in range(len(oob)):
                i = oob[q]
                c = _first_use(X, i, cat, feat, thr, left, right, lab, cs, first[q]); own[q] = c
                oob1[blk, i] += c; oobn[blk, i] += 1
                ok += c == y[i]
            if importance:
                for j in range(p):
                    pm = np.random.permutation(oob)
                    k2 = 0
                    for q in range(len(oob)):
                        c = own[q]
                        if first[q, j] >= 0:
                            c = _predict(X, oob[q], cat, feat, thr, left, right, lab, cs, j, X[pm[q], j], first[q, j])
                        k2 += c == y[oob[q]]
                    imp[t, j] = (ok - k2) / len(oob)
    a = np.zeros(nt); b = np.zeros(n); c = np.zeros(n)
    for k in range(B):
        a += vt[k]; b += oob1[k]; c += oobn[k]
    return a / ntree, b / np.maximum(c, 1), imp


def auc(score, y):
    """Area under the ROC curve (rank form)."""
    from scipy.stats import rankdata
    r = rankdata(score); n1 = (y == 1).sum(); n0 = (y == 0).sum()
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


def fit(Xtr, ytr, Xte, yte, cat, seed, ntree=2000, mtry=5, importance=True):
    """One forest. cat: number of levels of each variable (0 = numeric). y is 1 for optimal choices.
    sampsize is the size of the rarer class minus one, for both classes (M7)."""
    Xtr = np.asarray(Xtr, np.float64); Xte = np.asarray(Xte, np.float64)
    ytr = np.asarray(ytr, np.int64); yte = np.asarray(yte, np.int64)
    order = np.argsort(Xtr, axis=0, kind="stable").T.astype(np.int32)
    samp = int(min((ytr == 0).sum(), (ytr == 1).sum()) - 1)
    seeds = np.random.default_rng(seed).integers(1, 2 ** 31 - 2, ntree)
    vte, voob, imp = _forest(Xtr, np.asarray(cat, np.int64), ytr, order, Xte, ntree, min(mtry, Xtr.shape[1]),
                             samp, seeds, importance)
    return dict(acc=100 * float(((vte > 0.5) == yte).mean()), auc=auc(vte, yte), vote=vte,
                oob_err=100 * float(((voob > 0.5) != ytr).mean()), auc_oob=auc(voob, ytr),
                imp=imp.mean(0), imp_z=imp.mean(0) / (imp.std(0, ddof=1) / np.sqrt(ntree) + 1e-15))


# ---------------------------------------------------------------- the paper's evaluations

REGIONS = ["Caudate", "Putamen", "Accumbens", "FFA", "OC", "vmPFC", "M1", "DLPFC", "preSMA"]
DORSAL = ["Putamen", "Caudate"]
REMOVED = {"no FFA": ["FFA"], "no FFA, OC": ["FFA", "OC"], "no putamen": ["Putamen"],
           "no putamen, caudate": DORSAL}                      # figs5a-removal-no-effect
SETS = {"striatal": ["Putamen", "Caudate", "Accumbens"], "frontal": ["vmPFC", "M1", "DLPFC", "preSMA"],
        "perceptual": ["FFA", "OC"]}                           # figs5b-isolated-sets-lower


def split(n, seed, share=1 / 3):
    """Shuffled rows, a share held out for validation (M7)."""
    o = np.random.default_rng(seed).permutation(n)
    k = int(np.floor(share * n))
    return o[k:], o[:k]


def table(df, regions, sign=True, base=True, extra=None):
    """Predictor matrix: subject_id and Trial Sign as categories, then the regions."""
    cols, cat = [], []
    if base:
        c = np.unique(df.subject_id.values, return_inverse=True)
        cols.append(c[1]); cat.append(len(c[0]))
        if sign:
            cols.append(df.sign_code.values); cat.append(3)
    nb = len(cols)
    cols += [df[r].values for r in regions]; cat += [0] * len(regions)
    if extra is not None:
        cols.append(extra); cat.append(0)
    return np.stack(cols, 1).astype(float), np.array(cat), nb


def run(df, tr, te, seeds, regions=REGIONS, sign=True, base=True, mtry=5, importance=True, dummy=False,
        ntree=2000):
    """Several forests on one split. Returns one row per forest, the regions' importances and the votes."""
    rows, imps, impz, votes = [], [], [], []
    y = df.y.values
    for s in seeds:
        ex = np.random.default_rng(s + 1).standard_normal(len(df)) if dummy else None
        X, cat, nb = table(df, regions, sign, base, ex)
        m = int(np.sqrt(X.shape[1])) if mtry is None else mtry
        r = fit(X[tr], y[tr], X[te], y[te], cat, s, ntree, m, importance)
        rows.append([r["acc"], r["auc"], r["oob_err"], r["auc_oob"]])
        imps.append(r["imp"][nb:]); impz.append(r["imp_z"][nb:]); votes.append(r["vote"])
    return np.array(rows), np.array(imps), np.array(impz), np.array(votes)


def ranking(imps, names, how="mean"):
    """Region order: by the first forest ("one", O6 a), the mean over forests, or the most frequent region at
    each rank among those not placed yet ("frequent", O6 b, RF_eval.R)."""
    if how == "one":
        return [names[i] for i in np.argsort(-imps[0])]
    if how == "mean":
        return [names[i] for i in np.argsort(-imps.mean(0))]
    O = np.argsort(-imps, axis=1); out = []
    for k in range(len(names)):
        c = np.bincount(O[:, k], minlength=len(names)).astype(float) + 1e-3 * imps.mean(0) / np.abs(imps).max()
        c[out] = -1
        out.append(int(np.argmax(c)))
    return [names[i] for i in out]
