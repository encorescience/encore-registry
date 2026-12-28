"""Load the synapses of EBRAINS 10.25493/5F04-N97 (FIB/SEM stacks segmented with EspINA) and measure
them as Cano-Astorga, DeFelipe & Alonso-Nanclares (2021, doi:10.1093/cercor/bhab120) describe.

Each stack has an .xls table (one row per synapse, exported by EspINA) and a .seg file, a zip archive
with the voxels of every segmented synapse. Both are streamed into memory; nothing is written to disk.

Where the parameters come from
------------------------------
- Voxel 5 x 5 x 20 nm, image 2048 x 1536 pixels: Methods, Three-Dimensional Electron Microscopy.
- Shrinkage factors 0.90 (volume), 0.93 (area), 0.97 (linear): the claims file's opening comment,
  from the same section.
- Counting frame rule (three exclusion and three acceptance planes): Methods, Direct Counting Method.
  The position of the planes is not in the paper or the files. It is an ASSUMPTION, see `FRAMES`.
- SAS (synaptic apposition surface): the algorithm the paper cites, Morales et al. 2013,
  doi:10.3389/fnana.2013.00020, section "SAS extraction" (distance map, Gaussian smoothing with
  c_s = 0.67, planar template on the oriented bounding box, deformation along the normal by the
  gradient, clipping by the segmentation). The files hold no SAS areas. The grid spacing (10 nm) and
  the step schedule of the deformation are standard numerical choices.
- F, G and K functions: Methods, Spatial Distribution Analysis of Synapses. Kaplan-Meier edge
  correction for F and G and translation correction for K, the choices `envelope` makes in Spatstat
  for F3est, G3est ("km") and K3est ("translation"), are standard choices, as the criterion says.
"""

import base64
import collections
import io
import json
import re
import urllib.parse
import zipfile
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
import scipy.ndimage as ndi
import scipy.stats as st
import xlrd

DATASET, VERSION = "ebrains:5f04-n97", "v1"  # doi:10.25493/5F04-N97
KG_ID = "020ce3e4-64e6-4901-b715-aa82f264fcc6"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
VOXEL = np.array([5.0, 5.0, 20.0])  # nm
IMAGE = np.array([2048 * 5.0, 1536 * 5.0])  # nm, x and y
SHRINK_VOLUME, SHRINK_AREA, SHRINK_LINEAR = 0.90, 0.93, 0.97
AUTOPSY, BIOPSY = ["AB1", "AB2", "AB3"], ["H18", "H38"]

# Margins (nm) between the image borders and the planes of the counting frame, (x and y, z), on each
# side. ASSUMPTION, as the paper does not print them. "A": 520 nm in x and y gives the frame area the
# paper prints for its disectors (60.69 um2, Methods, Disector Method); 200 nm in z then gives the CF
# volumes of Supplementary Table 1 to within a few percent. "B": 500 nm on every side. "C": 300 nm on
# every side, which gives about the same volume as A with another shape.
FRAMES = {"A": (520.0, 200.0), "B": (500.0, 500.0), "C": (300.0, 300.0)}


# ---------------------------------------------------------------- loading
def list_files():
    with fsspec.open(BASE + "?limit=500") as f:
        return json.loads(f.read())["objects"]


def read_file(name):
    with fsspec.open(BASE + "/" + urllib.parse.quote(name)) as f:
        return io.BytesIO(f.read())


def read_table(buffer, stack):
    """All rows of an EspINA .xls export."""
    tables = []
    for sheet in xlrd.open_workbook(file_contents=buffer.getvalue()).sheets():
        rows = [sheet.row_values(i) for i in range(sheet.nrows)]
        tables.append(pd.DataFrame(rows[1:], columns=rows[0]).assign(sheet=sheet.name))
    return pd.concat(tables, ignore_index=True).assign(stack=stack, case=stack.split("-")[0])


