"""Loading and measures for the zebra finch HVC tetrode data of CRCNS am-1.

Day, Kerrigan, Aoki & Nick (2011), J Neurophysiol 106:3205-3215, doi:10.1152/jn.00468.2011.
Data set crcns:am-1/unversioned (doi:10.6080/K0SF2T3M).

Each zip holds one session of one bird: the raw recording (a MATLAB Data Acquisition file named
data*.txt), and one folder per tetrode with the detected events, their features, and the authors'
sorted clusters. The zips are opened in place on the public S3 bucket; nothing is written to disk.

What the files hold (the archive describes them in one line each; the rest was found here):

- `<t-file>_<k>.t`: every spike of cluster k, in samples from the start of the recording, big-endian
  uint32 after an MClust text header. The header says tenths of milliseconds; they are samples.
- `cluster<k>.mat`: `spktimesWithStim`, the same spikes, and `spktimes`, the authors' spontaneous
  subset. In some folders the subset covers another period (see `spontaneous`).
- `*_energy.fd`, `*_energyD1.fd`, `*_wavePC1.fd`: the features of every event on 4 channels.
- `stimtimes.mat`: stimulus times in samples, found by the authors in each tetrode's recording.
- `latency<k>.mat`: `lat`, the authors' latency (ms) and stimulus time (s) for each driven spike.
- `twv.mat`, `twvlong.mat`: 22- and 64-point waveforms of every event, in volts, sign inverted
  (Toolbox/prep4Clust.m: `dat=-dat`, "biggest spikes are usually downward deflecting").

Where the parameters come from:

- `FS`: 22.05 kHz (Methods, Recording and electrical stimulation); filestats gives 22050.717.
- `REFRACTORY_MS`, `L_RATIO_MAX`, `ISOLATION_MIN`, `VIOLATIONS_MAX`: Methods, Spike sorting.
- `POST_STIM_S`: "All spikes that were collected during and 100 ms after stimulation were
  excluded" (Methods, Identification of clustered antidromic single units).
- `VARIABILITY_MAX_US`: 125 us (same section).
- `WINDOW_S`: +/- 5 ms (Methods, Analyses of functional interactions and statistics).
- `EPOCH_GAP_S`: stimuli come at 0.5 Hz (Methods), so a stretch of 60 s without one lies between
  stimulation epochs. The 60 s is a choice made here; `longest_only` gives the variant.
- `LAT_HALF_MS`: antidromic spikes are looked for within +/- 1.6 ms, half the shaded band of
  Fig. 5 (claims file, fig5b-collision), of the unit's main latency.
- `listed`, `three_sd`: which driven spikes a latency is taken over. The paper does not say; the
  notebook runs four readings and adopts the authors' own lists of trials (an assumption).
- `listed`, `three_sd`: which driven spikes a latency is taken over. The paper does not say; the
  notebook runs four readings and adopts the authors' own lists of trials (an assumption).
- `listed`, `three_sd`: which driven spikes a latency is taken over. The paper does not say; the
  notebook runs four readings and adopts the authors' own lists of trials (an assumption).
- `listed`, `three_sd`: which driven spikes a latency is taken over. The paper does not say; the
  notebook runs four readings and adopts the authors' own lists of trials (an assumption).
- `MERGE_S`: stimulus times found on several tetrodes within 5 ms are one stimulus (made here).
"""

from __future__ import annotations

import io
import re
import struct
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from zipfile import ZipFile

import fsspec
import numpy as np
from scipy.io import loadmat
from scipy.stats import chi2

BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/"
FS = 22050.0
REFRACTORY_MS, L_RATIO_MAX, ISOLATION_MIN, VIOLATIONS_MAX = 1.0, 0.1, 16.0, 1.0
VARIABILITY_MAX_US = 125.0
POST_STIM_S, WINDOW_S, EPOCH_GAP_S, LAT_HALF_MS, MERGE_S = 0.1, 0.005, 60.0, 1.6, 0.005
PAPER_ACCEPTED = "2011-09-03"      # title page of the paper


def seed(claim: str) -> int:
    return zlib.crc32(f"day-2011/{claim}".encode())


def get_text(name: str) -> str:
    return urllib.request.urlopen(BUCKET + "am-1/" + name).read().decode("latin1")


