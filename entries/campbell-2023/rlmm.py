"""Mixed models with one random intercept: REML, and the robust version of Koller (2016).

The paper (Methods, "Evaluating Assumptions of the General Linear Model") uses robust linear mixed
effects models "that down-weighted observations with excessively high residual values", citing
Koller (2016), the R package robustlmm. R is not available in this Python environment, so the
estimator is written here from that article:

- psi: the smoothed Huber function with k = 1.345 and s = 10, for residuals and random effects
  (the package's default, a standard choice, as the paper and its code name none);
- scales: Design Adaptive Scale estimates with the squared weights of Huber's Proposal 2, the tau
  of each residual and random effect found by quadrature (the package's method "DAStau"). The
  tuning constant of the scale weights is k_sigma. The authors' R code calls rlmer with no setting,
  and the package's default is then that of psi, 1.345 (`rho.sigma.e <- psi2propII(rho.e)`, setting
  "RSEn"); the notebook prints these lines from releases before and after the code's date. 2.28 is the
  package's optional setting "RSEa", run as a variant;
- standard errors: from the linear approximation of the estimates.

p-values follow the authors' deposited code (code/Analysis scripts in R/bandit_functions.R,
pvalue.rlmerMod): the robust t with the Satterthwaite degrees of freedom of the matching
non-robust REML model. Contrasts follow emmeans on a robust model: a normal distribution.
"""
import numpy as np
from scipy import optimize, stats

_gh_x, _gh_w = np.polynomial.hermite_e.hermegauss(30)
_gh_w = _gh_w / _gh_w.sum()
_fine = np.linspace(-10, 10, 20001)
_pdf = stats.norm.pdf(_fine) * (_fine[1] - _fine[0])


class SmoothHuber:
    def __init__(self, k=1.345, s=10.0):
        self.k, self.s = k, s
        a = s ** (1 / (s + 1))
        self.c = k - a ** (-s)
        self.d = self.c - a

    def psi(self, x):
        out = np.array(x, float)
        far = np.abs(out) > self.c  # only these leave the straight part
        t = out[far]
        out[far] = np.sign(t) * (self.k - 1 / (np.abs(t) - self.d) ** self.s)
        return out

    def dpsi(self, x):
        ax = np.abs(x)
        return np.where(ax <= self.c, 1.0, self.s / np.maximum(ax - self.d, 1e-9) ** (self.s + 1))

    def w(self, x):
        x = np.asarray(x, float)
        out = np.ones(x.shape)
        far = np.abs(x) > self.c
        t = np.abs(x[far])
        out[far] = (self.k - 1 / (t - self.d) ** self.s) / t
        return out


_U, _V = (g.ravel() for g in np.meshgrid(_gh_x, _gh_x, indexing="ij"))
_WW = np.outer(_gh_w, _gh_w).ravel()
_half = (_U > 0) | ((_U == 0) & (_V > 0))  # r changes only its sign with (u, v), so half the nodes do
_U, _V, _WW = _U[_half], _V[_half], 2 * _WW[_half]


def _tau(a, s, wsig, kappa, psi_scaled, start=None):
    """tau solving E[w(r/tau) ((r/tau)^2 - kappa)] = 0 for r = u - a psi(u)/E[psi'] + s v."""
    key, idx = np.unique(np.round(np.column_stack([a, s]), 8), axis=0, return_inverse=True)
    idx = idx.ravel()
    r2 = (_U - key[:, :1] * psi_scaled(_U) + key[:, 1:] * _V) ** 2
    t2 = r2 @ _WW
    if start is not None:
        t2 = np.zeros(len(key))
        t2[idx] = start ** 2
    for _ in range(200):
        w = wsig(np.sqrt(r2 / t2[:, None])) * _WW
        new = (w * r2).sum(1) / (kappa * w.sum(1))
        step = np.abs(new - t2).max()
        t2 = new
        if step < 1e-9:
            break
    return np.sqrt(t2)[idx]


