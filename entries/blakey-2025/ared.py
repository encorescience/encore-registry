"""Loading and model data for OSF:qr6ne, the data of Blakey et al. (2025), Child Development,
doi:10.1111/cdev.70020 ("Assessing reflective belief revision in children, dogs and pigs").

The project's trial table, Data/combined_kids_dogs_pigs_data.csv, holds one row per trial for all
132 subjects tested (54 dogs, 43 children, 35 pigs), with the per-subject inclusion flag
`c4follow`. Files are read from OSF Storage at the versions of the registry's target list, into
memory, and their SHA-256 is checked. Nothing is written to disk.

The paper's analysis script (Analysis/ARED_analysis_kids_dogs_pigs_MODELS_OSF.R, version 4) starts
from objects stored in an R workspace (ared, first_exposures, ared.c1, aredt) that it does not
build. They are rebuilt here from the trial table, following the script and the paper, and
checked against the workspace, which rdata.py reads (the notebook shows they hold the same trials):

- `demo_trials`: included subjects (c4follow == "yes"; Method, Procedure: following the evidence
  in at least three of the first four crouching trials with the Demonstrator), the Reliable
  (role "Reliable B") and Unreliable informants' trials of the three actions (Method,
  Demonstration Phase: "The Demonstrator ... was not included in any of the analyses"). As in the
  script (lines 95, 116), follow_cue is set missing when choice is "No" and a missing peeked is 0.
- `first_trials`: the first trial with each informant in each action (Results, Evidence
  Following: First Trials, "including only the first trial with each informant in each action"),
  that is, in the fixed order of Table 1, C5B and C9U, L3B and L7U, S3U and S7B. As in the script
  (lines 586 to 590), follow_cue is missing when choice is "No", a missing choice counts as "No",
  and a missing peeked is 0.
- `transfer_trials`: Transfer trials of included subjects with the preferred informant built as
  the script builds it (lines 1684 to 1726): Screen Choice and Pointing, the informant chosen;
  Begging, the informant chosen (children) or approached first (dogs, pigs); Unsolvable, the
  data's preferred_informant (children) or the informant touched first (dogs, pigs).

Model variables follow the script: action as a number -1, 0, 1 (crouching, lifting, sound; lines
123 and 159; the first-trial latency models code it 1, 2, 3, as the workspace's hes1.data and the
stored fits made on it do, though the script's line 1276 recodes it: an assumption the notebook
states and runs both ways); dummy variables used in random slopes centred on the model data (lines 146 to 150);
treatment-coded fixed effects with R's reference levels (informant "Reliable B", species "dog",
side "Left", peeking "no peeking").
"""

from __future__ import annotations

import hashlib
import io
import time

import fsspec
import numpy as np
import pandas as pd

from mixed import RETerm, Structure

OSF_PROJECT = "qr6ne"
PUBLISHED_VERSION = "2025-08-01T17:03:07.136834"

# path: (download address, version, size, sha256), from targets/osf.json
FILES = {
    "Data/combined_kids_dogs_pigs_data.csv": (
        "https://osf.io/download/3jfrb/", 1, 4340443,
        "c47d4fc29900e06b6801afc39ae7c395cac31bec87efa7e72ed18a810ef725d9"),
    "Data/ARED_kids+dogs+pigs_data_dictionary.csv": (
        "https://osf.io/download/qv5dn/", 1, 20335,
        "5134daae4d4928156bca156e77aa455dbcdfea2adfe7e2946eb3583eec4fd598"),
    "Analysis/ARED_analysis_kids_dogs_pigs_MODELS_OSF.R": (
        "https://osf.io/download/z9wth/", 4, 112827,
        "9ddc9a76bb886987148dbb21eb7f0504351e0828e1dbb05634896ad832dc2e29"),
    "Analysis/ARED_analysis_kids_dogs_pigs_MODELS_OSF.RData": (
        "https://osf.io/download/276w8/", 1, 72280990,
        "0a696c1fccb1ab1be662ef7fea815e52b295cc4df70816c35b398ccf6b003fc9"),
}

FIRST_TRIALS = ["C5B", "C9U", "L3B", "L7U", "S3U", "S7B"]
ACTION_NUM = {"crouch": -1, "lift": 0, "sound": 1}
SPECIES = ["dog", "human", "pig"]  # R's alphabetical levels; dog is the reference


