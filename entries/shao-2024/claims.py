"""How the claims of claims/shao-2024.yaml are judged on the regional values (method blocks M2, M3 and M6).

READINGS. Every open detail that M2 and M3 list is run under each of its readings. A reading of the regions is
(tissue, voxels, lobes, mtl), see `bbb.regional_values`. A reading of the model is (size, race, sex main effect):
size "gcv" (Friedman's criterion, penalty 2, the SAS default) or "cv" (10-fold cross-validation); race "candidate" or
"forced"; the refit without or with a sex main effect beside an age x sex term.

ADOPTED. Where readings disagree on a claim of absence, the criterion asks for the one the paper best supports. It
was chosen from the paper's text, but not blind: trial fits of gray matter kw, CBF and ATT under both sizes and both
ways of race had been seen by then. The choice is "cv", because the Methods say 10-fold cross-validation and that is the only
10-fold option of the SAS procedure; race "forced", because the Results say race "was included as a covariate in
the following statistical analyses"; no added sex main effect, because the Methods refit "the basis functions
selected by MARS"; GM and WM from each person's segmentation, the only tissue segmentation in the Methods; all
voxels and all labels, because the Methods name no restriction; and the amygdala in the MTL, as the same group
lists it (doi:10.3389/fnins.2020.571480, "MTL (amygdala, hippocampus and parahippocampal gyrus)").

ASSUMED. Two points the criteria leave open, each shown under every choice:
- Whose slope must match when a free model gives the sexes different slopes (`knee`). Both sexes must comply, because
  Supplementary file 1a prints the same gray matter slope for females and males, and 1b and 1c head the column
  "Slope for female and male". Females alone, males alone and the mean of the two are shown beside it (`knee_rules`).
- The voxel-wise mask. "most" (covered in more than half of the scans) is adopted over "all", because 4 of the 15
  locations in Supplementary file 1d and 1e lie outside "all" and none outside "most". This was decided after the
  results under both masks had been seen. It decides one outcome, fig5a. In fig5b both masks
  agree here, but a cluster that decides it in "all" joined by faces is near the size limit, and on another processor
  type that reading lost the hippocampus.

THE SEX TERM. The criteria on a sex level ask for "the sex term" of the model. That is the coefficient of sex, whether
or not the model also holds an age x sex term (`sex_level`). The difference averaged over the ages of the sample
is shown beside it and decides nothing, as it can come from age x sex terms alone.
"""
import zlib
from concurrent.futures import ProcessPoolExecutor
from itertools import product

import numpy as np
import pandas as pd

import bbb

TISSUE, VOXELS, LOBES, MTLS = ("subject", "tpm", "aal"), ("all", "gm"), ("all", "apart"), ("3", "2")
ROI = list(product(TISSUE, VOXELS, LOBES, MTLS))
MODEL = list(product(("cv", "gcv"), ("forced", "candidate"), (False, True)))
ADOPTED_ROI, ADOPTED_MODEL = ("subject", "all", "all", "3"), ("cv", "forced", False)
SEEDS = (0, 1000, 2000, 3000, 4000)

# Supplementary file 1a to 1c: threshold ages (None for N.A.), and the terms the tables report.
KW_KNOT = {"Gray matter": 62, "White matter": 62, "Frontal lobe": None, "Temporal lobe": None, "Parietal lobe": 19,
           "ACC": 36, "PCC": 19, "Precuneus": 19, "Caudate": 62, "Putamen": None, "Amygdala": None,
           "Hippocampus": 19, "PHG": None, "MTL": None}
KW_AXS = ("Temporal lobe", "Parietal lobe", "Hippocampus", "PHG", "MTL")
CBF_KNOT = {r: 22 for r in bbb.REGIONS} | {"Caudate": 29, "Amygdala": 52, "PHG": 52, "MTL": 52}
ATT_KNOT = {r: 36 for r in bbb.REGIONS} | {"Temporal lobe": 69, "Parietal lobe": 43, "Hippocampus": 52, "MTL": 52}
ATT_SEX = ("Gray matter", "White matter", "Frontal lobe", "Temporal lobe", "ACC", "Putamen", "Amygdala")


def seed(claim, add=0):
    return zlib.crc32(f"shao-2024/{claim}".encode()) + add


