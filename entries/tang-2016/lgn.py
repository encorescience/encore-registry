"""Mouse LGN recordings of Tang et al. (2016), DRYAD:b2t22: loading, tuning fits and response measures.

Every function says where its method comes from: the claim's criterion (claims/tang-2016.yaml, which cites
the paper), a passage of the paper, an assumption, or a standard choice that cannot change a result.

Units: rates in spikes/s, times in s from the start of the trial (the grating starts at 1 s), spatial
frequency in c/deg, temporal frequency in Hz, contrast from 0 to 1, positions and radii in deg.
"""
import hashlib
import io
import logging
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.io
from pypdf import PdfReader
from scipy.optimize import least_squares, nnls

PATH = str(Path("/tmp") / "dryad" / "b2t22" / "2614" / "cells.mat")  # version 2614, staged from Dryad (docs/archives/dryad.md)
MD5 = "097ca093b6b4ec21489cb21e2212769b"  # the digest Dryad's file list gives
TEXTS = {"README_for_cells.pdf": "5a22d591e5447b49fbeab4a0b947f9f4", "samplePlots.m": "a069755d50a4d69c3afe5123e4904e28"}
SETS = {"sf": 7.0, "tf": 14.0, "c": 7.0, "d": 7.0}  # grating duration in s (Table 1)


# ---------------------------------------------------------------- loading

def load(path=PATH):
    """The struct array `cells`, one record per unit, after checking the file's digest."""
    with open(path, "rb") as f:
        digest = hashlib.md5(f.read()).hexdigest()
    assert digest == MD5, digest
    return scipy.io.loadmat(path)["cells"][0]


def text_of(name):
    """The text of one of the dataset's two other files, after checking its digest."""
    with open(PATH.replace("cells.mat", name), "rb") as f:
        raw = f.read()
    assert hashlib.md5(raw).hexdigest() == TEXTS[name], name
    if name.endswith(".pdf"):
        logging.getLogger("pypdf").setLevel(logging.ERROR)
        return "\n".join(p.extract_text() for p in PdfReader(io.BytesIO(raw)).pages)
    return raw.decode("utf-8", "replace")


def scalar(cells, name):
    """A stored per-unit number as an array (NaN where the field is empty)."""
    return np.array([float(c[name].flat[0]) if c[name].size else np.nan for c in cells])


def has(c, s):
    return c[s + "_spikes"].size > 0


def tuning(c, s):
    """Stored (parameter, mean rate, SEM) of one stimulus set, or None when the unit was not given it."""
    t = c[s + "_tuning"]
    return t if t.shape[0] > 1 else None


def counts(c, s):
    """Spike counts, parameter x (blank before, grating, blank after) x repeat."""
    return np.array([[[r.size for r in p] for p in q] for q in c[s + "_spikes"]])


def session_table(cells):
    names = [str(c["name"][0]) for c in cells]
    exp = [n.split(" - ")[1] for n in names]
    return pd.DataFrame({"name": names, "session": exp, "mouse": [e.split("_")[0] for e in exp]})


def blank_rate(c):
    """Rate in the 1 s blank screens before and after every grating (reading b of the spontaneous period)."""
    return float(np.mean(np.concatenate([counts(c, s)[:, [0, 2]].ravel() for s in SETS if has(c, s)])))


def polarity(c):
    """Sign of the receptive field centre in the stored spike-triggered average: (at the largest absolute
    deviation, at the stored centre). The background is the median of the map, a standard choice."""
    a = c["rf_sta_lat"] - np.median(c["rf_sta_lat"])
    x, y = c["rf_center"][0]
    i, j = np.abs(c["rf_xdeg"][0] - x).argmin(), np.abs(c["rf_ydeg"][0] - y).argmin()
    return np.sign(a.flat[np.abs(a).argmax()]), np.sign(a[i, j])


def fit_rf(c, step=3):
    """2D Gaussian (Eq. 1, read as the usual Gaussian) fitted to the stored average less its median, from
    its largest deviation, on every third pixel (1.6 deg; standard choices). Returns xc, yc, sx, sy, r2."""
    a = (c["rf_sta_lat"] - np.median(c["rf_sta_lat"]))[::step, ::step]
    x, y = c["rf_xdeg"][0][::step], c["rf_ydeg"][0][::step]
    X, Y = np.meshgrid(x, y, indexing="ij")
    k = np.unravel_index(np.abs(a).argmax(), a.shape)
    scale = abs(a[k])

    def model(p):
        return p[0] * np.exp(-(X - p[1]) ** 2 / (2 * p[3] ** 2) - (Y - p[2]) ** 2 / (2 * p[4] ** 2))

    best = min((least_squares(lambda p: (model(p) - a / scale).ravel(),
                              [np.sign(a[k]), x[k[0]], y[k[1]], s, s],
                              bounds=([-5, x[0] - 20, y[0] - 20, 0.5, 0.5], [5, x[-1] + 20, y[-1] + 20, 60, 60]))
                for s in (3, 7, 12)), key=lambda r: r.cost)
    return (*best.x[1:5], 1 - 2 * best.cost / ((a / scale - (a / scale).mean()) ** 2).sum())


