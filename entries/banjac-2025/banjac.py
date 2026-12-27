"""Loading and tests for Banjac et al. (2025), Scientific Reports, doi:10.1038/s41598-025-27298-x.

Data: ZENODO:24302716 (calls, locomotion, sucrose). The place preference (CPP) tables, and the FM
counts with the name of each annotation file, are read from the OSF project the paper's Data
availability section links (osf.io/ekxm2). Files are streamed into memory and checked against the
hashes the archives publish.

Where the methods come from:
- the log transform of the counts, the ANOVAs, the Welch and paired t-tests and the logistic
  regressions: Methods, "Statistical analyses", as set out in claims/banjac-2025.yaml;
- the two readings of the log transform (LOGS) and of the Bonferroni family: header of the claims
  file, LOG and FAMILY;
- the interaction in the logistic models: Tables 1 and 2;
- time in a compartment is the cumulative duration of the centre point in the zone: the deposited
  EthoVision columns, the only measure of time they hold.
Nothing here draws random numbers.
"""
import hashlib
import io

import fsspec
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats

RECORD = "24302716"
ZENODO_MD5 = {
    "USVs_FINAL.xlsx": "61b1dc596aeeb18070b3ba2bdbe5658d",
    "USVs_2024_LOCOMOTION_FINAL_last10min.xlsx": "298c261eedeadf15fad41f1e4209d70b",
    "SPT_rez_FINAL.xlsx": "d751a9022a1d1ab28ec59a1199be8635",
}
# OSF file name: (file id, size in bytes, SHA-256), all at version 1
OSF_FILES = {
    "CPP_TEST_5min.xlsx": ("68f79632f7117bba164970b0", 18911,
                           "eb4f91746dfca1396eba7ac7c53b6081a1b734798e741dd28dbdbd3ea6d8c254"),
    "CPP_TEST_15min (1).xlsx": ("68f7963437912d6269c406a7", 18569,
                                "71bf0fc51ed4e866b530472d1380b49f5c57704e01f5f7ba65eea9a69abfd49a"),
    "CPP_TEST_30min.xlsx": ("68aec2c897f12eeca1bcf5f4", 24231,
                            "2bc81e9303bc44f2dd04bbebdd3867b0b4f2fcdaeb6979b454fc049fdc47ad49"),
    "USVs_FINAL.xlsx": ("68aec2fcb1f58f0afdaffc79", 11507,
                        "54eb5ba4622bb5c4f05cf5e7d91fad4bed771bcda08ad951f62fea91c9b1f607"),
    "USVs_FM_calls_FINAL.xlsx": ("68f7952694f4f07fc219feac", 16379,
                                 "ae23295955ea0eb0f4cd831b77e1206481d336a0bcbf95efe17a91dcc1fa4d85"),
}
LINES = ["W", "WKY"]
TREATMENTS = ["SAL", "MORPH", "AMPH"]
PAIRS = [("AMPH", "SAL"), ("MORPH", "SAL"), ("AMPH", "MORPH")]
TYPES = ["trill", "FM", "flat"]
COUNTS = ["USV", "trill", "FM", "flat", "other"]


def ln_plus_one(n):
    """LOG reading (a): ln(N + 1)."""
    return np.log1p(n)


def ln_zero_kept(n):
    """LOG reading (b): ln(N), with a zero count set to 0. The one the claims file adopts."""
    n = np.asarray(n, float)
    out = np.log(np.where(n > 0, n, 1.0))
    return np.where(np.isnan(n), np.nan, out)


LOGS = {"a": ln_plus_one, "b": ln_zero_kept}


# ---------------------------------------------------------------- loading

def read_zenodo(name):
    url = f"https://zenodo.org/api/records/{RECORD}/files/{name}/content"
    with fsspec.open(url, block_size=2**20) as f:
        raw = f.read()
    if hashlib.md5(raw).hexdigest() != ZENODO_MD5[name]:
        raise ValueError(f"MD5 of {name} differs from the record's")
    return pd.read_excel(io.BytesIO(raw))


def read_osf(name):
    file_id, size, sha256 = OSF_FILES[name]
    url = f"https://osf.io/download/{file_id}/?version=1"
    with fsspec.filesystem("http").open(url, block_size=2**20, size=size) as f:
        raw = f.read()
    if hashlib.sha256(raw).hexdigest() != sha256:
        raise ValueError(f"SHA-256 of {name} differs from OSF's")
    return pd.read_excel(io.BytesIO(raw))


