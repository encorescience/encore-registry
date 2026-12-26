"""Measures of the free-operant task on OSF:6gnr5 and on the authors' tables of the two earlier datasets.

Every choice comes from the claims file's "shared method", which cites the paper's Methods and its code:
the sample (both contingency ratings above 0), the trials (last training block and extinction test, active
trials only), the z-scored response rate, the BAI, the trial order and the +-0.5 coding. What follows the raw
task files in place of the deposited table is said in `raw_ratings`.
"""
import re

import numpy as np
import pandas as pd

import rstats

SUBSCALES = ["TICS_SOOV", "TICS_PREPE", "TICS_WODI", "TICS_EXWO", "TICS_LACK", "TICS_SOTE", "TICS_SOIS", "TICS_WORY",
             "TICS_WOOV", "BIS_attentional", "BIS_motor", "BIS_nonplanning", "STAIT_total"]
BIS = ["BIS_attentional", "BIS_motor", "BIS_nonplanning"]
AFFECT = ["STAIT_total", "TICS_WORY", "TICS_EXWO"]       # Results, individual differences, paragraph 1
RATINGS = {"OutcomeValued": ("finalRatings", False), "OutcomeDevalued": ("finalRatings", True),
           "FractalValued": ("fractalLiking", False), "FractalDevalued": ("fractalLiking", True)}
SEEDS = [0, 1000, 2000, 3000, 4000]                      # added to a claim's seed (docs/protocol.md, step 3)


def zscore(x):
    return (x - x.mean()) / x.std()                       # R's scale(): the n - 1 standard deviation


def file_id(path):
    m = re.search(r"sub-(\d+)_task-HAB(\d)day_session-(\d+)", path)
    return int(m[1]), f"{m[2]}-day", int(m[3])


def raw_ratings(raw):
    """One row per participant, read from the task files: the devalued outcome (`target`), the contingency test
    of session 1, and the ratings after devaluation, each filed as valued or devalued by that participant's own
    `target`. The Methods (Outcome devaluation) say each outcome and each fractal was rated; the deposited
    table does not hold this for every participant (see the notebook)."""
    rows = {}
    for path, mat in sorted(raw.items()):
        pid, group, session = file_id(path)
        data, row = mat["data"], rows.setdefault(pid, dict(ID=pid, group=group))
        row["target"] = str(data.target)
        if hasattr(data, "contingencyTest"):
            row.update(GoldContingency=data.contingencyTest.gold, DiamondContingency=data.contingencyTest.diamond)
        if hasattr(data, "finalRatings"):
            other = {"gold": "diamond", "diamond": "gold"}[row["target"]]
            for name, (field, devalued) in RATINGS.items():
                row[name] = getattr(getattr(data, field), row["target"] if devalued else other)
    return pd.DataFrame(rows.values()).set_index("ID").sort_index()


def selected_trials(b):
    """Active trials of the last training block and the extinction test, with the count of each cue's trials."""
    last = {"1-day": (1, [2, 3]), "3-day": (3, [4, 5])}
    keep = pd.concat([b[(b.group == g) & (b.session == s) & b.run.isin(r)] for g, (s, r) in last.items()])
    t = keep[keep.cue.isin(["valued", "devalued"])].sort_values(["ID", "run", "trial"]).copy()
    t["order"] = t.groupby(["ID", "prepost", "cue"]).cumcount() + 1
    return t.reset_index(drop=True)


def add_codes(t):
    """Deviation coding, first level alphabetically at +0.5 (claims file, shared method)."""
    t = t.assign(cue_c=np.where(t.cue == "devalued", .5, -.5), phase_c=np.where(t.prepost == "post", .5, -.5),
                 group_c=np.where(t.group == "1-day", .5, -.5))
    t["cue_phase"] = t.cue_c * t.phase_c
    t["one"] = 1.
    return t


