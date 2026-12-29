"""Event clustering for Huang et al. (2025): k-means, Louvain and DBSCAN on frame similarity matrices.

Written from the paper's repository (EdnaHuang/SubnetworkAssembley2024 at commit 28e1b6d) and the
Methods (STAR Methods, Data analysis for calcium imaging, paragraphs on clustering):

- `kmeans_opt`: kmeansopt.m, k-means on the rows of a similarity matrix for 2 to 19 clusters, the run
  with the best mean silhouette (silh.m) kept. As in MATLAB, each run has one k-means++ start and at
  most 100 iterations, an emptied cluster takes the farthest point, and a run that leaves a cluster
  of one frame has no mean silhouette (NaN) and is never kept. Lloyd's iterations are computed from
  the matrix of squared distances between rows, which gives the same assignments as computing
  centroids.
- `louvain_events`: Modol_script_uniform.m and Modol_script_asymmetry.m with community_louvain.m,
  agreement.m and consensus_und.m of the Brain Connectivity Toolbox. Uniform null model, matrix minus
  gamma for gamma 0 to 1 in steps of 0.1; asymmetric model, `negative_asym` (its code passes no gamma,
  so its eleven passes repeat one computation and one pass is run here). Iterations are the Methods',
  500 (uniform) and 100 (asymmetric), and 10 of consensus clustering with no threshold.
- `dbscan_events`: DBSCAN.m, distance (1 - covariance) over its maximum, minPts 3, epsilon at the knee
  of the sorted 5th-nearest distances at or below 0.25 (0.1 when there is none).
"""

import numba as nb
import numpy as np

# ---------------------------------------------------------------- similarity matrices


def covariance_matrix(E):
    """CovarM.m: normalized covariance (lag 0, divided by N) between frames over cells; NaN to 0."""
    X = E.astype(float)
    Xc = X - X.mean(0, keepdims=True)
    sd = X.std(0, ddof=1)
    n = X.shape[0]
    with np.errstate(divide="ignore", invalid="ignore"):
        M = (Xc.T @ Xc) / np.outer(sd, sd) / n
    M[~np.isfinite(M)] = 0.0
    return M


def cosine_matrix(E):
    """CovarM.m of "Related to CosineMatrix": cosine similarity between frames; NaN to 0."""
    X = E.astype(float)
    nx = np.sqrt((X**2).sum(0))
    with np.errstate(divide="ignore", invalid="ignore"):
        M = (X.T @ X) / np.outer(nx, nx)
    M[~np.isfinite(M)] = 0.0
    return M


def jaccard_matrix(E):
    """CovarM.m of "Related to JaccardMatrix": shared over joint active cells; NaN to 0."""
    X = E.astype(float)
    both = X.T @ X
    s = X.sum(0)
    with np.errstate(divide="ignore", invalid="ignore"):
        M = both / (s[:, None] + s[None] - both)
    M[~np.isfinite(M)] = 0.0
    return M


# ---------------------------------------------------------------- k-means


