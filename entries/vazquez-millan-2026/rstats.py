"""The R procedures the paper's code calls, written in Python (no R is needed to run the entry).

Each function names the R function it stands for and the defaults it follows. The paper's choices (model
formulas, rotation, number of repetitions) are arguments given in the notebook, from the claims' criteria.
"""
import itertools

import numpy as np
import pandas as pd
from scipy import linalg, optimize, stats


# ---------------------------------------------------------------- 2 x 2 mixed ANOVA (afex::aov_car, emmeans)
def mixed_anova(group, devalued, valued):
    """Between factor with two levels, within factor with two levels, type III (sum contrasts).

    With one value per cell, each effect is a t-test on the sums or differences, so F is exact. The six
    contrasts use the residual covariance of the multivariate model, as emmeans does for afex objects, and
    Tukey's adjustment for four means.
    """
    group = np.asarray(group)
    y = np.column_stack([devalued, valued]).astype(float)
    levels = sorted(set(group))
    parts = [y[group == g] for g in levels]
    n = np.array([len(p) for p in parts])
    df = n.sum() - 2
    resid = np.vstack([p - p.mean(0) for p in parts])
    cov = resid.T @ resid / df
    means = np.array([p.mean(0) for p in parts])          # rows groups, columns devalued, valued
    c, s = np.array([1, -1]), np.array([.5, .5])
    effects = {}
    for name, weights, within in [("group", [1, -1], s), ("cue", [.5, .5], c), ("group:cue", [1, -1], c)]:
        w = np.array(weights)
        est = w @ means @ within
        F = est ** 2 / ((w ** 2 / n).sum() * (within @ cov @ within))
        effects[name] = dict(F=F, df=df, p=stats.f.sf(F, 1, df), pes=F / (F + df))
    cells = [(g, k) for g in range(2) for k in range(2)]
    rows = []
    for a, b in itertools.combinations(cells, 2):
        est = means[a] - means[b]
        var = (cov[a[1], a[1]] / n[a[0]] + cov[b[1], b[1]] / n[b[0]]
               - (2 * cov[a[1], b[1]] / n[a[0]] if a[0] == b[0] else 0))
        t = est / np.sqrt(var)
        name = [f"{levels[g]} {['devalued', 'valued'][k]}" for g, k in (a, b)]
        rows.append(dict(contrast=" - ".join(name), estimate=est, SE=np.sqrt(var), df=df, t=t,
                         p=2 * stats.t.sf(abs(t), df), p_tukey=tukey(t, 4, df)))
    return pd.DataFrame(effects).T, pd.DataFrame(rows).set_index("contrast")


def tukey(t, k, df):
    return float(stats.studentized_range.sf(abs(t) * np.sqrt(2), k, df))


