"""Behaviour of the exogenous retro-cue experiment of Fuentes-Guerra Toral et al. (2026), eNeuro,
doi:10.1523/eneuro.0076-26.2026: loading, mixed models and the hierarchical drift diffusion model.

OpenNeuro ds007180 holds no behaviour, only EEG and its triggers. The trial tables (image numbers,
responses, response times) are in the paper's OSF project osf.io/e3gxj, file behavioral_data.zip
(version 1), named in the paper's data and code availability statement. It is read into memory and its SHA-256 is checked.

Where the choices come from:

- Participants kept, trial selection, contrasts, model formulas and families: the claims' criteria,
  which cite the Methods and the authors' scripts Experiment_ExoEEG_behav_neutlat.R and
  hddm_model_creation.py.
- `glmm_inverse_gaussian` writes out the objective that lme4::glmer minimises for a family with a
  dispersion parameter (Laplace approximation, nAGQ = 1), because R cannot be installed in the
  registry's locked Python environment. In it the penalty on the random effects is not divided by the
  dispersion, a property of lme4. `penalty="laplace"` divides it, which is the usual Laplace likelihood.
- The mixed models were compared, while preparing, with the authors' fitted ones (the R workspace `glmms` in the same OSF
  project, SHA-256 a69d91e60156...): on the authors' trials `glmm_logit` gives lme4's BIC to two
  decimals. That comparison, and the one with HDDM below, were made outside the notebook, whose outputs do not show them.
- `fit_hddm` writes out the model of HDDMRegressor in HDDM 1.0.1 (its source was read: hddm_info.py,
  hddm_regression.py, pdf.pxi, wfpt.pyx), because HDDM and PyMC 2 have no installable wheels. Same
  likelihood (Navarro and Fuss series, error 1e-4, outlier density 0.1), same priors, cueing
  coefficients at group level only (HDDM's default group_only_regressors=True), same starting values
  (find_starting_values) and same sampler (kabuki's SliceStep and its widths). HDDM 1.0.1 itself, built by hand outside
  the locked environment, gave the same coefficients and DICs to within Monte Carlo error.
- That sampler updates one parameter at a time and stays in the mode where it starts. `pilots` adds joint moves between
  the modes, so that the chains converge (R-hat below 1.05, which the criterion asks for) on the same posterior.
"""
import hashlib
import io
import math
import urllib.request
import zipfile

import numba as nb
import numpy as np
import pandas as pd
from scipy import linalg, optimize, sparse, special, stats

OSF_URL = ("https://files.osf.io/v1/resources/e3gxj/providers/osfstorage/693a94187ad971dafa438f7d"
           "?version=1&view_only=ad6c91039e5f40bc9bebd8d998a27812")
OSF_SHA256 = "b6384a153453edc835a0ab6cb46427ad44246e1bad8f543c7dfb75adf783aa6b"
KEPT = [1, 4, 5, 6, 7, 8, 10, 12, 13, 14, 17, 20, 21, 22, 23, 24, 26, 27, 28, 30, 31, 32, 33, 34, 35]


def load_behaviour(practice=False):
    """All trials of all participants, in the order of the experiment. `sub` and `block` come from the file name.
    `practice=True` adds the practice files, which the archive holds for participants 31 to 35 alone, as block 0. The
    authors' R script reads every file of the folder whose name starts with one of the letters of "Subject", so they are
    in its models; the Methods describe the practice as separate from the task, so they are left out by default."""
    with urllib.request.urlopen(OSF_URL) as response:
        raw = response.read()
    assert hashlib.sha256(raw).hexdigest() == OSF_SHA256, "behavioral_data.zip is not the pinned version"
    archive = zipfile.ZipFile(io.BytesIO(raw))
    tables = []
    for name in archive.namelist():
        base = name.split("/")[-1]
        if name.startswith("__MACOSX") or not base.endswith(".csv") or ("practice" in base and not practice):
            continue
        # latin-1: one file holds a Spanish keyboard's n with tilde in that encoding
        table = pd.read_csv(io.BytesIO(archive.read(name)), encoding="latin-1")
        table["sub"] = int(base.split("_")[0].removeprefix("Subject"))
        table["block"] = 0 if "practice" in base else int(base.split("_")[1].removeprefix("Run"))
        tables.append(table)
    trials = pd.concat(tables).sort_values(["sub", "block", "trial"], kind="stable").reset_index(drop=True)
    trials["position"] = trials.groupby("sub").cumcount()      # 0 to 803, the order of the triggers
    trials["rt_ms"] = trials.response_RT * 1000
    # responseAcc is 0 or 1 except for one trial of participant 27 that holds 11. The authors' script keeps trials with
    # `acc == 1` for the response times, and their saved models of accuracy leave the trial out, so it is missing here
    trials["correct"] = trials.responseAcc.where(trials.responseAcc.isin([0, 1])).astype(float)
    return trials


