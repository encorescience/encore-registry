"""Loading and tests for Lenz et al. (2023), Dryad v15dv420w (GraphPad Prism .pzfx files).

The files are staged by the registry at /tmp/dryad/<id>/<version id>/ (docs/archives/dryad.md) and
are read there, in place, into memory. A .pzfx file is XML; each Table holds titled columns, each
column one or more subcolumns of values.

Where the parameters come from:
- Tests, thresholds, groups and units are the claims file's criteria, which cite the paper.
- Dunn's test: z from the tie-corrected rank variance, two-sided p times the number of pairs, capped
  at 1 (claims file header: the form GraphPad Prism uses, a standard choice).
- Wilcoxon and Mann-Whitney p-values: two-sided and exact. The paper names the tests and Prism 9 but
  not how p is computed. The exact permutation distribution with midranks for ties is a standard
  choice; pairs without a change are dropped (Wilcoxon's original procedure). The
  normal approximation is printed beside it in the notebook.
- Repeated measures two-way ANOVA: Methods, Quantification and statistics ("mEPSC frequency values
  from individual cells were stacked in subcolumns and mEPSC amplitude bins defined tabular rows
  (COLUMN factor: treatment; ROW factor: amplitude bin)").
"""
import base64
import hashlib
import itertools
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

DATASET, VERSION = "v15dv420w", "234802"
ROOT = Path("/tmp") / "dryad" / DATASET / VERSION  # where the registry stages Dryad files
API = "https://datadryad.org/api/v2/versions"
ALPHA = 0.05  # Methods: "p-values <0.05 were considered statistically significant"


# ---------------------------------------------------------------- loading

def published_digests(version=VERSION):
    """{file name: (algorithm, digest)} from Dryad's public file list of a version."""
    with urllib.request.urlopen(f"{API}/{version}/files", timeout=60) as r:
        files = json.load(r)["_embedded"]["stash:files"]
    return {f["path"]: (f["digestType"], f["digest"]) for f in files}


