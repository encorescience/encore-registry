"""Loading and measures for OpenNeuro ds001378, snapshot 00003 (Mascalchi et al. 2018, SCA2 and controls).

Where each choice comes from. M1 to M7 are the shared methods in the opening comment of
claims/mascalchi-2018.yaml, which cite the paper; "assumption" and "standard choice" are the author's.

- Regions (M1). The paper used FreeSurfer 5.3 and edited brainstem and cerebellum by hand. Neither can be run
  here, so the labels come from SynthSeg 2.0 robust (Billot et al. 2023), the network FreeSurfer ships as
  `mri_synthseg --robust`, which gives FreeSurfer's label numbers. Its weights are read from FreeSurfer's own
  server by their SHA-256. ASSUMPTION: these labels stand in for the edited FreeSurfer ones.
- Head motion and eddy currents (M2). Affine, 12 degrees of freedom, each volume to the b0 image, as FDT's
  eddy_correct does, with SimpleITK and mutual information in place of FLIRT. Linear interpolation
  (eddy_correct's default). Gradient directions are rotated by the rotational part (Methods, DTI processing).
- Brain mask (M2). BET at its default threshold 0.5, in the Python version `brainextractor`, on the b0 image
  resampled to 2 mm cubes, which that version needs.
- Tensor (M2). RESTORE (Chang et al. 2005): nonlinear least squares, Geman-McClure reweighting where a residual
  passes 3 noise SDs, exclusion of those measurements, refit. Written here for all voxels at once.
- Noise level (M2, open). Main: from the residuals of a linear fit in the brain. Second: from the air around the
  head in the b0 image. Both are the subject's own images, as M2 asks. ASSUMPTION: the first is the main one,
  because with the second RESTORE leaves out a measurement in 40% of voxels (median over sessions), while its premise
  is that outliers are rare; air is also a poor guide to the noise in the brain with a phased-array coil. When: chosen
  on 2026-12-31 from two sessions (one patient, one control), whose histogram metrics under both levels had been seen,
  before the other sessions were processed and before any group comparison.
- CSF inside the labels. The network's labels of a shrunken cerebellum hold the CSF between its folia. Main: the
  labels as they are. Variant "without CSF": voxels darker on the T1 image than halfway between the medians of the
  lateral ventricles and the cerebral cortex are taken out. It shows how much the regions matter, as the paper's
  own were edited by hand. Two more cuts, a quarter and three quarters of the way up from the ventricles, show how the
  variant depends on the place of the cut.
- T1 to b0 (M4). Affine, 12 degrees of freedom, SimpleITK with mutual information in place of FLIRT.
- Histograms (M5). Bin widths and centers as M5 gives them.
- Voxels with no value (M5, open). ASSUMPTION: where the readings disagree, reading (c) decides, for every claim
  (ADOPTED below), because Figure 3b shows MD and RD empty at 0. When: chosen on 2026-12-31 after the results of all
  readings had been seen, so it is a post-hoc choice, and the notebook gives each outcome under (a) beside it.
"""
import gzip
import hashlib
import io
import os

import numpy as np
import requests

DATASET, TAG = "ds001378", "00003"          # OPENNEURO:ds001378, snapshot 00003
DOI = "10.18112/openneuro.ds001378.v00003"
API = "https://openneuro.org/crn/graphql"
ANNEX = "https://surfer.nmr.mgh.harvard.edu/pub/dist/freesurfer/repo/annex.git/annex/objects"
WEIGHTS = "SHA256E-s214606800--7bc30bf5c3d204f20c4a6cb5a283aedbcab6af1de927cda783f59b67d19cb01c.0.h5"

# FreeSurfer label numbers, in the order of the network's 33 outputs (synthseg_segmentation_labels_2.0.npy, sorted)
LABELS = np.array([0, 2, 3, 4, 5, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 24, 26, 28,
                   41, 42, 43, 44, 46, 47, 49, 50, 51, 52, 53, 54, 58, 60])
