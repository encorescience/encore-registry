"""Loading and measures for OpenNeuro ds002311 (Poppenk & Norman 2017).

Where each parameter comes from:
- "criterion": the claim's criterion in claims/poppenk-2017.yaml, which cites the paper or the toolbox;
- "paper": the passage named (doi:10.1162/jocn_a_01132);
- "substitute": a step the paper made with FreeSurfer v5.1 or AFNI, which cannot be installed from a
  locked Python environment, made here another way;
- "standard": a usual choice for a detail that is not expected to change a result.

Files are read into memory from the address the archive pins to the snapshot; nothing is written to disk.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_v, "1")      # one thread per process; subjects run in four processes

import gzip
import hashlib
import io
import itertools
import re
import time
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import ndimage, optimize

DATASET, TAG = "ds002311", "1.1.0"
API = "https://openneuro.org/crn/graphql"
SUBJECTS = [f"{i:02d}" for i in range(1, 24)]
RUNS = [("loc", 1), ("mot", 1), ("mot", 2), ("mot", 3), ("prememory", 1), ("postmemory", 1)]
TR = 2.0                                # s; paper, fMRI data collection (the JSON of three of the four tasks says 1)
FSAVERAGE_URL = "https://osf.io/download/3bxqt/?revision=2"
FSAVERAGE_MD5 = "5133fe92b7b8f03ae19219d5f46e4177"


# ---------------------------------------------------------------- reading

def fetch(url, tries=5):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=300)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def list_files(tag=TAG):
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    r = requests.post(API, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def func_name(sub, task, run, kind):
    r = f"_run-{run:02d}" if task == "mot" else ""
    return f"sub-{sub}/func/sub-{sub}_task-{task}{r}_{kind}"


def load_events(files):
    """All trials of all subjects. `rt_raw` is the file's value, `rt` is in ms (see `rt_ms`)."""
    def one(key):
        s, (task, run) = key
        b = fetch(files[func_name(s, task, run, "events.tsv")]["urls"][0])
        t = pd.read_csv(io.BytesIO(b), sep="\t", na_values=["n/a"], keep_default_na=False)
        t.insert(0, "sub", s)
        return t.assign(task=task, run=run, trial=np.arange(len(t)))
    with ThreadPoolExecutor(12) as ex:
        ev = pd.concat(ex.map(one, [(s, r) for s in SUBJECTS for r in RUNS]), ignore_index=True)
    ev["cue"] = ~ev.cond.str.startswith("lure")
    ev["targets"] = np.where(ev.cond.str.contains("hard"), 5, np.where(ev.cond == "omit", 0, 1))
    ev["answered"] = ev.resp.notna()
    ev = ev.rename(columns={"rt": "rt_raw"})
    ev["rt"] = rt_ms(ev.rt_raw)
    return ev


def rt_ms(rt):
    """RT in ms. Values above 10,000 are in microseconds: see the notebook's `finding-rt-units`."""
    return rt.where(~(rt > 10000), rt / 1000.0)


def load_nii(files, name):
    img = nib.Nifti1Image.from_bytes(gzip.decompress(fetch(files[name]["urls"][0])))
    return np.asanyarray(img.dataobj), img.affine


def damaged(files, name, n=200_000):
    """True when the byte 0x20 is absent from the first 200 kB of a gzip file, where hundreds are expected (the
    notebook's `finding-damaged-gzip` gives the rate in readable files)."""
    r = requests.get(files[name]["urls"][0], headers={"Range": f"bytes=0-{n - 1}"}, timeout=120)
    r.raise_for_status()
    return r.content.count(b" ") == 0


def scan(files, name):
    """Reads a whole file as a stream: its size, how many bytes are 0x20, and whether its MD5 is the one the archive lists."""
    md5, spaces, size = hashlib.md5(), 0, 0
    with requests.get(files[name]["urls"][0], stream=True, timeout=300) as r:
        r.raise_for_status()
        for x in r.iter_content(1 << 20):
            md5.update(x)
            spaces += x.count(b" ")
            size += len(x)
    return dict(size=size, spaces=spaces, md5_ok=md5.hexdigest() in files[name]["id"])


def header(files, name):
    """Shape and grid spacing (mm, and the time step in s) from the NIfTI header, which starts the file and can be
    read in the damaged files too."""
    r = requests.get(files[name]["urls"][0], headers={"Range": "bytes=0-19999"}, timeout=120)
    r.raise_for_status()
    b = zlib.decompressobj(31).decompress(r.content, 400)
    return tuple(np.frombuffer(b[42:50], "<i2").tolist()), tuple(np.frombuffer(b[80:96], "<f4").round(2).tolist())


# ---------------------------------------------------------------- statistics

OFFSETS = (0, 1000, 2000, 3000, 4000)     # added to a claim's seed for the protocol's five


def seed(claim, k=0):
    """The protocol's seed for a claim; k = 1000, 2000, ... for the check of the seeds."""
    return zlib.crc32(f"poppenk-2017/{claim}".encode()) + k


