"""Loading and measures for DRYAD:m905qfv5j (Willett et al. 2016), version 220993.

The dataset is one Excel workbook, Data.xlsx. Its sheet "All Cells" has one row per neuron (27 male, 35 female)
with the value of each property of Tables 1 and 2. Further sheets, one per neuron, hold the current-step tables
the values were measured from, for 27 of the 62 neurons (and one neuron that is not in "All Cells").

Where each choice comes from:
- The test of each property (Student's t or Mann-Whitney U) is the one Tables 1 and 2 name for its row (each
  claim's criterion). Threshold p < 0.05, no correction (Statistics).
- Values are rounded to 10 decimals before a Mann-Whitney test, so that equal averages of three measurements that
  differ only in floating-point error count as ties. A standard choice that cannot change an outcome.
- The Mann-Whitney p uses the normal approximation with tie and continuity correction. The paper does not say
  which form was used; the exact and approximate p differ in the third decimal at these n. A standard choice.
- The ANCOVA of Figure 4C (voltage change on injected current, sex as factor, every neuron at every
  hyperpolarizing step; two readings of the effect) is the reading given in the claim's criterion.
- The permutation of sex between neurons is not in the paper. It shows what the ANCOVA gives when sex has no effect,
  since it counts the steps of one neuron as independent. It does not decide an outcome.
- The range of the FI slope (first current that evokes a spike, to the first whose rate persists for two consecutive
  stimuli) is the paper's (Data analysis). "Persists" is read as the same rate at that current and the next. It is
  used to check the filed slopes and for a variant.
- The dip test (Hartigan and Hartigan 1985) is not in the paper. It is shown as the field's usual test for
  bimodality and does not decide an outcome.
"""

from __future__ import annotations

import hashlib
import html
import io
import json
import re
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

DATASET, VERSION = "m905qfv5j", "220993"
# Dryad files need a token to download, so the registry stages the pinned version here (docs/archives/dryad.md).
STAGED = Path("/tmp") / "dryad" / DATASET / VERSION
FILE_LIST = f"https://datadryad.org/api/v2/versions/{VERSION}/files"

COLUMNS = dict(date=1, number=2, cell=3, dam=4, birth=5, age=6, temperature=7, offset=8, rmp=9, ir=10, tau=11,
               cap=12, rrir=13, rect=14, pct=15, sag=16, threshold=17, amplitude=18, halfwidth=19, ahp=20,
               ahp_time=21, delay=22, rheobase=23, fi=24, ir_after=27, change=28, under20=29, rms=30, rec_time=31,
               freq=32, mepsc_amp=33, decay=34)

# claim id -> column, label, unit, test the paper's table names, "Data structure" the table gives, and the paper's
# printed values (claims/willett-2016.yaml): mean and SEM of males and females, statistic, p.
PAPER = {
    "fig2b-ap-threshold": ("threshold", "AP threshold", "mV", "U", (-54.25, 0.98), (-55.16, 0.66), 400.0, 0.31),
    "fig2c-ahp-peak": ("ahp", "AHP peak", "mV", "t", (-8.87, 0.53), (-7.61, 0.51), 1.68, 0.10),
    "fig2d-delay-to-first-spike": ("delay", "Delay to first spike", "ms", "t", (445.3, 16.56), (455.5, 15.89), 0.44, 0.66),
    "fig2e-ap-half-width": ("halfwidth", "AP half-width", "ms", "U", (2.14, 0.10), (2.06, 0.04), 444.5, 0.70),
    "fig2f-ap-amplitude": ("amplitude", "AP amplitude", "mV", "U", (63.40, 1.13), (61.97, 1.62), 421.0, 0.47),
    "fig2g-ahp-time-to-peak": ("ahp_time", "AHP time to peak", "ms", "U", (38.05, 4.09), (34.83, 1.901), 458.5, 0.85),
    "table1-rheobase": ("rheobase", "Rheobase", "nA", "t", (0.059, 0.005), (0.069, 0.005), 0.03, 0.16),
    "fig3b-fi-slope": ("fi", "FI slope", "Hz/nA", "U", (356.3, 40.55), (365.7, 17.59), 369.5, 0.15),
    "table1-resting-potential": ("rmp", "Resting potential", "mV", "t", (-82.78, 1.65), (-86.10, 0.8644), 1.90, 0.06),
    "table1-input-resistance": ("ir", "Input resistance", "MOhm", "U", (337.6, 32.57), (278.6, 18.24), 397.0, 0.29),
    "fig4b-time-constant": ("tau", "Membrane time constant", "ms", "t", (22.53, 1.60), (20.38, 1.03), 1.18, 0.24),
    "table1-capacitance": ("cap", "Capacitance", "pF", "t", (70.53, 2.547), (78.28, 3.398), 1.17, 0.09),
    "table1-sag-index": ("sag", "Sag index", "", "U", (0.014, 0.002), (0.014, 0.002), 448.5, 0.74),
    "fig4d-rectified-range-resistance": ("rrir", "Rectified range input resistance", "MOhm", "U", (204.6, 16.4), (169.3, 9.5), 364.0, 0.13),
    "fig4e-inward-rectification": ("rect", "Inward rectification", "MOhm", "U", (132.9, 17.17), (109.3, 9.40), 426.0, 0.51),
    "fig4f-percent-inward-rectification": ("pct", "Inward rectification (%)", "%", "U", (62.83, 1.46), (62.53, 1.21), 464.0, 0.91),
    "fig5b-mepsc-frequency": ("freq", "mEPSC frequency", "Hz", "t", (4.73, 0.77), (4.19, 0.31), 0.73, 0.47),
    "fig5c-mepsc-amplitude": ("mepsc_amp", "mEPSC amplitude", "pA", "t", (16.22, 0.96), (16.35, 0.80), 0.10, 0.92),
    "fig5d-mepsc-decay": ("decay", "mEPSC decay", "ms", "t", (4.43, 0.19), (4.37, 0.16), 0.24, 0.81),
}
PROPERTIES = [v[0] for v in PAPER.values()]


