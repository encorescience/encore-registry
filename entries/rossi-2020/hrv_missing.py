"""Loading, cleaning, windowing and error measures for the RR intervals of PhysioNet MMASH 1.0.0.

Rossi et al. (2020), Sensors 20(24) 7122, doi:10.3390/s20247122. The dataset is one zip file, read
into memory from physionet.org at the pinned version and checked against its published SHA-256.

Where the parameters come from:

- Artifact detection: the hrv-analysis library's own functions with their defaults (300 to 2000 ms,
  then an ectopic rule), as the paper names the library (Methods 2.2) and the claims file names the
  readings: malik (the default of `remove_ectopic_beats`), kamath, karlsson, acar.
- Reconstruction: quadratic interpolation of the beat timestamps (Methods 2.2). Interpolating a
  timestamp cannot fill a hole of several seconds, because no beat is added; the paper does not say
  what it did with these. `time` leaves intervals still outside 300 to 2000 ms missing (an
  assumption: the paper's own bounds of plausibility are applied again); `time_raw` keeps them
  (variant); `duration` interpolates the durations (the claims file's variant).
- Beat times in the periodogram: a flagged beat stands at its interpolated timestamp (Methods 2.2), the
  one its interval was computed from; every other beat at its recorded time. Windows and bursts use the
  recorded times.
- Windows: 5 min; ultra-short windows of 240, 180, 120, 60 and 30 s inside each (Methods 2.2).
- Missing values: Gilbert two-state chain with the parameters of the paper's reference 23 (Morelli
  et al. 2019, Sensors 19(14) 3163, doi:10.3390/s19143163, Methods 2.1, Equations 1 to 5): mean burst
  length 10, p = 1/10, P = f / (1 - f) * p, where f is the target fraction. The chain starts from its
  stationary distribution (a standard choice, so that the expected fraction is f in short windows).
- Removed beats: `adjacent` uses only differences between beats adjacent in the series, which is
  reference 23's "no interpolation" ("maintains the missing values into the RR-intervals time
  series"); `bridge` differences the remaining beats across the holes (reference 23's "deletion").
- SDNN has n - 1 in the denominator, as in hrv-analysis (standard choice).
- Spectrum: Lomb-Scargle with a floating mean (astropy's default, which hrv-analysis calls), from
  1/length Hz to 0.4 Hz, bands of Methods 2.3, trapezoidal integration.
"""

from __future__ import annotations

import hashlib
import io
import urllib.request
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor

import numba as nb
import numpy as np
import pandas as pd
from hrvanalysis import remove_ectopic_beats, remove_outliers
from scipy.interpolate import interp1d

SLUG, VERSION = "mmash", "1.0.0"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"
ZIP_SHA256 = "ef91ee1b36b5849a6366b1918de82686ab278915d33c7f62133f07f741f70726"
PAPER = "rossi-2020"

LENGTHS = (240, 180, 120, 60, 30)                       # s, Methods 2.2
LEVELS = (0.0, 0.05, 0.10, 0.15, 0.30, 0.50, 0.70)      # Methods 2.2
BURST = 10.0                                            # reference 23, Methods 2.1
GAP_S = 3.0      # a hole: clock advances this much more than the RR interval (clock resolution is 1 s)
METHODS = ("malik", "kamath", "karlsson", "acar")
RECON = ("time", "time_raw", "duration")


def seed(claim: str, k: int = 0) -> int:
    """The protocol's seed for a claim, plus 1000 k for the repeats."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + 1000 * k


def open_zip() -> zipfile.ZipFile:
    data = urllib.request.urlopen(BASE + "MMASH.zip").read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != ZIP_SHA256:
        raise ValueError(f"MMASH.zip has SHA-256 {digest}")
    return zipfile.ZipFile(io.BytesIO(data))


def load_rr(archive: zipfile.ZipFile) -> dict[int, pd.DataFrame]:
    """RR.csv of each participant with `clock`: seconds from midnight of the first day.

    In users 8 and 9 the second day is written -29, not 2; any day other than 1 is the second.
    """
    out = {}
    for user in range(1, 23):
        d = pd.read_csv(archive.open(f"DataPaper/user_{user}/RR.csv"))
        clock = pd.to_timedelta(d["time"]).dt.total_seconds().to_numpy() + 86400.0 * (d["day"] != 1)
        out[user] = pd.DataFrame({"rr": d["ibi_s"] * 1000.0, "clock": clock, "day": d["day"]})
    return out


def holes(d: pd.DataFrame) -> np.ndarray:
    """Per row, the clock time since the previous row not covered by this row's RR interval, s."""
    return np.r_[0.0, np.diff(d["clock"]) - d["rr"].to_numpy()[1:] / 1000]


