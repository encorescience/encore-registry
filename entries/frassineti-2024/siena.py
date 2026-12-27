"""Read the Siena Scalp EEG Database (physionet:siena-scalp-eeg/1.0.0) and compute brain-heart interplay (BHI)
with the synthetic data generation (SDG) model, for Frassineti et al. (2024), doi:10.1162/netn_a_00367.

Where each parameter comes from:
- windows, bands, 1 to 32 Hz FIR filter, 4 Hz cubic RR interpolation, medium artifact correction: the criterion of
  claim fig1-htb-lf-widespread, which cites the paper's Methods (Signal Preprocessing; Directional Brain-Heart
  Interplay Assessment).
- the SDG model: ports of BHImodel.m (commit f538e7a, 2019; reading A) and of SDGM_LFHF.m, BHImodel_wT.m and
  BHI_InsideModel.m (commit 99069a5, 2025; reading B) of
  github.com/CatramboneVincenzo/Brain-Heart-Interaction-Indexes, as the same criterion says.
- smoothing windows of the smoothed pseudo Wigner-Ville distribution: the defaults of MATLAB's wvd, from its
  documentation (mathworks.com/help/signal/ref/wvd.html, twin and fwin). Both are Kaiser windows with beta 20. For N
  samples twin has round(2N/10) points on a time grid of 2N points, a tenth of the signal. fwin has N/2 points where the
  longest one allowed, N - 1, spans every lag from -N to N, so the default spans lags up to half the signal's length.
  The page does not give the spacing of fwin's points in words; a window half as long is run as a variant (Aq).
- standard choices, which the paper leaves open and the criterion says to set to a standard: the FIR length (Hamming,
  1691 taps at 512 Hz, a 1 Hz transition), resampling the filtered EEG to 128 Hz, the R-peak detector, the recorded
  EEG reference, no EEG artifact rejection, and the equivalent of the Kubios "medium" correction (an interval more
  than 0.25 s, scaled by the mean interval, from the local median is replaced by cubic interpolation).
"""
import re
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import requests
from scipy import signal, stats
from scipy.interpolate import CubicSpline, PchipInterpolator

DATASET = "siena-scalp-eeg"
VERSION = "1.0.0"
BASE = f"https://physionet.org/files/{DATASET}/{VERSION}/"
FS = 512            # Hz, sampling rate stated by the lists and by every EDF header
FE = 128            # Hz, rate of the filtered EEG
SUBJECTS = ["PN00", "PN01", "PN03", "PN05", "PN06", "PN07", "PN09", "PN10", "PN11", "PN12", "PN13", "PN14", "PN16", "PN17"]
CHANNELS = ("Fp1 F3 C3 P3 O1 F7 T3 T5 Fc1 Fc5 Cp1 Cp5 F9 Fz Cz Pz Fp2 F4 C4 P4 O2 F8 T4 T6 Fc2 Fc6 Cp2 Cp6 F10").split()
PN10_LACKS = "Fc1 Fc5 Cp1 Cp5 F9 Fc2 Fc6 Cp2 Cp6 F10".split()   # Methods, Siena Scalp EEG Database
BANDS = {"delta": (1, 4), "theta": (4, 8), "alpha": (8, 12), "beta": (12, 30)}
HRV = {"LF": (0.04, 0.15), "HF": (0.15, 0.40)}

# ---------------------------------------------------------------- reading


def fetch(path, start=None, stop=None, tries=6):
    """Bytes of a file of the pinned version; PhysioNet redirects to its public S3 bucket."""
    headers = {} if start is None else {"Range": f"bytes={start}-{stop - 1}"}
    for k in range(tries):
        try:
            r = requests.get(BASE + path, headers=headers, timeout=120)
            r.raise_for_status()
            if start is None or len(r.content) == stop - start:
                return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
        time.sleep(2 ** k)
    raise IOError(path)


def edf_header(path):
    """The EDF header: start time (s of the day), number of 1 s records, labels, units and scaling."""
    head = fetch(path, 0, 256)
    ns = int(head[252:256])
    h = head + fetch(path, 256, 256 * (ns + 1))
    col = lambda o, w: [h[256 + o * ns + i * w:256 + o * ns + (i + 1) * w].decode("latin1").strip() for i in range(ns)]
    hh, mm, ss = map(int, h[176:184].decode().split("."))
    out = dict(path=path, start=hh * 3600 + mm * 60 + ss, n=int(h[236:244]), record_s=float(h[244:252]), ns=ns,
               bytes=int(h[184:192]), labels=col(0, 16), unit=col(96, 8), prefilter=col(136, 80),
               rate=list(map(int, col(216, 8))))
    pmin, pmax, dmin, dmax = (np.array(col(o, 8), float) for o in (104, 112, 120, 128))
    out["gain"] = (pmax - pmin) / (dmax - dmin)
    out["offset"] = pmin - dmin * out["gain"]
    return out


def channel_index(h):
    """Position of each of the paper's 29 channels, matched by name whatever the case."""
    low = [x.lower().replace("eeg ", "") for x in h["labels"]]
    return [low.index(c.lower()) for c in CHANNELS]


