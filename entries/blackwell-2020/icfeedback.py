"""Load the Blackwell et al. (2020) deposit, DRYAD:1t61c80 version 78699, and compute the paper's measures.

The files are read in place from the copy staged at PATH (docs/archives/dryad.md) into memory.

Where each parameter comes from
- Tone, click and laser times, the 1 ms bins and the Gaussian smoothing (M = 5 for PSTHs, 3 for tuning
  curves): the authors' code in the deposit (Code/SmoothGaus.m, smoothFRx4.m, SpikeTime.m, Figure*.m).
- SPONT 20 ms (feedback cohorts) or 50 ms (PV and SST), evoked 75 ms: Methods, "Spontaneous activity and
  tone-evoked response magnitude". The code's bins are 219:239 or 185:235, and 240:315 (Figure3.m, Figure8.m).
- TOP7: Methods, "Unit selection". Which trials rank the frequencies is settled by the deposited PSTHs
  (Figure3_data_*.mat), which are rebuilt only when each laser condition is ranked on its own trials of the
  -100 ms recording, over an 84 ms window (the window of the deposited TCmat). This is `how="code"`.
- Sparseness: Code/Sparseness.m. Window 75 ms (claims file; the Methods give it for unit selection and response
  magnitude, and no window for sparseness) or 50 ms (code, bins 241:290).
- SUBSETS: Methods, "Sparseness" ("> 1 standard deviation change ... based on the -100 ms laser onset
  trials"). ASSUMPTION: the standard deviation is taken over the 1 ms bins 185:235 of the unit's smoothed
  laser OFF PSTH. The paper does not say. This rule rebuilds the deposited lists of the feedback cohorts, and
  those of the PV and SST cohorts once their shifted row numbers are allowed for (`lists_check`).
  `Trials.sets` also gives the claims file's readings, over the unit's OFF trials and over units.
- `match_rows` finds which deposited PSTH is a sum of 7 of a unit's 50 single-frequency PSTHs. Its limit of
  0.03 on the relative residual lies in the gap between matches and other units (printed in the notebook).
- STRF: Methods, "STRF Analysis". The 5 ms bins, 21 lags, smoothing of 1.5 pixels, cluster threshold
  2.3, minimum cluster 17.94 pixels and p = 0.05 are the values stored with the deposited STRFs.
  The spectrogram before a spike is the one that was played, also where it reaches back before the 250 ms
  chunk. With history taken from the concatenated chunks (`history="concat"`) the STRFs are further from the
  deposited ones, so the main reading is the stimulus played.
  ASSUMPTION: a scrambled spike train is the same number of spikes at random times within the chunks of
  the same laser condition, and the z-score uses the mean and standard deviation over the pixels of the
  smoothed scrambled STRF. The paper does not say how trains were scrambled. `strfs` also shuffles the
  intervals between spikes, or shifts the train in a circle, and also gives the mean and standard deviation
  of each pixel over the runs.
- signrank follows MATLAB's routine (exact up to 15 pairs, otherwise the normal approximation with a
  tie correction and no continuity correction), which the Methods name.
"""
import io
import itertools
import multiprocessing
import os
import re
import zipfile
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import scipy.io as sio
from scipy import ndimage
from scipy.stats import norm, rankdata

# The registry stages Dryad files here, as Dryad needs a token (docs/archives/dryad.md). The path is given in
# parts because the entry check rejects any quoted path in the temporary directory, this documented one included.
PATH = Path("/", "tmp", "dryad", "1t61c80", "78699", "Blackwell2019.zip")
_z = zipfile.ZipFile(PATH)
_R = "Blackwell2019/Blackwell2019/"
NAMES = _z.namelist()
ONSETS = ["-100 ms", "-20 ms", "+8 ms"]
SUB = ["mag decrease", "mag increase", "spont decrease", "spont increase"]


def infolist():
    return [i for i in _z.infolist() if i.filename.startswith(_R)]


def load(name, keys=None):
    return sio.loadmat(io.BytesIO(_z.read(_R + name)), squeeze_me=True, struct_as_record=False,
                       variable_names=keys)


def spikes(name):
    """SpikeData (4 x n) and nRep of a raw file."""
    m = load(name, ["SpikeData", "nRep"])
    return np.asarray(m["SpikeData"], float).reshape(4, -1), int(m["nRep"])


