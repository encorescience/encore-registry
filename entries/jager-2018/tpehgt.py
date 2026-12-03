"""Loading and measures for the Term-Preterm EHG DataSet with Tocogram (PhysioNet tpehgt 1.0.0).

Jager, Libensek, Gersak (2018), "Characterization and automatic classification of preterm and
term uterine records", PLoS ONE, doi:10.1371/journal.pone.0202125.

Each of the 31 records holds eight channels at 20 Hz in mV: the raw signals EHG1, EHG2, EHG3
and TOCO (the paper's S1, S2, S3 and TOCO), and each of them filtered by the depositors
("<name>_Butter-4-bi-0.08-5"). The annotation file `atr` marks contraction intervals (BC to EC)
and dummy intervals (BD to ED); the header comments give the record type, the week of delivery
(`Gestation`) and the week of recording (`Rectime`). Files are streamed from PhysioNet at the
pinned version and checked against SHA256SUMS.txt; nothing is written to disk.

Where the parameters come from. The labels M1 to M9 and O1 to O9 are those of the claims file,
claims/jager-2018.yaml, which cites the paper for each.

- Bands B0 to B3 (M1): Methods, "Feature extraction technique and features".
- Filters (M2, O2): Methods, "Proposed method for predicting preterm birth": "fourth-order
  band-pass digital Butterworth filters ... applied bi-directionally", one for 0.08 to 5.0 Hz
  (R0-3) and one per band (R0 to R3), applied to the whole record before the intervals are cut.
  `FILTER_ORDER` 4 is scipy's order of the band-pass design (four poles per band edge), reading
  O2(a), which gives the stated roll-off of -80 dB per decade and agrees best with the
  depositors' own filtered channels (shown in the notebook); order 2 is reading O2(b).
- Sample entropy (M3, O1): Methods, "Sample entropy": m = 3, r = 0.15, a match when the
  maximum absolute difference is at most r. Templates of length m and m + 1 are both taken from
  the first N - m positions (Richman and Moorman), a standard choice. `r_mode` "std" is reading
  O1(a), r = 0.15 times the standard deviation of the segment, the usual convention; "abs" is
  O1(b), r = 0.15 in the signal's physical units (mV); "digital" is O1(b) in the units the
  values are stored in, r = 0.15 analog-to-digital units, i.e. 0.15 / gain mV, where the gain
  is 819 per mV in the records of pregnant women and 13107 per mV in those of non-pregnant women.
  "mv819" is a variant of it that keeps one tolerance in mV for every record, 0.15 / 819 mV (the
  digital tolerance of the pregnant records), so that the non-pregnant records are not compared
  at a tolerance 16 times smaller only because they were stored at another gain.
  `sample_entropy_sorted` counts the same pairs as `sample_entropy` (the notebooks check that
  they agree); it is faster when many templates match, as with r = 0.15 SD on whole records.
  Where no pair of templates of length m + 1 matches, the sample entropy is undefined (NaN
  here); the notebooks say how each reading treats such values (an assumption).
- Spectrum (M4, O3): Methods, "Peak amplitude of normalized power spectrum": Hanning window,
  Fourier transform, power as the squared magnitude, moving average over 0.1 Hz, normalized by
  the maximum from 0 to fs/2. The FFT length is not given (O3); the standard choice is the
  segment length, with zero padding to the next power of two as a variant (`nfft="pow2"`). The
  moving average spans the odd number of bins nearest 0.1 Hz, centred, a standard choice. MF is
  the frequency at which the cumulative power within the band reaches half of the band's total;
  PA is the maximum of the normalized spectrum within the band; band edges are inclusive.
- Labor groups (M5, O4): Results, "Characterization ...", paragraph 1: delivery within three
  weeks of recording is labor. `labor_rule` "<3" or "<=3" are the readings of O4.
- Bhattacharyya criterion (M7, O8): for one feature and two classes under a normal assumption,
  (m1 - m2)^2 / (4 (v1 + v2)) + 0.5 ln((v1 + v2) / (2 sqrt(v1 v2))), the quantity MATLAB's
  rankfeatures reports under this name (reading O8).
- Balancing (M6, O5): SMOTE with k = 5 neighbours (imbalanced-learn), a standard choice, on the
  features of the task as they are (not standardized), seeded per claim.
- QDA (M8): class means and covariances, priors from the class counts; a ridge of 1e-9 times the
  mean variance is added to each covariance only for numerical stability, a standard choice.
- Feature selection (M9): Methods, "Assessing separability ...", paragraphs 2 and 3, as
  `sfs_aggregate` describes.
"""

