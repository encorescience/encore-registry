"""Data access and shared measures for the derived QUINT datasets of Bjerke et al. (2021).

Datasets (EBRAINS, version v1 of each, the only version):
  mpv  BT8X-FN9  mouse parvalbumin, 4 mice, horizontal sections
  rpv  KR92-C33  rat parvalbumin, 4 rats, horizontal sections
  mcb  TT2Y-23N  mouse calbindin, 5 mice, coronal sections

Where each parameter comes from
  T, D, sampling factor   Transparent Methods, "Post-processing of Nutil Quantifier results"
                          (section thickness: "Immunohistochemistry").
  region groups           The order of Supplemental Table 1. The groups are the claims file's.
  mouse to rat regions    Transparent Methods, "Comparative analysis of parvalbumin neurons".
  pixel scale 8.6         Transparent Methods, same section. Read as um2 per pixel, as Nutil's own
                          reports apply it. It scales every density alike and changes no gradient.
Every file is streamed from the EBRAINS data proxy into memory. Nothing is written to disk.
"""
import io
import json
import re
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import openpyxl
import pandas as pd

BASE = "https://data-proxy.ebrains.eu/api/v1/public/datasets/"
KG = {"mpv": "c25f0a96-cdf0-4277-ba3c-495de13f3ccd",
      "rpv": "d56d6bd3-1b24-4f1e-97c3-637bf8e9231b",
      "mcb": "ff9e337d-3849-4405-8443-fcca287ea441"}
DERIVED = {"mpv": "Derived_data/Mouse_parvalbumin.xlsx",
           "rpv": "Derived_data/Rat_parvalbumin.xlsx",
           "mcb": "Derived_data/Mouse_calbindin.xlsx"}
QC = {"mpv": "Other/mouse_parv_quality_control.xlsx",
      "rpv": "Other/rat_parv_quality_control.xlsx",
      "mcb": "Other/mouse_calb_quality_control.xlsx"}
T = {"mpv": 30.0, "rpv": 40.0, "mcb": 40.0}      # section thickness, um
D = {"mpv": 11.3, "rpv": 12.7, "mcb": 7.9}       # mean profile diameter, um
FACTOR = {"mpv": 4, "rpv": 4, "mcb": 6}          # one section in FACTOR was stained
PIXEL_UM2 = 8.6                                  # parvalbumin images

KIM_URL = "https://ars.els-cdn.com/content/image/1-s2.0-S0092867417310693-mmc3.xlsx"
S1_URL = "https://ars.els-cdn.com/content/image/1-s2.0-S2589004220311032-mmc2.xlsx"

# Groups and abbreviations of Supplemental Table 1, written in the row order of the mouse files, so
# that a region's abbreviation is found by its row (the notebook prints both names side by side).
GROUPS = {
    "isocortex": "FRP MOp MOs SSp-n SSp-bfd SSp-ll SSp-m SSp-ul SSp-tr SSp-un SSs GU VISC AUDd AUDp "
                 "AUDpo AUDv VISal VISam VISl VISp VISpl VISpm VISli VISpor ACAd ACAv PL ILA ORB AGA "
                 "RSPagl RSPd RSPv PTLp TEa PERI ECT",
    "olfactory": "MOB AOB AON TT DP PIR NLOT COA PAA TR",
    "hippocampal": "CA1 CA2 CA3 DG FC IG",
    "retrohippocampal": "ENTl ENTm PAR POST PRE SUB ProS HATA APr",
    "cortical subplate": "CLA EP LA BLA BMA PA",
    "striatum": "CP STRv OT LSX sAMY",
    "pallidum": "GPe GPi PALv PALm BST",
    "thalamus": "VENT SPF SPA PP GENd LAT ATN MED MTN ILM RT GENv EPI",
    "hypothalamus": "PVZ PVR AHN MBO MPN PM PVH VMH PH LZ ME",
    "midbrain": "SCs IC NB SAG PBG MEV SCO SN VTA PN MRN SCm PAG PRT MBm-o PPN RAmb",
    "pons": "P-sen P-mot P-sat",
    "medulla": "MY-ua MY-sen MY-mot MY-sat",
}
GROUPS = {k: v.split() for k, v in GROUPS.items()}

