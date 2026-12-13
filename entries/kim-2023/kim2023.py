"""Loading and measures for Kim et al. (2023), Int J Mol Sci 24, 10921, on dandisets 000631 to 000634.

Kim, Semenov, Kiester, Keppler, Ibey, Bixler, Colunga Biancatelli & Pakhomov (2023), "Control of
the Electroporation Efficiency of Nanosecond Pulses by Swinging the Electric Field Vector
Direction", doi:10.3390/ijms241310921.

Datasets (one per figure):

- 000631 (Figure 2), 000632 (Figure 3), 000633 (Figure 4): each NWB file holds one stitched
  fluorescence image of a whole glass-bottom dish, `acquisition/ScaningImaging/data`, of shape
  (rows, columns, 2), uint16. The file's description names channel 1 (index 0) MemBrite and the
  second (index 1) YO-PRO-1 (YP); the electrode footprints are the dark discs of the YP channel.
  The files give no pixel size, no ROI and no electrode position.
- 000634 (Figure 5): each file holds one strobe series of a field of CHO cells,
  `acquisition/StrobeImaging/data`, (300, 512, 512), uint16.

Files are streamed from the archive at the pinned versions into memory (parallel HTTP range
requests on the asset's S3 URL, then h5py on the bytes); nothing is written to disk.

Where the parameters come from:

- `BLOCK` (16 x 16 pixel block means, about 10 um): a standard choice for speed, well below the
  200 um ROI side; it cannot change a result beyond the ROI edge placement of 1 block.
- `ROI_UM = 200`, the ROI side (Methods 4.4: "32 ROIs (200 x 200 um)"; Figure 3, "a single
  200 x 200 um ROI placed in the center of the array"). `N_ROI = 32` (Methods 4.4, Results 2.1).
- `NEEDLE_OD_UM = 1500`, the needle outside diameter (Methods 4.2), sets the image scale: the
  claims file's opening comment says the 1.5 mm needle diameter fixes the scale when the files do
  not. The footprint radius is measured from each image's YP radial profile.
- Background: the mean YP inside the electrode footprints of the same image (Methods 4.4, "To
  account for 'spontaneous' YP uptake, measurements were also performed within the hollow
  electrodes' footprints"); subtraction is the claims file's reading. The inner 70% of the
  footprint radius is used, an assumption: it is the inside of the footprint without the edge
  transition, which starts at about 0.7 of the radius. It is not flat everywhere: in two of the
  833 kHz controls it takes in a brighter footprint centre. The notebook runs the other ranges (the lumen, 0 to 0.3;
  0.5, 0.9 and the whole footprint; the wall annulus 0.33 to 0.7) and per-electrode backgrounds.
- Saturation: `SATURATED`, the highest value the images hold; pixels at or above it are counted
  per block as they load.
- ROI layout for Figure 2: 32 ROIs evenly spaced on the bisecting line from the midpoint between
  the base electrodes to the edge of the apex footprint (claims file, opening comment, a standard
  choice recorded as a deviation). ROIs are squares aligned with the image axes, a standard
  choice.
- Field models (claims file, opening comment, readings B and C): (B) a 2D conduction model with
  equipotential discs of the measured footprint radius, uniform conductivity and an insulating
  dish wall of 35 mm diameter (Methods 4.3), solved by finite differences on a `FD_H_MM` grid;
  the dish wall is centred on the image centre, an assumption that cannot matter at more than
  10 mm from the electrodes. (C) each electrode a line source at its centre, net current zero.
- Strobe (Figure 5): the pole emission normalised to whole-cell emission (Methods 4.5). The
  measured cell is the cell at the image centre (an assumption: the files do not name it). Poles
  are the quarter sectors of the cell mask facing top, bottom, left and right (Figure 5 legend
  names these sides). Change is taken from the mean before the first pulse (claims file, a
  standard choice); frame 0, a dark frame in 9 of the 10 files, is dropped. `STROBE_DT_NS = 50` is the step of
  Methods 4.5 ("decreased or increased in 50 ns steps"); the file's rate attribute says 40 MHz.
"""

from __future__ import annotations

import io
import time
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations

import h5py
import numpy as np
import requests
import scipy.ndimage as ndi
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.interpolate import RegularGridInterpolator
from scipy.signal import fftconvolve

