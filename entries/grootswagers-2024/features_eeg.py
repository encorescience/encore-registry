"""Loading and measures for OpenNeuro ds004357 (Grootswagers et al. 2024, features EEG).

Everything is streamed from snapshot 1.0.1 of the dataset into memory. Where a parameter comes from:

- Filters, resampling, epochs: Methods, "EEG recording and preprocessing" (0.1 Hz high pass and 100 Hz low
  pass, EEGLAB default Hamming windowed sinc FIR, zero phase; epochs -100 to 600 ms; 250 Hz), in the order of
  run_preprocessing.m (github.com/Tijl/features-eeg at dfc05dc). The filter lengths are EEGLAB's defaults
  (pop_eegfiltnew: transition band 0.1 Hz for the high pass and 25 Hz for the low pass, order 3.3/(df/fs);
  pop_resample: Kaiser window, beta 5, cutoff 0.9 and transition 0.2 of the new Nyquist frequency). They are
  checked against the authors' own epochs in derivatives/cosmomvpa.
- LDA: CoSMoMVPA's cosmo_classify_lda, the classifier of run_decoding.m, with its default regularisation 0.01
  (the within-class covariance plus 0.01 times its mean variance on the diagonal).
- Folds: leave one sequence out (Methods, "Stimulus feature decoding"); two folds for the variant of the time
  generalisation (run_decoding_timegen.m) and for pairwise decoding (run_make_rdm.m).
- Bayes factors: ttestBF of the R package BayesFactor as called by stats_decoding.m, stats_timegen.m and
  stats_decoding_interactions.m: Cauchy prior of scale sqrt(2)/2 and the complement of a null interval.
- Onset, peak and jackknife: Methods, "Statistical inference", and stats_decoding.m.
- Reference: the online one, as recorded. The Methods and run_preprocessing.m name no other, and the authors'
  published results (results/ in the paper's repository) have 127 channels for every participant (`published`).
- Searchlight: a channel and its 4 nearest neighbours (Methods; Figure 2A legend). The code's version, a count of 4
  with the channel itself on FieldTrip's layout, is a variant (`layout_neighbours`).
"""
import os

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")   # numba threads run the loops, each with single-threaded BLAS

import concurrent.futures as cf
import ctypes
import io
import itertools
import json
import re
import time

import fsspec
import h5py
import numba as nb
import numpy as np
import pandas as pd
import requests
import scipy.fft
import scipy.linalg.cython_blas  # noqa: F401
import scipy.linalg.cython_lapack  # noqa: F401
from numba.extending import get_cython_function_address
from threadpoolctl import threadpool_limits

threadpool_limits(1, user_api="blas")     # also when scipy was imported before this module

DATASET, VERSION = "ds004357", "1.0.1"
GRAPHQL = "https://openneuro.org/crn/graphql"
SUBJECTS = list(range(1, 17))
FEATURES = ["ori", "sf", "color", "contrast"]
NAMES = {"ori": "orientation", "sf": "spatial frequency", "color": "colour", "contrast": "contrast"}
RATES = {"6.67 Hz": 0.15, "20 Hz": 0.05}
FS_RAW, FS = 1000, 250
PRE, POST = 25, 150                              # samples before and after onset at 250 Hz
TIMES = np.arange(-PRE, POST) * 4                # -100 to 596 ms
LAMBDA = 0.01
_session = requests.Session()
_session.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=32, max_retries=5))


# ---------------------------------------------------------------- files
def list_files(tag=VERSION):
    """The snapshot's files: name -> dict(size, id, url)."""
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
    r = _session.post(GRAPHQL, json={"query": q % (DATASET, tag)}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
            for f in r.json()["data"]["snapshot"]["files"]}


def _get(url, byte_range=None):
    headers = {"Range": f"bytes={byte_range[0]}-{byte_range[1]}"} if byte_range else {}
    for attempt in range(6):
        try:
            r = _session.get(url, headers=headers, timeout=120)
            r.raise_for_status()
            if byte_range and len(r.content) != byte_range[1] - byte_range[0] + 1:
                raise OSError("short read")
            return r.content
        except (requests.RequestException, OSError):
            if attempt == 5:
                raise
            time.sleep(2 ** attempt)


def read_text(files, name):
    return _get(files[name]["url"]).decode("utf-8", "replace").replace("\r", "")


def eeg_name(sub, suffix):
    return f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-rsvp_{suffix}"


def read_header(files, sub):
    """Channel names, sampling rate, resolution and electrode coordinates of the BrainVision header."""
    h = read_text(files, eeg_name(sub, "eeg.vhdr"))
    part = lambda name: h.split(f"[{name}]")[1].split("\n[")[0]
    ch = re.findall(r"^Ch\d+=([^,\n]*),([^,\n]*),([^,\n]*),(.*)$", part("Channel Infos"), re.M)
    xyz = np.array([[float(v) for v in m] for m in re.findall(r"^Ch\d+=(.*),(.*),(.*)$", part("Coordinates"), re.M)])
    th, ph = np.deg2rad(xyz[:, 1]), np.deg2rad(xyz[:, 2])
    pos = np.c_[np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)]   # x right, y front, z up
    return dict(names=[c[0] for c in ch], resolution=sorted({float(c[2]) for c in ch}), unit=sorted({c[3] for c in ch}),
                reference=sorted({c[1] for c in ch}), format=re.search(r"BinaryFormat=(\S+)", h).group(1),
                orientation=re.search(r"DataOrientation=(\S+)", h).group(1),
                fs=1e6 / float(re.search(r"SamplingInterval=(\S+)", h).group(1)), pos=pos, theta_phi=xyz[:, 1:])


def read_markers(files, sub):
    """Sample (from 0) of each marker, by its description."""
    m = re.findall(r"^Mk\d+=[^,]*,([^,]*),(\d+)", read_text(files, eeg_name(sub, "eeg.vmrk")), re.M)
    out = {}
    for name, pos in m:
        out.setdefault(name, []).append(int(pos) - 1)
    return {k: np.array(v) for k, v in out.items()}


def read_events_tsv(files, sub):
    return pd.read_csv(io.StringIO(read_text(files, eeg_name(sub, "events.tsv"))), sep="\t")


def open_derivative(files, sub):
    """The authors' epochs (CoSMoMVPA, MATLAB v7.3), opened for reading by ranges."""
    name = f"derivatives/cosmomvpa/sub-{sub:02d}_task-rsvp_cosmomvpa.mat"
    return h5py.File(fsspec.open(files[name]["url"], block_size=2 ** 22, cache_type="blockcache",
                                 cache_options={"maxblocks": 32}).open(), "r")


def derivative_events(h):
    cols = ["stimnumber", "sequencenumber", "soaduration", "f_ori", "f_sf", "f_color", "f_contrast", "time_stimon"]
    d = pd.DataFrame({c: h["ds/sa"][c][()].ravel() for c in cols})
    return d.astype({c: int for c in cols if c.startswith("f_") or c.endswith("number")})


