"""Matching neurons across sessions, after CellReg (Sheintuch et al. 2017; github.com/zivlab/CellReg,
commit 7066851), which the paper used (Methods, Social Ensembles, paragraph 2) without giving its
settings. CellReg is MATLAB code and cannot run here, so its stages are written again with the
defaults of its demo.m: rigid alignment of the cell maps (translation, and rotation in 0.5 degree
steps), a mixture model of the spatial correlations and one of the centroid distances of neighbouring
cell pairs (closer than 14 um), the better of the two chosen by CellReg's cost, and registration at
P_same >= 0.5.

The rotation search is limited to 5 degrees, where demo.m has 30 (ASSUMPTION). With 30, six of
67 alignments turn by 8 to 28.5 degrees, perhaps onto false peaks, and the alignments of a mouse
agree less often with one another (`consistency`). A true rotation above 5 degrees would be missed. The notebook shows the
rotations, the agreement and the results of both searches.
Other differences from CellReg, none expected to matter beyond a few cells: centroids are the
weighted mean of the pixels above half maximum, not a Gaussian fit; footprints are moved with bilinear
weights; clusters are formed by joining pairs in order of decreasing P_same with at most one cell per
session, in place of CellReg's iterative reassignment. A mouse with fewer than 60 neighbouring pairs,
or a fit that fails, takes demo.m's fixed correlation threshold of 0.65.

ASSUMPTION: 0.93 um per pixel (700 um over the 752 pixels of the Miniscope v3 sensor). The dataset
gives no scale. The notebook repeats the analysis with other values.
"""
import collections

import numpy as np
import scipy.sparse as sp
from scipy import ndimage, optimize, special, stats

UM = 0.93
MAXD_UM = 14.0
CANVAS = (560, 832)   # holds the 480 x 752 sensor with a margin; rows, columns


