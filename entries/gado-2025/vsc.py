"""Loading and statistics for Gado & Gamer (2025) on OSF:mc85y ("Virtual Social Conditioning").

The project's aggregated data are semicolon-separated tables, one folder per experiment
(Data-Wave1 is Experiment 1, Data-Wave2 is Experiment 2). Each file is read from OSF Storage at the
version pinned below (the current version on 2026-12-21, as in targets/osf.json), streamed into
memory, and its SHA-256 is checked before use.

Statistics. The paper fits linear mixed models in Pymer4 (lme4) with a random intercept per
participant and reports type III F-tests with orthogonal polynomial contrasts and Satterthwaite
degrees of freedom (Methods, Statistical analyses, paragraph 1). R is not available in the
entry's environment, so `lmm` implements that model here:
- REML fit of y = X b + u_participant + e, parameterised as lme4 does (theta = sd_u / sigma, sigma).
- Factors are coded with R's contr.poly (orthogonal polynomial contrasts, the paper's choice);
  continuous covariates are z-scored over the rows entering the model, as the paper's code does
  (plot_ratings.py, plot_gaze.py, plot_behavior.py, plot_physio.py: `(x - x.mean()) / x.std()`).
- A term's F-test is the joint Wald test of its coefficients, which with these sum-to-zero codes
  is lmerTest's type III test. Denominator df follow lmerTest's Satterthwaite method: the
  covariance of (theta, sigma) is twice the inverse Hessian of the REML deviance, the gradient
  of the contrast variance is taken numerically, and multi-df terms use lmerTest's
  eigen-decomposition (contestMD).
- Post-hoc contrasts (supplement) are Satterthwaite t-tests of differences of estimated marginal
  means at the covariate mean (0 after z-scoring), Holm-adjusted within each family, as
  pymer4's post_hoc(p_adjust="holm") does through emmeans. emmeans may use Kenward-Roger df
  where pbkrtest is installed; Satterthwaite is used here (a standard choice; it changes df only
  slightly).

Cluster-based permutation tests (acquisition-phase physiology) follow the Methods (Statistical
analyses, paragraph 3) and plot_physio.py (calculate_cluster_length,
null_distribution_cluster_length): 10 Hz samples from 0 to 5 s after interaction onset
(plot_physio_acq, `df["time"] <= 5`), a test at every time point, clusters of consecutive
p < .05, cluster size as length in samples, the null distribution of the longest cluster per
effect over 1000 permutations that shuffle condition within participant and SPAI across
participants. A cluster is significant when its length exceeds the 95th percentile of that null
(the claims file's criterion, acq-hr-exp1; `significant`). The paper's code (plot_physio_acq) keeps
instead clusters with 1 - percentileofscore(null, length)/100 < .05 (`p_cluster`), where scipy's
default kind "rank" counts null values equal to the length at half weight; both are returned, and the
two rules differ only for a cluster whose length equals a value of the null near its 95th percentile.
Two per-time-point models (claims file, acq-hr-exp1):
- reading (b), judged: the repeated-measures ANCOVA the Methods name. For participants with both
  conditions it is computed in closed form (condition and condition x SPAI from the paired
  differences regressed on SPAI, SPAI from the participant means regressed on SPAI, df n - 2),
  which equals the random-intercept LMM F for complete pairs when the participant variance is not
  at zero (`rm_ancova`). `lmm_timepoint` fits the LMM itself for the skin conductance variant
  where some participants have one interaction.
- reading (a), variant: the code's perform_rmANCOVA, statsmodels OLS of
  `dv ~ C(condition) * SPAI + (1|VP)` with type II sums of squares, where patsy evaluates
  `(1|VP)` as the bitwise OR of 1 and the participant number, a numeric regressor.
"""
import hashlib
import io

import fsspec
import numpy as np
import pandas as pd
from scipy import optimize, stats

