"""The bout-probability networks of Anderson et al. (2025), and their receptive fields.

The network, its loss, its optimizer and its data are those of shared method N of claims/anderson-2025.yaml (Methods,
Network model and training; model_defs.py, trainers.py, utility.py and fit_models.py of github.com/haesemeyer/plaid_pub
at commit 5622720eeef34532c281a56894f0ddc2d6a4b685): one linear convolutional layer of 20 units as long as the input,
without bias, two dense layers of 64 swish units, dropout of 0.5 after each, one linear output; binary cross-entropy
on logits; an L2 penalty of 1e-5 on the three kernels; Adam at 1e-3 with the defaults of Keras; Glorot uniform
kernels and zero biases, as Keras makes them.

The paper used TensorFlow. The training step is written out here in numba, as 150 fits of 100 epochs would not finish
on the runner with TensorFlow. A convolution as long as its input is a matrix product, so the network is a perceptron
on the flattened input. `gradient_check` compares the written-out gradients with finite differences.

Set OPENBLAS_NUM_THREADS=1 before importing numpy: the fits run in parallel processes. The notebooks also fix the
instruction set of OpenBLAS and numba (Haswell, AVX2). That is not enough to give the same fits on every machine. With
fastmath the compiler replaces divisions and square roots by the processor's approximate instructions (vrcpps, vrsqrtps)
and one correction step, and manufacturers implement those differently. That is the likely reason why two runs of the
same code on different runners agree to every printed digit after 10 epochs and differ in the second or third digit of
some coefficients after 100. It was not tested on two processors side by side. `approximate_instructions` shows them. Leaving `arcp` and `afn` out of the fastmath flags would remove them at no cost in
time. It would also change every number, so it was not done after the verification rounds and is left to a new attempt.
"""

import os
from concurrent.futures import ProcessPoolExecutor

import numba
import numpy as np
import scipy.linalg  # noqa: F401  (numba's matrix products use its BLAS)

N_CONV, N_DENSE = 20, 64
BIN = 10                                   # 250 to 25 Hz (shared method N)
TRAIN_FRACTION, QUARTERS = 0.8, 4


# --- data -----------------------------------------------------------------------------------------------------------

def bin_mean(a):
    n = a.size // BIN * BIN
    return a[:n].reshape(-1, BIN).mean(1)


def bin_max(a):
    n = a.size // BIN * BIN
    return a[:n].reshape(-1, BIN).max(1)


def build_series(temperatures, starts, stops, rotate_seconds=None, drop=None):
    """The concatenated 25 Hz series of a set of experiments, as Data_BoutProbability.

    `temperatures` is one trace per fish at 250 Hz over the phase, `starts` and `stops` the bouts' frames in it.
    `rotate_seconds` rotates each fish's bout starts (the control; Methods, a third of the 20 min period).
    `drop` lists, per fish, the (start, stop) frames to remove from the data (the second reading of the edge rule).
    """
    train, temp, out, ends = [], [], [], []
    for i, trace in enumerate(temperatures):
        s, e = np.zeros(trace.size, np.float32), np.zeros(trace.size, np.float32)
        s[starts[i]] = 1
        e[stops[i][stops[i] < trace.size]] = 1
        if drop is not None:
            keep = np.ones(trace.size, bool)
            for a, b in drop[i]:
                keep[a:b + 1] = False
            trace, s, e = trace[keep], s[keep], e[keep]
        if rotate_seconds:
            s = np.roll(s, int(rotate_seconds * 250))
        is_train = np.zeros(trace.size, np.float32)
        quarter = trace.size // QUARTERS
        for q in range(QUARTERS):
            is_train[quarter * q:quarter * q + int(quarter * TRAIN_FRACTION)] = 1
        train.append(is_train), temp.append(trace), out.append(s), ends.append(e)
    return {"train": bin_max(np.concatenate(train)) > 0, "temp": bin_mean(np.concatenate(temp).astype(np.float64)),
            "start": bin_max(np.concatenate(out)), "end": bin_max(np.concatenate(ends))}


def standards(series_list):
    """Mean and SD of the inputs over all experiments, Plaid and Replay together."""
    temp = np.concatenate([s["temp"] for s in series_list])
    end = np.concatenate([s["end"] for s in series_list]).astype(np.float64)
    return {"temp": (temp.mean(), temp.std()), "end": (end.mean(), end.std())}


