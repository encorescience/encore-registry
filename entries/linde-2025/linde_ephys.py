"""Load and measure the Neuropixels data of Linde et al. 2025, figshare 31245388 version 2.

The deposit holds, per recording, `*_npxResults.mat` (trial-averaged PETHs, AUCs and depths of the clusters),
`csdResponse_imec0.mat` (trial-averaged LFP and CSD) and `lfpData_taper_imec0.mat` (multitaper spectra). It
holds no spike times and no single trials. Files are streamed into memory; nothing is written to disk.

Sources of the parameters.
- "Methods": the preprint, doi:10.1101/2025.11.18.689032, Methods, Neuropixels recordings.
- "code": the authors' code, github.com/musall/dnmt1PV at commit 81fa37e, named by the version of record
  (doi:10.1038/s42003-026-11079-x) and naming this deposit in its README. Rules used: spontaneous rate as the
  mean of `baselineFR` and `optoBaselineFR`; single units ("sua") at all depths; units above the 99th
  percentile dropped; PV cells by laser-ramp AUC above 0.55; inhibited cells by ramp AUC below 0.45, change
  between -1 to -0.5 s and -0.5 to 0 s, kept between the 5th and 95th percentile; visual units not noise and
  shallower than 1,500 um; peak, latency and width for units with visual AUC above 0.6, 0 to 0.2 s, on 1-ms
  bins smoothed with `smooth(x, 10)`, values over 3 scaled MAD dropped; LFP and spectra over 0 to 1 mm.
  What the stored fields are, from the same code (`dependencies/`). `sensory.AUCs` compares spikes 0 to 35 ms after
  onset with the first 35 ms of the trial (pC_passiveFRcomparisonSOM_SM.m, `visRange`), but the
  stored values follow the response over 0 to 200 ms and not that window (electrophysiology.ipynb). `pulse.delays` is the median
  time of the spikes from -5 to 5 ms around the laser pulses (`pulseWindow`), so it is not a response latency. The
  spectra compare 1 s before with 1 s after onset (pC_checkVisualGamma_SM.m, `winSize`). The CSD is smoothed with a
  Gaussian of 0.08 mm (pC_SplineCSD.m), where the Methods say 0.1 mm.
- The test: the preprint's legends name a rank-sum test over neurons, which decides. The current code (LME_compare_groups.m,
  LME_compare.m) tests with a mixed model, `value ~ group + (1|animal)`; `compare` gives its p beside the other.
- PV cells of Figure 1b (assumption): the Methods ask for responses at under 2 ms to the pulses and a rise during the laser, with
  no test. The notebook uses a one-sided binomial test of the 2 ms after a pulse against the 5 ms before it, within 1,500 um.
- "assumption" is said where neither fixes a value.
"""
import hashlib
import io
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
import requests
import scipy.io
import scipy.stats as ss
from scipy.optimize import minimize_scalar

ARTICLE, VERSION = "31245388", 2
LFP_HZ, LFP_ONSET = 2500.0, 1250
PRE = slice(0, 1000)  # the 1 s before stimulus onset (Methods), PETHs of 1-ms bins from -1 to 1.5 s
LASER_BASE, LASER = slice(0, 500), slice(500, 2000)  # the laser starts at -0.5 s of the PETH clock (data check)


def listing(version=VERSION):
    a = requests.get(f"https://api.figshare.com/v2/articles/{ARTICLE}/versions/{version}", timeout=60).json()
    rows = [dict(folder=a["folder_structure"][str(f["id"])], name=f["name"], id=f["id"], size=f["size"], md5=f["computed_md5"])
            for f in a["files"]]
    return a, pd.DataFrame(rows).sort_values(["folder", "name"], ignore_index=True)


def read(row):
    with fsspec.open(f"https://ndownloader.figshare.com/files/{row.id}", block_size=2**20) as h:
        raw = h.read()
    assert hashlib.md5(raw).hexdigest() == row.md5, row.name
    return scipy.io.loadmat(io.BytesIO(raw), squeeze_me=True, struct_as_record=False, mat_dtype=True)


def load(files):
    """{recording: {kind: contents}}, and the genotype is the first part of the folder."""
    kinds = {"npxResults": "units", "waveMetrics": "waves", "csdResponse": "lfp", "lfpData": "spectra"}
    rows = list(files.itertuples())
    with ThreadPoolExecutor(8) as pool:
        contents = list(pool.map(read, rows))
    out = {}
    for r, c in zip(rows, contents):
        out.setdefault(r.folder, {})[next(v for k, v in kinds.items() if k in r.name)] = c
    return out


