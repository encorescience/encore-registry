"""The paper's distance regressor, trained with mini-batches so that it fits a CPU."""
from __future__ import annotations

import numpy as np

SIZES = (100, 50, 50, 1)


class Net:
    def __init__(self, n_in, rng):
        dims = (n_in,) + SIZES
        self.W = [rng.normal(0, 0.2, (a, b)).astype(np.float32) for a, b in zip(dims[:-1], dims[1:])]
        # PyTorch's default bias, uniform within 1/sqrt(inputs)
        self.b = [rng.uniform(-1, 1, b).astype(np.float32) / np.float32(np.sqrt(a)) for a, b in zip(dims[:-1], dims[1:])]
        self.v = [np.zeros_like(p) for p in self.W + self.b]

    def predict(self, X):
        W, b = self.W, self.b
        h = np.maximum(X @ W[0] + b[0], 0)
        h = np.maximum(h @ W[1] + b[1], 0)
        return (np.tanh(h @ W[2] + b[2]) @ W[3] + b[3])[:, 0]

    def step(self, X, y, m1, m2, lr, momentum=0.3, clip=5.0):
        W, b = self.W, self.b
        a1 = X @ W[0] + b[0]; h1 = np.maximum(a1, 0) * m1
        a2 = h1 @ W[1] + b[1]; h2 = np.maximum(a2, 0) * m2
        h3 = np.tanh(h2 @ W[2] + b[2])
        out = h3 @ W[3] + b[3]
        d4 = (2 / len(y)) * (out - y)
        d3 = (d4 @ W[3].T) * (1 - h3 * h3)
        d2 = (d3 @ W[2].T) * m2 * (a2 > 0)
        d1 = (d2 @ W[1].T) * m1 * (a1 > 0)
        g = [X.T @ d1, h1.T @ d2, h2.T @ d3, h3.T @ d4, d1.sum(0), d2.sum(0), d3.sum(0), d4.sum(0)]
        norm = np.sqrt(sum(float(np.vdot(x, x)) for x in g))
        c = np.float32(min(1.0, clip / (norm + 1e-6)))
        for p, v, x in zip(W + b, self.v, g):
            v *= np.float32(momentum); v += c * x
            p -= np.float32(lr) * v

    def copy(self):
        return [p.copy() for p in self.W + self.b]

    def restore(self, s):
        self.W, self.b = [p.copy() for p in s[:4]], [p.copy() for p in s[4:]]


# --- training and cross-validation --------------------------------------------
#
# What follows the paper's code (LocationRegressor.py, LocationRegressionHelper.py): the network and its initial
# weights, dropout, mean squared error on the distance in pixels, gradient norm clipped at 5, momentum 0.3, inputs
# clipped to -5 to 5, StratifiedKFold(5, shuffle, random_state 622) by zone, a control trained on rows of the input
# shuffled against distance and tested on intact input, and the weights kept from the step with the lowest loss on
# the test fold (`best`). What does not: the code takes up to 20000 steps on the whole training set at a learning rate
# of 0.005 on a GPU. Here a fit takes STEPS steps on random batches of BATCH bins, the learning rate falling along a
# cosine from LR. The gradient is clipped in nearly every step, so the length of a step is set by the learning rate.
# The notebook compares the two on whole-set training.

STEPS, STEPS_CONTROL, BATCH, LR, FLOOR, EVERY = 4500, 1500, 512, 0.09, 0.02, 200
POOL = 200_000
PX2CM = 0.169
_pools = {}


def _masks():
    """Dropout masks (rate 0.2), drawn once per process from a fixed seed and reused at random offsets."""
    if not _pools:
        rng = np.random.default_rng(0)
        _pools["m"] = [((rng.random((POOL, k), dtype=np.float32) < 0.8) / np.float32(0.8)).astype(np.float32) for k in (100, 50)]
    return _pools["m"]


