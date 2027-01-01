"""From node metrics to the tested numbers: group values, correlations, classification, contributions.

Works on the dictionaries seeg_flow.analyse_patient returns. Definitions are those of the claims file
(M5 to M7 and the readings O1 to O4, which cite the paper and its code). A reading is a short string:
"" is the main one, and the letters it holds switch a detail to its reading (b): "1" PySpi's old
orientation of DTF, DCOH, PDCOH and SGC; "2" weights passed as lengths, and "e" the same for eccentricity
alone; "3" passage time to the contact;
"4" a random 30 contacts for the patient with 30 or more SOZ contacts.
"""
import numpy as np
import pandas as pd
from scipy.stats import pearsonr

import forest
import pairwise as pw
import seeg_flow as sf

M13 = pw.MEASURES                                   # the paper's measures; sf.MEASURES adds variants
NODE = ["in", "out", "fpt", "cc", "ecc", "btw"]     # the paper's six node metrics
FREQ = ["GD", "PSI", "DTF", "DCOH", "PDCOH", "SGC"]
SPEC = np.array([m in pw.SPECTRAL_T for m in sf.MEASURES])
_ix = {m: i for i, m in enumerate(sf.METRICS)}


def column(metric, reading=""):
    """Index into sf.METRICS for each measure, for a node metric under a reading."""
    b1, b2, b3 = ("1" in reading), ("2" in reading), ("3" in reading)
    n = len(sf.MEASURES)
    if metric in ("in", "out"):
        other = {"in": "out", "out": "in"}[metric]
        return np.where(SPEC & b1, _ix[other], _ix[metric])
    name = {"fpt": "fpt_to" if b3 else "fpt_from", "cc": "cc", "ecc": "ecc_raw" if b2 or "e" in reading else "ecc",
            "btw": "btw_raw" if b2 else "btw"}[metric]
    if b1 and metric in ("fpt", "ecc"):             # the same value as untransposed for other measures
        name += "_t"
    return np.full(n, _ix[name])


def pick(A, metric, reading=""):
    """A (..., measures, metrics) -> (..., measures) for one node metric."""
    c = column(metric, reading)[:A.shape[-2]]
    return np.take_along_axis(A, c.reshape((1,) * (A.ndim - 2) + (-1, 1)), -1)[..., 0]


def which_set(o, reading="", k=0):
    """The set of contact draws: k is the seed step; draws without a random part keep the main set."""
    if "4" in reading and "cap" in o["G"]:
        return "cap"
    s = f"s{k}" if k else "main"
    return s if s in o["G"] else "main"


def rows_of(o, period):
    return [i for i, (p, _) in enumerate(o["recs"]) if p == period]


def group_values(out, period, metric, reading="", k=0, epoch=None):
    """(patients, 2 [SOZ, non-SOZ], measures): the patient values of M6. nan where a group is missing."""
    e = slice(None) if epoch is None else slice(epoch, epoch + 1)
    V = []
    with np.errstate(all="ignore"):
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            for o in out.values():
                g = o["G"][which_set(o, reading, k)][rows_of(o, period)][:, e]
                V.append(np.nanmean(pick(g, metric, reading), (0, 1, 2)))
    return np.array(V, float)


def tests(V, paired=False):
    """BF and SOZ minus non-SOZ difference of means per measure."""
    f = sf.bf_ttest if paired else sf.bf_ttest2
    r = [f(V[:, 0, m], V[:, 1, m]) for m in range(V.shape[2])]
    n = [int(np.isfinite(V[:, :, m]).all(1).sum()) for m in range(V.shape[2])]
    return pd.DataFrame(r, columns=["BF", "diff"], index=sf.MEASURES[:V.shape[2]]).assign(n=n)


def higher(t, names=M13):
    """Measures with BF > 10 and SOZ higher, and with BF > 10 and SOZ lower."""
    t = t.loc[list(names)]
    return [m for m in t.index if t.BF[m] > 10 and t["diff"][m] > 0], \
           [m for m in t.index if t.BF[m] > 10 and t["diff"][m] < 0]


def cross_patient(out, reading="", k=0):
    """Pearson r and p over patients of SOZ minus non-SOZ, interictal in against ictal out strength."""
    a, b = group_values(out, "interictal", "in", reading, k), group_values(out, "ictal", "out", reading, k)
    x, y = a[:, 0] - a[:, 1], b[:, 0] - b[:, 1]
    r = []
    for m in range(len(M13)):
        ok = np.isfinite(x[:, m] + y[:, m])
        r.append(tuple(pearsonr(x[ok, m], y[ok, m])) + (int(ok.sum()),))
    return pd.DataFrame(r, columns=["r", "p", "n"], index=M13), x, y