API = "https://api.dandiarchive.org/api/dandisets"
VERSIONS = {
    "000631": "0.231012.1508",
    "000632": "0.231012.1930",
    "000633": "0.231013.2226",
    "000634": "0.231005.1820",
}
BLOCK = 16
ROI_UM = 200.0
N_ROI = 32
NEEDLE_OD_UM = 1500.0
DISH_DIAMETER_MM = 35.0
FD_H_MM = 0.05
STROBE_DT_NS = 50.0
YP, MEMBRITE = 1, 0
# The camera's ceiling: the highest value in the images is 65435 (a few MemBrite pixels reach
# 65535); pixels at or above it are counted as saturated.
SATURATED = 65435
# Side lengths (blocks of 16 px) of the triangular array, from the footprints found in the 15
# images of 000631 (base 447 to 464, legs 623 to 668): a search window, not a measurement.
TRIANGLE_SHAPE = ((400, 520), (570, 720))


# ---------------------------------------------------------------- archive access

def list_assets(dandiset: str) -> list[dict]:
    """Assets of a dandiset at its pinned version, sorted by path."""
    url = f"{API}/{dandiset}/versions/{VERSIONS[dandiset]}/assets/?page_size=200"
    out = []
    while url:
        r = requests.get(url, timeout=60).json()
        out += r["results"]
        url = r.get("next")
    return sorted(out, key=lambda a: a["path"])


def _s3_url(dandiset: str, asset_id: str) -> str:
    url = f"{API}/{dandiset}/versions/{VERSIONS[dandiset]}/assets/{asset_id}/download/"
    return requests.head(url, allow_redirects=True, timeout=60).url


def fetch_bytes(dandiset: str, asset: dict, parts: int = 32, workers: int = 16) -> bytearray:
    """The whole asset, streamed into memory by parallel range requests."""
    url = _s3_url(dandiset, asset["asset_id"])
    size = asset["size"]
    edges = np.linspace(0, size, parts + 1).astype(int)
    buf = bytearray(size)
    session = requests.Session()

    def get(k):
        a, b = edges[k], edges[k + 1]
        for attempt in range(5):  # S3 occasionally resets a connection; a part that fails 5 times is an error
            try:
                r = session.get(url, headers={"Range": f"bytes={a}-{b - 1}"}, timeout=600)
                r.raise_for_status()
                if len(r.content) != b - a:
                    raise IOError(f"short read on {asset['path']}")
                buf[a:b] = r.content
                return
            except (requests.ConnectionError, requests.Timeout, IOError):
                if attempt == 4:
                    raise
                time.sleep(2 * (attempt + 1))

    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(get, range(parts)))
    return buf


def open_nwb_h5(dandiset: str, asset: dict) -> h5py.File:
    return h5py.File(io.BytesIO(fetch_bytes(dandiset, asset)), "r")


def read_metadata(f: h5py.File) -> dict:
    g = lambda k: f[k][()].decode() if k in f else None
    return {
        "subject_id": g("general/subject/subject_id"),
        "session_id": g("general/session_id"),
        "session_start_time": g("session_start_time"),
        "session_description": g("session_description"),
    }


