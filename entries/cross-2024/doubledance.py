"""Loading and linear mixed models for the Double Dance project (OSF:byje6).

Cross, Darda, Moffat, Munoz, Humphries & Kirsch (2024), Scientific Reports 14,
doi:10.1038/s41598-024-72659-7.

Files are read from OSF Storage at the version pinned below, into memory, and
their SHA-256 is checked against the registry's target list
(targets/osf.json, published_version 2024-09-05T09:17:41.694069).

Where each method detail comes from:

- Model formulas, coding and fitting criterion follow the project's own
  analysis code, `data and code/double_dancer_final.Rmd` (version 2), which
  the paper names as its scripts ("all raw data and scripts used for analyses
  are available online", Methods, Open science statement):
  sync.c and gaze.c coded +0.5 (synchronous, facing toward) and -0.5; age.c
  and dance.c are `scale()` of the row-level columns (mean-centred and divided
  by the SD); the rating models are fitted by maximum likelihood
  (`REML = FALSE`), the ROI models by REML (lme4's default); the behavioural
  models carry year as a random intercept `(1|year)` (Rmd lines 165, 169).
- p-values: the Supplementary Tables are sjPlot::tab_model output, which
  gives t tests on the residual degrees of freedom (n minus the number of
  fixed coefficients). The table's p-values agree with that (fMRI enjoyment
  dance t = 1.56, p = 0.124: t on 73 df gives 0.123, the normal 0.119). This
  reading is not among the claims file's; it is added because the tables
  match it. The claims file's three readings are all computed: Satterthwaite
  t (lmerTest's method), Kenward-Roger t and Wald z.
- Kenward-Roger follows pbkrtest, which emmeans calls (Kenward & Roger 1997):
  an ML model is refitted by REML for the adjusted covariance Phi_A and the
  P and W matrices, and the df of a contrast use the model's own covariance
  as V0, as emmeans passes it (`Lb_ddf(L, unadjV, adjV)`). The notebook's
  sanity cell checks it against the deposited emtrends df and Supplementary
  Table 2b (df 63.16).
- Post hoc tests follow the Rmd's emmeans calls: `pairwise ~ sync.c`
  (contrast averaged over the other factor), `pairwise ~ gaze.c*sync.c`
  (six pairs, Tukey), `pairwise ~ gaze.c|sync.c` (one contrast per level, no
  adjustment needed) and `emtrends(..., specs = ~ sync.c + gaze.c)` slopes,
  with Kenward-Roger df and covariance, emmeans' default for lmer models.
- Nakagawa R2 as performance::r2_nakagawa: variance of the fixed-effect
  predictions (n - 1 denominator) over that plus the random-intercept
  variances and the residual variance.
"""

import hashlib
import io

import fsspec
import numpy as np
import pandas as pd
from scipy import linalg, optimize, stats

OSF_PROJECT = "byje6"
PUBLISHED_VERSION = "2024-09-05T09:17:41.694069"

