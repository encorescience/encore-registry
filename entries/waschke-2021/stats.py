"""Statistics for the reproduction of Waschke et al. (2021).

- `Mixed`: the linear mixed model of MATLAB's fitlme, y ~ X + (Z | participant), fitted by maximum
  likelihood (fitlme's default) with an unstructured random effects covariance. t-tests use n - p degrees of
  freedom (fitlme's default, "residual"). The likelihood is profiled over the fixed effects and the residual
  variance and maximized over the Cholesky factor of the relative covariance.
- `rm_anova_lmm`: the 2 x 2 model with random intercepts and slopes for every term (main script). With one
  value per participant and cell the random effects take up the whole 4 x 4 covariance, so the maximum
  likelihood fit is the cell means with their maximum likelihood covariance, and every F has a closed form.
- `clusters_electrodes`: FieldTrip's cluster permutation test over electrodes, settings in the claims file.
- `behavioural_pls`: the PLS toolbox's behavioural PLS (method 3), as MAVIS_run_PLS.m calls it: two groups
  (auditory and visual tracking betas) with the same behaviour, rank correlations.
  The toolbox is LNDG/PLS_rank (github.com/LNDG/PLS_rank, commit 1da5622, 2021-02-26; the group of one of the paper's
  authors), read 2026-12-30 and not run, as it needs MATLAB. The main script sets cormode 8, rank correlation. That
  version accepts it, and the public toolbox it was made from (github.com/McIntosh-Lab/PLS) does not. Both rotate each
  permuted solution onto the original one (rri_bootprocrust) before they compare singular values. `toolbox=True`
  follows PLS_rank in what else differs from the Methods: behaviour is shuffled over the 48 stacked rows and not over
  the 24 participants, ranks are taken once, before any resampling, and the interval called 95% runs from the 5th to
  the 95th percentile (clim = 95; ll = 100 - clim, ul = clim).
  `pls_null` measures how often the test is positive when there is nothing to find.
"""

import numpy as np
from scipy import stats as ss
from scipy.optimize import minimize
from scipy.spatial import Delaunay


def z(x, axis=0):
    x = np.asarray(x, float)
    return (x - x.mean(axis, keepdims=True)) / x.std(axis, ddof=1, keepdims=True)


def resid(y, *cols):
    """Residuals of y after an ordinary regression on the columns and a constant."""
    X = np.column_stack([np.ones(len(y))] + [np.asarray(c, float) for c in cols])
    return y - X @ np.linalg.lstsq(X, y, rcond=None)[0]


def coef(y, *cols):
    X = np.column_stack([np.ones(len(y))] + [np.asarray(c, float) for c in cols])
    return np.linalg.lstsq(X, y, rcond=None)[0]


def paired(a, b=None):
    """t, p, Cohen's d (mean over SD of the differences) and the mean difference."""
    d = np.asarray(a, float) - (0 if b is None else np.asarray(b, float))
    t, p = ss.ttest_1samp(d, 0)
    return dict(t=float(t), p=float(p), d=float(d.mean() / d.std(ddof=1)), diff=float(d.mean()), n=len(d),
                positive=int((d > 0).sum()))


def holm(p):
    p = np.asarray(p); o = np.argsort(p); q = np.empty(p.size)
    q[o] = np.minimum(np.maximum.accumulate((p.size - np.arange(p.size)) * p[o]), 1)
    return q


def fdr(p):
    p = np.asarray(p); o = np.argsort(p); n = p.size; q = np.empty(n)
    q[o] = np.minimum(np.minimum.accumulate((p[o] * n / np.arange(1, n + 1))[::-1])[::-1], 1)
    return q


class Mixed:
    def __init__(self, y, X, Z, group, names):
        y, X, Z = np.asarray(y, float), np.asarray(X, float), np.asarray(Z, float)
        self.names, self.n, self.p = list(names), len(y), X.shape[1]
        scale = np.sqrt((X ** 2).mean(0)); X = X / scale
        g = [np.where(group == k)[0] for k in np.unique(group)]
        q = Z.shape[1]
        W = np.column_stack([X, y])
        WW = W.T @ W
        ZZ = np.stack([Z[i].T @ Z[i] for i in g]); ZW = np.stack([Z[i].T @ W[i] for i in g])
        tri = np.tril_indices(q)

        def parts(theta):
            L = np.zeros((q, q)); L[tri] = theta
            A = np.eye(q) + L.T @ ZZ @ L
            U = np.linalg.solve(A, L.T @ ZW)
            M = WW - ((ZW.transpose(0, 2, 1) @ L) @ U).sum(0)
            return M, np.linalg.slogdet(A)[1].sum()

        def dev(theta):
            M, ld = parts(theta)
            b = np.linalg.solve(M[:-1, :-1], M[:-1, -1])
            rss = M[-1, -1] - M[:-1, -1] @ b
            return ld + self.n * np.log(rss / self.n)
        best = None
        for start in (0.3, 0.05):
            r = minimize(dev, (np.eye(q) * start)[tri], method="Nelder-Mead",
                         options=dict(xatol=1e-6, fatol=1e-7, maxiter=4000, maxfev=4000))
            if best is None or r.fun < best.fun:
                best = r
        M, _ = parts(best.x)
        self.b = np.linalg.solve(M[:-1, :-1], M[:-1, -1])
        s2 = (M[-1, -1] - M[:-1, -1] @ self.b) / self.n
        self.se = np.sqrt(s2 * np.diag(np.linalg.inv(M[:-1, :-1]))) / scale
        self.b = self.b / scale
        self.t = self.b / self.se
        self.pval = 2 * ss.t.sf(np.abs(self.t), self.n - self.p)
        self.loglik = -0.5 * (best.fun + self.n * (1 + np.log(2 * np.pi)))
        self.converged = bool(best.success)

    def __getitem__(self, name):
        i = self.names.index(name)
        return dict(b=float(self.b[i]), se=float(self.se[i]), t=float(self.t[i]), p=float(self.pval[i]))


