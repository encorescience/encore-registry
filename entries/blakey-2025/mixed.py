"""Mixed models as lme4 fits them, written in JAX, for the models of Blakey et al. (2025).

The paper fits its models in R with lme4 (glmer, Laplace approximation, nAGQ = 1; lmer with ML
or REML) and tests LMM terms with lmerTest (Satterthwaite). R is not available in the registry's
locked Python environments, so this module implements the same objective functions:

- GLMM (binomial, logit): the Laplace deviance lme4 minimises in its second stage,
  sum of deviance residuals + |u|^2 + log det(Lambda' Z' W Z Lambda + I), at the conditional
  mode u found by penalised iteratively reweighted least squares, minimised jointly over the
  relative covariance factor theta and the fixed effects beta (Bates et al. 2015, J Stat Softw
  67(1), section 5 and the lme4 GLMM vignette). The minimum, and so the likelihood ratio tests
  of nested models, do not depend on the optimiser; lme4's bobyqa is replaced by L-BFGS-B with
  exact gradients from JAX (a standard choice; it cannot change a converged optimum).
- LMM: the profiled ML or REML deviance of lme4 (Bates et al. 2015, equations 34 and 41).
- Satterthwaite F tests as lmerTest computes them (Kuznetsova et al. 2017, J Stat Softw 82(13)):
  the covariance of the variance parameters (theta, sigma) is twice the inverse of the Hessian
  of the deviance in those parameters, and the gradient of the contrast's variance in them gives
  the denominator degrees of freedom; multi-df tests use the eigen-decomposition of L C L'.
- Kenward-Roger standard errors and df as pbkrtest computes them (vcovAdj, Lb_ddf), with the
  arguments emmeans passes for an ML fit (`kenward_roger`).

Random effects: each term of a model is (group codes, an n x k matrix of the term's columns,
correlated or not). A correlated term (lme4 `|`) has a k x k lower-triangular factor; an
uncorrelated one (lme4 `||`, with numeric columns as in the paper's code) has k independent
standard deviations. theta holds them in that order, with the diagonal elements bounded below
by 0, as lme4 does.
"""

from __future__ import annotations

import os

os.environ.setdefault("XLA_FLAGS", "--xla_force_host_platform_device_count=1")

from dataclasses import dataclass, field

import jax
import jax.numpy as jnp
import numpy as np
from scipy import optimize, stats

jax.config.update("jax_enable_x64", True)


@dataclass
class RETerm:
    """One random-effects term: `codes` (n ints, 0..L-1), `cols` (n x k), `correlated`."""

    name: str
    codes: np.ndarray
    cols: np.ndarray
    colnames: list
    correlated: bool

    @property
    def k(self):
        return self.cols.shape[1]

    @property
    def nlevels(self):
        return int(self.codes.max()) + 1

    @property
    def ntheta(self):
        return self.k * (self.k + 1) // 2 if self.correlated else self.k


