"""Loading and orientation measures for CRCNS lgn-1 (Scholl, Tan, Corey and Priebe 2013).

The data set is one zip, ``mouselgn.zip``, of 72 MATLAB files, one per mouse LGN
neuron. Each holds ``mlgn.spktimes``, an M x N x T array of 0 and 1 (M stimulus
conditions, N repeats, T milliseconds), and ``mlgn.stim``, one record per condition
(contrast, spatialfrequency, temporalfrequency, duration, pre, post, scanrate, ori,
muscimol). The zip is streamed from the public bucket and read in place.

Where each parameter comes from:

- Cycle average, first cycle removed, F0 and F1 from the Fourier transform of the
  cycle average, mean spontaneous activity subtracted, peak = F0 + F1: the paper,
  Materials and Methods, Analysis ("Spiking responses for each stimulus were
  cycled-averaged across trials after removing the first cycle ... Peak responses
  were defined as the sum of the mean and modulation (F0 + F1)"), as the claims file's
  opening comment gives it.
- F1 is the amplitude of the sinusoid at the temporal frequency (twice the modulus of
  the normalised Fourier coefficient), so that F0 + F1 is the peak of the fitted
  modulation: taken from the paper's naming of F0 + F1 as the "peak" response
  ("modulation amplitude (F1)", Methods, Analysis).
- Cycle-average bin: 1 ms, the data's resolution. A standard choice (claims file,
  reading C); it does not change F0 or F1 here, as F0 and F1 are computed from the
  1 ms trains directly.
- Analysis window: from the end of the first cycle to the last full cycle inside the
  stimulus duration. Taken from "after removing the first cycle"; dropping a partial
  last cycle is needed for a cycle average and is a standard choice.
- Spontaneous rate, reading (a): the mean rate of the blank condition (ori = -1,
  contrast 0) over the same window as the responses (Methods: "Spontaneous activity
  was measured with blank periods interleaved with drifting grating stimuli and
  lasting the same duration"); reading (b): the mean rate in the 250 ms pre-stimulus
  blanks of all trials (claims file, reading S).
- Negative peak responses kept, reading (a), or set to zero, reading (b) (claims
  file, reading N).
- OSI = |sum R exp(2 i theta)| / sum R over the 12 directions; orientation preference
  = arg(sum R exp(2 i theta)) / 2 (Methods; Results paragraph 2).
- Visual response criterion: one-way ANOVA of trial firing rates in the stimulus
  window across all 13 conditions including blank, alpha 0.05 (claims file, reading
  A; Methods cite Gao et al. 2010). Other readings the Methods' passage allows (blank
  against pooled or preferred-direction trials, other response measures) are in
  `response_anovas`.
- Bootstrap: trials of each condition resampled with replacement, 10,000 iterations
  (Methods, Statistics).
- Bootstrapped principal component analysis: cells resampled with replacement,
  10,000 iterations, the slope of the first principal axis of the two unscaled
  variables, reported as the mean and SD of the bootstrap slopes (claims file,
  mouse-v1-depth; Methods cite Sokal and Rohlf 1995).
- Gaussian fit: two Gaussians of one sigma, 180 degrees apart, free amplitudes, with
  or without a DC term (Methods, Analysis). Bounds (sigma 1 to 180 degrees,
  amplitudes not negative) are a choice made here; the notebook reports the fits
  that reach a bound.
"""

import hashlib
import io
import zipfile

import fsspec
import numpy as np
import scipy.io as sio
from scipy import optimize, stats

DATASET = "lgn-1"
VERSION = "unversioned"  # CRCNS data sets are not versioned; the zip's MD5 is checked instead
BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/lgn-1"
ZIP_URL = BUCKET + "/mouselgn.zip"
N_CELLS = 72
STIM_FIELDS = ["contrast", "spatialfrequency", "temporalfrequency", "duration", "pre",
               "post", "scanrate", "ori", "muscimol"]


def read_text(name):
    """A small text file of the data set (checksums.md5, filelist.txt)."""
    with fsspec.open(f"{BUCKET}/{name}", "rt") as f:
        return f.read()


def open_zip():
    """The zip, opened in place over range requests."""
    return zipfile.ZipFile(fsspec.open(ZIP_URL, block_size=2**20).open())


