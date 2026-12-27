"""Zenodo record 4575702 (version 4575702): three SPM12 group analyses of Maffei et al. (2020).

Loading, SPM's random field inference for an F-map, clusters, regions of interest, and t-contrasts per
time bin. Where each setting comes from:

- design, F-contrast, non-sphericity, smoothness, search volume: the deposited SPM.mat, as the claims
  file asks ("those of the deposited SPM analysis are used if it holds them").
- cluster-forming p < 0.001 and cluster-level FWE p < 0.05: criteria (Methods, fMRI analysis).
- region centres, 8 mm radius, p-FWE < 0.05/12: criteria (Methods, Regions of interest).
- 8 mm search around a coordinate of Table 1: criteria.
- 18-neighbour clusters and maxima, the three highest maxima per cluster more than 8 mm apart, the
  formulas of `ec_density`, `p_rf` and `p_peak`: SPM12's own (spm_clusters, spm_max, spm_list,
  spm_ECdensity, spm_P_RF, spm_P), written again here. SPM12 is the paper's software (Methods, fMRI
  data preprocessing).
- FDR: Benjamini-Hochberg over 12 bins (criteria).
"""

import functools
import hashlib
import io
import json
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor

import fsspec
import nibabel as nib
import numpy as np
import scipy.io as sio
from scipy import ndimage, stats
from scipy.special import gammaln

RECORD = "4575702"
URL = "https://zenodo.org/api/records/" + RECORD + "/files/{}.zip/content"
MD5 = {"Lang": "63b7b2a9f43078d33901e41d633b60cc", "TimeRev": "cfabda6a112ac567ae6e3dfcac50456d",
       "LangxTimeRev": "80a3bfdce7fd41238a173adfb272e631"}
NAMES = {"Lang": "language", "TimeRev": "rendering mode", "LangxTimeRev": "interaction"}
N_BINS, N_SUBJECTS = 12, 20
ALPHA_ROI = 0.05 / 12
NEIGHBOURS = ndimage.generate_binary_structure(3, 2)   # 18 neighbours, as spm_clusters and spm_max

ROIS = {"PMvi 1": (-48, 12, 9), "PMvi 2": (-51, 9, 9), "PMvs/PMd 1": (-39, 3, 54), "PMvs/PMd 2": (-48, 3, 42),
        "right BA6/BA44": (48, 18, 18), "MT+/V5 left": (-42, -66, 2), "MT+/V5 right": (42, -62, 6),
        "pITS left": (-50, -82, 0), "pITS right": (48, -78, -4), "FFA left": (-34, -62, -15),
        "FFA right": (34, -62, -15), "TVSA": (-57, -34, 14)}


# ---------------------------------------------------------------- loading

def read_zip(name, tries=8):
    """The bytes of one zip, read into memory and checked against the record's MD5."""
    for attempt in range(tries):
        try:
            with fsspec.open(URL.format(name), block_size=2**20) as f:
                data = f.read()
            if hashlib.md5(data).hexdigest() == MD5[name]:
                return data
            problem = ValueError(f"{name}.zip: MD5 differs from the record")
        except Exception as e:   # Zenodo returns 504 now and then
            problem = e
        time.sleep(5 * (attempt + 1))
    raise problem


def open_zip(name, tries=8):
    """A zip opened in place: only the parts that are read are fetched."""
    for attempt in range(tries):
        try:
            return zipfile.ZipFile(fsspec.open(URL.format(name), block_size=2**20).open())
        except Exception as e:
            problem = e
            time.sleep(5 * (attempt + 1))
    raise problem


@functools.lru_cache
def record(number, tries=8):
    """A record's metadata from Zenodo's API."""
    for attempt in range(tries):
        try:
            with fsspec.open(f"https://zenodo.org/api/records/{number}") as f:
                return json.loads(f.read())
        except Exception as e:
            problem = e
            time.sleep(5 * (attempt + 1))
    raise problem