CORTEX_WM = [2, 3, 41, 42]
DEEP = [10, 11, 12, 13, 17, 18, 26, 28, 49, 50, 51, 52, 53, 54, 58, 60]   # with hippocampus, amygdala, ventral DC (M1 a)
CEREBELLUM, BRAINSTEM = [7, 8, 46, 47], [16]
REGIONS = {"cerebrum": CORTEX_WM + DEEP, "brainstem-cerebellum": CEREBELLUM + BRAINSTEM,
           "cerebrum, no deep GM": CORTEX_WM}

# where between the T1 signal of the ventricles (0) and of the cortex (1) a voxel stops counting as CSF
CSF_CUTS = {"without CSF, cut 0.25": 0.25, "without CSF": 0.5, "without CSF, cut 0.75": 0.75}

INDICES = ["MD", "FA", "AD", "RD", "MO"]
METRICS = ["median", "peak location", "peak height"]
CENTERS = {"MD": np.linspace(0, 5, 100), "AD": np.linspace(0, 5, 100), "RD": np.linspace(0, 5, 100),
           "FA": np.linspace(0, 1, 34), "MO": np.linspace(-1, 1, 25)}      # M5


# ---------------------------------------------------------------- reading
def get(url, tries=4):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=300)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise


def list_files():
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
         % (DATASET, TAG))
    r = requests.post(API, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def path(sub, ses, kind):
    folder = "anat" if kind.startswith("T1w") else "dwi"
    return f"{sub}/{ses}/{folder}/{sub}_{ses}_{kind}"


def nifti(files, name):
    import nibabel as nib
    img = nib.Nifti1Image.from_bytes(gzip.decompress(get(files[name]["urls"][0])))
    return nib.as_closest_canonical(img)


def gradients(files, sub, ses):
    t = lambda k: np.loadtxt(io.StringIO(get(files[path(sub, ses, k)]["urls"][0]).decode()))
    return t("dwi.bval"), t("dwi.bvec").T


# ---------------------------------------------------------------- registration
def to_sitk(a, affine):
    """A SimpleITK image in nibabel's RAS world. The affine's columns are orthogonal for these files."""
    import SimpleITK as sitk
    im = sitk.GetImageFromArray(np.ascontiguousarray(a.T.astype(np.float32)))
    zoom = np.linalg.norm(affine[:3, :3], axis=0)
    im.SetSpacing(zoom.tolist())
    im.SetDirection((affine[:3, :3] / zoom).ravel().tolist())
    im.SetOrigin(affine[:3, 3].tolist())
    return im


def register(fixed, moving, mask, dof=12, shrink=(4, 2, 1), smooth=(4, 2, 0), start=None):
    """Affine from fixed to moving world points that maximises Mattes mutual information over a mask.

    Every voxel of the mask is used, so there is no random sampling."""
    import SimpleITK as sitk
    sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)
    tx = sitk.AffineTransform(3) if dof == 12 else sitk.Euler3DTransform()
    idx = np.argwhere(sitk.GetArrayViewFromImage(mask) > 0).mean(0)[::-1]
    tx.SetCenter(fixed.TransformContinuousIndexToPhysicalPoint(idx.tolist()))
    if start is not None:
        tx.SetMatrix(start.GetMatrix())
        tx.SetCenter(start.GetCenter())
        tx.SetTranslation(start.GetTranslation())
    r = sitk.ImageRegistrationMethod()
    r.SetMetricAsMattesMutualInformation(32)
    r.SetMetricSamplingStrategy(r.NONE)
    r.SetMetricFixedMask(mask)
    r.SetInterpolator(sitk.sitkLinear)
    r.SetOptimizerAsRegularStepGradientDescent(1.0, 0.01, 60, relaxationFactor=0.5)
    r.SetOptimizerScalesFromPhysicalShift()
    r.SetShrinkFactorsPerLevel(list(shrink))
    r.SetSmoothingSigmasPerLevel(list(smooth))
    r.SmoothingSigmasAreSpecifiedInPhysicalUnitsOn()
    r.SetInitialTransform(tx, inPlace=True)
    r.Execute(fixed, moving)
    return tx, r.GetMetricValue()


