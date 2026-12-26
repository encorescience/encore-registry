"""Loading and measures for FIGSHARE:26363740, the deposit of Laquitaine et al. (2024).

Everything is read into memory from version 1 of the item; nothing is written to disk.

Where the parameters come from:
- bands (theta 5-10 Hz, beta 15-30 Hz, high-gamma 60-200 Hz) and the window of the selection of theta contact
  pairs: Methods, "Intracranial EEG analyses" and "Selection of task-responsive contact-pairs"; claims file, M2, M4;
- cluster test: points pass at two-sided 0.05, the cluster statistic is the sum of the point statistic over
  contiguous points, and p is the share of null data sets whose largest cluster is at least as large (claims
  file, M3). The paper shuffles trial labels within contact-pairs. The deposit has no single trials, so the null
  here flips the sign of whole contact-pairs. This is a deviation, recorded on each claim;
- group statistic: both readings of M3, a one-sample t across contact-pairs ("t") and the mean T ("mean").
  For the mean, a point passes when |mean T| * sqrt(n) > 1.96, since under shuffled labels a contact's T is close
  to a standard normal;
  This holds for one point of a map. A band average of T-values has a null SD below 1, so for the band the threshold
  is too strict and the test conservative; `label_null` measures the threshold instead. M3 (ii) asks for the T of
  band-averaged power, which needs single trials, so T-values are averaged over the band in its place;
- simulated label-shuffle null (`label_null`), a check on the sign flips and not the paper's test: under shuffled
  labels a contact's T has mean 0 and SD 1 at each point, and is smooth in time and frequency. Each surrogate keeps a
  contact's own smoothness by randomizing the phases of its T map over time, the same phases at every frequency, with
  a random sign for its mean and each frequency scaled to a root mean square of 1. Contact-pairs get independent
  phases, as labels shuffled within each contact-pair (Methods) give, or one set per patient (`shared`), the extreme
  of correlated contact-pairs. That labels are shuffled independently is an assumption, as is the Gaussian shape;
- time step of the STN maps: thinned from 5 to 20 ms, the step of the paper's spectral analysis (Methods);
- 5000 sign flips for band time courses, 2000 for maps, all 2^n for n of 14 or less: a standard choice.
"""
import io
import json
import re
import zlib
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
from numba import njit
from scipy import ndimage, stats

ARTICLE, VERSION = "26363740", "1"
API = f"https://api.figshare.com/v2/articles/{ARTICLE}/versions/{VERSION}"
KEY = "laquitaine-2024-optimal"
BANDS = {"theta": (5, 10), "beta": (15, 30), "gamma": (60, 200)}
OFFSETS = (0, 1000, 2000, 3000, 4000)


def seed(claim, offset=0):
    return zlib.crc32(f"{KEY}/{claim}".encode()) + offset


def file_list():
    with fsspec.open(API) as f:
        meta = pd.read_json(io.BytesIO(f.read()), typ="series")
    return pd.DataFrame(meta["files"])[["id", "name", "size", "computed_md5"]]


def description():
    """The item's description on the archive, as text."""
    with fsspec.open(API) as f:
        return re.sub("<[^>]+>", " ", json.load(f)["description"]).strip()


def load_all():
    """Every file of the version, by name without .csv."""
    files = file_list()

    def one(row):
        with fsspec.open(f"https://ndownloader.figshare.com/files/{row.id}", block_size=2**20) as f:
            raw = f.read()
        tab = "\t" in raw[:200].decode("utf8", "replace")
        return row.name_, pd.read_csv(io.BytesIO(raw), sep="\t" if tab else ",")

    rows = files.rename(columns={"name": "name_"}).itertuples(index=False)
    with ThreadPoolExecutor(4) as pool:
        return files, {k.removesuffix(".csv"): v for k, v in pool.map(one, rows)}


