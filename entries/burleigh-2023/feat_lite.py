"""The steps of an FSL FEAT analysis that Burleigh et al. (2023) describe, in numpy and numba.

FSL has no package for a locked Python environment, so its steps are written here from the paper's
Methods ("Functional MRI pre-processing", "Functional MRI univariate analysis", "Region-of-interest
analysis", "Whole-brain analyses") and the FSL papers they cite. Where a parameter comes from:

- three dummy volumes dropped, 7 mm smoothing, high-pass sigma 50 s, double-gamma HRF, one model per
  run, fixed effects over runs, FLAME 1 and 2 with outlier detection, z > 2.3 and cluster P < 0.05:
  the paper, as the claims file's Method F cites it.
- HRF shape (gamma means 6 and 16 s, SDs 2.449 and 4 s, ratio 6), filtering of the model with the data,
  12-parameter affine registration, 26-neighbour clusters: FSL's defaults (standard choices).
- registration goes from the mean EPI straight to the template, because the T1 images cannot be read
  (see the notebook). No slice-timing correction, because no file gives the slice order.

Nothing here draws random numbers.
"""
import math

import numba as nb
import numpy as np
import SimpleITK as sitk
from scipy import ndimage as ndi
from scipy import stats
from scipy.special import gamma, gammaln

TR = 2.0
VOX = 3.5            # mm, acquired voxel size
FWHM = 7.0           # mm
HP_SIGMA = 50.0      # s
Z_THRESHOLD = 2.3
CLUSTER_P = 0.05


# ---------------------------------------------------------------- resampling and motion
@nb.njit(fastmath=True, cache=False)
def _trilinear(v, M, pts, out):
    nx, ny, nz = v.shape
    for n in range(pts.shape[0]):
        i, j, k = pts[n, 0], pts[n, 1], pts[n, 2]
        x = M[0, 0] * i + M[0, 1] * j + M[0, 2] * k + M[0, 3]
        y = M[1, 0] * i + M[1, 1] * j + M[1, 2] * k + M[1, 3]
        z = M[2, 0] * i + M[2, 1] * j + M[2, 2] * k + M[2, 3]
        x0, y0, z0 = int(np.floor(x)), int(np.floor(y)), int(np.floor(z))
        fx, fy, fz = x - x0, y - y0, z - z0
        s = 0.0
        for a in range(2):
            xa = x0 + a
            if xa < 0 or xa >= nx:
                continue
            wa = fx if a else 1 - fx
            for b in range(2):
                yb = y0 + b
                if yb < 0 or yb >= ny:
                    continue
                wb = wa * (fy if b else 1 - fy)
                for c in range(2):
                    zc = z0 + c
                    if zc < 0 or zc >= nz:
                        continue
                    s += wb * (fz if c else 1 - fz) * v[xa, yb, zc]
        out[n] = s


def sample(vol, M, pts):
    """Trilinear values of `vol` at M @ (i, j, k, 1) for each row of `pts`; zero outside."""
    out = np.empty(len(pts), "f4")
    _trilinear(np.ascontiguousarray(vol, "f4"), np.asarray(M, float), np.asarray(pts, float), out)
    return out


def _rotation(p):
    a, b, c = p[:3]
    ca, sa, cb, sb, cc, sc = np.cos(a), np.sin(a), np.cos(b), np.sin(b), np.cos(c), np.sin(c)
    R = (np.array([[1, 0, 0], [0, ca, sa], [0, -sa, ca]]) @ np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]])
         @ np.array([[cc, sc, 0], [-sc, cc, 0], [0, 0, 1]]))
    M = np.eye(4)
    M[:3, :3] = R
    M[:3, 3] = p[3:]
    return M