def contrast_F(cells, c):
    """F and p (1 and 4n - 4 degrees of freedom) of a contrast over the four cell means: participants x 4."""
    n = len(cells); v = cells @ np.asarray(c, float)
    F = v.mean() ** 2 / (v.var(ddof=0) / n)
    df = 4 * n - 4
    return float(F), float(ss.f.sf(F, 1, df)), float(F / (F + df))


def rm_anova_lmm(central, occipital):
    """`central`, `occipital`: participants x (auditory, visual attention). Both readings of the test."""
    cells = np.column_stack([central, occipital])         # cA cV oA oV
    att, inter = np.array([1, -1, 1, -1]) / 2, np.array([-1, 1, 1, -1])
    out = {}
    for name, c in (("attention", att), ("interaction", inter)):
        F, p, eta = contrast_F(cells, c)
        t = ss.ttest_1samp(cells @ c, 0)
        out[name] = dict(F_lmm=F, p_lmm=p, eta_lmm=eta, F_rm=float(t.statistic ** 2), p_rm=float(t.pvalue),
                         effect=float((cells @ c).mean()))
    # The main script's second term: ROI, coded 1 and 2, where the attention code (1, 2) would be 0
    F, p, eta = contrast_F(cells, [-2, 1, 2, -1])
    out["script_term"] = dict(F=F, p=p, eta=eta)
    return out


def flat(pos):
    """Azimuthal equidistant projection of positions on a sphere."""
    e = pos / np.linalg.norm(pos, axis=1, keepdims=True)
    th = np.arccos(np.clip(e[:, 2], -1, 1)); ph = np.arctan2(e[:, 1], e[:, 0])
    return np.column_stack([th * np.cos(ph), th * np.sin(ph)])


def neighbours(pos):
    """FieldTrip's "triangulation": Delaunay on the flat layout, and again with either axis halved."""
    xy = flat(pos); A = np.zeros((len(xy), len(xy)), bool)
    for s in ((1, 1), (0.5, 1), (1, 0.5)):
        for t in Delaunay(xy * np.array(s)).simplices:
            for i in t:
                A[i, t] = True
    np.fill_diagonal(A, False)
    return A


def _components(mask, A, minnb):
    if minnb:
        mask = mask & ((A & mask[None]).sum(1) >= minnb)
    left = set(np.where(mask)[0]); out = []
    while left:
        stack = [left.pop()]; comp = []
        while stack:
            i = stack.pop(); comp.append(i)
            for j in [j for j in left if A[i, j]]:
                left.remove(j); stack.append(j)
        out.append(np.array(comp))
    return out


def clusters_electrodes(x, A, rng, minnb=0, n_perm=1000, alpha=0.05):
    """Clusters of participants x electrodes against zero: sign, electrodes, summed t, p within its tail."""
    n = len(x); crit = ss.t.ppf(1 - alpha / 2, n - 1)
    tval = lambda v: v.mean(0) / (v.std(0, ddof=1) / np.sqrt(n))
    t = tval(x); obs = []
    for sign in (1, -1):
        for c in _components(sign * t > crit, A, minnb):
            obs.append((sign, c, float(t[c].sum())))
    null = np.zeros((n_perm, 2))
    for k in range(n_perm):
        tp = tval(x * rng.choice([-1, 1], n)[:, None])
        for j, sign in enumerate((1, -1)):
            null[k, j] = max([abs(tp[c].sum()) for c in _components(sign * tp > crit, A, minnb)], default=0)
    out = []
    for sign, c, m in obs:
        q = null[:, 0 if sign == 1 else 1]
        out.append(dict(sign=sign, electrodes=np.sort(c), mass=m, p=float((1 + (q >= abs(m)).sum()) / (n_perm + 1))))
    return t, sorted(out, key=lambda c: c["p"])


