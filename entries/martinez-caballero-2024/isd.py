"""Loading and tests for the intermittent social defeat data of Zenodo record 23646193.

Martinez-Caballero et al. (2024), Pharmaceuticals 17, 1203, doi:10.3390/ph17091203.

The record holds one table, data.csv (one row per mouse, semicolon separated, decimal commas), and
readme.odt, which names its columns. Both are read into memory from the archive and checked against
the MD5 the record lists.

Where the methods come from:

- One-way ANOVA between four groups, mixed ANOVA of treatment by days, Welch's ANOVA in place of the
  classic one when variances are unequal by Levene's test, Bonferroni post-hoc comparisons, and
  Pearson correlations: Methods 4.5, as the claims' criteria give them.
- Type III sums of squares and post-hoc comparisons with the ANOVA's pooled error: SPSS's defaults,
  as the criteria say (the paper used SPSS 29.0.2.0, Methods 4.5).
- Families of the Bonferroni correction: the readings (a) and (b) each criterion names.
- The 33% to 66% rule of place preference: Methods 4.3.6. The session is 15 min (900 s) there. The
  record holds the time in the drug-paired compartment only, so the rule can be applied to that
  compartment alone.
"""

from __future__ import annotations

import hashlib
import io
import re
import zipfile
from itertools import combinations

import fsspec
import numpy as np
import pandas as pd
from scipy import stats

RECORD = "23646193"  # zenodo:23646193/23646193, DOI 10.5281/zenodo.23646193
URL = f"https://zenodo.org/api/records/{RECORD}/files/{{key}}/content"
MD5 = {"data.csv": "9fb8db7152b61ff2d6d557387121b02e",
       "readme.odt": "facae6b96cf435fbff7528253c4be78b"}

GROUPS = {1: "Control", 2: "Vehicle+SD", 3: "7-NI7+SD", 4: "7-NI12+SD"}  # readme.odt
ORDER = list(GROUPS.values())
DEFEATED = ORDER[1:]
SESSION_S = 900.0  # Methods 4.3.6: 15 min


def read_file(key):
    """One file of the record, in memory, checked against its listed MD5."""
    with fsspec.open(URL.format(key=key), block_size=2**20) as f:
        content = f.read()
    digest = hashlib.md5(content).hexdigest()
    if digest != MD5[key]:
        raise ValueError(f"{key}: MD5 {digest} is not the record's {MD5[key]}")
    return content


def load():
    """The table as deposited, one row per mouse; `row` is the row within the group, from 1."""
    df = pd.read_csv(io.BytesIO(read_file("data.csv")), sep=";", decimal=",", encoding="utf-8-sig",
                     na_values=[" "])
    df.insert(1, "group", pd.Categorical(df.GROUP.map(GROUPS), categories=ORDER))
    df.insert(2, "row", df.groupby("GROUP").cumcount() + 1)
    return df


def readme_text():
    """The text of readme.odt, one paragraph per line."""
    xml = zipfile.ZipFile(io.BytesIO(read_file("readme.odt"))).read("content.xml").decode()
    return re.sub(r"<[^>]+>", "", re.sub(r"</text:(p|h)>", "\n", xml)).strip()


def in_33_66(df):
    """Mice whose pre-conditioning time in the drug-paired compartment is 33% to 66% of the session."""
    share = df.PREC / SESSION_S
    return share.between(0.33, 0.66)


def describe(df, column):
    """n, mean, SD and SEM by group."""
    g = df.dropna(subset=[column]).groupby("group", observed=True)[column]
    return pd.DataFrame({"n": g.size(), "mean": g.mean(), "sd": g.std(), "sem": g.sem()})


def _samples(df, column):
    d = df.dropna(subset=[column])
    return {g: d.loc[d.group == g, column].to_numpy() for g in ORDER if (d.group == g).any()}


def anova(df, column):
    """Classic one-way ANOVA: F, degrees of freedom, p, and the pooled error (mse)."""
    s = _samples(df, column)
    n, k = sum(map(len, s.values())), len(s)
    F, p = stats.f_oneway(*s.values())
    sse = sum(((x - x.mean()) ** 2).sum() for x in s.values())
    return {"F": F, "df1": k - 1, "df2": n - k, "p": p, "mse": sse / (n - k)}


def welch(df, column):
    """Welch's one-way ANOVA (Welch 1951)."""
    s = list(_samples(df, column).values())
    k = len(s)
    n = np.array([len(x) for x in s])
    m = np.array([x.mean() for x in s])
    w = n / np.array([x.var(ddof=1) for x in s])
    centre = (w * m).sum() / w.sum()
    lam = (((1 - w / w.sum()) ** 2) / (n - 1)).sum()
    F = ((w * (m - centre) ** 2).sum() / (k - 1)) / (1 + 2 * (k - 2) / (k**2 - 1) * lam)
    df2 = (k**2 - 1) / (3 * lam)
    return {"F": F, "df1": k - 1, "df2": df2, "p": stats.f.sf(F, k - 1, df2)}


