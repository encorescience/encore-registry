"""fMRI preprocessing, first-level and group analysis for ds003012, in Python in place of SPM12.

Preprocessing (paper, Preprocessing): the paper's own realignment parameters (sourcedata/*/func/*_movepars.tsv),
field-map unwarping, slice timing to TR/2, coregistration to the T1, SPM's own normalization of the T1 (the y_
deformation fields in sourcedata/), 8 mm smoothing, 128 s high-pass. Realignment, unwarping and normalization are
combined in one cubic B-spline interpolation, after slice timing. The paper lists slice timing after realignment and
unwarping, and a bias-field correction of the EPI, which is left out here.
Event times are in scanner time (auction.scan_clock).
First level: SPM's canonical HRF, stick events, AR(1) plus white noise by pooled ReML.
Group level: one-sample t tests, random-field FWE thresholds, clusters with 18-connectivity.
"""
import ctypes
import gc
import gzip
import io
import re
import resource
import time
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numpy as np
import pandas as pd
from numba import njit
from scipy import fft, linalg, ndimage as ndi, optimize, special, stats
from skimage.restoration import unwrap_phase

from auction import KEPT, MARKETS, TR, fetch, get

SPM_COMMIT = "3085dac00ac804adb190a7e82c6ef11866c8af02"  # github.com/spm/spm12, release r7771
SHAPE = (64, 64, 35)
READOUT = -0.030  # s along +j. ASSUMPTION: not in the paper or the files; sign and size chosen by the fit to the T1 (notebook)
DTE = 0.00765 - 0.00519  # s, phasediff.json and Methods
GRID = np.array([[-3.0, 0, 0, 90], [0, 3, 0, -126], [0, 0, 3, -72], [0, 0, 0, 1]])  # 3 mm grid (claims file, G)
GSHAPE = (61, 73, 61)


# ---------------------------------------------------------------- atlas
def atlas():
    """Neuromorphometrics labels distributed with SPM12 (r7771), sampled on the 3 mm analysis grid."""
    base = f"https://raw.githubusercontent.com/spm/spm12/{SPM_COMMIT}/tpm/labels_Neuromorphometrics"
    img = nib.Nifti1Image.from_bytes(get(base + ".nii"))
    root = ET.fromstring(get(base + ".xml"))
    names = {int(l.find("index").text): l.find("name").text for l in root.iter("label")}
    lab = np.asarray(img.dataobj)[::2, ::2, ::2].astype(int)
    assert np.allclose(img.affine[:3, 3], GRID[:3, 3]) and lab.shape == GSHAPE
    return lab, names


# ---------------------------------------------------------------- preprocessing
def spm_matrix(p):
    x, y, z, a, b, c = p
    T = np.eye(4); T[:3, 3] = [x, y, z]
    Rx = np.array([[1, 0, 0], [0, np.cos(a), np.sin(a)], [0, -np.sin(a), np.cos(a)]])
    Ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
    Rz = np.array([[np.cos(c), np.sin(c), 0], [-np.sin(c), np.cos(c), 0], [0, 0, 1]])
    R = np.eye(4); R[:3, :3] = Rx @ Ry @ Rz
    return T @ R


def run_files(files, sub):
    """Single-volume images of sourcedata/, with their volume numbers."""
    n = sorted(f for f in files if f.startswith(f"sourcedata/{sub}/func/") and "_run-" in f)
    return n, np.array([int(re.search(r"run-(\d+)", f).group(1)) for f in n])


def header_affine(files, name):
    h = nib.Nifti1Header.from_fileobj(io.BytesIO(fetch(files, name, 348)), check=False)
    return h.get_sform()


def bold(files, sub):
    """Volumes x voxels (Fortran order) as float32, and the volume numbers they have in the run."""
    names, idx = run_files(files, sub)
    if sub == "sub-01":  # its merged file is cut short: read the single volumes
        with ThreadPoolExecutor(16) as ex:
            D = np.array(list(ex.map(lambda f: np.frombuffer(fetch(files, f)[352:], "<i4").astype(np.int16), names)))
        return D.astype(np.float32), idx
    g = gzip.GzipFile(fileobj=io.BytesIO(fetch(files, f"{sub}/func/{sub}_task-doubleauction_bold.nii.gz")))
    h = nib.Nifti1Header.from_fileobj(g, check=False)
    g.seek(int(h["vox_offset"]))
    n, nv = h.get_data_shape()[3], int(np.prod(SHAPE))
    assert n == len(idx) and h.get_data_dtype() == np.dtype("<i4")
    D = np.empty((n, nv), np.float32)
    for i in range(n):
        D[i] = np.frombuffer(g.read(nv * 4), "<i4")
    return D, idx


def slice_timing(D):
    """Shift each slice to TR/2 in the Fourier domain. Ascending interleaved, odd slices first (Data acquisition; the
    Siemens order for an odd number of slices)."""
    nz, n = SHAPE[2], len(D)
    order = np.r_[np.arange(0, nz, 2), np.arange(1, nz, 2)]
    t = np.empty(nz); t[order] = np.arange(nz) * TR / nz
    nf = fft.next_fast_len(n + 40, real=True); f = np.fft.rfftfreq(nf, TR)
    V = D.reshape(n, nz, -1)
    ramp = (np.arange(1, nf - n + 1, dtype=np.float32) / (nf - n + 1))[:, None]
    for z in range(nz):
        X = V[:, z]
        Y = fft.rfft(np.concatenate([X, X[-1] + (X[0] - X[-1]) * ramp]), axis=0)
        Y *= np.exp(2j * np.pi * f * (TR / 2 - t[z])).astype(np.complex64)[:, None]
        V[:, z] = fft.irfft(Y, nf, axis=0)[:n]
    return D


