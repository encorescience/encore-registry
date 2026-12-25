"""Measures taken from the fitted STRFs, for Willmore et al. (2010).

Each follows a criterion of claims/willmore-2010.yaml or the passage named beside it. Weights are arrays of
10 lags by channels; for the rectified BWT the channels are the positive, then the negative parts of the
729 coefficients of strf.META, whose last one (the constant) has no orientation and is left out of every
class (P1).
"""
import itertools
import zlib

import diptest
import numpy as np
from scipy import stats
from scipy.cluster.hierarchy import linkage, to_tree
from scipy.spatial.distance import pdist

from strf import META, _corr, excitation_index

WAVE = np.concatenate([np.flatnonzero(META["scale"] > 0)] * 2) + np.repeat([0, 729], 728)
SCALE, ORI, EVEN, IY, IX = (np.tile(META[k][:728], 2) for k in ("scale", "ori", "even", "iy", "ix"))
CRF = np.tile(META["crf"][:728], 2)  # central square at scale level 2, and level 3 wavelets inside it


# --- Prediction (strf-prediction-accuracy) -----------------------------------------------------------

def explainable_fraction(r):
    """Share of the variance of the mean response that repeats under a new set of presentations, from the
    mutual correlation between presentations (Methods, Cross-validation of STRFs).

    'cov': mean product of pairs of different presentations of a frame, less the squared mean (the
    covariance between repeats), over the variance of the mean response.
    'corr': the mean Pearson correlation between repeats, with the k-th presentation of every frame as
    repeat k, scaled up to the number of presentations (Spearman-Brown).
    The paper cites David and Gallant (2005) without the formula; both are standard forms of it."""
    r = r[np.isfinite(r).sum(1) >= 2]
    if len(r) < 100:  # hardly any frame was repeated
        return np.nan, np.nan
    n = np.isfinite(r).sum(1)
    s, q = np.nansum(r, 1), np.nansum(r ** 2, 1)
    m = s / n
    pair = (s ** 2 - q) / (n * (n - 1))
    cov = (pair.mean() - m.mean() ** 2) / m.var()
    k = int(n.min())
    x = np.array([row[np.isfinite(row)][:k] for row in r])
    x = x[:, x.std(0) > 0]
    c = np.corrcoef(x.T)
    rho = c[np.triu_indices(len(c), 1)].mean()
    M = 1 / np.mean(1 / n)
    return float(cov), float(M * rho / (1 + (M - 1) * rho))


def fully_repeated(r):
    """Whether every frame was presented at least 10 times (Methods, Cross-validation of STRFs)."""
    return bool((np.isfinite(r).sum(1) >= 10).all())


def explained(pred, r):
    """Correlation with the mean response, and r2 over the explainable fraction ('cov', 'corr')."""
    k = np.isfinite(r).any(1)
    c = _corr(pred[k], np.nanmean(r[k], 1))
    return c, *(np.sign(c) * c ** 2 / f if f > 0 else np.nan for f in explainable_fraction(r))


# --- Orientation, location and the 25 classes (Methods, Cluster analysis; Figure 3 legend) -------------

def relative(ori, primary):
    """0 (on), 45 (off, both sides) or 90 (cross) degrees from the primary orientation."""
    d = np.abs(ori - primary) % 180
    return np.where(d == 135, 45, d)


def primary(h, excitatory=True):
    """Lag and channel of the strongest excitatory weight, or of the strongest weight of either sign."""
    w = h[:, WAVE]
    k = np.argmax(w if excitatory else np.abs(w))
    return divmod(int(k), w.shape[1])


def peak_lag(h):
    """The lag with the largest SD over wavelets."""
    return int(np.argmax(h[:, WAVE].std(1)))


