"""Loading and measures for Zhang et al. (2022), figshare 21647423 version 1.

The archive is one zip with three MATLAB files (tables of class `table`), read here by range requests
into memory. Nothing is written to disk.

Where each parameter comes from is said at each function: the claims file (M1 to M10, which cite the
Methods), the code in the deposit (`Code/contest_v2_packed`, `Code/egoTEST_v2_packed`), an assumption,
or a standard choice.
"""
import io
import itertools
import os
import zipfile

import fsspec
import matio
import numpy as np
import pandas as pd
from scipy import stats

ARTICLE, VERSION = "21647423", "1"
FILE_ID = "38379827"                                   # Zhang et al Figshare data.zip
FILE_MD5 = "613746280be5ec4719a92aa90a28a660"          # computed_md5 in the file list
URL = f"https://ndownloader.figshare.com/files/{FILE_ID}"
DATA = "ForFigshare/Data/All_{}cells.mat"

# --- loading -----------------------------------------------------------------------------------------


def open_zip():
    return zipfile.ZipFile(fsspec.open(URL, block_size=2**22).open())


def _tables(archive, name):
    """The MATLAB tables of one file. matio reads from a path, so the bytes go to an anonymous in-memory file."""
    data = archive.read(DATA.format(name))
    fd = os.memfd_create(name)
    try:
        with os.fdopen(os.dup(fd), "wb") as f:
            f.write(data)
        return {k: v for k, v in matio.load_from_mat(f"/proc/self/fd/{fd}").items() if k.startswith("mdata")}
    finally:
        os.close(fd)


def load():
    """One row per cell and trial, for all 217 cells. `grp` is the file (HD, TD, BD), `exp` the experiment."""
    z = open_zip()
    hd = _tables(z, "HD")
    parts = [("TD", "4box", _tables(z, "TD")["mdata"]), ("BD", "2box", _tables(z, "BD")["mdata"]),
             ("HD", "4box", hd["mdata_4box"]), ("HD", "2box", hd["mdata_2box"])]
    out = []
    for grp, exp, d in parts:
        for c in ("rat", "part", "uci"):
            d[c] = d[c].map(lambda x: str(np.ravel(x)[0]))
        d["grp"], d["exp"] = grp, exp
        out.append(d)
    d = pd.concat(out, ignore_index=True)
    d["session"] = d.uci.str.split(".").str[:2].str.join(".")
    return d


def present(x):
    return isinstance(x, np.ndarray) and x.size > 0


# --- tuning curves -----------------------------------------------------------------------------------
# mapHD.m: 60 bins centred on linspace(0,359,60)+1 degrees, spikes over dwell time (50 Hz samples),
# smoothed with gausswin(5). The Methods say a boxcar of width 5 (M1).
CENTRES = np.linspace(0, 359, 60) + 1
THETA = np.deg2rad(CENTRES)
GAUSS = np.exp(-0.5 * (2.5 * np.arange(-2, 3) / 2) ** 2)
GAUSS /= GAUSS.sum()
BOX = np.ones(5) / 5


def smooth(x, w=GAUSS):
    return sum(np.roll(x, s, -1) * k for s, k in zip(range(-2, 3), w))


_G = np.fft.fft(np.roll(np.r_[GAUSS, np.zeros(55)], -2))


def unsmooth(curve):
    """The raw rate curve. The Gaussian kernel has no zero in its spectrum, so smoothing can be undone."""
    r = np.real(np.fft.ifft(np.fft.fft(curve) / _G))
    return np.where(np.abs(r) < 1e-9, 0, r)


def counts(dwell_smoothed, rate_smoothed, n_spikes):
    """Dwell samples n and spike counts c per bin, recovered from `compartment_hd_maps`.

    Row 1 is the dwell time smoothed by a 5-bin average, so n is known up to one constant for each of the
    five residue classes of bins. rate x dwell must be a whole number of spikes in every bin, and the counts
    must sum to the spikes in the compartment. Returns every solution (there should be one)."""
    s = np.round(dwell_smoothed * 5 / 0.02).astype(int)
    r = unsmooth(rate_smoothed)
    rel = np.zeros(60, int)
    offsets = []
    for q in range(5):
        j = q
        for _ in range(11):
            rel[(j + 5) % 60] = rel[j] + s[(j + 3) % 60] - s[(j + 2) % 60]
            j = (j + 5) % 60
        idx = np.arange(q, 60, 5)
        off = np.arange(-rel[idx].min(), -rel[idx].min() + s.max() + 1)
        c = (off[:, None] + rel[idx]) * 0.02 * r[idx]
        offsets.append(off[np.abs(c - np.round(c)).max(1) < 1e-6])
    need = s.sum() // 5 - rel.sum()
    found = []
    for o in itertools.product(*offsets):
        if sum(o) * 12 == need:
            n = rel + np.tile(o, 12)
            c = np.round(n * 0.02 * r).astype(int)
            if n.min() >= 0 and c.sum() == n_spikes:
                found.append((n, c))
    return found


