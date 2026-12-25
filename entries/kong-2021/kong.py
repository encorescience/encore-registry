"""Loading and measures for the BA-dHPC recordings of Kong et al. (2021), Dryad 2z34tmpn0.

Kong, Kim, Park, Zweifel, Huh, Cho & Kim (2021), eLife, doi:10.7554/elife.72040.

The dataset holds processed Excel tables: one row per place cell, 500 ms rate histograms of the BA
cells, and cross-correlograms (CCs) exported from NeuroExplorer. It holds no spike times and no
tracking, so nothing upstream of these tables can be recomputed. Dryad gives files only to holders of
a token, so the registry places the pinned version in a directory of the runner (docs/archives/dryad.md,
"Staged, not streamed"), and the files are read there, in place, into memory.

Where the parameters come from (claims/kong-2021.yaml, header, unless another source is named):

- RATE_MIN 0.1 Hz, Z_MIN 3, WINDOW_S 0.1 s: M5. 10 ms bins and 2.5 s epochs: M5.
- Main Z and position of a CC peak: the "Peak Z-score" and "Peak Position" that NeuroExplorer wrote into
  the export. The first equals (highest bin - Background Mean) / Background Stdev. The paper's own program
  (KimLab-UW/Crosscorrelation, commit f016d43, program.py) selects pairs on these columns and on both
  rates, and the deposit's own 'Z-score' sheet lists the exported values. The Methods say "Z-scores were
  calculated by the mean and standard deviation of the corrected CC", which can also be read as the mean
  and SD of all 100 bins; `z_all` is that reading. Both values are blank for flat correlograms and for most of those whose highest
  value is shared by several bins.
  `z_background` gives such a pair a Z-score from the export's Background Mean and Stdev.
- One bin of one correlogram exceeds the maximum exported beneath it (2459.18 against a YMax of 32.73).
  `correlograms` leaves out any bin above its YMax, and `raw=True` keeps it.
- `lag`, used for Z-scores the export does not give, is the first of the highest bins.
- Cell types: M2. The file's position unit is a map pixel with no stated size. The cut-offs of 10 and 20
  are read off the authors' own fill colours (they are not in the paper), so the types are the deposit's.
  All field sizes are multiples of 9 cm^2, which suggests pixels of 3 cm. The paper's 25 cm would then
  end at pixel 18 (PROXIMAL_25CM), which the notebook shows as a variant.
- BA classes: the deposit's own labels (O7), or `classify_ba`, which applies M4 to the rate histograms.
- Regression, group tests and their choice by a Kolmogorov-Smirnov test: T1 to T4. The Methods name a
  "Kolmogorov-Smirnov normality test" and "SPSS or Prism" (Prism version 8). Prism computes the p-value of
  that test with Lilliefors' method (GraphPad Prism 8 Statistics Guide, "Choosing a normality test"), so the
  corrected test is taken, an assumption. `ks_normal`, the test without the correction, is the other reading.
  Dunn's p-values are multiplied by the number of comparisons, as in Prism (a standard choice).
"""

from __future__ import annotations

import hashlib
import re
from functools import lru_cache
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
from scipy import stats
from statsmodels.stats.diagnostic import lilliefors

DATASET = "2z34tmpn0"
VERSION = "142139"
STAGED = Path("/", "tmp", "dryad", DATASET, VERSION)   # where the registry places the pinned version

RATE_MIN, Z_MIN, WINDOW_S = 0.1, 3.0, 0.1
LAGS = np.arange(-50, 50) * 0.01 + 0.005               # bin centres; no bin is centred on zero
BA_BINS = np.arange(21) * 0.5 - 4.5                    # left edges of the BA histograms' bins, s
HPC_BINS = np.arange(22) * 0.5 - 5.5                   # left edges of the dHPC histograms' bins, s
NEST_MAX, PROXIMAL_MAX = 10, 20                        # peak.base.x, from the authors' fill colours
PROXIMAL_25CM = 18                                     # 10 + 25 cm / 3 cm, if a pixel is 3 cm
EPOCHS = ["pre-surge", "post-surge", "pre-pellet", "post-pellet"]
PELLET_OF = {"pre-surge": "pre-pellet", "post-surge": "post-pellet"}
TYPES = ["nest", "proximal", "distal"]