def matrix(tx):
    """The 4 x 4 matrix of a SimpleITK affine or rigid transform."""
    m = np.array(tx.GetMatrix()).reshape(3, 3)
    c, t = np.array(tx.GetCenter()), np.array(tx.GetTranslation())
    out = np.eye(4)
    out[:3, :3], out[:3, 3] = m, t + c - m @ c
    return out


def rotation_of(m):
    """The rotational part of a 3 x 3 matrix (polar decomposition)."""
    u, _, v = np.linalg.svd(m)
    return u @ v


# ---------------------------------------------------------------- brain mask and noise
def bet(b0, affine):
    """BET at threshold 0.5 on the b0 image, on 2 mm cubes, brought back to the image's grid."""
    import contextlib
    import nibabel as nib
    from brainextractor import BrainExtractor
    from scipy import ndimage as ndi
    zoom = np.linalg.norm(affine[:3, :3], axis=0)
    n = np.round((np.array(b0.shape) - 1) * zoom / 2).astype(int) + 1
    grid = np.meshgrid(*[np.arange(k) * 2 / z for k, z in zip(n, zoom)], indexing="ij")
    iso = np.clip(ndi.map_coordinates(b0, grid, order=1), 0, None)
    with contextlib.redirect_stdout(io.StringIO()):
        ex = BrainExtractor(nib.Nifti1Image(iso.astype(np.float32), np.diag([2., 2, 2, 1])))
        ex.run()
        m = ex.compute_mask()
    back = np.meshgrid(*[np.arange(k) * z / 2 for k, z in zip(b0.shape, zoom)], indexing="ij")
    return ndi.map_coordinates(np.asarray(m, np.float32), back, order=1) >= 0.5


def noise_from_air(b0, mask):
    """Noise SD from the air: the voxels further than 20 mm from the brain mask with a signal above zero, in the
    lower half of their values. In air the magnitude is Rayleigh distributed, with median sigma * sqrt(2 ln 2);
    the median is taken after leaving out values above 3 times the first median (skin, eyes, ghosts)."""
    from scipy import ndimage as ndi
    far = ~ndi.binary_dilation(mask, iterations=10)
    v = b0[far & (b0 > 0)]
    v = v[v < 3 * np.median(v)]
    return float(np.median(v) / np.sqrt(2 * np.log(2)))


# ---------------------------------------------------------------- tensor
def design(bval, bvec):
    g, b = bvec, bval / 1000.0                                   # diffusivities in 10^-3 mm2/s
    return np.column_stack([np.ones(len(b)), -b * g[:, 0]**2, -b * g[:, 1]**2, -b * g[:, 2]**2,
                            -2 * b * g[:, 0] * g[:, 1], -2 * b * g[:, 0] * g[:, 2], -2 * b * g[:, 1] * g[:, 2]])


def _solve(X, y, w, p, iters=30):
    """Weighted Levenberg-Marquardt fit of y = exp(X p), for all voxels at once."""
    lam = np.full(len(y), 1e-3)
    f = np.exp(np.clip(p @ X.T, -50, 50))
    cost = (w * (y - f)**2).sum(1)
    live = np.ones(len(y), bool)
    for _ in range(iters):
        i = np.flatnonzero(live)
        if not len(i):
            break
        J = f[i][:, :, None] * X[None]
        JW = J * w[i][:, :, None]
        A = np.einsum("nij,nik->njk", JW, J)
        g = np.einsum("nij,ni->nj", JW, y[i] - f[i])
        d = np.einsum("njj->nj", A)
        A[:, np.arange(7), np.arange(7)] += lam[i][:, None] * d + 1e-9 * d.max(1, keepdims=True) + 1e-12
        step = np.linalg.solve(A, g[..., None])[..., 0]
        q = p[i] + step
        fq = np.exp(np.clip(q @ X.T, -50, 50))
        cq = (w[i] * (y[i] - fq)**2).sum(1)
        ok = cq <= cost[i]
        done = ok & (cost[i] - cq <= 1e-7 * cost[i])
        j = i[ok]
        p[j], f[j], cost[j] = q[ok], fq[ok], cq[ok]
        lam[i] = np.where(ok, lam[i] / 10, lam[i] * 10)
        live[i[done | (lam[i] > 1e8)]] = False
    return p, f


