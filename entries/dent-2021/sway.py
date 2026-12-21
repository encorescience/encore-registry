"""Loading and sway measures for PhysioNet body-sway-music-vr 1.0.0 (Dent et al. 2021).

Dent et al. (2021), PLOS ONE 16(9): e0258000, doi:10.1371/journal.pone.0258000, "The effect of
music on body sway when standing in a moving virtual environment". Dataset: PhysioNet
body-sway-music-vr, version 1.0.0, DOI 10.13026/x32c-cz47.

Files are read whole into memory from PhysioNet's public bucket,
https://physionet-open.s3.amazonaws.com/body-sway-music-vr/1.0.0/<path>, to which
https://physionet.org/files/body-sway-music-vr/1.0.0/<path> redirects (physionet.org itself is
tried when the bucket fails), and checked against the SHA-256 in the version's SHA256SUMS.txt,
whose own SHA-256 is checked; nothing is written to disk. Each trial is reduced to its measures as it
loads.

Where the parameters come from (claims file = claims/dent-2021.yaml, whose opening comment names
the readings):

- Conditions: the dataset's README.txt maps file names to conditions. Visual: EC eyes closed,
  WO static VR scene ("without" translation), W scene translating at 0.1 Hz. Music: N no music,
  R unmodified music, L1 volume shifting at 0.1 Hz, L2 at 0.25 Hz.
- Columns: Time (s), Fz, Mx, My, CoPx (ML) and CoPy (AP), at 1000 Hz (README.txt). The values
  are in metres (CoPy = Mx / Fz, shown in the notebook); measures are reported in cm.
- Filter: Methods, Data collection and analysis, "low-pass filter the COP data at 4 Hz using a
  4th order butterworth filter". Applied forward and backward (filtfilt), a standard choice the
  claims file names; it cannot change the measures materially.
- Average velocity: the mean absolute sample-to-sample velocity (path length in one direction
  over the trial duration), the claims file's reading.
- RMS: Methods, "calculated for six 10s intervals of each trial and then averaged across the six
  intervals". Reading 'a': each interval about its own mean; 'b': about the whole-trial mean
  (claims file).
- Sway area: Methods, "the method and adapted code first described by Duarte and Zatsiorsky".
  Reading 'a': 95% prediction ellipse from the principal components of AP and ML,
  pi * chi2_0.95(2) * sqrt(l1 * l2); 'b': the 95% confidence ellipse of posturography,
  2 pi F_0.95(2, n-2) (n-1)/(n-2) sqrt(l1 * l2). The two differ by a constant factor, so they
  give the same ANOVA (claims file names both).
- Coherence: Methods, "a cross-spectral coherence analysis was performed to determine the amount
  of correlation between the ML and AP and the 0.1 Hz VR and music manipulations as well as the
  0.25 Hz music input". Reference: a sinusoid at 0.1 or 0.25 Hz from the start of the file, in
  every trial (claims file reading (a)); the dataset holds no recorded stimulus, so reading (b)
  cannot be run. Estimator (claims file): 'i' magnitude-squared coherence by Welch's method with
  Matlab mscohere defaults (8 Hamming segments with 50% overlap, segment length floor(N / 4.5),
  nfft = max(256, next power of two)); 'ii' 20 s Hamming segments with 50% overlap. Value at the
  frequency bin nearest the stimulus frequency. The window is Matlab's symmetric Hamming window
  (scipy's default is the periodic one). For a 60 s trial, estimator 'i' has L = 13333 and
  nfft = 16384, so its nearest bins are 0.122 Hz and 0.244 Hz; estimator 'ii' reads 0.100 and
  0.250 Hz exactly. Mean removal in each segment is not given by the paper or the claims file:
  Matlab's mscohere removes no mean; both 'none' and 'constant' are run. Without mean removal the
  COP offset (several cm) leaks through the window into the low bins, so that estimator 'i'
  measures the offset more than the sway (shown in the notebook). Adopted reading (an assumption):
  estimator 'ii' with the mean removed, as it reads the stimulus frequencies themselves and is
  not driven by the offset; the field's practice is to remove the mean of COP before spectral
  analysis. The coherence is computed on the filtered COP at 1000 Hz.
- Filter variants (not the claims' tests, asked for by the verifier): a single forward pass of
  the same filter (signal.lfilter), and the velocity of the unfiltered COP.
- Chance level of the coherence (a standard choice; the paper gives none): estimator 'ii' with the
  mean removed, recomputed with the reference's phase in each segment drawn at random, which keeps
  each segment's COP spectrum and removes any phase locking to the stimulus.
- Statistics: Methods, statistics paragraph, a 3x4 repeated-measures ANOVA, p < 0.05, with
  Bonferroni post hoc comparisons. Uncorrected univariate ANOVA (claims file, from the degrees of
  freedom). Post hoc reading 'a': paired t-tests on each subject's marginal means, p multiplied by
  the number of pairs; 'b': comparisons of marginal means using the ANOVA's error term for that
  effect (subject by factor interaction), as SAS LSMEANS gives them, Bonferroni adjusted.
"""

