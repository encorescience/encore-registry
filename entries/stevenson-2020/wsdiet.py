"""Loading and tests for the Western-style diet data of Stevenson et al. (2020).

Stevenson, Francis, Attuquayefio, Gupta, Yeomans, Oaten & Davidson (2020), Royal Society Open
Science 7: 191338, doi:10.1098/rsos.191338. Data: Figshare item 11841708, version 1
(doi:10.6084/m9.figshare.11841708.v1), one workbook with one sheet, one row per participant.
The workbook is read from Figshare into memory; nothing is written to disk.

Where the parameters come from:

- Difference scores (pre minus post breakfast) of ratings averaged over the six foods: Method,
  Analysis, paragraph 1. The workbook holds these scores already computed (`prepos1_want` and so
  on); it does not hold the ratings before and after breakfast.
- The tests (independent t-tests, univariate ANCOVAs, mixed-design ANOVAs): Method, Analysis,
  paragraph 2. No sphericity correction: the claims file, from the printed degrees of freedom.
- Type III and type II sums of squares are the two readings of the claims file. With one between
  factor and complete within-participant data they differ only for effects without Group: type III
  weighs the two group means equally, type II weighs participants equally.
- Cohen's d = 2 * sqrt(df1 * F / df2): the claims file.
- Column meanings are read from the column names and checked against Tables 1 to 3 in the notebook,
  because the workbook has no description of its columns.
- The bootstrap (resampling participants, 5000 resamples, percentile and bias-corrected and
  accelerated intervals) uses standard choices, as the claims file says; the paper says only that
  bootstrapping was used.
"""

from __future__ import annotations

import hashlib
import io
import json
import urllib.request

import fsspec
import numpy as np
import openpyxl
import pandas as pd
from scipy import stats

ARCHIVE_ID = "figshare:11841708/1"
VERSION_API = "https://api.figshare.com/v2/articles/11841708/versions/1"
FILE_URL = "https://ndownloader.figshare.com/files/{}"

WS, CONTROL = "Treatment", "Control"      # the Group column; WS is the WS-diet group
N_BOOT = 5000                             # a standard choice (see above)

# Our name for each column used: (name in the sheet, occurrence of that name from the left).
# The sheet repeats names across its three session blocks, so the occurrence matters.
COLUMNS = {
    "id": ("Subject_Number", 1), "group": ("Group", 1), "age": ("Age", 1), "gender": ("Gender", 1),
    "weight": ("Weight", 1), "height": ("Height", 1), "waist": ("Waist", 1),
    "ipaq": ("IPAQmetmins", 1), "sleep": ("Sleep quality", 1), "wsdiet": ("Western-style diet", 1),
    "tfeq_res": ("TFEQ-RES", 1), "tfeq_dis": ("TFEQ-DIS", 1), "tfeq_hun": ("TFEQ-HUN", 1),
    "matrix": ("Matrix reasoning", 1), "dass": ("DASS total", 1),
    "dass_s": ("DASS-S", 1), "dass_d": ("DASS-D", 1), "dass_a": ("DASS-A", 1),
    "like_1": ("Like BREKKY 1", 1), "like_8": ("Like BREKKY 2", 1),
    "filling_1": ("Filling BREKKY 1", 1), "filling_8": ("Filling BREKKY 2", 1),
    "span_1": ("Digit_Span1", 1), "span_8": ("Digit Span2", 1), "span_29": ("Digit Span3", 1),
    "ret_1": ("%Del Ret 1", 1), "ret_8": ("%Del Ret 2", 1), "ret_29": ("%Del Ret 3", 1),
    "want_1": ("prepos1_want", 1), "liking_1": ("prepos1_like", 1), "more_1": ("prepos1_wantmore", 1),
    "want_8": ("prepos2_want", 1), "liking_8": ("prepos2_like", 1), "more_8": ("prepos2_wantmore", 1),
    "glucose_1": ("change_Bloodgluc1", 1), "glucose_8": ("change_Bloodgluc2", 1),
    "hunger_1": ("D1chhung", 1), "fullness_1": ("D1chfull", 1), "thirst_1": ("D1chthir", 1),
    "hunger_8": ("D8chhung", 1), "fullness_8": ("D8chfull", 1), "thirst_8": ("D1chthir", 2),
    "energy_1": ("Brek1_energy", 1), "energy_8": ("Brek8_energy", 1),
    "volume_1": ("Brek1_vol", 1), "volume_8": ("Brek8_vol", 1),
    "diary_energy": ("Diary_totenergy", 1), "diary_protein": ("Diary_%prot", 1),
    "diary_fat": ("Diary_%fat", 1), "diary_satfat": ("Diary_%satfat", 1),
    "diary_carb": ("Diary_%Carb", 1), "diary_sugar": ("Diary_%Sugar", 1),
    "ret_diff": ("Del_diff12", 1), "wl_diff": ("Want_Likediff12", 1),
}
# Mood and arousal: two ratings a day on Days 1 and 8 (1 before and 2 after breakfast, read from the
# order of the general ratings in the Method, Day 1), one on Day 29.
for _m in ("happy", "sad", "relaxed", "alert"):
    COLUMNS.update({f"{_m}_1_pre": (f"{_m}1", 1), f"{_m}_1_post": (f"{_m}2", 1),
                    f"{_m}_8_pre": (f"{_m}1", 2), f"{_m}_8_post": (f"{_m}2", 2),
                    f"{_m}_29": (f"{_m}1", 3)})


