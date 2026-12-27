"""Loading and statistics for Zenodo record 15583892 (Collins et al. 2025, c-Fos after paroxetine discontinuation).

The record is one Excel workbook with one value per mouse, region and measure. `load` reads it into memory,
checks its MD5 and returns tidy tables. The statistics follow the COMMON METHOD of claims/collins-2025.yaml:

- scaling to percent of the SAL mean of the same day: paper, Methods, "c-Fos quantification", last sentence;
- two-way ANOVA, treatment by day, then Tukey: paper, Methods, "Statistical analysis";
- type III sums of squares, type II as a variant: claims file, "Details the paper leaves open";
- Tukey families T1, T2 and T3: claims file, same place. All use the ANOVA's residual mean square and
  residual degrees of freedom, with the Tukey-Kramer standard error for unequal groups;
- ROUT outliers at Q = 1% within each treatment-by-day group (reading O2): claims file, same place. The
  algorithm is Motulsky and Brown 2006 (doi:10.1186/1471-2105-7-123) for a constant (one parameter) model, read in
  full in Europe PMC (PMC1472692).
"""
import functools
import hashlib
import io
from urllib.parse import quote

import fsspec
import numpy as np
import openpyxl
import pandas as pd
from scipy import optimize, stats

RECORD = "15583892"  # zenodo:15583892/15583892, DOI 10.5281/zenodo.15583892
KEY = "c-Fos immunoreactivity in anxiety-related brain regions following paroxetine discontinuation.xlsx"
MD5 = "c0bbf7a5cf261fea54593ee9c8045b75"
URL = f"https://zenodo.org/api/records/{RECORD}/files/{quote(KEY)}/content"
DAY_SHEETS = {2: "Discontinuation day 2", 5: "Discontinuation day 5"}
EPM_SHEET = "EPM vs homecage (Suppl.)"
TREATMENTS = ["SAL", "CON", "DIS"]
RED = "FFFF0000"  # font colour the workbook uses for "significant outlier ... not included in ANOVA"


@functools.lru_cache(maxsize=1)
def read_bytes():
    """The workbook's bytes, streamed into memory and checked against the record's MD5."""
    with fsspec.open(URL, block_size=2**20) as f:
        data = f.read()
    found = hashlib.md5(data).hexdigest()
    if found != MD5:
        raise ValueError(f"MD5 {found} is not the record's {MD5}")
    return data


def _headers(ws, row=2):
    """(column, region, label as deposited, measure). The raphe blocks have two columns both labelled
    'c-Fos TPH2 (%)'; the second is c-Fos in TPH2-negative neurons (Summary sheet's order of definitions,
    confirmed in the notebook from the identity c-Fos = a*TPH2 + b*(1 - TPH2))."""
    region, seen, out = None, set(), []
    for c in range(3, ws.max_column + 1):
        region = ws.cell(row - 1, c).value or region
        label = ws.cell(row, c).value
        if label is None:
            continue
        measure = label.rsplit(" (", 1)[0]
        if (region, measure) in seen:
            measure = "c-Fos TPH2-"
        seen.add((region, measure))
        out.append((c, region, label, measure))
    return out


def load(data=None, block="Raw data:"):
    """Values of the two discontinuation sheets, one row per mouse, region and measure. Each sheet has two blocks, headed
    "Raw data:" (used throughout) and "Normalised data:" (percent of the SAL mean, checked against the raw ones).

    `value` is NaN where the sheet has text (`text`, "Region damaged"); `red` marks the red cells the sheet
    says were left out of the ANOVA."""
    wb = openpyxl.load_workbook(io.BytesIO(data or read_bytes()), data_only=True)
    rows = []
    for day, name in DAY_SHEETS.items():
        ws = wb[name]
        top = next(r for r in range(1, ws.max_row + 1) if ws.cell(r, 1).value == block)
        for r in range(top + 2, ws.max_row + 1):
            if ws.cell(r, 2).value not in TREATMENTS:
                break
            for c, region, label, measure in _headers(ws, top + 1):
                cell = ws.cell(r, c)
                number = isinstance(cell.value, (int, float))
                color = cell.font.color
                rows.append(dict(day=day, row=r, animal=ws.cell(r, 1).value, treatment=ws.cell(r, 2).value,
                                 region=region, label=label, measure=measure,
                                 value=float(cell.value) if number else np.nan,
                                 text=None if number else cell.value,
                                 red=bool(color is not None and color.type == "rgb" and color.rgb == RED)))
    df = pd.DataFrame(rows)
    df["mouse"] = "d" + df.day.astype(str) + "_" + df.animal.str.split("_").str[1]
    return df


