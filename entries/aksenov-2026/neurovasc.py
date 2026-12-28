"""Loading and the surrogate-calibrated measures of Aksenov et al. (2026) for dandiset 001689.

Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller, Drobyshevsky & Linsenmeier, "Assessing
chance in neuro-vascular interactions", NeuroImage 121676, doi:10.1016/j.neuroimage.2025.121676.

The dandiset holds, for each of 43 resting-state experiments, two NWB files of processed 2 Hz
series: `PO2_SU_NWB/sub-exp-N/..._ses-su.nwb` (tissue PO2 and the experiment's single units,
1200 samples) and `PO2_LFP_NWB/sub-exp-N/..._ses-lfp.nwb` (tissue PO2 and seven LFP band
envelopes, `lfp_band_1` to `lfp_band_7`, 1191 samples). Files are streamed at the pinned version.
`load_all` keeps what it read in a pickle in the temporary directory, named by the dandiset and
its version, so that the later notebooks of a run read it from there and do not stream the
86 files again (about a minute each).

Where the parameters come from (claims file `claims/aksenov-2026.yaml`, whose criteria cite the
Methods and the code at github.com/eddoubov/AssessingChanceinNeuroVascularInteractions, commit
cb6269c, "Bootstrap Testing Final.ipynb" and PaperCode/NeuronVasomotionFunc.py):

- `WINDOW` 240 samples stepped by 1 (Methods, Rolling window correlation analysis, "240 time
  points (two minutes), with an overlapping window of 239 time points"); windows start at 0 to
  n - 241, as the code's createTimeWindows does (960 windows for single units).
- `MAX_LAG` 10 samples, the unit leading PO2 (Methods, "time lags in the positive direction, up
  to a maximum of 5 s"; code max_tau = 10 and detCorrSigTimeLags). Each window is z-scored, PO2
  is taken from sample 10 of the window and the unit at lag k from sample 10 - k; the kept
  correlation is the signed maximum over lags (code, np.argmax).
- `LFP_SAMPLES` 1190: the code analyses LFP samples 0 to 1190 (end_ind = 1190), 950 windows.
- Lasso: the objective of sklearn's Lasso, (1/2N)||y - Xb||^2 + alpha ||b||_1, with an
  intercept, fitted here by coordinate descent on all windows at once (`lasso_batch`).
  `ALPHA_METHODS` 0.05 is the Methods' objective (1/N)||y - Xb||^2 + lambda ||b||_1 with
  lambda 0.1 (reading L-a); `ALPHA_CODE` 0.1 is the code's Lasso(alpha=0.1) (reading L-b).
  R is the square root of R-squared (Methods, Rolling window regression analysis).
- p-values (`surrogate_pvalues`): `N_SURR` 1000 pairs of AAFT surrogates of the window's
  z-scored series, one PO2 surrogate per pair shared by the units, the signed maximum over the
  same lags, and a two-sided p from the z-score of the observed value against the null's mean
  and SD (Methods, Surrogate testing for p-values; code det_pvalue).
- AAFT (`aaft`): Schreiber and Schmitz (2000) as implemented by pyunicorn's AAFT_surrogates,
  which the code calls, written here in numpy so that it can be seeded and batched.
- Synchronization index (`sync_index`): Li et al. (2007) CMA, Eq. 2 of the Methods. Reading
  K-a (Methods): 1000 surrogates, K from 0.05/M two-sided. Reading K-b (code CMA_Sync): 100
  surrogates smoothed by a 6-point moving average, K from 0.05/M^2 two-sided.
- Participation index PI_i = lambda_1 v_i1^2 (Eq. 3) of the units' covariance in the window.
  Covariances use np.cov (ddof 1) on the z-scored window, as the code's output notebook and
  CMA_Sync do; this scales lambda_1 by 240/239 over a correlation matrix (0.4%).
- Cholesky synchronization of surrogate units (`cholesky_sync`): the Methods' Eq. 5 and 6 and
  the code's Coincidence_Distr_Cholesky. In each window the z-scored surrogate units are
  whitened with the Cholesky factor of their own covariance and coloured with that of the
  recorded units in the same window (z-scored over the whole recording, as the code's X_strd).
"""

from __future__ import annotations

import pickle
import re
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import h5py
import numpy as np
import remfile
from dandi.dandiapi import DandiAPIClient
from scipy import stats