def field_map(files, sub, M1):
    """Field in Hz on the EPI grid, from the phase difference (+-4096 is +-pi)."""
    im = [nib.Nifti1Image.from_bytes(gzip.decompress(fetch(files, f"{sub}/fmap/{sub}_{k}.nii.gz"))) for k in ("magnitude1", "phasediff")]
    mag, ph = (np.asarray(i.dataobj, np.float32) for i in im)
    mk = ndi.binary_fill_holes(ndi.binary_opening(mag > mag.mean() * 0.8))
    u = unwrap_phase(np.ma.array(ph * np.pi / 4096, mask=~mk), rng=0).filled(0)
    u -= 2 * np.pi * np.round(np.median(u[mk]) / 2 / np.pi)
    w = ndi.gaussian_filter(mk * 1.0, 1)
    f = np.where(w > 0.1, ndi.gaussian_filter(u * mk, 1) / np.maximum(w, 0.1), 0) / (2 * np.pi * DTE)
    W = np.linalg.inv(im[0].affine) @ M1
    return ndi.affine_transform(f, W[:3, :3], W[:3, 3], output_shape=SHAPE, order=1)


@njit(fastmath=True)
def _jhist(A, ti, P, img, nb):
    nx, ny, nz = img.shape; H = np.zeros((nb, nb))
    for k in range(P.shape[0]):
        x = A[0, 0] * P[k, 0] + A[0, 1] * P[k, 1] + A[0, 2] * P[k, 2] + A[0, 3]
        y = A[1, 0] * P[k, 0] + A[1, 1] * P[k, 1] + A[1, 2] * P[k, 2] + A[1, 3]
        z = A[2, 0] * P[k, 0] + A[2, 1] * P[k, 1] + A[2, 2] * P[k, 2] + A[2, 3]
        if x < 0 or y < 0 or z < 0 or x >= nx - 1 or y >= ny - 1 or z >= nz - 1:
            continue
        i = int(x); j = int(y); l = int(z); a = x - i; b = y - j; c = z - l; v = 0.0
        for q in range(8):
            u, w, t = q & 1, (q >> 1) & 1, q >> 2
            v += img[i + u, j + w, l + t] * (a if u else 1 - a) * (b if w else 1 - b) * (c if t else 1 - c)
        q = min(int(v), nb - 2); f = v - q
        H[ti[k], q] += 1 - f; H[ti[k], q + 1] += f
    return H


def coregister(t1, A1, mean, Ae, seps=(4, 2), nb=64):
    """Rigid transform from T1 to EPI world coordinates by normalized mutual information, as SPM's spm_coreg."""
    def q(v):
        lo, hi = np.percentile(v[v > 0], [0.5, 99.5])
        return np.clip((v - lo) / (hi - lo), 0, 1) * (nb - 1.001)
    img = q(mean).astype(np.float32); vs = np.sqrt((A1[:3, :3] ** 2).sum(0))
    C0 = np.eye(4); C0[:3, 3] = (A1 @ np.r_[np.array(t1.shape) / 2, 1])[:3]
    mat = lambda p: C0 @ spm_matrix(np.r_[p[:3], np.radians(p[3:])]) @ np.linalg.inv(C0)
    p = np.zeros(6)
    for sep in seps:
        st = np.maximum(1, np.round(sep / vs)).astype(int)
        small = ndi.uniform_filter(t1, st)[::st[0], ::st[1], ::st[2]]
        g = np.argwhere(small > 0); val = q(small)[small > 0]
        P = (A1[:3, :3] @ (g * st).T + A1[:3, 3:]).T
        ti = val.astype(np.int64); iA = np.linalg.inv(Ae)

        def cost(p):
            H = ndi.gaussian_filter(_jhist(iA @ mat(p), ti, P, img, nb), 1.5) + 1e-12
            H /= H.sum(); a, b = H.sum(1), H.sum(0)
            return -((a * np.log(a)).sum() + (b * np.log(b)).sum()) / (H * np.log(H)).sum()
        r = optimize.minimize(cost, p, method="Powell", options=dict(xtol=0.01, ftol=1e-7, maxiter=20)); p = r.x
    return mat(p), p, -r.fun


@njit(fastmath=True)
def _cubic(C, A, P, out):
    """Cubic B-spline interpolation of coefficients C at A P; 0 outside the image."""
    nx, ny, nz = C.shape; w = np.empty((3, 4)); X = np.empty(3)
    for k in range(P.shape[0]):
        for d in range(3):
            X[d] = A[d, 0] * P[k, 0] + A[d, 1] * P[k, 1] + A[d, 2] * P[k, 2] + A[d, 3]
        if X[0] < 0 or X[1] < 0 or X[2] < 0 or X[0] > nx - 1 or X[1] > ny - 1 or X[2] > nz - 1:
            out[k] = 0.0; continue
        i, j, l = int(X[0]), int(X[1]), int(X[2])
        for d, b in ((0, i), (1, j), (2, l)):
            t = X[d] - b
            w[d, 0] = (1 - t) ** 3 / 6; w[d, 1] = (4 - 6 * t * t + 3 * t ** 3) / 6
            w[d, 2] = (1 + 3 * t + 3 * t * t - 3 * t ** 3) / 6; w[d, 3] = t ** 3 / 6
        v = 0.0
        for a in range(4):
            ia = abs(i - 1 + a); ia = ia if ia < nx else 2 * nx - 2 - ia
            for b in range(4):
                jb = abs(j - 1 + b); jb = jb if jb < ny else 2 * ny - 2 - jb; s = 0.0
                for c in range(4):
                    lc = abs(l - 1 + c); lc = lc if lc < nz else 2 * nz - 2 - lc
                    s += w[2, c] * C[ia, jb, lc]
                v += w[0, a] * w[1, b] * s
        out[k] = v


