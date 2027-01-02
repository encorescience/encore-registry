"""Statistics for the fajardo-valdez-2024 entry: the parts of NBS, FSL FEAT, FLAME 1, cluster and randomise
that the paper used, written in numpy and numba because that software cannot be pip-installed.

- nbs: Zalesky et al. (2010), the toolbox the paper names; one-sided, t > 2.1, 5000 permutations, component
  size by extent or intensity (criterion, open detail 4).
- first_level: stage regressors with FSL's gamma response (mean lag 6 s, sd 3 s), AR(1) prewhitening in
  place of FILM (assumption, see tle_fmri.py).
- flame1: mixed effects with known first-level variances, between-subject variance at the maximum of its
  marginal posterior (Woolrich et al. 2004), t with N - p degrees of freedom turned into z.
- grf_clusters: cluster p-values by Gaussian random field theory as FSL's `cluster` computes them
  (Friston et al. 1994), z > 3.1, smoothness from the standardised residuals.
- tfce_map / null_maxima: threshold-free cluster enhancement (E = 0.5, H = 2, 6-connectivity, randomise's
  defaults) with family-wise error from the maximum over voxels.
"""
import numba as nb
import numpy as np
from scipy import ndimage, special, stats


def fdr(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = p[o] * len(p) / np.arange(1, len(p) + 1)
    out = np.empty(len(p))
    out[o] = np.minimum.accumulate(q[::-1])[::-1].clip(max=1)
    return out


def holm(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    out = np.empty(len(p))
    out[o] = np.maximum.accumulate(p[o] * (len(p) - np.arange(len(p)))).clip(max=1)
    return out


def ols_t(y, x, k):
    """t of column k of x for each column of y, and the degrees of freedom."""
    xi = np.linalg.pinv(x)
    b = xi @ y
    df = len(x) - np.linalg.matrix_rank(x)
    s2 = ((y - x @ b) ** 2).sum(0) / df
    return b[k] / np.sqrt(s2 * (xi @ xi.T)[k, k]), df


def two_sample_t(y, g):
    """Student's t, group g == 0 minus group g == 1, per column of y."""
    a, b = y[g == 0], y[g == 1]
    na, nb_ = len(a), len(b)
    s2 = (((a - a.mean(0)) ** 2).sum(0) + ((b - b.mean(0)) ** 2).sum(0)) / (na + nb_ - 2)
    return (a.mean(0) - b.mean(0)) / np.sqrt(s2 * (1 / na + 1 / nb_))


# ---------------------------------------------------------------- NBS
def components(edges_on, pairs, n):
    """Lists of edge indices, one per connected component with at least one edge."""
    lab = np.arange(n)
    for e in np.flatnonzero(edges_on):
        a, b = lab[pairs[e, 0]], lab[pairs[e, 1]]
        if a != b:
            lab[lab == b] = a
    idx = np.flatnonzero(edges_on)
    lb = lab[pairs[idx, 0]]
    return [idx[lb == c] for c in np.unique(lb)]


def nbs(y, x, k, pairs, n_nodes, rng, thr=2.1, n_perm=5000, sign=1, null=None):
    """NBS for the contrast sign * (column k of x). With covariates, Freedman-Lane permutation, as the
    toolbox does. Returns [(edges, p by extent, p by intensity)]. A dict given as `null` receives the largest
    intensity of each permutation and the observed intensities."""
    def size(t):
        on = t > thr
        cs = components(on, pairs, n_nodes) if on.any() else []
        return cs, [len(c) for c in cs], [float((t[c] - thr).sum()) for c in cs]
    t, _ = ols_t(y, x, k)
    cs, ext, inten = size(sign * t)
    if not cs:
        return []
    z = np.delete(x, k, 1)
    fit = z @ np.linalg.pinv(z) @ y
    res = y - fit
    m_e, m_i = np.zeros(n_perm), np.zeros(n_perm)
    for i in range(n_perm):
        tp, _ = ols_t(fit + res[rng.permutation(len(y))], x, k)
        _, e, h = size(sign * tp)
        m_e[i], m_i[i] = max(e, default=0), max(h, default=0)
    if null is not None:
        null.update(largest=m_i, observed=inten)
    return [(c, float((m_e >= a).mean()), float((m_i >= b - 1e-12).mean())) for c, a, b in zip(cs, ext, inten)]


# ---------------------------------------------------------------- first level
def gamma_regressor(onsets, durations, n, tr=2.0, at=None, dt=0.05):
    """Boxcar convolved with FSL's gamma response, sampled at the slice-timing reference (mid TR)."""
    t = np.arange(0, n * tr + 30, dt)
    box = np.zeros(len(t))
    for o, d in zip(onsets, durations):
        box[int(round(o / dt)):int(round((o + d) / dt))] = 1
    h = stats.gamma.pdf(np.arange(0, 30, dt), a=4, scale=1.5)
    c = np.convolve(box, h / h.sum())[:len(t)]
    return c[np.round((np.arange(n) * tr + (tr / 2 if at is None else at)) / dt).astype(int)]


def cosines(n, cutoff, tr=2.0):
    k = int(np.floor(2 * n * tr / cutoff))
    return np.column_stack([np.cos(np.pi * (np.arange(n) + .5) * j / n) for j in range(1, k + 1)])


def first_level(y, x, cons):
    """GLM of y (V x T) on x with voxelwise AR(1) prewhitening (coefficients binned to 0.02). Returns cope
    and varcope, contrasts x V."""
    n = len(x)
    df = n - np.linalg.matrix_rank(x)
    r = y - (y @ np.linalg.pinv(x).T) @ x.T
    rho = (r[:, 1:] * r[:, :-1]).sum(1) / np.maximum((r ** 2).sum(1), 1e-12)
    rho = np.clip(np.round(rho / .02) * .02, -.5, .95)
    cope, var = np.zeros((len(cons), len(y)), np.float32), np.zeros((len(cons), len(y)), np.float32)
    for a in np.unique(rho):
        i = np.flatnonzero(rho == a)
        w = lambda m: np.concatenate([m[..., :1] * np.sqrt(1 - a * a), m[..., 1:] - a * m[..., :-1]], -1)
        xw, yw = w(x.T).T, w(y[i])
        xi = np.linalg.pinv(xw)
        b = yw @ xi.T
        s2 = ((yw - b @ xw.T) ** 2).sum(1) / df
        cc = np.einsum("ij,jk,ik->i", cons, xi @ xi.T, cons)
        cope[:, i] = (b @ cons.T).T
        var[:, i] = s2 * cc[:, None]
    return cope, var


# ---------------------------------------------------------------- group level
def flame1(cope, var, x, con, iters=40):
    """FLAME 1 for cope, var (N x V), design x and contrast con. Returns z, the group cope and the
    standardised residuals (N x V) for the smoothness."""
    n, v = cope.shape
    p = x.shape[1]
    s = np.maximum(cope.var(0, ddof=p) - var.mean(0), 0.05 * cope.var(0) + 1e-12)
    xx = np.einsum("ni,nj->nij", x, x)

    def parts(s):
        w = 1 / (var + s)
        a = np.einsum("nv,nij->vij", w, xx)
        ai = np.linalg.inv(a)
        b = np.einsum("vij,vj->vi", ai, np.einsum("nv,ni,nv->vi", w, x, cope))
        r = cope - x @ b.T
        return w, ai, b, r

    for _ in range(iters):  # Fisher scoring on the marginal posterior of the between-subject variance
        w, ai, b, r = parts(s)
        lev = np.einsum("ni,vij,nj->nv", x, ai, x) * w
        grad = -.5 * (w * (1 - lev)).sum(0) + .5 * (w ** 2 * r ** 2).sum(0)
        info = .5 * (w ** 2 * (1 - lev) ** 2).sum(0)
        new = np.maximum(s + np.clip(grad / info, -.9 * s, 5 * s + 1e-9), 1e-10)
        done = np.abs(new - s) < 1e-4 * (s + 1e-8)
        s = new
        if done.mean() > .999:
            break
    w, ai, b, r = parts(s)
    t = (b @ con) / np.sqrt(np.einsum("i,vij,j->v", con, ai, con))
    return t_to_z(t, n - p), b @ con, r * np.sqrt(w)


def t_to_z(t, df):
    a = np.abs(t)
    z = stats.norm.isf(np.maximum(stats.t.sf(a, df), 1e-300))
    return np.where(t < 0, -z, z)


def smoothness(res, mask):
    """dLh = |Lambda|^(1/2) of the residual fields (N x V in mask order), and the number of voxels; the
    estimator of FSL's smoothest, from the correlation of neighbouring voxels."""
    f = np.zeros((len(res),) + mask.shape, np.float32)
    r = res / np.sqrt((res ** 2).mean(0, keepdims=True) + 1e-12)
    f[:, mask] = r
    sig = []
    for k in range(3):
        a = np.take(f, range(mask.shape[k] - 1), axis=k + 1)
        b = np.take(f, range(1, mask.shape[k]), axis=k + 1)
        m = np.take(mask, range(mask.shape[k] - 1), axis=k) & np.take(mask, range(1, mask.shape[k]), axis=k)
        rho = float((a[:, m] * b[:, m]).mean())
        sig.append(-1 / (4 * np.log(rho)))  # variance of the Gaussian kernel, voxels^2
    fwhm = np.sqrt(8 * np.log(2) * np.array(sig))
    return float(np.prod([np.sqrt(1 / (2 * s)) for s in sig])), int(mask.sum()), fwhm


def grf_clusters(z, mask, dlh, thr=3.1, alpha=.05):
    """Clusters of z (volume) above thr inside mask, with their GRF p. Returns a label volume of the
    significant ones and a list of (label, size, p, peak index)."""
    lab, n = ndimage.label((z > thr) & mask, np.ones((3, 3, 3)))
    vol = mask.sum()
    em = vol * dlh * (thr ** 2 - 1) * np.exp(-thr ** 2 / 2) / (2 * np.pi) ** 2
    beta = (special.gamma(2.5) * em / (vol * stats.norm.sf(thr))) ** (2 / 3)
    sz = np.bincount(lab.ravel(), minlength=n + 1)
    out, keep = [], np.zeros(n + 1, int)
    for i in range(1, n + 1):
        p = 1 - np.exp(-em * np.exp(-beta * sz[i] ** (2 / 3)))
        if p < alpha:
            keep[i] = i
            out.append((i, int(sz[i]), float(p), np.unravel_index(np.argmax(np.where(lab == i, z, -np.inf)), z.shape)))
    return keep[lab], sorted(out, key=lambda c: -c[1])


# ---------------------------------------------------------------- TFCE
def neighbours(mask):
    """6-neighbours (index within the mask, -1 for none) of each voxel of the mask."""
    ix = -np.ones(np.array(mask.shape) + 2, np.int32)
    ix[1:-1, 1:-1, 1:-1][mask] = np.arange(mask.sum())
    p = np.argwhere(mask) + 1
    return np.stack([ix[tuple((p + d).T)] for d in
                     [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]], 1)


@nb.njit(cache=False)
def _root(par, i):
    while par[i] != i:
        par[i] = par[par[i]]
        i = par[i]
    return i


@nb.njit(cache=False)
def tfce(t, nei, order, n_pos):
    """Exact TFCE integral of extent^0.5 h^2 dh for the n_pos voxels with t > 0, `order` sorting t from high
    to low. Union-find from the top down: each set carries the height it was last settled at, and its own
    sum, and a voxel's value is the sum along its path of merges."""
    v = len(t)
    par = np.arange(v)
    size = np.zeros(v)
    last = np.zeros(v)
    acc = np.zeros(v)          # integral gathered by the set since it was formed
    up = -np.ones(v, np.int64)  # merge tree
    off = np.zeros(v)
    for k in range(n_pos):
        i = order[k]
        h = t[i]
        size[i], last[i] = 1., h
        for j in nei[i]:
            if j < 0 or size[j] == 0.:
                continue
            a, b = _root(par, j), _root(par, i)
            if a == b:
                continue
            for c in (a, b):
                acc[c] += np.sqrt(size[c]) * (last[c] ** 3 - h ** 3) / 3
                last[c] = h
            if size[a] < size[b]:
                a, b = b, a
            # b joins a: b's members keep what b had, and from now on gain what a gains
            par[b] = a
            up[b] = a
            off[b] = acc[b] - acc[a]
            size[a] += size[b]
    out = np.zeros(v)
    for k in range(n_pos):
        i = order[k]
        if up[i] < 0:
            acc[i] += np.sqrt(size[i]) * last[i] ** 3 / 3
    # resolve offsets from each voxel to its final root
    for k in range(n_pos):
        i = order[k]
        s, j = 0., i
        while up[j] >= 0:
            s += off[j]
            j = up[j]
        out[i] = s + acc[j]
    return out


@nb.njit(cache=False)
def tfce_max(t, order, cell, step, par, size, last, best):
    """Largest value of `tfce` over the voxels, without the map. All members of a set gain the same from the
    time they are joined, so each set needs to carry only the largest sum among its members. Works on a padded
    grid (`cell` is the place of each voxel in it, `step` its three strides), which needs no table of neighbours;
    the last four arguments are work space of the size of that grid."""
    par[:] = -1
    for i in order:
        h = np.float64(t[i])
        h3 = h * h * h
        b = cell[i]
        par[b], size[b], last[b], best[b] = b, 1, h3, 0.
        here = b
        for d in step:
            for j in (here + d, here - d):
                if par[j] < 0:
                    continue
                a = j
                while par[a] != a:
                    par[a] = par[par[a]]
                    a = par[a]
                if a == b:
                    continue
                best[a] += np.sqrt(size[a]) * (last[a] - h3) / 3
                best[b] += np.sqrt(size[b]) * (last[b] - h3) / 3
                last[a] = last[b] = h3
                if size[a] < size[b]:
                    a, b = b, a
                par[b] = a
                size[a] += size[b]
                best[a] = max(best[a], best[b])
                b = a
    top = 0.
    for i in order:
        c = cell[i]
        if par[c] == c:
            top = max(top, best[c] + np.sqrt(size[c]) * last[c] / 3)
    return top


def _order(t):
    """Voxels with t > 0 from high to low, in 65535 steps of the maximum: an integer radix sort, several times
    faster than a float sort. Rounding can put the maximum itself a step too high, which would wrap around and
    sort it last, hence the limit."""
    pos = np.flatnonzero(t > 0)
    q = (65535 - np.minimum(np.ceil(t[pos] * (65535 / t[pos].max())), 65535)).astype(np.uint16) if len(pos) else pos
    return pos[np.argsort(q, kind="stable")]


def tfce_map(t, nei):
    o = _order(t)
    return tfce(t.astype(np.float64), nei, o, len(o)) if len(o) else np.zeros(len(t))


def group_t(yc, ss, labels):
    """Student's t of group 0 minus group 1 for each row of `labels` (relabellings x subjects), from centred data."""
    n1 = labels.shape[1]
    nb1 = labels[0].sum()
    na = n1 - nb1
    m0 = (labels == 0).astype(np.float32) @ yc / np.float32(na)  # the mean of group 1 is -m0 na / nb1
    for m in m0:
        d = m * np.float32(1 + na / nb1)
        sw = np.maximum(ss - d ** 2 * np.float32(na * nb1 / n1), 1e-12)
        yield d / np.sqrt(sw * np.float32((1 / na + 1 / nb1) / (n1 - 2)))


def padded(mask):
    """Place of each voxel of the mask in a grid with a border of one, its strides and its size."""
    w = np.argwhere(mask)
    w = w - w.min(0) + 1
    sh = w.max(0) + 2
    step = np.array([sh[1] * sh[2], sh[2], 1])
    return (w @ step).astype(np.int64), step.astype(np.int64), int(sh.prod())


def null_maxima(y, g, grid, perms, batch=16):
    """Largest TFCE over voxels for g0 > g1 and g1 > g0 under each relabelling (rows of `perms`)."""
    cell, step, size = grid
    work = np.empty(size, np.int32), np.empty(size, np.int32), np.empty(size), np.empty(size)
    yc = (y - y.mean(0)).astype(np.float32)
    ss = (yc ** 2).sum(0)
    out = []
    for i in range(0, len(perms), batch):
        for t in group_t(yc, ss, g[perms[i:i + batch]]):
            out.append([tfce_max(u, _order(u), cell, step, *work) for u in (t, -t)])
    return np.array(out).reshape(-1, 2)
