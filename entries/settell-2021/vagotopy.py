"""Loading and measures for SPARC dataset 252, version 1 (DOI 10.26275/i6uj-vhx8).

The dataset holds six ultrasound volumes of the pig vagus nerve (v3draw), three videos exported from
the scanner for the cadaver subjects (mp4) and four histology slides (TIFF). Everything is streamed
from the public S3 bucket at the object versions named by the version's manifest. Nothing is written
to disk.

Where the parameters come from
------------------------------
* CLOCK_FACE, DIVIDING_LINE, TRUNK, SLIDE_TO_PANEL. Read from the paper's Figures 5C, 6C and 7C, which
  the claims file names as the guide for the clock face (table1-best-location) and for the dividing
  line (fig56-five-of-six-traced). The printed panel was registered to the deposited slide (217 to
  317 matching SIFT keypoints for each slide), so a position on the slide can be given in the
  panel's pixels. The registration was made once while preparing and only its result is used here.
* CUFF. The plane of wire fiducial two. It is the deposited plane that best matches the printed panels
  5B, 6B and 7B (correlation 0.97, 0.82 and 0.92 over the planes near the wire), a comparison made while
  preparing. The notebook cannot repeat it, because it may not read the paper's figures. It shows the
  wire artifact in the planes around each choice instead (section "Cuff planes").
* US_CLOCK_FACE. The clock face of the lower panel of Figure 7B, on the plane above.
* GANGLION, MOTOR, LIVE1_MARKS, MARKS, SYMPATHETIC, WIRE, BRANCH, SLN_ROI, VAGUS_ROI, MUSCLE_ROI, BESIDE_VAGUS,
  NERVE_ROI, SLN_LEAVES and the planes shown. Marks put by eye on the deposited images. The paper gives no
  coordinates and judged its images by eye, so these are the attempt's observations.
* Smoothing widths, the tracer and the fascicle detector are standard choices of this attempt. They
  give numbers to show beside a judgement by eye and do not decide one, except in
  table1-best-location, where the segmented fascicles are the input and the sensitivity is shown.
"""
import functools
import io
import json
import math
import struct
import time
from concurrent.futures import ThreadPoolExecutor

import av
import fsspec
import numpy as np
import openpyxl
import requests
import tifffile
from scipy import ndimage as ndi
from skimage.draw import polygon2mask
from skimage.feature import match_template, peak_local_max
from skimage.filters import threshold_otsu
from skimage.measure import label, regionprops
from skimage.segmentation import watershed

DATASET = "252"
VERSION = "1"
DOI = "10.26275/i6uj-vhx8"
BASE = f"https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/{DATASET}/"
MANIFEST = BASE + "manifest.json?versionId=n3kbXNEV0TN3rTRncoPRwfkBGJm9H24S"

PRIMARY = "files/primary/"
VOLUMES = {
    "Cadaver 1": PRIMARY + "sub-Cadaver-Subject-1/Cadaver_Subject_1_3D.v3draw",
    "Cadaver 2": PRIMARY + "sub-Cadaver-Subject-2/Cadaver_Subject_2_3D.v3draw",
    "Cadaver 3": PRIMARY + "sub-Cadaver-Subject-3/Cadaver_Subject_3_3D.v3draw",
    "Live 1": PRIMARY + "sub-Live-Subject-1/Live_Subject_1_P734.v3draw",
    "Live 2": PRIMARY + "sub-Live-Subject-2/Live_Subject_2_P863.v3draw",
    "Live 3": PRIMARY + "sub-Live-Subject-3/Live_Subject_3_P866.v3draw",
}
VIDEOS = {f"Cadaver {i}": PRIMARY + f"sub-Cadaver-Subject-{i}/Ultrasound_raw_Cadaver_Subject_{i}.mp4"
          for i in (1, 2, 3)}
