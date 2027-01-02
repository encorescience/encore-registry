"""fMRI of OPENNEURO:ds004917: preprocessing, first-level and group models, cluster inference.

Valdebenito-Oyarzo et al. (2024), PLOS Biology, doi:10.1371/journal.pbio.3002452. The paper used FSL
(Methods, Functional MRI data), which cannot be installed from a Python lock file. This module follows
the steps of FSL's FEAT with its defaults, as the claims file assumes: rigid motion correction to the
middle volume, 5 mm smoothing, 100 s high-pass filter, double gamma response, prewhitened first
level, FLAME 1 at the group level, and clusters at Z > 3.1 with Gaussian random field p-values.

Departures from FEAT, all stated in the attempt record:

- Registration. Every T1w and T2w image of the snapshot is unreadable, so the mean EPI is registered
  straight to an EPI template (fMRIPrep's boldref in MNI152NLin2009cAsym, TemplateFlow) with ANTs SyN,
  and on to FSL's MNI152 2 mm brain with one template-to-template SyN. The paper registered to the
  2 mm standard with FSL's nonlinear algorithm.
- Prewhitening is AR(1) per voxel (coefficients in steps of 0.05), not FILM's Tukey taper.
- Smoothing is a Gaussian within the brain mask, not SUSAN. Motion correction is a least-squares
  rigid alignment written here, not MCFLIRT.
- The brain mask is a threshold (Otsu) with morphology, not BET.

Model structure. Eqs 20 and 21 list every regressor of the decision models. "literal" enters exactly
those, with raw values, and orthogonalizes convolved regressors by projection. "modulated" is the
common parametric design: it adds a constant regressor for the decisions and one for the feedback of
all trials and centres each modulator over the trials it applies to. "joint" enters the raw decision
regressors of Eq 20 (or 21) and the raw feedback regressors in one fit, so that each phase is estimated
with the other accounted for. The paper does not say which. Adopted: "literal" for the decision models,
whose equations are printed in full, and "joint" for the feedback model, of which the Methods list only
"regressors of interest" and whose events follow the decisions by a few seconds.
"""

from __future__ import annotations

import gzip
import io
import os
import tempfile
from concurrent.futures import ProcessPoolExecutor

import nibabel as nib
import numpy as np
import requests
from scipy import ndimage as ndi
from scipy import special, stats

TR = 2.21
T_FLOW = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_desc-"
STD = {  # templates and atlases, at fixed versions
    "boldref": T_FLOW + "fMRIPrep_boldref.nii.gz?versionId=0orJ9YHWLoY_yShoiJpqabAK0J9YMfNn",
    "brain_c": T_FLOW + "brain_T1w.nii.gz?versionId=uE91Qb9mXdCS_gNsrX6MM_GK9BaTmagP",
    "mask_c": T_FLOW + "brain_mask.nii.gz?versionId=BwC.I2PVm_9ELJ1ZwIJJhJjHRZ5VhX6A",
    "brain": "https://git.fmrib.ox.ac.uk/fsl/data_standard/-/raw/2208.0/MNI152_T1_2mm_brain.nii.gz",
    "mask": "https://git.fmrib.ox.ac.uk/fsl/data_standard/-/raw/2208.0/MNI152_T1_2mm_brain_mask.nii.gz",
    "cort": "https://git.fmrib.ox.ac.uk/fsl/data_atlases/-/raw/2103.0/HarvardOxford/HarvardOxford-cort-maxprob-thr25-2mm.nii.gz",
    "sub": "https://git.fmrib.ox.ac.uk/fsl/data_atlases/-/raw/2103.0/HarvardOxford/HarvardOxford-sub-maxprob-thr25-2mm.nii.gz",
    "juelich": "https://git.fmrib.ox.ac.uk/fsl/data_atlases/-/raw/2103.0/Juelich/Juelich-maxprob-thr25-2mm.nii.gz",
}


def nifti(content: bytes):
    return nib.Nifti1Image.from_bytes(gzip.decompress(content))


def load_standard() -> dict:
    out = {}
    for k, u in STD.items():
        for attempt in range(4):
            r = requests.get(u, timeout=120)
            if r.ok and r.content[:2] == b"\x1f\x8b":
                break
        out[k] = nifti(r.content)
    return out


# ---------------------------------------------------------------- preprocessing of one participant

