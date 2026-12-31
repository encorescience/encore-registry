"""Image processing for ds003764, compiled with numba so that 60 participants fit in one notebook.

The paper used SPM12 (MATLAB). Each step below follows the Methods, with an equivalent where SPM's own code cannot run:
- Realignment to the first volume, 6 mm FWHM smoothing (univariate only), canonical HRF without derivatives, 128 s
  high pass, AR(1), six movement parameters, run mean, a regressor per outlier scan (outside 3 SD of the run's global
  mean, or composite movement above 1 mm), gray-matter mask (Methods, Univariate activation analysis, paragraphs 1, 2).
- Coregistration maximizes normalized mutual information (SPM's cost). Normalization is an affine fit and a greedy
  diffeomorphic registration with local cross-correlation to the MNI152NLin2009cAsym template at 3 mm, in place of
  SPM's unified segmentation: a substituted method. Tissue classes come from a mixture model with template priors.
- Regressors: sound; correct feedback; incorrect feedback (Methods). Events have zero duration, as the events files
  give. Feedback after no response is open: a regressor of its own (main), or unmodelled (variant). Both are returned.
- Single trials: least-squares-single GLMs on realigned unsmoothed native images, t maps, with one regressor for the
  trial's sound and one for all other events (Methods, stRSA, paragraph 2, "LSS").
- Searchlight: the t maps of a sound averaged over the two blocks of a window, radius 3 voxels, 1 - Pearson, Spearman
  with the perceptual RDM, Fisher z. The averaging and the radius are those of the authors' code in the dataset,
  derivatives/stRSA_codes/stRSA_sl_LSS.m (O7a, O8a). Radius 3 is also the radius whose mean count is nearest the
  paper's 90 (O8b), which subject() checks against 8 and 10 as the squared radius. Two readings are returned beside it:
  all 80 trials of a window with the perceptual RDM repeated, same-sound pairs at distance 0 (O7b), and single blocks
  in place of windows (O6d).
- Assumptions: the gray-matter mask is P(GM) > 0.2. The scan-to-scan composite movement is the largest displacement of
  six points on the head's box (as the ART toolbox does). Global mean and SD are taken per run.
- Standard choices that cannot change a result: 16 bins per TR, sampling at bin 8 (SPM defaults), optimizer settings.
- Group grid: 3 mm, 53 x 63 x 46, the grid of the deposited maps (derivatives/Brain_maps). Native maps go there by
  trilinear interpolation, renormalized by the native mask, where the mask covers at least 0.3 of the weight.
No random numbers are used."""
import math, resource, time, warnings
from concurrent.futures import ThreadPoolExecutor
import nibabel as nib
import numpy as np
import pandas as pd
from numba import njit
from scipy import ndimage as ndi
from scipy.optimize import minimize
from scipy.stats import rankdata
from behaviour import perceptual_rdm
from ds003764 import aal2, fetch, template_image
warnings.filterwarnings("ignore", category=RuntimeWarning)

# ---------------------------------------------------------------- sampling
@njit(cache=True, fastmath=True)
def tri(v, c):
    """Trilinear samples of v at voxel coordinates c (N x 3); 0 outside."""
    X, Y, Z = v.shape; o = np.zeros(len(c), np.float32)
    for n in range(len(c)):
        x, y, z = c[n, 0], c[n, 1], c[n, 2]
        if x < 0 or y < 0 or z < 0 or x > X-1 or y > Y-1 or z > Z-1: continue
        i = min(int(x), X-2); j = min(int(y), Y-2); k = min(int(z), Z-2); a = x-i; b = y-j; d = z-k
        o[n] = ((v[i,j,k]*(1-d)+v[i,j,k+1]*d)*(1-b)+(v[i,j+1,k]*(1-d)+v[i,j+1,k+1]*d)*b)*(1-a) \
             + ((v[i+1,j,k]*(1-d)+v[i+1,j,k+1]*d)*(1-b)+(v[i+1,j+1,k]*(1-d)+v[i+1,j+1,k+1]*d)*b)*a
    return o

@njit(cache=True, fastmath=True)
def cub(v, M, shape, mask):
    """Cubic B-spline samples of prefiltered v on the masked voxels of a grid of `shape` mapped by the 4x4 matrix M."""
    X, Y, Z = v.shape; o = np.zeros(shape, np.float32); w = np.zeros((3, 4)); ix = np.zeros((3, 4), np.int64)
    for i in range(shape[0]):
        for j in range(shape[1]):
            for k in range(shape[2]):
                if not mask[i,j,k]: continue
                ok = True
                for a in range(3):
                    n = v.shape[a]; p = M[a,0]*i+M[a,1]*j+M[a,2]*k+M[a,3]
                    if p < -.5 or p > n-.5: ok = False; break
                    p = min(max(p, 0.), n-1.); f = int(p); t = p-f; u = 1-t
                    w[a,0] = u*u*u/6; w[a,1] = (4-6*t*t+3*t*t*t)/6; w[a,2] = (4-6*u*u+3*u*u*u)/6; w[a,3] = t*t*t/6
                    for q in range(4):
                        h = f+q-1
                        if h < 0: h = -h
                        if h > n-1: h = 2*(n-1)-h
                        ix[a,q] = h
                if not ok: continue
                s = 0.
                for a in range(4):
                    for b in range(4):
                        wab = w[0,a]*w[1,b]; e = 0.
                        for c in range(4): e += w[2,c]*v[ix[0,a], ix[1,b], ix[2,c]]
                        s += wab*e
                o[i,j,k] = s
    return o