@nb.njit(cache=True)
def _kmeans(D, k, maxit):
    n = D.shape[0]
    lab = np.empty(n, np.int64)
    # k-means++ on squared distances
    c = np.random.randint(n)
    best = D[c].astype(np.float64)
    lab[:] = 0
    for j in range(1, k):
        tot = best.sum()
        if tot <= 0:
            c = np.random.randint(n)
        else:
            r = np.random.random() * tot
            a = 0.0
            c = n - 1
            for i in range(n):
                a += best[i]
                if a >= r:
                    c = i
                    break
        for i in range(n):
            if D[c, i] < best[i]:
                best[i] = D[c, i]
                lab[i] = j
    S = np.zeros((k, n))
    cnt = np.zeros(k)
    W = np.zeros(k)
    for j in range(n):
        cnt[lab[j]] += 1
        row = S[lab[j]]
        for i in range(n):
            row[i] += D[j, i]
    for it in range(maxit):
        W[:] = 0
        for i in range(n):
            W[lab[i]] += S[lab[i], i]
        new = lab.copy()
        cost = np.full(n, np.inf)
        for c in range(k):
            if cnt[c] == 0:
                continue
            w = W[c] / (2 * cnt[c] * cnt[c])
            ic = 1 / cnt[c]
            for i in range(n):
                v = S[c, i] * ic - w
                if v < cost[i] - 1e-12:
                    cost[i] = v
                    new[i] = c
        # keep the current cluster on ties
        moved = 0
        for j in range(n):
            a = lab[j]
            b = new[j]
            if a != b:
                va = S[a, j] / cnt[a] - W[a] / (2 * cnt[a] * cnt[a])
                if va <= cost[j] + 1e-12:
                    new[j] = a
        for j in range(n):
            a = lab[j]
            b = new[j]
            if a != b:
                moved += 1
                ra = S[a]
                rb = S[b]
                for i in range(n):
                    ra[i] -= D[j, i]
                    rb[i] += D[j, i]
                lab[j] = b
        cnt[:] = 0
        for i in range(n):
            cnt[lab[i]] += 1
        for c in range(k):  # emptyaction singleton: farthest point
            if cnt[c] == 0:
                far = -1.0
                q = 0
                for i in range(n):
                    if cnt[lab[i]] > 1 and cost[i] > far:
                        far = cost[i]
                        q = i
                a = lab[q]
                for i in range(n):
                    S[a, i] -= D[q, i]
                    S[c, i] = D[q, i]
                cnt[a] -= 1
                cnt[c] = 1
                lab[q] = c
                cost[q] = 0
                moved += 1
        if moved == 0:
            break
    return lab, cnt


@nb.njit(cache=True)
def _sil(M, lab, cnt, k, out):
    n = M.shape[0]
    A = np.zeros((k, n))
    for j in range(n):
        row = A[lab[j]]
        for i in range(n):
            row[i] += M[j, i]
    tot = 0.0
    for i in range(n):
        o = lab[i]
        if cnt[o] < 2:
            out[i] = np.nan
            tot = np.nan
            continue
        a = 1 - (A[o, i] - M[i, i]) / (cnt[o] - 1)
        b = np.inf
        for c in range(k):
            if c != o and cnt[c] > 0:
                v = 1 - A[c, i] / cnt[c]
                if v < b:
                    b = v
        out[i] = (b - a) / max(a, b)
        tot += out[i]
    return tot / n


@nb.njit(cache=True)
def best_kmeans(M, D, runs, kmin, kmax, seed):
    np.random.seed(seed)
    n = M.shape[0]
    bs = -np.inf
    bl = np.zeros(n, np.int64)
    bk = 0
    s = np.empty(n)
    nnan = 0
    for k in range(kmin, min(kmax, n - 1) + 1):
        for r in range(runs):
            lab, cnt = _kmeans(D, k, 100)
            ms = _sil(M, lab, cnt, k, s)
            if np.isnan(ms):
                nnan += 1
            elif ms > bs:
                bs = ms
                bl[:] = lab
                bk = k
    return bl, bk, bs, nnan


def silhouette(M, labels):
    """silh.m with dissimilarity 1 - M (NaN for a frame alone in its cluster)."""
    s = np.empty(len(M))
    k = int(labels.max()) + 1
    _sil(
        np.ascontiguousarray(M), labels.astype(np.int64), np.bincount(labels, minlength=k).astype(float), k, s
    )
    return s


def cluster_medians(M, labels):
    s = silhouette(M, labels)
    return np.array([np.median(s[labels == i]) for i in range(labels.max() + 1)])


def kmeans_opt(M, n_runs, seed, kmin=2, kmax=19):
    """Frame labels of the best run (clusters sorted by median silhouette, descending), those medians
    and the share of runs without a mean silhouette."""
    G = M @ M.T
    g = np.diag(G)
    D = np.maximum(g[:, None] + g[None] - 2 * G, 0).astype(np.float32)
    lab, k, best, nan_runs = best_kmeans(np.ascontiguousarray(M), D, n_runs, kmin, kmax, seed)
    total = n_runs * (min(kmax, len(M) - 1) - kmin + 1)
    if not np.isfinite(best):  # MATLAB's max over NaN alone returns the first run
        lab = first_run(D, kmin, seed)
        k = kmin
    med = cluster_medians(M, lab)
    order = np.argsort(np.where(np.isnan(med), np.inf, -med), kind="stable")
    relabel = np.empty(k, int)
    relabel[order] = np.arange(k)
    return relabel[lab], med[order], nan_runs / total