def analysed(trials):
    """Regular congruent (cueing 0) and incongruent (1) trials of the 25 participants kept, with a valid accuracy."""
    return trials[trials["sub"].isin(KEPT) & (trials.catch == 0) & (trials.cueing < 2) & trials.correct.notna()].copy()


def cueing_means(frame, column):
    """Mean per participant and condition, then over participants; the effect is congruent minus incongruent."""
    table = frame.groupby(["sub", "cueing"])[column].mean().unstack()
    effect = table[0.0] - table[1.0]
    return {"congruent": table[0.0].mean(), "incongruent": table[1.0].mean(), "sd_congruent": table[0.0].std(),
            "sd_incongruent": table[1.0].std(), "effect": effect.mean(), "se": effect.sem(), "per_participant": effect}


# --- mixed models --------------------------------------------------------------------------------

def _hessian(fun, x, step):
    k = len(x)
    out = np.zeros((k, k))
    shift = np.diag(step)
    f0 = fun(x)
    for i in range(k):
        out[i, i] = (fun(x + shift[i]) - 2 * f0 + fun(x - shift[i])) / step[i] ** 2
        for j in range(i):
            out[i, j] = out[j, i] = (fun(x + shift[i] + shift[j]) - fun(x + shift[i] - shift[j])
                                     - fun(x - shift[i] + shift[j]) + fun(x - shift[i] - shift[j])) / (4 * step[i] * step[j])
    return out


