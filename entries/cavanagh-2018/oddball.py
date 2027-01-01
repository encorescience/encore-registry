"""Loading, preprocessing and measures for the auditory oddball EEG of OpenNeuro ds003490.

Cavanagh et al. (2018), Clinical Neurophysiology, doi:10.1016/j.clinph.2017.11.023.

Each recording is an EEGLAB `.set` header with a `.fdt` file of float32 samples (67 channels at
500 Hz: 63 scalp sites, VEOG and three accelerometer axes). A recording is read into memory from
its versioned address in snapshot 1.1.0, reduced to what the claims need, and dropped. Nothing is
written to disk.

Where the methods come from. "Step1" to "Step8", "APPLE_PDDys", "Run_Thresh_1D/2D", "CLASSIFY" and
"laplacian_perrinX" are the paper's scripts, which are in the dataset's `code/` folder; letters A to
G and O1 to O9 are the shared methods and open details of claims/cavanagh-2018.yaml.

- Epochs, references, the four dropped sites, the order of the steps: Step1, APPLE_PDDys (B).
- `channel_flags`, `epoch_flags`, `hurst`: the measures of FASTER 1.2.4 (channel_properties.m,
  epoch_properties.m, hurst_exponent.m), which APPLE_PDDys calls. pop_rejchan is called with its
  defaults, which in EEGLAB are the raw kurtosis over all samples and a threshold of 400.
- `interpolate`: EEGLAB's eeg_interp.m, spherical splines (m = 4, 7 terms).
- `infomax`: Step1 calls runica without options, which is logistic infomax. The same objective
  is maximised here with the Picard algorithm (Ablin, Cardoso and Gramfort 2018), written out in
  `_ica` so that it works a cache-sized block at a time. It starts from the identity after
  whitening to the data's rank, so no random number is used, and it is fitted to every second
  sample (250 Hz, above twice the recording's 100 Hz band). A substitution of the optimiser, not
  of the model.
- Blink components (O1): `veog` and `template` are the two rules in APPLE_PDDys. The components the
  authors picked by eye are numbered for their own decomposition and cannot be followed.
  Three more removals are checks and not readings of the paper. `band` is the VEOG rule with the
  VEOG and the components filtered to 1 to 20 Hz, where blinks are, because the raw VEOG drifts.
  `start1` and `start2` are the VEOG rule on ICAs started from random rotations, which show how much
  a result depends on the solution the ICA ends in.
- Filters: eegfilt.m (least-squares low-pass of order 75, run forward and backward) and eegfiltfft.m
  (Fourier coefficients up to the cutoff set to zero), both over the joined epochs, as Step2 calls
  them. Component removal is a fixed mixing of the channels, so it commutes with the filters and
  the averages and is applied after them (`P` in what `process` returns).
- Wavelets: width 4/(2 pi f) and 1 to 50 Hz (Methods); 3 to 10 cycles (Step2) as a variant.
- 100 Hz epochs: pop_resample.m's anti-aliasing filter (cutoff 0.9 and transition 0.2 of the new
  Nyquist frequency), epoch by epoch, then the 0.1 Hz high-pass (Step4).
"""

from __future__ import annotations

import ctypes
import glob
import io
import os
import zlib
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

# One thread per process and one instruction set: OpenBLAS, numba and numpy otherwise pick their kernels by
# the processor, and the rounding differs. Runs on one machine then repeat digit for digit. Different machines
# still do not agree: the ICA of some recordings can end in another solution, for a cause that was not found.
# Needs a processor with AVX2. The names numpy gives its groups of instructions change between versions (these
# are of 2.5) and an unknown name is ignored, so `machine_code` reports what is in force.
for _k, _v in {"OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "NUMBA_NUM_THREADS": "1",
               "OPENBLAS_CORETYPE": "Haswell", "NUMBA_CPU_NAME": "haswell", "NUMBA_CPU_FEATURES": "+avx2,+fma,+bmi,+bmi2",
               "NPY_DISABLE_CPU_FEATURES": "X86_V4 AVX512_ICL AVX512_SPR"}.items():
    os.environ.setdefault(_k, _v)

