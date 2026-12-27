"""Loading and measures for DRYAD:qd4vd71 (Decramer et al. 2019), version 38603.

The files are read in place from the directory where the registry stages a Dryad version
(docs/archives/dryad.md), into memory. They hold figure values, not trials.

Where the parameters come from:
- HIGH_GAMMA, 80 to 120 Hz: the claims file (Methods, LFP analysis).
- WINDOWS, 0 to 400 ms and 50 to 300 ms after onset: the two readings of the claims file.
- Rows of the spectra are taken as 1 to 120 Hz in steps of 1 Hz. ASSUMPTION: the files give no
  frequency axis. There are 120 rows and the paper's high-gamma band ends at 120 Hz.
- ONSET, the sample of stimulus onset: ASSUMPTION, derived from the data. Power was divided by its mean
  in the interval before onset (Methods, LFP analysis), so the mean over that interval is exactly 1. In
  patient 1 it is exactly 1 over samples 0 to 199 and in patient 2 over samples 0 to 99, at 1,000 Hz.
- BANDS below 80 Hz: the conventional limits, a standard choice; the paper names no lower bands.
- LOWEST, 4 Hz: ASSUMPTION. The Methods exclude the lowest frequencies without a limit.
- TRIAL, the recorded span of a trial (ms before and after onset): the time axes of the spike files. With the
  first and last 100 ms discarded (Methods, LFP analysis) it gives the length of the LFP files.
- CYCLES, 7: "spectrotemporal resolution equal to 7" (Methods, LFP analysis), read as a Morlet wavelet of 7 cycles.
- Permutations: 1,000 in the paper. 10,000 here where a Bonferroni level needs a finer p.
"""
import hashlib
import io
import warnings
import zipfile
from pathlib import Path

import nibabel as nib
import numpy as np
import openpyxl
import scipy.io as sio
from scipy import stats

DATASET, VERSION = "qd4vd71", "38603"
STAGED = Path("/") / "tmp" / "dryad" / DATASET / VERSION
EPHYS, FMRI = "Neurophysiology_data.zip", "fMRI_Tmaps_anatomy.zip"
README = "README_for_Neurophysiology_data.txt"

ONSET = {"Pt1": 200, "Pt2": 100}
TRIAL = {"Pt1": (300, 800), "Pt2": (200, 500)}
CYCLES = 7
WINDOWS = {"0-400 ms": (0, 400), "50-300 ms": (50, 300)}
HIGH_GAMMA = (80, 120)
LOWEST = 4
BANDS = {"theta 4-7": (4, 7), "alpha 8-12": (8, 12), "beta 13-29": (13, 29), "low gamma 30-79": (30, 79),
         "high gamma 80-120": (80, 120)}
CONDITIONS = ["shapes_nsc", "shapes_scr", "lines_nsc", "lines_scr"]
ARRAY_MNI = {"Pt1": (55, -71, 1), "Pt2": (-55, -77, 6)}   # Table 1 of the paper


def digests(name):
    h5, h2 = hashlib.md5(), hashlib.sha256()
    with open(STAGED / name, "rb") as f:
        while block := f.read(1 << 22):
            h5.update(block)
            h2.update(block)
    return h5.hexdigest(), h2.hexdigest()


def members(archive):
    with zipfile.ZipFile(STAGED / archive) as z:
        return {i.filename: i.file_size for i in z.infolist()}


def read(archive, member):
    with zipfile.ZipFile(STAGED / archive) as z:
        return z.read(member)


def mat(member):
    m = sio.loadmat(io.BytesIO(read(EPHYS, member)))
    return {k: v for k, v in m.items() if not k.startswith("__")}


def sheets(member):
    """Every sheet of a workbook, as lists of rows."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        book = openpyxl.load_workbook(io.BytesIO(read(EPHYS, member)), data_only=True)
    return {ws.title: [list(r) for r in ws.iter_rows(values_only=True)] for ws in book}


def rates(member):
    """{condition: {avg, se, time}} of a spike-rate file (50 ms bins; `time` is the bin centre in ms)."""
    s = next(iter(mat(member).values()))[0, 0]
    return {c: {f: s[c][0, 0][f].ravel().astype(float) for f in ("avg", "se", "time")} for c in s.dtype.names}


def lfp(patient):
    """{condition: power, frequency x time x channel}: trial averages, normalized to the baseline."""
    s = mat(f"{patient}_lfpspectrum.mat")["allspec"][0, 0]
    return {c: s[c] for c in CONDITIONS}


def raw_rows(member):
    """The rows of a workbook's first sheet as text, for reading the parsers below against."""
    short = lambda v: "" if v is None else f"{v:g}" if isinstance(v, (int, float)) else str(v)
    for i, r in enumerate(next(iter(sheets(member).values())), 1):
        cells = [short(v) for v in r]
        while cells and not cells[-1]:
            cells.pop()
        if cells:
            yield f"{i:3d}: " + " | ".join(cells)