def glmm_inverse_gaussian(rt, congruent, subject, trial, penalty="lme4"):
    """rt ~ cueing + (1 + cueing | subject) + (1 + cueing | trial), inverse Gaussian, identity link, sum contrasts."""
    y = np.asarray(rt, float)
    n = len(y)
    x = np.where(congruent, 1.0, -1.0)
    s = np.unique(subject, return_inverse=True)[1]
    t = np.unique(trial, return_inverse=True)[1]
    ns, nt = s.max() + 1, t.max() + 1
    rows = np.tile(np.arange(n), 4)
    cols = np.concatenate([2 * s, 2 * s + 1, 2 * ns + 2 * t, 2 * ns + 2 * t + 1])
    z = sparse.csr_matrix((np.concatenate([np.ones(n), x, np.ones(n), x]), (rows, cols)))
    q = z.shape[1]
    state = {"u": np.zeros(q)}
    log_y = np.log(y).sum()

    def deviance(par, detail=False):
        # par: Cholesky factors relative to the residual scale (thousands), then intercept and slope (hundreds, tens of ms)
        th = par[:6] * 1000
        beta0, beta1 = par[6] * 100, par[7] * 10
        lam = sparse.block_diag([sparse.kron(sparse.eye(ns), np.array([[th[0], 0], [th[1], th[2]]])),
                                 sparse.kron(sparse.eye(nt), np.array([[th[3], 0], [th[4], th[5]]]))], format="csr")
        zl = (z @ lam).tocsr()
        fixed = beta0 + beta1 * x
        if fixed.min() <= 0:
            return 1e12
        u = state["u"].copy()
        mu = fixed + zl @ u
        if mu.min() <= 50:
            u = np.zeros(q)
            mu = fixed.copy()
        # penalised iteratively reweighted least squares for the mode of the random effects
        objective = ((y - mu) ** 2 / (y * mu ** 2)).sum() + u @ u
        for _ in range(60):
            w = 1 / mu ** 3
            h = (zl.T @ zl.multiply(w[:, None])).toarray()
            h[np.diag_indices(q)] += 1
            chol = linalg.cholesky(h, lower=True, check_finite=False)
            step = linalg.cho_solve((chol, True), zl.T @ (w * (y - mu)) - u, check_finite=False)
            scale = 1.0
            while scale > 1e-6:
                next_u = u + scale * step
                next_mu = fixed + zl @ next_u
                if next_mu.min() > 50:
                    value = ((y - next_mu) ** 2 / (y * next_mu ** 2)).sum() + next_u @ next_u
                    if value <= objective * (1 + 1e-13):
                        break
                scale /= 2
            else:
                break
            change = objective - value
            u, mu, objective = next_u, next_mu, value
            if change < 1e-11 * objective:
                break
        w = 1 / mu ** 3
        h = (zl.T @ zl.multiply(w[:, None])).toarray()
        h[np.diag_indices(q)] += 1
        chol = linalg.cholesky(h, lower=True, check_finite=False)
        logdet = 2 * np.log(np.diag(chol)).sum()
        residual = ((y - mu) ** 2 / (y * mu ** 2)).sum()
        state["u"] = u
        if penalty == "lme4":
            total = n * (math.log(2 * math.pi * residual / n) + 1) + 3 * log_y + u @ u + logdet
        else:  # profile the dispersion out of the joint Laplace likelihood
            phi = (residual + u @ u) / n
            total = n * math.log(2 * math.pi * phi) + 3 * log_y + (residual + u @ u) / phi + logdet
        if detail:
            return total, residual, u @ u
        return total

    phi0 = ((y - y.mean()) ** 2 / (y * y.mean() ** 2)).mean()
    sd = np.array([90, 0, 10, 10, 0, 3]) / math.sqrt(phi0) / 1000
    x0 = np.concatenate([sd, [y.mean() / 100, -1.8]])
    scales = np.array([3, 1, 1, 1, 0.5, 0.5, 0.2, 0.3])
    best = optimize.minimize(lambda v: deviance(x0 + v * scales), np.zeros(8), method="L-BFGS-B",
                             options={"eps": 1e-4, "ftol": 1e-13, "gtol": 1e-4, "maxiter": 200})
    polish = optimize.minimize(lambda v: deviance(x0 + v * scales), best.x, method="Nelder-Mead",
                               options={"xatol": 1e-3, "fatol": 1e-4, "maxiter": 400,
                                        "initial_simplex": np.vstack([best.x, best.x + 0.05 * np.eye(8)])})
    v = polish.x if polish.fun < best.fun else best.x
    par = x0 + v * scales
    total, residual, penal = deviance(par, detail=True)
    active = [i for i in range(8) if i in (6, 7) or abs(par[i]) > 1e-3]        # a variance at zero has no curvature
    def restricted(sub):
        full = par.copy()
        full[active] = sub
        return deviance(full)
    hess = _hessian(restricted, par[active], np.array([0.02 if i < 6 else 0.004 if i == 6 else 0.02 for i in active]))
    cov = 2 * np.linalg.inv(hess)
    slope, se = par[7] * 10, math.sqrt(cov[-1, -1]) * 10
    sigma = math.sqrt(residual / n)
    return {"intercept": par[6] * 100, "effect_ms": 2 * slope, "se_ms": 2 * se, "chi2": (slope / se) ** 2,
            "p": stats.chi2.sf((slope / se) ** 2, 1), "minus2logL": total, "AIC": total + 18, "BIC": total + 9 * math.log(n),
            "n": n, "sd_subject": abs(par[0]) * 1000 * sigma, "sd_subject_slope": math.hypot(par[1], par[2]) * 1000 * sigma,
            "sd_trial": abs(par[3]) * 1000 * sigma, "sd_trial_slope": math.hypot(par[4], par[5]) * 1000 * sigma,
            "min_eig_hessian": float(np.linalg.eigvalsh(hess).min())}


def glmm_logit(correct, congruent, subject, cueing=True, random_intercept=True):
    """correct ~ cueing + (1 | subject), binomial with logit link, Laplace approximation (lme4's nAGQ = 1)."""
    s = np.unique(subject, return_inverse=True)[1]
    x = np.where(congruent, 1.0, -1.0)
    # the trials of one participant and condition share their probability, so counts are sufficient
    k = np.zeros((s.max() + 1, 2)); m = np.zeros_like(k)
    c = (x < 0).astype(int)
    np.add.at(k, (s, c), np.asarray(correct, float))
    np.add.at(m, (s, c), 1.0)
    sign = np.array([1.0, -1.0])

    def minus2(par):
        b0, b1 = par[0], (par[1] if cueing else 0.0)
        sd = abs(par[-1]) if random_intercept else 0.0
        u = np.zeros(len(k))
        for _ in range(100):
            eta = b0 + b1 * sign + sd * u[:, None]
            p = special.expit(eta)
            grad = sd * (k - m * p).sum(1) - u
            hess = sd ** 2 * (m * p * (1 - p)).sum(1) + 1
            u = u + grad / hess
            if np.abs(grad).max() < 1e-10:
                break
        eta = b0 + b1 * sign + sd * u[:, None]
        p = special.expit(eta)
        hess = sd ** 2 * (m * p * (1 - p)).sum(1) + 1
        return -2 * (k * eta - m * np.logaddexp(0, eta)).sum() + (u ** 2).sum() + np.log(hess).sum()

    x0 = [2.3] + ([0.05] if cueing else []) + ([0.7] if random_intercept else [])
    fit = optimize.minimize(minus2, x0, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-9, "maxiter": 5000})
    n = int(m.sum())
    out = {"minus2logL": fit.fun, "BIC": fit.fun + len(x0) * math.log(n), "AIC": fit.fun + 2 * len(x0), "n": n,
           "intercept": fit.x[0], "sd_subject": abs(fit.x[-1]) if random_intercept else 0.0}
    if cueing:
        cov = 2 * np.linalg.inv(_hessian(minus2, fit.x, np.full(len(x0), 1e-3)))
        z = fit.x[1] / math.sqrt(cov[1, 1])
        out |= {"log_odds_effect": 2 * fit.x[1], "chi2": z ** 2, "p": stats.chi2.sf(z ** 2, 1)}
    return out


