"""Alignment measures, permutation tests and searchlights for Meshulam et al. (2021).

Labels M1 to M9 are those of the opening comment of claims/meshulam-2021.yaml, which cites the paper and its code
(github.com/me-sh/think_like_an_expert_paper at 318c793). Arrays are ordered student, item, voxel, where an item is a
30 s bin of a video or an exam question.

Choices of this module that the paper and its code leave open and that are standard:
- one set of 1000 shuffles is used for all voxels of a map (the code draws new ones in each searchlight);
- a searchlight in which a participant has no signal at all has no correlation and is left out of its map.
Taken from the code: a searchlight's correlation runs over all 125 voxels of the cube, where voxels outside the cortex
mask are 0 (load_epi puts zeros there and sl_function does not apply the mask). `inside_only=True` leaves them out.
"""
from __future__ import annotations

import zlib
from concurrent.futures import ThreadPoolExecutor

import numba as nb
import numpy as np

PAPER = "meshulam-2021"
SEED_STEPS = (0, 1000, 2000, 3000, 4000)
N_PERM = 1000                                              # M7


def generator(claim, step=0):
    return np.random.default_rng(zlib.crc32(f"{PAPER}/{claim}".encode()) + step)


def fisher_mean(r, axis):
    """Mean of correlations through Fisher's z (M6), ignoring missing ones."""
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.tanh(np.nanmean(np.arctanh(r), axis=axis))


def corr(x, y, axis=-1):
    x = x - x.mean(axis, keepdims=True)
    y = y - y.mean(axis, keepdims=True)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (x * y).sum(axis) / np.sqrt((x * x).sum(axis) * (y * y).sum(axis))


def others_mean(p):
    """For each student, the mean pattern of all other students (M4)."""
    return (p.sum(0, keepdims=True) - p) / (len(p) - 1)


def to_class(p):
    p = np.asarray(p, float)
    return corr(p, others_mean(p))


def to_experts(p, e):
    return corr(np.asarray(p, float), np.asarray(e, float)[None])


def expert_mean(patterns, scores):
    """Mean expert pattern of each question, without answers rated below 2 (M5)."""
    keep = np.asarray(scores) >= 2
    return np.nansum(np.where(keep[..., None], patterns, 0), 0) / keep.sum(0)[:, None]


def fdr(p):
    """Benjamini-Hochberg adjusted p values (M7); missing values stay missing."""
    p = np.asarray(p, float)
    out = np.full(p.shape, np.nan)
    ok = np.isfinite(p)
    q = p[ok]
    order = np.argsort(q)
    adj = q[order] * len(q) / np.arange(1, len(q) + 1)
    adj = np.minimum(np.minimum.accumulate(adj[::-1])[::-1], 1)
    back = np.empty_like(adj)
    back[order] = adj
    out[ok] = back
    return out


# --- permutation tests: one-sided, p = (count of null values at or above the observed + 1) / 1001 -------------------

def _unit(x, axis):
    x = x - x.mean(axis, keepdims=True)
    with np.errstate(invalid="ignore", divide="ignore"):
        return x / np.sqrt((x * x).sum(axis, keepdims=True))


def _chunks(n, size=2000):
    return [slice(i, min(i + size, n)) for i in range(0, n, size)]


def _over_voxels(work, n):
    with ThreadPoolExecutor(4) as ex:
        return list(ex.map(work, _chunks(n)))


def test_between(x, score, rng, n_perm=N_PERM):
    """Correlation across students of x (student, voxel) with the exam score; the null shuffles the scores."""
    u, y = _unit(np.asarray(x, np.float32), 0), _unit(np.asarray(score, float), 0).astype(np.float32)
    r = y @ u
    null_y = np.stack([y[rng.permutation(len(y))] for _ in range(n_perm)])
    count = np.zeros(u.shape[1])

    def work(s):
        count[s] = (null_y @ u[:, s] >= r[s] - 1e-6).sum(0)
    _over_voxels(work, u.shape[1])
    return r, np.where(np.isfinite(r), (count + 1) / (n_perm + 1), np.nan)


