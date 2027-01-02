"""Statistics for Cavanagh et al. (2019): the mixed model (Claims G, O2, O4) and the reliabilities (H, O3).

The model is the one Table 3's degrees of freedom point to: REML, session repeated within participant with a
first-order autoregressive residual covariance, F tests with Satterthwaite denominator degrees of freedom.
"""
import numpy as np
from scipy import optimize, stats


def _hessian(f, x, h=1e-3):
    n, f0 = len(x), f(x)
    H, e = np.zeros((n, n)), np.eye(n) * h
    for i in range(n):
        for j in range(i, n):
            if i == j:
                H[i, i] = (f(x + e[i]) - 2 * f0 + f(x - e[i])) / h ** 2
            else:
                H[i, j] = H[j, i] = (f(x + e[i] + e[j]) - f(x + e[i] - e[j]) - f(x - e[i] + e[j])
                                     + f(x - e[i] - e[j])) / (4 * h * h)
    return H


def reml(y, X, sub, ses, terms, hemi=None, intercept=False):
    """F tests of `terms` ({name: columns of X}). Residual covariance s2 * rho^|session gap| within participant
    (and within hemisphere, when hemi is given), plus a random participant intercept when asked."""
    scale = y.std()
    y = y / scale
    idx = [np.flatnonzero(sub == s) for s in np.unique(sub)]

    def V(th, i):
        R = th[0] * th[1] ** np.abs(ses[i][:, None] - ses[i][None])
        if hemi is not None:
            R = R * (hemi[i][:, None] == hemi[i][None])
        return R + (th[2] if intercept else 0)

    def parts(th):
        A, b, ld, yy = 0, 0, 0, 0
        for i in idx:
            L = np.linalg.cholesky(V(th, i))
            W = np.linalg.solve(L, np.c_[X[i], y[i]])
            A, b, yy = A + W[:, :-1].T @ W[:, :-1], b + W[:, :-1].T @ W[:, -1], yy + W[:, -1] @ W[:, -1]
            ld += 2 * np.log(np.diag(L)).sum()
        return A, b, yy, ld

    def nll(th):
        if th[0] <= 0 or abs(th[1]) >= 1:
            return 1e10
        try:
            A, b, yy, ld = parts(th)
        except np.linalg.LinAlgError:
            return 1e10
        return ld + np.linalg.slogdet(A)[1] + yy - b @ np.linalg.solve(A, b)

    bounds = [(1e-4, 20), (-.99, .995)] + ([(0, 20)] if intercept else [])
    best = None
    for r in (0.05, .5, .8):
        o = optimize.minimize(nll, [.9, r] + ([.2] if intercept else []), method="L-BFGS-B", bounds=bounds)
        o = optimize.minimize(nll, o.x, method="Nelder-Mead", bounds=bounds,
                              options=dict(xatol=1e-7, fatol=1e-10, maxiter=4000))
        if best is None or o.fun < best.fun:
            best = o
    th = best.x
    free = np.array([True, True] + ([th[2] > 1e-3] if intercept else []))  # an intercept variance at 0 is fixed there

    def full(z):
        t = th.copy()
        t[free] = z
        return t

    C = np.linalg.inv(parts(th)[0])
    beta = C @ parts(th)[1]
    cov_th = 2 * np.linalg.inv(_hessian(lambda z: nll(full(z)), th[free]))
    dC = []
    for k in range(free.sum()):
        e = np.zeros(free.sum())
        e[k] = 1e-4
        dC.append((np.linalg.inv(parts(full(th[free] + e))[0]) - np.linalg.inv(parts(full(th[free] - e))[0])) / 2e-4)
    out = {}
    for name, cols in terms.items():
        L = np.eye(X.shape[1])[cols]
        w, P = np.linalg.eigh(L @ C @ L.T)
        q, pl = len(cols), P.T @ L
        F = float(np.sum((pl @ beta) ** 2 / w) / q)
        g = np.array([[p @ D @ p for D in dC] for p in pl])
        nu = 2 * w ** 2 / np.einsum("ij,jk,ik->i", g, cov_th, g)
        if q == 1:
            df = nu[0]
        else:
            E = np.sum((nu / (nu - 2))[nu > 2])
            df = 2 * E / (E - q) if E > q else 1.0
        out[name] = {"F": F, "df1": q, "df2": float(df), "p": float(stats.f.sf(F, q, df))}
    return {"terms": out, "rho": th[1], "n": len(y), "subjects": len(idx)}


def _session(ses, continuous):
    if continuous:
        return (ses - 2.0)[:, None]
    return np.c_[(ses == 1) * 1. - (ses == 3), (ses == 2) * 1. - (ses == 3)]


