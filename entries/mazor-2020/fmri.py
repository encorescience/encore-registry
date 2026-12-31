"""Preprocessing, first-level models and group inference for the fMRI claims of Mazor et al. (2020).

SPM12 needs MATLAB, so its steps are written here in Python, in the order the Methods give (fMRI data
preprocessing): drop five volumes, realign and unwarp with the field map, slice timing, normalize to MNI,
smooth by 6 mm. "M4", "O3" and so on are the numbered notes of claims/mazor-2020.yaml. Settings marked
[code] come from the files the paper's repository holds (commit 300b454): analysis/project_params.mat (slice
order, 3 mm voxels, 6 mm kernel, 128 s) and the SPM.mat files of analyzed/DM431555 (AR(1), microtime 48 bins
with reference 24, modulators not orthogonalized, explicit ICV mask and no other threshold, motion columns
per run, event onsets).
"""
import io
import json
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_v, "1")   # before numpy: four participants run side by side

import tarfile
import zlib
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numpy as np
from scipy import ndimage, special, stats

import detconf as dc

TR, N_DUMMY, NVOL = dc.TR, dc.N_DUMMY, 179
BINS, REF_BIN = 48, 23             # [code] SPM.xBF.T and T0 (24, counted from 1)
DT = TR / BINS
TRIAL_S = 4.3                      # Methods, Main design matrix
FLASH_S = 0.033                    # Methods, Design; trials are modelled from stimulus offset
HPF_S = 128.0                      # [code]
CLOCK_S = N_DUMMY * TR             # the discarded volumes, 16.8 s
KEY_INDEX, KEY_MIDDLE, KEY_THUMB = (50,), (51,), (54, 55)   # [code] onsets of the three press regressors

# The bounding box of M4 at 3 mm. x runs from +78 to -78 in the SPM file; here it runs upwards.
MNI_AFFINE = np.array([[3., 0, 0, -78], [0, 3, 0, -112], [0, 0, 3, -70], [0, 0, 0, 1]])
MNI_SHAPE = (53, 63, 52)

SPM_COMMIT = "03ac9473cad402407b6472228377c0167fdc54b8"
SPM_URL = f"https://raw.githubusercontent.com/spm/spm12/{SPM_COMMIT}/tpm/"
FSL_ATLASES = "https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/fsl-data_atlases-2103.0-0.tar.bz2"
CODE_COMMIT = "300b45439756c90dfc3656255305675b50e60f46"
CODE_URL = f"https://raw.githubusercontent.com/matanmazor/detectionVsDiscrimination_fMRI/{CODE_COMMIT}/"
NEUROVAULT = "https://neurovault.org/media/images/6065/"
AUTHOR_MAPS = {"confidence": "spmT_0001", "confidence by response": "spmT_0001_1", "quadratic by task": "spmT_0001_2",
               "global confidence, correct": "spmT_0001_3", "task": "spmT_0001_4", "confidence by task": "spmT_0001_7"}
READOUT_S = 0.030625               # TotalReadoutTime of 181 of the 220 BOLD sidecars that give one (part 1 lists them)
UNWARP = -1                        # direction of the field-map correction, tested in every participant in part 1
MOTION_MM = 4.0                    # Methods, Exclusion criteria


def nifti(blob):
    if blob[:2] == b"\x1f\x8b":
        blob = zlib.decompress(blob, 31)
    return nib.Nifti1Image.from_bytes(blob)


def vox_to_mm(affine, ijk):
    return ijk @ affine[:3, :3].T + affine[:3, 3]


def mm_to_vox(affine, xyz):
    return vox_to_mm(np.linalg.inv(affine), xyz)


def grid_mm(shape=MNI_SHAPE, affine=MNI_AFFINE):
    return vox_to_mm(affine, np.stack(np.meshgrid(*map(np.arange, shape), indexing="ij"), -1).reshape(-1, 3))


# ---------------------------------------------------------------- templates, masks, regions

def load_templates():
    """SPM's tissue probability maps as one T1-like image, and its ICV mask on the 3 mm grid."""
    with ThreadPoolExecutor(2) as pool:
        tpm, icv = [nifti(b) for b in pool.map(dc.get, [SPM_URL + "TPM.nii", SPM_URL + "mask_ICV.nii"])]
    p = np.asarray(tpm.dataobj, dtype=np.float32)
    # the usual T1 order of brightness: grey, white, CSF, bone, soft tissue, air
    t1 = (p * np.array([.6, 1., .2, .15, .55, 0.], np.float32)).sum(-1)
    v = mm_to_vox(icv.affine, grid_mm()).T
    mask = ndimage.map_coordinates(np.asarray(icv.dataobj).astype(np.float32), v, order=0).reshape(MNI_SHAPE) > 0
    v = mm_to_vox(tpm.affine, grid_mm()).T
    grey = ndimage.map_coordinates(p[..., 0], v, order=1).reshape(MNI_SHAPE)
    return {"t1": t1, "affine": tpm.affine, "mask": mask, "grey": grey}


def sphere(centre, radius=8.0):
    return (np.linalg.norm(grid_mm() - np.array(centre), axis=1) <= radius).reshape(MNI_SHAPE)


def load_atlases():
    """The two FSL atlases of M12, from FSL's own package, on the 3 mm grid. Returns masks by reading of O8."""
    want = {"Striatum/striatum-structural-1mm": "striatum",
            "NeubertVentralFrontalParcellation/VentralFrontal_thr25_1mm": "neubert",
            "NeubertVentralFrontalParcellation/VentralFrontal_thr75_summaryimage_1mm": "labels"}
    got = {}
    with tarfile.open(fileobj=io.BytesIO(dc.get(FSL_ATLASES)), mode="r:bz2") as tar:
        for m in tar:
            for k, name in want.items():
                if m.name.endswith(k + ".nii.gz"):
                    got[name] = nifti(tar.extractfile(m).read())
    return got


def atlas_masks(got):
    xyz = grid_mm()
    mirrored = xyz * [-1, 1, 1]

    def on_grid(vol, affine, pts, order):
        return ndimage.map_coordinates(vol.astype(np.float32), mm_to_vox(affine, pts).T, order=order).reshape(MNI_SHAPE)

    out = {"label": {}, "25": {}, "50": {}}
    st = got["striatum"]
    vs = on_grid(np.asarray(st.dataobj) == 1, st.affine, xyz, 1) >= .5   # label 1, ventral striatum, both sides
    nb = got["neubert"]
    prob = np.asarray(nb.dataobj, dtype=np.float32)
    best = prob.argmax(-1)
    for name, k in {"FPl": 10, "FPm": 11, "BA46": 9}.items():            # volume order of the atlas's XML
        vols = {"label": (best == k) & (prob[..., k] > 0), "25": prob[..., k] >= 25, "50": prob[..., k] >= 50}
        for reading, v in vols.items():
            # the atlas is of the right hemisphere; its mirror image gives the left (Methods, Regions of interest)
            out[reading][name] = (on_grid(v, nb.affine, xyz, 1) >= .5) | (on_grid(v, nb.affine, mirrored, 1) >= .5)
    for reading in out:
        out[reading]["ventral striatum"] = vs
        out[reading]["FPC"] = out[reading]["FPl"] | out[reading]["FPm"] | out[reading]["BA46"]
    return out


def load_author_maps():
    """The authors' group t maps (NeuroVault collection 6065) on the 3 mm grid, with each file's SHA-256."""
    import hashlib
    with ThreadPoolExecutor(6) as pool:
        blobs = list(pool.map(dc.get, [NEUROVAULT + v + ".nii.gz" for v in AUTHOR_MAPS.values()]))
    out, sums = {}, {}
    for name, b in zip(AUTHOR_MAPS, blobs):
        im = nifti(b)
        v = mm_to_vox(im.affine, grid_mm()).T
        out[name] = ndimage.map_coordinates(np.nan_to_num(np.asarray(im.dataobj, dtype=np.float32)), v,
                                            order=0).reshape(MNI_SHAPE)
        sums[name] = (AUTHOR_MAPS[name], im.shape, hashlib.sha256(b).hexdigest())
    return out, sums


