"""Loading and measures for the synapse tables of EBRAINS dataset 10.25493/QDQJ-V0Z, version v1.

Dominguez-Alvaro et al. (2019), eNeuro, doi:10.1523/eneuro.0140-19.2019. The dataset holds, for five
control cases (AB1, AB2, IF10, M16, M17) and three FIB/SEM stacks per case, two spreadsheets exported
from EspINA, two text files describing counting frames, and the EspINA session (.seg). The files are
streamed into memory through the EBRAINS data proxy; nothing is written to disk.

Where the choices come from:

- Synapses counted: those the adaptive counting frame includes (the "Inc. ... CF" column of the
  "Morfologia y Post" sheets). Claims file, opening comment, from Methods, Synaptic 3D analysis, last
  paragraph ("All objects within the CF are counted, as are those intersecting any of the acceptance
  planes").
- Shape and target: the Spanish free-text tags. The descriptor does not define them. They are read by
  plain translation: macular, perforada (perforated), herradura (horseshoe), fragmentada (fragmented);
  head, neck, shaft (aspiny shaft), shaft espinoso (spiny shaft), unknown. The notebook checks the reading against
  the counts of Extended Data Tables 2-1 and 4-1.
- A synapse with no shape tag is left out of the shape counts, and one with no target tag, or tagged
  unknown, out of the target counts (Methods: truncated elements "were labeled as 'unknown'").
- ASSUMPTION. One symmetric synapse (M16, stack 3, Symmetric 35) is tagged both "neck" and "shaft
  espinoso". It is counted on a spiny shaft, because Extended Data Table 2-1 gives M16 no symmetric
  synapse on a neck and 18 on spiny shafts, which is the count reached only this way.
  `both_as="neck"` gives the other reading.
- Shrinkage: area / 0.933 and perimeter / sqrt(0.933) (claims file; Methods, Tissue preparation).
- Curvature is the column "SAS Area Ratio" (the paper's "curvature (ratio)", taken from EspINA).
- Chi-square: 2 x 4 without correction, 2 x 2 with Yates' correction (claims file, opening comment).
- Dunn's test: mean-rank differences with the tie correction, Bonferroni over all pairs. The paper does
  not name it; the claims file gives it as one of two readings.
"""
import base64
import io
import json
import re
import zipfile
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from itertools import combinations
from urllib.parse import quote

import fsspec
import numpy as np
import pandas as pd
import pypdf
import requests
import xlrd
from scipy import stats

DATASET_ID = "ebrains:qdqj-v0z"
DATASET_VERSION = "v1"
KG_ID = "cbe4dcac-3fb5-4499-aeec-94f43ed50483"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
AREA_SHRINKAGE = 0.933
SHAPES = ["macular", "perforated", "horseshoe", "fragmented"]
TARGETS = ["head", "neck", "aspiny", "spiny"]
CASES = ["AB1", "AB2", "IF10", "M16", "M17"]
MEASURES = ["area", "perimeter", "curvature"]
MARGINS = ["Left", "Top", "Front", "Right", "Bottom", "Back"]


def read(name):
    with fsspec.open(f"{BASE}/{quote(name)}") as f:
        return f.read()


@lru_cache
def list_files():
    with fsspec.open(f"{BASE}?limit=500") as f:
        return [o for o in json.loads(f.read())["objects"] if o["bytes"]]


def shape_of(tags):
    for word, shape in (("macular", "macular"), ("perforada", "perforated"), ("herradura", "horseshoe"),
                        ("fragment", "fragmented")):
        if word in tags:
            return shape
    return "none"


def target_of(tags, both_as="spiny"):
    t = [x.strip() for x in re.split("[;,]", tags)]
    if "neck" in t and "shaft espinoso" in t:
        return both_as
    for word, target in (("head", "head"), ("neck", "neck"), ("shaft espinoso", "spiny"), ("shaft", "aspiny"),
                         ("shaft terminal", "aspiny"), ("unknown", "unknown")):
        if word in t:
            return target
    return "none"


