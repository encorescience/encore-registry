"""Loading and measures for Dryad dataset 3bk3j9kz0 (version 382162).

Chin, Whitmore, Perry, Paradiso & Maes (2025), "EEG Sonification improves sleep staging performance
in novice stagers", PLOS ONE, doi:10.1371/journal.pone.0329711.

The dataset holds `qdf.csv` (one row per participant and block, with the task load ratings, the final
questions and Cohen's kappa), `rdf.csv` (the stages given in the two test blocks), a README and the
authors' R scripts. Dryad needs a token to download, so the workflow stages the files of the pinned
version in `STAGED`, checked against the SHA-256 of Dryad's file list. They are read from there into
memory and never written.

Two things about `rdf.csv` matter to anyone who loads it. Every response is in the file three times,
once under each value of `condition`, so `condition` does not say how the epoch was shown; the column
`sound` does. `load_responses` keeps one row per response and labels it by `sound`. The notebook
shows both.

Where the parameters come from:

- Kappa: unweighted Cohen's kappa over W, N1, N2, N3 and REM (criterion of kappa-no-overall-effect,
  from Methods 2.4, paragraph 2). Stage codes 0, 1, 2, 3 and 5 are those of the task code named in
  the claims file and of the axis labels in the deposited `soundspindle.R`.
- Wilcoxon signed-rank test, two-sided: the readings W1 to W3 of the claims file's opening comment.
  W1 is the exact p over all sign assignments with zeros dropped, W2 the normal approximation with
  zeros dropped, W3 the normal approximation with Pratt's treatment of zeros. The claims file does not
  say whether W2 and W3 use a continuity correction, so both forms are given (`cc`). `R` is what
  `wilcox.test(x, y, paired = TRUE)` of the deposited `soundspindle.R` computes by R's documented
  defaults: W1 below 50 pairs without zeros or ties, and W2 with the continuity correction otherwise.
- Differences are rounded to 10 decimals before ranking, so that equal differences of fractions tie
  (a standard guard against floating-point noise).
- Outliers in time: trials more than two sigma from the average are left out (Methods 2.4, paragraph
  4). The trials that give the average and sigma are the readings i to iv of time-all-epochs-no-effect,
  with two stand-ins for reading i, which the dataset does not allow (see `POOLS`).
  Sigma is the sample standard deviation (n - 1), as R's `sd` in `soundspindle.R`.
- The deposited code settles two of these for correctly staged epochs (`soundspindle.R`, section
  "WILCOXON SIGNED RANK REACTION TIME"): average and sigma over all participants' correct trials
  (reading ii, after incorrect trials are removed), then each participant's mean time per block
  (reading b). The notebook prints the section, and those of the other tests, under "The deposited
  analysis code". The code has no test of the time over all epochs.
- The mixed model for the variant of fig5-no-stage-differences has the formula in `soundspindle.R`
  (section "CORRECT STAGE W/ STAGE INTERACTION", where it is commented out). The likelihood is
  integrated with Gauss-Hermite quadrature of 15 (participant) and 11 (experience group) nodes, a
  standard choice.
"""

from __future__ import annotations

import hashlib
import io
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import optimize, stats

DRYAD_ID = "3bk3j9kz0"
DRYAD_VERSION = "382162"
STAGED = Path("/tmp") / "dryad" / DRYAD_ID / DRYAD_VERSION  # where the workflow stages them (docs/archives/dryad.md)
SHA256 = {  # Dryad file list, https://datadryad.org/api/v2/versions/382162/files
    "qdf.csv": "c8f2f76af1f7019e39e652ae8fd5e730210e75c0e904a4324d560ab7ef3eb760",
    "rdf.csv": "ca9badc170b1054ba848dd446e96485a8da899d79046c9cb9609c0624cc6feb4",
    "README.md": "55533f8403d8ba949f62ce020246d64eed22cf738a92bfed01c37471af853fbd",
    "data_cleaning.R": "9e1979dc756771f11e23b49e649cc6d110346ee0571be2ccfdbc6c15668336e8",
    "soundspindle.R": "5fcac7dd7db4720e72669bc1c609f6ae94e53dc076e08a23de1129d32cde5c38",
}