SLIDES = {
    "Cadaver 1 nodose": PRIMARY + "sub-Cadaver-Subject-1/sam-1/Figure_2_Histology_Subject_1_Nodose_210804_W2_141b.tif",
    "Cadaver 1 cuff": PRIMARY + "sub-Cadaver-Subject-1/sam-1/Figure_5_Histology_Subject_1_Stimulation_Location_210804_W2_235b.tif",
    "Cadaver 2 cuff": PRIMARY + "sub-Cadaver-Subject-2/sam-2/Figure_6_Histology_Subject_2_Stimulation_Location_210810_W2_58b.tif",
    "Cadaver 3 cuff": PRIMARY + "sub-Cadaver-Subject-3/sam-3/Figure_7_Histology_Subject_3_Stimulation_Location_210730_W2_053a.tif",
}
# Micrometres named by the label of the scale bar burnt into each slide (read by eye).
BAR_UM = {"Cadaver 1 nodose": 500, "Cadaver 1 cuff": 500, "Cadaver 2 cuff": 500, "Cadaver 3 cuff": 200}

# Image area of the video frames (rows, columns) and the depths in mm printed at its top and bottom row.
VIDEO_AREA = {"Cadaver 1": (115, 729, 197, 861), "Cadaver 2": (115, 684, 26, 642), "Cadaver 3": (117, 728, 77, 1068)}
VIDEO_DEPTH = {"Cadaver 1": (1, 10), "Cadaver 2": (1, 10), "Cadaver 3": (3, 9)}

# Slide at one twelfth of its size -> pixels of the printed panel: mirrored, scale, rotation (deg), shift.
SLIDE_TO_PANEL = {
    "Cadaver 1 nodose": (True, 0.1872, 93.4, (801.3, 292.8)),
    "Cadaver 1 cuff": (True, 0.2231, 98.5, (774.9, 136.7)),
    "Cadaver 2 cuff": (False, 0.2700, -167.7, (681.0, 510.7)),
    "Cadaver 3 cuff": (True, 0.2663, 117.9, (761.8, 284.9)),
}
SLIDE_STEP = 12
# Clock face printed over the slide: centre x, centre y, half width, half height (panel pixels).
CLOCK_FACE = {"Cadaver 1 cuff": (557.8, 312.1, 126.4, 101.2), "Cadaver 2 cuff": (583.7, 315.8, 133.1, 112.4),
              "Cadaver 3 cuff": (573.6, 343.0, 133.8, 144.0)}
# Black dashed line between the motor and the sensory grouping (panel pixels).
DIVIDING_LINE = {"Cadaver 1 cuff": [(494, 258), (544, 269), (594, 283), (623, 299), (658, 336)],
                 "Cadaver 2 cuff": [(490, 315), (542, 310), (594, 302), (626, 293), (660, 295)],
                 "Cadaver 3 cuff": [(595, 248), (587, 300), (577, 349), (568, 384), (554, 413)]}
# Sympathetic trunk, as labelled ST in the panels: centre and radius (panel pixels).
TRUNK = {"Cadaver 1 cuff": (365, 285, 50), "Cadaver 2 cuff": (462, 365, 48), "Cadaver 3 cuff": (452, 265, 45)}

# Plane of wire fiducial two: volume plane for Cadaver 1 and 3, video frame for Cadaver 2.
CUFF = {"Cadaver 1": 203, "Cadaver 2": 744, "Cadaver 3": 246}
US_CLOCK_FACE = {"Cadaver 3": (690, 281, 182, 140)}   # volume pixels, plane 246

# Marks by eye: plane, centre x, centre y, radius x, radius y of the pseudo-unipolar cell region.
GANGLION = {"Cadaver 1": (152, 385, 305, 72, 62), "Cadaver 2": (165, 370, 290, 80, 85),
            "Cadaver 3": (65, 330, 380, 150, 105), "Live 1": (110, 105, 110, 75, 48),
            "Live 2": (10, 385, 500, 50, 70)}
# A point in the small fascicles beside that region, the putative motor efferents, on the same plane.
MOTOR = {"Cadaver 1": (480, 265), "Cadaver 2": (330, 175), "Cadaver 3": (500, 330), "Live 1": (200, 85),
         "Live 2": (330, 340)}

# The sensory grouping of Live 1 marked by eye in successive planes: plane, x, y. The tracer lags it there.
LIVE1_MARKS = [(110, 105, 110), (125, 120, 120), (140, 145, 135), (155, 190, 155), (170, 215, 165),
               (200, 230, 168), (230, 242, 175), (260, 240, 178), (300, 235, 182)]
