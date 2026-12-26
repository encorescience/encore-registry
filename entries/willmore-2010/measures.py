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

from strf import META, _corr, excitation_index, peak_lag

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


def orientation_sums(h, unit=None, without_primary=False, peak=False):
    """Excitatory and suppressive weight at 0, 45 and 90 degrees from the strongest excitatory wavelet
    (Figure 7 legend); suppression as a positive number. unit: a number to divide by. peak: the weights at
    the peak latency only, P6 (b)."""
    w = h[:, WAVE].astype(float)
    _, c = primary(h)
    rel = relative(ORI, ORI[c])
    if without_primary:
        w[:, c] = 0
    if peak:
        w = w[[peak_lag(h)]]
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


def six_classes(x, c):
    """Weight of one sign (1456 values) at 0, 45 and 90 degrees from channel c, in and out of the CRF."""
    rel, crf = relative(ORI, ORI[c]), CRF | (SCALE == 1)
    return [x[(rel == a) & (crf == b)].sum() for a in (0, 45, 90) for b in (True, False)]


def pooled(e):
    """The rule of fig10-frequency-pooling on the excitatory weights e (1456 values): the orientations that hold
    the largest sum at two or more scales, with weight in and beyond the CRF, and at how many scales."""
    t = np.array([[e[(SCALE == q) & (ORI == a)].sum() for a in (0, 45, 90, 135)] for q in (1, 2, 3)])
    best, crf, out = np.where(t.max(1) > 0, t.argmax(1), -1), CRF | (SCALE == 1), []
    for a in range(4):
        q = np.flatnonzero(best == a) + 1
        on = (e > 0) & (ORI == (0, 45, 90, 135)[a]) & np.isin(SCALE, q)
        if len(q) > 1 and crf[on].any() and (~crf[on]).any():
            out.append(((0, 45, 90, 135)[a], len(q)))
    return out


def diversity(ex, su, prim):
    """suppression-diverse: count of neurons by strongest suppressive class, and the mean distance between the
    neurons' vectors of six classes, suppressive and excitatory. ex, su: neurons x 1456; prim: primary channels."""
    v = {s: _unit(np.array([six_classes(x, c) for x, c in zip(z, prim)])) for s, z in (("sup", su), ("exc", ex))}
    return np.bincount(v["sup"].argmax(1), minlength=6), float(pdist(v["sup"]).mean()), float(pdist(v["exc"]).mean())


def chance(H, o, rng, n=200):
    """What random placement gives: the weights of each cluster B neuron, summed over lags, dealt at random to the
    1456 channels n times, sign by sign, with the primary orientation kept. Share of neurons that meet the
    pooling rule (two and three scales), and diversity() of the neurons with suppression."""
    cs = [c for c, x in zip(o["neurons"], o["label"]) if x[0] == "B"]
    ex, su = (np.array([_sign_sums(H[c][:, WAVE], s) for c in cs]) for s in (1, -1))
    prim, has = np.array([primary(H[c])[1] for c in cs]), su.sum(1) > 0
    out = []
    for _ in range(n):
        e, s = rng.permuted(ex, axis=1), rng.permuted(su, axis=1)
        k = [max([q for _, q in pooled(x)], default=0) for x in e]
        d = diversity(e[has], s[has], prim[has])
        out.append((np.mean([q >= 2 for q in k]), np.mean([q == 3 for q in k]), d[0].max() / has.sum(), d[1], d[2]))
    return np.array(out)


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


