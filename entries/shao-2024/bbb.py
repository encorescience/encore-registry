"""Loading, normalization and measures for OPENNEURO:ds005529 (Shao et al. 2024, doi:10.7554/elife.96155).

Where the choices come from. "M1" to "M6" are the method blocks at the head of claims/shao-2024.yaml, which
cite the paper.

- Normalization (M1; Methods, "Image preprocessing"). The maps are normalized to MNI space at 2 mm through
  the T1w image. The paper used SPM12, which needs MATLAB and cannot be installed in
  a locked Python environment. ANTs does it here, driven by SPM12's own tissue priors (TPM.nii), so
  that the target space is SPM12's. Tissue classes come from a Gaussian mixture with the warped priors, the
  model of SPM12's segmentation.
  This substitution is a deviation.
- Interpolation (standard choice). Linear, normalized by the interpolated brain mask, so that the zeros
  outside the slices do not enter the values. A voxel with under half of its weight in the mask is missing.
- Coregistration. The headers of the maps already place them on the T1w image (checked in the notebook's
  sanity cell), so this step of M1 is not repeated. M0 is not needed.
- The T1w images are skull-stripped, many with part of the neck left. The target is therefore a brain
  made from the priors, and a fourth class takes what is left outside the brain.
- Arithmetic (standard choice). OpenBLAS and numpy pick other routines on other processors. The last digits then
  differ, and the searches inside the registration turn that into small differences in the maps. The
  routines are fixed below, before numpy is loaded, so that runs on different machines agree (`under_core` shows it).
"""
import os

