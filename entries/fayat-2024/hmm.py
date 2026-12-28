"""Categorical hidden Markov model of the cluster sequence (S1 Text, section 5).

`fit(..., "viterbi")` follows S1 Text 5.4: the E step is the Viterbi path, the M step counts along
it. `fit(..., "baum-welch")` is the training hmmlearn's CategoricalHMM does (a variant). The start
of the parameters is that of S1 Text 5.3. A state that no segment visits keeps its parameters
(a detail the text does not give; it cannot matter for a state that is not used).
"""
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp

import numba as nb
import numpy as np
from scipy.optimize import linear_sum_assignment


@nb.njit(cache=True)
def loglik(y, first, pi, A, E):
    "log P(Y) by the scaled forward pass; `first` marks the first symbol of each sequence."
    S = len(pi)
    a, b, ll = np.empty(S), np.empty(S), 0.0
    for t in range(len(y)):
        c = 0.0
        for j in range(S):
            if first[t]:
                v = pi[j]
            else:
                v = 0.0
                for i in range(S):
                    v += a[i] * A[i, j]
            b[j] = v * E[j, y[t]]
            c += b[j]
        if c <= 0:
            return -np.inf
        ll += np.log(c)
        for j in range(S):
            a[j] = b[j] / c
    return ll


@nb.njit(cache=True)
def viterbi(y, first, pi, A, E):
    S, T = len(pi), len(y)
    lp, lA, lE = np.log(pi + 1e-300), np.log(A + 1e-300), np.log(E + 1e-300).T.copy()
    d, n, k = np.empty(S), np.empty(S), np.empty(S, np.int64)
    psi = np.empty((T, S), np.int16)
    for t in range(T):
        e = lE[y[t]]
        if first[t]:
            q = 0 if t == 0 else np.argmax(d)
            base = 0.0 if t == 0 else d[q]
            for j in range(S):
                n[j] = base + lp[j] + e[j]
                psi[t, j] = q
        else:
            n[:] = -np.inf
            k[:] = 0
            for i in range(S):
                di, row = d[i], lA[i]
                for j in range(S):
                    v = di + row[j]
                    k[j] = i if v > n[j] else k[j]
                    n[j] = v if v > n[j] else n[j]
            for j in range(S):
                n[j] += e[j]
                psi[t, j] = k[j]
        d[:] = n
    s = np.empty(T, np.int64)
    s[T - 1] = np.argmax(d)
    for t in range(T - 1, 0, -1):
        s[t - 1] = psi[t, s[t]]
    return s


@nb.njit(cache=True, fastmath=True)
def posterior(y, first, pi, A, E):
    "Forward-backward: state posteriors and expected transition counts."
    S, T = len(pi), len(y)
    Et = E.T.copy()
    a, c, v = np.empty((T, S)), np.empty(T), np.empty(S)
    for t in range(T):
        if first[t]:
            v[:] = pi
        else:
            v[:] = 0
            for i in range(S):
                p = a[t - 1, i]
                for j in range(S):
                    v[j] += p * A[i, j]
        e = Et[y[t]]
        z = 0.0
        for j in range(S):
            v[j] *= e[j]
            z += v[j]
        c[t] = z
        for j in range(S):
            a[t, j] = v[j] / z
    b, w, X, g = np.ones(S), np.empty(S), np.zeros((S, S)), np.empty((T, S))
    ll = 0.0
    for t in range(T - 1, -1, -1):
        ll += np.log(c[t])
        for j in range(S):
            g[t, j] = a[t, j] * b[j]
        if t and not first[t]:
            e = Et[y[t]]
            for j in range(S):
                w[j] = e[j] * b[j] / c[t]
            for i in range(S):
                p, z = a[t - 1, i], 0.0
                for j in range(S):
                    q = A[i, j] * w[j]
                    X[i, j] += p * q
                    z += q
                b[i] = z
        else:
            b[:] = 1.0
    return g, X, ll


