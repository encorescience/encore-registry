"""Loading and measures for Dryad n410t (Sandler et al. 2017): estimated CA3 to CA1 filters and gPDMs.

Where each parameter comes from ("claims file" is claims/sandler-2017.yaml; SM is the paper's supplement):

- BIN_S, 4 ms, and 75 bins of memory: Methods, Experimental procedures; SM, Laguerre Expansion Technique;
  and the dataset's README.
- ALPHA, 0.6: SM, Laguerre Expansion Technique. N_LAGUERRE, 6, is not in the paper. It is read from the files,
  whose filters have rank 6 and lie in the span of six Laguerre functions with alpha 0.6 (notebook, data check).
- THETA (4 to 7 Hz) and THETA_WIDE (4 to 9 Hz): claims file, Block T, detail T2.
- Theta power divided by total power is the base, unnormalised a reading: claims file, Block T, detail T1.
- N_FFT, 1024 (zero-padded): ASSUMPTION. The paper does not say how a filter's spectrum was computed. The 75 bin
  filter alone gives a grid of 3.33 Hz, which cannot show the frequencies the paper reads from its filter spectra
  (a resonance of 3.5 Hz and peaks at 8 to 9 Hz, Results, Systems analysis, paragraph 3; a trough at 8 Hz,
  Results, PDM analysis, paragraph 3), so its spectra had a finer grid. The notebook runs every length
  from 75 to 256, longer ones, and other tapers and estimators.
- Excitatory index: positive filter area over total filter area, Results, Systems analysis, paragraph 5.
- Mann-Whitney U test, Hodges-Lehmann shift, and the scale estimate as the antilog of the shift of the logs:
  SM, Statistical Analysis. The interval of the shift uses the usual normal approximation to the order statistics of the
  pairwise differences (a standard choice).
- dependent_p: a check that is not in the paper, whose test takes the filters as independent. It assumes that related
  filters are stored near each other. On random numbers related in blocks it corrects only in part, so its P values can
  still be too small (notebook, data check). It decides no outcome.
- gPDMs: singular vectors of the matrix of all filters, Methods, Principal dynamic modes.
"""

import hashlib
from math import comb
from pathlib import Path

import numpy as np
from scipy import io, signal, stats

DATASET_ID = "n410t"
VERSION = "21633"
FOLDER = Path("/tmp") / "dryad" / DATASET_ID / VERSION  # where the workflow stages the files (docs/archives/dryad.md)
MD5 = {"THC_Data.mat": "72e35463ee02a9da0eeda7c097fc78ed",
       "README_for_THC_Data.txt": "7d5e2ba3c45a4f515a245bde489c9a84"}

BIN_S = 0.004
ALPHA, N_LAGUERRE = 0.6, 6
THETA, THETA_WIDE = (4, 7), (4, 9)
N_FFT = 1024
KINDS = ("feedforward", "feedback")
CONDITIONS = ("control", "THC")


def read_bytes(name):
    """A file of the pinned version, checked against the MD5 in Dryad's file list."""
    data = (FOLDER / name).read_bytes()
    if hashlib.md5(data).hexdigest() != MD5[name]:
        raise ValueError(f"{name}: digest differs from the one Dryad lists")
    return data


def load():
    """{(kind, condition): bins x filters} and {kind: bins x 3 deposited modes, in the file's column order}."""
    from io import BytesIO
    mat = io.loadmat(BytesIO(read_bytes("THC_Data.mat")))
    kernels = {(k, c): mat[f"{c}_{k}_kernels"] for k in KINDS for c in CONDITIONS}
    return kernels, {k: mat[f"{k}_PDMs"] for k in KINDS}


def laguerre(n=N_LAGUERRE, alpha=ALPHA, bins=75):
    """Discrete Laguerre functions (bins x n)."""
    return np.array([[alpha ** ((t - j) / 2) * (1 - alpha) ** 0.5
                      * sum((-1) ** k * comb(t, k) * comb(j, k) * alpha ** (j - k) * (1 - alpha) ** k
                            for k in range(j + 1))
                      for j in range(n)] for t in range(bins)])


def outside_span(x, basis):
    """Fraction of the energy of the columns of x that lies outside the span of the basis."""
    q = np.linalg.qr(basis)[0]
    return max(0.0, 1 - ((q.T @ x) ** 2).sum() / (x ** 2).sum())


