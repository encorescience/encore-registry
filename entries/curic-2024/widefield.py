"""Loading and measures for ZENODO:19013351 (deconvolved wide-field calcium, Curic et al. 2024).

Dataset: zenodo:19013351/19013351 (the only published version). 54 recordings, one MATLAB file each,
inside data.zip. A file is a cell array `cc` of segments free of movement, each frames x 4666 pixels
at 50 Hz. The pixels are the left hemisphere of the paper's 128 x 128 grid.

Companion record of the same authors: ZENODO:12725850 (avalanche sizes and durations of the paper's
own, not deconvolved, signal for 53 recordings, and one sample recording).

The paper's Source Data file (Supplementary Data of the article, one spreadsheet of the plotted values)
is read from the copy in NLM's open-access bucket. It is a published result, used for comparison and for
two method details the paper does not state in words: the distance bins of the partial correlation
function (sheets Fig1c, Fig2b) and the common domain of the KS distance (sheets Fig2d, Fig3d).

Parameters come from the claims file (M1 to M10, which cite the paper and its code) unless a comment
says otherwise. "S7" and so on are sections of the paper's Supplementary Information.
"""
import functools
import io
import json
import struct
import threading
import time
import warnings
import xml.etree.ElementTree
import zipfile
import zlib
import hashlib
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

import aiohttp
import fsspec
import numba as nb
import numpy as np
import requests
import scipy.io
import scipy.linalg
import scipy.signal
import scipy.stats

RECORD = "19013351"
FILES = "https://zenodo.org/api/records/19013351/files/{}/content"
MD5 = {"data.zip": "471f913541df09e786bdd5118b8e21be", "groups.mat": "f6199c712d68486cbd5494e80d0401ff",
       "validpixels.mat": "94c99f093a973147800669f9c571e29c",
       "README.txt.txt": "207f2f97f193d4278c8948cd7464f4b9", "samplecode.m": "6d30ac7df22efd2152c849d45ea7c658"}
COMPANION = "https://zenodo.org/api/records/12725850/files/{}/content"
COMPANION_MD5 = {"avalancheStatistics_thresh=1.mat": "dfbf7e81d52b7aa357008cd51bcef0ac",
                 "SampleRecording_128x128_movementFramesRemoved.mat": "d2cceda1800e02348cac6a28b13ec608"}
FS = 50.0            # Hz, README and Methods
FOV = (107, 54)      # README, rows x columns, stored column by column (MATLAB)
RADIUS = 8           # pixels on the 128 grid, Results and M1
SOURCE_DATA = ("https://pmc-oa-opendata.s3.amazonaws.com/PMC11327335.1/41467_2024_51399_MOESM4_ESM.ods",
               "0e1eb0bd5faefdc371f4e6d3b6b49e04")


# ---------------------------------------------------------------- reading

def _get(url, start, end, tries=8):
    for k in range(tries):
        try:
            r = requests.get(url, headers={"Range": f"bytes={start}-{end - 1}"}, timeout=120)
            if r.status_code == 206 and len(r.content) == end - start:
                return r.content
            wait = float(r.headers.get("retry-after", 5)) if r.status_code == 429 else 3
        except requests.RequestException:
            wait = 3
        time.sleep(wait + k)
    raise IOError(f"could not read bytes {start}-{end} of {url}")


def read_range(url, start, end, pool, chunk=2**24):
    """Bytes start to end of a remote file, in parallel range requests, into memory."""
    edges = list(range(start, end, chunk)) + [end]
    return b"".join(pool.map(lambda ab: _get(url, *ab), zip(edges[:-1], edges[1:])))


def read_small(name, url=FILES, md5=MD5):
    return fetch(url.format(name.replace("=", "%3D")), md5[name])


def record():
    """The archive's own description of the record."""
    return json.loads(fetch(f"https://zenodo.org/api/records/{RECORD}"))


def zip_index(tries=6):
    """The zip's members (from its central directory, read in place)."""
    for k in range(tries):
        try:
            with fsspec.open(FILES.format("data.zip"), block_size=2**20) as f:
                return {int(i.filename.split("recid=")[1].split("/")[0]): i
                        for i in zipfile.ZipFile(f).infolist() if i.filename.endswith("deconved.mat")}
        except (OSError, aiohttp.ClientError):          # the archive answers 504 at times
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def read_member(info, pool):
    """One member of data.zip, checked against the CRC-32 the zip gives."""
    url = FILES.format("data.zip")
    raw = read_range(url, info.header_offset, info.header_offset + 30 + 600 + info.compress_size, pool)
    assert raw[:4] == b"PK\x03\x04"
    n, m = struct.unpack("<HH", raw[26:30])
    data = zlib.decompress(raw[30 + n + m:30 + n + m + info.compress_size], -15)
    assert zlib.crc32(data) == info.CRC, "CRC mismatch"
    return data


def groups():
    g = scipy.io.loadmat(io.BytesIO(read_small("groups.mat")))["group"][0, 0]
    names = [str(x[0]) for x in g["condName"].ravel()]
    return dict(condition=g["condition"].ravel().astype(int), outlier=g["outlier"].ravel().astype(int),
                sex=g["sex"].ravel().astype(int), mouse=g["mouse"].ravel().astype(int), names=names)


