"""Loading and measures for PhysioNet pulsedb-ext-synthetic-model 1.0.0 (doi:10.13026/zqga-jh51).

The dataset holds the PulseDB hybrid synthetic datasets of Crandall et al. (2026), "Cuffless hemodynamic
monitoring with physics-informed machine learning models", Nature Communications,
doi:10.1038/s41467-026-72693-1. Every file is a CSV. Files are read whole into memory from
https://physionet.org/files/pulsedb-ext-synthetic-model/1.0.0/<path> with fsspec (block_size 2**20), and
each is checked against the SHA-256 that the version's SHA256SUMS.txt gives; SHA256SUMS.txt itself is checked
against the SHA-256 the registry's target list recorded for it. Nothing is written to disk.

Where each parameter comes from:
- SBP and DBP of a waveform are its maximum and minimum (claims file, O2 reading a); the predicted pressure
  at the reference's extreme times is O2 reading b.
- r2 is from linearly regressing predicted on true values, MAE +/- SD of absolute errors, Bland-Altman
  mean and +/- 1.96 SD, AMAE and ARMSE with n = 100: Supplementary Discussion 8.3.2, items 1 to 4.
- The baseline input is the augmented resistance r = [R - mean(R), period, mean(R)]: Supplementary
  Discussion 7.1.3, step 5 ("For all datasets, y1 is the period (60/heart rate) of Rk and y2 = mean rk").
  Steps 1 to 4 (PCA filtering) are not applied: "these filtering steps were not used for the synthetic
  data" (Supplementary Discussion 7.1.3, first paragraph).
- The MLP is sklearn's MLPRegressor with five hidden layers of 100 units (Supplementary Discussion
  8.3.2.7, item 2); its other settings are sklearn's defaults, a standard choice (claims file, O8).
"""

from __future__ import annotations

import hashlib
import io

import fsspec
import numpy as np
import pandas as pd

SLUG = "pulsedb-ext-synthetic-model"
VERSION = "1.0.0"
DOI = "10.13026/zqga-jh51"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"
# SHA-256 of SHA256SUMS.txt of this version, as recorded in the registry's targets/physionet.json.
SUMS_SHA256 = "9f2fcf14d0db6cf9438869ba1b22df9538426920d4396cba5b67430ec512b86b"

_sums: dict[str, str] | None = None
read_log: list[tuple[str, int, str]] = []   # (path, bytes, sha256) of every file read


def _get(path: str) -> bytes:
    with fsspec.open(BASE + path, "rb", block_size=2**20) as f:
        return f.read()


def checksums() -> dict[str, str]:
    """The version's SHA256SUMS.txt, as {path: sha256}, after checking its own SHA-256."""
    global _sums
    if _sums is None:
        data = _get("SHA256SUMS.txt")
        got = hashlib.sha256(data).hexdigest()
        if got != SUMS_SHA256:
            raise ValueError(f"SHA256SUMS.txt: SHA-256 {got} differs from {SUMS_SHA256}")
        _sums = {}
        for line in data.decode().splitlines():
            if line.strip():
                h, p = line.split(maxsplit=1)
                _sums[p.strip()] = h
    return _sums


def fetch(path: str) -> bytes:
    """One file of the version, whole, checked against SHA256SUMS.txt."""
    want = checksums()[path]
    data = _get(path)
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        raise ValueError(f"{path}: SHA-256 {got} differs from {want}")
    read_log.append((path, len(data), got))
    return data


def read_csv(path: str, **kw) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(fetch(path)), **kw)


# ---------------------------------------------------------------- measures

def sbp_dbp(p: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """SBP and DBP of each row of a waveform array: its maximum and minimum (O2 a)."""
    return p.max(axis=1), p.min(axis=1)


def sbp_dbp_at_reference(pred: np.ndarray, ref: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Predicted pressure at the times of the reference maximum and minimum (O2 b)."""
    i = np.arange(len(ref))
    return pred[i, ref.argmax(axis=1)], pred[i, ref.argmin(axis=1)]


def r2_regression(true: np.ndarray, pred: np.ndarray) -> float:
    """r2 of the linear regression of predicted on true values (Supplementary Discussion 8.3.2, item 1)."""
    return float(np.corrcoef(true, pred)[0, 1] ** 2)


def point_metrics(true: np.ndarray, pred: np.ndarray) -> dict:
    err = pred - true
    ae = np.abs(err)
    sd = err.std(ddof=1)
    return {"r2": r2_regression(true, pred), "MAE": float(ae.mean()), "MAE_SD": float(ae.std(ddof=1)),
            "BA_mean": float(err.mean()), "BA_low": float(err.mean() - 1.96 * sd),
            "BA_high": float(err.mean() + 1.96 * sd)}


def waveform_metrics(true: np.ndarray, pred: np.ndarray) -> dict:
    """AMAE and ARMSE over N waveforms of n points (Supplementary Discussion 8.3.2, item 4)."""
    n_wave, n = true.shape
    d = true - pred
    return {"AMAE": float(np.abs(d).sum() / (n_wave * n)),
            "ARMSE": float(np.linalg.norm(d, axis=1).sum() / (n_wave * np.sqrt(n)))}


def augmented_resistance(R: np.ndarray, period: np.ndarray) -> np.ndarray:
    """[R - mean(R), period, mean(R)] for each period (Supplementary Discussion 7.1.3, step 5, m = 1)."""
    m = R.mean(axis=1, keepdims=True)
    return np.hstack([R - m, period.reshape(-1, 1), m])


def max_abs_covariance(X: np.ndarray, y: np.ndarray) -> tuple[float, int]:
    """Largest absolute sample covariance, over sample indices, of X[:, j] with y; and its index.

    Supplementary Discussion 8.3.2.5, paragraph 2: "the sample covariance between each BioZ waveform
    index and the DBP (or SBP) ... the maximum absolute" over indices.
    """
    Xc = X - X.mean(axis=0)
    yc = y - y.mean()
    cov = Xc.T @ yc / (len(y) - 1)
    j = int(np.abs(cov).argmax())
    return float(abs(cov[j])), j


def load_waves(path: str) -> tuple[np.ndarray, np.ndarray]:
    """A waveform file: the period length (s) of each row and its 100 uniformly spaced values.

    The project's description: "Each entry contains a period length and 100 uniformly spaced values in time."
    """
    data = fetch(path)
    df = pd.read_csv(io.BytesIO(data), header=None)
    if not np.issubdtype(df.dtypes.iloc[0], np.number):   # a header row
        df = pd.read_csv(io.BytesIO(data))
    a = df.to_numpy(dtype=float)
    if a.shape[1] != 101:
        raise ValueError(f"{path}: {a.shape[1]} columns, expected a period and 100 values")
    return a[:, 0], a[:, 1:]
