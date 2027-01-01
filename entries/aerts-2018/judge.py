"""The criteria of claims/aerts-2018.yaml as functions. Each returns a table with one row per reading, holding
the numbers the criterion needs and the outcome it gives, so that both notebooks judge in the same way."""
import itertools

import numpy as np
import pandas as pd
from scipy import stats

import tvbtumor as tvb

REP, PART, NOT = "reproduced", "partially_reproduced", "not_reproduced"
OK = lambda cond, part=False: REP if cond else (PART if part else NOT)


class Data:
    """What does not depend on the simulator."""

    def __init__(self, people, con, tumor, scores, metrics):
        self.people, self.con, self.tumor, self.scores, self.metrics = people, con, tumor, scores, metrics
        self.patients = people.index[people.group != "CON"]
        self.size = {"voxels": {s: con[s]["voxels"] for s in people.index}, "area": {s: con[s]["area"] for s in people.index}}
        self.scfc = pd.Series({s: np.corrcoef(con[s]["scv"], con[s]["fcz"])[0, 1] for s in people.index})


def group_table(v, d):
    c, m, g = tvb.by_group(v, d.people)
    out = {}
    for name, x in (("CON", c), ("MEN", m), ("GLI", g)):
        out[f"mean {name}"], out[f"median {name}"], out[f"sd {name}"] = x.mean(), np.median(x), x.std(ddof=1)
    F = stats.f_oneway(c, m, g)
    K = stats.kruskal(c, m, g)
    L = stats.levene(c, m, g, center="median")
    L2 = stats.levene(c, m, g, center="mean")
    out.update(F=F.statistic, p_anova=F.pvalue, KW=K.statistic, p_kw=K.pvalue, levene=L.statistic, p_levene=L.pvalue,
               levene_mean=L2.statistic, p_levene_mean=L2.pvalue, n=len(c) + len(m) + len(g))
    return out


def table(rows):
    return pd.DataFrame(rows).set_index("reading")


def pick(t, *cols):
    return t[[*cols, "outcome"]]


# ---- model fit
def fit_claims(run, d, label):
    f, out = run["fit"], {}
    out["model-fit-mean"] = table([dict(reading=label, mean=f.mean(), sd=f.std(), minimum=f.min(), maximum=f.max(), n=len(f), outcome=OK(abs(f.mean() - 0.33) <= 0.09))])
    r = stats.pearsonr(d.scfc, f)
    ci = r.confidence_interval()
    out["model-fit-tracks-sc-fc"] = table([dict(reading=label, r=r.statistic, low=ci.low, high=ci.high, p=r.pvalue, outcome=OK(0.45 <= r.statistic <= 0.82 and r.pvalue < 0.05))])
    g = group_table(f, d)
    out["model-fit-no-group-difference"] = pick(table([dict(reading=label, **g, outcome=OK(g["p_anova"] >= 0.05))]), "mean CON", "mean MEN", "mean GLI", "F", "p_anova")
    x = d.people.lesion_cm3
    a, b = stats.linregress(x, f), stats.linregress(x[d.patients], f[d.patients])
    out["model-fit-no-lesion-size-effect"] = table([
        dict(reading=label, n=len(x), slope_per_cm3=a.slope, F=(a.slope / a.stderr) ** 2, p=a.pvalue, outcome=OK(a.pvalue >= 0.05)),
        dict(reading=label + ", variant: patients only", n=len(d.patients), slope_per_cm3=b.slope, F=(b.slope / b.stderr) ** 2, p=b.pvalue, outcome="variant")])
    return out


