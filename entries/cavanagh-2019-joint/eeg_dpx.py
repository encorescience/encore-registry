"""EEG processing for Cavanagh et al. (2019), one recording at a time, in memory.

Claims C to F (claims/cavanagh-2019-joint.yaml), which cite the paper's Methods ("EEG Recording and
Preprocessing") and the authors' STEP1, APPLE_DPX and STEP2, in the snapshot's code/ folder. Details the claims
file does not give were read in those scripts and in the public source of the functions they call: FASTER's
channel_properties, epoch_properties and hurst_exponent, pop_rejchan's defaults (kurtosis above 400, not
normalized), EEGLAB's spherical interpolation, and laplacian_perrinX (m = 4, 20 terms for up to 100 electrodes).

Standard choices for details that the paper does not fix, or that are changed to fit the time limit:
- the ICA is the same infomax objective as EEGLAB's runica, solved by Picard's algorithm to a gradient below 1e-6,
  on every 18th sample (about 60,000 per recording). `ica_checks` fits it again in three other ways;
- after the artifact steps every second sample is kept (250 Hz; the recordings are low-passed at 100 Hz);
- each epoch is convolved on its own from -2 to 3 s, where STEP2 convolves the epochs end to end (`steps` compares
  the two).

`steps` changes one processing step at a time, for the comparison with the synchrony the authors deposited.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
# One set of linear algebra kernels on every machine; the L2 size avoids a crash of OpenBLAS 0.3.34 on AMD Zen 4 and 5
os.environ.setdefault("OPENBLAS_CORETYPE", "Haswell")
os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")
# numpy's AVX-512 versions of exp and others round differently from those other processors run
os.environ.setdefault("NPY_DISABLE_CPU_FEATURES", "X86_V4 AVX512_ICL AVX512_SPR")

import io

import numpy as np
import pandas as pd
from numpy.polynomial import legendre
from scipy import signal, stats

import dpx

FS = 500
KEEP = [i for i in range(64) if i not in (4, 9, 20, 26)]  # STEP1 drops channels 5, 10, 21 and 27
# The recorded channels in STEP1's order (channels.tsv of every recording but six), then CPz
ORDER = ("Fp1 Fz F3 F7 FT9 FC5 FC1 C3 T7 TP9 CP5 CP1 Pz P3 P7 O1 Oz O2 P4 P8 TP10 CP6 CP2 Cz C4 T8 FT10 FC6 FC2 F4 F8 "
         "Fp2 AF7 AF3 AFz F1 F5 FT7 FC3 FCz C1 C5 TP7 CP3 P1 P5 PO7 PO3 POz PO4 PO8 P6 P2 CP4 TP8 C6 C2 FC4 FT8 F6 F2 "
         "AF4 AF8 CPz").split()
FREX = np.logspace(.01, 1.7, 50)  # STEP2
WIDTH = np.logspace(np.log10(3), np.log10(10), 50) / (2 * np.pi * FREX)
F45 = 19  # STEP2: fi = 20, "4.5 Hz", which is 4.6 Hz
TMAP = np.arange(-500, 1001, 10)  # ms, output times of the maps
POWER_WIN, ISPC_WIN = (300, 600), (400, 700)  # Claims F

# Channels the authors named by hand in APPLE_DPX.m, as numbers of the 60 (from 1) or labels
HAND = {(3017, 1): [39], (3033, 1): [10], (3068, 1): [20], (3048, 3): [17], (3074, 1): [50], (3033, 2): [36, 37],
        (3037, 2): [50], (3037, 3): [10], (3092, 1): [49], (3045, 2): ["C1", "P2"], (3059, 1): ["P8"],
        (3094, 2): ["FT7"], (3104, 1): ["CP1"], (3108, 1): ["CP1"], (3094, 3): ["CP5", "CP3"], (3100, 2): ["Pz"],
        (3102, 2): ["C1"], (3116, 1): ["AF3"], (3106, 1): ["PO3"], (3104, 2): ["P1"], (3065, 1): ["FCz", "Cz"]}


class Montage:
    """Labels and positions of the 60 channels, from code/BV_Chanlocs_60.mat."""

    def __init__(self):
        c = dpx.read_mat("code/BV_Chanlocs_60.mat")["BV_Chanlocs_60"]
        self.labels = [str(x.labels) for x in c]
        self.xyz = np.array([[x.X, x.Y, x.Z] for x in c], float)
        self.theta, self.radius = np.array([x.theta for x in c], float), np.array([x.radius for x in c], float)
        self.unit = self.xyz / np.sqrt((self.xyz ** 2).sum(1)).max()
        self.cos = np.clip(1 - ((self.unit[:, None] - self.unit[None]) ** 2).sum(-1) / 2, -1, 1)
        self.laplacian = self._laplacian()

    def index(self, label):
        return self.labels.index(label)

    @staticmethod
    def _series(cos, m, order):
        n = np.arange(1, order + 1)
        return legendre.legval(cos, np.r_[0, (2 * n + 1) / (n * (n + 1.)) ** m]) / (4 * np.pi)

    def _laplacian(self, smoothing=1e-6):
        """laplacian_perrinX as a 60 by 60 matrix."""
        G, H = self._series(self.cos, 4, 20), self._series(self.cos, 3, 20)
        Gi = np.linalg.inv(G + np.eye(60) * smoothing)
        s = Gi.sum(0)
        return H @ (Gi - np.outer(s, s) / s.sum())

    def interpolation(self, bad, exact=False):
        """EEGLAB's spherical spline (m = 4, 7 terms) as a 60 by 60 matrix that replaces the bad channels.

        EEGLAB's computeg (functions/popfunc/eeg_interp.m) takes 1 minus the distance between two sites on the unit
        sphere where the cosine of their angle, 1 minus half the squared distance, belongs. The authors' data went
        through that code, so it is followed here. exact: the cosine, for comparison."""
        u = self.xyz / np.sqrt((self.xyz ** 2).sum(1))[:, None]
        d2 = ((u[:, None] - u[None]) ** 2).sum(-1)
        ei = np.clip(1 - d2 / 2, -1, 1) if exact else 1 - np.sqrt(d2)
        good = np.setdiff1d(np.arange(60), bad)
        n = len(good)
        A = np.zeros((n + 1, n))
        A[:n] = np.eye(n) - 1 / n  # the mean of the good channels is taken out and put back
        C = np.linalg.pinv(np.vstack([self._series(ei[np.ix_(good, good)], 4, 7), np.ones(n)])) @ A
        M = np.eye(60)
        M[bad] = 0
        M[np.ix_(bad, good)] = self._series(ei[np.ix_(bad, good)], 4, 7) @ C + 1 / n
        return M


def _z(a):
    return (a - a.mean(0)) / a.std(0, ddof=1)


def hurst(X):
    """FASTER's hurst_exponent, for each row."""
    x, y, size, data = [], [], 1, X
    while data.shape[1] > 4:
        x.append(np.log(size))
        y.append(np.log(size * data.std(1, ddof=1)))
        n = data.shape[1] // 2
        data = (data[:, :2 * n:2] + data[:, 1:2 * n:2]) * .5
        size *= 2
    return np.polyfit(x, np.array(y), 1)[0]