def bsr(d, sd, n=10000):
    """Bootstrap ratio (paper, Significance testing): mean over participants divided by the standard
    deviation of that mean in 10,000 resamples of the participants with replacement."""
    d = np.asarray(d, float)
    rng = np.random.default_rng(sd)
    return d.mean() / d[rng.integers(0, len(d), (n, len(d)))].mean(1).std()


def bsr5(d, claim):
    """The ratio under the claim's seed and the four further seeds the protocol asks for."""
    return [bsr(d, seed(claim, k)) for k in OFFSETS]


# ---------------------------------------------------------------- residual motion

def _rot(p):
    a, b, c = p
    ca, sa, cb, sb, cc, sc = np.cos(a), np.sin(a), np.cos(b), np.sin(b), np.cos(c), np.sin(c)
    rx = np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]])
    ry = np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]])
    rz = np.array([[cc, -sc, 0], [sc, cc, 0], [0, 0, 1]])
    return rz @ ry @ rx


class Rigid:
    """Rigid-body alignment of volumes to a reference by Gauss-Newton on the squared difference
    (standard). `fit` returns (rx, ry, rz in radians, tx, ty, tz in mm) about the brain's centre."""

    def __init__(self, ref, zooms, smooth=1.0):
        self.z = np.asarray(zooms, float)
        self.smooth = smooth
        r = ndimage.gaussian_filter(ref.astype(np.float32), smooth)
        m = ndimage.binary_erosion(r > 0.35 * np.percentile(r, 98), iterations=1)
        m[:3], m[-3:], m[:, :3], m[:, -3:], m[:, :, :3], m[:, :, -3:] = 0, 0, 0, 0, 0, 0
        idx = np.argwhere(m)[::3]
        self.vox = idx.T.astype(float)
        self.mm = (idx * self.z).T
        self.c = self.mm.mean(1, keepdims=True)
        g = [np.gradient(r, axis=k)[tuple(idx.T)] / self.z[k] for k in range(3)]
        x = self.mm - self.c
        self.J = np.stack([g[2] * x[1] - g[1] * x[2], g[0] * x[2] - g[2] * x[0],
                           g[1] * x[0] - g[0] * x[1], g[0], g[1], g[2]], 1)
        self.r = r[tuple(idx.T)]
        self.pinv = np.linalg.pinv(self.J)

    def fit(self, vol, iters=6):
        v = ndimage.gaussian_filter(vol.astype(np.float32), self.smooth)
        R, t = np.eye(3), np.zeros((3, 1))
        for _ in range(iters):
            q = (R @ (self.mm - self.c) + t + self.c) / self.z[:, None]
            s = ndimage.map_coordinates(v, q, order=1, mode="nearest")
            s = s * (self.r @ s) / (s @ s)
            dp = self.pinv @ (self.r - s)
            R, t = _rot(dp[:3]) @ R, t + dp[3:, None]
        ang = np.array([np.arctan2(R[2, 1], R[2, 2]), -np.arcsin(R[2, 0]), np.arctan2(R[1, 0], R[0, 0])])
        return np.r_[ang, t[:, 0]]

    def sample(self, vol, p, vox):
        """The aligned volume's values at the voxels `vox` (3 x n), by cubic interpolation."""
        q = (_rot(p[:3]) @ (vox * self.z[:, None] - self.c) + p[3:, None] + self.c) / self.z[:, None]
        return ndimage.map_coordinates(vol.astype(np.float32), q, order=3, mode="nearest")


def displacement(p, radius=50.0):
    """Framewise size of a rigid transform in mm (sum of absolute shifts, rotations on a 50 mm sphere)."""
    p = np.atleast_2d(p)
    return np.abs(p[:, 3:]).sum(1) + radius * np.abs(p[:, :3]).sum(1)


# ---------------------------------------------------------------- the recall mask

# criterion, classifier-above-chance, reading (3): labels behind the paper's named gyri
DK = {"precuneus": [25], "fusiform": [7], "parahippocampal": [16], "inferior frontal": [18, 19, 20],
      "cingulate": [2, 10, 23, 26], "inferior parietal": [8], "superior parietal": [29]}
DESTRIEUX = {"precuneus": [30], "fusiform": [21], "parahippocampal": [23], "inferior frontal": [12, 13, 14],
             "cingulate": [6, 7, 8, 9, 10], "inferior parietal": [25, 26], "superior parietal": [27]}
# FreeSurfer's labels for no tissue, white matter, ventricles, CSF, vessels and choroid plexus. A grey-matter voxel that
# lands on one of these takes the nearest grey label; one on the hippocampus, thalamus or cerebellum keeps its own.
NOT_GREY = [0, 2, 4, 5, 7, 14, 15, 24, 30, 31, 41, 43, 44, 46, 62, 63, 72, 77, 80, 85, 251, 252, 253, 254, 255]
ATLASES = {"DK": ("aparc+aseg", DK, 1000, 2000), "Destrieux": ("aparc.a2009s+aseg", DESTRIEUX, 11100, 12100)}