def _nifti(z, path):
    img = nib.Nifti1Image.from_bytes(z.read(path))
    return np.asarray(img.dataobj, dtype=float), img.affine


def load_one(name):
    """One analysis: the maps, and what SPM.mat says of the design and the smoothness."""
    z = zipfile.ZipFile(io.BytesIO(read_zip(name)))
    spm = sio.loadmat(io.BytesIO(z.read(f"{name}/SPM.mat")), struct_as_record=False, squeeze_me=True)["SPM"]
    out = {"name": name, "files": [i.filename.split("/")[-1] for i in z.infolist() if not i.is_dir()]}
    out["mask"], out["affine"] = _nifti(z, f"{name}/mask.nii")
    out["mask"] = out["mask"] > 0
    out["beta"] = np.stack([_nifti(z, f"{name}/beta_{i:04d}.nii")[0] for i in range(1, 33)]).astype("f4")
    out["resms"] = _nifti(z, f"{name}/ResMS.nii")[0]
    out["F"] = {i: _nifti(z, f"{name}/spmF_{i:04d}.nii")[0] for i in (1, 2, 3)}
    out["contrasts"] = {i + 1: {"name": str(c.name), "c": np.asarray(c.c, float), "label": str(c.Vspm.descrip)}
                        for i, c in enumerate(np.atleast_1d(spm.xCon))}
    out["X"] = np.asarray(spm.xX.X, float)
    out["Bcov"] = np.asarray(spm.xX.Bcov, float)
    out["erdf"] = float(spm.xX.erdf)
    out["factors"] = np.asarray(spm.xX.I)
    out["column_names"] = [str(n) for n in spm.xX.name]
    out["inputs"] = [str(v.descrip) for v in spm.xY.VY]
    out["input_files"] = [str(v.fname) if np.size(v.fname) else "" for v in spm.xY.VY]
    paths = [str(v.private.dat.fname).split("\\") for v in spm.xY.VY]    # where the images were on the authors' disk
    out["input_images"] = [p[-1] for p in paths]
    out["input_folders"] = ["/".join(p[:-1]) for p in paths]
    out["mat_bytes"] = (z.getinfo(f"{name}/SPM.mat").file_size, z.getinfo(f"{name}/SPM.mat").compress_size)
    out["text"] = {"design": [str(t) for t in np.atleast_1d(spm.xsDes.Parameters)],
                   "masking": str(spm.xM.xs.Implicit_masking), "folder": str(spm.swd).split("\\")[-3:],
                   "contrasts": [f"{c.name} | {c.Vspm.descrip}" for c in np.atleast_1d(spm.xCon)],
                   "inputs": list(dict.fromkeys(out["inputs"]))}
    out["h"] = np.asarray(spm.xVi.h, float)
    out["n_vi"] = len(np.atleast_1d(spm.xVi.Vi))
    V = spm.xVi.V
    out["V"] = np.asarray(V.toarray() if hasattr(V, "toarray") else V, float)
    Cy = np.asarray(spm.xVi.Cy, float)
    R = np.eye(len(Cy)) - out["X"] @ np.linalg.pinv(out["X"])
    blocks = (R @ Cy @ R).reshape(N_SUBJECTS, N_BINS, N_SUBJECTS, N_BINS)
    within = np.mean([blocks[i, :, i, :] for i in range(N_SUBJECTS)], axis=0)
    out["residual_correlation"] = within / np.sqrt(np.outer(np.diag(within), np.diag(within)))
    K = np.diag(np.diag(out["V"]) ** -0.5)                # the model's own whitening: unequal variances per bin
    KX = K @ out["X"]
    R = (np.eye(len(Cy)) - KX @ np.linalg.pinv(KX)) @ K
    blocks = (R @ Cy @ R.T).reshape(N_SUBJECTS, N_BINS, N_SUBJECTS, N_BINS)
    out["whitened_covariance"] = np.mean([blocks[i, :, i, :] for i in range(N_SUBJECTS)], axis=0)
    out["fwhm"] = np.asarray(spm.xVol.FWHM, float)       # voxels
    out["resels"] = np.asarray(spm.xVol.R, float)
    out["n_voxels"] = int(spm.xVol.S)
    out["spm"] = str(spm.SPMid)
    out["design"] = str(spm.xsDes.Design)
    return out


