"""Loading and measures for PhysioNet eye-tracking-ecg 1.0.0 (Tahri Sqalli et al. 2022).

The project holds two tables exported from iMotions 8.1, one row per participant, ECG and area of
interest (AOI): `Datasets/Grid_Anonymized.csv` (the grid of lead AOIs) and
`Datasets/Long_Short_Anonymized.csv` (two AOIs, the short 12-lead block and the long rhythm
strips). Each ECG also has a `Stimulus` row with its display start and duration. The files are
read whole from the pinned version and checked against the SHA-256 that the version's
SHA256SUMS.txt gives.

Where each parameter comes from:

- Category mapping (FIVE_A, FIVE_B, SIX_A, SIX_B). The paper analyses five categories, with
  junior and senior students pooled (claims file, header). The files have ten `Group` values,
  among them two general doctors and one resident that the paper's Table 1 does not list. Reading
  A leaves those three out; reading B puts the resident with the fellows and the general doctors
  with the students, which gives counts closest to the paper's Table 1 (fellows 11, students 18
  against 19) and keeps all 63 participants that the paper analysed (Participants: "A total of
  63 participants"). B is an assumption, A is shown beside it. The six-group mapping splits the
  students into `Med 1` (junior) and `Med 2` (senior), as the paper's Table 1 does; under B the
  general doctors go with the senior students (graduated doctors). The nurse groups `Nurse`,
  `Cathlab Nurse` and `CCU Nurse` are the paper's nurses (Participants: "nurses either serving in
  the catheterization laboratory or the cardiac care unit").
- Lead cells. The criteria of fixations-per-lead-by-category and revisitations-by-category name
  two cell readings, as the reader's answer of 2026-11-30 amended them
  (questions/sqalli-2022.yaml). Cells "12" below are reading (i), the 12 standard-lead AOIs: the
  short-lead AOIs labelled 1, 2, 3, aVR, aVL, aVF, V1 to V6 ("V1 short" and "V5 short" in the
  atrial flutter ECG). Cells "grid" are reading (ii), every lead AOI of the grid (the 12 short
  leads, the rhythm-strip segments II-1 to II-4, V1-1 to V1-4, V5-1 to V5-4, and the extra leads
  V3R, V4R, V7, V8 of the hyperkalemia ECG), each AOI a cell, as the dataset's Grid_AOIs.png
  shows; the paper measures its variables "according to our definition of grid-based areas of
  interest" (Study Design). The `Information` AOI (the printed recording settings) is not a lead.
  The other claims on leads (heatmap-strategies) use the 12 standard leads, as their criteria say.
- Revisits. `Revisit_F_Revisits` is documented (Table_3_Eye_Tracking_Features.pdf) as "the
  number of revisits", but it is never 1: it is 0 for an AOI visited once and at least 2
  otherwise, which fits a count of visits given when there is more than one. The claim's
  criterion counts revisits as visits minus one. Two readings of the column are computed:
  "documented" takes the column as revisits (visits minus one = the column), "visits" takes it as
  visits (visits minus one = column minus one, floored at 0).
- Spread over leads (heatmap-strategies). The two measures are the claim's criterion: the number
  of the 12 leads with at least one fixation, and the Shannon entropy (natural log) of the
  fixation counts over the 12 leads. A participant and ECG with no fixation on any lead has no
  entropy and is left out of that average; the log base is a standard choice that cannot change
  an ordering.
"""

import hashlib
import io

import fsspec
import numpy as np
import pandas as pd
from scipy import stats

SLUG = "eye-tracking-ecg"
VERSION = "1.0.0"
DOI = "10.13026/gsr5-8b11"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"

# SHA-256 of each file read, from https://physionet.org/files/eye-tracking-ecg/1.0.0/SHA256SUMS.txt
SHA256 = {
    "Datasets/Grid_Anonymized.csv": "9ac220d780ec1a179f714873e3c0e69eb53f0b73886b84e49d924f49fcc7b868",
    "Datasets/Long_Short_Anonymized.csv": "2c1e8278f13fa151f31331f563afdef4bc687866fb2fef69f006c7a909dd7d28",
    "Tables/Table_1_Demographics.pdf": "a995d233cb9f37986ff5835070c1c27e8d13d27c584814e21a61306d1f7b3f73",
    "Tables/Table_2_ECG_abnormalities.pdf": "7422fd2bd9214d481e7e96d1316120ecf04d610e3c9eefcde364110695f4d175",
    "Tables/Table_3_Eye_Tracking_Features.pdf": "4602babc5afa284b8810588b1fd9f4076ba9bc65a5b6ceb100f958adb5d22212",
}

ORDER = ["students", "nurses", "technicians", "fellows", "consultants"]
SIX_ORDER = ["junior", "senior", "nurses", "technicians", "fellows", "consultants"]

_BASE_MAP = {"Med 1": "students", "Med 2": "students", "Nurse": "nurses", "Cathlab Nurse": "nurses",
             "CCU Nurse": "nurses", "Technician": "technicians", "Fellow": "fellows",
             "Consultant": "consultants"}
FIVE_A = dict(_BASE_MAP)
FIVE_B = {**_BASE_MAP, "resident": "fellows", "General Doctor": "students"}
SIX_A = {**_BASE_MAP, "Med 1": "junior", "Med 2": "senior"}
SIX_B = {**SIX_A, "resident": "fellows", "General Doctor": "senior"}
MAPPINGS = {"A": FIVE_A, "B": FIVE_B}

