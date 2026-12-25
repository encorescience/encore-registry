"""Measures of the stochastic code of Srinivasan et al. (2023), for any cells x trials recording.

Every measure follows a criterion of claims/srinivasan-2023.yaml, which cites the paper or its code.
"The code" is the authors' R code, figshare doi:10.6084/m9.figshare.23994708 (version 1; the file
other_figs_analysis/campbell_data_analysis.R unless another is named) with its submodule
github.com/neurocompute/R_basic_functions at commit 6fcd64579b05a18c2042dbeedc9eea1a37cc42e1.
The measures were ported from R to Python; a docstring names the R function where one was followed.

The lines of the R code that each port follows, copied from the version above. C is campbell_data_analysis.R, B is
the code directory of R_basic_functions. Those for the responses of the mouse cells are in pcx.py.

- reliable cells (C:1096): rel.cells <- which(freq.cells > notrials[x]/2)
- average over significant trials, and over all trials (C:2062 and 2063, campGetReliabResp):
  apply(res.filter,1,sum)/apply(res.sig[[i]],1,sum) and apply(res.filter,1,sum)/notrials[[1]][i]
- Gamma fit (B/stats_fns.R:887, NlsFitGammaCDF): nls(y~pgamma(x,shape = a,scale = b), ...
- overlap (C:1489, campOverlapFunction): vec1[x]*vec2[x]/(notrials[1]*notrials[2])
- trial correlations (C:3053, computeCor): mean( switch(op,cor(matvecs1,matvecs2), ...), after elimZeroCols (C:3069)
- cells of a class for either odor, zeros elsewhere (C:3079): getMatUnion
- observed over expected overlap (C:1168, campCompRelOverlap; C:1189): length(a)/nocells * length(b)/nocells * nocells
- the Fano factor of the code is the squared CV (C:3433, campSigNoiseFF):
  scalesd.df[which(scalesd.df[,1]==i),2]^2
- single split (B/data_fns.R:1541, splitData): nostim <- floor(length(posns)*(splitno/100)); posns[1:nostim]
- LDA (B/ml_algorithms.R:82): lda(form.eq,data = dat.ls[[1]])
- SVM (B/ml_algorithms.R:270): svm(form.eq, data = dat.ls[[1]], kernel = "linear", cost = 10, scale = FALSE,probability = T)
- kNN (B/ml_algorithms.R:95 and 130): topk.vec/k, with delta <- min(elems.freq)*0.01 to part classes with equal counts
- pairwise AUC (B/ml_algorithms.R:438, computePairAUC): aij <- (si - (noelem1*(noelem1+1)/2))/(noelem1*noelem2)
- discrimination, normal training (C, campOverlapFunction, case 4):
  (vec1[x]/notrials[1])*((vec1[x]/notrials[1])-(vec2[x]/notrials[2]))
- discrimination, extended training (C:1501):
  (vec1[x]/notrials[1])*(satFn(vec1[x]/notrials[1],ec50 = ec50)-satFn(vec2[x]/notrials[2],ec50 = ec50) )
- similar and dissimilar pairs of the learning model, by trial correlations (C:2841 and 2842, campComputeUD):
  which(start.arrange[,1]<meas.sim[1]) and which(start.arrange[,1]>meas.sim[2])

Standard choices that cannot change a result: the starting values of the least-squares fits, and the
order of cells with exactly equal responses when they are ranked.
"""
from __future__ import annotations

import zlib
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy import optimize, stats
from sklearn.svm import SVC

PAPER = "srinivasan-2023"
Z01 = stats.norm.ppf(0.99)          # 2.33 SDs, p = 0.01 (Methods, Analysis of imaging data)
EC50 = 0.02                         # the code's saturation constant (campOverlapFunction, ec50)


def seed_of(claim: str) -> int:
    """The registry's seed of a claim (docs/protocol.md, Author, step 3)."""
    return zlib.crc32(f"{PAPER}/{claim}".encode())


