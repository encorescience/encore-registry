"""Loading and measures for SPARC:537 version 1 (Zeydabadinezhad et al. 2023, ferret gastric EGG and VNS).

Where each parameter comes from:
- Methods: the paper's Methods, as cited in claims/zeydabadinezhad-2023.yaml (P1 to P6).
- Code: the authors' notebooks deposited in the dataset under files/code/. The claims file was written
  without them. Protocol (reader, step 2): the code settles what the Methods leave open; where the two
  disagree the Methods give the main result and the code is a variant.
    FS10 = feature_selection_for_EGG_data_baseline_vs_VNS10Hz_March2023.ipynb
    CL10/CL30 = EGG_data_baseline_vs_VNS{10,30}Hz_Classification_ChanceLevel_shuffled_labels.ipynb
    SVM10/SVM30 = the same names with _SVM; S1S3 = Create_figureS1andS3.ipynb; UT = utils.py
- Matched: found here by comparing features recomputed from the raw signal with the deposited table.
- Standard: a choice that is not in either source, said so where it is used.
"""
import functools
import io
import json
import os
import pickle
import re
import struct
import urllib.parse
import urllib.request
import warnings
import zipfile
from concurrent.futures import ThreadPoolExecutor

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import antropy
import fsspec
import numpy as np
import pandas as pd
import scipy.stats as st
import sklearn
from joblib import Parallel, delayed
from numba import njit
from scipy.fft import dct, idct
from scipy.integrate import cumulative_trapezoid, simpson, trapezoid
from scipy.signal import welch
from sklearn.base import BaseEstimator
from sklearn.ensemble import ExtraTreesClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression, RidgeClassifier, RidgeClassifierCV
from sklearn.metrics import accuracy_score, fbeta_score, roc_auc_score
from sklearn.model_selection import RepeatedStratifiedKFold, StratifiedGroupKFold, StratifiedKFold, train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC, LinearSVC

DATASET, VERSION, DOI = "537", "1", "10.26275/le2j-j2gf"
BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/537/"
MANIFEST_VERSION = "u1noe7ELGm7FjzcBG5rdQIPnJDvSGtxm"
ZENODO = "https://zenodo.org/api/records/8421901/files/data_shared_PLOSONE.zip/content"  # the paper's data statement
FS = 2000          # Methods, Data collection
N_JOBS = 4
# scikit-learn reads the signature of a class anew for every tree of a forest. Remembering it changes no result and
# saves about a third of the time of the classification.
BaseEstimator._get_param_names = classmethod(functools.cache(BaseEstimator._get_param_names.__func__))

# --------------------------------------------------------------------------- reading the dataset


def _url(path):
    return BUCKET + urllib.parse.quote(path) + "?versionId=" + FILES[path]["s3VersionId"]


def manifest():
    with fsspec.open(BUCKET + "manifest.json?versionId=" + MANIFEST_VERSION, block_size=2**20) as f:
        return json.load(f)


MANIFEST = manifest()
FILES = {f["path"]: f for f in MANIFEST["files"]}
READ = {}          # path -> sha256 in hex, of every file read


def _note(path):
    import base64
    s = FILES[path].get("sha256")
    if s:
        READ[path] = base64.b64decode(s).hex() if len(s) != 64 else s


def read(path):
    _note(path)
    with fsspec.open(_url(path), block_size=2**20) as f:
        return f.read()


def read_range(path, start, n):
    _note(path)
    req = urllib.request.Request(_url(path), headers={"Range": f"bytes={start}-{start + n - 1}"})
    with urllib.request.urlopen(req) as r:
        return r.read()


def _new_block(values, placement, *, ndim, refs=None):
    # Tables were pickled by an older pandas, whose block placement is an array or slice.
    from pandas._libs.internals import BlockPlacement
    from pandas.core.internals.blocks import new_block
    return new_block(values, placement=BlockPlacement(placement), ndim=ndim)


class _Unpickler(pickle.Unpickler):
    """Loads only pandas and numpy objects, so that a file cannot run code."""
    def find_class(self, module, name):
        if name == "new_block":
            return _new_block
        if module.split(".")[0] in ("pandas", "numpy") or (module, name) in {
                ("builtins", "slice"), ("functools", "partial")}:
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"{module}.{name} is not allowed")


def unpickle(path):
    return _Unpickler(io.BytesIO(read(path))).load()


def notebook_json(name):
    return json.loads(read(f"files/code/{name}"))


FEATURES = ["Mean", "Variance", "Mode", "Median", "Skewness", "Kurtosis", "RMS", "LL", "MVN", "ApEn", "SmEn",
            "PrEn", "SVDEn", "LZ", "Mobility", "Complexity", "DF", "DP", "PMMP", "SpEn", "BP1", "BP2", "BP3",
            "CFP", "MF", "MPF", "PFD", "Katz", "HI"]


def feature_tables():
    """The 14 deposited tables: one row per minute and channel. Keys are the names in the file names."""
    paths = sorted(p for p in FILES if p.endswith("_final_features_df_1000.pkl"))
    with ThreadPoolExecutor(8) as ex:
        tables = list(ex.map(unpickle, paths))
    return {p.split("/")[-1].split("_final")[0]: t for p, t in zip(paths, tables)}


