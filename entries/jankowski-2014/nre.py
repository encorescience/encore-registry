"""Reading the NRe deposit of Jankowski et al. (2014), DRYAD:j68v0, version 577.

The deposit has no spike times or tracker files. Each unit and session is a PostScript report
written by MATLAB (vector graphics), so the numbers behind each plot can be read back from the
drawing commands. This module reads:

- session reports (`..._<tetrode>_c<cell>.ps`, 10 pages): the mean waveform and its SD (page 1),
  the autocorrelogram to +-1000 ms (page 4), the field mask (page 8), the path and the position
  of each spike (page 9) and the firing rate by head direction in 5 degree bins (page 10);
- NeuroChaT reports (`..._tet_<tetrode>_cell_<cell>.ps` or `.pdf`, 12 or 14 pages), HD cells
  only: the tuning curves for all, clockwise and counter-clockwise samples, and the firing maps
  of the whole session and of the eight 45 degree sectors of head direction;
- Axona polar plots (`polar plot*.bmp`): the smoothed tuning curve (black), the distributive
  prediction (yellow; the green outline of Figure 1) and the printed peak rate;
- the property tables (`Properties of cells`, tab-separated text named .xls) and the NeuroChaT
  tables (.xlsx).

Precision: MATLAB writes integers, so a value read from an axis is exact to about 1 part in 4000
of the axis range.
"""
import base64
import re
import zipfile
from pathlib import Path

import numpy as np

DATASET, VERSION = "j68v0", "577"
# Dryad's files are staged at this path before an entry runs (docs/archives/dryad.md, "Staged, not
# streamed"); the version is part of it.
ZIP = Path("/", "tmp", "dryad", DATASET, VERSION, "Dryad_NRe_cells_and_histology.zip")
README = ZIP.with_name("README_for_Dryad_NRe_cells_and_histology.pdf")
ROOT = "Dryad_NRe_cells_and_histology/"
NUM = r"-?\d*\.?\d+(?:e-?\d+)?"

_zip = None


def archive():
    global _zip
    if _zip is None:
        _zip = zipfile.ZipFile(ZIP)
    return _zip


def reset():
    """Forget the open archive (call first in a worker process)."""
    global _zip
    _zip = None


def files():
    return [i.filename[len(ROOT):] for i in archive().infolist() if not i.filename.endswith("/")]


def readme():
    """Text of the deposit's README, a PDF beside the archive."""
    import pymupdf
    with pymupdf.open(README) as doc:
        return "\n".join(q.get_text() for q in doc)


def md5(p):
    import hashlib
    with open(p, "rb") as f:
        return hashlib.file_digest(f, "md5").hexdigest()


def raw(name):
    return archive().read(ROOT + name)


def pages(name):
    """The pages of a PostScript file, as text."""
    return re.split(r"^%%Page: .*$", raw(name).decode("latin1").replace("\r\n", "\n"), flags=re.M)[1:]


# ---------------------------------------------------------------- PostScript primitives

def labels(page):
    """Every text label as (x, y, string)."""
    return [(int(a), int(b), s) for a, b, s in
            re.findall(r"^\s*(-?\d+)\s+(-?\d+) mt\s*\n\((.*)\) s\s*$", page, re.M)]


def axis(points):
    """Linear fit value = a + b * position through (position, value) tick pairs."""
    p = np.array(sorted(set(points)), float)
    b, a = np.polyfit(p[:, 0], p[:, 1], 1)
    return a, b


def yaxis(page, xmax=899, x10=True, xmin=-1e9, ylo=420, yhi=4700):
    """y axis from its tick labels. A label's baseline is 44 units under its tick (font 120)."""
    lab = labels(page)
    pts = [(y - 44, float(s)) for x, y, s in lab
           if xmin <= x < xmax and ylo <= y <= yhi and re.fullmatch(NUM, s)]
    a, b = axis(pts)
    if x10:
        m = re.search(r"\(x 10\) s.*?\((\d)\) s", page, re.S)   # common factor above the axis
        if m:
            a, b = a * 10 ** int(m[1]), b * 10 ** int(m[1])
    return a, b