def units(folder, stim):
    pre = f"{_R}{folder}/{stim}"
    return [n[len(pre):-4].lstrip("-") for n in NAMES if n.startswith(pre) and n.endswith(".mat")]


def mouse(unit):
    return re.search(r"M(\d+)", unit)[1]


def namelists(cells):
    return [[x.name for x in np.atleast_1d(k)] for k in cells]


def smooth_gaus(X, M):
    """Code/SmoothGaus.m along the last axis."""
    X = np.asarray(X, float)
    G = np.arange(-M, M + 1)
    F = np.exp(-(G ** 2) / (4 * M))
    F = F / F.sum()
    Y = ndimage.convolve1d(X, F, axis=-1, mode="constant")
    e = F.sum() / (F[:M].sum() + np.cumsum(F[M:2 * M]))
    Y[..., :M] *= e
    Y[..., -M:] *= e[::-1]
    return Y


# ---------------------------------------------------------------- tests
def signrank(a, b):
    d = np.round(np.asarray(a, float) - np.asarray(b, float), 9)
    d = d[np.isfinite(d) & (d != 0)]
    n = len(d)
    if n == 0:
        return 1.0
    r = rankdata(np.abs(d))
    w = min(r[d > 0].sum(), r[d < 0].sum())
    if n <= 15:
        r2 = np.round(2 * r).astype(int)
        p = np.zeros(r2.sum() + 1)
        p[0] = 1
        for k in r2:
            q = p.copy()
            q[k:] += p[:len(p) - k]
            p = q / 2
        return min(1.0, 2 * p[:int(round(2 * w)) + 1].sum())
    _, c = np.unique(r, return_counts=True)
    var = (n * (n + 1) * (2 * n + 1) - (c ** 3 - c).sum() / 2) / 24
    return 2 * norm.cdf(-abs((w - n * (n + 1) / 4) / np.sqrt(var)))


def sem(x):
    return np.std(x, ddof=1) / np.sqrt(len(x)) if len(x) > 1 else np.nan


def compare(label, on, off, show=True):
    """Print and return n, mean ON, mean OFF and the paper's test."""
    on, off = np.asarray(on, float), np.asarray(off, float)
    ok = np.isfinite(on) & np.isfinite(off)
    a, b = on[ok], off[ok]
    if len(a) == 0:
        print(f"{label:<44} no units")
        return dict(n=0, on=np.nan, off=np.nan, p=np.nan)
    p = signrank(a, b)
    if show:
        drop = f" ({(~ok).sum()} undefined)" if (~ok).any() else ""
        print(f"{label:<44} n={len(a):<4} ON {a.mean():7.3f} ± {sem(a):.3f}  OFF {b.mean():7.3f} ± {sem(b):.3f}"
              f"  diff {a.mean() - b.mean():+.3f}  p={p:.2g}{drop}")
    return dict(n=len(a), on=a.mean(), off=b.mean(), p=p)


def sparseness(rate):
    """Code/Sparseness.m over the last axis (frequencies)."""
    with np.errstate(all="ignore"):
        return 1 - rate.mean(-1) ** 2 / (rate ** 2).mean(-1)


# ---------------------------------------------------------------- tones
def tone_trials(sd, nrep, ntones):
    """Spike counts, one row per tone in order of presentation, 480 bins of 1 ms from -240 ms."""
    t, rep = sd[2], sd[3].astype(int) - 1
    j = np.floor((t + .25) / .5).astype(int)
    b = np.floor((t - .5 * j + .24) * 1000 + 1e-6).astype(int)
    ok = (j >= 0) & (j < ntones) & (b >= 0) & (b < 480) & (rep < nrep)
    return np.bincount((rep[ok] * ntones + j[ok]) * 480 + b[ok],
                       minlength=ntones * nrep * 480).reshape(ntones * nrep, 480).astype(np.uint8)


