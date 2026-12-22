"""Loading and measures for CRCNS hc-15 (unversioned), the recordings of Tovar et al. (2018).

Every recording is one HDF5 file (120 electrodes, 20 kHz, 180 to 300 s). `load` streams it from the
public bucket into memory; nothing is written to disk. `process` reduces one recording to its spikes,
the noise level of each electrode, the table of co-firing pairs and the averages the claims need.

Where the parameters come from (names as in the opening comment of claims/tovar-2018.yaml):

- DETECT: Methods, "Spike detection and analysis" (second-order Butterworth, 0.2 to 4 kHz, six times
  the noise level, five samples fitted with a parabola), and the linked code for what the Methods do
  not say (github.com/dbridges/mea-tools at 047958363df9d02ac5c33d28d8f2835a001c27cb,
  mea_cython.find_series_peaks: filtfilt, median(|x|)/0.6745, 1 ms skipped after a spike).
- PAIR: 0.7 ms (extract_conduction_windows). GROUP: gap of 0.7 ms.
- AVERAGE: 5-ms window (Results, "Action potential propagation in single neurons at multiple sites",
  paragraph 1), the first 200 co-occurrences (Figure 1C; the code's limit).
- FIND: tag_conductance_spikes (15 spikes, 12 events, gap 1.2 ms, SD 0.25 ms, or 0.5 ms with 60%).
- sorting: sort_spikes and optics.py of the same code, ported to numpy.

Choices of this module (not in the paper), each an assumption stated in the attempt record:
- an electrode's latency within a signal of reading (a) is its mean spike time over the events of the
  signal's top pair, using its spike nearest the reference spike within the 5-ms averaging window;
- an electrode enters a fit of latency change only if it passes CONSTITUENTS in both recordings;
- a fit of latency on distance needs at least three electrodes besides the index.
Standard choice that cannot change a result: windows are centred on the sample nearest the spike.
"""

import re
import zlib
from concurrent.futures import ThreadPoolExecutor

import fsspec
import h5py
import numba
import numpy as np
import pandas as pd
import requests
from scipy import ndimage, signal, stats

DATASET = "crcns:hc-15/unversioned"
BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-15/live/"
FS = 20000.0
HALF = 50  # samples: half of the 5-ms averaging window
WIN = 0.0007  # s, PAIR and GROUP
TAG = 0.0012  # s, FIND
STREAM = "Data/Recording_0/AnalogStream/Stream_0/"

# name: (file, experiment, condition, days in vitro), conditions as in the archive's data description
RECORDINGS = {
    "demo2": ("demonstration/2016_02_26_11316_0002", "demo", "control", 12),
    "demo3": ("demonstration/2016_02_26_11316_0003", "demo", "control", 12),
    "demo4": ("demonstration/2016_02_26_11316_0004", "demo", "control", 12),
    "avg1": ("averaging/2016_08_26_11397_0001", "avg", "control", 23),
    "avg2": ("averaging/2016_08_26_11397_0002", "avg", "control", 23),
    "T30": ("temperature/2016_10_25_13856_0003", "temp", "30 C", 13),
    "T33": ("temperature/2016_10_25_13856_0005", "temp", "33 C", 13),
    "T36": ("temperature/2016_10_25_13856_0007", "temp", "36 C", 13),
    "ttx0": ("TTX/2016_06_17_13459_0003", "ttx", "control", 24),
    "ttx0b": ("TTX/2016_06_17_13459_0004", "ttx", "control", 24),
    "ttx3": ("TTX/2016_06_17_13459_0006", "ttx", "3 nM TTX", 24),
    "ttx5": ("TTX/2016_06_17_13459_0008", "ttx", "5 nM TTX", 24),
    "ttx10": ("TTX/2016_06_17_13459_0010", "ttx", "10 nM TTX", 24),
    "h0": ("time_intervals_short/2015_10_07_11299_0001", "short", "hour 0", 29),
    "h6": ("time_intervals_short/2015_10_07_11299_0007", "short", "hour 6", 29),
    "h25": ("time_intervals_short/2015_10_07_11299_0012", "short", "hour 25", 30),
    "d11": ("time_intervals_long/2014_12_01_8963_0001", "long", "11 DIV", 11),
    "d13": ("time_intervals_long/2014_12_03_8963_0002", "long", "13 DIV", 13),
    "d15": ("time_intervals_long/2014_12_05_8963_0003", "long", "15 DIV", 15),
    "d17": ("time_intervals_long/2014_12_07_8963_0004", "long", "17 DIV", 17),
    "d20": ("time_intervals_long/2014_12_10_8963_0005", "long", "20 DIV", 20),
    "d21": ("time_intervals_long/2014_12_11_8963_0006", "long", "21 DIV", 21),
    "d26": ("time_intervals_long/2014_12_16_8963_0007", "long", "26 DIV", 26),
}