def ecg_index(h):
    """The channels the lists call EKG 1 and EKG 2 are labelled '1' and '2'; some files also have an 'EKG EKG'."""
    return {name: h["labels"].index(lab) for name, lab in (("1", "1"), ("2", "2"), ("EKG", "EKG EKG")) if lab in h["labels"]}


def read(h, t0, t1, idx):
    """Physical values (channels x samples) from second t0 to t1 of a recording; both are whole seconds."""
    rec = h["ns"] * FS * 2
    raw = fetch(h["path"], h["bytes"] + t0 * rec, h["bytes"] + t1 * rec)
    x = np.frombuffer(raw, "<i2").reshape(t1 - t0, h["ns"], FS)[:, idx]
    x = x.transpose(1, 0, 2).reshape(len(idx), -1).astype("f4")
    return x * h["gain"][idx][:, None].astype("f4") + h["offset"][idx][:, None].astype("f4")


def seizure_lists():
    """Every seizure of the Seizures-list files as written, one dict each, in seconds of the day."""
    t = lambda s: (lambda v: v[0] * 3600 + v[1] * 60 + v[2])([int(x) for x in re.findall(r"\d+", s.replace(" ", ""))[:3]])
    out = []
    for sub in SUBJECTS:
        text = fetch(f"{sub}/Seizures-list-{sub}.txt").decode("latin1")
        cur = {}
        for line in text.splitlines():
            m = re.match(r"\s*(File name|Registration start time|Registration end time|Seizure start time|Start time|"
                         r"Seizure end time|End time|Seizure n)\s*:?\s*(.*)", line, re.I)
            if not m:
                continue
            key, val = m.group(1).lower(), m.group(2)
            if key == "file name":
                cur["file"] = val.strip()
            elif key == "registration start time":
                cur["reg0"] = t(val)
            elif key == "registration end time":
                cur["reg1"] = t(val)
            elif key in ("seizure start time", "start time"):
                cur["on"] = t(val)
            elif key in ("seizure end time", "end time"):
                out.append(dict(cur, off=t(val), subject=sub, n=1 + sum(o["subject"] == sub for o in out)))
    return out


FILE_FIX = {"PN01.edf": "PN01-1.edf", "PN11-.edf": "PN11-1.edf"}   # names in the lists that are not file names


def events(lists, headers):
    """Seizures in seconds from the start of their recording, using the EDF header's start time."""
    ev = []
    for s in lists:
        name = FILE_FIX.get(s["file"], s["file"].replace("PNO6", "PN06"))
        path = f"{s['subject']}/{name}"
        h = headers[path]
        on, off = (s["on"] - h["start"]) % 86400, (s["off"] - h["start"]) % 86400
        e = dict(subject=s["subject"], n=s["n"], path=path, on=on, off=off, listed_off=off, length=h["n"])
        if off - on > 3600:          # PN00 seizure 3: end listed one hour late, after the recording's end
            e["off"] = off - 3600
        ev.append(e)
    return ev

# ---------------------------------------------------------------- heartbeats


QRS_BANDS = ((8, 30), (15, 40))      # Hz; the higher band helps where a lead also picks up EEG (PN03-1)


def qrs_filter(x, band, fs=FS):
    x = signal.filtfilt(*signal.iirnotch(50, 20, fs), x - np.median(x))
    return signal.sosfiltfilt(signal.butter(3, band, "bandpass", fs=fs, output="sos"), x)


def r_peaks(x, band=QRS_BANDS[0], fs=FS):
    """R peaks of one ECG lead (s from its start), with the correlation of the beats to their median shape."""
    y = qrs_filter(x, band, fs)
    env = np.sqrt(signal.oaconvolve(y ** 2, np.hanning(int(.12 * fs)) / np.hanning(int(.12 * fs)).sum(), "same").clip(0))
    n = len(env)
    # local level: 95th percentile of the envelope in 8 s, every 2 s
    c = np.arange(0, n, 2 * fs)
    lev = np.array([np.percentile(env[max(0, i - 4 * fs):i + 4 * fs], 95) for i in c])
    lev = np.interp(np.arange(n), c, signal.medfilt(lev, 5))
    pk, _ = signal.find_peaks(env, height=.45 * lev, distance=int(.33 * fs))
    if len(pk) < 10:
        return np.array([]), 0.0, np.array([])
    w = int(.06 * fs)
    pk = pk[(pk > 2 * w) & (pk < n - 2 * w)]
    seg = np.stack([y[p - 2 * w:p + 2 * w] for p in pk])
    tmpl = np.median(seg, 0)
    for _ in range(2):                               # align every beat to the median shape
        lag = np.array([np.argmax(np.correlate(y[p - 2 * w:p + 2 * w], tmpl[w:-w], "valid")) - w for p in pk])
        pk = np.clip(pk + lag, 2 * w, n - 2 * w)
        seg = np.stack([y[p - 2 * w:p + 2 * w] for p in pk])
        tmpl = np.median(seg, 0)
    pk = pk[np.r_[True, np.diff(pk) > .25 * fs]]
    seg = np.stack([y[p - 2 * w:p + 2 * w] for p in pk])
    r = np.array([np.corrcoef(s, tmpl)[0, 1] for s in seg])
    return pk / fs, float(np.median(r)), r