def listed_digests() -> dict:
    """The SHA-256 of each file of the pinned version, from Dryad's public file list."""
    with urllib.request.urlopen(FILE_LIST, timeout=60) as r:
        return {f["path"]: f["digest"] for f in json.load(r)["_embedded"]["stash:files"]}


def open_workbook():
    """The workbook twice, read into memory: with stored values, and with formulas. Also the file's SHA-256."""
    data = (STAGED / "Data.xlsx").read_bytes()
    return (openpyxl.load_workbook(io.BytesIO(data), data_only=True), openpyxl.load_workbook(io.BytesIO(data)),
            hashlib.sha256(data).hexdigest())


def readmes() -> dict:
    """The dataset's two README files: name -> (SHA-256, list of paragraphs)."""
    md, docx = (STAGED / "README.md").read_bytes(), (STAGED / "README.docx").read_bytes()
    xml = zipfile.ZipFile(io.BytesIO(docx)).read("word/document.xml").decode()
    text = {"README.md": md.decode(), "README.docx": html.unescape(re.sub("<[^>]+>", "", xml.replace("</w:p>", "\n")))}
    return {k: (hashlib.sha256(b).hexdigest(), [x.strip() for x in text[k].splitlines() if x.strip()])
            for k, b in (("README.md", md), ("README.docx", docx))}


def load_cells(values) -> pd.DataFrame:
    """One row per neuron from "All Cells"; "N/A" becomes missing. `animal` is recording date and sex: the sheet has
    no rat identifier (an assumption, used only for the per-animal variants)."""
    s = values["All Cells"]
    rows, sex = [], None
    for r in range(1, s.max_row + 1):
        first = s.cell(r, 1).value
        if first in ("MALE", "FEMALE"):
            sex = "M" if first == "MALE" else "F"
        elif hasattr(first, "year"):
            rows.append(dict(sex=sex, row=r, **{k: s.cell(r, c).value for k, c in COLUMNS.items()}))
    d = pd.DataFrame(rows)
    d["temperature"] = d.temperature.astype(str).str.rstrip("°")
    for k in PROPERTIES + ["temperature", "ir_after", "change"]:
        d[k] = pd.to_numeric(d[k], errors="coerce")
    d["animal"] = d.sex + " " + d.date.dt.strftime("%m-%d")
    return d


def _find(s, text, column, low=1, high=None):
    return next((r for r in range(low, high or s.max_row + 1) if str(s.cell(r, column).value or "").strip() == text), None)


