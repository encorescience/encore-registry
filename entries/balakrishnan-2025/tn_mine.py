"""The MINE network of Costabile et al. (2023) as Balakrishnan & Haesemeyer (2025) use it, written for
numba so that thousands of neurons can be fitted on a few CPU cores.

Used on DANDI:001337 and DANDI:001339 (see tn_imaging.py). Architecture and training from
https://github.com/haesemeyer/thermonavi_imaging at f8d6df3 (model.py, mine.py): one convolution as long as
the stimulus history with 80 filters, then four dense layers of 64 units, swish activation, 50% dropout after
each layer, one linear output; mean squared error with an L2 penalty of 1e-5 on the hidden kernels; Adam,
learning rate 1e-3; batches of 256 drawn from a new permutation each epoch, the incomplete batch dropped;
Glorot uniform start.
"""
import numba as nb
import numpy as np

N_CONV, N_UNITS, BATCH, L2, LR = 80, 64, 256, 1e-5, 1e-3


def sizes(hist):
    return np.array([hist, N_CONV, N_UNITS, N_UNITS, N_UNITS, N_UNITS, 1], dtype=np.int64)


@nb.njit(cache=False)
def _offsets(sz):
    """Start of each kernel and bias in the flat parameter vector."""
    n = sz.size - 1
    w, b = np.zeros(n, np.int64), np.zeros(n, np.int64)
    p = 0
    for k in range(n):
        w[k] = p
        p += sz[k] * sz[k + 1]
        b[k] = p
        p += sz[k + 1]
    return w, b, p


@nb.njit(cache=False, fastmath=True, error_model="numpy")
def _swish_flat(zf, of, df):
    f = np.float32
    for i in range(zf.size):
        x = zf[i]
        t = x * f(0.5)
        t = f(7.9) if t > f(7.9) else t
        t = f(-7.9) if t < f(-7.9) else t
        u = t * t
        p = t * (f(4.89352455891786e-03) + u * (f(6.37261928875436e-04) + u * (
            f(1.48572235717979e-05) + u * (f(5.12229709037114e-08) + u * (
                f(-8.60467152213735e-11) + u * (f(2.00018790482477e-13) + u * f(-2.76076847742355e-16)))))))
        q = f(4.89352518554385e-03) + u * (f(2.26843463243900e-03) + u * (
            f(1.18534705686654e-04) + u * f(1.19825839466702e-06)))
        s = f(0.5) + f(0.5) * p / q
        of[i] = x * s
        df[i] = s + x * s * (f(1) - s)


@nb.njit(cache=False)
def _swish(z, out, der):
    """out = z sigmoid(z) and its derivative, with a rational approximation of tanh (float32 accuracy)."""
    _swish_flat(z.ravel(), out.ravel(), der.ravel())


@nb.njit(cache=False, fastmath=True, error_model="numpy")
def _dropout_flat(af, df, state, bits):
    s, n = state[0], af.size // 32               # layers hold a multiple of 32 values
    for i in range(n):
        s ^= s << np.uint64(13)
        s ^= s >> np.uint64(7)
        s ^= s << np.uint64(17)
        bits[i] = np.uint32(s >> np.uint64(32))
    state[0] = s
    for i in range(n):
        r = bits[i]
        for j in range(32):
            m = np.float32(2) * np.float32(np.int32((r >> np.uint32(j)) & np.uint32(1)))
            af[i * 32 + j] *= m
            df[i * 32 + j] *= m


