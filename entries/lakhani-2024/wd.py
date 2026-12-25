"""Load DANDI:001171 (Lakhani et al. 2024) and turn its raw recordings into single units.

The dandiset holds the raw 64-channel signal and a trial table per mouse, and no units. The paper sorted
spikes with Kilosort 2.5 (MATLAB, GPU) and curated the clusters by hand in Phy; neither can be repeated in a
locked CPU environment. This module replaces that step. Every parameter below is marked with its source:

  [criterion]   the claims file, which cites the paper or its code
  [paper: ...]  a passage of the paper, or a file of its code, lakhanialishah/WhiskerAnalysis at COMMIT
  [assumption]  chosen here because the paper's step cannot be run or is not described; those of the sort were
                chosen on six sessions (230120, 230822, 231122, 240221, 240407, 240509) by yield and isolation,
                and SORTS varies them
  [standard]    a choice that cannot change a result much, made the usual way
"""
import io
import multiprocessing
import os
import resource
import time
import warnings
import zlib
from collections import deque
from concurrent.futures import BrokenExecutor, ProcessPoolExecutor, ThreadPoolExecutor, as_completed

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import h5py
import numba
import numpy as np
import remfile
import requests
import urllib3
from isosplit6 import isosplit6
from scipy.io import loadmat
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import curve_fit
from scipy.signal import butter, fftconvolve, sosfiltfilt
from scipy.stats import norm

DANDISET, VERSION = "001171", "0.240917.1434"
API = "https://api.dandiarchive.org/api"
COMMIT = "c501fff08e8627cf5d6bcf09f6d238ece26852e4"
LABELS_URL = (f"https://raw.githubusercontent.com/lakhanialishah/WhiskerAnalysis/{COMMIT}/"
              "Single%20Unit%20Analysis/stim_matrices_for_each_day.mat")
FS = 24414.0625            # [paper: TDT_KS_file_conversion, KSfile_data_extraction.m]; the files say 24414.0624
NCH = 64
VELOCITIES = np.array([0, 65, 195, 326, 456, 587, 797])     # deg/s [criterion]
VOLTS = np.array([0, .1, .2, .3, .4, .5, .6])               # the trial table's `velocity`
CONDITIONS = {"cwd0_16": "P16 WT", "kwd0_16": "P16 KO", "cwd2": "P16 WT WD", "kwd2": "P16 KO WD",
              "cwd0_21": "P21 WT", "kwd0_21": "P21 KO", "cwd7": "P21 WT WD", "kwd7": "P21 KO WD"}
EVOKED, PRE = .05, 1.0     # s, evoked and spontaneous windows [criterion, VRC]
LEAD, SEG = 1.02, 1.10     # s, each trial is read from 1.02 s before onset to 0.08 s after [standard]
_session = requests.Session()
_session.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=64, max_retries=requests.adapters.Retry(
    total=6, backoff_factor=.5, status_forcelist=(500, 502, 503, 504))))


# --- reading ---------------------------------------------------------------------------------------------

def assets():
    r = _session.get(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/",
                     params={"page_size": 200, "metadata": True}, timeout=60)
    r.raise_for_status()
    return sorted(r.json()["results"], key=lambda a: a["path"])


def read_header(asset):
    """Metadata, trial table and position of the raw signal in one file (not the signal)."""
    url = [u for u in asset["metadata"]["contentUrl"] if "s3" in u][0]
    with h5py.File(remfile.File(url), "r") as f:
        d, t = f["acquisition/time_series/data"], f["intervals/trials"]
        return dict(path=asset["path"], url=url, bytes=asset["size"], samples=d.shape[0], channels=d.shape[1],
                    offset=d.id.get_offset(), dtype=str(d.dtype), unit=d.attrs["unit"],
                    conversion=float(d.attrs["conversion"]),
                    rate=float(f["acquisition/time_series/starting_time"].attrs["rate"]),
                    subject={k: f["general/subject"][k][()].decode() for k in f["general/subject"]},
                    session_start=f["session_start_time"][()].decode(),
                    reference=f["timestamps_reference_time"][()].decode(),
                    top=sorted(f["processing"]) + [k for k in f if k == "units"],
                    whisker=t["whisker_stimulated"][:].astype(int), velocity=t["velocity"][:].astype(float),
                    start=t["start_time"][:].astype(float), stop=t["stop_time"][:].astype(float))


