"""Loading, HRV features and the classification pipeline for the SHAREE database.

Melillo, Izzo, Orrico, Scala, Attanasio, Mirra, De Luca & Pecchia (2015), PLoS ONE,
doi:10.1371/journal.pone.0118504, on PhysioNet shareedb version 1.0.0 (doi:10.13026/c2rc7c).

The database holds, for 139 patients, a nominal 24-h Holter ECG (three leads, 128 Hz, `.dat`
and `.hea`), the beats found by an automatic detector (`.qrs`, unaudited, every beat labelled
N), and one table of clinical values (`info.txt`). Nothing is written to disk: the files are
read from https://physionet.org/files/shareedb/1.0.0/ and checked against their SHA-256.

Where the parameters come from (claims file `claims/melillo-2015.yaml`, and the paper):

- RR series: beats detected on the ECG by gqrs, the WFDB open-source detector (claims file,
  "RR series", reading b), used for the main analysis. The paper's detector is "an open-source
  software for QRS detection [29]" (Methods, HRV processing). The beat annotations the dataset
  provides (reading a; the README says they come from the open-source wqrs detector) mark two
  or three beats per heartbeat in many records (notebook, data check), so they are run as a
  variant only.
- Ectopic and artefact intervals: not described by the paper. Standard choice (an assumption):
  an interval is kept when it lies between 0.3 and 2.0 s and within 20% of the median of the 11
  intervals around it; a 5-minute segment is usable when at least 95% of its intervals are kept.
- Daytime: 08:00 to 20:00 by the recording clock (claims file, "Daytime", a standard choice).
- One stationary 5-minute daytime segment chosen at random (Methods, HRV processing). The test of
  [30] is "based on time-frequency features of the surrogates"; it is named nowhere in the text
  supplied, and it is taken to be Borgnat et al. (2010), whose test this follows in a simple
  form (an assumption): the RR series resampled at 4 Hz, local spectra in 64-s Hann windows
  every 16 s, the distance of each local spectrum to the mean spectrum (symmetric
  Kullback-Leibler of the normalised spectra times one plus the log-spectral deviation), and
  the variance of these distances compared with 50 phase-randomised surrogates; the segment is
  stationary when its statistic is below the surrogates' 95th percentile.
- The 33 features: their list is the Figure 1 legend; definitions from Methods, HRV processing
  (HRVTi and TINN with 1/128 s bins; Lomb-Scargle PSD with VLF 0-0.04, LF 0.04-0.15, HF
  0.15-0.4 Hz) and S1 Appendix (ApEn and SampEn m = 2, r = 0.2 SDNN; CD with embedding
  dimension 10; DFA Alpha1 4-16 and Alpha2 16-64 beats; recurrence plot m = 10, r = sqrt(m)
  SDNN, REC, Lmax, Lmean, DET and ShanEn by its equations 1 to 3). Standard choices for what the
  paper leaves open (claims file, "Feature definitions"): TP is the power from 0 to 0.4 Hz; LF
  nu and HF nu are LF or HF over LF + HF; the PSD is scaled so that its integral equals the
  variance of the series (s^2); delay 1 in every embedding; CD by Grassberger-Procaccia,
  Euclidean distance, the slope of log C(r) against log r where C(r) lies between 0.005 and
  0.1; recurrence lines of at least 2 points, the main diagonal left out of the line measures;
  ShanEn as -sum p ln p (S1 prints no minus sign); DIV as 1/Lmax, the usual definition of
  divergence in recurrence quantification (Eckmann et al. 1987, Webber and Zbilut 1994).
- Hold-out: 60% training, 40% test, by class (claims file, opening comment: 10 + 73 training,
  7 + 49 test).
- SMOTE (S2 Appendix) with 5 neighbours (claims file, a standard choice), balancing the
  training set to 73 + 73.
- Chi-squared ranking and correlation-based subset selection (Methods, Statistical analysis,
  paragraph 3) as Weka computes them, which the claims file names as reading a: features
  discretised by the supervised MDL method of Fayyad and Irani, chi-squared of the discretised
  feature against the class, and for CFS symmetrical uncertainty with best-first forward search
  that stops after 5 expansions without improvement.
- Classifiers with the parameters of Tables 2 and 3, as scikit-learn equivalents of Weka's
  (claims file, "Software", reading b, since Weka is not used here): C4.5 as an entropy tree
  with Weka's pessimistic pruning at confidence factor CF and at least MI (weighted) instances
  per leaf (`C45`; Weka's subtree raising is not done); AdaBoostM1 as SAMME boosting of `C45`;
  RF with entropy splits, NT trees and NF features; SVM with an RBF kernel of the given gamma
  and C = 1, inputs scaled to [0, 1] (Weka's defaults); MLP with one hidden layer of
  (features + classes) / 2 sigmoid units, stochastic gradient descent with the given learning
  rate, momentum and epochs, inputs scaled to [-1, 1] (Weka's defaults); naive Bayes with
  normal densities.
"""

from __future__ import annotations

import hashlib
import io
import json
import time
import warnings
import zlib
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache

import fsspec
import numpy as np
import pandas as pd
import wfdb
from scipy import signal, stats
from scipy.interpolate import CubicSpline
from sklearn.base import BaseEstimator, ClassifierMixin, clone
from sklearn.ensemble import AdaBoostClassifier, RandomForestClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import MinMaxScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

PROJECT = "shareedb"
VERSION = "1.0.0"
DOI = "10.13026/c2rc7c"
PN_DIR = f"{PROJECT}/{VERSION}"
BASE_URL = f"https://physionet.org/files/{PROJECT}/{VERSION}/"
PAPER_KEY = "melillo-2015"

# SHA-256 of the files read whole, from the version's SHA256SUMS.txt (target list).
SHA256_SUMS_URL = BASE_URL + "SHA256SUMS.txt"

FS = 128                      # header: 128 samples per second
DAY_START_H, DAY_END_H = 8, 20  # daytime, claims file standard choice
SEGMENT_S = 300               # 5-minute segment (Methods, HRV processing)
RR_MIN, RR_MAX = 0.3, 2.0     # standard artefact limits, s (assumption)
RR_LOCAL_TOL = 0.2            # within 20% of the local median of 11 intervals (assumption)
MIN_KEPT = 0.95               # share of kept intervals for a usable segment (assumption)
RESAMPLE_HZ = 4.0             # for the stationarity test (standard choice)
N_SURROGATES = 50             # stationarity test (standard choice)
GRID_S = 600                  # candidate segments start every 10 minutes (standard choice)

FEATURES = ["AVNN", "SDNN", "RMSSD", "NN50", "pNN50", "HRVTi", "TINN",
            "VLF", "LF", "HF", "TP", "VLF%", "LF%", "HF%", "LFnu", "HFnu", "LF/HF",
            "VLFpeak", "LFpeak", "HFpeak",
            "SD1", "SD2", "ApEn", "SampEn", "CD", "Alpha1", "Alpha2",
            "REC", "Lmax", "Lmean", "DET", "ShanEn", "DIV"]

