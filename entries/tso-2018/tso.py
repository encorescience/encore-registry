"""Loading and analysis for Tso et al. (2018) on OpenNeuro ds001339, snapshot 00003.

Every file is read into memory from the address OpenNeuro gives for this snapshot. Parameters come from the
criteria of claims/tso-2018.yaml (M1 to M6 in its opening comment), which cite the paper, unless a comment
here says "standard choice" (SPM's default, for a detail the paper leaves out) or "assumption".
Registration is in prep.py.
"""
import gzip
import io
import time

import nibabel as nib
import numpy as np
import pandas as pd
import requests
import scipy.sparse as sp
from scipy import integrate, ndimage as ndi, optimize, special, stats

import prep as P

DATASET, SNAPSHOT = "ds001339", "00003"
DOI = "10.18112/openneuro.ds001339.v00003"
SUBJECTS = list(range(1, 15))
UNIQUE = [s for s in SUBJECTS if s != 4]               # sub-04's images are copies of sub-14's (finding)
TR = 2.0
NS_DATA = "209c33cd009d0b069398a802198b41b9c488b9b7"     # neurosynth/neurosynth-data
NS_CODE = "c1a1571b7caea957938547a5bfe6565bbcc6b741"     # neurosynth/neurosynth
RAW = "https://raw.githubusercontent.com/neurosynth"
TEMPLATE = f"{RAW}/neurosynth/{NS_CODE}/neurosynth/resources/MNI152_T1_2mm_brain.nii.gz"


# ---- files -----------------------------------------------------------------------------------------------------
def fetch(url, tries=5, span=None):
    """A file's bytes, or only those from span[0] up to span[1]."""
    head = {"Range": f"bytes={span[0]}-{span[1] - 1}"} if span else None
    for i in range(tries):
        try:
            r = requests.get(url, headers=head, timeout=180)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if i == tries - 1:
                raise
            time.sleep(3 * (i + 1))


def snapshot(tag=SNAPSHOT):
    """The snapshot's files by name, with their sizes, checksums (id) and pinned addresses."""
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size id urls } } }' % (DATASET, tag)
    for i in range(5):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
        if r.ok and r.json().get("data"):
            return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}
        time.sleep(3 * (i + 1))
    raise RuntimeError("OpenNeuro did not list the snapshot")


def image(files, name):
    im = nib.Nifti1Image.from_bytes(fetch(files[name]["urls"][0]))
    return np.asarray(im.dataobj), im.affine


def bold_name(s, r):
    return f"sub-{s:02d}/func/sub-{s:02d}_task-iaps_run-{r:02d}_bold.nii"


def events(files, s, r):
    """One run's images, with the condition from the folder in `image` (S.. social, NS.. non-social)."""
    e = pd.read_csv(io.BytesIO(fetch(files[f"sub-{s:02d}/func/sub-{s:02d}_task-iaps_run-{r:02d}_events.tsv"]["urls"][0])), sep="\t")
    part = e.image.astype(str).str.split("\\")
    e["folder"] = part.str[0].where(~e.image.astype(str).str.startswith("Blank"), "Blank")
    e["picture"] = part.str[-1].str.replace(".bmp", "", regex=False)
    e["condition"] = e.folder.map(lambda f: "blank" if f == "Blank" else ("nonsocial" if f.startswith("NS") else "social"))
    return e


def blocks(e):
    """Runs of images of one folder: condition, onset, duration."""
    b = (e.folder != e.folder.shift()).cumsum()
    g = e.assign(end=e.onset + e.duration).groupby(b)
    out = g.agg(folder=("folder", "first"), condition=("condition", "first"), onset=("onset", "first"), end=("end", "last"), n=("onset", "size"))
    out["duration"] = out.end - out.onset
    return out[out.condition != "blank"].reset_index(drop=True)


