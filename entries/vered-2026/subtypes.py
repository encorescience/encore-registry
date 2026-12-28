"""Clustering, robustness, clinical tests and claim outcomes for Vered et al. 2026 (see pdeeg.py).

"M1" to "M7" are the method notes in claims/vered-2026.yaml. The functions `outcome_*` apply the
criteria of that file to one set of cluster labels, so that the same rule is used for the labels of
random state 42, of other random states, and for the assignments the authors published.
"""

from __future__ import annotations

import itertools
import warnings

import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import linear_sum_assignment
from sklearn.cluster import DBSCAN, KMeans
from sklearn.impute import SimpleImputer
from sklearn.metrics import (adjusted_rand_score, calinski_harabasz_score, davies_bouldin_score,
                             silhouette_score)
from sklearn.mixture import GaussianMixture
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from statsmodels.stats.multitest import multipletests

from pdeeg import BANDS, FEATURES, REGION_OF

warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=FutureWarning)

STATE = 42                                   # random_state of the final models (M4)
CONDITIONS = ["sit", "walk"]
KM_SPACE, DB_SPACE = (3, 5), (6, 18)         # UMAP components and neighbours (Table S4)
ALGORITHMS = ["K-Means", "GMM", "DBSCAN"]

# Tables S9 to S11: LZC, PermEn, exponent at rest, then walking. Used only to name clusters (M5 a).
NAMING = {
    "K-Means": ([[.44, .97, .84, .49, 1.01, .37], [.36, .91, 1.64, .40, .98, 1.05], [.41, .92, 1.28, .48, 1.00, .57]],
                [[.05, .02, .37, .06, .01, .37], [.03, .03, .33, .07, .02, .31], [.03, .02, .26, .04, .02, .28]]),
    "GMM": ([[.44, .97, .88, .49, 1.01, .39], [.36, .91, 1.62, .39, .98, 1.08], [.40, .91, 1.36, .48, 1.00, .58]],
            [[.05, .02, .37, .06, .01, .36], [.03, .03, .34, .06, .02, .29], [.03, .02, .31, .04, .02, .29]]),
    "DBSCAN": ([[.42, .94, 1.07, .47, 1.00, .50], [.36, .91, 1.70, .40, .98, 1.14]],
               [[.04, .04, .40, .06, .02, .35], [.03, .02, .32, .06, .02, .31]])}
NAMING_COLUMNS = [(f, c) for c in CONDITIONS for f in ("LZC", "PermEn", "exponent")]


# ---------------------------------------------------------------- matrix (M3) and participant means
def feature_matrix(table):
    """PD patients by (feature, condition, region), z-scored over all electrodes, conditions and people."""
    z = table[["subject", "condition", "electrode"]].copy()
    z["region"] = z.electrode.map(REGION_OF)
    for f in FEATURES:
        z[f] = (table[f] - table[f].mean()) / table[f].std(ddof=0)
    m = z.groupby(["subject", "condition", "region"])[FEATURES].mean().unstack(["condition", "region"])
    m.columns.names = ["feature", "condition", "region"]
    return m[m.index.str.startswith("PD")].sort_index(axis=1)


def participant_means(table, columns=None):
    """All-electrode mean per participant and condition (Methods, Neurophysiological Profile)."""
    columns = columns or FEATURES + ["abs_" + b for b in BANDS]
    return table.groupby(["subject", "condition"])[columns].mean().unstack("condition")


# ---------------------------------------------------------------- models (M4)
def prepare(x):
    return StandardScaler().fit_transform(SimpleImputer(strategy="mean").fit_transform(x))


def umap_model(space, seed):
    import umap.umap_ as umap
    return umap.UMAP(n_components=int(space[0]), n_neighbors=int(space[1]), random_state=int(seed), n_jobs=1)


