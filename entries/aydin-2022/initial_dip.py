"""Loading ZENODO:5804933 (Aydin et al. 2022) and the measures of the paper.

Where each parameter comes from is said beside it. "Methods" is the Methods of doi:10.1073/pnas.2200205119;
"Fig1.m" and so on are the paper's scripts at https://github.com/alike-aydin/InitialDip_AydinEtAl, commit
d87d8258bce5defe98f3a2038b1ef0cb5e616522; "criterion" is the claim's criterion in claims/aydin-2022.yaml.

Layout of data.mat (seen in the file, and used so by the scripts): data.<session>.<type>.<condition>.<variable>,
a matrix whose first row is time (s), then one row per acquisition, then their mean, then their SD.
Types: Raw, Aligned, Interp (aligned and resampled), Delta (baseline subtracted), Relative (Delta over the
baseline), ZScore. Calcium onset is at 10 s.
"""
import functools
import io
import itertools
import struct
import time
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
from scipy.io import loadmat
from scipy.optimize import least_squares
from scipy.special import expit
from scipy.stats import rankdata

RECORD = "5804933"            # zenodo:5804933/5804933, DOI 10.5281/zenodo.5804933
KEY = "Data.zip"
MD5 = "6e208395e1357173ae5786863bfaaadb"      # of Data.zip, as the record lists it
URL = f"https://zenodo.org/api/records/{RECORD}/files/{KEY}/content"
PAPER_KEY = "aydin-2022"

# ---------------------------------------------------------------- reading


def _retry(request):
    for attempt in range(6):
        try:
            return request()
        except Exception as error:          # a dropped or throttled request; try again, more slowly
            last = error
            time.sleep(3 * (attempt + 1))
    raise last


def _range(span):
    return _retry(lambda: fsspec.filesystem("http").cat_file(URL, start=span[0], end=span[1]))


@functools.cache
def _directory():
    """The zip's list of files, read once."""
    def request():
        with fsspec.open(URL, block_size=2**20) as f:
            return {i.filename: i for i in zipfile.ZipFile(f).infolist()}
    return _retry(request)


def names():
    """Every file in the zip with its size."""
    return {n: i.file_size for n, i in _directory().items() if not i.is_dir()}


def read(name, workers=8, block=4 * 2**20):
    """One file of the zip, in memory, read in place with parallel range requests and checked against the zip's CRC-32."""
    info = _directory()[name]
    header = _range((info.header_offset, info.header_offset + 30))
    start = info.header_offset + 30 + sum(struct.unpack("<HH", header[26:30]))
    end = start + info.compress_size
    with ThreadPoolExecutor(workers) as pool:
        raw = b"".join(pool.map(_range, [(a, min(a + block, end)) for a in range(start, end, block)]))
    out = zlib.decompress(raw, -15) if info.compress_type == zipfile.ZIP_DEFLATED else raw
    if zlib.crc32(out) != info.CRC:
        raise OSError(f"CRC mismatch in {name}")
    return out


def tree(node):
    """A MATLAB struct as nested dicts."""
    if hasattr(node, "_fieldnames"):
        return {k: tree(getattr(node, k)) for k in node._fieldnames}
    return node


def load_mat(name):
    m = loadmat(io.BytesIO(read(name)), struct_as_record=False, squeeze_me=True)
    return {k: tree(v) for k, v in m.items() if not k.startswith("__")}


class Data:
    """data.mat, by session, type, condition and variable."""

    def __init__(self, sessions):
        self.s = sessions

    def matrix(self, session, kind, cond, var, lo=0.0, hi=29.0):
        """time, acquisitions; the scripts cut every trace to 0 to 29 s (Fig1.m to Fig4.m, xL)."""
        m = np.asarray(self.s[session][kind][cond][var], float)
        keep = (m[0] >= lo) & (m[0] <= hi)
        return m[0, keep], m[1:-2, keep]

    def average(self, sessions, kind, cond, var, **kw):
        """One mouse: the average trace of each session, then of the sessions (Fig2.m, exps)."""
        sessions = [sessions] if isinstance(sessions, str) else sessions
        out = []
        for s in sessions:
            t, m = self.matrix(s, kind, cond, var, **kw)
            out.append(m.mean(0))
        return t, np.mean(out, 0)

    def trials(self, sessions, kind, cond, var, **kw):
        """All acquisitions of one mouse (Fig2.m, all)."""
        sessions = [sessions] if isinstance(sessions, str) else sessions
        parts = [self.matrix(s, kind, cond, var, **kw) for s in sessions]
        return parts[0][0], np.vstack([p[1] for p in parts])

    def group(self, mice, kind, cond, var, **kw):
        """One average per mouse, stacked."""
        rows = [self.average(s, kind, cond, var, **kw) for s in mice.values()]
        return rows[0][0], np.array([r[1] for r in rows])