from __future__ import annotations

import hashlib
import io
import re
import time
import warnings

import fsspec
import numba
import numpy as np
import pandas as pd
import scipy.signal as ss
import wfdb
from scipy.spatial import cKDTree

SLUG = "tpehgt"
VERSION = "1.0.0"
PN_DIR = f"{SLUG}/{VERSION}"
BASE_URL = f"https://physionet.org/files/{SLUG}/{VERSION}/"
# SHA-256 of SHA256SUMS.txt, from the registry's target list (targets/physionet.json).
SUMS_SHA256 = "d5af6dcab7758b1d053c8c26770e31a704db25f54b8f9415257b756b61c57dee"

FS = 20.0
SIGNALS = ["S1", "S2", "S3", "TOCO"]
RAW_CHANNEL = {"S1": "EHG1", "S2": "EHG2", "S3": "EHG3", "TOCO": "TOCO"}
BANDS = {"B0": (0.08, 1.0), "B1": (1.0, 2.2), "B2": (2.2, 3.5), "B3": (3.5, 5.0)}
FULL_BAND = (0.08, 5.0)
FILTER_ORDER = 4
SE_M, SE_R = 3, 0.15
SMOOTH_HZ = 0.1
# 11 features per signal: SE and MF in B0 to B3, PA in B1 to B3 (PA of B0 dropped), in the
# column order of the paper's Tables 4 and 6.
FEATURES = ["SE_B0", "MF_B0", "SE_B1", "MF_B1", "PA_B1", "SE_B2", "MF_B2", "PA_B2",
            "SE_B3", "MF_B3", "PA_B3"]

warnings.filterwarnings("ignore", category=FutureWarning, module="wfdb")
warnings.filterwarnings("ignore", category=DeprecationWarning)


# ---------------------------------------------------------------- reading

def retry(fn, *args, tries: int = 6, wait: float = 10.0):
    """Call fn(*args), retrying when PhysioNet answers with a transient error (502 and the like);
    the last failure is raised."""
    for k in range(tries):
        try:
            return fn(*args)
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(wait * (k + 1))


def _read_bytes(path: str) -> bytes:
    def read():
        with fsspec.open(BASE_URL + path, "rb", block_size=2**20) as f:
            return f.read()
    return retry(read)


def checksums() -> dict[str, str]:
    """SHA256SUMS.txt of the pinned version, itself checked against the target list."""
    data = _read_bytes("SHA256SUMS.txt")
    assert hashlib.sha256(data).hexdigest() == SUMS_SHA256, "SHA256SUMS.txt differs"
    out = {}
    for line in data.decode().splitlines():
        if line.strip():
            h, p = line.split(None, 1)
            out[p.strip()] = h
    return out


def record_names() -> list[str]:
    return _read_bytes("RECORDS").decode().split()


def verify(paths: list[str], sums: dict[str, str]) -> pd.DataFrame:
    """Read each file whole and compare its SHA-256 with the published list."""
    rows = []
    for p in paths:
        h = hashlib.sha256(_read_bytes(p)).hexdigest()
        rows.append({"file": p, "sha256": h, "matches": h == sums.get(p)})
    return pd.DataFrame(rows)


def _comments(header) -> dict[str, str]:
    out = {}
    for c in header.comments:
        parts = re.split(r"\s+", c.strip(), maxsplit=1)
        if len(parts) == 2:
            out[parts[0]] = parts[1].strip()
    return out


