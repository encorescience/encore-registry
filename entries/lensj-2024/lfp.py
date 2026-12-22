"""LFP measures for the CA1 and visPOR tetrode recordings of EBRAINS 6B00-3N8 (v1).

Parameters come from the claims file's shared method [L], which cites Methods, Electrophysiology
analysis, of Lensjo et al. (2025): ripples 130 to 250 Hz, 15 to 200 ms, merged within 30 ms; spindles
12 to 15 Hz, 200 to 2000 ms, merged within 100 ms; Hilbert amplitude; thresholds 2 and 5 SD.
Order of the steps (threshold, merge, peak, duration) and the third-order Butterworth filter follow
bz_FindRipples.m (buzcode, commit e615663b). Standard choices of this entry: the signal is decimated
from 4800 to 1200 Hz before filtering (it was low-pass filtered at 500 Hz when recorded), and filters
run forward and backward.
"""

from __future__ import annotations

import numpy as np
from scipy import signal
from scipy.fft import next_fast_len

FS = 4800.0
Q = 4                          # decimation; all event detection runs at FS / Q = 1200 Hz
FSD = FS / Q
RIPPLE = dict(band=(130, 250), dur=(0.015, 0.200), merge=0.030)
SPINDLE = dict(band=(12, 15), dur=(0.200, 2.000), merge=0.100)
LOW, HIGH = 2.0, 5.0           # SD above the mean of the amplitude


def band(x, lo_hi, fs=FSD):
    return signal.sosfiltfilt(signal.butter(3, lo_hi, "bandpass", fs=fs, output="sos"), x)


def amplitude(x, lo_hi, fs=FSD):
    y = band(x, lo_hi, fs)
    return np.abs(signal.hilbert(y, next_fast_len(len(y))))[:len(y)]


def events(amp, spec, rule="a", fs=FSD) -> np.ndarray:
    """Start, stop and peak sample of each event. Rule (a): bounds at 2 SD and a peak above 5 SD;
    rule (b): bounds at 2 SD and a peak between 2 and 5 SD."""
    z = (amp - amp.mean()) / amp.std()
    up = np.flatnonzero(np.diff(np.r_[0, (z > LOW).astype(np.int8), 0]))
    s, e = up[::2], up[1::2]
    if not len(s):
        return np.zeros((0, 3), int)
    gap = np.r_[True, (s[1:] - e[:-1]) >= spec["merge"] * fs]
    s, e = s[gap], e[np.r_[gap[1:], True]]
    pk = np.array([a + np.argmax(z[a:b]) for a, b in zip(s, e)])
    d = (e - s) / fs
    keep = (d >= spec["dur"][0]) & (d <= spec["dur"][1])
    keep &= z[pk] > HIGH if rule == "a" else z[pk] <= HIGH
    return np.c_[s, e, pk][keep]


def joint(ripples, spindles, fs=FSD, window=0.025) -> dict:
    """Share of spindles with a ripple within 25 ms of the center, for each reading of the ripple's time
    (its peak, or any part of it) and of the spindle's center (midpoint, amplitude peak)."""
    out, w = {}, window * fs
    for cname, c in (("midpoint", spindles[:, :2].mean(1)), ("peak", spindles[:, 2])):
        if not len(spindles):
            out[f"peak/{cname}"] = out[f"any/{cname}"] = np.nan
            continue
        lo, hi = c[:, None] - w, c[:, None] + w
        r = ripples[None, :, :]
        out[f"peak/{cname}"] = float(((r[..., 2] >= lo) & (r[..., 2] <= hi)).sum() / len(c))
        out[f"any/{cname}"] = float(((r[..., 1] >= lo) & (r[..., 0] <= hi)).sum() / len(c))
    return out


def cross_correlation(ripple_amp, spindle_amp, centers, fs=FSD, half=4.0, step=0.010):
    """Mean Pearson correlation, over spindles, of the spindle-band amplitude in the 4 s either side of a
    spindle center with the ripple-band amplitude in a window slid by up to 4 s in 10-ms shifts."""
    k = int(round(step * fs))
    n = len(ripple_amp) // k
    r = ripple_amp[:n * k].reshape(n, k).mean(1)
    s = spindle_amp[:n * k].reshape(n, k).mean(1)
    h = int(round(half / step))
    c = (np.asarray(centers) / k).astype(int)
    c = c[(c >= 2 * h) & (c < n - 2 * h - 1)]
    lags = np.arange(-h, h + 1) * step
    if not len(c):
        return lags, np.full(len(lags), np.nan), 0
    out = np.zeros(len(lags))
    m = 2 * h + 1
    for i in c:
        a = s[i - h:i + h + 1]
        a = (a - a.mean()) / a.std()
        b = r[i - 2 * h:i + 2 * h + 1]
        cs, c2 = np.cumsum(np.r_[0, b]), np.cumsum(np.r_[0, b * b])
        mean = (cs[m:] - cs[:-m]) / m
        sd = np.sqrt(np.maximum((c2[m:] - c2[:-m]) / m - mean ** 2, 1e-30))
        out += np.correlate(b, a, "valid") / m / sd
    return lags, out / len(c), len(c)


def long_spikes(x, limit, fs=FS, min_ms=10.0) -> int:
    """Number of excursions of |x - median| above `limit` that last longer than 10 ms."""
    d = np.flatnonzero(np.diff(np.r_[0, (np.abs(x - np.median(x)) > limit).astype(np.int8), 0]))
    return int(((d[1::2] - d[::2]) / fs * 1000 > min_ms).sum())