class Rigid:
    """Six-parameter least-squares alignment to a reference volume (in place of MCFLIRT)."""

    def __init__(self, ref, mask):
        self.ref = ndi.gaussian_filter(ref.astype("f4"), 1.0)
        self.c = np.array(ref.shape) / 2 - .5
        idx = np.argwhere(ndi.binary_dilation(mask))
        self.idx = idx.astype(float)
        grad = np.stack(np.gradient(self.ref), -1)[tuple(idx.T)]
        self.v = self.ref[tuple(idx.T)]
        J = np.empty((len(idx), 7))
        for k in range(6):
            p = np.zeros(6)
            p[k] = 1e-4
            d = (self.matrix(p) - np.eye(4)) / 1e-4
            J[:, k] = (grad * (idx @ d[:3, :3].T + d[:3, 3])).sum(1)
        J[:, 6] = self.v
        self.P = np.linalg.solve(J.T @ J, J.T)

    def matrix(self, p):
        A, B = np.eye(4), np.eye(4)
        A[:3, 3], B[:3, 3] = self.c, -self.c
        return A @ _rotation(p) @ B

    def fit(self, moving, start=None, iterations=15):
        """Matrix from reference voxels to the moving volume's voxels."""
        m = ndi.gaussian_filter(moving.astype("f4"), 1.0, truncate=3)
        M = np.eye(4) if start is None else start.copy()
        for _ in range(iterations):
            o = sample(m, M, self.idx)
            d = self.P @ (o * (self.v.mean() / o.mean()) - self.v)
            M = M @ np.linalg.inv(self.matrix(d[:6]))
            if np.abs(d[:3]).max() * 30 < .003 and np.abs(d[3:6]).max() < .003:
                break
        return M

    def parameters(self, M):
        """Three rotations (radians) and three shifts (voxels)."""
        R = M[:3, :3]
        return np.r_[np.arctan2(R[1, 2], R[2, 2]), np.arcsin(np.clip(R[0, 2], -1, 1)), np.arctan2(R[0, 1], R[0, 0]),
                     R @ self.c + M[:3, 3] - self.c]


def brain_mask(mean):
    """Brain mask of a mean EPI (in place of BET): Otsu threshold, largest component, holes filled."""
    s = ndi.gaussian_filter(mean, .7)
    h, e = np.histogram(s, 256, (0, np.percentile(s, 99.5)))
    c = (e[1:] + e[:-1]) / 2
    w, mu = np.cumsum(h), np.cumsum(h * c)
    t = c[np.argmax((mu[-1] * w / w[-1] - mu) ** 2 / (w * (w[-1] - w) + 1e-9))] * .9
    lab, _ = ndi.label(ndi.binary_opening(s > t, iterations=2))
    b = lab == 1 + np.argmax(np.bincount(lab.ravel())[1:])
    b = ndi.binary_closing(np.pad(b, 4), iterations=3)[4:-4, 4:-4, 4:-4]
    for k in range(b.shape[2]):
        b[:, :, k] = ndi.binary_fill_holes(b[:, :, k])
    return b


def _to_itk(a, affine):
    im = sitk.GetImageFromArray(np.asarray(a, "f4").transpose(2, 1, 0))
    L = np.diag([-1, -1, 1, 1.]) @ affine
    z = np.sqrt((L[:3, :3] ** 2).sum(0))
    im.SetSpacing(z.tolist())
    im.SetDirection((L[:3, :3] / z).ravel().tolist())
    im.SetOrigin(L[:3, 3].tolist())
    return im


def register(epi, mask, affine, template, template_mask, template_affine):
    """12-parameter affine from template mm to EPI mm (mutual information; in place of FLIRT)."""
    sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)
    fixed, moving = _to_itk(template * template_mask, template_affine), _to_itk(epi * mask, affine)
    flip = np.array([-1, -1, 1.])
    cf = (template_affine @ np.r_[np.argwhere(template_mask).mean(0), 1])[:3]
    cm = (affine @ np.r_[np.argwhere(mask).mean(0), 1])[:3]
    region = sitk.GetImageFromArray(ndi.binary_dilation(template_mask, iterations=3).astype("u1").transpose(2, 1, 0))
    region.CopyInformation(fixed)

    def run(tx, smooth, shrink, step):
        R = sitk.ImageRegistrationMethod()
        R.SetMetricAsMattesMutualInformation(40)
        R.SetMetricFixedMask(region)
        R.SetMetricSamplingStrategy(R.NONE)                # every voxel: with a sample, the optimum moved by 2 mm under 0.3% noise
        R.SetInterpolator(sitk.sitkLinear)
        R.SetOptimizerAsRegularStepGradientDescent(step, 1e-4, 400, .8)
        R.SetOptimizerScalesFromPhysicalShift()
        R.SetShrinkFactorsPerLevel(shrink)
        R.SetSmoothingSigmasPerLevel(smooth)
        R.SetSmoothingSigmasAreSpecifiedInPhysicalUnits(True)
        R.SetInitialTransform(tx, True)
        R.Execute(fixed, moving)
        return R.GetMetricValue()                          # minus the mutual information: lower is better

    # several starts, since a single one can stop in a local optimum: the best mutual information is kept
    rigids = []
    for pitch in (-.25, 0., .25):
        r = sitk.Euler3DTransform()
        r.SetCenter((cf * flip).tolist())
        r.SetRotation(pitch, 0., 0.)
        r.SetTranslation(((cm - cf) * flip).tolist())
        rigids.append((run(r, [6, 3], [4, 2], 2.), len(rigids), r))
    fits = []
    for _, k, r in sorted(rigids, key=lambda q: q[:2])[:2]:
        tx = sitk.AffineTransform(3)
        tx.SetCenter(r.GetCenter())
        tx.SetMatrix(r.GetMatrix())
        tx.SetTranslation(r.GetTranslation())
        fits.append((run(tx, [4, 2, 1], [3, 2, 1], 1.), k, tx))
    tx = min(fits, key=lambda q: q[:2])[2]
    A, c, t = np.array(tx.GetMatrix()).reshape(3, 3), np.array(tx.GetCenter()), np.array(tx.GetTranslation())
    G = np.eye(4)
    G[:3, :3], G[:3, 3] = A, t + c - A @ c
    F = np.diag([-1, -1, 1, 1.])
    return F @ G @ F


