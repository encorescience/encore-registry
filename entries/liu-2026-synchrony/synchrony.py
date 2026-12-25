"""Loading and measures for DANDI:001788 (Liu, Worthy & Emanuel 2026, doi:10.1113/jp290937).

Where a parameter comes from is said beside it: "criterion" is the claims file
(claims/liu-2026-synchrony.yaml, which cites the paper or its code), "Methods" is the paper,
"assumption" is a choice the paper leaves open, and "standard" is a choice that cannot change a
result.
"""
import io
import json
import pickle
import struct
import urllib.request
import zlib
from collections import OrderedDict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import requests
from numba import njit
from scipy import ndimage, optimize, signal, stats

DANDISET, VERSION = "001788", "0.260921.1942"
API = f"https://api.dandiarchive.org/api/dandisets/{DANDISET}/versions/{VERSION}"
BLOBS = "https://api.dandiarchive.org/api/assets/{}/download/"

FIRST_PULSE = 1.0      # s after the trial's start_time (code: 20 ms bins, first pulse at bin 50)
BIN = 0.02             # s (Methods, Analysis of optically evoked spiking activity)
BASE = (-0.8, 0.0)     # s before the first pulse (same passage)
ONSET, SUSTAINED, STIM = (0, .06), (.2, .5), (0, .5)   # criterion (Results, paragraph 6)
FS_AP, FS_LFP = 30000, 2500          # Hz (files and Methods agree)
N_CH = 210             # channels read, from the tip up: 0 to 2,100 um, past the 1,600 um the probe
                       # was advanced to (Methods, In vivo cortex electrophysiology)
ROW_UM = 20.0          # Neuropixels 1.0: two channels per 20 um row, channel 0 at the tip. The files
                       # give no electrode positions, so this standard layout is an assumption.
LAYERS = {"l23": (119, 416.5), "l4": (416.5, 535.5), "l5": (535.5, 952), "l6": (952, 1200)}  # Methods
L4_CENTRE = 476.0      # um (Methods)

# S1 region by session: the files do not say which paw was stimulated. From the session lists of the
# paper's code, plot_Fig7B_LFP_avg.ipynb, as copied in the header of the claims file.
HINDPAW = {"BTT1_day3", "BUF4_day2", "BTT3_day2", "BRO3_day3",
           "BTR5_day1", "BTM2_day1", "BTN4_day1", "BTK4_day2", "BTM3_day1"}


# --- Reading -------------------------------------------------------------------------------------

class RangeFile:
    """A read-only file over HTTP range requests, with a block cache, for h5py."""

    def __init__(self, url, block=1 << 16, keep=1500):
        self.url, self.block, self.keep = url, block, keep
        self.s = requests.Session()
        self.s.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=32, max_retries=5))
        self.size = int(self.s.head(url, timeout=60).headers["Content-Length"])
        self.pos, self.cache = 0, OrderedDict()

    def get(self, start, n):
        for attempt in range(6):
            try:
                r = self.s.get(self.url, headers={"Range": f"bytes={start}-{start + n - 1}"}, timeout=60)
                r.raise_for_status()
                if len(r.content) == n:
                    return r.content
            except requests.RequestException:
                if attempt == 5:
                    raise
        raise OSError(f"short read of {self.url} at {start}")

    def seek(self, o, whence=0):
        self.pos = o if whence == 0 else self.pos + o if whence == 1 else self.size + o
        return self.pos

    def tell(self):
        return self.pos

    def read(self, n=-1):
        n = self.size - self.pos if n < 0 else min(n, self.size - self.pos)
        if n <= 0:
            return b""
        if n > 4 * self.block:
            out = self.get(self.pos, n)
        else:
            a, b = self.pos // self.block, (self.pos + n - 1) // self.block
            parts = []
            for i in range(a, b + 1):
                if i not in self.cache:
                    st = i * self.block
                    self.cache[i] = self.get(st, min(self.block, self.size - st))
                    if len(self.cache) > self.keep:
                        self.cache.popitem(last=False)
                parts.append(self.cache[i])
            o = self.pos - a * self.block
            out = b"".join(parts)[o:o + n]
        self.pos += n
        return out

    def readinto(self, b):
        d = self.read(len(b))
        b[:len(d)] = d
        return len(d)


def assets():
    with urllib.request.urlopen(f"{API}/assets/?page_size=1000") as r:
        return {a["path"]: a["asset_id"] for a in json.load(r)["results"]}


def open_nwb(asset_id):
    r = requests.head(BLOBS.format(asset_id), allow_redirects=False, timeout=60)
    f = RangeFile(r.headers["location"].split("?")[0])
    return h5py.File(f, "r", rdcc_nbytes=0), f


def read_tables(item):
    """Subject, trials and spikes of one file. Spike times are in seconds on the trials' clock."""
    path, asset = item
    h, _ = open_nwb(asset)
    s = h["general/subject"]
    tr = h["intervals/trials"]
    label = [k for k in tr if k in ("cond", "trial_type")][0]
    u = h["units"]
    idx = u["spike_times_index"][:].astype(int)
    d = dict(path=path, asset=asset, subject=s["subject_id"][()].decode(), geno=s["description"][()].decode(),
             sex=s["sex"][()].decode(), session=h["general/session_id"][()].decode(),
             start=tr["start_time"][:], stop=tr["stop_time"][:], label=tr[label][:].astype(int),
             label_column=label, label_description=str(tr[label].attrs["description"]),
             units=np.split(u["spike_times"][:], idx[:-1]), quality=set(u["quality"][:]),
             unit_columns=sorted(k for k in u), locations=set(
                 h["general/extracellular_ephys/electrodes/location"][:]))
    parts = d["session"].split("_")
    d["name"] = "_".join(parts[-2:])
    if "ElectricalSeries" in h["acquisition"]:
        for k, p in (("ap", "acquisition/ElectricalSeries"), ("lfp", "processing/ecephys/LFP/ElectricalSeries")):
            x = h[p + "/data"]
            d[k] = dict(samples=x.shape[0], channels=x.shape[1], rate=float(h[p + "/starting_time"].attrs["rate"]),
                        conversion=float(x.attrs["conversion"]), unit=str(x.attrs["unit"]),
                        seconds=x.shape[0] / float(h[p + "/starting_time"].attrs["rate"]))
    return d


