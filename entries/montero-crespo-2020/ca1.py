"""Load the synapses of EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5 (human hippocampal CA1, FIB/SEM) and
test them as Montero-Crespo et al. (2020) do. Both datasets are read in version v1, the only published
one (ebrains:6hre-f2y/v1 and ebrains:nrfb-7n5/v1).

Where the parameters come from. "Claims" is claims/montero-crespo-2020.yaml, whose header cites the paper.

- AREA, LINEAR, ZFAC: shrinkage factors 0.933, 0.966 and 0.901 (Methods, FIB/SEM technology; claims, C).
- P_SUBJECT 0.05, P_SYNAPSE 0.001: Methods, Statistical analysis (claims, U).
- PRINTED, PRINTED_AREA: rows of Supplementary files 1P to 1T, for comparison and for reading (b) of the volume.
- Shape and target names: the Spanish tags of the files, read as the paper's categories (Methods,
  Classification of synapses): macular, herradura (horseshoe-shaped), perforada (perforated), fragmentada
  (fragmented); head and neck (spine), "shaft espinoso" (spiny shaft), shaft (aspiny shaft). That a plain
  "shaft" is an aspiny one is checked against Supplementary file 1B in the notebook.
- The F, G and K functions: spatstat's defaults for three dimensions, reimplemented here (see `fgk`). The paper
  names spatstat and gives no settings (Methods, Morphological and spatial measurements).
- The counting frame of the stratum radiatum stacks, which the files lack: an assumption, made in the notebook.
  The paper says only that an unbiased counting frame was used (Results, Synaptic density, paragraph 1).
"""
import base64
import io
import re
import struct
import time
import warnings
import zipfile
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
import requests
from scipy import stats
from scipy.spatial import cKDTree

warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=DeprecationWarning)
warnings.filterwarnings("ignore", message=".*xlrd.*")

PROXY = "https://data-proxy.ebrains.eu/api/v1/public/datasets/"
D1 = PROXY + "4cbea39a-abf0-4838-920b-63bf217ace57"  # EBRAINS:6HRE-F2Y v1
D2 = PROXY + "99faade4-eb61-4007-8ed1-14a5a9392463"  # EBRAINS:NRFB-7N5 v1
AREA, LINEAR, ZFAC = 0.933, 0.966, 0.901
P_SUBJECT, P_SYNAPSE = 0.05, 0.001
LAYERS = ["SO", "dSP", "sSP", "SR", "SLM"]
FULL = ["SO", "dSP", "SLM"]  # the layers held for all five cases
CASES = ["AB1", "AB2", "AB3", "AB4", "M17"]
SHAPES = ["macular", "horseshoe", "perforated", "fragmented"]
FOLDER = {"CA1_SO": "SO", "CA1_dSP": "dSP", "CA1_LM": "SLM", "PyrSup": "sSP", "Rad": "SR"}
SHAPE_TAGS = {"macular": "macular", "herradura": "horseshoe", "perforada": "perforated",
              "fragmentada": "fragmented", "fargmentada": "fragmented"}
TARGET_TAGS = {"head": "head", "neck": "neck", "shaft espinoso": "spiny", "shaft": "aspiny"}

# Supplementary files 1P (SO), 1Q (dSP), 1R (sSP), 1S (SR), 1T (SLM): No. AS, No. SS, counting frame
# volume (cubic micrometres, corrected), density of AS+SS (mean, SD), distance to nearest synapse (nm).
_P = {
    "SO": [(399, 20, 1085, .39, .04, 798.45), (961, 48, 1281, .78, .17, 647.61), (446, 40, 1126, .43, .10, 732.96),
           (346, 15, 1308, .28, .07, 802.36), (496, 43, 1422, .38, .04, 732.66)],
    "dSP": [(528, 45, 1181, .48, .06, 722.14), (1168, 103, 1241, 1.05, .41, 586.62), (694, 39, 1061, .69, .01, 646.90),
            (708, 46, 1281, .58, .05, 704.29), (751, 48, 1239, .65, .26, 689.09)],
    "sSP": [(1063, 31, 1008, 1.09, .08, 589.48), (1242, 43, 1125, 1.14, .23, 571.68), (1180, 30, 1114, 1.09, .13, 579.05),
            (697, 49, 1054, .71, .10, 665.82), (1001, 43, 1100, .94, .08, 613.96)],
    "SR": [(647, 25, 1310, .52, .03, 694.96), (897, 24, 1075, .85, .09, 600.94), (1048, 39, 1176, .91, .16, 587.65),
           (572, 42, 1085, .57, .12, 724.52), (672, 42, 1362, .53, .05, 701.98)],
    "SLM": [(455, 43, 1141, .44, .05, 696.49), (533, 40, 1127, .51, .04, 715.96), (702, 70, 1278, .61, .15, 651.23),
            (429, 70, 1035, .45, .07, 695.65), (503, 93, 1109, .58, .04, 688.92)],
}
PRINTED = pd.DataFrame([(l, c, *r) for l, v in _P.items() for c, r in zip(CASES, v)],
                       columns=["layer", "case", "AS", "SS", "volume", "density", "density_sd", "distance"]
                       ).set_index(["layer", "case"])