def load_image_blocks(dandiset: str, asset: dict, block: int = BLOCK):
    """Block means (2, rows // block, cols // block) of both channels, and the file metadata.

    meta["sat"] holds, per channel and block, the number of pixels at or above `SATURATED`.
    """
    f = open_nwb_h5(dandiset, asset)
    ds = f["acquisition/ScaningImaging/data"]
    H, W, C = ds.shape
    Hb, Wb = H // block, W // block
    out = np.zeros((C, Hb, Wb), np.float32)
    sat = np.zeros((C, Hb, Wb), np.uint16)
    step = ds.chunks[0] * block // np.gcd(ds.chunks[0], block)
    for c in range(C):
        for y0 in range(0, Hb * block, step):
            y1 = min(y0 + step, Hb * block)
            raw = ds[y0:y1, : Wb * block, c]
            s = raw.astype(np.float32).reshape((y1 - y0) // block, block, Wb, block)
            out[c, y0 // block : y1 // block] = s.mean(axis=(1, 3))
            sat[c, y0 // block : y1 // block] = (s >= SATURATED).sum(axis=(1, 3))
    meta = read_metadata(f)
    meta["sat"] = sat
    meta["shape"] = ds.shape
    meta["dtype"] = str(ds.dtype)
    meta["description"] = f["acquisition/ScaningImaging"].attrs.get("description")
    meta["rate"] = float(f["acquisition/ScaningImaging/starting_time"].attrs["rate"])
    f.close()
    return out, meta


# ---------------------------------------------------------------- electrodes

def _disk(r):
    k = np.arange(-r, r + 1)
    X, Y = np.meshgrid(k, k)
    return (X**2 + Y**2 <= r * r).astype(float)


def find_electrodes(yp: np.ndarray, n: int, centre_frac: float, min_sep: float,
                    radii=range(20, 50, 2), min_radius: int = 20, n_candidates: int = 12,
                    shape=None):
    """Dark, flat discs in the YP block image (block units): the electrode footprints.

    A disc-and-ring contrast (ring mean minus disc mean minus disc SD, over the median) is
    computed at half resolution for each radius; candidates are taken greedily and the `n` best
    with centres at least `min_sep` blocks apart are kept. With `shape` ((shortest side range),
    (other sides range)), the best-scoring triple of candidates with that triangle shape is
    returned. Returns [(x, y, r_coarse, score)].
    """
    h, w = (yp.shape[0] // 2) * 2, (yp.shape[1] // 2) * 2
    y = yp[:h, :w].reshape(h // 2, 2, w // 2, 2).mean(axis=(1, 3)).astype(float)
    H, W = y.shape
    valid = y > 0
    med = np.median(y[valid])
    y = np.where(valid, y, med)
    y = np.minimum(y, 1.5 * med)
    Y, X = np.ogrid[:H, :W]
    centre = (X - W / 2) ** 2 + (Y - H / 2) ** 2 < (centre_frac * W) ** 2
    radii = [r for r in radii if r >= min_radius]
    S = []
    for r in radii:
        D = _disk(int(0.85 * r))
        R = _disk(int(1.4 * r))
        ring = R - np.pad(_disk(r), int(1.4 * r) - r)
        m1 = fftconvolve(y, D / D.sum(), "same")
        m2 = fftconvolve(y * y, D / D.sum(), "same")
        sd = np.sqrt(np.maximum(m2 - m1**2, 0))
        sc = (fftconvolve(y, ring / ring.sum(), "same") - m1 - sd) / med
        sc[~centre] = -9
        S.append(sc)
    S = np.array(S)
    cands = []
    for _ in range(n_candidates):
        i, yy, xx = np.unravel_index(np.argmax(S), S.shape)
        if S[i, yy, xx] <= -9:
            break
        r = radii[i]
        cands.append((2 * xx + 1.0, 2 * yy + 1.0, 2.0 * r, float(S[i, yy, xx])))
        S[:, (X - xx) ** 2 + (Y - yy) ** 2 < (2.5 * r) ** 2] = -9
    if shape is not None:
        best, best_score = None, -np.inf
        for trip in combinations(cands, 3):
            P = np.array([c[:2] for c in trip])
            d = sorted(np.hypot(*(P[i] - P[j])) for i, j in ((0, 1), (0, 2), (1, 2)))
            ok = shape[0][0] <= d[0] <= shape[0][1] and all(shape[1][0] <= v <= shape[1][1] for v in d[1:])
            if ok and sum(c[3] for c in trip) > best_score:
                best, best_score = list(trip), sum(c[3] for c in trip)
        return best or []
    chosen = []
    for c in cands:
        if all(np.hypot(c[0] - d[0], c[1] - d[1]) >= min_sep for d in chosen):
            chosen.append(c)
        if len(chosen) == n:
            break
    return chosen


def refine_electrode(yp: np.ndarray, x: float, y: float, r0: float):
    """Centre and radius of a footprint from the YP radial profile (block units).

    The centre is the centroid of dark pixels within 1.1 r0; the edge is where the radial mean
    first crosses halfway between the inside level (r < 0.6 r0) and the ring level (1.3-1.7 r0).
    """
    H, W = yp.shape
    Y, X = np.mgrid[:H, :W]
    d = np.hypot(X - x, Y - y)
    inside = yp[d < 0.6 * r0]
    ring = yp[(d > 1.3 * r0) & (d < 1.7 * r0)]
    thr = 0.5 * (np.median(inside) + np.median(ring))
    dark = (d < 1.1 * r0) & (yp < thr)
    dark = ndi.binary_opening(dark, iterations=2)
    if dark.sum() > 0.3 * np.pi * r0**2:
        y, x = np.mean(Y[dark]), np.mean(X[dark])
        d = np.hypot(X - x, Y - y)
    rr = np.arange(0.3 * r0, 1.6 * r0, 0.5)
    prof = np.array([np.median(yp[(d >= a) & (d < a + 1.0)]) for a in rr])
    lo, hi = np.median(yp[d < 0.6 * r0]), np.median(yp[(d > 1.3 * r0) & (d < 1.7 * r0)])
    half = 0.5 * (lo + hi)
    above = np.nonzero(prof > half)[0]
    r = float(rr[above[0]]) if len(above) else float(r0)
    return float(x), float(y), r


def electrodes(yp: np.ndarray, kind: str):
    """Footprints of a triangular ('tri') or square ('square') array: list of (x, y, r) blocks."""
    if kind == "tri":
        raw = find_electrodes(yp, 3, 0.36, 420, shape=TRIANGLE_SHAPE)
    else:
        raw = find_electrodes(yp, 4, 0.27, 280, min_radius=34)
    return [refine_electrode(yp, x, y, r) for x, y, r, _ in raw]


def triangle_roles(elec):
    """Split three electrodes into (apex, base1, base2): the apex is opposite the shortest side.

    base1 is the base electrode on the left of the line from the apex to the base midpoint.
    """
    P = np.array([[e[0], e[1]] for e in elec])
    sides = {k: np.linalg.norm(P[(k + 1) % 3] - P[(k + 2) % 3]) for k in range(3)}
    a = min(sides, key=sides.get)
    b = [k for k in range(3) if k != a]
    apex = elec[a]
    v = np.array(elec[b[0]][:2]) - np.array(apex[:2])
    u = (P[b[0]] + P[b[1]]) / 2 - P[a]
    cross = u[0] * v[1] - u[1] * v[0]
    b1, b2 = (b[0], b[1]) if cross < 0 else (b[1], b[0])
    return apex, elec[b1], elec[b2]


def um_per_block(elec, block: int = BLOCK) -> float:
    """Image scale from the footprint diameter (1.5 mm needles, Methods 4.2)."""
    r = np.median([e[2] for e in elec])
    return NEEDLE_OD_UM / (2 * r)


def background(yp: np.ndarray, elec, frac: float = 0.7, inner: float = 0.0) -> float:
    """Mean YP inside the footprints (from `inner` to `frac` of the radius), all electrodes pooled.

    The main reading, 0 to 0.7, is the inside of the footprint's radial profile; the edge
    transition (about 0.8 to 1.1 of the radius, where the profile climbs to the level outside)
    is left out. Other ranges are variants (notebook, Figure 2).
    """
    H, W = yp.shape
    Y, X = np.ogrid[:H, :W]
    m = np.zeros((H, W), bool)
    for x, y, r in elec:
        d2 = (X - x) ** 2 + (Y - y) ** 2
        m |= (d2 < (frac * r) ** 2) & (d2 >= (inner * r) ** 2)
    return float(yp[m].mean())


def radial_profile(yp: np.ndarray, elec, step: float = 0.1, stop: float = 1.5) -> np.ndarray:
    """Mean YP in rings of `step` footprint radii around each footprint, averaged over the footprints."""
    H, W = yp.shape
    Y, X = np.mgrid[:H, :W]
    out = []
    for x, y, r in elec:
        d = np.hypot(X - x, Y - y) / r
        out.append([yp[(d >= a) & (d < a + step)].mean() for a in np.arange(0, stop, step)])
    return np.mean(out, 0)


def roi_mean(img: np.ndarray, x: float, y: float, half: float) -> float:
    """Mean over an axis-aligned square ROI of half-side `half` blocks centred at (x, y)."""
    x0, x1 = int(round(x - half)), int(round(x + half))
    y0, y1 = int(round(y - half)), int(round(y + half))
    return float(img[max(y0, 0):y1, max(x0, 0):x1].mean())


def bisector_rois(elec, n: int = N_ROI):
    """ROI centres (blocks) on the bisecting line, from the base midpoint to the apex footprint edge.

    Returns (centres (n, 2), fraction of the way from the base midpoint to the apex centre).
    """
    apex, b1, b2 = triangle_roles(elec)
    A = np.array(apex[:2])
    M = (np.array(b1[:2]) + np.array(b2[:2])) / 2
    L = np.linalg.norm(A - M)
    t = np.linspace(0, (L - apex[2]) / L, n)
    return M[None] + t[:, None] * (A - M)[None], t


# ---------------------------------------------------------------- field models

def _fd_potential(centres_mm, radii_mm, volts, h=FD_H_MM, dish_r=DISH_DIAMETER_MM / 2):
    """2D finite-difference potential in a disc of radius dish_r (mm) centred at 0 (Neumann wall)
    with Dirichlet discs (electrodes). Returns grid axes and potential."""
    xs = np.arange(-dish_r, dish_r + h / 2, h)
    n = len(xs)
    Xg, Yg = np.meshgrid(xs, xs)
    inside = Xg**2 + Yg**2 <= dish_r**2
    fixed = np.zeros((n, n), bool)
    val = np.zeros((n, n))
    for (cx, cy), r, v in zip(centres_mm, radii_mm, volts):
        m = (Xg - cx) ** 2 + (Yg - cy) ** 2 <= r**2
        fixed |= m
        val[m] = v
    unk = inside & ~fixed
    idx = -np.ones((n, n), int)
    idx[unk] = np.arange(unk.sum())
    rows, cols, data = [], [], []
    rhs = np.zeros(unk.sum())
    diag = np.zeros(unk.sum())
    iy, ix = np.nonzero(unk)
    me = idx[iy, ix]
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        jy, jx = iy + dy, ix + dx
        ok = (jy >= 0) & (jy < n) & (jx >= 0) & (jx < n)
        jy2, jx2 = np.where(ok, jy, 0), np.where(ok, jx, 0)
        nb_in = ok & inside[jy2, jx2]
        diag += nb_in
        u = nb_in & unk[jy2, jx2]
        rows.append(me[u]); cols.append(idx[jy2[u], jx2[u]]); data.append(-np.ones(u.sum()))
        f = nb_in & fixed[jy2, jx2]
        np.add.at(rhs, me[f], val[jy2[f], jx2[f]])
    rows.append(me); cols.append(me); data.append(diag)
    A = sp.csr_matrix((np.concatenate(data), (np.concatenate(rows), np.concatenate(cols))),
                      shape=(unk.sum(), unk.sum()))
    phi = val.copy()
    phi[unk] = spla.spsolve(A, rhs)
    phi[~inside] = np.nan
    return xs, phi


def field_fd(centres_mm, radii_mm, volts, pts_mm, h=FD_H_MM):
    """Field vectors (Ex, Ey) at points (mm) from the finite-difference model (reading B)."""
    xs, phi = _fd_potential(centres_mm, radii_mm, volts, h)
    gy, gx = np.gradient(np.nan_to_num(phi), h)
    fx = RegularGridInterpolator((xs, xs), -gx)
    fy = RegularGridInterpolator((xs, xs), -gy)
    p = np.asarray(pts_mm)[:, ::-1]
    return np.stack([fx(p), fy(p)], 1)


def field_line(centres_mm, radius_mm, volts, pts_mm):
    """Field vectors at points (mm) with each electrode a line source at its centre (reading C).

    Source strengths q solve phi_i = sum_j q_j ln(1/d_ij) + c at each electrode surface
    (d_ii = radius), with sum q = 0 (an insulated dish carries no net current).
    """
    C = np.asarray(centres_mm, float)
    k = len(C)
    M = np.zeros((k + 1, k + 1))
    for i in range(k):
        for j in range(k):
            d = radius_mm if i == j else np.linalg.norm(C[i] - C[j])
            M[i, j] = -np.log(d)
        M[i, k] = 1
    M[k, :k] = 1
    q = np.linalg.solve(M, np.r_[volts, 0])[:k]
    P = np.asarray(pts_mm, float)
    E = np.zeros_like(P)
    for j in range(k):
        dv = P - C[j]
        r2 = (dv**2).sum(1)
        E += q[j] * dv / r2[:, None]
    return E


def angle_between(Ea, Eb):
    c = (Ea * Eb).sum(1) / (np.linalg.norm(Ea, axis=1) * np.linalg.norm(Eb, axis=1))
    return np.degrees(np.arccos(np.clip(c, -1, 1)))


def to_mm(xy_blocks, centre_blocks, um_per_blk):
    """Block coordinates to mm about the image centre (y kept pointing down)."""
    return (np.asarray(xy_blocks, float) - np.asarray(centre_blocks, float)) * um_per_blk / 1000.0


def bisector_angles(elec, img_shape, model: str):
    """Angle between the field vectors of the two base electrodes at each bisector ROI centre."""
    apex, b1, b2 = triangle_roles(elec)
    upb = um_per_block(elec)
    centre = (img_shape[1] / 2, img_shape[0] / 2)
    pts, t = bisector_rois(elec)
    E = [apex, b1, b2]
    C = to_mm([e[:2] for e in E], centre, upb)
    R = [e[2] * upb / 1000 for e in E]
    P = to_mm(pts, centre, upb)
    if model == "B":
        Ea = field_fd(C, R, [0, 1, 0], P)
        Eb = field_fd(C, R, [0, 0, 1], P)
    else:
        r = float(np.median(R))
        Ea = field_line(C, r, [0, 1, 0], P)
        Eb = field_line(C, r, [0, 0, 1], P)
    return angle_between(Ea, Eb), t


# ---------------------------------------------------------------- strobe (Figure 5)

def load_strobe(asset: dict):
    f = open_nwb_h5("000634", asset)
    ds = f["acquisition/StrobeImaging/data"]
    x = ds[()].astype(np.float32)
    meta = read_metadata(f)
    meta["rate"] = float(f["acquisition/StrobeImaging/starting_time"].attrs["rate"])
    meta["description"] = f["acquisition/StrobeImaging"].attrs.get("description")
    f.close()
    return x, meta


def centre_cell(x: np.ndarray):
    """Mask of the cell at the image centre (or the nearest cell to it), from the mean frame."""
    m = x[1:].mean(0)
    bg = np.percentile(m, 5)
    lab, n = ndi.label(ndi.gaussian_filter(m, 2) > bg + 0.25 * (np.percentile(m, 99.5) - bg))
    H, W = m.shape
    if lab[H // 2, W // 2]:
        c = lab[H // 2, W // 2]
    else:
        com = ndi.center_of_mass(np.ones_like(m), lab, range(1, n + 1))
        c = 1 + int(np.argmin([np.hypot(a - H / 2, b - W / 2) for a, b in com]))
    return lab == c, bg


def pole_traces(x: np.ndarray):
    """Pole emission over whole-cell emission for the top, bottom, left and right quarter sectors.

    Background (5th percentile of the mean frame) is subtracted first. Frame 0 (a dark frame in 9 of
    the 10 files) is dropped, so index 0 of the result is frame 1.
    """
    cell, bg = centre_cell(x)
    yy, xx = np.nonzero(cell)
    cy, cx = yy.mean(), xx.mean()
    H, W = cell.shape
    ang = np.degrees(np.arctan2(-(np.arange(H)[:, None] - cy), np.arange(W)[None, :] - cx))
    whole = x[1:, cell].mean(1) - bg
    out = {}
    for name, lo in {"right": -45, "top": 45, "left": 135, "bottom": 225}.items():
        msk = cell & (np.mod(ang - lo, 360) < 90)
        out[name] = (x[1:, msk].mean(1) - bg) / whole
    return out, (cx, cy, int(cell.sum()))


def percent_change(trace: np.ndarray, base_frames: slice):
    return 100 * (trace / trace[base_frames].mean() - 1)


# ---------------------------------------------------------------- Figure 4 masks

def analysis_mask(x: np.ndarray, rim: int = 5) -> np.ndarray:
    """Blocks of the glass bottom fit to measure: MemBrite above zero and below 3 times its
    median (the tiles outside the glass and debris are bright in both channels; YP uptake is
    not bright in MemBrite), the largest connected region, eroded by `rim` blocks. A standard
    choice; debris stays out as holes."""
    m0 = x[MEMBRITE]
    med = np.median(m0[m0 > 0])
    ok = (m0 > 0) & (m0 < 3 * med) & (x[YP] > 0)
    ok = ndi.binary_opening(ok, iterations=2)
    lab, n = ndi.label(ok)
    big = lab == (1 + np.argmax(np.bincount(lab.ravel())[1:]))
    glass = ndi.binary_erosion(ndi.binary_fill_holes(big), iterations=rim)
    return glass & ok


def smooth_masked(img: np.ndarray, mask: np.ndarray, n: int) -> np.ndarray:
    """Mean over an n x n block window of the masked blocks only (NaN where under half is valid)."""
    num = ndi.uniform_filter(np.where(mask, img, 0).astype(float), n)
    den = ndi.uniform_filter(mask.astype(float), n)
    out = num / np.maximum(den, 1e-9)
    out[den < 0.5] = np.nan
    return out