def read_segmentations(buffer):
    """Name, category and voxel indices (x, y, z) of every object in a .seg file, the stack bounds and the annotators' notes."""
    archive = zipfile.ZipFile(buffer)
    lines = archive.read("content.dot").decode("utf8", "replace").split("\n")
    nodes = [
        [x.strip() for x in lines[i : i + 4]]
        for i, line in enumerate(lines)
        if re.fullmatch(r"\{[0-9a-f-]{36}\}", line.strip())
    ]
    start = max(i for i, line in enumerate(lines) if line.strip() == "e")
    edges = [m for m in (re.match(r"\s*(\d+) (\d+)\s+\S+", x) for x in lines[start + 1 :]) if m]
    files = collections.defaultdict(list)
    for name in archive.namelist():
        if re.search(r"/\d+_VolumetricData_\d+\.mhd$", name):
            files[name.split("/")[1]].append(name)
    objects = []
    for m in edges:
        a, b = int(m[1]), int(m[2])
        if nodes[a][1] != "box" or nodes[b][1] != "ellipse":
            continue
        parts = []
        for name in files[nodes[a][0]]:
            header = archive.read(name).decode()
            offset = np.array(re.search("Offset = (.*)", header)[1].split(), float)
            dims = np.array(re.search("DimSize = (.*)", header)[1].split(), int)
            block = np.frombuffer(archive.read(name[:-3] + "raw"), np.uint8).reshape(dims[::-1])
            k, j, i = np.nonzero(block)
            parts.append(np.c_[i, j, k] + np.round(offset / VOXEL).astype(int))
        category = re.search("Category=([^;]*)", nodes[b][3])[1].split("/")[-1]
        objects.append((nodes[b][2], category, np.concatenate(parts)))
    notes = {}
    for name in archive.namelist():
        if name.startswith("Extensions/"):
            text = archive.read(name).decode()
            found = re.search(r'Name="Notes">([^<]*)<', text)
            if found:  # a Qt variant: 9 bytes of header, then UTF-16
                owner = re.search('Segmentation Name="([^"]*)"', text)[1]
                notes[owner] = base64.b64decode(found[1])[9:].decode("utf-16-be", "replace").strip()
    channel = next(n[0] for n in nodes if n[1] == "box" and n[2].startswith("ChannelReader"))
    xml = archive.read(f"Filters/{channel}/outputs.xml").decode()
    bounds = [float(x) for x in re.findall(r"-?[\d.]+", re.search('bounds="([^"]*)"', xml)[1])]
    return objects, np.array(bounds).reshape(3, 2), notes


def load(workers=5):
    """(synapses, stacks). One row per synapse of the tables, with its voxels, and one per stack."""
    names = [o["name"] for o in list_files()]
    xls = sorted(n for n in names if n.endswith(".xls"))
    seg = sorted(n for n in names if n.endswith(".seg"))
    with ThreadPoolExecutor(workers) as pool:
        buffers = dict(zip(xls + seg, pool.map(read_file, xls + seg)))
    synapses, stacks = [], []
    for x, s in zip(xls, seg):
        stack = x.split("/")[1]
        assert s.split("/")[1] == stack
        table = read_table(buffers.pop(x), stack)
        objects, bounds, notes = read_segmentations(buffers.pop(s))
        centroid = {tuple(np.round(v.mean(0) * VOXEL, 1)): i for i, (_, _, v) in enumerate(objects)}
        keys = table[["Centroid X", "Centroid Y", "Centroid Z"]].astype(float).round(1)
        index = [centroid[tuple(k)] for k in keys.values]  # a KeyError means that a row has no voxels
        assert len(set(index)) == len(index)
        table["voxels"] = [objects[i][2] for i in index]
        table["seg_category"] = [objects[i][1] for i in index]
        synapses.append(table)
        doubtful = [o for i, o in enumerate(objects) if i not in set(index)]
        stacks.append(
            dict(stack=stack, case=stack.split("-")[0], sections=int(round((bounds[2, 1] - bounds[2, 0]) / 20)),
                 bounds=bounds, notes=notes, segmented=len(objects), not_in_table=len(doubtful),
                 not_in_table_categories=sorted({o[1] for o in doubtful}))
        )
    synapses = pd.concat(synapses, ignore_index=True)
    low = np.array([v.min(0) * VOXEL - VOXEL / 2 for v in synapses.voxels])
    high = np.array([v.max(0) * VOXEL + VOXEL / 2 for v in synapses.voxels])
    for i, a in enumerate("xyz"):
        synapses[a] = synapses[f"Centroid {a.upper()}"].astype(float)
        synapses[a + "0"], synapses[a + "1"] = low[:, i], high[:, i]
    return synapses, pd.DataFrame(stacks).set_index("stack")