# The same for the cadavers and Live 2, in closely spaced planes (video frames for Cadaver 2), as far as a
# grouping, or in Live 2 a darker deep zone, could be made out by eye.
MARKS = {"Cadaver 1": [(152, 385, 305), (161, 392, 305), (170, 395, 302), (177, 398, 308), (184, 390, 310),
                       (191, 395, 310), (198, 405, 318), (203, 408, 318)],
         "Cadaver 2": [(540, 285, 190), (564, 285, 170), (588, 255, 165), (612, 250, 145), (636, 250, 110),
                       (660, 260, 110), (684, 270, 108), (708, 275, 108), (744, 290, 100)],
         "Cadaver 3": [(65, 330, 380), (75, 390, 370), (85, 430, 360), (92, 420, 365)],
         "Live 2": [(10, 385, 500), (20, 385, 480), (35, 390, 470), (55, 385, 440), (75, 390, 435), (95, 385, 445),
                    (110, 380, 440), (130, 375, 440)]}
# Planes of the same subjects past the last mark, where no grouping could be made out.
UNMARKED = {"Cadaver 3": (99, 106, 113, 120, 140, 170), "Live 2": (170, 210, 320, 520, 700, 880)}
# Cadaver 1: the superior cervical ganglion and the sympathetic trunk that leaves it (plane, x, y).
SYMPATHETIC = [(25, 395, 330), (33, 375, 350), (41, 345, 362), (49, 335, 370), (57, 335, 380), (65, 330, 385), (73, 325, 385),
               (81, 320, 395), (90, 330, 405), (105, 340, 415), (115, 345, 420), (130, 345, 415), (140, 360, 415),
               (150, 375, 410), (160, 390, 410), (165, 390, 405)]
# Cadaver 2, frame 744: the body labelled ST in Figure 1F and the one labelled ST in Figure 6B. Read from the
# printed panels, which were placed on the frame while preparing (correlation 0.99 and 0.85).
SYMPATHETIC_PRINTED = ((88, 65), (350, 272))
# Cadaver 1, beside the sympathetic trunk: centre x of the vagal trunk cranial to the nodose ganglion, then of the pseudo-unipolar cell region.
VAGUS_X = {49: 560, 57: 540, 65: 520, 130: 365, 140: 365, 150: 375, 160: 390}
# Bright streak of the wire near the cuff: subject -> planes (frames for Cadaver 2) shown and the box.
WIRE = {"Cadaver 1": ((184, 190, 194, 198, 200, 203, 206, 212), (0, 623, 200, 570)),
        "Cadaver 2": ((660, 700, 720, 730, 736, 740, 744, 750), (0, 616, 0, 500)),
        "Cadaver 3": ((235, 241, 244, 246, 247, 250, 256, 265), (350, 984, 120, 520))}
# A branch leaving the ganglion: scan, plane, a point on the ganglion side and one along the branch.
BRANCH = [("Cadaver 1", 128, (300, 260), (90, 175)), ("Cadaver 3", 100, (400, 250), (200, 165)),
          ("Live 1", 110, (230, 110), (430, 165)), ("Live 2", 30, (480, 300), (680, 200)), ("Live 3", 60, (270, 160), (400, 80))]
# Live 3: tissue under the vagus with no nerve in it, and two unlabelled bodies beside the vagus (planes, ellipse).
MUSCLE_ROI = (75, 350, 50, 22)
BESIDE_VAGUS = {"A": ((610, 625, 640, 655, 670), (388, 192, 24, 24)), "B": ((770, 780, 790, 795), (322, 230, 26, 16))}
# Live 3, planes 335 to 400: superior laryngeal nerve (polygon) and vagal trunk (ellipse), volume pixels.
SLN_ROI = [(318, 212), (345, 172), (380, 132), (412, 100), (420, 140), (395, 178), (372, 205), (345, 238)]
VAGUS_ROI = (225, 195, 68, 58)
# Vagal trunk caudal to the ganglion: plane and ellipse, and pixels per mm. The scale of
# Cadavers 1 and 3 follows from their video rulers (9 and 6 mm over the image height). That of Cadaver 2 is an
# assumption, 9 mm over the height of its volume, as its video is another recording. That of the live volumes
# is approximate, from the depth rulers printed in Figures 2A, 2B and 4A, as no file gives it.
NERVE_ROI = {"Cadaver 1": (203, 430, 310, 90, 55), "Cadaver 2": (254, 385, 285, 105, 65),
             "Cadaver 3": (246, 690, 281, 165, 105), "Live 1": (300, 270, 160, 68, 45),
             "Live 2": (500, 385, 285, 65, 95), "Live 3": (350, 225, 190, 65, 52)}
