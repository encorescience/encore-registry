"""Permutation tests, correlations, network-based statistic, ANOVA and clustering validity criteria.

Sources in brackets as in prep.py. Tests are two-tailed with pooled variance [O8]. The p-values printed in Figures S3 to S10 are all
multiples of 0.0002, as doubled one-tailed p-values of 10,000 permutations are, which supports two tails."""
import prep                                                       # sets the thread limits first
import numpy as np
import numba

NPERM = 10_000                                                    # [Methods, Statistical Analysis]


def _tstat(X, L):
    """Pooled-variance t of group 1 minus group 0 for each column of X (NaN left out), for each row of labels L (perm x n)."""
    M = ~np.isnan(X); Z = np.where(M, X, 0.0); L = L.astype(float)
    if M.all():                                                   # nothing missing: the group sizes are the same in every column
        n1 = L.sum(1, keepdims=True); n = np.full(X.shape[1], float(len(X)))
    else:
        M = M.astype(float); n1 = L @ M; n = M.sum(0)
    n0 = n - n1; s1 = L @ Z; s = Z.sum(0); s0 = s - s1; q = (Z ** 2).sum(0)
    with np.errstate(all="ignore"):
        m1, m0 = s1 / n1, s0 / n0
        v = (q - n1 * m1 ** 2 - n0 * m0 ** 2) / (n - 2)
        return (m1 - m0) / np.sqrt(v * (1 / n1 + 1 / n0))


def perm_ttest(X, g, rng, nperm=NPERM):
    """Two-sample permutation t-test with maximum-statistic FWER over the columns of X (the states) [Methods, Statistical
    Analysis]. g: True for the first group. Returns t and corrected p per column."""
    X = np.asarray(X, float); X = X[:, None] if X.ndim == 1 else X
    X = X - np.nanmean(X, 0)
    t = _tstat(X, g[None])[0]
    L = rng.permuted(np.tile(g, (nperm, 1)), axis=1)
    mx = np.nanmax(np.abs(_tstat(X, L)), 1)
    return t, np.array([(np.sum(mx >= abs(v) - 1e-12) + 1) / (nperm + 1) if np.isfinite(v) else np.nan for v in t])


def residual(y, Z):
    Z = np.column_stack([np.ones(len(y))] + list(Z))
    return y - Z @ np.linalg.lstsq(Z, y, rcond=None)[0]


def perm_corr(X, y, cov, rng, nperm=NPERM):
    """Pearson r between the residuals of X's columns and of y on the covariates [Methods, Statistical Analysis; O9], with
    permutation p corrected over the columns by the maximum statistic. Returns r, p, n."""
    X = np.asarray(X, float); X = X[:, None] if X.ndim == 1 else X
    cov = [np.asarray(c, float) for c in cov]
    base = np.isfinite(y) & np.all([np.isfinite(c) for c in cov], 0)
    K = rng.random((nperm, len(y))); k = X.shape[1]
    r = np.full(k, np.nan); R = np.full((nperm, k), np.nan); n = np.zeros(k, int); cache = {}
    for j in range(k):
        ok = base & np.isfinite(X[:, j]); n[j] = ok.sum()
        if n[j] < 5 + len(cov):
            continue
        key = ok.tobytes()
        if key not in cache:
            yr = residual(y[ok], [c[ok] for c in cov]); yr = yr / np.linalg.norm(yr)
            cache[key] = yr, yr[np.argsort(K[:, ok], 1)]
        yr, P = cache[key]
        x = residual(X[ok, j], [c[ok] for c in cov]); s = np.linalg.norm(x)
        if s < 1e-12:
            continue
        r[j] = x @ yr / s; R[:, j] = P @ x / s
    if not np.isfinite(r).any():
        return r, r.copy(), n
    mx = np.nanmax(np.abs(R), 1)
    return r, np.array([(np.sum(mx >= abs(v) - 1e-12) + 1) / (nperm + 1) if np.isfinite(v) else np.nan for v in r]), n


@numba.njit(nogil=True)
def _largest(T, thr, ii, jj, nodes):
    """Largest component by edges and by summed (t - thr) among the edges with t > thr, for each row of T."""
    size = np.zeros(len(T)); inten = np.zeros(len(T)); up = np.empty(nodes, np.int64)
    for r in range(len(T)):
        for q in range(nodes): up[q] = q
        for e in range(len(ii)):
            if T[r, e] > thr:
                a, b = ii[e], jj[e]
                while up[a] != a: a = up[a]
                while up[b] != b: b = up[b]
                up[max(a, b)] = min(a, b)
        s = np.zeros(nodes); w = np.zeros(nodes)
        for e in range(len(ii)):
            if T[r, e] > thr:
                a = ii[e]
                while up[a] != a: a = up[a]
                s[a] += 1; w[a] += T[r, e] - thr
        size[r] = s.max(); inten[r] = w.max()
    return size, inten


