"""Loading and analysis of OPENNEURO:ds000107 (snapshot 00001) for Duncan et al. (2009).

FSL 4.0, which the paper used, cannot be installed from a Python lock file, so its steps are written
here after the publications the paper cites and FSL's documentation. Each parameter's source is given
where it is set: M1 to M7 are the shared methods in the opening comment of claims/duncan-2009.yaml
(which cite the paper); "standard choice" marks a detail that the paper leaves open and that is not
expected to change an outcome; the open details that could change one are run under every reading.

Nothing is written to disk except the small temporary transform files ANTs makes itself.
"""
import gzip
import hashlib
import io
import os
import struct
import time
import zlib
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")
os.environ["ANTS_RANDOM_SEED"] = "1"          # without it ANTs seeds its registration from the clock
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import ndimage, special, stats
from scipy.spatial import cKDTree

DATASET, SNAPSHOT = "ds000107", "00001"
TR = 3.0                    # s; task-onebacktask_bold.json and the paper (Methods, Functional imaging)
N_DISCARD = 2               # M1: first two images of each run discarded
FWHM = 6.0                  # mm; M1
HIGHPASS_S = 100.0          # s; M1 reading (b), the FSL default cut-off
CONDITIONS = ["words", "consonants", "objects", "scrambled"]
# The conditions are named from the stimuli (column "0" of the events files), not from trial_type,
# whose labels are wrong for three of the four codes (see the notebook's data check).
CODE_TO_CONDITION = {"1": "words", "2": "consonants", "3": "objects", "4": "scrambled"}
LABEL_TO_CODE = {"Words": "1", "Objects": "2", "Scrambled objects": "3", "Consonant strings": "4"}
CONTRASTS = {               # weights on CONDITIONS
    "words": [1, 0, 0, 0],                  # [words > fixation], M1
    "objects": [0, 0, 1, -1],               # [objects > scrambled objects], M1
    "objects_words": [-1, 0, 1, 0],         # claims group-ventral-..., group-lateral-objects-over-words
    "words_consonants": [1, -1, 0, 0],      # claim words-over-consonants-group-only
    "objects_fix": [0, 0, 1, 0],            # effect sizes of Figure 2D
}
WHOLE_BRAIN = ["objects_words", "words_consonants"]     # also kept over the brain, at 2 mm
FILTERS = ["none", "hp100"]                 # M1 readings (a) and (b)

# M4: limits of the two masks, mm
BOXES = {"ventral": ((-54, -30), (-70, -45), (-30, -4)), "lateral": ((-56, -33), (-89, -67), (-20, 4))}

# Outside inputs: the MNI-152 template of FSL and the Harvard-Oxford atlas on it, from TemplateFlow's
# versioned bucket. The size and version id pin each.
TEMPLATEFLOW = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_"


# ---------------------------------------------------------------- reading

def _get(url, headers=None):
    for attempt in range(6):
        try:
            r = requests.get(url, headers=headers, timeout=180)
            if r.ok:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(2 ** attempt)
    raise IOError(f"could not read {url}")


def list_files():
    """{filename: record} of the pinned snapshot, from OpenNeuro's API."""
    query = ('query{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true)'
             '{filename size annexed directory id urls}}}' % (DATASET, SNAPSHOT))
    for attempt in range(6):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=120)
        if r.ok and r.json().get("data"):
            break
        time.sleep(2 ** attempt)
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def read_bytes(record):
    """The file's bytes, checked against the checksum in its id."""
    content = _get(record["urls"][0])
    if record["annexed"]:
        assert hashlib.md5(content).hexdigest() == record["id"].split("--")[1].split(".")[0]
    else:
        assert hashlib.sha1(b"blob %d\0" % len(content) + content).hexdigest() == record["id"]
    return content


def gunzip(content):
    """(decompressed bytes, whether they match the CRC-32 stored in the gzip trailer).

    Python's gzip refuses a file whose stored CRC does not match; two BOLD files of the snapshot are so,
    although each has the checksum the archive gives for it.
    """
    start = 10
    if content[3] & 8:
        start = content.index(b"\0", start) + 1
    d = zlib.decompressobj(-15)
    out = d.decompress(content[start:])
    return out, struct.unpack("<I", d.unused_data[:4])[0] == zlib.crc32(out)


def read_nifti(record):
    return nib.Nifti1Image.from_bytes(gunzip(read_bytes(record))[0])


def read_bold(record):
    """(image, data, voxel values repaired, CRC matches). The scanner's values are 0 to 4095; any other
    value is replaced by the mean of the volumes before and after (only the damaged files have any)."""
    raw, ok = gunzip(read_bytes(record))
    im = nib.Nifti1Image.from_bytes(raw)
    d = np.asarray(im.dataobj, np.float32)
    bad = np.argwhere((d < 0) | (d > 4095))
    for x, y, z, t in bad:
        near = [d[x, y, z, q] for q in (t - 1, t + 1, t - 2, t + 2) if 0 <= q < d.shape[3] and 0 <= d[x, y, z, q] <= 4095]
        d[x, y, z, t] = np.mean(near[:2])
    return im, d, bad, ok


def read_template(name, version_id):
    return nib.Nifti1Image.from_bytes(gzip.decompress(_get(f"{TEMPLATEFLOW}{name}?versionId={version_id}")))


def bold_name(sub, run):
    return f"{sub}/func/{sub}_task-onebacktask_run-{run:02d}_bold.nii.gz"


def events_name(sub, run):
    return f"{sub}/func/{sub}_task-onebacktask_run-{run:02d}_events.tsv"


def read_events(record):
    """An events file as it is: onset, trial_type, item, code, key, rt (ms)."""
    d = pd.read_csv(io.BytesIO(read_bytes(record)), sep="\t", dtype=str, keep_default_na=False)
    d = d.rename(columns={"0": "item", "1": "code", "2": "key", "3": "rt"})
    d["onset"] = d.onset.astype(float)
    if "item" not in d:                     # sub-43: only onset, duration and trial_type
        d["item"], d["code"], d["key"], d["rt"] = None, d.trial_type.map(LABEL_TO_CODE), None, None
    d["rt"] = pd.to_numeric(d.rt, errors="coerce")
    d["condition"] = d.code.map(CODE_TO_CONDITION)
    return d


# ---------------------------------------------------------------- first level (M1)

def _rigid(p, centre):
    """4x4 matrix of a rigid motion (3 rotations in rad, 3 translations in voxels) about a centre."""
    cx, sx, cy, sy, cz, sz = np.cos(p[0]), np.sin(p[0]), np.cos(p[1]), np.sin(p[1]), np.cos(p[2]), np.sin(p[2])
    R = (np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
         @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]))
    m = np.eye(4)
    m[:3, :3], m[:3, 3] = R, centre - R @ centre + p[3:]
    return m


def _params(m, centre):
    R = m[:3, :3]
    r = np.array([np.arctan2(-R[1, 2], R[2, 2]), np.arcsin(np.clip(R[0, 2], -1, 1)), np.arctan2(-R[0, 1], R[0, 0])])
    return np.r_[r, m[:3, 3] - centre + R @ centre]