def mixed(d, continuous=False):
    """Claims G on rows with y, mtbi, session, id. Session is a factor (O2), or continuous as a variant."""
    d = d[np.isfinite(d.y)]
    g, s = np.where(d.mtbi == 1, .5, -.5), _session(d.session.values, continuous)
    k = s.shape[1]
    X = np.c_[np.ones(len(d)), g, s, g[:, None] * s]
    return reml(d.y.values.astype(float), X, d.id.values, d.session.values.astype(float),
                {"group": [1], "session": list(range(2, 2 + k)), "group:session": list(range(2 + k, 2 + 2 * k))})


def mixed_bilateral(d, intercept):
    """Claims O4: rows stacked by side (-1 left, 1 right), reading (a) without and (b) with a random intercept."""
    d = d[np.isfinite(d.y)]
    g, s, h = np.where(d.mtbi == 1, .5, -.5), _session(d.session.values, False), d.side.values * .5
    X = np.c_[np.ones(len(d)), g, s, g[:, None] * s, h, g * h, s * h[:, None], g[:, None] * s * h[:, None]]
    return reml(d.y.values.astype(float), X, d.id.values, d.session.values.astype(float),
                {"group": [1], "session": [2, 3], "group:session": [4, 5], "side": [6], "group:side": [7],
                 "session:side": [8, 9], "group:session:side": [10, 11]}, hemi=d.side.values, intercept=intercept)


def show(r, terms=("group", "group:session")):
    return "; ".join(f"{t} F({r['terms'][t]['df1']},{r['terms'][t]['df2']:.2f}) = {r['terms'][t]['F']:.2f}, "
                     f"p = {r['terms'][t]['p']:.4f}" for t in terms)


def reliability(M):
    """Claims O3 on participants (rows) with every session (columns): (a) the average-measures ICC with absolute
    agreement, ICC(A,k), (b) Cronbach's alpha; the single-measure ICC(A,1) is given beside them."""
    M = np.asarray(M, float)
    M = M[np.isfinite(M).all(1)]
    n, k = M.shape
    gm = M.mean()
    msr = k * ((M.mean(1) - gm) ** 2).sum() / (n - 1)
    msc = n * ((M.mean(0) - gm) ** 2).sum() / (k - 1)
    mse = ((M - M.mean(1, keepdims=True) - M.mean(0) + gm) ** 2).sum() / ((n - 1) * (k - 1))
    return {"n": n, "icc": (msr - mse) / (msr + (msc - mse) / n), "alpha": (msr - mse) / msr,
            "single": (msr - mse) / (msr + (k - 1) * mse + k * (msc - mse) / n)}


def _fit(job):
    kind, d, arg = job
    return mixed(d, arg) if kind == "mixed" else mixed_bilateral(d, arg)


def fit_many(jobs, workers=4):
    """Models in parallel. Each job is ("mixed", rows, continuous) or ("bilateral", rows, intercept)."""
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    with ProcessPoolExecutor(workers, mp_context=get_context("spawn")) as ex:
        return list(ex.map(_fit, jobs, chunksize=2))


def clusters(X, alpha, rng, n=500):
    """Cluster test of B minus A maps (recordings by frequencies by times), Claims fig4ac.

    Paired t at each point; points with two-sided p < alpha form clusters by sign (8-connected, as bwconncomp in
    code/Run_Thresh_2D.m, whose statistic, the sum of |t|, is used). The null is the largest cluster over n random
    exchanges of the two conditions per recording. Returns the t map, the labels and [(label, sign, sum of |t|, p)].
    """
    from scipy import ndimage
    m = len(X)
    Y = X.reshape(m, -1).astype(np.float64)
    ss = (Y ** 2).sum(0)
    crit = stats.t.isf(alpha / 2, m - 1)

    def t_of(s):
        mean = s @ Y / m
        return (mean / np.sqrt((ss / m - mean ** 2) / (m - 1))).reshape(X.shape[1:])

    def find(t):
        lab, sums, k = np.zeros(t.shape, int), [], 0
        for sign in (1, -1):
            l, q = ndimage.label(sign * t > crit, structure=np.ones((3, 3)))
            lab[l > 0] = l[l > 0] + k
            sums += [(k + i + 1, sign, float(v)) for i, v in enumerate(ndimage.sum(np.abs(t), l, range(1, q + 1)))]
            k += q
        return lab, sums

    t = t_of(np.ones(m))
    lab, sums = find(t)
    null = np.array([max([c[2] for c in find(t_of(rng.choice([-1., 1.], m)))[1]], default=0) for _ in range(n)])
    return t, lab, [(k, sign, v, float((1 + (null >= v).sum()) / (n + 1))) for k, sign, v in sums]