def pixel_positions():
    """(row, column) of each pixel, 0-based, in the 107 x 54 field of view (MATLAB linear index)."""
    v = scipy.io.loadmat(io.BytesIO(read_small("validpixels.mat")))["validPixels"].ravel().astype(int) - 1
    return np.stack([v % FOV[0], v // FOV[0]], 1)


def parse_recording(data):
    """Non-empty segments (frames x pixels, float32) and the number of cells."""
    cc = scipy.io.loadmat(io.BytesIO(data))["cc"].ravel()
    return [np.asarray(c, np.float32) for c in cc if c.shape[0] > 1 and c.ndim == 2 and c.shape[1] > 1], len(cc)


def companion_avalanches():
    """Per recording: condition code, sizes (normalised), durations in frames, pixels per hemisphere."""
    a = scipy.io.loadmat(io.BytesIO(read_small("avalancheStatistics_thresh=1.mat", COMPANION, COMPANION_MD5)))
    S, D, C, N = a["avalanches"].ravel()
    out = []
    for s, d, c in zip(S.ravel(), D.ravel(), C.ravel()):
        s = s.ravel().astype(float)
        if d.dtype == object:
            # One cell per stretch of activity, twice over: first in frames, as (single-root, merged, all),
            # then in seconds, one entry per avalanche in the order of the sizes.
            c1, c2 = np.split(d.ravel(), 2)
            d = np.concatenate([np.ravel(y) for x in c2 for y in x.ravel()]).astype(float) * FS
            frames = np.concatenate([np.ravel(x.ravel()[-1]) for x in c1])
            assert np.array_equal(np.round(d), frames)
        else:                   # ketamine 100 mg/kg: seconds only
            d = d.ravel().astype(float) * FS
        d = np.round(d)
        assert len(s) == len(d)
        out.append(dict(condition=int(c), S=s, T=d.astype(int), n_pixels=1 / s.min()))
    return out, [str(x[0]) for x in N.ravel()]


# ---------------------------------------------------------------- avalanches

@nb.njit(cache=True)
def _find(p, i):
    while p[i] != i:
        p[i] = p[p[i]]
        i = p[i]
    return i


@nb.njit(cache=True)
def _join(p, a, b):
    x, y = _find(p, a), _find(p, b)
    if x < y:
        p[y] = x
    elif y < x:
        p[x] = y


@nb.njit(cache=True)
def _touch(pr, pc, o, s1, e1, s2, e2, r2):
    for a in range(s1, e1):
        for b in range(s2, e2):
            if (pr[o[a]] - pr[o[b]]) ** 2 + (pc[o[a]] - pc[o[b]]) ** 2 <= r2:
                return True
    return False


@nb.njit(cache=True)
def _cluster(active, pr, pc, r):
    """Avalanches as connected components: active pixels at most r apart, in the same or in adjacent
    frames, belong together (Methods, Definition of avalanches; S10; code calculateAvalanches.m).
    Pixels of one frame are first grouped in square blocks whose diagonal is at most r, which are
    connected by construction; blocks join when any two of their active pixels are within r.
    Returns per active pixel its avalanche, pixel index and whether it is an initiating point (its
    same-frame cluster has no active pixel within r in the frame before; Methods, Spatial analysis),
    and per avalanche root its size, first and last frame."""
    T, N = active.shape
    side = int(np.floor(r / np.sqrt(2.0))) + 1
    r2 = r * r + 1e-9
    nr, nc = pr.max() // side + 1, pc.max() // side + 1
    block = (pr // side) * nc + pc // side
    order = np.argsort(block, kind="mergesort")
    reach = int(np.ceil(r / side)) + 1
    n = 0
    for t in range(T):
        for i in range(N):
            n += active[t, i]
    pix = np.zeros(n, np.int32)
    node = np.zeros(n, np.int64)
    parent = np.arange(n)
    frame = np.arange(n)
    has_parent = np.zeros(n, np.bool_)
    when = np.zeros(n, np.int64)
    # per frame and block: node id and the slice of `pix` that holds its active pixels
    nid = -np.ones((2, nr * nc), np.int64)
    beg = np.zeros((2, nr * nc), np.int64)
    end = np.zeros((2, nr * nc), np.int64)
    k, m = 0, 0
    for t in range(T):
        c, q = t % 2, (t + 1) % 2
        nid[c, :] = -1
        first_node = m
        for o in order:
            if active[t, o]:
                b = block[o]
                if nid[c, b] < 0:
                    nid[c, b] = m
                    beg[c, b] = k
                    when[m] = t
                    m += 1
                pix[k] = o
                node[k] = nid[c, b]
                k += 1
                end[c, b] = k
        if m == first_node:
            continue
        for br in range(nr):
            for bc in range(nc):
                b = br * nc + bc
                if nid[c, b] < 0:
                    continue
                for dr in range(-reach, reach + 1):
                    for dc in range(-reach, reach + 1):
                        if not (0 <= br + dr < nr and 0 <= bc + dc < nc):
                            continue
                        e = (br + dr) * nc + bc + dc
                        if e < b and nid[c, e] >= 0 and _find(frame, nid[c, b]) != _find(frame, nid[c, e]):
                            if _touch(pr, pc, pix, beg[c, b], end[c, b], beg[c, e], end[c, e], r2):
                                _join(frame, nid[c, b], nid[c, e])
                                _join(parent, nid[c, b], nid[c, e])
                        if t > 0 and nid[q, e] >= 0:
                            if has_parent[nid[c, b]] and _find(parent, nid[c, b]) == _find(parent, nid[q, e]):
                                continue
                            if _touch(pr, pc, pix, beg[c, b], end[c, b], beg[q, e], end[q, e], r2):
                                has_parent[nid[c, b]] = True
                                _join(parent, nid[c, b], nid[q, e])
    for a in range(m):
        if has_parent[a]:
            has_parent[_find(frame, a)] = True
    root = np.zeros(n, np.int64)
    init = np.zeros(n, np.bool_)
    size = np.zeros(m, np.int64)
    first = np.full(m, T)
    last = np.zeros(m, np.int64)
    for a in range(n):
        x = _find(parent, node[a])
        root[a] = x
        init[a] = not has_parent[_find(frame, node[a])]
        size[x] += 1
        first[x] = min(first[x], when[node[a]])
        last[x] = max(last[x], when[node[a]])
    return root, size, first, last, pix, init


def avalanches(segments, pos, r=RADIUS, maps=False):
    """Avalanches of a list of boolean segments. Sizes S are active pixels over the hemisphere's pixels,
    durations T are in frames (last minus first plus one, S10). `segments` holds, per segment, the number
    of avalanches, the largest one's share of active pixels, the longest one's share of the frames, and
    the frames. Adjacent pixels (S7) are r = 1 (four neighbours) or r = 1.5 (eight)."""
    n_pixels = len(pos)
    pr, pc = pos[:, 0].astype(np.int64), pos[:, 1].astype(np.int64)
    S, T, ip, isz, span = [], [], [], [], []
    for a in segments:
        if not a.any():
            continue
        root, size, first, last, pix, init = _cluster(a, pr, pc, float(r))
        u = np.flatnonzero(size)
        S.append(size[u])
        T.append(last[u] - first[u] + 1)
        ip.append(pix[init])
        isz.append(size[root[init]])
        span.append((len(u), size[u].max() / a.sum(), T[-1].max() / len(a), len(a)))
    cat = lambda x, d: np.concatenate(x) if x else np.zeros(0, d)
    out = dict(S=cat(S, int) / n_pixels, T=cat(T, int), segments=np.array(span))
    if maps:
        out.update(init_pixel=cat(ip, np.int32).astype(np.int16), init_size=(cat(isz, int) / n_pixels).astype(np.float32))
    return out


def binarize(segments):
    """The binary signals, as readings of what "active" means on a deconvolved trace.
    transient: the trace rises, the depositors' own rule for spikes (samplecode.m, diff > 0)
    spike1sd:  the rise exceeds the pixel's mean rise by 1 SD (claim figs12d, reading b)
    trace1sd:  the trace exceeds the pixel's mean by 1 SD (M1 applied to the trace as it stands)
    Frames where a pixel is NaN are never active."""
    x = np.concatenate(segments)
    hi = np.nanmean(x, 0, dtype=np.float64) + np.nanstd(x, 0, dtype=np.float64)
    dif = [np.diff(s, axis=0, prepend=s[:1]) for s in segments]
    d = np.concatenate(dif)
    dhi = np.nanmean(d, 0, dtype=np.float64) + np.nanstd(d, 0, dtype=np.float64)
    return dict(transient=[q > 0 for q in dif], spike1sd=[q > dhi for q in dif], trace1sd=[s > hi for s in segments])


def upward(segments):
    """Point process: only the frame of the upward crossing (S7)."""
    return [a & ~np.vstack([np.zeros((1, a.shape[1]), bool), a[:-1]]) for a in segments]


# ---------------------------------------------------------------- correlation functions

TOP2 = 40**2 + 1      # pairs up to 40 pixels apart


@nb.njit(cache=True)
def _by_distance(P, rows, cols, top2):
    """Sum of P and number of pairs for every exact squared distance, so that any bins can be made later."""
    s, c = np.zeros(top2), np.zeros(top2)
    for i in range(P.shape[0]):
        for j in range(i):
            k = (rows[i] - rows[j]) ** 2 + (cols[i] - cols[j]) ** 2
            if k < top2:
                s[k] += P[i, j]
                c[k] += 1
    return s, c


def pcf_by_distance(C, pos, ridge=0.01):
    """Partial correlation function under three estimators, as sums and pair counts per squared distance.
    inverse: the inverse of the sample correlation matrix (M7 a, or the pseudo-inverse, M7 b).
    ridge: the same after adding 0.01 to the diagonal, one common way to regularise; the paper gives none.
    half: the inverse with every second pixel in each direction, which is a 64 x 64 grid; the four possible
    grids are taken together. Distances stay in pixels of the 128 x 128 grid."""
    rows, cols = pos[:, 0].astype(np.int64), pos[:, 1].astype(np.int64)
    P, how = partial_correlation(C)
    out = {"inverse": _by_distance(P, rows, cols, TOP2)}
    out["ridge"] = _by_distance(partial_correlation(C + ridge * np.eye(len(C)))[0], rows, cols, TOP2)
    s, c = np.zeros(TOP2), np.zeros(TOP2)
    for a in (0, 1):
        for b in (0, 1):
            k = np.flatnonzero((rows % 2 == a) & (cols % 2 == b))
            q = _by_distance(partial_correlation(C[np.ix_(k, k)])[0], rows[k], cols[k], TOP2)
            s, c = s + q[0], c + q[1]
    out["half"] = (s, c)
    return out, how


def mean_trace_spectrum(segments, n=500):
    """Power spectrum of the mean over pixels, 10 s windows with half overlap inside the segments."""
    P, w = 0, 0
    for s in segments:
        if len(s) < n:
            continue
        f, p = scipy.signal.welch(np.nanmean(s, 1), FS, nperseg=n, detrend="linear")
        P, w = P + p * len(s), w + len(s)
    return f, P / w


def distance_bins(pos, width, top):
    """Bin index of every pixel pair by distance (pixels)."""
    d = np.sqrt(((pos[:, None, :] - pos[None]) ** 2).sum(-1, dtype=np.float32))
    b = np.floor(d / width).astype(np.int32)
    b[(d == 0) | (d >= top)] = -1
    return b


@nb.njit(cache=True)
def _bin_mean(M, b, n):
    s, c, w = np.zeros(n), np.zeros(n), 0
    for i in range(M.shape[0]):
        for j in range(i):
            k = b[i, j]
            if k >= 0:
                s[k] += M[i, j]
                c[k] += 1
    return s / c


def zero_crossing(r, c):
    """First zero crossing of c(r), by linear interpolation."""
    k = np.flatnonzero((c[:-1] > 0) & (c[1:] <= 0))
    if not len(k):
        return np.nan
    k = k[0]
    return r[k] + (r[k + 1] - r[k]) * c[k] / (c[k] - c[k + 1])


def partial_correlation(C):
    """Partial correlations from a correlation matrix. (a) its inverse; (b) its pseudo-inverse."""
    out = {}
    L, info = scipy.linalg.lapack.dpotrf(C, lower=1)
    if info == 0:
        P = scipy.linalg.lapack.dpotri(L, lower=1)[0]
        out["inverse"] = np.tril(P) + np.tril(P, -1).T
    else:
        w, v = np.linalg.eigh(C)
        keep = w > w.max() * len(w) * np.finfo(w.dtype).eps
        out["pinv"] = (v[:, keep] / w[keep]) @ v[:, keep].T
    k, P = next(iter(out.items()))
    s = np.sqrt(np.diag(P))
    P = -P / s[:, None] / s[None]
    return P, k


def box_scaling(cov, pos, lengths, bins):
    """First zero crossing of the connected correlation function against window length (S9; Martin et al.
    2021): correlation of the fluctuations about the window's instantaneous mean. All windows on a grid
    of half a window's step that lie in the field of view and hold at least 90% cortical pixels (S9 says
    about 10% are masked); the crossing is taken on the mean over windows. Standard choices, stated."""
    out = []
    for L in lengths:
        step = max(L // 2, 1)
        curves = []
        rows = np.unique(np.r_[np.arange(0, FOV[0] - L + 1, step), FOV[0] - L])
        cols = np.unique(np.r_[np.arange(0, FOV[1] - L + 1, step), FOV[1] - L])
        for r0 in rows:
            for c0 in cols:
                k = np.flatnonzero((pos[:, 0] >= r0) & (pos[:, 0] < r0 + L) & (pos[:, 1] >= c0) & (pos[:, 1] < c0 + L))
                if len(k) < 0.9 * L * L:
                    continue
                c = cov[np.ix_(k, k)].astype(np.float64)
                c = c - c.mean(0) - c.mean(1)[:, None] + c.mean()
                curves.append(_bin_mean(c, bins[np.ix_(k, k)], int(np.ceil(L * 1.5)) + 1) / np.mean(np.diag(c)))
        if curves:
            m = np.nanmean(curves, 0)
            r = np.arange(len(m)) + 0.5
            ok = np.isfinite(m)
            out.append((L, zero_crossing(np.r_[0, r[ok]], np.r_[1, m[ok]]), len(curves)))
        else:
            out.append((L, np.nan, 0))
    return np.array(out)


# ---------------------------------------------------------------- phase space, E/I

EDGES = np.arange(-25, 26) / 10      # generatePhaseSpaceRep.m


def phase_space(segments, mean, sd):
    """Density of the analytic signal of the longest segment (generatePhaseSpaceRep.m)."""
    s = (max(segments, key=len) - mean) / np.where(sd > 0, sd, np.nan)
    s = s[:, np.isfinite(s).all(0)]
    H = np.zeros((50, 50))
    for k in range(0, s.shape[1], 500):
        z = scipy.signal.hilbert(s[:, k:k + 500], axis=0)
        H += np.histogram2d(z.real.ravel(), z.imag.ravel(), [EDGES, EDGES])[0]
    return H / H.sum() / 0.01


def phase_space_filtered(segments, block=600):
    """The same on the trace filtered to 0.1 to 15 Hz, as the paper's signal is (Methods, Image analysis).
    Deconvolution leaves a trace that is never negative and rests at zero; the filter centres it again."""
    sos = scipy.signal.butter(2, (0.1, 15.0), "bandpass", fs=FS, output="sos")
    H = np.zeros((50, 50))
    for k in range(0, segments[0].shape[1], block):
        f = []
        for s in segments:
            s = s[:, k:k + block]
            gone = np.isnan(s).any(0)
            y = scipy.signal.sosfiltfilt(sos, np.where(gone, 0, s), axis=0).astype(np.float32)
            y[:, gone] = np.nan
            f.append(y)
        x = np.concatenate(f)
        h = phase_space(f, np.nanmean(x, 0), np.nanstd(x, 0))
        H += np.nan_to_num(h) * np.isfinite(max(f, key=len)).all(0).sum()
    return H / H.sum() / 0.01


def fei(segments, band, block=600):
    """fei_block over blocks of pixels, to keep memory low."""
    n = segments[0].shape[1]
    return np.concatenate([fei_block([s[:, k:k + block] for s in segments], band) for k in range(0, n, block)])


def fei_block(segments, band, window=5.0, overlap=0.8):
    """Functional E/I (Bruining et al. 2020; rhardstone/fEI calculateFEI.m at a0a712b): 1 minus the
    correlation, over windows, of the mean amplitude and the detrended normalised fluctuation of the
    cumulative amplitude. 5 s windows with 80% overlap are that paper's settings. Windows stay inside a
    segment; the profile's offset and slope fall out with the detrending."""
    sos = scipy.signal.butter(2, band, "bandpass", fs=FS, output="sos")
    w = int(window * FS)
    step = int(np.floor(w * (1 - overlap) + 1e-9))
    t = np.arange(w) - (w - 1) / 2
    A, F = [], []
    for s in segments:
        s = s.copy()
        gone = np.isnan(s).any(0)       # a pixel that is NaN in a segment has no window there
        s[:, gone] = 0
        env = np.abs(scipy.signal.hilbert(scipy.signal.sosfiltfilt(sos, s, axis=0), axis=0)).astype(np.float32)
        prof = np.cumsum(env - env.mean(0), 0, dtype=np.float64)
        for k in range(0, len(s) - w + 1, step):
            a = env[k:k + w].mean(0)
            p = prof[k:k + w] / np.where(gone, 1, a)
            p = p - p.mean(0)
            p = p - t[:, None] * ((t @ p) / (t @ t))
            q = p.std(0)
            a[gone] = q[gone] = np.nan
            A.append(a)
            F.append(q)
    A, F = np.array(A), np.array(F)
    A, F = A - np.nanmean(A, 0), F - np.nanmean(F, 0)
    d = np.sqrt(np.nansum(A**2, 0) * np.nansum(F**2, 0))
    return 1 - np.nansum(A * F, 0) / np.where(d > 0, d, np.nan)


# ---------------------------------------------------------------- one recording

BANDS = {"8-13 Hz": (8.0, 13.0), "0.1-15 Hz": (0.1, 15.0)}   # Bruining et al.'s alpha band; the paper's filter
BOXES = (5, 8, 10, 13, 15, 20, 25, 30, 35, 40, 45, 50, 54)    # 10 to 100 pixels on the 256 grid, and the full width
SHUFFLE_SEEDS = tuple(1000 * k for k in range(5))


def seed(claim, plus=0):
    return zlib.crc32(f"curic-2024/{claim}".encode()) + plus


def process(rec, data, pos, qw=False, iso2=False):
    """Everything the notebook needs from one deconvolved recording."""
    seg, n_cells = parse_recording(data)
    del data
    return measure(rec, seg, n_cells, pos, qw, iso2)


def measure(rec, seg, n_cells, pos, qw=False, iso2=False, signals=("transient", "spike1sd", "trace1sd"), shuffles=True):
    """All measures of one recording's segments. qw and iso2 say which extra variants to run, shuffles whether QW is shuffled."""
    t0 = time.time()
    warnings.filterwarnings("ignore", message="Mean of empty slice|Degrees of freedom|All-NaN")
    out = dict(rec=rec, cells=n_cells, lengths=[len(s) for s in seg], minmax=(float(min(np.nanmin(s) for s in seg)),
               float(max(np.nanmax(s) for s in seg))), nan_pixels=[int(np.isnan(s).any(0).sum()) for s in seg],
               nan_from_second=[int((np.isnan(s[1:]).all(0) & np.isfinite(s[0])).sum()) for s in seg],
               nan_share=float(sum(np.isnan(s).sum() for s in seg) / sum(s.size for s in seg)))
    x = np.concatenate(seg)
    mean, sd = np.nanmean(x, 0, dtype=np.float64).astype(np.float32), np.nanstd(x, 0, dtype=np.float64).astype(np.float32)
    out["global"] = np.nanmean((x[:3000] - mean) / np.where(sd > 0, sd, np.nan), 1)
    out["mean"], out["sd"] = mean, sd
    out["data_share"] = np.where(sd > 0, np.isfinite(x).mean(0), 0).astype(np.float32)    # 0: the pixel never varies
    out["spectrum"] = mean_trace_spectrum(seg)
    out["mean_trace"] = [np.nanmean(q, 1) for q in seg]
    out["fingerprint"] = np.round(x[:200, ::500], 5)      # to look for recordings deposited twice

    # avalanches
    del x
    B = {k: v for k, v in binarize(seg).items() if k in signals}
    out["active_share"] = {k: float(sum(a.sum() for a in v) / sum(a.size for a in v)) for k, v in B.items()}
    av = {k: avalanches(v, pos, maps=True) for k, v in B.items()}
    for k in [k for k in ("transient", "trace1sd") if k in signals]:
        av[k + "|point"] = avalanches(upward(B[k]), pos)
        av[k + "|r4"] = avalanches(B[k], pos, r=4)     # 8 pixels of the 256 x 256 grid
        if iso2:
            av[k + "|r14"] = avalanches(B[k], pos, r=14)
        if qw:
            for name, r in (("nn4", 1), ("nn8", 1.5)):
                av[f"{k}|{name}"] = avalanches(B[k], pos, r=r)
                av[f"{k}|{name}|point"] = avalanches(upward(B[k]), pos, r=r)
            if not shuffles:
                continue
            for s in SHUFFLE_SEEDS if k == signals[0] else SHUFFLE_SEEDS[:1]:
                rng = np.random.default_rng((seed("fig1d-space-shuffle", s), rec))
                q = rng.permutation(len(pos))
                av[f"{k}|space|{s}"] = avalanches([a[:, q] for a in B[k]], pos)
                rng = np.random.default_rng((seed("temporal-shuffle-system-sized", s), rec))
                a = np.concatenate(B[k])
                lag = rng.integers(0, len(a), len(pos))
                a = np.stack([np.roll(a[:, i], lag[i]) for i in range(len(pos))], 1)
                av[f"{k}|time|{s}"] = avalanches(np.split(a, np.cumsum(out["lengths"])[:-1]), pos)
            rng = np.random.default_rng((seed("fig1d-space-shuffle", 1), rec))
            av[f"{k}|space-each-frame"] = avalanches([rng.permuted(a, axis=1) for a in B[k]], pos)
    out["avalanches"] = av
    out["t_avalanches"] = time.time() - t0
    del B
    x = np.concatenate(seg)

    out["phase"] = phase_space(seg, mean, sd)
    out["phase_band"] = phase_space_filtered(seg)
    out["fei"] = {k: fei(seg, b).astype(np.float32) for k, b in BANDS.items()}
    out["t_fei"] = time.time() - t0

    # correlations; NaN frames take the pixel's mean
    x -= mean
    np.nan_to_num(x, copy=False)
    del seg
    cov = np.zeros((len(pos), len(pos)))
    for k in range(0, len(x), 4000):
        y = x[k:k + 4000].astype(np.float64)
        cov += y.T @ y
    cov /= len(x)
    del x
    alive = np.isfinite(sd) & (sd > 0)          # pixels that never vary have no correlation
    out["dead_pixels"] = int((~alive).sum())
    cov, pos = cov[np.ix_(alive, alive)], pos[alive]
    s = np.sqrt(np.diag(cov))
    out["box"] = box_scaling(cov, pos, BOXES, distance_bins(pos, 1.0, 1e9))
    C = cov / s[:, None] / s[None]
    out["pcf"], out["pcf_how"] = pcf_by_distance(C, pos)
    out["seconds"] = time.time() - t0
    return out


def stream(recs, handle, workers=3, readers=2, connections=20):
    """Read recordings in parallel into memory and hand each to `handle(rec, data)` in a worker process.
    At most readers + workers recordings are in memory at once."""
    index = zip_index()
    room = threading.Semaphore(readers + workers - 1)
    results = {}
    with ProcessPoolExecutor(workers) as procs, ThreadPoolExecutor(readers) as outer, \
            ThreadPoolExecutor(readers * connections) as inner:
        def job(rec):
            room.acquire()
            try:
                f = procs.submit(handle, rec, read_member(index[rec], inner))
            except BaseException:
                room.release()
                raise
            f.add_done_callback(lambda _: room.release())
            return f
        for rec, f in zip(recs, [outer.submit(job, r) for r in recs]):
            results[rec] = f.result().result()
    return results


def sample_recording(pool):
    """The companion record's sample recording: the paper's own signal (dF/F, 0.1 to 15 Hz, 128 x 128;
    movement frames set to zero), as a rows x columns x frames array."""
    name = "SampleRecording_128x128_movementFramesRemoved.mat"
    b = read_range(COMPANION.format(name), 0, 850638824, pool, chunk=2**24)
    assert hashlib.md5(b).hexdigest() == COMPANION_MD5[name], "MD5 differs"
    x = scipy.io.loadmat(io.BytesIO(b))["ImgF2"]
    del b
    return x


def segments_of(x, hemisphere_pixels):
    """The sample recording's movement-free segments (non-zero frames) over the given (row, column) pixels."""
    zero = np.abs(x).sum((0, 1)) == 0
    d = np.diff(np.r_[0, ~zero, 0].astype(int))
    y = x[hemisphere_pixels[:, 0], hemisphere_pixels[:, 1]].T
    return [y[a:b].copy() for a, b in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)) if b - a > 1]


# ---------------------------------------------------------------- the Allen atlas (Spatial analysis)

CODE = "https://raw.githubusercontent.com/davorcuricGit/anestheticsAnalysis/127ec911f14348eef7351c390b6c3f62815a33da/"
CCF = ("https://download.alleninstitute.org/informatics-archive/current-release/mouse_ccf/annotation/ccf_2017/"
       "annotation_25.nrrd", "5012b7fa0c0fd23dc455462e9b6298f4")
ONTOLOGY = "http://api.brain-map.org/api/v2/structure_graph_download/1.json"
CORNER = (13, 5)     # where the 107 x 54 field of view sits in the code's 128 x 128 mask (checked in the notebook)


def fetch(url, md5=None, tries=6):
    """A whole small file; an HTTP error or a changed file is an error."""
    for k in range(tries):
        try:
            r = requests.get(url, timeout=300)
            if r.status_code not in (429, 500, 502, 503, 504) or k == tries - 1:
                break
        except requests.RequestException:
            if k == tries - 1:
                raise
        time.sleep(5 * (k + 1))
    r.raise_for_status()
    assert md5 is None or hashlib.md5(r.content).hexdigest() == md5, f"{url} has changed"
    return r.content


@functools.cache
def source_data():
    """The article's Source Data spreadsheet: sheet name -> rows of values (numbers, text or None)."""
    N = {"t": "urn:oasis:names:tc:opendocument:xmlns:table:1.0", "o": "urn:oasis:names:tc:opendocument:xmlns:office:1.0"}
    t, o = "{%s}" % N["t"], "{%s}" % N["o"]
    root = xml.etree.ElementTree.fromstring(zipfile.ZipFile(io.BytesIO(fetch(*SOURCE_DATA))).read("content.xml"))
    out = {}
    for table in root.iter(t + "table"):
        rows = []
        for row in table.iter(t + "table-row"):
            cells = []
            for c in row:
                if c.tag not in (t + "table-cell", t + "covered-table-cell"):
                    continue
                v = c.get(o + "value")
                v = float(v) if v is not None else ("".join(c.itertext()).strip() or None)
                k = int(c.get(t + "number-columns-repeated", 1))
                cells += [v] * (k if v is not None or k < 200 else 0)
            rows.append(cells)
        out[table.get(t + "name")] = rows
    return out


def source_column(sheet, column):
    """The numbers of one column of a sheet (its headers are text)."""
    return np.array([r[column] for r in source_data()[sheet] if len(r) > column and isinstance(r[column], float)])


@functools.cache
def code_mask():
    return scipy.io.loadmat(io.BytesIO(fetch(CODE + "mask.mat", "bad8c5fc4265612349f8a200ef8e5e27")))["mask"] > 0


def dorsal_cortex():
    """Isocortex areas seen from above in the Allen CCF 2017 annotation at 25 um: AP x ML labels, and names."""
    import nrrd
    f = io.BytesIO(fetch(*CCF))
    A = nrrd.read_data(nrrd.read_header(f), f)
    parents = {}

    def walk(node, path):
        path = path + [node["acronym"]]
        parents[node["id"]] = (node["name"], path)
        for c in node["children"]:
            walk(c, path)
    walk(json.loads(fetch(ONTOLOGY))["msg"][0], [])
    cortex = np.isin(A, [i for i, v in parents.items() if "Isocortex" in v[1]])
    depth, first = cortex.argmax(1), (A > 0).argmax(1)
    top = np.take_along_axis(A, depth[:, None], 1)[:, 0]
    seen = cortex.any(1) & (depth - first <= 3)
    area = {i: (parents[i][1][-2] if "layer" in parents[i][0].lower() else parents[i][1][-1]) for i in np.unique(top[seen])}
    names = sorted(set(area.values()))
    lab = np.zeros(top.shape, int)
    for i, a in area.items():
        lab[(top == i) & seen] = names.index(a) + 1
    return lab, names


def place_atlas(lab, x):
    """Atlas labels on the 128 x 128 grid. x: mm per pixel along rows and columns, row of the front edge of
    the volume, column of the midline."""
    r, c = np.mgrid[:128, :128]
    ap = np.round((r - x[2]) * x[0] / 0.025).astype(int)
    ml = np.round((c - x[3]) * x[1] / 0.025 + lab.shape[1] / 2 - 0.5).astype(int)
    ok = (ap >= 0) & (ap < lab.shape[0]) & (ml >= 0) & (ml < lab.shape[1])
    out = np.zeros((128, 128), int)
    out[ok] = lab[ap[ok], ml[ok]]
    return out


def register(lab, mask):
    """The deposit says the data are aligned to the atlas but not where the atlas lies on the grid. (1) scale
    along both axes, position and midline that maximise the overlap (intersection over union) of the
    cortex's outline with the code's mask; (2) the camera's nominal scale (26.2 px/mm at 256 x 256) with
    the midline of the mask and only the position fitted."""
    import scipy.optimize
    iou = lambda x: (lambda L: -(L & mask).sum() / (L | mask).sum())(place_atlas(lab, x) > 0)
    fits = []
    for s in (0.076, 0.085):
        for r0 in (-12.0, -8.0, -4.0, 0.0, 4.0):
            x = np.array([s, s, r0, 63.0])
            fits.append(scipy.optimize.minimize(iou, x, method="Nelder-Mead", options=dict(
                initial_simplex=np.vstack([x, x + np.diag([0.005, 0.005, 3, 2])]))))
    b = min(fits, key=lambda f: f.fun)
    s = 2 / 26.2
    r0 = min(np.arange(-20, 20.5, 0.5), key=lambda q: iou((s, s, q, 63.0)))
    return {"fitted": (b.x, -b.fun), "nominal scale": (np.array([s, s, r0, 63.0]), -iou((s, s, r0, 63.0)))}


def regions(m, labels, names, pos, limit=100):
    """Selected areas of a map (Methods, Spatial analysis; M9): the 10% highest pixels; their connected
    clusters under `limit` pixels dropped; atlas areas under `limit` pixels dropped (counted over two
    hemispheres, as the Methods' example is, so twice the pixels here); areas of which the clusters
    cover less than 10% dropped, except MOs, which stays when a cluster touches it."""
    import scipy.ndimage
    img = np.zeros(FOV, bool)
    top = pos[np.argsort(-m, kind="stable")[:int(round(0.1 * len(m)))]]
    img[top[:, 0], top[:, 1]] = True
    c, n = scipy.ndimage.label(img, np.ones((3, 3)))
    sizes = np.bincount(c.ravel(), minlength=n + 1)
    keep = np.isin(c, [i for i in range(1, n + 1) if sizes[i] >= limit])[pos[:, 0], pos[:, 1]]
    out = {}
    for i, a in enumerate(names, 1):
        k = labels == i
        if 2 * k.sum() < limit:
            continue
        share = keep[k].mean()
        if share >= 0.1 or (a == "MOs" and share > 0):
            out[a] = round(float(share), 2)
    return out


def initiation_map(records, smins, weights="points", data_share=None):
    """Mean over recordings of the initiating counts per pixel for avalanches above each one's Smin (M9),
    weighted by (a) the number of initiating points (Methods) or (b) the number of avalanches (Figure 4).
    data_share (recordings x pixels): share of frames in which a pixel has data. Counts are then divided by
    it and a pixel is averaged over the recordings that have data for it, so that missing data are not
    taken for an absence of initiations. A pixel with data in no recording is NaN."""
    M, W = [], []
    for a, s in zip(records, smins):
        k = a["init_size"] > s
        M.append(np.bincount(a["init_pixel"][k], minlength=4666))
        W.append(k.sum() if weights == "points" else (a["S"] > s).sum())
    M, W = np.array(M, float), np.array(W, float)[:, None]
    if data_share is None:
        return (M * W).sum(0) / W.sum()
    V = np.asarray(data_share, float)
    here = V > 0
    return np.where(here, M / np.where(here, V, 1) * W, 0).sum(0) / np.where(here.any(0), (here * W).sum(0), np.nan)


def heart_rate(traces, window=10.0):
    """Heart rate (beats per minute) from the mean trace over pixels, per 10 s window with half overlap.
    The paper filters the mean raw fluorescence at 4 to 15 Hz and detects peaks (S4). In the deconvolved
    traces slower activity dominates that band, so (a) that method is applied as described, and (b) the
    trace is differenced twice, which weights fast changes up, and the highest peak of each window's
    spectrum between 4 and 15 Hz is taken. The window and the differencing are choices of this attempt.
    Returns the recording's rate by (a), 60 over the mean interval, and the windows' rates by (b)."""
    sos = scipy.signal.butter(4, (4, 15), "bandpass", fs=FS, output="sos")
    beats, rates, n = [], [], int(window * FS)
    for s in traces:
        y = scipy.signal.sosfiltfilt(sos, s - s.mean())
        beats.append(np.diff(scipy.signal.find_peaks(y)[0]) / FS)
        f, _, S = scipy.signal.spectrogram(np.diff(s, n=2), FS, nperseg=n, noverlap=n // 2, nfft=4 * n, detrend="linear")
        k = (f >= 4) & (f <= 15)
        rates.append(f[k][S[k].argmax(0)] * 60)
    return 60 / np.concatenate(beats).mean(), np.concatenate(rates)


def heart_rate_wavelet(traces, difference=False, voices=10):
    """Heart rate (beats per minute) by a continuous wavelet transform, the check S4 names (M10). S4 gives no
    settings, so those of MATLAB's cwt are used: the analytic Morse wavelet with symmetry 3 and time-bandwidth
    product 60, the same peak gain at every scale, 10 voices per octave. The mean trace is filtered at 4 to
    15 Hz as for peak detection, and the rate at a frame is the frequency of the largest coefficient between
    4 and 15 Hz. difference: the trace is differenced twice first, as in heart_rate (b).
    Returns the mean and the median over frames."""
    gamma, beta = 3.0, 20.0                                 # time-bandwidth product = gamma * beta
    peak = (beta / gamma) ** (1 / gamma)                    # where the wavelet's spectrum w**beta * exp(-w**gamma) is largest
    freqs = 4 * 2 ** np.arange(0, np.log2(15 / 4) + 1e-9, 1 / voices)
    sos = scipy.signal.butter(4, (4, 15), "bandpass", fs=FS, output="sos")
    rates = []
    for s in traces:
        y = np.diff(s, n=2) if difference else s
        y = scipy.signal.sosfiltfilt(sos, y - y.mean())
        m = len(y)
        z = np.r_[y[::-1], y, y[::-1]]                      # reflected at the ends, as cwt does
        F, w = np.fft.fft(z), 2 * np.pi * np.fft.fftfreq(len(z))
        best, at = np.zeros(m), np.zeros(m)
        for f in freqs:
            u = np.maximum(w, 0) / (2 * np.pi * f / FS)
            gain = np.where(u > 0, 2 * np.exp(beta * np.log(np.where(u > 0, u, 1)) - peak ** gamma * (u ** gamma - 1)), 0)
            a = np.abs(np.fft.ifft(F * gain))[m:2 * m]
            at, best = np.where(a > best, f, at), np.maximum(a, best)
        rates.append(at * 60)
    rates = np.concatenate(rates)
    return float(rates.mean()), float(np.median(rates))