from __future__ import annotations

import hashlib
import io
import time
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations

import numpy as np
import pandas as pd
import requests
from scipy import signal, stats

SLUG = "body-sway-music-vr"
VERSION = "1.0.0"
BASE = f"https://physionet-open.s3.amazonaws.com/{SLUG}/{VERSION}/"
BASE_SITE = f"https://physionet.org/files/{SLUG}/{VERSION}/"
# SHA-256 of SHA256SUMS.txt of version 1.0.0, as targets/physionet.json records it.
SUMS_SHA256 = "dfd06bb7ed0eb6bea07c0a2b9ecb060abb9f03268b317ce8062d686f481e2040"

FS = 1000.0
VISUAL = ["EC", "WO", "W"]  # eyes closed, static scene, 0.1 Hz translation
MUSIC = ["N", "R", "L1", "L2"]  # none, unmodified, volume at 0.1 Hz, at 0.25 Hz
VISUAL_NAMES = {"EC": "eyes closed", "WO": "static scene", "W": "0.1 Hz translation"}
MUSIC_NAMES = {"N": "no music", "R": "unmodified music", "L1": "0.1 Hz music", "L2": "0.25 Hz music"}


def fetch(path: str, tries: int = 5) -> bytes:
    """One file's bytes; a failed request is retried, the last time from physionet.org."""
    for k in range(tries):
        try:
            r = requests.get((BASE if k < tries - 1 else BASE_SITE) + path, timeout=60)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def checksums() -> dict[str, str]:
    """Path -> SHA-256 from the version's SHA256SUMS.txt, itself checked against SUMS_SHA256."""
    data = fetch("SHA256SUMS.txt")
    assert hashlib.sha256(data).hexdigest() == SUMS_SHA256, "SHA256SUMS.txt differs"
    out = {}
    for line in data.decode().splitlines():
        if line.strip():
            sha, path = line.split(maxsplit=1)
            out[path.strip()] = sha
    return out


def trial_files(sums: dict[str, str]) -> pd.DataFrame:
    """One row per file under S<n>/, with subject, visual and music condition (from README.txt)."""
    rows = []
    for path in sums:
        if "/" not in path:
            continue
        subj, name = path.split("/")
        stem = name.rsplit(".", 1)[0]
        cond = stem.upper().replace("NOTCOLLECTED", "")
        vis = next((v for v in ["WO", "EC", "W"] if cond.startswith(v)), None)
        mus = cond[len(vis):] if vis else None
        rows.append(dict(path=path, subject=int(subj[1:]), file=name, visual=vis, music=mus,
                         is_csv=name.lower().endswith(".csv")))
    return pd.DataFrame(rows).sort_values(["subject", "visual", "music"]).reset_index(drop=True)


def lowpass(x: np.ndarray, fc: float = 4.0, order: int = 4, zero_phase: bool = True) -> np.ndarray:
    b, a = signal.butter(order, fc / (FS / 2))
    if zero_phase:
        return signal.filtfilt(b, a, x)
    # single forward pass, started from the steady state at the first sample (a variant)
    return signal.lfilter(b, a, x, zi=signal.lfilter_zi(b, a) * x[0])[0]


def avg_velocity(x: np.ndarray) -> float:
    """Path length in one direction over the trial duration (units of x per second)."""
    return float(np.abs(np.diff(x)).sum() / ((len(x) - 1) / FS))


