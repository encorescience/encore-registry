"""Loading and quality measures for PhysioNet simultaneous-measurements 1.0.2.

Used by reproduce_blasing_2022.ipynb to test Blasing et al. (2022), PLoS ONE,
doi:10.1371/journal.pone.0274994. Every file is streamed from the pinned version
(https://physionet.org/files/simultaneous-measurements/1.0.2/); nothing is written to disk.

Where each parameter comes from:
- Phase starts: the record's ``aux`` annotations. P1 starts at ``FAROS_Marker/Rest``, P2 at
  ``Manual/Walking``, P3 at ``FAROS_Marker/2-Back`` and P4 at ``Manual/Running``; the paper says
  "Timestamps for experimental stages were manually inspected and relocated by use of movement
  sensors and HR increase (for phase 2 and 4)" (Data preprocessing), so the manual markers are
  taken for P2 and P4. Phase length is five minutes, "four consecutive parts of five minutes each"
  (Procedure). The variant "until the next phase start" is an alternative reading (assumption).
- morphSQ (``morphsq``): Materials and methods, A, steps 1 to 11, with the readings O1 (Eq 1)
  and O2 (weights) named in the claims file. k = 8, query points -1..1 by 0.002, weights from a
  normal density over -2 to 2, set to 0 within l_qrs = 100 ms around each R peak (+-50 ms), all
  from step 1 to 10 of the paper.
- Beat detection: 3 to 20 Hz bandpass (B, Heartbeat detectability), here a zero-phase Butterworth
  of order 2 (standard choice named in the claims file, O5). eplimited (``eplimited``, ``_osea``)
  is a line by line port of the R package eplimited 1.1, G. Dupret's wrapper of EP Limited's OSEA
  QRSDet (claims file O5, reading a; source at github.com/NordThing/ECGAnalysis commit
  8493baeefc25735ba939044d2d2da84640b4ff30, WrapperForR/src). OSEA is written for 200 Hz and
  integer microvolts, so signals are resampled to 200 Hz and scaled (assumption, see
  ``eplimited``). The Hamilton detector of py-ecg-detectors (``hamilton``), which the paper also
  lists (B), is reading b. Hamilton's detections sit on the moving average of the filtered
  derivative, which lags the R peak; they, and eplimited's in the 'refined' variant, are moved to
  the largest absolute value of the bandpassed signal within 150 ms on either side (assumption,
  the usual way to place a detection on the peak). Matching tolerance 50 ms (Evaluation
  methodology).
- RR intervals from raw files: eplimited at the native rate, its positions refined by a cubic
  spline through the 5 samples around each ("R peak locations were refined using spline
  interpolation", Data preprocessing; the number of samples is a standard choice). Moving each
  detection to the largest bandpassed value within 150 ms first is a variant (``move``). The NeXus
  files whose header says 8192 Hz are read at 8000 Hz (``NEXUS_RAW_FS``, Discussion, paragraph 3).
- Smith-Waterman alignment (``align_rr``): match reward 1 - d^2/1000 for a difference d in ms,
  floored at 0 (Methods C: 1 at 0 ms, 0.9 at 10 ms, 0.6 at 20 ms, capped 0..1); insertion
  (gap in the reference) +0.9 (Methods C); deletion score is a reading (claims file O8, 0 or -1).
  The two sequences are first cut to their common span (``common_span``, assumption: the raw
  recordings run longer than the synchronized record, and the paper does not say how it cut them).
- The SOMNOtouch lead (notebook): the lead with the fewest eplimited errors over all participants,
  following "the best channel in each device" (Methods B).
"""

import hashlib

import fsspec
import numpy as np
import pandas as pd
import wfdb
from numba import njit
from scipy import interpolate, signal, stats

VERSION = "1.0.2"
SLUG = "simultaneous-measurements"
PN_DIR = f"{SLUG}/{VERSION}"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"
FS = 256
SUBJECTS = [f"x{i:03d}" for i in range(1, 14)]
DEVICES = ["FAROS", "HEXOSKIN", "NEXUS", "SOT"]
FILTERED = {"SOT": "SOT/EKG_filtered", "FAROS": "FAROS/ECG_filtered",
            "NEXUS": "NEXUS/Sensor-B:EEG_filtered", "HEXOSKIN": "HEXOSKIN/ECG_I_filtered"}
RAWSYNC = {"SOT": "SOT/EKG", "FAROS": "FAROS/ECG", "NEXUS": "NEXUS/Sensor-B:EKG",
           "HEXOSKIN": "HEXOSKIN/ECG_I"}
# x001 to x003 name the NeXus ECG channel "Sensor-B:EEG"; the others "Sensor-B:EKG"
NEXUS_ALT = "NEXUS/Sensor-B:EEG"
PHASE_MARKERS = {"P1": "FAROS_Marker/Rest", "P2": "Manual/Walking",
                 "P3": "FAROS_Marker/2-Back", "P4": "Manual/Running"}
PHASES = list(PHASE_MARKERS)
PHASE_S = 300


def fetch(path, sha256=None):
    """Read a file of the pinned version whole into memory, checking its SHA-256 when given."""
    with fsspec.open(BASE + path, "rb", block_size=2**20) as f:
        data = f.read()
    if sha256 is not None:
        got = hashlib.sha256(data).hexdigest()
        if got != sha256:
            raise ValueError(f"SHA-256 mismatch for {path}: {got}")
    return data


def read_header(subject):
    return wfdb.rdheader(f"generated_data/{subject}", pn_dir=PN_DIR)


