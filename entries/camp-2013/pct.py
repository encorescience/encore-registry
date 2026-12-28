"""Loading and measures for the Spike2 recordings of de Camp (2013), figshare 695021, version 5.

Where each parameter comes from:

- SON format: the files are Spike2 32-bit `.smr` files. They are read into memory and parsed here (block
  chains, waveform, marker and text channels), as the common readers need a file on disk.
- Filter: "high pass 220 Hz, transition gap 150 Hz, in most cases" (Methods, Spike sorting and statistics);
  100 Hz and 50 for n90127le and n90127ri (legends of Figures 6 and 7). Spike2 left the author's own filtered
  channel in every file as a deleted channel; it is used for the other recordings.
- Threshold: "a continuous threshold" (Methods), with no value in the text. Figure 6C prints 1.32 (n90127le)
  and Figure 7F prints 2.14 (n90127ri) on the threshold line; these are used. ASSUMPTION for the others: the
  deepest valley of the histogram of peak heights, between the noise and the spikes.
- Waveform window: 1 ms before to 1 ms after the peak. The one stored sort (deleted channel nw-2 of n80117li)
  has 10 samples at 5000 Hz with 5 before the trigger, which is this window.
- Principal components: three (Methods; legend of Figure 4). Waveforms are shifted to their interpolated peak
  first, a standard step that removes sampling jitter.
- Clusters: the method is not given. ASSUMPTION: k-means on the three components, the nearest counterpart of
  template matching (each spike goes to the nearest mean shape). Variants: normal mixtures (Spike2's other
  clustering method) and k-means on the peak-to-trough height alone.
  k-means stops in local optima, and n90122ri and n80108 have several whose costs differ by less than 0.1%. With the
  usual 10 starts the one reached depends on the seed and on rounding, so on the machine. `sort` therefore runs 1000
  starts to full convergence (tolerance 0) and keeps the lowest cost. The notebook compares five seeds.
- Equal peaks: see `peaks`; the notebook judges every claim under other orders too.
- Labelled spikes: Figures 6C and 7F draw 28 spikes with the unit the author gave each, and Figure 11C draws 25
  of the single neuron. `figure_trace` finds them in the recordings by their intervals. They say how near a sort
  is to the author's, and check the voltage scale against the scale bars.
- Spike counts implied by Table 1 (`implied_counts`): under reading s1 Rho depends on the counts alone, so the
  printed values give the counts, and a printed p gives the length of the longest list. Used by `tuned`, a
  variant only.
- "Only separated scatterplots in the 3D space have been used as different units" (Methods): `separation`.
  ASSUMPTION: two clusters are separated when the density along their discriminant axis falls between them to
  less than half of the lower peak. The notebook shows on synthetic clusters how far apart they must be.
- Unit numbers: rows of Figure 5 matched by time course (claims file, opening comment, b): `FIG5`.
- 1 s bins from the start of the recording, Spearman's Rho, readings s1 and s2, the 0.15 limit, windows r1 and
  r2: the claims file, opening comment.
"""
import hashlib
import itertools
import struct
import warnings
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
from scipy import ndimage, optimize, signal, stats
from sklearn.cluster import KMeans
from sklearn.mixture import GaussianMixture

ARTICLE, VERSION = "695021", "5"
API = f"https://api.figshare.com/v2/articles/{ARTICLE}/versions/{VERSION}"
FILES = "https://ndownloader.figshare.com/files/"

# file, number of units in Figure 5 (n80117li: Figure 11), printed threshold (mV) or None
RECORDINGS = {
    "N90127ble": ("n90127bli.smr", 2, None), "N90122bri": ("n90122bre.smr", 2, None),
    "N90127le": ("n90127li.smr", 2, 1.32), "N90122ri": ("n90122re.smr", 3, None),
    "N90120ri": ("n90120re.smr", 4, None), "N90127ri": ("n90127re.smr", 5, 2.14),
    "N80108ri": ("n80108repre.smr", 5, None), "single": ("n80117li.smr", 2, None)}
COUPLED = [r for r in RECORDINGS if r != "single"]

# The rows of Figure 5, read by eye from the colour maps: for u1, u2, ... stretches (from s, to s, about Hz); 0 Hz
# elsewhere. Coarse, and used only to number the clusters and to say how near a sort is to the paper's.
FIG5 = {
    "N90127ble": [[(0, 12, 8), (12, 50, 32), (50, 155, 22), (155, 185, 8)], [(0, 12, 35), (160, 225, 25)]],
    "N90122bri": [[(0, 6, 60), (6, 45, 12), (369, 381, 60)], [(6, 369, 38)]],
    "N90127le": [[(0, 75, 8), (80, 86, 38), (98, 103, 35), (103, 184, 14)],
                 [(35, 85, 20), (87, 95, 60), (97, 130, 42), (130, 184, 60)]],
    "N90122ri": [[(36, 39, 20), (101, 104, 20), (435, 458, 15)], [(0, 5, 12), (68, 71, 15), (385, 435, 12)],
                 [(300, 392, 5)]],
    "N90120ri": [[(0, 25, 18), (25, 65, 32), (65, 80, 10)], [(0, 20, 18), (20, 45, 8)],
                 [(45, 65, 15), (65, 110, 38), (110, 165, 30), (165, 210, 20)], [(65, 165, 13), (165, 210, 22)]],
    "N90127ri": [[(0, 5, 20), (30, 35, 32), (50, 58, 15), (93, 95, 20)],
                 [(7, 15, 28), (32, 60, 10), (65, 71, 20), (79, 85, 22), (90, 96, 15)],
                 [(24, 27, 15), (58, 66, 15), (95, 132, 16)], [(15, 22, 14), (28, 29, 15)],
                 [(9, 14, 8), (25, 28, 18), (85, 136, 4)]],
    "N80108ri": [[(0, 300, 9), (300, 360, 13), (360, 546, 8)], [(0, 100, 4), (100, 546, 2)],
                 [(30, 125, 7), (125, 250, 5), (250, 546, 2)], [(110, 250, 8), (250, 365, 14), (365, 546, 18)],
                 [(272, 295, 6), (418, 432, 6)]]}


# --- reading ------------------------------------------------------------------

def listing():
    import json
    with fsspec.open(API) as f:
        return json.load(f)


def fetch(file_id):
    with fsspec.open(f"{FILES}{file_id}") as f:
        return f.read()


def fetch_all(meta, suffix=".smr"):
    """Every file with this suffix, in memory, its MD5 checked against the archive's."""
    files = [f for f in meta["files"] if f["name"].endswith(suffix)]
    with ThreadPoolExecutor(4) as pool:
        data = dict(zip([f["name"] for f in files], pool.map(lambda f: fetch(f["id"]), files)))
    for f in files:
        assert hashlib.md5(data[f["name"]]).hexdigest() == f["computed_md5"], f["name"]
    return data


def _pascal(b):
    return b[1:1 + b[0]].decode("latin1")