ET6, ET1, ET01 = "Oxygen_ET_1p5V_2sec", "Oxygen_ET_200mV_2sec", "Oxygen_ET_20mV_2sec"     # criterion header
NOOX6 = "NoOxy_ET_1p5V_2sec"

# The 14 mice and 17 sessions of Figures 1E, 2A (Fig1.m, Fig2.m)
MICE14 = {
    "M1393": ["M1393_021020"], "M1397": ["M1397_041120"], "M1509": ["M1509_261020"], "M1511": ["M1511_211020"],
    "M1514": ["M1514_051120", "M1514_191120"], "M1875": ["M1875_160221"], "M1512": ["M1512_281020"],
    "M1594": ["M1594_261120"], "M1804": ["M1804_080221"], "M1854": ["M1854_090321"], "M1951": ["M1951_180321"],
    "M1873": ["M1873_220321"], "M1952": ["M1952_240321", "M1952_310321"], "M1954": ["M1954_240321", "M1954_010421"]}
MICE_ET1 = {"M1393": ["M1393_021020"], "M1397": ["M1397_131020"], "M1509": ["M1509_261020"], "M1511": ["M1511_211020"]}
MICE_ET01 = {**MICE_ET1, "M1514": ["M1514_051120"], "M1875": ["M1875_160221"]}
DIP_MICE = ["M1512", "M1397", "M1594", "M1875", "M1854", "M1951", "M1873"]        # criterion of fig2b (Fig2.m, ss)
# SuppFig1.m, panels C and D, pO2 Inter RBC
MICE_INTER = {"M1393": ["M1393_021020"], "M1511": ["M1511_211020"], "M1512": ["M1512_281020"], "M1514": ["M1514_191120"],
              "M1804": ["M1804_080221"], "M1854": ["M1854_090321"], "M1873": ["M1873_220321"], "M1952": ["M1952_240321"],
              "M1954": ["M1954_240321", "M1954_010421"]}
NONSPECIFIC = ["M1951_110321", "M1873_080321", "M1854_160321", "M1952_070421"]     # Fig3.m
# Fig4.m: panels F and G, pO2 Mean; velocity and calcium lack M1875
PAIRED10 = {k: MICE14[k] for k in ["M1397", "M1514", "M1594", "M1804", "M1875", "M1854", "M1951", "M1873", "M1952", "M1954"]}
PAIRED9 = {k: v for k, v in PAIRED10.items() if k != "M1875"}
PAIRED_FLOW6 = {"M1514": MICE14["M1514"], "M1804": MICE14["M1804"], "M1854": MICE14["M1854"], "M1873": MICE14["M1873"],
                "M1952": ["M1952_240321"], "M1954": MICE14["M1954"]}

# ---------------------------------------------------------------- random numbers


def seeds(claim):
    """The claim's seed and the four further ones of the protocol."""
    s = zlib.crc32(f"{PAPER_KEY}/{claim}".encode())
    return [s, s + 1000, s + 2000, s + 3000, s + 4000]


# ---------------------------------------------------------------- the dip and its bootstrap test

DIP = (10.5, 11.5)         # s; Methods, Statistical Analysis
N_DRAW, N_BOOT = 40, 10_000  # Methods, Statistical Analysis


def dip_value(t, rows, inclusive=False):
    """Mean Z-score between 10.5 and 11.5 s (Methods). The ends are left out, as Fig2.m does (t > 10.5 & t < 11.5)."""
    w = (t >= DIP[0] - 1e-6) & (t <= DIP[1] + 1e-6) if inclusive else (t > DIP[0]) & (t < DIP[1])
    return float(np.mean(np.atleast_2d(rows)[:, w]))


