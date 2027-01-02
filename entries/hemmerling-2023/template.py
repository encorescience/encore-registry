"""From scan space to the PAM50 template (M1, Registration) and the template's regions (M6).

The paper registers with SCT 5.3.0 (sct_register_to_template on the T2 image, then sct_register_multimodal informed by
the hand-drawn functional cord mask). Here the same information is used with a simpler transformation, which is a
deviation: the height of each functional slice comes from the T2 image (cord centerline and discs), and its in-plane
position and size from the authors' functional cord mask, matched to the template's cord in the same slice.
"""
import functools
import io
import zipfile

import nibabel as nib
import numpy as np
import requests
from scipy import ndimage, optimize

# The PAM50 release that SCT 5.3.0, the paper's version, installs; it holds the probabilistic spinal segments.
PAM50_URL = "https://github.com/spinalcordtoolbox/PAM50/releases/download/r20201104/PAM50-r20201104.zip"
LOWEST = 736 + 9                             # expected height of the lowest masked slice: see fit_height
DISC_Z = {2: 939, 3: 908, 4: 871, 5: 834, 6: 801, 7: 770, 8: 736, 9: 693}   # checked against PAM50_label_disc on loading
OFFSETS = np.arange(-14, 32, 1.0)            # mm in front of the cord's axis, the strip matched to the template
PX = 0.78125                                 # mm, in-plane voxel of the reduced T2 image


@functools.cache
def pam50():
    z = zipfile.ZipFile(io.BytesIO(requests.get(PAM50_URL, timeout=600).content))
    names = {n.split("/")[-1]: n for n in z.namelist() if n.endswith(".nii.gz")}
    import gzip
    get = lambda n: np.asarray(nib.Nifti1Image.from_bytes(gzip.decompress(z.read(names[n]))).dataobj)
    disc = get("PAM50_label_disc.nii.gz")
    for a in np.argwhere(disc > 0):
        k = int(disc[tuple(a)])
        assert k not in DISC_Z or DISC_Z[k] == a[2]
    return {"t2": get("PAM50_t2.nii.gz").astype(np.float32), "cord": get("PAM50_cord.nii.gz") > 0,
            "gm": get("PAM50_gm.nii.gz").astype(np.float32), "wm": get("PAM50_wm.nii.gz").astype(np.float32),
            "levels": {f"C{k}": get(f"spinal_level_{k:02d}.nii.gz").astype(np.float32) for k in (4, 5, 6, 7, 8)}}


# --- height of the functional slices: the T2 image against the template's T2 ------------------------------------

def _normalize(strip, step=0.5):
    s = np.sqrt(np.maximum(strip, 0))
    g = lambda x: ndimage.gaussian_filter(x, [12 / step, 12])
    m = g(s)
    return (s - m) / np.sqrt(g((s - m) ** 2) + 1e-6)


@functools.cache
def _template_strip():
    p = pam50()
    zs = np.arange(670, 980)
    rows = []
    for z in zs:
        y = np.argwhere(p["cord"][:, :, z]).mean(0)[1]
        rows.append(ndimage.map_coordinates(p["t2"][67:74, :, z].mean(0), [y + OFFSETS / 0.5], order=1))
    return zs, _normalize(np.array(rows))


def _strip(r):
    """The T2 image straightened along the cord: rows every 0.5 mm of cord length, columns OFFSETS."""
    L = nib.affines.apply_affine(np.linalg.inv(r["sagittal_affine"]), r["centerline"])[:, 1:] * PX
    L = L[np.argsort(L[:, 1])]
    z = np.arange(L[0, 1] + 2, L[-1, 1] - 3, 1.0)
    c = L[:, 1].mean()
    y = np.polyval(np.polyfit(L[:, 1] - c, L[:, 0], 5), z - c)
    a = np.r_[0, np.cumsum(np.hypot(np.diff(y), np.diff(z)))]
    s = np.arange(0, a[-1], 0.5)
    y, z = np.interp(s, a, y), np.interp(s, a, z)
    ty, tz = np.gradient(y, 0.5), np.gradient(z, 0.5)
    n = np.hypot(ty, tz)
    Y, Z = y[:, None] + OFFSETS * (tz / n)[:, None], z[:, None] - OFFSETS * (ty / n)[:, None]
    img = ndimage.map_coordinates(r["sagittal"].astype(np.float32), [Y / PX, Z / PX], order=1, mode="nearest")
    return s, y, z, _normalize(img)


