"""Loading and measures for Schneider et al. (2019), PNAS 116(13), on the paper's data deposit.

The data are the BIDS deposit the paper names (Zenodo 10.5281/zenodo.1489228, record 1489228),
whose 98 files EBRAINS WQQ0-PSR also lists (with two small JSON files more) but does not serve
anonymously. The deposit is one zip of 22.5 GB with its members stored uncompressed; each member is read with parallel range
requests into memory, never to disk.

Where a parameter comes from is said beside it: the claim's criterion (claims/schneider-2019.yaml),
the paper's SI with its page and line numbers as in paper/10.1073-pnas.1814504116.txt, the
paper's stimulus code (github.com/MSchnei/motion_quartet_scripts at commit 68aa2c40), an
assumption, or a standard choice for a detail that cannot change a result.
"""
import concurrent.futures as cf
import gzip
import io
import struct
import time
import zipfile

import fsspec
import nibabel as nib
import numpy as np
import scipy.ndimage as ndi
from scipy import stats

RECORD = 1489228
ZIP_URL = f"https://zenodo.org/api/records/{RECORD}/files/motion_quartet_data.zip/content"
ZIP_MD5 = "432d262048c1d424b23a98bb4024a5a9"
EBRAINS_KG = "83181fdf-63ad-4e92-a541-a0af27efda16"
EBRAINS_PROXY = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{EBRAINS_KG}"
CODE = "https://raw.githubusercontent.com/MSchnei/motion_quartet_scripts/68aa2c40b00cd66d78f1c6f73f02d5ddc1e8237a"
ROOT = "motion_quartet_data/"
SUBJECTS = ["01", "03", "07", "08", "09"]
N_PHYSICAL = 300  # volumes of a physical motion run: SI p. 2 l. 169, and unambiguous.py's 600 s
TR = 2.0  # SI, MRI Acquisition (TE/TR = 25.6/2000 ms); checked against the headers

# Standard choice for the transfer: 16 connections of 24 MB. Zenodo answers 429 to more.
CHUNK = 24 * 2**20
WORKERS = 16

_fs = fsspec.filesystem("http")
_zip = None


def zip_index():
    """The deposit's zip directory: member name -> (local header offset, size, compression)."""
    global _zip
    if _zip is None:
        for attempt in range(6):
            try:
                f = fsspec.open(ZIP_URL, block_size=2**16).open()
                infos = [i for i in zipfile.ZipFile(f).infolist() if not i.filename.endswith("/")]
                break
            except Exception:
                if attempt == 5:
                    raise
                time.sleep(10 * (attempt + 1))
        _zip = {i.filename[len(ROOT):]: (i.header_offset, i.compress_size, i.compress_type)
                for i in infos}
    return _zip


def _data_start(name):
    """Offset of a member's data, from its local header (one small range request)."""
    off = zip_index()[name][0]
    h = _get(off, off + 30)
    n, m = struct.unpack("<HH", h[26:30])
    return off + 30 + n + m


def _get(start, end):
    for attempt in range(8):
        try:
            return _fs.cat_file(ZIP_URL, start=start, end=end)
        except Exception:
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"range {start}-{end} failed after 8 tries")


def read_member(name):
    """Bytes of one member of the deposit, read in parallel ranges into memory."""
    _, size, ctype = zip_index()[name]
    start = _data_start(name)
    bounds = [(s, min(s + CHUNK, start + size)) for s in range(start, start + size, CHUNK)]
    with cf.ThreadPoolExecutor(WORKERS) as ex:
        parts = list(ex.map(lambda b: _get(*b), bounds))
    raw = b"".join(parts)
    if ctype == 8:
        import zlib
        raw = zlib.decompress(raw, -15)
    return raw


def load_nifti(name):
    raw = read_member(name)
    if name.endswith(".gz"):
        raw = gzip.decompress(raw)
    return nib.Nifti1Image.from_bytes(raw)


def nifti_header(name):
    """The NIfTI header of a member, from its first 64 kB, without reading the data."""
    _, size, ctype = zip_index()[name]
    start = _data_start(name)
    raw = _get(start, start + min(size, 65536))
    import zlib
    if ctype == 8:
        raw = zlib.decompressobj(-15).decompress(raw)
    if name.endswith(".gz"):
        raw = zlib.decompressobj(16 + zlib.MAX_WBITS).decompress(raw)
    return nib.Nifti1Header.from_fileobj(io.BytesIO(raw[:348]))


def func_name(sub, ses, task, run):
    return f"sub-{sub}/ses-{ses}/func/sub-{sub}_ses-{ses}_task-{task}_run-{run:02d}_bold.nii.gz"


def runs_of(sub, task):
    """(session, run) of every functional run of a task, from the deposit's file list."""
    out = []
    for n in zip_index():
        if n.startswith(f"sub-{sub}/") and f"_task-{task}_run-" in n:
            ses = n.split("/")[1][4:]
            run = int(n.split("_run-")[1][:2])
            out.append((ses, run))
    return sorted(out)


# ---------------------------------------------------------------- designs

def bv_two_gamma(dt=0.1, length=30.0):
    """BrainVoyager's default two-gamma HRF: response peak 5 s, undershoot peak 15 s, ratio 6,
    dispersions 1 (the claims' criteria; SI p. 4 l. 180-181, "Where not specified otherwise,
    default settings were used")."""
    t = np.arange(0, length, dt)
    h = stats.gamma.pdf(t, 6.0, scale=1.0) - stats.gamma.pdf(t, 16.0, scale=1.0) / 6.0
    return h / h.sum()


def convolve_boxcars(onsets, durations, n_vols, dt=0.1):
    """Boxcar of the given periods convolved with the two-gamma HRF, sampled at each volume's
    start (standard choice; the data carry no slice-time correction)."""
    n = int(round(n_vols * TR / dt))
    box = np.zeros(n)
    for o, d in zip(onsets, durations):
        box[int(round(o / dt)):int(round((o + d) / dt))] = 1.0
    conv = np.convolve(box, bv_two_gamma(dt))[:n]
    return conv[::int(round(TR / dt))][:n_vols]