@dataclass
class Structure:
    """The random-effects structure, flattened for JAX."""

    terms: list
    n: int = 0
    q: int = 0
    idx: np.ndarray = None     # n x m column index into u for each nonzero of Z
    vals: np.ndarray = None    # n x m values of Z
    theta_lower: np.ndarray = None
    theta_start: np.ndarray = None
    lam_maps: list = field(default_factory=list)

    def __post_init__(self):
        self.n = self.terms[0].cols.shape[0]
        idx, vals, lower, start = [], [], [], []
        offset = 0
        for t in self.terms:
            # columns of u for this term: level-major, k per level
            base = offset + t.codes.astype(int) * t.k
            idx.append(base[:, None] + np.arange(t.k)[None, :])
            vals.append(t.cols)
            if t.correlated:
                tril = np.tril_indices(t.k)
                lower += [0.0 if i == j else -np.inf for i, j in zip(*tril)]
                start += [1.0 if i == j else 0.0 for i, j in zip(*tril)]
            else:
                lower += [0.0] * t.k
                start += [1.0] * t.k
            offset += t.nlevels * t.k
        self.q = offset
        self.idx = np.concatenate(idx, axis=1)
        self.vals = np.concatenate(vals, axis=1).astype(float)
        self.theta_lower = np.array(lower)
        self.theta_start = np.array(start)
        self.ntheta = len(lower)

    def factors(self, theta):
        """The per-term k x k factors T (Lambda is block-diagonal in them)."""
        out, pos = [], 0
        for t in self.terms:
            if t.correlated:
                m = t.ntheta
                T = jnp.zeros((t.k, t.k)).at[np.tril_indices(t.k)].set(theta[pos:pos + m])
            else:
                m = t.k
                T = jnp.diag(theta[pos:pos + m])
            out.append(T)
            pos += m
        return out

    def zl_rows(self, theta):
        """For each observation, the nonzero values of its row of Z Lambda (n x m)."""
        rows, c = [], 0
        for t, T in zip(self.terms, self.factors(theta)):
            v = jnp.asarray(self.vals[:, c:c + t.k])
            rows.append(v @ T)   # row of Z_i times T
            c += t.k
        return jnp.concatenate(rows, axis=1)

    def crossprod(self, theta, w):
        """Lambda' Z' W Z Lambda as a dense q x q matrix."""
        V = self.zl_rows(theta)
        outer = (w[:, None, None] * V[:, :, None] * V[:, None, :])
        ii = np.broadcast_to(self.idx[:, :, None], outer.shape)
        jj = np.broadcast_to(self.idx[:, None, :], outer.shape)
        A = jnp.zeros((self.q, self.q)).at[ii.ravel(), jj.ravel()].add(outer.ravel())
        return A, V

    def zl_times(self, V, u):
        """Z Lambda u."""
        return jnp.sum(V * u[self.idx], axis=1)

    def zl_t_times(self, V, r):
        """(Z Lambda)' r."""
        return jnp.zeros(self.q).at[self.idx.ravel()].add((V * r[:, None]).ravel())


def diagonal_start(S, value):
    """theta with `value` on every diagonal element and 0 elsewhere."""
    return np.where(np.isfinite(S.theta_lower), value, 0.0)


def _boundary_restarts(f, res, ntheta_lower, bounds, opts, step=0.1, rounds=10):
    """Restart L-BFGS-B from the best fit with each variance parameter that sits on its bound of
    0 moved to `step`, one at a time, keeping any lower deviance, until no restart improves it.

    A diagonal element of theta at 0 has a zero derivative there (the deviance is even in it), so a
    gradient method that reaches it cannot leave it, though a fit with that element away from 0
    may be lower; lme4's derivative-free bobyqa does leave it. The step is a standard choice: it
    moves the start, not the minimum, and any restart is kept only if it lowers the deviance.
    """
    lower = np.asarray(ntheta_lower)
    on_bound = lambda x: [k for k in range(len(lower)) if lower[k] == 0 and abs(x[k]) < 1e-4]
    for _ in range(rounds):
        improved = False
        for k in on_bound(res.x):
            s0 = np.array(res.x, float)
            s0[k] = step
            r = optimize.minimize(f, s0, jac=True, method="L-BFGS-B", bounds=bounds, options=opts)
            if r.fun < res.fun - 1e-7:
                res, improved = r, True
        if not improved:
            break
    return res


# ---------------------------------------------------------------- binomial GLMM (Laplace)

def _bern_dev(y, eta):
    # deviance residuals of a Bernoulli response: -2 log p(y | eta)
    return 2.0 * (jnp.logaddexp(0.0, eta) - y * eta)


def _newton_step(S, theta, beta, X, y, u):
    eta0 = X @ beta
    V = S.zl_rows(theta)
    eta = eta0 + S.zl_times(V, u)
    mu = jax.nn.sigmoid(eta)
    w = mu * (1 - mu)
    A, _ = S.crossprod(theta, w)
    A = A + jnp.eye(S.q)
    g = S.zl_t_times(V, y - mu) - u
    L = jnp.linalg.cholesky(A)
    du = jax.scipy.linalg.cho_solve((L, True), g)
    return u + du