@nb.njit(cache=True)
def _train(y, first, pi, A, E, soft, iters, tol):
    S, K = E.shape
    old, last = np.full(len(y), -1), -np.inf
    n = 0
    for n in range(iters):
        P, Q, C = np.zeros(S), np.zeros((S, S)), np.zeros((S, K))
        if soft:
            g, Q, ll = posterior(y, first, pi, A, E)
            for t in range(len(y)):
                C[:, y[t]] += g[t]
                if first[t]:
                    P += g[t]
            if ll - last < tol:
                break
            last = ll
        else:
            s = viterbi(y, first, pi, A, E)
            if (s == old).all():
                break
            old = s
            for t in range(len(y)):
                C[s[t], y[t]] += 1
                if first[t]:
                    P[s[t]] += 1
                else:
                    Q[s[t - 1], s[t]] += 1
        pi = P / P.sum()
        for i in range(S):
            if Q[i].sum() > 0:
                A[i] = Q[i] / Q[i].sum()
            if C[i].sum() > 0:
                E[i] = C[i] / C[i].sum()
    return pi, A, E, n


def fit(y, first, S, seed, how="viterbi", iters=100, K=49, tol=1e-2):
    rng = np.random.default_rng(seed)
    pi = rng.dirichlet(np.full(S, 1 / S))
    A = np.array([rng.dirichlet(np.full(S, 1 / S)) for _ in range(S)]).reshape(S, S)
    E = rng.random((S, K))
    E /= E.sum(1, keepdims=True)
    # a Dirichlet(1/S) row can hold exact zeros, which would forbid the first path
    pi, A = np.maximum(pi, 1e-12), np.maximum(A, 1e-12)
    pi, A = pi / pi.sum(), A / A.sum(1, keepdims=True)
    pi, A, E, n = _train(y, first, pi, A, E, how != "viterbi", iters, tol)
    ll = loglik(y, first, pi, A, E)
    m = S - 1 + S * (S - 1) + S * (K - 1)
    return dict(S=S, ll=ll, bic=2 * ll - m * np.log(len(y)), pi=pi, A=A, E=E, iters=n)


def _job(a):
    return fit(*a)


def grid(y, first, seed, how="viterbi", states=range(1, 31), fits=10, workers=4, K=49):
    "Ten fits per number of states; all fits, each with its BIC (S1 Text 5.5, larger is better)."
    ss = np.random.SeedSequence(seed)
    jobs = [(y, first, S, s, how, 100, K) for S in states for s in ss.spawn(fits)]
    jobs.sort(key=lambda j: -j[2])
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        return list(ex.map(_job, jobs, chunksize=2))


# ------------------------------------------------- the paper's states (Fig 6A) and its measures
# clusters with the highest emission in the paper's states, as the claims file lists them
STATES = {1: (30, 45), 3: (29, 19), 5: (10, 2, 15), 8: (9, 14, 22, 41), 10: (18, 28), 4: (46, 13),
          6: (23, 4), 2: (12, 24), 7: (27, 42, 11), 11: (32, 33, 8)}
SEQUENCES = {"scratching and reorientation": [(1, 3), (3, 1)], "rearing chain": [(5, 8), (8, 10)],
             "rearing and locomotion": [(10, 4), (4, 5)], "lifting the head": [(6, 2), (2, 7)]}


def name_states(E, distinct=False):
    """Fitted state for each of the paper's states: the one that emits its clusters most (the criterion).

    Two of the paper's states can then fall in one fitted state. `distinct` gives each its own fitted state,
    by the assignment with the largest summed emission (a variant); with fewer than 11 fitted states some get none.
    """
    if not distinct:
        return {p: int(E[:, list(c)].sum(1).argmax()) for p, c in STATES.items()}
    names = list(STATES)
    M = np.array([E[:, list(STATES[p])].sum(1) for p in names])
    return {names[i]: int(j) for i, j in zip(*linear_sum_assignment(-M))}