def physical_conditions():
    """Condition order and durations of the physical motion runs, as unambiguous.py builds them
    (StimulusScripts/MotionQuartet/unambiguous.py, lines 103-138): 12 s fixation (0), six blocks
    of eight alternating 10 s periods starting with horizontal (1) then vertical (2), each block
    followed by 16 s flicker (3), and 12 s fixation. 600 s, 300 volumes."""
    cond = np.tile(np.tile([1, 2], 4), 6)
    cond = np.insert(cond, [8, 16, 24, 32, 40, 48], [3])
    cond = np.hstack(([0], cond, [0])).astype(int)
    dur = np.full(len(cond), 10)
    dur[cond == 3] = 16
    dur[cond == 0] = 12
    return cond, dur


def physical_text_conditions():
    """The design as the SI text describes it (SI p. 2 l. 235-250): 40 s blocks in which the axis
    alternates every 10 s, 16 s flicker between blocks; laid out like the code's, over 600 s.
    Used only to compare with the code's design on the data."""
    cond, dur = [0], [12]
    t = 12
    while t + 40 + 16 <= 600 - 12:
        cond += [1, 2, 1, 2, 3]
        dur += [10, 10, 10, 10, 16]
        t += 56
    cond.append(0)
    dur.append(600 - t)
    return np.array(cond), np.array(dur)


def design_from_conditions(cond, dur, codes, n_vols, shift_vols=0):
    on = np.concatenate(([0], np.cumsum(dur)[:-1])) + shift_vols * TR
    cols = [convolve_boxcars(on[cond == c], dur[cond == c], n_vols) for c in codes]
    return np.column_stack(cols), on


def physical_periods(cond=None, dur=None):
    """Each 10 s motion period: onset (s), axis (1 horizontal, 2 vertical), and whether it is the
    first of its block (it then follows flicker, not the other axis)."""
    if cond is None:
        cond, dur = physical_conditions()
    on = np.concatenate(([0], np.cumsum(dur)[:-1]))
    rows = []
    for i, c in enumerate(cond):
        if c in (1, 2):
            rows.append((on[i], c, cond[i - 1] not in (1, 2)))
    return rows


_loc_cache = {}


def localizer_conditions(k):
    """Conditions (-1 fixation, 0 static dots, 1 central, 2 left, 3 right moving dots;
    locMt_Huk_alt.py lines 343-395) and durations (s) of the localizer condition file
    MtLoc_Huk_run0<k>.npz of the paper's stimulus code."""
    if k not in _loc_cache:
        url = f"{CODE}/StimulusScripts/HukLocaliser/Conditions/MtLoc_Huk_run0{k}.npz"
        with fsspec.open(url, "rb") as f:
            z = np.load(io.BytesIO(f.read()))
            _loc_cache[k] = (z["conditions"].astype(int), z["durations"].astype(float))
    return _loc_cache[k]


# ---------------------------------------------------------------- preprocessing

def drift_basis(n_vols, cycles=5):
    """Linear trend and a Fourier basis of `cycles` sine and cosine pairs, as BrainVoyager's
    TemporalHighPassFilterGLMFourier(5) after linear trend removal (code repo,
    AnalysisCode/P1/Session01/b_07_BV_HPF.js; SI p. 4 l. 184-185)."""
    t = np.arange(n_vols)
    cols = [np.ones(n_vols), (t - t.mean()) / n_vols]
    for c in range(1, cycles + 1):
        cols += [np.sin(2 * np.pi * c * t / n_vols), np.cos(2 * np.pi * c * t / n_vols)]
    return np.column_stack(cols)


def psc_detrend(Y, cycles=5):
    """Percent signal change against the run mean (Methods, "Functional data and statistical
    analyses": the mean of the run time series served as baseline), then drifts removed.
    Y: (time, voxels), float32; changed in place and returned."""
    m = Y.mean(0)
    m[m == 0] = 1
    Y /= m
    Y -= 1
    Y *= 100
    B = drift_basis(Y.shape[0], cycles)[:, 1:]
    B = (B - B.mean(0)).astype(np.float32)
    proj = np.linalg.pinv(B).astype(np.float32)
    for s in range(0, Y.shape[1], 200000):
        blk = Y[:, s:s + 200000]
        blk -= B @ (proj @ blk)
    return Y


def estimate_translations(d, ref):
    """Per-volume translation (voxels) of a run against a reference image, by one Lucas-Kanade
    step on smoothed images over the brightest half of the reference. A simplification of the
    paper's SPM12 rigid realignment (SI p. 4-5 l. 186-194), stated as a deviation."""
    rs = ndi.gaussian_filter(ref, 1.0)
    m = rs > np.percentile(rs, 50)
    g = np.stack([np.gradient(rs, axis=a)[m] for a in range(3)], 1)
    GtG_inv_Gt = np.linalg.solve(g.T @ g, g.T)
    out = np.zeros((d.shape[-1], 3))
    r0 = rs[m]
    for v in range(d.shape[-1]):
        vs = ndi.gaussian_filter(d[..., v].astype(np.float32), 1.0)[m]
        vs = vs * (r0.mean() / vs.mean())
        out[v] = -GtG_inv_Gt @ (vs - r0)
    return out


def rigid_matrix(p):
    """4x4 rigid transform from (rx, ry, rz in radians; tx, ty, tz in mm)."""
    rx, ry, rz, tx, ty, tz = p
    cx, sx, cy, sy, cz, sz = np.cos(rx), np.sin(rx), np.cos(ry), np.sin(ry), np.cos(rz), np.sin(rz)
    R = (np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
         @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
         @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]))
    M = np.eye(4)
    M[:3, :3] = R
    M[:3, 3] = [tx, ty, tz]
    return M


def voxel_map(A_fixed, A_moving, p, center):
    """Matrix from fixed voxel to moving voxel coordinates, for a rigid transform p of the
    fixed world coordinates about `center` (mm)."""
    C = np.eye(4)
    C[:3, 3] = center
    Ci = np.eye(4)
    Ci[:3, 3] = -np.asarray(center)
    return np.linalg.inv(A_moving) @ C @ rigid_matrix(p) @ Ci @ A_fixed


