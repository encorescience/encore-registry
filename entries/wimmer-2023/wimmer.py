"""Helpers for reproducing Wimmer, Liu, McNamee & Dolan (2023), PNAS 120(9) e2205211120.

Data sources, both deposited by the paper's authors for this paper:

- OpenNeuro ds004398, snapshot 1.0.0 (doi:10.18112/openneuro.ds004398.v1.0.0), the raw MEG. Files are
  listed through OpenNeuro's GraphQL API and read at their pinned ``urls[0]`` (S3 object versions).
- OSF project szjxp (https://osf.io/szjxp/), the trial-level behaviour of the 24 MEG participants and
  the authors' RL fits. Each file is read at version 1 and its SHA-256 is checked.

Nothing is written to disk. Where each parameter comes from is said beside it: "criterion" (the claims
file's criterion for the claim), "paper" (a passage, cited), "assumption" (a choice the paper leaves
open, said why) or "standard" (a detail that cannot change a result).
"""

from __future__ import annotations

import hashlib
import io
import json
import struct
import urllib.request

import numpy as np
import pandas as pd
from scipy import optimize, stats
from scipy.special import expit, gammaln

OPENNEURO_ID = "ds004398"
OPENNEURO_TAG = "1.0.0"
OPENNEURO_DOI = "10.18112/openneuro.ds004398.v1.0.0"
GRAPHQL = "https://openneuro.org/crn/graphql"

OSF_PROJECT = "szjxp"
# OSF file ids, version 1 of each, with the SHA-256 the OSF API gives for it.
OSF_FILES = {
    "multistep_rewlearnmeg_n24.csv": ("60460de3fbab5700e4757e8e", "1b81c5c6c199ab22"),
    "participants.csv": ("60460eeafbab5700e1758ac9", "d424129e63758929"),
    "datadictionary.csv": ("604612496a10eb00e529adac", "2277da6ae0931482"),
    "multistep_rewlearning_modelbased_fits.csv": ("60e58906924b4000464e81de", "4ae08117cc142464"),
    "multistep_rewlearning_modelfree_fits.csv": ("60e5896a924b4000474e9e08", "185f5e82996b4182"),
    "multistep_rewlearning_hybrid_fits.csv": ("60e5896a600da5003b0ac428", "2d44143a028d9d92"),
}


def _get(url: str, data: bytes | None = None, headers: dict | None = None) -> bytes:
    req = urllib.request.Request(url, data=data, headers=headers or {})
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read()


# ----------------------------------------------------------------------------------------------
# OpenNeuro