DANDISET_ID = "001689"
DANDISET_VERSION = "0.251225.2239"

FS = 2.0                 # Hz, the files' rate
WINDOW = 240             # samples, 2 min
MAX_LAG = 10             # samples, 5 s
LAGS = np.arange(MAX_LAG + 1)
LFP_SAMPLES = 1190
ALPHA_METHODS = 0.05     # reading L-a
ALPHA_CODE = 0.1         # reading L-b
N_SURR = 1000
BONFERRONI = 0.05
N_BANDS = 7
SU_SURROGATE_MAX = 15    # Methods, "at most 15 surrogate single units"
# Band order of lfp_band_1..7: the code repository's PO2_LFP_Data/README (an outside label,
# see the link claim lfp-band-order-link).
BANDS = ["delta", "theta", "alpha", "beta", "gamma1", "gamma2", "gamma3"]


# --------------------------------------------------------------------------- loading

def asset_urls() -> dict[str, str]:
    """{path: streaming URL} of every NWB file at the pinned version."""
    with DandiAPIClient() as client:
        dandiset = client.get_dandiset(DANDISET_ID, DANDISET_VERSION)
        return {a.path: a.get_content_url(follow_redirects=1, strip_query=True)
                for a in dandiset.get_assets() if a.path.endswith(".nwb")}


def _text(value) -> str:
    value = value[()]
    return value.decode() if isinstance(value, bytes) else str(value)


def load_file(path: str, url: str) -> dict:
    """Every TimeSeries of one file, with its metadata."""
    with h5py.File(remfile.File(url), "r") as f:
        acq = f["acquisition"]
        names = sorted(acq, key=lambda k: (re.sub(r"_\d+$", "", k), int(re.search(r"(\d+)$", k).group(1))
                                            if re.search(r"\d+$", k) else 0))
        out = {
            "path": path,
            "subject_id": _text(f["general/subject/subject_id"]),
            "sex": _text(f["general/subject/sex"]),
            "age": _text(f["general/subject/age"]),
            "strain": _text(f["general/subject/strain"]),
            "species": _text(f["general/subject/species"]),
            "identifier": _text(f["identifier"]),
            "session_description": _text(f["session_description"]),
            "session_start": _text(f["session_start_time"]),
            "series": {},
            "meta": {},
        }
        for k in names:
            ts = acq[k]
            out["series"][k] = ts["data"][:]
            out["meta"][k] = {
                "unit": ts["data"].attrs.get("unit"),
                "description": ts.attrs.get("description"),
                "rate": float(ts["starting_time"].attrs.get("rate")) if "starting_time" in ts else None,
                "starting_time": float(ts["starting_time"][()]) if "starting_time" in ts else None,
                "has_timestamps": "timestamps" in ts,
                "timestamps": (float(ts["timestamps"][0]), float(ts["timestamps"][-1]), len(ts["timestamps"]),
                               float(np.diff(ts["timestamps"][:]).min()), float(np.diff(ts["timestamps"][:]).max()))
                if "timestamps" in ts else None,
            }
    return out


def experiment_number(path: str) -> int:
    return int(re.search(r"sub-exp-(\d+)", path).group(1))


def load_all(workers: int = 8) -> dict:
    """{"su": {exp: file}, "lfp": {exp: file}} for every file in the dandiset, from the cache when there."""
    cache = Path(tempfile.gettempdir()) / f"neurovasc-{DANDISET_ID}-{DANDISET_VERSION}.pkl"
    if cache.is_file():
        with open(cache, "rb") as fh:
            return pickle.load(fh)
    urls = asset_urls()
    with ThreadPoolExecutor(workers) as pool:
        files = list(pool.map(lambda kv: load_file(*kv), sorted(urls.items())))
    data = {"su": {}, "lfp": {}}
    for f in files:
        kind = "su" if f["path"].startswith("PO2_SU_NWB") else "lfp"
        data[kind][experiment_number(f["path"])] = f
    tmp = cache.with_suffix(".tmp")
    with open(tmp, "wb") as fh:
        pickle.dump(data, fh)
    tmp.replace(cache)
    return data


def su_arrays(f: dict) -> tuple[np.ndarray, np.ndarray]:
    """(units, n_samples x M) and PO2 (n_samples) of a single-unit file."""
    keys = [k for k in f["series"] if k.startswith("single_unit_")]
    keys.sort(key=lambda k: int(k.rsplit("_", 1)[1]))
    return np.column_stack([f["series"][k] for k in keys]), np.asarray(f["series"]["tissue_po2"])