def load_record(name: str) -> dict:
    """One record: raw and stored filtered signals (mV), header fields and intervals."""
    rec = retry(lambda: wfdb.rdrecord(name, pn_dir=PN_DIR))
    ann = retry(lambda: wfdb.rdann(name, "atr", pn_dir=PN_DIR))
    info = _comments(rec)
    sig = pd.DataFrame(rec.p_signal, columns=rec.sig_name)
    intervals = []
    open_ = {}
    for s, note in zip(ann.sample, ann.aux_note):
        note = note.strip()
        kind = {"C": "contraction", "D": "dummy"}[note[1]]
        if note[0] == "B":
            open_[kind] = int(s)
        else:
            intervals.append({"record": name, "type": kind, "start": open_.pop(kind),
                              "end": int(s)})
    assert not open_, f"unclosed interval in {name}"
    rectype = info.get("RecType")
    return {
        "name": name, "signal": sig, "units": rec.units, "gain": rec.adc_gain,
        "fs": rec.fs, "n": rec.sig_len, "rectype": rectype,
        "gestation": pd.to_numeric(info.get("Gestation"), errors="coerce"),
        "rectime": pd.to_numeric(info.get("Rectime"), errors="coerce"),
        "intervals": pd.DataFrame(intervals), "header": info,
    }


# ---------------------------------------------------------------- filtering and features

def bandpass(x: np.ndarray, band: tuple[float, float], order: int = FILTER_ORDER) -> np.ndarray:
    sos = ss.butter(order, band, btype="band", fs=FS, output="sos")
    return ss.sosfiltfilt(sos, x)


def sample_entropy(x: np.ndarray, m: int = SE_M, r: float = SE_R, r_mode: str = "std") -> float:
    """Sample entropy with Chebyshev distance and matches at distance <= r."""
    x = np.asarray(x, float)
    tol = r * np.std(x) if r_mode == "std" else r
    n = len(x)
    counts = []
    for mm in (m, m + 1):
        emb = np.lib.stride_tricks.sliding_window_view(x, mm)[: n - m]
        tree = cKDTree(emb)
        c = tree.count_neighbors(tree, tol, p=np.inf)
        counts.append((c - len(emb)) / 2)  # pairs i < j
    b, a = counts
    if a == 0 or b == 0:
        return np.nan
    return float(-np.log(a / b))


@numba.njit(cache=False)
def _pair_counts(emb, tol):
    """Pairs i < j of rows of `emb` (sorted by its first column) within `tol` (Chebyshev) in the
    first m columns (b) and in all m + 1 columns (a)."""
    K, m1 = emb.shape
    b = 0
    a = 0
    for i in range(K):
        for j in range(i + 1, K):
            if emb[j, 0] - emb[i, 0] > tol:
                break
            ok = True
            for c in range(1, m1 - 1):
                if abs(emb[i, c] - emb[j, c]) > tol:
                    ok = False
                    break
            if ok:
                b += 1
                if abs(emb[i, m1 - 1] - emb[j, m1 - 1]) <= tol:
                    a += 1
    return b, a


def sample_entropy_sorted(x: np.ndarray, m: int = SE_M, r: float = SE_R, r_mode: str = "std") -> float:
    """As `sample_entropy`, counting pairs over templates sorted by their first value."""
    x = np.asarray(x, float)
    tol = r * np.std(x) if r_mode == "std" else r
    emb = np.lib.stride_tricks.sliding_window_view(x, m + 1)[: len(x) - m]
    emb = np.ascontiguousarray(emb[np.argsort(emb[:, 0], kind="stable")])
    b, a = _pair_counts(emb, tol)
    if a == 0 or b == 0:
        return np.nan
    return float(-np.log(a / b))


def spectrum(x: np.ndarray, nfft: str = "n") -> tuple[np.ndarray, np.ndarray]:
    """Normalized, smoothed power spectrum (frequencies in Hz, values from 0 to 1)."""
    x = np.asarray(x, float)
    n = len(x)
    L = n if nfft == "n" else int(2 ** np.ceil(np.log2(n)))
    X = np.fft.rfft(x * np.hanning(n), L)
    P = np.abs(X) ** 2
    f = np.arange(len(P)) * FS / L
    w = max(1, int(round(SMOOTH_HZ / (FS / L))))
    if w % 2 == 0:
        w += 1
    P = np.convolve(P, np.ones(w) / w, mode="same")
    return f, P / P.max()


def band_measures(f: np.ndarray, P: np.ndarray, band: tuple[float, float]) -> dict:
    sel = (f >= band[0]) & (f <= band[1])
    fb, pb = f[sel], P[sel]
    c = np.cumsum(pb)
    mf = fb[np.searchsorted(c, c[-1] / 2)]
    return {"MF": float(mf), "PA": float(pb.max()), "peak_f": float(fb[np.argmax(pb)])}


