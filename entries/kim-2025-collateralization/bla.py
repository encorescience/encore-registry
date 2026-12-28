"""Loading and measures for DANDI:001514 (Kim et al. 2025, BLA collaterals), streamed from the archive.

Where each choice comes from
- Groups, strategies, tracers: the dataset's README, which agrees with Tables S2 and S3.
- Axon measure: Methods, Imaging: ImageJ "detects linear structures (labeled fibers) and yields binary images
  of fluorescent labeling with the background fluorescence excluded". The function and threshold are not given.
  ASSUMPTION: a bright-ridge filter (largest negative Hessian eigenvalue, sigma 1.5 pixels), as contrast against
  the section's background, above RIDGE_K times the rat's noise; pixels above DENSE times the background also count,
  since a solid plexus has no ridges.
- Noise and background: ASSUMPTION. Noise is the 20th percentile, over all regions of a rat on both sides, of
  the median absolute deviation of the ridge contrast. The other hemisphere is not used as a reference by itself,
  since several rats are labelled on both sides.
- Regions: circles placed by eye (placements.py), an ASSUMPTION; the paper gives levels but no outlines.
- Stria terminalis in the CeA: traced by eye on the bundle (placements.STRIA), an ASSUMPTION; the first run's strip is kept
  as a variant.
- Weighting: legend of Figure 3 and Methods, Imaging; the readings are those of the claims file.
- Bodies in the thalamus: ASSUMPTION (bodies(), thal_bodies()); the count depends on the crop the detector is given, as its
  background and noise come from it. Both crops tried are shown in the notebook.
- Cells: Methods, Imaging, paragraph 2, says nothing on detection. ASSUMPTION: blobs at soma scale (difference of
  Gaussians, 4 and 12 um) above CELL_K times the noise; two tracers share a cell when their blobs are mutual
  nearest neighbours within 7.5 um (half a soma). The distance was fixed before overlaps were counted. CELL_K was 5 in
  the first run. After verification round 1 the detector was measured against cells marked by eye (placements.MARKS,
  validate()) and the best of the three thresholds declared in the first run, 8, became the main one. That choice used
  the marks only, though the overlaps at 8 had been printed as a variant in the first run. 5 is kept as the looser threshold, 12 and 16 are shown as stricter ones.
"""
import functools
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np
import requests
import tifffile
from scipy import ndimage as ndi
from skimage.draw import polygon2mask

import placements

DANDISET, VERSION = "001514", "0.250712.1457"
API = "https://api.dandiarchive.org/api"
RIDGE_K = 5.0          # assumption; 3.5 and 8 are shown
CELL_K = 8.0           # assumption, chosen on cells marked by eye; the others of CELL_KS are shown
KS = (3.5, 5.0, 8.0)     # fibre thresholds
CELL_KS = (3.5, 5.0, 8.0, 12.0, 16.0)
DENSE = 2.5            # assumption: pixels this many times the background are fibre (solid plexus has no ridges)
GLASS = 0.3            # assumption: pixels under this share of the rat's typical tissue brightness are bare glass
FLUO_UM = 1.887        # sidecar PixelSize; the slides stored at a third of the size have 3 x this
REGIONS = ["OT", "NLOT", "IPAC", "AIC", "Cl", "PL", "IL", "CeA", "dStr", "nAc", "BNST-L", "BNST-M", "VMH", "MD",
           "LH", "vHip", "vSBC", "Ent-L"]                       # the 18, in the order of the Figure 3 legend
TARGETS = ["OT", "NLOT", "IPAC", "Cl", "nAc", "dStr", "BNST-L"]  # first stream (Results; claims file)
UNLABELED = ["Ent-L", "vHip", "vSBC", "VMH"]
GROUPS = ["mPFC", "AIC", "dStr", "VMH", "vSBC"]
FIRST = GROUPS[:3]
RATS = {  # README of the dataset: (retro-AAV site, strategy)
    "sub-CL5": ("AIC", 1), "sub-OU23A9": ("AIC", 1), "sub-OU23I2": ("AIC", 2), "sub-OU23I3": ("AIC", 2),
    "sub-123": ("mPFC", 1), "sub-AD24": ("mPFC", 1), "sub-ATI3": ("mPFC", 2), "sub-ATImPFC1": ("mPFC", 2),
    "sub-100": ("dStr", 1), "sub-OU23A5": ("dStr", 1), "sub-OU23A7": ("dStr", 1), "sub-OU23A10": ("dStr", 1),
    "sub-IH23R21": ("dStr", 2), "sub-IH23R24": ("dStr", 2),
    "sub-IH23R34": ("VMH", 1), "sub-IH23R37": ("VMH", 1), "sub-OU24I8": ("VMH", 2),
    "sub-IH23R36": ("vSBC", 1), "sub-OU24A12": ("vSBC", 1), "sub-OU24A2": ("vSBC", 1)}