def rms_intervals(x: np.ndarray, reading: str) -> float:
    """RMS in six 10 s intervals, averaged. 'a': about each interval's mean; 'b': whole-trial mean."""
    n = int(10 * FS)
    vals = []
    for k in range(6):
        seg = x[k * n:(k + 1) * n]
        if len(seg) == 0:
            continue
        c = seg.mean() if reading == "a" else x.mean()
        vals.append(np.sqrt(np.mean((seg - c) ** 2)))
    return float(np.mean(vals))


def sway_area(ap: np.ndarray, ml: np.ndarray, reading: str) -> float:
    """95% ellipse area. 'a': prediction ellipse (chi-square); 'b': confidence ellipse (F)."""
    lam = np.linalg.eigvalsh(np.cov(np.vstack([ap, ml])))
    n = len(ap)
    if reading == "a":
        return float(np.pi * stats.chi2.ppf(0.95, 2) * np.sqrt(lam[0] * lam[1]))
    return float(2 * np.pi * stats.f.ppf(0.95, 2, n - 2) * (n - 1) / (n - 2) * np.sqrt(lam[0] * lam[1]))


def coh_params(n: int, estimator: str, fs: float = FS) -> tuple[int, int]:
    """Segment length and nfft. 'i': Matlab mscohere defaults; 'ii': 20 s segments."""
    if estimator == "i":
        L = int(np.floor(n / 4.5))
        return L, max(256, int(2 ** np.ceil(np.log2(L))))
    L = int(round(20 * fs))
    return L, L


