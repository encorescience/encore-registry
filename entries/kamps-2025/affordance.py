"""Loading, preprocessing, GLM, regions and pattern distances for OpenNeuro ds005783 (Kamps et al. 2025).

Where each choice comes from is given next to it, as one of:
  [claims X]   the claims file's shared method, letter X, or open detail OX
  [paper: ..]  a passage of the paper (section) that the claims file does not spell out
  [dataset ..] a file of the dataset
  [assumption] a choice the paper leaves open, or a substitute for software that cannot run here
  [standard]   a detail that cannot change a result in a meaningful way
Nothing is written to disk: every file is read into memory from its versioned address.
"""
import os

for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_k, "1")

import gzip
import hashlib
import io
import itertools
import json
import re
import time
import urllib.request
import zipfile
import zlib

import nibabel as nib
import numpy as np
import pandas as pd
from scipy import linalg, ndimage, stats

DATASET, TAG = "ds005783", "1.0.1"
# Paper participants are 1002 to 1017 [claims, DATA THE PAPER USED]; 1009 is not in the dataset, 1001 is extra.
PAPER_SUBJECTS = ["1002", "1003", "1004", "1005", "1006", "1007", "1008", "1010", "1011", "1012", "1013", "1014",
                  "1015", "1016", "1017"]
TR = 2.0
SEED = zlib.crc32(b"kamps-2025/preprocessing") % 2**31         # ANTs' random sampling of voxels, all claims
SEEDS = tuple(SEED + 1000 * k for k in range(5))                 # the attempt's seed first, then four more
HEMIS = ("L", "R")
SCENE = ("OPA", "PPA", "MPA")
REGIONS = ("OPA", "PPA", "MPA", "EVC")

# --- inputs from outside the dataset, pinned by version or commit and by sha256 ---
_TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
_AR = "https://raw.githubusercontent.com/maartenmennes/ICA-AROMA/302f30db73759725002f1dcc07e8e0194de6c561/"
INPUTS = {
    "template": (_TF + "T1w.nii.gz", "2a814da50173599a857d96246dc057d548072bd6dffa499f75724dbad20792b1"),
    "template_mask": (_TF + "desc-brain_mask.nii.gz", "e4e2b284170271afdafe26ac0997b2af5a0f5ddac35e28a7e796b52e8bc5adb1"),
    "wang": ("https://raw.githubusercontent.com/fieldtrip/fieldtrip/1dc3bf1d56f7641564e4dc2e9427fd2fd3140c80/"
             "template/atlas/vtpm/vtpm.mat", "d5f025a5f637c19c7da65aa1875a9fbb86d727bda00aa5d65bb9c800fc46ff0c"),
    "julian": ("http://web.mit.edu/bcs/nklab/media/GSS/scene_parcels.zip", "60bdf31e1ca3a4c451cfc8a9402ffd8deda0f4702e7171ed50267bee3134f902"),
    "aroma_csf": (_AR + "mask_csf.nii.gz", "fd11a92641beeee9094eb8c3094c8e133ecc181f4fab4ee4f54fab99ca98bf8c"),
    "aroma_edge": (_AR + "mask_edge.nii.gz", "1a91ca44717c968e98fa8b2208d426e67aa5e558c9cd3bb86371c8bd681f5aed"),
    "aroma_out": (_AR + "mask_out.nii.gz", "3d5d987918e877a9fa515b70d8a0f580ff62947bbaf8f2d6a3fcbeb721f743b0"),
}


def fetch(url, tries=8):
    """The bytes at a URL, with retries."""
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def fetch_input(name):
    url, sha = INPUTS[name]
    b = fetch(url)
    got = hashlib.sha256(b).hexdigest()
    if got != sha:
        raise ValueError(f"{name}: sha256 {got} is not the pinned {sha}")
    return b


def nifti(b):
    return nib.Nifti1Image.from_bytes(gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b)


def list_files():
    """{file name: record} of the pinned snapshot; urls[0] is pinned to it."""
    q = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}' % (DATASET, TAG))
    for k in range(5):
        try:
            r = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                                       {"Content-Type": "application/json"})
            d = json.load(urllib.request.urlopen(r, timeout=120))
            return {f["filename"]: f for f in d["data"]["snapshot"]["files"]}
        except Exception:
            if k == 4:
                raise
            time.sleep(5)


def read_tsv(files, name):
    # Some localizer events files start with a byte order mark, hence utf-8-sig.
    return pd.read_csv(io.StringIO(fetch(files[name]["urls"][0]).decode("utf-8-sig")), sep="\t")


def load_tables(files):
    """All events and scans tables, {name: DataFrame}."""
    from concurrent.futures import ThreadPoolExecutor
    names = [n for n in files if n.endswith(("_events.tsv", "_scans.tsv"))]
    with ThreadPoolExecutor(12) as ex:
        return dict(zip(names, ex.map(lambda n: read_tsv(files, n), names)))


def run_name(sub, task, run, kind="bold.nii.gz"):
    return f"sub-SAXANA{sub}/func/sub-SAXANA{sub}_task-{task}_run-{run:03d}_{kind}"


def usable_runs(tables, sub, task):
    """Runs not marked as excluded in the participant's scans table [dataset scans.tsv, MotionExclusion]."""
    t = tables[f"sub-SAXANA{sub}/sub-SAXANA{sub}_scans.tsv"]
    t = t[t.filename.str.contains(f"task-{task}")]
    bad = t[["MotionExclusion", "RepeatSubjectExclusion", "OtherExclusion"]].astype(str).apply(
        lambda c: c.str.upper() == "TRUE").any(axis=1)
    return sorted(int(re.search(r"run-(\d+)", f)[1]) for f in t.filename[~bad])


# --- geometry: MNI grid, atlases ---
def atlases():
    """The MNI 2 mm grid, the brain mask, the Wang and Julian labels on it, and the AROMA masks."""
    tm = nifti(fetch_input("template_mask"))
    aff, shape = tm.affine, tm.shape
    mask = np.asarray(tm.dataobj) > 0
    ijk = np.indices(shape).reshape(3, -1)
    xyz = (aff[:3, :3] @ ijk + aff[:3, 3:]).T                       # MNI mm of every voxel, C order
    from scipy.io import loadmat
    v = loadmat(io.BytesIO(fetch_input("wang")), squeeze_me=True, struct_as_record=False)["vtpm"]
    inv = np.linalg.inv(v.transform)                                # 1-based voxel indices, FieldTrip's convention
    k = np.rint(xyz @ inv[:3, :3].T + inv[:3, 3]).astype(int) - 1
    ok = np.all((k >= 0) & (k < v.tissue.shape), axis=1)
    lab = np.zeros(len(xyz), int)
    lab[ok] = v.tissue[tuple(k[ok].T)]
    names = [""] + [str(x) for x in v.tissuelabel]
    wang = {}
    for h, side in zip(HEMIS, ("left", "right")):
        for key, areas in (("V1", ("V1v", "V1d")), ("V1-V3", ("V1v", "V1d", "V2v", "V2d", "V3v", "V3d"))):
            wang[key, h] = np.isin(lab, [names.index(f"{side}_{a}") for a in areas])
    julian = {}
    z = zipfile.ZipFile(io.BytesIO(fetch_input("julian")))
    for reg, nm in (("OPA", "TOS"), ("PPA", "PPA"), ("MPA", "RSC")):  # TOS and RSC are the older names
        for h in HEMIS:
            stem = f"scene_parcels/{h.lower()}{nm}"
            hdr = nib.Spm99AnalyzeHeader.from_fileobj(io.BytesIO(z.read(stem + ".hdr")), check=False)
            sh = hdr.get_data_shape()[:3]
            d = np.frombuffer(z.read(stem + ".img"), hdr.get_data_dtype())[:np.prod(sh)].reshape(sh, order="F")
            # The headers store no origin. 79 x 95 x 69 voxels of 2 mm is SPM's standard MNI box, and the "l" files
            # lie at high i, so x runs right to left [assumption, checked by the centroids in the notebook].
            a = np.array([[-2, 0, 0, 78], [0, 2, 0, -112], [0, 0, 2, -50], [0, 0, 0, 1.0]])
            ia = np.linalg.inv(a)
            q = np.rint(xyz @ ia[:3, :3].T + ia[:3, 3]).astype(int)
            ok = np.all((q >= 0) & (q < sh), axis=1)
            m = np.zeros(len(xyz), bool)
            m[ok] = d[tuple(q[ok].T)] > 0
            julian[reg, h] = m
    ar = {k: np.asarray(nifti(fetch_input("aroma_" + k)).dataobj).ravel() > 0 for k in ("csf", "edge", "out")}
    return dict(affine=aff, shape=shape, mask=mask.ravel(), xyz=xyz, wang=wang, julian=julian, aroma=ar)


def search_space(A):
    """Voxels analysed: brain voxels within 16 mm of a scene parcel, or in V1 to V3 [standard: limits computation]."""
    near = np.zeros(A["shape"], bool)
    for m in A["julian"].values():
        near |= ndimage.distance_transform_edt(~m.reshape(A["shape"]), sampling=2) <= 16
    near = near.ravel()
    for m in A["wang"].values():
        near |= m
    return np.flatnonzero(near & A["mask"])