# Mean SAS area (square nm, corrected) of AS and of SS per case, Supplementary files 1P to 1T, for comparison only.
_A = {
    "SO": [(93342.82, 70229.23), (73718.73, 61411.26), (94969.69, 139459.24), (107520.65, 88163.18), (84635.58, 68925.38)],
    "dSP": [(92722.75, 67643.28), (81061.60, 72582.05), (97161.24, 91389.02), (101859.21, 69230.11), (94678.63, 77574.95)],
    "sSP": [(70955.73, 42279.64), (78494.59, 44082.07), (81458.42, 73446.84), (120382.77, 76579.79), (103428.73, 64714.08)],
    "SR": [(76444.31, 52100.88), (72546.21, 41303.20), (72385.57, 53992.48), (105184.59, 64738.80), (100176.82, 86398.68)],
    "SLM": [(88303.06, 47017.73), (98697.11, 72916.74), (76680.19, 61925.95), (112152.43, 53253.73), (89394.31, 59848.75)],
}
PRINTED_AREA = pd.DataFrame([(l, c, *r) for l, v in _A.items() for c, r in zip(CASES, v)],
                            columns=["layer", "case", "AS", "SS"]).set_index(["layer", "case"])


# ---- reading -------------------------------------------------------------------------------------------
def listing(base):
    """Names of the non-empty files of a dataset version, from the data proxy."""
    for attempt in range(6):
        answer = requests.get(base + "?limit=1000", timeout=120).json()
        if "objects" in answer:
            return [o["name"] for o in answer["objects"] if o["bytes"]]
        time.sleep(5 * (attempt + 1))
    raise OSError(f"no file list from {base}: {answer}")


def read(base, name):
    """One file, streamed into memory (four tries)."""
    for attempt in range(4):
        try:
            with fsspec.open(base + "/" + name.replace(" ", "%20").replace("+", "%2B")) as f:
                return f.read()
        except Exception as error:  # noqa: BLE001 (network)
            last = error
            time.sleep(3 * (attempt + 1))
    raise last


def key(name):
    """(layer, case, stack) from a file's path."""
    p = name.split("/")
    if p[0].startswith("CA1"):
        return FOLDER[p[0]], p[1], p[2][-2:]
    return FOLDER[p[1]], p[0], "S" + re.search(r"Stack(\d)", p[2]).group(1)


def _sheet(d):
    d = d.set_axis([str(c) for c in d.iloc[0]], axis=1).iloc[1:].reset_index(drop=True)
    d = d.rename(columns={c: "CF" for c in d.columns if c.startswith("Inc.")})
    return d[d["Name"].notna()]


def _numbers(d, names):
    return pd.DataFrame({n: pd.to_numeric(d[n], errors="coerce") if n in d else np.nan for n in names})


def _qvariant(s):
    """A value EspINA stores as a base64 Qt variant: type 6 is a double, type 2 an integer, type 10 a text (the tags)."""
    raw = base64.b64decode(s)
    kind = struct.unpack(">I", raw[:4])[0]
    if kind == 10:
        return raw[9:].decode("utf-16-be", "replace")
    return struct.unpack(">d", raw[5:13])[0] if kind == 6 else struct.unpack(">i", raw[5:9])[0] if kind == 2 else np.nan


