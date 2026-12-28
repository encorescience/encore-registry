"""Load ZENODO:23645920 and run the tests of Martinez-Caballero et al. (2025).

The labels M1 to M4 are the shared methods in the header of
claims/martinez-caballero-2025.yaml, which cites the paper for each.

Sources of the choices made here:
- Group and variable names: readme.odt of the record.
- Two-way ANOVA with Exercise and Stress between subjects, three-way with Days within, Bonferroni,
  Welch's ANOVA and Games-Howell tests: the paper's Methods, "Statistical analysis" (M2 to M4).
- Type III sums of squares: the default of SPSS, which the paper used (M2). Type II is a variant.
- Outliers, |z| at or above 2 to the two decimals Table S1 prints: Methods, "Statistical analysis",
  and the supplement's Table S1 (M1). The sample standard deviation (n - 1) is the SPSS default; the
  paper does not name it.
"""
import functools
import hashlib
import io
import itertools
import re
import zipfile

import fsspec
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

RECORD = "23645920"  # a Zenodo record id pins a version; DOI 10.5281/zenodo.23645920
URL = "https://zenodo.org/api/records/" + RECORD + "/files/{}/content"
MD5 = {"data.csv": "8463b5e7ca0c88d4d41736ad70d641e0",
       "readme.odt": "a855d39235be54e66a492ca5de7b25e6"}
GROUPS = {1: "Control+Expl", 2: "VWR+Expl", 3: "Control+VISD", 4: "VWR+VISD"}
CE, VE, CV, VV = GROUPS.values()
PAIRS = list(itertools.combinations(GROUPS.values(), 2))


@functools.cache
def read(key):
    """One file of the record as bytes, streamed into memory once, with its MD5 checked."""
    with fsspec.open(URL.format(key), block_size=2**20) as f:
        raw = f.read()
    if hashlib.md5(raw).hexdigest() != MD5[key]:
        raise ValueError(f"{key} does not have the MD5 the record gives")
    return raw


def readme():
    """The text of readme.odt, one line per paragraph."""
    odt = zipfile.ZipFile(io.BytesIO(read("readme.odt"))).read("content.xml").decode()
    return re.sub(r"<[^>]+>", " ", re.sub(r"</text:(p|h)>", "\n", odt))


def load():
    """The table, one row per mouse, with factor names added. Blank cells become NaN."""
    d = pd.read_csv(io.BytesIO(read("data.csv")), sep=";", decimal=",", encoding="utf-8-sig",
                    na_values=[" "])
    d["group"] = d.GROUP.map(GROUPS)
    d["exercise"] = d.WHEEL.map({1: "Control", 2: "VWR"})
    d["stress"] = d.STRESS.map({1: "Expl", 2: "VISD"})
    return d


def zscores(d, y, by_group=True):
    v = d[y]
    if by_group:
        g = v.groupby(d.group)
        return (v - g.transform("mean")) / g.transform("std")
    return (v - v.mean()) / v.std()


def screen(d, y, by_group=True):
    """Blank the values of y with |z| at or above 2 (to two decimals), in one pass."""
    out = d.copy()
    out.loc[zscores(d, y, by_group).abs().round(2) >= 2, y] = np.nan
    return out


def _rss(x, y):
    beta = np.linalg.lstsq(x, y, rcond=None)[0]
    return float(((y - x @ beta) ** 2).sum())


def _codes(t):
    e = np.where(t.exercise == "VWR", 1.0, -1.0)
    s = np.where(t.stress == "VISD", 1.0, -1.0)
    return np.ones(len(t)), e, s, e * s


def anova(d, y, ss=3):
    """Two-way ANOVA (M2): F, error df and p of Stress, Exercise and the interaction."""
    t = d[["exercise", "stress", y]].dropna()
    v = t[y].to_numpy(float)
    one, e, s, es = _codes(t)
    full = np.column_stack([one, e, s, es])
    dfe = len(t) - 4
    mse = _rss(full, v) / dfe
    if ss == 3:
        num = {"Stress": _rss(np.column_stack([one, e, es]), v),
               "Exercise": _rss(np.column_stack([one, s, es]), v)}
        num = {k: r - _rss(full, v) for k, r in num.items()}
    else:
        both = _rss(np.column_stack([one, e, s]), v)
        num = {"Stress": _rss(np.column_stack([one, e]), v) - both,
               "Exercise": _rss(np.column_stack([one, s]), v) - both}
    num["StressxExercise"] = _rss(np.column_stack([one, e, s]), v) - _rss(full, v)
    return pd.DataFrame([{"effect": k, "F": q / mse, "df_error": dfe, "p": stats.f.sf(q / mse, 1, dfe)}
                         for k, q in num.items()]).set_index("effect")