def trials(table, first_subject=0):
    """Trials with subj, hit, switch, and the number of non-switch trials in a row before each trial.

    The count follows the order of the rows. It runs across excluded trials and session boundaries, which the behavior
    files do not mark (an assumption; the notebook shows a variant without the runs where a gap can be seen)."""
    d = table.rename(columns=str.strip).copy()
    d["subj"] = d.subj_idx.astype(int) + first_subject
    d["hit"] = d.accuracy.astype(int)
    d["switch"] = (d.type == "sw").astype(int)
    d["previous"] = 0
    for _, g in d.groupby("subj"):
        run, out = 0, []
        for s in g.switch:
            out.append(run)
            run = 0 if s else run + 1
        d.loc[g.index, "previous"] = out
    return d.reset_index(drop=True)


def tf_map(table, step=0.02):
    """T-values as contact-pair by frequency by time, thinned to about 20 ms and cut at 200 Hz."""
    p = table.pivot(index=["subj_idx", "chan_idx"], columns=["freq", "time"], values="tval")
    f, t = p.columns.levels[0].values, p.columns.levels[1].values
    x = p.values.reshape(len(p), len(f), len(t))
    k = max(1, round(step / (t[1] - t[0])))
    return dict(x=x[:, f <= 200][:, :, ::k], f=f[f <= 200], t=t[::k], contacts=list(p.index))


def band(m, name):
    lo, hi = BANDS[name]
    return m["x"][:, (m["f"] >= lo) & (m["f"] <= hi)].mean(1)


def courses(table):
    """Time courses of the selected contact-pairs: time, and condition -> contact-pair by time.

    The deposit's third condition is headed `nswe`; the notebook shows that it holds incorrect switch trials, so it
    is called swe here."""
    out = {}
    for new, old in (("swh", "swh"), ("nswh", "nswh"), ("swe", "nswe")):
        cols = sorted((c for c in table if f"_{old}_" in c), key=lambda c: int(c.split("_")[-1]))
        out[new] = table[cols].values.T
    return table.time.values, out


def _flips(n, count, rng):
    if n <= 14:
        return 1.0 - 2.0 * ((np.arange(2**n)[:, None] >> np.arange(n)) & 1)
    f = rng.choice([-1.0, 1.0], size=(count, n))
    f[0] = 1
    return f


def _point(flips, X, kind):
    n = len(X)
    m = flips @ X / n
    if kind == "mean":
        return m, 1.96 / np.sqrt(n)
    sd2 = np.maximum((X**2).mean(0) - m**2, 1e-12) / (n - 1)
    return m / np.sqrt(sd2), stats.t.ppf(0.975, n - 1)


@njit
def _largest_1d(S, crit):
    out = np.zeros(len(S))
    for i in range(len(S)):
        run, sign = 0.0, 0
        for v in S[i]:
            s = 1 if v > crit else (-1 if v < -crit else 0)
            run = run + v if (s == sign and s != 0) else (v if s != 0 else 0.0)
            sign = s
            out[i] = max(out[i], abs(run))
    return out


def clusters_1d(X, t, rng_seed, kind="t", count=5000):
    """Clusters in time of contact-pair by time data. sign, start, end, sum and corrected p."""
    F = _flips(len(X), count, np.random.default_rng(rng_seed))
    S, crit = _point(F, X, kind)
    null = _largest_1d(S, crit)
    out = []
    for sign in (1, -1):
        lab, k = ndimage.label(sign * S[0] > crit)
        for c in range(1, k + 1):
            w = np.where(lab == c)[0]
            total = S[0][w].sum()
            out.append(dict(sign=sign, start=t[w[0]], end=t[w[-1]], sum=total,
                            p=(null >= abs(total) - 1e-9).mean()))
    return pd.DataFrame(out, columns=["sign", "start", "end", "sum", "p"]).sort_values("p").reset_index(drop=True)