def load_all():
    with ThreadPoolExecutor(3) as pool:
        return dict(zip(MD5, pool.map(load_one, MD5)))


# ---------------------------------------------------------------- coordinates

def voxel(m, xyz):
    return tuple(np.rint(np.linalg.solve(m["affine"], [*xyz, 1])[:3]).astype(int))


def mni(m, ijk):
    return tuple(int(v) for v in (m["affine"] @ [*ijk, 1])[:3])


def coordinates(m):
    grid = np.indices(m["mask"].shape).reshape(3, -1)
    return (m["affine"][:3, :3] @ grid + m["affine"][:3, 3:]).T.reshape(*m["mask"].shape, 3)


def sphere(m, xyz, radius=8.0):
    return (np.linalg.norm(coordinates(m) - np.array(xyz), axis=-1) <= radius) & m["mask"]


# ---------------------------------------------------------------- random field theory (SPM12)

def ec_density(F, df):
    """Euler characteristic densities of an F field for 0 to 3 dimensions (spm_ECdensity)."""
    k, v = df
    x = k * F / v
    a, b = 4 * np.log(2) / (2 * np.pi), gammaln(v / 2) + gammaln(k / 2)
    tail = (1 + x) ** (-(v + k - 2) / 2)
    return np.array([
        stats.f.sf(F, k, v),
        a**0.5 * np.exp(gammaln((v + k - 1) / 2) - b) * 2**0.5 * x ** ((k - 1) / 2) * tail,
        a * np.exp(gammaln((v + k - 2) / 2) - b) * x ** ((k - 2) / 2) * tail * ((v - 1) * x - (k - 1)),
        a**1.5 * np.exp(gammaln((v + k - 3) / 2) - b) * 2**-0.5 * x ** ((k - 3) / 2) * tail
        * ((v - 1) * (v - 2) * x**2 - (2 * v * k - v - k - 1) * x + (k - 1) * (k - 2))])


def p_rf(k_resels, F, df, resels):
    """FWE p of a cluster of at least k_resels above F, or of a peak F when k_resels is 0 (spm_P_RF)."""
    G = np.sqrt(np.pi) / np.exp(gammaln(np.arange(1, 5) / 2))
    ec = np.maximum(ec_density(F, df), np.finfo(float).eps) * G
    maxima = resels / G * ec
    p = 1.0
    if k_resels > 0:
        size = ec[0] * resels[3] / maxima[3]              # expected resels per cluster
        p = np.exp(-(np.exp(gammaln(2.5)) / size) ** (2 / 3) * k_resels ** (2 / 3))
    return float(-np.expm1(-(maxima.sum() + np.finfo(float).eps) * p))


def p_peak(F, df, resels, n_voxels):
    """Peak-level FWE p: the smaller of the random field and Bonferroni values (spm_P)."""
    return float(min(p_rf(0, F, df, resels), n_voxels * stats.f.sf(F, *df), 1))


def sphere_resels(m, radius=8.0):
    """Resels of a sphere (spm_resels, 'S'), with the analysis's FWHM."""
    r = radius / (np.prod(m["fwhm"]) ** (1 / 3) * 2.0)
    return np.array([1, 4 * r, 2 * np.pi * r**2, 4 / 3 * np.pi * r**3])


# ---------------------------------------------------------------- clusters and regions

def df_of(m):
    return m.get("df", (N_BINS - 1, m["erdf"]))


