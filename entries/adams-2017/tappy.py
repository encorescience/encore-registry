"""Loading, features and the ensemble classifier for the Tappy keystroke data (PhysioNet tappy 1.0.0).

Adams WR (2017), PLoS ONE 12(11): e0188226, doi:10.1371/journal.pone.0188226. Group B is the
neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd 1.0.0), the paper's ref 44.

Files are read whole into memory from https://physionet.org/files/<slug>/<version>/<path> and
checked against the SHA-256 in the version's SHA256SUMS.txt; nothing is written to disk.

Where the parameters come from (claims file = claims/adams-2017.yaml, whose header names the open
details O1 to O9):

- Columns of the keystroke files: the project page (UserKey, Date, Timestamp, Hand, Hold time,
  Direction, Latency time, Flight time). The files are tab separated, not comma separated as the
  page says. Lines that do not parse (wrong user key, hand or direction, or a non-numeric time)
  are dropped and counted.
- Analysis subset: Materials and methods, Data analysis, the three filters (at least 2000
  keystrokes; PD only of 'Mild' impact; no levodopa). A PD participant whose Impact field is
  empty is counted as Mild under `blank_impact_mild=True`: an assumption, from Table 3, whose
  'All Participants' Mild count of 68 is reached only by counting the four PD participants with an
  empty Impact as Mild (64 + 4).
- Features: Table 4. Hold: mean, standard deviation, skewness, kurtosis of the hold time of
  left-hand and of right-hand keys, and the mean difference left minus right (9). Latency: the
  same four moments for LR, RL, LL, RR latencies, and the mean differences LR minus RL and LL minus
  RR (18). Space-key pairs enter no feature (Table 1). Skewness and kurtosis are the
  bias-corrected sample skewness and excess kurtosis, as Math.NET Numerics computes them (claims
  file header, a standard choice). `pause` drops latencies above 800 ms (O4 a; Table 1 calls them a
  pause); `absdiff` takes absolute mean differences (O5 b).
- `clean`: an assumption on data cleaning, which the paper does not describe. False keeps every
  parsed row as recorded. True keeps hold times in [0, 5000) ms, the range the Group B dataset's
  own loader (nqDataLoader.py, sanityCheck) keeps, and drops rows repeated exactly (same user,
  date, timestamp and times), which the files hold (see the notebook's data check).
- Pre-processing: Materials and methods, Pre-processing: mean imputation, scaling to 0 to 1,
  then LDA on the Hold and on the Latency group separately.
- Classifiers: Table 5, scikit-learn defaults (Data reliability and cross-validation, last
  paragraph: "the default parameters for each Scikit-Learn model were used"). SVC and NuSVC take
  probability=True, which the mean-probabilities classifier needs (claims file header).
  `old_defaults=True` sets the defaults of scikit-learn 0.18/0.19 that differ from the current
  ones for these models (O3 b): LogisticRegression(solver='liblinear'), RandomForest with 10
  trees, and gamma='auto' for SVC and NuSVC. 0.19 cannot be installed on this Python, so the old
  defaults are set by hand.
- Combination: Classification, paragraph 3, and Eq 2 as the claims file reads it (O2): (a)
  P = (H + Wt L) / (1 + Wt), (b) P = (H + Wt L) / 2, Wt = 1.2; P >= 0.5 is PD.
- Evaluation (O1): 'a' stratified 10-fold CV, shuffled, pre-processing fitted in each training
  fold; 'b' pre-processing fitted once on all participants, then 10-fold CV of the classifiers;
  'c' one random 65:35 split (train_test_split, not stratified), fitted on 65%, probabilities for
  all; 'd' as 'c', metrics on the 35% only; 'e' metrics per fold averaged over the ten folds of 'a'
  or 'b'.
- Group B key mapping (O8): the touch-typing split of the letter keys, letters only, space as S;
  other keys dropped. Latency is the press-to-press time between consecutive kept keys. Rows with a
  press or release time that is not positive (819 rows in 78 of the 116 files, press near -1.4e9 s) are
  dropped before this, as the dataset's loader nqDataLoader.py (sanityCheck) drops them.
- Random states: every split and every model takes its seed from the claim's seed (notebook).
"""

from __future__ import annotations

