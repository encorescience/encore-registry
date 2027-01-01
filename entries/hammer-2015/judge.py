"""The criteria of claims/hammer-2015.yaml as code, one line or two per claim, so that every claim can be judged under every
sample, reading and registration seed. Each function returns {claim: (outcome, the numbers it rests on)}.

R, P and N are reproduced, partially reproduced and not reproduced. The expected values and tolerances are those of the claims file.
"""
import numpy as np
from scipy import stats
import hammer as h, spmstats as S

R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
PAPER = {"aprime": ([.72, .82, .73, .71, .93, .90, .90, .88], [.044, .024, .046, .046, .017, .017, .017, .024]),
         "hit": ([.47, .63, .50, .52, .81, .73, .74, .74], [.058, .044, .058, .049, .039, .039, .044, .046]),
         "ksads": ((14.4, .49), (1.8, .44)), "parent": ((37.4, 2.1), (9.2, 1.9)), "piq": ((103., 3.7), (118.7, 3.1)), "age": ((10.5, .22), (10.9, .22)),
         "r": ([-.58, -.42, -.53, -.51], [.058, .042, .053, .051])}
OTHER = [0, 2, 3]                                            # the conditions other than LR-FB, in the order of h.CONDS

def f(x, n=3):
    return " ".join(f"{v:.{n}f}" for v in np.ravel(x))

def demographics(d, g):
    """Table 1 without head movement. d: the boys' rows; g: True for ADHD."""
    q = {}
    for v in ("ksads", "parent", "piq", "age"):
        a, b = d[v].values[g].astype(float), d[v].values[~g].astype(float)
        m = np.nanmean(a), np.nanmean(b)
        q[v] = (*m, stats.ttest_ind(a, b, nan_policy="omit")[1], sum(abs(x - e) <= t for x, (e, t) in zip(m, PAPER[v])))
    k, r, i, a = q["ksads"], q["parent"], q["piq"], q["age"]
    test = k[2] < .05 and r[2] < .05 and k[0] > k[1] and r[0] > r[1]
    return {"table1-adhd-symptoms": (R if test and k[3] + r[3] == 4 else P if test else N, f"means {f([*k[:2], *r[:2]], 2)}, {k[3] + r[3]} of 4 within"),
            "table1-iq-lower-in-adhd": ((R if i[3] == 2 else P) if i[2] < .05 and i[0] < i[1] else N, f"means {f(i[:2], 2)}, p {i[2]:.3f}"),
            "table1-age-matched": (N if a[2] < .05 else R if a[3] == 2 else P, f"means {f(a[:2], 2)}, p {a[2]:.3f}")}

def movement(mv, g):
    """mv: boys x scans x twelve measures, as h.head_movement gives them."""
    p = stats.ttest_ind(mv.mean(1)[g], mv.mean(1)[~g])[1]
    vox = np.array([2, 2, 4.])
    means = max((mv[k][:, :, :3].mean((0, 1)) / vox).max() for k in (g, ~g))
    return {"table1-no-head-movement-difference": (N if (p < .05).any() else R, f"least p {p.min():.3f}"),
            "head-displacement-below-voxel": (R if means < 1 or (mv[:, :, :3] < vox).all() else N, f"largest group mean {means:.2f} of a voxel")}

def pairs(y, corrected=True):
    t = h.pairs_t(y)
    return t.assign(q=t.p_x4 if corrected else t.p)

def best(y, k, corrected, loose=False):
    """Condition k against each other one: how many are significant with k higher. loose: the highest mean alone is partial."""
    t = pairs(y, corrected)
    c = h.CONDS[k]
    t = t[(t.a == c) | (t.b == c)]
    n = int(((t.q < .05) & (np.where(t.a == c, 1, -1) * t["a-b"] > 0)).sum())
    top = y.mean(0).argmax() == k
    return R if n == 3 else P if top and (n or loose) else N, f"highest {h.CONDS[y.mean(0).argmax()]}, p {f(t.q)}"