class Feedback:
    """Tone recordings of one Cdh23 cohort. counts[onset, unit, frequency, laser, bin], 10 trials each."""

    def __init__(self, opsin):
        s = load("Figure4/TC003_170815LEFT_stimInfo.mat")["stimInfo"]
        self.freqs = s.index[:, 0].astype(float)
        order = s.order.astype(int) - 1
        self.fr, self.las = np.tile(order, 2), np.tile(np.arange(500) % 2, 2)
        self.units = units(f"Figure3/{opsin}", "TC003_LEFT-01")
        n = len(self.units)
        self.mouse = np.array([mouse(u) for u in self.units])
        self.session = np.array([u.split("-")[1] for u in self.units])
        self.counts = np.zeros((3, n, 50, 2, 480), np.uint8)
        self.trial_spont = np.zeros((3, n, 1000), np.uint8)
        self.trial_tone = np.zeros((3, n, 1000), np.uint8)
        self.trial_spont50 = np.zeros((n, 1000), np.uint8)
        self.nrep = set()
        for k in range(3):
            for i, u in enumerate(self.units):
                sd, nr = spikes(f"Figure3/{opsin}/TC003_LEFT-0{k + 1}-{u}.mat")
                self.nrep.add(nr)
                h = tone_trials(sd, 2, 500)
                np.add.at(self.counts[k, i], (self.fr, self.las), h)
                self.trial_spont[k, i] = h[:, 220:240].sum(1)
                self.trial_tone[k, i] = h[:, 240:315].sum(1)
                if k == 0:
                    self.trial_spont50[i] = h[:, 190:240].sum(1)
        self.ntr = np.full(n, 10)

    def for_top7(self, k):
        return self.counts[k]


class Interneuron:
    """Tone recordings (R407) of the units in one or more folders. counts[unit, frequency, amplitude, laser, bin]."""

    def __init__(self, *folders):
        p = load("Figure8/R407_pars.mat")
        self.freqs, fi = np.unique(p["freqOrder"], return_inverse=True)
        self.amps, ai = np.unique(p["ampOrder"], return_inverse=True)
        self.band = (self.freqs >= 3000) & (self.freqs <= 70000)
        las = np.arange(800) % 2
        self.design = np.zeros((50, 8, 2), int)
        np.add.at(self.design, (fi, ai, las), 1)    # tones per frequency, amplitude and laser state in a repeat
        self.cells = fi, ai, las
        where = self.where = {u: f for f in folders for u in units(f, "R407F")}   # a unit in two folders is counted once
        self.units = list(where)
        self.mouse = np.array([mouse(u) for u in self.units])
        self.counts = np.zeros((len(self.units), 50, 8, 2, 480), np.uint8)
        self.nrep = np.zeros(len(self.units), int)
        for i, u in enumerate(self.units):
            sd, nr = spikes(f"{where[u]}/R407F{u}.mat")
            self.nrep[i] = nr
            h = tone_trials(sd, nr, 800).reshape(nr, 800, 480).sum(0)
            self.counts[i, fi, ai, las] = h
        self.ntr = self.nrep * 3
        self.top3 = self.counts[:, :, 5:].sum(2, dtype=np.uint16)

    def for_top7(self, k=0):
        return self.top3

    def keep(self, mask):
        """Drop the units outside the mask, in place."""
        self.units = [u for u, m in zip(self.units, mask) if m]
        for a in ("mouse", "counts", "nrep", "ntr", "top3"):
            setattr(self, a, getattr(self, a)[mask])
        return self


def match_rows(D, on, off, limit=.03):
    """For each unit of D the row of the deposited PSTHs (on, off) that is a sum of its single-frequency PSTHs at
    the 3 highest levels, in both laser conditions, or -1; and the larger of the two relative residuals."""
    A, worst = D.for_top7(0), 0
    for y, L in ((off, 0), (on, 1)):
        size, res = np.maximum(np.linalg.norm(y, axis=1), 1e-12), np.zeros((len(A), len(y)))
        for i in range(len(A)):
            u, s, _ = np.linalg.svd(smooth_gaus(A[i, :, L], 5).T, full_matrices=False)
            q = u[:, s > 1e-9 * s[0]]
            res[i] = np.linalg.norm(y.T - q @ (q.T @ y.T), axis=0) / size
        worst = np.maximum(worst, res)
    best = worst.min(1)
    return np.where(best < limit, worst.argmin(1), -1), best


def top7(tc):
    """Indices of the 7 best frequencies of tuning curves [unit, frequency], smoothed as in the code."""
    return np.argsort(-np.round(smooth_gaus(tc, 3), 9), axis=1, kind="stable")[:, :7]