def bad_channels(D, mon, key, lacking=()):
    """APPLE_DPX on data referenced to FCz: FASTER's variance and Hurst exponent at z > 3, kurtosis above 400,
    and the channels named by hand. D is channels by samples."""
    use = np.setdiff1d(np.arange(60), lacking)
    full = np.zeros(60, bool)
    ref = mon.index("FCz")
    th, r = np.deg2rad(mon.theta), mon.radius
    dist = np.sqrt(r[ref] ** 2 + r ** 2 - 2 * r[ref] * r * np.cos(th[ref] - th))
    dist, D = dist[use], D[use]
    var = D.var(1, ddof=1)
    var = var - np.polyval(np.polyfit(dist, var, 2), dist)
    with np.errstate(divide="ignore", invalid="ignore"):
        live = D.any(1)  # the reference is zero; FASTER gives it the mean of the others
        h = np.zeros(len(D))
        h[live] = hurst(D[live])
        h[~live] = h[live].mean()
        bad = (np.abs(_z(var)) > 3) | (np.abs(_z(h)) > 3) | (stats.kurtosis(D[:, ::4], axis=1) > 400)
    full[use] = bad
    for c in HAND.get(key, []):
        full[c - 1 if isinstance(c, int) else mon.index(c)] = True
    return np.flatnonzero(full)