import numpy as np
import pandas as pd
import requests
import scipy.fft as sfft
from scipy import ndimage, signal, stats
from scipy.io import loadmat
from scipy.special import eval_legendre

DATASET, TAG = "ds003490", "1.1.0"
GRAPHQL = "https://openneuro.org/crn/graphql"
FS = 500
CODES = {"S200": "target", "S201": "standard", "S202": "novel"}
CONDS = ["standard", "target", "novel"]
DROPPED = ["FT9", "TP9", "TP10", "FT10"]       # Step1, channels 5, 10, 21, 27 of 64
SOUND_DELAY = {"standard": 450, "target": 450, "novel": 0}   # ms after the trigger (A)
T = np.arange(-500, 1501, 2)                   # ms, ERP window
T0 = np.arange(0, 1501, 2)                     # ms, tested window
FREQS = np.logspace(0, np.log10(50), 50)       # Methods: 1 to 50 Hz, 50 logarithmic steps
FREQS_CODE = np.logspace(.01, 1.7, 50)         # Step2
CLASS_T = np.arange(250, 1001, 10)             # ms, 76 samples at 100 Hz (G)
BLINK = ["veog", "template"]                   # the two readings of O1
CHECKS = ["band", "start1", "start2"]          # further removals, as checks (see above)
PAPER = "cavanagh-2018"


def machine_code():
    """The instruction groups numpy may use beyond its baseline, and the kernels of its OpenBLAS."""
    from numpy._core import _multiarray_umath as m
    on = [k for k in m.__cpu_dispatch__ if m.__cpu_features__[k]]
    lib = ctypes.CDLL(glob.glob(os.path.join(np.__path__[0] + ".libs", "libscipy_openblas64*"))[0])
    config = lib.scipy_openblas_get_config64_
    config.restype = ctypes.c_char_p
    return dict(numpy=on, openblas=config().decode().split()[-2], numba=os.environ["NUMBA_CPU_NAME"])


def fingerprint(arrays):
    """Checksum of the exact bytes of some arrays: equal in two runs only when every digit is."""
    c = 0
    for a in arrays:
        c = zlib.crc32(np.ascontiguousarray(a).tobytes(), c)
    return f"{c:08x}"


def rng_for(claim, offset=0, second=0):
    """The claim's generator (docs/protocol.md): crc32 of "<paper>/<claim>", plus an offset."""
    return np.random.default_rng(zlib.crc32(f"{PAPER}/{claim}".encode()) + second + offset)


# ---------------------------------------------------------------- the archive

def snapshot_files():
    """{filename: {size, id, url}} of the pinned snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls directory } } }' % (DATASET, TAG))
    r = requests.post(GRAPHQL, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
            for f in r.json()["data"]["snapshot"]["files"] if not f.get("directory")}


def fetch(url, tries=5):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=300)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(fetch(files[name]["url"])), sep="\t", dtype=str,
                       keep_default_na=False)


def read_header(files, stem):
    """Header of one recording: channel names, positions and events (from the .set file)."""
    m = loadmat(io.BytesIO(fetch(files[stem + "_eeg.set"]["url"])), squeeze_me=True,
                struct_as_record=False)
    g = (lambda k: getattr(m["EEG"], k)) if "EEG" in m else m.__getitem__
    ev = g("event")
    return dict(n_ch=int(g("nbchan")), n=int(g("pnts")), fs=float(g("srate")),
                names=[c.labels for c in g("chanlocs")],
                types=np.array([str(e.type).replace(" ", "") for e in ev]),
                latency=np.array([float(e.latency) for e in ev]))


def channel_positions(files):
    """The 60 analysed sites, as the paper's own table code/BV_Chanlocs_60.mat lists them."""
    c = loadmat(io.BytesIO(fetch(files["code/BV_Chanlocs_60.mat"]["url"])), squeeze_me=True,
                struct_as_record=False)["BV_Chanlocs_60"]
    return dict(names=[x.labels for x in c], xyz=np.array([[x.X, x.Y, x.Z] for x in c], float),
                theta=np.array([x.theta for x in c], float),
                radius=np.array([x.radius for x in c], float))