def texts(data=None):
    """The workbook's own words: the Summary sheet, the measure labels and the notes of the day sheets, verbatim."""
    wb = openpyxl.load_workbook(io.BytesIO(data or read_bytes()), data_only=True)
    summary = wb.worksheets[0]
    lines = [f"[{summary.title}] " + " | ".join(str(c.value) for c in row if c.value is not None)
             for row in summary.iter_rows() if any(c.value is not None for c in row)]
    for name in DAY_SHEETS.values():
        ws = wb[name]
        lines.append(f"[{name}] measures: " + "; ".join(f"{region}: {label}" for _, region, label, _ in _headers(ws)))
        lines += [f"[{name}] {c.coordinate}: {c.value}" for row in ws.iter_rows() for c in row
                  if isinstance(c.value, str) and c.value.startswith("Red")]
    return lines


def load_epm(data=None):
    """The EPM against home cage sheet, percent of the home cage mean, one row per mouse and measure."""
    ws = openpyxl.load_workbook(io.BytesIO(data or read_bytes()), data_only=True)[EPM_SHEET]
    rows = []
    for r in range(3, ws.max_row + 1):
        for c, region, label, measure in _headers(ws):
            v = ws.cell(r, c).value
            number = isinstance(v, (int, float))
            rows.append(dict(animal=ws.cell(r, 1).value, group=ws.cell(r, 2).value, region=region,
                             measure=measure, value=float(v) if number else np.nan, text=None if number else v))
    return pd.DataFrame(rows)


def pick(df, region, measure, exclude=(), use_red=False):
    """One measure's mice that have a value, without the red cells (unless use_red) and without the mice in
    `exclude`, with `pct`, the percent of the SAL mean of the same day over the mice kept."""
    d = df[(df.region == region) & (df.measure == measure) & df.value.notna()]
    if d.empty:
        raise KeyError((region, measure))
    if not use_red:
        d = d[~d.red]
    d = d[~d.mouse.isin(list(exclude))].copy()
    sal = d[d.treatment == "SAL"].groupby("day").value.mean()
    d["pct"] = 100 * d.value / d.day.map(sal)
    return d


def _design(d, terms):
    a = np.array([[1, 0], [0, 1], [-1, -1]])[d.treatment.map(TREATMENTS.index).to_numpy()]
    b = np.where(d.day.to_numpy() == 2, 1, -1)[:, None]
    blocks = {"1": np.ones((len(d), 1)), "A": a, "B": b, "AB": a * b}
    return np.hstack([blocks[t] for t in terms])


def _rss(y, x):
    return float(((y - x @ np.linalg.lstsq(x, y, rcond=None)[0]) ** 2).sum())


def anova(d, col="pct", ss=3):
    """Two-way ANOVA, treatment by day, with type III (sum-to-zero contrasts) or type II sums of squares."""
    y = d[col].to_numpy()
    full = _rss(y, _design(d, ["1", "A", "B", "AB"]))
    dfe = len(y) - 6
    out = {"n": len(y), "dfe": dfe, "ms": full / dfe}
    for name, term, df1 in (("treatment", "A", 2), ("day", "B", 1), ("interaction", "AB", 2)):
        if ss == 3 or term == "AB":
            effect = _rss(y, _design(d, [t for t in ("1", "A", "B", "AB") if t != term])) - full
        else:
            other = "B" if term == "A" else "A"
            effect = _rss(y, _design(d, ["1", other])) - _rss(y, _design(d, ["1", "A", "B"]))
        f = effect / df1 / out["ms"]
        out[f"F_{name}"], out[f"p_{name}"] = f, float(stats.f.sf(f, df1, dfe))
    return out