def url(name):
    return BASE + "data/" + RECORDINGS[name][0] + ".h5"


def checksums():
    """MD5 sums the archive publishes, by file path."""
    text = requests.get(BASE + "checksums.md5", timeout=60).text
    return {k: m for m, k in re.findall(r"(\w{32})\s+(\S+)", text)}


def metadata(name):
    """The file's own metadata, without its samples."""
    with h5py.File(fsspec.open(url(name), block_size=2**20).open(), "r") as f:
        a, info = f["Data"].attrs, f[STREAM + "InfoChannel"][:]
        d = f[STREAM + "ChannelData"]
        return dict(name=name, file=RECORDINGS[name][0], start=int(a["DateInTicks"]),
                    array=a["MeaName"].decode(), shape=d.shape, tick_us=int(info["Tick"][0]),
                    uv_per_count=info["ConversionFactor"][0] * 10.0 ** (int(info["Exponent"][0]) + 6),
                    labels=len(set(info["Label"])), streams=len(f["Data/Recording_0/AnalogStream"]))


def load(name):
    """Stream one recording: electrode labels, int16 counts (electrodes x samples), uV per count."""
    u = url(name)
    with h5py.File(fsspec.open(u, block_size=2**20).open(), "r") as f:
        info = f[STREAM + "InfoChannel"][:]
        d = f[STREAM + "ChannelData"]
        n_el, n = d.shape
        width = d.chunks[1]
        chunks = [d.id.get_chunk_info(i) for i in range(d.id.get_num_chunks())]
        chunks = [(c.chunk_offset[1], c.byte_offset, c.size) for c in chunks]
        labels = np.array([x.decode() for x in info["Label"]])
        conv = info["ConversionFactor"][0] * 10.0 ** (int(info["Exponent"][0]) + 6)
    chunks.sort(key=lambda c: c[1])
    groups, size = [[]], 0
    for c in chunks:
        if size > 8e6:
            groups.append([])
            size = 0
        groups[-1].append(c)
        size += c[2]
    out = np.zeros((n_el, n), np.int16)
    bounds = np.zeros((len(groups), 2), np.int64)
    session = requests.Session()

    def fetch(k):
        g = groups[k]
        a, b = g[0][1], g[-1][1] + g[-1][2]
        for attempt in range(5):
            try:
                r = session.get(u, headers={"Range": f"bytes={a}-{b - 1}"}, timeout=120)
                r.raise_for_status()
                buf = r.content
                if len(buf) == b - a:
                    break
            except requests.RequestException:
                if attempt == 4:
                    raise
        for start, off, sz in g:
            raw = np.frombuffer(zlib.decompress(buf[off - a:off - a + sz]), np.uint8)
            x = raw.reshape(4, -1).T.copy().view("<i4").reshape(n_el, width)  # undo HDF5's shuffle
            stop = min(start + width, n)
            x = x[:, :stop - start]
            bounds[k] = min(bounds[k, 0], x.min()), max(bounds[k, 1], x.max())
            out[:, start:stop] = x

    with ThreadPoolExecutor(8) as pool:
        list(pool.map(fetch, range(len(groups))))
    assert bounds.min() >= -32768 and bounds.max() <= 32767, "samples do not fit 16 bits"
    order = np.array(sorted(range(n_el), key=lambda i: (labels[i][0], int(labels[i][1:]))))
    if not np.array_equal(order, np.arange(n_el)):
        out = out[order]
    return labels[order], out, float(conv)


def check_starts(n):
    """First samples of the blocks that `plain_blocks` reads again: the start, the middle, the end."""
    return 0, n // 2, n - 1000


def plain_blocks(name):
    """The blocks of `check_starts` as h5py itself decodes them, electrodes in the order of `load`."""
    with h5py.File(fsspec.open(url(name), block_size=2**20).open(), "r") as f:
        labels = [x.decode() for x in f[STREAM + "InfoChannel"][:]["Label"]]
        order = sorted(range(len(labels)), key=lambda i: (labels[i][0], int(labels[i][1:])))
        d = f[STREAM + "ChannelData"]
        return {k: d[:, k:k + 1000][order] for k in check_starts(d.shape[1])}


def bandpass(raw, conv):
    b, a = signal.butter(2, (200 / (FS / 2), 4000 / (FS / 2)), btype="bandpass")
    out = np.empty(raw.shape, np.float32)

    def one(i):
        out[i] = signal.filtfilt(b, a, raw[i] * conv)

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(one, range(len(raw))))
    return out


