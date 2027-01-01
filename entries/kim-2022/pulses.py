"""Loading and measures for the datasets of Kim et al. (2022), doi:10.1016/j.bioelechem.2022.108319."""
import json
import os
import struct
import threading
import time
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import requests

API = "https://api.dandiarchive.org/api"
VERSIONS = {  # the only published version of each dataset
    "000489": "0.230518.1811",
    "000448": "0.230421.1844",
    "000548": "0.230519.1825",
    "000549": "0.230519.2043",
    "000550": "0.230520.1609",
}


# ---------------------------------------------------------------- streaming
def list_assets(dandiset):
    url = f"{API}/dandisets/{dandiset}/versions/{VERSIONS[dandiset]}/assets/?page_size=1000"
    with urllib.request.urlopen(url) as r:
        res = json.load(r)["results"]
    return sorted(((a["path"], a["asset_id"], a["size"]) for a in res))


class Remote:
    """A read-only file over HTTP: block cache for HDF5 metadata, plain ranges for the data."""

    def __init__(self, asset_id, block=1 << 16):
        self.s = requests.Session()
        self.s.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=32))
        r = self.s.get(f"{API}/assets/{asset_id}/download/", headers={"Range": "bytes=0-0"})
        r.raise_for_status()
        self.url, self.n = r.url, int(r.headers["Content-Range"].split("/")[1])
        self.p, self.block, self.cache = 0, block, {}

    def fetch(self, a, b):
        for k in range(6):
            try:
                r = self.s.get(self.url, headers={"Range": f"bytes={a}-{b - 1}"}, timeout=60)
                r.raise_for_status()
                if len(r.content) == b - a:
                    return r.content
            except requests.RequestException:
                if k == 5:
                    raise
            time.sleep(2**k)
        raise OSError(f"short read of {self.url}")

    def seek(self, o, w=0):
        self.p = o + (0, self.p, self.n)[w]
        return self.p

    def tell(self):
        return self.p

    def read(self, n=-1):
        n = self.n - self.p if n < 0 else min(n, self.n - self.p)
        if n <= 0:
            return b""
        i0, i1 = self.p // self.block, (self.p + n - 1) // self.block
        for i in range(i0, i1 + 1):
            if i not in self.cache:
                self.cache[i] = self.fetch(i * self.block, min(self.n, (i + 1) * self.block))
        o = self.p - i0 * self.block
        self.p += n
        return b"".join(self.cache[i] for i in range(i0, i1 + 1))[o:o + n]

    def readinto(self, b):
        d = self.read(len(b))
        b[:len(d)] = d
        return len(d)

    def flush(self):
        pass


def text(x):
    return x.decode() if isinstance(x, bytes) else x


def open_asset(asset_id):
    """The remote file, its one image series' dataset, and its text metadata."""
    rem = Remote(asset_id)
    f = h5py.File(rem, "r")
    name = list(f["acquisition"])[0]
    d = f["acquisition"][name]["data"]
    meta = dict(series=name, n_series=len(f["acquisition"]),
                description=text(f["session_description"][()]),
                start=text(f["session_start_time"][()]),
                session=text(f["general/session_id"][()]),
                subject=text(f["general/subject/subject_id"][()]),
                series_description=text(f["acquisition"][name].attrs["description"]),
                unit=text(d.attrs["unit"]), shape=d.shape, dtype=str(d.dtype))
    return rem, d, meta