def filtered_record(rec: dict, order: int = FILTER_ORDER) -> dict[str, dict[str, np.ndarray]]:
    """R0-3 and R0 to R3 of each signal, filtered over the whole record (M2)."""
    out = {}
    for s in SIGNALS:
        x = rec["signal"][RAW_CHANNEL[s]].to_numpy()
        d = {"R03": bandpass(x, FULL_BAND, order)}
        for b, edges in BANDS.items():
            d[b] = bandpass(x, edges, order)
        out[s] = d
    return out


SE_PREFIX = {"std": "SE", "abs": "SEabs", "digital": "SEdig", "mv819": "SEmv"}
PREGNANT_GAIN = 819.0


def interval_features(rec: dict, order: int = FILTER_ORDER, nfft: str = "n",
                      r_modes=("std", "abs", "digital", "mv819"), stored_r03: bool = False) -> pd.DataFrame:
    """One row per interval and signal: SE (the O1 readings), MF, PA and peak frequency."""
    filt = filtered_record(rec, order)
    rows = []
    for _, iv in rec["intervals"].iterrows():
        a, e = iv["start"], iv["end"]
        for s in SIGNALS:
            row = {"record": rec["name"], "type": iv["type"], "start": a, "end": e, "signal": s}
            r03 = (rec["signal"][RAW_CHANNEL[s] + "_Butter-4-bi-0.08-5"].to_numpy()
                   if stored_r03 else filt[s]["R03"])
            f, P = spectrum(r03[a:e], nfft)
            for b, edges in BANDS.items():
                bm = band_measures(f, P, edges)
                row[f"MF_{b}"] = bm["MF"]
                row[f"PA_{b}"] = bm["PA"]
                row[f"peakf_{b}"] = bm["peak_f"]
                gain = rec["gain"][list(rec["signal"].columns).index(RAW_CHANNEL[s])]
                for rm in r_modes:
                    seg = filt[s][b][a:e]
                    if rm == "digital":
                        row[f"{SE_PREFIX[rm]}_{b}"] = sample_entropy(seg * gain, r_mode="abs")
                    elif rm == "mv819":
                        row[f"{SE_PREFIX[rm]}_{b}"] = sample_entropy(seg * PREGNANT_GAIN, r_mode="abs")
                    else:
                        row[f"{SE_PREFIX[rm]}_{b}"] = sample_entropy(seg, r_mode=rm)
            rows.append(row)
    return pd.DataFrame(rows)


def record_table(records: list[dict], labor_rule: str = "<3") -> pd.DataFrame:
    rows = []
    for r in records:
        if r["rectype"] == "Non-pregnant":
            group = "non-pregnant"
        else:
            gap = r["gestation"] - r["rectime"]
            labor = gap < 3 if labor_rule == "<3" else gap <= 3
            group = f"{r['rectype'].lower()} {'labor' if labor else 'nonlabor'}"
        rows.append({"record": r["name"], "rectype": r["rectype"], "rectime": r["rectime"],
                     "gestation": r["gestation"], "group": group})
    return pd.DataFrame(rows)


def wide(feat: pd.DataFrame, signals: list[str], cols: list[str] = FEATURES) -> pd.DataFrame:
    """One row per interval, columns '<signal> <feature>'."""
    key = ["record", "type", "start", "end"]
    parts = []
    for s in signals:
        d = feat[feat.signal == s].set_index(key)[cols]
        d.columns = [f"{s} {c}" for c in cols]
        parts.append(d)
    return pd.concat(parts, axis=1).reset_index()


# ---------------------------------------------------------------- statistics

def bhattacharyya(x1: np.ndarray, x2: np.ndarray) -> float:
    m1, m2 = np.mean(x1), np.mean(x2)
    v1, v2 = np.var(x1, ddof=1), np.var(x2, ddof=1)
    return float((m1 - m2) ** 2 / (4 * (v1 + v2)) + 0.5 * np.log((v1 + v2) / (2 * np.sqrt(v1 * v2))))


