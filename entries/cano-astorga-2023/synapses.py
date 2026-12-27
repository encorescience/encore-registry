"""Loading and measures for the human layer III FIB/SEM synapses of EBRAINS:B3V0-4D8.

Data. Each of the 27 stacks has three spreadsheets and two EspINA archives (.seg, a zip):

- `*_raw.xls` (one is named `*-data.xls`): per synapse, SAS area (nm2), tags (shape, postsynaptic
  target, multisynaptic spine number) and inclusion in the adaptive counting frame (CF).
- `*_CF.xls`: the volume of that adaptive CF.
- `*_centroids.xls`: centroids (nm) of the synapses in a second, box-shaped CF.
- `*_3D.seg` (one is named `*-CForthogonal.seg`): every segmented synapse, its voxels, the area
  of its SAS, and the margins of the box-shaped CF.

The tables are used first. The archives supply what the tables lack: the SAS areas of the two stacks
whose raw table has no such column, the centroids of the synapses outside the box, and the box.
Every file is streamed into memory; nothing is written to disk.

BA21. Stacks AB2 and AB3 of area 21 are in another dataset, EBRAINS:5F04-N97 ("taken from
Cano-Astorga et al. (2021)", Methods, Three-dimensional electron microscopy). Their tables and
archives have the segmented synapses with type, centroid, volume and the area of the whole surface
of the segmentation. They have no SAS, counting frame, shape or target (`seg_summary`).

Where parameters come from is said at each function: the claim's criterion, a passage of the paper,
an assumption, or a standard choice.
"""
import base64
import io
import json
import re
import struct
import time
import urllib.parse
import urllib.request
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
from scipy import stats
from scipy.spatial import cKDTree

PROXY = "https://data-proxy.ebrains.eu/api/v1/public/datasets/"
DATASET_NAME, DATASET_VERSION = "ebrains:b3v0-4d8", "v1"  # doi:10.25493/B3V0-4D8
DATASET = "041577c2-730d-4361-89b4-726b108aa620"  # its Knowledge Graph id
DATASET_BA21 = "020ce3e4-64e6-4901-b715-aa82f264fcc6"  # 10.25493/5F04-N97, v1
REGIONS = ["BA24", "vBA38", "dBA38"]
FOLDER = {"a24": "BA24", "a38v": "vBA38", "a38d": "dBA38"}
KEY = ["region", "case", "stack"]
SHAPES = ["macular", "perforated", "horseshoe", "fragmented"]

# Shrinkage factors: Methods, Three-dimensional electron microscopy ("correction factors of 0.90,
# 0.93, and 0.97"): corrected = uncorrected / factor; corrected density = uncorrected x 0.90.
F_VOLUME, F_AREA, F_LINEAR = 0.90, 0.93, 0.97


def seed(claim, extra=0):
    """The claim's seed (docs/protocol.md, author, step 3)."""
    return zlib.crc32(f"cano-astorga-2023/{claim}".encode()) + extra


# ---------------------------------------------------------------- reading

def fetch(path, dataset=DATASET, tries=4):
    """A file's bytes, streamed from the EBRAINS data proxy."""
    for k in range(tries):
        try:
            with fsspec.open(PROXY + dataset + "/" + urllib.parse.quote(path)) as f:
                return f.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def file_list(dataset=DATASET):
    with fsspec.open(f"{PROXY}{dataset}?limit=500") as f:
        return [o["name"] for o in json.load(f)["objects"]]


def stack_files(names):
    """{(region, case, stack): {'raw', 'cf', 'centroids', 'seg3d'}} from the file list."""
    out = {}
    for n in names:
        m = re.match(r"Human_(a24|a38v|a38d)/.*?/(AB\d)/[^/]*_(S\d)/([^/]*)$", n)
        if not m:
            continue
        f = m[4].lower()
        kind = ("seg3d" if f.endswith("3d.seg") or "cforthogonal" in f else
                None if f.endswith(".seg") else
                "centroids" if "centroid" in f else
                "raw" if "raw" in f or f.endswith("-data.xls") else "cf")
        if kind:
            d = out.setdefault((FOLDER[m[1]], m[2], m[3]), {})
            assert kind not in d, n
            d[kind] = n
    return out