def _line(s):
    return s.map({"Wistar": "W", "Wistar Kyoto": "WKY", "W": "W", "WKY": "WKY"})


def _treatment(s):
    # "Amphetamineetamine" and "Morphineine" occur in the deposited table; the first letter decides
    return s.str[0].map({"A": "AMPH", "M": "MORPH", "S": "SAL"})


def _rat(line, animal):
    return line + animal.astype(int).astype(str)


def load_calls():
    """Call counts, one row per rat and occasion (basal, anticipation, first, fourth)."""
    d = read_zenodo("USVs_FINAL.xlsx")
    out = pd.DataFrame({"line": _line(d.line), "treatment": _treatment(d.treatment)})
    out["rat"] = _rat(out.line, d.animal_ID)
    out["occasion"] = d.Reward.replace({"anticipationicipation": "anticipation"})
    return pd.concat([out, d[COUNTS]], axis=1)


def load_locomotion():
    """Distance (cm) and velocity (cm/s), one row per rat and occasion."""
    d = read_zenodo("USVs_2024_LOCOMOTION_FINAL_last10min.xlsx")
    out = pd.DataFrame({"line": _line(d.line), "treatment": _treatment(d.treatment)})
    out["rat"] = _rat(out.line, d.animal_ID)
    out["occasion"] = d.reward
    out["distance"] = d.Distance_moved
    out["velocity"] = d.Velocity
    return out


def load_sucrose():
    """Sucrose preference tests, one row per rat; the deposited columns with tidy labels."""
    d = read_zenodo("SPT_rez_FINAL.xlsx")
    d["line"], d["treatment"] = _line(d.line), _treatment(d.treatment)
    d["rat"] = _rat(d.line, d.animal_ID)
    return d


def load_fm_by_file():
    """OSF: FM count of each session, with the name of the annotation file it came from."""
    d = read_osf("USVs_FM_calls_FINAL.xlsx")
    out = pd.DataFrame({"rat": _rat(d.line, d.animal_id), "csv_file": d.csv_file,
                        "FM_osf": d.count_other_long})
    out["occasion"] = d.reward.map({"BL": "basal", "R1": "first", "R4": "fourth"})
    return out


def load_cpp(minutes):
    """OSF: time (s) in the drug-paired and the SAL-paired side compartment, one row per rat."""
    name = {5: "CPP_TEST_5min.xlsx", 15: "CPP_TEST_15min (1).xlsx", 30: "CPP_TEST_30min.xlsx"}[minutes]
    d = read_osf(name)
    d = d[d.zone.isin(["In L", "In R"])].copy()
    side = d.zone.str[-1]
    if minutes == 30:
        d["seconds"] = d.cumulative_duration
    else:
        d["seconds"] = np.where(side == "L", d["In zone L / Center-point Cumulative Duration s"],
                                d["In zone R / Center-point Cumulative Duration s"])
    d["paired"] = np.where(side == d.drug_paired_chamber, "drug", "saline")
    d["rat"] = _rat(d.line, d.animal_ID)
    wide = d.pivot(index=["rat", "line", "treatment", "drug_paired_chamber", "drug_with"],
                   columns="paired", values="seconds").reset_index()
    wide.columns.name = None
    return wide


# ---------------------------------------------------------------- tests

def fmt_p(p):
    return f"{p:.2e}" if p < 0.001 else f"{p:.4f}"


def between_anova(d, y, factors=("line", "treatment"), typ=2, contrast="Sum"):
    """Two-way between-subjects ANOVA; rows are taken as independent observations.

    omega_sq is the partial omega squared, df1 (F - 1) / (df1 (F - 1) + N).
    """
    a, b = (f"C({f}, {contrast})" for f in factors)
    fit = smf.ols(f"y ~ {a} * {b}", d.assign(y=d[y])).fit()
    t = sm.stats.anova_lm(fit, typ=typ)
    rows = {}
    for name, key in ((factors[0], a), (factors[1], b), ("interaction", f"{a}:{b}")):
        f, df1 = t.loc[key, "F"], t.loc[key, "df"]
        rows[name] = dict(F=f, df1=int(df1), df2=int(fit.df_resid), p=t.loc[key, "PR(>F)"],
                          omega_sq=max(0, df1 * (f - 1) / (df1 * (f - 1) + len(d))))
    return pd.DataFrame(rows).T