def linear_fit(X, y):
    """Weighted log-linear fit: the start of RESTORE, and the variant that decides nothing (M2)."""
    y = np.maximum(y, 1e-3)
    p = np.log(y) @ np.linalg.pinv(X).T
    w = np.exp(2 * np.clip(p @ X.T, -50, 50))
    A = np.einsum("ni,ij,ik->njk", w, X, X)
    A[:, np.arange(7), np.arange(7)] *= 1 + 1e-9
    return np.linalg.solve(A, np.einsum("ni,ij,ni->nj", w, X, np.log(y))[..., None])[..., 0]


def restore(X, y, sigma, start=None, rounds=10):
    """RESTORE (Chang, Jones and Pierpaoli 2005). Returns the parameters and the measurements left out per voxel."""
    p = (linear_fit(X, y) if start is None else start).copy()
    one = np.ones_like(y)
    p, f = _solve(X, y, one, p)
    out = np.zeros(len(y), int)
    bad = np.flatnonzero((np.abs(y - f) > 3 * sigma).any(1))
    if len(bad):
        yb, pb, fb = y[bad], p[bad].copy(), f[bad]
        for _ in range(rounds):                                  # Geman-McClure weights
            r = yb - fb
            c = 1.4826 * np.median(np.abs(r - np.median(r, 1, keepdims=True)), 1, keepdims=True)
            w = 1 / (r**2 + np.maximum(c, 1e-3)**2)
            w /= w.max(1, keepdims=True)
            old = fb
            pb, fb = _solve(X, yb, w, pb, 10)
            if np.abs(fb - old).max() < 0.01 * sigma:
                break
        keep = (np.abs(yb - fb) <= 3 * sigma).astype(float)
        keep[:, 0] = 1                                           # the only b0 image cannot be left out
        few = keep.sum(1) < 7                                    # too few left for a tensor: keep all
        keep[few] = 1
        p[bad], _ = _solve(X, yb, keep, pb)
        out[bad] = (keep == 0).sum(1)
    return p, out


def indices_of(p):
    """MD, FA, AD, RD and MO from tensor parameters (M3), with NaN where the fit failed."""
    D = p[:, [1, 4, 5, 4, 2, 6, 5, 6, 3]].reshape(-1, 3, 3)
    good = np.isfinite(D).all((1, 2))
    ev = np.full((len(p), 3), np.nan)
    ev[good] = np.linalg.eigvalsh(D[good])[:, ::-1]
    md = ev.mean(1)
    dev = ev - md[:, None]
    norm = np.sqrt((dev**2).sum(1))
    fa = np.clip(np.sqrt(1.5) * norm / np.sqrt((ev**2).sum(1)), 0, 1)
    mo = np.clip(3 * np.sqrt(6) * np.prod(dev / norm[:, None], axis=1), -1, 1)
    return dict(MD=md, FA=fa, AD=ev[:, 0], RD=ev[:, 1:].mean(1), MO=mo)


