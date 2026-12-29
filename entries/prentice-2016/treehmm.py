"""Loading of DRYAD:1f1rc (version 1813) and the tree hidden Markov model of Prentice et al. (2016).

Where the parameters come from:

- 20 ms bins, a word bit is 1 when a cell fires at least once: Methods, Model specification (claims file, common fit).
- Tree emission distributions, Baum-Welch, Kruskal's maximum spanning tree on the pairwise mutual information, uniform
  initial transitions and initial distribution, no initial edges, mode means drawn from U[0.45, 0.55]: Supplement 2.b.
- Edge regularization eta = 0.002 by Supplement Eq. 27 (Methods, Model fitting).
- Number of Baum-Welch iterations: the paper gives none ("a fixed total number", Supplement 2.a.2 and 2.b). The deposited
  files state it, in `hmm_fit.training_iterations`: 150 for the non-repeated movie, 100 for the other three.
- Stationary weights w = sum_b P(a|b) w(b): Methods, Model specification.
- Viterbi path: Methods; Supplement 2.f.
- Several stretches of time (blocks, the non-repeated parts): each stretch starts from the initial distribution, which is
  the average over the stretches. The paper does not discuss this; a standard choice for several sequences.
- Numerics: probabilities are floored at 1e-100. The iterations of the fit run in single precision (_estep_fast);
  posteriors, held-out likelihoods and word probabilities are computed in double precision (_estep). In the forward and backward passes, terms with a normalized weight
  below 1e-14 are skipped (and the step is done again in full whenever the kept mass falls below 1e-2), and values
  below 1e-60 are set to zero. A numerical choice that cannot change a result.
"""

import io
import os
import zipfile
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")                  # many small fits run side by side

import numpy as np
import scipy.io as sio
from numba import njit
from scipy.special import expit, gammaln
from threadpoolctl import threadpool_limits

DATASET = "dryad:1f1rc/1813"
MD5 = "f34c92b51f2abcc3ff965500176ff9fc"          # the digest Dryad lists for the one file (an MD5)
# Dryad needs a token to download, so the registry stages the pinned version at tmp/dryad/<id>/<version>/ and the
# notebooks read it there, in place (docs/archives/dryad.md, "Staged, not streamed").
ARCHIVE = Path(os.sep).joinpath("tmp", "dryad", "1f1rc", "1813", "error_robust_mode_data.zip")
BIN = 200                                          # samples in 20 ms at 10 kHz
ETA = 0.002


# --- loading ------------------------------------------------------------------------------------------------------

def load_mat(name):
    """One .mat file of the archive, read from the zip into memory."""
    with zipfile.ZipFile(ARCHIVE) as z:
        raw = z.read("mode_paper_data/" + name)
    return sio.loadmat(io.BytesIO(raw), squeeze_me=True, struct_as_record=False)


def ints(x):
    return np.atleast_1d(np.asarray(x)).astype(np.int64)


def words(trains, start, n_bins):
    """cells x bins, True when the cell fires at least once in the 20 ms bin; bin 0 starts at sample `start`."""
    X = np.zeros((len(trains), n_bins), bool)
    for i, s in enumerate(trains):
        b = (ints(s) - start) // BIN
        X[i, b[(b >= 0) & (b < n_bins)]] = True
    return X


class Rec:
    """One recording: trains (cells used), X (cells x bins), repeats (start samples), n_rep_bins, nonrep (bool per bin)."""