# The paper's subsets (Results, paragraph 2), in its order.
PAPER_CHI2 = ["CD", "SampEn", "SD2", "SDNN", "LF", "LFpeak", "HF", "HRVTi", "TP", "LF%"]
PAPER_CFS = ["HRVTi", "LF", "HF", "LF%", "LFpeak", "SD2", "SampEn", "CD"]
# Figure 1 legend order (RF importance, most important first).
PAPER_RF_ORDER = ["CD", "SampEn", "LFpeak", "SD2", "LF", "SDNN", "HF", "VLF%", "LF%", "HRVTi",
                  "HF%", "SD1", "TP", "DET", "LF/HF", "VLFpeak", "TINN", "NN50", "REC", "Lmean",
                  "ApEn", "HFpeak", "Alpha1", "RMSSD", "HFnu", "LFnu", "AVNN", "ShanEn", "DIV",
                  "VLF", "Alpha2", "Lmax", "pNN50"]

N_TEST_EVENTS, N_TEST_NONEVENTS = 7, 49   # claims file, from the Table 3 denominators


def claim_seed(claim_id: str) -> int:
    """The protocol's seed of a claim's generator."""
    return zlib.crc32(f"{PAPER_KEY}/{claim_id}".encode())


# ----------------------------------------------------------------------------- reading

@lru_cache(maxsize=1)
def checksums() -> dict:
    text = _fetch(SHA256_SUMS_URL).decode()
    out = {}
    for line in text.splitlines():
        if line.strip():
            digest, path = line.split(maxsplit=1)
            out[path.strip()] = digest
    return out


def _fetch(url: str) -> bytes:
    for attempt in range(6):
        try:
            with fsspec.open(url, block_size=2**20) as f:
                return f.read()
        except Exception as err:          # noqa: BLE001 - network errors of several kinds
            if attempt == 5:
                raise RuntimeError(f"could not read {url}: {err!r}") from None
            time.sleep(3 + 6 * attempt)


def read_bytes(path: str) -> bytes:
    """Read one file whole and check it against SHA256SUMS.txt. A failed request is tried
    again, up to five times, and then raised."""
    data = _fetch(BASE_URL + path)
    digest = hashlib.sha256(data).hexdigest()
    if digest != checksums()[path]:
        raise ValueError(f"SHA-256 of {path} is {digest}, the list gives {checksums()[path]}")
    return data


def records() -> list[str]:
    return read_bytes("RECORDS").decode().split()


def clinical() -> pd.DataFrame:
    """info.txt as a table. Its header names two columns SBP; the second holds the diastolic
    pressure (its legend lists DBP, and the values are lower), so the columns are named here."""
    raw = read_bytes("info.txt").decode("latin-1")
    lines = raw.splitlines()
    rows = [l.split("\t") for l in lines if l and l.split("\t")[0].isdigit()]
    header = lines[0].split("\t")
    df = pd.DataFrame(rows, columns=header[: len(rows[0])])
    df.columns = ["Record", "Gender", "Age", "Weight", "Height", "BSA", "BMI", "Smoker",
                  "SBP", "DBP", "IMT MAX", "LVMi", "EF", "Vascular event"]
    df["record"] = df["Record"].str.zfill(5)
    for c in ["Age", "Weight", "Height", "BSA", "BMI", "SBP", "DBP", "IMT MAX", "LVMi", "EF"]:
        df[c] = pd.to_numeric(df[c].replace({"n/a": np.nan, "nan": np.nan}), errors="coerce")
    df["female"] = df["Gender"].str.upper().eq("F")
    df["smoker"] = df["Smoker"].str.lower().eq("yes")
    df["event"] = ~df["Vascular event"].str.strip().str.lower().eq("none")
    return df


def stationarity_stat(t: np.ndarray, rr: np.ndarray, rng: np.random.Generator,
                      n_surr: int = N_SURROGATES) -> tuple[float, float]:
    """Test statistic and the surrogates' 95th percentile (see module docstring)."""
    tg = np.arange(t[0], t[-1], 1 / RESAMPLE_HZ)
    x = CubicSpline(t, rr)(tg)
    x = x - x.mean()
    nper, step = int(64 * RESAMPLE_HZ), int(16 * RESAMPLE_HZ)

    def theta(z):
        _, _, S = signal.spectrogram(z, fs=RESAMPLE_HZ, window="hann", nperseg=nper,
                                     noverlap=nper - step, detrend="constant", mode="psd")
        S = S[1:] + 1e-20                      # drop the DC bin
        Sm = S.mean(axis=1, keepdims=True)
        p, q = S / S.sum(axis=0), Sm / Sm.sum()
        kl = ((p - q) * np.log(p / q)).sum(axis=0)
        lsd = np.abs(np.log(S.sum(axis=0) / Sm.sum()))
        c = kl * (1 + lsd)
        return float(np.var(c))

    th0 = theta(x)
    X = np.fft.rfft(x)
    ths = []
    for _ in range(n_surr):
        ph = rng.uniform(0, 2 * np.pi, X.size)
        ph[0] = 0
        if x.size % 2 == 0:
            ph[-1] = 0
        ths.append(theta(np.fft.irfft(np.abs(X) * np.exp(1j * ph), n=x.size)))
    return th0, float(np.quantile(ths, 0.95))


# ----------------------------------------------------------------------------- features

def _embed(x, m):
    n = x.size - m + 1
    return np.stack([x[i:i + n] for i in range(m)], axis=1)


def _apen_sampen(x, m=2, r=None):
    r = 0.2 * np.std(x, ddof=1) if r is None else r
    def phi(mm):
        E = _embed(x, mm)
        D = np.max(np.abs(E[:, None, :] - E[None, :, :]), axis=2)
        return D
    D2, D3 = phi(m), phi(m + 1)
    C = (D2 <= r).mean(axis=1)
    C1 = (D3 <= r).mean(axis=1)
    apen = np.mean(np.log(C)) - np.mean(np.log(C1))
    n = x.size - m          # SampEn: templates of length m and m+1 over the same N - m vectors
    B = ((D2[:n, :n] <= r).sum() - n)
    A = ((D3[:n, :n] <= r).sum() - n)
    sampen = -np.log(A / B) if A > 0 and B > 0 else np.nan
    return float(apen), float(sampen)


def _corr_dim(x, m=10):
    E = _embed(x, m)
    d = np.sqrt(((E[:, None, :] - E[None, :, :]) ** 2).sum(axis=2))
    d = d[np.triu_indices(len(E), 1)]
    rs = np.logspace(np.log10(np.percentile(d, 0.1) + 1e-12), np.log10(d.max()), 60)
    C = np.array([(d < r).mean() for r in rs])
    sel = (C >= 0.005) & (C <= 0.1)
    if sel.sum() < 3:
        return np.nan
    return float(np.polyfit(np.log(rs[sel]), np.log(C[sel]), 1)[0])


