"""Two published beat detectors, ported from MATLAB to Python. They find the peaks and troughs of the pulses in a PPG.

Each port follows its source line by line, and keeps its source's licence:

- `delineator`: Li, Dong and Vai (2010), reference 18 of Pimentel et al. (2017). Source: delineator.m, revision
  2.0.5, MATLAB Central File Exchange 29484, copyright (c) 2010, LI Bing Nan, all rights reserved, BSD 2-clause
  licence, as also carried by https://github.com/peterhcharlton/ppg-beats at commit
  c397be7afc0d8a1601a85cd673718372e40f1f59 (source/pwd_beat_detector.m). The search for the dicrotic notch, which
  nothing here uses, is left out.
- `qppg`: Zong et al. (2003), reference 19, as its users adapted it to the PPG. Source: qppg.m, from wabp.c,
  copyright (C) 1998-2010 Wei Zong, GNU General Public License, version 2 or later, in
  https://github.com/cliffordlab/PhysioNet-Cardiovascular-Signal-Toolbox at commit
  eec46e75e0b95c379ecb68cb0ebee0c4c9f54605 (Tools/PPG_Tools).
- `wabp`: the same algorithm for arterial pressure. Source: run_wabp.m, James Sun (2005), GNU General Public
  License, version 3 or later, same repository and commit (Tools/BP_Tools).

The ports were compared with these sources run in GNU Octave 11.3, on 80 windows of 32 s (56 from 14 BIDMC recordings, 24
from 6 CapnoBase recordings). `smooth` and `besself`, which Octave's core lacks, were written for it. `qppg` gives the
source's beats in all 80 and `wabp` in the 56 at 125 Hz. `delineator` gives its peaks in 79 and its troughs in 75; the
others have stretches where the PPG does not change, and there rounding errors of 1e-16 decide which sample is taken.

BSD 2-clause licence of `delineator`. Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:
* Redistributions of source code must retain the above copyright notice, this list of conditions and the following
  disclaimer.
* Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following
  disclaimer in the documentation and/or other materials provided with the distribution.
THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES,
INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY,
WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
"""
import numpy as np
from numba import njit
from scipy import signal


@njit(cache=False)
def _smooth(x):
    """MATLAB smooth(x): five-point moving average, narrower at the ends."""
    n, y = len(x), np.empty(len(x))
    for i in range(n):
        h = min(2, i, n - 1 - i)
        y[i] = x[i - h:i + h + 1].mean()
    return y


@njit(cache=False)
def _loc(x, a, b):
    """Minimum and maximum of x[a..b] with their (first) positions."""
    ia = ib = a
    for j in range(a, b + 1):
        if x[j] > x[ib]:
            ib = j
        elif x[j] < x[ia]:
            ia = j
    return ia, ib


@njit(cache=False)
def _delineate(x, d, fs):
    # Arrays are 1-based here (index 0 unused), to follow the MATLAB source line by line.
    n = len(x) - 1
    step, close = 2 * fs, int(np.floor(0.1 * fs))
    tk = 10 if n > 12 * fs else 5 if n > 7 * fs else 2 if n > 4 * fs else 1
    if tk > 1:
        tatom, th = n // (tk + 2), 0.0
        for j in range(1, tk + 1):
            a, b = _loc(x, j * tatom, j * tatom + fs)
            th += (x[b] - x[a]) / tk
    else:
        a, b = _loc(x, close, n)
        th = x[b] - x[a]
    lt = 0.4 * th
    peaks, onsets = [0], [0]
    di = close
    while di < n:
        tmin = tmax = x[di]
        ti = tp = to = di
        while ti < n:
            if ti - di > step:
                ti = di
                th = 0.6 * th
                if th <= lt:
                    th = 2.5 * lt
                break
            if d[ti - 1] * d[ti + 1] <= 0:
                jk, jj = min(ti + 5, n), max(ti - 5, 1)
                if jk - ti >= 5:
                    k = ti
                    while k < jk and d[k] == 0:
                        k += 1
                    if k == jk:
                        break
                if d[jj] < 0:
                    if d[jk] > 0:
                        a, b = _loc(x, jj, jk)
                        if abs(a - ti) <= 2:
                            tmin, to = x[a], a
                elif d[jj] > 0:
                    if d[jk] < 0:
                        a, b = _loc(x, jj, jk)
                        if abs(b - ti) <= 2:
                            tmax, tp = x[b], b
                if tmax - tmin > 0.4 * th and tmax - tmin < 2 * th and tp > to:
                    m, mi = x[to], to
                    for k in range(tp, to, -1):
                        if x[k] < m:
                            m, mi = x[k], k
                    tmin, to = m, mi
                    if len(peaks) > 1:
                        if to - peaks[-1] < 3 * close:
                            ti = di
                            th = 2.5 * lt
                            break
                        if tp - peaks[-1] > step:
                            peaks.pop()
                            onsets.pop()
                    peaks.append(tp)
                    onsets.append(to)
                    ti += close
                    break
            ti += 1
        di = ti + 1
    return np.array(peaks[1:]), np.array(onsets[1:])