def cluster(name, e, seed=STATE):
    """The final model of Table S4 fitted in the embedding e."""
    if name == "K-Means":
        return KMeans(3, random_state=int(seed)).fit_predict(e)
    if name == "GMM":
        return GaussianMixture(3, covariance_type="tied", reg_covar=2.98e-7, init_params="kmeans", n_init=3,
                               random_state=int(seed)).fit_predict(e)
    return DBSCAN(eps=1.07, min_samples=20).fit_predict(e)


def fit_all(x, seed=STATE):
    """Labels of the three final models on a raw matrix x, all with one random state, and the two embeddings."""
    p = prepare(x)
    e = {KM_SPACE: umap_model(KM_SPACE, seed).fit_transform(p), DB_SPACE: umap_model(DB_SPACE, seed).fit_transform(p)}
    return {a: cluster(a, e[DB_SPACE if a == "DBSCAN" else KM_SPACE], seed) for a in ALGORITHMS}, e


def _fit_seed(job):
    x, seed = job
    return fit_all(x, seed)[0]


def validity(e, labels):
    """Silhouette, Calinski-Harabasz and Davies-Bouldin, noise left out; NaN for fewer than two clusters."""
    ok = labels != -1
    if len(np.unique(labels[ok])) < 2:
        return [np.nan] * 3
    return [silhouette_score(e[ok], labels[ok]), calinski_harabasz_score(e[ok], labels[ok]),
            davies_bouldin_score(e[ok], labels[ok])]


def _validity_job(job):
    x, i, seed = job
    labels, e = fit_all(np.delete(x, i, 0), seed)
    return [validity(e[DB_SPACE if a == "DBSCAN" else KM_SPACE], labels[a]) for a in ALGORITHMS]


def _robust_job(job):
    """One left-out patient: per trial, within-model ARI (two seeds) and between-model ARI (one shared seed)."""
    x, i, seeds, dbscan_trials = job
    p, out = prepare(np.delete(x, i, 0)), []

    def labels(seed, with_dbscan):
        e = umap_model(KM_SPACE, seed).fit_transform(p)
        l = {a: cluster(a, e, seed) for a in ("K-Means", "GMM")}
        if with_dbscan:
            l["DBSCAN"] = cluster("DBSCAN", umap_model(DB_SPACE, seed).fit_transform(p))
        return l

    def ari(u, v):
        return adjusted_rand_score(u, v) if u is not None and v is not None else np.nan
    for t, (s1, s2) in enumerate(seeds):
        a, b = labels(s1, t < dbscan_trials), labels(s2, t < dbscan_trials)
        out.append([ari(a.get(m), b.get(m)) for m in ALGORITHMS]
                   + [ari(a.get(u), a.get(v)) for u, v in itertools.combinations(ALGORITHMS, 2)])
    return out


# ---------------------------------------------------------------- tuning (Tables S2 and S3)
def _draw(rng, grid, n):
    """Random search without repeats, as RandomizedSearchCV over lists; the whole grid when it is smaller."""
    names, size = list(grid), int(np.prod([len(v) for v in grid.values()]))
    pick = np.arange(size) if size <= n else rng.choice(size, n, replace=False)
    out = []
    for k in pick:
        d = {}
        for name in names:
            k, j = divmod(int(k), len(grid[name]))
            d[name] = grid[name][j]
        out.append(d)
    return out


GMM_GRID = {"covariance_type": ["full", "diag", "spherical", "tied"], "reg_covar": list(np.logspace(-8, -4, 20)),
            "init_params": ["kmeans", "k-means++"]}
PCA_GRID = [0.7, 0.8, 0.9, 0.95]
MIN_SAMPLES = list(range(5, 21))


def dbscan_score(e, eps, ms, metric="euclidean"):
    """The code's silhouette for DBSCAN: -1 unless 2 to 4 clusters of 10 or more and at most 20% noise."""
    labels = DBSCAN(eps=eps, min_samples=ms, metric=metric).fit_predict(e)
    ok = labels != -1
    k, n = np.unique(labels[ok], return_counts=True)
    if not 2 <= len(k) <= 4 or n.min() < 10 or ok.mean() < 0.8:
        return -1.0
    return silhouette_score(e[ok], labels[ok], metric=metric)


