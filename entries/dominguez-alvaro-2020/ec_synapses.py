"""Load the synapse tables of EBRAINS dataset 3GMJ-FEZ (version v1) and measure them as the paper does.

Paper: Dominguez-Alvaro et al. (2020), Cerebral Cortex, doi:10.1093/cercor/bhaa233.

Where each parameter comes from:
- SHRINK: the paper's shrinkage factors (Methods, Three-Dimensional Electron Microscopy, last paragraph; claims file,
  header point 1). A corrected value is the deposited one divided by its factor.
- Voxels of 5 x 5 x 20 nm and images of 2048 x 1536 pixels: Methods, Three-Dimensional Electron Microscopy.
- SHAPES, TARGETS: the Spanish tags of the tables, read as the four shapes and the targets of the paper (Methods,
  Synaptic Three-Dimensional Analysis). The dataset does not define them.
- "shaft terminal" (four synapses) is counted as a spiny shaft: Supplementary Table 4 has 94 AS and 18 SS on spiny
  shafts in layer III of AB1, which are the tables' "shaft espinoso" plus "shaft terminal" there.
- A synapse with no target tag is put on a spine head when its note, or its partner's, says it shares the spine of a
  synapse tagged "head", or when its note says "dos cabezas" (two heads). An assumption; `target_tag` keeps the tag.
- "dos cabezas (N)" (two heads) comes in pairs of synapses that name each other: read as one spine with two heads and
  a synapse on each, so the two stay on separate heads in `spine_heads`. An assumption; `join_two_heads` undoes it.
- csr_test: 99 simulations and 0 to 2000 nm are the paper's (Supplementary Figure 2), as in the claim's criterion.
  Steps of 20 nm, a 300 nm grid for F, 100 directions for the isotropic correction of K and 199 further simulations
  for the null of the envelope test are standard choices that set precision only.
- distance_cdfs, fgk: the estimators spatstat offers for 3D patterns (F3est, G3est, K3est), written again here in
  Python because the locked environment has no R.
- methods_test: Shapiro-Wilk and Levene's tests at 0.05, standard choices; the paper names no test of normality or of
  homoscedasticity (Methods, Statistical Analysis, which gives the rule).
"""
import io
import re
import time
import urllib.parse
import zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
import pypdf
import requests
from scipy import stats
from scipy.spatial import cKDTree

KG_ID = "21541277-0595-4aae-bd40-924fe70c83e8"
PROXY = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
VERSION = "v1"  # doi 10.25493/3GMJ-FEZ, dataset 3gmj-fez, the only version
SHRINK = {"volume": 0.90, "area": 0.93, "perimeter": 0.97}
SHAPES = {"macular": "macular", "perforada": "perforated", "herradura": "horseshoe", "fragmentada": "fragmented"}
TARGETS = {"head": "head", "neck": "neck", "shaft": "aspiny shaft", "shaft espinoso": "spiny shaft",
           "unknown": "unknown", "shaft terminal": "terminal shaft"}
TWO_HEADS = re.compile(r"^dos cabezas\s*\(([\d,]+)\)$")
SHARE = re.compile(r"^co[m,]par\w*\s+(?:esp?ina\s+)?con\s+(a?simetric[as])\s+(\d+)$")


def _retry(call, attempts=8):
    """The proxy sometimes answers 500 ("Error accessing KG"); wait and ask again."""
    for k in range(attempts):
        try:
            return call()
        except Exception:
            if k == attempts - 1:
                raise
            time.sleep(min(2 ** k, 30))


def list_files():
    objects = _retry(lambda: requests.get(PROXY + "?limit=500", timeout=60).json()["objects"])
    return {o["name"]: o["bytes"] for o in objects if o["bytes"]}


def read_bytes(name):
    def call():
        with fsspec.open(PROXY + "/" + urllib.parse.quote(name), "rb") as f:
            return f.read()
    return _retry(call)


def descriptor_sentences(word):
    """Sentences of the dataset's own descriptor (a PDF in the dataset) that contain a word."""
    name = next(f for f in list_files() if f.endswith(".pdf") and "Descriptor" in f)
    text = " ".join(p.extract_text() for p in pypdf.PdfReader(io.BytesIO(read_bytes(name))).pages)
    return name, [s for s in re.split(r"(?<=[.:])\s+", re.sub(r"\s+", " ", text)) if word in s]