def variant(region, roi):
    """The part of a region reading that bears on a region."""
    tissue, voxels, lobes, mtl = roi
    if region == "Gray matter":
        return (tissue,)
    if region == "White matter":
        return ("subject" if tissue == "subject" else "tpm",)
    if region in ("Temporal lobe", "Parietal lobe"):
        return (voxels, lobes)
    return (voxels, mtl) if region == "MTL" else (voxels,)


def all_regional_values(arr, mask, aal, names, tpm):
    """{(measure, region, variant): values of the 186 scans}."""
    V = {}
    for roi in ROI:
        if all((m, r, variant(r, roi)) in V for m in bbb.MAPS for r in bbb.REGIONS):
            continue
        t = bbb.regional_values(arr, mask, aal, names, tpm, *roi)
        for m in bbb.MAPS:
            for r in bbb.REGIONS:
                V.setdefault((m, r, variant(r, roi)), t[m][r].to_numpy())
    return V


# ---------------------------------------------------------------- free models (step A)

def _fit(job):
    key, y, age, sex, race, size, race_mode, sd = job
    ok = np.isfinite(y)
    return key, bbb.mars(y[ok], age[ok], sex[ok], race[ok], race_mode, cv_rng=np.random.default_rng(sd) if size == "cv" else None)


class Models:
    """MARS fits by (measure, region, variant, size, race, claim seed), made in parallel once and kept."""

    def __init__(self, V, tab, workers=4):
        self.V, self.tab, self.terms, self.workers = V, tab, {}, workers
        self.v = (tab.age.to_numpy(float), tab.sex.to_numpy(float), tab.race.to_numpy(float))

    def _key(self, claim, m, r, roi, size, race, add):
        return (m, r, variant(r, roi), size, race, seed(claim, add) if size == "cv" else None)

    def prepare(self, wants, seeds=SEEDS):
        """wants: [(claim, measure, region)]. Fits every reading and, for cross-validation, each seed."""
        jobs = {}
        for c, m, r in wants:
            for roi, (size, race), add in product(ROI, product(("cv", "gcv"), ("forced", "candidate")), seeds):
                k = self._key(c, m, r, roi, size, race, add)
                if k not in self.terms and k not in jobs:
                    jobs[k] = (k, self.V[k[:3]], *self.v, size, race, k[5])
        with ProcessPoolExecutor(self.workers) as ex:
            self.terms.update(ex.map(_fit, jobs.values(), chunksize=8))
        return len(jobs)

    def get(self, claim, m, r, roi, model, add=0):
        size, race, sex_main = model
        k = self._key(claim, m, r, roi, size, race, add)
        return bbb.Refit(self.terms[k], self.V[k[:3]], *self.v, sex_main=sex_main)


# ---------------------------------------------------------------- fixed models (step B)

def fixed(y, tab, measure, region, race=True, axs=None, sex=None, sex_main=False, keep=None):
    """The refit with the terms and the threshold age of Supplementary file 1a to 1c put in.

    axs: None as the table, "linear" sex x age, or a knot for sex x (age - knot)+. sex: None as the table, True to add a
    sex main effect. race: with or without the race indicators.
    """
    H = lambda k, s: ("age", float(k), s)
    S = ("sex",)
    t = [()]
    if measure == "kw":
        k = KW_KNOT[region]
        if k:
            t.append((H(k, 1),))
        if axs is None and region in KW_AXS:
            axs = k or "linear"
        main = bool(sex)
    elif measure == "CBF":
        k = CBF_KNOT[region]
        t += [(H(k, -1),), (H(k, 1),)]
        if axs is None and region == "Hippocampus":
            axs = "linear"
        main = region != "Hippocampus" if sex is None else sex
    else:
        k = ATT_KNOT[region]
        t += [(H(k, -1),)] if region == "Temporal lobe" else [(H(k, 1),)]
        if region == "Amygdala":
            t.append((H(k, -1),))
        main = region in ATT_SEX if sex is None else sex
    if axs is not None:
        t.append((("age",), S) if axs == "linear" else (H(axs, 1), S))
    if main or sex_main:
        t.append((S,))
    if race:
        t += [(("race", (l,)),) for l in sorted(set(tab.race))[1:]]
    return bbb.Refit(t, y, tab.age, tab.sex, tab.race)


# ---------------------------------------------------------------- what the criteria ask of a model

def within(x, v, tol):
    return abs(x - v) <= tol + 1e-12


