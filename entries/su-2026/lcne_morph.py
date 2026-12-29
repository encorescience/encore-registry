"""Single-neuron reconstructions (SWC files in CCF space) and the CCF annotation, read into memory."""
import base64
import gzip
import io
import re
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor

import numba
import numpy as np
import pandas as pd
import requests
from numcodecs import Blosc
from scipy import ndimage, stats

from lcne_data import get
from lcne_public import S3, listing

CCF = ("https://download.alleninstitute.org/informatics-archive/current-release/mouse_ccf/annotation/"
       "ccf_2017/annotation_%d.nrrd")
ONTOLOGY = "http://api.brain-map.org/api/v2/structure_graph_download/1.json"
# the reconstruction folders dated 2026-05-06, the snapshot the paper's capsule attaches
FOLDERS = ["exaSPIM_648434_2023-08-29_15-00-36", "exaSPIM_685221_2024-04-12_11-46-38",
           "exaSPIM_721332_2025-04-05_14-48-36", "exaSPIM_685222_2024-05-07_13-51-39"]
COARSE = ["OLF", "Isocortex", "HPF", "CTXsp", "CNU", "TH", "HY", "MB", "CB", "P", "MY"]
REGIONS = COARSE + ["Other"]
FOREBRAIN, HINDBRAIN = ["OLF", "Isocortex", "HPF", "CTXsp", "CNU"], ["P", "MY"]
CORTEX = ("ACAd ACAv AId AIp AIv AUDd AUDp AUDpo AUDv ECT FRP GU ILA MOp MOs ORBl ORBm ORBvl PERI PL RSPagl "
          "RSPd RSPv SSp-bfd SSp-ll SSp-m SSp-n SSp-tr SSp-ul SSp-un SSs TEa VISal VISam VISC VISl VISp VISpl "
          "VISpm VISa VISli VISpor VISrl").split()
SPINAL = {   # neurons the paper's package marks as projecting to the spinal cord (version 0.1.0, utils.py)
    "N%03d-%s" % (i, s) for s, m in {
        "685222": [4, 5, 6, 7, 8, 9, 10, 12, 13, 15, 16, 21, 24, 25, 26, 30, 34],
        "685221": [1, 13, 14, 16, 20, 22, 24, 30, 34, 35, 36, 38, 41, 42, 43, 44, 45, 46, 48, 50,
                51, 52, 54, 55, 56, 57, 58, 59, 60, 61],
        "721332": [1, 2, 4, 6, 7, 14, 15, 17, 21],
        "648434": [6, 9, 12, 25, 26],
    }.items() for i in m}
COMPLETE_CORD = "721332"                     # the one brain whose cord was traced


def annotation(res):
    raw = get(CCF % res).content
    head, body = raw.split(b"\n\n", 1)
    shape = [int(x) for x in re.search(rb"sizes: ([\d ]+)", head).group(1).split()]
    return np.frombuffer(gzip.decompress(body), np.uint32).reshape(shape, order="F")


class Ontology:
    def __init__(self):
        self.parent, self.acronym = {}, {}
        stack = [(get(ONTOLOGY).json()["msg"][0], None)]
        while stack:
            n, p = stack.pop()
            self.parent[n["id"]], self.acronym[n["id"]] = p, n["acronym"]
            stack += [(c, n["id"]) for c in n["children"]]

    def lookup(self, ids, rois):
        """Index into `rois` of the ancestor that is one of them, or len(rois)."""
        want = {a: i for i, a in enumerate(rois)}
        out = np.full(len(ids), len(rois))
        for k, i in enumerate(ids):
            while i:
                if self.acronym.get(i) in want:
                    out[k] = want[self.acronym[i]]
                    break
                i = self.parent.get(i)
        return out


def swc_files():
    out = []
    for f in FOLDERS:
        root = [k for k, _ in listing(f + "_reconstructions_2026-05-06", "/")]
        assert len(root) == 1, (f, root)
        out += [k for k, _ in listing(root[0] + "ccf_space_reconstructions/swc/") if k.endswith(".swc")]
    return out


def read_swc(key, ann):
    text = get(S3 + key).content
    a = np.loadtxt(io.StringIO("\n".join(l for l in text.decode().splitlines() if l and l[0] != "#")))
    order = {int(i): k for k, i in enumerate(a[:, 0])}
    parent = np.array([order.get(int(p), -1) for p in a[:, 6]])
    xyz = a[:, 2:5]
    v = np.floor(xyz / 10).astype(int)
    ok = ((v >= 0) & (v < np.array(ann.shape))).all(1)
    ids = np.zeros(len(a), np.uint32)
    ids[ok] = ann[v[ok, 0], v[ok, 1], v[ok, 2]]
    ids[xyz[:, 0] < 0] = 698                  # in front of the volume: olfactory areas, as in the package
    sample = re.search(r"exaSPIM_(\d+)", key).group(1)
    return {"name": "%s-%s" % (key.split("/")[-1].split("-")[0], sample), "sample": sample,
            "file": key.split("/")[-1], "type": a[:, 1].astype(int), "xyz": xyz, "parent": parent, "id": ids,
            "sorted": bool((parent < np.arange(len(a))).all())}