# path under "data and code/": (download address, version, size, sha256), from targets/osf.json
FILES = {
    "demo_combined.csv": ("https://osf.io/download/ercb8/", 1, 1863,
                          "f4e5d9abdaa35c6f2c8f5ac134266683cc00458a02dd0f0ad00dec050bc5a4e5"),
    "data_combined.csv": ("https://osf.io/download/ewfha/", 1, 15428,
                          "360b70d9cbb684cfa96bc6f516e5bd01f70e8c37d21b9049e4d86bfdbb145981"),
    "fmri/demo_fmri.csv": ("https://osf.io/download/t3g9w/", 1, 517,
                           "e0020f11cf4004a5b7c41ca8db20654f44a9f62d9f58ae7413165d28bfc3f4d0"),
    "fmri/networks_response.csv": ("https://osf.io/download/9q6da/", 1, 2219,
                                   "8ee2cdf79979558e3f518cdd39a442f9484c016621047454208645e297b3ce8b"),
    "fmri/dd_ratings_fmri.csv": ("https://osf.io/download/6567202baa3a762961d6aa17/", 1, 3085,
                                 "bcef771791eee898f1e2c0296a557ce8d27fd10ec41e60e0f037cad3655cc5b5"),
    "fmri/tom_response.csv": ("https://osf.io/download/6567202ba7a483535d71421c/", 1, 6774,
                              "f2f5d8b25fe7d2050bbf6409af672e1560e1414f164a673c948ea55e0e894194"),
    "fmri/aon_response.csv": ("https://osf.io/download/zqpwf/", 1, 12979,
                              "f692683a3265f3845d365a64628ce83ddcab59cffb3287c54cb7ffac1a141ae3"),
    "fmri/aon_togetherness_estimates.csv": ("https://osf.io/download/67r9a/", 1, 9006,
                                            "01e72963989677140533abbe00a9edd63bfe58a68367a11ed34967967be79e1c"),
    "fmri/aon_liking_estimates.csv": ("https://osf.io/download/jtpgb/", 1, 9062,
                                      "3a2342450a104869ad03c117c08712d941de7b771e8c9e1c271d944d82372633"),
    "fmri/tom_liking_estimates.csv": ("https://osf.io/download/65719e895022f636a288ebca/", 1, 4241,
                                      "db7a8918667696d59c9344e32669b4f18c051a60429076ef61c1a0f93bde3b2a"),
    "fmri/tom_togetherness_estimates.csv": ("https://osf.io/download/65719e8a02fa9633927d2993/", 1, 4191,
                                            "2c1f5b69d230d07e2d758be536bb67e36f1c87ae615d3d205055cb24c7e749d9"),
    "fmri/aon_estimates.csv": ("https://osf.io/download/5gr3n/", 1, 8810,
                               "35f89d9baecc972b2d6dda7847598e06bf9471a0643fa212d70badf36bf4f547"),
    "double_dancer_final.Rmd": ("https://osf.io/download/fmau6/", 2, 37282,
                                "835b028dcc0ec6955f0fa0f7a5ea04fffa39614ed66089719c534f36eefb6cfe"),
    "fmri/tom_estimates.csv": ("https://osf.io/download/65719e90a0121a3423317b12/", 1, 4166,
                               "3d5d76f8954f7289290a7092f3d991c3b828a994a928a884c195cbae903dd3cd"),
}

AON_ROIS = ["left_IFG", "left_IPL", "left_SI", "left_SMA", "left_STS", "left_FG", "left_lat_occip",
            "left_dPMC", "right_IFG2", "right_IFG", "right_IPL", "right_IPS", "right_SI", "right_SMA",
            "right_SPL", "right_STS", "right_FG", "right_lat_occip", "right_dPMC"]
TOM_ROIS = ["dMPFC", "leftSTS", "leftTPJ", "leftTP", "precuneus", "rightSTS", "rightTPJ", "rightTP",
            "vMPFC"]

_cache = {}


def read_bytes(path):
    """Read one file at its pinned version into memory and check its SHA-256."""
    if path not in _cache:
        url, version, size, sha = FILES[path]
        fs = fsspec.filesystem("http")
        last = None
        for _ in range(5):  # OSF answers 503 now and then
            try:
                with fs.open(f"{url}?version={version}", block_size=2**20, size=size) as fh:
                    data = fh.read()
                break
            except Exception as e:  # noqa: BLE001
                last = e
        else:
            raise last
        got = hashlib.sha256(data).hexdigest()
        if got != sha:
            raise ValueError(f"{path}: sha256 {got} differs from the pinned {sha}")
        _cache[path] = data
    return _cache[path]


def read_csv(path):
    return pd.read_csv(io.BytesIO(read_bytes(path)))


def zscore(x):
    """R's scale(): centre on the mean and divide by the SD (n - 1), ignoring NaN."""
    x = np.asarray(x, float)
    return (x - np.nanmean(x)) / np.nanstd(x, ddof=1)


def code_conditions(df, sync_col, gaze_col):
    """+0.5 for synchronous (1) and facing toward (1 or "facing"), -0.5 otherwise (Rmd lines 58-59, 416-417)."""
    out = df.copy()
    out["sync_c"] = np.where(out[sync_col] == 1, 0.5, -0.5)
    g = out[gaze_col]
    out["gaze_c"] = np.where((g == 1) | (g == "facing"), 0.5, -0.5)
    return out


def load_behaviour():
    """Behavioural ratings, one row per participant and condition, coded as in the Rmd.

    Rows without age are dropped after scaling, as lmer drops them (participant 6, 2012).
    """
    b = code_conditions(read_csv("data_combined.csv"), "sync", "gaze")
    b["age_c"] = zscore(b["age"])
    b["dance_c"] = zscore(b["dance"])
    return b


