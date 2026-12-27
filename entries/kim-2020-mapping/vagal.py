"""Loading, neuron segmentation and medulla measures for SPARC:381 (Kim et al. 2020).

Data access. Every file is read from the public bucket of the SPARC program at the object version
that the manifest of version 1 gives (docs/archives/sparc.md), into memory, with its SHA-256
compared with the manifest.

Where the parameters come from.

* Diameter: "the mean of the longest and shortest distances across the soma" in the projection
  (Methods, Vagal ganglia imaging; criterion of fig3a-diameter-overlap). Here the mean of the major and
  minor axes of the ellipse with the second moments of the soma. Where the edge of a soma lies is open.
  ASSUMPTION: at half of its own peak above the tissue around it (half_diameter), as one limit for the whole
  image makes bright somata look larger than dim ones of the same size (tested in the notebook on discs of
  known size). The outline at the image's limit, used before review, is kept as the variant d_threshold.
* Labelled neuron (O2 of the claims file). The paper gives no rule. ASSUMPTION: a soma is found
  where the smoothed image is above Fiji's default automatic threshold (IsoData) and is locally
  bright at the scale of a soma. It is positive for another label when the mean of that channel in
  the soma is above the same kind of threshold of that channel. IsoData is the default of the
  program the Methods name (Fiji). Otsu, Li and 0.7 and 1.4 times IsoData are run as variants, and
  so are laxer and stricter rules for the second label (0.5 to 2 times its threshold). Six small crops
  were also counted by eye (HAND), by the agent, before the outlines were drawn on them.
* Smoothing and shape limits (1.5 um smoothing, 3 and 5 um blob scales, solidity of 0.75, minor
  over major axis of 0.45, diameter of 6 to 45 um). ASSUMPTION, set on overlays of the outlines on
  the images so that touching neurons are split and nerve fibres left out. The diameter limits
  lie outside the range of about 7 to 30 um that the paper reports.
* Nodose against jugular (O3). ASSUMPTION: one straight line per image (CUT), placed by eye at the
  waist of the fused ganglion on a grey image of the brighter of the two channels at each pixel,
  so that the marker of a neuron was not visible. The paper assigned neurons by eye, "blinded to
  the marker being evaluated", from the "gross anatomy" (Discussion, paragraph 4).
* Pixel size of the ganglion images: samples.xlsx, 1.51 um (Keyence, 10x) and 0.62 and 1.24 um (FV1200, 20x and 10x).
* Position relative to obex (O8): 40 um (samples.xlsx, slice thickness) times the slide position of
  the section less the "Obex" number of subjects.xlsx. That this number counts slide positions, and
  that sections run from caudal to rostral, is not documented; the notebook shows the evidence.
* Medulla structures. The paper identified them from the atlas of Paxinos and Franklin (2012)
  (Methods, Sequential imaging). ASSUMPTION: an ellipse per structure and level (ROI), placed by
  eye after that atlas in a frame that runs from the dorsal to the ventral midline surface and from
  the midline to the lateral edge. The midline points (LANDMARKS) were placed by eye. Sp5 is the band 35 to
  300 um inside the lateral and ventral outline (sp5_band), where its superficial layer lies; its ellipse is
  kept as a variant.
* Labelled structure (O6, reading b): brighter than the reticular formation between nTS and Sp5 (RETICULAR)
  in the same section. ASSUMPTION: the paper names no label there for Pirt, 5-HT3 or TRPV1, and it lies next
  to the structures, so it is a stricter background than the larger ventral region (REST), the variant.
* Regions of a section move with its dorsal surface, against the median surface of all mice at that level (place), so they
  depend in part on the other mice. ASSUMPTION, tested in the notebook.
* Background of a medulla image: the 3rd percentile of the smoothed image, which is bare slide. A
  standard choice; every measure of labelling is also given against unlabelled tissue (REST).
"""
import base64
import hashlib
import io
import json
import re
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote

import fsspec
import nd2
import numpy as np
import openpyxl
import pandas as pd
import tifffile
from scipy import ndimage as ndi
from scipy import stats
from scipy.optimize import linear_sum_assignment
from skimage.feature import peak_local_max
from skimage.filters import threshold_isodata, threshold_li, threshold_otsu
from skimage.measure import regionprops
from skimage.segmentation import watershed

BASE = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/381/"
MANIFEST_VERSION = "J8kvlL6..KY.tORewwRZJDt79o_4CroT"
SHA = {}  # SHA-256 (hex) of every file read, by path


# ---------------------------------------------------------------- access
def _open(url):
    with fsspec.open(url, block_size=2**20) as f:
        return f.read()


def load_manifest():
    """The file list of version 1, by path."""
    raw = _open(f"{BASE}manifest.json?versionId={MANIFEST_VERSION}")
    SHA["manifest.json"] = hashlib.sha256(raw).hexdigest()
    return {f["path"]: f for f in json.loads(raw)["files"]}


MANIFEST = load_manifest()


def read(path):
    """The bytes of one file at the pinned version, checked against the manifest's SHA-256."""
    f = MANIFEST[path]
    raw = _open(f"{BASE}{quote(path)}?versionId={f['s3VersionId']}")
    digest = hashlib.sha256(raw).digest()
    if base64.b64encode(digest).decode() != f["sha256"]:
        raise ValueError(f"SHA-256 of {path} differs from the manifest")
    SHA[path] = digest.hex()
    return raw


def read_many(paths, decode, workers=12):
    """decode(bytes) for each path, read in parallel."""
    with ThreadPoolExecutor(workers) as ex:
        return dict(zip(paths, ex.map(lambda p: decode(read(p)), paths)))


def sheet(path):
    """The first sheet of a workbook as a table."""
    rows = list(openpyxl.load_workbook(io.BytesIO(read(path))).worksheets[0].iter_rows(values_only=True))
    t = pd.DataFrame(rows[1:], columns=[str(c).strip() for c in rows[0]])
    return t[t.iloc[:, 0].notna()].reset_index(drop=True)


def tiff(raw):
    """The pixels of a TIFF of the dataset. These images are the recordings, not figures of the paper. The entry
    checks refuse the shorter call for reading an image, as it is also how a ready-made figure would be read."""
    return tifffile.TiffFile(io.BytesIO(raw)).asarray()


# ---------------------------------------------------------------- ganglia
STRAINS = ["Pirt", "5HT3", "TRPV1", "Tac1"]
UM_10X, UM_20X = 1.51, 0.62
UM_TRK10 = 1.24  # 10x images of the FV1200: twice the 20x pixel, as both are 736 pixels wide

