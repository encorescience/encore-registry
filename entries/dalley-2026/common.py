"""Labels, published tables and statistics shared by the two notebooks on DANDI:002018 (version 0.261117.2218).

The paper's per-cell tables are read from its repository at a fixed commit. Method details are cited by the
names the claims file uses (KW, ETA, RF, DEPTH, DP), and where the claims file leaves one open, by the passage
or the code file it was taken from.
"""
import functools
import io
import itertools
import json
import os
import time
import urllib.error
import urllib.request
import warnings
import zlib

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import statsmodels.api as sm  # noqa: E402
import statsmodels.formula.api as smf  # noqa: E402
from scikit_posthocs import posthoc_dunn  # noqa: E402
from scipy import stats  # noqa: E402
from sklearn.ensemble import RandomForestClassifier  # noqa: E402
from sklearn.impute import KNNImputer  # noqa: E402
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score  # noqa: E402
from sklearn.model_selection import (GridSearchCV, StratifiedKFold, cross_val_predict,  # noqa: E402
                                     train_test_split)
from sklearn.neighbors import LocalOutlierFactor  # noqa: E402
from sklearn.preprocessing import RobustScaler, StandardScaler  # noqa: E402

warnings.filterwarnings("ignore")
COMMIT = "a80766e28a480cd151761df6d50de6663987419d"
REPO = f"https://raw.githubusercontent.com/AllenInstitute/human_patchseq_excitatory/{COMMIT}/"
E_DIR = "data/human/electrophysiology/"
M_DIR = "data/human/morphology/"
VEN = 1263702688  # the von Economo neuron, left out of the classifiers (STAR Methods; ephys_classifiers.ipynb)
SUBCLASSES = ["L2/3 IT", "L4 IT", "L5 IT", "L5/6 NP", "L5 ET", "L6 IT Car3", "L6 IT", "L6 CT", "L6b"]
LAYERS = [f"Layer {i}" for i in range(2, 7)]
CHIRP = ["combined_peak_freq_chirp", "combined_peak_impedance_chirp"]
DEPTH = "depth_from_pia_norm"
# The electrophysiology features of ephys_feature_map.csv that the recordings of this attempt give.
FEATS = ["combined_sag", "combined_baseline", "rheobase_i", "fi_fit_slope", "combined_input_resistance_SS",
         "combined_tau", "latency", "combined_upstroke_downstroke_ratio", "combined_ap_threshold",
         "combined_ap_peak", "combined_width", "combined_upstroke", "combined_downstroke", "combined_trough_v",
         "combined_fast_trough_v", "avg_rate", "mean_isi", "adapt_mean", "isi_adapt_ratio",
         "trough_slowdeltav", "combined_ap_height", "first_isi_inv"]


def seeds(claim):
    """The claim's seed and the four more the protocol asks for."""
    s = zlib.crc32(f"dalley-2026/{claim}".encode())
    return [(s + k) % 2**32 for k in (0, 1000, 2000, 3000, 4000)]


@functools.lru_cache(maxsize=None)
def fetch(path):
    url = path if path.startswith("http") else REPO + path
    for wait in (5, 15, 30, 60, 120, 240, 0):  # GitHub answers 503 at times, for minutes
        try:
            with urllib.request.urlopen(url) as r:
                return r.read()
        except urllib.error.URLError:
            if not wait:
                raise
            time.sleep(wait)


def table(path, index=None):
    df = pd.read_csv(io.BytesIO(fetch(path)), low_memory=False)
    if index:
        df = df.set_index(index)
        df.index = df.index.astype(int)
    return df


def labels():
    """The paper's per-cell metadata, with the names its code gives the groups (ephys_statistics.ipynb):
    L5 ET(ME) belongs to subclass L5 ET, and L2/3 IT supertypes are named by layer."""
    m = table("data/human/metadata/20260807/human_metadata.csv")
    m = m[m.cell_id.notna()].copy()
    m.index = m.cell_id.astype(int)
    rename = json.loads(fetch("data/formatting_dicts/L23_ttype_rename.json"))
    layer = json.loads(fetch("data/formatting_dicts/ttype_layer_dict.json"))
    me = {"L5 ET_ME": "L5 ET(ME)"}
    m["supertype"] = m.cluster_label_Hierarchical.replace(me).map(lambda x: rename.get(x, x))
    m["subclass"] = m.subclass_label_Hierarchical.replace({"L5 ET_ME": "L5 ET", "L5 ET(ME)": "L5 ET"})
    m["layer"] = m.supertype.map(layer)
    return m


