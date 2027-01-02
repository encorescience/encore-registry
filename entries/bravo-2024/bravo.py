"""Loading and analysis of OpenNeuro ds006564 (snapshot 1.0.1) for Bravo et al. (2024).

The BOLD files of the dataset are already processed by the authors with SPM12 as the SI Appendix
(fMRI Data analysis) describes: slice timing, realignment, normalization to MNI at 3 mm, and 6 mm
smoothing. What is left is the statistics. They are written here in Python after SPM12's own code
(github.com/spm/spm12 at commit 03ac9473cad402407b6472228377c0167fdc54b8, file named in each
function), since SPM12 needs MATLAB.

Where the parameters come from
- Repetition time 2 s, high-pass filter 256 s, canonical haemodynamic response, four regressors
  (consonance, dissonance, visual alone, control): SI Appendix, fMRI Data analysis (claims file M1, M2).
- Onsets and durations of the 37 chords in each condition: the authors' timing files
  (Timings_Design_matrix_A.tsv and _B.tsv) in the figshare archive that the SI Appendix names
  (10.6084/m9.figshare.21345240.v1). The same archive identifies the 38 subjects (claims file O6).
- Voxel p < 0.001 and cluster p < 0.05 FWE: claims file M3. Random field theory: claims file O4.
- PPI seeds within 24 mm of the group peak and inside the anatomical area, 6 mm spheres: SI Appendix,
  PPI analysis (claims file M4).
- Microtime resolution 16 and reference bin 8, AR(1) noise model, grand mean scaling to 100, analysis
  threshold 0.8 of the global mean, 18-connected clusters: SPM12 defaults. The paper states none of them.
"""
import gzip
import io
import json
import multiprocessing as mp
import re
import urllib.request
import zipfile
import zlib

import fsspec
import matplotlib.pyplot as plt
import nibabel as nib
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from scipy import ndimage, signal, stats
from scipy.special import gamma, gammaln

DATASET, TAG = "ds006564", "1.0.1"
TASK = "natrestpendulous"
FIGSHARE = "https://ndownloader.figshare.com/files/41385375"  # the one file of 10.6084/m9.figshare.21345240.v1
# The atlas is AAL (Tzourio-Mazoyer et al. 2002), the one WFU PickAtlas offers and whose names the paper's tables use.
AAL_COMMIT = "17d4249f02e4acd517ad2a12da9fb8689457c605"
AAL_URL = "https://raw.githubusercontent.com/brainspaces/aal116/" + AAL_COMMIT + "/"
SHEET = ("https://docs.google.com/spreadsheets/d/1RtUboA4nd4tg-X9HG_LaLM2eXA8GFAXzZ7xLzVXM2zE/"
         "export?format=csv&gid=1356882045")  # "General Behavioural Table", linked from the dataset's README

TR, NSCAN = 2.0, 403
T, T0 = 16, 8          # SPM12 defaults (stats.fmri.t, stats.fmri.t0)
DT = TR / T
HPF = 256.0
SHAPE = (53, 63, 52)
AFFINE = np.array([[-3., 0, 0, 78], [0, 3, 0, -112], [0, 0, 3, -70], [0, 0, 0, 1]])
CONDS = ("consonance", "dissonance", "visual", "control")


