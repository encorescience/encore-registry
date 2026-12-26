"""Loading and statistics for Figshare 11447811 version 2, the data of Mes et al. (2020).

The item is one workbook with two sheets, read into memory from Figshare. Where each choice comes from:

- Two-way ANOVA on treatment and time, Student's t-test, Tukey-Kramer post hoc test: the paper's
  Methods, "Statistical analyses", as the claims file gives them.
- Type III sums of squares with sum-to-zero contrasts decide where types differ, as an assumption the
  claims file makes (the paper names no type). Type II and sequential sums are shown beside them.
- Outlier readings (a) to (e): the claims file. Squared deviation from the mean over the variance,
  against chi-squared with 1 df at 95% (3.84), is its assumed form of the paper's "chi-squared test".
  The variance is the sample variance (n - 1), a standard choice.
- Relative expression: the deposited values, divided by the three-week control mean of the measure
  (Methods, "Relative transcript abundance"). The scaling cannot change an F or a p.
- SGR by the paper's definition: Methods, section 2.3, whose equation reads "SGR = (ln (BMf) - ln (BMi))
  x 100 / t", "t is the experimental time in days". The text under paper/ lacks the equation line; it is
  quoted from page 3 of the published PDF (https://edepot.wur.nl/517329). The claims file gives the same
  form, and 21 and 56 days for three and eight weeks.
- AICc of models with and without sex and the interaction: Methods, "Statistical analyses". Models in
  which sex interacts are left out, as only one three-week exercised fish is male.
- Shapiro-Wilk and Levene tests of the residuals: a standard choice, as the paper names no test for "all
  data reached normality". They decide nothing.
"""
import hashlib
import io
import itertools

import fsspec
import numpy as np
import openpyxl
import pandas as pd
import requests
import statsmodels.api as sm
from scipy import stats
from statsmodels.formula.api import ols

ARTICLE, VERSION = "11447811", "2"           # figshare:11447811/2
MD5 = "d45bbf31ed891b23d28bdd31a181a23a"     # of the one file of version 2, rsos191640_si_002.xlsx
CHI2_CUT = stats.chi2.ppf(0.95, 1)
READINGS = {"a": "as deposited", "b": "one per group", "c": "repeated per group",
            "d": "one over all", "e": "repeated over all"}
GENES, REGIONS = ["syt", "bdnf", "pcna", "neurod"], ["Dl", "Dm", "Vv"]


def files(version=VERSION, article=ARTICLE):
    """The file list of a version of an item, from Figshare's public API."""
    r = requests.get(f"https://api.figshare.com/v2/articles/{article}/versions/{version}", timeout=60)
    r.raise_for_status()
    return r.json()["files"]


def workbook(formulas=False):
    """The pinned workbook, read into memory; `formulas` gives the formulas in place of their values."""
    f = files()[0]
    with fsspec.open(f"https://ndownloader.figshare.com/files/{f['id']}", block_size=2**20) as h:
        raw = h.read()
    if hashlib.md5(raw).hexdigest() != MD5:
        raise ValueError("the file read does not have the MD5 of the file this entry was written for")
    return openpyxl.load_workbook(io.BytesIO(raw), data_only=not formulas)


def start_masses(values, formulas):
    """Columns A to C of the first sheet: every value under Weight, and whether its cell is a formula."""
    a, b = values["Morphometric data"], formulas["Morphometric data"]
    d = pd.DataFrame([{"row": i, "treatment": a.cell(i, 1).value.strip(), "mass": a.cell(i, 2).value,
                       "formula": b.cell(i, 2).value if isinstance(b.cell(i, 2).value, str) else None}
                      for i in range(2, a.max_row + 1) if a.cell(i, 2).value is not None])
    return d


def fish_table(values):
    """Columns E to N of the first sheet: one row per fish, with its start and end measurements."""
    names = ["fish", "pit", "treatment", "sex", "time", "length_start", "mass_start", "length_end",
             "mass_end", "sgr_deposited"]
    rows = [[c.value for c in r[4:14]] for r in values["Morphometric data"].iter_rows(min_row=2)]
    d = pd.DataFrame([r for r in rows if r[0] is not None], columns=names)
    d["sex"] = d.sex.str.upper()
    d["sgr_definition"] = sgr(d, 21, 56)
    return d