TRACERS = {  # README and Table S3: target by channel (FB blue, RR red, CTB white)
    "sub-IH23R26": dict(FB="nAc", RR="NLOT", CTB="mPFC"), "sub-IH23R29": dict(FB="mPFC", RR="nAc", CTB="NLOT"),
    "sub-IH23R31": dict(FB="dStr", RR="NLOT", CTB="mPFC"), "sub-IH23R32": dict(FB="dStr", RR="NLOT", CTB="mPFC"),
    "sub-OU24R9": dict(FB="mPFC", RR="nAc", CTB="IPAC"), "sub-IH23R13": dict(FB="nAc", RR="IPAC", CTB="mPFC"),
    "sub-OU24R17": dict(FB="BNST", RR="VMH", CTB="CeA"), "sub-OU24R12": dict(FB="BNST", RR="VMH"),
    "sub-OU24R10": dict(FB="BNST", CTB="CeA")}


# ---------------------------------------------------------------- streaming
@functools.lru_cache(1)
def assets():
    out, url = {}, f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    while url:
        for k in range(6):
            r = requests.get(url, timeout=60)
            if r.ok:
                break
            time.sleep(2 + k)
        r.raise_for_status()
        out.update({a["path"].split("/")[-1]: a for a in r.json()["results"]})
        url = r.json()["next"]
    return out


_local = threading.local()


def fetch(name, start, stop):
    """Bytes start to stop of a file, by an HTTP range request."""
    assert 0 <= start < stop, (name, start, stop)
    if not hasattr(_local, "s"):
        _local.s = requests.Session()
    b = assets()[name]["blob"]
    url = f"https://dandiarchive.s3.amazonaws.com/blobs/{b[:3]}/{b[3:6]}/{b}"
    for k in range(6):
        try:
            r = _local.s.get(url, headers={"Range": f"bytes={start}-{stop - 1}"}, timeout=120)
            if r.status_code == 206 and len(r.content) == stop - start:
                return r.content
            err = IOError(f"{name}: status {r.status_code}, {len(r.content)} bytes")
        except requests.RequestException as e:
            err = e
        time.sleep(1 + k)
    raise err


def text(name):
    return fetch(name, 0, assets()[name]["size"]).decode()


class _Remote:
    """A seekable read-only file over fetch(), for the TIFF header."""

    def __init__(self, name):
        self.name, self.size, self.pos, self.cache = name, assets()[name]["size"], 0, {}

    def seek(self, p, w=0):
        self.pos = p + (0, self.pos, self.size)[w]
        return self.pos

    def tell(self):
        return self.pos

    def read(self, n=-1):
        n = self.size - self.pos if n < 0 else min(n, self.size - self.pos)
        out = b""
        while len(out) < n:
            b, off = divmod(self.pos, 65536)
            if b not in self.cache:
                self.cache[b] = fetch(self.name, b * 65536, min(self.size, (b + 1) * 65536))
            c = self.cache[b][off:off + n - len(out)]
            out, self.pos = out + c, self.pos + len(c)
        return out

    def seekable(self):
        return True

    def readable(self):
        return True

    def close(self):
        pass


@functools.lru_cache(None)
def header(name):
    p = tifffile.TiffFile(_Remote(name)).pages[0]
    h, w = p.shape[:2]
    res = p.tags["XResolution"].value
    return dict(h=h, w=w, c=p.shape[2], dtype=np.dtype("<u2" if p.dtype == np.uint16 else "u1"),
                off=int(p.dataoffsets[0]), compression=int(p.compression), planar=int(p.planarconfig),
                xres=res[0] / res[1], description=p.description or "", big=p.parent.byteorder == ">")


def rows(name, y0, y1, x0=0, x1=None):
    """Rows y0:y1 (native pixels) of the brightest colour channel, as float32."""
    h = header(name)
    assert h["compression"] == 1 and h["planar"] == 1
    y0, y1 = max(0, y0), min(h["h"], y1)
    rb = h["w"] * h["c"] * h["dtype"].itemsize
    dt = h["dtype"].newbyteorder(">") if h["big"] else h["dtype"]
    a = np.frombuffer(fetch(name, h["off"] + y0 * rb, h["off"] + y1 * rb), dt).reshape(y1 - y0, h["w"], h["c"])
    return a[:, max(0, x0):x1, :3].max(-1).astype(np.float32)


def slide(rat, s):
    return f"{rat}_sample-{s}_FLUO.tif"


def fluo_um(name):
    """Micrometres per pixel. Slides under 12000 pixels wide are a third of the size of the others (see the
    data check in the notebook)."""
    return FLUO_UM * (3 if header(name)["w"] < 12000 else 1)


# ---------------------------------------------------------------- placements
def _pt(s):
    return tuple(float(v) for v in s.split(","))


def axon_places(rat):
    """List of dicts: name, slide, points (um)."""
    out = []
    for line in placements.AXON[rat].strip().splitlines():
        f = line.split()
        name = {"BNSTdM": "BNST-M", "EntL": "Ent-L"}.get(f[0], f[0])
        if name == "st" or name[0] == "p":
            out.append(dict(name=name, slide=f[1], poly=[_pt(p) for p in f[2:]]))
        elif name[0] == "t":
            out.append(dict(name=name, slide=f[1], c=_pt(f[2]), r=float(f[3])))
        else:
            out.append(dict(name=name, slide=f[1], c=_pt(f[2]), m=_pt(f[3]), r=float(f[4])))
    return out


