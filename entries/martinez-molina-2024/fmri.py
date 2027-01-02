"""fMRI analysis of the MSIT runs, after the FSL analysis the paper describes (Methods, Functional MRI data; Reporting
Summary; the claims file's FMRI entry). FSL is not a Python package and cannot be held in the locked environment, so its
steps are written here or taken from ANTs:

- motion correction: rigid, least squares, to the middle volume (as MCFLIRT); cubic resampling once;
- outlier volumes: the default of fsl_motion_outliers (F5), RMS difference to the reference volume above the 75th
  percentile + 1.5 times the interquartile range, one nuisance column each;
- smoothing 5 mm FWHM and high-pass 100 s by FSL's Gaussian-weighted running line (F1, the defaults of FEAT);
- first level: conflict, non-conflict and expectancy, convolved with FEAT's default gamma function (mean lag 6 s, SD 3 s)
  or the double-gamma function (F3), six motion parameters, AR(1) prewhitening with a smoothed coefficient map (FILM
  uses a tapered autocorrelation; standard substitute);
- registration to the 2 mm ICBM152 template: the participants' T1 images cannot be read from the snapshot, so the mean
  EPI is registered to the template directly (ANTs affine and SyN, mutual information) where the paper uses FNIRT;
- second level: FLAME1's model (between-participant variance added to each participant's own variance), the between
  variance by restricted maximum likelihood, t with N - 1 degrees of freedom turned into z;
- clusters at z > 3.1, 26 neighbours, p by Gaussian random field theory from the smoothness of the residuals.
"""
import gzip
import os

import numpy as np
from numba import njit
from scipy import ndimage, special, stats

import data

os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")
TR_PAPER = 2.39


def bold(sub, kind="bold"):
    import nibabel as nib
    f = f"{sub}/func/{sub}_task-msit_bold.nii.gz"
    raw = gzip.decompress(data.read_range(f, 0, data.files()[f]["size"], threads=4))
    im = nib.Nifti1Image.from_bytes(raw)
    return np.asarray(im.dataobj, dtype=np.float32), im.affine, float(im.header.get_zooms()[3])


@njit(nogil=True)
def _trilin(v, P, out):
    nx, ny, nz = v.shape
    for i in range(P.shape[1]):
        x, y, z = P[0, i], P[1, i], P[2, i]
        x = min(max(x, 0.0), nx - 1.001)
        y = min(max(y, 0.0), ny - 1.001)
        z = min(max(z, 0.0), nz - 1.001)
        a, b, c = int(x), int(y), int(z)
        x -= a
        y -= b
        z -= c
        out[i] = ((v[a, b, c] * (1 - x) + v[a + 1, b, c] * x) * (1 - y) + (v[a, b + 1, c] * (1 - x) + v[a + 1, b + 1, c] * x) * y) * (1 - z) \
            + ((v[a, b, c + 1] * (1 - x) + v[a + 1, b, c + 1] * x) * (1 - y) + (v[a, b + 1, c + 1] * (1 - x) + v[a + 1, b + 1, c + 1] * x) * y) * z


def rigid(p):
    """4 x 4 rigid matrix from three rotations (rad) and three translations (mm)."""
    cx, sx, cy, sy, cz, sz = np.cos(p[0]), np.sin(p[0]), np.cos(p[1]), np.sin(p[1]), np.cos(p[2]), np.sin(p[2])
    R = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    M = np.eye(4)
    M[:3, :3], M[:3, 3] = R, p[3:]
    return M


