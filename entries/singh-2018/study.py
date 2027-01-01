"""Study-level tables for the Singh et al. (2018) entry: who was in which state, and each measure as a
participants x conditions array under a chosen reading.

A `Reading` is one combination of the choices the claims file leaves open for every EEG claim
(fig3j-cue-conflict-theta, "Groups" and "Preprocessing"), plus one found in the dataset:

- rule: blink components by correlation with the VEOG ('veog') or with a frontopolar map ('template').
- p824: participant 824 has no usable ON recording. 'fill' replaces their values by the group's mean
  (scripts; in maps and electrode tests they are left out, as the scripts leave NaN there),
  'first' uses their session 1 (OFF) for both states. Variants: 'drop', and 'late', session 2 from
  the trial at which electrode Cz settles. A control without a usable recording, which happens only
  in the variant with the script's epochs, is treated as under 'fill' throughout.
- p820: the order of participant 820's sessions, from participants.tsv ('tsv', ON first) or from the
  scripts' ONOFF.mat and PD_CONFLICT_VARS.xlsx ('script', OFF first).

`ADOPTED` is the assumption used when readings disagree: the VEOG rule is the first the criterion
names and uses the recorded eye channel; 'fill' is what the paper's statistics scripts do; 'tsv' is
the dataset's own label, gives the 14 patients ON first of the Methods, and agrees with the table
PDDys_4BIDS.xlsx of ds003490.
"""
from __future__ import annotations

import io
from itertools import product
from typing import NamedTuple

import numpy as np
import pandas as pd

import simon as S
import stats_simon as ST


class Reading(NamedTuple):
    rule: str = "veog"
    p824: str = "fill"
    p820: str = "tsv"

    def __str__(self):
        return f"{self.rule:8s} {self.p824:5s} {self.p820:6s}"


ADOPTED = Reading()
READINGS = [Reading(*r) for r in product(("veog", "template"), ("fill", "first"), ("tsv", "script"))]
CONTRASTS = dict(cue=("cue_con", "cue_inc"), response=("rc_con", "rc_inc"),
                 error=("correct", "error"), post_error=("pc_a", "pe_a"), post_error_b=("pc_b", "pe_b"))
CUE_ROI, RESP_ROI = (400, 500), (-200, 50)


def window(cond):
    lo, hi = CUE_ROI if cond.startswith("cue") else RESP_ROI
    return (S.TMS >= lo) & (S.TMS <= hi)


def db_map(m, cond, cycles=8, base=0):
    """dB map (frequency x time) at Cz. base 0: -300 to -200 ms, all cues. 1: -500 to -200 ms, cues
    answered correctly (the scripts' post-error baseline, a variant)."""
    return 10 * np.log10(m[f"power{cycles}"][cond] / m[f"base{cycles}"][base][:, None])


class Study:
    def __init__(self, people, recordings, late=None):
        self.people = people                      # participants.tsv indexed by Original_ID
        self.rec = {(o["stem"].split("/")[0], o["stem"].split("/")[1]): o for o in recordings}
        self.late = late
        self.ctl = sorted(people.index[people.Group == "CTL"])
        self.pd = sorted(people.index[people.Group == "PD"])

    def ids(self, state):
        return self.ctl if state == "CTL" else self.pd

    def session(self, pid, state, p820="tsv"):
        if state == "CTL":
            return "ses-01"
        first = self.people.loc[pid, "sess1_Med"]
        if pid == 820 and p820 == "script":
            first = "ON" if first == "OFF" else "OFF"
        return "ses-01" if first == state else "ses-02"

    def record(self, pid, state, r=ADOPTED):
        o = self.rec.get((self.people.loc[pid, "participant_id"], self.session(pid, state, r.p820)))
        if o is None or "unusable" in o:
            if r.p824 == "first" and state != "CTL":
                return self.rec[(self.people.loc[pid, "participant_id"], "ses-01")]
            return self.late if r.p824 == "late" else None
        return o

    def table(self, state, conds, get, r=ADOPTED):
        """participants x conditions of get(measures, condition); missing cells filled with the group's
        mean of that condition, or dropped with the participant when r.p824 is 'drop'."""
        X = []
        for i in self.ids(state):
            o = self.record(i, state, r)
            X.append([np.nan if o is None else get(o[r.rule], c) for c in conds])
        X = np.array(X, float)
        if r.p824 == "drop":
            return X[~np.isnan(X).any(1)]
        return np.where(np.isnan(X), np.nanmean(X, 0), X)

    def theta(self, state, contrast, r=ADOPTED, cycles=8, base=0):
        return self.table(state, CONTRASTS[contrast], lambda m, c: float(
            db_map(m, c, cycles, base)[S.THETA][:, window(c)].mean()), r)

    def erp(self, state, conds, first, second, r=ADOPTED):
        """|mean around latency 1 - mean around latency 2| (+-25 ms) at Cz, microvolts. Any baseline
        cancels in the difference."""
        def get(m, c, signed=False):
            w = [np.abs(S.TMS - t) <= 25 for t in (first, second)]
            return abs(float(m["erp"][c][w[0]].mean() - m["erp"][c][w[1]].mean()))
        return self.table(state, conds, get, r)

    def stack(self, state, get, r=ADOPTED):
        """get(measures) stacked over participants; a participant without a usable recording is left out."""
        o = [self.record(i, state, r) for i in self.ids(state)]
        X = [get(x[r.rule]) for x in o if x is not None]
        return np.array([x for x in X if np.isfinite(x).all()])

    def anovas(self, make, state="ON", readings=READINGS):
        """{reading: ANOVA of controls against patients} for make(state, reading)."""
        return {r: ST.anova(make("CTL", r), make(state, r)) for r in readings}