def fields():
    out = []
    for line in placements.FIELDS.strip().splitlines():
        head, *polys = [p.strip() for p in line.split("|")]
        rat, field, level = head.split()
        nuc = {p.split()[0]: np.array([_pt(q) for q in p.split()[1:]]) * 8 for p in polys}
        out.append(dict(rat=rat, field=field, level=level, nuclei=nuc))
    three = {ln.split()[0]: ln.split()[1:] for ln in placements.THREE.strip().splitlines()}
    for f in out:
        f["three"] = f["field"] in three[f["rat"]]
    return out


# ---------------------------------------------------------------- axons
def ridge(g, sigma=1.5):
    """Bright-ridge strength: minus the smaller Hessian eigenvalue, times sigma squared, floored at 0."""
    yy = ndi.gaussian_filter(g, sigma, order=(2, 0))
    xx = ndi.gaussian_filter(g, sigma, order=(0, 2))
    xy = ndi.gaussian_filter(g, sigma, order=(1, 1))
    lam = (yy + xx) / 2 - np.sqrt(((yy - xx) / 2) ** 2 + xy ** 2)
    return np.maximum(-lam, 0) * sigma ** 2


def crop(name, c, half, um):
    x, y = c[0] / um, c[1] / um
    h = int(np.ceil(half / um))
    x0, y0 = int(round(x)) - h, int(round(y)) - h
    H = header(name)
    if y0 >= H["h"] or x0 >= H["w"] or y0 + 2 * h <= 0 or x0 + 2 * h <= 0:
        return None, None
    g = rows(name, y0, y0 + 2 * h + 1, x0, max(0, x0) + 2 * h + 1 + min(0, x0))
    yy, xx = np.mgrid[:g.shape[0], :g.shape[1]]
    return g, ((xx + max(0, x0)) * um, (yy + max(0, y0)) * um)