def openneuro_files() -> pd.DataFrame:
    """List the pinned snapshot's files (filename, size, annexed, id, url)."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (OPENNEURO_ID, OPENNEURO_TAG))
    body = json.dumps({"query": q}).encode()
    r = json.loads(_get(GRAPHQL, body, {"Content-Type": "application/json"}))
    rows = [dict(filename=f["filename"], size=f["size"], annexed=f["annexed"], id=f["id"],
                 url=f["urls"][0]) for f in r["data"]["snapshot"]["files"]]
    return pd.DataFrame(rows)


def openneuro_snapshots() -> pd.DataFrame:
    q = '{ dataset(id: "%s") { snapshots { tag created } } }' % OPENNEURO_ID
    body = json.dumps({"query": q}).encode()
    r = json.loads(_get(GRAPHQL, body, {"Content-Type": "application/json"}))
    return pd.DataFrame(r["data"]["dataset"]["snapshots"])


def read_bytes(url: str, start: int | None = None, length: int | None = None) -> bytes:
    """Read a file, or a byte range of it, into memory."""
    headers = {}
    if start is not None:
        headers["Range"] = f"bytes={start}-{start + length - 1}"
    return _get(url, headers=headers)


def read_ctf_res4(res4: bytes) -> dict:
    """Parse the parts of a CTF .res4 header the checks need (CTF MEG file format, as read by MNE).

    Returns the sampling rate, samples per trial, number of trials, and channel names and types."""
    import mne.io.ctf.res4 as r4
    # MNE's reader opens the file by name; hand it the bytes in memory instead of a path on disk.
    class _NP:  # numpy, with fromfile reading from the in-memory buffer
        def __getattr__(self, k):
            return getattr(np, k)

        @staticmethod
        def fromfile(fid, dtype, count=-1):
            dt = np.dtype(dtype)
            return np.frombuffer(fid.read(dt.itemsize * count), dt, count).copy()

    orig_make, orig_np = r4._make_ctf_name, r4.np
    r4._make_ctf_name = lambda d, ext, raise_error=True: ("x.ds/x." + ext, True)
    r4.open = lambda *a, **k: io.BytesIO(res4)
    r4.np = _NP()
    try:
        info = r4._read_res4("x.ds")
    finally:
        r4._make_ctf_name, r4.np = orig_make, orig_np
        del r4.open
    names = [c["ch_name"] for c in info["chs"]]
    return dict(desc=info["desc"], date=info["data_date"], filters=info["filters"], sfreq=info["sfreq"], nsamp=info["nsamp"], ntrial=info["no_trials"],
                nchan=info["nchan"], names=names, chs=info["chs"])


def read_ctf_channel(meg4_url: str, hdr: dict, ch: int, trial: int = 0) -> np.ndarray:
    """Read one channel of one trial from a .meg4 file by a range request.

    CTF stores each trial channel by channel, as big-endian int32 after an 8-byte header."""
    n = hdr["nsamp"]
    off = 8 + (trial * hdr["nchan"] + ch) * n * 4
    raw = read_bytes(meg4_url, off, n * 4)
    return np.frombuffer(raw, dtype=">i4").astype(np.int64)


# ----------------------------------------------------------------------------------------------
# OSF


def osf_read(name: str) -> tuple[pd.DataFrame, str]:
    """Read an OSF file (version 1) into a DataFrame; return it with its SHA-256."""
    fid, sha_prefix = OSF_FILES[name]
    raw = _get(f"https://osf.io/download/{fid}/?version=1")
    sha = hashlib.sha256(raw).hexdigest()
    if not sha.startswith(sha_prefix):
        raise ValueError(f"{name}: SHA-256 {sha} does not match the OSF API's {sha_prefix}...")
    df = pd.read_csv(io.BytesIO(raw))
    return df.loc[:, ~df.columns.str.startswith("Unnamed")], sha


def build_trials(beh: pd.DataFrame) -> pd.DataFrame:
    """Trial variables for the behavioural models, from the raw trial columns.

    - A missed trial has no choice or no reward; it is excluded and "the previous non-missed trial was
      counted as the last choice" (paper, SI Behavioral analysis, paragraph 1).
    - History is within world: "we focus on the influence of preceding events within the same world
      (ignoring intervening trials related to the other world)" (paper, SI Regression, paragraph 1).
    - stay: the same option as on the previous non-missed trial of that world (criterion,
      beh-reward-stay). Options are the deposited ``choice`` codes, which the data dictionary says
      collapse across start states.
    - prevrew: that trial's reward points (the deposited -4.5 to 4.5, points 0 to 9 less 4.5).
    - samestart: +1 same start shape as that trial, -1 different (coded as the deposited
      ``shapechange`` with the sign reversed, assumption: the paper does not give the coding).
    - worldchange: +1 when the world differs from the previous trial's (any trial), -1 otherwise.
    """
    rows = []
    for s, g in beh.sort_values(["subj", "trial"]).groupby("subj", sort=True):
        last = {}
        prev_world = None
        for r in g.itertuples(index=False):
            missed = np.isnan(r.choice) or np.isnan(r.reward)
            w = r.world
            row = dict(subj=s, trial=r.trial, block=r.block, world=w, shape=r.shape,
                       choice=r.choice, reward=r.reward, rt=r.rt, rtlog=r.rtlog, missed=missed,
                       worldchange=np.nan if prev_world is None else (1 if w != prev_world else -1))
            if w in last:
                pc, pr, psh = last[w]
                row.update(prevchoice=pc, prevrew=pr, samestart=1 if psh == r.shape else -1)
            else:
                row.update(prevchoice=np.nan, prevrew=np.nan, samestart=np.nan)
            if not missed:
                row["stay"] = float(r.choice == row["prevchoice"]) if w in last else np.nan
                last[w] = (r.choice, r.reward, r.shape)
            else:
                row["stay"] = np.nan
            prev_world = w
            rows.append(row)
    t = pd.DataFrame(rows)
    t["prevch_pm"] = 2 * t["prevchoice"] - 1
    return t


# ----------------------------------------------------------------------------------------------
# Multilevel logistic regression, Laplace approximation (as glmmTMB fits it)


class LogitGLMM:
    """Logistic mixed model y ~ X beta + Z b_g, b_g ~ N(0, Sigma), fit by maximum likelihood with
    the Laplace approximation, the method glmmTMB uses (paper, SI Regression: glmmTMB, all
    predictors and interactions as random effects by participant).

    ``cov`` is "full" (correlated random effects, which the paper used "when convergence was
    achievable") or "diag". Standard errors come from the inverse of a numerical Hessian of the
    marginal likelihood over all parameters, as glmmTMB's sdreport does; z = beta / se."""

    def __init__(self, y, X, groups, names, cov="full"):
        self.y = np.asarray(y, float)
        self.X = np.asarray(X, float)
        self.names = list(names)
        self.cov = cov
        g = np.asarray(groups)
        self.idx = [np.flatnonzero(g == u) for u in np.unique(g)]
        self.p = self.X.shape[1]
        self.q = self.p
        self.u = [np.zeros(self.q) for _ in self.idx]

    def _L(self, theta):
        q = self.q
        L = np.zeros((q, q))
        if self.cov == "full":
            L[np.tril_indices(q)] = theta
        else:
            L[np.diag_indices(q)] = theta
        d = np.diag_indices(q)
        L[d] = np.exp(L[d])
        return L

    def ntheta(self):
        return self.q * (self.q + 1) // 2 if self.cov == "full" else self.q

    def negloglik(self, params):
        beta, theta = params[: self.p], params[self.p:]
        L = self._L(theta)
        total = 0.0
        for k, ix in enumerate(self.idx):
            X, y = self.X[ix], self.y[ix]
            ZL = X @ L
            eta0 = X @ beta
            def h(u):
                e_ = eta0 + ZL @ u
                return np.sum(y * e_ - np.logaddexp(0, e_)) - 0.5 * u @ u

            u = np.zeros(self.q)  # same start on every call, so the function is deterministic
            hu = h(u)
            for _ in range(100):
                eta = eta0 + ZL @ u
                mu = expit(eta)
                grad = ZL.T @ (y - mu) - u
                H = (ZL * (mu * (1 - mu))[:, None]).T @ ZL + np.eye(self.q)
                step = np.linalg.solve(H, grad)
                t_ = 1.0
                while True:  # backtracking: Newton on a concave function, never step downhill
                    un = u + t_ * step
                    hn = h(un)
                    if hn >= hu - 1e-12 or t_ < 1e-8:
                        break
                    t_ /= 2
                u, hu = un, hn
                if np.max(np.abs(t_ * step)) < 1e-10:
                    break
            self.u[k] = u
            eta = eta0 + ZL @ u
            mu = expit(eta)
            ll = np.sum(y * eta - np.logaddexp(0, eta)) - 0.5 * u @ u
            H = (ZL * (mu * (1 - mu))[:, None]).T @ ZL + np.eye(self.q)
            total += ll - 0.5 * np.linalg.slogdet(H)[1]
        return -total

    def fit(self, x0=None):
        # Start from a pooled logistic fit (standard: start values do not change a converged fit), or
        # from x0, the end point of an earlier fit that stopped short (see glmm).
        if x0 is None:
            b0 = optimize.minimize(lambda b: -np.sum(self.y * (self.X @ b) - np.logaddexp(0, self.X @ b)),
                                   np.zeros(self.p), method="BFGS").x
            th0 = np.zeros(self.ntheta())
            if self.cov == "full":
                th0[:] = 0.0
                d = [i * (i + 1) // 2 + i for i in range(self.q)]
                th0[d] = np.log(0.3)
            else:
                th0[:] = np.log(0.3)
            x0 = np.concatenate([b0, th0])
        res = optimize.minimize(self.negloglik, x0, method="L-BFGS-B",
                                options=dict(maxiter=2000, ftol=1e-12, gtol=1e-6))
        res = optimize.minimize(self.negloglik, res.x, method="BFGS", options=dict(gtol=1e-5))
        self.res = res
        self.params = res.x
        # Standard errors: Hessian over the fixed effects and the random effect parameters, leaving
        # out variance parameters estimated at zero (sd < 0.001), whose log is unbounded below. If
        # that Hessian is not positive definite, the fixed effects' Hessian with the variance
        # parameters held at their estimates (as lme4 computes them) is used, and flagged.
        free = list(range(self.p))
        if self.cov == "full":
            rows, cols = np.tril_indices(self.q)
            keep_rows = [i for i in range(self.q)
                         if res.x[self.p + i * (i + 1) // 2 + i] > np.log(1e-3)]
            free += [self.p + k for k, (r_, c_) in enumerate(zip(rows, cols))
                     if r_ in keep_rows and c_ in keep_rows]
        else:
            free += [self.p + i for i in range(self.q) if res.x[self.p + i] > np.log(1e-3)]

        def f_free(z, free=free):
            x = res.x.copy()
            x[free] = z
            return self.negloglik(x)

        H = _num_hessian(f_free, res.x[free])
        self.se_method = "joint"
        if not np.all(np.linalg.eigvalsh((H + H.T) / 2) > 0):
            H = _num_hessian(lambda b: self.negloglik(np.r_[b, res.x[self.p:]]), res.x[: self.p])
            self.se_method = "fixed effects only"
        try:
            covp = np.linalg.inv(H)
            se = np.sqrt(np.clip(np.diag(covp)[: self.p], 0, None))
            self.pd_hessian = bool(np.all(np.linalg.eigvalsh((H + H.T) / 2) > 0))
        except np.linalg.LinAlgError:
            covp = np.full_like(H, np.nan)
            se = np.full(self.p, np.nan)
            self.pd_hessian = False
        self.covbeta = covp[: self.p, : self.p]
        beta = res.x[: self.p]
        z = beta / se
        self.table = pd.DataFrame(dict(coef=beta, se=se, z=z, p=2 * stats.norm.sf(np.abs(z)),
                                       ci_low=beta - 1.96 * se, ci_high=beta + 1.96 * se),
                                  index=self.names)
        L = self._L(res.x[self.p:])
        self.re_sd = pd.Series(np.sqrt(np.diag(L @ L.T)), index=self.names)
        # Converged: the largest gradient element of the marginal likelihood below 0.01 (L-BFGS and
        # BFGS with numerical gradients often end on "precision loss" at an optimum) and a
        # positive definite Hessian.
        self.max_grad = float(np.max(np.abs(optimize.approx_fprime(res.x, self.negloglik, 1e-6))))
        self.converged = self.max_grad < 0.01 and self.pd_hessian and self.se_method == "joint"
        return self


def _num_hessian(f, x, h=1e-4):
    n = len(x)
    H = np.zeros((n, n))
    fx = f(x)
    for i in range(n):
        for j in range(i, n):
            ei = np.zeros(n); ei[i] = h
            ej = np.zeros(n); ej[j] = h
            if i == j:
                H[i, i] = (f(x + ei) - 2 * fx + f(x - ei)) / h ** 2
            else:
                H[i, j] = H[j, i] = (f(x + ei + ej) - f(x + ei - ej) - f(x - ei + ej)
                                     + f(x - ei - ej)) / (4 * h * h)
    return H


def glmm(df, y, terms, cov="full"):
    """Fit LogitGLMM with an intercept and ``terms`` (columns of df, products named "a:b")."""
    d = df.dropna(subset=[y] + [c for t in terms for c in t.split(":")]).copy()
    X = [np.ones(len(d))]
    for t in terms:
        X.append(np.prod([d[c].to_numpy(float) for c in t.split(":")], axis=0))
    m = LogitGLMM(d[y], np.column_stack(X), d["subj"], ["Intercept"] + list(terms), cov=cov).fit()
    m.nobs = len(d)
    m.restarted = None
    if cov == "full" and not m.converged:
        # The optimizer can stop short of the optimum, and where it stops depends on the machine's
        # floating point (the correlated option model of beh-world-change-cost converged on one machine
        # and stopped with a largest gradient of 0.20 on another). Continue once from where it stopped
        # before falling back to uncorrelated random effects.
        m1 = m
        m = LogitGLMM(d[y], np.column_stack(X), d["subj"], ["Intercept"] + list(terms), cov=cov).fit(x0=m1.params)
        m.nobs = len(d)
        m.restarted = m1  # the fit that stopped short, kept so it can be shown
    if cov == "full" and not m.converged:
        m2 = LogitGLMM(d[y], np.column_stack(X), d["subj"], ["Intercept"] + list(terms), cov="diag").fit()
        m2.nobs = len(d)
        m2.fallback = True
        m2.failed = m  # the correlated fit that did not converge, kept so it can be shown
        return m2
    m.fallback = False
    return m


def zscore(x):
    x = np.asarray(x, float)
    return (x - np.nanmean(x)) / np.nanstd(x)


# ----------------------------------------------------------------------------------------------
# Per-participant logistic regression in the manner of arm::bayesglm


def bayesglm_logit(y, X, centred=False):
    """MAP logistic regression with arm::bayesglm's default prior (paper, SI Regression, last
    paragraph: per-participant fits "derived from the bayesglm function in the arm package").

    arm's bayesglm.fit (scaled = TRUE) leaves the inputs as they are and divides the prior scale of
    each coefficient by the input's range when it takes two values and by twice its standard
    deviation when it takes more: independent Cauchy(0, 2.5 / scale) priors on the coefficients and
    Cauchy(0, 10) on the intercept. A +1/-1 input thus gets Cauchy(0, 1.25). arm fits by an
    approximate EM; here the posterior mode is found directly (assumption: the same mode up to
    numerical tolerance). Returns the coefficients without the intercept.

    centred=True is the version used before verification round 1 (each column centred, a two-valued
    input given Cauchy(0, 2.5)); it is kept to show that the choice does not move the results."""
    y = np.asarray(y, float)
    X = np.asarray(X, float)
    sc = np.ones(X.shape[1])
    ce = np.zeros(X.shape[1])
    for j in range(X.shape[1]):
        v = X[:, j]
        u = np.unique(v)
        if centred:
            ce[j] = v.mean()
            sc[j] = 1.0 if len(u) == 2 else 2 * v.std()
        else:
            sc[j] = u.max() - u.min() if len(u) == 2 else 2 * v.std(ddof=1)
        if sc[j] == 0:
            sc[j] = 1.0
    if centred:
        Xs = np.column_stack([np.ones(len(y)), (X - ce) / sc])
        scales = np.r_[10.0, np.full(X.shape[1], 2.5)]
    else:
        Xs = np.column_stack([np.ones(len(y)), X])
        scales = np.r_[10.0, 2.5 / sc]

    def nlp(b):
        eta = Xs @ b
        ll = np.sum(y * eta - np.logaddexp(0, eta))
        lp = -np.sum(np.log1p((b / scales) ** 2))
        return -(ll + lp)

    b = optimize.minimize(nlp, np.zeros(Xs.shape[1]), method="BFGS").x
    return b[1:] / sc if centred else b[1:]


# ----------------------------------------------------------------------------------------------
# TOST (TOSTER), bounds of Cohen's d = 0.60 (paper, SI Statistical correction and null effects)


def tost_one_sample(x, d=0.6):
    """One-sample TOST on per-participant values against 0, bounds +-d * sd (TOSTER's raw bounds
    from a standardized d). Returns the larger of the two one-sided p values."""
    x = np.asarray(x, float)
    n = len(x)
    m, s = x.mean(), x.std(ddof=1)
    se = s / np.sqrt(n)
    lo, hi = -d * s, d * s
    p1 = stats.t.sf((m - lo) / se, n - 1)
    p2 = stats.t.cdf((m - hi) / se, n - 1)
    return max(p1, p2)


def tost_from_z(coef, se, n, d=0.6):
    """TOST on a multilevel coefficient: bounds +-d * se * sqrt(n), treating z / sqrt(n) as d
    (assumption O8: the paper does not say how it converted the coefficient)."""
    bound = d * se * np.sqrt(n)
    p1 = stats.norm.sf((coef + bound) / se)
    p2 = stats.norm.cdf((coef - bound) / se)
    return max(p1, p2)


# ----------------------------------------------------------------------------------------------
# Reinforcement learning models (paper, SI Reinforcement learning, equations 1 to 9)

RL_PARAMS = {
    # name: (parameter names, bounds)
    "model-free": (["alpha", "beta", "tau_alt", "tau_w", "e"],),
    "model-based": (["alpha", "beta", "tau_alt", "tau_w"],),
    "hybrid": (["alpha", "beta", "tau_alt", "tau_w", "e", "w"],),
}
BETA_MAX = 50.0  # assumption (O6): the paper gives beta's range as [0 Inf]; 50 bounds the search.


def rl_negloglik(params, model, sub: pd.DataFrame, return_trials=False):
    """Negative log likelihood of one participant's choices.

    State: path values Qp[world, option] (the model-free values of the path states) and model-free
    start state values Qs[shape, option], all starting at 0.5 (SI: "Option values were initialized
    with mid-range values of 0.5"). Rewards rescaled to [0 1] (points 0 to 9 divided by 9). On each
    non-missed trial in start shape s of world W choosing option a with reward r:
      delta1 = Qp[W,a] - Qs[s,a];  Qs[s,a] += alpha * delta1                       (eq. 1, 2)
      delta2 = r - Qp[W,a];        Qp[W,a] += alpha * delta2                       (eq. 3)
      Qs[s,a] += alpha * e * delta2                                                (eq. 4)
    Model-based value of option a in world W is Qp[W,a] (eq. 5, deterministic transitions); the
    hybrid uses w * QMB + (1 - w) * QMF (eq. 6); softmax with inverse temperature beta (eq. 7). The
    pure model-based model is w = 1 without e; the model-free model is w = 0.
    Decay (eq. 8, 9): the non-chosen option's values in the current world (its path value and both
    start shapes' values; assumption: the SI says "the value for the non-chosen Q-values") move toward
    0.5 by tau_alt, and all values of the world not presented move toward 0.5 by tau_w, on each trial.
    Missed trials are skipped, carrying the values forward (SI Behavioral analysis)."""
    names = RL_PARAMS[model][0]
    P = dict(zip(names, params))
    alpha, beta = P["alpha"], P["beta"]
    ta, tw = P["tau_alt"], P["tau_w"]
    e = P.get("e", 0.0)
    w = {"model-free": 0.0, "model-based": 1.0}.get(model, P.get("w"))
    Qp = np.full((3, 2), 0.5)
    Qs = np.full((5, 2), 0.5)
    shapes_of = {1: (1, 2), 2: (3, 4)}
    nll = 0.0
    out = []
    for world, shape, ch, rew, missed in sub[["world", "shape", "choice", "reward", "missed"]].itertuples(index=False):
        if missed:
            out.append((np.nan, np.nan, np.nan))
            continue
        a = int(1 - ch)  # option index: choice 1 -> 0, choice 0 -> 1
        q = w * Qp[world] + (1 - w) * Qs[shape]
        dq = beta * (q[a] - q[1 - a])
        nll += np.logaddexp(0, -dq)
        r = (rew + 4.5) / 9.0
        out.append((q[0] if ch == 1 else q[1], r - Qp[world, a], q.mean()))
        d1 = Qp[world, a] - Qs[shape, a]
        Qs[shape, a] += alpha * d1
        d2 = r - Qp[world, a]
        Qp[world, a] += alpha * d2
        Qs[shape, a] += alpha * e * d2
        na = 1 - a
        Qp[world, na] = (Qp[world, na] - 0.5) * ta + 0.5
        for s2 in shapes_of[world]:
            Qs[s2, na] = (Qs[s2, na] - 0.5) * ta + 0.5
        ow = 3 - world
        Qp[ow] = (Qp[ow] - 0.5) * tw + 0.5
        for s2 in shapes_of[ow]:
            Qs[s2] = (Qs[s2] - 0.5) * tw + 0.5
    if return_trials:
        return nll, pd.DataFrame(out, columns=["vchosen", "rpe", "vmean"], index=sub.index)
    return nll


def rl_fit(model, sub: pd.DataFrame, n_random=0, seed=0):
    """Fit by bounded maximum likelihood (L-BFGS-B, as fmincon's bounded search; SI: "an
    optimization routine based on the fmincon in Matlab"). Start points (O6, assumption): a fixed
    grid of 8 points, the same for every participant, so that no random draw is involved.
    n_random adds that many start points drawn uniformly within the bounds (beta within 0 to 20)
    from a generator seeded with seed, to check that the grid finds the optimum."""
    names = RL_PARAMS[model][0]
    bounds = [(0, BETA_MAX) if n == "beta" else (0, 1) for n in names]
    starts = []
    for a0 in (0.3, 0.8):
        for b0 in (2.0, 8.0):
            for t0 in (0.3, 0.8):
                x = []
                for n in names:
                    x.append({"alpha": a0, "beta": b0, "tau_alt": t0, "tau_w": 1.1 - t0,
                              "e": 0.5, "w": 0.7}[n])
                starts.append(x)
    rng = np.random.default_rng(seed)
    for _ in range(n_random):
        starts.append([rng.uniform(0, 20) if n == "beta" else rng.uniform(0, 1) for n in names])
    best = None
    for x0 in starts:
        r = optimize.minimize(rl_negloglik, x0, args=(model, sub), method="L-BFGS-B", bounds=bounds)
        if best is None or r.fun < best.fun:
            best = r
    return dict(zip(names, best.x)), best.fun