DATASET = "osf:mc85y"
# The project's date_modified when the target list was built (docs/archives/osf.md); each file is
# pinned by its own version and SHA-256 below.
VERSION = "2025-02-05T10:29:53.033055"
OSF = "https://osf.io/download/{}/?version={}"
# path in "Aggregated Data/": (download id, version, size in bytes, sha256), from targets/osf.json
FILES = {
    'Data-Wave1/walking_distance.csv': ('twdg7', 1, 23228, '372eb948d1f6080fd17d86b6a9dec876f83441ded5afcbf88aa3402b3e6022f2'),
    'Data-Wave1/distance_vh.csv': ('qxc4r', 2, 43922801, 'b887889265f69e908a4ecf2e3db58f416d4f7a106920b073493a5653bf8eb78e'),
    'Data-Wave1/scores_summary.csv': ('np7mh', 2, 25687, '94402ac99f9588c68c363774d6359894ca61b2f82f2637e788cd5e7dc8b19bb7'),
    'Data-Wave1/eda.csv': ('mqn4h', 1, 251434, 'feb5eb2e333c813c2ccff7f7693687632f0be1feb960a822a8bcabc4aeff4a59'),
    'Data-Wave1/events.csv': ('76nrq', 3, 237859, 'c80e3e6f3916fb9d675b3b85588be76a92d2fba28a642bfb0a6a6a22c54f14cb'),
    'Data-Wave1/eda_interaction.csv': ('4hkzf', 1, 1427673, '8f9f6f2d0f3283a4ed28f08e734fdca6eb96d8e46dd6bbaa5e1b604f4424df83'),
    'Data-Wave1/hr.csv': ('hk8ug', 1, 235492, 'df3d3b8e24c311d7b979241c203f63304d95227d34fa8a6daa01c91944a8d7d2'),
    'Data-Wave1/gaze.csv': ('zvhrj', 3, 433807, 'd759cf6827134445f0775d017a7706b74fdb1f987980ff92c2c8a9f2398e1983'),
    'Data-Wave1/hr_interaction.csv': ('pt9zx', 1, 1877093, '4265ff893d89a9f04d261ef31ab1cfca00313a05a1c0b2451edc1f7b8aa99f40'),
    'Data-Wave1/pupil.csv': ('4mkuv', 3, 225184, '1da49d9b07c98627ce4fde990a588cd408b4a3036ca6157b5f7d97d2704537df'),
    'Data-Wave1/ratings.csv': ('gw3c6', 2, 289996, 'f1215396e37a3b38d3557a20db387465eb6d57a19f2a6515f075dae564bce1bd'),
    'Data-Wave1/pupil_interaction.csv': ('mnfjt', 2, 2859510, '33ccf4c101e5e74f532dd5f24ebc4359bb5a27003bfdfe59192ad811c9050d74'),
    'Data-Wave2/eda.csv': ('ykxdg', 1, 413013, '1073e124d05783e9db8c72629a73920c3f92af24ad6c880ccdc5c5629a520cd2'),
    'Data-Wave2/events.csv': ('6q2ka', 2, 464953, '32aae1c887d728c867c831a206b725c722db7117cde2daa4e085e2e0d7eee80b'),
    'Data-Wave2/gaze.csv': ('3xr4y', 3, 497143, '265dc9196ccfab63d551fc0343c70fbfe68ca8d1f96be2577351b6035b6055c3'),
    'Data-Wave2/distance_vh.csv': ('m2aqv', 1, 24684799, 'bc11b0289be0b9248194bedd22058065ae567b1c2c598a8b68701e85b748fff8'),
    'Data-Wave2/eda_interaction.csv': ('6rt8p', 1, 8108509, '27c76b49126b0723fd4843589dad816acb96cc0f81ad2abca900d5459352acf5'),
    'Data-Wave2/hr.csv': ('anfqw', 1, 399537, '43f1b2b3acdffdd22382a17a367f8166272d9bbebd20594705496fcbbd5ccde0'),
    'Data-Wave2/hr_interaction.csv': ('64h7x', 1, 5247493, '6f76db33898cc795d2411b0ea53f0b9f8d7941ae1b57ebb3e20f0eb78593d39f'),
    'Data-Wave2/scores_summary.csv': ('aph8e', 2, 29399, '65ae411993285c3666aa9fa581b408223d8ee93aab888b4db393c119019feba6'),
    'Data-Wave2/walking_distance.csv': ('ca4vz', 1, 26369, 'e34afda74cd1f98b638f1bf234d98a0a223cfc9ea730b3fd64a727303b855fef'),
    'Data-Wave2/pupil.csv': ('x9q7s', 3, 407517, '7a28b96955db5a11de195c2e38d936e4bd9a8d61027e13004b0bb02c6860577c'),
    'Data-Wave2/pupil_interaction.csv': ('uhcvk', 2, 7457851, '5071ab68533d47e4c01dbc838f7ff629f39c35dce7d5684201038b05fd5a90cd'),
    'Data-Wave2/ratings.csv': ('mr768', 2, 335690, 'd104d36e8ec066e35b9a92a21abde160e9b52ed5b0f2d75699be66db6fd26e78'),
}