def load_events(files, sub):
    """One row per stimulus that is analysed, with the sample of its onset marker ("E  1").

    sub-02's recording started late: it holds the last 60 of the 80 sequences and part of the one before.
    run_preprocessing.m keeps the last 60. The deposited events.tsv of sub-02 lists the first 60 instead, so its
    rows are the wrong ones; the rows for the recorded sequences are taken from the authors' derivative."""
    onsets = read_markers(files, sub)["E  1"]
    if sub == 2:
        ev = derivative_events(open_derivative(files, sub))
    else:
        ev = read_events_tsv(files, sub)
        assert len(ev) == len(onsets)
    ev = ev.reset_index(drop=True)
    ev["marker"] = onsets[-len(ev):]
    return ev


# ---------------------------------------------------------------- preprocessing
def download_raw(files, sub, nchan=127, workers=12):
    """The whole recording in memory as float32 (channel, sample), in the file's units (0.0488281 uV)."""
    f = files[eeg_name(sub, "eeg.eeg")]
    frame = 4 * nchan
    n = f["size"] // frame
    assert n * frame == f["size"]
    raw = np.empty((nchan, n), np.float32)
    step = 2 ** 23 // frame

    def part(a):
        b = min(a + step, n)
        raw[:, a:b] = np.frombuffer(_get(f["url"], (a * frame, b * frame - 1)), "<f4").reshape(-1, nchan).T

    with cf.ThreadPoolExecutor(workers) as ex:
        list(ex.map(part, range(0, n, step)))
    return raw


def _firws(order, fc, window):
    """Windowed sinc low pass, cutoff fc in cycles per sample, unit gain at 0 Hz (firfilt's firws)."""
    k = np.arange(order + 1) - order / 2
    b = 2 * fc * np.sinc(2 * fc * k) * window
    return b / b.sum()


