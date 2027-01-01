"""Loading and measures for Mascalchi et al. (2018) on OPENNEURO:ds001378, snapshot 00003.

One session goes T1 -> segmentation -> regions; DWI -> affine correction -> brain mask -> RESTORE -> indices;
regions -> b0 space -> normalized histograms. "M1" to "M7" are the shared methods of the claims file
(claims/mascalchi-2018.yaml), which cites the paper for each. Where each parameter comes from:

- Segmentation: the paper used FreeSurfer 5.3 with manual edits (Methods, Gray and white matter segmentation; S1
  Appendix). It cannot be installed in a locked Python environment, so SynthSeg 1.0 (Billot et al. 2023), a network
  that outputs FreeSurfer's label scheme, stands in for it: a substitution, with no manual edits. Its published
  weights are read at a pinned commit, and its network, preprocessing and largest-component cleaning are
  re-implemented here in torch from its source at that commit, with its averaging over the mirrored image done only
  in a box around the brainstem and cerebellum (time).
- Head motion and eddy currents: each diffusion volume to the b0 image, affine with 12 degrees of freedom
  (Methods, DTI processing), minimising FLIRT's default cost, the correlation ratio (a standard choice, M2), with
  trilinear resampling (the default of FSL's eddy_correct, a standard choice).
- Brain mask: the BET algorithm of Smith (2002), re-implemented, at its default threshold 0.5 (standard choice, M2).
- Tensor: RESTORE of Chang et al. (2005), re-implemented, with its 3 sigma outlier rule. The noise level is
  estimated from the session's own residuals (a choice, M2), see `noise_sigma`.
- T1 to b0: affine with 12 degrees of freedom, correlation ratio (Methods, Histogram analysis, paragraph 1; M4).
- Histograms: bin widths from the legend of Figure 3, centres as read by the claims file (M5).
"""
import gzip
import hashlib
import io
import json
import time
import urllib.request

import h5py
import nibabel as nib
import numba as nb
import numpy as np
import pandas as pd
import torch
import torch.nn.functional as F
from scipy import ndimage as ndi
from scipy.optimize import minimize
from scipy.stats import mannwhitneyu

DATASET, TAG = "ds001378", "00003"
SYNTHSEG = "https://raw.githubusercontent.com/BBillot/SynthSeg/2a2aa3bbfccb83f8253a51ca8b329b9938a2646d"
INDICES = ["MD", "FA", "AD", "RD", "MO"]
METRICS = ["median", "peak location", "peak height"]
REGIONS = ["cerebrum", "brainstem-cerebellum"]


# --- reading -----------------------------------------------------------------

def fetch(url, data=None, tries=5):
    """The bytes at a URL, in memory."""
    for k in range(tries):
        try:
            head = {"Content-Type": "application/json"} if data else {}
            return urllib.request.urlopen(urllib.request.Request(url, data, head), timeout=90).read()
        except Exception as e:  # a dropped connection or a busy server: try again
            err = e
            time.sleep(2 * k + 1)
    raise err