def term_p(fit, which):
    """p of every refitted coefficient whose term is in `which`: {term in words: (estimate, p)}."""
    out = {}
    for j, t in enumerate(fit.terms):
        if t in which:
            c = np.zeros(len(fit.terms))
            c[j] = 1
            r = fit.contrast(c)
            out[bbb.name(t)] = (r["est"], r["p"])
    return out


RULES = ("both", "females", "males", "mean")


def knee(fit, age, tol_age, slope, tol, before="none", slope_before=None, tol_before=None, sexes="both"):
    """Does the model change course at `age` as the claim says? Returns (holds, description of the nearest knot).

    before: "none", no age term acts below the knot; "ns", none is significant there; "slope", the slope just below
    is `slope_before` within `tol_before`. sexes: whose slopes must comply, "both" (the assumption explained at the head
    of this file), "females", "males", or the "mean" of the two.
    """
    who = {"both": (0, 1), "females": (0,), "males": (1,), "mean": (None,)}[sexes]
    if not fit.knots:
        return False, dict(knot=np.nan)
    seg, best = fit.segments(), None
    for k in fit.knots:
        aft, bef = [s for s in seg if abs(s[0] - k) < 1e-9], [s for s in seg if s[1] <= k + 1e-9]
        if not aft:
            continue
        a = [fit.slope(aft[0][2], s) for s in (0, 1, None)]
        b = [fit.slope(x[2], s) for x in bef for s in who]
        good = lambda r, v, t: r["p"] < 0.05 and np.sign(r["est"]) == np.sign(v) and within(r["est"], v, t)
        if before == "none":
            okb = all(r["est"] == 0 for r in b)
        elif before == "ns":
            okb = all(r["p"] >= 0.05 for r in b)
        else:
            okb = bool(bef) and all(good(fit.slope(bef[-1][2], s), slope_before, tol_before) for s in who)
        near = within(k, age, tol_age)
        d = dict(knot=k, slope_f=a[0]["est"], p_f=a[0]["p"], slope_m=a[1]["est"], p_m=a[1]["p"],
                 before_f=fit.slope(bef[-1][2], 0)["est"] if bef else np.nan, near=near, before_ok=okb,
                 slope_ok=all(good(a[2 if s is None else s], slope, tol) for s in who), slope_mean=a[2]["est"], p_mean=a[2]["p"],
                 before_mean=fit.slope(bef[-1][2], None)["est"] if bef else np.nan)
        score = (near and okb and d["slope_ok"], near, -abs(k - age))
        if best is None or score > best[0]:
            best = (score, d)
    return (bool(best[0][0]), best[1]) if best else (False, dict(knot=np.nan))


def interaction(fit, value, tol, sign=-1):
    """Age x sex terms of a model: the sex difference in slope where each acts. Returns (holds, the best one)."""
    best = None
    for t in fit.axs:
        h = next(f for f in t if f[0] == "age")
        lo, hi = fit.age.min(), fit.age.max()
        rng = (lo, hi) if len(h) == 1 else ((h[1], hi) if h[2] > 0 else (lo, h[1]))
        for a, b, mid in fit.segments():
            if mid < rng[0] or mid > rng[1]:
                continue
            d = fit.slope_diff(mid)
            ok = d["p"] < 0.05 and np.sign(d["est"]) == sign and within(d["est"], value, tol)
            r = dict(diff=d["est"], p=d["p"], lo=d["lo"], hi=d["hi"], start=a, end=b, knot=h[1] if len(h) > 1 else np.nan,
                     slope_f=fit.slope(mid, 0)["est"], p_f=fit.slope(mid, 0)["p"], slope_m=fit.slope(mid, 1)["est"])
            s = (ok, -abs(d["est"] - value))
            if best is None or s > best[0]:
                best = (s, r)
    return (bool(best[0][0]), best[1]) if best else (False, None)


def female_decline(fit):
    """Smallest p of a negative slope of females, over the age ranges of a model (1 when there is none)."""
    r = [fit.slope(m, 0) for _, _, m in fit.segments()]
    return min([x["p"] for x in r if x["est"] < 0], default=1.0)


def sex_level(fit):
    """The sex term of a model: the coefficient of sex (male minus female), None when the model has none.

    Beside an age x sex term with a hinge at a knot, it is the difference on the side of the knot where the hinge is 0."""
    if not fit.axs:
        return fit.sex_diff() if fit.sex_terms else None
    c = np.array([0.0 if len(t) != 1 or t[0][0] != "sex" else 1.0 if t[0] in (("sex",), ("sex", 1)) else -1.0 for t in fit.terms])
    return fit.contrast(c) if c.any() else None