def _laplace(S, theta, beta, X, y, u):
    eta = X @ beta + S.zl_times(S.zl_rows(theta), u)
    mu = jax.nn.sigmoid(eta)
    w = mu * (1 - mu)
    A, _ = S.crossprod(theta, w)
    L = jnp.linalg.cholesky(A + jnp.eye(S.q))
    return jnp.sum(_bern_dev(y, eta)) + jnp.sum(u ** 2) + 2 * jnp.sum(jnp.log(jnp.diag(L)))


@dataclass
class GLMMFit:
    deviance: float
    beta: np.ndarray
    theta: np.ndarray
    names: list
    vcov: np.ndarray
    vcov_rx: np.ndarray
    u: np.ndarray
    converged: bool
    nit: int
    nobs: int
    npar: int

    @property
    def loglik(self):
        return -self.deviance / 2

    def coef_table(self):
        se = np.sqrt(np.diag(self.vcov))
        z = self.beta / se
        return {n: (b, s, zz, 2 * stats.norm.sf(abs(zz))) for n, b, s, zz in zip(self.names, self.beta, se, z)}


def fit_glmm(X, names, y, S: Structure, theta0=None, maxiter=3000, restarts=False):
    """Fit a binomial GLMM by minimising the Laplace deviance over (theta, beta).

    Starts: theta as lme4 starts it (1 on the diagonals, 0 elsewhere) or, when `theta0` is given,
    the estimate of the larger model this one is nested in; and theta at 0.5 on the diagonals.
    beta starts from the GLM without random effects. The best fit is restarted once and the lowest
    deviance kept. The starts are fixed, so the fits involve no random draws; they are several
    because the deviance surface of these models has local minima (lme4's single bobyqa run
    stops in them too: see the notebook). With `restarts`, the fit is then restarted from each
    variance parameter on its bound of 0 (`_boundary_restarts`).
    """
    X = jnp.asarray(X, float)
    y = jnp.asarray(y, float)
    p = X.shape[1]
    state = {"u": jnp.zeros(S.q)}

    def pdev(theta, beta, u):
        eta = X @ beta + S.zl_times(S.zl_rows(theta), u)
        return jnp.sum(_bern_dev(y, eta)) + jnp.sum(u ** 2)

    @jax.jit
    def mode(theta, beta, u0):
        # Newton iterations to the conditional mode, with step halving when the penalised
        # deviance does not decrease (as lme4's PIRLS does), stopped when the step is below 1e-10
        def cond(c):
            i, u, step = c
            return (i < 100) & (step > 1e-10)

        def body(c):
            i, u, _ = c
            du = _newton_step(S, theta, beta, X, y, u) - u
            d0 = pdev(theta, beta, u)

            def hcond(h):
                k, f = h
                return (k < 30) & (pdev(theta, beta, u + f * du) > d0 + 1e-12)

            def hbody(h):
                k, f = h
                return k + 1, f / 2

            _, f = jax.lax.while_loop(hcond, hbody, (0, 1.0))
            un = u + f * du
            return i + 1, un, jnp.max(jnp.abs(un - u))
        return jax.lax.while_loop(cond, body, (0, u0, jnp.inf))[1]

    @jax.jit
    def obj(par, u_star):
        theta, beta = par[:S.ntheta], par[S.ntheta:]
        # one Newton step from the (detached) mode gives the exact derivative of the mode
        u = _newton_step(S, theta, beta, X, y, jax.lax.stop_gradient(u_star))
        return _laplace(S, theta, beta, X, y, u)

    vg = jax.jit(jax.value_and_grad(obj))

    def f(par):
        par = jnp.asarray(par)
        u = mode(par[:S.ntheta], par[S.ntheta:], state["u"])
        if not bool(jnp.all(jnp.isfinite(u))):
            u = mode(par[:S.ntheta], par[S.ntheta:], jnp.zeros(S.q))
        state["u"] = u
        v, g = vg(par, u)
        if not np.isfinite(float(v)):
            return 1e10, np.zeros(len(par))
        return float(v), np.asarray(g)

    import statsmodels.api as sm
    glm = sm.GLM(np.asarray(y), np.asarray(X), family=sm.families.Binomial()).fit()
    th_first = S.theta_start if theta0 is None else np.asarray(theta0, float)
    starts = [np.concatenate([th_first, glm.params]), np.concatenate([diagonal_start(S, 0.5), glm.params])]
    bounds = [(lo if np.isfinite(lo) else None, None) for lo in S.theta_lower] + [(None, None)] * p
    opts = {"maxiter": maxiter, "maxfun": 4 * maxiter, "ftol": 1e-13, "gtol": 1e-7}
    res = None
    for start in starts:
        state["u"] = jnp.zeros(S.q)
        r = optimize.minimize(f, start, jac=True, method="L-BFGS-B", bounds=bounds, options=opts)
        if res is None or r.fun < res.fun:
            res = r
    # restart once from the best point, with a fresh quasi-Newton memory
    r = optimize.minimize(f, res.x, jac=True, method="L-BFGS-B", bounds=bounds, options=opts)
    if r.fun < res.fun:
        res = r
    if restarts:
        res = _boundary_restarts(f, res, np.concatenate([S.theta_lower, np.full(p, -np.inf)]), bounds, opts)
    par = res.x
    state["u"] = jnp.zeros(S.q)
    theta, beta = par[:S.ntheta], par[S.ntheta:]
    u = mode(jnp.asarray(theta), jnp.asarray(beta), state["u"])
    dev = float(_laplace(S, jnp.asarray(theta), jnp.asarray(beta), X, y, u))

    # vcov of beta: lme4 (>= 1.1-8) inverts the Hessian of the deviance in (theta, beta) and
    # falls back on RX when that Hessian is not positive definite; both are kept.
    eta = X @ beta + S.zl_times(S.zl_rows(theta), u)
    mu = jax.nn.sigmoid(eta)
    w = mu * (1 - mu)
    A, V = S.crossprod(jnp.asarray(theta), w)
    A = A + jnp.eye(S.q)
    ZLtWX = jnp.zeros((S.q, p))
    for j in range(p):
        ZLtWX = ZLtWX.at[:, j].set(S.zl_t_times(V, w * X[:, j]))
    XtWX = X.T @ (w[:, None] * X)
    schur = XtWX - ZLtWX.T @ jnp.linalg.solve(A, ZLtWX)
    vcov_rx = np.asarray(jnp.linalg.inv(schur))
    vcov = vcov_rx
    # The Hessian is taken over beta and the theta elements not on their bound of 0: a variance
    # estimated at exactly 0 has no curvature to invert (an approximation of lme4's
    # finite-difference Hessian, which straddles the bound).
    try:
        h = np.asarray(jax.hessian(lambda pp: obj(pp, u))(jnp.asarray(par)))
        h = (h + h.T) / 2
        active = np.concatenate([~(np.isfinite(S.theta_lower) & (np.abs(theta) < 1e-4)),
                                 np.ones(p, bool)])
        ha = h[np.ix_(active, active)]
        hinv = np.linalg.inv(ha / 2)
        vb = hinv[-p:, -p:]
        if np.all(np.linalg.eigvalsh(ha) > 0) and np.all(np.diag(vb) > 0):
            vcov = vb
    except Exception:
        pass
    return GLMMFit(dev, np.asarray(beta), np.asarray(theta), list(names), vcov, vcov_rx,
                   np.asarray(u), bool(res.success), int(res.nit), int(X.shape[0]),
                   int(S.ntheta + p))