def glmm_logit_crossed(correct, congruent, subject, trial):
    """correct ~ cueing + (1 | subject) + (1 | trial), binomial with logit link, Laplace approximation."""
    y = np.asarray(correct, float)
    x = np.where(congruent, 1.0, -1.0)
    s, t = (np.unique(g, return_inverse=True)[1] for g in (subject, trial))
    ns, n = s.max() + 1, len(y)
    q = ns + t.max() + 1
    z = sparse.csr_matrix((np.ones(2 * n), (np.tile(np.arange(n), 2), np.concatenate([s, ns + t]))))
    state = {"u": np.zeros(q)}

    def minus2(par):
        scale = np.concatenate([np.full(ns, abs(par[2])), np.full(q - ns, abs(par[3]))])
        zl = z @ sparse.diags(scale)
        u = state["u"]
        for _ in range(100):
            eta = par[0] + par[1] * x + zl @ u
            p = special.expit(eta)
            grad = zl.T @ (y - p) - u
            h = (zl.T @ zl.multiply((p * (1 - p))[:, None])).toarray()
            h[np.diag_indices(q)] += 1
            chol = linalg.cholesky(h, lower=True, check_finite=False)
            if np.abs(grad).max() < 1e-9:
                break
            u = u + linalg.cho_solve((chol, True), grad, check_finite=False)
        state["u"] = u
        return -2 * (y * eta - np.logaddexp(0, eta)).sum() + u @ u + 2 * np.log(np.diag(chol)).sum()

    fit = optimize.minimize(minus2, [2.3, 0.05, 0.7, 0.2], method="Nelder-Mead", options={"xatol": 1e-5, "fatol": 1e-6, "maxiter": 2000})
    cov = 2 * np.linalg.inv(_hessian(minus2, fit.x, np.full(4, 2e-3)))
    chi2 = fit.x[1] ** 2 / cov[1, 1]
    return {"BIC": fit.fun + 4 * math.log(n), "chi2": chi2, "p": stats.chi2.sf(chi2, 1), "n": n}


# --- drift diffusion model -----------------------------------------------------------------------

@nb.njit(cache=False, error_model="numpy", inline="always")
def _density(x, v, a, w, err=1e-4):
    """First passage density at the lower bound, as in HDDM's pdf.pxi (Navarro and Fuss, 2009)."""
    if x <= 0:
        return 0.0
    tt = x / a ** 2
    if math.pi * tt * err < 1:
        kl = max(math.sqrt(-2 * math.log(math.pi * tt * err) / (math.pi ** 2 * tt)), 1 / (math.pi * math.sqrt(tt)))
    else:
        kl = 1 / (math.pi * math.sqrt(tt))
    if 2 * math.sqrt(2 * math.pi * tt) * err < 1:
        ks = max(2 + math.sqrt(-2 * tt * math.log(2 * math.sqrt(2 * math.pi * tt) * err)), math.sqrt(tt) + 1)
    else:
        ks = 2.0
    p = 0.0
    if ks < kl:
        terms = math.ceil(ks)
        for k in range(-int(math.floor((terms - 1) / 2)), int(math.ceil((terms - 1) / 2)) + 1):
            p += (w + 2 * k) * math.exp(-(w + 2 * k) ** 2 / 2 / tt)
        p /= math.sqrt(2 * math.pi * tt ** 3)
    else:
        for k in range(1, int(math.ceil(kl)) + 1):
            p += k * math.exp(-k * k * math.pi ** 2 * tt / 2) * math.sin(k * math.pi * w)
        p *= math.pi
    return p * math.exp(-v * a * w - v * v * x / 2) / a ** 2


