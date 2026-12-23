"""Temporal SNR of the raw fMRI runs of EBRAINS dataset 2WE9-RYF, per hemisphere (Murris et al. 2021, Table S6).

Where the parameters come from:

- tSNR is the temporal mean over the temporal SD of a voxel, averaged over (a) the brain voxels of a hemisphere or (b)
  its category-responsive patches: criterion of tables6-no-tsnr-asymmetry. The paper does not define it.
- The state of the images is not given either. Four are measured: with and without removal of motion, and without and with
  smoothing by a Gaussian of 4 mm FWHM, the last preprocessing step of the Methods ("fMRI analysis: pre-processing"). A
  fifth, 2 mm with motion removed, is no step of the paper: it is there because its tSNR is nearest to Table S6.
- Slow drift and the first volumes are kept in the main result, as the paper names no removal for tSNR. Two variants of
  every state are measured. One removes slow drift with the filter of the paper's run models, "high-pass filtering
  (128 s)" in SPM12 (Methods, first level GLM), as SPM builds it from cosines, at the TR of 2 s of the Methods. The other also
  leaves out the first five volumes (10 s), a standard choice for the time the signal takes to settle.
- Assumptions, because the paper's preprocessing (AFNI, a slice-by-slice realignment, ANTs) is not deposited: motion is
  removed by regressing out six rigid-body parameters, estimated for each volume from the gradients of the mean image;
  slice timing is not corrected; and each run's mean image is registered with SimpleITK to a reference run of the
  monkey (affine), that run to the monkey's template and the template to D99 (affine, then B-spline).
- Brain voxels are those of the deposited D99 template (above 0). The hemisphere is the sign of x in D99 space, as in
  the names of the deposited patches.
"""
from __future__ import annotations

import gzip
import os
import re
import zlib
from concurrent.futures import ProcessPoolExecutor

import nibabel as nib
import numpy as np
import SimpleITK as sitk
from scipy import ndimage

from murris import FMRI, fetch, load_map

TEMPLATES = FMRI + "fMRI_VTA-EM_association/templates/"
SEED = zlib.crc32(b"murris-2021/tables6-no-tsnr-asymmetry")              # for the voxels sampled in a registration
FWHM = 4.0                                                             # mm, Methods
STATES = ("raw", "motion removed", "4 mm", "4 mm, motion removed", "2 mm, motion removed")
DRIFT = ("as recorded", "high-pass 128 s", "high-pass, first 5 volumes left out")
KEYS = [(state, drift) for drift in DRIFT for state in STATES]         # order of the maps of a run
TR, CUTOFF, FIRST = 2.0, 128.0, 5                                      # s, s, volumes
SPHINX = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0], [0, 0, 0, 1.0]])   # scanner axes to brain axes
# Reference runs, and the rigid start (3 angles, 3 shifts in mm) that brings each to its template
REFERENCE = {"m1": "PRE_stim/m1/d2/funct/m1_d2_run_4.nii.gz", "m2": "PRE_stim/m2/d2/funct/m2_d2_run_5.nii.gz"}
START = {"m1": (-0.108, 0.0426, 0.0027, -10.6, 14.97, 44.68), "m2": (-0.2289, -0.012, -0.0159, -14.53, 17.83, 35.38)}


def high_pass(n):
    """Slow cosines (without the constant) that SPM's high-pass filter removes from n volumes, orthonormal."""
    k = np.arange(1, int(2 * n * TR / CUTOFF + 1))
    return np.sqrt(2 / n) * np.cos(np.pi * (2 * np.arange(n)[:, None] + 1) * k / (2 * n))


