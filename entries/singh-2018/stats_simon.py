"""Statistics for the Singh et al. (2018) entry: ANOVA, cluster test, classifiers.

Sources are given in the docstrings; "script" is code/Scripts used in manuscript/ of the dataset.
"""
from __future__ import annotations

import zlib

import numpy as np
from scipy import ndimage, stats

PAPER = "singh-2018"


def seed_of(claim, shift=0):
    """The claim's seed (docs/protocol.md, Author, step 3)."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + shift


def anova(a, b):
    """2 x 2 mixed ANOVA (anova_rm.m): a and b are participants x 2 conditions of two groups.
    Condition effects use the unweighted mean of the groups, which is anova_rm's when n is equal."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    na, nb = len(a), len(b); df = na + nb - 2
    def two(x, y):
        v = (((x - x.mean()) ** 2).sum() + ((y - y.mean()) ** 2).sum()) / df
        return v, v * (1 / na + 1 / nb)
    ma, mb, da, db = a.mean(1), b.mean(1), a[:, 1] - a[:, 0], b[:, 1] - b[:, 0]
    vg, sg = two(ma, mb); vd, sd = two(da, db)
    F = dict(group=(ma.mean() - mb.mean()) ** 2 / sg,
             condition=((da.mean() + db.mean()) / 2) ** 2 / (sd / 4),
             interaction=(da.mean() - db.mean()) ** 2 / sd)
    return dict(df=df, means=np.array([a.mean(0), b.mean(0)]),
                **{k: (v, float(stats.f.sf(v, 1, df))) for k, v in F.items()},
                eta={k: v / (v + df) for k, v in F.items()})


def anova_within(a, b):
    """2 x 2 ANOVA with both factors within participants (rows of a and b are the same people)."""
    a, b = np.asarray(a, float), np.asarray(b, float); n = len(a)
    c = dict(group=a.mean(1) - b.mean(1),
             condition=(a[:, 1] - a[:, 0] + b[:, 1] - b[:, 0]) / 2,
             interaction=(a[:, 1] - a[:, 0]) - (b[:, 1] - b[:, 0]))
    out = {}
    for k, d in c.items():
        t, p = stats.ttest_1samp(d, 0); out[k] = (float(t ** 2), float(p))
    return dict(df=n - 1, means=np.array([a.mean(0), b.mean(0)]), **out)


def found(p):
    """Rule of the claims file's header: an effect counts as found when p rounds to 0.05 or less."""
    return round(float(p), 2) <= 0.05


def fmt(r):
    s = "  ".join(f"{k} F={r[k][0]:.2f} p={r[k][1]:.4f}" for k in ("condition", "group", "interaction"))
    m = np.round(r["means"], 2)
    return f"{s}  means {m[0]} {m[1]} (df 1,{r['df']})"


# ------------------------------------------------------------------ cluster test
_EIGHT = np.ones((3, 3), int)


def _tmaps(X, G):
    """Two-sample t maps for many labelings. X participants x points, G labelings x participants."""
    n1 = G.sum(1, keepdims=True); n2 = G.shape[1] - n1
    s = X.sum(0); q = (X ** 2).sum(0)
    a = G @ X; m1 = a / n1; m2 = (s - a) / n2
    v = (q - n1 * m1 ** 2 - n2 * m2 ** 2) / (G.shape[1] - 2)
    return (m1 - m2) / np.sqrt(v * (1 / n1 + 1 / n2))


def _tpaired(D, S):
    """Paired t maps when the sign of each participant's difference is set by S (labelings x n)."""
    n = len(D); m = (S @ D) / n
    return m / np.sqrt(((D ** 2).sum(0) / n - m ** 2) / (n - 1))


def _masses(t, crit):
    lab, n = ndimage.label(np.abs(t) >= crit, _EIGHT)
    return lab, (ndimage.sum_labels(np.abs(t), lab, np.arange(1, n + 1)) if n else np.zeros(0))


def cluster_test(A, B, kind="between", labels="all", n_perm=1000, seed=0):
    """Cluster mass test of maps (participants x frequency x time), A minus B.

    Run_Thresh_2D.m: pointwise two-tailed t at 0.05, 8-connected clusters whatever their sign, mass
    the sum of |t|, threshold the 95th percentile of the largest mass over 1000 permutations.
    kind 'between': labels are permuted over participants. kind 'within': labels='swap' swaps
    conditions within participants. labels='script' shuffles over the first 50 rows of A then B, 25
    and 25, as the script does (for 'within', then pairing the rows as they come)."""
    rng = np.random.default_rng(seed)
    shp = A.shape[1:]; X = np.concatenate([A, B]).reshape(len(A) + len(B), -1).astype("f8")
    n1 = len(A); null = np.zeros(n_perm)
    if kind == "between":
        t0 = _tmaps(X, np.r_[np.ones(n1), np.zeros(len(B))][None])[0]
        Y = X[:50] if labels == "script" else X
        k = 25 if labels == "script" else n1; crit = stats.t.isf(.025, len(Y) - 2)
        crit0 = stats.t.isf(.025, len(X) - 2)
    else:
        D = X[:n1] - X[n1:]
        t0 = _tpaired(D, np.ones((1, n1)))[0]; crit0 = stats.t.isf(.025, n1 - 1)
        crit = stats.t.isf(.025, 24) if labels == "script" else crit0
    for s in range(0, n_perm, 50):
        m = min(50, n_perm - s)
        if kind == "between":
            G = np.zeros((m, len(Y)))
            for g in G:
                g[rng.permutation(len(Y))[:k]] = 1
            T = _tmaps(Y, G)
        elif labels == "swap":
            T = _tpaired(D, rng.choice([-1., 1.], (m, n1)))
        else:
            T = []
            for _ in range(m):
                g = np.zeros(50, bool); g[rng.permutation(50)[:25]] = True
                T.append(_tpaired(X[:50][g] - X[:50][~g], np.ones((1, 25)))[0])
        for j, t in enumerate(T):
            ms = _masses(t.reshape(shp), crit)[1]
            null[s + j] = ms.max() if len(ms) else 0
    thr = np.sort(null)[n_perm - 1 - int(.05 * n_perm)]
    lab, mass = _masses(t0.reshape(shp), crit0)
    return dict(t=t0.reshape(shp), labels=lab, mass=mass, threshold=thr,
                p=np.array([(null >= x).mean() for x in mass]))