def apart(y, g, need_fourth=True):
    """NC above ADHD in the three conditions other than LR-FB, and (need_fourth) not significantly in LR-FB."""
    t = h.groups_t(y, g)
    n = sum(t.p_x4.iloc[i] < .05 and t.NC.iloc[i] > t.ADHD.iloc[i] for i in OTHER)
    ok = t.p_x4.iloc[1] >= .05 or not need_fourth
    return (R if n == 3 else P if n else N) if ok else N, "p x 4 " + f(t.p_x4)

def gain(y, g):
    a, n = y[g].mean(0), y[~g].mean(0)
    return (a[1] - a[0]) - (a[3] - a[2]) - (n[1] - n[0]) + (n[3] - n[2]), (a[[1, 3]].sum() - a[[0, 2]].sum()) - (n[[1, 3]].sum() - n[[0, 2]].sum())

def behaviour(B, d, g, corrected=True, rt="mean"):
    """B: measure -> boys x 4 (M1); d: the boys' rows; corrected: O3."""
    a, y = B["aprime"], B["hit"]
    A, H = h.anova(a, g), h.anova(y, g)
    out = {}
    fx = [[B[m].mean(1)[k].mean() for k in (g, ~g)] for m in ("fix_all", "fix_red")]
    ok = max(sum(v >= .9 for v in x) for x in fx)
    out["fixation-near-ceiling"] = (R if ok == 2 else P if ok else N, "ADHD, NC " + f(fx))
    for m, v, c in (("aprime", a, "table2-aprime-means"), ("hit", y, "table2-hit-rate-means")):
        e, t = map(np.array, PAPER[m])
        w = int((np.abs(np.r_[v[g].mean(0), v[~g].mean(0)] - e) <= t).sum())
        out[c] = (R if w == 8 else P if w >= 4 else N, f"{w} of 8 within")
    for m, v, T, lim in (("aprime", a, A, .10), ("hit-rate", y, H, .05)):
        three, two = gain(v, g)
        out[f"{m}-three-way-interaction"] = (R if T.p["GxFxR"] < lim and three > 0 else N, f"p {T.p['GxFxR']:.3f}")
        out[f"{m}-group-by-feedback"] = (R if T.p["GxF"] < .05 and two > 0 else N, f"p {T.p['GxF']:.3f}")
        out[f"{m}-group-main-effect"] = (R if T.p["G"] < .05 and T.est["G"] < 0 else N, f"p {T.p['G']:.4f}")
    out["aprime-reward-main-effect"] = (R if A.p["R"] < .05 and A.est["R"] > 0 else N, f"p {A.p['R']:.3f}")
    out["fig2a-adhd-best-with-large-reward-feedback"] = best(a[g], 1, corrected)
    t = pairs(a[g], corrected).q.iloc[[1, 5]]                # LR-noFB and SR-FB, each against SR-noFB
    out["fig2a-adhd-single-factor-no-gain"] = (N if (t < .05).any() else R, "p " + f(t))
    out["fig2a-nc-best-with-large-reward-no-feedback"] = best(a[~g], 0, corrected)
    out["fig2a-nc-above-adhd-three-conditions"] = apart(a, g, False)
    p = h.groups_t(a, g).p_x4.iloc[1]
    out["fig2a-large-reward-feedback-near-significant"] = (R if p >= .05 else N, f"p x 4 {p:.3f}")
    out["fig2b-group-differences-except-large-reward-feedback"] = apart(y, g)
    out["fig2b-adhd-highest-with-large-reward-feedback"] = best(y[g], 1, corrected, True)
    q = pairs(y[~g], corrected).q
    out["fig2b-nc-no-condition-differences"] = (N if (q < .05).any() else R, f"least p {q.min():.3f}")
    up = {k: (h.bonf(stats.ttest_1samp(y[m], .5)[1]) < .05) & (y[m].mean(0) > .5) for k, m in (("NC", ~g), ("ADHD", g))}
    pc = {k: "p x 4 " + f(h.bonf(stats.ttest_1samp(y[m], .5)[1])) for k, m in (("NC", ~g), ("ADHD", g))}
    n = up["NC"].sum()
    out["hit-rate-nc-above-chance"] = (R if n == 4 else P if n >= 2 else N, pc["NC"])
    n = up["ADHD"][OTHER].sum()
    out["hit-rate-adhd-above-chance-only-large-reward-feedback"] = ((R if n == 0 else P if n == 1 else N) if up["ADHD"][1] else N, pc["ADHD"])
    c = [stats.pearsonr(d.ksads.values.astype(float), a[:, i]) for i in range(4)]
    r, p = np.array([x.statistic for x in c]), h.bonf([x.pvalue for x in c])
    n = (p[OTHER] < .05).sum()
    near = (np.abs(r - PAPER["r"][0]) <= PAPER["r"][1]).all()
    out["table3-symptoms-predict-accuracy"] = (N if (r >= 0).any() or n < 2 else R if n == 3 and p[1] >= .05 and near else P, f"r {f(r)}, p x 4 {f(p)}")
    p = h.bonf([stats.pearsonr(d.piq.values.astype(float), a[:, i]).pvalue for i in range(4)])
    out["table3-iq-does-not-predict-accuracy"] = (N if (p < .05).any() else R, "p x 4 " + f(p))
    p = []
    for m in (("rt", "rt_hit") if rt == "mean" else ("rt_med", "rt_hit_med")):
        k = np.isfinite(B[m]).all(1)
        p.append(h.anova(B[m][k], g[k]).p.min())
    out["reaction-time-no-differences"] = (N if min(p) < .05 else R, "least p, all and hits " + f(p))
    return out