def sgr(d, days3, days8):
    """The paper's definition: (ln final - ln initial mass) x 100 / t, t in days."""
    return 100 * np.log(d.mass_end / d.mass_start) / d.time.map({"3 weeks": days3, "8 weeks": days8})


def expression_table(values):
    """The second sheet, one row per fish. `Exercise` there is the `Exercised` of the first sheet."""
    names = ["assay", "sample", "time", "treatment", "sex", "length", "mass"]
    names += [f"{g}_{r}" for r in REGIONS for g in GENES]
    d = pd.DataFrame([[c.value for c in r] for r in values["Gene expression data"].iter_rows(min_row=2)],
                     columns=names)
    d["treatment"] = d.treatment.replace({"Exercise": "Exercised"})
    return d.astype({c: float for c in names[7:]})


def relative(d, measure):
    """Rows with a value, scaled so that the three-week control mean is 1."""
    d = d[["treatment", "time", measure]].dropna().copy()
    d[measure] /= d.loc[(d.treatment == "Control") & (d.time == "3 weeks"), measure].mean()
    return d


def drop_outliers(d, y, by, repeat):
    """Remove the value farthest from the mean when its squared deviation over the variance exceeds
    3.84, in each group of `by` (or over all values when `by` is None), once or until none exceeds it."""
    dropped = []
    for idx in ([list(g.index) for _, g in d.groupby(by)] if by else [list(d.index)]):
        while len(idx) > 2:
            v = d.loc[idx, y]
            x = (v - v.mean()) ** 2 / v.var()
            if x.max() <= CHI2_CUT:
                break
            dropped.append(x.idxmax())
            idx.remove(x.idxmax())
            if not repeat:
                break
    return d.drop(dropped)


def readings(d, y, by=("treatment", "time")):
    by = list(by)
    return {"a": d, "b": drop_outliers(d, y, by, False), "c": drop_outliers(d, y, by, True),
            "d": drop_outliers(d, y, None, False), "e": drop_outliers(d, y, None, True)}


def anova(d, y, interaction, typ):
    """Residual df and {effect: (F, p)}. `typ` is 3, 2, "treatment first" or "time first" (sequential)."""
    a, b = "C(treatment, Sum)", "C(time, Sum)"
    first, second = (b, a) if typ == "time first" else (a, b)
    fit = ols(f"y ~ {first} {'*' if interaction else '+'} {second}", d.rename(columns={y: "y"})).fit()
    t = sm.stats.anova_lm(fit, typ=typ if isinstance(typ, int) else 1)
    names = {a: "treatment", b: "time", f"{a}:{b}": "interaction", f"{b}:{a}": "interaction"}
    return int(fit.df_resid), {names[k]: (t.F[k], t["PR(>F)"][k]) for k in t.index if k in names}


def effects(d, y, interaction):
    """Exercised minus control and eight minus three weeks, each averaged over the other factor, with
    95% confidence intervals, from the sum-to-zero model."""
    fit = ols(f"y ~ C(treatment, Sum) {'*' if interaction else '+'} C(time, Sum)",
              d.rename(columns={y: "y"})).fit()
    out = {}
    for name, term in (("treatment", "C(treatment, Sum)[S.Control]"), ("time", "C(time, Sum)[S.3 weeks]")):
        lo, hi = fit.conf_int().loc[term]
        out[name] = (-2 * fit.params[term], -2 * hi, -2 * lo)
    return out


def tukey(d, y):
    """Tukey-Kramer p for every pair of the four groups (C3, C8, E3, E8)."""
    g = {k[0][0] + k[1][0]: v[y].to_numpy() for k, v in d.groupby(["treatment", "time"]) if len(v) > 1}
    p = stats.tukey_hsd(*g.values()).pvalue
    names = list(g)
    return {f"{names[i]}-{names[j]}": p[i, j] for i, j in itertools.combinations(range(len(names)), 2)}


def group_means(d, y):
    return {k[0][0] + k[1][0]: v[y].mean() for k, v in d.groupby(["treatment", "time"])}


