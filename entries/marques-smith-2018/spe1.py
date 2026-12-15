"""Streaming and measures for CRCNS spe-1 (Marques-Smith et al. 2018, bioRxiv 370080).

The data set is one tar.gz per cell in the public bucket ``crcnsarchive``
(``spe-1/live/data/cXX.tar.gz``). A gzip stream cannot be read out of order, so each
archive is read once, front to back, over HTTP (``fsspec``, streamed, nothing written to
disk). The members come in this order: ``cXX_expt_meta.csv``, ``cXX_expt_meta.npy``,
``cXX_extracellular_spikes.npy`` (only for the 21 included cells), ``cXX_npx_raw.bin``,
``cXX_npx_sync.bin``, ``cXX_patch_ch1.bin``, ``cXX_patch_sync.bin``,
``cXX_wc_spike_samples.npy``.

Where parameters come from:

- Extracellular preprocessing (claims file header, from the paper's code file 1, "1_Filtering,
  CAR, patch spike detection and STA npx arrays.py", and Methods, Preprocessing): sixth-order
  Butterworth high-pass at 200 Hz applied forward and backward (filtfilt), then the median over
  all 384 channels subtracted at each sample; bits to microvolts by 2.34375. Here the filter runs
  on overlapping blocks (``PAD`` samples of margin on each side, a standard choice: the filter's
  transient has decayed long before 100 ms), as second-order sections, in float32. The code
  stores the filtered data as int16 (truncation towards zero) and truncates the median to an
  integer. The PSTAs here use the unrounded data; the threshold detection uses the data rounded
  to whole bits (main) and, as a variant, truncated as the code does (``code_trunc``).
- Patch spike times in probe samples: int(patch sample / m), m = patch length / probe length
  (code file 1; Methods, Synchronization). The archive's ``extracellular_spikes.npy`` holds these
  shifted by a constant that differs between cells (it marks the extracellular peak). While the
  probe data stream, windows of W = 100 samples either side are taken around that file's times
  plus 5; once the patch spike file is read the 121-sample windows are re-centred on the code's
  conversion. Cells read for their first seconds only keep the first centring (notebook).
- PSTA window: 60 samples either side (121 samples), peak-peak amplitude on samples 45 to 74
  (code file 1, ``int(0.75*60):int(1.25*60)``).
- Patch spike detection (Methods, Patch-clamp spike detection; code file 1): the patch trace,
  sign-inverted in voltage clamp, high-pass filtered (sixth-order Butterworth, filtfilt), spikes
  at upward crossings of 7 SD of the filtered trace lasting at least 5 samples, the time being the
  maximum inside the crossing. Main reading the Methods' 100 Hz at the patch sampling rate; the
  code's variant builds the filter for 30 kHz, which is 100 * 50023 / 30000 = 167 Hz at the
  patch rate.
- Extracellular threshold detection (code file 4, ``spike_detection_npx``): threshold
  -7 * median(|x - median(x)|), spike at each downward crossing, time of the minimum in the next
  10 samples.
- Per-spike features (code file 5) and waveform classes (code file 7, ``classify_waveform``):
  as in the code, with the unit choice of the claims file (microvolts throughout as the main
  reading, the code's mixed units as a variant).
"""

import io
import os
import tarfile
import time

import numpy as np
import pandas as pd
from scipy import signal

DATASET = "crcns:spe-1/unversioned"  # CRCNS data sets are not versioned (docs/archives/crcns.md)
BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/spe-1/live"
DOI = "10.6080/K0J67F4T"
UV_PER_BIT = 2.34375  # code file 1; the data descriptor says 2.34
FS = 30000.0
NCH = 384
HALF = 60  # PSTA half window, samples (code file 1)
EXT = 40  # extra samples kept either side, to re-centre windows on the patch spikes afterwards
W = HALF + EXT
PAD = 3000  # filter margin, samples (100 ms; standard choice)
HP_SOS = signal.butter(6, 200, btype="highpass", fs=FS, output="sos")

# The 21 cells of Supplement to Figure 4-1B and the 6 excluded cells of Supplement to Figure 4-1A.
INCLUDED_FIG = ["c2", "c4", "c7", "c12", "c14", "c15", "c16", "c18", "c19", "c21", "c22", "c24",
                "c26", "c27", "c28", "c29", "c37", "c42", "c44", "c45", "c46"]
EXCLUDED_LOW_SPIKES_FIG = ["c17", "c43"]
EXCLUDED_NONCANONICAL_FIG = ["c6", "c13", "c20", "c41"]


def cell_url(cell):
    return f"{BUCKET}/data/{cell}.tar.gz"


def load_summary():
    """Data_Summary.xlsx from the bucket, one row per cell."""
    import fsspec
    with fsspec.open(f"{BUCKET}/docs/Data_Summary.xlsx", "rb") as f:
        return pd.read_excel(io.BytesIO(f.read()))