def correct_rr(tb, medium=.25):
    """Equivalent of the Kubios threshold correction with visual edits replaced by rules. An interval is an artifact
    when it is more than `medium` s (times the median interval in s) from the median of the 11 intervals around it.
    An extra beat (two intervals that make one normal one) is dropped, a gap that fits whole beats is filled with
    evenly spaced ones, and any other artifact is replaced by cubic interpolation.
    Returns beat times, intervals and the fraction of intervals that were changed."""
    def local(rr):
        return np.median(np.lib.stride_tricks.sliding_window_view(np.pad(rr, 5, mode="reflect"), 11), 1)
    tb = np.asarray(tb, float)
    n0, changed = len(tb), 0
    thr = medium * np.median(np.diff(tb))
    for _ in range(4):                               # extra beats
        rr = np.diff(tb)
        m = local(rr)
        drop = [i + 1 for i in range(len(rr) - 1) if min(rr[i], rr[i + 1]) < m[i] - thr and rr[i] + rr[i + 1] < m[i] + thr]
        drop = [d for k, d in enumerate(drop) if k == 0 or d - drop[k - 1] > 1]
        if not drop:
            break
        changed += len(drop)
        tb = np.delete(tb, drop)
    rr = np.diff(tb)
    m = local(rr)
    add = []
    for i in range(len(rr)):                         # missed beats
        k = int(round(rr[i] / m[i]))
        if k >= 2 and abs(rr[i] / k - m[i]) < thr:
            add += list(tb[i] + rr[i] * np.arange(1, k) / k)
    changed += len(add)
    tb = np.sort(np.r_[tb, add])
    rr = np.diff(tb)
    bad = np.abs(rr - local(rr)) > thr
    t = tb[1:]
    if bad.any():                                    # the rest, such as ectopic beats
        rr = rr.copy()
        rr[bad] = np.interp(t[bad], t[~bad], rr[~bad])
        f = PchipInterpolator(t[~bad], rr[~bad], extrapolate=False)(t[bad])
        rr[bad] = np.where(np.isnan(f), rr[bad], f)
    return t, rr, (changed + bad.sum()) / n0


def heartbeats(seg):
    """The lead of a segment (EKG 1, EKG 2, their difference, or 'EKG EKG') with the fewest artifacts, and its beats.
    Artifacts are intervals that had to be corrected plus beats that do not look like the others (r < 0.7)."""
    x = dict(zip(seg["leads"], seg["ecg"]))
    x["2-1"] = x["2"] - x["1"]
    best = None
    for lead, v in x.items():
        for band in QRS_BANDS:
            if v.std() < 1:
                continue
            tb, r, each = r_peaks(v, band)
            if len(tb) < 30:
                continue
            t, rr, frac = correct_rr(tb)
            score = frac + np.mean(each < .7)
            if best is None or score < best["score"]:
                best = dict(lead=str(lead), band=band, score=float(score), corrected=float(frac),
                            odd=float(np.mean(each < .7)), t=t + seg["a"], rr=rr, shape_r=r)
    return best

# ---------------------------------------------------------------- segments

_fir = signal.firwin(1691, [1, 32], pass_zero=False, fs=FS, window="hamming")   # standard choice, see the docstring
ME, MC = 5, 30      # s read on each side, for the EEG filter and for the beats next to the edges


