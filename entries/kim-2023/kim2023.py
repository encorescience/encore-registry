"""Loading and measures for Kim et al. (2023) on DANDI:000631, 000632, 000633 and 000634.

Kim, Semenov, Kiester, Keppler, Ibey, Bixler, Colunga Biancatelli & Pakhomov (2023), "Control of
the Electroporation Efficiency of Nanosecond Pulses by Swinging the Electric Field Vector
Direction", Int J Mol Sci 24, 10921, doi:10.3390/ijms241310921.

Files are streamed from the archive at the pinned versions (`VERSIONS`): each file is read with
HTTP range requests into memory, never to disk, decoded with h5py and reduced at once.

Monolayer images (000631, 000632, 000633). Each file holds one dish as one stitched image of two
channels (uint16). The image description names channel 1 MemBrite (ex/em 350/460) and then
YO-PRO-1 (480/535); index 0 is read as MemBrite and index 1 as YP, and the notebook checks that
index 1 holds the electroporation pattern. Each channel is reduced to block means of `K` x `K`
pixels as it is read.

Where the parameters come from:

- Pixel size `UM_PER_PX_FULL` = 0.65 um. An assumption: the files give none (`resolution` is
  -1). Methods 4.4 names a 10x objective and an ORCA-Flash4 camera, whose 6.5 um pixels give
  0.65 um at 10x. The notebook checks it against the 1.5 mm needle footprints (Methods 4.2).
- Electrode footprints: found in the YP channel as dark discs of 1.5 mm diameter ("dark circles
  indicate electrode footprints", the files' image description; needle size from Methods 4.2)
  by a disc-against-ring contrast filter. This attempt's method; the paper placed ROIs by hand
  in MetaMorph (Methods 4.4).
- Background: the mean YP inside the footprints, from Methods 4.4 ("To account for
  'spontaneous' YP uptake, measurements were also performed within the hollow electrodes'
  footprints") and the claims file's reading (subtract it). The disc used has a radius of
  0.5 mm, inside the 0.75 mm needle radius, a standard choice that keeps the footprint's edge out.
- ROI size 200 x 200 um, from Methods 4.4.
- Figure 2 ROIs: 32 ROIs evenly spaced on the bisecting line from the midpoint between the base
  electrodes to the edge of the apex footprint, the claims file's standard choice (opening
  comment, "Figure 2 ROI layout").
- Figure 2 angles: from a 2D conduction model of the Methods 4.3 geometry, readings (B)
  equipotential cylinders of 1.5 mm diameter inside an insulating wall of 35 mm diameter, and
  (C) line sources at the electrode centres, both from the claims file's opening comment.
- Figure 3 ROI: one 200 x 200 um ROI at the centre of the four footprints (Methods 4.4).

Strobe images (000634). Each file holds one series of 300 frames of 512 x 512 pixels. Cells are
segmented on the mean frame; each cell's emission at the two poles along the axis of largest
response is divided by the whole-cell emission (Methods 4.5), and expressed as change from the
mean before the first pulse (the claims file's standard choice). Frames much darker than the rest
(laser flashes that failed) are left out; the threshold, 85% of the median frame mean, is a
standard choice.
"""

from __future__ import annotations

import concurrent.futures as cf
import hashlib
import io

import h5py
import numpy as np
import requests
from scipy import ndimage as ndi
from scipy.signal import fftconvolve

API = "https://api.dandiarchive.org/api"
VERSIONS = {
    "000631": "0.231012.1508",
    "000632": "0.231012.1930",
    "000633": "0.231013.2226",
    "000634": "0.231005.1820",
}

UM_PER_PX_FULL = 0.65      # assumption, see the module docstring
K = 16                     # block size of the reduced images (10.4 um)
UM_PER_PX = UM_PER_PX_FULL * K
NEEDLE_MM = 1.5            # Methods 4.2
BG_RADIUS_MM = 0.5         # standard choice, see the module docstring
ROI_UM = 200.0             # Methods 4.4
N_ROI_FIG2 = 32            # Methods 4.4
YP, MEMBRITE = 1, 0


# ---------------------------------------------------------------- reading the archive

def list_assets(dandiset):
    """Assets of the pinned version, sorted by path."""
    url = f"{API}/dandisets/{dandiset}/versions/{VERSIONS[dandiset]}/assets/?page_size=200"
    out = []
    while url:
        r = requests.get(url, timeout=60).json()
        out += r["results"]
        url = r.get("next")
    return sorted(out, key=lambda a: a["path"])