def run_tsnr(name):
    """Mean image and tSNR maps (one per entry of KEYS) of one raw run, in its own space, with its affine."""
    b = fetch(name)
    while b[:2] == b"\x1f\x8b":                                        # one file is compressed twice
        b = gzip.decompress(b)
    img = nib.Nifti1Image.from_bytes(b)
    Y = np.asarray(img.dataobj, dtype=np.float32)
    del b
    zooms = np.sqrt((img.affine[:3, :3] ** 2).sum(0))
    mean = Y.mean(3)
    head = mean > 0.12 * np.percentile(mean, 98)

    D = Y[head].T                                                      # volumes x head voxels
    grad = np.stack(np.gradient(mean), -1)                             # motion, linearised
    ijk = np.stack(np.meshgrid(*map(np.arange, mean.shape), indexing="ij"), -1) - (np.array(mean.shape) - 1) / 2
    G = np.concatenate([grad, np.cross(ijk, grad) / 30], -1)[head]
    motion = np.linalg.lstsq(G, (D - D.mean(0)).T, rcond=None)[0].T
    slow = [high_pass(len(D)), high_pass(len(D) - FIRST)]
    maps = {}

    def measure(state, D, moved):
        """tSNR of the volumes D under the three treatments of drift, with motion regressed out if `moved`."""
        for drift, first, cosines in zip(DRIFT, (0, 0, FIRST), (None, *slow)):
            d = D[first:]
            columns = ([motion[first:] - motion[first:].mean(0)] if moved else []) + ([cosines] if cosines is not None else [])
            var = d.var(0, dtype=np.float64)
            if columns:                                                # variance left after an orthogonal projection
                q = np.linalg.qr(np.hstack(columns))[0].astype(np.float32)
                var = var - ((q.T @ (d - d.mean(0))) ** 2).sum(0) / len(d)
            out = np.zeros(mean.shape, np.float32)
            out[head] = d.mean(0) / np.sqrt(np.maximum(var, 1e-12))
            maps[state, drift] = out

    def smooth(Y, fwhm):
        for axis in range(3):
            Y = ndimage.gaussian_filter1d(Y, fwhm / 2.355 / zooms[axis], axis=axis, truncate=3)
        return Y

    measure("raw", D, False)
    measure("motion removed", D, True)
    Y = smooth(Y, 2.0)
    measure("2 mm, motion removed", Y[head].T, True)
    Y = smooth(Y, np.sqrt(FWHM**2 - 2.0**2))                           # 2 mm and then this make 4 mm
    D = Y[head].T
    measure("4 mm", D, False)
    measure("4 mm, motion removed", D, True)
    maps = [maps[k] for k in KEYS]
    return dict(name=name, mean=mean, maps=np.stack(maps), affine=SPHINX @ img.affine, volumes=Y.shape[3])


# ---------------------------------------------------------------- registration
def to_sitk(a, affine):
    z = np.sqrt((affine[:3, :3] ** 2).sum(0))
    im = sitk.GetImageFromArray(np.asarray(a, np.float32).T)
    im.SetSpacing([float(v) for v in z])
    im.SetDirection((affine[:3, :3] / z).ravel().tolist())
    im.SetOrigin(affine[:3, 3].tolist())
    return im


def sample(maps, affine, transform, grid, k):
    """Values of maps of one space at the voxels k (flat indices) of a grid, by linear interpolation; 0 outside the maps.

    The transform is evaluated once for all maps."""
    field = sitk.TransformToDisplacementField(transform, sitk.sitkVectorFloat64, grid.GetSize(), grid.GetOrigin(), grid.GetSpacing(),
                                              grid.GetDirection())
    shift = np.moveaxis(sitk.GetArrayFromImage(field), -1, 0).transpose(3, 2, 1, 0).reshape(-1, 3)[k]
    ijk = np.stack(np.unravel_index(k, grid.GetSize()), -1)
    D = np.array(grid.GetDirection()).reshape(3, 3) * np.array(grid.GetSpacing())
    where = nib.affines.apply_affine(np.linalg.inv(affine), ijk @ D.T + np.array(grid.GetOrigin()) + shift).T
    return [ndimage.map_coordinates(m, where, order=1, output=np.float64) for m in maps]


def _method(metric, mask, shrink, smooth, share=None, seed=SEED):
    R = sitk.ImageRegistrationMethod()
    R.SetMetricAsCorrelation() if metric == "correlation" else R.SetMetricAsMattesMutualInformation(40)
    R.SetMetricFixedMask(mask)
    if share:
        R.SetMetricSamplingStrategy(R.REGULAR)
        R.SetMetricSamplingPercentage(share, seed)                     # without a seed it takes the clock
    R.SetInterpolator(sitk.sitkLinear)
    R.SetShrinkFactorsPerLevel(shrink)
    R.SetSmoothingSigmasPerLevel(smooth)
    return R