def register_rigid(fixed, A_fixed, moving, A_moving, init_affine_moving=None, decimals=9):
    """Rigid registration (6 parameters) of `moving` to `fixed` by maximising the correlation of
    intensities on a grid subsampled by two in-plane. Starts from the scanner coordinates of the
    headers and, when given, from the voxel grids taken as aligned (sessions on different days:
    the scanner coordinates of the head differ by centimetres); from each start a coarse search
    of translations along the slab normal (-12 to 12 mm in 2 mm steps), then Powell's method
    with rotations bounded to +-0.15 rad and translations to +-15 mm around it, and the best
    is kept. Stands in for FLIRT and FNIRT (SI p. 5 l. 225-235), stated as a deviation.
    decimals=None leaves the correlation unrounded (for the notebook's check of repeatability).
    Returns (matrix fixed voxel -> moving voxel, correlation, parameters)."""
    from scipy.optimize import minimize
    S = np.diag([2.0, 2.0, 1.0, 1.0])
    fs = fixed[::2, ::2, :]
    m = fs > np.percentile(fs, 40)
    fv = fs[m]
    shape = fs.shape
    Af = A_fixed @ S
    center = (Af @ np.r_[np.array(shape) / 2, 1])[:3]
    normal = A_fixed[:3, 2] / np.linalg.norm(A_fixed[:3, 2])
    starts = [A_moving]
    if init_affine_moving is not None:
        starts.append(init_affine_moving)

    def cost(p, Am):
        M = voxel_map(Af, Am, p, center)
        w = ndi.affine_transform(moving, M[:3, :3], M[:3, 3], output_shape=shape, order=1,
                                 cval=np.nan)[m]
        ok = np.isfinite(w)
        if ok.mean() < 0.2:
            return 1.0
        # Rounded to 1e-9: the last digits depend on the CPU's vector kernels, and on S3's
        # session-1 runs such differences sent Powell's search to different optima.
        r = float(np.corrcoef(fv[ok], w[ok])[0, 1])
        return -r if decimals is None else -round(r, decimals)

    best = None
    for Am in starts:
        grid = [np.r_[0, 0, 0, normal * d] for d in np.arange(-12, 13, 2.0)]
        p0 = min(grid, key=lambda p: cost(p, Am))
        bounds = [(-0.15, 0.15)] * 3 + [(p0[3 + i] - 15, p0[3 + i] + 15) for i in range(3)]
        r = minimize(cost, p0, args=(Am,), method="Powell", bounds=bounds,
                     options={"xtol": 1e-3, "ftol": 1e-5, "maxiter": 3000})
        # Restarted from its result (fresh search directions) until it gains no more.
        for _ in range(5):
            r2 = minimize(cost, r.x, args=(Am,), method="Powell", bounds=bounds,
                          options={"xtol": 1e-3, "ftol": 1e-5, "maxiter": 3000})
            if r2.fun >= r.fun - 1e-5:
                break
            r = r2
        if best is None or r.fun < best[0]:
            best = (r.fun, r.x, Am)
    M = voxel_map(A_fixed, best[2], best[1], center)
    return M, -best[0], best[1]


def resample_run(d, M, shifts, shape):
    """Every volume of a run sampled on the reference grid: reference voxel -> run-mean voxel by
    M, then the volume's own translation. Linear interpolation; one interpolation per volume."""
    out = np.empty((d.shape[-1],) + tuple(shape), np.float32)
    for v in range(d.shape[-1]):
        off = M[:3, 3] + shifts[v]
        ndi.affine_transform(d[..., v], M[:3, :3], off, output_shape=shape, order=1,
                             cval=0.0, output=out[v])
    return out  # (time, x, y, z)


# ---------------------------------------------------------------- statistics

def fdr_threshold(t, dof, q=0.05):
    """Smallest |t| that survives Benjamini-Hochberg at q over the given voxels, with two-sided p
    (BrainVoyager's FDR, which the paper reports as one threshold for both signs; an
    assumption, the one-sided reading is shown beside it). Returns nan when none survive."""
    p = 2 * stats.t.sf(np.abs(t), dof)
    order = np.sort(p)
    n = len(p)
    ok = np.nonzero(order <= q * np.arange(1, n + 1) / n)[0]
    if len(ok) == 0:
        return np.nan
    pcrit = order[ok[-1]]
    return stats.t.isf(pcrit / 2, dof)


def fdr_threshold_one_sided(t, dof, q=0.05):
    p = stats.t.sf(t, dof)
    order = np.sort(p)
    n = len(p)
    ok = np.nonzero(order <= q * np.arange(1, n + 1) / n)[0]
    if len(ok) == 0:
        return np.nan
    return stats.t.isf(order[ok[-1]], dof)


def ols_t(XtX, XtY, YtY, n, c):
    """t of contrast c for every voxel from summed cross-products. Returns (t, dof)."""
    p = XtX.shape[0]
    iX = np.linalg.inv(XtX)
    beta = iX @ XtY
    rss = YtY - np.einsum("pv,pv->v", beta, XtY)
    dof = n - p
    s2 = np.maximum(rss, 1e-12) / dof
    se = np.sqrt(s2 * (c @ iX @ c))
    return (c @ beta) / se, dof