def clusters_map(m, rng_seed, kind="t", count=2000):
    """Clusters in time and frequency (neighbours share an edge). Adds the mask of each cluster."""
    X = m["x"].reshape(len(m["x"]), -1)
    shape = m["x"].shape[1:]
    F = _flips(len(X), count, np.random.default_rng(rng_seed))
    null = np.zeros(len(F))
    for a in range(0, len(F), 200):
        S, crit = _point(F[a:a + 200], X, kind)
        for i, s in enumerate(S):
            s = s.reshape(shape)
            for sign in (1, -1):
                lab, k = ndimage.label(sign * s > crit)
                if k:
                    null[a + i] = max(null[a + i], np.bincount(lab.ravel(), sign * s.ravel())[1:].max())
    s = _point(np.ones((1, len(X))), X, kind)[0].reshape(shape)
    out = []
    for sign in (1, -1):
        lab, k = ndimage.label(sign * s > crit)
        for c in range(1, k + 1):
            total = s[lab == c].sum()
            out.append(dict(sign=sign, sum=total, p=(null >= abs(total) - 1e-9).mean(), mask=lab == c))
    return sorted(out, key=lambda c: c["p"]), s, crit


def in_band(clusters, m, name):
    """The part of each cluster inside a band: its extent in time. f_low and f_high are the frequency range of the
    whole cluster and share the fraction of its points that lie in the band."""
    lo, hi = BANDS[name]
    rows, times = (m["f"] >= lo) & (m["f"] <= hi), []
    for c in clusters:
        t = m["t"][c["mask"][rows].any(0)]
        if len(t):
            f = m["f"][c["mask"].any(1)]
            times.append(dict(sign=c["sign"], start=t[0], end=t[-1], sum=c["sum"], p=c["p"], points=t, f_low=f[0],
                              f_high=f[-1], share=c["mask"][rows].sum() / c["mask"].sum()))
    return times


def _map_job(job):
    m, rng_seed, kind = job
    return clusters_map(m, rng_seed, kind)[0]


def band_tests(pool, m, name, claim):
    """The four readings of M3 for one map and band, under five seeds. Returns a table of clusters with p < 0.05
    (or the best one), under the claim's seed, and the p-values under each seed."""
    jobs = [(m, seed(claim, o), kind) for kind in ("t", "mean") for o in OFFSETS]
    maps = list(pool.map(_map_job, jobs))
    rows = []
    for j, (_, s, kind) in enumerate(jobs):
        offset = OFFSETS[j % len(OFFSETS)]
        for c in in_band(maps[j], m, name):
            rows.append(dict(statistic=kind, domain="map", seed=offset, **c))
        for c in clusters_1d(band(m, name), m["t"], s, kind).to_dict("records"):
            t = m["t"][(m["t"] >= c["start"]) & (m["t"] <= c["end"])]
            rows.append(dict(statistic=kind, domain="band", seed=offset, **c, points=t))
    return pd.DataFrame(rows)


