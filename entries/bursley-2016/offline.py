"""Loading and measures for OpenNeuro ds000168, snapshot 1.0.0 (Bursley et al. 2016, doi:10.1371/journal.pone.0127522).

The paper used SPM8 in MATLAB, which cannot be installed from a Python lock file. This module follows the published
source of SPM8 (github.com/spm/spm8 at commit SPM8_COMMIT) for the steps it re-implements, and takes the template from
it. Where each parameter comes from:

- realignment to the first image, 8 mm smoothing, six motion regressors, epochs, fixation as the implicit baseline,
  FWE P < 0.05 voxelwise, more than 20 voxels, spheres of 15 mm, 4 volumes dropped, d': the claims' criteria (Methods).
- realignment details (5 mm smoothing, 4 mm sampling, 2nd-degree splines), trilinear resampling, bounding box of the
  normalized images, HRF, 128 s high-pass, AR(1) by ReML, 0.8 masking threshold, grand mean of 100, random field
  theory: the SPM8 defaults (the criterion of fig3-encoding-clusters names them as the standard choice). At 3 mm the
  SPM8 default bounding box gives a grid on which all four peaks of Table 1 lie.
- coregistration (rigid, mutual information) and normalization (affine and SyN) use ANTs in place of SPM8's
  unified segmentation. This is a substitution, recorded as a deviation. The target is SPM8's own canonical/avg152T1.nii.
"""
import gzip
import hashlib
import io
import json
import os
import tempfile
import time
import urllib.parse
import urllib.request

import nibabel as nib
import numpy as np
import pandas as pd
from scipy import ndimage, special, stats

DATASET, TAG = "ds000168", "1.0.0"
SPM8_COMMIT = "29d67c03ecd49bac7daca905c734aacc15dadc78"
SPM8 = f"https://raw.githubusercontent.com/spm/spm8/{SPM8_COMMIT}/"
TF_COMMIT = "318c81a96ed68654e4f07f369866060b538daedd"
_TF = "tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOSPA_"                      # Harvard-Oxford subcortical atlas
HOSPA = "https://templateflow.s3.amazonaws.com/" + _TF + "seg-th25_res-2_dseg.nii.gz?versionId=bEM5qIExG.Of0GUl0MIv2cUcROSISFPz"
HOSPA_MD5 = "548ff520a41f3350a53932a03910cf13"                                    # the git-annex key at TF_COMMIT
HOSPA_NAMES = "https://raw.githubusercontent.com/templateflow/" + _TF.replace("/", "/" + TF_COMMIT + "/") + "dseg.tsv"
TR, NVOL = 2.5, 528
PEAKS = {"PrC": (-18, -82, 40), "left MFG": (-27, 2, 61), "left DLPFC": (-51, 8, 37),
         "right precentral": (30, -7, 40)}                                        # Table 1
RADIUS = 15.0                                                                     # mm, Methods, Multivariate Analyses

# ---------------------------------------------------------------- reading


def fetch(url, tries=6):
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def list_files(tag=TAG):
    """{filename: {size, id, url}} of a snapshot, from OpenNeuro's GraphQL API. The urls are pinned to the snapshot."""
    q = '{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size id urls}}}' % (DATASET, tag)
    req = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        files = json.load(r)["data"]["snapshot"]["files"]
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=urllib.parse.quote(f["urls"][0], safe=":/?=&%"))
            for f in files}


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(fetch(files[name]["url"])), sep="\t")


def read_nifti(url):
    raw = fetch(url)
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)


def label_events(ev):
    """Name each block by its condition. The file calls all four vocabulary blocks `vocabulary`; a block belongs to the
    distractor-task condition when it follows an encoding block (Methods, Procedure)."""
    ev = ev.dropna(subset=["onset"]).reset_index(drop=True)
    main = ev[ev.task.isin(["presentation", "vocabulary", "probe"])]
    names, last, cond = {}, None, None
    for i, t in main.task.items():
        after = main.task.loc[i + 1:]
        if t == "presentation":
            cond = "distractor" if after.iloc[0] == "vocabulary" else "immediate"
            names[i] = "encoding " + cond
        elif t == "vocabulary":
            names[i] = "vocabulary " + ("distractor" if last == "presentation" else "independent")
        else:
            names[i] = "probe " + cond
        last = t
    ev["condition"] = [names.get(i, t) for i, t in ev.task.items()]
    return ev


def block_volumes(ev, condition):
    """The 48 volumes of each 120 s block of a condition, in order of time."""
    return [np.arange(48) + int(round(o / TR)) for o in ev.onset[ev.condition == condition]]


# ---------------------------------------------------------------- realignment (spm_realign.m)


def rigid(p):
    """spm_matrix for translations (mm) and rotations (rad)."""
    T = np.eye(4)
    T[:3, 3] = p[:3]
    c, s = np.cos(p[3:]), np.sin(p[3:])
    Rx = np.array([[1, 0, 0], [0, c[0], s[0]], [0, -s[0], c[0]]])
    Ry = np.array([[c[1], 0, s[1]], [0, 1, 0], [-s[1], 0, c[1]]])
    Rz = np.array([[c[2], s[2], 0], [-s[2], c[2], 0], [0, 0, 1]])
    T[:3, :3] = Rx @ Ry @ Rz
    return T