def load_fsaverage():
    """FreeSurfer's average subject with its two parcellations, as MNE-Python distributes it."""
    b = fetch(FSAVERAGE_URL)
    assert hashlib.md5(b).hexdigest() == FSAVERAGE_MD5
    z = zipfile.ZipFile(io.BytesIO(b))
    out = {}
    for k in ("T1", "brainmask", "aparc+aseg", "aparc.a2009s+aseg"):
        img = nib.MGHImage.from_bytes(gzip.decompress(z.read(f"fsaverage/mri/{k}.mgz")))
        out[k] = (np.asarray(img.dataobj).astype(np.float32), img.affine)
    return out


def seed_registration(k):
    """ANTs draws at random when it samples the images. Its seed is that of classifier-above-chance, on which every
    claim that uses the mask depends, plus one of the protocol's five offsets (31 bits, as ANTs takes no more)."""
    import ants
    ants.config.set_ants_deterministic(True, seed("classifier-above-chance", k) % 2 ** 31)


def _ants(data, affine):
    import ants
    a = np.diag([-1, -1, 1, 1.0]) @ affine
    sp = np.linalg.norm(a[:3, :3], axis=0)
    return ants.from_numpy(np.asarray(data, dtype=np.float32), origin=a[:3, 3].tolist(), spacing=sp.tolist(),
                           direction=a[:3, :3] / sp)


