"""Loading and measures for Mather et al. (2020), NeuroImage 210:116560, on OpenNeuro ds002647, snapshot 1.0.1.

Sources of the data
- OPENNEURO ds002647, snapshot 1.0.1 (10.18112/openneuro.ds002647.v1.0.1): events, participants, MRI.
- OSF 2y47s, the authors' own companion project, named in the dataset's README: pupil, behaviour, saliva, and
  the participant table with the raters' LC contrast. Files are read at a fixed version and checked by SHA-256.
- The 20 network maps of Laird et al. (2011) from brainmap.org/icns/maps.zip, checked by SHA-256.

Where a parameter comes from is said at each function: "claims file X" is the shared method X of
claims/mather-2020.yaml, "paper" a passage of the paper, "MELODIC" the default of FSL's melodic (source read at
git.fmrib.ox.ac.uk/fsl/melodic, commit 0017006), "assumption" a choice the paper leaves open, and "standard" a
choice that is not expected to change a result. Nothing is written to disk except the temporary transform files
of ANTs, which are deleted.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_v, "1")

import gzip
import hashlib
import io
import re
import time
import warnings
import zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import ndimage as ndi
from scipy import optimize, stats
from threadpoolctl import threadpool_limits

DATASET, VERSION = "ds002647", "1.0.1"
OSF_NODE = "2y47s"
SUMMARY = ("/IHG_Oddball_Summary_Data.xlsx", 2, "cb435b88f82d72c0b9606206bbb1d0cc404ee11ed3313abc0124fb6fd4870473")
LAIRD_URL = "https://www.brainmap.org/icns/maps.zip"
LAIRD_SHA256 = "054f02205c156be8a339442f5dd2cfb5b2e56ee7fbdf47c7d69b78bcfbb2dd04"
TR, NT = 2.0, 178  # the NIfTI headers of the oddball scans
GROUPS, CONDS = ["HC", "LU", "PM"], ["Control", "IHG"]
_files = {}


# ---------------------------------------------------------------- reading

def get(url, **kw):
    for attempt in range(6):
        try:
            r = requests.get(url, timeout=180, **kw)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if attempt == 5:
                raise
            time.sleep(3 * (attempt + 1))


def files():
    """The snapshot's file list: name -> size, id (checksum) and the URL pinned to the snapshot."""
    if not _files:
        q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, VERSION))
        for attempt in range(5):
            r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
            if r.ok and r.json().get("data"):
                break
            time.sleep(5)
        _files.update({f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]})
    return _files


def read_tsv(name):
    return pd.read_csv(io.BytesIO(get(files()[name]["urls"][0])), sep="\t")


def read_nii(name):
    return nib.Nifti1Image.from_bytes(gzip.decompress(get(files()[name]["urls"][0])))


def read_header(name):
    """NIfTI header from the first bytes of a compressed image."""
    import zlib
    b = zlib.decompressobj(31).decompress(get(files()[name]["urls"][0], headers={"Range": "bytes=0-20000"}))
    return nib.Nifti1Header.from_fileobj(io.BytesIO(b[:352]))


def load_events(run=1):
    names = sorted(k for k in files() if k.endswith(f"task-Oddball_run-{run}_events.tsv"))
    with ThreadPoolExecutor(8) as ex:
        out = list(ex.map(read_tsv, names))
    return pd.concat([d.assign(sub=int(k[4:7])) for k, d in zip(names, out)], ignore_index=True)


def osf_files():
    """The public OSF project's files: path -> version, SHA-256, download address."""
    out = {}

    def walk(u):
        while u:
            j = requests.get(u, timeout=60).json()
            for d in j["data"]:
                a = d["attributes"]
                if a["kind"] == "folder":
                    walk(d["relationships"]["files"]["links"]["related"]["href"])
                else:
                    out[a["materialized_path"]] = dict(version=a["current_version"], size=a["size"],
                                                       sha256=a["extra"]["hashes"]["sha256"],
                                                       url=d["links"]["download"])
            u = j["links"].get("next")
    walk(f"https://api.osf.io/v2/nodes/{OSF_NODE}/files/osfstorage/")
    return out


def osf_read(listing, path, version, sha256):
    b = get(f"{listing[path]['url']}?version={version}")
    assert hashlib.sha256(b).hexdigest() == sha256, path
    return b


def seconds(x):
    """Clock values of the table, which Excel stored partly as durations and partly as times of day."""
    if hasattr(x, "total_seconds"):
        return x.total_seconds()
    return x.hour * 3600 + x.minute * 60 + x.second if hasattr(x, "hour") else np.nan


def load_summary(listing):
    """The authors' participant table, with short names. `cond` is the table's condition."""
    b = osf_read(listing, *SUMMARY)
    s = pd.read_excel(io.BytesIO(b), sheet_name=0)
    s = s[s.Subject.astype(str).str.startswith("Sub")].copy()
    s["sub"] = s.Subject.str[3:].astype(int)
    s["grp"] = s.Group.replace("LUT", "LU")
    s["cond"] = s.TaskCondition
    ren = {"sAA 1 (U/mL)": "saa1", "sAA 2": "saa2", "Average Estradiol": "estradiol", "Average Prog": "progesterone",
           "Estradiol 1": "e1", "Estradiol 2": "e2", "Prog 1": "p1", "Prog 2": "p2",
           "Max PD BW \nTask (px)": "dark_max", "AVG_LC": "lc", "Oddball_RT_Block1": "rt_table",
           "CorrectedOddballAcc": "acc_table", "Comp4_VAN_Loading": "fpn_table",
           "VAN-LC functional_connectivity_DR": "conn_table", "HandgripTask_BaselineMean": "hg_base",
           "HandgripTask_SqueezeMean": "hg_hold", "Age": "age", "Exclude": "exclude"}
    s = s.rename(columns=ren)
    for c in ren.values():
        s[c] = pd.to_numeric(s[c], errors="coerce")
    for k in (1, 2):
        s[f"minutes{k}"] = (s[f"sAA {k} End"].map(seconds) - s[f"sAA {k} Start"].map(seconds)) / 60
    return s.set_index("sub", drop=False)


# ---------------------------------------------------------------- statistics