@njit(cache=True, fastmath=True)
def prefilter(v):
    """Cubic B-spline coefficients of v (mirror boundaries)."""
    z = math.sqrt(3.)-2; o = (v*np.float32(216.)).astype(np.float32)
    for ax in range(3):
        n = o.shape[ax]; a = o if ax == 0 else (o.transpose(1, 0, 2) if ax == 1 else o.transpose(2, 0, 1)); f = np.float32(z)
        s = np.zeros(a.shape[1:], np.float32); w = 1.
        for k in range(min(n, 14)):
            for i in range(a.shape[1]):
                for j in range(a.shape[2]): s[i, j] += w*a[k, i, j]
            w *= z
        for i in range(a.shape[1]):
            for j in range(a.shape[2]): a[0, i, j] = s[i, j]
        for k in range(1, n):
            for i in range(a.shape[1]):
                for j in range(a.shape[2]): a[k, i, j] += f*a[k-1, i, j]
        g = np.float32(z/(z*z-1))
        for i in range(a.shape[1]):
            for j in range(a.shape[2]): a[n-1, i, j] = g*(a[n-1, i, j]+f*a[n-2, i, j])
        for k in range(n-2, -1, -1):
            for i in range(a.shape[1]):
                for j in range(a.shape[2]): a[k, i, j] = f*(a[k+1, i, j]-a[k, i, j])
    return o
@njit(cache=True, fastmath=True)
def fir(v, W, edge):
    """Separable symmetric filter; W[axis] the taps. edge: repeat the border (True) or zeros (False)."""
    o = v; X, Y, Z = v.shape; R = W.shape[1]//2
    for ax in range(3):
        w = W[ax]; t = np.zeros(v.shape, np.float32); n = v.shape[ax]
        for i in range(X):
            for j in range(Y):
                T = t[i, j]
                for q in range(2*R+1):
                    f = w[q]
                    if ax < 2:
                        a = (i if ax == 0 else j)+q-R
                        if a < 0 or a > n-1:
                            if not edge: continue
                            a = min(max(a, 0), n-1)
                        O = o[a, j] if ax == 0 else o[i, a]
                        for k in range(Z): T[k] += f*O[k]
                    else:
                        O = o[i, j]; h = q-R
                        for k in range(max(0, -h), min(Z, Z-h)): T[k] += f*O[k+h]
                        if edge:
                            for k in range(0, max(0, -h)): T[k] += f*O[0]
                            for k in range(min(Z, Z-h), Z): T[k] += f*O[Z-1]
        o = t
    return o
def smooth(v, sg, R=3):
    """Gaussian smoothing, sg in voxels per axis, kernel cut at R voxels."""
    W = np.exp(-.5*(np.arange(-R, R+1)[None]/np.maximum(np.broadcast_to(sg, 3), 1e-3)[:, None])**2).astype(np.float32); return fir(np.ascontiguousarray(v, np.float32), W/W.sum(1, keepdims=True), True)

def grid(shape, aff):
    g = np.indices(shape).reshape(3, -1).T.astype(np.float64)
    return g @ aff[:3,:3].T + aff[:3,3]
def ap(M, x): return x @ M[:3,:3].T + M[:3,3]
def rigid(p):
    cx, cy, cz = np.cos(p[3:6]); sx, sy, sz = np.sin(p[3:6]); M = np.eye(4)
    M[:3,:3] = np.array([[1,0,0],[0,cx,sx],[0,-sx,cx]]) @ np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]]) @ np.array([[cz,sz,0],[-sz,cz,0],[0,0,1]])
    M[:3,3] = p[:3]; return M
def params(M):
    ry = math.asin(np.clip(M[0,2], -1, 1)); c = math.cos(ry)
    return np.array([*M[:3,3], math.atan2(M[1,2]/c, M[2,2]/c), ry, math.atan2(M[0,1]/c, M[0,0]/c)])

# ---------------------------------------------------------------- realignment
def realign(runs, affs):
    """Rigid registration of every volume to the first (least squares, Gauss-Newton, 5 mm smoothing).
    Returns world-to-world matrices R[run][t]: reference world -> volume world."""
    fw = lambda v, a: smooth(v.astype(np.float32), 5/2.3548/np.linalg.norm(a[:3,:3], axis=0))
    ref = fw(runs[0][..., 0], affs[0]); gr = np.stack(np.gradient(ref), -1) @ np.linalg.inv(affs[0][:3,:3])
    m = ref > .8*ref.mean(); chk = np.indices(ref.shape).sum(0) % 3 == 0; m &= chk; m[:2]=m[-2:]=0; m[:,:2]=m[:,-2:]=0; m[:,:,:1]=m[:,:,-1:]=0
    vox = np.argwhere(m).astype(float); x = ap(affs[0], vox); g = gr[m]; r0 = ref[m].astype(float)
    J = np.c_[g, *[(g * np.cross(np.eye(3)[a], x)).sum(1) for a in range(3)], r0]
    H = np.linalg.pinv(J.T @ J) @ J.T; out = []
    for run, a in zip(runs, affs):
        ia = np.linalg.inv(a); R = np.eye(4) if not out else out[-1][-1].copy(); L = []
        for t in range(run.shape[3]):
            v = fw(run[..., t], a); s = 1.
            for it in range(12):
                d = H @ (tri(v, ap(ia @ R, x)) - s*r0); s += d[6]
                w = d[3:6]; D = np.eye(4); D[:3,:3] += np.array([[0,-w[2],w[1]],[w[2],0,-w[0]],[-w[1],w[0],0]])
                U, _, V = np.linalg.svd(D[:3,:3]); D[:3,:3] = U @ V; D[:3,3] = d[:3]; R = R @ np.linalg.inv(D)
                if np.abs(d[:3]).max() < .003 and np.abs(w).max() < 5e-5: break
            L.append(R.copy())
        out.append(L)
    return out