def genotype(recording):
    return "KO" if "DNMT1" in recording else "Ctrl"


def unit_table(recordings):
    """One row per cluster, and the stacked PETHs: laser alone, visual, laser with visual, laser pulses."""
    rows, P = [], {k: [] for k in ("laser", "visual", "laser_visual", "pulse", "tag")}
    for rec, r in recordings.items():
        if "units" not in r:
            continue
        n = r["units"]
        c, s, p, q = n["cluster"], n["sensory"], n["pulse"], n["ramp"]
        rows.append(pd.DataFrame(dict(rec=rec, animal=rec.rsplit("/", 1)[0], g=genotype(rec), depth=c.clustDepth,
                                      label=c.clusterLabels.astype(str), base=s.baselineFR, laser_base=s.optoBaselineFR,
                                      auc=s.AUCs, p=s.AUC_pVals, ramp_auc=q.AUCs, pulse_auc=p.AUCs, delay=p.delays)))
        for k, v in zip(P, (q.PSTH, s.PSTH, s.rampPSTH, p.PSTH, p.seqPSTH)):
            P[k].append(np.asarray(v, float))
    return pd.concat(rows, ignore_index=True), {k: np.concatenate(v) for k, v in P.items()}


def percentiles(v, lo, hi):
    """MATLAB's isoutlier(..., 'percentiles', [lo hi]), whose prctile is numpy's 'hazen'."""
    a, b = np.percentile(v, [lo, hi], method="hazen")
    return (v >= a) & (v <= b)


def mixed_p(x, group, animal):
    """p of the group in x ~ group + (1|animal), by maximum likelihood with n - 2 degrees of freedom (MATLAB's fitlme)."""
    n, D = len(x), np.column_stack([np.ones(len(x)), group])
    idx = [np.where(animal == a)[0] for a in np.unique(animal)]

    def fit(ratio):  # variance of the animals over that of the residuals; V^-1 = I - ratio / (1 + n_a ratio) within an animal
        A, b, yy, logdet = D.T @ D, D.T @ x, x @ x, 0.0
        for i in idx:
            f, d, t = ratio / (1 + len(i) * ratio), D[i].sum(0), x[i].sum()
            A, b, yy, logdet = A - f * np.outer(d, d), b - f * d * t, yy - f * t * t, logdet + np.log1p(len(i) * ratio)
        beta = np.linalg.solve(A, b)
        s2 = (yy - b @ beta) / n
        return n * np.log(s2) + logdet, beta, s2 * np.linalg.inv(A)

    grid = np.r_[0, np.logspace(-6, 3, 200)]
    j = int(np.argmin([fit(q)[0] for q in grid]))
    best = grid[j]
    if j:
        best = minimize_scalar(lambda q: fit(q)[0], bounds=(grid[j - 1], grid[min(j + 1, 200)]), method="bounded").x
    _, beta, cov = fit(best)
    return 2 * ss.t.sf(abs(beta[1]) / np.sqrt(cov[1, 1]), n - 2)


def compare(U, v, keep, trim=None, mad=False, digits=3):
    """Ctrl against KO by the rank-sum test (paper's legends), and by the code's mixed model. Returns the row of one reading."""
    v = np.asarray(v, float)
    out, animals = [], []
    for g in ("Ctrl", "KO"):
        m = np.asarray(keep) & (U.g == g).values & ~np.isnan(v)
        x, who = v[m], U.animal.values[m]
        ok = np.ones(len(x), bool)
        if trim:
            ok = percentiles(x, *trim)
        if mad:
            ok = np.abs(x - np.median(x)) <= 3 * 1.4826 * np.median(np.abs(x - np.median(x)))
        out.append(x[ok])
        animals.append(who[ok])
    a, b = out
    return {"n Ctrl": len(a), "n KO": len(b), "median Ctrl": round(np.median(a), digits), "median KO": round(np.median(b), digits),
            "p": float(f"{ss.ranksums(a, b)[1]:.2g}"),
            "mixed model p": float(f"{mixed_p(np.r_[a, b], np.repeat([0.0, 1.0], [len(a), len(b)]), np.concatenate(animals)):.2g}")}


def table(rows):
    print(pd.DataFrame(rows).T.to_string())