def read_seg(base, name):
    """The measures EspINA keeps for every segmentation in a .seg file (a zip archive), and its counting frames.

    The name and category are the current ones, from content.dot, by the segmentation's identifier."""
    z = zipfile.ZipFile(io.BytesIO(read(base, name)))
    dot = z.read("content.dot").decode("utf8", "replace")
    alias = {i: (c, a) for i, c, a in re.findall(
        r"\{([0-9a-f-]{36})\}\nellipse\n[^\n]*\nNumber=\d+;Users=[^;]*;Category=([^;]*);Alias=([^;]*);", dot)}
    rows, frames = [], []
    for member in z.namelist():
        if not member.startswith("Extensions/{"):
            continue
        text = z.read(member).decode("utf8", "replace")
        if "<Channel" in text:
            frames += re.findall(r'CountingFrame".*?<State>(.*?)</State>', text, re.S)
            continue
        ident = member[len("Extensions/{"):-len("}.xml")]
        row = {k: _qvariant(v) for k, v in re.findall(r'<Info Name="(.*?)">(.*?)</Info>', text)}
        row["category"], row["Name"] = alias.get(ident, (None, None))
        rows.append(row)
    return pd.DataFrame(rows), frames


def read_segs(base, names, workers=4):
    """Several .seg files, at most `workers` (each under 90 MB) in memory at once."""
    with ThreadPoolExecutor(workers) as pool:
        return dict(zip(names, pool.map(lambda n: read_seg(base, n), names)))


def read_books(workers=12):
    """Every spreadsheet of the two datasets: {file name: {sheet: table}}."""
    names = [(b, n) for b in (D1, D2) for n in listing(b) if n.endswith((".xls", ".xlsx")) and "metadata" not in n]
    with ThreadPoolExecutor(workers) as pool:
        raw = list(pool.map(lambda t: read(*t), names))
    out = {}
    for (b, n), r in zip(names, raw):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            out[n] = pd.read_excel(io.BytesIO(r), sheet_name=None, header=None)
    return out


def frame_volumes(workers=12):
    """Volumes printed in the .txt files of NRFB-7N5, in cubic micrometres, for each stack and counting frame."""
    names = [n for n in listing(D2) if n.endswith(".txt")]
    with ThreadPoolExecutor(workers) as pool:
        texts = list(pool.map(lambda n: read(D2, n).decode("latin1"), names))
    rows = []
    for n, t in zip(names, texts):
        v = [float(x) * 1e-9 for x in re.findall(r"([\d.]+) nm\S*\s*$", t.split("Margins")[0], re.M)]
        m = re.findall(r"(Left|Top|Right|Bottom|Front|Back) ([\d.]+) nm", t)
        rows.append(dict(zip(["layer", "case", "stk"], key(n)), kind=re.search(r"Type: (\w+)", t).group(1),
                         named=re.search(r"Stack: (\S+)", t).group(1), spatial=n.endswith("-Spatial.txt"),
                         total=v[0], inside=v[1], **{k.lower(): float(x) for k, x in m}))
    return pd.DataFrame(rows)


# ---- one row per synapse -------------------------------------------------------------------------------
def parse_tags(tag):
    parts = [t.strip() for t in str(tag).split(";")] if isinstance(tag, str) else []
    shape = [SHAPE_TAGS[t] for t in parts if t in SHAPE_TAGS]
    target = [TARGET_TAGS[t] for t in parts if t in TARGET_TAGS]
    return shape[0] if len(shape) == 1 else None, target[0] if len(target) == 1 else None


DISTANCES = ["Left Distance", "Right Distance", "Top Distance", "Bottom Distance", "Front Distance", "Back Distance"]


def edge_distances(table):
    """Distances of each synapse to the six faces of its stack, from a spreadsheet's sheets or a .seg table."""
    return _numbers(table, DISTANCES).set_axis(["left", "right", "top", "bottom", "front", "back"], axis=1)


def _number(names):
    return pd.to_numeric(names.astype(str).str.extract(r"(\d+)")[0], errors="coerce")