def test_within(a, score, rng, n_perm=N_PERM):
    """Mean over students of the correlation, across questions, of alignment a (student, question, voxel) with score
    (student, question). The null shuffles each student's scores; its mean over students is compared (Methods,
    Neural alignment to experts during the exam). Returns r, p, the p of the opposite sign, and r per student."""
    u, y = _unit(np.asarray(a, np.float32), 1), _unit(np.asarray(score, float), 1).astype(np.float32)
    n_s, n_q, n_v = u.shape
    each = np.einsum("sqv,sq->sv", u, y)
    z = np.arctanh(each).mean(0)
    null_y = np.stack([[y[s][rng.permutation(n_q)] for _ in range(n_perm)] for s in range(n_s)])
    up, down = np.zeros(n_v), np.zeros(n_v)

    def work(c):
        null = np.zeros((n_perm, c.stop - c.start), np.float32)
        for s in range(n_s):
            null += np.arctanh(np.clip(null_y[s] @ u[s][:, c], -0.999999, 0.999999))
        null /= n_s
        up[c] = (null >= z[c] - 1e-6).sum(0)
        down[c] = (null <= z[c] + 1e-6).sum(0)
    _over_voxels(work, n_v)
    bad = ~np.isfinite(z)
    p, q = ((np.where(bad, np.nan, k) + 1) / (n_perm + 1) for k in (up, down))
    return np.tanh(z), p, q, each


def test_direct(a, b, groups, rng):
    """Correlation across students of alignment-to-class a with alignment-to-experts b (student, item, voxel) in each
    item, averaged over the items of a group (a recap) and then over groups; the null shuffles students in each item
    (Methods, Correlation between alignment-to-class and alignment-to-experts)."""
    u, w = _unit(np.asarray(a, np.float32), 0), _unit(np.asarray(b, np.float32), 0)
    n_s, n_i, n_v = u.shape
    each = (u * w).sum(0)
    groups = np.asarray(groups)
    names, size = np.unique(groups, return_counts=True)
    weight = np.array([1 / size[names == g][0] / len(names) for g in groups], np.float32)
    # Fisher's z at both steps, so that the two averages are one weighted average of z
    z = (np.arctanh(each) * weight[:, None]).sum(0)
    perms = np.stack([[rng.permutation(n_s) for _ in range(N_PERM)] for _ in range(n_i)])
    count = np.zeros(n_v)

    def work(c):
        null = np.zeros((N_PERM, c.stop - c.start), np.float32)
        for i in range(n_i):
            null += weight[i] * np.arctanh(np.clip(_shuffled(u[:, i, c], w[:, i, c], perms[i]), -0.999999, 0.999999))
        count[c] = (null >= z[c] - 1e-6).sum(0)
    _over_voxels(work, n_v)
    return np.tanh(z), np.where(np.isfinite(z), (count + 1) / (N_PERM + 1), np.nan), each


@nb.njit(fastmath=True, nogil=True)
def _shuffled(u, w, perms):
    out = np.zeros((perms.shape[0], u.shape[1]), np.float32)
    for k in range(perms.shape[0]):
        for s in range(u.shape[0]):
            t = perms[k, s]
            for v in range(u.shape[1]):
                out[k, v] += u[t, v] * w[s, v]
    return out


def residual(y, x):
    """y minus its least-squares prediction from x, along the last axis (true minus predicted)."""
    x = x - x.mean(-1, keepdims=True)
    yc = y - y.mean(-1, keepdims=True)
    return yc - x * (x * yc).sum(-1, keepdims=True) / (x * x).sum(-1, keepdims=True)


def residual_over_items(a, length):
    """The same for alignment (student, item, voxel) against answer length (student, item)."""
    x = length - length.mean(1, keepdims=True)
    ac = a - a.mean(1, keepdims=True)
    slope = np.einsum("siv,si->sv", ac, x) / (x * x).sum(1)[:, None]
    return ac - slope[:, None, :] * x[:, :, None]


# --- knowledge structure (Methods, Knowledge structure alignment) ---------------------------------------------------