# ---------------------------------------------------------------- one session's diffusion data
def process_dwi(files, sub, ses):
    """Diffusion maps of one session, and the affine from its b0 image to its T1 image."""
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = "1"
    import SimpleITK as sitk
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        img = nifti(files, path(sub, ses, "dwi.nii.gz"))
        d, A = np.clip(img.get_fdata(dtype=np.float32), 0, None), img.affine
        bval, bvec = gradients(files, sub, ses)
        b0 = d[..., 0]
        mask = bet(b0, A)
        sigma = noise_from_air(b0, mask)
        fixed = to_sitk(b0, A)
        m = to_sitk(mask, A)
        m = sitk.Cast(m > 0.5, sitk.sitkUInt8)
        moved, mats = [b0], [np.eye(4)]
        g = bvec.copy()
        g[:, 0] *= -1 if np.linalg.det(A[:3, :3]) > 0 else 1     # bvecs are in FSL's radiological voxel axes
        R0 = rotation_of(A[:3, :3])
        for k in range(1, d.shape[3]):
            mov = to_sitk(d[..., k], A)
            tx, _ = register(fixed, mov, m, shrink=(4, 2), smooth=(4, 2))
            M = matrix(tx)
            mats.append(M)
            moved.append(np.clip(sitk.GetArrayFromImage(
                sitk.Resample(mov, fixed, tx, sitk.sitkLinear, 0.0)).T, 0, None))
            g[k] = R0.T @ rotation_of(M[:3, :3]).T @ R0 @ g[k]   # moving frame to b0 frame
        Y = np.stack(moved, -1)[mask].astype(float)
        X = design(bval, g)
        lin = linear_fit(X, Y)
        res = Y - np.exp(np.clip(lin @ X.T, -50, 50))
        sigma2 = float(1.4826 * np.median(np.abs(res[:, 1:])) * np.sqrt(len(bval) / (len(bval) - 7)))
        fits = {}
        dropped = {}
        for name, s in (("restore", sigma2), ("restore, air noise", sigma)):
            p, o = restore(X, Y, s, lin)
            fits[name], dropped[name] = p, o
        fits["linear"] = lin
        for p in fits.values():
            p[b0[mask] <= 0] = np.nan                            # no b0 signal, so no tensor: no value
        maps = {k: {n: v.astype(np.float32) for n, v in indices_of(p).items()} for k, p in fits.items()}
        t1 = nifti(files, path(sub, ses, "T1w.nii.gz"))
        t1d = np.clip(t1.get_fdata(dtype=np.float32), 0, None)
        mt = to_sitk(t1d, t1.affine)
        tr, mi0 = register(fixed, mt, m, dof=6)
        ta, mi = register(fixed, mt, m, start=tr)
        T = matrix(ta)
    return dict(sub=sub, ses=ses, affine=A, shape=b0.shape, mask=mask, maps=maps, b0_to_t1=T, mi=mi,
                rigid=matrix(tr), sigma=sigma2, sigma_air=sigma, n_dir=int((bval > 0).sum()),
                dropped={k: float((v > 0).mean()) for k, v in dropped.items()}, mats=np.array(mats), b0=b0)


