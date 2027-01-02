"""Loading, SPM-style statistics and regions for OpenNeuro ds005851 (Callaghan et al. 2014).

Every file is read into memory from the snapshot's pinned addresses; nothing is written to disk.

Where the parameters come from (M1 to M7 are the shared methods in claims/callaghan-2014.yaml, which
cite the paper's Methods):

- Maps (M1): the dataset's tissue-weighted maps (``VBQ_TWsmooth``) for the four parameters, and its
  Jacobian-modulated GM maps, smoothed here at 6 mm FWHM, for the VBM.
- Model (M2): age, gender, total intracranial volume, scanner, and a constant (a standard choice).
- Tests (M3): voxel-wise p < 0.05 after family-wise correction by Gaussian random field theory "as
  implemented in SPM" (Methods, SPM analysis in the brain). The formulas are SPM's published ones: the
  roughness of the normalised residuals (Kiebel et al. 1999), resel counts and Euler characteristic
  densities (Worsley et al. 1996), and the lower of the random field and the Bonferroni thresholds.
  SPM8 estimates roughness from at most 64 residual images; all 138 are used here, and the notebook shows
  the limits with 64 as well.
- Masks (M4): the dataset's GM and WM masks; ``average_tissue`` allows them to be rebuilt.
- Regions (M5): AAL; Talairach Daemon labels for the red nucleus, the substantia nigra and the lobes of
  white matter (the source of the WFU toolbox's labels); the JHU ICBM-DTI-81 and the Juelich atlases for tracts.
"""

import gzip
import io
import time
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import ndimage, optimize, special, stats

DATASET, TAG = "ds005851", "1.0.1"
GRAPHQL = "https://openneuro.org/crn/graphql"
AAL_URL = ("https://raw.githubusercontent.com/fieldtrip/fieldtrip/"
           "ee55cf48f327f10eb62396733f85fe3c3873def1/template/atlas/aal/ROI_MNI_V4")
FSL_URL = ("https://git.fmrib.ox.ac.uk/fsl/data_atlases/-/raw/"
           "b3ad6133f723052d8295c48c68bbc8ab05961874/")
SHAPE = (181, 217, 181)
MAPS = {"MT": "MTsat", "R1": "R1map", "R2s": "R2starmap", "PD": "PDmap"}
# To the paper's units: R2* is stored per millisecond and R1 per 1000 s (see the notebook's data check).
SCALE = {"MT": 1.0, "R1": 1e-3, "R2s": 1e3, "PD": 1.0}
THREADS = 6


# ---------------------------------------------------------------- reading
def fetch(url, tries=5, **kw):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=300, **kw)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(2 ** k)


def list_files(tag=TAG):
    """{file name: {size, id, urls}} of a snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    for k in range(5):
        r = requests.post(GRAPHQL, json={"query": q}, timeout=120)
        if r.ok:
            break
        time.sleep(2 ** k)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def read_image(files, name):
    """(array, header) of a gzipped NIfTI file, in memory."""
    im = nib.Nifti1Image.from_bytes(gzip.decompress(fetch(files[name]["urls"][0])))
    return np.asarray(im.dataobj, dtype=np.float32), im.header


def participants(files):
    return pd.read_csv(io.BytesIO(fetch(files["participants.tsv"]["urls"][0])), sep="\t")


def smoothed_name(sub, param, tissue):
    return (f"derivatives/VBQ_TWsmooth/sub-{sub}/anat/"
            f"sub-{sub}_space-MNI_desc-{tissue}smo_{MAPS[param]}.nii.gz")


def tissue_name(sub, tissue):
    return (f"derivatives/SPM8_dartel/sub-{sub}/anat/"
            f"sub-{sub}_MTsat_space-MNI_desc-mod_label-{tissue}_probseg.nii.gz")


def load_maps(files, subs, param, tissue, flat):
    """(people by voxels in the paper's units, the voxels kept, the voxels left out and their values) for one
    parameter in one tissue class.

    A voxel where any person's map is 0 has no value for that person (the smoothed maps are 0 where the
    tissue is absent). It is left out, as SPM's implicit mask does by default for integer images.
    """
    out = np.empty((len(subs), flat.size), np.float32)

    def one(i):
        out[i] = read_image(files, smoothed_name(subs[i], param, tissue))[0].ravel()[flat] * SCALE[param]

    with ThreadPoolExecutor(THREADS) as ex:
        list(ex.map(one, range(len(subs))))
    ok = (out != 0).all(0)
    return out[:, ok], flat[ok], (flat[~ok], out[:, ~ok])


def load_tissue(files, subs, tissue, flat=None, fwhm=6):
    """Sum of the modulated maps, each person's volume in litres, and (with flat) the smoothed maps."""
    total, vol = np.zeros(SHAPE, np.float64), np.zeros(len(subs))
    out = None if flat is None else np.empty((len(subs), flat.size), np.float32)

    def one(i):
        d = read_image(files, tissue_name(subs[i], tissue))[0]
        d = np.nan_to_num(d)
        vol[i] = d.sum(dtype=np.float64) / 1e6
        if out is not None:
            out[i] = smooth(d, fwhm).ravel()[flat]
        return d

    with ThreadPoolExecutor(4) as ex:
        for k in range(0, len(subs), 8):  # few volumes in memory at a time
            for d in ex.map(one, range(k, min(k + 8, len(subs)))):
                total += d
    return total / len(subs), vol, out