def _rows(name, raw):
    case, folder = name.split("/")[:2]
    out = []
    for sheet in xlrd.open_workbook(file_contents=raw).sheets():
        if not sheet.name.startswith("Synapse>"):
            continue
        head = sheet.row_values(0)
        for i in range(1, sheet.nrows):
            r = dict(zip(head, sheet.row_values(i)))
            # one sheet has two frame columns, each "Unavailable" for the synapses of the other
            frame = [v for k, v in r.items() if k.startswith("Inc.") and isinstance(v, float)]
            row = {"case": case, "stack": folder[-2:], "type": "AS" if "Asym" in sheet.name else "SS",
                   "name": r["Name"], "included": max(frame) == 1}
            if "Tags" in r:
                num = lambda k: next((v if isinstance(v, float) else np.nan for v in (r.get("SAS " + k), r.get(k))
                                      if v is not None), np.nan)
                row |= {"raw_area": num("Area"), "raw_perimeter": num("Perimeter"), "curvature": num("Area Ratio"),
                        "tags": r["Tags"], "notes": r.get("Notes", "")}
            else:
                row |= {k: r["Centroid " + k.upper()] for k in "xyz"}
            out.append(row)
    return out


def load():
    """Two tables, one row per synapse: morphology and target (with sizes), and centroids."""
    names = [o["name"] for o in list_files() if o["name"].endswith(".xls")]
    with ThreadPoolExecutor(6) as pool:
        raw = list(pool.map(read, names))
    morph, space = [], []
    for n, b in zip(names, raw):
        (morph if "Morfologia" in n else space).extend(_rows(n, b))
    m = pd.DataFrame(morph)
    m["shape_"] = m.tags.map(shape_of)
    m["target"] = m.tags.map(target_of)
    m["target_neck"] = m.tags.map(lambda t: target_of(t, both_as="neck"))
    m["area"] = m.raw_area / AREA_SHRINKAGE
    m["perimeter"] = m.raw_perimeter / np.sqrt(AREA_SHRINKAGE)
    return m, pd.DataFrame(space)


def load_frames():
    """The two counting frames of each stack, from the text files."""
    names = [o["name"] for o in list_files() if o["name"].endswith(".txt")]
    with ThreadPoolExecutor(6) as pool:
        texts = [b.decode("latin1") for b in pool.map(read, names)]
    rows = []
    for name, t in zip(names, texts):
        vol = re.findall(r"(\d+) voxel\s+([\d.]+) nm", t)
        case, folder = name.split("/")[:2]
        rows.append({"case": case, "stack": folder[-2:], "kind": re.search(r"Type: (\w+)", t)[1],
                     "id": re.search(r"CF id : (.*)", t)[1].strip(),
                     "voxel_nm3": float(vol[0][1]) / float(vol[0][0]), "total_um3": float(vol[0][1]) / 1e9,
                     "included_um3": float(vol[1][1]) / 1e9,
                     **{k: float(re.search(k + r" ([\d.]+) nm", t)[1]) for k in MARGINS}})
    return pd.DataFrame(rows).sort_values(["kind", "case", "stack"]).reset_index(drop=True)


def compare(rows):
    """Print measured against the paper's value and the claim's tolerance; return the measured values."""
    t = pd.DataFrame(rows, columns=["quantity", "measured", "paper", "tolerance"])
    t["within"] = (t.measured - t.paper).abs() <= t.tolerance + 1e-12
    print(t.to_string(index=False, float_format=lambda v: f"{v:.4g}" if abs(v) < 1000 else f"{v:.0f}"))
    print(f"within tolerance: {int(t.within.sum())} of {len(t)}")
    print("measured:", [round(float(v), 4) for v in t.measured])
    return t


def chi2(table, yates):
    r = stats.chi2_contingency(np.asarray(table), correction=yates)
    return r.statistic, r.dof, r.pvalue


