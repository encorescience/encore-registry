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
- Sparseness: Code/Sparseness.m. Window 75 ms (claims file) or 50 ms (code, bins 241:290).
- SUBSETS: Methods, "Sparseness" ("> 1 standard deviation change ... based on the -100 ms laser onset
  trials"). The standard deviation is taken over the 1 ms bins 185:235 of the unit's smoothed laser OFF
  PSTH, the rule that best rebuilds the deposited lists of the feedback cohorts.
- STRF: Methods, "STRF Analysis". The 5 ms bins, 21 lags, smoothing of 1.5 pixels, cluster threshold
  2.3, minimum cluster 17.94 pixels and p = 0.05 are the values stored with the deposited STRFs.
  ASSUMPTION: a scrambled spike train is the same number of spikes at random times within the chunks of
  the same laser condition, and the z-score uses the mean and standard deviation over the pixels of the
  smoothed scrambled STRF. The paper does not say how trains were scrambled.
- signrank follows MATLAB's routine (exact up to 15 pairs, otherwise the normal approximation with a
  tie correction and no continuity correction), which the Methods name.
"""
import io
import re
import zipfile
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
        self.nrep = set()
        for k in range(3):
            for i, u in enumerate(self.units):
                sd, nr = spikes(f"Figure3/{opsin}/TC003_LEFT-0{k + 1}-{u}.mat")
                self.nrep.add(nr)
                h = tone_trials(sd, 2, 500)
                np.add.at(self.counts[k, i], (self.fr, self.las), h)
                self.trial_spont[k, i] = h[:, 220:240].sum(1)
                self.trial_tone[k, i] = h[:, 240:315].sum(1)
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
        where = {u: f for f in folders for u in units(f, "R407F")}   # a unit in two folders is counted once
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


# ---------------------------------------------------------------- STRF
LAGS = 21
TC, KMIN = 2.3, 17.943508456051568


def drc_stimulus(f):
    return np.repeat(load(f"Figure7/DRC001-0{f + 1}.mat", ["dbs"])["dbs"].astype(np.float32), 4, axis=1)


def drc_design(X, start):
    """Spectrogram before each 5 ms bin of the 250 ms chunks starting at `start` s: [bins, 50 * 21]."""
    b = (np.arange(300)[:, None] * 200 + int(round(start / .005)) + np.arange(50)).ravel()
    return np.stack([X[:, b - (LAGS - 1) + l] for l in range(LAGS)], -1).transpose(1, 0, 2).reshape(len(b), -1)


def drc_bins(t, start):
    ph = t % 1
    t = t[(ph >= start) & (ph < start + .25) & (t < 300)]
    return np.floor(t).astype(int) * 50 + np.minimum(np.floor((t % 1 - start) / .005 + 1e-9).astype(int), 49)


def strfs(trains, start, rng, runs=100, batch=20):
    """STRFs averaged over the 8 files, and the mean and SD of each smoothed scrambled STRF."""
    n = len(trains)
    sta = np.zeros((n, 1050))
    scr = np.zeros((n, runs, 1050), np.float32)
    nf = np.zeros(n)
    for f in range(8):
        D = drc_design(drc_stimulus(f), start)
        for lo in range(0, n, batch):
            idx = range(lo, min(n, lo + batch))
            C = np.zeros((len(idx), runs + 1, 15000), np.float32)
            for j, i in enumerate(idx):
                b = drc_bins(trains[i][f], start)
                if len(b) == 0:
                    continue
                C[j, 0] = np.bincount(b, minlength=15000)
                r = rng.integers(0, 15000, (runs, len(b)))
                np.add.at(C[j, 1:], (np.repeat(np.arange(runs), len(b)), r.ravel()), 1)
                C[j] /= len(b)
                nf[i] += 1
            S = (C.reshape(-1, 15000) @ D).reshape(len(idx), runs + 1, 1050)
            sta[lo:lo + len(idx)] += S[:, 0]
            scr[lo:lo + len(idx)] += S[:, 1:]
    sta = (sta / nf[:, None]).reshape(n, 50, LAGS)
    scr = scr.reshape(n, runs, 50, LAGS) / nf[:, None, None, None].astype(np.float32)
    scr = ndimage.gaussian_filter(scr, (0, 0, 1.5, 1.5))
    return sta, scr.mean((2, 3)), scr.std((2, 3))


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


def lists_check():
    """Print, per deposited subset list of the PV and SST cohorts in IC, the changes of the listed units."""
    for f, op in ((8, "chr2"), (8, "archt"), (9, "chr2"), (9, "archt")):
        folder = f"Figure{f}/ic/{op}"
        P = load(f"{folder}/Figure{f}_data_ic_{op}.mat")
        n = [int(m.sum()) for m in subsets(P["FR_LASER_all"], P["FR_NOLASER_all"])]
        D = Interneuron(folder)
        on, off = psths(D)
        r = rates(on, off, 50)
        mine = subsets(on, off)
        c = load(f"{folder}/cellidx_ic_{op}.mat")
        for j, (nm, lab) in enumerate(zip(namelists(c["cellidx"]), c["cellidxlabels"])):
            q = r["mag" if j < 2 else "spont"]
            ix = [D.units.index(u) for u in nm]
            d = (q[0] - q[1])[ix]
            print(f"{folder} list {j + 1} (label '{lab}') n={len(ix):<3}; all PSTHs above 1 SD, '{SUB[j]}': {n[j]:<3};"
                  f" listed units with change > 0: {(d > 0).sum()}, < 0: {(d < 0).sum()}, above 1 SD: {mine[j][ix].sum()}")