def polylines(page, minlen=10):
    """Every MP polyline with at least `minlen` points, as an (n, 2) array in drawing order.

    `dx dy ... x y n MP` moves to (x, y) and then pops the pairs from the last to the first."""
    out = []
    for m in re.finditer(r"((?:-?\d+\s+)+)(\d+) MP stroke", page):
        n = int(m[2])
        if n < minlen:
            continue
        v = np.array(m[1].split(), dtype=np.int64)[-2 * n:]
        xy, d = v[-2:], v[:-2].reshape(-1, 2)[::-1]
        out.append(np.vstack([xy, xy + np.cumsum(d, axis=0)]))
    return out


def bars(page):
    """Vertical bars `0 h w 0 0 -h x y 4 MP / PP` as (x, width, height)."""
    b = re.findall(r"^0 (\d+) (\d+) 0 0 -\d+\s+(-?\d+)\s+(-?\d+) 4 MP\nPP", page, re.M)
    return np.array([(int(x), int(w), int(h)) for h, w, x, y in b if int(w) < 1000],
                    float).reshape(-1, 3)              # the wide one is the plot's background


def runlength(b):
    out, i = bytearray(), 0
    while i < len(b):
        n = b[i]
        if n == 128:
            break
        if n < 128:
            out += b[i + 1:i + 2 + n]
            i += n + 2
        else:
            out += b[i + 1:i + 2] * (257 - n)
            i += 2
    return bytes(out)


def images(page):
    """Indexed images as (palette, matrix [w 0 0 h x y], array of palette indices)."""
    out = []
    for m in re.finditer(r"/Indexed /DeviceRGB \d+\s*<([0-9a-f\s]+)>.*?\[(-?[-\d. ]+)\] cc\s*<<.*?/Width (\d+) /Height (\d+)"
                         r"\s*/BitsPerComponent (\d+).*?image\s*\n(.*?)~>", page, re.S):
        pal = m[1].split()
        w, h, bits = int(m[3]), int(m[4]), int(m[5])
        d = np.frombuffer(runlength(base64.a85decode("".join(m[6].split()))), np.uint8)
        if bits == 4:
            row = (w + 1) // 2
            d = d[:row * h].reshape(h, row)
            d = np.stack([d >> 4, d & 15], axis=2).reshape(h, -1)[:, :w]
        else:
            d = d[:w * h].reshape(h, w)
        out.append((pal, [float(x) for x in m[2].split()], d))
    return out


# ---------------------------------------------------------------- session reports

def is_session(name):
    return bool(re.search(r"\d_c\d+\.ps$", name))


def meta(name):
    """Rat, class number, cell folder, date, session word, tetrode and cluster of a report."""
    p = name.split("/")
    m = re.search(r"(\d{2})(\d{2})(\d{2})_(.*?)_?(\d+)_c(\d+)\.ps$", p[-1])
    mm, dd, yy, word, tet, c = m.groups()
    w = word.lower()
    arena = "square" if "squa" in w else "circle"
    light = "dark" if re.search("dar", w) else "light"
    return dict(rat=p[0], cls=int(p[2][0]), cell=int(p[3]), date=f"20{yy}-{mm}-{dd}", word=word,
                tet=int(tet), clu=int(c), arena=arena, light=light, chosen="/chosen/" in name,
                file=name, key=f"{mm}{dd}{yy}_{word}_{tet}_c{c}".lower())


def hd_curve(page):
    """Rate (Hz) in the 72 bins of 5 degrees, page 10. NaN where no bar is drawn."""
    a, b = yaxis(page)
    lab = [(x, float(s)) for x, y, s in labels(page) if y == 4761 and re.fullmatch(NUM, s)]
    # an x tick label starts 33 units left of its tick per digit
    xa, xb = axis([(x + 33 * len(str(int(v))) + (0 if v < 100 else 1), v) for x, v in lab])
    r = np.full(72, np.nan)
    for x, w, h in bars(page):
        k = int(round((xa + xb * x) / 5))
        if 0 <= k < 72:
            r[k] = h * abs(b)
    return r