class Responses:
    """Significant calls and response sizes of one recording.

    sig: cells x trials, bool. size: cells x trials, the response size in every trial (used only where
    significant). odor: trials, index of the odor. names: odor labels. Trials are in recording order.
    """

    def __init__(self, sig, size, odor, names):
        self.sig, self.odor, self.names = np.asarray(sig, bool), np.asarray(odor), list(names)
        self.size = np.where(self.sig, size, 0.0)
        self.n_cells, self.n_odors = len(self.sig), len(self.names)
        self.trials = [np.flatnonzero(self.odor == k) for k in range(self.n_odors)]
        self.nt = np.array([len(t) for t in self.trials])
        self.rel = np.stack([self.sig[:, t].sum(1) for t in self.trials], 1)
        total = np.stack([self.size[:, t].sum(1) for t in self.trials], 1)
        self.mean_all = total / self.nt                               # zeros included ("expected value")
        self.mean_sig = np.where(self.rel > 0, total / np.maximum(self.rel, 1), 0.0)
        self.reliable = self.rel > self.nt / 2                        # more than half of the trials
        self.unreliable = (self.rel > 0) & ~self.reliable
        self.p = self.rel / self.nt

    def keep_reliability(self, level):
        """The same recording with every cell of another reliability for the odor silenced (Methods, Fig 6)."""
        out = Responses(self.sig & (self.rel == level)[:, self.odor], self.size, self.odor, self.names)
        return out


# --- Figure 1: fractions and sizes ----------------------------------------------------------------

def fractions(r: Responses) -> dict:
    """Percent of cells, per trial and per odor (campGetReliabStats, campClassifyTrialCells)."""
    rt = 100 * (r.sig & r.reliable[:, r.odor]).mean(0)
    ut = 100 * (r.sig & r.unreliable[:, r.odor]).mean(0)
    ro, uo = 100 * r.reliable.mean(0), 100 * r.unreliable.mean(0)
    sem = lambda v: v.std(ddof=1) / np.sqrt(len(v))
    return dict(rel_trial=rt.mean(), unrel_trial=ut.mean(), rel_odor=ro.mean(), unrel_odor=uo.mean(),
                sem=[sem(v) for v in (rt, ut, ro, uo)], per_odor=(ro, uo))


def size_fit(r: Responses, average="all") -> dict:
    """log(mean response) on reliability, one mean per level (campGetReliabStats, fitexplaw).

    average: "all" counts trials without a response as zero, "sig" takes the significant trials only.
    The weighted fit uses the SEM of each mean, propagated to the log."""
    m = r.mean_all if average == "all" else r.mean_sig
    levels = np.arange(1, r.nt.max() + 1)
    n = np.array([(r.rel == k).sum() for k in levels])
    mean = np.array([m[r.rel == k].mean() if c else np.nan for k, c in zip(levels, n)])
    sem = np.array([m[r.rel == k].std(ddof=1) / np.sqrt(c) if c > 1 else np.nan for k, c in zip(levels, n)])
    ok = np.isfinite(mean) & (mean > 0)
    fit = stats.linregress(levels[ok], np.log(mean[ok]))
    okw = ok & np.isfinite(sem) & (sem > 0)
    bw = np.polyfit(levels[okw], np.log(mean[okw]), 1, w=(mean / sem)[okw])[0] if okw.sum() > 2 else np.nan
    rho = stats.spearmanr(levels[ok], mean[ok]).statistic
    return dict(levels=levels, n=n, mean=mean, a=np.exp(fit.intercept), b=fit.slope, r=fit.rvalue,
                r2=fit.rvalue ** 2, b_weighted=bw, rises=rho)


# --- Figure 2: Gamma distributions ----------------------------------------------------------------

def cumulative(values):
    """Distinct values and the fraction at or below each (RelCumFreq)."""
    x, n = np.unique(np.asarray(values, float), return_counts=True)
    return x, np.cumsum(n) / n.sum()


def gamma_fit(values) -> dict:
    """Least squares of the Gamma cumulative distribution on the cumulative curve (NlsFitGammaCDF; R's nls),
    with maximum likelihood on the values above zero as a variant."""
    values = np.asarray(values, float)
    x, y = cumulative(values)
    best = None
    for start in ((0.3, 0.3), (1.0, 0.3), (0.2, 1.0), (1.0, max(values.mean(), 1e-3))):
        try:
            fit = optimize.least_squares(lambda q: stats.gamma.cdf(x, q[0], scale=q[1]) - y, start,
                                         bounds=([1e-6, 1e-3], [np.inf, np.inf]), x_scale=start)
        except ValueError:
            continue
        if best is None or fit.cost < best.cost:
            best = fit
    shape, scale = best.x
    gap = np.abs(stats.gamma.cdf(x, shape, scale=scale) - y)
    pos = values[values > 0]
    ml = stats.gamma.fit(pos, floc=0)
    return dict(shape=shape, scale=scale, gap=gap.max(), gap_above_zero=gap[x > 0].max(), n=len(values),
                ml_shape=ml[0], ml_scale=ml[2], max=values.max())