# Boundary of the two ganglia: height of the line at the left and right edge of the image, as a
# fraction of the image height from the top. Neurons above it are jugular.
CUT = {
    "VG01-5HT3|a": (0.42, 0.52),
    "VG01-5HT3|b": (0.37, 0.44),
    "VG01-Pirt1|a": (0.3, 0.44),
    "VG01-Pirt1|b": (0.3, 0.45),
    "VG01-TRPV1|a": (0.36, 0.36),
    "VG01-TRPV1|b": (0.37, 0.37),
    "VG01-TRPV1|c": (0.4, 0.36),
    "VG01-Tac1|a": (0.5, 0.5),
    "VG01-Tac1|b": (0.49, 0.49),
    "VG02-5HT3|a": (0.28, 0.4),
    "VG02-5HT3|b": (0.28, 0.38),
    "VG02-Pirt1|a": (0.5, 0.5),
    "VG02-Pirt1|b": (0.46, 0.46),
    "VG02-TRPV1|a": (0.5, 0.5),
    "VG03-5HT3|a": (0.4, 0.4),
    "VG03-5HT3|b": (0.39, 0.39),
    "VG03-Pirt1|a": (0.5, 0.5),
    "VG03-Pirt1|b": (0.53, 0.53),
    "VG03-TRPV1|a": (0.41, 0.47),
    "VG03-TRPV1|b": (0.47, 0.47),
    "VG03-Tac1|a": (0.57, 0.57),
    "VG04-Tac1|a": (0.42, 0.28),
    "VG04-Tac1|b": (0.42, 0.33),
    "VG05-Tac1|a": (0.48, 0.43),
}
CUT_BELOW = {"VG03-Tac1|a"}  # this image is upside down: jugular below the line
# Other tissue in the image, left out (x0, y0, x1, y1 as fractions).
EXCLUDE = {
    "VG01-Pirt1|a": [(0.9, 0, 1, 1)],
    "VG01-Pirt1|b": [(0.9, 0, 1, 1)],
    "VG01-TRPV1|a": [(0.9, 0, 1, 1)],
    "VG01-TRPV1|b": [(0, 0, 0.45, 0.33)],
}
# In the 20x fields, corners that belong to the other ganglion or cannot be told, left out.
FIELD_EXCLUDE = {
    ("sam-4", "J"): [(0, 0.66, 0.32, 1)],
    ("sam-4", "N"): [(0.6, 0, 1, 0.4), (0.3, 0, 1, 0.1)],
    ("sam-5", "J"): [],
    ("sam-5", "N"): [(0, 0, 1, 0.2)],
    ("sam-6", "J"): [(0, 0.68, 0.4, 1), (0, 0.88, 0.6, 1)],
    ("sam-6", "N"): [(0.5, 0, 1, 0.35)],
    ("sam-1", "J"): [(0, 0.92, 0.6, 1)],
    ("sam-1", "N"): [(0.3, 0, 0.55, 0.2)],
    ("sam-2", "J"): [],
    ("sam-2", "N"): [(0.4, 0, 0.6, 0.2)],
    ("sam-3", "J"): [],
    ("sam-3", "N"): [(0.2, 0, 0.55, 0.12)],
}
THRESHOLDS = {"isodata": (threshold_isodata, 1.0), "otsu": (threshold_otsu, 1.0),
              "li": (threshold_li, 1.0), "isodata x0.7": (threshold_isodata, 0.7),
              "isodata x1.4": (threshold_isodata, 1.4)}
PRIMARY = "isodata"


def ganglia_10x():
    """The merged images with anti-TRPV1: {'VG01-Pirt1|a': red tdTomato, green TRPV1}."""
    paths = [p for p in sorted(MANIFEST) if p.startswith("files/primary/sub-VG") and "merged" in p]
    out = {}
    for p, im in read_many(paths, tiff).items():
        animal = "-".join(p.split("/")[2].split("-")[1:3])
        out[f"{animal}|{p.rsplit('/', 1)[1].split('_')[1]}"] = im[..., :2]
    return out


def ganglia_20x():
    """The 20x fields with anti-TRKA: {(sample, 'J' or 'N'): (image, channel names)}."""
    fields = {}
    for p in sorted(MANIFEST):
        name = p.split("/")[-1]
        if not re.match(r"files/primary/sub-(Trpv1|Tac1)-0", p) or not p.endswith(".tif"):
            continue
        if "20x" not in name and "TrkA_VR1" not in name or re.search("mer?ged", name):
            continue
        ch = ("tdT" if "omato" in name else "TRPV1" if name.endswith("VR1.tif") else
              "TRKA" if name.endswith("TrkA.tif") else "TRKB")
        fields.setdefault((p.split("/")[3], "J" if "Jug" in name else "N"), {})[ch] = p
    images = read_many([p for f in fields.values() for p in f.values()], tiff)
    out = {}
    for k, f in fields.items():
        names = ["tdT", "TRKA", "TRPV1" if "TRPV1" in f else "TRKB"]
        out[k] = (np.stack([images[f[n]].max(2) for n in names], -1), names)
    return out


# The same six ganglia whole, at 10x: boundary (as CUT) and the strips that show another ganglion. ASSUMPTION,
# placed by eye like CUT, on a grey image of the brightest of the three channels at each pixel.
CUT_TRK = {"sam-1": (0.46, 0.44), "sam-2": (0.4, 0.4), "sam-3": (0.52, 0.5), "sam-4": (0.53, 0.42),
           "sam-5": (0.5, 0.5), "sam-6": (0.49, 0.45)}
EXCLUDE_TRK = {"sam-1": [(0, 0, 0.07, 1), (0.96, 0, 1, 1)], "sam-2": [(0, 0, 0.04, 1)], "sam-3": [(0, 0, 0.15, 1)],
               "sam-4": [(0.95, 0, 1, 1)], "sam-5": [(0, 0, 0.13, 1)], "sam-6": [(0.93, 0, 1, 1)]}


def ganglia_trk10():
    """The 10x images of the TRK set, whole ganglia: {sample: (image, channel names)}."""
    fields = {}
    for p in sorted(MANIFEST):
        name = p.split("/")[-1]
        if re.match(r"files/primary/sub-(Trpv1|Tac1)-0", p) and "_10x_" in name and "merged" not in name:
            ch = ("tdT" if "omato" in name else "TRPV1" if name.endswith("VR1.tif") else
                  "TRKA" if name.endswith("TrkA.tif") else "TRKB")
            fields.setdefault(p.split("/")[3], {})[ch] = p
    images = read_many([p for f in fields.values() for p in f.values()], tiff)
    out = {}
    for k, f in fields.items():
        names = ["tdT", "TRKA", "TRPV1" if "TRPV1" in f else "TRKB"]
        out[k] = (np.stack([images[f[n]].max(2) for n in names], -1), names)
    return out