for _v in ("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["OPENBLAS_CORETYPE"] = os.environ.get("BBB_CORETYPE", "Haswell")
os.environ["OPENBLAS_L2_SIZE"] = "2048"  # avoids a crash of OpenBLAS 0.3.34 on some AMD processors
os.environ["NPY_DISABLE_CPU_FEATURES"] = "AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR"

import gzip
import hashlib
import io
import json
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.request
import warnings
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import nibabel as nib
import numpy as np
import pandas as pd
from scipy.io import loadmat

DATASET, TAG = "ds005529", "1.0.1"
MAPS = ("kw", "CBF", "ATT")
RACE = {0: "undocumented (0)", 1: "White", 2: "Latinx", 3: "African American", 4: "Asian"}
AAL_URL = "https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz"
AAL_SHA = "1a2817b2745ceae8e92f97a82b8a8390965d8b636dd890348de7c908da18975b"
TPM_URL = "https://raw.githubusercontent.com/spm/spm12/3085dac00ac804adb190a7e82c6ef11866c8af02/tpm/TPM.nii"
TPM_SHA = "259527f0d92ca5eb0c21684f854e9d8cd7104f9f6a7ebf17ee98de420d9fc68f"
SHAPE = (91, 109, 91)
AFF = np.array([[-2.0, 0, 0, 90], [0, 2, 0, -126], [0, 0, 2, -72], [0, 0, 0, 1]])


# ---------------------------------------------------------------- reading

def fetch(url, tries=5):
    """The bytes at a URL, in memory."""
    for n in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if n == tries - 1:
                raise
            time.sleep(2 ** n)


def list_files(tag=TAG):
    """Files of the pinned snapshot, by name, each with size, checksum (`id`) and pinned URL."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    r = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                               {"Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=120) as f:
        d = json.load(f)
    return {x["filename"]: x for x in d["data"]["snapshot"]["files"] if not x["directory"]}


def nifti(files, name):
    b = fetch(files[name]["urls"][0])
    return nib.Nifti1Image.from_bytes(gzip.decompress(b) if name.endswith(".gz") else b)


def mat(files, name):
    m = loadmat(io.BytesIO(fetch(files[name]["urls"][0])))
    return next(v for k, v in m.items() if not k.startswith("_")).ravel()


def load_subject(files, s):
    """Demographics and native maps of one subject ("001" to "186")."""
    b = f"sub-{s}/BBB_data/sub-{s}_"
    age, sex = mat(files, b + "age_gender.mat")
    im = {k: nifti(files, b + k + ".nii") for k in MAPS + ("M0",)}
    return dict(s=s, age=int(age), sex=int(sex), race=int(mat(files, b + "race.mat")[0]),
                icv=float(mat(files, b + "ICV.mat")[0]), t1_id=files[f"sub-{s}/anat/sub-{s}_T1w.nii.gz"]["id"],
                affine=im["kw"].affine, m0_affine=im["M0"].affine, zooms=im["kw"].header.get_zooms(),
                M0=im["M0"].get_fdata(dtype="float32"),
                **{k: im[k].get_fdata(dtype="float32") for k in MAPS})


def load_all(files):
    """Every subject's native maps, and a table of demographics with `scan_of`, the person each scan is of."""
    ids = [f"{i:03d}" for i in range(1, 187)]
    with ThreadPoolExecutor(16) as ex:
        subs = list(ex.map(lambda s: load_subject(files, s), ids))
    t = pd.DataFrame([{k: d[k] for k in ("s", "age", "sex", "race", "icv", "t1_id")} for d in subs])
    t["scan_of"] = t.groupby("t1_id").s.transform("min")
    return subs, t


# ---------------------------------------------------------------- atlas and priors

def load_aal():
    """AAL for SPM12: label volume on the 2 mm MNI grid, and {code: name}."""
    b = fetch(AAL_URL)
    assert hashlib.sha256(b).hexdigest() == AAL_SHA, "the AAL archive has changed"
    t = tarfile.open(fileobj=io.BytesIO(b))
    im = nib.Nifti1Image.from_bytes(t.extractfile("aal/ROI_MNI_V4.nii").read())
    assert im.shape == SHAPE and np.allclose(im.affine, AFF)
    rows = [r.split() for r in t.extractfile("aal/ROI_MNI_V4.txt").read().decode().splitlines() if r.strip()]
    return np.asarray(im.dataobj).astype(int), {int(r[2]): r[1] for r in rows}


def load_tpm():
    """SPM12 tissue priors on the 2 mm grid: GM, WM, CSF, bone, soft tissue, air."""
    from nibabel.processing import resample_from_to
    b = fetch(TPM_URL)
    assert hashlib.sha256(b).hexdigest() == TPM_SHA
    t = nib.Nifti1Image.from_bytes(b)
    d = t.get_fdata(dtype="float32")
    return np.stack([resample_from_to(nib.Nifti1Image(d[..., i], t.affine), (SHAPE, AFF), order=1)
                     .get_fdata(dtype="float32") for i in range(6)], -1)


# ---------------------------------------------------------------- normalization

def _ants_image(d, A):
    import ants
    L = np.diag([-1, -1, 1.0]) @ A[:3, :3]
    sp = np.linalg.norm(L, axis=0)
    U, _, V = np.linalg.svd(L / sp)
    return ants.from_numpy(np.asarray(d, "float32"), origin=list(np.diag([-1, -1, 1.0]) @ A[:3, 3]),
                           spacing=list(map(float, sp)), direction=U @ V)


def segment(img, priors, n_iter=20, ng=(2, 2, 2, 3)):
    """Tissue posteriors (GM, WM, CSF, other) by EM of a Gaussian mixture with spatial priors.

    Fitted on every 3rd voxel of the stripped image and applied to all of them; zero outside it.
    """
    full = img.ravel().astype("float32")
    inside = full > 0.02 * np.percentile(full[full > 0], 95)
    X = full[inside]
    PP = np.stack([p.ravel()[inside] for p in priors], -1).astype("float32") + 1e-4
    PP /= PP.sum(1, keepdims=True)
    x, P = X[::3], PP[::3]
    lab = np.repeat(np.arange(len(ng)), ng)
    N = np.array(ng)[lab]
    mu, o = np.zeros(len(lab), "float32"), np.argsort(x, kind="stable")
    for k in range(len(ng)):
        c = np.cumsum(P[o, k])
        c /= c[-1]
        mu[lab == k] = x[o][np.searchsorted(c, (np.arange(ng[k]) + 1) / (ng[k] + 1))]
    v0 = np.var(x)
    va, mg = np.full(len(lab), v0 / 20, "float32"), (1 / N).astype("float32")

    def post(x, P):
        L = mg * P[:, lab] * np.exp(-0.5 * (x[:, None] - mu) ** 2 / va) / np.sqrt(va) + 1e-30
        return L / L.sum(1, keepdims=True)

    for _ in range(n_iter):
        L = post(x, P)
        n = L.sum(0) + 1e-6
        mu = ((L * x[:, None]).sum(0) / n).astype("float32")
        va = ((L * (x[:, None] - mu) ** 2).sum(0) / n + 1e-3 * v0).astype("float32")
        for k in range(len(ng)):
            mg[lab == k] = n[lab == k] / n[lab == k].sum()
    L, out = post(X, PP), []
    for k in range(len(ng)):
        v = np.zeros(full.shape, "float32")
        v[inside] = L[:, lab == k].sum(1)
        out.append(v.reshape(img.shape))
    return out


def fit_affine(im):
    """12-parameter affine from MNI to the scanner coordinates of a stripped T1w image: a 4 x 4 matrix.

    Maximizes the correlation with the T1-like brain at 4 mm. Written here because the affine step of ANTs draws
    its sample points at random and gives another result at each run.
    """
    from scipy.ndimage import affine_transform, binary_dilation, binary_erosion, gaussian_filter, label
    from scipy.optimize import minimize
    sub = (slice(None, None, 2),) * 3
    T = gaussian_filter(_G["head_np"], 1.5)[sub]
    w = np.ones(T.shape, bool)
    w[:, :, :18] = False  # compared above z = 0 only, where there is no neck
    A4 = AFF @ np.diag([2, 2, 2, 1.0])
    F = np.diag([-1, -1, 1.0])
    Am = np.eye(4)
    Am[:3, :3], Am[:3, 3] = F @ im.direction @ np.diag(im.spacing), F @ np.array(im.origin)
    d = im.numpy()
    L = label(binary_erosion(d > 0.1 * np.percentile(d[d > 0], 95)))[0]
    L = L == 1 + np.argmax(np.bincount(L.ravel())[1:])  # the head, without stray voxels elsewhere
    d = np.where(binary_dilation(L, iterations=2), d, 0)
    i = np.argwhere(L)
    xyz = i @ Am[:3, :3].T + Am[:3, 3]
    top = np.percentile(xyz[:, 2], 99.9)
    up = xyz[:, 2] > top - 140  # leaves out most of the neck
    d = d.copy()
    low = i[~up]
    d[tuple(low.T)] = 0
    d = np.minimum(d, np.percentile(d[tuple(i[xyz[:, 2] > top - 70].T)], 90))
    d = gaussian_filter(d, 1.5)
    inv = np.linalg.inv(Am)
    t = T[w] - T[w].mean()
    t /= np.sqrt(t @ t)
    c0 = np.array([0.0, -18.0, 10.0])  # about the middle of the MNI brain

    def matrix(q):
        rx, ry, rz = q[3:6] / 30
        cx, sx, cy, sy, cz, sz = np.cos(rx), np.sin(rx), np.cos(ry), np.sin(ry), np.cos(rz), np.sin(rz)
        R = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) \
            @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
        K = np.eye(3)
        K[0, 1], K[0, 2], K[1, 2] = q[9:12] / 30
        M = np.eye(4)
        M[:3, :3] = R @ K @ np.diag(np.exp(q[6:9] / 30))
        M[:3, 3] = q[:3] + c0 - M[:3, :3] @ c0
        return M

    def cost(q):
        B = inv @ matrix(q) @ A4
        v = affine_transform(d, B[:3, :3], B[:3, 3], T.shape, order=1)[w]
        v = v - v.mean()
        # a weak penalty on scaling (SD 10%) and shear (SD 0.1)
        return -float(t @ v) / (np.sqrt(v @ v) + 1e-9) + 0.005 * float((q[6:] / 3) @ (q[6:] / 3))

    mid = np.r_[(xyz[up].min(0)[:2] + xyz[up].max(0)[:2]) / 2, top]
    starts = [np.zeros(12), np.r_[mid - np.array([0, -18, 80.0]), np.zeros(9)]]

    def fit(q, free):
        f = lambda z: cost(np.r_[z, q[free:]])
        return np.r_[minimize(f, q[:free], method="Powell", options=dict(xtol=0.05, ftol=1e-4, maxiter=6)).x, q[free:]]

    q = min((fit(q, 6) for q in starts), key=cost)
    for free in (9, 12):
        q = fit(q, free)
    return matrix(q), -cost(q)