# ---------------------------------------------------------------- imaging
REG = ["Posterior Cingulate", "Paracentral Lobule", "Precuneus", "Postcentral Gyrus"]
def network(nc, ad):
    """The maps of M6 in each group."""
    out, T = {}, S.found(nc)
    for s, c in ((1, "table4-activated-network-nc"), (-1, "table4-deactivated-network-nc")):
        n = int(T.found[T.sign == s].sum())
        out[c] = (R if n >= 8 else P if n >= 5 else N, f"{n} of 9")
    q = [(len(m.passing(.01, 50)), int(S.found(m).found.sum())) for m in (nc, ad)]
    n = sum(a > b for a, b in zip(*q))
    out["fig3ab-nc-broader-task-response"] = (R if n == 2 else P if n else N, f"clusters {q[0][0]} against {q[1][0]}, regions {q[0][1]} against {q[1][1]}")
    v = [[posterior(m, r) for r in REG] for m in (ad, nc)]
    n = sum(a > b for a, b in zip(*v))
    out["fig3b-adhd-greater-posterior-deactivation"] = (R if n == 4 else P if n >= 2 else N, f"voxels ADHD {v[0]} NC {v[1]}")
    return out

def posterior(m, r):
    t = m.passing(.01, 50)
    return int((m.voxels(-1, t.label[t.sign == -1]) & S.label_mask([r])).sum())