def ar2_glm_t(runs_X, runs_Y, c):
    """GLM with AR(2) prewhitening per voxel, as BrainVoyager's AR(2) correction (the
    localizer GLM, SI p. 5 l. 240-241): an OLS fit, AR(2) coefficients of each voxel's residuals
    (Yule-Walker, pooled over runs), then the data and design of each voxel filtered with them
    and refitted. runs_X: list of (n, p) designs; runs_Y: list of (n, V). Returns (t, dof)."""
    X = np.vstack(runs_X)
    Y = np.vstack(runs_Y)
    beta = np.linalg.lstsq(X, Y, rcond=None)[0]
    R = Y - X @ beta
    n_runs = len(runs_X)
    # residual autocovariances within runs
    g = np.zeros((3, Y.shape[1]))
    s = 0
    for Xr in runs_X:
        n = Xr.shape[0]
        r = R[s:s + n]
        for k in range(3):
            g[k] += np.einsum("tv,tv->v", r[k:], r[:n - k])
        s += n
    r1, r2 = g[1] / g[0], g[2] / g[0]
    a1 = r1 * (1 - r2) / (1 - r1 ** 2)
    a2 = (r2 - r1 ** 2) / (1 - r1 ** 2)
    cvec = np.stack([np.ones_like(a1), -a1, -a2])  # (3, V)
    p = X.shape[1]
    XtX = np.zeros((p, p, Y.shape[1]))
    XtY = np.zeros((p, Y.shape[1]))
    YtY = np.zeros(Y.shape[1])
    n_used = 0
    s = 0
    for Xr in runs_X:
        n = Xr.shape[0]
        Yr = Y[s:s + n]
        s += n
        # lagged pieces for t = 2..n-1
        Xl = [Xr[2 - k:n - k] for k in range(3)]
        Yl = [Yr[2 - k:n - k] for k in range(3)]
        for i in range(3):
            for j in range(3):
                w = cvec[i] * cvec[j]
                XtX += np.einsum("tp,tq->pq", Xl[i], Xl[j])[..., None] * w
                XtY += (Xl[i].T @ Yl[j]) * w
                YtY += np.einsum("tv,tv->v", Yl[i], Yl[j]) * w
        n_used += n - 2
    XtX = np.moveaxis(XtX, -1, 0)
    iX = np.linalg.inv(XtX)
    beta = np.einsum("vpq,qv->pv", iX, XtY)
    rss = YtY - np.einsum("pv,pv->v", beta, XtY)
    dof = n_used - p
    se = np.sqrt(np.maximum(rss, 1e-12) / dof * np.einsum("p,vpq,q->v", c, iX, c))
    return (c @ beta) / se, dof, (a1, a2)


def trough_to_peak(seg, rise):
    """SI p. 6 l. 264-268: where a rise is expected, the maximum of volumes 5 and 6 minus the
    minimum of volumes 1 and 2; where a fall is expected, the minimum of 5 and 6 minus the
    maximum of 1 and 2. seg: (..., 6)."""
    if rise:
        return np.max(seg[..., 4:6], -1) - np.min(seg[..., 0:2], -1)
    return np.min(seg[..., 4:6], -1) - np.max(seg[..., 0:2], -1)


# ---------------------------------------------------------------- per subject

def _prefetch(names):
    """Yield (name, image) while the next file downloads in a background thread."""
    ex = cf.ThreadPoolExecutor(1)
    futs = [None] * len(names)
    if names:
        futs[0] = ex.submit(load_nifti, names[0])
    for i, n in enumerate(names):
        img = futs[i].result()
        futs[i] = None
        if i + 1 < len(names):
            futs[i + 1] = ex.submit(load_nifti, names[i + 1])
        yield n, img
    ex.shutdown()


def localizer_design(k, n_vols, shift_vols=0):
    cond, dur = localizer_conditions(k)
    X, _ = design_from_conditions(cond, dur, [1, 2, 3], n_vols, shift_vols)
    return X  # central, left, right


def process_localizer(sub, log=print):
    """Both localizer runs of a subject: motion correction, the condition file of each run, and
    the AR(2) GLM t of the central condition."""
    names = [func_name(sub, ses, "motloc", r) for ses, r in runs_of(sub, "motloc")]
    imgs = [load_nifti(n) for n in names]
    A = imgs[0].affine
    data, means, fits, shifts_all = [], [], {}, []
    ref = None
    for i, img in enumerate(imgs):
        d = np.asarray(img.dataobj, dtype=np.float32)
        mean = d.mean(-1)
        if ref is None:
            ref, M = mean, np.eye(4)
        else:
            M, _, _ = register_rigid(ref, A, mean, img.affine, init_affine_moving=A)
        sh = estimate_translations(d, mean)
        shifts_all.append(sh)
        d = resample_run(d, M, sh, ref.shape)
        data.append(d)
        means.append(d.mean(0))
    brain = np.all([m > 0.1 * np.percentile(ref, 98) for m in means], 0)
    Ys = [psc_detrend(d[:, brain]) for d in data]
    n = Ys[0].shape[0]
    B = drift_basis(n)[:, 1:]
    for i, Y in enumerate(Ys):
        for k in (1, 2, 3, 4):
            X = np.column_stack([localizer_design(k, n), np.ones(n), B])
            beta, rss, *_ = np.linalg.lstsq(X, Y, rcond=None)
            r2 = 1 - rss / np.einsum("tv,tv->v", Y - Y.mean(0), Y - Y.mean(0))
            fits[(i + 1, k)] = float(np.percentile(r2, 99))
    chosen = [max((1, 2, 3, 4), key=lambda k: fits[(i + 1, k)]) for i in range(len(Ys))]
    Xs = [np.column_stack([localizer_design(k, n), np.ones(n)]) for k in chosen]
    t, dof, ar = ar2_glm_t(Xs, Ys, np.array([1.0, 0, 0, 0]))
    t_ols, dof_ols = ols_t(sum(X.T @ X for X in Xs), sum(X.T @ Y for X, Y in zip(Xs, Ys)),
                           sum(np.einsum("tv,tv->v", Y, Y) for Y in Ys), len(Xs) * n,
                           np.array([1.0, 0, 0, 0]))
    tmap = np.zeros(ref.shape, np.float32)
    tmap[brain] = t
    return dict(names=names, affine=A, mean=ref, brain=brain, fits=fits, chosen=chosen,
                t=tmap, dof=dof, t_ols=t_ols, dof_ols=dof_ols, n_vols=n,
                max_shift=[float(np.abs(s - s[0]).max()) for s in shifts_all],
                ar_median=(float(np.median(ar[0])), float(np.median(ar[1]))))