# ---------------------------------------------------------------- regional regressions (M6)

def regress(y, x, sex, race=None):
    """Coefficient of y on x with sex (and race) as covariates: estimate, 95% CI, p."""
    from scipy import stats
    X = [np.ones(len(y)), x, sex] + ([] if race is None else [(race == l).astype(float) for l in sorted(set(race))[1:]])
    X = np.column_stack(X)
    ok = np.isfinite(y) & np.isfinite(x)
    X, y = X[ok], y[ok]
    G = np.linalg.pinv(X.T @ X)
    b = G @ X.T @ y
    d = len(y) - np.linalg.matrix_rank(X)
    se = np.sqrt(((y - X @ b) ** 2).sum() / d * G[1, 1])
    h = stats.t.ppf(0.975, d) * se
    return dict(est=b[1], lo=b[1] - h, hi=b[1] + h, p=2 * stats.t.sf(abs(b[1]) / se, d), n=len(y))


# ---------------------------------------------------------------- running every reading

def survey(M, claim, measure, region, test, add=0):
    """`test(fit)` -> (holds, details) for a region under every reading that bears on it: one row per reading.

    The sex main effect readings are run only where they make a different model, and cross-validated rows use the claim's
    seed plus `add`."""
    rows, seen = [], set()
    for roi, model in product(ROI, MODEL):
        k = (variant(region, roi), model)
        if k in seen:
            continue
        seen.add(k)
        f = M.get(claim, measure, region, roi, model, add)
        if model[2] and f.terms == M.get(claim, measure, region, roi, model[:2] + (False,), add).terms:
            continue
        ok, d = test(f)
        rows.append(dict(region=region, roi=" ".join(variant(region, roi)), size=model[0], race=model[1], sex_main=model[2],
                         holds=bool(ok), **(d or {}), model=" + ".join(bbb.name(t) for t in f.terms if t and t[0][0] != "race" or len(t) > 1),
                         adopted=variant(region, roi) == variant(region, ADOPTED_ROI) and model == ADOPTED_MODEL))
    return pd.DataFrame(rows)


def knee_rules(M, claim, measure, region, *args):
    """The slope after the knot under each reading, and which readings hold when other sexes must comply."""
    t = {r: survey(M, claim, measure, region, lambda f: knee(f, *args, sexes=r)) for r in RULES}
    b = t["both"][["roi", "size", "race", "sex_main", "knot", "near", "slope_f", "p_f", "slope_m", "p_m", "slope_mean", "p_mean", "before_mean"]].copy()
    b.insert(10, "holds_for", [", ".join(r for r in RULES if t[r].holds[i]) or "none" for i in b.index])
    print("\nStep A, slopes after the knot nearest to the paper's, by sex and as the mean of both:")
    print(table(b))
    print("Readings that hold, by whose slopes must comply, at the five seeds: " + "; ".join(
        f"{r} " + "/".join(str(int(survey(M, claim, measure, region, lambda f: knee(f, *args, sexes=r), a).holds.sum())) for a in SEEDS) for r in RULES), "of", len(b))


def sex_rules(M, claim, measure, region, v, tol):
    """The sex term, and the sex difference averaged over the sample's ages, under each reading of a free model."""
    ok = lambda r: r is not None and r["p"] < 0.05 and within(r["est"], v, tol)

    def g(f):
        r, a = sex_level(f), f.sex_average()
        return ok(a), dict(average=a["est"], lo=a["lo"], hi=a["hi"], p_average=a["p"], sex_term=r["est"] if r else np.nan, p_term=r["p"] if r else np.nan,
                           term_holds=ok(r), age_x_sex_min_p=min([p for _, p in term_p(f, f.axs).values()], default=np.nan))
    t = {a: survey(M, claim, measure, region, g, a) for a in SEEDS}
    print("\nStep A, male minus female: averaged over the sample's ages (holds), and the sex term of the criterion (term_holds):")
    print(table(t[0], drop=("region", "model")))
    print("Readings that hold at the five seeds, sex term: " + "/".join(str(int(x.term_holds.sum())) for x in t.values()), "| average: "
          + "/".join(str(int(x.holds.sum())) for x in t.values()), "of", len(t[0]))
    return t[0]