# ---------------------------------------------------------------- Bayes factors (BayesFactor::anovaBF)
def anova_bf(group, first, second, step=.25):
    """Bayes factors of the JZS mixed ANOVA (Rouder et al. 2012) for two groups and two within levels.

    anovaBF's defaults: one g per effect, inverse chi-square(1) scaled by 1/2 for fixed effects and 1 for the
    random participant effect, orthonormal effect coding. The package integrates by Monte Carlo; here the
    integral over the g's is a sum on a regular grid in log g, so there is no seed. Returns log marginal
    likelihoods up to a shared constant, for the models named.
    """
    g1 = (np.asarray(group) == sorted(set(group))[0]).astype(float)
    s, d = (np.asarray(first) + second) / np.sqrt(2), (np.asarray(first) - second) / np.sqrt(2)
    n, N = len(s), 2 * len(s)
    lg = np.arange(-14, 18, step)
    g = np.exp(lg)

    def logprior(scale):                 # density of log g
        return .5 * np.log(scale ** 2 / 2) - .5 * np.log(np.pi) - .5 * lg - scale ** 2 / (2 * g) + np.log(step)

    half, one = logprior(.5), logprior(1.)
    code = np.where(g1 == 1, 1, -1) / np.sqrt(2)     # group column; rotated into the sums it is sqrt(2) * code
    x0, xg = np.full(n, np.sqrt(2)), code * np.sqrt(2)          # intercept and group act on the sums
    xc, xi = np.full(n, 1.), code                               # cue and interaction act on the differences

    def sums(use_group):                 # over g_id (axis 0) and g_group (axis 1)
        gi = g[:, None]
        v = 1 + 2 * gi                                     # variance of a sum
        gg = g[None, :] if use_group else np.zeros((1, 1))
        a = 1 / gg if use_group else None
        s00, s0g, sgg = x0 @ x0 / v, x0 @ xg / v, xg @ xg / v
        y0, yg, yy = s @ x0 / v, s @ xg / v, s @ s / v
        if use_group:                                      # Woodbury for the group column
            k = sgg + a
            s00, y0, yy, det = s00 - s0g ** 2 / k, y0 - s0g * yg / k, yy - yg ** 2 / k, 1 + gg * sgg
        else:
            det = 1.
        logdet = n * np.log(v) + np.log(det) + np.log(s00)
        w = one[:, None] + (half[None, :] if use_group else 0)
        return (w - .5 * logdet).ravel(), (yy - y0 ** 2 / s00).ravel() * np.ones(w.size)

    def diffs(use_cue, use_int):
        cols, grids = [], []
        for use, x in ((use_cue, xc), (use_int, xi)):
            if use:
                cols.append(x), grids.append(g)
        if not cols:
            return np.zeros(1), np.array([d @ d])
        mesh = np.meshgrid(*grids, indexing="ij")
        X = np.column_stack(cols)
        M = X.T @ X + np.stack([1 / m for m in mesh], -1)[..., None] * np.eye(len(cols))
        b = X.T @ d
        q = d @ d - np.einsum("i,...i->...", b, np.linalg.solve(M, np.broadcast_to(b, M.shape[:-1])[..., None])[..., 0])
        w = sum(np.meshgrid(*[half] * len(cols), indexing="ij"))
        logdet = np.linalg.slogdet(M)[1] + sum(np.log(m) for m in mesh)
        return (w - .5 * logdet).ravel(), q.ravel()

    out = {}
    for name, (ug, uc, ui) in {"ID": (0, 0, 0), "group": (1, 0, 0), "cue": (0, 1, 0), "group+cue": (1, 1, 0),
                               "group*cue": (1, 1, 1)}.items():
        (wa, qa), (wb, qb) = sums(ug), diffs(uc, ui)
        keep = wa > wa.max() - 60
        total = [np.logaddexp.reduce(wa[keep] + w - .5 * (N - 1) * np.log(qa[keep] + q))
                 for w, q in zip(wb, qb) if w > wb.max() - 60]
        out[name] = np.logaddexp.reduce(total)
    return out


# ---------------------------------------------------------------- mixtures of regressions (flexmix)
def flexmix(y, x, k, nrep, rng, max_iter=500, min_prior=.05, tolerance=1e-6):
    """stepFlexmix(y ~ x, k, nrep): EM from `nrep` random hard starts, the fit of highest likelihood.

    Follows FLXMRglm for gaussian responses, whose component variance is the weighted residual sum of squares
    over (n - rank) times n / sum(w), and flexmix's rule that a component with a prior under 0.05 is dropped.
    """
    X = np.column_stack([np.ones(len(y))] + ([] if x is None else [x]))
    n, p = X.shape
    best, liks = None, []
    for _ in range(1 if k == 1 else nrep):
        start = rng.integers(k, size=n)
        post = np.full((n, k), .1 if k > 1 else 1.)
        post[np.arange(n), start] = .9 if k > 1 else 1.
        post /= post.sum(1, keepdims=True)
        old = -np.inf
        for _ in range(max_iter):
            prior = post.mean(0)
            if (prior < min_prior).any():
                post = post[:, prior >= min_prior]
                post /= post.sum(1, keepdims=True)
                prior = post.mean(0)
            A = np.einsum("nk,ni,nj->kij", post, X, X)
            coef = np.linalg.solve(A, np.einsum("nk,ni,n->ki", post, X, y)[..., None])[..., 0]
            res = y[:, None] - X @ coef.T
            sigma = np.sqrt((post * res ** 2).sum(0) / post.mean(0) / (n - p))
            logd = stats.norm.logpdf(res, scale=sigma) + np.log(prior)
            lik = np.logaddexp.reduce(logd, axis=1)
            post = np.exp(logd - lik[:, None])
            new = lik.sum()
            if abs(new - old) / (abs(new) + .1) < tolerance:
                break
            old = new
        liks.append((new, post.shape[1]))
        if post.shape[1] == k and (best is None or new > best["loglik"]):
            df = k * (p + 1) + k - 1
            best = dict(loglik=new, df=df, AIC=-2 * new + 2 * df, BIC=-2 * new + np.log(n) * df, post=post,
                        coef=coef, sigma=sigma, prior=prior, cluster=post.argmax(1))
    if best:
        same = [abs(v - best["loglik"]) < .01 and m == k for v, m in liks]
        best["reached"] = np.mean(same)
    return best