# The scale and identity columns kept from each file; the tables repeat every questionnaire score
# on every row, and only SPAI (the paper's social anxiety measure) and age are used here.
KEEP_SCORES = ["SPAI", "age", "gender"]


def read_bytes(path):
    """Read one file at its pinned version into memory and check its SHA-256."""
    fid, version, size, sha = FILES[path]
    with fsspec.filesystem("http").open(OSF.format(fid, version), block_size=2**20, size=size) as fh:
        data = fh.read()
    got = hashlib.sha256(data).hexdigest()
    if got != sha:
        raise ValueError(f"{path}: sha256 {got} differs from the target list's {sha}")
    return data


def load(wave, name, usecols=None):
    """One table of one experiment (wave 1 or 2), e.g. load(1, "ratings")."""
    data = read_bytes(f"Data-Wave{wave}/{name}.csv")
    return pd.read_csv(io.BytesIO(data), sep=";", decimal=".", usecols=usecols, low_memory=False)


def zscore(x):
    """(x - mean) / sd with ddof 1, as pandas .std() in the paper's code."""
    x = np.asarray(x, float)
    return (x - x.mean()) / x.std(ddof=1)


# ---------------------------------------------------------------- linear mixed model ----------

def contr_poly(k):
    """R's contr.poly(k): orthonormal polynomial contrasts, columns linear, quadratic, ..."""
    x = np.arange(1, k + 1, dtype=float)
    X = np.vander(x - x.mean(), k, increasing=True)
    Q, _ = np.linalg.qr(X)
    Q = Q[:, 1:] * np.sign(Q[-1, 1:])  # R's sign convention: increasing contrasts end positive
    return Q


def design(df, factors, covariates, terms):
    """Fixed-effects design matrix.

    factors: {column: [levels in order]}, coded with contr.poly.
    covariates: list of numeric columns, z-scored over the rows given.
    terms: list of terms, each a tuple of column names (main effects and interactions).
    Returns X and a dict {term name: column indices}.
    """
    codes = {}
    for f, levels in factors.items():
        C = contr_poly(len(levels))
        idx = df[f].map({lv: i for i, lv in enumerate(levels)})
        if idx.isna().any():
            raise ValueError(f"{f} has values outside {levels}")
        codes[f] = C[idx.to_numpy(int)]
    for c in covariates:
        codes[c] = zscore(df[c].to_numpy(float))[:, None]
    cols = [np.ones((len(df), 1))]
    index = {}
    start = 1
    for term in terms:
        block = np.ones((len(df), 1))
        for name in term:
            m = codes[name]
            block = np.einsum("ni,nj->nij", block, m).reshape(len(df), -1)
        cols.append(block)
        index[":".join(term)] = list(range(start, start + block.shape[1]))
        start += block.shape[1]
    return np.hstack(cols), index


