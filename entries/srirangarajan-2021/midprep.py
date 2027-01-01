"""Loading and preprocessing of OpenNeuro ds003858, snapshot 1.0.1 (Srirangarajan et al. 2021): three runs of
the Monetary Incentive Delay task per subject, at multi-band factors 1, 4 and 8.

Everything is streamed into memory from the addresses OpenNeuro gives for the snapshot; nothing is written to disk.

Where each parameter comes from. "M1" to "M9" and "O1" to "O10" are the shared methods and the open details listed
at the head of claims/srirangarajan-2021.yaml, which cites the paper.

- Steps and their order, 12 s dropped, 4 mm smoothing, percent signal change, high-pass at 1/90 Hz (0.011 Hz),
  concatenated affine transformations to MNI: M1 (Methods, "Data preprocessing").
- VOIs: M2 (Methods, "Data analysis"). The atlases are named there; where each is read from is in `ATLAS`.
- GLM: M8. Serial correlation is ARMA(1,1) by REML per voxel, the method of the 3dREMLfit program the paper names;
  the grid (a from 0 to 0.8, b from -0.8 to 0.8, step 0.1, non-negative lag-one correlation) is that program's default.
- The paper used AFNI, which cannot be installed from a Python lock file. Each AFNI step is replaced by the
  equivalent written here (standard choices, O10): Fourier slice-timing shift to the start of the volume; rigid-body
  registration by weighted least squares to the middle volume (the method of 3dvolreg) with cubic resampling;
  Gaussian smoothing; affine registration by mutual information (ANTs, after N4 bias correction of the T1) in place of align_epi_anat
  and 3dAllineate.
- Each subject's MB1 run is aligned to the T1 by an affine; the multi-band runs are aligned to the MB1 run rigidly. An
  affine per run to the T1 was tried first and misplaced some MB4 runs by several mm; it is kept as a variant ("own"),
  for the VOI time courses and the maps. (The CSF and white matter signals of the task model are the same in both.)
- VOIs are averaged on the 3.4 mm MNI grid. As a variant ("native") they are averaged over the run's own voxels that
  lie at least half inside the atlas region, with no regridding.
- CSF and white matter signals: the paper does not say which VOIs; the template's own tissue maps above 0.95,
  eroded once, are used (a standard choice).
- High-pass filter: the paper gives the cutoff and AFNI, not the program. `fourier_afni`, written after AFNI's 3dFourier, is the
  filter of the main analysis, as the authors' published time courses keep a frequency that it keeps and `bandpass` removes.
  `bandpass` was the main filter until the third verification round; the notebook repeats every criterion with it.
  The check of the clock (`task_lag`) still uses it.
- Haemodynamic response: t^8.6 exp(-t/0.547), the single gamma function of Cohen (1997), which the Methods cite.
"""

from __future__ import annotations

import gzip
import io
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import fft as sfft
from scipy import ndimage, sparse, stats

DATASET, VERSION = "ds003858", "1.0.1"
MBS = (1, 4, 8)
TR = {1: 2.0, 4: 0.5, 8: 0.5}
DROP_S = 12.0                 # M1
FWHM = 4.0                    # M1, mm
HIGHPASS = 1 / 90             # M1, Hz
VOX = 3.4                     # acquisition voxel, mm; group grid (O10)
# ANTs draws random samples of the image. The seed follows the registry's rule for claims, with a name of its own as all
# claims share the alignment; the first seed gives the results, the other four show how much the draws matter.
SEEDS = [(zlib.crc32(b"srirangarajan-2021/registration") + 1000 * k) % 2 ** 31 for k in range(5)]
SEED_MAPS = ("first100_mean", "first100_sd", "first100_tsnr", "first100_tsnrd", "down_tsnr", "down_tsnrd", "z", "resid_sd")
FIRST_MAPS = ("z_bins", "resid_sd_bins")         # the task model with the first filter, `bandpass`
VOIS = ("nacc", "mpfc", "ains", "v1", "m1")

TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009aAsym/tpl-MNI152NLin2009aAsym_res-1_"
ATLAS = {
    "t1": TF + "T1w.nii.gz", "brain": TF + "desc-brain_mask.nii.gz",
    "csf": TF + "label-CSF_probseg.nii.gz", "wm": TF + "label-WM_probseg.nii.gz",
    "cit168": "https://osf.io/download/w8zq2/?version=1",      # osf.io/jkzwp, v1.1.0, MNI 2009c asymmetric
    "hcp": "https://ndownloader.figshare.com/files/5594363",   # doi:10.6084/m9.figshare.3501911, on MNI 2009a
    "bn": "https://afni.nimh.nih.gov/pub/dist/atlases/afni_atlases_dist_2024_0503/BN_Atlas_246_1mm.nii.gz",
    "tal": "https://www.talairach.org/talairach.nii",
}


def get(url, tries=5):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=120)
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


# --- the snapshot ---------------------------------------------------------------------------------