# --- similarity and overlap of odor pairs ---------------------------------------------------------

def corr_average(r: Responses, average="sig") -> np.ndarray:
    """Pearson correlation of the odors' averaged vectors over all cells (computeListMatCorr, matop 2)."""
    return np.corrcoef((r.mean_sig if average == "sig" else r.mean_all).T)


def _mean_trial_corr(a, b, same_number=True):
    """Mean of the Pearson correlations over all pairs of a trial of a and one of b. A trial without any
    response has no correlation and is skipped (the code's elimZeroCols). same_number=False leaves out the
    pairs with the same trial number, as the Methods do for the fly (Methods, Fig 4, paragraph 1)."""
    if len(a) < 2 or not a.any() or not b.any():
        return np.nan
    with np.errstate(invalid="ignore", divide="ignore"):
        za = (a - a.mean(0)) / a.std(0)
        zb = (b - b.mean(0)) / b.std(0)
        c = za.T @ zb / len(a)
    if not same_number:
        c[np.arange(min(c.shape)), np.arange(min(c.shape))] = np.nan
    c = c[np.isfinite(c)]
    return float(c.mean()) if len(c) else np.nan


def corr_trials(r: Responses) -> np.ndarray:
    """Mean of the Pearson correlations over all trial pairs of two odors (computeListMatCorr, matop 1)."""
    out = np.zeros((r.n_odors, r.n_odors))
    for i in range(r.n_odors):
        for j in range(r.n_odors):
            out[i, j] = _mean_trial_corr(r.size[:, r.trials[i]], r.size[:, r.trials[j]])
    return out


def ordered_pairs(n, self_pairs=False):
    return [(i, j) for i in range(n) for j in range(n) if self_pairs or i != j]


def pairs_where(matrix, test, self_pairs=False):
    return [(i, j) for i, j in ordered_pairs(len(matrix), self_pairs) if i == j or test(matrix[i, j])]


def overlap(r: Responses, pairs):
    """Reliability for A (trials) and p(A)p(B), over the cells that respond to A, for each ordered pair."""
    rel, over = [], []
    for a, b in pairs:
        on = r.rel[:, a] > 0
        rel.append(r.rel[on, a])
        over.append(r.p[on, a] * r.p[on, b])
    return (np.concatenate(rel), np.concatenate(over)) if rel else (np.zeros(0), np.zeros(0))


def overlap_line(r: Responses, pairs) -> dict:
    """Pearson r and least-squares slope of overlap on reliability, over cells and over level means."""
    rel, over = overlap(r, pairs)
    if len(rel) < 3:
        return dict(n_pairs=len(pairs), n=len(rel), r=np.nan, slope=np.nan, r_means=np.nan, slope_means=np.nan)
    levels = np.unique(rel)
    means = np.array([over[rel == k].mean() for k in levels])
    f, g = stats.linregress(rel, over), stats.linregress(levels, means)
    return dict(n_pairs=len(pairs), n=len(rel), r=f.rvalue, slope=f.slope, r_means=g.rvalue, slope_means=g.slope)


def class_similarity(r: Responses, method: str, average=False, same_number=True):
    """Similarity of every ordered odor pair from all, reliable and unreliable cells.

    method "first": the cells of the class for A, with their responses to A and to B (Results,
    Preservation of odor similarity). "either": the cells of the class for A or for B, with 0 for a cell
    outside the class for an odor (the code, campGenRUCellMat and getMatUnion)."""
    out = {k: [] for k in ("all", "reliable", "unreliable")}
    for a, b in ordered_pairs(r.n_odors):
        for name in out:
            mask = np.ones_like(r.reliable) if name == "all" else getattr(r, name)
            if method == "first" or name == "all":
                keep = mask[:, a]
                x, y = r.size[keep][:, r.trials[a]], r.size[keep][:, r.trials[b]]
            else:
                keep = mask[:, a] | mask[:, b]
                x = (r.size * mask[:, [a]])[keep][:, r.trials[a]]
                y = (r.size * mask[:, [b]])[keep][:, r.trials[b]]
            if average:
                u, v = r.mean_sig[keep, a] * mask[keep, a], r.mean_sig[keep, b]
                v = v if method == "first" else v * mask[keep, b]
                ok = len(u) > 2 and u.std() > 0 and v.std() > 0
                out[name].append(np.corrcoef(u, v)[0, 1] if ok else np.nan)
            else:
                out[name].append(_mean_trial_corr(x, y, same_number))
    return {k: np.array(v) for k, v in out.items()}


