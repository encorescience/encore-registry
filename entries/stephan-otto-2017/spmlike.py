"""A NumPy port of the parts of SPM8 that Stephan-Otto et al. (2017) name in their Methods.

The paper analysed its images with SPM8 under MATLAB 2009a, which cannot be installed from a Python
lock file. The functions here follow the published SPM source (GitHub spm/spm8 at commit
SPM8_COMMIT, and spm/spm12, folder toolbox/OldNorm, at commit SPM12_COMMIT for the "old" normalise
that SPM8 used). Each docstring names the SPM function it follows and says where it differs.
Parameters are SPM8's defaults unless the paper gives another value.

Coordinates: voxel indices are 0-based here, affines are NIfTI affines (voxel to mm).
"""

from __future__ import annotations

import numpy as np
from scipy import linalg, ndimage, special, stats

SPM8_COMMIT = "29d67c03ecd49bac7daca905c734aacc15dadc78"
SPM12_COMMIT = "03ac9473cad402407b6472228377c0167fdc54b8"
FWHM = np.sqrt(8 * np.log(2))


# ---------------------------------------------------------------------------------------------
# Images
# ---------------------------------------------------------------------------------------------
def voxel_sizes(affine):
    return np.sqrt((affine[:3, :3] ** 2).sum(0))


def spm_global(volume):
    """spm_global: mean of the voxels above one eighth of the image mean."""
    return volume[volume > volume.mean() / 8].mean()


def smooth(volume, fwhm_mm, affine):
    """Gaussian smoothing with zeros outside the image, as spm_smooth."""
    sigma = fwhm_mm / FWHM / voxel_sizes(affine)
    return ndimage.gaussian_filter(volume, sigma, mode="constant", truncate=3.5)


def apply(affine, points):
    """points: 3 x N."""
    return affine[:3, :3] @ points + affine[:3, 3:4]


def sample(volume, points, gradient=False):
    """Trilinear interpolation at 3 x N voxel positions, with the exact derivatives of the
    interpolant when asked (spm_sample_vol, hold 1). Positions must lie inside the image."""
    dims = np.array(volume.shape)
    base = np.clip(np.floor(points).astype(np.int64), 0, (dims - 2)[:, None])
    fx, fy, fz = points - base
    stride = np.array([dims[1] * dims[2], dims[2], 1])
    index = stride @ base
    flat = volume.ravel()
    v = {(i, j, k): flat[index + i * stride[0] + j * stride[1] + k * stride[2]]
         for i in (0, 1) for j in (0, 1) for k in (0, 1)}
    x = {(j, k): v[0, j, k] + fx * (v[1, j, k] - v[0, j, k]) for j in (0, 1) for k in (0, 1)}
    y0, y1 = x[0, 0] + fy * (x[1, 0] - x[0, 0]), x[0, 1] + fy * (x[1, 1] - x[0, 1])
    value = y0 + fz * (y1 - y0)
    if not gradient:
        return value
    dx = {(j, k): v[1, j, k] - v[0, j, k] for j in (0, 1) for k in (0, 1)}
    gx0, gx1 = dx[0, 0] + fy * (dx[1, 0] - dx[0, 0]), dx[0, 1] + fy * (dx[1, 1] - dx[0, 1])
    gy0, gy1 = x[1, 0] - x[0, 0], x[1, 1] - x[0, 1]
    return value, np.stack([gx0 + fz * (gx1 - gx0), gy0 + fz * (gy1 - gy0), y1 - y0])


def inside(points, shape):
    top = np.array(shape)[:, None] - 1
    return ((points >= 0) & (points <= top)).all(0)


def spm_matrix(p):
    """spm_matrix: translations, rotations (pitch, roll, yaw), zooms, shears."""
    p = np.concatenate([p, [0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0][len(p):]])
    t = np.eye(4); t[:3, 3] = p[:3]
    c, s = np.cos(p[3:6]), np.sin(p[3:6])
    r1 = np.array([[1, 0, 0, 0], [0, c[0], s[0], 0], [0, -s[0], c[0], 0], [0, 0, 0, 1.0]])
    r2 = np.array([[c[1], 0, s[1], 0], [0, 1, 0, 0], [-s[1], 0, c[1], 0], [0, 0, 0, 1.0]])
    r3 = np.array([[c[2], s[2], 0, 0], [-s[2], c[2], 0, 0], [0, 0, 1, 0], [0, 0, 0, 1.0]])
    z = np.diag([*p[6:9], 1.0])
    h = np.eye(4); h[0, 1], h[0, 2], h[1, 2] = p[9:12]
    return t @ r1 @ r2 @ r3 @ z @ h


