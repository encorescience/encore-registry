"""Respiratory rate from the photoplethysmogram (PPG): the methods of Pimentel et al. (2017).

Loads PhysioNet bidmc 1.0.0 and the CapnoBase benchmark (Borealis doi:10.5683/SP2/NLB8IT, version 1.1),
and computes the reference rate, the signal quality index (SQI) and the five estimators.

Where each parameter comes from. "Header" is the opening comment of claims/pimentel-2017.yaml, which cites
the paper; its labels (R1, S2, A5 ...) are used here.
- Windows, range, SQI limit, resampling, AR orders, Karlen's limit, Nilsson's filter: the header, from
  Sections II to IV of the paper.
- Beat detector of reference 18: `beats.delineator`, a port of the authors' own program.
- Beat detector of reference 19 (wabp): its thresholds are in units of blood pressure, so it does not run on a
  PPG as it is. ASSUMPTION, main reading: `beats.qppg`, the version its users adapted to the PPG. Variant:
  `beats.wabp`, the original on the PPG scaled to 80 to 120 (an arterial pressure range).
- Beats are found in each window on its own: Section VI, the method "was designed to be used on each single
  window (independently of the others)". Variant: beats found on the whole recording.
- Fleming (2007): the paper leaves the filter and sampling rate to reference 25 (header, F1). Reference 25,
  Section II-C: the PPG is decimated (filtered and downsampled) and detrended, and "the lowest error was found
  with an 11th order model and a downsampled frequency of 1 Hz".
- Fourier spectra (Karlen, Shelley) are not zero-padded: Section IV-B, the window sizes "were selected as they did not
  need zero padding (for frequency-based analysis)". The header lists the padded FFT first for Karlen (K2); the
  sentence it quotes supports the unpadded one, which is adopted. Variant: padded to 0.1 breaths per minute.
  For Shelley this rests on less: the spectrum is of the raw PPG, whose windows (4000 or 9600 samples at 32 s) are not a
  power of two, as Karlen's 4 Hz series are (128 and 256), so the sentence may speak only of the latter. ASSUMPTION.
- Shelley (2006): Section II-B, "the maximum frequency in the range", read as the largest value in it (header, L1).
  Variant: the largest local peak.
- Standard choice that cannot change a result: 0.1 breaths per minute between points of the AR spectra.
"""
import concurrent.futures as cf
import hashlib
import io
import itertools
import json

import h5py
import numpy as np
import pandas as pd
import requests
from numba import njit
from requests.adapters import HTTPAdapter
from scipy import signal, stats
from urllib3.util.retry import Retry

from beats import delineator, qppg, wabp

PN = "https://physionet.org/files/bidmc/1.0.0/"
BOREALIS = "https://borealisdata.ca/api"
SUMS_SHA = "e28756681318a18d9c682a68cdff65efcaccb3ece40cfccd380540b77a3fdd6d"    # SHA256SUMS.txt, from the target list
CB_DOI, CB_VERSION = "doi:10.5683/SP2/NLB8IT", "1.1"
LO, HI = 4.0, 65.0            # breaths per minute (Section IV-B)
FS_R = 4                      # Hz, resampled respiratory series (Section III-A)
ORDERS = range(2, 20)         # AR orders (Section III-B)
STEP = {32: 3, 64: 6}         # s between windows (Section IV-B)
GRID = np.round(np.arange(LO, HI + 1e-9, 0.1), 1)   # breaths per minute

# ---------------------------------------------------------------- loading


def session():
    s = requests.Session()
    s.mount("https://", HTTPAdapter(pool_maxsize=16, max_retries=Retry(
        total=8, backoff_factor=0.5, status_forcelist=[429, 500, 502, 503, 504])))
    return s


def fetch(s, url):
    r = s.get(url, timeout=120)
    r.raise_for_status()
    return r.content


def parse_header(text):
    """Signal lines of a WFDB header: name, gain and baseline of each format 16 signal."""
    lines = [x for x in text.splitlines() if x and not x.startswith("#")]
    n, fs, length = (float(x) for x in lines[0].split()[1:4])
    sig = []
    for line in lines[1:int(n) + 1]:
        p = line.split()
        gain, rest = p[2].split("(")
        base, unit = rest.split(")/")
        sig.append((" ".join(p[8:]).strip(" ,"), float(gain), float(base), unit))
    return fs, int(length), sig


def read_marks(raw):
    """The breath marks in a WFDB annotation file, from its bytes: the sample numbers of each annotator's marks.
    Each two-byte word holds a code (6 bits) and a time step or length (10 bits); code 59 is followed by a four-byte
    step, 63 by a text of that length (here the annotator, ann1 or ann2), and 60 to 62 carry no time (WFDB, annot(5))."""
    out, t, i = {"ann1": [], "ann2": []}, 0, 0
    while i + 1 < len(raw):
        word = raw[i] | raw[i + 1] << 8
        code, step, i = word >> 10, word & 1023, i + 2
        if word == 0:
            break
        if code == 59:
            t += int.from_bytes(raw[i:i + 2], "little", signed=True) * 65536 + int.from_bytes(raw[i + 2:i + 4], "little")
            i += 4
        elif code == 63:
            out[raw[i:i + step].decode().strip("\x00 ")].append(t)
            i += step + step % 2
        elif code < 60:
            t += step
    return [np.array(out[k]) for k in ("ann1", "ann2")]


