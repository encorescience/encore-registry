"""Registration and resampling for ds001339, in numpy and scipy.

SPM8, SPM12 and FSL, which the paper used, cannot be pinned in a Python lock file, so the steps the paper
names are written here after the published algorithms. Sources of the choices:

- slice timing by sinc interpolation with a Hanning window, realignment to the 10th volume, coregistration to
  the high resolution T1, normalization to MNI152, 6 mm smoothing: the paper, "fMRI acquisition and
  processing", paragraph 2 (M1 of the claims file);
- slice order, sequential ascending: the dataset's task-iaps_bold.json;
- reference slice: the middle of the TR, a standard choice (SPM12's default for the microtime onset);
- normalization (a), SPM8's Normalise (Ashburner & Friston 1999): a 12-parameter affine fit and discrete
  cosine warps with a 25 mm cutoff, 16 iterations, bending energy, regularization 1, images smoothed 8 mm,
  which are the defaults in toolbox/OldNorm of SPM12, whose spm_normalise.m this follows;
- normalization (b), an affine registration with 12 parameters, as FSL's FLIRT does by default, fitted by least
  squares; FLIRT's default cost, the correlation ratio (Jenkinson & Smith 2001), is a variant (`affine_cr`);
- trilinear interpolation, the default of SPM8's Normalise (Write), applied once to the composed transform.
"""
import numpy as np
from scipy import ndimage as ndi
from scipy.optimize import minimize

FWHM = np.sqrt(8 * np.log(2))


def apply(M, x):
    """A 4 x 4 transform on points, 3 x n."""
    return M[:3, :3] @ x + M[:3, 3:]


def smooth(v, fwhm_mm, vox, mode="constant"):
    return ndi.gaussian_filter(v.astype(np.float32), [fwhm_mm / FWHM / s for s in vox], mode=mode, truncate=3)


def voxsize(A):
    return np.sqrt((A[:3, :3] ** 2).sum(0))


def sample(v, A, xyz, cval=0.0):
    """Trilinear value of volume v (voxel to mm affine A) at mm points, 3 x n."""
    return ndi.map_coordinates(v, apply(np.linalg.inv(A), xyz), order=1, mode="constant", cval=cval, output=np.float32)


def rigid(p):
    """Translations (mm) and rotations (radians) to a 4 x 4 matrix, rotations about x, y, z in SPM's order."""
    cx, cy, cz = np.cos(p[3:6]); sx, sy, sz = np.sin(p[3:6])
    Rx = np.array([[1, 0, 0], [0, cx, sx], [0, -sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, sz, 0], [-sz, cz, 0], [0, 0, 1]])
    M = np.eye(4); M[:3, :3] = Rx @ Ry @ Rz; M[:3, 3] = p[:3]
    return M


def params(M):
    """Inverse of rigid()."""
    R = M[:3, :3]
    ry = np.arcsin(np.clip(R[0, 2], -1, 1))
    return np.array([*M[:3, 3], np.arctan2(R[1, 2], R[2, 2]), ry, np.arctan2(R[0, 1], R[0, 0])])


def centred(A, shape):
    """The affine with its origin moved to the centre of the volume (the origins in the headers are nominal)."""
    B = A.copy(); B[:3, 3] = -A[:3, :3] @ ((np.array(shape[:3]) - 1) / 2)
    return B


# ---- time ------------------------------------------------------------------------------------------------------
def slice_time(d, tr=2.0, half=4):
    """Shift each slice (last spatial axis, acquired in ascending order) to the middle of the TR with a sinc
    kernel under a Hanning window of +-half volumes."""
    nz, nt = d.shape[2], d.shape[3]
    out = np.empty_like(d, dtype=np.float32)
    lags = np.arange(-half, half + 1)
    for z in range(nz):
        shift = 0.5 - z / nz                            # volumes from this slice's time to the reference time
        x = shift - lags
        w = np.sinc(x) * np.where(np.abs(x) <= half + 1, 0.5 * (1 + np.cos(np.pi * x / (half + 1))), 0)
        w /= w.sum()
        out[:, :, z] = ndi.correlate1d(d[:, :, z].astype(np.float32), w, axis=-1, mode="nearest")
    return out