def analyse(d, y, interaction, paper_df):
    """Every outlier reading and type of sums of squares, and the reading that decides: the first of (a)
    to (e) with a residual df the paper prints (tried in the order given), else (a) as an assumption."""
    sets = readings(d, y)
    types = [3, 2] if interaction else [3, "treatment first", "time first"]
    res = {k: {t: anova(q, y, interaction, t) for t in types} for k, q in sets.items()}
    decides = next((k for df in paper_df for k in sets if res[k][3][0] == df), None)
    return {"sets": sets, "res": res, "decides": decides or "a", "df_matched": decides is not None,
            "y": y, "interaction": interaction, "paper_df": paper_df}


def show(an, terms, paper, pairs=()):
    """Print the readings for the effects a claim names, beside the paper's F and p."""
    y = an["y"]
    print(f"{y}: residual df the paper prints {' or '.join(map(str, an['paper_df']))}; deciding reading "
          f"({an['decides']})" + ("" if an["df_matched"] else ", as no reading gives that df"))
    for t in terms:
        print(f"  paper, {t}: F = {paper[t][0]}, p {paper[t][1]}")
    for k, by_type in an["res"].items():
        q = an["sets"][k]
        print(f"({k}) {READINGS[k]}: n = {len(q)}, dropped {len(an['sets']['a']) - len(q)}")
        for typ, (df, eff) in by_type.items():
            if not terms:
                break
            label = f"type {typ}" if isinstance(typ, int) else f"sequential, {typ}"
            if not an["interaction"] and typ == 3:
                label = "types II and III"
            print(f"    {label:29s} " + "; ".join(
                f"{t} F(1,{df}) = {eff[t][0]:.3f}, p = {eff[t][1]:.4g}" for t in terms))
        size = effects(q, y, an["interaction"])
        for t in terms:
            if t in size:
                e = size[t]
                print(f"    {'exercised - control' if t == 'treatment' else '8 - 3 weeks':29s} "
                      f"{e[0]:.4g} (95% CI {e[1]:.4g} to {e[2]:.4g})")
        if pairs:
            tk = tukey(q, y)
            print("    Tukey-Kramer p                " + "; ".join(
                f"{a} {tk[a]:.4g}" if a in tk else f"{a} not computed (a group of one)" for a in pairs))
        print("    group means                   " + ", ".join(
            f"{g} {v:.4g}" for g, v in group_means(q, y).items()))


def deciding(an, typ=3):
    """The deciding reading's data and its {effect: (F, p)}."""
    return an["sets"][an["decides"]], an["res"][an["decides"]][typ][1]


def show_definition(fish):
    """The growth-rate tests on SGR by the paper's definition, as a variant. The sampling days are given
    only in weeks, so the last lines give the range of each p over a few days either side (a standard
    robustness check, not a choice that decides anything)."""
    an = analyse(fish, "sgr_definition", True, [203])
    days3, days8 = (19, 23), (54, 58)
    show(an, [], {}, ["C3-E3", "C8-E8"])
    for k, by_type in an["res"].items():
        for typ, (df, eff) in by_type.items():
            print(f"({k}) type {typ}: " + "; ".join(
                f"{t} F(1,{df}) = {f:.3f}, p = {p:.4g}" for t, (f, p) in eff.items()))
    if "grid" in fish.attrs:                     # the same grid serves the four growth rate claims
        grid = fish.attrs["grid"]
    else:
        grid = fish.attrs["grid"] = day_grid(fish, days3, days8)
    print(f"p over sampling days {days3[0]} to {days3[1]} and {days8[0]} to {days8[1]} (as deposited, type 3):")
    print("  " + "; ".join(f"{c} {grid[c].min():.3g} to {grid[c].max():.3g}" for c in grid))


def day_grid(fish, days3, days8):
    """The type III and Tukey-Kramer p of SGR by the paper's definition, for each pair of sampling days."""
    grid = []
    for a, b in itertools.product(range(days3[0], days3[1] + 1), range(days8[0], days8[1] + 1)):
        d = fish.assign(z=sgr(fish, a, b))
        eff, tk = anova(d, "z", True, 3)[1], tukey(d, "z")
        grid.append({**{t: eff[t][1] for t in eff}, "C3-E3": tk["C3-E3"], "C8-E8": tk["C8-E8"]})
    return pd.DataFrame(grid)