def rate(c, n):
    return np.where(n > 0, c / np.maximum(n, 1) * 50.0, 0.0)


def autocorr(x):
    """Circular Pearson autocorrelogram (M2); index k is a shift of 6k degrees."""
    z = x - x.mean(-1, keepdims=True)
    a = np.real(np.fft.ifft(np.abs(np.fft.fft(z, axis=-1)) ** 2, axis=-1))
    return a / a[..., :1]


def crosscorr(x, y):
    """Circular Pearson cross-correlogram (M7): correlation of x(angle) with y(angle + 6k degrees)."""
    x, y = x - x.mean(-1, keepdims=True), y - y.mean(-1, keepdims=True)
    c = np.real(np.fft.ifft(np.conj(np.fft.fft(x, axis=-1)) * np.fft.fft(y, axis=-1), axis=-1))
    return c / np.sqrt((x**2).sum(-1) * (y**2).sum(-1))[..., None]


def bd_score(a):
    """M2: peak at 180 degrees minus the mean at +/-90 degrees."""
    return a[..., 30] - (a[..., 15] + a[..., 45]) / 2


TROUGHS = {"both": [7, 8, 22, 23, 37, 38, 52, 53], "near": [7, 22, 38, 53], "far": [8, 23, 37, 52],
           "code": [7, 22, 37, 52]}     # M2 readings (a), (b), (b) and the one in tuningscore.m


def td_score(a, troughs="code"):
    return a[..., [15, 30, 45]].mean(-1) - a[..., TROUGHS[troughs]].mean(-1)


def vector_length(c, n, fold=1, w=GAUSS):
    """Rayleigh vector length as mapHD.m computes it: the (multiplied) headings of the spikes are binned,
    divided by the dwell time of the original headings, smoothed, and the length of the resulting curve taken."""
    k = np.clip(np.round(((CENTRES * fold) % 360 - 1) / (359 / 59)), 0, 59).astype(int)
    folded = np.zeros(60)
    np.add.at(folded, k, c)
    r = smooth(rate(folded, n), w)
    return np.abs((r * np.exp(1j * THETA)).sum()) / r.sum()


def spike_vector_length(c, fold=1):
    """Rayleigh vector length as the Methods word it: the mean resultant of the spikes' headings (M3)."""
    return np.abs((c * np.exp(1j * fold * THETA)).sum()) / c.sum()


# --- the substitute for the shuffle --------------------------------------------------------------------
SEGMENT = 0.5      # seconds; assumption, set so that the 95% vector length matches the deposited `shuf_r`


def surrogate(n, times, speed, rng, segment=SEGMENT, size=100):
    """Spike counts per bin for spikes that ignore head direction, given the dwell samples n per bin.

    The paper shifts the spike train against the head direction (M4), and the deposit has no head direction
    samples. ASSUMPTION: here the real spike times are cut into segments, each segment gets a heading drawn from
    the real dwell distribution, and the heading turns through the segment at the trial's mean turning speed
    (`compartment_hdturn` over dwell). With segment=0 every spike gets its own heading (a Poisson null)."""
    p = n / n.sum()
    if not segment:
        return rng.multinomial(len(times), p, size=size)
    cum, out = np.cumsum(p), np.zeros((size, 60), int)
    for s in range(size):
        x = (times + rng.uniform(0, segment)) / segment
        q = np.floor(x).astype(int)
        q -= q.min()
        d = np.minimum(np.searchsorted(cum, rng.random(q.max() + 1)), 59)[q]
        sign = rng.choice([-1, 1], q.max() + 1)[q]
        j = (d + np.round(sign * speed * segment * (x % 1 - 0.5) / 6).astype(int)) % 60
        out[s] = np.bincount(np.where(n[j] > 0, j, d), minlength=60)
    return out


