"""Loading CRCNS eye-1 and running the salience model of Itti (2006) at eye position.

Data set: crcns:eye-1/unversioned (doi:10.6080/K0TD9V7F). Files are read in place from the public
bucket, opening the zip archives with range requests; nothing is written to disk.

Where each parameter comes from. "Paper" is Itti (2006), Visual Cognition 14:959-984. "JEI" is Itti &
Koch (2001b), J Electronic Imaging 10:161-169, which the paper cites for the competition. "Toolkit" is
the iLab Neuromorphic Vision Toolkit (github.com/mezl/saliency at commit
2d930acb36611264761c2f93f11ed1d98db43d19), by the same laboratory; the paper does not cite it, so
what is taken from it is an ASSUMPTION for details that the paper and JEI leave open.

- 12 features in 5 categories, 9-level dyadic pyramids, centre scales 2-4, surround = centre + 3 or 4,
  map at scale 4, leaky integration with a 500 ms time constant: paper, Methods, Baseline model.
- One iteration of competition within each map, then one on the sum of a feature's six maps: paper,
  same section. Its form (map scaled to 0-1, difference of Gaussians with sigma 2% and 25% of the map
  width, strengths 0.5 and 1.5, inhibition of 2% of the maximum, truncated borders): JEI, eq. 3-5.
- How the features combine (the claims file's [implementation]). Three orders are computed.
  `R` (main): each category's features are summed into one map, which competes once more when it holds
  several features, is divided by its number of maps, and is added to the others without competition
  between categories. This is Itti, Koch & Niebur (1998), cited by the paper for the model ("conspicuity
  maps", "different modalities contribute independently to the saliency map"), with the paper's
  competition in place of the 1998 operator. The division is the toolkit's. ASSUMPTION, adopted before
  any score at eye position was computed because it matches the map printed in Figure 4a better than `M`.
  `M`: the 12 features after the two competitions of the Methods, added with equal weight.
  `T`: `R` with the toolkit's last competition across categories, of which only the legend of Figure 1
  speaks; the claims file follows the Methods there, so this is a variant.
- Intensity (R+G+B)/3, colour opponencies on luminance-normalised RGB with pixels below 10% luminance
  set to 0, 5-tap Gaussian pyramids, oriented pyramids from a 9-tap Laplacian pyramid, flicker as the
  absolute difference of successive inputs, Reichardt motion energy with a one-pixel shift at each
  scale and a threshold of 3, border attenuation of the centre-surround maps, 9-tap decimation to
  scale 4: toolkit (ColorOps.C, PyramidOps.C, FilterOps.C, FlickerChannel.C, PyrBuilder.C,
  DirectionChannel.C, SingleChannel.C, fancynorm.C). ASSUMPTION.
- Foveation: paper, eq. 1-2 (9 x 9 Gaussian pyramid, 3/4-chamfer distance to a 2 degree disc, linear
  interpolation between levels). `reach` is the distance at which the coarsest level is used, so K is
  (levels - 1) / reach. The paper gives no value and speaks of "a scaling constant". ASSUMPTION (main
  setting, reach=530): one constant for both variants, reading (b) of the claims file's [K]. The view printed
  in Figure 4b (640 pixels wide) fits 400 best and those of Figure 3 (1024 wide) fit 600 to 800; of the claims
  file's two readings, 400 and 530, the second has the smaller misfit to the two figures together. 400 and 640
  pixels in both variants, and 400 in NS.F with 640 in S.F (half the diagonal of each input), are readings.
- S.F: paper, Figure 3 and Input shifting and embedding (photograph 2048 x 1400, field of view
  1024 x 768 centred at the eye). ASSUMPTION: the leaky integrators stay in the coordinates of the view, so
  they move with the eye (the paper has "an eye-centred representation" and speaks of "smearing of the
  saliency map during saccades"; it does not say in which frame the integrators are). ASSUMPTION: the photograph is used at its printed brightness (the paper
  says the one used was slightly darker, not by how much), the yellow rectangle drawn on it is filled in
  from its two sides, and where the view passes the edge of the photograph it is grey (level 64).
- Sampling area: display minus 48 pixels (paper, Results, paragraph 3). Metric: paper, equation 3.
"""
import functools
import io
import multiprocessing
import os
import time
import zipfile
import zlib
from concurrent.futures import ProcessPoolExecutor, as_completed

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_v, "1")          # one thread each: the work is spread over processes

import av  # noqa: E402
import cv2
import fsspec
import numba as nb
import numpy as np
import pymupdf
import requests

cv2.setNumThreads(1)

BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/eye-1/"
ROOT = "CRCNS-DataShare/"
FRAME_MS = 33.185            # paper, Methods, and the data set's README
RATE = 240.0                 # Hz, paper and file headers
PPD = 23                     # pixels per degree, file headers
CATS = ("colour", "flicker", "intensity", "orientation", "motion")
OBSERVERS = ("CZ", "JA", "JZ", "ND", "NM", "RC", "VC", "VN")

# the author's copy of the paper, which embeds the photograph of Figure 3 at full size
FIGURES_URL = ("https://web.archive.org/web/20060530174300id_/"
               "http://ilab.usc.edu:80/publications/doc/Itti06vc.pdf")
FIGURES_SHA256 = "3e22910941aa4e0230892345fb5d32d601935c721ea4b133531f4c8e7bee5eee"
PHOTO_XREF, PASTE = 319, (660, 544)   # PASTE: top left of the clip in the photograph (checked in the notebook)