def smote(X: np.ndarray, y: np.ndarray, seed: int, k: int = 5) -> tuple[np.ndarray, np.ndarray]:
    from imblearn.over_sampling import SMOTE
    return SMOTE(k_neighbors=k, random_state=seed).fit_resample(X, y)


class QDA:
    def fit(self, X, y):
        self.classes = np.unique(y)
        self.params = []
        n = len(y)
        for c in self.classes:
            Xc = X[y == c]
            mu = Xc.mean(0)
            S = np.atleast_2d(np.cov(Xc, rowvar=False))
            S = S + np.eye(len(S)) * 1e-9 * max(np.trace(S) / len(S), 1e-300)
            sign, logdet = np.linalg.slogdet(S)
            self.params.append((mu, np.linalg.inv(S), logdet, np.log(len(Xc) / n)))
        return self

    def log_posterior(self, X):
        L = []
        for mu, Si, logdet, lp in self.params:
            d = X - mu
            L.append(lp - 0.5 * logdet - 0.5 * np.einsum("ij,jk,ik->i", d, Si, d))
        L = np.array(L).T
        L -= L.max(1, keepdims=True)
        P = np.exp(L)
        return P / P.sum(1, keepdims=True)

    def predict(self, X):
        return self.classes[np.argmax(self.log_posterior(X), 1)]


def stratified_folds(y: np.ndarray, k: int, rng: np.random.Generator) -> np.ndarray:
    """Fold index per sample, stratified by class."""
    fold = np.empty(len(y), int)
    for c in np.unique(y):
        idx = np.flatnonzero(y == c)
        idx = idx[rng.permutation(len(idx))]
        fold[idx] = np.arange(len(idx)) % k
    return fold


def cv_qda(X: np.ndarray, y: np.ndarray, rng: np.random.Generator, k: int = 10,
           reps: int = 30, positive=1) -> dict:
    """Repeated stratified k-fold QDA (M8). y in {0, 1}; `positive` is the class counted as
    positive for Se and Sp (O6 a); O6 b swaps Se and Sp. AUC (O7): a, pooled out-of-fold
    posteriors per repetition; b, mean of per-fold AUCs."""
    from sklearn.metrics import roc_auc_score
    out = {"Se": [], "Sp": [], "CA": [], "AUC_pooled": [], "AUC_fold": []}
    for _ in range(reps):
        fold = stratified_folds(y, k, rng)
        post = np.empty(len(y))
        pred = np.empty(len(y))
        fa = []
        for f in range(k):
            te = fold == f
            q = QDA().fit(X[~te], y[~te])
            p = q.log_posterior(X[te])[:, list(q.classes).index(positive)]
            post[te] = p
            pred[te] = q.predict(X[te])
            if len(np.unique(y[te])) == 2:
                fa.append(roc_auc_score(y[te] == positive, p))
        tp = np.sum((pred == positive) & (y == positive))
        tn = np.sum((pred != positive) & (y != positive))
        out["Se"].append(tp / np.sum(y == positive))
        out["Sp"].append(tn / np.sum(y != positive))
        out["CA"].append(np.mean(pred == y))
        out["AUC_pooled"].append(roc_auc_score(y == positive, post))
        out["AUC_fold"].append(np.mean(fa))
    res = {m: 100 * float(np.mean(v)) for m, v in out.items()}
    res["CA_sd"] = 100 * float(np.std(out["CA"]))
    return res


