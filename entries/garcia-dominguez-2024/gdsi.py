"""Loading and measures for the COVID-19 in MS Global Data Sharing Initiative open dataset.

PhysioNet project ``patient-level-data-covid-ms``, version 1.0.1 (DOI 10.13026/77ta-1866). The
dataset is one table, ``GDSI_OpenDataset_Final.csv``: one row per person with MS, 47 columns. It is
read whole into memory from the archive and checked against the SHA-256 that the version's
``SHA256SUMS.txt`` gives (copied into the registry's target list).

Where each parameter comes from:

- The outcome is ``covid19_outcome_levels_2`` (0, not hospitalized; 1, hospitalized; 2, ICU and/or
  ventilation), as the paper defines it (Methods, Data source and characteristics, paragraph 1).
  "Hospitalized" is levels 1 and 2 against 0, the split of Table 1 ("level 0: nonhospitalized and
  level 1 and 2: hospitalized", Table 1 caption).
- The DMT efficacy groups are the paper's (Methods, Data source and characteristics, paragraph 2).
- The regression readings (dependent variable, covariates, sample) are the R-outcome, R-model and
  R-sample readings of the claims file's opening comment. The covariates of R-model (ii) are "age,
  sex, and disease duration" (Methods, Statistical analysis, paragraph 1). Disease duration is
  entered as the year of onset: as a linear covariate, duration = reference year - onset has the
  same fit whatever the reference year, so the predictor's coefficient does not depend on it.
- One year_onset is 1804, not a possible year of onset; it is set missing (``onset``), as Table 1's
  duration counts also leave it out. ``onset_raw`` keeps it, for a variant only.
- A yes/no variable is coded 1/0, and an empty cell is missing (complete cases per model, R-sample
  (a) of the claims file). Coding an empty comorbidity flag as "no" is a variant only.
- Disease duration for the Table 1 bins is reference year minus ``year_onset`` (``onset``, so 1804
  left out), the only onset variable in the file. The paper does not give the reference year; every year from 2020 to 2023
  is run (data entry ran from July 2020 to February 2022, Methods, Data source, paragraph 1, and the
  paper was written in 2023). Bins 0-10, 11-20, 21-30, 31-40 and >40 whole years are Table 1's.
- Fisher's exact test is two-sided (Methods, Statistical analysis, paragraph 1, and Table 1
  footnote); for tables larger than 2 by 2 it is the Freeman-Halton extension, which sums the
  probabilities of all tables with the observed margins that are no more probable than the observed
  one. This is the test R's ``fisher.test`` and STATA's ``tabulate, exact`` compute, the paper's
  software (Methods, Statistical analysis, paragraph 3).
"""

import hashlib
import io
from itertools import product
from math import comb, prod

import fsspec
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

SLUG = "patient-level-data-covid-ms"
VERSION = "1.0.1"
DOI = "10.13026/77ta-1866"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"
FILE = "GDSI_OpenDataset_Final.csv"
# From https://physionet.org/files/patient-level-data-covid-ms/1.0.1/SHA256SUMS.txt (target list).
SHA256 = {
    "GDSI_OpenDataset_Final.csv": "8aafa48e4f5a4db9d1a15924317dce94745ea56b59e9b7cc7be2bfc4ecb97498",
    "README.txt": "a59bce57e26f71ad7be502faaa935b6d115dfc0725512e1c982749bf2195f0e8",
}

COMORBIDITIES = {
    "cardiovascular": "com_cardiovascular_disease",
    "immunodeficiency": "com_immunodeficiency",
    "malignancy": "com_malignancy",
    "neuromuscular": "com_neurological_neuromuscular",
    "hypertension": "com_hypertension",
    "ckd": "com_chronic_kidney_disease",
    "lung disease": "com_lung_disease",
    "diabetes": "com_diabetes",
}

# Methods, Data source and characteristics, paragraph 2.
EFFICACY = {
    "currently on glatiramer": "low", "currently on interferon": "low",
    "currently on teriflunomide": "low",
    "currently on fingolimod": "medium", "currently on cladribine": "medium",
    "currently on dimethyl fumarate": "medium",
    "currently on ocrelizumab": "high", "currently on alemtuzumab": "high",
    "currently on natalizumab": "high", "currently on rituximab": "high",
    "currently on another drug not listed": "other",
}

DURATION_BINS = [-np.inf, 10, 20, 30, 40, np.inf]
DURATION_LABELS = ["0-10", "11-20", "21-30", "31-40", ">40"]


def read_bytes(path):
    """Read one file of the pinned version whole and check its SHA-256."""
    with fsspec.open(BASE + path, "rb", block_size=2**20) as fh:
        data = fh.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != SHA256[path]:
        raise ValueError(f"{path}: SHA-256 {digest} differs from the published {SHA256[path]}")
    return data


def load_raw():
    """The CSV as published, with its header as written (pandas renames repeated names .1, .2)."""
    data = read_bytes(FILE)
    header = data.split(b"\n", 1)[0].decode().strip().split(",")
    return pd.read_csv(io.BytesIO(data)), header


def yes_no(series):
    """'yes' to 1, 'no' to 0, anything else (empty) to missing."""
    return series.map({"yes": 1.0, "no": 0.0})