# --- reliability classes --------------------------------------------------------------------------

def class_sizes(r: Responses):
    """Percent of cells at each reliability, mean over odors (countNoRelClass)."""
    return np.array([100 * (r.rel == k).mean() for k in range(1, r.nt.max() + 1)])


def class_bias(r: Responses) -> dict:
    """Observed over expected overlap of each reliability class (campCompRelOverlap)."""
    N, main, ratios, respond = r.n_cells, [], [], []
    p = ordered_pairs(r.n_odors)
    for k in range(1, r.nt.max() + 1):
        c = r.rel == k
        obs = np.array([(c[:, a] & c[:, b]).sum() for a, b in p])
        exp = np.array([c[:, a].sum() * c[:, b].sum() / N for a, b in p])
        main.append(obs.sum() / exp.sum() if exp.sum() else np.nan)
        ratios.append(np.mean(obs[exp > 0] / exp[exp > 0]) if (exp > 0).any() else np.nan)
        o2 = np.array([(c[:, a] & (r.rel[:, b] > 0)).sum() for a, b in p])
        e2 = np.array([c[:, a].sum() * (r.rel[:, b] > 0).mean() for a, b in p])
        respond.append(o2.sum() / e2.sum() if e2.sum() else np.nan)
    return dict(sums=np.array(main), mean_of_ratios=np.array(ratios), respond_to_B=np.array(respond))


def variability(r: Responses, trials="sig") -> dict:
    """Mean, SD, CV and Fano factor of the sizes of each cell and odor pair with reliability 2 or more
    (getCampResponseSigCor, campSigNoiseFF)."""
    rel, mean, sd = [], [], []
    for o in range(r.n_odors):
        for c in np.flatnonzero(r.rel[:, o] >= 2):
            v = r.size[c, r.trials[o]]
            v = v[r.sig[c, r.trials[o]]] if trials == "sig" else v
            rel.append(r.rel[c, o]); mean.append(v.mean()); sd.append(v.std(ddof=1))
    rel, mean, sd = map(np.array, (rel, mean, sd))
    return dict(rel=rel, mean=mean, sd=sd, cv=sd / mean, ff=sd ** 2 / mean)


# --- Figure 5 and Fig H: strongest cells ----------------------------------------------------------

def ranked(r: Responses, odor):
    """Responsive cells of an odor, strongest expected response first (campGetTopNCells, respop 2)."""
    m = r.mean_all[:, odor]
    order = np.argsort(-m, kind="stable")
    return order[m[order] > 0]


def top_cells(r: Responses, odor, low, high):
    """The cells ranked between low and high percent of the responsive ones (getTopNPercentile, getTopNDecile)."""
    order = ranked(r, odor)
    stop = int(np.ceil(len(order) * high / 100))
    return order[stop - int(np.ceil(len(order) * (high - low) / 100)):stop]


def cosine(u, v):
    d = np.linalg.norm(u) * np.linalg.norm(v)
    return u @ v / d if d else np.nan


def pair_cosine(r: Responses, a, b, low, high, own=False):
    """Cosine similarity over the union of the two odors' groups, averages over significant trials.
    own: a vector is zero outside its odor's own group (variant)."""
    ga, gb = top_cells(r, a, low, high), top_cells(r, b, low, high)
    u, v = r.mean_sig[:, a], r.mean_sig[:, b]
    if own:
        u, v = np.where(np.isin(np.arange(r.n_cells), ga), u, 0), np.where(np.isin(np.arange(r.n_cells), gb), v, 0)
    cells = np.union1d(ga, gb)
    return cosine(u[cells], v[cells])


def top_bottom(r: Responses, percent):
    """Reliability counts of the strongest and the weakest cells of each odor (campCompTopRelCells)."""
    k = r.nt.max()
    top = np.array([np.bincount(r.rel[top_cells(r, o, 0, percent), o], minlength=k + 1)[1:] for o in range(r.n_odors)])
    low = np.array([np.bincount(r.rel[top_cells(r, o, 100 - percent, 100), o], minlength=k + 1)[1:]
                    for o in range(r.n_odors)])
    return top, low


