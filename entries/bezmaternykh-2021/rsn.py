"""Loading, preprocessing, group ICA and connectivity for Bezmaternykh et al. 2021.

Data. OpenNeuro ds002748 snapshot 1.0.5 (study 1) and ds003007 snapshot 1.0.1 (study 2), read as
streams from the addresses pinned to each snapshot. Nothing is written to disk by this module; the
registration library (ANTs) passes its small transform files through its own temporary folder.

Where each parameter comes from. "M" and "O" numbers are those of claims/bezmaternykh-2021.yaml.
- First 5 volumes dropped, order of steps, 2 mm grid, 8 mm smoothing. Methods 2.3 (M2).
- SPM12 needs MATLAB, so its steps are re-implemented (deviation). Realignment follows the defaults of
  spm_realign (first image, then mean; 5 mm smoothing, 4 mm sampling). Slice timing uses
  the dataset's SliceTiming (O2 a) and a Fourier shift as spm_slice_timing does. The reference slice,
  the middle one, is a standard choice; it shifts every component alike.
- Normalisation (O2). "t1", the mean functional image to the anatomical one (rigid), and that to the MNI
  template (affine and SyN); "epi", the mean functional image to SPM12's EPI template directly.
- ICA (O3). GIFT is read, not run. Source of its defaults, trendscenter/gift at commit aee3027:
  default mask (voxels at or above the image mean in the first image of every session), two reduction
  steps with round(1.5 x components) first, GICA back-reconstruction, ICASSO with 5 RandInit runs, Infomax
  constants of icatb_runica, intensity normalization as in icatb_preproc_data, minimal description length as in
  icatb_estimate_dimension.
- Detrending. GIFT detrends fMRI time courses when it reads them (DETRENDNUMBER 3). The paper does not say, but
  its share of data kept by the motion rule (85.8%) is only near ours with it. Assumption.
- Lag (O6 a). The FNC toolbox is no longer served. GIFT carries its lag code and defaults ("Same as in the
  FNC toolbox", icatb_defaults.m), 3 s in 25 steps.
"""
from __future__ import annotations

import gzip
import io
import json
import os
import time
import urllib.request
import warnings
import zlib

for _v in ("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ.setdefault("ANTS_RANDOM_SEED", "1")

import nibabel as nib
import numpy as np
import pandas as pd
from scipy import fft as sfft
from scipy import ndimage as ndi

STUDY1, STUDY2 = ("ds002748", "1.0.5"), ("ds003007", "1.0.1")
KEY = "bezmaternykh-2021"
DROP, TR = 5, 2.5
KEEP = 45            # principal components of each session carried from the workers (the ICA uses 30 or 26)
SPM = "https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8/"
FMRIB = "https://www.fmrib.ox.ac.uk/datasets/brainmap+rsns/PNAS_Smith09_rsn10.nii.gz"
TFLOW = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
# order of the ten maps of Smith et al. 2009, as the FMRIB page lists them
RSN = ["medial visual", "occipital pole", "lateral visual", "DMN", "cerebellum", "sensorimotor", "audial",
       "executive control", "right frontoparietal", "left frontoparietal"]


def seed_of(claim: str) -> int:
    """The protocol's seed for a claim."""
    return zlib.crc32(f"{KEY}/{claim}".encode())


# ------------------------------------------------------------------ reading

def fetch(url: str, tries: int = 5) -> bytes:
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def snapshot(dataset: str, tag: str) -> dict:
    """{path: {size, id, url}} of a pinned snapshot, from OpenNeuro's GraphQL API."""
    q = ('query { snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (dataset, tag))
    req = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        files = json.load(r)["data"]["snapshot"]["files"]
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0]) for f in files if f["urls"]}


def nifti(url: str) -> nib.Nifti1Image:
    """A NIfTI file read into memory."""
    raw = fetch(url)
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    return nib.Nifti1Image.from_bytes(raw)


# ------------------------------------------------------------------ templates on one 2 mm MNI grid

def _on_grid(img, shape, affine, order=1, vol=None):
    d = np.asarray(img.dataobj, np.float32)
    if vol is not None:
        d = d[..., vol]
    m = np.linalg.inv(img.affine) @ affine
    return ndi.affine_transform(np.squeeze(d), m[:3, :3], m[:3, 3], output_shape=shape, order=order)


def templates() -> dict:
    """MNI template, tissue maps, SPM labels and FMRIB maps on the 91 x 109 x 91 grid at 2 mm."""
    t1 = nifti(TFLOW + "T1w.nii.gz")
    shape, aff = t1.shape[:3], t1.affine
    out = dict(shape=shape, affine=aff, t1=np.asarray(t1.dataobj, np.float32),
               brain=ndi.binary_fill_holes(np.asarray(nifti(TFLOW + "desc-brain_mask.nii.gz").dataobj) > 0),
               epi=_on_grid(nifti(SPM + "toolbox/OldNorm/EPI.nii"), shape, aff))
    for k in ("grey", "white", "csf"):
        out[k] = _on_grid(nifti(SPM + f"toolbox/OldSeg/{k}.nii"), shape, aff)
    rsn = nifti(FMRIB)
    out["rsn"] = np.stack([_on_grid(rsn, shape, aff, vol=v) for v in range(10)])
    out["labels"] = _on_grid(nifti(SPM + "tpm/labels_Neuromorphometrics.nii"), shape, aff, order=0).astype(int)
    xml = fetch(SPM + "tpm/labels_Neuromorphometrics.xml").decode()
    import re
    out["label_names"] = {n.strip(): int(i) for i, n in
                          re.findall(r"<index>\s*(\d+)\s*</index>\s*<name>([^<]*)</name>", xml)}
    return out


# ------------------------------------------------------------------ preprocessing of one session

def _rigid(p):
    """World rigid transform of three shifts (mm) and three angles (rad), in the order of spm_matrix."""
    x, y, z, a, b, c = p
    rx = np.array([[1, 0, 0], [0, np.cos(a), np.sin(a)], [0, -np.sin(a), np.cos(a)]])
    ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
    rz = np.array([[np.cos(c), np.sin(c), 0], [-np.sin(c), np.cos(c), 0], [0, 0, 1]])
    m = np.eye(4)
    m[:3, :3] = rx @ ry @ rz
    m[:3, 3] = x, y, z
    return m


def _angles(m):
    """The six parameters of a rigid matrix (inverse of _rigid)."""
    r = m[:3, :3]
    b = np.arcsin(np.clip(r[0, 2], -1, 1))
    return np.array([*m[:3, 3], np.arctan2(r[1, 2], r[2, 2]), b, np.arctan2(r[0, 1], r[0, 0])])


def realign(vols, aff):
    """Rigid realignment as spm_realign estimates it: to the first image, then to the mean.

    Returns the world matrices T with image_i(T_i x) matching the reference at x."""
    vox = np.sqrt((aff[:3, :3] ** 2).sum(0))
    sig = 5 / 2.3548 / vox
    sm = np.stack([ndi.gaussian_filter(v, sig) for v in vols])
    step = np.maximum(np.round(4 / vox).astype(int), 1)
    ijk = np.stack(np.meshgrid(*[np.arange(1, n - 1, s) for n, s in zip(vols.shape[1:], step)], indexing="ij"),
                   -1).reshape(-1, 3).astype(float)
    xyz = ijk @ aff[:3, :3].T + aff[:3, 3]
    centre = xyz.mean(0)
    inv = np.linalg.inv(aff)
    C, Ci = np.eye(4), np.eye(4)
    C[:3, 3], Ci[:3, 3] = centre, -centre

    def fit(ref, T0, iters):
        g = np.stack([ndi.map_coordinates(gr, ijk.T, order=1) for gr in np.gradient(ref)], 1) @ inv[:3, :3]
        r0 = ndi.map_coordinates(ref, ijk.T, order=1)
        keep = r0 > 0.3 * r0.max() * 0.5
        q = xyz - centre
        J = np.column_stack([g, *[(g * (q @ (np.asarray(d).T))).sum(1) for d in (
            [[0, 0, 0], [0, 0, 1], [0, -1, 0]], [[0, 0, 1], [0, 0, 0], [-1, 0, 0]],
            [[0, 1, 0], [-1, 0, 0], [0, 0, 0]])]])
        out = []
        for i in range(len(sm)):
            T = T0[i].copy() if i < len(T0) else out[-1].copy()
            for _ in range(iters):
                y = (T @ np.c_[xyz, np.ones(len(xyz))].T)[:3].T
                c = (y @ inv[:3, :3].T + inv[:3, 3]).T
                v = ndi.map_coordinates(sm[i], c, order=1, cval=np.nan)
                ok = keep & np.isfinite(v)
                A = np.column_stack([J[ok], r0[ok]])
                sol = np.linalg.lstsq(A.T @ A, A.T @ v[ok], rcond=None)[0]
                d = -sol[:6] / sol[6]
                T = T @ C @ _rigid(d) @ Ci
                if np.abs(d[:3]).max() < 1e-3 and np.abs(d[3:]).max() < 1e-5:
                    break
            out.append(T)
        return out

    T = fit(sm[0], [np.eye(4)], 12)
    grid = _grid(vols.shape[1:])
    mean = np.mean([_resample(sm[i], inv @ T[i] @ aff, grid, 1) for i in range(len(sm))], 0)
    T = fit(mean, T, 8)
    first = np.linalg.inv(T[0])
    return [t @ first for t in T], T