def load_bidmc_one(s, sums, i):
    r, c = f"bidmc{i:02d}", f"bidmc_csv/bidmc_{i:02d}"
    raw = {}
    for p in (r + ".hea", r + ".dat", r + ".breath", r + "n.hea", r + "n.dat", c + "_Breaths.csv", c + "_Fix.txt"):
        raw[p] = fetch(s, PN + p)
        assert hashlib.sha256(raw[p]).hexdigest() == sums[p], p
    fs, n, sig = parse_header(raw[r + ".hea"].decode())
    x = np.frombuffer(raw[r + ".dat"], "<i2").reshape(n, len(sig)).astype(float)
    v = {name: (x[:, k] - b) / g for k, (name, g, b, _) in enumerate(sig)}
    _, m, nsig = parse_header(raw[r + "n.hea"].decode())
    y = np.frombuffer(raw[r + "n.dat"], "<i2").reshape(m, len(nsig)).astype(float)
    y[y == -32768] = np.nan
    num = {name: (y[:, k] - b) / g for k, (name, g, b, _) in enumerate(nsig)}
    ann = pd.read_csv(io.BytesIO(raw[c + "_Breaths.csv"]))
    fix = dict(q.split(":", 1) for q in raw[c + "_Fix.txt"].decode().splitlines() if ":" in q)
    fix = {k.strip(): q.strip() for k, q in fix.items()}
    csv = [ann.iloc[:, k].dropna().values.astype(int) for k in (0, 1)]
    return dict(id=r, fs=fs, ppg=v["PLETH"], resp=v["RESP"], signals=[q[0] for q in sig], unit=sig[[
        q[0] for q in sig].index("PLETH")][3], numerics=num, csv_marks=csv, wfdb_raw=raw[r + ".breath"],
        notes=raw[c + "_Fix.txt"].decode(), header=raw[r + ".hea"].decode(),
        breaths=[np.unique(q) / fs for q in csv], age=fix["Age"], sex=fix["Gender"],
        subject=fix["MIMIC II matched wdb ID"], segment=fix["MIMIC II data segment"],
        sha={p: hashlib.sha256(b).hexdigest() for p, b in raw.items()})


def load_bidmc(ids=range(1, 54)):
    """Every recording, each file checked against the version's SHA256SUMS.txt. Breath marks are the CSV
    files', sorted and without repeats (the .breath files lack some; see the notebook)."""
    s = session()
    text = fetch(s, PN + "SHA256SUMS.txt")
    assert hashlib.sha256(text).hexdigest() == SUMS_SHA
    sums = {b: a for a, b in (x.split(None, 1) for x in text.decode().splitlines())}
    with cf.ThreadPoolExecutor(12) as ex:
        return list(ex.map(lambda i: load_bidmc_one(s, sums, i), ids))


def load_capnobase():
    """The 42 benchmark recordings, each MATLAB file checked against the archive's MD5."""
    s = session()
    v = json.loads(fetch(s, f"{BOREALIS}/datasets/:persistentId/versions/{CB_VERSION}?persistentId={CB_DOI}"))["data"]
    files = {f["label"]: f["dataFile"] for f in v["files"] if f["label"].endswith("_8min.mat")}

    def one(name):
        b = fetch(s, f"{BOREALIS}/access/datafile/{files[name]['id']}")
        assert hashlib.md5(b).hexdigest() == files[name]["checksum"]["value"], name
        h = h5py.File(io.BytesIO(b))
        fs = float(h["param/samplingrate/pleth"][0, 0])
        text = "".join(chr(c) for c in h["meta/treatment/ventilation"][:].ravel())
        d = {k: h[f"labels/co2/{k}/x"][:].ravel() / float(h["param/samplingrate/co2"][0, 0])
             for k in ("startinsp", "startexp")}
        return dict(id=name[:4], fs=fs, ppg=h["signal/pleth/y"][:].ravel().astype(float), breaths=[
            np.unique(d["startinsp"])], startexp=np.unique(d["startexp"]), ventilation=text.strip("\x00 "),
            age=float(h["meta/subject/age"][0, 0]), ref_rr=h["reference/rr/co2/y"][:].ravel(), md5=hashlib.md5(b).hexdigest())
    with cf.ThreadPoolExecutor(4) as ex:
        return list(ex.map(one, sorted(files)))


# ---------------------------------------------------------------- signal quality index (S1 to S4)


@njit(cache=False)
def _match(a, b, tol):
    i = j = n = 0
    while i < len(a) and j < len(b):
        if abs(a[i] - b[j]) <= tol:
            n, i, j = n + 1, i + 1, j + 1
        elif a[i] < b[j]:
            i += 1
        else:
            j += 1
    return n


def f1(a, b, tol):
    """F1 of two sets of beat times, matched one to one within tol seconds."""
    if len(a) + len(b) == 0:
        return 0.0
    return 2 * _match(np.asarray(a, float), np.asarray(b, float), tol + 1e-9) / (len(a) + len(b))


@njit(cache=False)
def _hyst(x, thr):
    """Samples whose value has not left a band of width thr around the last value that did."""
    flat, ref = np.zeros(len(x)), x[0]
    for i in range(1, len(x)):
        if abs(x[i] - ref) <= thr:
            flat[i] = 1
        else:
            ref = x[i]
    return flat