def list_files():
    """{path: record} of the pinned snapshot; each record has the file's size, id (checksum) and pinned url."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed directory id urls } } }'
         % (DATASET, TAG))
    out = json.loads(fetch("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode()))
    return {f["filename"]: dict(f, url=f["urls"][0]) for f in out["data"]["snapshot"]["files"] if not f["directory"]}


def read_image(rec):
    """A NIfTI file as (float32 array in its stored voxel order, affine, zooms), its MD5 checked against its id."""
    raw = fetch(rec["url"])
    assert hashlib.md5(raw).hexdigest() in rec["id"], rec["filename"]
    im = nib.Nifti1Image.from_bytes(gzip.decompress(raw))
    return np.asanyarray(im.dataobj).astype("f4"), im.affine, np.array(im.header.get_zooms()[:3], float)


def read_table(rec):
    """A bval or bvec file."""
    return np.array([[float(x) for x in l.split()] for l in fetch(rec["url"]).decode().strip().splitlines()])


# --- segmentation (SynthSeg 1.0) ---------------------------------------------

# FreeSurfer labels of each region (M1). Brainstem 16; cerebellum WM 7, 46 and cortex 8, 47.
BC = [16, 7, 46, 8, 47]
CORTEX_WM = [2, 41, 3, 42]
# thalamus, caudate, putamen, pallidum, hippocampus, amygdala, accumbens, ventral diencephalon: reading (a) only
DEEP = [10, 49, 11, 50, 12, 51, 13, 52, 17, 53, 18, 54, 26, 58, 28, 60]
LEFT = [2, 3, 4, 5, 7, 8, 10, 11, 12, 13, 17, 18, 26, 28]
RIGHT = [41, 42, 43, 44, 46, 47, 49, 50, 51, 52, 53, 54, 58, 60]


class SynthSeg:
    """SynthSeg 1.0: weights and label tables from its repository at a pinned commit."""

    def __init__(self):
        raw = fetch(SYNTHSEG + "/models/synthseg_1.0.h5")
        self.md5 = hashlib.md5(raw).hexdigest()
        self.w = {}

        def add(name, o):
            if hasattr(o, "shape"):
                a = np.array(o, dtype="f4")
                if name.endswith("kernel:0"):
                    a = np.ascontiguousarray(a.transpose(4, 3, 0, 1, 2))
                a = torch.from_numpy(a)
                self.w[name.split("/")[0], name.split("/")[-1][:-2]] = (
                    a.to(memory_format=torch.channels_last_3d) if a.ndim == 5 else a)       # a little faster
        h5py.File(io.BytesIO(raw)).visititems(add)
        tab = f"{SYNTHSEG}/data/labels_classes_priors/synthseg_" + "%s.npy"
        labels, topo = (np.load(io.BytesIO(fetch(tab % n))) for n in ("segmentation_labels", "topological_classes"))
        # the network's 32 outputs are the sorted unique labels
        self.labels, first = np.unique(labels, return_index=True)
        self.topology = topo[first]
        twin = dict(zip(LEFT, RIGHT)) | dict(zip(RIGHT, LEFT))
        self.mirror = [int(np.flatnonzero(self.labels == twin.get(int(l), int(l)))[0]) for l in self.labels]

    def _conv(self, x, n):
        return F.elu_(F.conv3d(x, self.w[n, "kernel"], self.w[n, "bias"], padding=1))

    def _bn(self, x, n):
        w = self.w
        return F.batch_norm(x, w[n, "moving_mean"], w[n, "moving_variance"], w[n, "gamma"], w[n, "beta"], False, eps=1e-3)

    @torch.inference_mode()
    def posteriors(self, x):
        skips = []
        x = torch.from_numpy(x)[None, None]
        for l in range(5):
            x = self._conv(self._conv(x, f"unet_conv_downarm_{l}_0"), f"unet_conv_downarm_{l}_1")
            if l < 4:
                skips.append(x)
            x = self._bn(x, f"unet_bn_down_{l}")
            if l < 4:
                x = F.max_pool3d(x, 2)
        for l in range(4):
            x = torch.cat([skips.pop(), F.interpolate(x, scale_factor=2, mode="nearest")], 1)
            x = self._conv(self._conv(x, f"unet_conv_uparm_{5 + l}_0"), f"unet_conv_uparm_{5 + l}_1")
            x = self._bn(x, f"unet_bn_up_{l}")
        x = torch.softmax(F.conv3d(x, self.w["unet_likelihood", "kernel"], self.w["unet_likelihood", "bias"]), 1)[0]
        x = x.numpy()
        side = float(np.exp(-2.0) / (1 + 2 * np.exp(-2.0)))        # the posteriors' Gaussian blur, sigma 0.5 voxel
        for c in range(len(x)):
            x[c] = ndi.convolve1d(ndi.convolve1d(ndi.convolve1d(x[c], [side, 1 - 2 * side, side], 0, mode="constant"),
                                                 [side, 1 - 2 * side, side], 1, mode="constant"),
                                  [side, 1 - 2 * side, side], 2, mode="constant")
        return x

    def segment(self, t1, affine):
        """FreeSurfer-style labels on the T1 image's own voxel grid (1 mm): with the mirrored pass, and (for a variant)
        from the single pass alone."""
        orient = nib.io_orientation(affine)
        im = nib.apply_orientation(t1, orient)
        lo, hi = np.percentile(im, [0.5, 99.5])
        x = ((np.clip(im, lo, hi) - lo) / (hi - lo)).astype("f4")
        # the head's bounding box, padded to a multiple of 32, to save time (the image around it is empty)
        head = ndi.binary_opening(x[::2, ::2, ::2] > 0.1, iterations=2)
        box = [(max(0, 2 * s.start - 6), min(n, 2 * s.stop + 6)) for s, n in zip(ndi.find_objects(largest(head).astype(int))[0], x.shape)]
        box = [fit_32(a, b, n) for (a, b), n in zip(box, x.shape)]
        cut = tuple(slice(max(a, 0), min(b, n)) for (a, b), n in zip(box, x.shape))
        pad = [(max(-a, 0), max(b - n, 0)) for (a, b), n in zip(box, x.shape)]
        x = np.ascontiguousarray(np.pad(x[cut], pad))
        p = self.posteriors(x)
        # SynthSeg averages the posteriors of the image and of its mirror image. To save time the second pass covers only
        # a box around the brainstem and cerebellum (24 mm margin; the average is taken 8 mm inside the box's edge).
        where = ndi.find_objects(largest(np.isin(self.labels[p.argmax(0)], BC)).astype(int))[0]
        b = []
        for w, n in zip(where, x.shape):
            lo, hi = max(w.start - 24, 0) // 16 * 16, min(w.stop + 24, n)
            size = min(int(np.ceil((hi - lo) / 32)) * 32, n)
            b.append(slice(min(lo, n - size), min(lo, n - size) + size))
        finish = lambda p: self._labels_from(p, pad, cut, im.shape, orient)
        single = finish(p.copy())
        q = self.posteriors(np.ascontiguousarray(x[tuple(b)][::-1]))[self.mirror][:, ::-1]
        inner = [slice(8 * (w.start > 0), w.stop - w.start - 8 * (w.stop < n)) for w, n in zip(b, x.shape)]
        outer = tuple(slice(w.start + i.start, w.start + i.stop) for w, i in zip(b, inner))
        p[(slice(None), *outer)] = (p[(slice(None), *outer)] + q[(slice(None), *inner)]) / 2
        return finish(p), single

    def _labels_from(self, p, pad, cut, shape, orient):
        """SynthSeg's cleaning: the largest component of the whole and of each topological class, then the best label."""
        p[1:] *= largest(p[1:].sum(0) > 0.25)
        for c in np.unique(self.topology)[1:]:
            idx = np.flatnonzero(self.topology == c)
            keep = largest((p[idx] > 0.25).any(0))
            for i in idx:
                p[i] *= keep
        seg = self.labels[p.argmax(0)]
        seg = seg[tuple(slice(a, s - b) for (a, b), s in zip(pad, seg.shape))]
        full = np.zeros(shape, "i2")
        full[cut] = seg
        return nib.apply_orientation(full, nib.orientations.ornt_transform(nib.io_orientation(np.eye(4)), orient))


def fit_32(a, b, n):
    """An interval around [a, b) whose length is a multiple of 32; it may leave [0, n) only if n is too short."""
    size = int(np.ceil((b - a) / 32) * 32)
    a = a - (size - (b - a)) // 2
    if size <= n:
        a = min(max(a, 0), n - size)
    return a, a + size


def largest(mask):
    """The largest connected component of a mask."""
    lab, n = ndi.label(mask)
    return mask if n < 2 else lab == 1 + np.argmax(np.bincount(lab.ravel())[1:])