def preprocess(files, sub, brain, unwarp=True):
    """Smoothed MNI data (volumes x brain voxels), the implicit mask, motion parameters, volume numbers, a report."""
    names, idx = run_files(files, sub)
    M1 = header_affine(files, names[0])  # the merged file's own affine is wrong (notebook, finding)
    mp = np.loadtxt(io.BytesIO(fetch(files, f"sourcedata/{sub}/func/{sub}_movepars.tsv")))[idx - 1]
    D, idx = bold(files, sub)
    n = idx.max() - idx.min() + 1
    if n != len(idx):  # a missing volume is filled with the mean of its neighbours
        full = np.arange(idx.min(), idx.max() + 1)
        L = np.interp(full, idx, np.arange(len(idx))); lo, hi = np.floor(L).astype(int), np.ceil(L).astype(int)
        D = (D[lo] + D[hi]) / 2; mp = (mp[lo] + mp[hi]) / 2; idx = full
    D = slice_timing(D)
    # mean of the realigned volumes
    w2 = [np.linalg.inv(M1) @ np.linalg.inv(spm_matrix(p)) @ M1 for p in mp]
    mean = np.mean([ndi.affine_transform(D[i].reshape(SHAPE, order="F"), w2[i][:3, :3], w2[i][:3, 3], order=1) for i in range(0, len(D), 20)], 0)
    fm = field_map(files, sub, M1) if unwarp else np.zeros(SHAPE)
    g = np.mgrid[0:64, 0:64, 0:35].astype(float); g[1] += fm * READOUT
    t1 = nib.Nifti1Image.from_bytes(gzip.decompress(fetch(files, f"{sub}/anat/{sub}_T1w.nii.gz")))
    T, p, nm = coregister(np.asarray(t1.dataobj, np.float32), t1.affine, ndi.map_coordinates(mean, g, order=1), M1)
    y = next(f for f in files if f.startswith(f"sourcedata/{sub}/t1") and "/y_s" in f)
    y = np.asarray(nib.Nifti1Image.from_bytes(fetch(files, y)).dataobj, np.float32).squeeze()[::2, ::2, ::2]
    near = ndi.binary_dilation(brain, iterations=3)
    W = np.linalg.inv(M1) @ T
    r = (W[:3, :3] @ y[near].T.astype(float) + W[:3, 3:])  # voxel in the undistorted reference volume
    r[1] += ndi.map_coordinates(fm, r, order=1) * READOUT  # voxel in the acquired (distorted) reference volume
    P = r.T.copy(); sm = 8 / 3 / np.sqrt(8 * np.log(2))
    Y = np.empty((len(D), int(brain.sum())), np.float32); buf = np.empty(len(P), np.float32); vol = np.zeros(GSHAPE, np.float32)
    ok = np.ones(int(brain.sum()), bool)
    for i in range(len(D)):
        c = ndi.spline_filter(D[i].reshape(SHAPE, order="F"), order=3, output=np.float32, mode="mirror")
        _cubic(c, w2[i], P, buf); vol[near] = buf
        Y[i] = ndi.gaussian_filter(vol, sm, truncate=3)[brain]
        gl = D[i]; ok &= Y[i] > 0.8 * gl[gl > gl.mean() / 8].mean()  # SPM's implicit mask, 0.8 of the global mean
    Y *= 100 / Y[:, ok].mean()  # grand-mean scaling
    return Y, ok, mp, idx, dict(sub=sub, volumes=len(D), nmi=nm, shift=np.linalg.norm(p[:3]), rot=np.abs(p[3:]).max(), mask=int(ok.sum()))


# ---------------------------------------------------------------- first level
MT = 16  # SPM's microtime resolution
_u = np.arange(0, 32 + 1e-9, TR / MT)
HRF = stats.gamma.pdf(_u, 6) - stats.gamma.pdf(_u, 16) / 6
HRF /= HRF.sum()