def _dice(a, b):
    return float(2 * (a & b).sum() / (a.sum() + b.sum()))


def _on_t1(k, A, head, B, move=0.0):
    """Share of the map's brain voxels (k, affine A) that fall on the stripped T1w brain (head, affine B), by the
    headers. `move` shifts the map to the left by so many mm first, as a reference for a wrong header."""
    x = np.argwhere(k) @ A[:3, :3].T + A[:3, 3] - [move, 0, 0]
    i = np.rint((x - B[:3, 3]) @ np.linalg.inv(B[:3, :3]).T).astype(int)
    ok = ((i >= 0) & (i < head.shape)).all(1)
    return float(head[tuple(i[ok].T)].sum() / len(i))


_G = {}


def _init(tpm, mask):
    """Worker set-up: the registration targets, built once."""
    import ants
    warnings.filterwarnings("ignore")
    # A T1-like brain image made from the priors (a contrast for mutual information only).
    _G["head"] = _ants_image(tpm @ np.array([0.65, 1, 0.25, 0, 0, 0], "float32"), AFF)
    _G["pri"] = [_ants_image(x, AFF) for x in (tpm[..., 0], tpm[..., 1], tpm[..., 2], tpm[..., 3:].sum(-1))]
    _G["fm"] = ants.iMath(_ants_image((tpm[..., :3].sum(-1) > 0.5).astype("float32"), AFF), "MD", 6)
    _G["tpm"], _G["mask"] = tpm, mask
    _G["head_np"] = _G["head"].numpy()