def analysis_table(df):
    """One row per person with the variables the claims use, coded numerically."""
    out = pd.DataFrame(index=df.index)
    out["out3"] = df["covid19_outcome_levels_2"].astype(float)
    level = df["covid19_outcome_levels_2"]
    out["hosp"] = (level > 0).astype(float).where(level.notna())
    out["age"] = df["age_in_cat"].astype(float)
    out["male"] = (df["sex"] == "male").astype(float)
    out["onset"] = df["year_onset"].where(df["year_onset"] >= 1900)
    out["onset_raw"] = df["year_onset"]
    out["covid_any"] = df["covid19_diagnosis"].isin(["suspected", "confirmed"])
    out["covid_confirmed"] = df["covid19_diagnosis"] == "confirmed"
    out["icu"] = yes_no(df["covid19_icu_stay"])
    out["ventilation"] = yes_no(df["covid19_ventilation"])
    out["confirmed"] = yes_no(df["covid19_confirmed_case"])
    out["any_symptom"] = yes_no(df["covid19_has_symptoms"])
    for s in ["fever", "loss_smell_taste", "pneumonia"]:
        out[s] = yes_no(df[f"covid19_sympt_{s}"])
    out["any_comorbidity"] = yes_no(df["has_comorbidities"])
    flags = df[list(COMORBIDITIES.values())]
    out["any_flag"] = (flags == "yes").any(axis=1).astype(float)
    for name, col in COMORBIDITIES.items():
        out[col] = yes_no(df[col])
        out[col + "_nan_no"] = out[col].fillna(0.0)
    out["steroids"] = yes_no(df["dmt_glucocorticoid"])
    out["ms_type"] = df["ms_type2"]
    out["efficacy"] = df["dmt_type_overall"].map(EFFICACY)
    return out


SAMPLES = {
    "all": lambda t: t,
    "suspected or confirmed": lambda t: t[t["covid_any"]],
    "confirmed": lambda t: t[t["covid_confirmed"]],
}
OUTCOMES = {"three-level": "out3", "hospitalized": "hosp"}
MODELS = {"one predictor": "", "with age, sex, onset": " + age + male + onset"}


def regress(table, predictor, outcome="out3", model="", sample="all"):
    """OLS of the outcome on one predictor (plus covariates), complete cases; t-test of its B.

    ``p_hc3`` is the same coefficient's p-value with HC3 robust standard errors, a variant only.
    """
    cols = [outcome, predictor] + [c.strip() for c in model.split("+") if c.strip()]
    d = SAMPLES[sample](table)[cols].dropna()
    row = {"n": len(d), "n_pred_1": int((d[predictor] == 1).sum()) if d[predictor].nunique() <= 2 else None}
    if d[predictor].nunique() < 2 or d[outcome].nunique() < 2:
        return {**row, "B": np.nan, "p": np.nan, "ci_low": np.nan, "ci_high": np.nan, "p_hc3": np.nan,
                "note": "no variation"}
    fit = smf.ols(f"{outcome} ~ {predictor}{model}", d).fit()
    lo, hi = fit.conf_int().loc[predictor]
    p_hc3 = fit.get_robustcov_results("HC3").pvalues[list(fit.params.index).index(predictor)]
    return {**row, "B": fit.params[predictor], "p": fit.pvalues[predictor], "ci_low": lo, "ci_high": hi,
            "p_hc3": p_hc3, "note": ""}


def regression_grid(table, predictor, samples=("all", "suspected or confirmed")):
    """Every R-outcome, R-model and R-sample reading for one predictor."""
    rows = []
    for (oname, o), (mname, m), s in product(OUTCOMES.items(), MODELS.items(), samples):
        rows.append({"outcome": oname, "model": mname, "sample": s, **regress(table, predictor, o, m, s)})
    return pd.DataFrame(rows)


def logistic(table, predictor, sample="all"):
    """Variant only: logistic regression of hospitalized on the predictor (B as log odds ratio)."""
    import statsmodels.api as sm

    d = SAMPLES[sample](table)[["hosp", predictor]].dropna()
    try:
        fit = sm.Logit(d["hosp"], sm.add_constant(d[[predictor]])).fit(disp=0, maxiter=200)
        note = "" if fit.mle_retvals.get("converged", True) else "did not converge"
        return {"n": len(d), "B": fit.params[predictor], "p": fit.pvalues[predictor], "note": note}
    except Exception as exc:  # perfect separation
        return {"n": len(d), "B": np.nan, "p": np.nan, "note": type(exc).__name__}


def fisher_exact(table):
    """Two-sided Fisher exact test of an r by 2 table (Freeman-Halton for r > 2).

    Enumerates every table with the observed row and column totals; the p-value is the sum of the
    probabilities of those no more probable than the observed one (relative tolerance 1e-7).
    """
    t = np.asarray(table, dtype=int)
    if t.shape == (2, 2):
        return stats.fisher_exact(t)[1]
    rows = t.sum(axis=1)
    k = int(t[:, 1].sum())
    n = int(rows.sum())

    def prob(x):
        return prod(comb(int(r), int(v)) for r, v in zip(rows, x)) / comb(n, k)

    p_obs = prob(t[:, 1])
    total = 0.0

    def walk(i, left, x):
        nonlocal total
        if i == len(rows) - 1:
            if left <= rows[i]:
                p = prob(x + [left])
                if p <= p_obs * (1 + 1e-7):
                    total += p
            return
        for v in range(0, min(left, int(rows[i])) + 1):
            walk(i + 1, left - v, x + [v])

    walk(0, k, [])
    return min(total, 1.0)


def crosstab_hosp(table, column, dropna=True):
    """Counts of a variable by not hospitalized (0) and hospitalized (1)."""
    d = table[[column, "hosp"]]
    if dropna:
        d = d.dropna()
    return pd.crosstab(d[column], d["hosp"].astype(int)).reindex(columns=[0, 1], fill_value=0)


def duration_bins(table, reference_year):
    """Disease duration in whole years (reference year minus year of onset) in Table 1's bins."""
    duration = reference_year - table["onset"]
    return pd.cut(duration, DURATION_BINS, labels=DURATION_LABELS)