def figure2(run, label):
    e, rows = run["extra"], {"fig2-optimization-improves-fit": [], "fig2-individual-beats-average-parameters": [], "fig2-average-sc-as-good": []}
    grid = list(itertools.product(["A: one J", "A: J per region", "A: J retuned"], ["B: median J"], ["C: own TR", "C: 2.1 s", "C: 2.4 s"]))
    grid += [("A: one J", "B: J per region", "C: own TR"), ("A: J per region", "B: J per region", "C: own TR")]
    for a, b, c in grid:
        A, B, C, D = (e[k].astype(float).values for k in (a, b, c, "D"))
        F = stats.f_oneway(A, B, C, D)
        t = stats.tukey_hsd(A, B, C, D)
        variant = b != "B: median J"
        name = f"{label}; {a}; {b}; {c}" + (" (variant)" if variant else "")
        o = lambda x: "variant" if variant else x
        rows["fig2-optimization-improves-fit"].append(dict(reading=name, A=A.mean(), B=B.mean(), C=C.mean(), D=D.mean(), F=F.statistic, p=F.pvalue,
                                                          outcome=o(OK(F.pvalue < 0.05 and D.mean() > max(A.mean(), B.mean())))))
        da, db = D.mean() - A.mean(), D.mean() - B.mean()
        oka, okb = abs(da - 0.06) <= 0.051 and t.pvalue[3, 0] < 0.05, abs(db - 0.07) <= 0.051 and t.pvalue[3, 1] < 0.05
        rows["fig2-individual-beats-average-parameters"].append(dict(reading=name, D_minus_A=da, p_DA=t.pvalue[3, 0], D_minus_B=db, p_DB=t.pvalue[3, 1], outcome=o(OK(oka and okb, oka or okb))))
        rows["fig2-average-sc-as-good"].append(dict(reading=name, D_minus_C=D.mean() - C.mean(), p_DC=t.pvalue[3, 2], outcome=o(OK(t.pvalue[3, 2] >= 0.05))))
    return {k: table(v) for k, v in rows.items()}


# ---- local parameters
def figure3(run, d, label, tumor=None, sizes=("voxels", "area")):
    tumor, out = tumor or d.tumor, {}
    q = tvb.parameters(run["J"], d.people, tumor)
    g = group_table(q.tumor, d)
    more = [g["sd MEN"] > g["sd CON"], g["sd GLI"] > g["sd CON"]]
    out["fig3a-j-tumor-more-variable"] = pick(table([dict(reading=label, **g, outcome=OK(g["p_levene"] < 0.05 and all(more), g["p_levene"] < 0.05 and any(more)))]),
                                              "n", "sd CON", "sd MEN", "sd GLI", "levene", "p_levene", "levene_mean", "p_levene_mean")
    up = [g["mean MEN"] > g["mean CON"], g["mean GLI"] > g["mean CON"]]
    out["fig3a-j-tumor-mean-trend"] = pick(table([dict(reading=label, **g, outcome=OK(g["p_anova"] >= 0.05 and all(up), g["p_anova"] >= 0.05 and any(up)))]),
                                           "n", "mean CON", "mean MEN", "mean GLI", "F", "p_anova")
    g = group_table(q.non, d)
    out["fig3b-j-nontumor-no-difference"] = pick(table([dict(reading=label, **g, outcome=OK(g["p_anova"] >= 0.05))]), "mean CON", "mean MEN", "mean GLI", "F", "p_anova")
    g = group_table(run["G"], d)
    out["fig3e-g-no-difference"] = pick(table([dict(reading=label, **g, outcome=OK(g["p_anova"] >= 0.05))]), "mean CON", "mean MEN", "mean GLI", "sd CON", "F", "p_anova")
    low, var, high = [], [], []
    for size in sizes:
        for intercept in (False, True):
            r = tvb.parameters(run["J"], d.people, tumor, d.size[size], intercept)
            name, o = f"{label}; size {size}" + (", variant: with intercept" if intercept else ""), (lambda x: "variant") if intercept else (lambda x: x)
            g = group_table(r.tumor, d)
            down, wide = [g["median MEN"] < g["median CON"], g["median GLI"] < g["median CON"]], [g["sd MEN"] > g["sd CON"], g["sd GLI"] > g["sd CON"]]
            low.append(dict(reading=name, **g, outcome=o(OK(g["p_kw"] < 0.05 and all(down), g["p_kw"] < 0.05 and any(down)))))
            var.append(dict(reading=name, **g, outcome=o(OK(g["p_levene"] < 0.05 and all(wide), g["p_levene"] < 0.05 and any(wide)))))
            g = group_table(r.non, d)
            above = [g["median MEN"] > g["median CON"], g["median GLI"] > g["median CON"]]
            high.append(dict(reading=name, **g, outcome=o(OK(g["p_kw"] < 0.05 and all(above), g["p_kw"] < 0.05 and any(above)))))
    med = ("median CON", "median MEN", "median GLI", "KW", "p_kw")
    out["fig3c-corrected-j-tumor-lower"] = pick(table(low), *med)
    out["fig3c-corrected-j-tumor-more-variable"] = pick(table(var), "sd CON", "sd MEN", "sd GLI", "levene", "p_levene", "levene_mean", "p_levene_mean")
    out["fig3d-corrected-j-nontumor-higher"] = pick(table(high), *med)
    return out