# ---- the grid --------------------------------------------------------------------------------------------------
# 3 mm voxels (the paper). The bounding box is SPM's default for Normalise, x -78:78, y -112:76, z -50:85;
# the peaks of the paper's Table 2 lie on this grid and not on FSL's 3 mm grid (checked in the notebook).
GRID = np.array([[3., 0, 0, -78], [0, 3, 0, -112], [0, 0, 3, -50], [0, 0, 0, 1]])
SHAPE = (53, 63, 46)
GRID_MM = P.apply(GRID, np.indices(SHAPE).reshape(3, -1).astype(float))


def template():
    im = nib.Nifti1Image.from_bytes(gzip.decompress(fetch(TEMPLATE)))
    return im.get_fdata().astype(np.float32), im.affine


# ---- first level -----------------------------------------------------------------------------------------------
def hrf(dt):
    """SPM's canonical response: gamma densities of shape 6 and 16 (peaks at 5 and 15 s), ratio 6, 32 s long, unit sum."""
    t = np.arange(0, 32 + dt / 2, dt)
    h = stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6
    return h / h.sum()


def regressor(onset, duration, n, shift=0.0, bins=16):
    """Boxcar convolved with the response, sampled at the middle of each TR, the slice timing reference."""
    dt = TR / bins
    box = np.zeros(n * bins + 1)
    for o, d in zip(np.asarray(onset) + shift, duration):
        a, b = int(round(o / dt)), int(round((o + d) / dt))
        box[max(a, 0):max(b, 0)] = 1
    return np.convolve(box, hrf(dt))[:n * bins][bins // 2::bins]


def motion24(q):
    """Six realignment parameters, their first derivatives, and the squares of both (M2)."""
    d = np.vstack([np.zeros(6), np.diff(q, axis=0)])
    x = np.hstack([q, d, q ** 2, d ** 2])
    x = x - x.mean(0)
    return x / x.std(0)


def highpass(n, cutoff=128.0):
    k = int(np.floor(2 * n * TR / cutoff + 1))
    return P.dct(n, k)[:, 1:]


def design(e, q, shift=0.0, motion=True):
    b, n = blocks(e), len(q)
    X = [regressor(b.onset[b.condition == c], b.duration[b.condition == c], n, shift) for c in ("social", "nonsocial")]
    return np.column_stack(X + ([motion24(q)] if motion else []) + [highpass(n), np.ones(n)])


def ar1(Y, X):
    """Lag one correlation of the errors, one value for the run, by REML on the pooled covariance of the
    voxels (standard choice: SPM12's default is a pooled AR(1) model)."""
    n = len(Y)
    r = Y - X @ (np.linalg.pinv(X) @ Y)
    S = (Y / r.std(0)) @ (Y / r.std(0)).T / Y.shape[1]
    lag = np.abs(np.subtract.outer(np.arange(n), np.arange(n)))

    def cost(a):
        iV = np.linalg.inv(a ** lag)
        XV = X.T @ iV
        K = np.linalg.inv(XV @ X)
        R = iV - XV.T @ K @ XV
        return (n - X.shape[1]) * np.log(np.trace(R @ S)) - np.linalg.slogdet(iV)[1] - np.linalg.slogdet(K)[1]
    a = optimize.minimize_scalar(cost, bounds=(0.0, 0.95), method="bounded", options=dict(xatol=1e-3)).x
    return a, np.linalg.cholesky(np.linalg.inv(a ** lag)).T


def spm_global(v):
    return v[v > v.mean() / 8].mean()


FLIP = np.diag([-1.0, 1, 1, 1])


def anatomy(files, s, T, AT):
    """Overlay and high resolution T1 of a subject, and the normalizations (template mm to T1 mm): the affine
    (M) and its cosine warps (C), and a variant of the affine with FLIRT's default cost (R)."""
    hi, Ah = image(files, f"sub-{s:02d}/anat/sub-{s:02d}_acq-highres_T1w.nii")
    ov, Ao = image(files, f"sub-{s:02d}/anat/sub-{s:02d}_T1w.nii")
    out = dict(hi=hi, Ah=Ah, ov=ov, Ao=Ao)
    out["M"] = P.affine_fit(T, AT, hi, Ah, np.eye(4))
    out["C"] = P.warp_fit(T, AT, hi, Ah, out["M"])
    out["R"] = P.affine_cr(T, AT, hi, Ah, out["M"])
    out["ov2hi"], _ = P.coreg(ov, Ao, hi, Ah)
    return out


def subject(files, s, runs, T, AT, limit_mm=3.0, limit_deg=2.0):
    """Preprocess and model one subject. Returns condition images and masks on the 3 mm grid under each
    normalization, motion, and the checks of orientation, timing, normalization and coverage."""
    an = anatomy(files, s, T, AT)
    out = dict(subject=s, motion={}, step={}, rho={}, nmi={}, shift={}, con={}, strict={}, runs=[], t1={}, fov={}, signal={})
    pts = {"affine": P.apply(an["M"], GRID_MM), "spm": P.apply(an["M"], P.warp_points(GRID_MM, AT, T.shape, an["C"])),
           "affine_cr": P.apply(an["R"], GRID_MM)}
    for name, y in pts.items():                           # the T1 on the 3 mm grid, for the checks of the fit
        out["t1"][name] = P.sample(P.smooth(an["hi"], 3, P.voxsize(an["Ah"])), an["Ah"], y)
    # fit of the subject's own left-right asymmetry to the template's
    x = P.apply(AT, np.indices(T.shape).reshape(3, -1).astype(float))
    v = P.smooth(P.sample(an["hi"], an["Ah"], P.apply(an["M"], x)).reshape(T.shape), 6, (2, 2, 2))
    out["asym"] = (v - v[::-1]).astype(np.float32)
    first, beta, ok = None, {}, {}
    for r in runs:
        d, Af = image(files, bold_name(s, r))
        A = FLIP @ P.centred(Af, d.shape)                # left and right as in the T1 (finding func-left-right)
        d = P.slice_time(d)
        n = d.shape[3]
        rel = P.Realigner(d[..., 9], A)                  # 10th volume (M1)
        Ms, M = [], None
        for i in range(n):
            M = rel.fit(d[..., i], M)
            Ms.append(M)
        q = np.array([P.params(m) for m in Ms])
        out["motion"][r] = (np.abs(q[:, :3]).max(), np.degrees(np.abs(q[:, 3:]).max()))
        dq = np.abs(np.diff(q, axis=0))
        out["step"][r] = (dq[:, :3].max(), np.degrees(dq[:, 3:].max()))
        if first is None:
            first = rel
            to_func, nm = P.coreg(an["ov"], an["Ao"], d[..., 9], A)
            _, nm_header = P.coreg(an["ov"], an["Ao"], d[..., 9], P.centred(Af, d.shape))
            out["nmi"] = dict(mirrored=nm, header=nm_header, params=P.params(to_func))
            link = to_func @ np.linalg.inv(an["ov2hi"])
            between = np.eye(4)
        else:
            between = rel.fit(first_ref)                  # this run's reference to the first run's
        if r == runs[0]:
            first_ref = d[..., 9].copy()
        if out["motion"][r][0] > limit_mm or out["motion"][r][1] > limit_deg:
            continue
        out["runs"].append(r)
        e = events(files, s, r)
        X = design(e, q)
        for name, y in pts.items():
            y0 = P.apply(np.linalg.inv(between) @ link, y)
            iA = np.linalg.inv(A)
            Y = np.empty((n, y.shape[1]), np.float32)
            inside = np.ones(y.shape[1], bool)
            for i in range(n):
                c = P.apply(iA @ Ms[i], y0)
                inside &= ((c >= 0) & (c <= np.array(d.shape[:3])[:, None] - 1)).all(0)
                w = ndi.map_coordinates(d[..., i], c, order=1, mode="nearest", output=np.float32)
                Y[i] = P.smooth(w.reshape(SHAPE), 6.0, (3, 3, 3), "nearest").ravel()
            g = np.array([spm_global(v) for v in Y])
            m = inside & (Y > 0.8 * g[:, None]).all(0)    # SPM12's default masking threshold (standard choice)
            loose = inside & (Y > 0.2 * g[:, None]).all(0)  # kept for a variant only: a lower threshold
            Z = Y.astype(float) * 100 / g.mean()          # session grand mean scaling, SPM12's default
            rho, W = ar1(Z[:, m], X)
            full = np.full((2, y.shape[1]), np.nan, np.float32)
            full[:, loose] = (np.linalg.pinv(W @ X) @ (W @ Z[:, loose]))[:2]
            out["strict"][name] = out["strict"].get(name, True) & m
            # coverage: inside the field of view in every volume, and the lowest smoothed signal over the
            # volumes as a share of the global mean (a voxel is in the mask when this is above 0.8)
            out["fov"][name] = out["fov"].get(name, True) & inside
            out["signal"][name] = np.minimum(out["signal"].get(name, np.inf), (Y / g[:, None]).min(0))
            beta.setdefault(name, []).append(full)
            out["rho"][r, name] = rho
            if name == "spm":
                # timing: variance explained by the task when the events are shifted, over the voxels
                N = np.column_stack([highpass(n), np.ones(n)])
                Zr = Z[:, m] - N @ (np.linalg.pinv(N) @ Z[:, m])
                sc = {}
                for h in range(-10, 11, 2):
                    b_ = blocks(e)
                    t = regressor(b_.onset, b_.duration, n, h); t = t - N @ (np.linalg.pinv(N) @ t)
                    c = (t @ Zr) / np.sqrt((t @ t) * (Zr ** 2).sum(0))
                    sc[h] = np.sort(c)[-500:].mean()
                out["shift"][r] = sc
        del d
    for name in beta:
        out["con"][name] = np.mean(beta[name], 0)          # equal weight per run; missing where any run is masked
    return out


def condition_images(results, subjects, reading, strict=True):
    """(subjects, condition, voxel) estimates, social first; missing outside each subject's analysis mask."""
    con = np.stack([results[s]["con"][reading] for s in subjects]).astype(float)
    if strict:
        con[~np.stack([results[s]["strict"][reading] for s in subjects])[:, None].repeat(2, 1)] = np.nan
    return con


# ---- second level ----------------------------------------------------------------------------------------------
def ec_density(t, v):
    a = 4 * np.log(2); b = np.exp(special.gammaln((v + 1) / 2) - special.gammaln(v / 2)); c = (1 + t ** 2 / v) ** ((1 - v) / 2)
    return np.array([stats.t.sf(t, v), a ** .5 / (2 * np.pi) * c, a / (2 * np.pi) ** 1.5 * c * b / (v / 2) ** .5 * t,
                     a ** 1.5 / (2 * np.pi) ** 2 * c * ((v - 1) * t ** 2 / v - 1)])


def resels(mask, fwhm):
    """Resel counts of a volume (Worsley et al. 1996), as spm_resels_vol."""
    m = mask.astype(int)
    e = [m[1:] * m[:-1], m[:, 1:] * m[:, :-1], m[:, :, 1:] * m[:, :, :-1]]
    fxy = e[0][:, 1:] * e[0][:, :-1]; fxz = e[0][:, :, 1:] * e[0][:, :, :-1]; fyz = e[1][:, :, 1:] * e[1][:, :, :-1]
    c = fxy[:, :, 1:] * fxy[:, :, :-1]
    p, (ex, ey, ez), xy, xz, yz, c = m.sum(), [i.sum() for i in e], fxy.sum(), fxz.sum(), fyz.sum(), c.sum()
    rx, ry, rz = 1 / np.asarray(fwhm)
    return np.array([p - (ex + ey + ez) + (xy + xz + yz) - c,
                     (ex - xy - xz + c) * rx + (ey - xy - yz + c) * ry + (ez - xz - yz + c) * rz,
                     (xy - c) * rx * ry + (xz - c) * rx * rz + (yz - c) * ry * rz, c * rx * ry * rz])


def group(con, p_voxel=0.005, q=0.05, sign=1):
    """One-sample t test of (subjects, voxels) contrasts; clusters (18 neighbours, SPM's default) at
    p < .005 and their FDR-corrected p from random field theory, as spm_uc_clusterFDR (Chumbley 2010)."""
    con = np.asarray(con, float) * sign
    n, df = len(con), len(con) - 1
    mask = np.isfinite(con).all(0)
    y = con[:, mask]; mean = y.mean(0); r = y - mean
    ms = (r ** 2).sum(0) / df
    t = np.zeros(mask.size); t[mask] = mean / np.sqrt(ms / n)
    z = np.zeros(mask.size); z[mask] = np.sign(t[mask]) * -stats.norm.ppf(np.maximum(stats.t.sf(np.abs(t[mask]), df), 1e-300))
    M = mask.reshape(SHAPE)
    R = np.zeros((n,) + SHAPE); R[:, M] = r / np.sqrt(ms)
    core = M.copy()
    for a in range(3):
        core &= np.roll(M, -1, a) & (np.indices(SHAPE)[a] < SHAPE[a] - 1)
    D = np.stack([(np.roll(R, -1, a + 1) - R)[:, core] for a in range(3)])       # 3, n, voxels
    L = np.einsum("inv,jnv->vij", D, D) / df
    rpv = np.sqrt(np.maximum(np.linalg.det(L), 0) / (4 * np.log(2)) ** 3)          # resels per voxel
    ax = np.sqrt(np.stack([L[:, i, i] for i in range(3)]) / (4 * np.log(2))).mean(1)
    fwhm = 1 / (ax * (rpv.mean() / np.prod(ax)) ** (1 / 3))
    RES = resels(M, fwhm)
    u = stats.t.isf(p_voxel, df)
    lab, k = ndi.label((t > u).reshape(SHAPE), ndi.generate_binary_structure(3, 2))
    size = np.bincount(lab.ravel(), minlength=k + 1)[1:]
    G = np.sqrt(np.pi) / special.gamma(np.arange(1, 5) / 2)
    ec = np.maximum(ec_density(u, df), np.finfo(float).eps)
    PP = np.eye(4) * 0
    for i in range(4):
        for j in range(i, 4):
            PP[i, j] = (ec * G)[j - i]
    EM = RES / G * PP[0]
    Ek = PP[0, 0] * RES[3] / EM[3]
    pk = np.exp(-(special.gamma(2.5) / Ek) ** (2 / 3) * (size / np.prod(fwhm)) ** (2 / 3))
    o = np.argsort(pk); pf = np.empty(k)
    pf[o] = np.minimum.accumulate((pk[o] * k / np.arange(1, k + 1))[::-1])[::-1] if k else []
    rows = []
    for i in range(k):
        w = np.flatnonzero(lab.ravel() == i + 1); j = w[np.argmax(z[w])]
        rows.append(dict(label=i + 1, size=size[i], p=pk[i], p_fdr=pf[i], peak_z=z[j], x=GRID_MM[0, j], y=GRID_MM[1, j], z=GRID_MM[2, j]))
    tab = pd.DataFrame(rows, columns=["label", "size", "p", "p_fdr", "peak_z", "x", "y", "z"]).sort_values("p").reset_index(drop=True)
    keep = np.isin(lab, tab.label[tab.p_fdr < q])
    return dict(t=t, z=z, mask=mask, lab=lab, sig=keep.ravel() & (lab.ravel() > 0), table=tab, fwhm=fwhm * 3, resels=RES, u=u, df=df)


def near(xyz, mm):
    """Voxels of the 3 mm grid within mm of a point (the point's own voxel included)."""
    return ((GRID_MM - np.asarray(xyz, float)[:, None]) ** 2).sum(0) <= mm ** 2 + 1e-6


# ---- NeuroSynth ------------------------------------------------------------------------------------------------
def neurosynth(version=6, term="social", q=0.01, talairach=True, radius=6):
    """The reverse inference map of a term, computed from a release of the NeuroSynth database as the
    NeuroSynth code (analysis/meta.py, defaults) does: studies whose abstract has the term (frequency at
    least 0.001) against the others, foci as 6 mm spheres, Talairach foci moved to MNI space (Lancaster),
    a chi-squared test per voxel, two-tailed z, FDR 0.01."""
    b = f"{RAW}/neurosynth-data/{NS_DATA}/data-neurosynth_version-{version}"
    voc = fetch(b + "_vocab-terms_vocabulary.txt").decode().split("\n")
    X = sp.load_npz(io.BytesIO(fetch(b + "_vocab-terms_source-abstract_type-tfidf_features.npz"))).tocsc()
    meta = pd.read_csv(io.BytesIO(gzip.decompress(fetch(b + "_metadata.tsv.gz"))), sep="\t")
    foci = pd.read_csv(io.BytesIO(gzip.decompress(fetch(b + "_coordinates.tsv.gz"))), sep="\t")
    has = X[:, voc.index(term)].toarray().ravel() >= 0.001
    T, A = template()
    M = T > 0
    xyz = foci[["x", "y", "z"]].to_numpy(float)
    if talairach:
        L = np.array([[.9254, .0024, -.0118, -1.0207], [-.0048, .9316, -.0871, -1.7667], [.0152, .0883, .8924, 4.0926], [0, 0, 0, 1]])
        tal = (foci["id"].map(meta.set_index("id").space) == "TAL").to_numpy()
        xyz[tal] = P.apply(np.linalg.inv(L), xyz[tal].T).T
    study = foci["id"].map(pd.Series(range(len(meta)), index=meta.id)).to_numpy()
    ijk = np.round(P.apply(np.linalg.inv(A), xyz.T).T).astype(int)
    k = int(radius // 2)
    g = np.stack(np.meshgrid(*[np.arange(-k, k + 1)] * 3, indexing="ij")).reshape(3, -1).T
    g = g[4 * (g ** 2).sum(1) <= radius ** 2]
    a, c = np.zeros(M.size), np.zeros(M.size)
    order = np.argsort(study, kind="stable"); study, ijk = study[order], ijk[order]
    for part in np.array_split(np.unique(study), 20):       # one twentieth of the studies at a time
        i, j = np.searchsorted(study, [part[0], part[-1] + 1])
        v = (ijk[i:j, None] + g[None]).reshape(-1, 3); s = np.repeat(study[i:j], len(g))
        ok = ((v >= 0) & (v < M.shape)).all(1)
        u = np.unique(s[ok].astype(np.int64) * M.size + np.ravel_multi_index(v[ok].T, M.shape))
        h = has[u // M.size]
        a += np.bincount(u[h] % M.size, minlength=M.size); c += np.bincount(u[~h] % M.size, minlength=M.size)
    a, c = a[M.ravel()], c[M.ravel()]
    n1, n0 = has.sum(), (~has).sum(); act = a + c
    with np.errstate(all="ignore"):
        chi = np.where(act > 0, (n1 + n0) * (a * (n0 - c) - c * (n1 - a)) ** 2 / (n1 * n0 * act * (n1 + n0 - act)), 2.0)
    p = np.maximum(special.chdtrc(1, chi), 1e-240)            # voxels without foci get the code's chi-squared of 2
    o = np.sort(p); cut = o[np.flatnonzero(o <= np.arange(1, len(o) + 1) * q / len(o)).max()]
    z = -stats.norm.ppf(p / 2) * np.sign(a / n1 - c / n0)
    z[(p > cut) | (act == 0)] = 0
    Z = np.zeros(M.shape); Z[M] = z
    return dict(z=Z, affine=A, n=int(n1), total=len(has), p_cut=cut)


TABLE1 = {  # the paper's Table 1: peak z, voxels at 3 mm, centre of mass
    "dmPFC": (9.25, 494, (-1.6, 54.2, 27.6)), "vmPFC": (7.04, 193, (1.9, 47.2, -14.9)), "R OTJ": (7.26, 288, (52.3, -51.0, 12.5)),
    "L OTJ": (6.91, 177, (-52.8, -60.0, 18.6)), "PCC": (9.25, 165, (-0.7, -55.5, 34.0)), "R TempP": (7.24, 209, (52.0, 3.4, -27.4)),
    "L TempP": (6.50, 195, (-45.5, 13.1, -23.6)), "R IFG": (8.13, 107, (49.8, 28.7, -2.1)), "R Amyg": (7.82, 103, (19.9, -2.0, -18.8)),
    "L Amyg": (6.82, 74, (-20.8, -4.7, -18.0)), "R Fusi": (6.11, 69, (43.2, -44.5, -21.4))}


def downsample(vol, A, how):
    """A 2 mm volume on the 3 mm grid. Every other coordinate of that grid falls halfway between two 2 mm
    voxels, so nearest neighbour has two forms: the lower or the higher voxel index at a tie."""
    c = P.apply(np.linalg.inv(A), GRID_MM)
    if how == "linear":
        return ndi.map_coordinates(vol, c, order=1)
    i = np.ceil(c - 0.5 - 1e-6) if how == "nearest, ties down" else np.floor(c + 0.5 + 1e-6)
    i = i.astype(int)
    ok = ((i >= 0) & (i < np.array(vol.shape)[:, None])).all(0)
    out = np.zeros(c.shape[1]); out[ok] = vol[tuple(i[:, ok])]
    return out


# ---- ROI values and Bayes factors ------------------------------------------------------------------------------
def eigenvariate(Y):
    """First eigenvariate of images x voxels, with spm_regions' sign and scale."""
    u, s, vt = np.linalg.svd(Y, full_matrices=False)
    d = np.sign(vt[0].sum())
    return u[:, 0] * d * s[0] / np.sqrt(Y.shape[1])


def anova_bf(social, non, r_fixed=0.5, r_random=1.0):
    """Bayes factor of y = mean + condition + subject against y = mean + subject, for one value per subject
    and condition: the model and default prior scales of anovaBF (Rouder et al. 2012), g-priors with inverse
    chi-squared mixing, integrated numerically where the R package samples."""
    y = np.stack([social, non], 1); n = len(y); N = 2 * n
    gm = y.mean()
    ss_s = 2 * ((y.mean(1) - gm) ** 2).sum()                     # subjects, n - 1 degrees of freedom
    ss_c = n * ((y.mean(0) - gm) ** 2).sum()                     # condition, 1
    ss_e = ((y - gm) ** 2).sum() - ss_s - ss_c                   # residual, n - 1
    tot = ss_s + ss_c + ss_e

    def like(gc, gs):
        a, b = 1 + 2 * gs, 1 + n * gc                             # variance of the subject and condition contrasts
        q = (ss_s / a + ss_c / b + ss_e) / tot
        return -0.5 * (n - 1) * np.log(a) - 0.5 * np.log(b) - 0.5 * (N - 1) * np.log(q)

    def prior(lg, r):                                             # density of log g, g ~ inverse gamma(1/2, r^2/2)
        g = np.exp(lg)
        return 0.5 * np.log(r ** 2 / 2) - special.gammaln(0.5) - 0.5 * lg - r ** 2 / (2 * g)
    lc, ls = np.linspace(-12, 25, 1500), np.linspace(-12, 25, 1500)
    f = like(np.exp(lc)[:, None], np.exp(ls)[None]) + prior(lc, r_fixed)[:, None] + prior(ls, r_random)[None]
    h = like(0.0, np.exp(ls)) + prior(ls, r_random)
    top = f.max(); num = np.log(integrate.trapezoid(integrate.trapezoid(np.exp(f - top), ls, axis=1), lc)) + top
    t2 = h.max(); den = np.log(integrate.trapezoid(np.exp(h - t2), ls)) + t2
    return float(np.exp(num - den))