def standardize(series, std, part=None):
    """Inputs as an (n frames, 2) array and the output, for the training or test frames or all of them."""
    keep = {None: slice(None), "train": series["train"], "test": ~series["train"]}[part]
    x = np.c_[(series["temp"][keep] - std["temp"][0]) / std["temp"][1],
              (series["end"][keep] - std["end"][0]) / std["end"][1]].astype(np.float32)
    return np.ascontiguousarray(x), series["start"][keep].astype(np.float32)


# --- network --------------------------------------------------------------------------------------------------------

def initial_weights(history, rng):
    def glorot(fan_in, fan_out, shape):
        limit = np.sqrt(6 / (fan_in + fan_out))
        return rng.uniform(-limit, limit, shape).astype(np.float32)
    return [glorot(history * 2, history * N_CONV, (history * 2, N_CONV)),
            glorot(N_CONV, N_DENSE, (N_CONV, N_DENSE)), np.zeros((1, N_DENSE), np.float32),
            glorot(N_DENSE, N_DENSE, (N_DENSE, N_DENSE)), np.zeros((1, N_DENSE), np.float32),
            glorot(N_DENSE, 1, (N_DENSE, 1)), np.zeros((1, 1), np.float32)]


JIT = dict(fastmath=True, error_model="numpy", cache=True)
F = np.float32


@numba.njit(cache=True)
def _next(state, words):
    """Fill `words` with random bits (xoshiro256+ on eight lanes)."""
    for i in range(0, words.size, 8):
        for k in range(8):
            a, b, c, d = state[0, k], state[1, k], state[2, k], state[3, k]
            words[i + k] = a + d
            t = b << np.uint64(17)
            c ^= a
            d ^= b
            b ^= c
            a ^= d
            state[0, k], state[1, k], state[2, k] = a, b, c ^ t
            state[3, k] = (d << np.uint64(45)) | (d >> np.uint64(19))


# The eight dropout factors, 0 or 2, that each value of a random byte stands for.
_FACTORS = (2 * ((np.arange(256)[:, None] >> np.arange(8)) & 1)).astype(np.float32)