def qform_positions(files, subs):
    """The rigid position SPM8's Dartel import kept in the qform of each person's flow field.

    Returns the 4 x 4 transform from MNI-aligned to scanner millimetres of each person. Only the header is
    used, so the start of each file is enough.
    """
    import zlib

    def one(s):
        n = f"derivatives/SPM8_dartel/sub-{s}/anat/sub-{s}_MTsat_desc-dartelwarps.nii.gz"
        b = fetch(files[n]["urls"][0], headers={"Range": "bytes=0-3000"})
        h = nib.Nifti1Header.from_fileobj(io.BytesIO(zlib.decompressobj(31).decompress(b)[:352]))
        return h.get_qform() @ np.linalg.inv(h.get_sform())

    with ThreadPoolExecutor(THREADS) as ex:
        return np.array(list(ex.map(one, subs)))


def smooth(d, fwhm):
    """Isotropic Gaussian smoothing of 1 mm data with SPM's kernel (Gaussian convolved with the voxel)."""
    s = (fwhm / np.sqrt(8 * np.log(2))) ** 2
    x = np.arange(-int(np.ceil(6 * np.sqrt(s))), int(np.ceil(6 * np.sqrt(s))) + 1, dtype=float)
    w1, w2, w3 = np.sqrt(1 / (2 * s)), -0.5 / s, np.sqrt(s / (2 * np.pi))
    k = (0.5 * (special.erf(w1 * (x + 1)) * (x + 1) + special.erf(w1 * (x - 1)) * (x - 1)
                - 2 * special.erf(w1 * x) * x)
         + w3 * (np.exp(w2 * (x + 1) ** 2) + np.exp(w2 * (x - 1) ** 2) - 2 * np.exp(w2 * x ** 2)))
    k = np.clip(k, 0, None)
    k /= k.sum()
    for ax in range(3):
        d = ndimage.convolve1d(d, k, axis=ax, mode="constant")
    return d


# ---------------------------------------------------------------- statistics
def design(p, tiv=None):
    """Age, gender (male 1), intracranial volume, scanner (trio 1), constant."""
    return np.column_stack([p.age, p.sex == "M", p.TIV if tiv is None else tiv,
                            p.scanner == "trio", np.ones(len(p))]).astype(float)


def ols(X, y, col=0):
    """Slope, t and degrees of freedom of one column; y may have many columns."""
    y = np.asarray(y, float)
    iX = np.linalg.pinv(X)
    b = iX @ y
    df = X.shape[0] - np.linalg.matrix_rank(X)
    s2 = ((y - X @ b) ** 2).sum(0) / df
    return b[col], b[col] / np.sqrt(s2 * np.linalg.inv(X.T @ X)[col, col]), df