def show(res, note=""):
    """Print one ANOVA per reading; the adopted reading is marked."""
    print(f"{'blinks   824   820':22s}{note}")
    for r, a in res.items():
        print(("*" if r == ADOPTED else " ") + str(r), ST.fmt(a))


def verdicts(res, rule):
    """Outcome of rule(ANOVA) under every reading, and under the adopted one."""
    v = {r: rule(a) for r, a in res.items()}
    n = pd.Series(list(v.values())).value_counts().to_dict()
    print(f"-> adopted reading: {v[ADOPTED]}; over the {len(v)} readings: {n}")
    return v[ADOPTED]


def read_xlsx(files, name, sheet=0, **kw):
    return pd.read_excel(io.BytesIO(S.fetch(files[name]["url"])), sheet_name=sheet, **kw)


# ---------------------------------------------------------------- maps and scalp
def mean_map(a, b):
    return lambda m: (db_map(m, a) + db_map(m, b)) / 2


def diff_map(a, b):
    """b minus a."""
    return lambda m: db_map(m, b) - db_map(m, a)


def cluster_table(study, claim, get, kind="between", state="ON", labels=("all",), after=-500,
                  readings=READINGS, seeds=5, quiet=False):
    """Cluster tests under every reading (claim's seed), and under the adopted one with four more seeds.
    kind 'between': get(measures) maps, controls minus patients. kind 'within': get is a pair
    (condition, comparison) of map functions, tested within `state`.
    Returns {(reading, labels, seed shift): (rows, {band: (points above, points below)})}."""
    keys = [(r, l, 0) for l in labels for r in readings]
    keys += [(ADOPTED, l, 1000 * k) for l in labels for k in range(1, seeds)]
    data = {}
    for r in readings:
        if kind == "between":
            data[r] = (study.stack("CTL", get, r), study.stack(state, get, r))
        else:
            data[r] = (study.stack(state, get[0], r), study.stack(state, get[1], r))
    if kind == "within" and state == "CTL":        # nothing about the patients enters
        keys = [k for k in keys if k[0][1:] == ADOPTED[1:]]
    res = ST.cluster_many([data[r] + (dict(kind=kind, labels=l, seed=ST.seed_of(claim, s)),)
                           for r, l, s in keys])
    out = {}
    for k, x in zip(keys, res):
        rows, tot = ST.describe(x, S.FREX, S.TMS, after=after)
        out[k] = (rows, tot)
        if quiet:
            continue
        r, l, s = k; A, B = data[r]; big = rows[0] if rows else None
        print(("*" if r == ADOPTED else " ") + f"{r} {l:6s} seed+{s:<4d} n={len(A)},{len(B)}",
              f"points theta +{tot['theta'][0]}/-{tot['theta'][1]} alpha +{tot['alpha'][0]}/-{tot['alpha'][1]};",
              "largest:", "none" if big is None else
              f"mass {big['mass']} (95% {x['threshold']:.0f}) p={big['p']:.3f} {big['hz']} Hz {big['ms']} ms, "
              f"{big['positive']:.0%} positive", f"; significant clusters: {sum(q['significant'] for q in rows)}")
    out["maps"] = {k: res[i] for i, k in enumerate(keys) if k[0] == ADOPTED and k[2] == 0}
    return out


def tally(out, rule):
    """Outcome under each reading and seed: {labels: (adopted, over readings, over five seeds)}."""
    v = {k: rule(*t) for k, t in out.items() if k != "maps"}
    for l in dict.fromkeys(k[1] for k in v):
        ad = v[(ADOPTED, l, 0)]
        rd = pd.Series([x for k, x in v.items() if k[1] == l and k[2] == 0]).value_counts().to_dict()
        sd = [x for k, x in v.items() if k[1] == l and k[0] == ADOPTED]
        print(f"-> labels '{l}': adopted {ad}; over readings {rd}; over five seeds {pd.Series(sd).value_counts().to_dict()}")
    return v


def scalp(study, contrast, state="ON", r=ADOPTED):
    """Region theta at each electrode, condition minus comparison, for controls and patients."""
    a, b = CONTRASTS[contrast]
    g = lambda m: m["topo"][b] - m["topo"][a]
    return study.stack("CTL", g, r), study.stack(state, g, r)


def names(labels, mask):
    return " ".join(np.array(labels)[mask]) or "none"