# ---------------------------------------------------------------- image position and counting frame
def image_offset(synapses, stacks, stack):
    """Position (nm) of the image in x and y in every section of the registered stack.

    Registration shifts each section, and the files hold no images. EspINA exports the distance d of
    each synapse to each image border. The border surface cannot enter the ball of radius d around any
    voxel of the synapse, so each synapse bounds the border from one side: from above for the left and
    top borders, from below for the right and bottom ones, which lie one image size further. The
    tightest bounds are taken over all synapses, together with the bounds of the stack itself. Returns
    the midpoint, and the gap between the bounds."""
    g = synapses[synapses["stack"] == stack]
    n = stacks.loc[stack, "sections"]
    z = np.arange(n) * 20.0
    offsets, gaps = [], []
    for axis, (near, far) in enumerate([("Left", "Right"), ("Top", "Bottom")]):
        span = stacks.loc[stack, "bounds"][axis]
        upper = np.full(n, span[1] - IMAGE[axis])
        lower = np.full(n, span[0])
        for v, dn, df in zip(g.voxels, g[near + " Distance"], g[far + " Distance"]):
            p = v * VOXEL
            # per section of the synapse, its extreme voxels suffice
            for pick, d, sign in ((np.argmin, dn, 1), (np.argmax, df, -1)):
                q = p[pick(p[:, axis])]
                inside = np.abs(z - q[2]) < d
                reach = np.sqrt(d**2 - (z[inside] - q[2]) ** 2)
                if sign == 1:
                    upper[inside] = np.minimum(upper[inside], q[axis] - reach)
                else:
                    lower[inside] = np.maximum(lower[inside], q[axis] + reach - IMAGE[axis])
        offsets.append((upper + lower) / 2)
        gaps.append(upper - lower)
    return np.array(offsets).T, np.array(gaps).T


def frame_position(synapses, stacks, within_gap=(0, 0)):
    """Lowest and highest coordinate of each synapse within the image, in x, y and z (nm). `within_gap`
    moves the image in x and y from the midpoint (0) to its lower (-1) or upper (1) bound, to show how
    much the uncertainty of its position matters."""
    out = np.zeros((len(synapses), 6))
    for stack in stacks.index:
        offset, gap = image_offset(synapses, stacks, stack)
        offset = offset + gap / 2 * np.array(within_gap)
        for i in np.flatnonzero(synapses["stack"] == stack):
            v = synapses.voxels.iloc[i]
            p = v * VOXEL
            p[:, :2] -= offset[np.clip(v[:, 2], 0, len(offset) - 1)]
            out[i] = np.r_[p.min(0) - VOXEL / 2, p.max(0) + VOXEL / 2]
    return out


def counted(position, sections, frame, exclusion="low"):
    """Direct counting rule. A synapse is counted when it meets the frame and touches no exclusion plane.
    `exclusion` says which three faces exclude, those at the low or the high coordinates; the paper
    does not say, and both are unbiased."""
    margin = np.array([frame[0], frame[0], frame[1]])
    size = np.c_[np.full(len(sections), IMAGE[0]), np.full(len(sections), IMAGE[1]), np.asarray(sections) * 20.0]
    position = position + [0, 0, 10.0, 0, 0, 10.0]  # sections start at z = -10 nm
    low, high = position[:, :3], position[:, 3:]
    if exclusion == "low":
        return ((low > margin) & (low < size - margin)).all(1)
    return ((high < size - margin) & (high > margin)).all(1)


def frame_volume(sections, frame):
    """Volume of the counting frame in um3, not corrected for shrinkage."""
    return np.prod(IMAGE - 2 * frame[0]) * (np.asarray(sections) * 20.0 - 2 * frame[1]) / 1e9


def random_synapses(extents, density, sections, rng, reach=1000.0):
    """Synapses placed uniformly at random (nm, in the coordinates of `frame_position`), to see what the
    counting rules do to a random pattern. `extents` are the lowest and highest coordinates of real
    synapses relative to their centroids, drawn with replacement; `density` is per nm3. The placement
    volume runs `reach` beyond the image, so that synapses cut by a border occur. Overlaps are allowed.
    Returns the centroids and positions."""
    size = np.r_[IMAGE, sections * 20.0]
    n = rng.poisson(density * np.prod(size + 2 * reach))
    centroids = rng.uniform(size=(n, 3)) * (size + 2 * reach) - reach
    shapes = extents[rng.integers(len(extents), size=n)]
    return centroids, np.c_[centroids + shapes[:, :3], centroids + shapes[:, 3:]]