def _linear(fixed, moving, transform, mask, metric="mutual information", shrink=(2, 1), smooth=(1.5, 0.7), step=0.5, share=0.3,
            seed=SEED):
    R = _method(metric, mask, shrink, smooth, share, seed)
    R.SetOptimizerAsRegularStepGradientDescent(step, 0.003, 150)
    R.SetOptimizerScalesFromPhysicalShift()
    R.SetInitialTransform(transform, True)
    R.Execute(fixed, moving)
    return R.GetMetricValue()


def _bspline(fixed, moving, first, mask, mesh):
    b = sitk.BSplineTransformInitializer(fixed, mesh, 3)
    R = _method("mutual information", mask, [2], [1.5])
    R.SetMovingInitialTransform(first)
    R.SetInitialTransform(b, True)
    R.SetOptimizerAsGradientDescentLineSearch(1.0, 25, 1e-5, 8)
    R.SetOptimizerScalesFromPhysicalShift()
    R.Execute(fixed, moving)
    return b


def _near(brain, affine):
    return sitk.Cast(sitk.BinaryDilate(to_sitk(brain > 0, affine) > 0, [3] * 3), sitk.sitkUInt8)


def _affine(center, matrix=np.eye(3), shift=(0, 0, 0)):
    a = sitk.AffineTransform(3)
    a.SetCenter([float(x) for x in center])
    a.SetMatrix(np.asarray(matrix, float).ravel().tolist())
    a.SetTranslation([float(x) for x in shift])
    return a


def register_reference(ref, monkey, seed=SEED):
    """Transforms that take points of D99 space to the reference run, by way of the monkey's template."""
    sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)
    t, TA = load_map(TEMPLATES + f"{monkey}_template_1mm.nii")
    d, DA = load_map(TEMPLATES + "D99_template_1mm.nii")
    T, D = to_sitk(t, TA), to_sitk(d, DA)
    x = ref["mean"]
    core = x[tuple(slice(int(0.35 * s), int(0.65 * s)) for s in x.shape)]
    med = np.median(core[core > 0.15 * np.percentile(x, 98)])          # bright muscle around the skull is masked
    x = np.where(ndimage.binary_dilation(x > 2.6 * med) | (x > 2.2 * med), 0, x)
    E = to_sitk(x, ref["affine"])
    c = nib.affines.apply_affine(TA, np.array(t.shape) / 2)
    e = sitk.Euler3DTransform(c.tolist(), *START[monkey][:3], START[monkey][3:])
    a = _affine(c, e.GetMatrix(), START[monkey][3:])
    _linear(T, E, a, _near(t, TA), seed=seed)
    b = _bspline(T, E, a, _near(t, TA), [5, 6, 5])
    shift = nib.affines.apply_affine(TA, ndimage.center_of_mass(t > 0)) - nib.affines.apply_affine(DA, ndimage.center_of_mass(d > 0))
    g = _affine(nib.affines.apply_affine(DA, np.array(d.shape) / 2), shift=shift)
    _linear(D, T, g, _near(d, DA), seed=seed)
    h = _bspline(D, T, g, _near(d, DA), [8, 9, 7])
    return [a, b, g, h]


