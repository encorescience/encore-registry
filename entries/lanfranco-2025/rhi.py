"""Loading and statistics for the aggregated rubber hand illusion data of OSF:fm96c.

Lanfranco, Katyal, Hagerdal, Luan, Nos & Ehrsson (2025), PNAS 122,
doi:10.1073/pnas.2503629122.

The project holds one CSV per experiment and measure, one row per participant and one column
per condition: the participants' d', meta-d', rubber hand bias and metacognitive bias for
Experiment 1; d' and meta-d' per touch level and asynchrony for Experiment 2; mean decision
response times and v-ratios per asynchrony for Experiment 3; d' and PAS rating counts per
asynchrony for one control experiment. There are no trial-level data and no participant
identifiers. Files are read into memory from OSF Storage at the version the registry's target
list gives, with the size given to fsspec (docs/archives/osf.md), and their SHA-256 is checked.

Where the parameters come from:

- The analyses use the deposited per-participant indices as they are. How they were computed
  from trials (edge correction, the 1/sqrt 2 of the 2AFC formula, padding of the meta-d' fit)
  cannot be repeated without trial data.
- Greenhouse-Geisser correction when Mauchly's test is significant (alpha 0.05): SI Methods,
  Statistical analyses ("In instances where Mauchly's test indicated a violation of
  sphericity, adjustments to degrees of freedom were made using Greenhouse-Geisser correction").
- One-sided one-sample t-tests against 0: SI Methods, Statistical analyses.
- Bayesian t-tests with a Cauchy prior of width 0.707, one-sided for BF+0: SI Methods,
  Statistical analyses, and the legends of Fig. 2A and 2D ("Bayesian one-sample t tests
  against zero (one-tailed)"). `bf_ttest` computes the JZS Bayes factor of Rouder et al. (2009)
  by numerical integration over the effect size, the method JASP uses.
- Bayesian repeated-measures ANOVA with r scales 0.5 (fixed) and 1 (random participant): SI
  Methods, Statistical analyses. `bf_rm_anova` computes the Bayes factor of Rouder et al. (2012)
  for the condition effect, the model with condition and participant against the model with
  participant only, as JASP and the R package BayesFactor do. It integrates over the two g
  parameters on a grid, so it has no random draws (BayesFactor uses importance sampling, whose
  result varies by a few percent between runs).
- Tukey HSD for a within-participant factor uses the error term of the repeated-measures
  ANOVA (a standard choice; the paper names Tukey HSD for Experiment 3 and, in the main-text
  Methods, for ANOVAs on the number of touches, without saying how its error term is formed).
"""

from __future__ import annotations

import hashlib
import io

import fsspec
import numpy as np
import pandas as pd
import pingouin as pg
from scipy import integrate, special, stats

OSF_PROJECT = "fm96c"
# published_version of the registry's target list: the project's date_modified when it was read.
OSF_VERSION = "2025-11-20T00:22:42.583151"

