"""Loading and measures for EBRAINS dataset 10.25493/12X0-NBY (v1).

Arsenault & Vanduffel (2019), Nature Communications 10:3591, doi:10.1038/s41467-019-11527-9.

The dataset holds three tables, each streamed into memory from the EBRAINS data proxy (nothing is
written to disk):

- `vta_multi_unit_activity.csv`: one row per trial and time window (-100 to 0, 50 to 100 and
  200 to 300 ms after stimulus onset) with the trial's mean normalized MUA and its reward
  probability. The file has no trial, session or electrode column. Rows are taken as the same
  trial across the three windows by their order within each window (an assumption; the
  notebook shows that the three blocks have the same sequence of reward probabilities and that
  values in the same row are correlated, which a different order would not give).
- `motion_discrimination_d_prime.csv`: d-prime per bin of 100 trials, by monkey, visual field,
  round and pairing phase. Neither the file, the README nor the data descriptor says which
  coherence it holds; the paper's parathreshold levels are 12% for M1 and 6% for M2 (Methods,
  "Experiment 2 partitioning of d-prime data"), and `PARATHRESHOLD` takes them from there. The
  notebook's cross-check against the c-criterion table does not confirm them (the two tables
  cannot come from the same bins and rates at any coherence), so this is unverified.
- `motion_discrimination_c_criterion.csv`: c-criterion per bin of 100 trials, by monkey, visual
  field, coherence (0 to 25%), round and pairing phase.

Where the parameters come from:

- The time windows and tests of the MUA claims are the claims file's criteria (Results,
  "Confirmation of prediction error responses"; Methods, "Statistical analysis").
- `signrank` follows MATLAB's `signrank` normal approximation (zero differences dropped,
  tie-corrected variance, no continuity correction), the test the paper names
  ("two-tailed signed-rank"). The paper does not name its software for this test; the
  Kruskal-Wallis and Tukey's HSD steps match MATLAB's `kruskalwallis` and `multcompare`, and
  this is an assumption.
- `tukey_kramer_on_ranks` is what MATLAB's `multcompare` does on `kruskalwallis` output (mean
  ranks, tie-adjusted rank variance, studentized range with infinite df): reading (a) of the
  claim fig1b-all-pairs-differ.
- `Lmm` fits a linear mixed model by restricted maximum likelihood in lme4's formulation
  (Bates et al. 2015, J Stat Softw 67(1), eqs. 30 to 42), since the paper used lme4 (Methods,
  "Statistical analysis", last paragraph) and R is not available here. Variance parameters are
  lme4's relative Cholesky factors (theta). The F-test of a single fixed-effect contrast uses
  Satterthwaite's denominator degrees of freedom as lmerTest computes them (Kuznetsova et al.
  2017, J Stat Softw 82(13)): the asymptotic covariance of (theta, sigma) is twice the inverse
  Hessian of the REML deviance, and the gradient of the contrast's variance is taken by
  central differences. Step sizes for the numerical derivatives are a standard choice.
- `Lmm.fit` minimizes with L-BFGS-B by default. With `optimizer="bobyqa"` it uses BOBYQA
  (NLopt), the optimizer lme4's `lmer` uses by default (`nloptwrap`); the tolerances (1e-8 on
  theta and on the deviance) and the initial step (0.2) are standard choices. Every start's
  deviance is kept in `start_devs`, so that fits from several starts can be compared.
- AIC is reported both for the REML fit (lme4's `AIC()` of a REML fit) and for the ML refit
  (what lme4's `anova()` uses to compare models); the paper does not say which it printed.
"""

from __future__ import annotations

import io
from dataclasses import dataclass

import fsspec
import numpy as np
import pandas as pd
from scipy import linalg, optimize, stats

KG_ID = "c0b127bf-618a-4ac6-ba5d-49614a4a878d"   # EBRAINS:12X0-NBY, version v1
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"

WINDOWS = ["-100_to_0_ms", "50_to_100_ms", "200_to_300_ms"]
PROBS = [0, 25, 50, 75, 100]
PARATHRESHOLD = {"m1": 12, "m2": 6}   # Methods, "Experiment 2 partitioning of d-prime data"


def read_text(name: str) -> str:
    """One file of the dataset, streamed into memory."""
    with fsspec.open(f"{BASE}/{name}", "rb") as f:
        return f.read().decode("utf-8")


def read_bytes(name: str) -> bytes:
    with fsspec.open(f"{BASE}/{name}", "rb") as f:
        return f.read()