def _tags(text):
    parts = [] if pd.isna(text) else [p.strip() for p in str(text).split(";")]
    shape = [SHAPES[p] for p in parts if p in SHAPES]
    target = [TARGETS[p] for p in parts if p in TARGETS]
    share = [("AS" if m[1].startswith("a") else "SS", int(m[2])) for m in map(SHARE.match, parts) if m]
    other = [p for p in parts if p not in SHAPES and p not in TARGETS and not SHARE.match(p)]
    return {"psd": shape[0] if len(shape) == 1 else None, "target": target[0] if len(target) == 1 else None,
            "n_shape": len(shape), "n_target": len(target), "share": share, "other": other}


def _table(raw, stack):
    rows = []
    for sheet, t in pd.read_excel(io.BytesIO(raw), sheet_name=None, engine="calamine").items():
        if ">" not in sheet:
            continue
        t = t.rename(columns={c: c.replace("SAS ", "") for c in t.columns})
        t["type"] = {"Asymmetric": "AS", "Symmetric": "SS"}[sheet.split(">")[1]]
        rows.append(t)
    t = pd.concat(rows, ignore_index=True)
    return t.assign(**stack)


def _frame(raw):
    text = raw.decode("latin1")
    vol = [float(v) / 1e9 for v in re.findall(r"([\d.]+) nm.{0,2}\u00b3", text)]
    margin = {k.lower(): float(v) for k, v in re.findall(r"(Left|Top|Right|Bottom|Front|Back) ([\d.]+) nm", text)}
    return {"kind": re.search(r"Type: (\w+)", text)[1], "image": re.search(r"Stack: (\S+)", text)[1],
            "voxels": int(re.search(r"(\d+) voxel", text)[1]), "total": vol[0], "inclusion": vol[1],
            "exclusion": vol[2], **margin}


def load():
    files = list_files()
    small = [f for f in files if f.endswith((".xls", ".txt"))]
    with ThreadPoolExecutor(12) as pool:
        raw = dict(zip(small, pool.map(read_bytes, small)))
    size, space, frames = [], [], []
    for name in small:
        layer, case, folder, base = name.split("/")
        stack = {"layer": {"EC_Layer2": "II", "EC_Layer3": "III"}[layer], "case": case, "sid": folder}
        if name.endswith(".txt"):
            frames.append({**stack, "file": base, **_frame(raw[name])})
        else:
            (space if "spacial" in base else size).append(_table(raw[name], stack))
    size = pd.concat(size, ignore_index=True)
    space = pd.concat(space, ignore_index=True)
    key = ["layer", "case", "sid", "type", "Name"]
    syn = size.merge(space.rename(columns={"Inc. Global CF": "in_orthogonal"}), on=key, how="outer", validate="1:1",
                     indicator=True)
    syn = syn.rename(columns={"Inc. Global CF": "in_cf", "Name": "name", "Area": "area", "Perimeter": "perimeter",
                              "Centroid X": "x", "Centroid Y": "y", "Centroid Z": "z"})
    syn["area_text"] = syn.area.where(pd.to_numeric(syn.area, errors="coerce").isna())
    for c in ["area", "perimeter", "x", "y", "z"]:
        syn[c] = pd.to_numeric(syn[c], errors="coerce")
    syn["number"] = syn.name.str.extract(r"(\d+)\s*$")[0].astype(float)
    syn = pd.concat([syn, pd.DataFrame([_tags(t) for t in syn.Tags], index=syn.index)], axis=1)
    return syn, pd.DataFrame(frames)


def add_targets(syn):
    """Add `target` (the tag, or a spine head where a note says so) and `element` (head, neck or shaft)."""
    syn = syn.rename(columns={"target": "target_tag"})
    target = syn.target_tag.copy()
    number = {(a, int(b)): i for a, b, i in zip(syn.sid, syn.number, syn.index)}
    for i in syn.index:
        linked = [number.get((syn.sid[i], n)) for _, n in syn.share[i]]
        for a, b in [(i, k) for k in linked if k is not None] + [(k, i) for k in linked if k is not None]:
            if pd.isna(syn.target_tag[a]) and syn.target_tag[b] == "head":
                target[a] = "head"
        if pd.isna(syn.target_tag[i]) and any(o.startswith("dos cabezas") for o in syn.other[i]):
            target[i] = "head"
    syn["target"] = target.replace({"terminal shaft": "spiny shaft"})
    syn["element"] = syn.target.map({"head": "head", "neck": "neck", "spiny shaft": "shaft", "aspiny shaft": "shaft"})
    tag = syn.target_tag.replace({"terminal shaft": "spiny shaft"})
    syn["element_tag"] = tag.map({"head": "head", "neck": "neck", "spiny shaft": "shaft", "aspiny shaft": "shaft"})
    return syn