# path: (download address, version, size in bytes, sha256), from targets/osf.json.
FILES = {
    "Experiment 1/metacognitive_bias.csv": (
        "https://osf.io/download/691e583a4a2acc702a770250/", 1, 2040,
        "3fd024fae8568776f1ac0ca8bb41a20b79d08981588ee8d61208d68c98b52d0b"),
    "Experiment 1/body_ownership_sensitivity.csv": (
        "https://osf.io/download/yf64n/", 1, 1016,
        "be4663af62ef90afc2134d86c3cf6a39f92ce444b413529af7efd447db9ce840"),
    "Experiment 1/perceptual_awareness_sensitivity.csv": (
        "https://osf.io/download/bdcse/", 1, 1034,
        "c6bdd95b6b85a0e26279ed2983ed29bb2130b32c6dffcca7db024e679f17a15a"),
    "Experiment 1/rubber_hand_bias.csv": (
        "https://osf.io/download/fp783/", 1, 1949,
        "bd27672dcc707a77d5c6dc17d3e45aa9808dc93467a2d0bb80c09b859a1480c7"),
    "Experiment 2/body_ownership_sensitivity.csv": (
        "https://osf.io/download/73k6b/", 1, 3413,
        "e166ff68997c6bf6c3ae2b495fb25d84e56ce0cb925c6a5f8b6cc9d0fea78764"),
    "Experiment 2/perceptual_awareness_sensitivity.csv": (
        "https://osf.io/download/afmxk/", 1, 3503,
        "e207ba9bdee0628681e792a20bf4dd139dd8d332c9380076b6f5aa06016ec260"),
    "Experiment 3/2AFC_meanRT.csv": (
        "https://osf.io/download/m5qbg/", 1, 1699,
        "4ee838cc4727690306cb90b023a1c0c1d56767ac9f06c2cee6ef5c07c0ffedae"),
    "Experiment 3/vratio.csv": (
        "https://osf.io/download/9fzqh/", 1, 1004,
        "3b1ffc6aeedfb19d7be2e4243f065cdaa6fc1fa6be89db401d8ad6d2f3534fa9"),
    "Control Experiment/body_ownership_sensitivity.csv": (
        "https://osf.io/download/97bnu/", 1, 948,
        "f19ec3680b1c59bf69b5721ed0d880f4f6513eb56583da21e453cc35e297ec07"),
    "Control Experiment/PAS_ratings.csv": (
        "https://osf.io/download/n9zmj/", 1, 1437,
        "11f70691649e79af017c0d8fb7cde88ec23d8faa56a7ef346ab3c30ad6810ebe"),
    "Inclusion Test/Questionnaire.docx": (
        "https://osf.io/download/jhytu/", 1, 16605,
        "e3e3c3aec592688196140951de4b6a81d80d625e7d12f750ce3cdf74b22e8abd"),
    "Inclusion Test/Exclusion Criteria.docx": (
        "https://osf.io/download/swepq/", 1, 15255,
        "86f596aee926c205a5c1940887fbb4eb05ef79dbae08f5d2bf2901e4d236cd0c"),
}

EXP1_ASYNC = [18, 31, 52, 88, 150]   # ms, Methods, Experiment 1, Psychophysical task
EXP2_ASYNC = [18, 36, 72, 144]       # ms, the Experiment 2 column names
EXP2_TOUCHES = [3, 6, 9]             # Methods, Experiment 2


def read_bytes(path: str) -> bytes:
    """The file's bytes at the pinned version, checked against its SHA-256."""
    url, version, size, sha = FILES[path]
    fs = fsspec.filesystem("http")
    with fs.open(f"{url}?version={version}", block_size=2**20, size=size) as handle:
        data = handle.read()
    got = hashlib.sha256(data).hexdigest()
    if got != sha:
        raise ValueError(f"{path}: sha256 {got} differs from the target list's {sha}")
    return data


def read_csv(path: str) -> pd.DataFrame:
    """A CSV of the project, one row per participant (the files carry no identifier)."""
    df = pd.read_csv(io.BytesIO(read_bytes(path)), encoding="utf-8-sig")
    df.index.name = "participant"
    return df


def docx_text(path: str) -> str:
    """The paragraphs of a .docx file, as plain text."""
    import re
    import zipfile
    xml = zipfile.ZipFile(io.BytesIO(read_bytes(path))).read("word/document.xml").decode()
    return re.sub(r"<[^>]+>", "", xml.replace("</w:p>", "\n"))


def long_1way(wide: pd.DataFrame, levels) -> pd.DataFrame:
    """Long table (participant, level, value) of a one-factor wide table."""
    df = wide.copy()
    df.columns = list(levels)
    return df.reset_index().melt(id_vars="participant", var_name="level", value_name="value")


def exp2_long(wide: pd.DataFrame) -> pd.DataFrame:
    """Long table (participant, touches, asynchrony, value) of an Experiment 2 file.

    Columns are named T<touches>_A<ms>_d (d') or T<touches>_Async<ms> (meta-d')."""
    long = wide.reset_index().melt(id_vars="participant", var_name="column", value_name="value")
    long["touches"] = long.column.str.extract(r"T(\d+)_")[0].astype(int)
    long["asynchrony"] = long.column.str.extract(r"_A(?:sync)?(\d+)")[0].astype(int)
    return long.drop(columns="column")