def image_rows(A):
    """Rows of the image a footprint matrix was unrolled from (column by column). The dataset does not
    give it. It is the divisor of the pixel count at which the pixel runs of a cell repeat."""
    A = A.tocsc()
    d = A.shape[0]
    c = collections.Counter()
    for j in range(min(A.shape[1], 80)):
        a, b = A.indptr[j], A.indptr[j + 1]
        if b - a < 5:
            continue
        idx = np.sort(A.indices[a:b][A.data[a:b] > 0.2 * A.data[a:b].max()])
        st = idx[np.r_[True, np.diff(idx) > 1]]
        c.update(np.diff(st).tolist())
    div = [q for q in range(100, d // 100 + 1) if d % q == 0]
    # the run starts of a round cell shift by a pixel or two between columns, symmetrically
    score = lambda q: sum(c[q + e] * w for e, w in ((-2, .5), (-1, .8), (0, 1), (1, .8), (2, .5)))
    best = sorted(div, key=score, reverse=True)
    return best[0], score(best[0]) / max(sum(c.values()), 1), (score(best[1]) / max(score(best[0]), 1e-9) if len(best) > 1 else 0)


def cells(A):
    """Pixel lists (row, column, weight) and half-maximum centroids (x, y) of the footprints."""
    A = A.tocsc()
    d1 = image_rows(A)[0]
    px, cen = [], np.zeros((A.shape[1], 2))
    for j in range(A.shape[1]):
        a, b = A.indptr[j], A.indptr[j + 1]
        i, w = A.indices[a:b], A.data[a:b].astype(float)
        r, c = i % d1, i // d1
        k = w >= 0.5 * w.max()
        cen[j] = np.average(c[k], weights=w[k]), np.average(r[k], weights=w[k])
        px.append((r, c, w))
    return dict(px=px, cen=cen, shape=(d1, A.shape[0] // d1))


def _raster(p, shape, s, sig=4.0):
    """Map of the cells at s pixels per bin: a Gaussian of a cell's size at each centroid, less a wide
    one, so that the density of cells over the image does not drive the match. It stands for CellReg's
    footprint projections, which CellReg uses when the plain centroid maps correlate below 0.2, as
    they do for most pairs here."""
    im = np.zeros((shape[0] // s, shape[1] // s))
    q = np.round(p / s).astype(int)
    ok = (q[:, 0] >= 0) & (q[:, 1] >= 0) & (q[:, 0] < im.shape[1]) & (q[:, 1] < im.shape[0])
    np.add.at(im, (q[ok, 1], q[ok, 0]), 1)
    return ndimage.gaussian_filter(im, sig / s) - ndimage.gaussian_filter(im, 5 * sig / s)


def _rot(p, deg, c):
    t = np.radians(deg)
    q = p - c
    return np.c_[q[:, 0] * np.cos(t) - q[:, 1] * np.sin(t), q[:, 0] * np.sin(t) + q[:, 1] * np.cos(t)] + c


def align(ref, mov, maxrots=(5.0,)):
    """Rotation and translation that bring `mov` centroids onto `ref`, by the peak of the normalised
    cross-correlation of the centroid maps; the shift is then refined with the matched cells. One
    result per limit of the rotation search in `maxrots`: {limit: result}."""
    c = np.array([CANVAS[1], CANVAS[0]]) / 2
    s = 2
    size = (2 * CANVAS[0] // s, 2 * CANVAS[1] // s)
    R = np.conj(np.fft.rfft2(_raster(ref, CANVAS, s), size))
    nr = np.sqrt((_raster(ref, CANVAS, s) ** 2).sum())
    lim = np.zeros(size, bool)       # CellReg keeps the central third of the shifts
    a, b = CANVAS[0] // s // 3, CANVAS[1] // s // 3
    lim[np.ix_(np.r_[0:a + 1, size[0] - a:size[0]], np.r_[0:b + 1, size[1] - b:size[1]])] = True
    def peak(deg):
        m = _raster(_rot(mov, deg, c), CANVAS, s)
        x = np.fft.irfft2(np.fft.rfft2(m, size) * R, size) / (nr * np.sqrt((m ** 2).sum()) + 1e-9)
        x[~lim] = -1
        k = np.unravel_index(np.argmax(x), size)
        dy, dx = [(v if v < n // 2 else v - n) * s for v, n in zip(k, size)]
        return x[k], -dx, -dy
    top = max(maxrots)
    degs = np.arange(-top, top + .25, 0.5)
    v = [peak(d) for d in degs]
    near = lambda p: (np.hypot(*(p[:, None, :] - ref[None]).transpose(2, 0, 1)).min(1) < 5).mean()
    out = {}
    for mr in maxrots:
        i = max((k for k in range(len(degs)) if abs(degs[k]) <= mr), key=lambda k: v[k][0])
        corr, dx, dy = v[i]
        rot = degs[i]
        p = _rot(mov, rot, c) + [dx, dy]
        for rad in (6, 4):                    # sub-pixel shift from mutual nearest neighbours
            D = np.hypot(*(p[:, None, :] - ref[None]).transpose(2, 0, 1))
            j = D.argmin(1)
            ok = (D.argmin(0)[j] == np.arange(len(p))) & (D[np.arange(len(p)), j] < rad)
            if ok.sum() >= 3:
                e = np.median(ref[j[ok]] - p[ok], axis=0)
                p, dx, dy = p + e, dx + e[0], dy + e[1]
        chance = np.mean([near(p + o) for o in ([25, 0], [-25, 0], [0, 25], [0, -25])])
        out[mr] = dict(rot=float(rot), dx=float(dx), dy=float(dy), corr=float(corr), cen=p,
                       near=float(near(p)), chance=float(chance))
    return out


def align_pairs(css, maxrots=(5.0,)):
    """Every ordered pair of sessions aligned: {limit: {(a, b): alignment of b onto a}}."""
    n = len(css)
    al = {(a, b): align(css[a]["cen"], css[b]["cen"], maxrots) for a in range(n) for b in range(n) if a != b}
    return {mr: {k: v[mr] for k, v in al.items()} for mr in maxrots}


def align_all(css, al=None):
    """Alignment of every session to one frame. Each pair of sessions is aligned, and sessions are
    joined along the best correlated pairs (a maximum spanning tree), so that a session that matches
    the first one poorly can be placed through another. The frame is that of the session with the
    highest total correlation. Returns, per session, the corrected centroids, the map from its pixels
    (a list of steps), and the quality of the join."""
    n = len(css)
    if al is None:
        al = align_pairs(css)[5.0]
    q = np.array([[max(al[a, b]["corr"], al[b, a]["corr"]) if a != b else 0 for b in range(n)] for a in range(n)])
    root = int(q.sum(1).argmax())
    out = {root: dict(steps=[], cen=css[root]["cen"], corr=np.nan, near=np.nan, chance=np.nan, to=root)}
    while len(out) < n:
        a, b = max(((a, b) for a in out for b in range(n) if b not in out), key=lambda t: q[t])
        s = [al[a, b]] + out[a]["steps"]
        out[b] = dict(steps=s, cen=apply_steps(css[b]["cen"], s), corr=al[a, b]["corr"],
                      near=al[a, b]["near"], chance=al[a, b]["chance"], to=a)
    return [out[k] for k in range(n)]


def consistency(al, n):
    """Do the alignments of a mouse agree? The mean displacement, in pixels, of a grid over the image
    after going from one session to another and back (every pair), and after going through a third
    session against going directly (every triple). True alignments give about 0."""
    g = np.array([(x, y) for x in (100, 376, 650) for y in (80, 240, 400)], float)
    rms = lambda p, q: float(np.sqrt(((p - q) ** 2).sum(1).mean()))
    pair = {(a, b): rms(apply_steps(g, [al[a, b], al[b, a]]), g) for a in range(n) for b in range(a + 1, n)}
    tri = {(a, b, c): rms(apply_steps(g, [al[b, c], al[a, b]]), apply_steps(g, [al[a, c]]))
           for a in range(n) for b in range(a + 1, n) for c in range(b + 1, n)}
    return pair, tri


def apply_steps(p, steps):
    c = np.array([CANVAS[1], CANVAS[0]]) / 2
    for a in steps:
        p = _rot(p, a["rot"], c) + [a["dx"], a["dy"]]
    return p


def _moved(cs, al):
    """Footprints on the common canvas after alignment, one row per cell."""
    I, J, V = [], [], []
    for k, (r, col, w) in enumerate(cs["px"]):
        q = np.c_[col, r].astype(float)
        q = apply_steps(q, al["steps"])
        q = q + 20                        # margin for shifts to the left and up
        f = np.floor(q).astype(int)
        u = q - f
        for ex in (0, 1):
            for ey in (0, 1):
                ww = w * (u[:, 0] if ex else 1 - u[:, 0]) * (u[:, 1] if ey else 1 - u[:, 1])
                x, y = f[:, 0] + ex, f[:, 1] + ey
                ok = (x >= 0) & (y >= 0) & (x < CANVAS[1]) & (y < CANVAS[0]) & (ww > 0)
                I.append(np.full(ok.sum(), k)); J.append((y * CANVAS[1] + x)[ok]); V.append(ww[ok])
    n = CANVAS[0] * CANVAS[1]
    return sp.csr_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), shape=(len(cs["px"]), n))


def _pairs(M1, c1, M2, c2, maxd):
    """Neighbouring pairs of two sessions: indices, centroid distance (pixels), spatial correlation."""
    D = np.hypot(*(c1[:, None, :] - c2[None]).transpose(2, 0, 1))
    i, j = np.nonzero(D < maxd)
    if len(i) == 0:
        return i, j, np.zeros(0), np.zeros(0)
    n = M1.shape[1]
    dot = np.asarray((M1 @ M2.T).tocsr()[i, j]).ravel()
    m1, m2 = np.asarray(M1.mean(1)).ravel(), np.asarray(M2.mean(1)).ravel()
    s1 = np.sqrt(np.asarray(M1.multiply(M1).mean(1)).ravel() - m1 ** 2)
    s2 = np.sqrt(np.asarray(M2.multiply(M2).mean(1)).ravel() - m2 ** 2)
    return i, j, D[i, j], (dot / n - m1[i] * m2[j]) / (s1[i] * s2[j])


def _model_corr(r, nb):
    """compute_spatial_correlations_model.m: 1 - correlation as a mixture of a lognormal (same cell)
    and a beta (different cells), fitted by EM. Returns bin centres, P_same and CellReg's cost."""
    x = (np.arange(nb) + .5) / nb
    r = np.clip(r[r >= 0], 1e-10, 1 - 1e-10)
    d = 1 - r
    hi, lo = d[r >= .7], r[r < .7]
    if len(hi) < 5 or len(lo) < 5:
        return None
    mu, sg = np.log(hi).mean(), np.log(hi).std() + 1e-3
    m, v = (1 - lo).mean(), (1 - lo).var()
    k = m * (1 - m) / v - 1
    p, q, pi = m * k, (1 - m) * k, .5
    for _ in range(100):
        a = pi * stats.lognorm.pdf(d, sg, scale=np.exp(mu))
        b = (1 - pi) * stats.beta.pdf(d, p, q)
        w = a / (a + b + 1e-300)
        pi = w.mean()
        mu = (w * np.log(d)).sum() / w.sum()
        sg = np.sqrt((w * (np.log(d) - mu) ** 2).sum() / w.sum()) + 1e-6
        u = 1 - w
        g1, g2 = (u * np.log(d)).sum() / u.sum(), (u * np.log(1 - d)).sum() / u.sum()
        for _ in range(50):               # maximum likelihood of the beta part, Newton steps
            t = special.polygamma(1, p + q)
            H = np.array([[special.polygamma(1, p) - t, -t], [-t, special.polygamma(1, q) - t]])
            st = np.linalg.solve(H, [special.digamma(p) - special.digamma(p + q) - g1,
                                     special.digamma(q) - special.digamma(p + q) - g2])
            p, q = max(p - st[0], p / 5), max(q - st[1], q / 5)
            if np.abs(st).max() < 1e-8:
                break
    same = stats.lognorm.pdf(1 - x, sg, scale=np.exp(mu)); same *= nb / same.sum()
    diff = stats.beta.pdf(1 - x, p, q); diff *= nb / diff.sum()
    same = same / (1 + np.exp(-20 * (x - x.min() - .5)))
    same[:round(nb / 10)] = 0
    ps = pi * same / (pi * same + (1 - pi) * diff + 1e-300)
    h = np.histogram(r, nb, (0, 1))[0] / len(r) * nb
    mse = np.abs(h - pi * same - (1 - pi) * diff).sum() / nb / 2
    i = int(np.argmin(np.abs(ps - .5)))
    cost = diff[i:].sum() / diff.sum() + same[:i + 1].sum() / same.sum() + mse
    return dict(x=x, p=ps, cost=cost if np.isfinite(cost) else np.inf, mse=mse, pi=pi)


def _model_dist(d, maxd, nb):
    """compute_centroid_distances_model.m: a lognormal (same) plus a linear ramp with a sigmoid onset
    (different), fitted to the histogram of distances (um)."""
    x = (np.arange(nb) + .5) / nb * maxd
    h = np.histogram(d, nb, (0, maxd))[0] / len(d) * nb / maxd
    near = np.maximum(d[d < 9], 1e-6)
    if len(near) < 5:
        return None
    f = lambda t, x: (t[0] * stats.lognorm.pdf(x, t[2], scale=np.exp(t[1]))
                      + (1 - t[0]) * t[5] * x / (1 + np.exp(-t[3] * (x - t[4]))))
    b0 = max((h[-1] - h[nb // 2]) / (x[-1] - x[nb // 2]), 1e-3)
    try:
        t = optimize.least_squares(lambda t: f(t, x) - h, [min(len(near) / len(d), .95), np.log(near).mean(), np.log(near).std() + .05, 1, 6, b0],
                                   bounds=([0, -np.inf, 1e-3, 0, 0, 0], [1, np.inf, np.inf, np.inf, np.inf, np.inf])).x
    except Exception:
        return None
    same = stats.lognorm.pdf(x, t[2], scale=np.exp(t[1])); same *= nb / maxd / same.sum()
    diff = x / (1 + np.exp(-t[3] * (x - t[4]))); diff *= nb / maxd / diff.sum()
    ps = t[0] * same / (t[0] * same + (1 - t[0]) * diff + 1e-300)
    ps[0] = ps[1]
    mse = np.abs(h - t[0] * same - (1 - t[0]) * diff).sum() * maxd / nb / 2
    i = int(np.argmin(np.abs(ps - .5)))
    cost = diff[:i + 1].sum() / diff.sum() + same[i:].sum() / same.sum() + mse
    return dict(x=x, p=ps, cost=cost if np.isfinite(cost) else np.inf, mse=mse, pi=t[0])


def register(css, um=UM, aligns=None):
    """css: list of cells() results, one per session, the first the reference. Returns the map
    (registered cells x sessions, -1 where absent) and a summary."""
    n = len(css)
    if aligns is None:
        aligns = align_all(css)
    M = [_moved(c, a) for c, a in zip(css, aligns)]
    C = [a["cen"] for a in aligns]
    P = {(a, b): _pairs(M[a], C[a], M[b], C[b], MAXD_UM / um) for a in range(n) for b in range(a + 1, n)}
    d = np.concatenate([p[2] for p in P.values()]) * um
    r = np.concatenate([p[3] for p in P.values()])
    nb = min(100, 10 * round((40 + len(css[0]["px"]) / 600 * n ** 2) / 10))   # estimate_number_of_bins.m
    mc = _model_corr(r, nb) if len(r) >= 60 else None
    md = _model_dist(d, MAXD_UM, nb) if len(r) >= 60 else None
    if mc is None or not np.isfinite(mc["cost"]):
        used = "fixed 0.65"
        ps = lambda d, r: np.where(r >= .65, r, 0)
    elif md is not None and md["cost"] < mc["cost"]:
        used = "centroid distance"
        ps = lambda d, r: md["p"][np.clip((d * um / MAXD_UM * nb).astype(int), 0, nb - 1)]
    else:
        used = "spatial correlation"
        ps = lambda d, r: np.where(r > 0, mc["p"][np.clip((r * nb).astype(int), 0, nb - 1)], 0)
    E = []
    for (a, b), (i, j, dd, rr) in P.items():
        p = ps(dd, rr)
        k = p >= .5
        E += list(zip(p[k], rr[k], [a] * k.sum(), i[k], [b] * k.sum(), j[k]))
    E.sort(key=lambda e: (-e[0], -e[1]))
    own = {}
    mem = {}
    for s in range(n):
        for i in range(len(css[s]["px"])):
            own[(s, i)] = (s, i); mem[(s, i)] = {s: i}
    for p, rr, a, i, b, j in E:
        u, v = own[(a, i)], own[(b, j)]
        if u != v and not set(mem[u]) & set(mem[v]):
            for s, k in mem[v].items():
                own[(s, k)] = u
            mem[u].update(mem.pop(v))
    out = np.full((len(mem), n), -1)
    for k, m in enumerate(mem.values()):
        for s, i in m.items():
            out[k, s] = i
    matched = [e for e in E if own[(e[2], e[3])] == own[(e[4], e[5])]]
    return out, dict(used=used, aligns=aligns, pairs=len(r),
                     corr_matched=float(np.median([e[1] for e in matched])) if matched else np.nan,
                     threshold=None if mc is None else float(mc["x"][np.argmax(mc["p"] >= .5)]))


def match_mouse(job):
    """Registration of one mouse. job: (footprints per session, the cohousing sessions first; number of
    cohousing sessions; um per pixel values). Returns, per scale, the map over the cohousing sessions
    and over all sessions; a chance map, with the cohousing sessions moved apart by 30 pixels; the maps
    with demo.m's rotation search of 30 degrees ("rot30"); and the pairwise alignments with their
    agreement, for both searches."""
    As, nd, ums = job
    css = [cells(A) for A in As]
    n = len(css)
    pairs = align_pairs(css, (5.0, 30.0))
    al = align_all(css, pairs[5.0])
    keep = ("rot", "dx", "dy", "corr", "near", "chance")
    out = dict(quality=[(a["corr"], a["near"], a["chance"]) for a in al], joined=[a["to"] for a in al],
               pairs={mr: {k: {q: v[q] for q in keep} for k, v in p.items()} for mr, p in pairs.items()},
               agree={mr: consistency(p, n) for mr, p in pairs.items()})
    def maps(um, al):
        d = register(css[:nd], um, al[:nd]) if nd > 1 else (None, None)
        s = register(css, um, al) if n > nd else (None, None)
        return dict(coh=d[0], all=s[0], info=[None if i is None else {k: i[k] for k in ("used", "pairs", "corr_matched")} for i in (d[1], s[1])])
    for um in ums:
        out[um] = maps(um, al)
    al30 = align_all(css, pairs[30.0])
    out["rot30"] = dict(maps(ums[0], al30), joined=[a["to"] for a in al30])
    out["steps"] = [[{k: v for k, v in a.items() if k in ("rot", "dx", "dy")} for a in q["steps"]] for q in al]
    if nd > 1:
        far = [dict(a, steps=a["steps"] + [dict(rot=0.0, dx=30.0 * k, dy=0.0)], cen=a["cen"] + [30.0 * k, 0]) for k, a in enumerate(al[:nd])]
        out["chance"] = register(css[:nd], ums[0], far)[0]
    return out


def synthetic(job):
    """The matching on a made-up second session, where the true matches are known. The cells of a real
    session are rotated by `deg` and moved by (12, -9) pixels; 60% are dropped and as many cells of
    another mouse are put in their place; each cell is then moved by a normal jitter of 2 pixels. Returns
    the shares of true matches found and of found matches that are true, and the rotation found."""
    A, other, deg, maxrot, seed = job
    rng = np.random.default_rng(seed)
    a, o = cells(A), cells(other)
    n = len(a["px"])
    keep = np.sort(rng.permutation(n)[:round(.4 * n)])
    new = rng.permutation(len(o["px"]))[:n - len(keep)]
    c = np.array([CANVAS[1], CANVAS[0]]) / 2
    px, cen = [], []
    for src, i, move in [(a, i, True) for i in keep] + [(o, i, False) for i in new]:
        r, col, w = src["px"][i]
        j = rng.normal(0, 2, 2)
        q = np.c_[col, r].astype(float)
        q = (_rot(q, deg, c) + [12, -9] if move else q) + j
        k = w >= .5 * w.max()
        px.append((q[:, 1], q[:, 0], w)); cen.append(np.average(q[k], axis=0, weights=w[k]))
    b = dict(px=px, cen=np.array(cen), shape=a["shape"])
    css = [a, b]
    pr = align_pairs(css, (maxrot,))[maxrot]
    m = register(css, UM, align_all(css, pr))[0]
    both = m[(m >= 0).all(1)]
    true = sum(j < len(keep) and keep[j] == i for i, j in both)
    return dict(deg=deg, search=maxrot, cells=n, found=true / len(keep), correct=true / max(len(both), 1), rot=pr[0, 1]["rot"])