def preprocessing_kernel():
    """The three filters of run_preprocessing.m as one zero-phase kernel at 1000 Hz."""
    order_hp = int(np.ceil(3.3 / (0.1 / FS_RAW) / 2) * 2)          # pop_eegfiltnew(EEG, 0.1, [])
    hp = -_firws(order_hp, 0.05 / FS_RAW, np.hamming(order_hp + 1))
    hp[order_hp // 2] += 1
    order_lp = int(np.ceil(3.3 / (25 / FS_RAW) / 2) * 2)           # pop_eegfiltnew(EEG, [], 100)
    lp = _firws(order_lp, 112.5 / FS_RAW, np.hamming(order_lp + 1))
    nyq = 1 / 4                                                    # pop_resample(EEG, 250)
    order_aa = int(np.ceil((-20 * np.log10(0.002) - 7.95) / (14.36 * 0.2 * nyq / 2) / 2) * 2)
    aa = _firws(order_aa, 0.9 * nyq / 2, np.kaiser(order_aa + 1, 5))
    return np.convolve(np.convolve(hp, lp), aa), (order_hp, order_lp, order_aa)


def preprocess(raw, workers=4):
    """Filter, zero phase, and take every fourth sample. The ends are padded with the first and last value, as
    EEGLAB's firfilt does."""
    kernel, _ = preprocessing_kernel()
    half = len(kernel) // 2
    n = raw.shape[1]
    L = scipy.fft.next_fast_len(n + 2 * half + len(kernel), real=True)
    K = scipy.fft.rfft(kernel, L)
    out = np.empty((raw.shape[0], (n + 3) // 4), np.float32)

    def one(c):
        x = np.pad(raw[c].astype(np.float64), half, mode="edge")
        out[c] = scipy.fft.irfft(scipy.fft.rfft(x, L) * K, L)[2 * half:2 * half + n:4]

    with cf.ThreadPoolExecutor(workers) as ex:
        list(ex.map(one, range(raw.shape[0])))
    return out


AVERAGE_REFERENCED = range(7, 17)   # participants whose deposited epochs (derivatives) have 128 channels


def average_reference(cont):
    """The online reference added back as a channel of zeros, and the mean of the 128 channels subtracted: how the
    authors' deposited epochs of sub-07 to sub-16 differ from the recordings. A variant; the paper does not
    mention it."""
    out = np.concatenate([cont, np.zeros((1, cont.shape[1]), np.float32)])
    return out - cont.sum(0, dtype=np.float64).astype(np.float32) / 128


def epochs(cont, ev, soa):
    """Epochs of one rate as (time, sequence, stimulus, channel), stimuli in the order of their number.

    The event is at the 250 Hz sample at or before the marker, as EEGLAB's epoch() rounds down."""
    e = ev[np.isclose(ev.soaduration, soa)].sort_values(["sequencenumber", "stimnumber"])
    seqs = e.sequencenumber.unique()
    assert len(e) == 256 * len(seqs) and (e.stimnumber.values.reshape(-1, 256) == np.arange(256)).all()
    start = e.marker.values // 4
    X = np.empty((len(TIMES), len(seqs), 256, cont.shape[0]), np.float32)
    _fill(cont.T.copy(), start, X)
    return X, seqs


@nb.njit(parallel=True, cache=False)
def _fill(cT, start, X):
    T, S, N, C = X.shape
    for t in nb.prange(T):
        for s in range(S):
            for i in range(N):
                X[t, s, i] = cT[start[s * N + i] + t - PRE]


def recordings(files, subjects=SUBJECTS):
    """Yield (subject, events, continuous 250 Hz data), downloading the next recording while one is analysed."""
    with cf.ThreadPoolExecutor(1) as ex:
        fetch = lambda s: (load_events(files, s), download_raw(files, s))
        nxt = ex.submit(fetch, subjects[0])
        for i, s in enumerate(subjects):
            ev, raw = nxt.result()
            nxt = None
            cont = preprocess(raw)
            n_raw = raw.shape[1]
            del raw
            if i + 1 < len(subjects):
                nxt = ex.submit(fetch, subjects[i + 1])
            yield s, ev, cont, n_raw


# ---------------------------------------------------------------- linear discriminant analysis
_ptr = ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_float)
_sposv = ctypes.CFUNCTYPE(None, *[ctypes.c_void_p] * 8)(
    get_cython_function_address("scipy.linalg.cython_lapack", "sposv"))
_ssyrk = ctypes.CFUNCTYPE(None, *[ctypes.c_void_p] * 10)(
    get_cython_function_address("scipy.linalg.cython_blas", "ssyrk"))


@nb.njit
def _solve(A, B, ip):
    """Solve A x = B in place for a symmetric A (row-major lower triangle used); rows of B are right-hand sides."""
    ip[0] = A.shape[0]
    ip[1] = B.shape[0]
    ip[2] = 0
    ip[3] = 85     # 'U' in column-major order is the lower triangle in row-major order
    _sposv(ip[3:].ctypes.data, ip[0:].ctypes.data, ip[1:].ctypes.data, A.ctypes.data, ip[0:].ctypes.data,
           B.ctypes.data, ip[0:].ctypes.data, ip[2:].ctypes.data)
    return ip[2]


@nb.njit
def _gram(Z, G, ip, fp):
    """Lower triangle (row-major) of Z'Z."""
    ip[0] = Z.shape[1]
    ip[1] = Z.shape[0]
    ip[3] = 85
    ip[4] = 78
    fp[0] = 1
    fp[1] = 0
    _ssyrk(ip[3:].ctypes.data, ip[4:].ctypes.data, ip[0:].ctypes.data, ip[1:].ctypes.data, fp[0:].ctypes.data,
           Z.ctypes.data, ip[0:].ctypes.data, fp[1:].ctypes.data, G.ctypes.data, ip[0:].ctypes.data)


@nb.njit
def _within(Gtrain, M, n_per_class, W):
    """Within-class covariance of the training set (lower triangle) from its scatter and class means."""
    C = W.shape[0]
    K = M.shape[0]
    ntrain = np.float32(n_per_class * K)
    npc = np.float32(n_per_class)
    tr = np.float32(0)
    for a in range(C):
        for b in range(a + 1):
            W[a, b] = Gtrain[a, b]
        for k in range(K):
            v = npc * M[k, a]
            for b in range(a + 1):
                W[a, b] -= v * M[k, b]
        for b in range(a + 1):
            W[a, b] /= ntrain
        tr += W[a, a]
    return tr


@nb.njit(parallel=True)
def decode(X, stim, labels, K, fold, weights, neighbours, sl_from, sl_to, lam=LAMBDA):
    """Cross-validated LDA at each time point.

    X (time, sequence, stimulus, channel); stim (set, n) the stimuli of each set; labels (set, target, n) their
    classes, balanced; fold (sequence) the fold each sequence is the test set of. weights, when its first
    dimension is not 0, receives (target, fold, time, class, channel + 1), the last entry the offset, for set 0.
    neighbours (map, channel, 5), filled with -1 where a channel has fewer, and the time points sl_from to sl_to
    give the channel searchlights, for set 0.
    Returns accuracy (set, target, time) and searchlight accuracy (map, target, time, channel)."""
    T, S, _, C = X.shape
    nset, Q, n = labels.shape
    F = fold.max() + 1
    acc = np.zeros((nset, Q, T))
    nmap, _, nn = neighbours.shape
    centres = neighbours.shape[1]
    sl = np.zeros((nmap, Q, max(sl_to - sl_from, 0), centres))
    failed = np.zeros(T, np.int64)
    for t in nb.prange(T):
        ip = np.zeros(8, np.int32)
        fp = np.zeros(2, np.float32)
        G = np.zeros((F, C, C), np.float32)
        mean = np.empty(C, np.float32)
        W = np.empty((C, C), np.float32)
        A = np.empty((C, C), np.float32)
        Z = np.empty((S * n, C), np.float32)
        work = (np.empty((nn, nn)), np.empty((K, nn), np.float32), np.empty(K, np.float32), np.empty(nn),
                np.empty(S * n, np.float32), np.empty(S * n, np.float32), np.empty(S * n, np.int32))
        first = np.zeros(F + 1, np.int64)
        order = np.argsort(fold)                       # sequences grouped by fold
        for s in range(S):
            first[fold[s] + 1] += n
        first = np.cumsum(first)
        for m in range(nset):
            for i in range(S):
                for j in range(n):
                    Z[i * n + j] = X[t, order[i], stim[m, j]]
            for c in range(C):                         # a constant per channel does not change the classifier
                mean[c] = Z[:, c].mean()
                Z[:, c] -= mean[c]
            searchlight = m == 0 and sl_from <= t < sl_to
            Zt = Z.T.copy() if searchlight else np.empty((1, 1), np.float32)
            Gt = np.zeros((C, C), np.float32)
            for f in range(F):
                _gram(Z[first[f]:first[f + 1]], G[f], ip, fp)
                Gt += G[f]
            for q in range(Q):
                sums = np.zeros((F, K, C), np.float32)
                for f in range(F):
                    for r in range(first[f], first[f + 1]):
                        sums[f, labels[m, q, r % n]] += Z[r]
                tot = np.zeros((K, C), np.float32)
                for f in range(F):
                    tot += sums[f]
                hits = 0
                slhits = np.zeros((nmap, centres))
                for f in range(F):
                    ntest = first[f + 1] - first[f]
                    npc = (S * n - ntest) // K
                    M = (tot - sums[f]) / np.float32(npc)
                    tr = _within(Gt - G[f], M, npc, W)
                    A[:] = W
                    for a in range(C):
                        A[a, a] += np.float32(lam) * tr / C
                    B = M.copy()
                    failed[t] += _solve(A, B, ip) != 0
                    off = np.zeros(K, np.float32)
                    for k in range(K):
                        off[k] = np.float32(0.5) * (B[k] * M[k]).sum()
                    if m == 0 and weights.shape[0]:
                        for k in range(K):
                            weights[q, f, t, k, :C] = B[k]
                            weights[q, f, t, k, C] = off[k]
                            for c in range(C):         # offset for the data as they are, not centred
                                weights[q, f, t, k, C] += B[k, c] * mean[c]
                    P = np.dot(Z[first[f]:first[f + 1]], B.T)
                    for r in range(ntest):
                        best = 0
                        for k in range(1, K):
                            if P[r, k] - off[k] > P[r, best] - off[best]:
                                best = k
                        hits += best == labels[m, q, r % n]
                    if searchlight:
                        for v in range(nmap):
                            for c in range(centres):
                                ch = neighbours[v, c]
                                slhits[v, c] += _small(Zt, first[f], first[f + 1], n, labels[m, q], W, M,
                                                       ch[ch >= 0], lam, *work)
                acc[m, q, t] = hits / (S * n)
                if searchlight:
                    sl[:, q, t - sl_from] = slhits / (S * n)
    if failed.sum():
        raise ValueError("covariance not positive definite")
    return acc, sl


@nb.njit(fastmath=True, error_model="numpy")
def _small(Zt, r0, r1, n, lab, W, M, ch, lam, L, w, off, y, score, top, best):
    """Correct predictions of an LDA on a few channels, from the full covariance. Zt (channel, trial); the last
    seven arguments are work space."""
    p, K = len(ch), M.shape[0]
    tr = 0.0
    for a in range(p):
        for b in range(a + 1):
            i, j = ch[a], ch[b]
            L[a, b] = W[i, j] if i >= j else W[j, i]
        tr += L[a, a]
    for a in range(p):
        L[a, a] += lam * tr / p
    for a in range(p):                                  # Cholesky
        for b in range(a + 1):
            v = L[a, b]
            for k in range(b):
                v -= L[a, k] * L[b, k]
            L[a, b] = np.sqrt(v) if a == b else v / L[b, b]
    for k in range(K):
        for a in range(p):
            v = float(M[k, ch[a]])
            for b in range(a):
                v -= L[a, b] * y[b]
            y[a] = v / L[a, a]
        for a in range(p - 1, -1, -1):
            v = y[a]
            for b in range(a + 1, p):
                v -= L[b, a] * y[b]
            y[a] = v / L[a, a]
        o = 0.0
        for a in range(p):
            w[k, a] = y[a]
            o += 0.5 * y[a] * M[k, ch[a]]
        off[k] = o
    m = r1 - r0
    for k in range(K):
        for r in range(m):
            score[r] = -off[k]
        for a in range(p):
            z = Zt[ch[a], r0:r1]
            u = w[k, a]
            for r in range(m):
                score[r] += u * z[r]
        for r in range(m):
            if k == 0 or score[r] > top[r]:
                top[r] = score[r]
                best[r] = k
    hits = 0
    for r in range(m):
        hits += best[r] == lab[r % n]
    return hits


@nb.njit(parallel=True)
def generalise(X, fold, labels, weights):
    """Accuracy (target, training time, test time) of the classifiers in weights on the left-out sequences."""
    T, S, N, C = X.shape
    Q, F, _, K, _ = weights.shape
    hits = np.zeros((S, Q, T, T))
    for s in nb.prange(S):
        Z = np.empty((T * N, C), np.float32)
        for t in range(T):
            Z[t * N:(t + 1) * N] = X[t, s]
        for u in range(T):
            B = np.empty((Q * K, C), np.float32)
            for q in range(Q):
                for k in range(K):
                    B[q * K + k] = weights[q, fold[s], u, k, :C]
            P = np.dot(Z, B.T)
            for q in range(Q):
                for r in range(T * N):
                    best, top = 0, np.float32(-np.inf)
                    for k in range(K):
                        v = P[r, q * K + k] - weights[q, fold[s], u, k, C]
                        if v > top:
                            best, top = k, v
                    hits[s, q, u, r // N] += best == labels[q, r % N]
    return hits.sum(0) / (S * N)


LANES = 64                    # systems solved together, in the lanes of vector instructions


@nb.njit(fastmath=True, error_model="numpy")
def _batch_solve(L, v):
    """Cholesky solution of LANES systems at once, in place.

    L (m, m, lane) holds lower triangles, v (m, lane) one right-hand side each. A matrix that is not positive
    definite gives NaN."""
    m = L.shape[0]
    acc = np.empty(LANES, np.float32)
    for a in range(m):
        for c in range(a + 1):
            for b in range(LANES):
                acc[b] = L[a, c, b]
            for k in range(c):
                for b in range(LANES):
                    acc[b] -= L[a, k, b] * L[c, k, b]
            if a == c:
                for b in range(LANES):
                    L[a, a, b] = np.float32(1) / np.sqrt(acc[b])      # the reciprocal of the diagonal is kept
            else:
                for b in range(LANES):
                    L[a, c, b] = acc[b] * L[c, c, b]
    for a in range(m):
        for k in range(a):
            for b in range(LANES):
                v[a, b] -= L[a, k, b] * v[k, b]
        for b in range(LANES):
            v[a, b] *= L[a, a, b]
    for a in range(m - 1, -1, -1):
        for b in range(LANES):
            v[a, b] *= L[a, a, b]
        for k in range(a):
            for b in range(LANES):
                v[k, b] -= L[a, k, b] * v[a, b]


_spotri = ctypes.CFUNCTYPE(None, *[ctypes.c_void_p] * 5)(
    get_cython_function_address("scipy.linalg.cython_lapack", "spotri"))
_spotrf = ctypes.CFUNCTYPE(None, *[ctypes.c_void_p] * 5)(
    get_cython_function_address("scipy.linalg.cython_lapack", "spotrf"))


@nb.njit
def _inverse(A, ip):
    """Inverse of a symmetric positive definite matrix, in place (row-major lower triangle read)."""
    C = A.shape[0]
    ip[0] = C
    ip[2] = 0
    ip[3] = 85
    _spotrf(ip[3:].ctypes.data, ip[0:].ctypes.data, A.ctypes.data, ip[0:].ctypes.data, ip[2:].ctypes.data)
    bad = ip[2]
    _spotri(ip[3:].ctypes.data, ip[0:].ctypes.data, A.ctypes.data, ip[0:].ctypes.data, ip[2:].ctypes.data)
    for a in range(C):
        for c in range(a):
            A[c, a] = A[a, c]
    return bad


@nb.njit(error_model="numpy")
def _loso_weights(Z, Gt, sums, S, lam, ip):
    """Two-class LDA weights with each sequence left out, by conjugate gradients.

    Z (sequence, 64, channel): the first 32 trials of a sequence are class 1. Gt their total scatter (full
    matrix). sums (sequence, 2, channel). The scatter of a training set is Gt - Z_s'Z_s less its class means, so
    the product with a vector needs no matrix per fold; the inverse for all sequences together, scaled, is the
    preconditioner. A fold is done when its residual has fallen by 3e-5 in the preconditioner's norm; one that is
    not after 30 iterations (a sequence with large artefacts) is solved directly by Cholesky. Returns weights,
    class means, and the number of folds solved directly (-1 when one could not be solved)."""
    C = Gt.shape[0]
    npc = np.float32((S - 1) * 32)
    tot = np.zeros((2, C), np.float32)
    for s in range(S):
        tot += sums[s]
    M = np.empty((S, 2, C), np.float32)
    g = np.empty(S, np.float32)
    trace = np.float32(0)
    for c in range(C):
        trace += Gt[c, c]
    for s in range(S):
        q = np.float32(0)
        for k in range(2):
            for c in range(C):
                M[s, k, c] = (tot[k, c] - sums[s, k, c]) / npc
                q += npc * M[s, k, c] * M[s, k, c]
        z = Z[s].copy().reshape(-1)
        g[s] = np.float32(lam) * (trace - np.dot(z, z) - q) / C
    P = np.empty((C, C), np.float32)
    f = np.float32((S - 1) / S)
    ntot = np.float32(S * 32)
    for a in range(C):
        for c in range(a + 1):
            P[a, c] = f * (Gt[a, c] - (tot[0, a] * tot[0, c] + tot[1, a] * tot[1, c]) / ntot)
        P[a, a] += g.mean()
    bad = _inverse(P, ip)
    R = np.empty((S, C), np.float32)
    for s in range(S):
        for c in range(C):
            R[s, c] = M[s, 0, c] - M[s, 1, c]
    W = np.zeros((S, C), np.float32)
    Y = np.dot(R, P)
    V = Y.copy()
    rho = np.empty(S, np.float32)
    for s in range(S):
        rho[s] = np.dot(R[s], Y[s])
    start = rho.copy()
    done = np.zeros(S, np.bool_)
    if bad == 0:
        for it in range(30):
            Q = np.dot(V, Gt)
            for s in range(S):
                if done[s]:
                    continue
                v = V[s]
                h = np.dot(np.dot(Z[s], v), Z[s])
                m0, m1 = npc * np.dot(M[s, 0], v), npc * np.dot(M[s, 1], v)
                vq = np.float32(0)
                for c in range(C):
                    Q[s, c] += g[s] * v[c] - h[c] - m0 * M[s, 0, c] - m1 * M[s, 1, c]
                    vq += v[c] * Q[s, c]
                alpha = rho[s] / vq
                for c in range(C):
                    W[s, c] += alpha * v[c]
                    R[s, c] -= alpha * Q[s, c]
            Y = np.dot(R, P)
            for s in range(S):
                if done[s]:
                    continue
                new = np.dot(R[s], Y[s])
                beta = new / rho[s]
                rho[s] = new
                done[s] = 0 <= new < 1e-9 * start[s]
                for c in range(C):
                    V[s, c] = Y[s, c] + beta * V[s, c]
            if done.all():
                break
    direct = 0
    for s in range(S):
        if not done[s]:
            direct += 1
            A = Gt - np.dot(Z[s].T.copy(), Z[s])
            for k in range(2):
                for a in range(C):
                    for c in range(C):
                        A[a, c] -= npc * M[s, k, a] * M[s, k, c]
            for a in range(C):
                A[a, a] += g[s]
            w = (M[s, 0] - M[s, 1]).reshape(1, C).copy()
            if _solve(A, w, ip) != 0 or not np.isfinite(w.sum()):
                return W, M, -1
            W[s] = w[0]
    return W, M, direct


@nb.njit(parallel=True)
def decode_conjunctions(X, cells, combos, lam=LAMBDA):
    """Two-class LDA of conjunctions, leave one sequence out.

    cells (pair, 16, 16) the stimuli with each combination of levels of two features; combos (36, 4) the cells
    of each contrast, the first two class 1 and the last two class 2. Returns accuracy (pair, contrast, time) and
    the number of classifiers solved directly at each time point (_loso_weights)."""
    T, S, N, C = X.shape
    acc = np.zeros((len(cells), len(combos), T))
    direct = np.zeros(T, np.int64)
    failed = np.zeros(T, np.int64)
    for t in nb.prange(T):
        ip = np.zeros(8, np.int32)
        fp = np.zeros(2, np.float32)
        Zc = np.empty((16, S, 16, C), np.float32)       # cell, sequence, stimulus, channel
        Z = np.empty((S, 64, C), np.float32)
        G = np.empty((16, C, C), np.float32)
        cs = np.empty((16, S, C), np.float32)
        sums = np.empty((S, 2, C), np.float32)
        mean = np.empty(C, np.float32)
        for c in range(C):
            mean[c] = X[t, :, :, c].mean()
        for p in range(len(cells)):
            for h in range(16):
                for s in range(S):
                    cs[h, s] = 0
                    for i in range(16):
                        for c in range(C):
                            Zc[h, s, i, c] = X[t, s, cells[p, h, i], c] - mean[c]
                            cs[h, s, c] += Zc[h, s, i, c]
                _gram(Zc[h].copy().reshape(S * 16, C), G[h], ip, fp)
            for q in range(len(combos)):
                g0, g1, g2, g3 = combos[q]
                Gt = G[g0] + G[g1] + G[g2] + G[g3]
                for a in range(C):
                    for c in range(a):
                        Gt[c, a] = Gt[a, c]
                for s in range(S):
                    for h in range(4):
                        Z[s, 16 * h:16 * (h + 1)] = Zc[combos[q, h], s]
                    sums[s, 0] = cs[g0, s] + cs[g1, s]
                    sums[s, 1] = cs[g2, s] + cs[g3, s]
                W, M, k = _loso_weights(Z, Gt, sums, S, lam, ip)
                failed[t] += k < 0
                direct[t] += k
                hits = 0
                for s in range(S):
                    off = np.float32(0.5) * (np.dot(W[s], M[s, 0]) + np.dot(W[s], M[s, 1]))
                    y = np.dot(Z[s], W[s])
                    for i in range(64):
                        hits += (y[i] >= off) == (i < 32)
                acc[p, q, t] = hits / (64.0 * S)
    if failed.sum():
        raise ValueError("a classifier could not be solved")
    return acc, direct


# ---------------------------------------------------------------- designs
def stimulus_levels(ev):
    """Levels (256, 4) of orientation, spatial frequency, colour and contrast by stimulus number."""
    t = ev.groupby("stimnumber")[["f_" + f for f in FEATURES]].agg(["min", "max"])
    lo, hi = t.xs("min", axis=1, level=1), t.xs("max", axis=1, level=1)
    assert (lo.values == hi.values).all() and len(t) == 256
    return lo.values.astype(np.int64)


def interaction_design(levels):
    """The 12 subsets (feature, level) and in each the labels of the three other features."""
    keys, stim, labels = [], [], []
    for by in range(4):
        for lev in range(4):
            idx = np.where(levels[:, by] == lev)[0]
            others = [f for f in range(4) if f != by]
            keys.append((by, lev, others))
            stim.append(idx)
            labels.append(levels[idx][:, others].T)
    return keys, np.array(stim), np.array(labels)


PAIRS = [(2, 3), (1, 3), (1, 2), (0, 3), (0, 2), (0, 1)]        # the order of Table 1
PAIR_NAMES = ["colour x contrast", "SF x contrast", "SF x colour", "orientation x contrast", "orientation x colour",
              "orientation x SF"]


def conjunction_design(levels):
    """Stimuli of the 16 cells of each feature pair, and the 36 contrasts: levels a/c and b/d against b/c and a/d
    (Methods, Feature conjunctions; run_decoding_conjunctions.m)."""
    cells = np.array([[np.where((levels[:, f] == i) & (levels[:, g] == j))[0] for i in range(4) for j in range(4)]
                      for f, g in PAIRS])
    two = list(itertools.combinations(range(4), 2))
    combos = np.array([[4 * a + c, 4 * b + d, 4 * b + c, 4 * a + d] for a, b in two for c, d in two])
    return cells, combos


def nearest_channels(pos, count=4, flat=False):
    """Each channel and its `count` nearest neighbours, from the header's electrode directions; flat measures
    distance on the azimuthal equidistant projection, as on a layout."""
    if flat:
        th = np.arccos(np.clip(pos[:, 2], -1, 1))
        az = np.arctan2(pos[:, 1], pos[:, 0])
        pos = np.c_[th * np.cos(az), th * np.sin(az)]
    d = np.linalg.norm(pos[:, None] - pos[None], axis=2)
    np.fill_diagonal(d, -1)
    return np.argsort(d, axis=1, kind="stable")[:, :count + 1]


FIELDTRIP = "https://raw.githubusercontent.com/fieldtrip/fieldtrip/1dc3bf1d56f7641564e4dc2e9427fd2fd3140c80/"


def layout_neighbours(names, count):
    """The `count` channels nearest to each channel, itself among them, on FieldTrip's EEG1005 layout, as
    CoSMoMVPA's cosmo_meeg_chan_neighbors finds them: distances in the plane, and channels tied for the last place
    all taken. O9 and O10 are looked up as I1 and I2, as run_searchlight_decoding.m does. Filled with -1 to 5."""
    rows = [r.split() for r in _get(FIELDTRIP + "template/layout/EEG1005.lay").decode().splitlines()]
    at = {r[5]: (float(r[1]), float(r[2])) for r in rows if len(r) == 6}
    p = np.array([at[{"O9": "I1", "O10": "I2"}.get(n, n)] for n in names])
    d = np.linalg.norm(p[:, None] - p[None], axis=2)
    out = np.full((len(names), 5), -1)
    for c, order in enumerate(np.argsort(d, axis=1, kind="stable")):
        near = order[d[c, order] <= d[c, order[count - 1]] + 1e-12]
        out[c, :len(near)] = near
    return out


# ---------------------------------------------------------------- statistics
_bf_tables = {}


def _bf_table(n, interval):
    """log BF against the point null as a function of t, for a Cauchy prior (scale sqrt(2)/2) limited to effect
    sizes outside `interval`, or not limited (None). Numerical integration of the noncentral t likelihood."""
    key = (n, interval)
    if key not in _bf_tables:
        nu, r = n - 1, np.sqrt(2) / 2
        ts = np.concatenate([np.arange(-40, -8, 0.1), np.arange(-8, 12, 0.02), np.arange(12, 80.1, 0.1)])
        lo, hi = interval if interval else (0.0, 0.0)
        u = np.linspace(0, np.arcsinh(400.0), 6001)
        pieces = [hi + np.sinh(u)] + ([] if np.isinf(lo) else [lo - np.sinh(u)])
        y = np.linspace(0, 60, 3001)
        num, mass = np.zeros(len(ts)), 0.0
        z = np.linspace(-60, 60, 12001)                  # log of integral over y as a function of its centre
        logI = np.array([_log_int(c, nu, y) for c in z])
        logI0 = np.interp(0.0, z, logI)
        for d in pieces:
            prior = 1 / (np.pi * r * (1 + (d / r) ** 2))
            mu = d * np.sqrt(n)
            for i, t in enumerate(ts):
                c = mu * t / np.sqrt(t * t + nu)
                lr = -nu * mu ** 2 / (2 * (t * t + nu)) + np.interp(c, z, logI, left=-np.inf) - logI0
                ok = c <= 60
                f = np.where(ok, np.exp(np.minimum(lr, 700)) * prior, 0)
                num[i] += np.trapezoid(f, d) if d[-1] > d[0] else -np.trapezoid(f, d)
            mass += 0.5 - np.arctan(abs(d[0]) / r) / np.pi          # prior mass of the tail beyond d[0]
        _bf_tables[key] = ts, np.log(np.maximum(num / mass, 1e-300))
    return _bf_tables[key]


def _log_int(c, nu, y):
    g = nu * np.log(np.maximum(y, 1e-300)) - 0.5 * (y - c) ** 2
    m = g.max()
    return m + np.log(np.trapezoid(np.exp(g - m), y))


def bayes_factor(x, mu, interval):
    """ttestBF(x, mu, rscale="medium", nullInterval=interval)[2], over the first axis (participants)."""
    x = np.asarray(x, float)
    n = x.shape[0]
    sd = x.std(0, ddof=1)
    t = (x.mean(0) - mu) / np.where(sd > 0, sd, np.nan) * np.sqrt(n)
    ts, lb = _bf_table(n, interval)
    return np.exp(np.interp(t, ts, lb))


ABOVE = (-np.inf, 0.5)        # stats_decoding.m: the alternative is an effect size above 0.5
TWO_SIDED = (-0.5, 0.5)       # stats_timegen.m, stats_decoding_interactions.m


def onset_index(bf):
    """Index of the first of the first three consecutive time points with BF > 10; -1 when there is none."""
    ok = np.asarray(bf) > 10
    run = ok[:-2] & ok[1:-1] & ok[2:]
    return int(np.argmax(run)) if run.any() else -1


def last_run_end(bf):
    """Index of the last point of the last run of three consecutive points with BF > 10; -1 when none."""
    ok = np.asarray(bf) > 10
    run = ok[:-2] & ok[1:-1] & ok[2:]
    return int(np.where(run)[0][-1] + 2) if run.any() else -1


def _matlab_percentile(v, p):
    v = np.sort(np.asarray(v, float))
    return np.interp(p / 100 * len(v) + 0.5, np.arange(1, len(v) + 1), v)


def timing(acc, mu, percentiles=(5, 95)):
    """Group curve, Bayes factors, onset and peak in ms, and their leave-two-participants-out intervals.

    acc (participant, time). Intervals as in stats_decoding.m: percentiles of the 120 indices, onsets rounded
    outwards and peaks to the nearest time point. Subsets without an onset are left out, as in
    stats_decoding_conjunction.m."""
    n = len(acc)
    bf = bayes_factor(acc, mu, ABOVE)
    i = onset_index(bf)
    subsets = [np.delete(np.arange(n), c) for c in itertools.combinations(range(n), 2)]
    on = np.array([onset_index(bayes_factor(acc[k], mu, ABOVE)) for k in subsets])
    pk = np.array([acc[k].mean(0).argmax() for k in subsets])
    out = dict(mean=acc.mean(0), bf=bf, onset=float(TIMES[i]) if i >= 0 else np.nan,
               peak=float(TIMES[acc.mean(0).argmax()]), onset_jk=np.where(on >= 0, TIMES[on], np.nan), peak_jk=TIMES[pk])
    for name, (a, b) in {"": percentiles, "_95": (2.5, 97.5)}.items():
        v = on[on >= 0]
        out["onset_ci" + name] = (np.nan, np.nan) if len(v) == 0 else tuple(
            float(TIMES[int(j)]) for j in (np.floor(_matlab_percentile(v, a)), np.ceil(_matlab_percentile(v, b))))
        out["peak_ci" + name] = tuple(float(TIMES[int(np.floor(_matlab_percentile(pk, q) + 0.5))]) for q in (a, b))
    return out


# ---------------------------------------------------------------- pairwise decoding (representational dissimilarity)
@nb.njit(fastmath=True, error_model="numpy")
def _pair_systems(cross, di, dj, g, ri, rj, S, x, y):
    """Solve [[Di + g, X'], [X, Dj + g]] [x; y] = [ri; rj] for LANES pairs, by the Schur complement of Di + g.

    cross (r, r, lane) is X; di (r) and dj (r, lane) the eigenvalues; ri, rj (r, lane) the right-hand sides."""
    r = len(di)
    e = np.empty((r, LANES), np.float32)
    acc = np.empty(LANES, np.float32)
    for k in range(r):
        for b in range(LANES):
            e[k, b] = np.float32(1) / (di[k] + g[b])
    for a in range(r):
        for c in range(a + 1):
            for b in range(LANES):
                acc[b] = 0
            for k in range(r):
                for b in range(LANES):
                    acc[b] -= cross[a, k, b] * cross[c, k, b] * e[k, b]
            for b in range(LANES):
                S[a, c, b] = acc[b]
        for b in range(LANES):
            S[a, a, b] += dj[a, b] + g[b]
            y[a, b] = rj[a, b]
        for k in range(r):
            for b in range(LANES):
                y[a, b] -= cross[a, k, b] * e[k, b] * ri[k, b]
    _batch_solve(S, y)
    for k in range(r):
        for b in range(LANES):
            acc[b] = ri[k, b]
        for a in range(r):
            for b in range(LANES):
                acc[b] -= cross[a, k, b] * y[a, b]
        for b in range(LANES):
            x[k, b] = acc[b] * e[k, b]


@nb.njit(parallel=True, fastmath=True)
def pairwise(X, half, lam=LAMBDA):
    """Accuracy of the LDA of every pair of stimuli, trained on one half of the sequences and tested on the
    other, averaged over the two directions (run_make_rdm.m).

    X (time, sequence, stimulus, channel); half (sequence) 0 or 1. Returns (time, pair), pairs (i, j), i > j, row
    by row. There are fewer training trials than channels, so each classifier is solved in the space of the
    trials: with R the residuals of the training trials and g the regularisation times their number,
    (R'R + g I)^-1 d = (d - R'(R R' + g I)^-1 R d)/g. Each stimulus's residuals are first rotated to their
    principal axes, which leaves R'R as it is and makes its own block of R R' diagonal."""
    T, S, N, C = X.shape
    out = np.zeros((T, N * (N - 1) // 2), np.float32)
    for t in nb.prange(T):
        for direction in range(2):
            tr = np.where(half == direction)[0]
            te = np.where(half != direction)[0]
            n, k = len(tr), len(te)
            r = n - 1
            R = np.empty((N * r, C), np.float32)
            Y = np.empty((N, k, C), np.float32)
            M = np.zeros((N, C), np.float32)
            D = np.empty((N, r), np.float32)
            trace = np.zeros(N, np.float32)
            for i in range(N):
                Q = np.empty((n, C))
                for a in range(n):
                    Q[a] = X[t, tr[a], i]
                mean = np.zeros(C)
                for a in range(n):
                    mean += Q[a]
                mean /= n
                Q -= mean
                M[i] = mean.astype(np.float32)
                val, vec = np.linalg.eigh(np.dot(Q, Q.T))
                R[i * r:(i + 1) * r] = np.dot(vec[:, 1:].copy().T, Q).astype(np.float32)   # the first is 0
                D[i] = val[1:].astype(np.float32)
                trace[i] = val[1:].sum()
                for a in range(k):
                    Y[i, a] = X[t, te[a], i]
            RM = np.dot(R, M.T)                             # residual axes on class means
            cross = np.empty((r, r, LANES), np.float32)
            schur = np.empty((r, r, LANES), np.float32)
            dj, ri, rj = np.empty((r, LANES), np.float32), np.empty((r, LANES), np.float32), np.empty((r, LANES), np.float32)
            x, y = np.empty((r, LANES), np.float32), np.empty((r, LANES), np.float32)
            g = np.empty(LANES, np.float32)
            for i in range(1, N):
                Ri = R[i * r:(i + 1) * r]
                K = np.dot(R[:i * r], Ri.T)                 # (j, axis of j) by axis of i
                A = np.empty((i, r), np.float32)
                E = np.empty((i, r), np.float32)
                for j0 in range(0, i, LANES):
                    for b in range(LANES):
                        j = min(j0 + b, i - 1)
                        g[b] = np.float32(lam) * (trace[i] + trace[j]) / C
                        for a in range(r):
                            for c in range(r):
                                cross[a, c, b] = K[j * r + a, c]
                            dj[a, b] = D[j, a]
                            ri[a, b] = RM[i * r + a, i] - RM[i * r + a, j]
                            rj[a, b] = RM[j * r + a, i] - RM[j * r + a, j]
                    _pair_systems(cross, D[i], dj, g, ri, rj, schur, x, y)
                    for b in range(min(LANES, i - j0)):
                        for a in range(r):
                            A[j0 + b, a] = x[a, b]
                            E[j0 + b, a] = y[a, b]
                w = M[i] - M[:i] - np.dot(A, Ri)
                for j in range(i):
                    for a in range(r):
                        e = E[j, a]
                        for c in range(C):
                            w[j, c] -= e * R[j * r + a, c]
                P = np.dot(w, Y[i].T)
                for j in range(i):
                    off = np.float32(0)
                    for c in range(C):
                        off += w[j, c] * (M[i, c] + M[j, c])
                    off *= np.float32(0.5)
                    hits = 0
                    for a in range(k):
                        q = np.float32(0)
                        for c in range(C):
                            q += w[j, c] * Y[j, a, c]
                        hits += (P[j, a] > off) + (q < off)
                    out[t, i * (i - 1) // 2 + j] += np.float32(hits / (4.0 * k))
    return out


# ---------------------------------------------------------------- behaviour
BEHAVIOUR_REPO = "Tijl/features-eeg"
BEHAVIOUR_COMMIT = "dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c"
BEHAVIOUR_FILES = ["jatos_results_20210616150001.txt", "jatos_results_20210817095644.txt"]


def load_triplets():
    """The odd-one-out trials of the online experiment, from the paper's repository at a fixed commit."""
    rows, person = [], 0
    for name in BEHAVIOUR_FILES:
        url = f"https://raw.githubusercontent.com/{BEHAVIOUR_REPO}/{BEHAVIOUR_COMMIT}/data_online_triplets/{name}"
        for line in _get(url).decode("utf-8").splitlines():
            if not line.strip():
                continue
            person += 1
            for t in json.loads(line):
                if "test_part" in t:
                    rows.append((person, t["stim0"], t["stim1"], t["stim2"], t["button_pressed"]))
    return pd.DataFrame(rows, columns=["participant", "stim0", "stim1", "stim2", "choice"])


def lower_triangle(m):
    i, j = np.tril_indices(256, -1)
    return m[i, j]


def behaviour_dissimilarity(T):
    """1 minus the share of trials with a pair in which neither was chosen as the odd one out (plot_RSA.m)."""
    num = lambda c: T[c].str.extract(r"stim(\d+)_")[0].astype(int).values
    trip = np.c_[num("stim0"), num("stim1"), num("stim2")]
    choice = T.choice.astype(int).values
    together, kept = np.zeros((256, 256)), np.zeros((256, 256))
    for a, b, other in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
        for x, y in ((a, b), (b, a)):
            np.add.at(together, (trip[:, x], trip[:, y]), 1)
            np.add.at(kept, (trip[:, x], trip[:, y]), choice == other)
    return 1 - kept / np.where(together > 0, together, np.nan), together


def feature_models(levels):
    """Model dissimilarity (256, 256) of each feature: difference in level, circular for orientation."""
    out = {}
    for k, f in enumerate(FEATURES):
        d = np.abs(levels[:, k][:, None] - levels[:, k][None])
        out[f] = np.minimum(d, 4 - d) if f == "ori" else d
    return out


# ---------------------------------------------------------------- checks
def published(name):
    """A result file of the paper's repository (results/), at the commit of the code. Used only to compare with."""
    url = f"https://raw.githubusercontent.com/{BEHAVIOUR_REPO}/{BEHAVIOUR_COMMIT}/results/{name}"
    return h5py.File(io.BytesIO(_get(url)), "r")


def epoch_agreement(files, sub, cont, ev, times):
    """Correlation over all trials of every recorded channel's epochs made here with the authors' deposited ones,
    (time, channel). cont must have the channels of the deposited file, in its order."""
    h = open_derivative(files, sub)["ds/samples"]
    n = h.shape[0] // len(TIMES)
    out = []
    for t in times:
        k = int(np.argmax(TIMES == t))
        a = h[n * k:n * (k + 1)][:127]
        b = cont[:127, ev.marker.values // 4 + k - PRE].astype(np.float64)
        a, b = a - a.mean(1, keepdims=True), b - b.mean(1, keepdims=True)
        out.append((a * b).sum(1) / np.sqrt((a ** 2).sum(1) * (b ** 2).sum(1)))
    return np.array(out)


def null_curves(cont, ev, seeds, sub):
    """Time courses at 6.67 Hz with the stimuli of every sequence put in a random order of its own, so that labels say
    nothing about the EEG: (seed, feature, time). One set of labels for all sequences would not do, since responses to
    the same stimulus repeat across sequences. Folds and classifier are those of the main decoding."""
    X, seqs = epochs(cont, ev, RATES["6.67 Hz"])
    labels = stimulus_levels(ev).T[None].copy()
    out = []
    for seed in seeds:
        rng = np.random.default_rng([seed, sub])
        for q in range(len(seqs)):
            X[:, q] = X[:, q][:, rng.permutation(256)]
        acc, _ = decode(X, np.arange(256)[None], labels, 4, np.arange(len(seqs)), _none,
                        np.zeros((0, X.shape[3], 5), np.int64), 0, 0)
        out.append(acc[0])
    return np.array(out)


def conjunctions_exact(x, cells, combos, lam=LAMBDA):
    """decode_conjunctions at one time point (sequence, stimulus, channel), with each left-out classifier's matrix
    built in full in double precision and solved directly."""
    S, _, C = x.shape
    out = np.empty((len(cells), len(combos)))
    npc = 32 * (S - 1)
    for p in range(len(cells)):
        for q, four in enumerate(combos):
            Z = x[:, np.concatenate([cells[p, k] for k in four])].astype(np.float64)
            Z -= Z.mean((0, 1))
            m = np.stack([Z[:, :32].sum(1), Z[:, 32:].sum(1)], axis=1)
            M = (m.sum(0) - m) / npc
            G = np.matmul(Z.transpose(0, 2, 1), Z)
            W = (G.sum(0) - G - npc * np.matmul(M.transpose(0, 2, 1), M)) / (2 * npc)
            W += lam * np.trace(W, axis1=1, axis2=2)[:, None, None] / C * np.eye(C)
            w = np.linalg.solve(W, (M[:, 0] - M[:, 1])[:, :, None])[:, :, 0]
            y = np.matmul(Z, w[:, :, None])[:, :, 0] - 0.5 * (w * M.sum(1)).sum(1)[:, None]
            out[p, q] = ((y >= 0) == (np.arange(64) < 32)).mean()
    return out


# ---------------------------------------------------------------- one recording
SEARCHLIGHT = (int(np.argmax(TIMES == 80)), int(np.argmax(TIMES == 224)))      # 80 to 220 ms
WINDOWS = (int(np.argmax(TIMES == 88)), int(np.argmax(TIMES == 136)))          # 88 to 132 ms, all peak windows
_none = np.zeros((0, 0, 0, 0, 0), np.float32)


def analyse_decoding(cont, ev, neighbours):
    """Every decoding result of one recording, by rate: main (feature, time); searchlight (map, feature, time,
    channel) from 80 to 220 ms; interactions {(feature, by, level): time} from 88 to 132 ms; conjunctions
    (pair, contrast, time); and at 6.67 Hz the time generalisation (feature, training time, test time) with one
    sequence left out and with two folds. The two folds are every other sequence in order of presentation, which is what
    cosmo_chunkize(ds, 2) gives when every sequence has each class equally often (get_balanced_chunkization)."""
    levels = stimulus_levels(ev)
    all_stim, all_labels = np.arange(256)[None], levels.T[None].copy()
    keys, istim, ilab = interaction_design(levels)
    cells, combos = conjunction_design(levels)
    out = {}
    for rate, soa in RATES.items():
        X, seqs = epochs(cont, ev, soa)
        S = len(seqs)
        slow = rate == "6.67 Hz"
        r = {"n_sequences": S}
        for name, fold in (("loso", np.arange(S)), ("two", np.arange(S) % 2)):
            if name == "two" and not slow:
                continue
            w = np.zeros((4, fold.max() + 1, len(TIMES), 4, X.shape[3] + 1), np.float32) if slow else _none
            window = SEARCHLIGHT if name == "loso" else (0, 0)
            acc, sl = decode(X, all_stim, all_labels, 4, fold, w, neighbours, *window)
            if name == "loso":
                r["main"], r["searchlight"] = acc[0], sl.astype(np.float32)
            if slow:
                r["generalisation_" + name] = generalise(X, fold, all_labels[0], w).astype(np.float32)
        a, _ = decode(X[WINDOWS[0]:WINDOWS[1]], istim, ilab, 4, np.arange(S), _none, neighbours[:0], 0, 0)
        r["interactions"] = {(f, by, lev): a[m, q] for m, (by, lev, others) in enumerate(keys)
                             for q, f in enumerate(others)}
        r["conjunctions"], r["direct"] = decode_conjunctions(X, cells, combos)
        out[rate] = r
    return out


def analyse_similarity(cont, ev, models):
    """Spearman correlation (model, time) of the pairwise decoding accuracies with each model, by rate."""
    from scipy.stats import rankdata
    R = np.array([rankdata(m) for m in models])
    R = (R - R.mean(1, keepdims=True)) / R.std(1, keepdims=True)
    out = {}
    for rate, soa in RATES.items():
        X, seqs = epochs(cont, ev, soa)
        d = pairwise(X, (seqs % 2).astype(np.int64))
        q = rankdata(d, axis=1)
        q = (q - q.mean(1, keepdims=True)) / q.std(1, keepdims=True)
        out[rate] = dict(r=R @ q.T / R.shape[1], mean=d.mean(1), halves=np.bincount(seqs % 2))
    return out
