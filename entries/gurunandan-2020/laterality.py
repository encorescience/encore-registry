"""Loading and measures for OPENNEURO:ds003542 and OPENNEURO:ds003545 (Gurunandan et al. 2020).

Files are read into memory from the pinned snapshots; nothing is written to disk.

Where each choice comes from:

- The laterality indices (LIs) are the authors' own, in derivatives/JNeuro_LI_data_experiment*.xlsx
  (claims file, block LI: deposited LIs are the paper's own measure).
- Which LIs are left out: derivatives/README of both datasets, "Outlier values (>2SD) are marked in
  yellow. These were excluded from analyses and figures." The paper does not mention this. The
  selections of `select` are the ways it can be read.
- `mann_whitney`, `signed_rank`, `cohen_q`, `ldi`, `jdd`, `distances`, `manova`: the claims file's
  blocks MODTEST, CORR, LDI, JDD, SEPARATION and MANOVA, which cite the paper's Methods and Results.
- `ats`: reading (b) of block MANOVA, an ANOVA-type statistic with approximated degrees of freedom.
  The formula is the two-sample statistic of Brunner, Dette and Munk with estimated degrees of
  freedom, on the values or on their ranks. The paper names no such test; this is an assumption
  about what its fractional degrees of freedom mean.
- `robust_scatter`: reading (b) of block JDD, "a robust multivariate t fit, the default of common
  plotting software". That software is ggplot2's stat_ellipse, which calls cov.trob of the R package
  MASS with its defaults (5 degrees of freedom, at most 25 iterations, stop when no weight changes by
  0.01). The function follows the source of cov.trob (github.com/cran/MASS, R/cov.trob.R), including
  that the scatter is taken about the centre of the last iteration but one. A smaller `tolerance` and
  more `iterations` give the fully converged fit, which is shown as a variant.
"""

import io
import json
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import openpyxl
import pandas as pd
from scipy import stats

VERSION = "1.0.0"
EXPERIMENTS = {"I": "ds003542", "II": "ds003545"}
LEVELS = {"I": ("Basic", "Advanced"), "II": ("Before", "After")}
MODALITIES = ("Reading", "Speech", "Production")
SELECTIONS = {
    "marked": "yellow values out (derivatives/README)",
    "marked+rule": "yellow values out, and any other value beyond 2 SD of its cell",
    "rule": "only values beyond 2 SD of their cell out, whatever the marks",
    "all": "every deposited value kept",
    "final": "yellow values out, and only the subjects of the paper's final sample",
}


def _open(request, tries=6):
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=60) as reply:
                return reply.read()
        except OSError:
            if attempt == tries - 1:
                raise
            time.sleep(2 ** attempt)


