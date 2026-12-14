"""Loading and measures for CRCNS cai-3 (Theis et al. 2016, Neuron 90:471).

Data
----
cai-3 holds one zip, ``cai-3/live/data.zip``, with one MATLAB file per dataset
(``data/data.<d>.train.preprocessed.mat``, d = 1..5). Each holds a cell array
of recordings with ``calcium``, ``spikes`` (binned, uint16), ``spike_times``
(ms), ``fps`` and, for datasets 3 and 5, ``cell_num``. The zip is read in
place over HTTP range requests (docs/archives/crcns.md); nothing is written to
disk.

Method
------
The paper's own code (c2s, github.com/lucastheis/c2s at commit 9f12398a33a1)
needs the C++ library cmt, which does not build here, so the supervised models
are re-implemented in numpy following the paper's Methods and c2s:

- Inputs (c2s ``train``, cited in the claims file header): windows of
  ``ceil(1000 ms * fps) = 101`` bins of the calcium trace, the output being the
  spike count of the window's centre bin (index 50); PCA keeping 95% of the
  variance (``var_explained=95``), whitened (cmt's PCATransform whitens).
- STM (Methods, "Supervised learning"): lambda(x) = sum_k exp(sum_m
  beta_km (u_m'x)^2 + w_k'x + b_k), K = 3, M = 2, Poisson log-likelihood,
  L-BFGS (c2s defaults ``max_iter=3000``, ``threshold=1e-9``; the notebook
  passes fewer iterations, for time, and shows the effect), four models
  from random starts with predictions averaged geometrically (Methods;
  c2s-leave-one-out.py ``num_models=4``, ``keep_all=1``). Predictions are
  capped at 1000 spikes/s and padded with their mean at the trace's ends
  (c2s ``predict``).
- LNP: lambda(x) = exp(w'x + b) (Methods), one fit (convex).
- ML-NN: lambda(x) = exp(w3'g(W2 g(W1 x + b1) + b2) + b3), g = max(0, .),
  hidden sizes (10, 5) or (5, 3) (Methods), four random starts averaged
  geometrically.
- Random initial values are a standard choice (small Gaussian weights, bias
  at the log mean rate); the paper and c2s do not give them (cmt's own
  defaults are not readable without the library).
- Evaluation (c2s ``evaluate``): predictions and spikes summed in
  non-overlapping groups of ``factor`` 10 ms bins (c2s ``downsample``);
  Pearson correlation per trace; information gain per trace in bits/s after
  a monotonic piecewise linear f (10 support points at percentiles, penalty
  5e-8, SLSQP) fitted over all traces of the evaluated set, baseline rate the
  mean rate over those traces; AUC per trace with a bin of n spikes counted n
  times (ties counted one half, the Mann-Whitney convention).
"""

import io
import zipfile

import fsspec
import numpy as np
import scipy.io as sio
from scipy.interpolate import interp1d
from scipy.optimize import minimize
from scipy.stats import poisson

URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/cai-3/live/data.zip"
DATASETS = (1, 2, 3, 4, 5)


def open_zip():
    return zipfile.ZipFile(fsspec.open(URL, block_size=2**20).open())


def load(datasets=DATASETS, zf=None):
    """Return {d: [recording dicts]} for the given datasets.

    Each recording: calcium (float64), spikes (int64), spike_times (ms),
    fps, cell (cell_num where the file has it, else the recording's index:
    one recording per cell, as c2s-leave-one-out.py assumes).
    """
    zf = zf or open_zip()
    out = {}
    for d in datasets:
        m = sio.loadmat(io.BytesIO(zf.read(f"data/data.{d}.train.preprocessed.mat")),
                        squeeze_me=True, struct_as_record=False)
        recs = []
        for i, e in enumerate(np.atleast_1d(m["data"])):
            recs.append(dict(
                calcium=np.ravel(e.calcium).astype(float),
                spikes=np.ravel(e.spikes).astype(np.int64),
                spike_times=np.ravel(e.spike_times).astype(float),
                fps=float(e.fps),
                cell=int(e.cell_num) if hasattr(e, "cell_num") else i,
                has_cell_num=hasattr(e, "cell_num"),
                dataset=d, index=i))
        out[d] = recs
    return out


# ---------------------------------------------------------------- inputs

WINDOW = 101   # int(ceil(1000 ms / 1000 * ~100.0002 Hz) + .5), c2s train
CENTER = 50    # output_mask[1, window_length / 2], c2s train (Python 2 division)


def windows(calcium, w=WINDOW):
    return np.lib.stride_tricks.sliding_window_view(calcium, w)


