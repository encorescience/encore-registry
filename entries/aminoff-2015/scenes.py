"""Loading, preprocessing, GLMs and regions for OpenNeuro ds000149 (Aminoff & Tarr 2015).

The paper used SPM8, MarsBaR and the rWLS toolbox under Matlab. None of them can be installed in a locked Python
environment, so their steps are written out here in numpy. M1 to M7 and O1 to O8 are the shared methods and open
details named in the header of claims/aminoff-2015.yaml, which cites the paper's Methods, "fMRI analysis".

Where each choice comes from
- Realignment to the mean image, six parameters (M1; Methods, Preprocessing). The least-squares scheme, with 5 mm
  smoothing and 4 mm sampling, is SPM's default (a standard choice).
- GLM (M2; Methods, General Linear Model): canonical response, 16 s blocks, 128 s high-pass filter, six motion
  regressors, robust weighted least squares. Scaling each run to a mean of 100 and the analysis mask at 0.8 of the
  global mean are SPM's defaults (standard choices).
- rWLS: "estimated the noise covariates and temporal auto-correlation" (same paragraph). The variance of every image is
  estimated from the residuals pooled over voxels, images are weighted by its inverse, and an AR(1) coefficient pooled
  over voxels is removed after it.
- Localizer smoothed at 6 mm, group maps at 4 mm, no smoothing for regions (M1).
- Threshold of the localizer: family-wise error by random field theory or Bonferroni, the lower one, as SPM does (M4).
- Region names: Harvard-Oxford and FreeSurfer (Desikan-Killiany) labels in MNI space. The paper names no atlas; these are
  assumptions, listed at `REGIONS`.
"""
import gzip
import io
import os

os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import ndimage, optimize, special, stats

DATASET, TAG = "ds000149", "1.0.0"
SUBJECTS = [f"sub-{i:02d}" for i in range(1, 16)]
TR = 2.0
# Names of the paper for the block labels of the events files
CONDITIONS = {"SpId": "SPID", "Sp": "SP", "ID": "ID", "NC": "NA", "hallway": "hallways", "longroad": "roads",
              "intersection": "intersections", "wkobj": "objects", "scrambledobj": "scrambled"}
NAMES = list(CONDITIONS.values())
SCENES = ["hallways", "roads", "intersections"]


def weights(plus, minus=()):
    """Contrast over the nine conditions; each side's conditions weigh the same."""
    c = np.zeros(len(NAMES))
    for n in plus:
        c[NAMES.index(n)] += 1 / len(plus)
    for n in minus:
        c[NAMES.index(n)] -= 1 / len(minus)
    return c


CONTRASTS = {
    "SPID-NA": weights(["SPID"], ["NA"]), "SP-NA": weights(["SP"], ["NA"]), "ID-NA": weights(["ID"], ["NA"]),
    "assoc-NA": weights(["SPID", "SP", "ID"], ["NA"]), "scenes": weights(SCENES), "objects": weights(["objects"]),
    "scenes-objscr": weights(SCENES, ["objects", "scrambled"]),
}

# ---------------------------------------------------------------- reading


def _get(url, **kw):
    for attempt in range(5):
        try:
            r = requests.get(url, timeout=120, **kw)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if attempt == 4:
                raise


def files(tag=TAG):
    """The snapshot's files: name -> dict with size, id (checksum) and urls (urls[0] is pinned to the snapshot)."""
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }' % (DATASET, tag)
    for attempt in range(5):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
        if r.ok and r.json().get("data"):
            return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}
    r.raise_for_status()
    raise RuntimeError(r.text[:300])


def name(sub, kind, run=1):
    task = {"exp": "picturemanualresponse", "loc": "picturenback"}.get(kind)
    return f"{sub}/anat/{sub}_T1w.nii.gz" if kind == "T1" else f"{sub}/func/{sub}_task-{task}_run-{run:02d}_bold.nii.gz"


def read_text(F, n):
    return _get(F[n]["urls"][0]).text


def read_events(F, sub, kind, run=1):
    t = pd.read_csv(io.StringIO(read_text(F, name(sub, kind, run).replace("_bold.nii.gz", "_events.tsv"))), sep="\t",
                    keep_default_na=False)
    t.columns = [c.strip() for c in t.columns]
    for c in t.columns:
        if not pd.api.types.is_numeric_dtype(t[c]):
            t[c] = t[c].astype(str).str.strip()
    return t


def blocks(events):
    """Onset, duration and label of each stimulus block, from the trials of the events file.

    Trials are put in order of onset and a block ends where the next row starts, because the rows of sub-06's localizer
    are not in order of time and its `duration` column was computed from that wrong order."""
    e = events.sort_values("onset", kind="stable").reset_index(drop=True)
    e["next"] = e.onset.shift(-1).fillna(e.onset + e.duration)
    k = e.block_kind
    s = e[~k.isin(["fix", "EndFix"])]
    g = (k != k.shift()).cumsum()[s.index]
    return s.groupby(g).agg(onset=("onset", "first"), end=("next", "last"), kind=("block_kind", "first"),
                            n=("onset", "size")).assign(duration=lambda d: d.end - d.onset).reset_index(drop=True)


def read_nifti(url):
    """Array, affine and header. A gzip stream that ends early gives the volumes that are complete in it."""
    import zlib
    d = zlib.decompressobj(31)
    raw = d.decompress(_get(url).content)
    h = nib.Nifti1Header.from_fileobj(io.BytesIO(raw[:352]), check=False)
    shape, off = h.get_data_shape(), int(h["vox_offset"])
    size = int(np.prod(shape[:3])) * int(h["bitpix"]) // 8
    if len(raw) < off + size * int(np.prod(shape[3:])):
        shape = shape[:3] + ((len(raw) - off) // size,)
    a = np.frombuffer(raw, h.get_data_dtype(), count=int(np.prod(shape)), offset=off).reshape(shape, order="F")
    assert h["scl_slope"] in (0, 1) or np.isnan(h["scl_slope"])
    return a, h.get_best_affine(), h


# ---------------------------------------------------------------- realignment (M1)


def _rigid(q):
    a, b, c = q[3:]
    ca, sa, cb, sb, cc, sc = np.cos(a), np.sin(a), np.cos(b), np.sin(b), np.cos(c), np.sin(c)
    T = np.eye(4)
    T[:3, 3] = q[:3]
    R = np.eye(4)
    R[:3, :3] = (np.array([[1, 0, 0], [0, ca, sa], [0, -sa, ca]]) @ np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]])
                 @ np.array([[cc, sc, 0], [-sc, cc, 0], [0, 0, 1]]))
    return T @ R