@lru_cache(1)
def zip_keys() -> dict[str, str]:
    """Session number -> key of its zip in the bucket."""
    xml = urllib.request.urlopen(BUCKET + "?list-type=2&prefix=am-1/").read().decode()
    keys = re.findall(r"<Key>(am-1/\d{4}_[^<]*\.zip)</Key>", xml)
    return {k[5:9]: k for k in keys}


@lru_cache(None)
def open_zip(session: str) -> ZipFile:
    return ZipFile(fsspec.open(BUCKET + zip_keys()[session], block_size=2**20).open())


def members(session: str) -> list[str]:
    return [i.filename for i in open_zip(session).infolist()
            if "__MACOSX" not in i.filename and not i.filename.endswith("/")]


def read_mat(session: str, name: str, variables=None) -> dict:
    return loadmat(io.BytesIO(open_zip(session).read(name)), variable_names=variables)


def readme_table() -> list[dict]:
    """The identified units as README.txt lists them."""
    rows = []
    for line in get_text("README.txt").splitlines():
        p = line.split("\t")
        if len(p) >= 8 and re.fullmatch(r"\d{4}", p[0].strip()):
            t, c = re.fullmatch(r"T(\d)C(\d+)", p[4].strip()).groups()
            rows.append(dict(session=p[0].strip(), target=p[1].strip(), bird=p[2].strip(),
                             age=int(p[3]), tet=int(t), clu=int(c), latency=float(p[5]),
                             sd_us=float(p[7])))
    return rows


def _t_file(raw: bytes) -> np.ndarray:
    mark = b"%%ENDHEADER\n"
    return np.frombuffer(raw[raw.index(mark) + len(mark):], ">u4").astype(np.int64)


def load_session(session: str, features: bool = True) -> dict:
    """Every tetrode folder of a session, its clusters, stimuli and (optionally) features."""
    z, names = open_zip(session), members(session)
    dirs = sorted({n.rsplit("/", 1)[0] for n in names if re.search(r"_Tet\d/stimtimes\.mat$", n)})
    info = read_mat(session, next(n for n in names if re.search(r"/info[^/]*\.mat$", n)))
    out = dict(session=session, tets={}, datenum=float(info["DaqStart"].ravel()[0]))
    stims = []
    for d in dirs:
        tet = int(d[-1])
        files = {n.rsplit("/", 1)[1]: n for n in names if n.rsplit("/", 1)[0] == d}
        fst = read_mat(session, files[f"filestats{tet}.mat"])
        t = dict(dir=d, files=files, stim=np.sort(
            read_mat(session, files["stimtimes.mat"], ["stimtimes"])["stimtimes"].ravel()
            .astype(np.int64)), channels=fst["channels"].ravel(),
            timerange=fst["timerange"].ravel().astype(float),
            n_samples=int(fst["triallen"].ravel()[0]), clusters={}, latency={}, authors_spont={},
            extra_t=[])
        stims.append(t["stim"])
        good = read_mat(session, files["clustdat.mat"], ["goodclusters"])["goodclusters"]
        t["good"] = [int(k) for k in good.ravel()]
        for f, n in files.items():
            if m := re.fullmatch(r"t\d+-\d_0?(\d+)\.t", f):
                k = int(m[1])
                if f"cluster{k}.mat" in files:
                    t["clusters"][k] = _t_file(z.read(n))
                    t["authors_spont"][k] = read_mat(session, files[f"cluster{k}.mat"],
                                                     ["spktimes"])["spktimes"].ravel()
                else:
                    t["extra_t"].append(k)
            elif m := re.fullmatch(r"latency(\d+)\.mat", f):
                t["latency"][int(m[1])] = read_mat(session, n)["lat"]
        if features:
            fd, valid = [], None
            for kind in ("energy", "energyD1", "wavePC1"):
                q = read_mat(session, next(n for f, n in files.items()
                                           if re.search(rf"-\d_{kind}\.fd$", f, re.I)))
                fd.append(q["FeatureData"])
            # tetrode 4 repeats its third channel (12 12): only distinct channels carry features
            keep = [i for i, c in enumerate(t["channels"]) if c not in t["channels"][:i]]
            t["features"] = np.hstack([x[:, keep] for x in fd])
            t["event_times"] = q["FeatureTimestamps"].ravel().astype(np.int64)
        out["tets"][tet] = t
    s = np.sort(np.concatenate(stims))
    out["stim"] = s[np.r_[True, np.diff(s) > MERGE_S * FS]]
    out["clustered_end"] = max(np.floor(t["timerange"][1] / 60) * 60 for t in out["tets"].values())
    out["duration"] = max(t["n_samples"] for t in out["tets"].values()) / FS
    return out


