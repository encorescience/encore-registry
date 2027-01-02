"""Head and cortex models for the source analysis.

The paper used each participant's own FreeSurfer surfaces and HCP-MMP parcels (Method, "MRI
acquisition and processing"). The dataset holds neither, nor the T2w and BOLD images they were made
from, so the surfaces are approximated (an assumption): the fsaverage5 mid-thickness surface with the
HCP-MMP 1.0 labels (10,242 vertices per hemisphere, the paper has 15,000) is warped into each
participant's T1 by a nonlinear registration.
"""
import io
import os
import zlib

import ants
import mne
import nibabel as nib
import nilearn
import numpy as np
from nibabel.affines import apply_affine
from scipy import ndimage
from scipy.spatial import ConvexHull, cKDTree

from mmn_io import _get

# HCP-MMP 1.0 projected on fsaverage (Glasser et al. 2016; file by K. Mills, figshare article 3498446)
ANNOT = {"lh": ("https://ndownloader.figshare.com/files/5528816", "46a102b59b2fb1bb4bd62d51bf02e975"),
         "rh": ("https://ndownloader.figshare.com/files/5528819", "75e96b331940227bbcb07c1c791c2463")}
_TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_"
TEMPLATE = _TF + "T1w.nii.gz?versionId=r_5ZfMndtNo.0OgO7HHFtCQnEQcH7Hpd"
TEMPLATE_MASK = _TF + "desc-brain_mask.nii.gz"
# fsaverage (MNI305) to MNI152, FreeSurfer wiki "CoordinateSystems", point 8
MNI305_TO_152 = np.array([[0.9975, -0.0073, 0.0176, -0.0429], [0.0146, 1.0009, -0.0024, 1.5496],
                          [-0.0130, -0.0093, 0.9971, 1.1840], [0, 0, 0, 1]])
LPS = np.diag([-1.0, -1.0, 1.0, 1.0])


def _nii(url):
    import gzip
    im = nib.as_closest_canonical(nib.Nifti1Image.from_bytes(gzip.decompress(_get(url).content)))
    return np.asarray(im.dataobj, np.float32), im.affine


def _ants_image(x, aff):
    a = LPS @ aff
    sp = np.linalg.norm(a[:3, :3], axis=0)
    return ants.from_numpy(np.ascontiguousarray(x, np.float32), origin=a[:3, 3].tolist(), spacing=sp.tolist(),
                           direction=a[:3, :3] / sp)


def template():
    """fsaverage5 surfaces in MNI152 space (mm), HCP-MMP labels, and the registration template."""
    import hashlib
    d = os.path.join(os.path.dirname(nilearn.__file__), "datasets", "data", "fsaverage5")
    rr, tris, lab = [], [], []
    for h, side in (("lh", "left"), ("rh", "right")):
        w, p = (nib.load(os.path.join(d, f"{k}_{side}.gii.gz")) for k in ("white", "pial"))
        v = (w.darrays[0].data + p.darrays[0].data) / 2.0
        tris.append(p.darrays[1].data.astype(int) + sum(map(len, rr)))
        rr.append(apply_affine(MNI305_TO_152, v))
        b = _get(ANNOT[h][0]).content
        assert hashlib.md5(b).hexdigest() == ANNOT[h][1], "the HCP-MMP file changed"
        lab.append(_annot(b)[:len(v)])  # fsaverage5 is the first 10,242 vertices of fsaverage
    x, aff = _nii(TEMPLATE)
    m, _ = _nii(TEMPLATE_MASK)
    fid, _ = mne.io.read_fiducials(os.path.join(os.path.dirname(mne.__file__), "data", "fsaverage",
                                                "fsaverage-fiducials.fif"))
    f = np.array([next(q["r"] for q in fid if int(q["ident"]) == k) for k in (2, 1, 3)]) * 1000  # nasion, LPA, RPA
    return {"rr": rr, "tris": tris, "labels": np.concatenate(lab), "n_lh": len(rr[0]), "t1": x, "aff": aff,
            "mask": m, "fid": apply_affine(MNI305_TO_152, f)}


def _annot(b):
    """Names of a FreeSurfer annotation's labels per vertex, from bytes."""
    r = io.BytesIO(b)
    i4 = lambda n=1: np.frombuffer(r.read(4 * n), ">i4")
    n = i4()[0]
    vals = i4(2 * n).reshape(-1, 2)
    i4()                       # a colour table follows
    i4(1)                      # version 2, negative
    i4(1)
    r.read(i4()[0])            # name of the original table
    table = {}
    for _ in range(i4()[0]):
        i4()
        name = r.read(i4()[0]).split(b"\0")[0].decode()
        c = i4(4)
        table[int(c[0] + (c[1] << 8) + (c[2] << 16))] = name
    out = np.array([table.get(int(v), "???") for v in vals[:, 1]], object)
    assert (vals[:, 0] == np.arange(n)).all()
    return np.array([s.replace("_ROI", "").split("_", 1)[-1] if s != "???" else "none" for s in out], object)