def _design(cond, grp):
    c = np.where(np.asarray(cond) == "IHG", 1.0, -1.0)
    g = np.asarray(grp)
    e1 = (g == "HC") * 1.0 - (g == "PM")
    e2 = (g == "LU") * 1.0 - (g == "PM")
    return np.column_stack([np.ones(len(c)), c, e1, e2, c * e1, c * e2])


_TERMS = {"mean": [0], "cond": [1], "grp": [2, 3], "cond:grp": [4, 5]}


def _sse(Y, X):
    return ((Y - X @ np.linalg.lstsq(X, Y, rcond=None)[0]) ** 2).sum()


def _ss(Y, X, term, typ):
    full = [0, 1, 2, 3] if typ == 2 and term in ("cond", "grp") else list(range(6))
    red = [i for i in full if i not in _TERMS[term]]
    return _sse(Y, X[:, red]) - _sse(Y, X[:, full])


def anova(d, ys, typ=3, within="event"):
    """2 (condition) x 3 (group) ANOVA, with a within-subject factor when `ys` lists several columns (claims file S1).

    typ is the type of the sums of squares (claims file O1). Within-subject effects are the univariate tests with
    uncorrected degrees of freedom, as printed in the paper.
    """
    ys = [ys] if isinstance(ys, str) else list(ys)
    d = d.dropna(subset=ys)
    Y, X, k = d[ys].to_numpy(float), _design(d.cond, d.grp), len(ys)
    dfe, rows = len(d) - 6, []
    B = Y.sum(1, keepdims=True) / np.sqrt(k)
    E = _sse(B, X)
    for t in ("cond", "grp", "cond:grp"):
        S, df = _ss(B, X, t, typ), len(_TERMS[t])
        rows.append((t, df, dfe, S / df / (E / dfe), S / (S + E)))
    if k > 1:
        W = Y @ np.linalg.svd(np.eye(k) - 1 / k)[0][:, : k - 1]
        E, de = _sse(W, X), dfe * (k - 1)
        for t in ("mean", "cond", "grp", "cond:grp"):
            S, df = _ss(W, X, t, typ), len(_TERMS[t]) * (k - 1)
            rows.append((within if t == "mean" else f"{within}:{t}", df, de, S / df / (E / de), S / (S + E)))
    a = pd.DataFrame(rows, columns=["effect", "df1", "df2", "F", "pes"]).set_index("effect")
    a.insert(3, "p", stats.f.sf(a.F, a.df1, a.df2))
    return a


def emm(d, y, by=None):
    """Estimated marginal means and standard errors by `cond` or `grp` (or overall): {level: (mean, se)}."""
    d = d.dropna(subset=[y])
    X, Y = _design(d.cond, d.grp), d[y].to_numpy(float)
    b = np.linalg.lstsq(X, Y, rcond=None)[0]
    V = np.linalg.inv(X.T @ X) * ((Y - X @ b) ** 2).sum() / (len(d) - 6)
    cells = [(c, g) for c in CONDS for g in GROUPS]
    levels = {"grp": GROUPS, "cond": CONDS, None: ["all"]}[by]
    out = {}
    for lev in levels:
        use = [cg for cg in cells if by is None or cg[1 if by == "grp" else 0] == lev]
        L = _design(*zip(*use)).mean(0)
        out[lev] = (float(L @ b), float(np.sqrt(L @ V @ L)))
    return out


def raw_means(d, y, by):
    return d.dropna(subset=[y]).groupby(by)[y].mean().to_dict()


def posthoc(d, y, a, b):
    """Two sets of rows compared two ways (claims file O2): (a) two-sample t-test, (b) the ANOVA's pooled error.

    For (b) the means are the averages of the cells' means. Returns difference, p(a), p(b)."""
    d = d.dropna(subset=[y])
    ya, yb = d[a(d)][y], d[b(d)][y]
    pa = stats.ttest_ind(ya, yb).pvalue
    X, Y = _design(d.cond, d.grp), d[y].to_numpy(float)
    beta = np.linalg.lstsq(X, Y, rcond=None)[0]
    V = np.linalg.inv(X.T @ X) * ((Y - X @ beta) ** 2).sum() / (len(d) - 6)

    def row(m):
        cells = d[m(d)][["cond", "grp"]].drop_duplicates()
        return _design(cells.cond, cells.grp).mean(0)
    L = row(a) - row(b)
    t = L @ beta / np.sqrt(L @ V @ L)
    return float(ya.mean() - yb.mean()), float(pa), float(2 * stats.t.sf(abs(t), len(d) - 6))


def partial(x, y, *covs):
    """Pearson's r with covariates partialled out, its degrees of freedom and two-sided p (claims file S2)."""
    Z = np.column_stack([np.ones(len(x))] + [np.asarray(c, float) for c in covs])
    res = lambda v: np.asarray(v, float) - Z @ np.linalg.lstsq(Z, np.asarray(v, float), rcond=None)[0]
    r = np.corrcoef(res(x), res(y))[0, 1]
    df = len(x) - 2 - len(covs)
    return float(r), df, float(2 * stats.t.sf(abs(r) * np.sqrt(df / (1 - r * r)), df))


# ---------------------------------------------------------------- MRI preprocessing (claims file O4)
# The paper describes no preprocessing. The steps are those of FSL's group ICA defaults (claims file O4): rigid motion
# correction to the middle volume, 5 mm smoothing, 100 s high-pass, registration to MNI space through the T1 image,
# resampling to 4 mm. FSL cannot be installed from a Python lock file, so each step is written here or done with ANTs
# (deviation). The nonlinear step (ANTs SyN) is added because the locus coeruleus is small (standard).

def _euler(p):
    a, b, c = p[:3]
    Rx = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
    Ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
    Rz = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
    M = np.eye(4)
    M[:3, :3], M[:3, 3] = Rz @ Ry @ Rx, p[3:6]
    return M