# ---------------------------------------------------------------- linear mixed models (lme4, lmerTest)
class LMM:
    """y ~ X + (Z | id), by maximum likelihood (or REML), as lmer with an unstructured covariance.

    The deviance is profiled over the fixed effects and the residual variance and minimised over the relative
    Cholesky factor. Degrees of freedom are Satterthwaite's, computed as lmerTest does, from the Hessian of the
    deviance in the variance parameters.
    """

    def __init__(self, y, X, Z, ids, reml=False, starts=2):
        self.names = list(X.columns)
        y, X, Z = np.asarray(y, float), X.to_numpy(float), np.asarray(Z, float)
        keep = np.isfinite(y) & np.isfinite(X).all(1) & np.isfinite(Z).all(1)
        y, X, Z, ids = y[keep], X[keep], Z[keep], np.asarray(ids)[keep]
        self.n, self.p, self.q, self.reml = len(y), X.shape[1], Z.shape[1], reml
        _, idx = np.unique(ids, return_inverse=True)
        self.m = m = idx.max() + 1
        W = np.column_stack([X, y])
        self.ZZ = np.zeros((m, self.q, self.q))
        self.ZW = np.zeros((m, self.q, self.p + 1))
        np.add.at(self.ZZ, idx, Z[:, :, None] * Z[:, None, :])
        np.add.at(self.ZW, idx, Z[:, :, None] * W[:, None, :])
        self.WW = W.T @ W
        self.tril = np.tril_indices(self.q)
        diag = self.tril[0] == self.tril[1]
        bounds = [(0, None) if d else (None, None) for d in diag]
        best = None
        for s in range(starts):
            r = optimize.minimize(self.deviance, np.where(diag, [1., .3, .1][s % 3], 0.), method="L-BFGS-B", bounds=bounds,
                                  options=dict(maxiter=2000, maxfun=200000, ftol=1e-13, gtol=1e-7))
            r = optimize.minimize(self.deviance, r.x, method="L-BFGS-B", bounds=bounds, jac="3-point",
                                  options=dict(maxiter=2000, maxfun=200000, ftol=1e-15, gtol=1e-7))
            if best is None or r.fun < best.fun:
                best = r
        self.fit, self.theta = best, best.x
        self.beta, self.sigma2, C = self._solve(self.theta)
        self.cov = self.sigma2 * C
        self.logLik = -.5 * best.fun
        self.singular = bool((np.abs(np.linalg.svd(self._lam(self.theta))[1]) < 1e-4).any())
        self._satterthwaite()

    def _lam(self, theta):
        L = np.zeros((self.q, self.q))
        L[self.tril] = theta
        return L

    def _reduced(self, theta):
        L = self._lam(theta)
        M = np.eye(self.q) + L.T @ self.ZZ @ L
        A = L.T @ self.ZW
        R = np.linalg.cholesky(M)
        B = np.linalg.solve(R, A)
        return self.WW - np.einsum("mqi,mqj->ij", B, B), 2 * np.log(np.diagonal(R, axis1=1, axis2=2)).sum()

    def _solve(self, theta):
        S, _ = self._reduced(theta)
        C = np.linalg.inv(S[:-1, :-1])
        beta = C @ S[:-1, -1]
        rss = S[-1, -1] - S[:-1, -1] @ beta
        return beta, rss / (self.n - (self.p if self.reml else 0)), C

    def deviance(self, theta, sigma=None):
        S, logdet = self._reduced(theta)
        XX, Xy = S[:-1, :-1], S[:-1, -1]
        rss = S[-1, -1] - Xy @ np.linalg.solve(XX, Xy)
        nu = self.n - (self.p if self.reml else 0)
        extra = np.linalg.slogdet(XX)[1] if self.reml else 0.
        if sigma is None:
            return logdet + extra + nu * (1 + np.log(2 * np.pi * rss / nu))
        return logdet + extra + nu * np.log(2 * np.pi * sigma ** 2) + rss / sigma ** 2

    def _satterthwaite(self):
        v0 = np.append(self.theta, np.sqrt(self.sigma2))
        k, h = len(v0), 1e-3
        f = lambda v: self.deviance(v[:-1], v[-1])
        E = np.eye(k) * h
        H = np.zeros((k, k))
        for i in range(k):
            for j in range(i + 1):
                H[i, j] = H[j, i] = (f(v0 + E[i] + E[j]) - f(v0 + E[i] - E[j]) - f(v0 - E[i] + E[j])
                                     + f(v0 - E[i] - E[j])) / (4 * h * h)
        w, U = np.linalg.eigh(H)
        ok = w > 1e-4                                       # lmerTest drops the non-positive directions
        self.A = 2 * (U[:, ok] / w[ok]) @ U[:, ok].T
        cov = lambda v: v[-1] ** 2 * np.linalg.inv(self._reduced(v[:-1])[0][:-1, :-1])
        h = 1e-4
        self.J = np.array([(cov(v0 + np.eye(k)[i] * h) - cov(v0 - np.eye(k)[i] * h)) / (2 * h) for i in range(k)])

    def contrast(self, L):
        L = np.asarray(L, float)
        est, var = L @ self.beta, L @ self.cov @ L
        g = np.einsum("i,kij,j->k", L, self.J, L)
        df = 2 * var ** 2 / (g @ self.A @ g)
        t = est / np.sqrt(var)
        return dict(estimate=est, SE=np.sqrt(var), df=df, t=t, p=2 * stats.t.sf(abs(t), df))

    def table(self):
        t = pd.DataFrame([self.contrast(e) for e in np.eye(self.p)], index=self.names)
        t.insert(2, "low", t.estimate - 1.959964 * t.SE)
        t.insert(3, "high", t.estimate + 1.959964 * t.SE)
        return t


