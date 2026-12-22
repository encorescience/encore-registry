"""Temporal SNR of the raw fMRI runs of EBRAINS dataset 2WE9-RYF, per hemisphere (Murris et al. 2021, Table S6).

Where the parameters come from:

- tSNR is the temporal mean over the temporal SD of a voxel, averaged over (a) the brain voxels of a hemisphere or (b)
  its category-responsive patches: criterion of tables6-no-tsnr-asymmetry. The paper does not define it.
- The state of the images is not given either. Four are measured: with and without removal of motion, and without and with
  smoothing by a Gaussian of 4 mm FWHM, the last preprocessing step of the Methods ("fMRI analysis: pre-processing"). A
  fifth, 2 mm with motion removed, is no step of the paper: it is there because its tSNR is nearest to Table S6.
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
SPHINX = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0], [0, 0, 0, 1.0]])   # scanner axes to brain axes
# Reference runs, and the rigid start (3 angles, 3 shifts in mm) that brings each to its template
REFERENCE = {"m1": "PRE_stim/m1/d2/funct/m1_d2_run_4.nii.gz", "m2": "PRE_stim/m2/d2/funct/m2_d2_run_5.nii.gz"}
START = {"m1": (-0.108, 0.0426, 0.0027, -10.6, 14.97, 44.68), "m2": (-0.2289, -0.012, -0.0159, -14.53, 17.83, 35.38)}


def run_tsnr(name):
    """Mean image and tSNR maps (one per state) of one raw run, in its own space, with its affine."""
    b = fetch(name)
    while b[:2] == b"\x1f\x8b":                                        # one file is compressed twice
        b = gzip.decompress(b)
    img = nib.Nifti1Image.from_bytes(b)
    Y = np.asarray(img.dataobj, dtype=np.float32)
    del b
    zooms = np.sqrt((img.affine[:3, :3] ** 2).sum(0))
    mean = Y.mean(3)
    head = mean > 0.12 * np.percentile(mean, 98)

    def ratio(D):                                                      # D: volumes x head voxels, mean not removed
        out = np.zeros(mean.shape, np.float32)
        out[head] = D.mean(0) / np.maximum(D.std(0), 1e-6)
        return out

    D = Y[head].T
    grad = np.stack(np.gradient(mean), -1)                             # motion, linearised
    ijk = np.stack(np.meshgrid(*map(np.arange, mean.shape), indexing="ij"), -1) - (np.array(mean.shape) - 1) / 2
    G = np.concatenate([grad, np.cross(ijk, grad) / 30], -1)[head]
    motion = np.linalg.lstsq(G, (D - D.mean(0)).T, rcond=None)[0].T
    q = np.linalg.qr(motion - motion.mean(0))[0].astype(np.float32)

    def both(D):
        return ratio(D), ratio(D - q @ (q.T @ D))

    def smooth(Y, fwhm):
        for axis in range(3):
            Y = ndimage.gaussian_filter1d(Y, fwhm / 2.355 / zooms[axis], axis=axis, truncate=3)
        return Y

    raw = both(D)
    Y = smooth(Y, 2.0)
    two = both(Y[head].T)
    Y = smooth(Y, np.sqrt(FWHM**2 - 2.0**2))                           # 2 mm and then this make 4 mm
    maps = [*raw, *both(Y[head].T), two[1]]
    return dict(name=name, mean=mean, maps=np.stack(maps), affine=SPHINX @ img.affine, volumes=Y.shape[3])


# ---------------------------------------------------------------- registration
def to_sitk(a, affine):
    z = np.sqrt((affine[:3, :3] ** 2).sum(0))
    im = sitk.GetImageFromArray(np.asarray(a, np.float32).T)
    im.SetSpacing([float(v) for v in z])
    im.SetDirection((affine[:3, :3] / z).ravel().tolist())
    im.SetOrigin(affine[:3, 3].tolist())
    return im


def _method(metric, mask, shrink, smooth, share=None):
    R = sitk.ImageRegistrationMethod()
    R.SetMetricAsCorrelation() if metric == "correlation" else R.SetMetricAsMattesMutualInformation(40)
    R.SetMetricFixedMask(mask)
    if share:
        R.SetMetricSamplingStrategy(R.REGULAR)
        R.SetMetricSamplingPercentage(share, SEED)                     # without a seed it takes the clock
    R.SetInterpolator(sitk.sitkLinear)
    R.SetShrinkFactorsPerLevel(shrink)
    R.SetSmoothingSigmasPerLevel(smooth)
    return R


def _linear(fixed, moving, transform, mask, metric="mutual information", shrink=(2, 1), smooth=(1.5, 0.7), step=0.5, share=0.3):
    R = _method(metric, mask, shrink, smooth, share)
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


def register_reference(ref, monkey):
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
    _linear(T, E, a, _near(t, TA))
    b = _bspline(T, E, a, _near(t, TA), [5, 6, 5])
    shift = nib.affines.apply_affine(TA, ndimage.center_of_mass(t > 0)) - nib.affines.apply_affine(DA, ndimage.center_of_mass(d > 0))
    g = _affine(nib.affines.apply_affine(DA, np.array(d.shape) / 2), shift=shift)
    _linear(D, T, g, _near(d, DA))
    h = _bspline(D, T, g, _near(d, DA), [8, 9, 7])
    return [a, b, g, h]


def run_values(run, ref, chain, regions):
    """tSNR of one run averaged over each region of D99 space: array (state, region), and the match with the reference."""
    sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)
    d, DA = regions["template"]
    cap = [np.minimum(r["mean"], np.percentile(r["mean"], 97)) for r in (ref, run)]
    fixed, moving = to_sitk(cap[0], ref["affine"]), to_sitk(cap[1], run["affine"])
    head = sitk.Cast(fixed > float(0.12 * np.percentile(ref["mean"], 98)), sitk.sitkUInt8)
    e = sitk.CenteredTransformInitializer(fixed, moving, sitk.Euler3DTransform(), sitk.CenteredTransformInitializerFilter.MOMENTS)
    _linear(fixed, moving, e, head, "correlation", (4, 2), (3, 1.5), 1.0)
    a = _affine(e.GetCenter(), e.GetMatrix(), e.GetTranslation())
    match = -_linear(fixed, moving, a, head, "correlation", (2,), (1.0,))
    D = to_sitk(d, DA)
    whole = sitk.CompositeTransform([sitk.Transform(x) for x in (a, *chain)])
    maps = [sitk.GetArrayFromImage(sitk.Resample(to_sitk(m, run["affine"]), D, whole)).T for m in (run["mean"], *run["maps"])]
    inside = maps[0] > 0.3 * np.median(maps[0][d > 0])
    out = {}
    for label, use in (("", maps[1] > 0), (", without dark voxels", (maps[1] > 0) & inside)):
        for region, mask in regions["masks"].items():
            k = mask & use
            for state, m in zip(STATES, maps[1:]):
                out[region + label, state] = float(m[k].mean())
    return out, match, maps[0].astype(np.float32)


def load_transform_job(monkey):
    ref = run_tsnr(FMRI + "fMRI_VTA-EM_association/raw/" + REFERENCE[monkey])
    chain = register_reference(ref, monkey)
    # transforms cross process borders as their parameters
    return monkey, dict(mean=ref["mean"], affine=ref["affine"]), [
        (type(t).__name__, tuple(t.GetParameters()), tuple(t.GetFixedParameters())) for t in chain]


def _build(kind, p, fixed):
    t = sitk.AffineTransform(3) if kind == "AffineTransform" else sitk.BSplineTransform(3, 3)
    t.SetFixedParameters(fixed)
    t.SetParameters(p)
    return t


def one_run(job):
    """tSNR of one raw run in the regions of its monkey. `job`: name, reference, transforms, regions."""
    os.environ["OMP_NUM_THREADS"] = "1"
    name, ref, chain, regions = job
    run = run_tsnr(name)
    values, match, mean = run_values(run, ref, [_build(*c) for c in chain], regions)
    phase, monkey, day, number = re.search(r"raw/(\w+)_stim/(m\d)/d(\d)/funct/.*run_(\d+)\.nii", name).groups()
    return dict(phase=phase.lower(), monkey=monkey, day=int(day), run=int(number), volumes=run["volumes"], match=match), values, mean


def regions_of(monkey, files):
    """Masks in D99 space: brain and category-responsive patches, left and right."""
    d, DA = load_map(TEMPLATES + "D99_template_1mm.nii")
    x = nib.affines.apply_affine(DA, np.moveaxis(np.indices(d.shape), 0, -1))[..., 0]
    masks = {f"(a) brain, {h}": (d > 0) & side for h, side in (("left", x < 0), ("right", x > 0))}
    for h in ("left", "right"):
        names = [n for n in files if f"functional_ROIs/{monkey}/D99_{monkey}_{h}_" in n]
        masks[f"(b) patches, {h}"] = np.any([load_map(n)[0] > 0 for n in names], 0)
    return dict(template=(d, DA), masks=masks)


def all_runs(names, files, workers=4):
    """`one_run` over all the runs, in parallel processes; also the reference images."""
    with ProcessPoolExecutor(2) as ex:
        refs = {m: (r, c) for m, r, c in ex.map(load_transform_job, ("m1", "m2"))}
    regions = {m: regions_of(m, files) for m in refs}
    jobs = [(n, *refs[m], regions[m]) for n in names for m in [re.search(r"/(m\d)/d\d/funct", n).group(1)]]
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(one_run, jobs)), regions