# WHSv2 name -> CCFv3-2017 regions (Transparent Methods, "Comparative analysis of parvalbumin neurons")
TO_WHS = {"CA1": ["CA1"], "CA2": ["CA2"], "CA3": ["CA3"], "DG": ["DG"], "FC": ["FC"],
          "Sub": ["SUB", "ProS"], "PrS": ["PRE", "POST"], "PaS": ["PAR"], "MEC": ["ENTm"],
          "LEC": ["ENTl"], "PER35": ["PERI"], "PER36": ["ECT"], "POR": ["VISpor", "VISpl"]}
RAT_NAMES = {"CA1": "cornu ammonis 1", "CA2": "cornu ammonis 2", "CA3": "cornu ammonis 3",
             "DG": "dentate gyrus", "FC": "fasciola cinereum", "Sub": "subiculum",
             "PrS": "presubiculum", "PaS": "parasubiculum", "MEC": "entorhinal cortex",
             "LEC": "lateral entorhinal cortex", "PER35": "perirhinal area 35",
             "PER36": "perirhinal area 36", "POR": "postrhinal cortex"}


UNREPORTED = ["CBX", "CBN", "fiber", "VS"]       # last four rows of the mouse files


def abbreviations(names):
    """File name -> abbreviation, by row. Three names are checked as anchors."""
    order = [r for g in GROUPS.values() for r in g] + UNREPORTED
    assert len(order) == len(names), (len(order), len(names))
    ab = dict(zip(names, order))
    assert ab["Subcommissural organ"] == "SCO" and ab["Medulla, unassigned"] == "MY-ua"
    assert ab["Field CA1"] == "CA1" and ab["Epithalamus"] == "EPI" and ab["Fiber tracts"] == "fiber"
    return ab


def fetch(url, tries=5):
    """Bytes of a URL, read into memory."""
    for k in range(tries):
        try:
            return fsspec.filesystem("https").cat_file(url)
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def fetch_many(ds, paths, batch=32, tries=4):
    """{path: bytes} of many small files of a dataset, requested together."""
    fs = fsspec.filesystem("https")
    url = {BASE + KG[ds] + "/" + urllib.parse.quote(p): p for p in paths}
    out, todo = {}, list(url)
    for k in range(tries):
        got = fs.cat(todo, batch_size=batch, on_error="return")
        got = got if isinstance(got, dict) else {todo[0]: got}
        out.update({url[u]: b for u, b in got.items() if isinstance(b, bytes)})
        todo = [u for u in todo if url[u] not in out]
        if not todo:
            return out
        time.sleep(3 * (k + 1))
    raise OSError(f"{len(todo)} files of {ds} could not be read, first {todo[0]}")


def fetch_file(ds, path):
    return fetch(BASE + KG[ds] + "/" + urllib.parse.quote(path))


def list_files(ds, workers=6):
    """All file names of a dataset. The data proxy takes about 30 ms for each name it lists, so the folders are
    listed side by side, a few at a time, instead of the whole dataset page by page."""
    def folder(prefix):
        names, below, marker = [], [], ""
        while True:
            url = f"{BASE}{KG[ds]}?limit=500&delimiter=/&prefix={urllib.parse.quote(prefix)}"
            objs = json.loads(fetch(url + (f"&marker={urllib.parse.quote(marker)}" if marker else "")))["objects"]
            for o in objs:
                (below.append(o["subdir"]) if "subdir" in o else names.append(o["name"]))
            if len(objs) < 500:
                return names, below
            marker = objs[-1].get("name") or objs[-1]["subdir"]

    out, todo = [], [""]
    with ThreadPoolExecutor(workers) as pool:
        while todo:
            got = list(pool.map(folder, todo))
            out += [n for names, _ in got for n in names]
            todo = [b for _, below in got for b in below]
    return sorted(out)


def workbook(ds, path, values=False):
    return openpyxl.load_workbook(io.BytesIO(fetch_file(ds, path)), data_only=values)


# ---- the derived spreadsheets -------------------------------------------------------------------

