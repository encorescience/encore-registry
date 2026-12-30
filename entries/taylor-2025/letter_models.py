"""Letter images and model RDMs: Jaccard, Wasserstein and Gromov-Wasserstein distance (Taylor et al. 2025).

"M" and "G" are the definitions in the opening comment of claims/taylor-2025.yaml (Methods, Model RDMs and
Analyses of Geometric Invariance; Supplement A; the paper's 00_get_orth_model_rdms.py as the claims file reports it).

THE FONT IS A STAND-IN. The paper's Arial Light (Arial-Lgt.ttf) is in the authors' GIN repository, which refused
every request in the first two author runs (HTTP 403), and is not free. The fourth notebook uses it when the server answers (authors_repo.py). The main stand-in is Arimo, an open font
drawn to Arial's metrics, made lighter along its own weight axis: each outline point is moved from the regular weight by
0.73 of the step from bold to regular, continued in the same direction (`lighten`). The amount makes the mean ink per
letter equal to that in the paper's Supplementary Figure 8 (letter size, pixel sums at 250 pixels, read from the figure
while preparing). This replaces the first round's stand-in, Arimo with its strokes eroded by 0.0134 em on every side, which
also shortened the letters. Over the 30 letters the ink of the lightened font agrees better with the figure (rank
correlation 0.99 against 0.98; spread of the ratio 4.2% against 5.5%). It was chosen on those numbers alone, before it was
compared with neural data. The other fonts are shown as variants.

Assumption on the optimiser (G): for a given transport plan the best rotation, scale and translation of the point
cloud are found with Nelder-Mead, and the plan is solved again, until the distance stops falling. The starting values are
the paper's five equidistant ones for rotation and scale; translation starts where the centres of mass meet (T alone also
at the cross-correlation peak). The paper runs Nelder-Mead on the exact distance itself. Both minimise the same quantity.
The default position is always allowed, so the smaller of the distance found and the default distance is kept.
"""
import io
import itertools

import numpy as np
import requests
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import affine_transform, distance_transform_edt
from scipy.optimize import minimize
from scipy.signal import fftconvolve
from scipy.stats import rankdata

LETTERS = list("abcdefghijklmnopqrstuvwxyzäöüß")
PAIRS = [(i, j) for i in range(30) for j in range(i)]              # lower triangle, 435 pairs
FONTS_SHA = "d50d12f162efc7bde4ce60f64b03949c56c9f317"            # github.com/google/fonts
ARIMO, ROBOTO, OPENSANS = "arimo/Arimo[wght].ttf", "roboto/Roboto[wdth,wght].ttf", "opensans/OpenSans[wdth,wght].ttf"
# name: (file, weight axis, how it is made lighter, amount)
MAIN = "Arimo lightened (main)"
FONTS = {MAIN: (ARIMO, 400, "axis", 0.73), "Arimo eroded": (ARIMO, 400, "erode", 0.0134),
         "Arimo regular": (ARIMO, 400, "", 0.0), "Roboto Light": (ROBOTO, 300, "", 0.0),
         "Open Sans Light": (OPENSANS, 300, "", 0.0)}
VARIANTS = ["-", "R", "S", "T", "RS", "RT", "ST", "RST"]


def font_bytes(path):
    r = requests.get(f"https://raw.githubusercontent.com/google/fonts/{FONTS_SHA}/ofl/{path}", timeout=60)
    r.raise_for_status()
    return r.content


def crop(a):
    y, x = np.flatnonzero(a.any(1)), np.flatnonzero(a.any(0))
    return a[y[0]:y[-1] + 1, x[0]:x[-1] + 1]