def lrt(reduced, full):
    """Likelihood ratio test of nested fits: chi-square, df, p."""
    chi = reduced.deviance - full.deviance
    df = full.npar - reduced.npar
    return chi, df, float(stats.chi2.sf(max(chi, 0.0), df))


# ---------------------------------------------------------------- LMM (ML / REML)

def _lmm_parts(S, theta, X, y):
    n, p = X.shape
    A, V = S.crossprod(theta, jnp.ones(n))
    A = A + jnp.eye(S.q)
    L = jnp.linalg.cholesky(A)
    ZLtX = jnp.stack([S.zl_t_times(V, X[:, j]) for j in range(p)], axis=1)
    ZLty = S.zl_t_times(V, y)
    # solve the penalised least squares system by blocks
    RZX = jax.scipy.linalg.solve_triangular(L, ZLtX, lower=True)
    cu = jax.scipy.linalg.solve_triangular(L, ZLty, lower=True)
    XtX = X.T @ X - RZX.T @ RZX
    RX = jnp.linalg.cholesky(XtX)
    Xty = X.T @ y - RZX.T @ cu
    beta = jax.scipy.linalg.cho_solve((RX, True), Xty)
    u = jax.scipy.linalg.solve_triangular(L.T, cu - RZX @ beta, lower=False)
    resid = y - X @ beta - S.zl_times(V, u)
    pwrss = jnp.sum(resid ** 2) + jnp.sum(u ** 2)
    ldL2 = 2 * jnp.sum(jnp.log(jnp.diag(L)))
    ldRX2 = 2 * jnp.sum(jnp.log(jnp.diag(RX)))
    return beta, u, pwrss, ldL2, ldRX2, RX