def sheets(path, dataset=DATASET):
    return pd.read_excel(io.BytesIO(fetch(path, dataset)), sheet_name=None, header=None,
                         engine="xlrd")


def _kind(sheet):
    return "AS" if "asymm" in sheet.lower() else "SS"


def shape_of(tags):
    """Shape tag. 'pérforated' (a typo, garbled further in the file) is read as perforated."""
    t = tags.lower()
    s = [w for w, p in [("macular", "macular"), ("perforated", "rforated"),
                        ("horseshoe", "horseshoe"), ("fragmented", "fragmented")] if p in t]
    return s[0] if len(s) == 1 else None


def target_of(tags):
    """Postsynaptic target. 'actual spine head' is a complete spine, 'putative spine head' an
    incomplete one (Methods, Three-dimensional analysis of synapses: a spine traced to its dendrite
    or not). None when unknown, missing or contradictory."""
    t = tags.lower()
    s = [w for w, p in [("complete head", "actual spine head"),
                        ("incomplete head", "putative spine head"), ("neck", "spine neck"),
                        ("shaft with spines", "shaft with spines"),
                        ("shaft without spines", "shaft without spines")] if p in t]
    return s[0] if len(s) == 1 and "unknown" not in t else None


def read_tables(files):
    """The three spreadsheets of one stack: synapses, CF volume (um3), centroids of the box CF."""
    rows = []
    for name, v in sheets(files["raw"]).items():
        head = [str(c) for c in v.iloc[0]]
        for r in v.iloc[1:].itertuples(index=False):
            r = dict(zip(head, r))
            a = r.get("SAS Area")
            tags = r["Tags"] if isinstance(r["Tags"], str) else ""
            rows.append(dict(name=r["Name"], number=int(r["Name"].split()[-1]), type=_kind(name),
                             sas=float(a) if isinstance(a, (int, float)) else np.nan,
                             tags=tags, in_cf=int(r["Inc. Global CF"]) == 1))
    cf = sheets(files["cf"])["Counting Frames"]
    cf = dict(zip(cf.iloc[0], cf.iloc[1]))["Inclusion Volume (nm^3)"] / 1e9
    cen = {}
    for name, v in sheets(files["centroids"]).items():
        for r in v.itertuples(index=False):
            if re.match(r"a?symmetric", str(r[0]).lower()):
                cen[int(r[0].split()[-1])] = tuple(float(q) for q in r[1:4])
    return pd.DataFrame(rows), cf, cen


_VERTEX = re.compile(r"\{([0-9a-f-]{36})\}\n(\w+)\n([^\n]*)\n([^\n]*)\n")


def _variant(text):
    """The value of an EspINA Info field: a base64 Qt variant (double or int), big-endian."""
    b = base64.b64decode(text)
    return struct.unpack(">d", b[-8:])[0] if len(b) >= 13 else float(b[-1])