# Somata marked by eye in six crops of 100 x 100 pixels (151 um) of the 10x anti-TRPV1 images, by the agent, from
# the two raw channels alone and before the automatic outlines were seen. The crop is centred on the soma nearest
# to the median position of the ganglion in the first image of the strain's first mouse. The paper's percentages were
# known to the agent. (image, ganglion, left, top): (x, y, TRPV1+) of clear tdT+ somata, and of dim ones.
HAND = {
    ("VG01-Pirt1|a", "N", 483, 391): (
        [(30, 9, 0), (30, 26, 1), (53, 11, 1), (54, 32, 0), (52, 53, 1), (83, 12, 0), (92, 21, 0), (88, 64, 1),
         (34, 85, 0), (56, 94, 0), (95, 94, 1)], []),
    ("VG01-Pirt1|a", "J", 473, 202): (
        [(50, 49, 0), (66, 86, 0), (85, 94, 0)], [(21, 33, 1), (82, 5, 0), (53, 34, 1), (84, 39, 1), (45, 91, 0)]),
    ("VG01-5HT3|a", "N", 424, 692): (
        [(29, 9, 0), (41, 5, 1), (49, 20, 0), (75, 5, 0), (92, 6, 0), (64, 18, 0), (78, 16, 1), (95, 21, 1),
         (64, 30, 1), (72, 27, 1), (80, 32, 1), (57, 37, 0), (71, 39, 0), (94, 40, 0), (49, 49, 0), (85, 49, 1),
         (64, 55, 0), (75, 61, 0), (62, 68, 1), (87, 60, 0), (86, 69, 0), (73, 77, 0), (6, 80, 0), (95, 78, 0),
         (84, 93, 1)], []),
    ("VG01-TRPV1|a", "N", 534, 391): (
        [(6, 6, 1), (54, 5, 1), (49, 13, 1), (69, 11, 1), (92, 10, 1), (17, 19, 1), (31, 17, 1), (41, 20, 1),
         (36, 29, 0), (8, 31, 1), (59, 31, 0), (66, 37, 1), (78, 39, 1), (50, 45, 0), (52, 54, 1), (65, 54, 0),
         (91, 49, 0), (95, 57, 0), (27, 60, 0), (65, 67, 0), (39, 72, 0), (90, 69, 1), (81, 79, 1), (35, 86, 0),
         (6, 84, 1), (65, 87, 1), (19, 94, 1)], []),
    ("VG01-TRPV1|a", "J", 659, 82): (
        [(40, 15, 1), (45, 26, 0), (54, 5, 0), (68, 5, 1), (59, 14, 1), (65, 22, 0), (72, 16, 0), (80, 22, 1),
         (80, 34, 1), (53, 24, 0), (54, 34, 1), (33, 34, 1), (23, 44, 1), (23, 61, 1), (50, 50, 0), (51, 62, 0),
         (35, 69, 1), (17, 74, 0), (50, 77, 0), (61, 69, 1), (74, 70, 1), (62, 82, 0), (85, 80, 0), (76, 83, 0),
         (29, 91, 0), (43, 90, 1), (62, 94, 1), (80, 93, 1), (93, 90, 1)], [(93, 27, 0), (88, 62, 0), (70, 50, 0)]),
    ("VG01-Tac1|a", "J", 398, 255): (
        [(65, 10, 1), (62, 19, 1), (87, 12, 0), (92, 29, 0), (56, 22, 1), (57, 29, 1), (70, 26, 1), (64, 35, 1),
         (57, 41, 0), (73, 42, 1), (82, 49, 1), (50, 52, 0), (47, 61, 1), (61, 54, 1), (71, 54, 1), (67, 63, 1),
         (74, 64, 1), (57, 68, 1), (75, 73, 1), (71, 82, 0), (83, 64, 0), (39, 80, 0), (51, 80, 0), (39, 91, 0),
         (75, 90, 1), (54, 95, 0), (67, 95, 0), (35, 70, 0)], []),
}


def hand_match(key, cells, shape):
    """Automatic tdT+ somata of a hand-counted crop paired one to one with the marks (nearest, within 7 pixels):
    the somata inside the crop, their positions in it, the marks, and the paired indices."""
    clear, dim = HAND[key]
    marks = np.array(clear + dim, float)
    x, y = cells.x * shape[1] - key[2], cells.y * shape[0] - key[3]
    inside = x.between(5, 95) & y.between(5, 95)
    d = np.hypot(x[inside].to_numpy()[:, None] - marks[:, 0], y[inside].to_numpy()[:, None] - marks[:, 1])
    a, b = linear_sum_assignment(np.where(d < 7, d, 1e3))
    ok = d[a, b] < 7
    return cells[inside], np.c_[x[inside], y[inside]], marks, len(clear), a[ok], b[ok]


FIELD_ANIMAL = {"sam-1": "TRPV1 01", "sam-2": "TRPV1 01", "sam-3": "TRPV1 02",
                "sam-4": "Tac1 01", "sam-5": "Tac1 01", "sam-6": "Tac1 02"}


def half_diameter(fine, lab, owner, r, um, reach=8.0):
    """Diameter (um) of one soma outlined at half of its own peak above the tissue around it.

    fine is the image smoothed by 1 um, lab the labelled somata and r the region of the soma. The peak is
    the 90th percentile of the soma and the surround the lower quartile of the free tissue within reach.
    owner gives the nearest soma of every pixel: a pixel nearer to another soma belongs to that one.
    """
    pad = int(round(reach / um))
    y0, x0, y1, x1 = r.bbox
    box = (slice(max(0, y0 - pad), y1 + pad), slice(max(0, x0 - pad), x1 + pad))
    im, near = fine[box], lab[box]
    me, free = near == r.label, near == 0
    ring = ndi.binary_dilation(me, iterations=pad) & free
    low = np.percentile(im[ring], 25) if ring.sum() > 10 else 0.0
    part = (im > (low + np.percentile(im[me], 90)) / 2) & (owner[box] == r.label)
    pieces, n = ndi.label(part)
    if not n or not (pieces[me] > 0).any():
        return np.nan
    part = ndi.binary_fill_holes(pieces == np.bincount(pieces[me & (pieces > 0)]).argmax())
    if part.sum() > 30:
        pieces, n = ndi.label(ndi.binary_opening(part))
        part = pieces == 1 + np.argmax(np.bincount(pieces.ravel())[1:]) if n else part
    q = regionprops(part.astype(int))[0]
    return (q.axis_major_length + q.axis_minor_length) / 2 * um


def segment(channel, um, thr, dmin=6.0, dmax=45.0):
    """Somata of one channel: [(centre, diameters in um at half maximum and at the threshold, pixels)],
    the smoothed image and the number of objects left out. dmin and dmax apply to the threshold outline."""
    x = channel.astype(float)
    smooth = ndi.gaussian_filter(x, 1.5 / um)
    blob = -ndi.gaussian_laplace(x, 3 / um)
    core = ndi.binary_opening(ndi.binary_fill_holes((smooth > thr) & (blob > 0)))
    seed = (-ndi.gaussian_laplace(x, 5 / um) * 25 / 255
            + ndi.gaussian_filter(ndi.distance_transform_edt(core), 1) * um / 10)
    peaks = peak_local_max(seed, min_distance=max(2, int(round(5 / um))), labels=core.astype(int),
                           exclude_border=False)
    markers = np.zeros(x.shape, int)
    markers[tuple(peaks.T)] = np.arange(1, len(peaks) + 1)
    full = ndi.binary_dilation(core, iterations=max(1, int(round(1.5 / um)))) & (smooth > thr)
    lab = watershed(-smooth, watershed(-seed, markers, mask=core), mask=full)
    cells, dropped, fine = [], 0, ndi.gaussian_filter(x, 1.0 / um)
    owner = lab[tuple(ndi.distance_transform_edt(lab == 0, return_distances=False, return_indices=True))]
    for r in regionprops(lab):
        d = (r.axis_major_length + r.axis_minor_length) / 2 * um
        if dmin <= d <= dmax and r.solidity >= 0.75 and r.axis_minor_length >= 0.45 * r.axis_major_length:
            cells.append((r.centroid, half_diameter(fine, lab, owner, r, um), d, tuple(r.coords.T)))
        else:
            dropped += 1
    return cells, smooth, dropped


