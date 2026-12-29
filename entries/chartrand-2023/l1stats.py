"""Cell tables and statistics of the attempt.

The tests follow patchseq_utils/analysis.py of the paper's code (AllenInstitute/patchseq_human_L1,
commit 7777857): run_kw_dunn, run_twosamp, run_correlations, run_species_subclass_stats,
select_distinct and fisher_test_all.
"""
import io
import re
import warnings
from itertools import combinations
from urllib.parse import quote

import numpy as np
import pandas as pd
import scikit_posthocs as skp
import statsmodels.formula.api as smf
from scipy import stats
from scipy.stats import norm
from sklearn.impute import KNNImputer
from sklearn.metrics import roc_auc_score
from sklearn.mixture import GaussianMixture
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import PowerTransformer, RobustScaler
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.multitest import multipletests

from l1ephys import download

REPO = ("https://raw.githubusercontent.com/AllenInstitute/patchseq_human_L1/"
        "7777857c1b89b19735e45fd9c9bd7493cc1d805c/data/")
HUMAN = {"LAMP5": ["LAMP5 LCP2", "LAMP5 DBP", "LAMP5 NMBR"], "MC4R": ["SST CHRNA4", "ADARB2 MC4R"],
         "PAX6": ["PAX6 CDH12", "PAX6 TNFAIP8L3"], "L1 VIP": ["VIP TSPAN12"],
         "other": ["SST BAGE2", "VIP PCDH20"]}
MOUSE = {"LAMP5": ["Lamp5 Lsp1", "Lamp5 Plch2 Dock5", "Lamp5 Ntn1 Npy2r"],
         "MC4R": ["Lamp5 Fam19a1 Tmem182", "Lamp5 Fam19a1 Pax6"], "PAX6": ["Lamp5 Krt73"],
         "L1 VIP": ["Sncg Vip Nptx2", "Vip Col15a1 Pde1a"]}
CORE = ["LAMP5", "MC4R", "PAX6", "L1 VIP"]
HTYPES = [t for v in HUMAN.values() for t in v]
MTYPES = [t for v in MOUSE.values() for t in v]
SUB_H = {t: k for k, v in HUMAN.items() for t in v}
SUB_M = {t: k for k, v in MOUSE.items() for t in v}


def repo_bytes(name):
    return download(REPO + quote(name))


def repo_csv(name, **kw):
    return pd.read_csv(io.BytesIO(repo_bytes(name)), low_memory=False, **kw)


def fdr(p):
    return multipletests(np.asarray(p, float), method="fdr_bh")[1]


def complete(data, features, frac):
    """Features with more than frac non-missing values."""
    return [f for f in features if data[f].notna().mean() > frac]


def kruskal(data, features, group):
    rows = []
    for f in features:
        d = data[[f, group]].dropna()
        g = [x[f].values for _, x in d.groupby(group, observed=True)]
        try:
            h, p = stats.kruskal(*g)
        except ValueError:
            h, p = np.nan, 1.0
        rows.append(dict(feature=f, n=len(d), H=h, p=p, eps2=h / (len(d) - 1)))
    out = pd.DataFrame(rows).set_index("feature")
    out["p_fdr"] = fdr(out.p.fillna(1))
    return out.sort_values("p")


def dunn(data, feature, group, pairs=None):
    """Dunn's test, Benjamini-Hochberg over the listed pairs (all pairs by default)."""
    d = data[[feature, group]].dropna()
    d = d.assign(**{group: d[group].astype(str)})
    p = skp.posthoc_dunn(d, val_col=feature, group_col=group, p_adjust=None)
    here = list(p.index)
    pairs = [q for q in (pairs or combinations(here, 2)) if q[0] in here and q[1] in here]
    out = pd.DataFrame([dict(a=a, b=b, median_a=d[feature][d[group] == a].median(),
                             median_b=d[feature][d[group] == b].median(), p=p.loc[a, b])
                        for a, b in pairs])
    out["p_fdr"] = fdr(out.p)
    return out