class Son:
    """A Spike2 32-bit file held in memory: live channels, and the channels deleted but still in the file."""

    def __init__(self, data):
        self.data = data
        head = struct.unpack_from("<h10s8shhhihhhhhid", data, 0)
        self.version, self.us, self.n = head[0], head[3], head[7]
        self.tick = self.us * (head[13] if self.version >= 6 else 1e-6)
        self.duration = head[12] * self.tick
        self.live, self.deleted = {}, {}
        for i in range(self.n):
            at = 512 + 140 * i
            v = struct.unpack_from("<hiiihhhhhh72sii h10sfBb", data, at)
            scale, offset, unit = struct.unpack_from("<ff6s", data, at + 124)
            c = dict(title=_pascal(v[14]), comment=_pascal(v[10]), kind=v[16], extra=v[5], scale=scale,
                     offset=offset, unit=_pascal(unit))
            if v[16]:
                self.live[i + 1] = dict(c, first=v[2], blocks=None)
            elif v[0] > 0 and v[1] > 0:
                self.deleted[i + 1] = dict(c, first=v[1], blocks=v[0])

    def blocks(self, c):
        at, k = c["first"], 0
        while at > 0 and (c["blocks"] is None or k < c["blocks"]):
            _, after, start, end, _, items = struct.unpack_from("<iiiihH", self.data, at)
            yield at + 20, start, end, items
            at, k = after, k + 1

    def wave(self, c):
        """Waveform in the channel's unit, and its sampling rate."""
        blocks = list(self.blocks(c))
        step = (blocks[0][2] - blocks[0][1]) / (blocks[0][3] - 1)
        gaps = [b[1] - a[2] for a, b in zip(blocks, blocks[1:])]
        assert all(g == step for g in gaps), "gap in the waveform"
        x = np.concatenate([np.frombuffer(self.data, "<i2", n, at) for at, _, _, n in blocks])
        return x * (c["scale"] / 6553.6) + c["offset"], 1 / (step * self.tick)

    def times(self, c, blocks=None):
        """An event channel's times (s)."""
        use = list(self.blocks(c))[:blocks]
        return np.concatenate([np.frombuffer(self.data, "<i4", n, at) for at, _, _, n in use]) * self.tick

    def marks(self, c):
        """Marker, text or sorted-spike channel: times (s), first code, extra bytes."""
        kind = np.dtype([("t", "<i4"), ("code", "u1", 4), ("extra", f"V{c['extra']}")] if c["extra"] else
                        [("t", "<i4"), ("code", "u1", 4)])
        parts = [np.frombuffer(self.data, kind, n, at) for at, _, _, n in self.blocks(c)]
        x = np.concatenate(parts) if parts else np.empty(0, kind)
        extra = [bytes(e) for e in x["extra"]] if c["extra"] else None
        return x["t"] * self.tick, x["code"][:, 0].astype(int), extra


def stimuli(son):
    """Stimulus pulses: (onset, offset, code, label). The onset is a DigMark 1 or 2, the offset the 255 after it.

    The label is the last text the operator typed (channel Odor, 30) before the pulse. DigMark 2 with a light
    label is an odour given with that light, the odour being the last one named; this gives the lists of the
    legend of Figure 5 for the other five recordings with text markers.
    """
    t, code, _ = son.marks(son.live[32])
    tt, _, text = son.marks(son.live[30])
    named = [(a, b.split(b"\0")[0].decode("latin1")) for a, b in zip(tt, text) if b.split(b"\0")[0]]
    out = []
    for i in np.flatnonzero(np.isin(code, (1, 2))):
        before = [n for a, n in named if a < t[i]]
        label = before[-1] if before else ""
        if label in ("white", "green") and code[i] == 2:
            odours = [n for n in before if n not in ("white", "green")]
            label = f"{odours[-1]}+{label}"
        out.append((t[i], t[i + 1], int(code[i]), label))
    return out


# --- filtering, detection -----------------------------------------------------

def highpass(x, fs, cutoff, gap):
    """Linear-phase FIR high pass, the transition `gap` wide and centred on `cutoff`."""
    taps = int(3.3 * fs / gap) | 1
    return signal.oaconvolve(x - np.median(x), signal.firwin(taps, cutoff, pass_zero=False, fs=fs), "same")


def stored_filtered(son):
    """The author's filtered channel, deleted but still in the file, in mV."""
    c = next(c for c in son.deleted.values() if c["title"] == "Filtered")
    x, _ = son.wave(c)
    return x * (1000 if c["unit"].endswith("volt") and c["unit"][0] != "m" else 1)   # volts, labelled microvolt