def link(sessions, meta):
    """The files carry no cell identifier. The paper's cell_id that follows a session id is that of its cell."""
    ids = np.sort(meta.index.values)
    return ids[np.searchsorted(ids, np.asarray(sessions), side="right")]


def impute(df, feats, group="subclass", k=100):
    """STAR Methods, Effect size: missing values imputed within subclass (KNN, up to 100 neighbours)."""
    out = df.copy()
    for _, g in df.groupby(group):
        for f in feats:
            if g[f].isna().all():
                out.loc[g.index, f] = df[f].median()
        X = out.loc[g.index, feats].astype(float)
        out[feats] = out[feats].astype(float)
        out.loc[g.index, feats] = KNNImputer(n_neighbors=min(k, len(g))).fit_transform(X)
    return out


# ---- KW and ETA -----------------------------------------------------------------------------------------
def bh(p):
    p = np.asarray(p, float)
    out, ok = np.full(len(p), np.nan), np.isfinite(p)
    if ok.any():
        out[ok] = stats.false_discovery_control(p[ok])
    return out


def kw(df, feats, col, groups):
    """Kruskal-Wallis per feature with BH over the features; Dunn with BH over the pairs of a feature."""
    rows, d = [], df[df[col].isin(groups)]
    for f in feats:
        gs = [g for g in (d.loc[d[col] == x, f].dropna() for x in groups) if len(g)]
        n = sum(map(len, gs))
        h, p = stats.kruskal(*gs) if len(gs) > 1 and d[f].nunique() > 1 else (np.nan, np.nan)
        rows.append({"feature": f, "n": n, "k": len(gs), "H": h, "p": p,
                     "eta2": (h - len(gs) + 1) / (n - len(gs)) if n > len(gs) else np.nan})
    r = pd.DataFrame(rows).set_index("feature")
    r.insert(4, "q", bh(r.p))
    return r


def dunn(df, f, col, groups):
    d = df[df[col].isin(groups)][[col, f]].dropna()
    return posthoc_dunn(d, val_col=f, group_col=col, p_adjust="fdr_bh")


def pair(dn, a, b):
    return float(dn.loc[a, b]) if a in dn.index and b in dn.index else np.nan


def ranking(df, feats, col, groups):
    """ETA: features by eta squared, on values already imputed."""
    return kw(df, feats, col, groups).eta2.sort_values(ascending=False)


def by_group(df, feats, col, groups):
    """Cells and median [quartiles] per group."""
    out = {}
    for g in groups:
        d = df[df[col] == g]
        out[g] = {"n": len(d), **{f: "-" if d[f].notna().sum() == 0 else
                                  "{:.4g} [{:.4g}, {:.4g}]".format(*d[f].quantile([.5, .25, .75])) for f in feats}}
    return pd.DataFrame(out).T


# ---- DEPTH ----------------------------------------------------------------------------------------------
def depth_interaction(df, feats, col, depth=DEPTH):
    """Type II two-way ANOVA, feature ~ group * depth, BH over all terms and features (me_interaction.ipynb)."""
    rows = []
    for f in feats:
        d = df[[f, col, depth]].dropna().rename(columns={f: "y", col: "g", depth: "x"})
        a = sm.stats.anova_lm(smf.ols("y ~ C(g) + x + C(g):x", data=d).fit(), typ=2)
        rows += [{"feature": f, "term": t, "p": a.loc[k, "PR(>F)"], "n": len(d)}
                 for t, k in (("group", "C(g)"), ("depth", "x"), ("interaction", "C(g):x"))]
    r = pd.DataFrame(rows)
    r["q"] = bh(r.p)
    i = r[r.term == "interaction"].set_index("feature")
    return i.assign(q_interactions_only=bh(i.p)).drop(columns="term")