def snapshot(version=VERSION):
    """Every file of the snapshot: name -> size, id (checksum) and its address pinned to the snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, version))
    for k in range(5):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
        if r.ok and r.json().get("data"):
            break
        time.sleep(5)
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def table(files, name):
    return pd.read_csv(io.BytesIO(get(files[name]["urls"][0])), sep="\t")


def bold_name(sub, mb):
    return f"{sub}/func/{sub}_task-MID_run-{mb}_bold.nii.gz"


CONDITIONS = ("+$5", "+$1", "+$0", "-$0", "-$1", "-$5")


def all_events(files, subjects):
    """The events tables of all runs. `label` is the trial type as deposited.

    sub-10 run-1 is written '$5', '($5)' and '$0', with no sign on the 24 $0 trials. Every other run has one and the
    same sequence of trial types, so `trial_type` of that run is taken from it, after checking that its 48 trials
    with money at stake agree with that sequence (shown in the notebook, finding-trial-labels)."""
    jobs = [(s, mb) for s in subjects for mb in MBS]
    with ThreadPoolExecutor(8) as ex:
        tabs = list(ex.map(lambda j: table(files, bold_name(*j).replace("_bold.nii.gz", "_events.tsv")), jobs))
    ev = dict(zip(jobs, tabs))
    good = [k for k, e in ev.items() if set(e.trial_type) == set(CONDITIONS)]
    order = ev[good[0]].trial_type.to_numpy()
    assert all((ev[k].trial_type.to_numpy() == order).all() for k in good)
    for k, e in ev.items():
        e["label"] = e.trial_type
        if k not in good:
            unsigned = np.array([c.strip("+-") for c in order])
            money = e.label.str.strip("()").to_numpy()
            loss = e.label.str.startswith("(").to_numpy()
            stake = unsigned != "$0"
            assert (money == unsigned).all() and (loss[stake] == np.char.startswith(order[stake].astype(str), "-")).all()
            e["trial_type"] = order
    return ev


def stream_bold(url):
    """A run as float32 (time, z, y, x), decompressed volume by volume as it downloads; and its header."""
    for k in range(4):
        try:
            with requests.get(url, stream=True, timeout=120) as r:
                r.raise_for_status()
                z, buf, hdr, out, t = zlib.decompressobj(31), bytearray(), None, None, 0
                for chunk in r.iter_content(2 ** 22):
                    buf += z.decompress(chunk)
                    if hdr is None:
                        if len(buf) < 352:
                            continue
                        hdr = nib.Nifti1Header(bytes(buf[:348]))
                        off = int(hdr["vox_offset"])
                        shape, dt = hdr.get_data_shape(), hdr.get_data_dtype()
                        nb = int(np.prod(shape[:3])) * dt.itemsize
                        out = np.empty((shape[3], shape[2], shape[1], shape[0]), np.float32)
                        del buf[:off]
                    n = len(buf) // nb
                    if n:
                        out[t:t + n] = np.frombuffer(bytes(buf[:n * nb]), dt).reshape(n, *out.shape[1:])
                        t += n
                        del buf[:n * nb]
            if t == shape[3]:
                slope = float(hdr["scl_slope"])
                if np.isfinite(slope) and slope not in (0.0, 1.0):
                    out *= slope
                return out, hdr
        except requests.RequestException:
            pass
        time.sleep(5)
    raise OSError("could not read " + url)


# --- template, atlases and VOIs --------------------------------------------------------------------

def mni_grid():
    """The 3.4 mm grid in MNI space that group maps and VOIs are on."""
    shape = (48, 58, 50)
    aff = np.diag([VOX, VOX, VOX, 1.0])
    aff[:3, 3] = [-79.9, -115.0, -67.0]
    return shape, aff


def _average_on_grid(vol, aff):
    """Mean of a 1 mm map within each 3.4 mm voxel (box average, then sampled at the voxel centre)."""
    shape, g = mni_grid()
    sm = ndimage.uniform_filter(np.asarray(vol, np.float32), size=3)
    ijk = np.stack(np.meshgrid(*[np.arange(s) for s in shape], indexing="ij"), -1).reshape(-1, 3)
    pts = nib.affines.apply_affine(np.linalg.inv(aff) @ g, ijk)
    return ndimage.map_coordinates(sm, pts.T, order=1, mode="constant").reshape(shape)


def tal_from_mni(p):
    """Brett's piecewise transform from MNI to Talairach coordinates, as in AFNI's conversion of TT_Daemon."""
    x, y, z = p.T
    up = z >= 0
    return np.stack([0.99 * x,
                     np.where(up, 0.9688 * y + 0.0460 * z, 0.9688 * y + 0.0420 * z),
                     np.where(up, -0.0485 * y + 0.9189 * z, -0.0485 * y + 0.8390 * z)], 1)


def atlases():
    """Template images and the VOIs of M2 on the 3.4 mm grid. NAcc has both readings of O9."""
    with ThreadPoolExecutor(8) as ex:
        im = {k: nifti(c) for k, c in zip(ATLAS, ex.map(get, ATLAS.values()))}
    shape, g = mni_grid()
    ijk = np.stack(np.meshgrid(*[np.arange(s) for s in shape], indexing="ij"), -1).reshape(-1, 3)
    mm = nib.affines.apply_affine(g, ijk)
    v = {}
    cit = im["cit168"].get_fdata(dtype=np.float32)            # volume 2 is NAC (labels.txt of the atlas)
    likely = (cit.argmax(3) == 2) & (cit[..., 2] > 1 - cit.sum(3)) & (cit[..., 2] > 0)
    v["nacc"] = _average_on_grid(likely, im["cit168"].affine) >= 0.5
    v["nacc_p50"] = _average_on_grid(cit[..., 2] > 0.5, im["cit168"].affine) >= 0.5
    bn = np.asarray(im["bn"].dataobj)
    v["ains"] = _average_on_grid(np.isin(bn, (167, 168)), im["bn"].affine) >= 0.5
    hcp = np.rint(im["hcp"].get_fdata())                      # V1 is label 1, +100 or +180 for the right side
    v["v1"] = _average_on_grid(np.isin(hcp, (1, 101, 181, 201)), im["hcp"].affine) >= 0.5
    d = np.minimum(*[np.linalg.norm(mm - c, axis=1) for c in ((5, 50, -1), (-5, 50, -1))])
    v["mpfc"] = (d <= 4.0).reshape(shape)
    names = im["tal"].header.extensions[0].get_content().decode("latin1").split("\n")
    left_pcg = [i for i, n in enumerate(names) if n.startswith("Left Cerebrum") and ".Precentral Gyrus.Gray Matter" in n]
    tal = np.isin(np.asarray(im["tal"].dataobj).squeeze(), left_pcg)
    # gyral label at 1 mm in MNI space, then the same box average as the others
    one = im["t1"]
    i1 = np.stack(np.meshgrid(*[np.arange(s) for s in one.shape], indexing="ij"), -1).reshape(-1, 3)
    p = nib.affines.apply_affine(np.linalg.inv(im["tal"].affine),
                                 tal_from_mni(nib.affines.apply_affine(one.affine, i1)))
    m1 = ndimage.map_coordinates(tal.astype(np.float32), p.T, order=1).reshape(one.shape)
    v["m1"] = _average_on_grid(m1, one.affine) >= 0.5
    # each VOI as points in MNI space with the volume (mm3) of one point, for the variant without regridding
    near = one.affine[:3, :3] @ i1.T + one.affine[:3, 3:]
    sphere = near.T[np.minimum(*[((near.T - c) ** 2).sum(1) for c in ((5, 50, -1), (-5, 50, -1))]) <= 16]
    inside = lambda m, a: (nib.affines.apply_affine(a, np.argwhere(m)), abs(np.linalg.det(a[:3, :3])))
    points = {"nacc": inside(likely, im["cit168"].affine), "nacc_p50": inside(cit[..., 2] > 0.5, im["cit168"].affine),
              "ains": inside(np.isin(bn, (167, 168)), im["bn"].affine), "v1": inside(np.isin(hcp, (1, 101, 181, 201)), im["hcp"].affine),
              "mpfc": (sphere, abs(np.linalg.det(one.affine[:3, :3]))), "m1": inside(m1 >= 0.5, one.affine)}
    brain = im["brain"].get_fdata(dtype=np.float32) > 0
    b = _average_on_grid(brain, im["brain"].affine) >= 0.5
    tissue = {k: ndimage.binary_erosion(im[k].get_fdata(dtype=np.float32) > 0.95) for k in ("csf", "wm")}
    t1 = im["t1"].get_fdata(dtype=np.float32)
    return {"voi": {k: m & b for k, m in v.items()}, "brain": b, "tissue": tissue, "t1": t1,
            "t1_affine": one.affine, "brain1": brain, "t1_grid": _average_on_grid(t1, one.affine),
            "points": points, "nacc_fine": (likely.astype(np.float32), im["cit168"].affine)}


# --- registration ----------------------------------------------------------------------------------

def _ants(vol, aff):
    """An ANTs image from an array and a RAS affine (ANTs works in LPS)."""
    import ants
    lps = np.diag([-1.0, -1.0, 1.0, 1.0]) @ aff
    sp = np.sqrt((lps[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(vol, np.float32), origin=tuple(lps[:3, 3]), spacing=tuple(sp),
                           direction=lps[:3, :3] / sp)


def _matrix(files):
    """The 4x4 RAS matrix, fixed point -> moving point, of ANTs affine transform files."""
    import ants
    t = [ants.read_transform(f) for f in files]
    p = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]], float)
    q = []
    for x in p:
        for tx in reversed(t):
            x = np.array(tx.apply_to_point(tuple(x)))
        q.append(x)
    q = np.array(q)
    m = np.eye(4)
    m[:3, 3] = q[0]
    m[:3, :3] = (q[1:] - q[0]).T
    f = np.diag([-1.0, -1.0, 1.0, 1.0])
    return f @ m @ f


def register(fixed, fixed_aff, moving, moving_aff, kind, mask=None, seed=SEEDS[0], start=None, **kw):
    """The matrix from fixed to moving. mask: the metric is computed in this region of the fixed image only, and
    neither image is cut. start: a matrix to start from."""
    import ants
    ants.config.set_ants_deterministic(True, seed)      # the random_seed argument of ants.registration has no effect
    f, m = _ants(fixed, fixed_aff), _ants(moving, moving_aff)
    if start is not None:
        import os
        import tempfile
        flip = np.diag([-1.0, -1.0, 1.0, 1.0])
        q = flip @ start @ flip
        t = ants.create_ants_transform(transform_type="AffineTransform", dimension=3, matrix=q[:3, :3], translation=q[:3, 3])
        name = tempfile.NamedTemporaryFile(suffix=".mat", delete=False).name
        ants.write_transform(t, name)
        kw["initial_transform"] = name
    r = ants.registration(f, m, type_of_transform=kind, aff_metric="mattes",
                          **({"mask": _ants(mask.astype(np.float32), fixed_aff), "mask_all_stages": True} if mask is not None else {}), **kw)
    if start is not None:
        os.remove(name)
    return _matrix(r["fwdtransforms"])


FINE = {"aff_iterations": (1000, 500, 250), "aff_shrink_factors": (4, 2, 1), "aff_smoothing_sigmas": (2, 1, 0)}


def even(vol, aff):
    """A T1 image without its receive field bias (N4), which is strong here, and with its brightest 0.5% cut off."""
    import ants
    i = _ants(vol, aff)
    v = ants.n4_bias_field_correction(i, mask=ants.get_mask(i), shrink_factor=3, spline_param=100).numpy()
    return np.minimum(v, np.percentile(v, 99.5)).astype(np.float32)


def align_t1(files, sub, at, seeds=SEEDS):
    """A subject's T1 image, its brain mask, and the matrix from MNI to T1 coordinates.

    The T1 is corrected for bias and aligned with its whole head; that is then refined with the metric taken over the
    template's brain (3 voxels wider) only. The first version of this entry cut the T1 with the mask that the whole
    head alignment gave, whose edge then held the fit in place: eleven subjects lay 2 to 4 mm off along z and sub-10 far
    off. It was replaced after round 1 of the verification on the agreement of the images alone (registration_check, which
    the notebook prints for both forms; `earlier_alignments`)."""
    im = nib.as_closest_canonical(nifti(get(files[f"{sub}/anat/{sub}_T1w.nii.gz"]["urls"][0])))
    t1, aff = two_mm(np.squeeze(im.get_fdata(dtype=np.float32)), im.affine)
    d, hdr = stream_bold(files[bold_name(sub, 1)]["urls"][0])
    return align_images(t1, aff, mean_image(d[int(round(DROP_S / TR[1])):]), hdr.get_best_affine(), at, seeds)


def align_images(t1, aff, ref, ref_aff, at, seeds=SEEDS):
    tpl, tpl_aff = two_mm(at["t1"], at["t1_affine"])
    br = two_mm(at["brain1"].astype(np.float32), at["t1_affine"])[0]
    wide = ndimage.binary_dilation(br > 0.5, iterations=3)
    raw, t1 = t1, even(t1, aff)
    head = register(tpl, tpl_aff, t1, aff, "Affine")
    tos = [register(tpl, tpl_aff, t1, aff, "Affine", wide, k, head, **FINE) for k in seeds]
    brain = resample(br, tpl_aff, t1.shape, aff, np.linalg.inv(tos[0])) > 0.5
    out = {"t1": t1, "affine": aff, "brain": brain, "mni2t1": tos[0], "ref": ref, "ref_affine": ref_aff}
    out["mni2ref"] = [to_t1(out, ref, ref_aff, k) @ m for k, m in zip(seeds, tos)]      # one per seed
    out["check"] = registration_check(out, tos, at)
    out["check"]["earlier"] = earlier_alignments(out, raw, at, seeds)
    return out


def earlier_alignments(t1, raw, at, seeds=SEEDS):
    """The two earlier forms of the alignment, for the check only: no result of the entry uses them.

    "round 1": the form the first verification round saw, under the first seed. The uncorrected T1 is cut with the mask that
    the whole head fit gives and aligned to the template cut at the same edge; the T1 cut 2 voxels outside the brain is then
    aligned to the MB1 mean image. It is scored on the same bias corrected T1 as the present form. "no rigid start": the
    present form with the step from T1 to MB1 started without a rigid fit, under every seed."""
    tpl, tpl_aff = two_mm(at["t1"], at["t1_affine"])
    br = two_mm(at["brain1"].astype(np.float32), at["t1_affine"])[0]
    wide, aff, k = ndimage.binary_dilation(br > 0.5, iterations=3), t1["affine"], seeds[0]
    inside = lambda v, m: resample(v, tpl_aff, raw.shape, aff, np.linalg.inv(m)) > 0.5
    first = register(tpl, tpl_aff, raw, aff, "Affine", seed=k)
    to = register(np.where(wide, tpl, 0), tpl_aff, np.where(inside(wide.astype(np.float32), first), raw, 0), aff, "Affine", seed=k)
    cut = np.where(ndimage.binary_dilation(inside(br, to), iterations=2), raw, 0)
    step = register(cut, aff, t1["ref"], t1["ref_affine"], "Affine", seed=k)
    old = registration_check({**t1, "mni2ref": [step @ to]}, [to], at)
    g = mni_grid()[1]
    pts = np.argwhere(at["voi"]["nacc"]) @ g[:3, :3].T + g[:3, 3]
    far = lambda a, b: float(np.linalg.norm(pts @ (a - b)[:3, :3].T + (a - b)[:3, 3], axis=1).mean())
    near = ndimage.binary_dilation(t1["brain"], iterations=2)
    free = [register(t1["t1"], aff, t1["ref"], t1["ref_affine"], "Affine", near, k) for k in seeds]
    size = [np.linalg.svd(m[:3, :3])[1] for m in free]
    return {"round 1": {**old["rows"][0], "NAcc moved in T1 (mm)": far(to, t1["mni2t1"]), "NAcc moved in MB1 (mm)": far(step @ to, t1["mni2ref"][0])}, "round 1 t1": old["t1"],
            "no rigid start": {"least scale": min(x.min() for x in size), "largest scale": max(x.max() for x in size),
                               "NAcc between seeds (mm)": max(far(m @ t1["mni2t1"], free[0] @ t1["mni2t1"]) for m in free)}}


CROP = ((40, 30, 26), np.array([[2.0, 0, 0, -39], [0, 2, 0, -19], [0, 0, 2, -31], [0, 0, 0, 1]]))     # 2 mm, about the NAcc


def mutual_information(x, y):
    h = np.histogram2d(x, y, 48)[0]
    p = h / h.sum()
    q = p.sum(1)[:, None] * p.sum(0)[None]
    return float((p[p > 0] * np.log(p[p > 0] / q[p > 0])).sum())


def registration_check(t1, tos, at):
    """How well a subject's images sit on the template, per seed, inside the template's brain on a 2 mm grid: mutual
    information of the T1 with the template, correlation of their edges (gradient magnitude), and the shift along each
    axis (up to 6 mm, by 1 mm) that would raise the mutual information most; the overlap (Dice) of the bright voxels of the
    MB1 mean image with the brain mask; and by how much the step from T1 to MB1 stretches. Also both images about the
    NAcc in MNI space, and the NAcc as each seed places it, in the frame of the first seed."""
    tpl, ta = two_mm(at["t1"], at["t1_affine"])
    b = two_mm(at["brain1"].astype(np.float32), at["t1_affine"])[0] > 0.5
    edges = lambda v: ndimage.gaussian_gradient_magnitude(v, 1.0)[b]
    on_tpl = lambda m: resample(t1["t1"], t1["affine"], tpl.shape, ta, m)
    rows = []
    for m, e in zip(tos, t1["mni2ref"]):
        a = on_tpl(m)
        row = {"T1 MI": mutual_information(a[b], tpl[b]), "T1 edges r": float(np.corrcoef(edges(a), edges(tpl))[0, 1])}
        for axis, name in enumerate("xyz"):
            v = {}
            for d in range(-6, 7):
                move = np.eye(4)
                move[axis, 3] = d
                v[d] = mutual_information(on_tpl(m @ move)[b], tpl[b])
            row["best shift " + name] = max(v, key=v.get)
        q = resample(t1["ref"], t1["ref_affine"], tpl.shape, ta, e)
        on = q > 0.3 * np.percentile(q[b], 90)
        size = np.linalg.svd((e @ np.linalg.inv(m))[:3, :3])[1]
        rows.append({**row, "MB1 Dice": float(2 * (on & b).sum() / (on.sum() + b.sum())), "T1 to MB1, least scale": size.min(), "largest": size.max()})
    nacc, aff = at["nacc_fine"]
    place = [resample(nacc, aff, *CROP, np.linalg.inv(e) @ t1["mni2ref"][0]) for e in t1["mni2ref"]]
    return {"rows": rows, "t1": resample(t1["t1"], t1["affine"], *CROP, tos[0]),
            "epi": resample(t1["ref"], t1["ref_affine"], *CROP, t1["mni2ref"][0]), "nacc": place}


def mean_image(d):
    """Mean of the 20 volumes in the middle of a run, axes x, y, z."""
    mid = len(d) // 2
    return d[mid - 10:mid + 10].mean(0).transpose(2, 1, 0)


def to_t1(t1, vol, aff, seed=SEEDS[0], start=None):
    """Affine (12 parameters) from the T1 to a run's mean image, with the metric taken over the brain (2 voxels wider),
    started from a rigid fit: both are images of one head. (The first version cut the T1 at that edge, and squeezed
    some runs to fit it. Without the rigid start, some seeds stretch the brain by up to 30%; see `earlier_alignments`.)"""
    near = ndimage.binary_dilation(t1["brain"], iterations=2)
    if start is None:
        start = register(t1["t1"], t1["affine"], vol, aff, "Rigid", near, seed)
    return register(t1["t1"], t1["affine"], vol, aff, "Affine", near, seed, start, **FINE)


def two_mm(vol, aff):
    """A map on a 2 mm grid, for registration (3.4 mm runs need no finer)."""
    z = np.sqrt((aff[:3, :3] ** 2).sum(0))
    shape = tuple(int(np.ceil(n * k / 2.0)) for n, k in zip(vol.shape, z))
    g = aff @ np.diag([*(2.0 / z), 1.0])
    return resample(ndimage.gaussian_filter(vol, 0.85 / z), aff, shape, g), g


def resample(src, src_aff, shape, aff, m=np.eye(4), order=1):
    """src on the grid (shape, aff), where m takes a point of that grid to a point of src (mm)."""
    M = np.linalg.inv(src_aff) @ m @ aff
    return ndimage.affine_transform(src, M[:3, :3], M[:3, 3], output_shape=shape, order=order)


def warp_matrix(points, aff, shape_xyz):
    """Trilinear interpolation weights, sparse: rows are points (mm), columns voxels (z, y, x order) of a run."""
    p = nib.affines.apply_affine(np.linalg.inv(aff), points)
    f = np.floor(p).astype(int)
    w = p - f
    nx, ny, nz = shape_xyz
    rows, cols, vals = [], [], []
    for c in np.ndindex(2, 2, 2):
        q = f + c
        ww = np.prod(np.where(np.array(c), w, 1 - w), 1)
        ok = ((q >= 0) & (q < [nx, ny, nz])).all(1) & (ww > 0)
        rows.append(np.nonzero(ok)[0])
        cols.append(((q[:, 2] * ny + q[:, 1]) * nx + q[:, 0])[ok])
        vals.append(ww[ok])
    return sparse.csr_matrix((np.concatenate(vals).astype(np.float32), (np.concatenate(rows), np.concatenate(cols))),
                             shape=(len(points), nx * ny * nz))


# --- preprocessing of a run -------------------------------------------------------------------------

def slice_time(d, offsets, tr):
    """Shift every slice to the start of its volume by Fourier interpolation, in place; a linear trend is set aside."""
    n = len(d)
    t = np.linspace(-1, 1, n, dtype=np.float32)
    nfft = sfft.next_fast_len(n + 32, real=True)
    freq = np.arange(nfft // 2 + 1) / nfft
    for z, off in enumerate(offsets):
        if off == 0:
            continue
        y = d[:, z].reshape(n, -1)
        m = y.mean(0)
        s = (t @ y) / (t @ t)
        y = y - m - np.outer(t, s)
        ph = np.exp(-2j * np.pi * freq * off / tr).astype(np.complex64)
        y = sfft.irfft(sfft.rfft(y, nfft, axis=0) * ph[:, None], nfft, axis=0)[:n]
        d[:, z] = (y + m + np.outer(t, s)).reshape(d[:, z].shape)


def _rigid(p):
    a, b, c = p[:3]
    Rx = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
    Ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
    Rz = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
    return Rz @ Ry @ Rx, np.asarray(p[3:])


class Motion:
    """Rigid-body registration of volumes (z, y, x) to a base by iterated weighted least squares on the base's
    derivatives, on images smoothed by one voxel, in mm about the volume's centre."""

    def __init__(self, base, mask):
        self.c = (np.array(base.shape) - 1) / 2
        b = ndimage.gaussian_filter(base, 1.0)
        idx = np.argwhere(mask)
        g = [np.gradient(b, axis=k)[mask] / VOX for k in range(3)]
        x = ((idx - self.c) * VOX).T.astype(np.float32)
        J = np.stack([g[2] * x[1] - g[1] * x[2], g[0] * x[2] - g[2] * x[0], g[1] * x[0] - g[0] * x[1],
                      *g, b[mask]], 1).astype(np.float32)
        w = b[mask] / b[mask].max()
        self.x, self.base = x, b[mask]
        self.P = (np.linalg.inv((J * w[:, None]).T @ J) @ (J * w[:, None]).T).astype(np.float32)

    def fit(self, vol, p0, iters=8):
        v = ndimage.gaussian_filter(vol, 1.0)
        R, t = _rigid(p0)
        for _ in range(iters):
            q = ((R.astype(np.float32) @ self.x).T + t.astype(np.float32)).T / VOX + self.c[:, None].astype(np.float32)
            r = ndimage.map_coordinates(v, q, order=1, mode="nearest") - self.base
            d = self.P @ r
            dR, dt = _rigid(d[:6])
            # inverse compositional step: T <- T o D^-1
            R = R @ dR.T
            t = t - R @ dt
            if np.abs(d[:3]).max() * 60 < 2e-3 and np.abs(d[3:6]).max() < 2e-3:
                break
        b = np.arcsin(-R[2, 0])
        return np.array([np.arctan2(R[2, 1], R[2, 2]), b, np.arctan2(R[1, 0], R[0, 0]), *t])