def _surrogate(m, rng, shared):
    X = m["x"]
    R = X / np.sqrt((X**2).mean(-1, keepdims=True))
    n, T = len(X), X.shape[-1]
    who = np.unique([c[0] for c in m["contacts"]], return_inverse=True)[1] if shared else np.arange(n)
    phase = np.exp(2j * np.pi * rng.random((who.max() + 1, T // 2 + 1)))
    phase[:, 0] = rng.choice([-1, 1], len(phase))
    return np.fft.irfft(np.fft.rfft(R, axis=-1) * phase[who][:, None], n=T, axis=-1)


def _group(X, kind):
    m = X.mean(0)
    return m if kind == "mean" else m / (X.std(0, ddof=1) / np.sqrt(len(X)))


def _largest_map(s, crit):
    best = 0.0
    for sign in (1, -1):
        lab, k = ndimage.label(sign * s > crit)
        if k:
            best = max(best, np.bincount(lab.ravel(), sign * s.ravel())[1:].max())
    return best


def label_null(job):
    """Simulated label-shuffle null of one map (module docstring). job: map, seed, shared, number of surrogates.
    Returns, for the map and each band and for each group statistic, the point threshold and the largest clusters."""
    m, rng_seed, shared, count = job
    rng, tcrit = np.random.default_rng(rng_seed), stats.t.ppf(0.975, len(m["x"]) - 1)
    crit = {("map", "t"): tcrit, ("map", "mean"): 1.96 / np.sqrt(len(m["x"]))}
    if shared:  # the SD of the mean of correlated contact-pairs, from the first surrogates
        probe = np.random.default_rng(rng_seed + 1)
        crit["map", "mean"] = 1.96 * np.std([_surrogate(m, probe, True).mean(0) for _ in range(100)])
    null = {k: np.zeros(count) for k in crit}
    course = {(b, k): [] for b in BANDS for k in ("t", "mean")}
    for i in range(count):
        s = _surrogate(m, rng, shared)
        for kind in ("t", "mean"):
            null["map", kind][i] = _largest_map(_group(s, kind), crit["map", kind])
            for b in BANDS:
                course[b, kind].append(_group(band(dict(m, x=s), b), kind))
    for (b, kind), y in course.items():
        y = np.array(y)
        crit[b, kind] = tcrit if kind == "t" else 1.96 * y.std()
        null[b, kind] = _largest_1d(y, crit[b, kind])
    return crit, null


def label_p(m, name, window, result):
    """p under `label_null` of the largest positive cluster in a band that overlaps a window, for the four readings."""
    crit, null = result
    rows, w = (m["f"] >= BANDS[name][0]) & (m["f"] <= BANDS[name][1]), (m["t"] >= window[0]) & (m["t"] <= window[1])
    out = {}
    for kind in ("t", "mean"):
        for domain in ("map", "band"):
            key = (domain if domain == "map" else name, kind)
            s = _group(m["x"] if domain == "map" else band(m, name), kind)
            lab = ndimage.label(s > crit[key])[0]
            ids = np.setdiff1d(lab[rows][:, w] if domain == "map" else lab[w], 0)
            total = max((s[lab == i].sum() for i in ids), default=0.0)
            out[f"{kind}, {domain}"] = (null[key] >= total).mean() if total > 0 else 1.0
    return out


def judge(table, window, sign=1):
    """Per reading and seed: the smallest corrected p of a cluster of this sign with a point inside the window."""
    hit = table[(table.sign == sign) & np.array([bool(((p >= window[0]) & (p <= window[1])).any()) for p in table.points])]
    keys = pd.MultiIndex.from_product([["t", "mean"], ["map", "band"], OFFSETS], names=["statistic", "domain", "seed"])
    return hit.groupby(["statistic", "domain", "seed"]).p.min().reindex(keys, fill_value=1.0).unstack("seed")


def show(table, limit=0.05):
    """Clusters under the claim's own seed, with corrected p below the limit."""
    d = table[(table.seed == 0) & (table.p < limit)].drop(columns=["points", "seed"])
    return d.round(4).to_string(index=False) if len(d) else f"no cluster with corrected p < {limit}"


def peaks(t, x, window):
    """Time of the maximum of each contact-pair's time course inside a window (ms)."""
    w = (t >= window[0]) & (t <= window[1])
    return 1000 * t[w][x[:, w].argmax(1)]


def onset(t, y, peak_window, proportion):
    """Last time before the peak at which a trace comes up through a proportion of its maximum (s)."""
    w = np.where((t >= peak_window[0]) & (t <= peak_window[1]))[0]
    k = w[y[w].argmax()]
    level = proportion * y[k]
    below = np.where(y[:k] < level)[0]
    return t[k] if proportion >= 1 else (t[below[-1] + 1] if len(below) else np.nan)


def sem(x):
    return np.std(x, ddof=1) / np.sqrt(len(x))