def _dfa(x, lo, hi):
    y = np.cumsum(x - x.mean())
    ns = np.arange(lo, hi + 1)
    F = []
    for n in ns:
        k = y.size // n
        seg = y[: k * n].reshape(k, n)
        i = np.arange(n)
        coef = np.polyfit(i, seg.T, 1)
        fit = np.outer(coef[0], i) + coef[1][:, None]
        F.append(np.sqrt(np.mean((seg - fit) ** 2)))
    return float(np.polyfit(np.log(ns), np.log(F), 1)[0])


def _rqa(x, m=10):
    E = _embed(x, m)
    r = np.sqrt(m) * np.std(x, ddof=1)
    d = np.sqrt(((E[:, None, :] - E[None, :, :]) ** 2).sum(axis=2))
    R = d < r
    K = len(E)
    rec = R.sum() / K ** 2
    # diagonals above the main one as rows of a sheared matrix; R is symmetric, so the lines
    # below the main diagonal are the same and are counted twice
    i = np.arange(K)[:, None]
    k = np.arange(1, K)[None, :]
    j = i + k
    U = np.zeros((K - 1, K + 2), np.int8)
    U[:, 1:K + 1] = np.where(j < K, R[i, np.minimum(j, K - 1)], False).T
    dv = np.diff(U, axis=1)
    ls = (np.nonzero(dv == -1)[1] - np.nonzero(dv == 1)[1])
    ls = ls[ls >= 2]
    lengths = np.concatenate([ls, ls])
    lengths = np.asarray(lengths)
    off = R.sum() - K
    if lengths.size == 0:
        return rec, np.nan, np.nan, 0.0, np.nan, np.nan
    det = lengths.sum() / off
    vals, counts = np.unique(lengths, return_counts=True)
    p = counts / counts.sum()
    shan = float(-(p * np.log(p)).sum())
    lmax = float(lengths.max())
    return float(rec), lmax, float(lengths.mean()), float(det), shan, 1.0 / lmax


def _tinn(rr_s):
    """Baseline width (ms) of the triangle fitted by least squares to the 1/128 s histogram."""
    b = np.round(rr_s * 128).astype(int)
    lo, hi = b.min() - 1, b.max() + 1
    h = np.bincount(b - lo, minlength=hi - lo + 1).astype(float)
    X = int(np.argmax(h))
    D = h[X]
    idx = np.arange(h.size)
    best, bw = np.inf, np.nan
    for N in range(0, X):
        left = np.where((idx >= N) & (idx <= X), D * (idx - N) / max(X - N, 1), 0.0)
        for M in range(X + 1, h.size):
            right = np.where((idx >= X) & (idx <= M), D * (M - idx) / max(M - X, 1), 0.0)
            q = np.maximum(left, right)
            err = ((h - q) ** 2).sum()
            if err < best:
                best, bw = err, (M - N) / 128 * 1000
    return float(bw)


def _lomb(t, x):
    f = np.arange(0.001, 0.5 + 1e-9, 0.001)
    y = x - x.mean()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        p = signal.lombscargle(t, y, 2 * np.pi * f)
    fmax = min(0.5, 1 / (2 * np.mean(x)))
    scale = np.var(x) / (p[f <= fmax].sum() * 0.001)
    return f, p * scale


def hrv_features(t: np.ndarray, rr: np.ndarray) -> dict:
    """The 33 features of one segment (t: beat times in s, rr: kept intervals in s)."""
    ms = rr * 1000
    d = np.diff(ms)
    out = {"AVNN": ms.mean(), "SDNN": ms.std(ddof=1), "RMSSD": np.sqrt(np.mean(d ** 2)),
           "NN50": float((np.abs(d) > 50).sum()), "pNN50": 100 * float((np.abs(d) > 50).mean())}
    b = np.round(rr * 128).astype(int)
    out["HRVTi"] = rr.size / np.bincount(b).max()
    out["TINN"] = _tinn(rr)
    f, P = _lomb(t, rr)
    df = 0.001
    band = lambda lo, hi: (f > lo) & (f <= hi)
    vlf, lf, hf = band(0, 0.04), band(0.04, 0.15), band(0.15, 0.4)
    VLF, LF, HF = (P[m].sum() * df for m in (vlf, lf, hf))
    TP = VLF + LF + HF
    out.update({"VLF": VLF, "LF": LF, "HF": HF, "TP": TP, "VLF%": 100 * VLF / TP,
                "LF%": 100 * LF / TP, "HF%": 100 * HF / TP, "LFnu": 100 * LF / (LF + HF),
                "HFnu": 100 * HF / (LF + HF), "LF/HF": LF / HF,
                "VLFpeak": f[vlf][np.argmax(P[vlf])], "LFpeak": f[lf][np.argmax(P[lf])],
                "HFpeak": f[hf][np.argmax(P[hf])]})
    out["SD1"] = np.sqrt(np.var(d, ddof=1) / 2)
    out["SD2"] = np.sqrt(max(2 * np.var(ms, ddof=1) - np.var(d, ddof=1) / 2, 0))
    out["ApEn"], out["SampEn"] = _apen_sampen(rr)
    out["CD"] = _corr_dim(rr)
    out["Alpha1"], out["Alpha2"] = _dfa(rr, 4, 16), _dfa(rr, 16, 64)
    (out["REC"], out["Lmax"], out["Lmean"], out["DET"], out["ShanEn"], out["DIV"]) = _rqa(rr)
    return {k: float(out[k]) for k in FEATURES}


# ----------------------------------------------------------------------------- selection

def _entropy(counts):
    n = counts.sum()
    if n <= 0:
        return 0.0
    p = counts[counts > 0] / n
    return float(-(p * np.log2(p)).sum())


def mdl_cuts(x: np.ndarray, y: np.ndarray) -> list[float]:
    """Fayyad and Irani's supervised MDL discretisation (Weka's default), binary class."""
    order = np.argsort(x, kind="mergesort")
    xs, ys = x[order], y[order].astype(int)
    cuts: list[float] = []

    def split(lo, hi):
        xx, yy = xs[lo:hi], ys[lo:hi]
        n = hi - lo
        if n < 2:
            return
        total = np.bincount(yy, minlength=2).astype(float)
        ent = _entropy(total)
        cum = np.cumsum(np.eye(2)[yy], axis=0)
        best, bi = np.inf, None
        for i in range(1, n):
            if xx[i] == xx[i - 1]:
                continue
            l, r = cum[i - 1], total - cum[i - 1]
            e = (i * _entropy(l) + (n - i) * _entropy(r)) / n
            if e < best:
                best, bi = e, i
        if bi is None:
            return
        l, r = cum[bi - 1], total - cum[bi - 1]
        gain = ent - best
        k, k1, k2 = (total > 0).sum(), (l > 0).sum(), (r > 0).sum()
        delta = np.log2(3 ** k - 2) - (k * ent - k1 * _entropy(l) - k2 * _entropy(r))
        if gain > (np.log2(n - 1) + delta) / n:
            cuts.append((xx[bi - 1] + xx[bi]) / 2)
            split(lo, lo + bi)
            split(lo + bi, hi)

    split(0, len(xs))
    return sorted(cuts)