def read_signals(subject, names, files=None):
    """Synchronized 256 Hz signals by name, as a DataFrame. The .dat file is read whole (format 16,
    interleaved) and checked against ``files`` (path to SHA-256) when given."""
    hdr = read_header(subject)
    names = [NEXUS_ALT if n == RAWSYNC["NEXUS"] and n not in hdr.sig_name else n for n in names]
    idx = [hdr.sig_name.index(n) for n in names]
    path = f"generated_data/{subject}.dat"
    raw = np.frombuffer(fetch(path, (files or {}).get(path)), "<i2")
    raw = raw.reshape(hdr.sig_len, hdr.n_sig)
    cols = {}
    for i, n in zip(idx, names):
        if hdr.fmt[i] != "16":
            raise ValueError(f"unexpected format {hdr.fmt[i]}")
        d = raw[:, i].astype(float)
        d[raw[:, i] == -32768] = np.nan
        name = RAWSYNC["NEXUS"] if n == NEXUS_ALT else n
        cols[name] = (d - hdr.baseline[i]) / hdr.adc_gain[i]
    return pd.DataFrame(cols)


def read_beats(subject):
    """beat_ref: the manually revised consensus R peaks (atr), in samples at 256 Hz."""
    a = wfdb.rdann(f"generated_data/{subject}", "atr", pn_dir=PN_DIR)
    return np.asarray(a.sample), list(a.symbol)


def read_markers(subject):
    a = wfdb.rdann(f"generated_data/{subject}", "aux", pn_dir=PN_DIR)
    return pd.DataFrame({"sample": a.sample, "note": [s.strip() for s in a.aux_note]})


def phase_limits(markers, n_samples, mode="5min"):
    """Phase limits in samples. mode '5min': five minutes from each start; 'next': to the next
    phase start (P4 to the end of the record)."""
    starts = {}
    for p, note in PHASE_MARKERS.items():
        hit = markers.loc[markers.note == note, "sample"]
        starts[p] = int(hit.iloc[-1]) if len(hit) else None
    out = {}
    for k, p in enumerate(PHASES):
        s = starts[p]
        if mode == "5min":
            e = s + PHASE_S * FS
        else:
            e = starts[PHASES[k + 1]] if k < 3 else n_samples
        out[p] = (s, min(e, n_samples))
    return out


# ---------------------------------------------------------------- morphSQ

_Q = np.round(np.arange(-1.0, 1.0 + 1e-9, 0.002), 3)
_QL = _Q[_Q <= 0]
_QR = _Q[_Q >= 0]


def morphsq(x, beats, k=8, l_qrs=0.100, fs=FS):
    """morphSQ at each beat with k/2 beats on either side (Methods A, steps 1 to 11).

    Returns a dict of arrays (NaN where the window is incomplete or holds NaN), one per reading:
    eq1 'a' (1/a)*sum(w d^2)/sum(w), 'b' (1/a)*sqrt(sum(w d^2)/sum(w)), 'c' sum(w d^2)/(a^2 sum(w)),
    each with weights 'seg' (one weight per half cycle, O2 a) and 'pt' (one per query point, O2 b).
    """
    h = k // 2
    nb = len(beats)
    keys = [f"{e}_{w}" for e in "abc" for w in ("seg", "pt")]
    out = {key: np.full(nb, np.nan) for key in keys}
    pdf = stats.norm.pdf
    for j in range(h, nb - h):
        R = beats[j - h:j + h + 1].astype(float)
        mid = (R[:-1] + R[1:]) / 2
        # set l: mid[i-1] .. R[i], i = 1..k ; set r: R[i] .. mid[i], i = 0..k-1
        L = np.empty((k, _QL.size))
        Rr = np.empty((k, _QR.size))
        for i in range(1, k + 1):
            s, e = mid[i - 1], R[i]
            tq = e + _QL * (e - s)
            Lv = np.interp(tq, np.arange(int(s), int(np.ceil(e)) + 1),
                           x[int(s):int(np.ceil(e)) + 1])
            L[i - 1] = Lv
        for i in range(0, k):
            s, e = R[i], mid[i]
            tq = s + _QR * (e - s)
            Rr[i] = np.interp(tq, np.arange(int(s), int(np.ceil(e)) + 1),
                              x[int(s):int(np.ceil(e)) + 1])
        if np.isnan(L).any() or np.isnan(Rr).any():
            continue
        medL = np.median(L, axis=0)
        medR = np.median(Rr, axis=0)
        med = np.concatenate([medL, medR[1:]])
        a = med.max() - med.min()
        if a <= 0:
            continue
        dL = L - medL
        dR = Rr - medR
        # half-cycle lengths in seconds, for the QRS notch
        lenL = (R[1:] - mid) / fs
        lenR = (mid - R[:-1]) / fs
        notchL = np.abs(_QL)[None, :] * lenL[:, None] < l_qrs / 2
        notchR = np.abs(_QR)[None, :] * lenR[:, None] < l_qrs / 2
        # position in cycle units (R[0] at 0, R[k] at k), mapped to -2..2
        posL = (np.arange(1, k + 1)[:, None] + _QL[None, :] / 2)
        posR = (np.arange(0, k)[:, None] + _QR[None, :] / 2)
        zL = posL / k * 4 - 2
        zR = posR / k * 4 - 2
        wpt = (pdf(zL), pdf(zR))
        cL = (np.arange(1, k + 1) - 0.25) / k * 4 - 2
        cR = (np.arange(0, k) + 0.25) / k * 4 - 2
        wseg = (np.repeat(pdf(cL)[:, None], _QL.size, 1), np.repeat(pdf(cR)[:, None], _QR.size, 1))
        for wname, (wl, wr) in (("seg", wseg), ("pt", wpt)):
            wl = np.where(notchL, 0.0, wl)
            wr = np.where(notchR, 0.0, wr)
            num = (wl * dL**2).sum() + (wr * dR**2).sum()
            den = wl.sum() + wr.sum()
            m = num / den
            out[f"a_{wname}"][j] = m / a
            out[f"b_{wname}"][j] = np.sqrt(m) / a
            out[f"c_{wname}"][j] = m / a**2
    return out


# ---------------------------------------------------------------- beat detection

def bandpass(x, fs, lo=3.0, hi=20.0, order=2):
    b, a = signal.butter(order, [lo, hi], btype="bandpass", fs=fs)
    return signal.filtfilt(b, a, x)


