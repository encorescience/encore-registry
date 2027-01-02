"""Statistics shared by the notebooks: crossnobis distances, whitened correlation with model matrices, and
the cluster-mass sign-swap test of the fMRI maps.

crossnobis and corr_cov are written out here for speed (one value per voxel or time point) and are
compared with rsatoolbox, the paper's software (M7), in the notebooks.
"""
import io
import zlib

import numba as nb
import numpy as np
import pandas as pd
from scipy import ndimage
from scipy.stats import norm
from scipy.stats import t as tdist

ORDERED = ["square", "rectangle", "isoTrapezoid", "parallelogram", "losange", "kite", "rightKite",
           "rustedHinge", "hinge", "trapezoid", "random"]
MODEL_FILES = {   # M8: matrices stored in the paper's code
    "geometric": "derive_theoretical_RDMs/symbolic/symbolic_sym_diss_mat.csv",
    "CNN": "derive_theoretical_RDMs/CNN/output/diss_mat_model-cornet_s_layer-IT.csv",
    "DINOv2": "derive_theoretical_RDMs/more_NNs/dino/last_layer",
    "skeleton1": "derive_theoretical_RDMs/skeletons/ayzenberg_lourenco_2019.csv",
    "skeleton2": "derive_theoretical_RDMs/skeletons/morfoisse_izard_2021.csv",
}


def seed(claim, k=0):
    """The protocol's seed: crc32 of 'sable-meyer-2026/<claim id>', plus k."""
    return zlib.crc32(f"sable-meyer-2026/{claim}".encode()) + k


def load_matrix(code_url, path, fetch):
    return pd.read_csv(io.BytesIO(fetch(code_url + path)), index_col=0)


def model_vector(mat, shapes):
    m = mat.reindex(index=shapes, columns=shapes).values.astype(float)
    return m[np.triu_indices(len(shapes), 1)]


# --------------------------------------------------------------------- crossnobis and corr_cov
def pair_matrix(n):
    i, j = np.triu_indices(n, 1)
    C = np.zeros((len(i), n))
    C[np.arange(len(i)), i], C[np.arange(len(i)), j] = 1, -1
    return C


def corr_cov(D, m, n):
    """Whitened correlation of distances D (... x pairs) with a model vector m over n conditions, as
    rsatoolbox's compare(method='corr_cov') with no sigma_k: centred, V = (C C')^2 elementwise."""
    C = pair_matrix(n)
    iV = np.linalg.inv((C @ C.T) ** 2)
    x = D - D.mean(-1, keepdims=True)
    y = m - m.mean()
    yv = iV @ y
    with np.errstate(invalid="ignore", divide="ignore"):
        return (x @ yv) / np.sqrt(np.einsum("...i,ij,...j->...", x, iV, x) * (y @ yv))


def crossnobis_runs(B):
    """Crossnobis over channels for B (run x condition x channel [x time]), identity noise:
    the mean over ordered pairs of different runs of the product of their condition differences."""
    R, n = B.shape[:2]
    C = pair_matrix(n)
    d = np.tensordot(C, B, (1, 1))                            # pair x run x channel [x time]
    s = d.sum(1)
    return ((s * s).sum(1) - (d * d).sum((1, 2))) / (R * (R - 1)) / B.shape[2]


def ball(r=3):
    g = np.array(np.meshgrid(*[np.arange(-r, r + 1)] * 3, indexing="ij")).reshape(3, -1)
    return g[:, (g ** 2).sum(0) < r * r].T                    # strictly inside, 93 voxels (Methods)


@nb.njit(fastmath=True)
def _sphere_sum(vol, ctr, off, out):
    nx, ny, nz, K = vol.shape
    for c in range(len(ctr)):
        out[c] = 0
        for o in range(len(off)):
            i, j, k = ctr[c, 0] + off[o, 0], ctr[c, 1] + off[o, 1], ctr[c, 2] + off[o, 2]
            if 0 <= i < nx and 0 <= j < ny and 0 <= k < nz:
                for q in range(K):
                    out[c, q] += vol[i, j, k, q]


def searchlight(b1, b2, mask):
    """Crossnobis between two runs in spheres of 3 voxels (M7). b1, b2: condition x voxel of the mask.
    Voxels outside the brain count as zeros, and centres with more than half of the sphere outside are
    dropped, as in the code. Returns distances (voxel of the mask x pair), NaN where dropped."""
    C = pair_matrix(len(b1)).astype(np.float32)
    ok = np.isfinite(b1).all(0) & np.isfinite(b2).all(0)
    p = np.where(ok, (C @ np.nan_to_num(b1)) * (C @ np.nan_to_num(b2)), 0)
    vol = np.zeros(mask.shape + (len(C) + 1,), np.float32)
    idx = np.nonzero(mask)
    vol[idx] = np.column_stack([p.T, ok])
    off = ball()
    out = np.zeros((len(idx[0]), len(C) + 1), np.float32)
    _sphere_sum(vol, np.array(idx).T, off, out)
    D = out[:, :-1] / len(off)
    D[out[:, -1] / len(off) < 0.5] = np.nan
    return D