def two_sample(data, features, mask, method="exact"):
    """Two-sided Mann-Whitney test of mask against the rest for each feature, r = 2 AUC - 1."""
    rows = []
    for f in features:
        a, b = data[f][mask].dropna(), data[f][~mask].dropna()
        if len(a) == 0 or len(b) == 0:
            continue
        u, p = stats.mannwhitneyu(a, b, method=method)
        rows.append(dict(feature=f, n_in=len(a), n_out=len(b), median_in=a.median(),
                         median_out=b.median(), r=2 * u / (len(a) * len(b)) - 1, p=p))
    out = pd.DataFrame(rows).set_index("feature")
    out["p_fdr"] = fdr(out.p)
    return out.sort_values("p")


def correlations(data, features, x, dropouts=True):
    rows = []
    for f in features:
        if dropouts and (data[f] > 1).sum() < 5:
            continue
        d = data[[f, x]].dropna()
        rho, p = stats.spearmanr(d[f], d[x])
        rows.append(dict(feature=f, n=len(d), rho=rho, p=p))
    out = pd.DataFrame(rows).set_index("feature")
    out["p_fdr"] = fdr(out.p)
    return out.sort_values("p")


def species_anova(data, features, ranks, typ):
    """Two-way ANOVA species * subclass per feature, on an OLS fit with HC3 covariance.

    statsmodels uses the fit's HC3 covariance for Type II tests and ignores it for Type I, whose F
    is computed from the sums of squares. Features missing from a species by subclass cell are
    left out: their interaction is not estimable. A species by subclass group of one cell has
    leverage 1, so its HC3 variance is 0/0 and a Type II p-value would be rounding noise. The Type II
    p-values of such a feature are given as missing and left out of the FDR correction.
    """
    rows = []
    for f in features:
        d = data[[f, "species", "sub"]].dropna().rename(columns={f: "y"})
        if ranks:
            d["y"] = d.y.rank()
        sizes = d.groupby(["species", "sub"]).size()
        if len(sizes) < 2 * d["sub"].nunique():
            continue
        if typ == 2 and sizes.min() < 2:
            rows.append(dict(feature=f, n=len(d), p_species=np.nan, p_inter=np.nan, eta=np.nan))
            continue
        fit = smf.ols("y ~ C(species) * C(sub)", d).fit(cov_type="HC3")
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            a = anova_lm(fit, typ=typ)
        ss = a["sum_sq"]
        rows.append(dict(feature=f, n=len(d), p_species=a["PR(>F)"]["C(species)"],
                         p_inter=a["PR(>F)"]["C(species):C(sub)"],
                         eta=ss["C(species)"] / (ss["C(species)"] + ss["Residual"])))
    out = pd.DataFrame(rows).set_index("feature")
    for col in ("p_species", "p_inter"):
        ok = out[col].notna()
        out[col + "_fdr"] = np.nan
        if ok.any():
            out.loc[ok, col + "_fdr"] = fdr(out.loc[ok, col])
    return out


def distinct(ranked, corr, n=10, threshold=0.8):
    out = []
    for x in ranked:
        if len(out) == n:
            break
        if all(abs(corr.loc[x, y]) <= threshold for y in out):
            out.append(x)
    return out


def fisher_each(labels, group):
    """One against rest Fisher's exact test of every label against a two-level group."""
    rows = []
    for c in pd.unique(labels):
        tab = pd.crosstab(group, labels == c)
        share = tab[True] / tab.sum(axis=1)
        rows.append(dict(label=c, p=stats.fisher_exact(tab)[1], **{f"share {k}": v for k, v in share.items()}))
    out = pd.DataFrame(rows).set_index("label")
    out["p_fdr"] = fdr(out.p)
    return out


# ---- discriminants, clustering, classification ------------------------------------------------