def rm_anova_1way(wide: pd.DataFrame) -> dict:
    """One-way repeated-measures ANOVA over the columns of a wide table.

    Returns F, the uncorrected and Greenhouse-Geisser degrees of freedom and p-values, the
    partial eta squared, the GG epsilon and Mauchly's test; `p` and `df` are those the paper's
    rule gives (GG when Mauchly's p < 0.05)."""
    long = long_1way(wide, range(wide.shape[1]))
    a = pg.rm_anova(long, dv="value", within="level", subject="participant", detailed=True,
                    correction=True, effsize="np2")
    k, n = wide.shape[1], wide.shape[0]
    F = float(a.loc[0, "F"])
    eps = float(a.loc[0, "eps"])
    if k > 2:
        sph = pg.sphericity(long, dv="value", within="level", subject="participant")
        mauchly_p = float(sph.pval)
    else:
        mauchly_p = 1.0
    df1, df2 = k - 1, (k - 1) * (n - 1)
    p_unc = float(a.loc[0, "p_unc"])
    p_gg = float(stats.f.sf(F, df1 * eps, df2 * eps))
    gg = mauchly_p < 0.05
    return {"F": F, "df1": df1, "df2": df2, "p_unc": p_unc, "eps": eps,
            "df1_gg": df1 * eps, "df2_gg": df2 * eps, "p_gg": p_gg, "mauchly_p": mauchly_p,
            "np2": float(a.loc[0, "np2"]), "gg_applied": gg,
            "p": p_gg if gg else p_unc,
            "df": (df1 * eps, df2 * eps) if gg else (df1, df2), "n": n}


def anova_between(wide: pd.DataFrame) -> dict:
    """One-way ANOVA with the columns as independent groups."""
    groups = [wide[c].dropna().to_numpy() for c in wide]
    F, p = stats.f_oneway(*groups)
    N = sum(len(g) for g in groups)
    k = len(groups)
    grand = np.concatenate(groups).mean()
    ss_b = sum(len(g) * (g.mean() - grand) ** 2 for g in groups)
    ss_w = sum(((g - g.mean()) ** 2).sum() for g in groups)
    return {"F": float(F), "df1": k - 1, "df2": N - k, "p": float(p),
            "eta2": float(ss_b / (ss_b + ss_w))}


def rm_anova_2way(long: pd.DataFrame, a: str, b: str) -> pd.DataFrame:
    """Two-way repeated-measures ANOVA, with partial eta squared, GG epsilon and Mauchly's
    test per effect; `p` follows the paper's rule (GG when Mauchly's p < 0.05)."""
    res = pg.rm_anova(long, dv="value", within=[a, b], subject="participant", detailed=True,
                      correction=True, effsize="np2")
    out = []
    for _, row in res.iterrows():
        eps = float(row["eps"])
        F, d1, d2 = float(row["F"]), float(row["ddof1"]), float(row["ddof2"])
        if row["Source"] in (a, b):
            sph = pg.sphericity(long, dv="value", within=row["Source"], subject="participant")
        else:
            sph = pg.sphericity(long, dv="value", within=[a, b], subject="participant")
        mp = float(sph.pval) if np.isfinite(sph.pval) else 1.0
        p_gg = float(stats.f.sf(F, d1 * eps, d2 * eps))
        gg = mp < 0.05
        out.append({"effect": row["Source"], "F": F, "df1": d1, "df2": d2,
                    "p_unc": float(row["p_unc"]), "eps": eps, "df1_gg": d1 * eps,
                    "df2_gg": d2 * eps, "p_gg": p_gg, "mauchly_p": mp, "gg_applied": gg,
                    "p": p_gg if gg else float(row["p_unc"]), "np2": float(row["np2"])})
    return pd.DataFrame(out)


def mixed_anova(long: pd.DataFrame, within: str, between: str) -> pd.DataFrame:
    """Mixed ANOVA (one within, one between factor) with partial eta squared."""
    return pg.mixed_anova(long, dv="value", within=within, between=between,
                          subject="participant", correction=True, effsize="np2")


def ttest_zero(x, alternative: str = "greater") -> dict:
    """One-sample t-test against 0, with Cohen's d (mean / SD)."""
    x = np.asarray(x, float)
    res = stats.ttest_1samp(x, 0.0, alternative=alternative)
    return {"t": float(res.statistic), "df": len(x) - 1, "p": float(res.pvalue),
            "d": float(x.mean() / x.std(ddof=1)), "mean": float(x.mean()), "n": len(x)}