# ---------------------------------------------------------------- coregistration (normalized mutual information)
@njit(cache=True, fastmath=True)
def jh(a, b, n):
    h = np.zeros((n, n))
    for i in range(len(a)):
        u = b[i]
        if u <= 0: continue
        k = int(u); f = u-k
        h[a[i], min(k, n-1)] += 1-f; h[a[i], min(k+1, n-1)] += f
    return h
def prep_epi(m):
    """Equalize the slices (the interleaved acquisition leaves bands), divide by a smooth bias field, drop the background."""
    e = m.copy(); med = np.array([np.median(e[..., k][e[..., k] > .3*np.percentile(e[..., k], 98)]) for k in range(e.shape[2])])
    e *= (ndi.gaussian_filter1d(med, 2.)/med)[None, None, :]; b = e > .3*np.percentile(e, 98)
    f = ndi.gaussian_filter(np.where(b, e, 0), 6)/np.maximum(ndi.gaussian_filter(b.astype(float), 6), .05)
    return np.where(ndi.binary_dilation(b, iterations=2), e/np.maximum(f, .2*f[b].mean()), 0).astype(np.float32)
def coreg(epi, ae, t1b, aT, zscale=False):
    """Rigid EPI world -> T1 world that maximizes normalized mutual information (the cost of SPM's coregister)
    with the skull-stripped T1. Three starts. With zscale, the slice spacing is fitted too (a check of the header)."""
    n = 40; e = ndi.gaussian_filter(prep_epi(epi), .5); t = np.clip(t1b/np.percentile(t1b[t1b > 0], 99), 0, 1)*(n-1.01); t = ndi.gaussian_filter(t, 1.2).astype(np.float32)
    ii = np.argwhere(ndi.binary_dilation(e > 0, iterations=2)); q = (np.clip(e[tuple(ii.T)]/np.percentile(e, 99.5), 0, 1)*(n-1)).astype(np.int64); cv = ii.mean(0); it = np.linalg.inv(aT); c = ap(ae, cv[None])[0]
    def X(z): a = ae.copy(); a[:3, 2] *= z; return (ii-cv) @ a[:3,:3].T
    x0 = X(1.)
    def f(p, k):
        M = rigid(np.r_[p[:3], np.asarray(p[3:6])*math.pi/180]); x = x0[::k] if len(p) < 7 else X(p[6])[::k]; s = tri(t, ap(it, x @ M[:3,:3].T + c + M[:3,3]))
        h = ndi.gaussian_filter(jh(q[::k], s.astype(float)+1e-6, n), 1.); h /= h.sum(); z = h[h > 0]; a = h.sum(0); b = h.sum(1); a = a[a > 0]; b = b[b > 0]
        return (a @ np.log(a) + b @ np.log(b))/-(z @ np.log(z)) + 1e-5*(np.asarray(p[3:6])**2).sum()
    def nm(p0, step, k):
        S = np.vstack([p0]+[np.asarray(p0, float)+np.eye(len(p0))[i]*step[i] for i in range(len(p0))]); return minimize(f, p0, args=(k,), method="Nelder-Mead", options=dict(initial_simplex=S, xatol=.02, fatol=1e-6, maxfev=400))
    R = [nm([0, 0, z, 0, 0, 0], [5, 5, 6, 4, 4, 4], 4) for z in (-12, 0, 12)]; r = nm(min(R, key=lambda r: r.fun).x, [2]*6, 1)
    zs = nm([*r.x, 1.1], [2, 2, 4, 2, 2, 2, .08], 1).x[6] if zscale else np.nan
    M = rigid(np.r_[r.x[:3], r.x[3:6]*math.pi/180]); T = np.eye(4); T[:3,:3] = M[:3,:3]; T[:3,3] = c + M[:3,3] - M[:3,:3] @ c
    return T, -r.fun, r.x, zs

