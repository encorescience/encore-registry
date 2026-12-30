"""Group tests of the MEG claims of Al Roumi et al. (2023), on what abseq.reduce_subject returns.

Each function applies the test a claim's criterion names (claims/roumi-2023.yaml), under the claim's
seed and the four others of the protocol, and returns numbers. The notebook grades them.
"""

import numpy as np
from joblib import Parallel, delayed
from scipy import ndimage, stats

from abseq import (
    COMPLEXITY, DEVPOS, FTIMES, SEEDS, STIMES, SW, TIMES, clusters_1d, clusters_gat, clusters_st,
    corr_complexity, gfp, seed,
)

CENTRES = FTIMES[SW // 2 : SW // 2 + len(FTIMES) - SW + 1]
STARTS = FTIMES[: len(CENTRES)]
READINGS = [("not cleaned", "start"), ("not cleaned", "centre"), ("cleaned", "start"), ("cleaned", "centre")]


def parallel(function, arguments):
    return Parallel(4)(delayed(function)(*a) for a in arguments)


def significant(clusters, level=0.05):
    return [c for c in clusters if c[2] < level]


def text(clusters):
    """Clusters as text: sign, edges in ms, p."""
    show = [f"{'+' if c[3] > 0 else '-'} {c[0]:.0f}-{c[1]:.0f} ms (p {c[2]:.4f})" for c in clusters]
    return ", ".join(show) or "none"


def text_st(clusters):
    show = [f"{'+' if c['sign'] > 0 else '-'} {c['start']:.0f}-{c['end']:.0f} ms, {len(c['sensors'])} sensors (p {c['p']:.4f})"
            for c in clusters]
    return "; ".join(show) or "none"


def gfp_correlation(evoked):
    """Participants x samples: correlation of global field power with complexity over sequences."""
    return np.array([corr_complexity(gfp(e)) for e in evoked])


def temporal(x, times, window, claim, tail=0, seeds=SEEDS):
    """The temporal cluster test of one set of correlations under each seed."""
    return parallel(clusters_1d, [(x, times, window, seed(claim, k), tail) for k in seeds])


def spatiotemporal(maps, info, window, claim, seeds=SEEDS):
    """The spatiotemporal test of coefficient maps (participants x sensors x samples), each under the
    claim's seed plus its own number in `seeds`: [clusters of each map]."""
    return [c for _, c in parallel(clusters_st, [(x, info, window, seed(claim, k)) for x, k in zip(maps, seeds)])]


def t_map(x, window):
    """t over participants for each sensor of the coefficients averaged over a window."""
    at = (TIMES >= window[0]) & (TIMES <= window[1])
    return stats.ttest_1samp(x[:, :, at], 0).statistic.mean(1)


def local_maxima(v, times, window):
    """Times of the local maxima of a curve inside a window."""
    return [float(times[j]) for j in range(1, len(v) - 1)
            if window[0] <= times[j] <= window[1] and v[j] > v[j - 1] and v[j] >= v[j + 1]]


# ---------------------------------------------------------------- the decoder


def by_sequence(draws, field, claim, k, null=0.0):
    x = np.array([d[field] for d in draws]) - null
    return [clusters_1d(x[:, s], STIMES, (0, 600), seed(claim, k)) for s in range(7)]


def sequence_correlation(draws, field, claim, k):
    r = np.array([corr_complexity(d[field]) for d in draws])
    return clusters_1d(r, STIMES, (0, 600), seed(claim, k))


def switch_times(h):
    """When each sequence's mean projection turns from deviant to standard: (a) its first crossing from
    positive to negative after onset, (b) half way from its maximum before the next sound to the minimum
    that follows. That minimum is taken as the first local minimum after the maximum, or as the lowest
    value up to the end of the epoch. Returns for each sequence a dict of latencies in ms."""
    out = []
    half = lambda v, top, low: float(STIMES[top + np.where(v[top : low + 1] <= (v[top] + v[low]) / 2)[0][0]])
    for v in h:
        at = [j for j in range(1, len(v)) if v[j - 1] > 0 >= v[j]]
        top = v[STIMES <= 250].argmax()
        low = top + v[top:].argmin()
        near = next((j for j in range(top + 1, len(v) - 1) if v[j] < v[j - 1] and v[j] <= v[j + 1]), len(v) - 1)
        out.append({"(a) first crossing": float(STIMES[at[0]]) if at else np.nan, "(b) half way to the first local minimum": half(v, top, near),
                    "(b) half way to the lowest value": half(v, top, low), "maximum": float(STIMES[top]),
                    "first local minimum": float(STIMES[near]), "lowest": float(STIMES[low])})
    return out


def whole_sequence(draws, reading, k, tail=1, rebaseline=False, claim="fig8a-individual-deviants"):
    """Smallest cluster p of each sequence and deviant position, deviant above standard trials.

    `rebaseline` subtracts the mean of the 100 ms before the deviant, which the paper does not do.
    """
    clean, label = reading
    times = STARTS if label == "start" else CENTRES
    x = np.array([d["full"][int(clean == "cleaned")] for d in draws])
    out = np.ones((7, 4))
    for s in range(7):
        for g, p in enumerate(DEVPOS[s]):
            t = times - 250 * (p - 1)
            y = x[:, s, 2 + g] - x[:, s, 1]
            if rebaseline:
                y = y - y[:, (t >= -100) & (t <= 0)].mean(1, keepdims=True)
            up = [c[2] for c in clusters_1d(y, t, (0, 600), seed(claim, k), tail) if c[3] > 0]
            out[s, g] = min(up, default=1.0)
    return out


def two_peaks(draws, reading, s):
    """Largest local maximum of deviant minus standard, after each deviant and after the next sound."""
    clean, label = reading
    times = STARTS if label == "start" else CENTRES
    x = np.array([d["full"][int(clean == "cleaned"), s] for d in draws])
    out = []
    for g, p in enumerate(DEVPOS[s]):
        t = times - 250 * (p - 1)
        m = np.nanmean(x[:, 2 + g] - x[:, 1], 0)
        row = []
        for a, b in ((0, 250), (250, 500)):
            at = [j for j in range(1, len(m) - 1) if a < t[j] < b and m[j] > m[j - 1] and m[j] >= m[j + 1]]
            j = max(at, key=lambda i: m[i]) if at else None
            row.append((float(t[j]), float(m[j])) if at else (np.nan, np.nan))
        out.append(row)
    return out


def habituation_like(draws, reading, measure):
    """Projection of habituation and standard trials: correlation with complexity, and difference."""
    clean, label = reading
    times = STARTS if label == "start" else CENTRES
    x = np.array([d["full"][int(clean == "cleaned"), :, :2] for d in draws])
    if measure == "a":
        at = (times >= 0) & (times <= 4000)
    else:
        at = (times >= 0) & (times < 4000) & (times % 250 >= 130) & (times % 250 <= 210)
    m = x[..., at].mean(-1)  # participants x sequences x (habituation, standard)
    out = {"mean": np.nanmean(m, (0, 1))}
    for i, name in enumerate(("habituation", "standard")):
        r = np.array([corr_complexity(v[:, i]) for v in m])
        out[name] = (r.mean(), stats.ttest_1samp(r, 0).pvalue)
    d = np.nanmean(m[..., 0] - m[..., 1], 1)
    out["difference"] = (d.mean(), stats.ttest_1samp(d, 0).pvalue)
    return out


def generalisation(draws, s, k, claim="fig8b-gat-by-sequence"):
    g = np.array([d["gat"][s] for d in draws])
    times, mask, p = clusters_gat(g, seed(claim, k))
    return {"times": times, "mask": mask, "p": p, "mean": np.nanmean(g, 0)}


def quadrant_peaks(g, size):
    """For Alternate: in each 250 ms quadrant, the best local maximum inside the significant cluster.

    A local maximum is the highest cell within size // 2 samples on both axes, over the whole matrix.
    """
    top = ndimage.maximum_filter(g["mean"], size) == g["mean"]
    at = np.isin(STIMES, g["times"])
    top, mean = top[np.ix_(at, at)] & g["mask"], g["mean"][np.ix_(at, at)]
    t, out = g["times"], {}
    for a in (0, 250):
        for b in (0, 250):
            inside = top & ((t > a) & (t <= a + 250))[:, None] & ((t > b) & (t <= b + 250))[None]
            if inside.any():
                i, j = np.unravel_index(np.where(inside, mean, -1).argmax(), mean.shape)
                out[a, b] = (float(t[i]), float(t[j]), float(mean[i, j]))
    return out