def hamilton(x, fs):
    """EP Limited (Hamilton) detector as ported in py-ecg-detectors, placed on the R peak."""
    from ecgdetectors import Detectors
    x = np.nan_to_num(np.asarray(x, float))
    det = np.asarray(Detectors(fs).hamilton_detector(x), int)
    bp = np.abs(bandpass(x, fs))
    lo = hi = int(0.150 * fs)
    out = np.empty(det.size, int)
    for i, d in enumerate(det):
        s, e = max(d - lo, 0), min(d + hi + 1, x.size)
        out[i] = s + int(np.argmax(bp[s:e]))
    return np.unique(out)


def match(det, ref, tol):
    """Greedy one-to-one matching of detected to reference beats within tol samples.
    Returns boolean arrays (detected matched, reference matched)."""
    det = np.sort(det)
    ref = np.sort(ref)
    dm = np.zeros(det.size, bool)
    rm = np.zeros(ref.size, bool)
    j = 0
    for i, r in enumerate(ref):
        while j < det.size and det[j] < r - tol:
            j += 1
        if j < det.size and abs(det[j] - r) <= tol:
            # take the nearer of det[j] and det[j+1]
            if j + 1 < det.size and abs(det[j + 1] - r) < abs(det[j] - r):
                j += 1
            dm[j] = True
            rm[i] = True
            j += 1
    return dm, rm


# ---------------------------------------------------------------- raw files

def read_edf(data, labels=None):
    """Minimal EDF/EDF+ reader for bytes in memory. Returns {label: (signal in physical units, fs)}."""
    h = data[:256]
    ns = int(h[252:256])
    nrec = int(h[236:244])
    dur = float(h[244:252])
    h2 = data[256:256 + 256 * ns]

    def field(off, w):
        return [h2[off * ns + i * w: off * ns + (i + 1) * w].decode("latin1").strip() for i in range(ns)]
    lab = field(0, 16)
    o = 16 + 80 + 8
    pmin = np.array(field(o, 8), float); o += 8
    pmax = np.array(field(o, 8), float); o += 8
    dmin = np.array(field(o, 8), float); o += 8
    dmax = np.array(field(o, 8), float); o += 8 + 80
    nsamp = np.array(field(o, 8), int)
    hdr_len = int(h[184:192])
    rec_len = nsamp.sum()
    nrec_avail = (len(data) - hdr_len) // (2 * rec_len)
    if nrec < 0 or nrec > nrec_avail:
        nrec = nrec_avail
    raw = np.frombuffer(data, "<i2", count=nrec * rec_len, offset=hdr_len).reshape(nrec, rec_len)
    out = {}
    starts = np.concatenate([[0], np.cumsum(nsamp)])
    for i, name in enumerate(lab):
        if labels is not None and name not in labels:
            continue
        d = raw[:, starts[i]:starts[i + 1]].ravel().astype(float)
        gain = (pmax[i] - pmin[i]) / (dmax[i] - dmin[i])
        out[name] = ((d - dmin[i]) * gain + pmin[i], nsamp[i] / dur)
    return out


def read_hrm_rr(data):
    """RR intervals in ms from a Polar .hrm file (the [HRData] section)."""
    text = data.decode("latin1")
    sec = text.split("[HRData]")[1]
    vals = [int(line.split()[0]) for line in sec.strip().splitlines() if line.strip()]
    return np.asarray(vals, float)


def spline_peaks(x, peaks, half=2):
    """Refine integer R peaks by a cubic spline through 2*half+1 samples; returns float positions."""
    out = np.asarray(peaks, float).copy()
    sign = np.sign(np.median(x[peaks])) or 1.0
    for i, p in enumerate(peaks):
        if p - half < 0 or p + half >= x.size:
            continue
        t = np.arange(p - half, p + half + 1)
        cs = interpolate.CubicSpline(t, sign * x[t])
        tt = np.linspace(p - 1, p + 1, 201)
        out[i] = tt[np.argmax(cs(tt))]
    return out


# ---------------------------------------------------------------- RR alignment

@njit(cache=True)
def _nw(a, b, gap_del, ins, local):
    m, n = a.size, b.size
    H = np.zeros((m + 1, n + 1))
    T = np.zeros((m + 1, n + 1), np.int8)  # 1 diag, 2 up (deletion), 3 left (insertion), 0 stop
    for i in range(1, m + 1):
        H[i, 0] = 0.0 if local else H[i - 1, 0] + gap_del
        T[i, 0] = 0 if local else 2
    for j in range(1, n + 1):
        H[0, j] = 0.0 if local else H[0, j - 1] + ins
        T[0, j] = 0 if local else 3
    best, bi, bj = -1e18, m, n
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            d = abs(a[i - 1] - b[j - 1])
            s = 1.0 - d * d / 1000.0
            if s < 0.0:
                s = 0.0
            up = H[i - 1, j] + gap_del
            left = H[i, j - 1] + ins
            diag = H[i - 1, j - 1] + s
            v, t = up, 2
            if left > v:
                v, t = left, 3
            if diag > v:
                v, t = diag, 1
            if local and v <= 0.0:
                v, t = 0.0, 0
            H[i, j] = v
            T[i, j] = t
            if local and v > best:
                best, bi, bj = v, i, j
    if not local:
        bi, bj = m, n
    ops = np.zeros(m + n, np.int8)
    ia = np.full(m + n, -1)
    jb = np.full(m + n, -1)
    k = 0
    i, j = bi, bj
    while (i > 0 or j > 0):
        t = T[i, j]
        if t == 0:
            break
        ops[k] = t
        ia[k] = i - 1
        jb[k] = j - 1
        k += 1
        if t == 1:
            i -= 1
            j -= 1
        elif t == 2:
            i -= 1
        else:
            j -= 1
    return ops[:k][::-1], ia[:k][::-1], jb[:k][::-1]