class LMM:
    """Random-intercept LMM fitted by REML, with Satterthwaite tests (lmerTest's method)."""

    def __init__(self, y, X, groups):
        self.y = np.asarray(y, float)
        self.X = np.asarray(X, float)
        g = pd.factorize(np.asarray(groups))[0]
        self.Z = np.zeros((len(g), g.max() + 1))
        self.Z[np.arange(len(g)), g] = 1.0
        self.ZZ = self.Z @ self.Z.T
        self.n, self.p = self.X.shape
        self._fit()

    def _gls(self, theta):
        H = np.eye(self.n) + theta**2 * self.ZZ
        Hi = np.linalg.inv(H)
        XtHiX = self.X.T @ Hi @ self.X
        beta = np.linalg.solve(XtHiX, self.X.T @ Hi @ self.y)
        r = self.y - self.X @ beta
        return H, Hi, XtHiX, beta, r

    def deviance(self, theta, sigma):
        """REML deviance (-2 log restricted likelihood) at (theta, sigma)."""
        H, Hi, XtHiX, beta, r = self._gls(theta)
        s2 = sigma**2
        _, ldH = np.linalg.slogdet(H)
        _, ldX = np.linalg.slogdet(XtHiX / s2)
        return (self.n * np.log(s2) + ldH + ldX + (r @ Hi @ r) / s2
                + (self.n - self.p) * np.log(2 * np.pi))

    def _profile(self, theta):
        H, Hi, XtHiX, beta, r = self._gls(theta)
        s2 = (r @ Hi @ r) / (self.n - self.p)
        return self.deviance(theta, np.sqrt(s2))

    def _fit(self):
        res = optimize.minimize_scalar(self._profile, bounds=(0.0, 20.0), method="bounded",
                                       options={"xatol": 1e-9})
        theta = res.x
        if self._profile(0.0) <= res.fun:
            theta = 0.0
        H, Hi, XtHiX, beta, r = self._gls(theta)
        self.theta = theta
        self.sigma = np.sqrt((r @ Hi @ r) / (self.n - self.p))
        self.beta = beta
        self.vcov = self.sigma**2 * np.linalg.inv(XtHiX)
        # covariance of (theta, sigma): 2 * inverse Hessian of the REML deviance (lmerTest)
        h = np.array([1e-4, 1e-4 * max(self.sigma, 1e-8)])
        vp = np.array([theta, self.sigma])
        Hs = np.zeros((2, 2))
        f0 = self.deviance(*vp)
        for i in range(2):
            for j in range(2):
                if i == j:
                    e = np.zeros(2); e[i] = h[i]
                    Hs[i, i] = (self.deviance(*(vp + e)) - 2 * f0 + self.deviance(*(vp - e))) / h[i]**2
                else:
                    ei = np.zeros(2); ei[i] = h[i]
                    ej = np.zeros(2); ej[j] = h[j]
                    Hs[i, j] = (self.deviance(*(vp + ei + ej)) - self.deviance(*(vp + ei - ej))
                                - self.deviance(*(vp - ei + ej)) + self.deviance(*(vp - ei - ej))) / (4 * h[i] * h[j])
        self.A = 2 * np.linalg.pinv(Hs)
        self._h = h

    def _vcov_at(self, theta, sigma):
        H = np.eye(self.n) + theta**2 * self.ZZ
        Hi = np.linalg.inv(H)
        return sigma**2 * np.linalg.inv(self.X.T @ Hi @ self.X)

    def _df(self, l):
        """Satterthwaite df of the contrast l'beta."""
        vp = np.array([self.theta, self.sigma])
        g = np.zeros(2)
        for i in range(2):
            e = np.zeros(2); e[i] = self._h[i]
            g[i] = (l @ self._vcov_at(*(vp + e)) @ l - l @ self._vcov_at(*(vp - e)) @ l) / (2 * self._h[i])
        v = l @ self.vcov @ l
        denom = g @ self.A @ g
        return 2 * v**2 / denom if denom > 0 else np.inf

    def ftest(self, L):
        """F-test of L beta = 0 (lmerTest contestMD). Returns F, numerator df, denominator df, p."""
        L = np.atleast_2d(np.asarray(L, float))
        q = L.shape[0]
        Lb = L @ self.beta
        if q == 1:
            l = L[0]
            F = Lb[0]**2 / (l @ self.vcov @ l)
            df = self._df(l)
            return F, 1, df, stats.f.sf(F, 1, df)
        VL = L @ self.vcov @ L.T
        d, P = np.linalg.eigh(VL)
        PL = P.T @ L
        t2 = (P.T @ Lb)**2 / d
        F = t2.sum() / q
        nu = np.array([self._df(row) for row in PL])
        E = np.sum(nu[nu > 2] / (nu[nu > 2] - 2))
        df = 2 * E / (E - q) if E > q else np.nan
        return F, q, df, stats.f.sf(F, q, df)

    def ttest(self, l):
        """t-test of l'beta = 0: estimate, t, df, two-sided p."""
        l = np.asarray(l, float)
        est = l @ self.beta
        se = np.sqrt(l @ self.vcov @ l)
        df = self._df(l)
        t = est / se
        return est, t, df, 2 * stats.t.sf(abs(t), df)