# ---------------------------------------------------------------- artifacts (APPLE_PDDys, FASTER)

def hurst(x):
    """hurst_exponent.m: slope of log(bin * SD) on log(bin) as adjacent samples are averaged."""
    xs, ys, b = [], [], 1
    while x.size > 4:
        xs.append(b)
        ys.append(b * x.std(ddof=1))
        n = x.size // 2
        x = (x[:2 * n:2] + x[1:2 * n:2]) * .5
        b *= 2
    if min(ys) <= 0:
        return np.nan
    return np.polyfit(np.log(xs), np.log(ys), 1)[0]


def _z(m):
    """min_z_JFC: z over rows, not-a-number set to zero."""
    m = m - m.mean(0)
    with np.errstate(all="ignore"):
        return np.nan_to_num(m / m.std(0, ddof=1), nan=0., posinf=0., neginf=0.)


def channel_flags(x, pos, ref):
    """Channels flagged by pop_rejchan (kurtosis > 400) or FASTER (variance, Hurst, |z| > 3)."""
    th, r = np.deg2rad(pos["theta"]), pos["radius"]
    d = np.sqrt(np.maximum(r**2 + r[ref]**2 - 2 * r * r[ref] * np.cos(th - th[ref]), 0))
    v = x.var(1, ddof=1)
    v = v - np.polyval(np.polyfit(d, v, 2), d)      # corrected for distance from the reference
    h = np.array([hurst(c) for c in x])
    h = np.where(np.isnan(h), np.nanmean(h), h)
    faster = (np.abs(_z(np.c_[v, h])) > 3).any(1)
    c = x - x.mean(1, keepdims=True)
    with np.errstate(all="ignore"):
        k = (c**4).mean(1) / (c**2).mean(1)**2
    return faster | (np.nan_to_num(k) > 400)


def epoch_flags(e):
    """FASTER's epoch deviation, variance and amplitude range, |z| > 3. e: channel x time x epoch."""
    dev = np.abs(e.mean(1) - e.mean((1, 2))[:, None]).mean(0)
    p = np.c_[dev, e.var(1, ddof=1).mean(0), np.ptp(e, axis=1).mean(0)]
    return (np.abs(_z(p)) > 3).any(1)


def _legendre_sum(cosines, m, terms, power=None):
    n = np.arange(1, terms + 1)
    return sum((2 * k + 1) / (k * (k + 1.))**m * eval_legendre(k, cosines) for k in n) / (4 * np.pi)


def interpolate(x, bad, xyz):
    """eeg_interp.m, spherical: replace the bad rows of x by a spline through the others."""
    u = xyz / np.linalg.norm(xyz, axis=1, keepdims=True)
    # eeg_interp takes 1 minus the chord length, where Perrin et al. have the cosine
    ei = lambda a, b: np.clip(1 - np.linalg.norm(a[:, None] - b[None], axis=2), -1, 1)
    good = ~bad
    g = _legendre_sum(ei(u[good], u[good]), 4, 7)
    gb = _legendre_sum(ei(u[bad], u[good]), 4, 7)
    ng = good.sum()
    pinv = np.linalg.pinv(np.vstack([g, np.ones(ng)]))[:, :ng]
    centre = np.eye(ng) - 1. / ng
    w = gb @ pinv @ centre + 1. / ng
    x = x.copy()
    x[bad] = w @ x[good]
    return x


