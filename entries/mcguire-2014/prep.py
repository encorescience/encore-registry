"""Loading and preprocessing for McGuire et al. (2014) on OpenNeuro ds003772, snapshot 1.0.1.

Everything is read into memory from the pinned addresses that OpenNeuro's API gives for the snapshot.

The steps and their order are those of the paper (MRI data acquisition and preprocessing, paragraph 2): slice timing to
the midpoint of each acquisition, rigid motion correction, fieldmap undistortion with boundary-based registration to the
structural image, nonlinear registration to MNI, one concatenated resampling, despiking, 6 mm FWHM smoothing and scaling by
one grand mean per run. The paper used FSL and AFNI, which cannot be installed from PyPI into a locked environment. Each
step is replaced here:
  3dTshift        Fourier interpolation after removing a linear trend (the AFNI default method)
  MCFLIRT         Gauss-Newton least-squares rigid alignment of every volume to one reference (middle of run 1)
  FLIRT + FNIRT   ANTs affine + SyN (antspyx) to FSL's own template, MNI152NLin6Asym (TemplateFlow), 2 mm
  BBR             the cost of Greve & Fischl (2009), started from the scanner coordinates of the one session
  3dDespike       the 3dDespike -NEW procedure (smooth curve fit, then tanh squashing with c1=2.5, c2=4)
  randomise       sign-flipping cluster-mass test, `Group` in model.py
Output voxels are 3 mm, the acquired size, on the grid that holds the paper's peak coordinates (multiples of 3 mm).
These are substitutions of software, not choices between readings of the paper.
"""
import gzip, io, json, os, re, tempfile, time, urllib.request
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_v, "1")
# One instruction set on every processor. NumPy, OpenBLAS and Numba otherwise choose theirs from the processor, and sums then
# round differently. Rounding decides near ties in the unwrapping of the fieldmap phase and the last steps of the search in
# `bbr`, so a run on another processor gives slightly other numbers. AVX2 is used because the processors in common use have
# it. Set before NumPy is imported; workers inherit it. A standard choice for a detail the paper does not give, not a
# reading of it.
for _v, _x in (("NPY_ENABLE_CPU_FEATURES", "SSSE3 SSE41 POPCNT SSE42 AVX F16C FMA3 AVX2"), ("OPENBLAS_CORETYPE", "Haswell"),
               ("NUMBA_CPU_NAME", "haswell"), ("NUMBA_CPU_FEATURES", "")):
    os.environ.setdefault(_v, _x)
os.environ["ANTS_RANDOM_SEED"] = "1"   # the affine stage is then the same on every run
import nibabel as nib
import numba as nb
import numpy as np
import pandas as pd
from scipy import ndimage as ndi
from scipy.optimize import minimize

DATASET, VERSION, DOI = "ds003772", "1.0.1", "10.18112/openneuro.ds003772.v1.0.1"
TR, NVOL, NRUN = 2.5, 226, 4
FWHM = 6.0
# Template and atlases: TemplateFlow tpl-MNI152NLin6Asym (FSL's MNI152 and the Harvard-Oxford atlases). Its addresses
# carry no version, so each file is pinned by its MD5, which `template_file` requires.
TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
TEMPLATE_MD5 = {"T1w.nii.gz": "b28139dd120e83da003d717b5ef51f42", "desc-brain_T1w.nii.gz": "6071a87fd702e99ffc0347b0b1a1f796",
                "desc-brain_mask.nii.gz": "0bb024a75b8529860417c57ea806a0e2",
                "atlas-HOCPAL_desc-th25_dseg.nii.gz": "d7d828cd875e391d5113d731f9c30114", "atlas-HOSPA_desc-th25_dseg.nii.gz": "548ff520a41f3350a53932a03910cf13"}
GRID_SHAPE = (61, 73, 61)  # 3 mm grid of the MNI box, x from 90 to -90, y from -126 to 90, z from -72 to 108
GRID_AFFINE = np.array([[-3., 0, 0, 90], [0, 3, 0, -126], [0, 0, 3, -72], [0, 0, 0, 1]])