def load_tabs(values, formulas) -> dict:
    """The per-neuron sheets: `iv` (hyperpolarizing steps), `spikes` (depolarizing steps), `slopes` (the three FI
    slopes of each neuron, as stored and with the firing rate recomputed from the spike count of its own row), and
    `tabs` (one row per sheet)."""
    iv, spikes, slopes, tabs = [], [], [], []
    for name in values.sheetnames[2:]:
        s, f = values[name], formulas[name]
        sex = s["B1"].value.strip()[0]
        cell = "14d28041" if name == "14d28041F" else name        # the same neuron, spelled two ways
        top = _find(s, "Current", 2)
        for r in range(top + 1, top + 16):
            current, base, steady, dv = (s.cell(r, c).value for c in (2, 3, 4, 5))
            if isinstance(base, (int, float)) and isinstance(steady, (int, float)):
                iv.append(dict(cell=cell, sex=sex, current=round(current, 3), baseline=base, steady=steady, dv=dv))
        lowest = next((s.cell(r, 4).value for r in range(top, top + 20)
                       if str(s.cell(r, 1).value or s.cell(r, 2).value or "").startswith("Lowest Steady")), None)
        head = _find(s, "POSITIVE CURRENT STEPS ANALYSIS", 1)
        for series, c in enumerate((2, 7, 12), 1):
            for r in range(head + 2, head + 45):
                i, k, sec, hz = (s.cell(r, c + j).value for j in range(4))
                if not isinstance(i, (int, float)) or not isinstance(sec, (int, float)):
                    break
                if isinstance(k, (int, float)):
                    spikes.append(dict(cell=cell, sex=sex, series=series, row=r, current=round(i, 4), spikes=k,
                                       seconds=sec, hz_stored=hz, hz=k / sec))
            label = _find(s, "FI Slope", c + 2, head)
            stored, formula = s.cell(label, c + 3).value, str(f.cell(label, c + 3).value)
            m = re.match(r"=\([A-Z](\d+)-[A-Z](\d+)\)/", formula)
            own = np.nan
            if m:
                a, b = int(m[1]), int(m[2])
                rate = lambda r: (s.cell(r, c + 1).value or 0) / s.cell(r, c + 2).value
                own = (rate(a) - rate(b)) / (s.cell(a, c).value - s.cell(b, c).value)
            slopes.append(dict(cell=cell, sex=sex, series=series, stored=stored, own_row=own, formula=formula,
                               start=s.cell(b, c).value if m else np.nan, end=s.cell(a, c).value if m else np.nan))
        after = _find(s, "NEGATIVE CURRENT STEPS ANALYSIS AFTER PTX/TTX EXPOSURE", 1)
        tabs.append(dict(tab=name, cell=cell, sex=sex, dam=s.cell(4, 2).value or s.cell(3, 2).value, lowest=lowest,
                         ir_after=(s.cell(after + 2, 2).value or np.nan) if after else np.nan))
    return dict(iv=pd.DataFrame(iv), spikes=pd.DataFrame(spikes), slopes=pd.DataFrame(slopes), tabs=pd.DataFrame(tabs))


def slope_ranges(tabs) -> pd.DataFrame:
    """Each filed FI slope beside the paper's range rule (Data analysis), with the rate of every step taken from its
    own row: the first current with a spike, the first current from there whose rate is the same at the next step,
    and the slope of the line between those two points (`rule`; `rule_filed` uses the rates as filed). No such current,
    or none above the first, gives no slope."""
    rows = []
    for r in tabs["slopes"].itertuples():
        q = tabs["spikes"].query("cell == @r.cell and series == @r.series").sort_values("row")
        i, hz = q.current.to_numpy(), q.hz.to_numpy()
        fired = np.flatnonzero(hz > 0)
        a = fired[0] if len(fired) else None
        b = None if a is None else next((k for k in range(a, len(hz) - 1) if np.isclose(hz[k], hz[k + 1])), None)
        ok, filed_hz = b is not None and b > a, pd.to_numeric(q.hz_stored, errors="coerce").to_numpy(float)
        rows.append(dict(cell=r.cell, sex=r.sex, series=r.series, kind="formula" if r.formula.startswith("=") else "typed",
                         start=r.start, end=r.end, first_spike=np.nan if a is None else i[a],
                         first_repeat=np.nan if b is None else i[b], filed=r.stored, own_row=r.own_row,
                         rule=(hz[b] - hz[a]) / (i[b] - i[a]) if ok else np.nan,
                         rule_filed=(filed_hz[b] - filed_hz[a]) / (i[b] - i[a]) if ok else np.nan))
    return pd.DataFrame(rows)


def by_sex(d, column):
    return tuple(d.loc[d.sex == s, column].dropna().round(10).to_numpy() for s in "MF")


def compare(m, f, test):
    """Two-tailed test of males against females: (statistic, p). The U given is the smaller of the two, as Prism does."""
    if test == "t":
        r = stats.ttest_ind(m, f)
        return r.statistic, r.pvalue
    r = stats.mannwhitneyu(m, f, method="asymptotic")
    return min(r.statistic, len(m) * len(f) - r.statistic), r.pvalue


def difference(m, f):
    """Male minus female mean, with its 95% confidence interval (equal variances)."""
    ci = stats.ttest_ind(m, f).confidence_interval(0.95)
    return m.mean() - f.mean(), ci.low, ci.high


def leave_one_out(m, f, test):
    """Smallest and largest p when any one neuron is left out."""
    p = [compare(np.delete(m, i), f, test)[1] for i in range(len(m))] + \
        [compare(m, np.delete(f, i), test)[1] for i in range(len(f))]
    return min(p), max(p)