def _asset_meta(dandiset, asset_id):
    v = VERSIONS[dandiset]
    return requests.get(f"{API}/dandisets/{dandiset}/versions/{v}/assets/{asset_id}/",
                        timeout=60).json()


def _fetch(url, size, block=16_000_000, threads=12):
    def get(a):
        b = min(a + block, size) - 1
        for _ in range(6):
            try:
                r = requests.get(url, headers={"Range": f"bytes={a}-{b}"}, timeout=180)
            except requests.RequestException:
                continue
            if r.status_code == 206 and len(r.content) == b - a + 1:
                return r.content
        raise RuntimeError(f"range {a}-{b} of {url} could not be read")
    with cf.ThreadPoolExecutor(threads) as ex:
        return b"".join(ex.map(get, range(0, size, block)))


def _text(f, path):
    if path not in f:
        return None
    v = f[path][()]
    if isinstance(v, bytes):
        return v.decode()
    if isinstance(v, np.ndarray):
        return [x.decode() if isinstance(x, bytes) else x for x in v.tolist()]
    return v


def _reduce(a, k):
    h, w = a.shape[0] // k * k, a.shape[1] // k * k
    return a[:h, :w].reshape(h // k, k, w // k, k).mean((1, 3), dtype=np.float32)


def _open(dandiset, asset):
    meta = _asset_meta(dandiset, asset["asset_id"])
    url = [u for u in meta["contentUrl"] if "s3" in u][0]
    buf = _fetch(url, meta["contentSize"])
    return h5py.File(io.BytesIO(buf), "r")


def _record(dandiset, asset, f, series):
    d = f[f"acquisition/{series}/data"]
    return dict(
        dandiset=dandiset, asset_id=asset["asset_id"], path=asset["path"],
        subject_id=_text(f, "general/subject/subject_id"),
        session_id=_text(f, "general/session_id"),
        description=_text(f, "session_description"),
        start=_text(f, "session_start_time"),
        strain=_text(f, "general/subject/strain"),
        image_description=f[f"acquisition/{series}"].attrs.get("description"),
        shape=d.shape, dtype=str(d.dtype),
        resolution=float(d.attrs.get("resolution", np.nan)),
        rate=float(f[f"acquisition/{series}/starting_time"].attrs.get("rate", np.nan)),
    )


def load_monolayer(dandiset, asset):
    """One stitched dish image: metadata, reduced channels, pixel hashes and value counts."""
    with _open(dandiset, asset) as f:
        rec = _record(dandiset, asset, f, "ScaningImaging")
        d = f["acquisition/ScaningImaging/data"]
        chans, hashes, stats = [], [], []
        for c in range(d.shape[2]):
            im = d[:, :, c]
            hashes.append(hashlib.sha1(im.tobytes()).hexdigest())
            stats.append(dict(min=int(im.min()), max=int(im.max()),
                              zero=float((im == 0).mean()),
                              saturated=float((im == 65535).mean())))
            chans.append(_reduce(im, K))
            del im
    rec.update(channels=chans, pixel_sha1=hashes, stats=stats)
    return rec


def load_strobe(dandiset, asset):
    """One strobe series of 000634: metadata and the frames (uint16)."""
    with _open(dandiset, asset) as f:
        rec = _record(dandiset, asset, f, "StrobeImaging")
        rec["frames"] = f["acquisition/StrobeImaging/data"][()]
    return rec


def load_dandiset(dandiset, loader, threads=1):
    assets = list_assets(dandiset)
    with cf.ThreadPoolExecutor(threads) as ex:
        return list(ex.map(lambda a: loader(dandiset, a), assets))


# ---------------------------------------------------------------- electrode footprints

def _disk(r):
    y, x = np.mgrid[-r:r + 1, -r:r + 1]
    return (x * x + y * y <= r * r).astype(float)


def _ring(r1, r2):
    y, x = np.mgrid[-r2:r2 + 1, -r2:r2 + 1]
    d = x * x + y * y
    return ((d > r1 * r1) & (d <= r2 * r2)).astype(float)


def _score(yp, r):
    valid = (yp > 0).astype(float)
    s = np.log(np.maximum(yp, 1.0)) * valid
    D, R = _disk(int(round(0.9 * r))), _ring(1.1 * r, 1.5 * r)
    nd, nr = fftconvolve(valid, D, "same"), fftconvolve(valid, R, "same")
    md = fftconvolve(s, D, "same") / np.maximum(nd, 1)
    mr = fftconvolve(s, R, "same") / np.maximum(nr, 1)
    ok = (nd > 0.99 * D.sum()) & (nr > 0.95 * R.sum())
    return np.where(ok, mr - md, -9.0)


def footprints(yp, n, um_per_px=UM_PER_PX, central=0.32, candidates=20):
    """Centres (row, col, in reduced pixels) and scores of the `n` needle footprints.

    Score: mean log YP in a ring of 1.1 to 1.5 needle radii minus the mean in a disc of 0.9
    radii. Candidates are the best-scoring discs, at least 2 radii apart, within `central`
    times the image's smaller side of its centre (the arrays sit in the middle of the dish).
    Of the candidates, the set of `n` with the highest total score whose shape matches the
    array is kept: for 3, a triangle whose shortest side is 3 to 6 mm and whose other two
    sides are 5 to 9 mm (the paper gives no spacing; these bounds only exclude the dish edge
    and debris); for 4, a quadrilateral whose four shortest distances are 3.3 to 4.1 mm and two
    longest 4.9 to 5.6 mm, within 6% of each other (a square of side about 3.7 mm, the
    spacing found in the clear images). A
    standard choice; the notebook shows the result on every image.
    """
    import itertools
    r = NEEDLE_MM * 1000 / 2 / um_per_px
    sc = _score(yp, r)
    yy, xx = np.mgrid[:sc.shape[0], :sc.shape[1]]
    h, w = sc.shape
    sc[(yy - h / 2) ** 2 + (xx - w / 2) ** 2 > (central * min(h, w)) ** 2] = -9.0
    cand = []
    for _ in range(candidates):
        i = np.unravel_index(np.argmax(sc), sc.shape)
        if sc[i] <= -9.0:
            break
        cand.append((float(i[0]), float(i[1]), float(sc[i])))
        sc[(yy - i[0]) ** 2 + (xx - i[1]) ** 2 < (2 * r) ** 2] = -9.0
    best, best_s = None, -np.inf
    for comb in itertools.combinations(cand, n):
        p = np.array(comb)
        d = np.sort([np.hypot(*(p[a, :2] - p[b, :2])) * um_per_px / 1000
                     for a in range(n) for b in range(a + 1, n)])
        if n == 3:
            ok = 3 <= d[0] <= 6 and 5 <= d[1] and d[2] <= 9
        else:
            ok = 3.3 <= d[0] and d[3] <= 4.1 and 4.9 <= d[4] and d[5] <= 5.6 and d[5] < 1.06 * d[4]
        if ok and p[:, 2].sum() > best_s:
            best, best_s = p, p[:, 2].sum()
    return best


def square_footprints(yp, um_per_px=UM_PER_PX, central=0.32, sides_mm=np.arange(3.45, 4.0, 0.05),
                      step_deg=1.5, coarse=4):
    """Centres of the four footprints of the square array, by fitting a square template.

    The footprint score of `footprints` is summed at the four corners of a square of side
    `sides_mm` (3.45 to 3.95 mm, around the 3.7 mm spacing found in the clear images) over every
    rotation and centre, on a map reduced `coarse` times; the best square is kept and each
    corner is refined to the best score within 0.3 mm. A standard choice, used for the square
    array, where some footprints are faint; the notebook shows the result on every image.
    """
    r = NEEDLE_MM * 1000 / 2 / um_per_px
    sc = _score(yp, r)
    h, w = sc.shape
    s = sc[:h // coarse * coarse, :w // coarse * coarse].reshape(
        h // coarse, coarse, w // coarse, coarse).max((1, 3))
    s = np.maximum(s, 0)
    hc, wc = s.shape
    yy, xx = np.mgrid[:hc, :wc]
    inside = (yy - hc / 2) ** 2 + (xx - wc / 2) ** 2 <= (central * min(hc, wc)) ** 2
    best = (-1, None)
    upx = um_per_px * coarse / 1000
    for side in sides_mm:
        for th in np.deg2rad(np.arange(0, 90, step_deg)):
            tot = np.zeros_like(s)
            corners = []
            for a in (0, 90, 180, 270):
                ang = th + np.deg2rad(a) + np.pi / 4
                dy = int(round(side / np.sqrt(2) * np.sin(ang) / upx))
                dx = int(round(side / np.sqrt(2) * np.cos(ang) / upx))
                tot += np.roll(s, (-dy, -dx), axis=(0, 1))
                corners.append((dy, dx))
            tot[~inside] = -1
            i = np.unravel_index(np.argmax(tot), tot.shape)
            if tot[i] > best[0]:
                best = (tot[i], [(i[0] + dy, i[1] + dx) for dy, dx in corners])
    out = []
    win = int(round(300 / um_per_px))
    for cy, cx in best[1]:
        cy, cx = cy * coarse + coarse // 2, cx * coarse + coarse // 2
        sub = sc[max(cy - win, 0):cy + win, max(cx - win, 0):cx + win]
        j = np.unravel_index(np.argmax(sub), sub.shape)
        out.append((float(max(cy - win, 0) + j[0]), float(max(cx - win, 0) + j[1]), float(sub[j])))
    return np.array(out)


def disc_mean(img, centre, radius_px):
    yy, xx = np.ogrid[:img.shape[0], :img.shape[1]]
    m = (yy - centre[0]) ** 2 + (xx - centre[1]) ** 2 <= radius_px ** 2
    return float(img[m].mean())


def background(yp, centres, um_per_px=UM_PER_PX):
    """Mean YP inside the footprints (Methods 4.4), discs of BG_RADIUS_MM."""
    r = BG_RADIUS_MM * 1000 / um_per_px
    return float(np.mean([disc_mean(yp, c, r) for c in centres]))


def roi_mean(img, centre, um_per_px=UM_PER_PX, size_um=ROI_UM):
    """Mean of a square ROI of `size_um` centred at `centre` (reduced pixels)."""
    h = size_um / um_per_px / 2
    r0, r1 = int(round(centre[0] - h)), int(round(centre[0] + h))
    c0, c1 = int(round(centre[1] - h)), int(round(centre[1] + h))
    return float(img[max(r0, 0):r1, max(c0, 0):c1].mean())


def triangle_roles(centres):
    """Apex and the two base electrodes: the apex is opposite the shortest side."""
    p = centres[:, :2]
    d = {(a, b): np.hypot(*(p[a] - p[b])) for a in range(3) for b in range(a + 1, 3)}
    base = min(d, key=d.get)
    apex = ({0, 1, 2} - set(base)).pop()
    return apex, base


def bisector_rois(centres, n=N_ROI_FIG2, um_per_px=UM_PER_PX):
    """Centres of `n` ROIs evenly spaced from the midpoint of the base to the edge of the apex
    footprint (the claims file's standard choice), first at the base. Each ROI tiles 1/n of the
    segment and is centred on it. Also returns the fraction of the way to the apex centre."""
    apex, base = triangle_roles(centres)
    p = centres[:, :2]
    m = (p[base[0]] + p[base[1]]) / 2
    v = p[apex] - m
    L = np.hypot(*v)
    end = L - NEEDLE_MM * 1000 / 2 / um_per_px
    t = (np.arange(n) + 0.5) / n * end
    pts = m[None, :] + (t / L)[:, None] * v[None, :]
    return pts, t / L


def profile(yp, centres, um_per_px=UM_PER_PX):
    """Background-subtracted YP in the bisector ROIs, the background, and the raw values."""
    pts, frac = bisector_rois(centres, um_per_px=um_per_px)
    bg = background(yp, centres, um_per_px)
    raw = np.array([roi_mean(yp, q, um_per_px) for q in pts])
    return raw - bg, bg, raw


# ---------------------------------------------------------------- field models (Methods 4.3)

def field_line_sources(el_mm, volts, pts_mm, radius_mm=NEEDLE_MM / 2):
    """Reading (C): each electrode a line source at its centre, in an unbounded medium.

    The strengths q and a constant C are solved so that the potential on each electrode's surface
    (at one radius from its centre, the others taken at their centres) equals its voltage, with
    the sum of the q zero (no net current). Returns the field (Ey, Ex) in V/mm at `pts_mm`.
    """
    el = np.asarray(el_mm, float)
    n = len(el)
    A = np.zeros((n + 1, n + 1))
    b = np.zeros(n + 1)
    for i in range(n):
        for j in range(n):
            dist = radius_mm if i == j else np.hypot(*(el[i] - el[j]))
            A[i, j] = np.log(dist)
        A[i, n] = 1.0
        b[i] = volts[i]
    A[n, :n] = 1.0
    q = np.linalg.solve(A, b)[:n]
    pts = np.asarray(pts_mm, float)
    E = np.zeros_like(pts)
    for i in range(n):
        d = pts - el[i]
        E -= q[i] * d / (d ** 2).sum(1, keepdims=True)
    return E


def field_fd(el_mm, volts_list, pts_mm, dish_mm=35.0, h_mm=0.05, radius_mm=NEEDLE_MM / 2):
    """Reading (B): 2D conduction model, finite differences on a `h_mm` grid.

    Equipotential discs of the needle radius at `el_mm` (mm, relative to the dish centre) inside
    an insulating circular wall of `dish_mm` diameter (Methods 4.3; parallel cylinders through the
    full depth make the problem 2D). Uniform conductivity. One field (Ey, Ex in V/mm) per entry
    of `volts_list`, evaluated at `pts_mm` by bilinear interpolation of the gradient.
    """
    from scipy.sparse import coo_matrix
    from scipy.sparse.linalg import splu
    from scipy.interpolate import RegularGridInterpolator
    R = dish_mm / 2
    n = int(np.ceil(2 * R / h_mm)) + 1
    ax = -R + h_mm * np.arange(n)
    Y, X = np.meshgrid(ax, ax, indexing="ij")
    inside = Y ** 2 + X ** 2 <= R ** 2
    el = np.asarray(el_mm, float)
    which = -np.ones(Y.shape, int)
    for i, (ey, ex) in enumerate(el):
        which[(Y - ey) ** 2 + (X - ex) ** 2 <= radius_mm ** 2] = i
    free = inside & (which < 0)
    idx = -np.ones(Y.shape, int)
    idx[free] = np.arange(free.sum())
    rows, cols, vals = [], [], []
    bmat = np.zeros((free.sum(), len(el)))
    fy, fx = np.nonzero(free)
    k = idx[fy, fx]
    diag = np.zeros(len(k))
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        ny, nx = fy + dy, fx + dx
        okb = (ny >= 0) & (ny < n) & (nx >= 0) & (nx < n)
        ny, nx = np.clip(ny, 0, n - 1), np.clip(nx, 0, n - 1)
        nb_in = okb & inside[ny, nx]          # neighbours outside the wall: no flux
        diag += nb_in
        f = nb_in & (which[ny, nx] < 0)
        rows += list(k[f]); cols += list(idx[ny[f], nx[f]]); vals += [-1.0] * int(f.sum())
        e = nb_in & (which[ny, nx] >= 0)
        np.add.at(bmat, (k[e], which[ny[e], nx[e]]), 1.0)
    rows += list(k); cols += list(k); vals += list(diag)
    A = coo_matrix((vals, (rows, cols)), shape=(len(k), len(k))).tocsc()
    lu = splu(A)
    out = []
    for volts in volts_list:
        phi = np.zeros(Y.shape)
        for i, v in enumerate(volts):
            phi[which == i] = v
        phi[free] = lu.solve(bmat @ np.asarray(volts, float))
        gy, gx = np.gradient(phi, h_mm)
        iy = RegularGridInterpolator((ax, ax), -gy)
        ix = RegularGridInterpolator((ax, ax), -gx)
        out.append(np.stack([iy(pts_mm), ix(pts_mm)], 1))
    return out


def angle_deg(E1, E2):
    c = (E1 * E2).sum(1) / np.linalg.norm(E1, axis=1) / np.linalg.norm(E2, axis=1)
    return np.degrees(np.arccos(np.clip(c, -1, 1)))


def roi_angles(centres, shape, um_per_px=UM_PER_PX, model="B"):
    """Angle between the field vectors of the two paired-pulse configurations (one base
    electrode at 1 V, the other base electrode and the apex at 0; and the mirror) at the centre
    of each bisector ROI, with the dish centre at the image centre."""
    apex, base = triangle_roles(centres)
    cen = np.array(shape) / 2
    el = (centres[:, :2] - cen) * um_per_px / 1000
    pts, _ = bisector_rois(centres, um_per_px=um_per_px)
    pts = (pts - cen) * um_per_px / 1000
    v1 = [0.0, 0.0, 0.0]; v1[base[0]] = 1.0
    v2 = [0.0, 0.0, 0.0]; v2[base[1]] = 1.0
    if model == "B":
        E1, E2 = field_fd(el, [v1, v2], pts)
    else:
        E1 = field_line_sources(el, v1, pts)
        E2 = field_line_sources(el, v2, pts)
    return angle_deg(E1, E2), np.linalg.norm(E1, axis=1), np.linalg.norm(E2, axis=1)


# ---------------------------------------------------------------- strobe imaging (000634)

FRAME_NS = 50.0        # Methods 4.5 ("50 ns steps"); the files' rate says 25 ns, see the notebook
PULSE_NS = 300.0       # Results 2.4
N_PULSES = 24          # Results 2.4, 12 to each base electrode


def good_frames(frames, frac=0.85):
    """Frames whose mean is at least `frac` of the median frame mean (failed flashes are dark)."""
    m = frames.reshape(len(frames), -1).mean(1)
    return m >= frac * np.median(m)


def segment_cells(frames, good, min_px=1500):
    """Cells on the mean of the good frames: smoothed image above the 20th percentile plus a
    quarter of the range to the 99.5th, opened, holes filled; touching cells are split by a
    watershed on the distance transform. Objects under `min_px` pixels or touching the border
    are dropped (standard choices). Returns the label image and the background level."""
    from skimage.segmentation import watershed
    from skimage.feature import peak_local_max
    m = frames[good].mean(0).astype(float)
    bg = float(np.percentile(m, 20))
    sm = ndi.gaussian_filter(m, 2)
    mask = sm > bg + 0.25 * (np.percentile(sm, 99.5) - bg)
    mask = ndi.binary_fill_holes(ndi.binary_opening(mask, iterations=2))
    dist = ndi.distance_transform_edt(mask)
    pk = peak_local_max(dist, min_distance=20, labels=ndi.label(mask)[0], exclude_border=False)
    markers = np.zeros(mask.shape, int)
    markers[tuple(pk.T)] = np.arange(1, len(pk) + 1)
    lab = watershed(-dist, markers, mask=mask)
    out = np.zeros_like(lab)
    j = 0
    for i in range(1, lab.max() + 1):
        c = lab == i
        if c.sum() < min_px:
            continue
        ys, xs = np.nonzero(c)
        if ys.min() == 0 or xs.min() == 0 or ys.max() == c.shape[0] - 1 or xs.max() == c.shape[1] - 1:
            continue
        j += 1
        out[c] = j
    return out, bg


PRE = 15               # frames 1 to 14 are taken as before the train (standard choice, checked)


def pole_traces(frames, good, cell, bg):
    """Emission at the two poles of a cell, each divided by the whole-cell emission (Methods 4.5),
    as % change from its mean over the good frames before the train.

    The pole axis is the direction of the cell's dipole response: the first angular Fourier
    component of (frame minus the mean of the good frames before `PRE`) over the cell's pixels,
    squared so that alternating responses add (sign-free). Poles are the sectors within 45
    degrees of the axis on either side. The train onset is the first good frame after `PRE`
    from which the absolute difference between the poles, averaged over 3 frames, exceeds 5
    standard deviations of its values before `PRE` (a standard choice), and the baseline is the
    mean of the good frames before the onset. Returns (pole a, pole b, axis in degrees from +x
    with y down the rows, onset frame).
    """
    f = frames.astype(np.float32)
    ys, xs = np.nonzero(cell)
    cy, cx = ys.mean(), xs.mean()
    ang = np.arctan2(ys - cy, xs - cx)
    pre = good.copy(); pre[PRE:] = False
    base = f[pre][:, ys, xs].mean(0)
    d = f[good][:, ys, xs] - base
    z = (d * np.exp(1j * ang)[None, :]).sum(1)
    axis = np.angle((z ** 2).sum()) / 2
    whole = f[:, ys, xs].mean(1) - bg
    raw = []
    for a0 in (axis, axis + np.pi):
        sec = np.cos(ang - a0) > np.cos(np.pi / 4)
        raw.append((f[:, ys[sec], xs[sec]].mean(1) - bg) / whole)
    dif = np.where(good, np.abs(raw[0] - raw[1]), np.nan)
    noise = np.nanstd(np.where(pre, raw[0] - raw[1], np.nan))
    sm = np.array([np.nanmean(dif[i:i + 3]) for i in range(len(dif))])
    later = np.nonzero((np.arange(len(sm)) >= PRE) &
                       (sm - np.nanmean(dif[pre]) > 5 * noise))[0]
    onset = int(later[0]) if len(later) else PRE
    pre2 = good.copy(); pre2[onset:] = False
    out = []
    for r in raw:
        s = 100 * (r / r[pre2].mean() - 1)
        s[~good] = np.nan
        out.append(s)
    return out[0], out[1], float(np.degrees(axis)), onset


def train_window(traces, good, n=int(N_PULSES * PULSE_NS / FRAME_NS)):
    """Start of the pulse train for a set of aligned traces (cells x frames): the start `s` that
    maximizes the mean absolute response inside [s, s + n) minus outside it, over starts 10 to 50
    (the train starts near frame 22 in every file). A standard choice, shown in the notebook."""
    a = np.nanmean(np.abs(np.asarray(traces)), 0)
    best = None
    for s0 in range(10, 51):
        v = np.nanmean(a[s0:s0 + n]) - np.nanmean(np.r_[a[1:s0], a[s0 + n:]])
        if best is None or v > best[1]:
            best = (s0, v)
    return best[0]


def pulse_segments(trace, start, step=int(PULSE_NS / FRAME_NS), n=N_PULSES):
    """Mean of a trace over each pulse of the train (6 frames of 50 ns per 300 ns pulse)."""
    return np.array([np.nanmean(trace[start + i * step:start + (i + 1) * step]) for i in range(n)])


def best_phase(traces, start, step=int(PULSE_NS / FRAME_NS)):
    """Shift of the pulse grid (-3 to +3 frames from `start`) that maximizes the alternation of
    the pulse means of the traces, for the sawtooth reading; the pulses' timing is not in the
    files. A standard choice, shown in the notebook."""
    best = None
    for sh in range(-3, 4):
        alt = np.mean([np.abs(np.diff(pulse_segments(t, start + sh))).mean() for t in traces])
        if best is None or alt > best[1]:
            best = (start + sh, alt)
    return best[0]


# ---------------------------------------------------------------- Figure 4 measures

def near_rois(centres, offsets_um=(100, 500), um_per_px=UM_PER_PX):
    """ROI centres outside each footprint, `offsets_um` beyond its edge, on the line from the
    electrode toward the array centre (the claims file's readings for "near")."""
    p = centres[:, :2]
    c = p.mean(0)
    out = {}
    for off in offsets_um:
        rr = (NEEDLE_MM * 1000 / 2 + off) / um_per_px
        out[off] = [p[i] + (c - p[i]) / np.hypot(*(c - p[i])) * rr for i in range(len(p))]
    return out


def grid_rois(img_shape, centres, um_per_px=UM_PER_PX, reach_mm=4.0):
    """Centres of a grid of 200 um ROIs, 200 um apart, within `reach_mm` of the array centre and
    with the whole ROI outside every footprint (a standard choice)."""
    p = centres[:, :2]
    c = p.mean(0)
    step = ROI_UM / um_per_px
    reach = reach_mm * 1000 / um_per_px
    ys = np.arange(c[0] - reach, c[0] + reach + 1, step)
    xs = np.arange(c[1] - reach, c[1] + reach + 1, step)
    Y, X = np.meshgrid(ys, xs, indexing="ij")
    pts = np.stack([Y.ravel(), X.ravel()], 1)
    keep = np.hypot(*(pts - c).T) <= reach
    clear = (NEEDLE_MM * 1000 / 2 + ROI_UM / np.sqrt(2)) / um_per_px
    for q in p:
        keep &= np.hypot(*(pts - q).T) > clear
    keep &= (pts[:, 0] > step) & (pts[:, 1] > step)
    keep &= (pts[:, 0] < img_shape[0] - step) & (pts[:, 1] < img_shape[1] - step)
    return pts[keep]


def box_mean(img, size_um=ROI_UM, um_per_px=UM_PER_PX):
    """Mean over a square of `size_um` around every pixel (uniform filter)."""
    return ndi.uniform_filter(img.astype(float), size=max(int(round(size_um / um_per_px)), 1))