def flat_samples(x, fs, thr=0.0, min_run=0.0):
    """Flat-line samples (S3): held by a hysteresis threshold thr, in runs lasting at least min_run seconds."""
    f = _hyst(x, thr).astype(bool)
    if min_run:
        e = np.flatnonzero(np.diff(np.r_[0, f.astype(int), 0]))
        for a, b in zip(e[::2], e[1::2]):
            if (b - a + 1) / fs < min_run:
                f[a:b] = False
    return f


def next_peak(onsets, x, fs):
    """The highest sample in the 0.5 s after each onset (S2, reading b)."""
    return np.array([o + np.argmax(x[o:o + int(0.5 * fs)]) for o in onsets], int)


# ---------------------------------------------------------------- estimators


@njit(cache=False)
def burg(x, pmax):
    """Burg's method. Coefficients a (a[p, 0] = 1) and noise variance e[p] for every order up to pmax."""
    n = len(x)
    f, b = x.copy(), x.copy()
    a, e = np.zeros((pmax + 1, pmax + 1)), np.zeros(pmax + 1)
    a[0, 0], e[0] = 1.0, np.mean(x * x)
    for p in range(1, pmax + 1):
        ff, bb = f[p:].copy(), b[p - 1:n - 1].copy()
        den = np.sum(ff * ff) + np.sum(bb * bb)
        k = -2 * np.sum(ff * bb) / den if den > 0 else 0.0
        a[p] = a[p - 1]
        for i in range(1, p + 1):
            a[p, i] = a[p - 1, i] + k * a[p - 1, p - i]
        f[p:], b[p:] = ff + k * bb, bb + k * ff
        e[p] = e[p - 1] * (1 - k * k)
    return a, e


_GRIDS = {}


def _basis(lo):
    if lo not in _GRIDS:
        g = np.round(np.arange(lo, HI + 1e-9, 0.1), 1)
        _GRIDS[lo] = g, np.exp(-2j * np.pi * np.outer(np.arange(20), g / 60 / FS_R))
    return _GRIDS[lo]


def peak_of(g, s, fallback=True):
    """Frequency of the highest local maximum; without one, of the largest value (or none)."""
    k = np.flatnonzero((s[1:-1] > s[:-2]) & (s[1:-1] >= s[2:])) + 1
    if len(k):
        return g[k[np.argmax(s[k])]]
    return g[np.argmax(s)] if fallback else np.nan


def ar_spectra(y, noise=True, lo=LO):
    """Amplitude spectra of the AR models of orders 2 to 19 (A4, A5): 18 by frequency."""
    a, e = burg(y, 19)
    h = 1 / np.abs(a[2:] @ _basis(lo)[1])
    return h * np.sqrt(e[2:, None]) if noise else h


def pole_rate(y, fs, p, lo=LO, hi=HI, coef=None):
    """Rate of the AR pole of greatest magnitude within the range (F3)."""
    a = burg(y, p)[0][p] if coef is None else coef
    z = np.roots(a[:p + 1])
    w = np.angle(z) * fs / (2 * np.pi) * 60
    k = np.flatnonzero((w >= lo) & (w <= hi))
    return w[k[np.argmax(np.abs(z[k]))]] if len(k) else np.nan


_CZT = {}


def fft_rate(y, fs, pad=False, taper=False, peak=True, cut=False):
    """Rate at the largest peak (a local maximum) of the Fourier spectrum within the range, or with peak=False at the
    largest value in it; without a peak, also at the largest value. Not padded, the spectrum has one point every 60/w
    per minute (1.875 at 32 s), and a point is a peak when it exceeds its neighbours, in the range or not; with
    cut=True the range is cut out first, so its end points cannot be peaks. Padded spectra (a reading of K2) are
    computed at 0.1 breaths per minute (a chirp z-transform)."""
    y = y - y.mean()
    if taper:
        y = y * signal.windows.hann(len(y), sym=False)
    if pad:
        key = len(y), fs
        if key not in _CZT:
            _CZT[key] = signal.CZT(len(y), len(GRID), np.exp(-2j * np.pi * 0.1 / 60 / fs),
                                   np.exp(2j * np.pi * LO / 60 / fs))
        g, s = GRID, np.abs(_CZT[key](y))
        return peak_of(g, s) if peak else g[np.argmax(s)]
    g, s = np.fft.rfftfreq(len(y), 1 / fs) * 60, np.abs(np.fft.rfft(y))
    k = np.flatnonzero((g >= LO) & (g <= HI))
    if peak and cut:
        return peak_of(g[k], s[k])
    if peak:
        q = k[(s[k] > s[k - 1]) & (s[k] >= s[k + 1])]
        k = q if len(q) else k
    return g[k[np.argmax(s[k])]]