def normalize(job):
    """One T1w image and the scans that carry it, to MNI space.

    Returns, for each scan, kw, CBF and ATT in the voxels of the analysis mask (NaN where missing) and the
    person's gray and white matter probabilities there, with measures of how well the steps worked.
    """
    import ants
    url, scans = job
    G, out, old = _G, [], tempfile.tempdir
    with tempfile.TemporaryDirectory() as tmp:
        tempfile.tempdir = tmp
        try:
            t1 = nib.Nifti1Image.from_bytes(gzip.decompress(fetch(url)))
            im = ants.resample_image(_ants_image(t1.get_fdata(dtype="float32"), t1.affine), (2, 2, 2), False, 0)
            x = im.numpy()
            im = im.new_image_like(np.minimum(x, np.percentile(x[x > 0], 99.9)))
            im = ants.n4_bias_field_correction(im, shrink_factor=4, convergence={"iters": [25, 25], "tol": 1e-5})
            M, ncc = fit_affine(im)
            F = np.diag([-1, -1, 1.0])
            aff = os.path.join(tmp, "affine.mat")
            ants.write_transform(ants.create_ants_transform(transform_type="AffineTransform", dimension=3,
                                                            matrix=F @ M[:3, :3] @ F, offset=F @ M[:3, 3]), aff)
            # What lies more than 12 mm outside the brain of the priors (the neck) is removed.
            near = ants.apply_transforms(im, G["fm"], [aff], whichtoinvert=[True], interpolator="nearestNeighbor")
            im = im * near
            r = ants.registration(G["head"], im, "SyNOnly", initial_transform=aff,
                                  mask=G["fm"], mask_all_stages=True, syn_metric="mattes",
                                  reg_iterations=(40, 20, 0), random_seed=1)
            pri = [ants.apply_transforms(im, p, r["invtransforms"], whichtoinvert=[True, False],
                                         defaultvalue=float(j == 3)).numpy() for j, p in enumerate(G["pri"])]
            seg = [im.new_image_like(x) for x in segment(im.numpy(), pri)]
            # Final step on gray and white matter against the priors.
            r2 = ants.registration(G["pri"][0], seg[0], "SyNOnly", initial_transform=r["fwdtransforms"],
                                   syn_metric="meansquares", reg_iterations=(20, 10, 0),
                                   multivariate_extras=[("meansquares", G["pri"][1], seg[1], 1, 0)], random_seed=1)
            fwd = r2["fwdtransforms"]
            warp = lambda x, tr: ants.apply_transforms(G["pri"][0], x, tr).numpy()
            gm, wm = warp(seg[0], fwd), warp(seg[1], fwd)
            q = dict(affine_r=float(ncc), det=float(np.linalg.det(M[:3, :3])), dice_gm=_dice(gm > 0.5, G["tpm"][..., 0] > 0.5), dice_wm=_dice(wm > 0.5, G["tpm"][..., 1] > 0.5),
                     icv_est=float(sum(s.numpy().sum() for s in seg[:3]) * 8 / 1e6))
            head = np.asarray(t1.dataobj) > 0
            for d in scans:
                A, k = d["affine"], d["kw"] > 0
                e = dict(s=d["s"], **q, on_t1=_on_t1(k, A, head, t1.affine), on_t1_moved=_on_t1(k, A, head, t1.affine, 20.0))
                kk = warp(_ants_image(k.astype("float32"), A), fwd)
                ok = kk > 0.5
                for m in MAPS:
                    v = warp(_ants_image(d[m] * k, A), fwd)
                    e[m] = np.where(ok, v / np.maximum(kk, 1e-3), np.nan)[G["mask"]].astype("float32")
                w = ok & (gm + wm > 0.5)
                e["r_cbf_gm"] = float(np.corrcoef((warp(_ants_image(d["CBF"], A), fwd))[w], gm[w])[0, 1])
                e["covered"] = float(ok[G["mask"]].mean())
                e["gm"], e["wm"] = gm[G["mask"]].astype("float32"), wm[G["mask"]].astype("float32")
                out.append(e)
        finally:
            tempfile.tempdir = old
    return out


def normalize_all(files, subs, tpm, mask, workers=4):
    """All scans. Scans that carry the same T1w file share its segmentation and warp."""
    by = {}
    for d in subs:
        by.setdefault(d["t1_id"], []).append(d)
    jobs = [(files[f"sub-{v[0]['s']}/anat/sub-{v[0]['s']}_T1w.nii.gz"]["urls"][0], v) for v in by.values()]
    with ProcessPoolExecutor(workers, initializer=_init, initargs=(tpm, mask)) as ex:
        res = sorted((e for r in ex.map(normalize, jobs) for e in r), key=lambda e: e["s"])
    arr = {k: np.stack([e.pop(k) for e in res]) for k in MAPS + ("gm", "wm")}
    return arr, pd.DataFrame(res)


