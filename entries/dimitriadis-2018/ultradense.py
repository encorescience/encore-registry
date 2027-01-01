"""Loading and spike sorting for CRCNS hdr-1, the ultra-dense survey of Dimitriadis et al. (2018).

18 recordings with a passive probe of 255 electrodes (17 rows of 15) and one large reference, each a
.tar.gz holding one raw binary file (int16, 256 channels, 20 kHz, 0.195 uV per bit: each recording's
x_ReadMe.docx). `stream` reads them from the public S3 bucket without writing them to disk.

Where each parameter comes from ("claims" is the criterion or a convention M1 to M3 of
claims/dimitriadis-2018.yaml, which cite the paper or the authors' repository
github.com/georgedimitriadis/themeaningofbrain at commit f138cf5):
- Filter: third-order Butterworth, 250 to 9500 Hz, forward and backward (Methods, Analysis; claims M2).
- Noise: median(|signal| / 0.6745) over 5 s (Methods; claims M1).
- Non-functional electrodes: the 16 channels listed in the code (claims M3).
- Baseline: mean of the first 10 samples of the mean waveform (code; claims fig7b-adjacent-electrodes).
- Peak to peak within the central 40 samples (code; claims fig7b-example-peaks).
- Footprint: electrodes that pass the rule and are joined to the largest one through neighbours in the
  grid (claims). Neighbours share a side here; the stricter of the two usual choices.
- Sorter: the paper used Kilosort (Pachitariu et al. 2016) and curation by hand, without giving its
  settings. Kilosort 1 needs MATLAB and a GPU. ASSUMPTION: Kilosort4 (the same authors' Python version)
  stands in for it, and its "good" label (refractory period, contamination below 20%) stands in for the
  curated single units. Settings that differ from its defaults: nblocks=0 (no drift correction, as in
  Kilosort 1); Th_single_ch=4 (default 6; at 6 too few single-channel crossings remain on this very
  dense probe after whitening for it to learn its waveform shapes); dmin=12 um and batches of 40000
  samples, for speed.
- Kilosort's own diagnostic figures are switched off (they took about half of the time and are not used).
  The clustering seed is the claim's. The instruction set of PyTorch, MKL and OpenBLAS is held at AVX2, so
  that rounding differs less between machines. The result repeats exactly on one machine, but a few units
  still differ from one type of processor to another.
- Stretch sorted: SORT_SECONDS from the middle of each recording. ASSUMPTION: the paper does not say
  which spikes were averaged.
"""
import io
import os
import re
import tarfile
import tempfile
import time
import zipfile
import zlib

os.environ.setdefault("ATEN_CPU_CAPABILITY", "avx2")
os.environ.setdefault("MKL_CBWR", "AVX2")
os.environ.setdefault("OPENBLAS_CORETYPE", "Haswell")
# OpenBLAS 0.3.34 (in numpy 2.5.2 and later) can crash with the Haswell kernels on AMD Zen 4 and 5 processors, unless
# it is given an L2 size other than 1024 KB (OpenMathLib/OpenBLAS#6021). No effect on other processors.
os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")
os.environ.setdefault("KILOSORT_LOCAL_DOWNLOADS_PATH", os.path.join(tempfile.gettempdir(), "kilosort"))

import numpy as np
import openpyxl
import requests
from isal import igzip
from scipy import ndimage, signal

DATASET_VERSION = "unversioned"              # CRCNS publishes no versions of hdr-1; pinned by checksums.md5
BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/hdr-1/live/"
FS = 20000
UV_PER_BIT = 0.195
N_CHANNELS = 256
REFERENCE = 31
NON_FUNCTIONAL = [7, 8, 19, 28, 30, 32, 34, 94, 131, 137, 148, 149, 151, 162, 171, 232]
SORT_SECONDS = 180
REFRACTORY = 40                              # samples (2 ms), for the share of short intervals that is reported
HALF = 40                                    # samples either side of the spike in a mean waveform
SETTINGS = dict(fs=FS, batch_size=40000, nblocks=0, Th_single_ch=4, dmin=12)


def seed_of(claim):
    return zlib.crc32(f"dimitriadis-2018/{claim}".encode())


def get(path):
    r = requests.get(BASE + path, timeout=120)
    r.raise_for_status()
    return r.content


def summary_table():
    """DataSummary.xlsx: label, file name, depth, AP and ML of each recording."""
    sheet = openpyxl.load_workbook(io.BytesIO(get("docs/DataSummary.xlsx"))).active
    return [row[:5] for row in sheet.iter_rows(min_row=3, values_only=True) if row[0]]


def listing(prefix):
    """Every file of a data set in the CRCNS bucket (hdr-1/ or spe-2/), with its size in bytes."""
    r = requests.get("https://crcnsarchive.s3-us-west-2.amazonaws.com/", timeout=120,
                     params={"list-type": "2", "prefix": prefix, "max-keys": "1000"})
    r.raise_for_status()
    if "<IsTruncated>true" in r.text:
        raise ValueError("listing is longer than one page")
    found = re.findall(r"<Key>(.*?)</Key>.*?<Size>(\d+)</Size>", r.text)
    return {k: int(n) for k, n in found if not k.endswith("/")}