def kaiser_2hz(x, fs):
    """The PPG at 2 Hz after the low-pass filter of reference 25, Section IV: Kaiser window, transition band 0.4
    to 0.8 Hz, 30 dB (Fleming (2007), a reading of F1)."""
    n, beta = signal.kaiserord(30, 0.4 / (fs / 2))
    h = signal.firwin(n | 1, 0.6, window=("kaiser", beta), fs=fs)
    return signal.oaconvolve(np.pad(x - x.mean(), n // 2, mode="edge"), h, "valid")[::int(fs / 2)]


def z(y):
    s = y.std()
    return (y - y.mean()) / s if s > 0 else np.zeros_like(y)


def series(peaks, troughs, x, fs, t0, w, riiv="peaks", clip=False):
    """RIIV, RIAV and RIFV of one window at 4 Hz, normalised (A2, A3), or None with under 4 beats.
    Samples before the first or after the last beat hold the nearest value; with clip they are left out."""
    tr = np.searchsorted(peaks, troughs)                  # each trough with the peak that follows it
    ok = tr < len(peaks)
    pair = {}
    for k, q in zip(tr[ok], troughs[ok]):
        pair[k] = q                                       # the last trough before the peak
    kp = np.array(sorted(pair), int)
    if len(kp) < 4 or len(peaks) < 4:
        return None
    pk, tk = peaks[kp], np.array([pair[k] for k in kp])
    s = [(peaks, x[peaks]) if riiv == "peaks" else (troughs, x[troughs]), (pk, x[pk] - x[tk]),
         (peaks[:-1], np.diff(peaks) / fs)]
    g, out = t0 + np.arange(w * FS_R) / FS_R, []
    for i, v in s:
        q = g[(g >= i[0] / fs) & (g <= i[-1] / fs)] if clip else g
        out.append(z(np.interp(q, i / fs, v)))
    return out


# ---------------------------------------------------------------- one recording

MAIN = dict(detect="window", second="qppg", riiv="peaks", clip=False)


def windows(n, fs, w):
    return np.arange(0, int(np.floor(((n - 1) / fs - w) / STEP[w] + 1e-9)) * STEP[w] + 1, STEP[w])


def ref_rate(b, t0, w):
    """R1: 60 over the mean interval between consecutive breaths in the window."""
    b = b[(b >= t0) & (b < t0 + w)]
    return 60 * (len(b) - 1) / (b[-1] - b[0]) if len(b) > 1 else np.nan


def orders(r, tag, y, fs):
    """Fleming (2007) with every AR order from 2 to 19, and with the order AIC or BIC picks for the window."""
    a, e = burg(y, 19)
    for k in ORDERS:
        r[f"{tag}_{k}"] = pole_rate(None, fs, k, coef=a[k])
    with np.errstate(divide="ignore"):
        ll = len(y) * np.log(np.maximum(e[2:], 1e-300))
    r[f"{tag}_AIC"] = r[f"{tag}_{2 + int(np.argmin(ll + 2 * np.arange(2, 20)))}"]
    r[f"{tag}_BIC"] = r[f"{tag}_{2 + int(np.argmin(ll + np.log(len(y)) * np.arange(2, 20)))}"]


def analyse(rec, w, full=True, **opt):
    """Every window of one recording. Returns a table with the reference, the SQI parts and the rate under each
    reading, one column each. `full` adds the readings that change one detail; `opt` changes MAIN."""
    o = {**MAIN, **opt}
    x, fs = rec["ppg"], rec["fs"]
    n, rng, second = len(x), np.ptp(rec["ppg"]), dict(qppg=qppg, wabp=wabp)[o["second"]]
    flats = {"K0": flat_samples(x, fs), "K1": flat_samples(x, fs, 0.01 * rng), "K5": flat_samples(x, fs, 0.05 * rng),
             "K02": flat_samples(x, fs, 0.0, 0.2), "K05": flat_samples(x, fs, 0.0, 0.5), "K1s": flat_samples(x, fs, 0.0, 1.0),
             "K1r": flat_samples(x, fs, 0.01 * rng, 1.0)}
    if o["detect"] == "record":
        P, T = delineator(x, fs)
        O = second(x, fs)
    sos = signal.butter(3, [0.1, 0.3], "bandpass", fs=fs, output="sos")
    nil = signal.sosfiltfilt(sos, x - x.mean())
    x2 = kaiser_2hz(x, fs)
    rows = []
    for t0 in windows(n, fs, w):
        a, b = int(round(t0 * fs)), int(round((t0 + w) * fs))
        s = x[a:b]
        if o["detect"] == "window":
            p, tr = delineator(s, fs)
            on = second(s, fs)
            p, tr, on = p + a, tr + a, on + a
        else:
            p, tr, on = (q[(q >= a) & (q < b)] for q in (P, T, O))
        r = dict(id=rec["id"], t0=t0, n_peaks=len(p), n_onsets=len(on))
        rates = [ref_rate(q, t0, w) for q in rec["breaths"]]
        r["ref1"], r["ref2"] = rates[0], rates[-1]
        r["F1"] = f1(tr / fs, on / fs, 0.150)
        r["F1_75"] = f1(tr / fs, on / fs, 0.075)
        op = next_peak(on, x, fs)
        op = op[op < b]
        r["F1_peak"], r["F1_peak_75"] = (f1(p / fs, op / fs, q) for q in (0.150, 0.075))
        if full:
            wb = next_peak(wabp(s, fs) + a, x, fs)
            r["F1_wabp"] = f1(p / fs, wb[wb < b] / fs, 0.150)
        for k, f in flats.items():
            r[k] = 1 - f[a:b].mean()
        y = series(p, tr, x, fs, t0, w, o["riiv"], o["clip"])
        d = signal.detrend(signal.decimate(signal.decimate(s, 25 if fs == 125 else 15, ftype="fir", zero_phase=True),
                                           5 if fs == 125 else 20, ftype="fir", zero_phase=True))
        r["shelley"] = fft_rate(s, fs, taper=True, peak=False)
        r["beat_rate"] = 60 * fs / np.median(np.diff(p)) if len(p) > 1 else np.nan
        q = nil[a:b]
        k = signal.argrelmax(q)[0]
        r["nilsson"] = 60 * fs * (len(k) - 1) / (k[-1] - k[0]) if len(k) > 1 else np.nan
        r["fleming"] = pole_rate(d, 1.0, 11)
        orders(r, "o1", z(d), 1.0)
        if y is None:
            rows.append(r)
            continue
        g = _basis(LO)[0]
        H = np.array([ar_spectra(v) for v in y])
        r["proposed"] = peak_of(g, np.median(H.reshape(-1, len(g)), 0))
        for k, v, h in zip(("riiv", "riav", "rifv"), y, H):
            r["fft_" + k] = fft_rate(v, FS_R)
            m = np.median(h, 0)
            r["pk_" + k] = peak_of(g, m)
            r["ht_" + k] = m[np.argmin(np.abs(g - r["pk_" + k]))]
        if full:
            U = np.array([ar_spectra(v, noise=False) for v in y])
            r["proposed|H without noise term"] = peak_of(g, np.median(U.reshape(-1, len(g)), 0))
            for k, h in zip(("riiv", "riav", "rifv"), U):
                m = np.median(h, 0)
                r["Upk_" + k] = peak_of(g, m)
                r["Uht_" + k] = m[np.argmin(np.abs(g - r["Upk_" + k]))]
            g3 = _basis(3.3)[0]
            G = [ar_spectra(v, lo=3.3) for v in y]
            r["proposed|range from 3.3"] = peak_of(g3, np.median(np.concatenate(G), 0))
            r["proposed|no estimate without a peak"] = peak_of(g, np.median(H.reshape(-1, len(g)), 0), False)
            y2 = series(p, tr, x, fs, t0, w, "troughs", o["clip"])
            v2 = y2[0]                                              # RIAV and RIFV are the same under both readings of A2
            HT = np.concatenate([ar_spectra(v2), *H[1:]])
            r["proposed|RIIV from troughs"] = peak_of(g, np.median(HT, 0))
            # RIIV from troughs with each other detail of the proposed method, for the joint readings
            r["proposed|H without noise term, troughs"] = peak_of(g, np.median(np.concatenate(
                [ar_spectra(v2, noise=False), *U[1:]]), 0))
            r["proposed|range from 3.3, troughs"] = peak_of(g3, np.median(np.concatenate([ar_spectra(v2, lo=3.3), *G[1:]]), 0))
            r["proposed|no estimate without a peak, troughs"] = peak_of(g, np.median(HT, 0), False)
            y4 = series(p, tr, x, fs, t0, w, "troughs", True)
            if min(map(len, y4)) > 20:
                r["proposed|series cut at end beats, troughs"] = peak_of(g, np.median(np.concatenate(
                    [ar_spectra(v) for v in y4]), 0))
            r["fleming|RIIV at 4 Hz, troughs"] = pole_rate(y2[0], FS_R, 11)
            y3 = series(p, tr, x, fs, t0, w, o["riiv"], True)
            if min(map(len, y3)) > 20:
                r["proposed|series cut at end beats"] = peak_of(g, np.median(np.concatenate(
                    [ar_spectra(v) for v in y3]), 0))
            for k, v in zip(("riiv", "riav", "rifv", "riivT"), [*y, y2[0]]):
                r["fftm_" + k] = fft_rate(v, FS_R, peak=False)
                r["fftc_" + k] = fft_rate(v, FS_R, cut=True)
                r["fftp_" + k] = fft_rate(v, FS_R, pad=True)
                r["fftpm_" + k] = fft_rate(v, FS_R, pad=True, peak=False)
            r["fft_riivT"] = fft_rate(y2[0], FS_R)
            # Each signal's peak and height under the other readings of the spectrum (magnitude claim)
            for pre, ys, lo in (("T", y2, LO), ("C", y3, LO), ("L", y, 3.3)):
                for k, v in zip(("riiv", "riav", "rifv"), ys):
                    if len(v) > 20:
                        gg, m = _basis(lo)[0], np.median(ar_spectra(v, lo=lo), 0)
                        r[pre + "pk_" + k] = peak_of(gg, m)
                        r[pre + "ht_" + k] = m[np.argmin(np.abs(gg - r[pre + "pk_" + k]))]
            r["shelley|padded"] = fft_rate(s, fs, pad=True, taper=True, peak=False)
            r["shelley|local peak"] = fft_rate(s, fs, taper=True)
            r["shelley|padded, local peak"] = fft_rate(s, fs, pad=True, taper=True)
            r["fleming|RIIV at 4 Hz"] = pole_rate(y[0], FS_R, 11)
            d2 = signal.detrend(x2[t0 * 2:(t0 + w) * 2])
            r["fleming|Kaiser filter, 2 Hz"] = pole_rate(d2, 2.0, 11)
            m, c = 41, t0 + w / 2                                   # 82 s Hann window centred on the window
            lo_, hi_ = int(max((c - m) * fs, 0)), int(min((c + m) * fs, n))
            seg = x[lo_:hi_] - x[lo_:hi_].mean()
            han = 0.5 + 0.5 * np.cos(2 * np.pi * (np.arange(lo_, hi_) / fs - c) / (2 * m))
            r["shelley|82 s Hann"] = fft_rate(seg * han, fs, peak=False)
            r["shelley|82 s Hann, padded"] = fft_rate(seg * han, fs, pad=True, peak=False)
            qw = signal.sosfiltfilt(sos, s - s.mean())
            k = signal.argrelmax(qw)[0]
            r["nilsson|filter each window"] = 60 * fs * (len(k) - 1) / (k[-1] - k[0]) if len(k) > 1 else np.nan
            r["nilsson|spectral peak"] = fft_rate(q, fs, peak=False)
            r["nilsson|spectral peak, padded"] = fft_rate(q, fs, pad=True, peak=False)
            orders(r, "o2", z(d2), 2.0)
            orders(r, "o4", y[0], FS_R)
        rows.append(r)
    df = pd.DataFrame(rows)
    df["w"] = w
    return df


def fuse(df, pre="fft_", riiv="riiv", ddof=1, limit=4.0):
    """Karlen (2013), K3: the mean of the three FFT rates, none when their SD exceeds 4 breaths per minute."""
    v = df[[pre + riiv, pre + "riav", pre + "rifv"]]
    return v.mean(axis=1, skipna=False).where(v.std(axis=1, ddof=ddof, skipna=False) <= limit)


def reference(df, agree=2.0):
    """R2 and R3: the mean of the annotators' rates where they agree within 2 breaths per minute."""
    return ((df.ref1 + df.ref2) / 2).where((df.ref1 - df.ref2).abs() <= agree)


def _job(a):
    rec, w, opt = a
    return analyse(rec, w, **opt)


def run(recs, workers=4, **opt):
    """`analyse` over recordings and both window sizes, in parallel. Adds the reference and record order."""
    jobs = [(r, w, opt) for w in (32, 64) for r in recs]
    with cf.ProcessPoolExecutor(workers) as ex:
        df = pd.concat(ex.map(_job, jobs, chunksize=6), ignore_index=True)
    df["ref"] = reference(df)
    return df


# ---------------------------------------------------------------- statistics


def mae(df, col, keep):
    """Per-record mean absolute error over kept windows with an estimate and a reference (equation 2)."""
    e = (df[col] - df["ref"]).abs()[keep]
    return e.groupby(df["id"][keep]).mean().dropna()


def bonett_price(a, b, level=0.95):
    """Interval for median(a) - median(b), Bonett and Price (2002), two independent samples."""
    def var(y):
        y, n = np.sort(np.asarray(y)), len(y)
        c = int(round((n + 1) / 2 - np.sqrt(n)))
        zc = stats.norm.isf(stats.binom.cdf(c - 1, n, 0.5))
        return ((y[n - c] - y[c - 1]) / (2 * zc)) ** 2
    d = np.median(a) - np.median(b)
    h = stats.norm.isf((1 - level) / 2) * np.sqrt(var(a) + var(b))
    return d, d - h, d + h


def posthoc(groups):
    """Pairwise comparisons of Kruskal-Wallis mean ranks (as MATLAB's multcompare), uncorrected p by pair."""
    names, v = list(groups), [np.asarray(q) for q in groups.values()]
    r = stats.rankdata(np.concatenate(v))
    n, i = len(r), np.cumsum([0] + [len(q) for q in v])
    m = [r[i[k]:i[k + 1]].mean() for k in range(len(v))]
    _, c = np.unique(r, return_counts=True)
    s2 = (n * (n + 1) - (c ** 3 - c).sum() / (n - 1)) / 12
    return {(names[a], names[b]): 2 * stats.norm.sf(abs(m[a] - m[b]) / np.sqrt(s2 * (1 / len(v[a]) + 1 / len(v[b]))))
            for a in range(len(v)) for b in range(a + 1, len(v))}


# ---------------------------------------------------------------- readings of the open details

METHODS = ["proposed", "karlen", "fleming", "shelley", "nilsson"]
ADOPTED = "adopted"
# name: (table, F1 column, flat-line column, estimate columns that differ). The table is "main" (beats found in each
# window), "record" (beats found on the whole recording) or "125 Hz" (CapnoBase resampled to 125 Hz).
# ASSUMPTIONS in the adopted reading, where the header's first reading is not used:
#   S2  the beats' peaks are matched, as Section III-A speaks of "two different PPG peak detectors";
#   S3  a flat line is a run of at least 1 s with no change at all. Repeated single values are not flat lines: the
#       PPG is stored in coarse steps, so clean pulses repeat values at every peak and trough;
#   K2  the FFT is not padded, as Section IV-B says the windows "did not need zero padding".
READINGS = {
    ADOPTED: ("main", "F1_peak", "K1s", {}),
    "header's first readings (S2a, S3a, K2a)": ("main", "F1", "K0", {"karlen": "karlen|padded"}),
    "S2: troughs with onsets": ("main", "F1", "K1s", {}),
    "S2: within 75 ms": ("main", "F1_peak_75", "K1s", {}),
    "S2: troughs with onsets, within 75 ms": ("main", "F1_75", "K1s", {}),
    "S2: second detector wabp": ("main", "F1_wabp", "K1s", {}),
    "S3: any repeated value is flat": ("main", "F1_peak", "K0", {}),
    "S3: flat runs of 0.2 s": ("main", "F1_peak", "K02", {}),
    "S3: flat runs of 0.5 s": ("main", "F1_peak", "K05", {}),
    "S3: 1% threshold, runs of 1 s": ("main", "F1_peak", "K1r", {}),
    "S3: 1% threshold": ("main", "F1_peak", "K1", {}),
    "S3: 5% threshold": ("main", "F1_peak", "K5", {}),
    "S4: beats found on the whole recording": ("record", "F1_peak", "K1s", {}),
    "PPG resampled to 125 Hz": ("125 Hz", "F1_peak", "K1s", {}),
    "A2: RIIV from troughs": ("main", "F1_peak", "K1s", {
        "proposed": "proposed|RIIV from troughs", "karlen": "karlen|RIIV from troughs"}),
    "A3: series cut at the end beats": ("main", "F1_peak", "K1s", {"proposed": "proposed|series cut at end beats"}),
    "A5: |H| without the noise term": ("main", "F1_peak", "K1s", {"proposed": "proposed|H without noise term"}),
    "A7: range from 3.3": ("main", "F1_peak", "K1s", {"proposed": "proposed|range from 3.3"}),
    "A7: no estimate without a local peak": ("main", "F1_peak", "K1s", {
        "proposed": "proposed|no estimate without a peak"}),
    "K2: FFT padded": ("main", "F1_peak", "K1s", {"karlen": "karlen|padded"}),
    "K2: largest value, peak or not": ("main", "F1_peak", "K1s", {"karlen": "karlen|largest value"}),
    "K2: range cut before peaks are sought": ("main", "F1_peak", "K1s", {"karlen": "karlen|range cut first"}),
    "K3: SD with divisor 3": ("main", "F1_peak", "K1s", {"karlen": "karlen|SD divisor 3"}),
    "F1: RIIV series at 4 Hz": ("main", "F1_peak", "K1s", {"fleming": "fleming|RIIV at 4 Hz"}),
    "F1: Kaiser filter, 2 Hz": ("main", "F1_peak", "K1s", {"fleming": "fleming|Kaiser filter, 2 Hz"}),
    "L1: spectrum padded": ("main", "F1_peak", "K1s", {"shelley": "shelley|padded"}),
    "L1: largest local peak": ("main", "F1_peak", "K1s", {"shelley": "shelley|local peak"}),
    "L1: padded, largest local peak": ("main", "F1_peak", "K1s", {"shelley": "shelley|padded, local peak"}),
    "L2: 82 s Hann window": ("main", "F1_peak", "K1s", {"shelley": "shelley|82 s Hann"}),
    "N2: spectral peak": ("main", "F1_peak", "K1s", {"nilsson": "nilsson|spectral peak"}),
    "N2: spectral peak, padded": ("main", "F1_peak", "K1s", {"nilsson": "nilsson|spectral peak, padded"}),
    "N2: each window filtered": ("main", "F1_peak", "K1s", {"nilsson": "nilsson|filter each window"}),
}


# Every column of each method for the joint readings (`joint`): all combinations of these are tried. Karlen's are K2
# (padded or not, local peak or largest value) by K3 (divisor 2 or 3).
JOINT = {
    "proposed": ["proposed", "proposed|series cut at end beats", "proposed|H without noise term",
                 "proposed|range from 3.3", "proposed|no estimate without a peak"],
    "karlen": ["karlen", "karlen|SD divisor 3", "karlen|largest value", "karlen|largest value, divisor 3",
               "karlen|padded", "karlen|padded, divisor 3", "karlen|padded, largest value",
               "karlen|padded, largest value, divisor 3"],
    "fleming": ["fleming", "fleming|RIIV at 4 Hz", "fleming|Kaiser filter, 2 Hz"],
    "shelley": ["shelley", "shelley|padded", "shelley|local peak", "shelley|padded, local peak", "shelley|82 s Hann",
                "shelley|82 s Hann, padded"],
    "nilsson": ["nilsson", "nilsson|filter each window", "nilsson|spectral peak", "nilsson|spectral peak, padded"]}
A2T = "A2: RIIV from troughs"


def from_troughs(col):
    """The column that holds the same reading with RIIV taken from the troughs (A2, reading b). RIIV enters the proposed
    method, Karlen (2013) and the RIIV reading of Fleming (2007), and is changed in all of them together."""
    if col in ("proposed", "karlen"):
        return col + "|RIIV from troughs"
    return col + ", troughs" if col.startswith(("proposed", "karlen")) or col == "fleming|RIIV at 4 Hz" else col


def add_karlen(df):
    df["karlen"] = fuse(df)
    if "fftp_riiv" in df:
        df["karlen|range cut first"] = fuse(df, "fftc_")
        for col in JOINT["karlen"]:
            pre = "fft" + ("p" if "padded" in col else "") + ("m" if "largest" in col else "") + "_"
            for riiv, name in (("riiv", col), ("riivT", from_troughs(col))):
                df[name] = fuse(df, pre, riiv, ddof=0 if "divisor 3" in col else 1)
    return df.copy()


def joint(table, sizes, rule, name=ADOPTED, proposed=False):
    """A rule under every combination of the readings in JOINT and of A2 (RIIV from peaks or troughs), with the SQI of
    the reading `name`. The proposed method's other readings are varied too when asked. Yields the readings that differ
    from the first, and the result."""
    f, k = READINGS[name][1:3]
    keep = table[f] * table[k] >= 0.9 - 1e-12
    opts = [v if m != "proposed" or proposed else v[:1] for m, v in JOINT.items()]
    cols = {c for v in opts for q in v for c in (q, from_troughs(q))}
    M = [{c: mae(q, c, keep[q.index]) for c in cols} for q in (table[table.w == w] for w in sizes)]
    for troughs in (False, True):
        for combo in itertools.product(*opts):
            use = [from_troughs(c) for c in combo] if troughs else combo
            yield ([A2T] if troughs else []) + [c for c in combo if "|" in c], rule(
                *({m: d[c] for m, c in zip(METHODS, use)} for d in M))


def under(tables, name, w):
    """Windows of size w under one reading: the table with columns `keep` (SQI of at least 0.9) and one estimate
    per method. None when the reading does not apply to the dataset."""
    t, f, k, cols = READINGS[name]
    if t not in tables:
        return None
    d = tables[t]
    d = d[d.w == w]
    out = d[["id", "t0", "ref", "ref1", "ref2"]].copy()
    out["keep"] = d[f] * d[k] >= 0.9 - 1e-12
    for m in METHODS:
        out[m] = d[cols.get(m, m)]
    return out


def share(flag, ids):
    """Percentage of True per recording."""
    return 100 * flag.groupby(ids).mean()


def retention(d, method=None):
    """Percentage of windows retained per recording under the three denominators of the retention claims."""
    k = d.keep & (d[method].notna() if method else True)
    v = d.ref.notna()
    return {"a": share(k, d.id), "b": share(k[v], d.id[v]), "c": share(k & v, d.id)}


def maes(d):
    """Per-record errors of the five methods (a dictionary of them passes through)."""
    return d if isinstance(d, dict) else {m: mae(d, m, d.keep) for m in METHODS}


def by_subject(m, subject):
    """One value per subject: the mean of the subject's recordings, for each method."""
    return {k: v.groupby(subject).mean() for k, v in maes(m).items()}


def within(x, value, tol):
    return abs(x - value) <= tol + 1e-9


# ---------------------------------------------------------------- the criteria, as rules

R_, P_, N_ = "reproduced", "partially_reproduced", "not_reproduced"
EXPECTED = {   # Table I, as in the claims' `expected`: median (quartiles) of the proposed method, then medians
    ("bidmc", 32): dict(proposed=(4.0, 1.8, 5.5), karlen=5.8, fleming=5.2, shelley=3.5, nilsson=5.4),
    ("bidmc", 64): dict(proposed=(2.7, 1.5, 5.3), karlen=5.7, fleming=5.5, shelley=2.3, nilsson=4.6),
    ("capnobase", 32): dict(proposed=(1.5, 0.3, 3.3), karlen=1.2, fleming=1.4, shelley=4.5, nilsson=10.5),
    ("capnobase", 64): dict(proposed=(1.9, 0.3, 3.4), karlen=0.8, fleming=1.1, shelley=2.2, nilsson=10.2)}


def rule_retention(ds, exp, d32, d64, method=None, tol=0.1):
    """Retention claims: outcome and the three denominators' means (for CapnoBase, a and b)."""
    r = [retention(d, method) for d in (d32, d64)]
    dens = "abc" if ds == "bidmc" else "ab"
    v = {k: (r[0][k].mean(), r[1][k].mean()) for k in dens}
    sd = {k: (r[0][k].std(), r[1][k].std()) for k in dens}
    match = [k for k in dens if all(within(x, e, tol * e) for x, e in zip(v[k], exp))]
    if method is None:
        return (R_ if match else N_), v, sd, match
    p = {k: tuple(retention(d)[k].mean() for d in (d32, d64)) for k in dens}
    fewer = {k: all(a < b for a, b in zip(v[k], p[k])) for k in dens}
    out = R_ if any(fewer[k] for k in match) else P_ if any(fewer.values()) else N_
    return out, v, sd, match


def rule_proposed(ds, w, d):
    m = mae(d, "proposed", d.keep)
    e = EXPECTED[ds, w]["proposed"]
    v = (m.median(), m.quantile(.25), m.quantile(.75))
    ok = [within(a, b, max(0.1 * b, 0.05)) for a, b in zip(v, e)]
    return (R_ if all(ok) else P_ if (ok[0] or e[1] <= v[0] <= e[2]) else N_), v, len(m)


def rule_comparators(ds, w, d):
    e, m = EXPECTED[ds, w], maes(d)
    v = {k: m[k].median() for k in METHODS[1:]}
    n = sum(within(v[k], e[k], 0.1 * e[k]) for k in v)
    return (R_ if n == 4 else P_ if n >= 2 else N_), v, n


def kruskal(d):
    m = maes(d)
    return stats.kruskal(*[m[k] for k in METHODS])


def rule_posthoc(d, differ, factor=10):
    """The proposed method against each other: p, whether it differs, and whether it is the lower; and how many of the
    four comparisons come out as `differ` (a set of methods it should beat) says."""
    m = maes(d)
    p = {b: min(1.0, q * factor) for (a, b), q in posthoc(m).items() if a == "proposed"}
    sig = {b: q < 0.05 for b, q in p.items()}
    low = {b: m["proposed"].median() < m[b].median() for b in p}
    right = {b: (sig[b] and low[b]) if b in differ else not sig[b] for b in p}
    return p, sig, low, right


def rule_window(d32, d64):
    a, b = (np.concatenate([q.values for q in maes(d).values()]) for d in (d32, d64))
    return stats.kruskal(a, b), np.median(a), np.median(b)


def rule_trend(d32, d64):
    a, b = maes(d32), maes(d64)
    med = {k: b[k].median() - a[k].median() for k in METHODS}
    mean = {k: b[k].mean() - a[k].mean() for k in METHODS}
    n = max(sum(v < 0 for v in q.values()) for q in (med, mean))
    return (R_ if n >= 4 else P_ if n == 3 else N_), med, mean


def summary(outcomes):
    """The outcome each reading gives, grouped."""
    out = {}
    for k, v in outcomes.items():
        out.setdefault(v, []).append(k)
    return out