@nb.njit(cache=False, error_model="numpy")
def _loglik_subjects(rt, upper, inc, start, a, t, v, bv, bt, out):
    """Log likelihood of each participant's trials (z = 0.5, 5% uniform outliers of density 0.1)."""
    for s in range(len(start) - 1):
        total = 0.0
        for i in range(start[s], start[s + 1]):
            drift = v[s] + bv * inc[i]
            ndt = t[s] + bt * inc[i]
            p = 0.0
            if ndt >= 0 and a[s] > 0 and rt[i] >= ndt:
                p = _density(rt[i] - ndt, -drift if upper[i] else drift, a[s], 0.5)
            total += math.log(p * 0.95 + 0.05 * 0.1)
        out[s] = total


@nb.njit(cache=False, error_model="numpy")
def _lgamma_pdf(x, mean, sd):
    if x <= 0 or mean <= 0 or sd <= 0:
        return -np.inf
    shape, rate = (mean / sd) ** 2, mean / sd ** 2
    return shape * math.log(rate) - math.lgamma(shape) + (shape - 1) * math.log(x) - rate * x


@nb.njit(cache=False, error_model="numpy")
def _group_logp(kind, mean, sd, values):
    """Prior of a group mean and SD with the participants' values given them, from hddm_info.py."""
    if sd <= 0:
        return -np.inf
    if kind == 1:                                    # drift: Normal(2, 3), HalfNormal(2)
        lp = -0.5 * ((mean - 2) / 3) ** 2 - 0.5 * (sd / 2) ** 2
        for x in values:
            lp += -math.log(sd) - 0.5 * ((x - mean) / sd) ** 2
        return lp
    g_mean, g_sd, s_sd = (1.5, 0.75, 2.0) if kind == 0 else (0.4, 0.2, 1.0)     # threshold, nondecision time: Gamma
    lp = _lgamma_pdf(mean, g_mean, g_sd) - 0.5 * (sd / s_sd) ** 2
    for x in values:
        lp += _lgamma_pdf(x, mean, sd)
    return lp


@nb.njit(cache=False, error_model="numpy")
def _one(rt, upper, inc, i0, i1, a, t, v, bv, bt):
    """Log likelihood of trials i0 to i1, one participant's (z = 0.5, 5% uniform outliers of density 0.1)."""
    total = 0.0
    if a <= 0:
        return -np.inf
    for i in range(i0, i1):
        ndt = t + bt * inc[i]
        p = 0.0
        if ndt >= 0 and rt[i] >= ndt:
            drift = v + bv * inc[i]
            p = _density(rt[i] - ndt, -drift if upper[i] else drift, a, 0.5)
        total += math.log(p * 0.95 + 0.05 * 0.1)
    return total


@nb.njit(cache=False, error_model="numpy")
def _fill(rt, inc, i0, i1, a, t, bt, base, x):
    """The part of the density that does not depend on the drift, and the decision time."""
    for i in range(i0, i1):
        ndt = t + bt * inc[i]
        x[i] = rt[i] - ndt
        base[i] = _density(x[i], 0.0, a, 0.5) if ndt >= 0 and x[i] >= 0 else 0.0


@nb.njit(cache=False, error_model="numpy")
def _drift_only(upper, inc, i0, i1, a, v, bv, base, x):
    """_one from the stored part: density(v) = density(0) * exp(-v a w - v^2 x / 2)."""
    total = 0.0
    for i in range(i0, i1):
        drift = v + bv * inc[i]
        signed = -drift if upper[i] else drift
        total += math.log(base[i] * math.exp(-signed * a * 0.5 - drift * drift * x[i] / 2) * 0.95 + 0.05 * 0.1)
    return total