def strength_size(d):
    rows = []
    for size, v in d.size.items():
        k, z = np.array([d.con[s]["strength"] for s in d.people.index]), np.array([v[s] for s in d.people.index])
        for name, r in (("(i) pooled", np.corrcoef(k.ravel(), z.ravel())[0, 1]), ("(ii) mean over subjects", np.mean([np.corrcoef(a, b)[0, 1] for a, b in zip(k, z)])),
                        ("(iii) of subject means", np.corrcoef(k.mean(0), z.mean(0))[0, 1])):
            rows.append(dict(reading=f"size {size}; {name}", r=r, outcome=OK(abs(r - 0.80) <= 0.08)))
    return table(rows)


def tumor_against_rest(d, values, tumor=None):
    """O3: (a) regions of the patients pooled, (b) with those of the controls as non-tumor, (c) a mean per patient."""
    tumor = tumor or d.tumor
    t = np.concatenate([values[s][tumor[s]] for s in d.patients])
    n = np.concatenate([values[s][~tumor[s]] for s in d.patients])
    con = np.concatenate([values[s] for s in d.people.index.difference(d.patients)])
    has = [s for s in d.patients if tumor[s].any()]
    pairs = {"(a) patients' regions": (t, n), "(b) with controls' regions": (t, np.r_[n, con]),
             "(c) mean per patient": (np.array([values[s][tumor[s]].mean() for s in has]), np.array([values[s][~tumor[s]].mean() for s in has]))}
    return {k: (len(a), len(b), np.median(a), np.median(b), *stats.kruskal(a, b)) for k, (a, b) in pairs.items()}


def tumor_size_claims(d, tumor=None):
    big, same = [], []
    for size in ("voxels", "area"):
        for k, (n1, n2, m1, m2, H, p) in tumor_against_rest(d, d.size[size], tumor).items():
            big.append(dict(reading=f"size {size}; {k}", n_tumor=n1, n_other=n2, median_tumor=m1, median_other=m2, chi2=H, p=p, outcome=OK(p < 0.05 and m1 > m2)))
    for what, f in (("in-strength", lambda s: d.con[s]["strength"]), ("variant: number of links", lambda s: (d.con[s]["SC"] > 0).sum(0).astype(float))):
        for k, (n1, n2, m1, m2, H, p) in tumor_against_rest(d, {s: f(s) for s in d.people.index}, tumor).items():
            same.append(dict(reading=f"{what}; {k}", n_tumor=n1, n_other=n2, median_tumor=m1, median_other=m2, chi2=H, p=p, outcome="variant" if "variant" in what else OK(p >= 0.05)))
    return {"tumor-regions-larger": table(big), "tumor-regions-similar-connections": table(same)}


