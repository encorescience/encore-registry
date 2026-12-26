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
- NUCLEUS_GAP_UM: an assumption. The paper does not say how a Schwann cell nucleus is judged "associated with a
  myelinated axon" (Methods, estimate of total fiber numbers). See the notebook, claim fig5f.
"""
import base64
import functools
import hashlib
import io
import json
import multiprocessing
from concurrent.futures import ProcessPoolExecutor

import fsspec
import imagecodecs
import numpy as np
import openpyxl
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


def windows(s, n_myelinated, n_um, step=0.5):
    """Every axis-parallel rectangle on a `step` um grid inside the ROI's bounds, 8 to 60 um wide and 0.4 to 2.5
    times as high, that holds `n_myelinated` fibers and `n_um` unmyelinated axons within 10%, by centroid. Returns the
    count of each, the percent of area of each (whole contours) and the mean SAE diameters under S1 and S2."""
    lo, hi = s["roi"].min(0), s["roi"].max(0)
    edges = [np.arange(lo[k], hi[k] + step, step) for k in (0, 1)]

    def table(kind, weights=None):
        c = s[kind]["centroid"]
        h = np.histogram2d(c[:, 0], c[:, 1], bins=edges, weights=weights)[0]
        return np.pad(h.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    d = {r: diameters(s, r) for r in SAE}
    tables = [table("fiber"), table("um"), table("fiber", s["fiber"]["area"]), table("um", s["um"]["area"])]
    for r in SAE:
        tables += [table("fiber", d[r]["fiber"]), table("fiber", d[r]["axon"]), table("um", d[r]["um"])]
    nx, ny = len(edges[0]) - 1, len(edges[1]) - 1
    out = []
    for w in range(int(8 / step), min(nx, int(60 / step)) + 1):
        for h in range(max(int(.4 * w), 1), min(ny, int(2.5 * w)) + 1):
            box = [t[w:, h:] - t[:-w, h:] - t[w:, :-h] + t[:-w, :-h] for t in tables]
            ok = (box[0].round() == n_myelinated) & (abs(box[1] - n_um) <= .1 * n_um)
            if ok.any():
                v = [b[ok] for b in box]
                a = w * h * step**2
                out.append(np.c_[np.full(ok.sum(), a), v[0], v[1], 100 * v[2] / a, 100 * v[3] / a,
                                 v[4] / v[0], v[5] / v[0], v[6] / v[1], v[7] / v[0], v[8] / v[0], v[9] / v[1]])
    return np.vstack(out) if out else np.empty((0, 11))


def _bar_and_image(sample):
    im = overview(sample)
    return sample, scale_bar(im), im[::8, ::8], im.shape


def in_parallel(function, samples):
    """Four processes at a time, the runner's CPUs; each holds one sample (under 1 GB)."""
    with ProcessPoolExecutor(4, mp_context=multiprocessing.get_context("spawn")) as pool:
        return list(pool.map(function, samples))