# ---------------------------------------------------------------- size and topology
def sas(voxels, spacing=10.0, cs=0.67, iterations=400):
    """Area (nm2, not corrected) of the synaptic apposition surface, after Morales et al. (2013), and
    the area of its largest hole and the number of separate parts of the segmentation."""
    pad = np.array([12, 12, 4])
    origin = voxels.min(0) - pad
    mask = np.zeros(voxels.max(0) - origin + pad + 1, bool)
    mask[tuple((voxels - origin).T)] = True
    distance = ndi.distance_transform_edt(mask, VOXEL) - ndi.distance_transform_edt(~mask, VOXEL)
    # voxel centres next to the border are half a voxel inside or outside; the zero level is between
    smooth = ndi.gaussian_filter(distance, cs * distance.max() / VOXEL)
    points = (voxels - origin) * VOXEL
    # oriented bounding box from the covariance of the object, as vtkOBBTree computes it
    _, axes = np.linalg.eigh(np.cov(points.T) + np.diag(VOXEL**2 / 12))
    normal, e1, e2 = axes[:, 0], axes[:, 2], axes[:, 1]
    centre = np.argwhere(smooth >= smooth.max() - 1e-6).mean(0) * VOXEL
    a, b = (points - centre) @ e1, (points - centre) @ e2
    u = np.arange(a.min() - 20, a.max() + 20 + spacing, spacing)
    w = np.arange(b.min() - 20, b.max() + 20 + spacing, spacing)
    base = centre + u[:, None, None] * e1 + w[None, :, None] * e2
    slope = np.stack(np.gradient(smooth, *VOXEL)).transpose(1, 2, 3, 0) @ normal
    height = np.zeros(base.shape[:2])

    def sample(volume, h, order=1):
        q = (base + h[..., None] * normal) / VOXEL
        return ndi.map_coordinates(volume, q.transpose(2, 0, 1), order=order, mode="nearest")

    for k in range(iterations):
        move = sample(slope, height) * max(1.0, 5.0 * (1 - k / (iterations / 2)))
        height += move
        if np.abs(move).mean() < 0.01:
            break
    # clip: the parts outside the segmentation are removed, on a grid four times finer
    fine = 4
    uu = (np.arange((len(u) - 1) * fine) + 0.5) / fine
    ww = (np.arange((len(w) - 1) * fine) + 0.5) / fine
    grid = np.meshgrid(uu, ww, indexing="ij")
    hf = ndi.map_coordinates(height, grid, order=1)
    q = centre + (u[0] + grid[0] * spacing)[..., None] * e1 + (w[0] + grid[1] * spacing)[..., None] * e2
    q = (q + hf[..., None] * normal) / VOXEL
    inside = ndi.map_coordinates(mask.astype(np.uint8), q.transpose(2, 0, 1), order=0, mode="constant") > 0
    g0, g1 = np.gradient(hf, spacing / fine)
    cell = np.sqrt(1 + g0**2 + g1**2) * (spacing / fine) ** 2
    outside, count = ndi.label(~inside)
    holes = [0.0]
    if count > 1:
        border = set(np.unique(np.r_[outside[0], outside[-1], outside[:, 0], outside[:, -1]]))
        sizes = np.bincount(outside.ravel(), cell.ravel())
        holes += [sizes[i] for i in range(1, count + 1) if i not in border]
    parts = np.sort(np.bincount(ndi.label(mask, np.ones((3, 3, 3)))[0].ravel())[1:])[::-1]
    second = parts[1] / parts[0] if len(parts) > 1 else 0.0
    return float(cell[inside].sum()), float(max(holes)), len(parts), float(second)


def mid_surface(voxels, spacing=10.0):
    """Check on `sas`: area of the surface midway between the two faces of the segmentation, as a height
    field over its principal plane. It is clipped by the outline of the object seen face on."""
    p = voxels * VOXEL
    _, axes = np.linalg.eigh(np.cov(p.T) + np.diag(VOXEL**2 / 12))
    p = np.concatenate([p + [0, 0, d] for d in (-7.5, -2.5, 2.5, 7.5)])
    q = (p - p.mean(0)) @ axes[:, ::-1]
    i, j = (np.floor((q[:, k] - q[:, k].min()) / spacing).astype(int) + 2 for k in (0, 1))
    shape = (i.max() + 3, j.max() + 3)
    top, bottom = np.full(shape, -1e9), np.full(shape, 1e9)
    np.maximum.at(top, (i, j), q[:, 2])
    np.minimum.at(bottom, (i, j), q[:, 2])
    mask = top > -1e8
    weight = ndi.gaussian_filter(mask.astype(float), 1.0)
    height = ndi.gaussian_filter(np.where(mask, (top + bottom) / 2, 0), 1.0) / np.maximum(weight, 1e-9)
    slopes = []
    for axis in (0, 1):
        ahead, behind = np.roll(mask, -1, axis), np.roll(mask, 1, axis)
        up = np.where(ahead, np.roll(height, -1, axis) - height, 0)
        down = np.where(behind, height - np.roll(height, 1, axis), 0)
        slopes.append((up + down) / np.maximum(ahead.astype(int) + behind, 1) / spacing)
    return float(np.sqrt(1 + slopes[0] ** 2 + slopes[1] ** 2)[mask].sum() * spacing**2)