def categories(E, category, how="top"):
    """Category of each state: of its most likely cluster ("top") or the one with the largest summed
    emission ("sum"). Outliers (symbol 48) and sparse clusters count as "none"."""
    lab = np.array([category.get(k, "none") for k in range(E.shape[1])], dtype=object)
    if how == "top":
        return lab[E.argmax(1)]
    names = sorted(set(lab))
    return np.array(names, dtype=object)[np.array([E[:, lab == n].sum(1) for n in names]).argmax(0)]


def sequences(m, distinct=False):
    """Transition probabilities of the paper's four sequences between the named states, whether all exceed
    0.25 (Fig 6C), and how many different sets of fitted transitions the complete ones are. Two of the
    paper's states that fall in one fitted state give no transition."""
    n = name_states(m["E"], distinct)
    known = lambda a, b: a in n and b in n and n[a] != n[b]
    p = {k: [float(m["A"][n[a], n[b]]) if known(a, b) else np.nan for a, b in v] for k, v in SEQUENCES.items()}
    ok = {k: all(x > 0.25 for x in v) for k, v in p.items()}
    return p, ok, len({frozenset((n[a], n[b]) for a, b in SEQUENCES[k]) for k in ok if ok[k]})


def simulate(S, n, rng, K=49):
    """A sequence of n symbols from a model with a known number of states, all of them well visited: half of the
    transitions follow a cycle and half are random, and each state has its own K // S likely symbols (90%)."""
    A = (np.roll(np.eye(S), 1, 1) + rng.dirichlet(np.ones(S), S)) / 2
    E, k = np.full((S, K), 0.1 / K), K // S
    for i in range(S):
        E[i, i * k:(i + 1) * k] += 0.9 * rng.dirichlet(np.ones(k))
    A, E = np.cumsum(A, 1), np.cumsum(E, 1)
    y, s, u = np.empty(n, np.int64), 0, rng.random((n, 2))
    for t in range(n):
        s = min(np.searchsorted(A[s], u[t, 0]), S - 1)
        y[t] = min(np.searchsorted(E[s], u[t, 1]), K - 1)
    return y


def transitions(m, cat):
    "States whose largest transition stays in the category, and mean transition probability between categories."
    A, within = m["A"], {}
    for c in ("rearing", "grooming", "orienting"):
        i = np.flatnonzero(cat == c)
        within[c] = (int((cat[A[i].argmax(1)] == c).sum()), len(i))
    def mean(a, b):
        i, j = np.flatnonzero(cat == a), np.flatnonzero(cat == b)
        return np.nan if not len(i) * len(j) else float((A[np.ix_(i, j)].sum() + A[np.ix_(j, i)].sum()) / (2 * len(i) * len(j)))
    return within, {f"rearing-{b}": mean("rearing", b) for b in ("grooming", "locomotion", "orienting")}


def state_given_cluster(y, first, m, how="smoothed"):
    "P(state | cluster): mean state posterior over the segments of each cluster (rows: clusters)."
    if how == "smoothed":
        g = posterior(y, first, m["pi"], m["A"], m["E"])[0]
    else:
        g = np.eye(m["S"])[viterbi(y, first, m["pi"], m["A"], m["E"])]
    K = m["E"].shape[1]
    return np.array([g[y == k].mean(0) if (y == k).any() else np.full(m["S"], np.nan) for k in range(K)])


def left_right_pairs(P):
    """Pairs of clusters with opposite directions of one labelled movement (S6 Table) that share the
    state in which each is most likely. Left and right head turns are paired one to one."""
    best = {k: int(np.argmax(P[k])) for k in range(48) if np.isfinite(P[k]).all()}
    same = [(a, b) for a, b in ((28, 18), (40, 7), (17, 0)) if a in best and b in best and best[a] == best[b]]
    left, right = [k for k in (1, 27, 34) if k in best], [k for k in (42, 44, 39) if k in best]
    for a in left:
        for b in right:
            if best[a] == best[b]:
                same.append((a, b))
                right.remove(b)
                break
    return same