def outliers_to_nan(X, cut=-20):
    X = X.copy()
    for i in range(X.shape[1]):
        ok = np.isfinite(X[:, i])
        lof = LocalOutlierFactor().fit(X[ok][:, [i]])
        X[np.flatnonzero(ok)[lof.negative_outlier_factor_ < cut], i] = np.nan
    return X


def preprocess(X):
    """preproc_pipeline of the code: RobustScaler, KNN, outliers per feature, KNN."""
    X = KNNImputer().fit_transform(RobustScaler().fit_transform(np.asarray(X, float)))
    return KNNImputer().fit_transform(outliers_to_nan(X))


def auc_dprime(y, score):
    area = roc_auc_score(y, score)
    if np.isclose(area, 1):
        area = (len(y) - 1) / len(y)
    return np.sqrt(2) * norm.ppf(area)


def forest_dprime(X, labels, types, seed, folds=5):
    """Pairwise d' from random forest probabilities under stratified cross-validation. attrs["auc_1"] is
    the number of pairs with an AUC of 1, whose d' is set by the number of cells."""
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import cross_val_predict
    labels = np.asarray(labels)
    out, full = pd.DataFrame(0.0, index=types, columns=types), 0
    for a, b in combinations(types, 2):
        s = np.isin(labels, [a, b])
        y = labels[s] == a
        k = min(folds, y.sum(), (~y).sum())
        clf = RandomForestClassifier(class_weight="balanced_subsample", random_state=seed)
        score = cross_val_predict(clf, X[s], y, method="predict_proba", cv=k)[:, 1]
        out.loc[a, b] = out.loc[b, a] = auc_dprime(y, score)
        full += bool(np.isclose(roc_auc_score(y, score), 1))
    out.attrs["auc_1"] = full
    return out


def pair_values(matrix, sub):
    """Upper triangle of a d' matrix with a within-subclass flag (other is not a subclass)."""
    t = list(matrix.index)
    return pd.DataFrame([dict(a=a, b=b, d=matrix.loc[a, b],
                              within=sub[a] == sub[b] and sub[a] != "other")
                         for a, b in combinations(t, 2)])


def gmm_labels(X, seed=0, subsets=None):
    """Cluster of every cell (0 or 1) in a two-component Gaussian mixture on each single feature and each
    pair of features. The fits do not use the subclass labels, so they serve every target."""
    if subsets is None:
        subsets = [(i,) for i in range(X.shape[1])] + list(combinations(range(X.shape[1]), 2))
    out = np.zeros((len(subsets), len(X)), bool)
    for k, s in enumerate(subsets):
        np.random.seed(seed)
        out[k] = GaussianMixture(2, init_params="kmeans", n_init=5).fit_predict(X[:, s]).astype(bool)
    return subsets, out


def cluster_f1(clusters, target):
    """F1 of the component that holds most of the target's cells, for each row of clusters. target may be
    one boolean vector, or cells x permutations."""
    t = np.asarray(target, float).reshape(clusters.shape[1], -1)
    hit, size, n = clusters @ t, clusters.sum(axis=1)[:, None], t.sum(axis=0)
    major = hit / n > 0.5
    tp, cells = np.where(major, hit, n - hit), np.where(major, size, clusters.shape[1] - size)
    return 2 * tp / (cells + n)


def power_impute(X):
    return KNNImputer().fit_transform(PowerTransformer().fit_transform(np.asarray(X, float)))


# ---- cell tables ------------------------------------------------------------------------------

def layer_of(text):
    m = re.search(r"[0-9/]+", str(text)) if pd.notna(text) else None
    return m.group() if m else None


def human_table():
    """Strict human L1 cells of the paper's table with layer, subclass and session id."""
    h = repo_csv("human_l1_dataset_2023_02_06.csv", index_col=0)
    strict = repo_csv("human_l1_dataset_strict.csv", index_col=0).index
    depth = repo_csv("human_layer_depths_2023_02_06.csv", index_col="specimen_id")
    h = h.assign(sub=h["t-type"].map(SUB_H), ttype=h["t-type"].where(h["t-type"].isin(HTYPES)),
                 site=h.collaborator.fillna("AIBS"), strict=h.index.isin(strict),
                 session=h.nwb_path.str.extract(r"Ephys_Roi_Result_(\d+)")[0],
                 soma_layer=depth.layer.reindex(h.index).map(lambda x: x[5:] if isinstance(x, str) else None))
    return h