def two_by_two(rows_a, rows_b, label=""):
    """[in category, not in category] for two groups: Yates (main) and uncorrected (variant), odds ratio."""
    table = np.array([rows_a, rows_b])
    y, u = chi2(table, True), chi2(table, False)
    expected = stats.contingency.expected_freq(table)
    cross = table[0, 1] * table[1, 0]
    odds = table[0, 0] * table[1, 1] / cross if cross else np.inf
    print(f"{label}: table {table.tolist()}, expected {expected.round(1).tolist()}\n"
          f"   Yates chi2 = {y[0]:.2f}, p = {y[2]:.2g}; uncorrected chi2 = {u[0]:.2f}, p = {u[2]:.2g}; "
          f"odds ratio {odds:.2f}")
    return y[2], table, expected


def kruskal(groups):
    r = stats.kruskal(*groups)
    return r.statistic, r.pvalue


def dunn(groups):
    """Dunn's test on a dict of samples: {(a, b): (z, p unadjusted, p Bonferroni)}."""
    names, values = list(groups), np.concatenate(list(groups.values()))
    ranks, n = stats.rankdata(values), len(values)
    ends = np.cumsum([len(g) for g in groups.values()])
    mean = {k: r.mean() for k, r in zip(names, np.split(ranks, ends[:-1]))}
    _, c = np.unique(values, return_counts=True)
    var = n * (n + 1) / 12 - (c**3 - c).sum() / (12 * (n - 1))
    pairs, out = list(combinations(names, 2)), {}
    for a, b in pairs:
        z = (mean[a] - mean[b]) / np.sqrt(var * (1 / len(groups[a]) + 1 / len(groups[b])))
        p = 2 * stats.norm.sf(abs(z))
        out[a, b] = (z, p, min(1, p * len(pairs)))
    return out


def shared_heads(m, use_notes=True):
    """Groups of synapses annotated as sharing a spine ("comparte espina con asimetrica 181")."""
    parent = {}

    def find(x):
        while parent.setdefault(x, x) != x:
            x = parent[x]
        return x

    known = set(zip(m.case, m["stack"], m["name"]))
    lost = []
    for case, stack, name, tags, notes in zip(m.case, m["stack"], m["name"], m.tags, m.notes):
        for kind, number in re.findall(r"con (a?sim)\w+ (\d+)", tags + ";" + (notes if use_notes else "")):
            other = (case, stack, ("Asymmetric " if kind == "asim" else "Symmetric ") + number)
            (parent.__setitem__(find((case, stack, name)), find(other)) if other in known
             else lost.append((case, stack, name, other[2])))
    groups = {}
    for k in list(parent):
        groups.setdefault(find(k), []).append(k)
    return list(groups.values()), lost


def number(names):
    """The number in a synapse's name; it is unique within a stack, whatever the name's first word."""
    return pd.Series(names).str.extract(r"(\d+)$")[0].astype(int).values


