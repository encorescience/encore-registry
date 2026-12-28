"""Loading and measures for Bonnevie et al. (2013) from Dryad bk3j9kd6d, version 41436.

The files are read in place from the copy the registry stages (docs/archives/dryad.md) into memory.

Where each parameter comes from. "M" is the paper's Online Methods, "claims A-I" the shared definitions
in the opening comment of claims/bonnevie-2013.yaml, which cite M.
  speed limits 2.5-100 cm/s, 21-sample boxcar on the path, 2.5 cm bins, separate smoothing of the spike
    and time maps (M, Spike sorting and rate maps; claims D)
  5 x 5 quasi-Gaussian weights: not printed in the paper, which cites ref. 28. The weights here are the
    ones of the same laboratory's published rate-map code, written from memory of that code; ref. 28 was
    not supplied. Assumption.
  autocorrelogram bins with fewer than 20 overlapping bins are left out: the usual rule for this measure
    in the laboratory's papers, not printed in this one. Assumption.
  grid score: rings from the central peak's radius to 10 cm beyond it, growing by 2.5 cm to 10 cm less
    than the box width; rotations 60, 120 against 30, 90, 150 (M, Analysis of grid cells; claims E)
  shuffles: 400 per cell, 20 s to trial length less 20 s, wrapped (M; claims F)
  tuning curves: 3 degree bins, 11-bin mean window (M, Analysis of head-direction cells; claims G)
  10-min blocks after infusion (M gives "blocks of 10 min" only): cut at clock multiples of 10 min from T0, and
    kept with 3 min of recording or more. The paper gives its results by clock intervals (T10-T20, T20-T30, T30-T160)
    and labels the maps of Fig. 2a "6-20 min", "20-40 min", "40-60 min", so a recording that starts at 6 min is cut at
    20 and not at 16 or 26. That supports cuts at clock time; the 3 min are this attempt's own. Assumption. The second
    reading cuts each recording from its own start and keeps a remainder of 5 min or more; baseline and recovery
    blocks are cut that way too. Clock cuts split 10-min trials that did not start at a multiple of 10 min, which the
    second reading does not. `own_start` gives every claim this reading.
  adaptive smoothing for the border score: a circle grows around each bin until
    radius >= 10000 / (samples * sqrt(spikes)), with the radius in bins and 50 samples per s, the usual
    form of the method; the paper leaves its parameters to ref. 28. Assumption.
  the kernel's weights, the overlap rule, the LED and the adaptive smoothing's constant are varied in the notebook
    (`variants`, `border_variant`).
  LED 1 gives the position. The paper says only "one of the LEDs" (M, Spike sorting and rate maps). The files leave out
    a lost sample for both LEDs at once, so neither is tracked more completely, and LED 2 is run as a variant.
"""
import io
import math
import os
import struct
import zipfile
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")

import inflate64
import numpy as np
import pandas as pd
import scipy.fft as sfft
import scipy.io as sio
from numba import njit

DATASET, VERSION = "bk3j9kd6d", "41436"
ZIP = Path("/", "tmp", "dryad", DATASET, VERSION, "Bonnevie_data_for_Almog_et_al.zip")
FIGURES = ZIP.with_name("DB_MUSC_MEC_all.pdf")
BIN = 2.5
FS = 50.0
KERNEL = np.outer([1, 5, 8, 5, 1], [1, 5, 8, 5, 1]) / 400.0  # 0.0025 at the corners, 0.16 at the centre
MIN_OVERLAP = 20
NSHUF = 400


# --- loading ------------------------------------------------------------------
def names():
    with zipfile.ZipFile(ZIP) as z:
        return z.namelist()


def read_member(name):
    """One file of the zip. Its compression is Deflate64 (type 9), which Python's zipfile cannot read."""
    with zipfile.ZipFile(ZIP) as z:
        i = z.getinfo(name)
    with open(ZIP, "rb") as f:
        f.seek(i.header_offset)
        a, b = struct.unpack("<HH", f.read(30)[26:30])
        f.seek(a + b, 1)
        raw = f.read(i.compress_size)
    out = inflate64.Inflater().inflate(raw)
    assert len(out) == i.file_size
    return out


def load_mat(name, var):
    return sio.loadmat(io.BytesIO(read_member(name)), struct_as_record=False, squeeze_me=True,
                       variable_names=[var])[var]


def _plain(v):
    if isinstance(v, np.ndarray):
        return "" if v.size == 0 else str(v)
    return v


def cell_table():
    """The table of all cells (`db_all`), which every file repeats."""
    nm = names()
    rows = []
    for i, d in enumerate(load_mat(nm[0], "db_all")):
        r = {f: _plain(getattr(d, f)) for f in d._fieldnames if f != "A"}
        r["file"] = nm[i]
        p = nm[i][:-4].split("_")
        assert p[4] == str(r["rat"]) and p[6] == f"t{r['tetrode']}c{r['cell']}"
        r["session"], r["name"] = f"{p[4]}_{p[5]}", "_".join(p[4:])
        rows.append(r)
    return pd.DataFrame(rows)


def load_cell(name):
    """Spike times and positions of one cell: baseline, after infusion, 6 h or 24 h later (None if absent).

    Times after infusion are seconds from the zero of the file's `time` field (`time_offset`)."""
    d = load_mat(name, "db")
    out = []
    for b in np.atleast_1d(d.B):
        if not hasattr(b, "pos_data") or not hasattr(b.pos_data, "t"):
            out.append(None)
            continue
        p = b.pos_data
        out.append(dict(t=np.asarray(p.t, float), x1=np.asarray(p.x1, float), y1=np.asarray(p.y1, float),
                        x2=np.asarray(p.x2, float), y2=np.asarray(p.y2, float),
                        offsets=np.atleast_1d(p.time_offset).astype(float),
                        spikes=np.sort(np.atleast_1d(b.spike_data.ts).astype(float))))
    while len(out) < 3:
        out.append(None)
    return out


# --- what the files hold ---------------------------------------------------------
def _fields(o, pre=""):
    if hasattr(o, "_fieldnames"):
        return {q for f in o._fieldnames for q in {pre + f} | _fields(getattr(o, f), pre + f + ".")}
    if isinstance(o, np.ndarray) and o.dtype == object:
        return {q for x in o.ravel() for q in _fields(x, pre)}
    return set()


def survey(name):
    """Every field name of one file, and how its fields A (separate recordings) and B (joined by phase) relate:
    whether they hold the same samples and spikes, and for each recording after infusion its start in B (s) and
    the start written in the field `time` (h.mm.ss)."""
    d = load_mat(name, "db")
    has = lambda a: hasattr(a, "pos_data") and hasattr(a.pos_data, "_fieldnames")
    A, B = ([a for a in np.atleast_1d(v) if has(a)] for v in (d.A, d.B))
    x = lambda q: np.concatenate([np.atleast_1d(a.pos_data.x1) for a in q])
    n = lambda q: sum(np.size(a.spike_data.ts) for a in q)
    starts, at, tb = [], np.size(A[0].pos_data.t), np.concatenate([np.atleast_1d(b.pos_data.t).astype(float) for b in B])
    for a in A[1:]:
        h, m, s = (int(q) for q in str(a.time).split("."))
        k, t = at, np.atleast_1d(a.pos_data.t).astype(float)
        if at < sum(np.size(b.pos_data.t) for b in B[:2]):
            starts.append((round(float(tb[k] - t[0])), 3600 * h + 60 * m + s))
        at += len(t)
    return dict(file=name, fields=_fields(d), recordings=len(A), phases=len(B), same_positions=np.array_equal(x(A), x(B)),
                spikes_apart=n(A) - n(B), starts=starts, types={str(a.pos_data.trial_type) for a in A})