def bundles(M, claim, measure, tests, add=0):
    """For claims on several regions, where one reading must serve all: how many regions hold under each reading.

    tests: {region: test}. Returns a table of reading by region."""
    rows, cache = [], {}
    for roi, model in product(ROI, MODEL):
        row = {}
        for r, t in tests.items():
            k = (r, variant(r, roi), model)
            if k not in cache:
                cache[k] = bool(t(M.get(claim, measure, r, roi, model, add))[0])
            row[r] = cache[k]
        rows.append(dict(roi=" ".join(roi), size=model[0], race=model[1], sex_main=model[2],
                         adopted=roi == ADOPTED_ROI and model == ADOPTED_MODEL, **row, n=sum(row.values())))
    return pd.DataFrame(rows)


def outcome(a, b):
    return "reproduced" if a else "partially_reproduced" if b else "not_reproduced"


def table(df, drop=()):
    """A table as text, with short numbers."""
    d = df.drop(columns=[c for c in drop if c in df])
    return d.to_string(index=False, float_format=lambda x: f"{x:.3g}", na_rep="-", max_colwidth=90)


def fixed_table(V, tab, measure, region, value, races=(True, False), **kw):
    """Step B for a region under each region reading, with and without race. value(fit) -> details with `holds`."""
    rows = []
    for v in dict.fromkeys(variant(region, r) for r in ROI):
        for race in races:
            f = fixed(V[(measure, region, v)], tab, measure, region, race=race, **kw)
            rows.append(dict(region=region, roi=" ".join(v), race=race, **value(f)))
    return pd.DataFrame(rows)


def gcv(fit, penalty=2.0):
    """Friedman's criterion of a refitted model, as `bbb.mars` uses it."""
    n, k = len(fit.age), len(fit.terms)
    return fit.s2 * fit.dof / n / (1 - (k + penalty * (k - 1) / 2) / n) ** 2


def compare_gcv(M, claim, measure, region, roi=ADOPTED_ROI):
    """GCV of the terms MARS selects by GCV, and of the terms of the paper's table, both with race in."""
    a = M.get(claim, measure, region, roi, ("gcv", "forced", False))
    b = fixed(M.V[(measure, region, variant(region, roi))], M.tab, measure, region)
    return gcv(a), gcv(b)


def report(M, M1, claim, measure, region, test, step_b, rows=12):
    """Print steps A and B of a claim on one region, over readings, seeds, and with one scan per person.

    step_b: a table from `fixed_table`. Returns the outcome, the survey and whether the outcome is the same at all seeds."""
    s = survey(M, claim, measure, region, test)
    print(f"Step A, MARS free. {int(s.holds.sum())} of {len(s)} readings meet the criterion. Those that do, then the adopted one:")
    print(table(pd.concat([s[s.holds].head(rows), s[s.adopted & ~s.holds]]), drop=("region", "near", "before_ok", "slope_ok", "slope_mean", "p_mean", "before_mean")))
    print("\nBy reading (number that hold / number run):")
    for c in ("roi", "size", "race", "sex_main"):
        print("  " + c + ": " + ", ".join(f"{k} {int(g.holds.sum())}/{len(g)}" for k, g in s.groupby(c, sort=False)))
    print("\nStep B, the paper's terms and threshold put in:")
    print(table(step_b, drop=("region",)))
    a, p = compare_gcv(M, claim, measure, region)
    print(f"GCV of the terms MARS selects {a:.5g}, of the paper's terms {p:.5g} (lower is better).")
    b = bool(step_b.holds.any())
    by = {a: survey(M, claim, measure, region, test, a) for a in SEEDS}
    out = {a: outcome(x.holds.any(), b) for a, x in by.items()}
    print("\nFive seeds (readings that hold, outcome): " + "; ".join(f"+{a}: {int(x.holds.sum())}, {out[a]}" for a, x in by.items()))
    x = survey(M1, claim, measure, region, test)
    print(f"One scan per person ({len(M1.tab)} scans): step A holds under {int(x.holds.sum())} of {len(x)} readings.")
    print("Outcome by the criterion:", out[0])
    return out[0], s, len(set(out.values())) == 1


