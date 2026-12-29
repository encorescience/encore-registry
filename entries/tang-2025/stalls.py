"""Loading and measures for the capillary stall data of Tang, Kelley, Kureli et al. (2025).

Tang et al. (2025), J Cereb Blood Flow Metab, doi:10.1177/0271678x251353141, on DANDI:001537.

Two sources are read, both streamed into memory and never written to disk:

- DANDI:001537 at the pinned version: one NWB file per healthy dataset (12), each holding the
  OCT angiogram time series (x, y, depth, 160 volumes), the Bessel-2PM angiogram time series
  (x, y, 700 frames) and, in 10 of 12, a Gaussian-focus 2PM z-stack. The files hold no stall
  annotations.
- The paper's GitHub repository BUNPC/OCTBesselStalls at commit `REPO_COMMIT`, whose only
  content is OCT-Bessel-github.zip: MATLAB scripts Figure2.m to Figure7.m and FigureSupp.m, the
  stall-o-grams of the 12 healthy datasets (OCT: stalling capillaries x 160 frames; Bessel-2PM:
  all capillaries x 700 frames, 0 not stalled, 1 stall, 2 plasma-only stall), per-dataset
  statistics, the stroke stall-o-grams (8 mice x 5 timepoints, 80 frames) and a 1-hour OCT
  stall-o-gram. The claims file names it as the data of every stall claim (`data: elsewhere`).

Where the parameters come from:

- Frame periods 7.5 s (OCT) and 1.75 s (Bessel-2PM): Figure2.m and Figure4.m (`tPerFrame`), as
  in the claims file's header. The NWB files give 0.1333 Hz and 0.57 Hz.
- A stall is a run of consecutive stalled frames; its duration is frames times the frame
  period; a capillary's rate is its number of stalls over the recording length (Figure3.m,
  Figure4.m `calc_stats`).
- Plasma-only stalls (code 2) are set to not stalled (Methods; Figure3.m). The undocumented code
  3 (one whole row of Mouse001_1) is set to not stalled as well, so that the stalling capillaries
  are the 320 of Figure 3(a) and of the repository's statistics files: an assumption, as the
  README defines only 0, 1 and 2; Figure3.m (`GTStallingMatrix > 0`) would count it as a stall
  (321 capillaries, Supp. Fig. S3). `CODE3_AS_STALL` switches the variant.
- OCT total capillaries per dataset: the OCT stall-o-grams hold only stalling capillaries, so
  the total is `num_stall / incid * 100` from the repository's OCT statistics file (Methods,
  "Total capillaries were counted"); Bessel-2PM total is the number of stall-o-gram rows.
- Exponential fits: equation (3) and Supp. Eq. S1 with the start points, bounds and 1/variance
  weights of Figure2.m (population standard deviation across datasets at each time point);
  goodness of fit is the squared correlation of the mean curve with the fit (Figure2.m).
- Histograms use MATLAB `hist` with bin centres, a value on an edge going to the lower bin
  (`mhist`), with the centres of Figure3.m, Figure4.m and Figure7.m.
- Weighted log-rank tests (Figure 7(a)) are written here; the weightings are the readings of
  the claim fig7a-stroke-incidence-differs.
"""

from __future__ import annotations

import io
import re
import zipfile

import h5py
import numpy as np
import remfile
import requests
import scipy.io as sio
from scipy import stats
from scipy.optimize import curve_fit

DANDISET_ID = "001537"
DANDISET_VERSION = "0.260921.1805"
REPO_COMMIT = "17dfa0461761fbbb435702885c007367780399c4"
REPO_ZIP = f"https://github.com/BUNPC/OCTBesselStalls/archive/{REPO_COMMIT}.zip"

OCT_DT = 7.5      # s per OCT volume (Figure2.m: 8 per min)
BESSEL_DT = 1.75  # s per Bessel-2PM frame (Figure2.m: 35 per min)
CODE3_AS_STALL = False

DOUBLE_START = [1, 10, 1, 90, 1]
DOUBLE_BOUNDS = ([0, 0, 0, 0, 0], [100, np.inf, 100, np.inf, 100])
SINGLE_START = [1, 10, 1]
SINGLE_BOUNDS = ([0, 0, 0], [100, np.inf, 100])