def _from_books(book, spatial):
    """Synapses of one stack from its spreadsheet, and SAS centroids from its -Spatial one where there is one."""
    syn = pd.concat([_sheet(d) for k, d in book.items() if k != "SAS" and len(d) > 1], ignore_index=True)
    syn = syn[syn["Name"].str.match(r"(Asym|Sym)")].reset_index(drop=True)
    t = pd.DataFrame({"number": _number(syn["Name"]), "type": np.where(syn["Name"].str.startswith("Asym"), "AS", "SS"),
                      "tags": syn["Tags"] if "Tags" in syn else None})
    n = _numbers(syn, ["CF", "Touch Edge", "Physical Size", "Surface Area", "Centroid X", "Centroid Y", "Centroid Z"])
    t = pd.concat([t, n.set_axis(["cf", "edge", "junction_volume", "junction_surface", "x", "y", "z"], axis=1)], axis=1)
    if DISTANCES[0] in syn:
        t = t.join(edge_distances(syn))
    if "SAS" in book:
        s = _sheet(book["SAS"])
        m = _numbers(s, ["Area", "Perimeter", "Area Ratio"]).set_axis(["area_raw", "perimeter_raw", "curvature"], axis=1)
        m["number"], m["sas_label"] = _number(s["Name"]), s["Synapse"].str[:4]
        t = t.merge(m.drop_duplicates("number"), on="number", how="left")
    if spatial is not None:
        c = _sheet(spatial["SAS"])
        c = _numbers(c, ["Centroid X", "Centroid Y", "Centroid Z", "CF"]).set_axis(["x", "y", "z", "cf_spatial"], axis=1
                                                                                  ).assign(number=_number(c["Name"]))
        t = t.drop(columns=["x", "y", "z"]).merge(c.drop_duplicates("number"), on="number", how="left")
    return t


def _from_seg(seg):
    """Synapses of one stack from its .seg file: all of them, inside and outside the counting frame."""
    syn = seg[seg["category"].isin(["Synapse/Asymmetric", "Synapse/Symmetric"])].reset_index(drop=True)
    # with two or three frames (AB1 S2, AB3 S1), the spreadsheet's flag is the frame called "Global (1)"
    flag = "Inc. Global (1) CF" if "Inc. Global (1) CF" in syn else "Inc. Global CF"
    t = pd.DataFrame({"number": _number(syn["Name"]), "tags": syn["Tags"] if "Tags" in syn else None,
                      "type": np.where(syn["category"].str.endswith("/Asymmetric"), "AS", "SS")})
    n = _numbers(syn, [flag, "Touch Edge", "Physical Size", "Surface Area", "Centroid X", "Centroid Y", "Centroid Z"])
    t = pd.concat([t, n.set_axis(["cf", "edge", "junction_volume", "junction_surface", "x", "y", "z"], axis=1), edge_distances(syn)], axis=1)
    s = seg[seg["category"] == "SAS"]
    m = _numbers(s, ["Area", "Perimeter", "Area Ratio"]).set_axis(["area_raw", "perimeter_raw", "curvature"], axis=1)
    m["number"] = _number(s["Name"])
    return t.merge(m.drop_duplicates("number"), on="number", how="left")


def synapses(books, segs):
    """One row per synapse of the two datasets.

    `type` is the synapse's current class (its sheet, or its category in the .seg). A synapse and its SAS carry the
    same number within a stack; the `Synapse` column of the SAS sheets is not used to join them, as it keeps
    the old class of synapses that were reclassified. `cf` is the file's own counting frame flag (missing for the
    stratum radiatum stacks without one). Areas are in square nm and perimeters in nm, corrected for shrinkage
    (the files hold uncorrected values, checked in the notebook). `x`, `y`, `z` are uncorrected nm.

    The superficial pyramidal layer is read from the .seg files: its spreadsheets hold only the synapses inside
    the counting frame, five of the nine without perimeter and curvature. The .seg of AB1 S1 holds most SAS twice, under
    one number; the first is kept (the notebook compares the areas with the spreadsheets). The centroids of SO AB2 S2 come from its
    .seg too, as its -Spatial.xls is a copy of S1's.
    """
    out, by_key = [], {key(n): s for n, (s, _) in segs.items()}
    for name, book in books.items():
        if "Spatial" in name:
            continue
        k = key(name)
        if k[0] == "sSP":
            t = _from_seg(by_key[k])
        else:
            t = _from_books(book, books.get(name.replace(".xls", "-Spatial.xls")))
            if k == ("SO", "AB2", "S2"):
                s = by_key[k]
                s = s[s["category"] == "SAS"]
                s = s.set_index(_number(s["Name"]))[["Centroid X", "Centroid Y", "Centroid Z"]].reindex(t["number"])
                t[["x", "y", "z"]], t["cf_spatial"] = s.to_numpy(float), np.nan
        t["layer"], t["case"], t["stk"], t["file"] = *k, name
        out.append(t)
    t = pd.concat(out, ignore_index=True)
    t["area"], t["perimeter"] = t["area_raw"] / AREA, t["perimeter_raw"] / LINEAR
    parsed = [parse_tags(x) for x in t["tags"]]
    t["shape"], t["target"] = [p[0] for p in parsed], [p[1] for p in parsed]
    t["spine"] = t["target"].map({"head": "spine", "neck": "spine", "spiny": "shaft", "aspiny": "shaft"})
    return t


