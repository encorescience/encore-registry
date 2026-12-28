"""Loading and measures for PhysioNet project maternal-visceral-adipose, version 1.0.0.

Rocha, Bernardi, Matos, Kretzer, Schoffel, Goldani & Magalhaes (2020), PLoS ONE 15(5):e0232155,
doi:10.1371/journal.pone.0232155. The paper's data statement cites doi:10.13026/p729-7p53, which
is version 1.0.0 of the project, the only published version.

The project holds one table, visceral_fat.csv (one row per woman), described by legend.txt. Both
are read whole from https://physionet.org/files/maternal-visceral-adipose/1.0.0/ into memory and
checked against the SHA-256 of the version's SHA256SUMS.txt. Nothing is written to disk.

Where the parameters come from (the claims file, claims/rocha-2020.yaml, names its method details
M1 to M6 and its open details O1 to O7):

- BMI groups: < 25.0, 25.0 to < 30.0 and >= 30 kg/m2 (Table 1 column heads; claims M2). Obese is
  BMI >= 30 under reading (a) of O1 and BMI > 30.0 under reading (b); `obese(..., reading)`.
- VAT positive: VAT >= threshold under reading (a) of O2, VAT > threshold under (b).
- Odds ratios: binary logistic regression with a Wald 95% interval for Exp(B), as SPSS reports it
  (Methods 2.3; claims M5, a standard choice). Covariates enter as given; maternal age in years.
- Sensitivity, specificity, PPV, NPV and accuracy from the 2 by 2 table (Table 2 legend; M6).
- ROC: cut-offs are midpoints between adjacent distinct VAT values (SPSS's ROC coordinates; O5),
  positive when VAT >= cut-off. The optimum is the largest Youden index (O5 a) or the point
  closest to (0, 1) (O5 b).
- Dunn's test for pairwise comparisons after Kruskal-Wallis, with tie correction and Bonferroni
  adjustment, as SPSS's pairwise comparisons (O4 reading a for past pregnancies).
- Missing values: each analysis uses the women with the variables it needs (O6).
- Gestational ages are stored as "weeks,days" (legend.txt, item 8); they are converted to weeks as
  weeks + days / 7. Days run from 0 to 6 in the file, which supports this reading.

No step draws random numbers, so no seed is used.
"""

import hashlib
import io
import urllib.request

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

SLUG = "maternal-visceral-adipose"
VERSION = "1.0.0"
DOI = "10.13026/p729-7p53"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"

# From the version's SHA256SUMS.txt, as copied into targets/physionet.json.
SHA256 = {
    "legend.txt": "32613b83134505a916573ff7e74cb3a4f66dd676d2ab19ab49873a2cdaac5b83",
    "visceral_fat.csv": "2ffeff87063bb8bf4c46c7d1c16cf670d183e3873979cc38db3a9a8e958055c0",
}

# Short names for the 15 columns of visceral_fat.csv, in file order (legend.txt items 1 to 15).
COLUMNS = {
    "number": "id",
    "age (years)": "age",
    "ethnicity": "nonwhite",
    "diabetes mellitus": "previous_dm",
    "mean diastolic bp (mmhg)": "dbp",
    "mean systolic bp (mmhg)": "sbp",
    "central armellini fat (mm)": "vat",
    "current gestational age": "ga_inclusion_raw",
    "pregnancies (number)": "pregnancies",
    "first fasting glucose (mg/dl)": "glucose",
    "bmi pregestational (kg/m)": "bmi",
    "gestational age at birth": "ga_birth_raw",
    "type of delivery": "csection",
    "child birth weight (g)": "birth_weight",
    "gestational dm": "gdm",
}

GROUPS = ["<25.0", "25.0-30.0", ">=30"]


def read_bytes(path):
    """Read one file of the pinned version whole and check its SHA-256."""
    with urllib.request.urlopen(BASE + path) as response:
        data = response.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != SHA256[path]:
        raise ValueError(f"{path}: SHA-256 {digest} does not match {SHA256[path]}")
    return data