def vector25(h, excitatory=True, coarse_in_crf=True, four_phases=False):
    """The 25 classes, scaled to length 1. Suppressive classes hold negative sums."""
    w = h[:, WAVE]
    _, c = primary(h, excitatory)
    rel = relative(ORI, ORI[c])
    crf = np.where(SCALE == 1, coarse_in_crf, CRF)
    trans = np.arange(len(w)) <= peak_lag(h) + 1
    if four_phases:
        prim = (SCALE == SCALE[c]) & (ORI == ORI[c]) & (IY == IY[c]) & (IX == IX[c])
    else:
        prim = np.arange(w.shape[1]) == c
    sign = 1 if w[:, c].sum() > 0 else -1
    pw = np.where(sign * w > 0, w, 0) * prim  # the primary wavelet's weights of its own sign, all lags
    rest = w - pw
    v = [pw.sum()]
    for s, o, loc, t in itertools.product((1, -1), (0, 45, 90), (True, False), (True, False)):
        x = rest[trans == t][:, (rel == o) & (crf == loc)]
        v.append(x[s * x > 0].sum())
    v = np.array(v, float)
    return v / np.linalg.norm(v)


def orientation_sums(h, unit=None, without_primary=False):
    """Excitatory and suppressive weight at 0, 45 and 90 degrees from the strongest excitatory wavelet
    (Figure 7 legend); suppression as a positive number. unit: a number to divide by."""
    w = h[:, WAVE].astype(float)
    _, c = primary(h)
    rel = relative(ORI, ORI[c])
    if without_primary:
        w[:, c] = 0
    out = np.array([[np.clip(sg * w[:, rel == o], 0, None).sum() for o in (0, 45, 90)] for sg in (1, -1)])
    return out / (unit or 1)


def class_length(h):
    """Length of the 25-class vector before scaling."""
    w = h[:, WAVE]
    v = vector25(h)
    _, c = primary(h)
    return np.clip(w[:, c], 0, None).sum() / v[0]


def channels_by_group(w):
    """Weights of one sign summed over phases: one value per orientation, scale and position (the paper's
    wavelet channel; Results, Wavelet STRFs, paragraph 2). w: 1456 values, summed over lags."""
    key = SCALE * 10000 + ORI * 10 * 10 + IY * 10 + IX
    _, idx = np.unique(key, return_inverse=True)
    return np.bincount(idx, w)


# --- Clustering -----------------------------------------------------------------------------------------

def _unit(v):
    return v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-12)


def heights(V):
    """Ward linkage heights, largest first."""
    return np.sort(linkage(pdist(V), "ward")[:, 2])[::-1]


def reshuffle(V, how, rng):
    """'columns': each dimension permuted over neurons. 'rows': the 25 values permuted within neurons.
    The vectors are then scaled to length 1 again, the first step of the analysis that is repeated."""
    return _unit(rng.permuted(V, axis=0 if how == "columns" else 1))


def shuffle_test(V, how, rng, n=1000, observed=None):
    """Observed separation, p (share of reshuffles at least as large) and the reshuffled 95th percentile.
    observed: the height of a lower division, compared with the same level of the reshuffled trees."""
    h = heights(V)
    obs = h[0] if observed is None else observed
    level = int((h > obs * (1 + 1e-9)).sum())
    null = np.array([heights(reshuffle(V, how, rng))[level] for _ in range(n)])
    return float(obs), float((null >= obs).mean()), float(np.percentile(null, 95))


def tree(V):
    """Top two clusters and the two parts of each, as arrays of row numbers, with the heights."""
    root = to_tree(linkage(pdist(V), "ward"))
    out = []
    for node in (root.left, root.right):
        parts = [np.array(sorted(x.pre_order())) for x in (node.left, node.right)] if node.count > 1 else []
        out.append(dict(rows=np.array(sorted(node.pre_order())), height=node.dist, parts=parts))
    return root.dist, out


def name_clusters(V, E, sums):
    """Labels A1, A2, B1, B2. The paper's A holds most V1 neurons, which this data set lacks; A is the
    cluster with the higher median E (Figure 6c: B has the stronger suppression; an assumption). A2 is
    the part of A with the lower share of excitation at 0 degrees, B2 the part of B with the larger
    suppression (Figure 4 legend). sums: neurons x (excitatory, suppressive) x (0, 45, 90)."""
    top, (p, q) = tree(V)
    a, b = (p, q) if np.median(E[p["rows"]]) >= np.median(E[q["rows"]]) else (q, p)
    lab = np.empty(len(V), dtype="U2")
    share = sums[:, 0, 0] / sums[:, 0].sum(1)
    supp = sums[:, 1].sum(1)
    pa = sorted(a["parts"], key=lambda r: -share[r].mean())
    pb = sorted(b["parts"], key=lambda r: supp[r].mean())
    for names, parts in ((("A1", "A2"), pa), (("B1", "B2"), pb)):
        for k, r in zip(names, parts):
            lab[r] = k
    return lab, dict(A=a["height"], B=b["height"])