# ------------------------------------------------------------------ files
def list_files(tag=TAG):
    """All files of a snapshot (the pinned one), name -> record (size, id, urls)."""
    q = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
         % (DATASET, tag))
    req = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                                 {"Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(req, timeout=120))
    return {f["filename"]: f for f in d["data"]["snapshot"]["files"]}


def bold_name(sub):
    return f"sub-{sub:02d}/func/sub-{sub:02d}_task-{TASK}_bold.nii.gz"


def read_bytes(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=300) as r:
                return r.read()
        except Exception:
            if i == tries - 1:
                raise


def load_bold(url):
    """The 4D image in memory as (voxels in Fortran order, scans), uint16 scaled as stored."""
    raw = zlib.decompress(read_bytes(url), 31)
    hdr = nib.Nifti1Header(raw[:348])
    shape = hdr.get_data_shape()
    assert shape == SHAPE + (NSCAN,) and np.allclose(hdr.get_best_affine(), AFFINE)
    off = int(hdr["vox_offset"])
    a = np.frombuffer(raw, hdr.get_data_dtype(), int(np.prod(shape)), off).reshape(-1, NSCAN, order="F")
    slope, inter = hdr.get_slope_inter()
    return a, (1.0 if slope is None else slope), (0.0 if inter is None else inter)


def open_figshare():
    """The authors' archive, read by byte ranges. It is not downloaded."""
    return zipfile.ZipFile(fsspec.open(FIGSHARE, block_size=2 ** 19).open())


def figshare_subjects(z):
    """Subject number -> name of its timing file, for the subjects in the authors' archive."""
    out = {}
    for n in z.namelist():
        m = re.match(r"fMRI_Data/(\d+)_EPIs/Timings_Design_matrix_([AB])\.tsv$", n)
        if m:
            out[int(m.group(1))] = (m.group(2), n)
    return out


def figshare_volumes(subs):
    """Subject -> (number of volumes, first, last) from the authors' archive, one NIfTI file per volume."""
    with open_figshare() as z:
        runs = {}
        for n in z.namelist():
            m = re.match(r"fMRI_Data/(\d+)_EPIs/swarf.*\.nii$", n)
            if m and int(m.group(1)) in subs:
                runs.setdefault(int(m.group(1)), []).append(n)
        read = lambda n: np.asarray(nib.Nifti1Image.from_bytes(z.read(n)).dataobj, np.float32)
        return {s: (len(v), read(min(v)), read(max(v))) for s, v in runs.items()}


def read_timing(z, name):
    """Condition -> array of (onset, duration) in seconds from the first volume of the run."""
    d = pd.read_csv(io.BytesIO(z.read(name)), sep="\t", decimal=",")
    out = {}
    for i in range(4):
        typ, on, du = (d.iloc[:, 3 * i + k] for k in range(3))
        key = {"cons": "consonance", "diss": "dissonance", "visu": "visual", "ctrl": "control"}[typ[0][:4]]
        out[key] = np.column_stack([on, du]).astype(float)
    return out


def read_ratings():
    """Version, sex code and the three ratings (button 7 to 10 -> 1 to 4). Only these columns are kept."""
    d = pd.read_csv(io.BytesIO(read_bytes(SHEET)))
    d = d[pd.to_numeric(d["fMRI code"], errors="coerce").between(100001, 100043)]
    out = pd.DataFrame({"sub": d["fMRI code"].astype(int) - 100000, "version": d["Version"],
                        "sex": pd.to_numeric(d["Gender"])})
    for c, k in (("Diss_Pend", "dissonance"), ("Valone_Pend", "visual"), ("Cons_Pend", "consonance")):
        out[k] = pd.to_numeric(d[c], errors="coerce") - 6
    return out.set_index("sub")


def load_aal():
    """AAL labels (1 to 116) on the grid of the data, nearest voxel of the 2 mm atlas, and name -> number."""
    img = nib.Nifti1Image.from_bytes(gzip.decompress(read_bytes(AAL_URL + "aal116MNI.nii.gz")))
    names = read_bytes(AAL_URL + "aal116NodeNames.txt").decode().split()
    lab = np.asarray(img.dataobj).astype(int)
    codes = np.unique(lab[lab > 0])
    assert len(codes) == len(names) == 116
    v = np.rint(np.linalg.inv(img.affine)[:3] @ np.vstack([grid_mm(), np.ones(np.prod(SHAPE))])).astype(int)
    ok = np.all((v >= 0) & (v < np.array(lab.shape)[:, None]), axis=0)
    out = np.zeros(v.shape[1], int)
    x = lab[tuple(v[:, ok])]
    out[ok] = np.where(x > 0, np.searchsorted(codes, x) + 1, 0)
    return out.reshape(SHAPE), {n: i + 1 for i, n in enumerate(names)}


def grid_mm():
    """MNI coordinates (3 x voxels, C order) of the data's grid."""
    return AFFINE[:3, :3] @ np.indices(SHAPE).reshape(3, -1) + AFFINE[:3, 3:]


# ------------------------------------------------------------------ first level (spm_fMRI_design, spm_spm)
def spm_hrf(dt):
    """Canonical response at bins of dt seconds (spm_hrf.m: peak 6 s, undershoot 16 s, ratio 6, 32 s)."""
    d = dt / T
    u = np.arange(np.ceil(32 / d) + 1)
    h = stats.gamma.pdf(u, 6, scale=1 / d) - stats.gamma.pdf(u, 16, scale=1 / d) / 6
    h = h[(np.arange(np.floor(32 / dt) + 1) * T).astype(int)]
    return h / h.sum()


def stimulus(ev, zero=False):
    """Stimulus function in microtime (spm_get_ons.m), without its 32 bins of padding, and the padded one."""
    on, du = ev[:, 0], ev[:, 1] * (0 if zero else 1)
    sf = np.zeros(NSCAN * T + 128)
    amp = 1.0 if du.any() else 1 / DT
    a = np.floor(on / DT + 0.5).astype(int) + 32
    b = a + np.floor(du / DT + 0.5).astype(int) + 1
    np.add.at(sf, a[a < len(sf)], amp)
    np.add.at(sf, b[b < len(sf)], -amp)
    return np.cumsum(sf)[:NSCAN * T + 32]


def convolve_sample(x, t0=T0):
    """Convolve a padded stimulus function with the canonical response and sample it once per scan."""
    return np.convolve(x, spm_hrf(DT))[:len(x)][np.arange(NSCAN) * T + t0 + 31]


def dct(n, k):
    """spm_dctmtx.m."""
    c = np.sqrt(2 / n) * np.cos(np.pi * (2 * np.arange(n)[:, None] + 1) * np.arange(k) / (2 * n))
    c[:, 0] = 1 / np.sqrt(n)
    return c


def hpf_basis():
    return dct(NSCAN, int(np.fix(2 * NSCAN * TR / HPF + 1)))[:, 1:]


def ar_components(a=0.2):
    """The two components of SPM12's AR(1) model (spm_Ce.m, spm_Q.m)."""
    def q(x):
        k = np.tril(x ** np.abs(np.subtract.outer(np.arange(NSCAN), np.arange(NSCAN))))
        k[np.abs(k) <= 1e-4] = 0
        return (lambda c: c[np.abs(np.subtract.outer(np.arange(NSCAN), np.arange(NSCAN)))])((k @ k.T)[:, 0])
    d = (q(a + 1e-4) - q(a - 1e-4)) / 2e-4
    return [q(a) - d * a, q(a) + d * a]


def reml(yy, x, q, n=1, iters=32):
    """Covariance components by ReML (spm_reml.m, without its pruning of components)."""
    x = np.linalg.svd(x, full_matrices=False)[0]
    h = np.array([1.0] + [0.0] * (len(q) - 1))
    for _ in range(iters):
        ic = np.linalg.inv(sum(a * b for a, b in zip(h, q)))
        icx = ic @ x
        p = ic - icx @ np.linalg.inv(x.T @ icx) @ icx.T
        pq = [p @ b for b in q]
        u = np.eye(len(yy)) - p @ yy / n
        g = np.array([-np.sum(a * u.T) * n / 2 for a in pq]) - np.exp(-8) * h
        hh = np.array([[-np.sum(a * b.T) * n / 2 for b in pq] for a in pq]) - np.exp(-8) * np.eye(len(q))
        dh = -np.linalg.solve(hh, g)
        h = h + dh
        if g @ dh < 1e-1:
            break
    return sum(a * b for a, b in zip(h, q)), h


class FirstLevel:
    """SPM12's first level for one run: scaled data, AR(1) whitening, high-pass filter, least squares."""

    def __init__(self, raw, slope=1.0, inter=0.0):
        m = raw.mean(0) * slope + inter                     # spm_global: mean of the voxels above mean / 8
        y = raw * np.float32(slope) + np.float32(inter)
        g = np.array([y[y[:, i] > m[i] / 8, i].mean(dtype=float) for i in range(NSCAN)])
        keep = np.all(y > 0.8 * g, axis=1) & (np.ptp(y, axis=1) > 0)
        self.mask, self.globals = keep, g
        self.y = (y[keep] * np.float32(100 / g.mean())).T.astype(np.float32)   # scans x voxels
        self.x0 = hpf_basis()
        self.q = ar_components()

    def filt(self, a):
        return a - self.x0 @ (self.x0.T @ a)

    def fit(self, x, ar=True):
        """x: regressors of interest; a constant is added. Returns the betas. ar=False leaves out the whitening."""
        x = np.column_stack([x, np.ones(NSCAN)])
        k, r = x.shape[1] - 1, NSCAN - x.shape[1] - self.x0.shape[1]
        f = self.filt(x)
        ky = self.filt(self.y)
        b = np.linalg.pinv(f) @ ky
        rss = ((ky - f @ b) ** 2).sum(0)
        c = self.filt(np.ones((NSCAN, 1)))
        rss0 = ((ky - c @ (np.linalg.pinv(c) @ ky)) ** 2).sum(0)
        sel = (rss0 - rss) / k > stats.f.isf(0.001, k, r) * rss / r
        ys = self.y[:, sel] * np.sqrt(r / rss[sel]).astype(np.float32)
        v, h = reml(ys.astype(float) @ ys.T.astype(float) / sel.sum(), np.column_stack([x, self.x0]), self.q)
        v = v * NSCAN / np.trace(v) if ar else np.eye(NSCAN)
        e, u = np.linalg.eigh(v)
        self.w = (u / np.sqrt(e)) @ u.T
        self.x = self.filt(self.w @ x)
        self.pinv = np.linalg.pinv(self.x)
        self.wy = self.filt(self.w.astype(np.float32) @ self.y).astype(np.float32)
        beta = self.pinv @ self.wy
        self.df = r
        self.s2 = ((self.wy - self.x @ beta) ** 2).sum(0) / r
        self.beta, self.nsel = beta, int(sel.sum())
        return beta

    def tmap(self, c):
        c = np.r_[c, np.zeros(self.x.shape[1] - len(c))]
        return c @ self.beta / np.sqrt(self.s2 * (c @ self.pinv @ self.pinv.T @ c))

    def volume(self, v):
        """In-mask values -> volume with NaN outside. Raw voxels are in Fortran order."""
        out = np.full(len(self.mask), np.nan, np.float32)
        out[self.mask] = v
        return out.reshape(SHAPE, order="F")

    def eigenvariate(self, idx):
        """First eigenvariate of the voxels idx, adjusted for the constant (spm_regions.m)."""
        y = (self.wy[:, idx] - self.x[:, -1:] @ self.beta[-1:, idx]).astype(float)
        u, s, vt = np.linalg.svd(y, full_matrices=False)
        d = np.sign(vt[0].sum())
        return u[:, 0] * d * s[0] / np.sqrt(y.shape[1])

    @property
    def confounds(self):
        return np.column_stack([self.x[:, -1], self.x0])


# ------------------------------------------------------------------ PPI (spm_peb_ppi.m)
def ppi_regressors(seed, psy, w, x0):
    """SPM12's interaction term (deconvolved seed), and the product of seed and convolved contrast."""
    hrf = spm_hrf(DT)
    n, nt = NSCAN, T
    xb = dct(n * nt + 128, n)
    hx = signal.fftconvolve(xb, hrf[:, None], axes=0)[np.arange(n) * nt + 128]
    xb = xb[128:]
    yc = seed - x0 @ np.linalg.lstsq(x0, seed, rcond=None)[0]
    # spm_PEB with the two fixed covariances spm_peb_ppi gives it: noise I/4 and neuronal coefficients
    # with variance n / trace(hx'hx). Both are constants there, so nothing is estimated.
    d, q = w @ hx, n / np.sum(hx ** 2)
    iv = np.linalg.inv(np.eye(n) / 4 + q * d @ d.T)
    r = seed - x0 @ np.linalg.solve(x0.T @ iv @ x0, x0.T @ iv @ seed)
    xn = xb @ (q * d.T @ (iv @ r))
    xn -= xn.mean()
    p = psy[32:] - psy[32:].mean()
    k = np.arange(n) * nt + T0 - 1
    inter = np.convolve(p * xn, hrf)[k]
    pc = np.convolve(p, hrf)[k]
    return {"deconvolved": np.column_stack([inter - inter.mean(), yc, pc]),
            "product": np.column_stack([yc * (pc - pc.mean()), yc, pc])}


# ------------------------------------------------------------------ one subject
GROUP_PEAK = {"lMOG": ((-15, -94, 8), "Occipital_Mid_L"), "rCAL": ((12, -94, 8), "Calcarine_R"),
              "rMTG": ((51, -70, -1), "Temporal_Mid_R")}


def sphere(centre, radius):
    return np.sum((grid_mm() - np.array(centre, float)[:, None]) ** 2, 0) <= radius ** 2 + 1e-6


def analyse_subject(url, timing, aal, names, extra=True, shift=0.0):
    """Everything taken from one subject's run: condition betas under each timing reading, PPI
    contrast images, region time series for the DCM, and checks. The run itself is not kept.
    shift: seconds added to every onset in one more variant (beta_shift)."""
    raw, sl, ic = load_bold(url)
    out = {"first": raw[:, 0].reshape(SHAPE, order="F").astype(np.float32) * sl + ic,
           "last": raw[:, -1].reshape(SHAPE, order="F").astype(np.float32) * sl + ic}
    fl = FirstLevel(raw, sl, ic)
    del raw
    stim = {c: stimulus(timing[c]) for c in CONDS}
    base = np.column_stack([convolve_sample(stim[c]) for c in CONDS])
    if extra:
        zero = np.column_stack([convolve_sample(stimulus(timing[c], zero=True)) for c in CONDS])
        block = base.copy()
        block[:, 2] = convolve_sample(stimulus(np.array([[timing["visual"][0, 0], 125.0]])))
        first = np.column_stack([convolve_sample(stim[c], 1) for c in CONDS])
        for k, x, ar in (("zero", zero, True), ("block", block, True), ("slice1", first, True), ("noar", base, False)):
            out["beta_" + k] = np.stack([fl.volume(b) for b in fl.fit(x, ar)[:4]])
        if shift:
            x = np.column_stack([convolve_sample(stimulus(timing[c] + [shift, 0])) for c in CONDS])
            out["beta_shift"] = np.stack([fl.volume(b) for b in fl.fit(x)[:4]])
    beta = fl.fit(base)
    out["beta_dur"] = np.stack([fl.volume(b) for b in beta[:4]])
    out.update(mask=fl.volume(np.ones(fl.mask.sum())) == 1, nsel=fl.nsel, globals=fl.globals)
    # mean auditory time course, for the check of the clock
    lab = aal.reshape(-1)
    fort = np.arange(np.prod(SHAPE)).reshape(SHAPE).reshape(-1, order="F")[fl.mask]    # C index of each in-mask voxel
    aud = np.isin(lab[fort], [names["Heschl_L"], names["Heschl_R"]])
    out["auditory"] = fl.filt(fl.y[:, aud].mean(1).astype(float))
    vis = np.isin(lab[fort], [names[a + h] for a in ("Calcarine", "Occipital_Mid") for h in ("_L", "_R")])
    out["visual"] = fl.filt(fl.y[:, vis].mean(1).astype(float))
    if extra:
        t = fl.tmap(np.array([-1.0, 1, 0, 0]))
        voi = {}
        for r, (pk, area) in GROUP_PEAK.items():
            near = sphere(pk, 24)[fort] & (lab[fort] == names[area])
            if near.any() and t[near].max() > 0:
                j = np.flatnonzero(near)[np.argmax(t[near])]
                c = grid_mm()[:, fort[j]]
                ts = fl.eigenvariate(sphere(c, 6)[fort])
                voi[r] = {"peak": c, "t": float(t[j]), "y": ts}
            fix = sphere(pk, 6)[fort]
            voi[r + "_fixed"] = {"peak": np.array(pk, float), "y": fl.eigenvariate(fix) if fix.sum() else None}
        out["voi"], out["x0"] = voi, fl.confounds
        w = fl.w
        psy = stim["dissonance"] - stim["consonance"]
        for r in ("lMOG", "rCAL"):
            if r in voi:
                for k, x in ppi_regressors(voi[r]["y"], psy, w, fl.confounds).items():
                    out[f"ppi_{r}_{k}"] = fl.volume(fl.fit(x)[0])
    return out


def _job(a):
    return a[0], analyse_subject(*a[1:])


def analyse_all(jobs, workers=4):
    """jobs: (subject, url, timing, aal, names, extra, shift). Each worker holds one run at a time."""
    with mp.get_context("fork").Pool(workers) as p:
        return dict(p.imap_unordered(_job, jobs, chunksize=1))


# ------------------------------------------------------------------ second level and random field theory
def resels(mask, fwhm):
    """Resel counts of a search volume (spm_resels_vol.c)."""
    m = np.pad(mask, 1)
    a = lambda *ax: np.logical_and.reduce([np.roll(m, [-i for i in s], (0, 1, 2)) for s in ax]).sum()
    o, x, y, z = (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)
    xy, xz, yz, xyz = (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)
    p, ex, ey, ez = m.sum(), a(o, x), a(o, y), a(o, z)
    fxy, fxz, fyz = a(o, x, y, xy), a(o, x, z, xz), a(o, y, z, yz)
    c = a(o, x, y, z, xy, xz, yz, xyz)
    rx, ry, rz = 1 / np.asarray(fwhm)
    return np.array([p - (ex + ey + ez) + (fyz + fxz + fxy) - c,
                     (ex - fxy - fxz + c) * rx + (ey - fxy - fyz + c) * ry + (ez - fxz - fyz + c) * rz,
                     (fxy - c) * rx * ry + (fxz - c) * rx * rz + (fyz - c) * ry * rz,
                     c * rx * ry * rz])


def smoothness(res, mask, df):
    """FWHM in voxels from the residual images over their SD (spm_est_smoothness.m).
    SPM takes the derivatives of the trilinear interpolant, which are forward differences."""
    n = len(res)
    d = [np.diff(res, axis=i + 1, append=np.nan) for i in range(3)]
    ok = mask & np.all([np.isfinite(x).all(0) for x in d], axis=0)
    g = np.stack([x[:, ok] for x in d])
    l = np.einsum("inv,jnv->vij", g, g) / df
    img = np.sqrt(np.maximum(np.linalg.det(l), 0) / (4 * np.log(2)) ** 3).mean()
    xyz = np.sqrt(np.einsum("vii->vi", l) / (4 * np.log(2))).mean(0)
    return 1 / (img ** (1 / 3) * xyz / np.prod(xyz) ** (1 / 3))


def rf_p(k, t, df, r):
    """P of a cluster of k resels (or, with k = 0, of a peak) above t, FWE corrected (spm_P_RF.m, one image)."""
    a = 4 * np.log(2)
    b = np.exp(gammaln((df + 1) / 2) - gammaln(df / 2))
    c = (1 + t ** 2 / df) ** ((1 - df) / 2)
    ec = np.maximum([stats.t.sf(t, df), a ** .5 / (2 * np.pi) * c,
                     a / (2 * np.pi) ** 1.5 * c * t / (df / 2) ** .5 * b,
                     a ** 1.5 / (2 * np.pi) ** 2 * c * ((df - 1) * t ** 2 / df - 1)], np.finfo(float).eps)
    g = np.sqrt(np.pi) / gamma(np.arange(1, 5) / 2)
    em = r / g * (ec * g)
    ek = ec[0] * g[0] * r[3] / em[3]
    p = np.exp(-(gamma(2.5) / ek) ** (2 / 3) * k ** (2 / 3)) if k else 1.0
    return float(-np.expm1(-(em.sum() + np.finfo(float).eps) * p))


def group_test(imgs, aal, names, roi=None, groups=None, p_voxel=0.001, p_cluster=0.05):
    """SPM one-sample t-test (or, with groups of 1 and 0, the two-sample one, first minus second) with
    cluster inference over the analysis mask, or over roi as SPM's small volume correction does."""
    y = np.asarray(imgs, float)
    n = len(y)
    mask = np.isfinite(y).all(0) & (np.ptp(y, axis=0) > 0)
    if groups is None:
        m, df = y.mean(0), n - 1
        res = y - m
        s2 = (res ** 2).sum(0) / df
        se = np.sqrt(s2 / n)
    else:
        g = np.asarray(groups, bool)
        m1, m0 = y[g].mean(0), y[~g].mean(0)
        m, res = m1 - m0, np.where(g[:, None, None, None], y - m1, y - m0)
        df, s2 = n - 2, None
        # SPM12 default, unequal variances: the variance ratio is pooled over voxels, as its ReML estimate is
        sel = mask & ((m ** 2) / ((res ** 2).sum(0) / df * (1 / g.sum() + 1 / (~g).sum())) > stats.f.isf(.001, 1, df))
        pool = (res ** 2).sum(0) / df
        use = sel if sel.sum() > 10 else mask
        v1, v0 = [((res[k] ** 2).sum(0) / (k.sum() - 1) / pool)[use].mean() for k in (g, ~g)]
        wt = np.where(g, v1, v0) * n / (v1 * g.sum() + v0 * (~g).sum())
        res = res / np.sqrt(wt)[:, None, None, None]
        s2 = (res ** 2).sum(0) / df
        se = np.sqrt(s2 * (wt[g][0] / g.sum() + wt[~g][0] / (~g).sum()))
    with np.errstate(invalid="ignore", divide="ignore"):
        t = np.where(mask, m / se, np.nan)
        fwhm = smoothness(res / np.sqrt(s2), mask, df)
    search = mask if roi is None else mask & roi
    r = resels(search, fwhm)
    u = stats.t.isf(p_voxel, df)
    lab, k = ndimage.label(np.nan_to_num(t) * search > u, ndimage.generate_binary_structure(3, 2))
    inv = {v: a for a, v in names.items()}
    xyz = grid_mm().reshape((3,) + SHAPE)
    clusters, sig = [], np.zeros(SHAPE, bool)
    for i in range(1, k + 1):
        c = lab == i
        size = int(c.sum())
        p = rf_p(size / np.prod(fwhm), u, df, r)
        j = np.unravel_index(np.argmax(np.where(c, t, -np.inf)), SHAPE)
        num, cnt = np.unique(aal[c], return_counts=True)
        regs = {inv.get(a, "unlabelled"): int(b) for a, b in sorted(zip(num, cnt), key=lambda q: -q[1])}
        clusters.append({"size": size, "p": p, "t": float(t[j]), "p_peak": rf_p(0, t[j], df, r),
                         "peak": tuple(int(q) for q in xyz[(slice(None),) + j]), "regions": regs})
        if p < p_cluster:
            sig |= c
    clusters.sort(key=lambda c: (c["p"], -c["size"]))
    return {"t": t, "df": df, "n": n, "u": u, "fwhm": fwhm * 3, "resels": r, "mask": mask, "search": search,
            "clusters": clusters, "sig": sig}


def voxels_in(res, aal, names, regions):
    """Significant voxels and highest t in each region."""
    return {r: (int((res["sig"] & (aal == names[r])).sum()),
                float(np.nanmax(np.where(res["search"] & (aal == names[r]), res["t"], np.nan))))
            for r in regions}


def show(res, title, top=12):
    print(f"{title}: n = {res['n']}, threshold t({res['df']}) > {res['u']:.2f}, smoothness "
          f"{np.round(res['fwhm'], 1)} mm, {int(res['search'].sum())} voxels, {res['resels'][3]:.0f} resels")
    s = [c for c in res["clusters"] if c["p"] < 0.05]
    if not s:
        print("  no significant cluster")
    for c in s + res["clusters"][len(s):len(s) + 1]:
        print(f"  {'' if c['p'] < .05 else '(not significant) '}k = {c['size']}, cluster p = {c['p']:.2g}, peak t = "
              f"{c['t']:.2f} at {c['peak']} (peak p FWE {c['p_peak']:.2g}); " +
              ", ".join(f"{a} {b}" for a, b in list(c["regions"].items())[:top]))


# ------------------------------------------------------------------ figures
BLUE, ORANGE, AQUA, INK, GREY = "#257de0", "#f47230", "#00b894", "#191919", "#9c9c9c"
TMAP = LinearSegmentedColormap.from_list("t", ["#0e3d7e", "#257de0", "#efefef", "#ec4647", "#7e1515"])


def slices(axes, res, zs, vmax=8):
    """Axial slices of a t map, left of the brain on the left, significant clusters outlined. Returns the image."""
    for ax, z in zip(axes, zs):
        k = int(round((z + 70) / 3))
        ext = [79.5, -79.5, -113.5, 75.5]
        im = ax.imshow(np.where(res["mask"], res["t"], np.nan)[:, :, k].T, origin="lower", extent=ext, cmap=TMAP,
                       vmin=-vmax, vmax=vmax, interpolation="nearest")
        if res["sig"][:, :, k].any():
            ax.contour(np.linspace(78, -78, 53), np.linspace(-112, 74, 63), res["sig"][:, :, k].T.astype(float),
                       levels=[0.5], colors=INK, linewidths=1)
        ax.set(xlim=(-80, 80), ylim=(-113, 76), xticks=[], yticks=[], title=f"z = {3 * k - 70} mm")
        ax.text(-76, 66, "L", color="#666666")
        for s in ax.spines.values():
            s.set_visible(False)
    return im


def map_figure(res, zs, title, counts=None, paper=None, vmax=8, labels=("here", "paper's table")):
    """t map, and beside it the significant voxels per region here and in the paper's table (or another map)."""
    fig = plt.figure(figsize=(3 * len(zs) + (4.5 if counts else 0), 3.9), layout="constrained")
    g = fig.add_gridspec(1, len(zs) + (1 if counts else 0), width_ratios=[1] * len(zs) + ([1.3] if counts else []))
    axes = [fig.add_subplot(g[0, i]) for i in range(len(zs))]
    im = slices(axes, res, zs, vmax)
    fig.colorbar(im, ax=axes, location="bottom", shrink=0.4, label="t (black outline: significant cluster)")
    if counts:
        ax = fig.add_subplot(g[0, -1])
        y = np.arange(len(counts))
        a = [v[0] for v in counts.values()]
        ax.barh(y - 0.2, a, 0.36, color=BLUE, label=labels[0])
        if paper:
            b = [paper.get(r, 0) for r in counts]
            ax.barh(y + 0.2, b, 0.36, color=ORANGE, label=labels[1])
            for i, v in enumerate(b):
                ax.text(v, i + 0.2, f" {v}", va="center", fontsize=8)
        for i, v in enumerate(a):
            ax.text(v, i - 0.2, f" {v}", va="center", fontsize=8)
        ax.set_yticks(y, list(counts), fontsize=8)
        ax.invert_yaxis()
        ax.margins(x=0.15)
        ax.set_xlabel("voxels in significant clusters")
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(frameon=False, fontsize=8)
    fig.suptitle(title)
    plt.show()