def led_table(row):
    """Samples of each phase, how many lack a value of either LED or have both at one place, and their distance."""
    out = []
    for ph, p in enumerate(load_cell(row["file"])):
        if p is not None:
            d = np.hypot(p["x1"] - p["x2"], p["y1"] - p["y2"])
            out.append(dict(session=row["session"], phase=ph, samples=len(p["t"]), no_led1=int((~np.isfinite(p["x1"] + p["y1"])).sum()),
                            no_led2=int((~np.isfinite(p["x2"] + p["y2"])).sum()), same_place=int((d == 0).sum()), median_cm=np.nanmedian(d), p99_cm=np.nanpercentile(d, 99)))
    return out


SHIFTS = (-10, -5, -2, -1, -0.5, 0, 0.5, 1, 2, 5, 10)


def clock_check(row):
    """Coherence of a cell's map in each phase with its spikes moved by SHIFTS (s)."""
    c, out = Cell(row), []
    for ph, pa in enumerate(c.path):
        if pa is None:
            continue
        m, ts = np.zeros(pa.n, bool), c.phase[ph]["spikes"]
        for s, e in c.blocks[ph]:
            m[max(0, int(round(s * FS)) - pa.k0): int(round(e * FS)) - pa.k0] = True
        occ = occupancy(pa, m)
        out.append((row["session"], ph, *[coherence(raw_rate(counts(pa, pa.idx(ts + d)), occ)) for d in SHIFTS]))
    return out


def figure_pages(lo, hi):
    """Pages lo to hi of the deposit's figure file: one row per map, with the cell, the minutes written over it (None
    for the first map, the baseline, and the last, the recovery) and the grid score written beside it; and the words."""
    import re
    import pypdf
    rows, words = [], set()
    pypdf.overwrite_configuration(stream_parsing_work_maximum_count=10 ** 9)  # some pages are long drawings
    doc = pypdf.PdfReader(FIGURES)
    for p in range(lo, min(hi, len(doc.pages))):
        t = doc.pages[p].extract_text().replace("\u2212", "-")
        words |= set(re.findall(r"[A-Za-z]{2,}", t))
        lines, span, n = t.split("\n"), None, 0
        for x in lines[1:]:
            if m := re.match(r"\s*(\d+)-(\d+) min", x):
                span = int(m[1]), int(m[2])
            if m := re.match(r"\s*gridness = (\S+)", x):
                rows.append(dict(page=p, cell="_".join(lines[0].split()), panel=n, minutes=span, grid=float(m[1])))
                span, n = None, n + 1
    return rows, words


# --- path ---------------------------------------------------------------------
class Path2:
    """The smoothed path of one phase on its 50 Hz clock, with lost samples left out; `led` gives the position."""

    def __init__(self, p, half, limits=(2.5, 100.0), led=1):
        self.half, self.nb = half, int(round(2 * half / BIN))
        t = p["t"]
        k = np.round(t * FS).astype(int)
        self.k0 = k[0]
        n = k[-1] - k[0] + 1
        ok = np.zeros(n, bool)
        ok[k - self.k0] = True
        X = np.full((4, n), 0.0)
        for i, c in enumerate(("x1", "y1", "x2", "y2")):
            X[i, k - self.k0] = p[c]
        w = np.ones(21)
        cnt = np.convolve(ok.astype(float), w, "same")
        self.x = np.where(ok, np.convolve(X[2 * led - 2], w, "same") / np.maximum(cnt, 1), np.nan)
        self.y = np.where(ok, np.convolve(X[2 * led - 1], w, "same") / np.maximum(cnt, 1), np.nan)
        v = np.full(n, np.nan)
        v[1:-1] = np.hypot(self.x[2:] - self.x[:-2], self.y[2:] - self.y[:-2]) * FS / 2
        self.speed, self.tracked = v, ok
        self.good = ok & (v >= limits[0]) & (v <= limits[1])
        self.hd = np.arctan2(X[3] - X[1], X[2] - X[0])
        self.hd[~ok] = np.nan
        self.n = n
        ix = np.clip(np.floor((np.nan_to_num(self.x) + half) / BIN).astype(int), 0, self.nb - 1)
        iy = np.clip(np.floor((np.nan_to_num(self.y) + half) / BIN).astype(int), 0, self.nb - 1)
        self.bin = np.where(self.good, iy * self.nb + ix, -1).astype(np.int64)
        self.hbin = np.where(self.good, np.floor(np.nan_to_num(self.hd + np.pi) / (2 * np.pi / 120)).astype(int) % 120,
                             -1).astype(np.int64)

    def idx(self, ts):
        """Sample index of each time, -1 outside the recording."""
        i = np.round(np.asarray(ts) * FS).astype(int) - self.k0
        return np.where((i >= 0) & (i < self.n), i, -1)


def blocks_of(offsets, last, block=600.0, least=300.0):
    """10-min blocks of the recordings that start at `offsets`; `last` gives each recording's last time."""
    out = []
    for o, e in zip(offsets, last):
        s = o
        while e - s >= least:
            f = min(s + block, e)
            if e - f < 60:  # a few seconds over 10 min belong to no block of their own
                f = min(f, e)
            out.append((s, f))
            s += block
    return out


def phase_blocks(p, phase):
    t = p["t"]
    off = np.sort(p["offsets"]) if phase != 0 else np.array([0.0])
    if phase != 1:
        off = np.array([0.0])
    last = [t[(t >= o) & (t < (off[i + 1] if i + 1 < len(off) else np.inf))][-1] for i, o in enumerate(off)]
    if phase != 1:
        return blocks_of(off, last)
    out = []
    for o, e in zip(off, last):  # each recording by itself
        out += blocks_of([o], [e])
    return out