class _FoldStats:
    """Per fold and class sums of the training data, so that the cross-validated QDA error of
    any feature subset is computed in one batch (the same model as `QDA`)."""

    def __init__(self, X, y, fold, k):
        self.X, self.y, self.fold = X, y, fold
        self.classes = np.unique(y)
        n_c = np.array([[np.sum((fold != f) & (y == c)) for c in self.classes] for f in range(k)])
        s1 = np.array([[X[(fold != f) & (y == c)].sum(0) for c in self.classes] for f in range(k)])
        s2 = np.array([[X[(fold != f) & (y == c)].T @ X[(fold != f) & (y == c)]
                        for c in self.classes] for f in range(k)])
        self.n_c, self.s1, self.s2 = n_c, s1, s2
        self.logprior = np.log(n_c / n_c.sum(1, keepdims=True))

    def mce(self, idx: list[int]) -> float:
        idx = np.asarray(idx)
        n = self.n_c[..., None].astype(float)
        mu = self.s1[..., idx] / n
        S = (self.s2[..., idx[:, None], idx[None, :]] - n[..., None] * mu[..., :, None] * mu[..., None, :])
        S /= (n[..., None] - 1)
        s = len(idx)
        tr = np.trace(S, axis1=-2, axis2=-1) / s
        S = S + np.eye(s) * (1e-9 * np.maximum(tr, 1e-300))[..., None, None]
        Si = np.linalg.inv(S)
        _, logdet = np.linalg.slogdet(S)
        x = self.X[:, idx]
        f = self.fold
        d = x[:, None, :] - mu[f]                       # (n, classes, s)
        q = np.einsum("ncs,ncst,nct->nc", d, Si[f], d)
        score = self.logprior[f] - 0.5 * logdet[f] - 0.5 * q
        pred = self.classes[np.argmax(score, 1)]
        return float(np.mean(pred != self.y))


def sfs_aggregate(X: np.ndarray, y: np.ndarray, names: list[str], rng: np.random.Generator,
                  runs: int = 200, holdout: float = 0.2, k: int = 10) -> dict:
    """Wrapper sequential forward selection with frequency-based aggregation (M9).

    Methods, "Assessing separability, feature selection, and feature ranking", paragraphs 2 and
    3: features presorted by descending Bhattacharyya criterion; in each of `runs` runs a
    stratified 20% holdout is set aside, and on the training set SFS with QDA and the 10-fold
    cross-validation misclassification error adds features one at a time over the entire set,
    giving an MCE curve; the run's subset is its features up to the curve's minimum. The number
    of final features is the minimum of the curve averaged over runs; the final features are the
    most frequently selected ones, ranked by frequency (ties by Bhattacharyya order).
    """
    order = np.argsort([-bhattacharyya(X[y == 1, j], X[y == 0, j]) for j in range(X.shape[1])],
                       kind="stable")
    X = X[:, order]
    names = [names[j] for j in order]
    d = X.shape[1]
    curves = np.empty((runs, d))
    freq = np.zeros(d)
    test_err = np.empty(runs)
    for r in range(runs):
        test = np.zeros(len(y), bool)
        for c in np.unique(y):
            idx = np.flatnonzero(y == c)
            test[rng.choice(idx, int(round(holdout * len(idx))), replace=False)] = True
        Xtr, ytr = X[~test], y[~test]
        fs = _FoldStats(Xtr, ytr, stratified_folds(ytr, k, rng), k)
        chosen, remaining = [], list(range(d))
        for step in range(d):
            errs = [fs.mce(chosen + [j]) for j in remaining]
            best = int(np.argmin(errs))
            chosen.append(remaining.pop(best))
            curves[r, step] = errs[best]
        nbest = int(np.argmin(curves[r])) + 1
        freq[chosen[:nbest]] += 1
        q = QDA().fit(Xtr[:, chosen[:nbest]], ytr)
        test_err[r] = np.mean(q.predict(X[test][:, chosen[:nbest]]) != y[test])
    mean_curve = curves.mean(0)
    n_final = int(np.argmin(mean_curve)) + 1
    rank = np.argsort(-freq, kind="stable")[:n_final]
    return {"n": n_final, "selected": [names[j] for j in rank],
            "freq": {names[j]: int(freq[j]) for j in np.argsort(-freq, kind="stable")},
            "mean_curve": mean_curve, "test_mce": float(test_err.mean())}


def selection_job(args) -> dict:
    """One task of `sfs_aggregate`, for a process pool: (X, y, names, seed)."""
    X, y, names, seed = args
    return sfs_aggregate(X, y, names, np.random.default_rng(seed))


# ---------------------------------------------------------------- the TPEHG DB (PhysioNet tpehgdb)
# Paper, Methods, "Term-Preterm EHG Database": 300 three-signal 30-min records, 162 early (about the
# 23rd week; 19 preterm) and 138 later (about the 31st week; 19 preterm). The records hold no TOCO
# and no intervals, so the features are computed on the entire signals (M4).

