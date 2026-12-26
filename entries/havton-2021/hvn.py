"""Load the contours and micrographs of SPARC dataset 225 (version 1) and measure them.

Where each choice comes from:
- Diameter: the "shape-adjusted ellipse (SAE) correction approach, using cross-sectional area and perimeter
  measurement data to calculate the minor diameter of an ellipse" (Methods, data segmentation). The formula is
  open; `sae_exact` and `sae_approx` are readings S1 and S2 of the claims file. A contour whose perimeter is below
  that of the circle of its area takes the circle's diameter (standard choice of the claims file).
- Area, perimeter, centroid: of the closed polygon through the deposited points (standard choice).
- Pairing: "using the centroids for both structures to facilitate the paired linkage" (Methods, data segmentation).
  One-to-one, least total distance (standard choice; every pair is also the nearest neighbour).
- ROI: the contour named "Fascicle". Its area and its corners show that it is the rectangular region of interest of
  the Methods (estimate of total fiber numbers), except in 008-3, where it is an irregular outline.
- Exact p: the opening comment of the claims file (exact Kruskal-Wallis for two groups is the exact two-sided
  Mann-Whitney test).
- ASSOCIATED, DOUBTFUL: judgements by eye, as the criterion of fig5f asks ("a nucleus whose cell forms a myelin sheath
  is left out, judged on the image"). The files have no such label. How they were made is in the notebook, claim fig5f.
- NUCLEUS_GAP_UM: a distance rule run as a variant of those judgements. The value is an assumption.
"""
import base64
import functools
import hashlib
import io
import json
import multiprocessing
import re
import struct
from concurrent.futures import ProcessPoolExecutor

import fsspec
import imagecodecs
import numpy as np
import openpyxl
import shapely
import tifffile
from lxml import etree
from scipy import stats
from scipy.optimize import linear_sum_assignment
from scipy.special import ellipe
from shapely.geometry import Polygon
from shapely.strtree import STRtree

DATASET = "sparc:225/1"  # doi:10.26275/rt8g-gu2v
BASE = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/225/"
MANIFEST_VERSION = "ANMTNLJIC7RXlkamMx4KSgr_dbpiV8Qf"
NS = "{http://www.mbfbioscience.com}"
KINDS = {"Fiber": "fiber", "Axon": "axon", "Unmyelinated axon": "um", "Schwann cell nucleus": "nucleus"}
NUCLEUS_GAP_UM = 0.2

# Schwann cell nuclei judged on the image, by their order in the contour file. ASSOCIATED: the nucleus lies in the
# cytoplasm of a cell that forms a myelin sheath, clearly ("yes") or more likely than not ("probable"). DOUBTFUL: the
# image does not decide, and the nucleus is counted as not associated. All other nuclei were judged not associated.
ASSOCIATED = {
    "013-1": {"yes": [1, 2, 5, 6, 7, 8, 12, 13, 15, 16, 17, 18, 19, 20, 24, 25, 34], "probable": [4]},
    "021-1": {"yes": [7, 12, 14], "probable": []},
    "018-2": {"yes": [5, 10, 13, 33, 51, 55], "probable": [19, 47]},
    "022-2": {"yes": [3, 12, 13, 14, 17, 20, 23, 26, 35, 36, 39, 42, 46], "probable": [15, 44]},
    "025-1": {"yes": [0, 4, 8, 10, 17], "probable": []},
    "025-2": {"yes": [2, 4, 11, 26, 27, 31, 42], "probable": [9, 17, 23, 32, 37]},
    "027-2": {"yes": [0, 3, 4, 17], "probable": [1, 6, 15]},
    "008-3": {"yes": [12, 33, 43, 63, 88, 100, 106], "probable": [15]},
    "013-3": {"yes": [28], "probable": []},
    "026-4": {"yes": [0, 2, 4, 12, 39, 47], "probable": []},
    "011-3": {"yes": [2, 9, 10, 18, 37], "probable": []},
    "012-4": {"yes": [24, 40, 53], "probable": []},
}
DOUBTFUL = {"021-1": [19], "018-2": [0, 21, 26, 30, 52, 54, 57], "022-2": [27], "025-2": [13, 33], "027-2": [12],
            "008-3": [80, 92, 105], "012-4": [46, 61]}