def with_dependent_bins(m):
    """The analysis with both degrees of freedom multiplied by the Greenhouse-Geisser epsilon, and epsilon.

    A variant, not the paper's: SPM.mat models no covariance between bins, while its residuals have some.
    Epsilon is computed from the covariance of the 12 bins in the residuals left after the model's own correction
    for unequal variances, so it is 1 if that correction were enough.
    """
    S = m["whitened_covariance"]
    epsilon = float(np.trace(S) ** 2 / ((N_BINS - 1) * np.sum(S * S.T)))
    return {**m, "df": (epsilon * (N_BINS - 1), epsilon * m["erdf"])}, epsilon


def threshold(m, p=0.001):
    return stats.f.isf(p, *df_of(m))


def local_maxima(m, F):
    """Voxels not lower than any of their 18 neighbours."""
    filled = np.where(m["mask"], np.nan_to_num(F), -np.inf)
    return m["mask"] & (filled >= ndimage.maximum_filter(filled, footprint=NEIGHBOURS, mode="constant", cval=-np.inf))


def spaced(peaks, distance=8.0, number=3):
    """SPM's standard listing: the highest maxima more than `distance` mm from those already listed."""
    kept = []
    for xyz, f in peaks:
        if len(kept) < number and all(np.linalg.norm(np.subtract(xyz, q)) > distance for q, _ in kept):
            kept.append((xyz, f))
    return kept


def clusters(m, F=None, p_form=0.001):
    """Clusters above the cluster-forming threshold, largest first, each with its FWE p and maxima."""
    F = m["F"][2] if F is None else F
    u = threshold(m, p_form)
    labels, n = ndimage.label(m["mask"] & (np.nan_to_num(F) > u), NEIGHBOURS)
    peaks = local_maxima(m, F)
    out = []
    for i in range(1, n + 1):
        where = labels == i
        k = int(where.sum())
        ijk = np.argwhere(where & peaks)
        maxima = sorted(((mni(m, v), float(F[tuple(v)])) for v in ijk), key=lambda t: -t[1])
        out.append({"k": k, "p": p_rf(k / np.prod(m["fwhm"]), u, df_of(m), m["resels"]),
                    "maxima": maxima, "where": where})
    return sorted(out, key=lambda c: -c["k"])


def near(maxima, xyz, radius=8.0):
    """The maximum nearest to a coordinate of Table 1 and within `radius` mm, or None."""
    found = [(float(np.linalg.norm(np.subtract(q, xyz))), q, f) for q, f in maxima]
    found = [t for t in found if t[0] <= radius]
    return min(found) if found else None


def roi_test(m, xyz, F=None):
    """Small-volume correction in an 8 mm sphere, at the peak and at the cluster level."""
    F = m["F"][2] if F is None else F
    inside = sphere(m, xyz)
    u, resels = threshold(m), sphere_resels(m)
    values = np.where(inside, np.nan_to_num(F), -np.inf)
    top = np.unravel_index(values.argmax(), values.shape)
    whole, _ = ndimage.label(m["mask"] & (np.nan_to_num(F) > u), NEIGHBOURS)
    parts, n = ndimage.label(inside & (np.nan_to_num(F) > u), NEIGHBOURS)
    k_in = max([int((parts == i).sum()) for i in range(1, n + 1)], default=0)
    k_whole = int((whole == whole[top]).sum()) if whole[top] else 0
    return {"voxels": int(inside.sum()), "F": float(F[top]), "peak": mni(m, top),
            "p_uncorrected": float(stats.f.sf(F[top], *df_of(m))),
            "p_peak": p_peak(float(F[top]), df_of(m), resels, int(inside.sum())),
            "k_inside": k_in, "k_whole": k_whole,
            "p_cluster": p_rf(k_in / np.prod(m["fwhm"]), u, df_of(m), resels) if k_in else 1.0}


# ---------------------------------------------------------------- time bins

def bin_contrasts():
    """One row per bin: the group mean of the contrast in that bin (bin effect plus mean subject effect)."""
    return np.hstack([np.eye(N_BINS), np.full((N_BINS, N_SUBJECTS), 1 / N_SUBJECTS)])