def read_labels():
    """The per-day table of the paper's code: trial matrices of each stimulation block, condition, whiskers."""
    r = _session.get(LABELS_URL, timeout=60)
    r.raise_for_status()
    m = loadmat(io.BytesIO(r.content), squeeze_me=True, struct_as_record=False)["stim_matrices_for_each_day"]
    out = {}
    for row in m:   # columns as listed in KSfile_data_extraction.m
        blocks = {k: b for k, b in zip(("step1", "step2", "step2_2", "step3"), row[1:5]) if getattr(b, "ndim", 0) == 2}
        out[str(row[0])] = dict(blocks=blocks, all=row[5], code=row[6], condition=CONDITIONS[row[6]], bw_name=row[7],
                                bw=int(row[8]), probe=row[9], cw=int(row[10]))
    return out


def _samples(h, first, n, tries=4):
    """`n` samples of every channel from sample `first`, by byte range. The body is read in one call, as requests'
    own 10 kB pieces take most of a core at this rate."""
    b = h["offset"] + first * 2 * NCH
    for k in range(tries):
        try:
            with _session.get(h["url"], headers={"Range": f"bytes={b}-{b + n * 2 * NCH - 1}"}, timeout=60, stream=True) as r:
                r.raise_for_status()
                body = r.raw.read()
            if len(body) == n * 2 * NCH:
                return np.frombuffer(body, "<i2").reshape(n, NCH)
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout, urllib3.exceptions.HTTPError):
            if k == tries - 1:
                raise
        time.sleep(.5 * 2 ** k)
    raise OSError(f"short read of {h['path']} at byte {b}")


def segments(h, onsets, lead, length, threads=16):
    """Raw signal around each onset (s), as (trials, samples, channels) int16, streamed by byte range."""
    n = int(round(length * FS))
    with ThreadPoolExecutor(threads) as p:
        return list(p.map(lambda t: _samples(h, int(round((t - lead) * FS)), n), onsets))


# --- filter, reference, spike detection ------------------------------------------------------------------

# High-pass of get_waveforms_and_AP_times_from_phy_output.m (Butterworth, stop 100 Hz at 60 dB, pass 500 Hz at
# 1 dB, run forwards and backwards); the same signal is used for detection and for the waveforms.
_SOS = butter(5, 437., "highpass", fs=FS, output="sos").astype("f4")      # -1 dB at 500 Hz, -64 dB at 100 Hz
THRESHOLD = 5.0            # x the noise s.d., negative peaks [assumption]; Kilosort's was "spike threshold = -5"


@numba.njit(nogil=True, cache=False)
def _biquads(x, sos):
    n, c = x.shape
    for direction in range(2):
        for s in range(sos.shape[0]):
            b0, b1, b2, a1, a2 = sos[s, 0], sos[s, 1], sos[s, 2], sos[s, 4], sos[s, 5]
            z1, z2 = np.zeros(c, np.float32), np.zeros(c, np.float32)
            for k in range(n):
                i = k if direction == 0 else n - 1 - k
                for j in range(c):
                    v = x[i, j]
                    y = b0 * v + z1[j]
                    z1[j] = b1 * v - a1 * y + z2[j]
                    z2[j] = b2 * v - a2 * y
                    x[i, j] = y
    return x


def highpass(seg):
    x = seg.astype("f4")
    x -= x[:64].mean(0)
    return _biquads(x, _SOS)


@numba.njit(nogil=True, cache=False)
def _reference(x, good, clip):
    """Subtract the mean over good channels, each clipped so that spikes do not leak (a fast common reference)."""
    n, c = x.shape
    g = good.sum()
    for i in range(n):
        m = np.float32(0)
        for j in range(c):
            if good[j]:
                v = x[i, j]
                m += min(max(v, -clip[j]), clip[j])
        m /= g
        for j in range(c):
            x[i, j] = x[i, j] - m if good[j] else np.float32(0)
    return x


@numba.njit(nogil=True, cache=False)
def _detect(x, thr, first, last, dt, dc):
    """Negative peaks below -thr that are the minimum within dt samples and dc channels."""
    n, c = x.shape
    ts, cs = [], []
    for i in range(first, last):
        for j in range(c):
            v = x[i, j]
            if v < -thr[j] and v <= x[i - 1, j] and v < x[i + 1, j]:
                ok = True
                for a in range(i - dt, i + dt + 1):
                    for b in range(max(0, j - dc), min(c, j + dc + 1)):
                        if x[a, b] < v:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    ts.append(i)
                    cs.append(j)
    return np.array(ts, np.int64), np.array(cs, np.int64)


# --- clustering ------------------------------------------------------------------------------------------

