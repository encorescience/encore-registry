"""Behavioural measures of the balloon task (ds000001) and the NeuroSynth look-up of Schonberg et al. (2012).

Measures follow "Method B" in the opening comment of claims/schonberg-2012.yaml, which cites the paper (Behavioral
Analysis; Table 1 and its note). The dataset does not hold the balloon colour, so a cell is a participant and run with the
colours pooled, where the paper's cell is a participant, run and colour.
"""
import io
import re
import tarfile

import numpy as np
import pandas as pd
from scipy import stats

from bart import fetch

MAX_PUMPS = {"red": 8, "green": 12, "blue": 16}   # paper, Methods, Task
MAX_BALLOONS = 12                                 # of each colour in a run (paper, Methods; claims file, opening comment)


def cash(g):
    return g[g.end == "cash"]


def _mean(v):
    return float(np.mean(v)) if len(v) else np.nan


VARIABLES = {   # name -> function of the reward trials of one cell; the first reading of the criteria comes first
    "pumps per trial": lambda g: (g.n + (g.end == "explode")).mean(),
    "adjusted pumps": lambda g: cash(g).n.mean(),
    "trials": lambda g: float(len(g)),
    "cash-out trials": lambda g: float(len(cash(g))),
    "win per trial": lambda g: (.25 * (cash(g).n + 1)).mean() if len(cash(g)) else 0.0,
    "pump RT": lambda g: _mean([x for r in g.rts for x in r]),
    "adjusted pump RT": lambda g: _mean([x for r in cash(g).rts for x in r]),
    "cash-out RT": lambda g: cash(g).end_rt.mean(),
    "pumps, exploding press left out (B1b)": lambda g: g.n.mean(),
    "win, 0.25 x pumps (ii)": lambda g: (.25 * cash(g).n).mean() if len(cash(g)) else 0.0,
    "win, all trials, explosions zero (b)": lambda g: (.25 * (g.n + 1) * (g.end == "cash")).mean(),
}


def run_table(reward, name):
    """Participants x runs."""
    f = VARIABLES[name]
    return pd.DataFrame({s: {r: f(g) for r, g in q.groupby("run")} for s, q in reward.groupby("sub")}).T


def rm_anova(M):
    """One-way repeated measures ANOVA without sphericity correction: F, df1, df2, p."""
    M = np.asarray(M, float)
    n, k = M.shape
    e = M - M.mean(0) - M.mean(1, keepdims=True) + M.mean()
    a, b = k - 1, (n - 1) * (k - 1)
    F = (n * ((M.mean(0) - M.mean()) ** 2).sum() / a) / ((e ** 2).sum() / b)
    return F, a, b, stats.f.sf(F, a, b)


RT_CELLS = {"mean of all": np.mean, "without RT > 5 s": lambda v: v[v <= 5].mean(), "without RT > 3 s": lambda v: v[v <= 3].mean(),
            "without RT > 2 s": lambda v: v[v <= 2].mean(), "median": np.median, "mean of log RT": lambda v: np.log(v).mean()}


def slow_presses(reward, name):
    """The RUN test on an RT variable with the slowest presses left out of each participant's run average, or with an
    average that they move less. Checks of this attempt: the paper states no exclusion."""
    pick = {"pump RT": lambda g: [x for r in g.rts for x in r], "adjusted pump RT": lambda g: [x for r in cash(g).rts for x in r],
            "cash-out RT": lambda g: list(cash(g).end_rt)}[name]
    V = {k: np.array(pick(g), float) for k, g in reward.groupby(["sub", "run"])}
    rows, x = [], np.concatenate(list(V.values()))
    for label, f in RT_CELLS.items():
        M = pd.Series({k: f(v) for k, v in V.items()}).unstack()
        F, a, b, p = rm_anova(M)
        cut = float(label.split(">")[1].split()[0]) if ">" in label else np.inf
        rows.append({"variable": name, "run average": label, "presses left out": int((x > cut).sum()), "of": len(x),
                     "run 1": M[1].mean(), "run 2": M[2].mean(), "run 3": M[3].mean(), "F": F, "df": f"{a},{b}", "p": p})
    return pd.DataFrame(rows)


def random_colours(reward, rng):
    """A made-up colour for every reward trial that the task allows: no more presses than the colour's maximum and no
    more than 12 balloons of a colour in a run. Returns None where a run cannot be filled."""
    presses = (reward.n + (reward.end == "explode")).to_numpy()
    colour = np.empty(len(reward), object)
    for _, ix in reward.reset_index(drop=True).groupby(["sub", "run"]).groups.items():
        left = dict.fromkeys(MAX_PUMPS, MAX_BALLOONS)
        order = rng.permutation(np.asarray(ix))
        for i in order[np.argsort(-presses[order], kind="stable")]:        # the longest trials have the fewest choices
            c = [k for k in left if left[k] and presses[i] <= MAX_PUMPS[k]]
            if not c:
                return None
            w = np.array([left[k] for k in c], float)
            colour[i] = rng.choice(c, p=w / w.sum())
            left[colour[i]] -= 1
    return colour