PX_PER_MM = {"Cadaver 1": 63, "Cadaver 2": 81, "Cadaver 3": 96, "Live 1": 56, "Live 2": 75, "Live 3": 55}
# Planes over which the superior laryngeal nerve is seen to part from the ganglion (video frames for Cadaver 2).
SLN_LEAVES = {"Cadaver 1": (128, 146), "Cadaver 2": (560, 600), "Cadaver 3": (80, 110)}


# ---------------------------------------------------------------- files

@functools.lru_cache(None)
def manifest():
    return json.loads(requests.get(MANIFEST, timeout=60).content)


def files():
    return {f["path"]: f for f in manifest()["files"]}


def url(path):
    return f"{BASE}{path}?versionId={files()[path]['s3VersionId']}"


@functools.lru_cache(4)
def read(path):
    """A whole small file or video, in memory, fetched in ranges so that a dropped connection costs one range."""
    n = files()[path]["size"]
    cuts = list(range(0, n, 2**24)) + [n]
    return b"".join(_range(path, a, b) for a, b in zip(cuts[:-1], cuts[1:]))


def _range(path, start, stop):
    for attempt in range(6):
        time.sleep(2 * attempt)
        try:
            r = requests.get(url(path), headers={"Range": f"bytes={start}-{stop - 1}"}, timeout=120)
            r.raise_for_status()
            if len(r.content) == stop - start:
                return r.content
        except requests.RequestException:
            if attempt == 5:
                raise
    raise IOError(f"short read of {path}")


def sheet(path):
    """Rows of the first sheet of a workbook."""
    return list(openpyxl.load_workbook(io.BytesIO(read(path))).worksheets[0].iter_rows(values_only=True))


# ---------------------------------------------------------------- ultrasound volumes

@functools.lru_cache(None)
def volume_header(name):
    """v3draw header: 24 bytes of magic text, one of byte order, two of sample size, four sizes (x, y, z, channel)."""
    h = _range(VOLUMES[name], 0, 43)
    order = ">" if h[24:25] == b"B" else "<"
    return {"magic": h[:24].decode(), "bytes_per_sample": struct.unpack(order + "H", h[25:27])[0],
            "shape": struct.unpack(order + "4I", h[27:43])}


def planes(name, start=0, stop=None, channel=0):
    """Planes start to stop of one channel as (plane, y, x). Channels are stored one after the other."""
    x, y, z, _ = volume_header(name)["shape"]
    stop = z if stop is None else min(stop, z)
    first = 43 + (channel * z + start) * x * y
    return np.frombuffer(_range(VOLUMES[name], first, first + (stop - start) * x * y), np.uint8).reshape(-1, y, x)


def video(name, wanted=None, last=None):
    """Grey frames of the image area, as {frame: array}. `wanted` is a function of the frame number."""
    y0, y1, x0, x1 = VIDEO_AREA[name]
    out = {}
    with av.open(io.BytesIO(read(VIDEOS[name]))) as c:
        for i, f in enumerate(c.decode(video=0)):
            if last is not None and i > last:
                break
            if wanted is None or wanted(i):
                out[i] = f.to_ndarray(format="gray")[y0:y1, x0:x1]
    return out


def video_frame(name, frame):
    """One whole frame in colour, with the scanner's overlay."""
    with av.open(io.BytesIO(read(VIDEOS[name]))) as c:
        for i, f in enumerate(c.decode(video=0)):
            if i == frame:
                return f.to_ndarray(format="rgb24")