def load_fmri_ratings():
    f = code_conditions(read_csv("fmri/dd_ratings_fmri.csv"), "sync", "gaze")
    f["age_c"] = zscore(f["age"])
    f["dance_c"] = zscore(f["dance"])
    return f


def load_roi(network):
    """ROI responses joined to demographics and ratings, as the Rmd builds aon_dd and tom_dd."""
    if network == "aon":
        r = read_csv("fmri/aon_response.csv").rename(columns={"synchrony": "sync"})
    else:
        r = read_csv("fmri/tom_response.csv").rename(columns={"synchromy": "sync"})
    r = code_conditions(r, "sync", "eyegaze")
    demo = read_csv("fmri/demo_fmri.csv")[["sID", "age", "dance"]]
    rat = code_conditions(read_csv("fmri/dd_ratings_fmri.csv"), "sync", "gaze")[
        ["sID", "sync_c", "gaze_c", "liking", "togetherness"]]
    r = r.merge(demo, on="sID").merge(rat, on=["sID", "sync_c", "gaze_c"])
    r["age_c"] = zscore(r["age"])
    r["dance_c"] = zscore(r["dance"])
    # parametric models: scale() over all rows (Rmd lines 755-756), reading (a)
    r["liking_c"] = zscore(r["liking"])
    r["togetherness_c"] = zscore(r["togetherness"])
    # reading (b): centred within participant
    for v in ["liking", "togetherness"]:
        r[v + "_w"] = r[v] - r.groupby("sID")[v].transform("mean")
    return r


def without(df, sid):
    """The fMRI data without one participant, with every scale()d column recomputed on the rest,
    as the Rmd would compute it on a 19-participant file."""
    d = df[df.sID != sid].copy()
    for v in ["age", "dance", "liking", "togetherness"]:
        if v + "_c" in d:
            d[v + "_c"] = zscore(d[v])
    return d


# ---------------------------------------------------------------- linear mixed models

def design(df, terms):
    """Fixed-effect design from a list of terms; a term "a:b" is the product of columns a and b."""
    cols = [np.ones(len(df))]
    for t in terms:
        v = np.ones(len(df))
        for part in t.split(":"):
            v = v * df[part].to_numpy(float)
        cols.append(v)
    return np.column_stack(cols), ["(Intercept)"] + list(terms)