def _lmm_dev(S, theta, X, y, reml):
    n, p = X.shape
    beta, u, pwrss, ldL2, ldRX2, RX = _lmm_parts(S, theta, X, y)
    if reml:
        nmp = n - p
        return ldL2 + ldRX2 + nmp * (1 + jnp.log(2 * jnp.pi * pwrss / nmp))
    return ldL2 + n * (1 + jnp.log(2 * jnp.pi * pwrss / n))


@dataclass
class LMMFit:
    deviance: float
    beta: np.ndarray
    theta: np.ndarray
    sigma: float
    names: list
    vcov: np.ndarray
    reml: bool
    converged: bool
    nobs: int
    npar: int
    S: Structure = None
    X: np.ndarray = None
    y: np.ndarray = None

    @property
    def loglik(self):
        return -self.deviance / 2

    def coef_table(self):
        se = np.sqrt(np.diag(self.vcov))
        return {n: (b, s, b / s) for n, b, s in zip(self.names, self.beta, se)}


def fit_lmm(X, names, y, S: Structure, reml=False, theta0=None, maxiter=5000, restarts=False):
    """Fit an LMM by minimising lme4's profiled deviance over theta.

    Starts: lme4's start, theta at 0.1, 0.5 and 2 on the diagonals (0 elsewhere), and, when
    `theta0` is given, the estimate of a related model; the lowest deviance is kept. Fixed starts,
    no random draws. With `restarts`, the best fit is then restarted from each variance parameter
    on its bound of 0 (`_boundary_restarts`).
    """
    Xj = jnp.asarray(X, float)
    yj = jnp.asarray(y, float)
    n, p = X.shape
    vg = jax.jit(jax.value_and_grad(lambda th: _lmm_dev(S, th, Xj, yj, reml)))

    def f(th):
        v, g = vg(jnp.asarray(th))
        if not np.isfinite(float(v)):
            return 1e10, np.zeros(len(th))
        return float(v), np.asarray(g)

    bounds = [(lo if np.isfinite(lo) else None, None) for lo in S.theta_lower]
    best = None
    opts = {"maxiter": maxiter, "maxfun": 4 * maxiter, "ftol": 1e-13, "gtol": 1e-7}
    starts = [S.theta_start] + [diagonal_start(S, v) for v in (0.1, 0.5, 2.0)]
    if theta0 is not None:
        starts.append(np.asarray(theta0, float))
    for s0 in starts:
        res = optimize.minimize(f, s0, jac=True, method="L-BFGS-B", bounds=bounds, options=opts)
        if best is None or res.fun < best.fun:
            best = res
    if restarts:
        best = _boundary_restarts(f, best, S.theta_lower, bounds, opts)
    th = jnp.asarray(best.x)
    beta, u, pwrss, ldL2, ldRX2, RX = _lmm_parts(S, th, Xj, yj)
    sigma2 = float(pwrss) / (n - p if reml else n)
    RXi = jnp.linalg.inv(RX)
    vcov = sigma2 * np.asarray(RXi.T @ RXi)
    dev = float(_lmm_dev(S, th, Xj, yj, reml))
    return LMMFit(dev, np.asarray(beta), np.asarray(best.x), float(np.sqrt(sigma2)), list(names), vcov,
                  reml, bool(best.success), n, S.ntheta + p + 1, S, np.asarray(X, float), np.asarray(y, float))