# --- decoders -------------------------------------------------------------------------------------

def lda_probabilities(x, y, xt, classes, tol=1e-4):
    """Posterior of lda and predict.lda of R's MASS 7.3 (method "moment", priors from the training set)."""
    n, ng = len(y), len(classes)
    prior = np.array([(y == c).mean() for c in classes])
    gm = np.stack([x[y == c].mean(0) for c in classes])
    within = x - gm[np.searchsorted(classes, y)]
    f1 = within.std(0, ddof=1)
    if (f1 < tol).any():
        raise ValueError("a cell is constant within groups")
    scaling = np.diag(1 / f1)
    _, d, vt = np.linalg.svd(np.sqrt(1 / (n - ng)) * within @ scaling, full_matrices=False)
    rank = (d > tol).sum()
    scaling = scaling @ vt[:rank].T / d[:rank]
    xbar = prior @ gm
    _, d, vt = np.linalg.svd(np.sqrt(n * prior / (ng - 1))[:, None] * (gm - xbar) @ scaling, full_matrices=False)
    scaling = scaling @ vt[:(d > tol * d[0]).sum()].T
    z, m = (xt - xbar) @ scaling, (gm - xbar) @ scaling
    dist = 0.5 * (m ** 2).sum(1) - np.log(prior) - z @ m.T
    dist -= dist.min(1, keepdims=True)
    q = np.exp(-dist)
    return q / q.sum(1, keepdims=True)


def knn_probabilities(x, y, xt, classes):
    """Share of the k nearest training trials, k the number of odors; classes with equal counts are set
    apart by a small step, the closer class ahead (kNNModel, computeKFreq)."""
    k, out = len(classes), np.zeros((len(xt), len(classes)))
    for i, v in enumerate(xt):
        d = np.linalg.norm(x - v, axis=1)
        near = np.argsort(d, kind="stable")[:k]
        count = np.array([(y[near] == c).sum() for c in classes], float)
        total = np.array([d[near][y[near] == c].sum() for c in classes])
        step, adjusted = 0.01 * count[count > 0].min(), count.copy()
        for value in np.unique(count[count > 0]):
            tied = np.flatnonzero(count == value)
            if len(tied) > 1:
                tied, half = tied[np.argsort(-total[tied], kind="stable")], len(tied) // 2
                steps = [s for s in range(-half, half + 1) if s or len(tied) % 2]
                adjusted[tied] += step * np.array(steps)
        out[i] = adjusted / k
    return out


def svm_probabilities(x, y, xt, classes, seed):
    """Linear SVM with cost 10, no scaling, and libsvm's probabilities (svmClassifier; e1071 is libsvm)."""
    model = SVC(kernel="linear", C=10, probability=True, random_state=seed % 2 ** 31).fit(x, y)
    return model.predict_proba(xt), model.predict(xt)


def pair_auc(prob, truth, i, j):
    f, g = prob[truth == i, i], prob[truth == j, i]
    ranks = stats.rankdata(np.r_[f, g])                      # mid-ranks for ties, a standard choice
    return (ranks[:len(f)].sum() - len(f) * (len(f) + 1) / 2) / (len(f) * len(g))


def decoder_input(r: Responses, cells: str, train=None):
    """Trials x cells. "reliable" and "unreliable" set every cell outside the class for the trial's odor
    to 0, in test trials too, as the Methods say. With train, the leak-free variant: the class of a cell is
    taken from the training trials, and a cell is kept in every trial when it is in the class for any odor."""
    x = r.size.T.copy()
    if cells == "all":
        return x
    if train is None:
        return x * getattr(r, cells)[:, r.odor].T
    rel = np.stack([r.sig[:, np.intersect1d(t, train)].mean(1) for t in r.trials], 1)
    mask = rel > 0.5 if cells == "reliable" else (rel > 0) & (rel <= 0.5)
    return x * mask.any(1)


def splits(r: Responses, reading: str, seed: int):
    """Test sets. "code": the last trials of each odor (80% to train, rounded down, splitData). "folds":
    5 folds stratified by odor, shuffled with the seed."""
    if reading == "code":
        return [np.concatenate([t[int(len(t) * 0.8):] for t in r.trials])]
    rng, folds = np.random.default_rng(seed), [[] for _ in range(5)]
    offset = 0
    for t in r.trials:
        for i, v in enumerate(rng.permutation(t)):
            folds[(i + offset) % 5].append(v)
        offset += len(t)
    return [np.sort(f) for f in folds]