def read_file(path, tries=6):
    """Read one file at its pinned version into memory and check its SHA-256."""
    url, version, size, sha = FILES[path]
    last = None
    for i in range(tries):
        try:
            with fsspec.filesystem("http").open(f"{url}?version={version}", block_size=2**20,
                                                size=size) as fh:
                data = fh.read()
            if hashlib.sha256(data).hexdigest() != sha:
                raise IOError(f"sha256 mismatch for {path}")
            return data
        except Exception as e:  # OSF answers 5xx now and then
            last = e
            time.sleep(5 * (i + 1))
    raise last


def load_trials():
    df = pd.read_csv(io.BytesIO(read_file("Data/combined_kids_dogs_pigs_data.csv")), low_memory=False)
    return df


def subjects(df):
    """One row per subject."""
    return df.drop_duplicates("runID").set_index("runID")


def demo_trials(df):
    d = df[(df.c4follow == "yes") & df.informant_role.isin(["Reliable B", "Unreliable"])
           & df.action.isin(list(ACTION_NUM))].copy()
    d.loc[d.choice == "No", "follow_cue"] = np.nan
    d["peeked"] = d.peeked.fillna(0)
    d["action_num"] = d.action.map(ACTION_NUM)
    return d


def first_trials(df):
    d = df[(df.c4follow == "yes") & df.Trial_number.isin(FIRST_TRIALS)].copy()
    d.loc[d.choice == "No", "follow_cue"] = np.nan
    d["choice"] = d.choice.fillna("No")
    d["peeked"] = d.peeked.fillna(0)
    d["action_num"] = d.action.map(ACTION_NUM)
    return d


def _side_informant(side, rel_side, unrel_side):
    out = pd.Series(np.nan, index=side.index, dtype=object)
    out[(side == rel_side) & side.isin(["Left", "Right"])] = "Reliable B"
    out[(side == unrel_side) & side.isin(["Left", "Right"])] = "Unreliable"
    return out


def transfer_trials(df):
    """Transfer trials with the preferred informant as the script builds it."""
    t = df[(df.c4follow == "yes")
           & df["transfer.task"].isin(["Screen Choice", "Pointing", "Begging", "Unsolvable"])].copy()
    t["task_count"] = t["transfer.task"].map({"Screen Choice": 0, "Pointing": 1, "Begging": 2, "Unsolvable": 3})
    t["trial_count.task"] = t.Trial_number.str[-1].astype(int) - 1
    contact = _side_informant(t["transfer.contact.1"], t.transfer_reliable_side, t.transfer_unreliable_side)
    # transfer.approach.1 holds "Left " and "Right ", with a trailing space, in the CSV
    approach = _side_informant(t["transfer.approach.1"].str.strip(), t.transfer_reliable_side,
                               t.transfer_unreliable_side)
    pi = pd.Series(np.nan, index=t.index, dtype=object)
    sc_p = t["transfer.task"].isin(["Screen Choice", "Pointing"])
    pi[sc_p] = t.informant_chosen[sc_p]
    hb = (t.species == "human") & (t["transfer.task"] == "Begging")
    pi[hb] = t.informant_chosen[hb]
    ab = (t.species != "human") & (t["transfer.task"] == "Begging")
    pi[ab] = approach[ab]
    hu = (t.species == "human") & (t["transfer.task"] == "Unsolvable")
    pi[hu] = t.preferred_informant[hu]
    au = (t.species != "human") & (t["transfer.task"] == "Unsolvable")
    pi[au] = contact[au]
    t["preferred_code"] = pi
    return t


# ---------------------------------------------------------------- design matrices

def _c(x):
    x = np.asarray(x, float)
    return x - x.mean()


def demo_design(d, response, latency=False, terms="full"):
    """Fixed effects and random effects of the Demonstration-phase models.

    `terms`: "full" (informant x species x action), "no3" (without the three-way term),
    "red2" (informant + species x action), "main" (informant + species + action),
    "null" (controls only). Controls: action side, and peeking for latency.
    """
    d = d[d[response].notna()].copy()
    U = (d.informant_role == "Unreliable").astype(float).values
    hu = (d.species == "human").astype(float).values
    pg = (d.species == "pig").astype(float).values
    a = d.action_num.astype(float).values
    side = (d["action.side"] == "Right").astype(float).values
    pk = (d.peeked == 1).astype(float).values
    cols = {"(Intercept)": np.ones(len(d))}
    if terms != "null":
        cols.update({"informant_roleUnreliable": U, "specieshuman": hu, "speciespig": pg, "action_num": a})
    cols["action.sideRight"] = side
    if latency:
        cols["peekedpeeking"] = pk
    if terms in ("full", "no3"):
        cols.update({"informant_roleUnreliable:specieshuman": U * hu, "informant_roleUnreliable:speciespig": U * pg,
                     "informant_roleUnreliable:action_num": U * a})
    if terms in ("full", "no3", "red2"):
        cols.update({"specieshuman:action_num": hu * a, "speciespig:action_num": pg * a})
    if terms == "full":
        cols.update({"informant_roleUnreliable:specieshuman:action_num": U * hu * a,
                     "informant_roleUnreliable:speciespig:action_num": U * pg * a})
    names = list(cols)
    X = np.column_stack([cols[k] for k in names])
    y = d[response].astype(float).values
    return d, X, names, y