def read_seg(data):
    """An EspINA archive: a table of its synapses (centroid from the voxels, inclusion in the box
    CF, SAS area), and the box of the CF as two corners in nm."""
    z = zipfile.ZipFile(io.BytesIO(data))
    names = set(z.namelist())
    dot = z.read("content.dot").decode("utf8", "replace")
    vertices = _VERTEX.findall(dot)
    source = {}
    for a, b, label in re.findall(r"^(\d+) (\d+)  ?([\d-]+)", dot, re.M):
        source.setdefault(int(b), []).append((vertices[int(a)][0], label.split("-")[0]))
    blocks = {}
    for n in names:
        m = re.match(r"Filters/\{(.{36})\}/(\d+)_VolumetricData.*\.mhd$", n)
        if m:
            blocks.setdefault((m[1], m[2]), []).append(n)
    rows, area, box = [], {}, None
    for i, (uid, kind, name, state) in enumerate(vertices):
        ext = f"Extensions/{{{uid}}}.xml"
        x = z.read(ext).decode("utf8", "replace") if ext in names else ""
        if kind == "trapezium":  # an image channel; one of them carries the CF
            m = re.search(r'"CountingFrame"[^>]*>\s*<State>Global,1,,([^<]*)</State>', x)
            if m:
                margin = np.array(m[1].split(",")[:6], float)  # left, top, front, right, bottom, back
                o = z.read(f"Filters/{{{source[i][0][0]}}}/outputs.xml").decode()
                b = re.search(r'bounds="([^"]*)"', o)[1]
                b = np.array(re.findall(r"-?[\d.]+", b), float).reshape(3, 2)
                box = np.array([b[:, 0] + margin[:3], b[:, 1] - margin[3:]])
            continue
        m = re.search(r"Category=([^;]*);Alias=([^;]*);", state)
        if kind != "ellipse" or not m:
            continue
        if m[1] == "SAS":
            a = re.search(r'Name="Area">([^<]*)<', x)
            area[int(m[2].split()[-1])] = _variant(a[1]) if a else np.nan
        elif m[1].startswith("Synapse/"):
            total, nvox = np.zeros(3), 0
            for n in blocks.get(source[i][0], []):
                h = dict(line.split(" = ") for line in z.read(n).decode().splitlines())
                dim = [int(q) for q in h["DimSize"].split()]
                w = np.argwhere(np.frombuffer(z.read(n[:-3] + "raw"), np.uint8)
                                .reshape(dim[::-1]))[:, ::-1]
                total += (w * np.array(h["ElementSpacing"].split(), float)
                          + np.array(h["Offset"].split(), float)).sum(0)
                nvox += len(w)
            inc = re.search(r'Inc\. [^"]*">([^<]*)<', x)
            c = total / nvox if nvox else [np.nan] * 3
            rows.append(dict(number=int((name or m[2]).split()[-1]), seg_type=_kind(m[1]),
                             in_box_cf=bool(inc and _variant(inc[1]) == 1),
                             x=c[0], y=c[1], z=c[2]))
    seg = pd.DataFrame(rows)
    seg["seg_sas"] = seg.number.map(area)
    return seg, box


def seg_summary(data):
    """What an EspINA archive holds besides voxels: the number of segmentations per category, the
    kinds of extension and tag, the margins (nm) of its counting frame (left, top, front, right,
    bottom, back) or None, and the numbers of the synapses it marks as inside that frame."""
    z = zipfile.ZipFile(io.BytesIO(data))
    names = set(z.namelist())
    out = dict(categories={}, extensions=set(), values=set(), tags=set(), margins=None, inside=set())
    for uid, kind, name, state in _VERTEX.findall(z.read("content.dot").decode("utf8", "replace")):
        ext = f"Extensions/{{{uid}}}.xml"
        x = z.read(ext).decode("utf8", "replace") if ext in names else ""
        out["extensions"] |= set(re.findall(r'<Extension Type="([^"]*)"', x))
        out["values"] |= set(re.findall(r'<Info Name="([^"]*)"', x)) - {"Tags"}
        m = re.search(r'"CountingFrame"[^>]*>\s*<State>Global,\d,,([^<]*)</State>', x)
        if m:
            out["margins"] = [float(v) for v in m[1].split(",")[:6]]
        m = re.search(r"Category=([^;]*);Alias=([^;]*);", state)
        if kind == "ellipse" and m:
            out["categories"][m[1]] = out["categories"].get(m[1], 0) + 1
            t = re.search(r'"SegmentationTags"[^/>]*>(?:(?!</Extension>).)*?<State>([^<]*)</State>', x, re.S)
            out["tags"] |= {v.strip() for v in t[1].split(";")} if t else set()
            inc = re.search(r'Inc\. [^"]*">([^<]*)<', x)
            if m[1].startswith("Synapse/") and inc and _variant(inc[1]) == 1:
                out["inside"].add(int((name or m[2]).split()[-1]))
    return out