class PCA:
    """Mean-centred, whitened PCA keeping var_explained percent of variance."""

    def __init__(self, recs, var_explained=95.0):
        n, s, ss = 0, np.zeros(WINDOW), np.zeros((WINDOW, WINDOW))
        for r in recs:
            X = windows(r["calcium"])
            n += len(X)
            s += X.sum(0)
            ss += X.T @ X
        self.mean = s / n
        C = ss / n - np.outer(self.mean, self.mean)
        ev, V = np.linalg.eigh(C)
        ev, V = ev[::-1], V[:, ::-1]
        k = int(np.searchsorted(np.cumsum(ev) / ev.sum(), var_explained / 100.0) + 1)
        self.dim = k
        self.W = V[:, :k] / np.sqrt(ev[:k])

    def __call__(self, calcium):
        return (windows(calcium) - self.mean) @ self.W


def design(recs, pca):
    X = np.vstack([pca(r["calcium"]) for r in recs])
    y = np.concatenate([r["spikes"][CENTER:len(r["spikes"]) - WINDOW + 1 + CENTER] for r in recs])
    return X, y.astype(float)


# ---------------------------------------------------------------- models

def _lbfgs(f, x0, max_iter):
    return minimize(f, x0, jac=True, method="L-BFGS-B",
                    options=dict(maxiter=max_iter, ftol=1e-9, gtol=1e-6, maxcor=20)).x


class STM:
    def __init__(self, K=3, M=2):
        self.K, self.M = K, M

    def _unpack(self, p, d):
        K, M = self.K, self.M
        i = 0
        b = p[i:i + K]; i += K
        W = p[i:i + d * K].reshape(d, K); i += d * K
        U = p[i:i + d * M].reshape(d, M); i += d * M
        B = p[i:i + K * M].reshape(K, M)
        return b, W, U, B

    def _z(self, p, X):
        b, W, U, B = self._unpack(p, X.shape[1])
        S = X @ U
        return b + X @ W + (S * S) @ B.T, S

    def fit(self, X, y, rng, max_iter=3000):
        d, K, M = X.shape[1], self.K, self.M
        W0 = rng.normal(0, 0.01, (d, K))
        b0 = np.full(K, np.log(max(y.mean(), 1e-6) / K))
        p0 = np.concatenate([b0, W0.ravel(), rng.normal(0, 0.01, d * M), rng.normal(0, 0.01, K * M)])

        def f(p):
            b, W, U, B = self._unpack(p, d)
            P = X @ np.hstack([W, U])          # linear and quadratic feature responses at once
            S = P[:, K:]
            S2 = S * S
            Z = np.minimum(b + P[:, :K] + S2 @ B.T, 30.0)
            E = np.exp(Z)
            lam = E.sum(1) + 1e-12
            nll = np.mean(lam - y * np.log(lam))
            G = ((1.0 - y / lam)[:, None] * E) / len(y)
            gWU = X.T @ np.hstack([G, 2.0 * S * (G @ B)])
            return nll, np.concatenate([G.sum(0), gWU[:, :K].ravel(), gWU[:, K:].ravel(),
                                        (G.T @ S2).ravel()])

        self.p = _lbfgs(f, p0, max_iter)
        return self

    def predict(self, X):
        Z, _ = self._z(self.p, X)
        return np.exp(np.minimum(Z, 30.0)).sum(1)


class LNP:
    def fit(self, X, y, rng=None, max_iter=3000):
        d = X.shape[1]
        p0 = np.concatenate([[np.log(max(y.mean(), 1e-6))], np.zeros(d)])

        def f(p):
            z = np.minimum(p[0] + X @ p[1:], 30.0)
            lam = np.exp(z)
            g = (lam - y) / len(y)
            return np.mean(lam - y * z), np.concatenate([[g.sum()], X.T @ g])

        self.p = _lbfgs(f, p0, max_iter)
        return self

    def predict(self, X):
        return np.exp(np.minimum(self.p[0] + X @ self.p[1:], 30.0))