def autocorr(page):
    """Counts of the autocorrelogram to +-1000 ms, page 4, as (lag centre ms, counts)."""
    a, b = yaxis(page)
    B = bars(page)
    x0, x1 = 899, 6261                                  # axis limits, -1000 and 1000 ms
    if len(B) == 0:
        return np.array([]), np.array([])
    w = np.median(B[:, 1])
    n = int(round((x1 - x0) / w / 10) * 10)
    c = np.zeros(n)
    k = np.round((B[:, 0] - x0) / (x1 - x0) * n).astype(int)
    ok = (k >= 0) & (k < n)
    np.maximum.at(c, k[ok], B[ok, 2] * abs(b))
    return -1000 + (np.arange(n) + .5) * 2000 / n, c


def waveform(page):
    """Mean and SD waveform of each channel: list of 4 arrays (3, n): lower, mean, upper."""
    out = []
    boxes = re.findall(r"gs (\d+) (\d+) (\d+) (\d+) rc\n(.*?)\ngr", page, re.S)
    for x, y, w, h, body in boxes:
        x, y, w, h = map(int, (x, y, w, h))
        pl = [p for p in polylines(body) if len(p) >= 40]
        if len(pl) < 3:
            continue
        lab = [(ly - 44, float(s)) for lx, ly, s in labels(page)
               if x - 420 < lx < x - 20 and y - 30 <= ly - 44 <= y + h + 30 and re.fullmatch(NUM, s)]
        if len(lab) < 2:
            continue
        a, b = axis(lab)
        v = np.array([a + b * p[np.argsort(p[:, 0], kind="stable"), 1] for p in pl[:3]])
        out.append(v[np.argsort(v.mean(1))])
    return out


def path(page):
    """Path (cm) and spike positions (cm), page 9, both in time order.

    The path is drawn in chunks of 300 points, each from its last point to its first; the chunks
    join up once each is reversed. The spikes are drawn from the last to the first.

    MATLAB leaves out repeated points, so samples at which the rat did not move are missing."""
    lab = labels(page)
    xa, xb = axis([(x + 33 * len(s), float(s)) for x, y, s in lab if y == 4761 and re.fullmatch(NUM, s)])
    ya, yb = yaxis(page)
    pl = polylines(page, 2)
    pl = [p for p in pl if not (len(p) == 5 and np.ptp(p[:, 0]) > 5000)]
    sp = np.array(re.findall(r"^\s*(-?\d+)\s+(-?\d+) PD\s*$", page, re.M), float).reshape(-1, 2)
    f = lambda q: np.column_stack([xa + xb * q[:, 0], ya + yb * q[:, 1]])
    pl = [f(p[::-1].astype(float)) for p in pl]
    gaps = [float(np.hypot(*(a[-1] - b[0]))) for a, b in zip(pl, pl[1:])]
    xy = np.vstack([pl[0]] + [p[1:] if g == 0 else p for p, g in zip(pl[1:], gaps)])
    return xy, f(sp[::-1]), gaps


def mask(page):
    """Field mask, page 8: {fill colour: number of 3 cm pixels}. pcolor draws 2 triangles each."""
    col = dict(re.findall(r"/(c\d+) \{ ([\d. ]+) sr\} bdef", page))
    n, cur = {}, None
    for m in re.finditer(r"^(c\d+)$|^[-\d ]+ 3 MP\nPP", page, re.M):
        if m[1]:
            cur = col.get(m[1])
        else:
            n[cur] = n.get(cur, 0) + .5
    return n


# ---------------------------------------------------------------- NeuroChaT reports

PALETTE = np.array([[255, 255, 255], [0, 0, 255], [0, 255, 127], [229, 255, 0], [255, 191, 0], [229, 0, 0]])


def _bins5(x, y):
    """The 72 rates at 0, 5, ... 355 degrees from a curve drawn every 2 degrees.

    NeuroChaT joins its 5 degree bins by straight lines and draws every second degree up to 354.
    Multiples of 10 are drawn; the others are where the lines through the two points on either
    side meet, so they are read by extending those lines (one side only at 355)."""
    v = np.interp(np.arange(0, 356, 2), x, y)
    out = np.empty(72)
    out[::2] = v[::5][:36]
    for k in range(1, 72, 2):
        i = (k - 1) // 2 * 5
        left = v[i] + (v[i + 2] - v[i]) * 5 / 4
        if k < 71:
            right = v[i + 5] - (v[i + 5] - v[i + 3]) * 5 / 4
            out[k] = (left + right) / 2
        else:
            out[k] = left
    return out


