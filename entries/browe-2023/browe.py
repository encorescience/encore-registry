"""Loading and tests for Browe et al. (2023), eLife 12, e81978, on Dryad DRYAD:44j0zpchc, version 219238.

The dataset is a set of Excel workbooks, one per figure panel, holding the per-slice or per-neuron values the
paper plotted (and, for the I/O ratio, the cycle-to-cycle values of up to 25 cycles per slice). Dryad needs a
token to download, so the workflow stages the files of the pinned version under
/tmp/dryad/44j0zpchc/219238/ (docs/archives/dryad.md); they are read there, in place, into memory, and each
file's SHA-256 is checked against Dryad's public file list before it is used.

Where each parameter comes from:
- Per-slice mean I/O ratio: the mean over the cycles of the 120 s window (Methods, Statistical analyses, "Mean
  I/O and transmission values for each slice were calculated using a 120 s window"). The deposit holds at most
  25 cycles per slice (the heat-map cycles), so the mean is over the deposited cycles (claim
  fig1d-io-ratio-chrmp names this as a deviation). Cells marked "N/A" or empty are no cycle and are left out.
- Subnetwork burst: a preBotC burst at or below 50% of the slice's baseline mean (claim fig1b-subnetwork-chrmp).
  The burst-area histograms are binned at 0.1 of the normalized area (Figure 1F legend); the bin labelled 0.5
  is taken as holding areas from 0.4 to 0.5, so bins 0.1 to 0.5 are the bursts at or below 0.5 (a standard
  reading of the bin labels; the deposit does not give the bin edges).
- Two-group tests: two-tailed, paired or unpaired, Student's or Welch's, Wilcoxon signed rank (exact),
  Mann-Whitney (exact), one-way ANOVA with Dunnett's test against a control: as each claim's criterion names.
"""
from __future__ import annotations

import hashlib
import io
import json
import urllib.request
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
from scipy import stats

DATASET = "44j0zpchc"
VERSION = "219238"
DOI = "10.5061/dryad.44j0zpchc"
STAGED = Path("/tmp") / "dryad" / DATASET / VERSION
FILES_API = f"https://datadryad.org/api/v2/versions/{VERSION}/files"

_digests: dict[str, str] | None = None
_cache: dict[str, bytes] = {}


def file_list() -> pd.DataFrame:
    """Dryad's public file list of the pinned version: path, size and SHA-256 of every file."""
    rows, url = [], FILES_API
    while url:
        with urllib.request.urlopen(url, timeout=60) as r:
            page = json.load(r)
        rows += page.get("_embedded", {}).get("stash:files", [])
        nxt = page.get("_links", {}).get("next", {}).get("href")
        url = f"https://datadryad.org{nxt}" if nxt else None
    return pd.DataFrame([{"path": f["path"], "size": f["size"], "digest_type": f["digestType"],
                          "digest": f["digest"]} for f in rows])


def _bytes(name: str) -> bytes:
    """A file's bytes, checked against the SHA-256 in Dryad's file list."""
    global _digests
    if name not in _cache:
        if _digests is None:
            _digests = dict(zip(*file_list()[["path", "digest"]].T.values))
        data = (STAGED / name).read_bytes()
        got = hashlib.sha256(data).hexdigest()
        if got != _digests[name]:
            raise RuntimeError(f"{name}: SHA-256 {got} is not the listed {_digests[name]}")
        _cache[name] = data
    return _cache[name]


def sha256(name: str) -> str:
    return hashlib.sha256(_bytes(name)).hexdigest()


def workbook(name: str) -> openpyxl.Workbook:
    return openpyxl.load_workbook(io.BytesIO(_bytes(name)), data_only=True)


def sheet_rows(name: str, sheet: str | None = None) -> list[list]:
    """Every non-empty row of a sheet (the first sheet when none is named), values as stored."""
    wb = workbook(name)
    ws = wb[sheet] if sheet else wb.worksheets[0]
    return [list(r) for r in ws.iter_rows(values_only=True) if any(v is not None for v in r)]


def _num(v) -> float:
    """A cell as a number: "N/A", empty and text are missing (NaN)."""
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else np.nan


def table(name: str, sheet: str | None = None) -> pd.DataFrame:
    """A sheet whose first row is a header and whose other rows are values (per-slice or per-neuron tables).
    Trailing empty columns are dropped; "N/A" becomes NaN."""
    rows = sheet_rows(name, sheet)
    header = rows[0]
    keep = [i for i, h in enumerate(header) if h is not None]
    df = pd.DataFrame([[_num(r[i]) if i < len(r) else np.nan for i in keep] for r in rows[1:]],
                      columns=[str(header[i]).strip() for i in keep])
    return df