@numba.njit(nogil=True)
def _peaks(x, thr, both):
    """find_series_peaks of the code: samples of the peaks. With `both`, positive peaks too."""
    out = []
    look, sep = 30, 20
    n, last_neg, last_choice = 1, 0, 0.0
    end = len(x) - look - 4
    while n < end:
        if x[n] < -thr and x[n] < x[n - 1] and x[n] < x[n + 1]:
            out.append(n)
            last_neg = n
            n += sep
        elif both and x[n] > thr and x[n] > x[n - 1] and x[n] > x[n + 1] and n > last_neg + look:
            found = -1
            for j in range(n, n + look):
                if x[j] < -0.7 * thr and x[j] < x[j - 1] and x[j] < x[j + 1]:
                    found = j
                    break
            if found < 0:
                out.append(n)
                n += sep
                continue
            j = found
            if x[n] > 2.1 * abs(x[j]):
                positive = True
            elif abs(x[j]) > x[n]:
                positive = False
            else:
                positive = last_choice >= 0
            if positive:
                out.append(n)
                last_choice = x[n]
                n += sep
            else:
                out.append(j)
                last_choice = x[j]
                last_neg = j
                n = j + sep
        else:
            n += 1
    return np.array(out, dtype=np.int64)


def parabola(x, i, half):
    """Position (samples) of the extremum of a parabola fitted to 2*half+1 samples around i."""
    k = np.arange(-half, half + 1)
    y = x[np.asarray(i)[..., None] + k]
    coef = np.linalg.pinv(np.vander(k, 3).astype(float))
    c2, c1 = y @ coef[0], y @ coef[1]
    with np.errstate(all="ignore"):
        shift = -c1 / (2 * c2)
    return i + np.where(np.isfinite(shift) & (np.abs(shift) <= half), shift, 0.0)


def detect(filt, half=2, both=False):
    """DETECT. Returns the noise level, and for each electrode spike times (s) and amplitudes (uV)."""
    n = len(filt)
    noise = np.zeros(n)
    times, amps = [None] * n, [None] * n

    def one(e):
        x = filt[e]
        noise[e] = np.median(np.abs(x)) / 0.6745
        i = _peaks(x, 6 * noise[e], both) if noise[e] > 0 else np.zeros(0, np.int64)
        t = parabola(x, i, half) / FS if len(i) else np.zeros(0)
        o = np.argsort(t, kind="stable")
        times[e], amps[e] = t[o], x[i][o]

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(one, range(n)))
    return noise, times, amps


@numba.njit(nogil=True)
def _two_spike_events(a, b, gap):
    """Isolated events (every gap to the next pooled spike above `gap`) of one spike of each."""
    na, nb = len(a), len(b)
    ia, ib = np.empty(min(na, nb), np.int64), np.empty(min(na, nb), np.int64)
    k = i = j = 0
    while i < na or j < nb:
        # start a piece at the earliest unread spike and extend it
        ca = cb = 0
        last = 0.0
        first = True
        while i < na or j < nb:
            take_a = j >= nb or (i < na and a[i] <= b[j])
            t = a[i] if take_a else b[j]
            if not first and t - last > gap:
                break
            first = False
            last = t
            if take_a:
                i += 1
                ca += 1
            else:
                j += 1
                cb += 1
        if ca == 1 and cb == 1:
            ia[k], ib[k] = i - 1, j - 1
            k += 1
    return ia[:k], ib[:k]


def pair_table(times):
    """FIND, first part: every pair of electrodes that the code's tagger accepts."""
    use = [e for e in range(len(times)) if len(times[e]) >= 15]
    jobs = [(a, b) for n, a in enumerate(use) for b in use[n + 1:]]

    def one(job):
        a, b = job
        ia, ib = _two_spike_events(times[a], times[b], TAG)
        if len(ia) < 12:
            return None
        d = times[b][ib] - times[a][ia]
        sd = 1000 * d.std(ddof=1)
        rate = len(ia) / min(len(times[a]), len(times[b]))
        if sd < 0.25 or (sd < 0.5 and rate > 0.6):
            return a, b, len(ia), 1000 * d.mean(), sd, rate
        return None

    with ThreadPoolExecutor(4) as pool:
        rows = [r for r in pool.map(one, jobs, chunksize=64) if r]
    return pd.DataFrame(rows, columns=["a", "b", "n", "lat", "sd", "rate"])


def paired_times(times, ref, test):
    """PAIR: times of the spikes of `ref` with a spike of `test` within 0.7 ms."""
    t, o = times[ref], times[test]
    if len(o) == 0:
        return t[:0]
    k = np.searchsorted(o, t)
    near = np.minimum(np.abs(t - o[np.clip(k - 1, 0, len(o) - 1)]), np.abs(t - o[np.clip(k, 0, len(o) - 1)]))
    return t[near < WIN]