# ---------------------------------------------------------------- normalization
def affine_fit(F, aff_f, w, T, aff_t):
    """12-parameter affine template world -> T1 world, Gauss-Newton on smoothed images."""
    T = ndi.gaussian_filter(T, .8, truncate=2.5)[::2, ::2, ::2]; aff_t = aff_t.copy(); aff_t[:3,:3] *= 2
    it = np.linalg.inv(aff_t); A = np.eye(4); g = grid(F.shape, aff_f)
    com = lambda v, a: ap(a, np.array(ndi.center_of_mass(v > v.mean()))[None])[0]
    top = lambda v, a: ap(a, np.argwhere(v > v.mean()*1.2).astype(float))
    A[:3,3] = com(T, aff_t) - com(F, aff_f); A[2,3] = np.percentile(top(T, aff_t)[:,2], 99.9) - np.percentile(top(F, aff_f)[:,2], 99.9)
    for fw, st, n in ((12, 4, 40), (8, 3, 40), (5, 2, 30)):
        vs = np.linalg.norm(aff_f[:3,:3], axis=0); f = ndi.gaussian_filter(F, fw/2.3548/vs); t = ndi.gaussian_filter(T, fw/2.3548/np.linalg.norm(aff_t[:3,:3], axis=0))
        gt = [d.astype(np.float32) for d in np.gradient(t)]; m = np.zeros(F.shape, bool); m[::st, ::st, ::st] = 1; m = (m & (w > .05)).ravel(); x = g[m]; r0 = f.ravel()[m]; ww = np.sqrt(w.ravel()[m]); s = None; e0 = 1e99
        for k in range(n):
            c = ap(it @ A, x); v = tri(t, c); G = np.stack([tri(d, c) for d in gt], 1) @ it[:3,:3]
            if s is None: s = (r0 @ v)/(v @ v)
            J = np.c_[(s*G[:, :, None]*np.c_[x, np.ones(len(x))][:, None, :]).reshape(len(x), 12), v]*ww[:, None]
            r = (r0 - s*v)*ww; e = r @ r; H = J.T @ J; d = np.linalg.solve(H + 1e-3*np.diag(np.diag(H)), J.T @ r)
            A[:3] += d[:12].reshape(3, 4); s += d[12]
            if abs(e0-e) < 1e-6*e: break
            e0 = e
    return A
_B = np.full((3, 5), .2, np.float32)
def box(v): return fir(np.ascontiguousarray(v, np.float32), _B, False)
def diffeo(F, aff_f, w, T, aff_t, A, levels=((2, 45), (1, 30)), sig_u=2.0, sig_t=.8):
    """Greedy diffeomorphic registration (local cross-correlation force, compositive updates).
    Returns the displacement u (mm, template space, on the grid of F): template x -> T1 at A(x+u)."""
    it = np.linalg.inv(aff_t) @ A; u = None
    for st, n in levels:
        f = (ndi.gaussian_filter(F, .5*st)[::st, ::st, ::st] if st > 1 else F).astype(np.float32); af = aff_f.copy(); af[:3,:3] = af[:3,:3]*st
        sh = f.shape; g = grid(sh, af); inv = np.linalg.inv(af); vs = np.abs(np.diag(af)[:3]); sg = np.sign(np.diag(af)[:3]); Tm = tri(ndi.gaussian_filter(T, .4*st*3/np.linalg.norm(aff_t[:3,:3], axis=0)).astype(np.float32), ap(it, g)).reshape(sh)
        ww = w[::st, ::st, ::st]
        u = np.zeros(sh+(3,), np.float32) if u is None else np.stack([tri(ndi.gaussian_filter(u[..., a], .5), ap(inv0, g)).reshape(sh) for a in range(3)], -1)
        mf = box(f); vf = box(f*f)-mf*mf
        for k in range(n):
            m = tri(Tm, ap(inv, g+u.reshape(-1, 3))).reshape(sh); mm = box(m); vm = box(m*m)-mm*mm; c = box(f*m)-mf*mm; e = 1e-3*float(vf.mean())*float(vm.mean())+1e-12
            dn = vf*vm+e; frc = 2*c/dn*((f-mf) - c/(vm+1e-6)*(m-mm)); d = np.stack([np.gradient(m, axis=a)/vs[a]*sg[a] for a in range(3)], -1)
            v = np.stack([smooth(frc*d[..., a]*ww, sig_u, 6) for a in range(3)], -1); mx = np.sqrt((v**2).sum(-1)).max(); v *= .35*vs[0]/(mx+1e-12)*(1 if k < .7*n else .5)
            y = g+v.reshape(-1, 3); cy = ap(inv, y); u = np.stack([tri(u[..., a], cy) for a in range(3)], -1).reshape(sh+(3,)) + v
            u = np.stack([smooth(u[..., a], sig_t*.6, 2) for a in range(3)], -1)
        inv0 = inv
    return u
def invert(u, aff, x, n=15):
    """y with y + u(y) = x, by fixed-point iteration."""
    i = np.linalg.inv(aff); y = x.copy()
    for _ in range(n): c = ap(i, y); y = x - np.stack([tri(u[..., a], c) for a in range(3)], 1)
    return y
gf = lambda a: ndi.gaussian_filter(a, 9, truncate=2.)
def segment(t, P):
    """GM, WM, CSF posteriors in template space: Gaussian mixture with the template's tissue priors and a smooth bias field."""
    b = P.sum(0) > .3; X = np.where(b, t, 0).astype(np.float32); pr = P[:, b]/P[:, b].sum(0); B = np.ones(t.shape, np.float32); post = pr.copy()
    for it in range(11):
        y = X[b]/B[b]; mu = (post*y).sum(1)/post.sum(1); sd = np.sqrt((post*(y-mu[:, None])**2).sum(1)/post.sum(1))
        L = pr*np.exp(-.5*((y-mu[:, None])/sd[:, None])**2)/sd[:, None]; post = (L+1e-12)/(L+1e-12).sum(0)
        if it in (3, 6, 9):
            e = np.zeros(t.shape, np.float32); e[b] = (post*mu[:, None]).sum(0); q = np.zeros_like(e); q[b] = 1/sd.mean()**2
            B = gf(X*e)/np.maximum(gf(e*e*b), 1e-6); B = np.clip(B, .3, 3); B[~b] = 1
    o = np.zeros_like(P); o[:, b] = post*np.minimum(P[:, b].sum(0), 1); return o, mu, X/B