def load_neurons(ann, workers=16):
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda k: read_swc(k, ann), swc_files()))


def edges(c):
    k = np.flatnonzero(c["parent"] >= 0)
    p = c["parent"][k]
    return k, p, np.linalg.norm(c["xyz"][k] - c["xyz"][p], axis=1)


def region_length(c, index_of_id, n):
    """Length (um) per region; an edge between two areas is split in halves."""
    k, p, d = edges(c)
    r = np.array([index_of_id[i] for i in c["id"]])
    return np.bincount(np.r_[r[k], r[p]], np.r_[d, d] / 2, n)


def summary(cells, onto):
    ids = np.unique(np.concatenate([c["id"] for c in cells]))
    rois = COARSE + ["fiber tracts", "VS"]
    ix = dict(zip(ids, onto.lookup(ids, rois)))
    L = np.array([region_length(c, ix, len(rois) + 1) for c in cells])
    t = pd.DataFrame(L, columns=rois + ["Other"])
    t["name"], t["sample"] = [c["name"] for c in cells], [c["sample"] for c in cells]
    t["cm"] = L.sum(1) / 1e4
    row = []
    for c in cells:
        k, p, d = edges(c)
        kids = np.bincount(p, minlength=len(c["parent"]))
        axon = c["type"] == 2
        soma = c["xyz"][c["parent"] < 0][0].copy()
        soma[2] = 11400 - soma[2] if soma[2] > 5700 else soma[2]
        row.append([int(((kids > 1) & axon).sum()), d[axon[k]].sum() / 1e4, *soma, (c["type"][k] == 3).sum()])
    t[["branches", "axon_cm", "AP", "DV", "ML", "n_dendrite"]] = row
    t["spinal"] = t["name"].isin(SPINAL)
    t["fully_traced"] = ~(t["spinal"] & (t["sample"] != COMPLETE_CORD))
    t["primary"] = np.array(REGIONS)[t[REGIONS].to_numpy().argmax(1)]
    return t


def shares(t, cols=REGIONS):
    v = t[cols].to_numpy(float)
    return v / v.sum(1, keepdims=True)


def block_means(F, cols=REGIONS):
    """Mean Spearman correlation between forebrain regions and between forebrain and P, MY."""
    R = stats.spearmanr(F).statistic
    a, b = [cols.index(x) for x in FOREBRAIN], [cols.index(x) for x in HINDBRAIN]
    return R, R[np.ix_(a, a)][np.triu_indices(5, 1)].mean(), R[np.ix_(a, b)].mean()


def cortical_lengths(cells, onto):
    ids = np.unique(np.concatenate([c["id"] for c in cells]))
    ix = dict(zip(ids, onto.lookup(ids, CORTEX)))
    return np.array([region_length(c, ix, len(CORTEX) + 1)[:-1] for c in cells])


def area_centroids(ann25, onto, rois):
    """Centroids (um) of the areas in one hemisphere of the 25 um annotation."""
    half = ann25[:, :, :228]
    ids, inv = np.unique(half, return_inverse=True)
    lab = onto.lookup(ids, rois)[inv.ravel()]
    n = np.bincount(lab, minlength=len(rois) + 1)[:-1].astype(float)
    n[n == 0] = np.nan
    g = np.unravel_index(np.arange(half.size), half.shape)
    return np.array([np.bincount(lab, x, len(rois) + 1)[:-1] / n for x in g]).T * 25


# ---------------------------------------------------------------- Markov renewal model

MARKOV = COARSE + ["Other", "cbf", "lfbs", "mfbs", "VS"]


@numba.njit(cache=False)
def _clean(parent, d, s, tol):
    """Label of the last region in which the path has stayed for `tol`; the stretch before is relabelled."""
    n = len(parent)
    cur, run = s.copy(), np.zeros(n)
    cand = s.copy()
    out = s.copy()
    for i in range(n):
        p = parent[i]
        if p < 0:
            continue
        cur[i] = out[i] = cur[p]
        if s[i] == cur[p]:
            cand[i] = s[i]
            continue
        cand[i] = s[i]
        run[i] = d[i] + (run[p] if cand[p] == s[i] and s[p] == s[i] else 0.0)
        if run[i] >= tol:
            cur[i] = out[i] = s[i]
            j = p
            while j >= 0 and s[j] == s[i] and cur[j] != s[i]:
                out[j] = s[i]
                j = parent[j]
    return out