def discretise(X: np.ndarray, y: np.ndarray, how: str = "mdl", bins: int = 10) -> np.ndarray:
    out = np.zeros(X.shape, dtype=int)
    for j in range(X.shape[1]):
        if how == "mdl":
            cuts = mdl_cuts(X[:, j], y)
        else:
            cuts = np.unique(np.quantile(X[:, j], np.linspace(0, 1, bins + 1)[1:-1]))
        out[:, j] = np.searchsorted(cuts, X[:, j], side="right")
    return out


def chi2_scores(X: np.ndarray, y: np.ndarray, how: str = "mdl") -> np.ndarray:
    D = discretise(X, y, how)
    scores = []
    for j in range(D.shape[1]):
        tab = pd.crosstab(D[:, j], y).to_numpy()
        if tab.shape[0] < 2:
            scores.append(0.0)
            continue
        scores.append(float(stats.chi2_contingency(tab, correction=False)[0]))
    return np.asarray(scores)


def _su(a, b):
    """Symmetrical uncertainty of two discrete variables."""
    ha = _entropy(np.bincount(a).astype(float))
    hb = _entropy(np.bincount(b).astype(float))
    joint = np.unique(a * 1000 + b, return_counts=True)[1].astype(float)
    hab = _entropy(joint)
    return 0.0 if ha + hb == 0 else 2 * (ha + hb - hab) / (ha + hb)


def cfs_subset(X: np.ndarray, y: np.ndarray, max_stale: int = 5) -> list[int]:
    """Weka's CfsSubsetEval with BestFirst (forward, 5 non-improving expansions)."""
    D = discretise(X, y, "mdl")
    p = D.shape[1]
    rcf = np.array([_su(D[:, j], y) for j in range(p)])
    rff = np.zeros((p, p))
    for i in range(p):
        for j in range(i + 1, p):
            rff[i, j] = rff[j, i] = _su(D[:, i], D[:, j])

    def merit(s):
        s = list(s)
        if not s:
            return 0.0
        num = rcf[s].sum()
        den = len(s) + 2 * sum(rff[a, b] for i, a in enumerate(s) for b in s[i + 1:])
        return num / np.sqrt(den) if den > 0 else 0.0

    open_list = [(0.0, frozenset())]
    closed = set()
    best_s, best_m = frozenset(), 0.0
    stale = 0
    while open_list and stale < max_stale:
        open_list.sort(key=lambda z: -z[0])
        m, s = open_list.pop(0)
        closed.add(s)
        improved = False
        for j in range(p):
            if j in s:
                continue
            t = s | {j}
            if t in closed or any(t == o[1] for o in open_list):
                continue
            mt = merit(t)
            open_list.append((mt, t))
            if mt - best_m > 1e-5:
                best_s, best_m, improved = t, mt, True
        stale = 0 if improved else stale + 1
    return sorted(best_s, key=lambda j: -rcf[j])


# ----------------------------------------------------------------------------- classifiers

def _add_errs(N, e, CF):
    """Weka's Stats.addErrs: extra errors at the upper confidence limit CF."""
    if N <= 0:
        return 0.0
    if e < 1:
        base = N * (1 - CF ** (1 / N))
        if e == 0:
            return base
        return base + e * (_add_errs(N, 1, CF) - base)
    if e + 0.5 >= N:
        return max(N - e, 0.0)
    z = stats.norm.ppf(1 - CF)
    f = (e + 0.5) / N
    r = (f + z * z / (2 * N) + z * np.sqrt(f / N - f * f / N + z * z / (4 * N * N))) / (1 + z * z / N)
    return r * N - e


class C45(ClassifierMixin, BaseEstimator):
    """An entropy tree pruned as Weka's J48 does (collapse, then pessimistic subtree
    replacement at confidence factor CF), with at least MI weighted instances per leaf."""

    def __init__(self, CF=0.25, MI=2, random_state=None):
        self.CF, self.MI, self.random_state = CF, MI, random_state

    def fit(self, X, y, sample_weight=None):
        X, y = np.asarray(X, float), np.asarray(y)
        n = len(y)
        w = np.ones(n) if sample_weight is None else np.asarray(sample_weight, float)
        w = w / w.sum() * n
        self.classes_ = np.unique(y)
        self.tree_model_ = DecisionTreeClassifier(
            criterion="entropy", min_weight_fraction_leaf=min(self.MI / n, 0.5),
            random_state=self.random_state).fit(X, y, sample_weight=w)
        T = self.tree_model_.tree_
        N = T.weighted_n_node_samples
        counts = T.value[:, 0, :] * N[:, None] if T.value[:, 0, :].max() <= 1 + 1e-9 else T.value[:, 0, :]
        e_leaf = N - counts.max(axis=1)
        collapsed = np.zeros(T.node_count, bool)
        est = np.zeros(T.node_count)
        train_err = np.zeros(T.node_count)

        def visit(i):
            l, r = T.children_left[i], T.children_right[i]
            if l == -1:
                est[i] = e_leaf[i] + _add_errs(N[i], e_leaf[i], self.CF)
                train_err[i] = e_leaf[i]
                return
            visit(l)
            visit(r)
            train_err[i] = train_err[l] + train_err[r]
            leaf_est = e_leaf[i] + _add_errs(N[i], e_leaf[i], self.CF)
            if train_err[i] >= e_leaf[i] - 1e-3 or leaf_est <= est[l] + est[r] + 0.1:
                collapsed[i] = True
                est[i] = leaf_est
                train_err[i] = e_leaf[i]
            else:
                est[i] = est[l] + est[r]

        visit(0)
        self.collapsed_ = collapsed
        self.terminal_ = collapsed | (T.children_left == -1)
        self.proba_ = counts / np.maximum(counts.sum(axis=1, keepdims=True), 1e-12)
        return self

    def _terminal_nodes(self, X):
        T = self.tree_model_.tree_
        top = np.full(T.node_count, -1)
        for i in range(T.node_count):           # parents come before children in sklearn's order
            if top[i] == -1 and self.terminal_[i]:
                top[i] = i
            for c in (T.children_left[i], T.children_right[i]):
                if c != -1:
                    top[c] = top[i]
        return top[self.tree_model_.apply(np.asarray(X, float))]

    def predict_proba(self, X):
        return self.proba_[self._terminal_nodes(X)]

    def predict(self, X):
        return self.classes_[np.argmax(self.predict_proba(X), axis=1)]

    def rules(self, names):
        """The pruned tree as nested tuples: (feature, threshold, left, right) or a leaf
        (class, share of high risk, weighted n)."""
        T = self.tree_model_.tree_

        def node(i):
            if self.terminal_[i]:
                return ("leaf", int(self.classes_[np.argmax(self.proba_[i])]),
                        float(self.proba_[i][-1]), float(T.weighted_n_node_samples[i]))
            return (names[T.feature[i]], float(T.threshold[i]), node(T.children_left[i]),
                    node(T.children_right[i]))
        return node(0)