def one_group(V, rng, n):
    """n samples of as many vectors from one normal distribution with the mean and covariance of V, scaled to
    length 1: classes as correlated as in the data, and a single group by construction."""
    m, c = V.mean(0), np.cov(V.T)
    return [_unit(rng.multivariate_normal(m, c, len(V), method="eigh")) for _ in range(n)]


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
    index claims rest on. Neurons without an excitatory weight have no primary wavelet and are left out.
    "all" and "peak" are the readings of P6: weights summed over all lags, or at the peak latency only."""
    use = [c for c in sorted(H) if (H[c][:, WAVE] > 0).any()]
    hs = [H[c] for c in use]
    W = [h[:, WAVE] for h in hs]
    V = np.array([vector25(h, exc, coarse, four) for h in hs])
    Es = {"all": np.array([excitation_index(h) for h in hs]), "peak": np.array([excitation_index(h, True) for h in hs])}
    E = Es["all"]
    raw = np.array([orientation_sums(h) for h in hs])
    unit = np.array([orientation_sums(h, class_length(h)) for h in hs])
    lab, ht = name_clusters(V, E, unit)
    A = np.array([x[0] == "A" for x in lab])
    sub = {x: lab == x for x in ("A1", "A2", "B1", "B2")}
    o = dict(neurons=use, dropped=sorted(set(H) - set(use)), V=V, E=E, Es=Es, label=lab, raw=raw, unit=unit,
             peak=np.array([orientation_sums(h, peak=True) for h in hs]),
             rest=np.array([orientation_sums(h, without_primary=True) for h in hs]),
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
    # fig6c, fig6de, fig6bc, with E over all lags and at the peak latency
    o["welch"], o["animals"], o["dip"], o["dip_no_ones"] = {}, {}, {}, {}
    for lag, e in Es.items():
        t = stats.ttest_ind(e[A], e[~A], equal_var=False)
        o["welch"][lag] = dict(p=float(t.pvalue), t=float(t.statistic), df=float(t.df),
                               medians=(float(np.median(e[A])), float(np.median(e[~A]))))
        an = {a: e[[c[0] == a for c in use]] for a in sorted({c[0] for c in use})}
        o["animals"][lag] = dict(p=float(stats.kruskal(*an.values()).pvalue),
                                 medians={a: (round(float(np.median(v)), 2), len(v)) for a, v in an.items()})
        o["dip"][lag] = dip_test(e, np.random.default_rng(seed("fig6bc-bimodal", k)), n)
        o["dip_no_ones"][lag] = dip_test(e[e < 1], np.random.default_rng(seed("fig6bc-bimodal", k)), n)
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
    exs, sus = (np.array([_sign_sums(w, s) for w in W]) for s in (1, -1))
    ex, su = ([channels_by_group(x) for x in z] for z in (exs, sus))
    o["dominated"] = {"a": sum(bool(e.max() > e.sum() / 2) for e, m in zip(ex, A) if m),
                      "b": sum(bool(np.sort(e)[-1] > 2 * np.sort(e)[-2]) for e, m in zip(ex, A) if m)}
    o["more_suppressive"] = {"a": sum(int((s > 0).sum() > (e > 0).sum()) for e, s, m in zip(ex, su, A) if not m),
                             "b": sum(int(_half(s) > _half(e)) for e, s, m in zip(ex, su, A) if not m)}
    o["channel_counts"] = [float(np.median([(x > 0).sum() for x, m in zip(z, A) if not m])) for z in (ex, su)]
    # suppression-diverse: 0, 45 and 90 degrees, inside and outside the CRF
    has = ~A & (sus.sum(1) > 0)
    d = diversity(exs[has], sus[has], [primary(h)[1] for h, m in zip(hs, has) if m])
    o["diverse"] = dict(strongest=d[0], n=int(has.sum()), distance=d[1:])
    # fig5b-v2-example (least: smallest suppressive weight that counts, as a share of the strongest excitatory
    # weight; the criterion sets none), fig10-frequency-pooling
    o["fig5b"], o["pool2"], o["pool3"] = {}, [], []
    crf = CRF | (SCALE == 1)
    for c, w, h, x, e in zip(use, W, hs, lab, exs):
        p = w[peak_lag(h)]
        j = int(np.argmax(p))
        for least in (0, .25, .5):
            s = (p < 0) & (-p >= least * p[j])
            if x == "B2" and p[j] > 0 and ORI[j] == 0 and SCALE[j] == 2 and CRF[j] and s.any():
                if len(set(ORI[s])) > 1 and len(set(SCALE[s])) > 1 and crf[s].any() and (~crf[s]).any():
                    o["fig5b"].setdefault(least, []).append(c)
        if x[0] == "B":
            for a, q in pooled(e):
                o["pool2"].append((c, a))
                if q == 3:
                    o["pool3"].append((c, a))
    return o


def mean_by_cluster(o, what="raw"):
    """Mean and SEM over the neurons of each subcluster of the sums of Figure 7 (raw, unit, peak, rest)."""
    x = o[what]
    out = {}
    for g in ("A1", "A2", "B1", "B2"):
        v = x[o["label"] == g]
        out[g] = dict(exc=v[:, 0].mean(0), sup=v[:, 1].mean(0), total=float(v[:, 1].sum(1).mean()),
                      sem=float(v[:, 1].sum(1).std(ddof=1) / np.sqrt(len(v))) if len(v) > 1 else np.nan)
    return out


def judge(o):
    """The criterion of each cluster and excitation index claim, applied to every reading on its own (R:
    reproduced, P: partially, N: not; yes/no: whether the test finds an effect). Claims on two areas or the
    combined sample are judged on V2 alone. The first reading listed is the adopted one; the notebook gives the
    reason beside each claim."""
    rank = lambda k: {0: "N", 1: "P", 2: "R"}[int(k)]
    yes = lambda p: "yes" if p < .05 else "no"
    nA, nB = sum(o["sizes"][g] for g in ("A1", "A2")), sum(o["sizes"][g] for g in ("B1", "B2"))
    isA = np.array([g[0] == "A" for g in o["label"]])

    def seven(what):
        s = {g: v["total"] for g, v in mean_by_cluster(o, what).items()}
        x = o[what][:, 1].sum(1)
        if min(s["B1"], s["B2"]) > max(s["A1"], s["A2"]) and s["B2"] >= s["B1"]:
            return "R"
        return "P" if x[~isA].mean() > x[isA].mean() else "N"

    def zero(what, per=(1, 1, 1)):
        k = sum(int(np.argmax(v["exc"] / per)) == 0 for v in mean_by_cluster(o, what).values())
        return "R" if k == 4 else "P" if k == 3 else "N"

    def welch(w):
        return "N" if w["medians"][1] >= w["medians"][0] or w["p"] >= .05 else "R" if w["p"] < .001 else "P"

    top = lambda p: "R" if p < .001 else "P" if p < .01 else "N"
    a1 = mean_by_cluster(o)["A1"]["sup"]
    weak90 = np.median(o["E"][o["label"] == "A1"]) > 0 and a1[2] > max(a1[:2])
    d = o["diverse"]
    return {
        "fig4-two-clusters": {q: top(o["top"][q][1]) for q in ("columns", "rows")},
        "fig4-subclusters": {f"{which}, {q}": rank(sum(o["sub"][x, which, q][1] < .05 for x in "AB"))
                             for which in ("all", "own") for q in ("columns", "rows")},
        "prediction-no-cluster-difference": {"A, B": "R" if o["ev_AB"][0] >= .05 else "N",
                                             "four subclusters": "R" if o["ev_sub"][0] >= .05 else "N"},
        "fig7-suppression-by-subcluster": {"all lags": seven("raw"), "all lags, unit length": seven("unit"),
                                           "peak": seven("peak")},
        "fig7-excitation-similar": {"all lags": zero("raw"), "unit length": zero("unit"), "peak": zero("peak"),
                                    "45 as a mean": zero("raw", (1, 2, 1)), "without primary": zero("rest")},
        "fig4-a2-broad-orientation": {f"({x})": "R" if o["broad"][q] < .05 else "N"
                                      for x, q in (("a", "share0"), ("b", "contrast"))},
        "fig6bc-bimodal (V2)": {q: yes(o["dip"][q][1]) for q in ("all", "peak")},
        "fig6c-cluster-b-more-suppressed": {q: welch(o["welch"][q]) for q in ("all", "peak")},
        "fig6de (V2 differs)": {q: yes(o["animals"][q]["p"]) for q in ("all", "peak")},
        "fig6f-suppression-in-crf": {f"({q}), {lag}": "R" if o["C"][q, lag][0] > o["C"][q, lag][1] / 2 else "N"
                                     for lag in ("all", "peak") for q in "abc"},
        "cluster-a-single-channel": {f"({q})": rank((o["dominated"][q] > nA / 2) + bool(weak90)) for q in "ab"},
        "fig5b-v2-example": {f"weights over {q}": "R" if o["fig5b"].get(q) else "N" for q in (0, .25, .5)},
        "cluster-b-few-excitatory-many-suppressive": {f"({q})": "R" if o["more_suppressive"][q] > nB / 2 else "N"
                                                      for q in "ab"},
        "suppression-diverse": {"(a)": "R" if d["strongest"].max() <= d["n"] / 2 else "N",
                                "(b)": "R" if d["distance"][0] > d["distance"][1] else "N"},
        "fig10-frequency-pooling": {"two scales": "R" if o["pool2"] else "N", "three scales": "R" if o["pool3"] else "N"},
    }
