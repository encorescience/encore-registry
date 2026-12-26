"""Loading and measures for the human thalamus reinforcement learning data of FIGSHARE:23659896.

Collomb-Clerc et al. (2023), Nature Communications, doi:10.1038/s41467-023-42380-6. Version 1 of the
dataset, doi:10.6084/m9.figshare.23659896.v1. Four CSV files are read into memory from the archive;
nothing is written to disk.

Where the parameters come from ("M" and "O" labels are those of the header of
claims/collomb-clerc-2023.yaml, which cites the Methods):

- Q-learning (M1): Q starts at 0, one learning rate and one choice temperature per patient, maximum
  likelihood, every session independent (its cue pairs have their own numbers in the file).
- Regression (M3): LFO = a + bR * R + bQ * Q per site and time point, per condition; Q is that of the
  chosen cue (O1). The sign (O2) and the scope of the z-score (O4) of the regressors are arguments.
- Group test (M4): t-test across sites per time point, points at p < 0.05 joined into clusters of
  contiguous time points, sum of t, null from 300 shuffles of trials per site and 60,000 random
  combinations across sites, largest cluster of each combination.
  The null takes the largest absolute sum, so that one null serves positive and negative clusters of a
  two-sided test. The paper says "maximal cluster-level statistics" only; this is a standard choice.
- Search ranges of the fit (learning rate 0 to 1, temperature 0.001 to 20) are a standard choice; the
  notebook prints the fitted values, so that a fit at a bound shows.
"""

from __future__ import annotations

import hashlib
import io
import zlib

import fsspec
import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import minimize

PAPER = "collomb-clerc-2023"
DATASET = "figshare:23659896/1"
FILES = {  # name: (file id, MD5 given by the archive's file list for version 1)
    "Behavior.csv": (41522592, "4b1ddd52a6fcee8757245b6045df7995"),
    "LFOs_CUE_locked.csv": (41522589, "06dfd1ad49ffb742601012902c468207"),
    "LFOs_CHOICE_locked.csv": (41522586, "7e3b4f92997d32f05a6657645c1388bb"),
    "LFOs_OUTCOME_locked.csv": (41522583, "d1f32697964dd45720ef16059b4bace1"),
}
N_SHUFFLES = 300          # Methods, Regression between electrophysiological signals ..., paragraph 2
N_COMBINATIONS = 60_000   # the same
P_POINT = 0.05            # the same


def seeds(claim: str) -> list[int]:
    """The claim's seed and the four further seeds of docs/protocol.md."""
    first = zlib.crc32(f"{PAPER}/{claim}".encode())
    return [first + k for k in (0, 1000, 2000, 3000, 4000)]


def read_csv(name: str) -> pd.DataFrame:
    """One file of version 1, as deposited (semicolons, decimal commas), checked against its MD5."""
    file_id, md5 = FILES[name]
    with fsspec.open(f"https://ndownloader.figshare.com/files/{file_id}", block_size=2**20) as f:
        raw = f.read()
    assert hashlib.md5(raw).hexdigest() == md5, name
    table = pd.read_csv(io.BytesIO(raw), sep=";", decimal=",", encoding="utf-8-sig")
    return table.rename(columns=str.strip)


def load_behaviour() -> pd.DataFrame:
    """One row per trial, in file order; `trial` counts from 1 within a patient."""
    b = read_csv("Behavior.csv")
    b.columns = ["subject", "session", "reward", "correct", "outcome", "rt", "pair"]
    b["trial"] = b.groupby("subject").cumcount() + 1
    return b


def load_lfo(name: str) -> tuple[dict[int, np.ndarray], np.ndarray]:
    """{subject: array (trials, dipoles, times)} and the times in seconds."""
    d = read_csv(name)
    d.columns = ["subject", "dipole", "trial", "time", "lfo"]
    times = np.sort(d.time.unique())
    out = {}
    for s, g in d.groupby("subject"):
        g = g.sort_values(["trial", "dipole", "time"])
        shape = (g.trial.nunique(), g.dipole.nunique(), len(times))
        assert len(g) == np.prod(shape)
        out[int(s)] = g.lfo.to_numpy().reshape(shape)
    return out, times


# ---- Q-learning (M1) -------------------------------------------------------------------------------