def motion_correct(d, vox=3.0):
    """Rigid registration of each volume to the middle one by Gauss-Newton on volumes smoothed 6 mm (standard).

    Returns the resampled series and six parameters per volume (radians, mm about the image centre)."""
    n, sh = d.shape[3], d.shape[:3]
    c, mid = (np.array(sh) - 1) / 2, n // 2
    smooth = lambda v: ndi.gaussian_filter(v, 6 / 2.355 / vox)
    ref = smooth(d[..., mid])
    m = ref > 0.3 * np.percentile(ref, 98)
    m[:2] = m[-2:] = 0
    m[:, :2] = m[:, -2:] = 0
    m[:, :, :2] = m[:, :, -2:] = 0
    ix = np.argwhere(m)[::3]
    g = np.stack([a[tuple(ix.T)] for a in np.gradient(ref)], 1) / vox
    X, r0 = (ix - c) * vox, ref[tuple(ix.T)]
    J = np.column_stack([g[:, 2] * X[:, 1] - g[:, 1] * X[:, 2], g[:, 0] * X[:, 2] - g[:, 2] * X[:, 0],
                         g[:, 1] * X[:, 0] - g[:, 0] * X[:, 1], g, r0])
    Pi = np.linalg.pinv(J)
    P, out, full = np.zeros((n, 6)), np.empty_like(d), np.indices(sh).reshape(3, -1).T
    M = np.eye(4)
    for t in list(range(mid, n)) + list(range(mid - 1, -1, -1)):
        if t == mid - 1:
            M = np.eye(4)
        s = smooth(d[..., t])
        for _ in range(12):
            v = ndi.map_coordinates(s, ((X @ M[:3, :3].T + M[:3, 3]) / vox + c).T, order=1, mode="nearest")
            b = Pi @ (v - r0)
            b = b[:6] / (1 + b[6])
            M = M @ np.linalg.inv(_euler(b))
            if np.abs(b[:3]).max() * 50 < 0.005 and np.abs(b[3:]).max() < 0.005:
                break
        Y = ((full - c) * vox @ M[:3, :3].T + M[:3, 3]) / vox + c
        out[..., t] = ndi.map_coordinates(d[..., t], Y.T, order=3, mode="nearest").reshape(sh)
        R = M[:3, :3]
        P[t] = [np.arctan2(R[2, 1], R[2, 2]), -np.arcsin(R[2, 0]), np.arctan2(R[1, 0], R[0, 0]), *M[:3, 3]]
    return out, P


def highpass_matrix(n=NT, cutoff=100.0):
    """FSL's high-pass filter as a matrix: the residual of a Gaussian-weighted local straight-line fit, demeaned."""
    t, sigma, H = np.arange(n), cutoff / 2 / TR, np.eye(n)
    for i in t:
        w = np.exp(-0.5 * ((t - i) / sigma) ** 2)
        A = np.column_stack([np.ones(n), t - i])
        H[i] -= np.linalg.solve(A.T @ (w[:, None] * A), (w[:, None] * A).T)[0]
    return H @ (np.eye(n) - 1 / n)


def _pmat(p, c):
    p = np.concatenate([p, np.zeros(12 - len(p))])
    M = _euler(np.r_[np.radians(p[:3]), 0, 0, 0])
    U = np.eye(3)
    U[0, 1], U[0, 2], U[1, 2] = p[9:] / 100
    M[:3, :3] = M[:3, :3] @ np.diag(np.exp(p[6:9] / 100)) @ U
    M[:3, 3] = c + p[3:6] - M[:3, :3] @ c
    return M


def mi_register(fixed, fa, mask, moving, ma, ndof=6, init=None, n=20000, stages=((4, 1), (1.5, 0.3)), bins=32):
    """Matrix from fixed mm to moving mm that maximises normalised mutual information over sampled fixed voxels
    (Powell; 6 or 12 degrees of freedom; coarse to fine). The voxel sample uses a fixed seed of 0 and cannot change a
    result beyond the registration's own precision (standard)."""
    rng = np.random.default_rng(0)
    ix = np.argwhere(mask)
    ix = ix[rng.choice(len(ix), min(n, len(ix)), False)]
    X = np.column_stack([ix @ fa[:3, :3].T + fa[:3, 3], np.ones(len(ix))])
    c, iv = X[:, :3].mean(0), np.linalg.inv(ma)
    p = np.zeros(ndof) if init is None else np.array(init, float)
    vm, vf = np.linalg.norm(ma[:3, :3], axis=0), np.linalg.norm(fa[:3, :3], axis=0)
    ent = lambda a: -(a[a > 0] * np.log(a[a > 0])).sum()
    for fwhm, step in stages:
        f = ndi.gaussian_filter(fixed, fwhm / 2.355 / vf)[tuple(ix.T)]
        lo, hi = np.percentile(f, [1, 99])
        fi = np.rint(np.clip((f - lo) / (hi - lo), 0, 1) * (bins - 1)).astype(int)
        ms = ndi.gaussian_filter(moving, fwhm / 2.355 / vm)
        ms = np.clip(ms / np.percentile(ms[ms > 0.05 * ms.max()], 99.5), 0, 1) * (bins - 1)

        def cost(q):
            v = ndi.map_coordinates(ms, (iv @ _pmat(q, c) @ X.T)[:3], order=1, mode="constant")
            k = v.astype(int)
            w, k1 = v - k, np.minimum(k + 1, bins - 1)
            h = (np.bincount(fi * bins + k, 1 - w, bins * bins) + np.bincount(fi * bins + k1, w, bins * bins))
            h = h.reshape(bins, bins) / len(fi)
            return -(ent(h.sum(0)) + ent(h.sum(1))) / ent(h)
        p = optimize.minimize(cost, p, method="Powell",
                              options=dict(xtol=0.02, ftol=1e-6, maxiter=6, direc=np.eye(ndof) * step * 3)).x
    return _pmat(p, c), p


def _grid(res, lo, hi):
    ax = [np.arange(a, b + 0.1, res) for a, b in zip(lo, hi)]
    A = np.diag([res] * 3 + [1.0])
    A[:3, 3] = lo
    return np.stack(np.meshgrid(*ax, indexing="ij"), -1), A


G4, A4 = _grid(4.0, (-90, -126, -72), (90, 90, 108))      # whole brain, 4 mm (MELODIC GUI default resolution)
G2, A2 = _grid(2.0, (-20, -50, -44), (20, -14, -4))       # brainstem box around the locus coeruleus, 2 mm
_tpl = {}