RATE_CENTRES = np.arange(0.025, 2.0, 0.05)     # Figure3.m, 0.025:0.05:2
OCT_DUR_CENTRES = np.arange(3.75, 240, 7.5)     # Figure4.m, 3.75:7.5:240
BESSEL_DUR_CENTRES = np.arange(0.875, 240, 1.75)  # Figure4.m, 0.875:1.75:240
STROKE_RATE_CENTRES = np.arange(0.05, 2.0, 0.1)  # Figure7.m, 0.05:0.1:2


# ---------------------------------------------------------------- the repository

def load_repository() -> dict[str, bytes]:
    """Every file of OCT-Bessel-github.zip at the pinned commit, by path, held in memory."""
    outer = zipfile.ZipFile(io.BytesIO(requests.get(REPO_ZIP, timeout=120).content))
    name = [n for n in outer.namelist() if n.endswith("OCT-Bessel-github.zip")][0]
    inner = zipfile.ZipFile(io.BytesIO(outer.read(name)))
    return {n.split("OCT-Bessel-github/", 1)[1]: inner.read(n)
            for n in inner.namelist() if not n.endswith("/")}


def mat(repo: dict[str, bytes], path: str) -> dict:
    return sio.loadmat(io.BytesIO(repo[path]))


def healthy_datasets(repo: dict[str, bytes]) -> dict[str, dict]:
    """The 12 healthy datasets by name (Mouse001_1 ...), with both stall-o-grams and totals.

    `bessel_raw` keeps the codes; `bessel` is the binary stall-o-gram of all capillaries with
    plasma-only stalls (and code 3, unless `CODE3_AS_STALL`) set to not stalled.
    """
    names = sorted(p.split("/")[-1][:10] for p in repo if p.startswith("Data/OCT_Stallograms/")
                   and p.endswith(".mat"))
    out = {}
    for n in names:
        oct_ = mat(repo, f"Data/OCT_Stallograms/{n}_OCT.mat")["StallingMatrix"].astype(bool)
        raw = mat(repo, f"Data/Bessel_Stallograms/{n}_Bessel.mat")["GTStallingMatrix"]
        st = mat(repo, f"Data/OCT_Bessel_Stats/{n}_OCT_Stats.mat")
        bst = mat(repo, f"Data/OCT_Bessel_Stats/{n}_Bessel_Stats.mat")
        out[n] = dict(oct=oct_, bessel_raw=raw, bessel=bessel_binary(raw),
                      oct_total=int(round(float(st["num_stall"].item()) / st["incid"].item() * 100)),
                      bessel_total=raw.shape[0], oct_stats=st, bessel_stats=bst)
    return out


def bessel_binary(raw: np.ndarray, plasma: bool = False, code3: bool | None = None) -> np.ndarray:
    code3 = CODE3_AS_STALL if code3 is None else code3
    keep = raw == 1
    if plasma:
        keep |= raw == 2
    if code3:
        keep |= raw == 3
    return keep


def stroke_datasets(repo: dict[str, bytes]) -> tuple[list[str], list[str], dict, np.ndarray]:
    """Stroke stall-o-grams by (mouse, timepoint), and the total capillaries typed in Figure7.m."""
    src = repo["Figure7.m"].decode()
    mice = re.findall(r"'(Mouse\d{3})'", src.split("mice = {", 1)[1].split("}", 1)[0])
    tps = re.findall(r"'(\w+)'", src.split("short_labels = {", 1)[1].split("}", 1)[0])
    block = src.split("ncapstot = [", 1)[1].split("];", 1)[0]
    ncapstot = np.array([[int(v) for v in row.split()] for row in block.split(";")])
    data = {(m, t): mat(repo, f"Data/Stroke_OCT_Stallograms/{m}_{t}.mat")["StallingMatrix"]
            .astype(bool) for m in mice for t in tps}
    return mice, tps, data, ncapstot


def one_hour(repo: dict[str, bytes]) -> tuple[np.ndarray, int]:
    """The 1-hour OCT stall-o-gram and the total capillaries FigureSupp.m divides by."""
    sm = mat(repo, "Data/Supplementary/Mouse002_1hr_OCT.mat")["StallingMatrix"].astype(bool)
    total = int(re.search(r"\) / (\d+) \* 100;", repo["FigureSupp.m"].decode()).group(1))
    return sm, total


# ---------------------------------------------------------------- stall measures

def runs(row: np.ndarray) -> list[tuple[int, int]]:
    """(first frame, length in frames) of each run of stalled frames in one capillary."""
    d = np.diff(np.concatenate([[0], row.astype(int), [0]]))
    starts, ends = np.where(d == 1)[0], np.where(d == -1)[0]
    return list(zip(starts, ends - starts))