# Each tested ANOVA claim: the measure, whether the paper's model has the interaction, whether the claim is
# that the effects are present (True) or absent (False), the effects and Tukey-Kramer pairs its criterion
# names, and the direction of the group means it needs.
CLAIMS = {
    "body-mass-time-effect": ("mass_end", True, True, ["time"], [], None),
    "body-mass-no-treatment-main-effect": ("mass_end", True, False, ["treatment"], [], None),
    "body-mass-higher-eight-weeks": ("mass_end", True, True, ["interaction"], ["C8-E8"], lambda m: m["E8"] > m["C8"]),
    "body-mass-no-difference-three-weeks": ("mass_end", True, False, [], ["C3-E3"], None),
    "sgr-higher-with-exercise": ("sgr_deposited", True, True, ["treatment"], ["C8-E8"], lambda m: m["E8"] > m["C8"]),
    "sgr-no-difference-three-weeks": ("sgr_deposited", True, False, [], ["C3-E3"], None),
    "sgr-time-effect": ("sgr_deposited", True, True, ["time"], [], None),
    "sgr-no-interaction": ("sgr_deposited", True, False, ["interaction"], [], None),
    "syt-dl-control-three-weeks-highest": ("syt_Dl", True, True, ["treatment", "interaction"],
                                           ["C3-C8", "C3-E3", "C3-E8"], lambda m: max(m, key=m.get) == "C3"),
    "syt-dl-no-time-effect": ("syt_Dl", True, False, ["time"], [], None),
    "syt-dm-no-effects": ("syt_Dm", False, False, ["time", "treatment"], [], None),
    "syt-vv-higher-with-exercise": ("syt_Vv", False, True, ["treatment"], [], lambda m: m["E3"] + m["E8"] > m["C3"] + m["C8"]),
    "syt-vv-no-time-effect": ("syt_Vv", False, False, ["time"], [], None),
    "bdnf-dl-no-effects": ("bdnf_Dl", False, False, ["time", "treatment"], [], None),
    "bdnf-dm-no-effects": ("bdnf_Dm", False, False, ["time", "treatment"], [], None),
    "bdnf-vv-higher-with-exercise": ("bdnf_Vv", False, True, ["treatment"], [], lambda m: m["E3"] + m["E8"] > m["C3"] + m["C8"]),
    "bdnf-vv-no-time-effect": ("bdnf_Vv", False, False, ["time"], [], None),
    "pcna-dl-higher-with-exercise": ("pcna_Dl", False, True, ["treatment"], [], lambda m: m["E3"] + m["E8"] > m["C3"] + m["C8"]),
    "pcna-dl-higher-at-both-times": ("pcna_Dl", False, True, ["treatment"], [], lambda m: m["E3"] > m["C3"] and m["E8"] > m["C8"]),
    "pcna-dl-no-time-effect": ("pcna_Dl", False, False, ["time"], [], None),
    "pcna-dm-no-effects": ("pcna_Dm", False, False, ["time", "treatment"], [], None),
    "pcna-vv-no-effects": ("pcna_Vv", False, False, ["time", "treatment"], [], None),
    "neurod-dm-decreases-over-time": ("neurod_Dm", False, True, ["time"], [], lambda m: m["C3"] + m["E3"] > m["C8"] + m["E8"]),
    "neurod-dm-no-treatment-effect": ("neurod_Dm", False, False, ["treatment"], [], None),
    "neurod-dl-no-effects": ("neurod_Dl", False, False, ["time", "treatment"], [], None),
    "neurod-vv-no-effects": ("neurod_Vv", False, False, ["time", "treatment"], [], None),
}


def data_for(measure, fish, expr):
    return fish if measure in fish else relative(expr, measure)