def smooth(y, span=10):
    """MATLAB's smooth: a centred moving average, an even span reduced by one, shorter at the ends."""
    half, n = (span - 1 if span % 2 == 0 else span) // 2, len(y)
    c = np.r_[0, np.cumsum(y)]
    k = np.minimum(half, np.minimum(np.arange(n), n - 1 - np.arange(n)))
    i = np.arange(n)
    return (c[i + k + 1] - c[i - k]) / (2 * k + 1)


def half_width(y, peak, bin_ms, interpolate=True):
    """Full width at half maximum around `peak`, in ms, searched over the whole trace y."""
    if y[peak] <= 0:
        return np.nan
    h, a, b = y[peak] / 2, peak, peak
    while a > 0 and y[a] > h:
        a -= 1
    while b < len(y) - 1 and y[b] > h:
        b += 1
    if not interpolate:
        return (b - a - 1) * bin_ms
    return ((b - 1 + (y[b - 1] - h) / (y[b - 1] - y[b])) - (a + (h - y[a]) / (y[a + 1] - y[a]))) * bin_ms


def first_crossing_width(y):
    """The width of the code's fwhm.m, bin 1 ms: from the first half-maximum crossing in the window, which need
    not belong to the peak, to the first crossing after the peak; missing when there is none."""
    y = y / y.max()
    above = y >= 0.5
    i = 1
    while above[i] == above[i - 1]:
        i += 1
    start = i - 1 + (0.5 - y[i - 1]) / (y[i] - y[i - 1])
    i = y.argmax() + 1
    while i < len(y) - 1 and above[i] == above[i - 1]:
        i += 1
    return np.nan if i == len(y) - 1 else i - 1 + (0.5 - y[i - 1]) / (y[i] - y[i - 1]) - start


def visual_peaks(visual, window_ms=200, both=False, bin_ms=10, interpolate=True):
    """Peak (Hz), latency (ms) and width (ms) of each unit's baseline-subtracted visual PETH (Methods: 10-ms bins)."""
    x = visual.reshape(len(visual), -1, bin_ms).mean(2) - visual[:, PRE].mean(1, keepdims=True)
    o, h, n = 1000 // bin_ms, 500 // bin_ms, window_ms // bin_ms
    if both:  # the mean of the two presentations, 0.5 s apart
        x = np.concatenate([x[:, :o], (x[:, o:o + h] + x[:, o + h:o + 2 * h]) / 2], 1)
    i = x[:, o:o + n].argmax(1)
    peak = x[np.arange(len(x)), o + i]
    return peak, (i + 0.5) * bin_ms, np.array([half_width(r, o + j, bin_ms, interpolate) for r, j in zip(x, i)])


def visual_peaks_code(visual, use, around_peak=False):
    """The same three measures as the authors' code takes them, for the units in `use`."""
    peak, late, width = (np.full(len(visual), np.nan) for _ in range(3))
    base = visual[:, PRE].mean(1)
    for i in np.where(use)[0]:
        y = visual[i, 1000:1200] - base[i]
        y[[0, -1]] = 0
        y = np.round(smooth(y), 9)  # so that rounding does not choose between equal maxima
        j = y.argmax()
        peak[i], late[i], width[i] = y[j], j + 0.5, half_width(y, j, 1) if around_peak else first_crossing_width(y)
    return peak, late, width


LFP_DEPTH = np.linspace(0, 1.5286432, 38)  # mm; normDepth of the files, 38 contacts for the LFP
CSD_DEPTH = np.linspace(0, 1.5286432, 201)
LFP_TIME = (np.arange(3750) - LFP_ONSET) / LFP_HZ


def lfp(recordings, key="lfpResp", scale=1000.0):
    """{recording: depth x time}, baseline-subtracted over the 0.5 s there is before onset; LFP in uV if the file is in mV."""
    out = {}
    for rec, r in recordings.items():
        if "lfp" in r:
            x = r["lfp"][key] * scale
            out[rec] = x - x[:, :LFP_ONSET].mean(1, keepdims=True)
    return out


def mean_sem(x, axis=0):
    x = np.asarray(x)
    return x.mean(axis), x.std(axis, ddof=1) / np.sqrt(x.shape[axis])


def spectra(recordings, rows=slice(0, 10)):
    """{recording: percent change by frequency}, averaged over the depth rows (0.1 mm each; 10 rows are 0 to 1 mm)."""
    return {rec: (100 * (r["spectra"]["allSpecs"][:, rows, 1] / r["spectra"]["allSpecs"][:, rows, 0] - 1)).mean(1)
            for rec, r in recordings.items() if "spectra" in r}