def weeks(text):
    """'15,4' (weeks, days) to 15 + 4/7 weeks."""
    w, d = str(text).split(",")
    return int(w) + int(d) / 7


def load():
    """The table with short column names and gestational ages in weeks; the raw table too."""
    raw = pd.read_csv(io.BytesIO(read_bytes("visceral_fat.csv")))
    df = raw.rename(columns=COLUMNS)
    df["ga_inclusion"] = df.ga_inclusion_raw.map(weeks)
    df["ga_birth"] = df.ga_birth_raw.map(weeks)
    df["ga_inclusion_days"] = df.ga_inclusion_raw.str.split(",").str[1].astype(int)
    df["ga_birth_days"] = df.ga_birth_raw.str.split(",").str[1].astype(int)
    return df, raw


def legend():
    return read_bytes("legend.txt").decode("utf-8")


def bmi_group(bmi, reading="a"):
    """Table 1 groups. A BMI of 25.0 is in the middle group (Table 1). Reading (a) of O1 puts
    30.0 in the obese group, reading (b) in the middle group."""
    upper = (bmi >= 30) if reading == "a" else (bmi > 30)
    group = np.where(bmi < 25, GROUPS[0], np.where(upper, GROUPS[2], GROUPS[1]))
    group = pd.Series(group, index=bmi.index, dtype=object)
    group[bmi.isna()] = np.nan
    return pd.Categorical(group, categories=GROUPS, ordered=True)


def obese(bmi, reading="a"):
    """1.0 obese, 0.0 not, NaN when BMI is missing (O1)."""
    flag = (bmi >= 30) if reading == "a" else (bmi > 30)
    return flag.astype(float).where(bmi.notna())


def vat_positive(vat, threshold, reading="a"):
    """1 when VAT is at or above (O2 a) or above (O2 b) the threshold."""
    return ((vat >= threshold) if reading == "a" else (vat > threshold)).astype(int)


def logit_or(df, exposure, covariates=(), outcome="gdm"):
    """Odds ratio of the exposure with its Wald 95% CI, from binary logistic regression.

    Rows missing any variable of the model are dropped (O6). `covariates` are column names;
    a categorical covariate is entered as dummies with the first level as reference."""
    cols = [exposure, *covariates, outcome]
    data = df[cols].dropna()
    X = data[[exposure]].astype(float)
    for c in covariates:
        if isinstance(data[c].dtype, pd.CategoricalDtype) or data[c].dtype == object:
            X = X.join(pd.get_dummies(data[c].astype(str), prefix=c, drop_first=True, dtype=float))
        else:
            X[c] = data[c].astype(float)
    X = sm.add_constant(X)
    fit = sm.Logit(data[outcome].astype(float), X).fit(disp=0)
    low, high = np.exp(fit.conf_int().loc[exposure])
    return {"OR": float(np.exp(fit.params[exposure])), "low": float(low), "high": float(high),
            "p": float(fit.pvalues[exposure]), "n": int(len(data)), "converged": bool(fit.mle_retvals["converged"])}


def performance(positive, outcome):
    """2 by 2 counts and sensitivity, specificity, PPV, NPV and accuracy in percent (M6)."""
    positive = np.asarray(positive).astype(bool)
    outcome = np.asarray(outcome).astype(bool)
    tp = int((positive & outcome).sum())
    fp = int((positive & ~outcome).sum())
    fn = int((~positive & outcome).sum())
    tn = int((~positive & ~outcome).sum())
    return {"TP": tp, "FP": fp, "FN": fn, "TN": tn,
            "sens": 100 * tp / (tp + fn), "spec": 100 * tn / (tn + fp),
            "PPV": 100 * tp / (tp + fp), "NPV": 100 * tn / (tn + fn),
            "acc": 100 * (tp + tn) / len(positive)}