def _evaluate(ws, cell, depth=0):
    """Value of a section count: a number, or one of the few formulas the sheets use.
    Returns (value, kind); kind is None, 'x' (one side multiplied), 'mean' (neighbours) or 'other'."""
    v = cell.value
    if v is None:
        return np.nan, "blank"
    if isinstance(v, (int, float)):
        return float(v), None
    s = str(v).replace(" ", "")
    if (m := re.fullmatch(r"=([\d.]+)\*([\d.]+)", s)):
        return float(m[1]) * float(m[2]), "x"
    if (m := re.fullmatch(r"=AVERAGE\(([A-Z]+\d+),([A-Z]+\d+)\)", s)):
        assert depth < 20
        return float(np.mean([_evaluate(ws, ws[c], depth + 1)[0] for c in m.groups()])), "mean"
    if (m := re.fullmatch(r"=(\d+)(?:\+(\d+))?", s)):
        return float(m[1]) + float(m[2] or 0), "other"
    if s == "-":
        return np.nan, "excluded"
    raise ValueError(f"{ws.title}!{cell.coordinate}: {v!r}")


class Derived:
    """One derived spreadsheet: counts per section, region and animal, the region volumes, and the
    paper's own summary. `counts[animal]` is a table of regions by sections, after the paper's
    corrections. `kinds[animal]` says which cells the authors corrected, and `formula[animal]` how."""

    def __init__(self, ds):
        self.ds = ds
        wb = workbook(ds, DERIVED[ds])
        self.wb = wb
        skip = {"README", "Summary", "Hippo"}
        self.counts, self.kinds, self.formula = {}, {}, {}
        for name in wb.sheetnames:
            if name in skip:
                continue
            ws = wb[name]
            head = [c.value for c in ws[1]]
            first = next(i for i, h in enumerate(head) if re.fullmatch(r"s\d+", str(h)))
            col = head.index("Region Name" if ds == "rpv" else "Region name")
            secs = [h for h in head[first:] if h is not None]
            idx, val, kin, frm = [], [], [], []
            for row in ws.iter_rows(min_row=2):
                if row[col].value is None:
                    continue
                cells = row[first:first + len(secs)]
                ev = [_evaluate(ws, c) for c in cells]
                idx.append(str(row[col].value).strip())
                val.append([e[0] for e in ev])
                kin.append([e[1] for e in ev])
                frm.append([c.value for c in cells])
            self.counts[name] = pd.DataFrame(val, idx, secs)
            self.kinds[name] = pd.DataFrame(kin, idx, secs, dtype=object)
            self.formula[name] = pd.DataFrame(frm, idx, secs, dtype=object)
        self.animals = list(self.counts)
        s = wb["Summary"]
        vcol = {"mpv": 13, "rpv": 14, "mcb": 15}[ds]
        ncol = 2 if ds == "rpv" else 1
        self.volume = pd.Series({str(s.cell(r, ncol).value).strip():
                                 s.cell(r, vcol).value if isinstance(s.cell(r, vcol).value, (int, float))
                                 else np.nan
                                 for r in range(3, s.max_row + 1) if s.cell(r, ncol).value})
        if ds != "rpv":
            self._abbreviate()

    def _abbreviate(self):
        """Rename the mouse regions to the abbreviations of Supplemental Table 1."""
        names = list(self.volume.index)
        ab = abbreviations(names)
        self.names = {ab[n]: n for n in names if n in ab}
        self.volume = self.volume.rename(ab)
        for t in (self.counts, self.kinds, self.formula):
            for a in t:
                t[a] = t[a].rename(index=ab)

    def numbers(self, counts=None, d=None):
        """Bilateral total number per region (rows) and animal (columns): N = n T / (T + D) x factor."""
        counts = self.counts if counts is None else counts
        d = D[self.ds] if d is None else d
        n = pd.DataFrame({a: counts[a].sum(axis=1, min_count=1) for a in counts})
        return n * T[self.ds] / (T[self.ds] + d) * FACTOR[self.ds]

    def summary(self, numbers=None):
        """Mean and SEM over animals of number and density."""
        N = self.numbers() if numbers is None else numbers
        dens = N.div(self.volume.reindex(N.index), axis=0)
        k = N.shape[1]
        return pd.DataFrame({"N": N.mean(axis=1), "N_sem": N.std(axis=1, ddof=1) / k ** .5,
                             "dens": dens.mean(axis=1), "dens_sem": dens.std(axis=1, ddof=1) / k ** .5,
                             "volume": self.volume.reindex(N.index)})


# ---- the Nutil reports --------------------------------------------------------------------------

def report_key(animal):
    """The folder name of an animal: the calbindin sheets write Mouse2, the folders mouse2."""
    return animal.lower()