class LMM:
    """Gaussian linear mixed model with one or more random intercepts, fitted by ML or REML.

    The relative variances are optimised with the residual variance and the
    fixed effects profiled out, as lme4 does.
    """

    def __init__(self, df, y, terms, groups, reml):
        d = df.dropna(subset=[y] + [p for t in terms for p in t.split(":")]).reset_index(drop=True)
        self.data = d
        self.y = d[y].to_numpy(float)
        self.X, self.names = design(d, terms)
        self.Z = []
        for g in groups:
            codes = pd.factorize(d[g])[0]
            Zg = np.zeros((len(d), codes.max() + 1))
            Zg[np.arange(len(d)), codes] = 1
            self.Z.append(Zg)
        self.groups = list(groups)
        self.reml = reml
        self.n, self.p = self.X.shape
        self._fit()

    def _profiled(self, g):
        n, p = self.n, self.p
        H = np.eye(n) + sum(gi * Z @ Z.T for gi, Z in zip(g, self.Z))
        c = linalg.cho_factor(H, lower=True)
        Hi_X = linalg.cho_solve(c, self.X)
        XtHiX = self.X.T @ Hi_X
        beta = linalg.solve(XtHiX, Hi_X.T @ self.y, assume_a="pos")
        r = self.y - self.X @ beta
        rss = r @ linalg.cho_solve(c, r)
        logdetH = 2 * np.log(np.diag(c[0])).sum()
        if self.reml:
            s2 = rss / (n - p)
            dev = (n - p) * np.log(2 * np.pi * s2) + logdetH + np.linalg.slogdet(XtHiX)[1] + (n - p)
        else:
            s2 = rss / n
            dev = n * np.log(2 * np.pi * s2) + logdetH + n
        return dev, beta, s2

    def _fit(self):
        k = len(self.Z)
        best = None
        for start in [0.5, 1.0, 2.0]:
            res = optimize.minimize(lambda th: self._profiled(th ** 2)[0], np.full(k, start),
                                    method="L-BFGS-B", bounds=[(0, None)] * k,
                                    options={"ftol": 1e-14, "gtol": 1e-10})
            if best is None or res.fun < best.fun:
                best = res
        g = best.x ** 2
        self.deviance, self.beta, self.sigma2 = self._profiled(g)
        self.tau = g * self.sigma2
        self.loglik = -self.deviance / 2
        self.vcov = self._vcov(np.r_[self.tau, self.sigma2])
        self.se = np.sqrt(np.diag(self.vcov))
        self._A = None
        self._table = None

    def _V(self, varpar):
        return varpar[-1] * np.eye(self.n) + sum(t * Z @ Z.T for t, Z in zip(varpar[:-1], self.Z))

    def _vcov(self, varpar):
        Vi_X = linalg.solve(self._V(varpar), self.X, assume_a="pos")
        return linalg.inv(self.X.T @ Vi_X)

    def _dev_varpar(self, varpar):
        """-2 log likelihood (or REML criterion) at given variances, fixed effects profiled."""
        V = self._V(varpar)
        c = linalg.cho_factor(V, lower=True)
        Vi_X = linalg.cho_solve(c, self.X)
        XtViX = self.X.T @ Vi_X
        beta = linalg.solve(XtViX, Vi_X.T @ self.y, assume_a="pos")
        r = self.y - self.X @ beta
        dev = 2 * np.log(np.diag(c[0])).sum() + r @ linalg.cho_solve(c, r)
        if self.reml:
            dev += np.linalg.slogdet(XtViX)[1] + (self.n - self.p) * np.log(2 * np.pi)
        else:
            dev += self.n * np.log(2 * np.pi)
        return dev

    def _varpar_cov(self):
        """Asymptotic covariance of the variance parameters, 2 H^-1 of the deviance (lmerTest)."""
        if self._A is None:
            vp = np.r_[self.tau, self.sigma2]
            m = len(vp)
            h = np.maximum(np.abs(vp), 1e-3) * 1e-3
            Hs = np.zeros((m, m))
            for i in range(m):
                for j in range(m):
                    ei, ej = np.eye(m)[i] * h[i], np.eye(m)[j] * h[j]
                    Hs[i, j] = (self._dev_varpar(vp + ei + ej) - self._dev_varpar(vp + ei - ej)
                                - self._dev_varpar(vp - ei + ej) + self._dev_varpar(vp - ei - ej)) / (4 * h[i] * h[j])
            self._A = 2 * linalg.pinv(Hs)
        return self._A

    def satterthwaite_df(self, c):
        c = np.asarray(c, float)
        vp = np.r_[self.tau, self.sigma2]
        A = self._varpar_cov()
        grad = np.zeros(len(vp))
        for i in range(len(vp)):
            h = max(abs(vp[i]), 1e-3) * 1e-4
            e = np.eye(len(vp))[i] * h
            lo = vp - e
            if lo[i] < 0:  # boundary: forward difference
                grad[i] = (c @ self._vcov(vp + e) @ c - c @ self.vcov @ c) / h
            else:
                grad[i] = (c @ self._vcov(vp + e) @ c - c @ self._vcov(lo) @ c) / (2 * h)
        var = c @ self.vcov @ c
        denom = grad @ A @ grad
        return 2 * var ** 2 / denom if denom > 0 else np.inf

    def reml_refit(self):
        """The same model fitted by REML (itself when already REML), as pbkrtest refits an ML model."""
        if self.reml:
            return self
        if getattr(self, "_reml", None) is None:
            m = object.__new__(LMM)
            m.__dict__.update({k: getattr(self, k) for k in ["data", "y", "X", "names", "Z", "groups", "n", "p"]})
            m.reml = True
            m._fit()
            self._reml = m
        return self._reml

    def _kr_parts(self):
        """Kenward-Roger pieces as pbkrtest::vcovAdj computes them, on the REML fit: the P_i
        matrices, W (2 times the inverse of the expected information of the variances) and the
        adjusted covariance Phi_A of the fixed effects. Kenward & Roger (1997), Biometrics 53."""
        m = self.reml_refit()
        if getattr(m, "_kr", None) is None:
            G = [Z @ Z.T for Z in m.Z] + [np.eye(m.n)]
            Vi = linalg.inv(m._V(np.r_[m.tau, m.sigma2]))
            Phi = m.vcov
            ViX = Vi @ m.X
            Proj = Vi - ViX @ Phi @ ViX.T
            P = [-(ViX.T @ Gi @ ViX) for Gi in G]
            k = len(G)
            PG = [Proj @ Gi for Gi in G]
            IE2 = np.array([[np.sum(PG[i] * PG[j].T) for j in range(k)] for i in range(k)])
            W = 2 * linalg.pinv(IE2)
            U = np.zeros_like(Phi)
            for i in range(k):
                for j in range(k):
                    Q = ViX.T @ G[i] @ Vi @ G[j] @ ViX
                    U += W[i, j] * (Q - P[i] @ Phi @ P[j])
            m._kr = dict(P=P, W=W, PhiA=Phi + 2 * Phi @ U @ Phi)
        return m._kr

    def kr_df(self, c):
        """Kenward-Roger df of one contrast, as pbkrtest::Lb_ddf(L, V0, Vadj) with V0 this
        model's covariance (emmeans passes the unadjusted one) and P, W from the REML fit."""
        c = np.asarray(c, float)[None, :]
        kr = self._kr_parts()
        V0 = self.vcov
        Theta = c.T @ c / (c @ V0 @ c.T)
        TV = Theta @ V0
        k = len(kr["P"])
        u = [TV @ kr["P"][i] @ V0 for i in range(k)]
        A1 = sum(kr["W"][i, j] * np.trace(u[i]) * np.trace(u[j]) for i in range(k) for j in range(k))
        A2 = sum(kr["W"][i, j] * np.sum(u[i] * u[j].T) for i in range(k) for j in range(k))
        q = 1
        B = (A1 + 6 * A2) / (2 * q)
        g = ((q + 1) * A1 - (q + 4) * A2) / ((q + 2) * A2)
        den = 3 * q + 2 * (1 - g)
        c1, c2, c3 = g / den, (q - g) / den, (q + 2 - g) / den
        rho = ((1 - A2 / q) / (1 - c2 * B)) ** 2 * (1 + c1 * B) / (1 - c3 * B)
        return 4 + (q + 2) / (q * rho - 1)

    def contrast(self, c, df="satterthwaite"):
        """Estimate, SE, t, df and two-sided p of a linear combination of the fixed effects.
        df: "satterthwaite" (lmerTest), "residual" (sjPlot), "wald" (normal) or "kr"
        (Kenward-Roger with the adjusted covariance from the REML fit, as emmeans and
        lmerTest compute it)."""
        c = np.asarray(c, float)
        est = c @ self.beta
        se = np.sqrt(c @ self.vcov @ c)
        if df == "satterthwaite":
            d = self.satterthwaite_df(c)
        elif df == "residual":
            d = self.n - self.p
        elif df == "kr":
            se = np.sqrt(c @ self._kr_parts()["PhiA"] @ c)
            d = self.kr_df(c)
        else:
            d = np.inf
        t = est / se
        return dict(estimate=est, se=se, t=t, df=d, p=2 * stats.t.sf(abs(t), d))

    def coef(self, term):
        return np.eye(self.p)[self.names.index(term)]

    def table(self, kr=True):
        """Fixed effects with p-values under four readings: residual-df t (sjPlot, the
        paper's tables), Satterthwaite t (lmerTest), Kenward-Roger t (REML-based adjusted
        covariance and df, pbkrtest) and Wald z."""
        if getattr(self, "_table", None) is not None and (not kr or "p_kr" in self._table):
            return self._table
        rows = []
        for i, nm in enumerate(self.names):
            c = np.eye(self.p)[i]
            r = self.contrast(c, "residual")
            ci = stats.t.ppf(0.975, r["df"]) * r["se"]
            row = dict(term=nm, estimate=r["estimate"], se=r["se"], t=r["t"],
                       ci_low=r["estimate"] - ci, ci_high=r["estimate"] + ci,
                       p_resid=r["p"], df_satt=self.satterthwaite_df(c),
                       p_satt=self.contrast(c)["p"])
            if kr:
                k = self.contrast(c, "kr")
                row.update(df_kr=k["df"], p_kr=k["p"])
            row["p_wald"] = self.contrast(c, "wald")["p"]
            rows.append(row)
        self._table = pd.DataFrame(rows).set_index("term")
        return self._table

    def r2_nakagawa(self):
        vf = np.var(self.X @ self.beta, ddof=1)
        tot = vf + self.tau.sum() + self.sigma2
        return dict(marginal=vf / tot, conditional=(vf + self.tau.sum()) / tot)

    def lrt_against(self, other):
        """Likelihood ratio test of this model against a nested one with fewer variance terms."""
        stat = 2 * (self.loglik - other.loglik)
        return dict(chi2=stat, p_chi2_1=stats.chi2.sf(stat, 1), p_mixture=0.5 * stats.chi2.sf(stat, 1))