# ---------------------------------------------------------------- tuning fits

def r2(y, pred):
    """Share of the variance of the mean tuning curve explained by the fit."""
    return 1 - ((y - pred) ** 2).sum() / ((y - y.mean()) ** 2).sum()


def nsse(y, pred):
    """Summed squared error of the rates divided by their peak: the `lmserror` of the stored fits."""
    return ((y - pred) ** 2).sum() / y.max() ** 2


def dog(v, p):
    """Eq. 2. p = b, kc, ks, rc, rs."""
    b, kc, ks, rc, rs = p
    return b + (kc - b) * (np.exp(-(np.pi * rc * v) ** 2) - ks * np.exp(-(np.pi * rs * v) ** 2))


def two_half(w, p):
    """Eqs. 3 and 4 with one s, as printed. p = b1, b2, a, p, s."""
    b1, b2, a, pk, s = p
    b = np.where(w < pk, b1, b2)
    return b + (a - b) * np.exp(-((pk - w) / s) ** 2)


def hyper(c, p):
    """Eq. 5. p = b, Rmax, n, h."""
    b, rm, n, h = p
    c = np.asarray(c, float)
    return b + (rm - b) / (1 + (h / np.maximum(c, 1e-12)) ** n)


# Each function is linear in its rates once two shape parameters are fixed, so the fit solves the linear part
# exactly and searches the two shapes: a grid over their range, then a bounded least-squares refinement from
# the best grid points, keeping the best (several starts, the claims file's standard choice). Rates are divided by
# the peak first, which changes no variance explained.

def _search(x, y, design, solve, g1, g2, keep=6):
    """Best (shape 1, shape 2, linear coefficients). Shapes are searched on a log scale inside the grid."""
    def resid(q):
        return solve(design(x, *np.exp(q)), y)[1]

    grid = [(float((resid(np.log([u, v])) ** 2).sum()), u, v) for u in g1 for v in g2]
    grid.sort()
    lo, hi = np.log([g1[0], g2[0]]) - 1e-9, np.log([g1[-1], g2[-1]]) + 1e-9
    best = grid[0]
    for _, u, v in grid[:keep]:
        r = least_squares(resid, np.clip(np.log([u, v]), lo, hi), bounds=(lo, hi), max_nfev=60)
        if 2 * r.cost < best[0]:
            best = (2 * r.cost, *np.exp(r.x))
    return best[1], best[2], solve(design(x, best[1], best[2]), y)[0]


def _lsq(D, y):
    k = np.linalg.lstsq(D, y, rcond=1e-10)[0]
    return k, D @ k - y


def _dog_design(v, rc, rs):  # columns for kc, A = kc - b and A ks
    return np.c_[np.ones(len(v)), np.exp(-(np.pi * rc * v) ** 2) - 1, -np.exp(-(np.pi * rs * v) ** 2)]


def _dog_nonneg(D, y):
    """kc >= 0 and ks >= 0, with A = kc - b of either sign (A and A ks then share their sign)."""
    best = None
    for sign in (1, -1):
        S = D * [1, sign, sign]
        k, res = nnls(S, y)
        if best is None or res < best[0]:
            best = (res, k * [1, sign, sign], S @ k - y)
    return best[1], best[2]


def _two_half_design(w, p, s):
    g, low = np.exp(-((p - w) / s) ** 2), w < p
    return np.c_[(1 - g) * low, (1 - g) * ~low, g]


def _hyper_design(c, n, h):
    g = 1 / (1 + (h / c) ** n)
    return np.c_[1 - g, g]


def _hyper_positive(D, y):
    k, r = _lsq(D, y)
    if k[1] < 0:  # Rmax at its bound of zero
        b = (D[:, 0] @ y) / (D[:, 0] @ D[:, 0])
        k = np.array([b, 0.0])
        r = D @ k - y
    return k, r


def fit_sf(t, nonneg=True):
    """Eq. 2 by least squares. nonneg holds kc, ks, rc and rs at or above zero; without it kc and ks are free
    (rc and rs enter squared, so their sign has no meaning). Radii are searched from 0.05 to 100 deg."""
    pk = t[:, 1].max()
    R = np.geomspace(0.05, 100, 26)
    rc, rs, (kc, A, B) = _search(t[:, 0], t[:, 1] / pk, _dog_design, _dog_nonneg if nonneg else _lsq, R, R)
    if A == 0:  # the limit of a vanishing kc - b with a finite surround: keep the product (kc - b) ks
        A = np.copysign(1e-9, B)
    return np.array([(kc - A) * pk, kc * pk, B / A, rc, rs])


