"""Two-photon measures for EBRAINS 6B00-3N8 (v1): cue responses, activity at rest and reactivations.

Definitions follow the claims file's shared methods [V] and [R], which cite Methods of Lensjo et al.
(2025). Details the text leaves open and the authors' notebooks in the dataset (`scripts/`) settle are
marked "authors' notebook". Assumptions of this entry:

- Units of the deconvolved traces: the Methods deconvolve dF/F0, while the deposited traces are those of
  the fluorescence before division by F0. Each cell's trace is therefore divided by its median Fc over
  the session. This brings the correlations between trials of KKL421 on 8 March 2023 near those printed
  in `fr_correlation_reactivations.ipynb` (`checks.ipynb`). The forest does not depend on a cell's scale;
  the synchrony limit and the correlations do. The deposited units are kept as a variant.
- `PITCH`: the running signal is a train of encoder pulses and no file gives the distance per pulse.
  With 0.25 cm and a Gaussian of 8 frames every pulse counts as running. With 5 s removed around running
  these give the three resting fractions printed in `fr_general_stuff.ipynb`, cell 111 (KKL365, 25 January
  2022: 0.044, 0.766 and 0.639), and leave at rest the 22 reactivations printed for KKL421 in
  `fr_reactivation_analysis.ipynb`. The Methods
  remove 10 s, which is the main reading; 5 s is a variant.
- `TAU`: 11 sessions hold only zeros as deconvolved traces. They are deconvolved again from the
  deposited F and neuropil with the OASIS method of Suite2p (Methods, Image analysis, name Suite2p).
  Its decay time is not given; 0.7 s returns the deposited traces of KKL366 and KKL404 exactly. Those of
  KKL442 fit 0.4 s better (`TAUS`, printed in imaging.ipynb).
- Forest settings: 100 trees (30 for the other seeds), depth 14, square root of the number of cells per
  split, among the best settings the authors' notebook prints. The exhaustive grid search per session is not repeated.
"""

from __future__ import annotations

import copy

import numba
import numpy as np
import pandas as pd
from concurrent.futures import ThreadPoolExecutor
from scipy import stats
from scipy.ndimage import (affine_transform, gaussian_filter, gaussian_filter1d, map_coordinates,
                           maximum_filter1d, minimum_filter1d)
from sklearn.discriminant_analysis import QuadraticDiscriminantAnalysis
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

FS = 30.9                       # Hz, Methods and the files
SEC = 31                        # frames in one second
CUES = ("Plus", "Minus", "Neutral")
OTHER = 3
CUE_S, WINDOW_S = 3, 2          # seconds of cue and of response window (Methods, Behavioral training)
FILTER = 11                     # frames of the rolling maximum: about 340 ms (authors' notebook: 11)
PITCH, SPEED_SIGMA = 0.25, 8    # cm per encoder pulse, frames (assumption, see above)
SPEED, MARGIN = 0.1, 309        # cm/s and frames (10 s) removed around running (Methods, Reactivations)
# Variants of the resting frames: factor on the pitch, frames removed on each side of running.
RESTS = {"rest": (1, MARGIN), "pitch x0.5": (0.5, MARGIN), "pitch x2": (2, MARGIN), "5 s around running": (1, 155)}
MIN_REST = 0.02                 # sessions with less rest than this have no rates (authors' notebook)
TAU = 0.7                       # s (assumption, see above)
TAUS = (TAU, 0.4)               # decay times compared with the deposited traces
TREES, FEWER, DEPTH = 100, 30, 14


# ---- loading ---------------------------------------------------------------------------------------

@numba.njit(parallel=True, cache=False)
def _oasis(F, g):
    """Suite2p's non-negative deconvolution (OASIS without a sparsity penalty), cells x frames."""
    N, T = F.shape
    S = np.zeros((N, T), np.float32)
    for n in numba.prange(N):
        v, w = np.zeros(T, np.float32), np.zeros(T, np.float32)
        t, l = np.zeros(T, np.int64), np.zeros(T, np.float32)
        ip = 0
        for it in range(T):
            v[ip], w[ip], t[ip], l[ip] = F[n, it], 1, it, 1
            while ip > 0 and v[ip - 1] * np.exp(g * l[ip - 1]) > v[ip]:
                f1, f2 = np.exp(g * l[ip - 1]), np.exp(2 * g * l[ip - 1])
                wn = w[ip - 1] + w[ip] * f2
                v[ip - 1] = (v[ip - 1] * w[ip - 1] + v[ip] * w[ip] * f1) / wn
                w[ip - 1] = wn
                l[ip - 1] += l[ip]
                ip -= 1
            ip += 1
        for i in range(1, ip):
            S[n, t[i]] = v[i] - v[i - 1] * np.exp(g * l[i - 1])
    return S