def under_core(core, ids):
    """The scans `ids` (numbers as text) normalized again in a fresh process with OpenBLAS's routines for the
    processor type `core`: {measure: scans x voxels} with "gm" and "wm", to compare with the run's own maps."""
    code = ("import sys, bbb, numpy as np\nf = bbb.list_files(); t = bbb.load_tpm(); m = t[..., :3].sum(-1) > 0.5\n"
            "a, _ = bbb.normalize_all(f, [bbb.load_subject(f, s) for s in sys.argv[2:]], t, m, workers=2)\nnp.savez(sys.argv[1], **a)")
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "maps.npz")
        subprocess.run([sys.executable, "-c", code, out, *ids], check=True, env={**os.environ, "BBB_CORETYPE": core}, cwd=os.path.dirname(os.path.abspath(__file__)))
        with np.load(out) as z:
            return {k: z[k] for k in z.files}


# ---------------------------------------------------------------- regions (M2)

FRONTAL = ("Precentral", "Frontal_", "Rolandic_Oper", "Supp_Motor_Area", "Olfactory", "Rectus", "Paracentral_Lobule")
PARIETAL = ("Postcentral", "Parietal_", "SupraMarginal", "Angular", "Precuneus")
LAT_TEMPORAL = ("Heschl", "Temporal_")
TEMPORAL = LAT_TEMPORAL + ("Fusiform", "Hippocampus", "ParaHippocampal", "Amygdala")
OCCIPITAL = ("Calcarine", "Cuneus", "Lingual", "Occipital_")
REGIONS = ("Gray matter", "White matter", "Frontal lobe", "Temporal lobe", "Parietal lobe", "ACC", "PCC", "Precuneus",
           "Caudate", "Putamen", "Amygdala", "Hippocampus", "PHG", "MTL")


def label_mask(aal, names, prefixes, drop=()):
    """Voxels of the AAL labels whose name starts with one of `prefixes` (and none of `drop`)."""
    c = [k for k, n in names.items() if n.startswith(tuple(prefixes)) and not (drop and n.startswith(tuple(drop)))]
    assert c, prefixes
    return np.isin(aal, c)


def region_masks(aal, names, lobes, mtl):
    """AAL masks of the 12 regions AAL defines. lobes: "all" labels of the lobe, or "apart", without the labels
    the paper reports on their own. mtl: "2" hippocampus and PHG, "3" with the amygdala."""
    f = lambda *p, drop=(): label_mask(aal, names, p, drop)
    own = ("Precuneus", "Hippocampus", "ParaHippocampal", "Amygdala") if lobes == "apart" else ()
    return {"Frontal lobe": f(*FRONTAL), "Temporal lobe": f(*TEMPORAL, drop=own), "Parietal lobe": f(*PARIETAL, drop=own),
            "ACC": f("Cingulum_Ant"), "PCC": f("Cingulum_Post"), "Precuneus": f("Precuneus"), "Caudate": f("Caudate"),
            "Putamen": f("Putamen"), "Amygdala": f("Amygdala"), "Hippocampus": f("Hippocampus"),
            "PHG": f("ParaHippocampal"), "MTL": f(*(("Hippocampus", "ParaHippocampal") + (("Amygdala",) if mtl == "3" else ())))}


def regional_values(arr, mask, aal, names, tpm, tissue, voxels, lobes, mtl):
    """{measure: table of subjects by region}. Missing voxels (outside the slices) are left out of the means.

    tissue: what GM and WM are. "subject" (the person's own segmentation > 0.5), "tpm" (SPM12's tissue map > 0.5)
    or "aal" (GM only: the union of the AAL regions, without the cerebellum; WM as "tpm").
    voxels: "all" voxels of an AAL region, or "gm", those with the person's gray matter probability > 0.5.
    """
    rm = {k: v[mask] for k, v in region_masks(aal, names, lobes, mtl).items()}
    cereb = label_mask(aal, names, ("Cerebelum", "Vermis"))
    gm, wm = arr["gm"] > 0.5, arr["wm"] > 0.5
    g = {"subject": gm, "tpm": tpm[..., 0][mask] > 0.5, "aal": ((aal > 0) & ~cereb)[mask]}[tissue]
    w = wm if tissue == "subject" else tpm[..., 1][mask] > 0.5
    out = {}
    for m in MAPS:
        x = arr[m]
        ok = np.isfinite(x)
        x0 = np.where(ok, x, 0)
        mean = lambda sel: (x0 * sel).sum(1) / (ok & sel).sum(1)
        d = {"Gray matter": mean(g), "White matter": mean(w)}
        for k, v in rm.items():
            v = np.where(v)[0]
            s = ok[:, v] & gm[:, v] if voxels == "gm" else ok[:, v]
            n = s.sum(1)
            d[k] = np.where(n > 0, (x0[:, v] * s).sum(1) / np.maximum(n, 1), np.nan)
        out[m] = pd.DataFrame(d)[list(REGIONS)]
    return out


# ---------------------------------------------------------------- MARS (M3)
# Friedman (1991), as the SAS 9.4 ADAPTIVEREG manual describes it, with its defaults where the paper gives none: at most
# 21 basis functions, interaction order 2, knots spaced by Friedman's rule with alpha = 0.05, and a penalty of
# 2 degrees of freedom per basis function. A term is a tuple of factors: ("age", knot, +1 or -1) for a hinge,
# ("age",) for a linear age, ("sex",) for the male indicator, ("race", levels) for a set of race codes.

