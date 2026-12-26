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
  notebook prints the fitted values, so that a fit at a bound shows, and repeats the LFO tests with
  other temperature ranges.
- Not the paper's, and only for variants that decide no outcome: `nuisance` adds covariates to M3, and
  `joint` shuffles the trials of a patient's six sites together, so that the null keeps the correlation
  between them (the paper shuffles "for each recording site").
"""

from __future__ import annotations

import hashlib
import io
import zlib
from concurrent.futures import ProcessPoolExecutor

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


def fit_q_learning(b: pd.DataFrame, temperature=(0.001, 20.0)) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Fit each patient; return the fits and the behaviour with q (chosen), q_other, pe and p_choice."""
    fits, parts = [], []
    for s, g in b.groupby("subject"):
        groups = [p for _, p in g.groupby(["session", "pair"])]
        chosen = np.array([p.correct.to_numpy() for p in groups])
        outcome = np.array([p.outcome.to_numpy(float) for p in groups])

        def nll(x):
            return -_run_model(x[0], np.exp(x[1]), chosen, outcome)[2].sum()

        bounds = [(0.0, 1.0), tuple(np.log(temperature))]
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
    reward None keeps the trials of both conditions, with the z-score "condition" taken within each.
    """
    r_, q_ = g.outcome.to_numpy(float).copy(), g[q].to_numpy(float).copy()
    if sign == "magnitude":
        flip = np.where(g.reward.to_numpy() == 1, 1.0, -1.0)
        r_, q_ = r_ * flip, q_ * flip
    if reward is None:
        mask = np.ones(len(g), bool)
        if scope == "condition":
            for c in (0, 1):
                m = g.reward.to_numpy() == c
                r_[m], q_[m] = zscore(r_[m]), zscore(q_[m])
        return mask, np.column_stack([np.ones(len(g)), zscore(r_), zscore(q_)])
    mask = g.reward.to_numpy() == reward
    if scope == "all":
        r_, q_ = zscore(r_)[mask], zscore(q_)[mask]
    else:
        r_, q_ = zscore(r_[mask]), zscore(q_[mask])
    return mask, np.column_stack([np.ones(mask.sum()), r_, q_])


def estimates(behaviour, lfo, reward, sign="magnitude", scope="all", term="Q", keep=None, rng=None, q="q",
              nuisance=None, joint=False):
    """Regression estimates per site: (48, times); with `rng`, (300, 48, times) for shuffled trials.

    keep: {subject: bool (trials, dipoles)}, the trials used per site (all when None).
    nuisance: {subject: (trials, covariates)}, added to the design; the shuffles are then of the LFO
    left after regression on the covariates.
    joint: one set of shuffles per patient, the same for its sites, instead of one per site.
    """
    col = {"R": 1, "Q": 2}[term]
    out = []
    for s, g in behaviour.groupby("subject"):
        mask, X = regressors(g, reward, sign, scope, q)
        Z = np.ones((mask.sum(), 1)) if nuisance is None else np.column_stack([np.ones(mask.sum()), nuisance[s][mask]])
        X = np.column_stack([X, Z[:, 1:]])
        shared = None
        for d in range(lfo[s].shape[1]):
            Y, D = lfo[s][mask, d], X
            if keep is not None:
                k = keep[s][mask, d]
                Y, D, C = Y[k], X[k], Z[k]
            else:
                C = Z
            P = np.linalg.pinv(D)[col]
            if rng is None:
                out.append(P @ Y)
            else:
                if nuisance is not None:
                    Y = Y - C @ (np.linalg.pinv(C) @ Y)
                if joint and shared is not None:
                    assert len(P) == shared.shape[1], "joint shuffles need the same trials at every site"
                    order = shared
                else:
                    order = shared = rng.permuted(np.tile(np.arange(len(P)), (N_SHUFFLES, 1)), axis=1)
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


def null_distribution(shuffled: np.ndarray, rng, statistic=t_one, df=None, n=N_COMBINATIONS, unit=None) -> np.ndarray:
    """Largest cluster of each of n random combinations of the sites' shuffles (300, sites, times).

    unit: index per site of the unit that draws a shuffle (the site when None, the patient for `joint`).
    """
    n_sites = shuffled.shape[1]
    crit = stats.t.ppf(1 - P_POINT / 2, n_sites - 1 if df is None else df)
    sites = np.arange(n_sites)
    unit = sites if unit is None else unit
    out = []
    for start in range(0, n, 2000):
        pick = rng.integers(0, len(shuffled), size=(min(2000, n - start), unit.max() + 1))[:, unit]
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
    """Estimates per site for kind "Qp" (punishment), "Qr" (reward), "Qp-Qr" or "pooled" (both
    conditions in one regression); with rng, shuffled."""
    parts = {"Qp": (0,), "Qr": (1,), "Qp-Qr": (0, 1), "pooled": (None,)}[kind]
    x = [estimates(behaviour, lfo, reward, rng=rng, **options) for reward in parts]
    return x[0] if len(x) == 1 else x[0] - x[1]


def cluster_test(behaviour, lfo, times, kind, seed, **options):
    """M4 for one effect: the estimates (sites, times), t per time point and the clusters with pc."""
    rng = np.random.default_rng(seed)
    observed = expectation_effect(behaviour, lfo, kind, **options)
    shuffled = expectation_effect(behaviour, lfo, kind, rng=rng, **options).astype(np.float32)
    t = t_one(observed)
    unit = np.repeat(np.arange(behaviour.subject.nunique()), 6) if options.get("joint") else None
    return observed, t, cluster_table(t, times, null_distribution(shuffled, rng, unit=unit), len(observed) - 1)


def cluster_tests(jobs: list[tuple[tuple, dict]], workers=4) -> list:
    """cluster_test for each (arguments, options), in parallel; every test has its own seed, so the order
    does not matter."""
    with ProcessPoolExecutor(workers) as pool:
        return [f.result() for f in [pool.submit(cluster_test, *a, **k) for a, k in jobs]]


def session_covariates(b: pd.DataFrame, sessions: bool = True) -> dict[int, np.ndarray]:
    """{subject: (trials, k)}: trial number within the session and, with `sessions`, the outcome of the
    trial before (0 at the start of a session) and one column per session."""
    out = {}
    for s, g in b.groupby("subject"):
        x = zscore(g.groupby("session").cumcount().to_numpy(float))[:, None]
        if sessions:
            previous = g.groupby("session").outcome.shift(1).fillna(0).to_numpy(float)
            dummies = pd.get_dummies(g.session, drop_first=True).to_numpy(float)
            x = np.column_stack([x, previous, dummies])
        out[int(s)] = x
    return out


def group_difference(first: np.ndarray):
    """Unpaired two-sided t (equal variances) between the sites in `first` and the others, df = n - 2."""
    def statistic(x, axis=0):
        x = np.moveaxis(x, axis, 0)
        a, b = x[first], x[~first]
        pooled = ((len(a) - 1) * a.var(0, ddof=1) + (len(b) - 1) * b.var(0, ddof=1)) / (len(x) - 2)
        return (a.mean(0) - b.mean(0)) / np.sqrt(pooled * (1 / len(a) + 1 / len(b)))
    return statistic


def paired_difference(first: np.ndarray, block: np.ndarray):
    """One-sample t across blocks of the mean of the sites in `first` minus the mean of the others."""
    C = np.array([np.where(first, 1 / (first & (block == b)).sum(), -1 / (~first & (block == b)).sum()) * (block == b)
                  for b in np.unique(block)])
    return lambda x, axis=0: t_one(np.tensordot(np.moveaxis(x, axis, -1), C.T, 1), -1)


def site_group_tests(behaviour, lfo, times, reward, groups, seed_list, **options) -> list[dict]:
    """Unpaired and paired cluster tests between groups of sites for the estimates of one condition.

    groups: {label: (first, block)}, bool and block (electrode or patient) per site. One row per test, with
    the smallest pc under each seed; NaN where no point has p < 0.05, so that there is no cluster to test.
    """
    observed, shuffles, rows = estimates(behaviour, lfo, reward, **options), {}, []
    for label, (first, block) in groups.items():
        for test, f, df in (("unpaired", group_difference(first), len(first) - 2),
                            ("paired", paired_difference(first, block), len(np.unique(block)) - 1)):
            t, pcs = f(observed), []
            if clusters(t, stats.t.ppf(1 - P_POINT / 2, df)):
                for seed in seed_list:
                    if seed not in shuffles:
                        shuffles[seed] = estimates(behaviour, lfo, reward, rng=np.random.default_rng(seed), **options).astype(np.float32)
                    null = null_distribution(shuffles[seed], np.random.default_rng(seed + 1), f, df)
                    pcs.append(cluster_table(t, times, null, df).pc.min())
            rows.append({"test": test, "groups": label, "smallest pc": pcs[0] if pcs else np.nan,
                         "lowest of 5 seeds": min(pcs, default=np.nan), "highest": max(pcs, default=np.nan)})
    return rows


def realign_to_choice(behaviour, lfo, times, start=-1.25):
    """Cue-locked LFO re-aligned to the choice (cue onset plus reaction time), from `start` to 0 s.

    Exploratory, not the paper's choice-locked power: only trials whose reaction time keeps the whole
    window inside the cue-locked epoch can be used, and the values keep their cue-locked z-score. Returns
    the LFO of all trials (0 where it cannot be used), {subject: usable (trials, dipoles)} and the times;
    keeping every trial in the table lets the regressors be z-scored over all of them.
    """
    step = np.median(np.diff(times))
    grid = np.arange(-int(round(-start / step)), 1) * step
    keep, out = {}, {}
    for s, g in behaviour.groupby("subject"):
        rts = g.rt.to_numpy()
        ok = (rts + grid[0] >= times[0]) & (rts <= times[-1])
        out[s] = np.zeros((len(g), lfo[s].shape[1], len(grid)))
        for i in np.flatnonzero(ok):
            out[s][i] = [np.interp(grid + rts[i], times, site) for site in lfo[s][i]]
        keep[s] = np.repeat(ok[:, None], lfo[s].shape[1], axis=1)
    return out, keep, grid