@nb.njit(cache=True)
def first_run(D, k, seed):
    np.random.seed(seed)
    return _kmeans(D, k, 100)[0]


# ---------------------------------------------------------------- Louvain community detection


@nb.njit(cache=True)
def _louvain(B, H, Bc):
    """community_louvain.m on a symmetric objective matrix B; H and Bc are work space."""
    n0 = B.shape[0]
    n = n0
    M = np.arange(n0)
    Bc[:] = B
    Q0 = -np.inf
    Q = 0.0
    for i in range(n):
        Q += Bc[i, i]
    while Q - Q0 > 1e-10:
        H = H[:n, :n]
        H[:] = Bc  # H[module, node]
        Mb = np.arange(n)
        size = np.ones(n, np.int64)
        act = np.arange(n)
        na = n
        pos = np.arange(n)
        # positive neighbours: a module can raise the modularity by more than an empty one only when
        # it holds a node with a positive entry in u's row
        ptr = np.zeros(n + 1, np.int64)
        for u in range(n):
            c = 0
            for i in range(n):
                c += (Bc[u, i] > 0) and i != u
            ptr[u + 1] = ptr[u] + c
        nbr = np.empty(ptr[n], np.int32)
        c = 0
        for u in range(n):
            for i in range(n):
                if Bc[u, i] > 0 and i != u:
                    nbr[c] = i
                    c += 1
        stamp = np.full(n, -1)
        tick = 0
        flag = True
        while flag:
            flag = False
            for u in np.random.permutation(n):
                ma = Mb[u]
                base = Bc[u, u] - H[ma, u]
                best = 0.0
                mb = -1
                tick += 1
                stamp[ma] = tick
                few = na < ptr[u + 1] - ptr[u]  # scan the modules when they are fewer than the neighbours
                for q in range(na if few else ptr[u + 1] - ptr[u]):
                    m = act[q] if few else Mb[nbr[ptr[u] + q]]
                    if stamp[m] != tick:
                        stamp[m] = tick
                        v = H[m, u] + base
                        if v > best or (v == best and mb >= 0 and m < mb):
                            best = v
                            mb = m
                if na < n and base > best:  # an empty module (column of zeros)
                    best = base
                    mb = -2
                if best > 1e-10:
                    flag = True
                    if mb == -2:
                        for m in range(n):
                            if size[m] == 0:
                                mb = m
                                break
                        act[na] = mb
                        pos[mb] = na
                        na += 1
                        H[mb, :] = 0
                    Mb[u] = mb
                    size[mb] += 1
                    size[ma] -= 1
                    hb = H[mb]
                    ha = H[ma]
                    bu = Bc[u]
                    for i in range(n):
                        hb[i] += bu[i]
                        ha[i] -= bu[i]
                    if size[ma] == 0:
                        na -= 1
                        l = act[na]
                        act[pos[ma]] = l
                        pos[l] = pos[ma]
        re = np.full(n, -1)
        K = 0
        for m in range(n):
            if size[m] > 0:
                re[m] = K
                K += 1
        for i in range(n):
            Mb[i] = re[Mb[i]]
        for i in range(n0):
            M[i] = Mb[M[i]]
        N = np.zeros((K, K))
        for m in range(n):
            if re[m] >= 0:
                for j in range(n):
                    N[re[m], Mb[j]] += H[m, j]
        Bc = Bc[:K, :K]
        Bc[:] = N
        n = K
        Q0 = Q
        Q = 0.0
        for i in range(n):
            Q += Bc[i, i]
    return M


@nb.njit(cache=True)
def _agree(D, lab):
    n = len(lab)
    K = lab.max() + 1
    o = np.argsort(lab, kind="mergesort")
    i = 0
    while i < n:
        j = i
        while j < n and lab[o[j]] == lab[o[i]]:
            j += 1
        if j - i > 1:
            for a in range(i, j):
                r = D[o[a]]
                for b in range(i, j):
                    r[o[b]] += 1
        i = j


