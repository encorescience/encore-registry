"""Loading and tests for PhysioNet inipdmsa version 1.0, the data of Novak, Pimentel Maldonado and
Novak (2019), PLoS ONE 14(4) e0214364, doi:10.1371/journal.pone.0214364.

The project holds two tables, one row per subject: PD-Table1.csv (group, demographics, vital signs,
glucose, the four meter walk, MoCA, BDI, Hoehn and Yahr, verbal fluency) and PD-Table2.csv (UPDRS
parts I to III and the bradykinesia score, baseline and post-treatment), with Data_Dictionary.csv.
They are read whole from https://physionet.org/files/inipdmsa/1.0/ into memory and each is checked
against the SHA-256 of the version's SHA256SUMS.txt. Nothing is written to disk.

PD-Table1.csv repeats column names (SBP, DBP and HR twice), and its columns fall in three blocks,
which the dictionary does not describe. `TABLE1_COLUMNS` names them by position:

- `pre1_*`, columns 15 to 22: SBP, DBP, HR, the walk, MoCA and glucose, after the first
  "Pre-Post" column (all "Pre").
- `pre2_*`, columns 23 to 38: SBP, DBP, HR, BMI, the walk with gait speed, Hoehn and Yahr (`HnH`),
  PGI-I, BDI, MoCA and the F, A, S words and FAS total.
- `post_*`, columns 40 to 52, after the second "Pre-Post" column (all "Post"): glucose, MoCA, the
  walk with gait speed, Hoehn and Yahr, PGI-I, BDI and verbal fluency. There are no post-treatment
  SBP, DBP, HR or weight.

Which pre-treatment block is the paper's baseline is not stated (an assumption, shown both ways in
the notebook). The paper's MSA case (Results, "Multiple system atrophy case #1": "MoCA 30 vs. 27")
matches `pre2_moca` (30) and not `pre1_moca` (27), and the paper's baseline SBP, DBP and HR means
(Table 2) match `pre2_*`, so `pre2_*` is the default baseline wherever both blocks hold a measure.

Missing values are written "mv", "MV", left empty, or -99 (PD-Table2.csv, subject 1); all are read
as missing.

Where the test parameters come from:

- Between-group test. The paper: "compared between the placebo and insulin groups at baseline and
  at the end of treatment using repeated measures MANOVA adjusted for age" (Methods, Statistical
  analysis). Which effect gives Table 2's single p is open; the claims file names three readings
  (M1 to M3, its opening comment), computed in `between_group_readings`. With two time points each
  is an exact F test of an ordinary least squares model with age as covariate: M1 the group effect
  on the subject's mean of baseline and post-treatment (the between-subjects test of a
  repeated-measures MANOVA), M2 the group effect on the change (the group by time test), M3 the
  group effect on the post-treatment value. Age is age at enrolment (claims file). As a check on
  these readings, `wilks_group` gives the multivariate test (Wilks' lambda) of the group effect on
  the pair (baseline, post-treatment) with age as covariate.
- Within-group test: paired t-test, two-sided (Methods, Statistical analysis; Table 2 footnote).
- Baseline demographics: Kolmogorov-Smirnov and chi-squared tests (Table 1 legend), variables
  assigned as the claims file reads them; exact and asymptotic Kolmogorov-Smirnov p, and Pearson
  and likelihood-ratio chi-squared with and without continuity correction, are all computed. The
  asymptotic p is given two ways: scipy's (`method="asymp"`, a finite-n distribution at the
  rounded effective n, which can return 0 for very small samples) and the Kolmogorov limiting
  distribution of sqrt(n1 n2 / (n1 + n2)) D.
- Cohen's d: the three standard deviations named in the claims file (fas-effect-size).
- Alpha 0.05 (Methods, Statistical analysis).

No random draws are made.
"""

from __future__ import annotations

import hashlib
import io

import fsspec
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.multivariate.manova import MANOVA

SLUG = "inipdmsa"
VERSION = "1.0"
DOI = "10.13026/bn1x-my19"
BASE_URL = f"https://physionet.org/files/{SLUG}/{VERSION}/"

# From https://physionet.org/files/inipdmsa/1.0/SHA256SUMS.txt (copied into the registry's target list).
SHA256 = {
    "Data_Dictionary.csv": "da3afc1144a96218b3c6f3888eee475f4e865284587c804d7d1a77d666fa2527",
    "PD-Table1.csv": "d10e71802d62f49cb4cc6fff6c8336376944d2b31ca97bc3bb5aac85c1a86229",
    "PD-Table2.csv": "4c4779c98620d2fa2dace5102817041c8c9836712ce0e1eec96cf20cd4cc4329",
}

