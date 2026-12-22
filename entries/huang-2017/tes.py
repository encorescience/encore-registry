"""Loading and measures for CRCNS tes-1 (Huang, Liu et al. 2017, eLife 6:e18834).

The data set is unversioned (docs/archives/crcns.md). Its files are read from the public bucket
crcnsarchive, streamed: the tar.gz archives are decompressed as a stream, and only the members
needed are kept in memory.

- ``live/data.tar.gz``: the current release (descriptor version 0.92, "Recording data have been
  updated following the published Correction Notice").
- ``live/old/data.tar.gz``: the earlier release kept by CRCNS, whose voltages are exactly half
  of the current ones. The paper's correction (doi:10.7554/eLife.35178) says the voltages and
  fields first reported "have to be multiplied by a factor of 2" and that the corrections are in
  the data repository; the paper's text, which the claims come from, carries the corrected values,
  and its measured field SDs (depth-fields-as-strong) match the current release. So the current
  release is the main one and the earlier one is shown as a variant wherever a magnitude depends
  on it.

Where each parameter comes from is said at the parameter: the claims file (which cites the
paper), a passage of the paper (author, step 1.6), an assumption, or a standard choice.
"""
import io
import tarfile
import time

import fsspec
import nibabel as nib
import numpy as np
import pandas as pd
import scipy.sparse as sp
from scipy import ndimage
from scipy.spatial import cKDTree

BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/tes-1/live/"
RELEASES = {"current": "data.tar.gz", "old": "old/data.tar.gz"}
# MD5 sums from tes-1/live/checksums.md5, for the files read.
MD5 = {"data.tar.gz": "16f7c143bc706d521345f3066f09ffa4",
       "old/data.tar.gz": "3c3ebe296126c3163f9af1c4f1d457f3"}

# The paper's ten subjects (Methods, Human subjects): P03 to P011 and P014; P014 has four
# montages, A to D, each with its own recording file and segmentation.
SUBJECTS = ["P03", "P04", "P05", "P06", "P07", "P08", "P09", "P010", "P011", "P014"]
MONTAGES = ["P03", "P04", "P05", "P06", "P07", "P08", "P09", "P010", "P011",
            "P014A", "P014B", "P014C", "P014D"]

# Per-subject counts (usable/recorded) from Methods, Voltage and projected electric field
# measurements, paragraph 1, as the claims file lists them.
PAPER_COUNTS = {"P03": (118, 124), "P04": (112, 124), "P05": (118, 124), "P06": (117, 124),
                "P07": (78, 80), "P08": (116, 120), "P09": (184, 250), "P010": (101, 124),
                "P011": (111, 118), "P014": (150, 192)}

# Segmentation labels, from the data descriptor (Data format).
LABELS = {1: "stimulation electrode", 2: "gel", 3: "Jackson-Pratt drain", 4: "subgaleal electrodes",
          5: "scalp", 6: "white matter", 7: "gray matter", 8: "CSF", 9: "skull",
          10: "intracranial strip", 11: "air"}

# Literature conductivities in S/m (Methods, Conductivity optimization): GM 0.276, WM 0.126,
# CSF 1.65, skull 0.01, scalp 0.465, gel 0.3. Air, the drain and the strips are insulating
# (2.5e-14 and below 1e-14 S/m in the paper), so they are left out of the conducting domain.
# The subgaleal electrodes (label 4) have no value in the paper: assumption, they are treated
# as insulating like the other implanted strips (silastic), see the notebook's deviations.
# The stimulation electrodes (5.9e7 S/m in the paper) are treated as perfect conductors.
LITERATURE = {2: 0.3, 5: 0.465, 6: 0.126, 7: 0.276, 8: 1.65, 9: 0.01}


def _stream(release):
    f = fsspec.open(BUCKET + RELEASES[release], "rb", block_size=2 ** 20).open()
    return f, tarfile.open(fileobj=f, mode="r|gz")


def read_tables(release="current"):
    """All recording tables of a release, as {file stem: DataFrame}.

    Columns from the descriptor (Data format): electrode name, MNI x, y, z (mm), voxel x, y, z
    ("in millimeter"), voltage (mV, calibrated to 1 mA; NaN when discarded).
    """
    out = {}
    f, t = _stream(release)
    with f, t:
        for m in t:
            if m.isfile() and m.name.endswith(".txt") and "/P" in m.name:
                txt = t.extractfile(m).read().decode()
                d = pd.read_csv(io.StringIO(txt), sep=r"\s+", header=None,
                                names=["name", "mx", "my", "mz", "vx", "vy", "vz", "v"])
                out[m.name.split("/")[-1][:-4]] = annotate(d)
    return out


