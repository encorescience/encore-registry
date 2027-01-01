"""Tests, component analysis and classification for the entry on Cavanagh et al. (2018).

Methods and their sources (letters and O-numbers as in claims/cavanagh-2018.yaml):

- `cluster_test`: Run_Thresh_1D and Run_Thresh_2D (E). Paired tests shuffle all rows without
  keeping the pairs, as the code does (`scheme="code"`); flipping signs within pairs is the
  variant (`scheme="pairs"`).
- `laplacian`: laplacian_perrinX.m with order 10, m = 4 and smoothing 1e-6 (Step7).
- `temporal_pca`: Methods, EEG Recording and Preprocessing, paragraph 2, and Step7. Promax as MATLAB's
  rotatefactors: varimax on row-normalised loadings, fourth-power target, oblique Procrustes. The
  sign of a rotated factor is arbitrary; each is turned so that its largest loading is positive,
  the convention of MATLAB's pca.
- `spectrum`, `leave_pair_out`, `reduce_features`: Step4, CLASSIFY, Step8, CLASSIFY_DECREMENT (G).
  The SVM is the standard dual with box constraint 1, solved by sequential minimal optimisation to
  a gradient gap of 1e-3, the default of fitcsvm.
"""

from __future__ import annotations

import oddball  # noqa: F401  (first: it fixes the threads and the machine code of the libraries)

import numba
import numpy as np
from scipy import linalg, ndimage, signal, stats
from scipy.special import eval_legendre

ALPHA = .05
BOX = np.ones((3, 3))


# ---------------------------------------------------------------- permutation tests (E)

def t_two(a, b):
    na, nb = len(a), len(b)
    v = (a.var(0, ddof=1) * (na - 1) + b.var(0, ddof=1) * (nb - 1)) / (na + nb - 2)
    return (a.mean(0) - b.mean(0)) / np.sqrt(v * (1 / na + 1 / nb)), na + nb - 2


def t_one(d):
    with np.errstate(all="ignore"):
        return np.nan_to_num(d.mean(0) / (d.std(0, ddof=1) / np.sqrt(len(d)))), len(d) - 1


@numba.njit
def _max_mass_1d(t, crit):
    out = np.zeros(t.shape[0])
    for i in range(t.shape[0]):
        run = 0.
        for v in t[i]:
            run = run + abs(v) if abs(v) >= crit else 0.
            if run > out[i]:
                out[i] = run
    return out


def _max_mass(t, crit, shape):
    if len(shape) == 1:
        return _max_mass_1d(t.astype(float), crit)
    out = np.zeros(len(t))
    for i, row in enumerate(np.abs(t)):
        lab, n = ndimage.label((row >= crit).reshape(shape), BOX)
        if n:
            out[i] = np.bincount(lab.ravel(), row)[1:].max()
    return out


def _null(a, b, kind, rng, n_perm, scheme, crit, shape, chunk):
    na, x = len(a), np.concatenate([a, b]).astype(np.float32)
    n, res = len(x), []
    total, total2 = x.sum(0), (x**2).sum(0)
    for lo in range(0, n_perm, chunk):
        m = min(chunk, n_perm - lo)
        if kind == "between":
            pick = np.zeros((m, n), np.float32)
            pick[np.arange(m)[:, None], np.argsort(rng.random((m, n)), 1)[:, :na]] = 1
            sa = pick @ x
            ma, mb = sa / na, (total - sa) / (n - na)
            v = (total2 - na * ma**2 - (n - na) * mb**2) / (n - 2)
            t = (ma - mb) / np.sqrt(v * (1 / na + 1 / (n - na)))
        else:
            if scheme == "code":             # rows shuffled over both sets, then paired in order
                p = np.argsort(rng.random((m, n)), 1)
                i, j = np.sort(p[:, :na], 1), np.sort(p[:, na:], 1)
                s = np.zeros((m, n), np.float32)
                s[np.arange(m)[:, None], i], s[np.arange(m)[:, None], j] = 1, -1
                mean = s @ x / na
                cross = np.stack([np.einsum("ij,ij->j", x[p_], x[q_]) for p_, q_ in zip(i, j)])
                ss = total2 - 2 * cross
            else:                            # signs flipped within pairs
                d = (a - b).astype(np.float32)
                mean = rng.choice(np.float32([-1, 1]), (m, na)) @ d / na
                ss = (d**2).sum(0)
            with np.errstate(all="ignore"):
                t = np.nan_to_num(mean / np.sqrt((ss - na * mean**2) / (na - 1) / na))
        res.append(_max_mass(t, crit, shape))
    return np.sort(np.concatenate(res))