def arithmetic():
    """The instruction sets in use: NumPy's highest, the kernels of the two OpenBLAS libraries, and Numba's target."""
    import ctypes, glob, scipy
    from numpy._core._multiarray_umath import __cpu_features__ as have
    out = {"NumPy": "AVX512" if have["AVX512F"] else "AVX2" if have["AVX2"] else "older", "Numba": nb.config.CPU_NAME}
    for m, f in ((np, "scipy_openblas_get_corename64_"), (scipy, "scipy_openblas_get_corename")):
        c = getattr(ctypes.CDLL(glob.glob(os.path.dirname(m.__file__) + ".libs/libscipy_openblas*")[0]), f); c.restype = ctypes.c_char_p
        out["OpenBLAS of " + m.__name__] = c().decode()
    return out


def fetch(url, tries=6, data=None, headers=None):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers=headers or {"User-Agent": "python"})
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read()
        except Exception as e:
            err = e
            time.sleep(2 * (k + 1))
    raise err


def snapshot_files():
    """{path: {size, id, urls}} of every file of the pinned snapshot."""
    q = ('query{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed directory id urls}}}'
         % (DATASET, VERSION))
    d = json.loads(fetch("https://openneuro.org/crn/graphql", data=json.dumps({"query": q}).encode(),
                         headers={"Content-Type": "application/json", "User-Agent": "python"}))
    return {f["filename"]: f for f in d["data"]["snapshot"]["files"] if not f["directory"]}


def nifti(raw):
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)


def template_file(name):
    import hashlib
    raw = fetch(TF + name)
    got = hashlib.md5(raw).hexdigest()
    if got != TEMPLATE_MD5[name]:
        raise ValueError(f"{name} has changed: {got}")
    im = nifti(raw)
    return np.asarray(im.dataobj), im.affine


def on_grid(vol, affine, order=0):
    """A template-space volume sampled on the 3 mm grid."""
    ijk = np.indices(GRID_SHAPE).reshape(3, -1)
    m = np.linalg.inv(affine) @ GRID_AFFINE
    return ndi.map_coordinates(vol, m[:3, :3] @ ijk + m[:3, 3:], order=order).reshape(GRID_SHAPE)


# --- sampling and motion -------------------------------------------------------
@nb.njit(fastmath=True, cache=False)
def _linear(vol, pts, out):
    nx, ny, nz = vol.shape
    for p in range(pts.shape[1]):
        x = min(max(pts[0, p], 0.), nx - 1.001); y = min(max(pts[1, p], 0.), ny - 1.001); z = min(max(pts[2, p], 0.), nz - 1.001)
        i, j, k = int(x), int(y), int(z); a, b, c = x - i, y - j, z - k
        out[p] = ((1-a)*((1-b)*((1-c)*vol[i, j, k] + c*vol[i, j, k+1]) + b*((1-c)*vol[i, j+1, k] + c*vol[i, j+1, k+1]))
                  + a*((1-b)*((1-c)*vol[i+1, j, k] + c*vol[i+1, j, k+1]) + b*((1-c)*vol[i+1, j+1, k] + c*vol[i+1, j+1, k+1])))


@nb.njit(fastmath=True, cache=False)
def _cubic(co, pts, out):
    """Cubic B-spline sampling from prefiltered coefficients; points are clamped to the volume."""
    n = co.shape
    w = np.empty((3, 4)); idx = np.empty((3, 4), np.int64)
    for p in range(pts.shape[1]):
        for d in range(3):
            x = min(max(pts[d, p], 0.), n[d] - 1.)
            i = int(x); t = x - i
            w[d, 0] = (1-t)**3/6; w[d, 1] = (4-6*t*t+3*t**3)/6; w[d, 2] = (1+3*t+3*t*t-3*t**3)/6; w[d, 3] = t**3/6
            for q in range(4):
                j = i - 1 + q
                if j < 0: j = -j
                if j > n[d] - 1: j = 2*(n[d]-1) - j
                idx[d, q] = j
        s = 0.
        for a in range(4):
            for b in range(4):
                wab = w[0, a]*w[1, b]; ia, ib = idx[0, a], idx[1, b]
                for c in range(4):
                    s += wab*w[2, c]*co[ia, ib, idx[2, c]]
        out[p] = s