BEFORE, AFTER = 24, 48     # samples of each waveform [paper: post_phy_example_script.m, wfWin]
DIMS = (3, 2, 5, 8, 12, 20)
RADIUS = 3                 # channels on each side of the peak kept for clustering, 60 um [assumption]
COSINE = .95               # least cosine between mean waveforms for a merge [assumption]
# The sort of record and the same sort with one setting changed: detection threshold (s.d.), numbers of principal
# components tried, channels on each side, least cosine for a merge. The narrower waveform is tried with the shorter
# splitting rule, to be compared with that rule on 7 channels, as the full rule takes most of the running time.
SORTS = {
    "main": (THRESHOLD, DIMS, RADIUS, COSINE),
    "detection at 6 s.d.": (6., DIMS, RADIUS, COSINE),
    "splitting on 8 components": (THRESHOLD, (8,), RADIUS, COSINE),
    "8 components, on 3 channels": (THRESHOLD, (8,), 1, COSINE),
    "merging above cosine 0.90": (THRESHOLD, DIMS, RADIUS, .90),
    "merging above cosine 0.98": (THRESHOLD, DIMS, RADIUS, .98),
}
# The main sort again, with every principal component score changed by about one part in a million at random. It
# changes no choice, so what differs between it and the main sort is what rounding alone can do. One draw, as each
# adds about ten minutes.
ROUNDING = ["rounding 1"]
RUNS = {**{k: (*v, 0) for k, v in SORTS.items()}, **{k: (*SORTS["main"], i) for i, k in enumerate(ROUNDING, 1)}}
LOWEST = min(v[0] for v in SORTS.values())


def _pca(X, n):
    """Scores of the whole numbers X on their first n principal components, meant to be the same on any processor.
    Products of whole numbers are exact in double precision whatever the order of the sums. Only the eigenvectors are rounded
    differently by different linear algebra kernels, so their sign is fixed (largest entry positive) and they are
    rounded to 1/4096, which leaves nothing of that [standard]."""
    m = X.sum(0) / len(X)
    _, V = np.linalg.eigh(X.T @ X / len(X) - m[:, None] * m)
    V = V[:, ::-1][:, :n]
    V = np.round(V * np.sign(V[np.abs(V).argmax(0), np.arange(V.shape[1])]) * 4096)
    P = X @ V
    return (P - np.round(P.sum(0) / len(P))) / 40960         # X is in 0.1 uV, the scores in uV


def _split(X, depth=0, dims=DIMS, least=40, draw=None):
    """isosplit6 on the first principal components, tried with each number in DIMS until one splits the cluster,
    and applied again inside each part until nothing splits [assumption]. `draw`: a generator that changes every
    score by about one part in a million, the size of a rounding error in single precision."""
    lab = np.zeros(len(X), int)
    if len(X) < 2 * least or depth > 8:
        return lab
    P = _pca(X, max(dims))
    if draw is not None:
        P = P * (1 + 1e-6 * draw.standard_normal(P.shape))
    for d in dims:
        l = isosplit6(P[:, :d].astype("f4"))
        ids = np.unique(l)
        if len(ids) > 1:
            break
    else:
        return lab
    c = 0
    for k in ids:
        m = l == k
        s = _split(X[m], depth + 1, dims, least, draw)
        lab[m] = s + c
        c += s.max() + 1
    return lab


def _split_all(send, sn, size, keys, name):
    """_split for each (detection threshold, dims, radius, draw) in `keys`, sent back through a pipe. The seed is the
    CRC-32 of the paper's key and `name` (session and channel), plus 1000 for the first draw."""
    out = []
    for level, dims, radius, k in keys:
        draw = np.random.default_rng(zlib.crc32(f"lakhani-2024/sort/{name}".encode()) + 1000 * k) if k else None
        X = sn[size >= level][:, :, RADIUS - radius:RADIUS + radius + 1].astype(float)       # whole numbers, 0.1 uV
        out.append(_split(X.reshape(len(X), -1), dims=dims, draw=draw).astype("i4"))
    send.send(out)
    send.close()


def _split_apart(sn, size, keys, name):
    """_split_all in a process of its own, which then ends: isosplit6 0.1.4 keeps several MB of memory at every
    call. The processes come from a fork server, which has no threads."""
    ctx = multiprocessing.get_context("forkserver")
    ctx.set_forkserver_preload(["wd"])
    receive, send = ctx.Pipe(False)
    p = ctx.Process(target=_split_all, args=(send, sn, size, keys, name))
    p.start()
    send.close()
    try:
        return receive.recv()
    except EOFError:
        raise RuntimeError("a clustering process died") from None
    finally:
        p.join()