PRINTED = {"rTPJ": ("confidence by response", (54, -46, 26)), "right STS": ("quadratic by task", (60, -43, 2)),
           "pre-SMA": ("quadratic by task", (0, 35, 47)), "right BA10": ("quadratic by task", (9, 65, -10))}


def regions(atlas, author_maps):
    """Every region the claims use: the spheres and atlas masks of M12, by reading of O8 ("FPl 25", "FPl 50"), and the
    authors' four clusters (O9b), cut from their maps at p < 0.001 around the printed peaks."""
    out = {"vmPFC": sphere((0, 46, -7)), "pMFC": sphere((0, 17, 46)), "precuneus": sphere((0, -57, 18)),
           "ventral striatum": atlas["label"]["ventral striatum"]}
    for reading, tail in (("label", ""), ("25", " 25"), ("50", " 50")):
        for name in ("FPl", "FPm", "BA46"):
            out[name + tail] = atlas[reading][name]
    u = stats.t.isf(.001, 34)
    for name, (m, peak) in PRINTED.items():
        # the response map is stored as no minus yes, so its cluster is negative
        out[name] = cluster_at(-author_maps[m] if name == "rTPJ" else author_maps[m], peak, u)
    return out


def cluster_at(t_map, peak, u):
    """The suprathreshold cluster (18 neighbours) that holds a point in mm, or None."""
    lab, _ = ndimage.label(t_map > u, structure=ndimage.generate_binary_structure(3, 2))
    i = tuple(np.round(mm_to_vox(MNI_AFFINE, np.array(peak, float))).astype(int))
    return (lab == lab[i]) if lab[i] else None


# ---------------------------------------------------------------- realignment