def rigid_align(d, affine, ref):
    """Rigid motion correction by inverse compositional least squares on brain voxels; cubic resampling.
    Returns the corrected series and six parameters per volume (mm and radians)."""
    sm = lambda v: ndi.gaussian_filter(v, [1.2, 1.2, .9])
    R = sm(ref)
    th = R.max() * .15
    pts = np.argwhere(R > th)[::3]
    vox = pts.T.astype(float)
    grad = np.stack([ndi.map_coordinates(g, vox, order=1) for g in np.gradient(R)], 1)
    Ai = np.linalg.inv(affine)
    gw = grad @ Ai[:3, :3]                                  # gradient per mm in world axes
    c = nib.affines.apply_affine(affine, pts).mean(0)
    w = nib.affines.apply_affine(affine, pts) - c
    J = np.c_[gw, np.cross(w, gw)]                          # translations, then rotations about the centre
    r0 = R[tuple(pts.T)]
    J1 = np.c_[J, r0]                                       # the last column lets the intensity scale vary
    H = np.linalg.inv(J1.T @ J1)
    out, par = np.empty_like(d), np.zeros((d.shape[3], 6))
    grid = np.indices(d.shape[:3]).reshape(3, -1)
    gw_ = affine[:3, :3] @ grid + affine[:3, 3:] - c[:, None]
    M0 = np.eye(4)
    for t in range(d.shape[3]):
        v = sm(d[..., t])
        M = M0.copy()
        for _ in range(12):
            q = Ai[:3, :3] @ (M[:3, :3] @ w.T + M[:3, 3:] + c[:, None]) + Ai[:3, 3:]
            e = ndi.map_coordinates(v, q, order=1, mode="nearest") - r0
            dp = H @ (J1.T @ e)
            a = dp[3:6]
            K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
            U, _, Vt = np.linalg.svd(np.eye(3) + K)
            D = np.eye(4)
            D[:3, :3], D[:3, 3] = U @ Vt, dp[:3]
            M = M @ np.linalg.inv(D)
            if np.abs(dp[:3]).max() < 1e-3 and np.abs(a).max() < 2e-5:
                break
        M0 = M
        q = Ai[:3, :3] @ (M[:3, :3] @ gw_ + M[:3, 3:] + c[:, None]) + Ai[:3, 3:]
        out[..., t] = ndi.map_coordinates(d[..., t], q, order=3, mode="nearest").reshape(d.shape[:3])
        rot = M[:3, :3]
        par[t] = [*M[:3, 3], np.arctan2(rot[2, 1], rot[2, 2]), -np.arcsin(np.clip(rot[2, 0], -1, 1)), np.arctan2(rot[1, 0], rot[0, 0])]
    return out, par


def brain_mask(m):
    s = ndi.gaussian_filter(m, 1)
    h, e = np.histogram(s, 256)
    c = (e[1:] + e[:-1]) / 2
    w, mu = np.cumsum(h), np.cumsum(h * c)
    b = (mu[-1] * w - mu * w[-1]) ** 2 / (w * (w[-1] - w) + 1e-9)
    M = ndi.binary_opening(s > .8 * c[np.argmax(b)], iterations=2)
    lab, n = ndi.label(M)
    M = lab == 1 + np.argmax(ndi.sum(M, lab, range(1, n + 1)))
    return ndi.binary_fill_holes(ndi.binary_closing(np.pad(M, 4), iterations=3)[4:-4, 4:-4, 4:-4])


def _ants(d, a):
    import ants
    z = np.sqrt((a[:3, :3] ** 2).sum(0))
    f = np.diag([-1., -1, 1])
    return ants.from_numpy(np.asarray(d, "f4"), origin=list(f @ a[:3, 3]), spacing=list(z), direction=f @ (a[:3, :3] / z))


def _points(pts_ras, transforms):
    import ants
    import pandas as pd
    p = pd.DataFrame(pts_ras * [-1, -1, 1], columns=["x", "y", "z"])
    q = ants.apply_transforms_to_points(3, p, transforms)
    return q[["x", "y", "z"]].values * [-1, -1, 1]


def standard_to_template(std):
    """Coordinates in MNI152NLin2009cAsym (mm) of every voxel of FSL's 2 mm brain mask."""
    import ants
    fixed = _ants(std["brain"].get_fdata(), std["brain"].affine)
    moving = _ants(std["brain_c"].get_fdata(), std["brain_c"].affine)
    with tempfile.TemporaryDirectory() as tmp:
        r = ants.registration(fixed, moving, "SyN", syn_metric="mattes", reg_iterations=(40, 20, 5), random_seed=1,
                              outprefix=os.path.join(tmp, "t"))
        ijk = np.argwhere(std["mask"].get_fdata() > 0)
        mm = nib.affines.apply_affine(std["mask"].affine, ijk)
        return ijk, _points(mm, r["fwdtransforms"])