def label(table, session):
    """Minutes 1 to 10 are baseline and 11 to 20 VNS (Methods, Data collection; S1S3 cell 9)."""
    t = table[(table.channel == "gastric2") & (table.minute <= 20)].reset_index(drop=True).copy()
    t["session"], t["animal"], t["freq"] = session, session[:5], int(session.split("-")[2])
    t["vns"] = (t.minute > 10).astype(int)
    t["finite"] = np.isfinite(t[FEATURES].astype(float)).all(axis=1)   # S1S3 cell 11 drops NaN and inf rows
    t["kept"] = t.finite & (t.removed_pct < 30)                         # Results, paragraph 1
    return t


# Order in which reviewer_response.ipynb (cell 10) wrote raw_data_gastric2.pkl: rows 4 to 13 of its list.
RAW_LIST_ORDER = ["60-21-10-Hz", "60-21-30-Hz", "63-21-10-Hz", "63-21-30-Hz", "85-21-10-Hz", "85-21-30-Hz",
                  "86-21-10-Hz", "86-21-30-Hz", "87-21-10-Hz", "87-21-30-Hz"]
RAW_LIST = "files/derivative/sub-87-21/Sweep30Hz_9-7-21/raw_data_gastric2.pkl"
N20 = 20 * 60 * FS


def frame_column(path, column, n):
    """First n values of one column of a pickled raw DataFrame, by range reads.
    Each column is its own block; columns run gastric1 to gastric4, duodenum1, duodenum2, dt, fs."""
    pos = 0
    for i in range(column + 1):
        head = read_range(path, pos, 4000)
        at = head.find(b"\x96")
        while True:                        # BYTEARRAY8: opcode, 8-byte length, data
            size = struct.unpack("<Q", head[at + 1:at + 9])[0]
            if 10**6 < size < FILES[path]["size"]:
                break
            at = head.find(b"\x96", at + 1)
        start = pos + at + 9
        pos = start + size
    after = read_range(path, pos, 200) if column == 0 else read_range(path, 201 + size, 200)
    dtype = "<f4" if b"f4" in after else "<f8"
    return np.frombuffer(read_range(path, start, n * int(dtype[-1])), dtype).astype(float)


def zenodo_gastric2(folder, n=N20):
    """First n samples of gastric2 (the second file of a session, reviewer_response.ipynb cell 10) from Zenodo."""
    with fsspec.open(ZENODO, block_size=2**22) as f:
        z = zipfile.ZipFile(f)
        names = [i.filename for i in z.infolist() if f"/{folder}/" in i.filename and i.filename.endswith(".txt")]
        names.sort(key=lambda s: int(re.findall(r"(\d+)\.txt", s)[0]))
        with z.open(names[1]) as h:
            x = pd.read_csv(h, header=None, skiprows=7, nrows=n).iloc[:, -1].to_numpy(float)
    return x


def raw_signals():
    """gastric2, first 20 min, all 14 sessions: 12 from SPARC:537, 2 from the paper's Zenodo deposit."""
    out = dict(zip(RAW_LIST_ORDER, unpickle(RAW_LIST)))
    frames = {"58-21-10-Hz": "files/derivative/sub-58-21/Sweep10Hz_6-30-21/58-21-10-Hz_raw_data.pkl",
              "59-21-10-Hz-2": "files/derivative/sub-59-21/Sweep10Hz_2_7-8-21/59-21-10-Hz-2_raw_data.pkl"}
    zen = {"58-21-30-Hz": "Sweep30Hz_7-7-21", "59-21-10-Hz-1": "Sweep10Hz_1_7-1-21"}
    animal = {"58-21-30-Hz": "58-21", "59-21-10-Hz-1": "59-21"}
    with ThreadPoolExecutor(4) as ex:
        a = {k: ex.submit(frame_column, p, 1, N20) for k, p in frames.items()}
        b = {k: ex.submit(zenodo_gastric2, f"{animal[k]}/{v}") for k, v in zen.items()}
        c = ex.submit(zenodo_gastric2, "60-21/Sweep10Hz_7-2-21")
        out.update({k: v.result() for k, v in {**a, **b}.items()})
        check = c.result()
    return out, check


# --------------------------------------------------------------------------- P1: pre-processing


def replace_beyond(x, threshold, mean_of="within"):
    """Values beyond +-threshold are replaced by the mean (Methods, Data pre-processing). Claims file O3."""
    bad = ~(np.abs(x) <= threshold)
    y = x.copy()
    if bad.any() and not bad.all():
        y[bad] = x[~bad].mean() if mean_of == "within" else x.mean()
    return y, bad


def dct_band(x, low, high, fs=FS, notch=None):
    """Index-blocked DCT band-pass: DCT terms with frequency k*fs/(2N) outside the band are set to zero."""
    c = dct(x, norm="ortho")
    f = np.arange(len(x)) * fs / (2 * len(x))
    c[(f < low) | (f > high)] = 0
    if notch:
        c[(f > notch / 2) & (np.abs(f - notch * np.round(f / notch)) <= 0.25)] = 0
    return idct(c, norm="ortho")


def preprocess(x, high, low=0.01, mean_of="within", notch=None):
    """P1 on one stretch of signal. Returns the signal and the masks of the first and second threshold. `notch` also
    removes 0.25 Hz either side of each multiple of that rate, once with the band and once more after the second
    threshold, since the stretches it replaces put power back at the rate."""
    y, first = replace_beyond(x, 1e8, mean_of)
    y, second = replace_beyond(dct_band(y, low, high, notch=notch), 2000, mean_of)
    return dct_band(y, low, high, notch=notch) if notch else y, first, second