class MLNN:
    def __init__(self, h1=10, h2=5):
        self.h1, self.h2 = h1, h2

    def _unpack(self, p, d):
        h1, h2 = self.h1, self.h2
        shapes = [(d, h1), (h1,), (h1, h2), (h2,), (h2,), (1,)]
        out, i = [], 0
        for s in shapes:
            n = int(np.prod(s))
            out.append(p[i:i + n].reshape(s)); i += n
        return out

    def fit(self, X, y, rng, max_iter=3000):
        d, h1, h2 = X.shape[1], self.h1, self.h2
        mu = max(y.mean(), 1e-6)
        p0 = np.concatenate([rng.normal(0, 1 / np.sqrt(d), d * h1), np.zeros(h1),
                             rng.normal(0, 1 / np.sqrt(h1), h1 * h2), np.zeros(h2),
                             rng.normal(0, 0.01, h2), [np.log(mu)]])

        def f(p):
            W1, b1, W2, b2, w3, b3 = self._unpack(p, d)
            A1 = X @ W1 + b1; H1 = np.maximum(A1, 0)
            A2 = H1 @ W2 + b2; H2 = np.maximum(A2, 0)
            z = np.minimum(H2 @ w3 + b3[0], 30.0)
            lam = np.exp(z)
            nll = np.mean(lam - y * z)
            g = (lam - y) / len(y)
            gw3 = H2.T @ g; gb3 = g.sum()
            d2 = np.outer(g, w3) * (A2 > 0)
            gW2 = H1.T @ d2; gb2 = d2.sum(0)
            d1 = (d2 @ W2.T) * (A1 > 0)
            gW1 = X.T @ d1; gb1 = d1.sum(0)
            return nll, np.concatenate([gW1.ravel(), gb1, gW2.ravel(), gb2, gw3, [gb3]])

        self.p = _lbfgs(f, p0, max_iter)
        return self

    def predict(self, X):
        W1, b1, W2, b2, w3, b3 = self._unpack(self.p, X.shape[1])
        H = np.maximum(np.maximum(X @ W1 + b1, 0) @ W2 + b2, 0)
        return np.exp(np.minimum(H @ w3 + b3[0], 30.0))


def make_model(kind, **kw):
    return {"stm": STM, "lnp": LNP, "nn": MLNN}[kind](**kw)


def train_predict(train, test, kind="stm", rng=None, num_models=4, max_iter=3000,
                  var_explained=95.0, **kw):
    """Train on recordings ``train``; return one prediction per test recording
    (100 Hz, same length as its calcium), as c2s train + predict do."""
    pca = PCA(train, var_explained)
    X, y = design(train, pca)
    n = 1 if kind == "lnp" else num_models
    models = [make_model(kind, **kw).fit(X, y, rng, max_iter) for _ in range(n)]
    out = []
    for r in test:
        Xt = pca(r["calcium"])
        max_spikes = 1000.0 / r["fps"]
        preds = [np.minimum(m.predict(Xt), max_spikes) for m in models]
        g = np.exp(np.mean(np.log(np.maximum(preds, 1e-300)), 0))
        avg = g.mean()
        out.append(np.concatenate([np.full(CENTER, avg), g,
                                   np.full(len(r["calcium"]) - len(g) - CENTER, avg)]))
    return out


def leave_one_cell_out(recs, kind="stm", rng=None, **kw):
    """c2s-leave-one-out.py: hold out all recordings of a cell together."""
    preds = [None] * len(recs)
    for c in sorted({r["cell"] for r in recs}):
        test = [i for i, r in enumerate(recs) if r["cell"] == c]
        train = [r for r in recs if r["cell"] != c]
        for i, p in zip(test, train_predict(train, [recs[i] for i in test], kind, rng, **kw)):
            preds[i] = p
    return preds


# ---------------------------------------------------------------- evaluation

def downsample(x, factor):
    """c2s downsample: sums of non-overlapping groups of ``factor`` bins."""
    x = np.asarray(x, float).ravel()
    if factor < 2:
        return x
    return np.convolve(x, np.ones(factor), "valid")[::factor]


def correlation(preds, recs, factor=4):
    return np.array([np.corrcoef(downsample(p, factor), downsample(r["spikes"], factor))[0, 1]
                     for p, r in zip(preds, recs)])


def auc(preds, recs, factor=4):
    out = []
    for p, r in zip(preds, recs):
        x = downsample(p, factor)
        k = np.rint(downsample(r["spikes"], factor)).astype(int)
        neg = k == 0
        n_pos, n_neg = k.sum(), neg.sum()
        # Mann-Whitney with positive bins weighted by their spike count: compare each
        # spike's prediction with every empty bin's prediction, ties one half.
        xs = np.sort(x[neg])
        lo = np.searchsorted(xs, x, "left")
        hi = np.searchsorted(xs, x, "right")
        wins = (lo + 0.5 * (hi - lo)) * k
        out.append(wins.sum() / (n_pos * n_neg))
    return np.array(out)


def optimize_predictions(predictions, spikes, num_support=10, regularize=5e-8):
    """c2s optimize_predictions: monotonic piecewise linear f maximising Poisson likelihood."""
    predictions = np.array(predictions, float)
    predictions[predictions < 0] = 0.0
    predictions[np.isnan(predictions)] = 0.0
    F = predictions[predictions > (predictions.max() - predictions.min()) / 100.0]
    x = list(np.percentile(F, list(range(0, 101, num_support))[1:-1]))
    x = np.asarray([0.0] + x + [F.max()])
    for i in range(len(x) - 1):
        if x[i + 1] - x[i] < 1e-6:
            x[i + 1] = x[i] + 1e-6

    def objf(yv):
        lam = interp1d(x, yv)(predictions) + 1e-16
        K = np.mean(lam - spikes * np.log(lam))
        z = (x[2:] - x[:-2]) / 2.0
        return K + regularize * np.sum(np.square(np.diff(np.diff(yv) / np.diff(x)) / z))

    cons = [{"type": "ineq", "fun": (lambda yv, i=i: yv[i] - yv[i - 1])} for i in range(1, x.size)]
    cons.append({"type": "ineq", "fun": lambda yv: yv[0]})
    with np.errstate(invalid="ignore"):
        res = minimize(objf, x + 1e-6, method="SLSQP", tol=1e-9, constraints=cons)
    return interp1d(x, res.x, bounds_error=False, fill_value=res.x[-1])