def neurochat(name):
    """Curves and maps of a NeuroChaT report (.ps or .pdf).

    Returns `all`, `cw`, `ccw` (72 bins), `mean`, `cw_mean`, `ccw_mean` (the printed values), `map`
    (30 x 30 colour levels, 0 not visited, 1 to 5 in steps of 20% of the peak) and `sectors`
    ({direction: map} for the eight 45 degree sectors)."""
    return _nc_pdf(name) if name.endswith(".pdf") else _nc_ps(name)


def _numbers(text):
    f = lambda pat: float(re.search(pat, text)[1])
    return dict(mean=f(r"Mean HD.*?= ?(-?[\d.]+)"), cw_mean=f(r"cw *= *(-?[\d.]+)"),
                ccw_mean=f(r"ccw *= *(-?[\d.]+)"))


def _nc_ps(name):
    p = pages(name)
    lab = [labels(q) for q in p]
    k2 = next(i for i, l in enumerate(lab) if any(s == "Tuning Curve" for _, _, s in l))
    k3 = next(i for i, l in enumerate(lab) if any(s.startswith("Tuning Curve \\(CW") for _, _, s in l))
    out = _numbers(" ".join(s for _, _, s in lab[k2]).replace("\\", "") + " " +
                   "".join(s for _, _, s in lab[k3]))

    def curves(k):
        xl = [(x + 33 * len(s), float(s)) for x, y, s in lab[k] if y > 7450 and re.fullmatch(NUM, s)]
        xa, xb = axis(xl)
        # tick marks give the axis exactly
        ya, yb = axis([(y - 44, float(s)) for x, y, s in lab[k] if x < 1060 and 2900 < y < 7450 and
                       re.fullmatch(NUM, s)])
        res = []
        for q in polylines(p[k], 100):
            q = q[np.argsort(q[:, 0])]
            deg = (q[:, 0] - 1115) / (6471 - 1115) * 400
            res.append(_bins5(deg, ya + yb * q[:, 1]))
        return res

    out["all"] = curves(k2)[0]
    out["cw"], out["ccw"] = curves(k3)
    im = [i for i in images(p[k3 + 1]) if i[2].shape[1] > 1]
    out["map"] = im[0][2]
    sec = {}
    c = [i for i in images(p[k3 + 2]) if i[2].shape[1] > 1]
    ctr = np.array([[m[4] + m[0] / 2, m[5] + m[3] / 2] for _, m, _ in c])
    mid = (ctr.max(0) + ctr.min(0)) / 2
    for q, (_, _, d) in zip(ctr, c):
        r = q - mid
        if np.hypot(*r) > 500:                       # y grows downwards, as the direction does
            sec[int(round(np.degrees(np.arctan2(r[1], r[0])) / 45) * 45) % 360] = d
    out["sectors"] = sec
    return out