def decode(r: Responses, decoder: str, cells: str, reading: str, seed: int, leak=True) -> dict:
    """Accuracy and mean pairwise AUC, averaged over folds. A pair without test trials in a fold is left out."""
    acc, auc, mats, classes = [], [], [], np.arange(r.n_odors)
    for test in splits(r, reading, seed):
        train = np.setdiff1d(np.arange(len(r.odor)), test)
        x = decoder_input(r, cells, None if leak else train)
        y = r.odor
        use = np.ptp(x[train], axis=0) > 0                   # cells constant in training are left out (the code)
        a, b = x[np.ix_(train, use)], x[np.ix_(test, use)]
        if decoder == "lda":
            prob = lda_probabilities(a, y[train], b, classes)
            pred = prob.argmax(1)
        elif decoder == "knn":
            prob = knn_probabilities(a, y[train], b, classes)
            pred = prob.argmax(1)
        else:
            prob, pred = svm_probabilities(a, y[train], b, classes, seed)
        acc.append((pred == y[test]).mean())
        with np.errstate(invalid="ignore", divide="ignore"):
            m = np.full((r.n_odors,) * 2, np.nan)
            present = [c for c in classes if (y[test] == c).any()]
            for i in present:
                for j in present:
                    if j < i:
                        m[i, j] = m[j, i] = (pair_auc(prob, y[test], i, j) + pair_auc(prob, y[test], j, i)) / 2
        mats.append(m)
        auc.append(np.nanmean(m))
    stack = np.stack(mats)
    n = np.isfinite(stack).sum(0)
    matrix = np.where(n > 0, np.nansum(stack, 0) / np.maximum(n, 1), np.nan)
    return dict(accuracy=np.mean(acc), auc=np.mean(auc), matrix=matrix)


def _shuffled_decode(job):
    r, decoder, reading, split_seed, stream = job
    n = Responses(r.sig, r.size, np.random.default_rng(stream).permutation(r.odor), r.names)
    q = [decode(n, decoder, c, reading, split_seed) for c in ("reliable", "unreliable", "all")]
    return [v["accuracy"] for v in q] + [v["auc"] for v in q] + [n.reliable.sum(), n.unreliable.sum()]


def decoder_null(r: Responses, decoder: str, reading: str, seed: int, n=200, workers=4) -> np.ndarray:
    """What the paper's zeroing gives without any odor information: the odors of the trials are shuffled, the
    classes of the cells are found again from the shuffled trials, and the decoder is run as in decode().
    shuffles x (accuracy of reliable, unreliable and all cells, their AUCs, numbers of reliable and unreliable
    cell and odor pairs). A cell outside the class for a trial's odor is zero in test trials too, so the
    pattern of zeros names the odor and the chance levels of 1/odors and 0.5 do not hold. The folds are drawn
    with seed, the shuffles with seed + 1."""
    jobs = [(r, decoder, reading, seed, s) for s in np.random.SeedSequence(seed + 1).spawn(n)]
    with ProcessPoolExecutor(workers) as pool:
        return np.array(list(pool.map(_shuffled_decode, jobs, chunksize=5)))


def null_rows(r: Responses, decoder: str, claim: str, extras=(0, 1000, 2000, 3000, 4000), n=(200, 100)) -> list:
    """decoder_null beside the observed values, for the code's split (n[0] shuffles) and 5 folds (n[1]).
    p is the share of shuffles, the observed value counted in, that reach the observed value."""
    names = [f"{m}_{c}" for m in ("acc", "auc") for c in ("reliable", "unreliable", "all")]
    rows = []
    for reading, count in zip(("code", "folds"), n):
        for extra in extras:
            seed = seed_of(claim) + extra
            q = [decode(r, decoder, c, reading, seed) for c in ("reliable", "unreliable", "all")]
            seen = np.array([v["accuracy"] for v in q] + [v["auc"] for v in q])
            null = decoder_null(r, decoder, reading, seed, count)
            for i, name in enumerate(names):
                rows.append(dict(decoder=decoder, reading=reading, seed=f"+{extra}", measure=name, observed=seen[i], null_mean=null[:, i].mean(),
                                 null_95th=np.percentile(null[:, i], 95), p=(1 + (null[:, i] >= seen[i] - 1e-9).sum()) / (count + 1)))
            for m, i in (("acc", 0), ("auc", 3)):
                gap, chance = seen[i] - seen[i + 1], null[:, i] - null[:, i + 1]
                rows.append(dict(decoder=decoder, reading=reading, seed=f"+{extra}", measure=f"{m}_reliable minus unreliable", observed=gap, null_mean=chance.mean(),
                                 null_95th=np.percentile(chance, 95), p=(1 + (chance >= gap - 1e-9).sum()) / (count + 1)))
            rows[-1]["pairs"] = f"{null[:, 6].mean():.0f} and {null[:, 7].mean():.0f} shuffled, {r.reliable.sum()} and {r.unreliable.sum()} observed"
    return rows