def rigid(p, c):
    """4x4 rotation about c (radians) and translation (voxels)."""
    cx, cy, cz = np.cos(p[:3]); sx, sy, sz = np.sin(p[:3])
    R = (np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
         @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]))
    M = np.eye(4); M[:3, :3] = R; M[:3, 3] = c + np.asarray(p[3:6]) - R @ c
    return M


def params(M, c):
    R = M[:3, :3]
    return np.r_[np.arctan2(R[2, 1], R[2, 2]), -np.arcsin(np.clip(R[2, 0], -1, 1)), np.arctan2(R[1, 0], R[0, 0]),
                 M[:3, 3] - c + R @ c]


class Aligner:
    """Inverse-compositional Gauss-Newton rigid alignment to a reference volume, with free gain and offset."""
    def __init__(self, ref, sigma=1.0):
        self.sigma = sigma
        r = ndi.gaussian_filter(ref.astype(np.float32), sigma)
        m = r > 0.25 * np.percentile(r, 98)
        m[:2] = m[-2:] = m[:, :2] = m[:, -2:] = m[:, :, :2] = m[:, :, -2:] = False
        self.x = np.array(np.nonzero(m), float)
        self.c = (np.array(ref.shape) - 1) / 2
        g = np.array([a[m] for a in np.gradient(r)], float)
        d = self.x - self.c[:, None]
        rot = [g[2]*d[1] - g[1]*d[2], g[0]*d[2] - g[2]*d[0], g[1]*d[0] - g[0]*d[1]]
        self.r = r[m].astype(float)
        self.J = np.vstack([*rot, *g, self.r, np.ones_like(self.r)]).T
        self.pinv = np.linalg.solve(self.J.T @ self.J, self.J.T)

    def fit(self, vol, M, iters=12):
        v = ndi.gaussian_filter(vol.astype(np.float32), self.sigma)
        out = np.empty(self.x.shape[1])
        for _ in range(iters):
            _linear(v, M[:3, :3] @ self.x + M[:3, 3:], out)
            q = self.pinv @ out                 # out ~ ref + J dp, with gain q[6]
            dp = q[:6] / q[6]
            M = M @ np.linalg.inv(rigid(dp, self.c))
            if np.abs(dp[:3]).max() < 2e-5 and np.abs(dp[3:]).max() < 1e-3:
                break
        return M


def slice_time(data, slice_times):
    """Fourier shift of each slice to TR/2, the midpoint of the acquisition (3dTshift, as the paper says)."""
    n = data.shape[3]
    t = np.arange(n) - (n - 1) / 2
    nf = 2 * n
    fr = np.fft.rfftfreq(nf)
    for z in range(data.shape[2]):
        y = data[:, :, z].reshape(-1, n)
        mean = y.mean(1, keepdims=True); slope = (y @ t / (t @ t))[:, None]
        r = y - mean - slope * t
        r = np.concatenate([r, r[:, ::-1]], 1)   # mirrored, so that the series is periodic
        s = (TR / 2 - slice_times[z]) / TR
        r = np.fft.irfft(np.fft.rfft(r, axis=1) * np.exp(2j * np.pi * fr * s), nf, axis=1)[:, :n]
        data[:, :, z] = (r + mean + slope * (t + s)).reshape(data.shape[0], data.shape[1], n)
    return data


def despike(y):
    """3dDespike -NEW on (time, voxel): local clip, least-squares curve of Fourier order NT/30, tanh squash (2.5 to 4)."""
    n = len(y)
    med = ndi.median_filter(y, size=(9, 1), mode="nearest")
    mad = 1.4826 * ndi.median_filter(np.abs(y - med), size=(9, 1), mode="nearest") + 1e-6
    c = np.where(np.abs(y - med) > 6.789 * mad / 1.4826, med, y)
    t = np.arange(n); L = n // 30
    X = np.column_stack([np.ones(n), t / n - .5, (t / n - .5) ** 2]
                        + [f(2 * np.pi * k * t / n) for k in range(1, L + 1) for f in (np.sin, np.cos)])
    fit = (X @ np.linalg.lstsq(X, c.astype(float), rcond=None)[0]).astype(np.float32)
    r = y - fit
    sig = 1.4826 * np.median(np.abs(r), 0) + 1e-6
    s = r / sig; a = np.abs(s)
    sq = np.where(a > 2.5, np.sign(s) * (2.5 + 1.5 * np.tanh((a - 2.5) / 1.5)), s)
    return fit + sq * sig, float((a > 2.5).mean())