def template():
    """MNI152 T1 template (2 mm, brain only) and brain mask, as shipped inside nilearn."""
    if not _tpl:
        from nilearn import datasets
        m, k = datasets.load_mni152_template(resolution=2), datasets.load_mni152_brain_mask(resolution=2)
        _tpl.update(t=m.get_fdata().astype("f4"), m=k.get_fdata() > 0, a=m.affine)
        _tpl["m4"] = _sample(ndi.gaussian_filter(_tpl["m"].astype("f4"), 1.0), m.affine,
                             G4.reshape(-1, 3)).reshape(G4.shape[:3]) > 0.5
    return _tpl


def _sample(vol, aff, P, order=1):
    ijk = np.linalg.solve(aff, np.column_stack([P, np.ones(len(P))]).T)[:3]
    return ndi.map_coordinates(vol, ijk, order=order, mode="constant")


def _apply(M, P):
    return P @ M[:3, :3].T + M[:3, 3]


def _warp_points(ijk, tx, inv):
    import ants
    r = ants.apply_transforms_to_points(3, pd.DataFrame(ijk, columns=list("xyz")), tx, whichtoinvert=inv)
    return r[list("xyz")].to_numpy()


def preprocess(sub):
    """One participant's first oddball scan, T1 and FSE scan. Returns the filtered series in MNI space at 4 mm (brain)
    and 2 mm (brainstem box) for three readings of claims file O4: a smoothed, b unsmoothed, c smoothed with the six motion
    parameters and their differences removed; and the FSE scan with the MNI position of its voxels."""
    import ants
    from nilearn import masking
    warnings.filterwarnings("ignore")
    t0, k, tp = time.time(), f"sub-{sub}", template()
    B, T, Q = (read_nii(f"{k}/{p}") for p in (f"func/{k}_task-Oddball_run-1_bold.nii.gz", f"anat/{k}_T1w.nii.gz",
                                              f"anat/{k}_acq-FSE_T1w.nii.gz"))
    d = np.asarray(B.dataobj, np.float32)
    assert d.shape[3] == NT
    dm, P = motion_correct(d)
    del d
    me = dm.mean(3)
    em = masking.compute_epi_mask(nib.Nifti1Image(me, B.affine)).get_fdata() > 0
    tf = np.asarray(T.dataobj, np.float32)
    ta = T.affine @ np.diag([2, 2, 2, 1.0])
    t1 = ants.n4_bias_field_correction(ants.from_numpy(tf[::2, ::2, ::2].copy(), spacing=(2.0, 2.0, 2.0)), shrink_factor=4,
                                       convergence={"iters": [20, 20, 20], "tol": 1e-6}).numpy()
    E, _ = mi_register(me, B.affine, ndi.binary_dilation(em, iterations=2), t1, ta)          # EPI -> T1
    q = np.asarray(Q.dataobj, np.float32)
    qm = np.zeros(q.shape, bool)
    qm[90:420:2, 90:420:2] = q[90:420:2, 90:420:2] > 0.15 * np.percentile(q, 99)
    S, sp = mi_register(q, Q.affine, qm, tf, T.affine, stages=((2, 0.5), (1, 0.2)))          # FSE -> T1
    # brain mask of the T1 from the EPI mask, then from the template once aligned
    w = _apply(ta, np.indices(t1.shape).reshape(3, -1).T)
    bm = (_sample(em.astype("f4"), B.affine, _apply(np.linalg.inv(E), w)) > 0.5).reshape(t1.shape)
    bm = ndi.binary_dilation(ndi.binary_closing(bm, iterations=2))
    m, mm, mma = tp["t"], tp["m"], tp["a"]
    shift = w.reshape(t1.shape + (3,))[bm].mean(0) - _apply(mma, np.argwhere(mm)).mean(0)
    fm = ndi.binary_dilation(mm, iterations=2)
    A, p = mi_register(m, mma, fm, t1 * bm, ta, 12, np.r_[0, 0, 0, shift, np.zeros(6)], 15000, ((8, 2), (3, 0.6)))
    near = lambda A: (_sample(ndi.binary_dilation(mm).astype("f4"), mma, _apply(np.linalg.inv(A), w)) > 0.5).reshape(t1.shape)
    A, p = mi_register(m, mma, fm, t1 * near(A), ta, 12, p, 15000, ((3, 0.6),))              # MNI -> T1
    ra = _sample(t1 * near(A), ta, _apply(A, _apply(mma, np.indices(m.shape).reshape(3, -1).T))).reshape(m.shape)
    r = ants.registration(ants.from_numpy(m), ants.from_numpy(ra.astype("f4")), "SyNOnly", reg_iterations=(30, 15, 0),
                          random_seed=1)
    fw, iw = r["fwdtransforms"], r["invtransforms"]
    imma = np.linalg.inv(mma)

    def to_epi(pts):
        return _apply(np.linalg.inv(E), _apply(A, _apply(mma, _warp_points(_apply(imma, pts), fw, [False] * len(fw)))))
    out = dict(sub=sub, motion=P, fse_shift=sp, cc_t1=np.corrcoef(r["warpedmovout"].numpy()[mm], m[mm])[0, 1])
    H, z, gm = highpass_matrix(), 5 / 2.355 / 3, me[em].mean()
    sm = np.stack([ndi.gaussian_filter(dm[..., t], z) for t in range(NT)], -1)
    K = H @ np.column_stack([P, np.vstack([np.zeros(6), np.diff(P, axis=0)])])
    K /= K.std(0) + 1e-12
    R = np.eye(NT) - K @ np.linalg.pinv(K)
    p4, p2 = to_epi(G4[tp["m4"]]), to_epi(G2.reshape(-1, 3))
    out["covered"] = _sample(em.astype("f4"), B.affine, p4) > 0.5
    # for the check of the registrations: mean EPI, its brain mask and the T1 on the 2 mm template grid; FSE against T1
    pa = to_epi(_apply(mma, np.indices(m.shape).reshape(3, -1).T))
    out["epi_mni"] = (_sample(me, B.affine, pa) / me[em].mean()).reshape(m.shape).astype("f2")
    out["epi_mask_mni"] = (_sample(em.astype("f4"), B.affine, pa) > 0.5).reshape(m.shape)
    out["t1_mni"] = (r["warpedmovout"].numpy() / ra[mm].mean()).astype("f2")
    for v, x in (("a", sm), ("b", dm)):
        for g, pts in (("4", p4), ("2", p2)):
            y = H @ (np.stack([_sample(x[..., t], B.affine, pts) for t in range(NT)]) * (1e4 / gm))
            out[g + v] = y.astype("f2")
            if v == "a":
                out[g + "c"] = (R @ y).astype("f2")
    # MNI position of the FSE voxels (box around the brainstem, every second voxel in plane)
    ii = np.stack(np.meshgrid(np.arange(100, 412, 2), np.arange(100, 412, 2), np.arange(11), indexing="ij"), -1)
    pt = _apply(imma, _apply(np.linalg.inv(A), _apply(S @ Q.affine, ii.reshape(-1, 3))))
    pm = _warp_points(pt, iw, [f.endswith(".mat") for f in iw])
    iq = ii.reshape(-1, 3)
    u, v_ = q[tuple(iq.T)], _sample(tf, T.affine, _apply(S @ Q.affine, iq))
    both = (u > 0) & (v_ > 0)
    out["cc_fse"] = np.corrcoef(u[both], v_[both])[0, 1] if both.sum() > 1000 else np.nan
    out["fse_affine"] = Q.affine
    out["fse"], out["fse_mni"] = q[100:412, 100:412].astype("i2"), _apply(mma, pm).reshape(ii.shape).astype("f4")
    for f in set(fw + iw):
        if os.path.exists(f):
            os.remove(f)
    out["seconds"] = time.time() - t0
    return out