def adaptation(t, value):
    """(valued post - valued pre) - (devalued post - devalued pre) of `value`, one per participant."""
    m = t.groupby(["ID", "prepost", "cue"])[value].mean().unstack(["prepost", "cue"])
    return (m[("post", "valued")] - m[("pre", "valued")]) - (m[("post", "devalued")] - m[("pre", "devalued")])


def change_scores(t):
    """Post minus pre of the mean raw response rate, per participant and cue."""
    m = t.groupby(["ID", "group", "prepost", "cue"]).pressFreq.mean().unstack("prepost")
    return (m["post"] - m["pre"]).unstack("cue").reset_index("group")


def clusters(bai, group, rng, nrep=500):
    """Two-cluster FlexMix model of the BAI with group; True for the cluster of higher mean BAI."""
    fit = rstats.flexmix(bai.to_numpy(), (group == "3-day").to_numpy(float), 2, nrep, rng)
    means = [bai[fit["cluster"] == k].mean() for k in range(2)]
    return pd.Series(fit["cluster"] == int(np.argmax(means)), index=bai.index, name="sensitive"), fit


def factor_scores(q, columns, rotate="oblimin"):
    """Three factors of z-scored scores, named by their loadings: impulsivity (largest sum over the BIS-11
    subscales), affective stress (largest STAI-Trait loading of the other two), socio-occupational stress."""
    Z = q[columns].apply(zscore)
    fa = rstats.fa_ml(np.corrcoef(Z.to_numpy(), rowvar=False), 3, rotate)
    L = pd.DataFrame(fa["loadings"], index=columns)
    imp = L.loc[BIS].sum().idxmax()
    aff = L.loc["STAIT_total"].drop(imp).idxmax()
    order = [3 - imp - aff, aff, imp]
    names = ["socio-occupational", "affective", "impulsivity"]
    L = L[order].set_axis(names, axis=1)
    Phi = pd.DataFrame(fa["Phi"][np.ix_(order, order)], names, names)
    scores = pd.DataFrame(Z.to_numpy() @ fa["weights"][:, order], index=q.index, columns=names)
    return L, Phi, scores, pd.Series(fa["R2"][order], names)


def moderation(t, scores, trial_factor=False):
    """One LMM per factor: response rate on group x cue x phase x factor score plus trial order."""
    rows = {}
    for name in scores:
        d = t[t.ID.isin(scores.index)].copy()
        d["score"] = d.ID.map(scores[name])
        X = rstats.design(d, ["group_c", "cue_c", "phase_c", "score"], [] if trial_factor else ["order"])
        if trial_factor:
            for k in range(2, 7):
                X[f"order{k}"] = (d.order == k).to_numpy(float)
        fit = rstats.LMM(d.press, X, d[["one", "cue_c", "phase_c", "cue_phase"]], d.ID)
        rows[name] = {**fit.table().loc["group_c:cue_c:phase_c:score"], "singular": fit.singular, "n": fit.m}
    return pd.DataFrame(rows).T


def prior_trials(db, name):
    """Trials and normalised measures of an earlier dataset (preprocessing of the reanalysis code)."""
    d = db.copy()
    d["cue"], d["ID"] = d.cue.str.lower(), d.ID.astype(int)
    t = selected_trials(d)
    if name == "pool":
        t.loc[t.ID == 115, "hunger"] = np.nan             # recorded on a wrong scale (reanalysis code)
    by = t.groupby("site")
    for new, old in [("press", "pressFreq"), ("liking", "outcomeliking"), ("hungerz", "hunger")]:
        t[new] = by[old].transform(zscore)                # Gera is one site
    t = add_codes(t)
    p = t.groupby("ID")[["group", "site"]].first()
    p["BAI"], p["PCI"] = adaptation(t, "press"), adaptation(t, "liking")
    h = t.groupby(["ID", "prepost"]).hungerz.mean().unstack()
    p["HCI"] = h["pre"] - h["post"]
    return t, p