def beat_times(d: pd.DataFrame) -> np.ndarray:
    """Beat times on the clock at sub-second resolution: the RR intervals are summed within each
    run without a hole, and the run is placed by the median of its clock times (floored to 1 s)."""
    rr = d["rr"].to_numpy() / 1000
    run = np.cumsum(holes(d) > GAP_S)
    cum = np.cumsum(rr)
    offset = pd.Series(d["clock"].to_numpy() + 0.5 - cum).groupby(run).transform("median").to_numpy()
    return np.maximum.accumulate(cum + offset)


def detect(rr: np.ndarray, method: str, between: bool = False) -> np.ndarray:
    """Flagged beats, by hrv-analysis. `between` interpolates the outliers linearly before the
    ectopic rule, as the library's get_nn_intervals does; otherwise the two are run in sequence."""
    first = remove_outliers(rr.tolist(), verbose=False)
    out = np.isnan(first)
    if between:
        first = pd.Series(first).interpolate(limit_direction="both").tolist()
    # acar averages the last nine kept beats; an all-missing run of nine gives nan and flags the rest
    second = remove_ectopic_beats(first, method=method, verbose=False)
    return out | np.isnan(second)[: len(out)]


def reconstruct(rr: np.ndarray, bad: np.ndarray, how: str) -> np.ndarray:
    idx = np.arange(len(rr))
    if how == "duration":
        return interp1d(idx[~bad], rr[~bad], kind="quadratic", bounds_error=False)(idx)
    t = np.cumsum(rr)
    ti = t.copy()
    ti[bad] = interp1d(idx[~bad], t[~bad], kind="quadratic", bounds_error=False)(idx[bad])
    out = np.diff(ti, prepend=t[0] - rr[0])
    if how == "time":
        out[~((out >= 300) & (out <= 2000))] = np.nan
    return out


def time_shift(rr: np.ndarray, bad: np.ndarray) -> np.ndarray:
    """Seconds from each beat's recorded timestamp to the interpolated one; 0 for beats not flagged and
    for flagged beats at the ends, which cannot be interpolated."""
    idx, t, out = np.arange(len(rr)), np.cumsum(rr), np.zeros(len(rr))
    out[bad] = interp1d(idx[~bad], t[~bad], kind="quadratic", bounds_error=False)(idx[bad]) - t[bad]
    return np.nan_to_num(out) / 1000


def windows(times: np.ndarray, how: str) -> np.ndarray:
    """Start of the 5 min window of every beat. clock: aligned to the clock (00:00, 00:05, ...);
    first: from the first beat, on the clock."""
    origin = 0.0 if how == "clock" else times[0]
    return origin + 300.0 * np.floor((times - origin) / 300.0)