def partners(cells, shape):
    """Symmetric double labelling: for each pair of channels, the somata that are one another's best match
    and share at least half of the smaller one. {(a, b): set of indices in a}."""
    maps = []
    for found in cells:
        m = np.zeros(shape, int)
        for i, c in enumerate(found, 1):
            m[c[3]] = i
        maps.append(m)
    size = [np.bincount(m.ravel(), minlength=len(f) + 1) for m, f in zip(maps, cells)]
    out = {}
    for a in range(len(cells)):
        for b in range(a + 1, len(cells)):
            on = (maps[a] > 0) & (maps[b] > 0)
            pairs, n = np.unique(np.stack([maps[a][on], maps[b][on]]), axis=1, return_counts=True)
            best_a, best_b = {}, {}
            for (i, j), k in zip(pairs.T, n):
                if k >= 0.5 * min(size[a][i], size[b][j]):
                    best_a[i] = max(best_a.get(i, (0, 0)), (k, j)); best_b[j] = max(best_b.get(j, (0, 0)), (k, i))
            both = [(i, j) for i, (_, j) in best_a.items() if best_b[j][1] == i]
            out[a, b], out[b, a] = {i - 1 for i, _ in both}, {j - 1 for _, j in both}
    return out


def find_cells(image, um, names, setting, dmin=6.0, dmax=45.0):
    """One row per soma found in each channel; r_X is the soma's mean in channel X over X's threshold, and
    m_X tells whether it is matched one to one with a soma found in X (NaN where X is not stained)."""
    fn, k = THRESHOLDS[setting]
    smooth, thr, cells, drop = [], [], [], {}
    for c, n in enumerate(names):
        a = ndi.gaussian_filter(image[..., c].astype(float), 1.5 / um)
        t = k * fn(a[a > np.percentile(a, 20)])  # the darkest fifth is bare slide
        found, a, drop[n] = segment(image[..., c], um, t, dmin, dmax)
        smooth.append(a), thr.append(t), cells.append(found)
    h, w = image.shape[:2]
    pair = partners(cells, (h, w))
    rows = [[names[c], x / w, y / h, d, e, image[..., c][px].max() == 255] + [smooth[j][px].mean() / thr[j] for j in range(len(names))]
            + [float(j == c or i in pair[c, j]) for j in range(len(names))]
            for c, found in enumerate(cells) for i, ((y, x), d, e, px) in enumerate(found)]
    t = pd.DataFrame(rows, columns=["found_in", "x", "y", "d", "d_threshold", "clipped"] + [f"r_{n}" for n in names] + [f"m_{n}" for n in names])
    return t.assign(dropped=t.found_in.map(drop))


def _inside(t, boxes):
    keep = np.zeros(len(t), bool)
    for x0, y0, x1, y1 in boxes:
        keep |= (t.x.between(x0, x1) & t.y.between(y0, y1)).to_numpy()
    return keep


def cells_10x(args):
    key, image, setting, *gate = args
    t = find_cells(image, UM_10X, ["tdT", "TRPV1"], setting, *gate)
    t = t[~_inside(t, EXCLUDE.get(key, []))].copy()
    left, right = CUT[key]
    # height above the line, as a fraction of the image height; positive is jugular
    t["above"] = (left + (right - left) * t.x - t.y) * (-1 if key in CUT_BELOW else 1)
    t["jug"] = t.above > 0
    # one Tac1 ganglion (VG04) has a side lobe that can be read as jugular: variant
    t["jug_lobe"] = t.jug | (key.startswith("VG04-Tac1") & (t.x > 0.62) & (t.y < 0.7))
    animal = key.split("|")[0]
    return t.assign(strain=animal.split("-")[1].replace("Pirt1", "Pirt"), animal=animal, image=key,
                    setting=setting)


def cells_20x(args):
    (sample, field), (image, names), setting = args
    t = find_cells(image, UM_20X, names, setting)
    return t.assign(jug=field == "J", other=_inside(t, FIELD_EXCLUDE[sample, field]),
                    strain=FIELD_ANIMAL[sample].split()[0], animal=FIELD_ANIMAL[sample],
                    image=f"{sample} {field}", setting=setting)


def cells_trk10(args):
    sample, (image, names), setting = args
    t = find_cells(image, UM_TRK10, names, setting)
    t = t[~_inside(t, EXCLUDE_TRK[sample])].copy()
    left, right = CUT_TRK[sample]
    t["above"] = left + (right - left) * t.x - t.y
    return t.assign(jug=t.above > 0, strain=FIELD_ANIMAL[sample].split()[0], animal=FIELD_ANIMAL[sample],
                    image=sample, setting=setting)


def fraction(t, label, laxity=1.0):
    """Share of the rows positive for label, pooled and as the mean of the animals, with n."""
    pos = t[f"r_{label}"].dropna() > laxity
    if not len(pos):
        return dict(pooled=np.nan, animals=np.nan, n=0, k=0, each={})
    each = pos.groupby(t.animal[pos.index]).mean()
    return dict(pooled=pos.mean(), animals=each.mean(), n=len(pos), k=int(pos.sum()),
                each=each.round(3).to_dict())


# ---------------------------------------------------------------- ANOVA with Sidak's test (O4)
def anova_sidak(groups, pairs, m=None):
    """Sidak's comparisons with the ANOVA's pooled variance, as Prism makes them.

    groups: {name: values}. The same residual variance serves a one-way ANOVA over all the groups and
    a two-way ANOVA with interaction over the same cells, so readings a to c of O4 differ only in the
    size m of the family.
    """
    m = m or len(pairs)
    g = {k: np.asarray(v, float) for k, v in groups.items()}
    df = sum(map(len, g.values())) - len(g)
    mse = sum(((v - v.mean()) ** 2).sum() for v in g.values()) / df
    rows = []
    for a, b in pairs:
        diff = g[a].mean() - g[b].mean()
        t = diff / np.sqrt(mse * (1 / len(g[a]) + 1 / len(g[b])))
        p = 2 * stats.t.sf(abs(t), df)
        rows.append(dict(a=str(a), b=str(b), n_a=len(g[a]), n_b=len(g[b]), mean_a=g[a].mean(), mean_b=g[b].mean(),
                         diff=diff, t=t, p=p, p_adj=-np.expm1(m * np.log1p(-min(p, 1 - 1e-16))), family=m))
    f = stats.f_oneway(*g.values())
    return pd.DataFrame(rows), dict(F=f.statistic, p=f.pvalue, df=(len(g) - 1, df))