def _pass(w, x, chunk=2048):
    """Mean log cosh, tanh(y) y' and tanh'(y) (y^2)' over all samples, a cache-sized block at a time."""
    n, t = x.shape
    g, h, loss = np.zeros((n, n)), np.zeros((n, n)), 0.
    y, a, v, p = (np.empty((n, chunk), np.float32) for _ in range(4))
    for i in range(0, t, chunk):
        m = min(chunk, t - i)
        if m < chunk:
            y, a, v, p = (np.empty((n, m), np.float32) for _ in range(4))
        np.dot(w, np.ascontiguousarray(x[:, i:i + m]), out=y)
        np.abs(y, out=a)
        np.multiply(a, -2, out=v)
        np.exp(v, out=v)
        v += 1                                    # 1 + exp(-2|y|)
        np.divide(2, v, out=p)
        p -= 1                                    # tanh |y|
        loss += float(a.sum(dtype=np.float64)) + float(np.log(v, out=v).sum(dtype=np.float64))
        np.multiply(p, p, out=v)
        np.subtract(1, v, out=v)                  # derivative of tanh
        np.copysign(p, y, out=p)
        g += p @ y.T
        y *= y
        h += v @ y.T
    return loss / t, g / t, h / t


def _ica(x, tol=1e-4, max_iter=300, memory=7, start=None):
    """Picard (Ablin et al. 2018): L-BFGS on relative updates, preconditioned by the block Hessian."""
    n = x.shape[0]
    eye, w = np.eye(n), np.eye(n) if start is None else start
    f = lambda m: _pass(m.astype(np.float32), x)
    loss, g, h = f(w)
    obj, g = loss, g - eye
    mem, it = [], 0
    for it in range(1, max_iter + 1):
        if np.abs(g).max() < tol:
            break
        lam = .5 * (h + h.T - np.sqrt((h - h.T)**2 + 4))
        hr = h + np.where(lam < .01, .01 - lam, 0)
        solve = lambda m: (hr.T * m - m.T) / (hr * hr.T - 1)
        q, al = g.copy(), []
        for s, y, r in reversed(mem):
            al.append(r * (s * q).sum())
            q -= al[-1] * y
        z = solve(q)
        for (s, y, r), a_ in zip(mem, reversed(al)):
            z += s * (a_ - r * (y * z).sum())
        for direction in (-z, -g):
            step = 1.
            for _ in range(10):
                w2 = (eye + step * direction) @ w
                loss, g2, h2 = f(w2)
                obj2 = loss - np.linalg.slogdet(w2)[1]
                if obj2 < obj + 1e-7 * abs(obj):
                    break
                step /= 2
            else:
                mem = []
                continue
            break
        else:
            break
        g2 = g2 - eye
        s, y = step * direction, g2 - g
        if (s * y).sum() > 0:
            mem = (mem + [(s, y, 1 / (s * y).sum())])[-memory:]
        w, obj, g, h = w2, obj2, g2, h2
    return w, it, float(np.abs(g).max())


def infomax(x, restarts=0):
    """Unmixing W and mixing A (channel space) of logistic infomax ICA at the data's rank.

    The first solution starts from the identity. Each restart begins at a random rotation (seeded by
    the claim on the group difference), is fitted to every 16th sample and then to every second one."""
    x = x - x.mean(1, keepdims=True)
    s, u = np.linalg.eigh(x @ x.T / x.shape[1])
    keep = s > s.max() * 1e-9
    k = u[:, keep] / np.sqrt(s[keep])
    y = np.ascontiguousarray((k.T @ x[:, ::2]).astype(np.float32))
    back = u[:, keep] * np.sqrt(s[keep])
    out = []
    for i in range(restarts + 1):
        start = None
        if i:
            g = rng_for("fig2a-pd-ctl-change-differs", 1000 * i, second=9).standard_normal((len(y), len(y)))
            start = _ica(np.ascontiguousarray(y[:, ::8]), tol=1e-3, start=np.linalg.qr(g)[0])[0]
        w, it, grad = _ica(y, start=start)
        out.append((w @ k.T, back @ np.linalg.inv(w), (it, grad)))
    return out


def _over3(r):
    """Step of APPLE_PDDys: those with |z| > 3, or the largest when there is none."""
    hit = np.abs(stats.zscore(r, ddof=1)) > 3
    if not hit.any():
        hit[np.argmax(np.abs(r))] = True
    return np.flatnonzero(hit)


