"""The Plaid against Replay classifiers of Figure 4 of Anderson et al. (2025), and the deposited neuron responses.

The paper's predicted responses of 1023 nonlinear mixed-selectivity neurons, with the stimulus and behavior they were
predicted from, are at Zenodo doi:10.5281/zenodo.13935648. They are streamed into memory, not written to disk.

Method: criteria of the fig4 claims (Methods, Neuron models and classifier; virtres_analysis.py of
github.com/haesemeyer/plaid_pub at commit 5622720eeef34532c281a56894f0ddc2d6a4b685). The code fits scikit-learn's
LogisticRegressionCV with the saga solver for at most 250 iterations. `fit_ridge_logistic` minimizes the same
objective, an unpenalized intercept included, with the bound (1/4) X'X on the curvature, to convergence. It is much
faster on these samples, and the notebook compares it with scikit-learn on one split.

Standard choices for details that cannot change the outcome: every fifth sample is counted from the start of each
experiment (the code counts from the start of the shuffled stack), and the pairs of experiments are shuffled with
the claim's generator.
"""

import io
import multiprocessing
import os
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import h5py
import numpy as np
import requests
from scipy.linalg import cho_factor, cho_solve
from scipy.stats import rankdata

DEPOSIT = "https://zenodo.org/api/records/13935648/files/plaid_class_model_nonlin_only.hdf5/content"
INPUTS = ("Stimulus", "Starts", "DAngle", "Displacement")
CS = (1e-4, 1e-3, 1e-2, 1e-1, 1, 10, 100, 1000)
N_FOLDS, THIN, SKIP = 5, 5, 49      # folds of the penalty search, thinning, time points without a neural response
TRAIN_PAIRS = 2 * 52 // 3


def stream_deposit(chunk=64 * 2**20):
    """The deposited HDF5 file, streamed into memory in large ranges (Zenodo limits the number of requests)."""
    head = requests.head(DEPOSIT, timeout=60)
    head.raise_for_status()
    size = int(head.headers["content-length"])
    buffer = bytearray(size)

    def fetch(first):
        for attempt in range(6):
            try:
                reply = requests.get(DEPOSIT, headers={"Range": f"bytes={first}-{min(first + chunk, size) - 1}"},
                                     timeout=300)
                if reply.status_code == 206:
                    buffer[first:first + len(reply.content)] = reply.content
                    return
                problem = f"status {reply.status_code}"
            except requests.RequestException as error:
                problem = repr(error)
            time.sleep(15 * (attempt + 1))
        raise RuntimeError(f"could not stream bytes from {first}: {problem}")

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(fetch, range(0, size, chunk)))
    return h5py.File(io.BytesIO(buffer), "r")


def principal_components(deposit, names, n_components=10):
    """PCA of the neurons by time matrix of all experiments joined, each neuron's mean removed, as reduce_dim_pca.

    Returns the share of the variance per component, the scores per experiment, and the number of neurons."""
    neurons = sorted(deposit[names[0]]["Neuron responses"])
    second, first, n = 0, 0, 0
    for name in names:
        group = deposit[name]["Neuron responses"]
        a = np.stack([group[k][()] for k in neurons]).astype(np.float64)
        second, first, n = second + a @ a.T, first + a.sum(1), n + a.shape[1]
    mean = first / n
    variance, vectors = np.linalg.eigh(second / n - np.outer(mean, mean))
    vectors = vectors[:, ::-1][:, :n_components]
    scores = {}
    for name in names:
        group = deposit[name]["Neuron responses"]
        a = np.stack([group[k][()] for k in neurons]).astype(np.float64)
        scores[name] = (a.T - mean) @ vectors
    return variance[::-1] / variance.sum(), scores, len(neurons)