def lmm(df, dv, factors=None, covariates=("SPAI",), terms=None, group="VP"):
    """Fit dv ~ terms + (1 | group) and return (model, anova table, design index).

    terms default to the full factorial of factors and covariates.
    """
    import itertools
    factors = dict(factors or {})
    covariates = list(covariates)
    names = list(factors) + covariates
    if terms is None:
        terms = [c for k in range(1, len(names) + 1) for c in itertools.combinations(names, k)]
    df = df.dropna(subset=[dv]).reset_index(drop=True)
    X, index = design(df, factors, covariates, terms)
    model = LMM(df[dv].to_numpy(float), X, df[group].to_numpy())
    rows = []
    for name, cols in index.items():
        L = np.zeros((len(cols), X.shape[1]))
        for i, c in enumerate(cols):
            L[i, c] = 1
        F, q, ddf, p = model.ftest(L)
        rows.append({"term": name, "F": F, "NumDF": q, "DenDF": ddf, "p": p})
    table = pd.DataFrame(rows).set_index("term")
    model.data = df
    model.index = index
    model.factors = factors
    model.covariates = covariates
    model.terms = terms
    return model, table, index


def emm_contrast(model, factor, a, b, at=None):
    """Satterthwaite t-test of the difference of estimated marginal means a - b of `factor`,
    within the levels given in `at` ({other factor: level}), averaging over the remaining
    factors, with covariates at 0 (their mean after z-scoring)."""
    at = at or {}
    cell = {}
    for f, levels in model.factors.items():
        C = contr_poly(len(levels))
        if f == factor:
            cell[f] = (C[levels.index(a)], C[levels.index(b)])
        elif f in at:
            v = C[levels.index(at[f])]
            cell[f] = (v, v)
        else:
            v = C.mean(axis=0)
            cell[f] = (v, v)
    for c in model.covariates:
        cell[c] = (np.zeros(1), np.zeros(1))
    vecs = []
    for side in (0, 1):
        parts = [np.ones(1)]
        for term in model.terms:
            block = np.ones(1)
            for name in term:
                block = np.outer(block, cell[name][side]).ravel()
            parts.append(block)
        vecs.append(np.concatenate(parts))
    return model.ttest(vecs[0] - vecs[1])


def holm(pvals):
    p = np.asarray(pvals, float)
    order = np.argsort(p)
    m = len(p)
    adj = np.empty(m)
    running = 0
    for rank, i in enumerate(order):
        running = max(running, min(1, (m - rank) * p[i]))
        adj[i] = running
    return adj