def roc_table(score, outcome):
    """Sensitivity and specificity at every midpoint cut-off (positive when score >= cut-off)."""
    score = np.asarray(score, float)
    outcome = np.asarray(outcome).astype(bool)
    values = np.unique(score)
    cuts = np.concatenate([[values[0] - 1], (values[:-1] + values[1:]) / 2, [values[-1] + 1]])
    rows = []
    for c in cuts:
        pos = score >= c
        sens = (pos & outcome).sum() / outcome.sum()
        spec = (~pos & ~outcome).sum() / (~outcome).sum()
        rows.append({"cutoff": c, "sens": sens, "spec": spec})
    table = pd.DataFrame(rows)
    table["youden"] = table.sens + table.spec - 1
    table["distance"] = np.hypot(1 - table.spec, 1 - table.sens)
    return table


def auc(score, outcome):
    """Area under the ROC curve (Mann-Whitney U over the product of the group sizes)."""
    score = np.asarray(score, float)
    outcome = np.asarray(outcome).astype(bool)
    u = stats.mannwhitneyu(score[outcome], score[~outcome]).statistic
    return float(u / (outcome.sum() * (~outcome).sum()))


def dunn(values, groups):
    """Dunn's test with tie correction, Bonferroni-adjusted two-sided p for each pair."""
    data = pd.DataFrame({"v": values, "g": groups}).dropna()
    data["r"] = stats.rankdata(data.v)
    n = len(data)
    _, counts = np.unique(data.v, return_counts=True)
    tie = (counts ** 3 - counts).sum() / (12 * (n - 1))
    levels = [g for g in GROUPS if g in set(data.g)]
    mean_rank = data.groupby("g", observed=True).r.mean()
    size = data.groupby("g", observed=True).r.size()
    out = {}
    pairs = [(a, b) for i, a in enumerate(levels) for b in levels[i + 1:]]
    for a, b in pairs:
        se = np.sqrt((n * (n + 1) / 12 - tie) * (1 / size[a] + 1 / size[b]))
        z = (mean_rank[a] - mean_rank[b]) / se
        out[(a, b)] = float(min(1.0, 2 * stats.norm.sf(abs(z)) * len(pairs)))
    return out


def pairwise(values, groups, test):
    """Bonferroni-adjusted pairwise p: Student's t ('t') or Mann-Whitney ('mw')."""
    data = pd.DataFrame({"v": values, "g": groups}).dropna()
    levels = [g for g in GROUPS if g in set(data.g)]
    pairs = [(a, b) for i, a in enumerate(levels) for b in levels[i + 1:]]
    out = {}
    for a, b in pairs:
        x, y = data.v[data.g == a], data.v[data.g == b]
        p = stats.ttest_ind(x, y).pvalue if test == "t" else stats.mannwhitneyu(x, y).pvalue
        out[(a, b)] = float(min(1.0, p * len(pairs)))
    return out


def tukey(values, groups):
    """Tukey HSD adjusted p for each pair."""
    data = pd.DataFrame({"v": values, "g": groups}).dropna()
    levels = [g for g in GROUPS if g in set(data.g)]
    res = stats.tukey_hsd(*[data.v[data.g == g].to_numpy() for g in levels])
    return {(levels[i], levels[j]): float(res.pvalue[i, j])
            for i in range(len(levels)) for j in range(i + 1, len(levels))}


def anova(values, groups):
    data = pd.DataFrame({"v": values, "g": groups}).dropna()
    return float(stats.f_oneway(*[data.v[data.g == g] for g in GROUPS if g in set(data.g)]).pvalue)


def kruskal(values, groups):
    data = pd.DataFrame({"v": values, "g": groups}).dropna()
    return float(stats.kruskal(*[data.v[data.g == g] for g in GROUPS if g in set(data.g)]).pvalue)


def chi2(binary, groups):
    """Pearson's chi-square without continuity correction, as SPSS's Pearson row."""
    data = pd.DataFrame({"v": binary, "g": groups}).dropna()
    table = pd.crosstab(data.g, data.v)
    res = stats.chi2_contingency(table, correction=False)
    return float(res.pvalue), table


def percentile_spss(x, q):
    """SPSS's default (weighted average at (n + 1)p), numpy's 'weibull' method (O7)."""
    return float(np.percentile(np.asarray(x, float), q, method="weibull"))
