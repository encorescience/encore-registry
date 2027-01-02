"""Behavioral data: the online task of Experiment 1, the scanner task and the MEG participants' task.

Sources are the three behavioral archives of the paper's code repository at the pinned commit (outside
inputs) and the events files of ds006010. Filters and measures are those of the repository's R notebooks
(online_intruder/behavior_analysis.Rmd, fMRI/00_behavior/fMRI_behavior.Rmd, MEG/00_behavior/MEG_behavior.Rmd).
"""
import io
import json
import zipfile

import numpy as np
import pandas as pd
from scipy import stats

from geomfmri import CODE, ONLINE, fetch
from geomstats import ORDERED, load_matrix, seed as zseed

UNNAMED = ["kite", "rightKite", "rustedHinge", "hinge", "random"]
I, J = np.triu_indices(11, 1)
PAIRS = [(ORDERED[i], ORDERED[j]) for i, j in zip(I, J)]


def scale(x, axis=None):
    """R's scale(): mean 0, sample standard deviation 1."""
    x = np.asarray(x, float)
    return (x - x.mean(axis=axis, keepdims=True)) / x.std(axis=axis, ddof=1, keepdims=True)


def matrix(path):
    """Upper triangle (55 pairs) of a stored model matrix, in the order of PAIRS."""
    m = load_matrix(CODE, path, fetch).loc[ORDERED, ORDERED].values.astype(float)
    return ((m + m.T) / 2)[I, J]


def online():
    """Trials of Experiment 1 after the code's filters (age over 18, a mathematics rating given)."""
    z = zipfile.ZipFile(io.BytesIO(fetch(CODE + "online_intruder/behavior_data.zip")))
    names = [n for n in z.namelist() if not n.endswith("/")]
    raw = pd.concat([pd.read_csv(io.BytesIO(z.read(n)), low_memory=False) for n in names], ignore_index=True)
    dem = {}
    for i, r in raw[raw.trial_type == "survey-dropdown"][["ID", "responses"]].values:
        q = json.loads(r)
        num = lambda k: pd.to_numeric(q.get(k), errors="coerce")
        dem.setdefault(i, (num("Q2"), num("Q4"), q.get("Q1")))
    d = raw[raw.trial_type == "oddball-grid"].copy()
    d["ok"] = d.success.astype(str).str.lower() == "true"
    d["age"] = [dem.get(i, (np.nan,) * 3)[0] for i in d.ID]
    d["math"] = [dem.get(i, (np.nan,) * 3)[1] for i in d.ID]
    d["rt"] = d.rt.astype(float)
    info = dict(files=len(names), ids_with_trials=d.ID.nunique())
    d = d[(d.age > 18) & d.math.notna()]
    a = d.shape1.map(ORDERED.index).values
    b = d.shape2.map(ORDERED.index).values
    lut = {(i, j): k for k, (i, j) in enumerate(zip(I, J))}
    d["pair"] = [lut[min(x, y), max(x, y)] for x, y in zip(a, b)]
    info.update(participants=d.ID.nunique(), trials=len(d), trials_per_participant=sorted(d.groupby("ID").size().unique()),
                median_age=float(d.groupby("ID").age.first().median()))
    return d, info


def dissimilarity(d, how="methods"):
    """Participant x pair. 'methods': 0 for an error and 1/RT for a success, averaged over the two orders
    (Methods, Estimation of empirical representational dissimilarity); 'code': mean success / mean RT."""
    if how == "methods":
        return d.assign(v=np.where(d.ok, 1 / d.rt, 0)).pivot_table(index="ID", columns="pair", values="v")
    g = d.groupby(["ID", "pair"])
    return (g.ok.mean() / g.rt.mean()).unstack()


def weights(H, *models):
    """Regression without intercept of each participant's z-scored dissimilarities on z-scored models."""
    Y = scale(H.values, 1)
    X = np.stack([scale(m) for m in models], 1)
    return np.linalg.lstsq(X, Y.T, rcond=None)[0]


def t1(x, alternative="two-sided"):
    r = stats.ttest_1samp(x, 0, alternative=alternative)
    return float(r.statistic), float(r.pvalue)