def load_many(sessions, with_features=()) -> dict:
    with ThreadPoolExecutor(8) as pool:
        return dict(zip(sessions, pool.map(lambda s: load_session(s, s in with_features), sessions)))


def units(sess: dict):
    for tet, t in sess["tets"].items():
        for k in sorted(t["clusters"]):
            yield (tet, k), t["clusters"][k]


# ---- cluster quality --------------------------------------------------------------------------

def quality(features: np.ndarray, member: np.ndarray) -> tuple[float, float]:
    """L-ratio (Schmitzer-Torbert et al. 2005) and isolation distance (Harris et al. 2001).

    Mahalanobis distances of all other events of the tetrode to the cluster. L-ratio is the sum of
    1 - chi2 CDF over the other events, divided by the number of cluster spikes; isolation distance
    is the squared distance of the n-th closest other event, n being the number of cluster spikes
    (not defined when fewer than n other events exist).
    """
    x, n = features[member], int(member.sum())
    if n <= features.shape[1] + 1:
        return np.nan, np.nan
    inv = np.linalg.inv(np.cov(x.T))
    dev = features[~member] - x.mean(0)
    d2 = np.einsum("ij,jk,ik->i", dev, inv, dev)
    iso = np.partition(d2, n - 1)[n - 1] if n <= d2.size else np.nan
    return float(chi2.sf(d2, features.shape[1]).sum() / n), float(iso)


def violations(samples: np.ndarray) -> float:
    """Percent of interspike intervals below 1 ms."""
    isi = np.diff(np.sort(samples)) / FS * 1000
    return 100.0 * float(np.mean(isi < REFRACTORY_MS)) if isi.size else np.nan


def paper_features(waves: np.ndarray, normalise: bool) -> np.ndarray:
    """Energy, energy of the derivative and first principal component, per channel.

    waves: events x channels x 22 points. Energy is the root mean square of the waveform, as in
    MClust. The component is of the waveforms as recorded or divided by their energy.
    """
    out = []
    for kind in ("energy", "energyD1", "pc1"):
        for c in range(waves.shape[1]):
            w = waves[:, c, :]
            e = np.sqrt(np.mean(w**2, axis=1))
            if kind == "energy":
                out.append(e)
            elif kind == "energyD1":
                out.append(np.sqrt(np.mean(np.diff(w, axis=1)**2, axis=1)))
            else:
                v = w / np.where(e == 0, 1, e)[:, None] if normalise else w
                v = v - v.mean(0)
                vec = np.linalg.eigh(v.T @ v)[1][:, -1]
                out.append(v @ vec)
    return np.column_stack(out)


# ---- stimulation ------------------------------------------------------------------------------

def stim_free(sess: dict, longest_only: bool = False) -> list[tuple[float, float]]:
    """Stretches (s) between stimulation epochs, from 100 ms after a stimulus to the next one."""
    s = sess["stim"] / FS
    gaps = [(a + POST_STIM_S, b) for a, b in zip(s[:-1], s[1:]) if b - a > EPOCH_GAP_S]
    if not gaps:      # one of the two epochs was not clustered: the longer side of the other one
        gaps = [max((0.0, s[0]), (s[-1] + POST_STIM_S, sess["clustered_end"]), key=lambda g: g[1] - g[0])]
    return [max(gaps, key=lambda g: g[1] - g[0])] if longest_only else gaps


def within(times_s: np.ndarray, stretches) -> np.ndarray:
    keep = np.zeros(times_s.size, bool)
    for a, b in stretches:
        keep |= (times_s >= a) & (times_s < b)
    return times_s[keep]


def spontaneous(sess: dict, longest_only: bool = False) -> dict:
    """(tetrode, cluster) -> spike times (s) between the stimulation epochs.

    Taken from all the cluster's spikes, not from the authors' `spktimes`, which in some folders
    covers another period of the recording than the rest of the session.
    """
    st = stim_free(sess, longest_only)
    return {u: within(np.sort(x) / FS, st) for u, x in units(sess)}


