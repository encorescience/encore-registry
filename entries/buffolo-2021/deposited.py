"""Loading and tests for the deposited values of Buffolo et al. (2021), Zenodo record 17805854.

Buffolo, Petrosino, Albini et al. (2021), Cell Death & Disease 12:180, doi:10.1038/s41419-021-03465-6.

The record holds one Excel workbook of three sheets. It is read from Zenodo into memory, its MD5 is
checked against the record's, and nothing is written to disk.

Where the choices come from:

- Which column is which panel is not in the paper. `COLUMNS` gives the mapping used, from the
  sheets' titles and headings (the notebook's data check says why for each).
- That the values headed only "VGLUT puncta" are the VGLUT1/Homer1 double-positive boutons of Figure 6b is an
  assumption: no other panel has these four groups and this marker.
- Two groups: the Student's t test and the Mann-Whitney test, exact and by normal approximation, are
  the readings the claims' criteria name. The rule that picks one (t when the Kolmogorov-Smirnov test
  finds both groups normal) is in the paper's Methods, "Statistical analysis". Its form is open, so
  the plain test with the sample's mean and SD and the Lilliefors correction are both run.
- Four groups: two-way ANOVA with Bonferroni's tests (Figure 6 legend). The comparisons use the
  ANOVA's residual variance, as Bonferroni's tests after an ANOVA do (standard form). The three
  families are those of the criteria. The uncorrected p is a lower bound for any family.
- The exact Mann-Whitney p is conditional on the observed ties (midranks), computed by counting.
- Four groups that are not normal: the Methods call for Kruskal-Wallis and Dunn's tests ("For datasets
  of non-normal distribution, Mann-Whitney U test or Kruskal-Wallis/Dunn's tests were used"). They are
  run beside the ANOVA that the legend and the criteria name.
- `compare(..., block=True)` adds the normalisation block as a factor. The paper has no such term; it is
  a variant that shows how much the result depends on the differences between blocks.
- `STEPS` and `BCAT_STEPS`: the steps of the VGLUT and nuclear beta-catenin values in each block, as
  exact fractions. They are not in the record or the paper. They were found by looking at the data, and
  the notebook checks them on every value. They feed variants and findings, and decide no outcome.
"""

from __future__ import annotations

import hashlib
import io
from fractions import Fraction
from urllib.parse import quote

import fsspec
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.diagnostic import lilliefors

RECORD = "17805854"   # the only version of the deposit; its record id is its version
KEY = "Buffolo et al, 2021 Cell Death Dis - deposited data.xlsx"
MD5 = "438883e9eef6813bde3f38e845a74575"
URL = f"https://zenodo.org/api/records/{RECORD}/files/{quote(KEY)}/content"

# measure: (sheet number, {group: column letter})
COLUMNS = {
    "REST protein, T cell supernatant": (0, {"NS": "B", "Stim": "C"}),
    "nuclear beta-catenin, T cell supernatant": (0, {"NS": "D", "Stim": "E"}),
    "REST mRNA, IL-1b 24 h": (1, {"Veh": "B", "IL-1b": "C"}),
    "REST protein, IL-1b 24 h": (1, {"Veh": "D", "IL-1b": "E"}),
    "VGLUT puncta": (2, {"dCre Veh": "B", "dCre IL-1b": "C", "Cre Veh": "D", "Cre IL-1b": "E"}),
}
FIRST_ROW = 3   # values start in spreadsheet row 3, under the two heading rows

GROUPS = ["dCre Veh", "dCre IL-1b", "Cre Veh", "Cre IL-1b"]
FAMILIES = {   # the readings of the criteria
    "(a) all six pairs": 6,
    "(b) the three the text discusses": 3,
    "(c) two within the factor": 2,
}
STEPS = {1: Fraction(8, 23), 2: Fraction(1, 11), 3: Fraction(9, 19)}
BCAT_STEPS = {1: Fraction(6, 551), 2: Fraction(20, 2234)}   # controls per block / sum of their whole numbers


def load() -> dict[str, pd.DataFrame]:
    """The workbook's sheets as raw tables, indexed by spreadsheet row and column letter."""
    with fsspec.open(URL, block_size=2**20) as f:
        raw = f.read()
    found = hashlib.md5(raw).hexdigest()
    if found != MD5:
        raise ValueError(f"MD5 {found}, expected {MD5}")
    sheets = pd.read_excel(io.BytesIO(raw), sheet_name=None, header=None)
    for t in sheets.values():
        t.index = np.arange(1, len(t) + 1)
        t.columns = [chr(ord("A") + i) for i in range(t.shape[1])]
    return sheets


def groups(sheets: dict[str, pd.DataFrame], measure: str) -> dict[str, pd.Series]:
    """The values of a measure by group, indexed by spreadsheet row; blank cells are left out."""
    number, cols = COLUMNS[measure]
    table = list(sheets.values())[number]
    return {g: table.loc[FIRST_ROW:, c].dropna().astype(float) for g, c in cols.items()}