def signals(pairs, times, reading):
    """FIND, second part. A signal is a dict: electrodes in order of latency, top pair, latencies.

    Readings "a" and "b" are those of the claims file. "e" is a variant of (b) that does not use spike
    counts: the next index is the electrode that the fewest unused electrodes lead (none, unless the
    pairs form a loop), ties in the order of the labels, or in the reverse order for "r". It follows the Discussion ("The earliest
    propagation signal eAP is the index") and is not biased towards large spikes, which are detected
    more often and so have higher counts.
    """
    out = []
    if len(pairs) == 0:
        return out
    if reading == "a":
        parent = {e: e for e in set(pairs.a) | set(pairs.b)}

        def root(e):
            while parent[e] != e:
                e = parent[e]
            return e
        for a, b in zip(pairs.a, pairs.b):
            parent[root(a)] = root(b)
        sets = {}
        for e in parent:
            sets.setdefault(root(e), []).append(e)
        for members in sets.values():
            p = pairs[pairs.a.isin(members)]
            top = p.loc[p.n.idxmax()]
            ref, test = (int(top.a), int(top.b)) if top.lat >= 0 else (int(top.b), int(top.a))
            ev = paired_times(times, ref, test)
            lat = {}
            for e in members:
                d = nearest(times[e], ev)
                d = d[np.abs(d) < HALF / FS]
                lat[e] = 1000 * d.mean() if len(d) else np.nan
            keep = sorted((e for e in members if np.isfinite(lat[e])), key=lambda e: lat[e])
            missing = [e for e in members if not np.isfinite(lat[e])]
            t0 = lat[keep[0]]
            out.append(dict(electrodes=keep + missing, lat=np.array([lat[e] - t0 for e in keep + missing]),
                            top=(ref, test), n=int(top.n), pairs=p[["a", "b"]].values))
        return out
    led_by = {}  # electrode: the electrodes that lead it
    for a, b, lat in zip(pairs.a, pairs.b, pairs.lat):
        if lat != 0:
            led_by.setdefault(b if lat > 0 else a, set()).add(a if lat > 0 else b)
    used, tried = set(), set()

    def take(e):
        fwd = pairs[(pairs.a == e) & (pairs.lat > 0)].rename(columns={"b": "o"})[["o", "lat", "n"]]
        rev = pairs[(pairs.b == e) & (pairs.lat < 0)].rename(columns={"a": "o"})[["o", "lat", "n"]]
        led = pd.concat([fwd, rev.assign(lat=-rev.lat)])
        led = led[~led.o.isin(used)].sort_values("lat")
        if len(led) == 0:
            return
        o = led.o.astype(int).tolist()
        used.update([e] + o)
        top = int(led.loc[led.n == led.n.max(), "o"].iloc[0])
        out.append(dict(electrodes=[e] + o, lat=np.r_[0.0, led.lat.values], top=(e, top), n=int(led.n.max()),
                        pairs=np.array([[min(e, x), max(e, x)] for x in o])))

    every = {int(e) for e in set(pairs.a) | set(pairs.b)}
    if reading in "er":
        sign = 1 if reading == "e" else -1
        while left := every - used - tried:
            e = min(left, key=lambda e: (len(led_by.get(e, set()) - used - tried), sign * e))
            tried.add(e)
            take(e)
        return out
    # reading (b): from the electrode with most co-occurring spikes down
    count = {}
    for e in every:
        hit = np.zeros(len(times[e]), bool)
        for a, b in pairs.loc[(pairs.a == e) | (pairs.b == e), ["a", "b"]].values:
            ia, ib = _two_spike_events(times[a], times[b], TAG)
            hit[ia if a == e else ib] = True
        count[e] = hit.sum()
    for e in sorted(count, key=lambda e: (-count[e], e)):
        if e not in used:
            take(e)
    return out


def nearest(times, ref):
    """For each reference time, the nearest time minus the reference (s)."""
    if len(times) == 0:
        return np.full(len(ref), np.nan)
    k = np.searchsorted(times, ref)
    lo, hi = times[np.clip(k - 1, 0, len(times) - 1)], times[np.clip(k, 0, len(times) - 1)]
    return np.where(np.abs(lo - ref) <= np.abs(hi - ref), lo, hi) - ref