def lfp_arrays(f: dict) -> tuple[np.ndarray, np.ndarray]:
    """(bands, n_samples x 7 in the order lfp_band_1..7) and PO2 of an LFP file, cut to LFP_SAMPLES."""
    bands = np.column_stack([f["series"][f"lfp_band_{i}"] for i in range(1, N_BANDS + 1)])
    return bands[:LFP_SAMPLES], np.asarray(f["series"]["tissue_po2"])[:LFP_SAMPLES]


# --------------------------------------------------------------------------- surrogates

def aaft(x: np.ndarray, n: int, rng: np.random.Generator) -> np.ndarray:
    """n AAFT surrogates of each series in x (..., time) -> (n, ..., time).

    pyunicorn's AAFT_surrogates: rank-map to sorted Gaussian noise, randomize Fourier phases
    (each series its own phases), rank-map back to the sorted original values.
    """
    x = np.asarray(x, dtype=float)
    shape = (n,) + x.shape
    t = x.shape[-1]
    gauss = np.sort(rng.standard_normal(shape), axis=-1)
    ranks = np.broadcast_to(np.argsort(np.argsort(x, axis=-1), axis=-1), shape)
    rescaled = np.take_along_axis(gauss, ranks, axis=-1)
    spec = np.fft.rfft(rescaled, axis=-1)
    spec *= np.exp(1j * rng.uniform(0, 2 * np.pi, spec.shape))
    order = np.argsort(np.fft.irfft(spec, n=t, axis=-1), axis=-1)
    out = np.empty(shape)
    np.put_along_axis(out, order, np.broadcast_to(np.sort(x, axis=-1), shape), axis=-1)
    return out


# --------------------------------------------------------------------------- windows

def zscore(a: np.ndarray, axis: int = 0) -> np.ndarray:
    return (a - a.mean(axis=axis, keepdims=True)) / a.std(axis=axis, keepdims=True)


def window_starts(n: int) -> np.ndarray:
    return np.arange(n - WINDOW)


def windows(a: np.ndarray, starts: np.ndarray) -> np.ndarray:
    """(n_samples, ...) -> (n_windows, WINDOW, ...)."""
    idx = starts[:, None] + np.arange(WINDOW)[None, :]
    return a[idx]


def lagged_corr(xw: np.ndarray, yw: np.ndarray) -> np.ndarray:
    """Pearson correlation of PO2 (from sample MAX_LAG) with each unit at lags 0..MAX_LAG.

    xw (..., WINDOW, M) z-scored units, yw (..., WINDOW) z-scored PO2 -> (..., M, n_lags).
    """
    n = WINDOW - MAX_LAG
    y = yw[..., MAX_LAG:]
    y = y - y.mean(axis=-1, keepdims=True)
    y = y / np.sqrt((y ** 2).sum(axis=-1, keepdims=True))
    out = []
    for k in LAGS:
        x = xw[..., MAX_LAG - k:MAX_LAG - k + n, :]
        x = x - x.mean(axis=-2, keepdims=True)
        x = x / np.sqrt((x ** 2).sum(axis=-2, keepdims=True))
        out.append(np.einsum("...tm,...t->...m", x, y))
    return np.stack(out, axis=-1)