def scalp(x, aff):
    """Points (mm) on the outer head surface of a T1 image."""
    g = ndimage.gaussian_filter(x[::2, ::2, ::2], 1)
    a = aff @ np.diag([2, 2, 2, 1.0])
    thr = 0.15 * np.percentile(g[g > np.percentile(g, 60)], 90)
    m = ndimage.binary_opening(g > thr, iterations=2)
    lb, n = ndimage.label(m)
    m = lb == np.argmax(np.bincount(lb.ravel())[1:]) + 1
    m = ndimage.binary_closing(np.pad(m, 8), iterations=6)[8:-8, 8:-8, 8:-8]
    for ax in range(3):
        m = np.stack([ndimage.binary_fill_holes(s) for s in np.moveaxis(m, ax, 0)], 0) if ax == 0 else m
    edge = m & ~ndimage.binary_erosion(m)
    return apply_affine(a, np.argwhere(edge)), m.mean()


def register(tpl, x, aff, seed, iters=(60, 40, 5), rate=0.25):
    """Warp the template's surfaces and fiducials into a participant's image."""
    # the registration takes its seed from the package's settings only: an argument random_seed is ignored
    ants.config.set_ants_deterministic(on=True, seed_value=seed)  # also limits it to one thread
    fixed, mask = _ants_image(tpl["t1"], tpl["aff"]), _ants_image(ndimage.binary_dilation(tpl["mask"] > 0, iterations=3), tpl["aff"])
    z = np.linalg.norm(aff[:3, :3], axis=0)
    mov = _ants_image(x, aff)
    mov = ants.resample_image(mov, (2, 2, 2), use_voxels=False, interp_type=0)
    mov = ants.iMath(mov, "TruncateIntensity", 0.001, 0.995)
    reg = ants.registration(fixed, mov, type_of_transform="SyN", mask=mask, mask_all_stages=False, aff_random_sampling_rate=rate,
                            syn_metric="mattes", syn_sampling=32, reg_iterations=iters)
    import pandas as pd

    def warp(pts, tx):
        q = pd.DataFrame(pts * [-1, -1, 1], columns=list("xyz"))
        return ants.apply_transforms_to_points(3, q, tx)[list("xyz")].to_numpy() * [-1, -1, 1]
    aff_only = [t for t in reg["fwdtransforms"] if t.endswith(".mat")]
    rr = warp(np.concatenate(tpl["rr"]), reg["fwdtransforms"])
    fid = warp(tpl["fid"], aff_only)
    m = mask.numpy() > 0
    cc = np.corrcoef(reg["warpedmovout"].numpy()[m], fixed.numpy()[m])[0, 1]
    for t in set(reg["fwdtransforms"] + reg["invtransforms"]):
        os.remove(t)
    return rr, fid, float(cc)


def _rigid(a, b, w):
    ca, cb = np.average(a, 0, w), np.average(b, 0, w)
    u, _, vt = np.linalg.svd(((a - ca) * w[:, None]).T @ (b - cb))
    r = (u @ np.diag([1, 1, np.sign(np.linalg.det(u @ vt))]) @ vt).T
    return r, cb - r @ ca


def coregister(info, fid_mri, scalp_pts):
    """Head to MRI transform (mm): fiducials first, then the digitised head shape on the scalp.

    Method, "MEG source localization": alignment on the three fiducials, then inspection with the
    other digitised points. The inspection by hand is replaced by an iterative closest point fit.
    """
    from mne._fiff.constants import FIFF
    pts = {k: np.array([d["r"] for d in info["dig"] if int(d["kind"]) == k]) * 1000 for k in (1, 3, 4)}
    order = [next(d["r"] for d in info["dig"] if int(d["kind"]) == 1 and int(d["ident"]) == i) for i in (2, 1, 3)]
    f = np.array(order) * 1000
    r, t = _rigid(f, fid_mri, np.ones(3))
    shape = np.concatenate([p for k, p in pts.items() if k != 1 and len(p)])
    eeg = np.concatenate([np.full(len(pts[k]), k == 3) for k in (3, 4) if len(pts[k])])
    height = 5.0  # of the electrodes over the scalp, mm; fitted below
    ok = (shape[:, 2] > 0) & (np.linalg.norm(shape, axis=1) > 40)  # the face is removed from some images
    shape, eeg = shape[ok], eeg[ok]
    tree, c = cKDTree(scalp_pts), scalp_pts.mean(0)
    for it in range(60):
        q = shape @ r.T + t
        dist, j = tree.query(q)
        s = scalp_pts[j]
        out = s - c
        out = out / np.linalg.norm(out, axis=1, keepdims=True)
        if eeg.any():
            height = float(np.clip(np.median(((q - s) * out).sum(1)[eeg]), 0, 15))
        s = s + out * (eeg * height)[:, None]
        e = np.linalg.norm(q - s, axis=1)
        w = (e <= max(np.percentile(e, 90), 2.0)).astype(float)
        a, b = np.r_[shape, f], np.r_[s, fid_mri]
        r, t = _rigid(a, b, np.r_[w, np.full(3, 0.02 * len(shape))])
    return r, t, (float(np.median(e)), float(np.percentile(e, 90)), height), shape @ r.T + t


def anatomy(files, tpl, sub, info, seed):
    """Cortex in MEG head coordinates (m) for one participant, and the digitised points on its image (mm)."""
    from mmn_io import t1
    x, aff = t1(files, sub)
    pts, _ = scalp(x, aff)
    rr, fid, cc = register(tpl, x, aff, seed)
    r, t, resid, dig = coregister(info, fid, pts)
    head = (rr - t) @ r / 1000.0
    return {"rr": head, "rr_mri": rr, "cc": cc, "coreg_mm": resid, "r": r, "t": t, "dig_mri": dig}
