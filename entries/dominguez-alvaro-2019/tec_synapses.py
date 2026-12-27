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
import io
import json
import re
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from itertools import combinations
from urllib.parse import quote

import fsspec
import numpy as np
import pandas as pd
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
                     **{k: float(re.search(k + r" ([\d.]+) nm", t)[1]) for k in ("Left", "Top", "Front")}})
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


def seg_tags(name):
    """Tags of each segmentation in an EspINA session file (a zip of XML and binary parts)."""
    import zipfile
    out = {}
    with zipfile.ZipFile(io.BytesIO(read(name))) as z:
        for part in z.namelist():
            if part.startswith("Extensions/") and part.endswith(".xml"):
                x = z.read(part).decode("utf8", "replace")
                seg = re.search(r'<Segmentation Name="([^"]+)"', x)
                if seg:
                    t = re.search(r'Type="SegmentationTags"[^>]*>(.*?)</Extension>', x, re.S)
                    # an encoded value, then the tags as text
                    text = re.sub(r"<[^>]+>", "", t[1]).split(maxsplit=1) if t else []
                    out[seg[1]] = text[1].strip() if len(text) > 1 else ""
    return out