def _factor(f, age, sex, race):
    if f[0] == "age":
        return age if len(f) == 1 else np.maximum(f[2] * (age - f[1]), 0.0)
    if f[0] == "sex":
        return (sex == (f[1] if len(f) > 1 else 1)).astype(float)
    return np.isin(race, f[1]).astype(float)


def design(terms, age, sex, race):
    age, sex, race = (np.asarray(v, float) for v in (age, sex, race))
    X = np.ones((len(age), len(terms)))
    for j, t in enumerate(terms):
        for f in t:
            X[:, j] *= _factor(f, age, sex, race)
    return X


def _knots(age, n_var, alpha=0.05):
    """Candidate knots: observed ages, spaced by Friedman's rule as in the SAS manual (option ALPHA=)."""
    a = np.sort(age)
    n = len(a)
    L = max(1, int(-np.log2(-np.log(1 - alpha) / (n_var * n)) / 2.5))
    e = max(1, int(3 - np.log2(alpha / n_var)))
    return np.unique(a[e:n - e:L])


def _race_sets(race):
    lv = sorted(set(race.astype(int)))
    sets = []
    for b in range(1, 2 ** (len(lv) - 1)):
        sets.append((tuple(x for i, x in enumerate(lv) if b >> i & 1), tuple(x for i, x in enumerate(lv) if not b >> i & 1)))
    return sets


def _forward(y, age, sex, race, use_race, forced, max_basis):
    n = len(y)
    kn = _knots(age, 3 if use_race else 2)
    terms = [()] + forced
    X = design(terms, age, sex, race)
    Q = np.linalg.qr(X)[0]
    fpairs = [(("age", float(k), 1), ("age", float(k), -1)) for k in kn] + [(("sex", 1), ("sex", 0))]
    if use_race:
        fpairs += [(("race", a), ("race", b)) for a, b in _race_sets(race)]
    FP = np.stack([np.stack([_factor(f, age, sex, race) for f in p]) for p in fpairs])  # pairs x 2 x n
    r = y - Q @ (Q.T @ y)
    parents = [0]
    while len(terms) + 1 <= max_basis:
        best = (0, None)
        for p in parents:
            t = terms[p]
            if len(t) >= 2:
                continue
            use = [i for i, fp in enumerate(fpairs) if not any(f[0] == fp[0][0] for f in t)]
            C = FP[use] * design([t], age, sex, race)[:, 0]
            C = C - (C @ Q) @ Q.T
            a, b = C[:, 0], C[:, 1]
            saa, sbb, sab = (a * a).sum(1), (b * b).sum(1), (a * b).sum(1)
            ay, by = a @ r, b @ r
            tol = 1e-8 * n
            one = np.maximum(np.where(saa > tol, ay ** 2 / np.maximum(saa, tol), 0), np.where(sbb > tol, by ** 2 / np.maximum(sbb, tol), 0))
            det = saa * sbb - sab ** 2
            two = np.where(det > 1e-8 * np.maximum(saa * sbb, tol), (ay ** 2 * sbb - 2 * ay * by * sab + by ** 2 * saa) / np.where(det > 0, det, 1), one)
            j = int(np.argmax(two))
            if two[j] > best[0] * (1 + 1e-12):
                best = (two[j], (p, fpairs[use[j]]))
        if best[1] is None or best[0] < 1e-6 * (r @ r):
            break
        p, pair = best[1]
        for f in pair:
            c = design([terms[p] + (f,)], age, sex, race)[:, 0]
            e = c - Q @ (Q.T @ c)
            e -= Q @ (Q.T @ e)
            if e @ e > 1e-8 * n:  # a column already spanned is not added
                terms.append(terms[p] + (f,))
                parents.append(len(terms) - 1)
                Q = np.column_stack([Q, e / np.sqrt(e @ e)])
        r = y - Q @ (Q.T @ y)
    return terms


def _backward(y, X, keep):
    """Best submodel of each size by stepwise deletion: [(columns, RSS)]. The first `keep` columns stay."""
    cols, seq = list(range(X.shape[1])), []
    while True:
        Z = X[:, cols]
        G = np.linalg.pinv(Z.T @ Z)
        b = G @ (Z.T @ y)
        seq.append((list(cols), float(((y - Z @ b) ** 2).sum())))
        if len(cols) <= keep:
            return seq
        inc = b ** 2 / np.maximum(np.diag(G), 1e-300)
        cols.pop(keep + int(np.argmin(inc[keep:])))