# ---------------------------------------------------------------------------------------------
# Realignment (spm_realign, registering every volume to the first)
# ---------------------------------------------------------------------------------------------
def realign(data, affine, sep=4.0, fwhm=5.0, max_iter=64):
    """Six rigid-body parameters per volume (mm, radians), and the volume-to-first transforms.

    Follows spm_realign without the second pass to the mean, as the paper aligned to the first
    image: 5 mm smoothing, points every 4 mm, Gauss-Newton with an intensity scale. Differences:
    linear interpolation in place of quadratic B-splines, points limited to the head (above 0.4
    of the image's global mean) in place of SPM's pruning to 90% quality, and each volume starts from the
    estimate of the one before it."""
    shape = data.shape[:3]
    first = smooth(data[..., 0].astype(np.float32), fwhm, affine)
    step = sep / voxel_sizes(affine)
    axes = [np.arange(0.5, n - 1.5, s) for n, s in zip(shape, step)]
    grid = np.stack(np.meshgrid(*axes, indexing="ij")).reshape(3, -1)
    value, grad = sample(first, grid, gradient=True)
    keep = value > 0.4 * spm_global(first)
    grid, value, grad = grid[:, keep], value[keep], grad[:, keep]
    inverse = np.linalg.inv(affine)
    mm = apply(affine, grid)

    def moved(p, m=mm):
        return apply(inverse, apply(spm_matrix(p), m))

    eps, design = 1e-4, np.empty((grid.shape[1], 7))
    base = moved(np.zeros(6))
    for i in range(6):
        p = np.zeros(6); p[i] = eps
        design[:, i] = -(((moved(p) - base) / eps) * grad).sum(0)
    design[:, 6] = value
    params, current = np.zeros((data.shape[3], 6)), np.eye(4)
    for t in range(1, data.shape[3]):
        vol = smooth(data[..., t].astype(np.float32), fwhm, affine)
        previous = np.inf
        for _ in range(max_iter):
            points = apply(inverse, apply(current, mm))
            ok = inside(points, shape)
            f, a = sample(vol, points[:, ok]), design[ok]
            # vol(current x) = scale * (first(x) - gradient * d), solved for the motion d and the scale
            solution = np.linalg.solve(a.T @ a, a.T @ f)
            residual = ((f - a @ solution) ** 2).mean() / solution[6] ** 2
            current = current @ spm_matrix(solution[:6] / solution[6])
            if abs(previous - residual) < 1e-6 * previous:
                break
            previous = residual
        params[t] = rigid_parameters(current)
    return params


def rigid_parameters(m):
    """spm_imatrix for a rigid-body matrix."""
    r = m[:3, :3]
    ry = np.arcsin(np.clip(r[0, 2], -1, 1))
    c = np.cos(ry)
    rx = np.arctan2(r[1, 2] / c, r[2, 2] / c)
    rz = np.arctan2(r[0, 1] / c, r[0, 0] / c)
    return np.array([*m[:3, 3], rx, ry, rz])


# ---------------------------------------------------------------------------------------------
# Spatial normalisation (spm_normalise: spm_affreg, then the DCT warps of spm_brainwarp)
# ---------------------------------------------------------------------------------------------
_MNI_MU = np.array([0.0667, 0.0039, 0.0008, 0.0333, 0.0071, 0.1071])
_MNI_ISIG = 1e4 * np.array([
    [0.0902, -0.0345, -0.0106, -0.0025, -0.0005, -0.0163],
    [-0.0345, 0.7901, 0.3883, 0.0041, -0.0103, -0.0116],
    [-0.0106, 0.3883, 2.2599, 0.0113, 0.0396, -0.0060],
    [-0.0025, 0.0041, 0.0113, 0.0925, 0.0471, -0.0440],
    [-0.0005, -0.0103, 0.0396, 0.0471, 0.2964, -0.0062],
    [-0.0163, -0.0116, -0.0060, -0.0440, -0.0062, 0.1144]])