@numba.njit(cache=False)
def _wire(parent, d):
    w = np.zeros(len(parent))
    for i in range(len(parent)):
        if parent[i] >= 0:
            w[i] = w[parent[i]] + d[i]
    return w


def markov_fit(cells, onto, tolerance=2000, bins=50):
    ids = np.unique(np.concatenate([c["id"] for c in cells]))
    rois = [r for r in MARKOV if r != "Other"]
    pos = np.array([MARKOV.index(r) for r in rois] + [MARKOV.index("Other")])
    ix = dict(zip(ids, pos[onto.lookup(ids, rois)]))
    n = len(MARKOV)
    A = np.zeros((n, n))                    # to, from
    wire, leaf, branch = [], [], []
    for c in cells:
        k, p, dd = edges(c)
        d = np.zeros(len(c["parent"]))
        d[k] = dd
        s = _clean(c["parent"], d, np.array([ix[i] for i in c["id"]]), float(tolerance))
        np.add.at(A, (s[k], s[p]), 1)
        kids = np.bincount(p, minlength=len(s))
        wire.append(_wire(c["parent"], d))
        leaf.append(kids == 0)
        branch.append(kids > 1)
    o = MARKOV.index("Other")               # the cord is reached only through brainstem and cerebellum
    near = [MARKOV.index(x) for x in ("MY", "P", "CB", "cbf", "Other")]
    for j in range(n):
        if j not in near:
            A[o, o] += A[j, o]
            A[j, o] = 0
            A[j, j] += A[o, j]
            A[o, j] = 0
    q = pd.DataFrame({"w": np.concatenate(wire), "leaf": np.concatenate(leaf), "branch": np.concatenate(branch)})
    cut = pd.qcut(q["w"], bins, duplicates="drop")
    rate = q.groupby(cut, observed=False)[["leaf", "branch"]].mean() * 0.1
    edge = np.array([i.right for i in rate.index])
    late = np.searchsorted(edge, 34000)
    r = rate.to_numpy().copy()
    r[late:] = r[late]
    return A / A.sum(0), edge, r, A


def weibull_censored(total, censored):
    data = stats.CensoredData(uncensored=total[~censored], right=total[censored])
    shape, _, scale = stats.weibull_min.fit(data, floc=0)
    return shape, scale


@numba.njit(cache=False)
def _grow(cum, edge, rate, shape, scale, min_length, max_length, seed, step):
    np.random.seed(seed)
    n = cum.shape[0]
    count = np.zeros(n)
    top = int(edge[-1])
    leaf, br = np.zeros(top + 2), np.zeros(top + 2)
    b = 0
    for i in range(top + 1):
        while b < len(edge) - 1 and i > edge[b]:
            b += 1
        leaf[i], br[i] = rate[b, 0], rate[b, 1]
    leaf[top + 1] = 1.0
    size = 1 << 21
    qn, ql = np.zeros(size, np.int64), np.zeros(size, np.int64)
    head, tail = 0, 1
    qn[0] = 9                               # P
    count[9] = 1
    total, nb = 0, 0
    while head < tail and total < max_length:
        node, length = qn[head % size], ql[head % size] + step
        head += 1
        total += step
        if length > top:
            length = top + 1
        if not (total > min_length and np.random.random() < step * leaf[length]):
            u = np.random.random()
            j = 0
            while j < n - 1 and u > cum[j, node]:
                j += 1
            count[j] += 1
            qn[tail % size], ql[tail % size] = j, length
            tail += 1
        if np.random.random() < step * br[length]:
            nb += 1
            qn[tail % size], ql[tail % size] = node, length
            tail += 1
        if total > min_length and np.random.random() < step * scale ** (-shape) * shape * total ** (shape - 1):
            break
    return count, nb


def simulate(P, edge, rate, shape, scale, n_cells, rng, step=1):
    """Grown neurons, in steps of `step` um: the count of steps in each region, and the number of branches."""
    cum = np.cumsum(P, 0)
    seeds = rng.integers(0, 2 ** 31, n_cells)
    out = [_grow(cum, edge, rate, shape, scale, 10000, 1000000, int(s), step) for s in seeds]
    return pd.DataFrame([o[0] for o in out], columns=MARKOV), np.array([o[1] for o in out])


# ---------------------------------------------------------------- MouseLight

MOUSELIGHT = "https://ml-neuronbrowser.janelia.org/"


def _post(path, body):
    for k in range(6):                       # the site answers 502 now and then
        try:
            r = requests.post(MOUSELIGHT + path, json=body, timeout=300)
            r.raise_for_status()
            return r.json()
        except requests.RequestException:
            if k == 5:
                raise
            time.sleep(2 ** k)


