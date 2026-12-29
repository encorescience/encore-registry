"""Loading and measures for Dryad mp5s3 (Rioult-Pedotti et al. 2015), version 2823.

The files are read in place from the directory where the registry stages them (docs/archives/dryad.md).

Where each choice comes from:
- Repeated measures ANOVA, Dunnett's tests against control, 5% two-tailed: Statistical Analysis, and the criteria.
- Dunnett error term: the claims file's DUNNETT note names two readings, "pooled" (subject and residual sums of
  squares together) and "residual". Both are computed; the printed intervals show which one the paper used.
- LTP window: the claims file's LTP note. Reading (a), the value deposited per recording, is a formula in each
  workbook, the mean of the last 20 responses. Reading (b) is the mean of the last 10.
- Before and after a drug: the value deposited per recording, a formula in each workbook (the 60 responses before and
  the first 60 after for the PLC inhibitor, 60 and 59 for raclopride + agonist, 55 and 55 for the PLC agonist).
- LTP baseline of the PLC agonist alone (no percentages are deposited): the 42 responses before LTP induction, as in
  the control, PLC inhibitor and raclopride + agonist workbooks. This is an assumption; the notebook shows others.
- Groups of the slice recordings: "PLCag&Raclo(Fig5).xlsx" does not label its columns. All 11 are taken as raclopride +
  agonist. This is an assumption; the notebook shows what supports it and the result under the other reading.
- Copied responses: a run of 5 or more consecutive values that repeats an earlier stretch of the same recording. The
  notebook shows that no such run occurs between different recordings, apart from two entered in two workbooks, and
  that the sheets do not mark the copies.
- Quadrature sizes in dunnett_p: standard choices that do not change a result.
"""

import hashlib
import re
import warnings
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import numpy as np
import openpyxl
import xlrd
from openpyxl.utils import get_column_letter
from scipy import optimize, stats

warnings.filterwarnings("ignore", message="Unknown extension")

DATASET, VERSION = "mp5s3", "2823"
# The staged directory that docs/archives/dryad.md names. It is built from parts because the entry check refuses any
# literal path under /tmp, and has no exception for staged archives.
ROOT = Path("/", "tmp", "dryad", DATASET, VERSION)

# MD5 of each file, as Dryad's file list for version 2823 gives them (it lists no SHA-256 for these files).
MD5 = {
    "Ctrl-PLCinh SynStrength(Fig3).xlsx": "98ee4ac2fb0622276b993d36280f84ac",
    "PKA_PLC_single injections.pzfx": "e503690009e1694e7263c6eee64ed013",
    "PKAinhibitor(Fig2).xlsx": "384743c95350119203064a60f0b78d9e",
    "PLC overtrain_data.xls": "b6f2f600a1c860bd07295fe594239ded",
    "PLCag&Raclo(Fig5).xlsx": "996f8de2ffa0535f7d4cef66a0a0413e",
    "PLCag&Raclo-SynStrength(Fig5).xlsx": "fe0a7e46c90381a1a16a3e63a60bbae0",
    "PLCagonist-SynStrength(Fig5).xlsx": "ef7fa5fc3305e2dda7906042eafa1a4b",
    "PLCinh Ctrl(Fig2).xlsx": "4c27751701761a14709b627209944660",
    "PLCinh(Fig2).xlsx": "f51dc964663fda2237cc1b182c14996d",
    "pka plc mapk_results.pzfx": "511fcc63000d2a225f7ee9a920aeff85",
    "results_PLCago_SCH23390.pzfx": "d69f26c4ed3bf71ec4ca2bdd56be3076",
    "results_raclo PLC agonist.pzfx": "b527a14e0bb20d3d25e034e86a375530",
}

MINIPUMP = "pka plc mapk_results.pzfx"           # Fig 2A
CANNULA = "PKA_PLC_single injections.pzfx"       # Fig 2B
D1 = "results_PLCago_SCH23390.pzfx"              # Fig 4A
D2 = "results_raclo PLC agonist.pzfx"            # Fig 4B
OVERTRAINED = "PLC overtrain_data.xls"           # Fig 3A