def depth_slopes(df, feats, depth=DEPTH):
    """Within a group: OLS with HC3 errors, robust F-test, BH over features, Pearson r."""
    rows = []
    for f in feats:
        d = df[[f, depth]].dropna()
        if len(d) < 4 or d[f].nunique() < 2:
            continue
        m = sm.OLS(d[f].astype(float), sm.add_constant(d[depth].astype(float))).fit(cov_type="HC3")
        r = stats.pearsonr(d[f], d[depth])
        ci = r.confidence_interval()
        rows.append({"feature": f, "n": len(d), "r": r[0], "r_low": ci.low, "r_high": ci.high,
                     "p": float(m.f_pvalue)})
    r = pd.DataFrame(rows).set_index("feature")
    r["q"] = bh(r.p)
    return r


# ---- DP -------------------------------------------------------------------------------------------------
def _preprocess(X):
    """pipelines.py: robust scaling, KNN imputation, extreme outliers to missing, KNN imputation."""
    X = KNNImputer().fit_transform(RobustScaler().fit_transform(X))
    for i in range(X.shape[1]):
        lof = LocalOutlierFactor(n_neighbors=min(20, len(X) - 1))
        lof.fit_predict(X[:, [i]])
        X[lof.negative_outlier_factor_ < -20, i] = np.nan
    return KNNImputer().fit_transform(X)


def dprime(df, feats, min_cells=3, seed=42):
    """Pairwise d' between the supertypes of df with at least min_cells cells (cluster_pairs.py)."""
    n = df.supertype.value_counts()
    df = df[df.supertype.map(n) >= min_cells]
    types = sorted(df.supertype.unique())
    if len(types) < 2:
        return pd.DataFrame(columns=["a", "b", "d"])
    X, rows = _preprocess(df[feats].values.astype(float)), []
    for a, b in itertools.combinations(types, 2):
        s = df.supertype.isin([a, b]).values
        y = (df.supertype[s] == b).values
        clf = RandomForestClassifier(class_weight="balanced_subsample", random_state=seed, n_jobs=1)
        p = cross_val_predict(clf, X[s], y, cv=min(3, y.sum(), (~y).sum()), method="predict_proba")[:, 1]
        auc = roc_auc_score(y, p)
        auc = (len(y) - 1) / len(y) if np.isclose(auc, 1) else 1 / len(y) if np.isclose(auc, 0) else auc
        rows.append({"a": a, "b": b, "d": abs(np.sqrt(2) * stats.norm.ppf(auc)), "n": len(y)})
    return pd.DataFrame(rows)


# ---- RF -------------------------------------------------------------------------------------------------
GRID = {"n_estimators": [50, 100, 150], "max_depth": [5, 10, 15], "min_samples_split": [2, 5, 10],
        "min_samples_leaf": [1, 2, 4]}


def classify(df, feats, label, min_cells, train=0.8, seed=42, by_paradigm=False):
    """Random forest of STAR Methods and the classifier notebooks: accuracy and weighted F1 on the test cells."""
    df = df.drop(index=VEN, errors="ignore")
    n = df[label].value_counts()
    df = df[df[label].map(n) >= min_cells]
    strata = df[label].astype(str) + ("_" + df.paradigm.astype(str) if by_paradigm else "")
    if strata.value_counts().min() < 2:
        return None
    X0, X1, y0, y1 = train_test_split(df[feats].astype(float), df[label], stratify=strata, train_size=train,
                                      random_state=seed)
    sc = StandardScaler().fit(X0)
    g = GridSearchCV(RandomForestClassifier(random_state=seed, class_weight="balanced"), GRID, n_jobs=4,
                     cv=StratifiedKFold(3, shuffle=True, random_state=seed), scoring="f1_weighted")
    g.fit(sc.transform(X0), y0)
    p = g.predict(sc.transform(X1))
    return {"accuracy": accuracy_score(y1, p), "f1": f1_score(y1, p, average="weighted"), "n": len(df),
            "n_test": len(y1), "classes": df[label].nunique(), "majority": y1.value_counts(normalize=True).max()}
