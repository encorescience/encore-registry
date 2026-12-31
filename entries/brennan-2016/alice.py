"""Loading and measures for OpenNeuro ds002322 (the Alice fMRI dataset), snapshot 1.0.4.

Everything is read from the pinned snapshot into memory; nothing is written to disk.

Where the parameters come from ("criterion" is the claims file claims/brennan-2016.yaml, which
cites the paper; "paper" is a passage of the paper):

- point events at word offsets, canonical HRF, orthogonalised to Word Rate, sampled at 0.5 Hz, first
  10 volumes left out: criterion of fig4-cfg-surprisal-all-rois (paper 2.4.1, 2.4.2, Figure 2).
- word frequency and prosodic breaks: point (4) of the same criterion leaves open whether they were made
  orthogonal to Word Rate too. Both readings are run through the localizer, the region models and the
  whole brain model: (a) "asis", not orthogonal, and (b) "orth", orthogonal. Reading (b) is adopted, an
  assumption: of the two it alone gives the paper's correlation of -0.54 between cfg.surp and word frequency
  (2.5), and only with the clitics that have no time left out.
- sampling at the start of each volume: an assumption, as Figure 2 says only "sampled at 0.5 Hz". It is
  the default of SPM8, the paper's software (fmri_t0 = 1 in spm_defaults.m, github.com/spm/spm8 at commit
  29d67c0; SPM12 changed it to the middle of the volume).
- areas of the whole brain claims: each voxel has the most probable cortical label of the Harvard-Oxford
  atlas, an assumption, as the criteria name the labels and no probability. label_reach() shows others.
- HRF: the SPM8 canonical HRF (two gamma functions, peak 6 s, undershoot 16 s, ratio 6, length
  32 s), the standard choice named in the criterion.
- high-pass at 1/128 Hz: paper 2.4.1. SPM's discrete cosine filter, as SPM8 is the paper's software.
- regions, spheres of 10 mm, t of at least 2.0: criterion of table1-roi-timecourse-counts (2.4.3).
- mixed-effects models and likelihood ratio tests: criteria of fig4-cfg-surprisal-all-rois and
  table1-latl-markov (paper 2.5).
- whole brain model and cluster inference: criterion of fig5-word-rate-localizer (paper 2.6).
- movement parameters: re-estimated here from the raw images, with the settings of the deposited SPM
  batch files (reference first volume, 5 mm smoothing, 4 mm sampling), as they are not deposited.
- sub-38 has no preprocessed image. own_series() makes one from the raw image for a variant, after the
  steps of the deposited batch files, with SPM8's T1 template and an affine fit by ANTs.
"""
import gzip
import io
import json
import os
import time
import urllib.request
import zlib

import nibabel as nib
import numpy as np
import pandas as pd
import soundfile as sf
from scipy import ndimage, optimize, signal, special, stats

# ANTs samples its fits with a random jitter and takes its seed from the environment (with one thread, a fit is
# then repeatable). Used only for flip_fit() and own_series(); the seed is that of the claim on the regions.
os.environ["ANTS_RANDOM_SEED"] = str(zlib.crc32(b"brennan-2016/table1-roi-timecourse-counts") % 2 ** 31)

DATASET, TAG = "ds002322", "1.0.4"
TR, NVOL, NDROP = 2.0, 372, 10
SHAPE = (79, 95, 68)                      # grid of the deposited preprocessed images (2 mm)
AFFINE = np.array([[-2., 0, 0, 78], [0, 2, 0, -112], [0, 0, 2, -50], [0, 0, 0, 1]])
DT = 0.01                                 # s, grid on which events are convolved (standard choice)
SYN = ["2gram.l", "3gram.l", "2gram.p", "3gram.p", "cfg.surp", "cfg.bu", "cfg.td", "mg.bu", "mg.td"]
CTRL = ["sound", "rate", "freq", "breaks"]
MOVE = [f"move{i}" for i in range(6)]
ROIS = ["LATL", "RATL", "LIFG", "LPTL", "LIPL", "LPreM"]
ATLAS = ("https://raw.githubusercontent.com/miykael/atlasreader/"
         "093fe0f360941a89bcc3e019ffbe54c57fc083e5/atlasreader/data/atlases/")
SPM_T1 = "https://raw.githubusercontent.com/spm/spm8/29d67c03ecd49bac7daca905c734aacc15dadc78/templates/T1.nii"


# ---------------------------------------------------------------- reading