# ---------------------------------------------------------------- medulla
LEVELS = [480, 240, 0, -200, -360, -720, -1080]  # um from obex, rostral positive
# Slide position of the first section in the two mice whose first slide row is empty and whose
# "Obex" number counts from the first section (see the notebook's data check).
FIRST_SLOT = {"M2APR0501": 8, "M2APR0502": 8}
SECTION_UM = 40
# Sections torn or folded where structures are measured have no landmark and are not used.
# {mouse: {level: (x, y of the dorsal midline surface, x, y of the ventral)}}, in 2 x 2 binned pixels.
LANDMARKS = {
    "M42AUG2301": {-720: (463, 396, 189, 408), -200: (469, 422, 219, 420), 0: (476, 429, 236, 414), 240: (420, 445, 157, 445), 480: (420, 405, 175, 431)},
    "M39JUN1401": {-1080: (231, 169, 476, 183), -720: (143, 148, 420, 174), -360: (157, 148, 469, 157), -200: (198, 138, 490, 147), 0: (236, 164, 525, 157), 240: (259, 164, 516, 134)},
    "M36JUL1402": {-1080: (502, 113, 259, 113), -720: (446, 122, 219, 117), -360: (472, 108, 201, 108), -200: (511, 134, 203, 131), 0: (458, 129, 210, 129), 240: (493, 129, 254, 113)},
    "M36JUL1403": {-1080: (437, 375, 187, 358), -720: (519, 375, 254, 410), -360: (469, 387, 175, 414), -200: (493, 387, 196, 391), 0: (432, 396, 192, 428), 240: (414, 379, 170, 396), 480: (353, 405, 145, 401)},
    "M35JUL2502": {-1080: (201, 370, 469, 365), -720: (245, 405, 551, 393), -360: (210, 375, 521, 379), -200: (213, 424, 498, 428), 0: (292, 401, 551, 401), 240: (254, 405, 516, 391), 480: (288, 434, 560, 422)},
    "F38OCT0501": {-1080: (259, 91, 525, 89), -720: (213, 103, 525, 100), -360: (175, 103, 498, 110), -200: (212, 110, 530, 103), 0: (192, 117, 469, 110), 240: (245, 160, 525, 164)},
    "M1JUN2602": {-1080: (476, 155, 210, 150), -720: (420, 115, 166, 117), -360: (446, 63, 157, 108), -200: (460, 100, 157, 86), 0: (495, 112, 245, 106), 240: (394, 103, 152, 129), 480: (388, 124, 161, 124)},
    "M3JUL0301": {-1080: (149, 173, 423, 150), -720: (219, 133, 498, 138), -360: (233, 94, 504, 101), -200: (254, 112, 563, 108), 0: (262, 117, 498, 100), 240: (224, 129, 455, 112)},
    "M3JUL0302": {-1080: (414, 391, 178, 400), -720: (525, 391, 259, 417), -360: (434, 391, 149, 380), -200: (476, 408, 196, 398), 0: (467, 384, 236, 394), 240: (455, 352, 210, 365), 480: (481, 377, 227, 387)},
    "M4JUN1201": {-1080: (224, 333, 463, 342), -720: (213, 387, 493, 394), -360: (245, 391, 512, 394), -200: (213, 382, 469, 401), 0: (271, 360, 490, 386), 240: (210, 365, 423, 377), 480: (288, 351, 481, 382)},
    "M4JUN1203": {-1080: (233, 365, 469, 356), -720: (233, 380, 472, 380), -360: (233, 396, 490, 382), -200: (213, 415, 446, 396), 0: (315, 370, 525, 375), 240: (275, 365, 481, 356), 480: (301, 347, 507, 337)},
    "F8": {-1080: (469, 420, 205, 429), -720: (504, 466, 189, 461), -360: (504, 424, 175, 434), -200: (507, 429, 192, 433), 0: (502, 396, 227, 391), 240: (446, 429, 210, 429), 480: (451, 412, 196, 415)},
    "M9": {-1080: (201, 389, 472, 377), -720: (219, 417, 547, 403), -360: (224, 424, 507, 420), -200: (213, 420, 446, 389), 0: (222, 429, 476, 420)},
    "M15": {-1080: (219, 115, 481, 115), -720: (201, 89, 486, 75), -200: (189, 400, 451, 450), 0: (236, 420, 493, 431), 240: (241, 420, 507, 420), 480: (254, 417, 490, 420)},
    "M25": {-1080: (262, 365, 512, 365), -720: (196, 415, 469, 412), -360: (241, 420, 504, 412), -200: (213, 389, 472, 414), 0: (248, 398, 472, 407), 240: (254, 424, 469, 424), 480: (236, 415, 463, 420)},
    "M1FEB1401": {-1080: (201, 424, 542, 415), -720: (175, 412, 525, 354), -360: (166, 389, 568, 389), -200: (201, 415, 577, 389), 0: (219, 394, 525, 384), 240: (288, 389, 568, 358), 480: (324, 410, 586, 372)},
    "M2APR0501": {-1080: (519, 401, 192, 410), -720: (539, 403, 192, 410), -360: (507, 420, 175, 419), -200: (500, 415, 201, 410), 0: (490, 394, 184, 407), 240: (414, 401, 122, 398), 480: (490, 407, 201, 415)},
    "M2APR0502": {-720: (455, 407, 126, 415), -360: (533, 389, 206, 450), -200: (498, 407, 184, 433), 0: (472, 438, 227, 454), 240: (432, 442, 175, 419), 480: (437, 442, 184, 433)},
    "M4MAR0601": {-1080: (198, 380, 463, 377), -720: (149, 407, 546, 424), -360: (149, 407, 551, 433), -200: (189, 442, 533, 433), 0: (192, 424, 542, 424), 240: (236, 454, 586, 464), 480: (248, 442, 582, 450)},
}
SUBNUCLEI = ["SolC", "SolG", "SolM", "SolDL", "SolV", "SolVL"]
# Centre (depth, laterality) and half-widths of each structure in the normalised frame: depth 0 at
# the dorsal and 1 at the ventral midline surface, laterality 0 at the midline and 1 at the lateral
# edge, both in units of a frame of -0.35 to 1.15 and -0.1 to 1.1. REST is reticular formation and
# ventral medulla, where the paper names no labelled area for Pirt, 5-HT3 or TRPV1.
ROI = {
    480: {
        "SolM": (0.235, 0.32, 0.022, 0.03), "SolDL": (0.19, 0.39, 0.022, 0.025), "TS": (0.225, 0.43, 0.018, 0.03),
        "SolV": (0.265, 0.42, 0.018, 0.03), "SolVL": (0.27, 0.49, 0.022, 0.03), "MVe": (0.13, 0.35, 0.035, 0.06),
        "DMX": (0.24, 0.24, 0.018, 0.03), "N12": (0.31, 0.16, 0.03, 0.03), "ECu": (0.13, 0.58, 0.03, 0.04),
        "Pa5": (0.19, 0.7, 0.022, 0.03), "Sp5": (0.45, 0.74, 0.09, 0.05), "REST": (0.6, 0.35, 0.12, 0.18),
    },
    240: {
        "SolM": (0.225, 0.27, 0.022, 0.03), "SolDL": (0.18, 0.35, 0.022, 0.025), "TS": (0.205, 0.4, 0.018, 0.03),
        "SolV": (0.25, 0.38, 0.018, 0.03), "SolVL": (0.255, 0.45, 0.022, 0.03), "MVe": (0.12, 0.33, 0.03, 0.05),
        "DMX": (0.235, 0.19, 0.018, 0.025), "N12": (0.31, 0.14, 0.03, 0.03), "ECu": (0.09, 0.52, 0.03, 0.04),
        "Pa5": (0.18, 0.68, 0.022, 0.03), "Sp5": (0.42, 0.73, 0.09, 0.05), "REST": (0.6, 0.35, 0.12, 0.18),
    },
    0: {
        "AP": (0.205, 0.165, 0.018, 0.025), "SolC": (0.235, 0.21, 0.018, 0.022), "SolG": (0.215, 0.255, 0.018, 0.025),
        "SolM": (0.26, 0.27, 0.018, 0.03), "SolDL": (0.215, 0.31, 0.018, 0.022), "TS": (0.25, 0.35, 0.018, 0.025),
        "SolV": (0.29, 0.35, 0.018, 0.03), "SolVL": (0.29, 0.42, 0.02, 0.03), "DMX": (0.28, 0.18, 0.016, 0.03),
        "N12": (0.35, 0.14, 0.03, 0.04), "Gr": (0.165, 0.31, 0.02, 0.025), "Cu": (0.12, 0.41, 0.03, 0.04),
        "ECu": (0.09, 0.52, 0.025, 0.035), "Pa5": (0.185, 0.68, 0.022, 0.03), "Sp5": (0.4, 0.73, 0.1, 0.05),
        "REST": (0.6, 0.35, 0.12, 0.18),
    },
    -360: {
        "AP": (0.285, 0.1, 0.014, 0.022), "SolC": (0.33, 0.12, 0.02, 0.025), "SolG": (0.3, 0.17, 0.016, 0.025),
        "SolM": (0.345, 0.21, 0.018, 0.03), "SolDL": (0.305, 0.24, 0.016, 0.022), "TS": (0.335, 0.28, 0.016, 0.022),
        "SolV": (0.37, 0.28, 0.018, 0.025), "SolVL": (0.365, 0.34, 0.018, 0.025), "DMX": (0.38, 0.12, 0.014, 0.03),
        "N12": (0.45, 0.12, 0.03, 0.04), "Gr": (0.23, 0.25, 0.02, 0.04), "Cu": (0.21, 0.38, 0.025, 0.05),
        "ECu": (0.17, 0.48, 0.02, 0.03), "Pa5": (0.235, 0.6, 0.025, 0.035), "Sp5": (0.42, 0.72, 0.1, 0.06),
        "REST": (0.62, 0.35, 0.12, 0.18),
    },
    -720: {
        "SolC": (0.33, 0.1, 0.02, 0.04), "SolM": (0.355, 0.18, 0.016, 0.025), "SolDL": (0.315, 0.2, 0.016, 0.022),
        "TS": (0.34, 0.26, 0.016, 0.022), "SolV": (0.37, 0.24, 0.016, 0.022), "SolVL": (0.365, 0.3, 0.016, 0.022),
        "DMX": (0.395, 0.12, 0.014, 0.03), "N12": (0.46, 0.12, 0.03, 0.04), "Gr": (0.26, 0.2, 0.02, 0.05),
        "Cu": (0.23, 0.36, 0.025, 0.05), "Sp5": (0.24, 0.6, 0.03, 0.09), "REST": (0.6, 0.35, 0.12, 0.15),
    },
    -1080: {
        "SolC": (0.345, 0.12, 0.018, 0.05), "SolM": (0.375, 0.15, 0.014, 0.03), "SolV": (0.375, 0.21, 0.016, 0.025),
        "SolVL": (0.365, 0.25, 0.016, 0.022), "Gr": (0.27, 0.17, 0.025, 0.05), "Cu": (0.25, 0.34, 0.025, 0.05),
        "Sp5": (0.215, 0.57, 0.03, 0.09), "N12": (0.45, 0.13, 0.03, 0.04), "REST": (0.6, 0.35, 0.12, 0.15),
    },
}
ROI[-200] = {n: tuple(np.mean([ROI[0][n], ROI[-360][n]], 0)) for n in ROI[0] if n in ROI[-360]}
del ROI[0]["AP"]  # at obex the area postrema is a thin roof over the canal
CANAL = {
    "M42AUG2301": (442, 428),
    "M39JUN1401": (259, 143),
    "M36JUL1402": (465, 134),
    "M36JUL1403": (462, 387),
    "M35JUL2502": (247, 419),
    "F38OCT0501": (252, 108),
    "M1JUN2602": (411, 94),
    "M3JUL0301": (320, 115),
    "M3JUL0302": (425, 401),
    "M4JUN1201": (261, 382),
    "M4JUN1203": (255, 415),
    "F8": (462, 429),
    "M9": (250, 420),
    "M15": (213, 407),
    "M25": (271, 398),
    "M1FEB1401": (255, 410),
    "M2APR0501": (462, 424),
    "M2APR0502": (467, 410),
    "M4MAR0601": (248, 436),
}
SIDE = 300