def zip_md5():
    """MD5 of the zip, streamed in memory (284 kB), to compare with checksums.md5."""
    with fsspec.open(ZIP_URL, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def load_cells(zf=None):
    """All 72 neurons: a list of dicts with the spike array and the stimulus table."""
    zf = zf or open_zip()
    cells = []
    for n in range(1, N_CELLS + 1):
        m = sio.loadmat(io.BytesIO(zf.read(f"mouselgn/mlgnori_{n:02d}.mat")), squeeze_me=True)
        g = m["mlgn"]
        spk = np.asarray(g["spktimes"].item())
        st = g["stim"].item()
        stim = {k: np.array([float(np.asarray(r[k])) for r in st]) for k in STIM_FIELDS}
        cells.append(dict(cell=n, spikes=spk, stim=stim))
    return cells


def cell_params(c):
    """Per-cell constants, checked to be the same in every condition."""
    st = c["stim"]
    out = {}
    for k in STIM_FIELDS:
        if k in ("contrast", "ori"):
            continue
        v = np.unique(st[k])
        assert len(v) == 1, (c["cell"], k, v)
        out[k] = float(v[0])
    out["contrasts"] = sorted(set(st["contrast"][st["ori"] >= 0]))
    return out


def windows(c):
    """Pre-stimulus window, stimulus window and analysis window (first cycle removed), in ms."""
    p = cell_params(c)
    pre = int(round(p["pre"] * 1000))
    dur = int(round(p["duration"] * 1000))
    period = int(round(1000 / p["temporalfrequency"]))
    k = dur // period - 1  # full cycles after the first
    return dict(pre=(0, pre), stim=(pre, pre + dur), ana=(pre + period, pre + period + k * period),
                period=period, ncycles=k)


def trial_coefficients(c):
    """Per condition and trial: mean rate (spk/s) and the complex F1 coefficient in the
    analysis window, scaled so that |mean over trials| is the F1 amplitude in spk/s;
    and the trial rates in the stimulus and pre-stimulus windows."""
    w = windows(c)
    s = c["spikes"].astype(float)
    a0, a1 = w["ana"]
    seg = s[:, :, a0:a1]
    L = a1 - a0
    t = np.arange(L)
    ker = np.exp(-2j * np.pi * t / w["period"])
    f0 = seg.sum(-1) * 1000.0 / L
    f1 = 2.0 * (seg * ker).sum(-1) * 1000.0 / L
    st0, st1 = w["stim"]
    p0, p1 = w["pre"]
    stim_rate = s[:, :, st0:st1].sum(-1) * 1000.0 / (st1 - st0)
    pre_rate = s[:, :, p0:p1].sum(-1) * 1000.0 / (p1 - p0)
    return dict(f0=f0, f1=f1, stim_rate=stim_rate, pre_rate=pre_rate)


def directions(c):
    """The grating conditions (ori >= 0) in order of direction, and the blank condition."""
    ori = c["stim"]["ori"]
    blank = np.where(ori < 0)[0]
    grat = np.where(ori >= 0)[0]
    grat = grat[np.argsort(ori[grat])]
    return ori[grat], grat, blank


def peak_responses(coef, grat, blank, spont="blank", clip=False, idx=None):
    """Peak response F0 - spontaneous + F1 per direction.

    idx: optional resampled trial indices, shape (..., M, N) into the trial axis, for a
    bootstrap; then the result has the leading shape of idx.
    """
    f0, f1, pre = coef["f0"], coef["f1"], coef["pre_rate"]
    if idx is not None:
        m = np.arange(f0.shape[0])[:, None]
        f0 = f0[m, idx]
        f1 = f1[m, idx]
        pre = pre[m, idx]
    F0 = f0.mean(-1)
    F1 = np.abs(f1.mean(-1))
    if spont == "blank":
        sp = F0[..., blank].mean(-1)
    elif spont == "pre":
        sp = pre.mean((-1, -2))
    elif spont == "none":
        sp = np.zeros(F0.shape[:-1])
    else:
        raise ValueError(spont)
    R = F0[..., grat] - sp[..., None] + F1[..., grat]
    if clip:
        R = np.maximum(R, 0)
    return R, F0[..., grat], F1[..., grat], sp


def osi(R, dirs):
    """OSI and the vector-average orientation preference (degrees, 0 to 180)."""
    z = (R * np.exp(2j * np.deg2rad(dirs))).sum(-1)
    with np.errstate(invalid="ignore", divide="ignore"):
        o = np.abs(z) / R.sum(-1)
    pref = (np.rad2deg(np.angle(z)) / 2) % 180
    return o, pref


def dsi(R, dirs, mode="max"):
    """DSI = (Rp - Rn)/(Rp + Rn). mode 'max': preferred direction = largest response;
    'vec': of the two directions nearest the vector-average orientation, the larger."""
    n = R.shape[-1]
    step = 360.0 / n
    if mode == "max":
        ip = np.argmax(R, -1)
    else:
        _, pref = osi(R, dirs)
        i1 = np.round(pref / step).astype(int) % n
        i2 = (i1 + n // 2) % n
        r1 = np.take_along_axis(R, np.asarray(i1)[..., None], -1)[..., 0]
        r2 = np.take_along_axis(R, np.asarray(i2)[..., None], -1)[..., 0]
        ip = np.where(r1 >= r2, i1, i2)
    inn = (ip + n // 2) % n
    rp = np.take_along_axis(R, np.asarray(ip)[..., None], -1)[..., 0]
    rn = np.take_along_axis(R, np.asarray(inn)[..., None], -1)[..., 0]
    with np.errstate(invalid="ignore", divide="ignore"):
        return (rp - rn) / (rp + rn), ip


def visual_anova(coef):
    """One-way ANOVA of trial rates in the stimulus window across all conditions."""
    groups = [coef["stim_rate"][m] for m in range(coef["stim_rate"].shape[0])]
    return stats.f_oneway(*groups).pvalue


def response_anovas(coef, grat, blank):
    """Readings of the visual response criterion ("an ANOVA between spontaneous firing
    rate during blank periods and visual stimuli", Methods, Analysis), each a p value.

    Response measure per trial: the rate over the whole stimulus window (`rate`), the
    rate in the analysis window (`f0`) or F0 + |F1| in the analysis window (`peak`).
    Design: all 13 conditions as groups (`all13`, the claims file's reading A), blank
    trials against the pooled grating trials (`pooled`), or blank trials against the
    trials of the direction with the largest mean response (`pref`). A last reading
    compares the pre-stimulus blanks with the stimulus window over the grating trials
    (`pre_vs_stim`). Only `all13` on `rate` is the claims file's; the others are run
    because the passage allows them.
    """
    b = blank[0]
    meas = {"rate": coef["stim_rate"], "f0": coef["f0"], "peak": coef["f0"] + np.abs(coef["f1"])}
    out = {}
    for k, x in meas.items():
        out[f"{k}_all13"] = stats.f_oneway(*[x[m] for m in range(x.shape[0])]).pvalue
        out[f"{k}_pooled"] = stats.f_oneway(x[b], x[grat].ravel()).pvalue
        ip = grat[np.argmax(x[grat].mean(1))]
        out[f"{k}_pref"] = stats.f_oneway(x[b], x[ip]).pvalue
    out["pre_vs_stim"] = stats.f_oneway(coef["pre_rate"][grat].ravel(), coef["stim_rate"][grat].ravel()).pvalue
    return out


def boot_indices(rng, n_cond, n_trials, n_boot=10000):
    """Trial indices resampled with replacement within each condition."""
    return rng.integers(0, n_trials, size=(n_boot, n_cond, n_trials))


def boot_pca_slope(x, y, rng, n_boot=10000):
    """Bootstrapped major-axis (first principal component) slope of y on x: cells
    resampled with replacement; returns the mean and SD of the bootstrap slopes and the
    slope on all cells."""
    x = np.asarray(x, float)
    y = np.asarray(y, float)

    def slope(xx, yy):
        xm = xx - xx.mean(-1, keepdims=True)
        ym = yy - yy.mean(-1, keepdims=True)
        sxx = (xm * xm).mean(-1)
        syy = (ym * ym).mean(-1)
        sxy = (xm * ym).mean(-1)
        # angle of the first eigenvector of [[sxx, sxy], [sxy, syy]]
        th = 0.5 * np.arctan2(2 * sxy, sxx - syy)
        return np.tan(th)

    idx = rng.integers(0, len(x), size=(n_boot, len(x)))
    b = slope(x[idx], y[idx])
    return float(np.mean(b)), float(np.std(b, ddof=1)), float(slope(x, y))


def _wrap(d):
    return (d + 180.0) % 360.0 - 180.0


def two_gauss(theta, a1, a2, sigma, pref, dc=0.0):
    """Two Gaussians of one sigma, the second 180 degrees from the first (Methods)."""
    g = lambda d: np.exp(-d ** 2 / (2 * sigma ** 2)) / np.sqrt(2 * np.pi * sigma ** 2)
    return a1 * g(_wrap(theta - pref)) + a2 * g(_wrap(theta - pref - 180.0)) + dc


def fit_two_gauss(R, dirs, dc=True, pref_free=True):
    """Least-squares fit; returns sigma, the fitted parameters, and whether sigma is at a bound."""
    ip = int(np.argmax(R))
    p0 = dirs[ip]
    amp = max(R.max() - R.min(), 1e-3) * np.sqrt(2 * np.pi) * 30
    s_lo, s_hi = 1.0, 180.0

    def f(theta, *p):
        a1, a2, s = p[:3]
        pref = p[3] if pref_free else p0
        d = p[-1] if dc else 0.0
        return two_gauss(theta, a1, a2, s, pref, d)

    x0 = [amp, amp / 2, 30.0]
    lo = [0, 0, s_lo]
    hi = [np.inf, np.inf, s_hi]
    if pref_free:
        x0.append(p0)
        lo.append(p0 - 180)
        hi.append(p0 + 180)
    if dc:
        x0.append(float(R.min()))
        lo.append(-np.inf)
        hi.append(np.inf)
    try:
        p, _ = optimize.curve_fit(f, dirs, R, p0=x0, bounds=(lo, hi), maxfev=20000)
    except RuntimeError:
        return np.nan, None, False
    s = p[2]
    return float(s), p, bool(s <= s_lo + 1e-3 or s >= s_hi - 1e-3)