def information_gain(preds, recs, factor=4):
    """c2s evaluate(method='info'): per-trace information gain and marginal
    entropy in bits/s, f fitted over all traces given, baseline the mean rate."""
    sp = [downsample(r["spikes"], factor) for r in recs]
    pr = [downsample(p, factor) for p in preds]
    f = optimize_predictions(np.concatenate(pr), np.concatenate(sp))
    rate = np.mean(np.concatenate([s * r["fps"] for s, r in zip(sp, recs)]))
    conv = 1.0 / factor / np.log(2.0)
    ig, H = [], []
    for s, p, r in zip(sp, pr, recs):
        ll = np.mean(poisson.logpmf(s, f(np.maximum(p, 0)) + 1e-16)) * r["fps"] * conv
        h = -np.mean(poisson.logpmf(s, rate / r["fps"])) * r["fps"] * conv
        ig.append(ll + h)
        H.append(h)
    return np.array(ig), np.array(H)


def loftus_masson_sem(M):
    """Standard errors for a repeated-measures design (Franz & Loftus 2012,
    generalized Loftus & Masson): M is traces x conditions; returns one SEM per
    condition from the subject-by-condition interaction mean square."""
    M = np.asarray(M, float)
    n, c = M.shape
    resid = M - M.mean(1, keepdims=True) - M.mean(0) + M.mean()
    ms = (resid ** 2).sum() / ((n - 1) * (c - 1))
    return np.full(c, np.sqrt(ms / n))


# ---------------------------------------------------------------- running folds in parallel

DATA = {}   # {dataset: recordings}, set by the notebook before run_tasks forks its workers


def _fold_task(task):
    """One leave-one-cell-out fold: (datasets_train, cells_excluded, test_ids, kind, kw, seed).

    ``train`` is a list of (dataset, cell) pairs left out of training or None; the
    generator is seeded with the given seed (the claim's seed plus the fold's number,
    docs/protocol.md, "Take every random seed from the claim")."""
    import time
    t0 = time.time()
    train_sets, exclude, test_ids, kind, kw, seed, n_train_cells = task
    train = [r for d in train_sets for r in DATA[d] if (d, r["cell"]) not in exclude]
    if n_train_cells is not None:
        train = [r for r in train if r["cell"] in n_train_cells]
    test = [DATA[d][i] for d, i in test_ids]
    preds = train_predict(train, test, kind, np.random.default_rng(seed), **kw)
    return test_ids, preds, time.time() - t0, int(sum(r["spikes"].sum() for r in train))


def run_tasks(tasks, workers=4):
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    # largest training sets first, so that no long fold starts last; results keep the tasks' order
    size = [sum(len(r["calcium"]) for d in t[0] for r in DATA[d] if (d, r["cell"]) not in t[1]) for t in tasks]
    order = sorted(range(len(tasks)), key=lambda i: -size[i])
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        done = list(ex.map(_fold_task, [tasks[i] for i in order]))
    out = [None] * len(tasks)
    for i, r in zip(order, done):
        out[i] = r
    return out


def loo_tasks(d, kind, seed, **kw):
    """Tasks of a leave-one-cell-out run on dataset d, fold i seeded with seed + i."""
    cells = sorted({r["cell"] for r in DATA[d]})
    return [([d], {(d, c)}, [(d, i) for i, r in enumerate(DATA[d]) if r["cell"] == c],
             kind, kw, seed + j, None) for j, c in enumerate(cells)]


def geometric_average(starts, n):
    """Combine the predictions of separately trained starts for one recording of n bins as
    train_predict combines its num_models (geometric mean, padded with its mean), so that the
    starts of one training can run as parallel tasks of one model each."""
    L = n - WINDOW + 1
    g = np.exp(np.mean([np.log(np.maximum(p[CENTER:CENTER + L], 1e-300)) for p in starts], 0))
    avg = g.mean()
    return np.concatenate([np.full(CENTER, avg), g, np.full(n - L - CENTER, avg)])


def collect(results, d):
    preds = [None] * len(DATA[d])
    for test_ids, p, _, _ in results:
        for (dd, i), q in zip(test_ids, p):
            if dd == d:
                preds[i] = q
    return preds