def violations(t):
    """Percent of spikes that follow the previous one within 1 ms [paper: refractory_violation_rate.m]."""
    return (np.diff(np.sort(t)) < 1e-3).sum() / len(t) * 100


def _similar(A, B):
    """Best cosine between two mean waveforms (samples, 64 channels) over shifts of up to 4 samples, on the
    channels both were measured on."""
    ch = np.isfinite(A[0]) & np.isfinite(B[0])
    if ch.sum() < 3:
        return 0., 1.
    a, b = A[:, ch], B[:, ch]
    v = b[4:68]
    r = max((a[4 + k:68 + k] * v).sum() / np.sqrt((a[4 + k:68 + k] ** 2).sum() * (v ** 2).sum()) for k in range(-4, 5))
    return r, np.ptp(a) / np.ptp(b)


def _merge(U, cosine=COSINE):
    """Join clusters on nearby channels with one shape (cosine above `cosine`, sizes within 0.7 to 1.43) whose joint
    train keeps the refractory rule of the paper (below 1.5%) [assumption, in place of the manual merging]."""
    while True:
        best = None
        for a in range(len(U)):
            for b in range(a + 1, len(U)):
                if abs(U[a]["ch"] - U[b]["ch"]) > 2:
                    continue
                key = (id(U[a]), id(U[b]))
                r, size = _similar(U[a]["w"], U[b]["w"])
                if r > cosine and .7 < size < 1 / .7 and (best is None or r > best[0]):
                    if violations(np.r_[U[a]["t"], U[b]["t"]]) < 1.5:
                        best = (r, a, b)
        if best is None:
            return U
        _, a, b = best
        A, B = U[a], U[b]
        na, nb = len(A["t"]), len(B["t"])
        big = A if na >= nb else B
        w = np.where(np.isfinite(A["w"]) & np.isfinite(B["w"]), (A["w"] * na + B["w"] * nb) / (na + nb), big["w"])
        U = [u for k, u in enumerate(U) if k not in (a, b)]
        U.append(dict(ch=big["ch"], t=np.r_[A["t"], B["t"]], amp=np.r_[A["amp"], B["amp"]], w=w))


def missed_spikes(amp, threshold):
    """Share (%) of a Gaussian fitted to the spike amplitudes that lies below the detection threshold
    [paper: Methods, Single unit criteria, "missed spikes based on a Gaussian fit"]. 100 when the fit fails."""
    n, e = np.histogram(amp, 40, range=(threshold * .9, np.percentile(amp, 99.5) * 1.05))
    x = (e[1:] + e[:-1]) / 2
    use = x > threshold
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            (h, mu, sd), _ = curve_fit(lambda x, h, m, s: h * np.exp(-(x - m) ** 2 / (2 * s ** 2)), x[use], n[use],
                                       p0=(n.max(), np.median(amp), amp.std()), maxfev=4000)
    except (RuntimeError, ValueError, TypeError):
        return 100.
    return float(norm.cdf((threshold - mu) / abs(sd)) * 100)


def autocorrelogram(ts, bins=50):
    """Pairs of spikes of a sorted train by lag, in 1 ms bins up to `bins` ms."""
    n = np.zeros(bins, int)
    for k in range(1, len(ts)):
        d = (ts[k:] - ts[:-k]) * 1e3
        d = d[d < bins]
        if not len(d):
            break
        n += np.bincount(d.astype(int), minlength=bins)[:bins]
    return n


def coincidences(units, reach=6, window=5e-4, least=.2):
    """For each unit, the units up to `reach` channels away that share more than `least` of the smaller train's
    spikes within `window` s, as (index, share): a sign that one cell was found twice."""
    out = [[] for _ in units]
    for a in range(len(units)):
        for b in range(a + 1, len(units)):
            if abs(units[a]["ch"] - units[b]["ch"]) > reach:
                continue
            x, y = sorted((units[a]["ts"], units[b]["ts"]), key=len)
            k = np.searchsorted(y, x)
            near = np.minimum(np.abs(x - y[np.minimum(k, len(y) - 1)]), np.abs(x - y[np.maximum(k - 1, 0)]))
            share = float((near < window).mean())
            if share > least:
                out[a].append((b, share))
                out[b].append((a, share))
    return out