def collided(spikes: np.ndarray, stim: np.ndarray, before_ms: float) -> np.ndarray:
    """For each stimulus, whether a spike of the unit precedes it by at most before_ms."""
    d = (stim[:, None] - spikes[None, :]) / FS * 1000
    return ((d > 0) & (d <= before_ms)).any(1)


def latencies(spikes: np.ndarray, stim: np.ndarray, centre=None, half=LAT_HALF_MS):
    """Latency (ms) of the spike nearest `centre` within +/- half for each stimulus (NaN if none).

    Without a centre, it is the median of the spikes in the densest 1-ms bin from 1 to 15 ms.
    """
    rel = (spikes[None, :] - stim[:, None]) / FS * 1000
    if centre is None:
        pool = rel[(rel >= 1) & (rel <= 15)]
        if pool.size == 0:
            return np.full(stim.size, np.nan), np.nan
        starts = np.arange(1, 14.51, 0.25)
        a = starts[np.argmax([((pool >= s) & (pool < s + 1)).sum() for s in starts])]
        centre = float(np.median(pool[(pool >= a) & (pool < a + 1)]))
    dist = np.abs(rel - centre)
    i = dist.argmin(1)
    r = np.arange(stim.size)
    return np.where(dist[r, i] <= half, rel[r, i], np.nan), centre


def listed(lat: np.ndarray, authors: np.ndarray) -> np.ndarray:
    """Keep the latencies that are in the authors' own list (`latency<k>.mat`), to one sample."""
    a = authors[:, 0]
    return np.array([v if not np.isnan(v) and np.abs(a - v).min() < 0.025 else np.nan
                     for v in lat])


def three_sd(lat: np.ndarray, centre: float) -> np.ndarray:
    """Keep the latencies within 3 SD of the unit's mean, both from those within 0.5 ms of its
    main latency, so that a stray spike does not widen the window that is meant to exclude it."""
    core = lat[np.abs(lat - centre) < 0.5]
    return np.where(np.abs(lat - core.mean()) <= 3 * core.std(ddof=1), lat, np.nan)


def population_windows(proj: np.ndarray, proj_unit, trains: dict, width: float = 0.1,
                       n_tets: int = 3) -> int:
    """Spikes of the projection unit that share a window of at most `width` s with spikes of other
    units on at least n_tets tetrodes. Every window that starts at a spike is tried."""
    by_tet = {}
    for u, t in trains.items():
        if u != proj_unit:
            by_tet.setdefault(u[0], []).append(t)
    by_tet = [np.sort(np.concatenate(v)) for v in by_tet.values()]
    if len(by_tet) < n_tets or proj.size == 0:
        return 0
    every = np.sort(np.concatenate(by_tet))
    lo, hi = np.searchsorted(every, proj - width), np.searchsorted(every, proj, "right")
    who = np.repeat(np.arange(proj.size), hi - lo + 1)
    start = np.concatenate([np.r_[every[a:b], q] for a, b, q in zip(lo, hi, proj)])
    active = sum((np.searchsorted(t, start + width, "right") > np.searchsorted(t, start)).astype(int)
                 for t in by_tet)
    return int(np.unique(who[active >= n_tets]).size)


# ---- spike trains -----------------------------------------------------------------------------

def bursts(times_s: np.ndarray, max_isi_ms: float) -> list[np.ndarray]:
    """Runs of at least two spikes with every interval at most max_isi_ms."""
    if times_s.size < 2:
        return []
    cut = np.flatnonzero(np.diff(times_s) * 1000 > max_isi_ms) + 1
    return [b for b in np.split(times_s, cut) if b.size > 1]


def shuffle_isi(times_s: np.ndarray, stretches, rng) -> np.ndarray:
    """Reorder the interspike intervals at random, within each stretch."""
    out = []
    for a, b in stretches:
        x = times_s[(times_s >= a) & (times_s < b)]
        out.append(x if x.size < 3 else x[0] + np.r_[0, np.cumsum(rng.permutation(np.diff(x)))])
    return np.concatenate(out)


