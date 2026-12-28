"""The synaptosome image analysis of Figure 4D and 4E, ported from ImageJ's Java source to numpy and scipy.

The Methods ("Synaptosome analysis") name the FIJI steps and their parameters: rolling ball background subtraction,
radius 33 pixels; "default threshold"; Analyze Particles with a size and a circularity range; ROI Manager AND; and
"more than twice the average intensity of all pixels in the image" for a positive ROI. The functions here follow the
code that FIJI runs for these commands (github.com/imagej/ImageJ, version 1.54), with each dialog's defaults:

  subtract_background   ij/plugin/filter/BackgroundSubtracter.java (dark background, smoothing on, rolling ball)
  default_threshold     ij/process/AutoThresholder.java, method Default, dark background, on the 256-bin histogram
  particles             ij/plugin/filter/ParticleAnalyzer.java and ij/gui/PolygonRoi.java (holes not counted in the
                        area, 8-connected, particles at the edge kept; the ROI is the outline with its holes)
"""

from __future__ import annotations

import io
import re

import numpy as np
import tifffile
from scipy import ndimage as ndi

RADIUS = 33.0                               # pixels (Methods)
VAMP2_SIZE = BSN_SIZE = (0.04, 0.40)        # um2 (Methods)
TH_SIZE = (0.06, 0.60)                      # um2 (Methods)
CIRCULARITY = (0.30, 1.00)                  # (Methods)
POSITIVE = 2.0                              # times the image mean (Methods)
EIGHT = np.ones((3, 3), int)


def _mean3(a: np.ndarray) -> np.ndarray:
    k = np.full(3, 1 / 3, np.float32)
    return ndi.convolve1d(ndi.convolve1d(a, k, axis=1, mode="nearest"), k, axis=0, mode="nearest")


