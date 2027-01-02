"""Brain network states: modified k-means, backfitting, smoothing, state metrics, validity criteria, and the network table.

Sources in brackets as in prep.py. All functions take X, windows x 2278, single precision, people one after another."""
import prep                                                       # sets the thread limits first
import numpy as np
import numba
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager


@contextmanager
def threads(n=4):
    """Let the linear algebra of a block use n threads (prep.py sets one per process)."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(n):
        yield


# Node and network table [Supplement, Figure S12], read from the figure; both hemispheres share a row.
RSN = {"Other": "bankssts entorhinal frontalpole inferiorparietal pericalcarine superiorfrontal superiorparietal temporalpole "
                "transversetemporal",
       "DMN": "isthmuscingulate lateralorbitofrontal medialorbitofrontal parahippocampal posteriorcingulate precuneus "
              "rostralanteriorcingulate",
       "DAN": "caudalanteriorcingulate inferiortemporal middletemporal parsopercularis parsorbitalis parstriangularis",
       "SAN": "caudalmiddlefrontal insula rostralmiddlefrontal supramarginal",
       "AUD": "superiortemporal", "VIS": "cuneus fusiform lateraloccipital lingual", "MOT": "paracentral postcentral precentral"}
NETS = list(RSN)
NODE_NET = {n: k for k, v in RSN.items() for n in v.split()}


@numba.njit(nogil=True)
def _assign(Z, k, r0, r1, best):
    """For restarts r0 to r1: keep in each window's row only the projection on its own state (the largest squared one) and add
    up the squares kept."""
    for w in range(len(Z)):
        for r in range(r0, r1):
            q = r * k; m = q; v = Z[w, q] * Z[w, q]
            for j in range(q + 1, q + k):
                u = Z[w, j] * Z[w, j]
                if u > v: v = u; m = j
            for j in range(q, q + k):
                if j != m: Z[w, j] = 0
            best[r] += v


def kmeans(X, k, restarts, rng=None, max_iter=1000, tol=1e-6, init=None, prune=False):
    """Modified k-means [Methods, Brain Network States Clustering; Pascual-Marqui 1995, Poulsen 2018]: a window goes to the state
    with the largest squared projection, a state is the first eigenvector of its windows' product matrix (one power step per
    iteration, which has the same fixed points). All restarts run together. Stops when the residual variance changes by less
    than 1e-6 of itself, the toolbox's default. Starts from windows drawn at random. prune: after 5, 10 and 20 iterations only the
    better half of the restarts goes on, to save time [deviation]; the others keep the residual they had. Returns (centroids, residual) per restart."""
    n, d = X.shape
    if init is None:
        init = np.stack([X[rng.choice(n, k, replace=False)].T for _ in range(restarts)])
    A = np.asarray(init, np.float32); A = A / np.linalg.norm(A, axis=1, keepdims=True)            # restart x d x k
    tot = float((X.astype(np.float32) ** 2).sum(dtype=float)); R = len(A)
    res = np.full(R, np.inf); live = np.arange(R); its = np.zeros(R, int)
    pool = ThreadPoolExecutor(4)
    for it in range(max_iter):
        B = A[live].transpose(1, 0, 2).reshape(d, -1)
        Z = X @ B                                                 # n x (live*k)
        best = np.zeros(len(live)); cut = np.linspace(0, len(live), 5).astype(int)
        list(pool.map(lambda a, b: _assign(Z, k, a, b, best), cut[:-1], cut[1:]))
        new = 1 - best / tot
        U = (X.T @ Z).reshape(d, len(live), k).transpose(1, 0, 2)
        nu = np.linalg.norm(U, axis=1, keepdims=True)
        A[live] = np.where(nu > 0, U / np.maximum(nu, 1e-30), A[live])
        done = np.abs(res[live] - new) < tol * new
        res[live] = new; its[live] = it + 1
        live = live[~done]
        if prune and it in (4, 9, 19):
            live = live[res[live] <= np.median(res)]
        if not len(live):
            break
    pool.shutdown()
    return A, res, its


def cluster(X, k, rng, restarts=200, keep=5, thin=10, prune=True):
    """Best of `restarts` random starts [Methods: 200 restarts, 1000 iterations]. To fit the time limit the restarts run on every
    `thin`-th window, the better half going on after 5, 10 and 20 iterations, and the best `keep` are then run to
    convergence on all windows [deviation]. prune=False lets every restart run to the end (the notebook compares the two)."""
    A, r, it = kmeans(X[::thin], k, restarts, rng, prune=prune)
    o = np.argsort(r)[:keep]
    A2, r2, it2 = kmeans(X, k, keep, init=A[o])
    b = int(np.argmin(r2))
    return A2[b].T.copy(), dict(residual=float(r2[b]), all=r2, thin_residuals=r, iterations=(int(it.max()), int(it2.max())))


def orient(X, C):
    """k-means ignores polarity, so the sign of a centroid is arbitrary when the input has both signs (centred windows). Gives each
    centroid the sign that the projections of its own windows add up to, and the share of windows that have that sign."""
    Z = X @ C.T; l = (Z * Z).argmax(1); z = Z[np.arange(len(l)), l]
    sg = np.array([1.0 if z[l == q].sum() >= 0 else -1.0 for q in range(len(C))], np.float32)
    return C * sg[:, None], float((z * sg[l] > 0).mean())


def unit(X, center=True):
    Y = X - X.mean(1, keepdims=True) if center else X
    return Y / np.maximum(np.linalg.norm(Y, axis=1, keepdims=True), 1e-12)


def backfit(X, C, starts, min_len=5, center=True):
    """Label every window by the smallest global map dissimilarity [Methods, Smoothing and Backfitting]: for maps scaled by their
    spatial SD this is the largest spatial correlation. Then segments under five windows go to the neighbouring state of higher
    spatial similarity. center=False compares maps without removing their mean, as the k-means does (a variant). starts: first window of each person. Returns labels, smoothed labels, correlation with every state."""
    r = (unit(X, center) @ unit(C, center).T).astype(np.float32)
    raw = r.argmax(1)
    lab = raw.copy()
    for a, b in zip(starts[:-1], starts[1:]):
        lab[a:b] = smooth(raw[a:b].copy(), r[a:b], min_len)
    return raw, lab, r


@numba.njit
def smooth(lab, r, min_len):
    """Small-segment rejection: shortest segments first; each is given to the neighbour (before or after) whose map correlates
    better with the segment's windows, until no segment is shorter than min_len. Shortest first is a standard order [the paper
    names the rule, not the order]."""
    n = len(lab)
    for size in range(1, min_len):
        changed = True
        while changed:
            changed = False
            i = 0
            while i < n:
                j = i
                while j < n and lab[j] == lab[i]: j += 1
                if j - i <= size and not (i == 0 and j == n):
                    left = lab[i - 1] if i > 0 else -1
                    right = lab[j] if j < n else -1
                    sl = -9.0; sr = -9.0
                    if left >= 0:
                        sl = 0.0
                        for t in range(i, j): sl += r[t, left]
                    if right >= 0:
                        sr = 0.0
                        for t in range(i, j): sr += r[t, right]
                    lab[i:j] = left if sl >= sr else right
                    changed = True
                i = j
    return lab


METRICS = (["GCP", "GCP_CV", "GCP_SD", "EV", "coverage", "duration", "occurrence"]
           + [f"{m}_{s}" for m in ("strength", "clustering", "CPL") for s in ("mean", "SD", "CV")]
           + ["duration_SD", "duration_CV", "EV_mean", "EV_centred", "EV_centred_mean"])


def state_metrics(X, G, lab, rc, ru, starts, k):
    """{metric: people x k} and total explained variance per person [Methods, BNS Metrics; Supplement, Appendix 3].
    G: strength, clustering and CPL of every window. EV sums corr^2 GCP^2 / sum GCP^2 over the state's windows [O7 a];
    EV_mean averages it [O7 b]. The similarity in EV is uncentred (ru, main, an assumption) or Pearson's (rc, EV_centred and
    EV_centred_mean): the paper writes "Corr", but per-state residuals up to 0.2 (Figure S3) with totals within 0.05 of their mean (Figure S8) need a large and
    stable total, which only the uncentred form gives here. A state a person never enters has coverage, occurrence and EV of 0 and no other value."""
    n = len(starts) - 1
    M = {m: np.full((n, k), np.nan) for m in METRICS}; tot = np.zeros(n); tot_c = np.zeros(n)
    gcp = X.std(1, dtype=float)
    for p in range(n):
        s = slice(starts[p], starts[p + 1]); l = lab[s]; g = gcp[s]; gg = G[s].astype(float)
        w = g ** 2 / (g ** 2).sum(); i = np.arange(len(l))
        ev = ru[s][i, l].astype(float) ** 2 * w; evc = rc[s][i, l].astype(float) ** 2 * w
        tot[p] = ev.sum(); tot_c[p] = evc.sum()
        cut = np.flatnonzero(np.diff(l)) + 1; seg = np.split(l, cut)
        for j in range(k):
            m = l == j
            L = np.array([len(q) for q in seg if q[0] == j], float)
            M["coverage"][p, j] = m.mean(); M["occurrence"][p, j] = len(L); M["EV"][p, j] = ev[m].sum(); M["EV_centred"][p, j] = evc[m].sum()
            if not m.any():
                continue
            M["EV_mean"][p, j] = ev[m].mean(); M["EV_centred_mean"][p, j] = evc[m].mean(); M["duration"][p, j] = L.mean() * prep.STEP
            M["GCP"][p, j] = g[m].mean(); M["GCP_SD"][p, j] = g[m].std(ddof=1); M["GCP_CV"][p, j] = g[m].std(ddof=1) / g[m].mean()
            if len(L) > 1:
                M["duration_SD"][p, j] = L.std(ddof=1) * prep.STEP; M["duration_CV"][p, j] = L.std(ddof=1) / L.mean()
            for q, nm in enumerate(("strength", "clustering", "CPL")):
                v = gg[m, q]; sd = v.std(ddof=1)
                M[nm + "_mean"][p, j] = v.mean(); M[nm + "_SD"][p, j] = sd; M[nm + "_CV"][p, j] = sd / v.mean()
    return M, tot, tot_c


def node_strength(C):
    """Node strength of each state's matrix (k x 68)."""
    S = np.zeros((len(C), prep.NROI)); i, j = prep.TRIL
    for q, c in enumerate(C):
        np.add.at(S[q], i, c); np.add.at(S[q], j, c)
    return S