def load_recording(name):
    d = load_mat(f"{name}/data.mat")["data"]
    r = Rec()
    r.name, r.d = name, d
    trains = [ints(s) for s in d.spike_times.all_spike_times]
    if name == "unique_natural_movie":
        trains = [ints(s) for s in d.spike_times.fit_spike_times]      # the 30 min the authors fitted
        r.trains, r.X = trains, words(trains, 0, 90000)
        return r
    if hasattr(d.spike_times, "cells_used"):
        trains = [trains[i - 1] for i in ints(d.spike_times.cells_used)]
    b, e = ints(d.stimulus.repeat_begin_times), ints(d.stimulus.repeat_end_times)
    r.all_begin, r.all_end = b, e
    if name == "randomly_moving_bar":                                  # keep the 108 repeats of 60 s
        long = (e - b) > 300000
        b, e = b[long], e[long]
    n = max(int(t.max()) for t in trains) // BIN + 1
    r.trains, r.X, r.begin, r.end = trains, words(trains, 0, n), b, e
    r.n_rep_bins = int((e - b).min() // BIN)
    r.rep_bins = (b // BIN)[:, None] + np.arange(r.n_rep_bins)
    r.rep_bins = r.rep_bins[r.rep_bins[:, -1] < n]
    r.nonrep = np.ones(n, bool)
    for bb, ee in zip(r.all_begin, r.all_end):
        r.nonrep[bb // BIN: ee // BIN + 1] = False
    return r


def aligned_repeats(r):
    """repeats x cells x bins, binned from each repeat's own first sample. In r.rep_bins the repeats are cut from one
    20 ms grid over the whole recording, so that their onsets can differ by up to one bin."""
    return np.array([words(r.trains, b, r.n_rep_bins) for b in r.begin[:len(r.rep_bins)]])


def segments(mask):
    """Start flags, within the selected bins, of each contiguous stretch of a boolean mask over time."""
    t = np.flatnonzero(mask)
    return np.r_[True, np.diff(t) > 1]


def csr(X):
    """Active cells of each bin, as (pointers, indices)."""
    t, i = np.nonzero(X.T)
    return np.r_[0, np.cumsum(np.bincount(t, minlength=X.shape[1]))].astype(np.int64), i.astype(np.int64)


# --- the model ----------------------------------------------------------------------------------------------------

@njit(cache=True, fastmath=False)
def _log_emission(ptr, idx, G, h, par, J):
    """log Q_a(word) for every bin and mode, from the exponential form of the tree (Supplement Eq. 20)."""
    T, (N, M) = len(ptr) - 1, h.shape
    on = np.zeros(N + 1)
    out = np.empty((T, M))
    for t in range(T):
        row = out[t]
        row[:] = G
        a, b = ptr[t], ptr[t + 1]
        for q in range(a, b):
            on[idx[q]] = 1.0
        for q in range(a, b):
            i = idx[q]
            hi, pi, Ji = h[i], par[i], J[i]
            for m in range(M):
                row[m] += hi[m] + Ji[m] * on[pi[m]]
        for q in range(a, b):
            on[idx[q]] = 0.0
    return out


@njit(cache=True, fastmath={"contract", "reassoc", "nsz"})
def _estep(logQ, A, w0, start, ptr, idx, N, want_pairs, eps=1e-14):
    """Forward-backward (Supplement Eqs. 6 to 11) and the weighted sums of the M-step (Eqs. 13, 16 and 17)."""
    T, M = logQ.shape
    F = np.empty((T, M))
    E = np.empty((T, M))
    ll = 0.0
    for t in range(T):
        mx = logQ[t].max()
        Et, Ft = E[t], F[t]
        for m in range(M):
            z = logQ[t, m] - mx
            Et[m] = np.exp(z) if z > -200.0 else 0.0
        s = 0.0
        for full in range(2):
            if start[t]:
                Ft[:] = w0
            else:
                Ft[:] = 0.0
                for b in range(M):
                    f = F[t - 1, b]
                    if f > eps or full:
                        Ab = A[b]
                        for m in range(M):
                            Ft[m] += f * Ab[m]
            s = 0.0
            for m in range(M):
                Ft[m] *= Et[m]
                s += Ft[m]
            if s > 1e-2 or start[t]:
                break
        ll += np.log(s) + mx
        for m in range(M):
            z = Ft[m] / s
            Ft[m] = z if z > 1e-60 else 0.0
    AT = A.T.copy()
    B = np.ones(M)
    v = np.empty(M)
    post = np.empty((T, M))
    xi = np.zeros((M, M))
    w = np.zeros(M)
    n0 = np.zeros(M)
    for t in range(T - 1, -1, -1):
        s = 0.0
        for m in range(M):
            post[t, m] = F[t, m] * B[m]
            s += post[t, m]
        for m in range(M):
            post[t, m] /= s
            w[m] += post[t, m]
        if start[t]:
            n0 += post[t]
            B[:] = 1.0
            continue
        s = 0.0
        for m in range(M):
            v[m] = E[t, m] * B[m]
            s += v[m]
        for m in range(M):
            z = v[m] / s
            v[m] = z if z > 1e-60 else 0.0
        Fp = F[t - 1]
        for full in range(2):
            B[:] = 0.0
            for m in range(M):
                if v[m] > eps or full:
                    vm, Am = v[m], AT[m]
                    for b in range(M):
                        B[b] += vm * Am[b]
            s = 0.0
            for b in range(M):
                s += Fp[b] * B[b]
            if s > 1e-2:
                break
        for b in range(M):
            f = F[t - 1, b] / s
            if f > eps:
                xb = xi[b]
                for m in range(M):
                    xb[m] += f * v[m]
    S1 = np.zeros((M, N))
    S2 = np.zeros((M if want_pairs else 1, N, N))
    for t in range(T):
        for m in range(M):
            p = post[t, m]
            if p > eps:
                for q in range(ptr[t], ptr[t + 1]):
                    i = idx[q]
                    S1[m, i] += p
                    if want_pairs:
                        for r in range(ptr[t], q):
                            S2[m, i, idx[r]] += p
    return ll / T, post, xi * 1.0, w, n0, S1, S2


@njit(cache=True)
def _forward_ll(logQ, A, w0, start):
    """Log-likelihood per bin by the forward pass alone (Eq. 10), in logs where a bin would underflow: a held-out word
    can hold a cell that never fired in any mode the path can be in."""
    T, M = logQ.shape
    f = np.empty(M)
    pred = np.empty(M)
    ll = 0.0
    for t in range(T):
        if start[t]:
            pred[:] = w0
        else:
            pred[:] = 0.0
            for b in range(M):
                if f[b] > 0:
                    for m in range(M):
                        pred[m] += f[b] * A[b, m]
        best = -np.inf
        for m in range(M):
            f[m] = np.log(pred[m]) + logQ[t, m] if pred[m] > 0 else -np.inf
            best = max(best, f[m])
        s = 0.0
        for m in range(M):
            f[m] = np.exp(f[m] - best)
            s += f[m]
        ll += np.log(s) + best
        for m in range(M):
            f[m] /= s
    return ll / T


@njit(cache=True, fastmath={"contract", "reassoc", "nsz"})
def _estep_fast(logQ, A, w0, start, ptr, idx, N, want_pairs):
    """As _estep, in single precision with BLAS products, for the iterations of the fit."""
    T, M = logQ.shape
    A4 = A.astype(np.float32)
    AT = A4.T.copy()
    w4 = w0.astype(np.float32)
    F = np.empty((T, M), np.float32)
    V = np.empty((T, M), np.float32)
    post = np.empty((T, M), np.float32)
    tiny = np.float32(1e-30)
    ll = 0.0
    for t in range(T):
        lq, Et = logQ[t], V[t]
        mx = lq.max()
        for m in range(M):
            Et[m] = np.exp(np.float32(max(lq[m] - mx, -80.0)))
        f = w4.copy() if start[t] else np.dot(AT, F[t - 1])
        s = 0.0
        for m in range(M):
            f[m] *= Et[m]
            s += f[m]
        ll += np.log(s) + mx
        r = np.float32(1.0 / s)
        Ft = F[t]
        for m in range(M):
            z = f[m] * r
            Ft[m] = z if z > tiny else np.float32(0.0)
    B = np.ones(M, np.float32)
    w = np.zeros(M)
    n0 = np.zeros(M)
    for t in range(T - 1, -1, -1):
        Ft, Vt, Pt = F[t], V[t], post[t]
        s = 0.0
        for m in range(M):
            Pt[m] = Ft[m] * B[m]
            s += Pt[m]
        r = np.float32(1.0 / s)
        for m in range(M):
            Pt[m] *= r
            w[m] += Pt[m]
        if start[t]:
            n0 += Pt
            B[:] = np.float32(1.0)
            Vt[:] = np.float32(0.0)
            continue
        s = 0.0
        for m in range(M):
            Vt[m] *= B[m]
            s += Vt[m]
        r = np.float32(1.0 / s)
        for m in range(M):
            z = Vt[m] * r
            Vt[m] = z if z > tiny else np.float32(0.0)
        B = np.dot(A4, Vt)
        s = 0.0
        Fp = F[t - 1]
        for m in range(M):
            s += Fp[m] * B[m]
        r = np.float32(1.0 / s)
        for m in range(M):
            Vt[m] *= r
    xi = np.zeros((M, M))
    for a in range(1, T, 20000):
        b = min(a + 20000, T)
        xi += np.dot(F[a - 1:b - 1].T, V[a:b])
    S1 = np.zeros((M, N))
    S2 = np.zeros((M if want_pairs else 1, N, N))
    for t in range(T):
        for m in range(M):
            p = post[t, m]
            if p > 1e-8:
                for q in range(ptr[t], ptr[t + 1]):
                    i = idx[q]
                    S1[m, i] += p
                    if want_pairs:
                        for r2 in range(ptr[t], q):
                            S2[m, i, idx[r2]] += p
    return ll / T, post, xi, w, n0, S1, S2


@njit(cache=True)
def _find(root, i):
    while root[i] != i:
        root[i] = root[root[i]]
        i = root[i]
    return i


@njit(cache=True)
def _trees(m, C, eta, tree):
    """Regularized pair probabilities (Eq. 27), Kruskal's tree on the mutual information, and the parameters of the
    exponential form (Eqs. 21 to 23), with each edge kept at the child (parent N = no edge)."""
    M, N = m.shape
    G = np.zeros(M)
    h = np.zeros((N, M))
    J = np.zeros((N, M))
    par = np.full((N, M), N, np.int64)
    Cedge = np.zeros((N, M))
    for a in range(M):
        for i in range(N):
            G[a] += np.log(1 - m[a, i])
            h[i, a] = np.log(m[a, i]) - np.log(1 - m[a, i])
        if not tree:
            continue
        ei, ej, ew, ec = [0][:0], [0][:0], [0.0][:0], [0.0][:0]
        for i in range(N):
            for j in range(i):
                cov = C[a, i, j] - m[a, i] * m[a, j]
                if abs(cov) > eta:
                    c = C[a, i, j] - eta if cov > 0 else C[a, i, j] + eta
                    mi, mj = m[a, i], m[a, j]
                    p = (c, mi - c, mj - c, 1 - mi - mj + c)
                    if min(p) <= 0:
                        continue
                    q = (mi * mj, mi * (1 - mj), (1 - mi) * mj, (1 - mi) * (1 - mj))
                    I = 0.0
                    for z in range(4):
                        I += p[z] * np.log(p[z] / q[z])
                    ei.append(i); ej.append(j); ew.append(I); ec.append(c)
        if len(ew) == 0:
            continue
        order = np.argsort(-np.array(ew))
        root = np.arange(N)
        nb = [[0] for _ in range(N)]
        nc = [[0.0] for _ in range(N)]
        for z in order:
            i, j = ei[z], ej[z]
            ri, rj = _find(root, i), _find(root, j)
            if ri != rj:
                root[ri] = rj
                nb[i].append(j); nb[j].append(i); nc[i].append(ec[z]); nc[j].append(ec[z])
        seen = np.zeros(N, np.bool_)
        for s in range(N):
            if seen[s]:
                continue
            seen[s] = True
            stack = [s]
            while len(stack):
                i = stack.pop()
                for z in range(1, len(nb[i])):
                    j = nb[i][z]
                    if seen[j]:
                        continue
                    seen[j] = True
                    c = nc[i][z]
                    mi, mj = m[a, i], m[a, j]
                    p11, p10, p01, p00 = c, mi - c, mj - c, 1 - mi - mj + c
                    par[j, a], Cedge[j, a] = i, c
                    J[j, a] = np.log(p00) + np.log(p11) - np.log(p01) - np.log(p10)
                    G[a] += np.log(p00) - np.log(1 - mi) - np.log(1 - mj)
                    h[i, a] += np.log(p10) - np.log(p00) - np.log(mi) + np.log(1 - mi)
                    h[j, a] += np.log(p01) - np.log(p00) - np.log(mj) + np.log(1 - mj)
                    stack.append(j)
    return G, h, par, J, Cedge


@njit(cache=True)
def _viterbi(logQ, logA, logw0, start):
    T, M = logQ.shape
    back = np.zeros((T, M), np.int16)
    mu = np.zeros(M)
    new = np.zeros(M)
    for t in range(T):
        if start[t]:
            best, k = 0.0, 0
            if t > 0:
                k = np.argmax(mu)
            for m in range(M):
                back[t, m] = k
                new[m] = logw0[m] + logQ[t, m]
        else:
            new[:] = -np.inf
            for b in range(M):
                x = mu[b]
                for m in range(M):
                    y = x + logA[b, m]
                    if y > new[m]:
                        new[m] = y
                        back[t, m] = b
            for m in range(M):
                new[m] += logQ[t, m]
        mu[:] = new - new.max()
    path = np.empty(T, np.int64)
    path[T - 1] = np.argmax(mu)
    for t in range(T - 1, 0, -1):
        path[t - 1] = back[t, path[t]]
    return path


class TreeHMM:
    """A fitted model. m: modes x cells; A[b, a] = P(a now | b before); w: stationary weights."""

    def __init__(self, m, A, w0, C=None, tree=True, eta=ETA):
        self.tree, self.eta = tree, eta
        self.m = np.clip(m, 1e-100, 1 - 1e-10)
        self.A, self.w0 = A, w0
        self.M, self.N = self.m.shape
        self.G, self.h, self.par, self.J, self.Cedge = _trees(self.m, C if C is not None else np.zeros((1, 1, 1)), eta,
                                                              tree and C is not None)

    @property
    def w(self):
        if self.M == 1:
            return np.ones(1)
        K = np.vstack([self.A.T - np.eye(self.M), np.ones(self.M)])
        w = np.linalg.lstsq(K, np.r_[np.zeros(self.M), 1.0], rcond=None)[0]
        w = np.clip(w, 0, None)
        return w / w.sum()

    def log_emission(self, X):
        return _log_emission(*csr(X), self.G, self.h, self.par, self.J)

    def posterior(self, X, start=None):
        """(log-likelihood per bin, posterior bins x modes); stretches start from w0."""
        p, i = csr(X)
        r = _estep(self.log_emission(X), self.A, self.w0, _start(X, start), p, i, self.N, False, 0.0)
        return r[0], r[1]

    def hmm_loglik(self, X, start=None):
        """Log-likelihood per bin of new data under the full HMM, each stretch starting from the stationary weights."""
        return _forward_ll(self.log_emission(X), self.A, self.w, _start(X, start))

    def log_word(self, X):
        """Natural log probability of each column of X under the stationary mixture."""
        L = self.log_emission(X) + np.log(np.maximum(self.w, 1e-300))
        mx = L.max(1)
        return mx + np.log(np.exp(L - mx[:, None]).sum(1))

    def viterbi(self, X, start=None):
        return _viterbi(self.log_emission(X), np.log(np.maximum(self.A, 1e-300)), np.log(np.maximum(self.w0, 1e-300)),
                        _start(X, start))

    def entropy_bits(self):
        """Entropy of each mode's emission distribution (Methods, Entropy of emission distributions)."""
        H = lambda p: -(p * np.log2(p) + (1 - p) * np.log2(1 - p))
        S = H(self.m).sum(1)
        for a in range(self.M):
            for j in np.flatnonzero(self.par[:, a] < self.N):
                i, c = self.par[j, a], self.Cedge[j, a]
                mi, mj = self.m[a, i], self.m[a, j]
                p = np.array([c, mi - c, mj - c, 1 - mi - mj + c])
                q = np.array([mi * mj, mi * (1 - mj), (1 - mi) * mj, (1 - mi) * (1 - mj)])
                S[a] -= (p * np.log2(p / q)).sum()
        return S

    def sample(self, n, rng, modes=None):
        """cells x n words drawn from the stationary mixture."""
        a = rng.choice(self.M, n, p=self.w) if modes is None else modes
        X = np.zeros((self.N, n), bool)
        for k in np.unique(a):
            t = np.flatnonzero(a == k)
            done = np.zeros(self.N, bool)
            order = []
            while len(order) < self.N:                      # parents before children
                for i in np.flatnonzero(~done):
                    p = self.par[i, k]
                    if p == self.N or done[p]:
                        done[i] = True
                        order.append(i)
            for i in order:
                p = self.par[i, k]
                if p == self.N:
                    pr = np.full(len(t), self.m[k, i])
                else:
                    c, mi, mp = self.Cedge[i, k], self.m[k, i], self.m[k, p]
                    pr = np.where(X[p, t], c / mp, (mi - c) / (1 - mp))
                X[i, t] = rng.random(len(t)) < pr
        return X

    def moments(self):
        """Mean, second and (as a function) third raw moments of the stationary mixture are left to sampling; the
        pairwise covariance within each mode follows Supplement Eq. 31. Returns mean and raw second moments."""
        mean = self.w @ self.m
        S = np.zeros((self.N, self.N))
        for a in range(self.M):
            S += self.w[a] * (np.outer(self.m[a], self.m[a]) + self.mode_cov(a))
        return mean, S

    def mode_cov(self, a):
        """Covariance within mode a: the product of the edge correlations along the tree (Eq. 31)."""
        N, m = self.N, self.m[a]
        v = m * (1 - m)
        R = np.eye(N)
        done = []
        left = set(range(N))
        while left:
            for j in sorted(left):
                p = self.par[j, a]
                if p == N:
                    done.append(j); left.discard(j)
                elif p in done:
                    rho = (self.Cedge[j, a] - m[j] * m[p]) / np.sqrt(v[j] * v[p])
                    row = R[p, done] * rho
                    R[j, done] = row
                    R[done, j] = row
                    done.append(j); left.discard(j)
        C = R * np.sqrt(np.outer(v, v))
        return C


def _start(X, start):
    if start is None:
        start = np.zeros(X.shape[1], bool)
    start = np.asarray(start, bool).copy()
    start[0] = True
    return start


def fit(X, M, seed, iters, start=None, tree=True, eta=ETA, fixed_m=None, snapshots=(), init=None):
    """Baum-Welch from the paper's start. Returns the model, with .trace (training log-likelihood per bin at each
    iteration) and .snap (the models at the iterations in `snapshots`)."""
    rng = np.random.default_rng(seed)
    N = X.shape[0]
    p, i = csr(X)
    start = _start(X, start)
    if fixed_m is None:
        model = TreeHMM(rng.uniform(0.45, 0.55, (M, N)), np.full((M, M), 1 / M), np.full(M, 1 / M), None, tree, eta)
    else:
        model = TreeHMM(fixed_m, np.full((M, M), 1 / M), np.full(M, 1 / M), None, False, eta)
    trace, snap = [], {}
    for it in range(iters):
        logQ = _log_emission(p, i, model.G, model.h, model.par, model.J)
        ll, _, xi, w, n0, S1, S2 = _estep_fast(logQ, model.A, model.w0, start, p, i, N, tree and fixed_m is None)
        trace.append(ll)
        rows = xi * model.A                                       # xi holds f*v, the transition factor is applied here
        tot = rows.sum(1, keepdims=True)
        A = np.where(tot > 0, rows / np.where(tot > 0, tot, 1), 1 / M)
        A[A < 1e-60] = 0.0                                        # keeps the arithmetic out of subnormal numbers
        w0 = n0 / n0.sum()
        if fixed_m is None:
            ww = np.where(w > 0, w, 1)[:, None]
            C = S2 / ww[:, :, None] if tree else None
            model = TreeHMM(S1 / ww, A, w0, C, tree, eta)
        else:
            model.A, model.w0 = A, w0
        if it + 1 in snapshots:
            snap[it + 1] = model
    model.trace, model.snap = np.array(trace), snap
    return model


def deposited(d):
    """The model the authors deposited in `hmm_fit`. Their transition matrix has columns that sum to 1, so it is turned
    to A[before, now]. Their J holds the couplings of the tree edges (Supplement Eq. 23), from which the pair
    probability C of each edge follows by solving Eq. 24, a quadratic in C."""
    p = d.hmm_fit.params
    m = np.clip(np.array([q.m for q in p.mode_params], float), 1e-100, 1 - 1e-10)
    A = np.asarray(p.transition_matrix, float).T
    A = A / A.sum(1, keepdims=True)
    C = np.einsum("ai,aj->aij", m, m)
    for a, q in enumerate(p.mode_params):
        J = np.asarray(q.J, float)
        for i, j in zip(*np.nonzero(J)):
            mi, mj, x = m[a, i], m[a, j], np.exp(J[i, j])
            # (1 - mi - mj + c) c = x (mi - c)(mj - c)
            qa, qb, qc = 1 - x, 1 - mi - mj + x * (mi + mj), -x * mi * mj
            roots = np.roots([qa, qb, qc]) if abs(qa) > 1e-12 else np.array([-qc / qb])
            roots = roots[(np.abs(roots.imag) < 1e-12) & (roots.real > 0) & (roots.real < min(mi, mj))].real
            if len(roots):
                C[a, i, j] = C[a, j, i] = roots[0]
    return TreeHMM(m, A, np.full(len(m), 1 / len(m)), C, True, 1e-17)


# --- measures -----------------------------------------------------------------------------------------------------

def entropy2(p):
    p = np.clip(p, 1e-300, 1)
    q = np.clip(1 - p, 1e-300, 1)
    return -p * np.log2(p) - (1 - p) * np.log2(q)


def efficiency(r):
    """Information efficiency from r(t), last axis time (Methods, Information efficiency); nan when never active."""
    s = entropy2(r.mean(-1))
    ok = s > 1e-12
    return np.where(ok, (s - entropy2(r).mean(-1)) / np.where(ok, s, 1), np.nan)


def mode_rates(path, rep_bins, M):
    q = path[rep_bins]
    return np.array([(q == a).mean(0) for a in range(M)])


def max_entropy_bits(N, k):
    return (gammaln(N + 1) - gammaln(N - k + 1) - gammaln(k + 1)) / np.log(2)


def unique_words(X):
    """(unique words as cells x words, counts, word index of each bin)."""
    b = np.packbits(X, axis=0).T
    v = np.ascontiguousarray(b).view(np.dtype((np.void, b.shape[1]))).ravel()
    _, first, inv, n = np.unique(v, return_index=True, return_inverse=True, return_counts=True)
    return X[:, first], n, inv.ravel()


# --- running fits side by side, folds -------------------------------------------------------------------------------

BLOCK = 500          # bins (10 s) in a block of the block-wise folds. The paper gives no length: a standard choice.
DATA = {}            # arrays the worker processes inherit


def seed_of(claim):
    """The claim's seed (docs/protocol.md, Author, step 3)."""
    return zlib.crc32(f"prentice-2016/{claim}".encode())


def fold_ids(T, k, rng, how):
    """Fold of each bin: "blocks" assigns 10 s blocks at random, "bins" single bins, in equal numbers."""
    n = int(np.ceil(T / BLOCK)) if how == "blocks" else T
    f = rng.permutation(np.arange(n) % k)
    return np.repeat(f, BLOCK)[:T] if how == "blocks" else f


def fold_ids_repeats(rec, k, rng):
    """Folds of a recording with repeats that keep the repeats together: the clip is cut in k equal pieces, each given
    to one fold in all its repeats, and the non-repeated bins are assigned in 10 s blocks. No test word then has its
    other repeats in the training data. Not in the paper; a control for the leak of ordinary folds."""
    f = fold_ids(len(rec.nonrep), k, rng, "blocks")
    piece = rng.permutation(k)[np.arange(rec.n_rep_bins) * k // rec.n_rep_bins]
    for a, b in zip(rec.all_begin // BIN, rec.all_end // BIN + 1):
        b = min(b, len(f))
        f[a:b] = piece[np.minimum(np.arange(b - a), rec.n_rep_bins - 1)]
    return f


def fit_job(job):
    """Fit one model. job: data (key of DATA), M, seed, iters, and optionally train and test (bin masks), start (flags
    of the whole recording), cells, tree, keep, snapshots. Test likelihoods are per bin, in nats."""
    X, start = DATA[job["data"]], job.get("start")
    if job.get("cells") is not None:
        X = X[job["cells"]]
    T = X.shape[1]
    base = np.zeros(T, bool) if start is None else start
    train = np.ones(T, bool) if job.get("train") is None else job["train"]

    def part(mask):
        t = np.flatnonzero(mask)
        s = np.r_[True, np.diff(t) > 1] if job.get("how", "blocks") == "blocks" else np.zeros(len(t), bool)
        return X[:, mask], s | np.isin(t, np.flatnonzero(base))

    Xa, sa = part(train)
    half = job["iters"] // 2                               # the claims file asks for the result at half the iterations
    m = fit(Xa, job["M"], job["seed"], job["iters"], sa, tree=job.get("tree", True), snapshots=(half, *job.get("snapshots", ())))
    out = {k: job.get(k) for k in ("name", "M", "fold", "how", "data", "seed", "tree")}
    out["train"] = m.trace[-1]
    if job.get("test") is not None:
        Xb, sb = part(job["test"])
        for q, end in ((m, ""), (m.snap[half], "_half")):
            out["hmm" + end], out["mix" + end] = q.hmm_loglik(Xb, sb), q.log_word(Xb).mean()
    if job.get("keep"):
        out["model"] = m
    return out


def _one_thread():
    global _LIMIT
    _LIMIT = threadpool_limits(1)


def run_jobs(jobs, func=fit_job, workers=4):
    """Run the jobs in processes, the longest first, and return the results in the order given."""
    order = sorted(range(len(jobs)), key=lambda i: -(jobs[i].get("M", 1) if isinstance(jobs[i], dict) else 0))
    with ProcessPoolExecutor(workers, initializer=_one_thread) as ex:
        res = list(ex.map(func, [jobs[i] for i in order]))
    out = [None] * len(jobs)
    for i, r in zip(order, res):
        out[i] = r
    return out


def cv_jobs(data, T, Ms, k, how, seed, iters, start=None, folds=None, ids=None, **more):
    """The jobs of one k-fold cross-validation over Ms (the same folds and start for every M). ids: the fold of each bin,
    when it is not one of the two of fold_ids."""
    f = fold_ids(T, k, np.random.default_rng(seed), how) if ids is None else ids
    return [dict(data=data, M=M, fold=j, how=how, seed=seed + 1, iters=iters, start=start, train=f != j, test=f == j, **more)
            for j in (range(k) if folds is None else folds) for M in Ms]


def report(res, label, sd=False, half=True):
    """Print the average over folds of the test log-likelihood less its maximum over M, for both likelihoods, and the
    best M at half the iterations. Returns, for each likelihood, (Ms, average, standard deviation over folds)."""
    out = {}
    for key, nm in (("hmm", "(a) full HMM"), ("mix", "(b) mixture ")):
        Ms, L = cv_table(res, key)
        D = L - L.max(1, keepdims=True)
        m, s = D.mean(0), D.std(0)
        best = m.argmax()
        plateau = Ms[m >= m[best] - max(s[best], 1e-12)]
        h = cv_table(res, key + "_half")[1]
        print(f"{label:22s} {nm}: best M {Ms[best]:3d} | " + "  ".join(f"{a}: {b:.4f}" for a, b in zip(Ms, m))
              + (f" | per fold {Ms[L.argmax(1)]} | within 1 sd ({s[best]:.4f}): {plateau.min()} to {plateau.max()}" if sd else "")
              + (f" | at half the iterations: {Ms[(h - h.max(1, keepdims=True)).mean(0).argmax()]}" if half else ""))
        out[key] = (Ms, m, s)
    return out


def cv_table(res, key):
    """(Ms, folds x Ms array) of a likelihood."""
    Ms, fs = sorted({r["M"] for r in res}), sorted({r["fold"] for r in res})
    t = {(r["fold"], r["M"]): r[key] for r in res}
    return np.array(Ms), np.array([[t[f, M] for M in Ms] for f in fs])


# --- the checkerboard ------------------------------------------------------------------------------------------------

LAGS = 30            # frames averaged before a bin (500 ms): the length of the deposited averages, stas.mat and hmm_btas.mat


class Checkerboard:
    """Stimulus frames (non-repeated stretches only) and, for each non-repeated bin with LAGS frames before it, the
    index of the last frame shown before the end of the bin."""

    def __init__(self, rec):
        s = load_mat("white_noise_checkerboard/aux_data/stim.mat")
        self.S = s["frames"].reshape(1600, -1, order="F").T                    # frames x checks (row + 40 col)
        self.peak = ints(s["peak_times"])
        bins = np.flatnonzero(rec.nonrep)
        f = np.searchsorted(self.peak, (bins + 1) * BIN, side="right") - 1
        run = np.cumsum(np.r_[0, np.diff(self.peak) > 1000])                    # stretch each frame belongs to
        ok = f >= LAGS
        ok[ok] = (run[f[ok] - LAGS + 1] == run[f[ok]]) & ((bins[ok] + 1) * BIN - self.peak[f[ok]] < 400)
        self.bins, self.frame = bins[ok], f[ok]

    def filtered(self, k, t):
        """The stimulus (+1 / -1) filtered in time by t (one weight per lag) before each of the bins k: len(k) x 1600.
        Its average over a mode's bins is the spatial part of the mode's average for that temporal profile."""
        Z = np.zeros((len(k), 1600), np.float32)
        for l in range(LAGS):
            Z += np.float32(t[l]) * (self.S[self.frame[k] - l].astype(np.float32) * 2 - 1)
        return Z

    def triggered(self, W):
        """Average stimulus (+1 / -1) at each lag before the bins: W is bins x units; returns units x LAGS x 40 x 40."""
        nF = len(self.S)
        C = np.zeros((nF, W.shape[1]), np.float32)
        np.add.at(C, self.frame, W.astype(np.float32))
        out = np.zeros((W.shape[1], LAGS, 1600), np.float32)
        for a in range(0, nF, 10000):
            S = self.S[a:a + 10000].astype(np.float32) * 2 - 1
            for l in range(LAGS):
                c = C[a + l:a + 10000 + l]
                out[:, l] += c.T @ S[:len(c)]
        out /= np.maximum(W.sum(0), 1)[:, None, None]
        return out.reshape(-1, LAGS, 40, 40).transpose(0, 1, 3, 2)              # [row, col]


def ln_model(cb, sta, spikes):
    """LN model of Methods, Linear-nonlinear modeling: the STA within 7 x 7 checks of its peak, logistic nonlinearity,
    gain and threshold by maximum likelihood (Newton). spikes: bins of cb x cells. Returns spike probabilities."""
    P = np.empty(spikes.shape, np.float32)
    par = np.empty((spikes.shape[1], 2))
    for i in range(spikes.shape[1]):
        K = sta[i]
        _, r, c = np.unravel_index(np.abs(K).argmax(), K.shape)
        rr, cc = np.arange(max(r - 3, 0), min(r + 4, 40)), np.arange(max(c - 3, 0), min(c + 4, 40))
        px = (rr[:, None] + 40 * cc[None, :]).ravel()
        Kp = K[:, rr[:, None], cc[None, :]].reshape(LAGS, -1)
        S = cb.S[:, px].astype(np.float32) * 2 - 1
        g = np.zeros(len(S), np.float32)
        for l in range(LAGS):
            g[l:] += S[:len(S) - l] @ Kp[l]
        x = g[cb.frame].astype(float)
        x = (x - x.mean()) / x.std()
        y = spikes[:, i].astype(float)
        if y.sum() == 0:                                            # a cell silent in these bins stays silent
            P[:, i], par[i] = 0, np.nan
            continue
        b = np.array([np.log((y.mean() + 1e-9) / (1 - y.mean())), 0.0])
        ll = lambda b: (y * (b[0] + b[1] * x) - np.logaddexp(0, b[0] + b[1] * x)).sum()
        for _ in range(100):
            p = expit(b[0] + b[1] * x)
            v = p * (1 - p)
            H = np.array([[v.sum(), (v * x).sum()], [(v * x).sum(), (v * x * x).sum()]]) + 1e-6 * np.eye(2)
            step = np.linalg.solve(H, [(y - p).sum(), ((y - p) * x).sum()])
            now = ll(b)
            while ll(b + step) < now and np.abs(step).max() > 1e-9:          # halve a step that overshoots
                step = step / 2
            b = b + step
            if np.abs(step).max() < 1e-7:
                break
        P[:, i], par[i] = expit(b[0] + b[1] * x), b
    return P, par


# --- discriminability (Figure 8) --------------------------------------------------------------------------------------

def dprime_matrix(sets, spread="pooled", singular="pinv", ridge=1e-3):
    """d' of every pair of word sets along Fisher's discriminant (S1 + S2)^-1 (mu1 - mu2). sets: list of cells x words.
    spread: "pooled" (within-mode variance pooled over the words of both) or "mean" (root of the mean of the two
    variances). singular: "pinv" or "ridge" (ridge times the mean variance added to the diagonal)."""
    k, N = len(sets), sets[0].shape[0]
    mu = np.array([s.mean(1) for s in sets])
    n = np.array([s.shape[1] for s in sets])
    cov = np.array([np.cov(s, bias=True) if s.shape[1] > 1 else np.zeros((N, N)) for s in sets])
    D = np.full((k, k), np.nan)
    for a in range(k):
        for b in range(a):
            if spread == "pooled":
                S = (n[a] * cov[a] + n[b] * cov[b]) / (n[a] + n[b])
            else:
                S = (cov[a] + cov[b]) / 2
            d = mu[a] - mu[b]
            if singular == "pinv":
                e, U = np.linalg.eigh(S)
                keep = e > 1e-10 * e[-1]
                q = U.T @ d
                # directions with no variance in either set are outside the pseudo-inverse
                w = U[:, keep] @ (q[keep] / e[keep])
            else:
                w = np.linalg.solve(S + ridge * np.trace(S) / N * np.eye(N), d)
            D[a, b] = D[b, a] = abs(w @ d) / np.sqrt(w @ S @ w)
    return D


def mode_word_sets(X, path, M, drop_transitions=True):
    """Unique words assigned to each mode by the path, without the bins within one bin of a transition (Figure 8)."""
    keep = np.ones(len(path), bool)
    if drop_transitions:
        ch = np.flatnonzero(np.diff(path))
        keep[ch] = keep[ch + 1] = False
    return [unique_words(X[:, keep & (path == a)])[0].astype(float) if (keep & (path == a)).any() else
            np.zeros((len(X), 0)) for a in range(M)]


# --- K-pairwise maximum entropy model and reliable interactions model (Figure 6) ------------------------------------------

@njit(cache=True)
def _gibbs(X, h, J, V, sweeps, seed):
    """Gibbs sampling of P(s) ~ exp(h.s + sum_{i<j} J s s + V(k)), one row of X (chains x cells) per chain, in place."""
    np.random.seed(seed)
    C, N = X.shape
    for c in range(C):
        f = h.copy()
        k = 0
        for i in range(N):
            if X[c, i]:
                k += 1
                f += J[i]
        for _ in range(sweeps):
            for i in range(N):
                r = k - X[c, i]
                x = f[i] + V[r + 1] - V[r]
                new = np.random.random() * (1 + np.exp(-x)) < 1
                if new != X[c, i]:
                    if new:
                        f += J[i]
                        k += 1
                    else:
                        f -= J[i]
                        k -= 1
                    X[c, i] = new


def fit_kpairwise(X, seed, steps=600, chains=20000):
    """K-pairwise maximum entropy model: means, pairwise moments and P(k) (Results, paragraph on Figure 6, after the
    paper's reference 25). The paper gives no algorithm. Assumed here: gradient ascent on the likelihood with persistent
    Gibbs chains, each parameter's step scaled by the variance of its statistic, with a decreasing step; the
    normalization from the frequency of the silent word in samples, whose energy is 0, as reference 25 does; pairs never
    seen together get half a count, as their coupling would otherwise run to minus infinity."""
    N, T = X.shape
    Xf = X.astype(np.float32)
    mean = Xf.mean(1).astype(float)
    pair = (Xf @ Xf.T).astype(float) / T
    k = X.sum(0)
    Pk = np.bincount(k, minlength=N + 1) / T
    kmax = int(k.max())
    mean = np.maximum(mean, 0.5 / T)
    pair = np.maximum(pair, 0.5 / T)
    h = np.log(mean / (1 - mean))
    J = np.zeros((N, N))
    V = np.zeros(N + 2)
    V[kmax + 1:] = -50.0
    S = (np.random.default_rng(seed).random((chains, N)) < mean).astype(np.int8)
    off = ~np.eye(N, dtype=bool)
    hist = []
    ha, Ja, Va, na = 0, 0, 0, 0
    for it in range(steps):
        _gibbs(S, h, J, V, 1, (seed + it) % (2 ** 31))
        Sf = S.astype(np.float32)
        q = (Sf.T @ Sf).astype(float) / chains
        qm = np.diag(q).copy()
        qk = np.bincount(S.sum(1), minlength=N + 1) / chains
        rate = 0.3 if it < steps // 2 else 0.3 * (steps // 2) / it * 0.5
        h += rate * (mean - qm) / (mean * (1 - mean))
        dJ = rate * 0.5 * (pair - q) / (pair + 20 / T)
        J += np.where(off, np.clip(dJ, -0.2, 0.2), 0)
        dV = rate * 0.5 * (Pk - qk) / (Pk + 20 / T)
        V[1:kmax + 1] += np.clip(dV[1:kmax + 1], -0.2, 0.2)
        if it >= steps * 3 // 4:                                      # average the last quarter of the path
            ha, Ja, Va, na = ha + h, Ja + J, Va + V, na + 1
        hist.append(np.abs(qm - mean).mean())
    h, J, V = ha / na, Ja / na, Va / na
    V = V - V[0]
    p0, m_, p_, k_ = [], 0, 0, 0
    for r in range(20):
        _gibbs(S, h, J, V, 5, (seed + steps + r) % (2 ** 31))
        Sf = S.astype(np.float32)
        p0.append((S.sum(1) == 0).mean())
        p_ = p_ + (Sf.T @ Sf).astype(float) / chains / 20
        k_ = k_ + np.bincount(S.sum(1), minlength=N + 1) / chains / 20
    return dict(h=h, J=J, V=V, logp0=np.log(np.mean(p0)), p0=np.array(p0), mean=np.diag(p_).copy(), pair=p_, Pk=k_,
                target=(mean, pair, Pk), hist=hist)


def kpairwise_logp(model, U):
    """Natural log probability of each word (columns of U)."""
    Uf = U.astype(float)
    e = model["h"] @ Uf + 0.5 * np.einsum("it,it->t", Uf, model["J"] @ Uf) + model["V"][U.sum(0)]
    return e + model["logp0"]


class ReliableInteractions:
    """Reliable interactions model (the paper's reference 51): log P(x) = log P(0) + the sum of J over the reliable
    patterns contained in x, a pattern being reliable when it occurs at least n_ri times in the training data. The J
    follow in order of pattern size so that every reliable pattern gets its training frequency."""

    def __init__(self, X, n_ri=2):
        U, n, _ = unique_words(X)
        T = X.shape[1]
        k = U.sum(0)
        self.logp0 = np.log(n[k == 0].sum() / T)
        keep = (n >= n_ri) & (k > 0)
        U, lp, k = U[:, keep], np.log(n[keep] / T), k[keep]
        o = np.argsort(k, kind="stable")
        self.U, lp, self.k = U[:, o].astype(np.float32), lp[o], k[o]
        self.J = np.zeros(len(o))
        for s in np.unique(self.k):
            i = np.flatnonzero(self.k == s)
            sub = self.k < s
            inside = (self.U[:, sub].T @ self.U[:, i]) == self.k[sub][:, None]
            self.J[i] = lp[i] - self.logp0 - self.J[sub] @ inside

    def logp(self, W):
        out = np.full(W.shape[1], self.logp0)
        for a in range(0, W.shape[1], 5000):
            out[a:a + 5000] += self.J @ ((self.U.T @ W[:, a:a + 5000].astype(np.float32)) == self.k[:, None])
        return out


# --- moments ------------------------------------------------------------------------------------------------------------

@njit(cache=True)
def _triples(ptr, idx, N):
    out = np.zeros((N, N, N), np.float32)
    for t in range(len(ptr) - 1):
        for a in range(ptr[t], ptr[t + 1]):
            for b in range(ptr[t], a):
                for c in range(ptr[t], b):
                    out[idx[c], idx[b], idx[a]] += 1
    return out


def moments_of(X):
    """Raw counts of a binary sample: single, pair, triple (i<j<k) and its size."""
    Xf = X.astype(np.float32)
    return Xf.sum(1).astype(float), (Xf @ Xf.T).astype(float), _triples(*csr(X), len(X)), X.shape[1]


def correlations(mean, pair, triple):
    """Pairwise correlation coefficients, and third central moments with and without division by the three standard
    deviations, over i<j and i<j<k."""
    N = len(mean)
    sd = np.sqrt(mean * (1 - mean))
    i, j = np.triu_indices(N, 1)
    cov = pair - np.outer(mean, mean)
    c2 = cov[i, j] / (sd[i] * sd[j])
    a, b, c = np.array([(x, y, z) for x in range(N) for y in range(x + 1, N) for z in range(y + 1, N)]).T
    m3 = triple[a, b, c] - mean[a] * pair[b, c] - mean[b] * pair[a, c] - mean[c] * pair[a, b] + 2 * mean[a] * mean[b] * mean[c]
    return c2, m3 / (sd[a] * sd[b] * sd[c]), m3


# --- repeats (Figure 11) ------------------------------------------------------------------------------------------------

def reproducibility(ids, near=4):
    """Reproducibility of each symbol over repeats, from ids (repeats x bins, integers), within near bins (80 ms).

    Returns symbols, n (occurrences), and three averages per symbol: a, over occurrences, the fraction of repeats with the
    symbol within 80 ms, itself included; b, the same over the other repeats; c, over the bins where the symbol occurs and
    also occurs within 80 ms on a different repeat, the fraction of repeats with it in that bin (nan when there is none).
    Also fa and fb, the values of a and b at every occurrence (repeats x bins)."""
    R, T = ids.shape
    order = np.argsort(ids, axis=None, kind="stable")
    s = ids.ravel()[order]
    cut = np.r_[0, np.flatnonzero(np.diff(s)) + 1, len(s)]
    sym = s[cut[:-1]]
    n = np.diff(cut)
    a, b, c = np.full(len(sym), 1 / R), np.zeros(len(sym)), np.full(len(sym), np.nan)
    fa = np.full(R * T, 1 / R)
    for q in np.flatnonzero(n > 1):
        o = order[cut[q]:cut[q + 1]]
        r, t = np.divmod(o, T)
        t0 = t.min()
        w = t.max() - t0 + 1
        on = np.zeros((R, w), bool)
        on[r, t - t0] = True
        cs = np.cumsum(np.pad(on, ((0, 0), (near + 1, near))), 1, dtype=np.int32)
        wide = cs[:, 2 * near + 1:] - cs[:, :-2 * near - 1] > 0
        d = wide.sum(0)                                            # repeats with the symbol within 80 ms of each bin
        v = d[t - t0]
        fa[o] = v / R
        a[q], b[q] = (v / R).mean(), ((v - 1) / (R - 1)).mean()
        m = on.sum(0)
        ok = (m > 0) & (d > 1)
        if ok.any():
            c[q] = (m[ok] / R).mean()
    fa = fa.reshape(R, T)
    return sym, n, a, b, c, fa, (fa * R - 1) / (R - 1)


def random_partition(p_words, w, rng):
    """Mode of each word under the random partition of Methods, Random partition: from the most probable word down, a
    random mode whose remaining capacity exceeds the word's probability, else a random mode."""
    cap = w.copy()
    out = np.empty(len(p_words), np.int64)
    for i in np.argsort(-p_words, kind="stable"):
        fit_ = np.flatnonzero(cap > p_words[i])
        a = rng.choice(fit_) if len(fit_) else rng.integers(len(w))
        out[i] = a
        cap[a] -= p_words[i]
    return out