# ---------------------------------------------------------------- first level
def hrf(dt):
    from scipy.stats import gamma
    t = np.arange(0, 32+dt/2, dt); h = gamma.pdf(t, 6)-gamma.pdf(t, 16)/6; return h/h.sum()
TR, NT = 2.5, 145
_h = hrf(TR/16)
def reg(on):
    """Canonical-HRF regressor of zero-duration events (SPM defaults: 16 bins per TR, sampled at bin 8)."""
    u = np.zeros(NT*16+16); np.add.at(u, np.clip(np.round(np.asarray(on)/(TR/16)).astype(int), 0, len(u)-1), 1.); return np.convolve(u, _h)[:NT*16][7::16]
def dct(n=NT, cut=128): k = int(2*n*TR/cut+1); t = np.arange(n); return np.stack([np.cos(math.pi*(2*t+1)*j/(2*n)) for j in range(1, k)], 1)
def nuis(mot, out):
    m = mot-mot.mean(0); m = m/(np.abs(m).max(0)+1e-9); O = np.zeros((NT, int(out.sum()))); O[np.flatnonzero(out), np.arange(O.shape[1])] = 1
    return np.c_[np.ones(NT), m, dct(), O]
def whiten(Y, X):
    """AR(1) coefficient pooled over voxels from OLS residuals, then prewhitening (Y time x voxels)."""
    r = Y - X @ (np.linalg.pinv(X) @ Y); rho = float((r[1:]*r[:-1]).sum()/(r*r).sum())
    f = lambda a: np.concatenate([a[:1]*math.sqrt(1-rho**2), a[1:]-rho*a[:-1]]); return f, rho
def lss(Y, on_s, on_all, N):
    """Least-squares-single t maps. One regressor for the trial's sound, one for all other events."""
    A = np.stack([reg([o]) for o in on_s], 1).astype(np.float32); T = reg(on_all).astype(np.float32); f, rho = whiten(Y, np.c_[reg(on_s), T, N].astype(np.float32))
    Y = f(Y); A = f(A); T = f(T); N = f(N.astype(np.float32)); Q, _ = np.linalg.qr(N); P = lambda a: a - Q @ (Q.T @ a)
    Y = P(Y); A = P(A).astype(np.float32); B = P(T)[:, None]-A; df = NT-np.linalg.matrix_rank(N)-2
    ay = A.T @ Y; by = B.T @ Y; aa = (A*A).sum(0); bb = (B*B).sum(0); ab = (A*B).sum(0); yy = (Y*Y).sum(0); D = aa*bb-ab**2
    b1 = (bb[:, None]*ay-ab[:, None]*by)/D[:, None]; b2 = (aa[:, None]*by-ab[:, None]*ay)/D[:, None]; s2 = (yy-b1*ay-b2*by)/df
    return (b1/np.sqrt(s2*(bb/D)[:, None])).astype(np.float32), rho

# ---------------------------------------------------------------- searchlight
@njit(cache=True, fastmath=True)
def order(d, lo, hi):
    """Indices that sort d (bucket sort, then insertion)."""
    L = len(d); nb = 2048; f = (nb-1)/max(hi-lo, 1e-12); cnt = np.zeros(nb+1, np.int64); b = np.empty(L, np.int64); o = np.empty(L, np.int64)
    for k in range(L): b[k] = int((d[k]-lo)*f); cnt[b[k]+1] += 1
    for k in range(nb): cnt[k+1] += cnt[k]
    for k in range(L): o[cnt[b[k]]] = k; cnt[b[k]] += 1
    for k in range(1, L):
        x = o[k]; j = k-1
        while j >= 0 and d[o[j]] > d[x]: o[j+1] = o[j]; j -= 1
        o[j+1] = x
    return o