def exact_mann_whitney(x, y) -> float:
    """Two-sided exact p of the rank sum, given the ties: P(|W - E W| >= observed) over all splits."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ranks = np.rint(2 * stats.rankdata(np.concatenate([x, y]))).astype(int)   # doubled midranks are whole
    n, total = len(x), int(ranks.sum())
    ways = [[0] * (total + 1) for _ in range(n + 1)]   # ways[k][s]: subsets of size k with rank sum s
    ways[0][0] = 1
    for r in ranks:
        for k in range(n, 0, -1):
            below, here = ways[k - 1], ways[k]
            for s in range(total, r - 1, -1):
                if below[s - r]:
                    here[s] += below[s - r]
    centre = n * total / len(ranks)
    seen = abs(ranks[:n].sum() - centre)
    hits = sum(w for s, w in enumerate(ways[n]) if abs(s - centre) >= seen - 1e-9)
    return hits / sum(ways[n])


def normality(x) -> dict[str, float]:
    x = np.asarray(x, float)
    z = (x - x.mean()) / x.std(ddof=1)
    return {"KS p, plain": stats.kstest(z, "norm").pvalue, "KS p, Lilliefors": lilliefors(x)[1]}


def two_group(control, treated) -> dict[str, float]:
    """Difference of means (treated minus control), its 95% CI, and every reading of the test."""
    c, t = np.asarray(control, float), np.asarray(treated, float)
    test = stats.ttest_ind(t, c)
    ci = test.confidence_interval(0.95)
    return {
        "n control": len(c), "n treated": len(t), "mean control": c.mean(), "mean treated": t.mean(),
        "difference": t.mean() - c.mean(), "CI low": ci.low, "CI high": ci.high,
        "t": test.statistic, "p, Student t": test.pvalue,
        "p, Mann-Whitney exact": exact_mann_whitney(c, t),
        "p, Mann-Whitney normal": stats.mannwhitneyu(t, c, method="asymptotic", use_continuity=False).pvalue,
        "p, Mann-Whitney normal, continuity": stats.mannwhitneyu(t, c, method="asymptotic").pvalue,
    }


def long_table(by_group: dict[str, pd.Series]) -> pd.DataFrame:
    """One row per value, with its group, virus, treatment and spreadsheet row."""
    out = pd.concat([pd.DataFrame({"y": s.to_numpy(), "row": s.index, "group": g}) for g, s in by_group.items()],
                    ignore_index=True)
    out[["virus", "treatment"]] = out["group"].str.split(" ", n=1, expand=True)
    return out


def two_way(table: pd.DataFrame, block: bool = False):
    """The fitted two-way ANOVA (virus by treatment, sum contrasts) and its table with type III sums of
    squares; with `block`, the block of the sheet is added as a factor."""
    formula = "y ~ C(virus, Sum) * C(treatment, Sum)" + (" + C(block, Sum)" if block else "")
    fit = smf.ols(formula, table).fit()
    return fit, sm.stats.anova_lm(fit, typ=3)


def compare(table: pd.DataFrame, a: str, b: str, block: bool = False) -> dict[str, float]:
    """Group b minus group a on the ANOVA's residual variance: difference, 95% CI, uncorrected p, and the
    Bonferroni p of each family. With `block`, the difference is adjusted for the block of the sheet."""
    fit = smf.ols("y ~ 0 + C(group)" + (" + C(block, Sum)" if block else ""), table).fit()   # two_way's fit, by group
    x, y = table.y[table.group == a], table.y[table.group == b]
    test = fit.t_test(f"C(group)[{b}] - C(group)[{a}] = 0")
    low, high = test.conf_int()[0]
    p = float(test.pvalue)
    return {"mean a": x.mean(), "mean b": y.mean(), "difference": test.effect.item(), "CI low": low, "CI high": high,
            "uncorrected p": p, **{k: min(1.0, m * p) for k, m in FAMILIES.items()}}


def dunn(table: pd.DataFrame, a: str, b: str) -> float:
    """Uncorrected two-sided p of Dunn's test for two groups, with the tie correction."""
    r = pd.Series(stats.rankdata(table.y), index=table.index)
    n = len(r)
    ties = table.y.value_counts()
    var = n * (n + 1) / 12 - (ties**3 - ties).sum() / (12 * (n - 1))
    x, y = r[table.group == a], r[table.group == b]
    return 2 * stats.norm.sf(abs(y.mean() - x.mean()) / np.sqrt(var * (1 / len(x) + 1 / len(y))))


def blocks_of(value: float) -> list[int]:
    """The blocks of the VGLUT sheet whose step divides a value into a whole number."""
    return [b for b, s in STEPS.items() if abs(value / float(s) - round(value / float(s))) < 1e-6]


def add_blocks(table: pd.DataFrame, unsettled: int = 2) -> pd.DataFrame:
    """Block and whole-number count per value. A zero fits every block and takes that of its nearest
    nonzero neighbours in the column; two zeros of the dCre IL-1b column (rows 18 and 19) lie between
    blocks 2 and 3 and take `unsettled`."""
    out = table.copy()
    out["block"] = [blocks_of(v)[0] if v > 0 else np.nan for v in out.y]
    for i in out.index[out.block.isna()]:
        near = out[(out.group == out.group[i]) & out.block.notna()]
        before, after = near[near.row < out.row[i]], near[near.row > out.row[i]]
        fits = {before.block.iloc[-1] if len(before) else after.block.iloc[0],
                after.block.iloc[0] if len(after) else before.block.iloc[-1]}
        if out.row[i] in (4,) and len(before):   # row 4 follows a block 1 value directly, blanks come after it
            fits = {before.block.iloc[-1]}
        out.loc[i, "block"] = fits.pop() if len(fits) == 1 else unsettled
    out["block"] = out.block.astype(int)
    out["count"] = [round(v / float(STEPS[b])) for v, b in zip(out.y, out.block)]
    return out