def list_files(dataset):
    """Files of the pinned snapshot, as a table with filename, size, id and url."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size directory id urls } } }' % (dataset, VERSION))
    request = urllib.request.Request(
        "https://openneuro.org/crn/graphql", data=json.dumps({"query": query}).encode(),
        headers={"Content-Type": "application/json", "User-Agent": "python-urllib"})
    files = json.loads(_open(request))["data"]["snapshot"]["files"]
    table = pd.DataFrame([f for f in files if not f["directory"]])
    table["url"] = [u[0] for u in table.urls]
    return table.set_index("filename")[["size", "id", "url"]]


def read_bytes(files, name):
    return _open(urllib.parse.quote(files.url[name], safe=":/?&=%"))


def read_tsv(files, name):
    table = pd.read_csv(io.BytesIO(read_bytes(files, name)), sep="\t")
    for column in table.columns:
        if table[column].dtype == object or str(table[column].dtype).startswith("str"):
            table[column] = table[column].str.strip()
    return table


def read_li(files, experiment):
    """Every row of the LI workbook, with whether its value is marked yellow."""
    name = f"derivatives/JNeuro_LI_data_experiment{ {'I': 1, 'II': 2}[experiment] }.xlsx"
    book = openpyxl.load_workbook(io.BytesIO(read_bytes(files, name)), data_only=True)
    rows = []
    for sheet in book:
        modality = {"Reading": "Reading", "Speech": "Speech", "Verbal": "Production"}[sheet.title.split("_")[0]]
        for cells in sheet.iter_rows(min_row=2):
            subject, level, value = (c.value for c in cells[1:4])
            if not subject:
                continue
            fill = cells[3].fill
            yellow = fill.fill_type == "solid" and str(fill.fgColor.rgb) == "FFFFEB9C"
            number = value if isinstance(value, (int, float)) else np.nan
            rows.append((subject, level, modality, sheet.title[-2:], number, yellow,
                         value if isinstance(value, str) else ""))
    table = pd.DataFrame(rows, columns=["subject", "level", "modality", "language", "li", "marked", "text"])
    cell = table.groupby(["level", "modality", "language"]).li
    table["z"] = (table.li - cell.transform("mean")) / cell.transform("std")
    return table


def read_events(files, pattern):
    names = [n for n in files.index if n.endswith("_events.tsv") and pattern in n]
    with ThreadPoolExecutor(16) as pool:
        tables = list(pool.map(lambda n: read_tsv(files, n), names))
    for name, table in zip(names, tables):
        parts = dict(p.split("-", 1) for p in name.split("/")[-1].split("_") if "-" in p)
        table["file"], table["subject"] = name, "sub-" + parts["sub"]
        table["session"], table["task"], table["run"] = parts.get("ses", ""), parts["task"], parts["run"]
    return pd.concat(tables, ignore_index=True)


def select(table, how, final):
    out = table.copy()
    beyond = out.z.abs() > 2
    drop = {"marked": out.marked, "marked+rule": out.marked | beyond, "rule": beyond,
            "all": out.marked & False, "final": out.marked | ~out.subject.isin(final)}[how]
    out.loc[drop, "li"] = np.nan
    return out


def wide(table):
    """One row per subject, level and modality with both LIs present."""
    return (table.pivot(index=["subject", "level", "modality"], columns="language", values="li")
            .dropna().reset_index())


def mann_whitney(x, y):
    r = stats.mannwhitneyu(x, y, alternative="two-sided")
    return float(r.statistic), float(r.pvalue)


def signed_rank(x, y):
    """V, the sum of the ranks of positive x - y, with the two-sided p."""
    d = np.asarray(x, float) - np.asarray(y, float)
    d = d[d != 0]
    return float(stats.rankdata(np.abs(d))[d > 0].sum()), float(stats.wilcoxon(d).pvalue)


def modality_tests(table, a, b):
    """Block MODTEST: (a) signed rank on pairs matched on subject, language and level, (b) rank sum."""
    x, y = table[table.modality == a], table[table.modality == b]
    pairs = x.merge(y, on=["subject", "level", "language"]).dropna(subset=["li_x", "li_y"])
    v, pv = signed_rank(pairs.li_x, pairs.li_y)
    x, y = x.li.dropna(), y.li.dropna()
    w, pw = mann_whitney(x, y)
    return {"pair": f"{a} v {b}", "V": v, "p_signed": pv, "pairs": len(pairs), "W": w, "p_ranksum": pw,
            "n": f"{len(x)}/{len(y)}", "median_1": x.median(), "median_2": y.median()}


def cohen_q(r1, r2):
    return float(np.arctanh(r1) - np.arctanh(r2))


def ldi(pairs):
    """Block LDI; an LI of exactly 0 counts as the same side."""
    difference = (pairs.L1 - pairs.Ln).abs()
    return difference * np.where(pairs.L1 * pairs.Ln < 0, 1, -1)


def pooled_sd(x, y):
    return np.sqrt(((len(x) - 1) * x.var() + (len(y) - 1) * y.var()) / (len(x) + len(y) - 2))


def size(value, reading):
    """Block SIZE for q; for d divide by its own benchmarks with `size_d`."""
    bounds = {"a": (0.3, 0.5), "b": (0.2, 0.4)}[reading]
    return "small" if abs(value) < bounds[0] else "medium" if abs(value) < bounds[1] else "large"


def size_d(value, reading):
    bounds = {"a": (0.5, 0.8), "b": (0.35, 0.65)}[reading]
    return "small" if abs(value) < bounds[0] else "medium" if abs(value) < bounds[1] else "large"


def manova(x, y):
    """One-way MANOVA of two groups (exact F of Hotelling's T2)."""
    n, m, p = len(x), len(y), x.shape[1]
    pooled = ((n - 1) * np.cov(x.T) + (m - 1) * np.cov(y.T)) / (n + m - 2)
    d = x.mean(0) - y.mean(0)
    t2 = n * m / (n + m) * d @ np.linalg.solve(pooled, d)
    f, f2 = t2 * (n + m - p - 1) / (p * (n + m - 2)), n + m - p - 1
    return f, float(p), float(f2), float(stats.f.sf(f, p, f2))


def ats(x, y, ranks):
    """ANOVA-type statistic of two groups, on values or on ranks over both groups."""
    if ranks:
        both = np.apply_along_axis(stats.rankdata, 0, np.vstack([x, y]))
        x, y = both[:len(x)], both[len(x):]
    parts = [np.cov(q.T) / len(q) for q in (x, y)]
    total, d = parts[0] + parts[1], x.mean(0) - y.mean(0)
    f, trace2 = d @ d / np.trace(total), np.trace(total) ** 2
    f1 = trace2 / np.trace(total @ total)
    f2 = trace2 / sum(np.trace(s @ s) / (len(q) - 1) for s, q in zip(parts, (x, y)))
    return float(f), float(f1), float(f2), float(stats.f.sf(f, f1, f2))


def robust_scatter(x, df=5, tolerance=0.01, iterations=25):
    n, p = x.shape
    centre, weight = x.mean(0), np.full(n, 1 + p / df)
    for _ in range(iterations):
        before, d = weight, x - centre
        scatter = (d * weight[:, None]).T @ d / weight.sum()
        distance = np.einsum("ij,jk,ik->i", d, np.linalg.inv(scatter), d)
        weight = (df + p) / (df + distance)
        centre = weight @ x / weight.sum()
        if np.all(np.abs(weight - before) < tolerance):
            break
    return (d * weight[:, None]).T @ d / n


def sample_covariance(x):
    return np.cov(x.T)


def converged_scatter(x):
    return robust_scatter(x, tolerance=1e-8, iterations=500)


def axis_angle(scatter):
    major = np.linalg.eigh(scatter)[1][:, -1]
    return np.degrees(np.arctan2(major[1], major[0])) % 180


def jdd(x, y, fit):
    """Block JDD: index, distance between the group means, acute angle between the major axes that `fit` gives."""
    distance = float(np.linalg.norm(x.mean(0) - y.mean(0)))
    angle = abs(axis_angle(fit(x)) - axis_angle(fit(y)))
    angle = float(min(angle, 180 - angle))
    return distance * angle / 90, distance, angle


def clouds(pairs, level, comparison):
    """The two sets of (L1, Ln) points that Figure 5 compares, with the subject and modality of each."""
    q = pairs[pairs.level == level]
    first = ["Reading", "Speech"] if comparison == "comprehension-production" else ["Reading"]
    second = "Production" if comparison == "comprehension-production" else "Speech"
    return q[q.modality.isin(first)], q[q.modality == second]


def distances(a, b):
    """Block SEPARATION: distance of every point of one modality to every point of the other."""
    d = np.linalg.norm(a[["L1", "Ln"]].to_numpy()[:, None] - b[["L1", "Ln"]].to_numpy()[None], axis=2)
    i, j = np.indices(d.shape)
    return pd.DataFrame({
        "one": (a.subject + a.modality).to_numpy(dtype=object)[i.ravel()],
        "other": b.subject.to_numpy(dtype=object)[j.ravel()],
        "same": (a.subject.to_numpy(dtype=object)[i.ravel()] == b.subject.to_numpy(dtype=object)[j.ravel()]),
        "distance": d.ravel()})
