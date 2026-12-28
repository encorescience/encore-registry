"""Loading and measures for PhysioNet sex-differences-hearing-loss, version 1.0.0.

Kim et al. (2010), Clinical and Experimental Otorhinolaryngology 3(1), 27, doi:10.3342/ceo.2010.3.1.27.

The dataset is one CSV without a header row, one row per subject. The column names are those of the
table in its README.md. The file is read from the pinned version into memory and checked against the
SHA-256 that PhysioNet publishes.

Where the parameters come from:

- Threshold per subject: the mean of the two ears at each frequency (Statistical methods, paragraph 1).
- Rate of change: slope of the linear regression of threshold on age, per sex (Statistical methods,
  paragraph 4).
- ANCOVA: threshold on sex and age without interaction, sex coded men = 1 and women = 2 (criterion of
  table2-sex-effect-high-frequencies), so a negative coefficient means lower thresholds in women.
- Slope comparison: readings (a) interaction in one model and (b) two fits with their own standard
  errors, compared with the normal distribution (criterion of fig3-men-faster-high-frequencies).
  The criterion gives no reference distribution for (b); the normal one is a standard choice, and with
  910 men it cannot be told from Student's t.
- Significance: two-sided, uncorrected (opening comment of the claims file).
- Asymmetric hearing: more than 15 dB between the ears at 0.5, 1 or 2 kHz (Subjects, paragraph 2).
- Checks of the ANCOVA (`sex_effect_checks`): HC3 standard errors, a standard choice that allows the residual
  variance to differ between subjects, and models with age as a grouping factor, after the caption of Table 2
  ("with sex as a grouping factor and age as a covariate and vice versa"). They decide nothing.
- PAPER_COUNTS: subjects per decade in the paper's Table 1, as the claims file's opening comment gives
  them. They are used only to draw subsamples of the paper's size and age composition.
- The grading functions apply each claim's criterion as written, so that one rule serves the main
  analysis, the variants and the subsamples.
"""

from __future__ import annotations

import hashlib
import io
import urllib.request
import zlib

import numpy as np
import pandas as pd
from scipy import stats

DATASET = "sex-differences-hearing-loss"
VERSION = "1.0.0"
BASE = f"https://physionet.org/files/{DATASET}/{VERSION}/"
SHA256 = {
    "hearing_thresholds.csv": "900f0d28b56d667430335a682eb619a4034f64240e816bf35bb9988081da5cd4",
    "README.md": "52093758ce0f19d5d99783b7c1c22ac920262d3629eb8321a6c5fd7ed47cd1d4",
}
FREQS = [0.25, 0.5, 1, 2, 4, 8]
LOW, HIGH = [0, 1, 2, 3], [4, 5]          # positions in FREQS: 0.25 to 2 kHz, and 4 and 8 kHz
COLUMNS = ["sex", "age"] + [f"{ear} {f:g}" for ear in "RL" for f in FREQS]
MEAN = [f"mean {f:g}" for f in FREQS]
PAPER_COUNTS = {  # decade: subjects
    "men": {10: 3, 20: 5, 30: 41, 40: 78, 50: 57, 60: 26, 70: 4},
    "women": {10: 2, 20: 41, 30: 242, 40: 313, 50: 193, 60: 96, 70: 13, 80: 2},
}


def fetch(name: str) -> bytes:
    """One file of the pinned version, whole, checked against its published SHA-256."""
    with urllib.request.urlopen(BASE + name) as response:
        data = response.read()
    found = hashlib.sha256(data).hexdigest()
    if found != SHA256[name]:
        raise ValueError(f"{name}: SHA-256 {found} differs from the published one")
    return data


def load() -> pd.DataFrame:
    """One row per subject: sex, age, 12 thresholds, their two-ear means, decade, and the asymmetry flag."""
    d = pd.read_csv(io.BytesIO(fetch("hearing_thresholds.csv")), header=None, names=COLUMNS)
    d["sex"] = d.sex.map({0: "women", 1: "men"})
    for f, m in zip(FREQS, MEAN):
        d[m] = (d[f"R {f:g}"] + d[f"L {f:g}"]) / 2
    d["decade"] = d.age // 10 * 10
    d["asymmetric"] = np.any([(d[f"R {f:g}"] - d[f"L {f:g}"]).abs() > 15 for f in (0.5, 1, 2)], axis=0)
    return d


def ols(X, Y):
    """Ordinary least squares of each column of Y on X: coefficients, standard errors, two-sided p, residual df."""
    inv = np.linalg.inv(X.T @ X)
    b = inv @ X.T @ Y
    df = len(X) - X.shape[1]
    s2 = ((Y - X @ b) ** 2).sum(0) / df
    se = np.sqrt(np.outer(np.diag(inv), s2))
    return b, se, 2 * stats.t.sf(np.abs(b / se), df), df


