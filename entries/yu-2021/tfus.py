"""Loading and measures for the sorted spikes of FIGSHARE:14150336, version 2.

Yu, Niu, Krook-Magnuson & He (2021), Nature Communications 12, 2519,
doi:10.1038/s41467-021-22743-7.

The deposit is one zip file. It holds one MATLAB file per condition (tFUS, SSHK_100, SSHK_43), animal
(1 to 10) and pulse repetition frequency (PRF), each a list of sorted units with the initial phase
(IP) and afterhyperpolarization (AHP) durations in seconds, a class label (RSU or FSU), and the spike
times of every trial from -67 to 67 ms around ultrasound onset. The zip is read into memory.

Where the parameters come from:

- WINDOW, 67 ms before and after onset, and the normalized rate, the mean rate after onset divided by
  the mean rate before it, each over all trials: Determine_Normalized_Spike_Rate.m in the deposit, which
  the paper's Code availability names, and steps 1 to 3 of its closing comment. The claims file (M2)
  makes that code the main reading.
- `code_as_written` repeats what that script computes. It fills np_rate and SD_rate trial by trial and
  never clears them, so a unit with fewer trials than an earlier one keeps the earlier unit's last
  trials in its averages. Files are taken in name order, the order of the deposited tFUS.csv.
- The other windows and formulas (50 ms, ratio per trial) are the readings M2 of the claims file names.
- BIN, 50 ms: Figure 3 legend. PSTH intervals are 95% intervals of the mean (same legend), here
  1.96 standard errors, a standard choice.
- k-means: two clusters on IP and AHP, squared Euclidean distance, unscaled (MATLAB's default) or
  z-scored (claims file, M4). The cluster with the larger IP plus AHP is RSU (Figure 4a legend, "longer
  IP and/or AHP durations"). 25 starts, at least the 20 of M4.
- Kruskal-Wallis, one-tailed two-sample Wilcoxon and ANOVA: claims file, M6 and M7. The Wilcoxon test
  is exact when both groups have fewer than 50 values and no ties, and otherwise the normal
  approximation with continuity correction, which is what R's wilcox.test does.
- Time scales (`time_scales`, `restore`): measured on the deposited times, not taken from the paper, which
  says nothing of them. The ratio of the scales before and after onset is measured. Their absolute size
  assumes that unscaled times are multiples of 0.1 sample, the largest step found in the deposit (assumption,
  used only for variants).
"""

from __future__ import annotations

import hashlib
import io
import itertools
import re
import zipfile

import fsspec
import numpy as np
import pandas as pd
from scipy import sparse, stats
from scipy.io import loadmat
from sklearn.cluster import KMeans

FILE_URL = "https://ndownloader.figshare.com/files/26670974"
VERSION_URL = "https://api.figshare.com/v2/articles/14150336/versions/2"
PRFS = (30, 300, 1500, 3000, 4500)
CONDITIONS = ("tFUS", "SSHK_100", "SSHK_43")
WINDOW = 0.067
BIN = 0.050


def open_archive():
    """The deposited zip, in memory, with the MD5 of the bytes read."""
    with fsspec.open(FILE_URL, block_size=2**20) as f:
        raw = f.read()
    return zipfile.ZipFile(io.BytesIO(raw)), hashlib.md5(raw).hexdigest()


def load_units(archive):
    """One row per unit and recording, in the order of the file names."""
    rows = []
    for name in sorted(n for n in archive.namelist() if n.endswith(".mat")):
        animal, prf = map(int, re.search(r"Animal(\d+)_PRF(\d+)\.", name).groups())
        content = loadmat(io.BytesIO(archive.read(name)))
        (key,) = [k for k in content if not k.startswith("__")]
        for number, u in enumerate(content[key].ravel()):
            trials = [np.asarray(t, float).ravel() for t in u["Spike_TimeStamp"].ravel()]
            rows.append({
                "file": name.split("/")[1][:-4], "cond": name.split("/")[0], "animal": animal, "prf": prf,
                "unit": number, "type": str(u["Neuron_Type"].ravel()[0]),
                "ip": float(u["IP"].ravel()[0]), "ahp": float(u["AHP"].ravel()[0]),
                "fs": float(u["Fs"].ravel()[0]), "n_trials": len(trials), "trials": trials,
                "pre": np.array([(t < 0).sum() for t in trials]),
                "post": np.array([(t > 0).sum() for t in trials])})
    units = pd.DataFrame(rows)
    units["rate_pre"] = [r.pre.mean() / WINDOW for r in units.itertuples()]
    units["rate_post"] = [r.post.mean() / WINDOW for r in units.itertuples()]
    units["norm"] = units.rate_post / units.rate_pre.where(units.rate_pre > 0)
    units["norm_as_written"] = np.nan
    for cond in CONDITIONS:
        pick = units.cond == cond
        units.loc[pick, "norm_as_written"] = code_as_written(units[pick])
    for window in (0.050, WINDOW):
        ms = round(window * 1000)
        pre = [np.array([(t >= -window)[t < 0].sum() for t in ts]) / window for ts in units.trials]
        post = units.post / WINDOW
        units[f"f1_{ms}"] = [b.mean() / a.mean() if a.mean() else np.nan for a, b in zip(pre, post)]
        units[f"f2_{ms}"] = [(b[a > 0] / a[a > 0]).mean() if (a > 0).any() else np.nan for a, b in zip(pre, post)]
        units[f"kept_{ms}"] = [(a > 0).mean() for a in pre]
    return units