def search_plan(rng, n_draws=100):
    """The candidates of every pipeline, drawn once and scored on all subsamples."""
    um = {"space": [(c, k) for c in range(3, 22, 3) for k in range(5, 21, 5)]}
    ud = {"space": [(c, k) for c in range(2, 21, 2) for k in range(2, 21, 2)], "ms": MIN_SAMPLES,
          "eps": list(np.arange(0.4, 1.2, 0.01))}
    plan = {}
    for k in (2, 3):
        plan["K-Means", "vanilla", k] = [{}]
        plan["K-Means", "PCA", k] = [{"pca": v} for v in PCA_GRID]
        plan["K-Means", "UMAP", k] = _draw(rng, um, n_draws)
        plan["GMM", "vanilla", k] = _draw(rng, GMM_GRID, n_draws)
        plan["GMM", "PCA", k] = _draw(rng, {"pca": PCA_GRID, **GMM_GRID}, n_draws)
        plan["GMM", "UMAP", k] = _draw(rng, {**um, **GMM_GRID}, n_draws)
    plan["DBSCAN", "vanilla", 0] = _draw(rng, {"eps": list(np.arange(10, 16, 0.1)), "ms": MIN_SAMPLES}, n_draws)
    pe = {"eps": list(np.arange(11, 20, 0.1)), "ms": MIN_SAMPLES}
    plan["DBSCAN", "PCA", 0] = _draw(rng, {"pca": PCA_GRID, **pe}, n_draws)
    plan["DBSCAN", "PCA (code's grid)", 0] = _draw(rng, {"pca": [0.8, 0.85, 0.9, 0.95], **pe}, n_draws)
    plan["DBSCAN", "UMAP", 0] = _draw(rng, ud, n_draws)
    plan["DBSCAN", "vanilla (cosine)", 0] = _draw(rng, {"eps": list(np.arange(0.2, 0.6, 0.01)), "ms": MIN_SAMPLES}, n_draws)
    # the cosine search reuses the embeddings of the Euclidean one, to save time
    eps = rng.choice(np.arange(0.001, 0.005, 0.0005), n_draws)
    plan["DBSCAN", "UMAP (cosine)", 0] = [{**c, "eps": float(v)} for c, v in zip(plan["DBSCAN", "UMAP", 0], eps)]
    return plan


def _tune_job(job):
    """Scores of all candidates with patient i left out: {pipeline: [score, ...]}, and the GMM's BIC."""
    from sklearn.decomposition import PCA
    x, i, plan, seed, only = job
    train = np.delete(x, i, 0)
    prep = Pipeline([("i", SimpleImputer(strategy="mean")), ("s", StandardScaler())]).fit(train)
    p, q = prep.transform(train), prep.transform(x[i:i + 1])
    cache = {}

    def space(c, algorithm):
        """Reduced training data and the left-out patient (projected only where the score needs it)."""
        if "space" in c:
            s = STATE if algorithm == "DBSCAN" else seed      # the DBSCAN notebook sets 42, the others none
            key = (c["space"], s)
            if key not in cache:
                m = umap_model(c["space"], s).fit(p)
                cache[key] = [m, m.embedding_, None]
            if algorithm == "GMM" and cache[key][2] is None:
                cache[key][2] = cache[key][0].transform(q)
            return cache[key][1:]
        if "pca" in c:
            if c["pca"] not in cache:
                m = PCA(c["pca"], svd_solver="full").fit(p)
                cache[c["pca"]] = [m.transform(p), m.transform(q)]
            return cache[c["pca"]]
        return [p, q]

    scores, bic = {}, {}
    for key, candidates in plan.items():
        algorithm, dr, k = key
        if only and key not in only:
            continue
        out, b = [], []
        for c in candidates:
            e, left = space(c, algorithm)
            if algorithm == "K-Means":
                out.append(silhouette_score(e, KMeans(k, random_state=seed).fit_predict(e)))
            elif algorithm == "GMM":
                try:
                    g = GaussianMixture(k, n_init=3, random_state=seed, **{n: c[n] for n in GMM_GRID}).fit(e)
                    out.append(g.score(left)); b.append(g.bic(e))
                except ValueError:                           # a covariance that is not positive definite
                    out.append(np.nan); b.append(np.nan)
            else:
                out.append(dbscan_score(e, c["eps"], c["ms"], "cosine" if "cosine" in dr else "euclidean"))
        scores[key] = out
        if b:
            bic[key] = b
    return scores, bic