@nb.njit(fastmath=True)
def _white(d1, d2, X, nbr, lam, out):
    """d1, d2: pair x voxel differences in the two runs; X: time x voxel residuals, unit sum of squares per
    degree of freedom; nbr: centre x neighbour, -1 outside."""
    P, T = d1.shape[0], X.shape[0]
    for c in range(len(nbr)):
        v = nbr[c][nbr[c] >= 0]
        n = len(v)
        Z = np.empty((T, n), np.float32)
        A, B = np.empty((n, P), np.float32), np.empty((n, P), np.float32)
        for a in range(n):
            for t in range(T):
                Z[t, a] = X[t, v[a]]
            for q in range(P):
                A[a, q], B[a, q] = d1[q, v[a]], d2[q, v[a]]
        S = np.dot(Z.T, Z)
        for a in range(n):
            s = S[a, a]
            for b in range(n):
                S[a, b] *= (1 - lam)
            S[a, a] = s
        W = np.linalg.solve(S, B)
        for q in range(P):
            r = 0.0
            for a in range(n):
                r += A[a, q] * W[a, q]
            out[c, q] = r / n


def searchlight_white(b1, b2, resid, dof, mask, n_lambda=400, step=2):
    """Reading O4b: the same with the noise covariance of the GLM residuals of both runs, shrunk towards
    its diagonal. The shrinkage intensity is that of Schaefer and Strimmer (2005), as in rsatoolbox's
    'shrinkage_diag', estimated in 400 spheres and averaged, one value per participant. To save time the
    spheres are centred on every second voxel along each axis (4 mm, a third of a sphere's diameter) and the
    distances of the others are interpolated linearly between them."""
    idx = np.array(np.nonzero(mask)).T
    num = np.full(mask.shape, -1)
    ok = np.isfinite(b1).all(0) & np.isfinite(b2).all(0) & (resid.std(0) > 0)
    num[tuple(idx[ok].T)] = np.flatnonzero(ok)
    pad = np.pad(num, 3, constant_values=-1)
    off = ball()
    nbr = np.stack([pad[tuple((idx + o + 3).T)] for o in off], 1)
    inside = (nbr >= 0).mean(1) >= 0.5
    keep = np.flatnonzero(inside & (idx % step == 0).all(1))
    X = resid / np.sqrt(dof)
    lam = []
    for c in keep[:: max(1, len(keep) // n_lambda)]:
        Z = X[:, nbr[c][nbr[c] >= 0]].astype(float) * np.sqrt(dof)
        Z = Z / Z.std(0)
        n = len(Z)
        r = Z.T @ Z / n
        vr = ((Z ** 2).T @ (Z ** 2) / n - r ** 2) / n
        o_ = ~np.eye(len(r), dtype=bool)
        lam.append(np.clip(vr[o_].sum() / (r[o_] ** 2).sum(), 0, 1))
    lam = float(np.mean(lam))
    C = pair_matrix(len(b1)).astype(np.float32)
    D = np.full((len(idx), len(C)), np.nan, np.float32)
    out = np.empty((len(keep), len(C)), np.float32)
    _white(np.ascontiguousarray(C @ np.nan_to_num(b1)), np.ascontiguousarray(C @ np.nan_to_num(b2)),
           np.ascontiguousarray(X.astype(np.float32)), nbr[keep], np.float32(lam), out)
    D[keep] = out
    if step > 1:
        k = np.array([0.5, 1, 0.5])
        k = k[:, None, None] * k[None, :, None] * k[None, None]
        at = tuple(idx.T)
        v = np.zeros(mask.shape, np.float32)
        v[tuple(idx[keep].T)] = 1
        w = ndimage.convolve(v, k, mode="constant")[at]
        for q in range(len(C)):
            v[tuple(idx[keep].T)] = out[:, q]
            D[:, q] = np.where(inside & (w > 0), ndimage.convolve(v, k, mode="constant")[at] / np.maximum(w, 1e-6), np.nan)
    return D, lam


# ------------------------------------------------------------------------- cluster-mass sign swaps
def _neighbours(mask):
    idx = np.array(np.nonzero(mask)).T
    num = np.full(np.array(mask.shape) + 2, -1)
    num[tuple((idx + 1).T)] = np.arange(len(idx))
    e = np.vstack([np.eye(3, dtype=int), -np.eye(3, dtype=int)])
    return np.stack([num[tuple((idx + 1 + o).T)] for o in e], 1).astype(np.int32)


@nb.njit(nogil=True)
def _max_mass(S, SS, thr2, nbr, n, two, zl, zt0, zdt, res):
    """For each row of S (sums over participants after a sign swap), the largest |mass| of the clusters of
    voxels beyond the threshold, in t and in z."""
    V = S.shape[1]
    lab = np.zeros(V, np.int32)
    stack = np.empty(V, np.int32)
    val = np.empty(V, np.float64)
    hit = np.empty(V, np.int32)
    for p in range(S.shape[0]):
        m = 0
        for v in range(V):
            s = S[p, v]
            if s * s > thr2[v] and (two or s > 0):
                hit[m] = v
                lab[v] = 1
                m += 1
                mu = s / n
                val[v] = mu / np.sqrt((SS[v] / n - mu * mu) / (n - 1))
        bt = bz = 0.0
        for h in range(m):
            if lab[hit[h]] != 1:
                continue
            top, mt, mz = 1, 0.0, 0.0
            stack[0] = hit[h]
            lab[hit[h]] = 2
            while top:
                top -= 1
                v = stack[top]
                x = val[v]
                mt += x
                a = (abs(x) - zt0) / zdt
                i = min(int(a), len(zl) - 2)
                z = zl[i] + (a - i) * (zl[i + 1] - zl[i])
                mz += z if x > 0 else -z
                for q in range(6):
                    w = nbr[v, q]
                    if w >= 0 and lab[w] == 1:
                        lab[w] = 2
                        stack[top] = w
                        top += 1
            bt, bz = max(bt, abs(mt)), max(bz, abs(mz))
        for h in range(m):
            lab[hit[h]] = 0
        res[p, 0], res[p, 1] = bt, bz


def smooth_maps(maps, mask, fwhm=8.0, vox=2.0):
    """Smooth each participant's map (voxels of the mask, NaN as zero) as nilearn does before the group test."""
    out = np.empty(maps.shape, np.float32)
    v = np.zeros(mask.shape, np.float32)
    for k, m in enumerate(maps):
        v[mask] = np.nan_to_num(m)
        out[k] = ndimage.gaussian_filter(v, fwhm / 2.3548 / vox, truncate=4)[mask]
    return out


def cluster_test(maps, mask, rng_seed, two_sided=True, n_perm=10000, p_voxel=1e-3, batch=250):
    """M5 (and, one-tailed, M7). maps: participant x voxel, already smoothed. Returns the group t and z
    maps, labels, and one row per cluster with its sign, size, peak, mass and corrected p in t and z
    (reading O1). The voxel threshold is the same in t and z, as both are monotonic."""
    n = len(maps)
    X = np.asarray(maps, np.float32)
    good = (X != 0).all(0)
    SS = (X.astype(np.float64) ** 2).sum(0)
    SS[~good] = np.inf
    tc = tdist.isf(p_voxel / (2 if two_sided else 1), n - 1)
    thr2 = tc ** 2 * n * SS / (n - 1 + tc ** 2)
    s = X.sum(0, dtype=np.float64)
    mu = s / n
    with np.errstate(invalid="ignore", divide="ignore"):
        t = np.where(good, mu / np.sqrt((SS / n - mu ** 2) / (n - 1)), 0)
    z = np.sign(t) * norm.isf(tdist.sf(np.abs(t), n - 1))
    hit = (np.abs(t) > tc) if two_sided else (t > tc)
    vol = np.zeros(mask.shape, int)
    vol[mask] = hit
    lab, k = ndimage.label(vol)
    lab = lab[mask]
    nbr = _neighbours(mask)
    zt0, zdt = tc * 0.999, 0.002
    zl = norm.isf(tdist.sf(zt0 + zdt * np.arange(60000), n - 1))
    rng = np.random.default_rng(rng_seed)
    null = np.empty((n_perm, 2))
    for a in range(0, n_perm, batch):
        g = (1 - 2 * rng.integers(0, 2, size=(min(batch, n_perm - a), n))).astype(np.float32)
        _max_mass(g @ X, SS, thr2, nbr, n, two_sided, zl, zt0, zdt, null[a:a + batch])
    xyz = np.array(np.nonzero(mask)).T * 2 + [-96.5, -132.5, -78.5]
    rows = []
    for c in range(1, k + 1):
        v = np.flatnonzero(lab == c)
        pk = v[np.argmax(np.abs(t[v]))]
        mt, mz = t[v].sum(), z[v].sum()
        rows.append(dict(label=c, sign=int(np.sign(mt)), cm3=len(v) * 0.008, x=xyz[pk, 0], y=xyz[pk, 1],
                         z=xyz[pk, 2], peak_t=t[pk], peak_z=z[pk], p_t=(null[:, 0] > abs(mt)).mean(),
                         p_z=(null[:, 1] > abs(mz)).mean()))
    df = pd.DataFrame(rows, columns=["label", "sign", "cm3", "x", "y", "z", "peak_t", "peak_z", "p_t", "p_z"])
    return dict(t=t.astype(np.float32), z=z.astype(np.float32), lab=lab,
                table=df.sort_values("p_t").reset_index(drop=True), n=n)