def fit_tf(t, inside=True):
    """Eqs. 3 and 4 by least squares, with the peak p held inside 0.3 to 9.6 Hz or free from 0.05 to 30 Hz."""
    pk = t[:, 1].max()
    P = np.geomspace(0.3, 9.6, 36) if inside else np.geomspace(0.05, 30, 50)
    p, s, (b1, b2, a) = _search(t[:, 0], t[:, 1] / pk, _two_half_design, _lsq, P, np.geomspace(0.1, 30, 20))
    return np.array([b1 * pk, b2 * pk, a * pk, p, s])


def fit_c(t, positive=True):
    """Eq. 5 by least squares, n from 0.1 to 50 and h from 0.01 to 50 (the stored fits end at 50). positive
    holds Rmax at or above zero. n is always positive: changing its sign and swapping b and Rmax gives the
    same curve, so a negative n adds nothing. h must be positive for a real power."""
    pk = t[:, 1].max()
    n, h, (b, rm) = _search(t[:, 0], t[:, 1] / pk, _hyper_design, _hyper_positive if positive else _lsq,
                            np.geomspace(0.1, 50, 22), np.geomspace(0.01, 50, 28))
    return np.array([b * pk, rm * pk, n, h])


def _fit_job(job):
    kind, t, flag = job
    return None if t is None else {"sf": fit_sf, "tf": fit_tf, "c": fit_c}[kind](t, flag)


def fit_all(cells, workers=4):
    """The three fits, constrained ("sf", True) and not ("sf", False), for every unit, in parallel."""
    keys = [(s, f) for s in ("sf", "tf", "c") for f in (True, False)]
    jobs = [(s, tuning(c, s), f) for s, f in keys for c in cells]
    with ProcessPoolExecutor(workers) as ex:
        out = list(ex.map(_fit_job, jobs, chunksize=12))
    return {k: out[i * len(cells):(i + 1) * len(cells)] for i, k in enumerate(keys)}


# ---------------------------------------------------------------- measures on the fitted curves

SFGRID = np.arange(0, 0.9605, 0.001)  # the grid of the stored spatial frequency fits
TFGRID = np.arange(0.3, 9.6005, 0.005)  # the band presented (Table 1)


def crossings(x, y, level):
    """First x at which y falls to its level after, and before, its peak (NaN when it does not)."""
    i = int(y.argmax())
    out = []
    for idx in (np.arange(i, len(y)), np.arange(i, -1, -1)):
        lev = level(idx) if callable(level) else level
        below = np.where(y[idx] <= lev)[0]
        if not len(below) or below[0] == 0:
            out.append(np.nan)
            continue
        a, b = idx[below[0] - 1], idx[below[0]]
        out.append(x[a] + (lev - y[a]) / (y[b] - y[a]) * (x[b] - x[a]))
    return out


def sf_measures(p):
    """Preferred frequency (peak of the fitted function) and the frequency at 1% of the peak amplitude, for
    the amplitude as (a) the fitted rate and (b) the rate above b."""
    y = dog(SFGRID, p)
    pk = y.max()
    return dict(pref=SFGRID[y.argmax()], cut_a=crossings(SFGRID, y, 0.01 * pk)[0],
                cut_b=crossings(SFGRID, y, p[0] + 0.01 * (pk - p[0]))[0])


def tf_measures(p):
    """Peak in the band, and low50 and high50 for the amplitude as (a) the fitted rate and (b) the rate above
    the baseline of that side."""
    y = two_half(TFGRID, p)
    pk = y.max()
    ha, la = crossings(TFGRID, y, 0.5 * pk)
    hb = crossings(TFGRID, y, p[1] + 0.5 * (pk - p[1]))[0]
    lb = crossings(TFGRID, y, p[0] + 0.5 * (pk - p[0]))[1]
    peak = TFGRID[y.argmax()]
    return dict(pref=peak, p=p[3], low_a=la, high_a=ha, low_b=lb, high_b=hb,
                edge="low" if peak <= 0.3 + 1e-9 else "high" if peak >= 9.6 - 1e-9 else "band")