@numba.njit(**JIT)
def _mask(mask, words, factors):
    """Dropout at 0.5: each entry is 0 or 2 with equal probability, one random bit each."""
    flat, w = mask.ravel(), words.view(np.uint8)
    for i in range(flat.size // 8):
        f = factors[w[i]]
        for j in range(8):
            flat[8 * i + j] = f[j]


@numba.njit(**JIT)
def _logistic(z, out, bits, power):
    """out = 1 / (1 + exp(-z)), with a polynomial exp the compiler can vectorize (error below 1e-6)."""
    for j in range(z.size):
        v = min(max(-z[j], F(-80)), F(80))
        n = np.floor(v * F(1.44269504) + F(0.5))
        r = v - n * F(0.693359375) + n * F(2.12194440e-4)
        bits[j] = (np.int32(n) + 127) << 23
        out[j] = ((((((F(1.9875691500e-4) * r + F(1.3981999507e-3)) * r + F(8.3334519073e-3)) * r
                     + F(4.1665795894e-2)) * r + F(1.6666665459e-1)) * r + F(5.0000001201e-1)) * r * r + r + F(1))
    for j in range(z.size):
        out[j] = F(1) / (F(1) + out[j] * power[j])


@numba.njit(**JIT)
def _activate(z, bias, mask, act, slope, s, bits):
    """act = mask * swish(z + bias) and slope = mask * swish'(z + bias), in blocks that stay in the cache."""
    for i in range(z.shape[0]):
        row = z[i]
        for j in range(row.size):
            row[j] += bias[j]
    fz, fm, fa, fg = z.ravel(), mask.ravel(), act.ravel(), slope.ravel()
    power, n = bits.view(F), s.size
    for first in range(0, fz.size, n):
        v, m, a, g = fz[first:first + n], fm[first:first + n], fa[first:first + n], fg[first:first + n]
        _logistic(v, s, bits, power)
        for j in range(n):
            u = v[j] * s[j]
            a[j] = m[j] * u
            g[j] = m[j] * (s[j] + u * (F(1) - s[j]))


@numba.njit(**JIT)
def _multiply(a, b):
    x, y = a.ravel(), b.ravel()
    for i in range(x.size):
        x[i] *= y[i]


@numba.njit(**JIT)
def _column_sums(a, out):
    out[:] = 0
    total = out[0]
    for i in range(a.shape[0]):
        row = a[i]
        for j in range(row.size):
            total[j] += row[j]


@numba.njit(**JIT)
def _adam(w, g, m, v, rate, decay):
    w, g, m, v = w.ravel(), g.ravel(), m.ravel(), v.ravel()
    for i in range(w.size):
        d = g[i] + decay * w[i]
        m[i] = F(0.9) * m[i] + F(0.1) * d
        v[i] = F(0.999) * v[i] + F(0.001) * d * d
        w[i] -= rate * m[i] / (np.sqrt(v[i]) + F(1e-7))


@numba.njit(**JIT)
def _train(x, y, order, history, batch, W, B1, C1, B2, C2, O, OB, moments, step, l2, state, grads, update, factors):
    """One pass over `order`, the shuffled output frames, in whole batches. `batch` is a multiple of 32."""
    xb = np.empty((batch, 2 * history), F)
    h0, k0, d0 = np.empty((batch, N_CONV), F), np.ones((batch, N_CONV), F), np.empty((batch, N_CONV), F)
    z1, h1, g1 = np.empty((batch, N_DENSE), F), np.empty((batch, N_DENSE), F), np.empty((batch, N_DENSE), F)
    z2, h2, g2 = np.empty((batch, N_DENSE), F), np.empty((batch, N_DENSE), F), np.empty((batch, N_DENSE), F)
    k1, k2 = np.ones((batch, N_DENSE), F), np.ones((batch, N_DENSE), F)
    d1, d2 = np.empty((batch, N_DENSE), F), np.empty((batch, N_DENSE), F)
    zo, so, bits = np.empty((batch, 1), F), np.empty((batch, 1), F), np.empty(batch, np.int32)
    words0, words1 = np.empty(batch * N_CONV // 64, np.uint64), np.empty(batch * N_DENSE // 64, np.uint64)
    s_block, b_block = np.empty(16 * N_DENSE, F), np.empty(16 * N_DENSE, np.int32)
    gW, gB1, gC1, gB2, gC2, gO, gOB = grads
    params = (W, B1, C1, B2, C2, O, OB)
    decay = F(2 * l2)
    decays = (decay, decay, F(0), decay, F(0), F(0), F(0))
    flat = x.ravel()
    for b in range(order.size // batch):
        for i in range(batch):
            first = 2 * (order[b * batch + i] - history + 1)
            for j in range(2 * history):
                xb[i, j] = flat[first + j]
        if update:
            _next(state, words0)
            _mask(k0, words0, factors)
            _next(state, words1)
            _mask(k1, words1, factors)
            _next(state, words1)
            _mask(k2, words1, factors)
        np.dot(xb, W, h0)
        _multiply(h0, k0)
        np.dot(h0, B1, z1)
        _activate(z1, C1[0], k1, h1, g1, s_block, b_block)
        np.dot(h1, B2, z2)
        _activate(z2, C2[0], k2, h2, g2, s_block, b_block)
        np.dot(h2, O, zo)
        zo += OB[0, 0]
        _logistic(zo[:, 0].copy(), so.ravel(), bits, bits.view(F))
        for i in range(batch):
            so[i, 0] = (so[i, 0] - y[order[b * batch + i]]) / F(batch)
        np.dot(h2.T, so, gO)
        _column_sums(so, gOB)
        np.dot(so, O.T, d2)
        _multiply(d2, g2)
        np.dot(h1.T, d2, gB2)
        _column_sums(d2, gC2)
        np.dot(d2, B2.T, d1)
        _multiply(d1, g1)
        np.dot(h0.T, d1, gB1)
        _column_sums(d1, gC1)
        np.dot(d1, B1.T, d0)
        _multiply(d0, k0)
        np.dot(xb.T, d0, gW)
        if update:
            step += 1
            rate = F(1e-3 * np.sqrt(1 - 0.999 ** step) / (1 - 0.9 ** step))
            for w, g, mv, c in zip(params, grads, moments, decays):
                _adam(w, g, mv[0], mv[1], rate, c)
    return step


def _states(rng):
    return rng.integers(1, 2**63, (4, 8), dtype=np.uint64)


def train(weights, x, y, history, batch, epochs, l2, rng, checkpoints=()):
    """Train in place. Output frames are all frames with a full history, shuffled anew each epoch; a last partial
    batch is dropped. Returns copies of the weights after each of the `checkpoints`."""
    moments = tuple((np.zeros_like(w), np.zeros_like(w)) for w in weights)
    grads = tuple(np.zeros_like(w) for w in weights)
    state, step, kept = _states(rng), 0, {}
    frames = np.arange(history, y.size, dtype=np.int32)      # _get_data starts at frame `input_steps`
    for epoch in range(1, epochs + 1):
        rng.shuffle(frames)
        step = _train(x, y, frames, history, batch, *weights, moments, step, l2, state, grads, True, _FACTORS)
        if epoch in checkpoints:
            kept[epoch] = [w.copy() for w in weights]
    return kept


def approximate_instructions(flags):
    """How many approximate reciprocals and reciprocal square roots the compiled Adam step holds under fastmath `flags`."""
    step = numba.njit(fastmath=flags, error_model="numpy")(_adam.py_func)
    w = np.ones((8, 8), np.float32)
    step(w, w.copy(), w.copy(), w.copy(), F(1e-3), F(0))
    code = "".join(step.inspect_asm(s) for s in step.signatures)
    return {name: code.count(name) for name in ("vrcpps", "vrsqrtps", "vdivps", "vsqrtps")}


def processor():
    with open("/proc/cpuinfo") as f:
        return next(line.split(":")[1].strip() for line in f if line.startswith("model name"))


def _swish(z):
    s = 1 / (1 + np.exp(-z))
    return z * s, s + z * s * (1 - s)


def predict(weights, x, history, chunk=65536):
    """The network's output (log odds of a bout) at each frame from `history` on, without dropout."""
    W, B1, C1, B2, C2, O, OB = weights
    windows = np.lib.stride_tricks.sliding_window_view(x.ravel(), 2 * history)[::2][1:]
    out = []
    for i in range(0, len(windows), chunk):
        h = _swish(windows[i:i + chunk] @ W @ B1 + C1)[0]
        out.append((_swish(h @ B2 + C2)[0] @ O + OB).ravel())
    return np.concatenate(out)


def receptive_field(weights, x_bar):
    """Gradient of the output with respect to the input at `x_bar`: (history, 2), temperature then bout ends."""
    W, B1, C1, B2, C2, O, _ = [w.astype(np.float64) for w in weights]
    h1, d1 = _swish(x_bar.ravel()[None] @ W @ B1 + C1)
    d2 = _swish(h1 @ B2 + C2)[1]
    return (((((O.T * d2) @ B2.T) * d1) @ B1.T) @ W.T).reshape(-1, 2)


def rank_auc(y, score):
    """Area under the ROC curve, with ties counted as half."""
    from scipy.stats import rankdata
    positive = y > 0.5
    n1 = positive.sum()
    return float((rankdata(score)[positive].sum() - n1 * (n1 + 1) / 2) / (n1 * (y.size - n1)))


def gradient_check(history=25, seed=0):
    """Largest relative difference between the written-out gradients and finite differences of the loss."""
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(400, 2)).astype(np.float32)
    y = (rng.random(400) < 0.3).astype(np.float32)
    weights = initial_weights(history, rng)
    frames = np.arange(history, history + 256, dtype=np.int32)
    grads = tuple(np.zeros_like(w) for w in weights)
    _train(x, y, frames, history, 256, *weights, tuple((w * 0, w * 0) for w in weights), 0, 0.0, _states(rng), grads,
           False, _FACTORS)
    exact = [w.astype(np.float64) for w in weights]

    def loss():
        z = predict(exact, x.astype(np.float64), history)[:256]
        return np.mean(np.logaddexp(0, z) - y[frames] * z)

    worst = 0
    for w, g in zip(exact, grads):
        numeric = np.zeros(min(w.size, 40))
        for i in range(numeric.size):
            old = w.flat[i]
            w.flat[i] = old + 1e-5
            up = loss()
            w.flat[i] = old - 1e-5
            numeric[i] = (up - loss()) / 2e-5
            w.flat[i] = old
        worst = max(worst, np.abs(numeric - g.ravel()[:numeric.size]).max() / np.abs(numeric).max())
    return worst


# --- many fits in parallel ------------------------------------------------------------------------------------------

_DATA = {}


def _fit(job):
    """One network: trained on job['data'], tested on its held-out frames."""
    d = _DATA[job["data"]]
    rng = np.random.default_rng(job["seed"])
    weights = initial_weights(job["history"], rng)
    history, true = job["history"], d["y_test"][job["history"]:]

    def result(w):
        z = predict(w, d["x_test"], history)
        out = {"auc": rank_auc(true, z), "rf": receptive_field(w, d["x_bar"][:2 * history])}
        if job.get("n_fish"):       # every fish has the same number of test frames, in order
            out["fish_auc"] = np.array([rank_auc(a, b) for a, b in zip(np.array_split(true, job["n_fish"]),
                                                                       np.array_split(z, job["n_fish"]))])
        if job.get("calibration"):
            p = 1 / (1 + np.exp(-z.astype(np.float64)))
            bins = np.linspace(0, 1, 200)
            out["n_bin"] = np.histogram(p, bins)[0]
            out["bout_bin"] = np.histogram(p, bins, weights=true)[0]
        return out

    naive = result(weights)
    kept = train(weights, d["x_train"], d["y_train"], history, job["batch"], job["epochs"], job["l2"], rng,
                 job.get("checkpoints", (job["epochs"],)))
    return {**job, "naive": naive["auc"], "fits": {epoch: result(w) for epoch, w in kept.items()}}


def fit_all(data, jobs, workers=None):
    """Run every job (a dict: data, seed, history, batch, epochs, l2, ...) on `data`, a dict of prepared arrays.
    Workers are forked, so that they share the data."""
    import multiprocessing
    _DATA.clear()
    _DATA.update(data)
    with ProcessPoolExecutor(workers or os.cpu_count(), multiprocessing.get_context("fork")) as pool:
        futures = [pool.submit(_fit, job) for job in jobs]
        return [f.result() for f in futures]


def prepare(series, std, history):
    """Training and test arrays of one set of experiments. The average input is filled in by the notebook."""
    x_train, y_train = standardize(series, std, "train")
    x_test, y_test = standardize(series, std, "test")
    return {"x_train": x_train, "y_train": y_train, "x_test": x_test, "y_test": y_test,
            "x_bar": np.zeros(2 * history)}


# --- from fish to the arrays of a fit -------------------------------------------------------------------------------

THIRD = 400                                # s, a third of the 20 min period (Methods; the control's rotation)
EPOCHS, L2, BATCH = 100, 1e-5, 256         # shared method N


def series_of(fish, center, edge="start", excluded="count", burn_in=True, rotate=None):
    """25 Hz series of a list of fish. `edge` is the edge rule of plaid.edge_mask. `excluded` says what becomes of
    the frames of excluded bouts: 'count' keeps them as frames without a bout, 'remove' takes them out."""
    import plaid as pl
    first = pl.BURN_IN if burn_in else 0
    temp, starts, stops, drop = [], [], [], []
    for f in fish:
        kept = pl.select_bouts(f, center, edge, burn_in=burn_in)
        temp.append(f["temp_stim"][first:])
        starts.append(kept["s"] - first)
        stops.append(kept["e"] - first)
        every = pl.select_bouts(f, center, "none", burn_in=burn_in)
        out = ~np.isin(every["s"], kept["s"])
        drop.append(np.c_[every["s"][out], every["e"][out]] - first)
    return build_series(temp, starts, stops, rotate, drop if excluded == "remove" else None)


def make_data(plaid, replay, center, history=25, **rule):
    """Training and test data of the Plaid, Replay and control networks under one reading of the method."""
    series = {"plaid": series_of(plaid, center, **rule), "replay": series_of(replay, center, **rule)}
    std = standards(list(series.values()))
    series["control"] = series_of(plaid, center, rotate=THIRD, **rule)
    data = {k: prepare(s, std, history) for k, s in series.items()}
    # Average input over every frame with a full history, Plaid and Replay together (fit_models.py).
    total, n = np.zeros((history, 2)), 0
    for k in ("plaid", "replay"):
        x = standardize(series[k], std)[0].astype(float)
        size = len(x) - history
        cumulative = np.r_[np.zeros((1, 2)), np.cumsum(x, 0)]
        lag = np.arange(1, history + 1)
        total += cumulative[lag + size] - cumulative[lag]
        n += size
    for d in data.values():
        d["x_bar"] = (total / n).ravel()
    burn_in = rule.get("burn_in", True)
    stimuli = [(bin_mean(f["temp_stim"][75_000 if burn_in else 0:].astype(float)) - std["temp"][0]) / std["temp"][1]
               for f in plaid]
    return data, std, stimuli


def jobs(conditions, n_fits, seed, history=25, epochs=EPOCHS, checkpoints=None, **more):
    """One job per fit. Each fit's generator is seeded with (seed, condition, fit)."""
    code = {"plaid": 0, "replay": 1, "control": 2}
    return [dict(data=c, seed=[seed, code[c], i], history=history, batch=BATCH, epochs=epochs, l2=L2,
                 checkpoints=checkpoints or (epochs,), calibration=True, **more)
            for i in range(n_fits) for c in conditions]


def collect(results, epoch):
    """Per condition: test AUCs, AUCs before training, receptive fields (fits by 25 points) and calibration counts."""
    out = {}
    for c in ("plaid", "replay", "control"):
        fits = [r for r in results if r["data"] == c]
        if fits:
            done = [r["fits"][epoch] for r in fits]
            field = np.stack([d["rf"][-25:] for d in done])
            out[c] = {"auc": np.array([d["auc"] for d in done]), "naive": np.array([r["naive"] for r in fits]),
                      "temperature": field[:, :, 0], "history": field[:, :, 1],
                      "n_bin": np.stack([d["n_bin"] for d in done]), "bout_bin": np.stack([d["bout_bin"] for d in done])}
            if "fish_auc" in done[0]:
                out[c]["fish_auc"] = np.stack([d["fish_auc"] for d in done])
    return out


# --- the measures of the Figure 3 claims ----------------------------------------------------------------------------

TIME = np.round(np.arange(-24, 1) / 25, 2)       # s, the time axis of rf_analysis.py
CORRECTED = 0.05 / 25


def at(t):
    return int(np.argmin(np.abs(TIME - t)))


def grade(full, part=False):
    return "reproduced" if full else "partially_reproduced" if part else "not_reproduced"


def p_by_time(f, field):
    from scipy.stats import ranksums
    return np.array([ranksums(a, b).pvalue for a, b in zip(f["plaid"][field].T, f["replay"][field].T)])


def measure_auc(f):
    m = {c: np.median(f[c]["auc"]) for c in f}
    m["naive"] = np.median(f["plaid"]["naive"])
    floor = max(m["naive"], m.get("control", 0))
    ok = all(abs(m[c] - 0.68) <= 0.068 and m[c] > floor for c in ("plaid", "replay"))
    return grade(ok), "medians " + ", ".join(f"{k} {v:.4f}" for k, v in m.items())


def measure_better(f):
    from scipy.stats import ranksums
    t = ranksums(f["plaid"]["auc"], f["replay"]["auc"])
    ok = np.median(f["plaid"]["auc"]) > np.median(f["replay"]["auc"]) and t.pvalue < 0.05
    return grade(ok), (f"difference of medians {np.median(f['plaid']['auc']) - np.median(f['replay']['auc']):+.4f}, "
                       f"z = {t.statistic:.2f}, p = {t.pvalue:.2g}")


def calibration(f):
    """Mean proportion of bouts per bin of predicted probability, the frames per bin, and the bins both fill."""
    edges = np.linspace(0, 1, 200)
    centers = edges[:-1] + np.diff(edges) / 2
    curve, frames = {}, {}
    for c in ("plaid", "replay"):
        n = f[c]["n_bin"]
        with np.errstate(invalid="ignore"):
            share = np.where(n > 0, f[c]["bout_bin"] / n, np.nan)
        filled = (n > 0).any(0)
        curve[c] = np.full(filled.size, np.nan)
        curve[c][filled] = np.nanmean(share[:, filled], 0)
        frames[c] = n.sum(0)
    return centers, curve, frames, np.isfinite(curve["plaid"]) & np.isfinite(curve["replay"])


def measure_calibration(f):
    """The two readings of the criterion, and beside them (a) over the bins with at least 100 frames in both, which
    does not decide the outcome: a bin with a few frames counts as much as any other in (a)."""
    centers, curve, frames, shared = calibration(f)
    gap = {c: np.abs(curve[c] - centers)[shared] for c in curve}
    enough = np.minimum(frames["plaid"], frames["replay"])[shared] >= 100
    a = {c: g.mean() for c, g in gap.items()}
    b = {c: np.average(g, weights=frames[c][shared]) for c, g in gap.items()}
    closer = [r["plaid"] < r["replay"] for r in (a, b)]
    return grade(all(closer), any(closer)), (
        f"{shared.sum()} shared bins up to {centers[shared].max():.3f}; distance from identity (a) Plaid {a['plaid']:.4f}, "
        f"Replay {a['replay']:.4f}; (b) Plaid {b['plaid']:.5f}, Replay {b['replay']:.5f}; (a) without bins of fewer than "
        f"100 frames Plaid {gap['plaid'][enough].mean():.4f}, Replay {gap['replay'][enough].mean():.4f}")


def bootstrap_se(field, rng, n=1000):
    return field[rng.integers(0, len(field), (n, len(field)))].mean(1).std(0)


def measure_mixed(f, rng):
    ok, text = [], []
    for c in ("plaid", "replay"):
        mean, se = f[c]["temperature"].mean(0), bootstrap_se(f[c]["temperature"], rng)
        above, below = (mean > 2 * se).sum(), (mean < -2 * se).sum()
        ok.append(above > 0 and below > 0)
        text.append(f"{c}: {above} points above zero and {below} below by more than 2 SE")
    return grade(all(ok), any(ok)), "; ".join(text)


def measure_magnitude(f):
    p, mean = p_by_time(f, "temperature"), {c: f[c]["temperature"].mean(0) for c in ("plaid", "replay")}
    significant = p < CORRECTED
    larger = np.abs(mean["plaid"]) > np.abs(mean["replay"])
    rms = {c: np.sqrt(np.mean(m**2)) for c, m in mean.items()}
    a = significant.any() and larger[significant].mean() > 0.5
    b = significant.any() and rms["plaid"] > rms["replay"]
    return grade(a and b, a or b), (
        f"{significant.sum()} of 25 points significant, larger in Plaid at {(larger & significant).sum()} of them; "
        f"RMS Plaid {rms['plaid']:.4f}, Replay {rms['replay']:.4f}; correlation of the mean fields "
        f"{np.corrcoef(mean['plaid'], mean['replay'])[0, 1]:.3f}")


def measure_600(f):
    p, i = p_by_time(f, "temperature"), at(-0.6)
    a, b = f["plaid"]["temperature"].mean(0), f["replay"]["temperature"].mean(0)
    text = "; ".join(f"{TIME[k]:.2f} s: Plaid {a[k]:+.4f}, Replay {b[k]:+.4f}, p = {p[k]:.2g}" for k in (i - 1, i, i + 1))
    return grade(a[i] < 0 and a[i] < b[i] and p[i] < CORRECTED), text


def sign_change(mean):
    """Time before the swim (ms) of the last change from positive to negative, by linear interpolation."""
    change = np.where((mean[:-1] > 0) & (mean[1:] <= 0))[0]
    if not change.size:
        return np.nan
    i = change[-1]
    return -1000 * (TIME[i] + 0.04 * mean[i] / (mean[i] - mean[i + 1]))


def measure_refractory(f, std):
    mean = {c: f[c]["history"].mean(0) / std["end"][1] for c in ("plaid", "replay")}
    cross = {c: sign_change(m) for c, m in mean.items()}
    late = slice(at(-0.6), None)
    slope = {c: np.abs(np.diff(m[late])).max() / 0.04 for c, m in mean.items()}
    step = {c: m[at(-0.6):at(-0.4) + 1].mean() - m[at(-0.08):].mean() for c, m in mean.items()}
    crossed = all(abs(v - 300) <= 60 for v in cross.values())
    sharper = [slope["plaid"] > slope["replay"], step["plaid"] > step["replay"]]
    return grade(crossed and all(sharper), (crossed and any(sharper)) or all(sharper)), (
        f"sign change Plaid {cross['plaid']:.0f} ms, Replay {cross['replay']:.0f} ms before the swim; (a) steepest slope "
        f"Plaid {slope['plaid']:.2f}, Replay {slope['replay']:.2f} per s; (b) step Plaid {step['plaid']:.3f}, "
        f"Replay {step['replay']:.3f}")


def measure_history(f):
    p = p_by_time(f, "history")
    d = f["plaid"]["history"].mean(0) - f["replay"]["history"].mean(0)
    early, late = slice(at(-0.08), at(0) + 1), slice(at(-0.56), at(-0.44) + 1)
    a = bool(((d[early] < 0) & (p[early] < CORRECTED)).all())
    b = bool(((d[late] > 0) & (p[late] < CORRECTED)).all())
    def text(points):
        return ", ".join(f"{TIME[k]:.2f} s {d[k]:+.4f} (p = {p[k]:.1g})" for k in points)
    return grade(a and b, a or b), (
        f"Plaid - Replay below 100 ms {text(range(at(-0.08), at(0) + 1))} -> {a}; "
        f"400 to 600 ms {text(range(at(-0.6), at(-0.4) + 1))} -> {b}")


def effects(f, std, stimuli):
    """Change of bout frequency (per s) that each condition's mean temperature field predicts (shared method F)."""
    p = std["end"][0]
    base = np.log(p / (1 - p))
    return {c: [25 / (1 + np.exp(-np.correlate(s, f[c]["temperature"].mean(0)) - base)) - 25 * p for s in stimuli]
            for c in ("plaid", "replay")}


def measure_wider(f, std, stimuli, rng):
    """The KS statistic is taken on 20,000 quantiles of the pooled effects, which bounds its error at 0.0001."""
    from plaid import ks_by_fish
    e = effects(f, std, stimuli)
    stat, p, approximate, _ = ks_by_fish(e["plaid"], e["replay"], rng, max_grid=20_000)
    sd = {c: np.concatenate(v).std() for c, v in e.items()}
    return grade(p < 0.05 and sd["plaid"] > sd["replay"]), (
        f"KS = {stat:.4f}, p = {p:.3g}{' (normal approximation)' if approximate else ''}; SD Plaid {sd['plaid']:.4f}, "
        f"Replay {sd['replay']:.4f} bouts per s")


def measure_sd(f, std, stimuli):
    from scipy.stats import wilcoxon
    a, b = [np.array([x.std() for x in v]) for v in effects(f, std, stimuli).values()]
    t = wilcoxon(a, b)
    return grade((a > b).all() and t.pvalue < 0.05, t.pvalue < 0.05 and np.median(a) > np.median(b)), (
        f"larger with the Plaid field for {(a > b).sum()} of {a.size} stimuli; W = {t.statistic:.0f}, p = {t.pvalue:.2g}; "
        f"median SD {np.median(a):.4f} and {np.median(b):.4f} bouts per s")


def measure_all(f, std, stimuli, seed_of):
    """Outcome and numbers of every Figure 3 claim. `seed_of(claim)` gives a claim's seed."""
    def rng(claim):
        return np.random.default_rng(seed_of(claim))
    return {"fig3b-auc-68": measure_auc(f), "fig3b-plaid-better-than-replay": measure_better(f),
            "figs1d-calibration": measure_calibration(f), "fig3c-mixed-sign": measure_mixed(f, rng("fig3c-mixed-sign")),
            "fig3c-larger-magnitude": measure_magnitude(f), "fig3c-600ms-negative": measure_600(f),
            "fig3d-refractory-transition": measure_refractory(f, std), "fig3d-history-differences": measure_history(f),
            "fig3e-wider-modulation": measure_wider(f, std, stimuli, rng("fig3e-wider-modulation")),
            "fig3f-sd-per-experiment": measure_sd(f, std, stimuli)}


def outcomes_of_subsets(f, std, size, rng, n=1000, replace=False):
    """How often each outcome comes out when `size` of the fits of each condition are drawn, without replacement unless
    `replace` is set.

    Every fit has its own generator, so a subset is what a run with other seeds and `size` fits would give. Returns the
    share of the `n` draws per claim and outcome, for the claims whose outcome moves with the fits."""
    measures = {"figs1d-calibration": measure_calibration, "fig3c-larger-magnitude": measure_magnitude,
                "fig3c-600ms-negative": measure_600, "fig3d-refractory-transition": lambda g: measure_refractory(g, std),
                "fig3d-history-differences": measure_history}
    count = {claim: dict.fromkeys(("reproduced", "partially_reproduced", "not_reproduced"), 0) for claim in measures}
    for _ in range(n):
        part = {}
        for c in ("plaid", "replay"):
            total = len(f[c]["auc"])
            chosen = rng.integers(0, total, size) if replace else rng.permutation(total)[:size]
            part[c] = {k: f[c][k][chosen] for k in ("auc", "temperature", "history", "n_bin", "bout_bin")}
        for claim, measure in measures.items():
            count[claim][measure(part)[0]] += 1
    return {claim: {k: v / n for k, v in c.items()} for claim, c in count.items()}