def _height(s, p):
    """Template height (voxels of 0.5 mm) at cord length s (mm): position, scale, and a small bow."""
    u = (s - 60) / 60
    return 2 * (p[0] + s / p[1] + p[2] * (1 - u * u))


def _match(S, s, p, columns):
    zs, T = _template_strip()
    t = _height(s, p) - zs[0]
    ok = (t > 0) & (t < len(zs) - 2)
    k = t[ok].astype(int)
    f = (t[ok] - k)[:, None]
    a, b = S[ok][:, columns], (T[k] * (1 - f) + T[k + 1] * f)[:, columns]
    return (a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum())


def fit_height(r, func_xyz, lowest=LOWEST):
    """Cord length to template height, from one T2 image. The strip of spine in front of (and behind) the cord is
    matched to the template's by correlation over position and scale. Assumptions, as weak penalties on the
    correlation: SCT's C2-C3 label is about right (0.05 at 8 mm) unless it lies inside the functional volume, which
    the paper places below C4; the volume's bottom is near the bottom of C7 (0.01 at 10 mm; Imaging protocol: "the
    bottom of the volume was positioned at the bottom of the C7 vertebral level"), so that the center of the lowest
    masked slice is 4.5 mm above it (lowest), as the cord mask leaves out the bottom slice of 3 mm (Registration); and the neck
    is of ordinary length (0.02 at 10% from a scale of 0.93)."""
    s, y, z, S = _strip(r)
    inv = np.linalg.inv(r["sagittal_affine"])
    at = lambda xyz: np.interp(nib.affines.apply_affine(inv, np.atleast_2d(xyz))[:, 2] * PX, z, s)
    func_s = at(func_xyz)
    c23 = float(at(r["discs"][3])[0]) if 3 in r["discs"] else None
    use_c23 = c23 is not None and c23 > func_s.max() - 15
    front, both = OFFSETS > 5, (OFFSETS > 5) | (OFFSETS < -6)

    def value(p):
        v = (_match(S, s, p, front) + _match(S, s, p, both)) / 2
        v -= 0.01 * ((_height(func_s.min(), p) - lowest) / 20) ** 2 + 0.02 * ((p[1] - 0.93) / 0.1) ** 2
        if use_c23:
            v -= 0.05 * ((_height(c23, p) - DISC_Z[3]) / 16) ** 2
        return v - 1e-3 * p[2] ** 2

    grid = [(value((b / 2 - func_s.min() / sc, sc, 0.0)), b, sc)
            for sc in np.arange(0.76, 1.14, 0.02) for b in np.arange(LOWEST - 49, LOWEST + 48, 2.0)]
    best = max(grid)
    other = max(g for g in grid if abs(g[1] - best[1]) > 16)
    p0 = np.array([best[1] / 2 - func_s.min() / best[2], best[2], 0.0])
    simplex = p0 + np.array([[0, 0, 0], [1, 0, 0], [0, 0.02, 0], [0, 0, 1.5]])
    o = optimize.minimize(lambda p: -value(p), p0, method="Nelder-Mead", options={"initial_simplex": simplex})
    return {"p": o.x, "r": (_match(S, s, o.x, front) + _match(S, s, o.x, both)) / 2, "value": -o.fun,
            "margin": best[0] - other[0], "slices": _height(func_s, o.x), "used_c23": use_c23,
            "sct_discs": {k: float(_height(at(v), o.x)[0]) for k, v in r["discs"].items() if k in DISC_Z},
            "disc_image": {k: (float(np.interp(h, _height(s, o.x), y)) / PX, float(np.interp(h, _height(s, o.x), z)) / PX)
                           for k, h in DISC_Z.items() if _height(s, o.x).min() < h < _height(s, o.x).max()}}