def tukey(d, family, col="pct"):
    """Tukey-Kramer comparisons with the ANOVA's residual mean square. family 'T1': treatment means over both
    days (least-squares means, the unweighted mean of the two day cells, as in a two-way ANOVA's main effect);
    'T1w': the same with means over mice; 'T2': within each day; 'T3': all pairs of the six cells.
    Returns difference (second minus first) and p per pair."""
    a = anova(d, col)
    g = d.groupby(["treatment", "day"])[col].agg(["mean", "count"])
    pairs = [("SAL", "DIS"), ("CON", "DIS"), ("SAL", "CON")]

    def p(diff, se2, k):
        return float(stats.studentized_range.sf(abs(diff) / np.sqrt(a["ms"] * se2 / 2), k, a["dfe"]))

    out = {}
    if family == "T1":
        for s, t in pairs:
            diff = np.mean([g.loc[(t, k), "mean"] - g.loc[(s, k), "mean"] for k in (2, 5)])
            se2 = sum(1 / g.loc[(x, k), "count"] for x in (s, t) for k in (2, 5)) / 4
            out[f"{s}-{t}"] = (diff, p(diff, se2, 3))
    elif family == "T1w":
        m = d.groupby("treatment")[col].agg(["mean", "count"])
        for s, t in pairs:
            diff = m.loc[t, "mean"] - m.loc[s, "mean"]
            out[f"{s}-{t}"] = (diff, p(diff, 1 / m.loc[s, "count"] + 1 / m.loc[t, "count"], 3))
    else:
        for day in (2, 5):
            for s, t in pairs:
                diff = g.loc[(t, day), "mean"] - g.loc[(s, day), "mean"]
                se2 = 1 / g.loc[(s, day), "count"] + 1 / g.loc[(t, day), "count"]
                out[f"d{day} {s}-{t}"] = (diff, p(diff, se2, {"T2": 3, "T3": 6}[family]))
    return out


def rout_table(values, percentile="linear"):
    """ROUT (Motulsky and Brown 2006) on one group with a constant model, one row per value: distance from the robust
    centre, its P value, and `min_q`, the Q above which ROUT removes the value (NaN where it is not tested).

    From the article, Methods: a robust centre from a Lorentzian merit function; RSDR = P68 * N / (N - 1), with P68 the
    68.27 percentile of the absolute residuals, "using proportional interpolation between values that bracket" it;
    then, for ranks i = int(0.70 N) to N from the nearest to the farthest, a value and all beyond it are removed when
    its P is below Q (N - (i - 1)) / N. The article does not say how ranks map to percentiles, so `percentile` takes
    any of numpy's interpolating methods; "linear", numpy's default, is used and the others are shown in the notebook."""
    y = np.asarray(values, float)
    n = len(y)
    none = pd.DataFrame({"distance": np.nan, "p": np.nan, "min_q": np.nan}, index=range(n))
    if n < 4:
        return none

    def rsdr(c):
        return np.percentile(np.abs(y - c), 68.27, method=percentile) * n / (n - 1)

    centre = np.median(y)
    for _ in range(100):
        s = rsdr(centre)
        if s == 0:
            return none
        fit = optimize.minimize_scalar(lambda c: np.log1p(((y - c) / s) ** 2).sum(),
                                       bounds=(y.min(), y.max()), method="bounded", options={"xatol": 1e-10})
        if abs(fit.x - centre) < 1e-8 * s:
            break
        centre = fit.x
    r = np.abs(y - centre)
    out = pd.DataFrame({"distance": r, "p": 2 * stats.t.sf(r / rsdr(centre), n - 1), "min_q": np.nan})
    order, start = np.argsort(r), int(0.7 * n) - 1  # start counts from 0
    needed = out.p.to_numpy()[order[start:]] * n / (n - np.arange(start, n))
    out.loc[order[start:], "min_q"] = np.minimum.accumulate(needed)  # a removed value takes those beyond it along
    return out