def read_segmentations(stems, release="current"):
    """Segmentations {stem: (labels uint8, voxel sizes in mm, affine)} for the stems asked for,
    e.g. "P03model", "P03modelCorrected", "P014Amodel"."""
    return _read_nii(stems, release, lambda a: a.astype(np.uint8))


def read_mri_masks(stems, release="current"):
    """Where each MRI is non-zero, {stem: (bool mask, voxel sizes, affine)}, e.g. "P03mri".
    Only the mask is kept: it marks the original field of view (fov_plane)."""
    return _read_nii(stems, release, lambda a: a != 0)


def _read_nii(stems, release, convert):
    stems = set(stems)
    out = {}
    f, t = _stream(release)
    with f, t:
        for m in t:
            stem = m.name.split("/")[-1][:-4]
            if m.isfile() and stem in stems:
                img = nib.Nifti1Image.from_bytes(t.extractfile(m).read())
                out[stem] = (convert(np.asarray(img.dataobj)),
                             tuple(float(z) for z in img.header.get_zooms()), img.affine)
                if len(out) == len(stems):
                    break
    return out


def list_members(release="current"):
    """Name and size of every member of a release (reads the whole stream once)."""
    f, t = _stream(release)
    with f, t:
        return [(m.name, m.size) for m in t]


def annotate(d):
    """Add the array name, contact number, and whether a contact is a depth electrode.

    Depth electrodes are named with a leading D, or L/R followed by D (P08: LDAMT, RDPMT). The
    paper names depth electrodes as 1 x 8 or 12 contacts around hippocampus (Methods); the names
    are the data set's, the rule is an assumption checked in the notebook against the 5 mm
    spacing of the localized coordinates.
    """
    d = d.copy()
    d["array"] = d.name.str.replace(r"\d+$", "", regex=True)
    d["num"] = d.name.str.extract(r"(\d+)$")[0].astype(int)
    d["depth"] = d.name.str.match(r"^[LR]?D")
    nmax = d.groupby("array").num.transform("max")
    d["grid"] = (nmax > 16) & ~d.depth
    return d


def voxel_index(d, zooms=None, base=1):
    """Voxel indices of the electrodes from the descriptor's voxel coordinates.

    The coordinates are taken as voxel indices counted from ``base`` (1 = Matlab, the software of
    the paper and of the descriptor's loading example; an assumption, 0 is shown as a variant).
    The descriptor says "in millimeter"; the notebook shows that for P010 (1.5 mm voxels along y)
    the values are indices, not mm.
    """
    return d[["vx", "vy", "vz"]].values - base


def pairs(d, coords="voxel", zooms=(1.0, 1.0, 1.0), count="directed", divide="localized",
          strict=False):
    """Electrode pairs for the projected field (Methods, Voltage and projected electric field
    measurements, paragraph 2): "for each electrode, a pair was selected as the closest electrode
    on the same grid/strip that is within a 10 mm radius for cortical electrodes, and 5 mm radius
    for depth electrodes."

    Only electrodes with a voltage take part. The pair is always the closest electrode within the
    radius, in the localized coordinates ``coords``. Readings named in the claims file (opening
    comment, details 3 and 4):
    - ``coords``: "voxel" (localized post-op coordinates, scaled to mm by the voxel size) or
      "mni" (localized MNI coordinates).
    - ``divide``: the distance the voltage difference is divided by, "localized" (the distance
      in ``coords``) or "nominal" (10 mm for grids and strips, 5 mm for depth electrodes, the
      spacings of the Methods, Human subjects and intracranial recording setup).
    - ``count``: "directed" (each electrode contributes its pair, so mutual pairs count twice)
      or "undirected" (each pair once).
    ``strict``: radius test "<" in place of "<=" ("within a 10 mm radius" read as "<=", a standard
    choice; the notebook shows "<" drops 2 of 502 MNI pairs and none of the voxel pairs).
    Returns a DataFrame with i, j (row positions in d), distance in m, and depth.
    """
    d = d.reset_index(drop=True)
    ok = d.v.notna().values
    rows = []
    X = (d[["vx", "vy", "vz"]].values * np.asarray(zooms)) if coords == "voxel" \
        else d[["mx", "my", "mz"]].values
    good = ok & ~np.isnan(X).any(1)
    for k in np.flatnonzero(good):
        same = good & (d.array.values == d.array[k])
        same[k] = False
        if not same.any():
            continue
        dist = np.linalg.norm(X - X[k], axis=1)
        dist[~same] = np.inf
        j = int(np.argmin(dist))
        radius = 5.0 if d.depth[k] else 10.0
        if (dist[j] < radius) if strict else (dist[j] <= radius):
            used = dist[j] if divide == "localized" else radius
            rows.append((k, j, used * 1e-3, bool(d.depth[k])))
    p = pd.DataFrame(rows, columns=["i", "j", "dist", "depth"])
    if count == "undirected" and len(p):
        key = p[["i", "j"]].min(1).astype(str) + "-" + p[["i", "j"]].max(1).astype(str)
        p = p[~key.duplicated()].reset_index(drop=True)
    return p