# --------------------------------------------------------------------------- P3: features of one window


def psd(z, nperseg=None):
    """Welch, one 1-minute segment, zero padded to 0.1 cpm, no detrending (Matched; claims file O6a). 3 to 15 cpm."""
    f, p = welch(z, 1000, nperseg=nperseg or len(z), nfft=600000, detrend=False)
    return f[30:151] * 60, p[30:151]


def fast_features(y, nperseg=None):
    """Features of a filtered 1-minute window at 2 kHz, computed at 1 kHz (Matched; the file names' 1000)."""
    z = np.ascontiguousarray(y[::2])
    c, p = psd(z, nperseg)
    peak = int(p.argmax())
    total = simpson(p, x=c)
    cum = cumulative_trapezoid(p, c, initial=0)
    band = lambda a, b: simpson(p[a - 30:b - 29], x=c[a - 30:b - 29]) / total   # bounds in 0.1 cpm
    return {"Mean": z.mean(), "Variance": z.var(), "Median": np.median(z), "Skewness": st.skew(z),
            "Kurtosis": st.kurtosis(z), "RMS": np.sqrt(np.mean(z**2)), "LL": np.abs(np.diff(z)).sum(),
            "MVN": 0.5 * np.log(2 * np.pi * np.e * z.var()),
            "DF": c[peak], "DP": p[peak], "PMMP": np.where(p > p[peak] / 4)[0].sum() / len(p),
            "PMMP_as_defined": 100 * np.mean(p > p[peak] / 4),
            "BP1": band(30, 70), "BP2": band(70, 109), "BP3": band(110, 150), "BP1_3to8": band(30, 80),
            "CFP": p[peak] / np.sqrt(np.mean(p**2)), "MF": c[np.argmin(np.abs(cum - cum[-1] / 2))] / 60,
            "MPF": trapezoid(c * p, c) / trapezoid(p, c) / 60}


@njit
def neighbour_counts(z, m, tol):
    """For each template of m and of m + 1 values, the templates within tol of it (Chebyshev distance, itself included).
    For each lag, a run of m or more values within tol of the value one lag later is a pair of neighbours. The counts
    are those of a KDTree query, as antropy makes, in less time."""
    n = len(z)
    a, b = np.ones(n - m + 1), np.ones(n - m)
    for lag in range(1, n):
        run = 0
        for i in range(n - lag):
            if abs(z[i] - z[i + lag]) <= tol:
                run += 1
                if run >= m:
                    a[i - m + 1] += 1
                    a[i - m + 1 + lag] += 1
                    if run > m:
                        b[i - m] += 1
                        b[i - m + lag] += 1
            else:
                run = 0
    return a, b


def entropies(z, m=10):
    """antropy.app_entropy(z, m) and antropy.sample_entropy(z, m) from the same two neighbour counts. Tolerance 0.2
    standard deviations, Chebyshev distance, as in antropy."""
    tol, n = 0.2 * np.std(z), len(z) - m + 1
    ca, cb = neighbour_counts(z, m, tol)
    apen = np.mean(np.log(ca / n)) - np.mean(np.log(cb / (n - 1)))
    a = np.lib.stride_tricks.sliding_window_view(z, m)
    near_last = np.sum(np.abs(a[:-1] - a[-1]).max(1) <= tol)          # sample entropy leaves out the last template
    pairs_a, pairs_b = ca[:-1].sum() - near_last - (n - 1), cb.sum() - (n - 1)
    return apen, -np.log((pairs_b / (n - 1) / (n - 2)) / (pairs_a / (n - 1) / (n - 2)))


def slow_features(y, step=2, counts=True):
    z = np.ascontiguousarray(y[::step])
    mob, com = antropy.hjorth_params(z)
    apen, smen = entropies(z) if counts else (np.nan, np.nan)
    return {"ApEn": apen, "SmEn": smen,
            "PrEn": antropy.perm_entropy(z, order=10, normalize=True),
            "SVDEn": antropy.svd_entropy(z, order=10, normalize=True),
            "LZ": antropy.lziv_complexity((z > z.mean()).astype(int), normalize=True),
            "Mobility": mob, "Complexity": com, "PFD": antropy.petrosian_fd(z), "Katz": antropy.katz_fd(z),
            **unmatched_features(z)}


def unmatched_features(z):
    """Not matched to the deposited columns; standard definitions, used only in the recomputed variants."""
    return {"Mode": float(st.mode(z.astype(np.float32)).mode),
            "SpEn": antropy.spectral_entropy(z, 1000, method="fft", normalize=True),
            "HI": antropy.detrended_fluctuation(z)}


def _window(w, high, slow, notch=None):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        y, first, second = preprocess(w, high, notch=notch)
        out = {"removed_pct": 100 * np.mean(first | second), "removed_second": 100 * second.mean()}
        if y.std() == 0:
            return {**out, **{k: np.nan for k in FEATURES}}
        out.update(fast_features(y))
        if slow and out["removed_pct"] < 30:                    # rejected windows are not used
            out.update(unmatched_features(np.ascontiguousarray(y[::2])) if slow == "unmatched" else slow_features(y))
    return out