def load_checksums():
    import fsspec
    with fsspec.open(f"{BUCKET}/checksums.md5", "rt") as f:
        rows = [line.split() for line in f.read().splitlines() if line.strip()]
    return {r[1]: r[0] for r in rows}


def list_bucket():
    """Keys and sizes under spe-1/ in the bucket."""
    import re
    import urllib.request
    url = "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=spe-1/"
    text = urllib.request.urlopen(url).read().decode()
    return [(k, int(s)) for k, s in re.findall(r"<Key>(.*?)</Key>.*?<Size>(\d+)</Size>", text)]


def probe_row(ch):
    """Probe row of a channel (two channels per row, row 0 at the tip, higher rows towards the
    surface), from the code's npx_map.csv layout."""
    return np.asarray(ch) // 2


def block_channels(central, rows_side):
    """Channels of the rows within rows_side of the central channel's row."""
    r = central // 2
    lo, hi = max(0, r - rows_side), min(191, r + rows_side)
    return np.arange(2 * lo, 2 * hi + 2)


def code_block30(central):
    """The 30 electrodes of code file 4 (15 rows centred on the central channel's row, read from
    npx_map.csv top to bottom, even channel before odd in each row) and the 16th of them, the
    channel the code uses for its Figure 5 histograms. Channel 0 is dropped by the code's
    ``sub_map > 0``; that never matters here."""
    r = central // 2
    rows = [x for x in range(r + 7, r - 8, -1) if 0 <= x <= 191]
    elec = [c for row in rows for c in (2 * row, 2 * row + 1) if c > 0]
    return np.array(elec), (elec[15] if len(elec) > 15 else None)


class RangeReader(io.RawIOBase):
    """Sequential reader over HTTP range requests (fsspec), 32 MB at a time, with the next
    blocks fetched in a background thread and each request retried on failure. A gzip stream
    must be read in order, and one long streamed request can time out or drop; this reads it as
    many short ones."""

    def __init__(self, url, block=2**25, ahead=3, retries=8):
        import concurrent.futures
        import fsspec
        self.fs = fsspec.filesystem("https")
        self.url = url
        self.size = self.fs.info(url)["size"]
        self.block = block
        self.ahead = ahead
        self.retries = retries
        self.pool = concurrent.futures.ThreadPoolExecutor(ahead)
        self.futures = {}
        self.next_block = 0
        self.buf = b""
        self.bufpos = 0

    def _fetch(self, k):
        start = k * self.block
        end = min(self.size, start + self.block)
        for attempt in range(self.retries):
            try:
                data = self.fs.cat_file(self.url, start=start, end=end)
                if len(data) == end - start:
                    return data
            except Exception:
                if attempt == self.retries - 1:
                    raise
            time.sleep(2 * (attempt + 1))
        raise IOError(f"short read at {start} of {self.url}")

    def _schedule(self):
        nblocks = (self.size + self.block - 1) // self.block
        k = self.next_block
        while len(self.futures) < self.ahead and k < nblocks:
            if k not in self.futures:
                self.futures[k] = self.pool.submit(self._fetch, k)
            k += 1
            if k - self.next_block >= self.ahead:
                break

    def readable(self):
        return True

    def readinto(self, b):
        if self.bufpos >= len(self.buf):
            nblocks = (self.size + self.block - 1) // self.block
            if self.next_block >= nblocks:
                return 0
            self._schedule()
            fut = self.futures.pop(self.next_block)
            self.buf = fut.result()
            self.bufpos = 0
            self.next_block += 1
            self._schedule()
        n = min(len(b), len(self.buf) - self.bufpos)
        b[:n] = self.buf[self.bufpos:self.bufpos + n]
        self.bufpos += n
        return n

    def close(self):
        for f in self.futures.values():
            f.cancel()
        self.pool.shutdown(wait=False, cancel_futures=True)
        super().close()


def patch_spikes(trace, fs_patch, vclamp, cutoff=100.0, T=7.0):
    """Patch spike detection of code file 1 (``patch_spikes``) after a sixth-order Butterworth
    high-pass at ``cutoff`` Hz for the patch sampling rate, applied with filtfilt."""
    sos = signal.butter(6, cutoff, btype="highpass", fs=fs_patch, output="sos")
    x = signal.sosfiltfilt(sos, trace)
    if vclamp:
        x = -x
    thr = T * np.std(x)
    s = np.sign(x - thr)
    d = np.diff(s)
    starts = np.flatnonzero(d == 2)
    ends = np.flatnonzero(d == -2)
    # pair each start with the next end, as the code does by index
    n = min(len(starts), len(ends))
    if n and ends[0] < starts[0]:
        ends = ends[1:]
        n = min(len(starts), len(ends))
    starts, ends = starts[:n], ends[:n]
    keep = (ends - starts) >= 5
    out = np.array([a + np.argmax(x[a:b]) for a, b in zip(starts[keep], ends[keep])], dtype=np.int64)
    return out, thr