def projected(v, p):
    """Projected field (V/m) for voltages v (mV) along pairs p: (v_i - v_j) / distance."""
    v = np.asarray(v, float)
    return (v[p.i.values] - v[p.j.values]) * 1e-3 / p.dist.values


def r_and_slope(measured, predicted):
    """Validation criteria (Methods): Pearson r, and the slope of measured on predicted, after
    subtracting the mean across electrodes from both."""
    m = np.asarray(measured, float) - np.mean(measured)
    q = np.asarray(predicted, float) - np.mean(predicted)
    return float(np.corrcoef(m, q)[0, 1]), float((q @ m) / (q @ q))


def stim_electrodes(seg):
    """The two stimulation pads (label 1) as boolean masks, ordered (anterior, posterior) by the
    voxel y axis, which points anterior in every segmentation (affine checked in the notebook)."""
    lab, n = ndimage.label(seg == 1, structure=np.ones((3, 3, 3)))
    if n < 2:
        raise ValueError(f"{n} stimulation electrode components")
    sizes = ndimage.sum(np.ones(seg.shape), lab, range(1, n + 1))
    big = np.argsort(sizes)[::-1][:2] + 1
    cents = [np.argwhere(lab == k).mean(0) for k in big]
    # fragments (only on coarsened segmentations) join the nearer of the two pads
    for k in range(1, n + 1):
        if k not in big:
            c = np.argwhere(lab == k).mean(0)
            lab[lab == k] = big[int(np.argmin([np.linalg.norm(c - q) for q in cents]))]
    a, b = (big if cents[0][1] > cents[1][1] else big[::-1])
    return lab == a, lab == b