# ---------------------------------------------------------------- first level
def highpass_matrix(T, sigma):
    """FSL's high-pass filter, a Gaussian-weighted local straight-line fit, as a matrix; sigma in volumes."""
    H, t = np.empty((T, T)), np.arange(T)
    for i in range(T):
        w, x = np.exp(-.5 * ((t - i) / sigma) ** 2), t - i
        A, B, C = w.sum(), (w * x).sum(), (w * x * x).sum()
        H[i] = w * (C - B * x) / (A * C - B * B)
    return np.eye(T) - H


def _hrf(dt):
    t = np.maximum(np.arange(0, 32, dt), 1e-9)

    def g(mean, sd):
        a, b = (mean / sd) ** 2, sd ** 2 / mean
        return np.exp((a - 1) * np.log(t) - t / b - a * np.log(b) - gammaln(a))
    return g(6, 2.449) - g(16, 4) / 6


def regressor(onsets, duration, T, dt=.05, derivative=False):
    """Events of height 1 convolved with the HRF, at the middle of each volume. Onsets in s from volume 0."""
    lead = 20.0
    box = np.zeros(int((T * TR + 2 * lead) / dt))
    for o in onsets:
        a = int(round((o + lead) / dt))
        box[a:a + max(1, int(round(duration / dt)))] += 1
    x = np.convolve(box, _hrf(dt))[:len(box)] * dt
    if derivative:
        x = np.gradient(x, dt)
    return x[np.round((lead + np.arange(T) * TR + TR / 2) / dt).astype(int)]


def whitening(R, mask, smooth=1.3):
    """Per-voxel whitening filter from residuals R (T, V): Tukey-tapered autocorrelation, smoothed in space (FILM)."""
    T, lags, nf = len(R), int(round(np.sqrt(len(R)))), 2 ** int(np.ceil(np.log2(2 * len(R))))
    F = np.fft.rfft(R, nf, axis=0)
    ac = np.fft.irfft(F.real ** 2 + F.imag ** 2, nf, axis=0)[:lags + 1]
    ac /= ac[0] + 1e-20
    vol, w = np.zeros(mask.shape, "f4"), ndi.gaussian_filter(mask.astype("f4"), smooth)
    for k in range(1, lags + 1):
        vol[mask] = ac[k]
        ac[k] = (ndi.gaussian_filter(vol, smooth) / np.maximum(w, 1e-3))[mask]
    ac *= (.5 * (1 + np.cos(np.pi * np.arange(lags + 1) / lags)))[:, None]
    full = np.zeros((nf, R.shape[1]), "f4")
    full[:lags + 1] = ac
    full[-lags:] = ac[1:][::-1]
    return (1 / np.sqrt(np.maximum(np.fft.rfft(full, axis=0).real, 1e-2))).astype("f4"), nf


def gls(Y, X, C, W, nf):
    """Generalised least squares with the filter W. Returns contrast estimates and variances (V, K)."""
    T, P = X.shape
    Yw = np.fft.irfft(np.fft.rfft(Y, nf, axis=0) * W, nf, axis=0)[:T]
    XF = np.fft.rfft(X, nf, axis=0)
    Xw = np.stack([np.fft.irfft(XF[:, p, None] * W, nf, axis=0)[:T] for p in range(P)]).astype("f4")
    Xv = Xw.transpose(2, 0, 1)                                   # V, P, T
    A = (Xv @ Xv.transpose(0, 2, 1)).astype(float)
    b = (Xv @ Yw.T.astype("f4")[:, :, None])[..., 0].astype(float)
    A += np.eye(P) * (1e-9 * np.trace(A, axis1=1, axis2=2))[:, None, None]
    iA = np.linalg.inv(A)
    g = (iA @ b[:, :, None])[..., 0]
    s2 = ((Yw ** 2).sum(0) - (g * b).sum(1)) / (T - P)
    CA = C[None] @ iA
    return g @ C.T, (CA * C[None]).sum(2) * s2[:, None]


