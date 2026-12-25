"""The behavior-to-ACh model of Neyhart et al. 2024 (Methods, Behavioral to ACh predictive modeling), in JAX.

From the Methods: input, LSTM layer with a memory of about 8.5 s, a 256-node layer, 10% dropout, output; epochs of
about 2 min; Adam; 150 iterations; RMSE loss; inputs are pupil size, speed and their derivatives.
ASSUMPTIONS, as the paper does not give them: learning rate 0.001 and 32 epochs per batch, as in a later model of the
same authors with the same layers (LATER in ach.py, 02_behavioral_prediction_lstm.ipynb); 64 LSTM units (that model
has 256, which does not fit the time here); 2 Hz sampling (the target is lowpassed at 1 Hz). "Memory of about 8.5 s":
every output is computed from a state started 8.5 to 17 s before it (17 samples of warm-up, then 17 of output).
"""
import os
os.environ.setdefault("XLA_FLAGS", "--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1")
os.environ.setdefault("JAX_PLATFORMS", "cpu")
import numpy as np

import ach

FS_NET = 2.0
MEM = 17                 # 8.5 s
T_EPOCH = 238            # 119 s, 14 chunks of 17 samples
UNITS, NODES, RATE, BATCH, DROP = 64, 256, 1e-3, 32, 0.10
GROUPS = 8               # a batch's gradient is summed over 8 groups of 4 epochs, which is faster and the same sum


def make_epochs(recs, quiescent, scale="max"):
    """2 min epochs of each recording, on 2 Hz. Inputs: pupil, its derivative, speed, its derivative. Epochs with
    more than 15% missing pupil samples are left out (the limit the Methods set for pupil events). q marks quiescence,
    q0 its variant with 3 s removed before runs only. The target is ach.model_trace."""
    out = dict(X=[], y=[], q=[], q0=[], pupil=[], speed=[], rec=[], scan=[], area=[], subject=[])
    for i, r in enumerate(recs):
        if "pupil_lp" not in r:
            continue
        s = int(20 / FS_NET)
        n = len(r["t"]) // s * s
        mean = lambda x: np.asarray(x[:n], float).reshape(-1, s).mean(1)
        p, v, a = mean(r["pupil_lp"]), mean(r["speed"]), mean(ach.model_trace(r, "ach_"))
        raw, rawv = mean(r["pupil"]), v
        nan, q = mean(np.isnan(r["pupil_raw"])), mean(quiescent(r)) > 0.999
        q0 = mean(quiescent(r, after=0.0)) > 0.999
        if scale == "max":
            p, v, a = p / p.max(), v / max(v.max(), 1.0), a / a.max()
        else:
            p, v, a = [(x - x.mean()) / (x.std() + 1e-9) for x in (p, v, a)]
        X = np.stack([p, np.gradient(p) * FS_NET, v, np.gradient(v) * FS_NET], 1)
        pad = MEM
        for b in range(pad, len(p) - T_EPOCH + 1, T_EPOCH):
            if nan[b:b + T_EPOCH].mean() > 0.15:
                continue
            out["X"].append(X[b - pad:b + T_EPOCH])
            out["y"].append(a[b:b + T_EPOCH])
            out["q"].append(q[b:b + T_EPOCH])
            out["q0"].append(q0[b:b + T_EPOCH])
            out["pupil"].append(raw[b:b + T_EPOCH])
            out["speed"].append(rawv[b:b + T_EPOCH])
            for k, z in (("rec", i), ("scan", r["session"].split("_Ach")[0]), ("area", r["area"]), ("subject", r["subject"])):
                out[k].append(z)
    return {k: np.array(v) for k, v in out.items()}


def _chunks(X, y, w):
    """epochs x (17 + 238) samples -> chunks of 34 samples, the last 17 scored."""
    n = T_EPOCH // MEM
    i = np.arange(2 * MEM)[None] + MEM * np.arange(n)[:, None]
    return X[:, i], y.reshape(len(y), n, MEM), w.reshape(len(w), n, MEM)