@nb.njit(cache=False, error_model="numpy")
def _logp(which, s, value, rt, upper, inc, start, a, v, t, group, bv, bt, base, x):
    """Log posterior terms that contain one node, at `value`. which: 0 a, 1 v, 2 t of participant s;
    3 to 8 the group nodes a, a_std, v, v_std, t, t_std; 9 and 10 the cueing coefficients of v and t."""
    if which == 0:
        prior = _lgamma_pdf(value, group[0], group[1])
        return prior if prior == -np.inf else prior + _one(rt, upper, inc, start[s], start[s + 1], value, t[s], v[s], bv, bt)
    if which == 1:
        return (-0.5 * ((value - group[2]) / group[3]) ** 2
                + _drift_only(upper, inc, start[s], start[s + 1], a[s], value, bv, base, x))
    if which == 2:
        prior = _lgamma_pdf(value, group[4], group[5])
        return prior if prior == -np.inf else prior + _one(rt, upper, inc, start[s], start[s + 1], a[s], value, v[s], bv, bt)
    if which <= 8:
        kind, j = (which - 3) // 2, (which - 3) % 2
        values = a if kind == 0 else v if kind == 1 else t
        return _group_logp(kind, value if j == 0 else group[2 * kind], value if j == 1 else group[2 * kind + 1], values)
    total = -0.5 * (value / 15) ** 2
    for r in range(len(start) - 1):
        if which == 9:
            total += _drift_only(upper, inc, start[r], start[r + 1], a[r], v[r], value, base, x)
        else:
            total += _one(rt, upper, inc, start[r], start[r + 1], a[r], t[r], v[r], bv, value)
    return total


@nb.njit(cache=False, error_model="numpy")
def _slice(which, s, value, width, rt, upper, inc, start, a, v, t, group, bv, bt, base, x):
    """One update of kabuki's SliceStep: stepping out by `width`, then shrinking."""
    level = _logp(which, s, value, rt, upper, inc, start, a, v, t, group, bv, bt, base, x) - np.random.exponential()
    right = value + width * np.random.random()
    left = right - width
    while _logp(which, s, left, rt, upper, inc, start, a, v, t, group, bv, bt, base, x) >= level:
        left -= width
    while _logp(which, s, right, rt, upper, inc, start, a, v, t, group, bv, bt, base, x) >= level:
        right += width
    while True:
        new = np.random.random() * (right - left) + left
        if _logp(which, s, new, rt, upper, inc, start, a, v, t, group, bv, bt, base, x) >= level:
            return new
        if new > value:
            right = new
        else:
            left = new


# The next two functions are not part of HDDM. They let the chains move between the modes of the same posterior.

@nb.njit(cache=False, error_model="numpy")
def _mixture_logq(p, means, chols, dof=5.0):
    """Log density, up to a constant, of an equal mixture of multivariate t distributions of (log a, v, log t)."""
    values = np.empty(len(means))
    y = np.empty(3)
    for m in range(len(means)):
        quad = 0.0; logdet = 0.0
        for i in range(3):
            r = p[i] - means[m, i]
            for j in range(i):
                r -= chols[m, i, j] * y[j]
            y[i] = r / chols[m, i, i]
            quad += y[i] ** 2
            logdet += math.log(chols[m, i, i])
        values[m] = -logdet - 0.5 * (dof + 3) * math.log(1 + quad / dof)
    best = values.max()
    return best + math.log(np.exp(values - best).sum())


@nb.njit(cache=False, error_model="numpy", nogil=True)
def _jump_subjects(rt, upper, inc, start, a, v, t, group, bv, bt, means, chols, dof=5.0):
    """One Metropolis-Hastings step per participant on (a, v, t) together, from a fixed proposal that covers the modes."""
    old = np.empty(3); new = np.empty(3); z = np.empty(3)
    for s in range(len(start) - 1):
        old[0] = math.log(a[s]); old[1] = v[s]; old[2] = math.log(t[s])
        m = np.random.randint(0, means.shape[1])
        for i in range(3):
            z[i] = np.random.standard_normal()
        spread = math.sqrt(dof / np.random.chisquare(dof))
        for i in range(3):
            new[i] = means[s, m, i]
            for j in range(i + 1):
                new[i] += chols[s, m, i, j] * z[j] * spread
        if new[0] > 4 or new[2] > 1:
            continue
        ratio = _mixture_logq(old, means[s], chols[s]) - _mixture_logq(new, means[s], chols[s])
        for sign, x in ((1.0, new), (-1.0, old)):
            aa, tt = math.exp(x[0]), math.exp(x[2])
            ratio += sign * (_one(rt, upper, inc, start[s], start[s + 1], aa, tt, x[1], bv, bt)
                             + _lgamma_pdf(aa, group[0], group[1]) + _lgamma_pdf(tt, group[4], group[5])
                             - 0.5 * ((x[1] - group[2]) / group[3]) ** 2 + x[0] + x[2])       # with the Jacobian of the logs
        if math.log(np.random.random()) < ratio:
            a[s] = math.exp(new[0]); v[s] = new[1]; t[s] = math.exp(new[2])