def realign(data, affine):
    """Least-squares rigid registration of every volume to the first. Returns one matrix per volume, which takes a
    position (mm) in the first volume to the same brain position in that volume, and the six parameters."""
    vox = np.sqrt((affine[:3, :3] ** 2).sum(0))
    sig = 5.0 / np.sqrt(8 * np.log(2)) / vox

    def prep(v):
        return ndimage.spline_filter(ndimage.gaussian_filter(v.astype(np.float32), sig), order=2, output=np.float32)

    def sample(c, x):
        return ndimage.map_coordinates(c, x, order=2, prefilter=False, mode="nearest")

    step = 4.0 / vox
    g = np.stack(np.meshgrid(*[np.arange(1, n - 1.5, s) for n, s in zip(data.shape[:3], step)], indexing="ij"))
    x = g.reshape(3, -1)
    ref = prep(data[..., 0])
    b = sample(ref, x)
    keep = b > b.mean() / 2                      # voxels of the head; SPM keeps those that matter most to the fit
    x, b = x[:, keep], b[keep]
    h = 0.05
    grad = np.stack([(sample(ref, x + h * e[:, None]) - sample(ref, x - h * e[:, None])) / (2 * h) for e in np.eye(3)])
    mm = affine[:3, :3] @ x + affine[:3, 3:]
    inv = np.linalg.inv(affine)
    A = np.empty((x.shape[1], 6))
    for k in range(6):
        d = np.zeros(6)
        d[k] = 1e-5
        M = rigid(d)
        moved = inv[:3, :3] @ (M[:3, :3] @ mm + M[:3, 3:]) + inv[:3, 3:]
        A[:, k] = ((moved - x) / 1e-5 * grad).sum(0)
    mats, M = [np.eye(4)], np.eye(4)
    n = np.array(data.shape[:3])[:, None]
    for v in range(1, data.shape[3]):
        c = prep(data[..., v])
        last = np.inf
        for _ in range(30):
            T = inv @ M @ affine
            y = T[:3, :3] @ x + T[:3, 3:]
            ok = ((y >= 0) & (y <= n - 1)).all(0)
            F = sample(c, y[:, ok])
            sc = b[ok].sum() / F.sum()
            r = b[ok] - F * sc
            sol = np.linalg.lstsq(A[ok].T @ A[ok], A[ok].T @ r, rcond=None)[0]
            M = M @ rigid(sol)
            ss = (r ** 2).mean()
            if np.isfinite(last) and (last - ss) / last < 1e-5:
                break
            last = ss
        mats.append(M.copy())
    par = np.array([_params(np.linalg.inv(m)) for m in mats])
    return np.array(mats), par


def _params(M):
    ry = np.arcsin(np.clip(M[0, 2], -1, 1))
    return np.r_[M[:3, 3], np.arctan2(M[1, 2], M[2, 2]), ry, np.arctan2(M[0, 1], M[0, 0])]


# ---------------------------------------------------------------- normalization (ANTs)