def highpass(T, tr=TR, cutoff=100.):
    """FSL's Gaussian-weighted straight-line filter as a matrix: I minus the local linear fit."""
    sig = cutoff / (2 * tr)
    t = np.arange(T)
    S = np.zeros((T, T))
    for i in range(T):
        w = np.exp(-.5 * ((t - i) / sig) ** 2)
        x = t - i
        s0, s1, s2 = w.sum(), (w * x).sum(), (w * x * x).sum()
        S[i] = w * (s2 - s1 * x) / (s0 * s2 - s1 ** 2)
    return np.eye(T) - S


def preprocess(job):
    """One participant: returns brain voxels (float32, time by voxel, grand mean 10,000, smoothed, not yet
    filtered), the mask, motion parameters and, for each voxel of the standard brain, its native position."""
    import ants
    os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"] = "1"
    name, url, std, tmm, iters = job
    for k in range(4):
        r = requests.get(url, timeout=300)
        if r.ok:
            break
    img = nifti(r.content)
    d = np.asarray(img.dataobj).astype("f4")
    d, par = rigid_align(d, img.affine, d[..., d.shape[3] // 2])
    m = d.mean(3)
    M = brain_mask(m)
    tsnr = float(np.median(m[M] / d[M].std(1)))
    a_img = _ants(m * M, img.affine)
    n4 = ants.n4_bias_field_correction(a_img, mask=_ants(M, img.affine), shrink_factor=2)
    fixed = _ants(std["boldref"].get_fdata() * (std["mask_c"].get_fdata() > 0), std["boldref"].affine)
    fixed3 = ants.resample_image(fixed, (3, 3, 3), False, 0)
    with tempfile.TemporaryDirectory() as tmp:
        g = ants.registration(fixed3, n4, "SyN", syn_metric="CC", syn_sampling=2, reg_iterations=iters, random_seed=1,
                              aff_iterations=(500, 250, 100, 0), aff_shrink_factors=(6, 4, 2, 1),
                              aff_smoothing_sigmas=(3, 2, 1, 0), outprefix=os.path.join(tmp, "r"))
        native = _points(tmm, g["fwdtransforms"])
    vox = nib.affines.apply_affine(np.linalg.inv(img.affine), native).astype("f4")
    zoom = np.sqrt((img.affine[:3, :3] ** 2).sum(0))
    s = 5 / 2.3548 / zoom
    Mi = ndi.binary_dilation(M)
    w = ndi.gaussian_filter(Mi.astype("f4"), s)
    Y = np.empty((d.shape[3], int(Mi.sum())), "f4")
    for t in range(d.shape[3]):
        Y[t] = (ndi.gaussian_filter(d[..., t] * Mi, s) / np.maximum(w, 1e-3))[Mi]
    Y *= 10000 / np.median(Y.mean(0)[M[Mi]])
    mean_w = warp(m[Mi], Mi, vox)
    return name, dict(Y=Y, mask=Mi, brain=M, par=par, vox=vox, mean=mean_w, tsnr=tsnr)


def warp(x, mask, vox, order=1):
    """Values at native brain voxels taken to the standard brain's voxels."""
    v = np.zeros(mask.shape, "f4")
    v[mask] = x
    return ndi.map_coordinates(v, vox.T, order=order, cval=0)


# ---------------------------------------------------------------- first level

def hrf(dt):
    """FSL's double gamma: a gamma of lag 6 s and sd 2.449 s minus a sixth of one of lag 16 s and sd 4 s."""
    t = np.arange(0, 32, dt)
    g = lambda m, s: stats.gamma.pdf(t, (m / s) ** 2, scale=s ** 2 / m)
    h = g(6, 2.449) - g(16, 4) / 6
    return h / h.sum()


def convolve(onsets, durations, amps, T, dt=.05):
    """Events of given duration (s) and amplitude, convolved and sampled at the middle of each volume."""
    n = int(np.ceil(T * TR / dt)) + 1
    x = np.zeros(n)
    for o, du, a in zip(onsets, durations, amps):
        i = int(round(o / dt))
        x[i:min(n, i + max(1, int(round(du / dt))))] += a
    c = np.convolve(x, hrf(dt))[:n]
    return c[np.minimum(((np.arange(T) + .5) * TR / dt).astype(int), n - 1)]


def glm(Y, X, K, contrasts, rho_step=.05):
    """AR(1) prewhitened regression. Y time by voxel. Returns {name: (estimate, variance)} per contrast."""
    X, Y = K @ X, K.astype("f4") @ Y
    X = X / np.maximum(np.abs(X).max(0), 1e-12)
    P = np.linalg.pinv(X)
    R = Y - (X @ (P @ Y)).astype("f4")
    rho = (R[1:] * R[:-1]).sum(0) / np.maximum((R ** 2).sum(0), 1e-12)
    b = np.round(np.clip(rho, -.3, .9) / rho_step).astype(int)
    out = {k: (np.zeros(Y.shape[1], "f4"), np.zeros(Y.shape[1], "f4")) for k in contrasts}
    dof = len(Y) - np.linalg.matrix_rank(X)
    for v in np.unique(b):
        i = np.flatnonzero(b == v)
        r = v * rho_step
        wh = lambda A: np.concatenate([A[:1] * np.sqrt(1 - r * r), A[1:] - r * A[:-1]])
        Xw, Yw = wh(X), wh(Y[:, i])
        G = np.linalg.pinv(Xw.T @ Xw, hermitian=True)
        B = G @ (Xw.T @ Yw)
        s2 = ((Yw - Xw @ B) ** 2).sum(0) / dof
        for k, c in contrasts.items():
            out[k][0][i], out[k][1][i] = c @ B, s2 * (c @ G @ c)
    return out


def design(cols: dict, par):
    """Matrix from named regressors plus motion and a constant, with each regressor's peak kept for rescaling."""
    names = list(cols)
    X = np.c_[np.stack([cols[n] for n in names], 1), par - par.mean(0), np.ones(len(par))]
    return names, X


def fit_subject(S, cols, want):
    """Fit one design to one participant and take each contrast to standard space. Contrasts are in units of
    the regressors as given: `glm` scales columns to a peak of 1, and this undoes it."""
    names, X = design(cols, S["par"])
    K = S["K"]
    peak = np.maximum(np.abs(K @ X).max(0), 1e-12)
    cons = {}
    for k, w in want.items():
        c = np.zeros(X.shape[1])
        for n, v in w.items():
            c[names.index(n)] = v / peak[names.index(n)]
        cons[k] = c
    fit = glm(S["Y"], X, K, cons)
    res = {}
    for k, (b, v) in fit.items():
        res[k] = (warp(b, S["mask"], S["vox"]), np.maximum(warp(v, S["mask"], S["vox"]), 1e-12))
    return res


# ---------------------------------------------------------------- group level

def flame1(B, V):
    """Mixed-effects group mean with between-subject variance at its marginal mode, as FLAME 1. B, V: subjects by
    voxel. Returns Z (from t with n - 1 degrees of freedom) and the standardized residuals."""
    n = len(B)
    sc = B.var(0, ddof=1) + 1e-20
    b, v = B / np.sqrt(sc), V / sc

    def nlp(l):
        w = 1 / (v + np.exp(l))
        m = (w * b).sum(0) / w.sum(0)
        return -.5 * np.log(w).sum(0) + .5 * np.log(w.sum(0)) + .5 * (w * (b - m) ** 2).sum(0)
    g = np.linspace(-9, 1.5, 15)
    f = np.stack([nlp(x) for x in g])
    k = np.clip(f.argmin(0), 1, len(g) - 2)
    lo, hi = g[k - 1], g[k + 1]
    for _ in range(18):                                     # golden section, per voxel
        d = .381966 * (hi - lo)
        a, c = lo + d, hi - d
        left = nlp(a) < nlp(c)
        hi, lo = np.where(left, c, hi), np.where(left, lo, a)
    s2 = np.exp((lo + hi) / 2)
    s2[f.argmin(0) == 0] = np.exp(g[0])
    w = 1 / (v + s2)
    m = (w * b).sum(0) / w.sum(0)
    t = m * np.sqrt(w.sum(0))
    z = np.sign(t) * -stats.norm.ppf(np.maximum(stats.t.sf(np.abs(t), n - 1), 1e-300))
    return z, (b - m) * np.sqrt(w)


def smoothness(R, ijk, shape):
    """Roughness |Lambda|^(1/2) of standardized residuals, as FSL's smoothest, and the FWHM in voxels."""
    R = R - R.mean(0)
    R = R / np.maximum(np.sqrt((R ** 2).sum(0)), 1e-12)
    idx = -np.ones(shape, int)
    idx[tuple(ijk.T)] = np.arange(len(ijk))
    s2 = []
    for ax in range(3):
        nb = ijk.copy()
        nb[:, ax] += 1
        ok = nb[:, ax] < shape[ax]
        j = np.where(ok, idx[tuple(np.minimum(nb, np.array(shape) - 1).T)], -1)
        i = np.flatnonzero(j >= 0)
        r = (R[:, i] * R[:, j[i]]).sum() / (.5 * (R[:, i] ** 2 + R[:, j[i]] ** 2).sum())
        s2.append(-1 / (4 * np.log(r)))
    s2 = np.array(s2)
    return np.prod(s2) ** -.5 / np.sqrt(8), np.sqrt(8 * np.log(2) * s2)


def cluster_p(k, z, V, dlh):
    """Gaussian random field p-value of a cluster of k voxels at threshold z (FSL's cluster, Friston et al. 1994)."""
    Em = V * dlh * (2 * np.pi) ** -2 * (z * z - 1) * np.exp(-z * z / 2)
    beta = (special.gamma(2.5) * Em / (V * stats.norm.sf(z))) ** (2 / 3)
    return -np.expm1(-Em * np.exp(-beta * np.asarray(k, float) ** (2 / 3)))


def group(B, V, ijk, shape, affine, z0=3.1, alpha=.05):
    """FLAME 1 then clusters of both signs. Returns the Z values and a list of significant clusters."""
    z, R = flame1(B, V)
    dlh, fwhm = smoothness(R, ijk, shape)
    out = dict(z=z, fwhm=fwhm, dlh=dlh, clusters=[])
    vol = np.zeros(shape, "f4")
    vol[tuple(ijk.T)] = z
    idx = -np.ones(shape, int)
    idx[tuple(ijk.T)] = np.arange(len(ijk))
    for sign in (1, -1):
        lab, n = ndi.label(sign * vol > z0, structure=np.ones((3, 3, 3)))
        sizes = np.bincount(lab.ravel())[1:]
        for c in range(n):
            p = float(cluster_p(sizes[c], z0, len(ijk), dlh))
            if p < alpha:
                w = np.argwhere(lab == c + 1)
                pk = w[np.argmax(sign * vol[tuple(w.T)])]
                out["clusters"].append(dict(sign=sign, voxels=int(sizes[c]), p=p, zmax=float(sign * vol[tuple(pk)]),
                                            peak=tuple(int(x) for x in nib.affines.apply_affine(affine, pk)),
                                            index=idx[tuple(w.T)]))
    out["clusters"].sort(key=lambda c: -c["voxels"])
    ks = np.arange(1, 3000)
    out["k_min"] = int(ks[cluster_p(ks, z0, len(ijk), dlh) < alpha][0])
    return out


# ---------------------------------------------------------------- the paper's designs

DURATIONS, STRUCTURES = ("long", "brief"), ("literal", "modulated", "joint")


def trial_values(t, tau):
    """Per trial, what the models use. P_all of the chosen option by Eqs 1 to 3 with tau_b = 0.5, for the
    participant's tau_i, for 0 and for 1; the chosen reward; the prediction errors at feedback."""
    a, pv = t.a.values, t.pv.values * (1 - t.a.values)
    left = t.y.values == 1

    def pall(tt):
        q = (pv + a * .5 * tt) / (1 - a + tt * a)
        return np.where(left, q, 1 - q)
    r = np.where(left, t.o.values, 1 - t.o.values)
    w = t.win.values
    P = pall(tau)
    return dict(on=t.onset.values, rt=t.rt.values, fb=t.fb_onset.values, a=a, amb=(a > 0).astype(float), P=P,
                P0=pall(0.), P1=pall(1.), r=r, win=w, got=w * r, u=np.abs(w - P), ur_c=np.abs(w * r - P * r), ur_d=np.abs(w * r - r))


def _proj(x, z):
    """x with its projection on z removed, both centred in time, as FEAT orthogonalizes."""
    zc = z - z.mean()
    return x - zc * ((x - x.mean()) @ zc) / (zc @ zc)


def _center(x, on):
    return np.where(on > 0, x - x[on > 0].mean(), 0.)


def _resid(x, z, on):
    i = on > 0
    A = np.c_[np.ones(i.sum()), z[i]]
    out = np.zeros(len(x))
    out[i] = x[i] - A @ np.linalg.lstsq(A, x[i], rcond=None)[0]
    return out


def designs(v, T):
    """{(model, duration, structure): (regressors, contrasts)} for one participant."""
    out = {}
    n, one = len(v["on"]), np.ones(len(v["on"]))
    A, N = v["amb"], 1 - v["amb"]
    for dur in DURATIONS:
        d_dec = v["rt"] if dur == "long" else np.full(n, .05)
        d_fb = np.full(n, 3. if dur == "long" else .05)
        D = lambda amp: convolve(v["on"], d_dec, amp, T)
        F = lambda amp: convolve(v["fb"], d_fb, amp, T)
        for st in STRUCTURES:
            lit = st != "modulated"
            if lit:
                base = {"Pa": D(v["a"]), "Rw": D(v["r"]), "RT": D(v["rt"]), "Am": D(A)}
                m1 = {"PA": _proj(D(v["P"] * A), base["Pa"]), "PN": _proj(D(v["P"] * N), base["Pa"])}
                p0, p1 = D(v["P0"]), D(v["P1"])
                p0o, p1o = _proj(p0, p1), _proj(p1, p0)
                fx = {}
            else:
                base = {"Pa": D(_center(v["a"], A)), "Rw": D(_center(v["r"], one)), "RT": D(_center(v["rt"], one)),
                        "Am": D(A), "dec": D(one), "fb": F(one)}
                m1 = {"PA": D(_resid(v["P"], v["a"], A)), "PN": D(_center(v["P"], N))}
                nA = _center(v["P0"], N)
                p0, p1 = D(_center(v["P0"], A) + nA), D(_center(v["P1"], A) + nA)
                p0o, p1o = D(_resid(v["P0"], v["P1"], A) + nA), D(_resid(v["P1"], v["P0"], A) + nA)
                fx = {"dec": D(one), "fb": F(one)}
            fb = {}
            for q in ("c", "d"):
                ur = v["ur_" + q]
                if lit:
                    fb[q] = {"win": F(v["win"]), "got": F(v["got"]), "uA": F(v["u"] * A), "uN": F(v["u"] * N), "uR": F(ur)}
                else:
                    fb[q] = {"win": F(_center(v["win"], one)), "got": F(_center(v["got"], one)), "uA": F(_center(v["u"], A)),
                             "uN": F(_center(v["u"], N)), "uR": F(_center(ur, one)), **fx}
            add = fb["c"] if st == "joint" else {}
            dec = {**m1, **base} if st == "joint" else {}
            out["M1", dur, st] = ({**m1, **base, **add}, {"Rw": {"Rw": 1}, "Pa": {"Pa": 1}, "PA-PN": {"PA": 1, "PN": -1}, "Am": {"Am": 1}})
            out["M2c0", dur, st] = ({"P0": p0o, **base, **add}, {"P0": {"P0": 1}})
            out["M2c1", dur, st] = ({"P1": p1o, **base, **add}, {"P1": {"P1": 1}})
            out["M2d", dur, st] = ({"P0": p0, "P1": p1, **base, **add}, {"P0": {"P0": 1}, "P1": {"P1": 1}})
            out["FBc", dur, st] = ({**fb["c"], **dec}, {"win": {"win": 1}, "uA": {"uA": 1}, "uN": {"uN": 1},
                                                        "uA-uN": {"uA": 1, "uN": -1}, "uR": {"uR": 1}})
            out["FBd", dur, st] = ({**fb["d"], **dec}, {"uR": {"uR": 1}})
    return out


def first_level(job):
    """The designs of one structure for one participant, in standard space."""
    name, S, v, structure = job
    S = dict(S, K=highpass(len(S["Y"])))
    return name, {(key, c): r for key, (cols, want) in designs(v, len(S["Y"])).items() if key[2] == structure
                  for c, r in fit_subject(S, cols, want).items()}


# ---------------------------------------------------------------- regions and judging

def regions(std, ijk):
    """Masks over the standard brain voxels, from the Harvard-Oxford and Juelich maximum probability maps (25%).
    The atlases have no midcingulate label: it is taken as Harvard-Oxford cingulate and paracingulate cortex with
    y from -22 to 30 and z above 20 mm, which contains the paper's peak (-8, 18, 44). That is a choice of this entry."""
    at = lambda k: np.rint(std[k].get_fdata()[tuple(ijk.T)]).astype(int)
    c, s, j = at("cort"), at("sub"), at("juelich")
    x, y, z = nib.affines.apply_affine(std["mask"].affine, ijk).T
    L, R = x < 0, x > 0
    ips, spl = np.isin(j, range(1, 7)), (c == 18) | np.isin(j, [69, 70, 73, 74, 77, 78, 79, 80])
    par = ips | spl | np.isin(c, [18, 19, 20, 21])
    r = {"accumbens L": s == 11, "accumbens R": s == 21, "IPS L": ips & L, "IPS R": ips & R, "dPPC L": spl & L, "dPPC R": spl & R,
         "IPS or SPL L": (ips | spl) & L, "IPS or SPL R": (ips | spl) & R, "parietal L": par & L, "parietal R": par & R,
         "S1 L": (c == 17) & L, "SMA": c == 26, "MCC": np.isin(c, [28, 29, 30]) & (y >= -22) & (y <= 30) & (z > 20),
         "striatum L": np.isin(s, [5, 6, 11]), "striatum R": np.isin(s, [16, 17, 21]), "V1": np.isin(j, [81, 82])}
    r["striatum"] = r["striatum L"] | r["striatum R"]
    r["dPPC"] = spl
    return r


def reaches(res, region, peaks=(), sign=1, coords=None):
    """Voxels of significant clusters of one sign inside a region, and whether one covers a listed peak (mm)."""
    n = sum(int(region[c["index"]].sum()) for c in res["clusters"] if c["sign"] == sign)
    hit = any((np.abs(coords[c["index"]] - p).max(1) < 1.5).any() for c in res["clusters"] if c["sign"] == sign for p in peaks)
    return n, hit


# ---------------------------------------------------------------- connectivity and trial signals

def sphere(centre, coords, radius=8.):
    return ((coords - np.asarray(centre, float)) ** 2).sum(1) <= radius ** 2


def roi_series(S, region):
    """High-pass filtered mean signal of a region given over the standard brain's voxels, in percent of the mean."""
    vox = S["vox"][region]
    vol = np.zeros(S["mask"].shape, "f4")
    ts = np.zeros(len(S["Y"]))
    for t, y in enumerate(S["Y"]):
        vol[S["mask"]] = y
        ts[t] = ndi.map_coordinates(vol, vox.T, order=1).mean()
    return highpass(len(ts)) @ ts / ts.mean() * 100


def deconvolve(ts, dt=.1, ridge=.1):
    """Ridge estimate of the neural signal behind a BOLD series on a cosine basis (after Gitelman et al. 2003)."""
    T = len(ts)
    n = int(np.ceil(T * TR / dt))
    k = np.arange(T)
    C = np.cos(np.pi * (np.arange(n)[:, None] + .5) * k / n)
    H = np.apply_along_axis(lambda c: np.convolve(c, hrf(dt))[:n], 0, C)
    at = np.minimum(((np.arange(T) + .5) * TR / dt).astype(int), n - 1)
    X = H[at]
    w = np.linalg.solve(X.T @ X + ridge * np.trace(X.T @ X) / T * np.eye(T), X.T @ (ts - ts.mean()))
    return C @ w, dt


def ppi(job):
    """Interaction of a seed's signal with ambiguity minus no ambiguity at feedback, added to the seed and the
    regressors of the joint feedback model. Readings: seed, raw or deconvolved signal, feedback duration."""
    name, S, v, seeds = job
    T = len(S["Y"])
    S = dict(S, K=highpass(T))
    D = designs(v, T)
    out = {}
    sgn = 2 * v["amb"] - 1
    for sd, region in seeds.items():
        ts = roi_series(S, region)
        ne, dt = deconvolve(ts)
        for dur in DURATIONS:
            d_fb = np.full(len(sgn), 3. if dur == "long" else .05)
            cols = dict(D["FBc", dur, "joint"][0])
            psy = convolve(v["fb"], d_fb, sgn, T)
            box = np.zeros(len(ne))
            for o, du, a in zip(v["fb"], np.maximum(d_fb, dt), sgn):
                i = int(round(o / dt))
                box[i:i + max(1, int(round(du / dt)))] = a
            at = np.minimum(((np.arange(T) + .5) * TR / dt).astype(int), len(ne) - 1)
            inter = {"raw": (ts - ts.mean()) * psy, "deconvolved": np.convolve(ne * box, hrf(dt))[:len(ne)][at]}
            for how, x in inter.items():
                out[sd, how, dur] = fit_subject(S, {"ppi": x, "seed": ts, "psy": psy, **cols}, {"ppi": {"ppi": 1}})["ppi"]
    return name, out


def trial_signals(job):
    """A region's signal at each decision: (a) one GLM with a regressor per decision and one for all feedback;
    (b) the mean signal from 4 to 6 s after the options' onset. Trials that the scan does not cover are NaN."""
    name, S, v, rois = job
    T = len(S["Y"])
    K = highpass(T)
    n = len(v["on"])
    X = np.stack([convolve(v["on"][i:i + 1], v["rt"][i:i + 1], [1.], T) for i in range(n)]
                 + [convolve(v["fb"], np.full(n, 3.), np.ones(n), T)], 1)
    X = K @ np.c_[X, S["par"] - S["par"].mean(0), np.ones(T)]
    inside = v["on"] + 6 < T * TR
    out = {}
    for r, region in rois.items():
        ts = roi_series(S, region)
        b = np.linalg.lstsq(X[:, np.abs(X).max(0) > 1e-9], ts, rcond=None)[0]
        full = np.zeros(X.shape[1])
        full[np.abs(X).max(0) > 1e-9] = b
        tt = (np.arange(T) + .5) * TR
        w = np.array([np.interp(o + np.arange(4, 6.01, .25), tt, ts).mean() for o in v["on"]])
        out[r, "a"], out[r, "b"] = np.where(inside, full[:n], np.nan), np.where(inside, w, np.nan)
    return name, out


# ---------------------------------------------------------------- clock check and plots

def clock_check(job):
    """How well the signal follows the task when the events are shifted in time. V1: R2 of decision and feedback
    periods. Hand area: correlation of right minus left motor cortex with the side chosen, at the response."""
    S, v, side, masks, shifts = job
    T = len(S["Y"])
    K = highpass(T)
    n = np.ones(len(side))
    y, lat = roi_series(S, masks["V1"]), roi_series(S, masks["M1 R"]) - roi_series(S, masks["M1 L"])
    out = []
    for q in shifts:
        x = K @ np.stack([convolve(v["on"] + q, v["rt"], n, T), convolve(v["fb"] + q, 3 * n, n, T)], 1)
        b = np.linalg.lstsq(x, y, rcond=None)[0]
        out.append((1 - ((y - x @ b) ** 2).sum() / (y ** 2).sum(),
                    np.corrcoef(K @ convolve(v["on"] + v["rt"] + q, .1 * n, side, T), lat)[0, 1]))
    return np.array(out)


def motor_masks(std, ijk):
    """V1, and the hand area as Juelich areas 4a and 4p between z = 35 and 65 mm (a standard choice)."""
    j, z = np.rint(std["juelich"].get_fdata()[tuple(ijk.T)]).astype(int), ijk[:, 2] * 2 - 72
    hand = (z > 35) & (z < 65)
    return {"V1": np.isin(j, [81, 82]), "M1 L": np.isin(j, [47, 49]) & hand, "M1 R": np.isin(j, [48, 50]) & hand}


def projection(axes, res, ijk, shape, affine, peaks=(), vmax=6.):
    """Largest |Z| along each axis, its sign kept, with the outline of the significant clusters and the paper's peaks."""
    V, C = np.zeros(shape), np.zeros(shape, bool)
    V[tuple(ijk.T)] = res["z"]
    for c in res["clusters"]:
        C[tuple(ijk[c["index"]].T)] = True
    B = np.zeros(shape, bool)
    B[tuple(ijk.T)] = True
    im = None
    for ax, (k, names) in zip(axes, ((0, "yz"), (1, "xz"), (2, "xy"))):
        i, j = [q for q in range(3) if q != k]
        m = np.take_along_axis(V, np.abs(V).argmax(k, keepdims=True), k).squeeze(k)
        e = [affine[i, 3] + affine[i, i] * q for q in (-.5, shape[i] - .5)] + [affine[j, 3] + affine[j, j] * q for q in (-.5, shape[j] - .5)]
        im = ax.imshow(np.where(B.any(k), m, np.nan).T, origin="lower", extent=e, cmap="RdBu_r", vmin=-vmax, vmax=vmax)
        g = [affine[q, 3] + affine[q, q] * np.arange(shape[q]) for q in (i, j)]
        if C.any():
            ax.contour(g[0], g[1], C.any(k).T.astype(float), [.5], colors="k", linewidths=.9)
        for p in peaks:
            ax.plot(p[i], p[j], "o", ms=9, mfc="none", mec="#00b894", mew=2)
        ax.set(xticks=[], yticks=[], xlabel=names[0] + " (mm)", ylabel=names[1] + " (mm)")
        ax.set(xlim=(-100, 100) if k else (-110, 80), ylim=(-60, 85) if k < 2 else (-110, 80))
        ax.grid(False)
    return im