def _reml_dev(par, y, X, Z, n_g):
    """REML deviance as a function of (theta = sd ratio, log sigma)."""
    theta, ls = par
    V = np.eye(len(y)) + theta ** 2 * (Z @ Z.T)
    L = np.linalg.cholesky(V)
    Xs, ys = np.linalg.solve(L, X), np.linalg.solve(L, y)
    XtX = Xs.T @ Xs
    b = np.linalg.solve(XtX, Xs.T @ ys)
    rss = np.sum((ys - Xs @ b) ** 2)
    n, p = X.shape
    return (2 * np.log(np.diag(L)).sum() + np.linalg.slogdet(XtX)[1] + rss / np.exp(2 * ls)
            + (n - p) * 2 * ls), b, XtX, rss


def reml(y, X, groups):
    """REML fit of y = X beta + (1 | groups), with Satterthwaite degrees of freedom."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    Z = (np.asarray(groups)[:, None] == np.unique(groups)[None, :]).astype(float)
    n, p = X.shape

    def prof(theta):
        _, _, _, rss = _reml_dev((theta, 0.0), y, X, Z, None)
        return _reml_dev((theta, 0.5 * np.log(rss / (n - p))), y, X, Z, None)[0]
    grid = np.concatenate([[0], np.geomspace(0.01, 20, 60)])
    vals = [prof(t) for t in grid]
    i = int(np.argmin(vals))
    theta = 0.0
    if i > 0:
        lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
        theta = optimize.minimize_scalar(prof, bounds=(lo, hi), method="bounded",
                                         options=dict(xatol=1e-7)).x
    _, beta, XtX, rss = _reml_dev((theta, 0.0), y, X, Z, None)
    s2 = rss / (n - p)

    def vc(vb, ve):
        V = ve * np.eye(n) + vb * (Z @ Z.T)
        return np.linalg.inv(X.T @ np.linalg.solve(V, X))

    cov = vc(theta ** 2 * s2, s2)
    if theta < 1e-3:  # singular fit: only the residual variance is estimated
        df = np.full(p, float(n - p))
    else:
        th = np.array([theta ** 2 * s2, s2])

        def info():  # expected information of the two variances under REML
            V = th[1] * np.eye(n) + th[0] * (Z @ Z.T)
            Vi = np.linalg.inv(V)
            P = Vi - Vi @ X @ cov @ X.T @ Vi
            G = [Z @ Z.T, np.eye(n)]
            return np.array([[0.5 * np.trace(P @ a @ P @ b) for b in G] for a in G])
        A = np.linalg.inv(info())
        h = 1e-4 * th
        g = np.array([(np.diag(vc(th[0] + h[0], th[1])) - np.diag(vc(th[0] - h[0], th[1]))) / (2 * h[0]),
                      (np.diag(vc(th[0], th[1] + h[1])) - np.diag(vc(th[0], th[1] - h[1]))) / (2 * h[1])])
        df = 2 * np.diag(cov) ** 2 / np.einsum("ij,ik,kj->j", g, A, g)
    return dict(beta=beta, cov=cov, theta=theta, sigma=np.sqrt(s2), df=df)


def rlmer(y, X, groups, k_sigma=1.345, k=1.345, max_iter=1000, tol=1e-7):
    """Robust fit of y = X beta + (1 | groups). Returns estimates, covariance, df and weights."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    Z = (np.asarray(groups)[:, None] == np.unique(groups)[None, :]).astype(float)
    n, p = X.shape
    q = Z.shape[1]
    f, fs = SmoothHuber(k), SmoothHuber(k_sigma)
    lam = np.sum(_pdf * f.dpsi(_fine))
    c = np.sum(_pdf * f.psi(_fine) ** 2) / lam ** 2

    def wsig(x):
        return fs.w(x) ** 2
    kappa = np.sum(_pdf * wsig(_fine) * _fine ** 2) / np.sum(_pdf * wsig(_fine))

    def psi_scaled(u):
        return f.psi(u) / lam
    init = reml(y, X, groups)
    theta, sigma, beta = max(init["theta"], 0.0), init["sigma"], init["beta"].copy()
    if theta < 1e-3:
        theta = 0.3  # the robust fit may find a variance where REML finds none
    b = np.zeros(q)

    def linear(theta):
        W = np.hstack([X, theta * Z])
        G = W.T @ W
        G[np.arange(p, p + q), np.arange(p, p + q)] += 1.0
        return W, np.linalg.inv(G)

    def taus(theta, te=None, tb=None):
        W, M = linear(theta)
        A = W @ M @ W.T
        B = W @ M[:, p:]
        a = np.diag(A)
        s2 = c * (np.sum(A ** 2, 1) - a ** 2) + c * np.sum(B ** 2, 1)
        te = _tau(a, np.sqrt(s2), wsig, kappa, psi_scaled, te)
        Mb = M[p:, p:]
        K = M[p:] @ W.T
        ab = np.diag(Mb)
        s2b = c * (np.sum(Mb ** 2, 1) - ab ** 2) + c * np.sum(K ** 2, 1)
        return te, _tau(ab, np.sqrt(s2b), wsig, kappa, psi_scaled, tb)

    converged = False
    te, tb = taus(theta)
    for it in range(max_iter):
        old = np.concatenate([beta, [sigma, theta]])
        W = np.hstack([X, theta * Z])
        for _ in range(100):
            e = y - W @ np.concatenate([beta, b])
            we, wb = f.w(e / sigma), f.w(b / sigma)
            G = (W * we[:, None]).T @ W
            G[np.arange(p, p + q), np.arange(p, p + q)] += wb
            sol = np.linalg.solve(G, W.T @ (we * y))
            step = np.max(np.abs(sol - np.concatenate([beta, b])))
            beta, b = sol[:p], sol[p:]
            if step < 1e-10:
                break
        e = y - W @ np.concatenate([beta, b])
        ws = wsig(e / (te * sigma))
        sigma = np.sqrt(np.sum(ws * e ** 2) / (kappa * np.sum(te ** 2 * ws)))
        if theta > 0:
            wsb = wsig(b / (tb * sigma))
            theta *= np.sqrt(np.sum(wsb * b ** 2) / (kappa * sigma ** 2 * np.sum(tb ** 2 * wsb)))
            if theta < 1e-3:
                theta = 0.0
            te, tb = taus(theta, te, tb)
        if np.max(np.abs(np.concatenate([beta, [sigma, theta]]) - old)) < tol:
            converged = True
            break
    W, M = linear(theta)
    Mx = M[:p]
    cov = sigma ** 2 * c * (Mx @ W.T @ W @ Mx.T + Mx[:, p:] @ Mx[:, p:].T)
    return dict(beta=beta, cov=cov, theta=theta, sigma=sigma, df=init["df"], we=we, wb=wb,
                converged=converged, n_iter=it + 1)