def cell_vector(model, sync, gaze, trend=None):
    """Coefficient vector for a cell mean (covariates at their mean, 0 after scaling), or, with
    `trend`, for the slope of that variable within the cell (emtrends)."""
    vals = {"sync_c": sync, "gaze_c": gaze}
    c = np.zeros(model.p)
    for i, nm in enumerate(model.names):
        if nm == "(Intercept)":
            c[i] = 0 if trend else 1
            continue
        parts = nm.split(":")
        if trend:
            if trend not in parts:
                continue
            parts = [q for q in parts if q != trend]
        v = 1.0
        for q in parts:
            v *= vals.get(q, 0.0)
        c[i] = v
    return c


CELLS = [(0.5, 0.5), (0.5, -0.5), (-0.5, 0.5), (-0.5, -0.5)]
CELL_NAMES = {(0.5, 0.5): "sync toward", (0.5, -0.5): "sync away", (-0.5, 0.5): "async toward",
              (-0.5, -0.5): "async away"}


def pairwise_tukey(model, trend=None, df="kr"):
    """All six pairwise contrasts of the four cells, Tukey-adjusted with the studentized range
    on each contrast's df, Kenward-Roger ("kr", emmeans' default) or "satterthwaite"
    (emmeans `pairwise ~ gaze.c*sync.c`)."""
    rows = []
    for i in range(4):
        for j in range(i + 1, 4):
            a, b = CELLS[i], CELLS[j]
            c = cell_vector(model, *a, trend) - cell_vector(model, *b, trend)
            r = model.contrast(c, df)
            r["p_tukey"] = stats.studentized_range.sf(abs(r["t"]) * np.sqrt(2), 4, r["df"])
            r["contrast"] = f"{CELL_NAMES[a]} - {CELL_NAMES[b]}"
            rows.append(r)
    return pd.DataFrame(rows).set_index("contrast")