@nb.njit(fastmath=True, nogil=True)
def _normalise(x, out):
    for i in range(x.shape[0]):
        m = 0.0
        for k in range(x.shape[1]):
            m += x[i, k]
        m /= x.shape[1]
        s = 0.0
        for k in range(x.shape[1]):
            out[i, k] = x[i, k] - m
            s += out[i, k] * out[i, k]
        s = 1 / np.sqrt(s) if s > 1e-12 else 0.0
        for k in range(x.shape[1]):
            out[i, k] *= s


@nb.njit(fastmath=True, nogil=True)
def _cross(a, b, out):
    for i in range(a.shape[0]):
        for j in range(b.shape[0]):
            s = np.float32(0)
            for k in range(a.shape[1]):
                s += a[i, k] * b[j, k]
            out[i, j] = s


@nb.njit(nogil=True)
def _rows(a, b, out):
    """Correlation of each row of two square matrices, without the diagonal."""
    n = a.shape[0]
    for i in range(n):
        ma = mb = 0.0
        for j in range(n):
            if j != i:
                ma += a[i, j]
                mb += b[i, j]
        ma /= n - 1
        mb /= n - 1
        sab = saa = sbb = 0.0
        for j in range(n):
            if j != i:
                sab += (a[i, j] - ma) * (b[i, j] - mb)
                saa += (a[i, j] - ma) ** 2
                sbb += (b[i, j] - mb) ** 2
        out[i] = sab / np.sqrt(saa * sbb) if saa > 0 and sbb > 0 else np.nan


@nb.njit(nogil=True)
def knowledge_one(p, e, each_expert, keep, out):
    """One region. p: student, question, voxel; e: expert template (question, voxel); each_expert: expert, question,
    voxel, with keep (expert, question) marking answers rated 2 or more. out[k] is (student, question) for
    k = 0, to class, template the class averages' own matrix (reading a, the Methods);
        1, to class, template the mean of the other students' matrices (reading b, the code);
        2, to experts, both matrices against the expert template (the Methods);
        3, to experts, the student's matrix against the class template and the mean of the experts' matrices against
           the expert template (the code);
        4, as 1 with the other students' matrices averaged through Fisher's z. The code averages them as they are
           (np.mean, ROI_alignment_during_exam.ipynb), and so does 1; the Methods average through Fisher's z (M6)."""
    ns, nq, nv = p.shape
    total = np.zeros((nq, nv), np.float32)
    for s in range(ns):
        total += p[s]
    x, m = np.empty((nq, nv), np.float32), np.empty((nq, nv), np.float32)
    en = np.empty((nq, nv), np.float32)
    _normalise(e, en)
    mats = np.empty((ns, nq, nq))
    own, ex, k = np.empty((nq, nq)), np.empty((nq, nq)), np.empty((nq, nq))
    _cross(en, en, ex)
    for s in range(ns):
        _normalise(p[s], x)
        _normalise((total - p[s]) / np.float32(ns - 1), m)
        _cross(x, m, mats[s])
        _cross(m, m, own)
        _rows(mats[s], own, out[0, s])
        _cross(x, en, k)
        _rows(k, ex, out[2, s])
    summed, zs = np.zeros((nq, nq)), np.zeros((ns, nq, nq))
    for s in range(ns):
        summed += mats[s]
        for i in range(nq):
            for c in range(nq):
                zs[s, i, c] = np.arctanh(max(min(mats[s, i, c], 0.9999999), -0.9999999))
    zall = zs.sum(0)
    zsum, n = np.zeros((nq, nq)), np.zeros(nq)
    for j in range(each_expert.shape[0]):
        _normalise(each_expert[j], x)
        _cross(x, en, k)
        for i in range(nq):
            if keep[j, i]:
                n[i] += 1
                for c in range(nq):
                    zsum[i, c] += np.arctanh(min(k[i, c], 0.9999999))
    for i in range(nq):
        for c in range(nq):
            ex[i, c] = np.tanh(zsum[i, c] / n[i]) if n[i] > 0 else np.nan
    for s in range(ns):
        _rows(mats[s], (summed - mats[s]) / (ns - 1), out[1, s])
        _rows(mats[s], ex, out[3, s])
        _rows(mats[s], np.tanh((zall - zs[s]) / (ns - 1)), out[4, s])