import hashlib
import io
import warnings
import zipfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy import stats
from sklearn.base import clone
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import MinMaxScaler
from sklearn.svm import SVC, NuSVC
from sklearn.tree import DecisionTreeClassifier

TAPPY = "tappy/1.0.0"
TAPPY_DOI = "10.13026/c2k08d"
NQ = "nqmitcsxpd/1.0.0"
NQ_DOI = "10.13026/C2859Q"
BASE = "https://physionet.org/files/"
TAPPY_SHA = {
    "Archived-Data.zip": "d5fb550625211deed5a712705316bb4c79593d752f8403d9dc25e58c8230e580",
    "Archived-users.zip": "a15f5eeac9004aaba0aa3c31b81d791256b6012bc8ae64f6fc556cd607df77fd",
}
COLUMNS = ["user", "date", "ts", "hand", "hold", "dir", "lat", "flight"]
DIRECTIONS = ["LL", "LR", "RL", "RR", "LS", "SL", "RS", "SR", "SS"]
PAUSE_MS = 800.0          # Table 1
MIN_KEYS_A = 2000         # Data analysis
MIN_KEYS_B = 500          # Results validation using an independent dataset
MILD_UPDRS_B = 20         # Table 6
WT = 1.2                  # Classification, Eq 2
HOLD_RANGE_CLEAN = (0.0, 5000.0)  # nqDataLoader.py sanityCheck: 0 <= HT < 5 s
LEFT_KEYS = set("qwertasdfgzxcvb")    # O8
RIGHT_KEYS = set("yuiophjklnm")       # O8

HOLD_FEATURES = [f"hold_{h}_{m}" for h in "LR" for m in ("mean", "sd", "skew", "kurt")] + ["hold_LminusR"]
LAT_FEATURES = [f"lat_{p}_{m}" for p in ("LR", "RL", "LL", "RR") for m in ("mean", "sd", "skew", "kurt")] + [
    "lat_LRminusRL", "lat_LLminusRR"]
FEATURES = HOLD_FEATURES + LAT_FEATURES
MODEL_NAMES = ["SVC", "MLP", "LR", "RF", "NuSVC", "DT", "KNN", "QDA"]


def fetch(slug_version: str, path: str, sha256: str | None = None) -> bytes:
    """Read one file whole and check its SHA-256."""
    r = requests.get(BASE + slug_version + "/" + path, timeout=300)
    r.raise_for_status()
    data = r.content
    if sha256 is not None:
        got = hashlib.sha256(data).hexdigest()
        if got != sha256:
            raise ValueError(f"{path}: SHA-256 {got} differs from {sha256}")
    return data


def load_users() -> pd.DataFrame:
    """One row per user file of Archived-users.zip, fields as written."""
    z = zipfile.ZipFile(io.BytesIO(fetch(TAPPY, "Archived-users.zip", TAPPY_SHA["Archived-users.zip"])))
    rows = []
    for name in z.namelist():
        if not name.endswith(".txt"):
            continue
        row = {"id": name.split("User_")[1][:-4]}
        for line in z.read(name).decode("latin-1").splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                row[k.strip()] = v.strip()
        rows.append(row)
    return pd.DataFrame(rows).set_index("id").sort_index()


def load_keystrokes() -> tuple[pd.DataFrame, dict]:
    """All keystroke rows of Archived-Data.zip that parse, and counts of what was dropped.

    Returns a frame with user (from the file name), file, date, ts, hand, dir (categorical),
    hold, lat, flight (float, ms) in file order.
    """
    z = zipfile.ZipFile(io.BytesIO(fetch(TAPPY, "Archived-Data.zip", TAPPY_SHA["Archived-Data.zip"])))
    parts, n_lines, n_files = [], 0, 0
    for name in sorted(z.namelist()):
        if not name.endswith(".txt"):
            continue
        n_files += 1
        d = pd.read_csv(io.BytesIO(z.read(name)), sep="\t", header=None, usecols=range(8), names=COLUMNS,
                        dtype=str, encoding="latin-1")
        n_lines += len(d)
        fname = name.split("/")[-1]
        owner = fname.split("_")[0]
        for c in ("hold", "lat", "flight"):
            d[c] = pd.to_numeric(d[c], errors="coerce")
        ok = (d.user == owner) & d.hand.isin(["L", "R", "S"]) & d["dir"].isin(DIRECTIONS) \
            & d[["hold", "lat", "flight"]].notna().all(axis=1) & d.date.str.fullmatch(r"\d{6}").fillna(False) \
            & d.ts.str.fullmatch(r"\d\d:\d\d:\d\d\.\d{3}").fillna(False)
        d = d[ok].drop(columns="user")
        d.insert(0, "user", owner)
        d.insert(1, "file", fname)
        parts.append(d)
    k = pd.concat(parts, ignore_index=True)
    for c in ("user", "file", "hand", "dir", "date"):
        k[c] = k[c].astype("category")
    for c in ("hold", "lat", "flight"):
        k[c] = k[c].astype("float32")
    info = {"files": n_files, "lines": n_lines, "parsed": len(k), "dropped": n_lines - len(k)}
    return k, info