def cord_centers(cord, affine=None):
    """{slice: (x, y)} centroids of the cord mask in voxels, or scanner coordinates when an affine is given."""
    zs = np.flatnonzero(cord.any((0, 1)))
    c = np.array([[*np.argwhere(cord[:, :, z]).mean(0), z] for z in zs])
    return zs, (c if affine is None else nib.affines.apply_affine(affine, c))


def distance_to_line(points, line):
    """Distance (mm) of each functional cord center to the T2 cord centerline, in scanner coordinates."""
    return np.sqrt(((points[:, None] - line[None]) ** 2).sum(-1)).min(1)


def label_heights(heights, fit, reach=20):
    """Variant: the same slices placed by SCT's own disc labels. The labels' distance from the template's discs, in the
    fitted heights, is taken off by linear interpolation between discs (constant beyond the outer ones). A label over
    10 mm (reach, in voxels) from its disc is more than half a vertebra off, is taken as a wrong level, and is left out;
    a participant with fewer than two labels left keeps the fit."""
    k = sorted((h, DISC_Z[d] - h) for d, h in fit["sct_discs"].items() if abs(DISC_Z[d] - h) <= reach)
    return heights + np.interp(heights, *np.array(k).T) if len(k) > 1 else np.array(heights)


def straightened(r, fit):
    """A T2 image straightened along the cord, at the heights of the fit: one row for each row of the template's strip
    (NaN outside the image), columns OFFSETS, and the fitted height and sagittal position (voxels) along the cord."""
    s, y, z, S = _strip(r)
    h = _height(s, fit["p"])
    zs, _ = _template_strip()
    return zs, np.array([np.interp(zs, h, c, left=np.nan, right=np.nan) for c in S.T]).T, h, y / PX, z / PX


def disc_offsets(r, fit, discs=(4, 5, 6, 7, 8), half=24, reach=8, stiff=0.02):
    """How far (voxels of 0.5 mm, positive upward) each disc of a T2 image lies from where the fit puts it. A window of
    12 mm to each side of the template's disc, in front of the cord, is correlated with the straightened image moved by
    up to 4 mm (reach; more would reach towards the next endplate). Neighboring discs are held together by a penalty of
    0.02 for each squared mm by which their offsets differ, and the best set is found by dynamic programming. A check
    of the fit and a variant of the heights; these settings are standard choices made without looking at the maps."""
    zs, T = _template_strip()
    _, S, *_ = straightened(r, fit)
    q, front, C = np.arange(-reach, reach + 1), OFFSETS > 5, []
    for k in discs:
        w = np.arange(DISC_Z[k] - half, DISC_Z[k] + half + 1) - zs[0]
        b = T[w][:, front]
        C.append([-1.0 if np.isnan(a := S[w + d][:, front]).any() else (a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()) for d in q])
    penalty = stiff * ((q[:, None] - q[None]) / 2) ** 2
    best, back = np.array(C[0]), []
    for c in C[1:]:
        m = best[:, None] - penalty
        back.append(m.argmax(0))
        best = m.max(0) + c
    path = [int(best.argmax())]
    for b in back[::-1]:
        path.append(int(b[path[-1]]))
    return {k: int(q[i]) for k, i in zip(discs, path[::-1])}


def disc_heights(heights, offsets):
    """Variant: the same slices with every disc of disc_offsets put at the height of the template's (linear between discs)."""
    x, d = np.array(sorted((DISC_Z[k] + v, v) for k, v in offsets.items()), float).T
    return heights - np.interp(heights, x, d)