def _nc_pdf(name):
    import pymupdf
    doc = pymupdf.open(stream=raw(name), filetype="pdf")
    txt = [q.get_text() for q in doc]
    k2 = next(i for i, t in enumerate(txt) if "Tuning Curve\n" in t)
    k3 = next(i for i, t in enumerate(txt) if "(CW & CCW)" in t)
    out = _numbers((txt[k2] + " " + txt[k3]).replace("\n", " ").replace("−", "-"))

    def curves(k):
        words = [w for w in doc[k].get_text("words") if re.fullmatch(r"\d+(\.\d+)?", w[4])]
        res = []
        paths = [(d["color"], np.array([[i[1].x, i[1].y] for i in d["items"] if i[0] == "l"] +
                                       [[i[2].x, i[2].y] for i in d["items"][-1:] if i[0] == "l"]))
                 for d in doc[k].get_drawings() if len(d["items"]) > 100]
        box = max((d["rect"] for d in doc[k].get_drawings() if d["rect"].width > 300),
                  key=lambda r: r.width * r.height)
        yl = [((w[1] + w[3]) / 2, float(w[4])) for w in words if w[2] < box.x0 + 1 and w[3] < box.y1 + 8]
        ya, yb = axis(yl)
        ya = -yb * box.y1                              # zero is the bottom edge of the axes
        for col, q in paths:
            q = q[np.argsort(q[:, 0])]
            res.append((col, _bins5((q[:, 0] - box.x0) / box.width * 400, ya + yb * q[:, 1])))
        return res

    out["all"] = curves(k2)[0][1]
    for col, v in curves(k3):
        out["cw" if col[2] > .5 else "ccw"] = v

    def grid(page, z=6):
        pm = page.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False)
        a = np.frombuffer(pm.samples, np.uint8).reshape(pm.h, pm.w, 3).astype(int)
        return lambda x0, y0, w: np.argmin(
            ((a[np.ix_(((y0 + (np.arange(30) + .5) * w / 30) * z).astype(int),
                       ((x0 + (np.arange(30) + .5) * w / 30) * z).astype(int))][:, :, None] - PALETTE) ** 2)
            .sum(3), axis=2)

    # The .pdf reports have the page layout of the .ps ones: 12 units per point, moved up by 50 points
    out["map"] = grid(doc[k3 + 1])(2983 / 12, 3493 / 12 - 50, 1620 / 12)
    g = grid(doc[k3 + 2])
    out["sectors"] = {a: g(x / 12, y / 12 - 50, 1120 / 12) for a, x, y in
                      ((45, 4829, 5917), (90, 3232, 6254), (135, 1638, 5917), (180, 1153, 4698),
                       (225, 1638, 3480), (270, 3232, 3142), (315, 4829, 3480), (0, 5242, 4698))}
    return out


# ---------------------------------------------------------------- measures

DEG = np.arange(72) * 5 + 2.5                      # bin centres; bin k covers 5k to 5k+5 degrees


def wrap(d):
    """Difference of angles, in degrees, the short way round."""
    return (np.asarray(d, float) + 180) % 360 - 180