class Model:
    """Potential (V) at every voxel for 1 mA through the stimulation pads.

    A substitute for the paper's finite element model (ScanIP mesh solved in Abaqus): a
    finite-volume discretisation on the segmentation's own voxels (7-point stencil, conductance
    between neighbours from the harmonic mean of their conductivities). The frontal pad is one
    equipotential node into which 1 mA is injected (Methods, General procedure: current injected
    into the frontal stimulation electrode, the result calibrated to 1 mA); the occipital pad is
    the ground (Methods, Validation criteria: "ground for the model (electrode placed on the back
    of the scalp surface)"). Insulating voxels and voxels outside the head have no node.
    Solved by conjugate gradients with an algebraic multigrid preconditioner (pyamg); ``tol`` is
    the relative residual, a standard choice checked in the notebook. The sparsity pattern is
    built once, so that solving again with other conductivities only refills the matrix; with
    ``reuse`` the preconditioner of the first solve is kept, with the last solution as the
    starting point.
    """

    def __init__(self, seg, zooms=(1.0, 1.0, 1.0)):
        self.seg, self.zooms = seg, zooms
        anode, cathode = stim_electrodes(seg)
        pad = anode | cathode
        cond_any = np.isin(seg, list(LITERATURE)) | pad
        self.node = cond_any
        N = int(cond_any.sum())
        idx = np.full(seg.shape, -1, np.int64)
        idx[cond_any] = np.arange(N)
        h = np.asarray(zooms) * 1e-3
        r, c, la, lb, geo = [], [], [], [], []
        lab = seg.astype(np.int16).copy()
        lab[pad] = 0  # 0 = perfect conductor
        for ax in range(3):
            a_sl = [slice(None)] * 3
            b_sl = [slice(None)] * 3
            a_sl[ax] = slice(0, -1)
            b_sl[ax] = slice(1, None)
            a_sl, b_sl = tuple(a_sl), tuple(b_sl)
            m = cond_any[a_sl] & cond_any[b_sl] & ~(pad[a_sl] & pad[b_sl])
            r.append(idx[a_sl][m])
            c.append(idx[b_sl][m])
            la.append(lab[a_sl][m])
            lb.append(lab[b_sl][m])
            geo.append(np.full(int(m.sum()), h[(ax + 1) % 3] * h[(ax + 2) % 3] / h[ax]))
        r, c = np.concatenate(r), np.concatenate(c)
        self.la, self.lb = np.concatenate(la), np.concatenate(lb)
        self.geo = np.concatenate(geo)
        ai, ci = idx[anode], idx[cathode]
        lut = np.arange(N)
        lut[ai] = ai[0]
        keep = np.ones(N, bool)
        keep[ci] = False
        keep[ai[1:]] = False
        num = np.full(N, -1, np.int64)
        num[keep] = np.arange(int(keep.sum()))
        r2, c2 = num[lut[r]], num[lut[c]]
        M = int(keep.sum())
        both = (r2 >= 0) & (c2 >= 0) & (r2 != c2)
        rows = np.r_[r2[both], c2[both], r2[r2 >= 0], c2[c2 >= 0]]
        cols = np.r_[c2[both], r2[both], r2[r2 >= 0], c2[c2 >= 0]]
        # each edge contributes -g off the diagonal and +g on it; keep where each goes
        self.src = np.r_[np.flatnonzero(both), np.flatnonzero(both),
                         np.flatnonzero(r2 >= 0), np.flatnonzero(c2 >= 0)]
        self.sign = np.r_[-np.ones(2 * both.sum()), np.ones((r2 >= 0).sum() + (c2 >= 0).sum())]
        self._rows, self._cols, self.M = rows, cols, M
        self.num, self.keep, self.ai, self.ci, self.N = num, keep, ai, ci, N
        self.rhs = np.zeros(M)
        self.rhs[num[ai[0]]] = 1e-3
        self.ml = None
        self.x = None

    def matrix(self, cond):
        s = np.zeros(16)
        for k, v in cond.items():
            s[k] = v
        sa, sb = s[self.la], s[self.lb]
        sa = np.where(self.la == 0, sb, sa)
        sb = np.where(self.lb == 0, sa, sb)
        g = 2 * sa * sb / (sa + sb) * self.geo
        vals = g[self.src] * self.sign
        return sp.csr_matrix((vals, (self._rows, self._cols)), shape=(self.M, self.M))

    def solve(self, cond=LITERATURE, tol=1e-7, verbose=True, reuse=False):
        import pyamg
        from scipy.sparse.linalg import cg
        t0 = time.time()
        A = self.matrix(cond)
        if self.ml is None or not reuse:
            ml = pyamg.smoothed_aggregation_solver(A, symmetry="symmetric", max_coarse=500)
            self.ml = ml
        else:
            ml = self.ml
        it = [0]

        def cb(_):
            it[0] += 1
        x0 = self.x if (reuse and self.x is not None) else None
        x, flag = cg(A, self.rhs, x0=x0, rtol=tol, maxiter=400, M=ml.aspreconditioner(), callback=cb)
        if reuse:
            self.x = x
        relres = float(np.linalg.norm(self.rhs - A @ x) / np.linalg.norm(self.rhs))
        full = np.zeros(self.N)
        full[self.keep] = x[self.num[self.keep]]
        full[self.ai] = x[self.num[self.ai[0]]]
        V = np.full(self.seg.shape, np.nan, np.float32)
        V[self.node] = full
        info = {"nodes": self.M, "iterations": it[0], "relres": relres, "flag": flag,
                "seconds": time.time() - t0}
        if verbose:
            print(f"  {self.M} nodes, {it[0]} CG iterations, relative residual {relres:.1e}, "
                  f"{info['seconds']:.0f} s")
        return V, info