def docx_text(raw):
    """Plain text of a .docx file, one line per paragraph."""
    xml = zipfile.ZipFile(io.BytesIO(raw)).read("word/document.xml").decode()
    return re.sub(r"<[^>]+>", "", re.sub(r"</w:p>", "\n", xml))


def description():
    """The data set's own description, as text."""
    return docx_text(get("docs/crcns_hdr-1_data_description.docx"))


def electrode_map():
    """MapElectrodes.xlsx: amplifier channel at each place of the grid, top row first, and the cell above
    it, which holds the large reference."""
    sheet = openpyxl.load_workbook(io.BytesIO(get("docs/MapElectrodes.xlsx"))).active
    grid = [[c.value for c in row] for row in sheet["C3:Q19"]]
    return np.array(grid, dtype=int), sheet["C2"].value


def open_recording(label):
    """The binary file of a recording as a forward-only stream: (response, file name, bytes, stream)."""
    r = requests.get(BASE + f"data/{label}.tar.gz", stream=True, timeout=300)
    r.raise_for_status()
    tar = tarfile.open(fileobj=igzip.IGzipFile(fileobj=r.raw), mode="r|", bufsize=1 << 20)
    for member in tar:
        if member.name.endswith(".bin"):
            return r, member.name, member.size, tar.extractfile(member)
    raise FileNotFoundError(label)


def read_samples(stream, count, channels=None):
    """The next `count` samples of a stream, samples x channels (int16)."""
    out, done = None, 0
    while done < count:
        n = min(FS * 5, count - done)
        block = np.frombuffer(stream.read(n * N_CHANNELS * 2), "<i2").reshape(-1, N_CHANNELS)
        if channels is not None:
            block = block[:, channels]
        if out is None:
            out = np.empty((count, block.shape[1]), np.int16)
        out[done:done + len(block)] = block
        done += len(block)
        if len(block) < n:
            break
    return out[:done]


def skip_samples(stream, count):
    left = count * N_CHANNELS * 2
    while left > 0:
        left -= len(stream.read(min(left, 1 << 24)))


def read_start(label, seconds=5):
    r, name, size, stream = open_recording(label)
    data = read_samples(stream, seconds * FS)
    r.close()
    return dict(label=label, file=name, bytes=size, data=data)


_SOS = signal.butter(3, [250, 9500], "bandpass", fs=FS, output="sos")


def bandpass(x, axis=0):
    return signal.sosfiltfilt(_SOS, np.asarray(x, float), axis=axis)


def noise(filtered, axis=0):
    return np.median(np.abs(filtered), axis=axis) / 0.6745


def _sort(data, xy, seed, cache):
    """Kilosort4 on samples x channels held in memory. `cache` keeps the first detection pass, which does
    not depend on the clustering seed, so that a second seed repeats only what follows it."""
    import logging

    import torch
    from kilosort import plots, run_kilosort, spikedetect

    for name in ("plot_diagnostics", "plot_spike_positions"):
        setattr(plots, name, lambda *args, **kwargs: None)
    logging.disable(logging.CRITICAL)
    torch.set_num_threads(1)
    original = spikedetect.run

    def detect(ops, *args, **kwargs):
        if "result" not in cache:
            before = set(ops)
            st, tF, ops = original(ops, *args, **kwargs)
            if not cache["last"]:
                cache["result"] = (st.copy(), tF.copy(), {k: ops[k] for k in set(ops) - before})
            return st, tF, ops
        st, tF, new = cache["result"]
        ops.update(new)
        if cache.get("last"):
            del cache["result"]                      # the last seed may use the kept arrays themselves
            return st, tF, ops
        return st.copy(), tF.copy(), ops

    n = data.shape[1]
    probe = dict(chanMap=np.arange(n), xc=xy[:, 0].astype("f4"), yc=xy[:, 1].astype("f4"),
                 kcoords=np.zeros(n), n_chan=n)
    spikedetect.run = detect
    try:
        with tempfile.TemporaryDirectory() as folder:
            # Kilosort asks for a file that exists; the data come from memory (file_object).
            placeholder = os.path.join(folder, "in_memory.bin")
            open(placeholder, "w").close()
            result = run_kilosort(settings=dict(SETTINGS, n_chan_bin=n, cluster_init_seed=int(seed)),
                                  probe=probe, filename=placeholder, file_object=data, data_dtype="int16",
                                  results_dir=folder, device=torch.device("cpu"))
    finally:
        spikedetect.run = original
    st, clusters, good, contamination = result[1], result[2], result[6], result[7]
    return (st[:, 0].astype(int), np.asarray(clusters).astype(int), np.asarray(good).astype(bool),
            np.asarray(contamination, float))