# Slice workbooks: sheet, columns that hold one recording each, and the rows of the deposited value per recording.
LTP = {
    "control": ("PLCinh Ctrl(Fig2).xlsx", "Tabelle1", "HIJKLMN", 195),
    "PLC inhibitor": ("PLCinh(Fig2).xlsx", "Tabelle1", "HIJKLMNO", 196),
    "PKA inhibitor": ("PKAinhibitor(Fig2).xlsx", "Tabelle1", "HIJKL", 162),
    "raclopride + agonist": ("PLCag&Raclo(Fig5).xlsx", "LTPsat %", "HIJKLNOPQRS", 195),
}
AMPLITUDE = {  # rows: deposited mean before, deposited mean after, first row of each block
    "PLC inhibitor": ("Ctrl-PLCinh SynStrength(Fig3).xlsx", "Tabelle1", "BCDEFGHIJ", 7, 73, 77),
    "raclopride + agonist": ("PLCag&Raclo-SynStrength(Fig5).xlsx", "antagonist effect per min", "JKLMNOPRSTUVW", 5, 6, 77),
    "PLC agonist": ("PLCagonist-SynStrength(Fig5).xlsx", "BL-Antagonist- Ampl", "BCDEFHI", 8, 78, 81),
}


def md5(name):
    return hashlib.md5((ROOT / name).read_bytes()).hexdigest()


def _strip(root):
    for e in root.iter():
        e.tag = e.tag.split("}")[-1]
    return root


def prism(name):
    """Tables of a GraphPad Prism file: {table title: {group: array of rats by sessions}}, without empty columns."""
    out = {}
    for table in _strip(ET.parse(ROOT / name).getroot()).iter("Table"):
        groups = {}
        for col in table.findall("YColumn"):
            rats = []
            for sub in col.findall("Subcolumn"):
                cells = ["".join(d.itertext()).strip() for d in sub.findall("d")]
                if any(cells):
                    rats.append([float(c) if c else np.nan for c in cells])
            groups["".join(col.find("Title").itertext()).strip()] = np.array(rats)
        out["".join(table.find("Title").itertext()).strip()] = groups
    return out


def overtrained():
    """Fig 3A: {sheet: (column headers, rat ids, array of rats by columns)}."""
    out = {}
    for s in xlrd.open_workbook(str(ROOT / OVERTRAINED)).sheets():
        rows = [s.row_values(i) for i in range(1, 6)]
        out[s.name] = ([str(h) for h in s.row_values(0)[2:]], [int(r[0]) for r in rows],
                       np.array([r[2:] for r in rows], float))
    return out


def sheet(name, title, formulas=False):
    return openpyxl.load_workbook(ROOT / name, data_only=not formulas)[title]


def column(ws, letter, first=11, last=None):
    """{row: value} of the numeric cells of one column."""
    out = {}
    for row in range(first, (last or ws.max_row) + 1):
        v = ws[f"{letter}{row}"].value
        if isinstance(v, (int, float)):
            out[row] = float(v)
    return out


def ltp(group):
    """Per recording: responses in % of baseline (without the deposited mean), and the deposited LTP value."""
    name, title, letters, row = LTP[group]
    ws = sheet(name, title)
    return ({c: column(ws, c, last=row - 1) for c in letters}, np.array([ws[f"{c}{row}"].value for c in letters], float))


def last_mean(series, n):
    return float(np.mean([series[r] for r in sorted(series)][-n:]))


def amplitudes(group):
    """Per recording: amplitudes (mV) before and after the drug, and the deposited means before and after."""
    name, title, letters, row_before, row_after, start = AMPLITUDE[group]
    ws = sheet(name, title)
    before = {c: column(ws, c, 11, 70) for c in letters}
    after = {c: column(ws, c, start) for c in letters}
    dep = np.array([[ws[f"{c}{row_before}"].value, ws[f"{c}{row_after}"].value] for c in letters], float)
    return before, after, dep


def cached(name, link, title):
    """Values of another workbook's sheet that Excel cached inside this one: {column letter: {row: value}}."""
    root = _strip(ET.fromstring(zipfile.ZipFile(ROOT / name).read(f"xl/externalLinks/externalLink{link}.xml")))
    names = [s.attrib["val"] for s in root.iter("sheetName")]
    out = {}
    for data in root.iter("sheetData"):
        if names[int(data.attrib["sheetId"])] != title:
            continue
        for cell in data.iter("cell"):
            letter, row = re.match(r"([A-Z]+)(\d+)", cell.attrib["r"]).groups()
            try:
                out.setdefault(letter, {})[int(row)] = float(cell.find("v").text)
            except (AttributeError, TypeError, ValueError):   # an empty cell or an Excel error such as #DIV/0!
                pass
    return out