def _params(M):
    b = np.arcsin(np.clip(M[0, 2], -1, 1))
    a = np.arctan2(M[1, 2], M[2, 2])
    c = np.arctan2(M[0, 1], M[0, 0])
    return np.r_[M[:3, 3], a, b, c]


class Aligner:
    """Rigid least-squares registration of volumes to a reference, in world coordinates (SPM's scheme)."""

    def __init__(self, ref, aff, fwhm=5.0, sep=4.0):
        self.fwhm, vox = fwhm, np.sqrt((aff[:3, :3] ** 2).sum(0))
        self.sig = fwhm / 2.3548 / vox
        r = ndimage.gaussian_filter(ref, self.sig)
        coef = ndimage.spline_filter(r, 3)
        g = np.meshgrid(*[np.arange(2, n - 2, max(sep / v, 1)) for n, v in zip(ref.shape, vox)], indexing="ij")
        vx = np.stack([x.ravel() for x in g] + [np.ones(g[0].size)])
        self.pts = aff @ vx
        inv = np.linalg.inv(aff)
        self.ref = ndimage.map_coordinates(coef, vx[:3], order=3, prefilter=False)
        J = []
        for i in range(6):
            d = 0.05 if i < 3 else 0.0005
            q = np.zeros(6)
            q[i] = d
            J.append((ndimage.map_coordinates(coef, (inv @ _rigid(q) @ self.pts)[:3], order=3, prefilter=False) - self.ref) / d)
        self.J = np.stack(J, 1)

    def fit(self, vol, aff, M=np.eye(4), n=16):
        """M maps a point of the reference to the same tissue in the volume, both in mm."""
        coef = ndimage.spline_filter(ndimage.gaussian_filter(vol, self.sig), 2)
        inv = np.linalg.inv(aff)
        lim = np.array(vol.shape)[:, None] - 1
        last = np.inf
        for _ in range(n):
            c = (inv @ M @ self.pts)[:3]
            ok = ((c >= 0) & (c <= lim)).all(0)
            v = ndimage.map_coordinates(coef, c[:, ok], order=2, prefilter=False)
            X = np.c_[self.J[ok], v]
            # v(M x) = ref(x + shift) / s, so ref = s v - J q
            sol = np.linalg.solve(X.T @ X, X.T @ self.ref[ok])
            q = sol[:6]
            M = M @ _rigid(q)
            step = np.abs(np.r_[q[:3], q[3:] * 60]).max()
            if step < 0.002 or step > last * 4:
                break
            last = step
        return M


def reslice(vol, aff, M, pts):
    c = (np.linalg.inv(aff) @ M @ pts)[:3]
    return ndimage.map_coordinates(vol, c, order=3, mode="nearest").astype(np.float32)


# ---------------------------------------------------------------- GLM (M2)


def hrf(dt):
    """SPM's canonical haemodynamic response."""
    t = np.arange(0, 32 + dt / 2, dt)
    h = stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6
    return h / h.sum()


def design(bl, labels, motion, n):
    """One run: convolved blocks in the order of `labels`, motion, and the 128 s cosine set; no constant."""
    dt = TR / 16
    X = []
    for lab in labels:
        u = np.zeros(n * 16 + 256)
        for o, d in bl[bl.kind == lab][["onset", "duration"]].values:
            u[int(round(o / dt)):int(round((o + d) / dt))] = 1
        X.append(np.convolve(u, hrf(dt))[: n * 16: 16])
    k = int(np.floor(2 * n * TR / 128 + 1))
    dct = np.sqrt(2 / n) * np.cos(np.pi * np.outer(np.arange(n) + 0.5, np.arange(1, k)) / n)
    return np.stack(X, 1), np.c_[motion - motion.mean(0), dct]


def stack(runs):
    """Runs side by side: condition columns of each run, then nuisance and constant of each run."""
    T = sum(len(r[0]) for r in runs)
    cols, at = [[], []], 0
    for C, N in runs:
        for k, B in enumerate((C, np.c_[N, np.ones(len(N))])):
            Z = np.zeros((T, B.shape[1]))
            Z[at:at + len(B)] = B
            cols[k].append(Z)
        at += len(C)
    return np.concatenate(cols[0] + cols[1], 1)


def fit_glm(Y, X, lengths, method="rwls"):
    """Least squares after whitening. Returns betas, residual variance, inv(X'X), df, residuals, and noise estimates."""
    T, p = X.shape
    w, rho = np.ones(T), 0.0

    def white(A, w, rho):
        A = A / np.sqrt(w)[:, None]
        if rho:
            B, at = A.copy(), 0
            for n in lengths:
                B[at + 1:at + n] = (A[at + 1:at + n] - rho * A[at:at + n - 1]) / np.sqrt(1 - rho ** 2)
                at += n
            return B
        return A

    def solve(w, rho, Y):
        Xw, Yw = white(X, w, rho), white(Y, w, rho)
        P = np.linalg.pinv(Xw)
        b = P @ Yw
        return Xw, P, b, Yw - Xw @ b

    if method == "rwls":
        S = Y[:, ::5].astype(float)
        for _ in range(3):
            Xw, P, _, R = solve(w, 0, S)
            lev = 1 - np.einsum("ij,ji->i", Xw, P)
            v = (R ** 2 / (R ** 2).mean(0)).mean(1) / lev * lev.mean()
            w = w * v
            w /= np.exp(np.log(w).mean())
        Xw, P, _, R = solve(w, 0, S)
        R = R / np.sqrt((R ** 2).mean(0))
        start = np.r_[0, np.cumsum(lengths)[:-1]]
        lag = np.ones(T - 1, bool)
        lag[start[1:] - 1] = False
        obs = (R[1:] * R[:-1])[lag].sum() / (R ** 2).sum()
        M = np.eye(T) - Xw @ P
        idx = np.arange(T)
        same = np.searchsorted(start, idx, "right")
        same = same[:, None] == same[None]

        def expected(r):  # lag-1 correlation the residuals of an AR(1) with coefficient r would have
            Q = M @ (np.where(same, r ** np.abs(idx[:, None] - idx[None]), 0) if r else np.eye(T)) @ M
            return np.diag(Q, 1)[lag].sum() / np.trace(Q)

        rho = optimize.brentq(lambda r: expected(r) - obs, -0.5, 0.95, xtol=1e-3)
    Xw, P, b, R = solve(w, rho, Y)
    df = T - np.linalg.matrix_rank(Xw)
    return dict(beta=b.astype(np.float32), s2=((R ** 2).sum(0) / df).astype(np.float32), cov=P @ P.T, df=df, resid=R, rho=rho, w=w)