def cluster_test(a, b, kind, rng, n_perm=5000, scheme="code"):
    """Clusters of a - b with p <= 0.05, their masses, and the 95th percentile of the null.

    a, b: people x time, or people x frequency x time. b=None tests a against zero."""
    b = np.zeros_like(a) if b is None else b
    shape = a.shape[1:]
    a, b = a.reshape(len(a), -1), b.reshape(len(b), -1)
    t, df = t_two(a, b) if kind == "between" else t_one(a - b)
    crit = stats.t.ppf(1 - ALPHA / 2, df)
    null = _null(a, b, kind, rng, n_perm, scheme, crit, shape, 500 if len(shape) == 1 else 50)
    thr = null[n_perm - 1 - int(n_perm * .05)]
    t = t.reshape(shape)
    lab, n = ndimage.label(np.abs(t) >= crit, BOX if len(shape) == 2 else None)
    out = []
    for k in range(1, n + 1):
        w = lab == k
        mass = float(np.abs(t[w]).sum())
        out.append(dict(where=w, mass=mass, sig=mass > thr, p=float((null >= mass).mean())))
    return dict(t=t, crit=crit, thr=float(thr), clusters=sorted(out, key=lambda c: -c["mass"]))


def spans(res, times, only_sig=True):
    """Text list of 1D clusters: start to end in ms, direction, mass."""
    out = []
    for c in res["clusters"]:
        if c["sig"] or not only_sig:
            k = np.flatnonzero(c["where"])
            out.append(f"{times[k[0]]}-{times[k[-1]]} ms {'+' if res['t'][k].sum() > 0 else '-'}")
    return ", ".join(out) or "none"


def has_cluster(res, times, sign, lo=0, hi=1500, only_sig=True):
    """Is there a (significant) cluster with this sign at some sample from lo to hi ms?"""
    r = (times >= lo) & (times <= hi)
    return any((c["sig"] or not only_sig) and (np.sign(res["t"][c["where"] & r]) == sign).any()
               for c in res["clusters"])


# ---------------------------------------------------------------- Laplacian, PCA

def laplacian(x, xyz, smoothing=1e-6, order=10, m=4):
    """laplacian_perrinX.m. x: ... x channel x time."""
    u = xyz / np.linalg.norm(xyz, axis=1).max()
    c = 1 - ((u[:, None] - u[None])**2).sum(2) / 2
    n = np.arange(1, order + 1)
    leg = np.stack([eval_legendre(k, c) for k in n])
    g = np.tensordot((2 * n + 1) / (n * (n + 1.))**m, leg, 1) / (4 * np.pi)
    h = np.tensordot((2 * n + 1) / (n * (n + 1.))**(m - 1), leg, 1) / (4 * np.pi)
    gi = np.linalg.inv(g + np.eye(len(g)) * smoothing)
    s = gi.sum(0)
    w = h @ (gi - np.outer(s, s) / s.sum())
    return np.einsum("ij,...jt->...it", w, x)


def _varimax(a, tol=1e-10, max_iter=2000):
    h = np.sqrt((a**2).sum(1, keepdims=True))
    b, r, last = a / h, np.eye(a.shape[1]), 0
    for _ in range(max_iter):
        l = b @ r
        u, s, v = np.linalg.svd(b.T @ (l**3 - l * (l**2).mean(0)))
        r = u @ v
        if s.sum() - last < tol * s.sum():
            break
        last = s.sum()
    return a @ r