def _one_thread():
    """Linear algebra on one thread in each worker process, also when numpy was loaded before this module."""
    threadpool_limits(1)


def preprocess_all(subs, workers=4):
    with ProcessPoolExecutor(workers, initializer=_one_thread) as ex:
        return {r["sub"]: r for r in ex.map(preprocess, subs)}


# ---------------------------------------------------------------- tensor ICA (claims file F1; Beckmann & Smith 2005)

def _whitener(C, k):
    """Whitening and dewhitening matrices of the k leading eigenvectors of a covariance matrix."""
    w, V = np.linalg.eigh(C)
    w, V = w[::-1][:k], V[:, ::-1][:, :k]
    return (V / np.sqrt(w)).T, V * np.sqrt(w)


def group_mask(P, share=0.95):
    """4 mm voxels inside the brain mask of at least `share` of the scans (standard; scans differ in their coverage)."""
    return np.mean([p["covered"] for p in P.values()], axis=0) >= share


def reduce_subjects(P, v, mask, k=20):
    """MELODIC's data reduction with its default options: joint variance normalisation from the mean data (structure
    above 2.3 removed before the variance is taken), then each participant's own whitening to k dimensions."""
    subs = sorted(P)
    mean = sum(P[s]["4" + v][:, mask].astype("f8") for s in subs) / len(subs)
    C = np.cov(mean)
    rank = int((np.linalg.eigvalsh(C) > 1e-8 * np.linalg.eigvalsh(C)[-1]).sum())
    W, D = _whitener(C, rank)
    ws = W @ mean
    ws[np.abs(ws) < 2.3] = 0
    sd = (mean - D @ ws).std(0, ddof=1)
    X, WM, DW = [], [], []
    for s in subs:
        y = P[s]["4" + v][:, mask].astype("f4") / sd
        w, d = _whitener(np.cov(y), k)
        X.append((w @ y).astype("f4"))
        WM.append(w)
        DW.append(d)
    return np.concatenate(X), WM, DW


def _rank1(M, K):
    """Rank-1 approximation of each column of M, a (time x participants) matrix unrolled: time courses with unit
    variance and participant loadings."""
    n, cols, rows = M.shape[0] // K, [], []
    for j in range(M.shape[1]):
        A = M[:, j].reshape(K, n).T
        w, V = np.linalg.eigh(np.cov(A.T))
        cols.append(A @ V[:, -1] / np.sqrt(w[-1]))
        rows.append(V[:, -1] * np.sqrt(w[-1]))
    return np.array(cols).T, np.array(rows).T


def _expand(M, DW):
    k = DW[0].shape[1]
    return np.concatenate([d @ M[i * k:(i + 1) * k] for i, d in enumerate(DW)])


def _shrink(M, WM):
    n = WM[0].shape[1]
    return np.concatenate([w @ M[i * n:(i + 1) * n] for i, w in enumerate(WM)])


def tensor_ica(reduced, seed, k=20, maxit=500, eps=5e-5, eps_s=0.03, interval=10):
    """MELODIC's tensor ICA: symmetric FastICA with its default nonlinearity ("pow3", whose update uses the square of
    the sources), with a rank-1 approximation of the time courses every 10 iterations, and its default tolerances.

    Returns the maps (divided by the residual noise, as MELODIC's melodic_IC), time courses, loadings, and the number
    of iterations with whether it converged."""
    X, WM, DW = reduced
    K, V = len(WM), X.shape[1]
    W, D = _whitener(np.cov(X), k)
    Z = (W @ X).astype("f4")
    kr = lambda c, r: np.concatenate([c * r[i] for i in range(K)])
    orth = lambda U: np.linalg.svd(U, full_matrices=False)[0] @ np.linalg.svd(U, full_matrices=False)[2]
    U = orth(W @ np.random.default_rng(seed).uniform(size=(W.shape[1], k)))
    old1, n, done = kr(*_rank1(_expand(D @ U, DW), K)), 0, False
    while n < maxit and not done:
        for _ in range(interval):
            U0 = U
            S = Z.T @ U.astype("f4")
            U = orth(3 * (Z @ S**2) / V - S.sum(0) * U / V)
            n += 1
            change = 1 - np.abs((U * U0).sum(0)).min()
            if change < eps:
                break
        new1 = kr(*_rank1(_expand(D @ U, DW), K))
        c = np.array([abs(np.corrcoef(new1[:, j], old1[:, j])[0, 1]) for j in range(k)])
        done, old1 = (1 - c.min() < eps_s) and change < eps, new1
        if not done:
            U = W @ _shrink(new1, WM)
    if not done:
        U = orth(U)
    mix, S = D @ U, U.T @ Z
    res = (X - mix @ S).std(0, ddof=1) * np.sqrt((len(X) - 1) / (len(X) - k))
    sc = mix.std(0, ddof=1)
    maps, (tc, load) = S * sc[:, None] / res, _rank1(_expand(mix / sc, DW), K)
    for j in range(k):                                     # maps positive at their extreme, loadings positive on average
        if -maps[j].min() > maps[j].max():
            maps[j], tc[:, j] = -maps[j], -tc[:, j]
        if load[:, j].mean() < 0:
            load[:, j], tc[:, j] = -load[:, j], -tc[:, j]
    return dict(maps=maps, tc=tc, load=load, iterations=n, converged=done, change=change, rank1_change=1 - c.min())


