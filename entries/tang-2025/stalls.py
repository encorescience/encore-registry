"""Loading and measures for the capillary stall data of Tang, Kelley, Kureli et al. (2025).

Tang et al. (2025), J Cereb Blood Flow Metab, doi:10.1177/0271678x251353141.

Two sources are read, both streamed, nothing written to disk:

- Dandiset 001537 (`DANDISET_VERSION`): 12 NWB files, one per OCT and Bessel-2PM session pair,
  each holding the OCT angiogram time series (x, y, depth, 160 volumes), the Bessel-2PM angiogram
  time series (x, y, 700 frames) and, for most, a Gaussian-focus z-stack. It holds no stall
  annotations, capillary counts or capillary positions.
- The paper's repository, github.com/BUNPC/OCTBesselStalls at commit `GITHUB_COMMIT`, one zip
  (`OCT-Bessel-github.zip`, 165 kB) with the stall-o-grams of the 12 healthy datasets (OCT and
  Bessel-2PM), of the 8 stroke mice (5 timepoints each), per-dataset statistics files, and the
  MATLAB scripts that make the figures. The paper's data statement: "Data and code will be shared
  via GitHub at https://github.com/BUNPC".

Where the parameters come from:

- Frame periods, 7.5 s for OCT and 1.75 s for Bessel-2PM, 0.125 s (8 frames) and 35 frames per
  minute: the claims file header, from Figure2.m, Figure3.m and Figure4.m.
- A stall is a run of consecutive stalled frames in a capillary's row; its duration is its number of
  frames times the frame period (Figure4.m, calc_stats); a capillary's rate is its number of stalls
  divided by 20 min (Figure3.m), or by 10 min for the stroke recordings (Figure7.m).
- Bessel-2PM plasma-only stalls (code 2) are set to not stalled ("Capillaries which did not have
  RBCs for two or more frames were classified separately as plasma-only stalls and not included in
  further analyses", Methods, Two-photon bessel beam microscopy). The code then counts every other
  nonzero value as a stall (Figure3.m, `GTStallingMatrix > 0`), including the undocumented value 3
  of one capillary of Mouse001_1, while the statistics files that Figure2.m reads (`stallPts`)
  count only code 1. `bessel_stalls(code3=...)` gives both.
- Cumulative incidence in percent of the total capillaries (Methods, Statistical analyses, and
  equation (1)); OCT totals are the stalling capillaries divided by the incidence of each OCT
  statistics file, Bessel totals the `total` of each Bessel statistics file; stroke totals are the
  `ncapstot` table typed into Figure7.m.
- Fits: equation (3) and Supp. Eq. S1 with the start points, bounds and 1/variance weights of
  Figure2.m (claims file header); scipy's bounded least squares (`curve_fit`, trust region
  reflective) stands in for MATLAB's `fit`, a standard substitution. Goodness of fit is the squared
  correlation of the mean curve with the fit (Figure2.m).
- Histograms use MATLAB `hist` bin centres; a value on an edge falls in the lower bin, as `hist`
  shifts its edges by eps (claims file header). `hist_counts` implements this.
"""

from __future__ import annotations

import io
import re
import zipfile

import numpy as np
import requests
import scipy.io as sio
from scipy import optimize, stats

DANDISET_ID = "001537"
DANDISET_VERSION = "0.260921.1805"
GITHUB_REPO = "BUNPC/OCTBesselStalls"
GITHUB_COMMIT = "17dfa0461761fbbb435702885c007367780399c4"
GITHUB_ZIP_URL = (f"https://raw.githubusercontent.com/{GITHUB_REPO}/{GITHUB_COMMIT}/"
                  "OCT-Bessel-github.zip")