@njit(cache=True, fastmath=True)
def rdm_fit(P, M):
    """P voxels x 40 patterns; M models x 780 (ranks, centred, unit norm). Spearman of 1 - Pearson with each model."""
    v, n = P.shape; m = np.zeros(n, np.float32)
    for q in range(v):
        for i in range(n): m[i] += P[q, i]
    for q in range(v):
        for i in range(n): P[q, i] -= m[i]/v
    C = np.dot(P.T, P); d = np.empty(n*(n-1)//2, np.float32); k = 0; lo = 1e9; hi = -1e9
    for i in range(n): m[i] = 1/math.sqrt(C[i, i]+1e-20)
    for i in range(n):
        for j in range(i+1, n):
            x = 1-C[i, j]*m[i]*m[j]; d[k] = x; k += 1; lo = min(lo, x); hi = max(hi, x)
    o = order(d, lo, hi); L = len(d); mu = (L-1)/2; sd = math.sqrt(L*(L*L-1)/12.); r = np.zeros(len(M))
    for q in range(len(M)):
        s = 0.
        for k in range(L): s += (k-mu)*M[q, o[k]]
        r[q] = s/sd
    return r
@njit(cache=True, fastmath=True)
def searchlight(T, idx, ijk, off, M):
    """T voxels x windows x 40; idx volume of voxel numbers (-1 outside); returns windows x models x voxels Fisher z and sphere sizes."""
    V, W, n = T.shape; out = np.zeros((W, len(M), V), np.float32); size = np.zeros(V, np.int64); nb = np.empty(len(off), np.int64); X, Y, Z = idx.shape
    for c in range(V):
        k = 0
        for o in range(len(off)):
            i = ijk[c, 0]+off[o, 0]; j = ijk[c, 1]+off[o, 1]; q = ijk[c, 2]+off[o, 2]
            if i >= 0 and j >= 0 and q >= 0 and i < X and j < Y and q < Z and idx[i, j, q] >= 0: nb[k] = idx[i, j, q]; k += 1
        size[c] = k
        if k < 3: continue
        for w in range(W):
            P = np.empty((k, n), np.float32)
            for q in range(k):
                for i in range(n): P[q, i] = T[nb[q], w, i]
            out[w, :, c] = np.arctanh(rdm_fit(P, M))
    return out, size
def ball(r): q = np.arange(-int(r), int(r)+1); g = np.stack(np.meshgrid(q, q, q, indexing="ij"), -1).reshape(-1, 3); return g[(g**2).sum(1) <= r*r+1e-9]
def ball_volume(q): g = np.indices((7, 7, 7))-3; return ((g**2).sum(0) <= q).astype(int)
def nconv(v, m, c, thr=.5):
    """Trilinear samples of a masked map, renormalized by the mask; NaN where the mask covers less than thr."""
    w = tri(m, c); s = tri(v, c)
    with np.errstate(all="ignore"): return np.where(w >= thr, s/w, np.nan).astype(np.float32)

# ---------------------------------------------------------------- one participant
GSH=(53,63,46); GA=np.array([[-3,0,0,78],[0,3,0,-112],[0,0,3,-50],[0,0,0,1.]]); GX3=grid(GSH,GA)
SH3=(65,77,65); A3=np.diag([3,3,3,1.]); A3[:3,3]=[-96,-132,-78]; G3=grid(SH3,A3)
def template():
    with ThreadPoolExecutor(5) as ex: F,g,w,c,bm=ex.map(template_image,["T1w","label-GM_probseg","label-WM_probseg","label-CSF_probseg","desc-brain_mask"])
    f=lambda i: np.asarray(i.dataobj,dtype="f4"); a=F.affine; r=lambda v: tri(ndi.gaussian_filter(v,.6).astype("f4"),ap(np.linalg.inv(a),G3)).reshape(SH3)
    B3=r(f(bm)); return dict(a=a,P=np.stack([f(g),f(w),f(c)]),F3=r(f(F)),B3=B3,W=(ndi.gaussian_filter(np.clip(ndi.grey_dilation(B3,size=3),0,1),.7)+.02).astype("f4"),sh=F.shape, bm=tri(f(bm),ap(np.linalg.inv(a),GX3)))
def composite(R,rel):
    """ART's composite movement: the largest displacement of six points on the head's bounding box."""
    pts=np.array([[70,0,0],[-70,0,0],[0,70,0],[0,-110,0],[0,0,75],[0,0,-45.]]); q=np.array([ap(M,pts) for M in R])
    d=q-q[0] if rel else np.diff(q,axis=0,prepend=q[:1]); return np.sqrt((d**2).sum(-1)).max(1)
def subject(s, links, ev, rdm, tp, gmthr=.2, zs=False):
    """All of one participant's imaging, from the raw files to maps on the group grid. links: (url, md5) of six runs
    and T1; ev: the events of the six runs; rdm: ranked perceptual RDMs (log, raw); tp: template() with atlas and regions."""
    t0 = time.time()
    with ThreadPoolExecutor(4) as ex: im=[nib.Nifti1Image.from_bytes(b) for b in ex.map(lambda l: fetch(*l),links)]
    T=np.asarray(im[6].dataobj,dtype="f4"); aT=im[6].affine; A=affine_fit(tp["F3"],A3,tp["W"],T,aT); u=diffeo(tp["F3"],A3,tp["W"],T,aT,A)
    us=lambda x: x+np.stack([tri(u[...,a],ap(np.linalg.inv(A3),x)) for a in range(3)],1)
    B=tp["B3"]>.5; n3=tri(ndi.gaussian_filter(T,1.2),ap(np.linalg.inv(aT)@A,us(G3))).reshape(SH3); q0=np.corrcoef(n3[B],tp["F3"][B])[0,1]
    g2=grid(tp["sh"],tp["a"]); t2=tri(T,ap(np.linalg.inv(aT)@A,us(g2))).reshape(tp["sh"]); post,mu,t2=segment(t2,tp["P"])
    # agreement with the template, from intensity alone (no tissue prior): gray and white matter cut midway between the class means
    b2=tp["P"].sum(0)>.5; cut=(mu[2]+mu[0])/2,(mu[0]+mu[1])/2; dice=lambda a,b: float(2*(a&b).sum()/(a.sum()+b.sum()))
    dg,dw=dice(b2&(t2>cut[0])&(t2<cut[1]),b2&(tp["P"][0]>.5)),dice(b2&(t2>=cut[1]),b2&(tp["P"][1]>.5))
    affs=[i.affine for i in im[:6]]; ae=affs[0]; runs=[np.asarray(i.dataobj) for i in im[:6]]; R=realign(runs,affs)
    a1=aT.copy(); a1[:3,:3]*=2; T2=ndi.gaussian_filter(T,.8,truncate=2.5)[::2,::2,::2]; Tb=T2*(tri(tp["B3"],ap(np.linalg.inv(A3),invert(u,A3,ap(np.linalg.inv(A),grid(T2.shape,a1))))).reshape(T2.shape)>.4)
    C,nmi,cx,zfit=coreg(runs[0][...,::8].mean(3).astype("f4"),ae,Tb,a1,zscale=zs)
    # template position of every EPI voxel, and EPI voxel of every group voxel
    xe=grid(runs[0].shape[:3],ae); y=invert(u,A3,ap(np.linalg.inv(A)@C,xe)); ia=np.linalg.inv(tp["a"])
    gm=tri(ndi.gaussian_filter(post[0],3.5/2.3548/2),ap(ia,y)).reshape(runs[0].shape[:3]); br=tri(ndi.gaussian_filter(tp["P"].sum(0),.7),ap(ia,y)).reshape(gm.shape)>.5
    c3=ap(np.linalg.inv(ae)@np.linalg.inv(C)@A,us(GX3))
    # normalized mean EPI, and its own brain mask (intensity) against the template's inside the EPI's field of view
    me=np.mean([r[...,::8].mean(3) for r in runs[:1]],0).astype("f4"); em=ndi.binary_fill_holes(ndi.binary_opening(prep_epi(me)>.3)); view=tri(np.ones(me.shape,"f4"),c3)>.5
    de=dice((tri(em.astype("f4"),c3)>.5)&view,(tp["bm"]>.5)&view); look=[tri(me,c3).reshape(GSH),tri(ndi.gaussian_filter(T,1.),ap(np.linalg.inv(aT)@A,us(GX3))).reshape(GSH)]
    sh=gm.shape; fw=6/2.3548/np.linalg.norm(ae[:3,:3],axis=0); dil=ndi.binary_dilation(br,iterations=4); Ys=[];Yu=[];gl=[]; ref=None
    nb=int(br.sum()); mn=np.full(nb,1e9,"f4"); av=np.zeros(nb)
    for r,(d,a) in enumerate(zip(runs,affs)):
        us_=np.empty((NT,nb),"f4"); un=np.empty((NT,nb),"f4"); ia_=np.linalg.inv(a)
        for k in range(NT):
            v=cub(prefilter(np.ascontiguousarray(d[...,k],np.float32)),ia_@R[r][k]@ae,sh,dil); un[k]=v[br]; us_[k]=smooth(v,fw)[br]
        mn=np.minimum(mn,un.min(0)); av+=un.mean(0)/6; gl.append(un.mean(1)); Ys.append(us_); Yu.append(un)
    inb=(gm[br]>gmthr)&(mn>0)&(av>.25*av.mean()); M=np.zeros(sh,bool); M[br]=inb
    comp={k:np.stack([composite(x,rel) for x in R]) for k,rel in(("scan",0),("ref",1))}; comp["ref"]=composite([x for r in R for x in r],1).reshape(6,NT)
    gl=np.array(gl); mot=np.array([[params(x) for x in r] for r in R]); z=np.abs(gl-gl.mean(1,keepdims=True))/gl.std(1,ddof=1,keepdims=True); out=(z>3)|(comp["scan"]>1)
    ijk=np.argwhere(M); idx=np.full(sh,-1,np.int64); idx[M]=np.arange(len(ijk)); beta=[];tt=[];rhos=[];roi=[]
    lab=tp["lab"]; yl=np.round(ap(np.linalg.inv(tp["laba"]),y)).astype(int).reshape(sh+(3,))[M]; yl=np.clip(yl,0,np.array(lab.shape)-1); nl=lab[tuple(yl.T)]
    for r in range(6):
        e=ev[r]; g0=100/gl[r].mean(); N=nuis(mot[r],out[r]); on=e["on"]; fb=e["fb"]; acc=e["acc"]; resp=e["resp"]
        Y=Ys[r][:,inb]*g0; b=[]
        for nr in(1,0):
            cols=[on,fb[acc==1],fb[(acc==0)&(resp>0)]]+([fb[resp==0]] if nr and (resp==0).any() else [])
            X=np.c_[np.stack([reg(o) for o in cols],1),N]; f,rho=whiten(Y,X); bb=np.linalg.lstsq(f(X),f(Y),rcond=None)[0][:3]
            for j in(1,2):
                if len(cols[j])==0: bb[j]=np.nan
            b.append(bb)
        beta.append(np.concatenate(b)); rhos.append(rho)
        roi.append([Y[:,np.isin(nl,l)].mean(1) for l in tp["rois"]])
        tr,_=lss(Yu[r][:,inb]*g0,on,np.r_[on,fb],N); tt.append(tr[np.argsort(e["item"])])   # sound order 1 to 40
    tt=np.array(tt); bad=~np.isfinite(tt).all((0,1)); tt[:,:,bad]=0
    W5=np.stack([(tt[w]+tt[w+1])/2 for w in range(5)]); Mo=np.stack([rdm[k] for k in ("log","raw")]).astype("f4"); z5,size=searchlight(np.ascontiguousarray(W5.transpose(2,0,1)).astype(np.float32),idx,ijk,ball(3),Mo)
    W80=np.stack([np.concatenate([tt[w],tt[w+1]]) for w in range(5)]); M80=np.stack([rdm[k] for k in ("log80","raw80")]).astype("f4"); z80,_=searchlight(np.ascontiguousarray(W80.transpose(2,0,1)).astype(np.float32),idx,ijk,ball(3),M80)
    z6,_=searchlight(np.ascontiguousarray(tt.transpose(2,0,1)).astype(np.float32),idx,ijk,ball(3),Mo); radii={q: float(np.mean(ndi.convolve(M.astype(int),ball_volume(q),mode="constant")[M])) for q in (8,9,10)}
    mm=M.astype("f4")
    def tomni(v): f=np.zeros(sh,"f4"); f[M]=v; return nconv(f,mm,c3,.3)
    BE=np.stack([[tomni(np.nan_to_num(v)) if np.isfinite(v).any() else np.full(len(c3),np.nan,"f4") for v in b] for b in beta]); RS,R80,R6=(np.stack([[tomni(v) for v in w] for w in z]) for z in (z5,z80,z6))
    # one neural RDM per region from the voxels whose nearest group voxel lies in it
    gp=np.round(ap(np.linalg.inv(GA),y[M.ravel()])).astype(int); ok=((gp>=0)&(gp<np.array(GSH))).all(1); fit={}
    for k,m in tp["regions"].items():
        q=np.zeros(len(gp),bool); q[ok]=m[tuple(gp[ok].T)]; fit[k]=np.array([np.arctanh(rdm_fit(np.ascontiguousarray(W5[w][:,q].T),Mo)) for w in range(5)]) if q.sum()>9 else np.full((5,2),np.nan)
    return dict(beta=BE[...,tp["br"]],rs=RS[...,tp["br"]],rs80=R80[...,tp["br"]],rs6=R6[...,tp["br"]],look=look,dice=(dg,dw,de),radii=radii,fit=fit,gl=gl,comp=comp,rot=np.degrees(np.abs(params(C)[3:])).max(),rho=rhos,q=q0,nmi=nmi,zfit=zfit,sphere=size.mean(),nvox=len(ijk),roi=np.array(roi),
                peak_gb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,seconds=time.time()-t0)

PEAKS = {"L.STG": (-60, -37, 13), "L.IFGtri": (-48, 14, 7)}   # the paper's peaks of the stRSA interaction (Results; Figure 4A)
def ranked(d):
    r = rankdata(d); r -= r.mean(); return r/np.sqrt((r**2).sum())
def prepare(snap, trials, sounds):
    """What every participant's processing needs: template, atlas, regions, ranked RDMs, event timings.
    The regions of Figures 4B and 4C are the two clusters of the deposited interaction map (dep) and, as variants,
    9 mm spheres on the paper's peaks (sph) and the whole AAL2 regions (aal), which no result of these data chose."""
    tp = template(); tp["lab"], tp["laba"], names = aal2(); number = {v: k for k, v in names.items()}; tp["names"] = names
    tp["rois"] = [[number[f"{r}_{h}"] for r in R for h in "LR"] for R in (["Heschl", "Temporal_Sup"], ["Calcarine", "Occipital_Mid", "Occipital_Inf"])]   # for the clock check
    tp["br"] = np.flatnonzero(tp["bm"] > .4)
    D, a, _ = snap.brain_map("Fig. 4A_stRSA_group_by_block_interaction"); assert D.shape == GSH and np.allclose(a, GA)
    lab, _ = ndi.label(D > 0, ndi.generate_binary_structure(3, 2)); q = np.argwhere(lab > 0); tp["regions"] = {}
    for k, p in PEAKS.items():
        near = q[((ap(GA, q.astype(float))-p)**2).sum(1).argmin()]; tp["regions"]["dep", k] = lab == lab[tuple(near)]
        tp["regions"]["sph", k] = (((GX3-p)**2).sum(1) <= 81.1).reshape(GSH)
        q3 = np.round(ap(np.linalg.inv(tp["laba"]), GX3)).astype(int); ok = ((q3 >= 0) & (q3 < tp["lab"].shape)).all(1); f = np.zeros(len(q3), int); f[ok] = tp["lab"][tuple(q3[ok].T)]
        tp["regions"]["aal", k] = (f == number[{"L.STG": "Temporal_Sup_L", "L.IFGtri": "Frontal_Inf_Tri_L"}[k]]).reshape(GSH)
    rdm = {g: {n: ranked(perceptual_rdm(sounds[g], n == "log")) for n in ("log", "raw")} for g in (0, 1)}
    for g in (0, 1):
        for n in ("log", "raw"): two = pd.concat([sounds[g]]*2, ignore_index=True); rdm[g][n+"80"] = ranked(perceptual_rdm(two, n == "log"))
    ev = {s: [dict(on=e.onset.values, fb=e.feedback.values, acc=e.acc.values, resp=e.resp.values, item=e.item.values) for _, e in d.groupby("block")] for s, d in trials.groupby("sub")}
    return tp, rdm, ev
def all_subjects(snap, trials, prepared, spacing=(), jobs=4):
    """subject() for all participants, `jobs` at a time. spacing: participants whose slice spacing is fitted too."""
    from joblib import Parallel, delayed
    tp, rdm, ev = prepared; group = trials.groupby("sub").group.first(); S = list(ev)
    return S, Parallel(jobs)(delayed(subject)(s, snap.links(s), ev[s], rdm[group[s]], tp, zs=s in spacing) for s in S)
