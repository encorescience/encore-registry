"""Loading and detectors for CRCNS bst-1, after Nossenson, Magal & Messer (2016).

Data: crcns:bst-1/unversioned (doi:10.6080/K0HT2M77), streamed from the public bucket.

Where each choice comes from ("paper" is doi:10.1016/j.neucom.2015.10.007; "supplement" is its
supplementary material; "code" is MUA_detector_code.zip, distributed with the data set; M1 to M6 are
the shared methods at the head of claims/nossenson-2016.yaml):

- Channel: third column of the code's pn_files2_with_line_numbers_win.csv, read from the zip.
- Stimulus durations Ts: supplement, Table 1. Energy memories: legends of supplement Figure 5 (M4).
- M1: paper 2.3.5. Stop bands of +-10 Hz, one pole pair: code, mua_signal_generation.m.
- Constant offset: the digitized traces sit on a constant of up to 170 counts. The model takes the mean
  to be zero (paper 2.2.1, equation 2), and the code high-pass filters every trace. ASSUMPTION: the
  recording's mean is subtracted. `prep="code"` runs the code's own filtering as a variant.
- M2: paper 3.2.2 (six standard deviations). The code uses five, on the first 10 stimuli.
- Fit windows (steady response from 150 ms after the response onset; no response from 300 ms after
  its end), orders of the two spectra (6), 1% white noise added: code,
  MUA_parameter_estimation_carmen.m.
- Ramp of the stimulus intensity: 10 ms, paper 2.3.3 (the code has 5 ms).
- Registers: 1.5 Ts of offsets, one filter per sample; "stimulus present" is offsets 60 to Ns + 64;
  prior of an onset per sample dt / (10 * mean silent interval): code,
  MUA_real_data_detection_carmen_test_bench.m and MUA_detector.m.
- Kalman gains: those of the paper's covariance model (paper 2.2.1: the filters are "completely
  determined" by the model parameters; M6). In that model one noise drives the state and the sample.
  The code (MUA_parameter_estimation_carmen.m, lines 511 to 536) drops their covariance. Where the
  Methods and the code disagree the Methods come first, so the code's gains are a variant (approx=True).
- Maximum likelihood search: paper 2.2.1, "a gradient search method". Fisher scoring on the exact
  Gaussian likelihood of the first 10 responses, until two steps in a row gain less than 0.01.
  The likelihood keeps the noise shared by state and sample, whichever gains the detector then uses, so
  in the variant with the code's gains the fit and the detector do not hold quite the same model.

ASSUMPTIONS of the fit. Neither the paper nor, in this form, the code gives these; they are this entry's own:
- Bounds of the first stage: ggain 1 to 2000, R0 0.05 to 200, R1 0.5 to 200 per second. toffset is
  searched from 0 to 60 ms in steps of 4 ms, then every third sample.
- Spectra: Hann windows, half overlapping; the lowest two bins are left out. The filters are fitted to
  the log magnitude, with weight (power / peak) ** 0.25.
- STARTS: the likelihood has many local maxima, so every fit is made from twelve starts. They are all the
  combinations of spectra from segments of 256 or 512 samples, low or high floors under the spike spectrum
  (0.001 or 0.01 of its peak) and the background (0.05 or 0.2 of the measured one), and three first guesses
  of the pole radius (0.5, 0.7, 0.85). The fit with the highest likelihood is kept, as the paper asks for the
  maximum; it is the highest found, and not shown to be the highest there is. The code's pipeline uses one start,
  and the fits under another outlier rule (raw, clean10) the three starts that did best after outlier removal.
- Rates: the first stage starts from four sets of (ggain, R0, R1) and keeps the least squares optimum.
- Second stage: within +-5 of the first stage in the search's own units (log rates and gains, inverse
  hyperbolic tangents of the pole and zero coefficients), and with ggain in 0.1 to 5000, R0 in 0.01 to 1000 and
  R1 in 0.1 to 1000 per second.
- PINNED: which local maximum a search ends in can turn on the last bits of the arithmetic, and those depend
  on the processor, through the kernels that numpy, OpenBLAS and numba choose for it. PINNED holds all three to
  the instructions of the general level x86-64-v3 (AVX2), which Intel processors since 2013 and AMD ones since
  2015 share, so that any of them gives the same fits. OpenBLAS calls its kernels of that level Haswell. It must be in the
  environment before numpy is imported.
"""
import csv
import hashlib
import io
import os
import pickle
import subprocess
import sys
import zipfile
import zlib

# OpenBLAS 0.3.34 (in numpy 2.5.2 and later) can crash with the Haswell kernels on AMD Zen 4 and 5 processors, unless
# it is given an L2 size other than 1024 KB (OpenMathLib/OpenBLAS#6021). No effect on other processors.
PINNED = {"OPENBLAS_NUM_THREADS": "1", "OPENBLAS_CORETYPE": "Haswell", "OPENBLAS_L2_SIZE": "2048",
          "NPY_DISABLE_CPU_FEATURES": "X86_V4 AVX512_ICL AVX512_SPR",
          "NUMBA_CPU_NAME": "x86-64-v3", "NUMBA_CPU_FEATURES": "+sse4.2,+popcnt,+avx,+avx2,+fma,+bmi,+bmi2,+lzcnt,+f16c"}
if "numpy" not in sys.modules:
    for _k, _v in PINNED.items():
        os.environ.setdefault(_k, _v)

import fsspec
import numba as nb
import numpy as np
import scipy.io as sio
from scipy.optimize import least_squares
from scipy.signal import butter, lfilter

BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/bst-1/live/"
FILES = list(range(1, 21))
UV = 10 / 65536 / 1e4 * 1e6  # microvolts per count: 10 V over 16 bits, gain 10,000 (code)
TS = {1: .405, 2: .405, 3: .405, 4: .405, 5: .405, 6: .405, 7: .405, 8: .405, 9: .420, 10: .460,
      11: .460, 12: .460, 13: .410, 14: .420, 15: .460, 16: .460, 17: .460, 18: .465, 19: .460, 20: .410}
MEM = {k: (1 / 32, 1 / 8, 1 / 2) for k in FILES}
MEM.update({1: (1 / 16, 1 / 2, 2), 2: (1 / 16, 1 / 2, 2), 10: (1 / 8, 1 / 4, 1 / 2), 13: (1 / 128, 1 / 32, 1 / 8)})
ND_REG = 60
NAVG = 10
BOX = 5.0


# ---------------------------------------------------------------- loading
def fetch(name):
    with fsspec.open(BASE + name, block_size=2**20) as f:
        return f.read()


def checksums():
    return {n: h for h, n in (ln.split() for ln in fetch("checksums.md5").decode().splitlines() if ln.strip())}