def smacof(D, n_iter=5000, eps=1e-10):
    """Two-dimensional ordinal scaling as R's smacof::mds(type = 'ordinal'): start from classical scaling,
    monotone regression with the primary approach to ties, majorization steps of Guttman."""
    from sklearn.isotonic import isotonic_regression
    n = len(D)
    i, j = np.triu_indices(n, 1)
    d = D[i, j]
    norm = lambda x: x * np.sqrt(len(x) / (x ** 2).sum())
    dh = norm(d)
    A = np.zeros((n, n))
    A[i, j] = A[j, i] = dh
    C = np.eye(n) - 1 / n
    w, v = np.linalg.eigh(-0.5 * C @ A ** 2 @ C)
    X = v[:, ::-1][:, :2] * np.sqrt(w[::-1][:2])
    dist = lambda X: np.linalg.norm(X[i] - X[j], axis=1)
    e = dist(X)
    X, e = X * (dh @ e) / (e @ e), e * (dh @ e) / (e @ e)
    old = np.inf
    for it in range(n_iter):
        o = np.lexsort((e, d))
        dh = np.empty(len(d))
        dh[o] = isotonic_regression(e[o])
        dh = norm(dh)
        B = np.zeros((n, n))
        B[i, j] = B[j, i] = -dh / np.maximum(e, 1e-12)
        np.fill_diagonal(B, -B.sum(1))
        X = B @ X / n
        e = dist(X)
        s = ((dh - e) ** 2).sum() / len(d)
        if old - s < eps:
            break
        old = s
    return X, float(np.sqrt(s)), it + 1


def ols(y, X):
    """Coefficients, standard errors, t and two-tailed p of a regression without intercept."""
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    df = len(y) - X.shape[1]
    r = y - X @ b
    se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * (r @ r) / df)
    return b, se, b / se, 2 * stats.t.sf(abs(b / se), df)


def scanner():
    """Trials of the scanner task from the code repository, those without a response dropped (code)."""
    p = CODE + "fMRI/00_behavior/data/aggregated_{}_intruder.csv"
    d = pd.concat([pd.read_csv(io.BytesIO(fetch(p.format(g)))) for g in ("adults", "kids")], ignore_index=True)
    d["run"] = d.run.astype(int)
    hard = d.groupby(["subject_id", "run"]).shape_name.transform(lambda x: (x == "color_6").any())
    d["cond"] = np.where(d.subject_id < 300, np.where(hard, "adults hard", "adults easy"), np.where(hard, "children hard", "children easy"))
    d["onset"] = d.onset.astype(float)
    d["no_response"] = d.pressed.isna()
    d["ok"] = d.correct.astype(str).str.lower() == "true"
    return d


def cell_means(d, col):
    """Participant x shape means, color trials left out."""
    d = d[~d.shape_name.str.contains("color") & ~d.no_response]
    return d.groupby(["subject_id", "shape_name"])[col].mean().unstack()


def rm_anova(M):
    """One-way repeated-measures ANOVA without sphericity correction. Returns F, df1, df2, p."""
    M = np.asarray(M, float)
    n, k = M.shape
    g = M.mean()
    ss = n * ((M.mean(0) - g) ** 2).sum()
    er = ((M - M.mean(0) - M.mean(1, keepdims=True) + g) ** 2).sum()
    F = (ss / (k - 1)) / (er / ((n - 1) * (k - 1)))
    return float(F), k - 1, (n - 1) * (k - 1), float(stats.f.sf(F, k - 1, (n - 1) * (k - 1)))


def meg_task():
    """Participant x shape error rates of the MEG participants' intruder task (results block 6 of each file)."""
    z = zipfile.ZipFile(io.BytesIO(fetch(CODE + "MEG/00_behavior/MEG_behavior_data.zip")))
    rows = []
    for n in z.namelist():
        if n.endswith(".json"):
            j = json.loads(z.read(n))
            for t in j[5]["results"]:
                rows.append((n.split("_")[-1][:-5], t["shape"], not t["success"]))
    d = pd.DataFrame(rows, columns=["id", "shape", "error"])
    ref = pd.read_csv(io.BytesIO(fetch(CODE + "MEG/00_behavior/online_human_2.csv"))).set_index("shape").error
    return d, ref