def lighten(data, amount):
    """A static font whose outlines are regular - amount x (bold - regular), from the font's own variation table."""
    from fontTools.ttLib import TTFont
    from fontTools.varLib.iup import iup_delta
    f = TTFont(io.BytesIO(data))
    g, metrics, cmap = f["glyf"], f["hmtx"].metrics, f.getBestCmap()
    todo, names = [cmap[ord(c)] for c in LETTERS], set()
    while todo:                                                     # the letters and the parts of the accented ones
        n = todo.pop()
        if n not in names:
            names.add(n)
            todo += [c.glyphName for c in g[n].components] if g[n].isComposite() else []
    for n in names:
        xy, ctl = g._getCoordinatesAndControls(n, metrics)
        step = np.zeros((len(xy), 2))
        for v in f["gvar"].variations.get(n, []):
            assert v.axes == {"wght": (0, 1.0, 1.0)}, v.axes        # one master at the bold end
            d = v.coordinates
            if None in d:
                d = [x or (0, 0) for x in d] if g[n].isComposite() else iup_delta(d, xy, list(ctl.endPts))
            step += np.array(d, float)
        g._setCoordinates(n, type(xy)([tuple(q) for q in np.round(np.array(xy) - amount * step).astype(int)]), metrics)
        g[n].removeHinting()
    for t in ("fvar", "gvar", "avar", "HVAR", "MVAR", "STAT", "cvar", "fpgm", "prep", "cvt "):
        if t in f:
            del f[t]
    out = io.BytesIO()
    f.save(out)
    return out.getvalue()