def process_physical(sub, loc, roi_fn, log=print, max_runs=None):
    """All physical motion runs of a subject on one reference grid (the mean of the first run of
    session 2, where the localizer was recorded). Per run: translation per volume and a rigid
    alignment of its mean to the reference, percent signal change and drift removal, the GLM
    cross-products of the criterion's design (horizontal, vertical, constant) and of the variant
    with a flicker predictor, and the time series of candidate ROI voxels.

    roi_fn(ref_mean, ref_affine) -> boolean mask on the reference grid of the voxels whose time
    series are kept (called once the reference exists)."""
    runs = runs_of(sub, "unambiguous")
    runs = [r for r in runs if r[0] == "02"] + [r for r in runs if r[0] == "01"]
    if max_runs:
        runs = runs[:max_runs]
    names = [func_name(sub, ses, "unambiguous", r) for ses, r in runs]
    cond, dur = physical_conditions()
    out = dict(runs=runs, names=names, per_run=[], reg_corr=[], max_shift=[], shape=None)
    ref = A_ref = keep = None
    t0 = time.time()
    for (ses, r), (name, img) in zip(runs, _prefetch(names)):
        d = np.asarray(img.dataobj, dtype=np.float32)
        img.uncache()
        n = d.shape[-1]
        mean = d.mean(-1)
        sh = estimate_translations(d, mean)
        if ref is None:
            ref, A_ref = mean, img.affine
            M, corr = np.eye(4), 1.0
            keep = roi_fn(ref, A_ref)
            out.update(ref=ref, affine=A_ref, keep=keep, shape=ref.shape,
                       header=img.header, zooms=img.header.get_zooms())
        else:
            M, corr, _ = register_rigid(ref, A_ref, mean, img.affine, init_affine_moving=A_ref)
        d = resample_run(d, M, sh, ref.shape)
        del img
        n_full = d.shape[0]
        roi_mean_full = d.reshape(n_full, -1)[:, keep.ravel()].mean(1)
        # The design spans 600 s, 300 volumes (unambiguous.py; SI p. 2 l. 169). Runs with more
        # volumes are analysed on their first 300; the notebook tests where the extra one is.
        n = N_PHYSICAL
        d = d[:n]
        rmean = d.mean(0)
        P = psc_detrend(d.reshape(n, -1))
        del d
        X3, _ = design_from_conditions(cond, dur, [1, 2, 3], n)
        X = np.column_stack([X3[:, :2], np.ones(n)])
        Xf = np.column_stack([X3, np.ones(n)])
        LXY, LYY = lagged_products(X, P)
        out["per_run"].append(dict(
            ses=ses, run=r, n_vols=n_full, roi_mean_full=roi_mean_full,
            mean=rmean.ravel().astype(np.float32),
            XtY=(X.T @ P), XtYf=(Xf.T @ P), YtY=np.einsum("tv,tv->v", P, P),
            LXY=LXY, LYY=LYY, roi_ts=P[:, keep.ravel()].copy()))
        out["reg_corr"].append(float(corr))
        out["max_shift"].append(float(np.abs(sh - sh[0]).max()))
        del P
        log(f"sub-{sub} ses-{ses} run-{r}: registration r = {corr:.3f}, "
            f"largest translation {out['max_shift'][-1]:.2f} voxels, {time.time() - t0:.0f} s")
    out["X"] = X
    out["Xf"] = Xf
    out["n_vols"] = n
    return out


def localizer_to_reference(loc, ref, A_ref):
    """Matrix from reference (slab) voxel to localizer voxel: the scanner coordinates of the two
    headers, fine-tuned by a rigid registration of the localizer mean to the slab mean. The paper
    registered both to the anatomy (SI p. 5 l. 220-224); a direct EPI-to-EPI registration is a
    simplification, stated as a deviation. The localizer is sampled on the slab grid by nearest
    neighbour, as the paper up-sampled it (SI p. 5 l. 223-224)."""
    M, corr, p = register_rigid(ref, A_ref, loc["mean"], loc["affine"])
    return M, corr, p


def sample_on_reference(vol, M, shape, order=0):
    return ndi.affine_transform(vol, M[:3, :3], M[:3, 3], output_shape=shape, order=order,
                                cval=0.0)


def slab_footprint_in_localizer(loc, ref, M):
    """Localizer voxels that the slab covers (its reference mean at least 12, the paper's mask
    rule, SI p. 5 l. 236), for the FDR set (a) of hmt-localizer-bilateral."""
    Mi = np.linalg.inv(M)
    inside = (ref >= 12).astype(np.float32)
    return ndi.affine_transform(inside, Mi[:3, :3], Mi[:3, 3], output_shape=loc["mean"].shape,
                                order=0, cval=0.0) > 0.5


# ---------------------------------------------------------------- claim measures

def physical_glm_t(per_run, idx, X, voxels=None, key="XtY", c=(1.0, -1.0, 0.0)):
    """t of horizontal > vertical from the runs `idx` (summed cross-products). Returns (t, dof)."""
    XtX = len(idx) * (X.T @ X)
    XtY = sum(per_run[i][key] for i in idx)
    YtY = sum(per_run[i]["YtY"] for i in idx)
    if voxels is not None:
        XtY, YtY = XtY[:, voxels], YtY[voxels]
    return ols_t(XtX, XtY, YtY, len(idx) * X.shape[0], np.asarray(c))


LAG_PAIRS = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]


def lagged_products(X, P):
    """Cross-products of one run's design and data at lags 0 to 2 over volumes 2 to n-1, from
    which the AR(2) GLM of any set of runs follows (physical_glm_t_ar2). X: (n, p); P: (n, V).
    Returns LXY (3, 3, p, V), X[t-i]'Y[t-j], and LYY (6, V), Y[t-i].Y[t-j] for LAG_PAIRS."""
    n = X.shape[0]
    Xf = X.astype(np.float32)
    Xl = [Xf[2 - k:n - k] for k in range(3)]
    Yl = [P[2 - k:n - k] for k in range(3)]
    LXY = np.stack([np.stack([Xl[i].T @ Yl[j] for j in range(3)]) for i in range(3)])
    LYY = np.stack([np.einsum("tv,tv->v", Yl[i], Yl[j]) for i, j in LAG_PAIRS])
    return LXY, LYY


