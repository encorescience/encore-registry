"""Extended infomax ICA, compiled. The algorithm of EEGLAB's runica(extended) and of its port
mne.preprocessing.infomax: the same updates, sign estimation, annealing, stopping and restart rules, written as
one numba loop because the Python one takes minutes on recordings whose component signs keep changing. The
learning rate and its annealing step default to mne's (0.01 / log(p^2), 0.9), not runica's (0.00065 /
log(channels), 0.98 for extended ICA), which the caller can pass (oddball.fit_ica, settings="runica"). The limit
on weight changes (1e9, factor 0.8) is runica's, and mne's extra stop after 20 small angles, which runica lacks,
is left out. The main notebook compares it with mne's version on four recordings, and the seeds notebook compares
the two settings on 21. It was not compared with EEGLAB's own program, which needs MATLAB."""
import math

import numba as nb
import numpy as np


@nb.njit(cache=True, fastmath=False)
def _tanh(u, out, k):
    """tanh to double precision, written so that the compiler can vectorise it."""
    a, b, n = u.ravel(), out.ravel(), u.size
    kk = k.ravel()
    kf = kk.view(np.float64)
    for i in range(n):
        x = 2.0 * min(max(a[i], -20.0), 20.0)
        m = math.floor(x * 1.4426950408889634 + 0.5)
        r = (x - m * 0.693147180369123816490) - m * 1.90821492927058770002e-10
        p = 1.0 + r * (1.0 + r * (1 / 2 + r * (1 / 6 + r * (1 / 24 + r * (1 / 120 + r * (1 / 720 + r * (
            1 / 5040 + r * (1 / 40320 + r * (1 / 362880 + r * (1 / 3628800 + r * (
                1 / 39916800 + r / 479001600)))))))))))
        kk[i] = (np.int64(m) + 1023) << 52
        b[i] = p
    for i in range(n):
        b[i] = 1.0 - 2.0 / (b[i] * kf[i] + 1.0)


@nb.njit(cache=True)
def _run(data, block, l_rate, anneal_step, anneal_deg, w_change, max_iter, seed, kurt_size, max_restarts):
    np.random.seed(seed)
    n, p = data.shape
    kurt_size = min(kurt_size, n)
    lastt = (n // block - 1) * block + 1
    eye = np.eye(p)
    W, bias = np.eye(p), np.zeros(p)
    signs = np.ones(p)
    signs[0] = -1
    old_signs, old_kurt = np.zeros(p), np.zeros(p)
    oldW = W.copy()
    olddelta, oldchange = np.ones((p, p)), 0.0
    step, blockno, signcount, ext_blocks, restarts, total = 0, 0, 0, 1, 0, 0
    perm = np.arange(n)
    X, Y, K = np.empty((block, p)), np.empty((block, p)), np.empty((block, p), np.int64)
    S = np.empty((kurt_size, p))
    while step < max_iter:
        np.random.shuffle(perm)
        total += 1
        blown = False
        for t in range(0, lastt, block):
            for i in range(block):
                X[i] = data[perm[t + i]]
            u = np.dot(X, W)
            for i in range(block):
                for j in range(p):
                    u[i, j] += bias[j]
            _tanh(u, Y, K)
            G = np.dot(u.T, Y)
            U = np.dot(u.T, u)
            for i in range(p):
                for j in range(p):
                    G[i, j] = block * eye[i, j] - signs[j] * G[i, j] - U[i, j]
            W = W + l_rate * np.dot(W, G)
            big = 0.0
            for i in range(p):
                for j in range(p):
                    big = max(big, abs(W[i, j]))
            for j in range(p):
                s = 0.0
                for i in range(block):
                    s += Y[i, j]
                bias[j] -= 2.0 * l_rate * s
            blockno += 1
            if not big <= 1e8:
                blown = True
                break
            if blockno % ext_blocks == 0:
                for i in range(kurt_size):
                    S[i] = data[int(np.random.random() * (n - 1))]
                A = np.dot(S, W)
                same = True
                mu, m2, m4 = np.zeros(p), np.zeros(p), np.zeros(p)
                for i in range(kurt_size):
                    for j in range(p):
                        mu[j] += A[i, j]
                mu /= kurt_size
                for i in range(kurt_size):
                    for j in range(p):
                        d = (A[i, j] - mu[j]) ** 2
                        m2[j] += d
                        m4[j] += d * d
                for j in range(p):
                    old_kurt[j] = 0.5 * old_kurt[j] + 0.5 * (kurt_size * m4[j] / m2[j] ** 2 - 3.0)
                    signs[j] = np.sign(old_kurt[j] + 0.02)
                    if signs[j] != old_signs[j]:
                        same = False
                    old_signs[j] = signs[j]
                signcount = signcount + 1 if same else 0
                if signcount >= 25:
                    ext_blocks *= 2
                    signcount = 0
        if not blown:
            delta = W - oldW
            step += 1
            change = np.sum(delta * delta)
            angle = 0.0
            if step > 2:
                c = np.sum(delta * olddelta) / math.sqrt(change * oldchange)
                angle = math.degrees(math.acos(min(1.0, max(-1.0, c))))
            oldW = W.copy()
            if angle > anneal_deg:
                l_rate *= anneal_step
                olddelta, oldchange = delta, change
            elif step == 1:
                olddelta, oldchange = delta, change
            if step > 2 and change < w_change:
                return W, step, restarts, True
            if change > 1e9:
                l_rate *= 0.8
        else:                                   # weights blew up: start again with a lower rate
            restarts += 1
            if restarts > max_restarts:
                break
            step, blockno, signcount, ext_blocks = 0, 1, 0, 1
            l_rate *= 0.9
            W, bias = np.eye(p), np.zeros(p)
            oldW = W.copy()
            olddelta = np.zeros((p, p))
            signs = np.ones(p)
            signs[0] = -1
            old_signs = np.zeros(p)
    return W, step, restarts, False


def infomax(data, block, w_change=1e-6, max_iter=512, seed=0, l_rate=None, anneal_step=0.9):
    """data: samples x components, whitened. Returns the unmixing matrix (components x components), the number
    of steps, of restarts, and whether the weight change fell under w_change."""
    p = data.shape[1]
    l_rate = l_rate or 0.01 / math.log(p ** 2.0)
    W, step, restarts, ok = _run(np.ascontiguousarray(data, float), int(block), l_rate, anneal_step, 60.0,
                                 w_change, max_iter, int(seed) % 2**32, 6000, 200)
    return W.T, step, restarts, ok
