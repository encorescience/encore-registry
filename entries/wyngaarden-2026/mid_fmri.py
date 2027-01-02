"""Preprocess the raw MID runs and fit the first-level models in the ventral striatum.

The dataset holds no fMRIPrep output and fMRIPrep 20.2.3 and FSL cannot be installed from a Python lock file,
so this module repeats their steps with ANTs (antspyx), scipy and numpy:

- motion: rigid realignment to the run's mean (in place of mcflirt); framewise displacement after Power, 50 mm
- slice timing to the middle of the TR (SM3, in place of 3dTshift)
- B0 unwarping along the phase-encoding axis from the phase difference image (SM3)
- single-band reference to T1 (rigid, mutual information, in place of boundary-based registration), T1 to
  MNI152NLin2009cAsym (SyN at 2 mm, SM3), one interpolation onto the grid of the paper's fMRIPrep output
- confounds (Methods, FMRI analyses): six motion parameters, framewise displacement, first six aCompCor
  components (white matter and CSF together), discrete cosines with a 128 s cutoff
- 5 mm smoothing (Methods), 2.5 mm as a variant (nPPI template)
- FILM-like prewhitening (Tukey taper, sqrt(T) lags, autocorrelation smoothed by 5 mm)
- models: seven task regressors with FSL's double gamma, Neutral with the single gamma in the activation
  model (activation template; "act_dg" has the double gamma for all), and the 24-regressor nPPI model with
  the double gamma for all, task terms zeroed at their minimum and the DMN at its mean (nPPI template).
  Networks are regressed on all ten maps together (claims file, P); "ppi_sep" regresses each map on its
  own, as the loop in L1stats.sh does.

Interpolation orders, iteration counts and the realignment's smoothing are standard choices.

The only random draws are the voxels that the linear registrations sample. ants.registration takes no seed argument
(it ignores an unknown one without a warning), so the seed is set through ants.config, in `seed_registration`. Motion,
slice timing, the field map and the bias-field corrections do not depend on the seed and are computed once when a
participant is processed under several seeds.

With one thread per process a run repeats exactly on one machine. Between machines the third digit of the group results
moved, because OpenBLAS picks its routines by the processor, and a rounding difference changes the path of a registration.
The routines are therefore fixed here, to those of Haswell, which every recent x86 processor can run.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_v, "1")  # one thread per process: several participants run side by side
os.environ.setdefault("OPENBLAS_CORETYPE", "Haswell")  # the same rounding on every machine; read when numpy is imported
os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")      # without it that setting can crash on AMD Zen 4 and 5 (OpenBLAS#6021)

import gzip
import json
import shutil
import tempfile
import time
import numpy as np
import nibabel as nib
import requests
from scipy import ndimage
from scipy.stats import gamma as gammadist

GRID_SHAPE = (65, 77, 65)
GRID_AFFINE = np.array([[3, 0, 0, -96.5], [0, 3, 0, -132.5], [0, 0, 3, -78.5], [0, 0, 0, 1.0]])
COND = ["LG", "SG", "LL", "SL", "HIT", "MISS", "N"]


def fetch(url, tries=5):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=300)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def nifti(content):
    if content[:2] == b"\x1f\x8b":
        content = gzip.decompress(content)
    return nib.Nifti1Image.from_bytes(content)


# ---------- geometry ----------
def to_ants(data, affine):
    import ants
    lps = np.diag([-1, -1, 1, 1.0]) @ affine
    sp = np.sqrt((lps[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(data, dtype="float32"), origin=lps[:3, 3].tolist(), spacing=sp.tolist(), direction=lps[:3, :3] / sp)


def map_points(pts_ras, transforms, invert=None):
    import ants, pandas as pd
    p = pts_ras * [-1, -1, 1]
    out = ants.apply_transforms_to_points(3, pd.DataFrame(p, columns=["x", "y", "z"]), transforms, whichtoinvert=invert)
    return np.asarray(out)[:, :3] * [-1, -1, 1]


def resample_to(img_data, affine, step):
    """Linear resampling of an image to isotropic voxels of `step` mm after light smoothing."""
    vox = np.sqrt((affine[:3, :3] ** 2).sum(0))
    sm = ndimage.gaussian_filter(img_data.astype("float32"), np.maximum(0, step / vox - 1) * 0.5)
    shape = np.ceil(np.array(img_data.shape) * vox / step).astype(int)
    A = affine.copy(); A[:3, :3] = affine[:3, :3] / vox * step
    M = np.linalg.inv(affine) @ A
    return ndimage.affine_transform(sm, M[:3, :3], M[:3, 3], output_shape=tuple(shape), order=1), A


# ---------- motion ----------
def rigid(p):
    rx, ry, rz = p[3:]
    cx, sx, cy, sy, cz, sz = np.cos(rx), np.sin(rx), np.cos(ry), np.sin(ry), np.cos(rz), np.sin(rz)
    R = np.array([[1, 0, 0], [0, cx, sx], [0, -sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[cz, sz, 0], [-sz, cz, 0], [0, 0, 1]])
    return R, np.asarray(p[:3])


def motion(data, vox, mask):
    """Rigid-body realignment of every volume to the run's mean (Gauss-Newton on smoothed volumes).

    Parameters are in mm and radians about the mask's centre: a reference point x (mm, scanner-axis
    aligned with the voxel grid) is found at R(x-c)+c+t in the volume."""
    nt = data.shape[-1]
    sig = 1.0
    idx = np.argwhere(mask)[::3]
    X = idx * vox
    c = X.mean(0)
    def sm(v): return ndimage.gaussian_filter(v.astype("float32"), sig, mode="nearest")
    def setup(ref):
        g = np.stack([ndimage.map_coordinates(np.gradient(ref, axis=a), idx.T, order=1) / vox[a] for a in range(3)], 1)
        Y = X - c
        J = [g[:, 0], g[:, 1], g[:, 2]]
        for k in range(3):
            d = np.zeros(6); h = 1e-4; d[3 + k] = h
            R, _ = rigid(d); J.append(((Y @ (R.T) - Y) / h * g).sum(1))
        r0 = ref[tuple(idx.T)]
        J = np.stack(J + [r0], 1)
        return r0, np.linalg.pinv(J)
    smoothed = np.empty((nt,) + data.shape[:3], "float32")
    for t in range(nt):
        smoothed[t] = sm(data[..., t])
    def run(ref, P, nit):
        r0, Pinv = setup(ref)
        for t in range(nt):
            p = P[t].copy() if nit < 6 or t == 0 else P[t - 1].copy()
            for _ in range(nit):
                R, tr = rigid(p)
                q = ((X - c) @ R.T + c + tr) / vox
                v = ndimage.map_coordinates(smoothed[t], q.T, order=1, mode="nearest")
                d = Pinv @ (v - r0)
                # inverse-compositional update: p <- p o d^-1
                Rd, td = rigid(d[:6])
                Rn = R @ Rd.T; tn = tr - Rn @ td
                p = np.r_[tn, unrigid(Rn)]
                if np.abs(d[:3]).max() < 1e-3 and np.abs(d[3:6]).max() < 2e-5: break
            P[t] = p
        return P
    P = run(smoothed[0], np.zeros((nt, 6)), 12)
    acc = np.zeros(data.shape[:3]); full = np.indices(data.shape[:3]).reshape(3, -1).T * vox
    for t in range(0, nt, 6):
        R, tr = rigid(P[t])
        acc += ndimage.map_coordinates(smoothed[t], (((full - c) @ R.T + c + tr) / vox).T, order=1, mode="nearest").reshape(acc.shape)
    P = run((acc / len(range(0, nt, 6))).astype("float32"), P, 5)
    return P, c


def unrigid(R):
    ry = np.arcsin(np.clip(R[0, 2], -1, 1)); rz = np.arctan2(R[0, 1], R[0, 0]); rx = np.arctan2(R[1, 2], R[2, 2])
    return np.array([rx, ry, rz])


def framewise_displacement(P, radius=50.0):
    d = np.abs(np.diff(P, axis=0)); d[:, 3:] *= radius
    return np.r_[0.0, d.sum(1)]


def shift_operator(nt, lag):
    """Matrix that evaluates a series at t + lag (in samples) by cubic spline, holding the ends."""
    from scipy.interpolate import CubicSpline
    return CubicSpline(np.arange(nt), np.eye(nt), axis=0)(np.clip(np.arange(nt) + lag, 0, nt - 1)).astype("float32")


# ---------- field map ----------
def fieldmap_hz(phase, mag, te1, te2):
    from skimage.restoration import unwrap_phase
    p = phase.get_fdata(dtype="float32")
    span = p.max() - p.min()
    rad = (p - p.min()) / span * 2 * np.pi - np.pi
    m = mag.get_fdata(dtype="float32")
    mask = ndimage.binary_opening(m > 0.2 * np.percentile(m, 98), iterations=1)
    lab, n = ndimage.label(mask); mask = lab == (np.argmax(np.bincount(lab.ravel())[1:]) + 1)
    un = np.asarray(unwrap_phase(np.ma.array(rad, mask=~mask), rng=0).filled(0))
    hz = un / (2 * np.pi * (te2 - te1)); hz -= np.median(hz[mask]); hz *= mask
    w = ndimage.gaussian_filter(mask.astype("float32"), 1.0); s = ndimage.gaussian_filter(hz, 1.0)
    near = np.where(w > 1e-3, s / np.maximum(w, 1e-3), 0)
    ind = ndimage.distance_transform_edt(~mask, return_distances=False, return_indices=True)
    return np.where(mask, near, near[tuple(ind)]).astype("float32"), phase.affine, mask


# ---------- regressors ----------
def dgamma(t): return gammadist.pdf(t, 6) - gammadist.pdf(t, 16) / 6.0          # FSL double gamma, 6/sd 2.449 and 16/sd 4, ratio 6
def sgamma(t): return gammadist.pdf(t, (6 / 3.0) ** 2, scale=9 / 6.0)             # FSL gamma, mean lag 6 s, sd 3 s


def convolve(onsets, durations, nt, tr, hrf, dt=0.05):
    n = int(round(nt * tr / dt)); box = np.zeros(n)
    for o, d in zip(onsets, durations):
        a, b = o / dt, (o + d) / dt
        i0, i1 = int(np.floor(a)), int(np.floor(b))
        if i0 >= n: continue
        box[max(i0, 0):min(i1, n)] += 1
        if i0 >= 0: box[i0] -= a - i0
        if i1 < n: box[i1] += b - i1
    h = hrf(np.arange(0, 32, dt)); h /= h.sum()
    y = np.convolve(box, h)[:n]
    return np.interp((np.arange(nt) + 0.5) * tr, np.arange(n) * dt, y)


def dct_basis(nt, tr, cutoff=128.0):
    k = int(np.floor(2 * nt * tr / cutoff)); i = np.arange(nt)
    return np.stack([np.sqrt(2 / nt) * np.cos(np.pi / nt * (i + 0.5) * j) for j in range(1, k + 1)], 1)


def film(Y, box_shape, box_mask, X, out, vox=3.0):
    """Prewhitened GLM after FSL FILM: Tukey-tapered autocorrelation of the residuals up to
    sqrt(T) lags, smoothed in space (5 mm), then whitened least squares voxel by voxel.
    Returns betas and unscaled-by-contrast covariance for every voxel in `out`."""
    nt = len(X); X = X - X.mean(0); Y = Y - Y.mean(0)
    Q = np.linalg.qr(X)[0]; res = Y - Q @ (Q.T @ Y)
    nf = 2 * nt; M = int(np.sqrt(nt))
    f = np.fft.rfft(res, nf, axis=0); ac = np.fft.irfft(np.abs(f) ** 2, nf, axis=0)[:M]
    ac /= np.maximum(ac[0], 1e-12)
    ac *= (0.5 * (1 + np.cos(np.pi * np.arange(M) / M)))[:, None]
    w = ndimage.gaussian_filter(box_mask.astype(float), 5 / 2.3548 / vox)
    acs = np.empty_like(ac)
    for l in range(M):
        v = np.zeros(box_shape); v[box_mask] = ac[l]
        acs[l] = (ndimage.gaussian_filter(v, 5 / 2.3548 / vox) / np.maximum(w, 1e-6))[box_mask]
    k = np.zeros((nf, len(out))); k[:M] = acs[:, out]; k[-(M - 1):] = acs[1:, out][::-1]
    S = np.fft.rfft(k, axis=0).real; S = np.maximum(S, 1e-3); W = 1 / np.sqrt(S); W[0] = 0
    FX = np.fft.rfft(X, nf, axis=0); FY = np.fft.rfft(Y[:, out], nf, axis=0)
    p = X.shape[1]; B = np.empty((len(out), p)); C = np.empty((len(out), p, p))
    dof = nt - p - 1
    for i in range(len(out)):
        Xw = np.fft.irfft(FX * W[:, i:i + 1], nf, axis=0)[:nt]; yw = np.fft.irfft(FY[:, i] * W[:, i], nf)[:nt]
        iv = np.linalg.pinv(Xw.T @ Xw); b = iv @ (Xw.T @ yw); r = yw - Xw @ b
        B[i] = b; C[i] = iv * (r @ r) / dof
    return B, C, dof


# ---------- one participant ----------
_G = {}


def seed_registration(seed):
    """Seed of every ANTs registration that follows. on=False leaves the choice of transform free; only the seed is set."""
    import ants
    ants.config.set_ants_deterministic(on=False, seed_value=int(seed))


def setup_worker(shared):
    _G.update(shared)


def t1_image(t1_bytes):
    """The T1 at 2 mm, corrected for the bias field."""
    import ants
    im = nifti(t1_bytes); im = nib.as_closest_canonical(im)
    d, A = resample_to(im.get_fdata(dtype="float32"), im.affine, 2.0)
    return ants.n4_bias_field_correction(to_ants(np.clip(d, 0, None), A), shrink_factor=4, convergence={"iters": [30, 20, 10], "tol": 1e-4})


def anatomy(t1):
    import ants
    tpl = to_ants(*_G["head"]); tm = to_ants(ndimage.binary_dilation(_G["head_mask"][0] > 0.5, iterations=3).astype("float32"), _G["head_mask"][1])
    pre = tempfile.mkdtemp(dir=_G["tmp"]) + "/"
    reg = ants.registration(tpl, t1, type_of_transform="SyN", mask=tm, mask_all_stages=False, reg_iterations=(40, 20, 10), outprefix=pre, aff_iterations=(500, 250, 50), aff_shrink_factors=(6, 4, 2), aff_smoothing_sigmas=(3, 2, 1), singleprecision=True)
    t1pts = map_points(_G["points"], reg["fwdtransforms"]); t1slice = map_points(_G["slice_points"], reg["fwdtransforms"])
    brain = ants.apply_transforms(t1, to_ants(*_G["head_mask"]), reg["invtransforms"], interpolator="linear")
    cc = float(np.corrcoef(reg["warpedmovout"].numpy()[_G["head_mask"][0] > 0.5], _G["head"][0][_G["head_mask"][0] > 0.5])[0, 1])
    return brain, t1pts, t1slice, cc


def load_run(rj, fm):
    """Everything of a run that does not depend on the registration seed."""
    im = nifti(fetch(rj["bold"])); meta = json.loads(fetch(rj["json"]))
    tr = float(im.header.get_zooms()[3]); A = im.affine; data = np.asarray(im.dataobj, dtype="float32")
    vox = np.sqrt((A[:3, :3] ** 2).sum(0)); nt = data.shape[-1]; del im
    mean = data[..., ::10].mean(-1); mask = ndimage.binary_opening(mean > 0.3 * np.percentile(mean, 98))
    P, c = motion(data, vox, mask); fd = framewise_displacement(P)
    st = np.array(meta["SliceTiming"])
    for s in np.unique(st):
        sl = np.where(st == s)[0]; W = shift_operator(nt, (tr / 2 - s) / tr)
        blk = data[:, :, sl, :]; data[:, :, sl, :] = (blk.reshape(-1, nt) @ W.T).reshape(blk.shape)
    sbi = nifti(fetch(rj["sbref"])); sb = sbi.get_fdata(dtype="float32")
    # displacement along the second axis, in voxels
    ijk = np.indices(sb.shape).reshape(3, -1)
    hz, Af, _ = fm
    world = nib.affines.apply_affine(sbi.affine, ijk.T)
    fv = nib.affines.apply_affine(np.linalg.inv(Af), world).T
    sgn = {"j-": -1.0, "j": 1.0}[meta["PhaseEncodingDirection"]]
    disp = (sgn * ndimage.map_coordinates(hz, fv, order=1, mode="nearest") * meta["TotalReadoutTime"]).reshape(sb.shape)
    ref = np.zeros(data.shape[:3], "float32"); full = np.indices(ref.shape).reshape(3, -1).T * vox
    for t in range(0, nt, 20):
        Rt, tt = rigid(P[t]); ref += ndimage.map_coordinates(data[..., t], (((full - c) @ Rt.T + c + tt) / vox).T, order=1, mode="nearest").reshape(ref.shape)
    return dict(data=data, A=A, vox=vox, nt=nt, tr=tr, P=P, c=c, fd=fd, sb=sb, sb_affine=sbi.affine, disp=disp, ref=ref)


def coregister(run, t1b, sign=1.0):
    """Rigid registration of the single-band reference to the T1, unwarped by sign * displacement (1 as the field map and the
    phase-encoding direction give it, 0 without the field map, -1 in the opposite direction)."""
    import ants
    sb, key = run["sb"], f"unwarped {sign}"
    if key not in run:  # the same under every seed
        q = np.indices(sb.shape).reshape(3, -1).astype("float32"); q[1] += sign * run["disp"].ravel()
        sbu = ndimage.map_coordinates(sb, q, order=1).reshape(sb.shape)
        run[key] = ants.n4_bias_field_correction(to_ants(sbu, run["sb_affine"]), shrink_factor=2, convergence={"iters": [20, 10], "tol": 1e-3})
    pre = tempfile.mkdtemp(dir=_G["tmp"]) + "/"
    reg = ants.registration(t1b, run[key], type_of_transform="Rigid", initial_transform="Identity", outprefix=pre, aff_metric="mattes", aff_random_sampling_rate=0.3, aff_iterations=(200, 100, 15), aff_shrink_factors=(4, 2, 1), aff_smoothing_sigmas=(2, 1, 0))
    return reg, float(ants.image_mutual_information(t1b, reg["warpedmovout"]))  # ANTs gives it with a minus sign: lower is better


def fit_run(run, rj, t1b, t1pts, t1slice, models):
    """Register a loaded run, bring it to template space and fit the first-level models named in `models`. `mean_slice` is the
    run's mean image on a whole axial slice of the template grid, inside and outside the brain, for the check of the registration."""
    import ants
    G = _G; nt, tr, P, fd, c, vox, A, sb = (run[k] for k in ("nt", "tr", "P", "fd", "c", "vox", "A", "sb"))
    R = dict(nt=nt, tr=tr, fd_mean=float(fd[1:].mean()), fd=fd.astype("float32"), motion=P.astype("float32"))
    reg, R["epi_t1_mi"] = coregister(run, t1b)
    # mean of the realigned run to the single-band reference
    def reference_mm(points):
        w = nib.affines.apply_affine(np.linalg.inv(run["sb_affine"]), map_points(points, reg["fwdtransforms"]))
        w[:, 1] += ndimage.map_coordinates(run["disp"], w.T, order=1, mode="nearest")
        return nib.affines.apply_affine(run["sb_affine"], w)
    pre = tempfile.mkdtemp(dir=_G["tmp"]) + "/"
    r2 = ants.registration(to_ants(sb, run["sb_affine"]), to_ants(run["ref"], A), type_of_transform="Rigid", initial_transform="Identity", outprefix=pre, aff_metric="mattes", aff_random_sampling_rate=0.5, aff_iterations=(100, 20), aff_shrink_factors=(2, 1), aff_smoothing_sigmas=(1, 0))
    def run_voxels(points): return nib.affines.apply_affine(np.linalg.inv(A), map_points(reference_mm(points), r2["fwdtransforms"]))
    v = run_voxels(t1pts); x0 = v * vox - c
    R["mean_slice"] = ndimage.map_coordinates(run["ref"], run_voxels(t1slice).T, order=1, mode="constant", cval=0).astype("float32")
    D = np.empty((nt, len(v)), "float32")
    for t in range(nt):
        Rt, tt = rigid(P[t])
        D[t] = ndimage.map_coordinates(run["data"][..., t], ((x0 @ Rt.T + c + tt) / vox).T, order=3, mode="constant", cval=0)
    mu = D.mean(0); ok = (mu > 0.25 * np.median(mu)) & (D.min(0) > 0)
    sd = D.std(0); R["tsnr"] = float(np.median((mu / np.maximum(sd, 1e-6))[ok])); R["coverage"] = float(ok.mean())
    R["mean_mni"] = mu.astype("float32")
    R["vs_ok"] = float(ok[G["vs_rows"]].mean())
    D -= mu; D *= 100 / np.median(mu[ok])
    # network time courses: spatial regression on all ten maps, demeaned
    N = G["nets"][ok]; N = N - N.mean(0); ts = (np.linalg.pinv(N) @ (D[:, ok] - D[:, ok].mean(1, keepdims=True)).T).T
    # aCompCor
    H = dct_basis(nt, tr); cm = G["noise"] & ok; Z = D[:, cm] - H @ (H.T @ D[:, cm]); Z -= Z.mean(0); Z /= np.maximum(Z.std(0), 1e-6)
    ev, U = np.linalg.eigh(Z @ Z.T); cc6 = U[:, ::-1][:, :6]; R["n_compcor_vox"] = int(cm.sum())
    conf = np.c_[P, fd, cc6, H]; conf = (conf - conf.mean(0)) / conf.std(0)
    ev_ = rj["events"]
    def task(neut): return np.stack([convolve(*ev_[k], nt, tr, neut if k == "N" else dgamma) for k in COND], 1)
    # smoothing inside the brain, in a box around the ventral striatum
    bi = G["box_rows"]; bm = G["box_mask"]; okb = ok[bi]
    def smooth(fw):
        s = fw / 2.3548 / 3.0; vol = np.zeros((nt,) + bm.shape, "float32"); vol[:, bm] = D[:, bi] * okb
        ww = np.zeros(bm.shape); ww[bm] = okb; ww = ndimage.gaussian_filter(ww, s)
        return (ndimage.gaussian_filter(vol, (0, s, s, s)) / np.maximum(ww, 1e-3))[:, bm].astype("float64")
    fits = {}; vo = G["vs_in_box"]
    Xa, Xd = task(sgamma), task(dgamma); S5 = smooth(5.0)
    def fit(Y, X):
        B, C, dof = film(Y, bm.shape, bm, X, vo); return B[:, :7].astype("float32"), C[:, :7, :7].astype("float32"), dof
    dmn = ts[:, 3] - ts[:, 3].mean()
    PPI = (Xd - Xd.min(0)) * dmn[:, None] / ts[:, 3].std(); nz = ts / ts.std(0)
    # variant: each map regressed on its own, as the loop in L1stats.sh does
    tsep = (D[:, ok] - D[:, ok].mean(1, keepdims=True)) @ N / (N ** 2).sum(0); tsep -= tsep.mean(0)
    PSEP = (Xd - Xd.min(0)) * tsep[:, [3]] / tsep[:, 3].std(); nsep = tsep / tsep.std(0)
    designs = dict(act=(5.0, [Xa]), act_dg=(5.0, [Xd]), ppi=(5.0, [PPI, Xd, nz]), ppi_s2=(2.5, [PPI, Xd, nz]), ppi_sep=(5.0, [PSEP, Xd, nsep]))
    for name in models:
        fwhm, X = designs[name]; fits[name] = fit(S5 if fwhm == 5.0 else smooth(fwhm), np.column_stack(X + [conf]))
    R["fits"] = fits
    R["nets"] = ts.astype("float32"); R["conf"] = conf.astype("float32")
    return R