# Lancaster et al. (2007), MNI (FSL) to Talairach. The Laird maps are served with a Talairach template.
ICBM_FSL2TAL = np.array([[0.9464, 0.0034, -0.0026, -1.0680], [-0.0083, 0.9479, -0.0580, -1.0239],
                         [0.0053, 0.0617, 0.9010, 3.1883], [0, 0, 0, 1.0]])


def load_laird():
    """The 20 maps of Laird et al. (2011) on the 4 mm grid, read two ways: as they are, and moved from Talairach to MNI."""
    b = get(LAIRD_URL)
    assert hashlib.sha256(b).hexdigest() == LAIRD_SHA256
    z, out = zipfile.ZipFile(io.BytesIO(b)), {"as served": [], "Talairach to MNI": []}
    for i in range(1, 21):
        m = nib.Nifti1Image.from_bytes(gzip.decompress(z.read(f"maps/thresh_zstat{i}.nii.gz")))
        d = ndi.gaussian_filter(m.get_fdata().astype("f4"), 4 / 2.355 / 2)      # anti-aliasing for 4 mm (standard)
        P = G4.reshape(-1, 3)
        out["as served"].append(_sample(d, m.affine, P).reshape(G4.shape[:3]))
        out["Talairach to MNI"].append(_sample(d, m.affine, _apply(ICBM_FSL2TAL, P)).reshape(G4.shape[:3]))
    return {k: np.array(v) for k, v in out.items()}


def match_templates(maps, mask, laird, brain_only=True):
    """Components x 20 networks: mean product of the two Z-scored images (claims file F1 and O6)."""
    full = np.zeros((len(maps),) + G4.shape[:3], "f4")
    idx = np.argwhere(template()["m4"])[mask]
    full[(slice(None),) + tuple(idx.T)] = maps
    a, b = full.reshape(len(maps), -1), laird.reshape(20, -1)
    if brain_only:
        a, b = a[:, template()["m4"].ravel()], b[:, template()["m4"].ravel()]
    zs = lambda x: (x - x.mean(1, keepdims=True)) / x.std(1, keepdims=True)
    return zs(a) @ zs(b).T / a.shape[1]


def ica_runs(reduced, seeds, limits=(500, 5000)):
    """tensor_ica from several random starts, at MELODIC's limit of 500 iterations and at a longer one."""
    return {(n, k): tensor_ica(reduced, k, maxit=n) for n in limits for k in seeds}


def ica_all(P, mask, seeds, readings="abc"):
    """ica_runs for each preprocessing reading, one process each: {reading: {(limit, seed): result}}."""
    with ProcessPoolExecutor(len(readings), initializer=_one_thread) as ex:
        jobs = {v: ex.submit(ica_runs, reduce_subjects(P, v, mask), seeds) for v in readings}
        return {v: j.result() for v, j in jobs.items()}


def unmask(values, mask):
    """Values of the group mask's voxels as a volume on the 4 mm grid, missing elsewhere."""
    full = np.full(G4.shape[:3], np.nan)
    full[tuple(np.argwhere(template()["m4"])[mask].T)] = values
    return full


# ---------------------------------------------------------------- task relation of a time course (claims file O5)

def _gamma(t, mean, sd):
    return np.where(t > 0, stats.gamma.pdf(t, (mean / sd) ** 2, scale=sd**2 / mean), 0.0)


def _double_gamma(t):
    return _gamma(t, 6.0, 2.449) - _gamma(t, 16.0, 4.0) / 6          # FSL's double-gamma response


def design_matrix(onsets, reading, motion=None, hrf="double gamma", dur=0.2, dt=0.05):
    """Regressors for claims file O5: a three event types with temporal derivatives and six motion parameters (without
    `motion`, the events and derivatives alone); b three
    event types with four response functions each (the response, its first and second temporal derivatives and its
    dispersion derivative); c the three event types alone. The response is FSL's double gamma or its gamma (mean lag
    6 s, SD 3 s). The regressors are high-pass filtered like the data. `onsets` maps event type to onset times (s).
    A tensor ICA has one time course for the whole group, so participants' own motion cannot enter. `motion` is the mean of
    the six parameters over participants (assumption; the paper names only event onsets as predictors)."""
    t = np.arange(0, 32, dt)
    h = _double_gamma(t) if hrf == "double gamma" else _gamma(t, 6.0, 3.0)
    wide = (_double_gamma(t / 1.1) / 1.1 if hrf == "double gamma" else _gamma(t, 6.0, 3.3))
    funcs = {"a": [h, np.gradient(h, dt)], "c": [h],
             "b": [h, np.gradient(h, dt), np.gradient(np.gradient(h, dt), dt), wide - h]}[reading]
    n, H, cols = int(NT * TR / dt), highpass_matrix(), []
    for ev in ("Oddball", "Novel", "Standard"):
        box = np.zeros(n)
        for o in onsets[ev]:
            box[int(round(o / dt)):int(round((o + dur) / dt))] = 1
        for f in funcs:
            x = np.convolve(box, f)[:n] * dt
            cols.append(H @ x[int(TR / 2 / dt)::int(TR / dt)][:NT])   # sampled at the middle of each volume
    X = np.column_stack(cols)
    X = X / np.abs(X[:, ::len(funcs)]).max()                        # one scale for all, so contrasts stay comparable
    if reading == "a" and motion is not None:
        X = np.column_stack([X, H @ motion])
    return X, len(funcs)