def describe(d, y):
    g = d.groupby("group")[y].agg(["count", "mean", "std"]).loc[list(GROUPS.values())]
    g["sem"] = g["std"] / np.sqrt(g["count"])
    return g


def marginal(d, y):
    """Unweighted marginal means of the two levels of each factor."""
    m = describe(d, y)["mean"]
    return {"Expl": (m[CE] + m[VE]) / 2, "VISD": (m[CV] + m[VV]) / 2,
            "Control": (m[CE] + m[CV]) / 2, "VWR": (m[VE] + m[VV]) / 2}


def posthoc(d, y):
    """Every pair with the ANOVA's pooled error (M3). p_a is for a comparison within a level of the
    other factor (reading a), and is empty for the two pairs that cross both factors. p_b is
    multiplied by the six pairs (reading b). p_raw has no correction, for every pair."""
    g = describe(d, y)
    dfe = int(g["count"].sum()) - 4
    mse = float(((g["count"] - 1) * g["std"] ** 2).sum() / dfe)
    rows = []
    for a, b in PAIRS:
        diff = g["mean"][b] - g["mean"][a]
        t = diff / np.sqrt(mse * (1 / g["count"][a] + 1 / g["count"][b]))
        p = 2 * stats.t.sf(abs(t), dfe)
        simple = (a.split("+")[0] == b.split("+")[0]) or (a.split("+")[1] == b.split("+")[1])
        rows.append({"pair": f"{b} - {a}", "diff": diff, "t": t, "p_a": p if simple else np.nan,
                     "p_b": min(1.0, 6 * p), "p_raw": p})
    return pd.DataFrame(rows).set_index("pair")


def welch(d, y):
    """Welch's ANOVA over the four groups (M4)."""
    g = describe(d, y)
    k = len(g)
    w = g["count"] / g["std"] ** 2
    grand = (w * g["mean"]).sum() / w.sum()
    lam = ((1 - w / w.sum()) ** 2 / (g["count"] - 1)).sum()
    f = ((w * (g["mean"] - grand) ** 2).sum() / (k - 1)) / (1 + 2 * (k - 2) / (k**2 - 1) * lam)
    df2 = (k**2 - 1) / (3 * lam)
    return {"F": f, "df1": k - 1, "df2": df2, "p": stats.f.sf(f, k - 1, df2)}


def games_howell(d, y):
    g = describe(d, y)
    rows = []
    for a, b in PAIRS:
        va, vb = g["std"][a] ** 2 / g["count"][a], g["std"][b] ** 2 / g["count"][b]
        diff = g["mean"][b] - g["mean"][a]
        df = (va + vb) ** 2 / (va**2 / (g["count"][a] - 1) + vb**2 / (g["count"][b] - 1))
        q = abs(diff) / np.sqrt((va + vb) / 2)
        rows.append({"pair": f"{b} - {a}", "diff": diff, "df": df,
                     "p": stats.studentized_range.sf(q, 4, df)})
    return pd.DataFrame(rows).set_index("pair")


def levene(d, y):
    """p of Levene's test centred on the mean and on the median (M4 leaves this open)."""
    v = [x[y].dropna() for _, x in d.groupby("group")]
    return {c: stats.levene(*v, center=c).pvalue for c in ("mean", "median")}


def cpp(d):
    """Three-way ANOVA, Exercise and Stress between and Days within, Type III, and the simple effect
    of Days in each group with the pooled within-subject error. With two days, the within-subject
    effects are the tests of the difference Post-C - Pre-C, and the between-subject effects those of
    the mean of the two."""
    t = d.dropna(subset=["PREC", "POSTC"]).copy()
    t["change"], t["level"] = t.POSTC - t.PREC, (t.POSTC + t.PREC) / 2
    dfe = len(t) - 4
    x = np.column_stack(_codes(t))
    fit = sm.OLS(t.change.to_numpy(), x).fit()
    names = ["Days", "DaysxExercise", "DaysxStress", "DaysxStressxExercise"]
    rows = [{"effect": n, "F": f**2, "df_error": dfe, "p": p}
            for n, f, p in zip(names, fit.tvalues, fit.pvalues)]
    lev = anova(t, "level").reset_index()
    table = pd.concat([pd.DataFrame(rows), lev]).set_index("effect")
    simple = []
    for name in GROUPS.values():
        c = t[t.group == name].change
        f = c.mean() ** 2 * len(c) / fit.mse_resid
        simple.append({"group": name, "n": len(c), "pre": t[t.group == name].PREC.mean(),
                       "post": t[t.group == name].POSTC.mean(), "change": c.mean(), "F": f,
                       "df_error": dfe, "p": stats.f.sf(f, 1, dfe),
                       "p_paired_t": stats.ttest_1samp(c, 0).pvalue})
    return table, pd.DataFrame(simple).set_index("group")