# ---------------------------------------------------------------- cluster permutation ---------

def clusters(p, alpha=0.05):
    """Runs of consecutive p < alpha: list of (start, end, length) in samples (end exclusive)."""
    out = []
    start = None
    for i, sig in enumerate(np.asarray(p) < alpha):
        if sig and start is None:
            start = i
        if not sig and start is not None:
            out.append((start, i, i - start)); start = None
    if start is not None:
        out.append((start, len(p), len(p) - start))
    return out


def rm_ancova(Yf, Yu, s):
    """Repeated-measures ANCOVA at every time point, participants with both conditions.

    Yf, Yu: arrays (participants, time) for friendly and unfriendly; s: SPAI per participant
    (z-scored inside). Returns p-values (3, time) for condition, SPAI, condition x SPAI, and the
    F values. Condition and its interaction come from the paired difference regressed on SPAI
    (intercept and slope), SPAI from the participant mean regressed on SPAI; df n - 2 each.
    """
    s = zscore(s)
    n = len(s)
    Xd = np.column_stack([np.ones(n), s])
    XtXi = np.linalg.inv(Xd.T @ Xd)
    out_F = []
    for y in (Yu - Yf, (Yu + Yf) / 2):
        b = XtXi @ Xd.T @ y
        r = y - Xd @ b
        s2 = (r**2).sum(axis=0) / (n - 2)
        se = np.sqrt(np.outer(np.diag(XtXi), s2))
        out_F.append((b / se)**2)
    F = np.vstack([out_F[0][0], out_F[1][1], out_F[0][1]])
    return stats.f.sf(F, 1, n - 2), F


def code_ols_p(df, dv):
    """The code's perform_rmANCOVA at one time point (reading (a)): OLS with
    C(condition) * SPAI + (VP | 1) as a numeric term, type II sums of squares."""
    import statsmodels.api as sm
    from statsmodels.formula.api import ols
    d = df.assign(vpor=df["VP"].astype(int) | 1)
    m = ols(f"{dv} ~ C(condition) * SPAI + vpor", data=d).fit()
    a = sm.stats.anova_lm(m, typ=2)
    return np.array([a.loc["C(condition)", "PR(>F)"], a.loc["SPAI", "PR(>F)"],
                     a.loc["C(condition):SPAI", "PR(>F)"]])


def interaction_arrays(df, col, tmax=5.0):
    """Long table of one physiological measure during the friendly and unfriendly interactions
    (0 to tmax s, 10 Hz) as arrays: obs table (VP, condition, SPAI) and Y (observations, time),
    NaN where a sample is missing."""
    d = df[df["event"].isin(["FriendlyInteraction", "UnfriendlyInteraction"]) & (df["time"] <= tmax + 1e-9)].copy()
    d["condition"] = np.where(d["event"] == "FriendlyInteraction", "friendly", "unfriendly")
    d["ti"] = np.round(d["time"] * 10).astype(int)
    wide = d.pivot_table(index=["VP", "condition"], columns="ti", values=col, aggfunc="mean")
    wide = wide.reindex(columns=range(int(round(tmax * 10)) + 1))
    obs = wide.index.to_frame(index=False)
    spai = d.drop_duplicates("VP").set_index("VP")["SPAI"]
    obs["SPAI"] = obs["VP"].map(spai).to_numpy(float)
    return obs, wide.to_numpy(float)


def _pairs(obs, Y):
    """Per participant friendly and unfriendly rows (NaN rows where a condition is missing)."""
    vps = obs["VP"].unique()
    T = Y.shape[1]
    Yf = np.full((len(vps), T), np.nan)
    Yu = np.full((len(vps), T), np.nan)
    pos = {v: i for i, v in enumerate(vps)}
    for k, (v, c) in enumerate(zip(obs["VP"], obs["condition"])):
        (Yf if c == "friendly" else Yu)[pos[v]] = Y[k]
    s = obs.drop_duplicates("VP").set_index("VP").loc[vps, "SPAI"].to_numpy(float)
    return vps, Yf, Yu, s