# ---- graph metrics, cognition
def figure4(d):
    out = {}
    g = {k: group_table(d.scores[k], d) for k in d.scores}
    row = {f"{k} {x}": g[k][y] for k in g for x, y in (("F", "F"), ("p", "p_anova"), ("n", "n"))}
    out["fig4a-cognition-no-difference"] = table([dict(reading="as in the paper", **row, outcome=OK(all(g[k]["p_anova"] >= 0.05 for k in g)))])
    pc, rest = [], []
    for name, m in d.metrics.items():
        c = tvb.by_group(m.PC, d.people)
        a, t = stats.f_oneway(*c), stats.tukey_hsd(*c)
        up = c[2].mean() > c[0].mean()
        hits = [a.pvalue < 0.05, t.pvalue[2, 0] < 0.05]
        pc.append(dict(reading=name, CON=c[0].mean(), MEN=c[1].mean(), GLI=c[2].mean(), F=a.statistic, p=a.pvalue, p_tukey_GLI_CON=t.pvalue[2, 0], outcome=OK(up and all(hits), up and any(hits))))
        e, q = group_table(m.Eglob, d), group_table(m.Q, d)
        rest.append(dict(reading=name, F_Eglob=e["F"], p_Eglob=e["p_anova"], F_Q=q["F"], p_Q=q["p_anova"], outcome=OK(e["p_anova"] >= 0.05 and q["p_anova"] >= 0.05)))
    out["fig4b-participation-coefficient-higher-glioma"], out["fig4b-efficiency-modularity-no-difference"] = table(pc), table(rest)
    return out


def figure5(run, d, label, tumor=None, sizes=("voxels", "area")):
    keys = ["fig5-g-global-efficiency", "fig5-j-nontumor-global-efficiency", "j-tumor-not-related-to-efficiency", "no-modularity-participation-association"]
    out, pat = {k: [] for k in keys}, d.patients
    for name, m in d.metrics.items():
        a, r = tvb.ols(run["G"], m), np.corrcoef(run["G"], m.Eglob)[0, 1]
        hit = a.b["Eglob"] < 0 and a.p["Eglob"] < 0.05
        out[keys[0]].append(dict(reading=f"{label}; {name}", t=a.t["Eglob"], df=a.attrs["df"], p=a.p["Eglob"], eta2=a.eta2["Eglob"], r=r, outcome=OK(hit and abs(r + 0.67) <= 0.067, hit)))
        raw = tvb.parameters(run["J"], d.people, tumor or d.tumor)
        for size in sizes:
            q = tvb.parameters(run["J"], d.people, tumor or d.tumor, d.size[size])
            n, t = tvb.ols(q.non[pat], m.loc[pat]), tvb.ols(q.tumor[pat], m.loc[pat])
            r = np.corrcoef(q.non[pat], m.Eglob[pat])[0, 1]
            hit = n.b["Eglob"] < 0 and n.p["Eglob"] < 0.05
            full = f"{label}; {name}; size {size}"
            out[keys[1]].append(dict(reading=full, t=n.t["Eglob"], df=n.attrs["df"], p=n.p["Eglob"], eta2=n.eta2["Eglob"], r=r, outcome=OK(hit and abs(r + 0.45) <= 0.045, hit)))
            out[keys[2]].append(dict(reading=full, t=t.t["Eglob"], df=t.attrs["df"], p=t.p["Eglob"], outcome=OK(t.p["Eglob"] >= 0.05)))
            ps = {f"{w} {k}": x.p[k] for w, x in (("G", a), ("Jtumor", t), ("Jnon", n)) for k in ("Q", "PC")}
            out[keys[3]].append(dict(reading=full, **ps, outcome=OK(min(ps.values()) >= 0.05)))
            if size == "voxels":
                v = {"Jbrain": tvb.ols(raw.brain, m), "raw Jtumor": tvb.ols(raw.tumor[pat], m.loc[pat]), "raw Jnon": tvb.ols(raw.non[pat], m.loc[pat])}
                out[keys[3]].append(dict(reading=f"{label}; {name}; variant: smallest p for J brain and uncorrected J", **{f"{w} {k}": x.p[k] for w, x in v.items() for k in ("Q", "PC")}, outcome="variant"))
    return {k: table(v) for k, v in out.items()}