def pooled_baseline(t, rows, step=None):
    """All baseline values before 10 s ("first 10 s prior to the odor", Methods). Stored traces start at 1 s."""
    rows = np.atleast_2d(rows)
    if step:                                                 # variant: one point per 250 ms
        grid = np.arange(t[0], 10 - 1e-9, step)
        return np.concatenate([np.interp(grid, t, r) for r in rows])
    return rows[:, t < 10].ravel()


def bootstrap(pool, seed):
    """Methods: 40 values drawn, averaged, 10,000 times. Drawn with replacement, as matrixBootstrap.m does."""
    return np.random.default_rng(seed).choice(pool, size=(N_BOOT, N_DRAW), replace=True).mean(1)


def bootstrap_code(t, rows, seed):
    """matrixBootstrap.m with Fig2.m's baseline (1 < t < 10): each average takes one value per time point, from a random row."""
    m = np.atleast_2d(rows)[:, (t > 1) & (t < 10)]
    pick = np.random.default_rng(seed).integers(m.shape[0], size=(N_BOOT, m.shape[1]))
    return m[pick, np.arange(m.shape[1])].mean(1)


def dip_test(dip, boot, tail=2.5):
    """Lower and upper limits of the CI, P (share of averages below the dip), and whether the dip is below the lower limit."""
    lo, hi = np.percentile(boot, [tail, 100 - tail])
    return {"dip": dip, "lo": lo, "hi": hi, "P": float(np.mean(boot < dip)), "significant": bool(dip < lo)}


def false_positives(n_rows, seed, runs=1000, draws=2000):
    """Share of runs in which each version of the test calls a dip in noise without one (a check that is not in the paper).

    Each row is white noise with one value per 250 ms (the paper's pO2 rate), upsampled linearly to the 100 ms steps of the traces
    and Z-scored on its baseline. The number of runs, 1000, and of averages, 2000, are standard choices.
    """
    rng = np.random.default_rng(seed)
    coarse, t = np.arange(1, 29.01, 0.25), np.arange(281) * 0.1 + 1
    left = np.clip(np.searchsorted(coarse, t) - 1, 0, len(coarse) - 2)
    f = (t - coarse[left]) / 0.25
    before, hit = t < 10 - 1e-9, np.zeros(3)
    window = (t > DIP[0] + 1e-9) & (t < DIP[1] - 1e-9)
    for _ in range(runs):
        x = rng.standard_normal((n_rows, len(coarse)))
        y = x[:, left] * (1 - f) + x[:, left + 1] * f
        y = (y - y[:, before].mean(1, keepdims=True)) / y[:, before].std(1, ddof=1, keepdims=True)
        dip, base = y[:, window].mean(), y[:, before]
        boots = (rng.choice(base.ravel(), (draws, N_DRAW)).mean(1), rng.choice(base.mean(0), (draws, N_DRAW)).mean(1),
                 base[rng.integers(n_rows, size=(draws, base.shape[1])), np.arange(base.shape[1])].mean(1))
        hit += [dip < np.percentile(b, 2.5) for b in boots]
    return dict(zip(("a: values of all averages", "b: values of the mean trace", "code bootstrap"), hit / runs))


# ---------------------------------------------------------------- onsets