# --- Hartigan's dip test (Figure 6 legend) ------------------------------------------------------------------

def dip_test(x, rng, n=1000):
    """Dip and its p against n samples of a uniform distribution (the standard null of the test)."""
    x = np.asarray(x)[np.isfinite(x)]
    d = diptest.dipstat(x)
    return float(d), float(np.mean([diptest.dipstat(rng.random(len(x))) >= d for _ in range(n)]))



# --- Every measure of the cluster claims, for one set of STRFs -----------------------------------------------

def seed(claim, k=0):
    """The claim's seed (docs/protocol.md), and the four further ones, k = 1 to 4."""
    return zlib.crc32(f"willmore-2010/{claim}".encode()) + 1000 * k


def _sign_sums(w, s):
    return np.clip(s * w, 0, None).sum(0)


def _half(x):
    """The smallest number of channels that holds half of the summed weight."""
    return int(np.searchsorted(np.cumsum(np.sort(x)[::-1]), x.sum() / 2) + 1) if x.sum() > 0 else 0


def analyse(H, scores, k=0, exc=True, coarse=True, four=False, n=1000):
    """H: neuron -> STRF. scores: neuron -> (r, explained fraction 'cov', 'corr') on the validation set, for
    the neurons that have one. k: which of the five seeds. Returns every number the cluster and excitation
    index claims rest on. Neurons without an excitatory weight have no primary wavelet and are left out."""
    use = [c for c in sorted(H) if (H[c][:, WAVE] > 0).any()]
    hs = [H[c] for c in use]
    W = [h[:, WAVE] for h in hs]
    V = np.array([vector25(h, exc, coarse, four) for h in hs])
    E = np.array([excitation_index(h) for h in hs])
    raw = np.array([orientation_sums(h) for h in hs])
    unit = np.array([orientation_sums(h, class_length(h)) for h in hs])
    lab, ht = name_clusters(V, E, unit)
    A = np.array([x[0] == "A" for x in lab])
    sub = {x: lab == x for x in ("A1", "A2", "B1", "B2")}
    o = dict(neurons=use, dropped=sorted(set(H) - set(use)), E=E, label=lab, raw=raw, unit=unit,
             sizes={x: int(v.sum()) for x, v in sub.items()})
    # fig4-two-clusters, fig4-subclusters
    r1 = np.random.default_rng(seed("fig4-two-clusters", k))
    o["top"] = {q: shuffle_test(V, q, r1, n) for q in ("columns", "rows")}
    r2 = np.random.default_rng(seed("fig4-subclusters", k))
    o["sub"] = {(x, "own", q): shuffle_test(V[A if x == "A" else ~A], q, r2, n)
                for x in "AB" for q in ("columns", "rows")}
    o["sub"].update({(x, "all", q): shuffle_test(V, q, r2, n, observed=ht[x])
                     for x in "AB" for q in ("columns", "rows")})
    # prediction-no-cluster-difference: r2 over explainable, and r itself
    def by(groups, i):
        x = [[scores[c][i] for c, m in zip(use, g) if m and c in scores and np.isfinite(scores[c][i])]
             for g in groups]
        return stats.kruskal(*x).pvalue, [float(np.median(v)) for v in x], [len(v) for v in x]
    o["ev_AB"], o["r_AB"] = by((A, ~A), 1), by((A, ~A), 0)
    o["ev_sub"] = by(list(sub.values()), 1)
    # fig6c, fig6de, fig6bc
    t = stats.ttest_ind(E[A], E[~A], equal_var=False)
    o["welch"] = dict(p=float(t.pvalue), t=float(t.statistic), df=float(t.df),
                      medians=(float(np.median(E[A])), float(np.median(E[~A]))))
    an = {a: E[[c[0] == a for c in use]] for a in sorted({c[0] for c in use})}
    o["animals"] = dict(p=float(stats.kruskal(*an.values()).pvalue),
                        medians={a: (round(float(np.median(v)), 2), len(v)) for a, v in an.items()})
    o["dip"] = dip_test(E, np.random.default_rng(seed("fig6bc-bimodal", k)), n)
    o["dip_no_ones"] = dip_test(E[E < 1], np.random.default_rng(seed("fig6bc-bimodal", k)), n)
    # fig4-a2-broad-orientation
    tot = raw[:, 0].sum(1)
    o["share0"], o["contrast"] = raw[:, 0, 0] / tot, (raw[:, 0, 0] - raw[:, 0, 2]) / tot
    o["broad"] = {q: float(stats.kruskal(o[q][sub["A1"]], o[q][sub["A2"]]).pvalue) for q in ("share0", "contrast")}
    # fig6f-suppression-in-crf
    o["C"] = {}
    for lag in ("all", "peak"):
        sup = [_sign_sums(w if lag == "all" else w[[peak_lag(h)]], -1) for w, h in zip(W, hs)]
        for q, m, crf in (("a", SCALE == 2, CRF), ("b", SCALE >= 2, CRF), ("c", SCALE >= 1, CRF | (SCALE == 1))):
            x = np.array([(s[m & crf].sum(), s[m & ~crf].sum()) for s in sup])
            x = x[x.sum(1) > 0]
            c = (x[:, 0] - x[:, 1]) / x.sum(1)
            o["C"][q, lag] = (int((c > 0).sum()), len(c), float(np.median(c)))
            if q == "a":  # per position: one central square against eight around it
                o["C"]["a per position", lag] = (int((x[:, 0] > x[:, 1] / 8).sum()), len(c), np.nan)
    # wavelet channels
    ex = [channels_by_group(_sign_sums(w, 1)) for w in W]
    su = [channels_by_group(_sign_sums(w, -1)) for w in W]
    o["dominated"] = {"a": sum(e.max() > e.sum() / 2 for e, m in zip(ex, A) if m),
                      "b": sum(np.sort(e)[-1] > 2 * np.sort(e)[-2] for e, m in zip(ex, A) if m)}
    o["more_suppressive"] = {"a": sum((s > 0).sum() > (e > 0).sum() for e, s, m in zip(ex, su, A) if not m),
                             "b": sum(_half(s) > _half(e) for e, s, m in zip(ex, su, A) if not m)}
    o["channel_counts"] = [float(np.median([(x > 0).sum() for x, m in zip(z, A) if not m])) for z in (ex, su)]
    # suppression-diverse: 0, 45 and 90 degrees, inside and outside the CRF
    six = {1: [], -1: []}
    for w, h, m in zip(W, hs, A):
        if not m and (w < 0).any():
            rel, crf = relative(ORI, ORI[primary(h)[1]]), CRF | (SCALE == 1)
            for s in (1, -1):
                x = _sign_sums(w, s)
                six[s].append([x[(rel == a) & (crf == b)].sum() for a in (0, 45, 90) for b in (True, False)])
    six = {s: _unit(np.array(v)) for s, v in six.items()}
    o["diverse"] = dict(strongest=np.bincount(six[-1].argmax(1), minlength=6), n=len(six[-1]),
                        distance=(float(pdist(six[-1]).mean()), float(pdist(six[1]).mean())))
    # fig5b-v2-example, fig10-frequency-pooling
    o["fig5b"], o["pool2"], o["pool3"] = [], [], []
    crf = CRF | (SCALE == 1)
    for c, w, h, x in zip(use, W, hs, lab):
        p = w[peak_lag(h)]
        j, s = int(np.argmax(p)), p < 0
        if x == "B2" and p[j] > 0 and ORI[j] == 0 and SCALE[j] == 2 and CRF[j] and s.any():
            if len(set(ORI[s])) > 1 and len(set(SCALE[s])) > 1 and crf[s].any() and (~crf[s]).any():
                o["fig5b"].append(c)
        if x[0] == "B":
            e = _sign_sums(w, 1)
            t = np.array([[e[(SCALE == q) & (ORI == a)].sum() for a in (0, 45, 90, 135)] for q in (1, 2, 3)])
            best = np.where(t.max(1) > 0, t.argmax(1), -1)
            for a in range(4):
                q = np.flatnonzero(best == a) + 1
                on = (e > 0) & (ORI == (0, 45, 90, 135)[a]) & np.isin(SCALE, q)
                if len(q) > 1 and crf[on].any() and (~crf[on]).any():
                    o["pool2"].append((c, (0, 45, 90, 135)[a]))
                    if len(q) == 3:
                        o["pool3"].append((c, (0, 45, 90, 135)[a]))
    return o