def _grid(shape):
    return np.indices(shape, dtype=np.float32).reshape(3, -1)


def _resample(vol, m, grid, order):
    c = m[:3, :3] @ grid + m[:3, 3:4]
    return ndi.map_coordinates(vol, c, order=order, mode="nearest").reshape(vol.shape)


def slice_timing(vols, times, tr=TR):
    """Shift each slice's time course to the middle slice's time, by Fourier phase as spm_slice_timing."""
    ref = np.sort(times)[len(times) // 2]
    n = vols.shape[0]
    pad = 2 ** int(np.ceil(np.log2(n + 8)))
    out = np.empty_like(vols)
    f = np.fft.rfftfreq(pad)
    for k, t in enumerate(times):
        x = vols[..., k]
        ramp = np.linspace(0, 1, pad - n, dtype=np.float32)[:, None, None]
        y = np.concatenate([x, x[-1:] * (1 - ramp) + x[:1] * ramp])
        shift = (ref - t) / tr
        out[..., k] = np.fft.irfft(np.fft.rfft(y, axis=0) * np.exp(2j * np.pi * f * shift)[:, None, None],
                                   pad, axis=0)[:n]
    return out


def _ants(arr, aff):
    import ants
    a = np.diag([-1, -1, 1, 1.0]) @ aff
    sp = np.sqrt((a[:3, :3] ** 2).sum(0))
    u, _, vt = np.linalg.svd(a[:3, :3] / sp)
    return ants.from_numpy(np.asarray(arr, np.float32), origin=list(a[:3, 3]), spacing=list(sp), direction=u @ vt)


def _coords(chain, fixed):
    """World (RAS) coordinates in the moving image of every voxel of the fixed grid."""
    import ants
    n = 41
    aff = np.array([[20, 0, 0, -400], [0, 20, 0, -400], [0, 0, 20, -400], [0, 0, 0, 1.0]])
    g = np.indices((n, n, n)) * 20.0 - 400
    return np.stack([ants.apply_transforms(fixed, _ants(g[c], aff), transformlist=chain,
                                           interpolator="linear").numpy().ravel() for c in range(3)])


def _placed_r(vol, aff, tpl, name):
    """Correlation of a volume with a template over the brain when only the headers place it."""
    m = np.linalg.inv(aff) @ tpl["affine"]
    v = ndi.affine_transform(np.asarray(vol, np.float32), m[:3, :3], m[:3, 3], output_shape=tpl["shape"], order=1)
    return float(np.corrcoef(v[tpl["brain"]], tpl[name][tpl["brain"]])[0, 1])


PLANES = (45, 42, 56)        # voxel indices of the sagittal and two axial planes kept for the registration figure


def _planes(vol):
    x, z1, z2 = PLANES
    return [np.asarray(q, np.float32) for q in (vol[x], vol[:, :, z1], vol[:, :, z2])]


def normalise(mean_epi, aff, t1_url, tpl):
    """For each reading of O2, world coordinates in the functional image of each MNI voxel."""
    import ants
    epi = _ants(mean_epi, aff)
    b = tpl["brain"]
    # how well the headers alone place the images, before any registration
    qc = {"epi_before_r": _placed_r(mean_epi, aff, tpl, "epi")}
    out = {}
    if t1_url:
        img = nifti(t1_url)
        d = np.nan_to_num(np.squeeze(np.asarray(img.dataobj, np.float32)))
        vox = np.sqrt((img.affine[:3, :3] ** 2).sum(0))
        t1 = ants.resample_image(_ants(ndi.gaussian_filter(d, 0.7 / vox), img.affine), (2, 2, 2), False, 0)
        # the deposited anatomical images are already skull-stripped, so the template is too
        fixed = _ants(tpl["t1"] * tpl["brain"], tpl["affine"])
        rig = ants.registration(t1, epi, type_of_transform="Rigid", aff_metric="mattes", random_seed=1)
        syn = ants.registration(fixed, t1, type_of_transform="SyN", syn_metric="mattes",
                                reg_iterations=(40, 20, 5), random_seed=1)
        out["t1"] = _coords(syn["fwdtransforms"] + rig["fwdtransforms"], fixed)
        qc["t1_before_r"] = _placed_r(d, img.affine, tpl, "t1")
        qc["t1_slices"] = _planes(syn["warpedmovout"].numpy())
        qc["t1_stripped"] = float((d <= 0).mean())
        qc["t1_template_r"] = float(np.corrcoef(syn["warpedmovout"].numpy()[b], tpl["t1"][b])[0, 1])
    fixed = _ants(tpl["epi"], tpl["affine"])
    vox = np.sqrt((aff[:3, :3] ** 2).sum(0))
    sm = _ants(ndi.gaussian_filter(mean_epi, 8 / 2.3548 / vox), aff)
    reg = ants.registration(fixed, sm, type_of_transform="SyN", syn_metric="mattes", reg_iterations=(40, 20, 0),
                            random_seed=1)
    out["epi"] = _coords(reg["fwdtransforms"], fixed)
    return out, qc


def session(job):
    """One functional run, preprocessed and reduced. job = (key, bold url, anatomical url, templates, times, mdl)."""
    key, url, t1_url, tpl, times, want_mdl = job[:6]
    keep_mean = len(job) > 6
    warnings.filterwarnings("ignore")
    clock = time.time()
    img = nifti(url)
    vols = np.moveaxis(np.asarray(img.dataobj, np.float32), 3, 0)[DROP:]
    aff = img.affine
    raw_mean = vols.mean((1, 2, 3))
    T, Tm = realign(vols, aff)
    motion = np.array([_angles(t) for t in T])
    inv, grid = np.linalg.inv(aff), _grid(vols.shape[1:])
    vols = np.stack([_resample(v, inv @ t @ aff, grid, 3) for v, t in zip(vols, Tm)])
    vols = slice_timing(vols, times)
    mean = vols.mean(0)
    t_native = time.time() - clock
    maps, qc = normalise(mean, aff, t1_url, tpl)
    t_reg = time.time() - clock
    out = dict(key=key, motion=motion, raw_mean=raw_mean, qc=qc, n=len(vols), data={})
    brain = tpl["brain"]
    for name, xyz in maps.items():
        c = (inv[:3, :3] @ xyz + inv[:3, 3:4]).astype(np.float32)
        inside = np.all((c > -0.5) & (c < np.array(vols.shape[1:])[:, None] - 0.5), 0)
        idx = np.flatnonzero(inside)
        Y = np.zeros((len(vols), brain.sum()), np.float32)
        first = None
        for i, v in enumerate(vols):
            w = np.zeros(brain.size, np.float32)
            w[idx] = ndi.map_coordinates(v, c[:, idx], order=1, mode="nearest")
            w = ndi.gaussian_filter(w.reshape(brain.shape), 8 / 2.3548 / 2, truncate=3)
            if i == 0:
                first = w >= w.mean()
            Y[i] = w[brain]
        m = Y.mean(0)
        qc[f"{name}_epi_template_r"] = float(np.corrcoef(m, tpl["epi"][brain])[0, 1])
        whole = np.zeros(brain.shape, np.float32)
        whole[brain] = m
        qc[f"{name}_epi_slices"] = _planes(whole)
        ok = first[brain] & (m > 0)
        full = np.zeros(brain.shape, bool)
        full[brain] = ok
        if want_mdl:                                               # GIFT estimates from the images as they are
            out[f"mdl_{name}"] = mdl(Y[:, ok].T.astype(float), full)
        Y *= 100 / np.where(m > 0, m, np.inf)                      # intensity normalization (icatb_preproc_data)
        Y -= Y[:, ok].mean(1, keepdims=True)
        lam, V = np.linalg.eigh((Y[:, ok] @ Y[:, ok].T).astype(float))
        V = V[:, ::-1][:, :KEEP]
        out["data"][name] = dict(mask=ok, V=V, U=(V.T.astype(np.float32) @ np.where(ok, Y, 0)).astype(np.float16),
                                 kept=float(lam[::-1][:KEEP].sum() / lam.sum()),
                                 mean=m.astype(np.float16) if keep_mean else None)
    out["seconds"] = (t_native, t_reg, time.time() - clock)
    return out


def runs(files1, files2):
    """The functional runs of both studies and the unique files among them.

    Returns {study: [(subject, session, path)]}, {path: file id} and the anatomical image each run uses. A
    run deposited in both datasets (same file id) is preprocessed once."""
    out = {1: [], 2: []}
    ids, anat = {}, {}
    for study, files in ((1, files1), (2, files2)):
        for path in sorted(p for p in files if p.endswith("_bold.nii.gz")):
            part = path.split("/")
            sub, ses = part[0], part[1] if study == 2 else ""
            out[study].append((sub, ses, path))
            ids[path] = files[path]["id"]
            t1 = path.replace("/func/", "/anat/").replace("_task-rest_bold", "_T1w")
            anat[path] = t1 if t1 in files else t1.replace("ses-post", "ses-pre")
    return out, ids, anat


def preprocess(files1, files2, tpl, times, workers=4, want_mdl=True, only=None, progress=print):
    """session() over the unique runs of both studies, in parallel. {file id: result}"""
    from concurrent.futures import ProcessPoolExecutor, as_completed
    import multiprocessing as mp
    allruns, ids, anat = runs(files1, files2)
    jobs = {}
    small = {k: tpl[k] for k in ("t1", "brain", "epi", "affine", "shape")}
    for study, files in ((1, files1), (2, files2)):
        for _, _, path in allruns[study]:
            jobs.setdefault(ids[path], (path, files[path]["url"], files[anat[path]]["url"], small, times, want_mdl))
    if only is not None:
        jobs = {k: v for k, v in jobs.items() if only(v[0])}
    done, clock = {}, time.time()
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as pool:
        futures = {pool.submit(session, j): k for k, j in jobs.items()}
        for f in as_completed(futures):
            done[futures[f]] = f.result()
            if progress and len(done) % 20 == 0:
                progress(f"{len(done)} of {len(jobs)} runs, {(time.time() - clock) / 60:.1f} min")
    return done


# ------------------------------------------------------------------ minimal description length

def _parzen(n):
    k = np.arange(n) - (n - 1) / 2
    a = np.abs(k) / (n / 2)
    return np.where(np.abs(k) <= (n - 1) / 4, 1 - 6 * a ** 2 + 6 * a ** 3, 2 * (1 - a) ** 3)


def _entropy_rate(x):
    """Entropy rate of a volume, as entrate_sp in icatb_estimate_dimension.m, with the correlation by FFT."""
    n = np.array(x.shape)
    x = x / max(x.std(ddof=1), 1e-10)
    full = [int(k) for k in 2 * n - 1]
    size = [sfft.next_fast_len(k, real=True) for k in full]           # any size from 2n - 1 gives the same lags
    xc = sfft.irfftn(np.abs(sfft.rfftn(x, size)) ** 2, size)
    xc = xc[np.ix_(*[np.arange(-(k - 1), k) for k in n])]
    for ax, k in enumerate(n):
        lag = np.abs(np.arange(-(k - 1), k))
        M = int(np.ceil(k / 10))
        w = np.zeros(2 * k - 1)
        w[k - 1 - M:k + M] = _parzen(2 * M + 1)
        xc = xc * (w / (k - lag)).reshape([-1 if a == ax else 1 for a in range(3)])
    s = np.maximum(np.abs(sfft.rfftn(xc)), 1e-4)                      # half of the spectrum; its other half is equal
    both = np.full(s.shape[2], 2.0)
    both[0] = 1
    return 0.5 * np.log(2 * np.pi * np.e) + (np.log(s) @ both).sum() / 2 / (s @ both).sum()


def mdl(data, mask):
    """Components by minimal description length, as icatb_estimate_dimension.m (Li et al. 2007). data is voxels x time."""
    p = data.shape[1]
    z = lambda d: (d - d.mean(0)) / d.std(0, ddof=1)
    data = z(data)
    lam, V = np.linalg.eigh(np.cov(data.T))
    lam, V = lam[::-1], V[:, ::-1]
    s = z(data @ V)
    kurt = (s ** 4).mean(0) - 3
    kurt[lam > lam.mean()] = 1000
    idx = np.flatnonzero((kurt < 0.3) & (lam > 1e-12))
    if len(idx) >= 12:
        mid = int(np.floor(len(idx) / 2 + 0.5)) + 1
        idx = np.concatenate([idx[:4], idx[mid - 2:mid + 2], idx[-4:]])
    elif len(idx) == 0:
        idx = np.arange(p - 12, p)
    depth = []
    for i in np.unique(idx):
        vol = np.zeros(mask.shape)
        vol[mask] = data @ V[:, i]
        depth.append(next((j for j in range(1, min(mask.shape))
                           if _entropy_rate(vol[::j, ::j, ::j]) > 1.41), min(mask.shape) - 1))
    s1 = min(int(np.floor(np.median(depth) + 0.5)), int((mask.sum() / p) ** (1 / 3)))
    N = round(mask.sum() / s1 ** 3)
    if s1 > 1:
        sub = np.zeros(mask.shape, bool)
        sub[::s1, ::s1, ::s1] = True
        lam = np.linalg.eigvalsh(np.cov(z(data[sub[mask]]).T))[::-1]
    r = p / N
    bp, bm = (1 + np.sqrt(r)) ** 2, (1 - np.sqrt(r)) ** 2
    vv = np.linspace(bm, bp, 5 * p)
    g = np.cumsum(np.sqrt(np.maximum((vv - bm) * (bp - vv), 0)) / (2 * np.pi * r * vv))
    g /= g[-1]
    emp = np.array([vv[np.argmin(np.abs(i / p - g))] for i in range(1, p + 1)])[::-1]
    lam = lam / emp
    lam = np.where(lam <= 1e-12, lam[lam > 1e-12].min(), lam)
    k = np.arange(1, p)
    crit = np.array([-0.5 * N * (p - j) * (np.log(lam[j:]).mean() - np.log(lam[j:].mean()))
                     + 0.5 * (1 + 0.5 * j * (2 * p - j + 1)) * np.log(N) for j in k])
    up = np.flatnonzero(np.diff(crit) > 0)
    return int(up[0] + 1) if len(up) else p - 1


# ------------------------------------------------------------------ group ICA, as GIFT does it

def infomax(X, seed, block, max_steps=512):
    """Infomax with bias, as icatb_runica with its defaults. X is components x voxels, white. Returns W."""
    rng = np.random.default_rng(seed)
    n, frames = X.shape
    sphere = 2 * np.linalg.inv(np.linalg.cholesky(np.cov(X)))    # X is white, so any square root is 2 I
    data = (sphere @ X).astype(np.float32).T.copy()
    lrate, W = 0.015 / np.log(n), np.eye(n)
    eye, old, old_delta, old_change = block * np.eye(n), W.copy(), None, None
    bias = np.zeros((n, 1))
    step = 0
    while step < max_steps:
        shuffled = data[rng.permutation(frames)]
        bad = False
        for t in range(0, (frames // block) * block, block):
            u = W @ shuffled[t:t + block].T + bias
            g = -np.tanh(u / 2)
            W = W + lrate * (eye + g @ u.T) @ W
            bias = bias + lrate * g.sum(1, keepdims=True)
            if not np.abs(W).max() < 1e8:
                bad = True
                break
        if bad:
            step, lrate, W, bias, old, old_delta = 0, lrate * 0.9, np.eye(n), np.zeros((n, 1)), np.eye(n), None
            continue
        step += 1
        delta = (W - old).ravel()
        change = float(delta @ delta)
        old = W.copy()
        if step > 2:
            angle = np.degrees(np.arccos(np.clip(delta @ old_delta / np.sqrt(change * old_change), -1, 1)))
            if angle > 60:
                lrate *= 0.9
                old_delta, old_change = delta, change
        else:
            old_delta, old_change = delta, change
        if step > 2 and change < 1e-6:
            break
        if change > 1e9:
            lrate *= 0.8
    return W @ sphere, step


def icasso(X, seed, n_runs=5, mapper=map):
    """ICASSO with RandInit runs. Clusters the runs' estimates (average linkage on 1 - |r|) and keeps the most
    stable run, as getStableRunEstimates in icatb_calculateICA.m. Returns W and each cluster's stability index."""
    from scipy.cluster.hierarchy import fcluster, linkage
    from scipy.spatial.distance import squareform
    n = len(X)
    block = int(np.sqrt(X.shape[1] / 3))
    res = list(mapper(_infomax_job, [(seed + 10007 * r, block) for r in range(n_runs)]))
    Ws = [w / np.sqrt((w ** 2).sum(1, keepdims=True)) for w, _ in res]            # X is white, so W W' correlates
    A = np.concatenate(Ws)
    S = np.clip(np.abs(A @ A.T), 0, 1)
    D = 1 - S
    np.fill_diagonal(D, 0)
    lab = fcluster(linkage(squareform(D, checks=False), "average"), n, "maxclust")
    iq, score = np.zeros(n), np.zeros((n_runs, n))
    run = np.repeat(np.arange(n_runs), n)
    good = 0
    for c in range(1, lab.max() + 1):
        k = lab == c
        iq[c - 1] = S[np.ix_(k, k)].mean() - S[np.ix_(k, ~k)].mean()
        if np.ceil(0.8 * n_runs) <= k.sum() <= n_runs and iq[c - 1] >= 0.7:
            good += 1
            centre = np.flatnonzero(k)[S[np.ix_(k, k)].sum(0).argmax()]
            for r in range(n_runs):
                if (k & (run == r)).any():
                    score[r, c - 1] = S[centre, k & (run == r)].max()
    best = int(score.sum(1).argmax())
    order = np.argsort(lab[run == best], kind="stable")
    return Ws[best][order], iq[lab[run == best][order] - 1], [s for _, s in res]


_X = None


def _share(x):
    global _X
    _X = x


def _infomax_job(a):
    seed, block = a
    return infomax(_X, seed, block)


class GroupPCA:
    """The two data-reduction steps of GIFT over a list of sessions, for one normalisation."""

    def __init__(self, sessions, norm, n_ic):
        self.n_ic, n1 = n_ic, round(1.5 * n_ic)
        self.mask = np.logical_and.reduce([s["data"][norm]["mask"] for s in sessions])
        self.dewhite, Z = [], []
        for s in sessions:
            d = s["data"][norm]
            U = d["U"][:, self.mask].astype(np.float32)
            U -= U.mean(1, keepdims=True)
            lam, E = np.linalg.eigh((U @ U.T).astype(float) / (U.shape[1] - 1))
            lam, E = lam[::-1][:n1], E[:, ::-1][:, :n1]
            self.dewhite.append(d["V"] @ E * np.sqrt(lam))
            Z.append((E / np.sqrt(lam)).T.astype(np.float32) @ U)
        self.Z = np.concatenate(Z)
        lam, B = np.linalg.eigh((self.Z @ self.Z.T).astype(float) / (self.Z.shape[1] - 1))
        lam, B = lam[::-1][:n_ic], B[:, ::-1][:, :n_ic]
        self.G = [g for g in (B * np.sqrt(lam)).reshape(len(sessions), n1, n_ic)]
        self.X = ((B / np.sqrt(lam)).T.astype(np.float32) @ self.Z).astype(np.float64)
        self.n1 = n1

    def reconstruct(self, W):
        """GICA back-reconstruction. Time courses (sessions x time x components), the mean and t of the
        z-scored session maps; signs set so that each group map is positively skewed, as GIFT sets them."""
        S = W @ self.X
        z = (S - S.mean(1, keepdims=True)) / S.std(1, keepdims=True)
        W = W * np.sign((z ** 3).mean(1))[:, None]
        A = np.linalg.pinv(W)
        tc = np.stack([d @ g @ A for d, g in zip(self.dewhite, self.G)])
        tot = np.zeros((self.n_ic, self.X.shape[1]))
        sq = np.zeros_like(tot)
        for i, g in enumerate(self.G):
            m = (W @ np.linalg.pinv(g)).astype(np.float32) @ self.Z[i * self.n1:(i + 1) * self.n1]
            m = (m - m.mean(1, keepdims=True)) / m.std(1, keepdims=True)
            tot += m
            sq += m ** 2
        n = len(self.G)
        mean = tot / n
        t = mean / np.sqrt(np.maximum(sq / n - mean ** 2, 1e-12) / (n - 1))
        return tc, mean, t


def group_ica(sessions, norm, n_ic, seeds, workers=4, progress=print):
    """GroupPCA and one ICASSO per seed. {seed: dict(tc, map, t, iq)}, mask"""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    clock = time.time()
    g = GroupPCA(sessions, norm, n_ic)
    out = {}
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), initializer=_share,
                             initargs=(g.X,)) as pool:
        for s in seeds:
            W, iq, steps = icasso(g.X, s, mapper=pool.map)
            tc, m, t = g.reconstruct(W)
            out[s] = dict(tc=tc, map=m.astype(np.float32), t=t.astype(np.float32), iq=iq, steps=steps)
    if progress:
        progress(f"{norm}, {len(sessions)} sessions, {n_ic} components, {g.mask.sum()} voxels in the mask, "
                 f"{(time.time() - clock) / 60:.1f} min")
    return out, g.mask


# ------------------------------------------------------------------ naming the components (M4 to M6, O4, O5)

# For each component of the paper, its FMRIB template(s) (Tables 2 and 5), the regions its text puts it in
# (Discussion 4.1 to 4.3, as M6 cites them) as SPM12 Neuromorphometrics labels, and the printed template correlation.
# The Stanford ROIs are not served any more, so IC11 and IC17 of study 1 rest on regions alone. "sup" keeps
# the part of the region above z = 40 mm ("superior precuneus").
_B = lambda *names: [f"{s} {n}" for n in names for s in ("Right", "Left")]
_L = lambda *names: [f"Left {n}" for n in names]
TARGETS = {
    1: {1: (["DMN"], _B("PCgG", "PCu"), 0.69), 2: (["right frontoparietal"], None, 0.69),
        5: (["medial visual"], None, 0.82), 8: (["audial"], None, 0.62), 9: (["left frontoparietal"], None, 0.76),
        10: (["lateral visual", "occipital pole"], None, 0.46), 11: ([], ["sup"] + _B("PCu"), None),
        13: (["executive control"], _B("MSFG", "ACgG", "MFC"), 0.62),
        16: (["DMN"], _B("AnG", "MSFG", "MFC", "PCgG", "PCu"), 0.57),
        17: ([], _L("OrIFG", "TrIFG", "OpIFG", "STG", "MTG", "AnG"), None), 20: (["cerebellum"], None, 0.37)},
    2: {1: (["medial visual"], None, 0.78), 3: (["occipital pole"], None, 0.36), 5: (["audial"], None, 0.69),
        7: (["right frontoparietal"], None, 0.71), 9: (["lateral visual"], None, 0.59),
        10: (["DMN"], _B("PCgG", "PCu"), 0.75), 11: (["executive control"], _B("MSFG", "ACgG", "MFC"), 0.64),
        12: (["DMN", "left frontoparietal"], _L("MFG", "SFG", "AnG", "SMG", "PCgG"), 0.31),
        13: (["sensorimotor"], _B("MPrG", "MPoG"), 0.66), 14: ([], _B("SMC"), None),
        15: (["left frontoparietal"], None, 0.75), 16: (["DMN"], _B("PCu", "AnG"), 0.39), 17: ([], _B("SPL"), None)}}
LOWEST = 0.31        # the best template correlation of the paper's weakest named component (Table 5, IC12)
# Assumption, made in reply to the first verification round, after the results had been seen. A best match that correlates
# below this with the paper's template (or, without a template, with the described region) is not the paper's component,
# and a significant result on it is not counted as support. The matches of the main reading fall at 0.02 or less, or at 0.20
# or more, so any bound between those gives the same outcomes there.
RECOVERED = 0.1


def _corr(a, b):
    a = a - a.mean(1, keepdims=True)
    b = b - b.mean(1, keepdims=True)
    return (a @ b.T) / np.sqrt((a ** 2).sum(1)[:, None] * (b ** 2).sum(1)[None])


def _regions(regions, mask, tpl):
    """The described regions as a map over the mask, and their label numbers."""
    b = tpl["brain"]
    lab = tpl["labels"][b][mask]
    z = (tpl["affine"][2, :3] @ np.indices(tpl["shape"])[:, b][:, mask] + tpl["affine"][2, 3])
    names = [r for r in regions if r != "sup"]
    want = [i for n, i in tpl["label_names"].items() if any(n.startswith(r + " ") for r in names)]
    assert len(want) == len(names), names
    return np.isin(lab, want) & ((z >= 40) if "sup" in regions else True), want


def region_r(maps, mask, study, ic, tpl):
    """Correlation of every component's map with the regions the paper describes for its component ic."""
    return _corr(maps, _regions(TARGETS[study][ic][1], mask, tpl)[0][None].astype(float))[:, 0]


def match(maps, mask, study, tpl, reading="anatomy"):
    """One component for each of the paper's, one to one, taken in the order of the strongest match.

    Reading "anatomy" (O5 a) scores by the mean of the template correlation and the correlation with the described
    regions; "template" (O5 b) by the template correlation alone, regions being used only where there is no
    template. Where the paper gives two templates for one component (IC10 of study 1) the better one counts; the
    mixed component IC12 of study 2 is scored by the mean of its two.
    `found` marks the quality of the match and decides nothing: O5 takes the best match whatever its size. It asks for a template
    correlation of at least LOWEST or, without a template, for the described region to be among the three
    regions with the highest mean of the component's map."""
    b = tpl["brain"]
    R = _corr(maps, np.stack([x[b][mask] for x in tpl["rsn"]]))
    lab = tpl["labels"][b][mask]
    big = [i for i in np.unique(lab) if i and (lab == i).sum() >= 100]
    means = np.stack([maps[:, lab == i].mean(1) for i in big], 1)
    rows = {}
    for ic, (temp, regions, printed) in TARGETS[study].items():
        t = np.full(len(maps), np.nan)
        if temp:
            pick = R[:, [RSN.index(x) for x in temp]]
            t = pick.mean(1) if (study, ic) == (2, 12) else pick.max(1)
        a, top = np.full(len(maps), np.nan), np.zeros(len(maps), bool)
        if regions:
            roi, want = _regions(regions, mask, tpl)
            a = _corr(maps, roi[None].astype(float))[:, 0]
            top = np.array([bool(set(np.array(big)[np.argsort(-m)[:3]]) & set(want)) for m in means])
        score = a if not temp else t if reading == "template" or not regions else (t + a) / 2
        rows[ic] = dict(temp=temp, t=t, a=a, top=top, printed=printed, score=score.copy())
    out, free = [], np.ones(len(maps), bool)
    left = set(rows)
    while left:
        ic = max(left, key=lambda i: np.where(free, rows[i]["score"], -np.inf).max())
        w = rows[ic]
        k = int(np.where(free, w["score"], -np.inf).argmax())
        free[k] = False
        left.remove(ic)
        quality = w["t"][k] if w["temp"] else w["a"][k]
        out.append(dict(ic=ic, component=k, quality=quality, recovered=bool(quality >= RECOVERED), template=" / ".join(w["temp"]) or "none", template_r=w["t"][k],
                        printed_r=w["printed"], region_r=w["a"][k],
                        found=bool(w["t"][k] >= LOWEST if w["temp"] else w["top"][k])))
    return pd.DataFrame(out).set_index("ic").sort_index()


def template_table(maps, mask, tpl):
    """Correlation of every component's map with each of the ten FMRIB maps."""
    return pd.DataFrame(_corr(maps, np.stack([x[tpl["brain"]][mask] for x in tpl["rsn"]])), index=range(1, len(maps) + 1), columns=RSN)


def tissue(maps, mask, tpl):
    """Correlation of each group map with the grey, white and CSF maps, over the mask (M4)."""
    b = tpl["brain"]
    return _corr(maps, np.stack([tpl[k][b][mask] for k in ("grey", "white", "csf")]))


def accepted(r, reading="signed"):
    """Components whose grey matter correlation exceeds both others (O4 a signed, b absolute)."""
    r = np.abs(r) if reading == "absolute" else r
    return (r[:, 0] > r[:, 1]) & (r[:, 0] > r[:, 2])


# ------------------------------------------------------------------ connectivity (M7, O6) and tests (M8, M9)

# reading: (largest shift, detrending of the time courses, 0.15 Hz low-pass). "fnc" is 3 s in 25 steps. "no shift" is a
# variant only (O6), and is not counted among the readings.
LAGS = {"3 s": ("fnc", True, False), "1 TR": (1, True, False), "2 TR": (2, True, False),
        "3 s, low-pass": ("fnc", True, True), "3 s, not detrended": ("fnc", False, False),
        "1 TR, not detrended": (1, False, False), "2 TR, not detrended": (2, False, False), "no shift": (0, True, False)}
MAIN_LAG = "3 s"


def detrend(tc):
    """GIFT's detrending of fMRI time courses (DETRENDNUMBER = 3 in icatb_defaults.m). Removes the mean, a line, and
    sine and cosine of one and two cycles. tc is sessions x time x components."""
    n = tc.shape[1]
    t = np.arange(n)
    w = 2 * np.pi * t / n
    B = np.column_stack([np.ones(n), t, np.sin(w), np.cos(w), np.sin(2 * w), np.cos(2 * w)])
    return tc - np.einsum("tu,suc->stc", B @ np.linalg.pinv(B), tc)


def fc(tc, lag):
    """Correlation at the shift that maximises its absolute value, sign kept. tc is sessions x time x components, lag a
    key of LAGS.

    The largest shift "fnc" is the lag code GIFT took from the FNC toolbox (icatb_compute_fnc_corr.m) with its
    defaults: time courses interpolated by floor(TR / 3 s x 25) = 20, shifts of up to 25 steps (3.1 s), correlation
    normalised by the full length. The low-pass is that code's default too (Butterworth, order 5, both ways)."""
    from scipy.signal import butter, filtfilt, resample_poly
    reach, drift, low = LAGS[lag]
    x = detrend(tc) if drift else tc - tc.mean(1, keepdims=True)
    if low:
        x = filtfilt(*butter(5, 0.15 * 2 * TR), x, axis=1)
    if reach == "fnc":
        x, reach = resample_poly(x, 20, 1, axis=1), 25
    x = x - x.mean(1, keepdims=True)
    x = x / np.sqrt((x ** 2).sum(1, keepdims=True))
    best = np.zeros((len(x), x.shape[2], x.shape[2]))
    for k in range(-reach, reach + 1):
        a, b = (x[:, k:], x[:, :x.shape[1] - k]) if k >= 0 else (x[:, :k], x[:, -k:])
        r = np.einsum("sti,stj->sij", a, b, optimize=True)
        best = np.where(np.abs(r) > np.abs(best), r, best)
    return best


def motion_flags(tc, motion, reading="absolute", drift=True):
    """Sessions x components, True where a time course correlates at 0.4 or higher with any of the six motion
    parameters (M9; O9 a absolute, b signed). The time courses are detrended as GIFT does, unless drift is False."""
    m = motion - motion.mean(1, keepdims=True)
    m = m / np.sqrt((m ** 2).sum(1, keepdims=True))
    x = detrend(tc) if drift else tc - tc.mean(1, keepdims=True)
    x = x / np.sqrt((x ** 2).sum(1, keepdims=True))
    r = np.einsum("stm,stc->scm", m, x)
    return ((np.abs(r) if reading == "absolute" else r) >= 0.4).any(2)


def ttest(a, b, equal=True):
    from scipy.stats import ttest_ind
    r = ttest_ind(a, b, equal_var=equal, nan_policy="omit")
    return float(r.statistic), float(r.pvalue)


def paired(a, b):
    from scipy.stats import ttest_rel
    r = ttest_rel(a, b)
    return float(r.statistic), float(r.pvalue)


def spearman(x, y, exact=False):
    """Spearman r, p from the t approximation (SPSS), n and, when asked, the exact permutation p."""
    from itertools import permutations
    from scipy.stats import rankdata, spearmanr
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = np.asarray(x, float)[ok], np.asarray(y, float)[ok]
    if len(x) < 3:
        return np.nan, np.nan, len(x), np.nan
    r, p = spearmanr(x, y)
    pe = np.nan
    if exact and len(x) <= 8:
        a, b = rankdata(x), rankdata(y)
        a, b = a - a.mean(), b - b.mean()
        v = np.array([a[list(q)] @ b for q in permutations(range(len(a)))])
        pe = float((np.abs(v) >= abs(a @ b) - 1e-9).mean())
    return float(r), float(p), len(x), pe


# ------------------------------------------------------------------ one study, under every reading

NORMS, MATCHES = ("t1", "epi"), ("anatomy", "template")


class Study:
    """Group ICAs of one study with their matches and connectivity.

    ica is {norm: ({seed: result}, mask)}; the first seed is the claim's own."""

    def __init__(self, number, ica, sessions, table, tpl):
        self.number, self.ica, self.table = number, ica, table.reset_index(drop=True)
        self.motion = np.stack([s["motion"] for s in sessions])
        self.seeds = list(ica["t1"][0])
        self.match, self.fc, self.flags, self.tissue = {}, {}, {}, {}
        for norm in NORMS:
            out, mask = ica[norm]
            for s in self.seeds:
                r = out[s]
                self.tissue[norm, s] = tissue(r["map"], mask, tpl)
                for m in MATCHES:
                    self.match[norm, m, s] = match(r["map"], mask, number, tpl, m)
                for lag in (LAGS if s == self.seeds[0] else [MAIN_LAG]):
                    self.fc[norm, lag, s] = fc(r["tc"], lag)
                for o in ("absolute", "signed"):
                    for drift in (True, False):
                        self.flags[norm, o, s, drift] = motion_flags(r["tc"], self.motion, o, drift)

    def pair(self, i, j, norm="t1", how="anatomy", lag=MAIN_LAG, seed=None, scale="r"):
        """FC of the paper's pair i-j in every session, and whether both components were found."""
        seed = self.seeds[0] if seed is None else seed
        m = self.match[norm, how, seed]
        v = self.fc[norm, lag, seed][:, m.component[i], m.component[j]]
        return np.arctanh(v) if scale == "z" else v, bool(m.found[i] and m.found[j])

    def grade(self, i, j, norm="t1", how="anatomy", seed=None):
        """Quality of the worse of the two matches: its correlation with the template, or the region without one."""
        m = self.match[norm, how, self.seeds[0] if seed is None else seed]
        return float(min(m.quality[i], m.quality[j]))

    def clean(self, i, j, norm="t1", how="anatomy", seed=None, motion="absolute", lag=MAIN_LAG):
        """True for sessions kept by the motion rule for the pair i-j (M9)."""
        seed = self.seeds[0] if seed is None else seed
        m, f = self.match[norm, how, seed], self.flags[norm, motion, seed, LAGS[lag][1]]
        return ~(f[:, m.component[i]] | f[:, m.component[j]])

    def readings(self):
        """Every combination of the readings of O2, O5, O6, plus the other seeds under the main reading."""
        for norm in NORMS:
            for how in MATCHES:
                for lag in LAGS:
                    yield norm, how, lag, self.seeds[0]
        for norm in NORMS:
            for s in self.seeds[1:]:
                yield norm, "anatomy", MAIN_LAG, s


def between(st, i, j, scales=("r", "z"), exclude=()):
    """Study 1. HC against DEP for the pair i-j under every reading (O2, O5 to O9), all cases and after M9."""
    hc = (st.table.group == "control").values
    use = ~st.table.participant_id.isin(exclude).values
    rows = []
    for norm, how, lag, seed in st.readings():
        for scale in scales:
            v, found = st.pair(i, j, norm, how, lag, seed, scale)
            for var in ("Student", "Welch"):
                for mo in ("absolute", "signed"):
                    k = st.clean(i, j, norm, how, seed, mo, lag) & use
                    t, p = ttest(v[hc & use], v[~hc & use], var == "Student")
                    t2, p2 = ttest(v[hc & k], v[~hc & k], var == "Student")
                    rows.append(dict(norm=norm, match=how, lag=lag, seed=seed - st.seeds[0], scale=scale, var=var,
                                     motion=mo, found=found, quality=st.grade(i, j, norm, how, seed), HC=v[hc & use].mean(), DEP=v[~hc & use].mean(), t=t, p=p,
                                     kept_HC=int((hc & k).sum()), kept_DEP=int((~hc & k).sum()), t_clean=t2, p_clean=p2))
    return pd.DataFrame(rows)


def change(st, i, j, groups, scales=("r", "z")):
    """Study 2. First against second scan for the pair i-j in the given groups under every reading."""
    who = st.table.group.isin(groups).values
    pre, post = (st.table.session == "ses-pre").values & who, (st.table.session == "ses-post").values & who
    assert (st.table.participant_id.values[pre] == st.table.participant_id.values[post]).all()
    rows = []
    for norm, how, lag, seed in st.readings():
        for scale in scales:
            v, found = st.pair(i, j, norm, how, lag, seed, scale)
            t, p = paired(v[pre], v[post])
            rows.append(dict(norm=norm, match=how, lag=lag, seed=seed - st.seeds[0], scale=scale, found=found,
                             quality=st.grade(i, j, norm, how, seed), n=int(pre.sum()),
                             pre=v[pre].mean(), post=v[post].mean(), t=t, p=p))
    return pd.DataFrame(rows)


def main(df):
    """The row of the main reading of each normalisation (a-readings, the claim's seed)."""
    q = (df["match"] == "anatomy") & (df.lag == MAIN_LAG) & (df.seed == 0)
    for col, first in (("scale", "r"), ("var", "Student"), ("motion", "absolute")):
        if col in df:
            q &= df[col] == first
    return df[q]


# ------------------------------------------------------------------ all pairs, scores, and outcomes under readings

def comps(st, norm, how, seed=None):
    """Component indices for the claims over all pairs. "signed" and "absolute" are the tissue rule (O4 a, b), "matched"
    the components matched to those the paper accepted (M6). IC14 of study 1 has no counterpart to drop by eye."""
    seed = st.seeds[0] if seed is None else seed
    if how == "matched":
        return st.match[norm, "anatomy", seed].component.values
    return np.flatnonzero(accepted(st.tissue[norm, seed], how))


def allpairs(st, norm="t1", how="signed", lag=MAIN_LAG, seed=None, scale="r", var="Student", motion="absolute", groups=None):
    """Test every pair of the chosen components. Study 1 gives p for all cases and after M9; study 2 the paired test
    in `groups`. Table with component indices a, b, the statistic (HC minus DEP, or first minus second), and p."""
    seed = st.seeds[0] if seed is None else seed
    c = comps(st, norm, how, seed)
    F = st.fc[norm, lag, seed]
    F = np.arctanh(np.where(np.abs(F) < 1, F, 0)) if scale == "z" else F
    rows = []
    if st.number == 1:
        hc = (st.table.group == "control").values
        flag = st.flags[norm, motion, seed, LAGS[lag][1]]
    else:
        who = st.table.group.isin(groups).values
        pre, post = (st.table.session == "ses-pre").values & who, (st.table.session == "ses-post").values & who
    for x in range(len(c)):
        for y in range(x + 1, len(c)):
            v = F[:, c[x], c[y]]
            if st.number == 1:
                k = ~(flag[:, c[x]] | flag[:, c[y]])
                t, p = ttest(v[hc], v[~hc], var == "Student")
                t2, p2 = ttest(v[hc & k], v[~hc & k], var == "Student")
                rows.append((c[x], c[y], t, p, t2, p2, k.mean()))
            else:
                t, p = paired(v[pre], v[post])
                rows.append((c[x], c[y], t, p, v[pre].mean(), v[post].mean()))
    return pd.DataFrame(rows, columns=["a", "b", "t", "p", "t_clean", "p_clean", "kept"] if st.number == 1 else
                        ["a", "b", "t", "p", "pre", "post"])


SCORE = {"ZSRDS": "Zung_SDS", "BDI": "BDI", "MADRS": "MADRS"}


def scores(st, i, j, scale, groups, kind=None, fisher=False, clean=False, **reading):
    """The two variables of a score correlation. Study 1, FC and the baseline score. Study 2, baseline FC or its change
    (kind "baseline" or "change") and the change in score, both second minus first (O10)."""
    v, _ = st.pair(i, j, scale="z" if fisher else "r", **reading)
    T = st.table
    who = T.group.isin(groups).values
    if st.number == 1:
        if clean:
            who = who & st.clean(i, j, **{k: x for k, x in reading.items()})
        return v[who], T[SCORE[scale]].values[who].astype(float)
    pre, post = (T.session == "ses-pre").values & who, (T.session == "ses-post").values & who
    d = (T[SCORE[scale] + "_ses-post"] - T[SCORE[scale] + "_ses-pre"]).values[pre].astype(float)
    return (v[pre] if kind == "baseline" else v[post] - v[pre]), d


def correlations(st, items, groups, clean=(False,), exact=False):
    """Spearman correlations of items (pair, scale, kind) under every reading (O2, O5 to O7; O10 a)."""
    rows = []
    for norm, how, lag, seed in st.readings():
        for cl in clean:
            for (i, j), scale, kind in items:
                for sc in ("r", "z"):                       # a baseline is the same rank under both
                    x, y = scores(st, i, j, scale, groups, kind, sc == "z", cl, norm=norm, how=how, lag=lag, seed=seed)
                    r, p, n, pe = spearman(x, y, exact)
                    rows.append(dict(norm=norm, match=how, lag=lag, seed=seed - st.seeds[0], scale=sc, clean=cl, pair=f"{i}-{j}",
                                     score=scale, kind=kind, r=r, p=p, n=n, p_exact=pe, found=st.pair(i, j, norm, how, lag, seed)[1],
                                     quality=st.grade(i, j, norm, how, seed)))
    return pd.DataFrame(rows)


R, P, N = "reproduced", "partially reproduced", "not reproduced"


def tally(df, by, rule):
    """Outcome of `rule` for each reading. Prints it for the main reading, each normalisation, the seeds, and counts it."""
    lab = df.groupby(by, sort=False).apply(rule, include_groups=False).rename("outcome").reset_index()
    core = lab[(lab.seed == 0) & (lab.lag != "no shift")]
    q = main(lab)
    if "clean" in q:
        q = q[~q.clean]
    out = dict(zip(q.norm, q.outcome))
    print("Outcome under the main reading (anatomical route):", out["t1"])
    print("Outcome with the direct functional route, all else equal:", out["epi"])
    print(f"Outcomes over the {len(core)} readings:", core.outcome.value_counts().to_dict())
    print("  anatomical route:", core[core.norm == "t1"].outcome.value_counts().to_dict(),
          "; direct route:", core[core.norm == "epi"].outcome.value_counts().to_dict())
    s = lab[(lab.norm == "t1") & (lab["match"] == "anatomy") & (lab.lag == MAIN_LAG)]
    for col, first in (("scale", "r"), ("var", "Student"), ("motion", "absolute"), ("clean", False)):
        if col in s:
            s = s[s[col] == first]
    print("Main reading under the five seeds:", s.outcome.tolist())
    if core.outcome.nunique() > 1:
        print("Readings by outcome (R reproduced, P partially, N not):")
        short = core.outcome.map({R: "R", P: "P", N: "N"})
        for col in ["lag", "match", "scale", "var", "motion", "clean"]:
            if col in core and (col in ("lag", "match") or pd.crosstab(core[col], short).drop_duplicates().shape[0] > 1):
                t = pd.crosstab([core.norm, core[col]], short)
                print(f"  {col}:", {a: {str(b): " ".join(f"{k}{v}" for k, v in t.loc[(a, b)].items() if v) for b in t.loc[a].index} for a in NORMS})
    return lab


LOG = []             # one row for each conclusion, for the table of what the outcomes rest on


def _routes(d, by, rule):
    """The outcome of `rule` in the main reading of each normalisation, its counts over the readings, and those by route."""
    lab = d.groupby(by, sort=False).apply(rule, include_groups=False).rename("outcome").reset_index()
    q = main(lab)
    if "clean" in q:
        q = q[~q.clean]
    core = lab[(lab.seed == 0) & (lab.lag != "no shift")]
    return dict(zip(q.norm, q.outcome)), core.outcome.value_counts().to_dict(), {n: core[core.norm == n].outcome.value_counts().to_dict() for n in NORMS}


def _unshifted(lab):
    """The outcome of each normalisation without a time shift, all else as in the main reading. A variant (O6), not a reading."""
    q = main(lab[lab.lag == "no shift"].assign(lag=MAIN_LAG))
    if "clean" in q:
        q = q[~q.clean]
    return dict(zip(q.norm, q.outcome))


def conclude(d, by, rule, name, support=True, exact=False):
    """tally() for a claim, and what its outcome rests on.

    support: the claim is of an effect, so a significant result counts only where both components were recovered
    (RECOVERED). Two variants are printed, one that counts every match, which is the criterion's words alone, and one that
    counts only matches of fair quality (`found`). A claim of absence is judged on the paper's test as it is.
    exact: the outcome with the exact permutation p in place of the t approximation (O10 b) is printed too."""
    def judged(x, ok):
        if "raw" in x:
            return x.assign(hit=x.raw & ok), rule
        return x.assign(ok=ok), lambda g: rule(g) if g.ok.all() else N
    row = dict(claim=name)
    every = pd.Series(True, d.index)
    ok = d.quality >= RECOVERED if support else every
    lab = tally(*(lambda a, b: (a, by, b))(*judged(d, ok)))
    row["main"], row["direct"] = (_routes(*(lambda a, b: (a, by, b))(*judged(d, ok)))[0][k] for k in NORMS)
    if support:
        for key, use, words in (("any match", every, "Counting every match, whatever its quality"), ("fair only", d.found, "Counting only matches of fair quality")):
            o, c, w = _routes(*(lambda a, b: (a, by, b))(*judged(d, use)))
            print(f"{words}: anatomical route {o['t1']}; direct route {o['epi']}; over the readings {c}; anatomical {w['t1']}, direct {w['epi']}")
            row[key], row[key + ", direct"] = o["t1"], o["epi"]
    if exact:
        e = d.assign(p=d.p_exact.where(d.p_exact.notna(), d.p))
        if "raw" in e:
            e["raw"] = (np.sign(e.r) == np.sign(e.paper)) & (e.p < 0.05)
        o, c, _ = _routes(*(lambda a, b: (a, by, b))(*judged(e, ok)))
        print(f"With the exact permutation p (O10 b): anatomical route {o['t1']}; direct route {o['epi']}; over the readings {c}")
        row["exact p"], row["exact p, direct"] = o["t1"], o["epi"]
    o = _unshifted(lab)
    print(f"Without a time shift (a variant, not among the readings): anatomical route {o['t1']}; direct route {o['epi']}")
    row["no shift"], row["no shift, direct"] = o["t1"], o["epi"]
    LOG.append(row)
    return lab


BY = ["norm", "match", "lag", "seed", "scale"]


def show_between(st, i, j, paper, rule):
    """A study 1 pair claim. paper is (HC mean, tolerance, DEP mean, tolerance)."""
    m = st.match["t1", "anatomy", st.seeds[0]].loc[[i, j]]
    e = st.match["epi", "anatomy", st.seeds[0]].loc[[i, j]]
    print(f"Matches of IC{i} and IC{j}: anatomical route", _q(m), "; direct route", _q(e))
    d = between(st, i, j)
    print(f"Paper: HC {paper[0]} +/- {paper[1]}, DEP {paper[2]} +/- {paper[3]} (tolerances)")
    cols = ["norm", "HC", "DEP", "t", "p", "t_clean", "p_clean", "kept_HC", "kept_DEP"]
    print(main(d)[cols].round(4).to_string(index=False))
    ns = d[(d.lag == "no shift") & (d.norm == "t1") & (d["match"] == "anatomy") & (d.scale == "r") & (d["var"] == "Student")
           & (d.motion == "absolute")]
    print("Variant without a shift, anatomical route:", ns[["HC", "DEP", "t", "p", "p_clean"]].round(3).to_dict("records")[0])
    s = d[(d.norm == "t1") & (d["match"] == "anatomy") & (d.lag == MAIN_LAG) & (d.scale == "r") & (d["var"] == "Student") & (d.motion == "absolute")]
    print(f"Range over five seeds: HC {s.HC.min():.4f} to {s.HC.max():.4f}, DEP {s.DEP.min():.4f} to {s.DEP.max():.4f}, p {s.p.min():.4f} to {s.p.max():.4f}")
    c = d[(d.seed == 0) & (d.lag != "no shift")]
    print(f"Range over readings: t {c.t.min():.2f} to {c.t.max():.2f}, p {c.p.min():.4f} to {c.p.max():.4f}")
    # the raw-coefficient means are the ones the paper prints; the tests follow each reading
    raw = d[d.scale == "r"].set_index(["norm", "match", "lag", "seed", "var", "motion"])[["HC", "DEP"]]
    d = d.drop(columns=["HC", "DEP"]).merge(raw.reset_index(), on=["norm", "match", "lag", "seed", "var", "motion"])
    d["means_ok"] = (d.HC - paper[0]).abs().le(paper[1]) & (d.DEP - paper[2]).abs().le(paper[3])
    print("Both means within tolerance, main readings:", dict(zip(main(d).norm, main(d).means_ok)))
    conclude(d, BY + ["var", "motion"], lambda g: rule(g.iloc[0]), f"study 1, {i}-{j}")
    return d


def _q(m):
    return ", ".join(f"component {r.component + 1} (template r {r.template_r:.2f}, paper {r.printed_r}, region r {r.region_r:.2f}"
                     f"{'' if r.found else ', a poor match' if r.recovered else ', not recovered'})" for r in m.itertuples())


def show_change(st, i, j, groups, paper, rule, name=""):
    """A study 2 pair claim. paper is (first mean, tolerance, second mean, tolerance)."""
    m = st.match["t1", "anatomy", st.seeds[0]].loc[[i, j]]
    e = st.match["epi", "anatomy", st.seeds[0]].loc[[i, j]]
    print(f"Matches of IC{i} and IC{j}: anatomical route", _q(m), "; direct route", _q(e))
    d = change(st, i, j, groups)
    print(f"Paper: first {paper[0]} +/- {paper[1]}, second {paper[2]} +/- {paper[3]} (tolerances)")
    print(main(d)[["norm", "n", "pre", "post", "t", "p"]].round(4).to_string(index=False))
    v, _ = st.pair(i, j)
    who = st.table.group.isin(groups).values
    diff = v[who & (st.table.session == "ses-post").values] - v[who & (st.table.session == "ses-pre").values]
    print(f"Patients whose FC rises: {(diff > 0).sum()} of {len(diff)}; median change {np.median(diff):.3f}")
    ns = d[(d.lag == "no shift") & (d.norm == "t1") & (d["match"] == "anatomy") & (d.scale == "r")]
    print("Variant without a shift, anatomical route:", ns[["pre", "post", "t", "p"]].round(3).to_dict("records")[0])
    s = d[(d.norm == "t1") & (d["match"] == "anatomy") & (d.lag == MAIN_LAG) & (d.scale == "r")]
    print(f"Range over five seeds: first {s.pre.min():.4f} to {s.pre.max():.4f}, second {s.post.min():.4f} to {s.post.max():.4f}, p {s.p.min():.4f} to {s.p.max():.4f}")
    c = d[(d.seed == 0) & (d.lag != "no shift")]
    print(f"Range over readings: t {c.t.min():.2f} to {c.t.max():.2f}, p {c.p.min():.4f} to {c.p.max():.4f}")
    raw = d[d.scale == "r"].set_index(BY[:4])[["pre", "post"]]
    d = d.drop(columns=["pre", "post"]).merge(raw.reset_index(), on=BY[:4])
    d["means_ok"] = (d.pre - paper[0]).abs().le(paper[1]) & (d.post - paper[2]).abs().le(paper[3])
    print("Both means within tolerance, main readings:", dict(zip(main(d).norm, main(d).means_ok)))
    conclude(d, BY, lambda g: rule(g.iloc[0]), f"{name} {i}-{j}")
    return d


def change_rule(sign):
    """Criterion of the study 2 pair claims. sign is +1 where the paper's FC rises, -1 where it falls."""
    def rule(r):
        if r.p < 0.05 and np.sign(r.post - r.pre) == sign:
            return R if r.means_ok else P
        return N
    return rule


def show_correlations(st, items, groups, clean=(False,), exact=False):
    """A claim on several correlations. items is [((i, j), scale, kind, printed r, tolerance)]."""
    d = correlations(st, [i[:3] for i in items], groups, clean, exact)
    want = {(f"{i}-{j}", s, k): (r, tol) for (i, j), s, k, r, tol in items}
    d["paper"] = [want[a, b, c][0] for a, b, c in zip(d.pair, d.score, d.kind)]
    d["raw"] = (np.sign(d.r) == np.sign(d.paper)) & (d.p < 0.05)
    d["hit"] = d.raw & (d.quality >= RECOVERED)
    d["recovered"] = d.quality >= RECOVERED
    d["close"] = [(abs(r - want[a, b, c][0]) <= want[a, b, c][1] + 1e-9) for a, b, c, r in zip(d.pair, d.score, d.kind, d.r)]
    m = main(d)
    print(m[["norm", "clean", "pair", "score", "kind", "n", "paper", "r", "p"] + (["p_exact"] if exact else []) + ["recovered", "raw", "hit", "close"]]
          .round(4).to_string(index=False))
    s = d[(d.norm == "t1") & (d["match"] == "anatomy") & (d.lag == MAIN_LAG) & (d.scale == "r") & ~d.clean]
    print("Range of r over five seeds, main reading:", s.groupby(["pair", "score", "kind"], sort=False, dropna=False).r.agg(["min", "max"]).round(3).to_dict("index"))
    c = d[(d.seed == 0) & (d.lag != "no shift")]
    print("Range of r over readings:", c.groupby(["pair", "score", "kind"], sort=False, dropna=False).r.agg(["min", "max"]).round(2).to_dict("index"))
    return d


def corr_rule(g):
    """Criterion of the study 2 correlation claims. A hit has the printed sign, p < 0.05 and both components recovered."""
    return R if (g.hit & g.close).all() else P if g.hit.any() else N


def absent_rule(g):
    """Criterion of a claim of absence."""
    return N if (g.p < 0.05).any() else R


def head_match(files_a, path_a, files_b, path_b, cache={}):
    """How alike two skull-stripped anatomical images are after rigid registration, as the correlation of their
    fine detail (image minus its 8 mm blur) inside both brains. High only for one and the same head."""
    import ants

    def load(files, path):
        if files[path]["id"] not in cache:
            i = nifti(files[path]["url"])
            d = np.nan_to_num(np.squeeze(np.asarray(i.dataobj, np.float32)))
            cache[files[path]["id"]] = ndi.zoom(ndi.gaussian_filter(d, 1), (0.4335, 0.4335, 0.5), order=1)
        return cache[files[path]["id"]]
    a, b = load(files_a, path_a), load(files_b, path_b)
    aff = np.diag([-2, 2, 2, 1.0])
    w = ants.registration(_ants(a, aff), _ants(b, aff), type_of_transform="Rigid", random_seed=1)["warpedmovout"].numpy()
    m = ndi.binary_erosion((a > 0) & (w > 0), iterations=2)
    fine = lambda x: (x - ndi.gaussian_filter(x, 4))[m]
    return float(np.corrcoef(fine(a), fine(w))[0, 1])


def _head_job(job):
    return head_match(*job)


def head_matches(pairs, workers=4):
    """head_match over a list of (files, path, files, path), in parallel."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    jobs = [({a: {k: fa[a][k] for k in ("id", "url")}}, a, {b: {k: fb[b][k] for k in ("id", "url")}}, b) for fa, a, fb, b in pairs]
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as pool:
        return [round(v, 2) for v in pool.map(_head_job, jobs)]