def blink_components(w, a, x, veog, xyz, band=True):
    """The two rules of APPLE_PDDys, correlation with the VEOG or with a frontopolar template, and the
    first one again at 1 to 20 Hz. Also what describes each component: its correlation with the VEOG,
    raw and at 1 to 20 Hz, that of its map with the template, and its rank by variance."""
    s = w @ x
    corr = lambda m, v: np.abs((m - m.mean(1, keepdims=True)) @ (v - v.mean()) / (m.std(1) * v.std() * v.size))
    r = corr(s, veog)
    rank = np.argsort(np.argsort(-(a**2).sum(0) * s.var(1))) + 1
    r_band = r if not band else corr(highpass(lowpass(s), FS, 1.), highpass(lowpass(veog[None]), FS, 1.)[0])
    front = np.flatnonzero(np.isclose(xyz[:, 0], xyz[:, 0].max()))
    d2 = ((xyz[:, None] - xyz[front][None])**2).sum(2)
    tpl = np.exp(-d2 / (2 * 30.**2)).mean(1)
    c = np.array([np.corrcoef(a[:, i], tpl)[0, 1] for i in range(a.shape[1])])
    return ({"veog": _over3(r), "template": _over3(c), "band": _over3(r_band)},
            dict(raw=r, band=r_band, template=c, rank=rank))


# ---------------------------------------------------------------- filters

def _firls_even(order, bands, desired):
    """Least-squares low-pass with an odd order (even length), as MATLAB's firls designs it."""
    n = (order + 1) // 2
    w = np.concatenate([np.linspace(lo, hi, 6000) for lo, hi in bands])
    dw = np.concatenate([np.full(6000, np.sqrt(hi - lo)) for lo, hi in bands])
    d = np.concatenate([np.full(6000, v) for v in desired])
    basis = 2 * np.cos(np.pi * w[:, None] * (np.arange(n) + .5))
    q, r = np.linalg.qr(basis * dw[:, None])       # np.linalg.lstsq crashes with the kernels fixed above
    h = np.linalg.solve(r, q.T @ (d * dw))          # on some processors with AVX-512
    return np.concatenate([h[::-1], h])


LOWPASS_20 = _firls_even(75, [(0, 20 / 250), (20 * 1.15 / 250, 1)], [1, 0])


def lowpass(x):
    """eegfilt(x, 500, [], 20): forward and backward."""
    return signal.filtfilt(LOWPASS_20, 1., x, axis=1, padlen=225)


def highpass(x, fs, cut):
    """eegfiltfft(x, fs, cut, []): Fourier coefficients up to the one nearest the cutoff are zeroed."""
    n = x.shape[1]
    f = sfft.rfft(x, axis=1)
    f[:, :int(np.argmin(np.abs(np.arange(n) * fs / n - cut))) + 1] = 0
    f[:, int(np.ceil(n / 2)) - 1:] = 0
    return sfft.irfft(f, n=n, axis=1)