# ---------------------------------------------------------------- permutation importance
def _importance_job(job):
    """One trial of FeatureImportance.calc_feature_importance: silhouette drop and ARI per column group.

    The last row is a control that is not in the authors' code: nothing is permuted, and the standardised matrix is
    shifted by 0.0001. UMAP returns its stored embedding for the very data it was fitted on and projects any other
    data anew, so the drop of the control is what the projection alone costs, whatever the features carry.
    """
    x, seed, groups, perm_seed = job
    rng = np.random.default_rng(perm_seed)
    prep = Pipeline([("i", SimpleImputer(strategy="mean")), ("s", StandardScaler())]).fit(x)
    p = prep.transform(x)
    m = umap_model(KM_SPACE, seed).fit(p)
    km = KMeans(3, random_state=int(seed)).fit(m.embedding_)
    base, raw = silhouette_score(m.embedding_, km.labels_), km.labels_
    # the permuted copies of all groups are projected in one call per group
    out = []
    for cols in [*groups, None]:
        if cols is None:
            e = m.transform(p + 1e-4)
        else:
            xp = x.copy()
            for c in cols:
                xp[:, c] = rng.permutation(xp[:, c])
            e = m.transform(prep.transform(xp))
        lab = km.predict(e.astype(km.cluster_centers_.dtype))
        sil = silhouette_score(e, lab) if len(np.unique(lab)) > 1 else np.nan
        out.append((0.0 if np.isnan(sil) else base - sil, adjusted_rand_score(raw, lab)))
    return out


# ---------------------------------------------------------------- naming (M5)
def match_table(algorithm, labels, means):
    """Reading (a): name the clusters by the smallest squared distance to the published cluster means."""
    target, sd = (np.array(v) for v in NAMING[algorithm])
    found = np.unique(labels[labels != -1])
    new = np.array([means.loc[labels == k, NAMING_COLUMNS].mean().values for k in found])
    cost = (((new[:, None] - target[None]) / sd.mean(0)) ** 2).sum(2)
    return _rename(labels, found, *linear_sum_assignment(cost), len(target))


def match_labels(labels, published):
    """Reading (b): name the clusters by the largest overlap with the published assignments."""
    found, target = np.unique(labels[labels != -1]), np.unique(published[published != -1])
    overlap = np.array([[np.sum((labels == a) & (published == b)) for b in target] for a in found])
    return _rename(labels, found, *linear_sum_assignment(-overlap), len(target))


def _rename(labels, found, row, col, n):
    names = {found[r]: c for r, c in zip(row, col)}
    for k in found:                                          # clusters beyond the published number
        if k not in names:
            names[k] = n + len([v for v in names.values() if v >= n])
    return np.array([names.get(k, -1) for k in labels])


# ---------------------------------------------------------------- tests (M6)
def fdr(p):
    p = np.asarray(p, float)
    out = np.full(len(p), np.nan)
    ok = np.isfinite(p)
    if ok.any():
        out[ok] = multipletests(p[ok], method="fdr_bh")[1]
    return out


def anova(values, groups):
    d = pd.DataFrame({"v": np.asarray(values, float), "g": np.asarray(groups)}).dropna()
    g = [s.v.values for _, s in d.groupby("g")]
    f, p = stats.f_oneway(*g)
    a, b = len(g) - 1, len(d) - len(g)
    return {"F": f, "p": p, "eta2": f * a / (f * a + b), "n": len(d)}


