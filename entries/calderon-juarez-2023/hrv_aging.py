"""Loading, RR series, HRV indices, recurrence plots and GWR surrogates for Autonomic Aging.

Dataset: PhysioNet autonomic-aging-cardiovascular, version 1.0.0, doi:10.13026/2hsy-t491.
Paper: Calderon-Juarez, Gonzalez-Gomez, Echeverria & Lerma (2023), Scientific Reports,
doi:10.1038/s41598-023-40385-1 ("the paper"). Its claims are in claims/calderon-juarez-2023.yaml
("the criteria"). Files are streamed into memory; nothing is written to disk.

Where the parameters come from
------------------------------
Segment (Methods, Study design): the last 5 min of the recording; when it is not clean, the clean
5-min segment nearest to the end; no such segment, no subject.

R waves and clean segments, an ASSUMPTION (the paper used Kubios HRV premium and two observers, and
gives no rule). It was fixed on the paper's counts of excluded and corrected recordings alone,
before any index or test was computed.
- First ECG channel of the record. Energy of the 8-30 Hz band (after a 20 ms running mean, which
  removes 50 Hz) above 0.2 of the local maximum; a peak within 400 ms of a beat with less than
  half its energy is a T wave; the R time is the extremum of the 1-40 Hz signal, at 1000 Hz.
- A beat is abnormal when its QRS correlates below 0.8 with the record's median QRS; when its RR is
  below 300 ms, above 2500 ms, above 1.8 or below 0.5 of the running median of 11 beats; or when it
  is premature: (i) below 0.75 of the median and of the previous RR, the next RR more than 1.4 times
  as long, or (ii) below 0.9 of the median and the next above 1.05 of it, with both changes larger
  than the adaptive threshold of Lipponen & Tarvainen (2019), the method of the beat correction in
  Kubios (5.2 quartile deviations over 91 beats).
- A segment is clean when no beat is abnormal (searched from the end in steps of 5 s). When a
  recording has none, the latest segment with at most 1.24% abnormal beats is used, and those RR
  values are interpolated: 1.24% is the largest share the paper corrected (Methods, ECG
  processing). Linear interpolation, as in the authors' earlier study (reference 14).

Reference 14 is Calderon-Juarez et al. (2022), Frontiers in Physiology,
doi:10.3389/fphys.2022.807250, which the paper cites for its embedding and its surrogates.

Linear indices (Methods, HRV linear indices): 3 Hz resampling, Hamming window of 300 points, 50%
overlap, mean power in 0.04-0.15 and 0.15-0.4 Hz. Cubic spline, mean removed per window: standard
choices named in the criterion of table2-age-main-effect.

Recurrence plots (criterion of fig4-lam-higher-older): fixed amount of neighbours, density 0.07, delay
at the first local minimum of the mutual information (10 bins), dimension where false nearest
neighbours first reach 0 (up to 10; criterion 15), lines of 2 points or more, Theiler window 1
(the main diagonal is left out). Reference 14 states a Theiler window equal to the delay and the "FAN
norm", and calls the Euclidean norm "probably" the most common, without saying which distance ranks
the neighbours; that window and the maximum norm are run as variants. ASSUMPTIONS: delays up to 30 are searched, and the delay of the
smallest value is used when there is no local minimum; vertical lines run along j at fixed i (the criterion; the other
axis is a variant); the number of neighbours is round(0.07 N) and counts the point itself; ties go to the lower index.

Surrogates (Supplement; criterion of fig5-fewer-nonlinear-older). What the paper leaves open is taken
from Keylock (2010), Nonlin. Processes Geophys. 17, 615-632, doi:10.5194/npg-17-615-2010, its
reference for GWR, section 3.1:
- rho is the fraction of the energy of all wavelet coefficients that the pinned ones hold, the
  largest first, the smallest number that reaches it;
- a full decomposition, floor(log2 N) levels, the approximation coefficients kept;
- pinned values are put back at each rank-order step of the IAAFT;
- "a Daubechies (1993) least-asymmetric wavelet with 16 vanishing moments", centre frequency 0.6774.
  That is the filter of 32 taps (sym16): PyWavelets gives it 16 vanishing moments and a centre
  frequency of 0.6774, and 8 and 0.6667 to the one of 16 taps (sym8), which is a variant. That the
  paper used Keylock's wavelet is an ASSUMPTION.
- IAAFT stops when an iteration changes no value ("does not suffer further modifications",
  Supplement), or after 1000; for the 3 Hz series, which are three times as long, after 100, where
  the remaining changes are small (surrogate_variants.ipynb shows the spectrum error). Circular
  boundaries, the standard MODWT.
- The 3 Hz series and PWIAAFT, which decide no outcome, run IAAFT in single precision to save time.
"""
from __future__ import annotations

import hashlib
import io
import os
import re
import time
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

import numba as nb
import numpy as np
import pandas as pd
import pywt
import requests
from scipy import stats
from scipy.fft import fft, ifft, irfft, rfft
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.ndimage import median_filter, uniform_filter1d
from scipy.signal import butter, find_peaks, sosfiltfilt