def test_property(d, claim) -> dict:
    """Run one property claim as its criterion says, print it beside the paper's values, and return the numbers."""
    col, label, unit, test, pm, pf, pstat, pp = PAPER[claim]
    m, f = by_sex(d, col)
    stat, p = compare(m, f, test)
    diff, low, high = difference(m, f)
    within = [abs(x.mean() - e[0]) <= e[1] for x, e in ((m, pm), (f, pf))]
    name = "Student's t" if test == "t" else "Mann-Whitney U"
    print(f"{label} ({unit or 'no unit'}), {name}, two-tailed")
    for sex, x, e, ok in (("male", m, pm, within[0]), ("female", f, pf, within[1])):
        print(f"  {sex:6s} n={len(x)}  mean {x.mean():.4g} +/- {x.std(ddof=1) / len(x) ** 0.5:.3g} SEM"
              f"   paper {e[0]} +/- {e[1]}   within tolerance: {ok}   range {x.min():.4g} to {x.max():.4g}")
    print(f"  {test} = {stat:.4g}, p = {p:.3f}   paper {test} = {pstat}, p = {pp}")
    print(f"  male minus female {diff:.3g}, 95% CI {low:.3g} to {high:.3g}")
    other = "U" if test == "t" else "t"
    print(f"  variants: the other test ({other}) p = {compare(m, f, other)[1]:.3f}; ", end="")
    a = d.dropna(subset=[col]).groupby(["sex", "animal"])[col].mean().reset_index()
    am, af = by_sex(a, col)
    ap = compare(am, af, test)[1]
    loo = leave_one_out(m, f, test)
    print(f"one mean per animal ({len(am)} male, {len(af)} female) {test} p = {ap:.3f}; "
          f"leaving out one neuron, p from {loo[0]:.4f} to {loo[1]:.3f}")
    print("  by animal, mean (n):", "; ".join(f"{k[1]} {v['mean']:.3g} ({int(v['size'])})" for k, v in
          d.dropna(subset=[col]).groupby(["sex", "animal"])[col].agg(["mean", "size"]).iterrows()))
    outcome = "not reproduced" if p < 0.05 else ("reproduced" if all(within) else "partially reproduced")
    print(f"  by the criterion: {outcome}")
    return dict(claim=claim, label=label, unit=unit, test=test, n=(len(m), len(f)), means=(m.mean(), f.mean()), stat=stat,
                p=p, diff=diff, low=low, high=high, within=within, p_animal=ap, loo=loo,
                paper=(pm, pf, pstat, pp), outcome=outcome)


def ancova(q) -> dict:
    """Voltage change on current with sex as factor, one observation per neuron and step. (a) difference in slope
    (sex by current interaction); (b) difference in elevation with a common slope."""
    full = smf.ols("dv ~ current * C(sex)", q).fit()
    common = smf.ols("dv ~ current + C(sex)", q).fit()
    none = smf.ols("dv ~ current", q).fit()
    fa, pa, _ = full.compare_f_test(common)
    fb, pb, _ = common.compare_f_test(none)
    return dict(n=len(q), neurons=q.groupby("sex").cell.nunique().to_dict(), df_a=int(full.df_resid),
                df_b=int(common.df_resid), Fa=fa, pa=pa, Fb=fb, pb=pb)


def permute_sex(q, seed, n=2000):
    """F of both readings of `ancova` with sex shuffled between neurons n times, all steps of a neuron moving together.
    Same nested models, fitted by least squares on arrays for speed. Returns an n x 2 array (slopes, elevations)."""
    rng = np.random.default_rng(seed)
    code, names = pd.factorize(q.cell)
    male = q.groupby("cell").sex.first().loc[names].eq("M").to_numpy(float)
    x, y, one = q.current.to_numpy(), q.dv.to_numpy(), np.ones(len(q))

    def rss(*columns):
        design = np.column_stack(columns)
        return ((y - design @ np.linalg.lstsq(design, y, rcond=None)[0]) ** 2).sum()

    none, out = rss(one, x), []
    for _ in range(n):
        g = rng.permutation(male)[code]
        common, full = rss(one, x, g), rss(one, x, g, g * x)
        out.append(((common - full) / (full / (len(q) - 4)), (none - common) / (common / (len(q) - 3))))
    return np.array(out)


def show(label, a):
    print(f"{label}: {a['neurons'].get('M', 0)} male, {a['neurons'].get('F', 0)} female, {a['n']} observations\n"
          f"   (a) slopes     F(1,{a['df_a']}) = {a['Fa']:.3f}, p = {a['pa']:.3g}\n"
          f"   (b) elevations F(1,{a['df_b']}) = {a['Fb']:.3f}, p = {a['pb']:.3g}")