def region(d):
    return "hindpaw" if d["name"] in HINDPAW else "forepaw"


def chunk_index(h, f, dset, rows, n_ch=N_CH):
    """Byte offset and size of the chunks of the given chunk rows, {row: [(offset, size), ...]}.

    The chunk index (a version 1 B-tree) is read level by level with parallel requests, following only
    the branches that hold the rows asked for. h5py's own lookup reads the index from its start for
    every chunk, minutes per file over HTTP."""
    d = h[dset]
    ct, cc = d.chunks
    parent = h[dset.rsplit("/", 1)[0]]
    head = f.get(parent.id.links.get_info(b"data").u, 4096)        # the dataset's object header
    at = head.index(struct.pack("<III", ct, cc, d.dtype.itemsize)) - 11      # the data layout message
    assert head[at:at + 3] == bytes([3, 2, 3])                               # version 3, chunked, rank 2 + 1
    nodes = [struct.unpack("<Q", head[at + 3:at + 11])[0]]
    want = np.array(sorted(rows))
    found = {}
    with ThreadPoolExecutor(24) as pool:
        while nodes:
            below = []
            for b in pool.map(lambda a: f.get(a, 2616), nodes):              # 64 entries of 40 bytes
                assert b[:5] == b"TREE\x01"
                level, n = b[5], struct.unpack("<H", b[6:8])[0]
                keys = [struct.unpack("<IIQQQ", b[24 + 40 * i:56 + 40 * i]) for i in range(n + 1)]
                child = [struct.unpack("<Q", b[56 + 40 * i:64 + 40 * i])[0] for i in range(n)]
                for i in range(n):
                    lo, hi = keys[i][2] // ct, keys[i + 1][2] // ct
                    if level and np.any((want >= lo) & (want <= hi)):
                        below.append(child[i])
                    elif not level and lo in rows and keys[i][3] < n_ch:
                        found[lo, keys[i][3] // cc] = (child[i], keys[i][0])
            nodes = below
    n_col = -(-n_ch // cc)
    return {r: [found[r, j] for j in range(n_col)] for r in want.tolist()}


def read_rows(h, f, dset, rows, n_ch=N_CH):
    """Yield (first sample, samples x n_ch int16) for the given chunk rows of a gzipped dataset."""
    d = h[dset]
    ct, cc = d.chunks
    cols = range(0, n_ch, cc)
    rows = list(rows)
    info_of = chunk_index(h, f, dset, set(rows), n_ch)
    pool = ThreadPoolExecutor(6)

    def fetch(r):
        info = info_of[r]
        a, b = min(i[0] for i in info), max(i[0] + i[1] for i in info)
        if b - a < 1.5 * sum(i[1] for i in info):                 # neighbours in the file: one request
            raw = f.get(a, b - a)
            parts = [raw[o - a:o - a + n] for o, n in info]
        else:
            parts = [f.get(o, n) for o, n in info]
        out = np.empty((ct, len(cols) * cc), "i2")
        for j, p in enumerate(parts):
            out[:, j * cc:(j + 1) * cc] = np.frombuffer(zlib.decompress(p), "i2").reshape(ct, cc)
        n = min(ct, d.shape[0] - r * ct)
        return r * ct, out[:n, :n_ch]

    for k in range(0, len(rows), 6):                      # six rows in memory at a time
        yield from pool.map(fetch, rows[k:k + 6])
    pool.shutdown()


# --- Waveforms and LFP ---------------------------------------------------------------------------

PRE, POST = 30, 60     # samples of waveform kept around a spike time (1 and 2 ms; standard)
MAX_SPIKES = 150       # spikes averaged per unit (standard)
N_ROWS = 24            # chunk rows of raw data read per session (about 57 s; standard)


def raw_clock(d, h, f, n_rows=8):
    """The raw streams' clock against the spike times.

    The files give the raw streams a start of 0 s and a rate of exactly 30,000 (and 2,500) Hz, but the
    spikes appear in the raw data earlier than their stored times, steadily more so through a session. In
    `n_rows` pieces of 2.4 s spread over the session, the lag is found at which large negative
    deflections (below -6 robust SD on any channel) line up best with the stored spike times. Returns
    the times (s), the lags (AP samples, raw minus stored), the slope and intercept of a line, and the
    pieces themselves in the band the two raw streams share (300 to 500 Hz), at 2,500 Hz, for lfp_offset."""
    dset = "acquisition/ElectricalSeries/data"
    ct = h[dset].chunks[0]
    rows = np.linspace(1, h[dset].shape[0] // ct - 2, n_rows).astype(int)
    st = np.sort(np.concatenate(d["units"])) * FS_AP
    lags = np.arange(-6000, 601)
    at, best, pieces = [], [], []
    sos = signal.butter(3, (300, 500), "bandpass", fs=FS_AP, output="sos")
    for t0, x in read_rows(h, f, dset, rows, 180):
        k = -t0 % 12                                                  # LFP sample j is AP sample 12 j
        pieces.append(((t0 + k) // 12, signal.sosfiltfilt(sos, (x[:, 0::2].astype("f4") + x[:, 1::2]) / 2, axis=0)[k::12].T))
        x = x.astype("f4")
        x -= np.median(x, axis=1, keepdims=True)
        x -= np.median(x, axis=0)
        z = x / (np.median(np.abs(x), axis=0) / 0.6745)
        hit = np.convolve((z.min(1) < -6).astype(float), np.ones(5) / 5, "same")
        s = np.round(st[(st > t0 + 6010) & (st < t0 + len(x) - 610)] - t0).astype(int)
        v = np.array([hit[s + k].mean() for k in lags])
        at.append((t0 + len(x) / 2) / FS_AP)
        best.append(lags[np.argmax(v)])
    at, best = np.array(at), np.array(best, float)
    fit = stats.theilslopes(best, at)
    return at, best, fit[0], fit[1], pieces


def lfp_offset(row, pieces, reach=100):
    """Position of an event in the LFP stream minus its position in the AP stream (LFP samples), whose stated
    starts are both 0 s; negative when the LFP stream started later. For each piece, the lag at which the two agree best in the band they share, on the same channels."""
    sos = signal.butter(3, (300, 500), "bandpass", fs=FS_LFP, output="sos")
    out = []
    for j0, a in pieces:
        n = a.shape[1]
        b = signal.sosfiltfilt(sos, row[:len(a), j0:j0 + n], axis=1)
        lags = np.arange(-reach, reach + 1)
        a = a[:, 200:n - 200]
        c = [np.sum(a * b[:, 200 + k:n - 200 + k]) for k in lags]
        out.append(lags[np.argmax(c)])
    return np.array(out)


def waveforms(d, h, f, clock):
    """Mean raw waveform of every unit on N_CH channels, from chunk rows chosen so that as many units
    as possible have 50 spikes. Returns units x channels x samples and the spikes averaged."""
    dset = "acquisition/ElectricalSeries/data"
    ct = h[dset].chunks[0]
    n_rows = h[dset].shape[0] // ct
    s = [np.round(u * (FS_AP + clock[2]) + clock[3]).astype(np.int64) for u in d["units"]]
    c = np.array([np.bincount(x[x < ct * n_rows] // ct, minlength=n_rows) for x in s])
    have, pick = np.zeros(len(s)), []
    for _ in range(N_ROWS):
        gain = np.minimum(have[:, None] + c, 50).sum(0) - np.minimum(have, 50).sum()
        gain[pick] = -1
        j = int(np.argmax(gain + 1e-6 * c.sum(0)))
        pick.append(j)
        have += c[:, j]
    total, n = np.zeros((len(s), N_CH, PRE + POST)), np.zeros(len(s), int)
    for t0, x in read_rows(h, f, dset, sorted(pick)):
        for i, si in enumerate(s):
            q = si[(si >= t0 + PRE) & (si < t0 + len(x) - POST)] - t0
            for a in q[:MAX_SPIKES - n[i]]:
                total[i] += x[a - PRE:a + POST].T
            n[i] += len(q[:MAX_SPIKES - n[i]])
    w = total / np.maximum(n, 1)[:, None, None]
    return (w - np.median(w, axis=1, keepdims=True)).astype("f4"), n


def unit_shape(w):
    """Peak channel (largest peak-to-peak) and trough-to-peak time in ms on it (Methods, Laminar and
    cell-type identification)."""
    w = w - w[..., :12].mean(-1, keepdims=True)
    ch = np.argmax(np.ptp(w, axis=-1), axis=1)
    x = w[np.arange(len(w)), ch]
    up = signal.resample_poly(x, 10, 1, axis=1)          # interpolated tenfold (standard)
    a, b = (PRE - 15) * 10, (PRE + 21) * 10              # trough within 0.5 ms before to 0.7 ms after
    tr = a + np.argmin(up[:, a:b], axis=1)
    pk = np.array([t + np.argmax(u[t:t + 450]) for t, u in zip(tr, up)])      # peak within 1.5 ms
    return ch, (pk - tr) / (10 * FS_AP) * 1e3, x


def lfp_epochs(h, f, clock, onsets, label, conds, window=(-1.0, 1.0)):
    """Trial-averaged LFP, conditions x rows x samples, two channels per 20 um row averaged. Trial times are
    taken to LFP samples with the clock from raw_clock and the start offset from lfp_offset.

    Returns the average filtered as for the LFP measures (1 to 250 Hz, third-order Butterworth,
    Methods; zero-phase, criterion) and as for the CSD (low-pass 250 Hz, third-order Butterworth,
    Methods, Laminar and cell-type identification)."""
    dset = "processing/ecephys/LFP/ElectricalSeries/data"
    n = h[dset].shape[0]
    ct = h[dset].chunks[0]
    row = np.empty((N_CH // 2, n), "f4")
    for t0, x in read_rows(h, f, dset, range(-(-n // ct))):
        row[:, t0:t0 + len(x)] = ((x[:, 0::2].astype("f4") + x[:, 1::2]) / 2).T
    lags = lfp_offset(row, clock[4])
    corrected = onsets * (FS_LFP + clock[2] / 12) + np.median(lags)
    i0 = np.round(corrected + window[0] * FS_LFP).astype(int)
    m = int(round((window[1] - window[0]) * FS_LFP))
    ok = (i0 >= 0) & (i0 + m <= n)
    band = signal.butter(3, (1, 250), "bandpass", fs=FS_LFP, output="sos")
    low = signal.butter(3, 250, "lowpass", fs=FS_LFP, output="sos")
    out = np.zeros((2, len(conds), len(row), m), "f4")
    # check: averages under the stated and the corrected clock, for the first and the last 100 trials
    o = np.argsort(onsets)
    sets = [[[a for a in np.round(c[o][q] + window[0] * FS_LFP).astype(int) if a >= 0 and a + m <= n]
             for q in (slice(100), slice(-100, None))] for c in (onsets * FS_LFP, corrected)]
    check = np.zeros((2, 2, len(row), m), "f4")
    for r, x in enumerate(row):
        for k, sos in enumerate((band, low)):
            y = signal.sosfiltfilt(sos, x)
            for c, cond in enumerate(conds):
                out[k, c, r] = np.mean([y[a:a + m] for a in i0[ok & (label == cond)]], 0)
            if k == 0:
                for u in range(2):
                    for v in range(2):
                        check[u, v, r] = np.mean([y[a:a + m] for a in sets[u][v]], 0)
    return out, int((~ok).sum()), lags, check


def read_raw(d):
    """Waveforms and LFP averages of one session with raw data."""
    h, f = open_nwb(d["asset"])
    clock = raw_clock(d, h, f)
    w, n = waveforms(d, h, f, clock)
    pads = (d["stop"] - d["start"]) < 4             # the pad trials last 3 s, paw-centre trials 5.5 s
    lfp, dropped, lags, check = lfp_epochs(h, f, clock, d["start"][pads] + FIRST_PULSE, d["label"][pads], range(10))
    ch, t2p, peak = unit_shape(w)
    return dict(name=d["name"], clock=clock[:4], lfp_lags=lags, lfp_check=check[:, :, 30:80], channel=ch, t2p=t2p, waveform=peak, n_spikes=n, amplitude=np.ptp(peak, axis=1),
                lfp=lfp[0].copy(), lfp_low=lfp[1].mean(0), lfp_dropped=dropped)     # lfp_low: over all conditions


def load_raw(sessions, workers=3):
    """read_raw for every session that holds raw data, a few at a time (see its memory use, about 2 GB each)."""
    with ProcessPoolExecutor(workers) as pool:
        return {r["name"]: r for r in pool.map(read_raw, sessions)}


def load_tables(workers=8):
    with ProcessPoolExecutor(workers) as pool:
        return {d["name"]: d for d in pool.map(read_tables, sorted(assets().items()))}


# --- Depth and layers ----------------------------------------------------------------------------

def csd(low):
    """Current source density, -d2V/dz2, of a rows x time average (rows from the tip up), after the
    potential is smoothed along the probe (Gaussian, SD 3 rows, 60 um). A sink is negative."""
    v = ndimage.gaussian_filter1d(low, 3, axis=0, mode="nearest")
    return -np.gradient(np.gradient(v, axis=0), axis=0)


def layer4_row(low, rows=(35, 65)):
    """The centre row of the earliest current sink after the first pulse, and its latency (ms).

    Methods: layer IV's centre is "the depth corresponding to the earliest current sink". They describe skin
    indentation; the criterion's fallback, the first laser pulse, is used, as no indentation is in the files.
    How the earliest sink is found is not stated (assumption). Here: the CSD of the average over all 300
    trials, less its mean in the 50 ms before the pulse, 700 to 1,300 um above the tip (the probe was advanced
    to 1,600 um, which puts 476 um of depth near 1,124 um above it); the sink starts when any depth from 5 ms
    on passes 15% of the largest sink by 35 ms and six SD of the values before the pulse; its centre is the
    amplitude-weighted mean of the contiguous rows above half the peak of the first 6 ms of the sink. The
    smoothing, the 15%, the rows and the 6 ms were chosen from a grid as the ones that come closest to the
    layer IV depths the authors registered (from the unit depths in their repository), before any layer
    result was computed with them; the claims' tests were not used."""
    t = np.arange(low.shape[1]) / FS_LFP - 1.0
    q = (t >= -0.5) & (t < 0.035)
    c, t = csd(low[:, q]), t[q]
    c = c - c[:, (t >= -0.05) & (t < 0)].mean(1, keepdims=True)
    noise = c[rows[0]:rows[1], t < 0].std(1).max()
    w = np.flatnonzero(t >= 0.005)
    k = -c[rows[0]:rows[1]][:, w]
    on = int(np.argmax(k.max(0) > max(0.15 * k.max(), 6 * noise)))
    y = k[:, on:on + 15].mean(1)
    a = b = int(y.argmax())
    half = 0.5 * y.max()
    while a > 0 and y[a - 1] > half:
        a -= 1
    while b < len(y) - 1 and y[b + 1] > half:
        b += 1
    i = np.arange(a, b + 1)
    return rows[0] + float((i * y[i]).sum() / y[i].sum()), float(t[w[on]] * 1e3)


def depth_of_row(row, l4_row):
    """Depth below the surface (um) once layer IV's centre is put at 476 um (Methods)."""
    return L4_CENTRE + (l4_row - np.asarray(row, float)) * ROW_UM


def layer_of(depth):
    out = np.full(len(depth), "", object)
    for k, (a, b) in LAYERS.items():
        out[(depth >= a) & (depth < b)] = k
    return out


# --- Paw-centre sessions --------------------------------------------------------------------------

def realign(d, units=None, template=None, grid=0.005):
    """First-pulse times of a paw-centre session, found from its own spikes.

    Five of the six ALC files carry the trial times of another session (a finding of the notebook). All sessions ran the
    same protocol, four blocks of 50 trials 5.5 s apart, so the stated table is kept as a template and moved
    as a whole to where the pooled spikes of the session rise most in the 10 to 60 ms after the first
    pulse against the 0.8 s before it; each block is then moved by up to 0.18 s more. Returns the times, the
    shift (s), the block shifts, the score of the shift (a z-score under a Poisson count) and the best
    score more than 1 s away from it and from it plus a whole number of trials (which leaves most trials aligned)."""
    use = d["units"] if units is None else [d["units"][i] for i in units]
    st = np.sort(np.concatenate(use))
    on = d["start"] + FIRST_PULSE if template is None else template
    end = max(u[-1] for u in d["units"] if len(u))
    n = int(end / grid) + 400
    C = np.r_[0, np.cumsum(np.bincount((st / grid).astype(int), minlength=n))].astype(float)
    a, b, w = int(round(.01 / grid)), int(round(.06 / grid)), int(round(.8 / grid))

    def rise(shifts, ev):
        i = np.round((ev[:, None] + shifts[None]) / grid).astype(int)
        ok = (i > w) & (i < n - b)
        i = np.clip(i, w, n - b - 1)
        base = (C[i] - C[i - w]) / w * (b - a)
        return (ok * (C[i + b] - C[i + a] - base)).sum(0) / np.sqrt(np.maximum((ok * base).sum(0), 1))
    s = np.arange(-on[0] + 1, end - on[-1], grid)              # shifts that keep every trial in the recording
    r = rise(s, on)
    shift, score = s[np.argmax(r)], r.max()
    block = np.repeat(np.arange(4), 50)
    fine = np.arange(-.18, .1801, grid)
    moves = np.array([fine[np.argmax(rise(shift + fine, on[block == k]))] for k in range(4)])
    every = np.median(np.diff(on))
    away = np.abs((s - shift + every / 2) % every - every / 2) > 1
    return on + shift + moves[block], shift, moves, score, r[away].max()


# --- ZETA test -----------------------------------------------------------------------------------

@njit(cache=False)
def _peak(sp, ev, dur):
    """Largest absolute deviation, from a uniform spread, of the pooled spike times after the events,
    with the ends of the window (0 and dur) as two more points, as in zetapy."""
    n = 2
    for e in ev:
        n += max(0, np.searchsorted(sp, e + dur) - np.searchsorted(sp, e, side="right"))
    x = np.empty(n)
    x[0], x[1], k = 0.0, dur, 2
    for e in ev:
        for i in range(np.searchsorted(sp, e, side="right"), np.searchsorted(sp, e + dur)):
            x[k] = sp[i] - e
            k += 1
    x.sort()
    x = np.arange(1, n + 1) / n - x / dur
    return np.abs(x - x.mean()).max()


@njit(cache=False)
def _zeta(sp, ev, dur, jit):
    """Observed and resampled peaks of the one-sample ZETA test with data stitching, as in zetapy."""
    peaks = np.full(jit.shape[1] + 1, np.nan)
    lo, hi = max(sp[0], ev[0] - dur * 10), ev[-1] + dur * 10
    sp = sp[np.searchsorted(sp, lo):np.searchsorted(sp, hi, side="right")]
    if len(sp) < 3:
        return peaks
    # stitch: the windows after each event are put end to end, with the spikes before and after them
    T = len(ev)
    out = np.empty(2 * len(sp))
    pe = np.empty(T)
    n, last, t = 0, 0, 0.0
    first, t_first = -1, 0.0
    for i in range(T):
        a = np.searchsorted(sp, ev[i], side="right")
        b = np.searchsorted(sp, ev[i] + dur, side="right")
        if i > 0:
            gap = ev[i] - ev[i - 1]
            if dur > gap:                       # overlapping windows: each spike once
                a = max(a, last + 1)
                t += gap
            else:
                t += dur
        pe[i] = t
        if b > a:
            if i == 0:
                a = 0
            if first < 0:
                first, t_first = a, t
            for j in range(a, b):
                out[n] = sp[j] - ev[i] + t
                n += 1
            last = b - 1
    if first > 0:                               # spikes before the first window that holds any
        for j in range(first):
            out[n] = sp[j] - sp[first] + t_first
            n += 1
    for j in range(np.searchsorted(sp, ev[-1] + dur, side="right"), len(sp)):
        out[n] = sp[j] - ev[-1] + pe[-1]
        n += 1
    ps = np.sort(out[:n])
    peaks[0] = _peak(ps, pe, dur)
    for r in range(jit.shape[1]):
        peaks[r + 1] = _peak(ps, pe + jit[:, r], dur)
    return peaks


def zeta_p(spikes, events, dur=None, rng=None, resamplings=100, jitter=None):
    """p-value of the ZETA test (Montijn et al. 2021; Methods), as zetapy 4.2 computes it.

    100 resamplings, jitters uniform within twice the window, stitching and the Gumbel approximation are
    the toolbox's defaults. dur=None is the toolbox's default window, the shortest time between events.
    Compiled here because the claims need some 100,000 tests; the notebook compares it with zetapy."""
    ev = np.sort(events)
    if dur is None:
        dur = np.diff(ev).min()
    if len(spikes) < 3 or len(ev) < 3:
        return 1.0
    if jitter is None:
        jitter = rng.random((resamplings, len(ev))).T
    pk = _zeta(spikes, ev, float(dur), dur * 2.0 * (jitter - 0.5) * 2)
    if np.isnan(pk[0]):
        return 1.0
    r = np.unique(pk[1:])
    if len(r) < 2:
        return 1.0
    m, v = r.mean(), r.var(ddof=1)
    beta = np.sqrt(6 * v) / np.pi
    mode = m - np.euler_gamma * beta
    p = -np.expm1(-np.exp(-(pk[0] - mode) / beta))
    return float(p)


# --- Rates and z-scores --------------------------------------------------------------------------

def counts(spikes, onsets, edges):
    """Trials x bins spike counts, bins relative to each onset."""
    i = np.searchsorted(spikes, (onsets[:, None] + edges[None, :]).ravel()).reshape(len(onsets), -1)
    return np.diff(i, axis=1)


EDGES = np.round(np.arange(-40, 26) * BIN, 6)          # 40 baseline bins, then 25 bins of 20 ms


def zscores(c, label, conds=range(10)):
    """z-scored mean rate per condition and bin of one unit under the three readings of the criterion
    of fig6a-onset-interaction, {reading: conditions x 25 bins}, from trials x 65 bin counts."""
    base, resp = c[:, :40].astype(float), c[:, 40:].astype(float)
    out = {k: np.full((len(conds), 25), np.nan) for k in "abc"}
    m, s = base.mean(1), base.std(1)
    M, SD = base.mean(), base.std()
    for j, k in enumerate(conds):
        q = label == k
        ok = q & (s > 0)                                     # (a) trials with a silent baseline left out
        if ok.any():
            out["a"][j] = ((resp[ok] - m[ok, None]) / s[ok, None]).mean(0)
        if SD > 0:
            out["b"][j] = (resp[q].mean(0) - M) / SD
        h = base[q].mean(0)
        if h.std() > 0:
            out["c"][j] = (resp[q].mean(0) - h.mean()) / h.std()
    return out


# --- Linear mixed models -------------------------------------------------------------------------

class LMM:
    """REML fit of y ~ X with random effects by animal, as lme4's lmer, with Satterthwaite's degrees of
    freedom, as lmerTest (Kuznetsova et al. 2017). R is not available in a locked Python environment.

    With `cond` (0 or 1 per row) the random part is (cond|animal) + (1|animal:unit), for two rows per
    unit; without it, (1|animal). The notebook checks it against the tables of the paper's appendix."""

    def __init__(self, y, X, names, animal, unit=None, cond=None):
        X, y = np.asarray(X, float), np.asarray(y, float)
        self.names, self.n, self.p = list(names), len(y), X.shape[1]
        a = np.unique(animal, return_inverse=True)[1]
        self.two = cond is not None
        Z = np.column_stack([np.ones(len(y)), cond]) if self.two else np.ones((len(y), 1))
        q = self.q = Z.shape[1]
        D = np.column_stack([Z, X, y])
        self.S, self.R, self.nu = [], [], []
        for g in range(a.max() + 1):
            d = D[a == g]
            if self.two:                      # per unit, the sum and the difference of its two rows
                o = np.lexsort((np.asarray(cond)[a == g], np.asarray(unit)[a == g]))
                assert np.all(np.asarray(unit)[a == g][o][::2] == np.asarray(unit)[a == g][o][1::2])
                d = d[o]
                s, r = (d[::2] + d[1::2]) / np.sqrt(2), (d[1::2] - d[::2]) / np.sqrt(2)
                self.S.append(s.T @ s)
                self.R.append(r.T @ r)
                self.nu.append(len(s))
            else:
                self.S.append(np.zeros((d.shape[1],) * 2))
                self.R.append(d.T @ d)
                self.nu.append(0)
        self.S, self.R, self.nu = np.array(self.S), np.array(self.R), np.array(self.nu)
        self._fit()

    def _parts(self, th):
        q = self.q
        if self.two:
            L, u = np.array([[th[1], 0], [th[2], th[3]]]), th[0]
        else:
            L, u = np.array([[th[0]]]), 0.0
        k = 1 + 2 * u * u
        C = self.S / k + self.R
        ld = self.nu.sum() * np.log(k)
        M = np.eye(q) + L.T @ C[:, :q, :q] @ L
        B = L.T @ C[:, :q, q:]
        ld += np.linalg.slogdet(M)[1].sum()
        W = (C[:, q:, q:] - np.swapaxes(B, 1, 2) @ np.linalg.solve(M, B)).sum(0)
        XX, Xy, yy = W[:-1, :-1], W[:-1, -1], W[-1, -1]
        beta = np.linalg.solve(XX, Xy)
        return beta, XX, yy - Xy @ beta, ld + np.linalg.slogdet(XX)[1]

    def _dev(self, v):
        _, _, rss, ld = self._parts(v[:-1])
        return (self.n - self.p) * np.log(2 * np.pi * v[-1] ** 2) + ld + rss / v[-1] ** 2

    def _fit(self):
        def prof(th):
            _, _, rss, ld = self._parts(th)
            return ld + (self.n - self.p) * np.log(rss)
        starts = [[1, 1, 0, 1], [1, .3, 0, .3], [2, .2, -.1, .1], [.5, .2, .1, .3]] if self.two else [[1.], [.2]]
        b = [(0, None), (0, None), (None, None), (0, None)] if self.two else [(0, None)]
        best = None
        for s in starts:
            r = optimize.minimize(prof, s, method="L-BFGS-B", bounds=b, options=dict(ftol=1e-14, gtol=1e-9))
            r = optimize.minimize(prof, r.x, method="Nelder-Mead", bounds=b,
                                  options=dict(xatol=1e-8, fatol=1e-10, maxiter=4000))
            if best is None or r.fun < best.fun:
                best = r
        self.theta = best.x
        self.beta, XX, rss, _ = self._parts(self.theta)
        self.sigma = np.sqrt(rss / (self.n - self.p))
        self.vcov = self.sigma ** 2 * np.linalg.inv(XX)
        v = np.r_[self.theta, self.sigma]
        self.singular = bool(np.any(np.abs(self.theta[[0, 1, 3]] if self.two else self.theta) < 1e-4))

        def cov(v):
            return v[-1] ** 2 * np.linalg.inv(self._parts(v[:-1])[1])
        m = len(v)
        h = 1e-3 * np.maximum(np.abs(v), 0.05)
        I = np.diag(h)

        def hess(s):
            H = np.empty((m, m))
            f0 = self._dev(v)
            for i in range(m):
                for j in range(i, m):
                    a, b = I[i] * s, I[j] * s
                    H[i, j] = H[j, i] = (
                        (self._dev(v + a) - 2 * f0 + self._dev(v - a)) / (h[i] * s) ** 2 if i == j else
                        (self._dev(v + a + b) - self._dev(v + a - b) - self._dev(v - a + b)
                         + self._dev(v - a - b)) / (4 * h[i] * h[j] * s * s))
            return H
        H = (4 * hess(1.0) - hess(2.0)) / 3                       # Richardson extrapolation
        w, V = np.linalg.eigh(H)
        ok = w > 1e-8                                             # lmerTest's tolerance
        self.A = 2 * (V[:, ok] / w[ok]) @ V[:, ok].T
        self.J = np.array([(cov(v + I[i]) - cov(v - I[i])) / (2 * h[i]) for i in range(m)])

    def contrast(self, L):
        """Estimate, SE, Satterthwaite df, t and p of one contrast."""
        L = np.asarray(L, float)
        var = L @ self.vcov @ L
        g = np.array([L @ j @ L for j in self.J])
        df = 2 * var ** 2 / (g @ self.A @ g)
        e = L @ self.beta
        t = e / np.sqrt(var)
        return e, np.sqrt(var), df, t, 2 * stats.t.sf(abs(t), df)

    def table(self):
        return {n: self.contrast(np.eye(self.p)[i]) for i, n in enumerate(self.names)}

    def ftest(self, cols):
        """F test of several coefficients together, denominator df as in lmerTest's contestMD."""
        L = np.eye(self.p)[cols]
        w, V = np.linalg.eigh(L @ self.vcov @ L.T)
        r = [self.contrast(v @ L) for v in V.T]
        q = len(cols)
        F = sum(x[3] ** 2 for x in r) / q
        nu = np.array([x[2] for x in r])
        if q == 1:
            ddf = nu[0]
        else:
            nu = nu[nu > 2]
            E = (nu / (nu - 2)).sum()
            ddf = 2 * E / (E - q)
        return F, q, ddf, stats.f.sf(F, q, ddf)


def lmm_condition(y_async, y_sync, geno, sex, animal):
    """y ~ cond + geno + sex + cond:geno + cond:sex + (cond|animal) + (1|animal:unit) (appendix).
    Reference levels async, TrkB and female."""
    n = len(y_async)
    c = np.r_[np.zeros(n), np.ones(n)]
    g, s = np.tile(geno == "TrkC", 2).astype(float), np.tile(sex == "M", 2).astype(float)
    X = np.column_stack([np.ones(2 * n), c, g, s, c * g, c * s])
    return LMM(np.r_[y_async, y_sync], X, ["(Intercept)", "condsync", "genoTrkC", "sexM", "condsync:genoTrkC",
                                           "condsync:sexM"], np.tile(animal, 2), np.tile(np.arange(n), 2), c)


def lmm_layer(diff, layer, geno, sex, animal, sum_coding=False):
    """diff ~ layer + geno + sex + layer:geno + layer:sex + (1|animal) (appendix). With sum_coding the
    columns are coded to sum to zero, which makes the F test of a term's columns lmerTest's type III test."""
    names = ["l23", "l4", "l5", "l6"]
    if sum_coding:
        lay = np.column_stack([(layer == k) * 1.0 - (layer == "l6") for k in names[:3]])
        g, s = np.where(geno == "TrkC", 1.0, -1.0), np.where(sex == "M", 1.0, -1.0)
    else:
        lay = np.column_stack([(layer == k) * 1.0 for k in names[1:]])
        g, s = (geno == "TrkC") * 1.0, (sex == "M") * 1.0
    X = np.column_stack([np.ones(len(diff)), lay, g, s, lay * g[:, None], lay * s[:, None]])
    nm = ["(Intercept)"] + [f"layer{k}" for k in names[1:]] + ["genoTrkC", "sexM"] + \
        [f"layer{k}:genoTrkC" for k in names[1:]] + [f"layer{k}:sexM" for k in names[1:]]
    return LMM(diff, X, nm, animal)


def anova_layer(diff, layer, geno, sex, animal):
    m = lmm_layer(diff, layer, geno, sex, animal, True)
    return {"layer": m.ftest([1, 2, 3]), "geno": m.ftest([4]), "sex": m.ftest([5]),
            "layer:geno": m.ftest([6, 7, 8]), "layer:sex": m.ftest([9, 10, 11])}


def lmm_celltype(diff, rs, geno, sex, animal):
    """diff ~ cellType + geno + sex + cellType:geno + cellType:sex + (1|animal) (appendix), reference FS."""
    r, g, s = rs * 1.0, (geno == "TrkC") * 1.0, (sex == "M") * 1.0
    X = np.column_stack([np.ones(len(diff)), r, g, s, r * g, r * s])
    return LMM(diff, X, ["(Intercept)", "cellTypeRS", "genoTrkC", "sexM", "cellTypeRS:genoTrkC",
                         "cellTypeRS:sexM"], animal)


def weighted(p, n):
    """Mean and SD weighted by the units of each session (Methods, Statistics)."""
    m = np.average(p, weights=n)
    return m, np.sqrt(np.average((np.asarray(p) - m) ** 2, weights=n))


# --- Response tests and measures for the pad sessions --------------------------------------------

def seeds(claim):
    """The claim's seed and four more (docs/protocol.md)."""
    s = zlib.crc32(f"liu-2026-synchrony/{claim}".encode())
    return [s, s + 1000, s + 2000, s + 3000, s + 4000]


def pads(d):
    """First-pulse times and condition codes (0 to 4 synchronous, 5 to 9 asynchronous) of the pad trials."""
    m = (d["stop"] - d["start"]) < 4
    return d["start"][m] + FIRST_PULSE, d["label"][m]


def zeta_session(job):
    """ZETA p-values of one session's units, with the window readings of the criterion of
    fig3b-forepaw-responsive-sai: 0.5 s of the stimulus and the toolbox's default (None).

    cond: windows x units x 10 conditions; pooled: windows x units, all trials together; sus: units x 10,
    200 to 500 ms after the first pulse. For the null, `shift` moves every onset by a fixed time or, with
    "random", each by its own time, uniform over the 4 s between trials."""
    units, on, label, seed, shift, what = job
    rng = np.random.default_rng(seed)
    default = np.diff(np.sort(on)).min()
    on = on + (rng.uniform(0, 4, len(on)) if shift == "random" else shift)
    out = {}
    if "cond" in what:
        out["cond"] = np.array([[[zeta_p(u, on[label == c], w, rng) for c in range(10)] for u in units]
                                for w in (.5, default if shift == "random" else None)])
    if "pooled" in what:
        out["pooled"] = np.array([[zeta_p(u, on, w, rng) for u in units]
                                  for w in (.5, default if shift == "random" else None)])
    if "sus" in what:
        out["sus"] = np.array([[zeta_p(u, on[label == c] + SUSTAINED[0], SUSTAINED[1] - SUSTAINED[0], rng)
                                for c in range(10)] for u in units])
    return out


def zeta_all(sessions, seed, shift=0.0, what=("cond", "pooled", "sus"), workers=4):
    """zeta_session for every session, each with its own stream spawned from the claim's seed."""
    kids = np.random.SeedSequence(seed).spawn(len(sessions))
    jobs = [(d["units"], *pads(d), k, shift, what) for d, k in zip(sessions, kids)]
    with ProcessPoolExecutor(workers) as pool:
        res = list(pool.map(zeta_session, jobs))
    return {k: np.concatenate([r[k] for r in res], axis=0 if k == "sus" else 1) for k in res[0]}


def unit_measures(d):
    """Per unit of one session: z-scored rates (readings x units x conditions x bins), rate change in Hz,
    baseline rate, and the paired t-test p-value per condition (stimulus against baseline rate)."""
    on, label = pads(d)
    Z = {k: [] for k in "abc"}
    hz, base, pt = [], [], []
    for u in d["units"]:
        c = counts(u, on, EDGES)
        z = zscores(c, label)
        for k in Z:
            Z[k].append(z[k])
        b, r = c[:, :40].mean(1) / BIN, c[:, 40:].mean(1) / BIN
        base.append(b.mean())
        hz.append([c[label == j][:, 40:].mean(0) / BIN - b.mean() for j in range(10)])
        p = []
        for j in range(10):
            q = r[label == j] - b[label == j]
            s = q.std(ddof=1)
            p.append(2 * stats.t.sf(abs(q.mean()) / (s / np.sqrt(len(q))), len(q) - 1) if s > 0 else 1.0)
        pt.append(p)
    return dict(z={k: np.array(v) for k, v in Z.items()}, hz=np.array(hz), base=np.array(base), pt=np.array(pt))


ON_BINS, SUS_BINS = slice(0, 3), slice(10, 25)       # criterion: code bins 50 to 52 and 60 to 74


def best_pad(z, how):
    """The pad of the condition with the largest response (readings i, ii, iii of fig6a-onset-interaction)."""
    m = z[:, :, ON_BINS].mean(2) if how == "ii" else z.mean(2)
    if how == "iii":
        m = np.abs(m)
    c = np.where(np.isfinite(m).any(1), np.argmax(np.where(np.isfinite(m), m, -np.inf), axis=1), -1)
    return c


def at_pad(x, cond, bins):
    """Mean over bins of the synchronous and the asynchronous condition of the pad of `cond`."""
    i, p = np.arange(len(x)), cond % 5
    return x[i, p][:, bins].mean(1), x[i, p + 5][:, bins].mean(1)


# --- Paw-centre experiment -----------------------------------------------------------------------

PATTERNS = ("physiological", "5 Hz", "20 Hz", "40 Hz")       # codes 0 to 3 (trial_type's description)


def centre_trials(d):
    """Stated first-pulse times and pattern codes of the paw-centre trials (5.5 s long)."""
    m = (d["stop"] - d["start"]) > 4
    return d["start"][m] + FIRST_PULSE, d["label"][m]


def centre_session(job):
    """ZETA p-values of one paw-centre session. any: windows x units x 4 patterns; pooled: windows x
    units; sus: units x 4, 200 to 500 ms after the first pulse."""
    units, on, label, seed = job
    rng = np.random.default_rng(seed)
    a = np.array([[[zeta_p(u, on[label == c], w, rng) for c in range(4)] for u in units] for w in (.5, None)])
    p = np.array([[zeta_p(u, on, w, rng) for u in units] for w in (.5, None)])
    s = np.array([[zeta_p(u, on[label == c] + SUSTAINED[0], SUSTAINED[1] - SUSTAINED[0], rng)
                   for c in range(4)] for u in units])
    return dict(any=a, pooled=p, sus=s)


def centre_all(jobs, seed, workers=4):
    """centre_session for a list of (units, onsets, labels), each with a stream spawned from the seed."""
    kids = np.random.SeedSequence(seed).spawn(len(jobs))
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(centre_session, [(*j, k) for j, k in zip(jobs, kids)]))


# --- The authors' published intermediate results -------------------------------------------------

# Used to check this module and to show what the authors' own depths give. No outcome uses them.
REPO = ("https://raw.githubusercontent.com/EmanuelLab/Liu_Worthy_Emanuel_2026/"
        "441def484f6497f31f64e0b7445b88e37cf78561/data/")


class _Arrays(pickle.Unpickler):
    """Loads numpy arrays and nothing else."""

    def find_class(self, module, name):
        if module.startswith("numpy") and name in ("_reconstruct", "ndarray", "dtype", "scalar", "_frombuffer"):
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"{module}.{name}")


def repo(name):
    """A file of the repository's data folder, read into memory."""
    r = requests.get(REPO + name, timeout=120)
    r.raise_for_status()
    b = io.BytesIO(r.content)
    return pd.read_csv(b) if name.endswith("csv") else np.load(b) if name.endswith("npy") else _Arrays(b).load()


def authors_layer4(sessions, raw):
    """The row at which the authors put layer IV's centre, per session, {name: (row, share of units matched)}.

    Their tables give a registered depth for each responsive unit. Their units are in the files' order
    within a session, and the session's place in their arrays is where their trough-to-peak times and
    the ones measured here agree best (share of units within 0.05 ms)."""
    out, cache = {}, {}
    for d in sessions:
        g = d["geno"] + ("_S1HP" if region(d) == "hindpaw" else "")
        if g not in cache:
            m = repo(f"mfr_df_{g}.csv")
            cache[g] = m[m["cond"] == "sync"], np.clip(repo(f"spk_dur_samp_{g}.npy") / (FS_AP / 1e3), 0, 1.2)
        m, w = cache[g]
        r = raw[d["name"]]
        n = len(r["t2p"])
        a = np.clip(r["t2p"], 0, 1.2)
        c = np.array([np.mean(np.abs(w[o:o + n] - a) < .05) for o in range(len(w) - n + 1)])
        o = int(c.argmax())
        q = m[(m.unitID >= o) & (m.unitID < o + n)]
        ch = r["channel"][(q.unitID - o).astype(int)]
        out[d["name"]] = float(np.median((q.depth - L4_CENTRE) / ROW_UM + ch // 2)), float(c.max())
    return out


def match_centre(d, onsets, label, theirs):
    """How many of the authors' 273 paw-centre units are found in a session when its trials start at `onsets`:
    correlation above 0.8 between their z-scored rate (four patterns by 200 bins of 20 ms from the
    trial's start) and a unit's rate."""
    e = np.arange(-50, 151) * BIN
    mine = np.array([[counts(u, onsets[label == c], e).mean(0) for c in range(4)] for u in d["units"]])

    def norm(x):
        x = x.reshape(len(x), -1)
        x = x - x.mean(1, keepdims=True)
        return x / np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-9)
    r = norm(theirs) @ norm(mine).T
    return int((r.max(1) > .8).sum())