SLUG, VERSION = "autonomic-aging-cardiovascular", "1.0.0"
URL = f"https://physionet.org/files/{SLUG}/{VERSION}/"
SUMS_SHA256 = "e28d7b0dec258039a7ffebebe91189c2e2f0b6197add0b97b63428ef48ba85ca"
FS = 1000
SEGMENT = 300 * FS
MAX_CORRECTED = 0.0124
GROUPS = ["18-29", "30-39", "40-49", "50-59", "60-69", "70+"]
WORKERS = os.cpu_count() or 1

_sessions = {}


def fetch(path):
    """Bytes of one file of the pinned version; a failed request raises."""
    session = _sessions.setdefault(os.getpid(), requests.Session())      # never one inherited by a fork
    for attempt in range(5):
        try:
            r = session.get(URL + path, timeout=120)
            if r.status_code < 500:
                break
        except (requests.ConnectionError, requests.Timeout, requests.exceptions.ChunkedEncodingError):
            if attempt == 4:
                raise
        time.sleep(2 ** attempt)
    r.raise_for_status()
    return r.content


def checksums():
    raw = fetch("SHA256SUMS.txt")
    if hashlib.sha256(raw).hexdigest() != SUMS_SHA256:
        raise ValueError("SHA256SUMS.txt differs from the pinned one")
    return {p: s for s, p in (line.split() for line in raw.decode().splitlines())}


def fetch_checked(path, sums):
    raw = fetch(path)
    if hashlib.sha256(raw).hexdigest() != sums[path]:
        raise ValueError(f"checksum mismatch: {path}")
    return raw


def subjects(sums):
    """subject-info.csv with the paper's six age groups (codes from the project's page)."""
    d = pd.read_csv(io.BytesIO(fetch_checked("subject-info.csv", sums)), dtype={"ID": str}).set_index("ID")
    d["group"] = pd.cut(d.Age_group, [0, 3, 5, 7, 9, 11, 15], labels=GROUPS)
    d["sex"] = d.Sex.map({0: "male", 1: "female"})
    return d


def compile_kernels():
    """Compile the numba functions once, so that the worker processes inherit them."""
    x = np.sin(np.arange(60.0) ** 1.5)
    embed(x), det_lam(x, 2, 1)


def pmap(f, items, chunksize=4):
    with ProcessPoolExecutor(WORKERS, mp_context=get_context("fork")) as ex:
        return list(ex.map(f, items, chunksize=chunksize))


# ---------------------------------------------------------------- recordings and R waves

def parse_header(text):
    lines = [l for l in text.strip().splitlines() if not l.startswith("#")]
    first = lines[0].split()
    ch = []
    for l in lines[1:]:
        p = l.split(None, 8)
        gain, base, unit = re.match(r"([\d.eE+-]+)\((-?\d+)\)/(\S+)", p[2]).groups()
        ch.append(dict(fmt=p[1], gain=float(gain), base=int(base), unit=unit, name=p[8].strip()))
    return dict(fs=float(first[2]), n=int(first[3]), channels=ch)