def rigid(q, centre):
    """4x4 matrix of a rotation (radians) about `centre` and a shift (mm)."""
    cx, cy, cz = np.cos(q[3:]); sx, sy, sz = np.sin(q[3:])
    rot = (np.array([[1, 0, 0], [0, cx, sx], [0, -sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
           @ np.array([[cz, sz, 0], [-sz, cz, 0], [0, 0, 1]]))
    m = np.eye(4)
    m[:3, :3] = rot
    m[:3, 3] = centre + q[:3] - rot @ centre
    return m


class Realigner:
    """Least-squares rigid registration to a reference volume, as spm_realign does (5 mm smoothing)."""

    def __init__(self, ref, affine, fwhm=5.0):
        self.fwhm, self.affine = fwhm, affine
        r = self.smooth(ref)
        inside = ndimage.binary_dilation(r > r.mean() * .8, iterations=2)
        inside[1::2, ::2] = inside[::2, 1::2] = False                     # half the voxels are enough
        ijk = np.argwhere(inside)
        self.x = vox_to_mm(affine, ijk)
        self.r = r[inside]
        g = np.stack([d[inside] for d in np.gradient(r)], 1) @ np.linalg.inv(affine)[:3, :3]   # per mm
        self.centre = self.x.mean(0)
        eps, cols = 1e-4, []
        for k in range(6):
            q = np.zeros(6); q[k] = eps
            m = rigid(q, self.centre)
            cols.append(((self.x @ m[:3, :3].T + m[:3, 3] - self.x) / eps * g).sum(1))
        self.j = np.stack(cols + [-self.r], 1).astype(np.float64)
        self.pinv = np.linalg.pinv(self.j)

    def smooth(self, v):
        return ndimage.gaussian_filter(v.astype(np.float32), self.fwhm / 2.3548 / 3.0, truncate=3)

    def __call__(self, vol, affine, start=None, iterations=24):
        """The matrix that takes a point of the reference (mm) to its place in `vol` (mm)."""
        v = self.smooth(vol)
        m = np.eye(4) if start is None else start.copy()
        inv, scale = np.linalg.inv(affine), 1.0
        for _ in range(iterations):
            t = inv @ m
            y = ndimage.map_coordinates(v, (self.x @ t[:3, :3].T + t[:3, 3]).T, order=1, mode="nearest")
            step = self.pinv @ (y - scale * self.r)
            m = m @ np.linalg.inv(rigid(step[:6], self.centre))
            scale -= step[6]
            if np.abs(step[:3]).max() < .005 and np.abs(step[3:6]).max() < 5e-5:
                break
        return m


def motion_parameters(m):
    """Three shifts (mm, of the scanner's origin) and three rotations (radians) of a rigid matrix, as SPM's rp files."""
    r = m[:3, :3]
    return np.array([*m[:3, 3], np.arctan2(r[1, 2], r[2, 2]), np.arcsin(np.clip(r[0, 2], -1, 1)),
                     np.arctan2(r[0, 1], r[0, 0])])


# ---------------------------------------------------------------- reading a participant

def images(files, subject):
    p = f"sub-{subject}/"
    return {n[len(p):]: {**f, "name": n} for n, f in files.items() if n.startswith(p) and n.endswith(".nii")}


def load_run(files, subject, run):
    im = nifti(dc.get(files[f"sub-{subject}/func/sub-{subject}_task-detectdiscrim_run-{run:02d}_bold.nii"]["url"]))
    return np.asarray(im.dataobj)[..., N_DUMMY:], im.affine


def sidecar(files, name):
    return json.loads(dc.get(files[name[:-4] + ".json"]["url"]))


def field_hz(files, subject):
    """The unwrapped, lightly smoothed field map in Hz, with its affine. The echo difference is the sidecar's deltaTE (ms)."""
    from skimage.restoration import unwrap_phase
    names = images(files, subject)
    phase = sorted(n for n in names if n.endswith("phasediff.nii"))[0]     # the first, when there are several
    mag = phase.replace("phasediff", "magnitude1")
    ph, mg = nifti(dc.get(names[phase]["url"])), nifti(dc.get(names[mag]["url"]))
    p = np.asarray(ph.dataobj, dtype=np.float32) / 4096 * np.pi            # Siemens units, -4096 to 4096 is -pi to pi
    m = np.asarray(mg.dataobj, dtype=np.float32)
    smooth = ndimage.gaussian_filter(m, 1)
    brain = ndimage.binary_fill_holes(ndimage.binary_opening(smooth > .3 * np.percentile(smooth, 98)))
    lab, _ = ndimage.label(brain)
    brain = lab == np.bincount(lab.ravel())[1:].argmax() + 1
    un = np.asarray(unwrap_phase(np.ma.array(p, mask=~brain), rng=0).filled(0), dtype=np.float32)
    un[brain] -= 2 * np.pi * np.round(np.median(un[brain]) / (2 * np.pi))
    echo = sidecar(files, names[phase]["name"])["deltaTE"] / 1000
    hz = un / (2 * np.pi * echo)
    # weighted smoothing fills the edge of the brain with its neighbours' values
    w = ndimage.gaussian_filter(brain.astype(np.float32), 1.2)
    f = ndimage.gaussian_filter(np.where(brain, hz, 0), 1.2)
    out = np.where(w > .05, f / np.maximum(w, .05), 0)
    return out, ph.affine, {"range": (float(p.min()), float(p.max())), "file": phase, "echo": echo}


def ants_image(data, affine):
    """An ANTs image from an array and its RAS affine (ANTs uses LPS)."""
    import ants
    a = np.diag([-1., -1, 1, 1]) @ affine
    sp = np.linalg.norm(a[:3, :3], axis=0)
    return ants.from_numpy(np.ascontiguousarray(data, dtype=np.float32), origin=a[:3, 3].tolist(),
                           spacing=sp.tolist(), direction=a[:3, :3] / sp)


def ants_points(xyz, transforms):
    import ants
    import pandas as pd
    d = pd.DataFrame(xyz * [-1, -1, 1], columns=["x", "y", "z"])
    return ants.apply_transforms_to_points(3, d, transforms)[["x", "y", "z"]].to_numpy() * [-1, -1, 1]


def resampled(data, affine, step):
    """The volume at a coarser isotropic step, after smoothing to match."""
    size = np.linalg.norm(affine[:3, :3], axis=0)
    f = step / size
    d = ndimage.gaussian_filter(data.astype(np.float32), .42 * np.maximum(f - 1, 0))
    shape = np.ceil(np.array(data.shape) / f).astype(int)
    a = affine.copy()
    a[:3, :3] = affine[:3, :3] * f
    v = mm_to_vox(affine, grid_mm(shape, a)).T
    return ndimage.map_coordinates(d, v, order=1).reshape(shape), a


def structural(t1, affine):
    """A structural image at 2 mm, cropped to its upper 184 mm and with its coil bias removed (N4), and its affine."""
    import ants
    ants.config.set_ants_deterministic(on=True, seed_value=1)   # its sampling of voxels; a standard choice of seed
    small, sa = resampled(t1, affine, 2.0)
    head = ndimage.binary_opening(small > .12 * np.percentile(small, 99), iterations=2)
    lo = max(0, int(np.where(head.mean((0, 1)) > .02)[0].max()) - 92)
    small, head, sa = small[:, :, lo:], head[:, :, lo:], sa.copy()
    sa[:3, 3] += sa[:3, 2] * lo
    mov = ants.n4_bias_field_correction(ants_image(small / np.percentile(small, 99), sa),
                                        mask=ants_image(head.astype(np.float32), sa), shrink_factor=4,
                                        spline_param=100, convergence={"iters": [50] * 4, "tol": 1e-7}).numpy()
    return ants_image(np.minimum(mov / np.percentile(mov[head], 98), 1.3), sa), sa


def normalize(mov, sa, tpl):
    """Affine and then nonlinear (ANTs SyN) registration of `structural`'s image to SPM's tissue maps, at 2 mm.

    After a first affine fit to the whole head, the affine and nonlinear steps look only at the ICV mask and 4 mm
    around it. Returns the nonlinear registration, which includes the affine one.
    """
    import ants
    tt, ta = resampled(tpl["t1"], tpl["affine"], 2.0)
    v = mm_to_vox(MNI_AFFINE, grid_mm(tt.shape, ta)).T
    brain = ndimage.map_coordinates(tpl["mask"].astype(np.float32), v, order=1).reshape(tt.shape) > .5
    fixed = ants_image(tt, ta)
    aff = ants.registration(fixed, mov, "Affine", aff_metric="mattes", aff_random_sampling_rate=.6,
                            singleprecision=True)
    near = ants_image(ndimage.binary_dilation(brain, iterations=2).astype(np.float32), ta)
    aff = ants.registration(fixed, mov, "Affine", initial_transform=aff["fwdtransforms"][0], mask=near,
                            aff_metric="mattes", aff_random_sampling_rate=.6, singleprecision=True)
    # both images without what lies outside the brain mask, so that the skull cannot pull the warp
    own = ants.apply_transforms(mov, ants_image(brain.astype(np.float32), ta), aff["fwdtransforms"],
                                whichtoinvert=[True]).numpy()
    bare = ants_image(mov.numpy() * (own > .5), sa)
    warp = ants.registration(ants_image(tt * brain, ta), bare, "SyNOnly", initial_transform=aff["fwdtransforms"][0],
                             syn_metric="CC", syn_sampling=2, reg_iterations=(40, 20, 0), singleprecision=True)
    return warp


def slice_timing(y, k):
    """Shift each voxel's series from the time of its slice to that of slice 24 (spm_slice_timing).

    y is voxels by time and k the slice of each voxel. Slices were taken in ascending order [code]; the
    dataset's SliceTiming says so in 127 of its 230 BOLD sidecars and is all zeros in the others.
    """
    n = y.shape[1]
    m = 2 ** int(np.ceil(np.log2(n + 48)))
    pad = m - n
    ramp = np.linspace(0, 1, pad, dtype=np.float32)
    f = np.fft.rfftfreq(m)
    out = np.empty_like(y)
    for s in np.unique(k):
        i = k == s
        full = np.concatenate([y[i], y[i][:, -1:] * (1 - ramp) + y[i][:, :1] * ramp], 1)
        lead = (REF_BIN - s) / BINS                                        # in volumes
        out[i] = np.fft.irfft(np.fft.rfft(full, axis=1) * np.exp(2j * np.pi * f * lead), m, axis=1)[:, :n]
    return out


def motion_only(files, subject, runs):
    """Largest displacement of each run, for the 4 mm rule (M1, O1)."""
    out = {}
    for run in runs:
        vols, a = load_run(files, subject, run)
        reg, m, ps = Realigner(vols[..., 0], a), None, []
        for t in range(vols.shape[3]):
            m = reg(vols[..., t], a, m)
            ps.append(motion_parameters(m))
        out[run] = np.array(ps)
    return out


def voxel_shift(files, subject, shape, affine):
    """Displacement of every voxel of an image along the phase-encoding axis, in voxels: the field in Hz times the
    total readout time. Also returns the voxels' indices and what was read about the field map."""
    hz, fa, info = field_hz(files, subject)
    ijk = np.stack(np.meshgrid(*map(np.arange, shape), indexing="ij"), -1).reshape(-1, 3).astype(float)
    shift = ndimage.map_coordinates(hz, mm_to_vox(fa, vox_to_mm(affine, ijk)).T, order=1) * READOUT_S
    return shift, ijk, {"phase_range": info["range"], "fieldmap": info["file"], "echo": info["echo"]}


def coregister(mov, vol, affine, ijk, shift):
    """Rigid registration of a volume, moved by `shift` along its second axis, to the structural image, and the match."""
    import ants
    w = ijk.copy(); w[:, 1] += shift
    ref = ants_image(ndimage.map_coordinates(vol, w.T, order=1).reshape(vol.shape), affine)
    r = ants.registration(mov, ref, "Rigid", aff_metric="mattes", aff_sampling=48, aff_random_sampling_rate=1.0)
    return r, -float(ants.image_mutual_information(mov, r["warpedmovout"]))


def _match(job):
    files, (subject, run) = _shared["args"][0], job
    vols, a = load_run(files, subject, run)
    first = vols[..., 0].astype(np.float32)
    shift, ijk, info = voxel_shift(files, subject, first.shape, a)
    t1 = nifti(dc.get(images(files, subject)[f"anat/sub-{subject}_T1w.nii"]["url"]))
    mov, _ = structural(np.asarray(t1.dataobj, dtype=np.float32), t1.affine)
    return subject, {**{k: coregister(mov, first, a, ijk, k * shift)[1] for k in (-1, 0, 1)}, **info}


def run_polarity(files, jobs, workers=4):
    """For {subject: run}, the match (mutual information) of the run's first kept volume to the structural image with
    the field-map shift subtracted (-1), left out (0) and added (1), and what was read about the field map."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), initializer=_start, initargs=(files,)) as pool:
        return dict(pool.map(_match, jobs.items()))


def preprocess(files, subject, runs, tpl, orders=(False,), limit=MOTION_MM):
    """Normalized series of a participant on the voxels around the ICV mask, unsmoothed, with the motion.

    Runs that move more than `limit` from their first volume are dropped (M1, O1a). The field-map shift is subtracted
    (UNWARP), the direction that part 1 tests in every participant.
    `orders` has False for slice timing after realignment (Methods), True for before it (the pipeline's order, the
    variant of O3); "series" holds one array for each.
    """
    out = {"motion": {}, "qc": {}}
    wide = ndimage.binary_dilation(tpl["mask"], iterations=2)
    first, ref_affine, reg = None, None, None
    mats, data = {}, {}
    for run in runs:
        vols, a = load_run(files, subject, run)
        if reg is None:
            first, ref_affine = vols[..., 0].astype(np.float32), a
            reg, coarse = Realigner(first, a), Realigner(first, a, 12.0)
        m = coarse(vols[..., 0], a, iterations=60)
        ms = []
        for t in range(vols.shape[3]):
            m = reg(vols[..., t], a, m)
            ms.append(m)
        mats[run], data[run] = ms, (vols, a)
        rel = np.array([motion_parameters(x @ np.linalg.inv(ms[0])) for x in ms])
        out["motion"][run] = rel
        if np.abs(rel[:, :3]).max() > limit:
            del mats[run], data[run]
    runs = [r for r in runs if r in data]
    out["runs"] = runs

    shift, ijk, info = voxel_shift(files, subject, first.shape, ref_affine)
    out["qc"].update(info)
    shape = first.shape
    out["qc"]["shift_sd"] = float(shift[(first > first.mean()).ravel()].std())

    # structural to template, then the undistorted reference to the structural
    names = images(files, subject)
    t1im = nifti(dc.get(names[f"anat/sub-{subject}_T1w.nii"]["url"]))
    mov, sa = structural(np.asarray(t1im.dataobj, dtype=np.float32), t1im.affine)
    warp = normalize(mov, sa, tpl)
    coreg, out["qc"]["mi"] = coregister(mov, first, ref_affine, ijk, UNWARP * shift)
    xyz = grid_mm()[wide.ravel()]
    in_t1 = ants_points(xyz, warp["fwdtransforms"])
    in_ref = ants_points(in_t1, coreg["fwdtransforms"])
    target = mm_to_vox(ref_affine, in_ref)
    m_affine = np.diag([-1., -1, 1, 1]) @ np.vstack([np.hstack([mov.direction * np.array(mov.spacing),
                                                                np.array(mov.origin)[:, None]]), [0, 0, 0, 1]])
    out["t1_mni"] = ndimage.map_coordinates(mov.numpy(), mm_to_vox(m_affine, in_t1).T, order=1)
    out["qc"]["t1_corr"] = float(np.corrcoef(out["t1_mni"][tpl["mask"][wide]],
                                             ndimage.map_coordinates(tpl["t1"], mm_to_vox(
                                                 tpl["affine"], xyz).T, order=1)[tpl["mask"][wide]])[0, 1])

    # the voxels of the reference grid that the normalized image draws on
    need = np.zeros(shape, bool)
    i = np.round(target).astype(int)
    ok = ((i >= 0) & (i < shape)).all(1)
    need[tuple(i[ok].T)] = True
    need = ndimage.binary_dilation(need, iterations=3)
    n_ijk = ijk[need.ravel()]
    moved = n_ijk.copy(); moved[:, 1] += UNWARP * shift[need.ravel()]
    n_mm = vox_to_mm(ref_affine, moved)
    series = {o: np.empty((len(xyz), NVOL * len(runs)), np.float32) for o in orders}
    in_slice = np.broadcast_to(np.arange(shape[2]), shape).ravel()
    for b, run in enumerate(runs):
        raw, a = data.pop(run)
        for slice_first, dest in series.items():
            vols = raw
            if slice_first:
                vols = slice_timing(raw.reshape(-1, NVOL).astype(np.float32), in_slice).reshape(*shape, NVOL)
            y = np.empty((len(n_ijk), NVOL), np.float32)
            for t in range(NVOL):
                tr = np.linalg.inv(a) @ mats[run][t]
                y[:, t] = ndimage.map_coordinates(vols[..., t].astype(np.float32),
                                                  (n_mm @ tr[:3, :3].T + tr[:3, 3]).T, order=3)
            if not slice_first:
                y = slice_timing(y, n_ijk[:, 2])
            full = np.zeros(shape, np.float32)
            for t in range(NVOL):
                full[need] = y[:, t]
                dest[:, b * NVOL + t] = ndimage.map_coordinates(full, target.T, order=3)
            del vols, y
    out["series"], out["wide"], out["epi"] = series, wide, series[False][:, :NVOL].mean(1)
    return out


def smooth_series(series, wide, mask, fwhm=6.0):
    """6 mm FWHM smoothing of each volume; returns time by voxels of `mask`."""
    out = np.empty((series.shape[1], int(mask.sum())), np.float32)
    box = np.zeros(wide.shape, np.float32)
    for t in range(series.shape[1]):
        box[wide] = series[:, t]
        out[t] = ndimage.gaussian_filter(box, fwhm / 2.3548 / 3.0, truncate=5)[mask]
    return out


# ---------------------------------------------------------------- first level

def spm_hrf():
    u = np.arange(int(np.ceil(32 / DT)) + 1)
    h = stats.gamma.pdf(u, 6, scale=1 / DT) - stats.gamma.pdf(u, 16, scale=1 / DT) / 6
    return h / h.sum()


HRF = spm_hrf()


def regressor(onsets, duration, weights, n_scans):
    """Boxcars (or sticks, duration 0) convolved with the canonical response, read at the middle slice."""
    n = n_scans * BINS
    u = np.zeros(n + BINS)
    for o, w in zip(onsets, np.broadcast_to(weights, len(onsets))):
        a = int(round(o / DT))
        b = a + max(int(round(duration / DT)), 1)
        if a < n and b > 0:
            u[max(a, 0):min(b, n)] += w
    return np.convolve(u, HRF)[:n][REF_BIN::BINS]


def model_events(events, trials, subject, runs, shift=0.0):
    """Trials and presses on the clock of the kept volumes, the runs end to end (M5).

    The onsets of 45 participants' files count from the first volume of the file, those of MP02376 and MP02408
    from the sixth (the notebook's data check). `shift` moves all events, for that check.
    """
    t = trials[(trials.subject == subject) & trials.run.isin(runs)].copy()
    e = events[(events.subject == subject) & events.run.isin(runs) & (events.trial_type == "button press")].copy()
    start = {}
    for k, r in enumerate(runs):
        early = t[t.run == r].onset.min() > 20
        start[r] = k * NVOL * TR - (CLOCK_S if early else 0.0) + FLASH_S + shift
    t["at"] = t.onset + t.run.map(start)
    e["at"] = e.onset + e.run.map(start)
    ins = []
    for k, r in enumerate(runs):   # [code] a 5 s screen when each block starts: the run's start, the first block's end
        ins += [k * NVOL * TR, t[(t.run == r) & (t.block == 0)]["at"].max() + 5.0]
    return t, e, np.array(ins)


def nuisance(t, e, ins, motion, runs):
    """M5's nuisance columns: missed trials, screens, three kinds of press, motion and its change, run means."""
    n = NVOL * len(runs)
    cols = [regressor(e[e.key_id.isin(k)]["at"], 0, 1.0, n) for k in (KEY_INDEX, KEY_MIDDLE, KEY_THUMB)]
    cols += [regressor(t[t.missed]["at"], TRIAL_S, 1.0, n), regressor(ins, 5.0, 1.0, n)]
    for k, r in enumerate(runs):
        m = motion[r]
        m = np.hstack([m, np.vstack([np.zeros(6), np.diff(m, axis=0)])])
        full = np.zeros((n, 13))
        full[k * NVOL:(k + 1) * NVOL, :12] = m - m.mean(0)
        full[k * NVOL:(k + 1) * NVOL, 12] = 1
        cols += list(full.T)
    x = np.stack(cols, 1)
    return x[:, np.ptp(x, axis=0) > 0] if len(runs) > 1 else x[:, (x != 0).any(0)]


def condition(cols, names, name, rows, n, powers=(1,)):
    """A trial regressor and its confidence modulators; one that is missing or constant is left out (O6)."""
    if not len(rows):
        return
    cols.append(regressor(rows["at"], TRIAL_S, 1.0, n)); names.append(name)
    c = rows.confidence - rows.confidence.mean()
    levels = rows.confidence.nunique()
    for p in powers:
        if levels > p:
            v = c ** p
            cols.append(regressor(rows["at"], TRIAL_S, (v - v.mean()).to_numpy(), n)); names.append(f"{name}*{p}")


def designs(t, n):
    """The design matrices of interest (M6 to M9 and the repeat and switch model), as {model: (names, X)}."""
    ok = t[~t.missed]
    out = {}

    def add(model, build):
        cols, names = [], []
        build(cols, names)
        out[model] = (names, np.stack(cols, 1))

    def dm1(c, k):
        for (task, st, resp), g in ok.assign(s=ok.signal).groupby(["task", "s", "resp"]):
            condition(c, k, f"{st}_{resp}", g, n)

    def gc(c, k):
        for v, name in ((1, "correct"), (0, "incorrect")):
            condition(c, k, name, ok[ok.correct == v], n)

    def qc(c, k):
        for resp in dc.RESPONSES:
            condition(c, k, resp, ok[ok.resp == resp], n, (1, 2))

    add("DM1", dm1); add("GC", gc); add("QC", qc)
    for task, pair in (("detection", ("yes", "no")), ("discrimination", ("clockwise", "anticlockwise"))):
        def cc(c, k):
            c.append(regressor(ok["at"], TRIAL_S, 1.0, n)); k.append("trial")
            for resp in pair:
                for lv in range(1, 7):
                    g = ok[(ok.resp == resp) & (ok.confidence == lv)]
                    if len(g):
                        c.append(regressor(g["at"], TRIAL_S, 1.0, n)); k.append(f"{resp}{lv}")
        add("CC " + task, cc)
    for reading in PAIRS:
        kind = pair_kind(t, reading)

        def sw(c, k):
            for task in ("detection", "discrimination"):
                for name in ("switch", "repeat"):
                    g = t[(kind == name) & (t.task == task)]
                    if len(g):
                        c.append(regressor(g["at"], TRIAL_S, 1.0, n)); k.append(f"{name} {task}")
            g = ok[kind[ok.index] == ""]
            c.append(regressor(g["at"], TRIAL_S, 1.0, n)); k.append("other")
        add("SW " + reading, sw)
    return out


PAIRS = ("a", "b", "a orientation", "b orientation")


def pair_kind(t, reading):
    """ "switch", "repeat" or "" for each trial; readings (a) and (b) of switch-against-repeat. Pairs with a
    missed trial are left out.

    Two trials pair when their stimulus is of the same category: present or absent in detection, clockwise or
    anticlockwise in discrimination ("sequential pairs of trials of the same stimulus category (for example, a signal
    present trial that was followed by a signal present trial)", Results, Computational models, paragraph 4). With
    "orientation" the raw stimulus code must be the same, so a present trial pairs only with one of its own orientation.
    """
    kind = t.trial_type.astype(object).copy()
    kind[:] = ""
    of = t.stimulus if "orientation" in reading else t.signal
    for _, g in t.assign(of=of).groupby(["run", "block"]):
        last = {}
        rows = list(zip(g.index, g.of, g.said, g.missed))
        for j, (i, s, r, miss) in enumerate(rows):
            before = (rows[j - 1] if j and rows[j - 1][1] == s else None) if reading[0] == "a" else last.get(s)
            if before is not None and not miss and not before[3]:
                kind[i] = "repeat" if before[2] == r else "switch"
            last[s] = rows[j]
    return kind


class Whitener:
    """AR(1) whitening within each run, then SPM's 128 s cosine high-pass filter within each run."""

    def __init__(self, n_runs, rho=None):
        self.n_runs = n_runs
        self.rho = np.zeros(n_runs) if rho is None else np.asarray(rho)
        k = int(np.fix(2 * NVOL * TR / HPF_S + 1))
        i = np.arange(NVOL)
        self.dct = np.stack([np.sqrt(2 / NVOL) * np.cos(np.pi * (2 * i + 1) * j / (2 * NVOL)) for j in range(1, k)], 1)

    def __call__(self, y):
        out = np.empty(y.shape, np.float64 if y.shape[1] < 2000 else np.float32)
        for r in range(self.n_runs):
            s = slice(r * NVOL, (r + 1) * NVOL)
            v, p = y[s], self.rho[r]
            w = np.concatenate([v[:1], (v[1:] - p * v[:-1]) / np.sqrt(1 - p * p)]) if p else v
            c = self.dct.astype(w.dtype)
            out[s] = w - c @ (c.T @ w)
        return out


def estimate_rho(y, x, n_runs, n_interest):
    """AR(1) coefficient of each run, pooled over the voxels an F-test at p < 0.001 selects (as spm_est_non_sphericity
    pools), corrected for the pull of the fitted columns on the residuals' autocorrelation."""
    k = Whitener(n_runs)
    kx, ky = k(x), k(y)
    q, _ = np.linalg.qr(kx)
    q0, _ = np.linalg.qr(kx[:, n_interest:])
    total = (ky ** 2).sum(0)
    rss, rss0 = total - ((q.T @ ky) ** 2).sum(0), total - ((q0.T @ ky) ** 2).sum(0)
    df1, df2 = q.shape[1] - q0.shape[1], len(x) - q.shape[1] - n_runs * k.dct.shape[1]
    with np.errstate(all="ignore"):
        use = (rss0 - rss) / df1 / (rss / df2) > stats.f.isf(1e-3, df1, df2)
    if use.sum() < 50:
        use = rss > 0
    e = ky[:, use] - q @ (q.T @ ky[:, use])
    e /= e.std(0)
    n, grid = NVOL, np.linspace(-.1, .7, 9)
    res = np.eye(len(x)) - q @ q.T
    out = []
    for r in range(n_runs):
        s = slice(r * n, (r + 1) * n)
        seen = (e[s][1:] * e[s][:-1]).sum() / (e[s] ** 2).sum()
        f = res[s, s] @ (np.eye(n) - k.dct @ k.dct.T)
        want = []
        for p in grid:
            c = f @ p_toeplitz(p, n) @ f.T
            want.append(np.trace(c, 1) / np.trace(c))
        out.append(float(np.clip(np.interp(seen, want, grid), 0, .7)))
    return out


def p_toeplitz(p, n):
    d = np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
    return np.where(d == 0, 1.0, np.sign(p) ** d * np.abs(p) ** d) if p else np.eye(n)


def fit(y_white, x, whiten):
    """Generalized least squares betas; y_white is already whitened and filtered."""
    return np.linalg.pinv(whiten(x)) @ y_white


def author_design(subject):
    """The physiological columns of the authors' design, {position of the run: 179 by 14}, and what its file says.

    The dataset has no physiological recordings. The SPM.mat files in the paper's repository keep the nuisance
    columns of each run, 12 of motion and, where recordings existed, 14 more; those 14 are used in a variant only.
    """
    import re
    import scipy.io
    b = dc.get(f"{CODE_URL}analyzed/DM431555/sub-{subject}/SPM.mat")
    spm = scipy.io.loadmat(io.BytesIO(b), struct_as_record=False, squeeze_me=True, variable_names=["SPM"])["SPM"]
    names, x = list(spm.xX.name), spm.xX.X
    cols = [i for i, n in enumerate(names) if n.split(" ")[1].startswith("R") and n.split(" ")[1][1:].isdigit()]
    out, at = {}, 0
    for k in range(np.size(spm.nscan)):
        s = slice(k * NVOL, (k + 1) * NVOL)
        block = []
        while at < len(cols) and np.ptp(x[s, cols[at]]) > 0:
            block.append(cols[at]); at += 1
        if len(block) > 12:
            out[k] = x[s][:, block[12:]]
    u = np.atleast_1d(np.atleast_1d(spm.Sess)[0].U)
    scans = [str(v) for v in np.atleast_1d(spm.xY.P)]
    info = {"orth": sorted({int(v.orth) for v in u}), "first onset": float(np.atleast_1d(u[0].ons)[0]),
            "runs": sorted({int(re.search(r"run-(\d+)", v).group(1)) for v in scans}),
            "prefix": sorted({re.search(r"([a-z]+)MP\d+-[^/\\]*$", v).group(1) for v in scans}),
            "bins": (int(spm.xBF.T), int(spm.xBF.T0)), "serial": str(spm.xVi.form)}
    return out, info


def author_trials(subject, region):
    """The authors' single-trial betas of a region ("FPl" or "rSTS"), one row per answered trial, from analyzed/DM200
    of the paper's repository (extractROIevents.m). Used only to see which reading of switch-against-repeat gives the
    printed test, never for an outcome."""
    import pandas as pd
    import scipy.io
    m = scipy.io.loadmat(io.BytesIO(dc.get(f"{CODE_URL}analyzed/DM200/sub-{subject}/{region}.mat")), squeeze_me=True)
    d = pd.DataFrame({"beta": m["mean_beta_vec"], "detection": m["detection_vec"], "stimulus": m["stimulus_vec"],
                      "response": m["response_vec"], "id": m["id"]})
    d["run"] = (d.id.diff() < 0).cumsum()
    return d


def scaled(y, n_runs):
    """Scale each run to a mean of 100 over the brain (spm_global: voxels above an eighth of the mean), in place."""
    scale = []
    for r in range(n_runs):
        s = slice(r * NVOL, (r + 1) * NVOL)
        g = y[s].mean(0)
        scale.append(100 / g[g > g.mean() / 8].mean())
        y[s] *= scale[-1]
    return scale


def fit_all(y, models, x0, n_runs, regions_y, t):
    """Voxelwise betas and region betas (each region with its own AR(1), O7a) of every model, and switch against repeat
    from single trials ("ST"), reading (ii) of that claim: one regressor per trial, then averages (DM200 in the code)."""
    x = models["DM1"][1]
    rho = estimate_rho(y, np.hstack([x, x0]), n_runs, x.shape[1])
    w = Whitener(n_runs, rho)
    yw = w(y)
    out = {"rho": rho, "beta": {}, "roi": {}}
    own = {}
    for k, v in regions_y.items():
        rw = Whitener(n_runs, estimate_rho(v, np.hstack([x, x0]), n_runs, x.shape[1]))
        own[k] = (rw, rw(v))
    for m, (names, x) in models.items():
        full = np.hstack([x, x0])
        out["beta"][m] = (names, fit(yw, full, w)[:len(names)].astype(np.float32))
        for k, (rw, v) in own.items():
            out["roi"][k, m] = (names, fit(v, full, rw)[:len(names), 0])
    ok = t[~t.missed]
    x = np.hstack([np.stack([regressor([a], TRIAL_S, 1.0, len(y)) for a in ok["at"]], 1), x0])
    pi = np.linalg.pinv(w(x))[:len(ok)]
    pis = {k: np.linalg.pinv(rw(x))[:len(ok)] for k, (rw, v) in own.items()}
    for reading in PAIRS:
        kind = pair_kind(t, reading)[ok.index].to_numpy()
        c = (kind == "switch") / (kind == "switch").sum() - (kind == "repeat") / (kind == "repeat").sum()
        out["beta"]["ST " + reading] = (["switch-repeat"], ((c @ pi) @ yw)[None].astype(np.float32))
        for k, (rw, v) in own.items():
            out["roi"][k, "ST " + reading] = (["switch-repeat"], (c @ pis[k]) @ v)
    return out, w, yw


def participant(files, events, trials, subject, runs, tpl, rois, decode_rois=(), variants=True):
    """All first-level results of one participant.

    `rois` are masks by name; for each the models are also fitted to the region's mean series with its own AR(1)
    (O7a). Voxelwise betas come back on the ICV mask. `decode_rois` get run-wise betas of unsmoothed data.
    `variants` refits every model with slice timing first, with the authors' physiological columns, and without the
    runs whose events fit the images best when moved by more than one volume (`clock_check`), where there are any.
    """
    import time as clock
    t0 = clock.time()
    p = preprocess(files, subject, runs, tpl, orders=(False, True) if variants else (False,))
    asked, runs = list(runs), p["runs"]
    mask, wide, series = tpl["mask"], p["wide"], p.pop("series")
    n_runs, n = len(runs), NVOL * len(runs)
    t1 = clock.time()

    def slim(fitted):
        """Of a variant, keep the maps that whole-brain tests or clusters use; the regions keep every model."""
        maps = {m: v for m, v in fitted[0]["beta"].items() if m.split(" ")[0] in ("DM1", "QC", "CC")}
        return {**fitted[0], "beta": maps}

    def setup(runs):
        t, e, ins = model_events(events, trials, subject, runs)
        return t, e, ins, nuisance(t, e, ins, p["motion"], runs), designs(t, NVOL * len(runs))

    t, e, ins, x0, models = setup(runs)

    def mean_series(y):
        return {k: y[:, m[mask]].mean(1, keepdims=True) for k, m in rois.items()}

    y = smooth_series(series[False], wide, mask)
    out = {"subject": subject, "runs": runs, "asked": asked, "qc": p["qc"], "motion": p["motion"],
           "bad": ~(y.std(0) > 0), "t1": p["t1_mni"].astype(np.float32), "epi": p["epi"], "decode": {}, "variant": {}}
    scale = scaled(y, n_runs)
    out["mean"] = y.mean(0)
    main, w, yw = fit_all(y, models, x0, n_runs, mean_series(y), t)
    out.update(main)
    out["clock"] = clock_check(yw[:, ::7], w, events, trials, subject, runs)
    del yw
    if n_runs >= 4:
        for name in decode_rois:
            out["decode"][name] = decode_betas(series[False][rois[name][wide]], t, e, ins, p["motion"], runs, scale,
                                               main["rho"])
    if variants:
        best = np.array(SHIFTS)[out["clock"].argmax(1)]
        kept = [r for r, b in zip(runs, best) if abs(b) <= TR + .01]
        if 2 <= len(kept) < n_runs:
            t_, _, _, x_, models_ = setup(kept)
            rows = np.concatenate([np.arange(k * NVOL, (k + 1) * NVOL) for k, r in enumerate(runs) if r in kept])
            out["variant"]["unsettled runs left out"] = slim(fit_all(y[rows], models_, x_, len(kept), mean_series(y[rows]), t_))
            out["variant"]["unsettled runs left out"]["runs"] = kept
        extra, out["design"] = author_design(subject)
        extra = {runs.index(out["design"]["runs"][k]): v for k, v in extra.items() if out["design"]["runs"][k] in runs}
        out["physio_runs"] = sorted(extra)
        if extra:
            cols = []
            for k, v in extra.items():
                full = np.zeros((n, v.shape[1])); full[k * NVOL:(k + 1) * NVOL] = v - v.mean(0)
                cols.append(full)
            out["variant"]["physiology"] = slim(fit_all(y, models, np.hstack([x0, *cols]), n_runs, mean_series(y), t))
        del y
        y = smooth_series(series[True], wide, mask)
        scaled(y, n_runs)
        out["variant"]["slice timing first"] = slim(fit_all(y, models, x0, n_runs, mean_series(y), t))
    out["seconds"] = (t1 - t0, clock.time() - t1)
    return out


SHIFTS = (-26.88, -23.52, -20.16, -16.8, -13.44, -10.08, -6.72, -3.36, 0, 3.36, 6.72, 10.08, 13.44, 16.8, 20.16, 23.52, 26.88)


def clock_check(yw, w, events, trials, subject, runs):
    """Share of each run's filtered variance that trials and presses explain when all events are moved by a shift."""
    n = NVOL * len(runs)
    out = np.empty((len(runs), len(SHIFTS)))
    const = np.zeros((n, len(runs)))
    for k in range(len(runs)):
        const[k * NVOL:(k + 1) * NVOL, k] = 1
    c = w(const)
    for j, sh in enumerate(SHIFTS):
        t, e, _ = model_events(events, trials, subject, runs, sh)
        x = np.stack([regressor(t[~t.missed]["at"], TRIAL_S, 1.0, n)]
                     + [regressor(e[e.key_id.isin(k)]["at"], 0, 1.0, n) for k in (KEY_INDEX, KEY_MIDDLE, KEY_THUMB)], 1)
        x = w(x)
        for k in range(len(runs)):
            s = slice(k * NVOL, (k + 1) * NVOL)
            q0 = c[s, k:k + 1] / np.linalg.norm(c[s, k])
            q, _ = np.linalg.qr(x[s] - q0 @ (q0.T @ x[s]))
            v = yw[s] - q0 @ (q0.T @ yw[s])
            out[k, j] = (((q.T @ v) ** 2).sum(0) / (v ** 2).sum(0)).mean()
    return out


def split_high(t, runs, reading, ties):
    """High or low confidence of correct discrimination trials, by a median split (cross-classification claim)."""
    c = t[(~t.missed) & (t.task == "discrimination") & (t.correct == 1)]
    med = c.groupby("run").confidence.transform("median") if reading == "b" else c.confidence.median()
    return (c.confidence > med) if ties == "i" else (c.confidence >= med)


def decode_betas(series, t, e, ins, motion, runs, scale, rho):
    """Run-wise betas (DM103 of the code) of hits, correct rejections and correct discrimination trials of high and
    low confidence, on unsmoothed voxels: {(split reading, ties): run by 4 by voxel}. NaN when a kind is absent."""
    y = series.T
    out = {}
    for reading in "ab":
        for ties in ("i", "ii"):
            high = split_high(t, runs, reading, ties)
            betas = np.full((len(runs), 4, y.shape[1]), np.nan, np.float32)
            for k, r in enumerate(runs):
                g = t[t.run == r].copy()
                g["at"] -= k * NVOL * TR
                h = e[e.run == r].copy(); h["at"] -= k * NVOL * TR
                ok = g[~g.missed]
                hi = high.reindex(ok.index)
                sets = [ok[(ok.resp == "yes") & (ok.correct == 1)], ok[(ok.resp == "no") & (ok.correct == 1)],
                        ok[hi == True], ok[hi == False]]                                       # noqa: E712
                rest = ok[(ok.correct == 0)]
                sets += [rest[rest.task == "detection"], rest[rest.task == "discrimination"]]
                have = [i for i, s in enumerate(sets) if len(s)]
                x = np.stack([regressor(sets[i]["at"], TRIAL_S, 1.0, NVOL) for i in have], 1)
                x0 = nuisance(g, h, ins[2 * k:2 * k + 2] - k * NVOL * TR, {r: motion[r]}, [r])
                w = Whitener(1, [rho[k]])
                b = fit(w(y[k * NVOL:(k + 1) * NVOL] * scale[k]), np.hstack([x, x0]), w)
                for j, i in enumerate(have):
                    if i < 4:
                        betas[k, i] = b[j]
            out[reading, ties] = betas
    return out


_shared = {}


def _start(*args):
    _shared["args"] = args


def _one(job):
    files, events, trials, tpl, rois, decode_rois, variants = _shared["args"]
    return participant(files, events, trials, job[0], job[1], tpl, rois, decode_rois, variants and job[0] in variants)


def _moves(job):
    return job, motion_only(_shared["args"][0], *job)


def run_motion(files, jobs, workers=4):
    """Motion of every volume against its run's first, {(subject, run): 179 by 6}, for {subject: runs}."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), initializer=_start, initargs=(files,)) as pool:
        done = list(pool.map(_moves, [(s, [r]) for s, runs in jobs.items() for r in runs]))
    return {(s, r): m for (s, _), d in done for r, m in d.items()}


def run_participants(files, events, trials, jobs, tpl, rois, decode_rois=(), variants=(), workers=4):
    """`participant` for each of {subject: runs}, four at a time; yields results as they finish. `variants` names the
    participants whose variants are fitted too."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor, as_completed
    order = sorted(jobs.items(), key=lambda kv: -len(kv[1]))
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), initializer=_start,
                             initargs=(files, events, trials, tpl, rois, decode_rois, variants)) as pool:
        for f in as_completed([pool.submit(_one, j) for j in order]):
            yield f.result()


# ---------------------------------------------------------------- group level

def one_sample(y):
    """t, z-equivalent, residuals and df over the rows that are not missing."""
    y = y[~np.isnan(y).any(1)]
    n = len(y)
    m, sd = y.mean(0), y.std(0, ddof=1)
    with np.errstate(all="ignore"):
        t = m / (sd / np.sqrt(n))
    return t, y - m, n


def t_to_z(t, df):
    return np.where(t > 0, stats.norm.isf(stats.t.sf(np.abs(t), df)), -stats.norm.isf(stats.t.sf(np.abs(t), df)))


def ec_density(t, df):
    """Euler characteristic densities of a t field (spm_ECdensity)."""
    a = 4 * np.log(2)
    b = np.exp(special.gammaln((df + 1) / 2) - special.gammaln(df / 2))
    c = (1 + t * t / df) ** ((1 - df) / 2)
    return np.array([stats.t.sf(t, df), a ** .5 / (2 * np.pi) * c, a / (2 * np.pi) ** 1.5 * c * t / (df / 2) ** .5 * b,
                     a ** 1.5 / (2 * np.pi) ** 2 * c * ((df - 1) * t * t / df - 1)])


def resels(mask, fwhm):
    """Resel counts of a mask (spm_resels_vol): points, edges, faces and cubes of the voxel lattice."""
    m = mask.astype(bool)
    p = m.sum()
    ex, ey, ez = (m[1:] & m[:-1]), (m[:, 1:] & m[:, :-1]), (m[:, :, 1:] & m[:, :, :-1])
    fxy = ex[:, 1:] & ex[:, :-1]; fxz = ex[:, :, 1:] & ex[:, :, :-1]; fyz = ey[:, :, 1:] & ey[:, :, :-1]
    cu = fxy[:, :, 1:] & fxy[:, :, :-1]
    ex, ey, ez, fxy, fxz, fyz, cu = (v.sum() for v in (ex, ey, ez, fxy, fxz, fyz, cu))
    rx, ry, rz = 1 / np.array(fwhm)
    return np.array([p - ex - ey - ez + fxy + fxz + fyz - cu,
                     (ex - fxy - fxz + cu) * rx + (ey - fxy - fyz + cu) * ry + (ez - fxz - fyz + cu) * rz,
                     (fxy - cu) * rx * ry + (fxz - cu) * rx * rz + (fyz - cu) * ry * rz, cu * rx * ry * rz])


def smoothness(resid, mask):
    """FWHM in voxels from the residuals of the group model (spm_est_smoothness)."""
    n, df = len(resid), len(resid) - 1
    e = resid / np.sqrt((resid ** 2).sum(0) / df)
    box = np.full((n,) + mask.shape, np.nan, np.float32)
    box[:, mask] = e
    d = []
    for ax in (1, 2, 3):
        g = np.full_like(box, np.nan)
        lo = [slice(None)] * 4; hi = [slice(None)] * 4
        lo[ax], hi[ax] = slice(None, -1), slice(1, None)
        g[tuple(lo)] = box[tuple(hi)] - box[tuple(lo)]
        d.append(g[:, mask])
    lam = np.array([[(a * b).sum(0) for b in d] for a in d]) / df
    ok = np.isfinite(lam).all((0, 1))
    lam = lam[:, :, ok]
    det = np.linalg.det(np.moveaxis(lam, 2, 0))
    img = np.sqrt(np.maximum(det, 0) / (4 * np.log(2)) ** 3).mean()
    xyz = np.sqrt(np.stack([lam[i, i] for i in range(3)]) / (4 * np.log(2))).mean(1)
    return 1 / (xyz * (img / xyz.prod()) ** (1 / 3))


def rf_p(k, t, df, r, n_clusters=1):
    """Corrected p of a cluster of k resels at height t (spm_P_RF); k = 0 gives the voxel-level p."""
    g = np.sqrt(np.pi) / special.gamma(np.arange(1, 5) / 2)
    ec = np.maximum(ec_density(t, df), np.finfo(float).eps)
    em = r / g * (ec * g)
    ek = ec[0] * r[3] / em[3]
    p = np.exp(-(special.gamma(2.5) / ek) ** (2 / 3) * k ** (2 / 3)) if k else 1.0
    return 1 - np.exp(-(em.sum() + np.finfo(float).eps) * p)


def clusters(t_map, resid, mask, df, search=None, height=.001):
    """Suprathreshold clusters of a t map with their FWE-corrected p over `search` (default the whole mask)."""
    fwhm = smoothness(resid, mask)
    where = mask if search is None else (search & mask)
    r = resels(where, fwhm)
    box = np.full(mask.shape, -np.inf)
    box[mask] = t_map
    box[~where] = -np.inf
    u = stats.t.isf(height, df)
    lab, n = ndimage.label(box > u, structure=ndimage.generate_binary_structure(3, 2))
    rows = []
    for c in range(1, n + 1):
        m = lab == c
        pk = np.unravel_index(np.where(m, box, -np.inf).argmax(), box.shape)
        rows.append({"voxels": int(m.sum()), "peak": tuple(int(v) for v in vox_to_mm(MNI_AFFINE, np.array(pk, float))),
                     "t": float(box[pk]), "z": float(t_to_z(box[pk], df)),
                     "p_cluster": float(rf_p(m.sum() / fwhm.prod(), u, df, r)),
                     "p_peak": float(rf_p(0, box[pk], df, r)), "mask": m})
    peak = np.unravel_index(box.argmax(), box.shape)
    info = {"fwhm": fwhm, "voxels": int(where.sum()), "max_t": float(box.max()),
            "max_at": tuple(int(v) for v in vox_to_mm(MNI_AFFINE, np.array(peak, float))),
            "max_p_fwe": float(rf_p(0, box.max(), df, r))}
    return sorted(rows, key=lambda v: v["p_cluster"]), info


# ---------------------------------------------------------------- contrasts over participants

DET = ["1_yes", "0_yes", "1_no", "0_no"]
DIS = ["1_clockwise", "0_clockwise", "1_anticlockwise", "0_anticlockwise"]


def _w(plus, minus=(), tail=""):
    return {**{k + tail: 1 for k in plus}, **{k + tail: -1 for k in minus}}


# M6 to M8; names are signal_response, with *1 and *2 for the linear and quadratic confidence modulators
CONTRASTS = {
    "confidence": ("DM1", _w(DET + DIS, (), "*1")),
    "confidence by task": ("DM1", _w(DET, DIS, "*1")),
    "confidence by response": ("DM1", _w(DET[:2], DET[2:], "*1")),                       # yes minus no
    "confidence by orientation": ("DM1", _w([DIS[0], DIS[1]], [DIS[2], DIS[3]], "*1")),  # clockwise minus anticlockwise
    "task": ("DM1", _w(DET, DIS)),
    "quadratic by task": ("QC", _w(["yes", "no"], ["clockwise", "anticlockwise"], "*2")),
    "response, linear, QC-DM": ("QC", _w(["yes"], ["no"], "*1")),
    "confidence, correct trials": ("GC", {"correct*1": 1}),
    "correct trials, main effect": ("GC", {"correct": 1}),
}


def contrast(names, beta, weights, whole=False):
    """Weighted sum of betas. Weights are rebalanced over the regressors a participant has (O6a); with `whole`, a
    participant who lacks one gets a missing value (O6b)."""
    out = 0.0
    for sign in (1, -1):
        want = [k for k, v in weights.items() if np.sign(v) == sign]
        have = [names.index(k) for k in want if k in names]
        if want and (not have or (whole and len(have) < len(want))):
            return np.full(np.shape(beta)[1:], np.nan)
        if want:
            out = out + sign * np.mean([beta[i] for i in have], 0)
    return out


def group_map(results, name, whole=False):
    model, w = CONTRASTS[name]
    return np.array([contrast(*r["beta"][model], w, whole) for r in results])


def region_values(results, region, name, mask=None, whole=False):
    """A contrast in a region, one value per participant: from the model of its mean series (O7a), or, with the
    region's `mask` over the ICV voxels, from the mean of the voxels' betas (O7b)."""
    model, w = CONTRASTS[name] if isinstance(name, str) else name
    if mask is not None:
        return np.array([contrast(r["beta"][model][0], r["beta"][model][1][:, mask].mean(1), w, whole) for r in results])
    return np.array([contrast(*r["roi"][region, model], w, whole) for r in results], float)


def confidence_curves(results, region, mask=None):
    """CC-DM betas, participants by response (yes, no, clockwise, anticlockwise) by confidence level (M9, M10)."""
    out = np.full((len(results), 4, 6), np.nan)
    for i, r in enumerate(results):
        for j, resp in enumerate(dc.RESPONSES):
            model = "CC detection" if j < 2 else "CC discrimination"
            if mask is None:
                names, b = r["roi"][region, model]
            else:
                names, b = r["beta"][model][0], r["beta"][model][1][:, mask].mean(1)
            for lv in range(6):
                if f"{resp}{lv + 1}" in names:
                    out[i, j, lv] = b[names.index(f"{resp}{lv + 1}")]
    return out


def coefficients(curves):
    """Linear and quadratic coefficients (M10) and their combinations over participants, as compareCoefs.m makes them."""
    import warnings
    c = np.array([[dc.quadratic(v) for v in p] for p in curves])
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        det, dis = np.nanmean(c[:, :2], 1), np.nanmean(c[:, 2:], 1)
        out = {}
        for k, name in enumerate(("linear", "quadratic")):
            out[name] = {"all": np.nanmean(c[:, :, k], 1), "detection": det[:, k], "discrimination": dis[:, k],
                         "task": det[:, k] - dis[:, k], "response": c[:, 0, k] - c[:, 1, k], "yes": c[:, 0, k],
                         "no": c[:, 1, k]}
    return out


def cross_classify(betas):
    """Mean of the two cross-classification accuracies, minus chance. Kinds are hits, correct rejections, high and low
    confidence; each run is left out in turn, the classifier trained on the other runs of one pair and tested on the
    left-out run of the other pair (make_design_xclass_cv), a linear SVM with C = 1 (The Decoding Toolbox's default)."""
    from sklearn.svm import SVC
    acc = []
    for train, test in (((0, 1), (2, 3)), ((2, 3), (0, 1))):
        hit = []
        for k in range(len(betas)):
            rest = np.delete(np.arange(len(betas)), k)
            x = np.concatenate([betas[rest, j] for j in train])
            y = np.repeat([1, 0], len(rest))
            ok = ~np.isnan(x).any(1)
            if len(set(y[ok])) < 2:         # no trial of one kind in the training runs
                continue
            clf = SVC(kernel="linear", C=1.0).fit(x[ok], y[ok])
            for j, label in zip(test, (1, 0)):
                if not np.isnan(betas[k, j]).any():
                    hit.append(clf.predict(betas[k, j][None])[0] == label)
        acc.append(np.mean(hit) if hit else np.nan)
    return np.mean(acc) - .5                # NaN when one of the two directions cannot be trained