# ---- realignment -----------------------------------------------------------------------------------------------
class Realigner:
    """Least squares rigid registration to a reference volume (Gauss-Newton with an intensity scale)."""

    def __init__(self, ref, A, fwhm=5.0, step=2):
        self.A, self.vox = A, voxsize(A)
        self.fwhm = fwhm
        r = smooth(ref, fwhm, self.vox, "nearest")
        self.shape = np.array(ref.shape)[:, None]
        g = np.stack(np.gradient(r)).reshape(3, -1)
        ijk = np.indices(ref.shape).reshape(3, -1)
        keep = (r.ravel() > 0.3 * np.percentile(r, 98)) & (ijk % step == 0).all(0) \
            & (ijk >= 2).all(0) & (ijk <= self.shape - 3).all(0)
        ijk = ijk[:, keep]
        self.x = apply(A, ijk.astype(float))
        gm = np.linalg.inv(A[:3, :3]).T @ g[:, keep]     # gradient in mm
        self.r = r.ravel()[keep]
        x = self.x
        J = np.stack([gm[0], gm[1], gm[2],
                      gm[1] * x[2] - gm[2] * x[1],       # derivatives with respect to rigid()'s angles at zero
                      gm[0] * x[2] - gm[2] * x[0],
                      gm[0] * x[1] - gm[1] * x[0], self.r], 1)
        self.J, self.H = J, np.linalg.inv(J.T @ J)

    def fit(self, vol, M=None, n=25):
        """The transform from reference mm to this volume's mm."""
        M = np.eye(4) if M is None else M
        v = smooth(vol, self.fwhm, self.vox, "nearest")
        iA = np.linalg.inv(self.A)
        for _ in range(n):
            c = apply(iA @ M, self.x)
            ok = ((c >= 0) & (c <= self.shape - 1)).all(0)
            f = ndi.map_coordinates(v, c, order=1, mode="nearest")
            s = (f[ok] @ self.r[ok]) / (self.r[ok] @ self.r[ok])
            d = self.H @ (self.J.T @ np.where(ok, f / s - self.r, 0))
            M = M @ np.linalg.inv(rigid(d[:6]))
            if np.abs(d[:3]).max() < 0.002 and np.abs(d[3:6]).max() < 4e-5:
                break
        return M


# ---- coregistration --------------------------------------------------------------------------------------------
def nmi(h):
    h = ndi.gaussian_filter(h, 7 / FWHM, mode="constant") + 1e-12
    h /= h.sum()
    a, b = h.sum(0), h.sum(1)
    return ((a * np.log2(a)).sum() + (b * np.log2(b)).sum()) / (h * np.log2(h)).sum()


def _bins(v, lo=0.5, hi=99.5, n=63):
    a, b = np.percentile(v, [lo, hi])
    return np.clip((v - a) / (b - a), 0, 1) * n


def coreg(ref, Aref, mov, Amov, start=None, seps=(6, 3)):
    """Rigid registration by normalized mutual information (Powell), as spm_coreg does. Returns the transform
    from reference mm to moving mm, and the NMI at the end."""
    vr, vm = voxsize(Aref), voxsize(Amov)
    p = np.zeros(6) if start is None else params(start)
    unit = np.array([1, 1, 1, .02, .02, .02])
    val = 0
    for sep in seps:
        a = _bins(smooth(ref, np.sqrt(max(sep ** 2 - vr.max() ** 2, 0)) + 1e-3, vr))
        b = _bins(smooth(mov, np.sqrt(max(sep ** 2 - vm.max() ** 2, 0)) + 1e-3, vm))
        st = np.maximum(np.round(sep / vr / 1.0), 1).astype(int)
        ijk = np.stack([q.ravel() for q in np.meshgrid(*[np.arange(0, n, s) for n, s in zip(ref.shape, st)], indexing="ij")])
        x = apply(Aref, ijk.astype(float)); av = np.round(a[tuple(ijk)]).astype(int)
        shape = np.array(mov.shape)[:, None]
        iA = np.linalg.inv(Amov)

        def cost(q):
            c = apply(iA @ rigid(q * unit), x)
            ok = ((c >= 0) & (c <= shape - 1)).all(0)
            if ok.sum() < 0.3 * ok.size:
                return 0.0
            f = ndi.map_coordinates(b, c[:, ok], order=1, output=np.float64)
            lo = np.floor(f).astype(int); w = f - lo
            h = np.bincount(av[ok] * 65 + lo, 1 - w, minlength=64 * 65) + np.bincount(av[ok] * 65 + lo + 1, w, minlength=64 * 65)
            return -nmi(h.reshape(64, 65))
        r = minimize(cost, p / unit, method="Powell", options=dict(xtol=0.01, ftol=1e-6, maxiter=20))
        p, val = r.x * unit, -r.fun
    return rigid(p), val