def train_predict(job):
    """job: X, y, weight (samples that count in the loss), train and predict index arrays, columns, seed, passes
    or steps, layer. predict may hold extra input arrays (Xs). Returns predictions, one array per input set."""
    import jax
    import jax.numpy as jnp
    import optax
    X, y, w, train, cols, sd = job["X"][..., job["cols"]], job["y"], job["w"], job["train"], job["cols"], job["seed"]
    units, layer = UNITS, job.get("layer", "dense")
    keys = jax.random.split(jax.random.PRNGKey(sd % (2 ** 31)), 8)
    init = lambda k, a, b: jax.random.uniform(k, (a, b), minval=-1, maxval=1) * np.sqrt(6 / (a + b))
    cell = lambda k, i, h: dict(W=init(k, i + h, 4 * h), b=jnp.zeros(4 * h).at[2 * h:3 * h].set(1.0))
    p = dict(a=cell(keys[0], len(cols), units), o=init(keys[2], NODES, 1), ob=jnp.zeros(1) + y[train].mean())
    p["d"] = dict(W=init(keys[1], units, NODES), b=jnp.zeros(NODES)) if layer == "dense" else cell(keys[1], units, NODES)

    def lstm(c, x):                              # x: batch x time x features
        h = c["b"].shape[0] // 4

        def step(s, xt):
            z = jnp.concatenate([xt, s[0]], -1) @ c["W"] + c["b"]
            i, g, f, o = jnp.split(z, 4, -1)
            m = jax.nn.sigmoid(f) * s[1] + jax.nn.sigmoid(i) * jnp.tanh(g)
            out = jax.nn.sigmoid(o) * jnp.tanh(m)
            return (out, m), out
        z = jnp.zeros((x.shape[0], h))
        return jax.lax.scan(step, (z, z), x.transpose(1, 0, 2))[1].transpose(1, 0, 2)

    def net(p, x, key=None):                     # x: epochs x chunks x 34 x features
        e, c = x.shape[:2]
        h = lstm(p["a"], x.reshape(e * c, *x.shape[2:]))
        if layer == "dense":
            h = jax.nn.relu(h[:, MEM:] @ p["d"]["W"] + p["d"]["b"])
        else:
            h = lstm(p["d"], h)[:, MEM:]
        if key is not None:
            h = h * jax.random.bernoulli(key, 1 - DROP, h.shape) / (1 - DROP)
        return (h @ p["o"] + p["ob"])[..., 0].reshape(e, c, MEM)

    def sse(p, x, y, w, key):
        return (w * (net(p, x, key) - y) ** 2).sum()

    opt = optax.adam(RATE)
    state = opt.init(p)

    @jax.jit
    def update(p, state, x, y, w, key):
        # gradient of the RMSE, sqrt(sse / n), from that of the summed squares over groups of epochs
        k = GROUPS if len(x) % GROUPS == 0 else 1
        part = lambda a: a.reshape(k, -1, *a.shape[1:])
        add = lambda c, q: (jax.tree.map(jnp.add, c, jax.value_and_grad(sse)(p, *q)), None)
        zero = (jnp.zeros(()), jax.tree.map(jnp.zeros_like, p))
        (s, g), _ = jax.lax.scan(add, zero, (part(x), part(y), part(w), jax.random.split(key, k)))
        n = w.sum() + 1e-6
        g = jax.tree.map(lambda v: v / (2 * n * jnp.sqrt(s / n + 1e-12)), g)
        u, state = opt.update(g, state)
        return optax.apply_updates(p, u), state

    cx, cy, cw = [a.astype(np.float32) for a in _chunks(X, y, w.astype(float))]
    rng = np.random.default_rng(sd)
    b, done, key = min(BATCH, len(train)), 0, keys[3]
    target = job.get("steps") or job.get("passes", 150) * (len(train) // b)
    while done < target:
        order = rng.permutation(train)
        for j in range(0, len(order) - b + 1, b):
            i = order[j:j + b]
            key, k = jax.random.split(key)
            p, state = update(p, state, cx[i], cy[i], cw[i], k)
            done += 1
            if done >= target:
                break
    f = jax.jit(lambda x: net(p, x))
    out = []
    for Z in [job["X"]] + list(job.get("Xs", [])):
        z = _chunks(Z[..., job["cols"]], y, w)[0].astype(np.float32)
        out.append(np.concatenate([np.asarray(f(z[i:i + 128])) for i in range(0, len(z), 128)]).reshape(len(z), -1))
    return out


def epoch_r(a, b, w=None, least=20):
    """Pearson correlation per epoch, over the samples w selects (at least 20, 10 s)."""
    out = np.full(len(a), np.nan)
    for i in range(len(a)):
        m = np.ones(a.shape[1], bool) if w is None else w[i]
        if m.sum() >= least and a[i][m].std() > 0 and b[i][m].std() > 0:
            out[i] = np.corrcoef(a[i][m], b[i][m])[0, 1]
    return out