def clock_blocks(p, least=180.0):
    """The parts of the recordings after infusion in each 10-min interval of the clock: a list of (interval number,
    spans), for the intervals with `least` s of recording or more."""
    t, off = p["t"], np.sort(p["offsets"])
    last = [t[(t >= o) & (t < (off[i + 1] if i + 1 < len(off) else np.inf))][-1] for i, o in enumerate(off)]
    out = []
    for k in range(int(off[0] // 600), int(last[-1] // 600) + 1):
        sp = [(max(o, 600.0 * k), min(e, 600.0 * (k + 1))) for o, e in zip(off, last)]
        sp = [(a, b) for a, b in sp if b > a]
        if sum(b - a for a, b in sp) >= least:
            out.append((k, sp))
    return out


# --- maps ---------------------------------------------------------------------
@njit(cache=True)
def _smooth(m, nb, K):
    out = np.zeros((nb, nb))
    for i in range(nb):
        for j in range(nb):
            v = m[i, j]
            if v != 0.0:
                for a in range(-2, 3):
                    for b in range(-2, 3):
                        if 0 <= i + a < nb and 0 <= j + b < nb:
                            out[i + a, j + b] += v * K[a + 2, b + 2]
    return out


def occupancy(path, sel):
    b = path.bin[sel]
    return np.bincount(b[b >= 0], minlength=path.nb ** 2).reshape(path.nb, path.nb) / FS


def counts(path, i):
    b = path.bin[i[i >= 0]]
    return np.bincount(b[b >= 0], minlength=path.nb ** 2).reshape(path.nb, path.nb).astype(float)


def smooth_rate(cnt, occ, socc=None):
    """Smoothed rate map; bins never visited are NaN."""
    nb = occ.shape[0]
    socc = _smooth(occ, nb, KERNEL) if socc is None else socc
    with np.errstate(all="ignore"):
        return np.where(occ > 0, _smooth(cnt, nb, KERNEL) / socc, np.nan)


def raw_rate(cnt, occ):
    with np.errstate(all="ignore"):
        return np.where(occ > 0, cnt / occ, np.nan)


@njit(cache=True)
def coherence(m, need=1):
    """Correlation over visited bins of a bin's rate with the mean rate of its visited neighbours (claims I)."""
    n = 0
    a = b = aa = bb = ab = 0.0
    for i in range(m.shape[0]):
        for j in range(m.shape[1]):
            v = m[i, j]
            if np.isnan(v):
                continue
            s, k = 0.0, 0
            for di in range(-1, 2):
                for dj in range(-1, 2):
                    if (di or dj) and 0 <= i + di < m.shape[0] and 0 <= j + dj < m.shape[1]:
                        w = m[i + di, j + dj]
                        if not np.isnan(w):
                            s += w
                            k += 1
            if k < need:
                continue
            s /= k
            n += 1
            a += v; b += s; aa += v * v; bb += s * s; ab += v * s
    if n < 10:
        return np.nan
    d = (n * aa - a * a) * (n * bb - b * b)
    return (n * ab - a * b) / math.sqrt(d) if d > 1e-20 else np.nan


def map_corr(a, b):
    k = np.isfinite(a) & np.isfinite(b)
    if k.sum() < 20 or a[k].std() == 0 or b[k].std() == 0:
        return np.nan
    return float(np.corrcoef(a[k], b[k])[0, 1])


# --- grid score ------------------------------------------------------------------
class Autocorr:
    """Autocorrelograms of maps that share one set of visited bins."""

    def __init__(self, visited):
        self.v = visited
        nb = visited.shape[0]
        self.nb, self.s = nb, sfft.next_fast_len(2 * nb - 1, real=True)
        self.fm = sfft.rfft2(visited.astype(float), (self.s, self.s))
        self.n = np.round(self._inv(self.fm * np.conj(self.fm)))

    def _inv(self, f):
        r = sfft.irfft2(f, (self.s, self.s))
        k = self.nb - 1
        return np.roll(r, (k, k), (0, 1))[: 2 * k + 1, : 2 * k + 1]

    def __call__(self, m):
        f = np.where(self.v, m, 0.0)
        f = np.nan_to_num(f)
        sd = f[self.v].std()
        if not sd > 0:
            return None
        f = np.where(self.v, (f - f[self.v].mean()) / sd, 0.0)
        a, b = sfft.rfft2(f, (self.s, self.s)), sfft.rfft2(f * f, (self.s, self.s))
        xy = self._inv(a * np.conj(a))
        sx = self._inv(a * np.conj(self.fm))
        sxx = self._inv(b * np.conj(self.fm))
        sy, syy, n = sx[::-1, ::-1], sxx[::-1, ::-1], self.n
        with np.errstate(all="ignore"):
            d = (n * sxx - sx ** 2) * (n * syy - sy ** 2)
            r = (n * xy - sx * sy) / np.sqrt(d)
        r[(n < MIN_OVERLAP) | ~(d > 1e-9)] = np.nan
        return r


@njit(cache=True)
def grid_curve(ac, rmax_bins, relative=False):
    """Smallest difference between the two groups of rotations for each outer radius (index, in bins) of an
    autocorrelogram (M, Analysis of grid cells; claims E); NaN where there is none.

    `relative` scales the 0.2 cut of the central peak by the map's value at the centre, for dynamic maps,
    which are rates and not correlations."""
    curve = np.full(ac.shape[0], np.nan)
    c = ac.shape[0] // 2
    nr = c + 1
    prof, cnt = np.zeros(nr), np.zeros(nr)
    for i in range(ac.shape[0]):
        for j in range(ac.shape[1]):
            if not np.isnan(ac[i, j]):
                r = int(math.sqrt((i - c) ** 2 + (j - c) ** 2) + 0.5)
                if r < nr:
                    prof[r] += ac[i, j]
                    cnt[r] += 1
    top = 1.0
    for r in range(nr):
        prof[r] = prof[r] / cnt[r] if cnt[r] > 0 else np.nan
    if relative:
        top = np.nan
        for r in range(4):
            if not np.isnan(prof[r]) and (np.isnan(top) or prof[r] > top):
                top = prof[r]
    rc = -1
    for r in range(1, nr - 1):
        if np.isnan(prof[r]):
            continue
        if prof[r] < 0.2 * top or (prof[r] < prof[r - 1] and prof[r] <= prof[r + 1]):
            rc = r
            break
    if rc < 0:
        return curve
    r0 = rc + 4
    r1 = int(rmax_bins)
    if r0 > r1:
        return curve
    K = r1 - r0 + 1
    cc = np.full((5, K), np.nan)
    ang = (60.0, 120.0, 30.0, 90.0, 150.0)
    for q in range(5):
        S = np.zeros((K, 6))
        ca, sa = math.cos(math.radians(ang[q])), math.sin(math.radians(ang[q]))
        for i in range(max(0, c - r1), min(ac.shape[0], c + r1 + 1)):
            for j in range(max(0, c - r1), min(ac.shape[1], c + r1 + 1)):
                v = ac[i, j]
                if np.isnan(v):
                    continue
                y, x = i - c, j - c
                r = math.sqrt(y * y + x * x)
                if r <= rc or r > r1:
                    continue
                u, w = ca * x - sa * y + c, sa * x + ca * y + c
                iu, iw = int(math.floor(u)), int(math.floor(w))
                if iu < 0 or iw < 0 or iu + 1 >= ac.shape[1] or iw + 1 >= ac.shape[0]:
                    continue
                fu, fw = u - iu, w - iw
                z = ((1 - fw) * ((1 - fu) * ac[iw, iu] + fu * ac[iw, iu + 1])
                     + fw * ((1 - fu) * ac[iw + 1, iu] + fu * ac[iw + 1, iu + 1]))
                if np.isnan(z):
                    continue
                k = max(0, int(math.ceil(r - 1e-9)) - r0)
                S[k, 0] += 1; S[k, 1] += v; S[k, 2] += z
                S[k, 3] += v * v; S[k, 4] += z * z; S[k, 5] += v * z
        s = np.zeros(6)
        for k in range(K):
            s += S[k]
            d = (s[0] * s[3] - s[1] ** 2) * (s[0] * s[4] - s[2] ** 2)
            if s[0] >= 20 and d > 1e-20:
                cc[q, k] = (s[0] * s[5] - s[1] * s[2]) / math.sqrt(d)
    for k in range(K):
        curve[r0 + k] = min(cc[0, k], cc[1, k]) - max(cc[2, k], cc[3, k], cc[4, k])
    return curve


def grid_score(ac, rmax_bins, relative=False):
    """Grid score, the largest value of `grid_curve`, and spacing, the radius (in bins) that gives it."""
    c = grid_curve(ac, rmax_bins, relative)
    if np.isnan(c).all():
        return np.nan, np.nan
    k = int(np.nanargmax(c))
    return c[k], k


# --- head direction ------------------------------------------------------------
_HB = np.exp(1j * (np.arange(120) + 0.5) * 2 * np.pi / 120)


def tuning(path, sel, i):
    """Mean vector length and preferred direction (degrees) of the smoothed tuning function (claims G)."""
    h = path.hbin[sel]
    occ = np.bincount(h[h >= 0], minlength=120) / FS
    h = path.hbin[i[i >= 0]]
    return tuning_from(np.bincount(h[h >= 0], minlength=120), occ)


def tuning_from(cnt, occ):
    with np.errstate(all="ignore"):
        r = np.where(occ > 0, cnt / occ, np.nan)
    e = np.concatenate([r[-5:], r, r[:5]])
    k = np.isfinite(e)
    with np.errstate(all="ignore"):
        s = np.convolve(np.where(k, e, 0), np.ones(11), "valid") / np.convolve(k.astype(float), np.ones(11), "valid")
    s = np.nan_to_num(s)
    if s.sum() == 0:
        return np.nan, np.nan
    v = (s * _HB).sum() / s.sum()
    return abs(v), np.degrees(np.angle(v)) % 360


# --- border score ---------------------------------------------------------------
@njit(cache=True)
def adaptive_map(cnt, occ, alpha=10000.0, rmax=30):
    nb = cnt.shape[0]
    out = np.full((nb, nb), np.nan)
    nn = np.zeros(rmax + 1)
    ss = np.zeros(rmax + 1)
    for i in range(nb):
        for j in range(nb):
            if occ[i, j] <= 0:
                continue
            n = s = 0.0
            for r in range(1, rmax + 1):
                for a in range(-r, r + 1):
                    if not 0 <= i + a < nb:
                        continue
                    for b in range(-r, r + 1):
                        q = a * a + b * b
                        if q <= r * r and (q > (r - 1) * (r - 1) or r == 1) and 0 <= j + b < nb:
                            n += occ[i + a, j + b] * 50.0
                            s += cnt[i + a, j + b]
                if s > 0 and n > 0 and r >= alpha / (n * math.sqrt(s)):
                    break
            out[i, j] = 50.0 * s / n if n > 0 else np.nan
    return out


@njit(cache=True)
def border_score(m):
    """(cM - dM) / (cM + dM), cM the largest share of a wall one field touches, dM the mean distance of the
    fields from the nearest wall over half the box width (S Fig. 8 legend; ref. 10 as the legend gives it)."""
    nb = m.shape[0]
    lo_i, hi_i, lo_j, hi_j = nb, -1, nb, -1
    pk = 0.0
    for i in range(nb):
        for j in range(nb):
            if not np.isnan(m[i, j]):
                lo_i, hi_i, lo_j, hi_j = min(lo_i, i), max(hi_i, i), min(lo_j, j), max(hi_j, j)
                pk = max(pk, m[i, j])
    if pk <= 0:
        return np.nan
    lab = np.zeros((nb, nb), np.int64)
    k = 0
    st = np.zeros((nb * nb, 2), np.int64)
    best = 0.0
    dsum = wsum = 0.0
    any_field = False
    for i0 in range(nb):
        for j0 in range(nb):
            if lab[i0, j0] or np.isnan(m[i0, j0]) or m[i0, j0] <= 0.3 * pk:
                continue
            k += 1
            lab[i0, j0] = k
            st[0] = (i0, j0)
            n, h = 1, 0
            while h < n:
                i, j = st[h]
                h += 1
                for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    a, b = i + di, j + dj
                    if 0 <= a < nb and 0 <= b < nb and not lab[a, b] and not np.isnan(m[a, b]) and m[a, b] > 0.3 * pk:
                        lab[a, b] = k
                        st[n] = (a, b)
                        n += 1
            if n * 6.25 < 200:
                continue
            any_field = True
            for h in range(n):
                i, j = st[h]
                d = min(i - lo_i, hi_i - i, j - lo_j, hi_j - j)
                dsum += d * m[i, j]
                wsum += m[i, j]
            for w in range(4):
                t = v = 0
                span = range(lo_j, hi_j + 1) if w < 2 else range(lo_i, hi_i + 1)
                for q in span:
                    for e in range(4):  # the first visited bin from the wall, within 10 cm
                        a = (lo_i + e if w == 0 else hi_i - e) if w < 2 else q
                        b = q if w < 2 else (lo_j + e if w == 2 else hi_j - e)
                        if not np.isnan(m[a, b]):
                            v += 1
                            t += lab[a, b] == k
                            break
                if v:
                    best = max(best, t / v)
    if not any_field:
        return np.nan
    dm = dsum / wsum / (0.5 * min(hi_i - lo_i, hi_j - lo_j))
    return (best - dm) / (best + dm)


# --- dynamic maps ----------------------------------------------------------------
@njit(cache=True)
def dynamic_map(ref, sp, x, y, good, win, nhalf, step, stop):
    """Spikes `sp` and time within `win` samples after each reference spike, by displacement.

    `ref`, `sp` are sorted sample indices, `stop` the sample each block ends at. Time is sampled every
    `step` samples. Returns the counts and the time in s."""
    s = 2 * nhalf + 1
    C, T = np.zeros((s, s)), np.zeros((s, s))
    lo = 0
    for q in range(ref.size):
        i = ref[q]
        x0, y0, e = x[i], y[i], min(i + win, stop - 1)
        while lo < sp.size and sp[lo] <= i:
            lo += 1
        k = lo
        while k < sp.size and sp[k] <= e:
            a, b = int(math.floor((y[sp[k]] - y0) / 2.5 + 0.5)) + nhalf, int(math.floor((x[sp[k]] - x0) / 2.5 + 0.5)) + nhalf
            if 0 <= a < s and 0 <= b < s:
                C[a, b] += 1
            k += 1
        for k in range(i + 1, e + 1, step):
            if good[k]:
                a, b = int(math.floor((y[k] - y0) / 2.5 + 0.5)) + nhalf, int(math.floor((x[k] - x0) / 2.5 + 0.5)) + nhalf
                if 0 <= a < s and 0 <= b < s:
                    T[a, b] += step / 50.0
    return C, T


def dynamic_rate(C, T, smooth, normal=True):
    """Rate (or, with normal=False, count) at each displacement; places never visited are NaN."""
    if smooth:
        n = C.shape[0]
        c, t = _smooth(C, n, KERNEL), _smooth(T, n, KERNEL)
    else:
        c, t = C, T
    with np.errstate(all="ignore"):
        return np.where(T > 0, c / t if normal else c, np.nan)


# --- theta -----------------------------------------------------------------------
@njit(cache=True)
def _lags(ts, nbin, w):
    h = np.zeros(nbin)
    n = ts.size
    for i in range(n):
        j = i + 1
        while j < n:
            k = int((ts[j] - ts[i]) / w + 0.5)
            if k > nbin:
                break
            if k > 0:
                h[k - 1] += 1
            j += 1
    return h


def theta(ts, width=0.005, demean=True):
    """Spectrum of the spike-train autocorrelogram: (peak, mean) of 6-11 Hz over the mean of 1-125 Hz (or to
    the highest frequency the bins reach), peak frequency, and the peak of 2-6 Hz over the same mean."""
    n = int(round(0.5 / width))
    h = _lags(np.asarray(ts), n, width)
    if h.sum() < 1:
        return (np.nan,) * 4
    a = np.concatenate([h[::-1], [h.mean()], h])  # the zero-lag bin is taken out and filled with the mean
    if demean:
        a = a - a.mean()
    N = int(round(1 / width / 0.05))
    p = np.abs(np.fft.rfft(a, N)) ** 2
    f = np.fft.rfftfreq(N, width)
    m = p[(f >= 1) & (f <= 125)].mean()
    b = (f >= 6) & (f <= 11)
    return p[b].max() / m, p[b].mean() / m, f[b][p[b].argmax()], p[(f >= 2) & (f < 6)].max() / m


# --- statistics ------------------------------------------------------------------
def circ_mean(deg):
    a = np.radians(np.asarray(deg))
    return float(np.degrees(np.angle(np.exp(1j * a).mean())) % 360)


def watson_williams(a, b):
    """Two-sample Watson-Williams test on angles in degrees: F and p, with the usual correction factor."""
    from scipy.stats import f as fdist
    a, b = np.radians(np.asarray(a)), np.radians(np.asarray(b))
    R1, R2 = abs(np.exp(1j * a).sum()), abs(np.exp(1j * b).sum())
    R, N = abs(np.exp(1j * np.concatenate([a, b])).sum()), len(a) + len(b)
    r = (R1 + R2) / N
    k = 2 * r + r ** 3 + 5 * r ** 5 / 6 if r < 0.53 else (-0.4 + 1.39 * r + 0.43 / (1 - r) if r < 0.85
                                                          else 1 / (r ** 3 - 4 * r ** 2 + 3 * r))
    F = (1 + 3 / (8 * k)) * (N - 2) * (R1 + R2 - R) / (N - R1 - R2)
    return F, float(fdist.sf(F, 1, N - 2)), N - 2


# --- per-cell extraction -------------------------------------------------------------
def seed(claim, k=0):
    """The claim's seed (docs/protocol.md), plus 1000 k for the k-th repeat."""
    import zlib
    return zlib.crc32(f"bonnevie-2013/{claim}".encode()) + 1000 * k


def geometry(row):
    """Half width of the binned square, and the box width in cm. The tracked range is wider than the box."""
    return (57.5, 100.0) if row["box_shape"] == "Box 100" else (87.5, 150.0)


class Cell:
    """One cell: its paths, its blocks and the spikes in each.

    Epoch keys: ("b", k) baseline block k, "b20" the whole baseline, ("p", k) the k-th 10-min interval of the
    clock after infusion, "late" all of T30-T160 (intervals 3 to 15, claims B), ("q", k) the k-th block after
    infusion cut from the recordings' own starts, ("r", k) and "r20" the blocks 6 h or 24 h later."""

    def __init__(self, row, led=1, phase=None):
        self.row, (self.half, self.width) = row, geometry(row)
        self.rmax = (self.width - 10) / BIN
        self.phase = load_cell(row["file"]) if phase is None else phase
        self.path = [None if p is None else Path2(p, self.half, led=led) for p in self.phase]
        self.blocks = [[] if p is None else phase_blocks(p, k) for k, p in enumerate(self.phase)]
        self.clock = dict(clock_blocks(self.phase[1]))
        self.late = [k for k in self.clock if 3 <= k < 16]

    def spans(self, key):
        if key == "late":
            return 1, [x for k in self.late for x in self.clock[k]]
        if key[0] == "p":
            return 1, self.clock[key[1]]
        if key[0] == "q":
            return 1, [self.blocks[1][key[1]]]
        if key in ("b20", "r20"):
            ph = 0 if key == "b20" else 2
            return ph, self.blocks[ph]
        ph = 0 if key[0] == "b" else 2
        return ph, [self.blocks[ph][key[1]]]

    def epoch(self, key):
        """(path, mask of samples, spike times) of an epoch."""
        ph, sp = self.spans(key)
        pa, t = self.path[ph], self.phase[ph]["spikes"]
        m = np.zeros(pa.n, bool)
        ks = []
        for s, e in sp:
            m[max(0, int(round(s * FS)) - pa.k0): max(0, int(round(e * FS)) - pa.k0 + (e == sp[-1][1]))] = True
            ks.append(t[(t >= s) & (t < e)])
        return pa, m, np.concatenate(ks) if ks else np.array([]), sum(e - s for s, e in sp)

    def keys(self):
        k = [("b", i) for i in range(len(self.blocks[0]))] + ["b20"]
        k += [("p", i) for i in self.clock] + [("q", i) for i in range(len(self.blocks[1]))] + (["late"] if self.late else [])
        if self.phase[2] is not None and self.blocks[2]:
            k += [("r", i) for i in range(len(self.blocks[2]))] + ["r20"]
        return k


def halves(pa, mask):
    """The mask cut in two at the middle of its samples."""
    i = np.flatnonzero(mask)
    a = mask.copy()
    a[i[len(i) // 2]:] = False
    return a, mask & ~a


def stability(pa, a, b, i, cache=None):
    i = i[i >= 0]
    if cache is None:
        cache = [(o := occupancy(pa, m), _smooth(o, pa.nb, KERNEL)) for m in (a, b)]
    return map_corr(smooth_rate(counts(pa, i[a[i]]), *cache[0]), smooth_rate(counts(pa, i[b[i]]), *cache[1]))


def shifted(ts, spans, rng):
    """Spike times moved by one interval of 20 s to the length less 20 s, wrapped, on the joined spans (claims F)."""
    s = np.array([a for a, _ in spans])
    d = np.array([b - a for a, b in spans])
    c = np.concatenate([[0], np.cumsum(d)])
    k = np.searchsorted(s, ts, "right") - 1
    u = (ts - s[k] + c[k] + rng.uniform(20, c[-1] - 20)) % c[-1]
    k = np.clip(np.searchsorted(c, u, "right") - 1, 0, len(s) - 1)
    return u - c[k] + s[k]


def measure(row):
    """Every measure of one cell in every epoch, one row per epoch."""
    c = Cell(row)
    out, maps, base = [], {}, {}
    for key in c.keys():
        pa, m, ts, dur = c.epoch(key)
        i = pa.idx(ts)
        occ = occupancy(pa, m)
        cnt = counts(pa, i)
        sm = smooth_rate(cnt, occ)
        maps[key] = sm
        ac = Autocorr(occ > 0)(sm)
        g, sp = grid_score(ac, c.rmax) if ac is not None else (np.nan, np.nan)
        L, pdir = tuning(pa, m, i)
        r = dict(cell=row["name"], key=key if isinstance(key, str) else key[0], k=-1 if isinstance(key, str) else key[1],
                 start=c.spans(key)[1][0][0] / 60, end=c.spans(key)[1][-1][1] / 60, minutes=dur / 60,
                 spikes=len(ts), used=int((pa.bin[i[i >= 0]] >= 0).sum()), good_s=float((pa.good & m).sum() / FS),
                 tracked=float(pa.tracked[m].mean()), grid=g, spacing=sp * BIN, mvl=L, pd=pdir,
                 coherence=coherence(raw_rate(cnt, occ)), stability=stability(pa, *halves(pa, m), i),
                 border=border_score(adaptive_map(cnt, occ)) if cnt.sum() else np.nan)
        r["rate"], r["rate_all"] = r["used"] / r["good_s"] if r["good_s"] else np.nan, len(ts) / dur
        for b in (("b", 0), "b20"):
            r["corr_" + ("b1" if b != "b20" else "b20")] = map_corr(maps[b], sm) if b in maps else np.nan
        for w, dm in ((0.005, True), (0.005, False), (0.002, True), (0.002, False)):
            v = theta(ts, w, dm)
            for nme, x in zip(("peak", "mean", "freq", "low"), v):
                r[f"th_{nme}_{int(w * 1000)}{'d' if dm else 'k'}"] = x
        for win in (10, 60):
            r.update(dyn_scores(c, key, win))
        out.append(r)
    return pd.DataFrame(out)


def dyn_maps(c, key, win, ts=None):
    ph, spans = c.spans(key)
    pa = c.path[ph]
    ts = c.phase[ph]["spikes"] if ts is None else ts
    x, y = np.nan_to_num(pa.x), np.nan_to_num(pa.y)
    n = pa.nb - 1
    C, T = np.zeros((2 * n + 1,) * 2), np.zeros((2 * n + 1,) * 2)
    for s, e in spans:
        i = pa.idx(ts[(ts >= s) & (ts < e)])
        i = i[i >= 0]
        i = np.sort(i[pa.good[i]])
        a, b = dynamic_map(i, i, x, y, pa.good, int(win * FS), n, 5, min(pa.n, int(round(e * FS)) - pa.k0))
        C += a
        T += b
    return C, T


def dyn_scores(c, key, win, ts=None, both=True):
    C, T = dyn_maps(c, key, win, ts)
    r = {f"dyn{win}": np.nan, f"dyn{win}n": np.nan}
    if C.sum() > 0:
        r[f"dyn{win}"] = grid_score(dynamic_rate(C, T, True), c.rmax, True)[0]
        if both:
            r[f"dyn{win}n"] = grid_score(dynamic_rate(C, T, True, False), c.rmax, True)[0]
    return r


# --- shuffles ---------------------------------------------------------------------------
def shuffle_base(row, claim, k, what, idx, n=NSHUF):
    """`n` shuffles of a cell's 20-min baseline under the claim's seed and repeat k; `what` names the measures."""
    c = Cell(row)
    rng = np.random.default_rng([seed(claim, k), idx])
    pa, m, ts, _ = c.epoch("b20")
    spans = c.spans("b20")[1]
    occ = occupancy(pa, m)
    so = _smooth(occ, pa.nb, KERNEL)
    A = Autocorr(occ > 0)
    h = pa.hbin[m]
    hocc = np.bincount(h[h >= 0], minlength=120) / FS
    out = np.full((n, len(what)), np.nan)
    for q in range(n):
        s = shifted(ts, spans, rng)
        i = pa.idx(s)
        i = i[i >= 0]
        cnt = counts(pa, i) if set(what) & {"grid", "coherence", "border"} else None
        for z, w in enumerate(what):
            if w == "grid":
                ac = A(smooth_rate(cnt, occ, so))
                out[q, z] = grid_score(ac, c.rmax)[0] if ac is not None else np.nan
            elif w == "mvl":
                hh = pa.hbin[i]
                out[q, z] = tuning_from(np.bincount(hh[hh >= 0], minlength=120), hocc)[0]
            elif w == "coherence":
                out[q, z] = coherence(raw_rate(cnt, occ))
            elif w == "border":
                out[q, z] = border_score(adaptive_map(cnt, occ))
            elif w in ("dyn10", "dyn60"):
                out[q, z] = dyn_scores(c, "b20", int(w[3:]), np.sort(s), both=False)[w]
    return out


def short_baseline(row):
    """Grid score of the first minutes of the baseline, as many as the cell's clock block T0-T10 holds, beside the
    scores of that block and of the whole first baseline block: what the length of a piece does to the score."""
    c = Cell(row)
    if 0 not in c.clock:
        return None
    out, length = {}, sum(e - s for s, e in c.clock[0])
    for name, key in (("first_block", ("b", 0)), ("cut_short", ("b", 0)), ("T0_T10", ("p", 0))):
        pa, m, ts, _ = c.epoch(key)
        if name == "cut_short":
            i = np.flatnonzero(m)
            m = m.copy()
            m[i[0] + int(length * FS):] = False
            ts = ts[ts < (i[0] + pa.k0) / FS + length]
        occ = occupancy(pa, m)
        ac = Autocorr(occ > 0)(smooth_rate(counts(pa, pa.idx(ts)), occ))
        out[name] = grid_score(ac, c.rmax)[0] if ac is not None else np.nan
    return dict(cell=row["name"], minutes=length / 60, **out)


FLAT, NARROW = np.ones((5, 5)) / 25, np.outer([1, 4, 6, 4, 1], [1, 4, 6, 4, 1]) / 256.0
VARIANTS = {"as adopted": {}, "flat 5 x 5 kernel": dict(kernel=FLAT), "narrower kernel (1 4 6 4 1)": dict(kernel=NARROW),
            "overlap of 10 bins or more": dict(overlap=10), "overlap of 50 bins or more": dict(overlap=50), "position from LED 2": dict(led=2)}


def variants(row, claim, idx, n=50):
    """Grid scores of the baseline, its first block and the blocks up to T160, and of `n` shuffles of the baseline,
    with one of the choices taken from memory changed at a time."""
    global KERNEL, MIN_OVERLAP
    keep, out, phase = (KERNEL, MIN_OVERLAP), [], load_cell(row["file"])  # read once, as each read by inflate64 keeps memory
    try:
        for name, v in VARIANTS.items():
            KERNEL, MIN_OVERLAP = v.get("kernel", keep[0]), v.get("overlap", keep[1])
            c = Cell(row, v.get("led", 1), phase)
            val = {}
            for key in ["b20", ("b", 0)] + [("p", k) for k in c.clock if k < 16]:
                pa, m, ts, _ = c.epoch(key)
                occ = occupancy(pa, m)
                ac = Autocorr(occ > 0)(smooth_rate(counts(pa, pa.idx(ts)), occ))
                val[key] = grid_score(ac, c.rmax)[0] if ac is not None else np.nan
            rng = np.random.default_rng([seed(claim), idx])
            pa, m, ts, _ = c.epoch("b20")
            occ, sp = occupancy(pa, m), c.spans("b20")[1]
            A, so = Autocorr(occ > 0), _smooth(occ, pa.nb, KERNEL)
            sh = [grid_score(ac, c.rmax)[0] if (ac := A(smooth_rate(counts(pa, pa.idx(shifted(ts, sp, rng))), occ, so))) is not None else np.nan for _ in range(n)]
            late = [val[k] for k in val if k != "b20" and k[0] == "p" and k[1] >= 3]
            out.append(dict(cell=row["name"], variant=name, base=val["b20"], first=val["b", 0], T10=val.get(("p", 1), np.nan), T20=val.get(("p", 2), np.nan),
                            late=np.nanmean(late) if np.isfinite(late).any() else np.nan, shuffled=sh,
                            blocks={k[1]: v for k, v in val.items() if k != "b20" and k[0] == "p"}))
    finally:
        KERNEL, MIN_OVERLAP = keep
    return out


def border_variant(row, claim, idx, alphas=(5000.0, 10000.0, 20000.0), n=50):
    """Border scores of the baseline and of the T30-T160 blocks (mean), and of `n` shuffles of the baseline, with other
    constants of the adaptive smoothing."""
    c, out = Cell(row), []
    for al in alphas:
        def f(key, ts=None):
            pa, m, t, _ = c.epoch(key)
            q = counts(pa, pa.idx(t if ts is None else ts))
            return border_score(adaptive_map(q, occupancy(pa, m), al)) if q.sum() else np.nan
        rng = np.random.default_rng([seed(claim), idx])
        ts, sp = c.epoch("b20")[2], c.spans("b20")[1]
        late = [f(("p", k)) for k in c.late]
        out.append(dict(cell=row["name"], alpha=al, base=f("b20"), late=np.nanmean(late) if np.isfinite(late).any() else np.nan,
                        shuffled=[f("b20", shifted(ts, sp, rng)) for _ in range(n)]))
    return out


def shuffle_radii(row, claim, idx, n=60):
    """Shuffled grid scores of the baseline taken at single outer radii of 40, 50, ... 80 cm, at the radius that gives
    the cell's own score, and as their largest value over radii (the score of M)."""
    c = Cell(row)
    rng = np.random.default_rng([seed(claim), idx])
    pa, m, ts, _ = c.epoch("b20")
    occ = occupancy(pa, m)
    A = Autocorr(occ > 0)
    at = grid_score(A(smooth_rate(counts(pa, pa.idx(ts)), occ)), c.rmax)[1]
    out = []
    for _ in range(n):
        q = grid_curve(A(smooth_rate(counts(pa, pa.idx(shifted(ts, c.spans("b20")[1], rng))), occ)), c.rmax)
        out.append([q[int(r / BIN)] for r in (40, 50, 60, 70, 80)] + [q[int(at)], np.nanmax(q) if np.isfinite(q).any() else np.nan])
    return np.array(out)


def shuffle_maps(row, claim, k, idx, n=NSHUF):
    """Correlation of each block after infusion with maps of the shuffled baseline: per block, the mean over
    shuffles and the first shuffle, for the 20-min baseline and for its first block."""
    c = Cell(row)
    rng = np.random.default_rng([seed(claim, k), idx])
    keys = [("p", i) for i in c.clock] + (["late"] if c.late else [])
    post = []
    for key in keys:
        pa, m, ts, _ = c.epoch(key)
        post.append(smooth_rate(counts(pa, pa.idx(ts)), occupancy(pa, m)))
    rows = [dict(cell=row["name"], key=z if isinstance(z, str) else z[0], k=-1 if isinstance(z, str) else z[1]) for z in keys]
    for b, lab in (("b20", "b20"), (("b", 0), "b1")):
        pa, m, ts, _ = c.epoch(b)
        occ = occupancy(pa, m)
        so = _smooth(occ, pa.nb, KERNEL)
        S = np.array([smooth_rate(counts(pa, pa.idx(shifted(ts, c.spans(b)[1], rng))), occ, so).ravel() for _ in range(n)])
        for r, p in zip(rows, post):
            p = p.ravel()
            u = np.isfinite(p) & np.isfinite(S[0])
            X, v = S[:, u], p[u]
            with np.errstate(all="ignore"):
                X = X - X.mean(1, keepdims=True)
                v = v - v.mean()
                q = X @ v / np.sqrt((X ** 2).sum(1) * (v ** 2).sum())
            r["sh_" + lab] = np.nanmean(q) if np.isfinite(q).any() else np.nan
            r["one_" + lab] = q[0]
    return pd.DataFrame(rows)


def shuffle_late(row, claim, k, idx, what, n=NSHUF):
    """Coherence or stability of the T30-T160 blocks, each shuffled within itself; rows are blocks."""
    c = Cell(row)
    rng = np.random.default_rng([seed(claim, k), idx])
    out = []
    for b in c.late:
        pa, m, ts, _ = c.epoch(("p", b))
        sp = c.spans(("p", b))[1]
        occ = occupancy(pa, m)
        if what == "stability":
            hv = halves(pa, m)
            cache = [(o := occupancy(pa, z), _smooth(o, pa.nb, KERNEL)) for z in hv]
        v = np.full(n, np.nan)
        if len(ts) > 1:
            for q in range(n):
                i = pa.idx(shifted(ts, sp, rng))
                v[q] = coherence(raw_rate(counts(pa, i), occ)) if what == "coherence" else stability(pa, *hv, i, cache)
        out.append(v)
    return np.array(out).reshape(-1, n)


# --- cross-correlograms ---------------------------------------------------------------------
def cross_session(rows):
    """Coherence (1-s window) and correlation with the first baseline block of the spike-triggered
    cross-correlation maps, within 30 cm, for every ordered pair of the cells given (one session)."""
    cs = [Cell(r) for r in rows]
    n = 14
    yy, xx = np.mgrid[-n:n + 1, -n:n + 1] * BIN
    disc = np.hypot(yy, xx) <= 30
    out = []
    for a, ca in enumerate(cs):
        for b, cb in enumerate(cs):
            if a == b:
                continue
            keys = [("b", i) for i in range(len(ca.blocks[0]))] + [("p", i) for i in ca.clock if 2 <= i < 16]
            keys += [("q", i) for i, (s, e) in enumerate(ca.blocks[1]) if s + e >= 2400 and e <= 9600.6]
            store = {}
            for key in keys:
                ph, sp = ca.spans(key)
                pa, t, u = ca.path[ph], ca.phase[ph]["spikes"], cb.phase[ph]["spikes"]
                x, y = np.nan_to_num(pa.x), np.nan_to_num(pa.y)
                for w in (1, 10, 60):
                    store[key, w] = (0, 0)
                for s, e in sp:
                    i, j = (pa.idx(z[(z >= s) & (z < e)]) for z in (t, u))
                    i, j = (np.sort(z[(z >= 0)]) for z in (i, j))
                    i, j = i[pa.good[i]], j[pa.good[j]]
                    stop = min(pa.n, int(round(e * FS)) - pa.k0)
                    for w in (1, 10, 60):
                        v = dynamic_map(i, j, x, y, pa.good, int(w * FS), n, 1 if w == 1 else 5, stop)
                        store[key, w] = tuple(o + z for o, z in zip(store[key, w], v))
            late = [("p", i) for i in ca.late]
            for w in (1, 10, 60):
                store["b20", w] = tuple(sum(store[k, w][z] for k in keys if k[0] == "b") for z in (0, 1))
                if late:
                    store["late", w] = tuple(sum(store[k, w][z] for k in late) for z in (0, 1))
            for key in keys + ["b20"] + (["late"] if late else []):
                r = dict(a=ca.row["name"], b=cb.row["name"], first=a < b, key=key if isinstance(key, str) else key[0],
                         k=-1 if isinstance(key, str) else key[1], start=ca.spans(key)[1][0][0] / 60, end=ca.spans(key)[1][-1][1] / 60,
                         minutes=sum(e - s for s, e in ca.spans(key)[1]) / 60)
                for w in (1, 10, 60):
                    for sm in (0, 1):
                        for nm in (0, 1):
                            f = lambda q: np.where(disc, dynamic_rate(*store[q, w], bool(sm), bool(nm)), np.nan)
                            M = f(key)
                            r[f"r{w}_{sm}{nm}"] = map_corr(f(("b", 0)), M)
                            if w == 1 and not sm:
                                r[f"coh_{nm}"] = coherence(M)
                out.append(r)
    return pd.DataFrame(out)


# --- down-sampling ------------------------------------------------------------------------------
def downsample(row, claim, k, idx, rates=(2, 1.5, 1, 0.5, 0.1)):
    """Grid score and mean vector length of random subsets of the spikes of each baseline block, with the
    spikes that pass the speed limits brought to each mean rate; a cell below a rate keeps all its spikes."""
    c = Cell(row)
    rng = np.random.default_rng([seed(claim, k), idx])
    out = []
    for b in range(len(c.blocks[0])):
        pa, m, ts, _ = c.epoch(("b", b))
        i = pa.idx(ts)
        i = i[i >= 0]
        i = i[pa.bin[i] >= 0]
        occ = occupancy(pa, m)
        A = Autocorr(occ > 0)
        T = (pa.good & m).sum() / FS
        for r in (np.inf,) + tuple(rates):
            want = int(round(r * T)) if np.isfinite(r) else len(i)
            j = np.sort(rng.choice(i, want, replace=False)) if want < len(i) else i
            ac = A(smooth_rate(counts(pa, j), occ))
            out.append(dict(cell=row["name"], block=b, rate=r, below=want > len(i), n=len(j),
                            grid=grid_score(ac, c.rmax)[0] if ac is not None else np.nan, mvl=tuning(pa, m, j)[0]))
    return pd.DataFrame(out)


# --- parallel ------------------------------------------------------------------------------------
def pmap(fn, args, workers=4):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(fn, *zip(*args, strict=True), chunksize=1))


# --- readings ----------------------------------------------------------------------------------------
class Values:
    """Per-cell values of a measure under the readings of claims B and C, from the rows `measure` returns."""

    def __init__(self, M):
        self.M = M.copy()
        self.M["mid"] = (self.M.start + self.M.end) / 2
        self.cells = list(dict.fromkeys(M.cell))

    def base(self, col, how="all"):
        """Baseline: "first" 10-min block, "two" the mean of the two blocks, "all" the whole 20 min (claims C)."""
        m = self.M
        if how == "all":
            return m[m.key == "b20"].set_index("cell")[col]
        b = m[m.key == "b"]
        return b[b.k == 0].set_index("cell")[col] if how == "first" else b[b.k <= 1].groupby("cell")[col].mean()

    def blocks(self, col, lo=30, hi=160, need=0, rule="clock"):
        """Blocks after infusion within lo-hi. "clock": the 10-min intervals of the clock. Blocks cut from the
        recordings' own starts: "inside" takes those that start and end within lo-hi (claims B), "mid" those whose
        middle is in lo-hi, "start" those that start in it."""
        m = self.M[self.M.key == ("p" if rule == "clock" else "q")]
        slot = m.k * 10
        k = {"clock": (slot >= lo) & (slot + 10 <= hi), "inside": (m.start >= lo - 0.01) & (m.end <= hi + 0.01),
             "mid": (m.mid >= lo) & (m.mid < hi), "start": (m.start >= lo - 0.01) & (m.start < hi - 0.01)}[rule]
        return m[k & (m.used >= need)][["cell", "k", "start", col]]

    def late(self, col, how="a", need=0):
        """T30-T160: (a) the mean of the blocks' values, (b) one value from all the data together (claims B), and
        "rec", as (a) on blocks cut from the recordings' own starts."""
        if how != "b":
            return self.blocks(col, need=need, rule="clock" if how == "a" else "inside").groupby("cell")[col].mean()
        m = self.M[(self.M.key == "late") & (self.M.used >= need)]
        return m.set_index("cell")[col]

    def bin(self, col, lo, hi, rule="clock", need=0):
        return self.blocks(col, lo, hi, need, rule).groupby("cell")[col].mean()

    def recovery(self, col, how="first"):
        m = self.M
        if how == "all":
            return m[m.key == "r20"].set_index("cell")[col]
        b = m[m.key == "r"]
        return b[b.k == 0].set_index("cell")[col] if how == "first" else b[b.k <= 1].groupby("cell")[col].mean()


def own_start(M, least=5.0, by=("cell",)):
    """The rows of `M` with the blocks cut from the recordings' own starts (key "q") in place of those cut at clock time
    (key "p"), each counted in the 10-min interval that holds its middle; of two in one interval the longer is kept. A block
    that ends after 160 min counts as later than T160. One that starts before 30 min with its middle after it belongs neither
    to T20-T30 nor to T30-T160, whose blocks start at T30 or later (claims B), and gets the interval number 2.5. Blocks
    shorter than `least` min are left out."""
    q = M[(M.key == "q") & (M.minutes >= least)].copy()
    q["k"] = np.where(q.end > 160.01, 16, ((q.start + q.end) / 20).astype(int))
    q["k"] = np.where((q.start < 29.99) & (q.k >= 3), 2.5, q.k)
    q = q.assign(key="p").sort_values("minutes", ascending=False, kind="stable").drop_duplicates([*by, "k"])
    return pd.concat([M[M.key != "p"], q.sort_index()], ignore_index=True)


def long_blocks(M, least):
    """The rows of `M` without the blocks cut at clock time that hold less than `least` min of recording."""
    return M[(M.key != "p") | (M.minutes >= least)].copy()


def sem(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    return x.std(ddof=1) / np.sqrt(len(x)) if len(x) > 1 else np.nan


def paired(a, b):
    """Paired two-tailed t-test over the cells with both values: t, p, degrees of freedom."""
    from scipy.stats import ttest_rel
    d = pd.concat([a, b], axis=1).dropna()
    if len(d) < 3:
        return np.nan, np.nan, len(d) - 1
    r = ttest_rel(d.iloc[:, 0], d.iloc[:, 1])
    return float(r.statistic), float(r.pvalue), len(d) - 1
