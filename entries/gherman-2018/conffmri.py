"""fMRI measures for Gherman & Philiastides (2018) on OpenNeuro ds002739, snapshot 1.0.0.

The BOLD files are already taken through the paper's FEAT preprocessing (README: 771 volumes, motion and slice timing
corrected, brain extracted, 8 mm smoothing, 100 s high-pass), in each run's own space. What is left is registration,
the three-level GLM and the threshold. FSL is not installable from PyPI, so its steps are written here: FILM
prewhitening, fixed effects over runs, FLAME 1 over subjects. "claims" is the opening comment of claims/gherman-2018.yaml.
"""
import gzip

import nibabel as nib
import numpy as np
from scipy import ndimage, sparse, stats

from confeeg import RUNS, _get, path

TR, NVOL = 2.0, 771                      # Methods, MRI data acquisition and fMRI preprocessing
# templates and atlases, pinned by S3 object version: FSL's MNI152 (6th generation) and Harvard-Oxford, from TemplateFlow
TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
TEMPLATE = {"T1w": "T1w.nii.gz?versionId=wP4Tq34fGSO9geHNnPvjHqyakULe6puk",
            "mask": "desc-brain_mask.nii.gz?versionId=EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL",
            "cortex": "atlas-HOCPA_desc-th25_dseg.nii.gz?versionId=QMTYOEaKE.R4m0B3eW2M0DS7QmnEX9DQ",
            "subcortex": "atlas-HOSPA_desc-th25_dseg.nii.gz?versionId=Be4MAF6.SzINzGTZaaw9Me8xnbpdH.VP"}
# label numbers, from tpl-MNI152NLin6Asym_atlas-HOCPA_dseg.tsv and tpl-MNI152NLin6Asym_atlas-HOSPA_dseg.tsv beside them
CORTEX = {"insula": [2], "frontal operculum": [41], "precentral": [7], "subcallosal": [27], "lateral occipital": [22, 23],
          "posterior cingulate": [30], "precuneus": [31], "planum temporale": [46], "occipital pole": [48],
          "frontal orbital": [33], "frontal medial": [25]}
SUBCORTEX = {"caudate, putamen or accumbens": [5, 6, 11, 16, 17, 21], "accumbens": [11, 21], "putamen or pallidum": [6, 7, 17, 18],
             "amygdala or hippocampus": [9, 10, 19, 20]}
Z_MIN, K_MIN, MARGIN = 2.57, 162, 8.0    # claims M7


def nifti(url):
    b = _get(url)
    return nib.Nifti1Image.from_bytes(gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b)


def bold(files, s, run):
    """A run as volumes x voxels, a view of the file's own bytes, with its shape and affine."""
    b = gzip.decompress(_get(files.url[path("bold", s, run)]))
    h = nib.Nifti1Header(b[:348])
    assert h.get_data_dtype() == np.dtype("<f4") and h.get_data_shape()[3] == NVOL
    off = int(h["vox_offset"]) or 352                                    # 0 in these files: the data start at 352
    n = int(np.prod(h.get_data_shape()))
    return np.frombuffer(b, "<f4", n, off).reshape(NVOL, -1), h.get_data_shape()[:3], h.get_best_affine()


def template(name):
    return nifti(TF + TEMPLATE.get(name, name))


# -------------------------------------------------------------------------------------------------------- registration

def _ants(im, data=None):
    import ants
    d = np.asarray(im.dataobj if data is None else data, dtype="f4")
    a, flip = im.affine, np.diag([-1, -1, 1.0])                  # NIfTI is RAS, ITK is LPS
    sp = np.linalg.norm(a[:3, :3], axis=0)
    return ants.from_numpy(d, origin=list(flip @ a[:3, 3]), spacing=list(sp), direction=flip @ a[:3, :3] / sp)


def prepare(files, s, t1name):
    """The inputs of `register`, which no seed changes: the T1 at 2 mm with its bias field corrected, and each run's mean volume."""
    import ants
    t1 = ants.resample_image(_ants(nifti(files.url[t1name])), (2, 2, 2), False, 0)
    t1 = ants.n4_bias_field_correction(t1, shrink_factor=3, convergence={"iters": [30, 20, 10], "tol": 1e-6})
    means = {}
    for run in RUNS:
        v, shape, affine = bold(files, s, run)
        means[run] = nib.Nifti1Image(v.mean(0).reshape(shape, order="F"), affine)
        del v
    return t1, means