def fetch(url, data=None, headers=None, tries=5):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, data, headers or {})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def files():
    """The snapshot's files, name -> {size, id, url}; the url is pinned to the snapshot."""
    q = ('query { snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (DATASET, TAG))
    r = json.loads(fetch("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                         {"content-type": "application/json"}))
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
            for f in r["data"]["snapshot"]["files"]}


def table(F, name):
    return pd.read_csv(io.BytesIO(fetch(F[name]["url"])), sep="\t")


def image(F, name):
    """Header and int16 array (x, y, z, t) of a gzipped NIfTI file, held in memory."""
    raw = gzip.decompress(fetch(F[name]["url"]))
    h = nib.Nifti1Header(raw[:348], check=False)
    a = np.frombuffer(raw, dtype=h.get_data_dtype(), offset=int(h["vox_offset"]),
                      count=int(np.prod(h.get_data_shape())))
    return h, a.reshape(h.get_data_shape(), order="F")


def raw_name(F, sub):
    return next(n for n in F if n.startswith(f"sub-{sub}/func/") and n.endswith("bold.nii.gz"))


def pre_name(sub):
    return f"derivatives/sub-{sub}/sub-{sub}_task-alice_bold_preprocessed.nii.gz"


COLS = {"Words": "word", "Word Onset": "on", "Word Offset": "off", "LogFreq": "freq",
        "ProsBreak": "breaks", "2-gram lexSurprisal": "2gram.l", "3-gram lexSurprisal": "3gram.l",
        "2-gram posSurprisal": "2gram.p", "3-gram posSurprisal": "3gram.p",
        "CFG Surprisal": "cfg.surp", "CFG BU nodeCount": "cfg.bu", "CFG TD nodeCount": "cfg.td",
        "MG BU nodeCount": "mg.bu", "MG TD nodeCount": "mg.td"}


def words(raw):
    """The authors' word annotations as numbers.

    Choices for the file's irregular rows, none of which the paper describes (standard choices, whose
    effect the notebook shows): a cell with two values ("onto", "Alice's", "me") is the sum
    of the two, as the surprisal of two tokens adds; "suddenly" has its onset and offset swapped with
    the word before, and both take the later time.
    """
    a = raw.rename(columns=COLS)[list(COLS.values())].copy()
    num = lambda s: sum(float(x) for x in str(s).split(","))
    for c in SYN[:4]:
        a[c] = a[c].map(num)
    bad = a["off"] < a["on"]
    a.loc[bad, "off"] = a.loc[bad, "on"]
    return a


def sound(F):
    """Mean squared amplitude (power) and its root in bins of DT, from the stimulus file."""
    name = next(n for n in F if n.startswith("stimuli/"))
    x, fs = sf.read(io.BytesIO(fetch(F[name]["url"])))
    k = int(fs * DT)
    x = x[: len(x) // k * k].reshape(-1, k)
    p = (x ** 2).mean(1)
    return p, np.sqrt(p)


# ---------------------------------------------------------------- predictors

def spm_hrf(dt=DT):
    u = np.arange(0, 32 + dt / 2, dt)
    h = stats.gamma.pdf(u, 6) - stats.gamma.pdf(u, 16) / 6
    return h / h.sum()


def dct_filter(y, n=None, tr=TR, cutoff=128.0):
    """SPM's high-pass filter (spm_filter): removes the cosine drifts slower than the cutoff."""
    n = len(y)
    k = int(np.floor(2 * n * tr / cutoff + 1))
    t = np.arange(n)
    C = np.sqrt(2 / n) * np.cos(np.pi * (2 * t[:, None] + 1) * np.arange(1, k)[None] / (2 * n))
    return y - C @ (C.T @ y)


def predictors(a, power, onset=0.0, convolve_sound=True, clitics="drop", shift=0.0, orth=True):
    """Predictors at the volumes kept (362 x 13 table), before z-scoring.

    onset: start of the audio relative to the first volume (events.tsv).
    clitics: words with no time ("'s", "'ll", 31 rows) are dropped, or "host" adds their values to
    the word before them, the one they are attached to.
    """
    a = a.copy()
    if clitics == "host":
        host = a["off"].ffill()
        a["off"] = host
    timed = a["off"].notna()
    a = a[timed]
    n = int(NVOL * TR / DT)
    h = spm_hrf()
    at = np.round((NDROP + np.arange(NVOL - NDROP)) * TR / DT + shift / DT).astype(int)
    idx = np.round((a["off"].to_numpy() + onset) / DT).astype(int)
    ok = idx < n

    def conv(values):
        s = np.zeros(n)
        np.add.at(s, idx[ok], values[ok])
        return signal.fftconvolve(s, h)[at]

    out = {}
    env = np.zeros(n)
    k0 = int(round(onset / DT))
    m = min(n - k0, len(power))
    env[k0:k0 + m] = power[:m]
    if convolve_sound:
        out["sound"] = signal.fftconvolve(env, h)[at]
    else:                                 # mean over the volume acquired from each sample time
        c = np.r_[0, np.cumsum(env)]
        w = int(TR / DT)
        out["sound"] = (c[np.minimum(at + w, n)] - c[at]) / w
    is_word = np.ones(len(a)) if clitics == "drop" else (a["on"].notna()).to_numpy(float)
    out["rate"] = conv(is_word)
    for c in ["freq", "breaks"] + SYN:
        out[c] = conv(a[c].fillna(0).to_numpy(float))
    D = pd.DataFrame(out)
    if orth:
        R = np.c_[np.ones(len(D)), D["rate"]]
        for c in SYN:
            D[c] = D[c] - R @ np.linalg.lstsq(R, D[c], rcond=None)[0]
    return D


def z(x):
    x = np.asarray(x, float)
    return (x - x.mean(0)) / x.std(0)


# ---------------------------------------------------------------- movement

def _rigid(p):
    x, y, zz, a, b, c = p
    Rx = np.array([[1, 0, 0], [0, np.cos(a), np.sin(a)], [0, -np.sin(a), np.cos(a)]])
    Ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
    Rz = np.array([[np.cos(c), np.sin(c), 0], [-np.sin(c), np.cos(c), 0], [0, 0, 1]])
    M = np.eye(4)
    M[:3, :3] = Rx @ Ry @ Rz
    M[:3, 3] = x, y, zz
    return M


def realign(vols, affine, zooms, fwhm=5.0, sep=4.0, iters=12):
    """Six rigid-body parameters per volume (mm, radians) relative to the first volume.

    Gauss-Newton least squares with a free intensity scale, as SPM8's spm_realign, with linear
    interpolation of the smoothed images. vols: (x, y, z, t).
    """
    sig = fwhm / 2.3548 / np.asarray(zooms[:3])
    smooth = lambda v: ndimage.gaussian_filter(v.astype(np.float32), sig, truncate=3)
    ref = smooth(vols[..., 0])
    step = np.maximum(np.round(sep / np.asarray(zooms[:3])), 1).astype(int)
    grid = np.stack(np.meshgrid(*[np.arange(2, s - 2, st) for s, st in zip(ref.shape, step)],
                                indexing="ij"), -1).reshape(-1, 3).astype(float)
    val = ndimage.map_coordinates(ref, grid.T, order=1)
    grid = grid[val > 0.25 * np.percentile(ref, 98)]
    xyz = np.c_[grid, np.ones(len(grid))] @ affine.T
    inv = np.linalg.inv(affine)
    sample = lambda im, p: ndimage.map_coordinates(
        im, ((_rigid(p) @ xyz.T).T @ inv.T)[:, :3].T, order=1, mode="nearest")
    y = sample(ref, np.zeros(6))
    J = np.empty((len(y), 7))
    for i, d in enumerate([.1, .1, .1, .002, .002, .002]):
        e = np.zeros(6)
        e[i] = d
        J[:, i] = (sample(ref, e) - sample(ref, -e)) / (2 * d)
    J[:, 6] = y
    P = np.linalg.pinv(J)
    out = np.zeros((vols.shape[3], 6))
    p = np.zeros(6)
    for t in range(1, vols.shape[3]):
        im = smooth(vols[..., t])
        for _ in range(iters):
            s = sample(im, p)
            s = s * (y @ s) / (s @ s)
            step_ = P @ (y - s)
            p = p + step_[:6]
            if np.abs(step_[:3]).max() < 2e-3 and np.abs(step_[3:6]).max() < 3e-5:
                break
        out[t] = p
    return out


# ---------------------------------------------------------------- preprocessed images

FIRST = {"53": 15}     # first sound volume where it is not NDROP (see preprocessed)


def preprocessed(F, sub):
    """Deposited preprocessed series as (volumes kept, x, y, z) and the index of the first volume.

    sub-53's file is damaged: it fails its gzip checksum and decompresses to 600 bytes too many, with
    volumes 11 to 14 scrambled. Counted from the end of the file, volumes 15 to 371 are
    intact, and those are used. The other files are read as they are, from volume 10.
    """
    first = FIRST.get(sub, NDROP)
    b = fetch(F[pre_name(sub)]["url"])
    if sub in FIRST:
        start = 10 + (b[10:].index(b"\0") + 1 if b[3] & 8 else 0)
        raw = zlib.decompressobj(-15).decompress(b[start:])
    else:
        raw = gzip.decompress(b)
    n = int(np.prod(SHAPE)) * (NVOL - first)
    a = np.frombuffer(raw, dtype="<i2", offset=len(raw) - 2 * n, count=n)
    return a.reshape((NVOL - first,) + SHAPE[::-1]).transpose(0, 3, 2, 1), first


# sub-38's raw image is stored with its second axis reversed against its header (cell finding-sub38-reversed)
REVERSED = {"38"}


def _ants(a, affine):
    """An array with a RAS affine as an ANTs image (LPS)."""
    import ants
    L = np.diag([-1., -1, 1]) @ affine[:3, :3]
    size = np.linalg.norm(L, axis=0)
    return ants.from_numpy(np.ascontiguousarray(a, np.float32), origin=list(affine[:3, 3] * [-1, -1, 1]),
                           spacing=[float(v) for v in size], direction=L / size)


def t1_image(F, sub):
    im = nib.Nifti1Image.from_bytes(gzip.decompress(fetch(F[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["url"])))
    return np.squeeze(im.get_fdata()).astype(np.float32), im.affine, im.header.get_zooms()[:3]


def flip_fit(args):
    """Mutual information of the raw EPI with the participant's own T1 after a rigid fit, by flip of the EPI.

    flips: names -> axes reversed. The header's affine is kept, so the best flip should be none.
    """
    import ants
    F, sub, flips = args
    t1, a1, _ = t1_image(F, sub)
    h, raw = image(F, raw_name(F, sub))
    v = raw[..., 10:30].mean(-1)
    out = {}
    for name, ax in flips.items():
        w = np.flip(v, ax) if ax else v
        fit = ants.registration(fixed=_ants(w, h.get_best_affine()), moving=_ants(t1, a1),
                                type_of_transform="Rigid")
        o, k = fit["warpedmovout"].numpy(), w > .3 * np.percentile(w, 98)
        out[name] = _mutual(w[k], o[k])
    return sub, out


def _mutual(x, y):
    """Mutual information of two sets of values, from a histogram of 32 by 32 bins."""
    p = np.histogram2d(x, y, bins=32)[0]
    p /= p.sum()
    q = p.sum(1, keepdims=True) @ p.sum(0, keepdims=True)
    return round(float((p[p > 0] * np.log(p[p > 0] / q[p > 0])).sum()), 3)


def template_fit(args):
    """Is a participant's T1 stored the right way round? Its fit to SPM8's T1 template.

    Mutual information over the template's head after an affine fit, as deposited and with front and back
    reversed. flip_fit() compares the EPI and the T1 only with each other; this says which of them is wrong.
    """
    import ants
    F, sub = args
    tpl = nib.Nifti1Image.from_bytes(fetch(SPM_T1))
    ref = tpl.get_fdata().astype(np.float32)
    head = ref > .3 * np.percentile(ref, 98)
    t1, aff, _ = t1_image(F, sub)
    front = int(np.abs(np.linalg.inv(aff)[:3, 1]).argmax())            # the array axis that runs front to back
    out = {}
    for name, w in (("as deposited", t1), ("front-back reversed", np.flip(t1, front))):
        fit = ants.registration(fixed=_ants(ref, tpl.affine), moving=_ants(w, aff), type_of_transform="Affine",
                                aff_random_sampling_rate=1.0)
        out[name] = _mutual(ref[head], fit["warpedmovout"].numpy()[head])
    return sub, out


def own_series(F, sub, raw, h, mov):
    """A preprocessed series made here from the raw one: (volumes kept, x, y, z).

    The steps of the deposited batch files: realign to the first volume, T1 to the mean EPI (rigid, mutual
    information), T1 smoothed by 8 mm to SPM8's T1 template, write at 2 mm, smooth by 3 mm. The last fit is
    affine, by ANTs, where SPM8 adds smooth warps. All transforms are applied in one linear interpolation.
    """
    import ants
    aff = h.get_best_affine()
    inv = np.linalg.inv(aff)
    pull = lambda t, xyz: ndimage.map_coordinates(raw[..., t].astype(np.float32), (inv @ _rigid(mov[t]) @ xyz)[:3], order=1)
    g = np.indices(raw.shape[:3]).reshape(3, -1)
    g = aff @ np.vstack([g, np.ones(g.shape[1])])
    mean = np.mean([pull(t, g) for t in range(NDROP, NVOL, 20)], 0).reshape(raw.shape[:3])
    t1, a1, size = t1_image(F, sub)
    tpl = nib.Nifti1Image.from_bytes(fetch(SPM_T1))
    coreg = ants.registration(fixed=_ants(mean, aff), moving=_ants(t1, a1), type_of_transform="Rigid",
                              aff_random_sampling_rate=1.0)
    norm = ants.registration(fixed=_ants(tpl.get_fdata(), tpl.affine), type_of_transform="Affine", aff_random_sampling_rate=1.0,
                             moving=_ants(ndimage.gaussian_filter(t1, 8 / 2.3548 / np.array(size)), a1))
    lps = np.array([-1, -1, 1])
    xyz = np.indices(SHAPE).reshape(3, -1).T @ AFFINE[:3, :3].T + AFFINE[:3, 3]
    q = pd.DataFrame(xyz * lps, columns=list("xyz")).astype(float)
    q = ants.apply_transforms_to_points(3, q, norm["fwdtransforms"])[list("xyz")]
    q = ants.apply_transforms_to_points(3, q, coreg["fwdtransforms"], whichtoinvert=[True])[list("xyz")]
    q = np.c_[q.to_numpy() * lps, np.ones(len(q))].T
    return np.array([ndimage.gaussian_filter(pull(t, q).reshape(SHAPE), 3 / 2.3548 / 2)
                     for t in range(NDROP, NVOL)], np.float32)


def brain_mask():
    """The MNI 152 average's brain mask (nilearn's copy of the ICBM 152 template) on the image grid."""
    from nilearn import datasets, image as ni
    m = ni.resample_to_img(datasets.load_mni152_brain_mask(resolution=1),
                           nib.Nifti1Image(np.zeros(SHAPE, np.int8), AFFINE), interpolation="nearest",
                           force_resample=True, copy_header=True)
    return np.asarray(m.dataobj) > 0


def atlas():
    """Harvard-Oxford probabilities (percent) sampled at the image voxels, and the label names."""
    im = nib.Nifti1Image.from_bytes(gzip.decompress(fetch(ATLAS + "atlas_harvard_oxford.nii.gz")))
    lab = pd.read_csv(io.BytesIO(fetch(ATLAS + "labels_harvard_oxford.csv"))).name.tolist()
    ijk = np.stack(np.meshgrid(*[np.arange(s) for s in SHAPE], indexing="ij"), -1).reshape(-1, 3)
    xyz = ijk @ AFFINE[:3, :3].T + AFFINE[:3, 3]
    v = np.round((xyz - im.affine[:3, 3]) @ np.linalg.inv(im.affine[:3, :3]).T).astype(int)
    ok = ((v >= 0) & (v < im.shape[:3])).all(1)
    d = np.asarray(im.dataobj)
    out = np.zeros((len(v), len(lab)), np.uint8)
    out[ok] = d[v[ok, 0], v[ok, 1], v[ok, 2]]
    return out.reshape(SHAPE + (-1,)), lab, xyz.reshape(SHAPE + (3,))


def parts(lab, side, *stems):
    return [i for i, n in enumerate(lab) if n.startswith(side) and any(s in n for s in stems)]


def areas(P, lab, XYZ):
    """Anatomical areas of each region under each reading of table1-roi-timecourse-counts.

    Keys: (roi, rule50, pole, heschl, mfg), with None where a detail does not concern the region.
    """
    y = XYZ[..., 1]
    out = {}

    def over(idx, rule):
        q = P[..., idx].astype(int)
        return (q.sum(-1) if rule == "sum" else q.max(-1)) > 50

    for roi, side in (("LATL", "Left"), ("RATL", "Right"), ("LPTL", "Left")):
        hg = P[..., parts(lab, side, "Heschl")[0]].astype(float)
        centre = (hg * y).sum() / hg.sum()
        ext = y[hg > 50]
        for rule in ("sum", "one"):
            for hes in ("centre", "edge"):
                if roi == "LPTL":
                    m = over(parts(lab, side, "Superior_Temporal", "Middle_Temporal"), rule)
                    out[roi, rule, None, hes, None] = m & (y < (centre if hes == "centre" else ext.min()))
                    continue
                for pole in ("pole", "nopole"):
                    idx = parts(lab, side, "Superior_Temporal", "Middle_Temporal", "Inferior_Temporal",
                                *(["Temporal_Pole"] if pole == "pole" else []))
                    out[roi, rule, pole, hes, None] = over(idx, rule) & (
                        y > (centre if hes == "centre" else ext.max()))
    mfg = P[..., parts(lab, "Left", "Middle_Frontal")[0]] > 50
    half = (y[mfg].min() + y[mfg].max()) / 2
    out["LPreM", None, None, None, "half"] = mfg & (y < half)
    out["LPreM", None, None, None, "whole"] = mfg
    for rule in ("sum", "one"):
        out["LIFG", rule, None, None, None] = over(parts(lab, "Left", "Inferior_Frontal"), rule)
        out["LIPL", rule, None, None, None] = over(parts(lab, "Left", "Angular", "Supramarginal"), rule)
    out["auditory"] = P[..., parts(lab, "Left", "Heschl") + parts(lab, "Right", "Heschl")].max(-1) > 25
    return out


def opercularis_centre(P, lab, XYZ):
    w = P[..., parts(lab, "Left", "pars_opercularis")[0]].astype(float)
    return (w[..., None] * XYZ).sum((0, 1, 2)) / w.sum()


# ---------------------------------------------------------------- first-level models

def whiten(x, rho):
    """AR(1) prewhitening along the first axis."""
    x = np.asarray(x)
    out = np.empty(x.shape, dtype=x.dtype)
    out[0] = x[0] * np.sqrt(1 - rho ** 2)
    out[1:] = x[1:] - rho * x[:-1]
    return out


def glm(Y, X):
    """GLM with one AR(1) coefficient pooled over voxels (standing in for SPM8's pooled AR(1)).

    Returns betas (p x V), their standard errors, and the coefficient.
    """
    R = Y - X @ (np.linalg.pinv(X) @ Y)
    rho = float((R[1:] * R[:-1]).sum() / (R ** 2).sum())
    Yw, Xw = whiten(Y, np.float32(rho)), whiten(X, rho)
    B = np.linalg.pinv(Xw) @ Yw
    s2 = ((Yw - Xw @ B) ** 2).sum(0) / (len(Y) - np.linalg.matrix_rank(Xw))
    return B, np.sqrt(np.outer(np.diag(np.linalg.pinv(Xw.T @ Xw)), s2)), rho


def residualise(D, target, against):
    X = np.c_[np.ones(len(D)), D[against].to_numpy()]
    return D[target].to_numpy() - X @ np.linalg.lstsq(X, D[target].to_numpy(), rcond=None)[0]


WHOLE = ["rate", "freq", "2gram.p", "cfg.surp", "mg.td"]     # maps kept from the whole brain model


def orth_controls(D):
    """Word frequency and prosodic breaks made orthogonal to the convolved Word Rate.

    Reading (b) of point (4) in the criterion of fig4-cfg-surprisal-all-rois; reading (a) leaves them.
    """
    D = D.copy()
    for c in ("freq", "breaks"):
        D[c] = residualise(D, c, ["rate"])
    return D


def tables(a, power, onset):
    """Predictor tables for one participant's first-level models (volumes 10 to 371).

    "full": the main reading. "nosconv": sound power not convolved. "orth", "orth_nosconv": the same two
    with frequency and breaks orthogonal to Word Rate, reading (b) of point (4). "mid", "orth_mid":
    sampled at the middle of each volume, a variant. "host", "orth_host": clitics added to the word before
    them, a variant for the localizer and the region models only.
    """
    D, N = predictors(a, power, onset), predictors(a, power, onset, convolve_sound=False)
    M = predictors(a, power, onset, shift=TR / 2)
    H = predictors(a, power, onset, clitics="host")
    return dict(full=D, nosconv=N, orth=orth_controls(D), orth_nosconv=orth_controls(N), mid=M,
                orth_mid=orth_controls(M), host=H, orth_host=orth_controls(H))


def subject(F, sub, P, mask, area, XYZ, centre, own=False):
    """Everything taken from one participant's images. P: tables() for this participant.

    The localizer is fitted with each table, and with Word Rate alone ("alone"); the whole brain
    model with each table but the two with clitics added. own: preprocess here (own_series).
    """
    h, raw = image(F, raw_name(F, sub))
    if sub in REVERSED:
        raw = raw[:, ::-1]
    mov = realign(raw[..., :NVOL], h.get_best_affine(), h.get_zooms())
    nraw, zooms = raw.shape, tuple(float(v) for v in h.get_zooms())
    # Does the preprocessed series start at the first scan? Volume to volume change of a central block in both.
    c = [slice(int(.3 * s), int(.65 * s)) for s in nraw[:3]]
    rg = raw[(*c, slice(None))].astype(np.float32).mean((0, 1, 2))
    img, first = (own_series(F, sub, raw, h, mov), NDROP) if own else preprocessed(F, sub)
    del raw
    pg = img[:, 25:55, 30:65, 20:45].astype(np.float32).mean((1, 2, 3))
    offset = {o: round(float(np.corrcoef(np.diff(rg[first + o:first + o + len(pg)])[:len(pg) - 3],
                                         np.diff(pg)[:len(pg) - 3])[0, 1]), 2) for o in (-2, -1, 0, 1, 2)}
    P = {k: D.iloc[first - NDROP:].reset_index(drop=True) for k, D in P.items()}
    for D in P.values():
        D[MOVE] = mov[first:]
    flat = np.flatnonzero(mask)
    Y = img.reshape(len(img), -1)[:, flat].astype(np.float32)
    zero = (Y == 0).any(0)
    gm = float(Y[:, ~zero].mean())
    Y = dct_filter(Y).astype(np.float32)
    F32 = lambda names, T: np.c_[np.ones(len(T)), dct_filter(z(T[names]))].astype(np.float32)

    # localizer t maps, under the two readings of the covariates
    tmap = {}
    for loc, names, T in [(k, CTRL + MOVE, T) for k, T in P.items()] + [("alone", ["rate"], P["full"])]:
        B, se, rho = glm(Y, F32(names, T))
        k = 1 + names.index("rate")
        t = np.zeros(SHAPE, np.float32)
        t.reshape(-1)[flat] = np.where(zero, 0, B[k] / np.maximum(se[k], 1e-9))
        tmap[loc] = t

    series, peaks = {}, []
    for loc, t in tmap.items():
        top = (t == ndimage.maximum_filter(t, size=3)) & (t >= 2.0)
        for key, m in area.items():
            if key == "auditory":
                continue
            idx = np.argwhere(top & m)
            for pick in (("max", "pref") if key[0] in ("LATL", "RATL", "LIFG") else ("max",)):
                rec = dict(zip(("roi", "rule50", "pole", "heschl", "mfg"), key), loc=loc, pick=pick,
                           sub=sub, n_peaks=len(idx))
                if len(idx):
                    tv, xyz = t[tuple(idx.T)], XYZ[tuple(idx.T)]
                    if pick == "max":
                        j = tv.argmax()
                    elif key[0] == "LIFG":
                        j = np.linalg.norm(xyz - centre, axis=1).argmin()
                    else:
                        j = np.lexsort((-tv, -xyz[:, 1]))[0]
                    c = tuple(int(v) for v in xyz[j])
                    rec.update(x=c[0], y=c[1], z=c[2], t=float(tv[j]))
                    if c not in series:
                        near = np.linalg.norm(XYZ - np.array(c), axis=-1) <= 10
                        series[c] = dct_filter(img[:, near].astype(np.float64).mean(1))
                peaks.append(rec)

    # whole brain model: predictors residualised in the order of Table 1 (paper 2.6)
    betas = {}
    for loc, T in P.items():
        if "host" in loc:
            continue
        W = T[CTRL + MOVE].copy()
        for s in ("2gram.p", "cfg.surp", "mg.td"):
            W[s] = residualise(T, s, CTRL + MOVE + SYN[:SYN.index(s)])
        B, se, rho = glm(Y * (100 / gm), F32(list(W), W))
        b = B[[1 + list(W).index(c) for c in WHOLE]].astype(np.float32)
        b[:, zero] = np.nan
        betas[loc] = b
    aud = area["auditory"].reshape(-1)[flat] & ~zero      # for the clock check only
    sd = Y[:, aud].std(0)
    stl = (Y[:, aud] / sd).mean(1)
    return dict(sub=sub, move=mov, first=first, raw_shape=nraw, zooms=zooms, grand_mean=gm, rho=rho,
                n_zero=int(zero.sum()), peaks=peaks, series=series, betas=betas,
                auditory=stl, offset=offset, mean=img.mean(0)[mask],
                check=dct_filter(img.reshape(len(img), -1)[:, flat[::23]].astype(np.float64)).astype(np.float32))


# ---------------------------------------------------------------- mixed-effects models

class LMM:
    """Linear mixed model by maximum likelihood: random intercept and Word Rate slope by participant.

    Works on the cross-products of each participant's data, since the two random columns are also
    fixed columns. Checked against statsmodels in the notebook.
    """

    def __init__(self, ys, Xs, names):
        self.names = ["const"] + list(names)
        W = [np.c_[np.ones(len(y)), X, y] for y, X in zip(ys, Xs)]
        self.S = np.array([w.T @ w for w in W])
        self.N, self.G = sum(map(len, ys)), len(ys)

    def fit(self, use, corr=True, start=None):
        ix = [0] + [self.names.index(u) for u in use]
        full = np.array(ix + [len(self.names)])
        r = np.array([0, self.names.index("rate")])
        S = self.S[:, full][:, :, full]
        U = self.S[:, r][:, :, full]
        ZZ = self.S[:, r][:, :, r]
        T0 = S.sum(0)
        sc = 1 / np.sqrt(np.diag(ZZ.mean(0)))

        def parts_(th):
            L = np.array([[th[0], 0], [th[1] if corr else 0, th[-1]]]) * sc[:, None]
            A = np.eye(2) + L.T @ ZZ @ L
            LU = L.T @ U
            return T0 - np.einsum("gai,gaj->ij", LU, np.linalg.solve(A, LU)), np.linalg.slogdet(A)[1].sum()

        def dev(th):
            M, ld = parts_(th)
            c = np.linalg.solve(M[:-1, :-1], M[:-1, -1])
            rss = M[-1, -1] - c @ M[:-1, -1]
            return self.N * np.log(2 * np.pi * rss / self.N) + self.N + ld

        n = 3 if corr else 2
        best = None
        for x0 in ([start] if start is not None else [np.r_[np.full(n - 1, .3), .5], np.full(n, 1.5)]):
            o = optimize.minimize(dev, x0, method="Nelder-Mead",
                                  options=dict(xatol=1e-4, fatol=1e-5, maxiter=2000))
            if best is None or o.fun < best.fun:
                best = o
        M, _ = parts_(best.x)
        XX = M[:-1, :-1]
        b = np.linalg.solve(XX, M[:-1, -1])
        s2 = (M[-1, -1] - b @ M[:-1, -1]) / self.N
        se = np.sqrt(np.diag(np.linalg.inv(XX)) * s2)
        lab = ["const"] + list(use)
        return dict(dev=best.fun, b=dict(zip(lab, b)), se=dict(zip(lab, se)), theta=best.x, s2=s2,
                    ok=best.success)


def roi_tests(ys, Ds, bold="raw", hp=False, corr=True, ar=None):
    """The single-predictor models (Figure 4) and the nested comparisons (Table 1) of one region.

    bold: "raw" as extracted, "z" standardised within participant. hp: predictors high-pass filtered.
    ar: an AR(1) coefficient per participant, for the variant with serial correlation.
    """
    names = CTRL + MOVE + SYN
    Xs = []
    for D in Ds:
        X = D[names].to_numpy(float)
        if hp:
            X = dct_filter(X)
        ismove = np.array([n in MOVE for n in names])
        Xs.append(np.where(ismove, X - X.mean(0), z(X)))
    ys = [z(y) if bold == "z" else y - 0 for y in ys]
    if ar is not None:
        # the intercept is whitened too: handled by removing means first
        ys = [whiten(y - y.mean(), r) for y, r in zip(ys, ar)]
        Xs = [whiten(X, r) for X, r in zip(Xs, ar)]
    M = LMM(ys, Xs, names)
    base = CTRL + MOVE
    null = M.fit(base, corr)
    out = []
    prev = null
    kept, last = [], null
    for i, s in enumerate(SYN):
        one = M.fit(base + [s], corr, null["theta"])
        cum = M.fit(base + SYN[:i + 1], corr, prev["theta"])
        stp = M.fit(base + kept + [s], corr, last["theta"])
        p = lambda a, b: float(stats.chi2.sf(max(a["dev"] - b["dev"], 0), 1))
        rec = dict(syn=s, b1=one["b"][s], lo=one["b"][s] - 1.96 * one["se"][s],
                   hi=one["b"][s] + 1.96 * one["se"][s], p_null=p(null, one),
                   chi2=prev["dev"] - cum["dev"], p=p(prev, cum), b=cum["b"][s],
                   chi2_step=last["dev"] - stp["dev"], p_step=p(last, stp), b_step=stp["b"][s],
                   ok=one["ok"] and cum["ok"] and stp["ok"])
        rec["sig1"] = rec["lo"] > 0 or rec["hi"] < 0
        out.append(rec)
        prev = cum
        if rec["p_step"] < 0.05 / 6:
            kept, last = kept + [s], stp
    return pd.DataFrame(out)


# ---------------------------------------------------------------- group maps

def resels(mask, fwhm):
    """Resel counts of a mask (SPM's spm_resels_vol)."""
    m = mask.astype(bool)
    e = [m[1:] & m[:-1], m[:, 1:] & m[:, :-1], m[:, :, 1:] & m[:, :, :-1]]
    fxy = e[0][:, 1:] & e[0][:, :-1]
    fxz = e[0][:, :, 1:] & e[0][:, :, :-1]
    fyz = e[1][:, :, 1:] & e[1][:, :, :-1]
    c = fxy[:, :, 1:] & fxy[:, :, :-1]
    P, (Ex, Ey, Ez), Fxy, Fxz, Fyz, C = m.sum(), [q.sum() for q in e], fxy.sum(), fxz.sum(), fyz.sum(), c.sum()
    rx, ry, rz = 1 / np.asarray(fwhm)
    return np.array([P - (Ex + Ey + Ez) + (Fyz + Fxz + Fxy) - C,
                     (Ex - Fxy - Fxz + C) * rx + (Ey - Fxy - Fyz + C) * ry + (Ez - Fxz - Fyz + C) * rz,
                     (Fxy - C) * rx * ry + (Fxz - C) * rx * rz + (Fyz - C) * ry * rz,
                     C * rx * ry * rz])


def ec_density(t, v):
    a = 4 * np.log(2)
    b = np.exp(special.gammaln((v + 1) / 2) - special.gammaln(v / 2))
    c = (1 + t ** 2 / v) ** ((1 - v) / 2)
    return np.array([stats.t.sf(t, v), a ** .5 / (2 * np.pi) * c,
                     a / (2 * np.pi) ** 1.5 * c * t / np.sqrt(v / 2) * b,
                     a ** 1.5 / (2 * np.pi) ** 2 * c * ((v - 1) * t ** 2 / v - 1)])


class Group:
    """One-sample t-test over participants with cluster inference by random field theory (as SPM8)."""

    def __init__(self, maps):                # maps: (participants, x, y, z), NaN outside
        self.mask = np.isfinite(maps).all(0)
        self.n, self.v = len(maps), len(maps) - 1
        m = np.where(self.mask, np.nan_to_num(maps), 0)
        mean = m.mean(0)
        res = m - mean
        sd = np.sqrt((res ** 2).sum(0) / self.v)
        sd = np.where(self.mask & (sd > 0), sd, np.inf)
        self.t = mean / sd * np.sqrt(self.n)
        e = res / sd
        ok = self.mask[:-1, :-1, :-1] & self.mask[1:, :-1, :-1] & self.mask[:-1, 1:, :-1] & self.mask[:-1, :-1, 1:]
        g = [(np.diff(e, axis=k + 1)[:, :self.mask.shape[0] - 1, :self.mask.shape[1] - 1,
                                     :self.mask.shape[2] - 1])[:, ok] for k in range(3)]
        lam = np.array([[(a * b).sum(0) / self.v for b in g] for a in g])      # 3 x 3 x voxels
        det = np.linalg.det(np.moveaxis(lam, -1, 0))
        rpv = np.sqrt(np.clip(det, 0, None) / (4 * np.log(2)) ** 3).mean()
        ax = np.sqrt(np.array([lam[k, k] for k in range(3)]) / (4 * np.log(2))).mean(1)
        self.fwhm = 1 / (ax * (rpv / ax.prod()) ** (1 / 3))                   # voxels
        self.R = resels(self.mask, self.fwhm)

    def clusters(self, p, kmin=0, sign=1):
        """Clusters above voxel p, with size and corrected cluster p (spm_P_RF)."""
        u = stats.t.isf(p, self.v)
        lab, n = ndimage.label(sign * self.t > u, ndimage.generate_binary_structure(3, 2))
        if n == 0:
            return [], lab
        ec = ec_density(u, self.v)
        en = ec[0] / ec[3]
        beta = (special.gamma(2.5) / en) ** (2 / 3)
        size = np.bincount(lab.ravel())
        peak = ndimage.maximum(sign * self.t, lab, np.arange(1, n + 1))
        where = ndimage.maximum_position(sign * self.t, lab, np.arange(1, n + 1))
        out = []
        for i in range(n):
            k = size[i + 1]
            if k < max(kmin, 1):
                continue
            pk = np.exp(-beta * (k / self.fwhm.prod()) ** (2 / 3))
            out.append(dict(id=i + 1, k=int(k), p_fwe=float(-np.expm1(-(self.R @ ec) * pk)), t=float(peak[i]),
                            ijk=tuple(int(q) for q in where[i])))
        return sorted(out, key=lambda c: -c["k"]), lab


def to_3mm(vol):
    """A 2 mm map resampled to 3 mm by linear interpolation (betas are linear in the images)."""
    n = [int(np.floor((s - 1) * 2 / 3)) + 1 for s in vol.shape]
    g = np.stack(np.meshgrid(*[np.arange(k) * 1.5 for k in n], indexing="ij"))
    return ndimage.map_coordinates(vol, g, order=1, mode="nearest")      # NaN spreads to neighbours


# ---------------------------------------------------------------- readings of the region analysis

# The main reading: the first the criteria list for every open detail, but for the control predictors (ctrl),
# where the second is adopted.
MAIN = dict(loc="full", pick="max", rule50="sum", pole="pole", heschl="centre", mfg="whole",
            bold="raw", hp=False, sound="conv", corr=True, ctrl="orth")
MODEL = ("bold", "hp", "sound", "corr", "ctrl")
TABLE = {("conv", "asis"): "full", ("raw", "asis"): "nosconv", ("conv", "orth"): "orth",
         ("raw", "orth"): "orth_nosconv"}      # (sound, ctrl) -> table of tables()


def region_keys(roi):
    """Every reading of a region's definition (criterion of table1-roi-timecourse-counts)."""
    from itertools import product
    o = dict(loc=("full", "alone"), pick=("max",), rule50=(None,), pole=(None,), heschl=(None,), mfg=(None,))
    if roi in ("LATL", "RATL"):
        o.update(pick=("max", "pref"), rule50=("sum", "one"), pole=("pole", "nopole"), heschl=("centre", "edge"))
    elif roi == "LPTL":
        o.update(rule50=("sum", "one"), heschl=("centre", "edge"))
    elif roi == "LIFG":
        o.update(pick=("max", "pref"), rule50=("sum", "one"))
    elif roi == "LIPL":
        o.update(rule50=("sum", "one"))
    else:
        o.update(mfg=("whole", "half"))
    return [dict(zip(o, v)) for v in product(*o.values())]


def main_key(roi):
    return next(k for k in region_keys(roi) if all(v is None or v == MAIN[n] for n, v in k.items()))


def select(R, roi, key, sound="conv", ctrl="asis"):
    """Participants with the region under a reading: list of (sub, centre)."""
    loc = TABLE[sound, ctrl] if key["loc"] == "full" else key["loc"]
    out = []
    for r in R:
        for q in r["peaks"]:
            if q["roi"] == roi and q["loc"] == loc and all(q[n] == key[n] for n in key if n != "loc"):
                if q["n_peaks"]:
                    out.append((r["sub"], (q["x"], q["y"], q["z"])))
    return out


def region_job(args):
    """All model readings for one set of timecourses (one process of the grid)."""
    ys, Ds, models = args
    out = []
    for m in models:
        t = roi_tests(ys, Ds, m["bold"], m["hp"], m["corr"])
        out.append(t.assign(**m))
    return pd.concat(out)


ALPHA = 0.05 / 6                           # Bonferroni over six regions (paper 2.5)


def judge(T, col="p", bcol="b"):
    """Outcome of every region claim from one set of six tables (roi -> table by predictor).

    col/bcol: "p"/"b" for reading (a) of the comparison order, "p_step"/"b_step" for (b), and
    "p_null" for (c), which only table1-latl-markov has. Follows the criteria word for word.
    """
    s1 = lambda roi, s: bool(T[roi].sig1[s])
    ad = lambda roi, s: bool(T[roi][col][s] < ALPHA)
    pos = lambda roi, s: bool(T[roi][bcol][s] > 0)
    grade = lambda hits, n: "reproduced" if hits == n else "partially_reproduced" if hits else "not_reproduced"
    four, o = ["LATL", "RATL", "LIFG", "LPTL"], {}
    o["fig4-cfg-surprisal-all-rois"] = grade(sum(s1(r, "cfg.surp") for r in ROIS), 6)
    o["fig4-pos-ngrams-four-rois"] = grade(sum(s1(r, s) for r in four for s in ("2gram.p", "3gram.p")), 8)
    one = [s1(r, "cfg.bu") or s1(r, "cfg.td") for r in ("LATL", "LPTL")]
    other = any(s1(r, s) for r in ("RATL", "LIFG", "LIPL", "LPreM") for s in ("cfg.bu", "cfg.td"))
    o["fig4-cfg-node-counts-latl-lptl"] = ("reproduced" if all(one) and not other else
                                           "partially_reproduced" if any(one) else "not_reproduced")
    o["fig4-mg-node-counts-four-rois"] = grade(sum(s1(r, "mg.bu") or s1(r, "mg.td") for r in four), 4)
    o["table1-latl-markov"] = grade(ad("LATL", "3gram.l") + ad("LATL", "2gram.p"), 2)
    o["table1-latl-cfg"] = grade(ad("LATL", "cfg.surp") + ad("LATL", "cfg.td"), 2)
    o["table1-latl-mg"] = ("not_reproduced" if not ad("LATL", "mg.td") else
                           "reproduced" if pos("LATL", "mg.td") else "partially_reproduced")
    a = ad("RATL", "2gram.p") + ad("RATL", "cfg.surp")
    extra = any(ad("RATL", s) for s in SYN if s not in ("2gram.p", "cfg.surp"))
    o["table1-ratl-pos-bigram-cfg-surprisal"] = ("reproduced" if a == 2 and not extra else
                                                 "partially_reproduced" if a else "not_reproduced")
    o["table1-lifg-markov"] = grade(sum(ad("LIFG", s) for s in SYN[:3]), 3)
    o["table1-lifg-no-hierarchical"] = ("not_reproduced" if any(ad("LIFG", s) for s in SYN[4:])
                                        else "reproduced")
    o["table1-lptl-markov"] = grade(sum(ad("LPTL", s) for s in SYN[:3]), 3)
    o["table1-lptl-cfg"] = grade(ad("LPTL", "cfg.surp") + ad("LPTL", "cfg.td"), 2)
    m = [(ad("LPTL", s), pos("LPTL", s)) for s in ("mg.bu", "mg.td")]
    o["table1-lptl-mg"] = ("reproduced" if all(x and y for x, y in m) else "partially_reproduced"
                           if any(x and y for x, y in m) or all(x for x, _ in m) else "not_reproduced")
    e = [ad(r, "cfg.surp") for r in ("LIPL", "LPreM")]
    clean = [not any(ad(r, s) for s in SYN if s != "cfg.surp") for r in ("LIPL", "LPreM")]
    o["table1-lipl-lprem-cfg-surprisal-only"] = (
        "reproduced" if all(e) and all(clean) else "partially_reproduced"
        if all(e) or any(x and y for x, y in zip(e, clean)) else "not_reproduced")
    o["table1-mg-absent-outside-left-temporal"] = (
        "not_reproduced" if any(ad(r, s) for r in ("RATL", "LIFG", "LIPL", "LPreM")
                                for s in ("mg.bu", "mg.td")) else "reproduced")
    return o


# ---------------------------------------------------------------- drivers (four processes at most)

_G = {}


def _extract(job):
    sub, own = job
    t = time.time()
    on = float(table(_G["F"], f"sub-{sub}/sub-{sub}_task-alice_events.tsv")["onset"][0])
    r = subject(_G["F"], sub, tables(_G["a"], _G["power"], on), _G["mask"], _G["area"], _G["XYZ"], _G["centre"], own)
    return dict(r, onset=on, seconds=time.time() - t)


def extract(subs, workers=3, **shared):
    """subject() for every (participant, own); about 3 GB of memory per process."""
    import multiprocessing as mp
    _G.update(shared)
    with mp.get_context("fork").Pool(workers, maxtasksperchild=1) as pool:
        return pool.map(_extract, subs, chunksize=1)


def prediction_sets(R, a, x, orth=False, **kw):
    """Predictor table with movement for every participant, on the volumes used."""
    out = {}
    for r in R:
        D = predictors(a, x, r["onset"], **kw)
        D = (orth_controls(D) if orth else D).iloc[r["first"] - NDROP:].reset_index(drop=True)
        D[MOVE] = r["move"][r["first"]:]
        out[r["sub"]] = D
    return out


def grid(R, sets, workers=4):
    """roi_tests under every reading of the region and of the model; one row per predictor.

    sets: (sound, ctrl) -> prediction_sets(). The reading of the control predictors (ctrl) applies to the
    localizer and to the models together.
    """
    import multiprocessing as mp
    from itertools import product
    by = {r["sub"]: r for r in R}
    jobs = {}
    for roi in ROIS:
        for k in region_keys(roi):
            for snd, ctrl in sets:
                jobs.setdefault((roi, tuple(select(R, roi, k, snd, ctrl)), snd, ctrl), []).append(k)
    args = [([by[s]["series"][c] for s, c in sel], [sets[snd, ctrl][s] for s, _ in sel],
             [dict(bold=b, hp=h, sound=snd, corr=c, ctrl=ctrl)
              for b, h, c in product(("raw", "z"), (False, True), (True, False))]) for _, sel, snd, ctrl in jobs]
    with mp.get_context("fork").Pool(workers) as pool:
        res = pool.map(region_job, args, chunksize=2)
    rows = []
    for ((roi, sel, *_), keys), t in zip(jobs.items(), res):
        for k in keys:
            rows.append(t.assign(roi=roi, n=len(sel), **{n: v or "-" for n, v in k.items()}))
    return pd.concat(rows, ignore_index=True)


def variant(R, D, loc="full", drop=(), ar1=False):
    """The six regions' tests at the main reading, with other predictors, localizer or participants."""
    by, T = {r["sub"]: r for r in R}, {}
    for roi in ROIS:
        sel = [(s, c) for s, c in select(R, roi, dict(main_key(roi), loc=loc)) if s not in drop]
        ys, Ds = [by[s]["series"][c] for s, c in sel], [D[s] for s, _ in sel]
        ar = None
        if ar1:
            ar = []
            for y, d in zip(ys, Ds):
                X = np.c_[np.ones(len(y)), d[CTRL + MOVE + SYN].to_numpy()]
                e = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
                ar.append((e[1:] * e[:-1]).sum() / (e ** 2).sum())
        T[roi] = roi_tests(ys, Ds, ar=ar).set_index("syn").assign(n=len(sel))
    return T


def _variant(kw):
    return variant(**kw)


def variants(jobs, workers=4):
    """variant() for several sets of arguments at once: name -> its keyword arguments."""
    import multiprocessing as mp
    with mp.get_context("fork").Pool(workers) as pool:
        return dict(zip(jobs, pool.map(_variant, list(jobs.values()), chunksize=1)))


def inflation(D, names=CTRL):
    """Variance inflation factor of each predictor among names."""
    return {c: float(D[c].var() / residualise(D, c, [n for n in names if n != c]).var(ddof=1)) for c in names}


def group_maps(R, mask, loc, name, vox=2, drop=()):
    m = []
    for r in R:
        if r["sub"] not in drop:
            v = np.full(SHAPE, np.nan, np.float32)
            v[mask] = r["betas"][loc][WHOLE.index(name)]
            m.append(to_3mm(v) if vox == 3 else v)
    return Group(np.array(m))


# ---------------------------------------------------------------- judging the whole brain claims

TEMPORAL = ["Temporal_Pole", "Superior_Temporal", "Middle_Temporal", "Inferior_Temporal", "Heschl",
            "Planum_Polare", "Planum_Temporale", "Temporal_Fusiform"]
FRONTAL = ["Frontal_Pole", "Superior_Frontal", "Middle_Frontal", "Inferior_Frontal", "Precentral",
           "Frontal_Orbital", "Frontal_Operculum", "Juxtapositional", "Paracingulate", "Frontal_Medial"]


def label_masks(P, lab, XYZ, vox=2):
    """Areas for the whole brain claims, by the most probable cortical label of each voxel."""
    pr, xyz = P[..., :96], XYZ
    if vox == 3:
        pr = np.stack([to_3mm(pr[..., j].astype(float)) for j in range(96)], -1)
        xyz = np.stack([to_3mm(XYZ[..., k].astype(float)) for k in range(3)], -1)
    best = np.where(pr.max(-1) > 0, pr.argmax(-1), -1)
    y, out = xyz[..., 1], {}
    isin = lambda side, *stems: np.isin(best, parts(lab, side, *stems))
    for side in ("Left", "Right"):
        hg = pr[..., parts(lab, side, "Heschl")[0]].astype(float)
        cy = (hg * y).sum() / hg.sum()
        out[side, "temporal"], out[side, "frontal"] = isin(side, *TEMPORAL), isin(side, *FRONTAL)
        out[side, "post_temporal"] = isin(side, "Superior_Temporal", "Middle_Temporal") & (y < cy)
        out[side, "ant_temporal"] = isin(side, "Superior_Temporal", "Middle_Temporal", "Inferior_Temporal",
                                         "Temporal_Pole") & (y > cy)
        out[side, "fusiform"] = isin(side, "Fusiform")
        out[side, "ifg"] = isin(side, "Inferior_Frontal")
        out[side, "precentral"], out[side, "postcentral"] = isin(side, "Precentral"), isin(side, "Postcentral")
        out[side, "half"] = xyz[..., 0] < 0 if side == "Left" else xyz[..., 0] > 0
    return out, best, xyz


def label_reach(g, P, lab, p, kmin, names, sign=1):
    """For each cluster, its voxels in each named area under other labelling rules than the most probable label.

    names: name -> list of label numbers. Rules: probability of any of them above 0, 25 or 50 percent.
    """
    out = []
    cl, num = g.clusters(p, kmin, sign)
    for c in cl:
        m = num == c["id"]
        q = {n: P[..., i].max(-1)[m] for n, i in names.items()}
        x = np.argwhere(m) @ AFFINE[:3, :3].T + AFFINE[:3, 3]
        out.append(dict(k=c["k"], p_fwe=round(c["p_fwe"], 3), extent=[(int(a), int(b)) for a, b in zip(x.min(0), x.max(0))],
                        **{f"{n} >{u}%": int((v > u).sum()) for n, v in q.items() for u in (0, 25, 50)}))
    return out


def cluster_table(g, L, p, kmin, sign, names=()):
    """Clusters with, for each named area, the number of the cluster's voxels in it."""
    masks, best, xyz = L
    cl, lab = g.clusters(p, kmin, sign)
    for c in cl:
        m = lab == c["id"]
        c.update(sign="+" if sign > 0 else "-", peak=tuple(int(round(v)) for v in xyz[c.pop("ijk")]))
        for n in names:
            c[n[0][0] + "_" + n[1]] = int((m & masks[n]).sum())
        c["_mask"] = m
        u, k = np.unique(best[m & (best >= 0)], return_counts=True)
        c["_main"] = int(u[k.argmax()]) if len(u) else -1
    return cl


def judge_maps(G, L):
    """Outcome of each whole brain claim for one reading. G: name -> Group; L: label_masks()."""
    both = lambda n: [("Left", n), ("Right", n)]
    sig = lambda name, sign, names=(): [c for c in cluster_table(G[name], L, .001, 50, sign, names)
                                        if c["p_fwe"] < .05]
    masks, o, d = L[0], {}, {}
    c = sig("rate", 1, both("temporal") + both("frontal") + both("half"))
    T, Fr = any(q["L_temporal"] + q["R_temporal"] for q in c), any(q["L_frontal"] + q["R_frontal"] for q in c)
    nl, nr = sum(q["L_half"] for q in c), sum(q["R_half"] for q in c)
    pl, pr = (float(G["rate"].t[masks[s, "half"]].max()) for s in ("Left", "Right"))
    o["fig5-word-rate-localizer"] = ("reproduced" if T and Fr and (nl > nr or pl > pr) else
                                     "partially_reproduced" if T or Fr else "not_reproduced")
    d["fig5-word-rate-localizer"] = dict(n=len(c), temporal=T, frontal=Fr, left=nl, right=nr,
                                         t_left=round(pl, 2), t_right=round(pr, 2))
    two = lambda n, cs: sum(any(q[s + n] for q in cs) for s in ("L_", "R_"))
    grade = {2: "reproduced", 1: "partially_reproduced", 0: "not_reproduced"}
    cp, cn = (sig("2gram.p", s, both("post_temporal") + both("fusiform")) for s in (1, -1))
    o["fig5-pos-bigram-posterior-temporal"] = grade[max(two("post_temporal", cp), two("post_temporal", cn))]
    o["fig5-pos-bigram-fusiform"] = grade[two("fusiform", cp)]
    n = {(s, k): len(sig(s, k)) for s in ("cfg.surp", "mg.td") for k in (1, -1)}
    o["whole-brain-no-cfg-mg-effects"] = "not_reproduced" if any(n.values()) else "reproduced"
    d["whole-brain-no-cfg-mg-effects"] = {f"{s}{'+' if k > 0 else '-'}": v for (s, k), v in n.items()}
    for tag, kmin in (("", 50), (" (any size)", 1)):
        c = cluster_table(G["cfg.surp"], L, .01, kmin, 1, [("Left", "ant_temporal"), ("Right", "precentral"),
                                                          ("Right", "postcentral")])
        a = [q for q in c if q["L_ant_temporal"]]
        b = [q for q in c if q["R_precentral"] and q["R_postcentral"]]
        ns = all(q["p_fwe"] > .05 for q in a[:1] + b[:1])
        o["fig5-cfg-surprisal-uncorrected-trends" + tag] = (
            "reproduced" if a and b and ns else "partially_reproduced" if a or b else "not_reproduced")
        d["fig5-cfg-surprisal-uncorrected-trends" + tag] = {
            k: (v[0]["k"], round(v[0]["p_fwe"], 3), v[0]["peak"]) if v else None for k, v in
            (("left anterior temporal", a), ("right central", b))}
    c = cluster_table(G["mg.td"], L, .01, 50, 1)
    o["whole-brain-mg-no-clusters-liberal"] = "not_reproduced" if c else "reproduced"
    d["whole-brain-mg-no-clusters-liberal"] = [q["k"] for q in c]
    c = [dict(sign=q["sign"], k=q["k"], p=round(q["p_fwe"], 4), peak=q["peak"], in_ifg=q["L_ifg"])
         for s in (1, -1) for q in sig("freq", s, [("Left", "ifg")]) if q["L_ifg"]]
    o["whole-brain-frequency-lifg"] = "reproduced" if c else "not_reproduced"
    d["whole-brain-frequency-lifg"] = c
    return o, d


def grid_outcomes(G):
    """Outcome of every region claim under every joint reading: one row per reading and order.

    A setting (for example the 50% rule) is applied to all six regions at once.
    """
    from itertools import product
    from types import SimpleNamespace
    dims = ["loc", "pick", "rule50", "pole", "heschl", "mfg"]
    cols = ["sig1", "p", "b", "p_step", "b_step"]
    look = {}
    for key, g in G.groupby(["roi"] + dims + list(MODEL), sort=False):
        g = g.set_index("syn")
        t = {c: g[c].to_dict() for c in cols}
        look[key] = type("T", (dict,), {"sig1": t["sig1"]})(t)
    has = {r: {d: main_key(r)[d] is not None for d in dims} for r in ROIS}
    for r in ROIS:
        has[r]["pick"] = r in ("LATL", "RATL", "LIFG")
    rows = []
    opts = dict(loc=("full", "alone"), pick=("max", "pref"), rule50=("sum", "one"), pole=("pole", "nopole"),
                heschl=("centre", "edge"), mfg=("whole", "half"), bold=("raw", "z"), hp=(False, True),
                sound=("conv", "raw"), corr=(True, False), ctrl=("asis", "orth"))
    for v in product(*opts.values()):
        s = dict(zip(opts, v))
        T = {r: look[(r,) + tuple((s[d] if has[r][d] else ("max" if d == "pick" else "-")) for d in dims)
                  + tuple(s[m] for m in MODEL)] for r in ROIS}
        for order, c in (("a", ("p", "b")), ("b", ("p_step", "b_step"))):
            rows.append(dict(s, order=order, **judge(T, *c)))
    return pd.DataFrame(rows)