# --- registration --------------------------------------------------------------
def _ants(vol, affine):
    import ants
    return ants.from_nibabel_nifti(nib.Nifti1Image(np.asarray(vol, np.float32), affine))


def _points(transforms, xyz, invert=None):
    """RAS millimetres through ANTs transforms (ITK works in LPS)."""
    import ants
    d = pd.DataFrame(dict(x=-xyz[0], y=-xyz[1], z=xyz[2]))
    o = ants.apply_transforms_to_points(3, d, transforms, whichtoinvert=invert)
    return np.array([-o.x.values, -o.y.values, o.z.values])


def fieldmap_shift(ph1, ph2, mag, dte=0.00258, readout=0.0315):
    """Voxel shift along j from two phase images (-4096 to 4096 is -pi to pi), smoothed, median removed in the brain."""
    from skimage.restoration import unwrap_phase
    d = np.angle(np.exp(1j * (ph2 - ph1) * np.pi / 4096))
    m = ndi.gaussian_filter(mag, 1) > 0.15 * np.percentile(mag, 98)
    lab, n = ndi.label(m); m = lab == 1 + np.argmax(ndi.sum(m, lab, range(1, n + 1)))
    m = ndi.binary_fill_holes(ndi.binary_closing(m, iterations=2))
    u = np.ma.filled(unwrap_phase(np.ma.array(d, mask=~m), rng=0), 0.).astype(float)
    u[m] -= np.median(u[m])
    hz = u / (2 * np.pi * dte)
    w = ndi.gaussian_filter(m.astype(float), 1.)
    hz = np.where(w > .05, ndi.gaussian_filter(hz * m, 1.) / np.maximum(w, .05), 0)
    return hz * readout, hz, m


def _search(cost, limit, rounds, starts):
    """Powell from each start; rotations are in units of 1/50 rad, so that one unit moves the cortex about 1 mm."""
    best = None
    for st in starts:
        r = minimize(cost, st, method="Powell", options=dict(xtol=.02, ftol=1e-5, maxiter=rounds),
                     bounds=[(-limit, limit)] * 6)
        if best is None or r.fun < best.fun:
            best = r
    return best


def tissue(t1b, mask):
    """Three intensity classes of the bias-corrected brain (CSF, grey, white) by k-means on clipped intensities."""
    v = ndi.gaussian_filter(t1b, .5)[mask]; v = np.clip(v, *np.percentile(v, [1, 99]))
    c = np.percentile(v, [10, 40, 80]).astype(float)
    for _ in range(100):
        k = np.abs(v[:, None] - c).argmin(1); n = np.array([v[k == i].mean() for i in range(3)])
        if np.abs(n - c).max() < 1e-3 * c[2]: break
        c = n
    seg = np.zeros(mask.shape, int); seg[mask] = k + 1
    return seg