def segment(h, t0, t1, eeg=True):
    """EEG (filtered, 128 Hz) and beats of seconds t0 to t1 of a recording. Reads 30 s more on each side."""
    a, b = max(0, t0 - MC), min(h["n"], t1 + MC)
    ecg = ecg_index(h)
    x = read(h, a, b, channel_index(h) * eeg + list(ecg.values()))
    out = dict(t0=t0, t1=t1, a=a, leads=list(ecg), ecg=x[-len(ecg):])
    if eeg:
        lo, hi = max(a, t0 - ME), min(b, t1 + ME)
        y = signal.oaconvolve(x[:29, (lo - a) * FS:(hi - a) * FS], _fir[None], "same", axes=1)[:, (t0 - lo) * FS:]
        out["eeg"] = y[:, :(t1 - t0) * FS:FS // FE].astype("f4")
    return out

# ---------------------------------------------------------------- power series


def _band_edge(fs, n, lag=.5):
    """Integral over frequency of the Fourier transform of the lag window (Kaiser, beta 20), which reaches lags of
    `lag` times the signal's length: a half by default, see the docstring of the module."""
    T = lag * n / fs
    tau = np.arange(1, int(lag * n) + 1) / fs
    h = np.i0(20 * np.sqrt(np.clip(1 - (tau / T) ** 2, 0, 1))) / np.i0(20)
    f = np.linspace(-8, 8, 321) * np.sqrt(20) / (2 * np.pi * T)
    c = .5 + f / fs + np.array([(h * np.sin(2 * np.pi * v * tau) / (np.pi * tau)).sum() / fs for v in f])
    return lambda v: np.interp(v, f, c, left=0, right=1)


def spwv_power(x, fs, bands, t_out, window_s=None, lag=.5):
    """Power in each band over time, from the smoothed pseudo Wigner-Ville distribution of each row of x with the
    default windows of MATLAB's wvd. Computed exactly in the ambiguity domain: the time window (a tenth of the signal,
    Kaiser beta 20) keeps only the lowest frequency differences.
    window_s sets another length of the time window, lag another reach of the lag window. Returns bands x rows x times."""
    x = np.atleast_2d(x) - np.mean(np.atleast_2d(x), 1, keepdims=True)
    n = x.shape[1]
    nf = int(np.ceil((1 + lag) * n / 2) * 2)             # long enough that no lag inside the window wraps around
    X = np.fft.fft(signal.hilbert(x, axis=1), nf, axis=1) / np.sqrt(nf)
    df = fs / nf
    Tg = window_s / 2 if window_s else .05 * n / fs         # half length of the time window, s
    u = np.linspace(-Tg, Tg, 2001)
    g = np.i0(20 * np.sqrt(np.clip(1 - (u / Tg) ** 2, 0, 1)))
    g /= g.sum()
    kmax = int(np.ceil(6 * np.sqrt(20) / (2 * np.pi * Tg) / df))
    edge = _band_edge(fs, n, lag)
    top = min(nf // 2, int(np.ceil((max(b for _, b in bands) * 1.3 + 9 * np.sqrt(20) / (2 * np.pi * lag * n / fs)) / df)) + kmax)
    X = np.concatenate([X[:, -kmax:], X[:, :top]], 1)       # a few negative bins, reached by the frequency differences
    top += kmax
    if fs > 4:
        X = X.astype("c8")                                  # enough for the EEG, and twice as fast
    out = np.zeros((len(bands), x.shape[0], len(t_out)))
    f0 = (np.arange(top) - kmax) * df
    for k in range(kmax + 1):
        G = (g * np.cos(2 * np.pi * k * df * u)).sum()
        prod = X[:, k:] * X[:, :top - k].conj()
        f = f0[:top - k] + k * df / 2
        M = np.stack([edge(b - f) - edge(a - f) for a, b in bands]).astype(X.real.dtype)
        c = prod @ M.T * G                                  # rows x bands
        w = np.exp(2j * np.pi * k * df * t_out)
        out += (1 if k == 0 else 2) * np.einsum("rb,t->brt", c, w).real
    return out


def bandpower(eeg, step, l):
    """MATLAB bandpower of 2 s windows every `step` samples (SDGM_LFHF.m): Hamming periodogram summed over the bins
    from the last at or below the lower edge to the first at or above the upper edge. Returns bands x rows x windows."""
    w = 2 * FE
    ham = np.hamming(w).astype("f4")
    out = np.empty((4, eeg.shape[0], l), "f4")
    for c in range(eeg.shape[0]):
        seg = np.lib.stride_tricks.sliding_window_view(eeg[c], w)[::step][:l]
        P = np.abs(np.fft.rfft((seg - seg.mean(1, keepdims=True)) * ham, axis=1)) ** 2
        for b, (lo, hi) in enumerate(BANDS.values()):
            out[b, c] = P[:, int(lo * 2):int(hi * 2) + 1].sum(1)       # bins are 0.5 Hz apart
    return out

# ---------------------------------------------------------------- the SDG model


def arx(Y, u, w):
    """b1 of y(t) = a y(t-1) + b1 u(t-1), least squares in every window of w + 1 samples (MATLAB arx, orders [1 1 1])."""
    sw = lambda v: np.lib.stride_tricks.sliding_window_view(v, w, axis=-1)
    y0, y1, u0 = Y[..., :-1], Y[..., 1:], np.broadcast_to(u[:-1], Y[..., :-1].shape)
    s = lambda a, b: sw(a * b).sum(-1)
    yy, uu, yu, y1y, y1u = s(y0, y0), s(u0, u0), s(y0, u0), s(y1, y0), s(y1, u0)
    det = yy * uu - yu ** 2
    return (y1u * yy - y1y * yu) / np.where(det == 0, np.nan, det)


def poincare(t, rr, dur, win=15):
    """CS and CP of the IPFM model in 15 s windows moved by 1 s (the loop shared by BHImodel.m and BHImodel_wT.m).
    t is the time of each beat in the window; the code takes the cumulative sum of the intervals, which is the same
    when no interval was corrected."""
    wl, wh = 2 * np.pi * .1, 2 * np.pi * .25
    n = int(t[-1] - win)
    out = np.empty((2, n))
    for i in range(n):
        a = np.searchsorted(t, i, "right")
        b = np.searchsorted(t, max(i, 1 if i == 0 else 0) + win, "right") - 1
        r = rr[a:b + 1]
        HR = 1 / r[1:].mean()
        sl, sh = np.sin(wl / (2 * HR)), np.sin(wh / (2 * HR))
        Lp, W = r.max() - r.min(), np.sqrt(2) * np.abs(np.diff(r)).max()
        out[0, i] = (sh * wl * HR / (sl * 4) * Lp - np.sqrt(2) * wl * HR / (8 * sl) * W) / (sh - sl)
        out[1, i] = (-sl * wh * HR / (sh * 4) * Lp + np.sqrt(2) * wh * HR / (8 * sh) * W) / (sh - sl)
    return out


def median_window(Y, w):
    return np.median(np.lib.stride_tricks.sliding_window_view(Y, w, axis=-1), -1)


def model_2019(P, hrv, c, w=15):
    """BHImodel.m (f538e7a) at 1 Hz. P: bands x channels x times, hrv: 2 x times, c: CS and CP.
    Returns rows (LF, HF) x bands x channels x time for BtH and HtB; output index k is at second k + 1."""
    Nt = P.shape[-1]
    Y = np.sqrt(np.clip(P, 0, None))
    cr = [CubicSpline(np.arange(1, len(v) + 1), v)(np.arange(1, Nt + 1)) / v.std(ddof=1) for v in c]
    HtB = np.stack([arx(Y, h / h.std(), w)[..., :Nt - w] / h.std() for h in hrv])
    med = median_window(Y, w + 1)[..., :Nt - w]
    with np.errstate(divide="ignore", invalid="ignore"):
        BtH = np.stack([median_window((v[:Nt - w] - k) / med, w + 1) for v, k in zip(cr, (.25, .24))])
    return BtH, HtB


def model_2025(P, hrv, c, t, punctual=False, w=16):
    """BHImodel_wT.m and BHI_InsideModel.m (99069a5) at 4 Hz: every series scaled to 0 to 1, no constants."""
    mm = lambda v: (v - np.nanmin(v, -1, keepdims=True)) / (np.nanmax(v, -1, keepdims=True) - np.nanmin(v, -1, keepdims=True))
    Y, h = mm(P.astype("f8")), mm(hrv)
    cr = mm(PchipInterpolator(8 + np.arange(1, c.shape[1] + 1), c, axis=1, extrapolate=False)(t))
    with np.errstate(divide="ignore", invalid="ignore"):
        if punctual:
            return (np.stack([np.nanmedian(v / Y, -1) for v in cr])[..., None],
                    np.stack([arx(Y, v, Y.shape[-1] - 1) for v in h]))
        n = Y.shape[-1] - w
        med = median_window(Y, w + 1)[..., :n]
        smooth = lambda v: signal.oaconvolve(v, np.full((1, 1, 1, w // 2), 2 / w), "same", axes=3)
        ok = ~np.isnan(cr[0][:n])
        return smooth(np.stack([v[:n][ok] / med[..., ok] for v in cr])), smooth(np.stack([arx(Y, v, w)[..., :n] for v in h])), t[:n][ok] + 2, t[:n] + 2


def interplay(eeg, beats, t0, dur, minutes=False, only_a=False, power=None):
    """BHI of one window: {reading: 4 x 4 x 29}, rows BtH to LF, BtH to HF, HtB from LF, HtB from HF; columns the bands.
    With minutes, also the medians of each 1 min of the window (time-resolved readings A and B).
    power: EEG and HRV power for model A computed elsewhere, in place of that of this window (see recording_power)."""
    t = beats["t"] - t0
    k = (t >= 0) & (t <= dur)
    ti = np.arange(0, dur, .25)
    rri = CubicSpline(beats["t"] - t0, beats["rr"])(ti)             # cubic interpolation at 4 Hz (Methods)
    c = poincare(t[k], beats["rr"][k], dur)
    flat = eeg.reshape(29, dur, -1).std(2) < .5            # uV; a channel flat for most of a window has no EEG
    dead = flat.mean(1) > .5
    ta = np.arange(1, dur + 1.)
    tb = np.arange((dur - 2) * 4) / 4 + 1
    hb = list(HRV.values())
    out, mins = {}, {}

    def keep(name, BtH, HtB, tB=None, tH=None):
        v = np.concatenate([np.nanmedian(BtH, -1), np.nanmedian(HtB, -1)])
        v[..., dead] = np.nan
        out[name] = v
        if minutes and tB is not None:
            m = np.stack([np.concatenate([np.nanmedian(BtH[..., (tB > a) & (tB <= a + 60)], -1),
                                          np.nanmedian(HtB[..., (tH > a) & (tH <= a + 60)], -1)]) for a in range(0, dur, 60)], -1)
            m[:, :, dead] = np.nan
            mins[name] = m

    P, hrv = power or (spwv_power(eeg, FE, list(BANDS.values()), ta), spwv_power(rri, 4, hb, ta)[:, 0])
    out["negative"] = (float((P[:, ~dead] < 0).mean()), float((hrv < 0).mean()))      # set to 0 before the square root (EEG)
    BtH, HtB = model_2019(P, hrv, c)
    keep("A", BtH, HtB, np.arange(BtH.shape[-1]) + 1, np.arange(HtB.shape[-1]) + 1)
    if minutes:
        out["series"] = (BtH.astype("f4"), HtB.astype("f4"))
        # for the test of EEG amplitude: median amplitude per band and channel, and the heartbeat term alone
        out["amplitude"] = np.where(dead, np.nan, np.median(np.sqrt(np.clip(P, 0, None)), -1))
        v = [CubicSpline(np.arange(1, len(x) + 1), x)(ta) / x.std(ddof=1) - k for x, k in zip(c, (.25, .24))]
        out["heart"] = np.array([np.median(x[:dur - 15]) for x in v])
    if not only_a:
        # variants with the EEG power of model A: half the lag window (Aq), and other smoothing of the HRV power (W5 to W30)
        for name, kw in (("Aq", dict(lag=.25)), ("W10", dict(window_s=10))) + tuple((f"W{w}", dict(window_s=w)) for w in (5, 15, 20, 30) if dur == 600):
            b, a = model_2019(P, spwv_power(rri, 4, hb, ta, **kw)[:, 0], c)
            keep(name, b, a, *((np.arange(b.shape[-1]) + 1, np.arange(a.shape[-1]) + 1) if name in ("Aq", "W10") else ()))
        P4, h4 = bandpower(eeg, FE // 4, len(tb)), spwv_power(rri, 4, hb, tb)[:, 0]
        # variants: the 2019 model with the 2 s EEG power of the 2025 code at 1 Hz, and with the HRV power smoothed by
        # the default window (A2s, 60 s for 10 min) or by shorter ones (A5 to A30); A10 is run on every window
        P1 = bandpower(eeg, FE, dur - 1)
        for name, width in (("A10", 10),) + ((("A2s", None), ("A5", 5), ("A15", 15), ("A20", 20), ("A30", 30)) if dur == 600 else ()):
            b, a = model_2019(P1, spwv_power(rri, 4, hb, ta[:-1], window_s=width)[:, 0], c)
            keep(name, b, a, *((np.arange(b.shape[-1]) + 1, np.arange(a.shape[-1]) + 1) if name == "A10" else ()))
        B, Hh, tB, tH = model_2025(P4, h4, c, tb)
        keep("Bi", B, Hh, tB, tH)
        keep("Bii", *model_2025(P4, h4, c, tb, punctual=True))
    out["minutes"] = mins
    out["dead"] = dead
    return out



def recording_power(h, e):
    """EEG and HRV power of model A in the two 10-min windows of a seizure, as if the Wigner-Ville distribution had been
    computed on the whole recording and cut afterwards. The default time window is then a tenth of the recording (12 min
    for 2 h). Only the data that window reaches are read, so the lag window is that of the part read; both are far
    longer than a period of the slowest band."""
    reach = int(np.ceil(.05 * h["n"]))
    a, b = max(0, e["on"] - 600 - reach), min(h["n"], e["off"] + 600 + reach)
    eeg, ecg = [], []
    for t in range(a, b, 1200):                              # in parts, to keep little in memory
        seg = segment(h, t, min(b, t + 1200))
        i = (t - seg["a"]) * FS
        eeg.append(seg["eeg"])
        ecg.append(seg["ecg"][:, i:i + (seg["t1"] - t) * FS])
    beats = heartbeats(dict(leads=seg["leads"], ecg=np.concatenate(ecg, 1), a=a))
    k = beats["t"] >= a
    ti = np.arange(0, b - a, .25)
    rri = CubicSpline(beats["t"][k] - a, beats["rr"][k])(np.clip(ti, beats["t"][k][0] - a, beats["t"][k][-1] - a))
    t_out = np.concatenate([e["on"] - 600 - a + np.arange(1, 601.), e["off"] - a + np.arange(1, 601.)])
    P = spwv_power(np.concatenate(eeg, 1), FE, list(BANDS.values()), t_out, window_s=.1 * h["n"])
    hrv = spwv_power(rri, 4, list(HRV.values()), t_out, window_s=.1 * h["n"])[:, 0]
    return {"pre": (P[..., :600], hrv[:, :600]), "post": (P[..., 600:], hrv[:, 600:])}

# ---------------------------------------------------------------- one seizure

LENGTHS = (600, 420, 300, 180, 120, 60)      # s; 10 min, and the shorter windows of the Results
MODELS = ("A", "Bi", "Bii")
EXTRA = ("A10", "W10", "Aq")                 # variants of model A run on every window


def seizure(job):
    """All BHI values of one seizure. job: (EDF header, event, whether to do the far windows of the recording)."""
    h, e, far = job
    if far == "later":
        return moved(h, e)
    res = dict(subject=e["subject"], n=e["n"], path=e["path"], ecg={})
    both = e["on"] >= 600 and e["length"] - e["off"] >= 600
    rec = recording_power(h, e) if both else None
    for side in ("pre", "post"):
        a, b = (max(0, e["on"] - 600), e["on"]) if side == "pre" else (e["off"], min(e["length"], e["off"] + 600))
        seg = segment(h, a, b)
        beats = heartbeats(seg)
        res["ecg"][side] = {k: beats[k] for k in ("lead", "band", "score", "corrected", "odd")}
        res["ecg"][side]["hr"] = 60 / float(np.median(beats["rr"]))
        for L in LENGTHS:
            if b - a >= L:
                t0 = b - L if side == "pre" else a
                x = seg["eeg"][:, (t0 - a) * FE:(t0 - a + L) * FE]
                r = interplay(x, beats, t0, L, minutes=L == 600)
                if L == 600:
                    res["minutes", side], res["dead", side], res["negative", side] = r["minutes"], r["dead"], r["negative"]
                    res["amplitude", side], res["heart", side] = r["amplitude"], r["heart"]
                    # model A without the level of the EEG: every channel's amplitude divided by its median in the window
                    res["Alevel", side, L] = np.concatenate([r["A"][:2] * r["amplitude"], r["A"][2:] / r["amplitude"]])
                    if rec:
                        q = interplay(x, beats, t0, L, minutes=True, only_a=True, power=rec[side])
                        res["Arec", side, L], res["minutes", side]["Arec"] = q["A"], q["minutes"]["A"]
                    BtH, HtB = r["series"]
                    for M in LENGTHS[1:]:      # variant: part of the 10-min estimates in place of a shorter window
                        cut = (lambda v: v[..., 600 - M:]) if side == "pre" else (lambda v: v[..., :M])
                        v = np.concatenate([np.nanmedian(cut(BtH), -1), np.nanmedian(cut(HtB), -1)])
                        v[..., r["dead"]] = np.nan
                        res["Asub", side, M] = v
                for m in ("A", "A2s", "A5", "A10", "A15", "A20", "A30", "W5", "W10", "W15", "W20", "W30", "Aq", "Bi", "Bii"):
                    if m in r:
                        res[m, side, L] = r[m]
    if far and e["on"] >= 3600:
        a, b = max(0, e["on"] - 4260), e["on"] - 2940
        seg = segment(h, a, b)
        beats = heartbeats(seg)
        res["ecg"]["far"] = {k: beats[k] for k in ("lead", "band", "score", "corrected", "odd")}
        for name, s0, L in (("ends", -4200, 600), ("starts", -3600, 600), ("ends1", -4260, 300), ("ends2", -3900, 300),
                            ("starts1", -3600, 300), ("starts2", -3240, 300)):
            t0 = e["on"] + s0
            if t0 >= a:
                r = interplay(seg["eeg"][:, (t0 - a) * FE:(t0 - a + L) * FE], beats, t0, L)
                for m in MODELS + EXTRA:
                    res[m, name, L] = r[m]
    return without_pn10(res)


def moved(h, e):
    """Model A for a seizure whose listed times are taken to be 20 s early (see all_seizures)."""
    e = dict(e, on=e["on"] + 20, off=e["off"] + 20)
    res = dict(subject=e["subject"], n=e["n"], path=e["path"])
    for side in ("pre", "post"):
        a = e["on"] - 600 if side == "pre" else e["off"]
        seg = segment(h, a, a + 600)
        beats = heartbeats(seg)
        for L in LENGTHS:
            k = 600 - L if side == "pre" else 0
            r = interplay(seg["eeg"][:, k * FE:(k + L) * FE], beats, a + k, L, minutes=L == 600, only_a=True)
            res["Alater", side, L] = r["A"]
            if L == 600:
                res["minutes", side] = {"Alater": r["minutes"]["A"]}
    return without_pn10(res)


def without_pn10(res):
    if res["subject"] == "PN10":               # the paper uses 19 channels in PN10; the other ten hold no EEG
        lack = [CHANNELS.index(c) for c in PN10_LACKS]
        for k, v in res.items():
            if isinstance(v, np.ndarray) and v.shape[-1:] == (29,) and v.dtype != bool:
                v[..., lack] = np.nan
        for side in ("pre", "post"):
            for v in res.get(("minutes", side), {}).values():
                v[:, :, lack] = np.nan
    return res


def all_seizures(headers, ev, later=()):
    """Every seizure outside PN12 (excluded in the paper), in parallel; the far windows go with a recording's first one.
    later: the (path, number) of seizures that are also analysed 20 s later than listed (variant Alater); for the others
    Alater is the same as A."""
    jobs, seen = [], set()
    for e in ev:
        if e["subject"] != "PN12":
            jobs.append((headers[e["path"]], e, e["path"] not in seen))
            seen.add(e["path"])
    jobs += [(headers[e["path"]], e, "later") for e in ev if (e["path"], e["n"]) in later]
    with ProcessPoolExecutor(4) as ex:
        out = list(ex.map(seizure, jobs))
    k = sum(e["subject"] != "PN12" for e in ev)
    more = {(r["path"], r["n"]): r for r in out[k:]}
    for r in out[:k]:
        m = more.get((r["path"], r["n"]))
        for side in ("pre", "post"):
            for L in LENGTHS:
                if ("A", side, L) in r:
                    r["Alater", side, L] = (m["Alater", side, L] if m else r["A", side, L])
            if ("minutes", side) in r:
                r["minutes", side]["Alater"] = m["minutes", side]["Alater"] if m else r["minutes", side]["A"]
    return out[:k]

# ---------------------------------------------------------------- statistics

_N = """Fp1:Fp2 F3 F7;Fp2:F4 F8;F7:F3 Fc5 T3 F9;F8:F4 Fc6 T4 F10;F9:T3;F10:T4;F3:Fz Fc5 Fc1;F4:Fz Fc6 Fc2;Fz:Fc1 Fc2;
Fc5:Fc1 T3 C3;Fc6:Fc2 T4 C4;Fc1:Fc2 C3 Cz;Fc2:C4 Cz;T3:C3 Cp5 T5;T4:C4 Cp6 T6;C3:Cz Cp5 Cp1;C4:Cz Cp6 Cp2;Cz:Cp1 Cp2;
Cp5:Cp1 T5 P3;Cp6:Cp2 T6 P4;Cp1:Cp2 P3 Pz;Cp2:P4 Pz;T5:P3 O1;T6:P4 O2;P3:Pz O1;P4:Pz O2;Pz:O1 O2;O1:O2"""
NEIGHBOURS = np.zeros((29, 29), bool)          # nearest recorded sites of the 10-10 layout, a standard choice
for _p in _N.replace("\n", "").split(";"):
    _a, _b = _p.split(":")
    for _c in _b.split():
        NEIGHBOURS[CHANNELS.index(_a), CHANNELS.index(_c)] = NEIGHBOURS[CHANNELS.index(_c), CHANNELS.index(_a)] = True


def ranks(d):
    """Signed ranks of paired differences (n x channels), and the standard deviation of their sum under the null, as in
    MATLAB signrank (normal approximation above 15 pairs, zeros dropped, ties averaged, no continuity correction)."""
    ok = np.isfinite(d) & (d != 0)
    R = stats.rankdata(np.where(ok, np.abs(d), np.inf), axis=0) * ok
    return R * np.sign(np.where(ok, d, 0)), np.sqrt((R ** 2).sum(0))


def clusters(sig, sizes=False):
    """Size of the cluster of neighbouring significant channels each channel is in; sig is ... x 29 (boolean)."""
    lab = np.where(sig, np.arange(1, 30), 0)
    for _ in range(29):
        new = np.where(sig, np.maximum(lab, (lab[..., None, :] * NEIGHBOURS).max(-1)), 0)
        if (new == lab).all():
            break
        lab = new
    return np.where(sig, (lab[..., None, :] == lab[..., :, None]).sum(-1), 0)


def test(X, Y, seed=None, nperm=1000, alpha=.01, levels=(.01, .05)):
    """The standard test of X against Y (seizures x 4 x 4 x 29). Returns z (positive: X higher), p, and the signed maps of
    significant channels: 'i' needs a neighbour significant with the same sign (minimum cluster of 2); 'ii.01' and
    'ii.05' also need a cluster larger than expected from random swaps of the two periods within seizures."""
    n, d = len(X), (X - Y).reshape(len(X), -1)
    R, sd = ranks(d)
    z = np.divide(R.sum(0), sd, out=np.zeros(sd.shape), where=sd > 0).reshape(4, 4, 29)
    p = 2 * stats.norm.sf(np.abs(z))
    size = np.maximum(clusters((p < alpha) & (z > 0)), clusters((p < alpha) & (z < 0)))
    out = dict(z=z, p=p, n=np.isfinite(d).sum(0).reshape(4, 4, 29), d=np.nanmedian(np.where(np.isfinite(d), d, np.nan), 0).reshape(4, 4, 29),
               raw=(p < alpha) * np.sign(z), i=(size >= 2) * np.sign(z))
    if seed is not None:
        flips = np.random.default_rng(seed).choice([-1.0, 1.0], (nperm, n))
        zp = (flips @ R / np.where(sd > 0, sd, np.inf)).reshape(nperm, 4, 4, 29)
        big = np.zeros((nperm, 4, 4), int)
        crit = stats.norm.isf(alpha / 2)
        for s in (1, -1):
            m = s * zp > crit
            k = m.sum(-1) >= 2
            c = m.sum(-1).clip(max=1)
            c[k] = clusters(m[k]).max(-1)
            big = np.maximum(big, c)
        pc = (1 + (big[..., None] >= np.maximum(size, 1)).sum(0)) / (nperm + 1)
        for a in levels:
            out[f"ii{a:.2f}"[:2] + f"{a:.2f}"[1:]] = (size >= 2) * (pc <= a) * np.sign(z)
    return out


XY = dict(zip(CHANNELS, [(-.3, .95), (-.35, .5), (-.4, 0), (-.35, -.5), (-.3, -.95), (-.75, .6), (-.95, 0), (-.75, -.6), (-.2, .25), (-.65, .3),
                         (-.2, -.25), (-.65, -.3), (-1.0, .7), (0, .5), (0, 0), (0, -.5), (.3, .95), (.35, .5), (.4, 0), (.35, -.5), (.3, -.95),
                         (.75, .6), (.95, 0), (.75, -.6), (.2, .25), (.65, .3), (.2, -.25), (.65, -.3), (1.0, .7)]))   # for drawing only