def bad_epochs(D):
    """FASTER's mean deviation, variance and amplitude range at z > 3. D is epochs by channels by samples."""
    m = D.mean(2)
    p = np.c_[np.abs(m - m.mean(0)).mean(1), D.var(2, ddof=1).mean(1), (D.max(2) - D.min(2)).mean(1)]
    return (np.abs(_z(p)) > 3).any(1)


def infomax(X, W, tol, max_iter, block=512, memory=7):
    """Picard's algorithm (Ablin, Cardoso and Gramfort 2018) without the orthogonal constraint and with the tanh score,
    which is runica's objective. Its direction and its regularized Hessian are those of the python-picard package. The
    loss, gradient and Hessian are summed in double precision over blocks of samples that fit in the processor's cache,
    which is several times faster than the package when four recordings are processed at once, so that the fit can be
    carried to convergence. Returns W, the number of iterations and the largest element of the gradient."""
    from picard._core_picard import _l_bfgs_direction, _regularize_hessian
    n, p = X.shape
    parts = [np.ascontiguousarray(X[:, i:i + block]) for i in range(0, p, block)]
    one = np.ones(n)

    def at(W):
        G, h, loss = np.zeros((n, n)), np.zeros((n, n)), 0.
        for part in parts:
            Y = W @ part
            a = np.abs(Y)
            e = np.exp(-2 * a)
            loss += a.sum() + np.log(np.multiply.reduce(1 + e, axis=1)).sum()  # log(2 cosh(Y)), at most 2 ** block
            psi = np.copysign((1 - e) / (1 + e), Y)  # tanh(Y)
            G += psi @ Y.T
            h += (1 - psi * psi) @ (Y * Y).T
        return loss / p - np.linalg.slogdet(W)[1], G / p - np.eye(n), h / p

    loss, G, h = at(W)
    mem = [], [], []
    for it in range(max_iter):
        if np.abs(G).max() < tol:
            break
        h = _regularize_hessian(h, one, .01)
        for direction in (_l_bfgs_direction(G, h, one, *mem, False), -G):
            for a in .5 ** np.arange(10):  # step halved until the loss does not rise
                new = W + a * direction @ W
                new_loss, new_G, new_h = at(new)
                if new_loss < loss + 1e-13:
                    break
            else:
                mem = [], [], []
                continue
            break
        else:
            break
        step, change = a * direction, new_G - G
        if (step * change).sum() > 0:
            for kept, v in zip(mem, (step, change, 1 / (step * change).sum())):
                kept.append(v)
                del kept[:-memory]
        W, loss, G, h = new, new_loss, new_G, new_h
    return W, it, float(np.abs(G).max())