# --- anatomy: stands in for the anatomical workflow of fMRIPrep [assumption] ---
def _to_ants(data, affine):
    import ants
    lps = np.diag([-1.0, -1.0, 1.0])
    sp = np.sqrt((affine[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(data, "float32"), origin=list(lps @ affine[:3, 3]), spacing=[float(s) for s in sp],
                           direction=lps @ affine[:3, :3] / sp)


def _ants_affine(im):
    a = np.eye(4)
    a[:3, :3] = np.asarray(im.direction) * np.asarray(im.spacing)
    a[:3, 3] = im.origin
    return np.diag([-1, -1, 1, 1]) @ a


def load_t1(files, sub):
    """The T1w image at 2 mm, corrected for intensity non-uniformity (N4)."""
    import ants
    im = nifti(fetch(files[f"sub-SAXANA{sub}/anat/sub-SAXANA{sub}_T1w.nii.gz"]["urls"][0]))
    t1 = ants.resample_image(_to_ants(im.dataobj, im.affine), (2, 2, 2), False, 0)
    t1 = ants.n4_bias_field_correction(t1, shrink_factor=4, convergence={"iters": [50, 50, 30], "tol": 1e-6})
    tp, tm = (nifti(fetch_input(k)) for k in ("template", "template_mask"))
    return t1, _to_ants(tp.dataobj, tp.affine), _to_ants(tm.dataobj, tm.affine)


def _register(fixed, moving, kind, seed, **kw):
    """ants.registration with a seed. ANTsPy 0.6.3 does not pass its random_seed argument on; ANTs reads this variable."""
    import ants
    os.environ["ANTS_RANDOM_SEED"] = str(seed)
    return ants.registration(fixed, moving, kind, **kw)


def anatomy(t1, tp, tm):
    """Brain mask (the template's, through a whole-head registration) and 3-class segmentation of a T1w image."""
    import ants
    r = _register(tp, t1, "antsRegistrationSyNQuick[s]", SEED)
    bm = ants.apply_transforms(t1, tm, r["invtransforms"], whichtoinvert=[True, False], interpolator="nearestNeighbor")
    brain = t1 * bm
    # r=0: a constant seed. Without it Atropos starts from a random one, and the CompCor voxels differ between runs.
    seg = ants.atropos(brain, bm, i="kmeans[3]", m="[0.1,1x1x1]", c="[5,0]", r=0)["probabilityimages"]
    return dict(t1=t1, brain=brain, mask=bm, seg=[x.numpy() for x in seg], template=tp * tm)


def normalize(an, seed):
    """Nonlinear registration of the brain to the MNI152NLin6Asym brain (ANTs SyN)."""
    r = _register(an["template"], an["brain"], "antsRegistrationSyNQuick[s]", seed)
    return r["fwdtransforms"], r["warpedmovout"].numpy()


def tissue_voxels(an):
    """CompCor voxels: tissue probability over 0.99, away from grey matter [paper: Functional data preprocessing]."""
    csf, gm, wm = an["seg"]
    gmd = ndimage.binary_dilation(gm > 0.5)
    inner = ndimage.binary_erosion(an["mask"].numpy() > 0, iterations=2)
    t = {"wm": np.argwhere((wm > 0.99) & ~gmd), "csf": np.argwhere((csf > 0.99) & ~gmd & inner)}
    if len(t["csf"]) < 100:                                          # thin ventricles: no margin to grey matter
        t["csf"] = np.argwhere((csf > 0.99) & inner)
    return t


def mni_to_t1(fwd, xyz):
    """T1w mm positions of MNI mm positions. Points map from fixed to moving with the image's forward transforms."""
    import ants
    p = pd.DataFrame(xyz * [-1, -1, 1], columns=list("xyz"))
    return ants.apply_transforms_to_points(3, p, fwd)[list("xyz")].to_numpy() * [-1, -1, 1]


# --- BOLD: realignment and one-step resampling ---
SIGMA_MM = 6.0 / np.sqrt(8 * np.log(2))                             # 6 mm FWHM [claims O3]


class Bold:
    """One BOLD run in memory: int16, volume by volume."""

    def __init__(self, files, name):
        b = zlib.decompressobj(31).decompress(fetch(files[name]["urls"][0]))
        h = nib.Nifti1Header.from_fileobj(io.BytesIO(b[:352]))
        self.affine, self.shape = h.get_best_affine(), h.get_data_shape()
        off, n = int(h["vox_offset"]), int(np.prod(self.shape))
        self.data = np.frombuffer(b, h.get_data_dtype(), count=n, offset=off).reshape(self.shape[::-1])  # t, k, j, i
        self.slope = h.get_slope_inter()
        self.zooms = h.get_zooms()

    def vol(self, t):
        return self.data[t].transpose(2, 1, 0).astype("float32")

    def smooth(self, v):
        return ndimage.gaussian_filter(v, [SIGMA_MM / z for z in self.zooms[:3]], truncate=3)


def _sample(vol, inv_aff, pts):
    return ndimage.map_coordinates(vol, inv_aff[:3, :3] @ pts.T + inv_aff[:3, 3:], order=1, mode="nearest")


class Reference:
    """The participant's reference volume, and least-squares rigid realignment of other volumes to it.

    Stands in for MCFLIRT [assumption]. Every volume of every run is aligned to one volume of the participant's
    first run, on the 6 mm smoothed images, by inverse-compositional Gauss-Newton with a gain and an offset.
    """

    def __init__(self, bold, t):
        raw = bold.vol(t)
        self.affine, s = bold.affine, bold.smooth(raw)
        m = s > 0.3 * np.percentile(s, 98)
        for ax in (2, 0, 1):                                        # the signal falls off in the middle of the brain
            m = np.moveaxis(np.stack([ndimage.binary_fill_holes(x) for x in np.moveaxis(m, ax, 0)]), 0, ax)
        m = ndimage.binary_opening(m, iterations=4)                 # cuts the scalp
        lab, n = ndimage.label(m)
        self.mask = lab == 1 + np.argmax(ndimage.sum(m, lab, range(1, n + 1)))
        g = np.stack(np.gradient(s), -1) @ np.linalg.inv(self.affine[:3, :3])
        sub = np.zeros_like(self.mask)
        sub[::2, ::2, ::2] = True
        ix = np.argwhere(self.mask & sub)
        self.pts = ix @ self.affine[:3, :3].T + self.affine[:3, 3]
        self.centre = self.pts.mean(0)
        g, self.val = g[tuple(ix.T)], s[tuple(ix.T)]
        X = np.c_[np.cross(self.pts - self.centre, g), g, self.val, np.ones(len(ix))]
        self.scale = np.sqrt((X ** 2).sum(0))
        self.pinv = np.linalg.pinv(X / self.scale) / self.scale[:, None]
        self.smoothed = s

    def _mat(self, p):
        from scipy.spatial.transform import Rotation
        T = np.eye(4)
        T[:3, :3] = Rotation.from_rotvec(p[:3]).as_matrix()
        T[:3, 3] = p[3:6] + self.centre - T[:3, :3] @ self.centre
        return T

    def align(self, vol, inv_aff, T, n=8):
        """Rigid map from reference mm to this volume's mm, starting from T."""
        for _ in range(n):
            y = _sample(vol, inv_aff, self.pts @ T[:3, :3].T + T[:3, 3])
            p = self.pinv @ (y * (self.val.mean() / y.mean()) - self.val)
            T = T @ np.linalg.inv(self._mat(p))
            if np.abs(p[:3]).max() < 2e-5 and np.abs(p[3:6]).max() < 1e-3:
                break
        return T

    def params(self, T):
        from scipy.spatial.transform import Rotation
        r = Rotation.from_matrix(T[:3, :3]).as_rotvec()
        return np.r_[r, T[:3, :3] @ self.centre + T[:3, 3] - self.centre]


def coregister(an, ref, mean_vol):
    """Rigid BOLD reference to T1w (mutual information), in place of bbregister [assumption]. Returns a function of the
    seed that gives a map from T1w mm to reference mm, and the BOLD mean resampled to the T1w image."""
    import ants
    b = ants.n4_bias_field_correction(_to_ants(mean_vol, ref.affine), shrink_factor=4,
                                      convergence={"iters": [30, 20], "tol": 1e-6})
    b = b * _to_ants(ref.mask.astype("float32"), ref.affine)

    def fit(seed):
        r = _register(an["brain"], b, "DenseRigid", seed, aff_metric="mattes")

        def f(xyz):
            p = pd.DataFrame(xyz * [-1, -1, 1], columns=list("xyz"))
            return ants.apply_transforms_to_points(3, p, r["fwdtransforms"])[list("xyz")].to_numpy() * [-1, -1, 1]
        return f, r["warpedmovout"].numpy()
    return fit


def dct_basis(T, cutoff):
    k = int(np.floor(2 * T * TR / cutoff))
    t = np.arange(T)
    return np.stack([np.cos(np.pi * (t + 0.5) * j / T) for j in range(k + 1)], 1)


def compcor(Y):
    """Components explaining 50% of the variance after a 128 s DCT high-pass
    [paper: Functional data preprocessing; claims O5]."""
    Y = Y[:, Y.std(0) > 0]
    D = dct_basis(len(Y), 128)
    Y = Y - D @ np.linalg.lstsq(D, Y, rcond=None)[0]
    Y = Y / Y.std(0)
    u, s, _ = np.linalg.svd(Y, full_matrices=False)
    k = int(np.searchsorted(np.cumsum(s ** 2) / (s ** 2).sum(), 0.5)) + 1
    return u[:, :k] * np.sqrt(len(Y))


def art_outliers(Ts, glob):
    """Volumes ART flags: over 0.4 mm of composite displacement from the volume before, or a global signal more than
    3 s.d. from its mean [claims B]. The displacement is the largest over the six face centres of a brain-sized box,
    as in nipype's ArtifactDetect, which fMRI pipelines use for ART [standard]."""
    box = np.array([[70, 0, 0], [-70, 0, 0], [0, 70, 0], [0, -110, 0], [0, 0, 75], [0, 0, -45]], float)
    pos = np.stack([box @ T[:3, :3].T + T[:3, 3] for T in Ts])
    d = np.r_[0, np.sqrt((np.diff(pos, axis=0) ** 2).sum(-1)).max(1)]
    z = (glob - glob.mean()) / glob.std()
    return (d > 0.4) | (np.abs(z) > 3), d


def framewise_displacement(par):
    d = np.abs(np.diff(par, axis=0))
    return np.r_[0, d[:, 3:].sum(1) + 50 * d[:, :3].sum(1)]          # Power et al. (2014) [paper: Functional data ..]


# --- ICA-AROMA [claims O3, reading b] ---
def aroma(X4, masks, par, seed):
    """Motion components of a smoothed run, after Pruim et al. (2015), and the component time courses.

    X4: time x voxels on a 4 mm MNI grid. The features, thresholds and hyperplane are those of ICA_AROMA_functions.py
    at the pinned commit. Three parts stand in for MELODIC [assumption]: the number of components is Minka's estimate
    with the sample size divided by 8 voxels per resolution element, the decomposition is FastICA, and the maps are
    thresholded at |z| > 2.3 in place of the mixture model. The largest correlation with the realignment model is taken
    on the whole series in place of the mean over 1000 random subsets.
    """
    from sklearn.decomposition import FastICA
    from sklearn.decomposition._pca import _assess_dimension
    T = len(X4)
    X = X4 - X4.mean(0)
    X = X / np.maximum(X.std(0), 1e-6)
    lam, U = np.linalg.eigh(X @ X.T / X.shape[1])
    lam, U = np.maximum(lam[::-1], 1e-12), U[:, ::-1]
    lam, U = lam[:T - 1], U[:, :T - 1]
    neff = X.shape[1] // 8
    ll = [_assess_dimension(lam, k, neff) for k in range(1, min(150, T - 2))]
    K = int(np.clip(1 + np.argmax(ll), 10, 100))
    W = (U[:, :K] / np.sqrt(lam[:K])).T @ X                          # K x V, white
    ica = FastICA(n_components=K, whiten=False, random_state=seed, max_iter=200, tol=1e-3)
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        S = ica.fit_transform(W.T)                                   # V x K
    mix = X @ np.linalg.pinv(S.T)
    mix = (mix - mix.mean(0)) / mix.std(0)
    z = np.abs(S / S.std(0))
    z[z < 2.3] = 0
    tot, csf = z.sum(0), z[masks["csf"]].sum(0)
    edge = (z[masks["edge"]].sum(0) + z[masks["out"]].sum(0)) / np.maximum(tot - csf, 1e-9)
    csf = csf / np.maximum(tot, 1e-9)
    d = np.vstack([np.zeros(6), np.diff(par, axis=0)])
    rp = np.c_[par, d]
    z0 = np.zeros((1, 12))
    rp = np.c_[rp, np.vstack([z0, rp[:-1]]), np.vstack([rp[1:], z0])]

    def cc(a, b):
        a, b = (a - a.mean(0)) / a.std(0), (b - b.mean(0)) / np.maximum(b.std(0), 1e-12)
        return np.abs(a.T @ b / T)
    mr = np.maximum(cc(mix, rp).max(1), cc(mix ** 2, rp ** 2).max(1))
    P = np.abs(np.fft.rfft(mix, axis=0))[1:] ** 2
    f = np.fft.rfftfreq(T, TR)[1:]
    ny = f[-1]
    P, f = P[f > 0.01], (f[f > 0.01] - 0.01) / (ny - 0.01)
    hfc = f[np.argmin(np.abs(np.cumsum(P, 0) / P.sum(0) - 0.5), axis=0)]
    bad = (-19.9751070082159 + 9.95127547670627 * mr + 24.8333160239175 * edge > 0) | (csf > 0.10) | (hfc > 0.35)
    return mix, bad


def nonaggressive(Y, mix, bad):
    """Remove the motion components' share, estimated with all components in the model."""
    M = np.c_[mix, np.ones(len(mix))]
    b = np.linalg.pinv(M) @ Y
    return Y - mix[:, bad] @ b[:-1][bad]


# --- design and GLM ---
def hrf(dt):
    """FSL's double-gamma: gamma densities with means 6 and 16 s, s.d. 2.449 and 4 s, ratio 6 [claims B: FSL]."""
    t = np.arange(0, 32, dt)
    g = lambda m, s: stats.gamma.pdf(t, (m / s) ** 2, scale=s ** 2 / m)
    h = g(6, 2.449) - g(16, 4) / 6
    return h / h.sum()


_DT = 0.05


def regressors(onsets, durations, names, T):
    """Boxcars convolved with the HRF, sampled at the volume times (no slice-timing correction: fMRIPrep's text in
    the paper reports none for these runs [paper: Functional data preprocessing])."""
    n = int(T * TR / _DT)
    keys = sorted(set(names), key=str)
    B = np.zeros((n, len(keys)))
    for o, d, k in zip(onsets, durations, names):
        B[int(round(o / _DT)):int(round((o + d) / _DT)), keys.index(k)] = 1
    h = hrf(_DT)
    X = np.stack([np.convolve(B[:, j], h)[:n] for j in range(len(keys))], 1)
    return X[(np.arange(T) * TR / _DT).astype(int)], keys


_HP = {}


def highpass_matrix(T, cutoff=120.0):
    """FSL's high-pass: subtract a Gaussian-weighted straight-line fit, sigma = cutoff / 2 TR volumes [claims O4]."""
    if T not in _HP:
        s = cutoff / (2 * TR)
        t = np.arange(T, dtype=float)
        H = np.empty((T, T))
        for i in range(T):
            w = np.exp(-0.5 * ((t - i) / s) ** 2)
            A = np.c_[np.ones(T), t - i]
            H[i] = np.linalg.solve(A.T @ (A * w[:, None]), (A * w[:, None]).T)[0]
        _HP[T] = np.eye(T) - H
    return _HP[T]


def film(Y, X, bins=100, keep=0):
    """GLM with FILM's prewhitening: residual autocorrelation, Tukey taper of sqrt(T) lags, whitening in the frequency
    domain (Woolrich et al. 2001) [paper: Modeling]. Voxels are put in up to 100 bins by their lag-1 autocorrelation
    and share their bin's mean autocorrelation, as nilearn does for its AR(1) model, in place of FILM's smoothing over
    neighbours [standard]. bins=None gives each voxel its own.
    Returns beta (p x V), the unscaled covariance of the first `keep` columns, sigma^2 and the degrees of freedom."""
    T, V = Y.shape
    Y, X = np.asarray(Y, "float64"), np.asarray(X, "float64")
    p = X.shape[1]
    R = Y - X @ (np.linalg.pinv(X) @ Y)
    M = int(round(np.sqrt(T)))
    nf = 2 * T
    ac = np.stack([(R[:T - k] * R[k:]).sum(0) for k in range(M)])
    ac = ac / np.maximum(ac[0], 1e-12)
    ac *= 0.5 * (1 + np.cos(np.pi * np.arange(M) / M))[:, None]
    del R
    groups = (np.array_split(np.argsort(ac[1], kind="stable"), min(bins, V)) if bins else [np.array([v]) for v in range(V)])
    beta, cov, s2 = np.empty((p, V)), np.empty((V, keep, keep)), np.empty(V)
    dof = T - np.linalg.matrix_rank(X)
    Xf = np.fft.rfft(X, nf, axis=0)
    for g in groups:
        a = ac[:, g].mean(1)
        full = np.zeros(nf)
        full[:M] = a
        full[-(M - 1):] = a[1:][::-1]
        W = (1 / np.sqrt(np.maximum(np.fft.rfft(full).real, 0.01)))[:, None]
        Xw = np.fft.irfft(Xf * W, nf, axis=0)[:T]
        Yw = np.fft.irfft(np.fft.rfft(Y[:, g], nf, axis=0) * W, nf, axis=0)[:T]
        C = np.linalg.pinv(Xw.T @ Xw, hermitian=True, rcond=1e-10)
        b = C @ (Xw.T @ Yw)
        beta[:, g], cov[g], s2[g] = b, C[:keep, :keep], ((Yw - Xw @ b) ** 2).sum(0) / dof
    return beta, cov, s2, dof


def nuisance(run, motion, comps):
    """Nuisance regressors [claims B]: the realignment parameters or framewise displacement [claims O5 a, b], CompCor,
    and one impulse per flagged volume. comps: 'retained', fMRIPrep's set (50% of the variance), which the paper
    describes, or 'five', the first five of white matter and of CSF, a common choice. The paper gives no number, and
    the claims file names only the first; the second was added in this attempt, after its effect had been seen."""
    par = run["par"] - run["par"].mean(0)
    cc, k = run["compcor"], run["n_wm"]
    if comps == "five":
        cc = np.c_[cc[:, :k][:, :5], cc[:, k:][:, :5]]
    N = [par / par.std(0) if motion == "six" else (run["fd"] / run["fd"].std())[:, None], cc]
    if run["spikes"].any():
        N.append(np.eye(len(par))[:, run["spikes"]])
    return np.hstack(N)


def prepare(Xtask, run, motion, comps):
    H = highpass_matrix(len(Xtask))
    return np.c_[H @ np.c_[Xtask, nuisance(run, motion, comps)], np.ones(len(Xtask))], H


LOC_CONDS = ("faces", "objects", "scenes", "scramobj")
LOC_CONTRASTS = {"scenes>objects": np.array([0, -1, 1, 0.0]), "all>fixation": np.array([0.25] * 4)}


def localizer_glm(run, Y, events, motion, comps):
    """Beta and variance of the two localizer contrasts [claims C]. Fixation is the implicit baseline."""
    T = len(Y)
    e = events[events.trial_type != "fixation"]
    e = e[e.onset < T * TR]                                          # run 1 of 1008 stops early
    X, keys = regressors(e.onset, e.duration, list(e.trial_type), T)
    assert tuple(keys) == LOC_CONDS
    D, H = prepare(X, run, motion, comps)
    b, C, s2, dof = film(H @ Y, D, keep=4)
    out = {}
    for k, c in LOC_CONTRASTS.items():
        out[k] = (c @ b[:4], np.einsum("i,vij,j->v", c, C, c) * s2, dof)
    return out


def fixed_effects(parts):
    """Fixed effects over runs, as FLAME's fixed-effects mode [paper: Modeling]: beta, t and the summed d.f."""
    w = [1 / v for _, v, _ in parts]
    b = sum(x * y for (x, _, _), y in zip(parts, w)) / sum(w)
    return b.astype("float32"), (b * np.sqrt(sum(w))).astype("float32"), sum(d for *_, d in parts)


def trial_table(ev):
    """Trials of an experimental run with the script's condition code, read from the stimulus file name.
    The dataset's trial_type holds the room, so the code comes from stimfile [dataset events.tsv]."""
    t = ev[ev.trial_type != "nullosevent"].copy()
    m = t.stimfile.str.extract(r"room(\d+)_cond(\d+)")
    t["room"], t["cond"] = m[0].astype(float), m[1].astype(float)
    t["oneback"] = t.trial_type == "onebacktril"
    return t


def labels(tr, model, oneback):
    """Regressor names. model: 'cond' (14 conditions), 'room_main' (rooms over the ten main conditions, the others in
    their own regressor) or 'room_all' [claims O9 a, b]. oneback: 'own' or 'repeat' [claims O7 b, a]."""
    out = []
    for r in tr.itertuples():
        if r.trial_type == "fix":
            out.append("x_fix")                                      # [dataset code/contrasts.tsv: fix_gt_rest]
        elif r.oneback and oneback == "own":
            out.append("x_oneback")                                  # [dataset code/contrasts.tsv: oneback_gt_rest]
        elif model == "cond":
            out.append(f"c{int(r.cond):02d}")
        elif model == "room_main" and int(r.cond) in (4, 5, 9, 10):
            out.append("x_inverted")
        else:
            out.append(f"c{int(r.room):02d}")
    return out


def experiment_glm(run, Y, tr, model, oneback, duration, motion, comps, bins=100, shift=0.0):
    """Betas (conditions or rooms x voxels) of one experimental run."""
    T = len(Y)
    X, keys = regressors(np.maximum(tr.onset + shift, 0), np.full(len(tr), duration), labels(tr, model, oneback), T)
    D, H = prepare(X, run, motion, comps)
    b = film(H @ Y, D, bins)[0]
    n = 14 if model == "cond" else 8
    out = np.full((n, Y.shape[1]), np.nan, "float32")
    for j, k in enumerate(keys):
        if k[0] == "c":
            out[int(k[1:]) - 1] = b[j]
    return out


SMOOTHINGS = ("gauss", "aroma")
MOTIONS = ("six", "fd")
COMPS = ("retained", "five")
SHIFTS = np.arange(-6, 6.1, 0.5)


def onset_lag(series, run, onsets, duration):
    """Correlation of a region's mean series with the response to all stimuli, for onsets moved by each of SHIFTS
    seconds; high-pass filtered and with the realignment parameters removed from both."""
    n = len(series)
    H = highpass_matrix(n)
    N = H @ (run["par"] - run["par"].mean(0))
    P = (np.eye(n) - N @ np.linalg.pinv(N)) @ H
    y, out = P @ series, []
    for d in SHIFTS:
        on = np.asarray(onsets) + d
        k = (on >= 0) & (on < n * TR)
        X, _ = regressors(on[k], np.asarray(duration)[k], ["a"] * k.sum(), n)
        out.append(np.corrcoef((P @ X)[:, 0], y)[0, 1])
    return np.array(out)


# --- regions ---
P_LOC, N_TOP = 1e-3, 50                                             # [claims C]


def region_setup(A):
    """Distances from every search voxel to every parcel, and the grid coordinates used for clusters."""
    sp = search_space(A)
    D = {k: 2 * ndimage.distance_transform_edt(~m.reshape(A["shape"])).ravel()[sp] for k, m in A["julian"].items()}
    return dict(space=sp, x=A["xyz"][sp, 0], dist=D, shape=A["shape"],
                julian={k: m[sp] for k, m in A["julian"].items()}, wang={k: m[sp] for k, m in A["wang"].items()})


def scene_cluster(S, t, thr, reg, h, rule="cluster", margin=10):
    """Search-space indices of the voxels a scene region's top 50 are taken from.

    rule 'cluster' (main) [assumption, claims O1]: suprathreshold voxels of the hemisphere are divided between the
      three regions by the nearest parcel, which cuts a cluster that spans two regions. Of the contiguous clusters
      (26 neighbours) of a region's share, the one holding the highest t within 10 mm of the parcel is taken, whole.
    rule 'cut10' (variant): the same, with the region's share cut 10 mm from the parcel.
    rule 'enlarged' (variant): all suprathreshold voxels within 10 mm of the parcel.
    rule 'parcel' (variant): the published parcel, without a threshold, the plan the authors rejected.
    """
    side = S["x"] < 0 if h == "L" else S["x"] > 0
    if rule == "parcel":
        return np.flatnonzero(S["julian"][reg, h] & side & np.isfinite(t))
    d = np.stack([S["dist"][r, h] for r in SCENE])
    share = side & (t > thr) & (np.argmin(d, 0) == SCENE.index(reg))
    near = S["dist"][reg, h] <= margin
    if rule == "cut10":
        share = share & near
    if rule == "enlarged" or not (share & near).any():
        return np.flatnonzero(share & near)
    vol = np.zeros(int(np.prod(S["shape"])), bool)
    vol[S["space"][share]] = True
    lab = ndimage.label(vol.reshape(S["shape"]), np.ones((3, 3, 3)))[0].ravel()[S["space"]]
    ok = np.flatnonzero(share & near)
    return np.flatnonzero((lab == lab[ok[np.argmax(t[ok])]]) & share)


def pick_regions(S, sub, smoothing="gauss", motion="six", comps="retained", rank="t", rule="cluster", evc="V1"):
    """{(region, hemisphere): search-space indices} and {..: number of voxels to choose from}. A scene region needs 50
    voxels in each hemisphere [claims C, preregistration Amendment 2]; otherwise the participant lacks it."""
    ins = sub["inside"]
    b, t, dof = sub["loc"][smoothing, motion, comps, "scenes>objects"]
    t = np.where(ins, t, -np.inf)
    thr = stats.t.isf(P_LOC, dof)
    out, size = {}, {}
    for h in HEMIS:
        for reg in SCENE:
            c = scene_cluster(S, t, thr, reg, h, rule)
            size[reg, h] = len(c)
            out[reg, h] = c[np.argsort(-(t if rank == "t" else b)[c], kind="stable")[:N_TOP]]
        b2, t2, _ = sub["loc"][smoothing, motion, comps, "all>fixation"]
        c = np.flatnonzero(S["wang"][evc, h] & ins)
        size["EVC", h] = len(c)
        out["EVC", h] = c[np.argsort(-(t2 if rank == "t" else b2)[c], kind="stable")[:N_TOP]]
    return out, size


# --- readings of the open details ---
DURATIONS = (2.5, 3.0)                                              # [claims O6 a, b]
ONEBACK = ("own", "repeat")                                         # [claims O7 b, a]
RANKS = ("t", "beta")                                               # [claims O2 a, b]
EVCS = ("V1", "V1-V3")                                              # [claims O8 a, b]
ROOM_MODELS = ("room_all", "room_main")                             # [claims O9 b, a]
# The reading adopted where readings disagree [assumption; reasons in the notebook and the attempt record].
BASE = dict(smoothing="gauss", motion="six", comps="retained", duration=2.5, oneback="own", rank="t", evc="V1", rooms="room_all",
            rule="cluster")
RULES = ("cluster", "cut10", "enlarged", "parcel")


def all_picks(S, sub):
    """Regions under every definition: {(smoothing, motion, comps, rank, rule, evc): (voxels, sizes)}."""
    return {q: pick_regions(S, sub, *q) for q in itertools.product(SMOOTHINGS, MOTIONS, COMPS, RANKS, RULES, EVCS)}


def run_betas(run, Ys, tr, bins=25):
    """Betas of one run under every GLM reading:
    {(smoothing, motion, comps, duration, oneback, model): conditions x voxels}."""
    return {(s, m, k, d, o, g): experiment_glm(run, Ys[s], tr, g, o, d, m, k, bins)
            for s, m, k, d, o, g in itertools.product(SMOOTHINGS, MOTIONS, COMPS, DURATIONS, ONEBACK,
                                                      ("cond",) + ROOM_MODELS)}


# --- one participant ---
def process_subject(files, tables, A, sub, extra=(), seeds=SEEDS, log=False):
    """Preprocess a participant and fit every reading of the GLM. Returns the localizer maps, the regions under every
    definition, and for each usable experimental run the betas of the regions' voxels and the mean series of V1. Nothing
    else of a run is kept. extra: excluded experimental runs to read for the data checks only (no betas).
    out["seeds"] holds the same for the adopted reading under four more seeds of the registrations. Smoothing and
    realignment do not depend on the seed. The brain mask, the segmentation and the nuisance series come from the first
    seed. The seed sets which voxels ANTs samples in the two registrations that place the analysed voxels."""
    t0 = time.time()
    say = (lambda *a: print(sub, f"{time.time() - t0:6.1f}s", *a, flush=True)) if log else (lambda *a: None)
    S0 = region_setup(A)
    space, xyz = S0["space"], A["xyz"]
    v1 = S0["wang"]["V1", "L"] | S0["wang"]["V1", "R"]
    t1 = load_t1(files, sub)
    an = anatomy(*t1)
    norms = [normalize(an, seed) for seed in seeds]
    tissue = tissue_voxels(an)
    say("anatomy")
    g = np.zeros(A["shape"], bool)                                   # 4 mm grid for AROMA
    g[::2, ::2, ::2] = True
    grid4 = np.flatnonzero(g.ravel() & A["mask"])
    am = {k: v[grid4] for k, v in A["aroma"].items()}
    edge = ndimage.gaussian_filter(A["mask"].reshape(A["shape"]).astype("float32"), SIGMA_MM / 2, truncate=3)
    edge = np.maximum(edge.ravel()[space], 0.3)                      # share of the smoothing kernel inside the brain
    runs = [("LOC", r) for r in usable_runs(tables, sub, "LOC")]
    last_loc = runs[-1][1]
    runs += [("EXP", r) for r in usable_runs(tables, sub, "EXP")] + [("EXP", r) for r in extra]
    ref = None
    out = dict(sub=sub, betas={}, aligned={}, runs={}, info=[], t1=an["brain"].numpy().astype("float32"),
               warped=norms[0][1].astype("float32"))
    alts = [dict(betas={}) for _ in seeds[1:]]                       # the other seeds
    sides = [out] + alts
    loc = [{q: [] for q in (itertools.product(SMOOTHINGS, MOTIONS, COMPS) if k == 0 else
                            itertools.product(("gauss",), ("six",), COMPS))} for k in range(len(seeds))]
    for task, r in runs:
        b = Bold(files, run_name(sub, task, r))
        ia, nT = np.linalg.inv(b.affine), b.shape[3]
        if ref is None:
            ref = Reference(b, nT // 2)
            # mean of 20 realigned volumes, for the match to the T1w image
            full = np.indices(ref.mask.shape).reshape(3, -1).T @ ref.affine[:3, :3].T + ref.affine[:3, 3]
            acc, T = 0, np.eye(4)
            for t in range(nT // 2, nT // 2 + 20):
                v = b.vol(t)
                T = ref.align(b.smooth(v), ia, T)
                acc = acc + _sample(v, ia, full @ T[:3, :3].T + T[:3, 3])
            pts = []
            fit = coregister(an, ref, acc.reshape(ref.mask.shape) / 20)
            for k, seed in enumerate(seeds):
                f, moved = fit(seed)
                q = {"space": f(mni_to_t1(norms[k][0], xyz[space]))}
                if k == 0:
                    out["coreg"] = moved.astype("float32")
                    aff1 = _ants_affine(an["t1"])
                    q.update({n: f(ix @ aff1[:3, :3].T + aff1[:3, 3]) for n, ix in tissue.items()})
                    q["grid4"] = f(mni_to_t1(norms[0][0], xyz[grid4]))
                pts.append(q)
                sides[k]["inside"] = (_sample(ref.smoothed, np.linalg.inv(ref.affine), q["space"])
                                      > 0.1 * np.percentile(ref.smoothed, 98))      # inside the field of view
            d = [np.sqrt(((q["space"] - pts[0]["space"]) ** 2).sum(1)) for q in pts[1:]]
            out["seed_shift_mm"] = [float(np.median(x)) for x in d]
            del an, norms
            Tlast = np.eye(4)
            say("coregistration", out["seed_shift_mm"])
        sel = [np.arange(len(space)) if task == "LOC" else o["cand"] for o in sides]
        S = [np.empty((nT, len(x)), "float32") for x in sel]
        N = {n: np.empty((nT, len(pts[0][n])), "float32") for n in ("wm", "csf")}
        G = np.empty((nT, len(grid4)), "float32")
        Ts, glob = [], np.empty(nT)
        for t in range(nT):
            v = b.vol(t)
            s = b.smooth(v)
            Tlast = ref.align(s, ia, Tlast, n=40 if t == 0 else 8)
            Ts.append(Tlast)
            mv = lambda p: p @ Tlast[:3, :3].T + Tlast[:3, 3]
            for k, q in enumerate(pts):
                S[k][t] = _sample(s, ia, mv(q["space"][sel[k]])) / edge[sel[k]]
            for n in N:
                N[n][t] = _sample(v, ia, mv(pts[0][n]))
            G[t] = _sample(s, ia, mv(pts[0]["grid4"]))
            glob[t] = s[ref.mask].mean()
        del b
        par = np.stack([ref.params(T) for T in Ts])
        spikes, disp = art_outliers(Ts, glob)
        cw, cc = compcor(N["wm"]), compcor(N["csf"])
        del N
        run = dict(par=par, fd=framewise_displacement(par), compcor=np.c_[cw, cc], n_wm=cw.shape[1], spikes=spikes)
        mix, bad = aroma(G, am, par, zlib.crc32(f"kamps-2025/aroma-{sub}-{task}-{r}".encode()))
        Ys = {"gauss": S[0], "aroma": nonaggressive(S[0], mix, bad).astype("float32")}
        info = dict(sub=sub, task=task, run=r, volumes=nT, mean_fd=float(run["fd"].mean()), max_disp=float(disp.max()),
                    spikes=int(spikes.sum()), compcor_wm=run["n_wm"], compcor_csf=run["compcor"].shape[1] - run["n_wm"],
                    ics=mix.shape[1], ics_motion=int(bad.sum()))
        out["info"].append(info)
        say(task, r, info)
        ev = tables[run_name(sub, task, r, "events.tsv")]
        keep = {k: run[k] for k in ("par", "fd", "spikes")}
        if task == "LOC":
            for k, L in enumerate(loc):
                for (sm, m, c), parts in L.items():
                    parts.append(localizer_glm(run, Ys[sm] if k == 0 else S[k], ev, m, c))
            e = ev[ev.trial_type != "fixation"]
            keep["v1"] = S[0][:, v1 & out["inside"]].mean(1)
            keep["lag"] = onset_lag(keep["v1"], run, e.onset, e.duration)
            out["runs"][task, r] = keep
            if r == last_loc:
                for k, o in enumerate(sides):
                    o["loc"] = {q + (c,): fixed_effects([p[c] for p in parts]) for q, parts in loc[k].items()
                                for c in LOC_CONTRASTS}
                    o["picks"] = all_picks(S0, o) if k == 0 else {
                        q: pick_regions(S0, o, *q) for q in itertools.product(
                            ("gauss",), ("six",), COMPS, (BASE["rank"],), (BASE["rule"],), (BASE["evc"],))}
                    o["cand"] = np.unique(np.concatenate(
                        [v for p, _ in o["picks"].values() for v in p.values()]
                        + ([np.flatnonzero(v1 & o["inside"])] if k == 0 else [])))  # all that is kept of later runs
                say("regions", len(out["cand"]))
            continue
        tr = trial_table(ev)
        st = tr[tr.trial_type != "fix"]
        keep["v1"] = S[0][:, v1[out["cand"]]].mean(1)
        keep["lag"] = onset_lag(keep["v1"], run, st.onset, np.full(len(st), 2.5))
        out["runs"][task, r] = keep
        if r in extra:
            continue
        out["betas"][r] = run_betas(run, Ys, tr)
        base = lambda k, d: {("gauss", "six", c, 2.5, "own", m): experiment_glm(
            run, S[k], tr, m, "own", 2.5, "six", c, 25, d) for c in COMPS for m in ("cond", "room_all")}
        # variant: the run's onsets moved by the lag that fits V1's response to all stimuli best
        out["aligned"][r] = base(0, float(SHIFTS[np.argmax(keep["lag"])]))
        for k, o in enumerate(alts, 1):
            o["betas"][r] = base(k, 0.0)
        say("betas")
    for o in alts:
        o.pop("loc")
    out["seeds"] = alts
    out["seconds"] = time.time() - t0
    return out


# --- measures ---
def split_half_distances(B):
    """Mean Euclidean distance between condition i in one half of the runs and j in the other, over every split in
    half (2 against 3 runs when five are usable) [claims E]. B: runs x conditions x voxels."""
    n = len(B)
    k = n // 2
    D = []
    for a in itertools.combinations(range(n), k):
        b = [i for i in range(n) if i not in a]
        P, Q = B[list(a)].mean(0), B[b].mean(0)
        D.append(np.sqrt(((P[:, None] - Q[None]) ** 2).sum(-1)))
    D = np.mean(D, 0)
    return (D + D.T) / 2


# Conditions by content, with the codes of the stimulus files (the script's numbers) [claims, CONDITION NUMBERS].
# DOOR: the side of the open door (B both) as the stimulus movies of those names show it. The notebook's link claim
# measures it in all eight rooms. A code in the events files names a movie, so this is what participants saw.
# DOOR_FIG2: the sides of the paper's Figure 2, whose panels 12 and 14 are left and right door with a right turn, as the
# claims file's header gives them and a reader confirmed (questions/kamps-2025.yaml). Shown as a variant.
DOOR = {1: "B", 2: "L", 3: "R", 6: "B", 7: "L", 8: "R", 11: "L", 12: "R", 13: "R", 14: "L"}
DOOR_FIG2 = {**DOOR, 12: "L", 14: "R"}
MOVE = {1: "F", 2: "F", 3: "F", 6: "K", 7: "K", 8: "K", 11: "TL", 13: "TL", 12: "TR", 14: "TR"}  # K is backward
OPPOSITE = {"F": "K", "K": "F", "TL": "TR", "TR": "TL"}
FWD, BACK, TURNS = (1, 2, 3), (6, 7, 8), (11, 12, 13, 14)


def consistent_turns(doors=DOOR):
    """{turn code: whether the turn goes toward the open door}."""
    return {c: doors[c] == MOVE[c][1] for c in TURNS}


def _contrast(D, conds, within, between, pairs_once=False):
    """Mean distance over 'between' cells minus the mean over 'within' cells of the conditions' matrix."""
    w, b = [], []
    for i in conds:
        for j in conds:
            if pairs_once and j < i:
                continue
            d = D[i - 1, j - 1]
            if within(i, j):
                w.append(d)
            elif between(i, j):
                b.append(d)
    return np.mean(b) - np.mean(w)


def pattern_measures(D, R, pairs_once=False, doors=DOOR):
    """Between minus within for each analysis of the paper [claims E and each criterion; paper: Figure 3A;
    data_dictionary.xlsx]. D: 14 x 14 distances, R: 8 x 8 distances between room types."""
    CONSISTENT = consistent_turns(doors)
    sd, sm = (lambda i, j: doors[i] == doors[j]), (lambda i, j: MOVE[i] == MOVE[j])
    op = lambda i, j: MOVE[j] == OPPOSITE[MOVE[i]]
    c = lambda conds, w, b: _contrast(D, conds, w, b, pairs_once)
    fb, ten = FWD + BACK, FWD + BACK + TURNS
    same, other = (lambda i, j: i == j), (lambda i, j: i != j)
    side = {2: "L", 3: "R", 4: "L", 5: "R"}
    return dict(
        afford=c(fb, sd, lambda i, j: not sd(i, j)),
        afford_gen=c(fb, lambda i, j: sd(i, j) and op(i, j), lambda i, j: not sd(i, j) and op(i, j)),
        afford_fwd=c(FWD, sd, lambda i, j: not sd(i, j)),
        afford_back=c(BACK, sd, lambda i, j: not sd(i, j)),
        ego=c(ten, sm, op),
        ego_gen=c(ten, lambda i, j: sm(i, j) and not sd(i, j), lambda i, j: op(i, j) and not sd(i, j)),
        fwdback=c(fb, sm, op),
        leftright=c(TURNS, sm, op),
        conflict=c(TURNS, lambda i, j: CONSISTENT[i] == CONSISTENT[j], lambda i, j: CONSISTENT[i] != CONSISTENT[j]),
        conflict_b=c(TURNS, lambda i, j: i != j and CONSISTENT[i] == CONSISTENT[j],
                     lambda i, j: CONSISTENT[i] != CONSISTENT[j]),
        inverted=c((4, 5), same, other),
        inverted_gen=c((2, 3, 4, 5), lambda i, j: (i < 4) != (j < 4) and side[i] == side[j],
                       lambda i, j: (i < 4) != (j < 4) and side[i] != side[j]),
        inverted_alt=c((9, 10), same, other),
        rooms=_contrast(R, range(1, 9), same, other, pairs_once),
    )


def response_measures(U, doors=DOOR):
    """Differences of mean beta [claims D]. U: {'L': 14 betas, 'R': 14 betas}, the hemispheres' mean responses."""
    CONSISTENT = consistent_turns(doors)
    both = (U["L"] + U["R"]) / 2
    m = lambda u, cs: np.mean([u[c - 1] for c in cs])
    con = lambda f: np.mean([f(U[h], "R" if h == "L" else "L") - f(U[h], h) for h in HEMIS])
    door = lambda u, s: m(u, [c for c in (2, 3, 7, 8) if doors[c] == s])
    turn = lambda u, s: m(u, [c for c in TURNS if MOVE[c] == "T" + s])

    def agree(field):
        v = []
        for h in HEMIS:
            s = ("R" if h == "L" else "L") if field == "contra" else h
            v.append(m(U[h], [c for c in TURNS if MOVE[c] == "T" + s and CONSISTENT[c]])
                     - m(U[h], [c for c in TURNS if MOVE[c] == "T" + s and not CONSISTENT[c]]))
        return np.mean(v)
    by_door = lambda u, s: m(u, [c for c in TURNS if doors[c] == s])
    return dict(door=con(door), turn=con(turn), turn_door=con(by_door), fwd=m(both, FWD) - m(both, BACK),
                cons_contra=agree("contra"), cons_ipsi=agree("ipsi"),
                field=agree("contra") - agree("ipsi"),
                consistent=m(both, [c for c in TURNS if CONSISTENT[c]]) - m(both, [c for c in TURNS if not CONSISTENT[c]]),
                twodoor=m(both, [1]) - m(both, [2, 3]), twodoor_fb=m(both, [1, 6]) - m(both, [2, 3, 7, 8]))


def measures(subs, reading, pairs_once=False, min_voxels=N_TOP, source="betas", doors=DOOR):
    """Every difference score, as {measure: DataFrame participants x regions}; a region a participant lacks is NaN.
    doors: the door side of each code, DOOR or DOOR_FIG2."""
    q = {**BASE, **reading}
    glm = (q["smoothing"], q["motion"], q["comps"], q["duration"], q["oneback"])
    rows = {}
    for s, o in subs.items():
        pick, size = o["picks"][q["smoothing"], q["motion"], q["comps"], q["rank"], q["rule"], q["evc"]]
        pos = {v: i for i, v in enumerate(o["cand"])}
        C = np.stack([o[source][r][glm + ("cond",)] for r in sorted(o[source])])
        W = np.stack([o[source][r][glm + (q["rooms"],)] for r in sorted(o[source])])
        for reg in REGIONS:
            if reg != "EVC" and min(size[reg, h] for h in HEMIS) < min_voxels:
                continue
            ix = {h: [pos[v] for v in pick[reg, h]] for h in HEMIS}
            al = ix["L"] + ix["R"]
            v = {**pattern_measures(split_half_distances(C[:, :, al]), split_half_distances(W[:, :, al]), pairs_once, doors),
                 **response_measures({h: C[:, :, ix[h]].mean((0, 2)) for h in HEMIS}, doors)}
            for k, x in v.items():
                rows.setdefault(k, {}).setdefault(reg, {})[s] = x
    return {k: pd.DataFrame(v).reindex(index=sorted(subs), columns=list(REGIONS)) for k, v in rows.items()}


# --- tests ---
def ttest(x, tail):
    """Paired t-test on difference scores. tail: 'greater' or 'two-sided' [claims F]."""
    x = np.asarray(x.dropna(), float)
    r = stats.ttest_1samp(x, 0, alternative=tail)
    return dict(t=float(r.statistic), df=len(x) - 1, p=float(r.pvalue), mean=x.mean(), dz=x.mean() / x.std(ddof=1))


def interaction(df, regions):
    """Region x condition interaction of a repeated measures ANOVA with a two-level condition: the region effect in a
    one-way ANOVA on the difference scores, over participants with all regions, with the Greenhouse-Geisser correction
    when Mauchly's test is significant, as rstatix get_anova_table does [claims F]."""
    Y = df[list(regions)].dropna().to_numpy(float)
    n, k = Y.shape
    R = Y - Y.mean(1, keepdims=True) - Y.mean(0) + Y.mean()
    F = n * ((Y.mean(0) - Y.mean()) ** 2).sum() / (k - 1) / ((R ** 2).sum() / ((n - 1) * (k - 1)))
    d1, d2, eps, pm = k - 1, (n - 1) * (k - 1), 1.0, np.nan
    if k > 2:
        C = linalg.helmert(k)
        L = C @ np.cov(Y.T) @ C.T
        W = np.linalg.det(L) / (np.trace(L) / (k - 1)) ** (k - 1)
        f = 1 - (2 * (k - 1) ** 2 + (k - 1) + 2) / (6 * (k - 1) * (n - 1))
        pm = float(stats.chi2.sf(-(n - 1) * f * np.log(W), k * (k - 1) / 2 - 1))
        if pm < 0.05:
            eps = np.trace(L) ** 2 / ((k - 1) * (L ** 2).sum())
    return dict(F=float(F), df1=d1 * eps, df2=d2 * eps, p=float(stats.f.sf(F, d1 * eps, d2 * eps)), n=n,
                means=Y.mean(0), mauchly_p=pm)


# --- the criteria, claim by claim ---
REP, PART, NOT = "reproduced", "partially_reproduced", "not_reproduced"
ALPHA = 0.05                                                        # [claims F]


def _three(full, part):
    return REP if full else PART if part else NOT


def judge(M):
    """Outcome of every claim under one reading, from its criterion. {claim: (outcome, [(label, test result), ..])}.
    M: output of measures()."""
    out = {}

    def t(k, reg, tail="greater"):
        return ttest(M[k][reg], tail)

    def sig(r, sign=1):
        return r["p"] < ALPHA and sign * r["mean"] > 0

    def lab(k, rs):
        return [(f"{k} {n}", r) for n, r in rs.items()]

    def regions(cid, k):
        """Three-region interaction, and OPA against PPA and against MPA with the larger effect in OPA."""
        a = interaction(M[k], SCENE)
        p = {r: interaction(M[k], ("OPA", r)) for r in ("PPA", "MPA")}
        ok = [x["p"] < ALPHA and x["means"][0] > x["means"][1] for x in p.values()]
        out[cid] = (_three(a["p"] < ALPHA and all(ok), a["p"] < ALPHA and any(ok)),
                    [("OPA, PPA, MPA", a), ("OPA-PPA", p["PPA"]), ("OPA-MPA", p["MPA"]),
                     ("shown only: PPA-MPA", interaction(M[k], ("PPA", "MPA")))])

    def absent(cid, tests):
        """Share of tests without an effect: all, some or none."""
        ok = [r["p"] >= ALPHA for _, r in tests]
        out[cid] = (_three(all(ok), len(ok) > 1 and any(ok)), tests)

    def evc(cid, k, bigger="OPA"):
        r = interaction(M[k], ("OPA", "EVC"))
        d = r["means"][0] - r["means"][1]
        out[cid] = (REP if r["p"] < ALPHA and d > 0 else NOT, [("OPA-EVC", r)])

    # Affordance decoding
    for tag, k in (("overall", "afford"), ("generalize", "afford_gen")):
        o, p = t(k, "OPA"), t(k, "PPA")
        out[f"fig3b-affordance-{tag}-opa"] = (REP if sig(o) else NOT, [("OPA", o)])
        smaller = p["mean"] < o["mean"]
        out[f"fig3b-affordance-{tag}-ppa"] = (_three(sig(p) and smaller, sig(p)), [("PPA", p), ("OPA, for the size", o)])
        absent(f"fig3b-affordance-{tag}-mpa-absent", [("MPA", t(k, "MPA"))])
        regions(f"fig3b-affordance-{tag}-regions", k)
    absent("fig3b-affordance-evc-absent", [("overall EVC", t("afford", "EVC")), ("generalizing EVC", t("afford_gen", "EVC"))])
    absent("fig3b-affordance-opa-evc-no-difference", [("overall OPA-EVC", interaction(M["afford"], ("OPA", "EVC"))),
                                                      ("generalizing OPA-EVC", interaction(M["afford_gen"], ("OPA", "EVC")))])
    # Contralateral doors
    o = t("door", "OPA")
    out["fig4a-doors-opa"] = (REP if sig(o) else NOT, [("OPA", o)])
    absent("fig4a-doors-ppa-mpa-absent", [("PPA", t("door", "PPA")), ("MPA", t("door", "MPA"))])
    regions("fig4a-doors-regions", "door")
    absent("fig4a-doors-evc-absent", [("EVC", t("door", "EVC"))])
    evc("fig4a-doors-opa-evc", "door")
    # Room texture
    r = {x: t("rooms", x) for x in REGIONS}
    n = sum(sig(r[x]) for x in SCENE)
    out["fig5b-texture-all-regions"] = (_three(sig(r["EVC"]) and n == 3, sig(r["EVC"]) and n in (1, 2)), list(r.items()))
    a = {x: interaction(M["rooms"], ("EVC", x)) for x in SCENE}
    ok = {x: v["p"] < ALPHA and v["means"][0] > v["means"][1] for x, v in a.items()}
    out["fig5b-texture-evc-stronger"] = (_three(all(ok.values()), ok["OPA"]), [(f"EVC-{x}", v) for x, v in a.items()])
    # Ego-motion decoding
    r = {x: t("ego", x) for x in SCENE}
    out["fig3b-egomotion-overall-scene-regions"] = (_three(all(map(sig, r.values())), sig(r["OPA"])), list(r.items()))
    absent("fig3b-egomotion-overall-regions-no-difference", [("OPA, PPA, MPA", interaction(M["ego"], SCENE))])
    r = {x: t("ego_gen", x) for x in ("OPA", "PPA")}
    out["fig3b-egomotion-generalize-opa-ppa"] = (_three(all(map(sig, r.values())), any(map(sig, r.values()))), list(r.items()))
    absent("fig3b-egomotion-generalize-mpa-absent", [("MPA", t("ego_gen", "MPA"))])
    absent("fig3b-egomotion-generalize-regions-no-difference", [("OPA, PPA, MPA", interaction(M["ego_gen"], SCENE))])
    # Forward against backward, and turns
    r = {x: t("fwd", x, "two-sided") for x in SCENE}
    out["fig4b-forward-scene-regions"] = (_three(all(map(sig, r.values())), sig(r["OPA"])), list(r.items()))
    regions("fig4b-forward-regions", "fwd")
    r = {x: t("turn", x) for x in SCENE}
    out["fig4c-turns-scene-regions"] = (_three(all(map(sig, r.values())), sig(r["OPA"])), list(r.items()))
    absent("fig4c-turns-regions-no-difference", [("OPA, PPA, MPA", interaction(M["turn"], SCENE))])
    e = t("ego", "EVC")
    out["fig3b-egomotion-overall-evc"] = (REP if sig(e) else NOT, [("EVC", e)])
    absent("fig3b-egomotion-generalize-evc-absent", [("EVC", t("ego_gen", "EVC"))])
    absent("fig3b-egomotion-opa-evc-no-difference", [("overall OPA-EVC", interaction(M["ego"], ("OPA", "EVC"))),
                                                     ("generalizing OPA-EVC", interaction(M["ego_gen"], ("OPA", "EVC")))])
    e = t("fwd", "EVC", "two-sided")
    out["fig4b-forward-evc"] = (REP if sig(e) else NOT, [("EVC", e)])
    absent("fig4b-forward-opa-evc-no-difference", [("OPA-EVC", interaction(M["fwd"], ("OPA", "EVC")))])
    absent("fig4c-turns-evc-absent", [("EVC", t("turn", "EVC"))])
    evc("fig4c-turns-opa-evc", "turn")
    # Conflict: two readings of the within pairs, both in the criterion; M["conflict"] holds the one being judged
    r = {x: t("conflict", x) for x in ("OPA", "PPA")}
    out["fig6b-conflict-opa-ppa"] = (_three(all(map(sig, r.values())), any(map(sig, r.values()))), list(r.items()))
    absent("fig6b-conflict-mpa-evc-absent", [("MPA", t("conflict", "MPA")), ("EVC", t("conflict", "EVC"))])
    absent("fig6b-conflict-regions-no-difference", [("OPA, PPA, MPA", interaction(M["conflict"], SCENE)),
                                                    ("OPA-EVC", interaction(M["conflict"], ("OPA", "EVC")))])
    # Consistent against inconsistent turns by visual field
    o = t("cons_contra", "OPA")
    out["fig6c-contralateral-opa"] = (REP if sig(o) else NOT, [("OPA", o)])
    absent("fig6c-ipsilateral-opa-absent", [("OPA", t("cons_ipsi", "OPA")),])
    r = {x: t("cons_contra", x) for x in ("PPA", "MPA")}
    out["fig6c-contralateral-ppa-mpa"] = (_three(all(map(sig, r.values())), any(map(sig, r.values()))), list(r.items()))
    absent("fig6c-ipsilateral-ppa-mpa-absent", [("PPA", t("cons_ipsi", "PPA")), ("MPA", t("cons_ipsi", "MPA"))])
    absent("fig6c-field-by-region-absent", [("field x region", interaction(M["field"], SCENE))])
    e = t("cons_contra", "EVC", "two-sided")
    out["fig6c-contralateral-evc-reversed"] = (REP if sig(e, -1) else NOT, [("EVC", e)])
    absent("fig6c-ipsilateral-evc-absent", [("EVC", t("cons_ipsi", "EVC", "two-sided"))])

    # Supplement
    def absent_all(cid, r):
        ok = {x: v["p"] >= ALPHA for x, v in r.items()}
        out[cid] = (_three(all(ok.values()), ok["OPA"]), list(r.items()))

    absent_all("figs2a-two-doors-absent", {x: t("twodoor", x, "two-sided") for x in REGIONS})
    absent_all("figs2b-affordance-forward-only-absent", {x: t("afford_fwd", x) for x in REGIONS})
    r = {x: t("inverted", x) for x in REGIONS}
    i = interaction(M["inverted"], ("OPA", "EVC"))
    iok = i["p"] < ALPHA and i["means"][1] > i["means"][0]
    out["figs3b-inverted-door-direction"] = (
        _three(sig(r["PPA"]) and sig(r["EVC"]) and iok and not sig(r["OPA"]) and not sig(r["MPA"]),
               r["OPA"]["p"] >= ALPHA and (sig(r["PPA"]) or sig(r["EVC"]) or iok)), list(r.items()) + [("OPA-EVC", i)])
    for cid, k in (("figs3b-generalize-distractor", "inverted_gen"), ("figs3b-other-layout", "inverted_alt")):
        r = {x: t(k, x) for x in REGIONS}
        agree = [sig(r["PPA"]), not sig(r["MPA"]), not sig(r["EVC"])]
        out[cid] = (_three(not sig(r["OPA"]) and all(agree), not sig(r["OPA"]) and sum(agree) == 2), list(r.items()))
    r = {x: t("fwdback", x) for x in REGIONS}
    agree = [sig(r["EVC"]), not sig(r["PPA"]), not sig(r["MPA"])]
    out["figs4-forward-backward-patterns"] = (_three(sig(r["OPA"]) and all(agree), sig(r["OPA"])), list(r.items()))
    r = {x: t("leftright", x) for x in REGIONS}
    agree = sum([sig(r["PPA"]), sig(r["MPA"]), not sig(r["OPA"]), not sig(r["EVC"])])
    out["figs4-left-right-patterns"] = (_three(agree == 4, agree == 3), list(r.items()))
    d = M["afford_fwd"] - M["afford_back"]
    absent_all("figs4-affordance-forward-vs-backward-absent", {x: ttest(d[x], "greater") for x in REGIONS})
    r = {x: t("consistent", x, "two-sided") for x in REGIONS}
    agree = sum([sig(r["PPA"]), sig(r["EVC"], -1), r["OPA"]["p"] >= ALPHA, r["MPA"]["p"] >= ALPHA])
    out["supp-consistent-overall-regions"] = (_three(agree == 4, agree == 3), list(r.items()))
    evc("supp-consistent-overall-opa-evc", "consistent")
    return out


def show(r):
    """One test result as text."""
    if "t" in r:
        return f"t({r['df']}) = {r['t']:.2f}, p = {r['p']:.3g}, mean {r['mean']:.3g}, dz {r['dz']:.2f}"
    return (f"F({r['df1']:.3g}, {r['df2']:.3g}) = {r['F']:.2f}, p = {r['p']:.3g}, means "
            + " / ".join(f"{m:.3g}" for m in r["means"]) + f", n = {r['n']}")


# --- the paper's stimulus movies (OSF component 6mbrc), which name the condition codes ---
# Name: (OSF file id, sha256). All conditions of room 1, and the turns and one-door backward conditions of every room, in
# layout A, the only one the events files name.
MOVIES = {
    "room1_cond1_A.mov": ("bmp8z",
        "c71305965c087e3c0757820b1051511b34ec5de35e5ff551cfec0f1d646ff462"),
    "room1_cond2_A.mov": ("q9zht",
        "2e933d97ce4c40636b68d6b002cc10368de3478c47949ff9355f6e5056d728c4"),
    "room1_cond3_A.mov": ("kheav",
        "2c629d3cf242f7517fc3848a899b839ff9defee0dabc75193620617f7019630a"),
    "room1_cond4_A.mov": ("vhj8b",
        "7c5660c128c2c3e8bafe15a1c268945492f25490962ab91d068e959b3b80ca75"),
    "room1_cond5_A.mov": ("ns2wc",
        "18cf9804e9518c816fd2fbeae3016f77ea0e7f4df0e24bdb938959807c9c9448"),
    "room1_cond6_A.mov": ("633f0d1224289c0da0c13df5",
        "6d401e8b6dffeb86a8717b690d2a2da92dd1ee8eac6e653d41cdc75c1191bd5d"),
    "room1_cond7_A.mov": ("z57qv",
        "c6a9d146119d634c721140d322aff2e2ff48bd81f356de064b5315acb09a645e"),
    "room1_cond8_A.mov": ("633f0d1d0db48e0cd5e10960",
        "c4649255ece77828d54822cd8fb9481f24fb687893414188ade0ca49c5457ddd"),
    "room1_cond9_A.mov": ("7mxae",
        "edb8b339c82f6f67362580d98a3722e7297299330c0a71c169c2c50f377258a2"),
    "room1_cond10_A.mov": ("vbxfa",
        "5414f86c3410d10024e9ea776a39f4a329530a65f55b20a9a3b2e63df335a3a4"),
    "room1_cond11_A_left.mov": ("vt24x",
        "adff091de595dbea2639839af44e716c32944d6bad95e36333ad7f1c534987e1"),
    "room1_cond12_A_right.mov": ("8hkbq",
        "abc367b53c9e0cd5a19a53d3b5fd0d648a89a9a6d6ff2e1c4e4267672d76967f"),
    "room1_cond13_A_left.mov": ("633f0d36ec7f3f0d65f614c5",
        "516ae2169a9778c25f66a6cc8f01f28539ed27fdd03b219b856b62f90764afec"),
    "room1_cond14_A_right.mov": ("633f0d3ed5b0100d931f9de2",
        "eeaf474a2e0e01a85b526d78626255b3da81af7b9c2aaabfe587651a022f5cf3"),
    "room2_cond7_A.mov": ("633f0d6131d6530d432dc89d",
        "3a085e6fe105061bffa13f632cc52c8d705e3b3ed32c3bfa48a51ae53e731f3a"),
    "room2_cond8_A.mov": ("633f0d64d5b0100da11f7cc4",
        "6397341d0dc6ae3daea3de15c9f3f21ca2102a99b9782f3d9625ace54d585a81"),
    "room2_cond11_A_left.mov": ("633f0d70d5b0100da11f7cec",
        "fc4a0b38e5efbb1c0a6e32033f8a1dbdb349d4ad5294bbbeb136dfadaf59377c"),
    "room2_cond12_A_right.mov": ("633f0d7624289c0d77c14da2",
        "5e1218a70ae458d50e12e63736cd319ab9d552012beab68a2765ec25934cc4ec"),
    "room2_cond13_A_left.mov": ("633f0d7a0db48e0cd5e10a9b",
        "7a7adea85bdc12298c11cbd00040b7a3453a558ed1980214e712b3c467568501"),
    "room2_cond14_A_right.mov": ("633f0d86d5b0100da11f7d2b",
        "f062371290c00817ecaddfef998c3babf8bf8352a1d6d7bc9bd718c2985947c5"),
    "room3_cond7_A.mov": ("t4zv9",
        "89e53a25a81237baab93b181fba08081c576155312a1a658b9364bc166f51215"),
    "room3_cond8_A.mov": ("633f0daa24289c0c79c13951",
        "3fcaaed1f0aa1e9bd45b6d96b3cc1629f592ca057aad1c96bab12386de1a3b7b"),
    "room3_cond11_A_left.mov": ("633f0db7ec7f3f0d77f5f74f",
        "3d3b1735b8b5a163508a37fb8410555ac821ca93d47df8beafe48597f0285229"),
    "room3_cond12_A_right.mov": ("633f0dbb24289c0da7c12fed",
        "15c67c2eb3fe8bcc685d4971391a3bb9b000862ebb7d78146d42d62b2cfcb7ef"),
    "room3_cond13_A_left.mov": ("633f0dbfd5b0100d651f96e5",
        "a0332e4ba23bf8c2541942e5e24efec11092cb9dd1d10d8db28ad7951c03f2b3"),
    "room3_cond14_A_right.mov": ("633f0dc7d5b0100da81f7a71",
        "118695c9979f25ecedce3e64a3606572a8c0813b597506f1a70be37655b79b1f"),
    "room4_cond7_A.mov": ("633f0de1d5b0100da81f7ae7",
        "1e9600fce430721b8f76b61e32cea74785219da2bdbd8c06df64948bac64e2d9"),
    "room4_cond8_A.mov": ("633f0de9d5b0100d9c1f8139",
        "f2dc78400c305c1943eacda8c80265162a0f4845875349b158cb6466404c9cde"),
    "room4_cond11_A_left.mov": ("rvzqm",
        "dc0996acc354c275f7ec9ea5e2cd09f6c6bf57cc82ddcdbc284b0e9069c50e9b"),
    "room4_cond12_A_right.mov": ("633f0df80db48e0cd2e10e6b",
        "de7e030317fdea7ec1361cf034c70b8a1a5bb9ca33593b317894a5c7c9b2c23c"),
    "room4_cond13_A_left.mov": ("633f0dffd5b0100da81f7b60",
        "84768e99a94248c4cbdb8197722c16d3060a8e5e76f0feccc4be20ea8b22dd40"),
    "room4_cond14_A_right.mov": ("633f0e04ec7f3f0d3bf60f8c",
        "71ce5a5c07d60276e732b458c6cad9cb578ceecaa1344cd1a9fb4778ac37df26"),
    "room5_cond7_A.mov": ("633f0e1eec7f3f0d61f6114f",
        "698d977432b63bd9442fd8e4caf0502cc5fd8f74346afb8a2c968a8d8a583e95"),
    "room5_cond8_A.mov": ("633f0e2624289c0da5c1323b",
        "d8d7c07ad252530d074ec975d88b5c3c2cf8603928d83687c29fd2b6ee0ddd69"),
    "room5_cond11_A_left.mov": ("633f0e35d5b0100da81f7c30",
        "a4a4e17c2839376d5bbed6b02fd4319b21ef652be4e501ac50475aaace0d10f8"),
    "room5_cond12_A_right.mov": ("633f0e3531d6530d432dcd5c",
        "7ebad473b22f6be50e0c01e1beaa31bc98dff108258920cb3d232e7ecae73e6a"),
    "room5_cond13_A_left.mov": ("633f0e370db48e0cc7e122e5",
        "63e4c52edfc261943695cab39741266655c1bb59f7c8d51f309128ef8f27771a"),
    "room5_cond14_A_right.mov": ("633f0e4424289c0db3c12cb4",
        "1e32f7933b959afe59b35c4429c7e3bbf790072e3c46301384ba55d9a33e9b63"),
    "room6_cond7_A.mov": ("633f0e6024289c0db3c12cf9",
        "5dab9ecc33d17a8bc2d770ab03e7c7d04c4f1ccfc9de6fc8bae6977f7c1ec696"),
    "room6_cond8_A.mov": ("633f0e6731d6530d432dce4e",
        "4d61d515bce2c16f8731370a04f7218ba3f005f83171fa6d267b38a47c24530e"),
    "room6_cond11_A_left.mov": ("633f0e73ec7f3f0d83f5f1b6",
        "13c6c7bb93788f5a7960dbea2065a4a7b5b6e2f8ba0cce7d95f35afbc6ea6130"),
    "room6_cond12_A_right.mov": ("633f0e7431d6530d402dda5a",
        "77ccdab4de6fe289b25ae7303b9566cbb94cdb2566b98873df7a6f24ab0aed18"),
    "room6_cond13_A_left.mov": ("633f0e8224289c0da8c1326b",
        "4dc3955f42a2ded3ea0309fb8275f4f3ce8d50f62dd5358d0bc93e561d1c06c8"),
    "room6_cond14_A_right.mov": ("633f0e8331d6530d432dcedc",
        "a305fdfc73e0aa3838a1c28ca50ed3101bb123b259468d0363b327bf3bc29e13"),
    "room7_cond7_A.mov": ("633f0ea624289c0db3c12da0",
        "5431ea8a42a44565fbe81bc1c6c0c8ce54cadc6c472bd6e88b165edab27e42b0"),
    "room7_cond8_A.mov": ("633f0ea7d5b0100da51f7d3b",
        "fb803fc0cb39f93653a213c0dea9e48edea9880f084f7b5fac7e3289ceed46ae"),
    "room7_cond11_A_left.mov": ("en3cw",
        "136e0836d57661bac47ebc2a57dc1f63668f85c1ba48e69a01c8ecd71ea886db"),
    "room7_cond12_A_right.mov": ("633f0ebaec7f3f0d7af5fa74",
        "840a50f888b5d2fea02cc4dbc63c8c0baa23899de2db9fdcd713fb1cf72959bd"),
    "room7_cond13_A_left.mov": ("633f0ebd31d6530d402ddb6b",
        "c97541adb2410b81550138e80114aace0946e6608dd687fda48955a1692610ff"),
    "room7_cond14_A_right.mov": ("633f0ec10db48e0caae12148",
        "82d2e6634b2b9ec32be4b4e50e240bbb1554466731abb82b22f708750e215d94"),
    "room8_cond7_A.mov": ("633f0ee524289c0daec130d2",
        "d4f6edb412b78c3ee0c815ac6c23d1bf55dd0cadd1853134829add856e1bf48f"),
    "room8_cond8_A.mov": ("633f0eed31d6530d402ddc32",
        "72a2229b789480b0fbbad89e4569e5316368ef18917270f48f8724b4a19916e5"),
    "room8_cond11_A_left.mov": ("633f0ef70db48e0cd5e10f5e",
        "3ce9905b1250d6acf15b5b6e899211286bfbcd070f0ce4f30ad8c55a4d80da48"),
    "room8_cond12_A_right.mov": ("633f0efb31d6530d402ddc6a",
        "bca90934fc61812e2ae6bafbe1b5861624cadf5dcf32ca525bbe5da8aeafc06d"),
    "room8_cond13_A_left.mov": ("633f0f000db48e0cc3e11b00",
        "8ab113258cb4785c5ae3e4c7a92b0171ea437eac1604c38fa4d2b9f33ac9d9b7"),
    "room8_cond14_A_right.mov": ("633f0f02d5b0100da11f800f",
        "174fb9f99f8ff1d64fd75a799e65894e7cf702516de608af7601aa9eb58f264e"),
}
OSF_STIMULI = "https://api.osf.io/v2/nodes/6mbrc/files/osfstorage/633f0cd4d5b0100d8b1f98e8/?page[size]=100"


def osf_names():
    """Names of all movies in the experiment's stimulus folder on OSF."""
    out, u = set(), OSF_STIMULI
    while u:
        d = json.loads(fetch(u))
        out |= {x["attributes"]["name"] for x in d["data"]}
        u = d["links"].get("next")
    return out


def movie(name, tries=3):
    """Frames of a stimulus movie (every 4th pixel), from OSF, checked against its sha256."""
    import av
    osf, sha = MOVIES[name]
    b = fetch(f"https://osf.io/download/{osf}/", tries)
    if hashlib.sha256(b).hexdigest() != sha:
        raise ValueError(f"{name} is not the pinned file")
    return np.stack([f.to_ndarray(format="rgb24")[::4, ::4] for f in av.open(io.BytesIO(b)).decode(video=0)])


def camera_motion(frames):
    """Camera motion of a movie from the optical flow between successive frames, fitted by least squares as a shift and
    a scale: the summed horizontal shift of the picture in frame widths (positive is rightward, a left turn) and the
    summed scale (positive is expansion, moving forward) [standard]."""
    G = [ndimage.gaussian_filter(f.mean(-1), 2) for f in frames.astype(float)]
    shift = scale = 0.0
    for a, b in zip(G[:-1], G[1:]):
        gy, gx = np.gradient((a + b) / 2)
        h, w = a.shape
        y, x = np.mgrid[:h, :w]
        k = (slice(4, -4), slice(4, -4))
        X = np.c_[gx[k].ravel(), gy[k].ravel(), (gx * (x - w / 2) + gy * (y - h / 2))[k].ravel()]
        p = np.linalg.lstsq(X, -(b - a)[k].ravel(), rcond=None)[0]
        shift, scale = shift + p[0] / w, scale + p[2]
    return shift, scale


def header_of(files, name):
    """NIfTI header of a file of the dataset, from the first 64 kB."""
    r = urllib.request.Request(files[name]["urls"][0], headers={"Range": "bytes=0-65535"})
    raw = zlib.decompressobj(31).decompress(urllib.request.urlopen(r, timeout=120).read())
    return nib.Nifti1Header.from_fileobj(io.BytesIO(raw[:352]), check=False)


# --- every reading, and the variants shown next to them ---
GRID = dict(smoothing=SMOOTHINGS, motion=MOTIONS, comps=COMPS, duration=DURATIONS, oneback=ONEBACK, rank=RANKS,
            evc=EVCS, rooms=ROOM_MODELS)
READINGS = [dict(zip(GRID, v)) for v in itertools.product(*GRID.values())]
VARIANTS = [                                                        # name, reading, other options
    ("largest 3D blob, cut 10 mm around the parcel", dict(rule="cut10"), {}),
    ("all voxels at p < 0.001 in the enlarged parcel", dict(rule="enlarged"), {}),
    ("the published parcel", dict(rule="parcel"), {}),
    ("each condition pair counted once", {}, dict(pairs_once=True)),
    ("participants kept with fewer than 50 voxels", {}, dict(min_voxels=1)),
    ("onsets aligned to V1", {}, dict(source="aligned")),
    ("onsets aligned to V1, five CompCor components", dict(comps="five"), dict(source="aligned")),
]


# Claims that use the door side of a turn, and so depend on the sides of codes 12 and 14.
DOOR_CLAIMS = ("fig3b-egomotion-generalize-opa-ppa", "fig3b-egomotion-generalize-mpa-absent",
               "fig3b-egomotion-generalize-regions-no-difference", "fig3b-egomotion-generalize-evc-absent",
               "fig3b-egomotion-opa-evc-no-difference", "fig6b-conflict-opa-ppa", "fig6b-conflict-mpa-evc-absent",
               "fig6b-conflict-regions-no-difference", "fig6c-contralateral-opa", "fig6c-ipsilateral-opa-absent",
               "fig6c-contralateral-ppa-mpa", "fig6c-ipsilateral-ppa-mpa-absent", "fig6c-field-by-region-absent",
               "fig6c-contralateral-evc-reversed", "fig6c-ipsilateral-evc-absent", "supp-consistent-overall-regions",
               "supp-consistent-overall-opa-evc")


def evaluate(S, reading, seed=0, **kw):
    """(measures, judgement) for one reading; seed 1 to 4 takes the other registration seeds."""
    d = {s: o["seeds"][seed - 1] for s, o in S.items()} if seed else S
    M = measures(d, reading, **kw)
    return M, judge(M)