def levene(df, column, center="mean"):
    """p of Levene's test, centred on the group mean (SPSS's first output) or median."""
    return stats.levene(*_samples(df, column).values(), center=center).pvalue


def posthoc(df, column, reference):
    """All pairs, pooled-error t, with p uncorrected, for (a) every pair and (b) pairs with `reference`.

    `diff` is the first group's mean minus the second's; pairs with `reference` have it second.
    `p_b` is given only for the pairs of family (b).
    """
    a, s = anova(df, column), _samples(df, column)
    pairs = [(y, x) if x == reference else (x, y) for x, y in combinations(s, 2)]
    rows = []
    for x, y in pairs:
        diff = s[x].mean() - s[y].mean()
        t = diff / np.sqrt(a["mse"] * (1 / len(s[x]) + 1 / len(s[y])))
        p = 2 * stats.t.sf(abs(t), a["df2"])
        rows.append({"pair": f"{x} - {y}", "diff": diff, "t": t, "p_unc": p,
                     "p_a": min(1, p * len(pairs)),
                     "p_b": min(1, p * (len(s) - 1)) if y == reference else np.nan})
    return pd.DataFrame(rows).set_index("pair")


def mixed(df, first, second):
    """Mixed ANOVA, treatment between mice and two days within mice, type III sums of squares.

    With two days the treatment effect is the one-way ANOVA of each mouse's mean, the interaction
    the one-way ANOVA of its difference (second - first), and the days effect the test that the
    unweighted mean over groups of that difference is zero. Mice need both values.
    Returns the table, and the data with columns `mean` and `diff`.
    """
    d = df.dropna(subset=[first, second]).copy()
    d["mean"], d["diff"] = (d[first] + d[second]) / 2, d[second] - d[first]
    between, inter = anova(d, "mean"), anova(d, "diff")
    s = list(_samples(d, "diff").values())
    k = len(s)
    est = np.mean([x.mean() for x in s])
    F = est**2 / (inter["mse"] * sum(1 / len(x) for x in s) / k**2)
    rows = {"days": {"F": F, "df1": 1, "df2": inter["df2"], "p": stats.f.sf(F, 1, inter["df2"])},
            "treatment": between, "days x treatment": inter}
    return pd.DataFrame(rows).T[["F", "df1", "df2", "p"]], d


def within_group_change(d):
    """Change (second - first) in each group of `mixed`'s data, under the three readings of the
    criterion of fig4a-cpp-only-vehicle-defeated: (a) the ANOVA's pooled within-mouse error, (b) the
    same times the number of groups, (c) a paired t-test times the number of groups."""
    mse, s = anova(d, "diff"), _samples(d, "diff")
    rows = {}
    for g, x in s.items():
        t = x.mean() / np.sqrt(mse["mse"] / len(x))
        p = 2 * stats.t.sf(abs(t), mse["df2"])
        rows[g] = {"n": len(x), "change": x.mean(), "p_a": p, "p_b": min(1, p * len(s)),
                   "p_c": min(1, stats.ttest_1samp(x, 0).pvalue * len(s))}
    return pd.DataFrame(rows).T


def correlate(df, x, y):
    """Pearson correlation over the mice with both values: r, p, n, and Spearman's for comparison."""
    d = df[[x, y]].dropna()
    r, p = stats.pearsonr(d[x], d[y])
    rho, p_rho = stats.spearmanr(d[x], d[y])
    return {"x": x, "y": y, "n": len(d), "r": r, "p": p, "spearman": rho, "p_spearman": p_rho}


def correlations(df, pairs):
    """`correlate` for a list of column pairs."""
    return pd.DataFrame([correlate(df, x, y) for x, y in pairs])


def games_howell(df, column, reference):
    """Games-Howell comparisons with `reference` (separate variances, studentized range over all
    groups). Not named by the paper: a variant, to compare with the levels it prints."""
    s = _samples(df, column)
    y, rows = s[reference], {}
    for g, x in s.items():
        if g == reference:
            continue
        a, b = x.var(ddof=1) / len(x), y.var(ddof=1) / len(y)
        t = (x.mean() - y.mean()) / np.sqrt(a + b)
        dof = (a + b) ** 2 / (a**2 / (len(x) - 1) + b**2 / (len(y) - 1))
        rows[g] = stats.studentized_range.sf(abs(t) * np.sqrt(2), len(s), dof)
    return pd.Series(rows)