def code_as_written(units):
    """The deposited script's value for each unit, leftover trials included."""
    pre, post, out = np.zeros(0), np.zeros(0), []
    for r in units.itertuples():
        grow = r.n_trials - len(pre)
        if grow > 0:
            pre, post = np.append(pre, np.zeros(grow)), np.append(post, np.zeros(grow))
        pre[:r.n_trials], post[:r.n_trials] = r.pre, r.post
        out.append(post.mean() / pre.mean())
    return np.array(out)


def kmeans_types(units, scaled, seed):
    """RSU or FSU for each unit, from two-cluster k-means on IP and AHP (ms)."""
    x = units[["ip", "ahp"]].to_numpy() * 1000
    if scaled:
        x = (x - x.mean(0)) / x.std(0)
    fit = KMeans(2, n_init=25, random_state=seed % 2**32).fit(x)
    long = fit.cluster_centers_.sum(1).argmax()
    return np.where(fit.labels_ == long, "RSU", "FSU")


def kruskal_prf(values, prf):
    values, prf = np.asarray(values, float), np.asarray(prf)
    groups = [values[(prf == p) & np.isfinite(values)] for p in PRFS]
    return stats.kruskal(*groups)


def wilcoxon_two_sample(low, high, alternative="greater"):
    """p that `high` exceeds `low` (or is `less`), as R's wilcox.test computes it."""
    low, high = (np.asarray(v)[np.isfinite(v)] for v in (low, high))
    ties = len(np.unique(np.r_[low, high])) < len(low) + len(high)
    exact = len(low) < 50 and len(high) < 50 and not ties
    return stats.mannwhitneyu(high, low, alternative=alternative, method="exact" if exact else "asymptotic").pvalue


def posthoc(values, prf):
    """One-tailed tests (higher rate at the higher PRF) over the ten pairs of PRFs."""
    values, prf = np.asarray(values, float), np.asarray(prf)
    return {(a, b): wilcoxon_two_sample(values[prf == a], values[prf == b]) for a, b in itertools.combinations(PRFS, 2)}


def interaction(values, types, prf):
    """F and p of the cell type by PRF interaction, two-way ANOVA on cells of any size."""
    values, types, prf = np.asarray(values, float), np.asarray(types), np.asarray(prf)
    ok = np.isfinite(values)
    values, types, prf = values[ok], types[ok], prf[ok]
    t = (types == "RSU").astype(float)[:, None]
    p = np.column_stack([(prf == q).astype(float) for q in PRFS[1:]])
    base = np.column_stack([np.ones(len(values)), t, p])
    full = np.column_stack([base, t * p])

    def rss(x):
        return ((values - x @ np.linalg.lstsq(x, values, rcond=None)[0]) ** 2).sum()
    df = len(values) - full.shape[1]
    f = ((rss(base) - rss(full)) / 4) / (rss(full) / df)
    return f, stats.f.sf(f, 4, df)


def mean_ci(x):
    x = np.asarray(x, float)
    return x.mean(), 1.96 * x.std(ddof=1) / np.sqrt(len(x))


def bin_counts(trials, low, high):
    return np.array([((t >= low) & (t < high)).sum() for t in trials])


def shared_spikes(units, shift=0):
    """Every pair of units of the same animal, with the fraction of the smaller unit's spikes that the other
    has in the same trial at the same time (to 0.01 microseconds). `shift` moves one side by that many
    trials, which gives the fraction expected from unrelated trains."""
    span = 2 * 10**7
    out = []
    for _, g in units.groupby("animal"):
        codes = []
        for ts in g.trials:
            t = np.concatenate(ts)
            k = np.repeat(np.arange(len(ts)), [len(x) for x in ts])
            codes.append(np.unique(np.round((t + WINDOW) * 1e8).astype(np.int64) + k * span))
        row = np.repeat(np.arange(len(codes)), [len(c) for c in codes])
        n = np.array([len(c) for c in codes])
        flat = np.concatenate(codes)
        values = np.unique(np.r_[flat, flat + shift * span])

        def matrix(x):
            return sparse.csr_matrix((np.ones(len(x)), (row, np.searchsorted(values, x))), shape=(len(codes), len(values)))
        common = (matrix(flat) @ matrix(flat + shift * span).T).toarray()
        i, j = np.triu_indices(len(codes), 1)
        out.append(pd.DataFrame({"a": g.index[i], "b": g.index[j], "shared": common[i, j] / np.minimum(n[i], n[j])}))
    return pd.concat(out, ignore_index=True)