def robustness(fish, expr, start):
    """For each claim, the p farthest from the claim (the largest of the effects claimed present, the
    smallest of those claimed absent) under each outlier reading with type III sums, and under the other
    types with the values as deposited. The first row is the t-test on `start`, the start
    masses of the fish. A star marks a p, or a direction, that does not fit the claim."""
    rows, cache = {}, {}
    row = {}
    for k, d in readings(start, "mass", ["treatment"]).items():
        p = stats.ttest_ind(*(d.mass[d.treatment == t] for t in ("Exercised", "Control"))).pvalue
        row[f"({k})"] = f"{p:.2g}" + ("" if p >= 0.05 else "*")
    rows["initial-mass-no-difference"] = row
    todo = dict(CLAIMS)
    todo.update({f"{c} (by the definition)": ("sgr_definition",) + v[1:] for c, v in CLAIMS.items() if v[0] == "sgr_deposited"})
    for claim, (y, inter, present, terms, pairs, direction) in todo.items():
        if y not in cache:
            cache[y] = analyse(data_for(y, fish, expr), y, inter, [])
        an, row = cache[y], {}
        for k, by_type in an["res"].items():
            tk, means = tukey(an["sets"][k], y), group_means(an["sets"][k], y)
            for typ, (_, eff) in by_type.items():
                if typ != 3 and k != "a":
                    continue
                p = [eff[t][1] for t in terms] + [tk.get(q, np.nan) for q in pairs]
                worst = (np.max if present else np.min)(p)
                fits = (worst < 0.05 if present else worst >= 0.05) and (direction is None or direction(means))
                name = f"({k})" if typ == 3 else {2: "(a) II", "treatment first": "(a) seq. treat.",
                                                  "time first": "(a) seq. time"}[typ]
                row[name] = f"{worst:.2g}" + ("" if fits else "*")
        rows[claim] = row
    return pd.DataFrame(rows).T.fillna("")


def model_choice(expr):
    """AICc of each gene's model, relative to the lowest, and the treatment and time p (type III) in it."""
    t, w, s = "C(treatment, Sum)", "C(time, Sum)", "C(sex, Sum)"
    forms = {"treatment + time": f"y ~ {t} + {w}", "with interaction": f"y ~ {t} * {w}",
             "with sex": f"y ~ {t} + {w} + {s}", "with both": f"y ~ {t} * {w} + {s}"}
    rows = {}
    for m in [f"{g}_{r}" for r in REGIONS for g in GENES]:
        d = expr[["treatment", "time", "sex", m]].dropna().rename(columns={m: "y"})
        fits = {k: ols(f, d).fit() for k, f in forms.items()}
        a = {}
        for k, f in fits.items():
            n, q = f.nobs, f.df_model + 2                 # coefficients and the variance
            a[k] = -2 * f.llf + 2 * q + 2 * q * (q + 1) / (n - q - 1)
        best = min(a, key=a.get)
        p = sm.stats.anova_lm(fits[best], typ=3)["PR(>F)"]
        rows[m] = {**{k: round(v - a[best], 2) for k, v in a.items()}, "lowest": best,
                   "treatment p": round(p[t], 3), "time p": round(p[w], 3)}
    return pd.DataFrame(rows).T


def diagnostics(fish, expr):
    """Residuals of each measure's model: Shapiro-Wilk p, Levene p over the four groups, and, for all but
    SGR, which can be near zero, the same Shapiro-Wilk test and the ANOVA p with log values."""
    rows = {}
    for y, inter in dict((v[0], v[1]) for v in CLAIMS.values()).items():
        d = data_for(y, fish, expr)
        out = {}
        for name, v in (("", d), ("log ", d.assign(**{y: np.log(d[y])}))):
            if name and y == "sgr_deposited":
                continue
            fit = ols(f"y ~ C(treatment, Sum) {'*' if inter else '+'} C(time, Sum)", v.rename(columns={y: "y"})).fit()
            out[name + "Shapiro p"] = stats.shapiro(fit.resid).pvalue
            if not name:
                out["Levene p"] = stats.levene(*[g[y] for _, g in v.groupby(["treatment", "time"])]).pvalue
            else:
                out.update({f"log {k} p": p for k, (_, p) in anova(v, y, inter, 3)[1].items()})
        rows[y] = {k: f"{v:.2g}" for k, v in out.items()}
    return pd.DataFrame(rows).T.fillna("")