def to_ants(arr, affine):
    import ants
    lps = np.diag([-1, -1, 1, 1]) @ affine
    sp = np.sqrt((lps[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(arr, dtype=np.float32), origin=list(lps[:3, 3]), spacing=list(sp),
                           direction=lps[:3, :3] / sp)


def move_points(xyz, transforms):
    import ants
    p = pd.DataFrame(np.asarray(xyz) * [-1, -1, 1], columns=list("xyz"))
    q = ants.apply_transforms_to_points(3, p, transforms)
    return q[list("xyz")].to_numpy() * [-1, -1, 1]


def register(fixed, moving, kind, folder):
    """antsRegistration with the settings of ANTsPy's `Rigid` and `SyN` presets, except that the mutual information of
    the linear stages is taken over every voxel. The presets take a jittered sample, which would make the result depend
    on a random seed. Returns the transform files that take positions in the fixed image to positions in the moving."""
    import ants
    from ants.internal import get_pointer_string
    f, m = fixed.clone("float"), moving.clone("float")
    pair = f"[{get_pointer_string(f)},{get_pointer_string(m)},1"
    out = os.path.join(folder, kind)
    linear = ["--metric", f"mattes{pair},32]", "--transform", f"{'Rigid' if kind == 'rigid' else 'Affine'}[0.25]",
              "--convergence", "2100x1200x1200x0", "--smoothing-sigmas", "3x2x1x0", "--shrink-factors", "4x2x2x1"]
    syn = ["--metric", f"mattes{pair},32]", "--transform", "SyN[0.2,3,0]", "--convergence", "[40x20x10,1e-7,8]",
           "--smoothing-sigmas", "2x1x0", "--shrink-factors", "4x2x1"]
    args = ["--dimensionality", "3", "-r", pair + "]"] + linear + (syn if kind == "syn" else []) + [
        "-u", "0", "-z", "1", "--output", out, "--float", "1"]
    ants.registration(args, None)
    warps = [out + "1Warp.nii.gz"] if kind == "syn" else []
    return warps + [out + "0GenericAffine.mat"]


GRID = [np.arange(-78, 79, 3), np.arange(-112, 77, 3), np.arange(-50, 86, 3)]     # SPM8 bounding box, 3 mm
SHAPE = tuple(len(g) for g in GRID)
GRID_XYZ = np.stack(np.meshgrid(*GRID, indexing="ij"), -1).reshape(-1, 3).astype(float)
GRID_AFFINE = np.array([[3, 0, 0, -78], [0, 3, 0, -112], [0, 0, 3, -50], [0, 0, 0, 1.0]])


def normalize(mean_epi, epi_affine, t1, t1_affine, template, template_affine):
    """Positions (mm, scanner space of the first volume) of every voxel of the MNI grid, the template-space T1, its
    correlation with the template, and the positions under the affine part of the normalization alone (a comparison)."""
    import ants
    epi = to_ants(mean_epi, epi_affine)
    anat = to_ants(t1, t1_affine)
    tmpl = to_ants(template, template_affine)
    anat = ants.resample_image(ants.smooth_image(anat, 1.0, sigma_in_physical_coordinates=True), (2, 2, 2), False, 0)
    corrected = ants.n4_bias_field_correction(anat, shrink_factor=4,        # registration at 2 mm, the template's grid
                                              convergence=dict(iters=[30, 30, 20], tol=1e-6))
    with tempfile.TemporaryDirectory() as folder:
        to_epi = register(corrected, epi, "rigid", folder)
        to_t1 = register(tmpl, corrected, "syn", folder)
        in_t1 = move_points(GRID_XYZ, to_t1)
        in_epi = move_points(in_t1, to_epi)
        affine_only = move_points(move_points(GRID_XYZ, to_t1[1:]), to_epi)
        warped = ants.apply_transforms(tmpl, corrected, to_t1).numpy()
    corr = np.corrcoef(warped[template > template.mean()], template[template > template.mean()])[0, 1]
    a = np.linalg.inv(t1_affine)
    anat_mni = ndimage.map_coordinates(np.asarray(t1, np.float32), (a[:3, :3] @ in_t1.T + a[:3, 3:]), order=1)
    return in_epi, anat_mni.reshape(SHAPE), corr, affine_only


def resample(data, affine, mats, points):
    """Volumes x grid voxels: each volume read once, trilinearly (SPM8's default), at its realigned position.
    Positions outside the field of view give NaN."""
    inv = np.linalg.inv(affine)
    out = np.empty((data.shape[3], len(points)), np.float32)
    for v in range(data.shape[3]):
        T = inv @ mats[v]
        x = T[:3, :3] @ points.T + T[:3, 3:]
        out[v] = ndimage.map_coordinates(data[..., v].astype(np.float32), x, order=1, mode="constant", cval=np.nan)
    return out


def smooth(vols, fwhm=8.0):
    """8 mm smoothing in MNI space; voxels outside the field of view count as zero, as in spm_smooth."""
    s = fwhm / np.sqrt(8 * np.log(2)) / 3.0
    return np.stack([ndimage.gaussian_filter(np.nan_to_num(v).reshape(SHAPE), s, mode="constant").ravel()
                     for v in vols]).astype(np.float32)


# ---------------------------------------------------------------- first level (spm_fMRI_design, spm_filter, spm_spm)


def hrf(dt, length=32.0):
    u = np.arange(0, length / dt + 1)

    def g(h):
        return stats.gamma.pdf(u, h, scale=1 / dt)
    y = g(6) - g(16) / 6
    return y / y.sum()


def design(ev, motion, screens=True):
    """Epoch regressors for the task conditions, with (`screens`) or without the instruction, bonus and trivia
    screens; then six motion parameters and the constant."""
    dt = TR / 16
    names = [c for c in ["encoding distractor", "encoding immediate", "vocabulary distractor",
                         "vocabulary independent", "probe distractor", "probe immediate"]]
    if screens:
        names += ["instructions", "reward", "trivia"]
    X = []
    for c in names:
        u = np.zeros(NVOL * 16)
        for o, d in zip(ev.onset[ev.condition == c], ev.duration[ev.condition == c]):
            u[int(round(o / dt)):int(round((o + d) / dt))] = 1
        X.append(np.convolve(u, hrf(dt))[:len(u)][::16])
    return np.column_stack(X + [motion, np.ones(NVOL)]), names


def dct_filter(n=NVOL, cutoff=128.0):
    k = int(np.fix(2 * n * TR / cutoff + 1))
    t = np.arange(n)
    return np.column_stack([np.sqrt(2 / n) * np.cos(np.pi * (2 * t + 1) * j / (2 * n)) for j in range(1, k)])


def reml_ar1(Cy, X, nits=32):
    """Covariance of the errors as a mixture of an AR(0.2) process and its derivative (spm_reml, spm_Ce)."""
    n = len(Cy)
    lag = np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
    a = 0.2
    Q = [a ** lag, np.where(lag > 0, lag * a ** np.maximum(lag - 1, 0), 0.0)]
    h = np.array([np.trace(Cy) / n, 0.0])
    for _ in range(nits):
        iV = np.linalg.inv(h[0] * Q[0] + h[1] * Q[1])
        iVX = iV @ X
        P = iV - iVX @ np.linalg.pinv(X.T @ iVX) @ iVX.T
        PQ = [P @ q for q in Q]
        PC = P @ Cy
        g = np.array([-0.5 * np.trace(q) + 0.5 * np.sum(q * PC.T) for q in PQ])
        H = np.array([[0.5 * np.sum(p * q.T) for q in PQ] for p in PQ])
        step = np.linalg.solve(H, g)
        h = h + step
        if np.abs(step).max() < 1e-6 * abs(h[0]):
            break
    V = h[0] * Q[0] + h[1] * Q[1]
    return V * n / np.trace(V), h


def first_level(Y, X, names, weights):
    """Y: volumes x voxels, smoothed. Returns the contrasts (percent of the grand mean), the t of the first, the mask, and the
    lag-1 autocorrelation of the fitted noise model."""
    g = np.array([v[v > v.mean() / 8].mean() for v in Y])
    mask = (Y > 0.8 * g[:, None]).all(0)
    Ym = Y[:, mask].astype(np.float64) * 100 / g.mean()
    K = dct_filter()
    motion_and_const = slice(len(names), None)
    W_ = np.array([[w.get(n, 0.0) for n in names] + [0.0] * (X.shape[1] - len(names)) for w in weights.values()])

    def filt(M):
        return M - K @ (K.T @ M)
    KX, KY = filt(X), filt(Ym)
    beta = np.linalg.pinv(KX) @ KY
    res = KY - KX @ beta
    X0 = KX[:, motion_and_const]
    res0 = KY - X0 @ (np.linalg.pinv(X0) @ KY)
    d1, d2 = len(names), NVOL - np.linalg.matrix_rank(np.column_stack([X, K]))
    rss = (res ** 2).sum(0)
    F = ((res0 ** 2).sum(0) - rss) / d1 / (rss / d2)
    use = F > stats.f.isf(0.001, d1, d2)
    q = Ym[:, use] / np.sqrt(rss[use] / d2)
    V, h = reml_ar1(q @ q.T / use.sum(), np.column_stack([X, K]))
    w, U = np.linalg.eigh(V)
    W = (U / np.sqrt(w)) @ U.T
    KX, KY = filt(W @ X), filt(W @ Ym)
    pX = np.linalg.pinv(KX)
    beta = pX @ KY
    rss = ((KY - KX @ beta) ** 2).sum(0)
    con = np.full((len(W_), len(mask)), np.nan, np.float32)
    con[:, mask] = W_ @ beta
    tval = con[0, mask] / np.sqrt(rss / d2 * (W_[0] @ (pX @ pX.T) @ W_[0]))
    return dict(zip(weights, con)), tval, mask, V[0, 1] / V[0, 0]


def timing_check(Y, orders, shifts=range(-12, 13, 2)):
    """Mean variance explained by the task regressors (all blocks, no motion terms), over every tenth voxel of the
    brain, for each order of tasks, and for each order with the regressors shifted in time (in volumes)."""
    m = np.flatnonzero((Y > 0.8 * np.array([v[v > v.mean() / 8].mean() for v in Y])[:, None]).all(0))[::10]
    K = dct_filter()
    Z = Y[:, m].astype(np.float64)
    Z = Z - Z.mean(0)
    Z = Z - K @ (K.T @ Z)
    out = {}
    for name, ev in orders.items():
        X = design(ev, np.zeros((NVOL, 0)))[0][:, :-1]
        for s in shifts:
            S = np.roll(X, s, axis=0)
            S = S - S.mean(0)
            q = np.linalg.qr(S - K @ (K.T @ S))[0]
            out[name, s] = ((q.T @ Z) ** 2).sum() / (Z ** 2).sum()
    return pd.Series(out)


# ---------------------------------------------------------------- second level (spm_est_smoothness, spm_P_RF)


def resels(mask3, fwhm):
    m = mask3.astype(int)
    P = m.sum()
    E = [(np.minimum(np.take(m, range(1, m.shape[a]), a), np.take(m, range(m.shape[a] - 1), a))) for a in range(3)]
    e = [k.sum() for k in E]

    def both(k, a):
        return np.minimum(np.take(k, range(1, k.shape[a]), a), np.take(k, range(k.shape[a] - 1), a))
    fxy, fxz, fyz = both(E[0], 1), both(E[0], 2), both(E[1], 2)
    c = both(fxy, 2).sum()
    fxy, fxz, fyz = fxy.sum(), fxz.sum(), fyz.sum()
    r = 1 / np.asarray(fwhm)
    return np.array([P - sum(e) + fxy + fxz + fyz - c,
                     r[0] * (e[0] - fxy - fxz + c) + r[1] * (e[1] - fxy - fyz + c) + r[2] * (e[2] - fxz - fyz + c),
                     r[0] * r[1] * (fxy - c) + r[0] * r[2] * (fxz - c) + r[1] * r[2] * (fyz - c),
                     r.prod() * c])


def ec_t(t, v):
    a = 4 * np.log(2)
    b = np.exp(special.gammaln((v + 1) / 2) - special.gammaln(v / 2))
    c = (1 + t ** 2 / v) ** ((1 - v) / 2)
    return np.array([stats.t.sf(t, v), a ** 0.5 / (2 * np.pi) * c, a / (2 * np.pi) ** 1.5 * c * b / (v / 2) ** 0.5 * t,
                     a ** 1.5 / (2 * np.pi) ** 2 * c * ((v - 1) * t ** 2 / v - 1)])


def group(cons, k_min=20, alpha=0.05):
    """One-sample t over subjects, FWE by random field theory (or Bonferroni where that is lower, as SPM8 does)."""
    from scipy.optimize import brentq
    mask = np.isfinite(cons).all(0)
    d = cons[:, mask]
    n, df = len(d), len(d) - 1
    sd = d.std(0, ddof=1)
    t = np.full(cons.shape[1], np.nan)
    t[mask] = d.mean(0) / (sd / np.sqrt(n))
    z = np.full(cons.shape, np.nan)
    z[:, mask] = (d - d.mean(0)) / sd
    z = z.reshape((n,) + SHAPE)
    G = [np.diff(z, axis=a + 1, append=np.nan) for a in range(3)]
    ok = np.isfinite(G[0]).all(0) & np.isfinite(G[1]).all(0) & np.isfinite(G[2]).all(0)
    g = np.stack([k[:, ok] for k in G])
    L = np.einsum("asv,bsv->vab", g, g) / df
    rimg = np.sqrt(np.clip(np.linalg.det(L), 0, None) / (4 * np.log(2)) ** 3).mean()
    rxyz = np.sqrt(np.einsum("vaa->va", L) / (4 * np.log(2))).mean(0)
    fwhm = 1 / (rimg ** (1 / 3) * rxyz / rxyz.prod() ** (1 / 3))
    R = resels(mask.reshape(SHAPE), fwhm)
    u_rf = brentq(lambda u: (R * ec_t(u, df)).sum() - alpha, 3, 30)
    u_bonf = stats.t.isf(alpha / mask.sum(), df)
    u = min(u_rf, u_bonf)
    lab, m = ndimage.label(np.nan_to_num(t).reshape(SHAPE) > u, structure=ndimage.generate_binary_structure(3, 2))
    lab = lab.ravel()                                                             # 18-neighbours, as spm_bwlabel
    rows = []
    for i in range(1, m + 1):
        v = np.flatnonzero(lab == i)
        p = v[np.argmax(t[v])]
        rows.append(dict(cluster=i, k=len(v), t=t[p], x=GRID_XYZ[p, 0], y=GRID_XYZ[p, 1], z=GRID_XYZ[p, 2]))
    tab = pd.DataFrame(rows, columns=["cluster", "k", "t", "x", "y", "z"])
    tab = tab[tab.k > k_min].sort_values("t", ascending=False).reset_index(drop=True)
    return dict(t=t, mask=mask, df=df, u=u, u_rf=u_rf, u_bonf=u_bonf, fwhm_mm=fwhm * 3, table=tab, label=lab)


def local_maxima(t, u):
    """Voxels above u that no neighbour exceeds, among 18 neighbours as in SPM8 (spm_max.m, src/spm_get_lm.c)."""
    v = np.where(np.isfinite(t), t, -np.inf).reshape(SHAPE)
    near = ndimage.generate_binary_structure(3, 2)
    return np.flatnonzero(((ndimage.maximum_filter(v, footprint=near) == v) & (v > u)).ravel())


def match(g, peaks=PEAKS, dist=RADIUS):
    """For each peak of Table 1, the suprathreshold cluster (more than 20 voxels) with a peak within `dist` mm: the
    cluster's own maximum, or any local maximum in it."""
    loc = local_maxima(g["t"], g["u"])
    size = g["table"].set_index("cluster").k
    rows = []
    for name, p in peaks.items():
        d = np.linalg.norm(GRID_XYZ - p, axis=1)
        near = [i for i in loc if d[i] <= dist and g["label"][i] in size.index]
        at = np.argmin(d)
        r = dict(region=name, t_at_table1=g["t"][at], max_t_within=np.nanmax(np.where(d <= dist, g["t"], np.nan)))
        if near:
            i = max(near, key=lambda j: g["t"][j])
            c = g["label"][i]
            r.update(found=True, peak_t=g["t"][i], xyz=tuple(int(a) for a in GRID_XYZ[i]), mm=d[i], k=int(size[c]),
                     cluster_max_within=bool(np.linalg.norm(
                         g["table"].set_index("cluster").loc[c, ["x", "y", "z"]].to_numpy(float) - p) <= dist))
        else:
            r.update(found=False)
        rows.append(r)
    return pd.DataFrame(rows).set_index("region")


# ---------------------------------------------------------------- pattern analysis


def sphere(center, radius=RADIUS):
    return np.flatnonzero(np.linalg.norm(GRID_XYZ - np.asarray(center), axis=1) <= radius + 1e-6)


def kept_voxels():
    """Voxels whose time series are kept: within 30 mm of a Table 1 peak, so that a sphere at any matched peak fits."""
    d = np.min([np.linalg.norm(GRID_XYZ - p, axis=1) for p in PEAKS.values()], axis=0)
    return np.flatnonzero(d <= 2 * RADIUS + 1e-6)


def hippocampi():
    """Left and right hippocampus masks (Harvard-Oxford, 25% threshold) on the 3 mm grid, by nearest neighbour."""
    raw = fetch(HOSPA)
    assert hashlib.md5(raw).hexdigest() == HOSPA_MD5
    img = nib.Nifti1Image.from_bytes(gzip.decompress(raw))
    names = pd.read_csv(io.BytesIO(fetch(HOSPA_NAMES)), sep="\t")
    a = np.linalg.inv(img.affine)
    lab = ndimage.map_coordinates(np.asarray(img.dataobj).astype(np.int16), a[:3, :3] @ GRID_XYZ.T + a[:3, 3:], order=0)
    out = {}
    for side in ("Left", "Right"):
        row = names[names.name.str.contains(side) & names.name.str.contains("Hippocampus")].iloc[0]
        out[side.lower() + " hippocampus"] = np.flatnonzero(lab == row["index"])
    return out


def center(P):
    """Remove each voxel's mean over the volumes given, then each volume's mean over voxels."""
    P = P - P.mean(0, keepdims=True)
    return P - P.mean(1, keepdims=True)


def rates_to_dprime(hits, n1, fas, n0):
    h = np.clip(hits, 0.5, n1 - 0.5) / n1                       # rates of 0 or 1 moved by half a count: standard choice
    f = np.clip(fas, 0.5, n0 - 0.5) / n0
    return stats.norm.ppf(h) - stats.norm.ppf(f)


def svm(K, y, C):
    from sklearn.svm import SVC
    m = SVC(kernel="precomputed", C=C, tol=1e-3, max_iter=1_000_000).fit(K, y)
    if m.fit_status_ != 0:
        raise RuntimeError("the SVM did not converge")
    return m


def no_solution(X, y):
    """With every block centered on its own mean, the training patterns of each class sum to zero. For any weights w
    and offset b the summed hinge loss is then at least n - sum(y (Xw + b)) = n (balanced classes), which w = 0 already
    gives, so w = 0 is the optimum at any cost and a hard margin does not exist. Returns the largest class sum, as a
    fraction of the largest summed absolute value: zero but for rounding when this holds."""
    return max(np.abs(X[y == k].sum(0)).max() / np.abs(X[y == k]).sum(0).max() for k in (0, 1))


CENTERINGS = {"block": "each block", "all": "all four blocks", "set": "training and testing set each"}
COSTS = {"C=1": 1.0, "hard": 1e6}
FOLDS = {"two": [((0, 0), (1, 1)), ((1, 1), (0, 0))],
         "four": [((i, j), (1 - i, 1 - j)) for i in (0, 1) for j in (0, 1)]}


def discriminate(D, I, centering, cost):
    """D, I: the two blocks (44 x voxels) of the distractor-condition and the independent vocabulary task. Returns, for
    both fold schemes, d' from pooled counts and d' averaged over folds, the accuracy, and for each fold the number of
    the 44 distractor-condition and of the 44 independent test volumes classified as the distractor condition."""
    D, I = [d.astype(np.float64) for d in D], [i.astype(np.float64) for i in I]
    y = np.r_[np.ones(44), np.zeros(44)]
    if centering == "block":                                     # w = 0: no information, d' = 0 (see no_solution)
        assert no_solution(np.vstack([center(D[0]), center(I[0])]), y) < 1e-6
        return {name: dict(pooled=0.0, mean=0.0, acc=0.5, counts=None) for name in FOLDS}
    if centering == "all":
        a = center(np.vstack(D + I))
        D, I = [a[:44], a[44:88]], [a[88:132], a[132:]]
    res, done = {}, {}
    for name, folds in FOLDS.items():
        H = F = 0
        ds = []
        for tr, te in folds:
            if (tr, te) not in done:
                A, B = np.vstack([D[tr[0]], I[tr[1]]]), np.vstack([D[te[0]], I[te[1]]])
                if centering == "set":
                    A, B = center(A), center(B)
                m = svm(A @ A.T, y, cost)
                pr = m.predict(B @ A.T)
                done[(tr, te)] = pr[:44].sum(), pr[44:].sum()
            h, f = done[(tr, te)]
            H, F = H + h, F + f
            ds.append(rates_to_dprime(h, 44, f, 44))
        n = 44 * len(folds)
        res[name] = dict(pooled=rates_to_dprime(H, n, F, n), mean=np.mean(ds), acc=(H + n - F) / (2 * n),
                         counts=[tuple(int(c) for c in done[f]) for f in folds])
    return res


ENC_MEANS = {"joint": "own, over the encoding blocks together", "block": "own, each block", "training": "training data's"}


def classify_encoding(D, I, E, centering, cost, train, mean):
    """Proportion of encoding volumes classified as the distractor-condition vocabulary task: blocks x volumes, averaged
    over the classifiers. E: encoding blocks (volumes x voxels). `train`: "all" four blocks, or the training "folds"
    (first blocks, second blocks). `mean`: the voxel means removed from the encoding volumes (ENC_MEANS): their own, over
    all the blocks of E together or over each block, or those of the training data. Centering the vocabulary volumes by
    block has no classifier (see no_solution) and is not accepted."""
    assert centering in ("all", "set") and mean in ENC_MEANS
    D, I = [d.astype(np.float64) for d in D], [i.astype(np.float64) for i in I]
    E = [e.astype(np.float64) for e in E]
    sets = [([0, 1], [0, 1])] if train == "all" else [([0], [0]), ([1], [1])]
    whole, joint = np.vstack(D + I).mean(0), np.vstack(E).mean(0)
    out = []
    for a, b in sets:
        X = [D[i] for i in a] + [I[i] for i in b]
        y = np.r_[np.ones(44 * len(a)), np.zeros(44 * len(b))]
        mu = whole if centering == "all" else np.vstack(X).mean(0)
        X = np.vstack(X) - mu
        X = X - X.mean(1, keepdims=True)
        m = svm(X @ X.T, y, cost)
        p = []
        for e in E:
            z = e - {"joint": joint, "block": e.mean(0), "training": mu}[mean]
            z = z - z.mean(1, keepdims=True)
            p.append(m.predict(z @ X.T))
        out.append(p)
    return np.mean(out, axis=0)


def detrend(Y):
    """Y (volumes x voxels) less a straight line per voxel over the run, the mean kept. A variant: the paper describes no
    such step. SPM8's 128 s high-pass is not used here, as it leaves the 120 s blocks close to centered on their own
    means, where the SVM has no solution to converge to (see no_solution)."""
    Y = Y.astype(np.float64)
    x = np.linspace(-1, 1, NVOL)[:, None]
    return Y - x @ (x.T @ (Y - Y.mean(0))) / (x ** 2).sum()


def signed_rank(x, mu=0.0):
    """One-tailed Wilcoxon signed-rank test of x > mu, with the normal approximation (MATLAB's signrank gives the Z)."""
    d = np.asarray(x, float) - mu
    d = d[d != 0]
    if len(d) == 0:
        return 0.0, 0.5
    r = stats.rankdata(np.abs(d))
    n = len(d)
    ties = np.unique(r, return_counts=True)[1]
    s = np.sqrt((n * (n + 1) * (2 * n + 1) - (ties ** 3 - ties).sum() / 2) / 24)
    z = (r[d > 0].sum() - n * (n + 1) / 4) / s
    return z, stats.norm.sf(z)


def pattern_readings(job):
    """Every reading of both pattern analyses for one recording. `rois`: {name: grid voxels}. Returns
    `disc`: rows (roi, centering, cost, folds, how d' is taken, d');
    `counts`: per roi, for each of the two folds of the adopted reading, the distractor-condition and the independent
    test volumes (of 44 each) classified as the distractor condition;
    `pairs`: d' of each of the four pairings of training blocks (centering over all blocks, C = 1);
    `enc`: {(roi, centering, cost, training set, encoding mean, volumes dropped, encoding blocks): blocks x volumes}, the
    two blocks of the distractor-task condition first, then, with 3 blocks, that of the immediate-recall condition;
    `late`: the same for centering over all 48 volumes of the two blocks, the first 4 dropped only afterwards;
    `copy`: {(roi, encoding mean): proportion} when the distractor-condition vocabulary blocks themselves are given in
    place of the encoding blocks, which shows what each way of centering can detect;
    `flat`: {roi: (d', blocks x volumes)} for the adopted readings after `detrend`;
    `control`: d' for the encoding against the vocabulary blocks of the distractor-task condition, same classifier."""
    series, voxels, ev, rois = job
    disc, counts, pairs, enc, late, copy, flat, control = [], {}, {}, {}, {}, {}, {}, {}
    for roi, ix in rois.items():
        Y = series[:, np.searchsorted(voxels, ix)]
        Y = Y[:, np.isfinite(Y).all(0)]

        def blocks(condition, drop, Y=Y):
            return [Y[v[drop:]] for v in block_volumes(ev, condition)]
        D, I = blocks("vocabulary distractor", 4), blocks("vocabulary independent", 4)
        E = blocks("encoding distractor", 0) + blocks("encoding immediate", 0)
        for cen in CENTERINGS:
            for cost, C in COSTS.items():
                r = discriminate(D, I, cen, C)
                disc += [(roi, cen, cost, f, how, r[f][how]) for f in FOLDS for how in ("pooled", "mean")]
                if cen == "all" and cost == "C=1":
                    counts[roi] = r["two"]["counts"]
                if cen != "block":
                    for train in ("all", "folds"):
                        for mean in ENC_MEANS:
                            for drop in (4, 0):               # dropped before centering, as for the vocabulary blocks
                                for n in (2, 3):
                                    enc[roi, cen, cost, train, mean, drop, n] = classify_encoding(
                                        D, I, [e[drop:] for e in E[:n]], cen, C, train, mean)
        for mean in ENC_MEANS:
            late[roi, mean] = classify_encoding(D, I, E[:2], "all", 1.0, "all", mean)[:, 4:]
            copy[roi, mean] = classify_encoding(D, I, D, "all", 1.0, "all", mean).mean()
        Z = detrend(Y)
        d, i = blocks("vocabulary distractor", 4, Z), blocks("vocabulary independent", 4, Z)
        flat[roi] = (discriminate(d, i, "all", 1.0)["two"]["pooled"],
                     classify_encoding(d, i, blocks("encoding distractor", 4, Z), "all", 1.0, "all", "joint"))
        a = center(np.vstack(D + I).astype(np.float64))
        d, i = [a[:44], a[44:88]], [a[88:132], a[132:]]
        y = np.r_[np.ones(44), np.zeros(44)]
        for (g, h) in [(0, 0), (1, 1), (0, 1), (1, 0)]:
            A, B = np.vstack([d[g], i[h]]), np.vstack([d[1 - g], i[1 - h]])
            pr = svm(A @ A.T, y, 1.0).predict(B @ A.T)
            pairs[roi, g, h] = rates_to_dprime(pr[:44].sum(), 44, pr[44:].sum(), 44)
        control[roi] = discriminate([e[4:] for e in E[:2]], D, "all", 1.0)["two"]["pooled"]
    return dict(disc=disc, counts=counts, pairs=pairs, enc=enc, late=late, copy=copy, flat=flat, control=control)


# ---------------------------------------------------------------- one subject

_ENC = {"encoding distractor": 0.5, "encoding immediate": 0.5}
CONTRASTS = {"encoding > baseline": _ENC,                        # the paper's; the others are shown for comparison
             "encoding > vocabulary": {**_ENC, "vocabulary distractor": -0.5, "vocabulary independent": -0.5},
             "encoding > probe": {**_ENC, "probe distractor": -0.5, "probe immediate": -0.5}}


def process(job):
    """Everything needed from one recording: contrast maps for both readings of the design, and the unsmoothed
    normalized time series of the kept voxels and the hippocampi. `events`: the block tables to model; `orders`: the two
    task orders, for the timing check."""
    sub, bold, t1, events, orders, voxels, template, template_affine = job
    t0 = time.time()
    img = read_nifti(bold)
    data, aff = np.asarray(img.dataobj), img.affine
    del img
    anat = read_nifti(t1)
    mats, par = realign(data, aff)
    t1_ = time.time()
    first = np.array([ndimage.affine_transform(data[..., v].astype(np.float32), *_inv_vox(aff, mats[v]), order=1)
                      for v in range(0, NVOL, 8)]).mean(0)
    points, anat_mni, corr, affine_only = normalize(first, aff, np.asarray(anat.dataobj, dtype=np.float32), anat.affine,
                                                    template, template_affine)
    t2 = time.time()
    Y = smooth(resample(data, aff, mats, affine_only))
    X, names = design(events["own"], par)
    con_affine = first_level(Y, X, names, {k: CONTRASTS[k] for k in ["encoding > baseline"]})[0]["encoding > baseline"]
    del Y
    Y = resample(data, aff, mats, points)
    del data
    series = Y[:, voxels].copy()
    mean_mni = Y.mean(0).reshape(SHAPE)
    Y = smooth(Y)
    out = dict(sub=sub, motion=par, series=series, anat=anat_mni.astype(np.float32), epi=mean_mni, corr=corr, con_affine=con_affine)
    out["timing"] = timing_check(Y, orders)
    for label, ev in events.items():
        for screens in (True, False):
            X, names = design(ev, par, screens)
            con, tv, mask, rho = first_level(Y, X, names, CONTRASTS)
            out[label, screens] = dict(con=con, max_t=float(tv.max()), rho=rho, n=int(mask.sum()))
    out["seconds"] = (round(t1_ - t0), round(t2 - t1_), round(time.time() - t2))
    return out


def _inv_vox(aff, M):
    T = np.linalg.inv(aff) @ M @ aff
    return T[:3, :3], T[:3, 3]