def glm(y, X, step):
    """Least squares without an intercept (data and regressors are demeaned), as in MELODIC's report. Returns the
    full-model F with its degrees of freedom, and z of the three event types and their contrasts."""
    b, n, k = np.linalg.pinv(X) @ y, len(y), np.linalg.matrix_rank(X)
    e, V = y - X @ b, np.linalg.pinv(X.T @ X)
    s2 = e @ e / (n - k)
    F = ((y @ y - e @ e) / k) / s2
    out = {"F": F, "df": (int(k), int(n - k)), "p_F": stats.f.sf(F, k, n - k)}
    ev = {"oddball": (1, 0, 0), "novel": (0, 1, 0), "standard": (0, 0, 1), "oddball>novel": (1, -1, 0),
          "novel>standard": (0, 1, -1), "oddball>standard": (1, 0, -1)}
    for name, c in ev.items():
        L = np.zeros(X.shape[1])
        L[[0, step, 2 * step]] = c
        tt = L @ b / np.sqrt(L @ V @ L * s2)
        out[name] = float(-stats.norm.ppf(stats.t.sf(tt, n - k))) if tt < 30 else np.inf
    return out


# ---------------------------------------------------------------- locus coeruleus (claims file L1, F2, O7, O8)

LC_MNI = (5.5, -37.0)          # mm from the midline and along y: where the search for each LC is centred (assumption)
IC_EDGE_Z = -20.0              # MNI z of the most inferior slice counted as showing the inferior colliculi (assumption).
# Fitted: chosen for agreement of the automatic contrast with the raters' deposited values, which are the only trace of the
# slice the raters used. The notebook shows nine heights and runs the connectivity tests at five of them. Every test of LC
# contrast uses the deposited values and not this stand-in.


def lc_contrast(p, cross="plus"):
    """An automatic stand-in for the raters (assumption, claims file O7). The slice is two slices below the most
    inferior slice that shows the inferior colliculus (paper, Quantifying LC MRI contrast), found from the slices'
    MNI height. In it, each LC is the 3 x 3 cross (5 or 9 voxels) with the highest mean within 4 mm of the expected
    place. The reference is 10 x 10 voxels, 6 voxels more ventral than the more ventral LC and midway between them.
    Returns contrast (left, right, mean) and the MNI positions of the two peaks."""
    img, mni = p["fse"].astype(float), p["fse_mni"]
    near = (np.abs(mni[..., 0]) < 12) & (np.abs(mni[..., 1] + 36) < 12)
    zs = np.array([mni[..., k, 2][near[..., k]].mean() if near[..., k].any() else np.nan for k in range(mni.shape[2])])
    above = np.where(zs >= IC_EDGE_Z)[0]
    if not len(above) or above.min() < 2:
        return None
    k = above.min() - 2
    im = img[..., k]
    if (im == 0).mean() > 0.5:                              # two scans are blank there (see the notebook's findings)
        return None
    fp = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]) if cross == "plus" else np.ones((3, 3))
    avg = ndi.convolve(im, fp / fp.sum())
    up = lambda a: ndi.zoom(a, 2, order=1, grid_mode=True, mode="nearest")
    X, Y, Z = (up(mni[..., k, i]) for i in range(3))
    peak = {}
    for side, s in (("left", -1), ("right", 1)):
        ok = np.hypot(X - s * LC_MNI[0], Y - LC_MNI[1]) < 4
        if not ok.any():
            return None
        peak[side] = np.unravel_index(np.where(ok, avg, -np.inf).argmax(), avg.shape)
    # voxel axes of the scan: first to the left, second to the front (the notebook prints the affine)
    front = max(peak["left"][1], peak["right"][1])
    # columns mid - 5 to mid + 4 are centred on mid - 0.5: on the midpoint when the number of voxels between the two LC is
    # even, and half a voxel nearer the left LC when it is odd (paper, Quantifying LC MRI contrast)
    mid = (peak["left"][0] + peak["right"][0]) // 2 + 1
    ref = im[mid - 5:mid + 5, front + 6:front + 16].mean()
    c = {s: (avg[v] - ref) / ref for s, v in peak.items()}
    return dict(left=c["left"], right=c["right"], mean=(c["left"] + c["right"]) / 2, slice=k, z=zs[k],
                pos={s: (X[v], Y[v], Z[v]) for s, v in peak.items()})


def lc_mask(contrasts, reading="cross", threshold=0.2):
    """Group probability of LC on the 2 mm brainstem grid, thresholded at 20% (paper). Each participant contributes
    their two crosses (0.43 mm voxels, 3.5 mm slices, so 1.3 mm x 1.3 mm x 3.5 mm) or their two peak voxels, as the
    2 mm voxels they touch (assumption)."""
    G, prob = G2.reshape(-1, 3), np.zeros(G2.shape[:3])
    half = (0.65, 0.65, 1.75) if reading == "cross" else (0.215, 0.215, 1.75)
    for c in contrasts:
        hit = np.zeros(len(G), bool)
        for v in c["pos"].values():
            hit |= (np.abs(G - np.array(v)) < 1.0 + np.array(half)).all(1)
        prob += hit.reshape(prob.shape)
    prob /= len(contrasts)
    return prob >= threshold, prob


def dual_regression(P, v, maps, mask):
    """Dual regression: each participant's time courses from the group maps (whole brain, 4 mm), then the Z of each
    brainstem voxel (2 mm) for every component, with the time courses at unit variance. Returns participants x
    components x voxels."""
    out = {}
    A = maps - maps.mean(1, keepdims=True)
    pin = np.linalg.pinv(A.T)
    for s, p in P.items():
        y = p["4" + v][:, mask].astype("f8")
        T = (pin @ (y - y.mean(1, keepdims=True)).T).T
        T = (T - T.mean(0)) / T.std(0, ddof=1)
        d = p["2" + v].astype("f8")
        d = d - d.mean(0)
        b = np.linalg.pinv(T) @ d
        df = NT - T.shape[1] - 1
        se = np.sqrt(((d - T @ b) ** 2).sum(0) / df)
        t = b / (np.sqrt(np.diag(np.linalg.pinv(T.T @ T)))[:, None] * np.where(se > 0, se, np.nan))
        out[s] = -stats.norm.ppf(stats.t.sf(t, df))
    return out