def demo_re(d, response, latency=False, dyad_correlated=False, subject_correlated=True):
    """Random effects of the script's Demonstration-phase models (lines 167 to 168, 1033 to 1034):
    colour dyad, intercept and slopes informant x (pig + human) x action + side (+ peeking for
    latency); subject, intercept and slopes informant x action + side; dummies centred."""
    d = d[d[response].notna()]
    Uc = _c(d.informant_role == "Unreliable")
    huc = _c(d.species == "human")
    pgc = _c(d.species == "pig")
    a = d.action_num.astype(float).values
    sc = _c(d["action.side"] == "Right")
    dy = [np.ones(len(d)), Uc, pgc, huc, a, Uc * pgc, Uc * huc, Uc * a, pgc * a, huc * a,
          Uc * pgc * a, Uc * huc * a, sc]
    dyn = ["(Intercept)", "U", "pig", "human", "a", "U:pig", "U:human", "U:a", "pig:a", "human:a",
           "U:pig:a", "U:human:a", "side"]
    if latency:
        dy.append(_c(d.peeked == 1))
        dyn.append("peeking")
    sub = [np.ones(len(d)), Uc, a, Uc * a, sc]
    subn = ["(Intercept)", "U", "a", "U:a", "side"]
    dyad_codes = pd.Categorical(d["colour.dyad"]).codes
    subj_codes = pd.Categorical(d.runID).codes
    return Structure([
        RETerm("colour.dyad", dyad_codes, np.column_stack(dy), dyn, dyad_correlated),
        RETerm("runID", subj_codes, np.column_stack(sub), subn, subject_correlated),
    ])


def transfer_design(t, terms="full"):
    t = t[t.preferred_code.notna()].copy()
    hu = (t.species == "human").astype(float).values
    pg = (t.species == "pig").astype(float).values
    task = t.task_count.astype(float).values
    trial = t["trial_count.task"].astype(float).values
    side = (t.transfer_reliable_side == "Right").astype(float).values
    cols = {"(Intercept)": np.ones(len(t))}
    if terms == "full":
        cols.update({"specieshuman": hu, "speciespig": pg, "task_count": task})
    cols.update({"trial_count.task": trial, "transfer_reliable_sideRight": side})
    if terms == "full":
        cols.update({"specieshuman:task_count": hu * task, "speciespig:task_count": pg * task})
    names = list(cols)
    X = np.column_stack([cols[k] for k in names])
    y = (t.preferred_code == "Reliable B").astype(float).values
    return t, X, names, y


def transfer_re(t):
    """Random effects of full.pi.rc (script lines 1825 to 1830): colour dyad, uncorrelated,
    intercept, pig x task, trial, side; subject, correlated, intercept, task, trial, side."""
    t = t[t.preferred_code.notna()]
    pgc = _c(t.species == "pig")
    task = t.task_count.astype(float).values
    trial = t["trial_count.task"].astype(float).values
    sc = _c(t.transfer_reliable_side == "Right")
    dy = [np.ones(len(t)), pgc, task, pgc * task, trial, sc]
    sub = [np.ones(len(t)), task, trial, sc]
    return Structure([
        RETerm("colour.dyad", pd.Categorical(t["colour.dyad"]).codes, np.column_stack(dy),
               ["(Intercept)", "pig", "task", "pig:task", "trial", "side"], False),
        RETerm("runID", pd.Categorical(t.runID).codes, np.column_stack(sub),
               ["(Intercept)", "task", "trial", "side"], True),
    ])


# ---------------------------------------------------------------- estimated marginal means

def _row(names, species, action, U, side, peek):
    hu, pg = float(species == "human"), float(species == "pig")
    v = {"(Intercept)": 1.0, "informant_roleUnreliable": U, "specieshuman": hu, "speciespig": pg,
         "action_num": action, "action.sideRight": side, "peekedpeeking": peek}
    out = []
    for n in names:
        parts = n.split(":")
        out.append(np.prod([v[p] for p in parts]))
    return np.array(out)