def t_without_zeros(X, y, least=100):
    """t of the first column at each voxel, using only the people whose value there is not 0.

    nan where fewer than ``least`` people have a value (a choice of this attempt, for a check on the voxels that
    ``load_maps`` leaves out).
    """
    w = (y != 0).astype(float)
    y = np.asarray(y, float)
    n = w.sum(0)
    out = np.full(y.shape[1], np.nan)
    k = np.flatnonzero(n >= least)
    w, y, n = w[:, k], y[:, k], n[k]
    inv = np.linalg.pinv(np.einsum("iv,ia,ib->vab", w, X, X, optimize=True))
    b = np.einsum("vab,vb->va", inv, np.einsum("ia,iv->va", X, y))
    rss = (w * (y - X @ b.T) ** 2).sum(0)
    out[k] = b[:, 0] / np.sqrt(rss / (n - X.shape[1]) * inv[:, 0, 0])
    return out


def ec_density(t, df):
    """Euler characteristic densities of a t field, dimensions 0 to 3 (Worsley et al. 1996; spm_P_RF)."""
    a, g = 4 * np.log(2), (1 + t ** 2 / df) ** ((1 - df) / 2)
    return np.array([stats.t.sf(t, df), np.sqrt(a) / (2 * np.pi) * g,
                     a / (2 * np.pi) ** 1.5 * g * t / np.sqrt(df / 2)
                     * np.exp(special.gammaln((df + 1) / 2) - special.gammaln(df / 2)),
                     a ** 1.5 / (2 * np.pi) ** 2 * g * ((df - 1) * t ** 2 / df - 1)])


def resel_counts(mask, fwhm):
    """Resels of a 3D mask, dimensions 0 to 3 (spm_resels_vol)."""
    m = mask
    ex, ey, ez = m[1:] & m[:-1], m[:, 1:] & m[:, :-1], m[:, :, 1:] & m[:, :, :-1]
    fxy, fxz, fyz = ex[:, 1:] & ex[:, :-1], ex[:, :, 1:] & ex[:, :, :-1], ey[:, :, 1:] & ey[:, :, :-1]
    c = (fxy[:, :, 1:] & fxy[:, :, :-1]).sum()
    P, (ex, ey, ez, fxy, fxz, fyz) = m.sum(), (int(v.sum()) for v in (ex, ey, ez, fxy, fxz, fyz))
    r = 1 / np.asarray(fwhm)
    return np.array([P - (ex + ey + ez) + (fxy + fxz + fyz) - c,
                     (ex - fxy - fxz + c) * r[0] + (ey - fxy - fyz + c) * r[1] + (ez - fxz - fyz + c) * r[2],
                     (fxy - c) * r[0] * r[1] + (fxz - c) * r[0] * r[2] + (fyz - c) * r[1] * r[2],
                     c * r.prod()])