def common_span(ref, query):
    """The stretch of the query and of the reference that cover the same time.

    The raw recordings start and end at other times than the synchronized record, so the two
    sequences are first cut to their common span (assumption: the paper does not say how; this
    is a plain local alignment with the match reward of Methods C and gap scores of -1, whose
    first and last aligned pairs bound the span). Returns (i0, i1, j0, j1), inclusive.
    """
    ops, ia, jb = _nw(np.asarray(ref, float), np.asarray(query, float), -1.0, -1.0, True)
    d = np.flatnonzero(ops == 1)
    return ia[d[0]], ia[d[-1]], jb[d[0]], jb[d[-1]]


def align_rr(ref, query, gap_del=-1.0, ins=0.9, local=False, tol=50.0, span=None):
    """Align query RR intervals (ms) to reference RR intervals (ms), within their common span.

    Returns counts: FP (insertions), FN (deletions), misplaced under readings (a) aligned pairs
    differing by more than tol that are not next to a gap, and (b) every aligned pair differing
    by more than tol. Insertions and deletions before the first or after the last aligned pair
    are outside the compared span and are not counted. ``ref_idx`` arrays give the reference
    interval (index into the full ``ref``) at which each event sits.
    """
    ref = np.asarray(ref, float)
    query = np.asarray(query, float)
    i0, i1, j0, j1 = span if span is not None else common_span(ref, query)
    ref, query = ref[i0:i1 + 1], query[j0:j1 + 1]
    ops, ia, jb = _nw(ref, query, gap_del, ins, local)
    diag = np.flatnonzero(ops == 1)
    if diag.size == 0:
        e = np.array([], int)
        return dict(span=(i0, i1, j0, j1), FP=0, FN=0, mis_a=0, mis_b=0, pairs=0, mis_ref_idx=e,
                    mis_a_ref_idx=e, fp_ref_idx=e, fn_ref_idx=e)
    lo, hi = diag[0], diag[-1]
    ops, ia, jb = ops[lo:hi + 1], ia[lo:hi + 1], jb[lo:hi + 1]
    is_pair = ops == 1
    diff = np.full(ops.size, 0.0)
    diff[is_pair] = np.abs(ref[ia[is_pair]] - query[jb[is_pair]])
    bad = is_pair & (diff > tol)
    gap = ops != 1
    near_gap = np.zeros(ops.size, bool)
    near_gap[1:] |= gap[:-1]
    near_gap[:-1] |= gap[1:]
    # the reference interval each event sits at, for per-phase and per-participant counts
    refpos = np.maximum.accumulate(np.where(ops != 3, ia, -1))
    refpos = np.maximum(refpos, 0) + i0
    # misplaced beats (variant): one misplaced beat shifts the two intervals it bounds, so a run
    # of r consecutive misplaced intervals (reading a) counts as max(r - 1, 1) beats
    mis = bad & ~near_gap
    edges = np.diff(np.r_[0, mis.astype(int), 0])
    runs = np.flatnonzero(edges == -1) - np.flatnonzero(edges == 1)
    return dict(span=(i0, i1, j0, j1), FP=int((ops == 3).sum()), FN=int((ops == 2).sum()),
                mis_a=int(mis.sum()), mis_b=int(bad.sum()), pairs=int(is_pair.sum()),
                mis_a_beats=int(np.maximum(runs - 1, 1).sum()),
                pair_ref=ref[ia[is_pair]], pair_query=query[jb[is_pair]],
                mis_ref_idx=refpos[bad], mis_a_ref_idx=refpos[mis],
                fp_ref_idx=refpos[ops == 3], fn_ref_idx=refpos[ops == 2])


# ---------------------------------------------------------------- per-participant tables

SOT_LEADS = ["SOT/EKG", "SOT/EKG 1", "SOT/EKG2", "SOT/EKG 3", "SOT/aVL", "SOT/aVR", "SOT/aVF"]
# The channels compared: one ECG for Faros, Hexoskin and NeXus, every SOMNOtouch lead
CHANNELS = {"FAROS": RAWSYNC["FAROS"], "HEXOSKIN": RAWSYNC["HEXOSKIN"], "NEXUS": RAWSYNC["NEXUS"]}
CHANNELS.update({"SOT:" + lead.split("/")[1]: lead for lead in SOT_LEADS})
SIGNALS = ("filt", "raw", "bp")
# other 3 to 20 Hz bandpass filters for morphSQ (variants, run on the main channels only): a
# zero-phase Butterworth of order 4, and a zero-phase FIR (Hamming window, 513 taps, 2 s)
FILTER_VARIANTS = ("bp4", "fir")
FILTER_CHANNELS = ("FAROS", "HEXOSKIN", "NEXUS", "SOT:EKG 3")


def device_signal(S, chan, which):
    """'filt': the dataset's preprocessed channel (<name>_filtered; Faros, Hexoskin, NeXus and
    SOT:EKG only); 'raw': the synchronized channel unfiltered; 'bp': the synchronized channel after
    the 3 to 20 Hz bandpass (claims file O3, readings a and b); 'bp4' and 'fir' the same with
    the filters of FILTER_VARIANTS."""
    name = CHANNELS[chan]
    if which == "filt":
        return S[FILTERED_OF[chan]].values
    x = np.nan_to_num(S[name].values)
    if which == "bp4":
        return bandpass(x, FS, order=4)
    if which == "fir":
        h = signal.firwin(513, [3.0, 20.0], pass_zero=False, fs=FS)
        return signal.filtfilt(h, [1.0], x)
    return x if which == "raw" else bandpass(x, FS)


FILTERED_OF = {"FAROS": FILTERED["FAROS"], "HEXOSKIN": FILTERED["HEXOSKIN"], "NEXUS": FILTERED["NEXUS"],
               "SOT:EKG": FILTERED["SOT"]}


def has_filtered(chan):
    return chan in FILTERED_OF