def realign(data, mask, n_iter=12, tol=1e-4):
    """Rigid realignment to the middle volume (MCFLIRT's default reference), voxels isotropic.

    Least squares with a free intensity scale, by inverse compositional Gauss-Newton on images smoothed
    at 4 mm; resampled once with trilinear interpolation. Replaces MCFLIRT (Jenkinson et al. 2002).
    Returns the realigned data and the six parameters per volume (rad, voxels).
    """
    nt = data.shape[3]
    s = 4.0 / 2.3548 / 3.0
    ref = ndimage.gaussian_filter(data[..., nt // 2], s)
    inner = ndimage.binary_erosion(mask, iterations=1)
    inner[:, :, [0, 1, -2, -1]] = False
    x = np.argwhere(inner).astype(np.float64)
    centre = x.mean(0)
    g = np.stack([gr[inner] for gr in np.gradient(ref)], 1)
    d = x - centre
    f = ref[inner]
    J = np.column_stack([g[:, 2] * d[:, 1] - g[:, 1] * d[:, 2], g[:, 0] * d[:, 2] - g[:, 2] * d[:, 0],
                         g[:, 1] * d[:, 0] - g[:, 0] * d[:, 1], g, f])
    H = np.linalg.inv(J.T @ J) @ J.T
    xh = np.column_stack([x, np.ones(len(x))]).T
    grid = np.indices(data.shape[:3]).reshape(3, -1)
    grid = np.vstack([grid, np.ones(grid.shape[1])])
    out, params = np.empty(data.shape, np.float32), np.zeros((nt, 6))
    order = list(range(nt // 2, nt)) + list(range(nt // 2 - 1, -1, -1))
    m = np.eye(4)
    for t in order:
        if t == nt // 2 - 1:
            m = np.eye(4)
        v = ndimage.gaussian_filter(data[..., t], s)
        for _ in range(n_iter):
            w = ndimage.map_coordinates(v, (m @ xh)[:3], order=1, mode="nearest")
            step = H @ (w - f)
            m = m @ np.linalg.inv(_rigid(step[:6], centre))
            if np.abs(step[:6] * np.r_[[20] * 3, [1] * 3]).max() < tol * 10:
                break
        params[t] = _params(m, centre)
        out[..., t] = ndimage.map_coordinates(data[..., t], (m @ grid)[:3], order=1, mode="nearest").reshape(data.shape[:3])
    return out, params


def brain_mask_epi(mean):
    """Largest component above a threshold (Otsu on the mean image), closed and filled; replaces BET."""
    v = ndimage.gaussian_filter(mean, 0.7)
    h, e = np.histogram(v, 256)
    c = (e[:-1] + e[1:]) / 2
    w1, m1 = np.cumsum(h), np.cumsum(h * c)
    w2 = w1[-1] - w1
    with np.errstate(all="ignore"):
        between = w1 * w2 * (m1 / w1 - (m1[-1] - m1) / w2) ** 2
    m = v > 0.8 * c[np.nanargmax(between)]
    m = ndimage.binary_opening(m, iterations=1)
    lab, n = ndimage.label(m)
    m = lab == 1 + np.argmax(ndimage.sum(m, lab, range(1, n + 1)))
    m = ndimage.binary_closing(np.pad(m, 3), iterations=2)[3:-3, 3:-3, 3:-3]
    return ndimage.binary_fill_holes(m)


def double_gamma(t):
    """FSL's double gamma response (lags 6 and 16 s, sds 2.449 and 4 s, ratio 6), after Glover (1999)."""
    a = stats.gamma.pdf(t, (6 / 2.449) ** 2, scale=2.449 ** 2 / 6)
    b = stats.gamma.pdf(t, (16 / 4) ** 2, scale=4 ** 2 / 16)
    return a - b / 6


def blocks(events):
    """(condition, start, stop) of each run of 16 consecutive trials of a condition, from the recorded onsets.

    A trial is a 350 ms stimulus after a 650 ms fixation cross, one per second (Methods, Experimental
    paradigm); a block runs from its first stimulus to 1 s after its last one.
    """
    e = events.sort_values("onset")
    new = (e.condition != e.condition.shift()) | (e.onset.diff() > 5)
    g = e.groupby(new.cumsum())
    return [(d.condition.iloc[0], d.onset.iloc[0], d.onset.iloc[-1] + 1.0) for _, d in g]


def design(events, n_vols, shift=0.0, dt=0.1):
    """Block regressors at the middle of each volume after the discarded ones (FSL's convention)."""
    n = int(round(n_vols * TR / dt))
    X = np.zeros((n, 4))
    t = np.arange(n) * dt
    for c, a, b in blocks(events):
        X[(t >= a + shift - 1e-9) & (t < b + shift - 1e-9), CONDITIONS.index(c)] = 1
    h = double_gamma(np.arange(0, 32, dt)) * dt
    X = np.stack([np.convolve(x, h)[:n] for x in X.T], 1)
    return X[(np.arange(N_DISCARD, n_vols) * TR + TR / 2).__truediv__(dt).round().astype(int)]


def highpass_matrix(n):
    """FSL's high-pass: subtract a Gaussian-weighted local straight line (sigma half the cut-off)."""
    sigma = HIGHPASS_S / 2 / TR
    t = np.arange(n)
    M = np.zeros((n, n))
    for i in t:
        w = np.exp(-0.5 * ((t - i) / sigma) ** 2)
        d = t - i
        s0, s1, s2 = w.sum(), (w * d).sum(), (w * d * d).sum()
        M[i] = w * (s2 - s1 * d) / (s0 * s2 - s1 ** 2)
    return np.eye(n) - M


def t_to_z(t, dof):
    """Signed Z of a t value, through the logarithm of its tail so that large values do not overflow."""
    t = np.asarray(t, float)
    p = 0.5 * special.betainc(dof / 2, 0.5, dof / (dof + t ** 2))
    return np.sign(t) * -special.ndtri_exp(np.log(np.maximum(p, 1e-300)))


def film(Y, X, mask, C):
    """Prewhitened GLM after Woolrich et al. (2001), as in FSL's FILM.

    Y: voxels x time in `mask`; X: time x regressors; C: contrasts x regressors. The residuals'
    autocorrelation is tapered (Tukey, sqrt(T) lags), smoothed within the brain (Gaussian, sigma 5 mm,
    in place of SUSAN) and inverted per voxel in the frequency domain. Returns cope, varcope, dof.
    """
    n = len(X)
    Y = Y - Y.mean(1, keepdims=True)
    X = X - X.mean(0)
    R = Y - (Y @ np.linalg.pinv(X).T) @ X.T
    M = int(round(np.sqrt(n)))
    pad = 2 ** int(np.ceil(np.log2(2 * n)))
    F = np.fft.rfft(R, pad, axis=1)
    ac = np.fft.irfft(F.real ** 2 + F.imag ** 2, pad, axis=1)[:, :M]
    ac = ac / np.maximum(ac[:, :1], 1e-12)
    ac *= 0.5 * (1 + np.cos(np.pi * np.arange(M) / M))
    norm = np.maximum(ndimage.gaussian_filter(mask.astype(np.float32), 5 / 3), 1e-3)[mask]
    for k in range(1, M):
        v = np.zeros(mask.shape, np.float32)
        v[mask] = ac[:, k]
        ac[:, k] = ndimage.gaussian_filter(v, 5 / 3)[mask] / norm
    lag = np.arange(1, M)
    S = 1 + 2 * ac[:, 1:] @ np.cos(2 * np.pi * np.outer(lag, np.arange(pad // 2 + 1)) / pad)
    W = 1 / np.maximum(S, 0.01)
    W[:, 0] = 0                              # the mean is removed, as in FILM
    W /= pad
    W[:, 1:-1] *= 2                          # one-sided spectrum
    FX, FY = np.fft.rfft(X, pad, axis=0), np.fft.rfft(Y, pad, axis=1)
    p = X.shape[1]
    A = (W @ np.einsum("fi,fj->fij", FX.conj(), FX).real.reshape(-1, p * p)).reshape(-1, p, p)
    b = np.stack([(W * (FY * FX[:, i].conj()).real).sum(1) for i in range(p)], 1)
    Ai = np.linalg.inv(A)
    beta = np.einsum("vij,vj->vi", Ai, b)
    dof = n - 1 - np.linalg.matrix_rank(X)
    s2 = ((W * (FY.real ** 2 + FY.imag ** 2)).sum(1) - (beta * b).sum(1)) / dof
    return beta @ C.T, s2[:, None] * np.einsum("ci,vij,cj->vc", C, Ai, C), dof


def smooth(data, mask):
    """Gaussian smoothing, FWHM 6 mm (M1), of the volume time series."""
    s = FWHM / 2.3548 / 3.0
    for ax in range(3):
        data = ndimage.gaussian_filter1d(data, s, axis=ax)
    return data


def contrast_matrix(n_extra):
    return np.array([list(c) + [0] * n_extra for c in CONTRASTS.values()], float)


# ---------------------------------------------------------------- registration and tissue (M2, M4)

LPS = np.diag([-1.0, -1.0, 1.0, 1.0])


def _to_ants(data, affine):
    import ants
    lps = LPS @ affine
    spacing = np.sqrt((lps[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(data, np.float32), origin=lps[:3, 3].tolist(), spacing=spacing.tolist(),
                           direction=lps[:3, :3] / spacing)


def _matrix(path):
    """RAS matrix, fixed-image mm to moving-image mm, of an ANTs affine file; removes the file."""
    import ants
    tx = ants.read_transform(path)
    p, c = np.array(tx.parameters), np.array(tx.fixed_parameters)
    m = np.eye(4)
    m[:3, :3] = p[:9].reshape(3, 3)
    m[:3, 3] = p[9:] + c - m[:3, :3] @ c
    os.remove(path)
    return LPS @ m @ LPS


def register(fixed, moving, kind, fixed_mask=None, init=None, levels=((4, 2), (3, 1), (2, 1))):
    """Affine ('Affine', 12 DOF) or rigid ('Rigid') registration by mutual information, with ANTs.

    Replaces FLIRT (Jenkinson and Smith 2001). fixed and moving are (data, affine) pairs. init is a RAS
    matrix, fixed mm to moving mm; levels are (shrink factor, smoothing in voxels). The metric uses every voxel (regular sampling), so it draws no random
    numbers. Returns the RAS matrix, fixed mm to moving mm.
    """
    import tempfile
    import ants
    f, m = _to_ants(*fixed), _to_ants(*moving)
    kw = {}
    if fixed_mask is not None:
        kw["mask"] = _to_ants(fixed_mask, fixed[1])
    if init is None:
        # centers of mass
        cf = nib.affines.apply_affine(fixed[1], ndimage.center_of_mass(np.maximum(fixed[0], 0)))
        cm = nib.affines.apply_affine(moving[1], ndimage.center_of_mass(np.maximum(moving[0], 0)))
        init = np.eye(4)
        init[:3, 3] = cm - cf
    i = LPS @ init @ LPS
    tx = ants.create_ants_transform(transform_type="AffineTransform", dimension=3, matrix=i[:3, :3],
                                    translation=i[:3, 3], center=[0, 0, 0])
    fd, path = tempfile.mkstemp(suffix=".mat")
    os.close(fd)
    ants.write_transform(tx, path)
    r = ants.registration(f, m, type_of_transform=kind, initial_transform=path, aff_metric="mattes",
                          aff_sampling=32, aff_random_sampling_rate=1.0, aff_iterations=(200, 100, 50)[-len(levels):],
                          aff_shrink_factors=tuple(a for a, _ in levels), aff_smoothing_sigmas=tuple(b for _, b in levels), **kw)
    os.remove(path)
    out = _matrix(r["fwdtransforms"][0])
    for q in set(r["fwdtransforms"] + r["invtransforms"]):
        if os.path.exists(q):
            os.remove(q)
    return out


def shrink(volume, affine, k):
    """Block means over k x k x k voxels, and the affine of the result."""
    v = np.asarray(volume, np.float32)
    n = [q // k for q in v.shape]
    v = v[:n[0] * k, :n[1] * k, :n[2] * k].reshape(n[0], k, n[1], k, n[2], k).mean((1, 3, 5))
    m = affine @ np.diag([k, k, k, 1.0])
    m[:3, 3] = nib.affines.apply_affine(affine, [(k - 1) / 2] * 3)
    return v, m


def sample(volume, affine, xyz, order=1):
    """Values of a volume at RAS mm points (n x 3)."""
    ijk = nib.affines.apply_affine(np.linalg.inv(affine), xyz)
    return ndimage.map_coordinates(np.asarray(volume, np.float32), ijk.T, order=order, mode="constant")


def segment(brain, mask, affine):
    """Grey matter probability by a hidden Markov random field fitted by EM, after Zhang et al. (2001).

    That is the algorithm of FAST. Three Gaussian classes on the intensities, corrected for bias by ANTs' N4;
    the prior of a class at a voxel grows with its probability in the 26 neighbours, weight 0.1 (FAST's
    default). Grey matter is the middle class of a T1 image. Nothing in it is random.
    """
    import ants
    full = np.zeros(mask.shape, np.float32)
    box = tuple(slice(max(a.min() - 2, 0), a.max() + 3) for a in np.nonzero(mask))
    affine = affine.copy()
    affine[:3, 3] = nib.affines.apply_affine(affine, [b.start for b in box])
    brain, mask = brain[box], mask[box]
    lo, hi = np.percentile(brain[mask], [0.5, 99.5])      # a few very bright vessels would take a class
    im, m = _to_ants(np.clip(brain, lo, hi) * mask, affine), _to_ants(mask.astype(np.float32), affine)
    im = ants.n4_bias_field_correction(im, m, shrink_factor=4, convergence={"iters": [30, 30], "tol": 1e-6})
    x = im.numpy()[mask].astype(np.float64)
    mu, sd, pi = np.percentile(x, [10, 45, 85]), np.full(3, x.std() / 3), np.full(3, 1 / 3)
    h, e = np.histogram(x, 512)                           # start: mixture fitted to the histogram
    c = (e[:-1] + e[1:]) / 2
    for _ in range(200):
        p = pi * np.exp(-0.5 * ((c[:, None] - mu) / sd) ** 2) / sd
        p *= (h / np.maximum(p.sum(1), 1e-300))[:, None]
        n = p.sum(0)
        mu, pi = (p * c[:, None]).sum(0) / n, n / n.sum()
        sd = np.sqrt((p * (c[:, None] - mu) ** 2).sum(0) / n)
    like = lambda: -0.5 * ((x[:, None] - mu) / sd) ** 2 - np.log(sd)
    p = pi * np.exp(like())
    p /= p.sum(1, keepdims=True)
    for _ in range(10):
        field = np.empty_like(p)
        for k in range(3):
            v = np.zeros(mask.shape)
            v[mask] = p[:, k]
            field[:, k] = 27 * ndimage.uniform_filter(v, 3)[mask] - p[:, k]
        q = like() + 0.1 * field
        p = np.exp(q - q.max(1, keepdims=True))
        p /= p.sum(1, keepdims=True)
        n = p.sum(0)
        mu = (p * x[:, None]).sum(0) / n
        sd = np.sqrt((p * (x[:, None] - mu) ** 2).sum(0) / n)
    v = np.zeros(mask.shape, np.float32)
    v[mask] = p[:, np.argsort(mu)[1]]
    full[box] = v
    return full


def mutual_information(a, b, bins=48):
    """Mutual information (nats) of two samples of voxel values."""
    h = np.histogram2d(a, b, bins=bins, range=[np.percentile(a, [1, 99]), np.percentile(b, [1, 99])])[0]
    p = h / h.sum()
    q = p.sum(1, keepdims=True) @ p.sum(0, keepdims=True)
    return float((p[p > 0] * np.log(p[p > 0] / q[p > 0])).sum())


EPI_LEVELS = ((2, 1), (1, 0.5), (1, 0))         # the EPI is the fixed image; its voxels are 3 mm already


def fit_epi(mean, affine, mask, moving, kind="Rigid"):
    """EPI mm to moving-image mm: registrations from three starts (centers of mass; the same pitched by 12
    degrees either way) at half resolution, of which the one with the highest mutual information is refined at
    full resolution. Returns the matrix and its mutual information."""
    near = ndimage.binary_dilation(mask).astype(np.float32)
    pts = nib.affines.apply_affine(affine, np.argwhere(mask))
    cf = nib.affines.apply_affine(affine, ndimage.center_of_mass(np.where(mask, mean, 0)))
    cm = nib.affines.apply_affine(moving[1], ndimage.center_of_mass(np.maximum(moving[0], 0)))

    def quality(m):
        there = sample(moving[0], moving[1], nib.affines.apply_affine(m, pts))
        # the moving image is zero outside the brain: a fit that lost the brain is not a candidate
        return mutual_information(mean[mask], there) if (there > 0).mean() > 0.85 else -1.0
    tries = []
    for pitch in (0.0, -12.0, 12.0):
        init = _rigid(np.r_[np.radians(pitch), 0, 0, 0, 0, 0], np.zeros(3))
        init[:3, 3] = cm - init[:3, :3] @ cf
        m = register((mean, affine), moving, "Rigid", fixed_mask=near, init=init, levels=EPI_LEVELS[:1])
        tries.append((quality(m), m))
    score, m = max(tries, key=lambda q: q[0])
    fine = register((mean, affine), moving, kind, fixed_mask=near, init=m, levels=EPI_LEVELS[1:])
    return (fine, quality(fine)) if quality(fine) >= score else (m, score)


def left_right_check(mean, affine, mask, T1s):
    """MI of the EPI with the mirror image of the T1, after its own registration."""
    return fit_epi(mean, affine, mask, (T1s[0][::-1].copy(), T1s[1]))[1]


def register_direct(mean, affine, mask, template):
    """MNI mm to EPI mm by a 12-DOF affine between the EPI and the template brain, without a T1."""
    small = shrink(template.head * template.mask, template.affine, 2)
    return np.linalg.inv(fit_epi(mean * ndimage.binary_dilation(mask), affine, mask, small, "Affine")[0])


def warp_atlas(anat, template):
    """Harvard-Oxford labels at the ROI voxels after a nonlinear fit of the template to the subject's scan, and
    the template coordinates (mm) that the fit gives each of these voxels, for the surface atlases.

    An automatic gyral labelling of the subject's own scan in standard space, in place of FreeSurfer's.
    """
    import ants
    tb, aff = shrink(template.head * template.mask, template.affine, 2)
    at = nib.affines.apply_affine(aff, np.indices(tb.shape).reshape(3, -1).T)
    t1 = sample(anat["T1"] * anat["brain"], anat["affine"], nib.affines.apply_affine(anat["to_t1"], at)).reshape(tb.shape)
    fixed, moving = _to_ants(t1, aff), _to_ants(tb, aff)
    r = ants.registration(fixed, moving, type_of_transform="SyNOnly", initial_transform="Identity",
                          syn_metric="mattes", syn_sampling=32, reg_iterations=(40, 20, 10), random_seed=1)
    ref_aff = np.eye(4)
    ref_aff[:3, 3] = [a[0] for a in ROI_AXES]
    ref = _to_ants(np.zeros(ROI_SHAPE), ref_aff)
    lab = ants.apply_transforms(ref, _to_ants(template.atlas, template.atlas_affine), r["fwdtransforms"],
                                interpolator="nearestNeighbor").numpy()
    there = [ants.apply_transforms(ref, _to_ants(at[:, i].reshape(tb.shape), aff), r["fwdtransforms"]).numpy().reshape(-1)
             for i in range(3)]
    for q in set(r["fwdtransforms"] + r["invtransforms"]):
        if os.path.exists(q):
            os.remove(q)
    return lab.reshape(-1).astype(np.int16), np.stack(there, 1).astype(np.float32)


class Template:
    """FSL's MNI-152 template at 1 mm with its brain mask, and the Harvard-Oxford cortical atlas."""

    def __init__(self):
        t = read_template("res-01_T1w.nii.gz", "NzW5B7UVDfPGGb6xHTgg0YYfCMzuvusS")
        m = read_template("res-01_desc-brain_mask.nii.gz", "NrTjeufazpyuZm_OD1NIUQeWkaVWM4hr")
        a = read_template("res-01_atlas-HOCPA_desc-th0_dseg.nii.gz", "oRHEgz_dcZG2deHa4iM8SKR4J8vlI.J6")
        self.affine = t.affine
        self.head = np.asarray(t.dataobj, np.float32)
        self.mask = np.asarray(m.dataobj) > 0
        self.atlas, self.atlas_affine = np.asarray(a.dataobj).astype(np.int16), a.affine
        self.near = ndimage.binary_dilation(self.mask, iterations=4).astype(np.float32)
        # every 2 mm voxel centre inside the brain (even coordinates, FSL's 2 mm grid)
        g = np.stack(np.meshgrid(np.arange(-90, 91, 2), np.arange(-126, 91, 2), np.arange(-72, 109, 2),
                                 indexing="ij"), -1)
        inside = sample(self.mask, self.affine, g.reshape(-1, 3)).reshape(g.shape[:3]) > 0.5
        self.grid2, self.brain2 = g, inside


# FreeSurfer's average surface and its two labellings of it, from TemplateFlow's versioned bucket.
FSAVERAGE = "https://templateflow.s3.amazonaws.com/tpl-fsaverage/tpl-fsaverage_hemi-L_den-164k_"
FSAVERAGE_FILES = {"white": ("white.surf.gii", "AA_medONXBi0Hdml4a6rvtCcbwgkO5p1"),
                   "pial": ("pial.surf.gii", "MypxH_gR5jc8Wxr0Ird.LfegEiTWP207"),
                   "destrieux": ("atlas-Destrieux2009_dseg.label.gii", "EtkuI3BUzlhTtYD7QgvLEEU66BSAUexm"),
                   "desikan": ("atlas-Desikan2006_seg-aparc_desc-original_dseg.label.gii", "2imFnYak.24iOxhT3.MIDo2USOv9aXKK")}
# FreeSurfer's published matrix from fsaverage (MNI-305) to MNI-152 coordinates (its wiki, CoordinateSystems)
MNI305_TO_152 = np.array([[0.9975, -0.0073, 0.0176, -0.0429], [0.0146, 1.0009, -0.0024, 1.5496],
                          [-0.0130, -0.0093, 0.9971, 1.1840], [0, 0, 0, 1]])


class Surface:
    """Left hemisphere of fsaverage, midway between its white and pial surfaces, in MNI-152 mm, with FreeSurfer's
    sulcal and gyral labels (Destrieux et al. 2010) and its gyral ones (Desikan et al. 2006)."""

    def __init__(self):
        g = {k: nib.GiftiImage.from_bytes(_get(f"{FSAVERAGE}{name}?versionId={v}")) for k, (name, v) in FSAVERAGE_FILES.items()}
        self.xyz = nib.affines.apply_affine(MNI305_TO_152, (g["white"].darrays[0].data + g["pial"].darrays[0].data) / 2)
        self.labels = {}
        for k in ("destrieux", "desikan"):
            names = {q.key: q.label for q in g[k].labeltable.labels}
            self.labels[k] = np.array([names.get(q, "none") for q in g[k].darrays[0].data])

    def nearest(self, xyz, atlas, among=None):
        """Label of the surface point nearest each coordinate, among all labels or a few; and its distance."""
        keep = np.ones(len(self.xyz), bool) if among is None else np.isin(self.labels[atlas], among)
        d, i = cKDTree(self.xyz[keep]).query(xyz)
        return self.labels[atlas][keep][i], d


# The box that holds both masks, in 1 mm voxels at whole coordinates. The voxel centres of the 2 mm
# template are the even coordinates among them (M2, readings (a) and (b)).
ROI_AXES = (np.arange(-57, -28), np.arange(-90, -43), np.arange(-31, 6))
ROI_XYZ = np.stack(np.meshgrid(*ROI_AXES, indexing="ij"), -1).reshape(-1, 3).astype(float)
ROI_SHAPE = tuple(len(a) for a in ROI_AXES)


def anatomy(files, sub, template):
    """T1 to MNI (12 DOF), the T1's brain, and its grey matter probability."""
    a = read_nifti(files[f"{sub}/anat/{sub}_T1w.nii.gz"])
    A = np.asarray(a.dataobj, np.float32)
    small = lambda v, aff, k: shrink(v, aff, k)
    head = register(small(template.head, template.affine, 3), small(A, a.affine, 3), "Affine")
    m = register(small(template.head, template.affine, 2), small(A, a.affine, 2), "Affine",
                 fixed_mask=(small(template.near, template.affine, 2)[0] > 0.5).astype(np.float32), init=head)
    g = np.indices(A.shape).reshape(3, -1).T
    mm = nib.affines.apply_affine(np.linalg.inv(m) @ a.affine, g)
    brain = sample(template.mask, template.affine, mm).reshape(A.shape) > 0.5
    return {"T1": A, "affine": a.affine, "to_t1": m, "brain": brain}


def template_events(files):
    """The condition of each of the 384 trials of runs 1 and 2, which is the same for every subject."""
    return {run: read_events(files[events_name("sub-01", run)]) for run in (1, 2)}


def repair_events(events, model, passes="other"):
    """Return (events to analyse, what was done).

    sub-43's files hold two overlapping passes of the list. The pass that starts at onset 0 is found by following
    the list's known order of conditions; the rows left over are the other pass, whose onsets are counted
    from its own first trial. The other pass is used, as it fits the images of both runs better (the
    notebook's cell finding-broken-events shows both); passes="first" takes the one from 0 instead, as the first
    version of the analysis did, for comparison only. sub-41's run 2 stops after 339 trials; the later
    ones are added with the list's conditions and sub-01's onsets.
    """
    if len(events) > 384:
        first, other = split_passes(events, model)
        if passes == "first":
            return first, f"{len(events)} rows, {len(first)} kept: the pass that starts at 0"
        return other, f"{len(events)} rows, {len(other)} kept: the pass that does not start at 0, set to its own start"
    if len(events) < 384:
        rest = model.iloc[len(events):].copy()
        rest["onset"] += events.onset.iloc[-1] - model.onset.iloc[len(events) - 1]
        rest["rt"] = np.nan
        return pd.concat([events, rest]), f"{len(events)} rows, {len(rest)} added from the list"
    return events, "as deposited"


def split_passes(events, model):
    """The two passes in an events file of sub-43: the one from onset 0, and the rest from its own start."""
    keep, last, on = [], None, events.onset.values
    cond = events.condition.values
    for k, c in enumerate(model.condition):
        gap = 0 if last is None else model.onset.iloc[k] - model.onset.iloc[k - 1]
        target = 0 if last is None else last + gap
        ok = np.where((cond == c) & (np.abs(on - target) < (0.05 if last is None else 1.8 if gap > 5 else 0.6))
                      & ~np.isin(np.arange(len(on)), keep))[0]
        assert len(ok), f"no trial fits the list after {len(keep)} trials"
        keep.append(ok[np.argmin(np.abs(on[ok] - target))])
        last = on[keep[-1]]
    other = events.drop(events.index[keep]).copy()
    other["onset"] -= other.onset.min()
    return events.iloc[keep], other


def clock_profile(Y, events, n_vols, extra, shifts):
    """Share of variance the four block regressors add, by shift of the events (s), mean of the 500 best voxels."""
    n = Y.shape[1]
    H = highpass_matrix(n)
    Y = Y @ H.T
    base = H @ np.column_stack([extra, np.ones(n)])
    qb = np.linalg.qr(base)[0]
    Y = Y - (Y @ qb) @ qb.T
    ss = (Y ** 2).sum(1)
    r2 = []
    for s in shifts:
        X = H @ design(events, n_vols, s)
        X = X - qb @ (qb.T @ X)
        q = np.linalg.qr(X)[0]
        r2.append(((Y @ q) ** 2).sum(1) / ss)
    r2 = np.array(r2)
    best = np.argsort(r2.max(0))[-500:]
    return r2[:, best].mean(1)


SHIFTS = np.arange(-12, 13, 1.5)
# Two planes of standard space through the regions, for looking at the alignment: z = -16 and x = -42, 2 mm
PLANES = [np.stack(np.meshgrid(np.arange(-90, 91, 2.0), np.arange(-126, 91, 2.0), [-16.0], indexing="ij"), -1)[:, :, 0],
          np.stack(np.meshgrid([-42.0], np.arange(-126, 91, 2.0), np.arange(-72, 109, 2.0), indexing="ij"), -1)[0]]


def process_run(files, sub, run, anat, template, model, own_t1=None, passes="other"):
    """One run through M1 and M2: its contrasts at the ROI voxels, and those of WHOLE_BRAIN over the brain."""
    im, d, bad, crc_ok = read_bold(files[bold_name(sub, run)])
    n_vols = d.shape[3]
    first = d[..., :4].mean((0, 1, 2)) / d.mean()
    d = d[..., N_DISCARD:]
    mask = brain_mask_epi(d.mean(-1))
    d, motion = realign(d, mask)
    mean = d.mean(-1)
    near = ndimage.binary_dilation(anat["brain"], iterations=2)
    T1s = shrink(anat["T1"] * near, anat["affine"], 2)
    epi_to_t1, own_mi = fit_epi(mean, im.affine, mask, T1s)
    to_epi = np.linalg.inv(epi_to_t1) @ anat["to_t1"]
    sides = (own_mi, left_right_check(mean, im.affine, mask, T1s)) if run == 1 else None
    if own_t1 is None:                      # the T1 is the subject's own when it fits better than its mirror image
        own_t1 = sides[0] > 1.1 * sides[1]
    if not own_t1:
        to_epi = register_direct(mean, im.affine, mask, template)
    # overlap of the EPI brain with the template brain where the EPI slab covers it
    at = nib.affines.apply_affine(np.linalg.inv(to_epi) @ im.affine, np.indices(mask.shape).reshape(3, -1).T)
    tm = sample(template.mask, template.affine, at) > 0.5
    dice = 2 * (tm & mask.ravel()).sum() / (tm.sum() + mask.sum())
    d = smooth(d * (10000 / np.median(mean[mask])), mask)
    Y = d[mask].astype(np.float64)
    del d
    # which run's events file fits this run: the one of the same number, or the other one's
    both = [repair_events(read_events(files[events_name(sub, q)]), model[q], passes) for q in (run, 3 - run)]
    clocks = [clock_profile(Y, e, n_vols, motion, SHIFTS) for e, _ in both]
    swapped = clocks[1].max() > clocks[0].max()
    events, note = both[int(swapped)]
    planes = [sample(mean, im.affine, nib.affines.apply_affine(to_epi, p.reshape(-1, 3))).reshape(p.shape[:2]) for p in PLANES]
    out = {"planes": planes, "sides": sides, "own_t1": own_t1, "repaired": bad, "crc_ok": crc_ok, "n_vols": n_vols, "first": first, "dice": dice, "events": note, "motion": motion, "to_epi": to_epi,
           "clock": clocks[0], "clock_other": clocks[1], "swapped": bool(swapped),
           "full": (mean, im.affine, mask), "mean": mean[::2, ::2, ::2].astype(np.float32), "global": Y.mean(0),
           "n_mask": int(mask.sum())}
    X = np.column_stack([design(events, n_vols), motion])
    C = contrast_matrix(6)
    roi = nib.affines.apply_affine(to_epi, ROI_XYZ)
    brain = nib.affines.apply_affine(to_epi, template.grid2[template.brain2].astype(float))
    w_roi, w_brain = sample(mask, im.affine, roi), sample(mask, im.affine, brain)
    whole = [list(CONTRASTS).index(c) for c in WHOLE_BRAIN]
    for f in FILTERS:
        H = np.eye(len(X)) if f == "none" else highpass_matrix(len(X))
        cope, var, dof = film(Y @ H.T, H @ X, mask, C)
        maps = np.zeros((2,) + mask.shape + (C.shape[0],), np.float32)
        maps[0][mask], maps[1][mask] = cope, var
        with np.errstate(all="ignore"):
            get = lambda v, pts, w: np.where(w > 0.5, sample(v, im.affine, pts) / w, np.nan).astype(np.float32)
            out[f] = {"roi": np.stack([[get(maps[q][..., c], roi, w_roi) for c in range(C.shape[0])] for q in (0, 1)]),
                      "brain": np.stack([[get(maps[q][..., c], brain, w_brain) for c in whole] for q in (0, 1)]), "dof": dof}
    return out


def process_subject(args):
    files, sub, template, model, passes = args
    started = time.time()
    anat = anatomy(files, sub, template)
    one = process_run(files, sub, 1, anat, template, model, passes=passes)
    two = process_run(files, sub, 2, anat, template, model, own_t1=one["own_t1"], passes=passes)
    out = {"sub": sub, "own_t1": one["own_t1"], "runs": [one, two]}
    # check: the two runs' routes to MNI against a direct registration of one run's images to the other's
    (m1, a1, k1), (m2, a2, _) = one.pop("full"), two.pop("full")
    across = register((m1, a1), (m2, a2), "Rigid", fixed_mask=ndimage.binary_dilation(k1).astype(np.float32),
                      init=np.eye(4), levels=EPI_LEVELS)
    ap = nib.affines.apply_affine
    out["run_to_run_mm"] = float(np.linalg.norm(ap(across, ap(one["to_epi"], ROI_XYZ)) - ap(two["to_epi"], ROI_XYZ), axis=1).mean())
    t = time.time()
    gm = segment(anat["T1"], anat["brain"], anat["affine"])
    pts = nib.affines.apply_affine(anat["to_t1"], ROI_XYZ)
    out["gm"] = sample(gm, anat["affine"], pts)
    if one["own_t1"]:
        out["atlas"], out["template_xyz"] = warp_atlas(anat, template)
    else:                                   # no scan of the subject's own: the template's labels, not fitted
        out["atlas"] = sample(template.atlas, template.atlas_affine, ROI_XYZ, order=0).astype(np.int16)
        out["template_xyz"] = ROI_XYZ.astype(np.float32)
    out["t1_roi"] = sample(anat["T1"], anat["affine"], pts)
    out["gm_share"] = float((gm > 0.5).sum() / anat["brain"].sum())
    out["scale"] = float(np.linalg.det(anat["to_t1"][:3, :3]))
    out["seconds"] = (time.time() - started, time.time() - t)
    return out


def load_all(workers=4):
    """The file list, the template, every subject through process_subject, in parallel, and sub-43 once more with the
    pass of its events files that the first version of the analysis used."""
    files, template = list_files(), Template()
    model = template_events(files)
    subs = sorted({f[:6] for f in files if f.startswith("sub-")})
    with ProcessPoolExecutor(workers) as pool:
        *results, earlier = pool.map(process_subject, [(files, s, template, model, "other") for s in subs]
                                     + [(files, "sub-43", template, model, "first")])
    return files, template, results, earlier


# ---------------------------------------------------------------- higher levels (M3)

def fixed_effects(cope, var, dof):
    """Inverse-variance average over runs (axis 0): cope, varcope, dof (summed)."""
    w = 1 / var
    v = 1 / w.sum(0)
    return (cope * w).sum(0) * v, v, dof * len(cope)


def flame1(cope, var, n_iter=60):
    """Group mean by FLAME stage 1 (Beckmann et al. 2003, Woolrich et al. 2004).

    cope, var: subjects x voxels. The between-subject variance maximises its marginal posterior under the
    reference prior (golden-section search on a log scale), the mean is the weighted average given it, and
    t has n - 1 degrees of freedom. Returns mean, Z.
    """
    ok = np.isfinite(cope) & np.isfinite(var)
    n = ok.sum(0)
    c, v = np.where(ok, cope, 0).astype(float), np.where(ok, var, 1).astype(float)

    def stats_at(s):
        w = ok / (v + s)
        a = w.sum(0)
        m = (w * c).sum(0) / a
        return w, a, m

    def loss(s):
        w, a, m = stats_at(s)
        return -(0.5 * np.log(np.where(ok, w, 1)).sum(0) - 0.5 * np.log(a) - 0.5 * (w * (c - m) ** 2).sum(0)
                 + 0.5 * np.log((w ** 2).sum(0)))
    total = np.nanvar(np.where(ok, cope, np.nan), 0, ddof=1) + 1e-9
    lo, hi = np.log(total * 1e-4), np.log(total * 10)
    g = (np.sqrt(5) - 1) / 2
    x1, x2 = hi - g * (hi - lo), lo + g * (hi - lo)
    f1, f2 = loss(np.exp(x1)), loss(np.exp(x2))
    for _ in range(n_iter):
        left = f1 < f2
        hi, lo = np.where(left, x2, hi), np.where(left, lo, x1)
        x1n, x2n = hi - g * (hi - lo), lo + g * (hi - lo)
        x1, x2 = x1n, x2n
        f1, f2 = loss(np.exp(x1)), loss(np.exp(x2))
        if np.max(hi - lo) < 1e-3:
            break
    w, a, m = stats_at(np.exp((lo + hi) / 2))
    return m, t_to_z(m * np.sqrt(a), n - 1)


def ols_group(cope):
    n = np.isfinite(cope).sum(0)
    m, s = np.nanmean(cope, 0), np.nanstd(cope, 0, ddof=1)
    return m, t_to_z(m / (s / np.sqrt(n)), n - 1)


# ---------------------------------------------------------------- regions (M4)

# M4, outline reading (b): the gyri the Methods name, in the Harvard-Oxford atlas (maximum probability map
# without threshold, so that the sulci between them are included).
NAMED = {"ventral": (15, 16, 38, 39, 40),      # inferior temporal (posterior, temporooccipital), fusiform
         "lateral": (16, 23, 39, 40)}          # the same without the anterior parts, lateral occipital inferior
# Outline "gyri+23" adds the inferior lateral occipital region to the ventral mask. The lateral mask always has it. The
# atlas ends the inferior temporal gyrus where this region starts, so the outline above leaves out the hindmost part
# of the ventral box on its lateral side. Raised by the verifier; run as a variant, outside the 24 readings.
GM_LEVEL = 0.2                                 # M4: at least a 20% chance of being grey matter


def region(name, outline, voxel, template):
    """Boolean over ROI_XYZ: inside the printed limits, on the voxel grid, and in the named gyri for outline 'gyri'."""
    m = np.all([(ROI_XYZ[:, i] >= lo) & (ROI_XYZ[:, i] <= hi) for i, (lo, hi) in enumerate(BOXES[name])], 0)
    if voxel == 2:
        m &= np.all(ROI_XYZ % 2 == 0, 1)
    if outline != "box":
        codes = NAMED[name] + ((23,) if outline == "gyri+23" else ())
        m &= np.isin(sample(template.atlas, template.atlas_affine, ROI_XYZ, order=0), codes)
    return m


# ---------------------------------------------------------------- consistency (M6, M7)

THRESHOLDS = (1.64, 2.3, 3.09, 4.0, 5.0)


def consistency(a, b):
    """R = 2 Vij / (Vi + Vj) (equation 1); nan when neither run has an active voxel."""
    n = a.sum() + b.sum()
    return 2 * (a & b).sum() / n if n else np.nan


def contiguous(z, mask, threshold, order, voxel, neighbours, within, radius=9.0):
    """Active voxels contiguous with the run's peak in the mask and within 9 mm of it (M7), over ROI_XYZ.

    order 'cluster' forms the cluster and then cuts it at 9 mm, 'sphere' judges contiguity inside the
    sphere; within: whether only voxels of the mask count.
    """
    step = voxel
    sub = tuple(slice(int(a[0] % step), None, step) for a in ROI_AXES)
    vol = z.reshape(ROI_SHAPE)[sub]
    m = mask.reshape(ROI_SHAPE)[sub]
    xyz = ROI_XYZ.reshape(ROI_SHAPE + (3,))[sub]
    inside = np.where(m & np.isfinite(vol), vol, -np.inf)
    k = np.unravel_index(np.argmax(inside), vol.shape)
    act = np.nan_to_num(vol, nan=-99) > threshold
    if within:
        act = act & m
    out = np.zeros(ROI_SHAPE, bool)
    if act[k]:
        near = ((xyz - xyz[k]) ** 2).sum(-1) <= radius ** 2 + 1e-6
        if order == "sphere":
            act = act & near
        lab = ndimage.label(act, np.ones((3, 3, 3)) if neighbours == 26 else None)[0]
        out[sub] = (lab == lab[k]) & near
    return out.reshape(-1)


# ---------------------------------------------------------------- one reading of M1 to M4, all measures

READINGS = [(f, v, o, g) for f in ("hp100", "none") for v in (1, 2) for o in ("gyri", "box")
            for g in ("template", "mean", "own")]
OUTLINE_VARIANT = [(f, v, "gyri+23", g) for f in ("hp100", "none") for v in (1, 2) for g in ("template", "mean", "own")]
REGION_CONTRAST = {"ventral": "words", "lateral": "objects"}


class Study:
    """The results of load_all, with the maps of every subject at the ROI voxels stacked."""

    def __init__(self, results, template):
        self.results, self.template = results, template
        self.subjects = [r["sub"] for r in results]
        self.names = list(CONTRASTS)
        self.maps = {f: np.array([[run[f]["roi"] for run in r["runs"]] for r in results], np.float64) for f in FILTERS}
        self.dof = {f: np.array([[run[f]["dof"] for run in r["runs"]] for r in results]) for f in FILTERS}
        gm = segment(template.head * template.mask, template.mask, template.affine)
        self.gm = {"template": sample(gm, template.affine, ROI_XYZ)}
        own_t1 = np.array([r["own_t1"] for r in results])
        self.gm["mean"] = np.mean([r["gm"] for r in results if r["own_t1"]], 0)
        # a subject without a scan of their own takes the average
        self.gm["own"] = np.where(own_t1[:, None], [r["gm"] for r in results], self.gm["mean"])
        self.levels()

    def levels(self):
        """Z of each run and the fixed effects of each subject, from the maps."""
        self.run_z, self.fe, self.fe_z = {}, {}, {}
        for f in self.maps:
            c, v = self.maps[f][:, :, 0], self.maps[f][:, :, 1]
            with np.errstate(all="ignore"):
                self.run_z[f] = t_to_z(c / np.sqrt(v), self.dof[f][:, :, None, None])
                fc, fv, _ = fixed_effects(np.moveaxis(c, 1, 0), np.moveaxis(v, 1, 0), 0)
                self.fe[f] = (fc, fv)
                self.fe_z[f] = t_to_z(fc / np.sqrt(fv), self.dof[f].sum(1)[:, None, None])

    def rescaled(self, f, factor=1.0, dof_lost=0.0):
        """A copy with one filter's maps, whose first level standard errors are multiplied by `factor` (one per
        contrast) and whose degrees of freedom are lowered by `dof_lost`, as if the filter had used them up."""
        import copy
        new = copy.copy(self)
        dof = self.dof[f] - dof_lost
        maps = self.maps[f].copy()
        maps[:, :, 1] *= np.atleast_1d(np.square(factor))[:, None] * (self.dof[f] / dof)[:, :, None, None]
        new.maps, new.dof = {f: maps}, {f: dof}
        new.levels()
        return new

    def masks(self, name, reading):
        """Subjects x voxels: the mask of each subject (the same for all unless the grey matter is their own)."""
        f, voxel, outline, source = reading
        m = region(name, outline, voxel, self.template)
        return np.broadcast_to(m & (self.gm[source] >= GM_LEVEL), (len(self.subjects), len(m)))

    def group(self, f, contrast, voxels, keep=None, ols=False):
        """Group mean and Z of a contrast at some ROI voxels."""
        k = self.names.index(contrast)
        keep = np.ones(len(self.subjects), bool) if keep is None else keep
        c, v = self.fe[f][0][keep][:, k][:, voxels], self.fe[f][1][keep][:, k][:, voxels]
        return ols_group(c) if ols else flame1(c, v)


def peaks(z, masks):
    """Index and height of the highest voxel of each row of z inside its mask."""
    inside = np.where(masks & np.isfinite(z), z, -np.inf)
    i = inside.argmax(1)
    return i, inside[np.arange(len(z)), i]


# The reading adopted where readings disagree: FSL's default filter (the analysis was run in FSL), 1 mm voxels
# (the printed peaks have odd coordinates, which the 2 mm template does not have), the gyri the Methods name,
# and grey matter from the segmentation of the standard template (the masks "were drawn in standard space").
MAIN = ("hp100", 1, "gyri", "template")
M7_READINGS = [(o, w, n) for o in ("cluster", "sphere") for w in (True, False) for n in (26, 6)]
PRINTED_PEAK = {"ventral": (-42, -50, -20), "lateral": (-41, -78, -9)}


def measure(study, reading, keep=None, m7=("cluster", True, 26), ols=False):
    """Every number the imaging criteria use, under one reading of M1 to M4 (and one of M7)."""
    f, voxel, _, _ = reading
    keep = np.ones(len(study.subjects), bool) if keep is None else keep
    out = {"n": int(keep.sum()), "reading": reading}
    for name, con in REGION_CONTRAST.items():
        M = study.masks(name, reading)[keep]
        k = study.names.index(con)
        o = out[name] = {"mask": M}
        idx = np.where(M.mean(0) >= 0.5)[0]          # group mask: for the own-T1 reading, half of the subjects
        o["group_voxels"] = idx
        for c in study.names:
            m, z = study.group(f, c, idx, keep, ols)
            j = int(np.nanargmax(z))
            o[c] = {"xyz": ROI_XYZ[idx[j]], "z": float(z[j]), "map": z, "mean": m}
        z = study.fe_z[f][keep][:, k]
        i, h = peaks(z, M)
        o["peak_index"], o["peak_xyz"], o["peak_z"] = i, ROI_XYZ[i], h
        o["to_group"] = np.linalg.norm(ROI_XYZ[i] - o[con]["xyz"], axis=1)
        o["to_printed"] = np.linalg.norm(ROI_XYZ[i] - np.array(PRINTED_PEAK[name]), axis=1)
        rz = study.run_z[f][keep][:, :, k]
        a, b = (ROI_XYZ[peaks(rz[:, r], M)[0]] for r in (0, 1))
        o["run_peaks"] = (a, b)
        o["run_offset"], o["run_distance"] = np.abs(a - b).max(1), np.linalg.norm(a - b, axis=1)
        with np.errstate(invalid="ignore"):
            act = np.array([(rz > t) & M[:, None] for t in THRESHOLDS])          # threshold, subject, run, voxel
        o["V"] = act.sum(-1).transpose(1, 2, 0)                                    # subject, run, threshold
        o["Vij"] = act.all(2).sum(-1).T
        o["R"] = np.array([[consistency(act[t, s, 0], act[t, s, 1]) for t in range(5)] for s in range(len(M))])
        o["both"] = (o["V"] > 0).all(1)
        o["R_both"] = np.where(o["both"], o["R"], np.nan)                         # M6 reading (b)
        cen = [[[ROI_XYZ[act[t, s, r]].mean(0) if act[t, s, r].any() else [np.nan] * 3 for t in range(5)]
                for r in (0, 1)] for s in range(len(M))]
        o["centre_distance"] = np.linalg.norm(np.subtract(*np.moveaxis(np.array(cen), 1, 0)), axis=2)
        C = np.full((len(M), 5), np.nan)
        for s in range(len(M)):
            for t, level in enumerate(THRESHOLDS):
                C[s, t] = consistency(*[contiguous(rz[s, r], M[s], level, m7[0], voxel, m7[2], m7[1]) for r in (0, 1)])
        o["C"], o["C_both"] = C, np.where(o["both"], C, np.nan)
    v = out["ventral"]
    k = study.names.index("words_consonants")
    M = v["mask"]
    v["wc_peak"] = peaks(study.fe_z[f][keep][:, k], M)[1]
    with np.errstate(invalid="ignore"):
        act = np.array([(study.run_z[f][keep][:, :, k] > t) & M[:, None] for t in THRESHOLDS])
    v["wc_R"] = np.array([[consistency(act[t, s, 0], act[t, s, 1]) for t in range(5)] for s in range(len(M))])
    return out


def within(x, expected, tolerance):
    return abs(x - expected) <= tolerance + 1e-9


def grade(full, part):
    return "reproduced" if full else "partially_reproduced" if part else "not_reproduced"


def judge(m, m6="a"):
    """{claim: (outcome, measured values)} for one result of measure(), by the claims file's criteria.

    m6 is the reading of who lacks activation: 'a' no active voxel in either run, 'b' none in at least one.
    """
    V, L, out, n = m["ventral"], m["lateral"], {}, m["n"]
    to45 = 45 / n
    p001 = 3.09

    def peak(claim, region_, contrast, xyz, z, tol):
        g = m[region_][contrast]
        ok = all(within(a, b, 6) for a, b in zip(g["xyz"], xyz)) and within(g["z"], z, tol)
        out[claim] = grade(ok, g["z"] > p001), [*map(int, g["xyz"]), round(g["z"], 2)]
    peak("group-words-ventral-peak", "ventral", "words", (-42, -50, -20), 7.7, 0.77)
    peak("group-objects-ventral-peak", "ventral", "objects", (-40, -58, -20), 7.9, 0.79)
    peak("group-objects-lateral-peak", "lateral", "objects", (-41, -78, -9), 7.5, 0.75)
    peak("group-words-lateral-peak", "lateral", "words", (-37, -84, -11), 6.9, 0.69)
    j = int(np.nanargmax(V["objects"]["map"]))
    zc, mo, mw = V["objects_words"]["map"][j], V["objects_fix"]["mean"][j], V["words"]["mean"][j]
    out["group-ventral-objects-words-equal"] = ("not_reproduced" if zc > p001 else grade(mo >= mw, True)), [round(float(zc), 2)]
    low = V["peak_z"].min()
    out["inter-words-all-have-peak"] = grade(low >= 3.15, (V["peak_z"] >= 3.15).mean() >= 0.9), [round(float(low), 3)]
    sd = V["peak_xyz"].std(0, ddof=1)
    out["inter-words-rostrocaudal-spread"] = (grade(sd.argmax() == 1 and within(sd[0], 5, .5) and within(sd[1], 7, .7)
                                                    and within(sd[2], 5, .5), sd.argmax() == 1), sd.round(2).tolist())
    dw = [V["to_group"].mean(), V["to_printed"].mean()]
    out["inter-words-distance-to-group"] = grade(any(within(d, 15.2, 1.5) for d in dw), False), [round(d, 3) for d in dw]
    low = L["peak_z"].min()
    out["inter-objects-all-have-peak"] = grade(low >= 2.43, (L["peak_z"] >= 2.43).mean() >= 0.9), [round(float(low), 3)]
    do = [L["to_group"].mean(), L["to_printed"].mean()]
    a, b = [within(d, 9.2, 1.0) for d in do], [x < y for x, y in zip(do, dw)]
    out["inter-objects-distance-to-group"] = grade(any(x and y for x, y in zip(a, b)), any(a + b)), [round(d, 2) for d in do]
    d = [V["run_distance"].mean(), L["run_distance"].mean()]
    k = [within(d[0], 7.4, .74), within(d[1], 8.3, .83)]
    out["intra-peak-distance"] = grade(all(k), any(k)), [round(x, 2) for x in d]
    same = [[(q["run_distance"] <= 3).sum() * to45, (q["run_offset"] <= 3).sum() * to45] for q in (V, L)]
    k = [[within(same[0][r], 17, 1.7), within(same[1][r], 11, 1.1)] for r in (0, 1)]
    out["intra-peaks-same-place"] = grade(any(map(all, k)), any(map(any, k))), [round(x, 1) for r in (0, 1) for x in (same[0][r], same[1][r])]
    far = [(q["run_distance"] > 12).sum() * to45 for q in (V, L)]
    k = [within(x, 12, 1.2) for x in far]
    out["intra-peaks-far-apart"] = grade(all(k), any(k)), [round(x, 1) for x in far]
    R = "R" if m6 == "a" else "R_both"
    rv, rl = np.nanmean(V[R], 0), np.nanmean(L[R], 0)
    top = [r.argmax() == 0 for r in (rv, rl)]
    k = [within(rv[0], .64, .059), within(rl[0], .60, .078)]
    out["fig3a-overlap-lowest-threshold"] = grade(all(k + top), any(k) or all(top)), [round(rv[0], 3), round(rl[0], 3)]
    falls, lower = [(np.diff(r) < 0).all() for r in (rv, rl)], [r[4] < r[0] for r in (rv, rl)]
    out["fig3a-overlap-falls-with-threshold"] = grade(all(falls), all(lower) or any(falls)), [rv.round(3).tolist(), rl.round(3).tolist()]
    three = [(rv + rl) / 2, rv, rl]
    k = [[within(r[3], .30, .098), within(r[4], .21, .098)] for r in three]
    out["fig3a-overlap-highest-thresholds"] = grade(any(map(all, k)), any(map(any, k))), [r[3:].round(3).tolist() for r in three]
    none = [[(~(q["V"][:, :, 4] > 0).any(1)).sum() * to45, (~(q["V"][:, :, 4] > 0).all(1)).sum() * to45] for q in (V, L)]
    k = [[within(none[0][r], 8, .8), within(none[1][r], 18, 1.8)] for r in (0, 1)]
    low_ok = all((q["V"][:, :, 0] > 0).any(1).all() for q in (V, L))
    out["froi-missing-at-highest-threshold"] = (grade(any(map(all, k)), any(map(any, k)) or (none[1][0] > none[0][0] and low_ok)),
                                                [round(none[q][r], 1) for r in (0, 1) for q in (0, 1)])
    hold = []
    for q in (V, L):
        s = q["both"][:, 0] & q["both"][:, 4]
        share = q["Vij"][s] / q["V"][s].min(1)
        hold.append((share[:, 4].mean() < share[:, 0].mean(), np.nanmean(q["centre_distance"][s, 4]) > np.nanmean(q["centre_distance"][s, 0]),
                     share[:, 0].mean(), share[:, 4].mean(), np.nanmean(q["centre_distance"][s, 0]), np.nanmean(q["centre_distance"][s, 4]), int(s.sum())))
    for r, tag in enumerate("ab"):
        out["fig4-fewer-and-separate-voxels:" + tag] = (grade(hold[0][r] and hold[1][r], hold[0][r] or hold[1][r]),
                                                         [round(float(x), 2) for h in hold for x in h[2 + 2 * r:4 + 2 * r]])
    C = "C" if m6 == "a" else "C_both"
    cv, cl = np.nanmean(V[C], 0), np.nanmean(L[C], 0)
    top = [r.argmax() == 0 for r in (cv, cl)]
    k = [within(cv[0], .50, .098), within(cl[0], .45, .098)]
    out["fig3b-contiguous-lowest-threshold"] = grade(all(k + top), any(k) or all(top)), [round(cv[0], 3), round(cl[0], 3)]
    k, lower = [within(cv[4], .27, .098), within(cl[4], .21, .118)], [r[4] < r[0] for r in (cv, cl)]
    out["fig3b-contiguous-highest-threshold"] = grade(all(k + lower), any(k) or all(lower)), [round(cv[4], 3), round(cl[4], 3)]
    qual = all(r.argmax() == 0 and r[4] < r[0] for r in (rv, rl, cv, cl))
    gap = [abs(x[t] - y[t]) for x, y in ((rv, cv), (rl, cl)) for t in (0, 4)]
    out["fig3b-similar-to-fig3a"] = grade(qual and max(gap) <= .165, qual or max(gap) <= .165), [round(x, 3) for x in gap]
    # words over consonants, at each threshold t: (a) some subjects lack an active voxel though all have one for words
    wc, w = V["wc_peak"], V["peak_z"]
    r_wc = np.nanmean(V["wc_R"], 0)
    res = []
    for t, level in enumerate(THRESHOLDS):
        group = V["words_consonants"]["z"] > level
        a, b = bool((wc <= level).any() and (w > level).all()), bool(r_wc[t] < np.nanmean(V["R"], 0)[t])
        res.append((level, group, int((wc <= level).sum()), int((w <= level).sum()), a, round(r_wc[t], 2), b,
                    grade(group and (a or b), group)))
    out["words-over-consonants-group-only"] = res[2][-1], res
    return out


# ---------------------------------------------------------------- single claims

OCCIPITAL = (22, 23, 24, 32, 36, 40, 47, 48)       # Harvard-Oxford numbers of the occipital lobe's parts
INFERIOR_TEMPORAL = (14, 15, 16, 37, 38, 39)       # inferior temporal gyrus and temporal fusiform cortex


def whole_brain(study, f, contrast, chunk=20000, factor=1.0):
    """Group Z of a contrast kept by WHOLE_BRAIN, on the 2 mm grid of the brain (FLAME stage 1). `factor` multiplies the
    first level standard errors, as in Study.rescaled."""
    k = WHOLE_BRAIN.index(contrast)
    runs = np.array([[run[f]["brain"][:, k] for run in r["runs"]] for r in study.results], np.float64)
    c, v, _ = fixed_effects(np.moveaxis(runs[:, :, 0], 1, 0), np.moveaxis(runs[:, :, 1], 1, 0) * factor ** 2, 0)
    enough = np.isfinite(c).sum(0) >= len(c) / 2
    z = np.full(c.shape[1], np.nan)
    idx = np.where(enough)[0]
    for i in range(0, len(idx), chunk):
        j = idx[i:i + chunk]
        z[j] = flame1(c[:, j], v[:, j])[1]
    vol = np.full(study.template.brain2.shape, np.nan)
    vol[study.template.brain2] = z
    return vol


def cluster_extent(study, vol, level, xyz):
    """Of the cluster above `level` that holds the voxel nearest xyz: size, and the share of the occipital and
    inferior temporal atlas regions of each hemisphere it covers."""
    t = study.template
    lab = ndimage.label(np.nan_to_num(vol, nan=-9) > level, np.ones((3, 3, 3)))[0]
    d = np.linalg.norm(t.grid2 - np.array(xyz), axis=-1)
    d[lab == 0] = np.inf
    c = lab == lab[np.unravel_index(np.argmin(d), d.shape)]
    atlas = sample(t.atlas, t.atlas_affine, t.grid2.reshape(-1, 3).astype(float), order=0).reshape(c.shape).astype(int)
    x = t.grid2[..., 0]
    out = {"voxels": int(c.sum()), "ml": c.sum() * 8 / 1000, "nearest_mm": float(d.min())}
    for name, codes in (("occipital", OCCIPITAL), ("inferior temporal", INFERIOR_TEMPORAL)):
        for side, s in (("left", x < 0), ("right", x > 0)):
            m = np.isin(atlas, codes) & s & t.brain2
            out[f"{side} {name}"] = round(float(c[m].mean()), 2)
    return out


def peak_labels(study, m, name):
    """Harvard-Oxford label of each subject's peak, from the atlas fitted to their own scan (warp_atlas)."""
    names = {15: "inferior temporal, posterior", 16: "inferior temporal, temporooccipital", 23: "lateral occipital, inferior",
             38: "temporal fusiform, posterior", 39: "temporal occipital fusiform", 40: "occipital fusiform",
             36: "lingual", 48: "occipital pole", 13: "middle temporal, temporooccipital", 0: "none"}
    lab = [int(study.results[s]["atlas"][i]) for s, i in enumerate(m[name]["peak_index"])]
    return [names.get(q, str(q)) for q in lab]


# ---------------------------------------------------------------- behaviour

def behaviour(files):
    """Every trial with item, condition, target (the same item as the trial before) and response.

    `pressed` is the response as recorded in the trial's row (reading b); `pressed_time` assigns each press,
    at onset + rt, to the last stimulus shown before it, until the next one (reading a). The last trial of a
    block counts presses for 1 s.
    """
    rows = []
    for name in sorted(f for f in files if f.endswith("_events.tsv")):
        d = read_events(files[name])
        d.insert(0, "sub", name[:6])
        d.insert(1, "run", int(name.split("run-")[1][:2]))
        if d.item.isna().all():
            continue
        d["target"] = (d.item == d.item.shift()) & (d.condition == d.condition.shift())
        d["pressed"] = d.rt.notna()
        press = (d.onset + d.rt / 1000).dropna().values
        k = np.searchsorted(d.onset.values, press, side="right") - 1
        ok = press - d.onset.values[k] <= 1.1
        d["pressed_time"] = np.isin(np.arange(len(d)), k[ok])
        rows.append(d)
    return pd.concat(rows, ignore_index=True)


def dprime(trials, treatment, constant=None):
    """d' per subject, condition and run. Rates of 0 and 1: 'a' replaced by 1/(2N) and 1 - 1/(2N), 'b' the
    log-linear correction, 'c' replaced by a constant and 1 minus it (criterion of behav-dprime-category)."""
    q = trials.groupby(["sub", "condition", "run", "target"]).pressed.agg(["sum", "size"]).unstack()
    h, nh, f, nf = (q[a][b].values.astype(float) for a, b in (("sum", True), ("size", True), ("sum", False), ("size", False)))
    if treatment == "a":
        H, F = np.clip(h / nh, 1 / (2 * nh), 1 - 1 / (2 * nh)), np.clip(f / nf, 1 / (2 * nf), 1 - 1 / (2 * nf))
    elif treatment == "b":
        H, F = (h + 0.5) / (nh + 1), (f + 0.5) / (nf + 1)
    else:
        H, F = np.clip(h / nh, constant, 1 - constant), np.clip(f / nf, constant, 1 - constant)
    return pd.Series(stats.norm.ppf(H) - stats.norm.ppf(F), index=q.index, name="d").reset_index()


def anova(table, value, subject, factors):
    from statsmodels.stats.anova import AnovaRM
    a = AnovaRM(table, value, subject, factors).fit().anova_table
    return a.rename(columns={"F Value": "F", "Num DF": "df1", "Den DF": "df2", "Pr > F": "p"})


_STUDY = None


def _score(job):
    reading, kw = job
    m = measure(_STUDY, reading, **kw)
    return {q: judge(m, q) for q in "ab"}


def score(study, jobs, workers=4):
    """judge() under both readings of M6 for each (reading, options of measure) in jobs, in parallel."""
    import multiprocessing
    global _STUDY
    _STUDY = study                  # the forked workers share it without a copy
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:
        return list(pool.map(_score, jobs))


def leave_four_out(m):
    """{claim: share of all choices of 45 of the 49 subjects that would reproduce it}, for one result of measure().

    Every one of the 211,876 choices is taken, so nothing is drawn at random. Only claims about individuals are covered;
    the group peak is that of all 49 subjects (leave_four_out_group has the claims on group maps, count_choices the
    labels of the peaks and anova_choices the numbers of active voxels). The rules are those of judge(), M6 reading (a).
    """
    V, L, n = m["ventral"], m["lateral"], m["n"]
    out4 = left_out(n)
    total = lambda x: np.nansum(x) - np.nansum(np.asarray(x, float)[out4], 1)
    mean = lambda x: total(x) / total(np.isfinite(x))
    near = lambda x, e, t: np.abs(x - e) <= t + 1e-9
    sd = lambda x: np.sqrt((total((x - x.mean()) ** 2) - total(x - x.mean()) ** 2 / 45) / 44)
    res = {}
    res["inter-words-all-have-peak"], res["inter-objects-all-have-peak"] = total(V["peak_z"] < 3.15) == 0, total(L["peak_z"] < 2.43) == 0
    s = [sd(V["peak_xyz"][:, i]) for i in range(3)]
    res["inter-words-rostrocaudal-spread"] = near(s[0], 5, .5) & near(s[1], 7, .7) & near(s[2], 5, .5) & (s[1] > s[0]) & (s[1] > s[2])
    w, o = [mean(V[k]) for k in ("to_group", "to_printed")], [mean(L[k]) for k in ("to_group", "to_printed")]
    res["inter-words-distance-to-group"] = near(w[0], 15.2, 1.5) | near(w[1], 15.2, 1.5)
    res["inter-objects-distance-to-group"] = (near(o[0], 9.2, 1) & (o[0] < w[0])) | (near(o[1], 9.2, 1) & (o[1] < w[1]))
    res["intra-peak-distance"] = near(mean(V["run_distance"]), 7.4, .74) & near(mean(L["run_distance"]), 8.3, .83)
    res["intra-peaks-same-place"] = np.any([near(total(V[k] <= 3), 17, 1.7) & near(total(L[k] <= 3), 11, 1.1) for k in ("run_distance", "run_offset")], 0)
    res["intra-peaks-far-apart"] = near(total(V["run_distance"] > 12), 12, 1.2) & near(total(L["run_distance"] > 12), 12, 1.2)
    rv, rl, cv, cl = ([mean(q[k][:, t]) for t in range(5)] for q, k in ((V, "R"), (L, "R"), (V, "C"), (L, "C")))
    top = lambda r: np.all([r[0] > x for x in r[1:]], 0)
    res["fig3a-overlap-lowest-threshold"] = near(rv[0], .64, .059) & near(rl[0], .60, .078) & top(rv) & top(rl)
    res["fig3a-overlap-falls-with-threshold"] = np.all([np.diff(r, axis=0) < 0 for r in (rv, rl)], (0, 1))
    three = [[(a + b) / 2 for a, b in zip(rv, rl)], rv, rl]
    res["fig3a-overlap-highest-thresholds"] = np.any([near(r[3], .30, .098) & near(r[4], .21, .098) for r in three], 0)
    none = lambda q, how: ~getattr(q["V"][:, :, 4] > 0, how)(1)
    res["froi-missing-at-highest-threshold"] = np.any([near(total(none(V, h)), 8, .8) & near(total(none(L, h)), 18, 1.8) for h in ("any", "all")], 0)
    res["fig3b-contiguous-lowest-threshold"] = near(cv[0], .50, .098) & near(cl[0], .45, .098) & top(cv) & top(cl)
    res["fig3b-contiguous-highest-threshold"] = near(cv[4], .27, .098) & near(cl[4], .21, .118) & (cv[4] < cv[0]) & (cl[4] < cl[0])
    gap = [np.abs(a[t] - b[t]) for a, b in ((rv, cv), (rl, cl)) for t in (0, 4)]
    res["fig3b-similar-to-fig3a"] = np.all([top(r) for r in (rv, rl, cv, cl)], 0) & (np.max(gap, 0) <= .165)
    for tag, sign in (("a", -1), ("b", 1)):
        hold = []
        for q in (V, L):
            x = q["Vij"] / np.maximum(q["V"].min(1), 1) if tag == "a" else q["centre_distance"]
            x = np.where((q["both"][:, 0] & q["both"][:, 4])[:, None], x, np.nan)
            hold.append(sign * (mean(x[:, 4]) - mean(x[:, 0])) > 0)
        res["fig4-fewer-and-separate-voxels:" + tag] = hold[0] & hold[1]
    return {k: float(np.mean(v)) for k, v in res.items()}


def left_out(n):
    """Every choice of the subjects to leave out so that 45 of n stay."""
    from itertools import combinations
    return np.array(list(combinations(range(n), n - 45)))


def count_choices(*counts):
    """Share of the choices of 45 subjects in which every count is within tolerance: (one bool per subject, expected, tolerance)."""
    out4 = left_out(len(counts[0][0]))
    return float(np.mean(np.all([np.abs(np.sum(x) - np.asarray(x, int)[out4].sum(1) - e) <= t + 1e-9 for x, e, t in counts], 0)))


def anova_choices(table):
    """{effect: p for every choice of 45 subjects}, for a table of sub, run, threshold, n: the F tests of anova(), written
    with orthonormal contrasts so that all the choices are computed at once."""
    y = table.pivot(index="sub", columns=["run", "threshold"], values="n").sort_index(axis=1).values.astype(float)
    out4, helmert = left_out(len(y)), lambda k: np.linalg.qr(np.column_stack([np.ones(k), np.eye(k)[:, :-1]]))[0][:, 1:]
    one = lambda k: np.full((k, 1), k ** -0.5)
    res = {}
    for name, c in (("run", np.kron(helmert(2), one(5))), ("threshold", np.kron(one(2), helmert(5))), ("run:threshold", np.kron(helmert(2), helmert(5)))):
        x = y @ c
        s, ss = x.sum(0) - x[out4].sum(1), (x ** 2).sum() - (x[out4] ** 2).sum((1, 2))
        between = (s ** 2).sum(1) / 45
        df = c.shape[1]
        res[name] = stats.f.sf((between / df) / ((ss - between) / (44 * df)), df, 44 * df)
    return res


def _group_choices(job):
    """For every choice of 45 subjects, the group peak of a contrast in a region, and mean and Z of some contrasts there.

    FLAME is run at the eight voxels that ordinary least squares ranks highest, and the peak is the highest of those.
    """
    name, contrast, read, idx = job
    fe, var = _STUDY.fe[MAIN[0]]
    k = _STUDY.names.index(contrast)
    c = fe[:, k][:, idx]
    ok = np.isfinite(c).astype(float)
    c = np.nan_to_num(c)
    out4 = left_out(len(c))
    keep = np.ones((len(out4), len(c)))
    keep[np.arange(len(out4))[:, None], out4] = 0
    top = np.empty((len(out4), 8), int)
    for i in range(0, len(out4), 1000):
        w = keep[i:i + 1000]
        n, s = w @ ok, w @ c
        t = s / np.sqrt(n * (w @ c ** 2 - s ** 2 / n) / (n - 1))
        z = np.sign(t) * np.sqrt((n - 1) * np.log1p(t ** 2 / (n - 1)))          # rises with Z, whatever n is
        top[i:i + 1000] = np.argpartition(-z, 7, axis=1)[:, :8]
    who = np.where(keep > 0)[1].reshape(-1, 45).T

    def flame(q, at):
        a, b = (x[:, _STUDY.names.index(q)][:, idx] for x in (fe, var))
        parts = [flame1(a[who[:, i:i + 5000], at[i:i + 5000]], b[who[:, i:i + 5000], at[i:i + 5000]]) for i in range(0, len(at), 5000)]
        return tuple(np.concatenate(x) for x in zip(*parts))
    rank = np.argmax([flame(contrast, top[:, j])[1] for j in range(8)], 0)
    at = top[np.arange(len(top)), rank]
    got = {q: flame(q, at) for q in read}
    return ROI_XYZ[idx[at]], got


def leave_four_out_group(study, m, workers=4):
    """{claim: (share of all choices of 45 subjects that would reproduce it, lowest and highest Z)} for the claims on group maps,
    and for each choice Z of [objects > words] at the ventral peak for objects.

    FLAME is run at the eight voxels that ordinary least squares ranks highest, as FLAME over the whole mask is too slow
    for 211,876 choices. The extent of the cluster (group-lateral-objects-over-words) is not computed again.
    """
    import multiprocessing
    global _STUDY
    _STUDY = study
    jobs = [("ventral", "objects", ["objects", "objects_words", "objects_fix", "words"]), ("ventral", "words", ["words"]), ("ventral", "words_consonants", ["words_consonants"]),
            ("lateral", "objects", ["objects", "objects_words"]), ("lateral", "words", ["words"]), ("lateral", "objects_words", ["objects_words"])]
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:
        r = dict(zip([j[:2] for j in jobs], pool.map(_group_choices, [(*j, m[j[0]]["group_voxels"]) for j in jobs])))
    res = {}
    for claim, key, xyz, z, tol in (("group-words-ventral-peak", ("ventral", "words"), (-42, -50, -20), 7.7, .77), ("group-objects-ventral-peak", ("ventral", "objects"), (-40, -58, -20), 7.9, .79),
                                    ("group-objects-lateral-peak", ("lateral", "objects"), (-41, -78, -9), 7.5, .75), ("group-words-lateral-peak", ("lateral", "words"), (-37, -84, -11), 6.9, .69)):
        at, got = r[key]
        zs = got[key[1]][1]
        res[claim] = np.all(np.abs(at - np.array(xyz)) <= 6, 1) & (np.abs(zs - z) <= tol + 1e-9), zs
    got = r["ventral", "objects"][1]
    zs = got["objects_words"][1]
    res["group-ventral-objects-words-equal"] = (zs <= 3.09) & (got["objects_fix"][0] >= got["words"][0]), zs
    a, b = r["lateral", "objects_words"][1]["objects_words"][1], r["lateral", "objects"][1]["objects_words"][1]
    res["group-lateral-objects-over-words"] = (np.abs(a - 5.9) <= .59 + 1e-9) | (np.abs(b - 5.9) <= .59 + 1e-9), np.concatenate([a, b])
    v, out4 = m["ventral"], left_out(m["n"])
    left = lambda x: np.nansum(x) - np.nansum(np.asarray(x, float)[out4], 1)
    some, every = left(v["wc_peak"] <= 3.09) > 0, left(v["peak_z"] <= 3.09) == 0
    less = left(v["wc_R"][:, 2]) / left(np.isfinite(v["wc_R"][:, 2])) < left(v["R"][:, 2]) / left(np.isfinite(v["R"][:, 2]))
    zs = r["ventral", "words_consonants"][1]["words_consonants"][1]
    res["words-over-consonants-group-only"] = (zs > 3.09) & ((some & every) | less), zs
    return {k: (float(np.mean(ok)), float(z.min()), float(z.max())) for k, (ok, z) in res.items()}, got["objects_words"][1]


def read_header(record):
    """The NIfTI header at the start of a .nii.gz file, from its first 64 kB."""
    content = _get(record["urls"][0], {"Range": "bytes=0-65535"})
    start = 10
    if content[3] & 8:
        start = content.index(b"\0", start) + 1
    return nib.Nifti1Header(zlib.decompressobj(-15).decompress(content[start:])[:348], check=False)