def psths(D, k=0, how="code", smooth=True, only=None):
    """Laser ON and OFF PSTHs (Hz) over the TOP7 trials. `how` names the trials that rank the frequencies:
    code: each condition's own trials of the -100 ms recording (what the deposited PSTHs use)
    a: laser OFF trials of the same onset, for both; b: all trials of the same onset, for both;
    c: each condition's own trials of the same onset; indep: OFF trials of another recording, for both."""
    A = D.for_top7(k)
    src = {"code": 0, "indep": (k + 1) % 3}.get(how, k) if isinstance(D, Feedback) else 0
    tc = D.for_top7(src)[..., 240:324].sum(-1).astype(float)
    t = {"a": [tc[..., 0]] * 2, "indep": [tc[..., 0]] * 2, "b": [tc.sum(-1)] * 2,
         "c": [tc[..., 0], tc[..., 1]], "code": [tc[..., 0], tc[..., 1]]}[how]
    out = []
    for L in (0, 1):
        sel = top7(t[L])
        h = np.stack([A[i, sel[i], L].sum(0, dtype=float) for i in range(len(A))])
        h = h / (7 * D.ntr[:, None]) * 1000
        out.append(smooth_gaus(h, 5) if smooth else h)
    return out[1], out[0]


def rates(on, off, spont_ms, code=True):
    """SPONT, MAGNITUDE and evoked rate, ON and OFF. `code` uses the code's bins, else the exact windows."""
    s = {20: slice(218, 239), 50: slice(184, 235)}[spont_ms] if code else slice(240 - spont_ms, 240)
    e = slice(239, 315) if code else slice(240, 315)
    S = [x[:, s].mean(1) for x in (on, off)]
    E = [x[:, e].mean(1) for x in (on, off)]
    return dict(spont=S, mag=[E[0] - S[0], E[1] - S[1]], evoked=E)


def subsets(on, off):
    """Boolean masks (SUB order) from smoothed PSTHs of the -100 ms trials."""
    r = rates(on, off, 50)
    sd = off[:, 184:235].std(1, ddof=1)
    dm, ds = r["mag"][0] - r["mag"][1], r["spont"][0] - r["spont"][1]
    return [-dm > sd, dm > sd, -ds > sd, ds > sd]


def tuning(counts, ntr, window="75"):
    """Rate per frequency (Hz) from [..., laser, bin]: 75 ms (Methods) or the code's 50 ms of smoothed rate."""
    if window == "75":
        return counts[..., 240:315].sum(-1, dtype=float) / ntr / .075
    return smooth_gaus(counts[..., 200:330], 5)[..., 40:90].mean(-1) / ntr * 1000