_a, _b, _c, _d, _e = 0.8876, 0.0784, -0.1749, 5.3894, 0.2655
# spm_affine_priors: a brain to MNI, MNI to a brain, and one brain to another
AFFINE_PRIORS = {"mni": (_MNI_MU, _MNI_ISIG), "imni": (-_MNI_MU, _MNI_ISIG),
                 "subj": (np.zeros(6), 1e3 * np.array([
                     [_a, _b, _b, _c, _b, _c], [_b, _d, _e, _b, _e, _b], [_b, _e, _d, _b, _e, _b],
                     [_c, _b, _b, _a, _b, _c], [_b, _e, _e, _b, _d, _b], [_c, _b, _b, _c, _b, _a]]))}


def _penalty_terms(m, prior):
    """Value-free first and second derivatives of the affine prior (spm_affreg, reg)."""
    mu, isig = AFFINE_PRIORS[prior]

    def log_strain(q):
        t = (spm_matrix(np.concatenate([np.zeros(6), q])) @ m)[:3, :3]
        w, v = np.linalg.eigh(t.T @ t)
        s = 0.5 * (v * np.log(w)) @ v.T
        return np.array([s[0, 0], s[1, 0], s[2, 0], s[1, 1], s[2, 1], s[2, 2]]) - mu
    q0, eps = np.array([1, 1, 1, 0, 0, 0.0]), 1e-5
    e = log_strain(q0)
    jac = np.stack([(log_strain(q0 + eps * np.eye(6)[i]) - e) / eps for i in range(6)], 1)
    return 2 * jac.T @ isig @ e, 2 * jac.T @ isig @ jac


def affine_register(template, t_aff, source, s_aff, m, scale=1.0, sep=8.0, prior="mni"):
    """spm_affreg for one template: M maps source mm to template mm. The symmetric least-squares
    cost (template to source and back), the smoothness-corrected variance, and the prior on zooms and shears are
    SPM's; the prior's second derivative uses the Gauss-Newton approximation."""
    def grid(shape, affine):
        step = sep / voxel_sizes(affine)
        g = np.stack(np.meshgrid(*[np.arange(0, n - 1.5, s) for n, s in zip(shape, step)], indexing="ij")).reshape(3, -1)
        return g + 0.25        # SPM jitters the points by 0 to 0.5 voxel; the mean is used here

    x, y = grid(template.shape, t_aff), grid(source.shape, s_aff)
    g, dg = sample(template, x, True)
    f, df = sample(source, y, True)
    p0 = np.array([0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0.0])

    def derivative(affine_a, inverse):
        """d(voxel position)/d(parameters), as R in spm_affreg."""
        out = []
        for i in range(12):
            p = p0.copy(); p[i] += 1e-4
            step = np.linalg.inv(spm_matrix(p)) if inverse else spm_matrix(p)
            out.append((np.linalg.inv(affine_a) @ step @ affine_a - np.eye(4))[:3] / 1e-4)
        return out

    def rows(points, grad, last, terms):
        cols = [((term[:, :3] @ points + term[:, 3:4]) * grad).sum(0) for term in terms]
        return np.stack([*cols, last], 1)

    width, previous, rounds, estimate = np.full(3, np.inf), np.inf, 0, True
    terms_t = derivative(t_aff, True)
    for _ in range(256):
        full = m @ s_aff
        pos = apply(np.linalg.inv(full) @ t_aff, x)
        ok = inside(pos, source.shape)
        t = sample(source, pos[:, ok])
        a1 = rows(x[:, ok], dg[:, ok], t / scale ** 2, terms_t)
        b1 = g[ok] - t / scale
        back = np.linalg.inv(t_aff) @ full
        pos = apply(back, y)
        ok = inside(pos, template.shape)
        t, dt = sample(template, pos[:, ok], True)
        a2 = rows(y[:, ok], df[:, ok], -t, derivative(full, False))
        b2 = f[ok] - t * scale
        if estimate:
            ds = np.linalg.inv(back[:3, :3]).T @ df[:, ok] - dt * scale
            dss = (ds ** 2).sum(1)
            width = np.minimum(width, (2 * dss / (b2 ** 2).sum()) ** -0.5 * voxel_sizes(t_aff))
            smo = np.prod(np.minimum(2 * sep / np.sqrt(2 * np.pi) / width, 1))
            estimate, rounds = False, rounds + 1
        alpha, beta = a1.T @ a1 + a2.T @ a2, a1.T @ b1 + a2.T @ b2
        n = len(b1) + len(b2)
        ss = (b1 ** 2).sum() + (b2 ** 2).sum()
        sig2 = ss / (n * smo)
        d1, d2 = np.zeros(13), np.zeros((13, 13))
        d1[6:12], d2[6:12, 6:12] = _penalty_terms(m, prior)
        step = np.linalg.solve(alpha / sig2 + d2, beta / sig2 - d1)
        scale -= step[12]
        m = spm_matrix(p0 + step[:12]) @ m
        ss /= n
        if np.isfinite(previous) and (previous - ss) / previous < 1e-6:
            estimate = True
        previous = ss
        if rounds > 3:
            break
    return m, scale