STANDARD = {"1": "I", "2": "II", "3": "III", "aVR": "aVR", "aVL": "aVL", "aVF": "aVF",
            "V1": "V1", "V2": "V2", "V3": "V3", "V4": "V4", "V5": "V5", "V6": "V6"}


def read_bytes(path):
    """Read one file of the pinned version whole and check its SHA-256."""
    with fsspec.open(BASE + path, block_size=2**20) as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != SHA256[path]:
        raise ValueError(f"{path}: SHA-256 {digest} differs from SHA256SUMS.txt {SHA256[path]}")
    return data


def pdf_text(path):
    from pypdf import PdfReader
    return "\n".join(p.extract_text() for p in PdfReader(io.BytesIO(read_bytes(path))).pages)


def load(path):
    """One table, with the AOI's kind: `lead` (standard lead name or NaN), `is_info`, `is_lead_aoi`."""
    df = pd.read_csv(io.BytesIO(read_bytes(path)))
    df["participant"] = df["Respondent_Name"].str.strip()
    token = df["Label"].str.split(" ").str[0]
    aoi = df["Type"] != "Stimulus"
    df["lead"] = token.map(STANDARD).where(aoi)
    df["is_info"] = aoi & token.eq("Information")
    df["is_lead_aoi"] = aoi & ~df["is_info"]
    return df


def stimuli(df):
    return df[df["Type"] == "Stimulus"]


def aois(df):
    return df[df["Type"] != "Stimulus"]


def with_category(df, mapping):
    out = df.assign(category=df["Group"].map(mapping))
    return out[out["category"].notna()]


def total_fixations(df, mapping, which="lead"):
    """Per participant, fixations summed over the 10 ECGs and the AOIs `which` selects:
    `lead` every lead AOI of the grid, `all` every AOI, `standard` the 12 standard leads."""
    a = with_category(aois(df), mapping)
    sel = {"lead": a["is_lead_aoi"], "all": a["Type"] != "Stimulus", "standard": a["lead"].notna()}[which]
    return a[sel].groupby(["participant", "category"], as_index=False)["Fixations_Count"].sum()


def cells(df, mapping, kind="12"):
    """One row per participant, ECG and lead cell, with fixations and the revisit column.
    kind "12": the 12 standard leads (one AOI each per ECG); kind "grid": every lead AOI row."""
    a = with_category(aois(df), mapping)
    if kind == "12":
        a = a[a["lead"].notna()]
        out = a.groupby(["participant", "category", "ParentStimulus", "lead"], as_index=False).agg(
            fixations=("Fixations_Count", "sum"), revisit_col=("Revisit_F_Revisits", "sum"),
            n_aoi=("Label", "size"))
        assert (out["n_aoi"] == 1).all()
    else:
        a = a[a["is_lead_aoi"]]
        out = a.assign(cell=a.index).rename(columns={"Fixations_Count": "fixations",
                                                     "Revisit_F_Revisits": "revisit_col"})
        out = out[["participant", "category", "ParentStimulus", "cell", "fixations", "revisit_col"]]
    out["rev_documented"] = out["revisit_col"]
    out["rev_visits"] = np.maximum(out["revisit_col"] - 1, 0)
    return out


def per_lead_readings(c):
    """Per participant: (a) median over cells, (b) mean over cells, (c) total over the number of
    the participant's lead and ECG cells (120 for the 12 standard leads)."""
    g = c.groupby(["participant", "category"])["fixations"]
    out = pd.DataFrame({"a_median": g.median(), "b_mean": g.mean(), "c_total_over_cells": g.sum() / g.size()})
    return out.reset_index()


def revisit_readings(c, column):
    """Per participant mean revisits: (a) over all cells, (b) over cells with a fixation."""
    a = c.groupby(["participant", "category"])[column].mean().rename("a_all")
    b = c[c["fixations"] > 0].groupby(["participant", "category"])[column].mean().rename("b_visited")
    return pd.concat([a, b], axis=1).reset_index()


def spread(c):
    """Per participant and ECG over the 12 leads: number of leads fixated, entropy of the counts."""
    def one(x):
        f = x["fixations"].to_numpy(float)
        n = int((f > 0).sum())
        h = stats.entropy(f) if f.sum() > 0 else np.nan
        return pd.Series({"n_leads": n, "entropy": h})
    per = c.groupby(["participant", "category", "ParentStimulus"]).apply(one, include_groups=False)
    return per.groupby(["participant", "category"]).mean().reset_index()


def oneway(df, value, group="category"):
    """One-way ANOVA with eta squared, its df and the 0.05 critical F."""
    groups = [x[value].dropna().to_numpy() for _, x in df.groupby(group)]
    f, p = stats.f_oneway(*groups)
    allv = np.concatenate(groups)
    ssb = sum(len(x) * (x.mean() - allv.mean()) ** 2 for x in groups)
    sst = ((allv - allv.mean()) ** 2).sum()
    df1, df2 = len(groups) - 1, len(allv) - len(groups)
    return {"F": f, "p": p, "eta2": ssb / sst, "df1": df1, "df2": df2,
            "F_crit_05": stats.f.ppf(0.95, df1, df2)}


def iqr(x):
    return np.subtract(*np.percentile(x, [75, 25]))