def spectrum(k, n=N_FFT, estimator="plain"):
    """Frequencies (Hz) and power spectrum of each column."""
    f = np.fft.rfftfreq(n, BIN_S)
    if estimator == "plain":
        return f, np.abs(np.fft.rfft(k, n, axis=0)) ** 2
    if estimator == "amplitude":
        return f, np.abs(np.fft.rfft(k, n, axis=0))
    if estimator == "mean removed":
        return f, np.abs(np.fft.rfft(k - k.mean(axis=0), n, axis=0)) ** 2
    if estimator == "hamming":
        return f, np.abs(np.fft.rfft(k * np.hamming(len(k))[:, None], n, axis=0)) ** 2
    if estimator == "welch, 16 bin segments":
        return signal.welch(k, 1 / BIN_S, "hamming", nperseg=16, noverlap=8, nfft=n, detrend=False, axis=0)
    if estimator == "multitaper, NW 4":
        tapers = signal.windows.dpss(len(k), 4, 7)
        return f, sum(np.abs(np.fft.rfft(k * w[:, None], n, axis=0)) ** 2 for w in tapers)
    raise ValueError(estimator)


def theta_power(k, band=THETA, normalise="total", n=N_FFT, estimator="plain"):
    f, p = spectrum(k, n, estimator)
    inside = p[(f >= band[0]) & (f <= band[1])].sum(axis=0)
    return inside / {"total": p.sum(axis=0), "peak": p.max(axis=0), "none": 1.0}[normalise]


def excitatory_index(k):
    return np.clip(k, 0, None).sum(axis=0) / np.abs(k).sum(axis=0)


def compare(control, thc, ratio=True):
    """Mann-Whitney P, Hodges-Lehmann shift (THC minus control) with 95% interval, and, for positive measures,
    the scale estimate minus 1 in %, with its interval."""
    def shift(a, b):
        d = np.sort(np.subtract.outer(b, a), axis=None)
        half = 1.96 * np.sqrt(len(a) * len(b) * (len(a) + len(b) + 1) / 12)
        lo = max(int(np.floor(len(d) / 2 - half)), 0)
        return np.median(d), d[lo], d[len(d) - 1 - lo]
    out = {"P": stats.mannwhitneyu(control, thc).pvalue}
    out["shift"], out["shift_lo"], out["shift_hi"] = shift(control, thc)
    if ratio and min(control.min(), thc.min()) > 0:
        out["ratio_%"], out["ratio_lo"], out["ratio_hi"] = (
            100 * (np.exp(v) - 1) for v in shift(np.log(control), np.log(thc)))
    return out


def dependent_p(control, thc, reach):
    """Two-sided normal P for the difference of mean ranks when filters up to `reach` columns apart, within a condition,
    may be correlated (Bartlett weights, Newey and West). Reach 0 takes them as independent."""
    ranks = stats.rankdata(np.r_[control, thc])
    parts = ranks[:len(control)], ranks[len(control):]
    var = 0
    for r in parts:
        d = r - r.mean()
        var += (d @ d + 2 * sum((1 - lag / (reach + 1)) * (d[lag:] @ d[:-lag]) for lag in range(1, reach + 1))) / len(d) ** 2
    return 2 * stats.norm.sf(abs(parts[1].mean() - parts[0].mean()) / np.sqrt(var))


def modes(x, unit=False):
    """Left singular vectors, and each one's fraction of the sum of squares. `unit` scales each filter first."""
    if unit:
        x = x / np.linalg.norm(x, axis=0)
    u, s, _ = np.linalg.svd(x, full_matrices=False)
    return u, s ** 2 / (s ** 2).sum()


def extrema(f, p, kind="peak"):
    """Frequencies of the local maxima (or minima, kind="trough") of a spectrum, end points left out."""
    return f[signal.find_peaks(p if kind == "peak" else -p)[0]]


def lobes(v):
    """Runs of one sign in a filter: (first bin, last bin, signed area), bins counted from 1."""
    edges = np.r_[0, np.flatnonzero(np.diff(np.sign(v)) != 0) + 1, len(v)]
    return [(a + 1, b, v[a:b].sum()) for a, b in zip(edges[:-1], edges[1:])]