def dct_basis(n, k, derivative=False):
    """spm_dctmtx."""
    x = np.arange(n)[:, None]
    j = np.arange(k)[None]
    if derivative:
        return -np.sqrt(2 / n) * np.sin(np.pi * (2 * x + 1) * j / (2 * n)) * np.pi * j / n
    c = np.sqrt(2 / n) * np.cos(np.pi * (2 * x + 1) * j / (2 * n))
    c[:, 0] = 1 / np.sqrt(n)
    return c


def normalise(source, s_aff, template, t_aff, fwhm_source=8.0, fwhm_template=0.0, cutoff=25.0, iterations=16, reg=1.0, sep=None, prior="mni"):
    """spm_normalise: returns {Affine, Tr, ...}. Source smoothed by 8 mm, 25 mm DCT cut-off, 16
    iterations, regularisation 1 (SPM8's defaults). The start is a translation
    that matches the centres of mass, in place of setting the origin by hand. `sep` is the spacing
    of the points compared (mm), by default the larger of the two smoothings, as in SPM."""
    f = smooth(source.astype(np.float64), fwhm_source, s_aff) if fwhm_source else source.astype(np.float64)
    f = f / spm_global(f)
    g = smooth(template.astype(np.float64), fwhm_template, t_aff) if fwhm_template else template.astype(np.float64)
    g = g / spm_global(g)

    def centre(v, affine):
        w = np.where(v > 0.5, v, 0)
        return apply(affine, np.array(ndimage.center_of_mass(w))[:, None])[:, 0]

    m = np.eye(4)
    m[:3, 3] = centre(g, t_aff) - centre(f, s_aff)
    sep = sep or max(fwhm_source, fwhm_template, voxel_sizes(s_aff).max(), voxel_sizes(t_aff).max())
    m, scale = affine_register(g, t_aff, f, s_aff, m, sep=sep, prior=prior)
    m, scale = affine_register(g, t_aff, f, s_aff, m, scale, sep=sep / 2, prior=prior)
    affine = np.linalg.inv(np.linalg.inv(t_aff) @ m @ s_aff)      # template voxel to source voxel

    vx, dims = voxel_sizes(t_aff), np.array(g.shape)
    k = np.maximum(np.round(dims * vx / cutoff).astype(int), 1)
    step = np.maximum(np.round(sep / vx).astype(int), 1)
    axes = [np.arange(0, n - 1, s) for n, s in zip(dims, step)]
    x = np.stack(np.meshgrid(*axes, indexing="ij")).reshape(3, -1).astype(float)
    gx, dgx = sample(g, x, True)
    basis = [dct_basis(n, kk)[a] for n, kk, a in zip(dims, k, axes)]
    dbasis = [dct_basis(n, kk, True)[a] for n, kk, a in zip(dims, k, axes)]

    def product(bx, by, bz):
        return np.einsum("ia,jb,kc->ijkabc", bx, by, bz).reshape(x.shape[1], -1)

    b = product(*basis)
    grads = [product(*[dbasis[j] if j == i else basis[j] for j in range(3)]) for i in range(3)]
    kx, ky, kz = [(np.pi * np.arange(kk) / n / v) ** 2 for kk, n, v in zip(k, dims, vx)]
    kx, ky, kz = np.meshgrid(kx, ky, kz, indexing="ij")
    bend = (kz ** 2 + ky ** 2 + kx ** 2 + 2 * kz * ky + 2 * kz * kx + 2 * ky * kx).ravel() * reg
    nb = b.shape[1]
    penalty = np.concatenate([bend * v ** 4 for v in vx] + [np.zeros(4)])
    coef = np.zeros(3 * nb + 4); coef[3 * nb] = 1
    width, variance = 30.0, np.inf
    linear = affine[:3, :3]
    for _ in range(iterations):
        tr = coef[:3 * nb].reshape(3, nb)
        warped = x + tr @ b.T
        pos = apply(affine, warped)
        ok = inside(pos, f.shape) & (pos < np.array(f.shape)[:, None] - 1).all(0)
        fx, dfx = sample(f, pos[:, ok], True)
        dfx = linear.T @ dfx
        p = pos[:, ok]
        gain = coef[3 * nb] + coef[3 * nb + 1:] @ p
        dv = fx - gain * gx[ok]
        # smoothness of the residual, for the effective number of samples (spm_brainwarp.c)
        jac = np.stack([[(i == j) + grads[i][ok] @ tr[j] for j in range(3)] for i in range(3)])
        dr = np.einsum("ijn,jn->in", jac, dfx) - gain * dgx[:, ok]
        ss, n = (dv ** 2).sum(), ok.sum()
        fw = (1 / np.sqrt(2 * (dr ** 2).sum(1) / ss)) * FWHM * vx / np.sqrt(1)
        width = min(width, float(np.mean(fw)))
        factor = np.prod(np.minimum(step * vx / (width * 1.0645), 1))
        var = ss / max(factor * n, 1)
        ratio = variance / var if var > variance else 1.0
        var = variance = min(var, variance)
        a = np.empty((n, 3 * nb + 4))      # double precision: single made the fit depend on the thread count
        for i in range(3):
            a[:, i * nb:(i + 1) * nb] = -dfx[i][:, None] * b[ok]
        a[:, 3 * nb] = gx[ok]
        a[:, 3 * nb + 1:] = (gx[ok] * p).T
        alpha = (a.T @ a) / var
        beta = (a.T @ dv) / var
        coef = linalg.solve(alpha + np.diag(penalty * ratio), alpha @ coef + beta, assume_a="pos")
    tr = coef[:3 * nb].reshape(3, *k)
    final = float(np.corrcoef(fx, gain * gx[ok])[0, 1])
    return {"affine": affine, "tr": tr, "k": k, "dims": dims, "t_aff": t_aff, "correlation": final}