def note_links(syn):
    """Every synapse named in a note, one row per naming: "shares" (a spine) or "two heads"."""
    number = {(a, int(b)): i for a, b, i in zip(syn.sid, syn.number, syn.index)}
    named = {i: {"shares": [n for _, n in syn.share[i]],
                 "two heads": [int(n) for o in syn.other[i] if TWO_HEADS.match(o) for n in TWO_HEADS.match(o)[1].split(",")]}
             for i in syn.index}
    rows = []
    for i, notes in named.items():
        for note, others in notes.items():
            for n in others:
                k = number.get((syn.sid[i], n))
                rows.append({"note": note, "sid": syn.sid[i], "i": i, "name": syn.name[i], "in_cf": syn.in_cf[i] == 1, "names": n, "k": k,
                             "partner exists": k is not None, "partner in CF": k is not None and syn.in_cf[k] == 1,
                             "partner on head": k is not None and syn.element[k] == "head",
                             "named back": k is not None and int(syn.number[i]) in named[k][note]})
    return pd.DataFrame(rows)


def spine_heads(syn, partners_outside, join_two_heads=False):
    """One row per spine head with a synapse in the counting frame: its numbers of AS and SS.

    Synapses whose notes name each other ("comparte espina con ...") are on one head. With partners_outside, synapses
    outside the frame that share the head are counted too. With join_two_heads, the two heads of one spine ("dos
    cabezas (N)") are counted as one.
    """
    use = syn[(syn.in_cf == 1) & (syn.element == "head")] if not partners_outside else syn[syn.element == "head"]
    parent = {i: i for i in use.index}
    number = {(a, int(b)): i for a, b, i in zip(use.sid, use.number, use.index)}

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for i in use.index:
        for _, n in use.share[i]:
            k = number.get((use.sid[i], n))
            if k is not None:
                parent[root(i)] = root(k)
    if join_two_heads:
        for i, k in note_links(syn).query("note == 'two heads' and `partner exists`")[["i", "k"]].astype(int).to_numpy():
            if i in parent and k in parent:
                parent[root(i)] = root(k)
    head = pd.Series({i: root(i) for i in use.index})
    out = pd.DataFrame({"layer": use.layer.groupby(head).first(), "case": use.case.groupby(head).first(),
                        "AS": (use.type == "AS").groupby(head).sum(), "SS": (use.type == "SS").groupby(head).sum(),
                        "counted": (use.in_cf == 1).groupby(head).sum()})
    return out[out.counted > 0]


def methods_test(groups):
    """The test the Methods' rule picks for these groups, and its P: parametric when normality and equal variance hold.

    Groups of one value are kept in the test and left out of the two checks, and groups of two out of Shapiro-Wilk's.
    """
    groups = [np.asarray(g, float)[np.isfinite(np.asarray(g, float))] for g in groups]
    normal = min(stats.shapiro(g).pvalue for g in groups if len(g) > 2)
    equal = stats.levene(*[g for g in groups if len(g) > 1]).pvalue
    parametric = normal >= 0.05 and equal >= 0.05
    if len(groups) == 2:
        p = {True: stats.ttest_ind(*groups).pvalue, False: stats.mannwhitneyu(*groups, alternative="two-sided").pvalue}
        names = {True: "t-test", False: "Mann-Whitney"}
    else:
        p = {True: stats.f_oneway(*groups).pvalue, False: stats.kruskal(*groups).pvalue}
        names = {True: "ANOVA", False: "Kruskal-Wallis"}
    return {"Shapiro P": normal, "Levene P": equal, "rule picks": names[parametric], "P": p[parametric]}