# ---------------------------------------------------------------- pupil (claims file P1 to P3, O9)

BEHAVIOUR = ("/Oddball_Data/Oddball1_Behavioral_Data.txt", 1, "dac6f6dc7ee65eb85272ef686b0357014b405308796025d5c68b9a35a33b281c")
# SHA-256 of the list "path version sha256" of the raw traces of each oddball run (82 and 58 files), all at version 1
RAW_SHA256 = {1: "2bb4c174dffa307110bb189c6ac7d54100dce2caac50766c01fe403429a2e787",
              2: "d2e72d94a1dbcd63063a5c3629d55330d98d9c8387c1793722c5a65b8b136841"}


def load_trials(listing):
    """The authors' trial table: behaviour of block 1, and each trial's pupil baseline and phasic response after their
    cleaning (with the manual step) and scaling. A trial they excluded, or one of a participant with no pupil values
    (stored as zeros), is set to missing."""
    b = pd.read_csv(io.BytesIO(osf_read(listing, *BEHAVIOUR)), sep="\t").rename(columns={"Subject": "sub"})
    b["RESP"] = b.RESP.fillna(0).astype(int)
    b["zero_filled"] = b.groupby("sub").PupilBaseline.transform(lambda v: v.notna().any() and (v.fillna(0) == 0).all())
    b["base"] = b.PupilBaseline.where((b.PupilExclude == 0) & ~b.zero_filled)
    b["phasic"] = b.PupilPhasic.where((b.PupilExclude == 0) & ~b.zero_filled)
    return b


def load_raw_pupil(listing, run=1):
    """The raw 60 Hz pupil traces of one oddball run, by participant."""
    names = {int(k[-7:-4]): k for k in listing if f"Oddball{run}_Raw_ET_Data" in k and k.endswith(".txt")}
    pins = "".join(f"{k} 1 {listing[k]['sha256']}\n" for k in sorted(names.values()))
    assert hashlib.sha256(pins.encode()).hexdigest() == RAW_SHA256[run], "the raw traces on OSF have changed"
    with ThreadPoolExecutor(6) as ex:
        out = ex.map(lambda k: pd.read_csv(io.BytesIO(osf_read(listing, k, 1, listing[k]["sha256"])), sep="\t"), names.values())
    return dict(zip(names, out))


def pupil_from_raw(rec, trials, dark_max, reading="a", jump=4.0):
    """Trial measures from a raw 60 Hz trace, without the authors' manual correction. Samples at zero or next to a
    change of more than `jump` pixels per sample are blinks (the velocity rule of claims file P1; the threshold is an
    assumption), widened by 3 samples. Gaps up to 1 s are interpolated and longer ones are missing (paper, Pupillometry
    preprocessing). Scale is percent of the dark-screen maximum, taken from the authors' table because the
    dark-screen recording is not deposited. Baseline is the mean in the 1 s before the tone, the phasic response the mean
    0.5 to 1.5 s after it minus the baseline. A trial with more than half its samples missing is left out, counted over
    -1 to 1.5 s (reading a) or to the next tone (reading b) (claims file O9). `missing` is each trial's percent of missing samples."""
    t, v = rec.Timestamp.to_numpy(float), rec.Pupil_Diameter.to_numpy(float)
    dv = np.abs(np.diff(v, prepend=v[0]))
    bad = ndi.binary_dilation((v <= 5) | (dv > jump) | (np.roll(dv, -1) > jump), iterations=3)
    lab, n = ndi.label(bad)
    x = np.where(bad, np.interp(t, t[~bad], v[~bad]) if (~bad).any() else np.nan, v)
    for sl in ndi.find_objects(lab):
        if t[sl[0].stop - 1] - t[sl[0].start] > 1.0:
            x[sl] = np.nan
    x = 100 * x / dark_max
    on = trials.ToneStart.to_numpy(float)
    end = np.r_[on[1:], on[-1] + 2.25]
    rows = []
    for o, e in zip(on, end):
        w = (t >= o - 1) & (t < (o + 1.5 if reading == "a" else e))
        b, r = x[(t >= o - 1) & (t < o)], x[(t >= o + 0.5) & (t < o + 1.5)]
        ok = w.any() and np.isnan(x[w]).mean() <= 0.5 and np.isfinite(b).any()
        base = np.nanmean(b) if ok else np.nan
        rows.append((base, np.nanmean(r) - base if ok and np.isfinite(r).any() else np.nan, 100 * np.isnan(x[w]).mean() if w.any() else 100.0))
    return trials.assign(base=[r[0] for r in rows], phasic=[r[1] for r in rows], missing=[r[2] for r in rows])


def pupil_table(tr):
    """Participant means and the exclusions of claims file P3: more than half of the trials missing overall, in any tone
    type, or in a segment of 40 trials, sets the measure to missing."""
    out = {}
    for s, g in tr.groupby("sub"):
        r = {"tonic": g.base.mean() if g.base.isna().mean() <= 0.5 else np.nan}
        for i in range(3):
            q = g[(g.Trial > 40 * i) & (g.Trial <= 40 * (i + 1))]
            r[f"seg{i + 1}"] = q.base.mean() if q.base.isna().mean() <= 0.5 else np.nan
        k = g.groupby("ToneLabel").phasic.agg(["mean", lambda v: v.isna().mean()])
        fine = (k.iloc[:, 1] <= 0.5).all() and r["tonic"] == r["tonic"]
        for tone in ("Oddball", "Novel", "Standard"):
            r[tone.lower()] = k.loc[tone, "mean"] if fine else np.nan
        out[s] = r
    d = pd.DataFrame(out).T
    d["evoked"] = d.oddball - d.standard
    d["phasic_all"] = d[["oddball", "novel", "standard"]].mean(axis=1, skipna=False)
    return d