def _dct_at(position, n, k):
    """The DCT basis at any voxel position, so the warp can be read between template voxels."""
    j = np.arange(k)[None]
    c = np.sqrt(2 / n) * np.cos(np.pi * (2 * position[:, None] + 1) * j / (2 * n))
    c[:, 0] = 1 / np.sqrt(n)
    return c


def warp_grid(sn, axes_mm):
    """Source voxel positions (3 x nx x ny x nz) of a grid in template mm (spm_write_sn)."""
    inverse = np.linalg.inv(sn["t_aff"])
    if not np.allclose(inverse[:3, :3], np.diag(np.diag(inverse[:3, :3]))):
        raise ValueError("the template's axes must be parallel to the mm axes")
    vox = [inverse[i, i] * np.asarray(a) + inverse[i, 3] for i, a in enumerate(axes_mm)]
    bases = [_dct_at(v, n, k) for v, n, k in zip(vox, sn["dims"], sn["k"])]
    moved = np.einsum("mabc,ia,jb,kc->mijk", sn["tr"], *bases, optimize=True)
    moved += np.stack(np.meshgrid(*vox, indexing="ij"))
    return apply(sn["affine"], moved.reshape(3, -1)).reshape(moved.shape)


# ---------------------------------------------------------------------------------------------
# First level (spm_fMRI_design, spm_spm)
# ---------------------------------------------------------------------------------------------
MICROTIME = 16


def hrf_basis(tr):
    """spm_get_bf, 'hrf (with time derivative)': the canonical HRF and its derivative,
    orthogonalised, at tr / 16."""
    dt = tr / MICROTIME

    def hrf(shift):
        u = np.arange(0, int(32 / dt) + 1) - shift / dt
        h = stats.gamma.pdf(u, 6, scale=1 / dt) - stats.gamma.pdf(u, 16, scale=1 / dt) / 6
        return h / h.sum()

    canonical = hrf(0.0)
    derivative = canonical - hrf(1.0)
    derivative = derivative - canonical * (canonical @ derivative) / (canonical @ canonical)
    return np.stack([canonical, derivative], 1)