def mars(y, age, sex, race, race_mode="candidate", penalty=2.0, cv_rng=None, folds=10, max_basis=21):
    """Terms MARS selects. Size by GCV with `penalty` per basis function, or, when `cv_rng` is given, by 10-fold
    cross-validation of the whole procedure. race_mode: "candidate" predictor, or "forced" indicators always in."""
    y, age, sex, race = (np.asarray(v, float) for v in (y, age, sex, race))
    lv = sorted(set(race.astype(int)))
    forced = [(("race", (l,)),) for l in lv[1:]] if race_mode == "forced" else []
    keep = 1 + len(forced)

    def path(i):
        t = _forward(y[i], age[i], sex[i], race[i], race_mode == "candidate", forced, max_basis)
        return t, _backward(y[i], design(t, age[i], sex[i], race[i]), keep)

    n = len(y)
    T, seq = path(np.arange(n))
    if cv_rng is None:
        C = np.array([len(c) + penalty * (len(c) - 1) / 2 for c, _ in seq])
        score = np.array([s for _, s in seq]) / n / (1 - C / n) ** 2
        score[C >= n] = np.inf
    else:
        fold = cv_rng.permutation(n) % folds
        err = {}
        for f in range(folds):
            tr, te = np.where(fold != f)[0], np.where(fold == f)[0]
            t, sq = path(tr)
            A, B = design(t, age[tr], sex[tr], race[tr]), design(t, age[te], sex[te], race[te])
            for c, _ in sq:
                b = np.linalg.lstsq(A[:, c], y[tr], rcond=None)[0]
                err.setdefault(len(c), []).append(((y[te] - B[:, c] @ b) ** 2).sum())
        score = np.array([np.sum(err[len(c)]) if len(err.get(len(c), [])) == folds else np.inf for c, _ in seq])
    c = seq[int(np.argmin(score))][0]
    return [T[j] for j in c]


class Refit:
    """Linear model refit of basis functions, with contrasts for slopes and sex differences."""

    def __init__(self, terms, y, age, sex, race, sex_main=False):
        from scipy import stats
        ok = np.isfinite(y)
        self.race = np.asarray(race, float)[ok]
        t = list(terms)
        if sex_main and any(_has(x, "age") and _has(x, "sex") for x in t) and not any(len(x) == 1 and _has(x, "sex") for x in t):
            t.append((("sex", 1),))
        self.terms, self.age, self.sex = t, np.asarray(age, float)[ok], np.asarray(sex, float)[ok]
        y = np.asarray(y, float)[ok]
        X = design(t, self.age, self.sex, self.race)
        self.G = np.linalg.pinv(X.T @ X)
        self.b = self.G @ X.T @ y
        self.dof = len(y) - np.linalg.matrix_rank(X)
        self.s2 = ((y - X @ self.b) ** 2).sum() / self.dof
        self.r2 = 1 - ((y - X @ self.b) ** 2).sum() / ((y - y.mean()) ** 2).sum()
        self._t = stats.t
        self.knots = sorted({f[1] for x in t for f in x if f[0] == "age" and len(f) > 1})
        self.sex_knots = sorted({f[1] for x in t if _has(x, "sex") for f in x if f[0] == "age" and len(f) > 1})
        self.age_terms = [x for x in t if _has(x, "age")]
        self.axs = [x for x in t if _has(x, "age") and _has(x, "sex")]
        self.sex_terms = [x for x in t if _has(x, "sex")]

    def contrast(self, c):
        """Estimate, 95% CI and p of a linear combination of the coefficients."""
        c = np.asarray(c, float)
        if not np.any(np.abs(c) > 1e-12):
            return dict(est=0.0, lo=0.0, hi=0.0, p=1.0)
        e, se = float(c @ self.b), float(np.sqrt(max(self.s2 * (c @ self.G @ c), 0)))
        h = self._t.ppf(0.975, self.dof) * se
        return dict(est=e, lo=e - h, hi=e + h, p=float(2 * self._t.sf(abs(e) / se, self.dof)))

    def row(self, age, sex):
        """Design row at an age and sex, averaged over the races of the sample."""
        n = len(self.race)
        return design(self.terms, np.full(n, float(age)), np.full(n, float(sex)), self.race).mean(0)

    def slope(self, a, sex):
        """Slope at an age, of a sex (0, 1) or, for None, the mean of the two."""
        if sex is None:
            return self.contrast(sum(self.row(a + 0.01, s) - self.row(a - 0.01, s) for s in (0, 1)) / 0.04)
        return self.contrast((self.row(a + 0.01, sex) - self.row(a - 0.01, sex)) / 0.02)

    def slope_diff(self, a):
        d = lambda s: (self.row(a + 0.01, s) - self.row(a - 0.01, s)) / 0.02
        return self.contrast(d(1) - d(0))

    def sex_diff(self, a=50.0):
        return self.contrast(self.row(a, 1) - self.row(a, 0))

    def sex_average(self):
        """Male minus female, averaged over the ages of the sample."""
        v, n = np.unique(self.age, return_counts=True)
        return self.contrast(sum(k * (self.row(a, 1) - self.row(a, 0)) for a, k in zip(v, n)) / n.sum())

    def segments(self):
        """Mid-points of the age ranges between knots."""
        e = [self.age.min()] + [k for k in self.knots if self.age.min() < k < self.age.max()] + [self.age.max()]
        return [(a, b, (a + b) / 2) for a, b in zip(e[:-1], e[1:]) if b - a > 0.05]