def compare_trains(a, b):
    """For two units: whether all spikes before onset are identical, and the ratios of b's times after onset
    to a's, matched in order within each trial, with the number of trials where b has more spikes than a."""
    same, ratios, more = True, [], 0
    for x, y in zip(a.trials, b.trials):
        same &= np.array_equal(x[x < 0], y[y < 0])
        x, y = x[x > 0], y[y > 0]
        more += len(y) > len(x)
        n = min(len(x), len(y))
        ratios.append(y[:n] / x[:n])
    return same, np.concatenate(ratios), more


STEPS = {"1/15": 1 / 15, "2/27": 2 / 27, "1/12": 1 / 12, "1/10": 1 / 10}  # samples


def time_step(times, fs):
    """The largest of STEPS of which the times are all multiples, or None. The score |mean exp(2 pi i t / step)|
    is 1 for multiples of the step and near 0 for times that are not."""
    x = np.asarray(times)[:1000] * fs
    fits = [k for k, step in STEPS.items() if abs(np.exp(2j * np.pi * x / step).mean()) > 0.95]
    return max(fits, key=STEPS.get) if fits else None


def largest_step(times, fs, smallest=1 / 16, biggest=4.0):
    """The largest step of any size between the two limits, in samples, of which the first 1000 times are all multiples
    (the same score as time_step, over 0.95), or nan. A search by Fourier transform, so that the steps of STEPS are
    not taken for granted."""
    n = 2**21
    x = np.asarray(times)[:1000] * fs
    x = np.round((x - x.min()) * 256).astype(int)
    score = np.abs(np.fft.rfft(np.bincount(x, minlength=n).astype(np.float32))) / len(x)
    f = np.arange(len(score)) * 256 / n
    hit = np.flatnonzero((score > 0.95) & (f >= 1 / biggest) & (f <= 1 / smallest))
    if not len(hit):
        return np.nan
    near = np.arange(hit[0], hit[0] + 30)  # the first peak
    return 1 / f[near[score[near].argmax()]]


def time_scales(units):
    """The time step before and after onset of every unit, in samples."""
    out = []
    for r in units.itertuples():
        t = np.concatenate(r.trials)
        out.append((time_step(t[t < 0], r.fs), time_step(t[t > 0], r.fs)))
    return pd.DataFrame(out, index=units.index, columns=["step_pre", "step_post"])


def restore(units):
    """Adds the trials with both sides of onset put back on a 0.1 sample step, the factors, the duration before
    onset this gives, and normalized rates on restored time: `r_all` uses the same spikes as the deposited
    code with restored durations, `r_67` the first 67 ms after onset against all the time before it, `r_67_67`
    the first 67 ms after onset against the last 67 ms before it."""
    a = 0.1 / units.step_pre.map(STEPS)
    b = 0.1 / units.step_post.map(STEPS)
    units["up_pre"], units["up_post"] = a, b
    units["restored"] = [[np.where(t < 0, t * x, t * y) for t in ts] for ts, x, y in zip(units.trials, a, b)]
    units["span_pre"] = a * 0.2 / 3  # the deposited times before onset end at -66.67 ms
    units["restored_pre"] = [p.mean() / w for p, w in zip(units.pre, units.span_pre)]
    first = np.array([bin_counts(ts, 0, WINDOW).mean() / WINDOW for ts in units.restored])
    last = np.array([bin_counts(ts, -WINDOW, 0).mean() / WINDOW for ts in units.restored])
    units["r_all"] = units.norm * a / b
    units["r_67"] = first / units.restored_pre
    units["r_67_67"] = first / np.where(last > 0, last, np.nan)
    return units


def shared_across_animals(units):
    """The largest fraction of one unit's spikes before onset found at the same time in the same trial of a unit
    of another animal, and the number of pairs of units compared."""
    span, codes = 2 * 10**7, []
    for ts in units.trials:
        t, k = np.concatenate(ts), np.repeat(np.arange(len(ts)), [len(x) for x in ts])
        codes.append(np.unique(np.round((t[t < 0] + WINDOW) * 1e8).astype(np.int64) + k[t < 0] * span))
    n = np.array([len(c) for c in codes])
    values, column = np.unique(np.concatenate(codes), return_inverse=True)
    m = sparse.csr_matrix((np.ones(len(column), np.float32), (np.repeat(np.arange(len(n)), n), column)), shape=(len(n), len(values)))
    i, j = np.triu_indices(len(n), 1)
    other = units.animal.to_numpy()[i] != units.animal.to_numpy()[j]
    i, j = i[other], j[other]
    return ((m @ m.T).toarray()[i, j] / np.minimum(n[i], n[j])).max(), len(i)