# eplimited as the R package returns it (main), the same moved to the R peak, and the
# py-ecg-detectors Hamilton port (claims file O5, readings a and b). Two more amplitude scalings
# of the eplimited input (variants, on the bandpassed synchronized channel only): the median
# per-second peak at 200 units, and the physical signal at 200 units per mV, the scale of the
# MIT-BIH records OSEA was developed on (11 bits over 10 mV).
DETECTORS = {"eplimited": dict(method="eplimited", refine=False),
             "eplimited_refined": dict(method="eplimited", refine=True),
             "hamilton": dict(method="hamilton")}
# A third variant gives the 256 Hz signal to OSEA without resampling, as the R package, whose rate
# is fixed at 200 Hz in qrsdet.h, would run on it if called directly (its time constants then
# stretch by 256/200).
SCALE_VARIANTS = {"eplimited_amp200": 200.0, "eplimited_mv200": "mV", "eplimited_native": "native"}


def participant(subject, files=None):
    """Per-beat morphSQ table and beat detection results for one participant."""
    names = (list(FILTERED.values()) + list(CHANNELS.values())
             + ["POLAR/RR_filtered", "HEXOSKIN/breathing_rate", "HEXOSKIN/respiration_thoracic",
                "HEXOSKIN/activity"])
    S = read_signals(subject, names, files)
    hdr = read_header(subject)
    units = {(RAWSYNC["NEXUS"] if n == NEXUS_ALT else n): u for n, u in zip(hdr.sig_name, hdr.units)}
    beats, symbols = read_beats(subject)
    markers = read_markers(subject)
    tab = pd.DataFrame({"subject": subject, "sample": beats})
    for mode in ("5min", "next"):
        lim = phase_limits(markers, len(S), mode)
        ph = np.full(beats.size, "", object)
        for p, (s, e) in lim.items():
            ph[(beats >= s) & (beats < e)] = p
        tab[f"phase_{mode}"] = ph
    det = {}
    tol = int(round(0.050 * FS))
    for chan in CHANNELS:
        for which in SIGNALS + FILTER_VARIANTS:
            if which == "filt" and not has_filtered(chan):
                continue
            if which in FILTER_VARIANTS and chan not in FILTER_CHANNELS:
                continue
            x = device_signal(S, chan, which)
            m = morphsq(x, beats)
            for key, v in m.items():
                tab[f"{chan}|{which}|{key}"] = v
            if which in FILTER_VARIANTS:
                continue
            if which == "bp":
                per_mv = {"uV": 1000.0, "mV": 1.0}[units[CHANNELS[chan]]]
                for meth, sc in SCALE_VARIANTS.items():
                    if sc == "native":
                        d = eplimited(x, FS, native=True)
                    else:
                        d = detect(x, FS, refine=False, scale=200.0 / per_mv if sc == "mV" else sc,
                                   fixed=sc == "mV")
                    dm, rm = match(d, beats, tol)
                    det[(chan, which, meth)] = (d, dm, rm)
            if which != "raw":
                # detection runs on the bandpassed signal (B): of the raw channel ('bp') or of
                # the dataset's preprocessed channel ('filt'); three detectors (DETECTORS)
                xb = x if which == "bp" else bandpass(x, FS)
                for meth, kw in DETECTORS.items():
                    d = detect(xb, FS, **kw)
                    dm, rm = match(d, beats, tol)
                    det[(chan, which, meth)] = (d, dm, rm)
    pol = np.flatnonzero(S["POLAR/RR_filtered"].values > 0.5)
    dm, rm = match(pol, beats, tol)
    for meth in list(DETECTORS) + list(SCALE_VARIANTS):
        det[("POLAR", "bp", meth)] = (pol, dm, rm)
    lim5 = phase_limits(markers, len(S), "5min")
    br = {p: float(np.nanmedian(S["HEXOSKIN/breathing_rate"].values[s:e])) for p, (s, e) in lim5.items()}
    br_sig = {p: breathing_from_signal(S["HEXOSKIN/respiration_thoracic"].values[s:e])
              for p, (s, e) in lim5.items()}
    act = {p: float(np.nanmean(S["HEXOSKIN/activity"].values[s:e])) for p, (s, e) in lim5.items()}
    ranges = {c: (float(np.nanmin(S[c])), float(np.nanmax(S[c])), int(np.isnan(S[c]).sum()))
              for c in S.columns}
    # share of the record in one-second windows that are flat (no change) or all zero, per ECG
    # channel (O7: whether a device covers the whole record)
    nsec = len(S) // FS
    flat = {}
    for c in list(CHANNELS.values()) + list(FILTERED.values()):
        w = np.nan_to_num(S[c].values[:nsec * FS]).reshape(nsec, FS)
        flat[c] = (float((np.ptp(w, axis=1) == 0).mean()), float((np.abs(w).max(axis=1) == 0).mean()))
    return dict(flat=flat, units=units, breathing_signal=br_sig, activity=act, ranges=ranges, subject=subject, tab=tab, det=det, n_samples=len(S), markers=markers,
                limits=lim5, limits_next=phase_limits(markers, len(S), "next"), breathing=br,
                symbols=symbols)


RAW_FILES = {"FAROS": ("FAROS", ["ECG"]), "HEXOSKIN": ("HX", ["4113:ECG_I"]),
             "NEXUS": ("NEXUS", ["Sensor-B:EKG", "Sensor-B:EEG"]), "SOT": ("SOT", None)}


# The NeXus raw files of x004 to x013 say 8192 Hz in their EDF header. The paper gives 8000 Hz
# and says it corrected it ("NeXus using 8000 Hz instead of 8192 Hz", Discussion, paragraph 3;
# also Materials and methods, Devices), and the RR intervals read at 8000 Hz match the
# reference (notebook, cell finding-nexus-rate), so 8000 Hz is used for those files.
NEXUS_RAW_FS = 8000.0