def best_lag(corr: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Signed maximum over lags and its lag index (code: np.argmax, not the absolute value)."""
    k = corr.argmax(axis=-1)
    return np.take_along_axis(corr, k[..., None], axis=-1)[..., 0], k


def shifted_design(xw: np.ndarray, lag: np.ndarray) -> np.ndarray:
    """Units at their best lag: xw (W, WINDOW, M), lag (W, M) -> (W, WINDOW - MAX_LAG, M)."""
    n = WINDOW - MAX_LAG
    idx = (MAX_LAG - lag)[:, None, :] + np.arange(n)[None, :, None]
    return np.take_along_axis(xw, idx, axis=1)


def lasso_batch(X: np.ndarray, y: np.ndarray, alpha: float, max_iter: int = 2000,
                tol: float = 1e-10) -> tuple[np.ndarray, np.ndarray]:
    """Lasso with intercept, as sklearn's, for a batch: X (B, n, M), y (B, n) -> (coef (B, M), R^2 (B,))."""
    Xc = X - X.mean(axis=1, keepdims=True)
    yc = y - y.mean(axis=1, keepdims=True)
    n = X.shape[1]
    G = np.einsum("bti,btj->bij", Xc, Xc) / n
    c = np.einsum("bti,bt->bi", Xc, yc) / n
    B, M = c.shape
    b = np.zeros((B, M))
    diag = np.einsum("bii->bi", G)
    for _ in range(max_iter):
        delta = 0.0
        for j in range(M):
            rho = c[:, j] - np.einsum("bk,bk->b", G[:, j, :], b) + diag[:, j] * b[:, j]
            new = np.sign(rho) * np.maximum(np.abs(rho) - alpha, 0.0) / np.where(diag[:, j] > 0, diag[:, j], 1.0)
            delta = max(delta, float(np.max(np.abs(new - b[:, j]))))
            b[:, j] = new
        if delta < tol:
            break
    syy = (yc ** 2).sum(axis=1) / n
    r2 = (2 * np.einsum("bi,bi->b", b, c) - np.einsum("bi,bij,bj->b", b, G, b)) / syy
    return b, np.clip(r2, 0.0, None)


def rolling_analysis(x: np.ndarray, y: np.ndarray, alphas=(ALPHA_METHODS, ALPHA_CODE),
                     sync: np.ndarray | None = None) -> dict:
    """Rolling-window max-lag correlations and Lasso R for one experiment.

    x (n, M) units or bands, y (n,) PO2. With `sync` (n, M), the recorded units of the same
    experiment, the surrogate units of each window are Cholesky-synchronized to them first.
    Returns the window starts, the z-scored windows used, the signed max correlations (W, M),
    their lags, and for each alpha the Lasso R (W,).
    """
    starts = window_starts(len(y))
    xw = zscore(windows(x, starts), axis=1)
    yw = zscore(windows(y, starts), axis=1)
    if sync is not None:
        xw = cholesky_sync(xw, windows(zscore(sync), starts))
    corr = lagged_corr(xw, yw)
    r, lag = best_lag(corr)
    design = shifted_design(xw, lag)
    target = yw[:, MAX_LAG:]
    out = {"starts": starts, "xw": xw, "yw": yw, "r": r, "lag": lag, "R": {}}
    for a in alphas:
        _, r2 = lasso_batch(design, target, a)
        out["R"][a] = np.sqrt(r2)
    return out


def cholesky_sync(xw: np.ndarray, actual_w: np.ndarray) -> np.ndarray:
    """Whiten each window's units with their own Cholesky factor and colour them with the recorded ones'.

    xw (W, WINDOW, M) z-scored surrogate units; actual_w (W, WINDOW, M) recorded units. Columns
    with zero variance are left as zeros, as the code does.
    """
    out = np.zeros_like(xw)
    full = (xw.var(axis=1) > 0).all(axis=1) & (actual_w.var(axis=1) > 0).all(axis=1)
    if full.any():
        def chol(a):
            ac = a - a.mean(axis=1, keepdims=True)
            return np.linalg.cholesky(np.einsum("wti,wtj->wij", ac, ac) / (WINDOW - 1))
        white = np.linalg.solve(chol(xw[full]), np.swapaxes(xw[full], 1, 2))
        out[full] = np.swapaxes(chol(actual_w[full]) @ white, 1, 2)
    for w in np.flatnonzero(~full):
        a = actual_w[w]
        s = xw[w]
        ok = (s.var(axis=0) > 0) & (a.var(axis=0) > 0)
        s, a = s[:, ok], a[:, ok]
        Ls = np.linalg.cholesky(np.cov(s.T))
        La = np.linalg.cholesky(np.cov(a.T))
        white = np.linalg.solve(Ls, s.T)
        out[w][:, ok] = (La @ white).T
    return out


def surrogate_pvalues(xw: np.ndarray, yw: np.ndarray, observed: np.ndarray, rng: np.random.Generator,
                      n: int = N_SURR) -> np.ndarray:
    """Two-sided p of each unit's signed max-lag correlation in one window (code det_pvalue).

    xw (WINDOW, M), yw (WINDOW,), observed (M,). The null comes from n AAFT surrogate pairs.
    """
    sx = aaft(xw.T, n, rng)                 # (n, M, WINDOW)
    sy = aaft(yw, n, rng)                   # (n, WINDOW)
    null, _ = best_lag(lagged_corr(np.swapaxes(sx, 1, 2), sy))   # (n, M)
    z = (observed - null.mean(axis=0)) / null.std(axis=0)
    return 2 * (1 - stats.norm.cdf(np.abs(z)))


def all_window_pvalues(x: np.ndarray, y: np.ndarray, seed, screen: int = 100, factor: float = 10.0,
                       chunk: int = 40) -> dict:
    """The W-b test: the p of every unit in every window, for one experiment.

    Every window is first tested with `screen` surrogate pairs; the windows where a unit's p falls
    below `factor` times its Bonferroni level 0.05/M are tested again with the full N_SURR, and
    their p replaces the screen's. A unit whose screened p is ten times the level would need its
    null's SD misjudged by far more than 100 surrogates allow to pass, so this only saves time (an
    assumption of this attempt, shown in the notebook by the margin of the screened windows).
    """
    rng = np.random.default_rng(seed)
    starts = window_starts(len(y))
    xw = zscore(windows(x, starts), axis=1)
    yw = zscore(windows(y, starts), axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        r, _ = best_lag(lagged_corr(xw, yw))
        M = x.shape[1]
        p = np.ones_like(r)
        for s in range(0, len(starts), chunk):
            sl = slice(s, s + chunk)
            sx = aaft(np.swapaxes(xw[sl], 1, 2), screen, rng)      # (n, W, M, T)
            sy = aaft(yw[sl], screen, rng)                         # (n, W, T)
            null, _ = best_lag(lagged_corr(np.swapaxes(sx, 2, 3), sy))   # (n, W, M)
            z = (r[sl] - null.mean(axis=0)) / null.std(axis=0)
            p[sl] = 2 * stats.norm.sf(np.abs(z))
        level = BONFERRONI / M
        near = p < factor * level
        redo = np.flatnonzero(near.any(axis=1))
        screened = p.copy()
        for w in redo:
            u = np.flatnonzero(near[w])
            p[w, u] = surrogate_pvalues(xw[w][:, u], yw[w], r[w, u], rng)
    p = np.where(np.isnan(p), 1.0, p)
    return {"r": r, "p": p, "screened": screened, "redone": redo, "level": level}


def best_window_test(res: dict, alpha: float, rng: np.random.Generator) -> dict:
    """The W-a test: p of every unit at the window of largest Lasso R."""
    w = int(np.argmax(res["R"][alpha]))
    p = surrogate_pvalues(res["xw"][w], res["yw"][w], res["r"][w], rng)
    return {"window": w, "p": p, "r": res["r"][w], "R": float(res["R"][alpha][w])}


# --------------------------------------------------------------------------- surrogate experiments

def su_surrogate_experiment(x: np.ndarray, y: np.ndarray, seed, alphas=(ALPHA_METHODS, ALPHA_CODE),
                            presync: bool = False) -> dict:
    """One surrogate single-unit experiment (Methods, Surrogate testing for Bonferroni correlated
    experiments, and Simulation of neuronal synchronization; code Coincidence_Distr_Cholesky).

    x (n, M) the drawn experiment's units, y (n,) its PO2. At most SU_SURROGATE_MAX units are drawn
    uniformly without replacement; AAFT surrogates of the whole PO2 (z-scored, as the code) and of
    each unit; in each window the surrogate units are Cholesky-synchronized to the recorded units;
    W-a test at the best-fit window for each alpha. The null of the p-value is built from the
    synchronized window that gave the correlation (Methods; the code builds it from the window
    before synchronization). Returns per alpha the smallest p and whether any unit passes 0.05/M.
    With `presync`, also the same test with the code's null, built from the surrogate window before
    synchronization (`sig_presync`, `p_min_presync`); its draws come after the others, so the
    Methods' result is unchanged.
    """
    rng = np.random.default_rng(seed)
    M = x.shape[1]
    if M > SU_SURROGATE_MAX:
        x = x[:, np.sort(rng.choice(M, SU_SURROGATE_MAX, replace=False))]
    m = x.shape[1]
    sy = aaft(zscore(y), 1, rng)[0]
    sx = aaft(x.T, 1, rng)[0].T
    res = rolling_analysis(sx, sy, alphas, sync=x)
    out = {"n_units": M, "m": m, "sig": {}, "p_min": {}}
    done = {}
    for a in alphas:
        w = int(np.argmax(res["R"][a]))
        if w not in done:
            done[w] = surrogate_pvalues(res["xw"][w], res["yw"][w], res["r"][w], rng)
        p = done[w]
        out["sig"][a] = bool((p < BONFERRONI / m).any())
        out["p_min"][a] = float(p.min())
    if presync:
        out["sig_presync"], out["p_min_presync"] = {}, {}
        done = {}
        for a in alphas:
            w = int(np.argmax(res["R"][a]))
            if w not in done:
                xw0, yw0 = window_data(sx, sy, int(res["starts"][w]))
                done[w] = surrogate_pvalues(xw0, yw0, res["r"][w], rng)
            p = done[w]
            out["sig_presync"][a] = bool((p < BONFERRONI / m).any())
            out["p_min_presync"][a] = float(p.min())
    return out


def lfp_surrogate_experiment(band: np.ndarray, y: np.ndarray, seed, alphas=(ALPHA_METHODS, ALPHA_CODE)) -> dict:
    """One surrogate LFP experiment for one band (Methods, LFP band data analysis; code
    Coincidence_Distr with create_simulation): AAFT of the whole PO2 (z-scored) and band series,
    best window by Lasso R, then the surrogate p-value there, Bonferroni over the seven bands."""
    rng = np.random.default_rng(seed)
    sy = aaft(zscore(y), 1, rng)[0]
    sb = aaft(band, 1, rng)[0]
    res = rolling_analysis(sb[:, None], sy, alphas)
    out = {"sig": {}, "p": {}}
    done = {}
    for a in alphas:
        w = int(np.argmax(res["R"][a]))
        if w not in done:
            done[w] = float(surrogate_pvalues(res["xw"][w], res["yw"][w], res["r"][w], rng)[0])
        out["p"][a] = done[w]
        out["sig"][a] = bool(done[w] < BONFERRONI / N_BANDS)
    return out


def recorded_su_experiment(x: np.ndarray, y: np.ndarray, seed, alphas=(ALPHA_METHODS, ALPHA_CODE)) -> dict:
    """The recorded single units of one experiment: rolling analysis and the W-a test per alpha.

    Returns the per-window correlations, lags and Lasso R, and per alpha the best window, the
    units' correlations and p there, and the significant units (p < 0.05/M)."""
    rng = np.random.default_rng(seed)
    with np.errstate(invalid="ignore", divide="ignore"):
        res = rolling_analysis(x, y, alphas)
        out = {"M": x.shape[1], "r": res["r"], "lag": res["lag"], "R": res["R"], "test": {}}
        done = {}
        for a in alphas:
            w = int(np.argmax(res["R"][a]))
            if w not in done:
                done[w] = surrogate_pvalues(res["xw"][w], res["yw"][w], res["r"][w], rng)
            p = np.where(np.isnan(done[w]), 1.0, done[w])
            out["test"][a] = {"window": w, "p": p, "r": res["r"][w], "R": float(res["R"][a][w]),
                              "sig": p < BONFERRONI / x.shape[1]}
    return out


def recorded_lfp_experiment(bands: np.ndarray, y: np.ndarray, seed, alphas=(ALPHA_METHODS, ALPHA_CODE)) -> dict:
    """The seven recorded bands of one experiment, each on its own: best window by Lasso R and
    the surrogate p of the band's correlation there, per alpha."""
    rng = np.random.default_rng(seed)
    out = {}
    for b in range(bands.shape[1]):
        res = rolling_analysis(bands[:, b:b + 1], y, alphas)
        out[b] = {}
        for a in alphas:
            w = int(np.argmax(res["R"][a]))
            p = float(surrogate_pvalues(res["xw"][w], res["yw"][w], res["r"][w], rng)[0])
            out[b][a] = {"window": w, "r": float(res["r"][w, 0]), "lag": int(res["lag"][w, 0]),
                         "R": float(res["R"][a][w]), "p": p, "sig": p < BONFERRONI / N_BANDS}
    return out


def surrogate_draws(n_exp: int, n_iter: int, seed) -> np.ndarray:
    """(n_iter, n_exp) experiment indices drawn uniformly with replacement (Methods)."""
    return np.random.default_rng(seed).integers(0, n_exp, size=(n_iter, n_exp))


def run_parallel(func, jobs: list, workers: int = 4) -> list:
    """Run func(*job) for every job in worker processes, one BLAS thread each, in order."""
    import os
    from concurrent.futures import ProcessPoolExecutor
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[k] = "1"
    import multiprocessing
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:
        return list(pool.map(func, *zip(*jobs), chunksize=max(1, len(jobs) // (workers * 8))))


# --------------------------------------------------------------------------- binomial and MAP

def map_estimate(counts, n_exp: int = 43) -> float:
    """MAP of p_null after sequential Beta updating from a uniform prior (Methods, Eq. 4)."""
    counts = np.asarray(counts)
    return float(counts.sum() / (n_exp * len(counts)))


def credible_interval(counts, n_exp: int = 43) -> tuple[float, float]:
    counts = np.asarray(counts)
    a, b = 1 + counts.sum(), 1 + n_exp * len(counts) - counts.sum()
    return float(stats.beta.ppf(0.025, a, b)), float(stats.beta.ppf(0.975, a, b))


def binomial_p(z_obs: int, p_null: float, n_exp: int = 43) -> float:
    """One-sided P(Z_null >= z_obs), Z_null ~ B(n_exp, p_null)."""
    return float(stats.binom.sf(z_obs - 1, n_exp, p_null))


# --------------------------------------------------------------------------- synchronization

def _eig_desc(cov: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    vals, vecs = np.linalg.eigh(cov)
    return vals[..., ::-1], vecs[..., ::-1]


def moving_average(a: np.ndarray, w: int = 6, axis: int = -1) -> np.ndarray:
    """Trailing 6-point moving average, 'valid' part (code smooth_mat)."""
    c = np.cumsum(np.moveaxis(a, axis, -1), axis=-1)
    c = np.concatenate([np.zeros(c.shape[:-1] + (1,)), c], axis=-1)
    return np.moveaxis((c[..., w:] - c[..., :-w]) / w, -1, axis)


def sync_index(xw: np.ndarray, rng: np.random.Generator, reading: str = "K-a") -> dict:
    """SI (Eq. 2) and PI (Eq. 3) of one window of z-scored units xw (WINDOW, M).

    K-a: 1000 surrogates, K = z(1 - 0.05/M/2). K-b: 100 surrogates smoothed by a 6-point moving
    average, K = z(1 - 0.05/M^2/2) (code CMA_Sync with alpha 0.05/M passed in).
    """
    M = xw.shape[1]
    vals, vecs = _eig_desc(np.cov(xw.T))
    n, a = (1000, BONFERRONI / M) if reading == "K-a" else (100, BONFERRONI / M ** 2)
    s = aaft(xw.T, n, rng)                          # (n, M, WINDOW)
    if reading == "K-b":
        s = moving_average(s, 6, axis=-1)
    sc = s - s.mean(axis=-1, keepdims=True)
    cov = np.einsum("nit,njt->nij", sc, sc) / (s.shape[-1] - 1)
    lam = np.linalg.eigvalsh(cov)[:, -1]
    mean, sd = lam.mean(), lam.std()
    K = stats.norm.ppf(1 - a / 2)
    si = (vals[0] - mean) / (M - mean) if vals[0] > mean + K * sd else 0.0
    return {"SI": float(si), "lambda1": float(vals[0]), "null_mean": float(mean), "null_sd": float(sd),
            "PI": vals[0] * vecs[:, 0] ** 2}


def participation(xw: np.ndarray) -> np.ndarray:
    """PI_i = lambda_1 v_i1^2 (Eq. 3) from the covariance of the window's z-scored units."""
    vals, vecs = _eig_desc(np.cov(xw.T))
    return vals[0] * vecs[:, 0] ** 2


def cluster_fits(xw: np.ndarray, yw: np.ndarray, lag: np.ndarray, alpha: float, threshold: float) -> dict:
    """Lasso R of PO2 on the participating (PI > threshold) and the non-participating units.

    Methods, Statistical test for limited synchronization: each cluster's units at the lag of
    their maximum correlation in the window, as in the rolling regression. An empty cluster has
    R None."""
    pi = participation(xw)
    part = pi > threshold
    out = {"PI": pi, "n_part": int(part.sum()), "n_non": int((~part).sum())}
    for name, sel in (("part", part), ("non", ~part)):
        if not sel.any():
            out[name] = None
            continue
        design = shifted_design(xw[None][:, :, sel], lag[None][:, sel])
        _, r2 = lasso_batch(design, yw[None, MAX_LAG:], alpha)
        out[name] = float(np.sqrt(r2[0]))
    return out


def window_data(x: np.ndarray, y: np.ndarray, start: int) -> tuple[np.ndarray, np.ndarray]:
    """The z-scored units and PO2 of the window starting at `start`."""
    return zscore(x[start:start + WINDOW]), zscore(y[start:start + WINDOW])


# --------------------------------------------------------------------------- MUA model

def mua_model(unit_windows: np.ndarray, rng: np.random.Generator, sizes: np.ndarray, rho: float = 0.5,
              negative_share: float = 0.0, q: int = 90, n_iter: int = 1000, batch: int = 100) -> np.ndarray:
    """Mean correlation of a reference unit with model MUA for each synchronized sample size.

    Methods, MUA analysis: Q = 90 AAFT surrogates of units drawn uniformly from the window's units
    (unit_windows (WINDOW, M)), MUA the sum weighted by U[0, 1] draws, a sample of the first s
    surrogates (the reference unit is the first) synchronized by Cholesky to pairwise rho; with
    negative_share > 0 the last share of the sample is negatively correlated (-rho) with the rest
    and +rho within itself. The same surrogate matrix and weights are used for every size within an
    iteration (a reading; the Methods say only that sizes are increased).
    """
    M = unit_windows.shape[1]
    out = np.zeros((len(sizes),))
    done = 0
    while done < n_iter:
        nb = min(batch, n_iter - done)
        pick = rng.integers(0, M, size=(nb, q))
        base = unit_windows.T[pick]                               # (nb, q, WINDOW)
        surr = aaft(base, 1, rng)[0]
        surr = zscore(surr, axis=-1)
        weights = rng.uniform(0, 1, size=(nb, q))
        for i, s in enumerate(sizes):
            x = surr.copy()
            if s >= 2:
                n_neg = int(round(negative_share * s))
                sign = np.ones(s)
                if n_neg:
                    sign[s - n_neg:] = -1
                target = rho * np.outer(sign, sign)
                np.fill_diagonal(target, 1.0)
                La = np.linalg.cholesky(target)
                sub = x[:, :s, :]
                subc = sub - sub.mean(axis=-1, keepdims=True)
                cov = np.einsum("bit,bjt->bij", subc, subc) / (WINDOW - 1)
                Ls = np.linalg.cholesky(cov)
                white = np.linalg.solve(Ls, subc)
                x[:, :s, :] = np.einsum("ij,bjt->bit", La, white)
            mua = np.einsum("bq,bqt->bt", weights, x)
            ref = x[:, 0, :]
            rc = ref - ref.mean(axis=-1, keepdims=True)
            mc = mua - mua.mean(axis=-1, keepdims=True)
            corr = (rc * mc).sum(-1) / np.sqrt((rc ** 2).sum(-1) * (mc ** 2).sum(-1))
            out[i] += corr.sum()
        done += nb
    return out / n_iter


MUA_SIZES = np.arange(1, 64)    # synchronized sample sizes 1 to 63 of 90 (to 70%), for time


def mua_curves(unit_window: np.ndarray, seed, n_iter: int = 1000) -> dict:
    """Mean reference-unit to MUA correlation by synchronized sample size, rho 0.5, for all
    units positive and for 25% of the sample negative (Figure 4A and 4B); the generator for the
    second case is [seed, 1] (seed a list is extended)."""
    base = list(seed) if isinstance(seed, (list, tuple)) else [seed]
    pos = mua_model(unit_window, np.random.default_rng(base + [0]), MUA_SIZES, n_iter=n_iter)
    mixed = mua_model(unit_window, np.random.default_rng(base + [1]), MUA_SIZES, negative_share=0.25, n_iter=n_iter)
    return {"sizes": MUA_SIZES, "positive": pos, "mixed": mixed}


def threshold_fraction(sizes: np.ndarray, curve: np.ndarray, level: float = 0.6, q: int = 90) -> float:
    """Smallest synchronized fraction of the Q units whose mean correlation reaches `level` (NaN if none)."""
    hit = np.flatnonzero(curve >= level)
    return float(sizes[hit[0]] / q) if len(hit) else float("nan")