def chunk_index(rem, d, pool):
    """Offset in the array, byte offset and size of every chunk.

    Reads the HDF5 version 1 B-tree level by level with concurrent requests (h5py reads its 300
    nodes one after another, which takes 40 s per file over HTTP)."""
    nd = d.ndim
    dims = struct.pack(f"<{nd + 1}I", *d.chunks, d.dtype.itemsize)
    head = rem.fetch(0, min(rem.n, 1 << 16))
    at = head.index(bytes([3, 2, nd + 1]), max(0, head.index(dims) - 11))
    root = struct.unpack("<Q", head[at + 3:at + 11])[0]
    ks = 8 + 8 * (nd + 1)  # key: size, filter mask, offsets
    nodes, out = [root], []
    while nodes:
        nxt = []
        for b in pool.map(lambda a: rem.fetch(a, min(rem.n, a + 24 + 64 * (ks + 8) + ks)), nodes):
            assert b[:5] == b"TREE\x01"
            level, used = b[5], struct.unpack("<H", b[6:8])[0]
            for i in range(used):
                o = 24 + i * (ks + 8)
                size, mask = struct.unpack("<II", b[o:o + 8])
                off = struct.unpack(f"<{nd}Q", b[o + 8:o + 8 + 8 * nd])
                child = struct.unpack("<Q", b[o + ks:o + ks + 8])[0]
                if level:
                    nxt.append(child)
                else:
                    assert mask == 0
                    out.append((off, child, size))
        nodes = nxt
    assert len(out) == int(np.prod([-(-s // c) for s, c in zip(d.shape, d.chunks)]))
    return sorted(out, key=lambda c: c[1])


def stream_chunks(rem, d, use, pool, keep=lambda off: True, span=1 << 22):
    """Fetch the chunks to keep in ranges of up to `span` bytes and call use(offset, array)."""
    groups = [[]]
    for c in chunk_index(rem, d, pool):
        if not keep(c[0]):
            continue
        g = groups[-1]
        if g and (c[1] != g[-1][1] + g[-1][2] or c[1] + c[2] - g[0][1] > span):
            groups.append(g := [])
        g.append(c)

    def work(g):
        a = g[0][1]
        b = rem.fetch(a, g[-1][1] + g[-1][2])
        for off, o, n in g:
            use(off, np.frombuffer(zlib.decompress(b[o - a:o - a + n]), d.dtype).reshape(d.chunks))

    for _ in pool.map(work, groups):
        pass


BIN = 10  # pixels; a standard choice, 32 times finer than the 200 um ROI
PIXEL = 0.65e-3  # mm. Not in the files. 6.5 um camera pixel (ORCA-Flash4) over the 10x objective,
#                  Methods 2.5; checked against the electrodes, 4.5 mm apart centre to centre.
STEP = BIN * PIXEL
BOX = (5.5, 4.6)  # mm from the image centre, down and across: holds both electrodes and both lines


def load_binned(asset_id, threads=12):
    """The central BOX of a stitched image, as means over BIN x BIN pixels, and metadata.

    Returns (2, rows, columns) with the array's full extent. Channel 0 is MemBrite and channel 1 is
    YO-PRO-1. Bins outside the box, or with any pixel of 0 (outside the stitched tiles), are NaN.
    No image is held whole."""
    rem, d, meta = open_asset(asset_id)
    n0, n1 = (-(-s // BIN) for s in d.shape[:2])
    tot, bad = np.zeros((2, n0, n1)), np.zeros((2, n0, n1), np.int32)
    lock = threading.Lock()

    def use(off, a):
        r0, c0, ch = off
        a = a[: d.shape[0] - r0, : d.shape[1] - c0, 0]
        if not a.any():
            return
        e = [np.unique(np.r_[0, np.arange(-o % BIN, m, BIN)]) for o, m in zip((r0, c0), a.shape)]
        s = [np.add.reduceat(np.add.reduceat(x, e[0], 0, dtype=np.int64), e[1], 1)
             for x in (a, a == 0)]
        i, j = r0 // BIN, c0 // BIN
        k = np.s_[ch, i:i + s[0].shape[0], j:j + s[0].shape[1]]
        with lock:
            tot[k] += s[0]
            bad[k] += s[1]

    def keep(off):
        return all(o + c > s / 2 - w / PIXEL and o < s / 2 + w / PIXEL
                   for o, c, s, w in zip(off, d.chunks, d.shape, BOX))

    with ThreadPoolExecutor(threads) as pool:
        stream_chunks(rem, d, use, pool, keep)
    img = (tot / BIN**2).astype(np.float32)
    img[(tot == 0) | (bad > 0)] = np.nan
    crop_to_box(img)
    return img, meta


def crop_to_box(img):
    for ax, w in ((1, BOX[0]), (2, BOX[1])):
        q = np.abs(np.arange(img.shape[ax]) - img.shape[ax] / 2) * STEP > w
        img[(slice(None),) * ax + (q,)] = np.nan


def load_movie(asset_id, threads=12):
    """A strobe imaging recording, (frames, rows, columns) uint16, and metadata."""
    rem, d, meta = open_asset(asset_id)
    out = np.zeros(d.shape, d.dtype)

    def use(off, a):
        k = tuple(slice(o, min(o + c, s)) for o, c, s in zip(off, d.chunks, d.shape))
        out[k] = a[tuple(slice(0, s.stop - s.start) for s in k)]

    with ThreadPoolExecutor(threads) as pool:
        stream_chunks(rem, d, use, pool)
    return out, meta


# ---------------------------------------------------------------- electric field
RADIUS, HALF = 0.75, 2.25  # mm: 1.5 mm needles, 3 mm side to side (Methods 2.2 and 2.3)
FOCUS = np.sqrt(HALF**2 - RADIUS**2)


def field_per_volt(x, y):
    """Field (kV/cm for 1 kV) at x along aa' and y along bb' from the midpoint, in mm.

    The paper's finite element output is not deposited. Its geometry (Methods 2.3: two cylinders
    orthogonal to the glass and touching it, through a 3.5 mm layer of solution) does not change
    with height, and the glass, the air and the dish wall do not conduct, so the field is that of
    two parallel conducting cylinders in two dimensions, which has a closed form. The dish wall,
    17.5 mm away, is left out (wall_effect gives its size)."""
    k = 1 / (2 * np.arccosh(HALF / RADIUS))  # potential k ln(r1 / r2) for 1 V
    r1, r2 = (x + FOCUS) ** 2 + y**2, (x - FOCUS) ** 2 + y**2
    ex = k * ((x + FOCUS) / r1 - (x - FOCUS) / r2)
    ey = k * (y / r1 - y / r2)
    return 10 * np.hypot(ex, ey)  # 1/mm to 1/cm


def wall_effect(radius=17.5):
    """Field at the centre with the insulating dish wall over that without it (image charges)."""
    far = radius**2 / FOCUS
    return (1 / FOCUS + 1 / far) / (1 / FOCUS) / (
        1 + np.log((far + HALF - RADIUS) / (far - HALF + RADIUS)) / np.arccosh(HALF / RADIUS))


# ---------------------------------------------------------------- monolayer images
ROI = 0.2  # mm, square (Methods 2.5)


def find_electrodes(yp, coarse=6, separations=(4.35, 4.56)):
    """Centres (row, column, in bins) of the left and right electrode footprints.

    A footprint is a disc whose edge is dark in YO-PRO-1 against the monolayer around it. Its edge
    band (0.5 to 0.7 mm from the centre) is used, not its middle, which is itself stained in dishes
    given microsecond pulses. The band and a ring outside it are matched to the log image, and the
    pair with the highest summed score is taken among those 4.35 to 4.55 mm apart (4.5 mm in Methods
    2.2) and within 15 degrees of horizontal. The score is mostly capped, so that one very sharp
    edge does not decide it."""
    from scipy.signal import fftconvolve

    b = coarse * STEP
    n = (min(yp.shape) // coarse) * coarse
    m = n // coarse
    q = np.mgrid[:m, :m]
    r = np.hypot(q[0] - m / 2, q[1] - m / 2) * b
    h = int(np.ceil(1.05 / b))
    d = np.hypot(*(np.mgrid[-h:h + 1, -h:h + 1] * b))
    inn, out = (d > 0.5) & (d < 0.7), (d > 0.8) & (d < 1.05)
    y = yp[:n, :n].reshape(m, coarse, m, coarse).mean((1, 3))
    y = np.where(y > 20000, np.nan, y)
    z = np.log(np.clip(y - 0.9 * np.nanpercentile(y[r < 6], 1), 5, None))
    z = np.where((r > 6) | np.isnan(z), np.nanmedian(z[r < 6]), z)
    t = fftconvolve(z, out / out.sum() - inn / inn.sum(), mode="same")
    s = np.minimum(t, 1.5) + 0.2 * t
    s[r > 4] = -9
    best = (-np.inf,)
    for sep in np.arange(*separations, 0.05):
        for a in np.deg2rad(np.arange(-15, 15.5, 1)):
            dy, dx = int(round(sep * np.sin(a) / b)), int(round(sep * np.cos(a) / b))
            A = s[max(0, -dy):m - max(0, dy), :m - dx]
            B = s[max(0, dy):m + min(0, dy), dx:]
            t = A + B
            k = np.unravel_index(t.argmax(), t.shape)
            if t[k] > best[0]:
                best = (t[k], k[0] + max(0, -dy), k[1], dy, dx)
    _, i, j, dy, dx = best
    c = lambda v: v * coarse + (coarse - 1) / 2
    return np.array([[c(i), c(j)], [c(i + dy), c(j + dx)]])


def roi_mean(img, centre, along):
    """Mean of img (channels, rows, columns) in one ROI turned to the electrode axis `along`."""
    u = (np.arange(-15, 16) * STEP) * (ROI / (31 * STEP))
    a, b = np.meshgrid(u, u)
    r = centre[0] + (a * along[0] + b * along[1]) / STEP
    c = centre[1] + (a * along[1] - b * along[0]) / STEP
    return np.nanmean(img[:, np.rint(r).astype(int), np.rint(c).astype(int)], axis=(1, 2))


BB = np.round(np.arange(-20, 21) * ROI, 1)  # mm from the centre, contiguous ROI
AA = np.round(np.arange(-7, 8) * ROI, 1)  # to 1.4 mm. Beyond 1.2 mm the field changes by more than
#                 the 20% within a ROI that Methods 2.5 gives as the maximum, so 1.4 mm is a variant


def measure(img):
    """Fluorescence per ROI along bb' and aa' and in the two footprints, for one dish."""
    el = find_electrodes(img[1])
    d = el[1] - el[0]
    sep = np.hypot(*d) * STEP
    along, mid = d / np.hypot(*d), el.mean(0)
    across = np.array([-along[1], along[0]])
    if across[0] > 0:
        across = -across  # positive bb' is towards the top of the image
    bb = np.array([roi_mean(img, mid + y / STEP * across, along) for y in BB])
    aa = np.array([roi_mean(img, mid + x / STEP * along, along) for x in AA])
    grid = [(i * ROI, j * ROI) for i in range(-2, 3) for j in range(-2, 3) if i * i + j * j < 6]
    foot = []
    for e in el:
        t = np.array([roi_mean(img, e + np.array(g) / STEP, along) for g in grid])
        foot.append(np.median(t, axis=0))
    foot = np.array(foot)
    return dict(electrodes=el, separation=sep, tilt=np.degrees(np.arctan2(-d[0], d[1])),
                bb=bb, aa=aa, foot=foot)


def footprints_apart(foot):
    """YO-PRO-1 of the more stained footprint over that of the other."""
    return foot[:, 1].max() / foot[:, 1].min()


def yp_uptake(roi, foot, background):
    """YP = YP_ROI x MB_0 / MB_ROI - YP_0 (Methods 2.5).

    MB_0 and YP_0 are "measured within the electrodes' footprints", which the paper takes as cells
    "not exposed to the electric field" that show the spontaneous uptake. It does not say how the
    two footprints are combined. background="mean" is the mean of both, as the plural suggests.
    background="lower" is the footprint with the lower YO-PRO-1. The notebook assumes the mean for
    nanosecond pulses and the lower for microsecond pulses, where one footprint is itself stained
    far above the unexposed monolayer, and shows each rule for every dish as variants. Within a
    footprint the median of the 200 um ROI tiled in it is used, so that a piece of debris does not
    set it, and a footprint whose MemBrite is over twice the median of the dish's ROI is dropped."""
    f = foot[foot[:, 0] < 2 * np.median(roi[:, 0])]  # drops a footprint covered by debris
    f = f.mean(0) if background == "mean" else f[np.argmin(f[:, 1])]
    return roi[:, 1] * f[0] / roi[:, 0] - f[1]


def channel_match(img, el, half=1.2):
    """Whether the two channels show the same cells: correlation of MemBrite and YO-PRO-1 after
    removing structure over 65 um, within `half` mm of the centre between the electrodes, and the
    largest absolute correlation over shifts of 65 to 195 um, as the null."""
    from scipy.ndimage import uniform_filter

    r, c = np.rint(el.mean(0)).astype(int)
    h = int(half / STEP)
    x = np.log(np.nan_to_num(img[:, r - h:r + h, c - h:c + h], nan=1.0))
    x = np.array([v - uniform_filter(v, 11) for v in x])
    cc = lambda i, j: np.corrcoef(x[0, 30:-30, 30:-30].ravel(),
                                  x[1, 30 + i:2 * h - 30 + i, 30 + j:2 * h - 30 + j].ravel())[0, 1]
    null = [abs(cc(i, j)) for i in range(-30, 31, 10) for j in range(-30, 31, 10) if i or j]
    return cc(0, 0), max(null)


# ---------------------------------------------------------------- strobe imaging
DT = 25  # ns between frames (Methods 2.6; the files give the rate as 40 MHz)
PERIOD, WIDTH = 48, 24  # frames: 1.2 us at 833 kHz, and the 600 ns pulse


def lit_frames(movie):
    """Frames in which the laser fired: field mean above 3/4 of the recording's median."""
    m = movie[:, ::4, ::4].mean((1, 2), dtype=np.float64)
    return m > 0.75 * np.median(m)


def segment_cells(mean_image, min_area=1000, max_area=6500, level=0.45):
    """Label image of the whole, single cells of a field, from its mean image alone.

    A cell's edge is where the image falls to `level` of the brightness around it (bright membrane,
    so close to half height). Touching cells are split by a watershed on the distance to the
    background. Left out are cells cut by the border, very small or large, and outlines that are
    not convex (solidity below 0.9: clumps that were not split). The paper does not say how cells
    were chosen; none is chosen or left out here by its response."""
    from scipy import ndimage as ndi
    from skimage.feature import peak_local_max
    from skimage.measure import label, regionprops
    from skimage.segmentation import watershed

    z = np.clip(ndi.gaussian_filter(mean_image, 1.0) - np.percentile(mean_image, 5), 0, None)
    top = ndi.gaussian_filter(ndi.percentile_filter(z[::4, ::4], 90, size=15), 4)
    top = ndi.zoom(top, 4, order=1)[:z.shape[0], :z.shape[1]]
    fg = (z > level * top) & (z > 40)
    fg = ndi.binary_opening(ndi.binary_fill_holes(fg), iterations=4)
    dist = ndi.gaussian_filter(ndi.distance_transform_edt(fg), 2)
    pk = peak_local_max(dist, min_distance=14, threshold_abs=9, labels=label(fg), exclude_border=False)
    mk = np.zeros(fg.shape, int)
    mk[tuple(pk.T)] = np.arange(1, len(pk) + 1)
    lab = watershed(-dist, mk, mask=fg)
    for p in regionprops(lab):
        r0, c0, r1, c1 = p.bbox
        cut = min(r0, c0) <= 2 or r1 >= fg.shape[0] - 2 or c1 >= fg.shape[1] - 2
        if cut or not min_area <= p.area <= max_area or p.solidity < 0.9:
            lab[lab == p.label] = 0
    return lab


POLES = {"rim30": (8, 30), "rim45": (8, 45), "thin30": (4, 30),  # depth in pixels, half angle
         "circle3": (3, None)}  # radius in pixels


def cell_masks(lab, pole):
    """For each cell: all its pixels, and its pole regions towards the top and bottom of the image.

    A pole is the part of the cell within `depth` pixels of its edge (0.27 um per pixel) and within
    `angle` degrees of the field axis, seen from the cell's centre, or ("circle3") a circle of
    `depth` pixels in radius that touches the edge where the axis through the centre crosses it.
    The size of the regions is not in the paper, so all of them are the attempt's own readings. The
    circle comes from a web search's summary of the methods paper that Methods 2.6 cites (ref. 44,
    doi:10.1016/j.bioelechem.2021.107929), whose text could not be opened, so it is unconfirmed."""
    from scipy.ndimage import distance_transform_edt

    depth, angle = POLES[pole]
    out = []
    for k in np.unique(lab)[1:]:
        m = lab == k
        r, c = np.nonzero(m)
        rim = m & (distance_transform_edt(m) <= depth)
        y, x = np.mgrid[:m.shape[0], :m.shape[1]]
        if angle is None:
            on_axis = np.flatnonzero(m[:, int(round(c.mean()))])
            out.append((m, *(m & (np.hypot(y - q, x - c.mean()) <= depth)
                             for q in (on_axis[0] + depth, on_axis[-1] - depth))))
            continue
        a = np.degrees(np.arctan2(np.abs(x - c.mean()), y - r.mean()))
        out.append((m, rim & (a > 180 - angle), rim & (a < angle)))
    return out


def strobe_traces(movie, lit, lab, pole="rim30"):
    """Mean counts of each cell, its top pole and its bottom pole: (cells, 3, frames), unlit NaN,
    and the background (5th percentile of each frame)."""
    flat = movie.reshape(len(movie), -1)
    tr = np.array([[flat[:, np.flatnonzero(m)].mean(1, dtype=np.float64) for m in ms]
                   for ms in cell_masks(lab, pole)])
    bg = np.percentile(movie[:, ::4, ::4].reshape(len(movie), -1), 5, axis=1)
    tr[..., ~lit] = np.nan
    return tr, bg


def pole_signal(tr, bg, subtract):
    """Pole counts over whole-cell counts (Methods 2.6), as (cells, 2 poles, frames).

    subtract: take off the field's background (5th percentile of the frame) first. The paper does
    not mention a background."""
    x = tr - bg if subtract else tr
    return x[:, 1:] / x[:, :1]


def charging(t, a, tau):
    return a * (1 - np.exp(-t / tau))


def find_onset(sig, search):
    """First frame of the first pulse in a recording put in order of delay.

    The files do not give the delay of the first frame. The mean over cells of the top minus the
    bottom pole is fitted with a flat line, then exponential charging from the onset, over 30 frames
    before to 24 after each candidate; the onset with the lowest residual is taken."""
    y = np.nanmean(sig[:, 0] - sig[:, 1], axis=0)
    best = (np.inf,)
    for on in range(*search):
        k = np.arange(on - 30, on + WIDTH)
        v = y[k]
        ok = np.isfinite(v)
        for tau in np.arange(2, 25, 0.5):
            X = np.c_[np.ones(len(k)), np.where(k >= on, 1 - np.exp(-(k - on) / tau), 0)][ok]
            c, *_ = np.linalg.lstsq(X, v[ok], rcond=None)
            r = ((v[ok] - X @ c) ** 2).sum()
            if r < best[0]:
                best = (r, on, tau)
    return best[1]


def align_cells(fwd, rev, on_f, on_r, before=40, after=330):
    """Percent difference from rest for each cell and pole, the two trials averaged (Methods 2.6).

    Frame `before` of the output is the first frame of the first pulse. The 40 frames before the
    pulse are 100%. A frame missing in one trial is taken from the other."""
    out = []
    for s, on in ((fwd, on_f), (rev, on_r)):
        w = s[..., on - before:on + after]
        out.append(100 * (w / np.nanmean(w[..., :before], axis=-1, keepdims=True) - 1))
    return np.nanmean(out, axis=0)


# ---------------------------------------------------------------- statistics and fits
def student(a, b, paired=False):
    """Two-sided Student's t-test (Methods 2.5): p, or NaN when it cannot be computed.

    Unpaired is the equal-variance test; it is written out so that a group of one dish, which some
    conditions of the datasets have, can still be compared through the other group's variance."""
    from scipy import stats

    a, b = np.asarray(a, float), np.asarray(b, float)
    if paired:
        return float(stats.ttest_rel(a, b).pvalue) if len(a) > 1 else np.nan
    df = len(a) + len(b) - 2
    if df < 1:
        return np.nan
    v = (((a - a.mean()) ** 2).sum() + ((b - b.mean()) ** 2).sum()) / df
    t = (a.mean() - b.mean()) / np.sqrt(v * (1 / len(a) + 1 / len(b)))
    return float(2 * stats.t.sf(abs(t), df))


def fit_exp(e, y):
    """Least squares fit of y = A exp(k e) on linear values. Returns (function, residual SS, k, its s.e.)."""
    from scipy.optimize import curve_fit

    e, y = np.asarray(e, float), np.asarray(y, float)
    m, best = e.max(), None
    f = lambda e, a, k: a * np.exp(k * (e - m))
    for k0 in (0.1 * 15 / m, 0.3 * 15 / m, 1.0 * 15 / m):
        try:
            p, c = curve_fit(f, e, y, p0=(max(y.max(), 1.0), k0), maxfev=5000)
        except RuntimeError:
            continue
        r = ((y - f(e, *p)) ** 2).sum()
        if best is None or r < best[1]:
            best = ((lambda x, p=p: f(np.asarray(x, float), *p)), r, p[1], np.sqrt(c[1, 1]))
    if best is None:
        raise RuntimeError("the exponential fit did not converge")
    return best


def fit_poly(e, y, deg=2):
    p = np.polyfit(e, y, deg)
    return (lambda x: np.polyval(p, x)), ((y - np.polyval(p, e)) ** 2).sum()


def fit_curve(e, y, how):
    """The fit readings of the Fig. 4 and Fig. 6 legends: 'exp', 'poly', or 'best' of the two."""
    x, p = fit_exp(e, y)[:2], fit_poly(e, y)
    return {"exp": x, "poly": p, "best": min(x, p, key=lambda v: v[1])}[how][0]


def roi_field(kilovolts, x=0.0, y=0.0):
    """Mean field over a 200 um ROI centred at (x, y) mm, in kV/cm."""
    u = np.linspace(-ROI / 2, ROI / 2, 21)
    a, b = np.meshgrid(u, u)
    return float(kilovolts * field_per_volt(x + a, y + b).mean())


# ---------------------------------------------------------------- whole-dataset loading
def measure_asset(asset):
    """Everything the notebook uses of one monolayer image (asset: dandiset, path, id, size)."""
    import hashlib

    img, meta = load_binned(asset[2])
    out = measure(img)
    free = find_electrodes(img[1], separations=(3.6, 5.41))  # to check the pixel size
    out["free"] = float(np.hypot(*(free[1] - free[0])) * STEP)
    out["match"] = channel_match(img, out["electrodes"])
    out["hash"] = [hashlib.md5(np.nan_to_num(c).tobytes()).hexdigest()[:10] for c in img]
    out["range"] = [np.nanpercentile(c, [0, 50, 100]) for c in img]
    n0, n1 = (s // 8 * 8 for s in img.shape[1:])
    r, c = (out["electrodes"].mean(0) / 8).astype(int)
    h = int(3.6 / (8 * STEP))
    out["thumb"] = img[1, :n0, :n1].reshape(n0 // 8, 8, n1 // 8, 8).mean((1, 3))[r - h:r + h, c - h:c + h]
    out["meta"], out["dandiset"], out["name"] = meta, asset[0], asset[1].split("/")[0][4:]
    return out


def load_monolayers(assets, processes=4):
    from concurrent.futures import ProcessPoolExecutor

    with ProcessPoolExecutor(processes) as ex:
        return list(ex.map(measure_asset, assets))


def strobe_field(pair):
    """Cells, poles and traces of one field: its forward and reverse recordings (asset ids)."""
    mv, lit, meta = {}, {}, {}
    for k, a in zip("FR", pair):
        mv[k], meta[k] = load_movie(a)
        lit[k] = lit_frames(mv[k])
    mean = {k: mv[k][lit[k]].mean(0) for k in "FR"}
    lab = segment_cells((mean["F"] + mean["R"]) / 2)
    tr = {p: {k: strobe_traces(mv[k], lit[k], lab, p) for k in "FR"} for p in POLES}
    return dict(labels=lab, mean=mean["F"], lit=lit, meta=meta, traces=tr,
                counts={k: (int(v.min()), int(v.max())) for k, v in mv.items()})


def load_strobe(pairs, processes=2):
    from concurrent.futures import ProcessPoolExecutor

    with ProcessPoolExecutor(processes) as ex:
        return list(ex.map(strobe_field, pairs))


def patch(dandiset, name, rows, cols, channel):
    """A small piece of one monolayer image, by the start of its file name."""
    a = next(a for a in list_assets(dandiset) if a[0].startswith(f"sub-{name}/"))
    return open_asset(a[1])[1][rows, cols, channel].astype(float)