def spectra(ca1, por, fs) -> dict:
    """Welch spectra with 1024-sample windows and 70% overlap (Methods, Electrophysiology analysis)."""
    kw = dict(fs=fs, nperseg=1024, noverlap=717)
    f, p = signal.welch(por, **kw)
    _, pz = signal.welch((por - por.mean()) / por.std(), **kw)
    _, c = signal.coherence(ca1, por, **kw)
    return {"f": f, "z-scored": pz, "total power": p / p.sum(), "coherence": c}


def measure(ca1, por) -> dict:
    """Everything the LFP claims need from one recording's CA1 and visPOR channel."""
    out = {"seconds": len(ca1) / FS}
    r = signal.resample_poly(ca1 - ca1.mean(), 1, Q)
    s = signal.resample_poly(por - por.mean(), 1, Q)
    ra, sa = amplitude(r, RIPPLE["band"]), amplitude(s, SPINDLE["band"])
    found = {rule: (events(ra, RIPPLE, rule), events(sa, SPINDLE, rule)) for rule in "ab"}
    out["ripples (a), spindles (b)"] = {"joint": joint(found["a"][0], found["b"][1])}
    for rule, (R, S) in found.items():
        lags, cc, n = cross_correlation(ra, sa, S[:, :2].mean(1))
        out[rule] = {"swr_n": len(R), "spindle_n": len(S), "swr_rate": len(R) / out["seconds"],
                     "spindle_rate": len(S) / out["seconds"],
                     "swr_ms": np.mean(R[:, 1] - R[:, 0]) / FSD * 1e3 if len(R) else np.nan,
                     "spindle_ms": np.mean(S[:, 1] - S[:, 0]) / FSD * 1e3 if len(S) else np.nan,
                     "joint": joint(R, S), "cc": cc, "cc_n": n, "lags": lags}
    out["spectra"] = {"4800 Hz": spectra(ca1, por, FS),
                      "1250 Hz": spectra(signal.resample_poly(ca1 - ca1.mean(), 25, 96),
                                         signal.resample_poly(por - por.mean(), 25, 96), 1250.0)}
    out["max_abs"] = {n: float(np.abs(x - np.median(x)).max()) for n, x in (("CA1", ca1), ("visPOR", por))}
    out["spikes"] = {(n, lim): long_spikes(x, lim) for n, x in (("CA1", ca1), ("visPOR", por))
                     for lim in (200.0, 1000.0)}
    return out


def pick_channels(reader, f, seconds=20.0, parts=5) -> dict:
    """The CA1 channel with the largest ripple-band power and the visPOR channel with the largest
    spindle-band power, from five 20-s stretches spread over the recording ([L]: the channel is open, and
    the one with the largest band power is a standard choice)."""
    n = f["arrays"]["ElectricalSeries"]["shape"][1]
    x = segments(reader, f, seconds, parts)
    out = {}
    for area, band_, name in (("CA1", RIPPLE["band"], "ripple"), ("visPOR", SPINDLE["band"], "spindle")):
        ch = [i for i, l in enumerate(f["location"]) if area.lower() in l.lower()]
        p = [np.mean([band(signal.resample_poly(s[c] - s[c].mean(), 1, Q), band_).std() for s in x]) for c in ch]
        out[area] = {"channels": ch, "band sd": np.round(p, 2).tolist(), "chosen": ch[int(np.argmax(p))]}
    out["samples"] = n
    return out


def segments(reader, f, seconds=20.0, parts=5) -> list:
    """Stretches of all channels, evenly spread. Channels are stored one after the other."""
    w = f["arrays"]["ElectricalSeries"]
    nch, n = w["shape"]
    k = int(min(seconds * FS, n // parts))
    size = np.dtype(w["dtype"]).itemsize
    starts = [int(a) for a in np.linspace(0, n - k, parts)]
    ranges = [(w["offset"] + (c * n + a) * size, w["offset"] + (c * n + a + k) * size) for a in starts for c in range(nch)]
    raw = [np.frombuffer(b, w["dtype"]) for b in reader._get(f["name"], ranges)]
    scale = f["conversion"] * 1e6         # to microvolts
    return [np.array(raw[i * nch:(i + 1) * nch]) * scale for i in range(parts)]


def session(pair) -> dict:
    """One session from its two files (runs 09 and 10): whether they hold the same recording, and the
    measures of run 09 on the chosen channels and on the first channel of each area."""
    import ebrains_stream as es
    f, g = pair
    reader = es.Reader(12)
    same_parts = all(np.array_equal(a, b) for a, b in zip(segments(reader, f), segments(reader, g)))
    pick = pick_channels(reader, f)
    a, b = pick["CA1"]["chosen"], pick["visPOR"]["chosen"]
    a1, b1 = pick["CA1"]["channels"][0], pick["visPOR"]["channels"][0]
    scale = f["conversion"] * 1e6
    data = {c: reader.array(f, "ElectricalSeries", rows=(c, c + 1))[0] * scale for c in {a, b, a1, b1}}
    same = np.array_equal(data[a], reader.array(g, "ElectricalSeries", rows=(a, a + 1))[0] * scale)
    out = {k: f[k] for k in ("subject", "day", "injection", "location")}
    out.update({"same parts": same_parts, "same channel": same, "pick": pick, "seconds": pick["samples"] / FS,
                "max power": measure(data[a], data[b])})
    out["first"] = out["max power"] if (a, b) == (a1, b1) else measure(data[a1], data[b1])
    return out