OCT_PERIOD_S = 7.5
BESSEL_PERIOD_S = 1.75
OCT_FRAMES, BESSEL_FRAMES, STROKE_FRAMES = 160, 700, 80
RECORDING_MIN = 20.0
STROKE_MIN = 10.0
HIGH_RATE, SLOW_RATE = 0.3, 0.1        # stalls/min, Figure4.m calc_stats
RATE_CENTRES = np.arange(0.025, 2.0, 0.05)       # Figure3.m
OCT_DUR_CENTRES = np.arange(3.75, 240, 7.5)      # Figure4.m
BESSEL_DUR_CENTRES = np.arange(0.875, 240, 1.75)
STROKE_RATE_CENTRES = np.arange(0.05, 2.0, 0.1)  # Figure7.m
STROKE_MICE = [f"Mouse{n:03d}" for n in range(8, 16)]
STROKE_TIMEPOINTS = ["BL", "D2", "W1", "W2", "W4"]
# Figure7.m, ncapstot: total capillaries, rows the mice above, columns the timepoints.
STROKE_TOTALS = np.array([[186, 119, 185, 216, 219], [214, 101, 223, 187, 198],
                          [221, 163, 190, 205, 170], [239, 207, 214, 220, 224],
                          [156, 223, 205, 230, 233], [203, 186, 161, 190, 194],
                          [130, 136, 141, 165, 167], [138, 101, 107, 176, 187]])
DOUBLE_START = [1, 10, 1, 90, 1]
DOUBLE_BOUNDS = ([0, 0, 0, 0, 0], [100, np.inf, 100, np.inf, 100])
SINGLE_START = [1, 10, 1]
SINGLE_BOUNDS = ([0, 0, 0], [100, np.inf, 100])


# ---------------------------------------------------------------- the paper's repository

def load_github():
    """Every .mat file and script of the repository zip, keyed by its path below the top folder."""
    r = requests.get(GITHUB_ZIP_URL, timeout=120)
    r.raise_for_status()
    out = {}
    with zipfile.ZipFile(io.BytesIO(r.content)) as z:
        for name in z.namelist():
            key = name.split("/", 1)[1] if "/" in name else name
            if name.endswith(".mat"):
                out[key] = sio.loadmat(io.BytesIO(z.read(name)))
            elif name.endswith((".m", ".txt")):
                out[key] = z.read(name).decode("utf-8", "replace")
    return out


def healthy_names(gh):
    """The 12 healthy dataset names (Mouse001_1 ...), in the order MATLAB's dir lists them."""
    return sorted(re.match(r"Data/OCT_Stallograms/(Mouse\d+_\d)_OCT\.mat", k).group(1)
                  for k in gh if re.match(r"Data/OCT_Stallograms/Mouse\d+_\d_OCT\.mat", k))


def oct_stallogram(gh, name):
    """Binary OCT stall-o-gram, stalling capillaries x 160 frames."""
    return gh[f"Data/OCT_Stallograms/{name}_OCT.mat"]["StallingMatrix"].astype(bool)


def bessel_raw(gh, name):
    return gh[f"Data/Bessel_Stallograms/{name}_Bessel.mat"]["GTStallingMatrix"]


def bessel_stalls(gh, name, code3=True, plasma=False):
    """Bessel-2PM stall-o-gram, all capillaries x 700 frames, as booleans.

    plasma=False sets plasma-only stalls (2) to not stalled (Methods). code3=True counts the
    undocumented value 3 as a stall, as Figure3.m and Figure4.m do; code3=False keeps only code 1,
    as the statistics files read by Figure2.m do.
    """
    g = bessel_raw(gh, name)
    s = g == 1
    if code3:
        s = s | (g == 3)
    if plasma:
        s = s | (g == 2)
    return s


def oct_total(gh, name):
    st = gh[f"Data/OCT_Bessel_Stats/{name}_OCT_Stats.mat"]
    return int(round(float(st["num_stall"].item()) / float(st["incid"].item()) * 100))


def bessel_total(gh, name):
    return int(gh[f"Data/OCT_Bessel_Stats/{name}_Bessel_Stats.mat"]["total"].item())


def stroke_stallogram(gh, mouse, tp):
    return gh[f"Data/Stroke_OCT_Stallograms/{mouse}_{tp}.mat"]["StallingMatrix"].astype(bool)


# ---------------------------------------------------------------- stall measures

def runs(row):
    """Start frame (0-based) and length in frames of each run of stalled frames in one row."""
    d = np.diff(np.concatenate([[0], row.astype(np.int8), [0]]))
    starts = np.flatnonzero(d == 1)
    ends = np.flatnonzero(d == -1)
    return starts, ends - starts