def analysis_subset(users: pd.DataFrame, counts: pd.Series, min_keys: int = MIN_KEYS_A,
                    blank_impact_mild: bool = True) -> pd.DataFrame:
    """The three filters of Data analysis, on users who have keystroke data."""
    u = users.copy()
    u["n_keys"] = counts.reindex(u.index)
    u = u[u.n_keys.notna()]
    mild = u.Impact.eq("Mild") | (blank_impact_mild & u.Impact.eq(""))
    keep = (u.n_keys >= min_keys) & u.Levadopa.eq("False") & (u.Parkinsons.eq("False") | mild)
    s = u[keep].copy()
    s["pd"] = s.Parkinsons.eq("True").astype(int)
    return s


def _moments(x: np.ndarray) -> list[float]:
    x = np.asarray(x, dtype=float)
    if len(x) < 4:
        return [np.nan] * 4
    return [x.mean(), x.std(ddof=1), stats.skew(x, bias=False), stats.kurtosis(x, bias=False)]


def features_from(hand: np.ndarray, hold: np.ndarray, direction: np.ndarray, lat: np.ndarray,
                  pause: bool, absdiff: bool) -> dict:
    """The 27 features of Table 4 for one participant."""
    f = {}
    for h in "LR":
        for m, v in zip(("mean", "sd", "skew", "kurt"), _moments(hold[hand == h])):
            f[f"hold_{h}_{m}"] = v
    diff = f["hold_L_mean"] - f["hold_R_mean"]
    f["hold_LminusR"] = abs(diff) if absdiff else diff
    if pause:
        keep = lat <= PAUSE_MS
        direction, lat = direction[keep], lat[keep]
    for p in ("LR", "RL", "LL", "RR"):
        for m, v in zip(("mean", "sd", "skew", "kurt"), _moments(lat[direction == p])):
            f[f"lat_{p}_{m}"] = v
    d1 = f["lat_LR_mean"] - f["lat_RL_mean"]
    d2 = f["lat_LL_mean"] - f["lat_RR_mean"]
    f["lat_LRminusRL"] = abs(d1) if absdiff else d1
    f["lat_LLminusRR"] = abs(d2) if absdiff else d2
    return f


def clean_rows(k: pd.DataFrame) -> pd.DataFrame:
    """The `clean` reading: hold in [0, 5000) ms and exact repeats dropped."""
    lo, hi = HOLD_RANGE_CLEAN
    k = k[(k.hold >= lo) & (k.hold < hi)]
    return k[~k.duplicated(subset=["user", "date", "ts", "hand", "hold", "dir", "lat", "flight"])]


def feature_table(k: pd.DataFrame, ids, pause: bool, absdiff: bool, first_n: int | None = None) -> pd.DataFrame:
    """Features of the participants `ids`, from their keystroke rows `k` (optionally the first N)."""
    rows = {}
    for uid, g in k[k.user.isin(ids)].groupby("user", observed=True, sort=False):
        if first_n is not None:
            g = g.iloc[:first_n]
        rows[uid] = features_from(g.hand.to_numpy(str), g.hold.to_numpy(float), g["dir"].to_numpy(str),
                                  g.lat.to_numpy(float), pause, absdiff)
    return pd.DataFrame.from_dict(rows, orient="index").reindex(list(ids))[FEATURES]