def register(files, s, t1name, tmpl, tmask, seed=1, prep=None):
    """Maps from each run's voxels to the 2 mm MNI grid.

    T1 (at 2 mm) to MNI: affine and symmetric normalisation of the whole head (ANTs, in place of FNIRT); brain mask from
    the template; each run's mean volume to the T1 brain: rigid, mutual information (in place of boundary-based
    registration). Returns per run a sparse matrix (MNI brain voxels x run voxels, trilinear), the run's mask, and checks:
    correlations with the template, the T1 and mean BOLD volume at the MNI brain voxels (t1, epi), and the mean BOLD volume on
    the whole MNI grid, not cut to the template's brain (whole).
    The seed is a standard choice, 1; registration_seeds.ipynb repeats the analysis with two more (seed plus 1000 and 2000).
    The seed is set in ants.config: the functions of antspyx take a random_seed argument and ignore it. With one thread and
    this seed the maps repeat exactly on one machine.
    """
    import ants
    ants.config._random_seed = seed
    t1, means = prep or prepare(files, s, t1name)
    tm, km = _ants(tmpl), _ants(tmask)
    r = ants.registration(tm, t1, "antsRegistrationSyNQuickRepro[s]")
    brain = t1 * ants.apply_transforms(t1, km, r["invtransforms"], interpolator="nearestNeighbor",
                                       whichtoinvert=[True, False])
    inside = np.asarray(tmask.dataobj) > 0
    w1 = ants.apply_transforms(tm, t1, r["fwdtransforms"]).numpy()
    out = dict(t1_corr=float(np.corrcoef(w1[inside], np.asarray(tmpl.dataobj)[inside])[0, 1]), t1=w1[inside].astype("f4"), runs={})
    for run in RUNS:
        b = means[run]
        mean = np.asarray(b.dataobj)
        q = ants.registration(brain, _ants(b, mean), "Rigid", aff_metric="mattes")
        chain = r["fwdtransforms"] + q["fwdtransforms"]
        # where each MNI voxel comes from: the run's voxel indices carried through the same transforms
        ijk = np.meshgrid(*[np.arange(-4, n + 4) for n in mean.shape], indexing="ij")
        aff = b.affine.copy()
        aff[:3, 3] = (b.affine @ [-4, -4, -4, 1])[:3]
        big = nib.Nifti1Image(np.zeros(ijk[0].shape, "f4"), aff)
        xyz = np.stack([ants.apply_transforms(tm, _ants(big, g), chain, defaultvalue=-99).numpy()[inside]
                        for g in ijk], 1)
        mask = mean > 0
        W = _trilinear(xyz, mask)
        out["runs"][run] = dict(W=W, mask=mask)
        e = np.asarray(W @ mean[mask]).ravel()
        cov = np.asarray(W.sum(1)).ravel() > 0.5
        out["runs"][run]["epi_corr"] = float(np.corrcoef(e[cov], np.asarray(tmpl.dataobj)[inside][cov])[0, 1])
        out["runs"][run]["epi"] = np.where(cov, e, np.nan).astype("f4")
        out["runs"][run]["coverage"] = float(cov.mean())
        out["runs"][run]["whole"] = ants.apply_transforms(tm, _ants(b, mean), chain, defaultvalue=0).numpy().astype("f4")
    return out


def _trilinear(xyz, mask):
    num = np.full(mask.shape, -1)
    num[mask] = np.arange(mask.sum())
    lo = np.floor(xyz).astype(int)
    fr = xyz - lo
    R, C, V = [], [], []
    for c in np.ndindex(2, 2, 2):
        p = lo + c
        ok = ((p >= 0) & (p < mask.shape)).all(1)
        w = np.prod(np.where(c, fr, 1 - fr), 1)
        j = np.full(len(p), -1)
        j[ok] = num[tuple(p[ok].T)]
        k = np.flatnonzero((j >= 0) & (w > 0))
        R.append(k), C.append(j[k]), V.append(w[k])
    return sparse.csr_matrix((np.concatenate(V).astype("f4"), (np.concatenate(R), np.concatenate(C))),
                             (len(xyz), int(mask.sum())))


# -------------------------------------------------------------------------------------------------------------- design

DT = 0.05                                 # s, grid on which events are convolved


def hrf(derivative=False):
    """FSL's double gamma: lags 6 and 16 s, SDs 2.449 and 4 s, ratio 6 (claims M6)."""
    t = np.arange(0, 32, DT)
    g = lambda m, sd: stats.gamma.pdf(t, (m / sd) ** 2, scale=sd ** 2 / m)
    h = g(6, 2.449) - g(16, 4) / 6
    return h / h.sum()


_H = hrf()