def event_regressors(onsets, duration, n_scans, tr):
    """Canonical and derivative columns for one event type, sampled at the start of each scan
    (SPM8's default reference bin, T0 = 1). A zero duration is a one-bin event of height 1/dt, as
    in spm_get_ons."""
    dt = tr / MICROTIME
    pre = 32
    u = np.zeros(n_scans * MICROTIME + pre + 1)
    for onset in np.asarray(onsets, float):
        start = int(round(onset / dt)) + pre
        stop = start + max(int(round(duration / dt)), 1)
        u[max(start, 0):min(stop, len(u))] += 1.0 if duration > 0 else 1 / dt
    basis = hrf_basis(tr)
    return np.stack([np.convolve(u, basis[:, i])[pre:pre + n_scans * MICROTIME:MICROTIME] for i in range(2)], 1)


def highpass_basis(n_scans, tr, cutoff):
    """spm_filter: the discrete cosine set below 1/cutoff, without the constant."""
    order = int(np.fix(2 * n_scans * tr / cutoff + 1))
    return dct_basis(n_scans, order)[:, 1:]


def ar_components(n, a=0.2):
    """spm_Ce for one session: AR(1) with a = 0.2, linearised in a."""
    lag = np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
    def q(v):
        return v ** lag / (1 - v ** 2)
    slope = (q(a + 1e-6) - q(a)) / 1e-6
    return [q(a) - slope * a, q(a) + slope * a]


def reml(yy, x, components, n_samples, iterations=32):
    """spm_reml: covariance components by Fisher scoring. yy is the sample covariance (n x n)
    averaged over n_samples voxels."""
    n = len(yy)
    x = np.linalg.svd(x, full_matrices=False)[0][:, :np.linalg.matrix_rank(x)]
    h = np.array([float(np.any(np.diag(q))) for q in components])
    change = np.inf
    for _ in range(iterations):
        c = sum(hi * q for hi, q in zip(h, components))
        ic = np.linalg.inv(c)
        icx = ic @ x
        p = ic - icx @ np.linalg.inv(x.T @ icx) @ icx.T
        u = np.eye(n) - p @ yy
        pq = [p @ q for q in components]
        grad = np.array([-(a.T * u).sum() * n_samples / 2 for a in pq])
        hess = np.array([[-(a.T * b).sum() * n_samples / 2 for b in pq] for a in pq])
        step = -np.linalg.solve(hess - np.eye(len(h)) * 1e-12, grad)
        while True:                       # keep the covariance positive definite
            trial = sum((hi + s) * q for hi, s, q in zip(h, step, components))
            if np.linalg.eigvalsh(trial)[0] > 0:
                break
            step = step / 2
        h = h + step
        new = float(grad @ step)
        if abs(new) < 1e-1 or abs(change - new) < 1e-9:
            break
        change = new
    v = sum(hi * q for hi, q in zip(h, components))
    return v * n / np.trace(v), h


def whitener(v):
    w, u = np.linalg.eigh(v)
    return (u / np.sqrt(np.maximum(w, 1e-12))) @ u.T


def f_statistic(y, x, null):
    """F over voxels for the columns of x beyond the column space of null; also returns df."""
    def rss(d):
        q = np.linalg.svd(d, full_matrices=False)
        q = q[0][:, q[1] > 1e-10 * q[1][0]]
        return (y ** 2).sum(0) - ((q.T @ y) ** 2).sum(0), q.shape[1]
    full, rank = rss(x)
    reduced, rank0 = rss(null)
    df1, df2 = rank - rank0, len(y) - rank
    return (reduced - full) / df1 / np.maximum(full / df2, 1e-12), df1, df2, full


def fit_first_level(y, events, confounds, tr, highpass=200.0):
    """y: scans x voxels. events: list of (name, two columns). Returns the canonical beta of each
    event type, after the 200 s filter and pre-whitening with one AR(1) + white noise model per
    run, estimated from the voxels that respond (F for the event regressors, p < 0.001), as
    spm_spm. Also returns the residual variance and the lag-1 correlation of the noise model."""
    n = len(y)
    x_events = np.hstack([c for _, c in events])
    x = np.hstack([x_events, confounds, np.ones((n, 1))])
    k = highpass_basis(n, tr, highpass)
    def filt(a):
        return a - k @ (k.T @ a)
    yf, xf = filt(y), filt(x)
    f, df1, df2, rss = f_statistic(yf, xf, xf[:, x_events.shape[1]:])
    active = f > stats.f.isf(0.001, df1, df2 - k.shape[1])
    if active.sum() < 100:
        active = np.ones(y.shape[1], bool)
    ya = y[:, active] / np.sqrt(np.maximum(rss[active], 1e-12) / (df2 - k.shape[1]))
    yy = (ya @ ya.T) / ya.shape[1]
    v, h = reml(yy, np.hstack([x, k]), ar_components(n), ya.shape[1])
    w = whitener(v)
    yw, xw = filt(w @ y), filt(w @ x)
    beta = np.linalg.pinv(xw) @ yw
    residual = yw - xw @ beta
    df = n - np.linalg.matrix_rank(xw) - k.shape[1]
    return ({name: beta[2 * i].astype(np.float32) for i, (name, _) in enumerate(events)},
            (residual ** 2).sum(0) / df, float(v[0, 1] / v[0, 0]), int(active.sum()))