def _kmeans3(x, iters=30):
    """Centres of three intensity classes (Lloyd's algorithm from the 10th, 50th and 90th percentiles)."""
    x = x[:: max(1, len(x) // 200000)]
    c = np.percentile(x, [10, 50, 90])
    for _ in range(iters):
        k = np.abs(x[:, None] - c).argmin(1)
        c = np.array([x[k == j].mean() for j in range(3)])
    return np.sort(c)


def anatomy(t1, aff, fsavg, k=0, mm=3.0):
    """Grey matter and the two parcellations in the subject's T1 space (substitute for recon-all).

    fsaverage is registered to the T1 (affine, then symmetric diffeomorphic, at 3 mm); its brain mask and labels
    are carried over; the T1 inside the mask is split in three intensity classes, the middle one being grey
    matter; a grey-matter voxel on a label that is not grey (`NOT_GREY`) takes the nearest grey label within 3 mm.
    `labels_zero` holds the rule of this attempt's first version, which filled only voxels labelled 0."""
    import ants
    seed_registration(k)
    fixed = _ants(t1, aff)
    low, mov = (ants.resample_image(x, (mm,) * 3, use_voxels=False, interp_type=0) for x in (fixed, _ants(*fsavg["T1"])))
    reg = ants.registration(low, mov, type_of_transform="SyN", reg_iterations=(40, 20, 10))

    def carry(name):
        return ants.apply_transforms(fixed, _ants(*fsavg[name]), reg["fwdtransforms"],
                                     interpolator="nearestNeighbor").numpy()
    brain = carry("brainmask") > 0
    c = _kmeans3(t1[brain])
    gm = brain & (t1 > c[:2].mean()) & (t1 < c[1:].mean())
    box = tuple(slice(max(a.min() - 4, 0), a.max() + 5) for a in np.nonzero(brain))
    labels, labels_zero = {}, {}
    for name, (vol, _, lh, rh) in ATLASES.items():
        lab = carry(vol).round().astype(np.int32)[box]
        for out, empty in ((labels, np.isin(lab, NOT_GREY)), (labels_zero, lab == 0)):
            if out is labels_zero and k:
                continue
            dist, ind = ndimage.distance_transform_edt(empty, return_indices=True)
            out[name] = np.zeros(t1.shape, np.int32)
            out[name][box] = np.where((dist <= 3) & gm[box], lab[tuple(ind)], 0)
    x, y = low.numpy(), reg["warpedmovout"].numpy()
    score = float(np.corrcoef(x[x > 0], y[x > 0])[0, 1])
    for p in set(reg["fwdtransforms"] + reg["invtransforms"]):
        if os.path.exists(p):
            os.remove(p)
    return dict(brain=brain, labels=labels, labels_zero=labels_zero, reg_r=score, gm=gm, wm=brain & (t1 >= c[1:].mean()))


class Coregister:
    """Rigid EPI-to-T1 alignment by mutual information (standard), maximized with Powell's method from several starts.

    The images are compared at the EPI's voxels, over the head and its surroundings. The starts are the position the
    two headers give and `STARTS` displacements of it by up to 8 mm and 8 degrees; the best is refined with every
    voxel. The random displacements have the seed of classifier-above-chance. A transform is a 4 x 4 matrix, EPI
    world to T1 world (RAS, mm)."""
    STARTS = 4

    def __init__(self, t1, aff, brain, epi_aff, mean_epi):
        img = ndimage.gaussian_filter(t1 * ndimage.binary_dilation(brain, iterations=2), 1.0)
        self.img = np.minimum(img, np.percentile(img[brain], 99.5))
        self.inv = np.linalg.inv(aff)
        head = ndimage.binary_opening(mean_epi > 0.2 * np.percentile(mean_epi, 98), iterations=2)
        self.head = ndimage.binary_dilation(head, iterations=2)
        self.w = nib.affines.apply_affine(epi_aff, np.argwhere(self.head))
        self.c = self.w.mean(0)
        self.bt = np.linspace(0, self.img.max() * 1.001, 33)
        self.load(mean_epi)

    def load(self, mean_epi):
        e = mean_epi[self.head]
        self.e = np.clip(e, 0, np.percentile(e, 99.5))
        self.be = np.linspace(0, self.e.max() * 1.001, 33)

    def matrix(self, p):
        A = np.eye(4)
        A[:3, :3] = _rot(np.radians(p[:3]))
        A[:3, 3] = p[3:] + self.c - A[:3, :3] @ self.c
        return A

    def score(self, E2T, step=1):
        q = nib.affines.apply_affine(self.inv @ E2T, self.w[::step]).T
        h = np.histogram2d(self.e[::step], ndimage.map_coordinates(self.img, q, order=1, mode="constant"), bins=(self.be, self.bt))[0]
        return _mi(ndimage.gaussian_filter(h, 1.0, mode="constant"))

    def climb(self, p, step, xtol):
        r = optimize.minimize(lambda x: -self.score(self.matrix(x), step), p, method="Powell", options=dict(xtol=xtol, ftol=1e-5))
        return -r.fun, r.x

    def fit(self):
        """Returns the matrix, its parameters, and the largest distance (mm, at the head's voxels) between the
        best and the other starts' solutions."""
        rng = np.random.default_rng(seed("classifier-above-chance", 200))
        starts = [np.zeros(6)] + [rng.uniform(-8, 8, 6) for _ in range(self.STARTS)]
        ends = sorted((self.climb(p, 5, 0.05) for p in starts), key=lambda r: -r[0])
        at = [nib.affines.apply_affine(self.matrix(p), self.w[::50]) for _, p in ends]
        spread = [float(np.linalg.norm(a - at[0], axis=1).max()) for a in at[1:]]
        p = self.climb(ends[0][1], 1, 0.02)[1]
        return self.matrix(p), p, spread


def tissue_contrast(mean_epi, epi_aff, an, aff, E2T):
    """A check of the alignment that it does not optimize: grey minus white matter in the mean EPI, in units of their
    spread, at EPI voxels that lie well inside each tissue of the T1. Grey matter is expected to be the brighter in
    T2*-weighted images, but the two are close, and the difference is negative in some participants even with the
    alignment used. So it serves to compare alignments of one participant, not to show that one is right."""
    g, w = (sample_t1(ndimage.gaussian_filter(an[k].astype(np.float32), 1), aff, E2T, epi_aff, mean_epi.shape, 1) > 0.8 for k in ("gm", "wm"))
    a, b = mean_epi[g], mean_epi[w]
    return float((a.mean() - b.mean()) / np.sqrt((a.var() + b.var()) / 2))


def ants_epi_to_t1(mean_epi, epi_aff, t1, aff, brain, k=0):
    """The rigid alignment of this attempt's first version (ANTs, Mattes mutual information from a random sample of
    voxels), kept only to show how it compares: its result moves by millimetres with the seed."""
    import ants
    seed_registration(k)
    fixed, mov = _ants(t1 * ndimage.binary_dilation(brain, iterations=2), aff), _ants(mean_epi, epi_aff)
    reg = ants.registration(mov, fixed, type_of_transform="Rigid", aff_metric="mattes")
    tx = ants.read_transform(reg["fwdtransforms"][0])
    M = np.asarray(tx.parameters[:9]).reshape(3, 3)
    c, t = np.asarray(tx.fixed_parameters), np.asarray(tx.parameters[9:])
    A = np.eye(4)
    A[:3, :3], A[:3, 3] = M, t + c - M @ c          # maps points of the fixed image (EPI) to the T1, LPS
    F = np.diag([-1, -1, 1, 1.0])
    for p in set(reg["fwdtransforms"] + reg["invtransforms"]):
        if os.path.exists(p):
            os.remove(p)
    return F @ A @ F


def sample_t1(vol, aff, E2T, epi_aff, shape, order=0):
    """Values of a T1-space volume at the centre of every EPI voxel."""
    ijk = np.indices(shape).reshape(3, -1)
    q = np.linalg.inv(aff) @ E2T @ epi_aff @ np.vstack([ijk, np.ones(ijk.shape[1])])
    return ndimage.map_coordinates(vol, q[:3], order=order, mode="constant").reshape(shape)


def _mi(h):
    p = h / h.sum()
    px, py = p.sum(1, keepdims=True), p.sum(0, keepdims=True)
    k = p > 0
    return float((p[k] * np.log(p[k] / (px @ py)[k])).sum())


def anatomy_from_epi(mean_epi, epi_aff, fsavg, k=0):
    """The two parcellations carried from fsaverage straight to the mean EPI, for participants whose T1w file
    cannot be read. No tissue split is possible (grey and white matter are about as bright in the mean EPI), so a
    voxel of the head whose label is not grey takes the nearest grey label within 4 mm. The mask is larger and coarser
    than one from the T1, and covers white matter and fluid (the notebook gives their overlap where both exist)."""
    import ants
    seed_registration(k)
    fixed = _ants(mean_epi, epi_aff)
    t1, aff = fsavg["T1"]
    mov = ants.resample_image(_ants(t1 * (fsavg["brainmask"][0] > 0), aff), (2.0,) * 3, use_voxels=False, interp_type=0)
    head = mean_epi > 0.35 * np.percentile(mean_epi, 98)
    head = ndimage.binary_fill_holes(ndimage.binary_opening(head, iterations=2))
    reg = ants.registration(_ants(mean_epi * head, epi_aff), mov, type_of_transform="SyNBold")
    labels = {}
    for a, v in ATLASES.items():
        lab = ants.apply_transforms(fixed, _ants(*fsavg[v[0]]), reg["fwdtransforms"],
                                    interpolator="nearestNeighbor").numpy().round().astype(np.int32)
        dist, ind = ndimage.distance_transform_edt(np.isin(lab, NOT_GREY), return_indices=True,
                                                   sampling=nib.affines.voxel_sizes(epi_aff))
        labels[a] = np.where((dist <= 4) & head, lab[tuple(ind)], 0)
    for p in set(reg["fwdtransforms"] + reg["invtransforms"]):
        if os.path.exists(p):
            os.remove(p)
    return labels


def dice(a, b):
    return 2 * float((a & b).sum()) / float(a.sum() + b.sum())


def recall_mask(labels, atlas):
    _, regions, lh, rh = ATLASES[atlas]
    ids = [b + i for v in regions.values() for i in v for b in (lh, rh)]
    return np.isin(labels, ids)


# ---------------------------------------------------------------- time series

def highpass(X, fwhm=160.0):
    """Gaussian-weighted local-line high-pass filter (paper: "high-pass filter (full-width half maximum =
    160 s)"; the local line is that of FSL's temporal filter, standard). Keeps each voxel's mean. X: time x voxels."""
    n = len(X)
    t = np.arange(n) * TR
    s = fwhm / np.sqrt(8 * np.log(2))
    d = t[None] - t[:, None]
    w = np.exp(-0.5 * (d / s) ** 2)
    s0, s1, s2 = w.sum(1), (w * d).sum(1), (w * d * d).sum(1)
    S = w * (s2[:, None] - s1[:, None] * d) / (s0 * s2 - s1 ** 2)[:, None]
    return X - S @ X + X.mean(0)


def despike(X, c1=2.5, c2=4.0, iters=12):
    """AFNI 3dDespike's rule (substitute for the program): an L1 fit of a quadratic and NT/30 pairs of
    sinusoids, then residuals beyond c1 = 2.5 scaled MADs squeezed below c2 = 4 with a tanh (its defaults).
    The L1 fit is made by iteratively reweighted least squares. Returns the series and the share changed."""
    n, nv = X.shape
    t = np.linspace(-1, 1, n)
    k = np.arange(1, n // 30 + 1)
    ph = np.pi * np.outer(np.arange(n) * 2.0 / n, k)
    B = np.linalg.qr(np.column_stack([np.ones(n), t, t ** 2, np.sin(ph), np.cos(ph)]))[0]
    q = B.shape[1]
    BB = (B[:, :, None] * B[:, None, :]).reshape(n, -1)
    beta = B.T @ X
    for _ in range(iters):
        r = X - B @ beta
        w = 1.0 / np.maximum(np.abs(r), 1e-2 * np.abs(r).mean(0) + 1e-6)
        A = (w.T @ BB).reshape(nv, q, q)
        beta = np.linalg.solve(A, (B.T @ (w * X)).T[:, :, None])[:, :, 0].T
    r = X - B @ beta
    sig = np.sqrt(np.pi / 2) * np.median(np.abs(r - np.median(r, 0)), 0) + 1e-9
    s = r / sig
    big = np.abs(s) > c1
    s2 = np.sign(s) * (c1 + (c2 - c1) * np.tanh((np.abs(s) - c1) / (c2 - c1)))
    return np.where(big, X - r + s2 * sig, X), float(big.mean())


# ---------------------------------------------------------------- one participant's images

UNWARP = (-0.004, -0.002, 0.0, 0.002, 0.004)     # voxels per rad/s tried in the distortion check


def distortion_check(co, p, mean_epi, fmap):
    """Mutual information of the mean EPI with the T1 after shifting it along the phase-encoding axis (second axis) in
    proportion to the fieldmap, realigned each time from the solution `p`. A peak at 0 means that the deposited
    images need no further correction."""
    f = np.where(co.head, fmap - np.median(fmap[co.head]), 0)
    f = ndimage.gaussian_filter(f, 0.7)
    grid = np.indices(mean_epi.shape).astype(float)
    out = []
    for s in UNWARP:
        g = grid.copy()
        g[1] += s * f
        co.load(ndimage.map_coordinates(mean_epi, g, order=3))
        out.append(co.climb(p, 2, 0.05)[0])
    co.load(mean_epi)
    return out


def subject_series(sub, files, fsavg):
    """Filtered and despiked time series of the recall masks' voxels for the six runs, in two versions
    (`aligned`: every volume realigned to the mean of the localizer run; `deposited`: as in the files), and checks."""
    out = dict(sub=sub, checks={}, unreadable=[])
    if damaged(files, func_name(sub, "loc", 1, "bold.nii.gz")):
        out["unreadable"].append("loc 1")                   # nothing to train the classifier on
        return out
    try:
        t1, aff = load_nii(files, f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz")
        t1 = t1.astype(np.float32)
        anats = [anatomy(t1, aff, fsavg, k) for k in OFFSETS]
        out["reg_r"] = [an["reg_r"] for an in anats]
    except zlib.error:
        t1 = None
        out["unreadable"].append("T1w")
    try:
        fmap, fa = load_nii(files, f"sub-{sub}/fmap/sub-{sub}_fieldmap.nii.gz")
        fmap = fmap.astype(np.float32)
        out["fmap_range"] = [float(fmap.min()), float(fmap.max())]
    except zlib.error:
        fmap = None
        out["unreadable"].append("fieldmap")
    runs, blank = {"aligned": {}, "deposited": {}}, None
    for task, run in RUNS:
        try:
            d, ea = load_nii(files, func_name(sub, task, run, "bold.nii.gz"))
        except zlib.error:
            out["unreadable"].append(f"{task} {run}")
            continue
        mean = d.mean(-1, dtype=np.float64).astype(np.float32)
        if task == "loc":                                   # the first functional run (Phase 3)
            out["epi_affine"] = ea
            masks = []
            for k in (OFFSETS if t1 is None else OFFSETS[:1]):
                epi = anatomy_from_epi(mean, ea, fsavg, k)
                masks.append({a: recall_mask(epi[a], a) for a in ATLASES})
            zero = masks[0]
            if t1 is not None:
                from_epi = masks[0]
                an = anats[0]
                co = Coregister(t1, aff, an["brain"], ea, mean)     # one alignment serves the masks of every seed, so its error is not in their range
                E2T, p, spread = co.fit()
                first_version = [ants_epi_to_t1(mean, ea, t1, aff, anats[i]["brain"], OFFSETS[i]) for i in (0, 1)]
                w = co.w[::50]
                far = lambda A, B: float(np.linalg.norm(nib.affines.apply_affine(A, w) - nib.affines.apply_affine(B, w), axis=1).max())
                out["coreg"] = dict(mi=co.score(E2T), mi_header=co.score(np.eye(4)), mi_ants=[co.score(E) for E in first_version],
                                    contrast=tissue_contrast(mean, ea, an, aff, E2T), contrast_header=tissue_contrast(mean, ea, an, aff, np.eye(4)),
                                    contrast_ants=[tissue_contrast(mean, ea, an, aff, E) for E in first_version],
                                    spread=spread, ants_apart=far(*first_version), from_header=far(E2T, np.eye(4)))
                to_epi = lambda labels: {a: recall_mask(sample_t1(labels[a], aff, E2T, ea, mean.shape), a) for a in ATLASES}
                masks = [to_epi(an["labels"]) for an in anats]
                zero = to_epi(anats[0]["labels_zero"])
                if fmap is not None:
                    out["unwarp_mi"] = distortion_check(co, p, mean, sample_t1(fmap, fa, np.eye(4), ea, mean.shape, 1))
                out["dice_epi_t1"] = dice(masks[0]["DK"], from_epi["DK"])
                del anats, an, co
            out["dice_seeds"] = [min(dice(masks[0][a], m[a]) for a in ATLASES) for m in masks[1:]]
            out["dice_pairs"] = [min(dice(a[k], b[k]) for k in ATLASES) for a, b in itertools.combinations(masks, 2)]
            union = np.logical_or.reduce([m[a] for m in masks + [zero] for a in ATLASES])
            first = np.logical_or.reduce(list(masks[0].values()))[union]
            vox = np.argwhere(union).T.astype(float)
            rigid = Rigid(mean, nib.affines.voxel_sizes(ea))
            out["qc"] = dict(mean=mean, masks=[masks[0]["DK"], masks[1 + int(np.argmin(out["dice_seeds"]))]["DK"]])
        n = d.shape[-1]
        p = np.zeros((n, 6))
        A = np.zeros((n, vox.shape[1]))
        for i in range(n):
            p[i] = rigid.fit(d[..., i], iters=4)
            A[i] = rigid.sample(d[..., i], p[i], vox)
        X = d[union].T.astype(np.float64)
        z = np.abs(np.fft.rfft(X - X.mean(0), axis=0)) ** 2
        fr = np.fft.rfftfreq(n, TR)
        b = (X == 0).any(0) | (X.std(0) == 0)
        blank = b if blank is None else blank | b
        out["checks"][task, run] = dict(
            volumes=n, dtype=str(d.dtype), minimum=float(d.min()), motion=p,
            fractional=bool((d[..., 5] % 1 != 0).any()), same_affine=bool(np.allclose(ea, out["epi_affine"])),
            slow_share=float(z[(fr > 0) & (fr < 1 / 160)].sum() / z[1:].sum()))
        del d, z
        for k, v in (("aligned", A), ("deposited", X[:, first])):
            Y, changed = despike(highpass(v))
            runs[k][task, run] = Y.astype(np.float32)
            out["checks"][task, run]["despiked_" + k] = changed
    keep = ~blank
    out["dropped"] = int((blank & masks[0]["DK"][union]).sum())
    out["masks"] = [{a: m[a][union][keep] for a in ATLASES} for m in masks]
    out["zero"] = {a: zero[a][union][keep] for a in ATLASES}
    out["runs"] = {"aligned": {r: v[:, keep] for r, v in runs["aligned"].items()},
                   "deposited": {r: v[:, keep[first]] for r, v in runs["deposited"].items()}}
    out["first"] = first[keep]              # the voxels of the first seed's masks, the columns of "deposited"
    return out


# ---------------------------------------------------------------- the classifier

SHIFT = 2                                # volumes; paper, Classifier training ("four seconds (i.e., two TRs)")
ON_SCREEN = 9                            # volumes; criterion: the word is on screen 18 s
SCALINGS = ("mean kept", "mean removed", "z-scored")     # criterion, reading (2)
LAGS = range(-10, 13)
SPAN = {"loc": (-3, 13), "mot": (-3, 13), "prememory": (-2, 9), "postmemory": (-2, 9)}
# An MOT trial starts on a volume; the word appears 2 s later (paper, Phase 1), and the probe, which is what the
# events files time, 20 s after the start. In the memory tests the cue appears at the start of the trial, about
# 8 s before the choice that the files time (paper, Phases 4 and 6).
CUE_LEAD = {"loc": 18.0, "mot": 18.0, "prememory": 8.0, "postmemory": 8.0}


def cue_volume(ev):
    """Index of the volume on which each trial's word appears (nearest volume)."""
    return np.round((ev.onset - ev.task.map(CUE_LEAD)) / TR).astype(int).to_numpy()


def ridge(X, y, lam=1.0):
    """Weights of a ridge regression without intercept (train_ridge.m), solved in its dual form. With targets
    1/0 for cue and 0/1 for lure, cue output minus lure output is the output of one regression on +1/-1."""
    K = X @ X.T
    K[np.diag_indices_from(K)] += lam
    return X.T @ np.linalg.solve(K, y)


def scale(X, how):
    if how == "mean kept":
        return X
    X = X - X.mean(0)
    return X if how == "mean removed" else X / X.std(0, ddof=1)


def folds_in_order(kind):
    """Fold of each trial: its rank among the trials of its type, in order of presentation (criterion)."""
    return pd.Series(kind).groupby(kind).cumcount().to_numpy()


def cross_validate(X, start, y, fold, span=None):
    """Held-out evidence for associative recall. Returns trials x 9 volumes and, with `span`, the held-out
    timecourse of each trial around the word's onset."""
    vols = start[:, None] + SHIFT + np.arange(ON_SCREEN)
    ok = (vols >= 0) & (vols < len(X))
    G = X @ X.T                                     # one kernel serves every fold
    out = np.full(vols.shape, np.nan)
    tc = None if span is None else np.full((len(start), span[1] - span[0]), np.nan)
    for f in np.unique(fold):
        tr, te = fold != f, np.where(fold == f)[0]
        v = vols[tr][ok[tr]]
        t = np.repeat(y[tr], ON_SCREEN).reshape(-1, ON_SCREEN)[ok[tr]]
        a = np.linalg.solve(G[np.ix_(v, v)] + np.eye(len(v)), t)
        e = G[:, v] @ a
        for i in te:
            out[i, ok[i]] = e[vols[i, ok[i]]]
            if span is not None:
                w = start[i] + np.arange(*span)
                g = (w >= 0) & (w < len(X))
                tc[i, g] = e[w[g]]
    return out, tc


def classify(ser, ev, n_random=20):
    """All classifier readings for one participant. Returns a dict keyed (version, atlas, scaling), where version is
    0, 1000, ... for the realigned images with the mask of that registration seed, or, with the first seed,
    "deposited" for the images as in the files and "zero" for the mask of the first version's rule for labels."""
    ev = ev[ev["sub"] == ser["sub"]]
    loc = ev[ev.task == "loc"].sort_values("trial")
    y = np.where(loc.cue, 1.0, -1.0)
    kind = loc.cond.to_numpy()
    start = cue_volume(loc)
    fold = folds_in_order(kind)
    out = {}
    sets = [(k, "aligned", m) for k, m in zip(OFFSETS, ser["masks"])]
    sets.append(("zero", "aligned", ser["zero"]))
    sets.append(("deposited", "deposited", {a: m[ser["first"]] for a, m in ser["masks"][0].items()}))
    for ver, images, masks in sets:
        for atlas, m in masks.items():
            for how in SCALINGS:
                L = scale(ser["runs"][images]["loc", 1][:, m].astype(np.float64), how)
                e, tc = cross_validate(L, start, y, fold, SPAN["loc"])
                r = dict(volume=float((np.sign(e) == y[:, None]).mean()), trial=float((np.sign(e.mean(1)) == y).mean()),
                         heldout=pd.DataFrame(dict(cond=kind, evidence=e.mean(1))), heldout_tc=tc)
                rng = np.random.default_rng(seed("classifier-above-chance", int(ser["sub"])))
                rand = []
                for _ in range(n_random if ver == 0 else 0):
                    g = np.empty(len(kind), int)
                    for c in np.unique(kind):
                        g[kind == c] = rng.permutation(8)
                    q = cross_validate(L, start, y, g)[0]
                    rand.append([(np.sign(q) == y[:, None]).mean(), (np.sign(q.mean(1)) == y).mean()])
                r["random_folds"] = np.array(rand)
                if ver == 0 and atlas == "DK":
                    r["lag"] = [float(np.nanmean(np.where(np.isnan(q := cross_validate(L, start + k, y, fold)[0]), np.nan,
                                                          np.sign(q) == y[:, None]))) for k in LAGS]
                if ver == 0 and atlas == "DK" and how == SCALINGS[0]:   # chance level of the procedure
                    rng = np.random.default_rng(seed("classifier-above-chance", 100 + int(ser["sub"])))
                    r["null"] = []
                    for _ in range(n_random):
                        z = y.copy()
                        for five in (True, False):          # labels shuffled among trials with as many targets
                            i = np.where((loc.targets == 5).to_numpy() == five)[0]
                            z[i] = rng.permutation(z[i])
                        k2 = [f"{u}{v}" for u, v in zip(z, loc.targets)]
                        q = cross_validate(L, start, z, folds_in_order(k2))[0]
                        r["null"].append(float((np.sign(q) == z[:, None]).mean()))
                v = (start[:, None] + SHIFT + np.arange(ON_SCREEN)).ravel()
                w = ridge(L[v], np.repeat(y, ON_SCREEN))
                for (task, run), Z in ser["runs"][images].items():
                    if task == "loc":
                        continue
                    s = scale(Z[:, m].astype(np.float64), how) @ w
                    t = ev[(ev.task == task) & (ev.run == run)].sort_values("trial")
                    lo, hi = SPAN[task]
                    ix = cue_volume(t)[:, None] + np.arange(lo, hi)
                    g = (ix >= 0) & (ix < len(s))
                    r[task, run] = (t.cond.to_numpy(), t.stim.to_numpy(), np.where(g, s[np.clip(ix, 0, len(s) - 1)], np.nan))
                out[ver, atlas, how] = r
    return out


def phase5_values(tc, onset="word", last=9):
    """Trial values for Phase 5 (paper, Classifier output as a dependent measure): the mean from 4 s after TR 0 to TR
    `last`, minus the mean of TR -2 to TR 0. TR 0 is the word's volume, or the trial's start one volume before."""
    z = -SPAN["mot"][0] - (0 if onset == "word" else 1)
    return tc[:, z + 2:z + last + 1].mean(1) - tc[:, z - 2:z + 1].mean(1)


def memory_values(tc, last=4):
    """Trial values for Phases 4 and 6: the mean from TR 2 (4 s) to TR `last`, minus TR 0."""
    z = -SPAN["postmemory"][0]
    return tc[:, z + 2:z + last + 1].mean(1) - tc[:, z]


# ---------------------------------------------------------------- all participants

def locked_curve(ser, ev, key):
    """Mean signal of the DK mask around each trial's word or cue, averaged over trials and standardized."""
    g = ser["runs"]["aligned"][key][:, ser["masks"][0]["DK"]].mean(1)
    t = ev[(ev["sub"] == ser["sub"]) & (ev.task == key[0]) & (ev.run == key[1])]
    ix = cue_volume(t)[:, None] + np.arange(11 if "memory" in key[0] else 16)
    c = g[ix[(ix < len(g)).all(1)]].mean(0)
    return (c - c.mean()) / c.std()


def summarize(ser, ev):
    """What the notebook keeps of a participant: the checks and the classifier's readings."""
    out = {k: v for k, v in ser.items() if k not in ("runs", "masks", "first", "zero")}
    if "masks" in ser:
        out["voxels"] = {a: int(m.sum()) for a, m in ser["masks"][0].items()}
        out["voxels_zero"] = {a: int(m.sum()) for a, m in ser["zero"].items()}
        out["curves"] = {k: locked_curve(ser, ev, k) for k in ser["runs"]["aligned"]}
        out["readings"] = classify(ser, ev)
    return out


_SHARED = {}


def _process(sub):
    t = time.time()
    out = summarize(subject_series(sub, _SHARED["files"], _SHARED["fsavg"]), _SHARED["ev"])
    out["seconds"] = time.time() - t
    return out


def process_all(files, ev, subjects=SUBJECTS, workers=4):
    """Every participant, in four processes (about 2.3 GB each at most)."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    _SHARED.update(files=files, ev=ev, fsavg=load_fsaverage())
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        return dict(zip(subjects, ex.map(_process, subjects)))