def sha256(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()


def _tag(e):
    return e.tag.split("}")[-1]


def _text(e):
    return "".join(e.itertext()).strip()


def _number(s):
    """A Prism value as float; blank is NaN. Text that is not a number raises ValueError."""
    return float(s.replace(",", ".")) if s else np.nan


def read_pzfx(name):
    """{table title: [(column title, [subcolumn, ...]), ...]}, in file order.

    Subcolumns are lists of float, or of str for the row titles. `Excluded` values (Prism's mark for
    points left out) raise, so that none is used unseen; these files have none.
    """
    out = {}
    for t in ET.parse(ROOT / name).getroot().iter():
        if _tag(t) not in ("Table", "HugeTable"):
            continue
        title = next(_text(c) for c in t if _tag(c) == "Title")
        cols = []
        for c in t:
            kind = _tag(c)
            if kind not in ("XColumn", "YColumn", "RowTitlesColumn"):
                continue
            if any(d.get("Excluded") == "1" for d in c.iter()):
                raise ValueError(f"excluded values in {name}: {title}")
            head = next((_text(x) for x in c if _tag(x) == "Title"), "")
            subs = [[_text(d) for d in s] for s in c if _tag(s) == "Subcolumn"]
            if kind == "RowTitlesColumn":
                cols.append(("row titles", subs))
            else:
                cols.append((head, [[_number(v) for v in s] for s in subs]))
        if title in out:
            raise ValueError(f"two tables called {title}")
        out[title] = cols
    return out


def columns(table):
    """{column title: values} of a column-statistics table, blanks dropped."""
    return {h: np.array([v for v in s[0] if not np.isnan(v)])
            for h, s in table if h and h != "row titles" and s}


def paired(table):
    """{group: (day 0, day 3)} of a Figure 3 table, row by row; both values must be present."""
    col = {h: np.array(s[0]) for h, s in table if h and h != "row titles"}
    out = {}
    for g in ("control", "SCL", "ECL"):
        a, b = col[f"{g}_0d"], col[f"{g}_3d"]
        n = max(len(a), len(b))
        a, b = (np.pad(x, (0, n - len(x)), constant_values=np.nan) for x in (a, b))
        if not np.array_equal(np.isnan(a), np.isnan(b)):
            raise ValueError("a segment has one day only")
        keep = ~np.isnan(a)
        out[g] = (a[keep], b[keep])
    return out


def amplitude_frequency(table):
    """Bin values and {group: cells x bins} of a Figure 6 XY table; empty subcolumns are dropped."""
    x = np.array(next(s for h, s in table if h == "mEPSC amplitude")[0])
    groups = {}
    for h, subs in table:
        if h in ("control CA1", "CNO CA1"):
            m = np.array([s for s in subs if not np.all(np.isnan(s))])
            groups[h.split()[0]] = m
    return x, groups


def genes(table, names):
    """A Figure 4 table as a DataFrame with the row titles as `gene`."""
    d = {"gene": table[0][1][0]}
    for (h, s), n in zip(table[1:], names):
        d[n] = s[0]
    n = max(len(v) for v in d.values())  # trailing blanks are left out of a column
    return pd.DataFrame({k: v + [np.nan] * (n - len(v)) for k, v in d.items()})


def stored_sheets(name):
    """The authors' Prism results sheets: [(sheet title, [text items])], in file order.

    A .pzfx keeps the data tables as XML and everything else, results included, in <Template>, a
    base64 block that is a zlib stream of Prism's binary format. The format is not documented, so
    only its printable text is read here: titles, labels and the values as Prism shows them (few
    digits). Prism stores each sheet's items twice; they are kept as they come.
    """
    root = ET.parse(ROOT / name).getroot()
    blob = next(_text(c) for c in root if _tag(c) == "Template")
    raw = zlib.decompress(base64.b64decode(blob))
    item = re.compile(r"-?[<>]?\d[\d.e+-]*|[A-Za-z#(][\w .,'()/<>\[\]=:?*-]{4,}|ns|\*+|Yes|No")
    sheets = []
    for m in re.finditer(rb"[ -~\xb1\xb2\xb5]{2,}", raw):
        text = m.group().decode("latin1").strip()
        if re.search(r"(test|ANOVA) of .*:", text):
            sheets.append((text, []))
        elif sheets and item.fullmatch(text):
            sheets[-1][1].append(text)
    return sheets


def stored_dunn(name):
    """The authors' Dunn tests: one row per comparison, with the values in the Kruskal-Wallis test."""
    rows, total, H = [], None, None
    for title, items in stored_sheets(name):
        if "Exact or approximate P value?" in items and "Number of values (total)" in items:
            numbers = [i for i in items if re.fullmatch(r"\d[\d.]*", i) and float(i) >= 1]
            once = numbers[:len(numbers) // 2]  # [groups,] H, [groups,] values in the test
            H, total = next((x for x in once if "." in x), once[0]), once[-1]
        elif any(i.startswith("Dunn") for i in items) and "Adjusted P Value" in items:
            i = next(k for k, x in enumerate(items) if x.startswith("Dunn"))
            pairs = items[i + 1:items.index("Test details")]
            k = items.index("Adjusted P Value") + 1
            for pair, p in zip(pairs, items[k:k + len(pairs)]):
                rows.append(dict(sheet=title.split(" test of ")[1][:62], pair=pair, n_pairs=len(pairs),
                                 adjusted_p=p, H=H, values_in_test=total))
    return pd.DataFrame(rows)


def stored_two_group(name):
    """The authors' Wilcoxon or Mann-Whitney tests: sheet, p as printed, exact or approximate."""
    rows = []
    for title, items in stored_sheets(name):
        if title.startswith(("Wilcoxon", "Mann-Whitney")) and "Two-tailed" in items:
            k = next(j for j, x in enumerate(items) if x in ("Exact", "Approximate"))
            rows.append(dict(sheet=title.split(" test of ")[1][:62], p=items[k - 1], method=items[k]))
    return pd.DataFrame(rows)


def stored_sphericity(name="Figure_6_statistics.pzfx"):
    """{sheet: Yes or No}: whether each RM two-way ANOVA was run assuming sphericity. In Prism, No
    means that the comparisons that follow use each row's own variance, Yes the pooled one."""
    out = {}
    for title, items in stored_sheets(name):
        if "Assume sphericity?" in items and "Matching: Stacked" in items:
            out[title] = items[items.index("Matching: Stacked") + 1]
    return out


# ---------------------------------------------------------------- tests

def dunn(groups, pairs=None):
    """Kruskal-Wallis and Dunn's test. groups: {name: values}; pairs default to all.

    Returns (H, p of Kruskal-Wallis, DataFrame with one row per pair). p is multiplied by the number
    of pairs given.
    """
    names = list(groups)
    pairs = pairs or list(itertools.combinations(names, 2))
    x = np.concatenate([groups[n] for n in names])
    lab = np.concatenate([[n] * len(groups[n]) for n in names])
    if np.ptp(x) == 0:
        return np.nan, np.nan, pd.DataFrame(
            [dict(a=a, b=b, mean_a=x[0], mean_b=x[0], z=np.nan, p=np.nan) for a, b in pairs])
    r = stats.rankdata(x)
    n = len(x)
    ties = np.unique(x, return_counts=True)[1]
    var = n * (n + 1) / 12 - (ties**3 - ties).sum() / (12 * (n - 1))
    rows = []
    for a, b in pairs:
        ia, ib = lab == a, lab == b
        z = (r[ib].mean() - r[ia].mean()) / np.sqrt(var * (1 / ia.sum() + 1 / ib.sum()))
        rows.append(dict(a=a, b=b, mean_a=x[ia].mean(), mean_b=x[ib].mean(), z=z,
                         p=min(1.0, 2 * stats.norm.sf(abs(z)) * len(pairs))))
    H, p = stats.kruskal(*groups.values())
    return H, p, pd.DataFrame(rows)


def _subset_sum(weights):
    """Counts of the sums of all subsets of integer weights."""
    f = np.zeros(int(sum(weights)) + 1)
    f[0] = 1
    for w in weights:
        w = int(w)
        f[w:] = f[w:] + f[: len(f) - w].copy()
    return f


def wilcoxon(day0, day3):
    """Two-sided signed rank test of day3 - day0: (n used, exact p, normal approximation p)."""
    d = np.round(day3 - day0, 10)
    d = d[d != 0]
    r2 = np.rint(2 * stats.rankdata(np.abs(np.round(d, 10)))).astype(int)  # doubled midranks
    f = _subset_sum(r2)
    f /= f.sum()
    w = r2[d > 0].sum()
    p = min(1.0, 2 * min(f[: w + 1].sum(), f[w:].sum()))
    approx = stats.wilcoxon(d, method="approx", correction=False).pvalue
    return len(d), p, approx


def mannwhitney(a, b):
    """Two-sided Mann-Whitney test: (exact p with midranks, normal approximation p)."""
    r2 = np.rint(2 * stats.rankdata(np.concatenate([a, b]))).astype(int)
    na = len(a)
    f = np.zeros((na + 1, r2.sum() + 1))
    f[0, 0] = 1
    for w in r2:
        f[1:, w:] = f[1:, w:] + f[:-1, : f.shape[1] - w].copy()
    f = f[na] / f[na].sum()
    w = r2[:na].sum()
    p = min(1.0, 2 * min(f[: w + 1].sum(), f[w:].sum()))
    return p, stats.mannwhitneyu(a, b, method="asymptotic").pvalue


def rm_anova(groups):
    """RM two-way ANOVA (treatment between cells, amplitude bin within) and Sidak's test per bin.

    groups: {"control": cells x bins, "CNO": cells x bins}. Returns the ANOVA table and a DataFrame
    per bin with Sidak p from the pooled variance (cells and residual pooled, the error of a
    between-cell comparison within a bin) and from each bin's own variance (Welch).
    """
    a, b = groups["control"], groups["CNO"]
    na, nb, k = len(a), len(b), a.shape[1]
    y = np.vstack([a, b])
    n, grand = na + nb, y.mean()
    ma, mb, mcell = a.mean(0), b.mean(0), y.mean(1)
    ss_treat = k * (na * (a.mean() - grand) ** 2 + nb * (b.mean() - grand) ** 2)
    ss_cell = k * ((mcell - grand) ** 2).sum() - ss_treat
    unweighted = (ma + mb) / 2  # type III sum of squares, as Prism: both groups count the same
    ss_bin = 4 / (1 / na + 1 / nb) * ((unweighted - unweighted.mean()) ** 2).sum()
    d = mb - ma
    ss_int = ((d - d.mean()) ** 2).sum() / (1 / na + 1 / nb)
    ss_res = sum(((g - g.mean(1, keepdims=True) - g.mean(0) + g.mean()) ** 2).sum() for g in (a, b))
    df = dict(treat=1, cell=n - 2, bin=k - 1, int=k - 1, res=(n - 2) * (k - 1))
    ms_cell, ms_res = ss_cell / df["cell"], ss_res / df["res"]
    rows = []
    for name, ss, d, ms_e, d_e in (("treatment", ss_treat, 1, ms_cell, df["cell"]),
                                   ("bin", ss_bin, k - 1, ms_res, df["res"]),
                                   ("interaction", ss_int, k - 1, ms_res, df["res"])):
        F = ss / d / ms_e
        rows.append(dict(effect=name, F=F, df1=d, df2=d_e, p=stats.f.sf(F, d, d_e)))
    ms_pool = (ss_cell + ss_res) / (df["cell"] + df["res"])
    diff = mb - ma
    t = diff / np.sqrt(ms_pool * (1 / na + 1 / nb))
    p_pool = 2 * stats.t.sf(np.abs(t), df["cell"] + df["res"])
    with np.errstate(divide="ignore", invalid="ignore"):
        p_own = np.array([stats.ttest_ind(b[:, i], a[:, i], equal_var=False).pvalue
                          if np.ptp(y[:, i]) > 0 else 1.0 for i in range(k)])
    sidak = lambda p: -np.expm1(k * np.log1p(-np.minimum(p, 1 - 1e-16)))
    return pd.DataFrame(rows), pd.DataFrame(dict(control=ma, CNO=mb, diff=diff, t=t,
                                                 p_pooled=sidak(p_pool), p_own=sidak(p_own)))


def sidak_null(groups, seed, n=2000):
    """How often Sidak's test finds a bin when the treatment labels of the cells are shuffled.

    Returns one row per variance (pooled, own): the smallest Sidak p over the bins of the real data,
    the share of shuffles with any bin below 0.05, and the share whose smallest p is no larger than
    the real one. The tests are those of rm_anova; 2000 shuffles is a standard choice.
    """
    y, na = np.vstack([groups["control"], groups["CNO"]]), len(groups["control"])
    N, k = y.shape
    nb, rng = N - na, np.random.default_rng(seed)
    smallest = np.empty((n + 1, 2))
    for i in range(n + 1):
        order = np.arange(N) if i == 0 else rng.permutation(N)  # the first pass is the real data
        a, b = y[order[:na]], y[order[na:]]
        d, va, vb = b.mean(0) - a.mean(0), a.var(0, ddof=1) / na, b.var(0, ddof=1) / nb
        within = ((a - a.mean(0)) ** 2).sum() + ((b - b.mean(0)) ** 2).sum()  # cell + residual
        t = d / np.sqrt(within / (k * (N - 2)) * (1 / na + 1 / nb))
        ok = va + vb > 0
        welch = d[ok] / np.sqrt((va + vb)[ok])
        df = (va + vb)[ok] ** 2 / (va[ok] ** 2 / (na - 1) + vb[ok] ** 2 / (nb - 1))
        smallest[i] = (2 * stats.t.sf(np.abs(t).max(), k * (N - 2)), (2 * stats.t.sf(np.abs(welch), df)).min())
    smallest = -np.expm1(k * np.log1p(-np.minimum(smallest, 1 - 1e-16)))
    real, null = smallest[0], smallest[1:]
    return pd.DataFrame(dict(variance=["pooled", "own"], smallest_p=real, any_bin_in_shuffles=(null < ALPHA).mean(0),
                             shuffles_as_small=(null <= real * (1 + 1e-9)).mean(0)))


# ---------------------------------------------------------------- enrichment (outside input)

# The archived release the Methods name (e107_eg54_p17). The archive answers with the build
# e107_eg54_p17_14312d5d; the paper's build is e107_eg54_p17_bf42210. The data release is the same.
GPROFILER = "https://biit.cs.ut.ee/gprofiler_archive3/e107_eg54_p17/api/gost/profile/"
SOURCES = ("GO:CC", "GO:MF", "WP")  # Figure 4E legend


def enrich(queries, background=None, scope="annotated", sources=SOURCES):
    """g:Profiler over-representation of gene lists in mouse, g:SCS at 0.05 (Methods).

    queries: {name: genes}, sent in one request; each list is tested and corrected on its own.
    Returns ({name: DataFrame of all significant terms}, metadata). background: a gene list for the
    scopes `custom_annotated` (listed genes with an annotation) or `custom` (all listed genes).
    """
    body = dict(organism="mmusculus", query={k: sorted(v) for k, v in queries.items()},
                sources=list(sources), user_threshold=ALPHA, significance_threshold_method="g_SCS",
                domain_scope=scope)
    if background is not None:
        body["background"] = sorted(background)
    req = urllib.request.Request(GPROFILER, json.dumps(body).encode(),
                                 {"Content-Type": "application/json", "User-Agent": "python"})
    with urllib.request.urlopen(req, timeout=600) as r:
        out = json.load(r)
    cols = ["query", "source", "native", "name", "p_value", "term_size", "query_size",
            "intersection_size"]
    t, meta = pd.DataFrame(out["result"], columns=cols), out["meta"]
    info = dict(version=meta["version"], unmapped=len(meta["genes_metadata"]["failed"]),
                ambiguous=len(meta["genes_metadata"]["ambiguous"]))
    return {k: t[t["query"] == k].drop(columns="query") for k in queries}, info


def of_size(terms, low=50, high=500):
    """Terms of 50 to 500 genes (Methods, read as term size in the claims file)."""
    return terms[terms.term_size.between(low, high)].sort_values("p_value")


def top6(terms, by="p_value"):
    """The terms Figure 4E shows: the first six of each GO source and all of WikiPathways.

    The legend says TOP-6 and not what it ranks by. The smallest adjusted p is the claims file's
    standard choice. by="intersection_size" ranks by the number of regulated genes in the term
    instead, a variant from the Results ("identifying relevant targets based on the number of
    differentially expressed genes in distinct gene ontology terms"), with ties broken by p.
    Terms are ranked after the size filter (of_size), a choice: the largest terms are the most
    significant, so ranking first leaves hardly any term of 50 to 500 genes.
    """
    if not len(terms):
        return terms
    ranked = terms.sort_values([by, "p_value"], ascending=[by == "p_value", True])
    return pd.concat([g if s == "WP" else g.head(6) for s, g in ranked.groupby("source")])