def deconvolve(X, tau=TAU):
    """X: frames x cells of F - 0.7 Fneu over a session's runs in order. Suite2p's `maximin` baseline."""
    Y = X.T.astype(np.float32)
    w = int(60 * FS)
    b = maximum_filter1d(minimum_filter1d(gaussian_filter(Y, [0, 10]), w, axis=1), w, axis=1)
    return _oasis(Y - b, -1 / (tau * FS)).T


def frame_clock(fn, t):
    """Times of the imaging frames' samples and the frame shown at each (0-based). The last samples of
    a run carry no frame number and are left out."""
    ok = np.isfinite(fn)
    return fn, t[ok], fn[ok].astype(int) - 1


def running(x, fn, n) -> np.ndarray:
    """Running speed per frame in cm/s from the encoder pulses."""
    x = x > 2.5
    on = np.flatnonzero(~x[:-1] & x[1:]) + 1
    on = on[np.isfinite(fn[on])]
    pulses = np.bincount(np.clip(fn[on].astype(int) - 1, 0, n - 1), minlength=n).astype(float)
    return gaussian_filter1d(pulses, SPEED_SIGMA) * FS * PITCH


def rest_mask(speed, margin=MARGIN):
    """Frames left after removing running and the 10 s before and after it."""
    return maximum_filter1d((speed > SPEED).astype(np.uint8), 2 * margin + 1) == 0