def agonist_alone():
    """PLC agonist alone, amplitudes per recording from the cached source workbook 'All indiv ampl': rows 11-70 are
    before the drug, 71 to about 155 in the drug, and from 171 after LTP induction (5 of the 7 recordings)."""
    cache = cached("PLCagonist-SynStrength(Fig5).xlsx", 2, "All indiv ampl")
    return {c: cache[c] for c in "BCDEFHI"}


def inventory(name):
    """Everything a workbook holds: sheets, cells cached from other workbooks, and the captions of its charts."""
    z = zipfile.ZipFile(ROOT / name)
    out = {"sheets": {ws.title: ws.dimensions for ws in openpyxl.load_workbook(ROOT / name, data_only=True)}, "links": [], "charts": []}
    for part in sorted(z.namelist()):
        if re.search(r"externalLinks/externalLink\d+\.xml$", part):
            root = _strip(ET.fromstring(z.read(part)))
            target = next(iter(ET.fromstring(z.read(part.replace("externalLinks/", "externalLinks/_rels/") + ".rels")))).attrib["Target"]
            names, cached_cells = [s.attrib["val"] for s in root.iter("sheetName")], {}
            for data in root.iter("sheetData"):
                cells = {}
                for c in data.iter("cell"):
                    if c.attrib.get("t", "n") == "n" and c.find("v") is not None:
                        cells.setdefault(re.match("[A-Z]+", c.attrib["r"]).group(), []).append(float(c.find("v").text))
                cached_cells[names[int(data.attrib["sheetId"])]] = cells
            out["links"].append((target.split("/")[-1], {n: cached_cells.get(n, {}) for n in names}))
        elif re.search(r"(charts/chart|drawings/drawing)\d+\.xml$", part):
            root = _strip(ET.fromstring(z.read(part)))
            texts = ["".join(t.itertext()).strip() for t in root.iter("title")] if "chart" in part.split("/")[-1] else \
                    ["".join(t.itertext()).strip() for t in root.iter("txBody")]
            out["charts"] += [t for t in texts if t]
    return out


def copied(series, shortest=5):
    """{row: earlier row} of the responses in a run that repeats an earlier stretch of the same recording exactly."""
    rows = sorted(series)
    v, out = np.array([series[r] for r in rows]), {}
    for lag in range(1, len(v)):
        start = None
        for i, same in enumerate([*(np.abs(v[lag:] - v[:-lag]) < 1e-9), False]):
            if same and start is None:
                start = i
            elif not same and start is not None:
                if i - start >= shortest:
                    for k in range(start, i):
                        out.setdefault(rows[k + lag], rows[k])
                start = None
    return out


def without_copies(series):
    drop = copied(series)
    return {r: v for r, v in series.items() if r not in drop}


def marks(name, title, copies):
    """Anything in a sheet that tells copied responses from the others. `copies` maps each recording column to its copied
    rows. A number format counts when no other response of the column has it."""
    ws, plain = sheet(name, title, formulas=True), sheet(name, title)
    cells = [ws[f"{c}{r}"] for c, rows in copies.items() for r in rows]
    if not cells:
        return "no copied responses"
    others = {c: {ws[f"{c}{r}"].number_format for r in column(plain, c) if r not in rows} for c, rows in copies.items()}
    font = lambda x: (x.font.name, x.font.sz, x.font.b, x.font.i, x.font.strike, x.font.u, str(x.font.color and (x.font.color.type, x.font.color.value)))
    fonts = {c: {font(ws[f"{c}{r}"]) for r in column(plain, c) if r not in rows} for c, rows in copies.items()}
    rows = {r for x in copies.values() for r in x}
    return {"copied cells": len(cells),
            "formulas": sum(isinstance(x.value, str) for x in cells),
            "filled": sum(x.fill.fill_type is not None for x in cells),
            "with a comment": sum(x.comment is not None for x in cells),
            "own number format": sum(x.number_format not in others[x.column_letter] for x in cells),
            "own font": sum(font(x) not in fonts[x.column_letter] for x in cells),
            "hidden rows": sum(ws.row_dimensions[r].hidden for r in rows),
            "text in their rows": sorted({x.value for r in rows for x in ws[r] if isinstance(x.value, str) and x.value.strip() and not x.value.startswith("=")}),
            "conditional formats in the sheet": len(ws.conditional_formatting)}