def _resample_filter():
    fc, df = .9 / 5, .2 / 5
    m = int(np.ceil((-20 * np.log10(.002) - 7.95) / (2.285 * np.pi * df) / 2) * 2)
    k = np.arange(-m // 2, m // 2 + 1)
    b = fc * np.sinc(fc * k) * np.kaiser(m + 1, 5)
    return b / b.sum()


RESAMPLE = _resample_filter()


def to_100hz(e):
    """pop_resample(EEG, 100): each epoch padded with its end values, filtered, every fifth sample."""
    half = len(RESAMPLE) // 2
    p = np.concatenate([np.repeat(e[:, :1], half, 1), e, np.repeat(e[:, -1:], half, 1)], 1)
    return signal.oaconvolve(p, RESAMPLE[None, :, None], mode="valid", axes=1)[:, ::5]


# ---------------------------------------------------------------- one recording

def tertiles(n, how=round):
    """First, middle and last third of n trials in order of time (Step2; D)."""
    k = int(np.floor(n / 3 + .5)) if how is round else n // 3
    return [np.arange(0, k), np.arange(k, 2 * k), np.arange(2 * k, n)]


def itpc(x, sel, n_t, freqs, sigma):
    """Phase consistency from 0 to 1500 ms after novel sounds, for each list of epochs in sel."""
    n = x.size
    t = np.arange(-1000, 1001) / FS
    nfft = sfft.next_fast_len(n + t.size - 1)
    fx = sfft.fft(x, nfft)
    out = np.empty((len(sel), len(freqs), T0.size), np.float32)
    lo = (0 + 2000) // 2
    for i, (f, s) in enumerate(zip(freqs, sigma)):
        c = sfft.ifft(fx * sfft.fft(np.exp(2j * np.pi * f * t - t**2 / (2 * s**2)), nfft))
        c = c[1000:1000 + n].reshape(-1, n_t)[:, lo:lo + T0.size]
        c /= np.abs(c)
        for j, k in enumerate(sel):
            out[j, i] = np.abs(c[k].mean(0))
    return out


def process(files, stem, pos, want_raw=False):
    """Everything the claims need from one recording."""
    h = read_header(files, stem)
    raw = np.frombuffer(fetch(files[stem + "_eeg.fdt"]["url"]), "<f4").reshape(h["n"], h["n_ch"])
    names = h["names"]
    is_stim = np.isin(h["types"], list(CODES))
    onset = np.round(h["latency"][is_stim]).astype(int) - 1
    cond = np.array([CODES[c] for c in h["types"][is_stim]])
    inside = (onset >= 1000) & (onset + 1000 <= h["n"])
    n_all = {c: int((cond == c).sum()) for c in CONDS}
    order = np.flatnonzero(inside)                       # position of each epoch in the session
    onset, cond = onset[inside], cond[inside]
    idx = (onset[:, None] + np.arange(-1000, 1000)).ravel()
    n_t, n_e = 2000, onset.size

    scalp = raw[idx, :63].T.astype(np.float64)
    veog = raw[idx, names.index("VEOG")].astype(np.float64)
    raw_sd = float(np.median(scalp.std(1)))
    raw_range = (float(np.percentile(scalp, .1)), float(np.percentile(scalp, 99.9)))
    del raw
    keep = [names.index(c) for c in pos["names"][:-1]]
    x = np.vstack([scalp[keep], np.zeros(scalp.shape[1])])   # CPz, the recording reference, is zero
    x -= scalp.sum(0) / 64                                   # average of the 64 sites
    del scalp
    x -= x.mean(0)                                           # and again of the 60 kept
    x = x.reshape(60, n_e, n_t)
    x -= x.mean(2, keepdims=True)
    x = x.reshape(60, -1)
    fcz = pos["names"].index("FCz")
    x -= x[fcz].copy()                                       # referred to FCz for FASTER
    bad = channel_flags(x, pos, fcz)
    if bad.any():
        x = interpolate(x, bad, pos["xyz"])
    x -= x.mean(0)
    e = x.reshape(60, n_e, n_t)
    rej = epoch_flags(e.transpose(0, 2, 1))
    e = e[:, ~rej].copy()
    veog = veog.reshape(n_e, n_t)[~rej].ravel()
    cond, order = cond[~rej], order[~rej]
    n_e = cond.size
    x = e.reshape(60, -1)
    del e

    fits = infomax(x, restarts=2)
    w, a, n_iter = fits[0]
    comps, about = blink_components(w, a, x, veog, pos["xyz"])
    r = about["raw"]
    P = {k: np.eye(60) - a[:, c] @ w[c] for k, c in comps.items()}
    for i, (w_, a_, _it) in enumerate(fits[1:], 1):
        c = blink_components(w_, a_, x, veog, pos["xyz"], band=False)[0]["veog"]
        P[f"start{i}"] = np.eye(60) - a_[:, c] @ w_[c]

    where = {c: np.flatnonzero(cond == c) for c in CONDS}
    out = dict(stem=stem, bad=[pos["names"][i] for i in np.flatnonzero(bad)], n_all=n_all,
               n_epochs=int(rej.size), n_rejected=int(rej.sum()), rank=w.shape[0], n_iter=n_iter,
               n_removed={k: len(c) for k, c in comps.items()}, top_veog_r=float(r.max()),
               same_components=set(comps["veog"]) == set(comps["template"]),
               blink={k: {q: [float(v) for v in about[q][c]] for q in about} for k, c in comps.items()},
               same_band=set(comps["veog"]) == set(comps["band"]),
               n={c: len(k) for c, k in where.items()},
               order={c: order[k] for c, k in where.items()},
               P={k: p.astype(np.float32) for k, p in P.items()},
               raw_sd=raw_sd, raw_range=raw_range)

    # ERPs: channel x time, average-referenced, before component removal
    low = lowpass(x)
    sets = {(c, "all"): k for c, k in where.items()}
    for c, k in where.items():
        for j, part in enumerate(tertiles(k.size)):
            sets[c, j] = k[part]
    erp = {}
    for cut in (.1, 1.):
        y = highpass(low, FS, cut).reshape(60, n_e, n_t)
        if cut == 1.:                                        # does each rule remove the blinks?
            eye = highpass(lowpass(veog[None]), FS, 1.)[0]
            fp = [pos["names"].index(c) for c in ("Fp1", "Fp2")]
            m = {"before": np.eye(60), **P}
            out["blink_r"] = {k: float(np.abs(np.corrcoef((p[fp] @ y.reshape(60, -1)).mean(0), eye)[0, 1]))
                              for k, p in m.items()}
            front = {k: (p[fp] @ y.reshape(60, -1)).mean(0) for k, p in m.items() if k not in ("start1", "start2")}
            out["eye"] = {k: (float(v.std()), float(stats.kurtosis(v))) for k, v in {"VEOG": eye, **front}.items()}
        for (c, part), k in sets.items():
            if cut == 1. and (c, part) != ("novel", "all"):
                continue
            z = (2000 + SOUND_DELAY[c]) // 2                 # sample of the sound
            m = y[:, k, z - 250:z + 751].mean(1)             # -500 to 1500 ms
            m -= m[:, 150:251].mean(1, keepdims=True)        # -200 to 0 ms
            erp[c, part, cut] = m.astype(np.float32)
    out["erp"] = erp
    del low, y

    # phase consistency at FCz, novel trials: all, first, middle and last third
    sel = [where["novel"]] + [sets["novel", j] for j in range(3)]
    s_paper = 4 / (2 * np.pi * FREQS)
    s_code = np.logspace(np.log10(3), 1, 50) / (2 * np.pi * FREQS_CODE)
    out["itpc"] = {}
    for k, p in P.items():
        f = p[fcz] @ x
        out["itpc"][k, "paper"] = itpc(f, sel, n_t, FREQS, s_paper)
        if k in BLINK:
            out["itpc"][k, "code"] = itpc(f, sel, n_t, FREQS_CODE, s_code)

    # 100 Hz epochs, 250 to 1000 ms, before component removal: trial x channel x time
    y = to_100hz(x.reshape(60, n_e, n_t).transpose(0, 2, 1)).transpose(0, 2, 1)
    y = highpass(y.reshape(60, -1), 100, .1).reshape(60, n_e, -1)
    out["trials"] = {}
    for c, k in where.items():
        z = (2000 + SOUND_DELAY[c]) // 10
        s = y[:, k] - y[:, k, z - 20:z + 1].mean(2, keepdims=True)
        out["trials"][c] = s[:, :, z + 25:z + 101].transpose(1, 0, 2).astype(np.float32)
    if want_raw:
        out["debug"] = dict(x=x, w=w, a=a, comps=comps, veog=veog)
    return out


def _job(args):
    return process(*args)


def process_all(files, stems, pos, workers=4):
    # fresh processes, so that each starts with the one-thread limit set above
    with ProcessPoolExecutor(workers, mp_context=get_context("spawn")) as ex:
        return list(ex.map(_job, [(files, s, pos) for s in stems]))