def recovery(M, region="Gray matter", n=40):
    """How often MARS finds the paper's model when that model is the truth.

    Made-up data: the step B model fitted to the real values of a region, plus normal noise of its residual SD, at the
    real ages, sexes and races. Counts, over n data sets, how often step A's criterion is met (and with the mean slope of
    the sexes), how often a significant sex or age x sex term appears, and, where the truth has a sex difference, how
    often it is recovered as a sex term (also with a sex main effect in the refit) and as an average over ages."""
    args = {"kw": (62, 6.2, -0.82, 0.535), "ATT": (36, 3.6, 5.55, 1.72, "ns"), "CBF": (22, 2.2, -0.39, 0.08, "slope", -1.39, 0.62)}
    lev = {"ATT": (83.15, 45.965), "CBF": (-8.91, 3.03)}
    good = lambda r, m: r is not None and r["p"] < 0.05 and within(r["est"], *lev[m])
    rows, (a, s, r) = [], M.v
    any_sig = lambda f, which: any(p < 0.05 for _, p in term_p(f, which).values())
    with ProcessPoolExecutor(M.workers) as ex:
        for m, ar in args.items():
            b = fixed(M.V[(m, region, variant(region, ADOPTED_ROI))], M.tab, m, region)
            mu, rng = bbb.design(b.terms, a, s, r) @ b.b, np.random.default_rng(seed("mars-recovery"))
            ys = [mu + rng.normal(0, b.s2 ** 0.5, len(a)) for _ in range(n)]
            for size in ("cv", "gcv"):
                jobs = [(i, y, a, s, r, size, "forced", seed("mars-recovery", 1 + i)) for i, y in enumerate(ys)]
                fits = [bbb.Refit(t, y, a, s, r) for (_, t), y in zip(ex.map(_fit, jobs), ys)]
                rows.append(dict(measure=m, size=size, data_sets=n, step_A_met=sum(knee(f, *ar)[0] for f in fits), with_mean_slope=sum(knee(f, *ar, sexes="mean")[0] for f in fits),
                                 age_by_sex_significant=sum(any_sig(f, f.axs) for f in fits),
                                 any_sex_term_significant=sum(any_sig(f, f.sex_terms) for f in fits), true_model_has_sex=m != "kw",
                                 **({} if m == "kw" else dict(sex_term=sum(good(sex_level(f), m) for f in fits),
                                                              sex_term_main_added=sum(good(sex_level(bbb.Refit(f.terms, y, a, s, r, sex_main=True)), m) for f, y in zip(fits, ys)),
                                                              sex_average=sum(good(f.sex_average(), m) for f in fits)))))
    return pd.DataFrame(rows)


def independent(V, tab):
    """The same regions through another MARS program, `pymars` (package mars-earth 1.0.4), as a check of `bbb.mars`.

    Settings as near as it allows: 21 basis functions, interactions of two, GCV with penalty 2. It differs in taking a
    linear term beside hinges, in coding race as four indicators, and in its knots, which are all observed ages. The
    result is compared with `bbb.mars` with GCV and race as a candidate. It decides no outcome."""
    from pymars import Earth
    from scipy import stats
    a, s, r = (tab[c].to_numpy(float) for c in ("age", "sex", "race"))
    X = lambda sx: np.column_stack([a, sx] + [(r == l).astype(float) for l in (1, 2, 3, 4)])
    rows = []
    for m in bbb.MAPS:
        for reg in bbb.REGIONS:
            y = V[(m, reg, variant(reg, ADOPTED_ROI))]
            e = Earth(max_degree=2, max_terms=21, penalty=2.0).fit(X(s), y)
            B = lambda sx: e._build_basis_matrix(X(sx), e.basis_, np.zeros((len(a), 6), bool))
            D = B(s)
            G = np.linalg.pinv(D.T @ D)
            b = G @ D.T @ y
            dof = len(y) - np.linalg.matrix_rank(D)
            s2 = ((y - D @ b) ** 2).sum() / dof
            pv = lambda c: 2 * stats.t.sf(abs(c @ b) / np.sqrt(s2 * (c @ G @ c)), dof)
            inv = [set(t.get_involved_variables()) for t in e.basis_]
            I = np.eye(len(b))
            av = (B(np.ones_like(s)) - B(np.zeros_like(s))).mean(0)
            f = bbb.Refit(bbb.mars(y, a, s, r, "candidate"), y, a, s, r)
            av2 = f.sex_average()
            rows.append(dict(measure=m, region=reg, axs_sig_pymars=any({0, 1} <= v and pv(I[j]) < 0.05 for j, v in enumerate(inv)),
                             axs_sig_here=any(p < 0.05 for _, p in term_p(f, f.axs).values()), sex_term_pymars=sum(b[j] for j, v in enumerate(inv) if v == {1}) or np.nan,
                             average_pymars=av @ b, p_pymars=pv(av) if av.any() else np.nan, average_here=av2["est"], p_here=av2["p"],
                             gcv_pymars=s2 * dof / len(y) / (1 - (2 * len(b) - 1) / len(y)) ** 2, gcv_here=gcv(f), terms_pymars=" + ".join(str(t).replace("(Intercept) * ", "") for t in e.basis_[1:])))
    return pd.DataFrame(rows)