def motion_correct(Y, zooms):
    """Aligned series, the six parameters per volume, RMS difference to the reference after alignment, and a mask."""
    T = Y.shape[3]
    ref = ndimage.gaussian_filter(Y[..., T // 2], 1.0)
    mask = ndimage.binary_erosion(ref > 0.25 * np.percentile(ref, 98), iterations=1)
    I = np.array(np.nonzero(mask))[:, ::2].astype(float)
    c = np.array(Y.shape[:3])[:, None] / 2
    z = np.asarray(zooms)[:, None]
    X = (I - c) * z
    gr = np.array([g[mask][::2] for g in np.gradient(ref)]) / z
    J = np.stack([gr[2] * X[1] - gr[1] * X[2], gr[0] * X[2] - gr[2] * X[0], gr[1] * X[0] - gr[0] * X[1], *gr, ref[mask][::2]], 1)
    pinv = np.linalg.pinv(J)
    r0, buf = ref[mask][::2].astype(float), np.empty(I.shape[1])
    P, out, p = np.zeros((T, 6)), np.empty_like(Y), np.zeros(6)
    rms = np.zeros(T)
    for t in list(range(T // 2, T)) + list(range(T // 2 - 1, -1, -1)):
        if t == T // 2 - 1:
            p = P[T // 2].copy()
        v = ndimage.gaussian_filter(Y[..., t], 1.0)
        M = rigid(p)
        for _ in range(12):
            _trilin(v, (M[:3, :3] @ X + M[:3, 3:]) / z + c, buf)
            d = pinv @ (r0 - buf)
            M = M @ rigid(d[:6])
            if np.abs(d[3:6]).max() < 0.002 and np.abs(d[:3]).max() < 3e-5:
                break
        R = M[:3, :3]
        p = np.array([np.arctan2(-R[1, 2], R[2, 2]), np.arcsin(np.clip(R[0, 2], -1, 1)), np.arctan2(-R[0, 1], R[0, 0]), *M[:3, 3]])
        P[t] = p
        D = np.diag(1 / z[:, 0]) @ R @ np.diag(z[:, 0])
        out[..., t] = ndimage.affine_transform(Y[..., t], D, offset=M[:3, 3] / z[:, 0] + c[:, 0] - D @ c[:, 0], order=3, mode="nearest")
    rv = out[..., T // 2][mask]
    for t in range(T):
        rms[t] = np.sqrt(np.mean((out[..., t][mask] - rv) ** 2)) / rv.mean()
    return out, P, rms


def highpass(T, tr, cutoff):
    """Matrix of FSL's high-pass: subtract a Gaussian-weighted running straight-line fit, SD cutoff / 2."""
    t = np.arange(T, dtype=float)
    W = np.exp(-0.5 * ((t[:, None] - t[None]) * tr / (cutoff / 2)) ** 2)
    d = t[None] - t[:, None]
    s0, s1, s2 = W.sum(1, keepdims=True), (W * d).sum(1, keepdims=True), (W * d * d).sum(1, keepdims=True)
    return np.eye(T) - W * (s2 - s1 * d) / (s0 * s2 - s1 ** 2)


def hrf(kind, dt):
    t = np.arange(0, 32, dt)
    g = lambda m, s: stats.gamma.pdf(t, (m / s) ** 2, scale=s * s / m)
    h = g(6, 3) if kind == "gamma" else g(6, 2.449) - g(16, 4) / 6
    return h / h.sum()


def regressors(onsets, amps, dur, T, tr, kind, dt=0.05):
    """Convolved regressors (T, k), one per column of `amps`, sampled at the middle of each volume."""
    n = int(round((T * tr + 40) / dt))
    X = np.zeros((n, amps.shape[1]))
    for o, a in zip(onsets, amps):
        i = int(round(o / dt))
        j = max(i + 1, int(round((o + dur) / dt)))
        if 0 <= i < n:
            X[i:min(j, n)] += a * (1 if dur > 0 else 1 / dt)
    h = hrf(kind, dt)
    X = np.stack([np.convolve(x, h)[:n] for x in X.T], 1)
    return X[np.round((np.arange(T) + 0.5) * tr / dt).astype(int)]


def glm(Y, X, C, smooth_rho=None):
    """AR(1) prewhitened least squares. Y (T, V), X (T, k), contrasts C (c, k): copes and variances (c, V)."""
    T = len(Y)
    q = np.linalg.pinv(X)
    R = Y - X @ (q @ Y)
    rho = (R[1:] * R[:-1]).sum(0) / np.maximum((R * R).sum(0), 1e-20)
    rho = rho + 1 / T * np.linalg.matrix_rank(X) / 2            # small correction of the bias from fitted columns
    if smooth_rho is not None:
        rho = smooth_rho(rho)
    b = np.clip(np.round(rho / 0.03), -10, 30).astype(int)
    cope, var = np.empty((len(C), Y.shape[1])), np.empty((len(C), Y.shape[1]))
    for k in np.unique(b):
        r, s = k * 0.03, b == k
        w = lambda A: np.r_[A[:1] * np.sqrt(1 - r * r), A[1:] - r * A[:-1]]
        Xw, Yw = w(X), w(Y[:, s])
        iv = np.linalg.pinv(Xw.T @ Xw)
        B = iv @ (Xw.T @ Yw)
        s2 = ((Yw - Xw @ B) ** 2).sum(0) / (T - np.linalg.matrix_rank(Xw))
        cope[:, s] = C @ B
        var[:, s] = np.einsum("ij,jk,ik->i", C, iv, C)[:, None] * s2
    return cope, var


def template():
    from nilearn.datasets import load_mni152_template
    return load_mni152_template(resolution=2)          # ICBM152 2009, 2 mm, brain only, held in the nilearn package


def to_template(mean, mask, affine):
    """Registration of the mean EPI to the template; returns a function that carries maps over, and the warped mean."""
    import ants

    def im(a, aff):                                    # ANTs counts mm towards left and posterior, NIfTI right and anterior
        L = np.diag([-1., -1, 1]) @ aff[:3]
        sp = np.sqrt((L[:, :3] ** 2).sum(0))
        return ants.from_numpy(np.asarray(a, np.float32), origin=L[:, 3].tolist(), spacing=sp.tolist(), direction=L[:, :3] / sp)
    tm = template()
    fixed = im(tm.get_fdata(), tm.affine)
    m = im(mean, affine)
    mk = im(mask.astype(np.float32), affine)
    mov = ants.n4_bias_field_correction(m, mask=mk, shrink_factor=2) * mk
    aff = ants.registration(fixed, mov, "Affine", aff_metric="mattes", random_seed=1)
    reg = ants.registration(fixed, mov, "SyNOnly", initial_transform=aff["fwdtransforms"][0], syn_metric="mattes",
                            reg_iterations=(40, 20, 8), random_seed=1)

    def carry(a, interp="linear"):
        return ants.apply_transforms(fixed, im(a, affine), reg["fwdtransforms"], interpolator=interp).numpy()
    return carry, carry(mov.numpy())


VARIANTS = {"main": {}, "F1b no smoothing": dict(fwhm=0), "F2b impulse": dict(dur=0), "F3b double gamma": dict(kind="double"),
            "F4b group alpha": dict(q="q_group")}


def first_level(job):
    """All first-level variants of one participant. job: sub, trials (onset, conflict, q columns), shift of the onsets.
    Returns copes and variances in the template for (conflict - non-conflict, expectancy), and quality measures."""
    sub, tr_tab, shift, variants = job
    Y, affine, tr = bold(sub)
    zoom = np.sqrt((affine[:3, :3] ** 2).sum(0))
    T = Y.shape[3]
    Y, P, rms = motion_correct(Y, zoom)
    mean = Y.mean(3)
    from nilearn.masking import compute_epi_mask
    import nibabel as nib
    mask = compute_epi_mask(nib.Nifti1Image(mean, affine), opening=2).get_fdata() > 0
    q1, q3 = np.percentile(rms, [25, 75])
    out_v = np.flatnonzero(rms > q3 + 1.5 * (q3 - q1))
    conf = np.zeros((T, len(out_v)))
    conf[out_v, np.arange(len(out_v))] = 1
    carry, warped = to_template(mean, mask, affine)
    H = highpass(T, tr, 100.0)
    w = ndimage.gaussian_filter
    res, maps = {}, {}
    on = tr_tab["onset"].to_numpy() + shift
    cn = tr_tab["conflict"].to_numpy()
    C = np.array([[1., -1, 0], [0, 0, 1]])
    for name, v in variants.items():
        sg = v.get("fwhm", 5) / 2.3548 / zoom
        if sg.any():
            mm = w(mask.astype(np.float32), sg) + 1e-6
            Z = np.stack([(w(Y[..., t] * mask, sg) / mm)[mask] for t in range(T)])
        else:
            Z = Y[mask].T.astype(float)
        Z = Z * (10000 / np.median(Z))                            # grand-mean scaling, as FEAT
        Z = H @ (Z - Z.mean(0))
        R = regressors(on, np.stack([cn, 1 - cn, tr_tab[v.get("q", "q")].to_numpy()], 1), v.get("dur", 1.0), T, tr, v.get("kind", "gamma"))
        X = H @ np.c_[R - R.mean(0), P - P.mean(0), conf - conf.mean(0) if conf.size else conf]

        def sm(r):
            g = np.zeros(mask.shape)
            g[mask] = r
            return (w(g, 2 / zoom * 2) / (w(mask.astype(float), 2 / zoom * 2) + 1e-6))[mask]
        cp, va = glm(Z, X, np.c_[C, np.zeros((2, X.shape[1] - 3))], sm)
        o = []
        for a in (*cp, *va):
            g = np.zeros(mask.shape)
            g[mask] = a
            o.append(carry(g).astype(np.float32))
        maps[name] = np.array(o).reshape(2, 2, *o[0].shape).swapaxes(0, 1)    # contrast, (cope, var)
    m = carry(mask.astype(np.float32)) > 0.9
    return dict(sub=sub, maps=maps, mask=m, warped=warped.astype(np.float32), motion=P, outliers=len(out_v), T=T, tr=tr, n_mask=int(mask.sum()))


def clock(job):
    """Fit of the conflict regressor (+1 conflict, -1 non-conflict stimuli, runs of 3 to 8 trials) to the BOLD signal
    against a shift of the onsets: the 99th percentile over voxels of the variance explained."""
    sub, tr_tab, shifts = job
    Y, affine, tr = bold(sub)
    T = Y.shape[3]
    m = Y.mean(3)
    mask = m > 0.4 * np.percentile(m, 98)
    sg = 5 / 2.3548 / np.sqrt((affine[:3, :3] ** 2).sum(0))
    Z = np.stack([ndimage.gaussian_filter(Y[..., t], sg)[mask] for t in range(T)])
    H = highpass(T, tr, 100.0)
    Z = H @ (Z - Z.mean(0))
    Z /= np.sqrt((Z * Z).sum(0)) + 1e-9
    o = []
    for s in shifts:
        R = regressors(tr_tab.onset.to_numpy() + s, 2 * tr_tab[["conflict"]].to_numpy() - 1, 1.0, T, tr, "gamma")
        d = np.gradient(R[:, 0])
        X, _ = np.linalg.qr(H @ np.c_[R[:, 0] - R[:, 0].mean(), d - d.mean()])
        r2 = ((X.T @ Z) ** 2).sum(0)
        o.append(float(np.percentile(r2, 99)))
    return sub, np.array(o), T * tr


def flame1(Y, S):
    """Group mean under y_i ~ N(mu, s_i^2 + b). Y, S (n, V). Returns z, residual matrix standardised per voxel."""
    n, V = Y.shape
    lv = np.log(np.maximum(Y.var(0, ddof=1), 1e-12))
    best, b = np.full(V, -np.inf), np.zeros(V)

    def rl(bb):
        w = 1 / (S + bb)
        sw = w.sum(0)
        mu = (w * Y).sum(0) / sw
        return 0.5 * (np.log(w).sum(0) - np.log(sw) - (w * (Y - mu) ** 2).sum(0))
    for g in np.r_[-np.inf, np.linspace(-8, 1.5, 60)]:
        bb = np.exp(lv + g) if np.isfinite(g) else np.zeros(V)
        l = rl(bb)
        u = l > best
        best[u], b[u] = l[u], bb[u]
    w = 1 / (S + b)
    sw = w.sum(0)
    mu = (w * Y).sum(0) / sw
    t = mu * np.sqrt(sw)
    z = np.where(t > 0, -stats.norm.ppf(np.maximum(stats.t.sf(np.abs(t), n - 1), 1e-300)), stats.norm.ppf(np.maximum(stats.t.sf(np.abs(t), n - 1), 1e-300)))
    return z, (Y - mu) * np.sqrt(w)


def smoothness(R, mask):
    """DLH (roughness determinant) of residuals R (n, V) in mask, per voxel, as FSL's smoothest."""
    n = len(R)
    R = R / np.sqrt((R ** 2).sum(0) / (n - 1))
    vol = np.zeros((n, *mask.shape), np.float32)
    vol[:, mask] = R
    s = []
    for ax in range(3):
        a = np.take(vol, range(1, mask.shape[ax]), ax + 1)
        b = np.take(vol, range(mask.shape[ax] - 1), ax + 1)
        ok = np.take(mask, range(1, mask.shape[ax]), ax) & np.take(mask, range(mask.shape[ax] - 1), ax)
        r = (a * b)[:, ok].sum() / (0.5 * ((a * a) + (b * b))[:, ok].sum())
        s.append(np.sqrt(-1 / (4 * np.log(r))))
    s = np.array(s)
    return float((4 * np.log(2)) ** 1.5 / np.prod(s * np.sqrt(8 * np.log(2)))), s * 2.3548


def clusters(z, mask, dlh, affine, thr=3.1):
    """Suprathreshold clusters of z (positive), each with size, GRF-corrected p, and its peak in mm."""
    V = mask.sum()
    lab, n = ndimage.label((z > thr) & mask, np.ones((3, 3, 3)))
    Em = V * dlh * (2 * np.pi) ** -2 * (thr ** 2 - 1) * np.exp(-thr ** 2 / 2)
    beta = (special.gamma(2.5) * Em / (V * stats.norm.sf(thr))) ** (2 / 3)
    out = []
    for i in range(1, n + 1):
        idx = np.array(np.nonzero(lab == i))
        k = idx.shape[1]
        pk = idx[:, np.argmax(z[tuple(idx)])]
        out.append(dict(label=i, voxels=k, p=float(1 - np.exp(-Em * np.exp(-beta * k ** (2 / 3)))), z=float(z[tuple(pk)]),
                        peak=tuple((affine @ np.r_[pk, 1])[:3].round().astype(int).tolist())))
    return sorted(out, key=lambda c: -c["voxels"]), lab


def group(results, name, contrast, affine):
    """Second level for one variant and contrast: z map, clusters with p < 0.05, all clusters, mask and labels."""
    mask = np.all([r["mask"] for r in results], 0)
    Y = np.array([r["maps"][name][contrast, 0][mask] for r in results], float)
    S = np.array([r["maps"][name][contrast, 1][mask] for r in results], float)
    ok = (S > 0).all(0)
    mask[mask] = ok
    z0, R = flame1(Y[:, ok], S[:, ok])
    z = np.zeros(mask.shape)
    z[mask] = z0
    dlh, fwhm = smoothness(R, mask)
    cl, lab = clusters(z, mask, dlh, affine)
    return dict(z=z, mask=mask, clusters=cl, labels=lab, sig=[c for c in cl if c["p"] < .05], fwhm=fwhm * 2, dlh=dlh)


def near(res, xyz, affine, radius=8.0):
    """Location rule of the claims file: a significant voxel within 8 mm of xyz. Distance of the nearest one, its cluster,
    and the highest z within the radius, significant or not."""
    I = np.array(np.nonzero(res["mask"]))
    d = np.linalg.norm(affine[:3, :3] @ I + affine[:3, 3:] - np.array(xyz)[:, None], axis=0)
    lab = res["labels"][tuple(I)]
    sg = np.isin(lab, [c["label"] for c in res["sig"]]) & (lab > 0)
    zz = res["z"][tuple(I)]
    near_d = float(d[sg].min()) if sg.any() else np.inf
    return dict(found=near_d <= radius, distance=near_d, label=int(lab[sg][d[sg].argmin()]) if sg.any() else 0,
                zmax=float(zz[d <= radius].max()) if (d <= radius).any() else np.nan)


def run(job, jobs, workers=4):
    """Runs first_level or clock over participants, one process each at a time (about 2 GB per process)."""
    from multiprocessing import get_context
    with get_context("fork").Pool(workers) as p:
        return p.map(job, jobs, chunksize=1)