def fit_ica(X, tol=1e-6, max_iter=1000, start="components", reverse=False):
    """Infomax ICA of channels by samples, after a reduction to the rank of the data (pop_runica does the same). It has
    no random start: it starts from the whitened principal components, as runica does after its `pca` option.
    start "channels": from the data whitened without leaving the channels (the symmetric square root), for comparison.
    reverse: the same samples summed in reverse order, which changes the rounding and nothing else, for comparison."""
    X = X[:, ::-1] if reverse else X
    X = X - X.mean(1, keepdims=True)
    w, E = np.linalg.eigh(X @ X.T / X.shape[1])
    keep = w > w.max() * 1e-7
    E = E[:, keep]
    K = (E / np.sqrt(w[keep])).T
    W0 = np.eye(keep.sum())
    if start == "channels":  # the rotation nearest to one component per channel
        u, _, vt = np.linalg.svd(E[np.argsort((E ** 2).sum(1))[::-1][:keep.sum()]])
        W0 = u @ vt
    Z = K @ X
    W0, _, _ = infomax(Z[:, (Z.shape[1] - 1) % 4 if reverse else 0::4], W0, 1e-3, max_iter)  # every fourth sample, for speed
    W, n_iter, gradient = infomax(Z, W0, tol, max_iter)
    U = W @ K
    return U, np.linalg.pinv(U), n_iter, gradient


def blink_components(act, A, veog, mon):
    """The two automatic rules of APPLE_DPX, readings (a) and (b) of Claims O1."""
    r = np.abs(np.corrcoef(act, veog)[-1, :-1])
    a = np.flatnonzero(np.abs(_z(r)) > 3)
    a = a if len(a) else np.array([r.argmax()])
    front = np.flatnonzero(mon.xyz[:, 0] >= mon.xyz[:, 0].max() - 1e-6)
    d2 = ((mon.xyz[:, None] - mon.xyz[front][None]) ** 2).sum(-1)
    t = np.corrcoef(A.T, np.exp(-d2 / (2 * 30 ** 2)).mean(1))[-1, :-1]
    b = np.flatnonzero(np.abs(_z(t)) > 3)
    b = b if len(b) else np.array([np.abs(t).argmax()])
    return a, b, r, t


def kernels(out_ms, freqs, lowpass=False, fs=250, t0=-2000, n=1250):
    """Matrices (samples by output times) that apply STEP2's Morlet wavelets to an epoch from t0 ms.
    lowpass: the 20 Hz filter STEP2 had already applied to the Laplacian data (Claims, text against code)."""
    t = (t0 + np.arange(n) * 1000 / fs) / 1000
    out = []
    for f in freqs:
        lag = np.asarray(out_ms)[None, :] / 1000 - t[:, None]
        k = np.exp(2j * np.pi * FREX[f] * lag - lag ** 2 / (2 * WIDTH[f] ** 2))
        k[np.abs(lag) > 2] = 0
        if lowpass:
            fir = signal.firwin(39, 20 * 1.075, fs=fs)
            k = signal.fftconvolve(k, np.convolve(fir, fir)[:, None], mode="same")
        out.append(k.astype(np.complex64))
    return np.stack(out)


_K = {}


def _kernel(name):
    if name not in _K:
        base = np.arange(-300, -199, 4)
        if name == "map":
            _K[name] = kernels(np.r_[TMAP, base], range(50))
        elif name == "map20":
            _K[name] = kernels(np.r_[TMAP, base], range(50), lowpass=True)
        else:
            _K[name] = kernels(np.r_[np.arange(300, 701, 4), base], [F45])[0]
    return _K[name]