def seg_synapses(name):
    """Number and type of every synapse in an EspINA .seg archive (its content.dot, read with range requests)."""
    def call():
        with fsspec.open(PROXY + "/" + urllib.parse.quote(name), "rb", block_size=2**18) as f:
            with zipfile.ZipFile(f) as z:
                return z.read("content.dot").decode("latin1")
    kinds = {"Asymmetric": "AS", "Symmetric": "SS"}
    found = re.findall(r"^Number=(\d+);[^\n]*?Category=Synapse/(\w+);", _retry(call), flags=re.M)
    return {int(n): kinds.get(k, k) for n, k in found}


def distance_cdfs(d, b, box, r):
    """Edge-corrected distribution of distances d, with b the distance to the box's faces.

    rs reduced sample, km Kaplan-Meier, han Hanisch (for F, the Chiu-Stoyan estimator of the same form).
    """
    at_risk_b = np.sort(b)
    n_b = len(b) - np.searchsorted(at_risk_b, r, side="left")
    edge = np.append(r, np.inf)
    # points with d <= r and b >= r, from a two-way histogram on the grid of r
    i, j = np.searchsorted(r, d, side="left"), np.searchsorted(r, b, side="right")
    diff = np.zeros(len(r) + 1)
    ok = j > i
    np.add.at(diff, i[ok], 1)
    np.add.at(diff, j[ok], -1)
    with np.errstate(divide="ignore", invalid="ignore"):
        rs = np.where(n_b > 0, np.cumsum(diff)[:-1] / n_b, np.nan)
        obs, seen = np.minimum(d, b), d <= b
        n_obs = len(d) - np.searchsorted(np.sort(obs), edge[:-1], side="right")
        deaths = np.bincount(np.searchsorted(r, obs[seen], side="left"), minlength=len(r) + 1)[: len(r)]
        risk = np.append(len(d), n_obs[:-1])
        km = 1 - np.cumprod(np.where(risk > 0, 1 - deaths / np.maximum(risk, 1), 1.0))
        eroded = np.prod(np.clip(np.asarray(box) - 2 * d[seen, None], 1e-9, None), axis=1)
        w = np.bincount(np.searchsorted(r, d[seen], side="left"), 1 / eroded, minlength=len(r) + 1)
        han = np.cumsum(w)[: len(r)] / w.sum()
    return {"rs": rs, "km": km, "han": han}


def sphere_directions(n=100):
    k = np.arange(n) + 0.5
    polar, turn = np.arccos(1 - 2 * k / n), np.pi * (1 + 5**0.5) * k
    return np.c_[np.cos(turn) * np.sin(polar), np.sin(turn) * np.sin(polar), np.cos(polar)]


class Window:
    """The volume a point pattern is studied in: one rectangle per 20 nm slice, all of the same size.

    A box is the case where the rectangles do not move. In an aligned stack they shift from slice to slice.
    """

    def __init__(self, x0, y0, size, dz=20.0):
        self.x0, self.y0, self.dz = np.asarray(x0, float), np.asarray(y0, float), dz
        self.size = np.array([size[0], size[1], len(self.x0) * dz], float)
        self.is_box = np.ptp(self.x0) == 0 and np.ptp(self.y0) == 0
        self.volume = self.size.prod()
        self.low = np.array([self.x0.min(), self.y0.min(), 0.0])
        self.high = np.array([self.x0.max() + size[0], self.y0.max() + size[1], self.size[2]])

    @classmethod
    def box(cls, sides, dz=20.0):
        w = cls(np.zeros(max(int(round(sides[2] / dz)), 1)), np.zeros(max(int(round(sides[2] / dz)), 1)), sides[:2], dz)
        w.size, w.high = np.array(sides, float), np.array(sides, float)
        w.volume = w.size.prod()
        return w

    def local(self, p):
        """Coordinates of p relative to the corner of its own slice."""
        k = np.clip((p[..., 2] / self.dz).astype(int), 0, len(self.x0) - 1)
        q = p.copy()
        q[..., 0] -= self.x0[k]
        q[..., 1] -= self.y0[k]
        return q

    def border(self, p):
        """Distance to the nearest face, measured within the slice and along z (negative outside)."""
        q = self.local(p)
        return np.minimum(q, self.size - q).min(-1)

    def sample(self, n, rng):
        z = rng.uniform(0, self.size[2], n)
        q = np.c_[rng.uniform(0, self.size[0], n), rng.uniform(0, self.size[1], n), z]
        k = np.clip((z / self.dz).astype(int), 0, len(self.x0) - 1)
        q[:, 0] += self.x0[k]
        q[:, 1] += self.y0[k]
        return q

    def overlap(self, delta):
        """Volume of the window that stays inside it after a shift by delta (translation correction)."""
        if self.is_box:
            return np.prod(self.size - np.abs(delta), axis=1)
        d = np.where(delta[:, 2:3] < 0, -delta, delta)
        out, n = np.zeros(len(d)), len(self.x0)
        lag = np.rint(d[:, 2] / self.dz).astype(int)
        for m in np.unique(lag):
            if m >= n:
                continue
            j = lag == m
            gx = self.size[0] - np.abs(self.x0[: n - m] - self.x0[m:] + d[j, 0:1])
            gy = self.size[1] - np.abs(self.y0[: n - m] - self.y0[m:] + d[j, 1:2])
            out[j] = (np.clip(gx, 0, None) * np.clip(gy, 0, None)).sum(1) * self.dz
        return np.maximum(out, self.volume * 1e-3)

    def grid(self, spacing):
        axes = [np.arange(a + spacing / 2, b, spacing) for a, b in zip(self.low, self.high)]
        g = np.stack(np.meshgrid(*axes, indexing="ij"), -1).reshape(-1, 3)
        return g[self.border(g) >= 0]