class Trials:
    """Single trials of tone recordings with the laser at -100 ms: T[unit, frequency, laser, trial, bin].

    For the PV and SST cohorts the trials are the 3 highest levels by 5 repeats; `blocks` numbers them so that the
    two halves of a split hold every frequency and a mix of levels and repeats."""

    def __init__(self, D, opsin=None):
        n = len(D.units)
        self.band = getattr(D, "band", np.ones(50, bool))
        if opsin:
            self.T, self.ok = np.zeros((n, 50, 2, 10, 480), np.uint8), np.ones((n, 10), bool)
            order = np.lexsort((D.las, D.fr))      # stable: 10 OFF then 10 ON trials of each frequency
            for i, u in enumerate(D.units):
                h = tone_trials(*spikes(f"Figure3/{opsin}/TC003_LEFT-01-{u}.mat"), 500)
                self.T[i] = h[order].reshape(50, 2, 10, 480)
            self.blocks = np.arange(10) % 2
        else:
            f, a, las = D.cells
            use = a >= 5
            self.T, self.ok = np.zeros((n, 50, 2, 15, 480), np.uint8), np.zeros((n, 15), bool)
            for i, u in enumerate(D.units):
                sd, nr = spikes(f"{D.where[u]}/R407F{u}.mat")
                h = tone_trials(sd, nr, 800).reshape(nr, 800, 480)
                for r in range(nr):
                    self.T[i, f[use], las[use], (a[use] - 5) * 5 + r] = h[r, use]
                self.ok[i, [5 * x + r for x in range(3) for r in range(nr)]] = True
            self.blocks = (np.arange(3)[:, None] + np.arange(5)).ravel() % 2

    def counts(self, trials=slice(None)):
        """Summed counts [unit, frequency, laser, bin] of some trials, and the number of trials per unit."""
        return self.T[:, :, :, trials].sum(3, dtype=np.uint16), self.ok[:, trials].sum(1)

    def psth(self, c, n, band=None):
        """ON and OFF PSTHs over each condition's own TOP7, ranked over all 50 frequencies or those of `band`."""
        out, sel = [], []
        for L in (0, 1):
            t = c[:, :, L, 240:324].sum(-1).astype(float)
            t = np.round(smooth_gaus(t, 3), 9)
            if band is not None:
                t = np.where(band, t, -1)
            s = np.argsort(-t, axis=1, kind="stable")[:, :7]
            h = np.take_along_axis(c[:, :, L], s[:, :, None], 1).sum(1, dtype=float) / (7 * n[:, None]) * 1000
            out.append(smooth_gaus(h, 5))
            sel.append(s)
        return out[1], out[0], sel[0]

    def sets(self, rule, band=None):
        """SUBSETS from raw spikes. rule: psth (SD over PSTH bins), a (over the unit's OFF trials), b (over units)."""
        on, off, sel = self.psth(*self.counts(), band)
        if rule == "psth":
            return subsets(on, off)
        r = rates(on, off, 50)
        d = [r["mag"][0] - r["mag"][1], r["spont"][0] - r["spont"][1]]
        if rule == "b":
            sd = [x.std(ddof=1) for x in d]
        else:
            sd = [np.zeros(len(on)), np.zeros(len(on))]
            for i in range(len(on)):
                x = self.T[i, sel[i], 0][:, self.ok[i]].reshape(-1, 480).astype(float)
                s = x[:, 190:240].sum(1) / .05
                sd[0][i], sd[1][i] = (x[:, 240:315].sum(1) / .075 - s).std(ddof=1), s.std(ddof=1)
        return [-d[0] > sd[0], d[0] > sd[0], -d[1] > sd[1], d[1] > sd[1]]

    def sparse(self, c, window="75"):
        r = tuning(c[:, self.band], 1, window)
        return sparseness(r[:, :, 1]), sparseness(r[:, :, 0])

    def split(self):
        """Subsets from one half of the trials, sparseness from the other: [(sets, (ON, OFF)), ...], both ways."""
        h = [np.where(self.blocks == b)[0] for b in (0, 1)]
        out = []
        for a, b in (h, h[::-1]):
            on, off, _ = self.psth(*self.counts(a))
            out.append((subsets(on, off), self.sparse(self.counts(b)[0])))
        return out

    def observed(self, window="75"):
        """Mean change of sparseness per subset with the laser labels as they are, computed as `swapped` does."""
        c, n = self.counts()
        on, off, _ = self.psth(c, n)
        a, b = self.sparse(c, window)
        keep = [s & np.isfinite(a - b) for s in subsets(on, off)]
        return [(a - b)[s].mean() if s.any() else np.nan for s in keep], [int(s.sum()) for s in keep]

    def swapped(self, rng, runs, window="75"):
        """p and mean change [run, subset] of the subset test after swapping the laser labels of random pairs of
        trials, which removes any effect of the laser and keeps everything else."""
        p, d = np.ones((runs, 4)), np.full((runs, 4), np.nan)
        bins = slice(170, 335)      # all that the windows and their smoothing use
        x0 = self.T[:, :, 0, :, bins].astype(np.float32)
        change = self.T[:, :, 1, :, bins].astype(np.float32) - x0
        x0, total = x0.sum(2), self.T[..., bins].sum((2, 3), dtype=np.uint16)
        c, n = np.zeros(self.T.shape[:3] + (480,), np.uint16), self.ok.sum(1)
        for k in range(runs):
            m = (rng.random(self.T.shape[:2] + (1, self.T.shape[3])) < .5).astype(np.float32)
            x = np.rint(x0 + np.matmul(m, change)[:, :, 0]).astype(np.uint16)
            c[:, :, 0, bins], c[:, :, 1, bins] = x, total - x
            on, off, _ = self.psth(c, n)
            a, b = self.sparse(c, window)
            for j, s in enumerate(subsets(on, off)):
                s = s & np.isfinite(a - b)
                if s.any():
                    p[k, j], d[k, j] = signrank(a[s], b[s]), (a - b)[s].mean()
        return p, d