def within_interaction(wide, group):
    """Interaction of a repeated factor (columns of `wide`) with a between factor (`group`).

    Orthonormal contrasts of the repeated factor; the uncorrected F is the usual split-plot F, and
    p_gg uses the Greenhouse-Geisser epsilon of the pooled covariance of the contrasts.
    """
    x, group = np.asarray(wide, float), np.asarray(group)
    k, n, levels = x.shape[1], len(x), np.unique(group)
    basis = np.linalg.qr(np.column_stack([np.ones(k), np.eye(k)[:, : k - 1]]))[0][:, 1:]
    z = x @ basis
    resid = z - np.stack([z[group == g].mean(0) for g in group])
    ss_err = (resid**2).sum()
    ss_int = ((z - z.mean(0)) ** 2).sum() - ss_err
    df1, df2 = (k - 1) * (len(levels) - 1), (k - 1) * (n - len(levels))
    f = (ss_int / df1) / (ss_err / df2)
    s = resid.T @ resid
    eps = np.trace(s) ** 2 / ((k - 1) * np.trace(s @ s))
    return dict(F=f, df1=df1, df2=df2, p=stats.f.sf(f, df1, df2), gg_epsilon=eps,
                p_gg=stats.f.sf(f, df1 * eps, df2 * eps))


def welch(x, y, m=1):
    """Welch's two-tailed t-test, x against y; p_bonf is corrected for m comparisons."""
    r = stats.ttest_ind(x, y, equal_var=False)
    return dict(n1=len(x), n2=len(y), mean1=np.mean(x), mean2=np.mean(y), t=r.statistic, df=r.df,
                p=r.pvalue, p_bonf=min(1, m * r.pvalue))


def paired(x, y, m=1):
    """Paired two-tailed t-test, x against y (same rats in the same order)."""
    r = stats.ttest_rel(x, y)
    return dict(n1=len(x), n2=len(y), mean1=np.mean(x), mean2=np.mean(y), t=r.statistic, df=r.df,
                p=r.pvalue, p_bonf=min(1, m * r.pvalue))


def first_fourth(d, y, line, treatment=None):
    """Wide table, rats by first and fourth administration, for one line."""
    s = d[(d.line == line) & d.occasion.isin(["first", "fourth"])]
    if treatment:
        s = s[s.treatment == treatment]
    return s.pivot(index=["rat", "treatment"], columns="occasion", values=y).reset_index("treatment")


def emission_model(d, call, terms="line * treatment"):
    """Logistic regression of emitting at least one call of a type (references W and SAL).

    Returns the coefficient table (odds ratio, Wald p) and the fit summary (AIC, McFadden R2 and
    likelihood-ratio tests). A group in which every rat or no rat calls gives a coefficient that
    runs off to infinity; its odds ratio is then only a large or small number.
    """
    d = d.assign(emitted=(d[call] > 0).astype(int))
    terms = terms.replace("line", "C(line, Treatment('W'))").replace(
        "treatment", "C(treatment, Treatment('SAL'))")

    def fit(rhs):
        return smf.glm(f"emitted ~ {rhs}", d, family=sm.families.Binomial()).fit()

    full, null = fit(terms), fit("1")
    names = [n.replace("C(line, Treatment('W'))[T.", "").replace(
        "C(treatment, Treatment('SAL'))[T.", "").replace("]", "") for n in full.params.index]
    table = pd.DataFrame({"odds_ratio": np.exp(full.params.values), "p": full.pvalues.values}, index=names)
    info = dict(n=len(d), AIC=full.aic, McFadden=1 - full.llf / null.llf)
    parts = [p.strip() for p in terms.split("*")] if "*" in terms else [p.strip() for p in terms.split("+")]
    if len(parts) == 2:
        additive = fit(" + ".join(parts))
        for label, other in (("line", parts[1]), ("treatment", parts[0])):
            reduced = fit(other)
            info[f"LR_p_{label}"] = stats.chi2.sf(2 * (additive.llf - reduced.llf),
                                                  additive.df_model - reduced.df_model)
        if "*" in terms:
            info["LR_p_interaction"] = stats.chi2.sf(2 * (full.llf - additive.llf),
                                                     full.df_model - additive.df_model)
    return table, info


def within(value, expected, tolerance):
    return abs(value - expected) <= tolerance


def compare(rows):
    """Table of measured against expected values: rows of (quantity, measured, expected, tolerance)."""
    t = pd.DataFrame(rows, columns=["quantity", "measured", "expected", "tolerance"])
    t["within"] = [within(m, e, tol) for m, e, tol in zip(t.measured, t.expected, t.tolerance)]
    return t