def bf_ttest(t: float, n: int, r: float = 0.707, alternative: str = "greater") -> float:
    """JZS Bayes factor of a one-sample t-test (Rouder et al. 2009): H1 delta ~ Cauchy(0, r),
    restricted to delta > 0 for alternative 'greater' (BF+0), against delta = 0."""
    df = n - 1
    null = stats.t.pdf(t, df)

    def integrand(delta):
        return stats.nct.pdf(t, df, delta * np.sqrt(n)) * stats.cauchy.pdf(delta, scale=r)

    if alternative == "greater":
        val = integrate.quad(integrand, 0, np.inf, limit=200)[0] * 2
    elif alternative == "two-sided":
        val = (integrate.quad(integrand, 0, np.inf, limit=200)[0]
               + integrate.quad(integrand, -np.inf, 0, limit=200)[0])
    else:
        raise ValueError(alternative)
    return float(val / null)


def _log_ig_density(g, r):
    """Log density of g ~ inverse gamma(1/2, r^2 / 2), the JZS prior on g."""
    return np.log(r) - 0.5 * np.log(2 * np.pi) - 1.5 * np.log(g) - r ** 2 / (2 * g)


def bf_rm_anova(wide: pd.DataFrame, r_fixed: float = 0.5, r_random: float = 1.0,
                grid: int = 801) -> dict:
    """Bayes factor of the condition effect in a one-way repeated-measures design (Rouder et
    al. 2012; BayesFactor::anovaBF with whichRandom = participant, as JASP runs it).

    BF10 = B(condition + participant) / B(participant), each against the intercept-only model.
    For a complete balanced table the condition and participant spaces are orthogonal, and
    B(M) = integral of prod_j (1 + m_j g_j)^(-q_j / 2) (R / SST)^(-(N - 1) / 2) p(g) dg with
    R = SSE + sum_j SS_j / (1 + m_j g_j), m_j the observations per level and q_j the degrees of
    freedom of effect j. The integrals are taken on a grid of log g."""
    y = wide.to_numpy(float)
    n, k = y.shape
    N = n * k
    grand = y.mean()
    ss_t = ((y - grand) ** 2).sum()
    ss_c = n * ((y.mean(axis=0) - grand) ** 2).sum()
    ss_s = k * ((y.mean(axis=1) - grand) ** 2).sum()
    ss_e = ss_t - ss_c - ss_s
    u = np.linspace(-20, 20, grid)
    g = np.exp(u)
    du = u[1] - u[0]
    # log prior in u = log g (Jacobian g)
    lp_c = _log_ig_density(g, r_fixed) + u
    lp_s = _log_ig_density(g, r_random) + u
    expo = -(N - 1) / 2
    # participant-only model
    R_s = ss_e + ss_c + ss_s / (1 + k * g)
    l_s = -(n - 1) / 2 * np.log1p(k * g) + expo * np.log(R_s / ss_t) + lp_s
    log_b_s = special.logsumexp(l_s) + np.log(du)
    # condition + participant model
    gc, gs = g[:, None], g[None, :]
    R = ss_e + ss_c / (1 + n * gc) + ss_s / (1 + k * gs)
    l_cs = (-(k - 1) / 2 * np.log1p(n * gc) - (n - 1) / 2 * np.log1p(k * gs)
            + expo * np.log(R / ss_t) + lp_c[:, None] + lp_s[None, :])
    log_b_cs = special.logsumexp(l_cs) + 2 * np.log(du)
    bf10 = float(np.exp(log_b_cs - log_b_s))
    return {"BF10": bf10, "BF01": 1 / bf10, "n": n, "k": k}


def tukey_within(long: pd.DataFrame, factor: str, mse: float, df_err: float, n_per_mean: int):
    """Tukey HSD between the levels of a within-participant factor, from the ANOVA's error
    mean square for that factor (mse, df_err) and the number of observations behind each
    level mean (n_per_mean)."""
    means = long.groupby(factor).value.mean()
    levels = list(means.index)
    k = len(levels)
    se = np.sqrt(mse / n_per_mean)
    rows = []
    for i in range(k):
        for j in range(i + 1, k):
            diff = means[levels[j]] - means[levels[i]]
            q = abs(diff) / se
            rows.append({"A": levels[i], "B": levels[j], "B_minus_A": float(diff), "q": float(q),
                         "p_tukey": float(stats.studentized_range.sf(q, k, df_err))})
    return pd.DataFrame(rows)

