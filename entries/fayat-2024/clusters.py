"""Clusters and per-cluster measures for Fayat et al. (DISSeCT) on EBRAINS:8ATR-V87.

S6: S6 Table of the paper (percentages of segments and of recording time per cluster, and the
category of each cluster), transcribed. It gives the category names; no result is taken from it.

Parameters: outlier threshold 35 (Methods, "Outlier removal") and the code's rule for shakes (notebook
03_clustering); 30 components, z-scored features, outliers left out (Methods, "Gaussian mixture
model clustering"); 48 clusters, full covariance, one start (notebook 03_clustering); pitch and roll
from the Methods, "Ad hoc metrics"; sniffing score from the Methods, "Sniffing score", with eta in
deg/s as printed or in rad/s (a variant); kernel densities with Scott's bandwidth, a standard choice.
"""
import numpy as np
import pandas as pd
from scipy.stats import gaussian_kde, pearsonr
from sklearn.decomposition import PCA
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import RobustScaler, StandardScaler

S6 = {
    "locomotion": "46 3.5 6.1, 37 3.3 9.8, 13 3.1 2.0, 5 2.9 1.6",
    "idle": "6 1.6 4.5, 38 1.4 9.3, 20 2.4 3.6",
    "grooming": "17 1.2 2.7, 0 1.0 1.7, 43 2.7 4.9, 26 1.3 1.0, 19 1.0 0.2, 30 1.4 1.6, 45 1.2 2.2, "
                "32 1.2 0.3, 33 1.5 0.3, 3 1.1 0.9, 8 2.4 1.1, 29 0.7 0.1, 25 1.5 6.2, 21 1.2 0.3",
    "rearing": "9 2.9 6.3, 14 3.4 2.8, 41 2.3 0.7, 22 2.3 0.8, 28 2.9 1.0, 18 3.3 1.1, 2 2.3 1.0, "
               "10 2.5 1.0, 12 3.1 2.9, 24 2.7 4.7, 47 1.5 0.9, 15 1.6 0.3",
    "orienting": "4 3.2 1.7, 1 2.8 0.9, 40 2.4 2.7, 7 2.2 2.3, 16 2.7 2.1, 23 3.0 0.9, 42 2.4 0.7, "
                 "27 2.6 0.6, 44 2.2 0.7, 11 2.5 1.6, 34 1.8 0.4, 39 1.5 0.4",
}
TABLE = pd.DataFrame([(int(a), c, float(b), float(e)) for c, rows in S6.items()
                      for a, b, e in (r.split() for r in rows.split(", "))],
                     columns=["cluster", "category", "seg_pct", "dur_pct"]).set_index("cluster")
CATEGORY = TABLE.category
SPARSE = [31, 35, 36]                      # Fig 1C
ORDER = ["orienting", "rearing", "grooming", "locomotion", "idle"]


def outliers(F, threshold=35):
    """Outlier segments and putative wet dog shakes.

    Methods, "Outlier removal" (any robustly scaled feature above 35; the neighbours of shakes too);
    the rule that marks a shake is that of the paper's notebook 03_clustering.
    """
    big = (np.abs(RobustScaler().fit_transform(F.values)) > threshold).any(1)
    shake = big & (F.gyr_norm_mean > 600).values & (F.gyr_energy > 20000).values & (F.duration < 1).values
    near = np.append(False, shake[:-1]) | np.append(shake[1:], False)
    return big | near, big, shake


def components(F, out, d=30):
    "Scores on the first d principal components of the z-scored features, fitted without outliers."
    Z = StandardScaler().fit(F.values[~out]).transform(F.values)
    pca = PCA(d, svd_solver="covariance_eigh").fit(Z[~out])
    return pca.transform(Z), pca


def refit(F, seed, k=48):
    "The final mixture model of notebook 03_clustering on new features; -1 for outliers."
    out, _, _ = outliers(F)
    X, _ = components(F, out)
    g = GaussianMixture(k, covariance_type="full", random_state=seed).fit(X[~out])
    lab = np.full(len(F), -1)
    lab[~out] = g.predict(X[~out])
    return lab, g


def name_by_overlap(x, lab, ref_x, ref_lab):
    """Name each cluster by the deposited cluster with which it shares the most segment time.

    x and ref_x are segment tables (block, start, end). Returns the names and the shared share.
    """
    names, share = {}, {}
    both = []
    for b in ref_x.block.unique():
        i, j = np.flatnonzero(x.block.values == b), np.flatnonzero(ref_x.block.values == b)
        n = int(max(x.end.values[i].max(), ref_x.end.values[j].max()))
        a, r = np.full(n, -9), np.full(n, -9)
        for t, l, dst in ((x.iloc[i], lab[i], a), (ref_x.iloc[j], ref_lab[j], r)):
            v = np.repeat(l, (t.end - t.start).values)
            dst[:len(v)] = v
        both.append(pd.crosstab(a, r))
    C = pd.concat(both).groupby(level=0).sum()
    for k in C.index:
        if k < 0:
            continue
        row = C.loc[k].drop([-9, -1], errors="ignore")
        names[k], share[k] = int(row.idxmax()), row.max() / C.loc[k].sum()
    out = np.array([names.get(k, -1) for k in lab])
    return out, names, share