MODELS = ("act", "act_dg", "ppi", "ppi_s2", "ppi_sep")


def process_subject(job):
    """Preprocess one participant's MID runs and fit the first-level models in the ventral striatum, under each seed of
    job["seeds"]. Returns {seed: {sub, seed, runs, qc}}. With job["check_fieldmap"], the first run is also registered to the T1
    without the field map and with its sign reversed."""
    import ants, resource
    T0 = time.time(); _G["tmp"] = tempfile.mkdtemp()
    t1 = t1_image(fetch(job["t1"])); j = json.loads(fetch(job["phase_json"]))
    fm = fieldmap_hz(nifti(fetch(job["phase"])), nifti(fetch(job["mag"])), j["EchoTime1"], j["EchoTime2"])
    out = {}
    anat = {}
    for seed in job["seeds"]:
        seed_registration(seed); brain, t1pts, t1slice, cc = anatomy(t1)
        t1b = t1 * ants.from_numpy((ndimage.binary_dilation(brain.numpy() > 0.5, iterations=1)).astype("float32"), origin=t1.origin, spacing=t1.spacing, direction=t1.direction)
        anat[seed] = t1b, t1pts, t1slice; out[seed] = dict(sub=job["sub"], seed=seed, runs={}, qc=dict(t1_mni_corr=cc))
    for k, (r, rj) in enumerate(job["runs"].items()):
        run = load_run(rj, fm)
        for seed in job["seeds"]:
            seed_registration(seed); out[seed]["runs"][r] = fit_run(run, rj, *anat[seed], job["models"])
        if job.get("check_fieldmap") and k == 0:
            seed = job["seeds"][0]; seed_registration(seed)
            out[seed]["qc"]["fieldmap_mi"] = dict(applied=out[seed]["runs"][r]["epi_t1_mi"], omitted=coregister(run, anat[seed][0], 0.0)[1], reversed=coregister(run, anat[seed][0], -1.0)[1])
        del run
    shutil.rmtree(_G["tmp"])
    for o in out.values(): o["qc"] |= dict(seconds=round(time.time() - T0, 1), maxrss_gb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6)
    return out


def process_all(jobs, shared, workers=5):
    """Run process_subject on every job, a few participants at a time (one more than the four CPUs, as some
    wait for a download); yields results as they finish."""
    import multiprocessing
    from concurrent.futures import ProcessPoolExecutor, as_completed
    context = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(workers, mp_context=context, initializer=setup_worker, initargs=(shared,)) as pool:
        for f in as_completed([pool.submit(process_subject, j) for j in jobs]):
            yield f.result()