def epochs(stem, tr, mon):
    """Cue-locked epochs (-2000 to 6998 ms) in uV: the 63 recorded EEG channels and CPz, in STEP1's order, and the
    VEOG; epochs by channels by samples. Epochs that run off the recording or over a boundary event (a pause or a
    join) are left out, as pop_epoch does. Also the channels the recording lacks.

    Six recordings have CPz as a recorded channel and no T7 and T8. There CPz is used as recorded, and T7 and T8
    are interpolated with the bad channels.
    """
    names = pd.read_csv(io.BytesIO(dpx.read(stem + "channels.tsv")), sep="\t").name.tolist()
    ev = pd.read_csv(io.BytesIO(dpx.read(stem + "events.tsv")), sep="\t")
    cut = ev.onset[ev.value.astype(str).str.contains("boundary")].values * FS
    raw = np.frombuffer(dpx.read(stem + "eeg.fdt"), "<f4").reshape(-1, len(names))
    start = np.round(tr.onset.values * FS).astype(int) - 2 * FS
    ok = (start >= 0) & (start + 9 * FS <= len(raw))
    for c in cut[cut > 0]:
        ok &= ~((start < c) & (c < start + 9 * FS))
    D = np.zeros((int(ok.sum()), 64, 9 * FS), np.float32)
    lacking = [c for c in ORDER[:63] if c not in names]
    for i, s0 in enumerate(start[ok]):
        block = raw[s0:s0 + 9 * FS].T
        for j, c in enumerate(ORDER):
            if c in names:
                D[i, j] = block[names.index(c)]
    veog = np.stack([raw[s0:s0 + 9 * FS, names.index("VEOG")] for s0 in start[ok]])
    return D, veog, ok, [mon.index(c) for c in lacking]


def _reref(mon, bad, exact=False, dtype=np.float32):
    """Bad channels interpolated in the FCz reference, as APPLE_DPX does, then the average reference."""
    if not len(bad):
        return np.eye(60, dtype=dtype)
    T = mon.interpolation(bad, exact) @ (np.eye(60) - np.eye(60)[mon.index("FCz")])
    return (T - T.mean(0)).astype(dtype)