def _mean_waveforms(data, groups):
    """Mean waveform (uV) of each group of times on each channel, filtered and unfiltered."""
    offsets = np.arange(-HALF, HALF + 1)
    times = np.concatenate(groups)
    edges = np.cumsum([0] + [len(g) for g in groups])[:-1]
    counts = np.array([len(g) for g in groups])[:, None]
    index = times[:, None] + offsets
    shape = (len(groups), data.shape[1], len(offsets))
    filtered, unfiltered = np.empty(shape, "f4"), np.empty(shape, "f4")
    for c in range(data.shape[1]):
        trace = data[:, c].astype("f4") * UV_PER_BIT
        for out, x in ((unfiltered, trace), (filtered, bandpass(trace).astype("f4"))):
            out[:, c] = np.add.reduceat(x[index], edges, axis=0) / counts
    return filtered, unfiltered


def sort_recording(job):
    """Stream, sort and average one recording. job: label, grid, seeds (the first is the claim's own; the
    others repeat the clustering), null_seeds. Runs in a process of its own."""
    started = time.time()
    label, grid = job["label"], job["grid"]
    functional = np.array([c for c in grid.ravel() if c not in NON_FUNCTIONAL])
    where = {c: (i, j) for (i, j), c in np.ndenumerate(grid)}
    rowcol = np.array([where[c] for c in functional])
    xy = np.column_stack([rowcol[:, 1] * 6.0, (16 - rowcol[:, 0]) * 6.0])
    r, name, size, stream = open_recording(label)
    total = size // (2 * N_CHANNELS)
    count = min(job.get("seconds", SORT_SECONDS) * FS, total)
    first = (total - count) // 2
    skip_samples(stream, first)
    data = read_samples(stream, count, functional)
    r.close()
    out = dict(label=label, first=first, samples=len(data), functional=functional, rowcol=rowcol,
               sigma=noise(bandpass(data[:5 * FS] * UV_PER_BIT)), sorts=[], read_s=time.time() - started)
    cache = {}
    for k, seed in enumerate(job["seeds"]):
        cache["last"] = k == len(job["seeds"]) - 1
        times, clusters, good, contamination = _sort(data, xy, seed, cache)
        inside = (times > HALF) & (times < len(data) - HALF - 1)
        ids = [u for u in np.unique(clusters) if (inside & (clusters == u)).sum() >= 2]
        groups = [times[inside & (clusters == u)] for u in ids]
        sorting = dict(seed=seed, good=good[ids], n=np.array([len(g) for g in groups]),
                       dropped_units=len(np.unique(clusters)) - len(ids), contamination=contamination[ids],
                       short_intervals=np.array([(np.diff(np.sort(g)) < REFRACTORY).mean() for g in groups]))
        if k == 0:
            sorting["times"] = groups[:]
        real = len(groups)
        nulls = job["null_seeds"] if k == 0 else []
        for s in nulls:
            rng = np.random.default_rng(s)
            groups += [rng.integers(HALF + 1, len(data) - HALF - 1, n) for n in sorting["n"]]
        filtered, unfiltered = _mean_waveforms(data, groups)
        sorting["filtered"] = filtered[:real]
        if k == 0:
            sorting["unfiltered"] = unfiltered[:real]
            sorting["null"] = filtered[real:].reshape(len(nulls), real, *filtered.shape[1:])
        out["sorts"].append(sorting)
    out["total_s"] = time.time() - started
    return out


def troughs(waveforms):
    """Depth of the trough below the mean of the first 10 samples (uV, positive), per electrode."""
    return waveforms[..., :10].mean(-1) - waveforms.min(-1)


def peak_to_peak(waveforms):
    central = waveforms[..., HALF - 20:HALF + 20]
    return central.max(-1) - central.min(-1)


def coincident(a, b, within=10):
    """Share of the spikes of the unit with fewer spikes that fall within `within` samples of the other's."""
    a, b = sorted((np.sort(a), np.sort(b)), key=len)
    i = np.searchsorted(b, a)
    gap = np.minimum(np.abs(a - b[np.clip(i, 0, len(b) - 1)]), np.abs(a - b[np.clip(i - 1, 0, len(b) - 1)]))
    return float((gap <= within).mean())


def footprint(depth, rowcol, rule, sigma):
    """Number of electrodes in a unit's footprint. rule "a": trough deeper than the electrode's noise;
    rule "b": trough below the median trough of all electrodes by more than 0.1 of their standard
    deviation."""
    passed = depth > sigma if rule == "a" else depth > np.median(depth) + 0.1 * np.std(depth)
    grid = np.zeros((17, 15), bool)
    grid[rowcol[passed, 0], rowcol[passed, 1]] = True
    labels, _ = ndimage.label(grid)
    peak = labels[tuple(rowcol[np.argmax(depth)])]
    return int((labels == peak).sum()) if peak else 0