def rout(values, q=0.01, percentile="linear"):
    """Positions of the values of one group that ROUT removes at Q = q."""
    return np.flatnonzero(rout_table(values, percentile).min_q < q).tolist()


def rout_mice(d, q=0.01, col="value", percentile="linear"):
    """The mice ROUT flags when run within each treatment-by-day group."""
    out = []
    for _, g in d.groupby(["day", "treatment"]):
        out += g.mouse.iloc[rout(g[col], q, percentile)].tolist()
    return out


def restore_order(df, region, measure, day):
    """The table with one column's values moved from animal order to the order SAL mice, then CON, then DIS.

    Two columns of the record hold their values in that order while the Animal and Treatment columns are in
    animal order (shown in the notebook, cells finding-vglut3-negative-order and finding-acc-order). The k-th
    value in the column is given to the k-th mouse after sorting the mice by treatment, then animal number."""
    out = df.copy()
    at = out[(out.region == region) & (out.measure == measure) & (out.day == day)].sort_values("row")
    target = at.assign(t=at.treatment.map(TREATMENTS.index)).sort_values(["t", "row"]).index
    out.loc[target, "value"] = at.value.to_numpy()
    return out


def wide(df, region, day):
    """One region and day as mice by measures, in sheet order, with the treatment."""
    d = df[(df.region == region) & (df.day == day)]
    w = d.pivot(index="row", columns="measure", values="value")
    w.insert(0, "treatment", d.drop_duplicates("row").set_index("row").treatment)
    w.index = d.drop_duplicates("row").set_index("row").mouse.reindex(w.index)
    return w


def groups(d):
    """Group sizes, raw range, and percent of SAL as mean, SEM (n - 1) and range."""
    g = d.groupby(["day", "treatment"])
    t = pd.DataFrame({"n": g.size(), "raw_min": g.value.min(), "raw_max": g.value.max(), "pct_mean": g.pct.mean(),
                      "pct_sem": g.pct.sem(), "pct_min": g.pct.min(), "pct_max": g.pct.max()})
    return t.reindex(pd.MultiIndex.from_product([(2, 5), TREATMENTS], names=["day", "treatment"]))


def report(d, title, families=("T1",), table=True):
    """Print the groups, the ANOVA (type III, and type II as a variant) and the Tukey comparisons."""
    a, b = anova(d), anova(d, ss=2)
    print(f"--- {title}: {a['n']} mice, residual df {a['dfe']}")
    if table:
        print(groups(d).round(2).to_string())
    for name, df1 in (("treatment", 2), ("day", 1), ("interaction", 2)):
        print(f"  {name:<12} F({df1},{a['dfe']}) = {a['F_' + name]:.4g}, p = {a['p_' + name]:.4g}"
              f"   (type II: F = {b['F_' + name]:.4g}, p = {b['p_' + name]:.4g})")
    for f in families:
        print(f"  Tukey {f}: " + "; ".join(f"{k} diff {v[0]:+.1f}, p = {v[1]:.3g}" for k, v in tukey(d, f).items()))
    return a


def within(d, expected):
    """Compare group means with the claim's expected values {(day, treatment): (value, tolerance)}."""
    m, ok = d.groupby(["day", "treatment"]).pct.mean(), []
    for k, (v, tol) in expected.items():
        ok.append(bool(abs(m[k] - v) <= tol))
        print(f"  day {k[0]} {k[1]}: {m[k]:.1f}, paper {v} +/- {tol}: {'within' if ok[-1] else 'OUTSIDE'}")
    return all(ok)