def soz_strengths(o, reading="", k=0):
    """Per SOZ contact and measure: interictal in and ictal out strength, absolute, averaged over
    draws, epochs and recordings."""
    s = which_set(o, reading, k)
    F, pos, soz = o["F"][s][..., :len(M13), :], o["pos"][s], o["soz"][s]
    ids = np.unique(pos[soz])
    res = []
    for period, metric in (("interictal", "in"), ("ictal", "out")):
        v = pick(F[rows_of(o, period)], metric, reading)             # rec, epoch, draw, contact, measure
        v = np.nanmean(v, (0, 1))
        res.append(np.array([np.nanmean(v[pos == c], 0) for c in ids]))
    return res


def within_patient(out, reading="", k=0, least=2):
    """(patients, measures) Pearson r over SOZ contacts of interictal in with ictal out strength."""
    R = np.full((len(out), len(M13)), np.nan)
    for i, o in enumerate(out.values()):
        x, y = soz_strengths(o, reading, k)
        if len(x) >= least:
            with np.errstate(all="ignore"):
                a, b = x - x.mean(0), y - y.mean(0)
                R[i] = (a * b).sum(0) / np.sqrt((a * a).sum(0) * (b * b).sum(0))
    return R


# ------------------------------------------------------------------------------------ classification
def features(o, rows, epochs=(0, 1, 2), reading="", k=0, draws=None):
    """Xs (draws, observations, 78), ys, and the contact each observation comes from."""
    s = which_set(o, reading, k)
    F = o["F"][s][rows][:, list(epochs), :draws][..., :len(M13), :]
    X = np.stack([pick(F, m, reading) for m in NODE], -1)            # rec, epoch, draw, contact, measure, metric
    nr, ne, nd, nc = X.shape[:4]
    X = X.transpose(2, 0, 1, 3, 4, 5).reshape(nd, nr * ne * nc, -1)
    y = np.tile(o["soz"][s][:nd], (1, nr * ne)).astype(float)
    u = np.tile(np.arange(nc), (nd, nr * ne))
    return X.astype(float), y, u


FEATURES = [(m, n) for m in M13 for n in NODE]


def classify(out, period, rng, reading="", k=0, epochs=(0, 1, 2), run=None, by_contact=False, null_by_contact=False,
             importance=False, folds=10, repeats=1, shuffles=1, draws=None):
    """One row per patient: AUC and chance AUC from classes (c) and scores (d), the AUC of the last fold of
    the first run alone, and the contributions (mean over draws and repeats, and of the last draw).

    run=None pools the recordings of the period; otherwise the n-th recording of each patient that has
    one. Patients without both classes are nan (reading a of O4). by_contact keeps the epochs of a contact
    in one fold; null_by_contact keeps the folds as they are and gives all epochs of a contact the same
    shuffled label, so that the chance AUC includes what a contact's epochs in training and test folds add."""
    T, I = np.full((len(out), 5), np.nan), np.full((len(out), len(FEATURES)), np.nan)
    last = I.copy()
    for i, o in enumerate(out.values()):
        rows = rows_of(o, period)
        if run is not None:
            rows = rows[run:run + 1]
        if not rows:
            continue
        X, y, u = features(o, rows, epochs, reading, k, draws)
        if y.min() == y.max():
            continue
        t, s, im = forest.classify(X, y, rng, repeats, shuffles, folds, u if by_contact else None, importance,
                                   u if null_by_contact else None)
        if np.isfinite(t[..., 0]).any():
            T[i] = np.r_[np.nanmean(t[..., :2], (0, 1)), np.nanmean(s[..., :2], (0, 1)), t[0, 0, 2]]
        I[i], last[i] = np.nanmean(im, 0), im[-1]
    return pd.DataFrame(T, index=list(out), columns=["auc_c", "auc_d", "chance_c", "chance_d", "one_fold"]), I, last


def chance_tests(T):
    """BF against chance: two-sample (a) and paired (b), from classes (c) and from scores (d)."""
    r = {}
    for s in "cd":
        for name, f in (("a", sf.bf_ttest2), ("b", sf.bf_ttest)):
            b, d = f(T["auc_" + s].to_numpy(), T["chance_" + s].to_numpy())
            r[name + s] = (b, d)
    return pd.DataFrame(r, index=["BF", "diff"]).T


def contributions(I, by):
    """Values concatenated per node metric or per measure, outliers dropped."""
    names = NODE if by == "metric" else M13
    at = 1 if by == "metric" else 0
    return {n: sf.drop_outliers(I[:, [f[at] == n for f in FEATURES]]) for n in names}


def pair_table(C):
    """BF of every pair (row against column), signed + when the row's mean is higher."""
    n = list(C)
    B = pd.DataFrame(np.nan, index=n, columns=n)
    for i, a in enumerate(n):
        for b in n[i + 1:]:
            bf, d = sf.bf_ttest2(C[a], C[b])
            B.loc[a, b], B.loc[b, a] = bf * np.sign(d), -bf * np.sign(d)
    return B