def fgk(p, window, r, grid, grid_border, dirs):
    """F, G and K of the points p in a window, each under every edge correction."""
    tree, n, volume = cKDTree(p), len(p), window.volume
    out = {}
    for k, v in distance_cdfs(tree.query(grid)[0], grid_border, window.size, r).items():
        out["F", k] = v
    for k, v in distance_cdfs(tree.query(p, k=2)[0][:, 1], window.border(p), window.size, r).items():
        out["G", k] = v
    pairs = tree.query_pairs(r[-1], output_type="ndarray")
    delta = p[pairs[:, 1]] - p[pairs[:, 0]]
    dist = np.sqrt((delta**2).sum(1))
    where = np.searchsorted(r, dist, side="left")
    scale = volume**2 / (n * (n - 1))
    iso = np.zeros(len(dist))
    for side in (0, 1):
        ends = p[pairs[:, side], None, :] + dist[:, None, None] * dirs[None]
        iso += 1 / np.maximum((window.border(ends) >= 0).mean(1), 1 / len(dirs)) / volume
    for k, w in (("trans", 2 / window.overlap(delta)), ("iso", iso)):
        out["K", k] = scale * np.cumsum(np.bincount(where, w, minlength=len(r) + 1))[: len(r)]
    return out


def csr_test(points, window, seed, n_envelope=99, n_check=199, r=np.arange(0, 2001, 20.0), spacing=300.0):
    """Compare F, G and K of the points with the envelope of Poisson simulations in the same window."""
    rng = np.random.default_rng(seed)
    grid, dirs = window.grid(spacing), sphere_directions()
    grid_border = window.border(grid)
    observed = fgk(points, window, r, grid, grid_border, dirs)
    sims = [fgk(window.sample(max(rng.poisson(len(points)), 2), rng), window, r, grid, grid_border, dirs)
            for _ in range(n_envelope + n_check)]
    out = {}
    for key, obs in observed.items():
        s = np.array([x[key] for x in sims])
        low, high = np.nanmin(s[:n_envelope], 0), np.nanmax(s[:n_envelope], 0)

        def share(f):
            use = (r > 0) & np.isfinite(f) & np.isfinite(low) & np.isfinite(high)
            if key[0] == "G":
                use &= f > 0  # the dead space, where synapses cannot overlap
            return np.mean((f < low)[use]), np.mean((f > high)[use])

        below, above = share(obs)
        check = np.array([sum(share(x)) for x in s[n_envelope:]])
        out[key] = {"share_out": below + above, "below": below, "above": above, "limit": np.quantile(check, 0.95),
                    "sim_shares": check, "observed": obs, "low": low, "high": high}
    return out