def coh_bin(n: int, freq: float, estimator: str, fs: float = FS) -> float:
    """The frequency of the bin read for a stimulus at freq."""
    _, nfft = coh_params(n, estimator, fs)
    f = np.arange(nfft // 2 + 1) * fs / nfft
    return float(f[np.argmin(np.abs(f - freq))])


def coherence_at(x: np.ndarray, t: np.ndarray, freq: float, estimator: str, detrend,
                 fs: float = FS) -> float:
    """Magnitude-squared coherence of x with sin(2 pi freq t), at the bin nearest freq.

    Symmetric Hamming window, as Matlab's hamming(L); 50% overlap.
    """
    ref = np.sin(2 * np.pi * freq * t)
    L, nfft = coh_params(len(x), estimator, fs)
    f, c = signal.coherence(x, ref, fs=fs, window=signal.windows.hamming(L, sym=True), nperseg=L,
                            noverlap=L // 2, nfft=nfft,
                            detrend=False if detrend == "none" else detrend)
    return float(c[np.argmin(np.abs(f - freq))])


def segment_spectra(x: np.ndarray, t: np.ndarray, freq: float) -> tuple[np.ndarray, np.ndarray]:
    """Estimator 'ii' with the mean removed, segment by segment: the windowed Fourier coefficients
    of x and of the reference sinusoid at freq in each 20 s segment (50% overlap).

    The coherence is |sum X R*|^2 / (sum |X|^2 sum |R|^2), equal to coherence_at(x, t, freq,
    'ii', 'constant'). Drawing the reference phase of each segment at random gives its null.
    """
    L, step = int(20 * FS), int(10 * FS)
    w = signal.windows.hamming(L, sym=True)
    e = np.exp(-2j * np.pi * freq * np.arange(L) / FS)
    ref = np.sin(2 * np.pi * freq * t)
    X, R = [], []
    for k in range((len(x) - L) // step + 1):
        sl = slice(k * step, k * step + L)
        X.append(np.sum((x[sl] - x[sl].mean()) * w * e))
        R.append(np.sum((ref[sl] - ref[sl].mean()) * w * e))
    return np.array(X), np.array(R)


def msc(X: np.ndarray, R: np.ndarray) -> float:
    return float(np.abs(np.sum(X * np.conj(R))) ** 2 / (np.sum(np.abs(X) ** 2) * np.sum(np.abs(R) ** 2)))


COH_READINGS = [(e, d) for e in ("i", "ii") for d in ("constant", "none")]


def trial_measures(raw: bytes) -> dict:
    """Every measure of one trial, under every reading, and a 20 Hz copy of the filtered COP."""
    df = pd.read_csv(io.BytesIO(raw))
    t = df["Time"].to_numpy()
    ap_raw, ml_raw = df["CoPy"].to_numpy() * 100, df["CoPx"].to_numpy() * 100  # cm
    ap = lowpass(ap_raw)
    ml = lowpass(ml_raw)
    ap1, ml1 = lowpass(ap_raw, zero_phase=False), lowpass(ml_raw, zero_phase=False)
    out = dict(
        n=len(df), duration=float(t[-1] - t[0]), dt_min=float(np.diff(t).min()),
        dt_max=float(np.diff(t).max()), t0=float(t[0]),
        columns=",".join(df.columns),
        fz_mean=float(df["Fz"].mean()), fz_min=float(df["Fz"].min()),
        ap_mean=float(ap.mean()), ml_mean=float(ml.mean()),
        ap_range=float(np.ptp(ap)), ml_range=float(np.ptp(ml)),
        copy_mx_fz=float(np.max(np.abs(df["CoPy"] - df["Mx"] / df["Fz"]))),
        copx_my_fz=float(np.max(np.abs(df["CoPx"] + df["My"] / df["Fz"]))),
        ap_vel=avg_velocity(ap), ml_vel=avg_velocity(ml),
        # variants: single forward pass of the filter, and no filter
        ap_vel_1p=avg_velocity(ap1), ml_vel_1p=avg_velocity(ml1),
        ap_rms_a_1p=rms_intervals(ap1, "a"), ap_rms_b_1p=rms_intervals(ap1, "b"),
        ap_vel_raw=avg_velocity(ap_raw), ml_vel_raw=avg_velocity(ml_raw),
    )
    for r in "ab":
        out[f"ap_rms_{r}"] = rms_intervals(ap, r)
        out[f"ml_rms_{r}"] = rms_intervals(ml, r)
        out[f"area_{r}"] = sway_area(ap, ml, r)
    if len(df) > 30 * FS:  # coherence needs the full trial
        for e, d in COH_READINGS:
            for f, tag in ((0.1, "01"), (0.25, "025")):
                out[f"ap_coh{tag}_{e}_{d}"] = coherence_at(ap, t, f, e, d)
                out[f"ml_coh{tag}_{e}_{d}"] = coherence_at(ml, t, f, e, d)
        # phase of the AP COP at 0.1 Hz relative to the file's start (for the clock check)
        z = np.sum((ap - ap.mean()) * np.exp(-2j * np.pi * 0.1 * t))
        for f, tag in ((0.1, "01"), (0.25, "025")):
            out[f"ap_seg{tag}"] = segment_spectra(ap, t, f)
        out["ap_phase01"] = float(np.angle(z))
        out["ap_amp01"] = float(2 * np.abs(z) / len(t))
    out["ap20"] = ap[::50].astype(np.float32)
    out["ml20"] = ml[::50].astype(np.float32)
    return out


def load_all(files: pd.DataFrame, sums: dict[str, str], workers: int = 4) -> pd.DataFrame:
    """Read each CSV whole, check its SHA-256, reduce it to its measures."""
    def one(path):
        raw = fetch(path)
        sha = hashlib.sha256(raw).hexdigest()
        assert sha == sums[path], f"SHA-256 mismatch for {path}"
        m = trial_measures(raw)
        m["path"], m["sha256"] = path, sha
        return m
    paths = files.loc[files.is_csv, "path"].tolist()
    with ThreadPoolExecutor(workers) as ex:
        res = list(ex.map(one, paths))
    return files.merge(pd.DataFrame(res), on="path", how="left")


# ---------------------------------------------------------------- statistics

def cube(trials: pd.DataFrame, measure: str, subjects) -> np.ndarray:
    """Array (subject, visual, music) of a measure."""
    t = trials.set_index(["subject", "visual", "music"])[measure]
    return np.array([[[t.loc[(s, v, m)] for m in MUSIC] for v in VISUAL] for s in subjects], float)


def rm_anova(Y: np.ndarray) -> pd.DataFrame:
    """Two-way repeated-measures ANOVA, uncorrected, on Y (subject, A, B)."""
    n, a, b = Y.shape
    g = Y.mean()
    mS = Y.mean(axis=(1, 2))
    mA = Y.mean(axis=(0, 2))
    mB = Y.mean(axis=(0, 1))
    mSA = Y.mean(axis=2)
    mSB = Y.mean(axis=1)
    mAB = Y.mean(axis=0)
    ssA = n * b * np.sum((mA - g) ** 2)
    ssB = n * a * np.sum((mB - g) ** 2)
    ssAB = n * np.sum((mAB - mA[:, None] - mB[None, :] + g) ** 2)
    ssSA = b * np.sum((mSA - mS[:, None] - mA[None, :] + g) ** 2)
    ssSB = a * np.sum((mSB - mS[:, None] - mB[None, :] + g) ** 2)
    resid = (Y - mSA[:, :, None] - mSB[:, None, :] - mAB[None] + mS[:, None, None]
             + mA[None, :, None] + mB[None, None, :] - g)
    ssSAB = np.sum(resid ** 2)
    rows = []
    for name, ss, df, sse, dfe in (("visual", ssA, a - 1, ssSA, (a - 1) * (n - 1)),
                                    ("music", ssB, b - 1, ssSB, (b - 1) * (n - 1)),
                                    ("visual x music", ssAB, (a - 1) * (b - 1), ssSAB,
                                     (a - 1) * (b - 1) * (n - 1))):
        F = (ss / df) / (sse / dfe)
        rows.append(dict(effect=name, df1=df, df2=dfe, F=F, p=stats.f.sf(F, df, dfe),
                         partial_eta2=ss / (ss + sse), mse=sse / dfe))
    return pd.DataFrame(rows).set_index("effect")


def posthoc(Y: np.ndarray, factor: str, reading: str, labels=None) -> pd.DataFrame:
    """Bonferroni pairwise comparisons of the marginal means of one factor of Y (subject, A, B).

    reading 'a': paired t-tests on subject marginal means; 'b': the ANOVA's error term for the
    factor (subject by factor), df (k-1)(n-1). For a one-way layout pass Y with a singleton axis.
    """
    M = Y.mean(axis=2) if factor == "visual" else Y.mean(axis=1)
    n, k = M.shape
    other = Y.shape[2] if factor == "visual" else Y.shape[1]
    labels = labels or (VISUAL if factor == "visual" else MUSIC)
    pairs = list(combinations(range(k), 2))
    if reading == "b":
        resid = M - M.mean(axis=1, keepdims=True) - M.mean(axis=0, keepdims=True) + M.mean()
        # error SS of subject x factor on cell scale: other * sum(resid^2)
        dfe = (k - 1) * (n - 1)
        mse = other * np.sum(resid ** 2) / dfe
        se = np.sqrt(2 * mse / (n * other))
    rows = []
    for i, j in pairs:
        d = M[:, j] - M[:, i]
        if reading == "a":
            tt = stats.ttest_rel(M[:, j], M[:, i])
            tval, p, df = tt.statistic, tt.pvalue, n - 1
        else:
            tval = d.mean() / se
            df = dfe
            p = 2 * stats.t.sf(abs(tval), df)
        rows.append(dict(pair=f"{labels[j]} - {labels[i]}", diff=d.mean(), t=tval, df=df,
                         p=p, p_bonf=min(1.0, p * len(pairs))))
    return pd.DataFrame(rows).set_index("pair")


def cube_filled(trials: pd.DataFrame, measure: str, subjects) -> tuple[np.ndarray, list]:
    """As cube, with each missing cell filled by an additive estimate (a variant, not the main test).

    A missing value of subject s in cell c is the subject's mean over its other cells plus the
    difference, in the subjects with every cell, between the mean of cell c and their mean over
    the same other cells. Returns the array and the (subject, visual, music) cells filled.
    """
    t = trials.set_index(["subject", "visual", "music"])[measure]
    Y = np.array([[[t.get((s, v, m), np.nan) for m in MUSIC] for v in VISUAL] for s in subjects], float)
    full = ~np.isnan(Y).any(axis=(1, 2))
    cell_mean = Y[full].mean(axis=0)
    filled = []
    for i, s in enumerate(subjects):
        miss = np.isnan(Y[i])
        if not miss.any():
            continue
        others = ~miss
        for v, m in zip(*np.where(miss)):
            Y[i, v, m] = Y[i][others].mean() + cell_mean[v, m] - cell_mean[others].mean()
            filled.append((s, VISUAL[v], MUSIC[m]))
    return Y, filled