def physical_glm_t_ar2(per_run, idx, X, voxels, c=(1.0, -1.0, 0.0)):
    """The GLM of physical_glm_t with AR(2) prewhitening per voxel, as ar2_glm_t does it
    (BrainVoyager's AR(2) correction, the variant the claims file names for the Experiment 1
    and 2 GLMs): an OLS fit of the runs `idx`, AR(2) coefficients of each voxel's residuals
    (Yule-Walker on the pooled residual autocovariances at lags 0 to 2 over volumes 2 to n-1),
    then the whitened refit. All from the lagged cross-products, so no time series is kept.
    Returns (t, dof)."""
    k = len(idx)
    n, p = X.shape
    beta = np.linalg.solve(k * (X.T @ X), sum(per_run[i]["XtY"] for i in idx)[:, voxels])
    Xl = [X[2 - j:n - j] for j in range(3)]
    LXX = k * np.array([[Xl[i].T @ Xl[j] for j in range(3)] for i in range(3)])
    LXY = sum(per_run[i]["LXY"][..., voxels].astype(np.float64) for i in idx)
    LYY = sum(per_run[i]["LYY"][:, voxels].astype(np.float64) for i in idx)

    def yy(i, j):
        return LYY[LAG_PAIRS.index((min(i, j), max(i, j)))]

    g = [yy(0, m) - np.einsum("pv,pv->v", beta, LXY[0, m]) - np.einsum("pv,pv->v", beta, LXY[m, 0])
         + np.einsum("pv,pq,qv->v", beta, LXX[0, m], beta) for m in range(3)]
    r1, r2 = g[1] / g[0], g[2] / g[0]
    a1 = r1 * (1 - r2) / (1 - r1 ** 2)
    a2 = (r2 - r1 ** 2) / (1 - r1 ** 2)
    cv = np.stack([np.ones_like(a1), -a1, -a2])  # (3, V)
    XtX = np.einsum("iv,jv,ijpq->vpq", cv, cv, LXX)
    XtY = np.einsum("iv,jv,ijpv->pv", cv, cv, LXY)
    YtY = sum(cv[i] * cv[j] * yy(i, j) for i in range(3) for j in range(3))
    iX = np.linalg.inv(XtX)
    b = np.einsum("vpq,qv->pv", iX, XtY)
    rss = YtY - np.einsum("pv,pv->v", b, XtY)
    dof = k * (n - 2) - p
    c = np.asarray(c)
    se = np.sqrt(np.maximum(rss, 1e-12) / dof * np.einsum("p,vpq,q->v", c, iX, c))
    return (c @ b) / se, dof


def glm_t(per_run, idx, X, voxels, glm):
    """t of horizontal > vertical under the GLM reading: 'ols' or 'ar2'."""
    if glm == "ar2":
        return physical_glm_t_ar2(per_run, idx, X, voxels)
    return physical_glm_t(per_run, idx, X, voxels)


def clusters(t, thr):
    """Horizontal cluster: t above the threshold; vertical cluster: t below minus the threshold
    (Results, paragraph 2: one threshold per subject for both preferences)."""
    if not np.isfinite(thr):
        return np.zeros(len(t), bool), np.zeros(len(t), bool)
    return t > thr, t < -thr


def period_segments(ts, t0_after, include_first):
    """Six-volume segments (12 s, SI p. 6 l. 257-258) of a cluster time course from each
    physical motion period. t0_after False: the first volume is the one during which the axis
    changes (reading a); True: the volume after it (reading b). include_first False: only
    periods that follow the other axis (reading a); True: also the first period of each block.
    Returns (segments (k, 6), axes (k,))."""
    segs, axes = [], []
    for onset, axis, first in physical_periods():
        if first and not include_first:
            continue
        v0 = int(round(onset / TR)) + (1 if t0_after else 0)
        if v0 + 6 <= len(ts):
            segs.append(ts[v0:v0 + 6])
            axes.append(axis)
    return np.array(segs), np.array(axes)


def loro_clusters(per_run, runs, X, roi_idx, fdr_set, glm, slab_thr):
    """Leave-one-run-out clusters for physical motion (SI p. 6 l. 259-263) over the runs `runs`:
    for each left-out run, clusters from the GLM ('ols' or 'ar2') of the other runs,
    thresholded by FDR over the ROI (fdr_set 'roi') or over the slab mask ('slab', threshold
    from slab_thr(glm, training runs)). roi_idx: indices of ROI voxels in the flattened grid.
    Returns [(left-out run, horizontal mask, vertical mask, threshold)]."""
    folds = []
    for k in runs:
        train = [i for i in runs if i != k]
        t, dof = glm_t(per_run, train, X, roi_idx, glm)
        thr = fdr_threshold(t, dof) if fdr_set == "roi" else slab_thr(glm, tuple(train))
        h, v = clusters(t, thr)
        folds.append((k, h, v, float(thr)))
    return folds


def loro_modulation(per_run, folds, t0_after, include_first):
    """Event-related measures of each left-out run in its fold's clusters (loro_clusters),
    the cluster means cut into periods. Returns a dict keyed (cluster, percept) of per-period
    trough-to-peak values, their fold labels, and the mean segment per fold, plus the cluster
    sizes and threshold per fold. per_run's roi_ts columns are the ROI voxels."""
    res = {(c, p): dict(vals=[], folds=[], era=[]) for c in "HV" for p in "HV"}
    sizes = []
    for k, h, v, thr in folds:
        sizes.append((int(h.sum()), int(v.sum()), thr))
        roi_ts = per_run[k]["roi_ts"]
        for c, m in (("H", h), ("V", v)):
            if m.sum() == 0:
                continue
            cts = roi_ts[:, m].mean(1)
            segs, axes = period_segments(cts, t0_after, include_first)
            for p, code in (("H", 1), ("V", 2)):
                s = segs[axes == code]
                rise = c == p
                res[(c, p)]["vals"] += list(trough_to_peak(s, rise))
                res[(c, p)]["folds"] += [k] * len(s)
                res[(c, p)]["era"].append(s.mean(0))
    return res, sizes


def summarize_modulation(res):
    """For each cluster and percept: (a) mean and standard error over periods; the mean and
    standard error over folds of the fold means; and (b) the trough-to-peak of the
    event-related average over folds."""
    out = {}
    for key, r in res.items():
        vals = np.array(r["vals"])
        folds = np.array(r["folds"])
        if len(vals) == 0:
            out[key] = dict(mean=np.nan, se_periods=np.nan, se_folds=np.nan, era=np.nan, n=0)
            continue
        fm = np.array([vals[folds == f].mean() for f in np.unique(folds)])
        era = np.mean(r["era"], 0)
        out[key] = dict(mean=float(vals.mean()),
                        se_periods=float(vals.std(ddof=1) / np.sqrt(len(vals))),
                        fold_mean=float(fm.mean()),
                        se_folds=float(fm.std(ddof=1) / np.sqrt(len(fm))) if len(fm) > 1 else np.nan,
                        era=float(trough_to_peak(era, key[0] == key[1])),
                        era_curve=era, n=len(vals))
    return out