def cpp_type2(d):
    """Type II tests of the CPP effects, a variant (the criterion prescribes Type III). Each effect is
    adjusted for the effects that do not contain it, so Days is the test of the mean change over all
    mice. The error is that of the full model, as in `cpp`."""
    t = d.dropna(subset=["PREC", "POSTC"]).copy()
    t["change"], t["level"] = t.POSTC - t.PREC, (t.POSTC + t.PREC) / 2
    dfe = len(t) - 4
    within = anova(t, "change", ss=2).rename(index={"Stress": "DaysxStress", "Exercise": "DaysxExercise",
                                                    "StressxExercise": "DaysxStressxExercise"})
    mse = _rss(np.column_stack(_codes(t)), t.change.to_numpy()) / dfe
    f = len(t) * t.change.mean() ** 2 / mse
    days = pd.DataFrame([{"effect": "Days", "F": f, "df_error": dfe, "p": stats.f.sf(f, 1, dfe)}]).set_index("effect")
    return pd.concat([days, within, anova(t, "level", ss=2)])


# ---- The criteria of the claims file, as functions of the table and of the open readings -----------

def _sig(p):
    return bool(p < 0.05)


def pair_p(ph, pair, family):
    """p of a pair under a Bonferroni reading (M3). The two pairs that cross both factors exist only
    in the family of six, as the criteria say."""
    pa = ph.p_a[pair]
    return ph.p_b[pair] if family == "b" or np.isnan(pa) else pa


def cpp_table(d, screened=False, by_group=True):
    """The mice in the CPP analysis: all with both values, or without |z| at or above 2 (reading b),
    with z within the group as that reading says, or over all mice (by_group=False)."""
    if screened:
        a, b = screen(d, "PREC", by_group), screen(d, "POSTC", by_group)
        d = d.assign(PREC=a.PREC, POSTC=b.POSTC)
    return d.dropna(subset=["PREC", "POSTC"])