def conditional(proj: np.ndarray, other: np.ndarray) -> tuple[float, float]:
    """P(projection neuron within +/- 5 ms | other fired): (a) fraction of the other unit's spikes
    with at least one, (b) projection spikes in the windows per spike of the other unit."""
    if other.size == 0:
        return np.nan, np.nan
    n = (np.searchsorted(proj, other + WINDOW_S, "right")
         - np.searchsorted(proj, other - WINDOW_S, "left"))
    return float(np.mean(n > 0)), float(np.mean(n))


# ---- raw recording ----------------------------------------------------------------------------

def _inflate(session: str, name: str):
    """Decompress one member of the zip as it arrives, from a single range request."""
    info = open_zip(session).getinfo(name)
    url = BUCKET + zip_keys()[session]

    def get(a, b):
        req = urllib.request.Request(url, headers={"Range": f"bytes={a}-{b}"})
        return urllib.request.urlopen(req, timeout=120)

    local = get(info.header_offset, info.header_offset + 29).read()
    n_name, n_extra = struct.unpack("<HH", local[26:30])
    pos = info.header_offset + 30 + n_name + n_extra
    end = pos + info.compress_size
    if info.compress_type != 8:
        raise ValueError(f"{name} is not deflated")
    out, tries = zlib.decompressobj(-15), 0
    while pos < end:                      # reopened where it stopped if the connection drops
        try:
            with get(pos, end - 1) as r:
                while chunk := r.read(2**21):
                    pos += len(chunk)
                    yield out.decompress(chunk)
        except OSError:
            tries += 1
            if tries > 5:
                raise
    yield out.flush()


def raw_blocks(session: str):
    """Stream the raw recording: yields (first sample, samples x 16 channels, volts).

    The .daq layout was worked out here: a text header, then blocks that start with their size in
    bytes, their type and the size of their header. Blocks of type 1 hold 8-byte floats, 16 channels
    interleaved, in the order of the samples; the few others are event records and are skipped.
    """
    name = next(n for n in members(session) if re.search(r"/data[^/]*\.txt$", n))
    buf, first, started = bytearray(), 0, False
    for chunk in _inflate(session, name):
        buf += chunk
        if not started:
            if len(buf) < 65536:
                continue
            head = bytes(buf[:65536])
            last = head.rindex(b"UnitsRange")
            at = re.search(rb"\x01\x00\x00\x00\x30\x00\x00\x00", head[last:])
            del buf[:last + at.start() - 4]
            started = True
        p = 0
        while len(buf) - p >= 12:
            size, kind, hsize = struct.unpack_from("<iii", buf, p)
            if not 0 < hsize <= size < 2**24:
                if first:                 # what follows the last block is not data
                    return
                raise ValueError(f"unexpected block in {name}")
            if len(buf) - p < size:
                break
            if kind == 1:
                x = np.frombuffer(bytes(buf[p + hsize:p + size]), "<f8").reshape(-1, 16)
                yield first, x
                first += x.shape[0]
            p += size
        del buf[:p]


def raw_segments(session: str, windows, channels=None) -> tuple[list[np.ndarray], int]:
    """The raw samples of each (start, stop) window, in one pass, and the samples read."""
    channels = list(range(16)) if channels is None else list(channels)
    out = [np.full((b - a, len(channels)), np.nan) for a, b in windows]
    starts = np.array([a for a, _ in windows])
    stops = np.array([b for _, b in windows])
    n = 0
    for first, x in raw_blocks(session):
        n = first + x.shape[0]
        for i in np.flatnonzero((starts < n) & (stops > first)):
            a, b = max(starts[i], first), min(stops[i], n)
            out[i][a - starts[i]:b - starts[i]] = x[a - first:b - first][:, channels]
    return out, n


def onset(segment: np.ndarray, centre: int, level: float = 0.3, reach_ms: float = 1.5) -> float:
    """First sample of the stimulus artefact near `centre`, relative to it: where the median over
    channels first departs from its value before the stimulus by `level` of its largest excursion
    (a choice made here). The artefact is common to all channels, a spike is not."""
    r = int(reach_ms / 1000 * FS)
    y = np.median(segment - np.median(segment[:centre - r], axis=0), axis=1)[centre - r:centre + r]
    return float(np.flatnonzero(np.abs(y) > level * np.abs(y).max())[0] - r)