def _voxels(stack_total, inclusion, margins, reach):
    """The one set of whole numbers of voxels (x, y, slices) that gives both volumes of an orthogonal frame."""
    found = []
    for nz in range(int(reach[2] / 20), 340):
        if stack_total % nz:
            continue
        plane = stack_total // nz
        for nx in range(int(reach[0] / 5), 3200):
            if plane % nx == 0 and plane // nx >= reach[1] / 5:
                n = np.array([nx, plane // nx, nz])
                if round(np.prod(n - margins)) == inclusion:
                    found.append(n)
    if len(found) != 1:
        raise ValueError(f"{len(found)} solutions")
    return found[0]


def box_geometry(syn, frames):
    """Sides of each stack's enclosing box and origin and sides of its orthogonal counting frame, in nm.

    The frame files give volumes and margins, not sides. Voxels are 5 x 5 x 20 nm (Methods, Three-Dimensional
    Electron Microscopy), and the sides follow from the two volumes, as whole numbers of voxels.
    """
    rows = []
    for sid, o in frames[frames.kind == "Orthogonal"].set_index("sid").iterrows():
        margins = np.array([(o.left + o.right) / 5, (o.top + o.bottom) / 5, (o.front + o.back) / 20])
        reach = syn.loc[syn.sid == sid, ["x", "y", "z"]].max().to_numpy()
        n = _voxels(o.voxels, round(o.inclusion * 1e9 / 500), margins, reach)
        side, inner = n * [5, 5, 20], (n - margins) * [5, 5, 20]
        rows.append(dict(zip(["sid", "sections", "wx", "wy", "wz", "ox", "oy", "oz", "bx", "by", "bz"],
                             [sid, n[2], *side, o.left, o.top, o.front, *inner])))
    return pd.DataFrame(rows).set_index("sid")


def slice_outlines(names):
    """Imaged rectangle of every slice of a stack (x0, y0, x1, y1 in nm), as EspINA stored it in a .seg archive."""
    for name in names:
        def call():
            with fsspec.open(PROXY + "/" + urllib.parse.quote(name), "rb", block_size=2**18) as f:
                with zipfile.ZipFile(f) as z:
                    member = [m for m in z.namelist() if "ChannelEdges" in m]
                    return z.read(member[0]) if member else None
        raw = _retry(call)
        if raw is None:
            continue
        head = re.search(rb"POINTS (\d+) (float|double)\n", raw)
        if head is None:
            continue
        p = np.frombuffer(raw, ">f4" if head[2] == b"float" else ">f8", 3 * int(head[1]), head.end()).reshape(-1, 4, 3)
        return np.c_[p[:, :, 0].min(1), p[:, :, 1].min(1), p[:, :, 0].max(1), p[:, :, 1].max(1)].astype(float)
    return None


def spatial_points(syn, geometry, sid, reading, outline=None):
    """Points and window of one stack under one reading.

    enclosing  every synapse, in the box that encloses the aligned stack (with its blank borders)
    imaged     every synapse, in the volume that was imaged (the slices as they were shifted by the alignment)
    frame      every synapse whose centroid lies in the box of the orthogonal counting frame
    flagged    of those, the ones the files flag as counted by that frame
    """
    s, g = syn[syn.sid == sid], geometry.loc[sid]
    p = s[["x", "y", "z"]].to_numpy(float)
    if reading == "enclosing":
        return p, Window.box(g[["wx", "wy", "wz"]].to_numpy(float))
    if reading == "imaged":
        w = Window(outline[:, 0], outline[:, 1], np.median(outline[:, 2:] - outline[:, :2], axis=0))
        return p[w.border(p) >= 0], w
    origin, box = g[["ox", "oy", "oz"]].to_numpy(float), g[["bx", "by", "bz"]].to_numpy(float)
    inside = ((p > origin) & (p < origin + box)).all(1)
    if reading == "flagged":
        inside &= (s.in_orthogonal == 1).to_numpy()
    return p[inside] - origin, Window.box(box)


def _csr_job(job):
    key, points, window, seed = job
    return key, csr_test(points, window, seed)


def csr_all(jobs, workers=4):
    """Run csr_test on (key, points, window, seed) jobs in parallel; the numbers do not depend on `workers`."""
    with ProcessPoolExecutor(workers) as pool:
        return dict(pool.map(_csr_job, jobs))