def build(rr_by_user: dict, flags: dict, method: str, how: str, windowing: str) -> dict:
    """All beats of all participants, cleaned, with the first and last beat of each 5 min window.
    windowing: clock, first, or cumulative (time is the running sum of the RR intervals from the first
    beat, holes ignored, the incomplete last window dropped). `t` is the recorded time of a beat, `tp` the
    time the periodogram uses (interpolated for flagged beats, unless `how` is duration)."""
    rr, t, tp, hole, lo, hi, start, user = [], [], [], [], [], [], [], []
    n = 0
    for u, d in rr_by_user.items():
        raw = d["rr"].to_numpy()
        clean = reconstruct(raw, flags[method][u], how)
        if windowing == "cumulative":
            times = np.cumsum(raw) / 1000
            w = 300.0 * np.floor(times / 300.0)
            keep = w + 300 <= times[-1]
        else:
            times = beat_times(d)
            w = windows(times, windowing)
            keep = np.ones(len(w), bool)
        s, first = np.unique(w, return_index=True)
        last = np.r_[first[1:], len(w)]
        ok = keep[first]
        lo.append(first[ok] + n), hi.append(last[ok] + n), start.append(s[ok])
        user.append(np.full(ok.sum(), u))
        tp.append(times if how == "duration" else times + time_shift(raw, flags[method][u]))
        rr.append(clean), t.append(times), hole.append(holes(d) > GAP_S)
        n += len(raw)
    return {"rr": np.concatenate(rr), "t": np.concatenate(t), "tp": np.concatenate(tp), "hole": np.concatenate(hole),
            "lo": np.concatenate(lo), "hi": np.concatenate(hi), "start": np.concatenate(start),
            "user": np.concatenate(user)}


@nb.njit(cache=False)
def _chain(rng, n, f, burst, t, by_time, miss):
    """Gilbert states of n beats: miss[i] is True in the bad state. by_time steps the chain once a
    second (mean burst `burst` seconds) in place of once a beat."""
    if f <= 0:
        miss[:n] = False
        return
    p = 1.0 / burst
    P = f / (1.0 - f) * p
    bad = rng.random() < f
    for i in range(n):
        steps = 1
        if by_time:
            steps = 0 if i == 0 else int(np.floor(t[i]) - np.floor(t[i - 1]))
        elif i == 0:
            steps = 0
        for _ in range(steps):
            u = rng.random()
            bad = (u >= p) if bad else (u < P)
        miss[i] = bad


@nb.njit(nogil=True, cache=False)
def simulate(rng, rr, t, hole, lo, hi, start, lengths, levels, burst, random_start, by_time):
    """SDNN and rMSSD of every window, length and level.

    Returns out[window, length, level, measure]: measures are SDNN, rMSSD adjacent, rMSSD bridge,
    rMSSD adjacent without differences across recording holes, and the missing fraction. Length 0 is
    the 5 min window. Each window, length and level has its own draw of missing beats, and all levels
    of one ultra-short window share its position."""
    nw, nl, nv = len(lo), len(lengths) + 1, len(levels)
    out = np.full((nw, nl, nv, 5), np.nan)
    miss = np.zeros(2000, dtype=np.bool_)
    for w in range(nw):
        for k in range(nl):
            a, b = lo[w], hi[w]
            if k > 0:
                L = lengths[k - 1]
                s = start[w] + (rng.random() * (300.0 - L) if random_start else 0.0)
                while a < b and t[a] < s:
                    a += 1
                e = a
                while e < b and t[e] < s + L:
                    e += 1
                b = e
            n = b - a
            if n < 2:
                continue
            for v in range(nv):
                _chain(rng, n, levels[v], burst, t[a:b], by_time, miss)
                m = 0; mean = 0.0; ss = 0.0; prev = -1
                na = 0; sa = 0.0; nb_ = 0; sb = 0.0; nc = 0; sc = 0.0; lost = 0
                for i in range(n):
                    if miss[i]:
                        lost += 1
                    x = rr[a + i]
                    if miss[i] or np.isnan(x):
                        continue
                    m += 1
                    d = x - mean
                    mean += d / m
                    ss += d * (x - mean)
                    if prev >= 0:
                        q = (x - rr[a + prev]) ** 2
                        nb_ += 1; sb += q
                        if prev == i - 1:
                            na += 1; sa += q
                            if not hole[a + i]:
                                nc += 1; sc += q
                    prev = i
                if m > 1:
                    out[w, k, v, 0] = np.sqrt(ss / (m - 1))
                if na > 0:
                    out[w, k, v, 1] = np.sqrt(sa / na)
                if nb_ > 0:
                    out[w, k, v, 2] = np.sqrt(sb / nb_)
                if nc > 0:
                    out[w, k, v, 3] = np.sqrt(sc / nc)
                out[w, k, v, 4] = lost / n
    return out