def descriptor_text() -> str:
    """Text of the dataset's DataDescriptor.pdf."""
    from pypdf import PdfReader
    pages = PdfReader(io.BytesIO(read_bytes("DataDescriptor.pdf"))).pages
    return "\n".join(p.extract_text() for p in pages)


def list_files() -> pd.DataFrame:
    import json
    with fsspec.open(f"{BASE}?limit=500", "rb") as f:
        objs = json.loads(f.read())["objects"]
    return pd.DataFrame(objs)[["name", "bytes", "hash", "last_modified"]]


def load_mua() -> pd.DataFrame:
    """Per-trial MUA, wide: one row per trial (row order within each window), a column per window."""
    long = pd.read_csv(io.StringIO(read_text("vta_multi_unit_activity.csv")))
    long["trial"] = long.groupby("time_window").cumcount()
    wide = long.pivot(index="trial", columns="time_window", values="normalized_MUA")[WINDOWS]
    probs = long.pivot(index="trial", columns="time_window", values="reward_probability")[WINDOWS]
    wide["reward_probability"] = probs[WINDOWS[0]]
    wide.attrs["prob_same_in_all_windows"] = bool((probs.nunique(axis=1) == 1).all())
    wide.attrs["long"] = long
    return wide


def load_dprime() -> pd.DataFrame:
    d = pd.read_csv(io.StringIO(read_text("motion_discrimination_d_prime.csv")))
    d["bin"] = d.groupby(["monkey", "round", "VF", "pairing"]).cumcount()
    return d


def load_ccrit() -> pd.DataFrame:
    c = pd.read_csv(io.StringIO(read_text("motion_discrimination_c_criterion.csv")))
    return c.rename(columns={"rd": "round"})


# ----------------------------------------------------------------------------------- MUA tests

@dataclass
class SignRank:
    n: int          # pairs with a non-zero difference
    n_zero: int
    w_plus: float
    z: float
    p: float


def signrank(x: np.ndarray, y: np.ndarray | float = 0.0) -> SignRank:
    """Two-sided Wilcoxon signed-rank test of x - y, normal approximation as MATLAB `signrank`."""
    d = np.asarray(x, float) - y
    nz = d != 0
    d = d[nz]
    n = d.size
    r = stats.rankdata(np.abs(d))
    w = r[d > 0].sum()
    _, counts = np.unique(np.abs(d), return_counts=True)
    tieadj = np.sum(counts * (counts - 1) * (counts + 1)) / 2
    var = (n * (n + 1) * (2 * n + 1) - tieadj) / 24
    z = (w - n * (n + 1) / 4) / np.sqrt(var)
    return SignRank(n, int((~nz).sum()), w, z, 2 * stats.norm.sf(abs(z)))


def tukey_kramer_on_ranks(values: np.ndarray, groups: np.ndarray) -> pd.DataFrame:
    """Pairwise comparisons of mean ranks after Kruskal-Wallis, as MATLAB multcompare does."""
    values, groups = np.asarray(values, float), np.asarray(groups)
    ranks = stats.rankdata(values)
    N = values.size
    _, counts = np.unique(values, return_counts=True)
    sumt = np.sum(counts ** 3 - counts)
    var_rank = N * (N + 1) / 12 * (1 - sumt / (N ** 3 - N))
    levels = np.unique(groups)
    k = levels.size
    rows = []
    for i in range(k):
        for j in range(i + 1, k):
            a, b = groups == levels[i], groups == levels[j]
            diff = ranks[b].mean() - ranks[a].mean()
            se = np.sqrt(var_rank * (1 / a.sum() + 1 / b.sum()))
            q = abs(diff) / se * np.sqrt(2)
            p = stats.studentized_range.sf(q, k, np.inf)
            rows.append({"a": levels[i], "b": levels[j], "mean_rank_diff": diff, "q": q, "p": p})
    return pd.DataFrame(rows)


# ------------------------------------------------------------------------------ mixed models

@dataclass
class RandomTerm:
    """One random-effects term: a grouping factor and the columns that vary by it (lme4 (cols | g))."""
    name: str
    groups: np.ndarray     # group label per observation
    cols: np.ndarray       # n x k design of the term (first column the intercept)


