"""How the claims of claims/shao-2024.yaml are judged on the regional values (method blocks M2, M3 and M6).

READINGS. Every open detail that M2 and M3 list is run under each of its readings. A reading of the regions is
(tissue, voxels, lobes, mtl), see `bbb.regional_values`. A reading of the model is (size, race, sex main effect):
size "gcv" (Friedman's criterion, penalty 2, the SAS default) or "cv" (10-fold cross-validation); race "candidate" or
"forced"; the refit without or with a sex main effect beside an age x sex term.

ADOPTED. Where readings disagree on a claim of absence, the criterion asks for the one the paper best supports. It
was fixed before any result was seen: "cv", because the Methods say 10-fold cross-validation and that is the only
10-fold option of the SAS procedure; race "forced", because the Results say race "was included as a covariate in
the following statistical analyses"; no added sex main effect, because the Methods refit "the basis functions
selected by MARS"; GM and WM from each person's segmentation, the only tissue segmentation in the Methods; all
voxels and all labels, because the Methods name no restriction; and the amygdala in the MTL, as the same group
lists it (doi:10.3389/fnins.2020.571480, "MTL (amygdala, hippocampus and parahippocampal gyrus)").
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


def knee(fit, age, tol_age, slope, tol, before="none", slope_before=None, tol_before=None):
    """Does the model change course at `age` as the claim says? Returns (holds, description of the nearest knot).

    before: "none", no age term acts below the knot; "ns", none is significant there; "slope", the slope just below
    is `slope_before` within `tol_before`. The slopes of both sexes must comply.
    """
    if not fit.knots:
        return False, dict(knot=np.nan)
    seg, best = fit.segments(), None
    for k in fit.knots:
        aft, bef = [s for s in seg if abs(s[0] - k) < 1e-9], [s for s in seg if s[1] <= k + 1e-9]
        if not aft:
            continue
        a = [fit.slope(aft[0][2], s) for s in (0, 1)]
        b = [fit.slope(x[2], s) for x in bef for s in (0, 1)]
        good = lambda r, v, t: r["p"] < 0.05 and np.sign(r["est"]) == np.sign(v) and within(r["est"], v, t)
        if before == "none":
            okb = all(r["est"] == 0 for r in b)
        elif before == "ns":
            okb = all(r["p"] >= 0.05 for r in b)
        else:
            okb = bool(bef) and all(good(fit.slope(bef[-1][2], s), slope_before, tol_before) for s in (0, 1))
        near = within(k, age, tol_age)
        d = dict(knot=k, slope_f=a[0]["est"], p_f=a[0]["p"], slope_m=a[1]["est"], p_m=a[1]["p"],
                 before_f=fit.slope(bef[-1][2], 0)["est"] if bef else np.nan, near=near, before_ok=okb,
                 slope_ok=all(good(r, slope, tol) for r in a))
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
    """Male minus female, when the model holds sex without an age x sex term; None otherwise."""
    return fit.sex_diff() if fit.sex_terms and not fit.axs else None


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
    print(table(pd.concat([s[s.holds].head(rows), s[s.adopted & ~s.holds]]), drop=("region", "near", "before_ok", "slope_ok")))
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
    real ages, sexes and races. Counts, over n data sets, how often step A's criterion is met, and how often a
    significant sex or age x sex term appears that is not in the model the data were made from."""
    tests = {"kw": lambda f: knee(f, 62, 6.2, -0.82, 0.535)[0], "ATT": lambda f: knee(f, 36, 3.6, 5.55, 1.72, "ns")[0],
             "CBF": lambda f: knee(f, 22, 2.2, -0.39, 0.08, "slope", -1.39, 0.62)[0]}
    rows, (a, s, r) = [], M.v
    any_sig = lambda f, which: any(p < 0.05 for _, p in term_p(f, which).values())
    with ProcessPoolExecutor(M.workers) as ex:
        for m, test in tests.items():
            b = fixed(M.V[(m, region, variant(region, ADOPTED_ROI))], M.tab, m, region)
            mu, rng = bbb.design(b.terms, a, s, r) @ b.b, np.random.default_rng(seed("mars-recovery"))
            ys = [mu + rng.normal(0, b.s2 ** 0.5, len(a)) for _ in range(n)]
            for size in ("cv", "gcv"):
                jobs = [(i, y, a, s, r, size, "forced", seed("mars-recovery", 1 + i)) for i, y in enumerate(ys)]
                fits = [bbb.Refit(t, y, a, s, r) for (_, t), y in zip(ex.map(_fit, jobs), ys)]
                rows.append(dict(measure=m, size=size, data_sets=n, step_A_met=sum(map(test, fits)),
                                 age_by_sex_significant=sum(any_sig(f, f.axs) for f in fits),
                                 any_sex_term_significant=sum(any_sig(f, f.sex_terms) for f in fits), true_model_has_sex=m != "kw"))
    return pd.DataFrame(rows)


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