def run(b: dict, rng_seed: int, random_start: bool = True, burst: float = BURST,
        by_time: bool = False) -> np.ndarray:
    return simulate(np.random.default_rng(rng_seed), b["rr"], b["t"], b["hole"], b["lo"], b["hi"],
                    b["start"], np.array(LENGTHS, float), np.array(LEVELS), burst, random_start, by_time)


def agreement(gold: np.ndarray, x: np.ndarray) -> dict:
    """The measures of Methods 2.4 between the 5 min value and an ultra-short value."""
    ok = ~np.isnan(gold) & ~np.isnan(x)
    g, u = gold[ok], x[ok]
    d = u - g
    allg, allu = gold[~np.isnan(gold)], x[~np.isnan(x)]
    pooled = np.sqrt((g.var(ddof=1) + u.var(ddof=1)) / 2)
    m = (g + u) / 2
    return {"n": int(ok.sum()), "mean": u.mean(), "sd": u.std(ddof=1), "r": np.corrcoef(g, u)[0, 1],
            "rmse": np.sqrt((d ** 2).mean()), "bias": d.mean(), "bias_sd": d.std(ddof=1),
            "sys": np.corrcoef(m, d)[0, 1], "es": abs(d.mean()) / pooled,
            "es_b": abs(allg.mean() - allu.mean()) / np.sqrt((allg.var(ddof=1) + allu.var(ddof=1)) / 2)}


def table(sim: np.ndarray, measure: int) -> dict:
    """Table 1 (measure 0) or Table 2 (measure 1 adjacent, 2 bridge, 3 adjacent without holes): each
    column of `agreement` as an array [length, level]."""
    gold = sim[:, 0, 0, measure]
    cells = [[agreement(gold, sim[:, k + 1, v, measure]) for v in range(len(LEVELS))] for k in range(len(LENGTHS))]
    return {c: np.array([[cell[c] for cell in row] for row in cells]) for c in cells[0][0]}


def frame(T: dict) -> pd.DataFrame:
    """A table for printing, one row per length and missing percentage."""
    index = pd.MultiIndex.from_product([LENGTHS, [int(round(100 * f)) for f in LEVELS]], names=["length_s", "missing"])
    return pd.DataFrame({c: v.ravel() for c, v in T.items()}, index=index)


def per_user(x: np.ndarray, user: np.ndarray) -> np.ndarray:
    """Participant means over the first axis."""
    return np.array([np.nanmean(x[user == u], axis=0) for u in np.unique(user)])


# ---------------------------------------------------------------- spectrum
BANDS = ((0.0, 0.04), (0.04, 0.15), (0.15, 0.4))        # Methods 2.3


@nb.njit(fastmath=True, cache=False)
def lomb(t, y, f0, df, nf):
    """Floating-mean Lomb-Scargle on f0 + df * k, astropy's 'standard' normalization, and the
    variance (1/n) of y. Checked against astropy in the notebook."""
    n = len(t)
    yc = y - y.mean()
    yy = (yc * yc).sum()
    c = np.cos(2 * np.pi * f0 * (t - t[0])); s = np.sin(2 * np.pi * f0 * (t - t[0]))
    cd = np.cos(2 * np.pi * df * (t - t[0])); sd = np.sin(2 * np.pi * df * (t - t[0]))
    p = np.zeros(nf)
    if yy <= 0:                      # all remaining beats equal: no spectrum
        return p, 0.0
    for k in range(nf):
        C = 0.0; S = 0.0; CC = 0.0; CS = 0.0; YC = 0.0; YS = 0.0
        for i in range(n):
            ci, si = c[i], s[i]
            C += ci; S += si; CC += ci * ci; CS += ci * si; YC += yc[i] * ci; YS += yc[i] * si
            c[i] = ci * cd[i] - si * sd[i]
            s[i] = si * cd[i] + ci * sd[i]
        cc = CC / n - (C / n) ** 2
        ss = 1 - CC / n - (S / n) ** 2
        cs = CS / n - C * S / n ** 2
        a, b = YC / n, YS / n
        det = cc * ss - cs * cs
        if det > 1e-12:
            p[k] = (ss * a * a + cc * b * b - 2 * cs * a * b) / (yy / n * det)
    return p, yy / n