MISSING = ["mv", "MV", "", "-99"]

TABLE1_COLUMNS = [
    "study_no", "pharmacy", "excluded", "group", "prepost_1", "age", "gender", "ethnicity", "smoking",
    "height_in", "weight_lb", "bmi", "disease", "disease_duration",
    "pre1_sbp", "pre1_dbp", "pre1_hr", "pre1_walk_duration", "pre1_walk_steps", "pre1_stride_in",
    "pre1_moca", "pre1_glucose",
    "pre2_sbp", "pre2_dbp", "pre2_hr", "pre2_bmi", "pre2_walk_duration", "pre2_walk_steps",
    "pre2_stride_in", "pre2_gait_speed", "pre2_hy", "pre2_pgi", "pre2_bdi", "pre2_moca",
    "pre2_f", "pre2_a", "pre2_s", "pre2_fas",
    "prepost_2", "post_glucose", "post_moca", "post_walk_duration", "post_walk_steps",
    "post_stride_in", "post_gait_speed", "post_hy", "post_pgi", "post_bdi",
    "post_f", "post_a", "post_s", "post_fas",
]

# Baseline and post-treatment columns of each measure, by the default reading (pre2 as baseline).
MEASURES = {
    "average stride (in)": ("pre2_stride_in", "post_stride_in"),
    "walk duration (s)": ("pre2_walk_duration", "post_walk_duration"),
    "gait speed (m/s)": ("pre2_gait_speed", "post_gait_speed"),
    "number of steps": ("pre2_walk_steps", "post_walk_steps"),
    "MoCA": ("pre2_moca", "post_moca"),
    "HY": ("pre2_hy", "post_hy"),
    "BDI": ("pre2_bdi", "post_bdi"),
    "F words": ("pre2_f", "post_f"),
    "A words": ("pre2_a", "post_a"),
    "S words": ("pre2_s", "post_s"),
    "FAS total": ("pre2_fas", "post_fas"),
    "UPDRS I": ("updrs1_base", "updrs1_tre1"),
    "UPDRS II": ("updrs2_base", "updrs2_tre1"),
    "UPDRS III": ("updrs3_base", "updrs3_tre1"),
    "bradykinesia": ("brady_base", "brady_tre1"),
    "glucose (mg/dl)": ("pre1_glucose", "post_glucose"),
}


def read_bytes(path: str) -> tuple[bytes, str]:
    """Read one file of the pinned version whole, and check its SHA-256 against SHA256SUMS.txt."""
    with fsspec.open(BASE_URL + path, "rb", block_size=2**20) as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != SHA256[path]:
        raise ValueError(f"{path}: SHA-256 {digest} differs from SHA256SUMS.txt {SHA256[path]}")
    return data, digest


def load() -> dict:
    """The three tables, raw, plus one analysis frame `subjects` with one row per subject."""
    raw = {path: read_bytes(path) for path in SHA256}
    dictionary = pd.read_csv(io.BytesIO(raw["Data_Dictionary.csv"][0]))
    t1_header = io.BytesIO(raw["PD-Table1.csv"][0]).readline().decode().strip().split(",")
    t1 = pd.read_csv(io.BytesIO(raw["PD-Table1.csv"][0]), header=None, skiprows=1, names=TABLE1_COLUMNS,
                     na_values=MISSING, keep_default_na=True, dtype=str)
    t2 = pd.read_csv(io.BytesIO(raw["PD-Table2.csv"][0]), na_values=MISSING, dtype=str)
    numeric1 = [c for c in TABLE1_COLUMNS if c not in
                ("pharmacy", "excluded", "group", "prepost_1", "ethnicity", "disease", "prepost_2")]
    for c in numeric1:
        t1[c] = pd.to_numeric(t1[c])
    for c in t2.columns:
        if c not in ("Group", "Pharmacy", "Disease", "Ethnicity"):
            t2[c] = pd.to_numeric(t2[c])
    t1["group"] = pd.to_numeric(t1["group"])
    t2 = t2.rename(columns={"Study_No": "study_no"})
    subjects = t1.merge(t2[["study_no"] + [c for c in t2.columns if c.startswith(("updrs", "brady"))]],
                        on="study_no", how="left")
    subjects["arm"] = subjects["group"].map({0: "placebo", 1: "INI"})
    return {"raw_sha256": {p: d for p, (_, d) in raw.items()}, "dictionary": dictionary,
            "table1_header": t1_header, "table1": t1, "table2": t2, "subjects": subjects}