def measures(d: pd.DataFrame, columns=MEAN) -> dict:
    """The ANCOVA, the per-sex regressions and both slope comparisons, at the six frequencies."""
    Y = d[list(columns)].to_numpy(float)
    age = d.age.to_numpy(float)
    men = (d.sex == "men").to_numpy()
    code = np.where(men, 1.0, 2.0)
    one = np.ones(len(d))
    out = {}
    b, se, p, df = ols(np.column_stack([one, code, age]), Y)
    t = stats.t.ppf(0.975, df)
    out.update(sex=b[1], sex_lo=b[1] - t * se[1], sex_hi=b[1] + t * se[1], sex_p=p[1],
               age=b[2], age_lo=b[2] - t * se[2], age_hi=b[2] + t * se[2], age_p=p[2])
    for name, mask in (("men", men), ("women", ~men)):
        b, se, p, _ = ols(np.column_stack([one, age])[mask], Y[mask])
        out[name], out[name + "_se"], out[name + "_p"] = b[1], se[1], p[1]
    b, se, p, df = ols(np.column_stack([one, men, age, men * age]), Y)
    t = stats.t.ppf(0.975, df)
    out.update(diff=b[3], diff_lo=b[3] - t * se[3], diff_hi=b[3] + t * se[3], diff_p_a=p[3])
    se_b = np.hypot(out["men_se"], out["women_se"])
    out.update(diff_lo_b=b[3] - stats.norm.ppf(0.975) * se_b, diff_hi_b=b[3] + stats.norm.ppf(0.975) * se_b,
               diff_p_b=2 * stats.norm.sf(np.abs(b[3] / se_b)))
    return out


def sex_effect_checks(d: pd.DataFrame) -> dict:
    """The sex coefficient and its p-value under other models: HC3 errors, and age as a factor by decade or by year."""
    Y = d[MEAN].to_numpy(float)
    code = np.where(d.sex == "men", 1.0, 2.0)
    X = np.column_stack([np.ones(len(d)), code, d.age.to_numpy(float)])
    b, _, _, df = ols(X, Y)
    inv = np.linalg.inv(X.T @ X)
    leverage = np.einsum("ij,jk,ik->i", X, inv, X)
    scaled = (Y - X @ b) / (1 - leverage)[:, None]
    se = np.sqrt((((X @ inv)[:, 1] ** 2)[:, None] * scaled ** 2).sum(0))
    out = {"HC3 standard errors": (b[1], 2 * stats.t.sf(np.abs(b[1] / se), df))}
    for name, groups in (("age as a factor, by decade", d.decade), ("age as a factor, by year", d.age)):
        F = np.column_stack([code, pd.get_dummies(groups).to_numpy(float)])
        b, _, p, _ = ols(F, Y)
        out[name] = (b[0], p[0])
    return out


def grade(m: dict, expected: dict) -> dict:
    """The outcome of each claim that rests on `measures`, by its criterion. `expected` holds (value, tolerance)."""
    def near(x, key):
        v = np.array(expected[key], float)
        return np.abs(x - v[:, 0]) <= v[:, 1] + 1e-9

    def absent(p, level):
        n = int((p[LOW] < level).sum())
        return "reproduced" if n == 0 else "partially_reproduced" if n <= 2 else "not_reproduced"

    out = {}
    sex, p = m["sex"][HIGH], m["sex_p"][HIGH]
    full = np.all((sex < 0) & (p < 0.001) & near(sex, "sex"))
    out["table2-sex-effect-high-frequencies"] = (
        "reproduced" if full else "partially_reproduced" if np.any((sex < 0) & (p < 0.05)) else "not_reproduced")
    out["table2-no-sex-effect-low-frequencies (a) p<0.05"] = absent(m["sex_p"], 0.05)
    out["table2-no-sex-effect-low-frequencies (b) p<0.001"] = absent(m["sex_p"], 0.001)
    positive = np.all((m["age"] > 0) & (m["age_p"] < 0.001))
    out["table2-age-effect-all-frequencies"] = (
        "not_reproduced" if not positive else "reproduced" if near(m["age"], "age").all() else "partially_reproduced")
    slopes = np.array([m["men"][0], m["men"][5], m["women"][0], m["women"][5]])
    ok = near(slopes, "slopes")
    out["fig3-rates-of-change"] = ("reproduced" if ok.all() else
                                   "partially_reproduced" if ok.any() and (slopes > 0).all() else "not_reproduced")
    faster = sum(m[s][HIGH].min() > m[s][LOW].max() for s in ("men", "women"))
    out["fig3-faster-change-at-high-frequencies"] = ["not_reproduced", "partially_reproduced", "reproduced"][faster]
    for r in "ab":
        n = int(((m["diff"] > 0) & (m[f"diff_p_{r}"] < 0.05))[HIGH].sum())
        out[f"fig3-men-faster-high-frequencies ({r})"] = ["not_reproduced", "partially_reproduced", "reproduced"][n]
        out[f"fig3-no-slope-difference-low-frequencies ({r})"] = absent(m[f"diff_p_{r}"], 0.05)
    return out


def rng(claim: str, offset: int = 0):
    """The claim's generator (docs/protocol.md, Author, step 3)."""
    return np.random.default_rng(zlib.crc32(f"kim-2010/{claim}".encode()) + offset)


def pools(d: pd.DataFrame) -> list:
    """(row positions, number to draw) for each sex and decade of the paper's Table 1."""
    return [(np.flatnonzero((d.sex == sex) & (d.decade == decade)), n)
            for sex, counts in PAPER_COUNTS.items() for decade, n in counts.items()]


def subsample(d: pd.DataFrame, drawn_from: list, generator) -> pd.DataFrame:
    """Subjects drawn with replacement with the paper's number per sex and decade (`pools`)."""
    return d.iloc[np.concatenate([generator.choice(rows, n) for rows, n in drawn_from])]


def decade_means(d: pd.DataFrame, sex: str, decades) -> np.ndarray:
    """Mean two-ear threshold per frequency and decade, flattened with the decades running fastest."""
    q = d[d.sex == sex]
    values, decade = q[MEAN].to_numpy(), q.decade.to_numpy()
    return np.array([values[decade == k].mean(0) for k in decades]).T.ravel()
