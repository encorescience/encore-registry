"""Streaming, spot detection and statistics shared by the notebooks on Garcia et al. (2025).

The images are read from the DANDI API into memory, reduced by block averaging to about 2.5 um per pixel, and
never written to disk.
"""
import collections
import concurrent.futures as cf
import io
import json
import re
import threading
import time
import urllib.request
import zlib

import numpy as np
from scipy import ndimage as ndi
from scipy import stats
from skimage.filters import threshold_otsu

# The versions the paper cites (Data availability), which are also the only published versions.
VERSIONS = {"001344": "0.250521.2349", "001345": "0.250521.2344", "001346": "0.250521.2344",
            "001353": "0.250521.2344", "001419": "0.250521.2343", "001420": "0.250521.2343",
            "001421": "0.250521.2343"}
API = "https://api.dandiarchive.org/api"


# --- the archive --------------------------------------------------------------
def fetch(url, tries=5):
    for k in range(tries):
        try:
            return urllib.request.urlopen(url, timeout=180).read()
        except Exception as e:
            err = e
            time.sleep(1 + 2 * k)
    raise err


def dandiset(d):
    """Metadata of the pinned version."""
    return json.loads(fetch(f"{API}/dandisets/{d}/versions/{VERSIONS[d]}/"))


def assets(d):
    """Every asset of the pinned version, ordered by path."""
    u, out = f"{API}/dandisets/{d}/versions/{VERSIONS[d]}/assets/?page_size=1000&order=path", []
    while u:
        r = json.loads(fetch(u))
        out += r["results"]
        u = r.get("next")
    return out


def asset_url(a):
    return f"{API}/assets/{a['asset_id']}/download/"


def readme(d):
    """The README file of the pinned version."""
    a = next(a for a in assets(d) if a["path"].lower().startswith("readme"))
    return fetch(asset_url(a)).decode("utf-8", "replace")


def seeds(claim):
    """The seed of a claim and the four further ones the protocol asks for."""
    s = zlib.crc32(f"garcia-2025/{claim}".encode())
    return [s + 1000 * i for i in range(5)]


# --- images -------------------------------------------------------------------
IM = {}      # name -> (image as channel, row, column; um per pixel), filled by `images`
INFO = {}    # name -> path, native shape, pixel size of the sidecar, reduction factor


def mouse(n):
    return re.match(r"sub-([A-Za-z0-9]+)", n)[1]


def section(n):
    """'2.4' for slide 2 section 4, '14' for section 14 where the slides are not numbered."""
    m = re.search(r"sample-(?:slide(\d+))?section(\d+)", n)
    return (m[1] + "." if m[1] else "") + m[2]


def order(s):
    return tuple(int(x) for x in s.split("."))