class _Accum:
    """Accumulates, over the processed probe data, the PSTA of all channels, per-spike
    snippets of a block of channels, a shifted-time control PSTA and full traces of a few
    channels."""

    def __init__(self, spikes, block, trace_chans, n_total, shift):
        self.spikes = np.sort(np.asarray(spikes, dtype=np.int64))
        self.block = np.asarray(block)
        self.trace_chans = np.asarray(trace_chans)
        self.shift = shift
        self.sum = np.zeros((NCH, 2 * W + 1))
        self.sum_shift = np.zeros((len(self.block), 2 * W + 1))
        self.n = 0
        self.n_shift = 0
        self.snips = np.full((len(self.spikes), len(self.block), 2 * W + 1), np.nan, np.float32)
        self.traces = np.zeros((len(self.trace_chans), n_total), np.int16)
        # the code's truncated values minus the rounded ones (code file 1; a few bits at most)
        self.traces_code_diff = np.zeros((len(self.trace_chans), n_total), np.int8)
        self.hist_chans = None
        self.hist = None
        self.used = np.zeros(len(self.spikes), bool)
        self.used_shift = np.zeros(len(self.spikes), bool)


def _preprocess(raw):
    """raw: (L, NCH) int16 -> (NCH, L) float32, filtered and median-referenced; also the median
    subtracted (med) and the code's median (med_code, see ``code_trunc``)."""
    x = np.ascontiguousarray(raw.T, dtype=np.float32)
    y = signal.sosfiltfilt(HP_SOS, x, axis=1).astype(np.float32)
    # median over the 384 channels: mean of the 192nd and 193rd values (as np.median, faster)
    p = np.partition(y, NCH // 2, axis=0)
    lo, hi = p[:NCH // 2].max(axis=0), p[NCH // 2]
    med = 0.5 * (lo + hi)
    # code file 1 writes the filtfilt output into its int16 memmap (truncation towards zero),
    # then subtracts np.median(...).astype(int) of the truncated data; truncation is monotonic,
    # so that median is the mean of the truncated 192nd and 193rd values, truncated
    med_code = np.trunc(0.5 * (np.trunc(lo) + np.trunc(hi)))
    y -= med
    return y, med, med_code


def code_trunc(y_rows, med, med_code):
    """The code's integer data (code file 1) for some channels: trunc(filtered) - med_code, from
    the median-referenced rows y_rows and the medians of ``_preprocess``."""
    return np.trunc(y_rows + med) - med_code


def stream_cell(cell, central_guess, max_seconds=None, block_rows=2, trace_rows=1,
                shift=1500, chunk_seconds=4.0, read_patch=True, skip_probe=False, spikes=None):
    """Stream one cell's archive and return what the analyses need.

    central_guess: the channel around which per-spike snippets and full traces are kept (the
    table's chan_highest; the notebook checks that the PSTA's highest channel falls inside).
    max_seconds: read only the first max_seconds of the probe data (None for all of it); the
    patch files, after the probe data in the archive, are then not read.
    skip_probe: read through the probe data without processing it (to reach the patch files).
    spikes: patch spike times in probe samples, when the archive has no extracellular_spikes.npy.
    """
    t0 = time.time()
    res = {"cell": cell, "max_seconds": max_seconds}
    f = io.BufferedReader(RangeReader(cell_url(cell)), buffer_size=2**22)
    tf = tarfile.open(fileobj=f, mode="r|gz")
    block = block_channels(central_guess, block_rows)
    trace_chans = block_channels(central_guess, trace_rows)
    res["block"] = block
    res["trace_chans"] = trace_chans
    ex = None
    for m in tf:
        name = m.name.split("/")[-1]
        if not m.isfile():
            continue
        if name.endswith("expt_meta.csv"):
            txt = tf.extractfile(m).read().decode()
            res["meta_csv"] = txt
            import re
            nums = [int(v) for v in re.findall(r"(\d+)L?", txt.split("\n", 1)[1])]
            # "[(384L, n_npx), 'int16']","[n_patch, 'float64']" ; 16 and 64 are dtypes
            res["n_ch"], res["n_npx"], res["n_patch"] = nums[0], nums[1], nums[3]
        elif name.endswith("extracellular_spikes.npy"):
            ex = np.load(io.BytesIO(tf.extractfile(m).read()), allow_pickle=True).astype(np.int64)
            res["extracellular_spikes"] = ex
        elif name.endswith("npx_raw.bin") and skip_probe:
            continue
        elif name.endswith("npx_raw.bin"):
            assert m.size == res["n_ch"] * res["n_npx"] * 2
            n_total = res["n_npx"]
            n_read = n_total if max_seconds is None else min(n_total, int(max_seconds * FS))
            res["n_read"] = n_read
            if spikes is None:
                spikes = (ex + 5) if ex is not None else np.zeros(0, np.int64)
            acc = _Accum(spikes, block, trace_chans, n_read, shift)
            hist_chans, _ = code_block30(central_guess)
            hist = np.zeros((len(hist_chans), 65536), np.int64)
            hist_code = np.zeros((len(hist_chans), 65536), np.int64)
            keep_chans = np.union1d(trace_chans, hist_chans)
            t_idx = np.searchsorted(keep_chans, trace_chans)
            h_idx = np.searchsorted(keep_chans, hist_chans)
            fh = tf.extractfile(m)
            chunk = int(chunk_seconds * FS)
            buf = np.zeros((0, NCH), np.int16)
            buf_start = 0  # probe index of buf[0]
            out_next = 0  # next probe index to output
            pos = 0
            raw_sums = np.zeros(NCH)
            while pos < n_read:
                k = min(chunk, n_read - pos)
                data = fh.read(k * NCH * 2)
                arr = np.frombuffer(data, np.int16).reshape(-1, NCH)
                raw_sums += arr.sum(axis=0, dtype=np.int64)
                pos += arr.shape[0]
                buf = np.concatenate([buf, arr])
                last = pos >= n_read
                y, med, med_code = _preprocess(buf)
                # valid output: from out_next to (end - PAD) unless last block
                o0 = out_next - buf_start
                o1 = y.shape[1] if last else y.shape[1] - PAD
                if o1 > o0:
                    # start 2*W+2 samples back, for windows that straddle blocks
                    w0 = max(0, o0 - 2 * W - 2)
                    acc_out = y[:, w0:o1]
                    seg = np.rint(y[keep_chans, o0:o1]).astype(np.int16)
                    segc = code_trunc(y[keep_chans, o0:o1], med[o0:o1], med_code[o0:o1]).astype(np.int16)
                    acc.traces[:, buf_start + o0: buf_start + o1] = seg[t_idx]
                    acc.traces_code_diff[:, buf_start + o0: buf_start + o1] = \
                        np.clip(segc[t_idx].astype(np.int32) - seg[t_idx], -127, 127).astype(np.int8)
                    for j in range(len(hist_chans)):
                        hist[j] += np.bincount(seg[h_idx[j]].astype(np.int64) + 32768, minlength=65536)
                        hist_code[j] += np.bincount(segc[h_idx[j]].astype(np.int64) + 32768, minlength=65536)
                    _add_windows(acc, acc_out, buf_start + w0)
                    out_next = buf_start + o1
                # keep PAD samples of margin before the windows of the next block
                keep_from = max(0, out_next - buf_start - PAD - 2 * W - 2)
                buf = buf[keep_from:]
                buf_start += keep_from
            res["raw_mean_bits"] = raw_sums / n_read
            res["psta_uv"] = UV_PER_BIT * acc.sum / max(acc.n, 1)
            res["psta_shift_uv"] = UV_PER_BIT * acc.sum_shift / max(acc.n_shift, 1)
            res["n_psta"] = acc.n
            res["n_shift"] = acc.n_shift
            res["spikes_npx"] = acc.spikes
            res["snips_used"] = acc.used
            res["snips_bits"] = acc.snips
            res["traces_bits"] = acc.traces
            res["hist_chans"] = hist_chans
            res["hist"] = hist
            res["hist_code"] = hist_code
            res["traces_code_diff"] = acc.traces_code_diff
            res["t_probe"] = time.time() - t0
            if max_seconds is not None and n_read < n_total:
                break
            if not read_patch:
                break
        elif name.endswith("npx_sync.bin"):
            res["npx_sync_edges"] = _edges(np.frombuffer(tf.extractfile(m).read(), np.int16))
            res["npx_sync_len"] = m.size // 2
        elif name.endswith("patch_ch1.bin"):
            res["patch"] = np.frombuffer(tf.extractfile(m).read(), np.float64).copy()
        elif name.endswith("patch_sync.bin"):
            ps = np.frombuffer(tf.extractfile(m).read(), np.float64)
            res["patch_sync_edges"] = _edges((ps > 0.5 * (ps.max() + ps.min())).astype(np.int8))
            res["patch_sync_len"] = len(ps)
        elif name.endswith("wc_spike_samples.npy"):
            res["wc_spike_samples"] = np.load(io.BytesIO(tf.extractfile(m).read()),
                                              allow_pickle=True).astype(np.int64)
    try:
        f.close()
    except Exception:
        pass
    res["t_total"] = time.time() - t0
    return res


def _add_windows(acc, out, a):
    """Add the windows of spikes that lie fully within ``out`` (first sample at probe index a)."""
    L = out.shape[1]
    b = a + L
    sp = acc.spikes
    sel = np.flatnonzero((sp - W >= a) & (sp + W < b) & ~acc.used)
    for i in sel:
        w = out[:, sp[i] - W - a: sp[i] + W + 1 - a]
        acc.sum += w
        acc.snips[i] = w[acc.block]
        acc.used[i] = True
    acc.n += len(sel)
    s2 = sp + acc.shift
    sel = np.flatnonzero((s2 - W >= a) & (s2 + W < b) & ~acc.used_shift)
    for i in sel:
        acc.sum_shift += out[acc.block, s2[i] - W - a: s2[i] + W + 1 - a]
        acc.used_shift[i] = True
    acc.n_shift += len(sel)


def _edges(x):
    x = np.asarray(x).astype(np.int8)
    return np.flatnonzero(np.diff(x) > 0) + 1


# ---------------------------------------------------------------- measures

def pk2pk(psta):
    """Peak-peak amplitude per channel on samples 45 to 74 (code file 1)."""
    w = psta[..., int(0.75 * HALF):int(1.25 * HALF)]
    return w.max(axis=-1) - w.min(axis=-1)


def spike_features_adaptive(cell, samprate=30000.0, delta=5, fallback=False):
    """``extracellular_spike_features_adaptive`` of code file 3, without its plotting. Returns
    pk2pk amplitude, half-width (ms), symmetry, trough-to-peak duration (ms), ratio.

    The code raises the threshold in steps of 0.5 SD until the 5 samples after its first
    crossing are all below it; on a trough narrower than 5 samples no threshold satisfies this
    and the code fails (IndexError). With fallback=True the loop stops at the last threshold that
    the waveform still crosses (an assumption of this attempt; the notebook marks the cells)."""
    adaptive = 1
    baseline = int(len(cell) / 3)
    t = np.median(cell[:baseline]) - np.std(cell[:baseline]) * adaptive
    t_ia = 40 + np.where(cell[40:] <= t)[0][0]
    used_fallback = False
    while (cell[t_ia:t_ia + delta] > t).any():
        t_prev, ia_prev = t, t_ia
        adaptive += 0.5
        t = np.median(cell[:baseline]) - np.std(cell[:baseline]) * adaptive
        below = np.where(cell <= t)[0]
        if len(below) == 0:
            if not fallback:
                raise IndexError("no sample below the raised threshold")
            t, t_ia = t_prev, ia_prev
            used_fallback = True
            break
        t_ia = below[0]
    tro_i = np.argmin(cell)
    t_ib = tro_i + np.where(cell[tro_i:] >= t)[0][0]
    half_amp = (np.min(cell) + t) / 2.0
    half_a = np.where(cell <= half_amp)[0][0] - 1
    half_b = half_a + 1 + np.where(cell[half_a + 1:] >= half_amp)[0][0]
    symmetry_r = (tro_i - t_ia) / float((t_ib - tro_i))
    half_width = (half_b - half_a) * 1000 / samprate
    tro_pk_t = (np.argmax(cell[t_ia:]) - np.argmin(cell[t_ia:])) * 1000 / samprate
    tro_pk_r = abs(np.min(cell[t_ia:]) / float(np.max(cell[t_ia:])))
    pk = cell[np.argmax(cell)] - cell[np.argmin(cell)]
    return dict(pk2pk=pk, half_width=half_width, symmetry=symmetry_r, trough_peak=tro_pk_t,
                ratio=tro_pk_r, fallback=used_fallback)


def methods_features(w):
    """Half-width as the Methods define it ("duration at the half-amplitude of the negative peak",
    Materials and Methods, Spike features): the time the waveform stays at or below half the
    negative peak, measured from the baseline (median of the first third of the window, as in the
    code's function), with the two crossings interpolated linearly; and trough-to-peak, from the
    minimum to the maximum after it. Times in ms. No threshold loop, so it runs on any waveform."""
    w = np.asarray(w, dtype=float)
    base = np.median(w[:len(w) // 3])
    i = int(np.argmin(w))
    half = base + (w[i] - base) / 2.0
    a = i
    while a > 0 and w[a - 1] <= half:
        a -= 1
    b = i
    while b < len(w) - 1 and w[b + 1] <= half:
        b += 1
    left = a - (w[a] - half) / (w[a] - w[a - 1]) if a > 0 else float(a)
    right = b + (w[b] - half) / (w[b] - w[b + 1]) if b < len(w) - 1 else float(b)
    return dict(half_width=(right - left) * 1000 / FS,
                trough_peak=int(np.argmax(w[i:])) * 1000 / FS)


def canonical_shape(w):
    """Claims file reading (a) of the Methods' shape rule on a 121-sample PSTA: canonical when
    the global minimum comes before the global maximum, or the maximum comes first and the
    minimum's magnitude exceeds the maximum's."""
    imin, imax = int(np.argmin(w)), int(np.argmax(w))
    if imin < imax:
        return True
    return abs(w[imin]) > abs(w[imax])


def detect_npx(x, thr):
    """``spike_detection_npx`` of code file 4: downward crossings of thr, time of the minimum in
    the next 10 samples."""
    b = x - thr
    d = np.diff(np.sign(b))
    starts = np.flatnonzero(d <= -2)
    starts = starts[starts + 10 < len(x)]
    if len(starts) == 0:
        return starts
    idx = starts[:, None] + np.arange(10)[None, :]
    return starts + np.argmin(b[idx], axis=1)


def mad_threshold(x):
    x = np.asarray(x, dtype=np.float32)
    return -7 * np.median(np.abs(x - np.median(x)))


def detection_ratio(npx_spikes, patch_spikes_npx):
    """Code file 4: PETH of extracellular spikes around each patch spike within 50 ms (1500
    samples), 101 bins over -50 to 50 ms; the largest count in bins 48 to 50 over the number of
    patch spikes."""
    npx_spikes = np.sort(npx_spikes)
    diffs = []
    for s in patch_spikes_npx:
        lo = np.searchsorted(npx_spikes, s - 1500, side="right")
        hi = np.searchsorted(npx_spikes, s + 1500, side="left")
        diffs.append(npx_spikes[lo:hi] - s)
    # the code's crosscorrelate gives sua1 - sua2 with sua1 the shorter train, then flips the
    # sign when it swapped them, so differences are extracellular minus patch
    d = np.concatenate(diffs) if diffs else np.zeros(0)
    h = np.histogram(d / 30.0, bins=101, range=(-50, 50))[0]
    best = 48 + int(np.argmax(h[48:51]))
    return h[best] / len(patch_spikes_npx), h


def spike_features_code(snip_bits, gt_pk_lag, microvolts=True):
    """Per-spike features of code file 5 on one 121-sample snippet in bits. With microvolts=True
    every quantity is in microvolts (the claims file's main reading); with False the code's mixed
    units (peaks in microvolts minus a baseline in bits, half-amplitude mixing the two)."""
    s = np.asarray(snip_bits, dtype=float)
    n = len(s)
    if microvolts:
        sv = UV_PER_BIT * s
        baseline = np.median(sv)
        t_ia = gt_pk_lag
        t_ib = t_ia + 1
        while t_ia > 0 and sv[t_ia] <= baseline:
            t_ia -= 1
        while t_ib < n - 1 and sv[t_ib] <= baseline:
            t_ib += 1
        neg_pk_i = t_ia + int(np.argmin(sv[t_ia:t_ib])) if t_ib > t_ia else t_ia
        neg_pk_v = sv[neg_pk_i] - baseline
        pos_pk_i = t_ib + int(np.argmax(sv[t_ib:t_ib + 20]))
        pos_pk_v = sv[pos_pk_i] - baseline
        half_amp = (sv[neg_pk_i] + sv[t_ia]) / 2
        trace = sv
    else:
        baseline = np.median(s)
        t_ia = gt_pk_lag
        t_ib = t_ia + 1
        while t_ia > 0 and s[t_ia] <= baseline:
            t_ia -= 1
        while t_ib < n - 1 and s[t_ib] <= baseline:
            t_ib += 1
        neg_pk_i = t_ia + int(np.argmin(s[t_ia:t_ib])) if t_ib > t_ia else t_ia
        neg_pk_v = UV_PER_BIT * s[neg_pk_i] - baseline
        pos_pk_i = t_ib + int(np.argmax(s[t_ib:t_ib + 20]))
        pos_pk_v = UV_PER_BIT * s[pos_pk_i] - baseline
        half_amp = (neg_pk_v / UV_PER_BIT + s[t_ia]) / 2
        trace = s
    pk = pos_pk_v - neg_pk_v
    duration = (pos_pk_i - neg_pk_i) * 1000 / FS
    ia = np.where(trace[t_ia:] <= half_amp)[0]
    ib = np.where(trace[neg_pk_i:] >= half_amp)[0]
    half_width = ((neg_pk_i + ib[0]) - (t_ia + ia[0])) * 1000 / FS if len(ia) and len(ib) else np.nan
    latency = (neg_pk_i - 60) * 1000 / FS
    symmetry = (neg_pk_i - t_ia) / float(0.001 + (pos_pk_i - t_ib))
    ratio = abs(neg_pk_v / pos_pk_v) if pos_pk_v != 0 else abs(neg_pk_v / (pos_pk_v + 0.1))
    return [pk, half_width, duration, symmetry, ratio, latency, abs(neg_pk_v), pos_pk_v]


FEATURES = ["pk2pk", "half_width", "duration", "symmetry", "ratio", "latency", "neg_peak", "pos_peak"]


def cell_spike_features(snips_bits, gt_pk_lag, microvolts=True):
    """Features of every spike, with the code's carry-over of the previous spike's value when
    duration or half-width is negative or symmetry exceeds 10 (code file 5)."""
    F = np.array([spike_features_code(s, gt_pk_lag, microvolts) for s in snips_bits])
    for i in range(1, len(F)):
        if F[i, 2] < 0:
            F[i, 2] = F[i - 1, 2]
        if not (F[i, 1] >= 0):
            F[i, 1] = F[i - 1, 1]
        if F[i, 3] > 10:
            F[i, 3] = F[i - 1, 3]
    return F


def rolling(a, w, fn):
    r = np.full(len(a), np.nan)
    for i in range(w - 1, len(a)):
        r[i] = fn(a[i - w + 1:i + 1])
    return r


def butter_lowpass_filter(data, cutoff=3000, fs=30000, order=5):
    b, a = signal.butter(order, cutoff / (0.5 * fs), btype="low")
    return signal.lfilter(b, a, data)


def classify_waveform(recording, Tm=3):
    """``classify_waveform`` of code file 7, as written (Python 2 semantics kept)."""
    filtered = butter_lowpass_filter(recording, 3000, 30000)
    fd = np.diff(filtered)
    sd = np.std(filtered[0:40])
    T = np.empty(120)
    T[0:60] = sd
    T[60:] = 10 * sd
    Tneg = np.empty(120)
    Tneg[0:65] = -sd * Tm
    Tneg[65:] = -sd * 30
    possub = fd - T
    going_up = np.where(np.diff(np.sign(possub)) > 0)[0]
    negsub = fd - Tneg
    going_down = np.where(np.diff(np.sign(negsub)) < 0)[0]

    def code(up, down):
        allc = sorted(np.concatenate((up, down)).tolist())
        out = []
        for v in allc:
            r = v
            if v in up:
                r = int(np.sign(v))
            if v in down:
                r = int(np.sign(-v))
            out.append(r)
        return out

    allcrosses = code(going_up, going_down)
    if len(allcrosses) == 1:
        if allcrosses[0] == 1:
            Tneg[:] = -sd * 0.5
            negsub = fd - Tneg
            j = int(np.argmin(negsub))
            # as written in the code: negsub[j-10:j+10] with Python's slicing, which is empty
            # when j < 10 (a negative start counts from the end)
            going_down = j - 10 + np.where(np.diff(np.sign(negsub[j - 10:j + 10])) < 0)[0]
            allcrosses = code(going_up, going_down)
        elif allcrosses[0] == -1:
            T[60:] = 10 * sd * 0.1
            possub = fd - T
            j = int(np.argmin(possub[40:60]))
            going_up = j + np.where(np.diff(np.sign(possub[j:])) > 0)[0]
            allcrosses = code(going_up, going_down)
    s = "".join(str(e) for e in allcrosses)
    if s == "-111":
        s = "-11"
    if s == "1-111":
        s = "1-11"
    return s


def _hist_median(h, offset=32768):
    c = np.cumsum(h)
    n = c[-1]
    lo = np.searchsorted(c, (n - 1) // 2, side="right")
    hi = np.searchsorted(c, n // 2, side="right")
    return (lo + hi) / 2.0 - offset


def hist_mad_threshold(h, offset=32768):
    """-7 * median(|x - median(x)|) from a histogram of integer values (exact for integers)."""
    med = _hist_median(h, offset)
    vals = np.arange(len(h)) - offset
    dev = np.abs(vals - med)
    order = np.argsort(dev, kind="stable")
    c = np.cumsum(h[order])
    n = c[-1]
    lo = dev[order][np.searchsorted(c, (n - 1) // 2, side="right")]
    hi = dev[order][np.searchsorted(c, n // 2, side="right")]
    return -7 * (lo + hi) / 2.0


def process_cell(cell, central_guess, max_seconds=None, vclamp=True, two_pass=False):
    """Stream a cell and reduce it to what the notebook needs (run in a worker process).

    two_pass: for a cell without extracellular_spikes.npy, first read the archive through to
    the patch files (probe data skipped) for the patch spike times, then stream the probe data
    (the first max_seconds of it) a second time."""
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    first = None
    if two_pass:
        first = stream_cell(cell, central_guess, skip_probe=True)
        m = first["n_patch"] / float(first["n_npx"])
        spk = (first["wc_spike_samples"] / m).astype(np.int64)
        r = stream_cell(cell, central_guess, max_seconds=max_seconds, spikes=spk)
        for k in ("npx_sync_edges", "npx_sync_len", "patch", "patch_sync_edges", "patch_sync_len",
                  "wc_spike_samples"):
            r[k] = first[k]
        r["t_total"] += first["t_total"]
    else:
        r = stream_cell(cell, central_guess, max_seconds=max_seconds)
    out = {k: r[k] for k in ("cell", "max_seconds", "n_ch", "n_npx", "n_patch", "n_read", "n_psta",
                             "n_shift", "t_probe", "t_total", "block", "trace_chans", "hist_chans",
                             "meta_csv") if k in r}
    # Re-centre the windows on the patch spikes. The archive's extracellular_spikes.npy is the
    # patch spike times shifted by a constant per cell (it marks the extracellular peak); while
    # streaming, windows are centred on it plus 5 samples. Where the patch spike file was read,
    # the shift to the code's int(patch sample / m) is measured and the windows moved by it.
    offset = 0
    out["alignment"] = "patch spikes (code conversion)" if two_pass else "extracellular_spikes.npy + 5"
    if "wc_spike_samples" in r and "extracellular_spikes" in r and not two_pass:
        m_ = r["n_patch"] / float(r["n_npx"])
        d = (r["wc_spike_samples"] / m_).astype(np.int64) - (r["extracellular_spikes"] + 5)
        out["ex_offsets"] = np.unique(d)
        if len(np.unique(d)) == 1 and abs(int(d[0])) <= EXT:
            offset = int(d[0])
            out["alignment"] = "patch spikes (code conversion)"
    out["offset"] = offset
    sl = slice(EXT + offset, EXT + offset + 2 * HALF + 1)
    r["psta_uv"] = r["psta_uv"][:, sl]
    r["psta_shift_uv"] = r["psta_shift_uv"][:, sl]
    r["snips_bits"] = r["snips_bits"][:, :, sl]
    out["psta_uv"] = r["psta_uv"].astype(np.float32)
    out["psta_shift_uv"] = r["psta_shift_uv"].astype(np.float32)
    out["raw_mean_bits"] = r["raw_mean_bits"]
    pp = pk2pk(r["psta_uv"])
    hi = int(np.argmax(pp))
    out["highest"] = hi
    out["pk2pk_highest"] = float(pp[hi])
    out["n_spikes_listed"] = len(r["spikes_npx"])
    block = list(r["block"])
    used = r["snips_used"]
    out["snips"] = {}
    for c in {hi, central_guess}:
        if c in block:
            out["snips"][c] = r["snips_bits"][used, block.index(c), :]
    out["spike_index_used"] = np.flatnonzero(used)
    # thresholds of the code's 30-channel block around the table's channel
    out["thr_block_bits"] = np.array([hist_mad_threshold(h) for h in r["hist"]])
    # detection on the channels kept in full
    patch_npx = r["spikes_npx"][r["spikes_npx"] < r["n_read"]]
    out["two_pass"] = two_pass
    if "wc_spike_samples" in r:
        m = r["n_patch"] / float(r["n_npx"])
        conv = (r["wc_spike_samples"] / m).astype(np.int64)
        conv = conv[conv < r["n_read"]]
        out["ex_plus5_equals_code"] = bool(np.array_equal(np.sort(r["extracellular_spikes"] + 5), np.sort(conv))) \
            if "extracellular_spikes" in r else None
        out["n_wc"] = len(r["wc_spike_samples"])
        patch_npx = conv
    out["n_patch_spikes_used"] = len(patch_npx)
    # variant: the code's truncated integer data (code file 1) in place of the rounded data
    out["thr_block_bits_code"] = np.array([hist_mad_threshold(h) for h in r["hist_code"]])
    det, det_code = {}, {}
    tch = list(r["trace_chans"])
    for c in {hi, code_block30(hi)[1], central_guess, code_block30(central_guess)[1]}:
        if c is not None and c in tch and len(patch_npx):
            x = r["traces_bits"][tch.index(c)]
            for d, xx in ((det, x), (det_code, x.astype(np.int32) + r["traces_code_diff"][tch.index(c)])):
                thr = mad_threshold(xx)
                sp = detect_npx(xx, thr)
                ratio, h = detection_ratio(sp, patch_npx)
                d[c] = dict(thr_bits=float(thr), n_detected=len(sp), ratio=float(ratio), hist=h,
                            spikes=np.asarray(sp, dtype=np.int64))
    out["detection"] = det
    out["detection_code"] = det_code
    # free the full traces before the patch trace is filtered (memory)
    r.pop("traces_bits", None)
    r.pop("traces_code_diff", None)
    if "patch" in r:
        fs_patch = r["n_patch"] / float(r["n_npx"]) * FS
        out["fs_patch"] = fs_patch
        for name, cut in (("methods_100Hz", 100.0), ("code_167Hz", 100.0 * fs_patch / FS)):
            s, thr = patch_spikes(r["patch"], fs_patch, vclamp, cut)
            out[f"patch_{name}_n"] = len(s)
            out[f"patch_{name}_samples"] = s
            if "wc_spike_samples" in r:
                out[f"patch_{name}_match"] = int(np.isin(s, r["wc_spike_samples"]).sum())
        ne, pe = r["npx_sync_edges"], r["patch_sync_edges"]
        out["sync_edges"] = (len(ne), len(pe))
        out["npx_sync_len"] = r["npx_sync_len"]
        out["patch_sync_len"] = r["patch_sync_len"]
        k = min(len(ne), len(pe))
        if k:
            m = r["n_patch"] / float(r["n_npx"])
            out["sync_resid_samples"] = (pe[:k] / m - ne[:k])
    return out