def _ball(radius: float) -> tuple[np.ndarray, int]:
    shrink, trim = (1, 24) if radius <= 10 else (2, 24) if radius <= 30 else (4, 32) if radius <= 100 else (8, 40)
    r = max(radius / shrink, 1.0)
    half = int(np.floor(r - int(trim * r) // 100 + 0.5))
    d = np.arange(-half, half + 1)
    return np.sqrt(np.maximum(r * r - d[:, None] ** 2 - d[None] ** 2, 0)).astype(np.float32), shrink


def _weights(length: int, small: int, shrink: int):
    i = np.arange(length)
    j = np.minimum(np.trunc((i - shrink // 2) / shrink).astype(int), small - 2)
    return j, (1 - ((i + 0.5) / shrink - (j + 0.5))).astype(np.float32)


def subtract_background(img: np.ndarray, radius: float = RADIUS) -> np.ndarray:
    """Process > Subtract Background on a 16-bit image."""
    ball, k = _ball(radius)
    a = _mean3(img.astype(np.float32))
    h, w = a.shape
    padded = np.pad(a, ((0, -h % k), (0, -w % k)), constant_values=np.inf)
    small = padded.reshape(padded.shape[0] // k, k, padded.shape[1] // k, k).min((1, 3))
    # Rolling the ball is a grey opening with the ball's surface; its centre may lie outside the image.
    n = ball.shape[0] // 2
    p = np.pad(small, n * 2, constant_values=np.float32(1e30))
    height = ndi.grey_erosion(p, structure=ball, mode="nearest")
    rows = np.zeros(p.shape, bool)
    rows[n:-n, n:-n] = True                                  # the ball's centres: up to n pixels outside
    height[~rows] = -np.float32(1e30)
    rolled = ndi.grey_dilation(height, structure=ball, mode="nearest")[2 * n:-2 * n, 2 * n:-2 * n]
    (yi, yw), (xi, xw) = _weights(h, rolled.shape[0], k), _weights(w, rolled.shape[1], k)
    lines = rolled[:, xi] * xw + rolled[:, xi + 1] * (1 - xw)
    background = lines[yi] * yw[:, None] + lines[yi + 1] * (1 - yw[:, None])
    return np.clip(img.astype(np.float32) - background + 0.5, 0, 65535).astype(np.uint16)


def _iso_data(counts: np.ndarray) -> int:
    d = counts.astype(np.int64).copy()
    d[0] = d[-1] = 0
    used = np.flatnonzero(d)
    if len(used) < 2:
        return len(d) // 2
    lo, hi = used[0], used[-1]
    i = np.arange(len(d))
    c, s = np.cumsum(d), np.cumsum(d * i)
    move = lo
    while True:
        result = (s[move] / c[move] + (s[hi] - s[move]) / (c[hi] - c[move])) / 2
        move += 1
        if not (move + 1 <= result and move < hi - 1):
            return int(np.floor(result + 0.5))


def default_threshold(img: np.ndarray) -> float:
    """Lower threshold of the method Default with a dark background, for a 16-bit image."""
    lo, hi = int(img.min()), int(img.max())
    eight = np.minimum(((img.astype(np.int64) - lo) * (256.0 / (hi - lo + 1)) + 0.5).astype(int), 255)
    counts = np.bincount(eight.ravel(), minlength=256)
    mode = int(np.argmax(counts))
    second = int(np.delete(counts, mode).max())
    if counts[mode] > 2 * second and second:
        counts[mode] = int(second * 1.5)
    level = min(_iso_data(counts) + 1, 255)
    return float(np.floor(lo + level / 255.0 * (hi - lo) + 0.5))          # ShortProcessor rounds the threshold


def _perimeter(filled: np.ndarray) -> float:
    """Length of the traced outline, with ImageJ's corner correction (PolygonRoi.getTracedPerimeter)."""
    m = np.pad(filled, 1).astype(np.int8)
    start = tuple(np.argwhere(m)[0])                         # top-left corner of the first pixel
    # Follow the outline clockwise along pixel edges, 8-connected: at each corner prefer the turn that keeps
    # diagonal pixels joined.
    y, x, dy, dx = start[0], start[1], 0, 1
    first, runs, run = (y, x, dy, dx), [], 0
    while True:
        y, x, run = y + dy, x + dx, run + 1
        # pixels ahead of the corner (y, x), on the left and right of the direction of travel
        if dx:
            ahead = x if dx > 0 else x - 1
            left, right = (m[y - 1, ahead], m[y, ahead]) if dx > 0 else (m[y, ahead], m[y - 1, ahead])
        else:
            ahead = y if dy > 0 else y - 1
            left, right = (m[ahead, x], m[ahead, x - 1]) if dy > 0 else (m[ahead, x - 1], m[ahead, x])
        if left:
            new = (-dx, dy)
        elif right:
            new = (dy, dx)
        else:
            new = (dx, -dy)
        if new != (dy, dx):
            runs.append(run)
            run = 0
            dy, dx = new
        if (y, x, dy, dx) == first:
            break
    if run:
        runs[0] += run
    # Sides in order; every corner is counted unless it follows a counted one by a side of one pixel. ImageJ's
    # outline (Wand.traceEdge) starts at the first corner below the right end of the top row, two sides on.
    runs = runs[2:] + runs[:2]
    corners, corner, before = 0, False, runs[-1]
    for side in runs:
        if before > 1 or not corner:
            corner, corners = True, corners + 1
        else:
            corner = False
        before = side
    return sum(runs) - corners * (2 - np.sqrt(2))


def particles(img: np.ndarray, lower: float, size: tuple, pixel: float, circularity: tuple = CIRCULARITY) -> list:
    """Analyze Particles. Returns, for each particle kept, its bounding slices, filled mask and area in pixels."""
    on = img >= lower
    labels, n = ndi.label(on, EIGHT)
    lo, hi = size[0] / pixel ** 2, size[1] / pixel ** 2
    area = np.bincount(labels.ravel(), minlength=n + 1)
    out = []
    for i, box in enumerate(ndi.find_objects(labels), 1):
        if not lo <= area[i] <= hi:
            continue
        filled = ndi.binary_fill_holes(labels[box] == i)
        c = min(4 * np.pi * area[i] / _perimeter(filled) ** 2, 1.0)
        if circularity[0] <= c <= circularity[1]:
            out.append((box, filled, int(area[i])))
    return out


def read_channels(content: bytes) -> tuple[dict, float]:
    """The three channels by protein, as the archive annotates them, and the pixel size in um."""
    tif = tifffile.TiffFile(io.BytesIO(content))
    a, ome = tif.asarray(), tif.ome_metadata
    waves = [int(w) for w in re.findall(r'<Channel [^>]*EmissionWavelength="(\d+)"', ome)]
    pixel = float(re.search(r'PhysicalSizeX="([\d.]+)"', ome).group(1))
    if a.ndim != 3 or a.shape[0] != 3 or waves != sorted(waves):
        raise ValueError(f"unexpected layout {a.shape}, {waves}")
    return dict(zip(("BSN", "TH", "VAMP2"), a)), pixel


def analyse(content: bytes) -> dict:
    """The percentage of Figure 4D and the area of Figure 4E for one image."""
    channels, pixel = read_channels(content)
    img = {k: subtract_background(v) for k, v in channels.items()}
    mean = {k: v.mean() for k, v in img.items()}
    level = {k: default_threshold(v) for k, v in img.items()}

    def positive(box, mask, protein, images=img, means=mean):
        return images[protein][box][mask].mean() > POSITIVE * means[protein]

    vamp = particles(img["VAMP2"], level["VAMP2"], VAMP2_SIZE, pixel)
    kept = [(b, m) for b, m, _ in vamp if positive(b, m, "VAMP2")]
    double = [(b, m) for b, m in kept if positive(b, m, "TH")]
    triple = [(b, m) for b, m in double if positive(b, m, "BSN")]

    # Variant 1: intensities and image means from the image before background subtraction.
    raw_mean = {k: v.mean() for k, v in channels.items()}
    raw = [[positive(b, m, k, channels, raw_mean) for k in ("VAMP2", "TH", "BSN")] for b, m, _ in vamp]
    raw_bsn = [c for a, b, c in raw if a and b]

    bsn = particles(img["BSN"], level["BSN"], BSN_SIZE, pixel)
    th_mask = np.zeros(img["TH"].shape, bool)
    th = particles(img["TH"], level["TH"], TH_SIZE, pixel)
    for b, m, _ in th:
        th_mask[b] |= m
    # Variant 2, not in the Methods: a synaptosome contains bassoon when it touches a segmented bassoon particle.
    bsn_mask = np.zeros(img["BSN"].shape, bool)
    for b, m, _ in bsn:
        bsn_mask[b] |= m
    touching = [(m & bsn_mask[b]).any() for b, m in double]
    overlap, whole = [], []
    for b, m, _ in bsn:
        both = m & th_mask[b]
        if both.any() and positive(b, both, "VAMP2"):
            overlap.append(both.sum() * pixel ** 2)
            whole.append(m.sum() * pixel ** 2)
    return {"pixel_um": pixel, "shape": img["TH"].shape, "vamp2": len(vamp), "vamp2_pos": len(kept),
            "th_vamp2": len(double), "triple": len(triple),
            "percent": 100 * len(triple) / len(double) if double else np.nan,
            "percent_unsubtracted": 100 * float(np.mean(raw_bsn)) if raw_bsn else np.nan,
            "percent_touching": 100 * float(np.mean(touching)) if touching else np.nan,
            "bsn_particles": len(bsn), "th_particles": len(th), "overlaps": len(overlap),
            "area_overlap": float(np.mean(overlap)) if overlap else np.nan,
            "area_particle": float(np.mean(whole)) if whole else np.nan, "levels": level}
