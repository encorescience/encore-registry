"""Behaviour, hormone and histology tables of Linde et al. 2025, from two figshare deposits by its authors.

- figshare 33752629 version 2 (raw data of the paper, one workbook, one sheet per figure of the version of record);
- figshare 29432525 version 1 (trials of the evidence accumulation task), to which that workbook points.

Both are streamed into memory; nothing is written to disk. The tests are those of the preprint's legends
(doi:10.1101/2025.11.18.689032). The preprint names neither deposit; the version of record
(doi:10.1038/s42003-026-11079-x, Data availability) names the first.
"""
import hashlib
import io
import warnings

import fsspec
import numpy as np
import openpyxl
import pandas as pd
import requests
import scipy.stats as ss
import statsmodels.api as sm
import statsmodels.formula.api as smf
from openpyxl.utils import column_index_from_string

warnings.filterwarnings("ignore")
WORKBOOK, TASK = ("33752629", 2), ("29432525", 1)


def fetch(article, version):
    a = requests.get(f"https://api.figshare.com/v2/articles/{article}/versions/{version}", timeout=60).json()
    f = a["files"][0]
    with fsspec.open(f"https://ndownloader.figshare.com/files/{f['id']}", block_size=2**20) as h:
        raw = h.read()
    assert hashlib.md5(raw).hexdigest() == f["computed_md5"]
    print(f"figshare {article} version {a['version']} ({a['published_date'][:10]}): {a['title']} | {f['name']}, id {f['id']}, MD5 {f['computed_md5']}")
    return openpyxl.load_workbook(io.BytesIO(raw), read_only=True, data_only=True)


class Workbook:
    """The raw-data workbook; `table` cuts one table out of a sheet by its columns and its header row."""

    def __init__(self):
        book = fetch(*WORKBOOK)
        self.sheets = {s.title: [list(r) for r in s.iter_rows(values_only=True)] for s in book.worksheets}

    def sheet(self, start):
        return next(v for k, v in self.sheets.items() if k.startswith(start))

    def header(self, start, first, last, header=3):
        """The workbook's own column names, which `table` replaces with short ones."""
        a, b = column_index_from_string(first) - 1, column_index_from_string(last)
        return (self.sheet(start)[header - 1] + [None] * b)[a:b]

    def table(self, start, first, last, names=None, header=3):
        a, b = column_index_from_string(first) - 1, column_index_from_string(last)
        rows = [(r + [None] * b)[a:b] for r in self.sheet(start)[header - 1:]]
        out = []
        for r in rows[1:]:
            if all(x is None for x in r):
                break
            out.append(r)
        return pd.DataFrame(out, columns=names or rows[0]).infer_objects()


def load_task():
    """The columns of the task table the analysis uses, read row by row (220,484 trials; about a minute)."""
    rows = fetch(*TASK).worksheets[0].iter_rows(values_only=True)
    head = list(next(rows))
    use = ["mouse_id", "date_time", "Response_left", "target_side_left", "Rewarded", "auto_reward", "modality", "optogenetic_target",
           "optogenetic_trial_left", "optogenetic_trial_right", "cue_left_right_difference", "detection_trial", "n_distractors"]
    at = [head.index(c) for c in use]
    T = pd.DataFrame([[r[i] for i in at] for r in rows], columns=use)
    for c in use[2:]:
        if c not in ("optogenetic_target", "Rewarded", "detection_trial"):
            T[c] = T[c].astype(int)
    T["mouse_id"] = T.mouse_id.astype(str)
    T["correct"] = (T.Response_left == T.target_side_left).astype(float)
    T["laser"] = (T.optogenetic_trial_left > 0) | (T.optogenetic_trial_right > 0)
    return T, head


def two(a, b):
    """Two groups, by the tests the Methods name (Student's t and Wilcoxon rank-sum, two-sided)."""
    a, b = (np.asarray(x, float) for x in (a, b))
    a, b = a[~np.isnan(a)], b[~np.isnan(b)]
    return {"n Ctrl": len(a), "n KO": len(b), "mean Ctrl": a.mean(), "mean KO": b.mean(), "median Ctrl": np.median(a), "median KO": np.median(b),
            "t-test p": ss.ttest_ind(a, b)[1], "rank-sum p": ss.ranksums(a, b)[1]}


def split(d, value, group="g", ctrl="Ctrl", ko="KO"):
    return two(d[d[group] == ctrl][value], d[d[group] == ko][value])


def show(rows):
    print(pd.DataFrame(rows).T.to_string(float_format=lambda x: f"{x:.4g}"))


def anova(formula, d, typ=2):
    return sm.stats.anova_lm(smf.ols(formula, d).fit(), typ=typ)


def repeated_anova(d, value, group="g", subject="id", within="day"):
    """Two-way ANOVA with one between factor and one repeated factor, balanced; p for group, within, interaction."""
    t = d.pivot_table(index=[group, subject], columns=within, values=value)
    Y, g = t.values, t.index.get_level_values(0).values
    n, k = Y.shape
    grand, mean = Y.mean(), Y.mean(1)
    size = {a: (g == a).sum() for a in np.unique(g)}
    s_group = sum(k * m * (mean[g == a].mean() - grand) ** 2 for a, m in size.items())
    s_subject = k * ((mean - grand) ** 2).sum() - s_group
    s_within = n * ((Y.mean(0) - grand) ** 2).sum()
    s_cells = sum(m * ((Y[g == a].mean(0) - grand) ** 2).sum() for a, m in size.items())
    s_error = ((Y - grand) ** 2).sum() - k * ((mean - grand) ** 2).sum() - s_within - (s_cells - s_group - s_within)
    d1, d2 = n - len(size), (n - len(size)) * (k - 1)
    f = lambda s, d, e, de: ss.f.sf((s / d) / (e / de), d, de)  # noqa: E731
    return {"genotype p": f(s_group, len(size) - 1, s_subject, d1), "day p": f(s_within, k - 1, s_error, d2),
            "genotype x day p": f(s_cells - s_group - s_within, (len(size) - 1) * (k - 1), s_error, d2)}, t.groupby(level=0).mean()
