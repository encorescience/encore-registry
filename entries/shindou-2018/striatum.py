"""Loading and tests for Figshare item 6121766, version 1 (Shindou et al. 2018, doi:10.1111/ejn.13921).

The item is four Excel workbooks laid out by hand, with the authors' pasted SPSS output beside the values.
`Item` streams them into memory and checks their MD5. Cell ranges below point at the per-cell values, never at the
pasted statistics.

Where the methods come from
- Change in EPSP (M1), paired t-test (M2), independent samples t-test with equal variances (M3): the claims file,
  from the paper's "Experimental design and statistical analysis".
- The averaging window of M1, 10 to 20 min after the end of pairing, is taken to be the block the sheets call "20-30 min
  period". Pairing lasts 10 min (60 pairings at 10 s, "Synaptic plasticity"), so 20-30 min counted from its start is 10
  to 20 min after its end. That the labels count from the start of pairing is an assumption. No sheet says so. The
  trials of the D2 pre-post group, whose window has no label, show that the authors averaged 10.3 to 20.3 min of the
  block after pairing in that group; they do not show what a label means in another sheet.
- The item gives EPSPs as percent of baseline, never in mV.
"""

import functools
import hashlib
import io
import re
import warnings
import zipfile

import fsspec
import numpy as np
import openpyxl
import pandas as pd
from scipy import stats

DATASET, VERSION = "6121766", "1"
DOI = "10.6084/m9.figshare.6121766.v1"
FILES = {  # short name: (file name, Figshare file id, MD5 from the version's file list)
    "fig12": ("data analysis for Fig1 and Fig2.xlsx", 11034563, "9bee8157cad1dc6c2b36de8911520365"),
    "fig3": ("data analysis for Fig3.xlsx", 11034566, "055b28a6e26f6e3be2ec61a52be0e997"),
    "fig4": ("data analysis for Fig4.xlsx", 11034572, "2792f4c7d4c4be1cfee81cc1f4ee4054"),
    "fig5": ("Data analhysis for Fig5.xlsx", 11034575, "0c5a79754e4141a961f8517cc75c9a7c"),
}

# Per-cell baseline and after-pairing EPSPs (% of baseline): workbook, sheet, baseline range, after range, window as
# the sheet labels it. The first entry of a group is its main window; the others are variants.
GROUPS = {
    "D1 pre-post": ("fig12", "D1 pre-post n=10", None, "B51:B60", "not labelled"),
    "D2 pre-post": ("fig12", "D2 pre-post n=6", None, "B96:B101", "not labelled"),
    "D1 post-pre": ("fig12", "D1 post-pre n=8", "A5:A12", "B5:B12", "not labelled"),
    "D2 post-pre": ("fig12", "D2 post-pre n=6", "B7:B12", "D7:D12", "20-30 min"),
    "nimo": ("fig3", "pre-post nimo D1 n=8", "B12:B19", "C12:C19", "20-30 min"),
    "APV": ("fig3", "pre-post APV D1 n=8", "B11:B18", "C11:C18", "20-30 min"),
    "SKF": ("fig3", "pre-post SKF81297 D1 n=7", "B13:B19", "C13:C19", "20-30 min"),
    "SKF 18-28": ("fig3", "pre-post SKF81297 D1 n=7", "B13:B19", "E13:E19", "18-28 min"),
    "SKF+nimo": ("fig3", "pre-post nimo SKF D1", "C13:C19", "D13:D19", "not labelled"),
    "SKF+nimo+APV": ("fig3", "SKF nimo APV", "C14:C18", "D14:D18", "not labelled"),
    "SKF+nimo+NAS": ("fig3", "SKF nimo NAS", "B37:B43", "C37:C43", "15-25 min"),
    "SKF+nimo+NAS 11-20": ("fig3", "SKF nimo NAS", "B29:H29", "B4:H4", "11-20 min"),
}
# The groups of the sheet "FIg 3D summary", averaged over 12 to 15 min by the names of its SPSS variables.
SUMMARY_3D = {"SKF+nimo+APV": "C8:C11", "SKF+nimo+NAS": "E8:E14", "SKF+nimo": "G8:G14", "SKF": "I8:I14",
              "nimo": "K8:K16", "D1 pre-post": "M8:M17"}
# Dopamine uncaged with nimodipine, and the control group beside it (sheet "fig 4 multiple t-tests").
UNCAGING = {"-2 s": "B2:B6", "0 s": "D2:D5", "+2 s": "F2:F8", "+4 s": "H2:H5", "control": "K2:K7"}