# ------------------------------------------------------------------ loading
def _retry(f, n=6):
    for k in range(n):
        try:
            return f()
        except Exception:
            if k == n - 1:
                raise
            time.sleep(5 * 2 ** k)


def open_zip(i):
    return _retry(lambda: zipfile.ZipFile(
        fsspec.open(f"{BASE}crcns-eye1-{i}.zip", block_size=2 ** 21).open()))


def read_text(z, name):
    return z.read(ROOT + name).decode("latin1")


def clip_frames(z):
    """Frames of each original clip as MPGSIZES.txt lists them."""
    t = read_text(z, "MPGSIZES.txt").split("# Number of video frames in each MTYV")[0]
    return {a[0][:-4]: int(a[1]) for a in (l.split() for l in t.splitlines() if l.strip() and l[0] != "#")}


def load_traces():
    """{(clip, observer): (header lines, array of x, y, pupil, status)} for the original experiment."""
    out = {}
    for i in (2, 4):
        z = open_zip(i)
        for n in z.namelist():
            if "data-orig/" in n and n.endswith(".e-ceyeS"):
                lines = z.read(n).decode().splitlines()
                s, c = n.split("/")[-2:]
                a = np.array([l.split()[:4] for l in lines[3:] if l.strip()], float)
                out[c.split(".")[0], s] = (lines[:3], a)
    return out


@functools.lru_cache(maxsize=40)
def read_clip(clip):
    return _retry(lambda: open_zip(1).read(f"{ROOT}stimuli/{clip}.mpg"))


def decode(mpg):
    """Frames of an MPEG clip, RGB uint8."""
    with av.open(io.BytesIO(mpg)) as c:
        for f in c.decode(video=0):
            yield f.to_ndarray(format="rgb24")


def figure_images(xrefs):
    """Images embedded in the author's copy of the paper, RGB."""
    import hashlib

    def get():
        r = requests.get(FIGURES_URL, timeout=120)
        r.raise_for_status()
        if hashlib.sha256(r.content).hexdigest() != FIGURES_SHA256:
            raise ValueError("the archived paper is not the file this entry was written with")
        return r.content
    doc = pymupdf.open(stream=_retry(get), filetype="pdf")
    out = {}
    for x in xrefs:
        p = pymupdf.Pixmap(doc, x)
        out[x] = np.frombuffer(p.samples, np.uint8).reshape(p.height, p.width, p.n)[..., :3].copy()
    return out


def clean_photo(photo):
    """The photograph without the yellow rectangle drawn on it (filled in from its two sides)."""
    r, g, b = (photo[..., k].astype(int) for k in range(3))
    band = np.zeros(photo.shape[:2], bool)
    band[394:414] = band[1170:1190] = True
    band[:, 384:404] = band[:, 1418:1438] = True
    m = (band & (r > 170) & (g > 150) & (b < 130)).astype(np.uint8)
    return cv2.inpaint(photo, cv2.dilate(m, np.ones((7, 7), np.uint8)), 5, cv2.INPAINT_TELEA)


# ------------------------------------------------------------------ the paper's selection of clips
CATEGORIES = ("beverly", "gamecube", "monica", "saccadetest", "standard", "tv-action", "tv-ads", "tv-announce",
              "tv-music", "tv-news", "tv-sports", "tv-talk")    # Itti (2004), cited by the paper, lists these 12


def category(clip):
    return clip.rstrip("0123456789")


def first_three(traces, clip, observers):
    """Paper, Methods: the first three traces of a clip among the selected observers, in alphabetical order."""
    return [o for o in sorted(observers) if (clip, o) in traces][:3]


def candidate_selections(frames, traces, observers, total=13770, lo=309, hi=2083):
    """Every set of 15 clips that follows the paper's rule and has its counts.

    Two clips from each category with at least two, except the last such category, and the jumping disk
    (saccadetest); shortest `lo`, longest `hi`, `total` frames; three traces per clip.
    """
    import collections
    import itertools
    cats = [c for c in CATEGORIES if sum(category(k) == c for k in frames) >= 2][:-1]
    pairs = [[q for q in itertools.combinations([k for k in frames if category(k) == c], 2)
              if all(lo <= frames[k] <= hi and len(first_three(traces, k, observers)) == 3 for k in q)] for c in cats]
    n = lambda ps: sum(frames[k] for q in ps for k in q)         # noqa: E731
    left = collections.defaultdict(list)
    for ps in itertools.product(*pairs[:3]):
        left[n(ps)].append(ps)
    out = []
    for qs in itertools.product(*pairs[3:]):
        for ps in left.get(total - frames["saccadetest"] - n(qs), ()):
            c = [k for q in ps + qs for k in q]
            if min(frames[k] for k in c) == lo and max(frames[k] for k in c) == hi:
                out.append(tuple(sorted(c + ["saccadetest"])))
    return sorted(out)


# ------------------------------------------------------------------ filters
F32 = nb.float32