def mouse_table():
    m = repo_csv("mouse_l1_dataset_2023_02_06.csv", index_col=0)
    strict = repo_csv("mouse_l1_dataset_strict.csv", index_col=0).index
    depth = repo_csv("mouse_layer_depths_2022_09_02.csv", index_col="specimen_id")
    return m.assign(sub=m["t-type"].map(SUB_M), ttype=m["t-type"].where(m["t-type"].isin(MTYPES)),
                    strict=m.index.isin(strict), session=m.nwb_path.str.extract(r"Ephys_Roi_Result_(\d+)")[0],
                    ccf=m.structure.map(layer_of),
                    soma_layer=depth.layer.reindex(m.index).map(lambda x: x[5:] if isinstance(x, str) else None))


def clean(features):
    """The code's filters on human features (l1_load.py): implausible values set missing."""
    f = features.copy()
    for c in ("first_isi_inv_hero", "first_isi_inv_rheo", "input_resistance", "input_resistance_ss"):
        if c in f:
            f.loc[f[c] > 1000, c] = np.nan
    return f


def morphology(table, species):
    """The paper's morphology features (skeleton-keys) joined to a cell table, strict L1 cells only."""
    x = repo_csv(f"RawFeatureWide_{species}+derivatives.csv", index_col="specimen_id")
    x = x.drop(columns=[c for c in x if c.startswith("Unnamed")])
    names = list(x.columns)
    out = table.join(x, how="inner", rsuffix="_morph")
    return out[out.strict], names


def classifier():
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    return make_pipeline(RobustScaler(), KNNImputer(), LogisticRegression(class_weight="balanced"))


def classify_cv(X, y, seed):
    """Accuracy (mean over folds) and balanced accuracy of repeated stratified 5-fold cross-validation."""
    from sklearn.model_selection import RepeatedStratifiedKFold
    k = len(np.unique(y))
    acc, table = [], np.zeros((k, k))
    for train, test in RepeatedStratifiedKFold(random_state=seed).split(X, y):
        p = classifier().fit(X[train], y[train]).predict(X[test])
        acc.append((p == y[test]).mean())
        np.add.at(table, (y[test], p), 1)
    return np.mean(acc), np.mean(np.diag(table) / table.sum(axis=1))


def site_aligned(data, features):
    """Features that do not differ by recording site: ANOVA p > 0.05 and R2 < 0.05 (Methods)."""
    keep = []
    for f in features:
        fit = smf.ols("y ~ C(site)", data[["site", f]].dropna().rename(columns={f: "y"})).fit(cov_type="HC3")
        if anova_lm(fit, typ=2)["PR(>F)"].iloc[0] > 0.05 and fit.rsquared < 0.05:
            keep.append(f)
    return keep


def rows(table, names, digits=3):
    """The named rows of a result table as text, for printing."""
    return table.reindex(names).to_string(float_format=lambda x: f"{x:.{digits}g}")


def by_donor(data, feature, group, donor="donor_name"):
    """Donors, cells and the spread of donor medians in each group, and a rank test on donor medians."""
    med = data.dropna(subset=[feature]).groupby([group, donor], observed=True)[feature].agg(["median", "size"]).reset_index()
    out = med.groupby(group, observed=True).agg(donors=("median", "size"), cells=("size", "sum"),
                                                q25=("median", lambda x: x.quantile(.25)), donor_median=("median", "median"),
                                                q75=("median", lambda x: x.quantile(.75)))
    parts = [x["median"].values for _, x in med.groupby(group, observed=True)]
    return out, stats.kruskal(*parts)[1]
