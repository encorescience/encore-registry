"""The three-step fit of 2.5 for participants, with every open detail as a choice.

`SIM` holds the choices that need new simulations and `PICK` those that only change which k is best; the first
of each is the adopted one. The reasons are given in the notebooks.
"""
from concurrent.futures import ThreadPoolExecutor
from itertools import product

import numpy as np
import pandas as pd

import cdm
import model as mo

BETAS = np.round(np.arange(.003, .1, .003), 3)
KS = np.round(np.arange(0, 3.01, .1), 1)
# scaling: alpha fixed at -0.018 (2.5.1) on stimuli centred on 0.5 or as shown, or alpha tied to beta as in the code
SCALINGS = {"centred": dict(centred=True, tied=False), "as shown": dict(centred=False, tied=False),
            "centred, alpha tied": dict(centred=True, tied=True), "as shown, alpha tied": dict(centred=False, tied=True)}
SIM = dict(scaling=("centred", "as shown"), shift=(1000, 200), reward=("code", "text"))
PICK = dict(unlearned=("above", "out"), unit=("episodes", "frac"), kmax=(3.0, 2.5))
SIM0, PICK0 = tuple(v[0] for v in SIM.values()), tuple(v[0] for v in PICK.values())
ALL_SIM, ALL_PICK = list(product(*SIM.values())), list(product(*PICK.values()))
# the same with alpha tied to beta; run apart, with a generator of their own
TIED_SIM = list(product(tuple(SCALINGS)[2:], SIM["shift"], SIM["reward"]))
ONE_OFF = [r for r in ALL_SIM if sum(a != b for a, b in zip(r, SIM0)) <= 1]
MEASURES = ["RT", "PFi", "tL"]
pool = ThreadPoolExecutor(4)


def stimuli(d):
    """Mean stimulus of the first trial and dS by episode, for nH 0 and for the two blocks of nH 1."""
    g = d[(d.TE == 1) & ~d.error].groupby(["nH", "ep"])
    m, s = g[["sL", "sR"]].first().mean(axis=1), g.dS.first()
    return {0: (m.loc[0].values, s.loc[0].values), 1: (m.loc[1].values[:50], s.loc[1].values[:50]),
            2: (m.loc[1].values[50:], s.loc[1].values[50:])}


def fit(targets, stim, blk, readings, claim, add=0):
    """Rows of best fits, one per participant, simulation reading and way of picking k. `targets` is a dict of
    cdm.fit_targets by participant; every simulation has its own generator spawned from the claim's seed."""
    rng = np.random.default_rng(cdm.seed(claim, add))
    grids = {c: mo.rt_grid(rng, pool, *stim[0], mo.TAUS, BETAS, **SCALINGS[c])
             for c in dict.fromkeys(r[0] for r in readings)}
    done, rows = {}, []
    for (s, t), (scaling, shift, reward) in product(targets.items(), readings):
        if (s, scaling, shift) not in done:
            done[s, scaling, shift] = mo.fit_rt(t["rt"], t["vd"], grids[scaling], mo.SHIFTS[shift])
        a = done[s, scaling, shift]
        key = (scaling, reward, a["tau"], a["beta"], tuple(t["phi0"]))
        if key not in done:
            done[key] = mo.learning_grid(rng, pool, *stim[blk], a["tau"], a["beta"], t["phi0"], KS,
                                         reward=reward, **SCALINGS[scaling])
        for pick in ALL_PICK:
            b = mo.fit_k(t["pf5"], t["tl"], done[key], *pick)
            rows.append(dict(subj=s, sim=(scaling, shift, reward), pick=pick, tau=a["tau"], beta=a["beta"], k=b["k"],
                             shift=a["shift"], RT=1 - a["ks"], VD=t["vd"], VD_model=a["vd_sim"], PFi=b["gf_pf"], tL=b["gf_tl"],
                             tl=t["tl"], tl_model=b["tl_sim"], runs_learned=b["learned"]))
    return pd.DataFrame(rows)


def name(sim, pick):
    """A reading in words, for the printed tables."""
    return (f"stimuli {sim[0]}, shift within {sim[1]} ms, reward {sim[2]}; not learned: "
            f"{'51' if pick[0] == 'above' else 'left out'}, L in {'episodes' if pick[1] == 'episodes' else 'fractions'}, k to {pick[2]:.1f}")