def figure2_workbook(title):
    """{condition: avg, se} of a block of the Figure 2 workbook: 10 bins of 50 ms from onset. Its two rows per curve are
    the mean plus and minus se."""
    rows = next(iter(sheets("Pt1_Pt2_nonscrambled_scrambled.xlsx").values()))
    i = next(k for k, r in enumerate(rows) if r[0] == title)
    out = {}
    for k, c in enumerate(CONDITIONS):
        up, down = (np.array(rows[i + j + 2 * k][1:11], float) for j in (2, 3))
        out[c] = {"avg": (up + down) / 2, "se": (up - down) / 2}
    return out


def ratio_null(patient, slope, cut, seed, trials=1000):
    """The mean of baseline-normalized power, frequency (1 to 120 Hz) x time, for noise with NO response.

    Dividing each trial by its own baseline and then averaging gives a mean above 1 after onset even when nothing happens,
    because the mean of 1/x is above 1/mean(x). Gaussian noise with power falling as 1/f**slope goes through the steps of
    the Methods: Morlet wavelets of 7 cycles, 100 ms dropped at each end, division by the mean before onset. cut: the trial
    is transformed as recorded, with zeros outside it; otherwise the noise goes on for 1 s at each side. The 50 Hz notch and
    the rule on artefact trials are left out. Rows below LOWEST stay at 0."""
    rng = np.random.default_rng(seed)
    (before, after), base = TRIAL[patient], ONSET[patient]
    n, pad, nfft = before + after, 0 if cut else 1000, 4096
    f = np.fft.fftfreq(nfft, 1e-3)
    amplitude = np.maximum(np.abs(f), 1.0) ** (-slope / 2)
    out = np.zeros((120, n - 200))
    for _ in range(trials // 50):
        x = np.fft.ifft(np.fft.fft(rng.standard_normal((50, nfft))) * amplitude).real[:, :n + 2 * pad]
        x = np.fft.fft(x - x.mean(1, keepdims=True), nfft)
        for hz in range(LOWEST, 121):
            wavelet = np.exp(-0.5 * ((f - hz) * CYCLES / hz) ** 2)
            p = np.abs(np.fft.ifft(x * wavelet)[:, pad + 100:pad + n - 100]) ** 2
            out[hz - 1] += (p / p[:, :base].mean(1, keepdims=True)).sum(0)
    return out / (trials // 50 * 50)


def exact_window(power, shortest=20):
    """The window over which one channel's power (frequency x time) comes closest to a mean of 1 at every frequency:
    the largest deviation over frequencies, the first sample and the length."""
    c = np.concatenate([np.zeros((len(power), 1)), np.cumsum(power, 1, dtype=float)], 1)
    best = (np.inf, 0, 0)
    for n in range(shortest, power.shape[1] + 1):
        off = np.abs((c[:, n:] - c[:, :-n]) / n - 1).max(0)
        if off.min() < best[0] - 1e-12:
            best = (float(off.min()), int(off.argmin()), n)
    return best


def rankings():
    """{(patient, signal, stimuli, curve): 20 values}, curve one of intact, scrambled, neighbors."""
    rows = next(iter(sheets("Pt1_Pt2_ranking.xlsx").values()))
    names = {"corresponding scr": "scrambled", "neighbours": "neighbors"}
    out, section, stimuli = {}, None, None
    for r in rows:
        if r[0] and "ranking" in str(r[0]) and r[1] is None and str(r[0]).startswith("pt"):
            patient, signal = str(r[0]).split()[:2]
            section = (patient.capitalize(), signal)
        elif r[0] and section:
            if str(r[0]).startswith("ranked"):
                stimuli, curve = r[0].split()[1], "intact"
            else:
                curve = names[r[0]]
            out[(*section, stimuli, curve)] = np.array(r[1:21], float)
    return out


def rf_maps():
    """{name: 5 x 5 map}, rows and columns as in the workbook."""
    rows = next(iter(sheets("Pt1_Pt2_receptivefields.xlsx").values()))
    return {rows[i][0]: np.array(rows[i + 1:i + 6], float) for i in range(2, len(rows)) if isinstance(rows[i][0], str)}


def stereo_curves():
    """{(signal, depth, curve): 16 bins of 50 ms after onset}."""
    rows = next(iter(sheets("Pt1_Pt2_stereo.xlsx").values()))
    out, signal, depth = {}, None, None
    for r in rows:
        label = str(r[0] or "")
        if label.startswith("Stereo "):
            signal = next((s for s in ("example", "avg sua", "avg mua") if s in label), None)
        elif label.startswith("depth"):
            depth = int(label.replace("depth", ""))
        elif label and r[1] is not None:
            out[(signal, depth, label)] = np.array(r[1:17], float)
    return out


def dprime_maps():
    """{patient: 10 x 10 map of d'}, NaN at the four corners without an electrode."""
    rows = next(iter(sheets("Pt1_Pt2_stereo_dprime.xlsx").values()))
    return {r[0]: np.array([[np.nan if v is None else v for v in q[:10]] for q in rows[i + 1:i + 11]], float)
            for i, r in enumerate(rows) if r[0] in ("Pt1", "Pt2")}


def slope(y, level=0.95):
    """Linear regression of y on rank 1 to n: slope, and its confidence interval."""
    x = np.arange(1, len(y) + 1)
    fit = stats.linregress(x, y)
    half = stats.t.ppf((1 + level) / 2, len(y) - 2) * fit.stderr
    return fit.slope, fit.slope - half, fit.slope + half


def slope_difference(a, b, level=0.95):
    """Difference of two slopes with its confidence interval (independent residuals)."""
    x = np.arange(1, len(a) + 1)
    fa, fb = stats.linregress(x, a), stats.linregress(x, b)
    half = stats.t.ppf((1 + level) / 2, 2 * len(a) - 4) * np.hypot(fa.stderr, fb.stderr)
    d = fa.slope - fb.slope
    return d, d - half, d + half


def rank_at(y, level):
    """The first rank at or above a level, and the rank nearest to it."""
    return int(np.argmax(y >= level)) + 1, int(np.abs(y - level).argmin()) + 1


def band_window(power, patient, band=HIGH_GAMMA, window=(0, 400)):
    """Mean power per channel over a band (Hz) and a window (ms after onset)."""
    a, b = ONSET[patient] + window[0], ONSET[patient] + window[1]
    return power[band[0] - 1:band[1], a:b].mean((0, 1))


def sign_flip(d, rng, n=10_000):
    """One-sided permutation test of mean(d) > 0: the two condition labels swapped within channels at random.
    d is channels, or channels x tests; returns p per test and the maximum-statistic p per test."""
    d = np.asarray(d, float).reshape(len(d), -1)
    seen = d.mean(0)
    t_seen = seen / (d.std(0, ddof=1) / np.sqrt(len(d)))
    count, count_max, done = np.zeros(d.shape[1]), np.zeros(d.shape[1]), 0
    ss = (d ** 2).sum(0)
    while done < n:
        k = min(1000, n - done)
        m = rng.choice([-1.0, 1.0], (k, len(d))) @ d / len(d)
        t = m / np.sqrt((ss / len(d) - m ** 2) / (len(d) - 1))
        count += (m >= seen).sum(0)
        count_max += (t.max(1)[:, None] >= t_seen).sum(0)
        done += k
    return (1 + count) / (n + 1), (1 + count_max) / (n + 1)


def first_of_two(above, times):
    """The time of the first of 2 consecutive bins after onset that are above the criterion (Methods, Spike rate
    analysis)."""
    post = np.where(times > 0)[0]
    return next((float(times[i]) for i in post[:-1] if above[i] and above[i + 1]), np.nan)


def rf_area(m, how, extent, smooth=0.0, level="half of maximum"):
    """Area (square degrees) of the interpolated 50 x 30 degree map above a level.
    extent "centers": the 25 positions span the full 50 x 30 degrees; "cells": they are the centers of 25 cells
    that tile it.
    level: "half of maximum" (of the map), "halfway from minimum to maximum", or a number."""
    from scipy.interpolate import RectBivariateSpline, RegularGridInterpolator
    from scipy.ndimage import gaussian_filter
    if smooth:
        m = gaussian_filter(m, smooth, mode="nearest")
    w, h = (25, 15) if extent == "centers" else (20, 12)
    cx, cy = np.linspace(-w, w, 5), np.linspace(-h, h, 5)
    gx, gy = np.arange(-24.95, 25, 0.1), np.arange(-14.95, 15, 0.1)
    px, py = np.clip(gx, -w, w), np.clip(gy, -h, h)
    if how == "cubic":
        v = RectBivariateSpline(cy, cx, m, kx=3, ky=3)(py, px)
    else:
        grid = np.stack(np.meshgrid(py, px, indexing="ij"), -1)
        v = RegularGridInterpolator((cy, cx), m, method=how)(grid)
    cut = level if isinstance(level, float) else v.max() / 2 if level == "half of maximum" else (v.max() + v.min()) / 2
    return float((v > cut).mean() * 50 * 30)


def volume(member):
    return nib.Nifti1Image.from_bytes(read(FMRI, member))


def t_map(member):
    """T values, affine, degrees of freedom, contrast name and the Bonferroni threshold at p < 0.05 (one-sided)."""
    im = volume(member)
    text = im.header["descrip"].tobytes().decode("latin1").strip("\x00 ")
    df = float(text.split("[")[1].split("]")[0])
    t = np.nan_to_num(np.asarray(im.dataobj).astype(float))
    return {"t": t, "affine": im.affine, "df": df, "contrast": text, "threshold": stats.t.isf(0.05 / (t != 0).sum(), df)}


def place_array(patient):
    """A rough position of the array in the patient's own images: the MNI152 template bundled with nilearn is
    registered to the deposited anatomy (dipy; affine by mutual information, then a nonlinear step), and Table 1's
    MNI coordinate is carried over. A description only: it decides no claim."""
    import logging
    warnings.filterwarnings("ignore", message="IProgress not found")
    from dipy.align.imaffine import AffineRegistration, MutualInformationMetric
    from dipy.align.imwarp import SymmetricDiffeomorphicRegistration
    from dipy.align.metrics import CCMetric
    from dipy.align.transforms import AffineTransform3D, RigidTransform3D, TranslationTransform3D
    from nilearn.datasets import load_mni152_brain_mask, load_mni152_template
    from scipy.ndimage import map_coordinates
    logging.getLogger("dipy").setLevel(logging.ERROR)
    template, mask = load_mni152_template(resolution=2), load_mni152_brain_mask(resolution=2)
    s, sa, inside = template.get_fdata(), template.affine, mask.get_fdata() > 0
    anatomy = volume(f"{patient}_anatomy_defaced.nii")
    moving = anatomy.get_fdata().astype(float)
    tm = t_map(f"{patient}_LO_spmT0001.nii")
    start = np.eye(4)      # the center of the T map's brain mask on the center of the template's
    start[:3, 3] = (nib.affines.apply_affine(tm["affine"], np.argwhere(tm["t"] != 0)).mean(0)
                    - nib.affines.apply_affine(sa, np.argwhere(inside)).mean(0))
    reg = AffineRegistration(metric=MutualInformationMetric(nbins=32, sampling_proportion=None),
                             level_iters=[200, 100, 20], sigmas=[3, 1, 0], factors=[4, 2, 1], verbosity=0)
    for transform in (TranslationTransform3D(), RigidTransform3D(), AffineTransform3D()):
        found = reg.optimize(s, moving, transform, None, static_grid2world=sa, moving_grid2world=anatomy.affine,
                             starting_affine=start, static_mask=inside.astype(np.int32))
        start = found.affine
    warped = found.transform(moving) * inside
    scale = lambda a: a / np.percentile(a[inside], 99)
    nonlinear = SymmetricDiffeomorphicRegistration(CCMetric(3, sigma_diff=2.0, radius=4), level_iters=[20, 10, 5])
    mapping = nonlinear.optimize(scale(s * inside), scale(warped), static_grid2world=sa, moving_grid2world=sa)
    point = np.array(ARRAY_MNI[patient], float)
    v = nib.affines.apply_affine(np.linalg.inv(sa), point)[:, None]
    step = np.array([map_coordinates(mapping.forward[..., i], v, order=1)[0] for i in range(3)])
    r = lambda a: float(np.corrcoef(a[inside], s[inside])[0, 1])
    return {"patient": patient, "affine": nib.affines.apply_affine(start, point),
            "affine + nonlinear": nib.affines.apply_affine(start, point + step),
            "r affine": r(warped), "r nonlinear": r(mapping.transform(warped))}


def plane(im, values, point, axes, half=70, step=1.0, order=1):
    """Values of an image on a plane through a point (mm), spanned by two axes (0 x, 1 y, 2 z)."""
    from scipy.ndimage import map_coordinates
    r = np.arange(-half, half + step, step)
    a, b = np.meshgrid(r, r)
    mm = np.tile(np.asarray(point, float), (*a.shape, 1))
    mm[..., axes[0]] += a
    mm[..., axes[1]] += b
    v = nib.affines.apply_affine(np.linalg.inv(im), mm)
    return map_coordinates(values, np.moveaxis(v, -1, 0), order=order)


def near(tm, point):
    """A T map around a point (mm in the patient's own space)."""
    index = np.round(nib.affines.apply_affine(np.linalg.inv(tm["affine"]), point)).astype(int)
    above = nib.affines.apply_affine(tm["affine"], np.argwhere(tm["t"] > tm["threshold"]))
    d = np.linalg.norm(above - point, axis=1)
    return {"T at point": tm["t"][tuple(index)], "nearest above threshold (mm)": d.min(),
            "voxels above within 5 mm": int((d <= 5).sum()), "within 10 mm": int((d <= 10).sum())}