def raw_rr(subject, device, sot_lead="aVF", files=None, prefilter=False, method="eplimited",
           move=True, nexus_fs=NEXUS_RAW_FS, x=None):
    """RR intervals (ms) from a raw unsynchronized file at its native rate (Methods C), or the
    exported Polar RR intervals. ``files`` maps a path to its SHA-256 for the check on reading.
    ``prefilter`` applies the 3 to 20 Hz bandpass before the detector (claims file O8 reading).
    ``move`` moves each detection to the largest absolute bandpassed value within 150 ms before
    the spline (assumption; without it the spline refines the detector's own position).
    ``nexus_fs`` replaces the 8192 Hz header rate of the NeXus files (None keeps the header).
    ``x`` is the (signal, header rate) already read, to run several variants on one read."""
    sha = (files or {}).get
    if device == "POLAR":
        path = f"raw_data/{subject}_POLAR.hrm"
        return read_hrm_rr(fetch(path, sha(path))), None
    if x is None:
        x = read_raw(subject, device, sot_lead, files)
    x, fs = x
    xd = bandpass(x, fs) if prefilter else x
    peaks = detect(xd, fs, method=method, refine=move)
    pos = spline_peaks(bandpass(x, fs), peaks)
    fs_time = nexus_fs if (device == "NEXUS" and fs == 8192 and nexus_fs) else fs
    return np.diff(pos) / fs_time * 1000.0, fs_time


def read_raw(subject, device, sot_lead="aVF", files=None):
    """The ECG of one raw device file and its header rate."""
    tag, labels = RAW_FILES[device]
    path = f"raw_data/{subject}_{tag}.edf"
    labels = labels if labels else [sot_lead]
    edf = read_edf(fetch(path, (files or {}).get(path)), labels)
    return edf[[k for k in labels if k in edf][0]]


# ---------------------------------------------------------------- OSEA (eplimited)

@njit(cache=True)
def _tdiv(a, b):
    # C integer division, truncating toward zero
    q = abs(a) // b
    return q if a >= 0 else -q


@njit(cache=True)
def _median8(buf):
    s = np.sort(buf)
    return s[buf.size - 1 - (buf.size >> 1)]


