"""The readings of the claims file's criteria, run on the trials and amplitudes of bandit.py.

Main readings, and where each comes from:
- cue type: that of the inserted image (Results, "in response to the presentation of each novel cue
  type"; code/GC_Bandit_Step2_ERP_TF_Analyses.m averages by the type of the insertion);
- pre-insertion trial: the trial before the insertion (Figure 1B legend; the same code);
- baseline: -200 to 0 ms (the same code, B1 and B2; the paper gives no window);
  The authors' code settles these three: it is the code that made the ERPs (Step 2) and plots them
  (Step 3), and the notebook prints its lines;
- outliers: trials whose P3a and P3b (two predictors) lie at a squared Mahalanobis distance above
  13.82 within a participant (Methods, Modeling Approach and Outlier Removal: "ERP trial outliers");
- best alternative: with tied reward probabilities a choice of either counts. ASSUMPTION: the paper
  does not say; it is the reading nearest its definition, as both have the highest probability;
- denominator: trials with a response. ASSUMPTION; all trials are run as a variant.
"""
import itertools
import multiprocessing as mp

import numpy as np
import pandas as pd

import rlmm

CUTOFF = 13.82
OUTLIERS = {"trial": "trials, P3a and P3b", "none": "none", "row": "rows, P3a and P3b",
            "row_dv": "rows, amplitude and outcome", "trial_dv": "trials, amplitude and choice"}
MAIN = dict(base="200", pre="before", cue="inserted", out="trial", tie="c", den="responded")


def md2(z):
    """Squared Mahalanobis distance of each row from the mean of the rows."""
    z = np.asarray(z, float)
    z = z - z.mean(0)
    return np.einsum("ij,jk,ik->i", z, np.linalg.inv(np.cov(z.T)), z)


def behaviour(ins, tie="c", den="responded", cue="inserted"):
    """Explore minus exploit on the first trial after an insertion, per participant and cue type."""
    y = ins[(ins.lag == 1) & (ins.resp | (den == "all"))].dropna(subset=["best_" + tie])
    y = y.assign(c=y.alc if cue == "inserted" else y.chosen_alc, nb=y.nov - y["best_" + tie])
    y = y.dropna(subset=["c"])
    return y.groupby(["PID", "c"]).agg(nb=("nb", "mean"), nov=("nov", "mean"), n=("nb", "size"))


def amplitudes(amp, ins, base="200", pre="before", cue="inserted", out="trial", shift=1, tie="c", comp="P3a"):
    """P3a and P3b of the post-insertion trial (shift 1) or the insertion trial (shift 0) minus the
    pre-insertion trial, per participant and cue type, in microvolts."""
    a = amp[amp.good].assign(P3a=lambda d: d["P3a_" + base], P3b=lambda d: d["P3b_" + base])
    if out == "trial":
        a = a[np.concatenate([md2(g[["P3a", "P3b"]]) < CUTOFF for _, g in a.groupby("PID", sort=False)])]
    a = a.set_index(["PID", "trial"])[["P3a", "P3b"]]
    x = ins[ins.lag == shift]
    x = x.assign(c=x.alc if cue == "inserted" else x.chosen_alc).dropna(subset=["c"])
    po = x.join(a, on=["PID", "trial"])
    if out == "trial_dv":  # the choice of a trial: 1 novel, -1 best alternative, 0 worst
        po["ch"] = po.nov - po["best_" + tie]
        k = po[[comp, "ch"]].notna().all(axis=1)
        far = pd.concat([pd.Series(md2(g[[comp, "ch"]]) >= CUTOFF, g.index) if g.ch.std() > 0 else
                         pd.Series(False, g.index)
                         for _, g in po.reset_index(drop=True)[k.to_numpy()].groupby("PID")])
        po = po.reset_index(drop=True)
        po.loc[far.index[far], ["P3a", "P3b"]] = np.nan
    pr = x.assign(trial=x.ins - 1 if pre == "before" else x.ins).join(a, on=["PID", "trial"])
    g = ["PID", "c"]
    return po.groupby(g)[["P3a", "P3b"]].mean() - pr.groupby(g)[["P3a", "P3b"]].mean()


def _slope(alc, hd):
    return rlmm.cell(alc, hd, slope=True, three=True, ref_hd=True)


SLOPES = {"HD alc": _slope(1, 1), "HD non": _slope(0, 1), "CTL alc": _slope(1, 0), "CTL non": _slope(0, 0)}
CONTRASTS = {
    "HD alc-non": SLOPES["HD alc"] - SLOPES["HD non"],
    "CTL alc-non": SLOPES["CTL alc"] - SLOPES["CTL non"],
    "mean alc-non": (SLOPES["HD alc"] - SLOPES["HD non"] + SLOPES["CTL alc"] - SLOPES["CTL non"]) / 2,
    "alc HD-CTL": SLOPES["HD alc"] - SLOPES["CTL alc"],
    "non HD-CTL": SLOPES["HD non"] - SLOPES["CTL non"]}