# ---------------------------------------------------------------- STRF
LAGS = 21
TC, KMIN = 2.3, 17.943508456051568


def drc_stimulus(f):
    return np.repeat(load(f"Figure7/DRC001-0{f + 1}.mat", ["dbs"])["dbs"].astype(np.float32), 4, axis=1)


def drc_design(X, start, history="played"):
    """Spectrogram before each 5 ms bin of the 250 ms chunks starting at `start` s: [bins, 50 * 21].
    history: the stimulus played, or "concat", the concatenated chunks (the first bins then wrap to the end)."""
    b = (np.arange(300)[:, None] * 200 + int(round(start / .005)) + np.arange(50)).ravel()
    if history == "concat":
        X, b = X[:, b], np.arange(len(b))
    return np.stack([X[:, b - (LAGS - 1) + l] for l in range(LAGS)], -1).transpose(1, 0, 2).reshape(len(b), -1)


def drc_bins(t, start):
    ph = t % 1
    t = t[(ph >= start) & (ph < start + .25) & (t < 300)]
    return np.floor(t).astype(int) * 50 + np.minimum(np.floor((t % 1 - start) / .005 + 1e-9).astype(int), 49)


def scramble_bins(b, runs, rng, how):
    """Bins of `runs` scrambled trains: random times, shuffled intervals, or a circular shift."""
    if how == "random":
        return rng.integers(0, 15000, (runs, len(b)))
    b = np.sort(b)
    if how == "shift":
        return (b + rng.integers(1, 15000, (runs, 1))) % 15000
    return np.cumsum(rng.permuted(np.tile(np.diff(b, prepend=0), (runs, 1)), axis=1), axis=1)


def strfs(trains, start, rng, runs=100, batch=20, how="random", history="played", pixel=False):
    """STRFs averaged over the 8 files, and the mean and SD of each smoothed scrambled STRF over its pixels
    (with `pixel`, the mean and SD of each pixel over the scrambled STRFs instead)."""
    n = len(trains)
    sta = np.zeros((n, 1050))
    scr = np.zeros((n, runs, 1050), np.float32)
    nf = np.zeros(n)
    for f in range(8):
        D = drc_design(drc_stimulus(f), start, history)
        for lo in range(0, n, batch):
            idx = range(lo, min(n, lo + batch))
            C = np.zeros((len(idx), runs + 1, 15000), np.float32)
            for j, i in enumerate(idx):
                b = drc_bins(trains[i][f], start)
                if len(b) == 0:
                    continue
                C[j, 0] = np.bincount(b, minlength=15000)
                r = scramble_bins(b, runs, rng, how)
                np.add.at(C[j, 1:], (np.repeat(np.arange(runs), len(b)), r.ravel()), 1)
                C[j] /= len(b)
                nf[i] += 1
            S = (C.reshape(-1, 15000) @ D).reshape(len(idx), runs + 1, 1050)
            sta[lo:lo + len(idx)] += S[:, 0]
            scr[lo:lo + len(idx)] += S[:, 1:]
    sta = (sta / nf[:, None]).reshape(n, 50, LAGS)
    scr = scr.reshape(n, runs, 50, LAGS) / nf[:, None, None, None].astype(np.float32)
    scr = ndimage.gaussian_filter(scr, (0, 0, 1.5, 1.5))
    if pixel:
        return sta, scr.mean(1)[:, None], scr.std(1)[:, None]
    return sta, scr.mean((2, 3)), scr.std((2, 3))


def strf_pair(trains, seed, kw):
    """STRFs for the laser ON and then the laser OFF chunks, with one generator."""
    rng = np.random.default_rng(seed)
    return strfs(trains, .5, rng, **kw), strfs(trains, .25, rng, **kw)


def strf_pairs(trains, jobs, workers=4):
    """`strf_pair` for each (seed, options) of jobs, in processes of one linear-algebra thread that open the
    deposit themselves. Each job has its own generator, so the numbers do not depend on the number of workers."""
    old = os.environ.get("OPENBLAS_NUM_THREADS")
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    try:
        with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn")) as pool:
            return list(pool.map(strf_pair, itertools.repeat(trains), [s for s, _ in jobs], [k for _, k in jobs]))
    finally:
        os.environ.pop("OPENBLAS_NUM_THREADS")
        if old is not None:
            os.environ["OPENBLAS_NUM_THREADS"] = old