@njit(cache=True)
def _osea(x):
    """QRSDet of the R package eplimited 1.1 (G. Dupret's wrapper of EP Limited's OSEA), ported
    line by line from WrapperForR/src/qrsdet.c and qrsfilt.c. Input: integer samples at 200 Hz
    in microvolts. Returns the 0-based sample of each detection (sample - detection delay)."""
    LPL, HPL, DL, WW = 10, 25, 2, 16
    PRE_BLANK, MS1000, MS1500, MS150, MS360, MS95 = 40, 200, 300, 30, 72, 19
    FILTER_DELAY = int(DL / 2 + (LPL / 2 - 1) + (HPL - 1) / 2 + PRE_BLANK)
    TH = 0.475
    lp_y1 = 0; lp_y2 = 0; lp_data = np.zeros(LPL, np.int64); lp_ptr = 0
    hp_y = 0; hp_data = np.zeros(HPL, np.int64); hp_ptr = 0
    d2 = np.zeros(DL, np.int64); d2i = 0
    mv_sum = 0; mv_data = np.zeros(WW, np.int64); mv_ptr = 0
    pk_max = 0; pk_tsm = 0; pk_last = 0
    det_thresh = 0; qpkcnt = 0
    qrsbuf = np.zeros(8, np.int64); noise = np.zeros(8, np.int64)
    rrbuf = np.full(8, MS1000, np.int64); rsetBuff = np.zeros(8, np.int64); rsetCount = 0
    nmed = 0; qmed = 0; rrmed = 0
    count = 0; sbpeak = 0; sbloc = 0; sbcount = MS1500
    initBlank = 0; initMax = 0; preBlankCnt = 0; tempPeak = 0
    out = np.empty(x.size, np.int64)
    nout = 0
    for n in range(x.size):
        datum = x[n]
        # QRSFilter: lpfilt, hpfilt, deriv2, abs, mvwint
        half = lp_ptr - LPL // 2
        if half < 0:
            half += LPL
        y0 = (lp_y1 << 1) - lp_y2 + datum - (lp_data[half] << 1) + lp_data[lp_ptr]
        lp_y2 = lp_y1; lp_y1 = y0
        f = _tdiv(y0, (LPL * LPL) // 4)
        lp_data[lp_ptr] = datum
        lp_ptr += 1
        if lp_ptr == LPL:
            lp_ptr = 0
        hp_y += f - hp_data[hp_ptr]
        half = hp_ptr - HPL // 2
        if half < 0:
            half += HPL
        z = hp_data[half] - _tdiv(hp_y, HPL)
        hp_data[hp_ptr] = f
        hp_ptr += 1
        if hp_ptr == HPL:
            hp_ptr = 0
        dv = z - d2[d2i]
        d2[d2i] = z
        d2i += 1
        if d2i == DL:
            d2i = 0
        dv = abs(dv)
        mv_sum += dv - mv_data[mv_ptr]
        mv_data[mv_ptr] = dv
        mv_ptr += 1
        if mv_ptr == WW:
            mv_ptr = 0
        fd = _tdiv(mv_sum, WW)
        if fd > 32000:
            fd = 32000
        # Peak
        pk = 0
        if pk_tsm > 0:
            pk_tsm += 1
        if fd > pk_last and fd > pk_max:
            pk_max = fd
            if pk_max > 2:
                pk_tsm = 1
        elif fd < (pk_max >> 1):
            pk = pk_max; pk_max = 0; pk_tsm = 0
        elif pk_tsm > MS95:
            pk = pk_max; pk_max = 0; pk_tsm = 0
        pk_last = fd
        aPeak = pk
        newPeak = 0
        if aPeak and not preBlankCnt:
            tempPeak = aPeak; preBlankCnt = PRE_BLANK
        elif (not aPeak) and preBlankCnt:
            preBlankCnt -= 1
            if preBlankCnt == 0:
                newPeak = tempPeak
        elif aPeak:
            if aPeak > tempPeak:
                tempPeak = aPeak; preBlankCnt = PRE_BLANK
            else:
                preBlankCnt -= 1
                if preBlankCnt == 0:
                    newPeak = tempPeak
        delay = 0
        if qpkcnt < 8:
            count += 1
            if newPeak > 0:
                count = WW
            initBlank += 1
            if initBlank == MS1000:
                initBlank = 0
                qrsbuf[qpkcnt] = initMax
                initMax = 0
                qpkcnt += 1
                if qpkcnt == 8:
                    qmed = _median8(qrsbuf); nmed = 0; rrmed = MS1000
                    sbcount = MS1500 + MS150
                    det_thresh = nmed + int((qmed - nmed) * TH)
            if newPeak > initMax:
                initMax = newPeak
        else:
            count += 1
            if newPeak > 0:
                if newPeak > det_thresh:
                    qrsbuf[1:] = qrsbuf[:-1].copy(); qrsbuf[0] = newPeak
                    qmed = _median8(qrsbuf)
                    det_thresh = nmed + int((qmed - nmed) * TH)
                    rrbuf[1:] = rrbuf[:-1].copy(); rrbuf[0] = count - WW
                    rrmed = _median8(rrbuf)
                    sbcount = rrmed + (rrmed >> 1) + WW
                    count = WW
                    sbpeak = 0
                    delay = WW + FILTER_DELAY
                    initBlank = 0; initMax = 0; rsetCount = 0
                else:
                    noise[1:] = noise[:-1].copy(); noise[0] = newPeak
                    nmed = _median8(noise)
                    det_thresh = nmed + int((qmed - nmed) * TH)
                    if newPeak > sbpeak and (count - WW) >= MS360:
                        sbpeak = newPeak; sbloc = count - WW
            if count > sbcount and sbpeak > (det_thresh >> 1):
                qrsbuf[1:] = qrsbuf[:-1].copy(); qrsbuf[0] = sbpeak
                qmed = _median8(qrsbuf)
                det_thresh = nmed + int((qmed - nmed) * TH)
                rrbuf[1:] = rrbuf[:-1].copy(); rrbuf[0] = sbloc
                rrmed = _median8(rrbuf)
                sbcount = rrmed + (rrmed >> 1) + WW
                count = count - sbloc
                delay = count + FILTER_DELAY
                sbpeak = 0
                initBlank = 0; initMax = 0; rsetCount = 0
        if qpkcnt == 8:
            initBlank += 1
            if initBlank == MS1000:
                initBlank = 0
                rsetBuff[rsetCount] = initMax
                initMax = 0
                rsetCount += 1
                if rsetCount == 8:
                    qrsbuf[:] = rsetBuff
                    noise[:] = 0
                    qmed = _median8(rsetBuff); nmed = 0; rrmed = MS1000
                    sbcount = MS1500 + MS150
                    det_thresh = nmed + int((qmed - nmed) * TH)
                    initBlank = 0; initMax = 0; rsetCount = 0
                    sbpeak = 0
            if newPeak > initMax:
                initMax = newPeak
        if delay:
            pos = (n + 1) - delay  # the wrapper's 1-based position
            if pos > 0:
                out[nout] = pos - 1
                nout += 1
    return out[:nout]


def eplimited(x, fs, scale=1000.0, fixed=False, native=False):
    """Beat detection with OSEA as the R package eplimited runs it (claims file O5, reading a).

    OSEA is written for 200 Hz and integer microvolts, so the signal is resampled to 200 Hz
    (polyphase) and scaled so that the median over seconds of the largest absolute bandpassed
    value is 1000 units, about 1 mV (assumptions: the paper does not say how it fed signals at
    other rates and in other units to the detector). ``scale`` sets that target (variant 200);
    with ``fixed`` the signal is instead multiplied by ``scale`` (units per input unit).
    Positions are mapped back to the input rate. With ``native`` the samples are given to OSEA
    as they are, without resampling, as if they were at 200 Hz (variant).
    """
    from fractions import Fraction
    x = np.nan_to_num(np.asarray(x, float))
    fr = Fraction(200, int(round(fs))).limit_denominator(1000)
    y = signal.resample_poly(x, fr.numerator, fr.denominator) if fs != 200 and not native else x
    bp = np.abs(bandpass(y, 200.0))
    nsec = bp.size // 200
    amp = np.median(bp[:nsec * 200].reshape(nsec, 200).max(1)) if nsec else 1.0
    if fixed:
        yi = np.round(y * scale).astype(np.int64)
    else:
        yi = np.round(y / (amp if amp > 0 else 1.0) * scale).astype(np.int64)
    det = _osea(yi)
    if native:
        return np.unique(np.clip(det, 0, x.size - 1))
    return np.unique(np.clip(np.round(det * fs / 200.0).astype(int), 0, x.size - 1))


def detect(x, fs, method="eplimited", refine=True, scale=1000.0, fixed=False):
    """Detected beats: 'eplimited' (OSEA via the R package's C code, reading a) or 'hamilton'
    (py-ecg-detectors, reading b). With ``refine``, each detection is moved to the largest absolute
    value of the bandpassed signal within 150 ms on either side (assumption, as for hamilton)."""
    if method == "hamilton":
        return hamilton(x, fs)
    d = eplimited(x, fs, scale, fixed)
    if not refine:
        return d
    bp = np.abs(bandpass(np.nan_to_num(np.asarray(x, float)), fs))
    w = int(0.150 * fs)
    out = np.array([max(p - w, 0) + int(np.argmax(bp[max(p - w, 0):p + w + 1])) for p in d], int)
    return np.unique(out)


# ---------------------------------------------------------------- Table 4 upper rows

def peak_hr(beats, s, e, reading, fs=FS):
    """Peak HR (bpm) of beat_ref between samples s and e. The paper does not define it; the
    claims file names the readings: 'a' the maximum of 60/RR, 'b' the same after removing RR that
    differ by more than 20% from the previous one, 'c' the 99th percentile of 60/RR."""
    b = beats[(beats >= s) & (beats < e)]
    rr = np.diff(b) / fs
    hr = 60.0 / rr
    if reading == "a":
        return float(hr.max())
    if reading == "b":
        ok = np.r_[True, np.abs(np.diff(rr)) <= 0.2 * rr[:-1]]
        return float(hr[ok].max())
    return float(np.percentile(hr, 99))


def breathing_from_signal(x, fs=FS):
    """Median breathing rate (per min) from breath-to-breath intervals of a respiration signal
    (claims file reading b): bandpass 0.1 to 1 Hz, peaks at least 1.5 s apart with a prominence
    of a quarter of the signal's standard deviation (standard choices)."""
    x = np.nan_to_num(np.asarray(x, float))
    y = bandpass(x, fs, 0.1, 1.0, 2)
    pk, _ = signal.find_peaks(y, distance=int(1.5 * fs), prominence=0.25 * np.std(y))
    return float(60.0 / np.median(np.diff(pk) / fs)) if pk.size > 2 else np.nan


# ---------------------------------------------------------------- Noise Stress Test database

NSTDB = "nstdb/1.0.0"
NST_RECORDS = ["118e24", "118e18", "118e12", "118e06", "118e00", "118e_6",
               "119e24", "119e18", "119e12", "119e06", "119e00", "119e_6"]
BEAT_SYMBOLS = set("NLRBAaJSVrFejnE/fQ?")


def nst_record(name, channel=0):
    """morphSQ (reading b, per point weights) at each beat of one NSTDB record, and whether the
    beat lies in a noisy stretch (from 5 min, 2 min noisy and 2 min clean in turn, as the database
    describes)."""
    rec = wfdb.rdrecord(name, pn_dir=NSTDB, channels=[channel])
    ann = wfdb.rdann(name, "atr", pn_dir=NSTDB)
    keep = np.array([s in BEAT_SYMBOLS for s in ann.symbol])
    beats = np.asarray(ann.sample)[keep]
    m = morphsq(rec.p_signal[:, 0], beats, fs=rec.fs)
    tmin = beats / rec.fs / 60.0
    noisy = (tmin >= 5) & (((tmin - 5) // 2) % 2 == 0)
    return dict(beats=beats, morphsq=m["b_pt"], noisy=noisy, fs=rec.fs,
                x=rec.p_signal[:, 0])


def rr_participant(subject, files=None, sot_lead="EKG 3"):
    """RR intervals of every device for one participant, keyed (device, prefilter, move): without
    and with the 3 to 20 Hz bandpass before the detector, and with and without the move to the
    largest bandpassed value (Polar: the exported intervals only). NeXus at 8000 Hz; the key
    ('NEXUS_8192', False, move) keeps the header rate."""
    out = {}
    for dev in ["FAROS", "HEXOSKIN", "NEXUS", "SOT"]:
        x = read_raw(subject, dev, sot_lead, files)
        for pre in (False, True):
            for move in (True, False):
                out[(dev, pre, move)] = raw_rr(subject, dev, prefilter=pre, move=move, x=x)[0]
                if dev == "NEXUS" and not pre and x[1] == 8192:
                    out[("NEXUS_8192", pre, move)] = raw_rr(subject, dev, move=move, x=x, nexus_fs=None)[0]
    pol = raw_rr(subject, "POLAR", files=files)[0]
    for pre in (False, True):
        for move in (True, False):
            out[("POLAR", pre, move)] = pol
    return subject, out


def nst_summary(name):
    """Mean morphSQ in the noisy and clean stretches of one NSTDB record, and eplimited's PPV and
    FNR in the noisy stretches (50 ms tolerance)."""
    r = nst_record(name)
    d = detect(bandpass(r["x"], r["fs"]), r["fs"], refine=False)
    dm, rm = match(d, r["beats"], int(round(0.05 * r["fs"])))
    tmin_d = d / r["fs"] / 60
    noisy_d = (tmin_d >= 5) & (((tmin_d - 5) // 2) % 2 == 0)
    tp = int(dm[noisy_d].sum()); fp = int((~dm[noisy_d]).sum()); fn = int((~rm[r["noisy"]]).sum())
    m = r["morphsq"]
    return dict(record=name, snr=int(name[4:].replace("_", "-")),
                morphsq_noisy=float(np.nanmean(m[r["noisy"]])), morphsq_clean=float(np.nanmean(m[~r["noisy"]])),
                beats_noisy=int(r["noisy"].sum()), share_ge_01_noisy=float(np.nanmean(m[r["noisy"]] >= 0.1)),
                PPV=tp / (tp + fp), FNR=fn / (tp + fn))


# ---------------------------------------------------------------- check of the eplimited port

MITDB = "mitdb/1.0.0"


def mitdb_check(name):
    """eplimited on the first channel of one MIT-BIH Arrhythmia Database record against its beat
    annotations: as OSEA was developed (the unfiltered signal at 200 units per mV, the records' own
    ADC scale) and as this entry runs it (the 3 to 20 Hz bandpassed signal, median scaling).
    Matching tolerance 150 ms (the usual one for QRS detection, ANSI/AAMI EC57; standard choice)
    and 50 ms."""
    rec = wfdb.rdrecord(name, pn_dir=MITDB, channels=[0])
    ann = wfdb.rdann(name, "atr", pn_dir=MITDB)
    keep = np.array([s in BEAT_SYMBOLS for s in ann.symbol])
    beats = np.asarray(ann.sample)[keep]
    x, fs = rec.p_signal[:, 0], rec.fs
    out = dict(record=name, beats=int(beats.size))
    for label, d in (("osea", eplimited(x, fs, 200.0, fixed=True)),
                     ("entry", eplimited(bandpass(np.nan_to_num(x), fs), fs))):
        for tol_ms in (150, 50):
            dm, rm = match(d, beats, int(round(tol_ms / 1000 * fs)))
            out[f"{label}_TP_{tol_ms}"] = int(dm.sum())
            out[f"{label}_FP_{tol_ms}"] = int((~dm).sum())
            out[f"{label}_FN_{tol_ms}"] = int((~rm).sum())
    return out