def steps(raw, whole, rej, bad, clean, tr, keys, mon):
    """Left ISPC (FCz with F5), B minus A, at 4.6 Hz over TMAP, mean over the draws in keys, with one step changed at
    a time. raw: every epoch before interpolation; whole: FCz and F5 of the epochs kept, after every step of reading
    (b), from -2 to 7 s, for the convolution end to end."""
    sel, K = [mon.index("FCz"), mon.index("F5")], kernels(TMAP, [F45])[0]
    good, marked, unmarked = ~rej, tr.cue_ok.values == 1, tr.cue_ok.values != 0
    T, L = _reref(mon, bad), mon.laplacian

    def diff(z, ok):
        u = _unit(z)
        d = u[:, 0] * u[:, 1].conj()
        isB, isA = tr.B.values & ok, ~tr.B.values & ok
        n = int(min(isB.sum(), isA.sum()))
        order = np.argsort(np.where(isA[None], keys[:, tr.cue.values], np.inf), 1)[:, :n]
        return (np.abs(d[isB].mean(0)) - np.mean([np.abs(d[o].mean(0)) for o in order], 0)).astype(np.float32)

    def one(M, ok):
        return diff(np.einsum("ect,to->eco", np.einsum("ij,ejt->eit", M[sel].astype(np.float32), raw, optimize=True), K,
                              optimize=True), ok)

    out = {"as run, reading (a)": one(L @ clean["a"] @ T, good & marked),
           "as run, reading (b)": one(L @ clean["b"] @ T, good & marked),
           "(b), interpolation with the exact cosine": one(L @ clean["b"] @ _reref(mon, bad, True), good & marked),
           "(b), no interpolation": one(L @ clean["b"], good & marked),
           "no blink component removed": one(L @ T, good & marked),
           "(b), no epoch rejected": one(L @ clean["b"] @ T, marked),
           "(b), unmarked cue responses kept": one(L @ clean["b"] @ T, good & unmarked),
           "(b), no surface Laplacian": one(clean["b"] @ T, good & marked)}
    t = np.arange(-500, 501) / 250
    w = np.exp(2j * np.pi * FREX[F45] * t - t ** 2 / (2 * WIDTH[F45] ** 2))
    z = signal.fftconvolve(whole.transpose(1, 0, 2).reshape(2, -1), w[None], mode="same", axes=1)
    z = z.reshape(2, len(whole), -1)[:, :, (TMAP + 2000) // 4].transpose(1, 0, 2)
    full = np.ones((len(rej), 2, len(TMAP)), complex)
    full[~rej] = z
    out["(b), epochs convolved end to end"] = diff(full, good & marked)
    return out


def preprocess(stem, tr, key, mon, keys=None, ica_check=False):
    """Claims C. Returns the epochs kept (60 channels, average reference, -2 to 3 s at 250 Hz), and the matrices
    that remove the blink components under each reading. keys: also run `steps` with these draws."""
    D, veog, ok, lacking = epochs(stem, tr, mon)
    first = D.copy()  # as read; the input of the ICA is made from it in double precision, below
    tr = tr[ok].reset_index(drop=True)
    there = [i for i, c in enumerate(ORDER) if c not in [mon.labels[k] for k in lacking]]
    D[:, there] -= D[:, there].mean(1, keepdims=True)  # average reference, which re-creates CPz
    D = D[:, KEEP]
    D -= D.mean(1, keepdims=True)
    D -= D.mean(2, keepdims=True)
    D[:, lacking] = 0
    if key == (3110, 3):  # APPLE_DPX: "Too much junk up front in this guy"
        D, veog, tr, first = D[20:], veog[20:], tr[20:].reset_index(drop=True), first[20:]
    R = D - D[:, [mon.index("FCz")]]
    bad = np.union1d(bad_channels(R.transpose(1, 0, 2).reshape(60, -1), mon, key, lacking), lacking).astype(int)
    del R
    raw = D[:, :, :2500:2].copy() if keys is not None else None
    if len(bad):
        D = np.einsum("ij,ejt->eit", _reref(mon, bad), D, optimize=True)
    rej, all_tr = bad_epochs(D), tr
    D, veog, tr, first = D[~rej], veog[~rej].astype(float), tr[~rej].reset_index(drop=True), first[~rej]
    step = int(np.clip(len(D) * 9 * FS // 60000, 1, 18))
    # The same epochs as D, in double precision. Infomax can have several solutions, and the rounding of single
    # precision, which differs between processors, is enough to send some recordings to another one.
    ref = np.eye(64)
    ref[there] -= np.isin(np.arange(64), there) / len(there)
    ref = ref[KEEP] - ref[KEEP].mean(0)
    ref[lacking] = 0
    ref = (_reref(mon, bad, dtype=float) if len(bad) else np.eye(60)) @ ref
    mean = ref @ first.mean(2, dtype=float).T

    def ica_input(part):
        return (np.einsum("ij,ejt->iet", ref, first[:, :, ::part].astype(float), optimize=True) - mean[:, :, None]).reshape(60, -1)
    X = ica_input(step)
    U, A, n_iter, gradient = fit_ica(X)
    # The recordings are DC coupled, so the VEOG of an epoch rides on an offset of up to millivolts. Its mean is
    # removed, as it is from the EEG; STEP1 leaves it in, and the rule then finds no blinks (r_veog_raw).
    raw_r = np.abs(np.corrcoef(U @ X, veog[:, ::step].ravel())[-1, :-1]).max()
    veog = veog - veog.mean(1, keepdims=True)
    a, b, r, t = blink_components(U @ X, A, veog[:, ::step].ravel(), mon)
    clean = {"a": np.eye(60) - A[:, a] @ U[a], "b": np.eye(60) - A[:, b] @ U[b]}
    info = {"cues": int(ok.sum()), "bad_channels": [mon.labels[c] for c in bad], "rejected": int(rej.sum()),
            "ica_iter": n_iter, "ica_gradient": gradient, "samples": X.shape[1], "blink_a": a.tolist(), "blink_b": b.tolist(),
            "r_veog": float(r.max()), "r_veog_raw": float(raw_r)}
    def again(part, **how):
        """The matrices of `clean` from another fit, and how many of its components are not those of the first."""
        Y, v = ica_input(part), veog[:, ::part].ravel()
        U2, A2, _, _ = fit_ica(Y, **how)
        a2, b2, _, _ = blink_components(U2 @ Y, A2, v, mon)
        same = np.abs(np.corrcoef(U @ X, U2 @ X)[:len(U), len(U):]).max(1)
        return {"a": np.eye(60) - A2[:, a2] @ U2[a2], "b": np.eye(60) - A2[:, b2] @ U2[b2]}, int((same < .99).sum())
    info["refits"] = {"another starting point": again(step, start="channels")}
    if ica_check:
        info["refits"] |= {"samples in reverse order": again(step, reverse=True), "twice the samples": again(max(step // 2, 1))}
    if keys is not None:
        M = (mon.laplacian @ clean["b"])[[mon.index("FCz"), mon.index("F5")]].astype(np.float32)
        info["steps"] = steps(raw, np.einsum("ij,ejt->eit", M, D[:, :, ::2], optimize=True), rej, bad, clean, all_tr, keys, mon)
    return D[:, :, :2500:2], tr, clean, info


def _unit(z):
    return z / np.abs(z)


def measure(D, tr, clean, mon, keys, map_draws, maps=True):
    """Claims D to F under one reading of O1.

    keys: draws by cues, random numbers; the A trials with the smallest numbers are kept, as many as the B trials.
    Returns, per draw, FCz power and the ISPC of every channel with FCz for A and B, averaged over the windows;
    and, unless maps is False, the maps of the draws named in map_draws.
    """
    fcz, f5, f6 = (mon.index(c) for c in ("FCz", "F5", "F6"))
    M = mon.laplacian @ clean
    Y = np.einsum("ij,ejt->eit", M.astype(np.float32), D, optimize=True)
    K = _kernel("win")
    Z = np.einsum("ect,to->eco", Y, K, optimize=True)
    t = np.arange(300, 701, 4)
    wp, wi = (t >= 300) & (t <= 600), np.flatnonzero((t >= 400) & (t <= 700))
    pw = np.abs(Z[:, fcz]) ** 2
    pbase = pw[:, len(t):].mean()
    U = _unit(Z[:, :, wi])
    dphi = U[:, [fcz]] * U.conj()
    cpz = mon.index("CPz")
    post = U[:, [cpz]] * U[:, [mon.index("P5"), mon.index("P6")]].conj()
    dphi = np.concatenate([dphi, post], axis=1)  # 60 channels with FCz, then CPz-P5 and CPz-P6

    def select(good):
        """Weights (draws by epochs) of the A selection, and of the B trials."""
        isB = tr.B.values & good
        isA = ~tr.B.values & good
        nB = int(isB.sum())
        k = np.where(isA[None], keys[:, tr.cue.values], np.inf)
        W = np.zeros_like(k)
        nA = min(nB, int(isA.sum()))
        for d in range(len(k)):
            W[d, np.argsort(k[d])[:nA]] = 1 / max(nA, 1)
        return W, isB, nA, nB

    def window(W, isB):
        def both(w):
            w = w.astype(np.float32)
            p = 10 * np.log10((w @ pw[:, :len(t)])[:, wp] / pbase)
            s = np.abs(np.tensordot(w, dphi, 1)).mean(2)
            return p.mean(1), s
        wB = (isB / max(isB.sum(), 1))[None]
        return both(W), both(wB)

    out = {}
    W, isB, nA, nB = select(tr.cue_ok.values == 1)  # correct cue responses (Methods)
    out["n"] = (nA, nB)
    if nB == 0 or nA == 0:
        return out
    (pA, sA), (pB, sB) = window(W, isB)
    # the share of the mean power of a condition that its largest trial holds
    each = pw[:, :len(t)][:, wp].mean(1)
    out["largest_A"] = ((W * each).max(1) / (W @ each)).astype(np.float32)
    out["largest_B"] = float(each[isB].max() / each[isB].sum())
    out["power"], out["ispc"] = (pB - pA).astype(np.float32), (sB - sA).astype(np.float32)
    Wv, isBv, nAv, nBv = select(tr.cue_ok.values != 0)  # variant: unmarked responses stay in (STEP2)
    (pA, sA), (pB, sB) = window(Wv, isBv)
    out["n_unmarked"] = (nAv, nBv)
    out["power_unmarked"], out["ispc_unmarked"] = (pB - pA).astype(np.float32), (sB - sA).astype(np.float32)

    if not maps:
        return out
    Y3 = Y[:, [fcz, f5, f6]]
    for name, draws in (("map", map_draws), ("map20", map_draws[:1])):
        K = _kernel(name)
        nt = len(TMAP)
        w = np.vstack([W[draws], isB / isB.sum()]).astype(np.float32)
        P, S = np.zeros((len(w), 50, nt), np.float32), np.zeros((len(w), 2, 50, nt), np.float32)
        for f in range(50):
            z = np.einsum("ect,to->eco", Y3, K[f], optimize=True)
            p = np.abs(z[:, 0]) ** 2
            P[:, f] = 10 * np.log10(w @ p[:, :nt] / p[:, nt:].mean())
            u = _unit(z[:, :, :nt])
            S[:, :, f] = np.abs(np.tensordot(w, u[:, [0]] * u[:, 1:].conj(), 1))
        out[name] = {"power": P[-1] - P[:-1], "ispc": (S[-1] - S[:-1])}
    return out


def process(stem, tr, key, mon, keys, map_draws, compare=False, ica_check=False):
    """Everything for one recording. key is (participant number, session). compare: also run `steps`."""
    try:
        tr = tr.assign(cue=np.arange(len(tr)))
        D, tr, clean, info = preprocess(stem, tr, key, mon, keys if compare else None, ica_check)
        # Mean cue-locked response of every epoch kept, -1 to 2 s, to check the clock of the triggers
        info["erp"] = np.stack([D[:, mon.index(c), 250:1001].mean(0) for c in ("FCz", "POz", "Oz")]).astype(np.float32)
        res = {k: measure(D, tr, clean[k], mon, keys, map_draws) for k in ("a", "b")}
        info["refits"] = {name: {"other components": other, **{k: measure(D, tr, c[k], mon, keys, [], False) for k in c}}
                          for name, (c, other) in info["refits"].items()}
        return key, info, res
    except Exception as e:
        return key, {"error": repr(e)}, {}


# ----------------------------------------------------------------------------------------------- all recordings
OFFSETS = (0, 1000, 2000, 3000, 4000)  # the claim's seed and the protocol's four more


def draw_keys(claims, cue_counts):
    """The random selections of A cues. For each claim and seed one generator, which gives every recording, in the
    order of the list, one number per cue; `measure` keeps the A trials with the smallest numbers.
    Returns {(claim, offset): row} and one array (rows by cues) per recording."""
    rows = {(c, o): i for i, (c, o) in enumerate((c, o) for c in claims for o in OFFSETS)}
    keys = [np.empty((len(rows), n), np.float32) for n in cue_counts]
    for (c, o), i in rows.items():
        rng = np.random.default_rng(dpx.seed(c) + o)
        for k in keys:
            k[i] = rng.random(k.shape[1])
    return rows, keys


def run(recs, trials, keys, map_draws, compare=(), ica_check=(), workers=4):
    """process() on every recording, in parallel. {(participant, session): (info, measures)}
    compare, ica_check: the recordings, as (participant, session), for which these are run."""
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    dpx.files()
    mon = Montage()
    with ProcessPoolExecutor(workers, mp_context=get_context("spawn")) as ex:
        jobs = [ex.submit(process, r.stem, trials[r.stem], (r.id, r.session), mon, k, map_draws,
                          (r.id, r.session) in compare, (r.id, r.session) in ica_check)
                for r, k in zip(recs.itertuples(index=False), keys)]
        out = {}
        for j in jobs:
            key, info, m = j.result()
            out[key] = (info, m)
    return mon, out