@nb.njit(cache=False, nogil=True)
def _sample(rt, upper, inc, start, use_v, use_t, n_samples, burn, thin, seed, subj0, group0, means, chols):
    np.random.seed(seed)
    ns = len(start) - 1
    a = subj0[0].copy(); v = subj0[1].copy(); t = subj0[2].copy()
    group = group0.copy()                                    # a, a_std, v, v_std, t, t_std
    bv = bt = 0.0
    # slice widths of hddm_info.py; the parameters of a regression get 0.05 (hddm_regression.py)
    wa, wv, wt = 1.0, (0.05 if use_v else 1.5), (0.05 if use_t else 0.01)
    group_width = np.array([1.0, 1.0, 0.0, 1.0, wt, 0.15 if not use_t else 1.0])
    keep = (n_samples - burn) // thin
    trace = np.empty((keep, 9)); subj = np.empty((keep, 3, ns))
    base = np.zeros(len(rt)); x = np.zeros(len(rt))
    kept = 0
    for it in range(n_samples):
        for j in range(6):
            if j == 2:                                       # the mean drift has a normal conditional (kNormalNormal)
                precision = 1 / 9 + ns / group[3] ** 2
                group[2] = (2 / 9 + v.sum() / group[3] ** 2) / precision + np.random.standard_normal() / math.sqrt(precision)
            else:
                group[j] = _slice(3 + j, 0, group[j], group_width[j], rt, upper, inc, start, a, v, t, group, bv, bt, base, x)
        jumps = means.shape[1] > 0                           # only with `pilots`: joint moves, single ones every 4th time
        for s in range(ns):
            if jumps and it % 4:
                continue
            a[s] = _slice(0, s, a[s], wa, rt, upper, inc, start, a, v, t, group, bv, bt, base, x)
            _fill(rt, inc, start[s], start[s + 1], a[s], t[s], bt, base, x)
            v[s] = _slice(1, s, v[s], wv, rt, upper, inc, start, a, v, t, group, bv, bt, base, x)
            t[s] = _slice(2, s, t[s], wt, rt, upper, inc, start, a, v, t, group, bv, bt, base, x)
        if jumps:
            for _ in range(3):
                _jump_subjects(rt, upper, inc, start, a, v, t, group, bv, bt, means, chols)
        if use_v:
            for s in range(ns):
                _fill(rt, inc, start[s], start[s + 1], a[s], t[s], bt, base, x)
            bv = _slice(9, 0, bv, 0.05, rt, upper, inc, start, a, v, t, group, bv, bt, base, x)
        if use_t:
            bt = _slice(10, 0, bt, 0.05, rt, upper, inc, start, a, v, t, group, bv, bt, base, x)
        if it >= burn and (it - burn) % thin == 0 and kept < keep:
            ll = 0.0
            for s in range(ns):
                ll += _one(rt, upper, inc, start[s], start[s + 1], a[s], t[s], v[s], bv, bt)
            trace[kept, :6] = group
            trace[kept, 6] = bv; trace[kept, 7] = bt; trace[kept, 8] = -2 * ll
            subj[kept, 0] = a; subj[kept, 1] = v; subj[kept, 2] = t
            kept += 1
    return trace, subj


def starting_values(arrays, from_high=False):
    """HDDM's find_starting_values (kabuki, approximate_map), which the authors' script calls before sampling: each
    participant's parameters by Powell's method from HDDM's initial values with the group nodes at theirs, then the
    group nodes given the participants. `from_high` starts instead from high thresholds, to reach the other mode."""
    rt, upper, inc, start = arrays
    group = np.array([1.5, 0.1, 2.0, 0.1, 0.4, 0.2])         # initial values in hddm_info.py
    subj = np.empty((3, len(start) - 1))
    out = np.empty(1)
    for s in range(len(start) - 1):
        piece = slice(start[s], start[s + 1])
        ends = np.array([0, start[s + 1] - start[s]])

        def cost(p):
            if p[0] <= 0 or p[2] <= 0:
                return np.inf
            _loglik_subjects(rt[piece], upper[piece], inc[piece], ends, p[:1], p[2:], p[1:2], 0.0, 0.0, out)
            prior = 0.0 if from_high else (_lgamma_pdf(p[0], group[0], group[1]) + _lgamma_pdf(p[2], group[4], group[5])
                                           - 0.5 * ((p[1] - group[2]) / group[3]) ** 2)
            return -out[0] - prior

        first = np.array([6.0, 6.0, 0.1]) if from_high else np.array([1.0, 2.0, 0.001])
        with np.errstate(invalid="ignore"):
            subj[:, s] = optimize.minimize(cost, first, method="Powell").x
    for kind in range(3):
        values = subj[kind]
        with np.errstate(invalid="ignore"):
            fit = optimize.minimize(lambda g: -_group_logp(kind, g[0], g[1], values), [values.mean(), values.std() + 0.01],
                                    method="Nelder-Mead")
        group[2 * kind:2 * kind + 2] = fit.x
    return subj, group