def smooth(r, n):
    """Circular moving average over n bins (n odd; 1 leaves the curve as it is)."""
    r = np.where(np.isfinite(r), r, 0)
    if n == 1:
        return r
    return sum(np.roll(r, k) for k in range(-(n // 2), n // 2 + 1)) / n


def circ_mean(r, deg=DEG):
    """Circular mean of the tuning curve, bins weighted by rate, and its mean vector length."""
    r = np.where(np.isfinite(r), r, 0)
    z = (r * np.exp(1j * np.radians(deg))).sum() / max(r.sum(), 1e-12)
    return float(np.degrees(np.angle(z)) % 360), float(abs(z))


def largest_field(m, minpix=9):
    """Pixels of the largest set of pixels sharing a side in boolean map m (0 if under minpix)."""
    from scipy.ndimage import label
    lab, n = label(m)                               # default structure: shared sides
    if n == 0:
        return 0
    s = np.bincount(lab.ravel())[1:].max()
    return int(s) if s >= minpix else 0


def movement(xy, k=5):
    """Direction of movement at each path point (degrees), from k points before to k after."""
    n = len(xy)
    i = np.arange(n)
    d = xy[np.minimum(i + k, n - 1)] - xy[np.maximum(i - k, 0)]
    return np.degrees(np.arctan2(d[:, 1], d[:, 0])) % 360


def spike_samples(xy, sp):
    """Path point of each spike (-1 where none was found).

    A spike is drawn at the position of a path point and the spikes are in time order. Positions
    met once on the path fix the time; of these, the longest increasing series is kept (a few
    are chance matches, where the spike's own sample was not drawn). Any other spike takes the
    first point at its position between the fixed spikes before and after it."""
    from bisect import bisect_left, bisect_right
    key = lambda a: (np.round(a[:, 0] * 1000).astype(np.int64) * 10 ** 7 +
                     np.round(a[:, 1] * 1000).astype(np.int64)).tolist()
    where = {}
    for i, v in enumerate(key(xy)):
        where.setdefault(v, []).append(i)
    cand = [where.get(v, []) for v in key(sp)]
    one = [(j, c[0]) for j, c in enumerate(cand) if len(c) == 1]
    tails, at, prev = [], [], [-1] * len(one)          # longest non-decreasing subsequence
    for n, (_, i) in enumerate(one):
        q = bisect_right(tails, i)
        if q == len(tails):
            tails.append(i)
            at.append(n)
        else:
            tails[q], at[q] = i, n
        prev[n] = at[q - 1] if q else -1
    out = np.full(len(sp), -1)
    n = at[-1] if at else -1
    while n >= 0:
        out[one[n][0]] = one[n][1]
        n = prev[n]
    hi = np.full(len(sp), len(xy))
    nxt = len(xy)
    for j in range(len(sp) - 1, -1, -1):
        if out[j] >= 0:
            nxt = out[j]
        hi[j] = nxt
    cur = 0
    for j, c in enumerate(cand):
        if out[j] < 0 and c:
            q = bisect_left(c, cur)
            if q < len(c) and c[q] <= hi[j]:
                out[j] = c[q]
        if out[j] >= 0:
            cur = out[j]
    return out


def distributive(xy, sp, idx, direction, pix=3.0):
    """Distributive prediction (claims file, definition C) with `direction` for head direction.

    Returned relative to the mean rate, in 72 bins: for each direction the rate map averaged over
    the places where that direction was taken."""
    ij = np.floor((xy - xy.min(0)) / pix).astype(int)
    cell = ij[:, 0] * 1000 + ij[:, 1]
    _, inv = np.unique(cell, return_inverse=True)
    occ = np.bincount(inv).astype(float)
    ok = idx >= 0
    n = np.bincount(inv[idx[ok]], minlength=len(occ))
    rate = n / occ / (ok.sum() / len(xy))
    b = (direction // 5).astype(int) % 72
    t = np.bincount(b, minlength=72)
    return np.bincount(b, rate[inv], minlength=72) / np.maximum(t, 1)


# ---------------------------------------------------------------- Axona polar plots

def bitmap(name):
    """An uncompressed 24 bit .bmp of the deposit as an array (rows, columns, RGB)."""
    b = raw(name)
    off, w, h, bits = (int.from_bytes(b[i:i + n], "little", signed=True) for i, n in
                       ((10, 4), (18, 4), (22, 4), (28, 2)))
    assert b[:2] == b"BM" and bits == 24
    row = (w * 3 + 3) // 4 * 4
    a = np.frombuffer(b, np.uint8, row * abs(h), off).reshape(abs(h), row)[:, :w * 3].reshape(abs(h), w, 3)
    return (a[::-1] if h > 0 else a)[..., ::-1]


def polar(name):
    """Axona polar plot: radius of the tuning curve and of the distributive prediction by direction
    (72 bins), as fractions of the axis (250 pixels), whose end is the printed peak rate."""
    a = bitmap(name)[:501, :501].astype(int)
    yy, xx = np.mgrid[:501, :501]
    r = np.hypot(xx - 250, yy - 250) / 250
    th = np.degrees(np.arctan2(250 - yy, xx - 250)) % 360
    dark = a.sum(2) < 200
    dark[250, :] = dark[:, 250] = False
    # the axes' tick marks: short strokes across the axes every 25 pixels
    k = np.arange(0, 501, 25)
    for t in k:
        dark[245:256, max(t - 1, 0):t + 2] = False
        dark[max(t - 1, 0):t + 2, 245:256] = False
    dark[485:, :180] = False                           # "spks used" text
    dark[:14, 258:330] = False                         # printed rate
    yellow = (abs(a - np.array([255, 255, 0])).sum(2) < 60) & (r < .95)
    b = (th // 5).astype(int)
    def outline(m):
        out = np.full(72, np.nan)
        for q in range(72):
            s = m & (b == q)
            if s.any():
                out[q] = r[s].mean()
        return out
    return dict(curve=outline(dark), pred=outline(yellow), pred_max=float(r[yellow].max()),
                curve_max=float(r[dark].max()))


# ---------------------------------------------------------------- theta skipping

def _model(x, p):
    a1, a2, b, c1, c2, f1, f2, t1, t2, t3 = p
    return ((a1 * np.cos(2 * np.pi * f1 * x / 1000) + a2 * np.cos(2 * np.pi * f2 * x / 1000))
            * np.exp(-x / t1) + b + c1 * np.exp(-x / t2) - c2 * np.exp(-x / t3))


def _basis(x, f1, f2, t1, t2, t3):
    e = np.exp(-x / t1)
    return np.column_stack([np.cos(2 * np.pi * f1 * x / 1000) * e, np.cos(2 * np.pi * f2 * x / 1000) * e,
                            np.ones_like(x), np.exp(-x / t2), -np.exp(-x / t3)])


def fit_theta(counts, nstart=3):
    """Fit Equation 1 (Methods, Autocorrelation histograms) to an autocorrelogram of +-1000 ms.

    Parameter ranges are the paper's: amplitudes and b in [0, N] with N the peak, tau1 [0, 5000],
    tau2 [0, 100], tau3 [0, 10] ms, 6 to 12 Hz and 3 to 6 Hz. The histogram is symmetric, so the
    positive half is fitted. Bounded least squares from the best points of a grid (a standard
    choice: the paper names no routine). Returns None when there is nothing to fit."""
    from scipy.optimize import least_squares, nnls
    n = len(counts)
    if n == 0 or counts.sum() < 1:
        return None
    x = (np.arange(n // 2) + .5) * 2000 / n
    y = (counts[n // 2:] + counts[:n // 2][::-1]) / 2
    N = y.max()
    y = y / N
    grid = []
    for f1 in np.arange(6.25, 12, .5):
        for f2 in sorted({f1 / 2, 3.5, 4.5, 5.5}):
            for t1 in (200., 800., 3000.):
                q = (f1, f2, t1, 30., 5.)
                a, res = nnls(_basis(x, *q), y)
                grid.append((res, np.r_[np.minimum(a, 1), q]))
    grid.sort(key=lambda g: g[0])
    lo = np.r_[np.zeros(5), 6, 3, 1e-3, 1e-3, 1e-3]
    hi = np.r_[np.ones(5), 12, 6, 5000, 100, 10]
    sc = np.r_[np.ones(5) * .3, 1, 1, 500, 30, 5]
    best = None
    for _, p0 in grid[:nstart]:
        r = least_squares(lambda p: _model(x, p) - y, np.clip(p0, lo + 1e-6, hi - 1e-6), bounds=(lo, hi),
                          x_scale=sc, max_nfev=200)
        if best is None or r.cost < best.cost:
            best = r
    p = best.x
    T = 1000 / p[5]
    v1, v2 = _model(np.array([T, 2 * T]), p)
    f = np.linspace(40, 500, 4601)
    g = _model(f, p)
    k = np.flatnonzero((g[1:-1] > g[:-2]) & (g[1:-1] >= g[2:])) + 1
    ts = lambda u, v: float((v - u) / max(u, v)) if max(u, v) > 0 else np.nan
    osc = (p[0] * np.cos(2 * np.pi * p[5] * x / 1000) + p[1] * np.cos(2 * np.pi * p[6] * x / 1000)) * np.exp(-x / p[7])
    return dict(ts=ts(v1, v2), ts_peaks=ts(g[k[0]], g[k[1]]) if len(k) > 1 else np.nan,
                jump=float(p[1] / (p[0] + p[1])) if p[0] + p[1] > 0 else np.nan,
                f1=float(p[5]), f2=float(p[6]), ratio=float(p[5] / p[6]),
                r2=float(1 - 2 * best.cost / ((y - y.mean()) ** 2).sum()),
                power=float((osc ** 2).mean() / (y ** 2).mean()), p=p, N=float(N))


# ---------------------------------------------------------------- loading

def explored(xy, square, pix=3.0):
    """Share of the arena's 3 cm pixels that the path enters (Methods, Recording and statistical
    analysis, paragraph 1: at least 90% of the open field). The arena is taken as the disc, or the
    box, that the path spans, as its walls are not in the reports."""
    lo, ext = xy.min(0), np.ptp(xy, axis=0)
    ij = np.floor((xy - lo) / pix).astype(int)
    seen = np.zeros(ij.max(0) + 1, bool)
    seen[ij[:, 0], ij[:, 1]] = True
    c = (np.indices(seen.shape) + .5) * pix
    inside = (np.hypot(c[0] - ext[0] / 2, c[1] - ext[1] / 2) <= ext.mean() / 2) | square
    return float(seen[inside].mean())


def session(name):
    """Everything the notebook uses from one session report, reduced as it loads."""
    p = pages(name)
    r = meta(name)
    xy, sp, gaps = path(p[8])
    ix = spike_samples(xy, sp)
    md = movement(xy)
    _, ac = autocorr(p[3])
    mf = re.search(r"Max\. Freq: ([\d.]+)Hz", p[4])
    m = mask(p[7])
    t = np.bincount((md // 5).astype(int) % 72, minlength=72)
    n = np.bincount((md[ix[ix >= 0]] // 5).astype(int) % 72, minlength=72)
    visited = int(sum(m.values()))
    # The square is 60 x 60 cm, about 350 pixels of 3 cm; the circle about 720. One day's square
    # session (2013-01-01) has no "square" in its name, so the arena is taken from the area.
    r.update(arena="square" if visited < 450 else "circle", named_square="squa" in r["word"].lower(),
             hd=hd_curve(p[9]), ac=ac, wave=waveform(p[0]), npath=len(xy), nspikepos=len(sp),
             nmatched=int((ix >= 0).sum()), maxgap=max(gaps, default=0.0), extent=np.ptp(xy, axis=0),
             explored=explored(xy, visited < 450), move_t=t,
             move_hd=n / np.maximum(t, 1), pred=distributive(xy, sp, ix, md), visited=visited,
             field=int(m.get("0.500000 0.000000 0.000000", 0)), nfieldcolours=len(m),
             maxmap=float(mf[1]) if mf else np.nan, fit=fit_theta(ac))
    return r


def _worker_start():
    reset()


def load_sessions(processes=4):
    """All session reports, sorted by unit and date (light before dark, then tetrode)."""
    from multiprocessing import get_context
    names = [f for f in files() if is_session(f)]
    reset()
    with get_context("fork").Pool(processes, initializer=_worker_start) as pool:
        out = pool.map(session, names, chunksize=8)
    out.sort(key=lambda r: (r["rat"], r["cls"], r["cell"], r["date"], r["light"] == "dark", r["tet"], r["clu"]))
    return out


def property_table():
    """Rows of the `Properties of cells` tables: {(rat, key): {column: value}}. The .xls files are
    tab-separated text."""
    out = {}
    for f in files():
        if f.endswith(".xls"):
            rows = raw(f).decode("latin1").splitlines()
            head = [c.strip() for c in rows[0].split("\t")]
            for line in rows[1:]:
                c = [x.strip() for x in line.split("\t")]
                if len(c) == len(head):
                    out[(f.split("/")[0], c[0].lower())] = {h: (v if i == 0 else float(v))
                                                            for i, (h, v) in enumerate(zip(head, c))}
    return out


def neurochat_key(name):
    m = re.search(r"(\d{6}_.*)_tet_(\d+)_cell_(\d+)", name.split("/")[-1])
    return name.split("/")[0], f"{m[1]}_{m[2]}_c{m[3]}".lower()


def load_neurochat():
    """NeuroChaT reports of the HD cells: {(rat, key): report}."""
    return {neurochat_key(f): dict(neurochat(f), file=f) for f in files()
            if re.search(r"_tet_\d+_cell_\d+\.(ps|pdf)$", f)}


def load_polar():
    """Axona polar plots of the HD cells, one per folder: {folder: plot}.

    Of the 92 files named "polar plot", 13 are left out, all in the folders of Rat_1_11 HD cell 6:
    the eight "polar plot day<n>.bmp", which are one folder's second set (the notebook compares each
    with the session of its day), and five "polar plot R11 44 <condition>.bmp", which hold firing maps."""
    return {f.rsplit("/", 1)[0]: polar(f) for f in files()
            if f.endswith(".bmp") and "polar plot" in f and "day" not in f and "plot R11 44" not in f}