def slot(path):
    """Position of a section in the series, from slide (24 sections), row (8) and place."""
    s, r, n = map(int, re.search(r"S(\d+)[_-]R(\d)[_-](\d+)", path).groups())
    return (s - 1) * 24 + (r - 1) * 8 + n


def medulla_files(mouse):
    return sorted(p for p in MANIFEST if p.startswith(f"files/primary/sub-{mouse}/") and p.endswith(".nd2"))


def positions(mouse, obex):
    """{path: um from obex, rostral positive}."""
    return {p: (slot(p) - FIRST_SLOT.get(mouse, 0) - obex) * SECTION_UM for p in medulla_files(mouse)}


def section(raw):
    """An nd2 image, 2 x 2 binned, with its scale and exposure."""
    f = nd2.ND2File(io.BytesIO(raw))
    a = f.asarray()
    a = a.reshape(-1, *a.shape[-2:])[0]
    h, w = a.shape
    text = f.text_info.get("description", "")
    exp = re.search(r"Exposure: ([\d.]+) (m?s)", text)
    gain = re.search(r"Visual Gain: ([^\r\n]+)", text)
    ms = float(exp.group(1)) * (1 if exp.group(2) == "ms" else 1000) if exp else np.nan
    return dict(image=a[: h // 2 * 2, : w // 2 * 2].reshape(h // 2, 2, w // 2, 2).mean((1, 3)).astype("f4"),
                um=f.voxel_size().x, exposure_ms=ms, gain=gain.group(1).strip() if gain else None,
                shape=(h, w), saturated=float((a >= 16383).mean()), max=int(a.max()))


def warp(q, marks):
    """The half section that is complete, in the normalised frame, less the slide's brightness."""
    smooth = ndi.gaussian_filter(q, 2)
    base = np.percentile(smooth, 3)
    bright = smooth[smooth > base + 0.5 * (np.percentile(smooth, 90) - base)]
    m = ndi.binary_opening(ndi.binary_fill_holes(smooth > base + 0.25 * (np.median(bright) - base)), iterations=5)
    lab, n = ndi.label(m)
    m = lab == 1 + np.argmax(ndi.sum(m, lab, range(1, n + 1)))
    d, e = np.array(marks[:2], float), np.array(marks[2:], float) - marks[:2]
    length = np.hypot(*e)
    e /= length
    nrm = np.array([-e[1], e[0]])
    yy, xx = np.nonzero(m)
    u = (xx - d[0]) * e[0] + (yy - d[1]) * e[1]
    v = (xx - d[0]) * nrm[0] + (yy - d[1]) * nrm[1]
    if (v > 0).sum() < (v < 0).sum():  # the side with more tissue is the one in view
        nrm, v = -nrm, -v
    width = np.percentile(v[(v > 0) & (u > -0.3 * length) & (u < 1.1 * length)], 99.5)
    uu, vv = np.meshgrid(np.linspace(-0.35, 1.15, SIDE), np.linspace(-0.1, 1.1, SIDE))
    x = d[0] + uu * length * e[0] + vv * width * nrm[0]
    y = d[1] + uu * length * e[1] + vv * width * nrm[1]
    return dict(image=ndi.map_coordinates(q - base, [y, x], order=1, cval=0),
                tissue=ndi.map_coordinates(m.astype(float), [y, x], order=0) > 0,
                length=length, width=width, d=d, e=e, n=nrm)


def _surface(tissue, v, h=0.03):
    rows = tissue[max(0, int((v - h) * SIDE)):int((v + h) * SIDE) + 1]
    first = [np.argmax(r) for r in rows if r.any()]
    return np.median(first) / SIDE if first else np.nan


def place(warped, level, reference=None):
    """{(mouse, structure): ellipse}, moved with the dorsal surface of each section above it.

    ROI gives the position in the typical section of a level. A section's regions are moved by the distance of its
    surface from the median surface at that level over the sections of reference (all of warped by default), so
    where a mouse's regions lie depends on which mice are in reference. ASSUMPTION; the notebook tests it."""
    mice = [m for m, l in warped if l == level]
    typical = warped if reference is None else reference
    out = {}
    for name, (u, v, a, b) in ROI[level].items():
        s = {m: _surface(warped[m, level]["tissue"], v) for m in mice}
        mid = np.nanmedian([_surface(w["tissue"], v) for (_, l), w in typical.items() if l == level])
        for m in mice:
            shift = 0.0 if name == "REST" or np.isnan(s[m]) else np.clip(s[m] - mid, -0.08, 0.08)
            if name == "Sp5" and level > -700:  # tall region, only its top follows the surface
                shift *= 0.5
            out[m, name] = (u + shift, v, a, b)
    if level == -200:  # the area postrema lies between canal and surface
        for m in mice:
            w = warped[m, level]
            p = np.array(CANAL[m]) * 0.45 + w["d"] * 0.55 - w["d"]
            out[m, "AP"] = ((p @ w["e"] / w["length"] + 0.35) / 1.5, 0.1 / 1.2 + 0.02, 0.012, 0.03)
    return out


# Reticular formation between nTS and Sp5, named by the paper as labelled in no strain but Tac1-tdT (by its
# "widespread" label). A stricter background than REST, as it lies next to the labelled structures.
RETICULAR = (0.5, 0.45, 0.05, 0.06)
# The intermediate subnucleus, for Fig. 13 only: between SolM and SolV, ventral of the tract.
SOLIM = (0.365, 0.245, 0.012, 0.015)
# Sp5 as a band along the surface of the section (the tract and the superficial and outer part of the
# nucleus): from 35 to 300 um inside the outline of the tissue, lateral of the first number and between the
# depths that follow, by level. ASSUMPTION, after the atlas: the outline sets the course, brightness does not.
SP5_BAND = {480: (0.66, 0.24, 0.65), 240: (0.66, 0.24, 0.65), 0: (0.66, 0.24, 0.65), -200: (0.66, 0.24, 0.65),
            -360: (0.66, 0.24, 0.65), -720: (0.5, 0.1, 0.6), -1080: (0.48, 0.1, 0.6)}


def sp5_band(w, level, du=0.0, dv=0.0, inner=300.0, outer=35.0):
    """Mask of the Sp5 band of a warped section (kept with the section, as every placement uses the same one)."""
    key = ("band", level, du, dv, inner, outer)
    if key in w:
        return w[key]
    um = (1.5 * w["length"] / SIDE * 6.45, 1.2 * w["width"] / SIDE * 6.45)  # per frame pixel in depth, laterality
    solid = ndi.binary_fill_holes(w["tissue"])
    deep = ndi.distance_transform_edt(solid, sampling=(um[1], um[0]))
    lat, top, bottom = SP5_BAND[level]
    w[key] = (deep > outer) & (deep < inner) & w["tissue"] & (LATERAL > lat + dv) & (DEPTH > top + du) & (DEPTH < bottom + du)
    return w[key]


GRID = np.meshgrid(np.linspace(0, 1, SIDE), np.linspace(0, 1, SIDE))
DEPTH, LATERAL = GRID


def ellipse(e, du=0.0, dv=0.0):
    u, v, a, b = e
    return ((DEPTH - u - du) / a) ** 2 + ((LATERAL - v - dv) / b) ** 2 <= 1


def measure(warped, du=0.0, dv=0.0, reference=None):
    """Mean brightness above the slide of each structure, by mouse and level.

    OUT is the tissue of the section outside every named structure, WHOLE the whole section, RET the reticular
    formation next to the nTS. Sp5 is the band of sp5_band, "Sp5 core" the ellipse of ROI inside it. A
    structure less than half covered by tissue is left empty. du, dv move the ellipses; reference is that of place.
    """
    rows = []
    for level in LEVELS:
        at = place(warped, level, reference)
        names = {n for _, n in at}
        for m, l in warped:
            if l != level:
                continue
            w = warped[m, l]
            tissue = w["tissue"] & (LATERAL > 0.08)
            named = np.zeros_like(tissue)
            for n in names:
                move = n != "REST"
                e = ellipse(at[m, n], du * move, dv * move)
                part = e & w["tissue"]
                rows.append((m, l, "Sp5 core" if n == "Sp5" else n, w["image"][part].mean() if part.sum() > 0.5 * e.sum() else np.nan))
                if move:
                    named |= e
            band = sp5_band(w, l, du, dv)
            named |= band
            rows.append((m, l, "Sp5", w["image"][band].mean()))
            rows.append((m, l, "RET", w["image"][ellipse(RETICULAR) & w["tissue"]].mean()))
            if l == -360:
                shift = at[m, "SolM"][0] - ROI[l]["SolM"][0]  # follows the surface as SolM does
                rows.append((m, l, "SolIM", w["image"][ellipse(SOLIM, du + shift, dv) & w["tissue"]].mean()))
            # one rule for all levels: every pixel of the lateral dorsal quarter, where Sp5, its tract
            # and Pa5 lie (variant for the rostral-caudal comparison of Sp5)
            side = w["tissue"] & (LATERAL > 0.6) & (DEPTH < 0.65)
            rows.append((m, l, "Sp5 side", w["image"][side].mean()))
            rows.append((m, l, "OUT", w["image"][tissue & ~named].mean()))
            rows.append((m, l, "WHOLE", w["image"][tissue].mean()))
    t = pd.DataFrame(rows, columns=["mouse", "level", "structure", "x"])
    t = t.pivot_table(index=["mouse", "level"], columns="structure", values="x")
    t["nTS"] = t[SUBNUCLEI].mean(axis=1)
    return t


NATIVE_UM = 3.225


def native_crop(raw, w, centre, half_um=330.0):
    """The full-resolution image around a point of the frame, turned so that depth runs right and laterality
    down, less the slide's brightness; and a function from frame coordinates to pixels of the crop."""
    a = nd2.ND2File(io.BytesIO(raw)).asarray()
    a = a.reshape(-1, *a.shape[-2:])[0].astype("f4")
    n = int(half_um / NATIVE_UM)
    s = np.arange(-n, n + 1)
    uu, vv = np.meshgrid(s, s)
    at = 2 * (w["d"] + (centre[0] * 1.5 - 0.35) * w["length"] * w["e"] + (centre[1] * 1.2 - 0.1) * w["width"] * w["n"])
    x = at[0] + uu * w["e"][0] + vv * w["n"][0]
    y = at[1] + uu * w["e"][1] + vv * w["n"][1]
    im = ndi.map_coordinates(a, [y, x], order=1, cval=0) - np.percentile(ndi.gaussian_filter(a, 4), 3)
    scale = np.array([1.5 * w["length"] * 2, 1.2 * w["width"] * 2])
    return im, lambda u, v: (n + (u - centre[0]) * scale[0], n + (v - centre[1]) * scale[1]), scale


def somata(im, contrast=0.4, um=NATIVE_UM, unlit=None):
    """Soma-like bodies of a full-resolution crop: (row, column) of compact peaks of 10 to 20 um that stand out
    from the ring around them by a share of its brightness, so that the grain of dense fibres does not pass.
    ASSUMPTION: the limit of 0.4 was set by eye on the crops shown in the notebook; 0.3 and 0.6 are run too.
    unlit is the brightness of plain tissue, the median of the crop unless given."""
    fine = ndi.gaussian_filter(im, 3 / um)
    blob = -ndi.gaussian_laplace(im, 5 / um)
    r = int(round(24 / um))
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
    d = np.hypot(yy, xx) * um
    ring = ndi.percentile_filter(fine, 75, footprint=(d > 14) & (d <= 24))
    if unlit is None:
        unlit = np.median(fine[fine > 0]) if (fine > 0).any() else 1.0
    ok = fine - ring > contrast * np.maximum(ring, 0.5 * unlit)
    return peak_local_max(np.where(ok, blob, 0), min_distance=int(round(10 / um)), threshold_abs=1e-6, exclude_border=r)


def in_ellipse(points, e, frame_to_crop, scale, grow=1.0):
    """Which (row, column) points of a crop lie in an ellipse of the frame."""
    x, y = frame_to_crop(e[0], e[1])
    if not len(points):
        return np.zeros(0, bool)
    return ((points[:, 1] - x) / (e[2] * scale[0] * grow)) ** 2 + ((points[:, 0] - y) / (e[3] * scale[1] * grow)) ** 2 <= 1


def dark_share(warped, limit=0.4):
    """Part of each ellipse that is darker than limit times REST in the same section: a hole, a tear or bare slide.
    The mask of the tissue fills holes, so they are not left out by it. By mouse and level."""
    rows = []
    for level in LEVELS:
        for (m, n), e in place(warped, level).items():
            w = warped[m, level]
            rest = w["image"][ellipse(ROI[level]["REST"]) & w["tissue"]].mean()
            rows.append((m, level, n, (w["image"][ellipse(e)] < limit * rest).mean()))
    t = pd.DataFrame(rows, columns=["mouse", "level", "structure", "x"])
    return t.pivot_table(index=["mouse", "level"], columns="structure", values="x")


def body_height(im, points, um=NATIVE_UM):
    """How far each soma-like body stands above the ring around it, in the units of the image (as in somata)."""
    fine = ndi.gaussian_filter(im, 3 / um)
    r = int(round(24 / um))
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
    d = np.hypot(yy, xx) * um
    ring = ndi.percentile_filter(fine, 75, footprint=(d > 14) & (d <= 24))
    return (fine - ring)[tuple(points.T)]


def implant(im, height, found, where, um=NATIVE_UM, step=30.0, spacing=60.0, size=14.0):
    """Test of somata(): discs of 14 um that stand height above their surround after its smoothing are added on a
    grid, spacing apart so that they do not meet, in shifted passes that leave step between all positions. where
    tells which (row, column) positions to use. Returns the positions and whether a body is found within 8 um of
    each. Positions within 16 um of a body already found are left out. No random numbers. Size, step and spacing are
    choices of the test."""
    r = int(round(24 / um))
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
    disc = (np.hypot(yy, xx) * um <= size / 2).astype(float)
    disc *= height / ndi.gaussian_filter(disc, 3 / um).max()
    fine = ndi.gaussian_filter(im, 3 / um)
    unlit = np.median(fine[fine > 0])
    grid, shift = int(round(spacing / um)), int(round(step / um))
    places, hit = [np.zeros((0, 2), int)], [np.zeros(0, bool)]
    for oy in range(0, grid, shift):
        for ox in range(0, grid, shift):
            at = np.array([(y, x) for y in range(2 * r + oy, im.shape[0] - 2 * r, grid) for x in range(2 * r + ox, im.shape[1] - 2 * r, grid)])
            keep = where(at)
            if len(found):
                keep &= np.hypot(*(at[:, None] - found[None]).T).min(0) * um > 16
            at = at[keep]
            if not len(at):
                continue
            (y0, x0), (y1, x1) = at.min(0) - 2 * r, at.max(0) + 2 * r + 1  # the part of the crop that matters
            new = im[y0:y1, x0:x1].copy()
            for y, x in at - (y0, x0):
                new[y - r:y + r + 1, x - r:x + r + 1] += disc
            p = somata(new, unlit=unlit) + (y0, x0)
            places.append(at)
            hit.append(np.hypot(*(at[:, None] - p[None]).T).min(0) * um <= 8 if len(p) else np.zeros(len(at), bool))
    return np.concatenate(places), np.concatenate(hit)


def implant_by_area(args):
    """implant() in one crop, for each named ellipse: (key, area, positions tried, found)."""
    key, im, to_crop, scale, at, names, height = args
    inside = {n: (lambda q, e=at[n]: in_ellipse(q, e, to_crop, scale)) for n in names if n in at}
    q, hit = implant(im, height, somata(im), lambda p: np.any([f(p) for f in inside.values()], 0))
    return [(*key, n, int(f(q).sum()), int(hit[f(q)].sum())) for n, f in inside.items()]


def match_outline(a, b):
    """Section b in the frame of section a, at its own size (no stretching), turned and moved so that the two
    outlines overlap best. The label is not used. Returns the image, the overlap of the outlines (area shared
    over area covered) and the ratios of height and half width (b over a)."""
    ratio = np.array([b["width"] / a["width"], b["length"] / a["length"]])  # rows (laterality), columns (depth)
    origin = np.array([0.1 / 1.2, 0.35 / 1.5]) * SIDE  # the dorsal midline point in the frame
    aspect = (1.2 * a["width"]) / (1.5 * a["length"])  # frame pixels are not square

    def transform(turn, dy, dx):
        c, s = np.cos(np.radians(turn)), np.sin(np.radians(turn))
        m = np.diag(1 / ratio) @ np.array([[c, -s / aspect], [s * aspect, c]])
        return m, origin - m @ (origin + np.array([dy, dx]))

    def overlap(p):
        m, off = transform(*p)
        step = 4
        moved = ndi.affine_transform(b["tissue"].astype("f4"), m * step, off, output_shape=(SIDE // step,) * 2, order=1) > 0.5
        other = a["tissue"][::step, ::step]
        return (moved & other).sum() / (moved | other).sum()

    best = max(((overlap((t, y, x)), (t, y, x)) for t in range(-8, 9, 4) for y in range(-16, 17, 8) for x in range(-16, 17, 8)))
    for size in (0.5, 0.25):
        t, y, x = best[1]
        best = max([best] + [(overlap(q), q) for q in ((t + i * 4 * size, y + j * 8 * size, x + k * 8 * size)
                                                       for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1))])
    m, off = transform(*best[1])
    return ndi.affine_transform(b["image"], m, off, order=1), best[0], ratio[::-1]