def regressor(onsets, amp, first, n, dur=0.0):
    """Sticks (or boxcars) of the given heights on the canonical HRF, sampled at mid-volume."""
    dt = TR / MT; N = (first + n + 2) * MT; s = np.zeros(N)
    on = np.asarray(onsets, float); am = np.broadcast_to(amp, on.shape); du = np.broadcast_to(dur, on.shape)
    for o, a, d in zip(on, am, du):
        b = int(round(o / dt)); e = b + max(1, int(round(d / dt)))
        if 0 <= b < N:
            s[b:e] += a
    return np.convolve(s, HRF)[:N][(np.arange(first, first + n) * MT) + MT // 2]


def dct_basis(n, cut=128):
    k = int(2 * n * TR / cut + 1); t = np.arange(n)
    return np.column_stack([np.sqrt(2 / n) * np.cos(np.pi * (2 * t + 1) * j / (2 * n)) for j in range(1, k)])


def reml_ar1(Y, X):
    """Whitening matrix for SPM's AR(0.2) plus white-noise model, by ReML on the pooled covariance."""
    n = len(Y); Q0, _ = np.linalg.qr(X); R = Y - Q0 @ (Q0.T @ Y); sd = R.std(0); Z = Y[:, ::5] / sd[::5]
    C = (Z @ Z.T).astype(float) / Z.shape[1]
    k = np.arange(n); a = 0.2
    Q = [linalg.toeplitz(a ** k.astype(float)), linalg.toeplitz(np.where(k > 0, k * a ** np.maximum(k - 1.0, 0), 0))]
    h = np.array([1.0, 0.0])
    for _ in range(12):
        V = h[0] * Q[0] + h[1] * Q[1]; iV = np.linalg.inv(V); iVX = iV @ X
        P = iV - iVX @ np.linalg.solve(X.T @ iVX, iVX.T); PQ = [P @ q for q in Q]; PC = P @ C
        g = np.array([-0.5 * np.trace(q) + 0.5 * np.sum(q * PC.T) for q in PQ])
        H = np.array([[0.5 * np.sum(p * q.T) for q in PQ] for p in PQ]); d = np.linalg.solve(H, g); h = h + d
        if np.abs(d).max() < 1e-4:
            break
    V = h[0] * Q[0] + h[1] * Q[1]; V *= n / np.trace(V); w, U = np.linalg.eigh(V)
    return (U / np.sqrt(w)) @ U.T, h


class FirstLevel:
    """Whitened, filtered data of one subject; fits any design against it."""

    def __init__(self, Y, mp, first, X0):
        self.first, self.n = first, len(Y)
        m = mp - mp.mean(0); self.nuis = np.column_stack([m / m.std(0), np.ones(self.n)]); self.K = dct_basis(self.n)
        self.W, self.h = reml_ar1(Y, np.column_stack([self.reg(X0), self.nuis, self.K]))
        KW = self.W @ self.K; self.Q, _ = np.linalg.qr(KW)
        self.Y = (self.W.astype(np.float32) @ Y); self.Y -= self.Q.astype(np.float32) @ (self.Q.T.astype(np.float32) @ self.Y)

    def reg(self, X):
        return np.column_stack([regressor(*r, self.first, self.n) if len(r) == 2 else regressor(r[0], r[1], self.first, self.n, r[2]) for r in X.values()])

    def fit(self, X, rss=False):
        """X: name -> (onsets, heights[, durations]). Returns a table of betas by name, and the residual sum of squares."""
        A = self.W @ np.column_stack([self.reg(X), self.nuis]); A -= self.Q @ (self.Q.T @ A)
        s = np.sqrt((A ** 2).sum(0)); s[s < 1e-9] = 1
        b = (np.linalg.pinv(A / s, rcond=1e-8).astype(np.float32) @ self.Y) / s[:, None].astype(np.float32)
        out = {k: b[i] for i, k in enumerate(X)}
        return (out, ((self.Y - A.astype(np.float32) @ b) ** 2).sum(0)) if rss else out


# ---------------------------------------------------------------- group level
def ttest(B, cov=None):
    """Group t map of the subjects x voxels array B: mean, or slope on a covariate; residuals for the smoothness."""
    n = len(B); X = np.ones((n, 1)) if cov is None else np.column_stack([cov - cov.mean(), np.ones(n)])
    iX = np.linalg.pinv(X); b = iX @ B; R = B - X @ b; df = n - X.shape[1]; s2 = (R ** 2).sum(0) / df
    return b[0] / np.sqrt(s2 * (iX @ iX.T)[0, 0]), df, R / np.sqrt(s2 * df)


def resels(R, mask):
    """Resel counts R0..R3 of the mask, from the spatial derivatives of the standardized residuals (Worsley)."""
    V = np.zeros((len(R),) + mask.shape, np.float32); V[:, mask] = R
    L = np.zeros((3, 3) + mask.shape); ok = mask.copy(); G = []
    for a in range(3):
        G.append(np.roll(V, -1, a + 1) - V); ok &= np.roll(mask, -1, a)
    for a in range(3):
        for b in range(3):
            L[a, b] = (G[a] * G[b]).sum(0)
    lam = np.moveaxis(L[:, :, ok], 2, 0); rpv = np.sqrt(np.maximum(np.linalg.det(lam), 0) / (4 * np.log(2)) ** 3).mean()
    f = np.sqrt(4 * np.log(2) / lam[:, range(3), range(3)].mean(0)); f *= (1 / rpv / f.prod()) ** (1 / 3)
    m = mask.astype(int); s = lambda *ax: _faces(m, ax)
    P, E, F, Cc = m.sum(), [s(a) for a in range(3)], [s(0, 1), s(0, 2), s(1, 2)], s(0, 1, 2); r = 1 / f
    return np.array([P - sum(E) + sum(F) - Cc,
                     r[0] * (E[0] - F[0] - F[1] + Cc) + r[1] * (E[1] - F[0] - F[2] + Cc) + r[2] * (E[2] - F[1] - F[2] + Cc),
                     r[0] * r[1] * (F[0] - Cc) + r[0] * r[2] * (F[1] - Cc) + r[1] * r[2] * (F[2] - Cc), r.prod() * Cc]), f * 3


def _faces(m, ax):
    x = m
    for a in ax:
        x = x * np.roll(x, -1, a)
        ix = [slice(None)] * 3; ix[a] = -1; x[tuple(ix)] = 0
    return int(x.sum())


def fwe_threshold(R, mask, df, alpha=0.05):
    """T of voxelwise FWE alpha: the lower of the random-field and Bonferroni thresholds, as SPM."""
    r, fwhm = resels(R, mask); c = 4 * np.log(2)

    def p(t):
        a = (1 + t * t / df) ** (-(df - 1) / 2)
        g = np.exp(special.gammaln((df + 1) / 2) - special.gammaln(df / 2))
        e = [stats.t.sf(t, df), np.sqrt(c) / (2 * np.pi) * a, c / (2 * np.pi) ** 1.5 * g / np.sqrt(df / 2) * t * a,
             c ** 1.5 / (2 * np.pi) ** 2 * ((df - 1) / df * t * t - 1) * a]
        return float(np.dot(r, e))
    return min(optimize.brentq(lambda t: p(t) - alpha, 3, 60), stats.t.isf(alpha / mask.sum(), df)), fwhm


def clusters(t, mask, thr, lab, names, k=0):
    """Clusters above thr with at least k voxels (18-connectivity), and the atlas labels each has voxels in."""
    V = np.zeros(mask.shape); V[mask] = t; L, n = ndi.label(V > thr, ndi.generate_binary_structure(3, 2)); out = []
    for i in range(1, n + 1):
        w = np.argwhere(L == i)
        if len(w) < max(k, 1):
            continue
        v = V[tuple(w.T)]; pk = w[v.argmax()]; labs = lab[tuple(w.T)]; reg = {}
        for q in np.unique(labs):
            if q in names:
                j = labs == q; s = w[j][v[j].argmax()]
                reg[names[q]] = (int(j.sum()), float(v[j].max()), tuple((GRID[:3, :3] @ s + GRID[:3, 3]).astype(int).tolist()))
        out.append(dict(size=len(w), T=float(v.max()), peak=tuple((GRID[:3, :3] @ pk + GRID[:3, 3]).astype(int).tolist()), regions=reg))
    return sorted(out, key=lambda c: -c["T"])


# ---------------------------------------------------------------- designs (claims file, header G and P)
def variables(T, pb):
    """Per-trial model variables: PBV = 10 - PB, pseudo-RPE = r - PBV, DS by the RPE's sign (P1) or acceptance (P2),
    and the bid change to the next bid of the market (next bid made; NaN where the very next trial had none)."""
    V = T.copy(); V["pbv"] = 10 - pb; V["rpe"] = V.reward - V.pbv
    V["ds1"] = np.where(V.rpe >= 0, 1.0, -1.0); V["ds2"] = np.where(V.accepted == 1, 1.0, -1.0)
    V.loc[V.bid.isna(), ["ds1", "ds2"]] = np.nan
    g = V.groupby("market").bid
    V["adj_d"] = g.shift(-1) - V.bid
    V["adj_c"] = g.transform(lambda b: b.bfill().shift(-1)) - V.bid
    return V


def onsets(V, split_lost=False):
    w, l = V[V.bid.notna()], V[V.t_lot.notna()]
    X = {f"M_{m}": (V.t_market[V.market == m], 1.0) for m in MARKETS}
    X["L_won"] = (l.t_lot[l.won], 1.0)
    if split_lost:
        X.update({f"L_lost_{m}": (l.t_lot[~l.won & (l.market == m)], 1.0) for m in MARKETS})
    else:
        X["L_lost"] = (l.t_lot[~l.won], 1.0)
    X["CH"] = (V.t_scale[V.won], 1.0)
    X["ACC"], X["REJ"] = (w.t_out[w.accepted == 1], 1.0), (w.t_out[w.accepted == 0], 1.0)
    return X


def centred(v):
    v = np.asarray(v, float); m = np.nanmean(v)
    return np.nan_to_num(v - m)


def orth(b, a):
    """b, centred, with the centred a projected out (SPM's serial orthogonalization of modulators)."""
    a, b = centred(a), centred(b); q = a @ a
    return b - a * (a @ b) / q if q > 0 else b


def pbv_mods(V, z, per_market=False, market=True):
    """PBV at MARKET, LOTTERY and CHOICE (GLM analysis), z being the (mean, sd) of the z-score."""
    v = (V.pbv - z[0]) / z[1]; l = V.t_lot.notna(); X = {}
    if market and per_market:
        X.update({f"M_PBV_{m}": (V.t_market[V.market == m], centred(v[V.market == m])) for m in MARKETS})
    elif market:
        X["M_PBV"] = (V.t_market, centred(v))
    X["L_PBV"] = (V.t_lot[l], centred(v[l])); X["CH_PBV"] = (V.t_scale[V.won], centred(v[V.won]))
    return X


HAND = (-36, -21, 54)  # hand area of the left precentral gyrus, a standard choice (right-hand button presses)


def coords(mask):
    return np.argwhere(mask) @ GRID[:3, :3].T + GRID[:3, 3]


OCCIPITAL = ("OCP", "Calc", "LiG", "IOG", "OFuG")  # visual cortex, for the clock check


def clock_check(Y, brain, lab, names, mp, first, V, lags=np.arange(-2.5, 2.01, 0.25)):
    """Shift of the logged times (in volumes) that best fits visual cortex and the left hand area, for the run and its halves.

    Visual cortex: boxcars of the four screens (market 5 s, lottery 2 s, slider to confirming press, outcome 6 s). Hand area:
    a boxcar from the first button press to the confirming one. An offset between the log and the images, such as a volume
    that was dropped, would move both alike, and a clock that runs slow would move the second half against the first."""
    n = len(Y); L = lab[brain]; m = mp - mp.mean(0); N = np.column_stack([m / m.std(0), np.ones(n), dct_basis(n)]); out = {}
    occ = np.isin(L, [i for i, k in names.items() if any(c in k.split() for c in OCCIPITAL)])
    v = V[V.won & V.confirm.notna()]; on = v["first"].fillna(v.t_scale); l, o = V[V.t_lot.notna()], V[V.t_out.notna()]
    ev = {"visual": (occ, [(V.t_market, 5.0), (l.t_lot, 2.0), (v.t_scale, (v.confirm - v.t_scale).clip(lower=0.1)), (o.t_out, 6.0)]),
          "hand": (np.linalg.norm(coords(brain) - HAND, axis=1) <= 10, [(on, (v.confirm - on).clip(lower=0.1))])}
    for r, (sel, E) in ev.items():
        y = Y[:, sel].mean(1).astype(float); X = [np.column_stack([regressor(a + k * TR, 1.0, first, n, d) for a, d in E]) for k in lags]
        for h, s in (("run", slice(0, n)), ("half 1", slice(0, n // 2)), ("half 2", slice(n // 2, n))):
            q = np.linalg.qr(N[s])[0]; yy = y[s] - q @ (q.T @ y[s]); c = []
            for x in X:
                x = x[s] - q @ (q.T @ x[s]); b = np.linalg.lstsq(x, yy, rcond=None)[0]
                c.append(1 - ((yy - x @ b) ** 2).sum() / (yy @ yy) if len(b) > 1 or b[0] > 0 else 0.0)  # a hand response must be positive
            i = int(np.argmax(c)); out[f"{r}, {h}"] = float(lags[i]); out[f"{r}, {h}, R2"] = float(c[i])
    return out


def readout_test(files, sub, readouts=(-0.045, -0.030, -0.015, 0.0, 0.015, 0.030, 0.045), nvol=8):
    """Normalized mutual information of the T1 and the unwarped EPI for signed total readout times (the choice of READOUT)."""
    names, _ = run_files(files, sub); M1 = header_affine(files, names[0])
    mean = np.mean([np.frombuffer(fetch(files, f)[352:], "<i4").reshape(SHAPE, order="F") for f in names[:nvol]], 0).astype(np.float32)
    fm = field_map(files, sub, M1); g = np.mgrid[0:64, 0:64, 0:35].astype(float)
    t1 = nib.Nifti1Image.from_bytes(gzip.decompress(fetch(files, f"{sub}/anat/{sub}_T1w.nii.gz"))); a = np.asarray(t1.dataobj, np.float32)
    return sub, {t: coregister(a, t1.affine, ndi.map_coordinates(mean, [g[0], g[1] + fm * t, g[2]], order=1), M1, seps=(4,))[2] for t in readouts}


def analyse(fl, V, rep, variants=True):
    """All first-level models of one subject. V: update rule -> table of trials with the model variables.

    Heights are raw. A z-score with one mean and SD for all subjects (P3) then only rescales every subject alike, and
    a z-score within subject (P4) multiplies the subject's beta by the SD of its modulator, from the moments kept in `sd`.
    """
    V0 = V["M1"]; on = onsets(V0); sub = V0["sub"].iloc[0]; out, sd = {}, {}
    w0 = V0.bid.notna(); out_all = {"OUT": (V0.t_out[w0], 1.0)}
    diff = lambda b, p, q: b[p] - b[q]

    def markets(b, tag):
        for p, q in (("BC", "NC"), ("SC", "NC"), ("BC", "SC")):
            out[f"{tag}|{p}-{q}"] = diff(b, f"M_{p}", f"M_{q}")

    for M, v in V.items():
        w = v[v.bid.notna()]; to = w.t_out; z = (0.0, 1.0); pb = pbv_mods(v, z)
        sd[f"{M}|pbv_ch"] = moments(v.pbv[v.won]); sd[f"{M}|rpe"] = moments(w.rpe)
        rpe = {"RPE": (to, centred(w.rpe))}
        for P in ("ds1", "ds2"):
            sd[f"{M}|{P}"] = moments(w[P])
            X = {**on, **pb, **rpe}
            if P == "ds1":
                X["DS"] = (to, orth(w[P], w.rpe))
            b = fl.fit(X); markets(b, f"main|{M}|{P}")
            out[f"main|{M}|{P}|REJ-ACC"] = diff(b, "REJ", "ACC"); out[f"main|{M}|{P}|CH_PBV"] = b["CH_PBV"]
            # learning-signal models: outcome onset and the two modulators, serially orthogonalized (GLM analysis, par. 2)
            b = fl.fit({**out_all, "DS": (to, centred(w[P])), "ortRPE": (to, orth(w.rpe, w[P]))})
            out[f"learn|{M}|{P}|DS"], out[f"learn|{M}|{P}|ortRPE"] = b["DS"], b["ortRPE"]
            b = fl.fit({**out_all, "RPE": (to, centred(w.rpe)), "ortDS": (to, orth(w[P], w.rpe))})
            out[f"learn|{M}|{P}|RPE"], out[f"learn|{M}|{P}|ortDS"] = b["RPE"], b["ortDS"]
        # MARKET contrasts without PBV at MARKET, and with one PBV modulator per market
        markets(fl.fit({**on, **pbv_mods(v, z, market=False), **rpe, "DS": (to, orth(w.ds1, w.rpe))}), f"nopbv|{M}")
        markets(fl.fit({**on, **pbv_mods(v, z, per_market=True), **rpe, "DS": (to, orth(w.ds1, w.rpe))}), f"permarket|{M}")
        b = fl.fit({**onsets(v, True), **pb, **rpe, "DS": (to, orth(w.ds1, w.rpe))})
        for p, q in (("BC", "NC"), ("SC", "NC"), ("BC", "SC")):
            out[f"lost|{M}|{p}-{q}"] = diff(b, f"L_lost_{p}", f"L_lost_{q}")
        # model comparison: log evidence of a model with one modulator, up to a constant the models share
        rest = {k: x for k, x in {**on, **pb}.items() if k not in ("ACC", "REJ")}
        for full in (0, 1):
            for k in ("ds1", "ds2", "rpe"):
                _, r = fl.fit({**out_all, "Q": (to, centred(w[k])), **(rest if full else {})}, rss=True)
                out[f"lev|{M}|{k}|{full}"] = -0.5 * fl.n * np.log(r)
        # rejected against accepted outcomes with no modulator at OUTCOME, and with the modulators centred within each outcome
        out[f"noout|{M}|REJ-ACC"] = diff(fl.fit({**on, **pb}), "REJ", "ACC"); a, r = w[w.accepted == 1], w[w.accepted == 0]
        b = fl.fit({**on, **pb, "RPE_A": (a.t_out, centred(a.rpe)), "RPE_R": (r.t_out, centred(r.rpe)), "DS_A": (a.t_out, orth(a.ds1, a.rpe))})
        out[f"within|{M}|REJ-ACC"] = diff(b, "REJ", "ACC")
        # next bid change as modulator of the ACCEPTED and the REJECTED outcome
        for c in ("adj_c", "adj_d"):
            a, r = w[w.accepted == 1], w[w.accepted == 0]
            adj = {"ADJ_A": (a.t_out, centred(a[c])), "ADJ_R": (r.t_out, centred(r[c]))}
            b = fl.fit({**on, **pb, **adj}); out[f"adj|{M}|full|{c}|A"], out[f"adj|{M}|full|{c}|R"] = b["ADJ_A"], b["ADJ_R"]
            if M == "M1":
                b = fl.fit({"ACC": on["ACC"], "REJ": on["REJ"], **adj}); out[f"adj|-|small|{c}|A"], out[f"adj|-|small|{c}|R"] = b["ADJ_A"], b["ADJ_R"]
        if M == "M1" and variants:  # variants of the main model
            f = v["first"].fillna(v.t_scale)[v.won]
            b = fl.fit({**on, **pb, **rpe, "DS": (to, orth(w.ds1, w.rpe)), "CH": (f, 1.0), "CH_PBV": (f, pb["CH_PBV"][1])})
            out["press|M1|CH_PBV"] = b["CH_PBV"]
            d = {"M": 5.0, "L": 2.0, "C": (v.confirm - v.t_scale).clip(lower=0.1).fillna(5.0)[v.won], "A": 6.0, "R": 6.0, "D": 6.0}
            b = fl.fit({k: (*x, d[k[0]]) for k, x in {**on, **pb, **rpe, "DS": (to, orth(w.ds1, w.rpe))}.items()})
            markets(b, "box|M1"); out["box|M1|REJ-ACC"] = diff(b, "REJ", "ACC"); out["box|M1|CH_PBV"] = b["CH_PBV"]
            b = fl.fit({**on, **pb, "RPE": (to, w.rpe), "DS": (to, w.ds1), "M_PBV": (v.t_market, v.pbv),
                        "L_PBV": (pb["L_PBV"][0], v.pbv[v.t_lot.notna()]), "CH_PBV": (pb["CH_PBV"][0], v.pbv[v.won])})
            markets(b, "noorth|M1"); out["noorth|M1|REJ-ACC"] = diff(b, "REJ", "ACC"); out["noorth|M1|CH_PBV"] = b["CH_PBV"]
            b = fl.fit(on); out["simple|OUT"] = b["ACC"] + b["REJ"]; out["simple|CH"] = b["CH"]
    return sub, {k: np.asarray(v, np.float32) for k, v in out.items()}, fl.ok, sd, rep


def moments(x):
    x = np.asarray(x, float); return len(x), x.sum(), (x ** 2).sum(), x.std(ddof=1)


# ---------------------------------------------------------------- group summaries
P001 = 0.001
# Atlas labels standing in for the regions of interest the Methods name. ASSUMPTION: the paper gives no masks.
ROI = {"orbitofrontal": ["AOrG", "LOrG", "MOrG", "POrG"], "frontopolar": ["FRP"], "dlPFC": ["MFG"], "anterior cingulate": ["ACgG"],
       "medial prefrontal": ["MSFG", "MFC", "SMC"], "temporo-parietal junction": ["AnG", "SMG"], "posterior parietal": ["SPL"]}


def bms(d, tol=1e-6):
    """Exceedance probability of model 1 over model 2 from log-evidence differences d (random effects, as spm_BMS)."""
    a = np.ones(2); L = np.column_stack([d, np.zeros(len(d))])
    for _ in range(500):
        u = L + special.digamma(a) - special.digamma(a.sum()); g = np.exp(u - u.max(1, keepdims=True)); g /= g.sum(1, keepdims=True)
        n = 1 + g.sum(0); done = np.abs(n - a).max() < tol; a = n
        if done:
            break
    return float(1 - stats.beta.cdf(0.5, *a))


class Group:
    """Group maps of the list returned by analyse()."""

    def __init__(self, R, lab, names):
        self.R, self.lab, self.names = R, lab, names; brain = lab > 0
        self.ok = np.all([r[2] for r in R], 0); self.mask = np.zeros(GSHAPE, bool); self.mask[brain] = self.ok
        self.L = lab[self.mask]; self.xyz = coords(self.mask); self.subs = [r[0] for r in R]

    def B(self, key, sd=None, z="P3"):
        """Subjects x voxels. sd: modulator whose SD puts the betas in units of its z-score, over all trials (P3) or within subject (P4)."""
        b = np.array([r[1][key][self.ok] for r in self.R], float)
        if sd:
            n, s1, s2, s = np.array([r[3][sd] for r in self.R]).T
            b *= s[:, None] if z == "P4" else np.sqrt((s2.sum() - s1.sum() ** 2 / n.sum()) / (n.sum() - 1))
        return b

    def region(self, *codes, side=None):
        """Voxels (of the group mask) with one of the label codes, such as SPL or Putamen, on one or both sides."""
        ids = [i for i, n in self.names.items() if any(c in n.split() for c in codes) and (side is None or n.startswith(side))]
        return np.isin(self.L, ids)

    def test(self, key, sign=1, sd=None, z="P3", cov=None, fwe=False):
        """t map (threshold, clusters of any size). Threshold p < 0.001 one-sided uncorrected, or voxelwise FWE 0.05."""
        t, df, res = ttest(sign * self.B(key, sd, z), cov); u = fwe_threshold(res, self.mask, df)[0]
        thr = u if fwe else stats.t.isf(P001, df)
        return dict(t=t, df=df, fwe=u, thr=thr, C=clusters(t, self.mask, thr, self.lab, self.names))

    def row(self, T, regions):
        """For each (side, code): voxels of supra-threshold clusters in the label, under T1 (extent 10) and T2 (none), and the largest T there."""
        out = {}
        for side, code in regions:
            h = [(c["size"], *v) for c in T["C"] for n, v in c["regions"].items() if n.startswith(side) and code in n.split()]
            t1 = [x for x in h if x[0] >= 10]; m = self.region(code, side=side); i = np.flatnonzero(m)[T["t"][m].argmax()]
            out[f"{side[0]} {code}"] = f"{sum(x[1] for x in t1)}/{sum(x[1] for x in h)} vox, max {T['t'][i]:.2f} at {tuple(int(q) for q in self.xyz[i])}"
        return out


def release():
    """Give freed memory back to the system, so that four processes fit."""
    gc.collect()
    if hasattr(ctypes.CDLL(None), "malloc_trim"):
        ctypes.CDLL(None).malloc_trim(0)


def first_level(pre, V):
    Y, ok, mp, idx = pre[:4]; fl = FirstLevel(Y, mp, idx[0] - 1, onsets(V)); fl.ok = ok; return fl


def subject_maps(a):
    """One subject's maps: the full set with field-map unwarping; rule M1 without unwarping, as a check of the assumed
    readout time; and rule M1 with other values of alpha (keys of V that begin with +), with every onset
    one volume earlier ("-1 TR") and with the log's times taken as they are ("log clock")."""
    files, V, lab, names, sub = a; brain = lab > 0; t = time.time(); M1 = V["M1"]; more = {}
    pre = preprocess(files, sub, brain); release(); rep = dict(pre[4]); raw = V["log clock"]
    rep["lag"] = clock_check(pre[0], brain, lab, names, pre[2], pre[3][0] - 1, M1); rep["lag_raw"] = clock_check(pre[0], brain, lab, names, pre[2], pre[3][0] - 1, raw)
    mean = pre[0].mean(0); fl = first_level(pre, M1); rep["ar"] = round(float(fl.h[1] / fl.h[0]), 3)
    r = analyse(fl, {k: v for k, v in V.items() if k[0] == "M"}, rep); r[1]["mean"] = mean
    for k in V:
        if k[0] == "+":
            more[k] = analyse(fl, {"M1": V[k]}, {}, variants=False)
    early = M1.copy(); c = [x for x in M1 if x.startswith("t_")]; early[c] -= TR
    for k, v in (("-1 TR", early), ("log clock", raw)):
        del fl; release(); fl = first_level(pre, v); more[k] = analyse(fl, {"M1": v}, {}, variants=False)
    del pre, fl; release()
    pre = preprocess(files, sub, brain, unwarp=False); fl = first_level(pre, M1); rep0 = dict(pre[4]); del pre; release()
    q = analyse(fl, {"M1": M1}, rep0); del fl; release()
    r[4].update(seconds=round(time.time() - t), peak_GB=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 1))
    return r, q, more


def clock_only(a):
    """The clock check alone, for a subject the group analysis leaves out: with the log's times as they are, and in scanner time."""
    files, V, lab, names, sub = a; brain = lab > 0; pre = preprocess(files, sub, brain)
    r = [clock_check(pre[0], brain, lab, names, pre[2], pre[3][0] - 1, V[k]) for k in ("log clock", "M1")]; del pre; release()
    return r