def tukey(values, groups):
    d = pd.DataFrame({"v": np.asarray(values, float), "g": np.asarray(groups).astype(str)}).dropna()
    t = pairwise_tukeyhsd(d.v, d.g)
    pairs = itertools.combinations(t.groupsunique, 2)
    return {f"{a} vs {b}": (diff, p) for (a, b), diff, p in zip(pairs, t.meandiffs, t.pvalues)}


def chi2(categories, groups):
    c = pd.crosstab(np.asarray(groups), np.asarray(categories))
    x, p, dof, _ = stats.chi2_contingency(c, correction=False)
    return {"chi2": x, "p": p, "V": np.sqrt(x / (c.values.sum() * (min(c.shape) - 1)))}


FAMILIES = {"demographic": ["age", "sex"], "motor": ["updrs_total", "updrs_part_iii", "td_score", "pigd_score"],
            "cognitive": ["moca", "ctt"], "disease": ["age_at_onset", "disease_duration", "ledd"]}


def clinical_tests(clinical, labels):
    """Tests of every measure the dataset holds between the clusters (noise left out), with FDR per family."""
    ok = labels != -1
    d, g, rows = clinical[ok], labels[ok], []
    for family, names in FAMILIES.items():
        part = []
        for v in names:
            r = chi2(d[v], g) if v == "sex" else anova(d[v], g)
            row = {"family": family, "measure": v, "stat": r.get("F", r.get("chi2")), "p": r["p"],
                   "effect": r.get("eta2", r.get("V"))}
            for k in np.unique(g):
                row[f"PD-{k}"] = (d[v][g == k] == "M").mean() if v == "sex" else d[v][g == k].mean()
            part.append(row)
        for row, q in zip(part, fdr([r["p"] for r in part])):
            row["p_fdr"] = q
        rows += part
    return pd.DataFrame(rows).set_index("measure")


def eeg_tests(means, labels, controls=None, columns=FEATURES):
    """ANOVA per feature and condition on all-electrode means, FDR within a condition over `columns`."""
    g = pd.Series([f"PD-{k}" for k in labels], index=means.index[:len(labels)])
    d = means.iloc[:len(labels)]
    if controls is not None:
        d = pd.concat([d, controls])
        g = pd.concat([g, pd.Series("HC", index=controls.index)])
    keep = (g != "PD--1").values
    d, g, rows = d[keep], g[keep], []
    for c in CONDITIONS:
        r = [{"feature": f, "condition": c, **anova(d[(f, c)], g)} for f in columns]
        for row, q in zip(r, fdr([v["p"] for v in r])):
            row["p_fdr"] = q
        rows += r
    return pd.DataFrame(rows).set_index(["feature", "condition"])


# ---------------------------------------------------------------- outcomes
R, P, N = "reproduced", "partially_reproduced", "not_reproduced"


def within(values, expected, tolerance):
    return bool(np.all(np.abs(np.asarray(values, float) - np.asarray(expected)) <= np.asarray(tolerance) + 1e-9))


def group_means(means, labels, controls):
    """Mean per cluster and HC of the all-electrode values: rows PD-0.., HC; columns (feature, condition)."""
    m = means.groupby(labels).mean()
    m.index = [f"PD-{k}" for k in m.index]
    m.loc["HC"] = controls.mean()
    return m


def readings(means, labels, controls):
    """The four readings of the EEG tests: three clusters or with HC; family of seven features or four bands."""
    out = {}
    for who, hc in (("clusters", None), ("clusters and HC", controls)):
        out[who, "seven"] = eeg_tests(means, labels, hc)
        out[who, "bands"] = eeg_tests(means, labels, hc, list(BANDS))
    return out