def onset(t, y, window, base=(5, 10), prop=0.2, starts=1, seed=None):
    """Vascular onset (Methods, Vascular Onset Computation; getThreshold_fitSig.m), in s after 10 s.

    Fits a + b/(1 + exp((c - x)/d)) by least squares inside `window`, from the script's starting values, and returns
    the time where the fit has gone 20% of the way from its value at 0 to its upper limit. With starts > 1 it also tries
    other starting values (a check that is not in the paper) and keeps the best fit.
    """
    t, y = np.asarray(t, float), np.asarray(y, float)

    def first(v):
        i = np.flatnonzero(t > v)
        return i[0] if len(i) else len(t) - 1
    b0, b1, f0, f1 = first(base[0]), first(base[1]), first(window[0]), first(window[1])
    bsl, top = np.nanmean(y[b0:b1 + 1]), np.nanmax(y[f0:f1 + 1])
    tmax = t[np.flatnonzero(y == top)[0]]
    p0 = [[bsl, top, tmax - (tmax - base[1]) / 2, (top - bsl) / (tmax - base[1])]]
    if starts > 1:
        rng = np.random.default_rng(seed)
        p0 += [[bsl, top - bsl, c, d] for c, d in zip(rng.uniform(10, 15, starts - 1), rng.uniform(0.1, 1.5, starts - 1))]
    keep = (t >= window[0]) & (t <= window[1]) & np.isfinite(y)
    x, v = t[keep], y[keep]
    best = None
    for p in p0:
        try:
            r = least_squares(lambda q: q[0] + q[1] * expit((x - q[2]) / q[3]) - v, p, max_nfev=20000,
                              xtol=1e-10, ftol=1e-10, gtol=1e-10, x_scale=np.maximum(np.abs(p), 1e-3))
        except ValueError:
            continue
        if best is None or r.cost < best.cost * (1 - 1e-6):
            best = r
    a, b, c, d = best.x
    at0 = a + b * expit(-c / d)
    end = a + b * (1.0 if d > 0 else 0.0)
    target = at0 + prop * (end - at0)
    with np.errstate(all="ignore"):
        when = c - d * np.log(b / (target - a) - 1)
    r2 = 1 - 2 * best.cost / np.sum((v - v.mean()) ** 2)
    return {"onset": float(when) - 10, "r2": float(r2), "params": best.x, "ok": bool(best.success and np.isfinite(when))}


# ---------------------------------------------------------------- tests


def signed_rank(x, y, tail):
    """Exact Wilcoxon signed rank test as MATLAB's signrank does it for up to 15 pairs: zeros dropped, midranks.

    tail 'right' tests x > y, 'left' x < y, 'both' either.
    """
    d = np.asarray(x, float) - np.asarray(y, float)
    d = d[d != 0]
    ranks = rankdata(np.abs(np.round(d, 12)))
    w = ranks[d > 0].sum()
    all_w = np.array([np.dot(s, ranks) for s in itertools.product((0, 1), repeat=len(d))])
    right, left = np.mean(all_w >= w - 1e-9), np.mean(all_w <= w + 1e-9)
    return float({"right": right, "left": left, "both": min(1.0, 2 * min(left, right))}[tail])


# ---------------------------------------------------------------- hemoglobin

HILL_N, HILL_P50 = 2.59, 40.2     # Lyons et al. 2016 (the paper's ref. 38, doi:10.7554/eLife.12024), Materials and methods


def saturation(po2):
    """Hemoglobin saturation (%) by the Hill equation of ref. 38."""
    p = np.asarray(po2, float) ** HILL_N
    return 100 * p / (p + HILL_P50 ** HILL_N)


# ---------------------------------------------------------------- point-scan calcium (Figure 1C)


def point_scan_calcium(png, ini, shift, grid, of_maximum=False):
    """getCaFromPtScan.m and Fig1.m, panel C: the calcium trace of one point acquisition, normalized.

    The PNG is the raw photon signal: one row per excitation cycle, one column per sample.
    """
    import imagecodecs
    from scipy.interpolate import PchipInterpolator
    from scipy.signal import savgol_filter
    lines = [x for x in ini.decode("latin1").replace("\r", "\n").split("\n") if x]
    value = {x.split("=")[0].strip(): x.split("=")[1] for x in lines if "=" in x}
    dt = float(value["Number samples/decay"]) / (float(value["Rate (kHz)"]) * 1000) + float(value["Interpoints interval (ms)"]) / 1000
    f = imagecodecs.png_decode(png)[:, 6:35].mean(1)            # columns 7 to 35, the ON period
    t = np.arange(1, len(f) + 1) * dt
    size = round(30e-3 / dt)                                    # 30 ms chunks
    n = len(f) // size
    chunk, times = f[:n * size].reshape(n, size), t[:n * size].reshape(n, size)
    low, high = chunk.min(1, keepdims=True), chunk.max(1, keepdims=True)
    keep = chunk < (0.3 * high if of_maximum else low + 0.3 * (high - low))
    kept = int(keep.sum())
    if kept < 599:
        return None, kept / keep.size
    y = savgol_filter(chunk[keep], 599, 3)
    y = PchipInterpolator(times[keep] - shift, y)(grid)
    y = y - y[grid < 10].mean()
    return y / y.max(), kept / keep.size