def _has(term, var):
    return any(f[0] == var for f in term)


def name(term):
    """A term in words."""
    f = {"age": lambda x: "age" if len(x) == 1 else (f"(age-{x[1]:g})+" if x[2] > 0 else f"({x[1]:g}-age)+"),
         "sex": lambda x: "male" if len(x) == 1 or x[1] == 1 else "female",
         "race": lambda x: "race in {" + ",".join(map(str, x[1])) + "}"}
    return " x ".join(f[x[0]](x) for x in term) or "1"


# ---------------------------------------------------------------- voxel-wise GLM (M5)

def voxel_glm(Y, Z, gm, base, cols, test, ok, chunk=8000):
    """T of regressor `test` at each voxel. Y, each of Z and gm are subjects x voxels; base is subjects x q."""
    n, V = Y.shape
    q = base.shape[1]
    p = 1 + q + 1 + len(Z)
    T, D = np.full(V, np.nan, "float32"), np.zeros(V, int)
    b0 = (base - base.mean(0)) / base.std(0)
    use = np.where(ok)[0]
    for i in range(0, len(use), chunk):
        v = use[i:i + chunk]
        y = Y[:, v].astype(float)
        w = np.isfinite(y)
        for z in Z:
            w &= np.isfinite(z[:, v])
        X = np.zeros((len(v), n, p))
        X[..., 0] = 1
        X[..., 1:1 + q] = b0
        for j, z in enumerate([gm] + list(Z)):
            u = np.where(w, z[:, v], np.nan).astype(float)
            X[..., 1 + q + j] = np.nan_to_num(((u - np.nanmean(u, 0)) / (np.nanstd(u, 0) + 1e-9))).T
        X *= w.T[..., None]
        y = np.where(w, y, 0).T
        G = np.linalg.pinv(np.einsum("vni,vnj->vij", X, X, optimize=True), hermitian=True)
        b = np.einsum("vij,vj->vi", G, np.einsum("vni,vn->vi", X, y))
        d = w.sum(0) - p
        s2 = ((y - np.einsum("vni,vi->vn", X, b)) ** 2).sum(1) / d
        k = 1 + cols.index(test)
        T[v], D[v] = b[:, k] / np.sqrt(s2 * G[:, k, k]), d
    return T, D


def clusters(T, mask, thr, sign, min_size=501, connectivity=1):
    """Clusters of more than `min_size` voxels with sign * T > thr: a label volume and {label: size}."""
    from scipy.ndimage import generate_binary_structure, label
    v = np.zeros(SHAPE)
    v[mask] = np.nan_to_num(T)
    L, n = label(sign * v > thr, generate_binary_structure(3, connectivity))
    size = np.bincount(L.ravel())
    keep = {i: int(size[i]) for i in range(1, n + 1) if size[i] > min_size}
    return np.where(np.isin(L, list(keep)), L, 0), keep


# ---------------------------------------------------------------- the kw model (figure 3-figure supplement 1C)

def tissue_fraction(kw, att, r1b, t1a=1.66, pld=1.8, tau=1.5):
    """Share of the labeled water that is in the tissue at the readout.

    Single-pass approximation (St Lawrence et al. 2012, cited by the Methods): water arrives in the capillaries from
    ATT to ATT + tau, crosses into the tissue at rate kw and does not return, and decays with R1a in blood and R1b in
    tissue. tau and pld are the paper's (Methods). T1a = 1.66 s is the value the same group gives with this model
    (doi:10.3389/fnins.2020.571480). kw in 1/min, att in ms, r1b in 1/s.
    """
    k, r1a = np.asarray(kw, float) / 60, 1 / t1a
    J = k + r1a
    a = np.maximum(pld - np.asarray(att, float) / 1000, 0)
    b = pld + tau - np.asarray(att, float) / 1000
    ea, eb = np.exp(-J * a), np.exp(-J * b)
    cap = (ea - eb) / J
    tis = k / (J - r1b) * ((np.exp(-r1b * a) - np.exp(-r1b * b)) / r1b - cap)
    return tis / (tis + cap)


def solve_kw(frac, att, r1b, lo=0.0, hi=3000.0, n=60):
    """kw that gives a tissue fraction at an ATT, by bisection (the fraction rises with kw)."""
    lo, hi = np.full(np.shape(frac), lo), np.full(np.shape(frac), hi)
    for _ in range(n):
        m = (lo + hi) / 2
        up = tissue_fraction(m, att, r1b) < frac
        lo, hi = np.where(up, m, lo), np.where(up, hi, m)
    return (lo + hi) / 2