# --- affine registration with the correlation ratio (FLIRT's default cost) -----

@nb.njit(cache=True, fastmath=True, nogil=True)
def trilinear(v, x, y, z):
    i, j, k = int(np.floor(x)), int(np.floor(y)), int(np.floor(z))
    nx, ny, nz = v.shape
    if i < 0 or j < 0 or k < 0 or i >= nx or j >= ny or k >= nz or x > nx - 1 or y > ny - 1 or z > nz - 1:
        return 0.0
    fx, fy, fz = x - i, y - j, z - k
    i1, j1, k1 = min(i + 1, nx - 1), min(j + 1, ny - 1), min(k + 1, nz - 1)
    c00 = v[i, j, k] * (1 - fz) + v[i, j, k1] * fz
    c01 = v[i, j1, k] * (1 - fz) + v[i, j1, k1] * fz
    c10 = v[i1, j, k] * (1 - fz) + v[i1, j, k1] * fz
    c11 = v[i1, j1, k] * (1 - fz) + v[i1, j1, k1] * fz
    return (c00 * (1 - fy) + c01 * fy) * (1 - fx) + (c10 * (1 - fy) + c11 * fy) * fx


@nb.njit(cache=True, fastmath=True, nogil=True)
def corr_ratio(bins, pts, nbins, test, A, edge):
    """1 minus the correlation ratio: the variance of the test image left within bins of the reference intensity.
    Points near the edge of the test image's field of view count less, as in FLIRT's smoothed cost."""
    n, s, ss = np.zeros(nbins), np.zeros(nbins), np.zeros(nbins)
    hi = (test.shape[0] - 1.0, test.shape[1] - 1.0, test.shape[2] - 1.0)
    for m in range(len(bins)):
        x = A[0, 0] * pts[m, 0] + A[0, 1] * pts[m, 1] + A[0, 2] * pts[m, 2] + A[0, 3]
        y = A[1, 0] * pts[m, 0] + A[1, 1] * pts[m, 1] + A[1, 2] * pts[m, 2] + A[1, 3]
        z = A[2, 0] * pts[m, 0] + A[2, 1] * pts[m, 1] + A[2, 2] * pts[m, 2] + A[2, 3]
        d = min(min(x, hi[0] - x) / edge[0], min(y, hi[1] - y) / edge[1], min(z, hi[2] - z) / edge[2])
        if d <= 0:
            continue
        w = min(d, 1.0)
        t = trilinear(test, x, y, z)
        b = bins[m]
        n[b] += w
        s[b] += w * t
        ss[b] += w * t * t
    N = n.sum()
    if N < 0.2 * len(bins):
        return 1.0
    within = 0.0
    for b in range(nbins):
        if n[b] > 2:
            within += ss[b] - s[b] ** 2 / n[b]
    return within / (ss.sum() - s.sum() ** 2 / N)


def affine_from(p, centre):
    """Twelve parameters (rotations, translations in mm, scales, skews, in units of FLIRT's tolerances) about a
    centre, as a 4 by 4 matrix in mm."""
    r = p[:3] * 0.005
    c, s = np.cos(r), np.sin(r)
    R = (np.array([[1, 0, 0], [0, c[0], s[0]], [0, -s[0], c[0]]]) @ np.array([[c[1], 0, -s[1]], [0, 1, 0], [s[1], 0, c[1]]])
         @ np.array([[c[2], s[2], 0], [-s[2], c[2], 0], [0, 0, 1]]))
    K = np.eye(3)
    K[0, 1], K[0, 2], K[1, 2] = p[9:12] * 0.001
    M = np.eye(4)
    M[:3, :3] = R @ K @ np.diag(1 + p[6:9] * 0.002)
    M[:3, 3] = p[3:6] * 0.2 + centre - M[:3, :3] @ centre
    return M