class WekaMLP(ClassifierMixin, BaseEstimator):
    """A multilayer perceptron trained as Weka's MultilayerPerceptron is: one hidden layer of
    sigmoid units, one sigmoid output per class, weights drawn from U(-0.05, 0.05), and
    backpropagation after each instance with learning rate and momentum, over the instances
    in one random order, for a fixed number of epochs."""

    def __init__(self, hidden=5, LR=0.3, M=0.2, NE=500, random_state=None):
        self.hidden, self.LR, self.M, self.NE, self.random_state = hidden, LR, M, NE, random_state

    def fit(self, X, y):
        X, y = np.asarray(X, float), np.asarray(y)
        self.classes_ = np.unique(y)
        rng = np.random.default_rng(self.random_state)
        T = (y[:, None] == self.classes_[None, :]).astype(float)
        n, p = X.shape
        k = len(self.classes_)
        W1 = rng.uniform(-0.05, 0.05, (p + 1, self.hidden))
        W2 = rng.uniform(-0.05, 0.05, (self.hidden + 1, k))
        d1, d2 = np.zeros_like(W1), np.zeros_like(W2)
        Xb = np.hstack([X, np.ones((n, 1))])
        order = rng.permutation(n)
        lr, mom = self.LR, self.M
        for _ in range(self.NE):
            for i in order:
                x = Xb[i]
                h = 1 / (1 + np.exp(-(x @ W1)))
                hb = np.append(h, 1.0)
                o = 1 / (1 + np.exp(-(hb @ W2)))
                do = (T[i] - o) * o * (1 - o)
                dh = (W2[:-1] @ do) * h * (1 - h)
                d2 = lr * np.outer(hb, do) + mom * d2
                d1 = lr * np.outer(x, dh) + mom * d1
                W2 += d2
                W1 += d1
        self.W1_, self.W2_ = W1, W2
        return self

    def predict_proba(self, X):
        X = np.asarray(X, float)
        h = 1 / (1 + np.exp(-(np.hstack([X, np.ones((len(X), 1))]) @ self.W1_)))
        o = 1 / (1 + np.exp(-(np.hstack([h, np.ones((len(X), 1))]) @ self.W2_)))
        return o / o.sum(axis=1, keepdims=True)

    def predict(self, X):
        return self.classes_[np.argmax(self.predict_proba(X), axis=1)]