def group_events(times, electrodes, gap=WIN):
    """GROUP: spike times (events x electrodes) of the pieces with as many spikes as electrodes.

    As in the code a piece is kept on its number of spikes; pieces in which an electrode is missing
    and another doubled are dropped here.
    """
    t = np.concatenate([times[e] for e in electrodes])
    w = np.concatenate([np.full(len(times[e]), k) for k, e in enumerate(electrodes)])
    o = np.argsort(t, kind="stable")
    t, w = t[o], w[o]
    if len(t) == 0:
        return np.zeros((0, len(electrodes)))
    cut = np.r_[0, np.where(np.diff(t) > gap)[0] + 1, len(t)]
    m = len(electrodes)
    s = cut[:-1][np.diff(cut) == m]
    tt, ww = t[s[:, None] + np.arange(m)], w[s[:, None] + np.arange(m)]
    ok = (np.sort(ww, axis=1) == np.arange(m)).all(axis=1)
    out = np.zeros((ok.sum(), m))
    np.put_along_axis(out, ww[ok], tt[ok], axis=1)
    return out


def average(volt, conv, events, limit=200):
    """AVERAGE: mean voltage (electrodes x 101 samples) around the first `limit` events."""
    i = np.rint(events * FS).astype(np.int64)
    i = i[(i >= HALF) & (i < volt.shape[1] - HALF - 1)][:limit]
    acc = np.zeros((volt.shape[0], 2 * HALF + 1))
    for k in i:
        acc += volt[:, k - HALF:k + HALF + 1]
    return acc * conv / max(len(i), 1), len(i)


def read_average(avg, noise, n, around=None, width=0.5):
    """Per electrode of an average: negative peak (uV), its time by both readings (ms from the
    reference spike), the positive peaks before and after it, and CONSTITUENTS (b).

    The peak is the lowest sample of the 5-ms window. With `around` (ms per electrode) it is the lowest
    within `width` ms of that time, a variant that keeps a peak from jumping to another dip."""
    k = np.arange(avg.shape[1])
    ok = np.broadcast_to((k >= 2) & (k < avg.shape[1] - 2), avg.shape)
    if around is not None:
        ok = ok & (np.abs((k - HALF) / FS * 1e3 - np.asarray(around)[:, None]) <= width)
    i = np.where(ok, avg, np.inf).argmin(axis=1)
    amp = avg[np.arange(len(avg)), i]
    fit = np.array([float(parabola(a, np.array(k), 2)) for a, k in zip(avg, i)])
    pre = np.array([max(a[:k].max(), 0) for a, k in zip(avg, i)])
    post_i = np.array([k + a[k:].argmax() for a, k in zip(avg, i)])
    return pd.DataFrame(dict(amp=-amp, t_fit=(fit - HALF) / FS * 1e3, t_sample=(i - HALF) / FS * 1e3,
                             pre=pre, post=avg[np.arange(len(avg)), post_i],
                             t_post=(post_i - HALF) / FS * 1e3, thr=6 * noise,
                             spike=-amp > 6 * noise / np.sqrt(max(n, 1)), above=-amp > 6 * noise))


def pair_average(rec, ref, test, limit=200, raw=False, last=False):
    """PAIR then AVERAGE on a loaded recording: the first `limit` events, or the last ones."""
    ev = paired_times(rec["times"], ref, test)
    if last:
        ev = ev[(ev > HALF / FS) & (ev < rec["duration"] - 2 * HALF / FS)][-limit:]
    volt, conv = (rec["raw"], rec["conv"]) if raw else (rec["filt"], 1.0)
    avg, n = average(volt, conv, ev, limit)
    out = dict(ref=ref, test=test, avg=avg.astype(np.float32), n=n, n_events=len(ev))
    if not raw:  # peak times (ms) of the averages of the odd and the even events, a check of `table`
        half = [read_average(average(volt, conv, ev[:limit][k::2], limit)[0], rec["noise"], 1).t_fit.values
                for k in (0, 1)]
        out["split"] = np.abs(half[0] - half[1])
    return out