def analysed(subjects: pd.DataFrame) -> pd.DataFrame:
    """The subjects with a group and no exclusion: the paper's 14 analysed (Results, Participant flow)."""
    return subjects[subjects["excluded"].isna() & subjects["group"].notna()].copy()


def paired_t(df: pd.DataFrame, base: str, post: str) -> dict:
    """Two-sided paired t-test of post against base, over subjects with both values."""
    d = df[[base, post]].dropna()
    t, p = stats.ttest_rel(d[post], d[base])
    return {"n": len(d), "base_mean": d[base].mean(), "post_mean": d[post].mean(),
            "mean_change": (d[post] - d[base]).mean(), "t": t, "p": p}


def _group_f(df: pd.DataFrame, y: str, covariate: bool = True) -> tuple[float, float, int]:
    formula = f"{y} ~ group + age" if covariate else f"{y} ~ group"
    fit = smf.ols(formula, data=df).fit()
    test = fit.f_test("group = 0")
    return float(test.fvalue), float(test.pvalue), int(fit.nobs)


def between_group_readings(df: pd.DataFrame, base: str, post: str, covariate: bool = True) -> dict:
    """The claims file's readings of Table 2's between-group p (M1 to M3), and baseline alone (B).

    M1: group effect on the mean of baseline and post-treatment, age as covariate.
    M2: group effect on the change (post minus baseline), age as covariate (group by time).
    M3: group effect on the post-treatment value, age as covariate.
    B: group effect on the baseline value, age as covariate.
    Subjects need both values for M1 and M2, and the one value for M3 and B.
    """
    d = df[["group", "age", base, post]].copy()
    d["y_mean"] = (d[base] + d[post]) / 2
    d["y_change"] = d[post] - d[base]
    d["y_post"] = d[post]
    d["y_base"] = d[base]
    out = {}
    for name, col in (("M1", "y_mean"), ("M2", "y_change"), ("M3", "y_post"), ("B", "y_base")):
        sub = d.dropna(subset=[col, "age"])
        f, p, n = _group_f(sub, col, covariate)
        out[name] = {"F": f, "p": p, "n": n}
    return out


def wilks_group(df: pd.DataFrame, base: str, post: str, covariate: bool = True) -> dict:
    """Wilks' lambda test of the group effect on (baseline, post-treatment), age as covariate."""
    d = df[["group", "age", base, post]].dropna().rename(columns={base: "y_base", post: "y_post"})
    formula = "y_base + y_post ~ group + age" if covariate else "y_base + y_post ~ group"
    stat = MANOVA.from_formula(formula, data=d).mv_test().results["group"]["stat"]
    return {"lambda": float(stat.loc["Wilks' lambda", "Value"]), "p": float(stat.loc["Wilks' lambda", "Pr > F"]), "n": len(d)}


def cohens_d(ini: np.ndarray, placebo: np.ndarray) -> dict:
    """Cohen's d of INI minus placebo, with the three SDs of the claims file (fas-effect-size)."""
    ini, placebo = np.asarray(ini, float), np.asarray(placebo, float)
    diff = ini.mean() - placebo.mean()
    s1, s2 = ini.std(ddof=1), placebo.std(ddof=1)
    n1, n2 = len(ini), len(placebo)
    pooled = np.sqrt(((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / (n1 + n2 - 2))
    return {"a_pooled_df": diff / pooled, "b_mean_of_sds": diff / ((s1 + s2) / 2), "c_placebo_sd": diff / s2}


def ks_readings(x: np.ndarray, y: np.ndarray) -> dict:
    """Two-sample Kolmogorov-Smirnov p: exact, scipy's asymptotic, and the Kolmogorov limit."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x[~np.isnan(x)], y[~np.isnan(y)]
    d = stats.ks_2samp(x, y).statistic
    en = len(x) * len(y) / (len(x) + len(y))
    return {"exact": stats.ks_2samp(x, y, method="exact").pvalue,
            "asymptotic": stats.ks_2samp(x, y, method="asymp").pvalue,
            "kolmogorov_limit": float(stats.kstwobign.sf(np.sqrt(en) * d))}


def chi2_readings(table: np.ndarray) -> dict:
    """Pearson and likelihood-ratio chi-squared p, with and without Yates continuity correction."""
    out = {}
    for name, lam in (("pearson", None), ("likelihood_ratio", "log-likelihood")):
        for corr in (False, True):
            out[f"{name}{'_corrected' if corr else ''}"] = stats.chi2_contingency(
                table, correction=corr, lambda_=lam).pvalue
    return out