@nb.njit(fastmath=True, cache=False)
def _low_dec(a, k, dec):
    """Low-pass with a symmetric kernel truncated at the borders, keeping every `dec`-th sample."""
    h, w = a.shape
    r = len(k) // 2
    h2, w2 = max(h // dec, 1), max(w // dec, 1)
    t = np.zeros((h2, w), F32)
    for j in range(h2):
        y = j * dec
        s = F32(0)
        for q in range(-r, r + 1):
            if 0 <= y + q < h:
                s += k[q + r]
        for q in range(-r, r + 1):
            if 0 <= y + q < h:
                c = F32(k[q + r] / s)
                src, dst = a[y + q], t[j]
                for i in range(w):
                    dst[i] += c * src[i]
    out = np.zeros((h2, w2), F32)
    for i in range(w2):
        x = i * dec
        if x - r >= 0 and x + r < w:
            continue
        s = F32(0)
        for q in range(-r, r + 1):
            if 0 <= x + q < w:
                s += k[q + r]
        for j in range(h2):
            v = F32(0)
            for q in range(-r, r + 1):
                if 0 <= x + q < w:
                    v += k[q + r] * t[j, x + q]
            out[j, i] = v / s
    lo, hi = -(-r // dec), (w - 1 - r) // dec
    for j in range(h2):
        row, o = t[j], out[j]
        for i in range(lo, min(hi, w2 - 1) + 1):
            v = F32(0)
            for q in range(len(k)):
                v += k[q] * row[i * dec - r + q]
            o[i] = v
    return out


K5 = np.array([1, 4, 6, 4, 1], np.float32) / 16
K9 = np.array([1, 8, 28, 56, 70, 56, 28, 8, 1], np.float32) / 256


@nb.njit(fastmath=True, parallel=False)
def _channels(rgb):
    """Intensity and the red-green and blue-yellow opponencies (toolkit, getRGBY)."""
    h, w = rgb.shape[:2]
    I, RG, BY = np.empty((h, w), F32), np.empty((h, w), F32), np.empty((h, w), F32)
    for j in range(h):
        for i in range(w):
            r, g, b = F32(rgb[j, i, 0]), F32(rgb[j, i, 1]), F32(rgb[j, i, 2])
            s = r + g + b
            I[j, i] = s / F32(3)
            f = F32(255) / max(s, F32(1)) if s >= F32(76.5) else F32(0)
            r *= f
            g *= f
            b *= f
            red = max(r - F32(.5) * (g + b), F32(0))
            gre = max(g - F32(.5) * (r + b), F32(0))
            bl = b - F32(.5) * (r + g)
            ye = min(max(F32(-2) * (bl + abs(r - g)), F32(0)), F32(255))
            RG[j, i] = red - gre
            BY[j, i] = max(bl, F32(0)) - ye
    return I, RG, BY


def gauss_pyr(a):
    p = [a]
    for _ in range(8):
        p.append(_low_dec(p[-1], K5, 2))
    return p


@nb.njit(fastmath=True)
def _attenuate(a, size):
    h, w = a.shape
    size = min(size, w // 2, h // 2)
    inc = F32(1.0 / (size + 1))
    for q in range(size):
        c = inc * (q + 1)
        for i in range(w):
            a[q, i] *= c
            a[h - 1 - q, i] *= c
        for j in range(h):
            a[j, q] *= c
            a[j, w - 1 - q] *= c


@nb.njit(fastmath=True)
def _cs(c, s):
    """|centre - surround|, the surround read at the nearest pixel (toolkit, centerSurround)."""
    h, w = c.shape
    sh, sw = s.shape
    fy, fx = h // sh, w // sw
    o = np.empty((h, w), F32)
    for j in range(h):
        y = min(j // fy, sh - 1)
        for i in range(w):
            o[j, i] = abs(c[j, i] - s[y, min(i // fx, sw - 1)])
    _attenuate(o, max(h, w) // 20)
    return o


@nb.njit(fastmath=True)
def _reichardt(u, v, dx, dy):
    """max(0, u(t) shift[u](t-1) - u(t-1) shift[u](t)) above a threshold of 3 (toolkit)."""
    h, w = u.shape
    o = np.zeros((h, w), F32)
    for j in range(max(dy, 0), h + min(dy, 0)):
        for i in range(max(dx, 0), w + min(dx, 0)):
            r = u[j, i] * v[j - dy, i - dx] - v[j, i] * u[j - dy, i - dx]
            if r >= F32(3):
                o[j, i] = r
    return o


@nb.njit(fastmath=True)
def _modulate(a, c, s):
    return a * c, a * s


def _gauss_matrix(n, sigma, coef, maxhw):
    """Truncated-border Gaussian convolution along one axis, as a matrix (JEI, eq. 5; toolkit)."""
    hw = min(int(sigma * np.sqrt(-2 * np.log(0.01))), maxhw)
    x = np.arange(-hw, hw + 1)
    g = coef / (sigma * np.sqrt(2 * np.pi)) * np.exp(-x ** 2 / (2 * sigma ** 2))
    m = np.zeros((n, n))
    for i in range(n):
        j = i + x
        ok = (j >= 0) & (j < n)
        m[i, j[ok]] = g[ok] * g.sum() / g[ok].sum()
    return m.astype(np.float32)


class Model:
    """The salience model on successive inputs of one size. `step` returns the maps of one input."""

    def __init__(self, w, h):
        self.w, self.h, self.mw, self.mh = w, h, w // 16, h // 16
        hw = min(self.mw, self.mh) // 2 - 1
        siz = max(self.mw, self.mh)
        self.g = [(_gauss_matrix(self.mh, s * siz, c, hw), _gauss_matrix(self.mw, s * siz, c, hw).T.copy())
                  for s, c in ((0.02, 0.5), (0.25, 1.5))]
        self.trig = {}
        for lev in range(2, 9):
            lw, lh = max(w >> lev, 1), max(h >> lev, 1)
            x, y = np.meshgrid(np.arange(lw) - lw // 2, np.arange(lh) - lh // 2)
            for t in (0, 45, 90, 135):
                a = 2.6 * (np.cos(np.radians(t + 90)) * x + np.sin(np.radians(t + 90)) * y)
                self.trig[lev, t] = np.cos(a).astype(np.float32), np.sin(a).astype(np.float32)
        self.reset()

    def reset(self):
        self.prev = self.prev_pyr = None

    def compete(self, m, scale):
        """One iteration of the competition on a stack of maps."""
        m = np.maximum(m, 0)
        if scale:
            lo = m.min((1, 2), keepdims=True)
            hi = m.max((1, 2), keepdims=True)
            m = np.where(hi > lo, (m - lo) / np.where(hi > lo, hi - lo, 1), 0)
        (ey, ex), (iy, ix) = self.g
        return np.maximum(m + ey @ m @ ex - iy @ m @ ix - 0.02 * m.max((1, 2), keepdims=True), 0)

    def _six(self, pyr):
        out = []
        for c in (2, 3, 4):
            for d in (3, 4):
                m = _cs(pyr[c], pyr[c + d])
                for _ in range(4 - c):
                    m = _low_dec(m, K9, 2)
                out.append(m)
        return out

    def step(self, rgb, dt_ms=FRAME_MS):
        """Maps at scale 4 of the input: 5 categories of M, 5 categories of R, and the sum of T."""
        I, RG, BY = _channels(rgb)
        ip = gauss_pyr(I)
        maps = self._six(gauss_pyr(RG)) + self._six(gauss_pyr(BY))
        if self.prev is None:                      # no flicker or motion on the first input
            self.prev, self.prev_pyr = I, ip
        maps += self._six(gauss_pyr(np.abs(I - self.prev)))
        maps += self._six(ip)
        dec = _low_dec(_low_dec(I, K9, 2), K9, 2)
        lap = {}
        for lev in range(2, 9):
            lpf = _low_dec(dec, K9, 1)
            lap[lev] = dec - lpf
            dec = lpf[::2, ::2][:max(self.h >> (lev + 1), 1), :max(self.w >> (lev + 1), 1)].copy()
        for t in (0, 45, 90, 135):
            p = {}
            for lev in range(2, 9):
                re, im = _modulate(lap[lev], *self.trig[lev, t])
                e = np.hypot(_low_dec(re, K9, 1), _low_dec(im, K9, 1))
                _attenuate(e, 5)
                p[lev] = e
            maps += self._six(p)
        for dx, dy in ((1, 0), (0, -1), (-1, 0), (0, 1)):
            maps += self._six({lev: _reichardt(ip[lev], self.prev_pyr[lev], dx, dy) for lev in range(2, 9)})
        # the flicker reference follows the input with a 30 ms time constant (toolkit); at the frame
        # rate this is the previous frame
        f = min(dt_ms / 30.0, 1.0)
        self.prev = I if f == 1 else (self.prev * np.float32(1 - f) + I * np.float32(f))
        self.prev_pyr = ip
        m = self.compete(np.stack(maps), True).reshape(12, 6, self.mh, self.mw).sum(1)
        feat = self.compete(m, False)
        groups = ((0, 2), (2, 3), (3, 4), (4, 8), (8, 12))
        cats = np.stack([feat[a:b].sum(0) for a, b in groups])
        tk = np.stack([(self.compete(cats[k:k + 1], False)[0] if b - a > 1 else cats[k]) / (6 * (b - a))
                       for k, (a, b) in enumerate(groups)])
        return np.concatenate([cats, tk, self.compete(tk.sum(0)[None], True)])


# ------------------------------------------------------------------ foveation
class Foveator:
    """Paper, equations 1 and 2. `reach`: distance in pixels at which the coarsest level is used."""

    def __init__(self, w, h, reach, levels=4):
        self.w, self.h, self.n = w, h, levels
        m = np.full((2 * h + 1, 2 * w + 1), 255, np.uint8)
        y, x = np.ogrid[-h:h + 1, -w:w + 1]
        m[x ** 2 + y ** 2 <= PPD ** 2] = 0                      # disc of 2 degrees diameter
        d = _chamfer(m)
        self.s = np.minimum(d * ((levels - 1) / reach), levels - 1).astype(np.float32)

    def __call__(self, rgb, ex, ey):
        ex, ey = int(np.clip(ex, 0, self.w - 1)), int(np.clip(ey, 0, self.h - 1))
        p = [rgb]
        for _ in range(self.n - 1):
            p.append(cv2.sepFilter2D(p[-1], -1, K9, K9, borderType=cv2.BORDER_REPLICATE)[::2, ::2].copy())
        # every level at full size, read at (x, y) / 2^level with linear interpolation
        up = [rgb] + [cv2.warpAffine(q, np.array([[0.5 ** k, 0, 0], [0, 0.5 ** k, 0]]), (self.w, self.h),
                                     flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
                      for k, q in enumerate(p) if k]
        return _blend(np.stack(up), self.s[self.h - ey:2 * self.h - ey, self.w - ex:2 * self.w - ex])


@nb.njit
def _chamfer(m):
    h, w = m.shape
    d = np.where(m > 0, 1e6, 0.0)
    for j in range(h):
        for i in range(w):
            for dy, dx, c in ((0, -1, 3), (-1, 0, 3), (-1, -1, 4), (-1, 1, 4)):
                if 0 <= j + dy < h and 0 <= i + dx < w:
                    d[j, i] = min(d[j, i], d[j + dy, i + dx] + c)
    for j in range(h - 1, -1, -1):
        for i in range(w - 1, -1, -1):
            for dy, dx, c in ((0, 1, 3), (1, 0, 3), (1, 1, 4), (1, -1, 4)):
                if 0 <= j + dy < h and 0 <= i + dx < w:
                    d[j, i] = min(d[j, i], d[j + dy, i + dx] + c)
    return d / 3


@nb.njit(fastmath=True)
def _blend(up, s):
    """Linear interpolation between the levels of `up` at the fractional levels `s`."""
    n, h, w = up.shape[:3]
    out = np.empty((h, w, 3), np.uint8)
    acc = np.empty((w, 3), F32)
    for j in range(h):
        acc[:] = F32(0.5)
        for l in range(n):                                      # noqa: E741
            u, r = up[l, j], s[j]
            for i in range(w):
                f = max(F32(1) - abs(r[i] - F32(l)), F32(0))
                acc[i, 0] += f * u[i, 0]
                acc[i, 1] += f * u[i, 1]
                acc[i, 2] += f * u[i, 2]
        o = out[j]
        for i in range(w):
            o[i, 0], o[i, 1], o[i, 2] = np.uint8(acc[i, 0]), np.uint8(acc[i, 1]), np.uint8(acc[i, 2])
    return out


# ------------------------------------------------------------------ scores
# columns of the scores, all from the 11 maps of Model.step
COLS = (["salience R", "salience M", "salience T"] + [f"{c} R" for c in CATS]
        + [f"{c} R integrated" for c in CATS] + [f"{c} M" for c in CATS])
NC = len(COLS)
TAU = 500.0                                                     # ms, paper, Methods


def _columns(maps):
    """(maps that are integrated: salience R, M, T and the categories of R; instantaneous maps)."""
    m, r, t = maps[:5], maps[5:10], maps[10:11]
    lin = np.concatenate([r.sum(0)[None], m.sum(0)[None], t, r])
    return lin.astype(np.float32), np.concatenate([r, m]).astype(np.float32)


@nb.njit(fastmath=True)
def _score(V, I, D, w, area, ecell, u, out_h, out_r, b4, out_4):
    """Equation 3 at one sample. V, I: integrator state and input; w: weight left of V. area: cells."""
    n = len(area)
    nl, nd = V.shape[0], D.shape[0]
    for c in range(nl + nd):
        mx, s, m4, s4, n4 = F32(-1e30), 0.0, F32(-1e30), 0.0, 0
        for q in range(n):
            k = area[q]
            v = I[c, k] + (V[c, k] - I[c, k]) * w if c < nl else D[c - nl, k]
            s += v
            mx = max(mx, v)
            if c == 0 and b4[q]:
                s4 += v
                m4 = max(m4, v)
                n4 += 1
        v = I[c, ecell] + (V[c, ecell] - I[c, ecell]) * w if c < nl else D[c - nl, ecell]
        d = mx - s / n
        if d > 1e-7 * mx and mx > 0:
            out_h[c] = (mx - v) / d
            for j in range(len(u)):
                k = area[min(int(u[j] * n), n - 1)]
                x = I[c, k] + (V[c, k] - I[c, k]) * w if c < nl else D[c - nl, k]
                out_r[c, j] = (mx - x) / d
        if c == 0 and n4 > 0 and m4 > s4 / n4:
            out_4[0] = (m4 - v) / (m4 - s4 / n4)


# order in which _score fills its output -> COLS
_ORDER = [0, 1, 2] + [8 + k for k in range(5)] + [3 + k for k in range(5)] + [13 + k for k in range(5)]


def _area(x0, y0, mw, mh, border):
    """Map cells whose centre lies in the 640 x 480 display (top left at x0, y0) minus `border` pixels."""
    x, y = np.arange(mw) * 16 + 8, np.arange(mh) * 16 + 8
    ok = ((x > x0 + border) & (x < x0 + 640 - border))[None] & ((y > y0 + border) & (y < y0 + 480 - border))[:, None]
    return ok.ravel()


def n_samples(trace, onset, nframes):
    """240 Hz samples recorded while the clip was shown."""
    return min(len(trace) - onset, int(np.ceil(nframes * FRAME_MS * RATE / 1000)))


def score_clip(clip, variant, traces, nframes, draws, onset=270, reach=530, levels=4, refresh="frame",
               photo=None, limit=None):
    """Scores of one clip under one model variant.

    traces: {observer: array of x, y, pupil, status}; draws: {observer: (samples, k) uniform numbers}.
    Returns {observer: {human (samples, NC), random (samples, len(MAIN), k), random_all (samples, NC, claims)
    for the first seed of each claim that draws, border4 (samples,), salience R at the eye with a border of 64 pixels}}, NaN where the metric is
    undefined (a flat map). NS.NF scores all observers in one pass over the clip.
    onset: samples dropped before the first frame (the README's first frame is sample 271, so 270). refresh: "frame" or "sample" (240 Hz).
    """
    if variant != "NS.NF" and len(traces) > 1:
        out = {}
        for o in traces:
            out.update(score_clip(clip, variant, {o: traces[o]}, nframes, {o: draws[o]}, onset, reach, levels,
                                  refresh, photo, limit))
        return out
    sf = variant == "S.F"
    W, H = (1024, 768) if sf else (640, 480)
    model, mw, mh = Model(W, H), W // 16, H // 16
    fov = None if variant == "NS.NF" else Foveator(W, H, reach, levels)
    if sf:                                     # the crop can pass the edge of the photograph: grey border
        pad = 520
        canvas = np.full((1400 + 2 * pad, 2048 + 2 * pad, 3), 64, np.uint8)
        canvas[pad:pad + 1400, pad:pad + 2048] = photo
        px, py = PASTE[0] + pad, PASTE[1] + pad
    else:
        area = np.flatnonzero(_area(0, 0, mw, mh, 48))
        b4 = _area(0, 0, mw, mh, 64)[area]
    out = {}
    for o, tr in traces.items():
        n = n_samples(tr, onset, nframes)
        out[o] = {"human": np.full((n, NC), np.nan, np.float32),
                  "random": np.full((n, NC, draws[o].shape[1]), np.nan, np.float32),
                  "border4": np.full(n, np.nan, np.float32)}
    dt_s = 1000 / RATE
    V = np.zeros((8, mw * mh), np.float32)
    first = next(iter(traces))
    xy = {o: tr[onset:, :2] for o, tr in traces.items()}
    t_in = 0.0                                                   # time of the last input
    shown = None

    def see(frame, ex, ey):
        if variant == "NS.NF":
            return frame
        if not sf:
            return fov(frame, ex, ey)
        cx, cy = int(np.clip(ex, -300, 940)), int(np.clip(ey, -300, 780))
        canvas[py:py + 480, px:px + 640] = frame
        x, y = px + cx - W // 2, py + cy - H // 2
        return fov(canvas[y:y + H, x:x + W], W // 2, H // 2)

    for k, frame in enumerate(decode(read_clip(clip))):
        if k >= nframes or (limit and k >= limit):
            break
        t0 = k * FRAME_MS
        s0, s1 = int(np.ceil(t0 / dt_s - 1e-9)), int(np.ceil((k + 1) * FRAME_MS / dt_s - 1e-9))
        steps = [(t0, s0, s1)] if refresh == "frame" else [(t0 if s == s0 else s * dt_s, s, s + 1)
                                                         for s in range(s0, s1)]
        for t, a, b in steps:
            i = min(a, len(xy[first]) - 1)
            ex, ey = np.rint(xy[first][i])
            maps = model.step(see(frame, ex, ey), max(t - t_in, 1e-3) if k or a > s0 else FRAME_MS)
            if k or a > s0:
                f = np.exp(-(t - t_in) / TAU)
                V = I + (V - I) * np.float32(f)                  # noqa: F821 (input of the previous step)
            lin, D = _columns(maps)
            I, D = lin.reshape(8, -1), D.reshape(10, -1)         # noqa: E741
            t_in = t
            if sf:                                               # display in the field of view
                x0, y0 = W // 2 - int(ex), H // 2 - int(ey)
                area = np.flatnonzero(_area(x0, y0, mw, mh, 48))
                b4 = _area(x0, y0, mw, mh, 64)[area]
            for o in traces:
                r = out[o]
                for s in range(a, min(b, len(r["human"]))):
                    x, y = xy[o][s]
                    if sf:
                        x, y = W // 2 + x - ex, H // 2 + y - ey
                    cell = (int(np.clip(y // 16, 0, mh - 1)) * mw + int(np.clip(x // 16, 0, mw - 1)))
                    if refresh == "frame":
                        w = np.exp(-(s * dt_s - t) / TAU)
                    else:                                        # the input is held until the next sample
                        w = np.exp(-dt_s / TAU)
                    _score(V, I, D, np.float32(w), area, cell, draws[o][s], r["human"][s], r["random"][s], b4,
                           r["border4"][s:s + 1])
    for r in out.values():
        r["human"], q = r["human"][:, _INV], r["random"][:, _INV]
        r["random"], r["random_all"] = q[:, MAIN], q[:, :, ::max(q.shape[2] // len(DRAW_CLAIMS), 1)].copy()
    return out


_INV = np.argsort(_ORDER)
MAIN = [0, 3, 4, 5, 6, 7]                                       # salience R and the five categories of R


@nb.njit(fastmath=True)
def _human_map(px, py, ok, tx, ty, u, use_max, inside, sd, decay):
    """Scores of a target's gaze on a leaky map of Gaussian blobs at the predictors' gaze (map pixels)."""
    n, m = px.shape
    H, W = inside.shape
    V = np.zeros((H, W))
    ys, xs = np.nonzero(inside)
    out_h, out_r = np.full(n, np.nan), np.full(u.shape, np.nan)
    gx, gy = np.empty((m, W)), np.empty((m, H))
    for t in range(n):
        for q in range(m):
            for i in range(W):
                gx[q, i] = np.exp(-(i + 0.5 - px[t, q]) ** 2 / (2 * sd * sd))
            for j in range(H):
                gy[q, j] = np.exp(-(j + 0.5 - py[t, q]) ** 2 / (2 * sd * sd))
        for j in range(H):
            for i in range(W):
                a = 0.0
                for q in range(m):
                    if ok[t, q]:
                        g = gx[q, i] * gy[q, j]
                        a = max(a, g) if use_max else a + g
                V[j, i] = a + (V[j, i] - a) * decay
        mx, s = -1.0, 0.0
        for q in range(len(ys)):
            v = V[ys[q], xs[q]]
            s += v
            mx = max(mx, v)
        s /= len(ys)
        if mx - s > 1e-12:
            out_h[t] = (mx - V[ty[t], tx[t]]) / (mx - s)
            for k in range(u.shape[1]):
                q = min(int(u[t, k] * len(ys)), len(ys) - 1)
                out_r[t, k] = (mx - V[ys[q], xs[q]]) / (mx - s)
    return out_h, out_r


def human_derived(predictors, target, n, draws, onset=270, combine="sum", sd=0.7, tau=TAU):
    """Paper, Results: blobs (sd in degrees) at the predictors' current gaze, with the dynamics of the map.

    A predictor with no position (loss of tracking) adds no blob. Returns (score at gaze, scores at random).
    """
    L = min([n] + [len(p) - onset for p in predictors])
    P = np.stack([p[onset:onset + L] for p in predictors], 1)
    T = target[onset:onset + L]
    inside = _area(0, 0, 40, 30, 48).reshape(30, 40)
    h, r = _human_map(P[..., 0] / 16, P[..., 1] / 16, P[..., 3] != 5,
                      np.clip(T[:, 0] // 16, 0, 39).astype(np.int64), np.clip(T[:, 1] // 16, 0, 29).astype(np.int64),
                      draws[:L].astype(np.float64), combine == "max", inside, sd * PPD / 16,
                      np.exp(-1000 / RATE / tau) if tau else 0.0)
    pad = np.full(n - L, np.nan)
    return np.concatenate([h, pad]), np.concatenate([r, np.full((n - L, draws.shape[1]), np.nan)])


def sign_test(a, b):
    """Two-sided sign test of paired samples, ties dropped. (share of untied pairs with a < b, p, pairs)."""
    from scipy.stats import binomtest
    ok = np.isfinite(a) & np.isfinite(b)
    lo, hi = int((a[ok] < b[ok]).sum()), int((a[ok] > b[ok]).sum())
    return lo / (lo + hi), float(binomtest(lo, lo + hi).pvalue), lo + hi


def _job(key, args, kw):
    return key, score_clip(*args, **kw)


@functools.lru_cache(maxsize=1)
def _pool(workers):
    """One set of processes for all runs, so that each compiles the filters once. They are spawned, not
    forked: the archive's reader keeps a thread that a fork would break."""
    return ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn"))


def score_many(jobs, workers=4):
    """Run score_clip on {key: (args, kwargs)} in separate processes. Returns {key: result}."""
    ex = _pool(workers)
    return dict(f.result() for f in as_completed([ex.submit(_job, k, a, kw) for k, (a, kw) in jobs.items()]))


# ------------------------------------------------------------------ sets of runs
OWN = {"NS.NF": "table1-nsnf-salience", "NS.F": "table1-nsf-salience", "S.F": "table1-sf-salience"}
DRAW_CLAIMS = ("table1-random-at-chance", "own", "table1-features-above-chance",
               "table2-variant-barely-affects-random", "fig5-human-tail-towards-zero")


def rng(claim, k=0):
    """The protocol's generator of a claim: its seed plus 1000 k."""
    return np.random.default_rng(zlib.crc32(f"itti-2006/{claim}".encode()) + 1000 * k)


def random_draws(groups, traces, claims=DRAW_CLAIMS):
    """{(variant, clip, observer): uniform numbers (samples, len(claims) * seeds)}.

    groups: list of (pairs, seeds). One column per claim and seed. A claim's generator draws for the three
    variants one after the other, so that the variants have independent random locations, and goes on from one
    group to the next, so that a trace has the same draws whatever follows; "own" is the variant's own
    salience claim.
    """
    out = {}
    gens = {(vi, c, k): rng(v if c == "own" else c, k) for vi, v in enumerate(OWN.values()) for c in claims
            for k in range(max(g[1] for g in groups))}
    shared = {(c, k): gens[0, c, k] for _, c, k in gens if c != "own"}
    for pairs, seeds in groups:
        n = [len(traces[p]) for p in pairs]
        three = {(c, k): shared[c, k].random((3, sum(n)), dtype=np.float32)
                 for c in claims if c != "own" for k in range(seeds)}
        for vi, v in enumerate(OWN):
            cols = [gens[vi, c, k].random(sum(n), dtype=np.float32) if c == "own" else three[c, k][vi]
                    for c in claims for k in range(seeds)]
            for p, u in zip(pairs, np.split(np.stack(cols, 1), np.cumsum(n)[:-1])):
                out[(v,) + tuple(p)] = u
    return out


def run_set(pairs, traces, frames, photo, draws, variants=tuple(OWN), workers=4, **kw):
    """{(variant, clip, observer): scores} for (clip, observer) pairs, slowest jobs first."""
    jobs = {}
    for v in variants:
        for c in dict.fromkeys(p[0] for p in pairs):
            obs = [o for q, o in pairs if q == c]
            for grp in ([obs] if v == "NS.NF" else [[o] for o in obs]):
                a = (c, v, {o: traces[c, o] for o in grp}, frames[c], {o: draws[v, c, o] for o in grp})
                jobs[v, c, tuple(grp)] = a, dict(kw, photo=photo if v == "S.F" else None)
    cost = {"NS.NF": 1, "NS.F": 2, "S.F": 4}
    jobs = dict(sorted(jobs.items(), key=lambda j: -frames[j[0][1]] * cost[j[0][0]]))
    return {(v, c, o): r for (v, c, _), res in score_many(jobs, workers).items() for o, r in res.items()}


def first_frames(scores, limit):
    """The same scores cut to the first `limit` video frames."""
    n = int(np.ceil(limit * FRAME_MS * RATE / 1000 - 1e-9))
    return {k: {q: a[:n] for q, a in r.items()} for k, r in scores.items()}


# ------------------------------------------------------------------ the paper's own figures
def gaze_from_figures(images, frames, photo):
    """Eye positions shown in the paper's Figure 3: [(frame, x, y, correlation)].

    Each printed raw frame is identified in the clip; the shifted view beside it is then located in the
    photograph with that frame pasted in, and its centre is the eye position.
    """
    grey = lambda a: cv2.cvtColor(a, cv2.COLOR_RGB2GRAY).astype(np.float32)      # noqa: E731
    small = lambda a: cv2.resize(grey(a), (80, 60), interpolation=cv2.INTER_AREA).ravel()  # noqa: E731
    blur = lambda a: cv2.GaussianBlur(grey(a), (0, 0), 6)                         # noqa: E731
    lib, out, pad = np.stack([small(f) for f in frames]), [], 520
    for raw, view in ((320, 321), (322, 323), (324, 325), (326, 327)):
        q = small(images[raw])
        k = int(np.argmax([np.corrcoef(q, r)[0, 1] for r in lib]))
        c = np.full((1400 + 2 * pad, 2048 + 2 * pad, 3), 64, np.uint8)
        c[pad:-pad, pad:-pad] = photo
        x, y = PASTE
        c[pad + y:pad + y + 480, pad + x:pad + x + 640] = frames[k]
        _, r, _, (u, v) = cv2.minMaxLoc(cv2.matchTemplate(blur(c), blur(images[view]), cv2.TM_CCOEFF_NORMED))
        out.append((k, u - pad + 512 - x, v - pad + 384 - y, r))
    return out


def printed_map(image, w, h):
    """The map printed as the right-hand third of a panel of Figure 4, on w x h cells; NaN under coloured marks."""
    W = image.shape[1] // 3
    q = image[:, 2 * W:].astype(float)
    mark = (abs(q[..., 0] - q[..., 1]) > 25) | (abs(q[..., 1] - q[..., 2]) > 25)
    q = q.mean(2)
    q[cv2.dilate(mark.astype(np.uint8), np.ones((5, 5))) > 0] = np.nan
    return np.nanmean(np.nanmean(q.reshape(h, q.shape[0] // h, w, W // w), 3), 1)


def model_maps(frames, eyes=None, photo=None, reach=530):
    """Integrated salience maps M, R and T after `frames`: raw, or with the eye position of each frame
    foveated (NS.F) or, with the photograph too, shifted, embedded and foveated (S.F)."""
    w, h = (640, 480) if photo is None else (1024, 768)
    m, V, a = Model(w, h), 0, np.exp(-FRAME_MS / TAU)
    fov = None if eyes is None else Foveator(w, h, reach)
    for k, f in enumerate(frames):
        if photo is not None:
            f = fov(embed(f, photo, eyes[k]), 512, 384)
        elif eyes is not None:
            f = fov(f, *eyes[k])
        x = m.step(f)
        V = V * a + (1 - a) * np.stack([x[:5].sum(0), x[5:10].sum(0), x[10]])
    return V


def embed(frame, photo, eye):
    """The 1024 x 768 view centred at the eye, of the photograph with the frame pasted in."""
    pad, (x, y) = 520, PASTE
    c = np.full((1400 + 2 * pad, 2048 + 2 * pad, 3), 64, np.uint8)
    c[pad:-pad, pad:-pad] = photo
    c[pad + y:pad + y + 480, pad + x:pad + x + 640] = frame
    x0, y0 = pad + x + int(eye[0]) - 512, pad + y + int(eye[1]) - 384
    return c[y0:y0 + 768, x0:x0 + 1024].copy()


def rms_after_fit(target, f, ok):
    """RMS difference over the pixels `ok` after a linear fit of each colour channel."""
    e = [target[..., k][ok] - np.polyval(np.polyfit(f[..., k][ok], target[..., k][ok], 1), f[..., k][ok]) for k in range(3)]
    return float(np.sqrt(np.mean(np.square(e))))


def marks(t):
    """Pixels near the coloured marks (yellow, green, cyan) that the figures draw."""
    r, g, b = (t[..., k].astype(int) for k in range(3))
    m = ((g > 200) & (b < 140)) | (g - r > 60) | ((g > 200) & (r < 140))
    return cv2.dilate(m.astype(np.uint8), np.ones((9, 9))).astype(bool)


def view_misfit(view, frame, photo, eye, reach, levels):
    """RMS difference (grey levels) inside the clip between a view printed in Figure 3 and this foveation."""
    f = Foveator(1024, 768, reach, levels)(embed(frame, photo, eye), 512, 384).astype(float)
    u, v = np.meshgrid(np.arange(1024), np.arange(768))
    ok = (abs(u + eye[0] - 512 - 320) < 312) & (abs(v + eye[1] - 384 - 240) < 232) & (np.hypot(u - 512, v - 384) > 30)
    t = view.astype(float)
    ok &= ~cv2.dilate(((t[..., 1] > 200) & (t[..., 2] < 140)).astype(np.uint8), np.ones((9, 9))).astype(bool)
    return rms_after_fit(t, f, ok)


def panel_misfit(view, frame, eye, reach, levels):
    """The same for the foveated frame printed in the middle of Figure 4b (640 x 480)."""
    ok = np.zeros((480, 640), bool)
    ok[8:-8, 8:-8] = True
    return rms_after_fit(view.astype(float), Foveator(640, 480, reach, levels)(frame, *eye).astype(float), ok & ~marks(view))