def nbs(X, hi, rng, nperm=50_000, thr=2.5, components_only=False):
    """Network-based statistic [Methods, Static Connectivity Metrics: t-test, threshold 2.5, 50,000 permutations], contrast
    hi (True) above the rest. Returns the observed edge t, its components [(edges, nodes, p by extent, p by intensity)], and
    the edges passing edge-wise FDR at 0.05 with permutation p-values (the toolbox's third option). components_only: no
    permutations when no edge passes the threshold, as there is then no network to test."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    i, j = prep.TRIL; n = prep.NROI; X = X - X.mean(0)

    def comps(t):
        e = np.flatnonzero(t > thr)
        if not len(e):
            return []
        _, lab = connected_components(coo_matrix((np.ones(len(e)), (i[e], j[e])), (n, n)), directed=False)
        c = lab[i[e]]; size = np.bincount(c, minlength=n); inten = np.bincount(c, t[e] - thr, minlength=n)
        return [(e[c == q], size[q], inten[q]) for q in np.flatnonzero(size)]
    t = _tstat(X, hi[None])[0]; obs = comps(t)
    if components_only and not obs:
        return t, [], np.array([], int)
    ms = np.zeros(nperm); mi = np.zeros(nperm); exceed = np.zeros(len(t))
    for a in range(0, nperm, 2000):
        T = _tstat(X, rng.permuted(np.tile(hi, (min(2000, nperm - a), 1)), axis=1)); exceed += (T >= t).sum(0)
        ms[a:a + len(T)], mi[a:a + len(T)] = _largest(T, thr, i, j, n)
    out = [dict(edges=e, n=int(s), nodes=len(set(i[e]) | set(j[e])), p_extent=(np.sum(ms >= s) + 1) / (nperm + 1),
                p_intensity=(np.sum(mi >= w) + 1) / (nperm + 1)) for e, s, w in obs]
    p = (exceed + 1) / (nperm + 1); o = np.sort(p); m = len(p); ok = np.flatnonzero(o <= 0.05 * np.arange(1, m + 1) / m)
    fdr = np.flatnonzero(p <= o[ok[-1]]) if len(ok) else np.array([], int)
    return t, sorted(out, key=lambda d: -d["n"]), fdr


def anova_between(Y, a, b):
    """Between-subject effects of a repeated-measures ANOVA (region repeated), type III sums of squares [Table S3]: these equal
    the two-way ANOVA of each person's mean over regions. Returns {effect: (F, p)}."""
    from scipy import stats
    y = Y.mean(1); y = y / y.std(); A = np.where(a, 1.0, -1.0); B = np.where(b, 1.0, -1.0); n = len(y)
    full = [np.ones(n), A, B, A * B]; rss = lambda c: np.sum((y - np.column_stack(c) @ np.linalg.lstsq(np.column_stack(c), y, rcond=None)[0]) ** 2)
    e = rss(full); out = {}
    for nm, q in (("group", 1), ("array", 2), ("interaction", 3)):
        F = (rss([c for k, c in enumerate(full) if k != q]) - e) / (e / (n - 4)); out[nm] = (F, stats.f.sf(F, 1, n - 4))
    return out


# ---------------------------------------------------------------- number of states
LOW_IS_GOOD = {"CV", "DB2", "S_Dbw", "XB", "WB"}
CRITERIA = ["KL", "KLn", "CV", "CH", "DB2", "PBM", "S_Dbw", "SF", "SV", "XB", "WB"]       # [Table S4], order of Figure S11