def design(alc, hd, cov=None, ref_hd=False):
    """Treatment-coded design of stim_type * Grp (* covariate), as in the authors' R code.

    R orders levels alphabetically, so alcohol ("alc") is the reference cue throughout. Controls
    are the reference group in chunks 1 to 3 of aud_bandit.Rmd, and hazardous drinkers from chunk 4
    on (relevel). Columns: 1, non, grp, non:grp and, with a covariate, the same four times it.
    """
    non = 1.0 - np.asarray(alc, float)
    g = np.asarray(hd, float)
    g = 1 - g if ref_hd else g
    D = np.column_stack([np.ones_like(g), non, g, non * g])
    if cov is not None:
        D = np.hstack([D, D * np.asarray(cov, float)[:, None]])
    return D


def cell(alc, hd, slope=False, three=False, ref_hd=False):
    """The row of the design for one cell (its mean, or its covariate slope)."""
    r = design([alc], [hd], None, ref_hd)[0]
    if not three:
        return r
    return np.concatenate([np.zeros(4), r]) if slope else np.concatenate([r, np.zeros(4)])


def contrast(fit, L):
    """Estimate, SE and two-sided normal p of the contrast L beta (emmeans on a robust model)."""
    est = float(L @ fit["beta"])
    se = float(np.sqrt(L @ fit["cov"] @ L))
    return est, se, float(2 * stats.norm.sf(abs(est / se)))


def bh2(p1, p2):
    """Benjamini-Hochberg adjusted p-values of two tests."""
    lo, hi = min(p1, p2), max(p1, p2)
    a_lo = min(2 * lo, hi)
    return (a_lo, hi) if p1 <= p2 else (hi, a_lo)


def coef_table(fit):
    """Estimate, SE, t, Satterthwaite df, p by t (reading a) and by the normal (reading b)."""
    se = np.sqrt(np.diag(fit["cov"]))
    t = fit["beta"] / se
    return np.column_stack([fit["beta"], se, t, fit["df"], 2 * stats.t.sf(np.abs(t), fit["df"]),
                            2 * stats.norm.sf(np.abs(t))])
