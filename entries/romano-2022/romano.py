"""Loading and measures for Romano et al. (2022), "Olivocerebellar control of movement
symmetry" (Current Biology 32, 654-670), on EBRAINS 42NK-RYF (v1).

The dataset is one MATLAB 7.3 (HDF5) file, ``233_Purkinje_cells_Vincenzo_Romano.mat``, with a
struct array ``data`` of 233 Purkinje cells: ``name``, ``cs`` and ``ss`` (spike times) and
``combined_unique_whisker_tracks1`` (``angle_vector`` and ``time_vector``, the whisker angle
averaged across whiskers, and other fields in some cells). It is streamed from the EBRAINS data
proxy by HTTP range requests into memory; nothing is written to disk.

Where each parameter comes from is said where it is defined:
"criterion" (the claim's criterion in claims/romano-2022.yaml), "paper" (a passage, cited),
"assumption" (a choice the paper leaves open, with why) or "standard" (a choice that cannot
change a result).
"""
import time
from collections import OrderedDict

import numpy as np
import requests
import h5py
from scipy import signal

KG_ID = "ebbe3627-7411-4e8f-966f-3f12a050b5e4"
VERSION = "v1"
DOI = "10.25493/42NK-RYF"
FILE = "233_Purkinje_cells_Vincenzo_Romano.mat"
URL = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}/{FILE}"


class RangeFile:
    """Read-only file object over HTTP range requests, with an LRU cache of blocks in memory and
    retries (the data proxy answers an occasional 500). Block size and cache size are standard
    choices for speed and memory; they cannot change a result."""

    def __init__(self, url=URL, block=2**23, maxblocks=64, retries=8):
        self.url, self.block, self.maxblocks, self.retries = url, block, maxblocks, retries
        self.s = requests.Session()
        self.cache = OrderedDict()
        self.pos = 0
        r = self._get(0, 0, full=True)
        self.size = int(r.headers["Content-Range"].split("/")[-1])
        self.nreq = 0

    def _get(self, a, b, full=False):
        for k in range(self.retries):
            try:
                r = self.s.get(self.url, headers={"Range": f"bytes={a}-{b}"}, timeout=120)
                if r.status_code in (200, 206):
                    return r
            except requests.RequestException:
                pass
            time.sleep(2 * (k + 1))
        raise IOError(f"range {a}-{b} failed after {self.retries} tries")

    def _blk(self, n):
        if n in self.cache:
            self.cache.move_to_end(n)
            return self.cache[n]
        a = n * self.block
        b = min(self.size, a + self.block) - 1
        data = self._get(a, b).content
        self.nreq += 1
        self.cache[n] = data
        if len(self.cache) > self.maxblocks:
            self.cache.popitem(last=False)
        return data

    def read(self, n=-1):
        if n < 0:
            n = self.size - self.pos
        n = max(0, min(n, self.size - self.pos))
        out = bytearray()
        p = self.pos
        while len(out) < n:
            bn, off = divmod(p, self.block)
            chunk = self._blk(bn)[off: off + n - len(out)]
            out += chunk
            p += len(chunk)
        self.pos = p
        return bytes(out)

    def readinto(self, buf):
        data = self.read(len(buf))
        buf[: len(data)] = data
        return len(data)

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else self.pos + off if whence == 1 else self.size + off
        return self.pos

    def tell(self):
        return self.pos

    def seekable(self):
        return True

    def readable(self):
        return True

    def close(self):
        self.cache.clear()


def open_file(block=2**23):
    """Open the dataset's MAT file (HDF5) as an h5py File streamed from the data proxy."""
    return h5py.File(RangeFile(block=block), "r")


def _str(h, ref):
    return "".join(map(chr, h[ref][()].ravel()))


def iter_cells(h, idx=None, fields=("angle_vector", "time_vector")):
    """Yield one dict per cell: index, name, cs and ss times as stored (seconds), the whisker
    fields asked for (raveled), and the list of whisker field names with their lengths."""
    d = h["data"]
    refs = {k: d[k][()].ravel() for k in ["name", "cs", "ss", "combined_unique_whisker_tracks1"]}
    for i in range(len(refs["name"])) if idx is None else idx:
        w = h[refs["combined_unique_whisker_tracks1"][i]]
        c = dict(i=i, name=_str(h, refs["name"][i]),
                 cs=h[refs["cs"][i]][()].ravel().astype(float),
                 ss=h[refs["ss"][i]][()].ravel().astype(float),
                 fields={k: int(np.prod(w[k].shape)) for k in w.keys()})
        for k in fields:
            c[k] = w[k][()].ravel().astype(float) if k in w else None
        yield c