def measure(voxels):
    return sas(voxels) + (mid_surface(voxels),)


# ---------------------------------------------------------------- statistics
def chi2_2x2(a, b, c, d):
    """P values of a chi-square test on [[a, b], [c, d]], without and with Yates' correction."""
    table = [[a, b], [c, d]]
    if min(np.sum(table, 0)) == 0 or min(np.sum(table, 1)) == 0:
        return np.nan, np.nan
    return tuple(st.chi2_contingency(table, correction=c)[1] for c in (False, True))


def csr_functions(points, box, r, grid):
    """F, G (Kaplan-Meier) and K (translation) of points in a box with a corner at 0."""
    from scipy.spatial import cKDTree

    tree = cKDTree(points)
    volume, n = np.prod(box), len(points)
    border = np.minimum(points, box - points).min(1)
    nearest = tree.query(points, k=2)[0][:, 1]
    to_point = tree.query(grid)[0]
    grid_border = np.minimum(grid, box - grid).min(1)

    def km(d, c):
        time, seen = np.minimum(d, c), d <= c
        bins = np.r_[r, np.inf]
        events = np.histogram(time[seen], bins)[0]
        leaving = np.histogram(time, bins)[0]
        at_risk = len(time) - np.r_[0, np.cumsum(leaving)[:-1]]
        hazard = np.where(at_risk > 0, events / np.maximum(at_risk, 1), 0)
        return np.r_[0, 1 - np.cumprod(1 - hazard)[:-1]]

    pairs = tree.query_pairs(r[-1], output_type="ndarray")
    delta = np.abs(points[pairs[:, 0]] - points[pairs[:, 1]])
    weight = 2 / np.prod(box - delta, axis=1)
    lengths = np.sqrt((delta**2).sum(1))
    sums = np.histogram(lengths, np.r_[r, np.inf], weights=weight)[0]
    k = np.r_[0, np.cumsum(sums)[:-1]] * volume**2 / (n * (n - 1))
    return km(to_point, grid_border), km(nearest, border), k


R = np.linspace(0, 2000, 101)  # nm, the axis of Supplementary Figure 4


def csr_test(job):
    """Pointwise envelopes of F, G and K from 99 uniform patterns of as many points in the same box
    (Supplementary Figure 4 legend). Returns, for each function, where the data lie above and below,
    and the share of the 99 patterns that would themselves leave the envelope of the other 98, without
    and with the dead space of G (distances below `dead`) ignored."""
    points, box, dead, seed = job
    rng = np.random.default_rng(seed)
    axes = [(np.arange(n) + 0.5) / n * b for n, b in zip((30, 24, 18), box)]
    grid = np.stack(np.meshgrid(*axes, indexing="ij"), -1).reshape(-1, 3)
    data = np.array(csr_functions(points, box, R, grid))
    sims = np.array([csr_functions(rng.uniform(size=points.shape) * box, box, R, grid) for _ in range(99)])
    eps = 1e-12
    above, below = data > sims.max(0) + eps, data < sims.min(0) - eps
    order = np.sort(sims, axis=0)
    high = np.where(sims == order[-1], order[-2], order[-1])
    low = np.where(sims == order[0], order[1], order[0])
    out_high, out_low = sims > high + eps, sims < low - eps
    keep = np.ones((3, len(R)), bool)
    keep[1] = R >= dead
    strict = (out_high | out_low).any((1, 2)).mean()
    lenient = (out_high | (out_low & keep)).any((1, 2)).mean()
    # A calibrated variant, not in the paper: the largest standardized deviation over all distances, for
    # each function, ranked among the 99 patterns, with a Bonferroni factor for the three functions.
    curves = np.concatenate([data[None], sims])
    sd = curves.std(0)
    deviation = np.where(sd > 1e-9 * curves.max((0, 2))[:, None], np.abs(curves - curves.mean(0)) / np.maximum(sd, 1e-300), 0)
    largest = deviation.max(2)
    p = min(1.0, 3 * (largest >= largest[0] - eps).mean(0).min())
    return dict(p_global=p, envelope=(sims.min(0), sims.max(0)), above=above, below=below, strict=not (above | below).any(),
                lenient=not (above | (below & keep)).any(), null_strict=strict, null_lenient=lenient)