def report_files(ds, files):
    """Per-section reports: a table with animal, output folder, section and path."""
    kind = "RefAtlasRegions" if ds == "rpv" else "CustomRegions"
    out = []
    for n in files:
        m = re.fullmatch(r"Nutil_Quantifier_analysis/([^/]+)/(Output_dir[^/]*)/Reports/[^/]*"
                         + kind + r"/[^/]*_(s\d+)\.csv", n)
        if m:
            out.append((m[1], m[2], m[3], n))
    return pd.DataFrame(out, columns=["animal", "folder", "section", "path"])


def read_report(data):
    """Region pixels and object count per region of one Nutil report (bytes)."""
    t = pd.read_csv(io.BytesIO(data), sep=";", encoding="latin1", decimal=",",
                    dtype=str, index_col=False)
    t.columns = [c.strip() for c in t.columns]
    name = next(c for c in t.columns if c.lower() == "region name")
    px = next(c for c in t.columns if c.lower() in ("region pixels", "region pixel area"))
    num = lambda c: pd.to_numeric(t[c].str.replace(",", "."), errors="coerce")
    return pd.DataFrame({"pixels": num(px).values, "count": num("Object count").values},
                        index=t[name].str.strip())


def load_reports(ds, files):
    """{(animal, folder): (pixels, counts)}, each a table of regions by sections."""
    f = report_files(ds, files)
    data = fetch_many(ds, list(f["path"]))
    tabs = [read_report(data[p]) for p in f["path"]]
    out = {}
    for key, g in f.groupby(["animal", "folder"]):
        px = pd.DataFrame({f.section[i]: tabs[i]["pixels"] for i in g.index}).sort_index(axis=1)
        ct = pd.DataFrame({f.section[i]: tabs[i]["count"] for i in g.index}).sort_index(axis=1)
        out[key] = (px, ct)
    return out


def rename_reports(der, reports):
    """Reports with the mouse regions under their abbreviations, as in `der`."""
    if der.ds == "rpv":
        return reports
    ab = {n: a for a, n in der.names.items()}
    return {k: (p.rename(index=ab), c.rename(index=ab)) for k, (p, c) in reports.items()}


def uncorrected(der, reports):
    """Counts with the authors' corrections undone (a variant, not a reading). A doubled side goes back to
    the counted value. A neighbour mean, and a cell of kind 'other', go back to the reported count: that of
    a separate re-run where the section has one, else the main report's (0 without a report). A sum such as
    '=161+3' holds the cells of LA moved to BLA (mouse 81267), so LA gets its reported count back too.
    A cell the authors excluded would also go back to its reported count; none of these sheets has one."""
    out = {}
    for a in der.animals:
        c = der.counts[a].copy()
        key = report_key(a)
        raw = reports[(key, "Output_dir")][1]
        extra = [t for (an, fo), (_, t) in reports.items() if an == key and fo != "Output_dir"]
        k = der.kinds[a]
        for s in c.columns:
            source = next((t for t in extra if s in t.columns), raw)
            back = lambda r: source.loc[r, s] if s in source.columns else 0.0
            for r in c.index[k[s].isin(["x", "mean", "other", "excluded"]).values]:
                formula = str(der.formula[a].loc[r, s]).replace(" ", "")
                if k.loc[r, s] == "x":
                    c.loc[r, s] = float(re.match(r"=([\d.]+)\*", formula)[1])
                else:
                    c.loc[r, s] = back(r)
                    if r == "BLA" and "+" in formula:
                        c.loc["LA", s] = back("LA")
        out[a] = c
    return out


def merge_whs(N, volume, reading):
    """Mouse numbers and densities per animal for the 13 WHSv2 regions. Numbers are summed.
    Density by reading (a) summed number over summed volume, (b) mean of the regions' densities."""
    num = pd.DataFrame({w: N.loc[r].sum() for w, r in TO_WHS.items()}).T
    if reading == "a":
        den = pd.DataFrame({w: N.loc[r].sum() / volume[r].sum() for w, r in TO_WHS.items()}).T
    else:
        den = pd.DataFrame({w: N.loc[r].div(volume[r], axis=0).mean() for w, r in TO_WHS.items()}).T
    return num, den


# ---- dorsoventral gradients (claims file, method G) ---------------------------------------------