def _devfun_vp(S, X, y, reml, varpar):
    """lmerTest's devfun_vp: the deviance as a function of (theta, sigma)."""
    theta, sigma = varpar[:-1], varpar[-1]
    sigma2 = sigma ** 2
    n, p = X.shape
    beta, u, pwrss, ldL2, ldRX2, RX = _lmm_parts(S, theta, X, y)
    dev = ldL2 + pwrss / sigma2 + n * jnp.log(2 * jnp.pi * sigma2)
    if reml:
        dev = dev + ldRX2 - p * jnp.log(2 * jnp.pi * sigma2)
    return dev


def _covbeta(S, X, y, varpar):
    theta, sigma = varpar[:-1], varpar[-1]
    *_, RX = _lmm_parts(S, theta, X, y)
    RXi = jnp.linalg.inv(RX)
    return sigma ** 2 * (RXi.T @ RXi)


def satterthwaite(fit: LMMFit, L):
    """F test of L beta = 0 with Satterthwaite's denominator df, as lmerTest computes it.

    Returns F, numerator df, denominator df, p.
    """
    L = np.atleast_2d(np.asarray(L, float))
    X, y, S = jnp.asarray(fit.X), jnp.asarray(fit.y), fit.S
    vp = jnp.concatenate([jnp.asarray(fit.theta), jnp.asarray([fit.sigma])])
    h = np.asarray(jax.hessian(lambda v: _devfun_vp(S, X, y, fit.reml, v))(vp))
    A = 2 * np.linalg.pinv((h + h.T) / 2)
    C = np.asarray(_covbeta(S, X, y, vp))
    jac = np.asarray(jax.jacfwd(lambda v: _covbeta(S, X, y, v))(vp))  # p x p x m
    LCL = L @ C @ L.T
    d, P = np.linalg.eigh(LCL)
    q = L.shape[0]
    PL = P.T @ L
    nu = np.empty(q)
    for i in range(q):
        g = np.einsum("a,abm,b->m", PL[i], jac, PL[i])
        nu[i] = 2 * d[i] ** 2 / (g @ A @ g)
    t2 = (PL @ fit.beta) ** 2 / d
    F = t2.sum() / q
    if q == 1:
        ddf = nu[0]
    else:
        E = np.sum(nu[nu > 2] / (nu[nu > 2] - 2))
        ddf = 2 * E / (E - q) if E > q else np.nan
    return float(F), q, float(ddf), float(stats.f.sf(F, q, ddf))


def tukey_p(t, df, k=3):
    """Tukey-adjusted p for one of the pairwise comparisons of k means (emmeans 'tukey')."""
    from scipy.stats import studentized_range
    return float(studentized_range.sf(abs(t) * np.sqrt(2), k, df if np.isfinite(df) else 1e6))


# ---------------------------------------------------------------- Kenward-Roger (pbkrtest)

