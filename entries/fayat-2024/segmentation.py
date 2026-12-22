"""Checks of the change-point detection of Fayat et al. (S2C and S3 Figs), on EBRAINS:8ATR-V87.

STFT (S3 legend): DPSS window of 1 s, half-bandwidth "125 ms", frequencies up to 30 Hz, z-scored. The
half-bandwidth of a DPSS window is not a time, so two readings are run: 125 ms in samples passed as
the NW of the window (37.5, which gives a bell of about 0.2 s), and the common NW of 2.5.
The penalty of the linear kernel is the one that gives the Gaussian kernel's average segment duration
(claims file, from S3A). The hop is not given; 3 samples (10 ms) is a standard choice, finer than the differences measured.
Oscillation of a shake (assumption, the paper gives no measure): the envelope of the angular velocity
between 14 and 22 Hz (16 to 20 Hz in the Methods, widened as filters are not sharp), from the last
crossing of a fraction of its peak before the peak to the first one after.
"""
import numpy as np
import ruptures as rpt
from scipy.signal import butter, hilbert, sosfiltfilt
from scipy.signal.windows import dpss

from dissect_imu import SR, bandwidth, cpd

HOP = 3


def rand_adjusted(a, b):
    "Adjusted Rand index of two segmentations given by their sorted ends (same last end)."
    e = np.union1d(a, b)
    n = np.diff(np.r_[0, e]).astype(float)
    pair = lambda x: (x * (x - 1) / 2).sum()
    A, B, T = pair(np.diff(np.r_[0, a]).astype(float)), pair(np.diff(np.r_[0, b]).astype(float)), n.sum()
    x = A * B / (T * (T - 1) / 2)
    return (pair(n) - x) / ((A + B) / 2 - x)


def parallel_against_full(Z, gamma, minutes=(0.5, 1, 2, 5, 10, 15)):
    "Adjusted Rand index of the segmentation on windows of some length against that of the whole."
    full = cpd(Z, gamma, chunk=None)
    return {m: rand_adjusted(cpd(Z, gamma, chunk=int(m * 60 * SR)), full) for m in minutes}, len(full)


def stft(w, NW):
    "z-scored magnitude of the STFT of the three angular velocities, frames every HOP samples."
    M = int(SR)
    win = dpss(M, NW)
    x = np.pad(w, ((M // 2, M // 2), (0, 0)))
    f = np.fft.rfftfreq(M, 1 / SR) <= 30
    starts = np.arange(0, len(w), HOP)
    out = []
    for c in range(3):
        v = np.lib.stride_tricks.sliding_window_view(x[:, c], M)[starts]
        out.append(np.concatenate([np.abs(np.fft.rfft(v[i:i + 5000] * win, axis=1)[:, f]) for i in range(0, len(v), 5000)]))
    S = np.concatenate(out, 1)
    return (S - S.mean(0)) / S.std(0)


def oscillation(w, start, end, level, margin=300):
    "Start and end (samples) of the 14 to 22 Hz oscillation of the shake in the segment [start, end)."
    lo, hi = max(start - margin, 0), min(end + margin, len(w))
    sos = butter(3, [14, 22], "bandpass", fs=SR, output="sos")
    e = np.sqrt((np.abs(hilbert(sosfiltfilt(sos, w[lo:hi], axis=0), axis=0)) ** 2).sum(1))
    p = start - lo + e[start - lo:end - lo].argmax()
    b = e < level * e[p]
    left, right = np.flatnonzero(b[:p]), np.flatnonzero(b[p:])
    return lo + (left[-1] + 1 if len(left) else 0), lo + (p + right[0] if len(right) else len(e))


def shake_bursts(w, a, gap=0.3):
    """Shakes found in the signals alone, so that no segmentation favors its own events: runs of samples with
    an angular velocity norm above 1000 deg/s, `gap` s apart at most, in which the norm of anG exceeds 2 g
    (the two limits of the Methods, "Outlier removal"; the gap is a choice made here). Returns (start, end) in samples."""
    i = np.flatnonzero(np.linalg.norm(w, axis=1) > 1000)
    if not len(i):
        return []
    runs = np.split(i, np.flatnonzero(np.diff(i) > gap * SR) + 1)
    g = np.linalg.norm(a, axis=1)
    return [(int(r[0]), int(r[-1]) + 1) for r in runs if g[r[0]:r[-1] + 1].max() > 2]


def shake_chunks(w, shakes, seed, NWs=(37.5, 2.5), levels=(0.1, 0.25, 0.5)):
    """For each 1 min chunk of a block that holds a shake: z-scored gyroscope, STFTs, and events.

    w: angular velocity of the block; shakes: (start, end) of the segments marked as shakes.
    """
    Z = (w - w.mean(0)) / w.std(0)
    g = bandwidth(Z, np.random.default_rng(seed))
    T = {nw: stft(w, nw) for nw in NWs}
    out = []
    for c in sorted({s // 18000 for s, _ in shakes}):
        a, b = c * 18000, min((c + 1) * 18000, len(w))
        ev = [[tuple(x - a for x in oscillation(w, s, e, l)) for l in levels] for s, e in shakes if s // 18000 == c]
        out.append(dict(n=b - a, z=Z[a:b], gamma=g, tf={k: v[a // HOP:b // HOP].astype(np.float32) for k, v in T.items()}, events=ev))
    return out


def gaussian_ends(ch, pen=14):
    return cpd(ch["z"], ch["gamma"], pen=pen, chunk=None)


def linear_ends(ch, nw, pen):
    "Linear kernel on the STFT; the shortest segment is 10 samples, as for the Gaussian kernel."
    b = rpt.KernelCPD(kernel="linear", min_size=4, jump=1).fit(ch["tf"][nw].astype(float)).predict(pen=pen)
    return np.array([HOP * x for x in b[:-1]] + [ch["n"]])


def errors(ch, ends, level):
    """For each shake of a chunk, against the start and the end of its oscillation (ms):
    the distances to the nearest change points, and to the limits of the segment that holds most of it;
    the overlap of that segment with the oscillation (intersection over union); and the number of
    change points inside the oscillation, 50 ms or more from its limits."""
    c, out = np.r_[0, ends], []
    for s, e in (ev[level] for ev in ch["events"]):
        o = np.clip(np.minimum(c[1:], e) - np.maximum(c[:-1], s), 0, None)
        k = o.argmax()
        near = np.abs(c - s).min() + np.abs(c - e).min()
        own = abs(c[k] - s) + abs(c[k + 1] - e)
        out.append([near / SR * 1000, own / SR * 1000, o[k] / (max(c[k + 1], e) - min(c[k], s)),
                    ((c > s + 15) & (c < e - 15)).sum(), (e - s) / SR * 1000])
    return np.array(out).reshape(-1, 5)


def matched_penalty(chunks, nw, target, run=map, steps=9):
    "Penalty of the linear kernel that gives the mean segment duration `target` (s), by bisection."
    lo, hi, total = np.log(50.0), np.log(8000.0), sum(c["n"] for c in chunks) / SR
    for _ in range(steps):
        mid = (lo + hi) / 2
        n = sum(run(_count, [(c, nw, np.exp(mid)) for c in chunks]))
        lo, hi = (mid, hi) if total / n < target else (lo, mid)
    return float(np.exp((lo + hi) / 2))


def _count(a):
    return len(linear_ends(*a))