def paired_values(name: str, sheet: str | None = None) -> pd.DataFrame:
    """A two-condition per-slice or per-neuron table, keeping the rows where both values are present."""
    df = table(name, sheet)
    if df.columns[0].lower() == "slice":
        df = df.iloc[:, 1:]
    return df.dropna().reset_index(drop=True)


def io_cycles(name: str, sheet: str | None = None) -> pd.DataFrame:
    """Cycle-to-cycle I/O ratios, one column per slice, one row per cycle (first column is the cycle number)."""
    df = table(name, sheet)
    return df.iloc[:, 1:]


def io_means(name: str, sheet: str | None = None) -> pd.Series:
    """Per-slice mean I/O ratio over the deposited cycles (see module docstring)."""
    cyc = io_cycles(name, sheet)
    return cyc.mean(axis=0, skipna=True)


def burst_area_bins(name: str) -> dict[str, pd.DataFrame]:
    """The burst-area histograms of Figures 1F and 2F: counts per slice (columns) and normalized-area bin (rows),
    for untransmitted and transmitted bursts. The README gives rows 2 to 21 as untransmitted, 23 to 42 as
    transmitted."""
    rows = sheet_rows(name)
    header = rows[0]
    ncol = len([h for h in header if h is not None])
    split = next(i for i, r in enumerate(rows) if isinstance(r[0], str) and r[0].lower().startswith("transmitted"))
    slices = [str(h) for h in header[1:ncol]]

    def block(rs):
        idx = [str(r[0]) for r in rs]
        return pd.DataFrame([[_num(v) for v in r[1:ncol]] for r in rs], index=idx, columns=slices)

    return {"untransmitted": block(rows[1:split]), "transmitted": block(rows[split + 1:])}


def subnetwork_counts(name: str) -> pd.DataFrame:
    """Figure 5A's file: for each group (ChrMP459 and disinhibited ChrMP459, untransmitted and transmitted), the
    per-slice counts in the rows labelled '<50%' and '>50%'. Returns one row per slice and group."""
    rows = sheet_rows(name)
    header = rows[0]
    lt = next(r for r in rows if r[0] == "<50%")
    gt = next(r for r in rows if r[0] == ">50%")
    out, group = [], None
    for i, h in enumerate(header):
        if isinstance(h, str) and (h.startswith("Untransmitted") or h.startswith("Transmitted")):
            group = h
            continue
        if h is None:
            continue
        out.append({"group": group, "slice": str(h), "lt50": _num(lt[i]), "gt50": _num(gt[i])})
    return pd.DataFrame(out)


def sub_sheet(name: str, sheet: str | None = None) -> pd.DataFrame:
    """Sheets that hold rows '<50%', '>50%', '% Sub' and '% Network' per slice (Table 2 ChrMP.2 and HO-2.2, Figure 8
    supplement 1). A column whose header names a group ('HO-2 null', 'HO-2:CSE null', 'L-PAG') starts that group;
    a sheet with no header row is one group."""
    rows = sheet_rows(name, sheet)
    labels = {"<50%": "lt50", ">50%": "gt50", "% Sub": "pct_sub", "% Network": "pct_network"}
    header = rows[0] if rows[0][0] not in labels else None
    body = {labels[r[0]]: r for r in rows if r[0] in labels}
    out, group = [], ("all" if header is None else None)
    for i in range(len(body["lt50"])):
        if body["lt50"][i] == "<50%":      # a column of row labels starts a group
            if header is not None:
                group = str(header[i])
            continue
        rec = {"group": group, "slice": str(header[i]) if header is not None else f"col{i}"}
        rec.update({k: _num(r[i]) for k, r in body.items()})
        out.append(rec)
    return pd.DataFrame(out)


# --- statistics ---------------------------------------------------------------

def paired_t(a, b) -> dict:
    a, b = np.asarray(a, float), np.asarray(b, float)
    t = stats.ttest_rel(a, b)
    return {"test": "paired t", "n": len(a), "t": float(t.statistic), "p": float(t.pvalue),
            "mean_diff": float(np.mean(b - a))}


def unpaired_t(a, b, welch: bool = False) -> dict:
    a, b = np.asarray(a, float), np.asarray(b, float)
    t = stats.ttest_ind(a, b, equal_var=not welch)
    return {"test": "Welch t" if welch else "Student t", "n": (len(a), len(b)), "t": float(t.statistic),
            "p": float(t.pvalue), "mean_diff": float(np.mean(b) - np.mean(a))}