def coupling(run, d):
    """Checks of this attempt, not of the paper: G against corrected global efficiency and G by group, by measures that
    a ceiling on G affects less (ranks, and a regression that counts the values at the highest G as "that or higher")."""
    m, top = d.metrics["motion relative; DWI factor b0"], run["Gs"][-1]
    rho, c = stats.spearmanr(run["G"], m.Eglob), tvb.censored(run["G"], m, top)
    groups = pd.DataFrame({g: (d.people.group == g).astype(float) for g in ("MEN", "GLI")})
    return dict(at_top=c.attrs["n_at_top"], pearson=np.corrcoef(run["G"], m.Eglob)[0, 1], spearman=rho.statistic, p_spearman=rho.pvalue, censored_b=c.b["Eglob"], p_censored=c.p["Eglob"],
                p_group_ANOVA=stats.f_oneway(*tvb.by_group(run["G"], d.people)).pvalue, p_group_KW=stats.kruskal(*tvb.by_group(run["G"], d.people)).pvalue,
                p_group_censored=tvb.censored(run["G"], groups, top).attrs["p_all"])


def figure6(run, d, label, tumor=None, sizes=("voxels", "area")):
    keys = ["fig6-reaction-time-j-tumor", "fig6-sustained-attention-j-tumor", "fig6-j-nontumor-no-cognition", "no-working-memory-association"]
    out, pat = {k: [] for k in keys}, d.patients
    g = tvb.ols(run["G"], d.scores)
    for size in sizes:
        q = tvb.parameters(run["J"], d.people, tumor or d.tumor, d.size[size])
        for who, idx in (("", pat), (", variant: without PAT31", pat.difference(["PAT31"]))):
            t, n = tvb.ols(q.tumor[idx], d.scores.loc[idx]), tvb.ols(q.non[idx], d.scores.loc[idx])
            name, o = f"{label}; size {size}{who}", (lambda x: "variant") if who else (lambda x: x)
            for key, k in ((keys[0], "RTI"), (keys[1], "RVP")):
                out[key].append(dict(reading=name, n=t.attrs["n"], df=t.attrs["df"], t=t.t[k], p=t.p[k], eta2=t.eta2[k], outcome=o(OK(t.b[k] < 0 and t.p[k] < 0.05))))
            out[keys[2]].append(dict(reading=name, n=n.attrs["n"], t_RTI=n.t["RTI"], p_RTI=n.p["RTI"], t_RVP=n.t["RVP"], p_RVP=n.p["RVP"], outcome=o(OK(min(n.p["RTI"], n.p["RVP"]) >= 0.05))))
            if not who:
                for k, v in (("SSP", ""), ("SOC", ", variant: planning accuracy")):
                    ps = [g.p[k], t.p[k], n.p[k]]
                    out[keys[3]].append(dict(reading=name + v, p_G=ps[0], p_Jtumor=ps[1], p_Jnon=ps[2], df_G=g.attrs["df"], outcome="variant" if v else OK(min(ps) >= 0.05)))
    return {k: table(v) for k, v in out.items()}


def tr_claim(run, label):
    return {"tr-simulated-fc-similar": table([dict(reading=f"{label}; {n}", mean=run["extra"][k].astype(float).mean(), sd=run["extra"][k].astype(float).std(),
                                                   outcome=OK(abs(run["extra"][k].astype(float).mean() - 0.97) <= 0.025))
                                              for n, k in (("(a) duration tied to TR", "TR: tied"), ("(b) own duration", "TR: own duration"))])}


def simulator_claims(run, d, label, tumor=None):
    out = {**fit_claims(run, d, label), **figure3(run, d, label, tumor), **figure5(run, d, label, tumor), **figure6(run, d, label, tumor)}
    if "extra" in run:
        out.update(**figure2(run, label), **tr_claim(run, label))
    return out