def parse_name(name):
    """'210511_Block-3_Ch6_Epoc1of1.spd' -> ('210511', 3, 6, suffix). The leading six digits are
    the recording day (the descriptor: 'the date, the epoch of the recording (block), and the
    number'); suffix is what follows 'Epoc1of1' ('', '-3', '_1', ...)."""
    import re
    m = re.match(r"(\d{6})_(?:\w+_)?Block-(\d+)_Ch(\d+)_Epoc1of1(.*)\.spd$", name)
    return m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)


def _lagcorr(a, b, maxlag=200):
    """Pearson correlation of a and b at lag 0 and its largest absolute value over lags of
    -maxlag to +maxlag samples (1 ms each); returns (r at lag 0, r at the best lag, best lag)."""
    a = (a - a.mean()) / a.std()
    b = (b - b.mean()) / b.std()
    r = np.array([np.mean(a[max(0, L): len(a) + min(0, L)] * b[max(0, -L): len(b) - max(0, L)])
                  for L in range(-maxlag, maxlag + 1)])
    k = int(np.nanargmax(np.abs(r)))
    return float(r[maxlag]), float(r[k]), k - maxlag


def track_comparison(c, window_s=60.0):
    """Data check of the whisker fields besides angle_vector: whether NEW_angle_vector,
    angle_fanning or x1pos_vector could be a second whisker side. Returns the lengths and time
    ranges of time_vector and NEW_time_vector (s), whether NEW_time_vector holds time_vector's
    frames at a fixed offset, and for each other field, aligned on NEW_time_vector: its
    correlation with angle_vector at lag 0 over the whole of angle_vector, the largest absolute
    difference, and, over a window of `window_s` s in the middle, the lag (-200 to +200 ms) of
    the largest correlation. The window is a standard choice for a check; it decides no claim."""
    t, a = c["time_vector"], c["angle_vector"]
    row = dict(n_frames=len(t), t_first=t[0] / 1000, t_last=t[-1] / 1000)
    tn = c.get("NEW_time_vector")
    if tn is None:
        return row
    row.update(new_n_frames=len(tn), new_t_first=tn[0] / 1000, new_t_last=tn[-1] / 1000)
    j0 = int(np.argmin(np.abs(tn - t[0])))
    j1 = j0 + len(t)
    row["new_time_matches"] = bool(j1 <= len(tn) and np.allclose(tn[j0:j1], t, atol=1e-6))
    if not row["new_time_matches"]:
        return row
    for k in ("NEW_angle_vector", "angle_fanning", "x1pos_vector"):
        x = c.get(k)
        if x is None or len(x) != len(tn):
            continue
        x = x[j0:j1]
        ok = np.isfinite(a) & np.isfinite(x)
        if ok.sum() < 1000 or np.std(x[ok]) == 0:
            continue
        row[k + "_r0"] = float(np.corrcoef(a[ok], x[ok])[0, 1])
        row[k + "_maxabsdiff"] = float(np.max(np.abs(x[ok] - a[ok])))
        h = int(window_s * 500)
        m0, m1 = max(0, len(t) // 2 - h), min(len(t), len(t) // 2 + h)
        okw = ok[m0:m1]
        if okw.sum() > 1000:
            _, rb, lag = _lagcorr(a[m0:m1][okw], x[m0:m1][okw])
            row[k + "_rbest"], row[k + "_lag_ms"] = rb, lag
    return row

# ---------------------------------------------------------------- loading into memory

OTHER_TRACKS = ("NEW_angle_vector", "NEW_time_vector", "angle_fanning", "x1pos_vector")


def load_cells(idx=None, verbose=True):
    """Stream the cells and keep what the analysis needs: spike times in seconds (as stored),
    whisker time converted from ms to s (the data show time_vector is in ms: it spans the
    spike times when divided by 1000; see the notebook's sanity cell) and the angle in degrees
    as float32. Also keeps the names of the whisker fields, and the comparison of the other
    whisker fields with angle_vector (`track_comparison`, under "tracks"); those fields are read
    in the same pass and not kept."""
    h = open_file()
    cells = []
    t0 = time.time()
    for c in iter_cells(h, idx, fields=("angle_vector", "time_vector") + OTHER_TRACKS):
        c["tracks"] = track_comparison(c)
        for k in OTHER_TRACKS:
            c.pop(k)
        c["t"] = c.pop("time_vector") / 1000.0
        c["angle"] = c.pop("angle_vector").astype(np.float32)
        cells.append(c)
        if verbose and len(cells) % 40 == 0:
            print(f"  {len(cells)} cells, {time.time() - t0:.0f} s", flush=True)
    return cells


def uniform_angle(c):
    """The whisker angle on a 1 ms grid from the cell's first to last frame. Frames are 1 ms
    apart in all but a few cells (the notebook counts them); where they are not, and over NaNs,
    linear interpolation fills the grid (standard choice). In six cells of 2015 the time stamps
    go backwards in places (the notebook shows them); the frames are sorted by time stamp and a
    repeated time stamp keeps its first frame, since interpolation needs increasing times (the
    notebook also gives the results without these cells)."""
    t, a = c["t"], c["angle"].astype(float)
    ok = np.isfinite(a)
    t, a = t[ok], a[ok]
    if np.any(np.diff(t) <= 0):
        t, first = np.unique(t, return_index=True)  # sorted, first frame of a repeated stamp
        a = a[first]
    g = np.arange(t[0], t[-1], 0.001)
    return g, np.interp(g, t, a)


# ---------------------------------------------------------------- protractions (Figures 3, 4, S2)

def lowpass(a, fs=1000.0, fc=30.0, order=10):
    """30 Hz low-pass (paper, Methods, Statistics and visualization: 'filtered whisker signal
    (30 Hz low-pass filter)'). Type and order are open (criterion of
    fig3-subset-larger-faster-protractions): zero-phase Butterworth, the filter family of the
    paper's code (BWTT_PP step 3, 10th-order Butterworth, filtfilt); order 10 as there."""
    sos = signal.butter(order, fc / (fs / 2), output="sos")
    return signal.sosfiltfilt(sos, a)


def protractions(g, af, min_amp=3.0):
    """Protractions as in the Methods ('segment movements with only positive velocity and an
    amplitude larger than 3 degrees ... a succession of two of those segments (i.e., double
    pumps) were not included') and Figure S2A (protraction told from retraction by the sign of
    the velocity). A segment runs from a minimum of the filtered angle to the next maximum.
    Double pump (assumption, the paper gives no rule): a qualifying segment whose previous or
    next qualifying segment is separated from it only by a retraction smaller than 3 degrees,
    so that the two form one movement with two pushes.
    Returns arrays of start index, end index, amplitude (end minus start angle, Figure S2B)."""
    v = np.diff(af)
    s = np.sign(v)
    # turning points: minima where velocity goes - to +, maxima + to -
    ch = np.flatnonzero(np.diff(s) != 0) + 1
    mins = ch[(s[ch - 1] <= 0) & (s[np.minimum(ch, len(s) - 1)] > 0)]
    maxs = ch[(s[ch - 1] >= 0) & (s[np.minimum(ch, len(s) - 1)] < 0)]
    if len(mins) == 0 or len(maxs) == 0:
        return np.zeros(0, int), np.zeros(0, int), np.zeros(0)
    j = np.searchsorted(maxs, mins)
    keep = j < len(maxs)
    st, en = mins[keep], maxs[j[keep]]
    # segment from each minimum to the next maximum, only if no other minimum in between
    nxt_min = np.r_[mins[1:], np.iinfo(np.int64).max][keep]
    ok = en < nxt_min
    st, en = st[ok], en[ok]
    amp = af[en] - af[st]
    q = amp > min_amp
    st, en, amp = st[q], en[q], amp[q]
    if len(st) > 1:
        # retraction between consecutive qualifying segments: drop from end k to the next start
        retr = af[en[:-1]] - af[st[1:]]
        small = retr < min_amp
        dp = np.zeros(len(st), bool)
        dp[:-1] |= small
        dp[1:] |= small
        st, en, amp = st[~dp], en[~dp], amp[~dp]
    return st, en, amp


def protractions_no_dp(g, af, min_amp=3.0):
    """As `protractions`, without removing double pumps (a variant)."""
    v = np.diff(af)
    s = np.sign(v)
    ch = np.flatnonzero(np.diff(s) != 0) + 1
    mins = ch[(s[ch - 1] <= 0) & (s[np.minimum(ch, len(s) - 1)] > 0)]
    maxs = ch[(s[ch - 1] >= 0) & (s[np.minimum(ch, len(s) - 1)] < 0)]
    j = np.searchsorted(maxs, mins)
    keep = j < len(maxs)
    st, en = mins[keep], maxs[j[keep]]
    nxt_min = np.r_[mins[1:], np.iinfo(np.int64).max][keep]
    ok = en < nxt_min
    st, en = st[ok], en[ok]
    amp = af[en] - af[st]
    q = amp > min_amp
    return st[q], en[q], amp[q]


def normalized_profiles(af, st, en, npts=1000):
    """Each protraction resampled to 1000 points over a duration normalised to 1 (Figure S2C),
    angle relative to its start ('all protractions are made to have the same start ... the only
    changing parameter is amplitude', Methods); velocity the first derivative of the normalised
    protraction (Methods), in degrees per unit of normalised duration."""
    P = np.empty((len(st), npts), np.float32)
    x = np.linspace(0, 1, npts)
    for k, (a, b) in enumerate(zip(st, en)):
        seg = af[a: b + 1]
        P[k] = np.interp(x, np.linspace(0, 1, len(seg)), seg) - seg[0]
    V = np.gradient(P, x, axis=1).astype(np.float32)
    return P, V


def cs_related(st, en, g0, cs, reading):
    """Which protractions are CS-related (open; criterion of fig3-subset-larger-faster-
    protractions): reading 'a', a CS falls within the protraction; reading 'b', the protraction
    is the first to start after the CS. Variant 'c' (of b): as b, only when the protraction
    starts within 300 ms of the CS; the criterion gives no maximum latency, and 300 ms is the
    window after the CS that Figure 2 shades ('Yellow shadows indicate 150 ms before and 300 ms
    after the CS occurrence', Figure 2 legend), an assumption for a variant only. Times in s;
    g0 is the time of sample 0. Returns indices of protractions (unique) and, for 'a', the
    first CS within each; for 'b' and 'c', the first CS that each follows."""
    ts, te = g0 + st / 1000.0, g0 + en / 1000.0
    if reading == "c":
        k = np.searchsorted(ts, cs, side="right")
        ok = k < len(ts)
        k, c = k[ok], cs[ok]
        near = ts[k] - c <= 0.3
        k, c = k[near], c[near]
        idx, first = np.unique(k, return_index=True)
        return idx, c[first]
    if reading == "a":
        k = np.searchsorted(cs, ts, side="left")
        has = (k < len(cs)) & (cs[np.minimum(k, len(cs) - 1)] <= te)
        idx = np.flatnonzero(has)
        return idx, cs[k[idx]]
    k = np.searchsorted(ts, cs, side="right")
    ok = k < len(ts)
    k, c = k[ok], cs[ok]
    idx, first = np.unique(k, return_index=True)
    return idx, c[first]


def shuffle_cs(cs, rng):
    """Shuffled CS times (Figure S1B): inter-CS intervals permuted and their cumulative sum added
    to the first CS, which is not shuffled."""
    isi = np.diff(cs)
    return np.r_[cs[0], cs[0] + np.cumsum(rng.permutation(isi))]


# ---------------------------------------------------------------- whisking epochs (Figure 1)

def epochs(st, en, gap):
    """Whisking epochs from protractions (criterion of fig1d-coherence-higher-with-cs): an epoch
    starts at a protraction that follows at least `gap` s without one (reading a, 0.2 s;
    reading b, 0.5 s) and ends at the end of the last protraction before the next such gap.
    Returns start and end sample indices."""
    if len(st) == 0:
        return np.zeros(0, int), np.zeros(0, int)
    gaps = (st[1:] - en[:-1]) / 1000.0
    starts = np.r_[0, np.flatnonzero(gaps >= gap) + 1]
    ends = np.r_[starts[1:] - 1, len(st) - 1]
    # the first protraction counts only if gap s of trace precede it
    ok = np.ones(len(starts), bool)
    ok[0] = st[0] / 1000.0 >= gap
    return st[starts[ok]], en[ends[ok]]


# ---------------------------------------------------------------- ISSR (Figure 4, S4)

def issr(ss, t0, t1, mode, min_isi=0.001):
    """Instantaneous SS rate (Methods; Figure S4): the reciprocal of each inter-spike interval,
    placed at the midpoint of the interval (Figure S4B), interpolated to 1 ms (Methods: 'to
    obtain 1000 data points for each second'), and smoothed with Gaussian kernels of 5 and 20 ms.
    How the 'mix of Gaussian filters' is formed is open (criterion of
    fig4-cells-with-three-issr-groups): mode 'mean', the mean of the two smoothed series; mode
    'seq', one convolution after the other; kernel size read as the Gaussian SD. The
    interpolation is done before smoothing so that the kernels act in ms (a standard choice: the
    reciprocal values are irregularly spaced). SS intervals under 1 ms, which the paper's 3 ms
    criterion excludes and which are duplicated spikes in this file, are left out (their
    reciprocal would exceed 1 kHz). A variant, `min_isi` 0.003, also leaves out the intervals
    under the 3 ms single-unit criterion (Methods). Returns the 1 ms grid and the ISSR (Hz)."""
    from scipy.ndimage import gaussian_filter1d
    isi = np.diff(ss)
    ok = isi >= min_isi  # intervals under 1 ms are duplicated spikes (the notebook shows them); dropped
    mid = (ss[:-1] + isi / 2)[ok]
    r = 1.0 / isi[ok]
    g = np.arange(t0, t1, 0.001)
    x = np.interp(g, mid, r)
    if mode == "mean":
        y = 0.5 * (gaussian_filter1d(x, 5) + gaussian_filter1d(x, 20))
    else:
        y = gaussian_filter1d(gaussian_filter1d(x, 5), 20)
    return g, y


def pre_cs_issr(g, y, cs, cum=None):
    """Mean ISSR over the 5 ms before each CS (Methods: 'the average value of the 5 ms prior to
    the CS'). `cum`, the cumulative sum of y from 0, may be passed to save computing it."""
    j = np.searchsorted(g, cs)
    if cum is None:
        cum = np.r_[0.0, np.cumsum(y)]
    out = np.full(len(cs), np.nan)
    ok = (j >= 5) & (j <= len(y))
    out[ok] = (cum[j[ok]] - cum[j[ok] - 5]) / 5.0
    return out


def issr_groups(pre, mu, sdv, mid):
    """Pre-CS ISSR groups (Methods, 'Instantaneous SS rate'): low more than 0.5 SD below the
    cell's mean ISSR, high more than 0.5 SD above, middle within `mid` SD (criterion of
    fig4-cells-with-three-issr-groups: (i) 0.5, (ii) 1). Returns three boolean masks."""
    return pre < mu - 0.5 * sdv, np.abs(pre - mu) <= mid * sdv, pre > mu + 0.5 * sdv


# ---------------------------------------------------------------- per-cell analysis

def clock_check(c, g, af, binw=0.05, lags=20, shift=60.0):
    """Data check of the shared clock of spikes and whisker trace (protocol, author step 2):
    correlation between the SS rate and the whisking envelope (|velocity| of the 30 Hz filtered
    angle) in 50 ms bins, at lags of -1 to +1 s, and the same with the whisker trace shifted by
    60 s (circularly), as a null. Bin width, lag range and shift are standard choices for a
    check; they decide no claim."""
    vel = np.abs(np.gradient(af)) * 1000.0
    nb = int((g[-1] - g[0]) / binw)
    if nb < 4 * lags + 10:
        return None
    edges = g[0] + np.arange(nb + 1) * binw
    ss = c["ss"]
    rate = np.histogram(ss, edges)[0] / binw
    env = vel[: nb * int(binw * 1000)].reshape(nb, -1).mean(1)

    def xc(e):
        out = []
        for L in range(-lags, lags + 1):
            a = rate[max(0, L): nb + min(0, L)]
            b = e[max(0, -L): nb - max(0, L)]
            out.append(np.corrcoef(a, b)[0, 1] if a.std() > 0 and b.std() > 0 else np.nan)
        return np.array(out)

    k = int(shift / binw) % nb
    return dict(real=xc(env), shifted=xc(np.roll(env, k)))


def pause_mask(cs, g0, n, pause_ms=20):
    """1 ms bins (n of them, from g0) that are not within `pause_ms` after a CS: a control for
    the SS pause that follows a CS (verifier, round 1). 20 ms covers the pause of at least 8 ms
    the paper reports after a CS; a choice for a control, shown beside the unmasked result."""
    valid = np.ones(n, bool)
    i0 = np.floor((cs - g0) * 1000).astype(int)
    for i in i0:
        valid[max(i, 0): max(min(i + pause_ms + 1, n), 0)] = False
    return valid


def ss_thirds(cum, idx, st, en):
    """Mean SS rate (Hz) in the first, middle and last third of each protraction in `idx`,
    counting only the 1 ms bins marked valid; averaged over the protractions (nan-mean). `cum`
    is (cumulative SS counts of the valid bins, cumulative count of valid bins), each starting
    at 0."""
    cs_, cv = cum
    a0, b0 = st[idx], en[idx]
    keep = b0 > a0
    if not keep.any():
        return None
    a0, d = a0[keep], (b0[keep] - a0[keep]) / 3.0
    ed = (a0[:, None] + d[:, None] * np.arange(4)[None, :]).round().astype(int)
    n = cs_[ed[:, 1:]] - cs_[ed[:, :-1]]
    nv = cv[ed[:, 1:]] - cv[ed[:, :-1]]
    with np.errstate(invalid="ignore", divide="ignore"):
        r = np.where(nv > 0, n / nv * 1000.0, np.nan)
    return np.nanmean(r, 0)


F4KEYS = [p + m + i for p in ("a", "b") for m in ("mean", "seq") for i in ("i", "ii")]


def analyse_cell(c, seed_base, nshuf=100, seeds=(0, 1000, 2000, 3000, 4000), order=10,
                 double_pumps=True, nshuf_null=20):
    """Everything the tested claims need from one cell, under every reading. `seed_base` maps a
    claim id to its seed (zlib.crc32 of 'romano-2022/<claim id>'; protocol). Spikes outside the
    whisker trace are left out (the notebook counts them). Readings of a CS-related protraction:
    'a', 'b' and the variant 'c' (`cs_related`)."""
    g, a = uniform_angle(c)
    af = lowpass(a, order=order)
    cs = c["cs"][(c["cs"] >= g[0]) & (c["cs"] <= g[-1])]
    ss = c["ss"][(c["ss"] >= g[0]) & (c["ss"] <= g[-1])]
    st, en, amp = protractions(g, af) if double_pumps else protractions_no_dp(g, af)
    out = dict(i=c["i"], name=c["name"], dur=g[-1] - g[0], ncs=len(cs), nss=len(ss),
               nprot=len(st), amp_med=float(np.median(amp)) if len(amp) else np.nan,
               clock=clock_check(dict(ss=ss), g, af))
    if len(st) == 0 or len(cs) < 3:
        return out
    ssr = np.histogram(ss, np.arange(g[0], g[-1] + 0.001, 0.001))[0]  # 1 ms SS counts
    valid = pause_mask(cs, g[0], len(ssr))
    cum_all = (np.r_[0, np.cumsum(ssr)], np.arange(len(ssr) + 1))
    cum_masked = (np.r_[0, np.cumsum(ssr * valid)], np.r_[0, np.cumsum(valid)])

    # ---- fig1i: SS rate 0-500 ms after whisking onset, epochs with and without CSs
    f1 = {}
    for gap_name, gap in (("a", 0.2), ("b", 0.5)):
        e0, e1 = epochs(st, en, gap)
        for wc in ("i", "ii", "iii"):
            rw, rwo, bw, bwo, mw, mwo = [], [], [], [], [], []
            for s0, s1 in zip(e0, e1):
                if s0 + 500 > len(ssr) or s0 - 200 < 0:
                    continue
                t_on = g[0] + s0 / 1000.0
                # (i) a CS within 0-500 ms after onset; (ii) a CS anywhere in the epoch, from its
                # onset to the end of its last protraction; (iii), a variant and the first
                # attempt's implementation of (ii), a CS in the epoch or in 0-500 ms after onset
                hi = {"i": t_on + 0.5, "ii": g[0] + s1 / 1000.0,
                      "iii": max(t_on + 0.5, g[0] + s1 / 1000.0)}[wc]
                has = np.any((cs >= t_on) & (cs <= hi))
                r = ssr[s0: s0 + 500].sum() / 0.5
                b = ssr[s0 - 200: s0 - 100].sum() / 0.1
                nv = valid[s0: s0 + 500].sum()
                m = (ssr[s0: s0 + 500] * valid[s0: s0 + 500]).sum() / nv * 1000 if nv else np.nan
                (rw if has else rwo).append(r)
                (bw if has else bwo).append(r - b)
                (mw if has else mwo).append(m)
            f1[gap_name + wc] = dict(n_with=len(rw), n_without=len(rwo),
                                     with_=np.mean(rw) if rw else np.nan,
                                     without=np.mean(rwo) if rwo else np.nan,
                                     with_b=np.mean(bw) if bw else np.nan,
                                     without_b=np.mean(bwo) if bwo else np.nan,
                                     with_m=np.nanmean(mw) if mw else np.nan,
                                     without_m=np.nanmean(mwo) if mwo else np.nan)
    out["fig1i"] = f1

    # ---- fig3: Z of the CS-related protraction profile against shuffled CSs
    P, V = normalized_profiles(af, st, en)
    f3, s3, s3m, s3null, f4, f4amp, f4z = {}, {}, {}, {}, {}, {}, {}
    ys = {}
    if len(ss) > 10:
        for mode in ("mean", "seq"):
            gi, ys[mode] = issr(ss, g[0], g[-1] + 0.001, mode)
            _, ys[mode + "_3ms"] = issr(ss, g[0], g[-1] + 0.001, mode, min_isi=0.003)
        ycum = {m: np.r_[0.0, np.cumsum(y)] for m, y in ys.items()}
    for rd in ("a", "b", "c"):
        idx, ccs = cs_related(st, en, g[0], cs, rd)
        res = dict(n=len(idx))
        if len(idx) >= 1:
            mP, mV = P[idx].mean(0), V[idx].mean(0)
            res["mean_P"], res["mean_V"] = mP, mV
            res["amp"] = float(np.mean(amp[idx]))
            for sd in seeds:
                rng = np.random.default_rng(seed_base["fig3-subset-larger-faster-protractions"] + sd)
                shP, shV = [], []
                for _ in range(nshuf):
                    sidx, _ = cs_related(st, en, g[0], shuffle_cs(cs, rng), rd)
                    if len(sidx) == 0:
                        continue
                    shP.append(P[sidx].mean(0))
                    shV.append(V[sidx].mean(0))
                shP, shV = np.array(shP), np.array(shV)
                with np.errstate(invalid="ignore", divide="ignore"):
                    zP = (mP - shP.mean(0)) / shP.std(0, ddof=1)
                    zV = (mV - shV.mean(0)) / shV.std(0, ddof=1)
                zP[~np.isfinite(zP)] = np.nan
                zV[~np.isfinite(zV)] = np.nan
                res[sd] = dict(zP=zP.astype(np.float32), zV=zV.astype(np.float32), nshuf=len(shP))
        f3[rd] = res
        # ---- figs3: SS rate in thirds of the normalised CS-related protraction; with the 20 ms
        # after each CS masked (control); and with shuffled CS times (null, `nshuf_null`
        # shuffles under the claim's seed and four more)
        s3[rd] = ss_thirds(cum_all, idx, st, en)
        s3m[rd] = ss_thirds(cum_masked, idx, st, en)
        nul = {}
        for sd in seeds:
            rng = np.random.default_rng(seed_base["figs3-ss-during-cs-protractions"] + sd)
            th = []
            for _ in range(nshuf_null):
                sidx, _ = cs_related(st, en, g[0], shuffle_cs(cs, rng), rd)
                t3 = ss_thirds(cum_all, sidx, st, en)
                if t3 is not None:
                    th.append(t3)
            nul[sd] = np.mean(th, 0) if th else None
        s3null[rd] = nul
        # ---- fig4: pre-CS ISSR groups of the CS-related protractions
        if ys and len(idx):
            for mode in ("mean", "seq"):
                for suffix in ("", "_3ms"):
                    y = ys[mode + suffix]
                    pre = pre_cs_issr(gi, y, ccs, ycum[mode + suffix])
                    mu, sdv = y.mean(), y.std()
                    for mid_name, mid in (("i", 0.5), ("ii", 1.0)):
                        grp = issr_groups(pre, mu, sdv, mid)
                        k = rd + mode + mid_name + suffix
                        f4[k] = tuple(int(q.sum()) for q in grp)
                        if suffix or rd == "c" or min(f4[k]) < 1:
                            continue
                        # fig4-higher-issr-larger-protractions: amplitude (end minus start angle,
                        # the mean over the group's protractions) and peak velocity of the group's
                        # average protraction
                        f4amp[k] = (np.array([amp[idx[q]].mean() for q in grp]),
                                    np.array([V[idx[q]].mean(0).max() for q in grp]))
            out["issr_mean_vs_rate"] = (float(ys["mean"].mean()), len(ss) / (g[-1] - g[0]))
    # ---- fig4-low-issr-at-chance: Z per group against shuffles grouped the same way
    if ys:
        for rd in ("a", "b"):
            idx, ccs = cs_related(st, en, g[0], cs, rd)
            keys = [k for k in F4KEYS if k[0] == rd and k in f4amp]
            if not keys:
                continue
            real, par = {}, {}
            for k in keys:
                mode = "mean" if "mean" in k else "seq"
                mid = 1.0 if k.endswith("ii") else 0.5
                y = ys[mode]
                mu, sdv = y.mean(), y.std()
                par[k] = (mode, mid, mu, sdv)
                grp = issr_groups(pre_cs_issr(gi, y, ccs, ycum[mode]), mu, sdv, mid)
                real[k] = [(P[idx[q]].mean(0), V[idx[q]].mean(0)) for q in grp]
            zz = {k: {} for k in keys}
            for sd in seeds:
                rng = np.random.default_rng(seed_base["fig4-low-issr-at-chance"] + sd)
                sh = {k: [[[], []] for _ in range(3)] for k in keys}
                for _ in range(nshuf):
                    scs = shuffle_cs(cs, rng)
                    sidx, sccs = cs_related(st, en, g[0], scs, rd)
                    if len(sidx) == 0:
                        continue
                    pres = {m: pre_cs_issr(gi, ys[m], sccs, ycum[m]) for m in ("mean", "seq")}
                    for k in keys:
                        mode, mid, mu, sdv = par[k]
                        for j, q in enumerate(issr_groups(pres[mode], mu, sdv, mid)):
                            if q.any():
                                sh[k][j][0].append(P[sidx[q]].mean(0))
                                sh[k][j][1].append(V[sidx[q]].mean(0))
                for k in keys:
                    zs = []
                    for j in range(3):
                        sP, sV = np.array(sh[k][j][0]), np.array(sh[k][j][1])
                        if len(sP) < 2:
                            zs.append((np.full(1000, np.nan, np.float32), np.full(1000, np.nan, np.float32)))
                            continue
                        with np.errstate(invalid="ignore", divide="ignore"):
                            zP = (real[k][j][0] - sP.mean(0)) / sP.std(0, ddof=1)
                            zV = (real[k][j][1] - sV.mean(0)) / sV.std(0, ddof=1)
                        zP[~np.isfinite(zP)] = np.nan
                        zV[~np.isfinite(zV)] = np.nan
                        zs.append((zP.astype(np.float32), zV.astype(np.float32)))
                    zz[k][sd] = zs
            f4z.update(zz)
    out["fig3"], out["figs3"], out["figs3_masked"], out["figs3_null"] = f3, s3, s3m, s3null
    out["fig4"], out["fig4_amp"], out["fig4_z"] = f4, f4amp, f4z
    return out