def video_info(name):
    """What the video file says about itself: container and stream tags, frame size, count and rate."""
    with av.open(io.BytesIO(read(VIDEOS[name]))) as c:
        t = c.streams.video[0]
        return {**dict(c.metadata), **dict(t.metadata), "size": (t.codec_context.width, t.codec_context.height),
                "frames": t.frames, "frames per second": float(t.average_rate)}


def display(plane, sigma=1.0, gamma=0.7):
    p = ndi.gaussian_filter(plane.astype(np.float32), sigma)
    return np.clip(p / np.percentile(p, 99.7), 0, 1) ** gamma


def thumb(plane, shape=(60, 80)):
    """Small standardised copy of a plane, for correlating planes of different size."""
    z = ndi.zoom(ndi.gaussian_filter(plane.astype(np.float32), (plane.shape[0] / 120, plane.shape[1] / 160)),
                 (shape[0] / plane.shape[0], shape[1] / plane.shape[1]), order=1)
    return ((z - z.mean()) / z.std()).ravel() / math.sqrt(z.size)


def ellipse_mask(shape, x, y, rx, ry):
    yy, xx = np.mgrid[:shape[0], :shape[1]]
    return np.hypot((xx - x) / rx, (yy - y) / ry)


def trace(stack, point, half, reach=10):
    """Follow a point through a stack of planes.

    The patch of 2 x half pixels around the point is found again in the next plane by normalised
    cross-correlation within `reach` pixels, with a parabola for the part of a pixel. Returns the
    path and the correlation of each step."""
    path, score = [tuple(map(float, point))], []
    for a, b in zip(stack[:-1], stack[1:]):
        x, y = (int(round(v)) for v in path[-1])
        h, w = a.shape
        y0, y1, x0, x1 = max(y - half, 0), min(y + half, h), max(x - half, 0), min(x + half, w)
        sy, sx = max(y0 - reach, 0), max(x0 - reach, 0)
        r = match_template(b[sy:min(y1 + reach, h), sx:min(x1 + reach, w)], a[y0:y1, x0:x1])
        j = np.unravel_index(r.argmax(), r.shape)
        shift = [float(v) for v in j]
        for axis in (0, 1):
            if 0 < j[axis] < r.shape[axis] - 1:
                lo, hi = list(j), list(j)
                lo[axis] -= 1
                hi[axis] += 1
                m1, m0, m2 = r[tuple(lo)], r[j], r[tuple(hi)]
                shift[axis] += 0.5 * (m1 - m2) / (m1 - 2 * m0 + m2)
        path.append((path[-1][0] + sx + shift[1] - x0, path[-1][1] + sy + shift[0] - y0))
        score.append(float(r.max()))
    return np.array(path), np.array(score)


def polygon_mask(shape, points):
    return polygon2mask(shape, [(y, x) for x, y in points])


def contrast(plane, x, y, r):
    """Mean grey level within r pixels of a point, over the mean between 1.3 r and 2.2 r."""
    p = ndi.gaussian_filter(plane.astype(np.float32), 1)
    d = ellipse_mask(p.shape, x, y, r, r)
    return float(p[d < 1].mean() / p[(d > 1.3) & (d < 2.2)].mean())


def dark_profiles(plane, inside, sigma, depth):
    """Dark round profiles: local minima of the smoothed plane that are darker than their surround
    (a smoothing four times as wide) by the fraction `depth`. Returns their (y, x)."""
    p = plane.astype(np.float32)
    small, wide = ndi.gaussian_filter(p, sigma), ndi.gaussian_filter(p, 4 * sigma)
    c = (wide - small) / np.maximum(wide, 1)
    pk = peak_local_max(c, min_distance=max(1, int(round(1.5 * sigma))), threshold_abs=depth, exclude_border=False)
    return pk[inside[pk[:, 0], pk[:, 1]]]


# ---------------------------------------------------------------- histology