# ---- normalization --------------------------------------------------------------------------------------------
def affine_fit(T, AT, V, AV, start, step=4, dof=12, n=60, fwhm=8.0, start_smooth=16.0):
    """Affine from template mm to image mm, least squares with an intensity scale, on images smoothed 8 mm."""
    M = start.copy()
    for fw, st, d in ((start_smooth, 8, 7), (start_smooth, 8, 12), (fwhm, step, dof)):
        t, v = smooth(T, fw, voxsize(AT)), smooth(V, fw, voxsize(AV))
        s = np.maximum(np.round(st / voxsize(AT)), 1).astype(int)
        ijk = np.stack([q.ravel() for q in np.meshgrid(*[np.arange(0, k, i) for k, i in zip(T.shape, s)], indexing="ij")])
        x = apply(AT, ijk.astype(float)); tv = t[tuple(ijk)]
        G = np.stack(np.gradient(v)); iA = np.linalg.inv(AV); shape = np.array(V.shape)[:, None]
        last = np.inf
        for _ in range(n):
            y = apply(M, x); c = apply(iA, y)
            ok = ((c >= 0) & (c <= shape - 1)).all(0)
            f = ndi.map_coordinates(v, c[:, ok], order=1)
            g = iA[:3, :3].T @ np.stack([ndi.map_coordinates(q, c[:, ok], order=1) for q in G])
            tt, yy = tv[ok], y[:, ok]
            sc = (f @ tt) / (tt @ tt); r = f - sc * tt
            if d == 7:                                   # rigid and one zoom
                J = np.stack([*g, g[1] * yy[2] - g[2] * yy[1], g[0] * yy[2] - g[2] * yy[0], g[0] * yy[1] - g[1] * yy[0],
                              (g * yy).sum(0), -tt], 1)
            else:
                J = np.concatenate([g, (g[:, None] * yy[None]).reshape(9, -1), -tt[None]]).T
            q = -np.linalg.lstsq(J.T @ J, J.T @ r, rcond=None)[0]
            D = np.eye(4)
            if d == 7:
                D = rigid(np.clip(q[:6], -10, 10)); D[:3, :3] *= 1 + np.clip(q[6], -.1, .1)
            else:
                D[:3, 3] = q[:3]; D[:3, :3] += q[3:12].reshape(3, 3)
            M = D @ M
            e = (r ** 2).mean() / sc ** 2
            if abs(last - e) < 1e-6 * e:
                break
            last = e
    return M


def corr_ratio(tb, f, bins):
    """1 - correlation ratio: the variance of f left within the intensity bins tb of the template."""
    n = np.bincount(tb, minlength=bins); m = np.bincount(tb, f, bins); q = np.bincount(tb, f * f, bins)
    return (q - m ** 2 / np.maximum(n, 1)).sum() / max(len(f) * f.var(), 1e-12)


def affine_cr(T, AT, V, AV, start, scales=((8.0, 8), (4.0, 4)), bins=64):
    """Affine from template mm to image mm with FLIRT's default cost, the correlation ratio, refined from the
    least squares fit `start` by Powell's method at 8 and 4 mm. FLIRT's search over large angles is not needed."""
    unit = np.array([1, 1, 1] + [.02] * 9); p = np.zeros(12); iA = np.linalg.inv(AV); lim = np.array(V.shape)[:, None] - 1

    def moved(q):
        D = np.eye(4); q = q * unit; D[:3, 3] = q[:3]; D[:3, :3] += q[3:].reshape(3, 3)
        return start @ D
    for fw, sep in scales:
        t, v = smooth(T, fw, voxsize(AT)), smooth(V, fw, voxsize(AV))
        s = np.maximum(np.round(sep / voxsize(AT)), 1).astype(int)
        ijk = np.stack([q.ravel() for q in np.meshgrid(*[np.arange(0, k, i) for k, i in zip(T.shape, s)], indexing="ij")])
        x = apply(AT, ijk.astype(float)); tb = np.round(_bins(t, 0, 100, bins - 1)[tuple(ijk)]).astype(int)

        def cost(q):
            c = apply(iA @ moved(q), x); ok = ((c >= 0) & (c <= lim)).all(0)
            return corr_ratio(tb[ok], ndi.map_coordinates(v, c[:, ok], order=1, output=np.float64), bins) if ok.sum() > .3 * ok.size else 1.0
        p = minimize(cost, p, method="Powell", options=dict(xtol=0.01, ftol=1e-5, maxiter=6)).x
    return moved(p)


def dct(n, k, at=None):
    """Orthonormal discrete cosine basis with k functions, at voxel positions `at` (from 0)."""
    at = np.arange(n) if at is None else at
    j = np.arange(k)
    return np.cos(np.pi * (2 * at[:, None] + 1) * j / (2 * n)) * np.where(j == 0, np.sqrt(1 / n), np.sqrt(2 / n))