@functools.cache
def content(short):
    """One file's bytes, streamed into memory the first time they are asked for; stops if the MD5 is not the version's."""
    name, file_id, md5 = FILES[short]
    with fsspec.open(f"https://ndownloader.figshare.com/files/{file_id}", block_size=2**20) as f:
        data = f.read()
    found = hashlib.md5(data).hexdigest()
    if found != md5:
        raise ValueError(f"{name}: MD5 {found} is not the version's {md5}")
    return data


@functools.cache
def workbook(short):
    """One workbook, with the values its formulas last gave."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")  # openpyxl warns of a formatting extension it does not keep
        return openpyxl.load_workbook(io.BytesIO(content(short)), data_only=True)


def embedded(short):
    """Pictures, charts and embedded files inside a workbook: (path in the package, size in bytes)."""
    parts = zipfile.ZipFile(io.BytesIO(content(short))).infolist()
    return [(p.filename, p.file_size) for p in parts if re.search(r"xl/(media|charts/chart|embeddings|externalLinks/ext)", p.filename)]


def chart_ranges(short):
    """The cell ranges each chart of a workbook plots; "[1]" before a sheet name means another workbook."""
    z = zipfile.ZipFile(io.BytesIO(content(short)))
    return {n: list(dict.fromkeys(re.findall(r"<(?:c:)?f>(.*?)</", z.read(n).decode())))
            for n in z.namelist() if re.search(r"xl/charts/chart\d+\.xml$", n)}


def linked_values(short):
    """The numbers a workbook keeps from the workbooks it links to: cell of the linked sheet to value."""
    z = zipfile.ZipFile(io.BytesIO(content(short)))
    text = "".join(z.read(n).decode() for n in z.namelist() if re.search(r"xl/externalLinks/externalLink\d+\.xml$", n))
    return {cell: float(v) for cell, v in re.findall(r'<cell r="(\w+)"><v>(.*?)</v>', text)}


def find_text(short, word):
    """Text cells of a workbook that contain a word, in any case: (sheet, cell, text)."""
    return [(s.title, c.coordinate, c.value) for s in workbook(short) for row in s.iter_rows() for c in row
            if isinstance(c.value, str) and word.lower() in c.value.lower()]


def lost_references():
    """Cells of the four workbooks that show "#REF!": (workbook, sheet, cell)."""
    return [(short, sheet, cell) for short in FILES for sheet, cell, _ in find_text(short, "#REF!")]


def time_labels():
    """Text cells that hold a range of minutes or seconds, such as "20-30 min period": (workbook, sheet) to cells."""
    return {(short, s.title): [f"{c.coordinate} {c.value!r}" for row in s.iter_rows() for c in row if isinstance(c.value, str)
                               and re.search(r"\d\s*[-_]\s*\d+\s*(min|sec)", c.value)] for short in FILES for s in workbook(short)}


def numeric_blocks(sheet):
    """Every run of rows that hold numbers in a sheet: (range, count of numbers, smallest, largest)."""
    blocks, rows = [], []
    for row in [*sheet.iter_rows(), ()]:
        cells = [c for c in row if isinstance(c.value, (int, float))]
        if cells:
            rows += cells
        elif rows:
            first, last = min(rows, key=lambda c: c.column).column_letter, max(rows, key=lambda c: c.column).column_letter
            values = [c.value for c in rows]
            blocks.append((f"{first}{rows[0].row}:{last}{rows[-1].row}", len(rows), min(values), max(values)))
            rows = []
    return blocks


class Item:
    """The four workbooks; each is read from Figshare when first used."""

    def raw(self, book, sheet, cells):
        """The cells of a range as they are, in row order."""
        found = workbook(book)[sheet][cells]
        found = found if isinstance(found, tuple) else ((found,),)
        return [c.value for row in found for c in row]

    def values(self, book, sheet, cells):
        """The numbers of a range, in row order; anything else is NaN."""
        return np.array([v if isinstance(v, (int, float)) else np.nan for v in self.raw(book, sheet, cells)], float)

    def group(self, name):
        """One row per cell: baseline and after-pairing EPSP, in percent as deposited. Cells without both are dropped."""
        book, sheet, before, after, _ = GROUPS[name]
        if name == "D1 pre-post":    # one row of five baseline averages per cell
            baseline = np.array([np.nanmean(self.values(book, sheet, f"D{r}:H{r}")) for r in range(1, 11)])
        elif name == "D2 pre-post":  # 15 baseline trials per cell, one column each
            baseline = np.array([np.nanmean(self.values(book, sheet, f"{c}1:{c}15")) for c in "ACEGIK"])
        else:
            baseline = self.values(book, sheet, before)
        return pd.DataFrame({"baseline": baseline, "after": self.values(book, sheet, after)}).dropna().reset_index(drop=True)

    def summary_3d(self, name):
        """Per-cell EPSP (% of baseline) of the Figure 3d summary sheet, 12-15 min window."""
        return self.values("fig3", "FIg 3D summary", SUMMARY_3D[name])

    def uncaging(self, name):
        """Per-cell EPSP (% of baseline) with dopamine uncaged at a time from pairing, or the control group."""
        return self.values("fig4", "fig 4 multiple t-tests", UNCAGING[name])


def sem(x):
    x = np.asarray(x, float)
    return x.std(ddof=1) / np.sqrt(len(x))


def change(g):
    """M1, one value per cell: percent change on the item's own normalisation (100 = baseline).

    This is how the paper's printed means are obtained for every group but NAS, whose printed mean is after minus own
    baseline. `change_ratio` takes each cell's own baseline instead, and the notebook shows both.
    """
    return g["after"].to_numpy() - 100


def change_ratio(g):
    """M1 with each cell divided by its deposited baseline average, which is near 100 but not equal to it."""
    return (g["after"] / g["baseline"] * 100 - 100).to_numpy()


def paired(g):
    """M2: after minus baseline, with t, df, P and the 95% confidence interval of the mean difference."""
    r = stats.ttest_rel(g["after"], g["baseline"])
    ci = r.confidence_interval()
    return dict(t=r.statistic, df=int(r.df), p=r.pvalue, diff=(g["after"] - g["baseline"]).mean(), lo=ci.low, hi=ci.high)


def against_100(x):
    """O1 b: percent values against 100."""
    r = stats.ttest_1samp(np.asarray(x, float), 100)
    return dict(t=r.statistic, df=int(r.df), p=r.pvalue, diff=np.mean(x) - 100, lo=r.confidence_interval().low - 100,
                hi=r.confidence_interval().high - 100)


def between(a, b):
    """M3: a minus b, two-sided Student's t-test with equal variances."""
    r = stats.ttest_ind(a, b)
    ci = r.confidence_interval()
    return dict(t=r.statistic, df=int(r.df), p=r.pvalue, diff=np.mean(a) - np.mean(b), lo=ci.low, hi=ci.high)