def stability_claim(metrics):
    cols = [c for c in metrics if c.startswith("stability")]
    return table([dict(reading=c[10:], mean=metrics[c].mean(), sd=metrics[c].std(), outcome=OK(abs(metrics[c].mean() - 90.25) <= 7.47)) for c in cols])


def readings(t):
    """The outcomes of the readings, variants left out."""
    o = t.outcome[t.outcome != "variant"]
    return ", ".join(f"{v} x {k}" for k, v in o.value_counts().items())


# The reading adopted for each open detail, where the readings of a claim have to be reduced to one outcome: region
# size in voxels (the first reading of O2; area is shown beside it everywhere), motion as relative displacement, the diffusion
# factor from b = 0, one J for all regions in variant A (O4 a), own TR on the average matrix (O6 a), pooled regions of
# the patients (O3 a, as the criterion says). The two claims judged "under one reading" take any.
ADOPTED = ["size voxels", "motion relative; DWI factor b0", "A: one J; B: median J; C: own TR", "(a) patients' regions", "in-strength"]
ANY = ["region-strength-size-correlation", "modular-decomposition-stable", "tr-simulated-fc-similar"]


def adopted(claim, t):
    """(outcome, row) under the adopted readings."""
    t = t[t.outcome != "variant"]
    if claim in ANY:
        t = t[t.outcome == REP] if (t.outcome == REP).any() else t
        return t.outcome.iloc[0], t.iloc[0]
    for text in ADOPTED:
        hit = t[t.index.str.contains(text, regex=False)]
        t = hit if len(hit) else t
    return t.outcome.iloc[0], t.iloc[0]


# The numbers that decide each claim on simulations, for comparisons between runs.
KEY = {"model-fit-mean": ["mean"], "model-fit-tracks-sc-fc": ["r"], "model-fit-no-group-difference": ["p_anova"], "model-fit-no-lesion-size-effect": ["p"], "fig2-optimization-improves-fit": ["p"],
       "fig2-individual-beats-average-parameters": ["D_minus_A", "D_minus_B"], "fig2-average-sc-as-good": ["D_minus_C", "p_DC"], "fig3a-j-tumor-more-variable": ["p_levene"], "fig3a-j-tumor-mean-trend": ["p_anova"],
       "fig3b-j-nontumor-no-difference": ["p_anova"], "fig3c-corrected-j-tumor-lower": ["p_kw"], "fig3c-corrected-j-tumor-more-variable": ["p_levene"], "fig3d-corrected-j-nontumor-higher": ["p_kw"],
       "fig3e-g-no-difference": ["p_anova"], "fig5-g-global-efficiency": ["p", "r"], "fig5-j-nontumor-global-efficiency": ["p", "r"], "j-tumor-not-related-to-efficiency": ["p"],
       "no-modularity-participation-association": ["G Q", "G PC", "Jtumor Q", "Jtumor PC", "Jnon Q", "Jnon PC"], "fig6-reaction-time-j-tumor": ["t", "p"], "fig6-sustained-attention-j-tumor": ["t", "p"],
       "fig6-j-nontumor-no-cognition": ["p_RTI", "p_RVP"], "no-working-memory-association": ["p_G", "p_Jtumor", "p_Jnon"], "tr-simulated-fc-similar": ["mean"]}
SHORT = {"reproduced": "yes", "partially_reproduced": "part", "not_reproduced": "no"}


def compare(runs, data, mark="DIFFERS"):
    """Outcome and key numbers of every claim on simulations, one value per run."""
    tables = {k: simulator_claims(r, data, k) for k, r in runs.items()}
    for claim, cols in KEY.items():
        if not all(claim in t for t in tables.values()):
            continue
        got = [adopted(claim, t[claim]) for t in tables.values()]
        print(f"{claim}: {[SHORT[o] for o, _ in got]}{'' if len({o for o, _ in got}) == 1 else '   ' + mark}")
        for c in cols:
            print(f"    {c}: " + ", ".join(f"{row[c]:.3g}" for _, row in got))
    return tables