def temporal_pca(rows, n_keep=7):
    """Scaled promax loadings (time x factor) of rows (observations x time), and explained variance."""
    x = signal.detrend(rows.astype(float), axis=1)
    x -= x.mean(1, keepdims=True)
    c = x - x.mean(0)                     # covariance and eigenvectors with scipy's OpenBLAS: numpy's own copy
    c = linalg.blas.dgemm(1 / (len(x) - 1), c, c, trans_a=True)     # crashes on large matrices of doubles on
    ev, vec = linalg.eigh((c + c.T) / 2)                            # some processors with the kernels fixed in oddball
    ev, vec = ev[::-1], vec[:, ::-1][:, :n_keep]
    b = _varimax(vec)
    q_, r_ = np.linalg.qr(b)
    q = np.linalg.solve(r_, q_.T @ (b * np.abs(b)**3))
    q = q * np.sqrt(np.diag(np.linalg.inv(q.T @ q)))
    load = b @ q
    load = load * np.sign(load[np.abs(load).argmax(0), np.arange(n_keep)])
    return load * x.std(0, ddof=1)[:, None], ev[:n_keep] / ev.sum(), x


# ---------------------------------------------------------------- classification (G)

@numba.njit(fastmath={"nnan", "nsz"})     # lets the maxima use vector instructions; no value changes
def _first_max(x):
    """The largest value of x (above -inf) and the first place that holds it."""
    m = -np.inf
    for t in range(x.size):
        m = x[t] if x[t] > m else m
    for t in range(x.size):
        if x[t] == m:
            return m, t
    return m, -1


@numba.njit
def _smo(k, y, alpha, c, tol, max_iter):
    """Dual of the linear SVM from a feasible start; alpha is updated in place. Returns the bias."""
    n = y.size
    g = np.empty(n)                       # y * (gradient): y_i - sum_j a_j y_j K_ij
    for i in range(n):
        s = 0.
        for j in range(n):
            if alpha[j] > 0:
                s += alpha[j] * y[j] * k[i, j]
        g[i] = y[i] - s
    # flags as numbers, and the gains of all partners in one array, so that the loops can use vector instructions
    diag, can_up, can_down, gain = np.empty(n), np.empty(n), np.empty(n), np.empty(n)
    for t in range(n):
        diag[t] = k[t, t]
        can_up[t] = (y[t] > 0 and alpha[t] < c) or (y[t] < 0 and alpha[t] > 0)
        can_down[t] = (y[t] > 0 and alpha[t] > 0) or (y[t] < 0 and alpha[t] < c)
    up, lo = 0., 0.
    for _ in range(max_iter):
        for t in range(n):
            gain[t] = g[t] if can_up[t] > 0 else -np.inf
        up, i = _first_max(gain)
        ki, kii = k[i], k[i, i]           # k is symmetric; rows lie together in memory
        for t in range(n):
            d = up - g[t]
            q = kii + diag[t] - 2 * ki[t]
            q = q if q > 1e-12 else 1e-12
            gain[t] = d * d / q if (can_down[t] > 0) & (d > 0) else -1.
        best, j = _first_max(gain)
        for t in range(n):
            gain[t] = -g[t] if can_down[t] > 0 else -np.inf
        lo = -_first_max(gain)[0]
        if up - lo < tol or best < 0:
            break
        step = (up - g[j]) / max(kii + diag[j] - 2 * ki[j], 1e-12)
        step = min(step, c - alpha[i] if y[i] > 0 else alpha[i])
        step = min(step, alpha[j] if y[j] > 0 else c - alpha[j])
        alpha[i] += y[i] * step
        alpha[j] -= y[j] * step
        for t in (i, j):
            can_up[t] = (y[t] > 0 and alpha[t] < c) or (y[t] < 0 and alpha[t] > 0)
            can_down[t] = (y[t] > 0 and alpha[t] > 0) or (y[t] < 0 and alpha[t] < c)
        kj = k[j]
        for t in range(n):
            g[t] -= step * (ki[t] - kj[t])
    return (up + lo) / 2


@numba.njit
def _folds(z, mask):
    """Kernel of every fold over the kept features. z: fold x person x feature, held-out pair last."""
    f, n, p = z.shape
    k = np.zeros((f, n, n))
    for i in range(f):
        s = z[i][:, mask]
        k[i] = np.dot(s, s.T)
    return k