class Fit:
    """One voxel-wise regression: age slope, t of age, t of scanner, and family-wise thresholds."""

    def __init__(self, Y, flat, X, nres=None):
        n, nv = Y.shape
        self.flat, self.nvox = flat, nv
        self.df = n - np.linalg.matrix_rank(X)
        iX, cov = np.linalg.pinv(X), np.linalg.inv(X.T @ X)
        pos = np.full(np.prod(SHAPE), -1, np.int64)
        pos[flat] = np.arange(nv)
        nx = np.array([SHAPE[1] * SHAPE[2], SHAPE[2], 1])
        nb = np.stack([pos[flat + s] for s in nx])  # the mask stays clear of the volume's edge
        ok = (nb >= 0).all(0)
        b = (iX @ Y).astype(np.float64)
        rss = np.zeros(nv)
        R = np.empty_like(Y)
        H = np.eye(n) - X @ iX
        for k in range(0, nv, 100000):
            R[:, k:k + 100000] = H @ Y[:, k:k + 100000]
        rss = np.einsum("ij,ij->j", R, R, dtype=np.float64)
        sd = np.sqrt(rss / self.df)
        self.beta = b[0]
        with np.errstate(divide="ignore", invalid="ignore"):
            self.t = np.where(sd > 0, b[0] / (sd * np.sqrt(cov[0, 0])), 0)
            self.t_scanner = np.where(sd > 0, b[3] / (sd * np.sqrt(cov[3, 3])), 0)
            R /= np.sqrt(rss).astype(np.float32)
        # roughness of the normalised residuals, forward differences inside the mask (spm_est_smoothness)
        L = np.zeros((6, int(ok.sum())))
        j, nbk = np.flatnonzero(ok), nb[:, ok]
        # all residual images, or nres evenly spaced ones as SPM8 does (64 by default)
        use = range(n) if nres is None else np.round(np.linspace(0, n - 1, nres)).astype(int)
        for i in use:
            g = R[i][nbk] - R[i][j]
            for q, (u, v) in enumerate([(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]):
                L[q] += g[u] * g[v]
        L *= n / len(use)
        xx, yy, zz, xy, xz, yz = L
        det = xx * yy * zz + 2 * xy * yz * xz - yz ** 2 * xx - xy ** 2 * zz - xz ** 2 * yy
        a = 4 * np.log(2)
        good = np.isfinite(det)
        rimg = np.sqrt(np.clip(det[good], 0, None) / a ** 3).mean()
        rxyz = np.sqrt(L[:3, good] / a).mean(1)
        self.fwhm = 1 / (rimg ** (1 / 3) * rxyz / rxyz.prod() ** (1 / 3))
        m = np.zeros(np.prod(SHAPE), bool)
        m[flat] = True
        self.resels = resel_counts(m.reshape(SHAPE), self.fwhm)

    def threshold(self, alpha=0.05, sides=1):
        """Height of t at family-wise alpha: the lower of the random field and the Bonferroni thresholds.

        sides=2 gives the height of |t| for the F test of one regressor, since F(1, df) is t squared and its
        Euler characteristic densities are twice those of t.
        """
        rf = optimize.brentq(lambda t: 1 - np.exp(-sides * (self.resels * ec_density(t, self.df)).sum()) - alpha, 3.5, 15)
        return min(rf, stats.t.isf(alpha / self.nvox / sides, self.df))


# ---------------------------------------------------------------- regions
def _nii(url):
    b = fetch(url)
    im = nib.Nifti1Image.from_bytes(gzip.decompress(b) if url.endswith("gz") else b)
    return np.asarray(im.dataobj), im.affine


def load_aal(tie=1):
    """(labels on the dataset's 1 mm grid, {value: name}) of the 116 AAL areas.

    The atlas has 2 mm voxels; each 1 mm voxel takes the nearest one (a standard choice). Every other 1 mm
    voxel lies halfway between two; tie=1 takes the later one and tie=0 the earlier one.
    """
    d, aff = _nii(AAL_URL + ".nii")
    idx = [np.minimum((np.arange(n) + tie) // 2, s - 1) for n, s in zip(SHAPE, d.shape)]
    names = {}
    for line in fetch(AAL_URL + ".txt").decode().split("\n"):
        q = line.split()
        if len(q) == 3:
            names[int(q[2])] = q[1]
    return d.astype(np.int32)[np.ix_(*idx)], names


def _fsl(name):
    d, aff = _nii(FSL_URL + name)
    return d[:181, :217, :181]


def xyz():
    """MNI millimetres of the grid's three axes."""
    return 90 - np.arange(181), np.arange(217) - 126, np.arange(181) - 72


def load_tracts():
    """{set: {structure: mask}}. Set "JHU" is the ICBM-DTI-81 atlas; set "Juelich" is the histological atlas,
    at its usual 25% probability, for the tracts only.

    The JHU label named "corticospinal tract" covers the brainstem only (z = -55 to -22 mm; kept as "stem"), so
    the JHU tract is that label with the cerebral peduncle and the posterior limb of the internal capsule, which the
    tract runs through. The JHU "optic radiation" is the label "posterior thalamic radiation (include optic
    radiation)". Both are choices of this attempt; the paper names no atlas for tracts."""
    j = _fsl("JHU/JHU-ICBM-labels-1mm.nii.gz")
    lab = {"genu": [3], "body": [4], "splenium": [5], "CST_L": [8, 16, 20], "CST_R": [7, 15, 19], "stem_L": [8], "stem_R": [7],
           "OR_L": [30], "OR_R": [29], "SOF_L": [44], "SOF_R": [43]}
    jhu = {k: np.isin(j, v) for k, v in lab.items()}
    m = _fsl("Juelich/Juelich-prob-1mm.nii.gz")
    jue = {k: m[..., i] >= 25 for k, i in {"CST_R": 97, "CST_L": 98, "OR_R": 107, "OR_L": 108,
                                         "SOF_R": 111, "SOF_L": 112}.items()}
    return {"JHU": jhu, "Juelich": jue}


def load_talairach():
    """Red nucleus and substantia nigra by side, and the lobe of every voxel ("L Frontal Lobe", ...)."""
    d = _fsl("Talairach/Talairach-labels-1mm.nii.gz")
    lab = {int(e.get("index")): e.text.split(".") for e in ET.fromstring(fetch(FSL_URL + "Talairach.xml")).iter("label")}
    out, lobes = {}, {}
    for i, q in lab.items():
        for full, short in (("Red Nucleus", "RN"), ("Substania Nigra", "SN")):
            if full in q[-1] and q[0].split()[0] in ("Left", "Right"):
                k = f"{short}_{q[0][0]}"
                out[k] = out.get(k, np.zeros(SHAPE, bool)) | (d == i)
        if q[1] in ("Frontal Lobe", "Parietal Lobe", "Temporal Lobe", "Occipital Lobe"):
            lobes.setdefault(q[1].split()[0], []).append(i)
    return out, {k: np.isin(d, v) for k, v in lobes.items()}


def brett_outline(mask):
    """A Talairach label of FSL placed in MNI space by another transform (a check on the atlas, not the main outline).

    FSL brings the Talairach Daemon labels to MNI space with the affine of Lancaster et al. (2007). Other tools use
    the piecewise affine of Brett (mni2tal). Here each MNI voxel goes to Talairach space by Brett's transform, and
    from there to FSL's atlas by the inverse of Lancaster's.
    """
    lanc = np.array([[.9464, .0034, -.0026, -1.0680], [-.0083, .9479, -.0580, -1.0239], [.0053, .0617, .9010, 3.1883], [0, 0, 0, 1]])
    inv = np.linalg.inv(lanc)
    above = np.array([[.99, 0, 0], [0, .9688, .0460], [0, -.0485, .9189]])
    below = np.array([[.99, 0, 0], [0, .9688, .0420], [0, -.0485, .8390]])
    b = np.argwhere(mask)
    sl = tuple(slice(lo - 12, hi + 13) for lo, hi in zip(b.min(0), b.max(0)))
    g = np.stack(np.meshgrid(*[a[q] for a, q in zip(xyz(), sl)], indexing="ij"), -1).astype(float)
    tal = np.where(g[..., 2:] >= 0, g @ above.T, g @ below.T)
    m = tal @ inv[:3, :3].T + inv[:3, 3]
    i = np.rint(np.stack([90 - m[..., 0], m[..., 1] + 126, m[..., 2] + 72], -1)).astype(int)
    out = np.zeros(SHAPE, bool)
    out[sl] = mask[i[..., 0], i[..., 1], i[..., 2]]
    return out


AAL_LOBES = {  # AAL areas of each lobe; insula, cingulate, medial temporal and deep nuclei belong to none
    "Frontal": ["Precentral", "Frontal_", "Rolandic", "Supp_Motor", "Olfactory", "Rectus"],
    "Parietal": ["Postcentral", "Parietal_", "SupraMarginal", "Angular", "Precuneus", "Paracentral"],
    "Temporal": ["Heschl", "Temporal_"],
    "Occipital": ["Calcarine", "Cuneus", "Lingual", "Occipital_", "Fusiform"],
}


def lobe_of(name):
    for k, v in AAL_LOBES.items():
        if any(name.startswith(q) for q in v):
            return k


def callosum_from_mt(mt, level, width=5):
    """Genu, body and splenium drawn on the cohort's mean MT map (reading (a) of M5).

    The callosum is the bright connected band within ``width`` mm of the midline above ``level``, found from
    the brightest voxel of the anterior part. Its front-to-back length within 5 mm of the midline is divided as in
    Hofer and Frahm (2006): the anterior sixth is the genu, the posterior quarter the splenium. The paper gives no
    rule, so the level, the width and the division are choices of this attempt; the notebook varies the first two.
    Beyond about 15 mm the band runs into the white matter around the callosum, which is as bright.
    """
    x, y, z = xyz()
    box = np.zeros(SHAPE, bool)
    box[np.ix_(abs(x) <= width, (y > -50) & (y < 45), (z > -5) & (z < 40))] = True
    hot = (mt > level) & box
    # the fornix, thalamus and brainstem are cut off by opening along z at the midline slab
    lab, n = ndimage.label(ndimage.binary_erosion(hot))
    seed = np.zeros(SHAPE, bool)
    seed[np.ix_(abs(x) <= 3, (y > 20) & (y < 35), (z > 0) & (z < 15))] = True
    counts = np.bincount(lab[seed & (lab > 0)], minlength=n + 1)
    cc = ndimage.binary_dilation(lab == counts.argmax()) & hot
    yy = np.flatnonzero(cc[abs(x) <= 5].any((0, 2)))
    lo, hi = y[yy[0]], y[yy[-1]]
    Y = np.broadcast_to(y[None, :, None], SHAPE)
    L = hi - lo
    return {"genu": cc & (Y > hi - L / 6), "splenium": cc & (Y < lo + L / 4),
            "body": cc & (Y <= hi - L / 6) & (Y >= lo + L / 4)}


# ---------------------------------------------------------------- plots
def outlines(axes, mask, colour, cuts):
    """Draw the edge of a volume over the slices that ``slices`` drew with the same cuts."""
    x, y, z = xyz()
    for ax, (d, mm) in zip(np.ravel(axes), cuts):
        i = {"x": 90 - mm, "y": mm + 126, "z": mm + 72}[d]
        m, h, v = {"x": (mask[i].T, y, z), "y": (mask[:, i].T, x, z), "z": (mask[:, :, i].T, x, y)}[d]
        if m.any():
            ax.contour(h, v, m.astype(float), [0.5], colors=[colour], linewidths=1)


def slices(axes, bg, layers, cuts, legend=True):
    """Draw boolean volumes as colours over slices of a background map.

    layers: [(label, colour, volume)]; cuts: [("x" | "y" | "z", MNI mm)], one per axis. Left is left.
    """
    from matplotlib.colors import ListedColormap
    from matplotlib.patches import Patch

    for ax, (d, mm) in zip(np.ravel(axes), cuts):
        i = {"x": 90 - mm, "y": mm + 126, "z": mm + 72}[d]
        take = {"x": lambda v: v[i, :, :].T, "y": lambda v: v[::-1, i, :].T, "z": lambda v: v[::-1, :, i].T}[d]
        ext = {"x": (-126, 90, -72, 108), "y": (-90, 90, -72, 108), "z": (-90, 90, -126, 90)}[d]
        ax.imshow(take(bg), origin="lower", cmap="gray", extent=ext, vmin=0, vmax=np.percentile(bg[bg > 0], 99.5))
        for _, c, v in layers:
            m = take(v).astype(float)
            ax.imshow(np.ma.masked_equal(m, 0), origin="lower", cmap=ListedColormap([c]), extent=ext,
                      interpolation="nearest", alpha=0.85)
        ax.set_title(f"{d} = {mm:+d} mm", fontsize=9)
        ax.axis("off")
    fig = np.ravel(axes)[0].figure
    if legend:
        fig.suptitle(layers[0][0] if len(layers) == 1 else " / ".join(q[0] for q in layers), fontsize=10)
        fig.legend(handles=[Patch(color=c, label=n) for n, c, _ in layers], loc="lower center", ncol=3,
                   fontsize=8, frameon=False)