def line(label, r):
    """One printed line for a test result."""
    return (f"{label:<52} t({r['df']}) = {r['t']:7.3f}  P = {r['p']:.3g}  difference {r['diff']:.2f} "
            f"[95% CI {r['lo']:.2f}, {r['hi']:.2f}]")


def within(value, expected, tolerance):
    return bool(abs(value - expected) <= tolerance)


def report(g, expected=None, tolerance=None):
    """Print one group's change under both normalisations and its within-cell tests under both runnable readings."""
    c, r = change(g), change_ratio(g)
    print(f"n = {len(g)}; percent change per cell: {np.round(c, 1).tolist()}")
    print(f"change (after - 100):          {c.mean():.2f} +/- {sem(c):.2f}%")
    print(f"change (after / own baseline): {r.mean():.2f} +/- {sem(r):.2f}%")
    if expected is not None:
        print(f"paper {expected} +/- {tolerance}; within tolerance: {within(c.mean(), expected, tolerance)} "
              f"(after / own baseline: {within(r.mean(), expected, tolerance)})")
    print(line("paired t-test, after against baseline average", paired(g)))
    print(line("variant (O1 b), after against 100%", against_100(g["after"])))


def rm_anova(x):
    """Repeated measures ANOVA of an array cells x times: the multivariate test (Hotelling) and the univariate one."""
    x = np.asarray(x, float)
    n, k = x.shape
    d = x[:, 1:] - x[:, :1]
    t2 = n * d.mean(0) @ np.linalg.solve(np.cov(d.T), d.mean(0))
    f = t2 * (n - k + 1) / ((n - 1) * (k - 1))
    multi = dict(F=f, df=(k - 1, n - k + 1), p=stats.f.sf(f, k - 1, n - k + 1))
    ss_t = n * ((x.mean(0) - x.mean()) ** 2).sum()
    ss_e = ((x - x.mean(0) - x.mean(1, keepdims=True) + x.mean()) ** 2).sum()
    f = (ss_t / (k - 1)) / (ss_e / ((n - 1) * (k - 1)))
    uni = dict(F=f, df=(k - 1, (n - 1) * (k - 1)), p=stats.f.sf(f, k - 1, (n - 1) * (k - 1)))
    return multi, uni