def knowledge_roi(p, e, each_expert, keep):
    out = np.empty((5, p.shape[0], p.shape[1]))
    f = np.ascontiguousarray
    knowledge_one(f(p, np.float32), f(e, np.float32), f(each_expert, np.float32), np.asarray(keep), out)
    return out


# --- searchlights: cubes of 5 x 5 x 5 voxels (M8) --------------------------------------------------------------------

@nb.njit(fastmath=True, nogil=True)
def _box(v, a, b):
    """Sums over 5-voxel cubes of v, into b (a is scratch). Two voxels at each border are left at zero."""
    nx, ny, nz = v.shape
    b[:] = 0
    for i in range(nx):
        for j in range(ny):
            for k in range(2, nz - 2):
                a[i, j, k] = v[i, j, k - 2] + v[i, j, k - 1] + v[i, j, k] + v[i, j, k + 1] + v[i, j, k + 2]
    for i in range(nx):
        for j in range(2, ny - 2):
            for k in range(2, nz - 2):
                b[i, j, k] = a[i, j - 2, k] + a[i, j - 1, k] + a[i, j, k] + a[i, j + 1, k] + a[i, j + 2, k]
    a[:] = b
    b[:] = 0
    for i in range(2, nx - 2):
        for j in range(2, ny - 2):
            for k in range(2, nz - 2):
                b[i, j, k] = a[i - 2, j, k] + a[i - 1, j, k] + a[i, j, k] + a[i + 1, j, k] + a[i + 2, j, k]


@nb.njit(parallel=True, fastmath=True)
def _light(p, e, use_e, vox, cen, shape, size, out):
    """Per item: correlation in each cube of each student's pattern with the mean of the others (use_e False) or with
    e (item, voxel). p: student, item, voxel."""
    ns, ni, nv = p.shape
    nx, ny, nz = shape
    nc = len(cen)
    for i in nb.prange(ni):
        a = np.zeros((nx, ny, nz))
        b = np.zeros((nx, ny, nz))
        v = np.zeros((nx, ny, nz))
        g = np.zeros(nv)
        if use_e:
            for q in range(nv):
                g[q] = e[i, q]
        else:
            for s in range(ns):
                for q in range(nv):
                    g[q] += p[s, i, q]
        t = np.empty((5, nc))

        def_sum = (0, 1)
        for which in def_sum:
            for q in range(nv):
                v[vox[q, 0], vox[q, 1], vox[q, 2]] = g[q] if which == 0 else g[q] * g[q]
            _box(v, a, b)
            for c in range(nc):
                t[which, c] = b[cen[c, 0], cen[c, 1], cen[c, 2]]
        for s in range(ns):
            for which in (2, 3, 4):
                for q in range(nv):
                    x = p[s, i, q]
                    v[vox[q, 0], vox[q, 1], vox[q, 2]] = x if which == 2 else (x * x if which == 3 else x * g[q])
                _box(v, a, b)
                for c in range(nc):
                    t[which, c] = b[cen[c, 0], cen[c, 1], cen[c, 2]]
            for c in range(nc):
                n = size[c]
                sx, sxx = t[2, c], t[3, c]
                if use_e:
                    sm, smm, sxm = t[0, c], t[1, c], t[4, c]
                else:
                    sm, smm, sxm = t[0, c] - sx, t[1, c] - 2 * t[4, c] + sxx, t[4, c] - sxx
                vx, vm = sxx - sx * sx / n, smm - sm * sm / n
                out[s, i, c] = (sxm - sx * sm / n) / np.sqrt(vx * vm) if vx > 1e-6 and vm > 1e-6 else -2.0


@nb.njit(parallel=True)
def _light_knowledge(p, e, each_expert, keep, table, out):
    ns, nq, nv = p.shape
    n = table.shape[1]
    for c in nb.prange(len(table)):
        a = np.zeros((ns, nq, n), np.float32)
        b = np.zeros((nq, n), np.float32)
        x = np.zeros((each_expert.shape[0], nq, n), np.float32)
        for k in range(n):
            v = table[c, k]
            if v >= 0:
                for q in range(nq):
                    for s in range(ns):
                        a[s, q, k] = p[s, q, v]
                    for s in range(each_expert.shape[0]):
                        x[s, q, k] = each_expert[s, q, v]
                    b[q, k] = e[q, v]
        r = np.empty((5, ns, nq))
        knowledge_one(a, b, x, keep, r)
        out[:, :, :, c] = r