@numba.njit
def _score(k, y, alpha, tol=1e-3, max_iter=100000):
    """Decision value of the two held-out people of every fold (patient, control)."""
    f, n = k.shape[0], k.shape[1] - 2
    out = np.empty((f, 2))
    for i in range(f):
        b = _smo(k[i, :n, :n], y, alpha[i], 1., tol, max_iter)
        for h in range(2):
            s = b
            for j in range(n):
                if alpha[i, j] > 0:
                    s += alpha[i, j] * y[j] * k[i, n + h, j]
            out[i, h] = s
    return out


@numba.njit
def _accuracy(s):
    c = 0
    for i in range(s.shape[0]):
        c += (s[i, 0] > 0) + (s[i, 1] <= 0)
    return c / (2 * s.shape[0])


@numba.njit
def _reduce(z, y, order, points=False):
    f, n, p = z.shape
    mask = np.ones(p, np.bool_)
    k = _folds(z, mask)
    alpha = np.zeros((f, n - 2))
    full = _accuracy(_score(k, y, alpha))
    k2, a2 = np.empty_like(k), np.empty_like(alpha)
    zt = np.empty((p, f, n))              # the same values with each feature's lying together
    for j in range(p):
        zt[j] = z[:, :, j]
    for j in order:
        for i in range(f):
            v = zt[j, i]
            for a in range(n):
                row, old, za = k2[i, a], k[i, a], v[a]
                for b in range(n):
                    row[b] = old[b] - za * v[b]
        a2[:] = alpha
        acc = _accuracy(_score(k2, y, a2))
        if (acc >= full - .05 - 1e-9) if points else (acc / full >= .95):
            mask[j] = False
            k, k2 = k2, k
            alpha, a2 = a2, alpha
    return mask, full, _accuracy(_score(k, y, np.zeros_like(alpha)))


def _normalised(pd_x, ctl_x):
    """z-scores by the training pairs of every fold. Rows: training patients, controls, held-out pair."""
    n = len(pd_x)
    z = np.empty((n, 2 * n, pd_x[0].size))
    for i in range(n):
        tr = np.arange(n) != i
        t = np.concatenate([pd_x[tr], ctl_x[tr]])
        z[i] = (np.concatenate([t, pd_x[i:i + 1], ctl_x[i:i + 1]]) - t.mean(0)) / t.std(0, ddof=1)
    return z, np.r_[np.ones(n - 1), -np.ones(n - 1)]


def leave_pair_out(pd_x, ctl_x):
    """Accuracy, sensitivity, specificity and decision values (positive = PD) of the held-out people."""
    z, y = _normalised(pd_x.reshape(len(pd_x), -1).astype(float), ctl_x.reshape(len(ctl_x), -1).astype(float))
    s = _score(_folds(z, np.ones(z.shape[2], bool)), y, np.zeros((len(z), z.shape[1] - 2)))
    sens, spec = (s[:, 0] > 0).mean(), (s[:, 1] <= 0).mean()
    return dict(acc=100 * (sens + spec) / 2, sens=100 * sens, spec=100 * spec, score=s)


def reduce_features(pd_x, ctl_x, seeds, points=False):
    """Step8: one mask of kept features per seed sequence, with the full and the final accuracy.

    The 5% is a ratio, as in Step8, or (points) 5 percentage points, the other reading of the Methods."""
    z, y = _normalised(pd_x.reshape(len(pd_x), -1).astype(float), ctl_x.reshape(len(ctl_x), -1).astype(float))
    res = [_reduce(z, y, np.random.default_rng(s).permutation(z.shape[2]), points) for s in seeds]
    return np.array([r[0] for r in res]), res[0][1], np.array([r[2] for r in res])


def spectrum(x, power=False):
    """CLASSIFY: twice the absolute FFT of 76 samples, first 50 coefficients (O3 a), or its square (b)."""
    s = 2 * np.abs(np.fft.fft(x, axis=-1)[..., :50])
    return s**2 if power else s