def _run_model(alpha: float, beta: float, chosen: np.ndarray, outcome: np.ndarray):
    """chosen, outcome: (cue pairs, presentations). Q of the chosen and other cue, and log p(choice)."""
    n, m = chosen.shape
    q, rows = np.zeros((n, 2)), np.arange(n)
    qc, qo = np.empty((n, m)), np.empty((n, m))
    for k in range(m):
        c = chosen[:, k]
        qc[:, k], qo[:, k] = q[rows, c], q[rows, 1 - c]
        q[rows, c] += alpha * (outcome[:, k] - qc[:, k])
    return qc, qo, -np.logaddexp(0.0, (qo - qc) / beta)


def fit_q_learning(b: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Fit each patient; return the fits and the behaviour with q (chosen), q_other, pe and p_choice."""
    fits, parts = [], []
    for s, g in b.groupby("subject"):
        groups = [p for _, p in g.groupby(["session", "pair"])]
        chosen = np.array([p.correct.to_numpy() for p in groups])
        outcome = np.array([p.outcome.to_numpy(float) for p in groups])

        def nll(x):
            return -_run_model(x[0], np.exp(x[1]), chosen, outcome)[2].sum()

        bounds = [(0.0, 1.0), (np.log(0.001), np.log(20.0))]
        best = min((minimize(nll, (a, np.log(t)), method="L-BFGS-B", bounds=bounds)
                    for a in (0.05, 0.2, 0.5, 0.8) for t in (0.1, 0.3, 1.0)), key=lambda r: r.fun)
        alpha, beta = best.x[0], float(np.exp(best.x[1]))
        qc, qo, logp = _run_model(alpha, beta, chosen, outcome)
        for i, p in enumerate(groups):
            parts.append(p.assign(q=qc[i], q_other=qo[i], pe=outcome[i] - qc[i], logp=logp[i]))
        fits.append({"subject": s, "trials": len(g), "alpha": alpha, "beta": beta, "loglik": -best.fun,
                     "aic_ql": 2 * 2 + 2 * best.fun, "aic_random": 2 * len(g) * np.log(2)})
    return pd.DataFrame(fits).set_index("subject"), pd.concat(parts).sort_values(["subject", "trial"])


# ---- Regression and group test (M3, M4) ------------------------------------------------------------

def zscore(x):
    return (x - x.mean()) / x.std()


def regressors(g: pd.DataFrame, reward: int, sign: str, scope: str, q: str = "q") -> tuple[np.ndarray, np.ndarray]:
    """Rows of the condition (mask) and the design [1, R, Q] for one patient.

    sign "magnitude" (O2 b): a loss is +1 and Qp the expected loss; "signed" (O2 a): as in the model.
    scope "all" (O4 a): z-scored over all of the patient's trials; "condition" (O4 b): over the
    condition's trials.
    """
    r_, q_ = g.outcome.to_numpy(float), g[q].to_numpy(float)
    if sign == "magnitude":
        flip = np.where(g.reward.to_numpy() == 1, 1.0, -1.0)
        r_, q_ = r_ * flip, q_ * flip
    mask = g.reward.to_numpy() == reward
    if scope == "all":
        r_, q_ = zscore(r_)[mask], zscore(q_)[mask]
    else:
        r_, q_ = zscore(r_[mask]), zscore(q_[mask])
    return mask, np.column_stack([np.ones(mask.sum()), r_, q_])


def estimates(behaviour, lfo, reward, sign="magnitude", scope="all", term="Q", keep=None, rng=None, q="q"):
    """Regression estimates per site: (48, times); with `rng`, (300, 48, times) for shuffled trials.

    keep: {subject: bool (trials, dipoles)}, the trials used per site (all when None).
    """
    col = {"R": 1, "Q": 2}[term]
    out = []
    for s, g in behaviour.groupby("subject"):
        mask, X = regressors(g, reward, sign, scope, q)
        for d in range(lfo[s].shape[1]):
            Y, D = lfo[s][mask, d], X
            if keep is not None:
                k = keep[s][mask, d]
                Y, D = Y[k], X[k]
            P = np.linalg.pinv(D)[col]
            if rng is None:
                out.append(P @ Y)
            else:
                order = rng.permuted(np.tile(np.arange(len(P)), (N_SHUFFLES, 1)), axis=1)
                out.append(P[order] @ Y)
    out = np.array(out)
    return out if rng is None else out.transpose(1, 0, 2)


def t_one(x, axis=0):
    n = x.shape[axis]
    return x.mean(axis) / (x.std(axis, ddof=1) / np.sqrt(n))


def clusters(t: np.ndarray, crit: float) -> list[tuple[int, int, float]]:
    """(first, last, sum of t) of each run of contiguous points beyond crit, by sign."""
    out = []
    for sgn in (1, -1):
        on = np.r_[False, sgn * t > crit, False]
        edges = np.flatnonzero(on[1:] != on[:-1])
        out += [(a, b - 1, float(t[a:b].sum())) for a, b in zip(edges[::2], edges[1::2])]
    return out


def max_cluster(t: np.ndarray, crit: float) -> np.ndarray:
    """Largest absolute cluster sum in each row of t (rows, times)."""
    best = np.zeros(len(t))
    for sgn in (1, -1):
        run = np.zeros(len(t))
        for j in range(t.shape[1]):
            v = sgn * t[:, j]
            run = np.where(v > crit, run + v, 0.0)
            best = np.maximum(best, run)
    return best


def null_distribution(shuffled: np.ndarray, rng, statistic=t_one, df=None, n=N_COMBINATIONS) -> np.ndarray:
    """Largest cluster of each of n random combinations of the sites' shuffles (300, sites, times)."""
    n_sites = shuffled.shape[1]
    crit = stats.t.ppf(1 - P_POINT / 2, n_sites - 1 if df is None else df)
    sites = np.arange(n_sites)
    out = []
    for start in range(0, n, 2000):
        pick = rng.integers(0, len(shuffled), size=(min(2000, n - start), n_sites))
        out.append(max_cluster(statistic(shuffled[pick, sites], axis=1), crit))
    return np.concatenate(out)


def cluster_table(t, times, null, df) -> pd.DataFrame:
    crit = stats.t.ppf(1 - P_POINT / 2, df)
    rows = [{"start_s": times[a], "end_s": times[b], "sum_t": s, "pc": float((null >= abs(s)).mean())}
            for a, b, s in clusters(t, crit)]
    return pd.DataFrame(rows, columns=["start_s", "end_s", "sum_t", "pc"])


def window(times, start, end):
    return (times >= start) & (times <= end)


def expectation_effect(behaviour, lfo, kind, rng=None, **options):
    """Estimates per site for kind "Qp" (punishment), "Qr" (reward) or "Qp-Qr"; with rng, shuffled."""
    parts = {"Qp": (0,), "Qr": (1,), "Qp-Qr": (0, 1)}[kind]
    x = [estimates(behaviour, lfo, reward, rng=rng, **options) for reward in parts]
    return x[0] if len(x) == 1 else x[0] - x[1]


def cluster_test(behaviour, lfo, times, kind, seed, **options):
    """M4 for one effect: the estimates (sites, times), t per time point and the clusters with pc."""
    rng = np.random.default_rng(seed)
    observed = expectation_effect(behaviour, lfo, kind, **options)
    shuffled = expectation_effect(behaviour, lfo, kind, rng=rng, **options).astype(np.float32)
    t = t_one(observed)
    return observed, t, cluster_table(t, times, null_distribution(shuffled, rng), len(observed) - 1)


def group_difference(first: np.ndarray):
    """Unpaired two-sided t (equal variances) between the sites in `first` and the others, df = n - 2."""
    def statistic(x, axis=0):
        x = np.moveaxis(x, axis, 0)
        a, b = x[first], x[~first]
        pooled = ((len(a) - 1) * a.var(0, ddof=1) + (len(b) - 1) * b.var(0, ddof=1)) / (len(x) - 2)
        return (a.mean(0) - b.mean(0)) / np.sqrt(pooled * (1 / len(a) + 1 / len(b)))
    return statistic


def realign_to_choice(behaviour, lfo, times, start=-1.25):
    """Cue-locked LFO re-aligned to the choice (cue onset plus reaction time), from `start` to 0 s.

    Exploratory, not the paper's choice-locked power: only trials whose reaction time keeps the whole
    window inside the cue-locked epoch are kept, and the values keep their cue-locked z-score.
    """
    step = np.median(np.diff(times))
    grid = np.arange(-int(round(-start / step)), 1) * step
    kept, out = [], {}
    for s, g in behaviour.groupby("subject"):
        ok = ((g.rt + grid[0] >= times[0]) & (g.rt <= times[-1])).to_numpy()
        out[s] = np.array([[np.interp(grid + rt, times, site) for site in trial]
                           for rt, trial in zip(g.rt.to_numpy()[ok], lfo[s][ok])])
        kept.append(g[ok])
    return pd.concat(kept), out, grid