# ---------------------------------------------------------------- group level
@nb.njit(parallel=True, fastmath=False, cache=False)
def _flame(Y, S, ng):
    """Posterior of the group mean for known first-level variances S and unknown between-person variance b,
    summed over a grid of b with the reference prior of Woolrich et al. (2004). This is the posterior that
    FLAME 2 samples. Returns mean, P(mean < 0), P(mean > 0) and the modal b."""
    n, V = Y.shape
    mean, lo, hi, mode = np.zeros(V), np.ones(V), np.ones(V), np.zeros(V)
    for v in nb.prange(V):
        y, s = Y[:, v], S[:, v]
        scale = np.var(y) + 1e-20
        lw, mm, zz = np.empty(ng), np.empty(ng), np.empty(ng)
        for q in range(ng):
            b = scale * np.exp(-9.0 + 14.0 * q / (ng - 1))
            sw = swy = sl = sw2 = 0.0
            for i in range(n):
                w = 1 / (s[i] + b)
                sw += w
                swy += w * y[i]
                sl += np.log(w)
                sw2 += w * w
            m = swy / sw
            rss = 0.0
            for i in range(n):
                rss += (y[i] - m) ** 2 / (s[i] + b)
            lw[q] = .5 * sl - .5 * np.log(sw) - .5 * rss + .5 * np.log(sw2) + np.log(b)
            mm[q], zz[q] = m, m * np.sqrt(sw)
        top = lw.max()
        tot = a = c = d = 0.0
        for q in range(ng):
            w = np.exp(lw[q] - top)
            tot += w
            a += w * mm[q]
            c += w * .5 * math.erfc(zz[q] / np.sqrt(2.0))
            d += w * .5 * math.erfc(-zz[q] / np.sqrt(2.0))
        mean[v], lo[v], hi[v] = a / tot, c / tot, d / tot
        mode[v] = scale * np.exp(-9.0 + 14.0 * np.argmax(lw) / (ng - 1))
    return mean, lo, hi, mode


@nb.njit(parallel=True, cache=False)
def _outliers(Y, S, B, iterations=60):
    """Mixture of Woolrich (2008): each person is an outlier with probability p and then has extra variance.
    Fitted by EM per voxel. Returns the extra variance to add per person, where the mixture is better by BIC."""
    n, V = Y.shape
    extra = np.zeros_like(Y)
    used = np.zeros(V, nb.boolean)
    for v in nb.prange(V):
        y, s, b = Y[:, v], S[:, v], B[v]
        sw = swy = 0.0
        for i in range(n):
            sw += 1 / (s[i] + b)
            swy += y[i] / (s[i] + b)
        mu = swy / sw
        ll0 = 0.0
        for i in range(n):
            ll0 += -.5 * np.log(s[i] + b) - .5 * (y[i] - mu) ** 2 / (s[i] + b)
        p, t = .1, 9 * (b + s.mean())
        r = np.zeros(n)
        ll = 0.0
        for _ in range(iterations):
            ll = 0.0
            for i in range(n):
                a = np.log(1 - p) - .5 * np.log(s[i] + b) - .5 * (y[i] - mu) ** 2 / (s[i] + b)
                o = np.log(p) - .5 * np.log(s[i] + t) - .5 * (y[i] - mu) ** 2 / (s[i] + t)
                m = max(a, o)
                den = np.exp(a - m) + np.exp(o - m)
                r[i] = np.exp(o - m) / den
                ll += m + np.log(den)
            sw = swy = nb_ = nt = eb = et = 0.0
            for i in range(n):
                w = (1 - r[i]) / (s[i] + b) + r[i] / (s[i] + t)
                sw += w
                swy += w * y[i]
            mu = swy / sw
            for i in range(n):
                e = (y[i] - mu) ** 2
                eb += (1 - r[i]) * ((b / (b + s[i])) ** 2 * e + b * s[i] / (b + s[i]))
                et += r[i] * ((t / (t + s[i])) ** 2 * e + t * s[i] / (t + s[i]))
                nb_ += 1 - r[i]
                nt += r[i]
            b = max(eb / max(nb_, 1e-6), 1e-12)
            t = max(et / max(nt, 1e-6), b)
            p = min(max(nt / n, 1e-3), .5)
        if 2 * (ll - ll0) > 2 * np.log(n):
            used[v] = True
            for i in range(n):
                extra[i, v] = r[i] * (t - b)
    return extra, used