def _rank(x):
    return ss.rankdata(x, axis=0)


def _corr(a, b, rank=True):
    if rank:
        a = _rank(a); b = _rank(b)
    a = a - a.mean(0); b = b - b.mean(0)
    na = np.sqrt((a ** 2).sum(0)); nb = np.sqrt((b ** 2).sum(0))
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.nan_to_num((a / na).T @ (b / nb))


def _procrustes(orig, new):
    u, _, vt = np.linalg.svd(orig.T @ new)
    return vt.T @ u.T


def behavioural_pls(brain, behav, rng, n_perm=5000, n_boot=5000, permute="participants", ranks=False,
                    toolbox=False):
    """`brain`: list of participants x electrodes; `behav`: participants x measures. `ranks`: compute the scores
    from ranked data, as the axis labels of the main script say ("weighted rank"); the correlations that go into the
    decomposition are rank correlations either way. `toolbox`: every step as in LNDG/PLS_rank (see above)."""
    if toolbox:
        permute, ranks = "rows", True
    if ranks:
        brain, behav = [_rank(b) for b in brain], _rank(behav)
    n, G, m = len(behav), len(brain), behav.shape[1]
    cor = lambda br, be: np.vstack([_corr(be[g], br[g], not toolbox) for g in range(G)])        # (G m) x electrodes
    R = cor(brain, [behav] * G)
    v, s, ut = np.linalg.svd(R, full_matrices=False); u = ut.T
    count = np.zeros(s.size); plain = np.zeros(s.size)
    for _ in range(n_perm):
        if permute == "participants":
            o = rng.permutation(n); be = [behav[o]] * G
        else:                                              # the 2 x 24 rows shuffled together
            o = rng.permutation(n * G) % n; be = [behav[o[g * n:(g + 1) * n]] for g in range(G)]
        pv, ps, _ = np.linalg.svd(cor(brain, be), full_matrices=False)
        plain += ps >= s
        count += np.sqrt((((pv * ps) @ _procrustes(v, pv)) ** 2).sum(0)) >= s      # rotated, as the toolbox does
    score = lambda br, uu: [b @ uu for b in br]
    usc = score(brain, u); vsc = [behav @ v[g * m:(g + 1) * m] for g in range(G)]
    lv = lambda us, be: np.vstack([_corr(be[g], _rank(us[g]), not toolbox) for g in range(G)])         # (G m) x latent variables
    orig = lv(usc, [behav] * G)
    su = np.zeros_like(u); su2 = np.zeros_like(u); dist = np.empty((n_boot,) + orig.shape)
    for b in range(n_boot):
        o = [rng.integers(0, n, n) for _ in range(G)]
        br, be = [brain[g][o[g]] for g in range(G)], [behav[o[g]] for g in range(G)]
        bv, bs, but = np.linalg.svd(cor(br, be), full_matrices=False)
        w = (but.T * bs) @ _procrustes(v, bv)
        su += w; su2 += w ** 2
        dist[b] = lv(score(br, w / np.sqrt((w ** 2).sum(0))), be)
    se = np.sqrt((su2 - su ** 2 / n_boot) / (n_boot - 1))
    bsr = u * s / se
    f = np.where(bsr.mean(0) < 0, -1, 1)
    lo, hi = np.percentile(dist, [2.5, 97.5], axis=0)
    lo, hi = np.where(f > 0, lo, -hi), np.where(f > 0, hi, -lo)
    l5, h5 = np.percentile(dist, [5, 95], axis=0); l5, h5 = np.where(f > 0, l5, -h5), np.where(f > 0, h5, -l5)
    lat = [ss.spearmanr(usc[g][:, 0], vsc[g][:, 0]) for g in range(G)]
    return dict(p=count / (n_perm + toolbox), p_plain=plain / (n_perm + toolbox), s=s, bsr=bsr * f, corr=orig * f, lo=lo, hi=hi, lo5=l5, hi5=h5,
                latent=[(float(r.statistic), float(r.pvalue)) for r in lat])


def pls_null(args):
    """One data set without any relation: tracking maps with the electrode correlations of `maps` (two lists of
    participants x electrodes) and unrelated normal behaviour. The p-values of the first latent variable, with and
    without the rotation, and those of the two latent correlations."""
    maps, seed, n_perm, *toolbox = args; rng = np.random.default_rng(seed); n, e = maps[0].shape; brain = []
    for m in maps:
        c = 0.9 * np.corrcoef(m.T) + 0.1 * np.eye(e)       # shrunk, as 24 participants cannot give 64 dimensions
        brain.append(rng.standard_normal((n, e)) @ np.linalg.cholesky(c).T)
    r = behavioural_pls(brain, rng.standard_normal((n, 4)), rng, n_perm, 2, toolbox=bool(toolbox))
    return r["p"][0], r["p_plain"][0], r["latent"][0][1], r["latent"][1][1]