def read_workbook() -> tuple[openpyxl.Workbook, dict]:
    """The pinned workbook and its entry in Figshare's file list, checked against its MD5."""
    with urllib.request.urlopen(VERSION_API) as response:
        (entry,) = json.load(response)["files"]
    with fsspec.open(FILE_URL.format(entry["id"]), block_size=2**20) as f:
        content = f.read()
    if hashlib.md5(content).hexdigest() != entry["computed_md5"]:
        raise ValueError("the file does not match its MD5 in Figshare's list")
    return openpyxl.load_workbook(io.BytesIO(content), data_only=True), entry


def load(workbook: openpyxl.Workbook) -> pd.DataFrame:
    """One row per participant, with the names of COLUMNS. A lone "." is a missing value."""
    header, *rows = workbook.worksheets[0].iter_rows(values_only=True)
    seen, position = {}, {}
    for i, name in enumerate(header):
        if name is not None:
            seen[name] = seen.get(name, 0) + 1
            position[(name, seen[name])] = i
    df = pd.DataFrame({new: [row[position[key]] for row in rows] for new, key in COLUMNS.items()})
    numeric = df.columns.drop("group")
    df[numeric] = df[numeric].replace(".", np.nan).astype(float)
    return df


def group_means(df: pd.DataFrame, columns: list[str], sign: float = 1) -> pd.DataFrame:
    """Mean and 95% t interval of each column in each group."""
    rows = []
    for c in columns:
        for g, label in ((WS, "WS-diet"), (CONTROL, "control")):
            x = sign * df.loc[df.group == g, c].dropna()
            half = stats.t.ppf(0.975, len(x) - 1) * x.sem()
            rows.append({"variable": c, "group": label, "n": len(x), "mean": x.mean(),
                         "ci_low": x.mean() - half, "ci_high": x.mean() + half})
    return pd.DataFrame(rows)


def against_paper(means: pd.DataFrame, expected: list[tuple[float, float]]) -> pd.DataFrame:
    """Add the paper's value and tolerance (claims file), row by row, and whether the mean fits.

    A small allowance of 1e-9 keeps a value on the bound inside it despite floating point.
    """
    out = means.copy()
    out["paper"], out["tolerance"] = zip(*expected, strict=True)
    out["within"] = (out["mean"] - out["paper"]).abs() <= out["tolerance"] + 1e-9
    return out