def fit_rating_model(df, y, year=None):
    """Rating model of the Rmd (lines 165, 169, 334, 338), ML. `year`: None (fMRI), "random"
    (the Rmd and Supplementary Table 1a) or "fixed" (the Methods' text)."""
    terms = ["sync_c", "gaze_c", "sync_c:gaze_c", "age_c", "dance_c"]
    groups = ["sID"]
    d = df.rename(columns={"id": "sID"}) if "id" in df else df
    if year == "fixed":
        d = d.assign(year2023=(d["year"] == 2023).astype(float))
        terms = terms + ["year2023"]
    elif year == "random":
        groups = ["sID", "year"]
    return LMM(d, y, terms, groups, reml=False)


def fit_roi_model(df, roi, rating=None, covariates=True, centring="grand"):
    """ROI models of the Rmd, REML. Without `rating`: roi ~ sync*gaze + age + dance (line 468).
    With `rating` ("liking" or "togetherness"): roi ~ rating*sync*gaze (line 763), centred
    over all rows ("grand", the Rmd) or within participant ("within"); `covariates` adds
    age and dance (the Methods' "same models with an added 3-way interaction")."""
    if rating is None:
        terms = ["sync_c", "gaze_c", "sync_c:gaze_c", "age_c", "dance_c"]
    else:
        r = rating + ("_c" if centring == "grand" else "_w")
        terms = [r, "sync_c", "gaze_c", f"{r}:sync_c", f"{r}:gaze_c", "sync_c:gaze_c",
                 f"{r}:sync_c:gaze_c"]
        if covariates:
            terms = terms + ["age_c", "dance_c"]
    return LMM(df, roi, terms, ["sID"], reml=True)