def gain(raw, filtered, fs, limit):
    """Gain of the stored filter by frequency (1 Hz bins), over the seconds without artefacts."""
    n = int(fs)
    r = raw[:len(raw) // n * n].reshape(-1, n)
    f = filtered[:r.size].reshape(-1, n)
    ok = np.ptp(r, axis=1) < limit
    R, F = np.fft.rfft((r[ok] - r[ok].mean(1, keepdims=True)) * np.hanning(n)), np.fft.rfft(f[ok] * np.hanning(n))
    return np.abs((F * R.conj()).sum(0) / (np.abs(R) ** 2).sum(0)), int(ok.sum())


def peaks(f, least, distance, ties="earlier"):
    """Peaks of at least this height and distance apart; of two nearer ones the higher is kept.

    The stored traces have few levels, so equal peaks are common. `find_peaks` alone picks one of them by an order that
    differs between processors, and the spikes with it. Ranks without ties settle it: the earlier peak is kept, as by a
    trigger that runs forward in time. The paper does not say; `ties` can be "later" or the seed of a random order.
    """
    p = signal.find_peaks(f, height=least)[0]
    order = {"earlier": -np.arange(len(p)), "later": np.arange(len(p))}
    order = order[ties] if ties in order else np.random.default_rng(ties).random(len(p))
    rank = np.zeros(len(f))
    rank[p[np.lexsort((order, f[p]))]] = np.arange(1, len(p) + 1)
    return signal.find_peaks(rank, height=1, distance=distance)[0]


def valley(heights, noise):
    """Threshold in the deepest valley of the histogram of peak heights above twice the noise."""
    h = heights[heights > 2 * noise]
    edges = np.linspace(2 * noise, np.percentile(h, 99.5), 80)
    c = np.convolve(np.histogram(h, edges)[0], np.ones(5) / 5, "same")[2:-2]
    x = ((edges[1:] + edges[:-1]) / 2)[2:-2]
    depth = [min(c[:i].max(), c[i + 1:].max()) / max(c[i], .5) for i in range(1, len(c) - 1)]
    return float(x[1 + int(np.argmax(depth))])


class Recording:
    def __init__(self, name, data):
        self.name = name
        self.file, self.units, self.printed = RECORDINGS[name]
        self.son = Son(data[self.file])
        self.raw, self.fs = self.son.wave(self.son.live[1])
        self.duration = len(self.raw) / self.fs
        self.stored = stored_filtered(self.son)
        # Tenths of a second in which the raw trace jumps by more than 100 mV at 20 kHz are electrical artefacts
        # (they reach the converter's limits); no spike in these files is a tenth of that. Left out, with 0.2 s
        # either side. ASSUMPTION; the 5000 Hz files are on another scale and are not masked.
        n = int(self.fs // 10)
        span = np.ptp(self.raw[:len(self.raw) // n * n].reshape(-1, n), axis=1)
        self.bad = np.convolve(span > (100 if self.fs > 6000 else np.inf), np.ones(5), "same") > 0
        self.stim = stimuli(self.son) if self.fs > 6000 else []

    def filtered(self, kind=None):
        if kind is None:
            kind = "figure" if self.printed else "stored"
        return highpass(self.raw, self.fs, 100, 50) if kind == "figure" else self.stored

    def spikes(self, scale=1.0, kind=None, ties="earlier"):
        """Peaks over the threshold: times, aligned waveforms, three components, heights."""
        f, n, w = self.filtered(kind), int(self.fs // 10), int(.001 * self.fs)
        good = f[:len(self.bad) * n].reshape(-1, n)[~self.bad].ravel()
        noise = float(np.median(np.abs(good)) / .6745)
        p = peaks(f[:len(self.bad) * n], 1.5 * noise, w, ties)
        p = p[(p > 10 * w) & (p < len(f) - 10 * w)]
        p = p[~self.bad[p // n]]
        found = valley(f[p], noise)
        threshold = (self.printed if self.printed and kind != "stored" else found) * scale
        p = p[f[p] > threshold]
        waves = aligned(f, p, w)
        keep, z, share = components(waves)
        s = dict(t=p[keep] / self.fs, at=p[keep], waves=waves[keep], pc=z[keep], share=share, threshold=threshold,
                 valley=found, noise=noise, outliers=p[~keep] / self.fs)
        s["height"] = np.ptp(s["waves"], axis=1)
        s["raw_peak"], s["raw_trough"] = self.amplitudes(s["at"])
        return s

    def amplitudes(self, p):
        """On the unfiltered trace: peak minus the baseline just before the spike, and peak minus trough.

        Baseline: median from 3 to 1.5 ms before the peak. Trough: the lowest value in the 5 ms after it. The
        claim's criterion gives the two readings; these spans are standard choices for spikes this wide.
        """
        ms = self.fs / 1000
        around = self.raw[p[:, None] + np.arange(-int(ms), int(ms) + 1)].max(1)
        before = np.median(self.raw[p[:, None] + np.arange(-int(3 * ms), -int(1.5 * ms) + 1)], axis=1)
        after = self.raw[p[:, None] + np.arange(0, int(5 * ms) + 1)].min(1)
        return around - before, around - after


def aligned(f, p, w, points=41):
    """Waveforms within w samples of the peak, shifted to the parabola's peak and interpolated (Catmull-Rom)."""
    a, b, c = f[p - 1], f[p], f[p + 1]
    bend = a - 2 * b + c
    shift = np.clip(np.divide(.5 * (a - c), bend, out=np.zeros(len(p)), where=bend != 0), -.5, .5)
    W = f[p[:, None] + np.arange(-w - 3, w + 4)]
    x = np.linspace(-w, w, points)[None] + shift[:, None] + w + 3
    i = np.floor(x).astype(int)
    u, r = x - i, np.arange(len(W))[:, None]
    a, b, c, d = W[r, i - 1], W[r, i], W[r, i + 1], W[r, i + 2]
    return b + .5 * u * (c - a + u * (2 * a - 5 * b + 4 * c - d + u * (3 * (b - c) + d - a)))


def components(waves):
    """Three principal components; events over 8 robust SD from the median on any are set aside (no template)."""
    keep = np.ones(len(waves), bool)
    for _ in range(3):
        mean = waves[keep].mean(0)
        _, s, v = np.linalg.svd(waves[keep] - mean, full_matrices=False)
        z = (waves - mean) @ v[:3].T
        middle = np.median(z[keep], 0)
        keep = (np.abs(z - middle) < 8 * 1.4826 * np.median(np.abs(z[keep] - middle), 0)).all(1)
    return keep, z, (s ** 2 / (s ** 2).sum())[:3]


# --- sorting ------------------------------------------------------------------

STARTS = 1000   # of k-means in `sort`; see the docstring


def cluster(s, k, method, seed, starts=10):
    if method == "mixture":
        return GaussianMixture(k, n_init=3, random_state=seed).fit_predict(s["pc"])
    x = s["pc"] if method == "kmeans" else s["height"][:, None]
    return KMeans(k, n_init=starts, max_iter=2000, tol=0, random_state=seed).fit_predict(x)


def separation(pc, labels):
    """For each pair of clusters, the lowest density between their centres over the lower of the two peaks.

    Density of the pair's own spikes along its discriminant axis. 0 is a clean gap, 1 no dip at all.
    """
    out = []
    groups = [pc[labels == u] for u in np.unique(labels)]
    for i, a in enumerate(groups):
        for b in groups[i + 1:]:
            if min(len(a), len(b)) < 10:
                out.append(1.0)
                continue
            within = (np.cov(a.T) * len(a) + np.cov(b.T) * len(b)) / (len(a) + len(b))
            axis = np.linalg.solve(within, b.mean(0) - a.mean(0))
            x = np.r_[a, b] @ axis
            lo, hi = np.median(a @ axis), np.median(b @ axis)
            edges = np.linspace(lo - (hi - lo), hi + (hi - lo), 301)
            width = 1.06 * min(np.std(a @ axis), np.std(b @ axis)) * len(x) ** -.2 / (edges[1] - edges[0])
            d = ndimage.gaussian_filter1d(np.histogram(x, edges)[0].astype(float), width)
            d = d[100:200]
            k = int(np.argmin(d))
            out.append(float(d[k] / min(d[:k + 1].max(), d[k:].max())))
    return out


def separated_units(s, method, seed, limit=.5, most=6, mask=None):
    """The largest number of clusters that are all separated from each other (1 when no two are), and the dips."""
    part = s if mask is None else dict(s, pc=s["pc"][mask], height=s["height"][mask])
    dips = {k: max(separation(part["pc"], cluster(part, k, method, seed))) for k in range(2, most + 1)}
    return max([1] + [k for k, d in dips.items() if d < limit]), dips


def figure5(name, duration):
    """The coarse rows of Figure 5 in 1 s bins (units x seconds)."""
    out = np.zeros((len(FIG5[name]), len(counts(np.empty(0), duration))))
    for row, stretches in zip(out, FIG5[name]):
        for a, b, hz in stretches:
            row[a:b] = hz
    return out


def numbered(name, t, labels, duration):
    """Cluster labels renamed 1.. in the order of the rows of Figure 5: the numbering with the least squared
    difference between the 1 s rates (smoothed over 5 s) and the figure. Returns it and the RMS difference in Hz."""
    rows = figure5(name, duration)
    mine = np.array([ndimage.uniform_filter1d(counts(t[labels == j], duration).astype(float), 5)
                     for j in range(len(rows))])
    cost = ((rows[:, None] - mine[None]) ** 2).mean(2)
    i, j = optimize.linear_sum_assignment(cost)
    out = np.zeros(len(t), int)
    for a, b in zip(i, j):
        out[labels == b] = a + 1
    return out, float(np.sqrt(cost[i, j].mean()))


def sort(rec, s, method="kmeans", seed=0):
    """The units of a recording, with the number of units of Figure 5 imposed: labels, {unit: spike times}, and
    the RMS difference from Figure 5 (Hz)."""
    labels, off = numbered(rec.name, s["t"], cluster(s, rec.units, method, seed, STARTS), rec.duration)
    return labels, {u: s["t"][labels == u] for u in range(1, rec.units + 1)}, off


# --- the author's own labels and counts, as the figures and Table 1 give them ---------------------------------

# Read by eye from the page: pixels per 0.1 s, then for each spike its position (pixels) and the unit the author gave it
# (colour or printed code; all 1 for the single neuron).
TRACES = {
    "N90127le": (132, [  # Figure 6C
        (181, 1), (302, 1), (378, 2), (458, 2), (694, 2), (768, 1), (823, 1), (969, 1)]),
    "N90127ri": (117, [  # Figure 7F
        (143, 4), (168, 4), (221, 3), (226, 1), (347, 4), (370, 4), (439, 3), (453, 5), (458, 2),
        (551, 3), (592, 3), (623, 3), (651, 3), (660, 5), (694, 5), (747, 3), (769, 4), (782, 5),
        (856, 5), (957, 5)]),
    "single": (82, [     # Figure 11C
        (227, 1), (279, 1), (321, 1), (363, 1), (407, 1), (448, 1), (481, 1), (527, 1), (572, 1),
        (618, 1), (661, 1), (699, 1), (742, 1), (790, 1), (830, 1), (880, 1), (922, 1), (968, 1),
        (1008, 1), (1016, 1), (1025, 1), (1039, 1), (1065, 1), (1109, 1), (1165, 1)])}


def figure_trace(name, t):
    """Where a drawn stretch lies in the recording: (index of the spike nearest each drawn one, RMS error in ms,
    the RMS error of the best place at least 1 s away, number of spikes in the stretch). The time scale may be off by 10%."""
    tenth, drawn = TRACES[name]
    px = np.array([p for p, _ in drawn])
    x, found = (px - px[0]) * .1 / tenth, []
    for scale in np.linspace(.9, 1.1, 81):
        at = t[:, None] + x * scale
        i = np.clip(np.searchsorted(t, at), 1, len(t) - 1)
        i = np.where(np.abs(t[i] - at) < np.abs(t[i - 1] - at), i, i - 1)
        error = np.sqrt((np.minimum(np.abs(t[i] - at), .02) ** 2).mean(1))
        found += [(e, k, tuple(i[k])) for k, e in enumerate(error)]
    found.sort()
    best = found[0]
    other = next(e for e, k, _ in found if abs(t[k] - t[best[1]]) > 1)
    inside = int(best[2][-1] - best[2][0] + 1)
    return np.array(best[2]), 1000 * best[0], 1000 * other, inside


def templates(name, s):
    """Labels from the author's labelled spikes: each spike goes to the nearest mean waveform of Figure 6C or 7F."""
    index, unit = figure_trace(name, s["t"])[0], np.array([u for _, u in TRACES[name][1]])
    means = np.array([s["waves"][index[unit == u]].mean(0) for u in range(1, unit.max() + 1)])
    return ((s["waves"][:, None] - means[None]) ** 2).sum(2).argmin(1) + 1


def rho_of_counts(a, b, n=1000):
    """Reading s1 for two units with these shares (0 to 1) of the longest list."""
    def ranks(share):
        k = int(round(share * n))
        return np.r_[np.arange(n - k + 1, n + 1), np.full(n - k, (n - k + 1) / 2)]
    return float(np.corrcoef(ranks(a), ranks(b))[0, 1])


# One printed p of the s column per recording with 0 < p (Table 1): it fixes the length of the lists.
PRINTED_P = {"N90127ble u1u2": 2.77e-293, "N90122ri u2u3": 2.2e-110, "N90120ri u1u2": 6.9e-107,
             "N90127ri u1u5": 1.6e-29, "N80108ri u1u4": 1.39e-237}


def implied_counts(name):
    """Spike counts per unit that give the printed s values of a recording under s1: (shares of the longest unit,
    length of the longest unit or None, largest misfit in Rho)."""
    k = RECORDINGS[name][1]
    pairs = {(int(p[-3]), int(p[-1])): v[0] for p, v in TABLE1.items() if p.startswith(name + " ")}
    grid = np.linspace(.02, 1, 197)
    curve = np.array([rho_of_counts(g, 1) for g in grid])
    found = []
    for longest in range(1, k + 1):                            # the others follow from their Rho with the longest
        options = []
        for u in range(1, k + 1):
            if u == longest:
                options.append([1.0])
                continue
            miss = np.abs(curve - pairs[min(u, longest), max(u, longest)])
            low = [i for i in range(len(grid)) if miss[i] == miss[max(0, i - 3):i + 4].min() and miss[i] < .03]
            options.append([float(grid[i]) for i in low] or [float(grid[int(miss.argmin())])])
        found += list(itertools.product(*options))

    def misfit(x):
        return np.array([rho_of_counts(*np.clip([x[a - 1], x[b - 1]], .01, 1)) - v for (a, b), v in pairs.items()])
    drawn = figure5(name, max(z for row in FIG5[name] for _, z, _ in row)).sum(1)
    solved = []
    for x in sorted(found, key=lambda x: np.sum(misfit(x) ** 2))[:6]:
        x = np.clip(optimize.minimize(lambda q: np.sum(misfit(q) ** 2), x, method="Nelder-Mead", options=dict(maxiter=600)).x, .01, 1)
        solved.append((x / x.max(), float(np.abs(misfit(x / x.max())).max())))
    # several sets of counts can fit (two units always have some); the one nearest to the row totals of Figure 5 is taken
    fits = [q for q in solved if q[1] < max(.02, 1.01 * min(z for _, z in solved))]
    shares, off = min(fits, key=lambda q: np.square(np.log(q[0] / q[0].sum()) - np.log(drawn / drawn.sum())).sum())
    length = None
    for pair, p in PRINTED_P.items():
        if pair.startswith(name + " "):
            r = TABLE1[pair][0]
            length = optimize.brentq(lambda n: (np.log(2) + stats.t.logsf(abs(r) * np.sqrt((n - 2) / (1 - r * r)), n - 2)) - np.log(p), 5, 1e5)
    return shares, length, off


def tuned(rec, shares, total):
    """A sort made to have the counts Table 1 implies: the `total` highest peaks, cut by height into groups of those
    sizes. Which unit is the highest, the next and so on is read from the labelled spikes of Figures 6C and 7F for the two
    recordings drawn there, and is the order nearest to Figure 5 for the others. {unit: times}, RMS (Hz), order."""
    s = rec.spikes(.5)
    peak = s["waves"].max(1)
    order = np.argsort(-peak)[:total]
    rows, best = figure5(rec.name, rec.duration), None
    known = {"N90127le": [(0, 1)], "N90127ri": [(3, 2, 4, 1, 0)]}.get(rec.name)
    for ranks in known or itertools.permutations(range(len(shares))):
        cut = np.r_[0, np.round(np.cumsum(shares[list(ranks)]) / shares.sum() * len(order)).astype(int)]
        units = {u + 1: np.sort(s["t"][order[a:b]]) for u, a, b in zip(ranks, cut, cut[1:])}
        mine = np.array([ndimage.uniform_filter1d(counts(units[u + 1], rec.duration).astype(float), 5) for u in range(len(shares))])
        off = float(np.sqrt(((rows - mine) ** 2).mean()))
        if best is None or off < best[1]:
            best = ({u: units[u] for u in sorted(units)}, off, [u + 1 for u in ranks])
    return best


def numberings(name, t, labels, duration, use=None):
    """RMS difference from Figure 5 (Hz) of every numbering of the clusters, best first; `use` leaves out bins."""
    rows = figure5(name, duration)
    mine = np.array([ndimage.uniform_filter1d(counts(t[labels == u], duration).astype(float), 5) for u in range(1, len(rows) + 1)])
    cost = ((rows[:, None] - mine[None]) ** 2)[:, :, slice(None) if use is None else use].mean(2)
    k = range(len(rows))
    return sorted((float(np.sqrt(np.mean([cost[i, p[i]] for i in k]))), tuple(j + 1 for j in p)) for p in itertools.permutations(k))


# --- correlations -------------------------------------------------------------

def counts(times, duration, width=1.0):
    return np.histogram(times, np.arange(0, np.ceil(duration / width) + 1) * width)[0]


def rho(units, duration, reading):
    """Spearman's Rho and p for each pair of units: l (1 s bins), s1 (zero-padded columns), s2 (1 ms presence)."""
    if reading == "l":
        x = {u: counts(t, duration) for u, t in units.items()}
    elif reading == "s1":
        longest = max(len(t) for t in units.values())
        x = {u: np.r_[np.sort(t), np.zeros(longest - len(t))] for u, t in units.items()}
    else:
        x = {u: (counts(t, duration, .001) > 0).astype(float) for u, t in units.items()}
    out = {}
    for a in units:
        for b in units:
            if a < b:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    # ranks of a 0/1 variable are linear in it, so Pearson on s2 is Spearman's Rho
                    r = stats.pearsonr(x[a], x[b]) if reading == "s2" else stats.spearmanr(x[a], x[b])
                out[f"u{a}u{b}"] = (float(r[0]), float(r[1]))
    return out


def tendency(value, limit=.15):
    return "none" if not abs(value) > limit else ("syn" if value > 0 else "anti")


# --- responses ----------------------------------------------------------------

def rate(times, onset, a, b):
    """Spikes per second from onset + a to onset + b."""
    return float(((times >= onset + a) & (times < onset + b)).sum() / (b - a))


def rates(times, onsets, a, b):
    return np.array([rate(times, o, a, b) for o in onsets])


R = {"r1": (0, 4), "r2": (.1, .6)}


def change(times, onsets, reading):
    """Rate during the stimulus minus the rate from -2 to 0 s, per trial."""
    return rates(times, onsets, *R[reading]) - rates(times, onsets, -2, 0)


def slope(values):
    return float(np.polyfit(np.arange(len(values)), values, 1)[0]) if len(values) > 1 else np.nan


# --- the criteria of the claims file, one function each -------------------------------------------------------
# Each takes the sorted units {recording: {unit: times}} and returns (outcome, numbers). `REC` holds the stimuli.

YES, PART, NO = "reproduced", "partially_reproduced", "not_reproduced"


def verdict(ok, partly):
    return YES if ok else PART if partly else NO


def table(sorted_units, durations, reading):
    """{'N90127ri u1u2': (rho, p)} over the seven recordings."""
    return {f"{name} {pair}": v for name in COUPLED
            for pair, v in rho(sorted_units[name], durations[name], reading).items()}


def match_values(values, expected):
    """How many of the 32 values are within tolerance; `expected` {pair: (value, tolerance)} from the claims file."""
    inside = sum(abs(values[k][0] - v) <= tol + 1e-9 for k, (v, tol) in expected.items())
    sign = sum(np.sign(values[k][0]) == np.sign(v) for k, (v, _) in expected.items())
    return verdict(inside == len(expected), inside >= 17), dict(within=inside, same_sign=int(sign))


def classes(short, long):
    """Counts of the seven combinations of Table 1, and of the two not in it."""
    out = {}
    for k in short:
        c = (tendency(short[k][0]), tendency(long[k][0]))
        out[c] = out.get(c, 0) + 1
    return out


def antisynchrony(short, long):
    anti = {n: (any(tendency(short[k][0]) == "anti" for k in short if k.startswith(n + " ")),
                any(tendency(long[k][0]) == "anti" for k in long if k.startswith(n + " "))) for n in COUPLED}
    either = sum(a or b for a, b in anti.values())
    return verdict(either == 7, either >= 4), dict(either=either, long_only=sum(b for _, b in anti.values()), by=anti)


def short_rule(short):
    c = [tendency(v[0]) for v in short.values()]
    anti, syn, negative = c.count("anti"), c.count("syn"), sum(v[0] < 0 for v in short.values())
    return verdict(abs(anti - 18) <= 1.8 and abs(syn - 9) <= .9, negative > 16), dict(anti=anti, syn=syn, negative=negative)


def both_most(c):
    n, rest = c.get(("anti", "anti"), 0), max([v for k, v in c.items() if k != ("anti", "anti")] or [0])
    return verdict(n == 8 and rest < 8, n > rest), dict(both=n, next_most=rest)


def opposite(c):
    a, b = c.get(("syn", "anti"), 0), c.get(("anti", "syn"), 0)
    return verdict(a == 7 and b == 6, a == 7 or b == 6), dict(syn_anti=a, anti_syn=b)


def one_scale(c):
    a, b, d = c.get(("none", "anti"), 0), c.get(("anti", "none"), 0), c.get(("none", "syn"), 0)
    hits = (a == 4) + (b == 4) + (d == 1)
    return verdict(hits == 3, hits >= 1), dict(none_anti=a, anti_none=b, none_syn=d)


def both_syn(c):
    n = c.get(("syn", "syn"), 0)
    return verdict(n == 2, False), dict(both=n)


def onsets(rec, labels=None):
    return np.array([a for a, _, _, l in rec.stim if labels is None or l in labels])


def fig6(units, on):
    out, states = {}, []
    for u, t in units.items():
        base = rates(t, on, -2, 0)
        inside = {r: bool(base.min() <= rates(t, on, *R[r]).mean() <= base.max()) for r in R}
        out[u] = dict(before=base, during={r: rates(t, on, *R[r]).mean() for r in R}, inside=inside)
        states.append(inside)
    ok = all(all(s.values()) for s in states)
    fail = any(not any(s.values()) for s in states)
    return (YES if ok else NO if fail else PART), out


def fig6_trend(units, on):
    base = rates(units[2], on, -2, 0)
    return verdict(bool((np.diff(base) > 0).all()), base[-1] > base[0]), dict(before=base)


def fig7_signs(units, on):
    best, out = 0, {}
    for r in R:
        c = {u: change(t, on, r).mean() for u, t in units.items()}
        during = rates(units[4], on, *R[r]).sum()
        good = [c[1] > 0, c[2] > 0, c[5] > 0, c[3] < 0, during == 0]
        out[r] = dict(change=c, unit4_during=during, as_stated=sum(good))
        best = max(best, sum(good))
    return verdict(best == 5, best >= 3), out


def fig7_trends(units, on):
    out, state = {}, NO
    for r in R:
        for kind in ("rate", "change"):
            y = {u: rates(units[u], on, *R[r]) if kind == "rate" else change(units[u], on, r) for u in (1, 2, 5)}
            s = {u: slope(v) / abs(v.mean()) if v.mean() else np.nan for u, v in y.items()}
            # a unit whose mean response is not above zero has no response that could weaken or grow
            signs = s[1] < 0 and s[5] > 0 and min(v.mean() for v in y.values()) > 0
            v = verdict(signs and abs(s[2]) < min(abs(s[1]), abs(s[5])), signs)
            out[f"{r} {kind}"] = dict(relative_slope=s, mean={u: v.mean() for u, v in y.items()}, outcome=v)
            state = max(state, v, key=[NO, PART, YES].index)
    return state, out


def fig7_unit3(units, on):
    t = units[3]
    outside = (rates(t, on, -2, 0) + rates(t, on, 4, 6)) / 2
    grows = outside[-1] > outside[0] and slope(outside) > 0
    strict = rates(t, on, 0, 2).sum() == 0
    late, before = rates(t, on, .5, 2).mean(), rates(t, on, -2, 0).mean()
    quiet = bool(strict or late < .1 * before)
    return verdict(grows and quiet, grows or quiet), dict(outside=outside, grows=bool(grows), silent_a=bool(strict),
        rate_0_2=rates(t, on, 0, 2), late=late, before=before, quiet=quiet)


def fig7_phasic(units, on):
    base = {u: rates(units[u], on, -2, 0).mean() for u in (1, 2, 5)}
    phasic = {u: rates(units[u], on, .1, .6).mean() - base[u] for u in base}
    tonic = {u: rates(units[u], on, .6, 4).mean() - base[u] for u in base}
    one = all(phasic[u] > 0 and tonic[u] > 0 for u in (1, 2))
    share = {u: tonic[u] / phasic[u] if phasic[u] else np.nan for u in base}
    two = bool(phasic[5] > 0 and share[5] < min(share[1], share[2]))
    late, end = rates(units[2], on, 4, 5).mean(), rates(units[2], on, 3, 4).mean()
    hold = [bool(one), two, bool(late > end)]
    return verdict(all(hold), any(hold)), dict(phasic=phasic, tonic=tonic, share=share, off=late, end=end, hold=hold)


def fig7_unit4(units, duration):
    c = {u: counts(t, duration)[:int(duration)] for u, t in units.items()}
    others, on = c[1] + c[2] + c[3] + c[5], c[4] > 0
    a, b = others[on].mean(), others[~on].mean()
    above = int((others[on] > b).sum())
    return verdict(a < b and above == 0, a < b), dict(with_unit4=a, without=b, bins=int(on.sum()), above=above)


def fig9_linalool(units, on):
    out, state = {}, NO
    for r in R:
        a, b = change(units[1], on, r).mean(), change(units[2], on, r).mean()
        v = YES if a > 0 > b else PART if a < 0 < b else NO
        out[r] = dict(unit1=a, unit2=b, outcome=v)
        state = max(state, v, key=[NO, PART, YES].index)
    return state, out


def fig9_others(units, rec):
    out, state = {}, NO
    hexanol = onsets(rec, ["6ol"])
    silent = rates(units[1], hexanol, -2, 6).sum() == 0
    for r in R:
        c = {o: [change(units[u], onsets(rec, [l]), r).mean() for u in (1, 2)]
             for o, l in (("octanone", "8on"), ("heptanal", "7al"), ("hexanol", "6ol"))}
        hept, hexa = c["heptanal"][0] < 0 and c["heptanal"][1] < 0, c["hexanol"][0] * c["hexanol"][1] > 0
        v = verdict(hept, False) if silent else verdict(hept and hexa, hept or hexa)
        out[r] = dict(c, outcome=v)
        state = max(state, v, key=[NO, PART, YES].index)
    return state, dict(out, unit1_silent_at_hexanol=bool(silent))


def psth(times, on, width=.1):
    edges = np.round(np.arange(-2, 6 + width / 2, width), 6)
    return edges[:-1], sum(np.histogram(times - o, edges)[0] for o in on) / width / len(on)


def fig9_peaks(units, on):
    base = {u: rates(units[u], on, -2, 0).mean() for u in (1, 2)}
    peak = {}
    for u in (1, 2):
        x, h = psth(units[u], on)
        peak[u] = h[(x > -.01) & (x < 3.95)].max()
    a, b = base[2] < base[1], peak[2] > peak[1]
    return verdict(a and b, a or b), dict(baseline=base, peak=peak)


def fig10_groups(unit, groups):
    out, state = {}, NO
    for r in R:
        c = {g: change(unit, on, r).mean() for g, on in groups.items() if len(on)}
        judged = [c.get(g, np.nan) > 0 for g in ("sugar", "touch", "odour", "light")]
        v = verdict(all(judged), sum(judged) >= 2)
        out[r] = dict(change=c, rises=sum(judged), outcome=v)
        state = max(state, v, key=[NO, PART, YES].index)
    return state, out


def fig10_first(unit, on, sugar):
    """`sugar`: whether the first stimulus is sugar water, by the labels used. If not, no response to sugar is shown."""
    n = np.array([((unit >= o - 2) & (unit < o + 6)).sum() for o in on])
    first = {r: change(unit, on[:1], r)[0] for r in R}
    rises, most = bool(sugar and max(first.values()) > 0), bool(n[0] > n[1:].max())
    return verdict(rises and most, rises or most), dict(first=first, spikes=n, sugar_rises=rises, first_has_most=most)


def fig10_trends(units, on):
    s = {u: dict(before=slope(rates(units[u], on, -2, 0)), during=slope(rates(units[u], on, 0, 4))) for u in (1, 2)}
    a = [s[1][k] > 0 > s[2][k] for k in ("before", "during")]
    b = [s[2][k] > 0 > s[1][k] for k in ("before", "during")]
    return verdict(all(a) or all(b), any(a) or any(b)), dict(slopes=s, unit1_rises=a, unit2_rises=b)


def amplitudes_verdict(units, single, cited, typical):
    """All dye-coupled units below the single neuron, and "about 10 mV" as (a) the typical cited unit in 9 to 11 mV or
    (b) no unit over 20 mV. Reproduced when both parts hold, partially when one does. Medians by unit, in mV."""
    below, a, b = max(units) < single, 9 <= typical(cited) <= 11, max(units) <= 20
    return verdict(below and (a or b), below or a or b), dict(below=bool(below), a=bool(a), b=bool(b), typical=float(typical(cited)))


# Table 1 as the claims file gives it: pair -> (rho s, tolerance s, rho l, tolerance l). What the results are compared with.
TABLE1 = {
    "N90120ri u1u2": (0.31, 0.031, 0.78, 0.078),
    "N80108ri u2u3": (0.54, 0.054, 0.18, 0.018),
    "N90127ri u4u5": (0.18, 0.018, -0.23, 0.023),
    "N90127ri u1u3": (0.3, 0.03, -0.57, 0.057),
    "N90127ri u1u5": (0.36, 0.036, -0.25, 0.025),
    "N90120ri u1u4": (0.36, 0.036, -0.84, 0.084),
    "N80108ri u1u4": (0.42, 0.042, -0.27, 0.027),
    "N80108ri u2u5": (0.56, 0.056, -0.18, 0.018),
    "N80108ri u3u5": (0.28, 0.028, -0.54, 0.054),
    "N90127ri u1u2": (-0.44, 0.044, 0.56, 0.056),
    "N90127ri u2u5": (-0.71, 0.071, 0.19, 0.019),
    "N90127ri u3u5": (-0.16, 0.016, 0.23, 0.023),
    "N90120ri u3u4": (-0.56, 0.056, 0.31, 0.031),
    "N80108ri u1u3": (-0.5, 0.05, 0.18, 0.018),
    "N80108ri u4u5": (-0.47, 0.047, 0.56, 0.056),
    "N90127ble u1u2": (-0.53, 0.053, -0.61, 0.061),
    "N90127ri u2u4": (-0.58, 0.058, -0.42, 0.042),
    "N90122bri u1u2": (-0.59, 0.059, -0.23, 0.023),
    "N90120ri u2u3": (-0.59, 0.059, -0.72, 0.072),
    "N90120ri u1u3": (-0.75, 0.075, -0.42, 0.042),
    "N80108ri u1u5": (-0.36, 0.036, -0.45, 0.045),
    "N80108ri u2u4": (-0.65, 0.065, -0.45, 0.045),
    "N80108ri u3u4": (-0.75, 0.075, -0.66, 0.066),
    "N90127ri u2u3": (0.08, 0.01, -0.63, 0.063),
    "N90127ri u1u4": (-0.1, 0.01, -0.34, 0.034),
    "N90120ri u2u4": (-0.006, 0.01, -0.77, 0.077),
    "N90122ri u1u3": (0.11, 0.011, -0.3, 0.03),
    "N90127ri u3u4": (-0.33, 0.033, 0.07, 0.01),
    "N90127le u1u2": (-0.75, 0.075, -0.1, 0.01),
    "N90122ri u2u3": (-0.67, 0.067, 0.14, 0.014),
    "N80108ri u1u2": (-0.48, 0.048, -0.1, 0.01),
    "N90122ri u1u2": (-0.12, 0.012, 0.26, 0.026),
}
EXPECTED = {"s": {k: v[:2] for k, v in TABLE1.items()}, "l": {k: v[2:] for k, v in TABLE1.items()}}


def judge(recs, units):
    """The units, the three tables of Rho, {claim: (outcome, numbers)} and {claim: outcome under s2}."""
    lasts = {n: recs[n].duration for n in COUPLED}
    T = {k: table(units, lasts, k) for k in ("l", "s1", "s2")}
    out, second = {"table1-long-timescale-rho": match_values(T["l"], EXPECTED["l"])}, {}
    for reading, into in (("s1", out), ("s2", second)):
        c = classes(T[reading], T["l"])
        into["fig5-antisynchrony-every-recording"] = antisynchrony(T[reading], T["l"])
        into["table1-short-timescale-rho"] = match_values(T[reading], EXPECTED["s"])
        into["table1-short-antisynchrony-rule"] = short_rule(T[reading])
        into["table1-antisynchrony-both-most-frequent"] = both_most(c)
        into["table1-opposite-signs"] = opposite(c)
        into["table1-one-timescale-only"] = one_scale(c)
        into["table1-synchrony-both-rare"] = both_syn(c)
    u, on = units["N90127le"], onsets(recs["N90127le"])
    out["fig6-no-odour-response"], out["fig6-unit2-rate-increases"] = fig6(u, on), fig6_trend(u, on)
    u, on = units["N90127ri"], onsets(recs["N90127ri"])
    out["fig7-units-respond-differently"] = fig7_signs(u, on)
    out["fig7-response-trends-over-trials"] = fig7_trends(u, on)
    out["fig7c-unit3-suppression"] = fig7_unit3(u, on)
    out["fig7-phasic-tonic"] = fig7_phasic(u, on)
    out["fig7d-unit4-when-others-quiet"] = fig7_unit4(u, lasts["N90127ri"])
    u, rec = units["N90127ble"], recs["N90127ble"]
    out["fig9-antagonistic-linalool"] = fig9_linalool(u, onsets(rec, ["LinOl"]))
    out["fig9-other-odours"] = fig9_others(u, rec)
    out["fig9-unit2-lower-baseline-higher-peak"] = fig9_peaks(u, onsets(rec))
    u, rec = units["N90122bri"], recs["N90122bri"]
    out["fig10-unit2-multisensory"] = fig10_groups(u[2], by_marker(rec))
    out["fig10-unit1-first-sugar-only"] = fig10_first(u[1], valve(rec), "sugar" in by_marker(rec))
    out["fig10-opposite-rate-trends"] = fig10_trends(u, valve(rec))
    return units, T, out, second


def valve(rec):
    """The 18 pulses with DigMark 2 of n90122b, the 18 traces of Figure 10 (the other three have DigMark 1)."""
    return np.array([a for a, _, c, _ in rec.stim if c == 2])


def by_marker(rec):
    """Stimulus groups of n90122b by the recording's own markers. It has no sugar and no touch."""
    return dict(odour=onsets(rec, ["LinOl", "8on"]), odour_light=onsets(rec, ["LinOl+green"]),
                light=onsets(rec, ["green", "white"]))


def by_legend(on):
    """The same trials under the order of the legend of Figure 10."""
    return dict(sugar=on[:3], touch=on[3:4], odour=on[4:13], odour_light=on[13:15], light=on[15:18])


# --- the paper's confocal images (figshare 695020, version 3) --------------------------------------------------

IMAGES = dict(article="695020", version="3", file=1049978, md5="c9e2bd0a1c469873cb58b8b5488b0cf2")
# case: [(what is imaged, dye channel, {antibody: channel})]. Cy5 is the dye (Streptavidin Cy5, Methods). n80108 and
# n90127 have numbered channels. For n90127 the microscope's text file gives channel 01 the range 650 to 750 nm (Cy5); for
# n80108 the deposit's PCTgreen.jpg agrees better with channel 01 and GABAred.jpg with channel 00 (`which_channel`).
CASES = {
    "n80108": [("neurites", "n80108/tifs_n80108GABA_S40/N80108_GABA_Series040_z*_ch01.tif",
                {"GABA": "n80108/tifs_n80108GABA_S40/N80108_GABA_Series040_z*_ch00.tif"})],
    "n90120ri": [("somata", "n90120ri/n90120S7So_40xo/n90120S7So_40xo_Cy5_ch00.tif",
                  {"GAD": "n90120ri/n90120S7So_40xo/n90120S7So_40xo_Cy2GAD_ch00.tif"}),
                 ("peduncle", "n90120ri/n90120S10Ped40xo/n90120S10Ped40xo_Cy5_ch00.tif",
                  {"GAD": "n90120ri/n90120S10Ped40xo/n90120S10Ped40xo_Cy2GAD_ch00.tif"}),
                 ("alpha lobe", "n90120ri/n90120S9aLob_40xo/n90120S9aLob_40xo_Cy5_ch00.tif",
                  {"GAD": "n90120ri/n90120S9aLob_40xo/n90120S9aLob_40xo_Cy2GAD_ch00.tif"})],
    "n90122b": [("somata", "n90122b/Soma/n90122bS11PCTSo40xo_Image013_Cy5_ch00.tif",
                 {"GABA": "n90122b/Soma/n90122bS11PCTSo40xo_Image017_Cy3_ch00.tif",
                  "GAD": "n90122b/Soma/n90122bS11PCTSo40xo_Image019_Cy2_ch00.tif"}),
                ("somata 2", "n90122b/n90122bS11PCT2So40xo/n90122bS11PCT2So40xo_Image003_Cy5_ch00.tif",
                 {"GABA": "n90122b/n90122bS11PCT2So40xo/n90122bS11PCT2So40xo_Image005_Cy3_ch00.tif",
                  "GAD": "n90122b/n90122bS11PCT2So40xo/n90122bS11PCT2So40xo_Image007_Cy2_ch00.tif"}),
                ("calyx", "n90122b/n90122bS11PCTCal40xo/n90122bS11PCTCal40xo_Image002_Cy5_ch00.tif",
                 {"GABA": "n90122b/n90122bS11PCTCal40xo/n90122bS11PCTCal40xo_Image004_Cy3_ch00.tif",
                  "GAD": "n90122b/n90122bS11PCTCal40xo/n90122bS11PCTCal40xo_Image006_Cy2_ch00.tif"})],
    "n90122ri": [("somata", "n90122ri/n90122S3So_40xo_Cy5_ch00.tif",
                  {"GAD": "n90122ri/n90122S3So_40xo_Cy2GAD_ch00.tif"})],
    "n90127": [("somata", "n90127/n90127S12Soma_re40xo_Image014_ch01.tif",
                {"GABA": "n90127/n90127S12Soma_re40xo_Image014_ch00.tif"})]}


def image_archive():
    import io
    import zipfile
    data = fetch(IMAGES["file"])
    assert hashlib.md5(data).hexdigest() == IMAGES["md5"]
    return zipfile.ZipFile(io.BytesIO(data))


def picture(archive, path):
    """Images matching the path (sections of a stack along the first axis), as intensities."""
    import fnmatch
    import io
    from tifffile import TiffFile
    names = sorted(n for n in archive.namelist() if fnmatch.fnmatch(n, "confocal_images/" + path))
    out = []
    for n in names:
        a = TiffFile(io.BytesIO(archive.read(n))).asarray()   # the confocal data themselves
        out.append(a if a.ndim == 2 else a.max(int(np.argmin(a.shape))))
    return np.array(out, float)


def which_channel(archive, jpg, stack):
    """Highest normalised cross-correlation of a deposited JPEG with the mean image of each channel of a stack."""
    from imagecodecs import jpeg_decode
    jpeg = jpeg_decode(archive.read("confocal_images/" + jpg)).astype(float).max(2)
    out, b = {}, jpeg - jpeg.mean()
    for ch in ("ch00", "ch01"):
        mean = picture(archive, stack.format(ch)).mean(0)
        a = ndimage.zoom(mean, b.shape[0] / mean.shape[0], order=1)
        a -= a.mean()
        shape = [a.shape[i] + b.shape[i] for i in (0, 1)]
        f = np.fft.irfft2(np.fft.rfft2(a, shape) * np.conj(np.fft.rfft2(b, shape)), shape)
        out[ch] = float(f.max() / np.sqrt((a ** 2).sum() * (b ** 2).sum()))
    return out


def stained(dye, least=300, part=.5):
    """Dye-filled profiles: smoothed dye over `part` of its 99.95th percentile, at least `least` pixels (40 um2)."""
    smooth = ndimage.gaussian_filter(dye, (0, 2, 2))
    label, n = ndimage.label(smooth > part * np.percentile(smooth, 99.95))
    size = ndimage.sum_labels(np.ones_like(label), label, range(1, n + 1))
    keep = [i + 1 for i in range(n) if size[i] >= least]
    return label, keep, [int(size[i - 1]) for i in keep]


def shifted(dye, antibody, times, rng, n=200):
    """Control for `colocalized`: the dye mask moved by a random step of at least 60 pixels (22 um) over the antibody
    image, n times. Returns the true ratios and those of every move (moves x profiles), largest profile first."""
    smooth = ndimage.gaussian_filter(antibody, (0, 1, 1))
    label, keep, size = stained(dye)
    floor, boxes, places = np.percentile(smooth, 20), ndimage.find_objects(label), []
    for m, i in sorted(zip(size, keep), reverse=True):
        z, y, x = boxes[i - 1]
        box = (z, slice(max(0, y.start - 31), y.stop + 31), slice(max(0, x.start - 31), x.stop + 31))
        mine, start = label[box] == i, np.array([b.start for b in box])
        flat = mine.any(0)
        ring = ndimage.binary_dilation(flat, iterations=30) & ~ndimage.binary_dilation(flat, iterations=5)
        a, b = np.argwhere(mine) + start, np.argwhere(np.broadcast_to(ring, mine.shape)) + start
        places.append((a[::max(1, len(a) // 5000)], b[::max(1, len(b) // 5000)]))      # a sample is enough for a median

    def ratios(dy, dx):
        out = []
        for a, b in places:
            inside, around = (smooth[p[:, 0], (p[:, 1] + dy) % smooth.shape[1], (p[:, 2] + dx) % smooth.shape[2]] for p in (a, b))
            tissue = around[around > floor]
            out.append(np.median(inside) / np.median(tissue) if len(tissue) > 50 else 0)
        return out
    h, w = smooth.shape[1:]
    return np.array(ratios(0, 0)), np.array([ratios(rng.integers(60, h - 60), rng.integers(60, w - 60)) for _ in range(n)])


def colocalized(dye, antibody, times):
    """Per dye-filled profile: median antibody signal inside over that of the tissue in the ring 5 to 30 pixels
    (2 to 11 um) around it. ASSUMPTION: colocalized when the ratio is at least `times`; the paper gives no limit."""
    smooth = ndimage.gaussian_filter(antibody, (0, 1, 1))
    label, keep, size = stained(dye)
    floor, boxes, out = np.percentile(smooth, 20), ndimage.find_objects(label), []
    for i, n in zip(keep, size):
        z, y, x = boxes[i - 1]
        box = (z, slice(max(0, y.start - 31), y.stop + 31), slice(max(0, x.start - 31), x.stop + 31))
        mine, here = label[box] == i, smooth[box]
        flat = mine.any(0)
        ring = ndimage.binary_dilation(flat, iterations=30) & ~ndimage.binary_dilation(flat, iterations=5)
        around = here[:, ring]
        tissue = around[around > floor]                          # leaves out the empty space beside the tissue
        out.append((n, float(np.median(here[mine]) / np.median(tissue))))
    return out, sum(r >= times for _, r in out)