def r_waves(x):
    """R times (samples) and the correlation of each QRS with the record's median QRS."""
    x = x - np.median(x)
    y = uniform_filter1d(x[:len(x) // 4 * 4].reshape(-1, 4).mean(1), 5)      # 250 Hz, no 50 Hz
    b = sosfiltfilt(butter(2, [8, 30], "band", fs=FS / 4, output="sos"), y)
    e = uniform_filter1d(b * b, 20)
    n = len(e) // 500
    local = median_filter(e[:n * 500].reshape(n, 500).max(1), 15, mode="nearest")
    thr = 0.2 * np.interp(np.arange(len(e)), np.arange(n) * 500 + 250, local)
    p, _ = find_peaks(e, distance=62)
    keep = []
    for q in p[e[p] > thr[p]]:
        if keep and q - keep[-1] < 100 and e[q] < 0.5 * e[keep[-1]]:
            continue
        keep.append(q)
    f = sosfiltfilt(butter(2, [1, 40], "band", fs=FS, output="sos"), uniform_filter1d(x, 20))
    p = np.array(keep, int) * 4 + 2
    p = p[(p > 300) & (p < len(x) - 300)]
    w = f[p[:, None] + np.arange(-80, 81)]
    med = np.median(w, 0)
    sign = 1 if med.max() >= -0.8 * med.min() else -1
    r = np.unique(p - 80 + np.argmax(sign * w, 1))
    w = f[r[:, None] + np.arange(-60, 61)]
    w = w - w.mean(1, keepdims=True)
    med = np.median(w, 0)
    corr = (w @ med) / (np.sqrt((w ** 2).sum(1) * (med ** 2).sum()) + 1e-12)
    return r, corr


def abnormal(r, corr, short=.75, rebound=1.4, min_corr=.8, low=.9, high=1.05):
    """RR (ms) and which of them are abnormal, by the rule in the module's docstring."""
    rr = np.diff(r).astype(float)
    roll = dict(center=True, min_periods=1)
    med = pd.Series(rr).rolling(11, **roll).median().values
    prev, nxt = np.r_[rr[0], rr[:-1]], np.r_[rr[1:], rr[-1]]
    d = np.diff(rr)
    a = pd.Series(np.abs(np.r_[0, d])).rolling(91, **roll)
    t = 5.2 * (a.quantile(.75) - a.quantile(.25)).values / 2
    premature = (rr < short * med) & (rr < short * prev) & (nxt > rebound * rr)
    premature |= (np.r_[0, d] < -t) & (np.r_[d, 0] > t) & (rr < low * med) & (nxt > high * med)
    gap = (rr < 300) | (rr > 2500) | (rr > 1.8 * med) | (rr < .5 * med)
    shape = (corr[1:] < min_corr) | (corr[:-1] < min_corr)
    return rr, premature | gap | shape


def segment(r, corr, n, **rule):
    """The 5-min segment the rule picks: dict(end, beats, corrected, rr, t), or None."""
    if len(r) < 100:
        return None
    rr, bad = abnormal(r, corr, **rule)
    start, stop = r[:-1], r[1:]
    best = None
    for end in range(n, SEGMENT - 1, -5 * FS):
        k = (start >= end - SEGMENT) & (stop <= end)
        if k.sum() < 100 or stop[k][-1] - start[k][0] < SEGMENT - 5 * FS:
            continue
        b = int(bad[k].sum())
        if b == 0 or (best is None and b <= MAX_CORRECTED * k.sum()):
            x, xb, i = rr[k].copy(), bad[k], np.arange(k.sum())
            x[xb] = np.interp(i[xb], i[~xb], x[~xb])
            best_now = dict(end=end, beats=int(k.sum()), corrected=b, rr=x, t=stop[k] / FS)
            if b == 0:
                return best_now
            best = best_now
    return best


def pulse_count(p, seg):
    """Beats in the blood pressure signal between the segment's first and last R wave."""
    a, b = int((seg["t"][0]) * FS), int(seg["t"][-1] * FS)
    y = p[a:b][:(b - a) // 10 * 10].reshape(-1, 10).mean(1)                  # 100 Hz
    y = sosfiltfilt(butter(2, [.5, 8], "band", fs=100, output="sos"), y)
    s = uniform_filter1d(np.maximum(np.gradient(y), 0) ** 2, 12)
    q, _ = find_peaks(s, distance=35, height=.15 * np.percentile(s, 95))
    return len(q)


RULES = {"main": {}, "without the adaptive rule": dict(low=0.), "looser premature beats": dict(low=.85, high=1.08),
         "stricter premature beats and QRS": dict(short=.8, rebound=1.25, min_corr=.9)}


def _record(job):
    rec, sums = job
    out = dict(ID=rec, header=parse_header(fetch_checked(rec + ".hea", sums).decode()))
    if rec + ".dat" not in sums:
        return dict(out, status="no signal file", segments={})
    raw = np.frombuffer(fetch_checked(rec + ".dat", sums), "<i2").reshape(-1, len(out["header"]["channels"]))
    c = out["header"]["channels"][0]
    x = (raw[:, 0].astype(float) - c["base"]) / c["gain"]
    r, corr = r_waves(x)
    segs = {k: segment(r, corr, len(x), **v) for k, v in RULES.items()}
    out.update(samples=len(x), ecg_mv=np.percentile(x, [1, 50, 99]), invalid=float((raw[:, 0] == -32768).mean()),
               r=r, segments=segs, status="ok" if segs["main"] else "no clean 5 min")
    if segs["main"]:
        out["pulses"] = pulse_count(raw[:, -1].astype(float), segs["main"])
        if len(out["header"]["channels"]) == 3:                    # a second ECG channel: a check of R waves
            c, m = out["header"]["channels"][1], segs["main"]
            r2, _ = r_waves((raw[:, 1].astype(float) - c["base"]) / c["gain"])
            k = r[(r > m["end"] - SEGMENT) & (r <= m["end"])]
            k2 = r2[(r2 > m["end"] - SEGMENT) & (r2 <= m["end"])]
            near = lambda a, b: float(np.mean([np.abs(b - q).min() <= 100 for q in a])) if len(a) and len(b) else 0.0
            out["ecg2"] = near(k, r2), near(k2, r)
    return out


def shared_recordings(records, n=8):
    """Pairs of records with runs of n identical successive RR intervals: number of shared runs and
    the offset (ms) of the first record's clock against the second's."""
    seen, pairs = {}, {}
    for i, o in records.items():
        if "r" not in o:
            continue
        rr = np.diff(o["r"])
        for a in range(len(rr) - n + 1):
            j, b = seen.setdefault(tuple(rr[a:a + n]), (i, a))
            if j != i:
                pairs.setdefault((j, i), []).append(int(records[j]["r"][b] - o["r"][a]))
    return {k: (len(v), int(np.median(v))) for k, v in pairs.items()}


def load_all(sums, ids):
    needed = {p: s for p, s in sums.items() if p.endswith((".hea", ".dat"))}
    small = [(i, {p: needed[p] for p in (i + ".hea", i + ".dat") if p in needed}) for i in ids]
    return {o["ID"]: o for o in pmap(_record, small)}


DUPLICATES = ["0093", "0467"]                 # the shorter record of each pair; the longer one contains it
IRREGULAR = ["0505", "0686"]                  # kept by the rule, 0505 irregular, 0686 early beats throughout (see the notebook)


def select(info, records, rule="main"):
    """Subjects with a stated age and sex and a segment under the rule, each recording once, and their
    RR series as {ID: (rr, t)}."""
    d = info[info.group.notna() & info.sex.notna() & ~info.index.isin(DUPLICATES)]
    segs = {i: records[i]["segments"].get(rule) for i in d.index}
    d = d[[segs[i] is not None for i in d.index]].copy()
    return d, {i: (segs[i]["rr"], segs[i]["t"]) for i in d.index}


# ---------------------------------------------------------------- linear indices

def resample3(rr, t):
    """The RR series at 3 Hz, by cubic spline over the beat times."""
    return CubicSpline(t, rr)(np.arange(t[0], t[-1], 1 / 3))


def linear_indices(rr, t):
    y = resample3(rr, t)
    w = np.hamming(300)
    P = np.mean([np.abs(rfft((y[s:s + 300] - y[s:s + 300].mean()) * w)) ** 2
                 for s in range(0, len(y) - 299, 150)], 0)
    f = np.arange(151) * 3 / 300
    lf, hf = (f >= .04) & (f < .15), (f >= .15) & (f < .4)
    return dict(HR=60000 / rr.mean(), SDNN=rr.std(ddof=1), RMSSD=np.sqrt(np.mean(np.diff(rr) ** 2)),
                LFHF=P[lf].mean() / P[hf].mean())


# ---------------------------------------------------------------- embedding and recurrence plots

@nb.njit
def mi_delay(x, bins=10, maxlag=30):
    """First local minimum of the mutual information, and whether there was one."""
    n = len(x)
    lo = x.min()
    w = (x.max() - lo) / bins
    q = np.empty(n, np.int64)
    for i in range(n):
        q[i] = min(int((x[i] - lo) / w), bins - 1)
    info = np.empty(maxlag + 2)
    for lag in range(maxlag + 2):
        P = np.zeros((bins, bins))
        for i in range(n - lag):
            P[q[i], q[i + lag]] += 1
        P /= n - lag
        a, b = np.zeros(bins), np.zeros(bins)
        for i in range(bins):
            for j in range(bins):
                a[i] += P[i, j]
                b[j] += P[i, j]
        s = 0.0
        for i in range(bins):
            for j in range(bins):
                if P[i, j] > 0:
                    s += P[i, j] * np.log(P[i, j] / (a[i] * b[j]))
        info[lag] = s
    for lag in range(1, maxlag + 1):
        if info[lag] < info[lag - 1] and info[lag] <= info[lag + 1]:
            return lag, True
    return 1 + int(np.argmin(info[1:maxlag + 1])), False


@nb.njit
def fnn_dim(x, tau, rtol=15.0, maxdim=10):
    """First dimension without false nearest neighbours; else the one with fewest, and its share."""
    n = len(x)
    best, fewest = 1, 2.0
    D = np.zeros((n, n))
    for m in range(1, maxdim + 1):
        M = n - m * tau
        if M < 20:
            break
        s = (m - 1) * tau
        for i in range(n - s):
            for j in range(i):
                d = x[i + s] - x[j + s]
                D[i, j] += d * d
                D[j, i] = D[i, j]
        c = 0
        for i in range(M):
            k, v = -1, np.inf
            for j in range(M):
                if j != i and D[i, j] < v:
                    v = D[i, j]
                    k = j
            if abs(x[i + m * tau] - x[k + m * tau]) > rtol * np.sqrt(v):
                c += 1
        if c == 0:
            return m, 0.0
        if c / M < fewest:
            fewest = c / M
            best = m
    return best, fewest


@nb.njit
def _distances(x, m, tau, maxnorm, D):
    """Distances between all embedded points (squared for the Euclidean norm), written into D."""
    N = len(D)
    D[:] = 0
    for a in range(m):
        s = a * tau
        for i in range(N):
            xi = x[i + s]
            if maxnorm:
                for j in range(N):
                    D[i, j] = max(D[i, j], abs(xi - x[j + s]))
            else:
                for j in range(N):
                    d = xi - x[j + s]
                    D[i, j] += d * d


@nb.njit
def _nearest(D, V, k, theiler):
    """The k nearest neighbours j of each i; V holds the k-th smallest distance of each row."""
    N = len(D)
    R = np.zeros((N, N), np.uint8)
    for i in range(N):
        c = 0
        for j in range(N):
            r = D[i, j] < V[i]
            R[i, j] = r
            c += r
        for j in range(N):
            if c >= k:
                break
            if D[i, j] == V[i]:
                R[i, j] = 1
                c += 1
    for i in range(N):
        for j in range(max(0, i - theiler + 1), min(N, i + theiler)):
            R[i, j] = 0
    return R


@nb.njit
def _shares(R):
    """Shares of recurrence points in lines of 2 or more: diagonal, along j at fixed i, along i at fixed j."""
    N = len(R)
    tot = dia = ver = other = 0
    for i in range(N):
        for j in range(N):
            if R[i, j]:
                tot += 1
                ver += (j > 0 and R[i, j - 1] > 0) or (j < N - 1 and R[i, j + 1] > 0)
                other += (i > 0 and R[i - 1, j] > 0) or (i < N - 1 and R[i + 1, j] > 0)
                dia += (i > 0 and j > 0 and R[i - 1, j - 1] > 0) or (i < N - 1 and j < N - 1 and R[i + 1, j + 1] > 0)
    return dia / tot, ver / tot, other / tot


def recurrence(x, m, tau, maxnorm=False, theiler=1, density=.07):
    """Recurrence matrix with a fixed amount of neighbours; row i holds the neighbours j of i."""
    N = len(x) - (m - 1) * tau
    k = max(int(np.floor(density * N + .5)), 1)
    D = np.empty((N, N))
    _distances(x, m, tau, maxnorm, D)
    return _nearest(D, np.partition(D, k - 1, axis=1)[:, k - 1].copy(), k, theiler)


def det_lam(x, m, tau, maxnorm=False, theiler=1):
    """DET, LAM (lines along j at fixed i) and LAM along the other axis."""
    return _shares(recurrence(x, m, tau, maxnorm, theiler))


def det_lam_rows(X, m, tau, maxnorm=False, theiler=1):
    return np.array([det_lam(x, m, tau, maxnorm, theiler) for x in X])


def det_lam_own(X, rtol=15.0):
    """As det_lam_rows, with the delay and dimension estimated for each row."""
    out = []
    for x in X:
        tau = mi_delay(x)[0]
        out.append(det_lam(x, fnn_dim(x, tau, rtol)[0], tau))
    return np.array(out)


# ---------------------------------------------------------------- surrogates

_filters = {}


def modwt_filters(N, wave):
    """Transfer functions of the MODWT details (levels x N) and of the last approximation."""
    if (N, wave) not in _filters:
        k = np.arange(N)
        w = pywt.Wavelet(wave)
        tf = lambda c, s: np.exp(-2j * np.pi * ((k * s) % N)[:, None] * np.arange(len(c)) / N) @ (np.array(c) / np.sqrt(2))
        G, H = np.ones(N, complex), []
        for j in range(int(np.log2(N))):
            H.append(tf(w.dec_hi, 2 ** j) * G)
            G = G * tf(w.dec_lo, 2 ** j)
        _filters[N, wave] = np.array(H), G
    return _filters[N, wave]


def iaaft(start, amplitude, values, pinned, maxit=1000, single=False):
    """IAAFT on every row, each until an iteration changes nothing. Returns series and iterations.
    single: transforms and ranks in single precision, a third faster; the values returned are the
    original ones all the same."""
    out, its, active = np.empty(start.shape), np.zeros(len(start), int), np.arange(len(start))
    order = np.sort(np.where(pinned, -np.inf, values), 1)
    order_, values_, amplitude_, y = (a.astype("f4" if single else "f8") for a in (order, values, amplitude, start))
    for it in range(maxit):
        F = rfft(y, axis=1)
        a = np.abs(F)
        a[a == 0] = 1
        z = irfft(F * (amplitude_[active] / a), start.shape[1], axis=1)
        p = pinned[active]
        z[p] = -np.inf
        rank = np.argsort(z, 1)
        new = np.empty_like(z)
        np.put_along_axis(new, rank, order_[active], 1)
        new[p] = values_[active][p]
        its[active] = it + 1
        done = (new == y).all(1) if it < maxit - 1 else np.ones(len(y), bool)
        if done.any():
            row = active[done]
            last = np.empty((len(row), start.shape[1]))
            np.put_along_axis(last, rank[done], order[row], 1)
            out[row] = np.where(pinned[row], values[row], last)
        active, y = active[~done], new[~done]
        if not len(active):
            break
    return out, its


def gwr(x, rng, n=99, rho=.01, wave="sym16", interpolate=True, maxit=1000, single=False):
    """n surrogates of x by gradual wavelet reconstruction (rows), with the number of pinned
    coefficients. interpolate=False leaves out the polynomial, the earlier PWIAAFT."""
    N = len(x)
    H, G = modwt_filters(N, wave)
    J, X = len(H), fft(x)
    W, V = ifft(H * X, axis=1).real, ifft(G * X).real
    e = (W ** 2).ravel()
    rank = np.argsort(-e)
    pins = int(np.searchsorted(np.cumsum(e[rank]), rho * e.sum()) + 1)
    P = np.zeros(J * N, bool)
    P[rank[:pins]] = True
    P = P.reshape(J, N)
    Y = np.zeros((n, J, N))
    for j in range(J):
        free = ~P[j]
        Y[:, j, free] = rng.permuted(np.tile(W[j, free], (n, 1)), axis=1)
        if P[j].any():
            if interpolate:
                knots = np.unique(np.r_[0, np.where(P[j])[0], N - 1])
                Y[:, j] += PchipInterpolator(knots, W[j, knots])(np.arange(N))
            else:
                Y[:, j, P[j]] = W[j, P[j]]
    rows = lambda A: np.broadcast_to(A, (n,) + A.shape).reshape(n * J, -1)
    Z, _ = iaaft(Y.reshape(n * J, N), rows(np.abs(rfft(W, axis=1))), rows(W), rows(P), maxit, single)
    s = ifft((np.conj(H) * fft(Z.reshape(n, J, N), axis=2)).sum(1) + np.conj(G) * fft(V), axis=1).real
    S, its = iaaft(s, np.broadcast_to(np.abs(rfft(x)), (n, N // 2 + 1)), np.broadcast_to(x, (n, N)), np.zeros((n, N), bool), maxit, single)
    return S, pins


def embed(x, rtol=15.0):
    tau, found = mi_delay(x)
    m, false = fnn_dim(x, tau, rtol)
    return m, tau, found, false


AXIS = "LAM along the other axis"


def _rqa_job(job):
    """DET and LAM of one series under each reading of the recurrence plot."""
    rr, t = job
    y = resample3(rr, t)
    m, tau, found, false = embed(rr)
    m10, *_ = embed(rr, 10.0)
    m3, tau3, found3, false3 = embed(y)
    res = {"main": det_lam(rr, m, tau), "maximum norm": det_lam(rr, m, tau, True), "false-neighbour criterion 10": det_lam(rr, m10, tau),
           "3 Hz series": det_lam(y, m3, tau3), "Theiler window = delay": det_lam(rr, m, tau, False, tau)}
    res[AXIS] = res["main"][0], res["main"][2]
    return (dict(m=m, tau=tau, tau_found=found, fnn=false, m10=m10, m3=m3, tau3=tau3, tau3_found=found3, fnn3=false3)
            | {(k, s): v[i] for k, v in res.items() for i, s in enumerate(("DET", "LAM"))})


def rqa_all(series):
    return pd.DataFrame(pmap(_rqa_job, list(series.values())), index=list(series))


def ranks(orig, sur):
    """Number of surrogates at or above, and at or below, the original."""
    return int((sur >= orig).sum()), int((sur <= orig).sum())


def _surrogate_job(job):
    rr, t, seed, kind, full = job
    rng = np.random.default_rng(seed)
    x = resample3(rr, t) if kind == "3 Hz series" else rr
    m, tau, *_ = embed(x)
    if kind == "IAAFT":                               # no wavelet step: a control only
        n, N, pins = 99, len(x), 0
        S, _ = iaaft(rng.permuted(np.tile(x, (n, 1)), axis=1), np.broadcast_to(np.abs(rfft(x)), (n, N // 2 + 1)),
                     np.broadcast_to(x, (n, N)), np.zeros((n, N), bool))
    else:
        S, pins = gwr(x, rng, wave="sym8" if kind == "wavelet of 16 taps" else "sym16", interpolate=kind != "PWIAAFT",
                      maxit=100 if kind == "3 Hz series" else 1000, single=kind in ("3 Hz series", "PWIAAFT"))
    o, q = np.array(det_lam(x, m, tau)), det_lam_rows(S, m, tau)
    res = {kind: (o, q)}
    if full:                                          # other readings on the same surrogates
        m10, *_ = embed(x, 10.0)
        res[AXIS] = o[[0, 2]], q[:, [0, 2]]
        res["maximum norm"] = np.array(det_lam(x, m, tau, True)), det_lam_rows(S, m, tau, True)
        res["false-neighbour criterion 10"] = np.array(det_lam(x, m10, tau)), det_lam_rows(S, m10, tau)
        res["embedding of each surrogate"] = o, det_lam_own(S)
        res["Theiler window = delay"] = np.array(det_lam(x, m, tau, False, tau)), det_lam_rows(S, m, tau, False, tau)
    amp = np.abs(rfft(x))[1:]
    err = np.sqrt(((np.abs(rfft(S, axis=1))[:, 1:] - amp) ** 2).sum(1) / (amp ** 2).sum()).mean()
    out = dict(pins=pins, spectrum_error=err)
    for k, (a, b) in res.items():
        for i, s in enumerate(("DET", "LAM")):
            up, down = ranks(a[i], b[:, i])
            out[k, s] = (up, down, a[i] - b[:, i].mean())
    return out


def surrogate_tests(series, seed, kind="main", full=False):
    """The test's ranks for every series. Each subject has a generator of its own, spawned from the
    claim's seed, so that the result does not depend on the number of processes."""
    seeds = np.random.SeedSequence(seed).spawn(len(series))
    jobs = [(rr, t, s, kind, full) for (rr, t), s in zip(series.values(), seeds)]
    return pd.DataFrame(pmap(_surrogate_job, jobs, chunksize=2), index=list(series))


def nonlinear(col, direction="two-sided", alpha=.05):
    """p from the rank of the original among 100 values (criterion), and p < alpha."""
    up, down = np.array([v[0] for v in col]), np.array([v[1] for v in col])
    p = {"two-sided": np.minimum(2 * (1 + np.minimum(up, down)) / 100, 1), "above": (1 + up) / 100, "below": (1 + down) / 100}[direction]
    return pd.Series(p < alpha - 1e-9, index=col.index)


# ---------------------------------------------------------------- statistics

def two_way(d, y, typ=3):
    """Two-way ANOVA with interaction (sum-to-zero contrasts): F, p and partial eta squared."""
    import statsmodels.formula.api as smf
    from statsmodels.stats.anova import anova_lm
    d = d.assign(group=d.group.cat.remove_unused_categories())
    fit = smf.ols(f"{y} ~ C(group, Sum) * C(sex, Sum)", d).fit()
    a = anova_lm(fit, typ=typ).drop(index="Intercept", errors="ignore")
    res = a.loc["Residual", "sum_sq"]
    a = a.drop(index="Residual")
    a.index = ["age", "sex", "interaction"]
    return pd.DataFrame(dict(F=a.F, p=a["PR(>F)"], partial_eta2=a.sum_sq / (a.sum_sq + res)))


def pairwise(d, y):
    """Comparisons of cell means with the ANOVA's pooled error: older groups against 18-29 in each
    sex, and male against female in each age group. p_a and p_b are Bonferroni readings (a), (b)."""
    g = d.groupby(["sex", "group"], observed=True)[y].agg(["mean", "var", "count"])
    df = int(g["count"].sum() - len(g))
    mse = ((g["count"] - 1) * g["var"]).sum() / df
    rows = []
    def add(kind, label, a, b, ka, kb):
        diff = a["mean"] - b["mean"]
        p = 2 * stats.t.sf(abs(diff) / np.sqrt(mse * (1 / a["count"] + 1 / b["count"])), df)
        rows.append(dict(variable=y, kind=kind, pair=label, diff=diff, p_raw=p, p_a=min(1, p * ka), p_b=min(1, p * kb)))
    for sex in ("female", "male"):
        for grp in GROUPS[1:]:
            add("age", f"{sex} {grp} - 18-29", g.loc[(sex, grp)], g.loc[(sex, "18-29")], 15, 30)
    for grp in GROUPS:
        add("sex", f"male - female, {grp}", g.loc[("male", grp)], g.loc[("female", grp)], 1, 6)
    return pd.DataFrame(rows)


def logistic(d, formula):
    """Odds ratios with 95% intervals and Wald p; a fit that fails raises."""
    import statsmodels.formula.api as smf
    fit = smf.logit(formula, d).fit(disp=0, maxiter=200, warn_convergence=False)
    if not fit.mle_retvals["converged"]:
        raise RuntimeError("logistic regression did not converge: " + formula)
    ci = np.exp(fit.conf_int())
    out = pd.DataFrame(dict(OR=np.exp(fit.params), low=ci[0], high=ci[1], p=fit.pvalues)).drop(index="Intercept")
    out.index = [i.replace("C(group, Treatment('18-29'))[T.", "").replace("]", "") for i in out.index]
    return out


# ---------------------------------------------------------------- claims on the classification

STATS = ("DET", "LAM")
MODEL_CLAIMS = ("fig7-det-age", "fig7-det-bmi-hr", "fig7-female-sex", "fig7-lam-age", "fig7-lam-bmi-hr")
AGE = "C(group, Treatment('18-29'))"


def chi2(a, b):
    """Pearson's chi-squared test (no continuity correction) of two boolean series."""
    t = np.array([[a.sum(), (~a).sum()], [b.sum(), (~b).sum()]])
    return stats.chi2_contingency(t, correction=False).pvalue if t.sum(0).all() else np.nan


def fig5_ages(d, col):
    """Share of nonlinear series in each older group against 18-29."""
    ref = d.loc[d.group == "18-29", col]
    return pd.DataFrame([dict(statistic=col, group=g, n=int((d.group == g).sum()), nonlinear=100 * d.loc[d.group == g, col].mean(),
                              reference=100 * ref.mean(), p=chi2(d.loc[d.group == g, col], ref)) for g in GROUPS[1:]])


def models(d, col):
    """Readings (a), one model, and (b), a regression for each variable."""
    d = d.dropna(subset=["BMI"]).assign(y=d[col].astype(int), female=(d.sex == "female").astype(int))
    joint = logistic(d, f"y ~ {AGE} + female + BMI + HR")
    single = pd.concat([logistic(d, f"y ~ {v}") for v in (AGE, "female", "BMI", "HR")])
    return joint, single


def grade(full, partial):
    return "reproduced" if full else "partially_reproduced" if partial else "not_reproduced"


def judge(d):
    """Outcome of every claim on the classification, by its criterion. d has boolean columns DET and
    LAM (nonlinear or not), group, sex, BMI and HR. Model claims are given for readings (a), (b)."""
    out = {}
    f = [(d.loc[d.sex == "female", s].mean() - d.loc[d.sex == "male", s].mean(), chi2(d.loc[d.sex == "female", s], d.loc[d.sex == "male", s])) for s in STATS]
    ok = [a > 0 and p < .05 for a, p in f]
    out["fig5-more-nonlinear-females"] = grade(all(ok), any(ok))
    a = pd.concat([fig5_ages(d, s) for s in STATS])
    low = a.nonlinear < a.reference
    out["fig5-fewer-nonlinear-older"] = grade((low & (a.p < .001)).all(), low.all() and (a.p < .05).sum() >= 6)
    for claim, v in (("fig6-lower-bmi-nonlinear", "BMI"), ("fig6-lower-hr-nonlinear", "HR")):
        e = d.dropna(subset=[v])
        ok = [e.loc[e[s], v].mean() < e.loc[~e[s], v].mean() and stats.ttest_ind(e.loc[e[s], v], e.loc[~e[s], v]).pvalue < .05 for s in STATS]
        out[claim] = grade(all(ok), any(ok))
    try:
        m = {s: models(d, s) for s in STATS}
    except RuntimeError:                       # a group without a nonlinear series has no odds ratio
        return out | {(c, r): "no fit" for r in "ab" for c in MODEL_CLAIMS}
    for i, r in enumerate("ab"):
        det, lam = m["DET"][i], m["LAM"][i]
        below = lambda t: (t.OR < 1) & (t.p < .05)
        above = lambda t: (t.OR > 1) & (t.p < .05)
        older, four = GROUPS[1:], ["30-39", "50-59", "60-69", "70+"]
        out["fig7-det-age", r] = grade(below(det.loc[older]).all(), below(det.loc[older]).any() and not above(det.loc[older]).any())
        b = below(det.loc[["BMI", "HR"]])
        out["fig7-det-bmi-hr", r] = grade(b.all(), b.any())
        ok = [bool(above(t.loc[["female"]]).all()) for t in (det, lam)]
        out["fig7-female-sex", r] = grade(all(ok), any(ok))
        out["fig7-lam-age", r] = grade(below(lam.loc[four]).all() and lam.loc["40-49", "p"] >= .05, below(lam.loc[four]).any() and not above(lam.loc[four]).any())
        out["fig7-lam-bmi-hr", r] = grade((lam.loc[["BMI", "HR"], "p"] >= .05).all(), False)
    return out


def classify(d, tests, reading, direction="two-sided", alpha=.05):
    return d.assign(**{s: nonlinear(tests[reading, s], direction, alpha).reindex(d.index) for s in STATS})


# ---------------------------------------------------------------- claims on the indices

VARIABLES = ["HR", "SDNN", "RMSSD", "LFHF", "DET", "LAM"]


def judge_indices(d, family="p_a", typ=3):
    """Outcome of every claim on group means (Figures 3 and 4, Table 2) by its criterion, with the
    count it rests on. family: p_a or p_b, the reading of the Bonferroni family."""
    A = {v: two_way(d, v, typ) for v in VARIABLES}
    P = pd.concat([pairwise(d, v) for v in VARIABLES], ignore_index=True)
    P["sig"] = P[family] < .05
    pick = lambda vs, kind: P[P.variable.isin(vs) & (P.kind == kind)]
    out = {}
    n = int(pick(["HR"], "age").sig.sum())
    out["fig3-hr-no-age-difference"] = grade(n == 0, False), f"{n} of 10 differ"
    q = pick(["SDNN", "RMSSD"], "age")
    n = int((q.sig & (q["diff"] < 0)).sum())
    out["fig3-sdnn-rmssd-lower"] = grade(n == 20, n >= 11), f"{n} of 20 lower"
    n = int(pick(["HR", "SDNN", "RMSSD", "LFHF"], "sex").sig.sum())
    out["fig3-few-sex-differences"] = grade(1 <= n <= 6, n <= 12), f"{n} of 24 differ"
    n = sum(A[v].p["age"] < .05 for v in VARIABLES)
    out["table2-age-main-effect"] = grade(n == 6, n >= 4), f"{n} of 6 significant"
    n = sum((A[v].p["sex"] < .05) == (v in ("LFHF", "DET", "LAM")) for v in VARIABLES)
    out["table2-sex-main-effect"] = grade(n == 6, n >= 4), f"{n} of 6 as the paper"
    n = sum(A[v].p["interaction"] < .05 for v in VARIABLES)
    out["table2-no-interaction"] = grade(n == 0, False), f"{n} of 6 significant"
    n = int(pick(["DET"], "age").sig.sum() + pick(["DET"], "sex").sig.sum())
    out["fig4-det-few-differences"] = grade(1 <= n <= 4, n <= 8), f"{n} of 16 differ"
    q = pick(["LAM"], "age")
    q = q[q.pair.str.contains("40-49|50-59|60-69")]
    n = int((q.sig & (q["diff"] > 0)).sum())
    out["fig4-lam-higher-older"] = grade(n == 6, n >= 3), f"{n} of 6 higher"
    q = pick(["LAM"], "sex").set_index("pair")
    hit = q.sig & (q["diff"] > 0)
    n = int(sum(hit[f"male - female, {g}"] for g in ("18-29", "30-39", "40-49", "60-69")))
    s50 = bool(q.sig["male - female, 50-59"])
    out["fig4-lam-higher-males"] = grade(n == 4 and not s50, n >= 2), f"{n} of 4 higher, 50-59 {'differs' if s50 else 'does not differ'}"
    return out