# ---------------------------------------------------------------- Group B (nqmitcsxpd)

def nq_sums() -> dict:
    txt = fetch(NQ, "SHA256SUMS.txt").decode()
    return {line.split()[1]: line.split()[0] for line in txt.splitlines() if line.strip()}


def load_group_b() -> tuple[pd.DataFrame, dict]:
    """Ground truth of both MIT-CSXPD sets, and every typing file as raw bytes, checked."""
    sums = nq_sums()
    gts = []
    for ds in ("MIT-CS1PD", "MIT-CS2PD"):
        path = f"{ds}/GT_DataPD_{ds}.csv"
        g = pd.read_csv(io.BytesIO(fetch(NQ, path, sums[path])))
        g["set"] = ds
        gts.append(g)
    gt = pd.concat(gts, ignore_index=True)
    paths = []
    for _, r in gt.iterrows():
        for col in ("file_1", "file_2"):
            if isinstance(r.get(col), str):
                paths.append(f"{r['set']}/data_{r['set']}/{r[col]}")
    with ThreadPoolExecutor(8) as ex:
        raw = dict(zip(paths, ex.map(lambda p: fetch(NQ, p, sums[p]), paths)))
    return gt, raw


def group_b_keystrokes(data: bytes) -> pd.DataFrame:
    """One MIT-CSXPD file converted to Tappy's elements (O8): hand, hold (ms), direction, latency (ms).

    Columns of the file (dataset page): key, hold time (s), release time (s), press time (s).
    Rows whose press or release time is not positive are dropped first, as the dataset's loader
    (nqDataLoader.py, sanityCheck) drops them: their press time is near minus 1.4e9 s, so their hold
    time and the next key's latency would be about 1.4e12 ms. Keys other than letters and space are
    then dropped; rows follow press time.
    """
    d = pd.read_csv(io.BytesIO(data), header=None, names=["key", "hold", "release", "press"])
    n_file = len(d)
    d = d[(d.press > 0) & (d.release > 0)]
    n_bad_time = n_file - len(d)
    d["key"] = d.key.astype(str)
    low = d.key.str.lower()
    hand = np.where(low.isin(LEFT_KEYS), "L", np.where(low.isin(RIGHT_KEYS), "R", np.where(d.key == "space", "S", "")))
    d["hand"] = hand
    d = d[d.hand != ""].sort_values("press", kind="stable")
    out = pd.DataFrame({"hand": d.hand.to_numpy(), "hold": d.hold.to_numpy() * 1000.0})
    press = d.press.to_numpy() * 1000.0
    out["lat"] = np.r_[np.nan, np.diff(press)]
    out["dir"] = np.r_[[""], [a + b for a, b in zip(out.hand.to_numpy()[:-1], out.hand.to_numpy()[1:])]]
    out.attrs["n_all"] = n_file
    out.attrs["n_bad_time"] = n_bad_time
    return out


def group_b_subjects(gt: pd.DataFrame, raw: dict) -> pd.DataFrame:
    """Per subject: PD, UPDRS-III, set, number of recordings, and keystroke counts (O6, O7)."""
    rows = []
    for _, r in gt.iterrows():
        files = [f"{r['set']}/data_{r['set']}/{r[c]}" for c in ("file_1", "file_2") if isinstance(r.get(c), str)]
        conv = [group_b_keystrokes(raw[p]) for p in files]
        rows.append({"pID": r["pID"], "set": r["set"], "pd": int(bool(r["gt"])), "updrs": r["updrs108"],
                     "n_files": len(files),
                     "keys_all_first": conv[0].attrs["n_all"], "keys_all_pooled": sum(c.attrs["n_all"] for c in conv),
                     "keys_kept_first": len(conv[0]), "keys_kept_pooled": sum(len(c) for c in conv)})
    return pd.DataFrame(rows).set_index("pID")