def process(name, named=(), follow=(), maps=None, waveforms=False):
    """Everything the claims need from one recording.

    named: (reference, test, number averaged), by label. follow: (ref, test) indices of a control's
    signals. maps: {index electrode: filled electrodes of its map, or one partner chosen in the
    control}, for the PAIR variant from the paper alone."""
    labels, raw, conv = load(name)
    filt = bandpass(raw, conv)
    noise, times, amps = detect(filt)
    r = dict(name=name, labels=labels, conv=conv, duration=raw.shape[1] / FS, noise=noise, times=times,
             amps=amps, raw=raw, filt=filt)
    r["check"] = dict(count_min=int(raw.min()), count_max=int(raw.max()),
                      flat=int((raw[:, ::100].std(axis=1) == 0).sum()), start=raw[:, :2000].copy(),
                      railed=((raw == -32768) | (raw == 32767)).sum(axis=1),
                      blocks={k: raw[:, k:k + 1000].copy() for k in check_starts(raw.shape[1])})
    ix = {x: i for i, x in enumerate(labels)}
    r["pairs"] = pair_table(times)
    r["signals"] = {k: signals(r["pairs"], times, k) for k in "aber"}
    for k in "aber":
        for s in r["signals"][k]:
            if k != "r" or len(s["electrodes"]) == 5:  # "r" is used for the groups of five only
                s["avg"] = pair_average(r, *s["top"])
    r["named"] = {}
    for a, b, limit in named:
        r["named"][a, b, limit, "filtered"] = pair_average(r, ix[a], ix[b], limit)
        r["named"][a, b, limit, "stored"] = pair_average(r, ix[a], ix[b], limit, raw=True)
    a, b = named[0][:2]
    r["named"][a, b, 200, "last"] = pair_average(r, ix[a], ix[b], 200, last=True)
    r["map_partner"] = {}
    for a, members in (maps or {}).items():
        best = max(members, key=lambda b: len(paired_times(times, ix[a], ix[b])))
        r["map_partner"][a] = best
        r["named"][a, "map", 200, "filtered"] = pair_average(r, ix[a], ix[best], 200)
    r["follow"] = {(a, b): pair_average(r, a, b) for a, b in follow}
    # variants of DETECT, where the code differs from the Methods
    r["variant"] = {}
    for label, kw in (("three samples", dict(half=1)), ("both polarities", dict(half=1, both=True))):
        _, t, _ = detect(filt, **kw)
        r["variant"][label] = t
    if waveforms:
        want = sorted({e for k in "ab" for s in r["signals"][k] for e in s["top"]})
        r["waves"] = {}
        for e in want:
            i = (times[e] * FS).astype(np.int64)  # the code truncates
            ok = (i >= 30) & (i < filt.shape[1] - 30)
            w = np.zeros((len(i), 60), np.float32)
            w[ok] = filt[e][i[ok][:, None] + np.arange(-30, 30)]
            r["waves"][e] = w
    del r["raw"], r["filt"], raw, filt
    return r


# Filled circles of the maps, from the opening comment of the claims file (index electrode first)
MAPS = {
    "1A": "F9 F10 F8 G8 E7 D4",
    "3A": "D9 C9 C10 D10 E9 E10 F8 F9 F10 G6 G7 G8 G9 H7 H8 J6",
    "4A": "B7 C9 D6 D7 D8 E3 E5 E6 E8 F6 F7 G6 G8 G9 H4 H5 H7 H9 J6 J7",
    "6D": "G5 D4 F1 F2 F3 F4 F8 G7 G8 H1 H2 H3 H4 H5 H8 H9 J3 J5",
    "7A": "K5 E2 E3 E4 F2 F3 F4 G3 G4 H3 H4 J2 J3 K4 L4",
    "7C 11": "D6 B3 B5 C4 C5 C7 C8 D5 E6 E10 G8",
    "7C 17": "D6 B3 B5 B6 B7 B8 C4 C5 C7 C8 C9 D2 D4 D5 D7 D8 D9 D10 E4 E5 E6 E7 E9 E10 F6 F8 F9 F10 F11 "
             "G6 G8",
    "7C 26": "D6 B3 B5 C3 C4 C5 C7 C8 C9 D4 D5 D8 D9 D10 E4 E6 E7 F6 F8 F9 F11 G10 G11",
}
MAPS = {k: v.split() for k, v in MAPS.items()}

# The pair of each figure (claims file, PAIR) and the further pairs of the archive's data description
FIGURE_PAIR = {"demo": ("F9", "F10"), "avg": ("D9", "F9"), "temp": ("B7", "F6"), "ttx": ("G5", "H4"),
               "short": ("K5", "H3"), "long": ("D6", "D5")}
LISTED = {
    "avg": "A6,B5 B7,D8 C4,B4 E2,E6 E5,D5 G2,H2 J7,K9 L10,H8",
    "temp": "B9,B10 C7,D8 D2,D3 E2,G2 E8,E10 F4,G4 F6,D6 K11,L10 L4,L3 M8,L9",
    "ttx": "C4,C5 D7,C8 D7,C9 D8,F8 E7,G8 F2,F4 G11,G10 H3,G3 K10,H9 K10,L10 M8,M9",
}
LISTED = {k: [tuple(p.split(",")) for p in v.split()] for k, v in LISTED.items()}
EXPERIMENT_MAP = {"avg": "3A", "temp": "4A", "ttx": "6D", "short": "7A", "long": "7C 11"}