def rounding(M, tests, noise, n=20):
    """How often an outcome changes when the regional values change as much as they do between processor types.

    tests: {claim: (measure, region, test, True when one reading is enough and False when the adopted one decides)}.
    noise: {measure: SD, relative to the value}. Each of n copies multiplies every scan's regional values by 1 + normal
    noise, drawn from the claim's second generator, and fits step A again with the claim's own folds."""
    jobs, rng = [], {}
    for c, (m, r, _, _) in tests.items():
        g = np.random.default_rng(seed(c, 1))
        for i in range(n):
            for v in dict.fromkeys(variant(r, roi) for roi in ROI):
                y = M.V[(m, r, v)] * (1 + noise[m] * g.normal(size=len(M.tab)))
                for size, race in product(("cv", "gcv"), ("forced", "candidate")):
                    jobs.append(((c, i, v, size, race), y, *M.v, size, race, seed(c)))
    with ProcessPoolExecutor(M.workers) as ex:
        terms = dict(ex.map(_fit, jobs, chunksize=8))
    ys, hold, adopted = {j[0]: j[1] for j in jobs}, {c: np.zeros(n, int) for c in tests}, {c: np.zeros(n, bool) for c in tests}
    for k, t in terms.items():
        c, i, v, size, race = k
        for sm in (False, True):
            f = bbb.Refit(t, ys[k], *M.v, sex_main=sm)
            if sm and f.terms == list(t):
                continue
            ok = bool(tests[c][2](f)[0])
            hold[c][i] += ok
            if v == variant(tests[c][1], ADOPTED_ROI) and (size, race, sm) == ADOPTED_MODEL:
                adopted[c][i] = ok
    return pd.DataFrame([dict(claim=c, copies=n, decided_by="any reading" if t[3] else "adopted reading",
                              copies_in_which_it_holds=int(((hold[c] > 0) if t[3] else adopted[c]).sum()),
                              readings_that_hold="/".join(map(str, hold[c]))) for c, t in tests.items()])


# ---------------------------------------------------------------- plots

COLORS = {0: "#D55E00", 1: "#0072B2"}  # females, males


def scatter_fit(ax, tab, y, fits, title, unit):
    """Regional values against age by sex, with model curves. fits: [(Refit, line style, label)]."""
    for s, n, k in ((0, "females", "o"), (1, "males", "^")):
        i = (tab.sex == s).to_numpy()
        ax.scatter(tab.age[i], y[i], s=12, marker=k, color=COLORS[s], alpha=0.5, label=n)
        for f, ls, lab in fits:
            g = np.linspace(tab.age.min(), tab.age.max(), 169)
            ax.plot(g, [f.row(a, s) @ f.b for a in g], ls, color=COLORS[s], lw=2, label=f"{n}, {lab}")
    ax.set(title=title, xlabel="age (years)", ylabel=unit)


def forest(ax, labels, est, lo, hi, paper, tol, title, unit):
    """Estimates with 95% CI beside the paper's values and their tolerance."""
    y = np.arange(len(labels))[::-1]
    first = True
    for i, (v, t) in enumerate(zip(paper, tol)):
        if t:
            ax.fill_betweenx([y[i] - 0.35, y[i] + 0.35], v - t, v + t, color="0.85", lw=0, label="paper, within tolerance" if first else None)
            first = False
    ax.plot(paper, y, "k|", ms=12, mew=2, label="paper")
    est, lo, hi = map(np.asarray, (est, lo, hi))
    ax.errorbar(est, y, xerr=[est - lo, hi - est], fmt="o", color="#0072B2", ms=5, label="here, 95% CI")
    ax.axvline(0, color="k", lw=0.6)
    ax.set_yticks(y, labels)
    ax.set_xlabel(unit)
    ax.set_title(title, pad=18)
    ax.legend(fontsize=7, ncol=3, loc="lower center", bbox_to_anchor=(0.5, 1.0), frameon=False, borderpad=0)