def c_measures(p):
    """Contrast at 50% of the response at full contrast (1.0) and tangent slope at 20% of it, per unit
    contrast, for the amplitude as (a) the fitted rate and (b) the rate above b."""
    b, rm, n, h = p
    full = float(hyper(1.0, p))
    out = {}
    for tag, base in (("a", 0.0), ("b", b)):
        for f, key in ((0.5, "c50_"), (0.2, "c20_")):
            target = base + f * (full - base)
            q = (target - b) / (rm - b) if rm != b else np.nan  # c^n / (c^n + h^n)
            out[key + tag] = h * (q / (1 - q)) ** (1 / n) if 0 < q < 1 and n > 0 else np.nan
        c = out["c20_" + tag]
        u = (h / c) ** n if np.isfinite(c) else np.nan
        out["gain_" + tag] = (rm - b) * n * u / (c * (1 + u) ** 2) if np.isfinite(c) else np.nan
    return out


# ---------------------------------------------------------------- spikes

def f1_f0(c, i, spont, rate=1.0):
    """(F1 amplitude, F0) of the average response to condition i of the spatial frequency set: the discrete
    Fourier coefficient at the drift frequency of the spike times themselves (no bin), twice its modulus,
    and the mean rate less the spontaneous rate (Methods, Data analysis; Results, Linearity)."""
    s = c["sf_spikes"][i, 1]
    t = np.concatenate([a.ravel() for a in s]).astype(float) - 1.0
    norm = len(s) * SETS["sf"]
    return 2 * abs(np.exp(-2j * np.pi * rate * t).sum()) / norm, len(t) / norm - spont


def selectivity(rates, spont, clip):
    """DSI and OSI (absolute values of Eq. 6) after subtracting the spontaneous rate; clip sets negative
    responses to zero."""
    r = rates - spont
    if clip:
        r = np.maximum(r, 0)
    if r.sum() == 0:
        return np.nan, np.nan
    th = np.deg2rad(np.arange(0, 360, 45))
    return abs((r * np.exp(1j * th)).sum() / r.sum()), abs((r * np.exp(2j * th)).sum() / r.sum())


def flicker(c):
    """Spike times of the two flicker phases pooled over presentations, their number and duration, or None.
    The phase lasts 0.6 s in some sessions and 1.0 s in others, read from the spike times."""
    if not c["f_spikes"].size:
        return None
    out = {}
    for k in ("spk_on", "spk_off"):
        s = c["f_spikes"][k][0, 0]
        out[k] = (np.concatenate([a.ravel() for a in s.ravel()]).astype(float), s.size)
    out["dur"] = 0.6 if max(out["spk_on"][0].max(), out["spk_off"][0].max()) < 0.7 else 1.0
    return out


def onset_time(times, dur):
    """Start of the response: the 50 ms bin with the largest rise after stimulus onset, the bin before being the
    last of the phase (the phases alternate); an assumption, the one the claims file names."""
    h = np.histogram(times, np.arange(0, dur + 1e-9, 0.05))[0].astype(float)
    return 0.05 * int(np.diff(np.r_[h[-1], h])[:-1].argmax())


def transient_index(times, dur, onset, onset_from=None):
    """Rate in the first 50 ms of the response over the rate in the rest of it (Methods, Data analysis).
    onset "stimulus": from 0. onset "response": from onset_time of the same spikes, or of the spikes given as
    onset_from. The largest rise tends to land on a bin that is high by chance, which raises the index of the
    same spikes; an onset taken from other presentations does not have that bias."""
    start = 0.0
    if onset == "response":
        start = onset_time(times if onset_from is None else onset_from, dur)
    first = ((times >= start) & (times < start + 0.05)).sum() / 0.05
    rest = (times >= start + 0.05).sum() / (dur - start - 0.05)
    return first / rest if rest > 0 else np.inf


def flicker_halves(c, phase):
    """Spike times of one flicker phase ("spk_on" or "spk_off") in the odd and in the even presentations."""
    s = c["f_spikes"][phase][0, 0].ravel()
    return [np.concatenate([a.ravel() for a in s[h::2]]).astype(float) for h in (0, 1)]


# ---------------------------------------------------------------- units that share spikes

def spike_train(c):
    """All spikes of the four grating sets on one artificial clock (sets, conditions and repeats in file
    order), so that units of one session can be compared, and its length in s."""
    out, off = [], 0.0
    for s, d in SETS.items():
        if has(c, s):
            for q in c[s + "_spikes"]:
                for r in range(q.shape[1]):
                    out += [q[j, r].ravel().astype(float) + off for j in range(3)]
                    off += d + 3
    return np.sort(np.concatenate(out)), off


def shared(a, b, tol=5e-4):
    """Number of spikes of train a that have a spike of train b within tol seconds."""
    i = np.searchsorted(b, a)
    return int((np.minimum(np.abs(a - b[np.clip(i, 0, len(b) - 1)]), np.abs(a - b[np.clip(i - 1, 0, len(b) - 1)])) <= tol).sum())
