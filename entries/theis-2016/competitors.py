"""The competing algorithms of Theis et al. (2016), Table 2, as far as they can be run here.

The paper ran Matlab code for all six (Methods, "Other algorithms"): VP10, VP09 and OD13 from
their authors' pages, PP13 and YF06 "provided by the authors", and SI08 re-implemented by the
paper's authors. No Matlab or Octave can be installed in the entry's locked environment, so the
claims file's reading (a) of its open detail 1 is followed: public implementations of the same
methods, or the methods rebuilt from the papers, with grids spanning the parameters the Methods
name. Every choice the paper does not fix is marked "assumption" below.

- VP10 (fast-oopsi, Vogelstein et al. 2010). The MAP problem fast-oopsi solves,
  max_n>=0 -1/(2 sig^2) |F - a C - b|^2 - lam dt sum(n), C_t = gam C_{t-1} + n_t,
  is solved exactly by OASIS (``oasis.oasis_methods.oasisAR1``, Friedrich et al. 2017, PyPI
  ``oasis-deconv``) with penalty sig^2 lam dt, where fast-oopsi uses an interior point method.
  fast-oopsi's defaults (fast_oopsi.m) give a = 1, gam = 1 - dt / 1 s, b the 5th percentile of
  F (0 for these traces, which are scaled so that it is) and sig = 1.4826 MAD(F). The paper's grid
  of 54 sets "controlling the degree of assumed observation noise and the expected number of
  spikes" (Methods, VP10) is taken as 6 multiples of sig (1 to 16) by 9 rates lam (0.5 to 200
  spikes/s); the values are an assumption (not listed in the paper). Only the product
  sig^2 lam enters the MAP problem, so the 54 sets give 42 distinct penalties; a first grid with
  multiples 0.25 to 8 put the best set at its edge on every dataset, so the grid was moved up. The set is chosen per
  held-out cell by the mean correlation at 40 ms over the training cells (the paper says
  "cross-validation"; the measure maximised is not given, an assumption).
- PP13 (Pnevmatikakis et al. 2013). The claims file names its published successor
  (Pnevmatikakis et al. 2016, constrained deconvolution), as the Methods (PP13) say the code
  "contributed to the later published" one. Run with OASIS ``deconvolve`` (penalty 1, the
  noise-constrained L1 problem of Pnevmatikakis et al. 2016; noise and AR coefficients estimated
  from each trace, as PP13 estimates its hyperparameters from the trace and not by
  cross-validation). AR order 2 (the CaImAn default) and AR order 1 are both run.
- YF06 (Yaksi and Friedrich 2006): "removes noise by local smoothing and the inverse filter
  resulting from the calcium transient" (Methods, YF06). Rebuilt as: optional iterative smoothing
  (three passes of a 3-bin moving average; an assumption), a zero-phase second-order Butterworth
  low-pass filter, and the inverse of an exponential kernel, r_t = y_t - exp(-dt/tau) y_{t-1}.
  The 66 sets of the paper (cutoff frequency, time constant, smoothing on or off) are taken as
  11 cutoffs (0.5 to 49 Hz) by 3 time constants (0.3, 0.7, 1.5 s) by smoothing on or off (values
  an assumption), chosen per held-out cell as for VP10.
- SI08 (Sasaki et al. 2008): "a support-vector machine (SVM) on two PCA features of preprocessed
  segments of calcium traces ... As the prediction signal, we used the distance of the input
  features to the SVM's separating hyperplane, setting negative predictions to zero" (Methods,
  SI08). Segments are the STM's 1 s windows centred on the bin (an assumption: Sasaki et al.'s
  segment length is not given in the paper), PCA fitted on the training cells, the first two
  components. The SVM (scikit-learn ``SVC``, Gaussian kernel, C = 1; the paper "cross-validated
  the regularization parameter of the SVM but found that it had little impact") classifies bins
  with and without spikes; it is trained on at most 1000 bins with spikes and as many without,
  drawn at random (a standard choice for time; a kernel SVM on every bin does not fit the time
  limit).
- STM+ (Figure S1): the same SVM on the STM's inputs, the whitened PCA windows keeping 95% of the
  variance (claims file, figs1-stm-svm-auc, reading b).
- VP09 (smc-oopsi) and OD13 (finite rate of innovation) have no Python implementation, and their
  Matlab code cannot run here: they are not run.
"""

import numpy as np
from scipy.signal import butter, filtfilt

import spikeinf as S

# ---------------------------------------------------------------- VP10

VP10_SIG = (1.0, 2.0, 4.0, 8.0, 12.0, 16.0)
VP10_LAM = (0.5, 1.0, 2.0, 5.0, 10.0, 20.0, 50.0, 100.0, 200.0)
VP10_GRID = [(s, l) for s in VP10_SIG for l in VP10_LAM]


def vp10(calcium, fps, sig_mult, lam, tau=1.0):
    from oasis.oasis_methods import oasisAR1
    dt = 1.0 / fps
    y = calcium - np.percentile(calcium, 5)
    sig = 1.4826 * np.median(np.abs(y - np.median(y))) * sig_mult
    _, n = oasisAR1(np.ascontiguousarray(y, dtype=float), 1.0 - dt / tau, sig ** 2 * lam * dt)
    return n


# ---------------------------------------------------------------- PP13 (successor)