def align_sessions(ref, mov, reach=5.0, step=1 / 6, take=slice(None)):
    """Offset in slices of one session's volume against the other's, by image content: each slice's mean image is cut
    to 41 x 21 voxels around the cord, scaled to its own mean, and correlated with the other session's images
    interpolated at the shifted height. Returns the best offset (reference slice = slice + offset) and the curve. take
    limits the slices of mov that are used (every other one, to see how far two independent halves agree)."""
    def patches(r):
        zs, c = cord_centers(r["cord"])
        out = []
        for (x, y, z) in c:
            g = np.mgrid[-20:21, -10:11].astype(float)
            p = ndimage.map_coordinates(r["mean"][:, :, int(z)], [g[0] + x, g[1] + y], order=1, mode="nearest")
            out.append((p / p.mean()).ravel())
        return zs, np.array(out)
    za, a = patches(ref)
    zb, b = (v[take] for v in patches(mov))
    shifts = np.arange(-reach, reach + step / 2, step)
    score = []
    for d in shifts:
        t = zb + d
        ok = (t >= za[0]) & (t <= za[-1])
        k = np.clip(np.floor(t[ok]).astype(int) - za[0], 0, len(za) - 2)
        f = (t[ok] - za[0] - k)[:, None]
        score.append(np.corrcoef((a[k] * (1 - f) + a[k + 1] * f).ravel(), b[ok].ravel())[0, 1])
    return float(shifts[int(np.argmax(score))]), shifts, np.array(score)


# --- warping ---------------------------------------------------------------------------------------------------

@functools.cache
def grid():
    """The template's cord voxels between C4 and T1, and the cord's center and spread in every slice."""
    cord = pam50()["cord"].copy()
    cord[:, :, :690] = cord[:, :, 930:] = False
    ijk = np.argwhere(cord)
    shape = {}
    for z in range(690, 930):
        p = np.argwhere(cord[:, :, z])
        shape[z] = (*p.mean(0), *p.std(0))
    return ijk, shape


def warp_matrix(cord, heights, affine):
    """Sparse weights that carry values of a scan's cord voxels to the template's cord voxels, linear in the slice and
    between slices, and the coverage. In each slice the functional cord mask's center and its spread left-right and
    front-back are matched to the template cord's (no rotation). Weights use cord voxels only and are normalized."""
    from scipy.sparse import coo_matrix
    ijk, shape = grid()
    index = np.zeros(cord.shape, int) - 1
    index[cord] = np.arange(cord.sum())
    zs, c = cord_centers(cord)
    spread = np.array([np.argwhere(cord[:, :, z]).std(0) for z in zs])
    flip = 1 if affine[0, 0] < 0 else -1      # the template's first axis runs right to left, like a negative x step
    heights = np.asarray(heights, float)
    tz = np.array([shape[z] for z in ijk[:, 2]])
    ux, uy = (ijk[:, 0] - tz[:, 0]) / tz[:, 2] * flip, (ijk[:, 1] - tz[:, 1]) / tz[:, 3]
    half = np.diff(heights)[[0, -1]] / 2       # a slice is 3 mm thick: half a slice is kept beyond the end centers
    pos = np.interp(ijk[:, 2], heights, np.arange(len(zs)))
    pos[(ijk[:, 2] < heights[0] - half[0]) | (ijk[:, 2] > heights[-1] + half[1])] = -9
    inside = pos >= 0
    k0 = np.clip(np.floor(pos).astype(int), 0, len(zs) - 2)
    fz = pos - k0
    rows, cols, vals = [], [], []
    for dk in (0, 1):
        k = k0 + dk
        x, y = c[k, 0] + ux * spread[k, 0], c[k, 1] + uy * spread[k, 1]
        x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
        for dx in (0, 1):
            for dy in (0, 1):
                xi, yi = np.clip(x0 + dx, 0, cord.shape[0] - 1), np.clip(y0 + dy, 0, cord.shape[1] - 1)
                w = (fz if dk else 1 - fz) * abs(1 - dx - (x - x0)) * abs(1 - dy - (y - y0))
                v = index[xi, yi, zs[k]]
                ok = inside & (v >= 0) & (w > 1e-9)
                rows.append(np.flatnonzero(ok)), cols.append(v[ok]), vals.append(w[ok])
    W = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                   shape=(len(ijk), int(cord.sum()))).tocsr()
    total = np.asarray(W.sum(1)).ravel()
    covered = total > 0.25
    scale = np.where(covered, 1 / np.maximum(total, 1e-9), 0)
    return W.multiply(scale[:, None]).tocsr(), covered