def draw(name, px):
    """The 30 letters of a font of FONTS, white on black, 0 to 1, cropped. `px` is the font size (M: 250, G: 75)."""
    path, weight, how, amount = FONTS[name]
    data = font_bytes(path)
    if how == "axis":
        data = lighten(data, amount)
    thin = amount if how == "erode" else 0
    ss = 8 if thin else 1
    f = ImageFont.truetype(io.BytesIO(data), px * ss)
    if how != "axis":
        f.set_variation_by_axes([weight if b"eight" in a["name"] else a["default"] for a in f.get_variation_axes()])
    out = []
    for ch in LETTERS:
        l, t, r, b = f.getbbox(ch)
        im = Image.new("L", (r - l + 8, b - t + 8), 0)
        ImageDraw.Draw(im).text((4 - l, 4 - t), ch, 255, font=f)
        a = np.asarray(im) / 255.0
        if thin:                                                    # erode at 8 times the size, then average down
            a = distance_transform_edt(a > 0.5) > thin * px * ss
            H, W = (-(-s // ss) * ss for s in a.shape)
            z = np.zeros((H, W))
            z[:a.shape[0], :a.shape[1]] = a
            a = z.reshape(H // ss, ss, W // ss, ss).mean((1, 3))
        out.append(crop(a))
    return out


def draw_file(data, px):
    """The 30 letters of a font file as it is, drawn as in `draw`. Used for the paper's own Arial Light."""
    f = ImageFont.truetype(io.BytesIO(data), px)
    out = []
    for ch in LETTERS:
        l, t, r, b = f.getbbox(ch)
        im = Image.new("L", (r - l + 8, b - t + 8), 0)
        ImageDraw.Draw(im).text((4 - l, 4 - t), ch, 255, font=f)
        out.append(crop(np.asarray(im) / 255.0))
    return out


# ---------------------------------------------------------------- Jaccard
def peak_shift(a, b):
    """Offset of b's corner in a's frame at the peak of the 2-D cross-correlation."""
    c = fftconvolve(a, b[::-1, ::-1])
    y, x = np.unravel_index(np.argmax(np.round(c, 6)), c.shape)
    return y - b.shape[0] + 1, x - b.shape[1] + 1


def peak_shift_code(a, b):
    """As peak_shift, with the rule of the paper's code for peaks of equal height (scold/arr_sim.py, translate_ov: values
    rounded to 5 decimals, the peak nearest to the position in which the two images are centred on each other). It matters
    for letters with a straight stroke, such as l, whose peak is flat. `peak_shift` takes the first of them."""
    c = np.round(fftconvolve(a, b[::-1, ::-1]), 5)
    y, x = np.where(c == c.max())
    dy, dx = y - b.shape[0] + 1, x - b.shape[1] + 1
    k = np.argmin(np.hypot(dy - (a.shape[0] - b.shape[0]) / 2, dx - (a.shape[1] - b.shape[1]) / 2))
    return int(dy[k]), int(dx[k])


def jaccard_at(a, b, dy, dx):
    """1 - sum(min) / sum(max) with b's corner at (dy, dx) in a's frame."""
    y0, x0, y1, x1 = max(dy, 0), max(dx, 0), min(a.shape[0], dy + b.shape[0]), min(a.shape[1], dx + b.shape[1])
    m = np.minimum(a[y0:y1, x0:x1], b[y0 - dy:y1 - dy, x0 - dx:x1 - dx]).sum() if y1 > y0 and x1 > x0 else 0.0
    return 1 - m / (a.sum() + b.sum() - m)


def jaccard_aligned(a, b):
    return jaccard_at(a, b, *peak_shift(a, b))


def jaccard_default(a, b, topleft=False):
    return jaccard_at(a, b, *((0, 0) if topleft else ((a.shape[0] - b.shape[0]) // 2, (a.shape[1] - b.shape[1]) // 2)))


def warp(a, theta, s):
    """a rotated by theta and scaled by s about its centre (linear interpolation), on a canvas that holds it."""
    c, d = np.cos(theta), np.sin(theta)
    h, w = a.shape
    H, W = int(np.ceil(s * (h * abs(c) + w * abs(d)))) + 2, int(np.ceil(s * (w * abs(c) + h * abs(d)))) + 2
    M = np.array([[c, d], [-d, c]]) / s
    off = np.array([(h - 1) / 2, (w - 1) / 2]) - M @ np.array([(H - 1) / 2, (W - 1) / 2])
    return affine_transform(a, M, off, (H, W), order=1)


# five equidistant starting values each; both sets hold the untransformed letter (angle 0, scale 1)
ROT = np.linspace(-np.pi, np.pi, 5)
LOGS = np.linspace(np.log(0.5), np.log(2), 5)


def jaccard_variant(a, b, v, topleft=False):
    if v == "-":
        return jaccard_default(a, b, topleft)
    if v == "T":
        return jaccard_aligned(a, b)
    rot, sca, tra = "R" in v, "S" in v, "T" in v

    def f(p):
        p = list(p)
        th = p.pop(0) if rot else 0.0
        ls = p.pop(0) if sca else 0.0
        if abs(ls) > np.log(2):
            return 2.0
        w = warp(a, th, np.exp(ls))
        if topleft:
            w = crop(np.where(w > 0.02, w, 0))                      # the canvas has a margin, the letter must touch the corner
        return jaccard_aligned(w, b) if tra else jaccard_default(w, b, topleft)
    starts = list(itertools.product(*([ROT] if rot else []), *([LOGS] if sca else [])))
    vals = [f(s) for s in starts]
    best = min(vals + ([] if tra else [jaccard_default(a, b, topleft)]))   # the default position is allowed
    step = ([0.3] if rot else []) + ([0.12] if sca else [])
    for k in np.argsort(vals):
        x = np.array(starts[k])
        sim = np.vstack([x] + [x + np.eye(len(x))[i] * step[i] for i in range(len(x))])
        best = min(best, minimize(f, x, method="Nelder-Mead",
                                  options=dict(initial_simplex=sim, xatol=5e-3, fatol=5e-4, maxiter=60)).fun)
    return best


# ---------------------------------------------------------------- Wasserstein
def cloud(a):
    y, x = np.nonzero(a)
    m = a[y, x]
    return np.stack([y, x], 1).astype(float), m / m.sum()


def emd(X, p, Y, q, plan=False):
    """Exact optimal transport (network simplex of the POT library) with Euclidean cost."""
    import ot
    C = np.sqrt(np.maximum((X ** 2).sum(1)[:, None] + (Y ** 2).sum(1)[None] - 2 * X @ Y.T, 0))
    if plan:
        G, log = ot.emd(p, q, C, log=True, numItermax=2_000_000)
        i, j = np.nonzero(G)
        return log["cost"], i, j, G[i, j]
    return ot.emd2(p, q, C, numItermax=2_000_000)


def wasserstein_images(a, b, dy=0, dx=0):
    """W1 with b's corner at (dy, dx) in a's frame. Mass both images share at a pixel stays in place: with a
    metric cost this does not change the distance, and it makes the problem smaller."""
    oy, ox = min(dy, 0), min(dx, 0)
    H, W = max(a.shape[0], dy + b.shape[0]) - oy, max(a.shape[1], dx + b.shape[1]) - ox
    D = np.zeros((H, W))
    D[-oy:-oy + a.shape[0], -ox:-ox + a.shape[1]] += a / a.sum()
    D[dy - oy:dy - oy + b.shape[0], dx - ox:dx - ox + b.shape[1]] -= b / b.sum()
    P, Q = np.where(D > 1e-15, D, 0), np.where(D < -1e-15, -D, 0)
    m = P.sum()
    if m == 0:
        return 0.0
    X, p = cloud(P)
    Y, q = cloud(Q)
    return m * emd(X, p, Y, q)


def _refine(X, p, Y, q, mid, x, free, rounds, tol):
    """From the start x = (angle, log scale, dy, dx): solve the plan, improve x for that plan, repeat."""
    lo, hi = -np.log(2), np.log(2)

    def move(Z, y):
        c, d = np.cos(y[0]), np.sin(y[0])
        return np.exp(min(max(y[1], lo), hi)) * (Z - mid) @ np.array([[c, d], [-d, c]]) + mid + y[2:4]
    if 2 in free and not x[2:].any():
        x = np.r_[x[:2], q @ Y - p @ move(X, x)]                     # start where the centres of mass meet
    best, bx = np.inf, x
    for _ in range(rounds):
        d, i, j, g = emd(move(X, x), p, Y, q, plan=True)
        done = d > best * (1 - tol)
        if d < best:
            best, bx = d, x
        if done:
            break
        Xi, Yj = X[i], Y[j]

        def cost(z):
            y = x.copy()
            y[free] = z
            return g @ np.sqrt(((move(Xi, y) - Yj) ** 2).sum(1))
        z0 = x[free]
        st = np.array([0.15, 0.1, 2.0, 2.0])[free]
        sim = np.vstack([z0] + [z0 + np.eye(len(z0))[k] * st[k] for k in range(len(z0))])
        r = minimize(cost, z0, method="Nelder-Mead", options=dict(initial_simplex=sim, xatol=3e-3, fatol=1e-3, maxiter=120))
        x = x.copy()
        x[free] = r.x
    return best, bx


def wasserstein_variant(a, b, v, small):
    """a is rotated and scaled about its centre and moved; b stays. Without T the images share their top left corner.
    Every start is run on the small copies (30 pixels); the best one is finished on the images themselves.
    Returns the distance and the largest translation as a share of the larger image dimension."""
    if v == "-":
        return wasserstein_images(a, b), 0.0
    rot, sca, tra = "R" in v, "S" in v, "T" in v
    free = [i for i, on in enumerate([rot, sca, tra, tra]) if on]
    k = a.shape[0] / small[0].shape[0]
    (Xs, ps), (Ys, qs) = cloud(small[0]), cloud(small[1])
    (X, p), (Y, q) = cloud(a), cloud(b)
    ms, m = (np.array(small[0].shape) - 1) / 2, (np.array(a.shape) - 1) / 2
    tries = [_refine(Xs, ps, Ys, qs, ms, np.array([th, ls, 0.0, 0.0]), free, 6, 5e-3)
             for th in (ROT if rot else [0.0]) for ls in (LOGS if sca else [0.0])]
    if not rot and not sca:                                          # T alone: also start at the cross-correlation peak
        dy, dx = peak_shift(*small)
        tries.append(_refine(Xs, ps, Ys, qs, ms, np.array([0.0, 0.0, -dy, -dx], float) + 1e-6, free, 6, 5e-3))
    tries.sort(key=lambda t: t[0])
    out = [_refine(X, p, Y, q, m, np.r_[x[:2], x[2:] * k], free, 4, 2e-3) for _, x in tries[:1]]
    d, x = min(out, key=lambda t: t[0])
    d0 = wasserstein_images(a, b)                                    # the default position is allowed
    if d0 < d:
        return d0, 0.0
    return d, np.abs(x[2:]).max() / max(a.shape + b.shape)


def gromov(a, b):
    """Gromov-Wasserstein distance; Euclidean distances within each image, each divided by its maximum (G)."""
    import ot
    X, p = cloud(a)
    Y, q = cloud(b)
    C1, C2 = ot.dist(X, X, "euclidean"), ot.dist(Y, Y, "euclidean")
    return ot.gromov.gromov_wasserstein2(C1 / C1.max(), C2 / C2.max(), p, q, "square_loss",
                                            tol_rel=1e-6, tol_abs=1e-6)


def wasserstein_blocks(a, b, k, align=peak_shift):
    """M: Wasserstein distance of a pair drawn and aligned at full size, with the mass of each k x k block of pixels put at
    the block's centre before the exact transport is solved. In pixels of the full size. No mass moves more than
    0.71 (k - 1) pixels when the blocks are formed, so the result is within twice that of the distance at full size; the
    notebook ica_and_distance_checks.ipynb compares it with the exact solution."""
    dy, dx = align(a, b)
    if k == 1:
        return wasserstein_images(a, b, dy, dx)
    oy, ox = min(dy, 0), min(dx, 0)
    H, W = max(a.shape[0], dy + b.shape[0]) - oy, max(a.shape[1], dx + b.shape[1]) - ox
    H, W = -(-H // k) * k, -(-W // k) * k
    A, B = np.zeros((H, W)), np.zeros((H, W))
    A[-oy:-oy + a.shape[0], -ox:-ox + a.shape[1]] = a
    B[dy - oy:dy - oy + b.shape[0], dx - ox:dx - ox + b.shape[1]] = b
    f = lambda z: z.reshape(H // k, k, W // k, k).sum((1, 3))
    return k * wasserstein_images(f(A), f(B))


def variant_pair(a, b, small):
    """G: the eight variants of each measure, Jaccard aligned at the top left where there is no T, Wasserstein S with the
    other letter scaled, the largest translation, and G-W."""
    J = [jaccard_variant(a, b, v) for v in VARIANTS]
    Jt = [J[i] if "T" in v else jaccard_variant(a, b, v, True) for i, v in enumerate(VARIANTS)]
    W = [wasserstein_variant(a, b, v, small) for v in VARIANTS]
    return (J + Jt + [w[0] for w in W]
            + [wasserstein_variant(b, a, "S", small[::-1])[0], max(w[1] for w in W), gromov(a, b)])


VARIANT_COLUMNS = ([f"J {v}" for v in VARIANTS] + [f"Jtl {v}" for v in VARIANTS] + [f"W {v}" for v in VARIANTS]
                   + ["W S swapped", "shift", "G-W"])


def ranks(d):
    return rankdata(np.round(d, 10))


# ---------------------------------------------------------------- all pairs, in parallel
def _planned(x):
    return jaccard_aligned(x[0], x[1]), wasserstein_blocks(*x)


def _w_only(x):
    return wasserstein_blocks(*x)


def _variant(x):
    return variant_pair(*x)


def _pool(fn, jobs, chunk=4):
    import multiprocessing as mp
    import os
    os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
    with mp.get_context("spawn").Pool(4) as pool:
        return np.array(pool.map(fn, jobs, chunksize=chunk))


def planned_rdms(name, k=2, px=250):
    """Jaccard and Wasserstein distance of the 435 pairs at the paper's 250 pixels (blocks of k pixels for the second), and
    the ink of the letters."""
    a = draw(name, px)
    return _pool(_planned, [(a[i], a[j], k) for i, j in PAIRS]).T, np.array([x.sum() for x in a])


def _planned_code(x):
    a, b, k = x
    return jaccard_at(a, b, *peak_shift_code(a, b)), wasserstein_blocks(a, b, k, peak_shift_code)


def planned_images(a, k=2):
    """As planned_rdms, for letters already drawn, with the code's rule for peaks of equal height (peak_shift_code)."""
    return _pool(_planned_code, [(a[i], a[j], k) for i, j in PAIRS]).T, np.array([x.sum() for x in a])


def _optimised(x):
    a, b, small = x
    return [jaccard_variant(a, b, v) for v in VARIANTS] + [wasserstein_variant(a, b, v, small)[0] for v in VARIANTS]


def variants_images(a, small):
    """The eight variants of each measure (columns J and W of VARIANT_COLUMNS), for letters already drawn at 75 and 30 pixels."""
    return _pool(_optimised, [(a[i], a[j], (small[i], small[j])) for i, j in PAIRS])


def wasserstein_at(name, px, pairs, k=1):
    b = draw(name, px)
    return _pool(_w_only, [(b[i], b[j], k) for i, j in pairs], 1)


def variant_rdms(name, px=75):
    """All columns of VARIANT_COLUMNS for the 435 pairs at 75 pixels (G)."""
    a, s = draw(name, px), draw(name, 30)
    return _pool(_variant, [(a[i], a[j], (s[i], s[j])) for i, j in PAIRS])