def tstat(fit, c):
    return (c @ fit["beta"]) / np.sqrt(fit["s2"] * (c @ fit["cov"] @ c))


# ---------------------------------------------------------------- random field theory (M4, FWE)


def resels(mask, R, df):
    """Resel counts of the search volume, with the smoothness estimated from the standardized residuals."""
    Z = R / np.sqrt((R ** 2).sum(0))
    idx = np.full(mask.shape, -1)
    idx[mask] = np.arange(mask.sum())
    f = []
    for ax in range(3):
        a = np.moveaxis(idx, ax, 0)
        ok = (a[1:] >= 0) & (a[:-1] >= 0)
        lam = ((Z[:, a[1:][ok]] - Z[:, a[:-1][ok]]) ** 2).sum(0).mean()
        f.append(np.sqrt(4 * np.log(2) / lam))
    m = mask
    P = m.sum()
    E = [(m & np.roll(m, -1, a)).sum() for a in range(3)]
    Fa = {(a, b): (m & np.roll(m, -1, a) & np.roll(m, -1, b) & np.roll(m, (-1, -1), (a, b))).sum() for a, b in ((0, 1), (0, 2), (1, 2))}
    q = m & np.roll(m, -1, 0)
    q = q & np.roll(q, -1, 1)
    C = (q & np.roll(q, -1, 2)).sum()
    r = [1 / x for x in f]
    R0 = P - sum(E) + sum(Fa.values()) - C
    R1 = (E[0] - Fa[0, 1] - Fa[0, 2] + C) * r[0] + (E[1] - Fa[0, 1] - Fa[1, 2] + C) * r[1] + (E[2] - Fa[0, 2] - Fa[1, 2] + C) * r[2]
    R2 = (Fa[0, 1] - C) * r[0] * r[1] + (Fa[0, 2] - C) * r[0] * r[2] + (Fa[1, 2] - C) * r[1] * r[2]
    return np.array([R0, R1, R2, C * r[0] * r[1] * r[2]], float), f


def fwe_t(p, df, res, nvox):
    """t threshold at family-wise error p, one-sided: random field theory or Bonferroni, the lower."""
    def ec(t):
        a, g = 4 * np.log(2), special.gammaln
        b = np.exp(g((df + 1) / 2) - g(df / 2))
        k = (1 + t * t / df) ** ((1 - df) / 2)
        d = [stats.t.sf(t, df), np.sqrt(a) / (2 * np.pi) * k, a / (2 * np.pi) ** 1.5 * b / np.sqrt(df / 2) * t * k,
             a ** 1.5 / (2 * np.pi) ** 2 * k * ((df - 1) / df * t * t - 1)]
        return float(res @ d)
    return min(optimize.brentq(lambda t: ec(t) - p, 2.5, 60), stats.t.isf(p / nvox, df))


# ---------------------------------------------------------------- atlases and registration

TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_"
# TemplateFlow, S3 object versions, with the MD5 of each file
ATLAS = {
    "T1": ("res-02_T1w.nii.gz", "r_5ZfMndtNo.0OgO7HHFtCQnEQcH7Hpd", "fd572b03d10cc9ead895bcc0a183542a"),
    "brain": ("res-02_desc-brain_mask.nii.gz", "BwC.I2PVm_9ELJ1ZwIJJhJjHRZ5VhX6A", "8c65c6e5da2c361baa571cb39431f34c"),
    "HO": ("res-01_atlas-HOCPAL_desc-th25_dseg.nii.gz", "W.ZKY8GldsM2JbWe5GfBi61jFl_VeQJH", "ff7499843763e443c1bc92abf1b66cff"),
    "FS": ("res-01_seg-aparcaseg_dseg.nii.gz", "GiN4UR.E3ZDBXbPCkYyAoWs.s8.5WtEm", "b1bd84b8ca1c011eb46c69840701d79d"),
}


def read_atlas(k):
    import hashlib
    n, v, md5 = ATLAS[k]
    raw = _get(TF + n, params={"versionId": v}).content
    assert hashlib.md5(raw).hexdigest() == md5, k
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw))