def stall_counts(m: np.ndarray) -> np.ndarray:
    return np.array([len(runs(r)) for r in m])


def durations(m: np.ndarray, dt: float) -> np.ndarray:
    """Every stall's duration in seconds, capillary by capillary (calc_stats in Figure4.m)."""
    return np.array([n * dt for r in m for _, n in runs(r)], dtype=float)


def mean_durations(m: np.ndarray, dt: float) -> np.ndarray:
    """Each stalling capillary's mean stall duration in seconds."""
    return np.array([np.mean([n for _, n in runs(r)]) * dt for r in m if r.any()])


def drop_short(m: np.ndarray, min_frames: int) -> np.ndarray:
    """The stall-o-gram with stalls shorter than `min_frames` frames removed."""
    out = np.zeros_like(m, dtype=bool)
    for i, r in enumerate(m):
        for s, n in runs(r):
            if n >= min_frames:
                out[i, s:s + n] = True
    return out


def cum_incidence(m: np.ndarray, total: int) -> np.ndarray:
    """Percent of all capillaries that have stalled at least once by each frame."""
    return 100 * (np.cumsum(m, axis=1) > 0).sum(0) / total


def mhist(values, centres) -> np.ndarray:
    """MATLAB hist(values, centres): edges halfway between centres, an edge value goes below."""
    centres = np.asarray(centres, dtype=float)
    edges = (centres[:-1] + centres[1:]) / 2
    edges = edges + np.spacing(edges)
    idx = np.searchsorted(edges, np.asarray(values, dtype=float), side="left")
    return np.bincount(idx, minlength=len(centres)).astype(float)