def ttest(df: pd.DataFrame, column: str, equal_var: bool = True) -> dict:
    """Independent t-test, WS-diet against control."""
    a = df.loc[df.group == WS, column].dropna()
    b = df.loc[df.group == CONTROL, column].dropna()
    r = stats.ttest_ind(a, b, equal_var=equal_var)
    sp = np.sqrt(((len(a) - 1) * a.var() + (len(b) - 1) * b.var()) / (len(a) + len(b) - 2))
    return {"variable": column, "test": "pooled" if equal_var else "Welch", "t": r.statistic,
            "df": r.df, "p": r.pvalue, "d": (a.mean() - b.mean()) / sp}


def _contrasts(k: int) -> np.ndarray:
    """Orthonormal contrasts among k levels, one per column."""
    return np.linalg.svd(np.eye(k) - 1 / k)[0][:, : k - 1]


def mixed_anova(df: pd.DataFrame, cells: list[str], factors: dict[str, int], ss_type: int = 3,
                covariates: list[str] | None = None, between: bool = True) -> pd.DataFrame:
    """Mixed-design ANOVA with Group between and complete within-participant factors.

    `cells` lists the columns of the within-participant cells, the last factor of `factors` (name to
    number of levels) varying fastest. Each within effect is tested on its orthonormal contrasts,
    against the participants' variation in those contrasts within groups (the univariate test, with
    no sphericity correction). `covariates` are centred and enter as between-participant covariates.
    With between=False, Group is left out (a repeated-measures ANOVA of one group). Participants
    with a missing cell or covariate are dropped.
    """
    covariates = covariates or []
    data = df[["group", *cells, *covariates]].dropna()
    y = data[cells].to_numpy(float)
    n = len(y)
    z = data[covariates].to_numpy(float)
    z = z - z.mean(axis=0)
    ones = np.ones((n, 1))
    g = np.where(data.group == WS, 1.0, -1.0)[:, None]      # effect coding
    full = np.hstack([ones, g, z]) if between else np.hstack([ones, z])

    def rss(x, v):
        return ((v - x @ np.linalg.lstsq(x, v, rcond=None)[0]) ** 2).sum() if x.shape[1] else (v ** 2).sum()

    rows = []
    names = list(factors)
    for mask in range(2 ** len(names)):
        used = [f for i, f in enumerate(names) if mask >> i & 1]
        m = np.ones((1, 1))
        for f in names:
            k = factors[f]
            m = np.kron(m, _contrasts(k) if f in used else np.ones((k, 1)) / np.sqrt(k))
        v = y @ m
        q = m.shape[1]
        error, df_error = rss(full, v), q * (n - np.linalg.matrix_rank(full))
        tests = []
        if used:      # the within effect itself: is the mean contrast zero?
            if ss_type == 3 or not between:
                tests.append((" x ".join(used), rss(full[:, 1:], v) - error))
            else:
                tests.append((" x ".join(used), rss(z, v) - rss(np.hstack([ones, z]), v)))
        if between:
            tests.append((" x ".join([*used, "Group"]), rss(np.hstack([ones, z]), v) - error))
        for name, ss in tests:
            f_value = (ss / q) / (error / df_error)
            rows.append({"effect": name, "df1": q, "df2": df_error, "F": f_value,
                         "MSE": error / df_error, "p": stats.f.sf(f_value, q, df_error),
                         "d": 2 * np.sqrt(q * f_value / df_error), "n": n})
    return pd.DataFrame(rows)