def _dff(Fc):
    """dF/F0 with the running median of Fc over 600 s as F0, taken from one sample per second."""
    s = pd.DataFrame(Fc[SEC // 2::SEC])
    F0 = s.rolling(599, center=True, min_periods=1).median().to_numpy(np.float32).copy()
    F0[F0 == 0] = np.nan                  # cells without signal
    return Fc / F0[np.minimum(np.arange(len(Fc)) // SEC, len(F0) - 1)] - 1


def load_run(reader, f, keep_raw) -> dict:
    n = f["arrays"]["CellFluorescence"]["shape"][0]
    keys = ["CellFluorescence", "NeuropilFluorescence", "DeconvolvedFluorescence", "Frame_Number", "Frame_Number/t", "Running"]
    keys += ["Licking", "Licking/t"] if f["run"] in (1, 2, 3) else []
    with ThreadPoolExecutor(len(keys)) as ex:
        a = dict(zip(keys, ex.map(lambda k: reader.array(f, k), keys)))
    F, N, S = (a.pop(k) for k in keys[:3])
    fn, t, frame = frame_clock(a["Frame_Number"], a["Frame_Number/t"])
    speed = running(a["Running"], fn, n)
    fov = F.mean(1)
    flat = int((np.ptp(F, axis=0) == 0).sum())
    F -= 0.7 * N
    X = F
    out = {"run": f["run"], "frames": n, "S": S, "speed": speed, "rest": {k: rest_mask(speed * a, m) for k, (a, m) in RESTS.items()},
           "X": X if keep_raw else None, "S_max": float(S.max()), "flat cells": flat,
           "fov": (fov / fov.mean())[: n // SEC * SEC].reshape(-1, SEC).max(1), "clock_s": float(t[-1] - t[0])}
    Fc = X + 0.7 * np.median(N[::SEC], axis=0)
    out["Fc each s"] = Fc[SEC // 2::SEC].copy()
    D = _dff(Fc)
    if f["run"] in (1, 2, 3):
        start, kind = f["trials"]["start"], f["trials"]["type"]
        first = frame[np.minimum(np.searchsorted(t, start), len(frame) - 1)]
        ok = (first >= SEC) & (first + 5 * SEC <= n) & (start <= t[-1])
        lt, hi = a["Licking/t"], a["Licking"] > 2.5
        up = np.append(lt[1:][hi[1:] & ~hi[:-1]], np.inf)
        wait = up[np.searchsorted(up, start)] - start
        # A lick in the 2-s response window after the cue (Methods, Behavioral training).
        out["licked"] = np.searchsorted(up, start[ok] + CUE_S + WINDOW_S) > np.searchsorted(up, start[ok] + CUE_S)
        base = np.array([np.median(Fc[a - SEC:a], axis=0) for a in first[ok]])
        base[base == 0] = np.nan          # a cell without signal in this run
        rel = lambda x: (x - base) / np.abs(base)
        out["bins"] = rel(np.array([np.median(Fc[a:a + SEC], axis=0) for a in first[ok]])), \
            rel(np.array([np.median(Fc[a + SEC:a + 2 * SEC], axis=0) for a in first[ok]]))
        k = (np.minimum(wait[ok], SEC / FS) * FS).round().astype(int)
        # A trial with a lick in the first third of a second leaves too few frames for a median: left out.
        out["prelick"] = np.array([rel_one(Fc[a:a + j], b) if j >= 10 else np.full(Fc.shape[1], np.nan)
                                   for a, j, b in zip(first[ok], k, base)], dtype=np.float32)
        Z = (D - D.mean(0)) / D.std(0)
        out["z cue"] = np.array([Z[a:a + CUE_S * SEC].mean(0) for a in first[ok]])
        # Clock check: the field's mean fluorescence, 1 s after less 1 s before cue onset, in SD, and the same
        # around times 5 s before each onset.
        rise = lambda a: float(np.mean([fov[i:i + SEC].mean() - fov[i - SEC:i].mean() for i in a if i >= SEC]) / fov.std())
        out["onset rise"] = (rise(first[ok]), rise(first[ok] - 5 * SEC))
        out.update(first=first[ok], kind=kind[ok], dropped=int((~ok).sum()))
    out["dff rest"] = {k: D[r].mean(0) if r.sum() else np.full(D.shape[1], np.nan) for k, r in out["rest"].items()}
    return out


def rel_one(x, base):
    return (np.median(x, axis=0) - base) / np.abs(base)


def load_session(reader, files, keep_raw=False) -> dict:
    files = sorted(files, key=lambda f: f["run"])
    zero = sum(c[2] for f in files for c in f["arrays"]["DeconvolvedFluorescence"]["chunks"]) \
        < 0.05 * sum(c[2] for f in files for c in f["arrays"]["CellFluorescence"]["chunks"])
    f = files[0]
    with ThreadPoolExecutor(3 if f["arrays"]["CellFluorescence"]["shape"][1] < 900 else 2) as ex:
        runs = dict(zip([f["run"] for f in files], ex.map(lambda g: load_run(reader, g, keep_raw or zero), files)))
    s = {"mouse": f["subject"], "day": f["day"], "injection": f["injection"], "runs": runs,
         "cells": f["arrays"]["CellFluorescence"]["shape"][1], "indicator": f["indicator"], "text": f["subject_description"],
         "regenerated": all(r["S_max"] == 0 for r in runs.values()), "some zero": any(r["S_max"] == 0 for r in runs.values())}
    if s["regenerated"] or keep_raw:
        X = np.concatenate([r["X"] for r in runs.values()])
        if s["regenerated"]:
            for r, d in zip(runs.values(), np.split(deconvolve(X), np.cumsum([r["frames"] for r in runs.values()])[:-1])):
                r["S"] = d
        else:
            S = np.concatenate([r["S"] for r in runs.values()])
            b = S - S.mean(0)
            s["deconvolution check"] = {}
            for tau in TAUS:
                a = deconvolve(X, tau)
                a -= a.mean(0)
                s["deconvolution check"][tau] = np.sort((a * b).sum(0) / np.sqrt((a ** 2).sum(0) * (b ** 2).sum(0)))
    for r in runs.values():
        r["X"] = None
        r["filtered"] = maximum_filter1d(r.pop("S"), FILTER, axis=0)
    F0 = np.median(np.concatenate([r.pop("Fc each s") for r in runs.values()]), axis=0)
    s["per F0"] = np.where(F0 > 0, 1 / np.where(F0 > 0, F0, 1), 0).astype(np.float32)
    s["F0"] = F0
    s["image"] = reader.array(f, "mean_image")
    pm, end = reader.array(f, "pixel_mask"), reader.array(f, "pixel_mask_index")
    s["masks"] = np.split(np.stack([pm["y"], pm["x"]], 1).astype(int), end[:-1])
    return s


# ---- cue responses [V] ------------------------------------------------------------------------------

def _signed_rank(x):
    """One-sided Wilcoxon signed-rank p per cell, normal approximation. Trials left out are NaN in every
    cell; a cell without signal in some run has NaN there and cannot be responsive."""
    x = x[~np.isnan(x).all(1)]
    p = np.ones(x.shape[1])
    ok = ~np.isnan(x).any(0)
    if len(x) >= 10:
        p[ok] = stats.wilcoxon(x[:, ok], axis=0, alternative="greater", method="asymptotic").pvalue
    return p


def responses(s, alpha=0.01) -> dict:
    """Preferred cue per cell (-1 none) with every reading: `change` the largest median change, `pvalue`
    the smallest p, `prelick` the first second or until the first lick (largest change)."""
    runs = [r for r in s["runs"].values() if r["run"] in (1, 2, 3)]
    kind = np.concatenate([r["kind"] for r in runs])
    b = [np.concatenate([r["bins"][i] for r in runs]) for i in (0, 1)]
    pre = np.concatenate([r["prelick"] for r in runs])
    P = np.array([[_signed_rank(x[kind == c]) for x in b] for c in CUES])                  # cue, bin, cell
    M = np.array([[np.nan_to_num(np.median(x[kind == c], axis=0)) for x in b] for c in CUES])
    n = s["cells"]
    sig = P < alpha / (n * 6)
    out = {"p": P, "median change": M}
    any_ = sig.any((0, 1))
    out["change"] = np.where(any_, np.where(sig, M, -np.inf).max(1).argmax(0), -1)
    out["pvalue"] = np.where(any_, P.min(1).argmin(0), -1)
    Pp = np.array([_signed_rank(pre[kind == c]) for c in CUES])
    Mp = np.array([np.nanmedian(pre[kind == c], axis=0) for c in CUES])
    sp = Pp < alpha / (n * 3)
    out["prelick"] = np.where(sp.any(0), np.where(sp, Mp, -np.inf).argmax(0), -1)
    out["prelick trials"] = [int((~np.isnan(pre[kind == c]).all(1)).sum()) for c in CUES]
    z = np.concatenate([r["z cue"] for r in runs])
    zm = np.array([np.nanmean(z[kind == c], axis=0) for c in CUES])
    top = np.argsort(-np.nan_to_num(zm.max(0)))[:150]
    out["z plus top 150"] = float(zm[0, top].mean())
    out["z other top 150"] = float(zm[1:, top].mean())
    out["trials"] = [int((kind == c).sum()) for c in CUES]
    return out


# ---- classifier and reactivations [R] ----------------------------------------------------------------

def samples(s, window=0):
    """Every second frame of run 0 (other) and of the cue, with `window` more seconds (reading b)."""
    X, y = [s["runs"][0]["filtered"][::2]], [np.full(len(s["runs"][0]["filtered"][::2]), OTHER)]
    for r in s["runs"].values():
        if r["run"] in (1, 2, 3):
            idx = (r["first"][:, None] + np.arange(0, (CUE_S + window) * SEC, 2)).ravel()
            X.append(r["filtered"][idx])
            y.append(np.repeat([CUES.index(k) for k in r["kind"]], len(idx) // len(r["kind"])))
    return np.concatenate(X), np.concatenate(y)


def score(true, pred) -> dict:
    base = true == OTHER
    fp = (base & (pred != OTHER)).sum()
    return {"accuracy": float((true == pred).mean()), "cue accuracy": float((true == pred)[~base].mean()),
            "fp baseline": float(fp / base.sum()), "fp all": float(fp / len(true))}


def forest(seed, trees=TREES, depth=DEPTH):
    return RandomForestClassifier(trees, max_depth=depth, max_features="sqrt", random_state=seed % 2**32, n_jobs=4)


def first_trees(m, n=FEWER):
    """The forest of the first n trees of a fitted one: the size of the forests of the other seeds."""
    few = copy.copy(m)
    few.estimators_, few.n_estimators = m.estimators_[:n], n
    return few


def fit(s, seed, shuffle_seed, window=0, trees=TREES, others=False) -> tuple:
    """Random split, forest and test scores; for the 3-s cue also the shuffled test set, cells of high
    importance and the linear and quadratic classifiers (settings from the grids of the authors' notebook);
    with `others`, one-against-rest forests for importance per cue and the scores of the first 30 trees."""
    X, y = samples(s, window)
    tr, te = train_test_split(np.arange(len(y)), test_size=0.3, random_state=seed % 2**32, stratify=y)
    m = forest(seed, trees).fit(X[tr], y[tr])
    out = {"forest": score(y[te], m.predict(X[te])), "train": len(tr), "test": len(te)}
    if window == 0:
        rng = np.random.default_rng(shuffle_seed)
        mixed = X[te][rng.permutation(len(te))][:, rng.permutation(X.shape[1])]
        out["shuffled"] = score(y[te], m.predict(mixed))
        if others:
            few = first_trees(m)
            out["first trees"] = {"forest": score(y[te], few.predict(X[te])), "shuffled": score(y[te], few.predict(mixed))}
        imp = m.feature_importances_
        out["high importance"] = imp > imp.mean() + 2 * imp.std()
        sc = StandardScaler().fit(X[tr])
        A, B = sc.transform(X[tr]), sc.transform(X[te])
        out["logistic"] = score(y[te], LogisticRegression(alpha=100, max_iter=300).fit(A, y[tr]).predict(B))
        out["QDA"] = score(y[te], QuadraticDiscriminantAnalysis(reg_param=0.1).fit(A, y[tr]).predict(B))
    if others:
        out["one against rest"] = []
        for c in range(3):
            i = forest(seed + 1 + c, 10).fit(X[tr], y[tr] == c).feature_importances_
            out["one against rest"].append(int((i > i.mean() + 2 * i.std()).sum()))
    return m, out


def _series(keep, gap):
    d = np.flatnonzero(np.diff(np.r_[0, keep.astype(np.int8), 0]))
    a, b = d[::2], d[1::2]
    if gap and len(a):
        new = np.r_[True, a[1:] - b[:-1] > gap]
        a, b = a[new], b[np.r_[new[1:], True]]
    return a, b


def corr(V, t):
    """Pearson correlation of each row of V with t."""
    V, t = V - V.mean(1, keepdims=True), t - t.mean()
    with np.errstate(invalid="ignore", divide="ignore"):
        return (V @ t) / np.sqrt((V ** 2).sum(1) * (t ** 2).sum())


def reactivations(s, pref, pred, rest_name="rest", stored=False) -> dict:
    """Events of each cue in the rest runs under every reading of the span of the 3 SD (run, rest) and of
    what makes one event (series, joined within 340 ms), and, with one event per series, participation and
    correlations. `counts` holds the events per span, reading, run and cue. `pred`: the predicted class of
    each frame, per run. `stored`: keep the units of the deposited traces, without division by F0."""
    rest_runs = [r for r in s["runs"].values() if r["run"] in (9, 10)]
    groups = [pref == c for c in range(3) if (pref == c).any()]
    resp = pref >= 0
    w = np.ones(len(pref), np.float32) if stored else s["per F0"]
    out = {"rest_s": {r["run"]: r["rest"][rest_name].sum() / FS for r in rest_runs}, "total_s": {r["run"]: r["frames"] / FS for r in rest_runs}, "counts": {}}
    vec = {}
    for span in ("run", "rest"):
        ev = {c: [] for c in range(4)}
        for r in rest_runs:
            A, rest = r["filtered"], r["rest"][rest_name]
            sync = np.zeros(len(A), bool)
            mean, sd = r.setdefault("mean and SD", (A.mean(0), A.std(0)) if "mean and SD" not in r else None)
            means = r.setdefault(("group means", stored), [A[:, g] @ w[g] / g.sum() for g in groups] if ("group means", stored) not in r else None)
            for m in means:
                ref = m if span == "run" else m[rest]
                if len(ref):
                    sync |= m > ref.mean() + 3 * ref.std()
            keep = sync & rest
            limit = mean + 2 * sd
            for c in range(4):
                k = keep & (pred[r["run"]] == c)
                for name, gap in (("series", 0), ("joined", FILTER)):
                    a, b = _series(k, gap)
                    out["counts"][span, name, r["run"], c] = len(a)
                    if name == "series":
                        ev[c] += [(A[i:j].mean(0) * w, A[i] * w, A[i:j].mean(0) > limit, A[i:j].max(0) > limit,
                                   (A[max(i - 1, 0):i + 1] > 2 * sd).any(0)) for i, j in zip(a, b)]
        vec[span] = ev
    tr = [r for r in s["runs"].values() if r["run"] in (1, 2, 3)]
    P = np.array([r["filtered"][i:i + SEC].mean(0) for r in tr for i, k in zip(r["first"], r["kind"]) if k == "Plus"]) * w
    out["participation"], out["fidelity"], out["similarity"], out["general"] = {}, {}, {}, {}
    for span, ev in vec.items():
        for j, how in ((2, "mean"), (3, "max"), (4, "authors")):      # the last as in cell 62 of fr_reactivation_analysis.ipynb
            p = [np.mean([e[j] for e in ev[c]], axis=0) if ev[c] else np.full(len(pref), np.nan) for c in range(3)]
            out["participation"][span, how] = {"all": [x.mean() for x in p], "responsive": [x[resp].mean() if resp.any() else np.nan for x in p],
                                               "other": [x[~resp].mean() for x in p]}
            plus = pref == 0
            if plus.any() and ev[0] and (ev[1] or ev[2]):
                o = np.nanmean([x for x in p[1:] if not np.isnan(x).all()], axis=0)[plus]
                q = p[0][plus]
                out["fidelity"][span, how] = ((q.mean() - o.mean()) / o.mean() if o.mean() > 0 else np.nan,
                                              float(np.mean((q[o > 0] - o[o > 0]) / o[o > 0])) if (o > 0).any() else np.nan)
        for i, how in ((0, "mean"), (1, "first")):
            V = {c: np.array([e[i] for e in ev[c]]) for c in range(4)}
            if not len(V[0]):
                continue
            for cname, cells in (("all", np.ones(len(pref), bool)), ("responsive", resp)):
                if cells.sum() < 3:
                    continue
                for trials, T in (("all", P.mean(0)), ("first 50", P[:50].mean(0))):
                    out["similarity"][span, trials, cname, how] = corr(V[0][:, cells], T[cells])
                for ref, cs in (("minus and neutral", (1, 2)), ("with other", (1, 2, 3))):
                    R = [V[c][:, cells] for c in cs if len(V[c])]
                    if R:
                        m = np.concatenate(R).mean(0)
                        out["general"][span, ref, cname, how, "event"] = corr(V[0][:, cells], m)
                        out["general"][span, ref, cname, how, "session"] = corr(V[0][:, cells].mean(0)[None], m)
    return out


# ---- the same cells on two days ----------------------------------------------------------------------

def match(a, b) -> dict:
    """Cells of session a matched to session b (Methods, Cell matching across sessions): a similarity
    transform between the mean images, masks cut at 0.2, Dice above 0.5 and 0.15 above the next one.
    The transform is found here by phase correlation over a grid of rotations and scales."""
    norm = lambda im: (im - gaussian_filter(im, 20)) / (gaussian_filter(np.abs(im - gaussian_filter(im, 20)), 20) + 1e-6)
    A, B = norm(a["image"].astype(float)), norm(b["image"].astype(float))
    if A.shape != B.shape:
        return {"image r": np.nan, "pairs": []}
    c = (np.array(A.shape) - 1) / 2
    win = np.outer(np.hanning(A.shape[0]), np.hanning(A.shape[1]))
    FA = np.fft.rfft2(A * win)

    def warp(im, rot, scale, shift, order):
        M = np.array([[np.cos(rot), -np.sin(rot)], [np.sin(rot), np.cos(rot)]]) / scale
        return affine_transform(im, M, offset=c - M @ (c + shift), order=order)

    best = (-np.inf,)
    for rot in np.deg2rad(np.arange(-4, 4.1, 1)):
        for scale in (0.98, 1.0, 1.02):
            x = np.fft.irfft2(FA * np.conj(np.fft.rfft2(warp(B, rot, scale, np.zeros(2), 1) * win)), s=A.shape)
            i = np.unravel_index(np.argmax(x), x.shape)
            if x[i] > best[0]:
                best = (x[i], rot, scale, np.array([k - n if k > n / 2 else k for k, n in zip(i, x.shape)], float))
    _, rot, scale, shift = best
    W = warp(B, rot, scale, shift, 1)
    use = W != 0
    r = np.corrcoef(A[use], W[use])[0, 1] if use.sum() > 1000 else np.nan
    owner = {}
    for i, m in enumerate(a["masks"]):
        for y, x in m:
            owner.setdefault((y, x), []).append(i)
    dice = np.zeros((len(a["masks"]), len(b["masks"])))
    size = np.array([len(m) for m in a["masks"]])
    ca, sa = np.cos(rot) * scale, np.sin(rot) * scale
    for j, m in enumerate(b["masks"]):
        y0, x0 = np.maximum(m.min(0) - 2, 0)
        h, w = m.max(0) - (y0, x0) + 3
        im = np.zeros((h, w))
        im[m[:, 0] - y0, m[:, 1] - x0] = 1
        # forward transform of the corners gives the box in a's frame; sample b's mask there
        fwd = lambda p: (np.array([[ca, sa], [-sa, ca]]) @ (p - c).T).T + c + shift
        box = fwd(np.array([[y0, x0], [y0 + h, x0], [y0, x0 + w], [y0 + h, x0 + w]], float))
        lo, hi = np.floor(box.min(0)).astype(int), np.ceil(box.max(0)).astype(int) + 1
        yy, xx = np.mgrid[lo[0]:hi[0], lo[1]:hi[1]]
        M = np.array([[np.cos(rot), -np.sin(rot)], [np.sin(rot), np.cos(rot)]]) / scale
        q = (M @ (np.stack([yy.ravel(), xx.ravel()]) - (c + shift)[:, None])) + c[:, None] - np.array([[y0], [x0]])
        on = map_coordinates(im, q, order=1) > 0.2
        pix = list(zip(yy.ravel()[on], xx.ravel()[on]))
        for p in pix:
            for i in owner.get(p, ()):
                dice[i, j] += 1
        dice[:, j] *= 2 / (size + max(len(pix), 1))
    pairs = []
    if dice.shape[1] > 1:
        o = np.sort(dice, axis=1)
        pairs = [(i, int(dice[i].argmax())) for i in range(len(dice)) if o[i, -1] > 0.5 and o[i, -1] - o[i, -2] >= 0.15]
    return {"image r": r, "pairs": pairs, "rotation": np.rad2deg(rot), "scale": scale, "shift": shift}


# ---- one session, everything -------------------------------------------------------------------------

def analyse(s, seeds, shuffle_seeds) -> dict:
    """Reduce a loaded session to what the claims need. `react` holds the main forest (cue frames, 100
    trees), the forest with the response window labelled too (reading b), and four more seeds (30 trees
    each for these five, to keep the notebook short), and variants of the main one: its first 30 trees,
    which separate the seed from the number of trees, the deposited units, and other resting frames."""
    runs = s["runs"]
    pref = responses(s)
    out = {k: s.get(k) for k in ("mouse", "day", "injection", "cells", "regenerated", "some zero", "indicator", "text",
                                 "image", "masks", "deconvolution check", "F0")}
    out["pref"] = {k: pref[k] for k in ("change", "pvalue", "prelick")}
    out.update({k: pref[k] for k in ("z plus top 150", "z other top 150", "prelick trials", "trials")})
    out["runs"] = {r: {k: v[k] for k in ("frames", "S_max", "flat cells", "fov", "clock_s", "dff rest")}
                   | {"rest": {n: float(m.mean()) for n, m in v["rest"].items()}, "rest frames": {n: int(m.sum()) for n, m in v["rest"].items()},
                      "still": {n: float((v["speed"] * a <= SPEED).mean()) for n, (a, _) in RESTS.items()}, "onset rise": v.get("onset rise")}
                   for r, v in runs.items()}
    tr = [r for r in runs.values() if "licked" in r]
    kind, licked = np.concatenate([r["kind"] for r in tr]), np.concatenate([r["licked"] for r in tr])
    out["lick rates"] = {c: float(licked[kind == c].mean()) for c in CUES}
    out["fit"], out["react"] = {}, {}
    jobs = [("main", 0, 0, TREES)] + [("b", 0, WINDOW_S, FEWER)] + [(f"+{1000 * i}", i, 0, FEWER) for i in range(1, 5)]
    for name, i, window, trees in jobs:
        m, out["fit"][name] = fit(s, seeds[i], shuffle_seeds[i], window, trees, others=name == "main")
        predict = lambda model: {r: model.predict(v["filtered"]) for r, v in runs.items() if r in (9, 10)}
        pred = predict(m)
        out["react"][name] = reactivations(s, pref["change"], pred)
        if name == "main":
            out["react"]["first trees"] = reactivations(s, pref["change"], predict(first_trees(m)))
            out["react"]["deposited units"] = reactivations(s, pref["change"], pred, stored=True)
            for k in list(RESTS)[1:]:
                out["react"][k] = reactivations(s, pref["change"], pred, k)
    return out