def _solution(X, lab, k, resid):
    """Quantities the criteria share, with Euclidean distances to the mean of each state's windows."""
    n, d = X.shape; N = np.bincount(lab, minlength=k); c = np.stack([X[lab == q].mean(0, dtype=float) for q in range(k)])
    m = X.mean(0, dtype=float); D = np.zeros(n); D0 = np.zeros(n); var = np.zeros((k, d))
    for s in range(0, n, 20000):
        x = X[s:s + 20000].astype(float); D[s:s + 20000] = np.linalg.norm(x - c[lab[s:s + 20000]], axis=1)
        D0[s:s + 20000] = np.linalg.norm(x - m, axis=1)
    for q in range(k):
        var[q] = X[lab == q].var(0, dtype=float)
    cc = np.linalg.norm(c[:, None] - c[None], axis=2); off = cc + np.where(np.eye(k), np.inf, 0)
    # S_Dbw: density around midpoints against density at centres, radius = mean SD of the states
    rad = np.sqrt(np.linalg.norm(var, axis=1).sum()) / k
    dens = np.zeros((k, k))
    pairs = [(a, b) for a in range(k) for b in range(a, k)]; U = np.stack([(c[a] + c[b]) / 2 for a, b in pairs]); uu = (U ** 2).sum(1)
    for s in range(0, n, 20000):                                  # squared distances to all midpoints at once
        x = X[s:s + 20000].astype(float); near = (x ** 2).sum(1)[:, None] - 2 * x @ U.T + uu <= rad ** 2; l = lab[s:s + 20000]
        for q, (a, b) in enumerate(pairs):
            dens[a, b] += near[(l == a) | (l == b), q].sum(); dens[b, a] = dens[a, b]
    return dict(n=n, d=d, k=k, N=N, c=c, m=m, D=D, D0=D0, var=var, cc=cc, off=off, dens=dens, resid=resid, lab=lab,
                W=(D ** 2).sum(), B=(N * ((c - m) ** 2).sum(1)).sum(), total_var=X.var(0, dtype=float))


def criteria(sol):
    """The 11 criteria [Table S4] for every k with neighbours k-1 and k+1 in sol. Krzanowski-Lai, its normalised form and the
    cross-validation criterion as in Poulsen et al. 2018; the others as in Jose-Garcia and Gomez-Flores 2023."""
    out = {}; M = {k: s["W"] * k ** (2 / s["d"]) for k, s in sol.items()}
    for k in sorted(sol):
        if k - 1 not in sol or k + 1 not in sol:
            continue
        s = sol[k]; n, d, N, D = s["n"], s["d"], s["N"], s["D"]; r = {}
        d1, d2 = M[k - 1] - M[k], M[k] - M[k + 1]
        r["KL"] = abs(d1 / d2); r["KLn"] = max(0.0, (d1 - d2) / M[k - 1]) if d1 > 0 else 0.0
        r["CV"] = s["resid"] * ((d - 1) / (d - 1 - k)) ** 2
        r["CH"] = (s["B"] / (k - 1)) / (s["W"] / (n - k))
        S = np.array([D[s["lab"] == q].mean() for q in range(k)]); SS = S[:, None] + S[None]; np.fill_diagonal(SS, -np.inf)
        r["DB2"] = np.mean(SS.max(1) / s["off"].min(1))
        r["PBM"] = (s["D0"].sum() / D.sum() * s["cc"].max() / k) ** 2
        scat = np.linalg.norm(s["var"], axis=1).mean() / np.linalg.norm(s["total_var"]); g = np.diag(s["dens"])
        r["S_Dbw"] = scat + sum(s["dens"][a, b] / max(g[a], g[b]) if max(g[a], g[b]) > 0 else 0.0
                                for a in range(k) for b in range(k) if a != b) / (k * (k - 1))
        bcd = (np.linalg.norm(s["c"] - s["m"], axis=1) * N).sum() / (n * k); r["SF"] = -np.expm1(-np.exp(bcd - S.sum()))
        top = sum(np.sort(D[s["lab"] == q])[-max(1, int(0.1 * N[q])):].sum() / (0.1 * N[q]) for q in range(k))
        r["SV"] = s["off"].min(1).sum() / top
        r["XB"] = s["W"] / (n * s["off"].min() ** 2); r["WB"] = k * s["W"] / s["B"]
        out[k] = r
    return out


def metacriterion(crit, ks, flip, scaled, names):
    """IQM^2 / IQR over criteria [Supplement, Appendix 4] of ranks (1 = lowest) or of values scaled to 0 to 1; flip reverses the
    criteria where low is good."""
    from scipy.stats import rankdata
    V = np.array([[crit[k][c] * (-1 if flip and c in LOW_IS_GOOD else 1) for k in ks] for c in names])
    if scaled:
        V = (V - V.min(1, keepdims=True)) / np.maximum(np.ptp(V, axis=1, keepdims=True), 1e-30)
    else:
        V = np.array([rankdata(v) for v in V])
    q1, q3 = np.percentile(V, [25, 75], axis=0)
    iqm = np.array([v[(v >= a) & (v <= b)].mean() for v, a, b in zip(V.T, q1, q3)])
    with np.errstate(all="ignore"):
        return np.where(q3 > q1, iqm ** 2 / np.maximum(q3 - q1, 1e-12), np.inf)