DB_SLUG, DB_VERSION = "tpehgdb", "1.0.1"
DB_URL = f"https://physionet.org/files/{DB_SLUG}/{DB_VERSION}/"
DB_PN_DIR = f"{DB_SLUG}/{DB_VERSION}/tpehgdb"
DB_SIGNALS = {"S1": "1", "S2": "2", "S3": "3"}


def db_checksums() -> tuple[str, dict[str, str]]:
    def read():
        with fsspec.open(DB_URL + "SHA256SUMS.txt", "rb", block_size=2**20) as f:
            return f.read()
    data = retry(read)
    sums = {}
    for line in data.decode().splitlines():
        if line.strip():
            h, p = line.split(None, 1)
            sums[p.strip()] = h
    return hashlib.sha256(data).hexdigest(), sums


def db_record_names() -> list[str]:
    def read():
        with fsspec.open(DB_URL + "RECORDS", "rb") as f:
            return [p.split("/")[-1] for p in f.read().decode().split()]
    return retry(read)


def db_record_features(args) -> dict:
    return retry(_db_record_features, args)


def _db_record_features(args) -> dict:
    """Read one TPEHG DB record, check its files, and compute the 11 features per signal on the
    entire signal: MF and PA from the spectrum, and SE under the digital-units reading of O1
    ("<signal> SE_<band>") and under O1 a, r = 0.15 SD ("<signal> SEsd_<band>")."""
    name, sums = args
    ok = True
    for ext in ("hea", "dat"):
        with fsspec.open(DB_URL + f"tpehgdb/{name}.{ext}", "rb", block_size=2**20) as f:
            ok &= hashlib.sha256(f.read()).hexdigest() == sums[f"tpehgdb/{name}.{ext}"]
    rec = wfdb.rdrecord(name, pn_dir=DB_PN_DIR)
    info = _comments(rec)
    sig = pd.DataFrame(rec.p_signal, columns=rec.sig_name)
    row = {"record": name, "sha256_ok": bool(ok), "samples": rec.sig_len, "fs": rec.fs,
           "gestation": pd.to_numeric(info.get("Gestation"), errors="coerce"),
           "rectime": pd.to_numeric(info.get("Rectime"), errors="coerce")}
    for s, ch in DB_SIGNALS.items():
        x = sig[ch].to_numpy()
        gain = rec.adc_gain[rec.sig_name.index(ch)]
        row[f"{s} gain"] = gain
        f, P = spectrum(bandpass(x, FULL_BAND))
        for b, edges in BANDS.items():
            bm = band_measures(f, P, edges)
            row[f"{s} MF_{b}"], row[f"{s} PA_{b}"] = bm["MF"], bm["PA"]
            y = bandpass(x, edges)
            row[f"{s} SE_{b}"] = sample_entropy(y * gain, r_mode="abs")
            row[f"{s} SEsd_{b}"] = sample_entropy_sorted(y, r_mode="std")
    return row


def adasyn(X: np.ndarray, y: np.ndarray, seed: int, k: int = 5):
    from imblearn.over_sampling import ADASYN
    return ADASYN(n_neighbors=k, random_state=seed).fit_resample(X, y)


def cv_qda_inner(X: np.ndarray, y: np.ndarray, rng: np.random.Generator, balance, k: int = 10,
                 reps: int = 30, positive=1) -> dict:
    """As `cv_qda`, with the balancing applied to each training fold only (`balance(X, y, seed)`);
    the test folds hold only real records."""
    from sklearn.metrics import roc_auc_score
    out = {"Se": [], "Sp": [], "CA": [], "AUC_pooled": []}
    for _ in range(reps):
        fold = stratified_folds(y, k, rng)
        post = np.empty(len(y))
        pred = np.empty(len(y))
        for f in range(k):
            te = fold == f
            Xb, yb = balance(X[~te], y[~te], int(rng.integers(2**31)))
            q = QDA().fit(Xb, yb)
            post[te] = q.log_posterior(X[te])[:, list(q.classes).index(positive)]
            pred[te] = q.predict(X[te])
        out["Se"].append(np.mean(pred[y == positive] == positive))
        out["Sp"].append(np.mean(pred[y != positive] != positive))
        out["CA"].append(np.mean(pred == y))
        out["AUC_pooled"].append(roc_auc_score(y == positive, post))
    return {m: 100 * float(np.mean(v)) for m, v in out.items()}
