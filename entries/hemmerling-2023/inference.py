"""Group inference (M5): one-sample t-test by sign flipping with threshold-free cluster enhancement (TFCE) and
family-wise error correction over the group mask, as FSL's randomise does (Winkler et al., 2014; Smith and Nichols,
2009), written here because FSL cannot be installed in a locked environment. Defaults are randomise's: height H = 2;
-T (3D) extent E = 0.5 with 6 neighbors; --T2 (2D optimization) E = 1 with 26 neighbors; 100 height steps."""
import numba as nb
import numpy as np

SETTINGS = {"3d": (0.5, 6), "2d": (1.0, 26)}        # claims file, O2, readings (a) and (b)


def neighbors(ijk, kind):
    """For each voxel the indices of its neighbors in the mask, -1 where there is none."""
    shape = ijk.max(0) + 3
    vol = np.full(shape, -1, np.int32)
    vol[tuple((ijk + 1).T)] = np.arange(len(ijk))
    d = [(a, b, c) for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1)
         if (a, b, c) != (0, 0, 0) and (kind == 26 or abs(a) + abs(b) + abs(c) == 1)]
    return np.stack([vol[tuple((ijk + 1 + np.array(o)).T)] for o in d], 1).astype(np.int32)


@nb.njit(cache=True, fastmath=True)
def _tfce(t, nbr, E, want_map, parent, size, acc, peak, start, order, roots, out):
    """TFCE of the positive part of t by union-find over 100 descending height steps; returns the maximum and, if
    asked, fills the map. acc holds each tree node's enhancement relative to its parent."""
    n, steps = len(t), 100
    top = 0.0
    for v in range(n):
        if t[v] > top:
            top = t[v]
    if want_map:
        out[:] = 0
    if top <= 0:
        return 0.0
    dh = top / steps
    start[:] = 0
    for v in range(n):                         # counting sort of voxels by the highest step they reach
        parent[v] = -1
        b = min(int(t[v] / dh), steps) if t[v] > 0 else 0
        if b > 0:
            start[b] += 1
    c = 0
    for b in range(steps, 0, -1):
        c, start[b] = c + start[b], c
    for v in range(n):
        b = min(int(t[v] / dh), steps) if t[v] > 0 else 0
        if b > 0:
            order[start[b]] = v
            start[b] += 1
    n_roots, i = 0, 0
    for b in range(steps, 0, -1):
        h = b * dh
        while i < start[b]:
            v = order[i]
            i += 1
            parent[v], size[v], acc[v], peak[v] = v, 1, 0.0, 0.0
            roots[n_roots] = v
            n_roots += 1
            for j in range(nbr.shape[1]):
                u = nbr[v, j]
                if u < 0 or parent[u] < 0:
                    continue
                while parent[u] != u:          # find, without compression so that acc stays additive
                    u = parent[u]
                r = v
                while parent[r] != r:
                    r = parent[r]
                if u != r:
                    if size[u] < size[r]:
                        u, r = r, u
                    acc[r] -= acc[u]
                    parent[r] = u
                    size[u] += size[r]
                    peak[u] = max(peak[u], peak[r])
        k = 0
        for m in range(n_roots):
            r = roots[m]
            if parent[r] == r:
                inc = size[r] ** E * h * h * dh
                acc[r] += inc
                peak[r] += inc
                roots[k] = r
                k += 1
        n_roots = k
    best = 0.0
    for m in range(n_roots):
        best = max(best, peak[roots[m]])
    if want_map:
        for m in range(i):
            v = order[m]
            s, u = acc[v], v
            while parent[u] != u:
                u = parent[u]
                s += acc[u]
            out[v] = s
    return best


@nb.njit(cache=True)
def _run(Y, signs, nbr, E, sides):
    n, V = Y.shape
    P = signs.shape[0]
    ss = np.zeros(V)
    for i in range(n):
        for v in range(V):
            ss[v] += Y[i, v] ** 2
    parent, size = np.empty(V, np.int32), np.empty(V, np.int32)
    acc, peak, out = np.empty(V), np.empty(V), np.empty(V)
    start, order, roots = np.empty(102, np.int64), np.empty(V, np.int32), np.empty(V, np.int32)
    maxima, maps, t0 = np.zeros((sides, P)), np.zeros((sides, V)), np.zeros(V)
    t = np.empty(V)
    for p in range(P):
        t[:] = 0
        for i in range(n):
            s = signs[p, i]
            for v in range(V):
                t[v] += s * Y[i, v]
        for v in range(V):
            m = t[v] / n
            var = (ss[v] / n - m * m) * n / (n - 1)
            t[v] = m / np.sqrt(var / n) if var > 1e-20 else 0.0
        if p == 0:
            t0[:] = t
        for k in range(sides):
            if k == 1:
                t *= -1
            maxima[k, p] = _tfce(t, nbr, E, p == 0, parent, size, acc, peak, start, order, roots, out)
            if p == 0:
                maps[k] = out
    return t0, maps, maxima


def randomise(Y, nbr, setting="3d", n_perm=5000, seed=0, sides=1):
    """Y: (subjects, voxels). Returns t, and for each side (positive, then negative) the corrected p of each voxel.
    The first permutation is the data itself, as in randomise."""
    E, kind = SETTINGS[setting]
    rng = np.random.default_rng(seed)
    signs = np.where(rng.random((n_perm, len(Y))) < 0.5, -1.0, 1.0)
    signs[0] = 1
    t, maps, maxima = _run(np.ascontiguousarray(Y, dtype=np.float64), signs, nbr[kind], E, sides)
    p = np.empty_like(maps)
    for k in range(sides):
        ordered = np.sort(maxima[k])
        p[k] = (n_perm - np.searchsorted(ordered, maps[k] * (1 - 1e-9), side="left")) / n_perm
    return t, p