# --- statistics ----------------------------------------------------------------------------------------


def v_test(angles, mu):
    """CircStat circ_vtest (M9), angles and mu in degrees: V (= R cos(mean - mu)) and p."""
    a = np.deg2rad(np.asarray(angles, float))
    v = np.cos(a - np.deg2rad(mu)).sum()
    return v, stats.norm.sf(v * np.sqrt(2 / len(a)))


def rayleigh(angles, weights=None):
    """CircStat circ_rtest, angles in degrees: z, p and the mean resultant length."""
    w = np.ones(len(angles)) if weights is None else np.asarray(weights, float)
    n = w.sum()
    r = np.abs((w * np.exp(1j * np.deg2rad(angles))).sum()) / n
    R = n * r
    return R**2 / n, np.exp(np.sqrt(1 + 4 * n + 4 * (n**2 - R**2)) - (1 + 2 * n)), r


def circ_mean(angles):
    return np.rad2deg(np.angle(np.exp(1j * np.deg2rad(angles)).sum())) % 360


def welch_anova(*groups):
    n = np.array([len(g) for g in groups])
    m = np.array([np.mean(g) for g in groups])
    w = n / np.array([np.var(g, ddof=1) for g in groups])
    k, mw = len(n), (w * m).sum() / w.sum()
    lam = ((1 - w / w.sum()) ** 2 / (n - 1)).sum()
    f = (w * (m - mw) ** 2).sum() / (k - 1) / (1 + 2 * (k - 2) / (k**2 - 1) * lam)
    df2 = (k**2 - 1) / (3 * lam)
    return f, df2, stats.f.sf(f, k - 1, df2)


def games_howell(a, b, k=3):
    va, vb = np.var(a, ddof=1) / len(a), np.var(b, ddof=1) / len(b)
    df = (va + vb) ** 2 / (va**2 / (len(a) - 1) + vb**2 / (len(b) - 1))
    q = abs(np.mean(a) - np.mean(b)) / np.sqrt((va + vb) / 2)
    return stats.studentized_range.sf(q, k, df)


def isi_half_width(times, window=500.0, bandwidth=6.0):
    """Width (ms) at half of the maximum of the interspike interval density: Epanechnikov kernel, bandwidth 6 ms
    (Methods). MATLAB scales this kernel to unit variance, so it reaches 6*sqrt(5) ms. Grid step 0.5 ms, as in
    the deposited `isi_dist`. Returns the width and the later crossing (the latency)."""
    x = np.diff(times) * 1000
    grid = np.arange(0, window + 0.25, 0.5)
    h = np.histogram(x, np.append(grid - 0.25, window + 0.25))[0].astype(float)
    reach = bandwidth * np.sqrt(5)
    u = np.arange(-int(reach / 0.5), int(reach / 0.5) + 1) * 0.5 / reach
    f = np.convolve(h, 1 - u**2, "same") if len(h) >= len(u) else np.convolve(h, 1 - u**2)[len(u) // 2:][:len(h)]
    lo = hi = int(f.argmax())
    while lo > 0 and f[lo - 1] >= f.max() / 2:
        lo -= 1
    while hi < len(f) - 1 and f[hi + 1] >= f.max() / 2:
        hi += 1
    return grid[hi] - grid[lo], grid[hi]


def burst_index(times, ms, either=True):
    """Share of spikes with an interval of at most `ms` on either side, or share of such intervals."""
    d = np.diff(times) * 1000 <= ms
    if not either:
        return d.mean()
    s = np.zeros(len(d) + 1, bool)
    s[1:] |= d
    s[:-1] |= d
    return s.mean()


def half_height_width(curve, floor=0.0):
    """Width in degrees of the region around the peak that stays above half height, measured from `floor`."""
    k = int(curve.argmax())
    c = np.roll(curve, -k)
    h = floor + (c[0] - floor) / 2
    if (c >= h).all():
        return 360.0
    right = np.argmax(c < h)
    left = np.argmax(c[::-1] < h) + 1
    fr = (c[right - 1] - h) / (c[right - 1] - c[right])
    fl = (c[-left + 1] - h) / (c[-left + 1] - c[-left])
    return 6.0 * (right - 1 + fr + left - 1 + fl)