def fit_ridge_logistic(x, y, gram, cs, tolerance=1e-4, max_iter=200):
    """Weights (last one the intercept) for each penalty in `cs`: minimum of |w|^2 / 2 + C sum(log loss).

    `x` has a last column of ones and `gram` is x'x. Each step solves with the bound gram / 4 on the curvature. A fit
    stops when a step changes the scores x @ w by less than `tolerance`, root mean square over the samples."""
    ridge = np.r_[np.ones(x.shape[1] - 1), 0]
    w, out = np.zeros(x.shape[1]), []
    for c in cs:
        factor = cho_factor(gram / 4 + np.diag(ridge / c + 1e-9))
        for _ in range(max_iter):
            miss = y - 1 / (1 + np.exp(-(x @ w.astype(x.dtype))))
            step = cho_solve(factor, (miss @ x).astype(float) - ridge * w / c)
            w = w + step
            if step @ gram @ step < tolerance**2 * y.size:
                break
        out.append(w.copy())
    return np.array(out)


def samples(experiment, n_consecutive):
    """Every fifth sample of one experiment (time by features): `n_consecutive` time points of each feature."""
    n = experiment.shape[0] - n_consecutive
    windows = np.lib.stride_tricks.sliding_window_view(experiment, n_consecutive, axis=0)[:n:THIN]
    return windows.reshape(windows.shape[0], -1)


def auc(y, score):
    n1 = y.sum()
    return (rankdata(score)[y > 0].sum() - n1 * (n1 + 1) / 2) / (n1 * (y.size - n1))


_X = {}


def _split(order):
    """Test AUC of one random split of the 52 yoked pairs, and the penalty chosen."""
    plaid, replay = _X["plaid"], _X["replay"]
    train, test = order[:TRAIN_PAIRS], order[TRAIN_PAIRS:]
    # Five folds, each holding the same share of consecutive samples of both classes (scikit-learn's default).
    kinds = [np.concatenate([part[i] for i in train]) for part in (plaid, replay)]
    x, y, fold = [], [], []
    for value, part in enumerate(kinds):
        x.append(part)
        y.append(np.full(len(part), value, np.float32))
        fold.append(np.repeat(np.arange(N_FOLDS), [len(q) for q in np.array_split(part[:, 0], N_FOLDS)]))
    x, y, fold = np.concatenate(x), np.concatenate(y), np.concatenate(fold)
    grams = [(x[fold == k].T @ x[fold == k]).astype(float) for k in range(N_FOLDS)]
    total = sum(grams)
    accuracy = np.zeros((N_FOLDS, len(CS)))
    for k in range(N_FOLDS):
        inside = fold != k
        w = fit_ridge_logistic(x[inside], y[inside], total - grams[k], CS)
        accuracy[k] = ((x[~inside] @ w.T > 0) == (y[~inside, None] > 0)).mean(0)
    best = CS[int(accuracy.mean(0).argmax())]
    w = fit_ridge_logistic(x, y, total, [best])[0]
    x_test = np.concatenate([part[i] for part in (plaid, replay) for i in test])
    y_test = np.concatenate([np.full(sum(len(part[i]) for i in test), value) for value, part in ((0, plaid), (1, replay))])
    return auc(y_test, x_test @ w), best


def classify(plaid, replay, n_consecutive, seed, n_splits=100, workers=None):
    """Test AUCs over random splits. `plaid[i]` and `replay[i]` are the (time by features) arrays of yoked pair i."""
    parts = [[samples(e, n_consecutive) for e in kind] for kind in (plaid, replay)]
    everything = np.concatenate(parts[0] + parts[1])
    mean, sd = everything.mean(0), everything.std(0)     # training and test samples together, as the code
    for name, kind in zip(("plaid", "replay"), parts):
        _X[name] = [np.c_[(e - mean) / sd, np.ones(len(e))].astype(np.float32) for e in kind]
    rng = np.random.default_rng(seed)
    orders = [rng.permutation(len(plaid)) for _ in range(n_splits)]
    with ProcessPoolExecutor(workers or os.cpu_count(), multiprocessing.get_context("fork")) as pool:
        result = list(pool.map(_split, orders))
    return np.array([r[0] for r in result]), np.array([r[1] for r in result])