def mean_by_cluster(o, what="raw"):
    """Mean and SEM over the neurons of each subcluster of the sums of Figure 7."""
    x = o[what]
    out = {}
    for g in ("A1", "A2", "B1", "B2"):
        v = x[o["label"] == g]
        out[g] = dict(exc=v[:, 0].mean(0), sup=v[:, 1].mean(0), total=float(v[:, 1].sum(1).mean()),
                      sem=float(v[:, 1].sum(1).std(ddof=1) / np.sqrt(len(v))) if len(v) > 1 else np.nan)
    return out


def judge(o):
    """Outcome of each cluster and excitation index claim by its criterion, with the adopted readings (R:
    reproduced, P: partially, N: not). Claims on two areas or the combined sample are judged on V2 alone."""
    w, m = o["welch"], mean_by_cluster(o)
    s = {g: v["total"] for g, v in m.items()}
    zero = sum(int(np.argmax(v["exc"]) == 0) for v in m.values())
    subs = sum(o["sub"][x, "own", "columns"][1] < .05 for x in "AB")
    nA, nB = sum(o["sizes"][g] for g in ("A1", "A2")), sum(o["sizes"][g] for g in ("B1", "B2"))
    single = [max(o["dominated"].values()) > nA / 2,
              np.median(o["E"][o["label"] == "A1"]) > 0 and int(np.argmax(m["A1"]["sup"])) == 2]
    rank = lambda k: {0: "N", 1: "P", 2: "R"}[k]
    p1 = o["top"]["columns"][1]
    lower = w["medians"][1] < w["medians"][0]
    order = min(s["B1"], s["B2"]) > max(s["A1"], s["A2"]) and s["B2"] >= s["B1"]
    x = o["raw"][:, 1].sum(1)
    isA = np.array([g[0] == "A" for g in o["label"]])
    return {
        "fig4-two-clusters": "R" if p1 < .001 else "P" if p1 < .01 else "N",
        "fig4-subclusters": rank(subs),
        "prediction-no-cluster-difference": "R" if o["ev_AB"][0] >= .05 else "N",
        "fig7-suppression-by-subcluster": "R" if order else "P" if x[~isA].mean() > x[isA].mean() else "N",
        "fig7-excitation-similar": "R" if zero == 4 else "P" if zero == 3 else "N",
        "fig4-a2-broad-orientation": "R" if max(o["broad"].values()) < .05 else "N",
        "fig6bc-bimodal (V2)": "yes" if o["dip"][1] < .05 else "no",
        "fig6c-cluster-b-more-suppressed": "N" if not lower or w["p"] >= .05 else "R" if w["p"] < .001 else "P",
        "fig6de (V2 differs)": "yes" if o["animals"]["p"] < .05 else "no",
        "fig6f-suppression-in-crf": "R" if o["C"]["a", "all"][0] > o["C"]["a", "all"][1] / 2 else "N",
        "cluster-a-single-channel": rank(sum(map(bool, single))),
        "fig5b-v2-example": "R" if o["fig5b"] else "N",
        "cluster-b-few-excitatory-many-suppressive": "R" if o["more_suppressive"]["a"] > nB / 2 else "N",
        "fig10-frequency-pooling": "R" if o["pool2"] else "N",
    }