def code_text(name):
    with fsspec.open(BASE + "MUA_detector_code.zip", block_size=2**20) as f:
        return zipfile.ZipFile(f).read("MUA_detector/" + name).decode("latin1")


def channel_table():
    """file number -> (channel, stimulus duration), as the code's list gives them."""
    rows = list(csv.reader(io.StringIO(code_text("pn_files2_with_line_numbers_win.csv"))))[1:]
    return {int(r[0]): (int(r[2]), float(r[3])) for r in rows if r and r[0].strip()}


def load_raw(k):
    b = fetch(f"data/MUA_file_{k}.mat")
    m = sio.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)
    return m, hashlib.md5(b).hexdigest()


def stimulus_channel(m):
    return next(q for q in m if q.startswith("head") and str(m[q].title).lower() in ("tone", "cs"))


def preprocess(x, fs0, k, prep="paper"):
    """M1. prep='paper': band pass only for file 20 (recorded at 300 to 10000 Hz); prep='code': band pass
    for every file and stop bands at 150, 250 and 350 Hz for file 20 only."""
    q = max(int(fs0 // 6000), 1)
    fs = fs0 / q
    x = x - x.mean()
    if prep == "code" or k == 20:
        if q > 1:
            b, a = butter(2, [2 * 300 / fs0, 1 / q], "band")
        else:
            b, a = butter(2, 2 * 300 / fs0, "high")
        x = lfilter(b, a, x)
    x = x[::q]
    for h in ((250, 450) if prep == "paper" else ((150, 250, 350) if k == 20 else ())):
        b, a = butter(1, [2 * (h - 10) / fs, 2 * (h + 10) / fs], "bandstop")
        x = lfilter(b, a, x)
    return x, fs


def from_mat(m, k, channel, prep="paper"):
    h = m[f"head{channel}"]
    r, fs = preprocess(m[f"chan{channel}"].astype(float), 1e6 / h.sampleinterval, k, prep)
    onsets = np.atleast_1d(m[stimulus_channel(m).replace("head", "chan")]).astype(float)
    return dict(k=k, r=r, fs=fs, fs0=1e6 / h.sampleinterval, on=np.floor(onsets * fs).astype(int),
                Ts=TS[k], Ns=int(round(TS[k] * fs)))


def zone(n, starts, length):
    z = np.zeros(n, bool)
    for s in starts:
        z[max(s, 0):s + length] = True
    return z


def outlier_threshold(d, reading="all", nsd=6.0):
    """M2: six SD of the raw signal during stimulus presence, over all stimuli or the first 10."""
    on = d["on"] if reading == "all" else d["on"][:NAVG]
    return nsd * d["r"][zone(len(d["r"]), on, d["Ns"])].std()


def clean(r, thr):
    return np.where(np.abs(r) > thr, 0.0, r)


def widen(hit, n):
    """Mask of the samples within n of a marked one."""
    c = np.cumsum(np.r_[0, hit])
    i = np.arange(len(hit))
    return c[np.minimum(i + n + 1, len(hit))] > c[np.maximum(i - n, 0)]


def raster(r, on, pre, length):
    on = [o for o in on if o - pre >= 0 and o - pre + length <= len(r)]
    return np.stack([r[o - pre:o - pre + length] for o in on])


def smooth(x, n=20):
    return lfilter(np.ones(n) / n, 1, x)


# ---------------------------------------------------------------- neuron model (equations 5, 6, 8)
def intensity(fs, Ns, pre, n):
    ramp = max(int(round(0.010 * fs)), 1)
    s = np.zeros(n)
    up = np.arange(1, ramp + 1) / ramp
    s[pre:pre + Ns] = 1
    s[pre:pre + ramp] = up
    s[pre + Ns - ramp:pre + Ns] = up[::-1]
    return s


@nb.njit(cache=True)
def firing(g, R0, R1, s2, dt):
    P = R1 / (R0 + R1)
    out = np.empty(len(s2))
    for i in range(len(s2)):
        out[i] = P * (R0 + g * s2[i])
        P += dt * (-(g * s2[i] + R0 + R1) * P + R1)
    return out


def shift(s2, k):
    out = np.zeros_like(s2)
    out[k:] = s2[:len(s2) - k]
    return out


def variance_curve(p, k0, s2, dt, von, voff):
    """Equations 3 to 8 at t1 = t2; the spike energy is set by the two steady levels, as in equation 9."""
    g, R0, R1 = np.exp(p)
    rate = firing(g, R0, R1, shift(s2, k0), dt)
    ron, roff = R1 * (R0 + g) / (g + R0 + R1), R1 * R0 / (R0 + R1)
    return voff + (von - voff) * (rate - roff) / (ron - roff)


def fit_variance(R, fs, Ns, pre, starts=((30, 1, 10), (100, 5, 20), (60, 10, 5), (300, 20, 50))):
    """First stage of the fit: toffset, R0, R1, ggain by least squares to the smoothed variance."""
    dt, n = 1 / fs, R.shape[1]
    v = (R**2).mean(0)
    vs = smooth(v)
    c = np.convolve(np.ones(100), smooth(v, 30))[:n]
    k_on = max(int(np.argmax(c)) - 100 - 30 + 2, pre)          # response onset, samples into the window
    d150 = int(round(.150 * fs))
    a = k_on + d150
    on = slice(a, max(a + 200, pre + Ns - 100 + (k_on - pre) - 2 * int(round(.005 * fs))))
    off = slice(k_on + 2 * d150 + Ns, n)
    von, voff = v[on].mean(), v[off].mean()
    s2 = intensity(fs, Ns, pre, n)
    best = None
    usable = von > voff
    vfit = von if usable else voff * 1.01
    f = lambda p, k0: (smooth(variance_curve(p, k0, s2, dt, vfit, voff))[20:] - vs[20:]) / voff
    lo, hi = np.log([1, .05, .5]), np.log([2000, 200, 200])
    for k0 in range(0, int(.060 * fs), max(int(.004 * fs), 1)):
        for p0 in starts:
            s = least_squares(f, np.log(p0), args=(k0,), bounds=(lo, hi), max_nfev=15)
            if best is None or s.cost < best[0]:
                best = (s.cost, k0, s.x)
    c0 = best[1]
    for k0 in range(max(c0 - int(.004 * fs), 0), c0 + int(.004 * fs) + 1, 3):
        s = least_squares(f, best[2], args=(k0,), bounds=(lo, hi), max_nfev=15)
        if s.cost < best[0]:
            best = (s.cost, k0, s.x)
    curve = variance_curve(best[2], best[1], s2, dt, vfit, voff)
    return dict(k0=best[1], p=best[2], von=von, voff=voff, v=v, vs=vs, curve=curve, on=on, off=off, s2=s2,
                usable=usable, resid=np.sqrt(np.mean((smooth(curve)[20:] - vs[20:])**2)) / voff)


# ---------------------------------------------------------------- spectra as order 6 filters
def biquads(u):
    """Three pole pairs and three zero pairs, kept inside the unit circle, and a log gain -> (b, a)."""
    def poly(w):
        out = np.ones(1)
        for i in range(3):
            c1, c2 = np.tanh(w[2 * i]), np.tanh(w[2 * i + 1])
            out = np.convolve(out, [1, c1 * (1 + c2), c2])
        return out
    return np.exp(u[12]) * poly(u[6:12]), poly(u[:6])


def fit_filter(freq, psd, fs, radii):
    """Magnitude fit of an order 6 filter to a two sided density psd(freq) (variance per sample); the best of
    the fits that start from poles of these radii."""
    e = np.exp(-2j * np.pi * np.outer(freq / fs, np.arange(7)))
    tgt = .5 * np.log(np.maximum(psd, psd.max() * 1e-4))
    w = np.sqrt(np.maximum(psd / psd.max(), 1e-3))**.5

    def res(u):
        b, a = biquads(u)
        return w * (np.log(np.abs(e @ b) + 1e-12) - np.log(np.abs(e @ a) + 1e-12) - tgt)
    best = None
    for r in radii:
        th = 2 * np.pi * np.array([400, 1200, 2500]) / fs
        c2 = np.full(3, r**2)
        c1 = np.clip(-2 * r * np.cos(th) / (1 + c2), -.98, .98)
        pol = np.ravel(np.column_stack([np.arctanh(c1), np.arctanh(c2)]))
        zer = np.arctanh(np.array([-.9, .0, 0., .0, .5, .0]))
        s = least_squares(res, np.r_[pol, zer, tgt.mean()], max_nfev=200)
        if best is None or s.cost < best.cost:
            best = s
    return best.x


def periodogram(X, fs, nseg=256):
    """Mean two sided spectrum of the rows of X, in variance per sample; hum bins left out."""
    w = np.hanning(nseg)
    segs = [row[i:i + nseg] for row in X for i in range(0, len(row) - nseg + 1, nseg // 2)]
    P = np.mean([np.abs(np.fft.rfft(w * (s - s.mean())))**2 for s in segs], 0) / (w**2).sum()
    return np.fft.rfftfreq(nseg, 1 / fs)[2:], P[2:]


# ---------------------------------------------------------------- exact Kalman recursion
def system(ux, un):
    """State space r = Cz + Dw, z' = Az + Bw for the two order 6 filters side by side."""
    (bx, ax), (bn, an) = biquads(ux), biquads(un)
    return ax[1:], bx[1:] - bx[0] * ax[1:], bx[0], an[1:], bn[1:] - bn[0] * an[1:], bn[0]


@nb.njit(cache=True)
def _step(P, ax, Bx, dx, an, Bn, dn, q, sv2, K, x=1.0):
    """One covariance step at firing rate q. Fills K (gain of the prediction) and P; returns S.
    x = 1 keeps the term of the noise shared by state and sample (exact); x = 0 drops it, as the code does."""
    m = 12
    S = P[0, 0] + 2 * P[0, 6] + P[6, 6] + q * dx * dx + dn * dn + sv2
    h = np.empty(m)
    for i in range(m):
        h[i] = P[i, 0] + P[i, 6]
    AP = np.empty((m, m))
    for i in range(6):
        for j in range(m):
            AP[i, j] = -ax[i] * P[0, j] + (P[i + 1, j] if i < 5 else 0.0)
            AP[i + 6, j] = -an[i] * P[6, j] + (P[i + 7, j] if i < 5 else 0.0)
        K[i] = (-ax[i] * h[0] + (h[i + 1] if i < 5 else 0.0) + x * q * Bx[i] * dx) / S
        K[i + 6] = (-an[i] * h[6] + (h[i + 7] if i < 5 else 0.0) + x * Bn[i] * dn) / S
    for i in range(m):
        for j in range(6):
            P[i, j] = -AP[i, 0] * ax[j] + (AP[i, j + 1] if j < 5 else 0.0) - K[i] * S * K[j]
            P[i, j + 6] = -AP[i, 6] * an[j] + (AP[i, j + 7] if j < 5 else 0.0) - K[i] * S * K[j + 6]
    for i in range(6):
        for j in range(6):
            P[i, j] += q * Bx[i] * Bx[j]
            P[i + 6, j + 6] += Bn[i] * Bn[j]
    for i in range(m):
        for j in range(i):
            P[i, j] = P[j, i] = .5 * (P[i, j] + P[j, i])
    return S


@nb.njit(cache=True)
def _norm2(an, Bn, dn):
    z = Bn.copy()
    s = dn * dn
    for _ in range(3000):
        y = z[0]
        s += y * y
        for i in range(5):
            z[i] = -an[i] * y + z[i + 1]
        z[5] = -an[5] * y
        if y * y < 1e-14 * s and _ > 50:
            break
    return s


@nb.njit(cache=True)
def _innovations(R, rate, q0, ax, Bx, dx, an, Bn, dn):
    """One step prediction errors of the exact Kalman filter, (time, response), and their variances."""
    ntr, n = R.shape
    sv2 = 1e-4 * _norm2(an, Bn, dn)
    P = np.zeros((12, 12))
    K = np.empty(12)
    old = 0.0
    for i in range(3000):                       # to the steady state without stimulus
        S = _step(P, ax, Bx, dx, an, Bn, dn, q0, sv2, K)
        if i > 50 and abs(S - old) < 1e-10 * S:
            break
        old = S
    z = np.zeros((12, ntr))
    E, V = np.empty((n, ntr)), np.empty(n)
    for t in range(n):
        V[t] = _step(P, ax, Bx, dx, an, Bn, dn, rate[t], sv2, K)
        for j in range(ntr):
            z0, z6 = z[0, j], z[6, j]
            e = R[j, t] - z0 - z6
            E[t, j] = e
            for i in range(5):
                z[i, j] = -ax[i] * z0 + z[i + 1, j] + K[i] * e
                z[i + 6, j] = -an[i] * z6 + z[i + 7, j] + K[i + 6] * e
            z[5, j] = -ax[5] * z0 + K[5] * e
            z[11, j] = -an[5] * z6 + K[11] * e
    return E, V


@nb.njit(cache=True)
def _gains(rate, q0, ax, Bx, dx, an, Bn, dn, x):
    """Gains, log variances and inverse variances for offsets 1..len(rate); last entry: no stimulus."""
    N = len(rate) + 1
    sv2 = 1e-4 * _norm2(an, Bn, dn)
    Ks, lS, iS = np.empty((12, N)), np.empty(N), np.empty(N)
    P = np.zeros((12, 12))
    K = np.empty(12)
    for i in range(5000):
        S = _step(P, ax, Bx, dx, an, Bn, dn, q0, sv2, K, x)
    Ks[:, N - 1] = K
    lS[N - 1], iS[N - 1] = np.log(2 * np.pi * S), 1 / S
    for n in range(N - 1):
        S = _step(P, ax, Bx, dx, an, Bn, dn, rate[n], sv2, K, x)
        Ks[:, n] = K
        lS[n], iS[n] = np.log(2 * np.pi * S), 1 / S
    return Ks, lS, iS


@nb.njit(cache=True, fastmath=True, nogil=True)
def _block(x, a, b, z, d, z0, z6, e, p, ax, an, Ks, lS, iS, L):
    """Offsets a..b-1: innovation, next states and log odds, moved up by one offset in place. Blocks are
    taken from the last to the first, so that nothing is overwritten before it is read."""
    w = b - a
    u0, u6 = z[0, a:b], z[6, a:b]
    for n in range(w):
        z0[n] = u0[n]
        z6[n] = u6[n]
        e[n] = x - z0[n] - z6[n]
    for i in range(12):
        c = ax[i] if i < 6 else an[i - 6]
        q = z0 if i < 6 else z6
        o, k = z[i, a + 1:b + 1], Ks[i, a:b]
        if i == 5 or i == 11:
            for n in range(w):
                o[n] = k[n] * e[n] - c * q[n]
        else:
            zz = z[i + 1, a:b]
            for n in range(w):
                o[n] = zz[n] - c * q[n] + k[n] * e[n]
    o, v, l, s = d[a + 1:b + 1], d[a:b], lS[a:b], iS[a:b]
    for n in range(w):
        p[n] = v[n] - .5 * (l[n] + e[n] * e[n] * s[n]) - L
    for n in range(w):
        o[n] = p[n]


@nb.njit(cache=True, fastmath=True, nogil=True)
def _bank(r, ax, an, Ks, lS, iS, loga, regs):
    """The filter array, the registers and the log likelihood ratio (M6; code, MUA_detector.m).

    regs: (first, last) register ranges, 1-based, that count as "stimulus present"; one output each.
    d[n] holds the log odds of "onset n samples ago" against "no stimulus", as in the code; states are
    in single precision, log odds in double."""
    N = len(lS)
    M = N - 1
    T = len(r)
    f4 = np.float32
    K4, a4, b4, i4 = Ks.astype(f4), ax.astype(f4), an.astype(f4), iS.astype(f4)
    z, d = np.zeros((12, N + 1), f4), np.full(N + 1, -10.0)
    z0, z6, e, p = np.empty(256, f4), np.empty(256, f4), np.empty(256, f4), np.empty(256)
    out = np.empty((len(regs), T))
    l1a = np.log1p(-np.exp(loga))
    zs, ys = np.zeros(12), np.zeros(12)
    cuts = np.unique(np.concatenate((np.array([1, M + 1]), regs[:, 0], np.minimum(regs[:, 1], M) + 1)))
    nc = len(cuts) - 1
    mx, sm = np.empty(nc), np.empty(nc)
    for t in range(T):
        x = r[t]
        es = x - zs[0] - zs[6]
        L = -.5 * (lS[M] + es * es * iS[M]) + np.logaddexp(l1a, d[M])
        for i in range(12):                 # the no stimulus filter also feeds offset 1
            z[i, 0] = zs[i]
        d[0] = loga
        for a in range((M - 1) // 256 * 256, -1, -256):
            _block(f4(x), a, min(a + 256, M), z, d, z0, z6, e, p, a4, b4, K4, lS, i4, L)
        for i in range(6):
            ys[i] = (zs[i + 1] if i < 5 else 0.0) - ax[i] * zs[0] + Ks[i, M] * es
            ys[i + 6] = (zs[i + 7] if i < 5 else 0.0) - an[i] * zs[6] + Ks[i + 6, M] * es
        zs[:] = ys
        for q in range(nc):                 # d[n] is register n, 1-based; one exponential per register
            mx[q] = _maximum(d, cuts[q], cuts[q + 1])
            sm[q] = _sumexp(d, cuts[q], cuts[q + 1], mx[q])
        for j in range(len(regs)):
            mn, md = -1e300, 0.0
            for q in range(nc):
                if regs[j, 0] <= cuts[q] <= regs[j, 1]:
                    mn = max(mn, mx[q])
                else:
                    md = max(md, mx[q])
            sn, sd = 0.0, np.exp(-md)
            for q in range(nc):
                if regs[j, 0] <= cuts[q] <= regs[j, 1]:
                    sn += sm[q] * np.exp(mx[q] - mn)
                else:
                    sd += sm[q] * np.exp(mx[q] - md)
            out[j, t] = mn - md + np.log(sn) - np.log(sd)
    return out


@nb.njit(cache=True, fastmath=True)
def _maximum(d, a, b):
    """Largest of d[a:b], in lanes of 16 so that it compiles to vector instructions."""
    lanes = np.full(16, -1e300)
    whole = a + (b - a) // 16 * 16
    for i in range(a, whole, 16):
        for j in range(16):
            v = d[i + j]
            lanes[j] = v if v > lanes[j] else lanes[j]
    top = lanes.max()
    for i in range(whole, b):
        top = max(top, d[i])
    return top


@nb.njit(cache=True, fastmath=True, inline="always")
def _sumexp(d, a, b, m):
    """Sum of exp(d - m) for d <= m; a polynomial and ten squarings, exact to about 1e-10."""
    s = 0.0
    for n in range(a, b):
        u = max(d[n] - m, -40.0) * (1 / 1024)
        v = 1 + u * (1 + u * (.5 + u * (1 / 6 + u * (1 / 24 + u * (1 / 120)))))
        v *= v; v *= v; v *= v; v *= v; v *= v
        v *= v; v *= v; v *= v; v *= v; v *= v
        s += v
    return s


# ---------------------------------------------------------------- fit and detector together
def innovations(u, R, s2, fs):
    """Negative log likelihood of the responses R under parameters u, prediction errors and variances."""
    p = u[26:]
    E, V = _innovations(R, firing(*np.exp(p), s2, 1 / fs), np.exp(p[1] + p[2]) / (np.exp(p[1]) + np.exp(p[2])),
                        *system(u[:13], u[13:26]))
    if not (np.isfinite(V).all() and (V > 0).all() and np.isfinite(E).all()):
        return np.inf, E, V
    return .5 * (R.shape[0] * np.log(2 * np.pi * V).sum() + ((E**2).sum(1) / V).sum()), E, V


def search(u0, R, s2, fs, box, maxiter=200, tol=1e-2):
    """Second stage of the fit (M5): gradient search for the maximum likelihood, by Fisher scoring with
    damped steps, within +-box of the start. It ends when two steps in a row, or none, gain `tol`."""
    lo, hi = u0 - box, u0 + box
    lo[26:], hi[26:] = np.maximum(lo[26:], np.log([.1, .01, .1])), np.minimum(hi[26:], np.log([5000, 1000, 1000]))
    ntr, m, h = R.shape[0], len(u0), 1e-6
    u = u0.copy()
    f, E, V = innovations(u, R, s2, fs)
    f0, lam, small, gains, g0 = f, 1e-3, 0, [], None
    while len(gains) < maxiter and small < 2:
        A, B = np.empty((m, E.size)), np.empty((m, len(V)))
        for i in range(m):
            d = np.zeros(m)
            d[i] = h
            _, E1, V1 = innovations(u + d, R, s2, fs)
            A[i], B[i] = ((E1 - E) / h / np.sqrt(V)[:, None]).ravel(), (V1 - V) / h / V
        g = A @ (E / np.sqrt(V)[:, None]).ravel() + .5 * B @ (ntr - (E**2).sum(1) / V)
        H = A @ A.T + .5 * ntr * B @ B.T
        g0 = np.linalg.norm(g) if g0 is None else g0
        free = ~(((u <= lo) & (g > 0)) | ((u >= hi) & (g < 0)))
        damp, gain = np.diag(np.maximum(np.diag(H), 1e-6 * np.diag(H).max())), 0.0
        for _ in range(12):
            step = np.zeros(m)
            step[free] = np.linalg.solve((H + lam * damp)[np.ix_(free, free)], -g[free])
            new = np.clip(u + step, lo, hi)
            fn, En, Vn = innovations(new, R, s2, fs)
            if fn < f:
                gain, u, f, E, V, lam = f - fn, new, fn, En, Vn, max(lam / 5, 1e-9)
                break
            lam *= 5
        gains.append(gain)
        small = 2 if gain == 0 else small + 1 if gain < tol else 0
    return dict(u=u, L0=-f0, L1=-f, nit=len(gains), converged=small >= 2, last=gains[-1], g0=g0,
                g1=np.linalg.norm(g[free]), at_box=int(((u <= lo) | (u >= hi)).sum()))


# name: segments, floors under the spike and background spectra, radii of the first poles
STARTS = {f"{n}/{name}/{r}": (n, fx, fn, (r,)) for n in (256, 512) for name, fx, fn in (("low", 1e-3, .05), ("high", 1e-2, .2))
          for r in (.5, .7, .85)}
ONE_START = {"one": (256, 1e-3, .05, (.5, .8))}


def first_stage(R, fs, f, start, setting):
    """M5, first stage, after the least squares fit f of the variance: spike spectrum by equation 9, order 6 filters."""
    nseg, fx, fn, radii = setting
    g, R0, R1 = np.exp(f["p"])
    ron, roff = R1 * (R0 + g) / (g + R0 + R1), R1 * R0 / (R0 + R1)
    fr, Pon = periodogram(R[:, f["on"]], fs, nseg)
    _, Poff = periodogram(R[:, f["off"]], fs, nseg)
    diff = Pon - Poff
    # weak response: shape of the background (code, my_spectrum_estimation_real_data3.m, line 326)
    if not f["usable"] or f["von"] / f["voff"] < 1.32:
        diff = Poff * max(f["von"] / f["voff"] - 1, .02)
    diff = np.maximum(diff, diff.max() * fx)
    Gx = diff / (ron - roff)                                      # equation 9
    Gn = np.maximum(Poff - roff * Gx, Poff * fn)
    u0 = np.r_[fit_filter(fr, Gx, fs, radii), fit_filter(fr, Gn, fs, radii), f["p"]]
    return dict(start=start, u0=u0, u=u0, gR=np.exp(u0[26:]))


def fit_model(d, r=None, ml=True, starts=STARTS):
    """M5. r: the signal to fit on (cleaned or not). Returns the fit of highest likelihood. `all` holds the log
    likelihood from each start, and `maxima` the best fit of each distinct maximum (over 1 apart), highest first."""
    r = d["r"] if r is None else r
    fs, Ns = d["fs"], d["Ns"]
    pre, n = int(round(.1 * fs)), int(round(.1 * fs)) + Ns + int(round(.5 * fs))
    R = raster(r, d["on"][:NAVG], pre, n)
    f = fit_variance(R, fs, Ns, pre)
    fits = [first_stage(R, fs, f, q, v) for q, v in starts.items()]
    shared = dict(f, toff=f["k0"], pre=pre, R=R)
    if not ml:
        return dict(shared, **fits[0])
    for g in fits:
        g.update(search(g["u0"], R, shift(f["s2"], f["k0"]), fs, BOX))
        g.update(gR=np.exp(g["u"][26:]), toff=f["k0"])
    fits.sort(key=lambda g: -g["L1"])
    maxima = []
    for g in fits:
        if not maxima or maxima[-1]["L1"] - g["L1"] > 1:
            maxima.append(g)
    return dict(shared, **fits[0], maxima=maxima, all={g["start"]: g["L1"] for g in fits})


RESTARTS = 16


def restart(d, m, seed):
    """Checks a fit for higher maxima: RESTARTS times, moves the best fit so far by random steps (SD 0.2 and 0.5 in
    turn in the filters' units, 0.3 in the log rates), searches from there, and keeps the result if it is higher."""
    rng = np.random.default_rng(seed)
    s2, best, path = shift(m["s2"], m["toff"]), dict(u=m["u"], L1=m["L1"]), []
    for i in range(RESTARTS):
        u = best["u"] + rng.standard_normal(29) * np.r_[np.full(26, (.2, .5)[i % 2]), np.full(3, .3)]
        try:
            new = search(np.clip(u, -8, 20), m["R"], s2, d["fs"], BOX)
        except np.linalg.LinAlgError:
            continue
        path.append(new["L1"] - m["L1"])
        if new["L1"] > best["L1"]:
            best = new
    return dict(u=best["u"], gR=np.exp(best["u"][26:]), toff=m["toff"], L1=best["L1"], path=path)


def _refit(k):
    channel = channel_table()[k][0]
    d, _ = load(k, channel)
    m = fit_model(d, clean(d["r"], outlier_threshold(d)))
    return {q: m[q] for q in ("u", "gR", "toff", "start", "L1", "all")}


def refit_with(kernel, files):
    """The fits after outlier removal of some files, made in a new process with another OpenBLAS kernel: a test of
    how far the fits depend on rounding."""
    code = ("import sys, pickle, mua; from concurrent.futures import ProcessPoolExecutor as P\n"
            f"with P({len(files)}) as p: sys.stdout.buffer.write(pickle.dumps(list(p.map(mua._refit, {list(files)}))))")
    run = subprocess.run([sys.executable, "-c", code], env={**os.environ, **PINNED, "OPENBLAS_CORETYPE": kernel},
                         cwd=os.path.dirname(os.path.abspath(__file__)), stdout=subprocess.PIPE, check=True)
    return dict(zip(files, pickle.loads(run.stdout)))


def model_variance(d, m, u=None):
    """Variance over the fit window predicted by the refined model."""
    u = m["u"] if u is None else u
    ax, Bx, dx, an, Bn, dn = system(u[:13], u[13:26])
    rate = firing(*np.exp(u[26:]), shift(m["s2"], m["toff"]), 1 / d["fs"])
    hx = lfilter(*biquads(u[:13]), np.r_[1, np.zeros(600)])**2
    q0 = rate[0]
    return lfilter(hx, 1, rate - q0) + q0 * hx.sum() + _norm2(an, Bn, dn) * (1 + 1e-4)


def detector_setup(d, m, prior_scale=.1, approx=False):
    fs, Ns = d["fs"], d["Ns"]
    N = int(round(1.5 * Ns)) + 1
    s2 = intensity(fs, Ns, 0, N)
    g, R0, R1 = m["gR"]
    rate = firing(g, R0, R1, s2, 1 / fs)
    sysm = system(m["u"][:13], m["u"][13:26])
    Ks, lS, iS = _gains(rate, R0 * R1 / (R0 + R1), *sysm, float(not approx))
    isi = np.diff(d["on"]).mean() - (int(round(.5 * fs)) + Ns + int(round(.1 * fs)) - N)
    return sysm[0], sysm[3], Ks, lS, iS, np.log(prior_scale / isi)


def model_statistic(d, m, r, regs=None, prior_scale=.1, approx=False):
    ax, an, Ks, lS, iS, loga = detector_setup(d, m, prior_scale, approx)
    Ns = d["Ns"]
    regs = np.array([[ND_REG, Ns + 5 + ND_REG - 1]] if regs is None else regs)
    return _bank(np.ascontiguousarray(r), ax, an, Ks, lS, iS, loga, regs)


def energy_statistic(r, nint):
    """M4, scaled as mean power: leaky integrator with memory nint samples."""
    return lfilter([1 / nint], [1, -(nint - 1) / nint], r**2)


# ---------------------------------------------------------------- scoring (M3)
class Roc:
    """PD against PFA over every distinct threshold. pd_k[k] is the highest PD with at most k false alarm
    samples among the M scored stimulus-free samples."""

    def __init__(self, stat, z, part=None):
        part = slice(None) if part is None else part
        s, zz = stat[part], z[part]
        fa, hit = np.sort(s[~zz])[::-1], np.sort(s[zz])
        self.M, self.H = len(fa), len(hit)
        self.pd_k = np.empty(self.M + 1)
        self.pd_k[:-1] = 1 - np.searchsorted(hit, fa, side="right") / self.H
        self.pd_k[-1] = 1.0
        self.fa = fa

    def pd(self, pfa):
        return self.pd_k[np.floor(np.asarray(pfa) * self.M + 1e-9).astype(int)]

    def pfa_at(self, pd):
        """Smallest PFA at which PD reaches pd, and the number of false alarm samples there."""
        k = int(np.argmax(self.pd_k >= pd))
        return k / self.M, k

    def threshold(self, pfa):
        return self.fa[int(np.floor(pfa * self.M))]


def false_alarms(stat, z, hit, fs, on, pd=.9):
    """Stretches outside the zones above the threshold of detection pd, joined over gaps of 20 ms: times,
    samples, time since the last onset and since the last sample marked in `hit` (a removed outlier)."""
    thr = np.quantile(stat[z], 1 - pd)
    over, marks, out = np.flatnonzero((stat > thr) & ~z), np.flatnonzero(hit), []
    for e in np.split(over, np.flatnonzero(np.diff(over) > .02 * fs) + 1):
        if len(e):
            o, q = on[on <= e[0]], marks[marks <= e[0]]
            out.append({"from s": e[0] / fs, "to s": e[-1] / fs, "samples": len(e), "highest": float(stat[e].max()),
                        "ms after onset": 1e3 * (e[0] - o[-1]) / fs if len(o) else np.nan,
                        "ms after outlier": 1e3 * (e[0] - q[-1]) / fs if len(q) else np.nan})
    return thr, out


def score_parts(d, m):
    """Zone of the delayed stimuli and the parts scored: (a) all, (b) after the first 10 stimuli; and the
    code's span (from 20,000 samples before the first stimulus to 40,000 after the last, at most 2e6)."""
    n = len(d["r"])
    z = zone(n, d["on"] + m["toff"], d["Ns"])
    return z, {"a": slice(0, n), "b": slice(d["on"][NAVG] - 1, n),
               "code": slice(max(d["on"][0] - 20000, 0), min(d["on"][-1] + 40000, n, 2000000))}


def compare(a, b, lo=0.0, hi=1.0):
    """PD of curve a minus curve b at every PFA in [lo, hi]. Returns the smallest difference, the share of
    the range where a is not above b (ties at PD = 1 aside), and the PFA range where a is below b."""
    k = np.arange(int(np.ceil(lo * a.M)), int(np.floor(hi * a.M)) + 1)
    x, y = a.pd_k[k], b.pd_k[k]
    bad = (x <= y) & ~((x == 1) & (y == 1))
    below = np.flatnonzero(x < y)
    return dict(ok=not bad.any(), min=float((x - y).min()), max=float((x - y).max()), share=float(bad.mean()),
                below=(k[below[0]] / a.M, k[below[-1]] / a.M) if len(below) else None)


# ---------------------------------------------------------------- one recording at a time (run in parallel)
PFA_GRID = np.unique(np.r_[0, np.geomspace(1e-6, 1e-2, 200), np.linspace(0, .015, 301), np.linspace(.01, 1, 496),
                           1.178e-4])
LOW = 1.178e-4


def load(k, channel, prep="paper"):
    m, md5 = load_raw(k)
    return from_mat(m, k, channel, prep), md5


def survey(k):
    """Every channel of a file, without the traces: what the data check prints."""
    m, md5 = load_raw(k)
    st = stimulus_channel(m)
    on = np.atleast_1d(m[st.replace("head", "chan")]).astype(float)
    ch = []
    for q in sorted((q for q in m if q.startswith("head")), key=lambda s: int(s[4:])):
        c = m[q.replace("head", "chan")]
        if isinstance(c, np.ndarray) and c.dtype == np.int16:
            x = c[:2**21].astype(float)
            F = np.abs(np.fft.rfft(x - x.mean()))**2
            f = np.fft.rfftfreq(len(x), m[q].sampleinterval * 1e-6)
            ch.append(dict(channel=int(q[4:]), title=str(m[q].title), n=len(c), us=m[q].sampleinterval, units=str(m[q].units).strip(), scale=m[q].scale,
                           mean=c.mean(), sd=c.std(), lo=c.min(), hi=c.max(), below250=F[f < 250].sum() / F.sum(),
                           above3500=F[f > 3500].sum() / F.sum(), md5=hashlib.md5(c.tobytes()).hexdigest()))
    return dict(k=k, md5=md5, source=str(m["FileInfo"].FileIdentifier).split("\\")[-1], stim_channel=int(st[4:]),
                stim_title=str(m[st].title), onsets=on, channels=ch)


def _sds(r, z):
    return r[z].std(), r[~z].std()


def _bell(x, bins=120):
    """Share of the histogram's area that lies under the Gaussian of the same mean and variance."""
    s, mu = x.std(), x.mean()
    h, e = np.histogram(x, bins=np.linspace(mu - 5 * s, mu + 5 * s, bins + 1))
    from scipy.stats import norm, kurtosis
    p = h / len(x)
    q = np.diff(norm.cdf(e, mu, s))
    c = (e[1:] + e[:-1]) / 2
    return dict(overlap=float(np.minimum(p, q).sum()), kurt=float(kurtosis(x)), centers=c * UV,
                dens=p / np.diff(e) / UV, gauss=q / np.diff(e) / UV)


def _mean_response(r, on, fs, thr):
    w = int(round(.8 * fs))
    X = np.stack([r[o:o + w] for o in on if o + w <= len(r)])
    raw_sd, raw_pk = np.sqrt((X**2).mean()), np.abs(X).max(1).mean()
    out = {}
    for name, n in (("first50", min(50, len(X))), ("all", len(X))):
        mu = X[:n].mean(0)
        out[name] = dict(n=n, sd=mu.std() / raw_sd, peak=np.abs(mu).max() / raw_pk, want=n**-.5)
    out["grow"] = [(n, X[:n].mean(0).std() / raw_sd, np.abs(X[:n].mean(0)).max() / raw_pk) for n in (1, 5, 10, 20, 40)]
    return out


def _windows(d, f):
    """Reading (b) of the variance claims, on the smoothed empirical curve, and (a) on the fitted curve."""
    fs, pre, Ns, off = d["fs"], f["pre"], d["Ns"], f["toff"]
    t = lambda s: int(round(s * fs))
    end = pre + Ns + off

    def levels(c):
        base = c[20:pre].mean()
        return dict(base=base, peak=c[pre:pre + t(.1)].max(), steady=c[pre + t(.1):pre + Ns].mean(),
                    after=c[end:end + t(.1)].mean(), late=c[end + t(.1):pre + t(.9)].mean(), low=c[pre + Ns:].min())
    return levels(f["vs"]), levels(smooth(f["curve"]))


def stage1(a):
    """Signal statistics and model fits of one recording under every reading of the outlier rule."""
    k, channel, csv_ts = a
    d, _ = load(k, channel)
    n, Ns, fs, r = len(d["r"]), d["Ns"], d["fs"], d["r"]
    thr = {q: outlier_threshold(d, q) for q in ("all", "first10")}
    idx = {q: np.flatnonzero(np.abs(r) > thr[q]) for q in thr}
    out = dict(k=k, fs=fs, fs0=d["fs0"], n=n, Ns=Ns, nstim=len(d["on"]), thr=thr, outliers=idx,
               same=np.array_equal(idx["all"], idx["first10"]), peak_sd=float(np.abs(r).max() / outlier_threshold(d, "all", 1)), count5=int((np.abs(r) > outlier_threshold(d, "all", 5)).sum()))
    fits = {"clean": fit_model(d, clean(r, thr["all"]))}
    top = {q: STARTS[q] for q in list(fits["clean"]["all"])[:3]}  # the few samples at stake leave the landscape alike
    fits["clean10"] = fits["clean"] if out["same"] else fit_model(d, clean(r, thr["first10"]), starts=top)
    pre, w = fits["clean"]["pre"], fits["clean"]["R"].shape[1]
    hit = zone(n, d["on"][:NAVG] - pre, w)
    out["fit_has_outliers"] = bool(hit[idx["all"]].any())
    fits["raw"] = fit_model(d, r, starts=top) if out["fit_has_outliers"] else fits["clean"]
    # the code's own pipeline: its filters, its list of durations, 5 SD of the steady response
    c = from_mat_code(k, channel, csv_ts)
    f0 = fit_model(c, ml=False, starts=ONE_START)
    out["code_thr"] = 5 * np.sqrt(f0["von"])
    fits["code"] = fit_model(c, clean(c["r"], out["code_thr"]), starts=ONE_START) if k in (1, 5, 15) else None
    out["code_outliers"] = int((np.abs(c["r"]) > out["code_thr"]).sum())
    out["sd"], out["bell"], out["mean"], out["levels"] = {}, {}, {}, {}
    toff = fits["clean"]["toff"]
    for sig, x in (("raw", r), ("clean", clean(r, thr["all"]))):
        for zname, shift_ in (("onset", 0), ("delayed", toff)):
            z = zone(n, d["on"] + shift_, Ns)
            out["sd"][sig, zname] = _sds(x, z)
            out["bell"][sig, zname] = (_bell(x[z]), _bell(x[~z]))
        out["mean"][sig] = _mean_response(x, d["on"], fs, thr)
        out["levels"][sig] = _windows(d, fits[sig])
    m = fits["clean"]
    out["refined"] = _windows(d, dict(m, curve=model_variance(d, m)))[1]
    out["curves"] = dict(t=(np.arange(w) - pre) / fs, emp=m["vs"], fit=smooth(m["curve"]), ml=smooth(model_variance(d, m)))
    out["fits"] = fits
    return out


def from_mat_code(k, channel, ts):
    d, _ = load(k, channel, "code")
    d["Ts"], d["Ns"] = ts, int(round(ts * d["fs"]))
    return d


def stage2(a):
    """One pass of the detectors over one recording. run: clean, clean10 or raw; approx and approx_raw, the
    same with the code's gains; code, the authors' pipeline; wide also sets 5 ms on each side of an outlier
    to zero; maximum 1, 2, ... use the fits of lower local maxima; kernel, the fit made with another rounding."""
    k, channel, csv_ts, run, m, thr, keep = a
    d = from_mat_code(k, channel, csv_ts) if run == "code" else load(k, channel)[0]
    r, hit = clean(d["r"], thr), np.abs(d["r"]) > thr  # an infinite threshold removes nothing
    if run == "wide":
        r = np.where(widen(hit, int(round(.005 * d["fs"]))), 0.0, r)
    Ns = d["Ns"]
    L = model_statistic(d, m, r, [[ND_REG, Ns + 5 + ND_REG - 1], [1, Ns + 5]], approx=run.startswith(("approx", "code")))
    stats = {"model": L[0], "model_nd1": L[1]}
    names = []
    for f in MEM[k]:
        q = f"Ts/{round(1 / f)}" if f < 1 else f"{round(f)}Ts"
        names.append(q)
        stats[q] = energy_statistic(r, f * Ns)
    z, parts = score_parts(d, m)
    out = dict(k=k, run=run, names=names, M={}, grid={}, cmp={}, pfa90={}, low={})
    for p, sl in parts.items():
        roc = {q: Roc(v, z, sl) for q, v in stats.items()}
        out["M"][p] = roc["model"].M
        out["grid"][p] = {q: v.pd(PFA_GRID) for q, v in roc.items()}
        out["pfa90"][p] = {q: v.pfa_at(.9) for q, v in roc.items()}
        out["low"][p] = {q: v.pd_k[:int(.015 * v.M) + 1].astype(np.float32) for q, v in roc.items()}
        for mod in ("model", "model_nd1"):
            for rng_, hi in (("all", 1.0), ("low", .015)):
                out["cmp"][p, mod, rng_] = {q: compare(roc[mod], roc[q], 0, hi) for q in names}
        if keep and p == "a":
            out["thresholds"] = {(q, v): roc[q].threshold(v) for q in stats for v in (.035, .0035)}
        if k == 15:
            out.setdefault("full", {})[p] = {q: roc[q].pd_k.astype(np.float32) for q in ["model", *names]}
    out["alarms"] = false_alarms(L[0], z, hit, d["fs"], d["on"])
    if keep:
        out["stats"] = {q: v.astype(np.float32) for q, v in stats.items() if q != "model_nd1"}
        out["zone"], out["r"], out["on"], out["fs"], out["Ns"], out["toff"] = z, r, d["on"], d["fs"], Ns, m["toff"]
    return out


def stage2_restart(a):
    """Restarts from the fit of one recording under one seed, and detector passes with the best fit they reach, with
    and without outlier removal (in file 5 the first 10 responses hold no outlier, so the fit is the same)."""
    k, channel, csv_ts, m, thr, seed = a
    fit = restart(load(k, channel)[0], m, seed)
    return [dict(stage2((k, channel, csv_ts, f"{name}restart {seed}", fit, t, False)), fit=fit) for name, t in (("", thr), ("raw ", np.inf))]


def cost(k):
    """Rough relative cost of one detector pass, to start the long ones first."""
    return {10: 10, 11: 9.6, 12: 11.3, 20: 3}.get(k, 1)


HEAVY = (10, 11, 12)  # 10 kHz and 16 to 19 minutes each: two thirds of the cost of a pass


def plan(S, table, skip=()):
    """Detector passes: the named readings for every recording; the code's gains without the HEAVY ones; the
    code's pipeline on the recordings of the paper's single cases (1, 5, 15); checks on files 5 and 15."""
    jobs = []
    for k, s in S.items():
        if k in skip:
            continue
        runs = [("clean", "clean", s["thr"]["all"])]
        if not s["same"]:
            runs.append(("clean10", "clean10", s["thr"]["first10"]))
        if len(s["outliers"]["all"]):
            runs.append(("raw", "raw", np.inf))                    # no removal anywhere, the fit included
        if k not in HEAVY:
            runs.append(("approx", "clean", s["thr"]["all"]))
            if len(s["outliers"]["all"]):
                runs.append(("approx_raw", "raw", np.inf))
        if k in (1, 5, 15):
            runs.append(("code", "code", s["code_thr"]))
        if k in (5, 15):
            runs.append(("wide", "clean", s["thr"]["all"]))
            jobs.append((k, *table[k], "kernel", s["fits"]["kernel"], s["thr"]["all"], False))
        if k not in HEAVY:                      # lower maxima: the second for every file, all of them for 5 and 15
            jobs += [(k, *table[k], f"maximum {i}", m, s["thr"]["all"], False)
                     for i, m in enumerate(s["fits"]["clean"]["maxima"]) if i == 1 or (i and k in (5, 15))]
        for run, fit, thr in runs:
            keep = k in (5, 15) and run in ("raw", "clean", "approx", "approx_raw")
            jobs.append((k, *table[k], run, s["fits"][fit], thr, keep))
    return sorted(jobs, key=lambda j: -cost(j[0]))


def _watch(folder):
    """In each worker: a fatal error inside compiled code leaves a traceback in this folder."""
    import faulthandler
    faulthandler.enable(open(os.path.join(folder, str(os.getpid())), "w"))


def _why(procs, folder):
    """How the workers of a broken pool ended, with the traceback of the one that crashed, and the processor."""
    for p in procs:
        p.join(5)
    text = [f"worker exit codes {[p.exitcode for p in procs]} (minus the signal; -15 are those the pool stopped)"]
    for f in sorted(os.listdir(folder)):
        with open(os.path.join(folder, f)) as h:
            text += [s[:1500] for s in [h.read().strip()] if s]
    if os.path.exists("/proc/cpuinfo"):
        with open("/proc/cpuinfo") as h:
            text.append(next((ln.strip() for ln in h if ln.startswith("model name")), ""))
    return "\n".join(text)


def run_all(workers=4):
    """Both stages over the 20 recordings: S[k], the signal statistics and fits; D[k, run], the detectors."""
    import tempfile
    from concurrent.futures import ProcessPoolExecutor
    from concurrent.futures.process import BrokenProcessPool
    table = channel_table()
    order = sorted(FILES, key=lambda k: -cost(k))
    other = refit_with("Prescott", (5, 15))
    with tempfile.TemporaryDirectory() as folder, ProcessPoolExecutor(workers, initializer=_watch, initargs=(folder,)) as pool:
        first = pool.map(stage1, [(k, *table[k]) for k in order])
        procs = list(pool._processes.values())
        try:
            S = {s["k"]: s for s in first}
            for k, m in other.items():
                S[k]["fits"]["kernel"] = m
            base = zlib.crc32(b"nossenson-2016/fig9b-model-better-after-removal")
            seeds = [(5, *table[5], S[5]["fits"]["clean"], S[5]["thr"]["all"], base + i) for i in (0, 1000, 2000, 3000, 4000)]
            extra = pool.map(stage2_restart, seeds)
            D = {(o["k"], o["run"]): o for o in pool.map(stage2, plan(S, table))}
            D.update({(5, o["run"]): o for pair in extra for o in pair})
        except BrokenProcessPool:
            raise RuntimeError("a worker crashed\n" + _why(procs, folder)) from None
    return S, D