def convolved(onset, duration, height=1.0, raw=False):
    """Events convolved and read at the middle of each volume, to which FSL's slice timing correction refers."""
    n = int(NVOL * TR / DT)
    x = np.zeros(n + 1)
    a = np.clip(np.round(np.asarray(onset, float) / DT).astype(int), 0, n)
    b = np.clip(np.round((np.asarray(onset, float) + duration) / DT).astype(int), 0, n)
    h = np.broadcast_to(height, a.shape)
    np.add.at(x, a, h)
    np.add.at(x, b, -h)
    x = np.cumsum(x)[:n]
    if raw:
        return x
    return np.convolve(x, _H)[:n][int(TR / 2 / DT)::int(TR / DT)]


def _highpass():
    """FSL's temporal high-pass for a 100 s cutoff: a Gaussian-weighted straight line (sigma 25 volumes) taken out."""
    t = np.arange(NVOL)
    d = t[None] - t[:, None]
    w = np.exp(-0.5 * (d / (100 / TR / 2)) ** 2)
    s0, s1, s2 = w.sum(1), (w * d).sum(1), (w * d * d).sum(1)
    return np.eye(NVOL) - w * (s2[:, None] - s1[:, None] * d) / (s0 * s2 - s1 ** 2)[:, None]


HP = _highpass()


def columns(tr, events, amps):
    """Every convolved regressor of a run, before filtering. tr: the run's valid trials; events: the run's fMRI table;
    amps: {name: amplitude per valid trial} for EEG-derived amplitudes locked to the stimulus.
    Modulated regressors are demeaned over the run's valid trials (O10a); with the unmodulated columns valid_* the
    amplitudes as they are (O10c) follow by addition. All sticks last 0.1 s (Methods, GLM analysis)."""
    g = {k: v for k, v in events.groupby("trial_type")}
    dot, prompt, resp = tr.dot_onset.values, tr.rating_onset.values, tr.dot_onset.values + tr.RT.values / 1000
    c, mean, sd = {}, {}, {}

    def mod(name, onset, a, unit):
        a = np.asarray(a, float)
        mean[name], sd[name] = (a.mean(), unit), a.std(ddof=1)
        c[name] = convolved(onset, 0.1, a - a.mean())
    for k, a in amps.items():
        mod(k, dot, a, "valid_dot")
        if k in ("y", "y_s", "y_w", "y_w_s"):
            mod("y_rat" + k[1:], prompt, a, "valid_rat")
    mod("rdec", dot, tr.rating.values, "valid_dot")
    mod("rrat", prompt, tr.rating.values, "valid_rat")
    mod("rt", resp, tr.RT.values / 1000, "resp")
    c["accuracy"] = convolved(dot, 0.1, tr.accuracy.values)
    c["valid_dot"], c["valid_rat"], c["resp"] = (convolved(o, 0.1) for o in (dot, prompt, resp))
    c["dots"] = convolved(g["dot_stim_alltrials"].onset.values, 0.1)          # valid and missed trials
    allp = g["rating_stim_alltrials"].onset.values
    c["prompts"] = convolved(allp, 0.1)
    # for the variant "full_m": stimuli and prompts that belong to no valid trial (without a choice there is no prompt)
    for k, every, valid in (("missed_dot", g["dot_stim_alltrials"].onset.values, dot), ("missed_rat", allp, prompt)):
        alone = every[np.abs(every[:, None] - valid[None]).min(1) > 0.1]
        if len(alone):
            c[k] = convolved(alone, 0.1)
    fr = g["rating_firstresp_alltrials"]
    last = fr.onset.values + fr.duration.fillna(0).values
    start = allp[np.clip(np.searchsorted(allp, fr.onset.values, "right") - 1, 0, None)]
    c["box_a"] = convolved(start, last - start)                               # O11a: prompt to last press
    c["box_b"] = convolved(fr.onset.values, last - fr.onset.values)           # O11b: first to last press
    c["rest"] = convolved(g["rest_break"].onset.values, g["rest_break"].duration.values)
    for k in ("rotX", "rotY", "rotZ", "translX", "translY", "translZ"):
        c[k] = g[f"motionparams_{k}"].param_value.values.astype(float)
    return c, mean, sd


MOTION = ["rotX", "rotY", "rotZ", "translX", "translY", "translZ"]


def model(name, y="y", box="box_a"):
    """Regressor names of each GLM (Methods, GLM analysis; claims M6). full_m, a variant: missed trials have regressors of
    their own at the stimulus and the prompt, so that they no longer count as trials of amplitude 0. A constant added to
    the amplitudes then changes nothing, as the valid trials' own mean is in the model."""
    dec, rat = [y, "rdec", "alpha", "accuracy", "dots", "rt"], ["rrat", box, "prompts"]
    return {"full": dec + rat, "no_rdec": [k for k in dec if k != "rdec"] + rat, "no_y": dec[1:] + rat,
            "rating_y": ["y_rat" + y[1:]] + rat, "decision": dec, "rating": rat, "resp": dec + ["resp"] + rat,
            "full_m": dec + rat + ["missed_dot", "missed_rat"]}[name] + ["rest"]


