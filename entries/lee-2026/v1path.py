"""Loading and measures for the reproduction of Lee et al. 2026 (bioRxiv 10.64898/2026.08.29.748029)
from DANDI:001958.

Where the parameters come from. "Claims" is claims/lee-2026.yaml (its header and criteria, which cite
the paper), "Methods" is the paper's Materials and Methods, "code" is
https://github.com/khl02007/v1ca1 at commit 9899abb8c6399800a8b9ce8e1a87cc847a1771fc, which was read
and not run or copied.

- Sessions and epochs (EPOCHS): Claims, header (from the code).
- Movement: head speed above 4 cm/s, velocity smoothed with a Gaussian of 0.1 s, first 10 position
  samples dropped: Claims, header.
- Linearization: projection on the nearest edge of the track graph. The graphs are read from the
  dataset (processing/behavior/wtrack_linearization). The 15 cm gap between the two side branches of
  the whole-maze coordinate is in the same table.
- Firing rate maps: spikes over occupancy; each spike takes the position sample nearest in time
  within the intervals analysed, as pynapple's compute_tuning_curves does (Methods name pynapple).
- Bins of 4 cm, in units of path length: edges arange(0, 1 + w, w) with w = 4 / length (code).
- Time bins start at the start of every interval, as pynapple's count does (code).
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "4")

import functools
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import h5py
import numba as nb
import numpy as np
import remfile
import requests
from scipy.ndimage import gaussian_filter1d
from scipy.special import gammaln
from scipy.stats import rankdata

DANDISET, VERSION = "001958", "0.260829.0404"
API = "https://api.dandiarchive.org/api"
RATS = ["L12", "L14", "L15", "L19"]
EPOCHS = {r: {"light": "02_r1", "swap": "06_r3", "dark": "08_r4"} for r in RATS}
EPOCHS["L15"]["dark"] = "10_r5"
PATHS = ["center_to_left", "left_to_center", "center_to_right", "right_to_center"]
CL, LC, CR, RC = range(4)
SHORT = ["C>L", "L>C", "C>R", "R>C"]
SAME_TURN = {CL: RC, RC: CL, CR: LC, LC: CR}      # left turns: C>L, R>C; right turns: C>R, L>C (Methods)
TURN_PAIRS = {"left": (CL, RC), "right": (CR, LC)}
RIGHT_TURN = np.array([False, True, True, False])
SEEDS = (0, 1000, 2000, 3000, 4000)


def seed(claim, extra=0):
    """The seed the protocol fixes for a claim, plus an offset."""
    return zlib.crc32(f"lee-2026/{claim}".encode()) + extra


# ------------------------------------------------------------------ loading

def retried(ask, tries=7):
    """ask(), repeated after 2, 4, 8 ... s when the archive fails to answer or answers with something else."""
    for attempt in range(tries):
        try:
            return ask()
        except Exception:
            if attempt == tries - 1:
                raise
            time.sleep(2 ** (attempt + 1))


def get_json(url):
    def ask():
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        return r.json()
    return retried(ask)


@functools.cache
def _assets():
    out, url = [], f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    while url:
        r = get_json(url)
        out += r["results"]
        url = r["next"]
    return out


def open_asset(asset_id):
    def ask():
        # the archive answers with a signed address; asking for it does not fetch the file
        r = requests.get(f"{API}/assets/{asset_id}/download/", allow_redirects=False, timeout=60)
        r.raise_for_status()
        return h5py.File(remfile.File(r.headers["location"]), "r")
    return retried(ask)


def session_asset(rat, assets=None):
    hit = [a for a in (assets or _assets())
           if a["path"].startswith(f"sub-{rat}/") and a["path"].endswith("image.nwb")]
    assert len(hit) == 1
    return hit[0]


def _text(d):
    return np.asarray(d[:]).astype(str)


def read_graphs(f):
    """{configuration: list of (start point, end point, coordinate at the start point)} in cm."""
    t = f["processing/behavior/wtrack_linearization"]

    def ragged(name, levels):
        data = t[name][:]
        idx = [t[name + "_index" * (k + 1)][:].astype(int) for k in range(levels)]
        def cut(values, ends):
            starts = np.r_[0, ends[:-1]]
            return [values[a:b] for a, b in zip(starts, ends)]
        inner = cut(data, idx[0])
        return cut(inner, idx[1]) if levels == 2 else inner

    names = _text(t["configuration_name"])
    nodes, order, space = ragged("node_positions_cm", 2), ragged("edge_order", 2), ragged("edge_spacing_cm", 1)
    graphs = {}
    for name, n, o, s in zip(names, nodes, order, space):
        n, at, segs = np.array(n), 0.0, []
        for k, (a, b) in enumerate(np.array(o)):
            segs.append((n[a], n[b], at))
            at += np.linalg.norm(n[b] - n[a]) + (s[k] if k < len(s) else 0.0)
        graphs[name] = segs
    return graphs


def linearize(xy, segs):
    """Coordinate (cm) of each point projected on the nearest edge."""
    dist, coord = [], []
    for a, b, at in segs:
        d = b - a
        length = np.linalg.norm(d)
        u = np.clip((xy - a) @ d / length**2, 0, 1)
        dist.append(np.linalg.norm(a + u[:, None] * d - xy, axis=1))
        coord.append(at + u * length)
    k = np.argmin(dist, axis=0)
    return np.array(coord)[k, np.arange(len(xy))]


def graph_length(segs):
    a, b, at = segs[-1]
    return at + np.linalg.norm(b - a)


def smoothed_speed(t, xy, sigma=0.1):
    fs = (len(t) - 1) / (t[-1] - t[0])
    v = gaussian_filter1d(np.gradient(xy, t, axis=0), sigma * fs, axis=0, truncate=8, mode="constant")
    return np.hypot(v[:, 0], v[:, 1])


def above(t, x, thr):
    """Intervals where x > thr, with borders halfway between samples (pynapple's threshold)."""
    on = np.r_[False, x > thr, False]
    s, e = np.flatnonzero(~on[:-1] & on[1:]), np.flatnonzero(on[:-1] & ~on[1:]) - 1
    mid = (t[1:] + t[:-1]) / 2
    start = np.where(s > 0, mid[np.maximum(s - 1, 0)], t[0])
    stop = np.where(e < len(t) - 1, mid[np.minimum(e, len(mid) - 1)], t[-1])
    return np.c_[start, stop]


def intersect(A, B):
    """Intersection of two sorted sets of disjoint intervals (n x 2 arrays)."""
    if len(A) == 0 or len(B) == 0:
        return np.zeros((0, 2))
    first = np.searchsorted(B[:, 1], A[:, 0], side="right")
    last = np.searchsorted(B[:, 0], A[:, 1], side="left")
    n = np.maximum(last - first, 0)
    ia = np.repeat(np.arange(len(A)), n)
    ib = np.repeat(first - np.r_[0, np.cumsum(n)[:-1]], n) + np.arange(n.sum())
    out = np.c_[np.maximum(A[ia, 0], B[ib, 0]), np.minimum(A[ia, 1], B[ib, 1])]
    return out[out[:, 1] > out[:, 0]]


def inside(t, iv):
    """Index of the interval holding each time (closed intervals), or -1."""
    if len(iv) == 0:
        return np.full(len(t), -1)
    k = np.searchsorted(iv[:, 0], t, side="right") - 1
    return np.where((k >= 0) & (t <= iv[np.maximum(k, 0), 1]), k, -1)


class Epoch:
    """One run epoch of one rat: position, laps, movement, and the spikes of all units."""

    def __init__(self, t, head, body, laps, graphs, tag):
        self.tag, self.t, self.head, self.body = tag, t, head, body
        self.speed = smoothed_speed(t, head)
        self.span = np.array([[t[0], t[-1]]])
        self.moving = above(t, self.speed, 4.0)
        self.laps = [intersect(laps[p], self.span) for p in PATHS]
        self.prog = np.full(len(t), np.nan)         # path progression, 0 to 1
        self.path = np.full(len(t), -1)
        self.fullw = np.full(len(t), np.nan)
        for k, p in enumerate(PATHS):
            on = inside(t, self.laps[k]) >= 0
            self.prog[on] = linearize(head[on], graphs[p]) / graph_length(graphs[p])
            self.path[on] = k
        on = self.path >= 0
        self.fullw[on] = linearize(head[on], graphs["full_w"])

    def set_spikes(self, t, u, n_units):
        self.st, self.su, self.n_units = t, u, n_units

    def runs(self, k, which=slice(None)):
        """Movement intervals of (some of) the laps of path k."""
        return intersect(self.laps[k][which], self.moving)

    def rates(self):
        """Movement firing rate of every unit over the whole epoch (Claims, header)."""
        on = inside(self.st, self.moving) >= 0
        return np.bincount(self.su[on], minlength=self.n_units) / np.diff(self.moving, axis=1).sum()

    def path_rates(self):
        """Movement firing rate of every unit on each of the four paths, units x 4."""
        out = []
        for k in range(4):
            iv = self.runs(k)
            on = inside(self.st, iv) >= 0
            out.append(np.bincount(self.su[on], minlength=self.n_units) / np.diff(iv, axis=1).sum())
        return np.stack(out, 1)

    def counts(self, iv, width):
        """Spike counts in bins of `width` s from the start of each interval: centres, interval, counts."""
        dur = iv[:, 1] - iv[:, 0]
        n = np.maximum(np.floor(dur / width + 0.5 + 1e-9).astype(int), 0)   # bins whose centre is inside
        first = np.r_[0, np.cumsum(n)]
        which = np.repeat(np.arange(len(iv)), n)
        k = np.arange(first[-1]) - first[which]
        centre = iv[which, 0] + (k + 0.5) * width
        w = inside(self.st, iv)
        on = w >= 0
        b = np.floor((self.st[on] - iv[w[on], 0]) / width).astype(int)
        ok = b < n[w[on]]
        flat = (first[w[on][ok]] + b[ok]) * self.n_units + self.su[on][ok]
        c = np.bincount(flat, minlength=first[-1] * self.n_units).reshape(first[-1], self.n_units)
        return centre, which, c

    def tuning(self, iv, value, edges, spikes_only=False):
        """Rate map (units x bins) of `value` (one per position sample) within the intervals; NaN where
        the animal never was."""
        nb_ = len(edges) - 1
        w = inside(self.t, iv)
        keep = w >= 0
        ts, wv = self.t[keep], w[keep]
        val = value[keep]
        dt = np.diff(ts)[np.diff(wv) == 0]
        fs = 1 / dt.mean() if len(dt) else np.nan
        occ = np.histogram(val, edges)[0].astype(float)
        sw = inside(self.st, iv)
        on = np.flatnonzero(sw >= 0)
        s, sw = self.st[on], sw[on]
        j = np.clip(np.searchsorted(ts, s), 1, max(len(ts) - 1, 1))
        j = np.where(np.abs(ts[j - 1] - s) < np.abs(ts[np.minimum(j, len(ts) - 1)] - s), j - 1, j)
        # nearest sample of the same interval
        off = wv[j] - sw
        j = np.where(off > 0, j - 1, np.where(off < 0, j + 1, j))
        j = np.clip(j, 0, len(ts) - 1)
        good = wv[j] == sw
        b = np.searchsorted(edges, val[j[good]], side="right") - 1
        b[val[j[good]] == edges[-1]] = nb_ - 1
        ok = (b >= 0) & (b < nb_)
        n = np.bincount(self.su[on[good]][ok] * nb_ + b[ok], minlength=self.n_units * nb_)
        n = n.reshape(self.n_units, nb_).astype(float)
        with np.errstate(divide="ignore", invalid="ignore"):
            return n / occ * fs


class Rat:
    """Spikes, position, laps and ripples of the three epochs of one rat."""

    def __init__(self, name, f, epochs=("light", "swap", "dark")):
        self.name = name
        u, iv = f["units"], f["intervals"]
        self.region = _text(u["region"])
        self.unit_id = u["sorting_unit_id"][:].astype(int)
        self.v1, self.ca1 = self.region == "v1", self.region == "ca1"
        self.graphs = read_graphs(f)
        self.length = np.array([graph_length(self.graphs[p]) for p in PATHS])
        self.L = self.length.mean()
        self.full_length = graph_length(self.graphs["full_w"])
        # segment borders at the track corners, as fractions of a path (Claims, fig3c)
        g = self.graphs[PATHS[0]]
        a = [np.linalg.norm(b - a) for a, b, _ in g]
        self.graph_edges = a
        long_, d1, short, d2, _ = a
        self.segments = np.array([0, long_ + d1 / 2, long_ + d1 + short + d2 / 2, sum(a)]) / sum(a)

        pe = iv["position_epochs"]
        pos = f["processing/behavior/position"]
        tags = _text(pe["epoch"])
        tt = {k: iv["trajectory_times"][k][:] for k in ("start_time", "stop_time")}
        tep, ttype = _text(iv["trajectory_times/epoch"]), _text(iv["trajectory_times/trajectory_type"])
        self.ep, self.raw_samples = {}, {}
        for cond in epochs:
            tag = EPOCHS[name][cond]
            k = int(np.flatnonzero(tags == tag)[0])
            a0, b0 = int(pe["start_index"][k]), int(pe["stop_index_exclusive"][k])
            skip = int(pe["analysis_start_offset_samples"][k])
            t = pos["head_position/timestamps"][a0:b0]
            head, body = pos["head_position/data"][a0:b0], pos["body_position/data"][a0:b0]
            self.raw_samples[cond] = (len(t), t[-1] - t[0], int(np.isnan(head).any(1).sum()))
            laps = {p: np.c_[tt["start_time"], tt["stop_time"]][(tep == tag) & (ttype == p)] for p in PATHS}
            self.ep[cond] = Epoch(t[skip:], head[skip:], body[skip:], laps, self.graphs, tag)
        r = iv["ripples"]
        rep = _text(r["epoch"])
        self.ripples = {c: np.c_[r["start_time"][:], r["stop_time"][:]][rep == EPOCHS[name][c]] for c in epochs}

        # spikes: read in blocks of whole units, keep only the three epochs
        end = u["spike_times_index"][:].astype(np.int64)
        start = np.r_[0, end[:-1]]
        blocks, i = [], 0
        while i < len(end):
            j = i + 1
            while j < len(end) and end[j] - start[i] < 6_000_000:
                j += 1
            blocks.append((i, j))
            i = j
        self.spike_total = int(end[-1])
        self.unsorted_units = 0
        parts = {c: ([], []) for c in epochs}
        for i, j in blocks:
            x = u["spike_times"][start[i]:end[j - 1]]
            un = np.repeat(np.arange(i, j), end[i:j] - start[i:j])
            back = (np.diff(x) < 0) & (np.diff(un) == 0)
            self.unsorted_units += len(np.unique(un[1:][back]))
            for c in epochs:
                a, b = self.ep[c].span[0]
                on = (x >= a) & (x <= b)
                parts[c][0].append(x[on])
                parts[c][1].append(un[on])
            del x, un
        for c in epochs:
            t, un = np.concatenate(parts[c][0]), np.concatenate(parts[c][1])
            o = np.argsort(t, kind="stable")
            self.ep[c].set_spikes(t[o], un[o], len(end))

    def edges(self, cm=4.0):
        return np.arange(0, 1 + cm / self.L, cm / self.L)


def load(rat, epochs=("light", "swap", "dark"), assets=None):
    with open_asset(session_asset(rat, assets)["asset_id"]) as f:
        return Rat(rat, f, epochs)


def load_all(epochs=("light", "swap", "dark"), workers=2):
    assets = _assets()
    with ThreadPoolExecutor(workers) as ex:
        return dict(zip(RATS, ex.map(lambda r: load(r, epochs, assets), RATS)))


# ------------------------------------------------------------------ tuning curves

def fill(curves):
    """Interpolate empty bins linearly along the last axis, edges held (code)."""
    c = np.array(curves, float)
    flat = c.reshape(-1, c.shape[-1])
    x = np.arange(c.shape[-1])
    for row in flat:
        bad = np.isnan(row)
        if bad.any() and not bad.all():
            row[bad] = np.interp(x[bad], x[~bad], row[~bad])
    return flat.reshape(c.shape)


def smooth(curves, sigma):
    """Gaussian smoothing that ignores empty bins (code)."""
    c = np.asarray(curves, float)
    ok = np.isfinite(c)
    num = gaussian_filter1d(np.where(ok, c, 0.0), sigma, axis=-1, mode="nearest")
    den = gaussian_filter1d(ok.astype(float), sigma, axis=-1, mode="nearest")
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(den > 0, num / den, np.nan)


def path_tuning(ep, edges, which=slice(None)):
    """Tuning on the four paths, units x 4 x bins."""
    return np.stack([ep.tuning(ep.runs(k, which), ep.prog, edges) for k in range(4)], 1)


def row_corr(a, b):
    a, b = a - a.mean(-1, keepdims=True), b - b.mean(-1, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        return (a * b).sum(-1) / np.sqrt((a**2).sum(-1) * (b**2).sum(-1))


def odd_even(ep, edges):
    """Odd and even trial tuning (4-cm bins, unsmoothed, empty bins interpolated) and their correlation,
    units x 4. NaN when either half has no spikes."""
    odd, even = (fill(path_tuning(ep, edges, slice(s, None, 2))) for s in (0, 1))
    return odd, even, row_corr(odd, even)


def overlap(a, b):
    """Sum of bin minima over sum of bin maxima (Methods, path-invariance index)."""
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.minimum(a, b).sum(-1) / np.maximum(a, b).sum(-1)


def shift_overlap(a, b):
    """Overlap of unit-area curves for every circular shift of b."""
    a, b = a / a.sum(), b / b.sum()
    n = len(a)
    return np.minimum(a, b[(np.arange(n) - np.arange(n)[:, None]) % n]).sum(1)


SHIFT_GRID = np.linspace(-0.5, 0.5, 101)


def on_shift_grid(scores):
    n = len(scores)
    s = np.arange(n) / n
    s[s > 0.5] -= 1
    o = np.argsort(s)
    s, v = s[o], scores[o]
    return np.interp(SHIFT_GRID, np.r_[s[-1] - 1, s, s[0] + 1], np.r_[v[-1], v, v[0]])


# ------------------------------------------------------------------ Fig. 1F: held-out likelihood of tuning models

def folds_of(n, k, rng):
    """Shuffled assignment of n trials to k folds of nearly equal size."""
    out = np.empty(n, int)
    for f, idx in enumerate(np.array_split(rng.permutation(n), k)):
        out[idx] = f
    return out


def compare_codes(rat, rng, n_folds=5, dt=0.05):
    """Held-out log likelihood (nats) of the path-invariant, allocentric place and distance models and
    the held-out spikes, per unit, summed over folds (Methods, Comparison with alternative codes)."""
    ep = rat.ep["dark"]
    lap_fold = [folds_of(len(l), n_folds, rng) for l in ep.laps]
    e1 = rat.edges()
    w = 4.0 / rat.L
    turn = ep.prog + np.where(RIGHT_TURN[ep.path], 1.0, 0.0)
    turn[ep.path < 0] = np.nan
    models = {"invariant": (turn, np.r_[e1[e1 < 1], 1 + e1]),
              "place": (ep.fullw, np.arange(0, rat.full_length + 4, 4.0)),
              "distance": (ep.prog, e1)}
    ll = {m: np.zeros(ep.n_units) for m in models}
    n_spk = np.zeros(ep.n_units)
    for f in range(n_folds):
        tr = [ep.runs(k, lap_fold[k] != f) for k in range(4)]
        te = [ep.runs(k, lap_fold[k] == f) for k in range(4)]
        tr = np.concatenate(tr); tr = tr[np.argsort(tr[:, 0])]
        base = np.bincount(ep.su[inside(ep.st, tr) >= 0], minlength=ep.n_units) / np.diff(tr, axis=1).sum()
        test = [(k, *ep.counts(te[k], dt)) for k in range(4) if len(te[k])]
        for m, (val, edges) in models.items():
            if m == "invariant":     # one curve per turn direction, smoothed apart
                cur = np.concatenate([smooth(ep.tuning(tr, np.where(RIGHT_TURN[ep.path] == s, ep.prog, np.nan), e1), 1)
                                      for s in (False, True)], 1)
            else:
                cur = smooth(ep.tuning(tr, val, edges), 1)
            cur = np.where(np.isfinite(cur), cur, base[:, None])
            for k, c, _, y in test:
                on = ep.path == k
                x = np.interp(c, ep.t[on], (ep.fullw if m == "place" else ep.prog)[on])
                b = np.clip(np.searchsorted(edges if m == "place" else e1, x, side="right") - 1, 0,
                            (len(edges) if m == "place" else len(e1)) - 2)
                if m == "invariant":
                    b = b + (len(e1) - 1) * RIGHT_TURN[k]
                lam = np.maximum(cur[:, b].T, 1e-10) * dt
                ll[m] += (y * np.log(lam) - lam).sum(0)
        n_spk += sum(y.sum(0) for _, _, _, y in test)
    return ll, n_spk


# ------------------------------------------------------------------ Bayesian decoding

def decode(curves, centres, ep, iv, units, dt=0.02, window=4):
    """Poisson decoder with a uniform prior; counts of `window` consecutive bins summed inside each
    interval (Methods, Decoding). Returns times and decoded values."""
    t, w, y = ep.counts(iv, dt)
    y = y[:, units].astype(float)
    # a window of four holds two bins before, the bin itself and one after, cut at the borders of the
    # interval (the alignment of pynapple's convolve, checked on an impulse)
    c = np.r_[np.zeros((1, y.shape[1])), np.cumsum(y, 0)]
    first = np.searchsorted(w, w, side="left")
    last = np.searchsorted(w, w, side="right")
    i = np.arange(len(t))
    lo, hi = np.maximum(i - window // 2, first), np.minimum(i - window // 2 + window, last)
    y = c[hi] - c[lo]
    r = curves[units]
    good = np.isfinite(r).all(0)
    r = np.where(np.isfinite(r), r, 0.0)
    ll = y @ np.log(r + 1e-12) - window * dt * r.sum(0)
    ll[:, ~good] = 0.0          # an unvisited bin contributes nothing, as in pynapple's nansum
    return t, centres[np.argmax(ll, 1)]


def scored(ep, iv, t):
    """Decode times between the first and the last position sample of their movement interval, where the
    true position can be interpolated. The Methods (Decoding) interpolate it "at each decoding timestamp" and
    use "all finite sample-level errors", and interpolation in pynapple, the package they name, gives no
    value outside the samples of an interval. The variant that scores every decode time is `every_sample` of
    cross_path and place_decoding."""
    w = inside(ep.t, iv)
    s = np.flatnonzero(w >= 0)
    lo, hi = np.full(len(iv), np.inf), np.full(len(iv), -np.inf)
    np.minimum.at(lo, w[s], ep.t[s])
    np.maximum.at(hi, w[s], ep.t[s])
    k = inside(t, iv)
    return (t >= lo[k]) & (t <= hi[k])


def lap_errors(ep, k, t, err):
    """Median error of every lap of path k that has decoded samples."""
    w = inside(t, ep.laps[k])
    return np.array([np.median(err[w == i]) for i in range(len(ep.laps[k])) if (w == i).any()])


TRANSFERS = {"same turn": [(CL, RC), (RC, CL), (CR, LC), (LC, CR)],
             "opposite turn, same arm": [(CL, LC), (LC, CL), (CR, RC), (RC, CR)],
             "same type, other arm": [(CL, CR), (CR, CL), (LC, RC), (RC, LC)]}


def cross_path(rat, ep, units, transfers=TRANSFERS, every_sample=False):
    """Error of decoding progression on one path from tuning on another, over path length. With
    `every_sample`, decode times beyond the position samples of a bout count too (nearest true value)."""
    edges = rat.edges()
    cen = (edges[1:] + edges[:-1]) / 2
    cur = [ep.tuning(ep.runs(k), ep.prog, edges) for k in range(4)]
    out = {}
    for name, pairs in transfers.items():
        for src, dst in pairs:
            t, d = decode(cur[src], cen, ep, ep.runs(dst), units)
            on = ep.path == dst
            err = np.abs(d - np.interp(t, ep.t[on], ep.prog[on]))
            if not every_sample:
                ok = scored(ep, ep.runs(dst), t)
                t, err = t[ok], err[ok]
            out[name, src, dst] = (err, lap_errors(ep, dst, t, err))
    return out


def place_decoding(rat, ep, units, lap_fold, n_folds=5, every_sample=False):
    """Path-specific place decoding: four paths laid end to end, both directions of an arm measured from
    the centre, error over path length (Methods, Path-specific place decoding; code)."""
    L = rat.L
    pos = np.where(np.isin(ep.path, (LC, RC)), 1 - ep.prog, ep.prog) * L + ep.path * L
    pos[ep.path < 0] = np.nan
    edges = np.arange(0, 4 * L + 4, 4.0)
    cen = (edges[1:] + edges[:-1]) / 2
    err, laps = [], {k: [] for k in range(4)}
    for f in range(n_folds):
        tr = np.concatenate([ep.runs(k, lap_fold[k] != f) for k in range(4)])
        tr = tr[np.argsort(tr[:, 0])]
        cur = ep.tuning(tr, pos, edges)
        for k in range(4):
            iv = ep.runs(k, lap_fold[k] == f)
            if not len(iv):
                continue
            t, d = decode(cur, cen, ep, iv, units)
            on = ep.path == k
            e = np.abs(d - np.interp(t, ep.t[on], pos[on])) / L
            if not every_sample:
                ok = scored(ep, iv, t)
                t, e = t[ok], e[ok]
            err.append(e)
            laps[k].append(lap_errors(ep, k, t, e))
    return np.concatenate(err), {k: np.concatenate(v) for k, v in laps.items()}


def median_permutation(groups_a, groups_b, rng, n=100_000, chunk=5000):
    """Two-sided permutation test of median(a) - median(b), labels exchanged within target path (Methods,
    Statistical test). groups_*: {target path: lap medians}. Returns the difference and p."""
    keys = sorted(set(groups_a) | set(groups_b))
    a = [np.asarray(groups_a[k]) for k in keys]
    b = [np.asarray(groups_b[k]) for k in keys]
    obs = np.median(np.concatenate(a)) - np.median(np.concatenate(b))
    hits = 0
    for i in range(0, n, chunk):
        m = min(chunk, n - i)
        pa, pb = [], []
        for x, y in zip(a, b):
            z = np.concatenate([x, y])
            p = z[np.argsort(rng.random((m, len(z))), axis=1)]
            pa.append(p[:, :len(x)]); pb.append(p[:, len(x):])
        d = np.median(np.concatenate(pa, 1), 1) - np.median(np.concatenate(pb, 1), 1)
        hits += int((np.abs(d) >= abs(obs) - 1e-12).sum())
    return obs, (hits + 1) / (n + 1)


# ------------------------------------------------------------------ cross-validated PCA

def cv_pca(rat, units, rng, n_folds=4):
    """Participation ratio of the cross-validated spectrum in light and dark (Methods, Signal
    dimensionality from cross-validated PCA)."""
    edges = np.arange(0, rat.L + 4, 4.0)
    maps, occ = {}, {}
    for c in ("light", "dark"):
        ep = rat.ep[c]
        val = np.where(np.isin(ep.path, (LC, RC)), 1 - ep.prog, ep.prog) * rat.L
        fold = [folds_of(len(l), n_folds, rng) for l in ep.laps]
        dt = np.median(np.diff(ep.t))
        for f in range(n_folds):
            m, o = [], []
            for k in range(4):
                iv = ep.runs(k, fold[k] == f)
                m.append(ep.tuning(iv, val, edges)[units])
                o.append(np.histogram(val[inside(ep.t, iv) >= 0], edges)[0] * dt)
            maps[c, f], occ[c, f] = np.concatenate(m, 1), np.concatenate(o)
    keep = np.min(list(occ.values()), 0) >= 0.01
    pr, spec = {}, {}
    for c in ("light", "dark"):
        s = []
        for f in range(n_folds):
            tr = np.mean([np.nan_to_num(maps[c, g][:, keep]) for g in range(n_folds) if g != f], 0)
            te = np.nan_to_num(maps[c, f][:, keep])
            sd = tr.std(1, keepdims=True)
            sd[sd < 1e-6] = 1.0
            tr, te = (tr - tr.mean(1, keepdims=True)) / sd, (te - te.mean(1, keepdims=True)) / sd
            U = np.linalg.svd(tr, full_matrices=False)[0]
            s.append(((U.T @ tr) * (U.T @ te)).mean(1))
        s = np.maximum(np.mean(s, 0), 0)
        spec[c], pr[c] = s, s.sum() ** 2 / (s**2).sum()
    return pr, spec, int(keep.sum())


# ------------------------------------------------------------------ motor variables

def heading(ep):
    d = ep.head - ep.body
    return np.unwrap(np.arctan2(d[:, 1], d[:, 0]))


def motor_samples(ep):
    """Motor variables at the position samples (Methods, Motor variables)."""
    hd = heading(ep)
    v = np.gradient(hd, ep.t)
    return {"speed": ep.speed, "acceleration": np.gradient(ep.speed, ep.t),
            "head direction": np.degrees(np.arctan2(np.sin(hd), np.cos(hd))),
            "signed head angular velocity": np.degrees(v),
            "head angular acceleration": np.degrees(np.gradient(v, ep.t)),
            "absolute head angular speed": np.degrees(np.abs(v))}


# ------------------------------------------------------------------ ridge Poisson GLMs with a spline of progression

def bspline(x, n, order=4):
    """n B-splines of the given order on [0, 1], evenly spaced knots, clamped ends (as nemos BSplineEval).
    Returns, per row, the first non-zero basis function and the `order` non-zero values."""
    inner = np.linspace(0, 1, n - order + 2)
    kn = np.r_[[0.0] * (order - 1), inner, [1.0] * (order - 1)]
    x = np.clip(x, 0, 1)
    s = np.clip(np.searchsorted(inner, x, side="right") - 1, 0, n - order) + order - 1
    B = np.zeros((len(x), order))
    B[:, 0] = 1
    for d in range(1, order):
        saved = np.zeros(len(x))
        for r in range(d):
            hi, lo = kn[s + r + 1], kn[s + 1 - d + r]
            tmp = B[:, r] / (hi - lo)
            B[:, r] = saved + (hi - x) * tmp
            saved = (x - lo) * tmp
        B[:, d] = saved
    return s - order + 1, B


@nb.njit(cache=True, fastmath=True)
def _value(eta, m, y, w, ridge, free, T, P):
    """Objective at eta; leaves exp(eta) in m."""
    for t in range(T):
        m[t] = np.exp(eta[t])
    v = 0.0
    for t in range(T):
        v += m[t] - y[t] * eta[t]
    v /= T
    p = 0.0
    for i in range(P):
        if i != free:
            p += w[i] * w[i]
    return v + 0.5 * ridge * p


@nb.njit(cache=True, fastmath=True)
def _fit_one(s, B, D, y, K, ridge, w, tol, max_iter):
    """Newton's method on mean(exp(eta) - y eta) + ridge/2 |w|^2. Weights are K spline weights then the
    dense columns, of which the first is the unpenalized intercept."""
    T, q = D.shape
    P = K + q
    eta = np.empty(T)
    new = np.empty(T)
    mu, mu_new = np.empty(T), np.empty(T)
    Ab = np.empty((K, 4))
    C = np.empty((K, q + 1))
    S = np.empty((q, q + 1))
    done = False
    it = 0
    for t in range(T):
        e = 0.0
        if K:
            for i in range(4):
                e += B[t, i] * w[s[t] + i]
        for j in range(q):
            e += D[t, j] * w[K + j]
        eta[t] = min(e, 20.0)
    val = _value(eta, mu, y, w, ridge, K, T, P)
    while it < max_iter:
        it += 1
        Ab[:] = 0.0; C[:] = 0.0; S[:] = 0.0
        for t in range(T):
            m = mu[t]
            g = m - y[t]
            if K:
                o = s[t]
                for i in range(4):
                    mb = m * B[t, i]
                    for k in range(i + 1):
                        Ab[o + i, i - k] += mb * B[t, k]
                    for j in range(q):
                        C[o + i, j] += mb * D[t, j]
                    C[o + i, q] += g * B[t, i]
            for j in range(q):
                md = m * D[t, j]
                for k in range(j + 1):
                    S[j, k] += md * D[t, k]
                S[j, q] += g * D[t, j]
        Ab /= T; C /= T; S /= T
        gmax = 0.0
        for i in range(K):
            Ab[i, 0] += ridge
            C[i, q] += ridge * w[i]
            gmax = max(gmax, abs(C[i, q]))
        for j in range(q):
            if j:
                S[j, j] += ridge
                S[j, q] += ridge * w[K + j]
            else:
                S[j, j] += 1e-12
            gmax = max(gmax, abs(S[j, q]))
        for j in range(q):
            for k in range(j + 1, q):
                S[j, k] = S[k, j]
        # Cholesky of the banded spline block, then the Schur complement of the dense block
        for i in range(K):
            for d in range(3, -1, -1):
                k = i - d
                if k < 0:
                    continue
                x = Ab[i, d]
                for r in range(1, 4 - d):
                    if k - r >= 0:
                        x -= Ab[i, d + r] * Ab[k, r]
                Ab[i, d] = np.sqrt(max(x, 1e-300)) if d == 0 else x / Ab[k, 0]
            for j in range(q + 1):
                x = C[i, j]
                for d in range(1, 4):
                    if i - d >= 0:
                        x -= Ab[i, d] * C[i - d, j]
                C[i, j] = x / Ab[i, 0]
        for i in range(K):
            for j in range(q):
                for k in range(q + 1):
                    S[j, k] -= C[i, j] * C[i, k]
        for j in range(q):          # Gaussian elimination, positive definite
            for k in range(j + 1, q):
                f = S[k, j] / S[j, j]
                for r in range(j, q + 1):
                    S[k, r] -= f * S[j, r]
        step = np.empty(P)
        for j in range(q - 1, -1, -1):
            x = S[j, q]
            for k in range(j + 1, q):
                x -= S[j, k] * step[K + k]
            step[K + j] = x / S[j, j]
        for i in range(K - 1, -1, -1):
            x = C[i, q]
            for j in range(q):
                x -= C[i, j] * step[K + j]
            for d in range(1, 4):
                if i + d < K:
                    x -= Ab[i + d, d] * step[i + d]
            step[i] = x / Ab[i, 0]
        a = 1.0
        ok = False
        trial = w.copy()
        for h in range(25):
            for i in range(P):
                trial[i] = w[i] - a * step[i]
            for t in range(T):
                e = 0.0
                if K:
                    for i in range(4):
                        e += B[t, i] * trial[s[t] + i]
                for j in range(q):
                    e += D[t, j] * trial[K + j]
                new[t] = min(e, 20.0)
            v = _value(new, mu_new, y, trial, ridge, K, T, P)
            if v <= val + 1e-13:
                ok = True
                break
            a *= 0.5
        if not ok:
            break
        gain = val - v
        w[:] = trial
        eta[:] = new
        mu[:] = mu_new
        val = v
        if gain < tol:
            done = True
            break
    return it, done


@nb.njit(parallel=True, cache=True)
def _fit_all(s, B, D, Y, K, ridge, W, tol, max_iter):
    N = Y.shape[1]
    its = np.zeros(N, np.int64)
    ok = np.zeros(N, np.bool_)
    for n in nb.prange(N):
        its[n], ok[n] = _fit_one(s, B, D, Y[:, n].copy(), K, ridge, W[n], tol, max_iter)
    return its, ok


class SplineGLM:
    """Ridge Poisson GLMs for many units with the objective of nemos (the paper's package): mean negative
    log likelihood plus ridge/2 times the squared weights, no penalty on the intercept. Solved with
    Newton's method to convergence. Every row has at most one active spline block."""
    fits = 0
    failed = 0

    @staticmethod
    def fit(s, B, D, Y, K, ridge, W=None, tol=1e-9, max_iter=60):
        """D's first column must be ones. Returns weights (units x (K + columns of D))."""
        Y = np.ascontiguousarray(Y, dtype=np.float64)
        if W is None:
            W = np.zeros((Y.shape[1], K + D.shape[1]))
            W[:, K] = np.log(np.maximum(Y.mean(0), 1e-6))
        else:
            W = W.copy()
        its, ok = _fit_all(s, B, np.ascontiguousarray(D), Y, K, ridge, W, tol, max_iter)
        SplineGLM.fits += len(ok)
        SplineGLM.failed += int((~ok).sum())
        return W

    @staticmethod
    def eta(s, B, D, W, K):
        e = D @ W[:, K:].T
        if K:
            for i in range(4):
                e += B[:, i, None] * W[:, s + i].T
        return e


def poisson_ll(y, lam):
    lam = np.maximum(lam, 1e-12)
    return (y * np.log(lam) - lam).sum(0)


RIDGES = (1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6)       # Claims, fig1e and fig3c


# ------------------------------------------------------------------ Fig. 1E: motor model against motor + progression

def motor_bins(rat, dt=0.05):
    """50-ms bins of the dark epoch in movement and on a path, with counts, lap and motor covariates."""
    ep = rat.ep["dark"]
    t, _, y = ep.counts(ep.span, dt)
    lap = np.full(len(t), -1)
    path = np.full(len(t), -1)
    prog = np.full(len(t), np.nan)
    for k in range(4):
        w = inside(t, ep.laps[k])
        on = w >= 0
        lap[on], path[on] = w[on], k
        p = ep.path == k
        prog[on] = np.interp(t[on], ep.t[p], ep.prog[p])
    speed = np.interp(t, ep.t, ep.speed)
    hd = np.interp(t, ep.t, heading(ep))
    vel = np.gradient(hd, t)
    X = np.c_[speed, np.gradient(speed, t), vel, np.gradient(vel, t), np.abs(vel), np.sin(hd), np.cos(hd)]
    keep = (path >= 0) & (inside(t, ep.moving) >= 0)
    return dict(y=y[keep], lap=lap[keep], path=path[keep], prog=prog[keep], X=X[keep], dt=dt)


def _motor_design(b, train, K):
    mu, sd = b["X"][train].mean(0), b["X"][train].std(0)
    sd[sd == 0] = 1
    Z = (b["X"] - mu) / sd
    right = RIGHT_TURN[b["path"]]
    if K == 0:
        return np.zeros(len(Z), int), np.zeros((len(Z), 4)), np.c_[np.ones(len(Z)), Z], 0
    s, B = bspline(b["prog"], K)
    return s + K * right, B, np.c_[np.ones(len(Z)), Z, right.astype(float)], 2 * K


def _info(b, tr, te, K, units, ridges, null, Y):
    """Held-out log likelihood per unit for each ridge, warm-started from the strongest ridge."""
    s, B, D, P = _motor_design(b, tr, K)
    W, out = None, {}
    for r in ridges:
        W = SplineGLM.fit(s[tr], B[tr], D[tr], Y[tr], P, r, W, tol=1e-7)
        out[r] = poisson_ll(Y[te], np.exp(np.minimum(SplineGLM.eta(s[te], B[te], D[te], W, P), 20)))
    return out


def motor_comparison(rat, rng, n_outer=5, n_inner=3, log=None):
    """Nested cross-validation of Methods, Comparison with motor coding. Returns, for each reading of the
    selection, the summed held-out log likelihood of both models and the spikes per unit, over the folds
    where the unit passed. The Methods ask for an odd-even correlation above 0.5 on one path or more and say
    that "the >0.5-Hz movement-rate criterion was applied to the outer training laps". Both readings take
    the rate from the training laps. "whole epoch" takes the correlation from all laps, since the Methods name
    the training laps for the rate alone; "training laps" takes it from them too. The ridge and the spatial bin are medians over the units of a reading, so each
    reading chooses its own. The folds are the same."""
    ep, b = rat.ep["dark"], motor_bins(rat)
    edges, dt = rat.edges(), b["dt"]
    bins_cm = (2, 4, 8)
    n_lap = [len(l) for l in ep.laps]
    outer = [folds_of(n, n_outer, rng) for n in n_lap]
    whole = np.nan_to_num(odd_even(ep, edges)[2], nan=-1).max(1)
    out = {q: dict(ll_motor=np.zeros(ep.n_units), ll_full=np.zeros(ep.n_units), spikes=np.zeros(ep.n_units),
                   folds=np.zeros(ep.n_units), chosen=[]) for q in ("whole epoch", "training laps")}
    lap_id = b["lap"] + 1000 * b["path"]
    for f in range(n_outer):
        of = np.concatenate([[outer[k][l] for l in range(n_lap[k])] for k in range(4)])
        ids = np.concatenate([1000 * k + np.arange(n_lap[k]) for k in range(4)])
        test_laps = ids[of == f]
        te = np.isin(lap_id, test_laps)
        tr = ~te
        # selection on the training laps: rate in the training bins, odd-even correlation on any path
        rate = b["y"][tr].mean(0) / dt
        cor = []
        for k in range(4):
            laps = np.flatnonzero(outer[k] != f)
            c = [fill(ep.tuning(ep.runs(k, laps[i::2]), ep.prog, edges)) for i in (0, 1)]
            cor.append(row_corr(*c))
        cor = np.array(cor)
        best = {"training laps": np.nan_to_num(cor, nan=-1).max(0), "whole epoch": whole}
        passed = {q: rat.v1 & (rate >= 0.5) & (best[q] >= 0.5) for q in out}
        units = np.flatnonzero(np.any(list(passed.values()), 0))
        Y = b["y"][:, units].astype(float)
        inner = {}
        for k in range(4):
            laps = np.flatnonzero(outer[k] != f)
            inner.update({1000 * k + l: g for l, g in zip(laps, folds_of(len(laps), n_inner, rng))})
        g_of = np.array([inner.get(i, -1) for i in lap_id])
        score = {}
        for K_cm in (0,) + bins_cm:
            K = 0 if K_cm == 0 else int(np.ceil(rat.L / K_cm))
            tot, null, n = {r: 0.0 for r in RIDGES}, 0.0, 0.0
            for g in range(n_inner):
                a, c = np.flatnonzero(tr & (g_of != g)), np.flatnonzero(tr & (g_of == g))
                res = _info(b, a, c, K, units, RIDGES, None, Y)
                for r in RIDGES:
                    tot[r] = tot[r] + res[r]
                null = null + poisson_ll(Y[c], np.tile(Y[a].mean(0), (len(c), 1)))
                n = n + Y[c].sum(0)
            for r in RIDGES:
                with np.errstate(divide="ignore", invalid="ignore"):
                    score[K_cm, r] = (tot[r] - null) / n / np.log(2)
        trn = np.flatnonzero(tr)
        for q, o in out.items():
            on = passed[q][units]
            med = {k: np.nanmedian(x[on]) for k, x in score.items()}
            best0 = max((k for k in med if k[0] == 0), key=med.get)
            best1 = max((k for k in med if k[0] != 0), key=med.get)
            o["chosen"].append((best0[1], best1))
            for (cm, r), name in ((best0, "ll_motor"), (best1, "ll_full")):
                K = 0 if cm == 0 else int(np.ceil(rat.L / cm))
                s, B, D, P = _motor_design(b, trn, K)
                W = SplineGLM.fit(s[trn], B[trn], D[trn], Y[trn][:, on], P, r)
                o[name][units[on]] += poisson_ll(Y[te][:, on], np.exp(np.minimum(SplineGLM.eta(s[te], B[te], D[te], W, P), 20)))
            o["spikes"][units[on]] += Y[te][:, on].sum(0)
            o["folds"][units[on]] += 1
    return out


# ------------------------------------------------------------------ Fig. 3: gain models across the stimulus swap

SWAP_FROM = {CL: (CR, 2), CR: (CL, 2), LC: (RC, 0), RC: (LC, 0)}     # Claims, fig3c


def _swap_bins(ep, k, dt=0.05):
    iv = ep.runs(k)
    t, _, y = ep.counts(iv, dt)
    on = ep.path == k
    return dict(y=y, lap=inside(t, ep.laps[k]), p=np.interp(t, ep.t[on], ep.prog[on]),
                v=np.interp(t, ep.t, ep.speed))


def _segment(p, seg):
    return np.clip(np.searchsorted(seg, p, side="right") - 1, 0, 2)


def _swap_design(kind, p, light, z, K, seg):
    s, B = bspline(p, K)
    one = np.ones(len(p))
    if kind == "independent":     # dark field, additional light field, delta, speed (code: B(1-L), B L, L)
        return s + K * (light > 0), B, np.c_[one, light, z], 2 * K
    g = np.eye(3)[_segment(p, seg)] * light[:, None]
    return s, B, np.c_[one, light, z, g], K


def swap_models(rat, units, rng, n_folds=5, dt=0.05, n_splines=(25, 40, 60), force=None):
    """Fits of the independent and the multiplicative model on dark and AB light, and the held-out log
    likelihood of every prediction on the exchanged segment of the BA epoch (Methods, Models relating
    dark and light activity). Returns {prediction: units x 4}, spikes (units x 4) and the choices.
    `force` = (splines, ridge of the independent model, ridge of the multiplicative model) skips the
    cross-validation."""
    seg = rat.segments
    data, folds = [], []
    for k in range(4):
        parts, fo = [], []
        for c, L in (("dark", 0.0), ("light", 1.0)):
            d = _swap_bins(rat.ep[c], k, dt)
            fo.append(folds_of(len(rat.ep[c].laps[k]), n_folds, rng)[d["lap"]])
            parts.append((d["y"][:, units].astype(float), d["p"], d["v"], np.full(len(d["p"]), L)))
        data.append([np.concatenate(x) for x in zip(*parts)])
        folds.append(np.concatenate(fo))

    def cv(kind, K, k):
        Y, p, v, L = data[k]
        ll, null, n = {r: 0.0 for r in RIDGES}, 0.0, 0.0
        for f in range(n_folds):
            a, c = np.flatnonzero(folds[k] != f), np.flatnonzero(folds[k] == f)
            z = (v - v[a].mean()) / v[a].std()
            s, B, D, P = _swap_design(kind, p, L, z, K, seg)
            W = None
            for r in RIDGES:
                W = SplineGLM.fit(s[a], B[a], D[a], Y[a], P, r, W, tol=1e-7)
                ll[r] = ll[r] + poisson_ll(Y[c], np.exp(np.minimum(SplineGLM.eta(s[c], B[c], D[c], W, P), 20)))
            null = null + poisson_ll(Y[c], np.tile(Y[a].mean(0), (len(c), 1)))
            n = n + Y[c].sum(0)
        with np.errstate(divide="ignore", invalid="ignore"):
            return {r: (ll[r] - null) / n / np.log(2) for r in RIDGES}

    if force is not None:
        (K, r_ind, r_mul), med = force, {}
    else:
        info = {K: [cv("independent", K, k) for k in range(4)] for K in n_splines}
        med = {(K, r): np.nanmedian(np.concatenate([info[K][k][r] for k in range(4)])) for K in n_splines for r in RIDGES}
        K, r_ind = max(med, key=med.get)
        im = [cv("multiplicative", K, k) for k in range(4)]
        med_m = {r: np.nanmedian(np.concatenate([im[k][r] for k in range(4)])) for r in RIDGES}
        r_mul = max(med_m, key=med_m.get)

    fit = []
    for k in range(4):
        Y, p, v, L = data[k]
        mu, sd = v.mean(), v.std()
        z = (v - mu) / sd
        W = {}
        for kind, r in (("independent", r_ind), ("multiplicative", r_mul)):
            s, B, D, P = _swap_design(kind, p, L, z, K, seg)
            W[kind] = SplineGLM.fit(s, B, D, Y, P, r)
        fit.append((W, mu, sd))

    out = {m: np.full((len(units), 4), np.nan) for m in
           ("multiplicative", "multiplicative, no delta", "independent", "independent, delta moved", "additive")}
    spikes = np.zeros((len(units), 4))
    floored = np.zeros((len(units), 4))
    for k in range(4):
        src, g = SWAP_FROM[k]
        d = _swap_bins(rat.ep["swap"], k, dt)
        on = _segment(d["p"], seg) == g
        Y, p = d["y"][on][:, units].astype(float), d["p"][on]
        (Wt, mu, sd), (Ws, _, _) = fit[k], fit[src]
        z = ((d["v"][on] - mu) / sd)[:, None]
        s, B = bspline(p, K)
        def field(W, off):
            return sum(B[:, i, None] * W[:, s + off + i].T for i in range(4))
        I, J, M, N = Wt["independent"], Ws["independent"], Wt["multiplicative"], Ws["multiplicative"]
        c = 2 * K
        lam = {}
        # columns after the spline: intercept, delta, speed(, three segment gains)
        lam["independent"] = np.exp(I[:, c] + I[:, c + 1] + z * I[:, c + 2] + field(J, K))
        lam["independent, delta moved"] = np.exp(I[:, c] + J[:, c + 1] + z * I[:, c + 2] + field(J, K))
        base = M[:, K] + z * M[:, K + 2] + field(M, 0)
        lam["multiplicative"] = np.exp(base + N[:, K + 1] + N[:, K + 3 + g])
        lam["multiplicative, no delta"] = np.exp(base + M[:, K + 1] + N[:, K + 3 + g])
        add = (np.exp(I[:, c] + z * I[:, c + 2] + field(I, 0))
               + np.exp(J[:, c] + J[:, c + 1] + field(J, K)) - np.exp(J[:, c] + field(J, 0)))
        floored[:, k] = (add <= 1e-12).sum(0)
        lam["additive"] = np.maximum(add, 1e-12)
        for m in lam:
            out[m][:, k] = poisson_ll(Y, lam[m])
        spikes[:, k] = Y.sum(0)
    return dict(ll=out, spikes=spikes, floored=floored, choice=(K, r_ind, r_mul), cv=med)


def empirical_additive(rat, units, dt=0.05):
    """The code's additive prediction for its fig. S6C count: target dark + source light - source dark
    from tuning curves in 4-cm bins, empty bins interpolated, Gaussian smoothing of 1 bin."""
    edges = rat.edges()
    cur = {c: smooth(fill(path_tuning(rat.ep[c], edges)[units]), 1) for c in ("dark", "light")}
    out = np.full((len(units), 4), np.nan)
    for k in range(4):
        src, g = SWAP_FROM[k]
        d = _swap_bins(rat.ep["swap"], k, dt)
        on = _segment(d["p"], rat.segments) == g
        r = np.maximum(cur["dark"][:, k] + cur["light"][:, src] - cur["dark"][:, src], 1e-10)
        b = np.clip(np.searchsorted(edges, d["p"][on], side="right") - 1, 0, len(edges) - 2)
        lam = np.maximum(r[:, b].T * dt, 1e-10)
        y = d["y"][on][:, units]
        out[:, k] = (y * np.log(lam) - lam).sum(0)
    return out


def log_factorials(rat, units, dt=0.05):
    """Sum of log(count!) on the exchanged segment of the BA epoch, units x 4: the constant that the authors'
    deposited log likelihoods contain and poisson_ll leaves out."""
    out = np.zeros((len(units), 4))
    for k in range(4):
        d = _swap_bins(rat.ep["swap"], k, dt)
        on = _segment(d["p"], rat.segments) == SWAP_FROM[k][1]
        out[:, k] = gammaln(d["y"][on][:, units] + 1).sum(0)
    return out


# ------------------------------------------------------------------ ripples

def isolated(starts, window=0.2):
    """Ripples whose onset is at least `window` from both neighbours (Claims, fig4d)."""
    d = np.diff(starts)
    return np.r_[True, d >= window] & np.r_[d >= window, True]


def counts_after(ep, starts, a, b):
    """Spikes of every unit in [start + a, start + b): events x units."""
    out = np.zeros((len(starts), ep.n_units))
    lo, hi = np.searchsorted(ep.st, starts + a), np.searchsorted(ep.st, starts + b)
    for i, (x, y) in enumerate(zip(lo, hi)):
        out[i] = np.bincount(ep.su[x:y], minlength=ep.n_units)
    return out


def ridge_poisson(X, Y, ridge=0.1, tol=1e-6, max_iter=2000):
    """Ridge Poisson regression of many responses on one design, with an unpenalized intercept (same
    objective as SplineGLM). Fixed-curvature Newton steps in the eigenbasis of X'X, with step control.
    Returns weights, intercepts and the largest remaining gradient."""
    T = len(X)
    U, sv, Vt = np.linalg.svd(X - X.mean(0), full_matrices=False)
    keep = sv > 1e-9 * max(sv.max(), 1e-30)
    Vt, xm = Vt[keep], X.mean(0)
    Z = (X - xm) @ Vt.T
    lam = sv[keep] ** 2 / T
    mu = np.maximum(Y.mean(0), 1e-8)
    W, b = np.zeros((Z.shape[1], Y.shape[1])), np.log(mu)
    eta = np.tile(b, (T, 1))
    act = np.arange(Y.shape[1])
    step = np.ones(Y.shape[1])

    def value(e, w, j):
        return (np.exp(e) - Y[:, j] * e).mean(0) + 0.5 * ridge * (w**2).sum(0)

    val = value(eta, W, act)
    worst = np.zeros(Y.shape[1])
    for _ in range(max_iter):
        m = np.exp(eta[:, act])
        r = m - Y[:, act]
        G = Z.T @ r / T + ridge * W[:, act]
        g0 = r.mean(0)
        worst[act] = np.maximum(np.abs(G).max(0), np.abs(g0))
        go = worst[act] > tol
        if not go.any():
            break
        act, m, G, g0 = act[go], m[:, go], G[:, go], g0[go]
        mb = m.mean(0)
        dW, db = G / (lam[:, None] * mb + ridge), g0 / mb
        for _ in range(12):
            Wn, bn = W[:, act] - step[act] * dW, b[act] - step[act] * db
            en = Z @ Wn + bn
            vn = value(en, Wn, act)
            bad = vn > val[act] + 1e-13
            if not bad.any():
                break
            step[act[bad]] *= 0.5
        W[:, act], b[act], eta[:, act], val[act] = Wn, bn, en, vn
        step[act] = np.minimum(step[act] * 1.1, 1.0)
    return Vt.T @ W, b - xm @ (Vt.T @ W), worst


def deviance_explained(Y, lam, null):
    """1 - deviance(model) / deviance(null), against the training mean."""
    lam, null = np.maximum(lam, 1e-12), np.maximum(null, 1e-12)
    ylogy = np.where(Y > 0, Y * np.log(np.where(Y > 0, Y, 1)), 0.0)
    sat = (ylogy - Y).sum(0)
    a, b = (Y * np.log(lam) - lam).sum(0), (Y * np.log(null) - null).sum(0)
    with np.errstate(divide="ignore", invalid="ignore"):
        return (a - b) / (sat - b)


def ripple_glm(C, V, rng, n_shuffles=100, n_folds=5, ridge=0.1, mean_only=False):
    """Cross-validated deviance explained of every V1 unit from the CA1 counts, observed and with the
    training responses permuted (Methods, Predicting V1 from CA1 activity during ripples)."""
    folds = np.array_split(np.arange(len(C)), n_folds)
    n = V.shape[1]
    obs, sh, worst = [], [], 0.0
    for te in folds:
        tr = np.setdiff1d(np.arange(len(C)), te)
        X = C.mean(1, keepdims=True) if mean_only else C
        mu, sd = X[tr].mean(0), X[tr].std(0)
        ok = sd > 1e-6
        Z = np.clip((X[:, ok] - mu[ok]) / (sd[ok] + 1e-8) / np.sqrt(ok.sum()), -10, 10)
        Y = V[tr]
        stack = [Y]
        if n_shuffles:
            for _ in range(n_shuffles):
                stack.append(np.take_along_axis(Y, np.argsort(rng.random(Y.shape), 0), 0))
        W, b, w = ridge_poisson(Z[tr], np.concatenate(stack, 1), ridge)
        worst = max(worst, w.max())
        lam = np.exp(np.minimum(Z[te] @ W + b, 20))
        reps = n_shuffles + 1
        d = deviance_explained(np.tile(V[te], (1, reps)), lam, np.tile(Y.mean(0), reps)).reshape(reps, n)
        obs.append(d[0]); sh.append(d[1:])
    # a unit with no spikes in a test fold has no deviance there and is averaged over the others
    return np.nanmean(obs, 0), (np.nanmean(sh, 0) if n_shuffles else None), worst


def ripple_orders(T, kind, rng, n=100, block=10, least=5):
    """Orders of T ripples, for controls of the shuffle test that the paper does not have. "shuffled": any
    order. "blocks": shuffled within runs of `block` consecutive ripples, so that changes slower than a run
    stay. "circular": the series moved along by at least `least` ripples either way, up to n different moves,
    so that the whole time course of a unit stays. The sizes are choices, and other blocks are shown."""
    if kind == "circular":
        moves = np.arange(least, T - least + 1)
        moves = rng.permutation(moves)[:n]
        return [(np.arange(T) + m) % T for m in moves]
    size = T if kind == "shuffled" else block
    run = np.arange(T) // size
    return [np.lexsort((rng.random(T), run)) for _ in range(n)]


def ripple_reordered(C, V, orders, n_folds=5, ridge=0.1):
    """Deviance explained of V1 responses put in each of `orders`, orders x units. One order holds for all
    folds and for the held-out ripples too, where the paper's test draws a new one in every fold and leaves
    the held-out responses as they were. The rest is as in ripple_glm."""
    Y = np.stack([V[o] for o in orders], 2).reshape(len(V), -1)
    d = ripple_glm(C, Y, None, 0, n_folds, ridge)[0]
    return d.reshape(V.shape[1], len(orders)).T


def upper_p(obs, null):
    return ((null >= obs).sum(0) + 1) / (len(null) + 1)


# ------------------------------------------------------------------ mixed models with a random animal intercept

def mixed_slope(Z, X, group, n_iter=60):
    """Slope of the maximum-likelihood linear mixed model z = b0 + b1 x + animal intercept + e for each
    column of Z and X (either may have one column). With X None, the intercept of z = b0 + animal + e.
    The likelihood is profiled over the ratio of animal to residual variance (golden section on its log)."""
    Z = np.asarray(Z, float); Z = Z[:, None] if Z.ndim == 1 else Z
    N = len(Z)
    gs = np.unique(group)
    n = np.array([(group == g).sum() for g in gs], float)
    agg = lambda A: np.array([A[group == g].sum(0) for g in gs])
    if X is not None:
        X = np.asarray(X, float); X = X[:, None] if X.ndim == 1 else X
        sx, sxx, sxz = agg(X), (X**2).sum(0), (X * Z).sum(0)
    sz, szz = agg(Z), (Z**2).sum(0)

    def solve(lt):
        th = np.exp(lt)
        c = th / (1 + n[:, None] * th)
        A00 = N - (c * n[:, None] ** 2).sum(0)
        b0 = sz.sum(0) - (c * n[:, None] * sz).sum(0)
        zz = szz - (c * sz**2).sum(0)
        if X is None:
            slope = b0 / A00
            rss = zz - b0**2 / A00
        else:
            A01 = sx.sum(0) - (c * n[:, None] * sx).sum(0)
            A11 = sxx - (c * sx**2).sum(0)
            b1 = sxz - (c * sx * sz).sum(0)
            det = A00 * A11 - A01**2
            slope = (A00 * b1 - A01 * b0) / det
            icpt = (A11 * b0 - A01 * b1) / det
            rss = zz - slope * b1 - icpt * b0
        return slope, N * np.log(rss) + np.log1p(n[:, None] * th).sum(0)

    m = max(Z.shape[1], 1 if X is None else X.shape[1])
    # coarse grid, then golden section around the best cell; theta near 0 is the pooled model
    grid = np.linspace(-16, 8, 25)
    vals = np.array([solve(np.full(m, g))[1] for g in grid])
    k = np.argmin(vals, 0)
    lo, hi = grid[np.maximum(k - 1, 0)], grid[np.minimum(k + 1, len(grid) - 1)]
    r = (np.sqrt(5) - 1) / 2
    c, d = hi - r * (hi - lo), lo + r * (hi - lo)
    fc, fd = solve(c)[1], solve(d)[1]
    for _ in range(n_iter // 2):
        left = fc < fd
        hi, lo = np.where(left, d, hi), np.where(left, lo, c)
        c, d = hi - r * (hi - lo), lo + r * (hi - lo)
        fc, fd = solve(c)[1], solve(d)[1]
    return solve((lo + hi) / 2)[0]


def mixed_permutation(z, x, group, rng, n=100_000, shuffle="x", chunk=5000):
    """Two-sided permutation p of the mixed-model slope, one variable shuffled within animal."""
    z, x = np.asarray(z, float), np.asarray(x, float)
    obs = mixed_slope(z, x, group)[0]
    base = x if shuffle == "x" else z
    hits = 0
    idx = [np.flatnonzero(group == g) for g in np.unique(group)]
    for i in range(0, n, chunk):
        m = min(chunk, n - i)
        P = np.empty((len(z), m))
        for j in idx:
            P[j] = base[j][np.argsort(rng.random((m, len(j))), 1)].T
        s = mixed_slope(z, P, group) if shuffle == "x" else mixed_slope(P, x, group)
        hits += int((np.abs(s) >= abs(obs) - 1e-12).sum())
    return obs, (hits + 1) / (n + 1)


def mixed_signflip(d, group, rng, n=100_000, chunk=5000):
    """One-sided p of the mixed-model intercept of paired differences, labels exchanged within unit."""
    obs = mixed_slope(d, None, group)[0]
    hits = 0
    for i in range(0, n, chunk):
        m = min(chunk, n - i)
        s = mixed_slope(d[:, None] * (rng.integers(0, 2, (len(d), m)) * 2 - 1), None, group)
        hits += int((s >= obs - 1e-12).sum())
    return obs, (hits + 1) / (n + 1)


# ------------------------------------------------------------------ cross-correlograms

def ripple_xcorr(ep, iv, ref, tgt, width=0.005, reach=0.5):
    """V1 rate around CA1 spikes within ripples over the V1 mean rate in ripples (Methods, CA1-V1
    cross-correlograms): lags, array ref x tgt x lags."""
    on = inside(ep.st, iv) >= 0
    t, u = ep.st[on], ep.su[on]
    dur = np.diff(iv, axis=1).sum()
    half = int(round(reach / width))
    lags = np.arange(-half, half + 1) * width
    out = np.zeros((len(ref), len(tgt), len(lags)))
    col = np.full(ep.n_units, -1)
    col[tgt] = np.arange(len(tgt))
    keep = col[u] >= 0
    tt, tc = t[keep], col[u[keep]]
    for i, r in enumerate(ref):
        a = t[u == r]
        lo, hi = np.searchsorted(tt, a - reach - width / 2), np.searchsorted(tt, a + reach + width / 2)
        for x, l, h in zip(a, lo, hi):
            b = np.floor((tt[l:h] - x) / width + 0.5).astype(int) + half
            ok = (b >= 0) & (b < len(lags))
            np.add.at(out[i], (tc[l:h][ok], b[ok]), 1)
        out[i] /= len(a) * width
    rate = np.bincount(tc, minlength=len(tgt)) / dur
    return lags, out / rate[None, :, None]


def moved_between_ripples(ep, iv, units, rng):
    """The epoch with the spikes of every unit of `units` in ripples dealt to other ripples, by a random order of
    the ripples drawn for each unit, at the same fraction of the ripple. Each unit keeps its spike count
    in ripples and loses its relation to any other unit. Spikes outside ripples are left out."""
    w = inside(ep.st, iv)
    on = w >= 0
    t, u, w = ep.st[on].copy(), ep.su[on], w[on]
    dur = iv[:, 1] - iv[:, 0]
    for i in units:
        k = np.flatnonzero(u == i)
        to = rng.permutation(len(iv))[w[k]]
        t[k] = iv[to, 0] + (t[k] - iv[w[k], 0]) / dur[w[k]] * dur[to]
    e = Epoch.__new__(Epoch)
    e.__dict__.update(ep.__dict__)
    o = np.argsort(t, kind="stable")
    e.st, e.su = t[o], u[o]
    return e


def three_bin_peaks(lags, X, reach=None):
    """Peaks of cross-correlograms: with `reach` None, the mean of the highest bin and its two neighbours
    over all lags (the code's ranking of CA1 units); else the largest three-bin mean within `reach` s."""
    if reach is None:
        k = X.argmax(2)
        return np.mean([np.take_along_axis(X, np.clip(k + d, 0, X.shape[2] - 1)[..., None], 2)[..., 0]
                        for d in (-1, 0, 1)], 0)
    m = (X[:, :, :-2] + X[:, :, 1:-1] + X[:, :, 2:]) / 3
    return m[:, :, np.abs(lags[1:-1]) <= reach + 1e-9].max(2)


# ------------------------------------------------------------------ checks

def shifted_place_error(ep, shift, full_length):
    """Median error (cm) of decoding position on the whole maze, one map for both running directions,
    from odd to even laps, with all spikes moved by `shift` s. If spikes and video share a clock the
    error is lowest near zero, because an offset moves the maps of the two directions apart."""
    e = Epoch.__new__(Epoch)
    e.__dict__.update(ep.__dict__)
    e.st = ep.st + shift
    edges = np.arange(0, full_length + 4, 4.0)
    tr = np.concatenate([e.runs(k, slice(0, None, 2)) for k in range(4)])
    cur = e.tuning(tr[np.argsort(tr[:, 0])], e.fullw, edges)
    err = []
    for k in range(4):
        t, d = decode(cur, (edges[1:] + edges[:-1]) / 2, e, e.runs(k, slice(1, None, 2)), np.arange(e.n_units))
        on = e.path == k
        err.append(np.abs(d - np.interp(t, e.t[on], e.fullw[on])))
    return np.median(np.concatenate(err))


def mains_locking(ep, units, window=4.0, hz=60.0):
    """Power of each unit's spike train at `hz` over the median power 1 to 4 Hz away on either side, from
    windows of `window` s. Without locking to the mains it is near 1."""
    f = np.r_[hz - np.arange(4, 0.9, -0.5), hz - 0.25, hz, hz + 0.25, hz + np.arange(1, 4.1, 0.5)]
    col = np.full(ep.n_units, -1)
    col[units] = np.arange(len(units))
    on = col[ep.su] >= 0
    t, m = ep.st[on] - ep.span[0, 0], len(units)
    w = (t // window).astype(int)
    n = w.max() + 1
    cell = col[ep.su[on]] * n + w
    count = np.bincount(col[ep.su[on]], minlength=m)
    power = []
    for q in f:
        a = 2 * np.pi * q * t
        z = np.bincount(cell, np.cos(a), m * n) ** 2 + np.bincount(cell, np.sin(a), m * n) ** 2
        power.append(z.reshape(m, n).sum(1) / np.maximum(count, 1))
    power = np.array(power)
    at = np.abs(f - hz) < 0.5
    return power[at].max(0) / np.median(power[~at], 0)


def shared_spikes(a, b, tol=1e-4):
    """Fraction of the spikes of b with a spike of a within `tol` s, and with an identical time."""
    j = np.clip(np.searchsorted(a, b), 1, len(a) - 1)
    d = np.minimum(np.abs(a[j] - b), np.abs(a[j - 1] - b))
    return (d <= tol).mean(), (d == 0).mean()


def coincident_pairs(ep, tol=1e-4, least=100):
    """Fraction of the smaller unit's spikes that coincide with the other unit's, for every pair."""
    n = ep.n_units
    C = np.zeros((n, n), int)
    for k in range(1, 100):
        ok = ep.st[k:] - ep.st[:-k] <= tol
        if not ok.any():
            break
        a, b = ep.su[:-k][ok], ep.su[k:][ok]
        np.add.at(C, (np.minimum(a, b), np.maximum(a, b)), 1)
    size = np.bincount(ep.su, minlength=n)
    small = np.minimum.outer(size, size)
    np.fill_diagonal(C, 0)
    return np.where(small >= least, C / np.maximum(small, 1), 0.0), size


# ------------------------------------------------------------------ the authors' results in the same dandiset

# Small files next to the sessions hold tables of the authors' own analysis (scratch group). They are
# used only as cross-checks. The names are the object ids in the asset paths of the pinned version.
DEPOSITED = {
    "decoding_dark": {"L12": "obj-15tqe2h", "L14": "obj-sfl589", "L15": "obj-13pcuo8", "L19": "obj-kzg82z"},
    "decoding_light": {"L12": "obj-jlziec", "L14": "obj-24stu4", "L15": "obj-l4gpz4", "L19": "obj-1n5tb7r"},
    "swap_glm": {"L12": "obj-1ktn6j5", "L14": "obj-113g8yd", "L15": "obj-1sa9e2t", "L19": "obj-152jc52"},
    "motor_encoding": {"L12": "obj-1gyxetw", "L14": "obj-dz13xr", "L15": "obj-ktdfj3", "L19": "obj-db3d2k"},
    "dpp_encoding": {"L12": "obj-159s9k0", "L14": "obj-1nwn548", "L15": "obj-1ygegcl", "L19": "obj-1lnmb10"},
    "ripple_glm": {"L12": "obj-1yub50s", "L14": "obj-8mtdam", "L15": "obj-dmc4lu", "L19": "obj-1oomszq"},
}


def deposited(rat, table, assets=None):
    name = DEPOSITED[table][rat]
    hit = [a for a in (assets or _assets()) if a["path"].startswith(f"sub-{rat}/") and name in a["path"]]
    assert len(hit) == 1
    return open_asset(hit[0]["asset_id"])["scratch"]