@nb.njit(cache=False)
def _dropout(a, d, state):
    """Zero half of the units at random and double the others, in the activations and derivatives."""
    _dropout_flat(a.ravel(), d.ravel(), state, np.empty(a.size // 32, np.uint32))


@nb.njit(cache=False)
def init(sz, seed):
    np.random.seed(seed)
    w, b, n = _offsets(sz)
    p = np.zeros(n, np.float32)
    for k in range(sz.size - 1):
        lim = np.sqrt(6 / (sz[k] + sz[k + 1]))
        for i in range(w[k], b[k]):
            p[i] = np.random.uniform(-lim, lim)
    return p


@nb.njit(cache=False)
def loss_grad(p, x, y, sz, state, drop, grad):
    """Mean squared error on one batch, and its gradient (with the L2 term) in `grad`."""
    w, b, _ = _offsets(sz)
    nl, n = sz.size - 1, x.shape[0]
    act, der = [x], [x]
    for k in range(nl):
        W, B = p[w[k]:b[k]].reshape(sz[k], sz[k + 1]), p[b[k]:b[k] + sz[k + 1]]
        z = np.dot(act[k], W)
        z += B
        if k < nl - 1:
            a, d = np.empty_like(z), np.empty_like(z)
            _swish(z, a, d)
            if drop:
                _dropout(a, d, state)
            act.append(a)
            der.append(d)
        else:
            act.append(z)
    e = act[nl][:, 0] - y
    delta = (e * np.float32(2 / n)).reshape(n, 1)
    for k in range(nl - 1, -1, -1):
        W = p[w[k]:b[k]].reshape(sz[k], sz[k + 1])
        g = grad[w[k]:b[k]].reshape(sz[k], sz[k + 1])
        np.dot(act[k].T, delta, g)
        gb = grad[b[k]:b[k] + sz[k + 1]]
        gb[:] = 0
        for i in range(n):
            gb += delta[i]
        if k < nl - 1:
            g += np.float32(2 * L2) * W
        if k > 0:
            delta = np.dot(delta, W.T) * der[k]
    return np.mean(e ** 2)


@nb.njit(cache=False, fastmath=True, error_model="numpy")
def _adam(p, g, m, v, c):
    f = np.float32
    for i in range(p.size):
        m[i] = m[i] + f(0.1) * (g[i] - m[i])
        v[i] = v[i] + f(0.001) * (g[i] * g[i] - v[i])
        p[i] = p[i] - c * m[i] / (np.sqrt(v[i]) + f(1e-7))


@nb.njit(cache=False)
def predict(p, x, sz):
    w, b, _ = _offsets(sz)
    a = x
    for k in range(sz.size - 1):
        z = np.dot(a, p[w[k]:b[k]].reshape(sz[k], sz[k + 1]))
        z += p[b[k]:b[k] + sz[k + 1]]
        if k < sz.size - 2:
            a = np.empty_like(z)
            _swish(z, a, np.empty_like(z))
        else:
            a = z
    return a[:, 0].copy()


@nb.njit(cache=False)
def train(x, y, sz, epochs, seed):
    p = init(sz, seed)
    g, m, v = np.zeros_like(p), np.zeros_like(p), np.zeros_like(p)
    state = np.array([np.uint64(seed) * np.uint64(2654435761) + np.uint64(88172645463325252)], np.uint64)
    t = 0
    for _ in range(epochs):
        order = np.random.permutation(x.shape[0])
        for s in range(0, x.shape[0] - BATCH + 1, BATCH):
            i = order[s:s + BATCH]
            t += 1
            loss_grad(p, x[i], y[i], sz, state, True, g)
            _adam(p, g, m, v, np.float32(LR * np.sqrt(1 - 0.999 ** t) / (1 - 0.9 ** t)))
    return p


def windows(stim, hist):
    """Stimulus history of every sample from hist - 1 on (rows samples, columns oldest to newest)."""
    return np.ascontiguousarray(np.lib.stride_tricks.sliding_window_view(stim, hist)).astype(np.float32)


@nb.njit(parallel=True, cache=False)
def _fit_many(X, which, Y, n_train, hist, sz, epochs, seeds, n_par, keep):
    n = Y.shape[0]
    P = np.zeros((n if keep else 1, n_par), np.float32)
    F = np.zeros((n, X.shape[1]), np.float32)
    for i in nb.prange(n):
        x = X[which[i]]
        y = Y[i, hist - 1:].copy()
        k = n_train - hist + 1
        p = train(x[:k], y[:k], sz, epochs, seeds[i])
        F[i] = predict(p, x, sz)
        if keep:
            P[i] = p
    return P, F


def fit_many(stims, which, Y, hist=50, epochs=150, seed=0, train_frac=2 / 3, keep=False):
    """Fit one network per row of Y. `stims` (stimuli x samples) holds the standardised temperature and
    `which` the stimulus row of each neuron. Returns parameters (if `keep`), predictions from sample
    hist - 1 on, and the correlations with the response on the training and on the test samples. `seed` is one
    number or one per neuron."""
    from threadpoolctl import threadpool_limits
    X = np.stack([windows(s, hist) for s in stims])
    Y = np.ascontiguousarray(Y, dtype=np.float32)
    sz = sizes(hist)
    n_train = int(train_frac * Y.shape[1])
    seeds = np.random.default_rng(seed).integers(1, 2 ** 31, Y.shape[0]) if np.ndim(seed) == 0 else seed
    with threadpool_limits(1):
        P, F = _fit_many(X, np.asarray(which, np.int64), Y, n_train, hist, sz, epochs, seeds,
                         _offsets(sz)[2], keep)
    k = n_train - hist + 1
    R = Y[:, hist - 1:]
    return P if keep else None, F, row_corr(F[:, :k], R[:, :k]), row_corr(F[:, k:], R[:, k:])


def row_corr(a, b):
    a = a - a.mean(1, keepdims=True, dtype=np.float64)
    b = b - b.mean(1, keepdims=True, dtype=np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (a * b).sum(1) / np.sqrt((a * a).sum(1) * (b * b).sum(1))


# ------------------------------------------------------------------------------- Taylor approximation

def _jac(p, x, sz):
    """Output and gradient of the network with respect to its input, float64, rows of x."""
    w, b, _ = _offsets(sz)
    a, ds, Ws = x, [], []
    for k in range(sz.size - 1):
        W = p[w[k]:b[k]].reshape(sz[k], sz[k + 1])
        z = a @ W + p[b[k]:b[k] + sz[k + 1]]
        Ws.append(W)
        if k < sz.size - 2:
            s = 1 / (1 + np.exp(-z))
            a = z * s
            ds.append(s + z * s * (1 - s))
    j = np.ones((x.shape[0], 1)) @ Ws[-1].T
    for k in range(sz.size - 3, -1, -1):
        j = (j * ds[k]) @ Ws[k].T
    return z[:, 0], j


def taylor_r2(p, x, hist=50):
    """R2 of the first and second order expansions of the network around the mean stimulus (zero) against
    its output, on every 25th sample (nonlin_HtColdFlow_S2P_hindbrain.py; taylorDecomp.py)."""
    p, x, sz = p.astype(np.float64), x[::25].astype(np.float64), sizes(hist)
    f0, j0 = _jac(p, np.zeros((1, hist)), sz)
    h = 1e-4
    up, dn = _jac(p, np.eye(hist) * h, sz)[1], _jac(p, -np.eye(hist) * h, sz)[1]
    H = (up - dn) / (2 * h)
    f = _jac(p, x, sz)[0]
    one = f0 + x @ j0[0]
    two = one + 0.5 * np.einsum("ij,jk,ik->i", x, (H + H.T) / 2, x)
    sst = ((f - f.mean()) ** 2).sum()
    return 1 - ((f - one) ** 2).sum() / sst, 1 - ((f - two) ** 2).sum() / sst