def seg_dist(X, Y, pts):
    """Distance of each pixel to a polyline."""
    d = np.full(X.shape, np.inf)
    for (ax, ay), (bx, by) in zip(pts[:-1], pts[1:]):
        t = np.clip(((X - ax) * (bx - ax) + (Y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1)
        d = np.minimum(d, np.hypot(X - ax - t * (bx - ax), Y - ay - t * (by - ay)))
    return d


def _axon_rat(a):
    rat, coarse, tissue, first_mirrors = a
    places = [p for p in axon_places(rat) if "m" in p]
    if first_mirrors:
        old = placements.FIRST_MIRRORS[rat]
        places = [dict(p, m=old.get(p["name"], p["m"])) for p in places]
    jobs = [(p, side) for p in places for side in ("c", "m")]

    def load(j):
        p, side = j
        n = slide(rat, p["slide"])
        um = fluo_um(n)
        g, xy = crop(n, p[side], p["r"] + 40, um)
        if g is None:
            return None
        if coarse and um < 3:
            q = (g.shape[0] // 3 * 3, g.shape[1] // 3 * 3)
            b = lambda v: v[:q[0], :q[1]].reshape(q[0] // 3, 3, q[1] // 3, 3).mean((1, 3))
            g, xy, um = b(g), (b(xy[0]), b(xy[1])), um * 3
        return g, xy, um, 60000 if header(n)["dtype"].itemsize == 2 else 250
    with ThreadPoolExecutor(8) as ex:
        data = list(ex.map(load, jobs))
    # section background: median over the slide's regions (both sides) of the 25th percentile of their tissue pixels.
    # Tissue is above GLASS times the rat's median region brightness, so that bare glass beside a cut edge is left out.
    glass = GLASS * np.median([np.median(d[0]) for d in data if d is not None]) if tissue else 0
    low = {}
    for (p, _), d in zip(jobs, data):
        if d is not None and (d[0] > glass).mean() > 0.3:
            low.setdefault(p["slide"], []).append(np.percentile(d[0][d[0] > glass], 25))
    bg = {k: float(np.median(v)) for k, v in low.items()}
    work, mads = [], {}
    for (p, side), d in zip(jobs, data):
        if d is None:
            continue
        g, (X, Y), um, sat = d
        b = bg[p["slide"]]
        R = ridge(g) / b
        tissue = ~ndi.binary_dilation(ndi.gaussian_filter(g, 2) < max(glass, 0.35 * b), iterations=max(1, int(12 / um)))
        inside = (np.hypot(X - p[side][0], Y - p[side][1]) <= p["r"]) & tissue
        if inside.sum() < 0.3 * np.pi * (p["r"] / um) ** 2:
            continue
        mads.setdefault(um > 3, []).append(np.median(np.abs(R[inside] - np.median(R[inside]))) * 1.4826)
        work.append((p, side, g, X, Y, um, sat, b, R, inside))
    noise = {k: float(np.percentile(v, 20)) for k, v in mads.items()}
    out = []
    for p, side, g, X, Y, um, sat, b, R, inside in work:
        for k in KS:
            m = (R > k * noise[um > 3]) | (g >= DENSE * b)
            row = dict(rat=rat, group=RATS[rat][0], strategy=RATS[rat][1], region=p["name"], side=side, k=k,
                       slide=p["slide"], um=um, noise=noise[um > 3], bg=b, area=100 * m[inside].mean(),
                       gray=float((np.clip(g / b - 1, 0, None) * m)[inside].mean()),
                       raw=float((g[inside] / b - 1).mean()), sat=100 * float((g[inside] >= sat).mean()))
            # quarters of the circle, for the reading "one value per sampled area"
            q = (X > p[side][0]).astype(int) + 2 * (Y > p[side][1])
            row.update({f"q{i}": 100 * float(m[inside & (q == i)].mean()) if (inside & (q == i)).any() else np.nan
                        for i in range(4)})
            out.append(row)
    return out


RETRO = {"mPFC": ["PL", "IL"], "AIC": ["AIC"], "dStr": ["dStr"], "VMH": ["VMH"], "vSBC": ["vSBC", "vHip"]}


def densities(t, meas="area", weight="b", site="BLA", k=RIDGE_K, bnst="vL", slm=False):
    """Weighted densities, rats by the 18 regions, from axon_table().
    weight "a": each rat divided by its own infusion-site intensity (relative to the mean over rats); "b": strategy 2
    scaled by the ratio of the strategies' mean infusion-site intensities; "none". site "BLA": brightness of the BLA
    above background; "retro": density of the infused region itself, by the same measure; "level": as "BLA", in gray
    levels of the file and not in multiples of the section's background (weight "b" only).
    bnst: which of the two lateral BNST circles is BNST-L (vL as in the Methods, dL, or their mean).
    slm: the vHip value includes the stratum lacunosum-moleculare (measured in the vSBC/vHip rats only)."""
    import pandas as pd
    t = t[(t.k == k) & (t.side == "c")]
    d = t.pivot_table(index="rat", columns="region", values=meas).reindex(list(RATS))
    d["BNST-L"] = {"vL": d["BNSTvL"], "dL": d["BNSTdL"], "mean": d[["BNSTvL", "BNSTdL"]].mean(axis=1)}[bnst]
    if slm:
        d["vHip"] = d[["vHip", "SLM"]].mean(axis=1)
    if site == "BLA":
        w = t[t.region == "BLA"].set_index("rat").raw.reindex(d.index)
    elif site == "level":
        q = t[t.region == "BLA"].set_index("rat").reindex(d.index)
        w = (q.raw * q.bg).where(q.index != "sub-AD24")          # that rat's files are 16-bit, on another scale
    else:
        w = pd.Series({r: np.nanmean(d.loc[r, RETRO[RATS[r][0]]]) for r in d.index})
    s = np.array([RATS[r][1] for r in d.index])
    if weight == "a":
        d = d.div(w / w.mean(), axis=0)
    elif weight == "b":
        d = d.mul(np.where(s == 2, w[s == 1].mean() / w[s == 2].mean(), 1), axis=0)
    return d[REGIONS]


def axon_table(coarse=False, tissue=True, first_mirrors=False):
    """tissue=False takes bare glass into the section background, as the first version of this helper did.
    first_mirrors=True gives the four rats of placements.FIRST_MIRRORS only, with the first run's mirrored points."""
    import pandas as pd
    with ProcessPoolExecutor(4) as ex:
        t = [r for x in ex.map(_axon_rat, [(r, coarse, tissue, first_mirrors) for r in (placements.FIRST_MIRRORS if first_mirrors else RATS)]) for r in x]
    return pd.DataFrame(t)


def _cea(a):
    rat, noise, bg = a
    P = axon_places(rat)
    p = next(q for q in P if q["name"] == "CeA")
    line = next(q["poly"] for q in P if q["name"] == "st")
    f = next(ln.split() for ln in placements.STRIA.strip().splitlines() if ln.split()[0] == rat)
    n = slide(rat, p["slide"])
    um, c = fluo_um(n), p["c"]
    g, (X, Y) = crop(n, c, 650, um)
    R, x, y = ridge(g) / bg, X - c[0], Y - c[1]
    tissue = ~ndi.binary_dilation(ndi.gaussian_filter(g, 2) < 0.35 * bg, iterations=max(1, int(12 / um)))
    j, i = (x[0] / um).round(3), (y[:, 0] / um).round(3)
    poly = np.array([_pt(q) for q in f[2:]]) / um
    traced = polygon2mask(g.shape, np.c_[poly[:, 1] - i[0], poly[:, 0] - j[0]])
    circle = np.hypot(x, y) <= p["r"]
    parts = {"traced": (traced & circle & tissue, circle & ~traced & tissue),
             "traced, whole bundle": (traced & (np.hypot(x, y) <= 450) & tissue, circle & ~traced & tissue),
             "first strip": ((seg_dist(X, Y, line) <= 90) & circle & tissue, circle & (seg_dist(X, Y, line) > 90) & tissue)}
    out = []
    for k in KS:
        m = (R > k * noise) | (g >= DENSE * bg)
        for nm, (s, o) in parts.items():
            a, b = m[s].sum(), m[o].sum()
            out.append(dict(rat=rat, group=RATS[rat][0], seen=f[1] == "seen", outline=nm, k=k, st_share=100 * a / max(1, a + b),
                            st_in=100 * m[s].mean(), st_out=100 * m[o].mean(), st_frac=100 * s.sum() / (s.sum() + o.sum()),
                            tissue=100 * (circle & tissue).sum() / circle.sum()))
    return out


def cea_table(t):
    """Fibre area inside and outside the intra-amygdala stria terminalis, for the traced outline (placements.STRIA)
    within the CeA circle (main), the same with the bundle followed to 450 um from the centre, and the 180 um strip of
    the first run. t: axon_table(), for each rat's noise and background."""
    import pandas as pd
    q = t[(t.region == "CeA") & (t.side == "c") & (t.k == RIDGE_K) & (t.group != "vSBC")]
    with ProcessPoolExecutor(4) as ex:
        return pd.DataFrame([r for x in ex.map(_cea, [(r.rat, r.noise, r.bg) for r in q.itertuples()]) for r in x])


def layers(rat, t, k=RIDGE_K, column=None):
    """Fibre area and masked gray value in the hippocampal layers of a vSBC/vHip rat, circles placed from two
    landmarks that do not depend on the label (placements.LAYERS): the hippocampal fissure and the dark cell layer.
    SLM touches the fissure from below, Pyr is on the cell layer, Or below it, Rad midway from SLM to Pyr.
    t: axon_table(), for the rat's noise and the section's background."""
    s, x, fissure, cell, r = placements.LAYERS[rat]
    if column is not None:
        dx, fissure, cell = placements.COLUMNS[rat][column]
        x += dx
    q = t[(t.rat == rat) & (t.region == "SLM") & (t.side == "c") & (t.k == k)].iloc[0]
    n, y = slide(rat, s), dict(SLM=fissure + r + 10, Pyr=cell, Or=cell + 2 * r)
    y["Rad"] = (y["SLM"] + y["Pyr"]) / 2
    out = {}
    for name, yy in y.items():
        g, (X, Y) = crop(n, (x, yy), r + 40, fluo_um(n))
        m = (ridge(g) / q.bg > k * q.noise) | (g >= DENSE * q.bg)
        i = np.hypot(X - x, Y - yy) <= r
        out[name] = (100 * m[i].mean(), float((np.clip(g / q.bg - 1, 0, None) * m)[i].mean()), (x, yy))
    return out


# ---------------------------------------------------------------- somata in the 4X images
def somata4x(g, um, bg, noise=None):
    """Compact bright bodies: grey opening (removes fibres), minus a wide Gaussian, as contrast; local maxima."""
    r = max(1, int(round(3.8 / um)))
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
    o = ndi.grey_opening(ndi.gaussian_filter(g, 0.7), footprint=yy ** 2 + xx ** 2 <= r * r + 0.5)
    d = (o - ndi.median_filter(o[::3, ::3], 15).repeat(3, 0).repeat(3, 1)[:g.shape[0], :g.shape[1]]) / bg
    if noise is None:
        noise = 1.4826 * np.median(np.abs(d - np.median(d)))
    return d, noise


def bodies(name, pts, k=8.0, margin=60):
    """Somata near an outline or circle. Returns x, y (um), and the crop."""
    um = fluo_um(name)
    P = np.array(pts)
    c, half = (P.min(0) + P.max(0)) / 2, (P.max(0) - P.min(0)).max() / 2 + margin
    g, (X, Y) = crop(name, c, half, um)
    b = float(np.median(g[g > 0]))
    d, n = somata4x(g, um, b)
    hole = ndi.binary_dilation(ndi.gaussian_filter(g, 2) < 0.6 * b, iterations=int(20 / um))
    t = max(k * n, 0.08)
    pk = (d == ndi.maximum_filter(d, size=2 * int(round(8 / um)) + 1)) & (d > t) & ~hole
    lab, cnt = ndi.label(d > t)
    size = ndi.sum(d > t, lab, np.arange(cnt + 1)) * um * um
    L = lab[pk]
    ok = (size[L] >= 40) & (size[L] <= 1500)
    # the opening leaves flat tops: peaks within 8 um of each other are one body
    near = ndi.label(ndi.binary_dilation(pk, iterations=max(1, int(round(4 / um)))))[0][pk][ok]
    _, one = np.unique(near, return_index=True)
    return X[pk][ok][one], Y[pk][ok][one], g, (X, Y)


# ---------------------------------------------------------------- cells in the confocal fields
def tag_um(rat, field):
    """Pixel size of a field from its TIFFs' resolution tags (pixels per micrometre), the median over the channels.
    Tags outside 1.2 to 3 pixels per micrometre (72 per inch from an image editor, or 1) are not scales."""
    names = [f"{rat}_sample-{field}_acq-{i}_CONF.tif" for i in (1, 2, 3, 4)]
    v = [header(n)["xres"] for n in names if n in assets()]
    v = [x for x in v if 1.2 < x < 3]
    return 1 / float(np.median(v)) if v else None


def channel_files(rat, field):
    """File of each tracer, by the colour the pixels are stored in (blue FB, red RR, white CTB)."""
    out = {}
    for i in (1, 2, 3):
        n = f"{rat}_sample-{field}_acq-{i}_CONF.tif"
        if n not in assets():
            continue
        h = header(n)
        rb = h["w"] * h["c"]
        y = h["h"] // 2
        a = np.frombuffer(fetch(n, h["off"] + y * rb, h["off"] + (y + 40) * rb), "u1").reshape(40, h["w"], h["c"])
        m = a[..., :3].reshape(-1, 3).mean(0)
        out["CTB" if m.min() > 0.5 * m.max() else ("RR" if m[0] > m[2] else "FB")] = (n, i)
    return out


SIDECAR_UM = 0.478
DMAX = (5.0, 7.5, 10.0)   # um between the two blobs of one cell; 7.5 is the main choice (assumption)


def detect(g, um, ks=CELL_KS):
    """Soma-scale blobs (y, x in pixels) for each threshold."""
    d = ndi.gaussian_filter(g, 4 / um) - ndi.gaussian_filter(g, 12 / um)
    s = 64
    T = d[:d.shape[0] // s * s, :d.shape[1] // s * s].reshape(d.shape[0] // s, s, -1, s).swapaxes(1, 2).reshape(-1, s * s)
    G = g[:d.shape[0] // s * s, :d.shape[1] // s * s].reshape(d.shape[0] // s, s, -1, s).swapaxes(1, 2).reshape(-1, s * s)
    f = (G > 0).mean(1)                    # tissue tiles; some channels were stored with their background cut to 0
    T = T[f >= min(0.9, np.percentile(f, 50))]
    noise = np.percentile(1.4826 * np.median(np.abs(T - np.median(T, 1, keepdims=True)), 1), 20)
    noise = max(noise, 0.05)
    pk = d == ndi.maximum_filter(d, size=2 * int(round(7 / um)) + 1)
    return {k: np.argwhere(pk & (d > k * noise)) for k in ks}, noise


def match(a, b, dmax):
    """Mutual nearest neighbours within dmax: boolean array over a."""
    from scipy.spatial import cKDTree
    if len(a) == 0 or len(b) == 0:
        return np.zeros(len(a), bool)
    d, i = cKDTree(b).query(a)
    _, j = cKDTree(a).query(b)
    return (d <= dmax) & (j[i] == np.arange(len(a)))


def _field(f):
    rat, field = f["rat"], f["field"]
    ch = channel_files(rat, field)
    allp = np.concatenate(list(f["nuclei"].values()))
    out = []
    cells = {}
    um = SIDECAR_UM if f.get("scale") == "sidecar" else (tag_um(rat, field) or SIDECAR_UM)
    for tr in TRACERS[rat]:
        n, i = ch[tr]
        x0, y0 = np.maximum(allp.min(0) - 150, 0).astype(int)
        x1, y1 = (allp.max(0) + 150).astype(int)
        g = rows(n, y0, y1, x0, x1)
        q = (g.shape[0] // 2 * 2, g.shape[1] // 2 * 2)
        g = g[:q[0], :q[1]].reshape(q[0] // 2, 2, q[1] // 2, 2).mean((1, 3))
        cells[tr], noise = detect(g, 2 * um)
    masks = {k: polygon2mask(g.shape, (p[:, ::-1] - [y0, x0]) / 2) for k, p in f["nuclei"].items()}
    sh = 60 / (2 * um)
    # chance: the other tracers' cells shifted by 60 um in 8 directions (deterministic, no random draws)
    shifts = [(sh * np.sin(t), sh * np.cos(t)) for t in np.arange(8) * np.pi / 4]
    for k in CELL_KS:
        c = {t: v[k].astype(float) for t, v in cells.items()}
        for tr, p in c.items():
            others = [t for t in c if t != tr]
            ii = {nu: m[p[:, 0].astype(int), p[:, 1].astype(int)] if len(p) else np.zeros(0, bool)
                  for nu, m in masks.items()}
            for dm in DMAX:
                hits = [{t: match(p, c[t] + s, dm / (2 * um)) for t in others} for s in [(0, 0)] + shifts]
                for nu, m in masks.items():
                    row = dict(rat=rat, field=field, level=f["level"], three=f["three"], nucleus=nu, k=k, dm=dm,
                               tracer=tr, target=TRACERS[rat][tr], n=int(ii[nu].sum()),
                               area=float(m.sum()) * (2 * um / 1000) ** 2)
                    v = []
                    for h in hits:
                        h = [h[t][ii[nu]] for t in others]
                        v.append([np.any(h, 0).sum(), np.all(h, 0).sum() if len(h) == 2 else 0] + [x.sum() for x in h])
                    v = np.array(v, float)
                    for j, nm in enumerate(["any", "all3"] + ["with_" + TRACERS[rat][t] for t in others]):
                        row[nm], row["null_" + nm] = int(v[0, j]), float(v[1:, j].mean())
                    out.append(row)
    return out


def cell_table(sel=None, scale="tag"):
    import pandas as pd
    fs = [dict(f, scale=scale) for f in fields() if sel is None or sel(f)]
    with ProcessPoolExecutor(4) as ex:
        return pd.DataFrame([r for x in ex.map(_field, fs) for r in x])


def control_table():
    """Rats 10 and 12 were also imaged in the channel of a tracer they never received (Table S3): how many blobs
    does the detector find there, and how many cells of the real tracers fall on them?"""
    out = []
    for f in fields():
        rat, un = f["rat"], {"sub-OU24R10": "RR", "sub-OU24R12": "CTB"}.get(f["rat"])
        ch = channel_files(rat, f["field"]) if un and f["three"] else {}
        if un not in ch:
            continue
        um = tag_um(rat, f["field"]) or SIDECAR_UM
        allp = np.concatenate(list(f["nuclei"].values()))
        x0, y0 = np.maximum(allp.min(0), 0).astype(int)
        x1, y1 = allp.max(0).astype(int)
        c = {}
        for tr in list(TRACERS[rat]) + [un]:
            g = rows(ch[tr][0], y0, y1, x0, x1)
            q = (g.shape[0] // 2 * 2, g.shape[1] // 2 * 2)
            c[tr] = detect(g[:q[0], :q[1]].reshape(q[0] // 2, 2, q[1] // 2, 2).mean((1, 3)), 2 * um)[0][CELL_K]
        for tr in TRACERS[rat]:
            out.append(dict(rat=rat, field=f["field"], unused=un, blobs_unused=len(c[un]), tracer=tr, cells=len(c[tr]),
                            on_unused=int(match(c[tr].astype(float), c[un].astype(float), 7.5 / (2 * um)).sum())))
    return out


def _binned(rat, field, tracer, lo, hi):
    """Channel image between two corners (native pixels), averaged 2 by 2, as the detector takes it."""
    g = rows(channel_files(rat, field)[tracer][0], int(lo[1]), int(hi[1]), int(lo[0]), int(hi[0]))
    q = (g.shape[0] // 2 * 2, g.shape[1] // 2 * 2)
    return g[:q[0], :q[1]].reshape(q[0] // 2, 2, q[1] // 2, 2).mean((1, 3))


def marks():
    out = []
    for ln in placements.MARKS.strip().splitlines():
        w = ln.split()
        out.append((w[0], w[1], w[2], w[3], float(w[4]), np.array([_pt(q) for q in w[5:]]).reshape(-1, 2)))
    return out


def _validate(a):
    rat, field, tr, nu, side, M = a
    f = next(x for x in fields() if (x["rat"], x["field"]) == (rat, field))
    allp = np.concatenate(list(f["nuclei"].values()))
    um = tag_um(rat, field) or SIDECAR_UM
    lo = np.maximum(allp.min(0) - 150, 0).astype(int)
    g = _binned(rat, field, tr, lo, allp.max(0) + 150)
    det = detect(g, 2 * um)[0]
    c = f["nuclei"][nu].mean(0) - side / 2 / um                      # the crop's corner, native pixels
    i, j = ((c - lo) / 2).astype(int)
    n = int(side / um / 2)
    out = dict(rat=rat, field=field, tracer=tr, nucleus=nu, side=side, marks=M, crop=g[max(0, j):j + n, max(0, i):i + n], rows=[], det={})
    for k, p in det.items():
        q = np.c_[(p[:, 1] * 2 + 1 + lo[0] - c[0]) * um, (p[:, 0] * 2 + 1 + lo[1] - c[1]) * um]
        q = q[((q > -10) & (q < side + 10)).all(1)]
        inside = ((q >= 0) & (q < side)).all(1)
        out["det"][k] = q[inside]
        out["rows"].append(dict(rat=rat, field=field, tracer=tr, nucleus=nu, k=k, marks=len(M), found=int(match(M, q, 10).sum()),
                                detected=int(inside.sum()), true=int((match(q, M, 10) & inside).sum())))
    return out


def validate():
    """The detector against the cells marked by eye (placements.MARKS): marks found, and detections that are marks, as
    mutual nearest neighbours within 10 um (the marks are read off a grid, to a few um)."""
    with ProcessPoolExecutor(4) as ex:
        return list(ex.map(_validate, marks()))


def _shift(f):
    rat, field = f["rat"], f["field"]
    allp = np.concatenate(list(f["nuclei"].values()))
    um = tag_um(rat, field) or SIDECAR_UM
    lo = np.maximum(allp.min(0) - 150, 0).astype(int)
    c = {t: detect(_binned(rat, field, t, lo, allp.max(0) + 150), 2 * um, (CELL_K,))[0][CELL_K] * 2.0 * um for t in TRACERS[rat]}
    ax, out, ts = np.arange(-20, 21, 2.0), [], list(c)
    for i, a in enumerate(ts):
        for b in ts[i + 1:]:
            H = np.array([[match(c[a], c[b] + [y, x], 5).sum() for x in ax] for y in ax])
            out.append((rat, field, f"{a}-{b}", min(len(c[a]), len(c[b])), H))
    return out


def shift_maps():
    """Shared cells (within 5 um) of each pair of channels when one is moved by -20 to 20 um in x and y."""
    with ProcessPoolExecutor(4) as ex:
        return [r for x in ex.map(_shift, [f for f in fields() if f["three"]]) for r in x]


def _soma(f):
    rat, field, out = f["rat"], f["field"], []
    allp = np.concatenate(list(f["nuclei"].values()))
    lo = np.maximum(allp.min(0) - 150, 0).astype(int)
    for t in ("FB", "CTB"):
        if t not in TRACERS[rat]:
            continue
        g = ndi.gaussian_filter(_binned(rat, field, t, lo, allp.max(0) + 150), 1)
        b, d = np.percentile(g, 20), ndi.gaussian_filter(g, 4) - ndi.gaussian_filter(g, 12)
        pk = (d == ndi.maximum_filter(d, 15)) & (d > np.percentile(d, 99))
        for y, x in np.argwhere(pk):
            w = g[max(0, y - 20):y + 21, max(0, x - 20):x + 21]
            if w.shape != (41, 41):
                continue
            lab = ndi.label(w > b + (np.percentile(w[17:24, 17:24], 90) - b) / 2)[0]
            m = ndi.binary_fill_holes(lab == lab[20, 20]) if lab[20, 20] else np.zeros_like(w, bool)
            if m.sum() < 20 or m[0].any() or m[-1].any() or m[:, 0].any() or m[:, -1].any():
                continue
            e = 4 * np.sqrt(np.linalg.eigvalsh(np.cov(np.array(np.nonzero(m)))))
            if m.sum() > 0.9 * np.pi / 4 * e[0] * e[1]:               # one compact body, not two that touch
                out.append(dict(rat=rat, tracer=t, px=2 * np.sqrt(m.sum() * 4 / np.pi)))
    return out


def soma_table():
    """Diameter in native pixels (of the circle of equal area, at half height) of bright isolated cells, with every step
    in pixels, so that no assumed scale enters."""
    import pandas as pd
    with ProcessPoolExecutor(4) as ex:
        return pd.DataFrame([r for x in ex.map(_soma, [f for f in fields() if f["three"]]) for r in x])


def thumbnail(name, step=140):
    """A slide from every step-th row and column (native pixels; a third of that on the small slides)."""
    h = header(name)
    f = step // (3 if h["w"] < 12000 else 1)
    with ThreadPoolExecutor(24) as ex:
        return np.concatenate(list(ex.map(lambda y: rows(name, y, y + 1)[:, ::f], range(0, h["h"] - 1, f))))


def pixel_colour(name):
    """Colour the pixels of a confocal image are stored in, from three strips."""
    h = header(name)
    rb, m = h["w"] * h["c"], []
    for q in (0.3, 0.5, 0.7):
        y = int(h["h"] * q)
        m.append(np.frombuffer(fetch(name, h["off"] + y * rb, h["off"] + (y + 20) * rb), "u1")
                 .reshape(-1, h["c"])[:, :3].mean(0))
    m = np.mean(m, 0)
    return "white" if m.min() > 0.5 * m.max() else "red" if m[0] > m[2] else "blue"


# ---------------------------------------------------------------- midline thalamus
def thal_bodies(rat, s, k=8.0, per_circle=False):
    """Bodies in the thalamic circles of one slide: a list of (circle, x, y, crop, (X, Y)). The detector takes its
    background and noise from the crop it is given. The main counts use one crop over all circles of the slide;
    per_circle=True gives each circle its own crop, to show how far the counts depend on this."""
    q = [p for p in axon_places(rat) if p["name"][0] == "t" and p["slide"] == s]
    box = lambda P: [(p["c"][0] + d * p["r"], p["c"][1] + d * p["r"]) for p in P for d in (-1, 1)]
    whole = None if per_circle else bodies(slide(rat, s), box(q), k)
    out = []
    for p in q:
        x, y, g, xy = bodies(slide(rat, s), box([p]), k) if per_circle else whole
        i = np.hypot(x - p["c"][0], y - p["c"][1]) <= p["r"]
        out.append((p, x[i], y[i], g, xy))
    return out


def _thal(a):
    """Bodies per nucleus and slide of one rat, for several thresholds."""
    rat, ks, per_circle = a
    out = []
    for s in sorted({p["slide"] for p in axon_places(rat) if p["name"][0] == "t"}):
        for k in ks:
            for p, x, _, _, _ in thal_bodies(rat, s, k, per_circle):
                out.append(dict(rat=rat, group=RATS[rat][0], strategy=RATS[rat][1], slide=s, k=k,
                                nucleus=p["name"][1:], n=len(x), mm2=np.pi * (p["r"] / 1000) ** 2))
    return out


def thalamus(ks=(6.0, 8.0, 12.0), per_circle=False):
    import pandas as pd
    with ProcessPoolExecutor(4) as ex:
        t = [r for x in ex.map(_thal, [(r, ks, per_circle) for r in RATS if RATS[r][0] in FIRST]) for r in x]
    return pd.DataFrame(t)