def warp_fit(T, AT, V, AV, M, cutoff=25.0, nits=16, reg=1.0, fwhm=8.0):
    """Cosine warps u (in template voxels) with f(M A_T (x + u(x))) = template x (w0 + w1 x + w2 y + w3 z).
    Follows snbasis in SPM's spm_normalise.m: bending energy prior, error variance corrected for smoothness."""
    vt = voxsize(AT)
    t, v = smooth(T, fwhm, vt), smooth(V, fwhm, voxsize(AV))
    t = t / t[t > t.mean() / 8].mean(); v = v / v[v > v.mean() / 8].mean()
    dim = np.array(T.shape)
    k = np.maximum(np.round(dim * vt / cutoff), 1).astype(int)
    st = np.maximum(np.round(fwhm / 2 / vt), 1).astype(int)
    ax = [np.arange(0, d, s) for d, s in zip(dim, st)]
    B = [dct(d, q, a.astype(float)) for d, q, a in zip(dim, k, ax)]
    shp = tuple(len(a) for a in ax)
    X = np.stack(np.meshgrid(*ax, indexing="ij")).astype(float)
    tv = t[np.ix_(*ax)]
    W = np.stack([tv] + [tv * (X[i] - dim[i] / 2) / dim[i] for i in range(3)])
    BB = [np.einsum("ai,aj->aij", b, b).reshape(len(b), -1) for b in B]
    kk = [(np.pi * np.arange(q) / d / s) ** 2 for q, d, s in zip(k, dim, vt)]
    E = kk[0][:, None, None] + kk[1][None, :, None] + kk[2][None, None, :]
    P = int(np.prod(k))
    prior = np.concatenate([(reg * E ** 2 * s ** 4).ravel() for s in vt] + [np.zeros(4)])
    full = np.linalg.inv(AV) @ M @ AT
    G = np.stack(np.gradient(v)); vs = np.array(V.shape).reshape(3, 1)
    theta = np.zeros(3 * P + 4); theta[3 * P] = 1
    fw, pvar = 30.0, np.inf
    sq = lambda w: np.einsum("abc,ai,bj,ck->ijk", w, *BB, optimize=True)
    si = lambda w: np.einsum("abc,ai,bj,ck->ijk", w, *B, optimize=True).ravel()
    perm = lambda w: w.reshape(k[0], k[0], k[1], k[1], k[2], k[2]).transpose(0, 2, 4, 1, 3, 5).reshape(P, P)
    for _ in range(nits):
        C = theta[:3 * P].reshape(3, *k)
        u = np.stack([np.einsum("ijk,ai,bj,ck->abc", c, *B, optimize=True) for c in C])
        c = apply(full, (X + u).reshape(3, -1))
        ok = ((c >= 0) & (c <= vs - 1)).all(0)
        f = ndi.map_coordinates(v, c, order=1).reshape(shp)
        g = (full[:3, :3].T @ np.stack([ndi.map_coordinates(q, c, order=1) for q in G])).reshape(3, *shp)
        m = ok.reshape(shp)
        r = (f - np.einsum("i,iabc->abc", theta[3 * P:], W)) * m
        ss = (r ** 2).sum()
        dr = [np.diff(r, axis=i) / (st[i] * vt[i]) for i in range(3)]
        fw = min(fw, np.sqrt(4 * np.log(2) * ss / (sum((q ** 2).sum() for q in dr) / 3)))
        frac = np.prod(np.minimum(st * vt / (fw * 1.0645), 1))
        var = ss / ((m.sum() - 3 * P - 4) * frac)
        scal = 1.0
        if var > pvar:
            scal, var = pvar / var, pvar
        pvar = var
        H = np.zeros((3 * P + 4,) * 2); b = np.zeros(3 * P + 4)
        for i in range(3):
            for j in range(i, 3):
                H[i * P:(i + 1) * P, j * P:(j + 1) * P] = perm(sq(g[i] * g[j] * m))
                H[j * P:(j + 1) * P, i * P:(i + 1) * P] = H[i * P:(i + 1) * P, j * P:(j + 1) * P].T
            for j in range(4):
                H[i * P:(i + 1) * P, 3 * P + j] = -si(g[i] * W[j] * m); H[3 * P + j, i * P:(i + 1) * P] = H[i * P:(i + 1) * P, 3 * P + j]
            b[i * P:(i + 1) * P] = si(g[i] * r)
        Wm = (W * m).reshape(4, -1)
        H[3 * P:, 3 * P:] = Wm @ Wm.T; b[3 * P:] = -Wm @ r.ravel()
        H /= var; b /= var
        theta = np.linalg.solve(H + np.diag(prior * scal), H @ theta - b)
    return theta[:3 * P].reshape(3, *k)


def warp_points(xyz, AT, dim, C=None):
    """Template mm points moved by the cosine warps C, still in template mm (before the affine)."""
    if C is None:
        return xyz
    v = apply(np.linalg.inv(AT), xyz)
    B = [dct(d, q, a) for d, q, a in zip(dim, C.shape[1:], v)]
    u = np.stack([np.einsum("ijk,ni,nj,nk->n", c, *B, optimize=True) for c in C])
    return apply(AT, v + u)