def register(ref, ref_vox, test, test_vox, start=np.eye(4), offsets=((0, 0, 0, 0),), pool=None):
    """The 12-parameter affine (mm of ref -> mm of test, mm being voxel index times voxel size) that minimises the
    correlation ratio, by Powell's method, coarse to fine (8, 4, 2 mm). `start` maps the same way. As FLIRT does, the
    coarse level fits a rigid movement only, from each of several starting positions (`offsets`: a nodding angle in
    degrees and a shift in mm), and the better ones go on to the affine; the lowest cost wins. Returns affine, cost."""
    fg = ref > 0.1 * np.percentile(ref, 99)
    centre = np.array(ndi.center_of_mass(fg)) * ref_vox
    lo, hi = np.percentile(ref, [0.1, 99.9])
    to_vox = np.diag([*1 / test_vox, 1.0])

    def level(scale):
        blur = lambda v, vox: ndi.gaussian_filter(v, np.sqrt(np.maximum(scale ** 2 - vox ** 2, 0)) / 2.355, output="f4")
        r, t = blur(ref, ref_vox), blur(test, test_vox)
        step = np.maximum(np.round(scale / ref_vox), 1).astype(int)
        grid = np.stack(np.meshgrid(*[np.arange(s // 2, n, s) for s, n in zip(step, ref.shape)], indexing="ij"), -1).reshape(-1, 3)
        if len(grid) > 150_000:                       # a fixed, regular subset of the finest grid, for speed
            grid = grid[::len(grid) // 150_000 + 1]
        nbins = int(256 / scale)
        bins = np.clip((r[tuple(grid.T)] - lo) / (hi - lo) * nbins, 0, nbins - 1).astype("i4")
        pts = grid * ref_vox
        return lambda p: corr_ratio(bins, pts, nbins, t, to_vox @ start @ affine_from(p, centre), scale / test_vox)

    def descend(cost, p, free, step, rounds):
        f = lambda q: cost(np.r_[q, p[free:]])
        out = minimize(f, p[:free], method="Powell",
                       options=dict(xtol=0.2, ftol=1e-5, maxiter=rounds, direc=np.eye(free) * step))
        return np.r_[out.x, p[free:]], float(out.fun)

    run = pool.map if pool else map
    coarse, middle, begin = level(8), level(4), []
    for nod, *move in offsets:
        p = np.zeros(12)
        p[0], p[3:6] = np.radians(nod) / 0.005, np.array(move) / 0.2
        begin.append(p)
    tried = sorted(run(lambda p: descend(coarse, p, 6, 4, 6), begin), key=lambda x: x[1])[:3]
    tried = run(lambda x: descend(middle, descend(middle, x[0], 6, 1, 3)[0], 12, 1, 6), tried)
    best, _ = min(tried, key=lambda x: x[1])
    best, cost = descend(level(2), best, 12, 1, 3)
    return start @ affine_from(best, centre), cost


# starting positions for the T1 image, which was not acquired in the b0 image's exact position
T1_STARTS = ((0, 0, 0, 0), (10, 0, 0, 0), (-10, 0, 0, 0), (0, 0, 0, 12), (0, 0, 0, -12))


@nb.njit(cache=True, fastmath=True, nogil=True)
def resample(v, A, shape, nearest):
    """v at A @ (voxel of the output grid); zero outside v."""
    out = np.zeros(shape, v.dtype)
    for i in range(shape[0]):
        for j in range(shape[1]):
            for k in range(shape[2]):
                x = A[0, 0] * i + A[0, 1] * j + A[0, 2] * k + A[0, 3]
                y = A[1, 0] * i + A[1, 1] * j + A[1, 2] * k + A[1, 3]
                z = A[2, 0] * i + A[2, 1] * j + A[2, 2] * k + A[2, 3]
                if nearest:
                    a, b, c = int(np.floor(x + 0.5)), int(np.floor(y + 0.5)), int(np.floor(z + 0.5))
                    if 0 <= a < v.shape[0] and 0 <= b < v.shape[1] and 0 <= c < v.shape[2]:
                        out[i, j, k] = v[a, b, c]
                else:
                    out[i, j, k] = trilinear(v, x, y, z)
    return out


def vox(z):
    return np.diag([*z, 1.0])


def rotation_of(A):
    """The rotational part of an affine, (A A')^(-1/2) A (finite strain)."""
    U, _, Vt = np.linalg.svd(A[:3, :3])
    return U @ Vt


# --- brain mask (BET) ----------------------------------------------------------

def icosphere(n=4):
    g = (1 + 5 ** 0.5) / 2
    v = np.array([[-1, g, 0], [1, g, 0], [-1, -g, 0], [1, -g, 0], [0, -1, g], [0, 1, g], [0, -1, -g], [0, 1, -g],
                  [g, 0, -1], [g, 0, 1], [-g, 0, -1], [-g, 0, 1]], float)
    f = np.array([[0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11], [1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6],
                  [7, 1, 8], [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9], [4, 9, 5], [2, 4, 11], [6, 2, 10],
                  [8, 6, 7], [9, 8, 1]])
    v /= np.linalg.norm(v[0])
    for _ in range(n):
        e = np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1)
        u, inv = np.unique(e, axis=0, return_inverse=True)
        mid = v[u].mean(1)
        mid /= np.linalg.norm(mid, axis=1, keepdims=True)
        a, b, c = len(v) + inv.reshape(3, -1)
        f = np.concatenate([np.stack(t, 1) for t in ((f[:, 0], a, c), (f[:, 1], b, a), (f[:, 2], c, b), (a, b, c))])
        v = np.concatenate([v, mid])
    return v, f


@nb.njit(cache=True, nogil=True)
def bet_surface(im, zooms, p, f, neighbour, first, t2, t, tm, bt, E, Fc, iters):
    """The surface's iterations: smoothing along and across it, and the intensity term along the inward normal, looking
    20 mm in for the lowest intensity and 10 mm in for the highest."""
    nv = len(p)
    n = np.zeros((nv, 3))
    l = 0.0
    for it in range(iters):
        n[:] = 0
        for k in range(len(f)):
            a, b, c = f[k, 0], f[k, 1], f[k, 2]
            u, v = p[b] - p[a], p[c] - p[a]
            w = np.array([u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]])
            n[a] += w
            n[b] += w
            n[c] += w
        if it % 50 == 0:
            l = 0.0
            for i in range(nv):
                for q in range(first[i], first[i + 1]):
                    l += np.sqrt(((p[i] - p[neighbour[q]]) ** 2).sum())
            l /= first[nv]
        new = np.empty_like(p)
        for i in range(nv):
            normal = n[i] / (np.sqrt((n[i] ** 2).sum()) + 1e-12)
            s = np.zeros(3)
            for q in range(first[i], first[i + 1]):
                s += p[neighbour[q]]
            s = s / (first[i + 1] - first[i]) - p[i]
            sn = (s * normal).sum()
            st = s - sn * normal
            f2 = (1 + np.tanh(Fc * (2 * abs(sn) / l ** 2 - E))) / 2
            low, high = tm, t
            for mm in range(21):
                x = int(np.rint((p[i, 0] - mm * normal[0]) / zooms[0]))
                y = int(np.rint((p[i, 1] - mm * normal[1]) / zooms[1]))
                z = int(np.rint((p[i, 2] - mm * normal[2]) / zooms[2]))
                inside = 0 <= x < im.shape[0] and 0 <= y < im.shape[1] and 0 <= z < im.shape[2]
                val = im[x, y, z] if inside else 0.0
                low = min(low, val)
                if mm <= 10:
                    high = max(high, val)
            low, high = max(low, t2), min(high, tm)
            f3 = 2 * (low - ((high - t2) * bt + t2)) / (high - t2)
            new[i] = p[i] + 0.5 * st + (f2 * sn + 0.05 * f3 * l) * normal
        p = new
    return p


def bet(im, zooms, frac=0.5, iters=1000):
    """The brain extraction tool's surface model (Smith 2002, Hum Brain Mapp 17:143), as a mask."""
    v, f = icosphere()
    e = np.unique(np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1), axis=0)
    e = np.concatenate([e, e[:, ::-1]])
    deg = np.bincount(e[:, 0])
    t2, t98 = np.percentile(im, [2, 98])
    t = t2 + 0.1 * (t98 - t2)
    above = im > t
    w = np.where(above, np.minimum(im, t98) - t2, 0)
    com = np.array(ndi.center_of_mass(w)) * zooms
    radius = (3 * above.sum() * np.prod(zooms) / (4 * np.pi)) ** (1 / 3)
    xyz = np.stack(np.meshgrid(*[np.arange(n) * z for n, z in zip(im.shape, zooms)], indexing="ij"), -1)
    tm = np.median(im[(((xyz - com) ** 2).sum(-1) < radius ** 2) & (im > t2) & (im < t98)])
    E, Fc = (1 / 3.33 + 1 / 10) / 2, 6 / (1 / 3.33 - 1 / 10)
    p = com + v * radius / 2
    tri = p[f]
    fn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    if (fn * (tri.mean(1) - com)).sum() < 0:                          # make the triangles' normals point outwards
        f = f[:, ::-1]
    order = np.argsort(e[:, 0], kind="stable")
    p = bet_surface(np.ascontiguousarray(im, "f4"), zooms.astype(float), p, np.ascontiguousarray(f), e[order, 1],
                    np.r_[0, np.cumsum(deg)], t2, t, tm, frac, E, Fc, iters)
    # fill the surface: sample each triangle finely, then fill the hole
    a = np.array([(i / 12, j / 12, 1 - (i + j) / 12) for i in range(13) for j in range(13 - i)])
    q = np.rint(np.einsum("pk,tkd->tpd", a, p[f]).reshape(-1, 3) / zooms).astype(int) + 1
    shell = np.zeros(np.array(im.shape) + 2, bool)
    q = q[((q >= 0) & (q < shell.shape)).all(1)]
    shell[tuple(q.T)] = True
    shell[:, :, 0] = shell[:, :, 0] | ndi.binary_fill_holes(shell[:, :, 1])   # the field of view can cut the surface
    shell[:, :, -1] = shell[:, :, -1] | ndi.binary_fill_holes(shell[:, :, -2])
    return ndi.binary_fill_holes(shell)[1:-1, 1:-1, 1:-1]


# --- tensor: RESTORE -------------------------------------------------------------

@nb.njit(cache=True)
def nlls(s, X, w, p):
    """Levenberg-Marquardt for s = exp(X p), weights w; returns the parameters (log S0 and the tensor)."""
    n, m = X.shape
    lam = 1e-3
    f = np.exp(np.minimum(X @ p, 50.0))
    cost = (w * (s - f) ** 2).sum()
    for it in range(60):
        H, g = np.zeros((m, m)), np.zeros(m)
        for i in range(n):
            if w[i] == 0:
                continue
            r = s[i] - f[i]
            for a in range(m):
                ja = f[i] * X[i, a]
                g[a] += w[i] * ja * r
                for b in range(a + 1):
                    H[a, b] += w[i] * ja * f[i] * X[i, b]
        for a in range(m):
            for b in range(a):
                H[b, a] = H[a, b]
        better = False
        for k in range(12):
            K = H.copy()
            for a in range(m):
                K[a, a] += lam * H[a, a] + 1e-12 * H[0, 0] + 1e-30
            if not np.isfinite(K).all() or not np.isfinite(g).all():
                break
            new = p + np.linalg.solve(K, g)
            fn = np.exp(np.minimum(X @ new, 50.0))
            c = (w * (s - fn) ** 2).sum()
            if c <= cost:
                better = True
                break
            lam *= 10
        if not better:
            break
        done = cost - c <= 1e-9 * cost
        p, f, cost, lam = new, fn, c, lam / 10
        if done:
            break
    return p


@nb.njit(cache=True)
def wls(s, X):
    """Weighted linear fit of the log signal (two passes), the starting point and a variant."""
    y = np.log(np.maximum(s, 1e-3))
    w = np.maximum(s, 1e-3) ** 2
    for _ in range(2):
        XW = X * w.reshape(-1, 1)
        p = np.linalg.solve(XW.T @ X + 1e-9 * np.eye(X.shape[1]), XW.T @ y)
        w = np.exp(2 * np.minimum(X @ p, 12.0))
    return p


@nb.njit(cache=True)
def restore(s, X, sigma):
    """RESTORE (Chang et al. 2005, Magn Reson Med 53:1088). Returns the parameters and the number of points left out
    (-1: too few points would remain, and the first fit is kept)."""
    n, m = X.shape
    first = nlls(s, X, np.ones(n), wls(s, X))
    r = s - np.exp(X @ first)
    if (np.abs(r) <= 3 * sigma).all():
        return first, 0
    p = first
    for _ in range(50):                       # iterative reweighting, Geman-McClure weights
        c = 1.4826 * np.median(np.abs(r - np.median(r)))
        w = 1 / (r ** 2 + c ** 2 + 1e-12)
        new = nlls(s, X, w / w.max(), p)
        r = s - np.exp(X @ new)
        moved = np.abs(new - p).max()
        p = new
        if moved < 1e-4:
            break
    keep = np.abs(r) <= 3 * sigma
    Xk = X[keep]
    if keep.sum() < m + 1 or np.linalg.cond(Xk) > 1e3 or not keep[0]:
        return first, -1
    return nlls(s, X, keep.astype(np.float64), p), int(n - keep.sum())


@nb.njit(parallel=True, cache=True)
def fit_all(S, X, sigma, how):
    """Every row of S; how: 0 RESTORE, 1 weighted linear. sigma: one value."""
    P, out = np.zeros((len(S), X.shape[1])), np.zeros(len(S), np.int64)
    for v in nb.prange(len(S)):
        s = S[v].astype(np.float64)
        if how == 0:
            P[v], out[v] = restore(s, X, sigma)
        else:
            P[v] = wls(s, X)
    return P, out


def design(bval, bvec):
    """log S0 and the six tensor elements in 10^-3 mm2/s (b in 10^3 s/mm2)."""
    x, y, z = bvec
    b = bval / 1000
    return np.stack([np.ones_like(b), -b * x * x, -b * y * y, -b * z * z, -2 * b * x * y, -2 * b * x * z, -2 * b * y * z], 1)


def noise_sigma(S, X):
    """The noise level from the session's own residuals: for each voxel the residual standard deviation of a weighted
    linear fit, sum of squares over (measurements - 7); then the median over voxels, corrected for the median of a
    chi-square. One b0 image leaves no repeat to estimate it from, and the median over voxels is hardly moved by the
    minority of voxels with outliers."""
    from scipy.stats import chi2
    P, _ = fit_all(S, X, 1.0, 1)
    r2 = ((S - np.exp(np.minimum(P @ X.T, 12))) ** 2).sum(1)
    dfree = S.shape[1] - 7
    return float(np.sqrt(np.median(r2) / chi2.median(dfree)))


def indices_of(P):
    """MD, FA, AD, RD (10^-3 mm2/s) and MO from the fitted parameters (M3)."""
    D = np.empty((len(P), 3, 3))
    for k, (a, b) in enumerate([(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)], 1):
        D[:, a, b] = D[:, b, a] = P[:, k]
    l = np.linalg.eigvalsh(D)[:, ::-1]
    md = l.mean(1)
    dev = l - md[:, None]
    norm = np.sqrt((dev ** 2).sum(1))
    with np.errstate(all="ignore"):
        fa = np.sqrt(1.5) * norm / np.sqrt((l ** 2).sum(1))
        mo = 3 * np.sqrt(6) * np.prod(dev / norm[:, None], axis=1)
    return dict(MD=md, FA=np.nan_to_num(fa), AD=l[:, 0], RD=l[:, 1:].mean(1), MO=np.nan_to_num(np.clip(mo, -1, 1)))


# --- histograms (M5) ------------------------------------------------------------

CENTRES = {"MD": np.linspace(0, 5, 100), "AD": np.linspace(0, 5, 100), "RD": np.linspace(0, 5, 100),
           "FA": np.linspace(0, 1, 34), "MO": np.linspace(-1, 1, 25)}


def histogram(x, index):
    """Voxel fractions in bins centred on CENTRES; values beyond the ends go to the end bins (standard choice)."""
    c = CENTRES[index]
    k = np.clip(np.rint((x - c[0]) / (c[1] - c[0])), 0, len(c) - 1).astype(int)
    return np.bincount(k, minlength=len(c)) / len(x)


def three_metrics(x, index):
    h = histogram(x, index)
    return float(np.median(x)), float(CENTRES[index][h.argmax()]), float(h.max()), h


# --- statistics (M6) --------------------------------------------------------------

def holm(p):
    """Holm-Bonferroni adjusted p-values."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    adj = np.minimum(np.maximum.accumulate(p[o] * (len(p) - np.arange(len(p)))), 1)
    out = np.empty_like(p)
    out[o] = adj
    return out


def mann_whitney(a, b):
    """Two-sided p: exact without ties, else the normal approximation with tie and continuity correction."""
    both = np.r_[a, b]
    if np.ptp(both) == 0:
        return 1.0
    ties = len(np.unique(both)) < len(both)
    return float(mannwhitneyu(a, b, alternative="two-sided", method="asymptotic" if ties else "exact").pvalue)


# --- one session --------------------------------------------------------------------

def correct_volumes(dwi, zooms, bvec, pool):
    """Each diffusion volume registered to the b0 image (volume 0) and resampled; the directions rotated."""
    b0 = np.ascontiguousarray(dwi[..., 0])
    out = [b0]
    g = [bvec[:, 0]]
    moves = []
    vols = [np.ascontiguousarray(dwi[..., i]) for i in range(1, dwi.shape[-1])]
    for i, (A, _) in enumerate(pool.map(lambda v: register(b0, zooms, v, zooms), vols)):
        out.append(resample(vols[i], np.linalg.inv(vox(zooms)) @ A @ vox(zooms), b0.shape, False))
        # A maps the b0 frame to the volume's; the head moved by its inverse, which turns the directions with it
        g.append(rotation_of(np.linalg.inv(A)) @ bvec[:, i + 1])
        moves.append(A)
    return np.stack(out, -1), np.stack(g, 1), moves


def air_sigma(d, brain):
    """A second estimate of the noise level, for the variant: the background of the diffusion-weighted volumes, far
    from the head, where magnitude noise is Rayleigh distributed (median 1.1774 sigma). It is that of the images
    before resampling."""
    head = ndi.binary_dilation(ndi.binary_fill_holes(ndi.gaussian_filter(d[..., 0], 2) > 0.05 * np.median(d[..., 0][brain])),
                               iterations=8)
    air = d[..., 1:][~head]
    air = air[air > 0]
    return float(np.median(air) / 1.1774) if len(air) > 1000 else np.nan


# The readings of the open details (M1, M4, M5), one at a time from the main one, then sensitivity variants that decide
# no outcome: (region labels and interpolation, voxels counted, tensor fit, BET threshold).
READINGS = {
    "main": ("a nearest", "a", "RESTORE", 0.5),
    "M1(b) no deep gray": ("b nearest", "a", "RESTORE", 0.5),
    "M4(b) trilinear": ("a trilinear", "a", "RESTORE", 0.5),
    "M5(b) tensor voxels": ("a nearest", "b", "RESTORE", 0.5),
    "M5(c) above zero": ("a nearest", "c", "RESTORE", 0.5),
}
VARIANTS = {
    "air noise level": ("a nearest", "a", "RESTORE, air sigma", 0.5),
    "BET 0.3": ("a nearest", "a", "RESTORE", 0.3),
    "BET 0.7": ("a nearest", "a", "RESTORE", 0.7),
    "weighted linear fit": ("a nearest", "a", "WLS", 0.5),
    "no mirrored pass": ("single pass", "a", "RESTORE", 0.5),
}


def counted(values, tensor, index, how):
    """The voxel values that enter a histogram and its median (M5). how: "a" every voxel of the region, zero where
    there is no tensor; "b" voxels with a tensor; "c" as (a) for FA and MO, values above zero for MD, AD and RD."""
    if how == "b":
        return values[tensor]
    x = np.where(tensor, values, 0)
    return x[x > 0] if how == "c" and index in ("MD", "AD", "RD") else x


def read_session(files, sub, ses):
    """The images and the gradient table of one examination."""
    rec = lambda kind, name: files[f"{sub}/{ses}/{kind}/{sub}_{ses}_{name}"]
    return (read_image(rec("anat", "T1w.nii.gz")), read_image(rec("dwi", "dwi.nii.gz")),
            read_table(rec("dwi", "dwi.bval"))[0], read_table(rec("dwi", "dwi.bvec")))


def run_session(data, net, pool):
    """One examination, from the images to the three metrics of every index, region and reading. Returns
    rows: [(reading, region, index, metric, value)]; hist: {(reading, region, index): histogram}; and what the checks
    print. A voxel has a tensor when it is in the brain mask and every volume has signal there after resampling."""
    (t1, at, zt), (d, ad, zd), bval, bvec = data
    assert len(bval) == bvec.shape[1] == d.shape[-1] and bval[0] == 0 and (bval[1:] == 1000).all()
    t1, b0 = np.ascontiguousarray(t1), np.ascontiguousarray(d[..., 0])
    seg, single = (np.ascontiguousarray(x) for x in net.segment(t1, at))
    brains = dict(zip((0.5, 0.3, 0.7), pool.map(lambda f: bet(b0, zd, f), (0.5, 0.3, 0.7))))
    brain = brains[0.5]
    start = vox(zt) @ np.linalg.inv(at) @ ad @ np.linalg.inv(vox(zd))         # the two images' common scanner frame
    A, cost = register(b0, zd, t1, zt, start, T1_STARTS, pool)
    to_t1 = np.linalg.inv(vox(zt)) @ A @ vox(zd)
    near = resample(seg, to_t1, b0.shape, True)
    sets = {"a nearest": (np.isin(near, CORTEX_WM + DEEP), np.isin(near, BC)),
            "b nearest": (np.isin(near, CORTEX_WM), np.isin(near, BC)),
            "a trilinear": tuple(resample(np.isin(seg, l).astype("f4"), to_t1, b0.shape, False) >= 0.5
                                 for l in (CORTEX_WM + DEEP, BC))}
    near_single = resample(single, to_t1, b0.shape, True)
    sets["single pass"] = np.isin(near_single, CORTEX_WM + DEEP), np.isin(near_single, BC)
    csf = ndi.binary_erosion(np.isin(near, [4, 43]))                           # inside the lateral ventricles, a check
    used = np.any([m for s in sets.values() for m in s] + [csf], axis=0)
    dc, g, moves = correct_volumes(d, zd, bvec, pool)
    X, S = design(bval, g), dc[used]
    signal = (S > 0).all(1)
    sigma, sigma_air = noise_sigma(S[signal & brain[used]], X), air_sigma(d, brain)
    values, left_out = {}, None
    for name, sg, how in (("RESTORE", sigma, 0), ("RESTORE, air sigma", sigma_air, 0), ("WLS", 1.0, 1)):
        P, n = fit_all(S, X, sg, how)
        values[name] = indices_of(P)
        left_out = n if name == "RESTORE" else left_out
    rows, hist = [], {}
    for reading, (regions, how, fit, threshold) in (READINGS | VARIANTS).items():
        tensor = signal & brains[threshold][used]
        for region, m in zip(REGIONS, sets[regions]):
            m = m[used]
            for index in INDICES:
                *three, h = three_metrics(counted(values[fit][index][m], tensor[m], index, how), index)
                hist[reading, region, index] = h
                rows += [(reading, region, index, metric, v) for metric, v in zip(METRICS, three)]
    # checks
    tensor = signal & brain[used]
    main = {r: m[used] for r, m in zip(REGIONS, sets["a nearest"])}
    v = values["RESTORE"]
    at_brain = np.argwhere(brain)[::97] * zd
    at_brain = np.c_[at_brain, np.ones(len(at_brain))]
    shift = lambda M: float(np.linalg.norm((at_brain @ M.T)[:, :3], axis=1).mean())
    aniso = np.flatnonzero(tensor & (v["FA"] > 0.4))[:3000]                    # do directions belong to their volumes?
    misfit = lambda Y: float(np.median(((S[aniso] - np.exp(np.minimum(fit_all(S[aniso], Y, 1.0, 1)[0] @ Y.T, 12))) ** 2).sum(1)))
    shifted = [misfit(design(bval, np.c_[g[:, :1], np.roll(g[:, 1:], k, axis=1)])) for k in range(1, len(bval) - 1)]
    info = dict(
        directions=len(bval) - 1, sigma=sigma, sigma_air=sigma_air, t1_cost=cost, t1_shift=shift(A - start),
        motion=float(np.mean([shift(M - np.eye(4)) for M in moves])), motion_max=max(shift(M - np.eye(4)) for M in moves),
        turn_max=max(float(np.degrees(np.arccos(min(1, (np.trace(rotation_of(M)) - 1) / 2)))) for M in moves),
        brain_ml=float(brain.sum() * np.prod(zd) / 1000), csf_md=float(np.median(v["MD"][csf[used] & tensor])),
        misfit_true=misfit(X), misfit_shifted=min(shifted),
        **{f"{w} {r}": x for r, m in main.items() for w, x in (
            ("voxels", int(m.sum())), ("no tensor", float(1 - tensor[m].mean())),
            ("outliers", float((left_out[m & tensor] != 0).mean())), ("refit failed", float((left_out[m & tensor] < 0).mean())),
            ("negative", float((v["RD"][m & tensor] <= 0).mean())), ("MD > 5", float((v["MD"][m & tensor] > 5).mean())))})
    labels, n = np.unique(seg, return_counts=True)
    some = np.flatnonzero(main["brainstem-cerebellum"] & tensor)
    some = some[::max(1, len(some) // 1500)]                                   # voxels for the check against dipy
    sample = dict(S=S[some], bval=bval, g=g, sigma=sigma, MD=v["MD"][some], FA=v["FA"][some], MO=v["MO"][some], left_out=left_out[some])
    picture = dict(t1=resample(t1, to_t1, b0.shape, False), b0=b0, near=near)
    return dict(rows=rows, hist=hist, info=info, volumes={int(l): float(c * np.prod(zt) / 1000) for l, c in zip(labels, n) if l},
                picture=picture, sample=sample)


# --- the paper's values ------------------------------------------------------------------

# Table 1: medians over subjects, controls then SCA2, baseline then rate of change per year, for
# (median, peak location, peak height) of each index. Printed beside the results.
TABLE1 = {
    ("cerebrum", "MD"): "0.81 0.82 0.002 0.004 | 0.76 0.76 0.000 0.000 | 0.14 0.13 -0.001 -0.002",
    ("cerebrum", "FA"): "0.21 0.21 -0.001 -0.001 | 0.09 0.09 0.000 0.000 | 0.11 0.10 0.001 0.000",
    ("cerebrum", "AD"): "1.05 1.06 0.002 0.003 | 0.96 1.01 0.000 0.000 | 0.10 0.09 -0.001 -0.001",
    ("cerebrum", "RD"): "0.69 0.71 0.001 0.004 | 0.63 0.66 0.000 0.000 | 0.11 0.11 0.000 -0.001",
    ("cerebrum", "MO"): "0.37 0.35 0.001 -0.003 | 0.92 0.92 0.000 0.000 | 0.09 0.09 0.000 0.000",
    ("brainstem-cerebellum", "MD"): "0.80 1.11 -0.003 0.010 | 0.71 0.91 0.000 0.000 | 0.14 0.07 0.001 -0.001",
    ("brainstem-cerebellum", "FA"): "0.20 0.14 0.001 -0.001 | 0.18 0.12 0.000 0.000 | 0.15 0.20 -0.001 -0.002",
    ("brainstem-cerebellum", "AD"): "1.00 1.30 -0.002 0.010 | 0.91 1.11 0.000 0.000 | 0.11 0.06 0.001 -0.001",
    ("brainstem-cerebellum", "RD"): "0.70 1.03 -0.004 0.011 | 0.63 0.81 0.000 0.000 | 0.12 0.07 0.000 -0.001",
    ("brainstem-cerebellum", "MO"): "0.41 0.19 -0.003 -0.006 | 0.92 0.92 0.000 0.000 | 0.09 0.07 -0.001 -0.002",
}


def paper_value(region, index, metric):
    """(controls, SCA2, controls' rate, SCA2's rate) of Table 1."""
    return tuple(float(x) for x in TABLE1[region, index].split("|")[METRICS.index(metric)].split())


# --- groups ------------------------------------------------------------------------------

GROUPS = ["CONTROL", "SCA2"]
METRIC_KEYS = [(r, i, m) for r in REGIONS for i in INDICES for m in METRICS]          # the 30 of one analysis
BC_KEYS = [k for k in METRIC_KEYS if k[0] == "brainstem-cerebellum"]


def tables(results, people):
    """{reading: {"ses-01", "ses-02", "change", "rate": subjects by (region, index, metric)}}. results: {(sub, ses):
    run_session's output}; people: participants.tsv indexed by participant_id. Rates are per year of 365.25 days."""
    out = {}
    years = people["days_interval_between_ses01_and_ses02"] / 365.25
    for reading in READINGS | VARIANTS:
        t = {}
        for ses in ("ses-01", "ses-02"):
            t[ses] = pd.DataFrame({sub: {row[1:4]: row[4] for row in res["rows"] if row[0] == reading}
                                   for (sub, s), res in results.items() if s == ses}).T.reindex(people.index)
            t[ses].columns = pd.MultiIndex.from_tuples(t[ses].columns)
            t[ses] = t[ses][METRIC_KEYS].astype(float)
        t["change"] = t["ses-02"] - t["ses-01"]
        t["rate"] = t["change"].div(years, axis=0)
        out[reading] = t
    return out


def compare(table, group):
    """Mann-Whitney p of every metric, with the group medians: a data frame by (region, index, metric)."""
    c, s = table[group == "CONTROL"], table[group == "SCA2"]
    return pd.DataFrame({"controls": c.median(), "SCA2": s.median(),
                         "p": [mann_whitney(c[k].values, s[k].values) for k in table.columns]}, index=table.columns)


def families(base, rate):
    """Holm-adjusted p of baseline and rate under the three families of M6: {family: (baseline, rate)}."""
    out = {"a: 30 of one analysis": (pd.Series(holm(base["p"]), base.index), pd.Series(holm(rate["p"]), rate.index))}
    by_region = []
    for t in (base, rate):
        by_region.append(pd.concat([pd.Series(holm(t.loc[[r], "p"]), t.loc[[r]].index) for r in REGIONS]))
    out["b: 15 of one region"] = tuple(by_region)
    both = holm(np.r_[base["p"], rate["p"]])
    out["c: all 60"] = (pd.Series(both[:30], base.index), pd.Series(both[30:], rate.index))
    return out


def srm(x):
    """Standardised response mean: mean change over its sample standard deviation (M7)."""
    return float(np.mean(x) / np.std(x, ddof=1))