def delineator(x, fs):
    """Li et al. (2010): peaks and troughs (onsets), as 0-based samples of x."""
    b, a = signal.bessel(3, 25 * 2 / fs, analog=True, norm="phase")   # MATLAB besself(3, 25*2/fs)
    b = np.r_[np.zeros(len(a) - len(b)), b]
    y = _smooth(10 * signal.lfilter(b, a, x))
    d = np.r_[0.0, np.diff(y)]
    d[0] = d[1]
    d = _smooth(100 * d)
    p, o = _delineate(np.r_[0.0, y], np.r_[0.0, d], int(round(fs)))
    if not len(p):
        return p, o
    return np.maximum(p - 3, 1) - 1, np.maximum(o - 3, 1) - 1


@njit(cache=False)
def _round(v):
    """MATLAB round for positive numbers: halves go up."""
    return int(np.floor(v + 0.5))


@njit(cache=False)
def _qppg(x, z, fs):
    # x is the scaled signal and z the slope sum, both 1-based (index 0 unused).
    # Before the first sample the source reads empty slots of its buffer, so the slope sum is 0 there.
    n = len(x) - 1
    eye, expect, learn = _round(fs * 0.34), _round(fs * 2.5), fs * 8
    m = min(1 + 8 * fs, n)
    t0 = z[1:m + 1].mean()
    ta, t1, learning, timer = 3 * t0, 2 * t0, True, 0
    r4, r24, r16 = _round(0.04 * fs), _round(0.024 * fs), _round(0.016 * fs)
    out, t = [0], 1
    while t <= n:
        if learning:
            if t > 1 + learn:
                learning, t1, t = False, t0, 1
            else:
                t1 = 2 * t0
        v = z[t]
        if v > t1:
            timer = 0
            hi, tmax = v, t
            for k in range(t + 1, min(t + eye - 1, n) + 1):
                if z[k] > hi:
                    hi, tmax = z[k], k
            if hi == v:
                t += 1
                continue
            lo, a = v, int(np.ceil(t - eye / 2 + 1))
            for k in range(tmax, a - 1, -1):
                zk = z[k] if k > 0 else 0.0
                if zk < lo:
                    lo = zk
            if hi > lo + 10:
                onset, tpq, lim = (hi - lo) / 100 + 2, t - r4, (hi - lo) * 2 / 3
                k = tmax
                while k > a and (z[k] if k > 0 else 0.0) >= lim:
                    k -= 1
                b = int(np.ceil(t - eye / 2 + r24))
                while k >= b:
                    if (z[k] if k > 0 else 0.0) - (z[k - r24] if k > r24 else 0.0) < onset:
                        tpq = k - r16
                        break
                    k -= 1
                val = tpq                      # before the first sample: the source records no beat
                if val > 0:
                    for q in range(max(2, tpq - _round(0.20 * fs)), min(tpq + _round(0.05 * fs), n - 1) + 1):
                        if x[val] > x[q] and x[q] <= x[q - 1] and x[q] <= x[q + 1]:
                            val = q
                if not learning and val > out[-1]:
                    out.append(val)
                ta += (hi - ta) / 10
                t1 = ta / 3
                t = max(tpq + eye, t)
        elif not learning:
            timer += 1
            if timer > expect and ta > 5:
                ta -= 1
                t1 = ta / 3
        t += 1
    return np.array(out[1:])


def _slope_sum(x, w):
    d = np.maximum(np.diff(x, prepend=x[0]), 0)
    c = np.r_[0.0, np.cumsum(d)]
    k = np.arange(1, len(x) + 1)
    return c[k] - c[np.maximum(k - w, 0)]


def qppg(x, fs):
    """Zong et al. (2003) as adapted to the PPG (qppg.m): pulse onsets, as 0-based samples."""
    fs = int(round(fs))
    if np.ptp(x) == 0:
        return np.array([], int)
    y = (x - x.min()) / np.ptp(x) * 4000 - 2000
    z = np.r_[0.0, 0.0, _slope_sum(y, _round(fs * 0.17))[:-1]]    # the source's slope sum lags one sample
    return _qppg(np.r_[0.0, y], z, fs) - 1


def wabp(x, fs):
    """Zong et al. (2003) as run_wabp.m has it, at 125 Hz on the PPG scaled to 80 to 120. Onsets, 0-based."""
    if np.ptp(x) == 0:
        return np.array([], int)
    if fs != 125:
        x = np.interp(np.arange(0, len(x) / fs, 1 / 125), np.arange(len(x)) / fs, x)
    raw = ((x - x.min()) / np.ptp(x) * 40 + 80) * 20 - 1600
    y = signal.lfilter([1, 0, 0, 0, 0, -2, 0, 0, 0, 0, 1], [1, -2, 1], raw) / 24 + 30
    y = (y[3:] + 1600) / 20
    s = np.r_[0, 0, np.convolve(np.ones(16), np.maximum(np.diff(y), 0))]
    ta = 3 * s[:1000].mean()
    avg, lock, timer, out = ta / 3, 0, 0, []
    for t in range(49, len(s) - 17):
        lock, timer = lock - 1, timer + 1
        if lock < 1 and s[t] > avg + 5:
            timer = 0
            hi, lo = s[t:t + 17].max(), s[t - 16:t + 1].min()
            if hi > lo + 10:
                k = np.flatnonzero(np.diff(s[t - 17:t + 1]) < 0.01 * hi)
                if len(k):
                    out.append(k[-1] + t - 16)
                ta += 0.1 * (hi - ta)
                avg, lock = ta / 3, 32
        if timer > 312:
            ta -= 1
            avg = ta / 3
    return np.unique(np.maximum(np.round((np.array(out, float) - 2) * fs / 125), 0).astype(int))