def map_agreement(table, labels, subjects, feature, condition):
    """fig3 and figs7: (a) regions in which the clusters with the highest and lowest overall mean are also
    highest and lowest; (b) the smallest correlation between the electrode maps of two clusters."""
    name = dict(zip(subjects, labels))
    d = table[(table.condition == condition) & table.subject.isin(name)]
    k = d.subject.map(name)
    maps = d.groupby([k.rename("k"), "electrode"])[feature].mean().unstack("k")
    person = d.groupby("subject")[feature].mean()
    whole = person.groupby(person.index.map(name)).mean()
    regional = d.groupby([k.rename("k"), "subject", d.electrode.map(REGION_OF).rename("region")])[feature].mean()
    regional = regional.groupby(["k", "region"]).mean().unstack("k")
    a = int(((regional.idxmax(axis=1) == whole.idxmax()) & (regional.idxmin(axis=1) == whole.idxmin())).sum())
    c = maps.corr().values
    return a, float(c[np.triu_indices(len(c), 1)].min())


def outcomes_kmeans(labels, means, controls, clinical, table=None):
    """Outcome of every claim that rests on named K-Means clusters and the dataset can test."""
    o, m = {}, group_means(means, labels, controls)
    t = clinical_tests(clinical, labels)
    o["clusters-same-age-sex"] = R if (t.p_fdr[["age", "sex"]] >= 0.05).all() else N
    o["clusters-same-disease-characteristics"] = R if (t.p_fdr[FAMILIES["disease"]] >= 0.05).all() else N
    o["clusters-same-motor-severity"] = R if (t.p_fdr[FAMILIES["motor"]] >= 0.05).all() else N
    pd_ = ["PD-0", "PD-1", "PD-2"]
    for claim, v, e in (("clusters-differ-moca", "moca", [24.62, 24.7, 26.36]),
                        ("clusters-differ-ctt2", "ctt", [115.27, 138.36, 92.98])):
        ok = within(t.loc[v, pd_].astype(float), e, 0.1 * np.array(e))
        o[claim] = (R if ok else P) if t.p_fdr[v] < 0.05 else N
    rd = readings(means, labels, controls)
    q = {k: v.p_fdr for k, v in rd.items()}
    bands = [(b, c) for b in BANDS for c in CONDITIONS]

    def level(cells, keys):
        worst = [max(q[k][x] for x in cells) for k in keys]
        return R if min(worst) < 0.001 else P if min(worst) < 0.05 else N
    seven = [k for k in q if k[1] == "seven"]
    o["relative-power-differs"] = level(bands, list(q))
    o["complexity-differs"] = level([(f, c) for f in ("LZC", "PermEn") for c in CONDITIONS], seven)
    v = level([("exponent", c) for c in CONDITIONS], seven)
    e = np.array([.84, 1.64, 1.28, .37, 1.05, .57])
    ok = within([m.loc[k, ("exponent", c)] for c in CONDITIONS for k in pd_], e, 0.1 * e)
    o["exponent-differs"] = N if v == N else R if v == R and ok else P

    def best(rule):
        r = [rule(p) for p in ("abs_", "")]
        return R if R in r else P if P in r else N
    top = lambda f: m[(f, "sit")].idxmax()
    low = lambda f: m[(f, "sit")].idxmin()

    def slowing(p):
        n = (top(p + "theta") == "PD-1") + (low(p + "alpha") == "PD-1") + (low(p + "beta") == "PD-1")
        return R if n == 3 else P if n == 2 else N
    val = lambda f, k: m.loc[k, (f, "sit")]

    def alpha(p):
        n = int(top(p + "alpha") == "PD-2") + int(val(p + "theta", "PD-2") < min(val(p + "theta", "PD-1"), val(p + "theta", "HC")))
        return [N, P, R][n]

    def fast(p):
        hi = top(p + "beta") == "PD-0" and top(p + "gamma") == "PD-0"
        lo = (val(p + "theta", "PD-0") < min(val(p + "theta", "PD-1"), val(p + "theta", "HC"))
              and val(p + "alpha", "PD-0") < min(val(p + "alpha", "PD-2"), val(p + "alpha", "HC")))
        return R if hi and lo else P if hi else N
    o["fig2a-pd1-slowing"], o["fig2a-pd2-alpha"], o["fig2a-pd0-beta-gamma"] = best(slowing), best(alpha), best(fast)
    b = m[("beta", "walk")]
    n = sum([b["PD-0"] > b["HC"], b["PD-2"] > b["HC"], b["PD-1"] < b["HC"]])
    o["fig2b-walking-relative-beta"] = [N, N, P, R][n]
    a = eeg_tests(means, labels, columns=["abs_" + x for x in BANDS]).p_fdr.xs("walk", level="condition")
    o["fig2b-walking-absolute-same"] = R if (a >= 0.05).all() else N
    holds, hc_ok = [], []
    for c, hc in (("sit", 1.20), ("walk", 0.73)):
        g = np.concatenate([[f"PD-{k}" for k in labels], ["HC"] * len(controls)])
        tk = tukey(np.concatenate([means[("exponent", c)], controls[("exponent", c)]]), g)
        e = m[("exponent", c)]
        below = [e[k] < e["HC"] and tk[f"HC vs {k}"][1] < 0.05 for k in ("PD-1", "PD-2")]
        holds.append(e["PD-0"] < e["HC"] and not any(below))
        hc_ok.append(abs(e["HC"] - hc) <= 0.1 * hc)
    o["exponent-pd0-below-hc"] = R if all(holds) and all(hc_ok) else P if any(holds) else N
    order = [m.loc["PD-1", (f, c)] < m.loc["PD-2", (f, c)] < m.loc["PD-0", (f, c)] for f in ("LZC", "PermEn") for c in CONDITIONS]
    e = np.array([.44, .36, .41, .97, .91, .92, .49, .40, .48, 1.01, .98, 1.00])
    ok = within([m.loc[k, (f, c)] for c in CONDITIONS for f in ("LZC", "PermEn") for k in pd_], e, 0.1 * e)
    o["complexity-order"] = R if all(order) and ok else P if sum(order) >= 3 else N
    less = [sum(rd[k].eta2[(f, "walk")] < rd[k].eta2[(f, "sit")] for f in ("LZC", "PermEn")) for k in seven]
    o["complexity-effect-smaller-walking"] = [N, P, R][max(less)]
    if table is not None:
        for claim, fs in (("fig3-power-shifts-global", list(BANDS)), ("figs7-aperiodic-complexity-global", ["exponent", "LZC", "PermEn"])):
            r = [map_agreement(table, labels, means.index, f, c) for f in fs for c in CONDITIONS]
            n = sum(a >= 7 and b > 0 for a, b in r)
            o[claim] = R if n == len(r) else P if n > len(r) / 2 else N
    return o