def wilcoxon_exact(a, b) -> dict:
    a, b = np.asarray(a, float), np.asarray(b, float)
    w = stats.wilcoxon(a, b, method="exact")
    d = b - a
    return {"test": "Wilcoxon signed rank (exact)", "n": len(a), "W": float(w.statistic), "p": float(w.pvalue),
            "n_increase": int((d > 0).sum()), "n_decrease": int((d < 0).sum())}


def mannwhitney_exact(a, b) -> dict:
    a, b = np.asarray(a, float), np.asarray(b, float)
    u = stats.mannwhitneyu(a, b, method="exact", alternative="two-sided")
    return {"test": "Mann-Whitney (exact)", "n": (len(a), len(b)), "U": float(u.statistic), "p": float(u.pvalue)}


def anova_dunnett(control, *groups) -> dict:
    """One-way ANOVA over control and groups, then Dunnett's test of each group against the control."""
    arrays = [np.asarray(control, float)] + [np.asarray(g, float) for g in groups]
    f = stats.f_oneway(*arrays)
    d = stats.dunnett(*arrays[1:], control=arrays[0])
    return {"F": float(f.statistic), "p_anova": float(f.pvalue), "p_dunnett": [float(p) for p in d.pvalue]}


def mean_sem(x) -> tuple[float, float, int]:
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    return float(x.mean()), float(x.std(ddof=1) / np.sqrt(len(x))), len(x)


def within(value: float, expected: float, tolerance: float) -> bool:
    return abs(value - expected) <= tolerance + 1e-12


def duplicate_rows(df: pd.DataFrame, ignore: float | None = None) -> list[tuple[int, int]]:
    """Pairs of rows (0-based, as in the table) whose values are all identical to 4 decimals. Rows whose values
    all equal `ignore` (a ceiling such as 100% transmission) are not counted."""
    seen, out = {}, []
    for i, row in enumerate(df.itertuples(index=False)):
        key = tuple(np.round(np.asarray(row, float), 4))
        if all(np.isnan(key)) or (ignore is not None and all(k == ignore for k in key)):
            continue
        if key in seen:
            out.append((seen[key], i))
        else:
            seen[key] = i
    return out


def duplicate_columns(df: pd.DataFrame, min_overlap: int = 8) -> list[tuple[str, str, int, int]]:
    """Pairs of columns whose non-missing values coincide over at least `min_overlap` consecutive cycles, at any
    shift of one against the other: (first, second, shift of second against first, cycles matched)."""
    out, cols = [], list(df.columns)
    vals = {c: df[c].to_numpy(float) for c in cols}
    for i, a in enumerate(cols):
        for b in cols[i + 1:]:
            x, y = vals[a], vals[b]
            for shift in range(-len(x) + min_overlap, len(x) - min_overlap + 1):
                xs = x[max(0, shift):len(x) + min(0, shift)]
                ys = y[max(0, -shift):len(y) - max(0, shift)]
                m = min(len(xs), len(ys))
                xs, ys = xs[:m], ys[:m]
                ok = ~np.isnan(xs) & ~np.isnan(ys) & ((xs != 0) | (ys != 0))
                if ok.sum() >= min_overlap and np.allclose(xs[ok], ys[ok], rtol=0, atol=1e-5):
                    out.append((a, b, shift, int(ok.sum())))
                    break
    return out


def table1_xii() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Table 1's 'Cummulative XIIn' sheet, which is laid out by hand: blocks of columns headed FINST/AMP and
    Baseline/ChrMP or WT/HO-2, with row labels ('fig 1', 'fig 3', ...) beside them and Average, SE and P-Value rows
    at the bottom. Returns (values, summary): the per-slice values of the eight columns, and the sheet's own
    Average, SE and P-Value rows."""
    rows = sheet_rows("Table1.networkpreBotCXIInproperties.xlsx", "Cummulative XIIn")
    measure = rows[1]          # 'FINST' / 'AMP' over each block
    cond = rows[2]             # 'Baseline', 'ChrMP', 'WT', 'HO-2'
    cols, current = {}, None
    for i, c in enumerate(cond):
        if measure[i] in ("FINST", "AMP"):
            current = measure[i]
        if c in ("Baseline", "ChrMP", "WT", "HO-2"):
            cols[f"{current}-{c}"] = i
    end = next(k for k, r in enumerate(rows) if r[0] == "Average")
    body = rows[3:end]
    values = pd.DataFrame({name: [_num(r[i]) for r in body] for name, i in cols.items()})
    summary = pd.DataFrame({name: [_num(rows[k][i]) for k in range(end, end + 3)] for name, i in cols.items()},
                           index=["Average", "SE", "P-Value"])
    return values, summary