STAGES = {0: "Wake", 1: "N1", 2: "N2", 3: "N3", 5: "REM"}
GROUPS = ["1-10", "11-20", "21-40", "41-80", "More than 80"]
TLX = {  # column: name in Figure 4 (labels of the axis in soundspindle.R)
    "TLX_mental": "Mental Demand", "TLX_physical": "Physical Demand", "TLX_pace": "Temporal Demand",
    "TLX_success": "Performance", "TLX_effort": "Effort", "TLX_annoyed": "Frustration",
}


# ---------------------------------------------------------------- reading


def read_bytes(name: str) -> bytes:
    return (STAGED / name).read_bytes()


def check_staged() -> dict[str, str]:
    """SHA-256 of each file read; raises if one differs from Dryad's file list."""
    found = {}
    for name, expected in SHA256.items():
        digest = hashlib.sha256(read_bytes(name)).hexdigest()
        if digest != expected:
            raise ValueError(f"{name}: SHA-256 {digest} is not Dryad's {expected}")
        found[name] = digest
    return found


def load_blocks() -> pd.DataFrame:
    """qdf.csv as deposited: 3 rows per participant, block 0 being the practice block."""
    return pd.read_csv(io.BytesIO(read_bytes("qdf.csv")))


def load_rows() -> pd.DataFrame:
    """rdf.csv as deposited, with every response three times."""
    return pd.read_csv(io.BytesIO(read_bytes("rdf.csv")))


def load_responses() -> pd.DataFrame:
    """One row per response of the two test blocks: 40 participants x 60 epochs."""
    rows = load_rows()
    keep = ["pid", "question", "sound", "userStage", "correctStage", "timeSpent", "totalClicks", "isCorrect",
            "soundOrder", "num_staged"]
    out = rows[keep].drop_duplicates().reset_index(drop=True)
    if out.duplicated(["pid", "question"]).any():
        raise ValueError("a participant has two different responses to one epoch")
    out["block"] = np.where(out.question <= 30, 1, 2)
    return out


# ---------------------------------------------------------------- measures


def kappa(given, correct) -> float:
    given, correct = np.asarray(given), np.asarray(correct)
    observed = np.mean(given == correct)
    chance = sum(np.mean(given == s) * np.mean(correct == s) for s in STAGES)
    return (observed - chance) / (1 - chance)


def by_condition(series: pd.Series) -> pd.DataFrame:
    """A series indexed by (pid, sound) as a table with columns `no_sound` and `sound`."""
    return series.unstack("sound").rename(columns={0: "no_sound", 1: "sound"})


def kappa_table(responses: pd.DataFrame) -> pd.DataFrame:
    cols = ["userStage", "correctStage"]
    return by_condition(responses.groupby(["pid", "sound"])[cols].apply(lambda d: kappa(d.userStage, d.correctStage)))


def wilcoxon(diff) -> dict:
    """Two-sided signed-rank test of paired differences under the readings W1 to W3."""
    x = np.round(np.asarray(diff, float), 10)
    nonzero = x[x != 0]
    ranks = stats.rankdata(np.abs(nonzero))
    w_plus = ranks[nonzero > 0].sum()
    # exact distribution of twice the rank sum, over all sign assignments
    dist = np.array([1.0])
    for step in np.round(2 * ranks).astype(int):
        new = np.zeros(len(dist) + step)
        new[: len(dist)] += dist / 2
        new[step:] += dist / 2
        dist = new
    k = int(round(2 * w_plus))
    w1 = min(1.0, 2 * min(dist[: k + 1].sum(), dist[k:].sum()))

    def approx(zeros, correction):
        return stats.wilcoxon(x, zero_method=zeros, correction=correction, method="asymptotic").pvalue

    ties = len(np.unique(np.abs(nonzero))) < len(nonzero)
    w2cc = approx("wilcox", True)
    return {"n": len(x), "zeros": len(x) - len(nonzero), "up": int((x > 0).sum()), "down": int((x < 0).sum()),
            "median_diff": np.median(x), "mean_diff": x.mean(), "W+": w_plus, "W1": w1,
            "W2": approx("wilcox", False), "W2cc": w2cc, "W3": approx("pratt", False),
            "W3cc": approx("pratt", True),
            "R": w1 if len(x) < 50 and not ties and len(nonzero) == len(x) else w2cc}