def describe(res, frex, tms, bands=(("theta", 4, 8), ("alpha", 9, 12)), after=0, top=4):
    """Significant clusters: sign, extent, and how many of their points lie in each band from
    `after` ms on. A cluster can mix signs, as the script joins points whatever the sign, so points
    are counted by sign. Returns (rows, {band: (points A > B, points A < B)})."""
    tot = {b[0]: [0, 0] for b in bands}; rows = []
    order = np.argsort(-res["mass"])
    for i in order:
        sig = res["mass"][i] > res["threshold"]
        if not sig and len(rows) >= top:
            break
        m = res["labels"] == i + 1; f, t = np.nonzero(m)
        r = dict(mass=round(float(res["mass"][i]), 1), p=float(res["p"][i]), significant=bool(sig),
                 points=int(m.sum()), positive=round(float((res["t"][m] > 0).mean()), 2),
                 hz=(round(float(frex[f.min()]), 1), round(float(frex[f.max()]), 1)),
                 ms=(int(tms[t.min()]), int(tms[t.max()])))
        if sig:
            for nm, lo, hi in bands:
                b = m & ((frex >= lo) & (frex <= hi))[:, None] & (tms >= after)[None]
                tot[nm][0] += int((b & (res["t"] > 0)).sum()); tot[nm][1] += int((b & (res["t"] < 0)).sum())
        if sig or len(rows) < 1:
            rows.append(r)
    return rows, {k: tuple(v) for k, v in tot.items()}


def _job(a):
    A, B, kw = a
    return cluster_test(A, B, **kw)


def cluster_many(jobs, workers=4):
    """cluster_test over a list of (A, B, keyword arguments), in parallel processes."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        return list(ex.map(_job, jobs))


# ------------------------------------------------------------------ classifiers
def _svm(xt, yt, xv, yv, xs):
    from sklearn.svm import SVC
    return SVC(kernel="linear", C=1.0).fit(xt, yt).predict(xs)


def _lasso(xt, yt, xv, yv, xs):
    """lasso defaults of MATLAB: 100 penalties down to 1e-4 of the largest. Class 1 when the weighted
    sum without the intercept is above 0. The penalty is the first, from small to large, with the best
    accuracy on the validation set (Classify_Scalars_LASSO.m)."""
    from sklearn.linear_model import lasso_path
    y = yt - yt.mean(); top = np.abs(xt.T @ y).max() / len(y)
    al = np.geomspace(top, top * 1e-4, 100)
    B = lasso_path(xt, y, alphas=al)[1][:, ::-1]             # ascending penalty
    acc = ((xv @ B > 0) == (yv[:, None] == 1)).mean(0)
    return (xs @ B[:, int(np.argmax(acc))] > 0).astype(int)


def classify(pd_x, ctl_x, seed, reps=500, held=1, method="svm", pairs=None):
    """Percent of patients and of controls classified correctly, over random hold-outs of `held` from
    each group (Classify_Scalars_SVM.m). LASSO also holds out a validation set as large as the test set.
    pairs: index of each patient's matched control; then every pair is held out once."""
    rng = np.random.default_rng(seed)
    P, C = np.asarray(pd_x, float), np.asarray(ctl_x, float)
    P = P.reshape(len(P), -1); C = C.reshape(len(C), -1); n = len(P)
    assert len(C) == n
    f = _svm if method == "svm" else _lasso; hit = np.zeros(2); tot = 0
    for r in range(n if pairs is not None else reps):
        if pairs is not None:
            a = np.r_[r, rng.permutation(np.setdiff1d(np.arange(n), [r]))]; b = np.asarray(pairs)[a]
        else:
            a, b = rng.permutation(n), rng.permutation(n)
        s, v = (a[:held], b[:held]), (a[held:2 * held], b[held:2 * held])
        k = 2 * held if method == "lasso" else held
        xt = np.r_[P[a[k:]], C[b[k:]]]; yt = np.r_[np.ones(n - k), np.zeros(n - k)].astype(int)
        m, sd = xt.mean(0), xt.std(0, ddof=1); z = lambda q: (q - m) / sd
        y = f(z(xt), yt, z(np.r_[P[v[0]], C[v[1]]]), np.r_[np.ones(held), np.zeros(held)], z(np.r_[P[s[0]], C[s[1]]]))
        hit += [(y[:held] == 1).sum(), (y[held:] == 0).sum()]; tot += held
    return 100 * hit / tot