def judge(d, family="a", ss=3, cpp_screened=False, cpp_by_group=True):
    """The outcome of every testable claim, by its criterion, under one set of readings."""
    out = {}
    r, p_, n = "reproduced", "partially_reproduced", "not_reproduced"

    def two(y):
        return anova(d, y, ss), posthoc(d, y)

    a, h = two("PTOA")
    k = f"{CV} - {CE}"
    pat = _sig(a.p["StressxExercise"]) and not _sig(a.p["Stress"]) and not _sig(a.p["Exercise"])
    down = h["diff"][k] < 0 and _sig(pair_p(h, k, family))
    out["fig2a-visd-reduces-open-arm-time"] = r if pat and down else p_ if down else n
    ps = [pair_p(h, f"{VV} - {CV}", family), pair_p(h, f"{VV} - {CE}", family)]
    out["fig2a-exercise-stress-not-different"] = n if any(map(_sig, ps)) else r

    ra = rb = 0
    for y in ("ECA", "TOTALE"):
        a, h = two(y)
        m = marginal(d, y)
        ra += sum(h["diff"][f"{g} - {CE}"] > 0 and _sig(pair_p(h, f"{g} - {CE}", family)) for g in (CV, VE))
        rb += int(_sig(a.p["Stress"]) and m["VISD"] > m["Expl"])
        rb += int(_sig(a.p["Exercise"]) and m["VWR"] > m["Control"])
    best = max(ra, rb)
    out["table1-closed-and-total-entries-increase"] = r if best == 4 else p_ if best else n

    w, gh = welch(d, "LCA"), games_howell(d, "LCA")
    out["epm-closed-arm-latency-welch"] = n if not _sig(w["p"]) else p_ if (gh.p < 0.05).any() else r

    a, h = two("LDIPS")
    pat = _sig(a.p["StressxExercise"]) and not _sig(a.p["Stress"]) and not _sig(a.p["Exercise"])
    lower, sig = h["diff"][k] < 0, _sig(pair_p(h, k, family))
    out["fig2b-visd-shortens-dip-latency"] = (
        r if pat and lower and sig else
        p_ if lower and (sig or _sig(a.p["StressxExercise"])) else n)
    k2 = f"{VV} - {CV}"
    out["fig2b-exercise-prevents-dip-latency-effect"] = r if h["diff"][k2] > 0 and _sig(pair_p(h, k2, family)) else n

    w, gh = welch(d, "DIPS"), games_howell(d, "DIPS")
    s = sum(gh["diff"][f"{VV} - {g}"] < 0 and _sig(gh.p[f"{VV} - {g}"]) for g in (CE, VE))
    out["fig2c-fewer-dips-exercise-stress"] = n if not _sig(w["p"]) or s == 0 else r if s == 2 else p_
    out["dip-frequency-anova-no-effect"] = n if (anova(d, "DIPS", ss).p < 0.05).any() else r

    a, h = two("FGR")
    m = marginal(d, "FGR")
    s = int(_sig(a.p["Stress"]) and m["VISD"] < m["Expl"])
    s += int(_sig(a.p["Exercise"]) and m["VWR"] > m["Control"])
    out["fig2d-grooming-frequency-main-effects"] = [n, p_, r][s]
    s = sum(h["diff"][f"{g} - {CE}"] < 0 and _sig(pair_p(h, f"{g} - {CE}", family)) for g in (CV, VE))
    out["fig2d-visd-or-running-alone-reduce-grooming"] = (
        r if s == 2 and _sig(a.p["StressxExercise"]) else p_ if s else n)
    out["fig2d-exercise-prevents-grooming-reduction"] = r if h["diff"][k2] > 0 and _sig(pair_p(h, k2, family)) else n
    ps = [pair_p(h, f"{VV} - {VE}", family), pair_p(h, f"{VV} - {CE}", family)]
    out["fig2d-exercise-stress-grooming-like-non-stressed"] = n if any(map(_sig, ps)) else r

    a = anova(d, "TGR", ss)
    m = marginal(d, "TGR")
    up = _sig(a.p["Exercise"]) and m["VWR"] > m["Control"]
    other = _sig(a.p["Stress"]) or _sig(a.p["StressxExercise"])
    out["fig2e-exercise-increases-grooming-time"] = n if not up else p_ if other else r
    w, gh = welch(d, "TGR"), games_howell(d, "TGR")
    s = _sig(w["p"]) + _sig(gh.p[k2]) if gh["diff"][k2] > 0 else 0
    out["fig2e-exercise-stress-groom-longer"] = [n, p_, r][s]
    out["grooming-latency-no-effect"] = (
        n if (anova(d, "LGR", ss).p < 0.05).any() or _sig(welch(d, "LGR")["p"]) else r)

    a, h = two("DI")
    s = sum(h["diff"][f"{g} - {CE}"] > 0 and _sig(pair_p(h, f"{g} - {CE}", family)) for g in (CV, VE))
    out["fig2f-visd-or-running-alone-raise-di"] = (
        r if s == 2 and _sig(a.p["StressxExercise"]) else p_ if s else n)
    out["fig2f-exercise-prevents-di-increase"] = r if h["diff"][k2] < 0 and _sig(pair_p(h, k2, family)) else n
    out["fig2f-exercise-stress-di-like-control"] = n if _sig(pair_p(h, f"{VV} - {CE}", family)) else r
    out["figs1-social-interaction-no-effect"] = n if (anova(d, "ISI", ss).p < 0.05).any() else r

    # the CPP criteria name Type III sums of squares, so `ss` does not apply to them
    table, simple = cpp(cpp_table(d, cpp_screened, cpp_by_group))
    days = _sig(table.p["Days"]) and simple.change.mean() > 0
    others = (table.p.drop("Days") < 0.05).any()
    out["fig3-cpp-days-effect"] = n if not days else p_ if others else r
    own = _sig(simple.p[VE]) and simple.change[VE] > 0
    rest = (simple.p.drop(VE) < 0.05).any()
    out["fig3-cpp-only-running-group"] = n if not own else p_ if rest else r
    return pd.Series(out)