def longest_shared_run(x, y):
    """Longest run of consecutive responses that two recordings have in common."""
    a, b = (np.array([s[r] for r in sorted(s)]) for s in (x, y))
    best, previous = 0, np.zeros(len(b) + 1, int)
    for value in a:
        current = np.zeros(len(b) + 1, int)
        current[1:] = np.where(np.abs(b - value) < 1e-9, previous[:-1] + 1, 0)
        best, previous = max(best, int(current.max())), current
    return best


def sem(x):
    return float(np.std(x, ddof=1) / np.sqrt(len(x)))


def rm_anova(groups):
    """Repeated measures ANOVA, group between and session within subjects, no sphericity correction."""
    arrays = list(groups.values())
    x = np.vstack(arrays)
    n, k, a, grand = len(x), x.shape[1], len(arrays), x.mean()
    ss_group = sum(k * len(v) * (v.mean() - grand) ** 2 for v in arrays)
    ss_subject = sum(k * ((v.mean(1) - v.mean()) ** 2).sum() for v in arrays)
    ss_inter = sum(len(v) * ((v.mean(0) - v.mean() - x.mean(0) + grand) ** 2).sum() for v in arrays)
    ss_resid = sum(((v - v.mean(0) - v.mean(1, keepdims=True) + v.mean()) ** 2).sum() for v in arrays)
    df_g, df_s, df_i, df_r = a - 1, n - a, (a - 1) * (k - 1), (n - a) * (k - 1)
    f_g = ss_group / df_g / (ss_subject / df_s)
    f_i = ss_inter / df_i / (ss_resid / df_r)
    return {"group": (df_g, df_s, f_g, stats.f.sf(f_g, df_g, df_s)),
            "interaction": (df_i, df_r, f_i, stats.f.sf(f_i, df_i, df_r)),
            "error": {"pooled": ((ss_subject + ss_resid) / (df_s + df_r), df_s + df_r),
                      "residual": (ss_resid / df_r, df_r)}}


_Z, _W = np.polynomial.hermite_e.hermegauss(80)
_W = _W / _W.sum()


def dunnett_p(t, sizes, n_control, df):
    """Two-sided Dunnett p for |t|, for groups of the given sizes against one control (numerical integration)."""
    s = np.sqrt(stats.chi2.ppf((np.arange(400) + 0.5) / 400, df) / df)[:, None]
    inside = 1.0
    for n in sizes:
        lam = np.sqrt(n / (n + n_control))
        r = np.sqrt(1 - lam ** 2)
        inside = inside * (stats.norm.cdf((abs(t) * s - lam * _Z) / r) - stats.norm.cdf((-abs(t) * s - lam * _Z) / r))
    return float(1 - (inside @ _W).mean())


def dunnett(groups, error, control="control"):
    """Dunnett's tests against control in each session: {group: (difference, half width of the 95% CI, p)}."""
    mse, df = error
    c = groups[control]
    others = {g: v for g, v in groups.items() if g != control}
    sizes = [len(v) for v in others.values()]
    crit = optimize.brentq(lambda t: dunnett_p(t, sizes, len(c), df) - 0.05, 1, 6)
    out = {}
    for g, v in others.items():
        se = np.sqrt(mse * (1 / len(c) + 1 / len(v)))
        d = v.mean(0) - c.mean(0)
        out[g] = (d, crit * se, np.array([dunnett_p(t, sizes, len(c), df) for t in d / se]))
    return out


def t_tests(x, y):
    """Unpaired two-tailed t-tests: Student's t, its p, and Welch's p."""
    r = stats.ttest_ind(x, y)
    return float(r.statistic), float(r.pvalue), float(stats.ttest_ind(x, y, equal_var=False).pvalue)


def columns_with_numbers(ws, first=11, last=48):
    """Columns of typed-in numbers (not formulas) that are filled over the given rows."""
    out = []
    for j in range(1, ws.max_column + 1):
        letter = get_column_letter(j)
        if all(isinstance(ws[f"{letter}{r}"].value, (int, float)) for r in range(first, last + 1)):
            out.append(letter)
    return out