# ---- tests ---------------------------------------------------------------------------------------------
def chi2(table, yates=False):
    """Chi-squared test of association; empty rows and columns are dropped."""
    a = np.asarray(table, float)
    a = a[a.sum(1) > 0][:, a.sum(0) > 0]
    if min(a.shape) < 2:
        return np.nan
    return stats.chi2_contingency(a, correction=yates)[1]


def mw(a, b):
    """Two-sided exact Mann-Whitney test between subject values."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a[~np.isnan(a)], b[~np.isnan(b)]
    if min(len(a), len(b)) < 2:
        return np.nan
    return stats.mannwhitneyu(a, b, alternative="two-sided", method="exact").pvalue


def anova(groups):
    """One-way ANOVA and Tukey tests. `groups` is {name: values}. Returns p and {(a, b): (difference, p)}."""
    g = {k: np.asarray(v, float)[~np.isnan(np.asarray(v, float))] for k, v in groups.items()}
    g = {k: v for k, v in g.items() if len(v) > 1}
    if len(g) < 2:
        return np.nan, {}
    p, names = stats.f_oneway(*g.values()).pvalue, list(g)
    t = stats.tukey_hsd(*g.values())
    return p, {(a, b): (g[a].mean() - g[b].mean(), t.pvalue[i, j])
               for i, a in enumerate(names) for j, b in enumerate(names) if i < j}


def r2(a, b, log=False):
    a, b = np.asarray(a, float), np.asarray(b, float)
    ok = np.isfinite(a) & np.isfinite(b)
    if log:
        ok &= (a > 0) & (b > 0)
        a, b = np.log(np.where(ok, a, 1)), np.log(np.where(ok, b, 1))
    return stats.pearsonr(a[ok], b[ok])[0] ** 2


# ---- space ---------------------------------------------------------------------------------------------
def _border(p, lo, hi):
    return np.minimum(p - lo, hi - p).min(1)


def _translation_k(p, r, size):
    """K function in 3D with the translation correction (spatstat's K3est default)."""
    pairs = cKDTree(p).query_pairs(r[-1], output_type="ndarray")
    d = np.abs(p[pairs[:, 0]] - p[pairs[:, 1]])
    w = 1 / np.prod(size - d, axis=1)
    total = np.histogram(np.sqrt((d ** 2).sum(1)), bins=np.r_[0, r[1:]], weights=w)[0]
    n = len(p)
    return np.r_[0, np.cumsum(2 * total)] * size.prod() ** 2 / (n * (n - 1))


def _km(d, b, r):
    """Kaplan-Meier estimate of a distance distribution, distances `d` censored at the border distances `b`."""
    t = np.minimum(d, b)
    order = np.argsort(t)
    t, seen = t[order], (d <= b)[order]
    risk = len(t) - np.arange(len(t))
    s = np.cumsum(np.log1p(-np.where(seen & (risk > 1), 1 / risk, 0)))
    return 1 - np.exp(np.r_[0, s][np.searchsorted(t, r, side="right")])


def fgk(p, lo, hi, r, grid):
    """F, G and K functions of points `p` in the box lo to hi, at distances `r`.

    G and F use the Kaplan-Meier correction, K the translation correction: what spatstat plots first for
    G3est, F3est and K3est. `grid` holds the test locations of F."""
    tree = cKDTree(p)
    g = _km(tree.query(p, k=2)[0][:, 1], _border(p, lo, hi), r)
    f = _km(tree.query(grid)[0], _border(grid, lo, hi), r)
    return f, g, _translation_k(p, r, hi - lo)


# ---- geometry of the stacks ----------------------------------------------------------------------------
IMAGE = np.array([2048 * 5.0, 1536 * 5.0])  # one section, nm (Methods: 2,048 x 1,536 pixels of 5 nm)


def geometry(base, name):
    """Size of the aligned volume and, where the .seg keeps them, the edges of the image in each section.

    Sections were shifted sideways by the alignment, so the tissue fills only part of the bounding box. `box` is the
    largest upright box inside the stack: the overlap of all sections. Read by byte ranges, not whole."""
    with fsspec.open(base + "/" + name.replace(" ", "%20").replace("+", "%2B"), block_size=2 ** 20) as f:
        z = zipfile.ZipFile(f)
        names = z.namelist()
        dot = z.read("content.dot").decode("utf8", "replace")
        first = re.search(r"\{([0-9a-f-]{36})\}\nbox\nChannelReader", dot).group(1)
        b = re.search(r'bounds="\{\[(.*?),(.*?)\),\[(.*?),(.*?)\),\[(.*?),(.*?)\)\}"',
                      z.read("Filters/{%s}/outputs.xml" % first).decode())
        bounds = np.array([float(x) for x in b.groups()]).reshape(3, 2)
        edges = [n for n in names if n.endswith("ChannelEdges.vtp")]
        box = None
        if edges:
            raw = z.read(edges[0])
            m = re.search(rb"POINTS (\d+) float\n", raw)
            p = np.frombuffer(raw[m.end():m.end() + 12 * int(m.group(1))], ">f4").reshape(-1, 4, 3)
            box = np.array([[p[..., 0].min(1).max(), p[..., 0].max(1).min()],
                            [p[..., 1].min(1).max(), p[..., 1].max(1).min()], bounds[2]])
    return bounds, box


def geometries(workers=8):
    names = [(b, n) for b in (D1, D2) for n in listing(b) if n.endswith(".seg")]
    with ThreadPoolExecutor(workers) as pool:
        return dict(zip([key(n) for _, n in names], pool.map(lambda t: geometry(*t), names)))


def in_frame(d, depth, margins, corners=("far", "far", "far")):
    """Unbiased counting frame applied to distances `d` (nm): True for synapses it keeps.

    `corners` says, for the left-right, top-bottom and front-back axes, what has to lie inside the frame: the synapse's
    "far" side (right, bottom, back), its "near" side, the "whole" synapse, or any part of it ("touch"). With "far" on all
    three axes a synapse touches none of the right, bottom and back faces (exclusion) and may cross the left, top and
    front ones (inclusion). Of the 4 x 4 x 4 = 64 rules this one agrees best with the files' own flags (the notebook
    prints the agreement of all 64)."""
    size = {"left": IMAGE[0], "top": IMAGE[1], "front": depth}
    keep = np.ones(len(d), bool)
    for (near, far), corner in zip((("left", "right"), ("top", "bottom"), ("front", "back")), corners):
        n, f, whole = d[near].to_numpy(), d[far].to_numpy(), size[near]
        far_in = (f >= margins[far]) & (f <= whole - margins[near])
        near_in = (n >= margins[near]) & (n <= whole - margins[far])
        keep &= {"far": far_in, "near": near_in, "whole": (f >= margins[far]) & (n >= margins[near]),
                 "touch": (f <= whole - margins[near]) & (n <= whole - margins[far])}[corner]
    return keep


def frame_volume(depth, margins):
    """Volume inside such a frame, in cubic micrometres."""
    return ((IMAGE[0] - margins["left"] - margins["right"]) * (IMAGE[1] - margins["top"] - margins["bottom"])
            * (depth - margins["front"] - margins["back"]) * 1e-9)


FRAME_ORDER = ["left", "top", "front", "right", "bottom", "back"]


def frame_margins(states):
    """Margins (nm) of the frame behind `cf`, from the frames a .seg lists ("Global (1)" where there are several)."""
    lines = [x for s in states for x in s.split("\n") if x.strip()]
    chosen = [x for x in lines if x.startswith("Global (1),")] or lines
    return dict(zip(FRAME_ORDER, map(float, chosen[0].split(",")[3:9])))


def box_from_distances(t, depth):
    """The upright box inside a stratum radiatum stack whose .seg keeps no edges.

    A synapse's width is the image's less its left and right distances, so the image's left edge in its
    section is about x - left - width / 2. The box is the overlap of these edges over the synapses."""
    out = []
    for c, near, far, size in (("x", "left", "right", IMAGE[0]), ("y", "top", "bottom", IMAGE[1])):
        edge = t[c] - t[near] - (size - t[near] - t[far]) / 2
        edge = edge[(t[near] > 0) & (t[far] > 0)]  # not cut by the edge
        out.append([edge.max(), edge.min() + size])
    return np.array(out + [[-10.0, depth - 10.0]])


# ---- complete spatial randomness -------------------------------------------------------------------------
def csr_test(job):
    """F, G and K of one stack against the envelope of 99 simulations of complete spatial randomness.

    spatstat's defaults: a Poisson number of points in the same box, the pointwise minimum and maximum, 128 distances
    from 0 to half the box's diagonal. `job` is (points, box, seed). Returns the share of distances at which each
    function leaves the envelope and the first and last such distance; `short`, whether all three stay inside up to a quarter
    of the box's shortest side (spatstat's default range in two dimensions); and, as the null reference, how often a
    simulated pattern leaves the envelope of the other 98."""
    p, box, seed = job
    lo, hi = box[:, 0], box[:, 1]
    rng = np.random.default_rng(seed)
    r = np.linspace(0, np.sqrt(((hi - lo) ** 2).sum()) / 2, 128)
    axes = [lo[i] + (hi[i] - lo[i]) * (np.arange(16) + .5) / 16 for i in range(3)]
    grid = np.stack(np.meshgrid(*axes, indexing="ij"), -1).reshape(-1, 3)
    seen = np.array(fgk(p, lo, hi, r, grid))
    sims = np.array([fgk(lo + (hi - lo) * rng.random((max(rng.poisson(len(p)), 3), 3)), lo, hi, r, grid)
                     for _ in range(99)])
    low, high = sims.min(0) - 1e-9, sims.max(0) + 1e-9
    near = r <= (hi - lo).min() / 4
    out = {"n": len(p), "short": not ((seen < low) | (seen > high))[:, near].any()}
    for i, name in enumerate("FGK"):
        bad = (seen[i] < low[i]) | (seen[i] > high[i])
        out[name] = bad.mean()
        out[name + "_from"], out[name + "_to"] = (r[bad][0], r[bad][-1]) if bad.any() else (np.nan, np.nan)
        out[name + "_side"] = "" if not bad.any() else "above" if (seen[i] > high[i]).sum() >= (seen[i] < low[i]).sum() else "below"
    ordered = np.sort(sims, 0)
    leaves = ((sims < ordered[1] - 1e-9) & (sims == ordered[0])) | ((sims > ordered[-2] + 1e-9) & (sims == ordered[-1]))
    out["null"] = leaves.any(axis=(1, 2)).mean()
    return out


# ---- spines ----------------------------------------------------------------------------------------------
def spines(t):
    """Spines of one stack, from the notes in the tags of its synapses on spines.

    "comparte espina asym 157" (also "comparte cabeza", "comparte asym", "compate") says that a synapse shares its spine
    with another; "dos cabezas 45" and "tres cabezas 45, 46" that the spine has more heads, with synapses 45 and 46 on
    them; "fuera cf" that the partner is outside the counting frame. One spine has "dos sinapsis fuera cf" (two synapses). As in Supplementary file 1I, the heads of one
    spine count apart for the number of synapses and together for the number of heads."""
    on = t[t["spine"] == "spine"]
    kind, tags = dict(zip(on["number"], on["type"])), dict(zip(on["number"], on["tags"]))

    def groups(patterns):
        parent, flagged = {n: n for n in kind}, set()

        def root(n):
            while parent[n] != n:
                n = parent[n]
            return n
        for n, tag in tags.items():
            for part in str(tag).split(";"):
                if re.search(patterns, part):
                    flagged.add(n)
                    for other in map(float, re.findall(r"\d+", part)):
                        if other in parent:
                            parent[root(other)] = root(n)
        out = {}
        for n in kind:
            out.setdefault(root(n), []).append(n)
        return list(out.values()), flagged
    shared, flag_s = groups(r"compa|sinapsis")
    whole, _ = groups(r"compa|sinapsis|cabezas")
    _, flag_h = groups(r"cabezas")
    multi = [g for g in shared if len(g) > 1 or flag_s & set(g)]
    single = [g for g in shared if g not in multi]
    return {"spines": len(shared), "several synapses": len(multi), "single AS": sum(kind[g[0]] == "AS" for g in single),
            "single SS": sum(kind[g[0]] == "SS" for g in single), "spines (heads joined)": len(whole),
            "several heads": sum(bool(flag_h & set(g)) for g in whole)}