# ---------------------------------------------------------------------------------------------
# Second level and random field theory (spm_spm, spm_est_smoothness, spm_P_RF, spm_uc)
# ---------------------------------------------------------------------------------------------
def ec_density_t(t, df):
    """spm_P_RF: Euler characteristic densities of a T field, dimensions 0 to 3."""
    a = 4 * np.log(2)
    b = np.exp(special.gammaln((df + 1) / 2) - special.gammaln(df / 2))
    c = (1 + t ** 2 / df) ** ((1 - df) / 2)
    return np.array([stats.t.sf(t, df), a ** 0.5 / (2 * np.pi) * c,
                     a / (2 * np.pi) ** 1.5 * c * t / (df / 2) ** 0.5 * b,
                     a ** 1.5 / (2 * np.pi) ** 2 * c * ((df - 1) * t ** 2 / df - 1)])


def p_rf(c, k, t, df, resels):
    """spm_P_RF for one T field: corrected p of c or more clusters of k or more resels above t."""
    d = 4
    g = np.sqrt(np.pi) / special.gamma(np.arange(1, d + 1) / 2)
    ec = np.maximum(ec_density_t(t, df), np.finfo(float).eps)
    em = resels / g * (ec * g)
    ek = ec[0] * resels[3] / em[3]
    p = 1.0 if not k else np.exp(-(special.gamma(2.5) / ek) ** (2 / 3) * k ** (2 / 3))
    return float(stats.poisson.sf(c - 1, (em.sum() + np.finfo(float).eps) * p))


def voxel_threshold(alpha, df, resels, n_voxels):
    """spm_uc: the lower of the random field and the Bonferroni threshold."""
    low, high = 2.0, 100.0
    for _ in range(100):
        mid = (low + high) / 2
        low, high = (mid, high) if p_rf(1, 0, mid, df, resels) > alpha else (low, mid)
    return min(high, stats.t.isf(alpha / n_voxels, df))


def resel_counts(mask, fwhm_vox):
    """spm_resels_vol."""
    m = mask.astype(int)
    x, y, z = m[:-1] * m[1:], m[:, :-1] * m[:, 1:], m[:, :, :-1] * m[:, :, 1:]
    xy, xz, yz = x[:, :-1] * x[:, 1:], x[:, :, :-1] * x[:, :, 1:], y[:, :, :-1] * y[:, :, 1:]
    xyz = xy[:, :, :-1] * xy[:, :, 1:]
    p, ex, ey, ez, fxy, fxz, fyz, c = [int(a.sum()) for a in (m, x, y, z, xy, xz, yz, xyz)]
    r = 1 / np.asarray(fwhm_vox)
    return np.array([p - (ex + ey + ez) + (fyz + fxz + fxy) - c,
                     (ex - fxy - fxz + c) * r[0] + (ey - fxy - fyz + c) * r[1] + (ez - fxz - fyz + c) * r[2],
                     (fxy - c) * r[0] * r[1] + (fxz - c) * r[0] * r[2] + (fyz - c) * r[1] * r[2],
                     c * r[0] * r[1] * r[2]], float)