def to_ants(a, aff):
    import ants
    lps = np.diag([-1.0, -1, 1, 1]) @ aff
    sp = np.sqrt((lps[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(a, dtype=np.float32), origin=list(lps[:3, 3]), spacing=list(sp), direction=lps[:3, :3] / sp)


def seeds():
    """Seeds of the registration's random sampling: the paper's key with "preprocessing", as it serves every claim, and the
    four more that the protocol asks for. ANTs takes a 31-bit integer."""
    import zlib
    s = zlib.crc32(b"aminoff-2015/preprocessing") % 2 ** 31
    return [s] + [s + 1000 * k for k in (1, 2, 3, 4)]


class Registration:
    """Rigid T1 to mean EPI (M1, coregistration) and non-linear T1 to MNI (M1, normalization; ANTs SyN in place of SPM8's)."""

    def __init__(self, t1, t1_aff, epi, epi_aff, tpl):
        import ants
        T = ants.resample_image(to_ants(t1, t1_aff), (2, 2, 2), use_voxels=False, interp_type=0)
        # the bias field only helps the registration; the images analysed are not corrected
        self.T = ants.n4_bias_field_correction(T, shrink_factor=4, convergence={"iters": [30, 30, 20], "tol": 1e-6})
        self.E, self.epi_aff = to_ants(epi, epi_aff), epi_aff
        self.M = to_ants(np.asarray(tpl.dataobj), tpl.affine)

    def fit(self, seed):
        import ants
        import tempfile
        out = tempfile.mkdtemp() + "/"   # ANTs writes its transforms here
        ants.config.set_ants_deterministic(True, seed)   # registration() ignores a random_seed argument in antspyx 0.6
        self.rig = ants.registration(self.E, self.T, "Rigid", outprefix=out + "r", aff_metric="mattes")["fwdtransforms"][0]
        s = ants.registration(self.M, self.T, "SyN", outprefix=out + "s")
        (self.warp, self.aff), self.inv = s["fwdtransforms"], s["invtransforms"][1]
        return self

    def labels(self, img):
        """An atlas image in the grid of the mean EPI."""
        import ants
        a = ants.apply_transforms(self.E, to_ants(np.asarray(img.dataobj), img.affine), [self.rig, self.aff, self.inv],
                                  whichtoinvert=[False, True, False], interpolator="nearestNeighbor")
        return np.rint(a.numpy()).astype(np.int16)

    def coordinates(self, tpl):
        """MNI coordinates (mm, right and anterior and up positive) of every voxel of the mean EPI."""
        import ants
        g = np.indices(tpl.shape).reshape(3, -1)
        xyz = (tpl.affine[:3, :3] @ g + tpl.affine[:3, 3:]).reshape((3,) + tpl.shape)
        return np.stack([ants.apply_transforms(self.E, to_ants(v, tpl.affine), [self.rig, self.aff, self.inv],
                                               whichtoinvert=[False, True, False], interpolator="linear").numpy() for v in xyz])

    def to_mni(self, vol):
        """A volume of the EPI grid in the template's grid."""
        import ants
        return ants.apply_transforms(self.M, to_ants(vol, self.epi_aff), [self.warp, self.aff, self.rig],
                                     whichtoinvert=[False, False, True], interpolator="linear").numpy()

    def t1(self):
        import ants
        return ants.apply_transforms(self.M, self.T, [self.warp, self.aff]).numpy()


def smooth(vol, fwhm, vox):
    return ndimage.gaussian_filter(vol, np.asarray(fwhm / 2.3548 / np.asarray(vox)), mode="constant")


def globalmean(v):
    """SPM's global value: the mean of the voxels above an eighth of the overall mean."""
    return v[v > v.mean() / 8].mean()


CLOCK = {"visual": (79, 80, 95, 96, 45, 46), "PPA": (69, 70, 71, 72)}


def process(sub, F, atlases, seed_list=None, methods=("rwls", "ols")):
    """Everything the claims need from one participant. Raw data are dropped as soon as they are reduced."""
    out = dict(sub=sub, params={}, nvol={}, series={})
    seed_list = seeds() if seed_list is None else seed_list
    series = {}
    runs = [("exp", 1), ("exp", 2), ("loc", 1)]
    raw = {r: read_nifti(F[name(sub, *r)]["urls"][0])[:2] for r in runs}
    for r in runs:  # sub-01's experimental runs carry five empty slices at the top
        full = np.flatnonzero(raw[r][0][..., 0].any((0, 1)))
        assert full[0] == 0 and len(full) == full[-1] + 1
        raw[r] = raw[r][0][:, :, : len(full)], raw[r][1]
    ref, aff = raw["exp", 1][0][..., 0].astype(np.float32), raw["exp", 1][1]
    vox = np.sqrt((aff[:3, :3] ** 2).sum(0))
    grid = np.stack([x.ravel() for x in np.meshgrid(*[np.arange(n) for n in ref.shape], indexing="ij")] + [np.ones(ref.size)])
    pts = aff @ grid
    # realignment: to the first image, then to the mean of the realigned images
    A, M = Aligner(ref, aff), {}
    for r in runs:
        m = np.eye(4)
        M[r] = []
        for i in range(raw[r][0].shape[3]):
            m = A.fit(raw[r][0][..., i].astype(np.float32), raw[r][1], m)
            M[r].append(m)
    mean = np.zeros(ref.shape)
    one = lambda r, i: raw[r][0][..., i].astype(np.float32)
    allr = [(r, i) for r in runs for i in range(0, len(M[r]), 6)]
    for r, i in allr:
        mean += reslice(one(r, i), raw[r][1], M[r][i], pts).reshape(ref.shape) / len(allr)
    A = Aligner(mean, aff)
    for r in runs:
        M[r] = [A.fit(one(r, i), raw[r][1], M[r][i]) for i in range(len(M[r]))]
        # motion as SPM reports it: relative to the first image of the first run, mm and radians
        out["params"][r] = np.array([_params(m @ np.linalg.inv(M["exp", 1][0])) for m in M[r]])
        out["nvol"][r] = len(M[r])
    inside = (ndimage.gaussian_filter(mean, 1) > 0.4 * globalmean(mean)).ravel()
    out.update(mean=mean.astype(np.float32), aff=aff, vox=vox)

    # experimental runs: no smoothing
    Y, D, ok, seen = [], [], np.ones(inside.sum(), bool), []
    for r in runs[:2]:
        y = np.stack([reslice(one(r, i), raw[r][1], M[r][i], pts[:, inside]) for i in range(len(M[r]))])
        g = np.array([globalmean(one(r, i)) for i in range(len(M[r]))])
        ok &= (y > 0.8 * g[:, None]).all(0)
        Y.append(y * (100 / g.mean()))
        series[r] = Y[-1]
        bl = blocks(read_events(F, *([sub] + list(r))))
        end = len(y) * TR
        seen.append([(bl[bl.kind == k].onset + 16 <= end).sum() for k in CONDITIONS])
        D.append(design(bl, list(CONDITIONS), out["params"][r], len(y)))
        del raw[r]
    whole = np.array(seen, float)          # whole blocks of each condition, runs x conditions
    seen = (whole > 0).astype(float)
    # a condition's beta is the mean over the runs that hold a whole block of it
    avg = {"": np.concatenate([np.diag(s / seen.sum(0)) for s in seen], 1)}
    if not (whole == whole[0]).all():      # sub-01, whose run 1 is cut off: two other ways to weigh its runs
        avg[" by blocks"] = np.concatenate([np.diag(s / whole.sum(0)) for s in whole], 1)
        avg[" run 2"] = np.concatenate([np.zeros((9, 9)), np.eye(9)], 1)
    lengths = [len(y) for y in Y]
    Y, X = np.concatenate(Y), stack(D)
    drop = np.r_[seen.ravel() == 0, np.zeros(X.shape[1] - 18, bool)]
    X[:, drop & (np.abs(X).sum(0) == 0)] = 0
    mask = np.zeros(ref.size, bool)
    mask[np.flatnonzero(inside)[ok]] = True
    out.update(seen=seen, whole=whole, mask=mask.reshape(ref.shape), exp={})
    for meth in methods:
        f = fit_glm(Y, X, lengths, meth)
        full = lambda v: _fill(v, inside, ref.shape)
        for how, a in avg.items():
            C = np.zeros((9, X.shape[1]))
            C[:, :18] = a
            out["exp"][meth + how] = dict(beta=np.stack([full(b) for b in C @ f["beta"]]), df=f["df"], rho=f["rho"], w=f["w"],
                                          t={k: full(tstat(f, c @ C)) for k, c in CONTRASTS.items()})
        del f
    out["base"] = _fill(Y.mean(0), inside, ref.shape)
    del Y

    # anatomy: the regions' labels for the first seed are used for the clock check too
    t1, t1_aff, _ = read_nifti(F[name(sub, "T1")]["urls"][0])
    reg = Registration(t1, t1_aff, mean, aff, atlases["T1"])

    # localizer: 6 mm smoothing
    r = runs[2]
    n = len(M[r])
    y = np.empty((n, inside.sum()), np.float32)
    for i in range(n):
        y[i] = smooth(reslice(one(r, i), raw[r][1], M[r][i], pts).reshape(ref.shape), 6, vox).ravel()[inside]
    g = np.array([globalmean(one(r, i)) for i in range(n)])
    lm = (y > 0.8 * g[:, None]).all(0)
    y *= 100 / g.mean()
    del raw
    X = stack([design(blocks(read_events(F, sub, "loc")), ["Scene", "Object"], out["params"][r], n)])
    f = fit_glm(y, X, [n])
    c = np.r_[1, -1, np.zeros(X.shape[1] - 2)]
    lmask = np.zeros(ref.size, bool)
    lmask[np.flatnonzero(inside)[lm]] = True
    lmask = lmask.reshape(ref.shape)
    res, fw = resels(lmask, f["resid"][:, lm], f["df"])
    out["loc"] = dict(t=_fill(tstat(f, c), inside, ref.shape) * lmask, df=f["df"], fwhm=np.array(fw) * vox, resels=res, mask=lmask,
                      fwe={p: fwe_t(p, f["df"], res, lm.sum()) for p in (0.01, 0.05)}, rho=f["rho"])
    del f, y

    for k, seed in enumerate(seed_list):
        reg.fit(seed)
        d = {x: reg.labels(atlases[x]) for x in ("HO", "FS")}
        d["mni_mask"] = reg.to_mni(out["mask"].astype(np.float32)) > 0.5
        cover = np.maximum(smooth(reg.to_mni(inside.reshape(ref.shape).astype(np.float32)), 4, 2), 0.1)
        mni = lambda meth, c: (smooth(reg.to_mni(np.tensordot(CONTRASTS[c], out["exp"][meth]["beta"], 1)), 4, 2) / cover).astype(np.float32)
        # least squares is linear in the data, so warping and smoothing the contrast image gives the contrast of warped and
        # smoothed data, as in the paper's order of steps
        d["mni"] = {c: mni("rwls", c) for c in ("SPID-NA", "scenes-objscr")}
        if k == 0:
            out.update(d)
            out["mni_ols"] = {c: mni("ols", c) for c in d["mni"]}
            out["mni_t1"], out["brain"] = reg.t1().astype(np.float32), reg.labels(atlases["brain"])
            out["xyz"] = reg.coordinates(atlases["T1"])
        else:
            out.setdefault("other", []).append(d)
    # mean series of two anatomical regions, for the check of the clock
    lab = near(out["HO"], vox).ravel()[inside]
    for r in runs[:2]:
        for k, l in CLOCK.items():
            out["series"][r, k] = series[r][:, np.isin(lab, l) & ok].mean(1)
    return out


def _fill(v, inside, shape):
    a = np.zeros(inside.size, np.float32)
    a[inside] = v
    return a.reshape(shape)


# ---------------------------------------------------------------- regions (M4, M7; O1, O2, O7, O8)

# Labels of each region, left then right. HO: Harvard-Oxford lateralized (maximum probability, 25%), the main atlas. FS:
# FreeSurfer's Desikan-Killiany labels, the second one. M4 describes the regions as the Introduction does: PPA,
# parahippocampal cortex and lingual region; RSC, posterior cingulate and precuneus; OPA, lateral occipital cortex at the
# transverse occipital sulcus. Which atlas labels stand for them is an assumption.
REGIONS = {
    "HO": {"PPA": ((67, 69, 71), (68, 70, 72)), "RSC": ((59, 61), (60, 62)), "OPA": ((43,), (44,))},
    "FS": {"PPA": ((1016, 1013), (2016, 2013)), "RSC": ((1010, 1025), (2010, 2025)), "OPA": ((1011, 1008), (2011, 2008))},
}
PHC = {"HO": ((69,), (70,)), "FS": ((1016,), (2016,))}   # posterior parahippocampal gyrus; parahippocampal label
ROIS = ["LH PPA", "RH PPA", "LH RSC", "RH RSC", "LH OPA", "RH OPA"]
CONN = ndimage.generate_binary_structure(3, 2)           # SPM's 18-neighbour contiguity


LEAST = 10  # a region with fewer voxels counts as empty; the size is the paper's minimum cluster (M3, k = 10)


def near(lab, vox, mm=4.0):
    """Atlas labels, with each unlabelled voxel given the label nearest to it within `mm`.

    Scene-selective voxels lie in the depths of the collateral and parieto-occipital sulci, which the atlases leave without a
    label. An assumption, made from the localizer alone."""
    d, i = ndimage.distance_transform_edt(lab == 0, sampling=vox, return_indices=True)
    return np.where(d <= mm, lab[tuple(i)], 0)


def ladder(o):
    """Thresholds from the paper's FWE p < .01 to looser ones, for participants whose region is empty (O1 b)."""
    df = o["loc"]["df"]
    return [("FWE .01", o["loc"]["fwe"][0.01]), ("FWE .05", o["loc"]["fwe"][0.05])] + \
           [(f"p {p}", stats.t.isf(p, df)) for p in (0.001, 0.01, 0.05)] + [("none", -np.inf)]


def rois(o, atlas="HO", o1="b", o2="a", strict=None, least=LEAST, front=None):
    """The six regions of one participant: name -> (mask or None, threshold used).

    o1 "a": FWE p < .01 only. "b": the first threshold of the ladder that leaves at least `least` voxels.
    o2 "a": significant voxels inside the anatomical mask. "b": the contiguous cluster that holds the region's peak, without
    voxels of the other regions' masks. No voxel is in two regions in either. `front`: the PPA keeps only voxels in front of
    this MNI y (mm), because the lingual label reaches the occipital pole."""
    t, lab = o["loc"]["t"], near(o[atlas], o["vox"])
    ok = o["mask"] & o["loc"]["mask"]
    steps = ladder(o) if strict is None else [(f"p {strict}", stats.t.isf(strict, o["loc"]["df"]))]
    if o1 == "a":
        steps = steps[:1]
    masks = {f"{h} {r}": np.isin(lab, REGIONS[atlas][r][k]) & ok for r in ("PPA", "RSC", "OPA") for k, h in enumerate(("LH", "RH"))}
    if front is not None:
        masks = {n: m & (o["xyz"][1] > front) if "PPA" in n else m for n, m in masks.items()}
    taken, out = np.zeros(t.shape, bool), {}
    for n in ROIS:
        out[n] = (None, None)
        for step, u in steps:
            m = masks[n] & (t > u) & ~taken
            if o2 == "b" and m.any():
                other = np.any([v for k, v in masks.items() if k != n], 0)
                cl, _ = ndimage.label((t > u) & ok & ~other & ~taken, CONN)
                m = cl == cl[np.unravel_index(np.argmax(np.where(m, t, -np.inf)), t.shape)]
            if m.sum() >= least:
                out[n] = (m, step)
                taken |= m
                break
    return out


def subregions(o, atlas="HO", o1="section", o8="b", o6="a", least=LEAST, strict=None, whole=False, complete=False, front=None):
    """The five sections of the PPA per hemisphere, anterior to posterior (M7): their masks and thresholds, None for a section
    left out.

    Four sections of equal length along y of the labelled parahippocampal cortex, and the significant voxels behind it: o8
    "a", those contiguous with the significant voxels of the parahippocampal cortex; "b", those inside the PPA region of M4
    (the lingual label). o1 "a": FWE p < .01 only. "b": one threshold per participant and hemisphere, the first of the ladder
    that leaves `least` voxels in every section. "section" (the main choice): the same rule applied to
    each section by itself, so that a section keeps FWE p < .01 where it has voxels at that level. The loosest threshold is
    p < .05, as M7 asks for voxels that are significant in the localizer, and a section without `least` voxels at it is left
    out for that participant. `whole` takes the whole labelled section there, without a functional mask (the main rule of
    this attempt before its first verification). `complete` keeps only participants with all five sections. o6 "b" also asks
    for scenes above baseline (p < .05, uncorrected, one-sided: an assumption) in the experimental runs."""
    t, raw, ok = o["loc"]["t"], o[atlas], o["mask"] & o["loc"]["mask"]
    lab = near(raw, o["vox"])
    if front is not None:      # as in rois()
        ok = ok & (o["xyz"][1] > front)
    if o6 == "b":
        ok = ok & (o["exp"]["rwls"]["t"]["scenes"] > stats.t.isf(0.05, o["exp"]["rwls"]["df"]))
    g = np.indices(t.shape).reshape(3, -1)
    blank = ([None] * 5, [None] * 5)
    x, y = (o["aff"][:3, :3] @ g + o["aff"][:3, 3:])[:2].reshape((2,) + t.shape)
    steps = ladder(o) if strict is None else [(f"p {strict}", stats.t.isf(strict, o["loc"]["df"]))]
    if o1 == "a":
        steps = steps[:1]
    if not whole:
        steps = [x for x in steps if x[0] != "none"]
    out = {}
    for k, h in enumerate(("LH", "RH")):
        lo, hi = y[np.isin(raw, PHC[atlas][k])].min() - 1, y[np.isin(raw, PHC[atlas][k])].max() + 1
        phc = np.isin(lab, PHC[atlas][k]) & (y >= lo)
        cut = np.linspace(hi, lo, 5)
        side = (x < 0) == (np.median(x[phc]) < 0)
        lingual = np.isin(lab, REGIONS[atlas]["PPA"][k]) & ~phc

        def sections(u):
            sig = (t > u) & ok
            secs = [phc & sig & (y <= (cut[i] if i else np.inf)) & (y > cut[i + 1]) for i in range(4)]
            if o8 == "a":
                cl, _ = ndimage.label(sig & side & ((y <= lo) | phc), CONN)
                hit = np.unique(cl[phc & (cl > 0)])
                return secs + [np.isin(cl, hit) & (y <= lo) & ~phc]
            return secs + [lingual & sig & (y <= lo)]

        allsec = [(step, sections(u)) for step, u in steps]
        out[h] = blank
        if o1 == "b":
            out[h] = next(((secs, [step] * 5) for step, secs in allsec if min(s.sum() for s in secs) >= least), blank)
        else:
            pick = [next(((s[i], step) for step, s in allsec if s[i].sum() >= least), (None, None)) for i in range(5)]
            if not complete or all(q[0] is not None for q in pick):
                out[h] = tuple(map(list, zip(*pick)))
    return out


# ---------------------------------------------------------------- statistics (M5, M6)


def rm_anova(d):
    """One-way repeated measures ANOVA, rows participants: F, df1, df2, p (no sphericity correction, M5).

    On differences between two conditions this is the interaction of the 2 x k design. Empty cells (NaN) are allowed: the
    columns are then tested after the participants in the additive least-squares model, which is the same F and the same
    degrees of freedom when no cell is empty. A participant with one cell adds nothing and is left out."""
    d = np.asarray(d, float)
    ok = np.isfinite(d)
    if not ok.all():
        d = d[ok.sum(1) > 1]
        ok = np.isfinite(d)
        n, k = d.shape
        if n < 3 or (ok.sum(0) < 2).any():
            return np.nan, k - 1, np.nan, np.nan
        i, j = np.nonzero(ok)
        A, B = np.eye(n)[i], np.eye(k)[j]
        rss = lambda X: ((d[ok] - X @ np.linalg.lstsq(X, d[ok], rcond=None)[0]) ** 2).sum()
        full, df2 = rss(np.c_[A, B]), len(i) - n - k + 1
        F = (rss(A) - full) / (k - 1) / (full / df2)
        return F, k - 1, df2, stats.f.sf(F, k - 1, df2)
    n, k = d.shape
    ss = n * ((d.mean(0) - d.mean()) ** 2).sum()
    e = d - d.mean(0) - d.mean(1, keepdims=True) + d.mean()
    F = ss / (k - 1) / ((e ** 2).sum() / ((n - 1) * (k - 1)))
    return F, k - 1, (n - 1) * (k - 1), stats.f.sf(F, k - 1, (n - 1) * (k - 1))


def linear(d):
    """Linear contrast over the columns, tested over participants: mean slope per step, F(1, n-1), p, slopes.

    With empty cells a participant's slope is fitted to the columns there are, and is NaN with fewer than three."""
    d = np.asarray(d, float)
    x, s = np.arange(d.shape[1]), np.full(len(d), np.nan)
    for i, r in enumerate(d):
        ok = np.isfinite(r)
        if ok.sum() >= min(3, d.shape[1]):
            s[i] = np.polyfit(x[ok], r[ok], 1)[0]
    if np.isfinite(s).sum() < 3:
        return np.nan, np.nan, np.nan, s
    t = stats.ttest_1samp(s[np.isfinite(s)], 0)
    return np.nanmean(s), t.statistic ** 2, t.pvalue, s


def pattern(o, m, a, b, method="rwls"):
    """Fisher-transformed correlation over the voxels of m of the t-maps of two contrasts (M6)."""
    t = o["exp"].get(method, o["exp"]["rwls"])["t"]     # only sub-01 has the methods "rwls by blocks" and "rwls run 2"
    return np.arctanh(np.corrcoef(t[a][m], t[b][m])[0, 1])


# ---------------------------------------------------------------- group maps (M3)


def group(maps, mask):
    """One-sample t over participants, df, and the resels of the search volume."""
    d = np.stack([m[mask] for m in maps]).astype(float)
    n = len(d)
    sd = d.std(0, ddof=1)
    t = np.zeros(mask.shape)
    t[mask] = d.mean(0) / sd * np.sqrt(n)
    return t, n - 1, resels(mask, d - d.mean(0), n - 1)[0]


def bh(p, q=0.05):
    s = np.sort(p)
    k = np.flatnonzero(s <= q * np.arange(1, len(s) + 1) / len(s))
    return s[k[-1]] if len(k) else -1.0


def group_threshold(t, df, res, mask, kind="voxel", q=0.05, k=10):
    """Significant voxels at FDR q with clusters of at least k voxels. kind "voxel" or "peak" (O3): peaks above p < .001,
    whose p-values come from random field theory (SPM8's topological FDR). Returns the mask and the t threshold."""
    if kind == "voxel":
        pc = bh(stats.t.sf(t[mask], df), q)
        u = stats.t.isf(pc, df) if pc > 0 else np.inf
    else:
        u0 = stats.t.isf(0.001, df)
        pk = t[(t == ndimage.maximum_filter(t, footprint=CONN)) & mask & (t > u0)]
        a, g = 4 * np.log(2), special.gammaln
        b = np.exp(g((df + 1) / 2) - g(df / 2))

        def ec(x):
            c = (1 + x * x / df) ** ((1 - df) / 2)
            return (res[0] * stats.t.sf(x, df) + res[1] * np.sqrt(a) / (2 * np.pi) * c
                    + res[2] * a / (2 * np.pi) ** 1.5 * b / np.sqrt(df / 2) * x * c
                    + res[3] * a ** 1.5 / (2 * np.pi) ** 2 * c * ((df - 1) / df * x * x - 1))
        p = np.clip(ec(pk) / ec(u0), 0, 1)
        pc = bh(p, q)
        u = pk[p <= pc].min() if pc > 0 else np.inf
    s = (t >= u) & mask
    cl, n = ndimage.label(s, CONN)
    size = np.bincount(cl.ravel())
    size[0] = 0
    return s & (size[cl] >= k), u


def lr(*left):
    return tuple(left) + tuple(x + 1 for x in left)


NAMED = {  # labels for the group maps' region claims (Harvard-Oxford; the cerebellum is FreeSurfer's)
    "fusiform gyrus": ("HO", lr(73, 75, 77, 79)), "inferior temporal gyrus": ("HO", lr(27, 29, 31)),
    "calcarine sulcus": ("HO", lr(47)), "cerebellum": ("FS", (7, 8, 46, 47)),
    "lateral prefrontal": ("HO", lr(7, 9, 11)), "lateral occipital": ("HO", lr(43, 45)), "insula": ("HO", lr(3)),
    "dorsal anterior cingulate": ("HO", lr(57)), "right superior parietal": ("HO", (36,)),
}


def to_template(atlas_img, tpl):
    """Atlas labels at the template's voxels, nearest neighbour."""
    a = np.asarray(atlas_img.dataobj).astype(int)
    g = np.indices(tpl.shape).reshape(3, -1)
    c = np.linalg.inv(atlas_img.affine) @ tpl.affine @ np.r_[g, np.ones((1, g.shape[1]))]
    c = np.rint(c[:3]).astype(int)
    ok = ((c >= 0) & (c < np.array(a.shape)[:, None])).all(0)
    v = np.zeros(g.shape[1], int)
    v[ok] = a[tuple(c[:, ok])]
    return v.reshape(tpl.shape)


# ---------------------------------------------------------------- tables for the claims

FOUR = ["SPID", "SP", "ID", "NA"]


def average(o, m, method="rwls", scale="raw", conds=FOUR):
    """Mean beta over the voxels of m per condition (M5); scale "psc": percent of the region's mean signal (O4 b)."""
    b = np.array([o["exp"].get(method, o["exp"]["rwls"])["beta"][NAMES.index(c)][m].mean() for c in conds])
    return b if scale == "raw" else 100 * b / o["base"][m].mean()


ROI_VARIANTS = {  # name -> arguments of rois(), GLM, beta scale, left-out participants
    "main": ({}, "rwls", "raw", ()), "FWE .01 only (O1 a)": (dict(o1="a"), "rwls", "raw", ()),
    "peak cluster (O2 b)": (dict(o2="b"), "rwls", "raw", ()), "FWE .01, cluster": (dict(o1="a", o2="b"), "rwls", "raw", ()),
    "percent signal (O4 b)": ({}, "rwls", "psc", ()), "p < .001 for all": (dict(strict=0.001), "rwls", "raw", ()),
    "FreeSurfer labels": (dict(atlas="FS"), "rwls", "raw", ()), "ordinary LS": ({}, "ols", "raw", ()),
    "PPA before y = -75 mm": (dict(front=-75), "rwls", "raw", ()), "without sub-01": ({}, "rwls", "raw", ("sub-01",)),
    "sub-01, run 2 only": ({}, "rwls run 2", "raw", ()), "sub-01, by blocks": ({}, "rwls by blocks", "raw", ()),
}
SUB_VARIANTS = {
    "main": ({}, "rwls", "raw", ()), "complete cases": (dict(complete=True), "rwls", "raw", ()),
    "whole section if empty": (dict(whole=True), "rwls", "raw", ()),
    "FWE .01 only (O1 a)": (dict(o1="a"), "rwls", "raw", ()), "FWE .01, 4 voxels": (dict(o1="a", least=4), "rwls", "raw", ()),
    "one threshold per side": (dict(o1="b"), "rwls", "raw", ()), "p < .05 for all": (dict(strict=0.05), "rwls", "raw", ()),
    "5 voxels enough": (dict(least=5), "rwls", "raw", ()), "contiguous 5th (O8 a)": (dict(o8="a"), "rwls", "raw", ()),
    "scenes > baseline (O6 b)": (dict(o6="b"), "rwls", "raw", ()), "percent signal (O4 b)": ({}, "rwls", "psc", ()),
    "FreeSurfer labels (O7)": (dict(atlas="FS"), "rwls", "raw", ()),
    "FreeSurfer, whole": (dict(atlas="FS", whole=True), "rwls", "raw", ()), "ordinary LS": ({}, "ols", "raw", ()),
    "PPA before y = -75 mm": (dict(front=-75), "rwls", "raw", ()), "without sub-01": ({}, "rwls", "raw", ("sub-01",)),
    "sub-01, run 2 only": ({}, "rwls run 2", "raw", ()), "sub-01, by blocks": ({}, "rwls by blocks", "raw", ()),
}
# Every combination of the readings, for the counts of outcomes. O4 (beta scale) cannot change a correlation of t-values.
ROI_CROSSED = {(a, b, c, d): (dict({"strict": 0.001} if a == "p .001" else {"o1": a}, o2=b, atlas=c), "rwls", d, ())
               for a in ("a", "b", "p .001") for b in "ab" for c in ("HO", "FS") for d in ("raw", "psc")}
SUB_CROSSED = {(a, b, c, d, e): (dict({"strict": 0.05} if a == "p .05" else {"o1": a}, o6=b, atlas=c, o8=d), "rwls", e, ())
               for a in ("section", "b", "p .05") for b in "ab" for c in ("HO", "FS") for d in "ab" for e in ("raw", "psc")}


def roi_table(P, kw, method, scale, out):
    """Per region: betas (participants x SPID, SP, ID, NA) and the pattern correlations, for participants with the region."""
    T = {n: dict(beta=[], assoc=[], z=[], sub=[], n=[]) for n in ROIS}
    for o in P:
        if o["sub"] in out:
            continue
        for n, (m, _) in rois(o, **kw).items():
            if m is None:
                continue
            T[n]["beta"].append(average(o, m, method, scale))
            T[n]["assoc"].append(pattern(o, m, "scenes", "assoc-NA", method))
            T[n]["z"].append([[pattern(o, m, s, a, method) for a in ("SPID-NA", "SP-NA", "ID-NA")] for s in ("scenes", "objects")])
            T[n]["sub"].append(o["sub"])
            T[n]["n"].append(int(m.sum()))
    return {n: {k: np.array(v) for k, v in d.items()} for n, d in T.items()}


def sub_table(P, kw, method, scale, out):
    """Per hemisphere, anterior to posterior: SP-NA and ID-NA betas, their pattern correlations with scenes against objects
    and scrambled, voxel counts, and the correlations over sections added up from either end. NaN for a section left out."""
    T = {h: dict(avg=[], z=[], n=[], cum=[], sub=[]) for h in ("LH", "RH")}
    for o in P:
        if o["sub"] in out:
            continue
        for h, (secs, _) in subregions(o, **kw).items():
            if all(m is None for m in secs):
                continue
            two = [np.nan, np.nan]
            f = lambda m: two if m is None else [pattern(o, m, "scenes-objscr", a, method) for a in ("SP-NA", "ID-NA")]
            b = np.array([[np.nan] * 4 if m is None else average(o, m, method, scale) for m in secs])
            join = lambda ms: np.any([m for m in ms if m is not None], 0) if any(m is not None for m in ms) else None
            T[h]["avg"].append(np.c_[b[:, 1] - b[:, 3], b[:, 2] - b[:, 3]])
            T[h]["z"].append([f(m) for m in secs])
            T[h]["n"].append([np.nan if m is None else int(m.sum()) for m in secs])
            T[h]["cum"].append([[f(join(secs[: k + 1])) for k in range(5)], [f(join(secs[4 - k:])) for k in range(5)]])
            T[h]["sub"].append(o["sub"])
    return {h: {k: np.array(v) for k, v in d.items()} for h, d in T.items()}