def kenward_roger(fit: LMMFit, L, w_factor=2.0, V0=None):
    """Kenward-Roger adjusted covariance of beta and denominator df for L beta (Kenward & Roger
    1997, Biometrics 53; as pbkrtest's vcovAdj and Lb_ddf compute them, which emmeans uses for
    lmer models). `fit` must be a REML fit (pbkrtest refits an ML model with REML). Variance
    parameters are the variances and covariances of each random-effects term and the residual
    variance; those estimated at 0 are kept, as pbkrtest keeps them. W is the inverse of the
    expected information, 1/2 tr(P G_i P G_j).

    `V0`: the unadjusted covariance of beta used in the df (pbkrtest's Lb_ddf(L, V0, Vadj)).
    emmeans, given an ML fit, passes that fit's vcov as V0 and takes Vadj (with P and W) from
    the REML refit (emmeans, emm_basis.merMod: unadjV = vcov(object), adjV =
    pbkrtest::vcovAdj(object), which refits with REML). Default: Phi of `fit`.

    Returns (adjusted covariance of beta, list of (estimate, SE, df) for the rows of L).
    """
    X = np.asarray(fit.X)
    n, p = X.shape
    s2 = fit.sigma ** 2
    G, vals = [], []
    for t, T in zip(fit.S.terms, fit.S.factors(jnp.asarray(fit.theta))):
        T = np.asarray(T)
        D = s2 * T @ T.T
        Zc = []
        for c in range(t.k):
            Z = np.zeros((n, t.nlevels))
            Z[np.arange(n), t.codes.astype(int)] = t.cols[:, c]
            Zc.append(Z)
        if t.correlated:
            for i in range(t.k):
                for j in range(i, t.k):
                    Gi = Zc[i] @ Zc[j].T
                    G.append(Gi if i == j else Gi + Gi.T)
                    vals.append(D[i, j])
        else:
            for c in range(t.k):
                G.append(Zc[c] @ Zc[c].T)
                vals.append(D[c, c])
    G.append(np.eye(n))
    vals.append(s2)
    Sigma = sum(v * g for v, g in zip(vals, G))
    Si = np.linalg.inv(Sigma)
    SiX = Si @ X
    Phi = np.linalg.inv(X.T @ SiX)
    m = len(G)
    H = [Si @ g for g in G]                     # Sigma^-1 G_i
    P = [-(SiX.T @ g @ SiX) for g in G]         # -X' S^-1 G_i S^-1 X
    IE2 = np.zeros((m, m))
    Q = {}
    for i in range(m):
        for j in range(i, m):
            Qij = SiX.T @ G[i] @ H[j] @ SiX     # X' S^-1 G_i S^-1 G_j S^-1 X
            Q[i, j] = Qij
            ktr = np.sum(H[i] * H[j].T)
            v = ktr - 2 * np.sum(Phi * Qij) + np.sum((Phi @ P[i]) * (Phi @ P[j]).T)
            IE2[i, j] = IE2[j, i] = v
    W = w_factor * np.linalg.pinv(IE2)
    U = np.zeros((p, p))
    for i in range(m):
        for j in range(m):
            Qij = Q[min(i, j), max(i, j)] if i <= j else Q[j, i].T
            U += W[i, j] * (Qij - P[i] @ Phi @ P[j])
    PhiA = Phi + 2 * Phi @ U @ Phi
    out = []
    V0 = Phi if V0 is None else np.asarray(V0, float)
    L = np.atleast_2d(np.asarray(L, float))
    for row in L:
        l = row[None, :]
        q = 1
        Theta = l.T @ np.linalg.inv(l @ V0 @ l.T) @ l
        TPh = [Theta @ V0 @ Pi @ V0 for Pi in P]
        A1 = sum(W[i, j] * np.trace(TPh[i]) * np.trace(TPh[j]) for i in range(m) for j in range(m))
        A2 = sum(W[i, j] * np.trace(TPh[i] @ TPh[j]) for i in range(m) for j in range(m))
        B = (A1 + 6 * A2) / (2 * q)
        g = ((q + 1) * A1 - (q + 4) * A2) / ((q + 2) * A2)
        c1 = g / (3 * q + 2 * (1 - g))
        c2 = (q - g) / (3 * q + 2 * (1 - g))
        c3 = (q + 2 - g) / (3 * q + 2 * (1 - g))
        Estar = 1 / (1 - A2 / q)
        Vstar = (2 / q) * (1 + c1 * B) / ((1 - c2 * B) ** 2 * (1 - c3 * B))
        rho = Vstar / (2 * Estar ** 2)
        ddf = 4 + (q + 2) / (q * rho - 1)
        out.append((float(row @ fit.beta), float(np.sqrt(row @ PhiA @ row)), float(ddf)))
    return PhiA, out


def lmm_deviance(X, y, S: Structure, theta, reml=False):
    """lme4's profiled ML (or REML) deviance of an LMM at a given theta, as fit_lmm minimises it."""
    return float(_lmm_dev(S, jnp.asarray(theta, float), jnp.asarray(X, float), jnp.asarray(y, float), reml))