def grand_mean_test(df: pd.DataFrame, columns: list[str], ss_type: int = 3) -> dict:
    """Is the grand mean of the change scores zero, in their ANOVA by Day and Group?

    This is the main effect of state (before, after) in the State by Day by Group ANOVA.
    """
    data = df[["group", *columns]].dropna()
    m = data[columns].mean(axis=1)
    by = m.groupby(data.group)
    n, mean = by.size(), by.mean()
    mse = ((m - by.transform("mean")) ** 2).sum() / (len(m) - 2)
    if ss_type == 3:
        estimate, var = mean.mean(), mse * (1 / n).sum() / 4
    else:
        estimate, var = m.mean(), mse / len(m)
    f_value = estimate ** 2 / var
    return {"mean change": estimate, "F": f_value, "df2": len(m) - 2,
            "p": stats.f.sf(f_value, 1, len(m) - 2), "n": len(m)}


def ancova(df: pd.DataFrame, outcome: str, covariate: str) -> dict:
    """Univariate ANCOVA: outcome on Group with one covariate. Raw and adjusted group means."""
    data = df[["group", outcome, covariate]].dropna()
    y, c = data[outcome].to_numpy(), data[covariate].to_numpy()
    g = (data.group == WS).to_numpy(float)
    x = np.column_stack([np.ones(len(y)), g, c])
    beta = np.linalg.lstsq(x, y, rcond=None)[0]
    dfe = len(y) - 3
    mse = ((y - x @ beta) ** 2).sum() / dfe
    f_value = beta[1] ** 2 / (mse * np.linalg.inv(x.T @ x)[1, 1])
    raw = {k: y[g == v].mean() for k, v in (("WS", 1), ("control", 0))}
    return {"F": f_value, "df2": dfe, "MSE": mse, "p": stats.f.sf(f_value, 1, dfe),
            "d": 2 * np.sqrt(f_value / dfe), "coef": beta[1],
            "raw_WS": raw["WS"], "raw_control": raw["control"],
            "adj_WS": beta[0] + beta[1] + beta[2] * c.mean(), "adj_control": beta[0] + beta[2] * c.mean(),
            "n": len(y)}


def bootstrap_group(df: pd.DataFrame, outcome: str, covariate: str, seed: int) -> dict:
    """95% bootstrap intervals of the ANCOVA's group coefficient, resampling participants."""
    data = df[["group", outcome, covariate]].dropna()
    xy = np.column_stack([data[outcome], data.group == WS, data[covariate]]).astype(float)

    def coef(rows):
        """Group coefficient of the ANCOVA for each sample; rows has shape (samples, n, 3)."""
        x = np.concatenate([np.ones((*rows.shape[:2], 1)), rows[:, :, 1:]], axis=2)
        xt = x.transpose(0, 2, 1)
        return np.linalg.solve(xt @ x, xt @ rows[:, :, :1])[:, 1, 0]

    rng = np.random.default_rng(seed)
    n = len(xy)
    boot = coef(xy[rng.integers(0, n, (N_BOOT, n))])
    estimate = coef(xy[None])[0]
    jack = coef(np.stack([np.delete(xy, i, axis=0) for i in range(n)]))
    dev = jack.mean() - jack
    accel = (dev ** 3).sum() / (6 * (dev ** 2).sum() ** 1.5)
    z0 = stats.norm.ppf((boot < estimate).mean())
    za = z0 + stats.norm.ppf([0.025, 0.975])
    bca = np.quantile(boot, stats.norm.cdf(z0 + za / (1 - accel * za)))
    pct = np.quantile(boot, [0.025, 0.975])
    return {"seed": seed, "coef": estimate, "pct_low": pct[0], "pct_high": pct[1],
            "bca_low": bca[0], "bca_high": bca[1]}


def compare_correlations(r1: float, n1: int, r2: float, n2: int, numerator: float) -> tuple[float, float]:
    """Z and two-sided p for two independent correlations; variance numerator/(n - 3) each."""
    z = (np.arctanh(r1) - np.arctanh(r2)) / np.sqrt(numerator / (n1 - 3) + numerator / (n2 - 3))
    return z, 2 * stats.norm.sf(abs(z))