class Searchlight:
    """Cubes centred on the voxels of the cortex mask with at least 20% of the cube in the mask (M8)."""

    def __init__(self, space):
        cortex = space.cortex
        count = np.zeros(cortex.shape)
        _box(cortex.astype(float), np.zeros(cortex.shape), count)
        self.vox = np.argwhere(cortex)
        self.sel = space.index[cortex]                        # columns of the pattern arrays
        self.centre = np.argwhere(cortex & (count >= 0.2 * 125))
        self.count = count[tuple(self.centre.T)]
        self.shape = cortex.shape
        self.xyz = self.centre @ space.affine[:3, :3].T + space.affine[:3, 3]
        self.size = np.full(len(self.centre), 125.0)
        self.table = None

    def __len__(self):
        return len(self.centre)

    def map(self, p, e=None, inside_only=False):
        p = np.ascontiguousarray(p[..., self.sel], np.float32)
        use = e is not None
        e = np.ascontiguousarray(e[..., self.sel], np.float32) if use else np.zeros((1, 1), np.float32)
        out = np.empty((p.shape[0], p.shape[1], len(self)), np.float32)
        _light(p, e, use, self.vox, self.centre, self.shape, self.count if inside_only else self.size, out)
        out[out < -1.5] = np.nan
        return np.clip(out, -0.999999, 0.999999)

    def knowledge(self, p, e, each_expert, keep):
        if self.table is None:
            index = np.full(self.shape, -1)
            index[tuple(self.vox.T)] = np.arange(len(self.vox))
            o = np.stack(np.meshgrid(*[np.arange(-2, 3)] * 3, indexing="ij"), -1).reshape(-1, 3)
            at = self.centre[:, None] + o[None]
            self.table = index[at[..., 0], at[..., 1], at[..., 2]]
        f = lambda a: np.ascontiguousarray(a[..., self.sel], np.float32)
        out = np.empty((5, p.shape[0], p.shape[1], len(self)), np.float32)
        _light_knowledge(f(p), f(e), f(each_expert), np.asarray(keep), self.table, out)
        return out

    def volume(self, values, fill=np.nan):
        v = np.full(self.shape, fill, float)
        v[tuple(self.centre.T)] = values
        return v


def segment_alignment(light, patterns, students, inside_only=False):
    """Alignment-to-class of one video in every searchlight, averaged over its bins (student, voxel). Students
    without the video are missing."""
    here = np.isfinite(patterns[:, 0, 0])
    out = np.full((len(patterns), len(light)), np.nan, np.float32)
    here &= students
    out[here] = fisher_mean(light.map(patterns[here], inside_only=inside_only), 1)
    return out


def stable_index(per_segment, score, rng, alpha, n_perm=N_PERM):
    """The stable prediction index (Methods, Power analysis across lectures): the number of segments, in order of
    showing, from which the correlation of the running mean alignment with the score is significant and stays so.
    per_segment: segment, student, voxel. Returns the index (0 when never stable), r and p after each segment."""
    n, _, nv = per_segment.shape
    r, p = np.empty((n, nv)), np.empty((n, nv))
    state = rng.bit_generator.state
    for k in range(1, n + 1):
        rng.bit_generator.state = state                       # the same shuffles at every step
        r[k - 1], p[k - 1] = test_between(fisher_mean(per_segment[:k], 0), score, rng, n_perm)
    good = p < alpha
    tail = np.cumprod(good[::-1], 0).sum(0)                   # length of the significant run that reaches the end
    return np.where(tail > 0, n - tail + 1, 0), r, p


def clusters(volume):
    """Sizes of the face-connected clusters of a boolean volume, largest first."""
    from scipy import ndimage
    lab, n = ndimage.label(volume)
    return sorted((int(v) for v in np.bincount(lab.ravel())[1:]), reverse=True) if n else []