# --- Figure 6: learning ---------------------------------------------------------------------------

def simulate_weights(r: Responses, n_trials: int, normal=12):
    """Reading (c), Eq 3: each training trial lowers the weight by rate x response, never below 0, from an
    initial weight of 1. The expected response per trial is the mean size over all trials, and the rate makes
    the median reliable synapse reach 0 at the last trial of normal training, trial 12 (criterion of mouse-fig6cd-unreliable-gain)."""
    rate = 1 / (normal * np.median(r.mean_all[r.reliable]))
    return np.maximum(1 - rate * n_trials * r.mean_all, 0)


def discrimination(r: Responses, pairs, reading: str, normal=12) -> dict:
    """D(A, B) = sum over cells of p(A) (weight to approach - weight to avoid), Eqs 1 and 2, for A rewarded
    and B punished, split by the cell's reliability for A, after normal and extended training.

    "a": the Methods' simplification, "b": the code's closed form, "c": Eq 3 simulated."""
    out = {}
    for name, n in (("normal", normal), ("extended", 100)):
        if reading == "b":
            s = r.p if name == "normal" else r.p / (r.p + EC50)
            w = -s                                          # approach - avoid = s(A) - s(B)
        elif reading == "a":
            trained = r.reliable if name == "normal" else r.rel > 0
            w = np.where(trained, 0.0, 1.0)
        else:
            w = simulate_weights(r, n, normal)
        # training on A lowers the weight to avoid, training on B the weight to approach
        d = np.stack([r.p[:, a] * (w[:, b] - w[:, a]) for a, b in pairs], 1) if pairs else np.zeros((r.n_cells, 0))
        first = [a for a, _ in pairs]
        out[name] = dict(reliable=(d * r.reliable[:, first]).sum(0), unreliable=(d * r.unreliable[:, first]).sum(0),
                         by_level=np.array([(d * (r.rel[:, first] == k)).sum(0) for k in range(1, r.nt.max() + 1)]))
        out[name]["total"] = out[name]["reliable"] + out[name]["unreliable"]
    return out


def gain_by_reliability(r: Responses, pairs, reading: str) -> np.ndarray:
    """Gain in D from normal to extended training with all cells of another reliability silenced for each odor
    (campCompUDSingleRel), averaged over pairs. The learning rate of reading c is that of the full recording."""
    gains = []
    for k in range(1, r.nt.max() + 1):
        one = r.keep_reliability(k)
        if reading == "c":
            rate = 1 / (12 * np.median(r.mean_all[r.reliable]))
            w = {n: np.maximum(1 - rate * n * one.mean_all, 0) for n in (12, 100)}
            d = {n: np.mean([(one.p[:, a] * (w[n][:, b] - w[n][:, a])).sum() for a, b in pairs]) for n in w}
            gains.append(d[100] - d[12])
        else:
            d = discrimination(one, pairs, reading)
            gains.append(d["extended"]["total"].mean() - d["normal"]["total"].mean())
    return np.array(gains)


def first_three(r: Responses) -> dict:
    """Pairs with one response in the first 3 trials and their responses in the later ones (campGetUnrelDist)."""
    later = []
    for o, t in enumerate(r.trials):
        one = r.sig[:, t[:3]].sum(1) == 1
        later.append(r.sig[one][:, t[3:]].sum(1))
    later, m = np.concatenate(later), r.nt.max() - 3
    count = np.bincount(later, minlength=m + 1)
    return dict(n=len(later), observed=count, predicted=len(later) * stats.binom.pmf(np.arange(m + 1), m, 1 / 3))