def outcome_gmm_neuro(m):
    n = sum(m[("exponent", c)].loc[["PD-0", "PD-1", "PD-2"]].idxmin() == "PD-0" and m[("exponent", c)].loc[["PD-0", "PD-1", "PD-2"]].idxmax() == "PD-1"
            and m[("LZC", c)].loc[["PD-0", "PD-1", "PD-2"]].idxmax() == "PD-0" and m[("LZC", c)].loc[["PD-0", "PD-1", "PD-2"]].idxmin() == "PD-1"
            for c in CONDITIONS)
    return [N, P, R][n]


def by_size(labels):
    """DBSCAN clusters named by size: 0 is the largest (criterion of dbscan-neurophysiology)."""
    k, n = np.unique(labels[labels != -1], return_counts=True)
    names = {a: i for i, a in enumerate(k[np.argsort(-n, kind="stable")])}
    return np.array([names.get(a, -1) for a in labels])


def outcome_dbscan_neuro(means, labels):
    if len(np.unique(labels[labels != -1])) != 2:
        return N, 0
    a, b = means[labels == 0].mean(), means[labels == 1].mean()
    n = sum(int(v) for c in CONDITIONS for v in (b[("exponent", c)] > a[("exponent", c)], b[("LZC", c)] < a[("LZC", c)],
                                                 b[("PermEn", c)] < a[("PermEn", c)]))
    return (R if n == 6 else P if n >= 4 else N), int(n)