def group_mean(Y, S, outliers=True, grid=45):
    """z map of the group mean (people, voxels), with FLAME 1 and 2 and outlier de-weighting.

    Returns z, standardised residuals, and the share of voxels where outliers were de-weighted."""
    Y, S = np.asarray(Y, float), np.asarray(S, float)
    mean, lo, hi, b = _flame(Y, S, grid)
    share = 0.0
    if outliers:
        near = np.flatnonzero(np.minimum(lo, hi) < stats.norm.sf(1))      # |z| > 1, where a cluster could form
        extra, used = _outliers(Y[:, near], S[:, near], b[near])
        share = used.sum() / Y.shape[1]
        S = S.copy()
        S[:, near] += extra
        q = near[used]
        if len(q):
            mean[q], lo[q], hi[q], b[q] = _flame(Y[:, q], S[:, q], grid)
    z = np.where(mean > 0, stats.norm.isf(np.maximum(lo, 1e-300)), -stats.norm.isf(np.maximum(hi, 1e-300)))
    return z, (Y - mean) / np.sqrt(S + b), share


# FSL smoothest's correction of the smoothness estimate for the degrees of freedom of the residuals
_DOF = np.array([[6, 1.3757105], [8, 1.2272151], [10, 1.1606988], [12, 1.1235677], [15, 1.0913060], [20, 1.0632924],
                 [25, 1.0483053], [30, 1.0390117], [40, 1.0281339], [50, 1.0219834]])


def smoothness(residuals, mask):
    """FSL's DLH (roughness per voxel) from standardised residuals (people, voxels in mask)."""
    n = len(residuals)
    R = np.zeros((n,) + mask.shape, "f4")
    R[:, mask] = residuals / np.sqrt((residuals ** 2).mean(0))
    sig = []
    for ax in range(3):
        a = [slice(None)] * 3
        c = [slice(None)] * 3
        a[ax], c[ax] = slice(1, None), slice(None, -1)
        both = mask[tuple(a)] & mask[tuple(c)]
        u, w = R[(slice(None),) + tuple(a)][:, both], R[(slice(None),) + tuple(c)][:, both]
        rho = (u * w).sum() / (.5 * (u ** 2 + w ** 2)).sum()
        sig.append(-1 / (4 * np.log(abs(rho))))
    dlh = np.prod(sig) ** -.5 / np.sqrt(8) * np.interp(n - 1, _DOF[:, 0], _DOF[:, 1])
    return dlh, np.sqrt(8 * np.log(2) * np.array(sig))


def cluster_p(k, z, volume, dlh):
    """Corrected P of a cluster of k voxels above z (Friston et al. 1994, as in FSL's cluster)."""
    em = volume * dlh * (2 * np.pi) ** -2 * (z ** 2 - 1) * np.exp(-z ** 2 / 2)
    beta = (gamma(2.5) * em / (volume * stats.norm.sf(z))) ** (2 / 3)
    return 1 - np.exp(-em * np.exp(-beta * np.asarray(k, float) ** (2 / 3)))


def clusters(zvals, residuals, mask, affine, z=Z_THRESHOLD, alpha=CLUSTER_P):
    """Clusters above z in the mask. `zvals` and `residuals` are over mask voxels.

    Returns a list (largest first) of size, P, peak z, peak mm and the cluster's boolean volume, and the
    smallest size that reaches alpha."""
    dlh, fwhm = smoothness(residuals, mask)
    vol = np.zeros(mask.shape)
    vol[mask] = zvals
    lab, n = ndi.label(vol > z, np.ones((3, 3, 3)))
    V = int(mask.sum())
    out = []
    for c in range(1, n + 1):
        m = lab == c
        k = int(m.sum())
        peak = np.unravel_index(np.argmax(np.where(m, vol, -np.inf)), vol.shape)
        out.append(dict(size=k, p=float(cluster_p(k, z, V, dlh)), z=float(vol[peak]),
                        mm=tuple(int(round(x)) for x in (affine @ np.r_[peak, 1])[:3]), voxels=m))
    out.sort(key=lambda d: -d["size"])
    sizes = np.arange(1, V + 1)
    ok = cluster_p(sizes, z, V, dlh) < alpha
    return out, (int(sizes[ok][0]) if ok.any() else V + 1), fwhm