def rm_ancova_p(Yf, Yu, s):
    """rm_ancova at every time point on the participants with both values at that point."""
    ok = ~np.isnan(Yf) & ~np.isnan(Yu)
    if ok.all():
        return rm_ancova(Yf, Yu, s)
    T = Yf.shape[1]
    P = np.full((3, T), np.nan)
    F = np.full((3, T), np.nan)
    for t in range(T):
        m = ok[:, t]
        p, f = rm_ancova(Yf[m, t:t + 1], Yu[m, t:t + 1], s[m])
        P[:, t], F[:, t] = p[:, 0], f[:, 0]
    return P, F


def _rss(X, Y):
    b, *_ = np.linalg.lstsq(X, Y, rcond=None)
    r = Y - X @ b
    return (r**2).sum(axis=0)


def code_ols_typeII(cond, spai, vp, Y):
    """Reading (a): the code's perform_rmANCOVA at every time point, vectorised. OLS of
    y ~ C(condition) * SPAI + (VP | 1) (patsy evaluates `(1|VP)` as a numeric regressor) with
    type II sums of squares; p-values (3, time) for condition, SPAI, condition x SPAI."""
    c = (np.asarray(cond) == "unfriendly").astype(float)
    s = np.asarray(spai, float)
    v = (np.asarray(vp).astype(int) | 1).astype(float)
    one = np.ones_like(c)
    T = Y.shape[1]
    P = np.full((3, T), np.nan)
    cols = {"c": c, "s": s, "v": v, "cs": c * s}

    def X(*names):
        return np.column_stack([one] + [cols[n] for n in names])

    def run(rows, Ysub):
        full = X("c", "s", "v", "cs")
        n, k = full[rows].shape
        rss_full = _rss(full[rows], Ysub)
        dfe = n - k
        mains = X("c", "s", "v")[rows]
        rss_main = _rss(mains, Ysub)
        out = []
        for drop in ("c", "s"):
            keep = [x for x in ("c", "s", "v") if x != drop]
            ss = _rss(X(*keep)[rows], Ysub) - rss_main
            out.append(ss / (rss_full / dfe))
        out.append((rss_main - rss_full) / (rss_full / dfe))
        return stats.f.sf(np.vstack(out), 1, dfe)

    ok = ~np.isnan(Y)
    full_cols = ok.all(axis=0)
    if full_cols.any():
        P[:, full_cols] = run(np.ones(len(c), bool), Y[:, full_cols])
    for t in np.where(~full_cols)[0]:
        P[:, t] = run(ok[:, t], Y[ok[:, t], t:t + 1])[:, 0]
    return P


def lmm_timepoint_p(obs, Y):
    """Per time point random-intercept LMM y ~ condition * SPAI + (1 | VP), every observation
    present at that point (participants with one interaction included). p-values (3, time)."""
    T = Y.shape[1]
    P = np.full((3, T), np.nan)
    for t in range(T):
        m = ~np.isnan(Y[:, t])
        d = obs[m].assign(y=Y[m, t])
        _, tab, _ = lmm(d, "y", {"condition": ["friendly", "unfriendly"]})
        P[:, t] = tab.loc[["condition", "SPAI", "condition:SPAI"], "p"].to_numpy()
    return P


EFFECTS = ["condition", "SPAI", "condition:SPAI"]