def smoothness(residual, mask, df):
    """spm_est_smoothness: FWHM in voxels from the standardised residuals (scans x voxels in mask)."""
    index = np.full(mask.shape, -1)
    index[mask] = np.arange(mask.sum())
    nb = []
    for axis in range(3):
        shifted = np.full(mask.shape, -1)
        s, d = [slice(None)] * 3, [slice(None)] * 3
        s[axis], d[axis] = slice(1, None), slice(None, -1)
        shifted[tuple(d)] = index[tuple(s)]
        nb.append(shifted[mask])
    ok = (nb[0] >= 0) & (nb[1] >= 0) & (nb[2] >= 0)
    r = residual / np.sqrt((residual ** 2).sum(0) / df)
    d = [r[:, n[ok]] - r[:, ok] for n in nb]
    l = np.array([[(a * b).sum(0) for b in d] for a in d]) / df
    det = np.linalg.det(np.moveaxis(l, 2, 0))
    img = np.sqrt(np.maximum(det, 0) / (4 * np.log(2)) ** 3).mean()
    xyz = np.sqrt(np.stack([l[i, i] for i in range(3)]) / (4 * np.log(2))).mean(1)
    return 1 / (img ** (1 / 3) * xyz / np.prod(xyz) ** (1 / 3))


NEIGHBOURS = ndimage.generate_binary_structure(3, 2)      # 18 neighbours, as spm_clusters


def group_test(y, x, contrast, mask, groups=None):
    """A second-level t-test. y: participants x voxels of `mask`. With `groups`, the two groups
    have their own variances, estimated by ReML over the voxels where the effects of interest pass
    F at p < 0.001 (all voxels when fewer than 10 do), and the model is whitened by them, as SPM8's
    two-sample test with unequal variance. Returns the T map and what the inference needs."""
    n_active, ratio = None, 1.0
    if groups is not None:
        interest = np.stack([groups == g for g in np.unique(groups)], 1).astype(float)
        rest = x - interest @ np.linalg.lstsq(interest, x, rcond=None)[0]
        f, df1, df2, rss = f_statistic(y, x, rest if np.abs(rest).max() > 1e-8 else np.zeros((len(y), 1)))
        active = f > stats.f.isf(0.001, df1, df2)
        n_active = int(active.sum())
        use = active if n_active >= 10 else np.ones(len(active), bool)
        ya = y[:, use] / np.sqrt(rss[use] / df2)
        v, h = reml(ya @ ya.T / use.sum(), x, [np.diag((groups == g).astype(float)) for g in np.unique(groups)], int(use.sum()))
        w = whitener(v)
        y, x, ratio = w @ y, w @ x, float(h[1] / h[0])
    pinv = np.linalg.pinv(x)
    beta = pinv @ y
    residual = y - x @ beta
    df = len(y) - np.linalg.matrix_rank(x)
    variance = (residual ** 2).sum(0) / df
    t = (contrast @ beta) / np.sqrt(variance * (contrast @ pinv @ pinv.T @ contrast))
    width = smoothness(residual, mask, df)
    return {"t": t, "mask": mask, "df": df, "fwhm": width, "resels": resel_counts(mask, width),
            "n": len(y), "n_active": n_active, "variance_ratio": ratio}


def clusters(result, threshold, affine, sign=1, n_peaks=3, distance=8.0):
    """Clusters above `threshold` with their size, cluster-level FWE p, and up to three local
    maxima at least 8 mm apart (spm_list's defaults)."""
    volume = np.full(result["mask"].shape, -np.inf)
    volume[result["mask"]] = sign * result["t"]
    labels, n = ndimage.label(volume > threshold, NEIGHBOURS)
    if n == 0:
        return []
    maxima = (volume == ndimage.maximum_filter(volume, footprint=NEIGHBOURS, mode="constant", cval=-np.inf)) & (labels > 0)
    out = []
    boxes = ndimage.find_objects(labels)
    for i in range(1, n + 1):
        box = boxes[i - 1]
        corner = np.array([s.start for s in box])
        vox = np.argwhere(labels[box] == i) + corner
        size = len(vox)
        peaks = np.argwhere(maxima[box] & (labels[box] == i)) + corner
        peaks = peaks[np.argsort(-volume[tuple(peaks.T)], kind="stable")]
        kept = []
        for p in peaks:
            mm = affine[:3, :3] @ p + affine[:3, 3]
            if all(np.linalg.norm(mm - q["mm"]) > distance for q in kept):
                kept.append({"mm": mm, "t": float(volume[tuple(p)])})
            if len(kept) == n_peaks:
                break
        p = p_rf(1, size / np.prod(result["fwhm"]), threshold, result["df"], result["resels"])
        out.append({"size": size, "p": p, "peaks": kept, "mm": (affine[:3, :3] @ vox.T).T + affine[:3, 3]})
    return sorted(out, key=lambda c: -c["size"])