def search_ebrains(query, size=50):
    """Titles of the public datasets that the EBRAINS Knowledge Graph search finds for a query."""
    url = "https://search.kg.ebrains.eu/api/search?" + urllib.parse.urlencode(
        dict(group="public", q=query, type="Dataset", size=size))
    req = urllib.request.Request(url, data=b"{}", headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as f:
        return [h["title"] for h in json.load(f)["hits"]]


def load(workers=3):
    """All 27 stacks. Returns the synapse table, the stack table, the box-CF centroids of the
    spreadsheets and the synapses of the archives."""
    files = stack_files(file_list())

    def one(item):
        key, f = item
        tab, cf, cen = read_tables(f)
        seg, box = read_seg(fetch(f["seg3d"]))
        return key, tab, cf, cen, seg, box

    syn, stacks, cens, segs = [], [], {}, []
    with ThreadPoolExecutor(workers) as pool:  # at most `workers` archives (80 MB each) in memory
        for key, tab, cf, cen, seg, box in pool.map(one, sorted(files.items())):
            lab = dict(zip(KEY, key))
            t = tab.merge(seg.drop(columns="in_box_cf"), on="number", how="left", validate="1:1")
            t["sas_from_table"] = t.sas
            t["sas"] = t.sas.fillna(t.seg_sas)
            syn.append(t.assign(**lab))
            segs.append(seg.assign(**lab))
            cens[key] = cen
            stacks.append(dict(**lab, cf_um3=cf, box_lo=box[0], box_hi=box[1],
                               table_has_sas=bool(tab.sas.notna().any())))
    syn = pd.concat(syn, ignore_index=True)
    syn["shape"] = syn.tags.map(shape_of)
    syn["target"] = syn.tags.map(target_of)
    syn["complex"] = syn["shape"].isin(SHAPES[1:])
    return syn, pd.DataFrame(stacks), cens, pd.concat(segs, ignore_index=True)


def load_ba21():
    """Synapse type and centroid (nm) of the four BA21 stacks of cases AB2 and AB3, 5F04-N97."""
    out = []
    for n in file_list(DATASET_BA21):
        m = re.match(r"(AB[23])-T2-L3/[^/]*(S\d)/.*\.xls$", n)
        if m:
            for name, v in sheets(n, DATASET_BA21).items():
                v = v.iloc[1:].set_axis(list(v.iloc[0]), axis=1)
                out.append(pd.DataFrame(dict(
                    region="BA21", case=m[1], stack=m[2], type=_kind(name),
                    x=v["Centroid X"].astype(float), y=v["Centroid Y"].astype(float),
                    z=v["Centroid Z"].astype(float))))
    return pd.concat(out, ignore_index=True)


# ---------------------------------------------------------------- tests

def dunn(groups, n_pairs=None):
    """Kruskal-Wallis and Dunn's comparisons with tie correction, adjusted by Bonferroni over the
    pairs, as GraphPad Prism, the paper's software, does (Methods, Statistical analysis).
    `groups` is an ordered dict of arrays. Returns H, p and a table of pairs."""
    names = list(groups)
    v = np.concatenate([groups[k] for k in names])
    g = np.repeat(np.arange(len(names)), [len(groups[k]) for k in names])
    r, n = stats.rankdata(v), len(v)
    t = np.unique(v, return_counts=True)[1]
    s2 = n * (n + 1) / 12 - (t**3 - t).sum() / (12 * (n - 1))
    pairs = [(i, j) for i in range(len(names)) for j in range(i + 1, len(names))]
    k = n_pairs or len(pairs)
    rows = []
    for i, j in pairs:
        ri, rj = r[g == i], r[g == j]
        zz = (ri.mean() - rj.mean()) / np.sqrt(s2 * (1 / len(ri) + 1 / len(rj)))
        p = 2 * stats.norm.sf(abs(zz))
        rows.append(dict(a=names[i], b=names[j], mean_a=np.mean(groups[names[i]]),
                         mean_b=np.mean(groups[names[j]]), z=zz, p_adj=min(1, p * k)))
    h, p = stats.kruskal(*[groups[k] for k in names])
    return h, p, pd.DataFrame(rows)


def holm_sidak(groups, pairs=None):
    """One-way ANOVA, then t tests on the pooled variance with Holm-Sidak correction, as Prism
    does (Methods, Statistical analysis: "ANOVA with Holm-Sidak's post-hoc correction")."""
    names = list(groups)
    pairs = pairs or [(a, b) for i, a in enumerate(names) for b in names[i + 1:]]
    f, p = stats.f_oneway(*groups.values())
    df = sum(len(v) for v in groups.values()) - len(names)
    mse = sum(((v - np.mean(v)) ** 2).sum() for v in groups.values()) / df
    rows = []
    for a, b in pairs:
        diff = np.mean(groups[a]) - np.mean(groups[b])
        t = diff / np.sqrt(mse * (1 / len(groups[a]) + 1 / len(groups[b])))
        rows.append(dict(a=a, b=b, diff=diff, t=t, p=2 * stats.t.sf(abs(t), df)))
    out = pd.DataFrame(rows).sort_values("p")
    m = len(out)
    adj = 1 - (1 - out.p.to_numpy()) ** np.arange(m, 0, -1)
    out["p_adj"] = np.maximum.accumulate(adj)
    return f, p, out.sort_index()


def ks_less(a, b):
    """Two-sample KS. Returns D, p, and whether `a` is the smaller sample at the largest
    difference (its cumulative distribution is above that of `b`)."""
    r = stats.ks_2samp(a, b)
    return r.statistic, r.pvalue, r.statistic_sign > 0


# ---------------------------------------------------------------- spatial statistics

R_MAX = 2000.0  # 0 to 2000 nm as plotted (criterion)
N_R = 128       # Spatstat's default number of distances, `nrval`


def distances(lo, hi):
    """The distances Spatstat takes by default (the criterion asks for the package defaults): 128
    values from 0 to half the diagonal of the box, about 50 nm apart here, kept up to 2000 nm.
    The curves of Supplementary Figure 2 have vertices about that far apart."""
    step = np.linalg.norm(hi - lo) / 2 / (N_R - 1)
    return np.arange(0, R_MAX + 1e-9, step)


def fine_distances(lo, hi):
    """128 values over the plotted 0 to 2000 nm, about 16 nm apart. A variant."""
    return np.linspace(0, R_MAX, N_R)


def _kaplan_meier(d, c, R):
    """Kaplan-Meier estimate of the distribution of distance d censored at c, on the distances R.
    The estimate Spatstat calls "best" for G3est and F3est."""
    N_R = len(R)
    obs = np.minimum(d, c)
    event = d <= c
    # bins: index k holds values in (R[k-1], R[k]]
    k = np.searchsorted(R, obs, side="left")
    ev = np.bincount(k[event], minlength=N_R + 1)[:N_R]
    al = np.bincount(k, minlength=N_R + 1)
    risk = len(obs) - np.concatenate([[0], np.cumsum(al)[:-1]])[:N_R]
    with np.errstate(divide="ignore", invalid="ignore"):
        hazard = np.where(risk > 0, ev / risk, 0)
    return 1 - np.cumprod(1 - hazard)


def f_grid(lo, hi, n=20000):
    """The regular grid of the F function. The paper does not give L; about 20,000 points are a
    standard choice (grid spacing about 0.25 um), which cannot change a comparison with
    simulations that use the same grid."""
    side = (np.prod(hi - lo) / n) ** (1 / 3)
    ax = [lo[i] + (np.arange(m := max(int(round((hi[i] - lo[i]) / side)), 1)) + 0.5)
          * (hi[i] - lo[i]) / m for i in range(3)]
    g = np.stack(np.meshgrid(*ax, indexing="ij"), -1).reshape(-1, 3)
    return g, np.minimum(g - lo, hi - g).min(1)


def gfk(p, lo, hi, grid, grid_edge, R):
    """G and F (Kaplan-Meier) and K (translation correction, the first default of Spatstat's
    K3est) of the points p in the box, at the distances R."""
    tree = cKDTree(p)
    g = _kaplan_meier(tree.query(p, k=2)[0][:, 1], np.maximum(np.minimum(p - lo, hi - p).min(1), 0), R)
    f = _kaplan_meier(tree.query(grid)[0], grid_edge, R)
    ij = tree.query_pairs(R_MAX, output_type="ndarray")
    d = np.abs(p[ij[:, 0]] - p[ij[:, 1]])
    side, n = hi - lo, len(p)
    w = 2 / np.prod(side - d, axis=1)
    k = np.searchsorted(R, np.sqrt((d**2).sum(1)), side="left")
    kk = np.cumsum(np.bincount(k, w, minlength=len(R) + 1)[:len(R)]) * np.prod(side) ** 2 / (n * (n - 1))
    return g, f, kk


def csr_envelope(p, lo, hi, rng, nsim=99, distances=distances):
    """Compares a point pattern in a box with a homogeneous Poisson process of its intensity: the
    pointwise envelope of 99 simulations (criterion). Returns, for G, F and K, where the pattern
    leaves the envelope on the side of a regular pattern (G and K below, F above) and on the side
    of a clustered one, with the curves themselves."""
    grid, edge = f_grid(lo, hi)
    r = distances(lo, hi)
    obs = gfk(p, lo, hi, grid, edge, r)
    lam = len(p)
    sims = []
    while len(sims) < nsim:
        n = rng.poisson(lam)
        if n > 2:
            sims.append(gfk(rng.uniform(lo, hi, (n, 3)), lo, hi, grid, edge, r))
    out = {}
    for i, fun in enumerate("GFK"):
        s = np.array([q[i] for q in sims])
        below, above = obs[i] < s.min(0) - 1e-12, obs[i] > s.max(0) + 1e-12
        out[fun] = dict(regular=above if fun == "F" else below,
                        clustered=below if fun == "F" else above,
                        r=r, obs=obs[i], lo=s.min(0), hi=s.max(0))
    return out


def longest_run(mask):
    """The largest number of consecutive distances at which a mask is true."""
    best = run = 0
    for m in mask:
        run = run + 1 if m else 0
        best = max(best, run)
    return best


def nearest(p, q=None):
    """Distance from each point of p to the nearest other point of q (q contains p)."""
    return cKDTree(p if q is None else q).query(p, k=2)[0][:, 1]


def csr_run(args):
    """The three functions for every pattern of a list, with one generator started at `s`.
    `patterns` holds (labels, points, low corner, high corner); `null` replaces each pattern by a
    Poisson one of the same intensity and box, to show how often a random pattern is flagged; `grid`
    is the function that gives the distances."""
    patterns, s, null, grid = args
    rng = np.random.default_rng(s)
    rows = []
    for lab, p, lo, hi in patterns:
        if null:
            p = rng.uniform(lo, hi, (max(rng.poisson(len(p)), 3), 3))
        e = csr_envelope(p, lo, hi, rng, distances=grid)
        rows.append(dict(lab, n=len(p), seed=s, step_nm=e["G"]["r"][1],
                         **{f: longest_run(e[f]["regular"]) for f in "GFK"},
                         clustered=max(longest_run(e[f]["clustered"]) for f in "GFK"), curves=e))
    out = pd.DataFrame(rows)
    out["regular"] = out[["G", "F", "K"]].max(axis=1)
    return out


# ---------------------------------------------------------------- spines

def spine_heads(syn):
    """Spine heads that receive a synapse in the counting frame, one row each.

    A synapse tagged "multisynaptic spine N" shares spine N of its stack. A synapse on a complete or
    incomplete spine head without such a tag is a spine of its own. Two unnumbered tags of one
    stack ("multisynaptic as-as", "multisynaptic as-ss") name the partner's type. Synapses on the
    neck count towards the spine (criterion of fig9-spines-single-as). Spines whose synapses in the frame
    are all on the neck are left out, since Figure 9 counts spine heads."""
    s = syn[syn.in_cf].copy()
    s["group"] = s.tags.str.extract(r"multisynaptic spine\s*(\d+)")[0]
    s["on_head"] = s.tags.str.contains("spine head")
    rows = []
    for key, g in s[s.group.notna()].groupby(KEY + ["group"]):
        if g.on_head.any():
            rows.append(dict(zip(KEY, key[:3])) | dict(n_as=(g.type == "AS").sum(),
                        n_ss=(g.type == "SS").sum(), tagged=True))
    for r in s[s.group.isna() & s.on_head].itertuples():
        extra_as = "as-as" in r.tags
        extra_ss = "as-ss" in r.tags
        rows.append(dict(region=r.region, case=r.case, stack=r.stack,
                         n_as=int(r.type == "AS") + extra_as, n_ss=int(r.type == "SS") + extra_ss,
                         tagged=extra_as or extra_ss))
    h = pd.DataFrame(rows)
    h["single_as"] = (h.n_as == 1) & (h.n_ss == 0) & ~h.tagged
    h["lone"] = h.tagged & (h.n_as + h.n_ss == 1)  # partner outside the frame or not tagged
    h["multi_as"] = h.n_as > 1
    return h