def group_b_features(gt: pd.DataFrame, raw: dict, ids, pooled: bool, pause: bool, absdiff: bool,
                     clean: bool = True) -> pd.DataFrame:
    """Table 4 features for Group B subjects; `pooled` joins both recordings (O7 b), else the first."""
    g = gt.set_index("pID")
    rows = {}
    for pid in ids:
        r = g.loc[pid]
        cols = ("file_1", "file_2") if pooled else ("file_1",)
        parts = [group_b_keystrokes(raw[f"{r['set']}/data_{r['set']}/{r[c]}"]) for c in cols if isinstance(r.get(c), str)]
        k = pd.concat(parts, ignore_index=True)
        if clean:
            lo, hi = HOLD_RANGE_CLEAN
            k = k[(k.hold >= lo) & (k.hold < hi)]
        lat_ok = k.lat.notna() & (k.lat > 0)
        rows[pid] = features_from(k.hand.to_numpy(str), k.hold.to_numpy(float),
                                  np.where(lat_ok, k["dir"].to_numpy(str), ""), np.where(lat_ok, k.lat, np.nan),
                                  pause, absdiff)
    return pd.DataFrame.from_dict(rows, orient="index").reindex(list(ids))[FEATURES]


# ---------------------------------------------------------------- classifier

def make_models(seed: int, old_defaults: bool = False) -> list:
    """The eight models of Table 5 with scikit-learn defaults (O3 a) or the 0.18/0.19 ones (O3 b)."""
    if old_defaults:
        return [SVC(probability=True, gamma="auto", random_state=seed),
                MLPClassifier(random_state=seed),
                LogisticRegression(solver="liblinear"),
                RandomForestClassifier(n_estimators=10, random_state=seed),
                NuSVC(probability=True, gamma="auto", random_state=seed),
                DecisionTreeClassifier(random_state=seed),
                KNeighborsClassifier(),
                QuadraticDiscriminantAnalysis()]
    return [SVC(probability=True, random_state=seed), MLPClassifier(random_state=seed), LogisticRegression(),
            RandomForestClassifier(random_state=seed), NuSVC(probability=True, random_state=seed),
            DecisionTreeClassifier(random_state=seed), KNeighborsClassifier(), QuadraticDiscriminantAnalysis()]


class Prep:
    """Mean imputation, 0-1 scaling and (optionally) LDA, for one feature group."""

    def __init__(self, lda: bool = True):
        self.lda = lda

    def fit(self, X, y):
        self.imp = SimpleImputer(strategy="mean").fit(X)
        Xi = self.imp.transform(X)
        self.sc = MinMaxScaler().fit(Xi)
        if self.lda:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")  # collinear features
                self.ld = LinearDiscriminantAnalysis().fit(self.sc.transform(Xi), y)
        return self

    def transform(self, X):
        Z = self.sc.transform(self.imp.transform(X))
        return self.ld.transform(Z) if self.lda else Z


def _fit_predict(models, Xtr, ytr, Xte) -> np.ndarray:
    """Probability of PD from each model; returns (n_models, n_test). A failed fit gives NaN."""
    out = np.full((len(models), len(Xte)), np.nan)
    with warnings.catch_warnings():
        # convergence and deprecation warnings (SVC probability=True) are not results
        warnings.simplefilter("ignore")
        for i, m in enumerate(models):
            try:
                out[i] = clone(m).fit(Xtr, ytr).predict_proba(Xte)[:, 1]
            except Exception:  # noqa: BLE001 - counted by the caller as a failed fit
                pass
    return out


def group_probs(Xh, Xl, y, train, test, seed, old_defaults, lda=True, prep_on_all=False):
    """Per-model probabilities for the Hold and Latency groups on `test`, fitted on `train`."""
    res = {}
    for name, X in (("H", Xh), ("L", Xl)):
        prep = Prep(lda).fit(X if prep_on_all else X[train], y if prep_on_all else y[train])
        Z = prep.transform(X)
        res[name] = _fit_predict(make_models(seed, old_defaults), Z[train], y[train], Z[test])
    return res


def train_all_predict(XhA, XlA, yA, XhB, XlB, seed, old_defaults, o9: str = "a") -> dict:
    """Fit on all of Group A and give per-model probabilities for Group B (O9 a or b)."""
    res = {}
    for name, XA, XB in (("H", XhA, XhB), ("L", XlA, XlB)):
        prepA = Prep(True).fit(XA, yA)
        ZA = prepA.transform(XA)
        if o9 == "a":
            ZB = prepA.transform(XB)
        else:  # imputation and scaling fitted on Group B itself, LDA from Group A
            imp = SimpleImputer(strategy="mean").fit(XB)
            ZB = prepA.ld.transform(MinMaxScaler().fit_transform(imp.transform(XB)))
        res[name] = _fit_predict(make_models(seed, old_defaults), ZA, yA, ZB)
    return res