def design(data, factors, others=()):
    """Full factorial of the columns in `factors`, plus the columns in `others`, with an intercept."""
    X = {"(Intercept)": np.ones(len(data))}
    for r in range(1, len(factors) + 1):
        for combo in itertools.combinations(factors, r):
            X[":".join(combo)] = data[list(combo)].prod(axis=1, skipna=False).to_numpy(float)
    for o in others:
        X[o] = data[o].to_numpy(float)
    return pd.DataFrame(X)


def cell_contrasts(fit, factors, levels):
    """Pairwise contrasts of the cell means of a full factorial of +-0.5 factors (emmeans), with and without
    Tukey's adjustment for the number of cells. levels: {factor: (name at +0.5, name at -0.5)}."""
    cells = list(itertools.product(*[[(.5, levels[f][0]), (-.5, levels[f][1])] for f in factors]))
    rows = []
    for a, b in itertools.combinations(cells, 2):
        xa, xb = (design(pd.DataFrame([{f: v[0] for f, v in zip(factors, c)}]), factors).iloc[0] for c in (a, b))
        r = fit.contrast((xa - xb).reindex(fit.names).fillna(0).to_numpy())
        r["p_tukey"] = tukey(r["t"], len(cells), r["df"])
        rows.append(dict(contrast=" - ".join(" ".join(v[1] for v in c) for c in (a, b)), **r))
    return pd.DataFrame(rows).set_index("contrast")