def _swc_totals(name, text):
    a = np.array([l.split()[:7] for l in text.splitlines() if l and l[0] != "#"], float)
    order = {int(i): k for k, i in enumerate(a[:, 0])}
    p = np.array([order.get(int(q), -1) for q in a[:, 6]])
    k = np.flatnonzero(p >= 0)
    d = np.linalg.norm(a[k, 2:5] - a[p[k], 2:5], axis=1)
    axon = a[:, 1] == 2
    kids = np.bincount(p[k], minlength=len(a))
    return name, d.sum() / 1e4, d[axon[k]].sum() / 1e4, int(((kids > 1) & axon).sum())


def mouselight(workers=4, batch=20):
    """Length (cm) and axon branch nodes of every public MouseLight neuron, 20 per request (the site's export limit)."""
    area = [b["id"] for b in _post("graphql", {"query": "{brainAreas{id structureId}}"})["data"]["brainAreas"] if b["structureId"] == 997]
    pred = {"predicateType": "ANATOMICAL", "tracingIdsOrDOIs": [], "tracingIdsOrDOIsExactMatch": True, "tracingStructureIds": [],
            "nodeStructureIds": [], "operatorId": None, "amount": None, "brainAreaIds": area,
            "arbCenter": {"x": None, "y": None, "z": None}, "arbSize": None, "invert": False, "composition": 1}
    q = "query($context: SearchContext){searchNeurons(context: $context){totalCount neurons{idString} error{message}}}"
    r = _post("graphql", {"query": q, "variables": {"context": {"nonce": "a", "scope": 6, "ccfVersion": "CCFV30", "predicates": [pred]}}})
    ids = [n["idString"] for n in r["data"]["searchNeurons"]["neurons"]]

    def part(b):
        z = zipfile.ZipFile(io.BytesIO(base64.b64decode(_post("export", {"ids": b, "ccfVersion": 0, "format": 0})["contents"])))
        return [_swc_totals(i.filename[:-4], z.read(i).decode()) for i in z.infolist()]
    with ThreadPoolExecutor(workers) as ex:
        out = sum(ex.map(part, [ids[i:i + batch] for i in range(0, len(ids), batch)]), [])
    return pd.DataFrame(out, columns=["id", "cm", "axon_cm", "branches"])


# ---------------------------------------------------------------- a densely labelled brain (exaSPIM 744783)

DENSE = ("exaSPIM_744783_2025-04-08_16-41-13_flatfield-correction_2025-04-21_15-43-09_fusion_2025-08-01_16-16-19/")
DENSE_PATH = {"image": "fused.zarr/", "labels": "ccf_alignment/ccf_anno_to_sample/ccf_anno_in_sample_space.zarr/"}


def _chunk(root, meta, index):
    r = requests.get(root + "0/0/" + "/".join(map(str, index)), timeout=60)
    shape = meta["chunks"][2:]
    if r.status_code == 404:                 # an absent chunk is empty
        return np.zeros(shape, meta["dtype"])
    r.raise_for_status()
    return np.frombuffer(Blosc().decode(r.content), meta["dtype"]).reshape(shape)


def dense_volume(kind, level):
    """One level of the image or of the CCF labels in the sample's space (z, y, x)."""
    root = S3 + DENSE + DENSE_PATH[kind] + "%d/" % level
    meta = get(root + ".zarray").json()
    shape, size = meta["shape"][2:], meta["chunks"][2:]
    out = np.zeros(shape, meta["dtype"])
    for i in np.ndindex(*[-(-n // c) for n, c in zip(shape, size)]):
        cut = tuple(slice(a * c, min((a + 1) * c, n)) for a, c, n in zip(i, size, shape))
        out[cut] = _chunk(root, meta, i)[tuple(slice(0, x.stop - x.start) for x in cut)]
    return out


def dense_contrast(p, mask4):
    """The full-resolution block that holds voxel p of level 4: share of the region's voxels brighter than
    their surroundings (Gaussians of 0.7 and 4 voxels), and a projection over 8 planes."""
    root = S3 + DENSE + DENSE_PATH["image"] + "0/"
    meta = get(root + ".zarray").json()
    size = np.array(meta["chunks"][2:])
    i = (np.array(p) * 16 + 8) // size
    b = _chunk(root, meta, i).astype("f4")
    far = ndimage.gaussian_filter(b, 4)
    x = (ndimage.gaussian_filter(b, .7) - far) / np.maximum(far, 100)
    at = [np.minimum((k * c + np.arange(c)) // 16, n - 1) for k, c, n in zip(i, size, mask4.shape)]
    m = mask4[np.ix_(*at)] & (far > 100)
    return {t: float((x[m] > t).mean()) for t in (.2, .3, .5)}, b[60:68].max(0)