def combine(H: np.ndarray, L: np.ndarray, wt: float = WT, eq2: str = "a") -> np.ndarray:
    """Eq 2 as read in O2: (a) weighted mean, (b) divided by 2."""
    return (H + wt * L) / (1.0 + wt) if eq2 == "a" else (H + wt * L) / 2.0


def metrics(y, p) -> dict:
    y = np.asarray(y)
    pred = (np.asarray(p) >= 0.5).astype(int)
    tp = int(((pred == 1) & (y == 1)).sum()); tn = int(((pred == 0) & (y == 0)).sum())
    fp = int(((pred == 1) & (y == 0)).sum()); fn = int(((pred == 0) & (y == 1)).sum())
    auc = roc_auc_score(y, p) if len(set(y)) == 2 else np.nan
    return {"TP": tp, "TN": tn, "FP": fp, "FN": fn,
            "sens": 100.0 * tp / max(tp + fn, 1), "spec": 100.0 * tn / max(tn + fp, 1),
            "acc": 100.0 * (tp + tn) / len(y), "auc": auc}


def evaluate(Xh, Xl, y, scheme: str, seed: int, old_defaults: bool, lda: bool = True) -> dict:
    """Out-of-sample per-model probabilities under an O1 scheme ('a', 'b' or 'c').

    Returns H and L arrays (n_models, n), a mask of the participants scored, and the fold index of
    each participant (for 'e', the per-fold metrics).
    """
    n = len(y)
    H = np.full((8, n), np.nan); L = np.full((8, n), np.nan); fold = np.full(n, -1)
    if scheme in ("a", "b"):
        skf = StratifiedKFold(n_splits=10, shuffle=True, random_state=seed)
        for k, (tr, te) in enumerate(skf.split(np.zeros(n), y)):
            r = group_probs(Xh, Xl, y, tr, te, seed, old_defaults, lda, prep_on_all=(scheme == "b"))
            H[:, te], L[:, te] = r["H"], r["L"]
            fold[te] = k
        scored = np.ones(n, bool)
    elif scheme == "c":
        tr, te = train_test_split(np.arange(n), test_size=0.35, random_state=seed)
        allidx = np.arange(n)
        r = group_probs(Xh, Xl, y, tr, allidx, seed, old_defaults, lda)
        H[:], L[:] = r["H"], r["L"]
        scored = np.zeros(n, bool); scored[te] = True   # True marks the 35% test set
    else:
        raise ValueError(scheme)
    return {"H": H, "L": L, "fold": fold, "test": scored}


def readout(ev: dict, y, o1: str, eq2: str, wt: float = WT, models=None) -> dict:
    """Metrics of the combined probability for O1 reading o1 ('a'-'e' with 'e' given as 'e-a'/'e-b')."""
    idx = list(range(8)) if models is None else list(models)
    Hm = np.nanmean(ev["H"][idx], axis=0); Lm = np.nanmean(ev["L"][idx], axis=0)
    p = combine(Hm, Lm, wt, eq2)
    y = np.asarray(y)
    if o1 in ("a", "b", "c"):
        return {**metrics(y, p), "p": p}
    if o1 == "d":
        t = ev["test"]
        return {**metrics(y[t], p[t]), "p": p}
    if o1.startswith("e"):
        per = [metrics(y[ev["fold"] == k], p[ev["fold"] == k]) for k in range(10)]
        out = {m: float(np.nanmean([q[m] for q in per])) for m in ("sens", "spec", "acc", "auc")}
        return {**out, "p": p}
    raise ValueError(o1)


def welch_anova(a, b) -> tuple[float, float, float]:
    """Welch's one-way ANOVA for two groups: F, denominator df, p."""
    a = np.asarray(a, float); b = np.asarray(b, float)
    t = stats.ttest_ind(a, b, equal_var=False)
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    df2 = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    return float(t.statistic ** 2), float(df2), float(t.pvalue)
