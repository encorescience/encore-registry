"""Loading and measures for Dryad 8cz8w9gnj, version 89894 (van Wijngaarden, Babl & Ito 2020, eLife 9:e59816).

The deposit is one MATLAB file with one struct per rat. Each row is a neuron, each column a recording of that day.
Where each parameter comes from:

- CUT = 0.191, MIN_RATE = 0.5 Hz: criterion of fig1e-border-cell-fraction (Results, "RSC cells fire near the maze
  perimeter", last paragraph; Methods, "RSC border cells").
- MVL percentile above 0.95 in all regular sessions: Methods, "Border rate maps", last paragraph.
- Regular sessions: the files do not label them. ASSUMPTION: they are the two recordings whose rate maps give the
  deposited `spatialCorr`, which the archive describes as the correlation "between the spatial rate maps of the first
  and last regular recording session on a given day". `regular_pair` finds them from the data. Seven days
  have two recordings and no `spatialCorr`. ASSUMPTION: only the first recording is regular there (`lone="first"`),
  because the deposit gives a `spatialCorr` on all 27 other days with two recordings, so its absence suggests there was no
  regular pair, and because a regular session comes first in every design of the Methods ("where A is a regular
  session, and the manipulation was performed in B"; whiskers, "one behavioral session before and after trimming").
  `lone="last"` and `lone="both"` give the other readings.
- MIN_RATE is applied to the mean rate over the day's recordings (`rate="day"`) or to the rate in each regular recording (`rate="each"`), the
  two readings of the criterion. The Methods ("applied only for the regular sessions of the manipulation experiments") also allow
  the mean over the regular recordings; the notebook runs it under fig1g-rate-not-different, where the reading decides the outcome.
- Border score: Methods, "MEC border cells" (field of at least 200 cm2 and at most 70% of the arena above 30% of the
  peak; b = (cM - dM) / (cM + dM)). dM is "the average distance to the nearest wall over all bins covered by the
  field", so it is taken over the bins of the one field that covers most of the wall (`dm="field"`). Variants:
  the field with the best score (`dm="best"`), and the distance pooled over the bins of all fields (`dm="pooled"`).
  Distances are divided by half the side of the arena, as in Solstad et al. (2008), the source the Methods cite.
- Boundary map axes: undocumented. ASSUMPTION: 17 angle nodes from -180 to 180 degrees (row 16 repeats row 0; which row is straight
  ahead, and the sense of the angles, are open, see fig4i-hemispheric-bias in the notebook) and
  26 distance nodes from 0 to 50 cm in steps of 2 cm (column 0 is constant over angle, the last two are empty).
- EMD ground distance: Euclidean distance between bins divided by 18.5 bins, found by matching the deposited scores.
- 8-connected fields: a standard choice (MATLAB's default); 4-connected is shown as a variant.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import stats
from scipy.ndimage import gaussian_filter, label

DATASET, VERSION = "8cz8w9gnj", "89894"
# Where the registry stages Dryad files, which need a token to download (docs/archives/dryad.md, "Staged, not streamed")
FILE = Path("/tmp") / "dryad" / DATASET / VERSION / "data_share.mat"
CUT, MIN_RATE = 0.191, 0.5
LEFT = ("rat246", "rat247", "rat293", "rat294")   # archive description: 50, 97, 167, 224 right; 246 to 294 left
yy, xx = np.mgrid[:25, :25]
RING = np.minimum.reduce([yy, xx, 24 - yy, 24 - xx])   # bins from the nearest wall, 0 = outer ring
DIST = np.sqrt((yy.ravel()[:, None] - yy.ravel()) ** 2 + (xx.ravel()[:, None] - xx.ravel()) ** 2).astype(float)


def load():
    """{rat: {field: array}} with neurons first and recordings second; day is 1-D."""
    s = sio.loadmat(FILE)["datamat"][0, 0]
    out = {}
    for rat in s.dtype.names:
        r = s[rat][0, 0]
        out[rat] = {f: r[f] if f in ("spatialMap", "borderMap") else r[f].T for f in r.dtype.names}
        out[rat]["day"] = r["sessionID"][0].astype(int)
    return out


def map_corr(a, b):
    """Pearson correlation over bins, neuron by neuron."""
    a, b = a.reshape(len(a), -1), b.reshape(len(b), -1)
    a, b = a - a.mean(1, keepdims=True), b - b.mean(1, keepdims=True)
    with np.errstate(all="ignore"):
        return (a * b).sum(1) / np.sqrt((a ** 2).sum(1) * (b ** 2).sum(1))


def recordings(d, day):
    """The recordings a day has: those in which any neuron fired. The others are zero padding."""
    m = d["day"] == day
    return [k for k in range(d["globalFR"].shape[1]) if (d["globalFR"][m, k] > 0).any()]


def regular_pair(d, day, lone="first"):
    """(first, last) regular recording, the share of neurons whose spatialCorr that pair gives, and the next best.
    On a day without spatialCorr, `lone` says which recordings are regular: "first", "last" (the same one twice) or "both"."""
    m, recs = d["day"] == day, recordings(d, day)
    sc = d["spatialCorr"][m, 0]
    if np.isnan(sc).all():
        return recs[-1 if lone == "last" else 0], recs[0 if lone == "first" else -1], np.nan, np.nan
    ok = ~np.isnan(sc)
    share = {(i, j): np.mean(np.abs(map_corr(d["spatialMap"][m, i], d["spatialMap"][m, j])[ok] - sc[ok]) < 1e-3)
             for i in recs for j in recs if j > i}
    best = sorted(share, key=share.get)[::-1]
    return *best[0], share[best[0]], share[best[1]] if len(best) > 1 else np.nan


def cells(data, lone="first"):
    """One row per neuron. Suffix a and b are the first and last regular recording. Scores of recordings in which the
    neuron is silent are missing: the file has 0 there for some, which would read as a perfect border cell. A missing
    percentile in either recording is missing here, so the cell does not count as tuned."""
    rows = []
    for rat, d in data.items():
        for day in np.unique(d["day"]):
            a, b, _, _ = regular_pair(d, day, lone)
            recs = recordings(d, day)
            for i in np.flatnonzero(d["day"] == day):
                fr = d["globalFR"][i]
                e = np.where(fr > 0, d["scoreEMD"][i], np.nan)
                rows.append(dict(rat=rat, day=day, i=i, a=a, b=b, Ea=e[a], Eb=e[b], Fa=fr[a], Fb=fr[b],
                                 rate=fr[recs].mean(), Emax_all=np.max(e[recs]), n_rec=len(recs),
                                 sc=d["spatialCorr"][i, 0],
                                 ego=np.minimum(d["egocentricMVLstat"][i, a], d["egocentricMVLstat"][i, b]),
                                 ego_all=d["egocentricMVLstat"][i, recs].min(),
                                 allo=np.minimum(d["allocentricMVLstat"][i, a], d["allocentricMVLstat"][i, b])))
    t = pd.DataFrame(rows)
    t["hemisphere"] = np.where(t.rat.isin(LEFT), "left", "right")
    t["emd"] = t[["Ea", "Eb"]].mean(axis=1, skipna=False)
    t["border"] = is_border(t)
    t["tuned"] = t.ego > 0.95
    return t


def is_border(t, cut=CUT, rate="day", sessions="pair"):
    low = t.Emax_all < cut if sessions == "all" else (t.Ea < cut) & (t.Eb < cut)
    fast = t.rate >= MIN_RATE if rate == "day" else (t.Fa >= MIN_RATE) & (t.Fb >= MIN_RATE)
    return low & fast


def border_map(data, row, which="mean"):
    """Boundary map (16 angles x 23 distances) of a neuron: its first or last regular recording, or their mean."""
    b = data[row.rat]["borderMap"][row.i][:, :16, 1:24]
    return {"first": b[row.a], "last": b[row.b], "mean": (b[row.a] + b[row.b]) / 2}[which]


def preferred(data, t, which="mean"):
    """Angle row (0 to 15) and distance column (1 to 23) of the bin of maximal rate, per neuron."""
    out = []
    for row in t.itertuples():
        m = border_map(data, row, which)
        k = np.unravel_index(np.nanargmax(m), m.shape)
        out.append((k[0], k[1] + 1))
    return np.array(out)


def wrap(deg):
    return (np.asarray(deg) + 180) % 360 - 180


def rayleigh(deg):
    """Circular mean (degrees), z = R^2 / n and p (Zar's approximation, as in CircStat)."""
    n = len(deg)
    v = np.exp(1j * np.radians(deg)).sum()
    R = abs(v)
    return float(np.degrees(np.angle(v))), R ** 2 / n, float(np.exp(np.sqrt(1 + 4 * n + 4 * (n ** 2 - R ** 2)) - 1 - 2 * n))


def kuiper2(a, b):
    """Two-sample Kuiper test: V, V n1 n2 (the k that CircStat prints) and the asymptotic p."""
    g = np.unique(np.r_[a, b])
    d = np.searchsorted(np.sort(a), g, "right") / len(a) - np.searchsorted(np.sort(b), g, "right") / len(b)
    V = max(d.max(), 0) + max(-d.min(), 0)
    ne = np.sqrt(len(a) * len(b) / (len(a) + len(b)))
    lam, j = (ne + 0.155 + 0.24 / ne) * V, np.arange(1, 101)
    return V, V * len(a) * len(b), float(np.clip(2 * ((4 * (j * lam) ** 2 - 1) * np.exp(-2 * (j * lam) ** 2)).sum(), 0, 1))


def kuiper_perm(a, b, rng, n=10000):
    """p of the Kuiper statistic by permuting group labels. The asymptotic p is conservative on 16 angles."""
    x, na, V = np.r_[a, b], len(a), kuiper2(a, b)[0]
    hits = 0
    for _ in range(n):
        y = rng.permutation(x)
        hits += kuiper2(y[:na], y[na:])[0] >= V - 1e-12
    return (hits + 1) / (n + 1)


def signed_rank(x):
    """Two-sided Wilcoxon signed-rank test of x against zero (normal approximation, as x has ties)."""
    r = stats.wilcoxon(x, method="approx")
    return float(r.zstatistic), float(r.pvalue)


def border_score(m, connectivity=8, dm="field", rate_weighted=False):
    """Border score of a 25 x 25 map of 4 cm bins; NaN when the map has no field of the required size. `dm` says which
    bins the mean distance is taken over (see the top of this file)."""
    lab, n = label(m > 0.3 * m.max(), np.ones((3, 3)) if connectivity == 8 else None)
    fields = [f for f in (lab == k for k in range(1, n + 1)) if f.sum() * 16 >= 200 and f.sum() <= 0.7 * 625]
    if not fields:
        return np.nan
    dist = lambda f: np.average(RING[f] + 0.5, weights=m[f] if rate_weighted else None) / 12.5
    score = lambda c, d: (c - d) / (c + d)
    cover = np.array([[f[w].mean() for f in fields] for w in (np.s_[0], np.s_[-1], np.s_[:, 0], np.s_[:, -1])])
    if dm == "pooled":
        return score(cover.max(), dist(np.any(fields, axis=0)))
    d = np.array([dist(f) for f in fields])
    if dm == "best":
        return score(cover, d).max()
    k = cover.argmax(1)
    return score(cover[np.arange(4), k], d[k]).max()


def template(ring=0, sigma=1.0):
    """Template with weight in the ring that lies `ring` bins from the wall, smoothed and summing to 1."""
    t = (RING == ring).astype(float)
    t = gaussian_filter(t, sigma, mode="nearest") if sigma else t
    return t.ravel() / t.sum()


def emd(m, tmpl):
    """Earth Mover's Distance in bins (4 cm), Euclidean ground distance."""
    import ot
    return ot.emd2(m.ravel() / m.sum(), tmpl, DIST)


def emds(maps, tmpls, workers=4):
    """EMD of every map to every template (maps x templates). The problems are independent and run in parallel."""
    from concurrent.futures import ProcessPoolExecutor
    from itertools import repeat
    a, b = [m for m in maps for _ in tmpls], [t for _ in maps for t in tmpls]
    with ProcessPoolExecutor(workers) as ex:
        return np.array(list(ex.map(emd, a, b, chunksize=20))).reshape(len(maps), len(tmpls))