def frontal(V, g):
    """The fROI values of M7. V: region -> boys x 4."""
    A, T = {n: h.anova(y, g).p for n, y in V.items()}, {n: h.groups_t(y, g) for n, y in V.items()}
    out = {}
    gf = [A[n]["GxF"] < .05 for n in ("l-MFG", "r-MFG")]
    rew = any(A[n][e] < .05 for n in ("l-MFG", "r-MFG") for e in ("R", "GxR", "FxR", "GxFxR"))
    out["table5-mfg-group-by-feedback"] = (R if all(gf) and not rew else P if any(gf) else N, f"G x F p {A['l-MFG']['GxF']:.3f} {A['r-MFG']['GxF']:.3f}")
    p = A["MeOFC"][["GxFxR", "GxR"]]
    out["table5-meofc-group-reward-feedback"] = ([N, P, R][int((p < .05).sum())], "G x F x R and G x R p " + f(p))
    p = A["r-AntI"]
    out["table5-right-insula-three-way"] = (R if p["GxFxR"] < .05 else N, f"p {p['GxFxR']:.3f}")
    p = {(n, e): A[n][e] for n in ("MeFG", "l-AntI", "r-AntOFC") for e in ("GxFxR", "GxF", "GxR", "FxR", "F", "R")}
    k = min(p, key=p.get)
    out["table5-other-frontal-no-effects"] = (N if p[k] < .05 else R, f"least p {p[k]:.3f} ({' '.join(k)}), {sum(x < .05 for x in p.values())} of 18")
    q = {n: (T[n].NC - T[n].ADHD).abs().values for n in V}
    n = sum(min(q[k][0], q[k][2]) > max(q[k][1], q[k][3]) for k in ("l-MFG", "r-MFG"))
    out["fig3c-mfg-group-difference-without-feedback"] = ([N, P, R][n], f"l-MFG {f(q['l-MFG'], 2)}, r-MFG {f(q['r-MFG'], 2)}")
    t = T["MeOFC"]
    ok = t.p_x4.iloc[3] < .05 and t.NC.iloc[3] < t.ADHD.iloc[3]
    out["fig3c-meofc-group-difference-small-reward-feedback"] = ((R if t.NC.values.argmin() == 3 and t.ADHD.values.argmax() == 3 else P) if ok else N, "p x 4 " + f(t.p_x4))
    t = T["r-AntI"]
    out["fig3c-right-insula-group-difference-large-reward-no-feedback"] = (R if t.p_x4.iloc[0] < .05 and t.ADHD.iloc[0] < t.NC.iloc[0] else N, "p x 4 " + f(t.p_x4))
    p = {n: t.p_x4.min() for n, t in T.items()}
    n = sum(p[k] < .05 for k in p if k != "r-AntOFC")
    out["fig3c-six-frontal-group-differences"] = (R if n == 6 and p["r-AntOFC"] >= .05 else P if n >= 3 else N, f"{n} of 6; " + " ".join(f"{k} {v:.3f}" for k, v in p.items()))
    return out

def rescaled(y, g, aprime, corrected=True):
    """The values of M8, boys x 4."""
    A, out = h.anova(y, g), {}
    out["rena-three-way-interaction"] = (R if A.p["GxFxR"] < .10 and gain(y, g)[0] > 0 else N, f"p {A.p['GxFxR']:.3f}")
    out["rena-group-by-feedback"] = (R if A.p["GxF"] < .05 else N, f"p {A.p['GxF']:.3f}")
    out["rena-group-by-reward"] = (R if A.p["GxR"] < .10 else N, f"p {A.p['GxR']:.3f}")
    out["rena-group-main-effect"] = (R if A.p["G"] < .05 and A.est["G"] < 0 else N, f"p {A.p['G']:.4f}")
    out["fig4a-adhd-highest-with-large-reward-feedback"] = best(y[g], 1, corrected)
    q = pairs(y[~g], corrected).q
    out["fig4a-nc-no-condition-differences"] = (N if (q < .05).any() else R, f"least p {q.min():.3f}")
    out["fig4a-group-differences-except-large-reward-feedback"] = apart(y, g)
    p = h.bonf([stats.pearsonr(y[k, i], aprime[k, i]).pvalue for k in (g, ~g) for i in range(4)])
    out["fig4b-no-within-group-correlation"] = (N if (p < .05).any() else R, f"least p x 4 {p.min():.3f}")
    return out

EFFECTS = (("l-MFG", ["GxF"]), ("r-MFG", ["GxF"]), ("r-AntI", ["GxFxR"]), ("MeOFC", ["GxR", "GxFxR"]), ("RENA", ["G"]), ("RENA", ["GxF"]))
def all_trials(V, W, y, z, g):
    """Region values and rescaled activity with correct trials (V, y) and with all trials (W, z)."""
    a, b = ({**{n: h.anova(x[n], g) for n in ("l-MFG", "r-MFG", "r-AntI", "MeOFC")}, "RENA": h.anova(v, g)} for x, v in ((V, y), (W, z)))
    n = sum(all((a[k].p[e] < .05) == (b[k].p[e] < .05) and np.sign(a[k].est[e]) == np.sign(b[k].est[e]) for e in es) for k, es in EFFECTS)
    return {"all-trials-qualitatively-similar": (R if n == 6 else P if n >= 4 else N, f"{n} of 6 kept")}