def cluster_test(obs, Y, rng, method="rm", nperm=1000):
    """Cluster-based permutation test (see the module docstring). method: "rm" (reading (b),
    repeated-measures ANCOVA on complete pairs), "ols" (reading (a), the code's OLS), or "lmm"
    (per-time-point LMM). Returns a table of observed clusters with the criterion's decision
    (`significant`) and the code's permutation p-values, the observed p-values per time point,
    and the null distributions of the longest cluster."""
    vps, Yf, Yu, s = _pairs(obs, Y)

    def pvals(cond_labels, spai_vals):
        if method == "rm":
            # swap within participant where cond_labels says so
            sw = cond_labels
            A = np.where(sw[:, None], Yu, Yf)
            B = np.where(sw[:, None], Yf, Yu)
            return rm_ancova_p(A, B, spai_vals)[0]
        o = obs.copy()
        swap = dict(zip(vps, cond_labels))
        smap = dict(zip(vps, spai_vals))
        flip = o["VP"].map(swap).to_numpy(bool)
        o["condition"] = np.where(flip, np.where(o["condition"] == "friendly", "unfriendly", "friendly"), o["condition"])
        o["SPAI"] = o["VP"].map(smap).to_numpy(float)
        if method == "ols":
            return code_ols_typeII(o["condition"], o["SPAI"], o["VP"], Y)
        return lmm_timepoint_p(o, Y)

    n = len(vps)
    P_obs = pvals(np.zeros(n, bool), s)
    # participants with one interaction keep their label, as in the code's within-participant
    # np.random.permutation of a single row
    both = ~(np.isnan(Yf).all(axis=1) | np.isnan(Yu).all(axis=1))
    null = {e: [] for e in EFFECTS}
    for _ in range(nperm):
        flip = (rng.random(n) < 0.5) & both
        Pp = pvals(flip, rng.permutation(s))
        for i, e in enumerate(EFFECTS):
            cl = clusters(np.nan_to_num(Pp[i], nan=1.0))
            null[e].append(max([c[2] for c in cl], default=0))
    rows = []
    for i, e in enumerate(EFFECTS):
        nd = np.asarray(null[e])
        for (a, b, length) in clusters(np.nan_to_num(P_obs[i], nan=1.0)):
            p = 1 - stats.percentileofscore(nd, length) / 100
            crit = float(np.quantile(nd, 0.95))
            rows.append({"effect": e, "start_s": a / 10, "end_s": b / 10, "length": length,
                         "critical_95": crit, "significant": bool(length > crit), "p_cluster": p})
    table = pd.DataFrame(rows, columns=["effect", "start_s", "end_s", "length", "critical_95", "significant",
                                        "p_cluster"])
    return table, P_obs, {e: np.asarray(v) for e, v in null.items()}, n, int(both.sum())


def scr_present(sig, amplitude_min=0.02):
    """The code's skin conductance response check for one interaction (plot_physio_acq): some
    local minimum followed by its nearest later local maximum with rise time between 0.1 and
    10 s (10 Hz samples) and amplitude of at least 0.02 microsiemens (Methods, Physiology)."""
    from scipy import signal
    sig = np.asarray(sig, float)
    mx = signal.argrelextrema(sig, np.greater)[0]
    mn = signal.argrelextrema(sig, np.less)[0]
    for o in mn:
        later = mx[mx > o]
        if len(later):
            pk = later[np.argmin(np.abs(later - o))]
            rise = (pk - o) / 10
            if 0.1 < rise < 10 and sig[pk] - sig[o] >= amplitude_min:
                return True
    return False


def show(tab, name=""):
    """Print an F table with the paper's rounding."""
    t = tab.copy()
    t["F"] = t["F"].round(2)
    t["DenDF"] = t["DenDF"].round(2)
    t["p"] = t["p"].round(3)
    print(name)
    print(t.to_string())


def within(value, expected, tol):
    return abs(value - expected) <= tol + 1e-12


def judge_f(tab, term, expected, tol, direction_ok):
    """The claims file's rule: reproduced when the term has p < .05 in the stated direction and
    F within tolerance; partially when p < .05 in that direction and F outside it."""
    F, p = tab.loc[term, "F"], tab.loc[term, "p"]
    if p < 0.05 and direction_ok:
        return "reproduced" if within(F, expected, tol) else "partially_reproduced"
    return "not_reproduced"