def emm_vector(names, species, action):
    """Coefficient vector of the estimated marginal mean of one species at one value of action,
    averaged with equal weights over the levels of informant, action side and (latency models)
    peeking, as emmeans averages over the factors of the model (Results, Figure 3 legend:
    "averaged over the effects of informant and action side")."""
    peeks = [0.0, 1.0] if "peekedpeeking" in names else [0.0]
    rows = [_row(names, species, action, U, s, k) for U in (0.0, 1.0) for s in (0.0, 1.0) for k in peeks]
    return np.mean(rows, axis=0)


def trend_vector(names, species):
    """Coefficient vector of the slope over action of one species (emtrends), averaged over
    informant and action side; the slope does not depend on the value of action."""
    return emm_vector(names, species, 1.0) - emm_vector(names, species, 0.0)


# ---------------------------------------------------------------- the script's stored lme4 fits

_LME4_PART = {"(Intercept)": "(Intercept)", "informant_role.Unreliable": "U", "species.pig": "pig",
              "species.human": "human", "action_num": "a", "action.side.Right": "side",
              "peeked.peeking": "peeking", "task_count": "task", "trial_count.task": "trial",
              "transfer_reliable_side.Right": "side"}


def lme4_theta(S, model):
    """The theta of a stored lme4 fit (an `RS4` from rdata.load_workspace), rearranged into this
    module's Structure `S`, so that mixed.py's deviance can be evaluated at lme4's estimate.

    lme4 orders its terms by grouping factor and, for a correlated term, holds the lower triangle
    of its factor column by column; the columns of a term are matched to `S` by name. A
    correlated factor is rebuilt from the covariance it implies (Cholesky, after the columns are
    put in the order of `S`), which leaves the model's covariance unchanged.
    """
    a = model.attributes
    cnms = a["cnms"]
    groups = list(cnms.attributes["names"].values)
    th = np.asarray(a["theta"].values, float)
    cov = {}            # (group, ours colname) -> variance, or (group, i, j) for correlated terms
    pos = 0
    for g, cols in zip(groups, cnms.values):
        names = [":".join(_LME4_PART[p] for p in c.split(":")) for c in cols.values]
        k = len(names)
        T = np.zeros((k, k))
        idx = [(i, j) for j in range(k) for i in range(j, k)]  # column-major lower triangle
        for (i, j), v in zip(idx, th[pos:pos + len(idx)]):
            T[i, j] = v
        pos += len(idx)
        C = T @ T.T
        for i in range(k):
            for j in range(k):
                cov[g, names[i], names[j]] = C[i, j]
    out = []
    for t in S.terms:
        g = t.name
        k = t.k
        C = np.array([[cov.get((g, a_, b_), 0.0) for b_ in t.colnames] for a_ in t.colnames])
        if t.correlated:
            w, V = np.linalg.eigh(C)
            C = (V * np.clip(w, 0, None)) @ V.T + 1e-14 * np.eye(k)
            T = np.linalg.cholesky(C)
            out.extend(T[np.tril_indices(k)])
        else:
            out.extend(np.sqrt(np.clip(np.diag(C), 0, None)))
    return np.array(out)


def lme4_glmm_coef(model):
    """The fixed effects of a stored glmer fit, by name, and their covariance as lme4's vcov gives
    it for a GLMM: twice the inverse of the Hessian of the deviance in (theta, beta) stored in
    optinfo$derivs (lme4's calc.vcov.hess), restricted to beta. Returns (names, beta, vcov)."""
    a = model.attributes
    X = a["pp"].attributes[".xData"].frame[".->X"]
    names = list(X.attributes["dimnames"].values[1].values)
    beta = np.asarray(a["beta"].values, float)
    info = dict(zip(a["optinfo"].attributes["names"].values, a["optinfo"].values))
    derivs = dict(zip(info["derivs"].attributes["names"].values, info["derivs"].values))
    k = len(a["theta"].values) + len(beta)
    H = np.asarray(derivs["Hessian"].values, float).reshape(k, k, order="F")
    V = np.linalg.inv(H)
    V = (V + V.T)[-len(beta):, -len(beta):]
    return names, beta, V


def lme4_devcomp(model):
    """The `devcomp$cmp` values of a stored lme4 fit (dev, REML, sigmaML, ...), as a dict."""
    cmp = model.attributes["devcomp"].values[0]
    return dict(zip(cmp.attributes["names"].values, np.asarray(cmp.values, float)))