def three_way(d, dv, comp, k_sigma=1.345, both_references=False):
    """Robust model dv ~ cue * group * amplitude + (1 | participant), one row per participant and cue.

    Reference levels are alcohol and hazardous drinkers, as in the authors' chunks for the P3, so a
    positive three-way term means that the slope for alcohol relative to non-alcohol is greater in
    hazardous drinkers. With controls as the reference group the same term has the opposite sign.
    """
    d = d.dropna(subset=[dv, comp]).reset_index()
    X = rlmm.design(d.c, d.hd, d[comp].to_numpy(), ref_hd=True)
    f = rlmm.rlmer(d[dv].to_numpy(), X, d.PID.to_numpy(), k_sigma)
    k = rlmm.coef_table(f)
    r = dict(n=len(d), b=k[7, 0], se=k[7, 1], df=k[7, 3], p=k[7, 4], b_std=k[7, 0] * d[comp].std(),
             converged=f["converged"], low_weight=int((f["we"] < 0.5).sum()))
    r["terms"] = {n: k[i][[0, 1, 4]] for i, n in zip((4, 5, 6, 7), ("P3", "cue x P3", "group x P3", "three-way"))}
    if both_references:  # the same model with controls as the reference group
        g = rlmm.design(d.c, d.hd, d[comp].to_numpy(), ref_hd=False)
        k2 = rlmm.coef_table(rlmm.rlmer(d[dv].to_numpy(), g, d.PID.to_numpy(), k_sigma))
        r["terms_ctl"] = {n: k2[i][[0, 1, 4]] for i, n in zip((4, 5, 6, 7), r["terms"])}
    r["slopes"] = {n: rlmm.contrast(f, L) for n, L in SLOPES.items()}
    r["con"] = {n: rlmm.contrast(f, L) for n, L in CONTRASTS.items()}
    return r


_shared = {}


def _job(z):
    base, pre, cue, out, dv, comp, tie, den, shift, ks = z
    s = _shared
    d = amplitudes(s["amp"], s["ins"], base, pre, cue, out, shift, tie, comp).join(s["coef"])
    d = d.join(behaviour(s["ins"], tie, den, cue)).join(s["hd"], on="PID").dropna(subset=["P3a", "P3b", dv])
    n0 = len(d)
    if out == "row":
        d = d[md2(d[["P3a", "P3b"]]) < CUTOFF]
    if out == "row_dv":
        d = d[md2(d[[comp, dv]]) < CUTOFF]
    main = (base, pre, cue, out, tie, den) == tuple(MAIN.values()) and shift == 1 and ks == 1.345
    r = three_way(d, dv, comp, ks, both_references=main)
    return dict(base=base, pre=pre, cue=cue, out=out, dv=dv, comp=comp, tie=tie, den=den, shift=shift,
                k_sigma=ks, dropped=n0 - len(d), **r)


def grid():
    """Every combination of the open readings for each outcome and component, then variants of the
    main reading in the settings that are not crossed."""
    G, m = [], MAIN
    pairs = list(itertools.product(("nb", "BONUS", "IEV"), ("P3a", "P3b")))
    for dv, comp in pairs:
        outs = ["trial", "none", "row", "row_dv"] + (["trial_dv"] if dv == "nb" else [])
        for base, pre, cue, out in itertools.product(("200", "500"), ("before", "insertion"),
                                                     ("inserted", "chosen"), outs):
            G.append((base, pre, cue, out, dv, comp, "c", "responded", 1, 1.345))
        G.append((m["base"], m["pre"], m["cue"], m["out"], dv, comp, "c", "responded", 1, 2.28))
        G.append((m["base"], m["pre"], m["cue"], m["out"], dv, comp, "c", "responded", 0, 1.345))
    for comp in ("P3a", "P3b"):
        for tie, den in (("a", "responded"), ("b", "responded"), ("e", "responded"), ("c", "all")):
            G.append((m["base"], m["pre"], m["cue"], m["out"], "nb", comp, tie, den, 1, 1.345))
        G.append((m["base"], m["pre"], m["cue"], m["out"], "nov", comp, "c", "responded", 1, 1.345))
    return G


def crossed():
    """The rest of the cross that grid() leaves out: every reading of ties and of the denominator, the
    probability of the novel image alone, and the weights fitted separately per cue type, each under
    every combination of baseline, pre-insertion trial, cue type and outlier rule. Reading d of ties
    differs from c only for the worst alternative, so it is not repeated."""
    G = []
    for base, pre, cue, comp in itertools.product(("200", "500"), ("before", "insertion"),
                                                  ("inserted", "chosen"), ("P3a", "P3b")):
        for out in ("trial", "none", "row", "row_dv", "trial_dv"):
            for dv, tie, den in [("nb", t, d) for t in "abce" for d in ("responded", "all")
                                 if (t, d) != ("c", "responded")] + [("nov", "c", "responded"), ("nov", "c", "all")]:
                G.append((base, pre, cue, out, dv, comp, tie, den, 1, 1.345))
            if out != "trial_dv":
                G += [(base, pre, cue, out, dv, comp, "c", "responded", 1, 1.345) for dv in ("BONUS_sep", "IEV_sep")]
    return G


def run_grid(amp, ins, coef, hd, settings=None, processes=4):
    """Fit the grid in parallel (forked, so that the workers share the trials)."""
    _shared.update(amp=amp, ins=ins, coef=coef, hd=hd)
    with mp.get_context("fork").Pool(processes) as pool:
        return pd.DataFrame(pool.map(_job, settings or grid(), chunksize=2))