# The deposit's class codes, grouped by the headings of 'Cell classification'. NP, NPR and NR stand
# with "No response" there.
CLASS_OF = {"RT": "Robot", "RA": "Robot", "IR": "Robot", "PT": "Pellet", "PA": "Pellet", "IP": "Pellet",
            "PR": "Robot+Pellet", "PRI": "Robot+Pellet", "RTI": "Robot+Pellet", "RAI": "Robot+Pellet"}


# --- files -----------------------------------------------------------------------------------------

def files() -> pd.DataFrame:
    rows = [{"file": p.name, "bytes": p.stat().st_size, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
            for p in sorted(STAGED.iterdir()) if p.is_file()]
    return pd.DataFrame(rows)


@lru_cache(maxsize=None)
def sheet(workbook: str, name: str) -> tuple:
    """All values of one sheet, as a tuple of rows."""
    book = openpyxl.load_workbook(STAGED / f"{workbook}.xlsx", read_only=True, data_only=True)
    try:
        return tuple(book[name].iter_rows(values_only=True))
    finally:
        book.close()


def sheet_names(workbook: str) -> list[str]:
    book = openpyxl.load_workbook(STAGED / f"{workbook}.xlsx", read_only=True)
    try:
        return book.sheetnames
    finally:
        book.close()


def number(x) -> float:
    return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else np.nan


def cell_id(name: str) -> str:
    """'RT_HAB1_071615_TT3_1_tt_4' -> 'HAB1_071615_TT3_1_tt_04'. '_AMG2' and '_ANG' are typing slips."""
    name = name.replace("_AMG2", "2_AMG").replace("_ANG", "_AMG")
    m = re.search(r"(HA[BL]\d+_\d+_TT\d+_\d+)_tt_(\d+)", name)
    return f"{m.group(1)}_tt_{int(m.group(2)):02d}" if m else name


def rat(cell: str) -> str:
    return re.match(r"[A-Za-z]+\d*", cell).group(0)


# --- place cells -----------------------------------------------------------------------------------

def cell_type(x) -> np.ndarray:
    return np.where(x <= NEST_MAX, "nest", np.where(x <= PROXIMAL_MAX, "proximal", "distal"))


def _table(workbook: str, name: str) -> pd.DataFrame:
    rows = sheet(workbook, name)
    df = pd.DataFrame(rows[1:], columns=[str(c) for c in rows[0]])
    df = df.loc[:, [c for c in df.columns if c != "None"]]
    df = df[df.FileName.notna() & df.Cluster.notna() & (df.FileName != "FileName")]
    for c in df.columns:
        if c != "FileName":
            df[c] = pd.to_numeric(df[c], errors="coerce")
    df["type"] = cell_type(df["peak.base.x"])
    return df


def place_cells() -> pd.DataFrame:
    """The 319 place cells of the simultaneous recording, indexed by cell."""
    df = _table("dHPC_simultaneous_results", "Results")
    df.index = [f"{re.match(r'(HA[BL][0-9]+_[0-9]+_TT[0-9]+_[0-9]+)', f).group(1)}_tt_{int(c):02d}"
                for f, c in zip(df.FileName, df.Cluster)]
    df["rat"] = [rat(i) for i in df.index]
    return df


def place_cell_colours() -> pd.Series:
    """The fill colour of each place cell's Cluster entry, which the README says marks its type."""
    ws = openpyxl.load_workbook(STAGED / "dHPC_simultaneous_results.xlsx")["Results"]
    head = [c.value for c in ws[1]]
    f, k, x = (head.index(n) for n in ("FileName", "Cluster", "peak.base.x"))
    names = {"FFC00000": "distal", "FF800080": "proximal"}
    out = [(row[x].value, names.get(row[k].fill.fgColor.rgb if row[k].fill.fgColor.type == "rgb" else "theme",
                                    "nest"))
           for row in ws.iter_rows(min_row=2) if row[f].value and row[k].value and row[f].value != "FileName"]
    return pd.DataFrame(out, columns=["peak.base.x", "colour"])


def speeds() -> pd.DataFrame:
    return _table("dHPC_simultaneous_results", "spatial correlation_speed")


def opto_cells(effect: bool) -> pd.DataFrame:
    df = _table("OptoBA_dHPC_recording", "Behavior O" if effect else "Behavior X")
    df["rat"] = [rat(f) for f in df.FileName]
    return df


# --- BA cells --------------------------------------------------------------------------------------

def ba_cells() -> tuple[pd.DataFrame, np.ndarray]:
    """Per BA cell its deposited code and class, and the rates (session x bin x cell) in Hz.
    Sessions: pre-robot and post-robot aligned to the pellet, robot aligned to the robot activation."""
    s = sheet("BA_simultaneous_results", "Three sessions-Firing rates")
    cols = [j for j, x in enumerate(s[0]) if j > 0 and isinstance(x, str)]
    names = [cell_id(s[0][j]) for j in cols]
    rates = np.array([[[number(s[i][j]) for j in cols] for i in range(a, a + 21)] for a in (1, 24, 47)])
    c = sheet("BA_simultaneous_results", "Cell classification")
    code = {cell_id(r[1]): r[0] for r in c if r[1] and r[0]}
    inter = {cell_id(r[4]) for r in c if r[4]}
    df = pd.DataFrame(index=names)
    df["code"] = [code.get(n) for n in names]
    df["class"] = ["interneuron" if n in inter else CLASS_OF.get(code.get(n), "none") for n in names]
    df["rat"] = [rat(n) for n in names]
    return df, rates


def ba_normalised(names) -> np.ndarray:
    """The values of the five class sheets, which the paper plots as Z-scores (session x bin x cell)."""
    out = {}
    for name in ("Robot+pellet", "Robot", "Pellet", "Nestin", "No response"):
        s = sheet("BA_simultaneous_results", name)
        for j, x in enumerate(s[1]):
            if isinstance(x, str) and x.strip().startswith("HA"):
                out.setdefault(cell_id(x), np.array([[number(s[i][j]) for i in range(a, a + 21)]
                                                     for a in (2, 26, 50)]))
    return np.stack([out[n] for n in names], 2)


def ba_z(rates: np.ndarray) -> np.ndarray:
    """Z-scores against the baseline -5 to -1.5 s (M4). The deposited bins start at -4.5 s, so the
    baseline is the six bins from -4.5 to -1.5 s. A baseline without variance gives NaN."""
    base = rates[:, BA_BINS < -1.5]
    sd = base.std(1, keepdims=True)
    with np.errstate(all="ignore"):
        return np.where(sd > 0, (rates - base.mean(1, keepdims=True)) / sd, np.nan)


def classify_ba(z: np.ndarray, pellet_sessions=(0,)) -> np.ndarray:
    """M4 with readings O5: one bin with |Z| > 3 is enough."""
    robot = (np.abs(z[1][(BA_BINS >= -1.5) & (BA_BINS < 3)]) > Z_MIN).any(0)
    w = (BA_BINS >= -1.5) & (BA_BINS < 2)
    pellet = np.any([(np.abs(z[s][w]) > Z_MIN).any(0) for s in pellet_sessions], axis=0)
    return np.where(robot & pellet, "Robot+Pellet", np.where(robot, "Robot", np.where(pellet, "Pellet", "none")))


# --- cross-correlograms ----------------------------------------------------------------------------

_BLOCKS = {"pre-surge": ("Cross-correlation_BA-dHPC", "Pre-Surge_peak", "robot_outbound"),
           "post-surge": ("Cross-correlation_BA-dHPC", "Post-surge_peak", "robot_inbound"),
           "pre-pellet": ("Cross-correlation_BA-dHPC_pellet", "Pre-pellet_CC", "pre-pellet"),
           "post-pellet": ("Cross-correlation_BA-dHPC_pellet", "Post-pellet_CC", "post-pellet")}
_STATS = {"NumRefEvents": "n_ba", "Spikes": "n_hpc", "Filter Length": "time_s", "Mean Freq.(BA)>0.1": "rate_ba",
          "Mean Freq.(HP)>0.1": "rate_hpc", "Background Mean": "bg_mean", "Background Stdev": "bg_sd",
          "Peak Position": "peak_position"}


def correlograms(epoch: str, raw: bool = False) -> tuple[pd.DataFrame, np.ndarray]:
    """Every pair of one epoch: rates, the exported peak statistics, and the shift-corrected CC
    (pairs x 100 bins of 10 ms). The BA cell is the reference, so a negative lag is dHPC first.
    A bin above the maximum exported for its correlogram (YMax) is wrong and becomes NaN, unless `raw`.
    `attrs["repeated"]` lists the columns of a pair already read, which are dropped."""
    book, name, label = _BLOCKS[epoch]
    s = sheet(book, name)
    start = next(i for i, r in enumerate(s) if r[0] == "Bin Left" and str(s[i - 1][0]).lower() == label)
    where = {}
    for i in range(start + 101, min(start + 134, len(s))):
        k = s[i][0]
        if isinstance(k, str):
            where.setdefault("z_export" if k.startswith("Peak Z") else _STATS.get(k, k), i)
    cols = [j for j, x in enumerate(s[start]) if isinstance(x, str) and " vs" in x]
    cc = np.array([[number(s[i][j]) for i in range(start + 1, start + 101)] for j in cols])
    if not raw:
        top = np.array([number(s[where["YMax"]][j]) for j in cols])
        cc = np.where(cc > top[:, None] + 1e-3, np.nan, cc)
    rows = []
    for j in cols:
        h, b = re.split(r"\s+vs\.?\s+", s[start][j], maxsplit=1)
        rows.append({"title": s[start][j], "hpc": cell_id(h), "ba": cell_id(b),
                     **{k: number(s[where[k]][j]) for k in [*_STATS.values(), "z_export"]}})
    df = pd.DataFrame(rows)
    df.index = df.hpc + "|" + df.ba
    with np.errstate(all="ignore"):
        df["z_all"] = (np.nanmax(cc, 1) - np.nanmean(cc, 1)) / np.nanstd(cc, 1, ddof=1)
        df["z_background"] = (np.nanmax(cc, 1) - df.bg_mean) / df.bg_sd
    df["lag"] = LAGS[np.nanargmax(cc, 1)]
    keep = ~df.index.duplicated()
    out = df[keep].copy()
    first = {k: i for i, k in reversed(list(enumerate(df.index)))}
    out.attrs["repeated"] = [f"{df.title.iloc[i]} (same bins: {np.array_equal(cc[i], cc[first[df.index[i]]])})"
                             for i in np.flatnonzero(~keep)]
    return out, cc[keep]


def final_lists() -> dict[str, list[str]]:
    """The deposit's own lists of synchronous pairs, one per epoch."""
    out = {}
    for epoch, book, name, col in (("pre-surge", "Cross-correlation_BA-dHPC", "Final CC list", 0),
                                   ("post-surge", "Cross-correlation_BA-dHPC", "Final CC list", 2),
                                   ("pre-pellet", "Cross-correlation_BA-dHPC_pellet", "Final CC list for pellet", 1),
                                   ("post-pellet", "Cross-correlation_BA-dHPC_pellet", "Final CC list for pellet", 4)):
        titles = [r[col] for r in sheet(book, name) if isinstance(r[col], str) and " vs" in r[col]]
        out[epoch] = ["|".join(cell_id(x) for x in re.split(r"\s+vs\.?\s+", t, maxsplit=1)) for t in titles]
    return out


def eligible(cc: dict, rule: str, epoch: str) -> pd.Series:
    """Rate rule O4: 'a' the epoch tested, 'b' both surge epochs, 'c' all four epochs,
    'either' either surge epoch."""
    ok = {e: (cc[e].rate_ba > RATE_MIN) & (cc[e].rate_hpc > RATE_MIN) for e in EPOCHS}
    idx = cc[epoch].index
    ok = {e: v.reindex(idx, fill_value=False) for e, v in ok.items()}
    return {"a": ok[epoch], "b": ok["pre-surge"] & ok["post-surge"],
            "c": ok["pre-surge"] & ok["post-surge"] & ok["pre-pellet"] & ok["post-pellet"],
            "either": ok["pre-surge"] | ok["post-surge"]}[rule]


def synchronous(cc: dict, epoch: str, exclude_ba=frozenset(), rule="a", z="z_export", lists=None,
                position=None) -> pd.DataFrame:
    """The synchronous pairs of an epoch (M5), or, with `lists`, those the deposit lists for it. The peak's
    position is the exported one with the exported Z, and the computed lag otherwise."""
    d = cc[epoch]
    position = position or ("peak_position" if z == "z_export" else "lag")
    if lists is not None:
        out = d.loc[list(dict.fromkeys(k for k in lists[epoch] if k in d.index))].copy()
    else:
        out = d[eligible(cc, rule, epoch) & ~d.ba.isin(exclude_ba) & (d[z] > Z_MIN)
                & (d[position].abs() <= WINDOW_S)].copy()
    out["lead"] = np.where(out[position] < 0, "dHPC", "BA")
    out["epoch"] = epoch
    return out


def hpc_histograms() -> dict[str, np.ndarray]:
    """500 ms rates of the dHPC cells around the robot activation, from BA-dHPC_firing_rates.xlsx,
    first copy of each cell. The sheets label no bin; HPC_BINS is the alignment the CC rates confirm."""
    out = {}
    for name in ("Pre-surge_dHPC", "Post-surge_dHPC"):
        s = sheet("BA-dHPC_firing_rates", name)
        for i, r in enumerate(s):
            for j, x in enumerate(r):
                if isinstance(x, str) and re.search(r"HA[BL]\d", x) and " vs" not in x:
                    v = []
                    for q in range(i + 1, min(i + 23, len(s))):
                        if np.isnan(number(s[q][j])):
                            break
                        v.append(number(s[q][j]))
                    if len(v) == 22:
                        out.setdefault(cell_id(x), np.array(v))
    return out


def deposit_groups() -> pd.DataFrame:
    """The dHPC cells of BA-dHPC_firing_rates.xlsx under the deposit's own block labels ('Distal-Robot',
    'P+N-nonRobot' and so on), one row per listed pair. Only the post-surge sheet names the BA cell."""
    rows = []
    for epoch, name, heads in (("pre-surge", "Pre-surge_dHPC", [(1, 2), (27, 28), (60, 61), (86, 87)]),
                               ("post-surge", "Post-surge_dHPC", [(1, 3), (40, 42), (71, 73), (106, 108)])):
        s = sheet("BA-dHPC_firing_rates", name)
        for label_row, name_row in heads:
            labels = [(j, x) for j, x in enumerate(s[label_row]) if isinstance(x, str)]
            for j, x in enumerate(s[name_row]):
                if isinstance(x, str) and re.search(r"HA[BL]\d", x):
                    title = s[name_row - 1][j] if epoch == "post-surge" else None
                    m = re.search(r"vs\.?\s+(.*)", title) if isinstance(title, str) else None
                    rows.append({"epoch": epoch, "group": [v for k, v in labels if k <= j][-1], "hpc": cell_id(x),
                                 "ba": cell_id(m.group(1)) if m else None})
    return pd.DataFrame(rows)


# --- statistics ------------------------------------------------------------------------------------

def ks_normal(x) -> float:
    """Kolmogorov-Smirnov test against a normal with the sample's mean and SD, uncorrected."""
    x = np.asarray(x, float)
    return float(stats.kstest(stats.zscore(x, ddof=1), "norm").pvalue) if len(x) >= 4 and np.ptp(x) > 0 else np.nan


def lilliefors_p(x) -> float:
    """The same test with Lilliefors' correction for the estimated mean and SD (table, 0.001 to 0.99)."""
    x = np.asarray(x, float)
    return lilliefors(x, pvalmethod="table")[1] if len(x) >= 4 and np.ptp(x) > 0 else np.nan


def three_types(values, types, order=TYPES) -> pd.DataFrame:
    """T2 for each pair of groups: Bonferroni after one-way ANOVA (pooled error) and Dunn after
    Kruskal-Wallis, each corrected for all pairs of groups. `attrs` holds the two overall p-values and
    the KS p-value of each group."""
    v, t = np.asarray(values, float), np.asarray(types)
    g = [v[t == k] for k in order]
    n, df = len(v), len(v) - len(order)
    mse = sum(((x - x.mean()) ** 2).sum() for x in g) / df
    ranks = stats.rankdata(v)
    r = [ranks[t == k].mean() for k in order]
    ties = np.unique(v, return_counts=True)[1]
    var = n * (n + 1) / 12 - (ties ** 3 - ties).sum() / (12 * (n - 1))
    m, rows = len(order) * (len(order) - 1) // 2, []
    for i in range(len(order)):
        for j in range(i + 1, len(order)):
            w = 1 / len(g[i]) + 1 / len(g[j])
            pt = 2 * stats.t.sf(abs(g[i].mean() - g[j].mean()) / np.sqrt(mse * w), df)
            pz = 2 * stats.norm.sf(abs(r[i] - r[j]) / np.sqrt(var * w))
            rows.append({"a": order[i], "b": order[j], "mean_a": g[i].mean(), "mean_b": g[j].mean(),
                         "median_a": np.median(g[i]), "median_b": np.median(g[j]),
                         "p_bonferroni": min(1, pt * m), "p_dunn": min(1, pz * m)})
    out = pd.DataFrame(rows)
    out.attrs = {"anova_p": stats.f_oneway(*g).pvalue, "kruskal_p": stats.kruskal(*g).pvalue,
                 "ks_p": {k: ks_normal(x) for k, x in zip(order, g)},
                 "lilliefors_p": {k: float(lilliefors_p(x)) for k, x in zip(order, g)}, "n": {k: len(x) for k, x in zip(order, g)}}
    return out


def two_groups(a, b) -> dict:
    """T3: unpaired t-test and Mann-Whitney (two-sided), and the one the KS test with
    Lilliefors' correction picks (the t-test when neither group departs from normal at 0.05)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    out = {"n_a": len(a), "n_b": len(b), "mean_a": a.mean() if len(a) else np.nan,
           "mean_b": b.mean() if len(b) else np.nan, "p_t": np.nan, "p_mwu": np.nan}
    if len(a) > 1 and len(b) > 1:
        out["p_t"], out["p_mwu"] = stats.ttest_ind(a, b).pvalue, stats.mannwhitneyu(a, b).pvalue
    ks = [lilliefors_p(a), lilliefors_p(b)]
    out["ks_a"], out["ks_b"] = ks
    out["picked"] = "MWU" if any(k < 0.05 for k in ks) else "t"
    out["picked_uncorrected"] = "MWU" if any(ks_normal(x) < 0.05 for x in (a, b)) else "t"
    out["p"] = out["p_mwu"] if out["picked"] == "MWU" else out["p_t"]
    return out


def regress(x, y) -> dict:
    r = stats.linregress(np.asarray(x, float), np.asarray(y, float))
    return {"n": len(x), "r": r.rvalue, "p": r.pvalue, "slope": r.slope}


def repeated(values: np.ndarray) -> dict:
    """T1 on a cells x epochs array, first column the selected epoch. Repeated measures ANOVA and
    Friedman, with the first epoch against each other one: Bonferroni on the ANOVA's residual error and
    Dunn on the rank sums, both corrected for all pairs of epochs."""
    v = np.asarray(values, float)
    n, k = v.shape
    m = k * (k - 1) // 2
    col, row = v.mean(0), v.mean(1)
    df1, df2 = k - 1, (k - 1) * (n - 1)
    mse = ((v - col - row[:, None] + v.mean()) ** 2).sum() / df2
    f = n * ((col - v.mean()) ** 2).sum() / df1 / mse
    ranks = np.apply_along_axis(stats.rankdata, 1, v).sum(0)
    out = {"n": n, "means": col, "medians": np.median(v, 0), "anova_p": stats.f.sf(f, df1, df2),
           "friedman_p": stats.friedmanchisquare(*v.T).pvalue if k > 2 else np.nan,
           "ks_min_p": np.nanmin([ks_normal(c) for c in v.T])}
    out["p_bonferroni"] = [min(1, m * 2 * stats.t.sf(abs(col[0] - col[j]) / np.sqrt(2 * mse / n), df2))
                           for j in range(1, k)]
    out["p_dunn"] = [min(1, m * 2 * stats.norm.sf(abs(ranks[0] - ranks[j]) / np.sqrt(n * k * (k + 1) / 6)))
                     for j in range(1, k)]
    return out


def two_way_simple(groups: list[tuple]) -> list[float]:
    """T3 (c): each pair (a, b) of cells of a two-way design compared with the pooled error of all cells,
    Bonferroni-corrected for the number of pairs."""
    cells = [np.asarray(x, float) for pair in groups for x in pair]
    df = sum(len(x) for x in cells) - len(cells)
    mse = sum(((x - x.mean()) ** 2).sum() for x in cells) / df
    return [min(1, len(groups) * 2 * stats.t.sf(abs(np.mean(a) - np.mean(b))
                                                / np.sqrt(mse * (1 / len(a) + 1 / len(b))), df)) for a, b in groups]