# -------------------------------------------------------------------------------------------------------- first level

NFFT, NLAG = 1600, 28                     # zero-padded length; Tukey taper to the square root of 771 volumes, as FILM


def _c_order(mask):
    """Order that takes the mask's voxels from the file's (Fortran) order to numpy's."""
    rank = np.empty(mask.size, int)
    f = np.flatnonzero(mask.ravel(order="F"))
    rank[f] = np.arange(len(f))
    return rank.reshape(mask.shape, order="F")[mask]


def load_bold(files, s, run, mask):
    """Voxels x volumes, demeaned."""
    y = bold(files, s, run)[0][:, np.flatnonzero(mask.ravel(order="F"))].T
    y = y[_c_order(mask)]
    y -= y.mean(1, keepdims=True)
    return y


def whitening(y, X, mask):
    """Power weights of each voxel's noise (voxels x frequencies): the autocorrelation of the residuals of the design X,
    tapered, smoothed in space (5 mm, FILM's setting, here a Gaussian), as FILM does."""
    P = np.linalg.pinv(X)
    r = y - (y @ P.T.astype("f4")) @ X.T.astype("f4")
    f = np.arange(NFFT // 2 + 1)
    w = np.full(len(f), 2.0)
    w[0] = w[-1] = 1
    lag = np.arange(NLAG)
    cos = np.cos(2 * np.pi * np.outer(f, lag) / NFFT)
    ac = np.empty((len(y), NLAG), "f4")
    for a in range(0, len(y), 4000):
        p = np.abs(np.fft.rfft(r[a:a + 4000], NFFT, axis=1)) ** 2
        ac[a:a + 4000] = (p * w) @ cos
    ac = ac / ac[:, :1] * (0.5 * (1 + np.cos(np.pi * lag / NLAG)))
    m = mask.astype("f4")
    sig = (5 / 3, 5 / 3, 5 / 3.3)
    den = ndimage.gaussian_filter(m, sig)[mask]
    for k in range(1, NLAG):
        v = np.zeros(mask.shape, "f4")
        v[mask] = ac[:, k]
        ac[:, k] = ndimage.gaussian_filter(v, sig)[mask] / den
    spec = (ac * np.r_[1, np.full(NLAG - 1, 2.0)]) @ cos.T
    return (1 / np.maximum(spec, 0.02)).astype("f4")


class Run:
    """All products of a run's data with a set of columns, from which any model on those columns is solved."""

    def __init__(self, y, cols, base, mask):
        self.names = list(cols)
        X = HP @ np.stack([cols[k] for k in self.names], 1)
        X = X - X.mean(0)
        self.scale = np.sqrt((X ** 2).sum(0))
        X = X / self.scale
        self.X = X
        self.ix = {k: i for i, k in enumerate(self.names)}
        wt = whitening(y, X[:, [self.ix[k] for k in base]], mask)
        fw = np.full(NFFT // 2 + 1, 2 / NFFT)
        fw[0] = fw[-1] = 1 / NFFT
        F = np.fft.rfft(X, NFFT, axis=0)
        iu = np.triu_indices(X.shape[1])
        GG = ((F[:, iu[0]] * F[:, iu[1]].conj()).real * fw[:, None]).astype("f4")
        n, K = len(y), X.shape[1]
        self.G, self.b, self.yy = np.empty((n, K, K), "f4"), np.empty((n, K), "f4"), np.empty(n)
        for a in range(0, n, 4000):
            Yf, w = np.fft.rfft(y[a:a + 4000], NFFT, axis=1), wt[a:a + 4000]
            g = w @ GG
            self.G[a:a + 4000, iu[0], iu[1]] = g
            self.G[a:a + 4000, iu[1], iu[0]] = g
            wf = w * fw.astype("f4")
            self.b[a:a + 4000] = (wf * Yf.real) @ F.real + (wf * Yf.imag) @ F.imag
            self.yy[a:a + 4000] = (wf * np.abs(Yf) ** 2).sum(1)

    def fit(self, names, want, mix=None):
        """GLS fit of the named columns. mix: {name: (other column, factor)} adds factor times another column to a
        regressor (amplitudes as they are, O10c). Returns {name: (cope, varcope)} per unit of the column."""
        T = np.zeros((len(self.names), len(names)))
        for j, k in enumerate(names):
            T[self.ix[k], j] = 1
            if mix and k in mix and mix[k][1]:
                o, m = mix[k]
                T[self.ix[o], j] = m * self.scale[self.ix[o]] / self.scale[self.ix[k]]
        use = np.flatnonzero(T.any(1))
        t, ix = T[use], [names.index(k) for k in want]
        n, p = len(self.b), len(names)
        beta, se = np.empty((n, len(want))), np.empty((n, len(want)))
        for a in range(0, n, 4000):                                      # a part of the voxels at a time, for memory
            b = self.b[a:a + 4000][:, use] @ t
            G = t.T @ self.G[a:a + 4000][:, use[:, None], use].astype(float) @ t
            S = np.linalg.solve(G, np.concatenate([b[:, :, None], np.broadcast_to(np.eye(p)[:, ix], (len(b), p, len(ix)))], 2))
            s2 = (self.yy[a:a + 4000] - (S[:, :, 0] * b).sum(1)) / (NVOL - 1 - p)
            beta[a:a + 4000] = S[:, ix, 0]
            se[a:a + 4000] = s2[:, None] * S[:, ix, 1 + np.arange(len(ix))]
        out = {}
        for i, k in enumerate(want):
            sc = self.scale[self.ix[k]]
            out[k] = beta[:, i] / sc, se[:, i] / sc ** 2
        return out


# ------------------------------------------------------------------------------------------------------- higher levels

def to_mni(W, v):
    """Trilinear value over the run's brain voxels; voxels with less than half their weight in the brain are empty."""
    den = np.asarray(W.sum(1)).ravel()
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(den > 0.5, (W @ v) / den, np.nan)


def fixed(parts):
    """Fixed effects over runs: inverse-variance weighted mean. parts: [(cope, varcope), ...]."""
    w = [1 / v for _, v in parts]
    s = sum(w)
    return sum(c * k for (c, _), k in zip(parts, w)) / s, 1 / s


def flame1(c, v):
    """Mixed-effects Z over subjects (subjects x voxels), as FLAME 1: the between-subject variance at the mode of its
    marginal (REML) likelihood, never below 0, then t with n - 1 degrees of freedom turned into Z."""
    c, v = c.astype(float), v.astype(float)
    n = len(c)
    sc = v.mean(0) + c.var(0)
    c, v = c / np.sqrt(sc), v / sc

    def score(s2):
        w = 1 / (v + s2)
        sw = w.sum(0)
        m = (w * c).sum(0) / sw
        return -sw + (w ** 2).sum(0) / sw + (w ** 2 * (c - m) ** 2).sum(0), m, sw
    lo, hi = np.zeros(c.shape[1]), np.full(c.shape[1], 20.0)
    neg = score(lo)[0] <= 0
    for _ in range(24):
        mid = (lo + hi) / 2
        up = score(mid)[0] > 0
        lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
    s2 = np.where(neg, 0, (lo + hi) / 2)
    _, m, sw = score(s2)
    t = m * np.sqrt(sw)
    return (np.sign(t) * stats.norm.isf(stats.t.sf(np.abs(t), n - 1))).astype("f4")


def clusters(z, inside, sign=1, k_min=K_MIN, z_min=Z_MIN):
    """Label volume and table of the clusters of one sign that pass the threshold (26 neighbours)."""
    vol = np.zeros(inside.shape, "f4")
    vol[inside] = np.nan_to_num(z) * sign
    lab, n = ndimage.label(vol >= z_min, np.ones((3, 3, 3)))
    size = np.bincount(lab.ravel(), minlength=n + 1)
    size[0] = 0
    keep = np.flatnonzero(size >= k_min)
    out, new = [], np.zeros(lab.shape, int)
    for i, k in enumerate(keep[np.argsort(-size[keep])], 1):
        new[lab == k] = i
        p = np.unravel_index(np.argmax(np.where(lab == k, vol, -1)), vol.shape)
        out.append(dict(cluster=i, voxels=int(size[k]), peak_z=round(float(vol[p]), 2), peak=mni(p)))
    return new, out


AFF = np.array([[2, 0, 0, -90], [0, 2, 0, -126], [0, 0, 2, -72], [0, 0, 0, 1.0]])


def mni(ijk):
    return [int(v) for v in AFF[:3, :3] @ np.asarray(ijk) + AFF[:3, 3]]


def grid():
    return np.stack(np.meshgrid(*[np.arange(n) for n in (91, 109, 91)], indexing="ij"), -1) * 2 + AFF[:3, 3]


_XYZ = grid()


def sphere(p, r=MARGIN):
    return ((_XYZ - np.asarray(p)) ** 2).sum(-1) <= r * r


def found(lab, peaks):
    """For each printed peak the cluster with a voxel within 8 mm of it, or 0 (claims M7)."""
    out = []
    for p in peaks:
        v = lab[sphere(p)]
        out.append(int(np.bincount(v[v > 0]).argmax()) if (v > 0).any() else 0)
    return out


# peaks of Supplementary Tables 1 and 2 and of the text, as the criteria list them, and per claim on the ratings: peaks, sign, regressor,
# and the number of peaks found that the criterion asks for (reproduced, partial)
PEAKS = dict(
    fig4a=[[-10, 4, -10], [12, 4, -10], [-28, 46, -8], [32, 38, -6], [2, 36, 6], [-42, -68, -10], [48, -82, 8], [40, 62, 10], [-28, -18, 2], [4, -102, 8], [22, -46, -22], [54, -46, -16]],
    fig4a_neg=[[14, 12, 64], [-6, 12, 52], [50, 16, 2], [50, 4, 46], [-44, 2, 38]],
    fig4b=[[-58, -56, 34], [60, -54, 36], [24, 58, 26], [-20, 52, 26], [-44, 24, -8], [42, 22, -6], [44, 20, 42], [-40, 20, 42], [0, 42, 34], [-50, 22, 6], [58, 30, 8], [-2, -68, 38], [-38, -62, -22],
           [-2, -26, 32], [50, 2, -34], [10, -10, 2], [-12, -10, 6], [-2, -80, 0], [16, -90, 2], [-12, -92, 2], [56, -34, -12], [-54, -30, -8], [28, -90, -10], [44, -74, 20], [-40, -88, 20]],
    fig4b_pos=[[28, -10, -14], [-28, -12, -12], [-22, 18, 2], [-38, -10, 70], [38, -14, 70]],
    vmpfc=[[-8, 40, -14]], precentral=[[30, -20, 64]], ppi=[[16, 18, -16], [-28, 28, -20], [-40, 46, 4], [48, 22, 30]])
RULE = {"fig4a-ratings-positive-decision": ("fig4a", 1, "rdec", 9, 6), "ratings-negative-decision": ("fig4a_neg", -1, "rdec", 4, 3), "fig4b-ratings-negative-rating-phase": ("fig4b", -1, "rrat", 19, 13), "ratings-positive-rating-phase": ("fig4b_pos", 1, "rrat", 4, 3)}


# ------------------------------------------------------------------------------------------------------ whole analysis

O10, O11, O12 = "abc", "ab", "ab"         # amplitudes; engagement boxcar; derivatives (claims O10 to O12)
ADOPTED = ("c", "b", "a")                 # see the notebook, "Readings of the GLM"


def plan():
    """Every (model, y column, contrasts, readings) that is fitted."""
    every = [(a, b, c) for a in O10 for b in O11 for c in O12]
    no_box = [(a, "a", c) for a in O10 for c in O12]
    two = [ADOPTED, ("a", "a", "a")]
    # variants: y_b, y_c, y_d, windows by O5b, c and d (confeeg.peak); y_w, the authors' windows; y_dep, the authors' y; *_s, shifted so that the lowest
    # is 0, as the authors' deposited regressors appear to be
    return [("full", "y", ["y", "rdec", "rrat"], every), ("no_rdec", "y", ["y"], every), ("no_y", "y", ["rdec"], every),
            ("rating_y", "y", ["y_rat"], every), ("decision", "y", ["y", "rdec"], no_box), ("rating", "y", ["rrat"], every),
            ("full", "oos_a", ["oos_a"], every), ("full", "oos_b", ["oos_b"], every), ("resp", "y", ["y"], every),
            ("full", "y_b", ["y_b"], two), ("full", "y_c", ["y_c"], two), ("full", "y_d", ["y_d"], two), ("full", "y_w", ["y_w"], two), ("full", "y_dep", ["y_dep"], two),
            ("full", "y_s", ["y_s"], two[:1]), ("full", "y_w_s", ["y_w_s"], two[:1]),
            ("full", "y_dep_s", ["y_dep_s"], two[:1]), ("no_rdec", "y_w", ["y_w"], two), ("no_rdec", "y_dep", ["y_dep"], two),
            ("full_m", "y", ["y", "rdec", "rrat"], two), ("full_m", "y_w_s", ["y_w_s"], two[:1]), ("full_m", "y_dep_s", ["y_dep_s"], two[:1])] + others()


def others():
    """Variants: the remaining tests of y with this attempt's y shifted, and with the authors' windows, as it is and shifted."""
    one, none = [ADOPTED], [("c", "a", "a")]                               # the decision model has no rating boxcar
    out = [("no_rdec", "y_s", ["y_s"], one), ("no_rdec", "y_w_s", ["y_w_s"], one)]
    for y in ("y_s", "y_w", "y_w_s"):
        a = [("a", "a", "a")] if y == "y_w" else []
        out += [("rating_y", y, ["y_rat" + y[1:]], one + a), ("decision", y, [y], none + a), ("resp", y, [y], one + a)]
    return out + [("full", y, [y], one + ([("a", "a", "a")] if y == "oos_w" else [])) for y in ("oos_a_s", "oos_w", "oos_w_s")]


def seed_plan():
    """What registration_seeds.ipynb fits: the readings that decide the outcomes, with this attempt's own y."""
    a, c, d = ("a", "a", "a"), ADOPTED, ("c", "a", "a")
    return [("full", "y", ["y", "rdec", "rrat"], [c, a]), ("no_y", "y", ["rdec"], [a]), ("no_rdec", "y", ["y"], [c]), ("rating_y", "y", ["y_rat"], [c, a]),
            ("decision", "y", ["y", "rdec"], [d]), ("rating", "y", ["rrat"], [c]), ("full", "oos_a", ["oos_a"], [c]), ("full", "oos_b", ["oos_b"], [c]), ("resp", "y", ["y"], [c])]


def answers(tcs, tr, events):
    """How well the stimuli, prompts and responses of every run of the dataset explain a run's regional time courses:
    mean R2 over regions, {(subject, run): R2}, and a function of time shift, `at(subject, run, seconds)`. Differences
    between successive volumes are used, which whitens the noise. A check of the registry, not a method of the paper."""
    y = np.diff(tcs, axis=1)
    y -= y.mean(1, keepdims=True)
    y /= np.sqrt((y ** 2).sum(1, keepdims=True))

    def at(s, r, shift=0):
        t, u = events[s, r][1], tr[(tr.subject == s) & (tr.run == r)]
        on = [t.onset[t.trial_type == k].values for k in ("dot_stim_alltrials", "rating_stim_alltrials")]
        on.append(u.dot_onset.values + u.RT.values / 1000)
        X = np.diff(np.stack([convolved(o + shift, 0.1) for o in on], 1), axis=0)
        q = np.linalg.qr(X - X.mean(0))[0]
        return float(((y @ q) ** 2).sum(1).mean())
    return {k: at(*k) for k in events}, at


def regions(cortex, subcortex):
    """Region number of each voxel of the MNI brain (flat, 0 for none): the atlas regions, cortex split by hemisphere."""
    left = _XYZ[..., 0] < 0
    return np.where(cortex > 0, cortex + 100 * left, np.where((subcortex > 3) & ~np.isin(subcortex, (12, 13, 14)), subcortex + 200, 0))


def fit_run(files, tr, events, amps, s, run, regs, lab=None, todo=None, y=None):
    """All models of one run (`todo`, or plan()), in MNI space: for each registration in the list `regs`, {(model, y, contrast,
    reading): (cope, varcope)}; and the mean time course of each region of `lab` (region numbers over the MNI brain) under
    the first. The models are fitted in the run's own space, so several registrations share one fit. y: the run's data, if loaded."""
    todo = todo or plan()
    W, mask = regs[0]["W"], regs[0]["mask"]
    assert all(np.array_equal(r["mask"], mask) for r in regs)
    c, mean, sd = columns(tr, events, amps)
    with_d = {k for name, ycol, _, reads in todo for _, b, d in reads if d == "b" for k in model(name, ycol, "box_" + b)}
    for k in [k for k in c if k in with_d or (with_d and k in ("valid_dot", "valid_rat", "resp"))]:
        c["d_" + k] = np.gradient(c[k])
    y = load_bold(files, s, run, mask) if y is None else y
    tc = None if lab is None else np.stack([np.asarray(W[np.flatnonzero(lab == k)].sum(0)) @ y for k in np.unique(lab[lab > 0])])[:, 0]
    q = Run(y, c, model("full") + MOTION, mask)
    del y
    out = [{} for _ in regs]
    for name, ycol, want, readings in todo:
        done = {}
        for a, b, d in readings:
            key = ("a" if a == "b" else a, b, d)
            if key not in done:
                names = [k for k in model(name, ycol, "box_" + b) if k in c]            # a run without missed trials has no missed_*
                mix = {k: (u, m) for k, (m, u) in mean.items()} if key[0] == "c" else {}
                if d == "b":
                    names = names + ["d_" + k for k in names]
                    mix |= {"d_" + k: ("d_" + u, m) for k, (u, m) in mix.items()}
                got = q.fit(names + MOTION, want, mix)
                done[key] = [{k: (to_mni(r["W"], p), to_mni(r["W"], v)) for k, (p, v) in got.items()} for r in regs]
            for o, maps in zip(out, done[key]):
                for k, (p, v) in maps.items():
                    f = sd[k] if a == "b" else 1.0
                    o[name, ycol, k, a + b + d] = (p * f).astype("f4"), (v * f * f).astype("f4")
    return out, tc


def ppi_columns(tr, events, seed):
    """Regressors of the PPI model (Methods, Psychophysiological interaction analysis; claims fig6-ppi): stimulus onsets,
    seed time course, boxcar from stimulus to response, and their product with the boxcar centred midway between its
    extremes (i) or demeaned (ii). The two products differ by a multiple of the seed time course, which is in the model, so
    both centrings are one model and must give the same interaction."""
    g = {k: v for k, v in events.groupby("trial_type")}
    c = {"dots": convolved(g["dot_stim_alltrials"].onset.values, 0.1), "seed": seed - seed.mean(),
         "psych": convolved(tr.dot_onset.values, tr.RT.values / 1000)}
    p = c["psych"]
    c["int_i"], c["int_ii"] = (p - (p.min() + p.max()) / 2) * c["seed"], (p - p.mean()) * c["seed"]
    for k in MOTION:
        c[k] = g[f"motionparams_{k}"].param_value.values.astype(float)
    return c


def subject_ppi(files, tr, events, s, reg, seeds, own_z, hows="abcd", data=None):
    """PPI of one subject for each seed region (name: voxels of the MNI brain) and each choice of its voxels:
    a all, b own y_CONF Z above 2.57, c the 162 with the highest own Z, d the 162 that follow the region's mean best.
    data: {run: voxels x volumes}, if loaded."""
    u, parts, used = tr[tr.subject == s], [], {}
    for run in RUNS:
        t, r = u[u.run == run], reg["runs"][run]
        W, mask = r["W"], r["mask"]
        y, out = load_bold(files, s, run, mask) if data is None else data[run], {}
        cover = np.asarray(W.sum(1)).ravel() > 0.5
        back = np.asarray(W.sum(0)).ravel()
        for name, vox in seeds.items():
            ix = np.flatnonzero(vox & cover)
            ts = W[ix] @ y
            follow = np.array([np.corrcoef(v, ts.mean(0))[0, 1] for v in ts])
            z = own_z[ix]
            pick = {"a": ix, "b": ix[z > Z_MIN], "c": ix[np.argsort(-z)[:K_MIN]], "d": ix[np.argsort(-follow)[:K_MIN]]}
            for how in hows:
                sel = pick[how]
                m = np.zeros(W.shape[0], "f4")
                m[sel] = 1
                f = (W.T @ m) / np.maximum(back, 1e-6) > 0.5                 # back to the run's own voxels
                used[name, how, run] = len(sel), int(f.sum())
                if f.sum() == 0:
                    continue
                c = ppi_columns(t, events[s, run][1], y[f].mean(0))
                names = ["dots", "seed", "psych", "int_i"]
                q = Run(y, c, names + MOTION, mask)
                for k in ("int_i", "int_ii"):
                    p, v = q.fit(names[:3] + [k] + MOTION, [k])[k]
                    out[name, how, k[4:]] = to_mni(W, p), to_mni(W, v)
        parts.append(out)
    return {k: pack(*fixed([p[k] for p in parts])) for k in parts[0] if k in parts[1]}, used


def pack(p, v):
    """Cope and varcope as t and log variance in half precision (about 0.5% error), to hold every map in memory."""
    with np.errstate(all="ignore"):
        return (p / np.sqrt(v)).astype("f2"), np.log(v).astype("f2")


def unpack(t, l):
    v = np.exp(l.astype("f4"))
    return t.astype("f4") * np.sqrt(v), v


def subject_fmri(files, tr, events, amps, s, t1name, tmpl, tmask, lab=None, reg=None):
    """Registration, both runs, fixed effects. amps: {name: amplitude per valid trial of the subject}.
    Returns the registration, the packed maps, and each run's regional time courses."""
    reg = reg or register(files, s, t1name, tmpl, tmask)
    u, parts, tcs = tr[tr.subject == s], [], {}
    for run in RUNS:
        m = (u.run == run).values
        p, tcs[run] = fit_run(files, u[m], events[s, run][1], {k: v[m] for k, v in amps.items()}, s, run, [reg["runs"][run]], lab)
        parts.append(p[0])
    return reg, {k: pack(*fixed([p[k] for p in parts])) for k in parts[0]}, tcs