def _r2(y, X):
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    r = y - X @ beta
    return 1 - (r @ r) / ((y - y.mean()) @ (y - y.mean()))


LATERAL_MM = (25.0, 30.0, 35.0)  # assumption: hMT+ lies lateral of early visual cortex


def lateral_map(brain, affine):
    """Distance (mm) of every localizer voxel from the midline, taken at the median scanner x
    of the brain voxels (a standard choice; NIfTI scanner space is RAS+), and its sign
    (+1 right hemisphere, -1 left)."""
    ijk = np.indices(brain.shape).reshape(3, -1)
    x = (affine[:3, :3] @ ijk + affine[:3, 3:4])[0].reshape(brain.shape)
    mid = float(np.median(x[brain]))
    return np.abs(x - mid), np.sign(x - mid), mid


def hemisphere_clusters(sig, lat, side, min_mm):
    """Significant localizer voxels at least `min_mm` from the midline, by hemisphere: their
    number, and the largest connected cluster (26-connectivity) with its mean distance from
    the midline."""
    out = {}
    for name, sgn in (("left", -1), ("right", 1)):
        m = sig & (side == sgn) & (lat >= min_mm)
        lab, n = ndi.label(m, structure=np.ones((3, 3, 3)))
        if n == 0:
            out[name] = dict(n_sig=0, largest=0, lateral_mm=np.nan)
            continue
        sizes = ndi.sum(m, lab, np.arange(1, n + 1))
        j = int(np.argmax(sizes)) + 1
        out[name] = dict(n_sig=int(m.sum()), largest=int(sizes[j - 1]),
                         lateral_mm=float(lat[lab == j].mean()), mask=lab == j)
    return out