# ---------------------------------------------------------------- factor analysis (psych::fa, fa.parallel)
def fa_ml(R, k, rotate="oblimin"):
    """fa(R, nfactors=k, fm="ml"): maximum likelihood extraction, then GPArotation's oblimin (quartimin) from the
    identity, or stats::varimax with Kaiser normalisation. Regression (Thurstone) weights for the scores."""
    p = len(R)

    def parts(psi):
        w, V = np.linalg.eigh(R / np.sqrt(np.outer(psi, psi)))
        return w[::-1], V[:, ::-1]

    def f(psi):
        w = parts(psi)[0][k:]
        return -(np.log(w) - w).sum() - p + k

    def grad(psi):
        w, V = parts(psi)
        L = np.sqrt(psi)[:, None] * V[:, :k] * np.sqrt(np.maximum(w[:k] - 1, 0))
        return np.diag(L @ L.T + np.diag(psi) - R) / psi ** 2
    start = np.clip(1 / np.diag(np.linalg.inv(R)), .005, .995)
    r = optimize.minimize(f, start, jac=grad, method="L-BFGS-B", bounds=[(.005, 1)] * p,
                          options=dict(maxiter=5000, ftol=1e-15, gtol=1e-9))
    w, V = parts(r.x)
    A = np.sqrt(r.x)[:, None] * V[:, :k] * np.sqrt(np.maximum(w[:k] - 1, 0))
    A = A * np.where(A.sum(0) < 0, -1, 1)
    Phi = np.eye(k)
    if k > 1 and rotate == "oblimin":
        A, Phi = quartimin(A)
    elif k > 1:
        h = np.sqrt((A ** 2).sum(1))[:, None]
        A = varimax(A / h) * h
    sign = np.where(A.sum(0) < 0, -1, 1)
    A, Phi = A * sign, Phi * np.outer(sign, sign)
    S = A @ Phi
    W = np.linalg.solve(R, S)
    R2 = np.diag(W.T @ S)
    return dict(loadings=A, Phi=Phi, weights=W, R2=R2, psi=r.x, objective=r.fun)


def quartimin(A, tol=1e-9, max_iter=20000):
    """Gradient projection for an oblique rotation (GPArotation::GPFoblq with oblimin, gam = 0)."""
    k = A.shape[1]
    T, al, N = np.eye(k), 1., np.ones((k, k)) - np.eye(k)

    def vg(T):
        L = A @ np.linalg.inv(T).T
        L2 = L ** 2 @ N
        return (L ** 2 * L2).sum() / 4, -(L.T @ (L * L2) @ np.linalg.inv(T)).T, L
    f, G, L = vg(T)
    for _ in range(max_iter):
        Gp = G - T * (T * G).sum(0)
        s = np.sqrt((Gp ** 2).sum())
        if s < tol:
            break
        al *= 2
        for _ in range(30):
            X = T - al * Gp
            Tn = X / np.sqrt((X ** 2).sum(0))
            fn, Gn, Ln = vg(Tn)
            if f - fn > .5 * s ** 2 * al:
                break
            al /= 2
        T, f, G, L = Tn, fn, Gn, Ln
    return L, T.T @ T


def varimax(A, tol=1e-12, max_iter=5000):
    T, d = np.eye(A.shape[1]), 0
    for _ in range(max_iter):
        z = A @ T
        u, s, v = np.linalg.svd(A.T @ (z ** 3 - z * (z ** 2).mean(0)))
        T, old, d = u @ v, d, s.sum()
        if d < old * (1 + tol):
            break
    return A @ T


def fa_parallel(Z, rng, n_iter=20):
    """fa.parallel(Z, fm="ml"): eigenvalues of the one-factor common-variance matrix, against 20 random normal
    and 20 resampled data sets. Returns the number of factors suggested (observed above the simulated mean)."""
    def values(D):
        R = np.corrcoef(D, rowvar=False)
        h = 1 - fa_ml(R, 1)["psi"]
        R = R.copy()
        np.fill_diagonal(R, h)
        return np.sort(np.linalg.eigvalsh(R))[::-1]
    obs = values(Z)
    sims = [values(rng.standard_normal(Z.shape)) for _ in range(n_iter)]
    sims += [values(np.column_stack([rng.choice(c, len(c)) for c in Z.T])) for _ in range(n_iter)]
    below = np.flatnonzero(obs <= np.mean(sims, 0))
    return int(below[0]) if len(below) else Z.shape[1], obs, np.mean(sims, 0)