def image_size(f):
    """Width, height and depth (nm) of the aligned stack: the multiples of the voxel (5, 5, 20 nm) that give both the
    total and the included volume of an orthogonal frame exactly. Returns every solution."""
    total, inner = round(f.total_um3 * 1e9), round(f.included_um3 * 1e9)
    out = []
    for w in range(9000, 15000, 5):
        if total % w:
            continue
        for h in range(7000, 12000, 5):
            if (total // w) % h == 0:
                d = total // w // h
                if d % 20 == 0 and abs((w - f.Left - f.Right) * (h - f.Top - f.Bottom) * (d - f.Front - f.Back) - inner) < 1e3:
                    out.append((w, h, d))
    return out


def depth_in_frame(d, f, edges=None):
    """Distance (nm) of each centroid to the nearest face of a frame, positive inside, and that face's name.

    Coordinates start at the first voxel's centre. For the orthogonal frame the faces are planes at the margins from
    the sides of the whole aligned image. For the adaptive one, `edges` gives the four corners of the tissue in each
    section, from the EspINA session, and the margins are taken from those."""
    if edges is None:
        w, h, depth = image_size(f)[0]
        left, top, right, bottom = -2.5, -2.5, w - 2.5, h - 2.5
    else:
        e = edges.reshape(-1, 4, 3)
        depth = e[-1, 0, 2] + 10
        e = e[np.clip(((d.z + 10) // 20).astype(int), 0, len(e) - 1)]
        left, right, top, bottom = e[..., 0].min(1), e[..., 0].max(1), e[..., 1].min(1), e[..., 1].max(1)
    faces = pd.DataFrame({"Left": d.x - left - f.Left, "Top": d.y - top - f.Top, "Front": d.z + 10 - f.Front,
                          "Right": right - f.Right - d.x, "Bottom": bottom - f.Bottom - d.y,
                          "Back": depth - 10 - f.Back - d.z}, index=d.index)
    return faces.min(axis=1), faces.idxmin(axis=1)


def _text(encoded):
    """A string stored as a base64 QVariant: type, null flag, length, UTF-16."""
    return base64.b64decode(encoded)[9:].decode("utf-16-be")


def session(name):
    """An EspINA session (.seg, a zip): its synapses with name, type, tags and notes, and the tissue edges."""
    case, folder = name.split("/")[:2]
    rows, edges = [], None
    with zipfile.ZipFile(io.BytesIO(read(name))) as z:
        kind = {int(n): t for n, t in re.findall(r"Number=(\d+);Users=[^;]*;Category=Synapse/(\w+)",
                                                 z.read("content.dot").decode("utf8", "replace"))}
        for part in z.namelist():
            if part.endswith("ChannelEdges.vtp"):
                raw = z.read(part)
                start = raw.index(b"\n", raw.index(b"POINTS")) + 1
                n = int(raw[raw.index(b"POINTS"):start].split()[1])
                edges = np.frombuffer(raw[start:start + 12 * n], ">f4").astype(float).reshape(-1, 3)
            elif part.startswith("Extensions/{"):
                x = z.read(part).decode("utf8", "replace")
                seg = re.search(r'<Segmentation Name="([^"]+)"', x)
                if seg and not seg[1].startswith("SAS"):
                    info = {k: _text(v) for k, v in re.findall(r'<Info Name="(Tags|Notes)">([^<]+)<', x)}
                    rows.append({"case": case, "stack": folder[-2:], "session_name": seg[1],
                                 "session_tags": info.get("Tags", ""), "session_notes": info.get("Notes", "")})
    out = pd.DataFrame(rows)
    out["number"] = number(out.session_name)
    out["session_type"] = out.number.map(kind).map({"Asymmetric": "AS", "Symmetric": "SS"})
    return out, edges


def load_sessions():
    """All sessions: one table of synapses, and the tissue edges by (case, stack) where the session has them."""
    names = [o["name"] for o in list_files() if o["name"].endswith(".seg")]
    with ThreadPoolExecutor(4) as pool:
        parts = list(pool.map(session, names))
    return pd.concat([p[0] for p in parts], ignore_index=True), {
        (p[0].case[0], p[0]["stack"][0]): p[1] for p in parts if p[1] is not None}


def descriptor():
    """The text of the dataset's data descriptor (a PDF), with line breaks and runs of spaces as single spaces."""
    name = next(o["name"] for o in list_files() if o["name"].startswith("DataDescriptor"))
    return " ".join(" ".join(p.extract_text() for p in pypdf.PdfReader(io.BytesIO(read(name))).pages).split())


def archive_record():
    """The public record of this dataset version in the EBRAINS Knowledge Graph."""
    r = requests.get(f"https://search.kg.ebrains.eu/api/groups/public/documents/{KG_ID}", timeout=60)
    r.raise_for_status()
    return r.json()


def search_ebrains(query):
    """Number of public EBRAINS datasets a search finds, and their titles (at most 50)."""
    r = requests.post("https://search.kg.ebrains.eu/api/search", json={}, timeout=60,
                      params={"q": query, "type": "Dataset", "from": 0, "size": 50, "group": "public"})
    r.raise_for_status()
    return r.json()["total"], [x["fields"]["title"]["value"] if "title" in x["fields"] else x["title"] for x in r.json()["hits"]]


def search_datacite(query):
    """Number of DataCite records a search finds, and their distinct titles (from at most 100 records)."""
    r = requests.get("https://api.datacite.org/dois", params={"query": query, "page[size]": 100}, timeout=60)
    r.raise_for_status()
    return r.json()["meta"]["total"], sorted({d["attributes"]["titles"][0]["title"] for d in r.json()["data"]})