def stall_counts(mat):
    return np.array([len(runs(r)[0]) for r in mat])


def stalling_rows(mat):
    return mat[mat.any(axis=1)]


def remove_short(mat, min_frames):
    """Drop runs shorter than min_frames (Methods: stalls of fewer than 4 Bessel or 1 OCT frame)."""
    out = np.zeros_like(mat)
    for i, r in enumerate(mat):
        for s, n in zip(*runs(r)):
            if n >= min_frames:
                out[i, s:s + n] = True
    return out


def cumulative_incidence(mat, total):
    """Percent of all capillaries that have stalled at least once by each frame (equation (1))."""
    return 100.0 * np.cumsum(mat, axis=1).astype(bool).sum(axis=0) / total


def hist_counts(x, centres):
    """MATLAB hist with bin centres: edges halfway between centres, an edge value in the lower bin,
    values beyond the outer edges in the outer bins."""
    x = np.asarray(x, dtype=float)
    edges = (centres[:-1] + centres[1:]) / 2
    idx = np.searchsorted(edges + 1e-9 * np.maximum(1, np.abs(edges)), x, side="left")
    return np.bincount(np.clip(idx, 0, len(centres) - 1), minlength=len(centres))


# ---------------------------------------------------------------- fits

def double_exp(t, a_fast, tau_fast, a_slow, tau_slow, prev):
    return a_fast * (1 - np.exp(-t / tau_fast)) + a_slow * (1 - np.exp(-t / tau_slow)) + prev


def single_exp(t, a, tau, prev):
    return a * (1 - np.exp(-t / tau)) + prev


def fit_curve(t, y, model, sd=None):
    """Bounded least squares as Figure2.m; sd gives the 1/variance weights (sigma = sd).

    Returns the coefficients, their 95% confidence half-widths (as MATLAB's confint) and the
    fitted curve.
    """
    start, bounds = (DOUBLE_START, DOUBLE_BOUNDS) if model is double_exp else (SINGLE_START, SINGLE_BOUNDS)
    sigma = None
    if sd is not None:
        sigma = np.where(sd > 0, sd, np.min(sd[sd > 0]) if np.any(sd > 0) else 1.0)
    p, cov = optimize.curve_fit(model, t, y, p0=start, bounds=bounds, sigma=sigma,
                                absolute_sigma=False, maxfev=200000)
    dof = max(len(t) - len(p), 1)
    half = stats.t.ppf(0.975, dof) * np.sqrt(np.clip(np.diag(cov), 0, None))
    return p, half, model(t, *p)


def r_squared(y, yfit):
    return float(np.corrcoef(y, yfit)[0, 1] ** 2)


# ---------------------------------------------------------------- weighted log-rank

def weighted_logrank(t1, e1, t2, e2, weighting):
    """Two-sample weighted log-rank test (chi-square, 1 df).

    weighting: 'gehan' (Gehan-Breslow, weight n at risk), 'tarone' (sqrt n), 'fh10'
    (Fleming-Harrington rho = 1, gamma = 0, weight S(t-) of the pooled Kaplan-Meier), or 'logrank'.
    """
    t = np.concatenate([t1, t2])
    e = np.concatenate([e1, e2]).astype(bool)
    g = np.concatenate([np.zeros(len(t1)), np.ones(len(t2))])
    times = np.unique(t[e])
    num = var = 0.0
    surv = 1.0
    for tt in times:
        at_risk = t >= tt
        n = at_risk.sum()
        n1 = (at_risk & (g == 0)).sum()
        d = (e & (t == tt)).sum()
        d1 = (e & (t == tt) & (g == 0)).sum()
        w = {"gehan": n, "tarone": np.sqrt(n), "fh10": surv, "logrank": 1.0}[weighting]
        exp1 = d * n1 / n
        v = d * (n1 / n) * (1 - n1 / n) * (n - d) / max(n - 1, 1)
        num += w * (d1 - exp1)
        var += w * w * v
        surv *= 1 - d / n
    chi2 = num * num / var
    return float(chi2), float(stats.chi2.sf(chi2, 1))