@nb.njit(cache=True)
def _repeat(B, reps, seed, D):
    np.random.seed(seed)
    H = np.empty(B.shape)
    W = np.empty(B.shape)
    for r in range(reps):
        _agree(D, _louvain(B, H, W))


@nb.njit(cache=True)
def _repeat_labels(B, reps, seed):
    np.random.seed(seed)
    out = np.empty((reps, B.shape[0]), np.int64)
    H = np.empty(B.shape)
    W = np.empty(B.shape)
    for r in range(reps):
        out[r] = _louvain(B, H, W)
    return out


def movable(B):
    P = B > 0
    np.fill_diagonal(P, False)
    return np.where(P.any(1))[0]


def repeat(B, reps, seed, D):
    a = movable(B)
    if len(a):
        d = np.zeros((len(a), len(a)))
        _repeat(B[np.ix_(a, a)].copy(), reps, seed, d)
        D[np.ix_(a, a)] += d


def repeat_labels(B, reps, seed):
    a = movable(B)
    n = len(B)
    out = np.tile(np.arange(n), (reps, 1))
    if len(a):
        out[:, a] = n + _repeat_labels(B[np.ix_(a, a)].copy(), reps, seed)
    return out


def modularity(W):
    k = W.sum(0)
    s = k.sum()
    return (W - np.outer(k, k) / s) / s


def neg_asym(W):
    P = np.where(W > 0, W, 0)
    N = np.where(W < 0, -W, 0)
    s0, s1 = P.sum(), N.sum()
    B = (P - np.outer(P.sum(1), P.sum(0)) / s0) / s0
    if s1:
        B = B - (N - np.outer(N.sum(1), N.sum(0)) / s1) / (s0 + s1)
    return (B + B.T) / 2


def relabel(l):
    _, f, inv = np.unique(l, return_index=True, return_inverse=True)
    r = np.empty(len(f), int)
    r[np.argsort(f)] = np.arange(len(f))
    return r[inv]


def consensus(d, rng, reps=10):
    """consensus_und.m with threshold 0: `reps` partitions of the agreement matrix, repeated on their
    own agreement until all are the same."""
    while True:
        dt = d.copy()
        np.fill_diagonal(dt, 0)
        if not dt.any():
            return np.arange(len(d))
        ci = np.array([relabel(l) for l in repeat_labels(modularity(dt), reps, int(rng.integers(2**31 - 1)))])
        if len(np.unique(ci, axis=0)) == 1:
            return ci[0]
        d = np.zeros_like(dt)
        for l in ci:
            _agree(d, l)
        d /= reps


def louvain_events(M, model, reps, rng):
    """Community of each frame (numbered by first appearance) after consensus clustering."""
    n = len(M)
    D = np.zeros((n, n))
    if model == "uniform":
        for g in np.linspace(0, 1, 11):
            B = M - g
            np.fill_diagonal(B, 0)
            repeat(B, reps, int(rng.integers(2**31 - 1)), D)
    else:
        repeat(neg_asym(M), reps, int(rng.integers(2**31 - 1)), D)
    np.fill_diagonal(D, 0)
    return relabel(consensus(D / D.sum() if D.any() else D, rng))


# ---------------------------------------------------------------- DBSCAN


def dbscan_events(M):
    """Labels with noise -1, and epsilon. scikit-learn's DBSCAN, whose core rule counts the point
    itself, as MATLAB's does."""
    from sklearn.cluster import DBSCAN

    d = 1 - M
    d = np.maximum(d / d.max(), 0)
    n = len(d)
    s = np.sort(np.sort(d, 1)[:, 4])
    e = np.array([n - 1, s[-1] - s[0]])
    knee = np.abs(e[0] * (s - s[0]) - e[1] * np.arange(n)) / np.hypot(*e)
    ok = s <= 0.25
    eps = float(s[np.argmax(np.where(ok, knee, -np.inf))]) if ok.any() else 0.1
    return DBSCAN(eps=eps, min_samples=3, metric="precomputed").fit(d).labels_, eps