def run_experiment(experiment):
    """Process the recordings of one experiment in order; the first is the control of the others."""
    out, follow = {}, []
    a, b = FIGURE_PAIR[experiment]
    named = [(a, b, n) for n in ((200, 800) if experiment == "avg" else (50, 100, 200))]
    named += [(x, y, 200) for x, y in LISTED.get(experiment, [])]
    m = MAPS.get(EXPERIMENT_MAP.get(experiment))
    maps = {m[0]: m[1:]} if m else None
    for name in [k for k, v in RECORDINGS.items() if v[1] == experiment]:
        control = RECORDINGS[name][2] in ("control", "30 C", "hour 0") or experiment in ("long", "short")
        r = process(name, named, follow, maps, waveforms=control)
        if not out and experiment in ("temp", "ttx"):
            follow = sorted({s["top"] for k in "ab" for s in r["signals"][k]})
        if not out and maps:
            maps = {m[0]: [r["map_partner"][m[0]]]}
        out[name] = r
    return out


def run_all(workers=2):
    """All recordings, two experiments at a time (each holds one recording, up to 5 GB)."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    todo = ["long", "ttx", "demo", "temp", "short", "avg"]
    out = {}
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as pool:
        for part in pool.map(run_experiment, todo):
            out.update(part)
    return {k: out[k] for k in RECORDINGS}


# Spike sorting, ported from sort_spikes, optics.py and skimage_sub.py of the code

def _upsample_matrix():
    from scipy import interpolate
    x, xnew = np.arange(60), np.linspace(0, 60, 300)
    return np.array([interpolate.splev(xnew, interpolate.splrep(x, row, s=0)) for row in np.eye(60)])


@numba.njit
def _optics(p, eps, m):
    """The code's OPTICS: always continue at the nearest-by-reachability unprocessed neighbour."""
    n = len(p)
    core = np.full(n, np.nan)
    reach = np.full(n, np.inf)
    done = np.zeros(n, np.bool_)
    order = np.empty(n, np.int64)
    for i in range(n):
        best = np.full(m, np.inf)
        inside = 0
        for j in range(n):
            d = np.sqrt((p[i, 0] - p[j, 0]) ** 2 + (p[i, 1] - p[j, 1]) ** 2)
            if d <= eps:
                inside += 1
            if d < best[m - 1]:
                k = m - 1
                while k > 0 and best[k - 1] > d:
                    best[k] = best[k - 1]
                    k -= 1
                best[k] = d
        if inside >= m:
            core[i] = best[m - 1]
    c = 0
    for start in range(n):
        if done[start]:
            continue
        if not core[start] <= eps:
            done[start] = True
            continue
        point = start
        while not done[point]:
            done[point] = True
            order[c] = point
            c += 1
            best, nxt = np.inf, point
            for j in range(n):
                if done[j]:
                    continue
                d = np.sqrt((p[point, 0] - p[j, 0]) ** 2 + (p[point, 1] - p[j, 1]) ** 2)
                if d > eps:
                    continue
                v = max(d, core[point])
                if v < reach[j]:
                    reach[j] = v
                if reach[j] < best:
                    best, nxt = reach[j], j
            point = nxt
    return order[:c], reach, core


def sort_units(waves):
    """Unit label of each spike of one electrode (sort_spikes of the code; -1 is noise)."""
    n = len(waves)
    if n < 5:
        return np.zeros(n, int)
    w = waves @ _upsample_matrix()
    w = w - w.mean(axis=0)
    _, vec = np.linalg.eigh(w.T @ w)
    p = w @ vec[:, ::-1][:, :2]
    order, reach, core = _optics(p, 3000.0, 5)

    def extract(eps):
        lab, c = -np.ones(n, int), -1
        for e in order:
            if reach[e] > eps:
                if core[e] <= eps:
                    c += 1
                    lab[e] = c
            else:
                lab[e] = c
        return lab
    r = reach[order]
    fin = r[np.isfinite(r)]
    if len(fin) < 2:
        return extract(300.0)
    lo, hi = np.percentile(fin, 15), np.percentile(fin, 85)
    try:
        thr = 8.5 * stats.tstd(fin, (lo, hi)) + np.median(fin)
    except ValueError:
        return extract(300.0)
    # peak_local_max(reach, min_distance=4, threshold_abs=thr, threshold_rel=0)
    im = np.where(r == ndimage.maximum_filter(r, size=9, mode="constant"), r, 0.0)
    im[:4] = im[-4:] = 0
    peaks = np.where(im > thr)[0]
    split = np.where(np.diff(peaks) > 0.05 * len(r))[0] + 1
    vals = [x.max() for x in np.split(r[peaks], split) if len(x)]
    return extract(min(0.9 * min(vals) if vals else 0.5 * r[-1], 3000.0))


# The paper's own sorting code, run beside `sort_units` as a check of the port

CODE = "https://raw.githubusercontent.com/dbridges/mea-tools/047958363df9d02ac5c33d28d8f2835a001c27cb/pymea/"