# Table 1 of the paper, used only as reference values: sex, age, site, myelinated, unmyelinated, UM:M, UM:nuclei.
TABLE1 = {
    "013-1": ("Male", 47, "Left Cervical", 13405, 28880, 2.2, 17.8),
    "021-1": ("Male", 49, "Left Cervical", 8850, 86536, 9.8, 32.4),
    "018-2": ("Female", 47, "Right Cervical", 20832, 152352, 7.3, 19.2),
    "022-2": ("Female", 50, "Right Cervical", 31320, 94406, 3.0, 13.7),
    "025-1": ("Female", 49, "Left Cervical", 16499, 35910, 2.2, 18.5),
    "025-2": ("Female", 49, "Right Cervical", 22172, 114361, 5.2, 25.3),
    "027-2": ("Female", 45, "Right Cervical", 25309, 133052, 5.3, 28.3),
    "008-3": ("Male", 45, "Anterior abdominal", 1676, 43388, 25.9, 17.7),
    "013-3": ("Male", 47, "Anterior abdominal", 806, 51747, 64.2, 19.4),
    "026-4": ("Male", 52, "Posterior abdominal", 2739, 78811, 28.8, 21.3),
    "011-3": ("Female", 37, "Anterior abdominal", 2967, 78356, 26.4, 26.4),
    "012-4": ("Female", 63, "Posterior abdominal", 6813, 147001, 21.6, 18.3),
}
CERVICAL = list(TABLE1)[:7]
ABDOMINAL = list(TABLE1)[7:]


@functools.cache
def manifest():
    with fsspec.open(f"{BASE}manifest.json?versionId={MANIFEST_VERSION}") as f:
        return {x["path"]: x for x in json.load(f)["files"]}


def url(path):
    return f"{BASE}{path}?versionId={manifest()[path]['s3VersionId']}"


def read(path):
    """A whole file of the pinned version in memory, checked against the manifest's SHA-256."""
    with fsspec.open(url(path), block_size=2**20) as f:
        data = f.read()
    assert base64.b64encode(hashlib.sha256(data).digest()).decode() == manifest()[path]["sha256"], path
    return data


def sheet(name):
    rows = list(openpyxl.load_workbook(io.BytesIO(read(f"files/{name}.xlsx"))).active.iter_rows(values_only=True))
    keep = [i for i, h in enumerate(rows[0]) if h]
    return [{rows[0][i]: r[i] for i in keep} for r in rows[1:] if r[0]]


def file_of(sample, folder, ext):
    return f"files/{folder}/sub-VNS-{sample[:3]}/sam-{sample}/{sample}.{ext}"


def _area(xy):
    x, y = (xy - xy.mean(0)).T
    return abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))) / 2


def _perimeter(xy):
    return np.hypot(*(xy - np.roll(xy, 1, 0)).T).sum()


def _centroid(xy):
    m = xy.mean(0)
    x, y = (xy - m).T
    x1, y1 = np.roll(x, -1), np.roll(y, -1)
    c = x * y1 - x1 * y
    return np.array([((x + x1) * c).sum(), ((y + y1) * c).sum()]) / (3 * c.sum()) + m