# Dorsoventral axis of the atlas in the QuickNII anchoring vectors (o, u, v, in atlas voxels), its
# voxel size, and its sign (both atlases number the third axis from ventral to dorsal).
VOXEL_UM = {"mpv": 25.0, "rpv": 39.0625}
ANCHOR_XML = {
    ("mpv", "81264"): "PVMouse_81264_arthur_curIEBIR.xml", ("mpv", "81265"): "PVMouse_81265_arthur_curIEB.xml",
    ("mpv", "81266"): "PVMouse_81266_arthur_curIR.xml", ("mpv", "81267"): "PVMouse_81267_arthur_curIR.xml",
    ("rpv", "25203"): "PVRat_25203_anchoring.xml", ("rpv", "25204"): "PVRat_25204_anchoring.xml",
    ("rpv", "25205"): "25205_PVRat_attemptArthur_curIEB.xml", ("rpv", "25206"): "PVRat_25206_anchoring.xml"}


def anchoring(ds, animal):
    """QuickNII anchoring per section: columns ox..vz, in atlas voxels."""
    path = f"Nutil_Quantifier_analysis/{animal}/Atlas_dir/{ANCHOR_XML[(ds, animal)]}"
    x = fetch_file(ds, path).decode("utf-8", "replace")
    out = {}
    for m in re.finditer(r"<slice\b[^>]*>", x):
        t = m[0]
        name = re.search(r"filename=['\"]([^'\"]*)", t)[1]
        sec = re.search(r"_(s\d+)", name)[1]
        a = re.search(r"anchoring=['\"]([^'\"]*)", t)
        if a and a[1]:
            kv = dict(p.split("=") for p in a[1].replace("&amp;", "&").split("&"))
            out[sec] = {k: float(v) for k, v in kv.items()}
    return pd.DataFrame(out).T


def dv_um(anchor):
    """Dorsoventral atlas position (um, larger is more dorsal) of each section's centre."""
    return anchor["oz"] + anchor["uz"] / 2 + anchor["vz"] / 2


def section_density(der, reports, counts, regions, merge="a"):
    """{animal: density per mm3 per section} of one region or a merged one. Count x T/(T+D), over the
    region's area in the section (pixels x 8.6 um2) and the section thickness. Merging by reading (a)
    summed count over summed area, (b) mean of the regions' densities. NaN where the region is absent
    or the section has no report."""
    ds, out = der.ds, {}
    for a in der.animals:
        px = reports[(report_key(a), "Output_dir")][0]
        c = counts[a].loc[regions]
        p = px.reindex(index=regions, columns=c.columns)
        p = p.where(p > 0)
        n = c.where(p.notna()) * T[ds] / (T[ds] + D[ds])
        k = 1e9 / (PIXEL_UM2 * T[ds])
        if merge == "a":
            out[a] = n.sum(min_count=1) / p.sum(min_count=1) * k
        else:
            out[a] = (n / p * k).mean()
    return out


def levels(dens, how, anchors=None, step=None):
    """Average over animals per dorsoventral level, level 0 the most dorsal. `how` is 'serial' (the
    section's number) or 'atlas' (its position in the atlas, in steps of `step` um)."""
    cols = {}
    for a, d in dens.items():
        d = d.dropna()
        if how == "serial":
            lev = [int(s[1:]) for s in d.index]
        else:
            z = anchors[a]
            d = d[[s in z.index for s in d.index]]
            lev = [int(round(-z[s] / step)) for s in d.index]
        cols[a] = d.groupby(np.asarray(lev)).mean()
    t = pd.DataFrame(cols).sort_index()
    return t.mean(axis=1), t.notna().sum(axis=1)


def gradient(m):
    """Spearman correlation of the level averages with the level (positive: rising towards ventral), and
    the mean of the dorsal and of the ventral half of the levels."""
    from scipy.stats import spearmanr
    r = spearmanr(np.arange(len(m)), m.values)
    h = len(m) // 2
    dors, vent = m.values[:h].mean(), m.values[len(m) - h:].mean()
    return {"levels": len(m), "rho": r.statistic, "p": r.pvalue, "dorsal": dors, "ventral": vent,
            "ends": (vent - dors) / max(vent, dors),
            "a": "down" if r.pvalue < .05 and r.statistic < 0 else "up" if r.pvalue < .05 else "none",
            "b": "down" if (dors - vent) / max(dors, vent) >= .1 else "up" if (vent - dors) / max(dors, vent) >= .1 else "none"}