def train(X, y, rng, steps=STEPS, watch=None):
    """One network; y in px. `watch` (X, y): return the weights with the lowest loss there, and the last ones."""
    m1, m2 = _masks()
    net, n, y = Net(X.shape[1], rng), len(X), y[:, None]
    idx, off = rng.integers(0, n, (steps, BATCH)), rng.integers(0, POOL - BATCH, (steps, 2))
    low, keep = np.inf, None
    for s in range(steps):
        i, (a, b) = idx[s], off[s]
        lr = LR * (0.5 * (1 + np.cos(np.pi * s / steps)) * (1 - FLOOR) + FLOOR)
        net.step(X[i], y[i], m1[a:a + BATCH], m2[b:b + BATCH], lr)
        if watch is not None and (s + 1) % EVERY == 0:
            loss = float(((net.predict(watch[0]) - watch[1]) ** 2).mean())
            if loss < low:
                low, keep = loss, net.copy()
    last = net.copy()
    if keep is not None:
        net.restore(keep)
    return net, last


def make_folds(strata, kind="shuffled", k=5):
    """`shuffled`: the code's stratified folds of single bins. `blocks`: k contiguous blocks of the session."""
    from sklearn.model_selection import StratifiedKFold
    n = len(strata)
    if kind == "blocks":
        return [(np.setdiff1d(np.arange(n), b), b) for b in np.array_split(np.arange(n), k)]
    return list(StratifiedKFold(k, shuffle=True, random_state=622).split(np.zeros(n), strata))


def cross_validate(job: dict) -> dict:
    """One session: X, dist (cm), strata, seed; optional `control` (default True), `folds`, `repeats` (permutation
    importance), `zone` (importance by zone as well), `n_folds` (score only the first folds; the other bins stay NaN).
    Returns held-out predictions in cm."""
    X = np.clip(job["X"], -5, 5).astype(np.float32)
    y = (job["dist"] / PX2CM).astype(np.float32)
    n, nu, rep = len(y), X.shape[1], job.get("repeats", 0)
    rng = np.random.default_rng(job["seed"])
    out = {"pred": np.full(n, np.nan), "last": np.full(n, np.nan)}
    if job.get("control", True):
        out["fake"] = np.full(n, np.nan)
    err = np.zeros((nu, 4))                                    # summed |error| after shuffling: all, N, F, E bins
    for tr, te in make_folds(job["strata"], job.get("folds", "shuffled"))[: job.get("n_folds", 5)]:
        Xe, ye = X[te], y[te]
        net, last = train(X[tr], y[tr], rng, watch=(Xe, ye))
        out["pred"][te] = net.predict(Xe) * PX2CM
        if rep:
            W, b = net.W, net.b
            a0 = Xe @ W[0] + b[0]
            z = job["zone"][te]
            for u in range(nu):
                for _ in range(rep):
                    # the unit's values shuffled over the whole session, then the test rows taken (code)
                    new = X[rng.choice(n, len(te), replace=False), u]
                    h = np.maximum(a0 + np.outer(new - Xe[:, u], W[0][u]), 0)
                    h = np.maximum(h @ W[1] + b[1], 0)
                    e = np.abs((np.tanh(h @ W[2] + b[2]) @ W[3] + b[3])[:, 0] - ye) * PX2CM
                    err[u] += np.r_[e.sum(), np.bincount(z, e, 3)] / rep
        net.restore(last)
        out["last"][te] = net.predict(Xe) * PX2CM
        if "fake" in out:
            fake, _ = train(X[tr][rng.permutation(len(tr))], y[tr], rng, STEPS_CONTROL)
            out["fake"][te] = fake.predict(Xe) * PX2CM
    if rep:
        done = ~np.isnan(out["pred"])
        e0, z = np.abs(out["pred"] - job["dist"])[done], job["zone"][done]
        count = np.r_[done.sum(), np.bincount(z, minlength=3)]
        out["importance"] = (err - np.r_[e0.sum(), np.bincount(z, e0, 3)]) / count
    return out


def run_all(jobs: list[dict], workers: int = 4) -> list[dict]:
    """cross_validate over jobs in parallel. Set OPENBLAS_NUM_THREADS=1 before numpy is imported."""
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(cross_validate, jobs))


def mae(result: dict, dist, mask=None, key="pred") -> float:
    """Mean absolute error (cm) over the bins that were held out, or those of them in `mask`."""
    ok = ~np.isnan(result[key])
    if mask is not None:
        ok &= mask
    return float(np.abs(result[key][ok] - dist[ok]).mean()) if ok.any() else np.nan