def warp_mean(mean, cord, heights, affine, zs, half=(14, 12)):
    """A scan's mean image, each slice over its cord's mean, resampled to a window of the template (voxels around the
    cord's center) at the heights zs, by the same mapping as warp_matrix but not limited to the cord."""
    _, shape = grid()
    sl, c = cord_centers(cord)
    spread = np.array([np.argwhere(cord[:, :, z]).std(0) for z in sl])
    flip = 1 if affine[0, 0] < 0 else -1
    level = np.array([mean[:, :, z][cord[:, :, z]].mean() for z in sl])
    u, v = np.mgrid[70 - half[0]:70 + half[0] + 1, 70 - half[1]:70 + half[1] + 1].astype(float)
    out = []
    for z in zs:
        pos = np.clip(np.interp(z, heights, np.arange(len(sl))), 0, len(sl) - 1.001)
        k, f, (cx, cy, sx, sy) = int(pos), pos % 1, shape[z]
        out.append(sum(w * ndimage.map_coordinates(mean[:, :, sl[q]] / level[q],
                       [c[q, 0] + (u - cx) / sx * flip * spread[q, 0], c[q, 1] + (v - cy) / sy * spread[q, 1]], order=1, mode="nearest")
                       for q, w in ((k, 1 - f), (k + 1, f))))
    return np.array(out)


# --- regions (M6) ----------------------------------------------------------------------------------------------

def regions(ijk):
    """Masks over the template voxels ijk. Columns 69 to 71 are the 3-voxel midline. The first axis runs to the left.
    dorsal and ventral, reading (a): the row of the central canal, taken as the center of the gray matter that joins
    the two sides in the midline columns; reading (b): the middle of the cord's front-to-back extent. Where the number
    of rows is even the gap takes the dorsal one of the two middle rows, so that the ventral mask has the extra row, as
    in the drawings of Figures S2B and S11B (8 rows ventral, fewer dorsal). One row is the gap (three in the variants a3
    and b3). Variants: bv gives the extra row to the dorsal mask; c puts the line one row further back than (b), which
    leaves the 8 ventral rows of the drawing in the 15-row slices of C5 and C6. gm/wm (a): the more probable tissue; (b): gray at 0.5 and over."""
    p = pam50()
    x, y, z = ijk.T
    out = {"left": x > 71, "right": x < 69}
    rows = np.arange(p["cord"].shape[1])
    canal, middle, other = np.zeros((3, p["cord"].shape[2]))
    for k in np.unique(z):
        g = p["gm"][69:72, :, k].mean(0) * p["cord"][70, :, k]
        canal[k] = round((g * rows).sum() / g.sum())
        e = np.flatnonzero(p["cord"][:, :, k].any(0))
        middle[k] = np.ceil((e[0] + e[-1]) / 2 - 0.5)         # rows are numbered from back to front
        other[k] = np.floor((e[0] + e[-1]) / 2 + 0.5)
    for name, line in (("a", canal), ("b", middle), ("bv", other), ("c", middle - 1)):
        for gap, half in (("", 0), ("3", 1)):
            out[f"ventral_{name}{gap}"], out[f"dorsal_{name}{gap}"] = y > line[z] + half, y < line[z] - half
    gm, wm = p["gm"][x, y, z], p["wm"][x, y, z]
    out["gm_a"], out["wm_a"] = gm > wm, gm <= wm
    out["gm_b"], out["wm_b"] = gm >= 0.5, gm < 0.5
    out["gm_t"], out["wm_t"] = gm >= 0.5, wm >= 0.5                      # tSNR reading (a): each map at 0.5
    lev = np.column_stack([p["levels"][f"C{k}"][x, y, z] for k in (4, 5, 6, 7, 8)])
    for i, k in enumerate((4, 5, 6, 7, 8)):
        out[f"C{k}"] = lev[:, i] > 0.02                                 # "thresholding (at 0.02) and binarizing"
        out[f"C{k}_most"] = (lev.argmax(1) == i) & (lev.max(1) > 0)
    return out