# ---------------------------------------------------------------- segmentation
class Segmenter:
    """SynthSeg 2.0 robust: a U-Net to five tissue groups, a U-Net that cleans them, and a U-Net to 33 labels
    from the image and the cleaned groups (SynthSeg/predict_synthseg.py, build_model). Run in OpenVINO."""
    SHAPE = (160, 192, 160)

    def __init__(self):
        import h5py
        import openvino as ov
        md5 = hashlib.md5(WEIGHTS.encode()).hexdigest()
        raw = get(f"{ANNEX}/{md5[:3]}/{md5[3:6]}/{WEIGHTS}/{WEIGHTS}")
        assert hashlib.sha256(raw).hexdigest() in WEIGHTS, "the weights are not the file FreeSurfer names"
        self.w = {}

        def visit(name, o):
            if isinstance(o, h5py.Dataset):
                a = o[()]
                self.w[".".join(name[:-2].split("/")[-2:])] = a.transpose(4, 3, 0, 1, 2) if a.ndim == 5 else a
        with h5py.File(io.BytesIO(raw)) as f:
            f.visititems(visit)
        core = ov.Core()
        self.nets = [core.compile_model(self._graph(p, ch, skip), "CPU", {"INFERENCE_PRECISION_HINT": "f32"})
                     for p, ch, skip in (("unet", 1, 0), ("l2l", 5, 2), ("unet2", 6, 0))]
        self.w = None

    def _graph(self, p, channels, no_skip):
        import openvino as ov
        import openvino.opset13 as op
        W = self.w
        C = lambda a: op.constant(np.ascontiguousarray(a), dtype=np.float32)

        def conv(x, n, act=True):
            k = W[f"{p}_{n}.kernel"]
            r = [k.shape[2] // 2] * 3
            x = op.add(op.convolution(x, C(k), [1] * 3, r, r, [1] * 3), C(W[f"{p}_{n}.bias"].reshape(1, -1, 1, 1, 1)))
            return op.elu(x, 1.0) if act else x

        def norm(x, n):
            g, b, m, v = (W[f"{p}_{n}.{q}"].reshape(1, -1, 1, 1, 1)
                          for q in ("gamma", "beta", "moving_mean", "moving_variance"))
            s = g / np.sqrt(v + 1e-3)
            return op.add(op.multiply(x, C(s)), C(b - m * s))
        inp = x = op.parameter([1, channels, *self.SHAPE], np.float32)
        skips = []
        for l in range(5):
            x = conv(conv(x, f"conv_downarm_{l}_0"), f"conv_downarm_{l}_1")
            skips.append(x)
            x = norm(x, f"bn_down_{l}")
            if l < 4:
                x = op.max_pool(x, [2] * 3, [1] * 3, [0] * 3, [0] * 3, [2] * 3).output(0)
        for l in range(4):
            size = np.array([d // 2**(3 - l) for d in self.SHAPE], np.int64)
            x = op.interpolate(x, size, "nearest", "sizes", axes=np.array([2, 3, 4], np.int64),
                               coordinate_transformation_mode="asymmetric", nearest_mode="floor")
            if 3 - l >= no_skip:
                x = op.concat([skips[3 - l], x], 1)
            x = norm(conv(conv(x, f"conv_uparm_{5 + l}_0"), f"conv_uparm_{5 + l}_1"), f"bn_up_{l}")
        return ov.Model([conv(x, "likelihood", False)], [inp])

    def __call__(self, t1):
        """FreeSurfer labels on the T1 image's grid (closest canonical orientation, 1 mm)."""
        from scipy import ndimage as ndi
        d = t1.get_fdata(dtype=np.float32)
        X, Y, Z = self.SHAPE
        v = d.mean((1, 2))
        x0 = int(np.clip(round((v * np.arange(len(v))).sum() / v.sum()) - X // 2, 0, d.shape[0] - X))
        back = np.flatnonzero(d.mean((0, 2)) > 20)[0]            # back of the head
        y0 = int(np.clip(back - 6, 0, d.shape[1] - Y))
        c = d[x0:x0 + X, y0:y0 + Y, :Z]
        lo, hi = np.percentile(c, [0.5, 99.5])
        c = np.clip((c - lo) / (hi - lo), 0, 1).astype(np.float32)[None, None]
        hot = lambda a: np.eye(5, dtype=np.float32)[a[0].argmax(0)].transpose(3, 0, 1, 2)[None].copy()
        groups = hot(self.nets[1](hot(self.nets[0](c)[0]))[0])
        lab = LABELS[self.nets[2](np.concatenate([c, groups], 1))[0][0].argmax(0)]
        # the largest connected piece of each region, as SynthSeg's own postprocessing keeps it
        for ids in (REGIONS["cerebrum"] + [4, 5, 43, 44, 14], CEREBELLUM + BRAINSTEM):
            m = np.isin(lab, ids)
            cc, n = ndi.label(m)
            if n > 1:
                lab[m & (cc != np.bincount(cc[m]).argmax())] = 0
        out = np.zeros(d.shape, np.int16)
        out[x0:x0 + X, y0:y0 + Y, :Z] = lab
        return out


def region_masks(labels, t1, s):
    """Region masks on the b0 grid: (a) nearest neighbour, (b) trilinear kept at 0.5 or more (M4), and the
    nearest-neighbour masks without the voxels that look like CSF on the T1 image."""
    from scipy import ndimage as ndi
    vox = np.linalg.inv(t1.affine) @ s["b0_to_t1"] @ s["affine"]
    ijk = np.indices(s["shape"]).reshape(3, -1)
    xyz = (vox[:3, :3] @ ijk + vox[:3, 3:])
    near = ndi.map_coordinates(labels, xyz, order=0, cval=0).reshape(s["shape"])
    d = t1.get_fdata(dtype=np.float32)
    csf, gm = np.median(d[np.isin(labels, [4, 43])]), np.median(d[np.isin(labels, [3, 42])])
    tissue = {name: ndi.map_coordinates(np.where(d > csf + f * (gm - csf), labels, 0), xyz, order=0, cval=0)
              .reshape(s["shape"]) for name, f in CSF_CUTS.items()}
    out = {}
    for name, ids in REGIONS.items():
        m = np.isin(labels, ids)
        out[name] = {"nearest": np.isin(near, ids), **{k: np.isin(v, ids) for k, v in tissue.items()},
                     "trilinear": ndi.map_coordinates(m.astype(np.float32), xyz, order=1).reshape(s["shape"]) >= 0.5}
    return out


# ---------------------------------------------------------------- everything
def _job(a):
    return process_dwi(*a)


def all_dwi(files, sessions, workers=4, kernel="Haswell"):
    """process_dwi for every (subject, session), four at a time.

    kernel: the OpenBLAS kernel. Left to itself OpenBLAS picks one for the processor, the last digits then differ from
    machine to machine, BET's surface amplifies them to some hundred voxels, and the registrations follow the mask.
    The main run fixes Haswell, which every x86-64 processor since about 2015 runs. A second kernel gives a measure of
    this numerical spread."""
    os.environ["OPENBLAS_CORETYPE"] = kernel                     # read by the new processes when they load NumPy
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        return {(r["sub"], r["ses"]): r for r in ex.map(_job, [(files, *k) for k in sessions])}


def add_regions(files, data, again=None):
    """Segments every T1 image and adds the region masks and label volumes (ml) to each session, in place.
    again: sessions processed a second time, which get the same labels through their own registration."""
    seg = Segmenter()
    for (sub, ses), s in data.items():
        t1 = nifti(files, path(sub, ses, "T1w.nii.gz"))
        lab = seg(t1)
        s["regions"] = region_masks(lab, t1, s)
        if again and (sub, ses) in again:
            again[(sub, ses)]["regions"] = region_masks(lab, t1, again[(sub, ses)])
        ml = np.bincount(lab[lab > 0], minlength=61) * float(np.prod(t1.header.get_zooms()[:3])) / 1000
        s["volumes"] = {"cerebrum": ml[REGIONS["cerebrum"]].sum(), "cerebellum": ml[CEREBELLUM].sum(),
                        "brainstem": ml[BRAINSTEM].sum(), "ventricles": ml[[4, 5, 43, 44]].sum(),
                        "intracranial": ml.sum()}


# ---------------------------------------------------------------- histograms
def histogram(v, index):
    """Fraction of voxels in each bin; values beyond the ends go to the end bins (M5)."""
    c = CENTERS[index]
    k = np.clip(np.round((v - c[0]) / (c[1] - c[0])), 0, len(c) - 1).astype(int)
    return np.bincount(k, minlength=len(c)) / len(v)


def region_values(s, region_mask, fit, index, voxels):
    """The voxel values of a region. voxels: 'all' (M5 a), 'tensor' (M5 b) or 'mixed' (M5 c)."""
    vals = np.zeros(s["shape"], np.float32)
    vals[s["mask"]] = np.nan_to_num(s["maps"][fit][index])       # no value (outside BET, or no b0 signal) is zero
    if voxels == "tensor":
        has = np.zeros(s["shape"], bool)
        has[s["mask"]] = np.isfinite(s["maps"][fit]["MD"])
        return vals[region_mask & has]
    v = vals[region_mask]
    return v[v > 0] if voxels == "mixed" and index in ("MD", "AD", "RD") else v


def metrics(v, index):
    h = histogram(v, index)
    k = int(h.argmax())
    return float(np.median(v)), float(CENTERS[index][k]), float(h[k]), h


# ---------------------------------------------------------------- the readings of the open details, and the tests
# M1 to M5: the first is the main one; the others change one thing each. The last two decide no outcome.
READINGS = {
    "main": {},
    "M1 b, cerebrum without deep GM": dict(cerebrum="cerebrum, no deep GM"),
    "M2, noise level from air": dict(fit="restore, air noise"),
    "M4 b, trilinear masks": dict(mask="trilinear"),
    "M5 b, voxels with a tensor": dict(voxels="tensor"),
    "M5 c, MD AD RD above zero": dict(voxels="mixed"),
    "variant, linear fit": dict(fit="linear"),
    "variant, without CSF": dict(mask="without CSF"),
}
DECIDING = [r for r in READINGS if not r.startswith("variant")]
ADOPTED = "M5 c, MD AD RD above zero"      # decides where the readings disagree (docstring, voxels with no value)
BC, CER = "brainstem-cerebellum", "cerebrum"
ALL30 = [(r, i, m) for r in (CER, BC) for i in INDICES for m in METRICS]


def measure(data, fit="restore", mask="nearest", voxels="all", cerebrum=CER):
    """One row per session with the 30 metrics, and the histograms, under one reading."""
    import pandas as pd
    rows, hists = {}, {}
    for key, s in data.items():
        for region in (CER, BC):
            m = s["regions"][cerebrum if region == CER else region][mask]
            for i in INDICES:
                *three, h = metrics(region_values(s, m, fit, i, voxels), i)
                hists[(*key, region, i)] = h
                for name, v in zip(METRICS, three):
                    rows.setdefault(key, {})[(region, i, name)] = v
    t = pd.DataFrame.from_dict(rows, orient="index")
    t.index = pd.MultiIndex.from_tuples(t.index, names=["sub", "ses"])
    return t[ALL30], hists


def change(t, years=None):
    """Follow-up minus baseline, per year when the years between are given (M6)."""
    d = t.xs("ses-02", level="ses") - t.xs("ses-01", level="ses")
    return d if years is None else d.div(years.reindex(d.index), axis=0)


def mann_whitney(a, b):
    """Two-sided; exact where there are no ties, otherwise the normal approximation corrected for ties (M6)."""
    from scipy.stats import mannwhitneyu
    a, b = np.asarray(a), np.asarray(b)
    both = np.concatenate([a, b])
    if np.ptp(both) == 0:
        return 1.0
    return float(mannwhitneyu(a, b, method="exact" if len(np.unique(both)) == len(both) else "asymptotic").pvalue)


def holm(p):
    """Holm-Bonferroni adjusted p-values."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = np.minimum(np.maximum.accumulate(p[o] * (len(p) - np.arange(len(p)))), 1)
    out = np.empty(len(p))
    out[o] = q
    return out


def group_tests(base, rate, patients):
    """Group medians and Mann-Whitney tests of the 30 baseline values and the 30 rates, corrected in the three
    families of M6: (a) the 30 of one analysis, (b) the 15 of one region in one analysis, (c) all 60."""
    import pandas as pd
    out = []
    for name, t in (("baseline", base), ("rate", rate)):
        for c in ALL30:
            x = t[c]
            sca = x.index.isin(patients)
            out.append(dict(analysis=name, region=c[0], index=c[1], metric=c[2], controls=x[~sca].median(),
                            SCA2=x[sca].median(), p=mann_whitney(x[sca], x[~sca])))
    r = pd.DataFrame(out)
    r["a"] = r.groupby("analysis")["p"].transform(holm)
    r["b"] = r.groupby(["analysis", "region"])["p"].transform(holm)
    r["c"] = holm(r["p"])
    return r.set_index(["analysis", "region", "index", "metric"])


def zlib_seed(claim, plus=0):
    """The protocol's seed for a claim of this paper. The made-up voxels of the data check and the resampling of the
    SRM use one. No outcome rests on a random draw."""
    import zlib
    return zlib.crc32(f"mascalchi-2018/{claim}".encode()) + plus