FIVE = ["l-MFG", "r-MFG", "l-AntI", "r-AntI", "MeOFC"]
def spl(): return S.label_mask(["Superior Parietal Lobule"], "Right")
def stg(): return S.label_mask(["Superior Temporal Gyrus"], "Left")
def mtg(): return S.label_mask(["Middle Temporal Gyrus"], "Left")
def prefrontal():
    return S.label_mask(["Superior Frontal Gyrus", "Middle Frontal Gyrus", "Inferior Frontal Gyrus", "Medial Frontal Gyrus", "Orbital Gyrus", "Rectal Gyrus",
                         "Anterior Cingulate", "Subcallosal Gyrus"])

def detected(W, reg):
    """Which of the five regions a significant cluster overlaps or comes within 8 mm of, and prefrontal clusters outside them."""
    det, out, pf = set(), [], prefrontal()
    for c in h.CONDS:
        for _, r in W[c].passing().iterrows():
            v = W[c].voxels(r.sign, [r.label])
            near = [n for n in FIVE if (v & reg[n]).any() or S.within(v, S.TABLE4.loc[n, ["x", "y", "z"]].values.astype(float))[1]]
            det |= set(near)
            if not near and (v & pf).any():
                out.append((c, int(r.sign), int(r.x), int(r.y), int(r.z), int((v & pf).sum())))
    return sorted(det), out

def whole_brain(W, reg, V, g, values):
    """W: condition -> map of M9 (positive: NC higher); reg: the fROIs; V: their values; values: region mask -> boys x 4."""
    out = {}
    hit = lambda c, s, masks: [[(W[c].voxels(s, [r.label]) & m).any() for m in masks] for _, r in W[c].passing().iterrows() if r.sign == s]
    least = {c: W[c].table.p_cluster.min() for c in h.CONDS}
    n = {c: len(W[c].passing()) for c in h.CONDS}
    out["fig5a-right-spl-group-difference"] = (R if any(x[0] for x in hit("LR-noFB", 1, [spl()])) else N, f"{n['LR-noFB']} clusters, least p {least['LR-noFB']:.4f}")
    k = max([sum(x) for x in hit("SR-FB", -1, [stg(), mtg()])], default=0)
    out["fig5c-left-temporal-group-difference"] = ([N, P, R][k], f"{n['SR-FB']} clusters, least p {least['SR-FB']:.4f}")
    out["fig5-no-group-difference-large-reward-feedback"] = (N if n["LR-FB"] else R, f"{n['LR-FB']} clusters, least p {least['LR-FB']:.4f}")
    k = sum(n[h.CONDS[i]] > 0 for i in OTHER)
    out["fig5-group-differences-other-conditions"] = (R if k == 3 else P if k else N, f"{k} of 3; least p " + f([least[h.CONDS[i]] for i in OTHER]))
    det, outside = detected(W, reg)
    out["fig5-prefrontal-differences-restricted"] = (R if len(det) == 5 and not outside else P if len(det) >= 3 else N, f"detected {det}, outside {len(outside)}")
    big = {}
    for name, y in (("r-SPL", values({"x": spl()})["x"]), ("l-STG/MTG", values({"x": stg() | mtg()})["x"]), ("r-AntI", V["r-AntI"]), ("MeOFC", V["MeOFC"])):
        t = h.groups_t(y, g)
        big[name] = h.CONDS[(t.NC - t.ADHD).abs().values.argmax()]
    k = (big["r-SPL"] == big["r-AntI"] == "LR-noFB") + (big["l-STG/MTG"] == big["MeOFC"] == "SR-FB")
    out["fig5e-parietal-temporal-patterns"] = ([N, P, R][k], "largest in " + ", ".join(f"{a} {b}" for a, b in big.items()))
    return out