def matlab_colon(a: float, d: float, b: float) -> np.ndarray:
    """MATLAB a:d:b, built from both ends as MATLAB's colon operator does, for checking `mhist`."""
    tol = 2.0 * np.finfo(float).eps * max(abs(a), abs(b))
    n = int(np.floor((b - a) / d + tol))
    c = a + n * d
    if abs(c - b) < tol:
        c = b
    v = np.zeros(n + 1)
    k = np.arange(n // 2 + 1)
    v[k] = a + k * d
    v[n - k] = c - k * d
    if n % 2 == 0:
        v[n // 2] = (a + c) / 2
    return v


def matlab_hist(values, centres) -> np.ndarray:
    """MATLAB hist(values, centres) as hist.m computes it: edges at centre plus half the bin
    width, each moved up by eps(edge), then histc (left edge included)."""
    x = np.asarray(centres, dtype=float)
    bw = np.append(np.diff(x), 0)
    xx = np.concatenate([[x[0] - bw[0] / 2], x + bw / 2])
    bins = xx + np.spacing(np.abs(xx))
    bins[0], bins[-1] = -np.inf, np.inf
    idx = np.searchsorted(bins, np.asarray(values, dtype=float), side="right") - 1
    return np.bincount(idx, minlength=len(x))[:len(x)].astype(float)


# ---------------------------------------------------------------- fits

def double_exp(x, a, b, c, d, e):
    return a * (1 - np.exp(-x / b)) + c * (1 - np.exp(-x / d)) + e


def single_exp(x, a, b, c):
    return a * (1 - np.exp(-x / b)) + c


def fit_curve(model: str, t: np.ndarray, curves: np.ndarray | None = None,
              y: np.ndarray | None = None, weighted: bool = True) -> dict:
    """Fit equation (3) ('double') or Supp. Eq. S1 ('single') as Figure2.m does.

    `curves` is datasets x time; the mean is fit with weights 1/std^2 (population std), so
    sigma = std. Time points with zero spread (which MATLAB would weight infinitely) are given
    the smallest non-zero spread; the number of such points is returned. Returns the
    coefficients, their standard errors and the squared correlation of curve and fit.
    """
    if curves is not None:
        y = curves.mean(0)
        sd = curves.std(0)
    f, p0, bounds = ((double_exp, DOUBLE_START, DOUBLE_BOUNDS) if model == "double"
                     else (single_exp, SINGLE_START, SINGLE_BOUNDS))
    sigma, nzero = None, 0
    if weighted and curves is not None:
        nzero = int((sd == 0).sum())
        sigma = np.where(sd > 0, sd, sd[sd > 0].min() if (sd > 0).any() else 1.0)
    p, cov = curve_fit(f, t, y, p0=p0, bounds=bounds, sigma=sigma, method="trf", maxfev=200000)
    yfit = f(t, *p)
    r2 = np.corrcoef(y, yfit)[0, 1] ** 2
    return dict(params=p, se=np.sqrt(np.diag(cov)), r2=r2, fit=yfit, zero_sd_points=nzero)


# ---------------------------------------------------------------- tests

def weighted_logrank(t1, e1, t2, e2, weighting: str) -> tuple[float, float]:
    """Two-sample weighted log-rank test; returns (chi-square, p).

    weighting: 'gehan' (Gehan-Breslow, w = number at risk), 'tarone' (Tarone-Ware, w =
    sqrt(number at risk)), 'fh10' (Fleming-Harrington rho = 1, gamma = 0, w = pooled
    Kaplan-Meier survival just before t), or 'logrank' (w = 1).
    """
    t = np.concatenate([t1, t2]).astype(float)
    e = np.concatenate([e1, e2]).astype(bool)
    g = np.concatenate([np.zeros(len(t1)), np.ones(len(t2))]).astype(bool)
    times = np.unique(t[e])
    num, var, surv = 0.0, 0.0, 1.0
    for tt in times:
        at_risk = t >= tt
        n, n1 = at_risk.sum(), (at_risk & ~g).sum()
        d = ((t == tt) & e).sum()
        d1 = ((t == tt) & e & ~g).sum()
        w = {"gehan": n, "tarone": np.sqrt(n), "fh10": surv, "logrank": 1.0}[weighting]
        num += w * (d1 - d * n1 / n)
        if n > 1:
            var += w ** 2 * d * (n1 / n) * (1 - n1 / n) * (n - d) / (n - 1)
        surv *= 1 - d / n
    chi2 = num ** 2 / var
    return chi2, stats.chi2.sf(chi2, 1)


def ttests(a: np.ndarray, b: np.ndarray, paired: bool) -> tuple[np.ndarray, np.ndarray]:
    """Per-column t-test of a against b (rows are datasets); (t, p), nan where both are constant."""
    with np.errstate(invalid="ignore", divide="ignore"):
        r = stats.ttest_rel(a, b, axis=0) if paired else stats.ttest_ind(a, b, axis=0)
    return np.asarray(r.statistic), np.asarray(r.pvalue)


# ---------------------------------------------------------------- DANDI

def asset_urls() -> dict[str, str]:
    """NWB identifier stem (Mouse001_1) -> (path, S3 URL) of every asset at the pinned version."""
    api = f"https://api.dandiarchive.org/api/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}"
    assets = requests.get(f"{api}/assets/?page_size=100", timeout=60).json()["results"]
    out = {}
    for a in assets:
        url = requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",
                            allow_redirects=True, timeout=60).url
        out[a["path"]] = url.split("?")[0]
    return dict(sorted(out.items()))


def open_nwb(url: str) -> h5py.File:
    return h5py.File(remfile.File(url), "r")


def module(f: h5py.File) -> h5py.Group:
    """The one processing module (its name differs between files)."""
    return f["processing"][list(f["processing"])[0]]


def bessel_binned(f: h5py.File, b: int = 4, rows: int = 64) -> np.ndarray:
    """Bessel-2PM stack (x, y, frames) averaged over b x b pixel blocks, read `rows` x at a time."""
    d = module(f)["bessel_angiogram/data"]
    nx, ny, nt = d.shape
    out = np.empty((nx // b, ny // b, nt), dtype=np.float32)
    for x0 in range(0, nx, rows):
        blk = d[x0:x0 + rows].astype(np.float32)
        out[x0 // b:(x0 + rows) // b] = blk.reshape(rows // b, b, ny // b, b, nt).mean((1, 3))
    return out


def lag_correlations(courses: np.ndarray, pixels: np.ndarray, lags) -> np.ndarray:
    """For each capillary time course and each circular lag, the largest |r| over all pixels.

    courses: capillaries x frames (binary); pixels: pixels x frames. Rows with no variance are
    dropped from both. Returns capillaries x lags.
    """
    p = pixels[pixels.std(1) > 0]
    p = (p - p.mean(1, keepdims=True)) / p.std(1, keepdims=True)
    c = courses[courses.std(1) > 0].astype(float)
    out = np.empty((len(c), len(lags)))
    for j, lag in enumerate(lags):
        cc = np.roll(c, lag, axis=1)
        cc = (cc - cc.mean(1, keepdims=True)) / cc.std(1, keepdims=True)
        out[:, j] = np.abs(cc @ p.T / c.shape[1]).max(1)
    return out