def pitch_roll(F):
    "Average head pitch and roll per segment, degrees (Methods, \"Ad hoc metrics\")."
    x, y, z = F.attitude_mux.values, F.attitude_muy.values, F.attitude_muz.values
    return -np.degrees(np.arctan2(-x, np.hypot(y, z))), -np.degrees(np.arctan2(y, z))


def sniffing_score(W, F, roll, radians=False):
    """Methods, "Sniffing score", for W with columns in the order of dissect_imu.SNIFF."""
    eta = F.azimuth3d_speed.values
    alpha = 1 / (1 + (np.radians(eta) if radians else eta)) / (1 + np.abs(np.radians(roll)))
    return alpha * (W[:, 0] + W[:, 1]) / (W[:, 2:].sum(1) + 100)


def modes(x, lo=None, hi=None, bw="scott", floor=0.05):
    "Modes of a Gaussian kernel density: position and height relative to the highest (above `floor`)."
    x = x[np.isfinite(x)]
    g = np.linspace(x.min() if lo is None else lo, x.max() if hi is None else hi, 1000)
    d = gaussian_kde(x, bw)(g)
    i = np.flatnonzero((d[1:-1] > d[:-2]) & (d[1:-1] >= d[2:])) + 1
    return [(round(float(g[k]), 1), round(float(d[k] / d.max()), 2)) for k in i if d[k] > floor * d.max()]


def corr(x, y):
    k = np.isfinite(x) & np.isfinite(y)
    r = pearsonr(np.asarray(x)[k], np.asarray(y)[k])
    return float(r[0]), float(r[1]), int(k.sum())


def estim_ncp(X, method, qmax=100):
    """estim_ncp of FactoMineR 2.4 (R), written from its source: z-scored columns, 0 to qmax components.

    Returns the number it gives back (the component before the first rise of the criterion, or the
    minimum when it never rises) and the criterion.
    """
    n, p = X.shape
    Z = (X - X.mean(0)) / X.std(0, ddof=1)
    U, s, Vt = np.linalg.svd(Z, full_matrices=False)
    tot = (s ** 2).sum()
    crit = [tot / (p * (n - 1))]
    rec, a, b = np.zeros_like(Z), np.zeros(n), np.zeros(p)
    for q in range(1, qmax + 1):
        if method == "gcv":
            crit.append((n * p / ((n - 1) * p - q * (n + p - q - 1))) ** 2 * (tot - (s[:q] ** 2).sum()) / (n * p))
        else:
            rec += np.outer(U[:, q - 1] * s[q - 1], Vt[q - 1])
            a, b = a + U[:, q - 1] ** 2, b + Vt[q - 1] ** 2
            k = 1 - b > 1e-10
            crit.append(np.mean(((rec - Z)[:, k] / (1 - 1 / n - a)[:, None] / (1 - b[k])) ** 2))
    crit = np.array(crit)
    up = np.flatnonzero(np.diff(crit) > 0)
    return int(up[0]) if len(up) else int(crit.argmin()), crit


def segment_table(part, labels):
    "One row per segment: features, extras, cluster, category, pitch, roll and rat."
    T = pd.concat([part["extra"], part["features"]], axis=1)
    T["cluster"] = labels
    T["category"] = T.cluster.map(CATEGORY)
    T["pitch"], T["roll"] = pitch_roll(part["features"])
    T["rotation_speed"] = T.rotation / T.duration
    T["rat"] = T.block.str.extract(r"(RF\d+)")[0]
    return T


def segment_of_frame(T, pose):
    "Row of T that holds the IMU sample of each video frame."
    out, blocks = np.full(len(pose), -1), pose.block.values
    for b in pd.unique(T.block):
        i, j = np.flatnonzero(blocks == b), np.flatnonzero(T.block.values == b)
        out[i] = j[np.searchsorted(T.end.values[j], pose["sample"].values[i], side="right")]
    return out


def cluster_medians(T):
    "Median over the segments of each cluster, with the mean duration and rotation angles."
    G = T[T.cluster >= 0].groupby("cluster")
    M = G.median(numeric_only=True)
    M["mean_duration"], M["n"] = G.duration.mean(), G.size()
    M["category"] = M.index.map(CATEGORY)
    M["category"] = M.category.fillna("sparse")
    return M


def reach(weights, share=0.95):
    "Number of the largest parts needed to hold `share` of the total."
    w = np.sort(np.asarray(weights, float))[::-1]
    return int(np.searchsorted(np.cumsum(w) / w.sum(), share - 1e-12) + 1)