def load(sample):
    data = read(file_of(sample, "primary", "xml"))
    try:
        root, repaired = etree.fromstring(data, etree.XMLParser(huge_tree=True)), False
    except etree.XMLSyntaxError:  # 025-2.xml opens its root element with "<<mbf"
        root, repaired = etree.fromstring(data.replace(b"<<mbf", b"<mbf", 1), etree.XMLParser(huge_tree=True)), True
    image = root.find(f"{NS}images/{NS}image")
    s = {"sample": sample, "repaired": repaired,
         "scale": float(image.find(f"{NS}scale").get("x")),
         "origin": tuple(float(image.find(f"{NS}coord").get(k)) for k in "xy"),
         "subject": dict(root.find(f"{NS}sparcdata/{NS}subject").attrib), "names": {}}
    poly = {}
    for c in root.findall(f"{NS}contour"):
        xy = np.array([[float(p.get("x")), float(p.get("y"))] for p in c.findall(f"{NS}point")])
        poly.setdefault(c.get("name"), []).append(xy)
        s["names"][c.get("name")] = s["names"].get(c.get("name"), 0) + 1
    (s["roi"],) = poly["Fascicle"]
    s["roi_area"] = _area(s["roi"])
    for name, key in KINDS.items():
        s[key] = {"xy": poly[name], "area": np.array([_area(p) for p in poly[name]]),
                  "perimeter": np.array([_perimeter(p) for p in poly[name]]),
                  "centroid": np.array([_centroid(p) for p in poly[name]])}
    d = np.hypot(*(s["fiber"]["centroid"][:, None] - s["axon"]["centroid"][None]).transpose(2, 0, 1))
    i, j = linear_sum_assignment(d)
    s["axon_of"] = j[np.argsort(i)]
    s["pair_distance"] = d[i, j]
    s["pair_is_nearest"] = bool((d.argmin(1)[i] == j).all())
    fibers = [Polygon(p).buffer(0) for p in s["fiber"]["xy"]]
    tree = STRtree(fibers)
    s["nucleus_gap"] = np.array([(n := Polygon(p).buffer(0)).distance(fibers[tree.nearest(n)])
                                 for p in s["nucleus"]["xy"]])
    return s


_R = np.linspace(1e-3, 1, 20001)  # axis ratio b/a
_Q = (4 * ellipe(1 - _R**2)) ** 2 / (4 * np.pi**2 * _R)  # P^2 / (4 pi A) of that ellipse


def sae_exact(area, perimeter):
    """S1: minor diameter of the ellipse with this area and exact perimeter."""
    q = np.maximum(perimeter**2 / (4 * np.pi * area), 1)
    return 2 * np.sqrt(area / np.pi * np.interp(q, _Q[::-1], _R[::-1]))


def sae_approx(area, perimeter):
    """S2: the same with P = 2 pi sqrt((a^2 + b^2) / 2)."""
    two_ab = 2 * area / np.pi
    s = np.maximum(perimeter**2 / (2 * np.pi**2), two_ab)
    return np.sqrt(s + two_ab) - np.sqrt(s - two_ab)


SAE = {"S1": sae_exact, "S2": sae_approx}


def circle(area):
    return np.sqrt(4 * area / np.pi)


def diameters(s, reading):
    f = SAE[reading]
    a = s["axon_of"]
    return {"fiber": f(s["fiber"]["area"], s["fiber"]["perimeter"]),
            "axon": f(s["axon"]["area"], s["axon"]["perimeter"])[a],
            "um": f(s["um"]["area"], s["um"]["perimeter"])}


def compare(cervical, abdominal):
    """Mean, SE and SD per site, exact and chi-square p."""
    out = {}
    for k, v in (("cervical", cervical), ("abdominal", abdominal)):
        v = np.asarray(v, float)
        out[k] = (v.mean(), v.std(ddof=1) / np.sqrt(len(v)), v.std(ddof=1))
    out["p_exact"] = stats.mannwhitneyu(cervical, abdominal, method="exact").pvalue
    out["p_chi2"] = stats.kruskal(cervical, abdominal).pvalue
    return out


def show(label, c):
    print(f"{label}: cervical {c['cervical'][0]:.3f} (SE {c['cervical'][1]:.3f}, SD {c['cervical'][2]:.3f}), "
          f"abdominal {c['abdominal'][0]:.3f} (SE {c['abdominal'][1]:.3f}, SD {c['abdominal'][2]:.3f}), "
          f"exact p = {c['p_exact']:.4f}, chi-square p = {c['p_chi2']:.4f}")