class Lmm:
    """Linear mixed model fitted as lme4 does (profiled REML or ML deviance over theta)."""

    def __init__(self, y, X, xnames, terms: list[RandomTerm]):
        self.y = np.asarray(y, float)
        self.X = np.asarray(X, float)
        self.xnames = list(xnames)
        self.n, self.p = self.X.shape
        blocks, self.tinfo = [], []
        for t in terms:
            levels, idx = np.unique(t.groups, return_inverse=True)
            k = t.cols.shape[1]
            Zt = np.zeros((self.n, levels.size * k))
            for j in range(k):
                Zt[np.arange(self.n), idx * k + j] = t.cols[:, j]
            blocks.append(Zt)
            self.tinfo.append((t.name, levels.size, k))
        self.Z = np.hstack(blocks)
        self.q = self.Z.shape[1]
        self.ZtZ, self.ZtX, self.Zty = self.Z.T @ self.Z, self.Z.T @ self.X, self.Z.T @ self.y
        self.XtX, self.Xty, self.yty = self.X.T @ self.X, self.X.T @ self.y, self.y @ self.y
        # theta layout: per term, lower triangle of its k x k relative Cholesky factor
        self.ntheta = sum(k * (k + 1) // 2 for _, _, k in self.tinfo)
        lower = []
        for _, _, k in self.tinfo:
            lower += [0.0 if i == j else -np.inf for i in range(k) for j in range(i + 1)]
        self.lower = np.array(lower)

    def lam(self, theta):
        out, pos, i0 = np.zeros((self.q, self.q)), 0, 0
        for _, nlev, k in self.tinfo:
            T = np.zeros((k, k))
            T[np.tril_indices(k)] = theta[pos:pos + k * (k + 1) // 2]
            pos += k * (k + 1) // 2
            for _ in range(nlev):
                out[i0:i0 + k, i0:i0 + k] = T
                i0 += k
        return out

    def _solve(self, theta):
        L_ = self.lam(theta)
        A = L_.T @ self.ZtZ @ L_ + np.eye(self.q)
        Lc = linalg.cholesky(A, lower=True)
        RZX = linalg.solve_triangular(Lc, L_.T @ self.ZtX, lower=True)
        cu = linalg.solve_triangular(Lc, L_.T @ self.Zty, lower=True)
        XtVX = self.XtX - RZX.T @ RZX
        RX = linalg.cholesky(XtVX, lower=False)
        beta = linalg.cho_solve((RX, False), self.Xty - RZX.T @ cu)
        # penalized residual sum of squares r^2 = y'y - cu'cu - beta'(X'y - RZX'cu)
        r2 = self.yty - cu @ cu - beta @ (self.Xty - RZX.T @ cu)
        ldL = 2 * np.sum(np.log(np.diag(Lc)))
        ldRX = 2 * np.sum(np.log(np.abs(np.diag(RX))))
        return beta, r2, ldL, ldRX, XtVX

    def deviance(self, theta, reml=True):
        _, r2, ldL, ldRX, _ = self._solve(theta)
        if reml:
            m = self.n - self.p
            return ldL + ldRX + m * (1 + np.log(2 * np.pi * r2 / m))
        return ldL + self.n * (1 + np.log(2 * np.pi * r2 / self.n))

    def deviance_vp(self, vp):
        """REML deviance as a function of (theta, sigma), not profiled (for Satterthwaite)."""
        theta, sigma = vp[:-1], vp[-1]
        _, r2, ldL, ldRX, _ = self._solve(theta)
        m = self.n - self.p
        return ldL + ldRX + m * np.log(2 * np.pi * sigma ** 2) + r2 / sigma ** 2

    def _bobyqa(self, start, reml):
        import nlopt
        o = nlopt.opt(nlopt.LN_BOBYQA, self.ntheta)
        o.set_lower_bounds(np.where(np.isfinite(self.lower), self.lower, -1e6))
        o.set_upper_bounds(np.full(self.ntheta, 1e6))
        o.set_min_objective(lambda x, grad: float(self.deviance(np.asarray(x), reml)))
        o.set_xtol_abs(1e-8)
        o.set_ftol_abs(1e-8)
        o.set_maxeval(100000)
        o.set_initial_step(np.full(self.ntheta, 0.2))
        x = o.optimize(np.asarray(start, float))
        return optimize.OptimizeResult(x=x, fun=o.last_optimum_value())

    def fit(self, reml=True, starts=None, optimizer="lbfgsb"):
        best = None
        starts = starts or [np.where(np.isfinite(self.lower), 1.0, 0.0),
                            np.where(np.isfinite(self.lower), 0.1, 0.0)]
        bounds = [(lo if np.isfinite(lo) else None, None) for lo in self.lower]
        self.start_devs = []
        for s in starts:
            if optimizer == "bobyqa":
                r = self._bobyqa(s, reml)
                self.start_devs.append(r.fun)
                if best is None or r.fun < best.fun:
                    best = r
                continue
            r = optimize.minimize(self.deviance, s, args=(reml,), method="L-BFGS-B", bounds=bounds)
            # Polish with Nelder-Mead (bounded) for small models; with many parameters it is too
            # slow (over 15 min for 30), and a second L-BFGS-B pass is used.
            if self.ntheta <= 12:
                r2 = optimize.minimize(self.deviance, r.x, args=(reml,), method="Nelder-Mead",
                                       bounds=bounds,
                                       options={"maxiter": 20000, "xatol": 1e-8, "fatol": 1e-10})
            else:
                r2 = optimize.minimize(self.deviance, r.x, args=(reml,), method="L-BFGS-B",
                                       bounds=bounds, options={"maxiter": 5000, "ftol": 1e-12})
            if r2.fun < r.fun:
                r = r2
            self.start_devs.append(r.fun)
            if best is None or r.fun < best.fun:
                best = r
        self.reml = reml
        self.theta = np.maximum(best.x, self.lower)
        self.dev = self.deviance(self.theta, reml)
        beta, r2, _, _, XtVX = self._solve(self.theta)
        self.beta = beta
        self.sigma = np.sqrt(r2 / (self.n - self.p if reml else self.n))
        self.vcov = self.sigma ** 2 * linalg.inv(XtVX)
        self.npar = self.p + self.ntheta + 1
        self.aic = self.dev + 2 * self.npar
        self.singular = bool(np.any(np.isclose(self.theta[np.isfinite(self.lower)], 0, atol=1e-4)))
        return self

    def vcov_at(self, vp):
        _, _, _, _, XtVX = self._solve(vp[:-1])
        return vp[-1] ** 2 * linalg.inv(XtVX)

    def test(self, name):
        """F (= t^2) and Satterthwaite df for one fixed-effect coefficient (needs a REML fit)."""
        assert self.reml
        L = np.zeros(self.p)
        L[self.xnames.index(name)] = 1.0
        est = L @ self.beta
        var = L @ self.vcov @ L
        F = est ** 2 / var
        vp = np.r_[self.theta, self.sigma]
        h = 1e-4 * np.maximum(np.abs(vp), 1e-2)
        k = vp.size
        H = np.zeros((k, k))
        f0 = self.deviance_vp(vp)
        for i in range(k):
            for j in range(i, k):
                ei, ej = np.eye(k)[i] * h[i], np.eye(k)[j] * h[j]
                H[i, j] = H[j, i] = (self.deviance_vp(vp + ei + ej) - self.deviance_vp(vp + ei - ej)
                                     - self.deviance_vp(vp - ei + ej)
                                     + self.deviance_vp(vp - ei - ej)) / (4 * h[i] * h[j])
        g = np.array([(L @ self.vcov_at(vp + np.eye(k)[i] * h[i]) @ L
                       - L @ self.vcov_at(vp - np.eye(k)[i] * h[i]) @ L) / (2 * h[i])
                      for i in range(k)])
        A = 2 * linalg.pinvh(H)
        df = 2 * var ** 2 / (g @ A @ g)
        return {"estimate": est, "se": np.sqrt(var), "F": F, "df": df,
                "p": stats.f.sf(F, 1, df), "hessian_min_eig": float(np.linalg.eigvalsh(H).min())}


def design_2x2(df: pd.DataFrame) -> tuple[np.ndarray, list[str]]:
    """R's default treatment coding: control and post are the reference levels (alphabetical)."""
    vf = (df["VF"] == "paired").to_numpy(float)
    pre = (df["pairing"] == "pre").to_numpy(float)
    X = np.column_stack([np.ones(len(df)), vf, pre, vf * pre])
    return X, ["(Intercept)", "VFpaired", "pairingpre", "VFpaired:pairingpre"]


def random_terms(df: pd.DataFrame, groupings: dict[str, np.ndarray], slopes: str) -> list[RandomTerm]:
    """Random terms on each grouping: 'none' (intercepts), 'pairing', 'interaction' or 'full'."""
    X, _ = design_2x2(df)
    cols = {"none": [0], "pairing": [0, 2], "interaction": [0, 3], "full": [0, 1, 2, 3]}[slopes]
    return [RandomTerm(name, g, X[:, cols]) for name, g in groupings.items()]