def slide(name, step=SLIDE_STEP, rows=None, cols=None, workers=2):
    """A slide, or part of it, averaged over step x step pixels. Strips are streamed and decoded in small groups."""
    path = SLIDES[name]
    with fsspec.open(url(path), block_size=2**20) as f, tifffile.TiffFile(f) as t:
        page = t.pages[0]
        height, width, _ = page.shape
        rps, off, size = page.rowsperstrip, page.dataoffsets, page.databytecounts
        rows, cols = rows or (0, height), cols or (0, width)
        first, end = rows[0] // rps, min(-(-rows[1] // rps), len(off))
        group = max(step, int(2**24 / np.mean(size)) // step * step)
        w = (cols[1] - cols[0]) // step

        def job(a):
            b = min(a + group, end)
            raw = _range(path, off[a], off[b - 1] + size[b - 1])
            d = np.concatenate([page.decode(raw[off[i] - off[a]:off[i] - off[a] + size[i]], i)[0]
                                .reshape(-1, width, 3)[:, cols[0]:cols[0] + w * step] for i in range(a, b)])
            h = d.shape[0] // step
            return d[:h * step].reshape(h, step, w, step, 3).mean((1, 3)).astype(np.uint8)

        with ThreadPoolExecutor(workers) as ex:
            return np.concatenate(list(ex.map(job, range(first, end, group))))


def slide_info(name):
    with fsspec.open(url(SLIDES[name]), block_size=2**20) as f, tifffile.TiffFile(f) as t:
        p = t.pages[0]
        return {"shape": p.shape, "dpi": p.tags["XResolution"].value[0] / p.tags["XResolution"].value[1],
                "software": p.tags["Software"].value, "date": p.tags["DateTime"].value}


def bar_length(small):
    """Length in pixels of the black scale bar, the longest near-black horizontal run in the lower quarter."""
    best = 0
    for row in (small[int(small.shape[0] * .75):].max(2) < 90):
        lab, n = ndi.label(row)
        if n:
            best = max(best, int(np.bincount(lab)[1:].max()))
    return best


def to_panel(name, x, y, width):
    """Pixels of the reduced slide -> pixels of the paper's panel (ventral up, medial left)."""
    mirrored, s, deg, (tx, ty) = SLIDE_TO_PANEL[name]
    r = math.radians(deg)
    x = width - 1 - np.asarray(x, float) if mirrored else np.asarray(x, float)
    y = np.asarray(y, float)
    return s * (math.cos(r) * x - math.sin(r) * y) + tx, s * (math.sin(r) * x + math.cos(r) * y) + ty


def as_panel(name, small, box, zoom=2.0, mirror=True):
    """The reduced slide resampled into the panel's frame. `mirror=False` leaves out the reflection."""
    x0, x1, y0, y1 = box
    yy, xx = np.mgrid[y0:y1:1 / zoom, x0:x1:1 / zoom]
    mirrored, s, deg, (tx, ty) = SLIDE_TO_PANEL[name]
    r = math.radians(deg)
    a, b = (xx - tx) / s, (yy - ty) / s
    sx, sy = math.cos(r) * a + math.sin(r) * b, -math.sin(r) * a + math.cos(r) * b
    if mirrored:
        sx = small.shape[1] - 1 - sx
    out = np.stack([ndi.map_coordinates(small[..., c].astype(np.float32), [sy, sx], order=1, cval=255)
                    for c in range(3)], -1).astype(np.uint8)
    return out if (mirror or not mirrored) else out[:, ::-1]


def side_of_line(name, x, y):
    """+1 on the motor side of the dividing line, -1 on the sensory side. The line is continued straight at its ends."""
    line = np.array(DIVIDING_LINE[name], float)
    vertical = name == "Cadaver 3 cuff"
    u, v = (line[:, 1], line[:, 0]) if vertical else (line[:, 0], line[:, 1])
    q, val = (y, x) if vertical else (x, y)
    q = np.asarray(q, float)
    at = np.interp(q, u, v)
    at = np.where(q < u[0], v[0] + (q - u[0]) * (v[1] - v[0]) / (u[1] - u[0]), at)
    at = np.where(q > u[-1], v[-1] + (q - u[-1]) * (v[-1] - v[-2]) / (u[-1] - u[-2]), at)
    return np.where((val > at) if vertical else (val < at), 1, -1)


def fascicles(name, small, um_per_pixel, min_diameter_um=60, offset=0.0, face=None):
    """Fascicles inside the clock face, with their grouping.

    In Gomori's trichrome the fascicles are purple (red above green) and the connective tissue blue.
    Tissue pixels are split by Otsu's threshold on red minus green (plus `offset`), touching
    fascicles are separated by a watershed on the distance map, and pieces smaller than a disc of
    `min_diameter_um`, bright red ones (vessels) and those of the sympathetic trunk are left out."""
    face = face or CLOCK_FACE[name]
    s = np.stack([ndi.gaussian_filter(small[..., c].astype(np.float32), 2) for c in range(3)], -1)
    d = s[..., 0] - s[..., 1]
    tissue = (np.ptp(s, axis=2) > 25) & (s[..., 1] < 200)
    cut = threshold_otsu(d[tissue]) + offset
    mask = ndi.binary_fill_holes(ndi.binary_opening((d > cut) & (s[..., 1] < 175), iterations=3))
    dist = ndi.gaussian_filter(ndi.distance_transform_edt(mask), 2)
    radius = min_diameter_um / 2 / um_per_pixel
    peaks = peak_local_max(dist, min_distance=max(3, int(radius)), labels=label(mask), exclude_border=False)
    seeds = np.zeros(mask.shape, int)
    seeds[tuple(peaks.T)] = np.arange(1, len(peaks) + 1)
    out, dropped = [], {"small": 0, "vessel": 0, "outside": 0, "trunk": 0}
    cx, cy, a, b = face
    tx, ty, tr = TRUNK[name]
    for q in regionprops(watershed(-dist, seeds, mask=mask), intensity_image=d):
        x, y = to_panel(name, q.centroid[1], q.centroid[0], small.shape[1])
        if q.area < math.pi * radius**2:
            dropped["small"] += 1
        elif q.intensity_mean > 75:
            dropped["vessel"] += 1
        elif math.hypot((x - cx) / a, (y - cy) / b) > 1:
            dropped["outside"] += 1
        elif math.hypot(x - tx, y - ty) < tr:
            dropped["trunk"] += 1
        else:
            px, py = to_panel(name, q.coords[::4, 1], q.coords[::4, 0], small.shape[1])
            out.append({"x": float(x), "y": float(y), "area_um2": q.area * um_per_pixel**2,
                        "motor": bool(side_of_line(name, x, y) > 0), "pixels": np.c_[px, py]})
    return out, dropped


# ---------------------------------------------------------------- clock face

def face_points(face, n=1440):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.c_[face[0] + face[2] * np.sin(t), face[1] - face[3] * np.cos(t)]


def clock(face, x, y, stretched=True):
    """Clock hours of a point. `stretched` spaces the hours as the printed ticks are, along the
    ellipse's parameter. Otherwise the plain angle at the centre is used."""
    a, b = (face[2], face[3]) if stretched else (1, 1)
    return float(np.degrees(np.arctan2((x - face[0]) / a, -(y - face[1]) / b)) % 360 / 30)


def hhmm(h):
    m = int(round(h * 60)) % 720
    return f"{m // 60 or 12}:{m % 60:02d}"


def clock_difference(a, b):
    return (a - b + 6) % 12 - 6


def best_location(face, groups):
    """Candidate best contact locations on the clock face, in hours, by reading of the criterion."""
    motor = np.concatenate([f["pixels"] for f in groups if f["motor"]])
    sensory = np.concatenate([f["pixels"] for f in groups if not f["motor"]])
    e = face_points(face)
    dist = np.hypot(e[:, None, 0] - motor[None, ::3, 0], e[:, None, 1] - motor[None, ::3, 1])
    mid = sensory.mean(0)
    u = (mid - face[:2]) / face[2:]
    u = u / np.hypot(*u)
    picks = {"(a) farthest from the nearest motor fascicle": e[dist.min(1).argmax()],
             "(a') farthest from the motor fascicles on average": e[dist.mean(1).argmax()],
             "(b') mid-point of the sensory mode seen from the centre": np.array(face[:2]) + np.array(face[2:]) * u,
             "(b) nearest to the mid-point of the sensory mode": e[np.hypot(*(e - mid).T).argmin()]}
    return {k: (clock(face, *p), clock(face, *p, stretched=False)) for k, p in picks.items()}, mid, motor.mean(0)