def sort_session(job):
    """Stream every deflection of every stimulation block of one session, detect and cluster its spikes, and return
    each cluster's measures and its spike counts per trial, for each entry of RUNS (or those named in job["runs"]). `job` holds the header, the
    trial onsets on the recording's clock, which of them are step 3 trials, and the channels to leave out."""
    t0 = time.time()
    h, onsets, step3, bad = job["header"], np.asarray(job["onsets"], float), job["step3"], job["bad"]
    runs = {k: RUNS[k] for k in job.get("runs", RUNS)}
    good = np.ones(NCH, bool)
    good[bad] = False
    n = int(round(SEG * FS))
    # noise level from 40 trials spread over the session
    few = [highpass(s) for s in segments(h, np.sort(onsets)[:: max(1, len(onsets) // 40)], LEAD, SEG)]
    mad0 = np.median([np.median(np.abs(x[::5]), 0) for x in few], 0) / .6745
    good &= (mad0 < 2.5 * np.median(mad0[good])) & (mad0 > .3 * np.median(mad0[good]))
    clip = (4 * mad0).astype("f4")
    few = [_reference(x, good, clip) for x in few]
    noise = np.median([np.median(np.abs(x[::5]), 0) for x in few], 0) / .6745
    del few
    low = np.where(good, LOWEST * noise, np.inf).astype("f4")
    first, last = int((LEAD - 1.) * FS) - 60, n - 100
    first = max(first, 60)
    pad = np.arange(-BEFORE, AFTER)

    def get(k):
        x = _reference(highpass(_samples(h, int(round((onsets[k] - LEAD) * FS)), n)), good, clip)
        ts, cs = _detect(x, low, first, last, 5, 2)
        cc = np.clip(cs[:, None] + np.arange(-RADIUS, RADIUS + 1), 0, NCH - 1)
        size = -x[ts, cs] / noise[cs]            # peak in s.d. of the noise
        w = np.round(x[(ts[:, None] + pad)[:, :, None], cc[:, None, :]] * 10).astype("i2")
        order = np.argsort(cs, kind="stable")    # by channel, so that each channel is a slice
        return onsets[k] + ts[order] / FS - LEAD, size[order], w[order], np.searchsorted(cs[order], np.arange(NCH + 1))

    parts = []
    with ThreadPoolExecutor(job.get("threads", 10)) as pool:
        waiting, k = deque(), 0
        while k < len(onsets) or waiting:
            while k < len(onsets) and len(waiting) < 24:
                waiting.append(pool.submit(get, k))
                k += 1
            parts.append(waiting.popleft().result())
    t_read = time.time() - t0
    spikes = int(sum((p[1] >= THRESHOLD).sum() for p in parts))

    split = {(*v[:3], v[4]): [] for v in runs.values()}
    for c in np.flatnonzero(good):
        t, size, sn = (np.concatenate([p[j][p[3][c]:p[3][c + 1]] for p in parts]) for j in range(3))
        keys = [k for k in split if (size >= k[0]).sum() >= 60]
        labels = _split_apart(sn[:, BEFORE - 12:BEFORE + 24], size, keys, f"{job['id']}/{c}") if keys else []
        for key, lab in zip(keys, labels):
            m, U = np.flatnonzero(size >= key[0]), split[key]
            for u in range(lab.max() + 1):
                q = m[lab == u]
                w = np.full((BEFORE + AFTER, NCH), np.nan, "f4")
                for j in range(-RADIUS, RADIUS + 1):
                    if 0 <= c + j < NCH:
                        w[:, c + j] = sn[q, :, j + RADIUS].mean(0) / 10
                U.append(dict(ch=int(c), t=t[q], amp=-sn[q, BEFORE, RADIUS] / 10., w=w))
    del parts

    a = np.searchsorted
    seconds = len(onsets) * SEG
    edges = np.arange(onsets.min() - 1, onsets.max() + 1, 100.)                           # 100 s bins [criterion]
    read = np.histogram(onsets, edges)[0] * SEG
    out, raw = {}, {}
    for name, (level, dims, radius, cosine, draw) in runs.items():
        U = split[level, dims, radius, draw]
        raw[name], U, rows = len(U), _merge(U, cosine), []
        for u in U:
            ts = np.sort(u["t"])
            count = lambda lo, hi: (a(ts, onsets + hi) - a(ts, onsets + lo)).astype("i2")
            pre = count(-PRE, 0)
            w = u["w"][:, u["ch"]]
            trough = int(np.argmin(w))
            t2p = (np.argmax(w[trough + 1:]) + 1) / FS * 1e3 if trough < len(w) - 2 else np.nan    # post_phy_example_script.m
            rate = np.histogram(ts, edges)[0][read > 20] / read[read > 20]
            rows.append(dict(session=job["id"], ch=u["ch"], n=len(ts), rate=len(ts) / seconds, t2p=t2p,
                             ptp=float(np.ptp(w)), snr=float(np.ptp(w) / noise[u["ch"]]), viol=violations(ts),
                             unstable=float((rate < .2 * (len(ts) / seconds)).mean() * 100),
                             missed=missed_spikes(u["amp"], level * noise[u["ch"]]), small=float((u["amp"] < 11).mean() * 100),
                             wave=w, spont=float(pre.mean()), spont3=float(pre[step3].mean()) if step3.any() else np.nan,
                             pre=pre[step3], pre50=count(-EVOKED, 0)[step3], ev=count(0, EVOKED)[step3], ts=ts))
        for r, same in zip(rows, coincidences(rows)):
            r["same"] = same
            if name == "main":
                r["acg"] = autocorrelogram(r["ts"])
        for r in rows:
            del r["ts"]
        out[name] = rows
    return dict(id=job["id"], units=out, spikes=spikes, clusters=raw, good=good, noise=noise, read_s=t_read,
                peak_mb=_peak_mb(), seconds=time.time() - t0)


def _peak_mb():
    """Peak memory of this process. (ru_maxrss starts from the parent's value in a spawned process.)"""
    try:
        with open("/proc/self/status") as f:
            return next(int(l.split()[1]) for l in f if l.startswith("VmHWM")) / 1024
    except (OSError, StopIteration):
        return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024


def _report_faults():
    import faulthandler
    faulthandler.enable()


def sort_all(jobs, workers=5, rounds=3):
    """Sort the sessions a few at a time, each in a fresh process, and print one line for each. When a worker
    process dies, the sessions not yet done are run again in a new pool, and the retry is printed; the sort of record
    has no random step and is written so that rounding does not matter (tested with `sort_as_on`), so neither does
    the round."""
    done, t0 = {}, time.time()
    for k in range(rounds):
        todo = [j for j in jobs if j["id"] not in done]
        if not todo:
            break
        if k:
            print(f"round {k + 1}: a worker died; {len(todo)} sessions to run", flush=True)
        with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn"), max_tasks_per_child=1,
                                 initializer=_report_faults) as pool:
            waiting = [pool.submit(sort_session, j) for j in todo]
            for f in as_completed(waiting):
                if f.exception() is not None:
                    if isinstance(f.exception(), BrokenExecutor):
                        continue
                    raise f.exception()
                r = f.result()
                done[r["id"]] = r
                print(f"{r['id']} {len(r['units']['main']):4d} clusters {r['spikes']:7d} spikes, read {r['read_s']:3.0f} s, "
                      f"total {r['seconds']:3.0f} s, {r['peak_mb']:5.0f} MB; elapsed {(time.time() - t0) / 60:5.1f} min",
                      flush=True)
    missing = [j["id"] for j in jobs if j["id"] not in done]
    if missing:
        raise RuntimeError(f"sessions not sorted after {rounds} rounds: {missing}")
    return {j["id"]: done[j["id"]] for j in jobs}


OLD_PROCESSOR = dict(NUMBA_CPU_NAME="nehalem", NUMBA_CPU_FEATURES="", OPENBLAS_CORETYPE="Nehalem")


def sort_as_on(job, processor=OLD_PROCESSOR):
    """sort_session in a new process whose compiled code and linear algebra are those of another processor (by
    default one of 2008, without the wide and fused instructions that round differently)."""
    before = {k: os.environ.get(k) for k in processor}
    os.environ.update(processor)
    try:
        with ProcessPoolExecutor(1, mp_context=multiprocessing.get_context("spawn")) as pool:
            return pool.submit(sort_session, job).result()
    finally:
        for k, v in before.items():
            os.environ.pop(k) if v is None else os.environ.update({k: v})


# --- clock of the trial table ----------------------------------------------------------------------------

_BAND = butter(3, [500, 5000], "bandpass", fs=FS, output="sos")


def multiunit(segs, channels=slice(11, 62, 3)):
    """Threshold crossings (-4 s.d.) summed over a third of the channels, per sample and trial."""
    x = np.stack(segs)[:, :, channels].astype("f4")
    y = sosfiltfilt(_BAND, x - np.median(x, 2, keepdims=True), axis=1)
    s = np.median(np.abs(y), (0, 1)) / .6745
    return ((y < -4 * s) & (np.roll(y, 1, 1) >= -4 * s)).sum(2)


def psth(h, onsets, bin_s=.002, lead=.05, length=.15):
    onsets = np.asarray(onsets, float)
    onsets = onsets[(onsets > 1) & (onsets < h["samples"] / FS - 1)]
    if len(onsets) < 5:
        return None, None, len(onsets)
    e = multiunit(segments(h, onsets, lead, length)).sum(0)
    t = np.arange(e.size) / FS - lead
    bins = np.arange(-.04, .0901, bin_s)
    return bins[:-1] + bin_s / 2, np.histogram(t, bins, weights=e)[0] / len(onsets) / bin_s, len(onsets)


def response_ratio(h, onsets):
    """Multiunit rate 10 to 40 ms after onset over the rate in the 40 ms before it."""
    t, r, n = psth(h, onsets)
    if n < 5:
        return np.nan, n
    return r[(t > .01) & (t < .04)].mean() / max(r[t < 0].mean(), 1e-9), n


def strong_trials(block, bw, most=24):
    """Up to `most` trials of a block with the recording's best whisker at 326 deg/s or faster."""
    k = np.flatnonzero((block[:, 0] == bw) & (block[:, 1] > .29))
    return k[np.linspace(0, len(k) - 1, min(most, len(k))).astype(int)] if len(k) else k


def find_shift(h, block, bw, windows=((1500, 160), (3000, 160))):
    """Offset (s) to add to a block's onsets, from the match between multiunit activity in two stretches of the
    recording and the response expected from the trial sequence (stronger for faster deflections and for the best
    whisker). Returns the offset, its score, and the best score more than 1 s away, in s.d. over offsets."""
    onset = block[:, 2].astype(float)
    weight = np.where(block[:, 1] > .05, block[:, 1], 0) * (1 + 2 * (block[:, 0] == bw))
    end, step = h["samples"] / FS, .005
    grid = np.arange(-onset.max() + 200, end, step)
    total = np.zeros(len(grid))
    for start, length in windows:
        k = np.arange(length // 2)
        e = multiunit(segments(h, start + 2. * k, .02, 2.04))
        tt = np.arange(e.shape[1]) / FS - .02
        r = np.concatenate([np.histogram(tt, np.arange(401) * step, weights=q)[0] for q in e]).astype(float)
        r = gaussian_filter1d(np.minimum(r, np.percentile(r, 99.5)), 1)
        r -= r.mean()
        # expected response on the block's own clock, 15 to 35 ms after each onset, padded on both sides
        zero = onset.min() - end
        model = np.zeros(int((onset.max() + end - zero) / step))
        for a, w in zip(onset, weight):
            i = int(round((a + .015 - zero) / step))
            model[i:i + 4] += w
        c = fftconvolve(model, r[::-1], "valid")          # c[i]: window starts at zero + i * step on the block's clock
        total += np.interp(grid, (start - zero - np.arange(len(c)) * step)[::-1], c[::-1], left=0, right=0)
    fits = (onset.min() + grid > 0) & (onset.max() + grid < end)
    total[~fits] = np.nan
    z = (total - np.nanmean(total)) / np.nanstd(total)
    i = int(np.nanargmax(z))
    return grid[i], z[i], np.nanmax(np.where(np.abs(grid - grid[i]) > 1, z, np.nan))


def refine_shift(h, block, bw, shift, reference_onsets):
    """Adjust the offset, by at most 20 ms, so that the response has the latency of a block whose clock is right."""
    t, ref, _ = psth(h, reference_onsets, .001)
    _, now, _ = psth(h, block[strong_trials(block, bw, 50), 2] + shift, .001)
    a, b = (gaussian_filter1d(v, 1.5) for v in (ref, now))
    lags = np.arange(-20, 21)
    r = [np.corrcoef(a[25:-25], np.roll(b, -l)[25:-25])[0, 1] for l in lags]
    return shift + lags[int(np.argmax(r))] * 1e-3, max(r)


# --- layers ----------------------------------------------------------------------------------------------

_LOW = butter(3, 300, fs=FS, output="sos")


def evoked_lfp(h, onsets):
    """Mean response of the raw signal to the given trials, below 300 Hz, at 1 kHz from -5 to 50 ms, and channels."""
    x = np.stack(segments(h, onsets, .03, .10)).astype("f4").mean(0)
    y = sosfiltfilt(_LOW, x, axis=0)
    y = y - y[int(.01 * FS):int(.03 * FS)].mean(0)
    at = ((np.arange(-5, 50) * 1e-3 + .03) * FS).astype(int)
    return y[at]


# post_phy_example_script.m and csd_example_script.m list the channels left out on 240705 (37 to 42, 56, 57). A run
# of six dead channels defeats the test below, which finds the same region dead on the two recordings before it.
KNOWN_DEAD = {i: np.array([36, 37, 38, 39, 40, 41, 55, 56]) for i in ("240629", "240630", "240705")}


def dead_channels(lfp, session=None):
    """Channels whose evoked potential departs from the line between the nearest working channels on each side by
    more than 6% of the largest response (more over wider gaps, as the profile curves). The worst goes first and
    the rest are judged again without it [assumption]; the code leaves out channels by a hand-made list."""
    if session in KNOWN_DEAD:
        return KNOWN_DEAD[session]
    good, size = np.ones(NCH, bool), np.ptp(lfp)
    while True:
        g = np.flatnonzero(good)
        a, c, b = g[:-2], g[1:-1], g[2:]
        f = (c - a) / (b - a)
        err = np.abs(lfp[:, c] - lfp[:, a] * (1 - f) - lfp[:, b] * f).max(0) / size / (((c - a) * (b - c)) * .06)
        if err.max() < 1:
            return np.flatnonzero(~good)
        good[c[err.argmax()]] = False


def source_density(lfp, bad, radius=500.):
    """Delta-source inverse CSD [paper: Methods, Current source density; csd.m] of the evoked potential, dead
    channels interpolated and the depth profile smoothed (1.5 channels). Sinks are negative. (channels, ms).
    csd.m sets the source radius to 21.65 um, one channel spacing, at which the inverse is close to the potential
    itself; 500 um, of the order of a barrel column's activity, is used here [assumption]."""
    g = np.setdiff1d(np.arange(NCH), bad)
    s = gaussian_filter1d(np.array([np.interp(np.arange(NCH), g, r[g]) for r in lfp]), 1.5, axis=1)
    d = np.abs(np.subtract.outer(np.arange(NCH), np.arange(NCH)))
    F = 20. ** 2 / (2 * .3) * (np.sqrt(d ** 2 + (radius / 20) ** 2) - d)
    return np.linalg.solve(F, s.T)


def early_profile(csd):
    """Depth profile of the source density over the first 10 ms of the response, scaled to unit norm. The response
    starts when the density summed over depth first passes 25% of its largest value. (profile, start in ms)."""
    csd = np.where((np.arange(NCH) >= 4)[:, None] & (np.arange(NCH) < NCH - 4)[:, None], csd, 0)     # not the ends
    size = np.abs(csd).sum(0)
    size = size - size[:10].mean()
    start = int(np.argmax(size[10:] > .25 * size[10:].max())) + 10
    p = csd[:, start:start + 10].mean(1)
    return p / np.linalg.norm(p), start - 5


def layer_boundaries(csds, reach=14):
    """The L4 to L5a boundary of every recording, as a channel (0 at the surface end), from the "sharp change
    between current sink (L4) and current source (L5a)" [paper: Methods, Current source density]. The paper read it
    by eye and does not publish it. Here [assumption] the early depth profiles are aligned to their mean by a shift
    of up to `reach` channels, the change of sign below the L4 sink is read once on the mean profile, and moved
    back by each recording's shift. `own` is the change of sign nearest to that in the recording's own profile."""
    ids = list(csds)
    P = np.array([early_profile(csds[i])[0] for i in ids])
    x = np.arange(NCH)
    moved = lambda p, k: np.interp(x + k, x, p, left=0, right=0)
    mean, shift = P.mean(0), np.zeros(len(ids), int)
    for _ in range(30):
        fit = np.array([[np.dot(moved(p, k), mean) / (np.linalg.norm(moved(p, k)) + 1e-9)
                         for k in range(-reach, reach + 1)] for p in P])
        new = fit.argmax(1) - reach
        new = new - int(round(np.median(new)))
        mean = np.mean([moved(p, k) for p, k in zip(P, new)], 0)
        mean /= np.linalg.norm(mean)
        if (new == shift).all():
            break
        shift = new
    cross = lambda p: np.array([c + p[c] / (p[c] - p[c + 1]) for c in range(NCH - 1) if p[c] < 0 <= p[c + 1]])
    sink = 16 + int(np.argmin(mean[16:36]))
    edge = min(c for c in cross(mean) if c > sink)
    out = {}
    for i, p, k in zip(ids, P, shift):
        own = cross(p)
        out[i] = dict(boundary=float(edge + k), shift=int(k), match=float(np.dot(moved(p, k), mean) / np.linalg.norm(moved(p, k))),
                      own=float(own[np.argmin(np.abs(own - edge - k))]) if len(own) else np.nan)
    return out, mean, sink, edge