def recompute(raw, high, slow=False, minutes=range(20), notch=False, only=None):
    """Per 1-minute window, each filtered on its own (Matched). notch: also without the session's stimulation line.
    only: the (session, minute) pairs wanted, minutes from 1; all when not given."""
    jobs = [(s, m) for s in raw for m in minutes if only is None or (s, m + 1) in only]
    rows = Parallel(N_JOBS)(delayed(_window)(raw[s][m * 60 * FS:(m + 1) * 60 * FS], high, slow,
                                                 int(s.split("-")[2]) if notch else None) for s, m in jobs)
    t = pd.DataFrame(rows)
    t["session"], t["minute"] = [s for s, _ in jobs], [m + 1 for _, m in jobs]
    t["animal"], t["freq"] = t.session.str[:5], t.session.str.split("-").str[2].astype(int)
    t["vns"] = (t.minute > 10).astype(int)
    t["kept"] = (t.removed_pct < 30) & t.RMS.notna()
    return t


def _segment_features(x, high, step_s):
    rows, n = [], 60 * FS
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        y, first, second = preprocess(x, high)
        for s in range(0, len(x) - n + 1, step_s * FS):
            w = y[s:s + n]
            out = {"start_s": s // FS, "removed_pct": 100 * np.mean((first | second)[s:s + n])}
            if out["removed_pct"] < 30 and w.std() > 0:
                out.update(fast_features(w)); out.update(slow_features(w))
            rows.append(out)
    return rows


def recompute_as_written(raw, high=0.5, step_s=40):
    """P1 and P2 as the Methods have them: each 10-minute segment filtered whole, windows that share 20 s (O1a)."""
    jobs = [(s, v) for s in raw for v in (0, 1)]
    res = Parallel(N_JOBS, batch_size=1)(delayed(_segment_features)(raw[s][v * N20 // 2:(v + 1) * N20 // 2], high, step_s)
                                         for s, v in jobs)
    t = pd.DataFrame([{"session": s, "vns": v, **r} for (s, v), rows in zip(jobs, res) for r in rows])
    t["animal"], t["freq"] = t.session.str[:5], t.session.str.split("-").str[2].astype(int)
    t["kept"] = np.isfinite(t[FEATURES].astype(float)).all(axis=1)
    return t


def _other_readings(w):
    """For one window with the 40 Hz limit: the columns that O4a, O6b and O12b change, keyed by reading."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        y = preprocess(w, 40)[0]
        out = {}
        # O4a: at 2 kHz, not taking every second value. ApEn and SmEn stay at 1 kHz: at 2 kHz they take 15 minutes.
        slow = slow_features(y, 1, counts=False)
        out.update({("O4a", k): v for k, v in slow.items() if k not in ("Mode", "SpEn", "HI", "ApEn", "SmEn")})
        out["O4a", "LL"] = np.abs(np.diff(y)).sum()
        for k, v in fast_features(y, 30000).items():                     # O6b: 30 s Welch segments, zero padded
            if k in ("DF", "DP", "PMMP", "BP1", "BP2", "BP3", "CFP", "MF", "MPF"):
                out["O6b", k] = v
        c, p = psd(np.ascontiguousarray(y[::2]))
        for k, a, b in (("BP1", 30, 70), ("BP2", 70, 109), ("BP3", 110, 150)):
            out["O12b", k] = p[a - 30:b - 29].mean()                     # O12b: mean power in the band
    return out


def other_readings(raw, windows):
    """windows: the (session, minute) pairs wanted. One row each, columns (reading, feature)."""
    rows = Parallel(N_JOBS, batch_size=1)(delayed(_other_readings)(raw[s][(m - 1) * 60 * FS:m * 60 * FS]) for s, m in windows)
    return pd.DataFrame(rows)


def _segment_windows(x, step_s, high, unit, mean_of):
    """Windows of one 10-minute segment: (removed_pct by both, by the second threshold, RMS, DF) per window."""
    out, n = [], 60 * FS
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        if unit == "segment":
            y, a, b = preprocess(x, high, mean_of=mean_of)
        for s in range(0, len(x) - n + 1, step_s * FS):
            if unit == "segment":
                w, f1, f2 = y[s:s + n], a[s:s + n], b[s:s + n]
            else:
                w, f1, f2 = preprocess(x[s:s + n], high, mean_of=mean_of)
            flat = not np.isfinite(w).all() or w.std() == 0
            if flat:
                out.append((100 * np.mean(f1 | f2), 100 * f2.mean(), np.nan, np.nan))
            else:
                c, p = psd(np.ascontiguousarray(w[::2]))
                out.append((100 * np.mean(f1 | f2), 100 * f2.mean(), np.sqrt(np.mean(w**2)), c[p.argmax()]))
    return out


def windows_by_reading(raw, step_s, high, unit="segment", mean_of="within"):
    jobs = [(s, v) for s in raw for v in (0, 1)]
    res = Parallel(N_JOBS)(delayed(_segment_windows)(raw[s][v * N20 // 2:(v + 1) * N20 // 2], step_s, high, unit, mean_of)
                           for s, v in jobs)
    t = pd.DataFrame([(s, v, *w) for (s, v), ws in zip(jobs, res) for w in ws],
                     columns=["session", "vns", "removed_pct", "removed_second", "RMS", "DF"])
    t["freq"] = t.session.str.split("-").str[2].astype(int)
    return t


# --------------------------------------------------------------------------- P4: feature selection


def _norm(scores):
    s = np.asarray(scores, float)
    d = s - s.min()
    return d / d.sum() if d.sum() > 0 else np.full(len(s), 1 / len(s))   # FS10 cell 21


def _z(X):
    return (X - X.mean(0)) / X.std(0)


def _rf(seed, trees=100):
    return RandomForestClassifier(trees, class_weight="balanced", random_state=seed, n_jobs=1)


def _rfe_path(X, y, seed, Xt=None, yt=None, trees=100):
    """One elimination path, dropping the least important feature each time (sklearn RFE, step 1).
    With a fixed seed RFE's path does not depend on the target size, so one path gives every size."""
    left, sets, acc = list(range(X.shape[1])), {}, {}
    while True:
        m = _rf(seed, trees).fit(X[:, left], y)
        sets[len(left)] = list(left)
        if Xt is not None:
            acc[len(left)] = accuracy_score(yt, m.predict(Xt[:, left]))
        if len(left) == 2:
            return sets, acc
        left.pop(int(np.argmin(m.feature_importances_)))


def _ridge_scorer(Z, y):
    """Accuracy in stratified 5-fold cross validation of RidgeClassifier(class_weight="balanced") on given columns, the
    score mlxtend asks scikit-learn for at every step, from the normal equations. The folds' matrices are formed once,
    which makes the search many times faster. sfs_agrees compares it with the library's own scoring."""
    parts = []
    for tr, te in StratifiedKFold(5).split(Z, y):
        t, w = np.where(y[tr] == 1, 1.0, -1.0), len(tr) / (2 * np.bincount(y[tr])[y[tr]])
        mx, mt = w @ Z[tr] / w.sum(), w @ t / w.sum()
        A = Z[tr] - mx
        parts.append(((A.T * w) @ A, (A.T * w) @ (t - mt), Z[te] - mx, mt, y[te] == 1))

    def score(selector, X, y, indices, groups=None, feature_groups=None, **_):
        k = [i[0] for i in feature_groups] if feature_groups else list(range(X.shape[1]))
        i = [k[j] for j in indices]
        out = [np.mean((Zt[:, i] @ np.linalg.solve(G[np.ix_(i, i)] + np.eye(len(i)), r[i]) + mt > 0) == truth)
               for G, r, Zt, mt, truth in parts]
        return indices, np.array(out)
    return score


def _sfs(Z, y, forward, library=False):
    import mlxtend.feature_selection.sequential_feature_selector as module
    s = module.SequentialFeatureSelector(RidgeClassifier(class_weight="balanced"), k_features=Z.shape[1] if forward else 2,
                                         floating=True, forward=forward, cv=5, n_jobs=1)              # FS10 cells 36, 37
    original = module._calc_score
    try:
        if not library:
            module._calc_score = _ridge_scorer(Z, y)
        s.fit(Z, y)
    finally:
        module._calc_score = original
    d = s.get_metric_dict()
    best, score = None, 0
    for k in d:
        if d[k]["avg_score"] > score:
            best, score = k, d[k]["avg_score"]
    return list(d[best]["feature_idx"])


def sfs_agrees(X, y):
    """Whether the fast scoring gives the library's selection, forward and backward."""
    Z = _z(np.asarray(X, float))
    runs = Parallel(N_JOBS)(delayed(_sfs)(Z, y, d, library) for d in (True, False) for library in (False, True))
    return [runs[0] == runs[1], runs[2] == runs[3]]


def _ridge_weights(Z, y, idx):
    return np.abs(RidgeClassifier(class_weight="balanced").fit(Z[:, idx], y).coef_[0])


def _cross_entropy(model, X, y, n):
    p = np.clip(model.predict_proba(X), 1e-5, 1 - 1e-5)
    return -np.log(p[np.arange(len(X)), np.tile(y, n)]).reshape(n, -1).mean(1)


def permutation_importance_ce(model, Z, y, seed, n=100):
    """Rise in cross entropy when a feature is shuffled, 100 repeats (UT get_permutation_features_importance)."""
    rng = np.random.default_rng(seed)
    base = _cross_entropy(model, Z, y, 1)[0]
    out = np.zeros((Z.shape[1], n))
    for j in range(Z.shape[1]):
        A = np.tile(Z, (n, 1))
        A[:, j] = np.concatenate([rng.permutation(Z[:, j]) for _ in range(n)])
        out[j] = _cross_entropy(model, A, y, n) - base
    return out.mean(1), out.std(1)


def _cross_validated(Z, y, seed, trees):
    """The five methods that the deposited code fits once on all samples, in 5-fold cross validation as the note to
    Table 2 says ("all the other methods were implemented using 5-fold cross validation"). The paper does not say how
    the folds are combined. Assumed: each method scores the features on each training part, with 0 for a feature it
    rejects, and the scores are averaged over folds; permutation importance is measured on the held-out part."""
    from sklearn.feature_selection import SelectFromModel, f_classif, mutual_info_classif
    parts = {m: [] for m in ("ANOVA", "MutualInfo", "L1_LSVC", "L2_LSVC", "PI_RF")}
    for tr, te in StratifiedKFold(5).split(Z, y):
        F, p = f_classif(Z[tr], y[tr])
        parts["ANOVA"].append(np.where(p < 0.05, F, 0))
        parts["MutualInfo"].append(mutual_info_classif(Z[tr], y[tr], random_state=seed, discrete_features=False))
        for name, pen in (("L1_LSVC", "l1"), ("L2_LSVC", "l2")):
            m = LinearSVC(C=0.1, penalty=pen, class_weight="balanced", random_state=seed, dual=False).fit(Z[tr], y[tr])
            parts[name].append(np.where(SelectFromModel(m, prefit=True).get_support(), np.abs(m.coef_[0]), 0))
        parts["PI_RF"].append(permutation_importance_ce(_rf(seed, trees).fit(Z[tr], y[tr]), Z[te], y[te], seed, 30)[0])
    means = {m: np.mean(v, 0) for m, v in parts.items()}
    out = {}
    for m, v in means.items():
        s = np.arange(len(v)) if m in ("MutualInfo", "PI_RF") else np.where(v > 0)[0]
        if len(s):
            out[m] = (s, v[s])
    return out


def _method_weights(X, y, seed, everything=False, trees=100):
    """Each method's features (indices) and scores. The nine of Table 2, or all 19 that FS10 runs."""
    from sklearn.feature_selection import RFECV, SelectFromModel, f_classif, mutual_info_classif
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.svm import SVR
    Z, k, allf, out = _z(X), X.shape[1], np.arange(X.shape[1]), {}
    F, p = f_classif(Z, y)
    s = np.where(p < 0.05)[0]                                                                        # FS10 cell 23
    if len(s):
        out["ANOVA"] = (s, F[s])
    out["MutualInfo"] = (allf, mutual_info_classif(Z, y, random_state=seed, discrete_features=False))    # cell 24
    s = np.where(Z.var(0) > 0.1)[0]
    out["Variance"] = (s, None)                                                                          # cell 25

    def from_coef(name, est, A):
        est.fit(A, y)
        sel = np.where(SelectFromModel(est, prefit=True).get_support())[0]
        if len(sel):
            out[name] = (sel, np.abs(est.coef_[0][sel]))
    svc = lambda pen: LinearSVC(C=0.1, penalty=pen, class_weight="balanced", random_state=seed, dual=False)
    from_coef("L1_LSVC", svc("l1"), Z)                                                                   # cell 26
    from_coef("L2_LSVC", svc("l2"), Z)                                                                   # cell 27
    fwd, bwd = _sfs(Z, y, True), _sfs(Z, y, False)
    out["Forward_SFS"] = (np.array(fwd), _ridge_weights(Z, y, fwd))
    # Cell 37 gives the backward features the forward features' coefficients, an indexing slip; mended here for
    # the nine-method run and kept for the run that repeats the code.
    out["Backward_SFS"] = (np.array(bwd), _ridge_weights(Z, y, fwd)[:len(bwd)] if everything and len(fwd) >= len(bwd)
                           else _ridge_weights(Z, y, bwd))
    acc = {}
    for tr, te in RepeatedStratifiedKFold(n_splits=5, n_repeats=3, random_state=seed).split(Z, y):       # cell 39
        for size, a in _rfe_path(Z[tr], y[tr], seed, Z[te], y[te], trees)[1].items():
            acc.setdefault(size, []).append(a)
    size = max(sorted(acc), key=lambda n: np.mean(acc[n]))
    s = np.array(sorted(_rfe_path(Z, y, seed, trees=trees)[0][size]))
    out["RFE_RF"] = (s, _rf(seed, trees).fit(Z[:, s], y).feature_importances_)
    out["PI_RF"] = (allf, permutation_importance_ce(_rf(seed, trees).fit(Z, y), Z, y, seed)[0])           # cell 46
    if everything:
        lr = lambda **kw: LogisticRegression(tol=1e-5, max_iter=20000, class_weight="balanced", solver="saga",
                                             random_state=seed, **kw)
        from_coef("LASSO_LR", lr(C=1.0, penalty="l1"), Z)                                                # cell 29
        from_coef("Ridge_LR", lr(C=1.0, penalty="l2"), X)                                                # cell 30
        from_coef("ElasticNet", lr(C=10, penalty="elasticnet", l1_ratio=0.5), X)                         # cell 31
        for name, est in (("RFECV_Ridge", RidgeClassifierCV(class_weight="balanced")),                   # cells 32-34
                          ("RFECV_DT", DecisionTreeClassifier(random_state=seed, class_weight="balanced")),
                          ("RFECV_RF", _rf(seed))):
            out[name] = (allf, 1 / RFECV(est, cv=5).fit(Z, y).ranking_)
        m = _rf(seed).fit(Z, y).feature_importances_                                                     # cell 38
        s = np.where(m >= np.median(m))[0]
        out["RF_model"] = (s, _rf(seed).fit(Z[:, s], y).feature_importances_)
        svr = SVR(kernel="linear").fit(Z, y)                   # cell 40 kept all 29 features at 10 Hz; taken as is
        out["RFE_SVR"] = (allf, np.abs(svr.coef_[0]))
        best, score = 2, 0                                                                               # cell 41
        from sklearn.feature_selection import RFE
        dt = lambda: DecisionTreeClassifier(random_state=seed, class_weight="balanced")
        for n in range(2, k + 1):
            a = []
            for tr, te in StratifiedKFold(5, shuffle=True, random_state=seed).split(Z, y):
                r = RFE(dt(), n_features_to_select=n).fit(Z[tr], y[tr])
                a.append(roc_auc_score(y[te], r.predict_proba(Z[te])[:, 1]))
            if np.mean(a) > score:
                best, score = n, np.mean(a)
        out["RFE_DT"] = (np.where(RFE(dt(), n_features_to_select=best).fit(Z, y).support_)[0], None)
        m = lr(C=1.0, penalty="l1").fit(Z, y)                                                            # cell 45
        out["PI_LR"] = (allf, permutation_importance_ce(m, Z, y, seed)[0])
    return out


def select(X, y, names, seed, everything=False, trees=100):
    """P4. Rows are first put in the shuffled order FS10 uses (cells 10 and 12: split, then joined again)."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        a, test = train_test_split(np.arange(len(y)), test_size=0.1, stratify=y, random_state=seed)
        a, val = train_test_split(a, test_size=0.15, stratify=y[a], random_state=seed)
        idx = np.r_[a, test, val]
        X, y = np.asarray(X, float)[idx], np.asarray(y)[idx]
        base = _method_weights(X, y, seed, everything, trees)
        result = {}
        for kind in ("weights", "ranks") + (() if everything else ("cv",)):            # cv: the main vote with all methods cross-validated
            methods = {**base, **_cross_validated(_z(X), y, seed, trees)} if kind == "cv" else base
            W = pd.DataFrame(0.0, index=list(methods), columns=names)
            for m, (s, score) in methods.items():
                if score is None:
                    w = np.full(len(s), 1 / len(s))
                elif kind != "ranks":
                    w = _norm(score)
                else:                                          # claims file O10b: normalised ranks
                    r = st.rankdata(score)
                    w = r / r.sum()
                W.loc[m, np.array(names)[s]] = w
            v = W.mean().sort_values(ascending=False)
            n = _norm(v.values)
            size = int(np.searchsorted(np.cumsum(n), 0.9 - 1e-12) + 1)
            result[kind] = {"set": list(v.index[:size]), "votes": v, "table": W}
        # FS10 cell 57: a second filter the paper does not mention; keeps features with mutual information above 0.
        s = result["weights"]["set"]
        from sklearn.feature_selection import mutual_info_classif
        mi = mutual_info_classif(_z(X[:, [names.index(f) for f in s]]), y, random_state=seed, discrete_features=False)
        result["after_mi"] = [f for f, m in sorted(zip(s, mi), key=lambda t: -t[1]) if m > 0]
    return result


# --------------------------------------------------------------------------- P5, P6: classification


def make_classifier(kind, seed):
    if isinstance(kind, dict):                                   # O8b: a forest with tuned parameters
        return RandomForestClassifier(**kind, random_state=seed, n_jobs=1)
    return {"rf": lambda: RandomForestClassifier(random_state=seed, n_jobs=1),               # Methods: defaults
            "et": lambda: ExtraTreesClassifier(random_state=0, class_weight="balanced", n_jobs=1),   # UT
            "svm_rbf": lambda: SVC(random_state=0, class_weight="balanced"),                 # UT train_svm
            "svm_linear": lambda: SVC(kernel="linear", class_weight="balanced", max_iter=200000),
            "gnb": lambda: GaussianNB(),                                                      # UT train_naive_bayes
            "lr": lambda: LogisticRegression(class_weight="balanced", max_iter=1000)}[kind]()  # UT


METRICS = ["auc", "acc", "f1w", "f2w", "f1", "f2"]


def cv_scores(X, y, folds, kind, seed):
    """Score of each fold: AUC, accuracy, F1 and F2 weighted by class size (UT), F1 and F2 of the VNS class."""
    out = []
    for tr, te in folds:
        if len(np.unique(y[te])) < 2 or len(np.unique(y[tr])) < 2:
            continue
        with sklearn.config_context(assume_finite=True, skip_parameter_validation=True):      # for speed alone
            m = make_classifier(kind, seed).fit(X[tr], y[tr])
            if isinstance(m, (RandomForestClassifier, ExtraTreesClassifier)):
                p = m.predict_proba(X[te])
                score, pred = p[:, 1], m.classes_[p.argmax(1)]                                 # what a forest's predict does
            else:
                score = m.predict_proba(X[te])[:, 1] if hasattr(m, "predict_proba") and not str(kind).startswith("svm") \
                    else m.decision_function(X[te])
                pred = m.predict(X[te])
        fb = lambda b, avg: fbeta_score(y[te], pred, beta=b, average=avg, zero_division=0)
        out.append([roc_auc_score(y[te], score), accuracy_score(y[te], pred), fb(1, "weighted"), fb(2, "weighted"),
                    fb(1, "binary"), fb(2, "binary")])
    return np.array(out)


def _iteration(X, y, sets, seed, i, kind, scheme, animals, one_draw, extra):
    """One resample: mean over the folds, for each feature set. Draws are shared by the sets of a resample.

    schemes (claims file O9):
      order   the samples' order is shuffled, then stratified 5-fold without shuffling (the code's `bootstrap`,
              CL10 cell 18, with the Methods' fold setting)
      code    the same order shuffle, with the code's folds (shuffled, seed 0); random features keep the order
      boot    samples drawn with replacement, copies kept in one fold
      boot_split  the same, copies free to fall in training and test folds
      animal  as order, with every animal's samples in one fold (not the paper's test)
    """
    warnings.simplefilter("ignore")              # convergence messages of the logistic regression, reported only
    rng = np.random.default_rng([seed, i])
    n, names = len(y), list(range(X.shape[1]))
    perm = rng.permutation(n)
    draw = rng.integers(0, n, n)
    shuffled = rng.permutation(y)
    size = len(sets["selected"])
    random_set = (np.random.default_rng([seed, 10**6]) if one_draw else rng).choice(names, size, replace=False)
    rs = int(rng.integers(2**31))
    out = {}
    for case in list(sets) + list(extra):
        cols = random_set if case == "random" else sets["selected"] if case == "shuffled" else sets[case]
        yy = shuffled if case == "shuffled" else y
        if scheme in ("order", "animal"):
            A, b, g = X[perm][:, cols], yy[perm], animals[perm]
            folds = StratifiedKFold(5).split(A, b) if scheme == "order" else StratifiedGroupKFold(5).split(A, b, g)
        elif scheme == "code":
            o = np.arange(n) if case in ("random", "shuffled") else perm
            A, b = X[o][:, cols], yy[o]
            folds = StratifiedKFold(5, shuffle=True, random_state=0).split(A, b)
        elif scheme == "boot":
            A, b = X[draw][:, cols], yy[draw]
            folds = StratifiedGroupKFold(5).split(A, b, draw)
        else:
            A, b = X[draw][:, cols], yy[draw]
            folds = StratifiedKFold(5).split(A, b)
        out[case] = cv_scores(A, b, folds, kind, rs).mean(0)
    return out


def resampled(X, y, names, sets, seed, n, kind="rf", scheme="order", animals=None, one_draw=False,
              extra=("random", "shuffled")):
    """n resamples. Returns {case: DataFrame of metrics}, with the cases of Figs 3 and 5."""
    X = _z(np.asarray(X, float))
    idx = {k: [names.index(f) for f in v] for k, v in sets.items()}
    animals = np.zeros(len(y)) if animals is None else np.asarray(animals)
    rows = Parallel(N_JOBS, batch_size=4)(delayed(_iteration)(X, y, idx, seed, i, kind, scheme, animals, one_draw, extra)
                                          for i in range(n))
    return {c: pd.DataFrame([r[c] for r in rows], columns=METRICS) for c in rows[0]}


def ranking(X, y, names, features, seed, n=20, kind="rf"):
    """Order of the features by a forest trained on them, averaged over n forests (claims file O11)."""
    A = _z(np.asarray(X, float)[:, [names.index(f) for f in features]])

    def one(i):
        m = make_classifier(kind, seed % 2**31 + i) if kind == "rf" else ExtraTreesClassifier(random_state=i, n_jobs=1)
        m.fit(A, y)
        return m.feature_importances_, permutation_importance_ce(m, A, y, seed + i, 30)[0]
    r = Parallel(N_JOBS)(delayed(one)(i) for i in range(n))
    return pd.DataFrame({"impurity": np.mean([a for a, _ in r], 0), "impurity_sd": np.std([a for a, _ in r], 0),
                         "permutation": np.mean([b for _, b in r], 0), "permutation_sd": np.std([b for _, b in r], 0)},
                        index=features)


# --------------------------------------------------------------------------- stimulation in the raw signal


def comb(x, rate, fs=FS):
    """Median over the harmonics of `rate` below 900 Hz of peak power over background, on the differenced signal of
    one minute (clipped at 8 median absolute steps). About 1.5 without stimulation. A check of this attempt."""
    y = np.where(np.abs(x) > 1e8, np.nan, x)
    y = np.where(np.isfinite(y), y, np.nanmedian(y))
    y = np.diff(y, prepend=y[0])
    s = 8 * np.median(np.abs(y))
    if s == 0:
        return np.nan
    f, p = welch(np.clip(y, -s, s), fs, nperseg=40000)
    out = []
    for h in np.arange(rate, 900, rate):
        if h % 60:
            i = int(np.argmin(np.abs(f - h)))
            out.append(p[i - 2:i + 3].max() / np.median(np.r_[p[i - 30:i - 8], p[i + 9:i + 31]]))
    return float(np.median(out))


def line_amplitude(x, rate, fs=FS):
    """Amplitude (uV) of the component at `rate` over one minute, less the median of its neighbours within 0.5 Hz."""
    a = 2 * np.abs(np.fft.rfft(x * np.hanning(len(x)))) / (len(x) / 2)
    i = int(rate * len(x) / fs)
    return a[i - 2:i + 3].max(), np.median(np.r_[a[i - 30:i - 5], a[i + 6:i + 31]])


def _inherited_draw(i):
    # what the authors' single_iteration does first: a draw from numpy's global generator, inside a forked worker
    return tuple(np.random.permutation(114)[:20])


def distinct_draws(workers, n=1000):
    """How many different orders n draws give when forked workers inherit one state (CL10 cells 3 and 18)."""
    import concurrent.futures
    import multiprocessing
    np.random.seed(0)
    with concurrent.futures.ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as ex:
        return len(set(ex.map(_inherited_draw, range(n))))