@nb.njit(cache=False)
def _bands(p, f0, df, nf, strict):
    """VLF, LF, HF and total by trapezoid. strict is hrv-analysis's rule: bands closed below and open
    above, total the sum of the bands; otherwise total is the integral over all frequencies."""
    out = np.zeros(4)
    edges = np.array([0.0, 0.04, 0.15, 0.4])
    for j in range(3):
        for k in range(nf - 1):
            fa, fb = f0 + df * k, f0 + df * (k + 1)
            if fa >= edges[j] and (fb < edges[j + 1] or (not strict and j == 2)):
                out[j] += 0.5 * (p[k] + p[k + 1]) * df
    if strict:
        out[3] = out[0] + out[1] + out[2]
    else:
        for k in range(nf - 1):
            out[3] += 0.5 * (p[k] + p[k + 1]) * df
    return out


@nb.njit(nogil=True, cache=False)
def _spectra(rng, rr, t, tp, lo, hi, start, lengths, levels, burst, random_start):
    """out[window, length, level, reading, band]; readings (a) psd on a 0.001 Hz grid, (b) psd on
    astropy's autopower grid with hrv-analysis's bands, (c) standard normalization on the 0.001 Hz
    grid; bands VLF, LF, HF, total. Windows with fewer than 5 remaining beats are left nan."""
    nw, nl, nv = len(lo), len(lengths) + 1, len(levels)
    out = np.full((nw, nl, nv, 3, 4), np.nan)
    miss = np.zeros(2000, dtype=np.bool_)
    for w in range(nw):
        for k in range(nl):
            a, b, L = lo[w], hi[w], 300.0
            if k > 0:
                L = lengths[k - 1]
                s = start[w] + (rng.random() * (300.0 - L) if random_start else 0.0)
                while a < b and t[a] < s:
                    a += 1
                e = a
                while e < b and t[e] < s + L:
                    e += 1
                b = e
            n = b - a
            if n < 5:
                continue
            for v in range(nv):
                _chain(rng, n, levels[v], burst, t[a:b], False, miss)
                keep = np.array([i for i in range(n) if not miss[i] and not np.isnan(rr[a + i])],
                                dtype=np.int64)
                if len(keep) < 5:
                    continue
                tt, yy = tp[a:b][keep], rr[a:b][keep]
                if tt[-1] <= tt[0] or yy.max() <= yy.min():
                    continue                       # no spread in time or value: no spectrum
                f0 = 1.0 / L
                nf = int(np.floor((0.4 - f0) / 0.001 + 1e-9)) + 1
                p, var = lomb(tt, yy, f0, 0.001, nf)
                if var <= 0:
                    continue
                std = _bands(p, f0, 0.001, nf, False)
                out[w, k, v, 2] = std
                out[w, k, v, 0] = std * 0.5 * len(keep) * var
                df = 0.2 / (tt[-1] - tt[0])
                nf = 1 + int(np.round((0.4 - f0) / df))
                p, var = lomb(tt, yy, f0, df, nf)
                out[w, k, v, 1] = _bands(p, f0, df, nf, True) * 0.5 * len(keep) * var
    return out


def spectra(b: dict, rng_seed: int, random_start: bool = True, lengths=LENGTHS, levels=LEVELS) -> np.ndarray:
    """Band powers, in four parallel blocks with generators spawned from the seed."""
    rngs = np.random.default_rng(rng_seed).spawn(4)
    cut = np.linspace(0, len(b["lo"]), 5).astype(int)

    def block(q):
        s = slice(cut[q], cut[q + 1])
        return _spectra(rngs[q], b["rr"], b["t"], b["tp"], b["lo"][s], b["hi"][s], b["start"][s],
                        np.array(lengths, float), np.array(levels), BURST, random_start)

    with ThreadPoolExecutor(4) as pool:
        return np.concatenate(list(pool.map(block, range(4))))