def overview(sample):
    """The whole micrograph from the 20:1 compressed JPEG 2000 copy, one gray channel."""
    im = imagecodecs.jpeg2k_decode(read(file_of(sample, "derivative", "jp2")))
    return im[..., 0] if im.ndim == 3 else im


def crop(sample, top, left, height, width):
    """A window at full resolution from the lossless OME-TIFF, reading only the rows it covers."""
    with fsspec.open(url(file_of(sample, "derivative", "tif")), block_size=2**20) as f:
        page = tifffile.TiffFile(f).pages[0]
        assert page.compression == 1 and page.dtype == np.uint8
        w, rps, rows = page.shape[1], page.rowsperstrip, []
        for strip in range(top // rps, (top + height - 1) // rps + 1):
            a, b = max(top, strip * rps), min(top + height, (strip + 1) * rps)
            f.seek(page.dataoffsets[strip] + (a - strip * rps) * w * 3)
            rows.append(np.frombuffer(f.read((b - a) * w * 3), np.uint8).reshape(b - a, w, 3)[:, left:left + width, 0])
    return np.vstack(rows)


def to_pixels(s, xy):
    return np.c_[(xy[:, 0] - s["origin"][0]) / s["scale"], (s["origin"][1] - xy[:, 1]) / s["scale"]]


def scale_bar(image):
    """Length in pixels of the burned-in 10 um bar: the longest run whose two ends line up over 15 rows or more."""
    h, w = image.shape
    best = 0
    for mask in (image[int(h * .8):] < 22, image[int(h * .8):] > 235):
        runs = {}
        for row in mask[::3]:
            e = np.flatnonzero(np.diff(np.r_[0, row.astype(np.int8), 0]))
            for a, b in zip(e[::2], e[1::2]):
                if 1000 < b - a < 1300:
                    runs[a, b] = runs.get((a, b), 0) + 1
        for (a, b), n in runs.items():
            if n >= 5:
                best = max(best, b - a)
    return int(best)


WINDOW_COLUMNS = ["area", "myelinated", "unmyelinated", "myelinated %", "unmyelinated %"] + [
    f"{q} {r}" for r in ("S1", "S2") for q in ("fiber", "axon", "myelin", "G", "UM")]


def windows(s, n_myelinated, n_um, cut, step=0.5, least=5):
    """Every axis-parallel rectangle on a `step` um grid inside the ROI's bounds, `least` to 60 um wide and 0.4 to 2.5
    times as high, that holds `n_myelinated` fibers and `n_um` unmyelinated axons within 10%, as WINDOW_COLUMNS.
    `cut` is the claims file's reading for contours at the edge. "whole": a contour counts, with its whole area, where
    its centroid is inside. "clipped": every contour whose bounding box meets the window counts, with the part of its
    area that is inside. Sizes are the means over the contours counted."""
    lo, hi = s["roi"].min(0), s["roi"].max(0)
    edges = [np.arange(lo[k], hi[k] + step, step) for k in (0, 1)]
    shape = np.array([len(e) - 1 for e in edges])
    cumulate = lambda t: np.pad(t.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    cell_of = lambda xy: np.clip(((xy - lo) // step).astype(int), 0, shape - 1)

    def total(kind, weights):
        """Four tables whose combination over a window sums the weights of the contours counted in it."""
        if cut == "whole":
            first = last = cell_of(s[kind]["centroid"])
        else:
            first = cell_of(np.array([p.min(0) for p in s[kind]["xy"]]))
            last = cell_of(np.array([p.max(0) for p in s[kind]["xy"]]))
        out = []
        for a, b in ((first, first), (last, first), (first, last), (last, last)):
            t = np.zeros(shape)
            np.add.at(t, (a[:, 0], b[:, 1]), weights)
            out.append(cumulate(t))
        return out

    def area(kind):
        if cut == "whole":
            return total(kind, s[kind]["area"])
        t = np.zeros(shape)
        for p in s[kind]["xy"]:
            (i0, j0), (i1, j1) = cell_of(p.min(0)), cell_of(p.max(0))
            i, j = np.meshgrid(np.arange(i0, i1 + 1), np.arange(j0, j1 + 1), indexing="ij")
            x, y = edges[0][i], edges[1][j]
            t[i, j] += shapely.area(shapely.intersection(Polygon(p).buffer(0), shapely.box(x, y, x + step, y + step)))
        return [cumulate(t)] * 4

    ones = {k: np.ones(len(s[k]["area"])) for k in ("fiber", "um")}
    tables = [total("fiber", ones["fiber"]), total("um", ones["um"]), area("fiber"), area("um")]
    for r in SAE:
        d = diameters(s, r)
        f, a = d["fiber"], d["axon"]
        tables += [total("fiber", f), total("fiber", a), total("fiber", (f - a) / 2), total("fiber", a / f),
                   total("um", d["um"])]
    out = []
    for w in range(int(least / step), min(shape[0], int(60 / step)) + 1):
        for h in range(max(int(.4 * w), 1), min(shape[1], int(2.5 * w)) + 1):
            box = lambda t: t[0][w:, h:] - t[1][:-w, h:] - t[2][w:, :-h] + t[3][:-w, :-h]
            m, u = box(tables[0]), box(tables[1])
            ok = (m.round() == n_myelinated) & (abs(u - n_um) <= .1 * n_um)
            if ok.any():
                v, a = [box(t)[ok] for t in tables], w * h * step**2
                out.append(np.c_[(np.full(ok.sum(), a), v[0], v[1], 100 * v[2] / a, 100 * v[3] / a,
                                  *(v[i] / (v[1] if i in (8, 13) else v[0]) for i in range(4, 14)))])
    return np.vstack(out) if out else np.empty((0, len(WINDOW_COLUMNS)))


def recorded_scale(sample):
    """What the primary TIFF records about its scale and history: its resolution tag, software and description, the
    pixel width in its XMP block, and the measurement scale Photoshop stored (name, pixels, length, unit)."""
    with fsspec.open(url(file_of(sample, "primary", "tif")), block_size=2**18) as f:
        tags = {t.name: t.value for t in tifffile.TiffFile(f).pages[0].tags.values()
                if t.name in ("XMP", "ImageDescription", "XResolution", "Software", "ImageResources")}
    xmp, res = bytes(tags.get("XMP", b"")).decode("utf8", "replace"), bytes(tags.get("ImageResources", b""))
    x = tags["XResolution"]
    out = {"sample": sample, "dpi": x[0] / x[1], "software": tags.get("Software"), "description": tags.get("ImageDescription")}
    for name in ("PixelWidth", "OrigPixelWidth"):
        m = re.search(f"<xmp:{name}>([^<]*)", xmp)
        out[f"XMP {name}"] = m and float(m.group(1))
    m = re.search(rb"Nm  TEXT(.{4})(.*?)\0\0\0\0\0\x0bpixelLengthlong(.{4}).*?logicalLengthdoub(.{8}).*?logicalUnitsTEXT.{4}(.*?)\0\0", res, re.S)
    text = lambda b: b.replace(b"\0", b"").decode()
    out["Photoshop scale"] = m and (f"'{text(m.group(2))}': {struct.unpack('>i', m.group(3))[0]} px = "
                                    f"{struct.unpack('>d', m.group(4))[0]:g} {text(m.group(5))}")
    return out


def _bar_and_image(sample):
    im = overview(sample)
    return sample, scale_bar(im), im[::8, ::8], im.shape


def in_parallel(function, samples):
    """Four processes at a time, the runner's CPUs; each holds one sample (under 1 GB)."""
    with ProcessPoolExecutor(4, mp_context=multiprocessing.get_context("spawn")) as pool:
        return list(pool.map(function, samples))