def original_sorter():
    """sort_spikes of the code with its own optics.py and skimage_sub.py, fetched at the pinned commit.

    Two repairs let them run on current packages: names that SciPy no longer re-exports from NumPy are
    taken from NumPy, and single points are passed to the ball tree as one-row arrays. The principal
    components use the exact solver, as scikit-learn's present default can be a random one. The body of
    sort_spikes is repeated here, since pymea.py imports a compiled module. Returns a function of the
    waveforms of one electrode, like `sort_units`."""
    import types
    from sklearn.decomposition import PCA
    text = requests.get(CODE + "optics.py", timeout=60).text
    text = re.sub(r"scipy\.(zeros|ones|inf|nan|array|iterable|maximum|minimum)\b", r"np.\1", text)
    text = text.replace("class setOfObjects(BallTree):", """class OneRow(BallTree):
    def query(self, x, k):
        return BallTree.query(self, np.atleast_2d(x), int(k))

    def query_radius(self, x, r, count_only):
        return BallTree.query_radius(self, np.atleast_2d(x), r, count_only=bool(count_only))


class setOfObjects(OneRow):""")
    optics, peaks = types.ModuleType("optics"), types.ModuleType("skimage_sub")
    exec(compile(text, "optics.py", "exec"), optics.__dict__)
    exec(compile(requests.get(CODE + "skimage_sub.py", timeout=60).text, "skimage_sub.py", "exec"), peaks.__dict__)

    def sort(waves):
        opt = optics.OPTICS(300, 5)
        opt.fit(PCA(n_components=2, svd_solver="full").fit_transform(waves @ _upsample_matrix()))
        reach = opt._reachability[opt._ordered_list]
        fin = reach[np.isfinite(reach)]
        thr = 8.5 * stats.tstd(fin, (np.percentile(fin, 15), np.percentile(fin, 85))) + np.median(fin)
        top = peaks.peak_local_max(reach, min_distance=4, threshold_abs=thr, threshold_rel=0).flatten()
        split = np.where(np.diff(top) > 0.05 * len(reach))[0] + 1
        vals = [np.max(x) for x in np.split(reach[top], split) if len(x) > 0]
        opt.extract(0.9 * np.min(vals) if vals else 0.5 * reach[-1])
        return opt.labels_
    return sort


def compare_sorters(waves):
    """Units found by the code and by the port, the share of spikes labelled alike, for each electrode."""
    sort = original_sorter()
    out = []
    for w in waves:
        a, b = sort(w), sort_units(w)
        out.append((len(w), len(set(a[a >= 0])), len(set(b[b >= 0])), float(np.mean(a == b))))
    return out


# Measures shared by several claims

def index_of(rec):
    return {x: i for i, x in enumerate(rec["labels"])}


def table(rec, average_record, around=None, width=0.5):
    """read_average of a stored average, with the electrodes' labels as index."""
    a = average_record
    t = read_average(a["avg"].astype(float), rec["noise"], a["n"], around, width).set_index(pd.Index(rec["labels"]))
    if "split" in a:  # variant of CONSTITUENTS (b): peak time equal to 0.1 ms in both halves of the events
        t["stable"] = t.spike & (a["split"] < 0.1)
    return t


def distance(a, b):
    """Straight-line distance (um) at the 100-um pitch of the Methods. Columns A to M without I."""
    col = "ABCDEFGHJKLM"
    return 100 * np.hypot(col.index(a[0]) - col.index(b[0]), int(a[1:]) - int(b[1:]))


def latency_change(control, condition, index, electrodes, t="t_fit", origin=False):
    """SLOPE: fit of (control latency - latency in the condition) on the control latency."""
    e = [index] + [x for x in electrodes if x != index]
    x = (control.loc[e, t] - control.loc[index, t]).values
    y = x - (condition.loc[e, t] - condition.loc[index, t]).values
    if len(e) < 3 or np.ptp(x) == 0:
        return dict(m=np.nan, r2=np.nan, n=len(e), se=np.nan, x=x, y=y)
    if origin:
        m = (x * y).sum() / (x * x).sum()
        return dict(m=m, r2=np.nan, n=len(e), se=np.nan, x=x, y=y)
    f = stats.linregress(x, y)
    return dict(m=f.slope, r2=f.rvalue**2, n=len(e), se=f.stderr, x=x, y=y)


def speed_change(m):
    """Methods: percent change in propagation velocity from a slope m."""
    return 100 / (1 - m) - 100


def pair_spikes(rec, a, b):
    """Spike numbers of a and b in the isolated two-spike events of FIND."""
    return _two_spike_events(rec["times"][a], rec["times"][b], TAG)