def highpass_basis(n, tr, lo=HIGHPASS, hi=None):
    """Which Fourier bins a brick-wall filter keeps (the zero bin is removed with the mean)."""
    f = np.arange(n // 2 + 1) / (n * tr)
    keep = f >= lo
    if hi is not None:
        keep &= f <= hi
    return keep


def bandpass(y, tr, lo=HIGHPASS, hi=None):
    """Brick-wall filter along the first axis after removing a linear trend (M1)."""
    n = len(y)
    t = np.linspace(-1, 1, n, dtype=y.dtype)
    y = y - y.mean(0)
    y = y - np.multiply.outer(t, (t @ y) / (t @ t))
    return sfft.irfft(sfft.rfft(y, axis=0) * highpass_basis(n, tr, lo, hi).reshape((-1,) + (1,) * (y.ndim - 1)), n, axis=0)


def _one35(n):
    """The shortest length of at least n that is a power of two times at most one 3 and at most one 5, as 3dFourier pads to."""
    return min(k * 2 ** a for k in (1, 3, 5, 15) for a in range(1, 16) if k * 2 ** a >= n)


def fourier_afni(y, tr, lo=HIGHPASS, hi=None):
    """The filter as AFNI's 3dFourier applies it (src/fourier_filter.c): the line through the first and last sample is taken
    out, the series is padded with zeros, and a cutoff is rounded down to a Fourier bin, which is kept. For a run of this
    dataset the padded length is 960 s, so 1/90 Hz becomes 10/960 = 0.0104 Hz. `bandpass` rounds up, to 10/872 = 0.0115 Hz."""
    n = len(y)
    m = _one35(n)
    w = np.linspace(0, 1, n, dtype=y.dtype)
    y = y - np.multiply.outer(1 - w, y[0]) - np.multiply.outer(w, y[-1])
    k = np.arange(m // 2 + 1)
    keep = (k >= int(lo * m * tr)) & ((k <= int(hi * m * tr)) if hi is not None else True)
    return sfft.irfft(sfft.rfft(y, m, axis=0) * keep.reshape((-1,) + (1,) * (y.ndim - 1)), m, axis=0)[:n]


def bandpass_low(y, tr, lo=HIGHPASS, hi=None):
    """`bandpass` with the cutoff a tenth lower, so 0.01 Hz for 1/90 Hz: a plain filter that also keeps the bin at 0.0103 Hz."""
    return bandpass(y, tr, 0.9 * lo, hi)


FILTERS = {"3dFourier": fourier_afni, "bins": bandpass, "bins, 0.01 Hz": bandpass_low}


def regressors(ev, n, tr):
    """The four contrast and two unit regressors of M8, in seconds from the first kept volume, sampled at each volume."""
    dt = 0.1
    m = int(round((n * tr + 30) / dt))
    onset = ev.onset.to_numpy() - DROP_S
    tt = np.arange(0, 20, dt)
    h = tt ** 8.6 * np.exp(-tt / 0.547)
    h /= h.sum()
    def box(w, start, dur):
        x = np.zeros(m)
        for o, k in zip(onset, w):
            if k:
                x[int(round((o + start) / dt)):int(round((o + start + dur) / dt))] += k
        return np.convolve(x, h)[:m][np.round(np.arange(n) * tr / dt).astype(int)]
    ty = ev.trial_type
    c = lambda a, b: (ty == a).to_numpy(float) - (ty == b).to_numpy(float)
    one = np.ones(len(ev))
    return np.column_stack([box(c("+$5", "+$0"), 0, 4), box(c("+$5", "+$0"), 6, 2), box(c("-$5", "-$0"), 0, 4),
                            box(c("-$0", "-$5"), 6, 2), box(one, 0, 4), box(one, 6, 2)])


def _whiten(Y, a, b):
    """Exact innovations of an ARMA(1,1) process, each scaled to unit variance, and the log determinant."""
    out = np.empty_like(Y)
    r = (1 + 2 * a * b + b * b) / (1 - a * a)
    out[0] = Y[0] / np.sqrt(r)
    logdet, e = np.log(r), Y[0].copy()
    for t in range(1, len(Y)):
        th = b / r
        r = 1 + b * b - b * b / r
        e *= -th
        e += Y[t]
        e -= a * Y[t - 1]
        np.multiply(e, 1 / np.sqrt(r), out=out[t])
        logdet += np.log(r)
    return out, logdet


def _gls(Y, X, a, b):
    Yw, ld = _whiten(Y, a, b)
    Xw, _ = _whiten(X.astype(np.float64), a, b)
    A = np.linalg.inv(Xw.T @ Xw)
    XY = Xw.T.astype(np.float32) @ Yw
    beta = A @ XY
    rss = np.maximum(np.einsum("ij,ij->j", Yw, Yw, dtype=np.float64) - (XY * beta).sum(0), 1e-12)
    n, p = X.shape
    reml = -0.5 * (ld - np.linalg.slogdet(A)[1] + (n - p) * np.log(rss))
    return reml, beta, rss / (n - p), A


def _valid(a, b):
    return (b + a) * (1 + a * b) >= -1e-9


def remlfit(Y, X):
    """ARMA(1,1) GLS per voxel with (a, b) by REML over the 3dREMLfit grid, searched at step 0.2 and then 0.1.

    With a = -b the process is white noise for every a, so those grid points tie, and rounding decides which one the finer
    search starts from. Single voxels near that line can so get another fit when only the order of the arithmetic changes."""
    V = Y.shape[1]
    best = np.full(V, -np.inf)
    ab = np.zeros((V, 2), int)               # in tenths
    beta, se = np.zeros(V), np.ones(V)
    fitted = np.zeros((X.shape[1], V), np.float32)
    def visit(ia, ib, which):
        if not (0 <= ia <= 8 and -8 <= ib <= 8 and _valid(ia / 10, ib / 10)) or not len(which):
            return
        L, B, s2, A = _gls(Y[:, which] if len(which) < V else Y, X, ia / 10, ib / 10)
        up = L > best[which]
        w = which[up]
        best[w], ab[w] = L[up], (ia, ib)
        beta[w], se[w] = B[0, up], np.sqrt(s2[up] * A[0, 0])
        fitted[:, w] = B[:, up]
    every = np.arange(V)
    for ia in range(0, 9, 2):
        for ib in range(-8, 9, 2):
            visit(ia, ib, every)
    coarse = ab.copy()
    for da in (-1, 0, 1):
        for db in (-1, 0, 1):
            if da or db:
                for c in np.unique(coarse, axis=0):
                    visit(c[0] + da, c[1] + db, np.nonzero((coarse == c).all(1))[0])
    resid_sd = np.empty(V)
    for k in range(0, V, 5000):
        r = Y[:, k:k + 5000] - X.astype(np.float32) @ fitted[:, k:k + 5000]
        resid_sd[k:k + 5000] = r.std(0, ddof=X.shape[1])
    return {"coef": beta, "se": se, "resid_sd": resid_sd, "ab": ab / 10}


def t_to_z(t, df):
    t = np.asarray(t, float)
    return np.sign(t) * stats.norm.isf(stats.t.sf(np.abs(t), df))


def series_maps(Y):
    """Mean, standard deviation, and standard deviation about a linear trend, along time."""
    n = len(Y)
    t = np.linspace(-1, 1, n, dtype=np.float32)
    m = Y.mean(0, dtype=np.float64)
    sd = Y.std(0, ddof=1, dtype=np.float64)
    s = (t @ (Y - m.astype(np.float32))) / (t @ t)
    sdd = np.sqrt(np.maximum(sd ** 2 * (n - 1) - s.astype(float) ** 2 * (t @ t), 0) / (n - 2))
    return m, sd, sdd


def process_run(url, sidecar, ev, mb, t1, at, threads=1, glm=True, keep=False, as_listed=False, known=None):
    """One run from stream to results: VOI time courses and maps on the 3.4 mm MNI grid. known: the
    alignments (one per seed, and the run's own affine) if they were found before."""
    clock = [("start", time.time())]
    tick = lambda s: clock.append((s, time.time()))
    d, hdr = stream_bold(url)
    tick("read")
    nt, nz, ny, nx = d.shape
    tr, aff = TR[mb], hdr.get_best_affine()
    info = {"shape": (nx, ny, nz, nt), "tr_header": float(hdr["pixdim"][4]), "zooms": tuple(float(z) for z in hdr.get_zooms()[:3]),
            "tr_sidecar": sidecar["RepetitionTime"], "n_slices_sidecar": len(sidecar["SliceTiming"]),
            "axes": "".join(nib.aff2axcodes(aff)), "global": d.mean((1, 2, 3), dtype=np.float64)}
    drop = int(round(DROP_S / tr))
    info["slice_means"] = np.stack([d[drop:, z][:, d[drop + 50:drop + 60, z].mean(0) > 0.3 * np.percentile(d[drop + 50], 98)]
                                    .mean(1) if (d[drop + 50:drop + 60, z].mean(0) > 0.3 * np.percentile(d[drop + 50], 98)).sum() > 50
                                    else np.full(nt - drop, np.nan) for z in range(nz)], 1)
    early = d[:drop + 40].copy()                  # only for the second reading of O7; cut to the first 12 s below
    d = d[drop:]
    n = len(d)
    mid = n // 2
    vol = mean_image(d)
    mean_epi = vol.transpose(2, 1, 0)
    # MNI to T1 (affine), T1 to the subject's MB1 run (affine), MB1 run to this run (rigid: same head, same voxels).
    # The variant aligns each run to the T1 by its own affine, started from the chain; with the 32 slices of MB4 that fit
    # can stretch the brain.
    chain = t1["mni2ref"]
    own = chain[0]
    if known:
        chain, own = known
    elif mb > 1:
        chain = [register(t1["ref"], t1["ref_affine"], vol, aff, "Rigid", seed=k) @ m for k, m in zip(SEEDS, chain)]
        own = to_t1(t1, vol, aff, start=chain[0] @ np.linalg.inv(t1["mni2t1"])) @ t1["mni2t1"]
    mni2epi = chain[0]
    tick("register")
    shape, g = mni_grid()
    brain_idx = np.argwhere(at["brain"])
    Ws = [warp_matrix(nib.affines.apply_affine(m @ g, brain_idx), aff, (nx, ny, nz)) for m in chain]
    covers = [np.asarray(w.sum(1)).ravel() > 0.99 for w in Ws]
    covered = covers[0]
    native = np.zeros(nz * ny * nx, bool)
    for w in Ws:
        native[w.indices] = True
    W_own = {v: warp_matrix(nib.affines.apply_affine(own @ g, np.argwhere(m)), aff, (nx, ny, nz)) for v, m in at["voi"].items()}
    for w in W_own.values():
        native[w.indices] = True
    native = native.reshape(nz, ny, nx)
    wide = ndimage.binary_dilation(native, iterations=2)
    # The sidecar's times belong to slices counted from the bottom of the head. sub-01 is stored that way; the other
    # runs are stored from the top, so for them the list is reversed (shown in the notebook, finding-slice-timing).
    offsets = np.array(sidecar["SliceTiming"])
    if aff[2, 2] < 0 and not as_listed:
        offsets = offsets[::-1]
    slice_time(d, offsets, tr)
    slice_time(early, offsets, tr)
    early = early[:drop]
    tick("slice timing")
    sig = mean_epi > 0.2 * np.percentile(mean_epi[native], 90)
    mot = Motion(d[mid], ndimage.binary_erosion(wide) & sig)
    wi = np.argwhere(wide)
    xc = ((wi - mot.c) * VOX).T.astype(np.float32)
    flat = np.flatnonzero(native.ravel())
    Y = np.empty((n, len(flat)), np.float32)
    E = np.empty((drop, len(flat)), np.float32)
    P = np.empty((n, 6))
    sigma = FWHM / VOX / 2.3548
    def apply(v, p):
        R, t = _rigid(p)
        q = ((R.astype(np.float32) @ xc).T + t.astype(np.float32)).T / VOX + mot.c[:, None].astype(np.float32)
        o = np.zeros_like(v)
        o[wide] = ndimage.map_coordinates(v, q, order=3, mode="nearest")
        return ndimage.gaussian_filter(o, sigma).ravel()[flat]
    def work(ts):
        p = np.zeros(6)
        for t in ts:
            p = mot.fit(d[t], p)
            P[t] = p
            Y[t] = apply(d[t], p)
    halves = [range(mid, n), range(mid - 1, -1, -1)]
    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(work, halves))
    p = P[0]
    for t in range(drop - 1, -1, -1):
        p = mot.fit(early[t], p)
        E[t] = apply(early[t], p)
    del d, early
    tick("motion")
    Wn = [w[:, flat] for w in Ws]
    def grid(x, i=0):
        return np.where(covers[i], Wn[i] @ np.asarray(x, np.float32), np.nan).astype(np.float32)
    W_all = warp_matrix(nib.affines.apply_affine(own @ g, brain_idx), aff, (nx, ny, nz))[:, flat]
    own_covers = np.asarray(W_all.sum(1)).ravel() > 0.99
    maps = {}                                     # in the run's own space until the end
    k = min(100, n)
    for name, block in (("first100", Y[:k]), ("first100_all", np.concatenate([E, Y[:100 - drop]])), ("whole", Y)):
        m, sd, sdd = series_maps(block)
        maps[name + "_mean"], maps[name + "_sd"], maps[name + "_sdd"] = m, sd, sdd
        with np.errstate(all="ignore"):
            maps[name + "_tsnr"], maps[name + "_tsnrd"] = m / sd, m / sdd
    step = int(round(2.0 / tr))
    D = Y[:n // step * step].reshape(n // step, step, -1).mean(1) if step > 1 else Y
    m, sd, sdd = series_maps(D)
    with np.errstate(all="ignore"):
        maps["down_tsnr"], maps["down_tsnrd"] = m / sd, m / sdd
    tick("maps")
    mean = Y.mean(0, dtype=np.float64).astype(np.float32)
    ok = mean > 0.1 * np.percentile(mean, 90)
    Y = np.where(ok, 100 * (Y - mean) / np.where(ok, mean, 1), 0).astype(np.float32)          # percent signal change
    gi = {tuple(i): j for j, i in enumerate(brain_idx)}
    at_rows = {v: np.array([gi[tuple(i)] for i in np.argwhere(mask)]) for v, mask in at["voi"].items()}
    voi_seeds = []
    for w, c in zip(Wn, covers):
        rows = {v: q[c[q]] for v, q in at_rows.items()}
        voi_seeds.append({v: np.asarray(w[q].mean(0)).ravel().astype(np.float32) @ Y.T if len(q) else np.full(n, np.nan)
                          for v, q in rows.items()})
    voi_raw = voi_seeds[0]
    info |= {"nvox_" + v: int(covered[q].sum()) for v, q in at_rows.items()}
    voi_own = {}
    for v, w in W_own.items():
        w = w[np.asarray(w.sum(1)).ravel() > 0.99][:, flat]
        voi_own[v] = np.asarray(w.mean(0)).ravel().astype(np.float32) @ Y.T if w.shape[0] else np.full(n, np.nan)
    voi_native, column = {}, np.full(nz * ny * nx, -1)
    column[flat] = np.arange(len(flat))
    for v, (pts, size) in at["points"].items():
        q = np.rint(nib.affines.apply_affine(np.linalg.inv(aff) @ mni2epi, pts)).astype(int)
        q = q[((q >= 0) & (q < [nx, ny, nz])).all(1)]
        count = np.bincount((q[:, 2] * ny + q[:, 1]) * nx + q[:, 0], minlength=nz * ny * nx)
        c = column[count * size >= 0.5 * abs(np.linalg.det(aff[:3, :3]))]
        c = c[c >= 0]
        voi_native[v] = Y[:, c].mean(1) if len(c) else np.full(n, np.nan)
        info["native_" + v] = len(c)
    nuis = []
    for k2 in ("csf", "wm"):
        pts = nib.affines.apply_affine(mni2epi @ at["t1_affine"], np.argwhere(at["tissue"][k2])[::5])
        w = np.asarray(warp_matrix(pts, aff, (nx, ny, nz))[:, flat].mean(0)).ravel().astype(np.float32)
        nuis.append(w @ Y.T)
    out = {"info": info, "motion": P, "voi": voi_raw, "voi_own": voi_own, "voi_native": voi_native, "voi_seeds": voi_seeds, "mni2epi": mni2epi,
           "mni2epi_own": own, "mni2epi_seeds": chain, "covered": covered,
           "epi_grid": grid(mean), "nuisance": np.array(nuis)}
    if glm:
        full = lambda x: np.where(ok, np.bincount(np.flatnonzero(ok), x, len(ok)), 0)
        def fit(filt):
            X = np.column_stack([regressors(ev, n, tr), P - P.mean(0), filt(np.array(nuis).T, tr)])
            # a volume moved by more than 1 mm from the one before (O6, reading a) gets its own regressor
            bad = np.flatnonzero(displacement(P) > 1)
            X = np.column_stack([filt(X, tr), np.ones(n), np.linspace(-1, 1, n)] + [np.eye(n)[:, [b]] for b in bad])
            return remlfit(filt(Y, tr).astype(np.float32)[:, ok], X), n - X.shape[1]
        if not as_listed:
            f, df = fit(bandpass)
            maps["z_bins"], maps["resid_sd_bins"] = full(t_to_z(f["coef"] / f["se"], df)), full(f["resid_sd"])
        f, df = fit(fourier_afni)
        maps["coef"], maps["se"], maps["resid_sd"] = full(f["coef"]), full(f["se"]), full(f["resid_sd"])
        maps["z"] = full(t_to_z(f["coef"] / f["se"], df))
        # the same with the frequencies taken out by the high-pass filter counted as lost degrees of freedom: the filter's trace,
        # which is the share of the padded series' frequencies removed times the samples of the run, without the mean
        m = _one35(n)
        lost = int(round(n * (2 * int(HIGHPASS * m * tr) - 1) / m)) - 1
        maps["z_df"] = full(t_to_z(f["coef"] / f["se"] * np.sqrt((df - lost) / df), df - lost))
        info["df"], info["df_filter"] = df, lost
        out["ab"] = np.array([np.mean(f["ab"][:, 0]), np.mean(f["ab"][:, 1]), np.mean(f["ab"][:, 0] >= 0.8)])
        tick("glm")
    out["maps"] = {k: grid(x) for k, x in maps.items()}
    out["maps_seeds"] = [out["maps"]] + [{k: grid(maps[k], i) for k in (*SEED_MAPS, *FIRST_MAPS) if k in maps} for i in range(1, len(Wn))]
    out["maps_own"] = {k: np.where(own_covers, W_all @ maps[k].astype(np.float32), np.nan).astype(np.float32) for k in SEED_MAPS if k in maps}
    import resource
    info["peak_gb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6
    info["seconds"] = {b[0]: round(b[1] - a[1], 1) for a, b in zip(clock, clock[1:])}
    if keep:
        out["Y"], out["flat"] = Y, flat
    return out


def displacement(P):
    """Euclidean norm of the volume-to-volume differences of the six motion parameters (mm and degrees, as AFNI's
    enorm): O6, reading a."""
    Q = np.column_stack([np.degrees(P[:, :3]), P[:, 3:]])
    return np.r_[0, np.sqrt((np.diff(Q, axis=0) ** 2).sum(1))]


# --- the whole dataset -------------------------------------------------------------------------------

_W = {}


def _init(files, at, sidecars, evs):
    _W.update(files=files, at=at, sidecars=sidecars, evs=evs)


def _t1(sub):
    return sub, align_t1(_W["files"], sub, _W["at"])


def _run(job):
    sub, mb, t1, kw = job
    return (sub, mb), process_run(_W["files"][bold_name(sub, mb)]["urls"][0], _W["sidecars"][mb], _W["evs"][sub, mb],
                                  mb, t1, _W["at"], **kw)


def process_all(files, at, sidecars, evs, subjects, workers=4):
    """Every run of every subject, a few at a time (each needs about 2.5 GB). Also the runs of the subjects whose
    slices are stored from the top of the head down, once more with the sidecar's slice times in stored order; and the
    registration check of every subject."""
    import multiprocessing as mp
    import os
    for k in ("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        os.environ[k] = "1"                    # one thread per worker; with a seed, the registration is repeatable
    with mp.get_context("spawn").Pool(workers, _init, (files, at, sidecars, evs)) as pool:
        t1 = dict(pool.imap_unordered(_t1, subjects))
        check = {s: x.pop("check") for s, x in t1.items()}
        jobs = [(s, mb, t1[s], {}) for mb in (8, 4, 1) for s in subjects]
        runs = dict(pool.imap_unordered(_run, jobs, chunksize=1))
        jobs = [(s, mb, t1[s], {"as_listed": True, "known": (runs[s, mb]["mni2epi_seeds"], runs[s, mb]["mni2epi_own"])})
                for mb in (8, 4, 1) for s in subjects if runs[s, mb]["info"]["axes"].endswith("I")]
        listed = dict(pool.imap_unordered(_run, jobs, chunksize=1))
    return runs, listed, check


# --- checks of the metadata against the data -----------------------------------------------------------

def slice_order_check(S, offsets, tr):
    """Mean correlation between neighbouring slices' average signals after undoing the slice times, with the list as
    given and reversed. Breathing and slow drifts reach neighbouring slices together, so the right order gives the
    higher correlation. TR 0.5 s: slices 1 and 3 apart, 0.15 to 0.45 Hz. TR 2 s: slices 12 apart, 0.02 to 0.12 Hz,
    as there reversing the list moves distant slices most."""
    from scipy import signal
    lo, hi, gaps = (0.15, 0.45, (1, 3)) if tr < 1 else (0.02, 0.12, (12,))
    ok = np.flatnonzero(np.isfinite(S).all(0))
    X = S[:, ok] / S[:, ok].mean(0) - 1
    X = signal.sosfiltfilt(signal.butter(3, [lo * 2 * tr, hi * 2 * tr], "band", output="sos"), X, axis=0)
    f, gap, out = np.fft.rfftfreq(len(X)), np.abs(ok[:, None] - ok[None]), {}
    for name, o in (("as listed", np.asarray(offsets)), ("reversed", np.asarray(offsets)[::-1])):
        Y = np.fft.irfft(np.fft.rfft(X, axis=0) * np.exp(-2j * np.pi * f[:, None] * o[ok] / tr), len(X), axis=0)
        out[name] = float(np.corrcoef(Y.T)[np.isin(gap, gaps)].mean())
    return out


def slice_means(files, sub, mb):
    """Average signal of the bright voxels of every slice of a run, after the first 12 s, and the slice axis."""
    d, hdr = stream_bold(files[bold_name(sub, mb)]["urls"][0])
    d = d[int(DROP_S / TR[mb]):]
    m = d[50:60].mean(0)
    keep = m > 0.3 * np.percentile(m, 98)
    S = np.stack([d[:, z][:, k].mean(1) if k.sum() > 50 else np.full(len(d), np.nan) for z, k in enumerate(keep)], 1)
    return S, "".join(nib.aff2axcodes(hdr.get_best_affine()))


def task_lag(x, ev, tr, shifts=np.arange(-10, 10.5, 0.5)):
    """Shift (s) of the events that best predicts a visual time course: cue, target and outcome as seen on the
    screen, convolved with the haemodynamic response. 0 when images and events share a clock."""
    dt, n = 0.1, len(x)
    tt = np.arange(0, 20, dt)
    h = tt ** 8.6 * np.exp(-tt / 0.547)
    r = []
    for s in shifts:
        u = np.zeros(int(n * tr / dt) + 1)
        for o in ev.onset.to_numpy() - DROP_S + s:
            for a, b in ((0, 2), (4, 4.5), (6, 8)):
                u[max(0, int(round((o + a) / dt))):max(0, int(round((o + b) / dt)))] = 1
        p = bandpass(np.convolve(u, h)[np.round(np.arange(n) * tr / dt).astype(int)], tr)
        r.append(np.corrcoef(p, x)[0, 1])
    return float(shifts[int(np.argmax(r))]), float(np.max(r))