def build(spec: dict, n_features: int, seed: int):
    kind = spec["clf"]
    if kind == "NB":
        return GaussianNB()
    if kind == "C4.5":
        return C45(CF=spec["CF"], MI=spec["MI"], random_state=seed)
    if kind == "AB":
        return AdaBoostClassifier(C45(CF=spec["CF"], MI=spec["MI"], random_state=seed),
                                  n_estimators=spec["NI"], random_state=seed)
    if kind == "RF":
        return RandomForestClassifier(n_estimators=spec["NT"], max_features=min(spec["NF"], n_features),
                                      criterion="entropy", random_state=seed, n_jobs=1)
    if kind == "SVM":
        return make_pipeline(MinMaxScaler(), SVC(kernel="rbf", gamma=spec["G"], C=1.0))
    if kind == "MLP":
        hidden = max(1, (n_features + 2) // 2)
        return make_pipeline(MinMaxScaler((-1, 1)), WekaMLP(
            hidden=hidden, LR=spec["LR"], M=spec["M"], NE=spec["NE"], random_state=seed))
    raise ValueError(kind)


# Table 2: the parameters printed for each classifier and feature set.
TABLE2 = {
    ("AB", "all"): {"clf": "AB", "NI": 220, "CF": 0.5, "MI": 20},
    ("AB", "cfs"): {"clf": "AB", "NI": 20, "CF": 0.3, "MI": 10},
    ("AB", "chi2"): {"clf": "AB", "NI": 120, "CF": 0.45, "MI": 10},
    ("C4.5", "all"): {"clf": "C4.5", "CF": 0.3, "MI": 5},
    ("C4.5", "cfs"): {"clf": "C4.5", "CF": 0.3, "MI": 5},
    ("C4.5", "chi2"): {"clf": "C4.5", "CF": 0.1, "MI": 5},
    ("MLP", "all"): {"clf": "MLP", "LR": 0.3, "M": 0.6, "NE": 200},
    ("MLP", "cfs"): {"clf": "MLP", "LR": 0.6, "M": 0.4, "NE": 200},
    ("MLP", "chi2"): {"clf": "MLP", "LR": 0.3, "M": 0.2, "NE": 1800},
    ("NB", "all"): {"clf": "NB"}, ("NB", "cfs"): {"clf": "NB"}, ("NB", "chi2"): {"clf": "NB"},
    ("RF", "all"): {"clf": "RF", "NT": 300, "NF": 5},
    ("RF", "cfs"): {"clf": "RF", "NT": 20, "NF": 5},
    ("RF", "chi2"): {"clf": "RF", "NT": 400, "NF": 4},
    ("SVM", "all"): {"clf": "SVM", "G": 1.4},
    ("SVM", "cfs"): {"clf": "SVM", "G": 2.3},
    ("SVM", "chi2"): {"clf": "SVM", "G": 1.6},
}
# Table 3: the configuration carried to the test set for each classifier.
TABLE3 = {"AB": "chi2", "C4.5": "chi2", "MLP": "cfs", "NB": "cfs", "RF": "all", "SVM": "all"}
CLASSIFIERS = ["AB", "C4.5", "MLP", "NB", "RF", "SVM"]


def scores_of(model, X):
    if hasattr(model, "predict_proba"):
        try:
            return model.predict_proba(X)[:, 1]
        except AttributeError:
            pass
    return model.decision_function(X)


def performance(y, pred, score) -> dict:
    y = np.asarray(y)
    return {"AUC": 100 * roc_auc_score(y, score) if len(np.unique(y)) == 2 else np.nan,
            "ACC": 100 * np.mean(pred == y),
            "SEN": 100 * np.mean(pred[y == 1] == 1) if (y == 1).any() else np.nan,
            "SPE": 100 * np.mean(pred[y == 0] == 0) if (y == 0).any() else np.nan}


# ----------------------------------------------------------------------------- the pipeline

def read_ecg(rec: str) -> tuple[dict, np.ndarray]:
    """The whole record: header fields and the ECG in mV (samples x 3), read in one piece and
    checked against its SHA-256. The signal file is WFDB format 80 (8-bit offset binary, the
    three leads interleaved); the header gives gain and baseline."""
    hea = read_bytes(f"{rec}.hea").decode()
    lines = [l for l in hea.splitlines() if l.strip() and not l.startswith("#")]
    name, nsig, fs, nsamp, *start = lines[0].split()
    nsig, fs, nsamp = int(nsig), int(fs), int(nsamp)
    gains, baselines, leads, fmts = [], [], [], []
    for l in lines[1 : 1 + nsig]:
        f = l.split()
        fmts.append(f[1])
        g = f[2].split("/")[0]
        gains.append(float(g.split("(")[0]))
        baselines.append(int(g.split("(")[1].rstrip(")")) if "(" in g else 0)
        leads.append(f[-1])
    raw = np.frombuffer(read_bytes(f"{rec}.dat"), dtype=np.uint8)
    dig = raw[: nsamp * nsig].astype(np.int16).reshape(-1, nsig) - 128
    ecg = (dig - np.asarray(baselines)) / np.asarray(gains)
    hh, mm, ss = (int(x) for x in start[0].split(":"))
    info = {"record": rec, "fs": fs, "sig_len": nsamp, "n_read": dig.shape[0], "leads": leads,
            "fmt": fmts, "gain": gains, "baseline": baselines, "base_time": start[0],
            "start_s": hh * 3600 + mm * 60 + ss, "dat_bytes": int(raw.size)}
    return info, ecg.astype(np.float32)


def window_starts(info: dict) -> np.ndarray:
    """Start samples of the 5-minute windows that lie wholly in daytime, on a grid of 10
    minutes from 08:00 by the recording clock (the candidates for the random segment)."""
    fs, n = info["fs"], info["sig_len"]
    starts = []
    for k in range((DAY_END_H - DAY_START_H) * 3600 // GRID_S):
        s = (DAY_START_H * 3600 + k * GRID_S - info["start_s"]) % 86400
        for day in (0, 86400):
            if (s + day + SEGMENT_S) * fs <= n:
                starts.append(int((s + day) * fs))
    return np.unique(starts)


def _clean(t: np.ndarray):
    rr = np.diff(t)
    med = pd.Series(rr).rolling(11, center=True, min_periods=1).median().to_numpy()
    kept = (rr >= RR_MIN) & (rr <= RR_MAX) & (np.abs(rr - med) <= RR_LOCAL_TOL * med)
    return t[1:], rr, kept


def window_table(rec: str, index: int, seed: int) -> tuple[dict, pd.DataFrame]:
    """Every daytime 5-minute window of one record under both RR readings: (a) the dataset's
    beat annotations, (b) gqrs (the WFDB open-source detector, wfdb.processing.gqrs_detect)
    on the ECG, lead III first and the other leads when fewer than 95% of the intervals are
    kept, keeping the lead with the most. For each window and reading: the share of kept
    intervals, the stationarity test, and the 33 features when the window is usable (reading
    b) or usable and stationary (reading a, the variant; a record of reading a whose drawn
    window failed the test has no features and takes the training medians). The
    surrogates of window w of record i use np.random.default_rng([seed, i, w])."""
    from wfdb import processing
    info, ecg = read_ecg(rec)
    qrs = read_bytes(f"{rec}.qrs")
    for attempt in range(5):
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                ann = wfdb.rdann(rec, "qrs", pn_dir=PN_DIR)
            break
        except Exception as err:          # noqa: BLE001
            if attempt == 4:
                raise RuntimeError(f"could not read {rec}.qrs with wfdb: {err!r}") from None
            time.sleep(2 + 4 * attempt)
    info.update({"sha256_qrs": hashlib.sha256(qrs).hexdigest(), "ann_symbols": sorted(set(ann.symbol)),
                 "ann_fs": ann.fs, "n_ann": len(ann.sample),
                 "ann_beats_per_min": 60 * len(ann.sample) / (info["sig_len"] / info["fs"])})
    fs = info["fs"]
    a_samp = np.asarray(ann.sample)
    rows, kept_b = [], {}
    for w, s0 in enumerate(window_starts(info)):
        s1 = s0 + SEGMENT_S * fs
        tod = ((info["start_s"] + s0 / fs) % 86400) / 3600
        for reading in ("a", "b"):
            if reading == "a":
                sm = a_samp[(a_samp >= s0) & (a_samp < s1)]
                lead = -1
                t, rr, kept = _clean(sm / fs)
            else:
                best = None
                for lead in range(ecg.shape[1]):
                    with warnings.catch_warnings():
                        warnings.simplefilter("ignore")
                        q = processing.gqrs_detect(sig=ecg[s0:s1, lead].astype(float), fs=fs)
                    t_, rr_, k_ = _clean((np.asarray(q) + s0) / fs)
                    share = k_.mean() if k_.size else 0.0
                    if best is None or share > best[0]:
                        best = (share, lead, t_, rr_, k_)
                    if share >= MIN_KEPT:
                        break
                _, lead, t, rr, kept = best
            row = {"record": rec, "window": w, "start_sample": int(s0), "clock_h": round(tod, 3),
                   "reading": reading, "lead": lead, "n_intervals": int(rr.size),
                   "kept": float(kept.mean()) if kept.size else 0.0}
            if reading == "b":
                # clock check: share of detected beats with an annotated beat within 0.1 s, as
                # the files are, and with the annotations shifted by 0.25 s and by 1 s
                sm = a_samp[(a_samp >= s0 - fs) & (a_samp < s1 + fs)] / fs
                det = np.concatenate([[t[0] - rr[0]], t]) if t.size else t
                for name, shift in (("ann_match", 0.0), ("ann_match_0.25s", 0.25), ("ann_match_1s", 1.0)):
                    if det.size and sm.size:
                        j = np.clip(np.searchsorted(sm + shift, det), 1, sm.size - 1)
                        dmin = np.minimum(np.abs(sm[j] + shift - det), np.abs(sm[j - 1] + shift - det))
                        row[name] = float(np.mean(dmin <= 0.1))
                    else:
                        row[name] = np.nan
                row["ann_per_det"] = (np.sum((a_samp >= s0) & (a_samp < s1)) / max(det.size, 1))
            usable = rr.size >= 100 and row["kept"] >= MIN_KEPT
            row["usable"] = bool(usable)
            row["stationary"] = False
            if usable:
                tt, xx = t[kept], rr[kept]
                th, thr = stationarity_stat(tt, xx, np.random.default_rng([seed, index, w]))
                row.update({"theta": th, "threshold": thr, "stationary": bool(th < thr)})
                if row["stationary"] or reading == "b":
                    row.update(hrv_features(tt, xx))
            rows.append(row)
            if reading == "b":
                kept_b[w] = (row["kept"], t, rr, kept)
    if not any(r["usable"] for r in rows if r["reading"] == "b"):
        # no window passes the artefact rule: the window with the most kept intervals, flagged
        w = max(kept_b, key=lambda k: kept_b[k][0])
        _, t, rr, kept = kept_b[w]
        row = next(r for r in rows if r["reading"] == "b" and r["window"] == w)
        row["fallback"] = True
        row.update(hrv_features(t[kept], rr[kept]))
    return info, pd.DataFrame(rows)


def _window_job(arg):
    return window_table(*arg)


def all_windows(recs: list[str], seed: int, workers: int = 4):
    """window_table for every record, in parallel processes, one record per process at a time."""
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(_window_job, [(r, i, seed) for i, r in enumerate(recs)]))
    infos = pd.DataFrame([r[0] for r in res]).set_index("record")
    windows = pd.concat([r[1] for r in res], ignore_index=True)
    return infos, windows


def draw_segments(windows: pd.DataFrame, recs: list[str], reading: str, seed: int,
                  fallback: bool = True) -> pd.DataFrame:
    """One random window per record among its usable stationary daytime windows. With
    `fallback`, a record with no stationary window takes a random usable one, and a record
    with no usable window the window with the most kept intervals (both flagged)."""
    rng = np.random.default_rng(seed)
    W = windows[windows.reading == reading]
    rows = []
    for r in recs:
        g = W[W.record == r]
        pool, flag = g[g.stationary], "stationary"
        if pool.empty and fallback:
            pool, flag = g[g.usable], "usable, not stationary"
        if pool.empty and fallback and "fallback" in g:
            pool, flag = g[g.fallback.eq(True)], "most kept intervals, below 95%"
        if pool.empty:
            rows.append({"record": r, "segment": "none"})
            continue
        pick = pool.iloc[int(rng.integers(len(pool)))]
        rows.append({**pick.to_dict(), "segment": flag})
    return pd.DataFrame(rows).set_index("record")


def split_test(y: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Boolean mask of the test set: 7 events and 49 non-events drawn at random."""
    test = np.zeros(len(y), bool)
    test[rng.choice(np.flatnonzero(y == 1), N_TEST_EVENTS, replace=False)] = True
    test[rng.choice(np.flatnonzero(y == 0), N_TEST_NONEVENTS, replace=False)] = True
    return test


def smote(X, y, seed):
    from imblearn.over_sampling import SMOTE
    return SMOTE(k_neighbors=5, random_state=seed).fit_resample(X, y)


def cross_validate(spec, X, y, seed, smote_inside: bool) -> dict:
    """10-fold cross-validation, measures averaged over the folds (S2 Appendix)."""
    folds = StratifiedKFold(10, shuffle=True, random_state=seed)
    rows = []
    for k, (tr, va) in enumerate(folds.split(X, y)):
        Xt, yt = X[tr], y[tr]
        if smote_inside:
            Xt, yt = smote(Xt, yt, seed + k)
        m = build(spec, X.shape[1], seed + k).fit(Xt, yt)
        rows.append(performance(y[va], m.predict(X[va]), scores_of(m, X[va])))
    return pd.DataFrame(rows).mean().to_dict()


def tree_summary(rules, names=("HRVTi", "SampEn", "LF%", "CD")) -> dict:
    """What fig3-tree-rules checks in the largest-weight tree of AB."""
    out = {"root": rules[0], "root_threshold": np.nan, "root_high_side_low_risk": False}
    if rules[0] == "leaf":
        return out
    out["root_threshold"] = rules[1]
    right = rules[3]
    out["root_high_side_low_risk"] = _share(right) < _share(rules[2])
    found = {}

    def walk(n):
        if n[0] == "leaf":
            return
        if n[0] in names and n[0] not in found:
            found[n[0]] = (n[1], _share(n[2]) > _share(n[3]))   # low side more high-risk
        walk(n[2])
        walk(n[3])

    walk(rules[2])
    for nm in names[1:]:
        out[f"{nm} threshold"] = found.get(nm, (np.nan, None))[0]
        out[f"{nm} low side high risk"] = found.get(nm, (np.nan, None))[1]
    return out


def _share(n):
    """Share of high-risk weight under a node of the rules."""
    if n[0] == "leaf":
        return n[2]
    tot = _weight(n)
    return (_share(n[2]) * _weight(n[2]) + _share(n[3]) * _weight(n[3])) / tot if tot else np.nan


def _weight(n):
    return n[3] if n[0] == "leaf" else _weight(n[2]) + _weight(n[3])


def prepare(F: pd.DataFrame, y: np.ndarray, rng: np.random.Generator) -> dict:
    """Split and SMOTE of one repeat."""
    X = F[FEATURES].to_numpy(float)
    test = split_test(y, rng)
    # a record with no segment, or a feature that cannot be computed (too few points for a
    # measure), takes the training set's median of that feature (a standard choice)
    missing = np.isnan(X)
    med = np.nanmedian(X[~test], axis=0)
    X = np.where(missing, med[None, :], X)
    s_smote, s_cv, s_model, s_perm = (int(v) for v in rng.integers(0, 2**31 - 1, 4))
    Xtr, ytr = X[~test], y[~test]
    Xs, ys = smote(Xtr, ytr, s_smote)
    return {"X": X, "y": y, "test": test, "n_imputed_rows": int(missing.any(axis=1).sum()),
            "n_imputed_values": int(missing.sum()), "Xtr": Xtr, "ytr": ytr, "Xs": Xs, "ys": ys,
            "s_cv": s_cv, "s_model": s_model, "s_perm": s_perm}


def _idx(names):
    return [FEATURES.index(n) for n in names]


def selection_and_test(P: dict, echo: pd.DataFrame | None = None) -> dict:
    """Feature selection and RF importance on the training set, and Table 3 on the test set."""
    from sklearn.inspection import permutation_importance
    X, y, test, Xtr, ytr, Xs, ys = (P[k] for k in ("X", "y", "test", "Xtr", "ytr", "Xs", "ys"))
    out = {"n_imputed_rows": P["n_imputed_rows"], "n_imputed_values": P["n_imputed_values"],
           "n_train": int(len(ytr)), "n_train_events": int(ytr.sum()), "n_smote": int(len(ys)),
           "n_smote_events": int(ys.sum()), "n_test": int(test.sum()),
           "n_test_events": int(y[test].sum())}
    for how in ("mdl", "eqfreq"):
        for when, (Xa, ya) in (("before", (Xtr, ytr)), ("after", (Xs, ys))):
            sc = chi2_scores(Xa, ya, how)
            order = np.argsort(-sc, kind="stable")
            # only features with a non-zero statistic are ranked: with no MDL cut, every
            # feature scores 0 and the order would be the order of FEATURES
            out[f"chi2_{how}_{when}"] = [FEATURES[j] for j in order[:10] if sc[j] > 0]
            out[f"chi2_{how}_{when}_nonzero"] = int((sc > 0).sum())
    for when, (Xa, ya) in (("before", (Xtr, ytr)), ("after", (Xs, ys))):
        out[f"cfs_{when}"] = [FEATURES[j] for j in cfs_subset(Xa, ya)]
    rf = build({"clf": "RF", "NT": 300, "NF": 5}, X.shape[1], P["s_model"]).fit(Xs, ys)
    out["rf_mdi_rank"] = [FEATURES[j] for j in np.argsort(-rf.feature_importances_, kind="stable")]
    pi = permutation_importance(rf, Xtr, ytr, n_repeats=5, random_state=P["s_perm"], scoring="roc_auc")
    out["rf_perm_rank"] = [FEATURES[j] for j in np.argsort(-pi.importances_mean, kind="stable")]
    # the same on the test set, which the forest has not seen (a variant)
    pi = permutation_importance(rf, X[test], y[test], n_repeats=5, random_state=P["s_perm"], scoring="roc_auc")
    out["rf_perm_test_rank"] = [FEATURES[j] for j in np.argsort(-pi.importances_mean, kind="stable")]

    sets = {"all": FEATURES, "cfs": PAPER_CFS, "chi2": PAPER_CHI2}
    here = {"all": FEATURES, "cfs": out["cfs_after"], "chi2": out["chi2_mdl_after"]}
    rows = []
    for clf in CLASSIFIERS:
        fs = TABLE3[clf]
        for subsets, S in (("paper", sets), ("here", here)):
            if subsets == "here" and fs == "all":
                continue
            cols = _idx(S[fs])
            if not cols:
                rows.append({"clf": clf, "subsets": subsets, "n_features": 0})
                continue
            m = build(TABLE2[(clf, fs)], len(cols), P["s_model"]).fit(Xs[:, cols], ys)
            Xt = X[test][:, cols]
            rows.append({"clf": clf, "subsets": subsets, "n_features": len(cols),
                         **performance(y[test], m.predict(Xt), scores_of(m, Xt))})
            if clf == "AB" and subsets == "paper":
                w = np.asarray(m.estimator_weights_[: len(m.estimators_)])
                best = m.estimators_[int(np.argmax(w))]
                out["ab_tree"] = best.rules(S[fs])
                out["ab_n_trees"] = len(m.estimators_)
                out.update({f"tree {k}": v for k, v in tree_summary(out["ab_tree"]).items()})
    out["test"] = rows
    if echo is not None:
        out["clinical_test"] = []
        for col in echo.columns:
            v = echo[col].to_numpy(float)
            ok = test & ~np.isnan(v)
            out["clinical_test"].append({"variable": col, "n": int(ok.sum()), "events": int(y[ok].sum()),
                                         "AUC": 100 * roc_auc_score(y[ok], v[ok])})
    return out


def cv_table(P: dict, sets_only: bool = False) -> list[dict]:
    """Table 2 by 10-fold cross-validation on the training set: every configuration on the
    SMOTE-balanced training set (reading a), and the six configurations of Table 3 with SMOTE
    inside each training fold (reading b). The CFS and chi-squared sets are the paper's
    (subsets "paper") and, under reading a, also those selected here on the same SMOTE-balanced
    training set as in selection_and_test (subsets "here"), with the parameters Table 2 prints
    for that set. With sets_only, only what table2-best-feature-set compares under the subsets
    selected here: all features and the two selected subsets, under reading a."""
    sets = {"all": FEATURES, "cfs": PAPER_CFS, "chi2": PAPER_CHI2}
    sc = chi2_scores(P["Xs"], P["ys"], "mdl")
    here = {"cfs": [FEATURES[j] for j in cfs_subset(P["Xs"], P["ys"])],
            "chi2": [FEATURES[j] for j in np.argsort(-sc, kind="stable")[:10] if sc[j] > 0]}
    rows = []
    for (clf, fs), spec in TABLE2.items():
        cols = _idx(sets[fs])
        if not sets_only or fs == "all":
            rows.append({"clf": clf, "set": fs, "subsets": "paper", "reading": "a",
                         **cross_validate(spec, P["Xs"][:, cols], P["ys"], P["s_cv"], False)})
        if TABLE3[clf] == fs and not sets_only:
            rows.append({"clf": clf, "set": fs, "subsets": "paper", "reading": "b",
                         **cross_validate(spec, P["Xtr"][:, cols], P["ytr"], P["s_cv"], True)})
        if fs in here and here[fs]:
            cols = _idx(here[fs])
            rows.append({"clf": clf, "set": fs, "subsets": "here", "reading": "a", "n_features": len(cols),
                         **cross_validate(spec, P["Xs"][:, cols], P["ys"], P["s_cv"], False)})
    return rows


def _repeat_job(arg):
    W, recs, y, echo, base, r, reading, do_cv = arg
    F = draw_segments(W, recs, reading, np.random.default_rng([base, r, 0]).integers(2**31))
    P = prepare(F, y, np.random.default_rng([base, r, 1]))
    out = {"base": base, "repeat": r, "reading": reading,
           "segments": F["segment"].value_counts().to_dict(),
           "test_records": list(F.index[P["test"]])}
    if do_cv:
        out["cv"] = cv_table(P, sets_only=do_cv == "sets")
    else:
        out.update(selection_and_test(P, echo))
    return out


def run_repeats(W, recs, y, echo, base: int, n: int, reading: str = "b", do_cv: bool | str = False,
                workers: int = 4) -> list[dict]:
    """n repeats of the pipeline under the base seed: repeat r draws its segments with
    np.random.default_rng([base, r, 0]) and its split, SMOTE, folds and models with
    np.random.default_rng([base, r, 1])."""
    from concurrent.futures import ProcessPoolExecutor
    args = [(W, recs, y, echo, base, r, reading, do_cv) for r in range(n)]
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_repeat_job, args))


def youden_rule(v, y, how="youden"):
    """Best cut-off of one variable, higher value meaning an event: 'youden' maximises
    sensitivity + specificity, 'accuracy' maximises accuracy. Returns cut-off and measures."""
    v, y = np.asarray(v, float), np.asarray(y, int)
    best, bc = -np.inf, None
    for c in np.unique(v):
        pred = (v >= c).astype(int)
        sen, spe = np.mean(pred[y == 1] == 1), np.mean(pred[y == 0] == 0)
        crit = sen + spe if how == "youden" else np.mean(pred == y)
        if crit > best + 1e-12:
            best, bc = crit, c
    return bc