def _reduce(raw, px):
    import tifffile
    with tifffile.TiffFile(io.BytesIO(raw)) as f:       # the dandisets' data are TIFF images
        x = f.asarray()
    if x.ndim == 2:
        x = x[None]
    if x.shape[-1] == 3 and x.dtype == np.uint8:
        x = np.moveaxis(x, -1, 0)
    native, f = x.shape, max(1, int(round(2.5 / px)))
    if f > 1:
        c, h, w = x.shape
        h2, w2 = h // f * f, w // f * f
        x = np.stack([k[:h2, :w2].reshape(h2 // f, f, w2 // f, f).mean((1, 3), dtype=np.float32) for k in x])
    return x.astype(np.uint16), native, f


def images(d, pattern, skip=None, budget=2.5e9, workers=12):
    """Stream the TIFF images of dandiset `d` whose name matches `pattern`, reduced, into IM. The pixel size is the
    sidecar's; an image without a sidecar takes the most common one of its mouse and objective."""
    A = assets(d)
    side = {a["path"][:-5]: a for a in A if a["path"].endswith(".json") and "sample-" in a["path"]}
    T = {a["path"][:-4]: a for a in A if a["path"].endswith(".tif")}
    name = lambda p: p.split("/")[-1]
    want = [p for p in T if re.search(pattern, name(p)) and not (skip and re.search(skip, name(p)))]
    group = lambda p: (mouse(name(p)), (re.search(r"acq-(\w+?)_", p) or [0, "BF"])[1])
    groups = {group(p) for p in want}
    with cf.ThreadPoolExecutor(24) as ex:
        near = [p for p in side if p in T and (p in want or any(group(p) == group(q) for q in want if q not in side))]
        px = dict(zip(near, ex.map(lambda p: json.loads(fetch(asset_url(side[p])))["PixelSize"], near)))
    common = collections.defaultdict(collections.Counter)
    for p, v in px.items():
        common[group(p)][v] += 1
    filled = [p for p in want if p not in px]
    for p in filled:
        px[p] = common[group(p)].most_common(1)[0][0]
    room, lock = [budget], threading.Condition()

    def one(p):
        need = min(budget, 2.2 * T[p]["size"])          # raw bytes plus the decoded array
        with lock:
            lock.wait_for(lambda: room[0] >= need)
            room[0] -= need
        try:
            x, native, f = _reduce(fetch(asset_url(T[p])), px[p])
        finally:
            with lock:
                room[0] += need
                lock.notify_all()
        n = name(p)
        IM[n] = (x, px[p] * f)
        INFO[n] = dict(dandiset=d, path=p, native=native, px=px[p], factor=f, bytes=T[p]["size"], filled=p in filled)
        return n
    t = time.time()
    with cf.ThreadPoolExecutor(workers) as ex:
        out = sorted(ex.map(one, want), key=lambda n: (mouse(n), n))
    print(f"DANDI:{d}/{VERSIONS[d]}: {len(out)} images, {sum(INFO[n]['bytes'] for n in out) / 1e9:.1f} GB streamed in "
          f"{time.time() - t:.0f} s, {sum(IM[n][0].nbytes for n in out) / 1e9:.2f} GB kept"
          + (f"; no sidecar, pixel size of the same mouse and objective: {[name(p) for p in filled]}" if filled else ""))
    return out


# --- spots --------------------------------------------------------------------
def _tissue(x):
    lo = ndi.gaussian_filter(ndi.minimum_filter(ndi.zoom(x, .25, order=1), 5), 2)
    th = np.exp(threshold_otsu(np.log(lo[lo > 0] + 1))) - 1
    return ndi.binary_opening(lo > th * .9, iterations=2)


def _round(x, rc, s, least):
    """Keep spots that are not elongated: ratio of the two curvatures of the smoothed image."""
    H = [ndi.gaussian_filter(x, s, order=o)[rc[0], rc[1]] for o in ((2, 0), (1, 1), (0, 2))]
    t, q = (H[0] + H[2]) / 2, np.sqrt(((H[0] - H[2]) / 2) ** 2 + H[1] ** 2)
    return (t + q) / np.minimum(t - q, -1e-6) > least


def detect(x, px, k=7., edge=30.):
    """Bright round spots of the size of a soma. A difference of Gaussians (3.5 and 14 um), local maxima more than
    k robust SD of the section above its median, at least `edge` um inside the tissue. Returns x, y in um, the height
    in SD and the distance from the tissue edge in um."""
    x = x.astype(np.float32)
    d = ndi.gaussian_filter(x, 3.5 / px) - ndi.gaussian_filter(x, 14 / px)
    tis = _tissue(x)
    ed = ndi.distance_transform_edt(tis) * 4 * px
    ed = ndi.zoom(ed, np.array(x.shape) / np.array(ed.shape), order=1)
    t = (ed > edge) & (x > 0)
    if not t.any():
        return np.zeros((0, 2)), np.zeros(0), np.zeros(0)
    med = np.median(d[t])
    sd = 1.4826 * np.median(np.abs(d[t] - med))
    pk = (d == ndi.maximum_filter(d, int(2 * round(6 / px) + 1))) & t & (d > med + k * sd)
    rc = np.array(np.where(pk))
    rc = rc[:, _round(x, rc, 3.5 / px, .35)]
    return (rc[::-1].T + .5) * px, d[rc[0], rc[1]] / sd, ed[rc[0], rc[1]]


def detect_contrast(x, px, edge=20.):
    """Soma-sized spots by contrast, for sections with dense labelling or with a haze of labelled axons. Local maxima
    of a difference of Gaussians (4.5 and 10 um) above 5 robust SD of the section. Returns x, y in um, the contrast
    (height over the local mean brightness), the height in SD of the section and in SD of the noise around the spot."""
    x = x.astype(np.float32)
    d = ndi.gaussian_filter(x, 4.5 / px) - ndi.gaussian_filter(x, 10 / px)
    base = np.maximum(ndi.gaussian_filter(x, 14 / px) - np.percentile(x[x > 0], 1), 1)
    tis = _tissue(x)
    ed = ndi.zoom(ndi.distance_transform_edt(tis) * 4 * px, np.array(x.shape) / np.array(tis.shape), order=1)
    t = (ed > edge) & (x > 0)
    med = np.median(d[t])
    sd = 1.4826 * np.median(np.abs(d[t] - med))
    pk = (d == ndi.maximum_filter(d, int(2 * round(5 / px) + 1))) & t & (d > med + 5 * sd) & (d / base > .1)
    rc = np.array(np.where(pk))
    rc = rc[:, _round(x, rc, 4.5 / px, .15)]
    f = max(1, int(20 / px))
    h, w = d.shape[0] // f, d.shape[1] // f
    b = np.abs(d[:h * f, :w * f]).reshape(h, f, w, f).transpose(0, 2, 1, 3).reshape(h, w, -1)
    noise = ndi.median_filter(1.4826 * np.median(b, -1), 5)
    at = np.minimum(rc[0] // f, h - 1), np.minimum(rc[1] // f, w - 1)
    v = d[rc[0], rc[1]]
    return (rc[::-1].T + .5) * px, v / base[rc[0], rc[1]], v / sd, v / np.maximum(noise[at], sd)


def parallel(f, jobs, workers=4):
    """Map in forked processes, which see the images in IM without copying them."""
    import multiprocessing as mp
    with cf.ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        return list(ex.map(f, jobs, chunksize=1))


# --- statistics ---------------------------------------------------------------
def ranksum(a, b):
    """Two-sided Wilcoxon rank-sum test, exact for small samples without ties, as Matlab's ranksum."""
    a, b = [np.asarray(v, float)[np.isfinite(v)] for v in (a, b)]
    small = min(len(a), len(b)) < 10 and len(a) + len(b) < 20 and len(set(np.r_[a, b])) == len(a) + len(b)
    return stats.mannwhitneyu(a, b, method="exact" if small else "asymptotic").pvalue


def tukey(G):
    """Tukey-Kramer comparisons of the cells of a two-way layout, on the residual of the full model."""
    g = list(G)
    n, m = np.array([len(G[k]) for k in g]), np.array([np.mean(G[k]) for k in g])
    df = n.sum() - len(g)
    mse = sum(((np.array(G[k]) - np.mean(G[k])) ** 2).sum() for k in g) / df
    q = lambda i, j: abs(m[i] - m[j]) / np.sqrt(mse / 2 * (1 / n[i] + 1 / n[j]))
    return {(g[i], g[j]): (m[i] - m[j], stats.studentized_range.sf(q(i, j), len(g), df))
            for i in range(len(g)) for j in range(i + 1, len(g))}


def anova2(y, a, b):
    """p values of a two-way ANOVA with interaction on two two-level factors (type II sums of squares)."""
    y = np.asarray(y, float)
    code = lambda v: np.where(np.asarray(v) == sorted(set(v))[0], 1., -1.)[:, None]
    A, B, one = code(a), code(b), np.ones((len(y), 1))
    rss = lambda *X: ((y - np.hstack(X) @ np.linalg.lstsq(np.hstack(X), y, rcond=None)[0]) ** 2).sum()
    df = len(y) - 4
    e, main = rss(one, A, B, A * B) / df, rss(one, A, B)
    p = lambda ss: stats.f.sf(ss / e, 1, df)
    return dict(a=p(rss(one, B) - main), b=p(rss(one, A) - main), ab=p(main - rss(one, A, B, A * B)))