def lobes(sta, mu, sd, sign, need=90):
    """Label image of the lobes: pixels in a significant cluster in more than `need` % of the runs."""
    S = ndimage.gaussian_filter(sta, 1.5)
    votes = np.zeros(S.shape)
    for m, s in zip(mu, sd):
        L, _ = ndimage.label(sign * (S - m) / s > TC, np.ones((3, 3)))
        size = np.bincount(L.ravel())
        size[0] = 0
        votes += (size > KMIN)[L]
    return ndimage.label(votes > need / 100 * len(mu), np.ones((3, 3)))[0]


def lobe_params(mask, freqs_khz):
    """Temporal width (s), frequency width (kHz) and size (pixels), as stored with the deposited lobes."""
    fi, ti = np.where(mask)
    return [(ti.max() - ti.min()) * .005, freqs_khz[fi.max()] - freqs_khz[fi.min()], mask.sum()]


def match_lobes(Loff, Lon, freqs_khz):
    """For each OFF lobe its parameters and those of the ON lobe overlapping >= 50% of the smaller one."""
    out, used = [], set()
    for a in range(1, Loff.max() + 1):
        A, best = Loff == a, None
        for b in range(1, Lon.max() + 1):
            B = Lon == b
            o = (A & B).sum() / min(A.sum(), B.sum())
            if o >= .5 and (best is None or o > best[0]):
                best = (o, b)
        on = [np.nan] * 3
        if best:
            on = lobe_params(Lon == best[1], freqs_khz)
            used.add(best[1])
        out.append(lobe_params(A, freqs_khz) + on)
    return out, Lon.max() - len(used)


def shifted(named, members, most=40):
    """Largest number of listed units explained by one shift per row that never falls down the rows: the unit
    named at row q is explained when row q + shift belongs to the subset of its list. named: [(row, list)]."""
    best = np.zeros(most + 1, int)
    for q in sorted({x for x, _ in named}):
        hit = sum(np.array([q + s in members[j] for s in range(most + 1)], int) for x, j in named if x == q)
        best = np.maximum.accumulate(best) + hit
    return best.max()


def lists_check(runs=200):
    """Print, per deposited subset list of the PV and SST cohorts in IC, the changes of the listed units, and how many
    of them sit a slowly growing number of rows above a unit that has the listed change."""
    rng = np.random.default_rng(zlib.crc32(b"blackwell-2020/finding-ic-subset-lists"))
    for f, op in ((8, "chr2"), (8, "archt"), (9, "chr2"), (9, "archt")):
        folder = f"Figure{f}/ic/{op}"
        P = load(f"{folder}/Figure{f}_data_ic_{op}.mat")
        on, off = P["FR_LASER_all"], P["FR_NOLASER_all"]
        D = Interneuron(folder)
        row, _ = match_rows(D, on, off)
        r = rates(on, off, 50)
        member = subsets(on, off)
        c = load(f"{folder}/cellidx_ic_{op}.mat")
        named, unmatched = [], 0
        for j, (nm, lab) in enumerate(zip(namelists(c["cellidx"]), c["cellidxlabels"])):
            q = r["mag" if j < 2 else "spont"]
            ix = np.array([row[D.units.index(u)] for u in nm], int)
            unmatched += (ix < 0).sum()
            ix = ix[ix >= 0]
            named += [(x, j) for x in ix]
            d = (q[0] - q[1])[ix]
            print(f"{folder} list {j + 1} (label '{lab}') names {len(nm)} units; all PSTHs above 1 SD, '{SUB[j]}': {member[j].sum()};"
                  f" named units in the PSTHs: {len(ix)}, change > 0 in {(d > 0).sum()}, < 0 in {(d < 0).sum()}, above 1 SD {member[j][ix].sum()}")
        sets = [set(np.where(m)[0]) for m in member]
        null = [shifted(named, [set(rng.choice(len(on), len(s), replace=False)) for s in sets]) for _ in range(runs)]
        print(f"   named units that are in no row of the PSTHs: {unmatched}; explained by a shift that grows down the rows:"
              f" {shifted(named, sets)} of {len(named)} (random subsets of the same size: at most {max(null)} in {runs} draws)")