def run_values(run, ref, chain, regions, seed=SEED):
    """tSNR of one run averaged over each region of D99 space, by (region, state, drift), and the match with the reference."""
    sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)
    d, DA = regions["template"]
    cap = [np.minimum(r["mean"], np.percentile(r["mean"], 97)) for r in (ref, run)]
    fixed, moving = to_sitk(cap[0], ref["affine"]), to_sitk(cap[1], run["affine"])
    head = sitk.Cast(fixed > float(0.12 * np.percentile(ref["mean"], 98)), sitk.sitkUInt8)
    e = sitk.CenteredTransformInitializer(fixed, moving, sitk.Euler3DTransform(), sitk.CenteredTransformInitializerFilter.MOMENTS)
    _linear(fixed, moving, e, head, "correlation", (4, 2), (3, 1.5), 1.0, seed=seed)
    a = _affine(e.GetCenter(), e.GetMatrix(), e.GetTranslation())
    match = -_linear(fixed, moving, a, head, "correlation", (2,), (1.0,), seed=seed)
    D = to_sitk(d, DA)
    whole = sitk.CompositeTransform([sitk.Transform(x) for x in (a, *chain)])
    mean = sitk.GetArrayFromImage(sitk.Resample(to_sitk(run["mean"], run["affine"]), D, whole)).T
    brain = np.flatnonzero((d > 0).ravel())                            # the regions lie in the brain
    maps = sample(run["maps"], run["affine"], whole, D, brain)
    bright = mean.ravel()[brain]
    out = {}
    for label, use in (("", maps[0] > 0), (", without dark voxels", (maps[0] > 0) & (bright > 0.3 * np.median(bright)))):
        for region, mask in regions["masks"].items():
            k = mask.ravel()[brain] & use
            for (state, drift), m in zip(KEYS, maps):
                out[region + label, state, drift] = float(m[k].mean())
    return out, match, mean.astype(np.float32)


def reference(monkey):
    ref = run_tsnr(FMRI + "fMRI_VTA-EM_association/raw/" + REFERENCE[monkey])
    return dict(mean=ref["mean"], affine=ref["affine"])


def transform_job(job):
    """Transforms of one monkey's reference run under one seed; they cross process borders as their parameters."""
    ref, monkey, seed = job
    return [(type(t).__name__, tuple(t.GetParameters()), tuple(t.GetFixedParameters())) for t in register_reference(ref, monkey, seed)]


def _build(kind, p, fixed):
    t = sitk.AffineTransform(3) if kind == "AffineTransform" else sitk.BSplineTransform(3, 3)
    t.SetFixedParameters(fixed)
    t.SetParameters(p)
    return t


def one_run(job):
    """tSNR of one raw run in the regions of its monkey, under each seed. `job`: name, reference, transforms by seed, regions."""
    os.environ["OMP_NUM_THREADS"] = "1"
    name, ref, chains, regions = job
    run = run_tsnr(name)
    by_seed = [run_values(run, ref, [_build(*c) for c in chain], regions, seed) for seed, chain in chains.items()]
    _, match, mean = by_seed[0]
    phase, monkey, day, number = re.search(r"raw/(\w+)_stim/(m\d)/d(\d)/funct/.*run_(\d+)\.nii", name).groups()
    return dict(phase=phase.lower(), monkey=monkey, day=int(day), run=int(number), volumes=run["volumes"], match=match), [v for v, *_ in by_seed], mean


def regions_of(monkey, files):
    """Masks in D99 space: brain and category-responsive patches, left and right."""
    d, DA = load_map(TEMPLATES + "D99_template_1mm.nii")
    x = nib.affines.apply_affine(DA, np.moveaxis(np.indices(d.shape), 0, -1))[..., 0]
    masks = {f"(a) brain, {h}": (d > 0) & side for h, side in (("left", x < 0), ("right", x > 0))}
    for h in ("left", "right"):
        names = [n for n in files if f"functional_ROIs/{monkey}/D99_{monkey}_{h}_" in n]
        masks[f"(b) patches, {h}"] = np.any([load_map(n)[0] > 0 for n in names], 0) & (d > 0)
    return dict(template=(d, DA), masks=masks)


def all_runs(names, files, seeds=(0, 1000, 2000, 3000, 4000), workers=4):
    """`one_run` over all the runs, in parallel processes, with the registrations under SEED plus each of `seeds`;
    also the regions of each monkey."""
    monkeys = ("m1", "m2")
    seeds = [SEED + s for s in seeds]
    with ProcessPoolExecutor(workers) as ex:
        refs = dict(zip(monkeys, ex.map(reference, monkeys)))
        jobs = [(m, s) for m in monkeys for s in seeds]
        chains = dict(zip(jobs, ex.map(transform_job, [(refs[m], m, s) for m, s in jobs])))
    regions = {m: regions_of(m, files) for m in monkeys}
    jobs = [(n, refs[m], {s: chains[m, s] for s in seeds}, regions[m]) for n in names for m in [re.search(r"/(m\d)/d\d/funct", n).group(1)]]
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(one_run, jobs)), regions