def fov_plane(seg, mri):
    """The bottom of the original MRI's field of view, as a plane z = a x + b y + c in voxels.

    The paper extended each clinical MRI to the neck by pasting a standard head below it
    (Methods, General procedure), except for P04 and P06. The data set does not mark the pasted
    voxels, but each subject's MRI (``P*mri.nii``) is zero below its own field of view while the
    segmentation goes on. Per column (x, y) the lowest voxel with a non-zero MRI value is taken
    where the head goes on below it; a plane is fitted to these by least squares, dropping
    columns more than three median absolute residuals (+1 voxel) off, five times (a standard
    robust fit; the residuals are printed in the notebook). Returns the coefficients (a, b, c),
    the number of columns used, the fraction kept and the median absolute residual in voxels;
    None for the coefficients when fewer than 50 columns have head below the MRI (no extension).
    """
    nz = mri != 0
    has = nz.any(2)
    zmin = nz.argmax(2)
    X, Y = np.nonzero(has)
    Z = zmin[X, Y]
    cont = (Z > 0) & (seg[X, Y, np.maximum(Z - 1, 0)] > 0)
    x, y, z = X[cont], Y[cont], Z[cont]
    if len(z) < 50:
        return None, int(len(z)), np.nan, np.nan
    A = np.c_[x, y, np.ones_like(x)].astype(float)
    keep = np.ones(len(z), bool)
    for _ in range(5):
        c, *_ = np.linalg.lstsq(A[keep], z[keep], rcond=None)
        res = z - A @ c
        keep = np.abs(res) < 3 * np.median(np.abs(res[keep])) + 1
    return tuple(float(v) for v in c), int(len(z)), float(keep.mean()), \
        float(np.median(np.abs(res[keep])))


def truncate(seg, plane):
    """RMcut (Table 1, "truncated at the bottom of the skull due to the limited FOV of the
    clinical MRI scans"): every voxel below the field-of-view plane (fov_plane) is set to 0
    (outside the head). Conducting voxels left without a path to the pads (6-connected, as the
    solver's stencil) are also set to 0, so that the model has one conducting body."""
    a, b, c = plane
    x, y, z = np.ogrid[:seg.shape[0], :seg.shape[1], :seg.shape[2]]
    out = seg.copy()
    out[z < a * x + b * y + c] = 0
    cond = np.isin(out, list(LITERATURE) + [1])
    lab, _ = ndimage.label(cond)
    pads = np.unique(lab[out == 1])
    out[cond & ~np.isin(lab, pads[pads > 0])] = 0
    return out


def solve(seg, cond=LITERATURE, zooms=(1.0, 1.0, 1.0), tol=1e-7, verbose=True):
    """One solve of a Model (see Model)."""
    return Model(seg, zooms).solve(cond, tol=tol, verbose=verbose)


class BrainReader:
    """Model potentials at electrodes: "the voltages on the FEM nodes at the brain that are
    closest to the electrodes were read out" (Methods, General procedure). Brain is gray and
    white matter (labels 7 and 6)."""

    def __init__(self, seg):
        self.vox = np.argwhere((seg == 6) | (seg == 7))
        self.tree = cKDTree(self.vox)

    def nearest(self, ijk):
        _, k = self.tree.query(ijk)
        return self.vox[k]

    def read(self, V, ijk):
        return V[tuple(self.nearest(ijk).T)].astype(float) * 1e3  # mV


def fit_affine(d, robust=True, k=3.0, iters=5):
    """Least-squares affine from voxel coordinates to the MNI coordinates of the same electrodes.
    The data set gives both for each localized electrode but not the transform; an assumption
    used to carry positions between subjects (individual-anatomy-matters). With ``robust``,
    electrodes more than ``k`` times the median residual off are dropped and the fit repeated
    ``iters`` times (a standard robust fit, chosen after the verifier found one P06 electrode
    40.5 mm off the plain fit). Returns the 4 x 3 matrix A ([vx, vy, vz, 1] @ A = MNI), the
    residuals (mm) of all electrodes with both coordinates, and which of them were kept."""
    ok = d[["mx", "vx"]].notna().all(axis=1).values
    X = np.c_[d[["vx", "vy", "vz"]].values, np.ones(len(d))]
    Y = d[["mx", "my", "mz"]].values
    keep = ok.copy()
    for _ in range(iters if robust else 1):
        A, *_ = np.linalg.lstsq(X[keep], Y[keep], rcond=None)
        resid = np.linalg.norm(X @ A - Y, axis=1)
        if robust:
            keep = ok & (resid <= k * np.median(resid[keep]))
    return A, resid[ok], keep[ok]


def mni_to_voxel(A, mni, base=1):
    """Invert fit_affine: voxel indices (counted from 0) of MNI positions."""
    M = np.c_[A[:3].T, A[3]]
    return np.linalg.solve(M[:, :3], (np.asarray(mni) - M[:, 3]).T).T - base