def bh(p):
    """Benjamini-Hochberg adjusted p-values."""
    p = np.asarray(p, float)
    order = np.argsort(p)
    q = np.minimum.accumulate((p[order] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    out = np.empty_like(q)
    out[order] = np.minimum(q, 1)
    return out


def across_participants(m, xyz):
    """An approximation of a one-sample t(19) per bin, which needs per-participant values not deposited.

    The variance between participants in a bin is taken as the variance of the participant effects (their
    estimation error removed) plus the group model's residual variance in that bin.
    """
    v = voxel(m, xyz)
    V, res = np.diag(m["V"])[:N_BINS], m["resms"][v]
    people = m["beta"][(slice(N_BINS, N_BINS + N_SUBJECTS), *v)].astype(float)
    between = max(0.0, people.var(ddof=1) - res / np.sum(1 / V))
    mean = bins_at(m, xyz)["mean"]
    t = mean / np.sqrt((between + res * V) / N_SUBJECTS)
    p = 2 * stats.t.sf(np.abs(t), N_SUBJECTS - 1)
    return {"mean": mean, "t": t, "p": p, "q": bh(p)}


def pooled_false_positives(m, xyz):
    """Median over bins of the chance that the pooled t has p < 0.05 without an effect, if the approximate
    standard error of `across_participants`, with 19 degrees of freedom, is the right one."""
    ratio = across_participants(m, xyz)["t"] / bins_at(m, xyz)["t"]       # pooled over approximate standard error
    return float(np.median(2 * stats.t.sf(stats.t.isf(0.025, m["erdf"]) * ratio, N_SUBJECTS - 1)))


def participant_correlation(a, b, xyz=None):
    """Correlation over the 20 participants of their effects in two analyses, at a voxel or at every voxel.

    The errors of two contrasts may be correlated, and only this trace of it is in the record.
    """
    pa, pb = (m["beta"][N_BINS:N_BINS + N_SUBJECTS].astype(float) for m in (a, b))
    pa, pb = ((p[(slice(None), *voxel(a, xyz))] if xyz else p[:, a["mask"]]) for p in (pa, pb))
    pa, pb = pa - pa.mean(0), pb - pb.mean(0)
    return (pa * pb).sum(0) / np.sqrt((pa**2).sum(0) * (pb**2).sum(0))


def half_sum(a, b, xyz, r):
    """Mean, t and p per bin of (a + b) / 2, two contrasts at one voxel, if their errors correlate at r."""
    x, y = bins_at(a, xyz), bins_at(b, xyz)
    mean = (x["mean"] + y["mean"]) / 2
    se = np.sqrt(np.maximum(x["se"]**2 + y["se"]**2 + 2 * r * x["se"] * y["se"], 1e-12)) / 2
    p = 2 * stats.t.sf(np.abs(mean / se), a["erdf"])
    return {"mean": mean, "t": mean / se, "p": p, "q": bh(p)}


def simple_effects(maps, xyz):
    """Group means per bin rebuilt from the three contrasts (+1/-1 weights on IF, IB, AF, AB in each).

    The mean of the four conditions is not deposited, so conditions are given relative to it.
    """
    lang, mode, inter = (bins_at(maps[n], xyz)["mean"] for n in MD5)
    return {"IF": (lang + mode + inter) / 4, "IB": (lang - mode - inter) / 4,
            "AF": (-lang + mode - inter) / 4, "AB": (-lang - mode + inter) / 4}


def bins_at(m, xyz):
    """Mean, standard error, t, p and FDR-adjusted p of the contrast in each bin at one voxel."""
    v, C = voxel(m, xyz), bin_contrasts()
    mean = C @ m["beta"][(slice(None), *v)].astype(float)
    se = np.sqrt(m["resms"][v] * np.einsum("ij,jk,ik->i", C, m["Bcov"], C))
    t = mean / se
    p = 2 * stats.t.sf(np.abs(t), m["erdf"])
    return {"mean": mean, "se": se, "t": t, "p": p, "q": bh(p)}