def ddm_frame(trials, max_rt=1.2, min_rt=0.2):
    """RTs above 200 ms (Methods, HDDM) and below 1.2 s (hddm_model_creation.py); `max_rt=None` keeps all."""
    frame = analysed(trials)
    keep = frame.response_RT > min_rt
    if max_rt is not None:
        keep &= frame.response_RT < max_rt
    return frame[keep].sort_values("sub", kind="stable")


def ddm_arrays(frame):
    codes = np.unique(frame["sub"], return_inverse=True)[1]
    start = np.concatenate([[0], np.flatnonzero(np.diff(codes)) + 1, [len(codes)]])
    return (frame.response_RT.to_numpy(float), (frame.correct == 1).to_numpy(), (frame.cueing == 1).to_numpy(float), start)


def fit_hddm(arrays, drift, ndt, seeds, samples=10_000, burn=1_000, thin=2, pool=None, from_high=False, pilots=None):
    """One chain per seed. Returns the traces and the DIC of each chain and of all chains together. With `pilots`, earlier
    fits of the same model that sat in different modes, each iteration also proposes joint moves of each participant's
    (a, v, t) from a mixture fitted to them. The posterior stays the same, and the chains can move between its modes."""
    subj0, group0 = starting_values(arrays, from_high)
    ns = subj0.shape[1]
    means, chols = np.zeros((ns, 0, 3)), np.zeros((ns, 0, 3, 3))
    if pilots:
        logs = [np.stack([np.log(p[:, 0]), p[:, 1], np.log(p[:, 2])], -1) for p in (f["subjects"].reshape(-1, 3, ns) for f in pilots)]
        means = np.stack([q.mean(0) for q in logs], 1)
        chols = np.array([[np.linalg.cholesky(1.3 * np.cov(q[:, s].T) + 1e-8 * np.eye(3)) for q in logs] for s in range(ns)])
    job = lambda seed: _sample(*arrays, drift, ndt, samples, burn, thin, int(seed) % 2 ** 32, subj0, group0, means, chols)
    chains = list(pool.map(job, seeds)) if pool else [job(s) for s in seeds]
    names = ["a", "a_std", "v", "v_std", "t", "t_std", "b_v", "b_t", "deviance"]

    def dic(traces, subj):
        out = np.empty(subj.shape[2])
        m = subj.mean(0)
        _loglik_subjects(*arrays, m[0], m[2], m[1], traces[:, 6].mean(), traces[:, 7].mean(), out)
        return 2 * traces[:, 8].mean() + 2 * out.sum()       # 2 * mean deviance - deviance at the means (PyMC 2)

    per_chain = [dic(*c) for c in chains]
    pooled = dic(np.concatenate([c[0] for c in chains]), np.concatenate([c[1] for c in chains]))
    traces = np.stack([c[0] for c in chains])
    used = [i for i, name in enumerate(names) if not (name == "b_v" and not drift) and not (name == "b_t" and not ndt)]
    within = traces.var(1, ddof=1).mean(0)
    between = traces.shape[1] * traces.mean(1).var(0, ddof=1)
    n = traces.shape[1]
    with np.errstate(invalid="ignore", divide="ignore"):
        rhat = np.sqrt(((n - 1) / n * within + between / n) / within)      # compute_rhat of hddm_model_creation.py
    subj = np.stack([c[1] for c in chains])
    w = subj.var(1, ddof=1).mean(0); b = n * subj.mean(1).var(0, ddof=1)
    rhat_subj = np.sqrt(((n - 1) / n * w + b / n) / w)
    return {"traces": {k: traces[:, :, i] for i, k in enumerate(names)}, "subjects": subj, "start": subj0, "dic": per_chain, "dic_pooled": pooled,
            "rhat": {names[i]: rhat[i] for i in used}, "rhat_subjects": rhat_subj, "rhat_max": float(max(np.nanmax(rhat[used]), rhat_subj.max()))}


def hdi(values, mass=0.95):
    x = np.sort(np.ravel(values))
    k = int(np.floor(mass * len(x)))
    i = np.argmin(x[k:] - x[:len(x) - k])
    return x[i], x[i + k]