def bbr(epi, epi_aff, wm, gm, t1_aff, M0):
    """Greve & Fischl (2009): M maps T1 mm to EPI mm; minimises 1 + tanh(-0.5 * percent grey-white contrast). The search
    stays within 6 mm (and 6/50 rad) of the start."""
    w = ndi.gaussian_filter(wm.astype(np.float32), .8)
    edge = (wm > 0) & ~ndi.binary_erosion(wm > 0)
    out = ndi.binary_dilation(gm > 0)
    ijk = np.array(np.nonzero(edge & out)); ijk = ijk[:, ::max(1, ijk.shape[1] // 20000)]
    g = np.array([a[tuple(ijk)] for a in np.gradient(w)])
    nrm = -(t1_aff[:3, :3] @ (g / np.linalg.norm(t1_aff[:3, :3], axis=0)[:, None]))
    k = np.linalg.norm(nrm, axis=0); ijk, nrm = ijk[:, k > 1e-3], nrm[:, k > 1e-3] / k[k > 1e-3]
    p = t1_aff[:3, :3] @ ijk + t1_aff[:3, 3:] + .5 * nrm
    c = p.mean(1); iA = np.linalg.inv(epi_aff)
    a, b = np.empty(p.shape[1]), np.empty(p.shape[1])
    e = ndi.gaussian_filter(epi.astype(np.float32), .3); low = .1 * np.percentile(e, 98)

    def cost(q):
        M = iA @ M0 @ rigid(np.r_[q[:3] / 50, q[3:]], c)
        for s, o in ((-1.5, a), (2., b)):
            _linear(e, M[:3, :3] @ (p + s * nrm) + M[:3, 3:], o)
        t = 1 + np.tanh(-.5 * 200 * (b - a) / (np.abs(a + b) + 1e-3))
        t[(a < low) | (b < low)] = 1.        # no signal: no evidence either way
        return t.mean()
    first = cost(np.zeros(6))
    best = _search(cost, 6, 6, [np.zeros(6), *(s * np.eye(6)[i] * 2 for i in range(6) for s in (-1, 1))])
    return M0 @ rigid(np.r_[best.x[:3] / 50, best.x[3:]], c), first, best.fun, best.x


def participant(sub, files, tmpl, mask, align_only=False, phase=np.float64):
    """Preprocess the four runs of one participant. Returns scaled data (time, mask voxels) per run as float16, centred,
    the motion parameters, and checks. `phase` is the precision in which the fieldmap's phase difference is taken. In
    64 bit fewer voxels are tied in the unwrapping than in 32 bit, which is a variant. `moved` is the change of the shift
    between the two, in voxels, at each voxel of the mask."""
    import ants
    t0 = time.time(); log = {}
    def tick(k): log["t_" + k] = round(time.time() - t0, 1)
    get = lambda rel: nifti(fetch(files[f"sub-{sub}/{rel}"]["urls"][0]))
    fm = {k: np.asarray(get(f"fmap/sub-{sub}_{k}.nii.gz").dataobj, np.float32).squeeze()
          for k in ("magnitude1", "magnitude2", "phase1", "phase2")}
    t1im = get(f"anat/sub-{sub}_T1w.nii.gz")
    st = np.array(tmpl["slice_times"])
    runs, affs, Ms, mean = [], [], [], 0
    for r in range(1, 2 if align_only else NRUN + 1):
        im = get(f"func/sub-{sub}_task-changepoint_run-{r}_bold.nii.gz")
        data = np.asarray(im.dataobj, np.float32)
        assert data.shape == (64, 64, 44, NVOL), data.shape
        data = slice_time(data, st)
        if r == 1:
            ref, refaff = data[..., NVOL // 2].copy(), im.affine
            al = Aligner(ref)
        M = np.linalg.inv(im.affine) @ refaff
        mm = []
        # from the middle volume outwards, each start at its neighbour's solution
        res = {}
        for seq in (range(NVOL // 2, NVOL), range(NVOL // 2 - 1, -1, -1)):
            cur = res.get(NVOL // 2, M)
            for v in seq:
                cur = al.fit(data[..., v], cur, 30 if v == NVOL // 2 else 12); res[v] = cur
        Ms.append(np.array([res[v] for v in range(NVOL)]))
        affs.append(im.affine); runs.append(None)
        # mean image in reference space
        ijk = np.indices(ref.shape).reshape(3, -1).astype(float); o = np.empty(ijk.shape[1])
        for v in range(0, NVOL, 25):
            _linear(data[..., v], Ms[-1][v][:3, :3] @ ijk + Ms[-1][v][:3, 3:], o); mean = mean + o.reshape(ref.shape)
        runs[-1] = np.clip(np.round(data), -32000, 32000).astype(np.int16); del data
    tick("motion")
    mean = mean / mean.max() * 1000
    # fieldmap: shift along j; its magnitude image is aligned to the undistorted mean
    shift, hz, fmask = fieldmap_shift(fm["phase1"].astype(phase), fm["phase2"].astype(phase), fm["magnitude1"])
    ijk = np.indices(ref.shape).reshape(3, -1).astype(float)
    def undistort(sign, sh=shift):
        q = ijk.copy(); q[1] += sign * sh.ravel(); o = np.empty(q.shape[1]); _linear(mean, q, o); return o.reshape(ref.shape)
    em = ndi.binary_erosion(fmask, iterations=2)
    log["fmap_corr"] = {s: round(float(np.corrcoef(undistort(s)[em], fm["magnitude2"][em])[0, 1]), 4) for s in (-1, 0, 1)}
    other = np.float32 if phase is np.float64 else np.float64
    moved = np.abs(fieldmap_shift(fm["phase1"].astype(other), fm["phase2"].astype(other), fm["magnitude1"])[0] - shift)
    log["shift_sd_vox"] = round(float(shift[fmask].std()), 3)
    und = undistort(tmpl["fmap_sign"])
    Mf = Aligner(und).fit(fm["magnitude2"], np.eye(4), 40)        # reference voxel -> fieldmap voxel
    q = Mf[:3, :3] @ ijk + Mf[:3, 3:]
    shift, moved = (ndi.map_coordinates(v, q, order=1, mode="nearest").reshape(ref.shape) for v in (shift, moved))
    log["fmap_move_vox"] = np.round(params(Mf, (np.array(ref.shape) - 1) / 2), 3).tolist()
    und = undistort(tmpl["fmap_sign"], shift)
    tick("fmap")
    # structural image at 1.5 mm, to MNI
    with tempfile.TemporaryDirectory() as tmp:
        t1 = ants.resample_image(_ants(np.asarray(t1im.dataobj, np.float32).squeeze(), t1im.affine), (1.5, 1.5, 1.5), False, 0)
        t1 = ants.n4_bias_field_correction(t1, shrink_factor=4, convergence=dict(iters=[30, 30, 20], tol=1e-6))
        Th, Tb, Tm = (_ants(tmpl[k], tmpl["affine"]) for k in ("head", "brain", "mask"))
        w0 = ants.registration(Th, t1, "SyN", reg_iterations=(40, 20, 0), outprefix=tmp + "/a", singleprecision=False,
                               aff_random_sampling_rate=1.0)
        bm = ants.apply_transforms(t1, Tm, w0["invtransforms"], whichtoinvert=[True, False], interpolator="linear")
        bm = ants.threshold_image(bm, .5, 2)
        t1b = ants.n4_bias_field_correction(t1, mask=bm, shrink_factor=3, convergence=dict(iters=[30, 30], tol=1e-6)) * bm
        hi = float(np.percentile(t1b.numpy()[bm.numpy() > 0], 99.5)); t1b = ants.threshold_image(t1b, hi, 1e9) * hi + t1b * ants.threshold_image(t1b, -1e9, hi)
        w = ants.registration(Tb, t1b, "SyN", reg_iterations=(60, 40, 15), outprefix=tmp + "/b", singleprecision=False,
                               aff_random_sampling_rate=1.0)
        tick("syn")
        wt = w["warpedmovout"].numpy(); tb = tmpl["brain"]; mk = tmpl["mask"] > 0
        log["t1_mni_corr"] = round(float(np.corrcoef(wt[mk], tb[mk])[0, 1]), 3)
        seg = tissue(t1b.numpy(), bm.numpy() > 0)
        t1aff = np.asarray(ants.to_nibabel_nifti(t1).affine)
        wm = ndi.binary_opening(seg == 3)
        # EPI to T1: BBR from the scanner coordinates, as both come from one session
        Mb, c0, c1, px = bbr(und, refaff, wm, seg == 2, t1aff, np.eye(4))
        log["bbr_other_sign"] = round(float(bbr(undistort(-tmpl["fmap_sign"], shift), refaff, wm, seg == 2, t1aff, np.eye(4))[2]), 3)
        log["bbr"] = [round(float(c0), 3), round(float(c1), 3)]; log["bbr_move"] = np.round(px, 2).tolist()
        tick("bbr")
        if align_only:
            return dict(log=log, Mb=Mb, t1b=t1b.numpy(), t1=t1.numpy(), und=und, seg=seg, bm=bm.numpy(), t1aff=t1aff, refaff=refaff, mag=fm["magnitude1"])
        # grid points of a box around the brain -> T1 -> EPI reference -> distorted EPI
        box = ndi.binary_dilation(mask, iterations=3)
        g = np.array(np.nonzero(box)).astype(float)
        xyz = GRID_AFFINE[:3, :3] @ g + GRID_AFFINE[:3, 3:]
        pt1 = _points(w["fwdtransforms"], xyz)
    # check of the point mapping: the brain-extracted T1 sampled at the points looks like the template
    i1 = np.linalg.inv(t1aff)
    s = ndi.map_coordinates(t1b.numpy(), i1[:3, :3] @ pt1 + i1[:3, 3:], order=1)
    it = np.linalg.inv(tmpl["affine"]); ts = ndi.map_coordinates(tb, it[:3, :3] @ xyz + it[:3, 3:], order=1)
    log["point_corr"] = round(float(np.corrcoef(s, ts)[0, 1]), 3)
    E = np.linalg.inv(refaff) @ Mb
    pe = E[:3, :3] @ pt1 + E[:3, 3:]
    moved = ndi.map_coordinates(moved, pe, order=1, mode="nearest")
    pe[1] += tmpl["fmap_sign"] * ndi.map_coordinates(shift, pe, order=1, mode="nearest")
    inb = mask[box]
    fov = np.ones(pe.shape[1], bool)
    lim = np.array(ref.shape)[:, None] - 1
    out, mot, spikes = [], [], []
    c = (np.array(ref.shape) - 1) / 2
    means = []
    for r in range(NRUN):
        y = np.empty((NVOL, pe.shape[1]), np.float32); o = np.empty(pe.shape[1])
        for v in range(NVOL):
            M = Ms[r][v]; p = M[:3, :3] @ pe + M[:3, 3:]
            _cubic(ndi.spline_filter(runs[r][..., v].astype(np.float64), 3, mode="mirror"), p, o)
            y[v] = o
            if v % 20 == 0:
                fov &= ((p >= -.5) & (p <= lim + .5)).all(0)
        runs[r] = None
        y, sp = despike(y); spikes.append(round(sp, 4))
        vol = np.zeros(GRID_SHAPE, np.float32); ys = np.empty((NVOL, int(mask.sum())), np.float32)
        sg = FWHM / 2.3548 / 3
        for v in range(NVOL):
            vol[box] = y[v]; ys[v] = ndi.gaussian_filter(vol, sg, truncate=4)[mask]
        gm = ys[:, ys.mean(0) > .3 * np.percentile(ys.mean(0), 90)].mean()
        ys *= 100 / gm
        mu = ys.mean(0); means.append(mu); out.append((ys - mu).astype(np.float16))
        ic = np.linalg.inv(np.linalg.inv(affs[r]) @ refaff)
        mot.append(np.array([params(m @ ic, c) for m in Ms[r]]))
    tick("all")
    mu = np.array(means)
    mot = np.array(mot); d = np.diff(mot, axis=1); log["max_step_mm"] = round(float(np.abs(d[..., 3:]).max() * 3), 2)
    log["range_mm"] = round(float(np.ptp(mot[..., 3:].reshape(-1, 3), axis=0).max() * 3), 2)
    log["spikes"] = spikes
    good = fov[inb] & (mu.min(0) > 10)
    return dict(sub=sub, Y=out, motion=mot, mean=mu.mean(0).astype(np.float32), good=good, moved=moved[inb], log=log)


def quiet():
    """Pool initialiser. ANTs prints a warning about the units of every image made in memory, so a worker's output is
    dropped. An error in a worker is still raised in the notebook."""
    null = os.open(os.devnull, os.O_WRONLY)
    os.dup2(null, 1); os.dup2(null, 2)


def one(args):
    """One participant, for a process pool; a failed read is tried once more."""
    try:
        return participant(*args)
    except Exception:
        time.sleep(5); return participant(*args)


def templates(files):
    """What every participant needs: the template, its brain mask, and the slice times."""
    head, aff = template_file("T1w.nii.gz"); brain, _ = template_file("desc-brain_T1w.nii.gz"); mk, _ = template_file("desc-brain_mask.nii.gz")
    js = json.loads(fetch(files["task-changepoint_bold.json"]["urls"][0]))
    return dict(head=head.astype(np.float32), brain=brain.astype(np.float32), mask=mk.astype(np.float32), affine=aff,
                slice_times=js["SliceTiming"], fmap_sign=-1, bold_json=js)