def pp13(calcium, fps, p=2):
    import warnings
    from oasis.functions import deconvolve
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        out = deconvolve(np.ascontiguousarray(calcium, dtype=float), g=(None,) * p, penalty=1)
    return np.asarray(out[1], float)


# ---------------------------------------------------------------- YF06

YF06_CUT = (0.5, 1.0, 2.0, 3.0, 5.0, 7.0, 10.0, 15.0, 20.0, 30.0, 49.0)
YF06_TAU = (0.3, 0.7, 1.5)
YF06_GRID = [(c, t, sm) for c in YF06_CUT for t in YF06_TAU for sm in (False, True)]


def yf06(calcium, fps, cutoff, tau, smooth):
    y = np.asarray(calcium, float)
    if smooth:
        for _ in range(3):
            y = np.convolve(np.pad(y, 1, mode="edge"), np.ones(3) / 3, "valid")
    b, a = butter(2, min(cutoff / (fps / 2), 0.99))
    y = filtfilt(b, a, y)
    g = np.exp(-1.0 / (fps * tau))
    return np.concatenate([[0.0], y[1:] - g * y[:-1]])


# ---------------------------------------------------------------- grids chosen by leave-one-cell-out

def grid_predictions(recs, fn, grid):
    """{grid index: [prediction per recording]} for an unsupervised algorithm."""
    return {g: [fn(r["calcium"], r["fps"], *params) for r in recs] for g, params in enumerate(grid)}


def choose_by_training_cells(recs, gp, factor=4):
    """For each held-out cell, the grid set with the best mean correlation over the other cells'
    recordings; returns the predictions so chosen and the chosen index per recording."""
    corr = {g: np.nan_to_num(S.correlation(p, recs, factor), nan=-1.0) for g, p in gp.items()}
    preds, chosen = [None] * len(recs), [None] * len(recs)
    for c in sorted({r["cell"] for r in recs}):
        train = [i for i, r in enumerate(recs) if r["cell"] != c]
        best = max(gp, key=lambda g: corr[g][train].mean())
        for i, r in enumerate(recs):
            if r["cell"] == c:
                preds[i], chosen[i] = gp[best][i], best
    return preds, chosen


def choose_on(train_recs, gp_train, factor=4):
    """The grid set with the best mean correlation over ``train_recs`` (for generalization)."""
    return max(gp_train, key=lambda g: np.mean(np.nan_to_num(S.correlation(gp_train[g], train_recs, factor), nan=-1.0)))


# ---------------------------------------------------------------- SI08 and STM+

class PCA2:
    """Two leading principal components of the centred 1 s windows."""

    def __init__(self, recs, k=2):
        pca = S.PCA(recs, 99.999)
        self.mean = pca.mean
        self.W = pca.W[:, :k] * 1.0

    def __call__(self, calcium):
        return (S.windows(calcium) - self.mean) @ self.W


def _pad(g, n):
    avg = g.mean()
    return np.concatenate([np.full(S.CENTER, avg), g, np.full(n - len(g) - S.CENTER, avg)])


def svm_train_predict(train, test, rng, features="si08", n_pos=1000, C=1.0):
    """SI08 (features 'si08', two PCs) or STM+ (features 'stm', the STM's PCA inputs)."""
    from sklearn.svm import SVC
    from sklearn.preprocessing import StandardScaler
    tr = PCA2(train) if features == "si08" else S.PCA(train, 95.0)
    X, y = S.design(train, tr)
    pos, neg = np.flatnonzero(y > 0), np.flatnonzero(y == 0)
    pos = rng.choice(pos, min(n_pos, len(pos)), replace=False)
    neg = rng.choice(neg, min(len(pos), len(neg)), replace=False)
    idx = np.concatenate([pos, neg])
    sc = StandardScaler().fit(X[idx])
    svm = SVC(C=C, kernel="rbf", gamma="scale").fit(sc.transform(X[idx]), y[idx] > 0)
    out = []
    for r in test:
        d = svm.decision_function(sc.transform(tr(r["calcium"])))
        out.append(_pad(np.maximum(d, 0.0), len(r["calcium"])))
    return out


def _svm_task(task):
    import time
    t0 = time.time()
    train_sets, exclude, test_ids, features, seed = task
    train = [r for d in train_sets for r in S.DATA[d] if (d, r["cell"]) not in exclude]
    test = [S.DATA[d][i] for d, i in test_ids]
    preds = svm_train_predict(train, test, np.random.default_rng(seed), features)
    return test_ids, preds, time.time() - t0, None


def run_svm_tasks(tasks, workers=4):
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        return list(ex.map(_svm_task, tasks))


def svm_loo_tasks(d, features, seed):
    cells = sorted({r["cell"] for r in S.DATA[d]})
    return [([d], {(d, c)}, [(d, i) for i, r in enumerate(S.DATA[d]) if r["cell"] == c], features, seed + j)
            for j, c in enumerate(cells)]


def grid_correlations(recs, gp, factor=4):
    """Correlation at 40 ms of every grid set on every recording (sets x recordings), undefined
    values set to -1 as in choose_by_training_cells; used to choose a set on other datasets."""
    return np.array([np.nan_to_num(S.correlation(gp[g], recs, factor), nan=-1.0) for g in sorted(gp)])
