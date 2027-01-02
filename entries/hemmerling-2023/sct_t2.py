"""The Spinal Cord Toolbox (SCT) part of the analysis: cord segmentation and disc labels on the T2 images.

The paper segments the T2 image with sct_deepseg_sc and registers it to the PAM50 template with SCT 5.3.0
(Registration, "Segmentation and registration were performed with the Spinal Cord Toolbox"). SCT 5.3.0 needs Python
3.6 and cannot be installed in a locked environment of this registry; SCT 7.4 (the release installed here, pinned in
requirements.in) has the same sct_deepseg_sc model and sct_label_vertebrae. Labels are needed to register to the
template; the paper does not say how they were made, and SCT's automatic ones are used (a standard choice).
"""
import io
import os
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

import nibabel as nib
import numpy as np
import requests

SCT_TARBALL = "https://github.com/spinalcordtoolbox/spinalcordtoolbox/archive/refs/tags/7.4.tar.gz"
ENV = {**os.environ, "OMP_NUM_THREADS": "1", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS": "1", "MPLBACKEND": "Agg",
       "PATH": str(Path(sys.executable).parent) + os.pathsep + os.environ.get("PATH", "")}
ENV.pop("LD_LIBRARY_PATH", None)


def data_dir():
    import importlib.util
    return Path(importlib.util.find_spec("spinalcordtoolbox").origin).parents[1] / "data"


def sct(*args, cwd=None):
    r = subprocess.run(args, cwd=cwd, env=ENV, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"{args[0]} failed: {(r.stdout + r.stderr)[-1500:]}")
    return r.stdout


def prepare():
    """SCT's template (PAM50 r20250730), binaries and segmentation model, at the releases SCT 7.4 pins, and the two
    small detection models its source tarball holds. They go into the entry's own environment."""
    d = data_dir()
    for name, mark in (("PAM50", d / "PAM50/template/PAM50_cord.nii.gz"),
                       ("binaries_linux", d.parent / "bin/isct_spine_detect"),
                       ("deepseg_sc_models", d / "deepseg_sc_models")):
        if not mark.exists():
            sct("sct_download_data", "-d", name)
    if not (d / "optic_models").exists():
        with tarfile.open(fileobj=io.BytesIO(requests.get(SCT_TARBALL, timeout=300).content)) as tar:
            for m in tar.getmembers():
                parts = m.name.split("/")
                if len(parts) == 4 and parts[1] == "data" and parts[2] in ("optic_models", "c2c3_disc_models"):
                    (d / parts[2]).mkdir(exist_ok=True)
                    (d / parts[2] / parts[3]).write_bytes(tar.extractfile(m).read())
    return d / "PAM50/template"


def _segment(load, session, cord, tmp):
    """Cut, reduce and segment one T2 image in the directory tmp; returns the cord's centerline and the image."""
    t2 = load(f"{session}/anat/{session.replace('/', '_')}_T2w.nii.gz")
    xyz = nib.affines.apply_affine(cord.affine, np.argwhere(np.asarray(cord.dataobj) > 0.5))
    v = nib.affines.apply_affine(np.linalg.inv(t2.affine), xyz)
    lo = np.maximum(v.min(0) - [22, 90, 60], 0).astype(int)
    hi = np.minimum(v.max(0) + [22, 90, 260], t2.shape).astype(int)
    if hi[2] - lo[2] < 120:                     # the functional volume's position is outside the T2 image: keep all
        lo[2], hi[2] = 0, t2.shape[2]
    cut = t2.slicer[lo[0]:hi[0], lo[1]:hi[1], lo[2]:hi[2]]
    a = np.asarray(cut.dataobj)
    a = a[:, :a.shape[1] // 2 * 2, :a.shape[2] // 2 * 2]
    a = a.reshape(a.shape[0], a.shape[1] // 2, 2, a.shape[2] // 2, 2).mean((2, 4)).astype(np.float32)
    affine = cut.affine @ np.diag([1, 2, 2, 1])
    affine[:3, 3] = nib.affines.apply_affine(cut.affine, [0, 0.5, 0.5])
    nib.save(nib.Nifti1Image(a, affine), f"{tmp}/t2.nii.gz")
    sct("sct_deepseg_sc", "-i", "t2.nii.gz", "-c", "t2", cwd=tmp)
    seg = nib.load(f"{tmp}/t2_seg.nii.gz")
    s = np.asarray(seg.dataobj) > 0
    line = np.array([[*np.argwhere(s[:, :, z]).mean(0), z] for z in np.flatnonzero(s.any((0, 1)))])
    mid = int(round(line[:, 0].mean()))
    return {"session": session, "centerline": nib.affines.apply_affine(seg.affine, line), "t2_affine": t2.affine,
            "sagittal": (255 * np.clip(a[mid] / np.percentile(a[mid], 99.5), 0, 1)).astype(np.uint8),
            "sagittal_affine": affine, "discs": {}}


def t2_landmarks(load, cord_mask, centers, distance, participant, with_t2):
    """Segment the T2 images of one participant's sessions, find the session whose T2 image the functional volume lies
    on (its cord centers nearest to the T2 cord's centerline, in scanner coordinates), and label the discs of that
    one. The T2 image is cut around the functional volume (17.6 mm to each side, 35 mm front and back, 23 mm below, 102 mm
    above, which reaches C2-C3) and averaged over 2 x 2 voxels in the sagittal plane (0.39 to 0.78 mm) for speed. SCT
    works on files, so the image goes through a temporary directory that is removed."""
    out = {}
    with tempfile.TemporaryDirectory() as tmp:
        for s in with_t2:
            cord = load(cord_mask(s))
            os.mkdir(f"{tmp}/{s[-6:]}")
            r = _segment(load, s, cord, f"{tmp}/{s[-6:]}")
            d = distance(centers(np.asarray(cord.dataobj) > 0.5, cord.affine)[1], r["centerline"])
            out[s] = {**r, "distance": float(np.median(d))}
        best = min(out, key=lambda s: out[s]["distance"])
        folder = f"{tmp}/{best[-6:]}"
        try:
            sct("sct_label_vertebrae", "-i", "t2.nii.gz", "-s", "t2_seg.nii.gz", "-c", "t2", cwd=folder)
            discs = nib.load(f"{folder}/t2_seg_labeled_discs.nii.gz")
            d = np.asarray(discs.dataobj)
            out[best]["discs"] = {int(round(d[tuple(a)])): nib.affines.apply_affine(discs.affine, a)
                                  for a in np.argwhere(d > 0)}
        except RuntimeError:                    # no C2-C3 found: the template fit then goes without this label
            pass
    return {"reference": best, "sessions": out}