def coloured_run_effect(reward, colour, name):
    """RUN main effect of the ANOVA with RUN and BALLOON: for this balanced design, the one-way ANOVA on each
    participant's run values averaged over the three colours. Participants with an empty cell are left out."""
    f = VARIABLES[name]
    cells = {}
    for (s, r, c), g in reward.assign(colour=colour).groupby(["sub", "run", "colour"]):
        cells[s, r, c] = f(g)
    A = np.array([[[cells.get((s, r, c), 0.0 if name in ("trials", "cash-out trials", "win per trial") else np.nan)
                    for c in MAX_PUMPS] for r in (1, 2, 3)] for s in sorted(reward["sub"].unique())])
    A = A[np.isfinite(A).all((1, 2))]
    return (*rm_anova(A.mean(2)), len(A))


# ---------------------------------------------------------------- NeuroSynth
NS_COMMIT = "e8f27c4a9a44dbfbc0750366166ad2ba34ac72d6"
NS = f"https://raw.githubusercontent.com/neurosynth/neurosynth-data/{NS_COMMIT}/archive/data_%s.tar.gz"
NS_RELEASES = ["0.2.May_2013", "0.3.April_2014", "0.4.September_2014", "0.5.February_2015", "0.6.July_2015", "0.7.July_2018"]
# Lancaster et al. (2007) MNI to Talairach matrix, as in neurosynth/base/transformations.py (t88_to_mni)
_LANCASTER = np.array([[.9254, .0024, -.0118, -1.0207], [-.0048, .9316, -.0871, -1.7667],
                       [.0152, .0883, .8924, 4.0926], [0, 0, 0, 1]])


def neurosynth(release):
    """Studies' peaks on the 2 mm grid (voxel indices), and the table of term frequencies, of one release."""
    t = tarfile.open(fileobj=io.BytesIO(fetch(NS % release)))
    raw = {n: t.extractfile(m).read() for m in t.getmembers() for n in ("database.txt", "features.txt")
           if m.isfile() and re.search(rf"(^|/){n}$", m.name)}
    use = {"x", "y", "z", "id", "space"}
    d = pd.read_csv(io.BytesIO(raw["database.txt"]), sep="\t", encoding="latin-1", low_memory=False,
                    usecols=lambda c: c.lower() in use)
    d.columns = [c.lower() for c in d.columns]
    terms = {"choice", "losses", "restingstate", "resting state", "resting"}
    F = pd.read_csv(io.BytesIO(raw["features.txt"]), sep="\t", encoding="latin-1",
                    usecols=lambda c: c in terms or c.lower() in ("doi", "pmid", "id"))
    F = F.set_index(F.columns[0])
    F.index = F.index.astype(str).str.lower()
    xyz = d[["x", "y", "z"]].apply(pd.to_numeric, errors="coerce").to_numpy(float)
    mni = xyz.copy()
    tal = d["space"].isin(["TAL", "T88"]).to_numpy()
    mni[tal] = (np.c_[xyz[tal], np.ones(tal.sum())] @ np.linalg.inv(_LANCASTER).T)[:, :3]
    peaks = pd.DataFrame({"id": d["id"].astype(str).str.lower()})
    for name, v in (("mni", mni), ("raw", xyz)):
        for i, (scale, off) in enumerate(((-.5, 45), (.5, 63), (.5, 36))):
            peaks[f"{name}{i}"] = np.round(v[:, i] * scale + off)
    return peaks, F[F.index.isin(peaks.id)]


def posterior(peaks, F, term, xyz, radius=6, transform=True, smooth=True, threshold=.001):
    """P(term | activation) at a coordinate with a prior of 0.5, as neurosynth/analysis/meta.py computes it
    (commit a3733d17 of github.com/neurosynth/neurosynth, May 2013): a study is active when it reports a peak within
    `radius` mm, has the term when its frequency is above 0.001, and one is added to each count."""
    v = np.array([-.5, .5, .5]) * xyz + [45, 63, 36]
    k = "mni" if transform else "raw"
    d = np.sqrt((((peaks[[f"{k}0", f"{k}1", f"{k}2"]].to_numpy() - v) * 2) ** 2).sum(1))
    active = F.index.isin(set(peaks.id[d <= radius]))
    has = F[term].to_numpy() > threshold
    a, n, b, m = (active & has).sum(), has.sum(), (active & ~has).sum(), (~has).sum()
    e = int(smooth)
    p, q = (a + e) / (n + 2 * e), (b + e) / (m + 2 * e)
    return dict(posterior=p / (p + q) if p + q else np.nan, active_with_term=int(a), with_term=int(n),
                active=int(active.sum()), studies=len(F))