P_COLUMNS = ["W1", "W2", "W2cc", "W3", "W3cc"]


# ---------------------------------------------------------------- staging time


# Reading i pools the responses to one epoch. The dataset has no epoch identifier (`question` is the
# position in a participant's own random order), so it cannot be run as written. The two stand-ins are this
# attempt's own, and "i-stage" is the closer one: "i-position" pools unrelated epochs. "i-stage" pools the
# responses to epochs of the same test block and correct stage, "i-position" those with the same `question`.
POOLS = {"i-stage": ["block", "correctStage"], "i-position": ["question"], "ii": [], "iii": ["pid"], "iv": ["pid", "sound"]}


def drop_outliers(trials: pd.DataFrame, pool: str, sigmas: float = 2.0) -> pd.DataFrame:
    """Leave out trials more than `sigmas` SD from the average of their pool (see POOLS)."""
    if POOLS[pool]:
        grouped = trials.groupby(POOLS[pool]).timeSpent
        mean, sd = grouped.transform("mean"), grouped.transform("std")
    else:
        mean, sd = trials.timeSpent.mean(), trials.timeSpent.std()
    return trials[(trials.timeSpent - mean).abs() <= sigmas * sd]


def block_times(responses: pd.DataFrame, value: str, pool: str | None, correct_only: bool = False,
                order: str = "after", sigmas: float = 2.0) -> tuple[pd.DataFrame, int]:
    """Each participant's time per condition, and the number of trials kept.

    `value` is "median", "mean" or "sum"; `order` says whether outliers are found after or before
    incorrect trials are removed; `pool=None` leaves no trial out as an outlier.
    """
    trials = responses
    if correct_only and order == "after":
        trials = trials[trials.isCorrect == 1]
    if pool is not None:
        trials = drop_outliers(trials, pool, sigmas)
    if correct_only and order == "before":
        trials = trials[trials.isCorrect == 1]
    return by_condition(trials.groupby(["pid", "sound"]).timeSpent.agg(value)), len(trials)


# ---------------------------------------------------------------- mixed model


def logistic_mixed(fixed: np.ndarray, y: np.ndarray, pid: np.ndarray, group: np.ndarray):
    """Maximum likelihood of a logistic model with random intercepts for participant and group."""
    x, wx = np.polynomial.hermite_e.hermegauss(15)
    z, wz = np.polynomial.hermite_e.hermegauss(11)
    wx, wz = wx / wx.sum(), wz / wz.sum()
    person = pd.factorize(pid)[0]
    person_group = pd.Series(pd.factorize(group)[0]).groupby(person).first().to_numpy()
    sign = (2 * y - 1)[:, None, None]
    k = fixed.shape[1]

    def nll(theta):
        eta = (fixed @ theta[:k])[:, None, None] + np.exp(theta[k]) * x[None, :, None] + np.exp(theta[k + 1]) * z
        log_lik = -np.logaddexp(0, -sign * eta)
        per_person = np.zeros((person.max() + 1,) + log_lik.shape[1:])
        np.add.at(per_person, person, log_lik)
        top = per_person.max(axis=1, keepdims=True)
        person_ll = np.log((np.exp(per_person - top) * wx[None, :, None]).sum(axis=1)) + top[:, 0]
        per_group = np.zeros((person_group.max() + 1, len(z)))
        np.add.at(per_group, person_group, person_ll)
        top = per_group.max(axis=1, keepdims=True)
        return -(np.log((np.exp(per_group - top) * wz).sum(axis=1)) + top[:, 0]).sum()

    start = np.r_[np.zeros(k), np.log(0.5), np.log(0.3)]
    return optimize.minimize(nll, start, method="BFGS", options={"gtol": 1e-3})