def analyse_subject(sub, log=print, max_runs=None):
    """Everything the claims need from one subject, reduced to small arrays."""
    t0 = time.time()
    loc = process_localizer(sub, log)
    tb = loc["t"][loc["brain"]]
    R = dict(sub=sub, loc_fits=loc["fits"], loc_chosen=loc["chosen"], loc_dof=loc["dof"],
             loc_dof_ols=loc["dof_ols"], loc_max_shift=loc["max_shift"],
             loc_ar=loc["ar_median"], loc_n_vols=loc["n_vols"],
             loc_brain_voxels=int(loc["brain"].sum()))
    R["loc_thr"] = {"b_brain": fdr_threshold(tb, loc["dof"]),
                    "b_brain_one_sided": fdr_threshold_one_sided(tb, loc["dof"]),
                    "b_brain_ols": fdr_threshold(loc["t_ols"], loc["dof_ols"])}
    info = {}

    def roi_fn(ref, A):
        M, corr, p = localizer_to_reference(loc, ref, A)
        foot = slab_footprint_in_localizer(loc, ref, M) & loc["brain"]
        info.update(M=M, corr=corr, p=p, foot=foot)
        tf = loc["t"][foot]
        R["loc_thr"]["a_slab"] = fdr_threshold(tf, loc["dof"])
        R["loc_thr"]["a_slab_one_sided"] = fdr_threshold_one_sided(tf, loc["dof"])
        R["loc_slab_voxels"] = int(foot.sum())
        lo = np.nanmin([R["loc_thr"]["a_slab"], R["loc_thr"]["b_brain"]])
        return sample_on_reference((loc["t"] > lo).astype(np.float32), M, ref.shape) > 0.5

    ph = process_physical(sub, loc, roi_fn, log, max_runs)
    R["loc_to_slab_corr"] = info["corr"]
    R["loc_to_slab_params"] = info["p"]
    lat, side, mid = lateral_map(loc["brain"], loc["affine"])
    R["loc_clusters"] = {}
    lat_ref = sample_on_reference(lat.astype(np.float32), info["M"], ph["shape"], order=1).ravel()
    largest = {}
    for k in ("a_slab", "b_brain"):
        thr = R["loc_thr"][k]
        sig = (loc["t"] > thr) & loc["brain"]
        if k == "a_slab":
            sig &= info["foot"]
        R["loc_clusters"][k] = {D: hemisphere_clusters(sig, lat, side, D)
                                for D in (0.0,) + LATERAL_MM}
        R["loc_clusters"][k]["n_sig"] = int(sig.sum())
        # ROI reading "largest": the largest connected cluster of each hemisphere only
        for D in LATERAL_MM:
            c = R["loc_clusters"][k][D]
            both = np.zeros(loc["t"].shape, bool)
            for side_ in ("left", "right"):
                both |= c[side_].pop("mask", np.zeros(loc["t"].shape, bool))
            largest[(k, D)] = sample_on_reference(both.astype(np.float32), info["M"],
                                                  ph["shape"]).ravel() > 0.5
        for D in (0.0,):
            for side_ in ("left", "right"):
                R["loc_clusters"][k][D][side_].pop("mask", None)
    per_run, X, Xf = ph["per_run"], ph["X"], ph["Xf"]
    R["runs"] = [(r["ses"], r["run"], r["n_vols"]) for r in per_run]
    R["reg_corr"], R["max_shift"] = ph["reg_corr"], ph["max_shift"]
    mask = np.all([r["mean"] >= 12 for r in per_run], 0)
    slab_idx = np.nonzero(mask)[0]
    R["slab_voxels"] = int(mask.sum())
    tloc = sample_on_reference(loc["t"], info["M"], ph["shape"]).ravel()
    keep_idx = np.nonzero(ph["keep"].ravel())[0]
    n = len(per_run)
    allr = list(range(n))
    # Run sets: all runs (the criterion), and the session-2 runs only, recorded with the
    # localizer on the reference's session, which no session-to-session registration touches
    runsets = {"all": allr, "ses02": [i for i in allr if per_run[i]["ses"] == "02"]}
    slab_cache = {}

    def slab_thr(glm, train):
        if (glm, train) not in slab_cache:
            ts_, dof_ = glm_t(per_run, list(train), X, slab_idx, glm)
            slab_cache[(glm, train)] = fdr_threshold(ts_, dof_)
        return slab_cache[(glm, train)]

    R["phys"] = {}
    # a picture of the ROI readings on the reference mean: the slice of the thinnest axis
    # through the middle of the ROI, and the ROI voxels projected along that axis
    shape = ph["shape"]
    thin = int(np.argmin(shape))
    R["roi_pic"] = dict(mean=np.take(ph["ref"], shape[thin] // 2, axis=thin), rois={})
    for rk, D, kind in [(a, d, kd) for a in ("a_slab", "b_brain") for d in LATERAL_MM
                        for kd in ("all", "largest")]:
        roi = (tloc > R["loc_thr"][rk]) & mask & (lat_ref >= D)
        if kind == "largest":
            roi &= largest[(rk, D)]
        if D == 30.0:
            R["roi_pic"]["rois"][(rk, kind)] = roi.reshape(shape).any(thin)
        sel = np.isin(keep_idx, np.nonzero(roi)[0])
        roi_idx = keep_idx[sel]
        pr = [dict(r, roi_ts=r["roi_ts"][:, sel]) for r in per_run]
        P = dict(roi_voxels=int(roi.sum()), glm={}, mod={})
        tf, doff = physical_glm_t(pr, allr, Xf, roi_idx, key="XtYf", c=(1.0, -1.0, 0.0, 0.0))
        P["thr_flicker"], P["dof_flicker"] = fdr_threshold(tf, doff), doff
        for glm in ("ols", "ar2"):
            for rs, idx in runsets.items():
                t, dof = glm_t(pr, idx, X, roi_idx, glm)
                thr = {"roi": fdr_threshold(t, dof), "slab": slab_thr(glm, tuple(idx))}
                P["glm"][(glm, rs)] = dict(
                    dof=dof, thr=thr, n={fs: [int(c.sum()) for c in clusters(t, thr[fs])]
                                         for fs in thr},
                    t_range=(float(t.min()), float(t.max())) if len(t) else (np.nan, np.nan))
                if glm == "ols" and rs == "all":
                    t_main = t
                for fs in ("roi", "slab"):
                    folds = loro_clusters(pr, idx, X, roi_idx, fs, glm, slab_thr)
                    for ta in (False, True):
                        for inc in (False, True):
                            res, sizes = loro_modulation(pr, folds, ta, inc)
                            P["mod"][(glm, rs, fs, ta, inc)] = dict(
                                summary=summarize_modulation(res), sizes=sizes)
        thr_roi = P["glm"][("ols", "all")]["thr"]["roi"]
        t = t_main
        # clock and design checks on the ROI mean time course
        if rk == "b_brain" and D == 30.0 and kind == "all":
            cond, dur = physical_conditions()
            ys = [r["roi_ts"].mean(1) for r in pr]
            shifts = list(np.arange(-6, 6.5, 0.5))
            r2 = []
            for s in shifts:
                Xs, _ = design_from_conditions(cond, dur, [1, 2, 3], N_PHYSICAL, s)
                Xs = np.column_stack([Xs, np.ones(N_PHYSICAL)])
                r2.append(float(np.mean([_r2(y, Xs) for y in ys])))
            ct, dt = physical_text_conditions()
            Xc = np.column_stack([design_from_conditions(cond, dur, [1, 2, 3], N_PHYSICAL)[0],
                                  np.ones(N_PHYSICAL)])
            # code (80 s blocks) against text (40 s blocks) design: each design selects its own
            # clusters in the ROI (FDR over the ROI) and fits the difference of the cluster means
            design_fit = {}
            for lab_, (cc, dd) in (("code", (cond, dur)), ("text", (ct, dt))):
                Xd = np.column_stack([design_from_conditions(cc, dd, [1, 2], N_PHYSICAL)[0],
                                      np.ones(N_PHYSICAL)])
                XtYd = sum(Xd.T @ r["roi_ts"] for r in pr)
                YtYd = sum(np.einsum("tv,tv->v", r["roi_ts"], r["roi_ts"]) for r in pr)
                td, dofd = ols_t(len(pr) * (Xd.T @ Xd), XtYd, YtYd, len(pr) * N_PHYSICAL,
                                 np.array([1.0, -1.0, 0.0]))
                hd, vd = clusters(td, fdr_threshold(td, dofd))
                Xdiff = np.column_stack([Xd[:, 0] - Xd[:, 1], np.ones(N_PHYSICAL)])
                r2d = [_r2(r["roi_ts"][:, hd].mean(1) - r["roi_ts"][:, vd].mean(1), Xdiff)
                       for r in pr] if hd.sum() and vd.sum() else [np.nan]
                design_fit[lab_] = dict(n_h=int(hd.sum()), n_v=int(vd.sum()),
                                        r2=float(np.mean(r2d)))
            # H > V contrast in the clusters with the labels shifted: the cluster preference
            # should be strongest at shift 0 and reverse at 5 volumes (10 s)
            hv = []
            h, v = clusters(t, thr_roi)
            for s in shifts:
                Xs, _ = design_from_conditions(cond, dur, [1, 2], N_PHYSICAL, s)
                Xs = np.column_stack([Xs, np.ones(N_PHYSICAL)])
                th = [np.linalg.lstsq(Xs, r["roi_ts"][:, h].mean(1), rcond=None)[0] for r in pr]
                tv = [np.linalg.lstsq(Xs, r["roi_ts"][:, v].mean(1), rcond=None)[0] for r in pr]
                hv.append(float(np.mean([a[0] - a[1] for a in th]) -
                                np.mean([a[0] - a[1] for a in tv])))
            R["clock"] = dict(shifts=shifts, r2=r2, hv=hv, design_fit=design_fit)
            # where is the extra volume of runs with 301?
            extra = []
            for r in per_run:
                if r["n_vols"] > N_PHYSICAL:
                    y = r["roi_mean_full"]
                    fits = []
                    for off in range(r["n_vols"] - N_PHYSICAL + 1):
                        yy = y[off:off + N_PHYSICAL]
                        yy = psc_detrend(yy[:, None].astype(np.float32).copy())[:, 0]
                        fits.append(float(_r2(yy, Xc)))
                    extra.append((r["ses"], r["run"], fits))
            R["extra_volume"] = extra
        R["phys"][(rk, D, kind)] = P
    R["seconds"] = time.time() - t0
    log(f"sub-{sub} done in {R['seconds']:.0f} s")
    return R
