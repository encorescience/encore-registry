"""Placing coronal sections of the inferior colliculus in the Allen Mouse Brain Common Coordinate Framework (CCF v3).

The paper took the borders of CIC, DCIC and ECIC and the rostrocaudal position from this atlas (Methods). Each section
is matched to oblique coronal planes of the average template by masked correlation. The positions of a mouse's sections
are then found together, for an even spacing of 0.12 mm, and each section is aligned to its plane by rotation, scale,
shift and shear.
"""
import collections
import gzip
import json
import re

import numpy as np
from scipy import fft as sf
from scipy import ndimage as ndi
from scipy import optimize as op
from skimage.filters import threshold_otsu

import borders
import garcia

SOURCE = "https://download.alleninstitute.org/informatics-archive/current-release/mouse_ccf"
FILES = (f"{SOURCE}/annotation/ccf_2017/annotation_25.nrrd", f"{SOURCE}/average_template/average_template_25.nrrd")
TREE = "http://api.brain-map.org/api/v2/structure_graph_download/1.json"
BREGMA = 5.4                                    # mm from the front of the volume, so that AP = BREGMA - 0.025 * plane
AP = np.round(np.arange(-3.7, -5.56, -.1), 2)   # mm from bregma searched
PITCH = (0, 5, 10)                              # degrees, the dorsal side caudal
FINE = np.arange(-3.7, -5.501, -.02)
V = {}


def _nrrd(b):
    i = b.index(b"\n\n")
    h = dict(l.split(": ", 1) for l in b[:i].decode().split("\n") if ": " in l)
    t = {"unsigned int": "<u4", "unsigned short": "<u2"}[h["type"]]
    return np.frombuffer(gzip.decompress(b[i + 2:]), t).reshape([int(q) for q in h["sizes"].split()][::-1]).transpose(2, 1, 0)


def _tree():
    """Function that gives the label numbers of the structures below any of the acronyms."""
    paths = {}

    def walk(n, path):
        paths[n["id"]] = path + [n["acronym"]]
        for c in n["children"]:
            walk(c, paths[n["id"]])
    walk(json.loads(garcia.fetch(TREE))["msg"][0], [])
    return lambda *names: [i for i, p in paths.items() if set(names) & set(p)]


def geniculate():
    """MGv and MGd in the atlas per 0.1 mm from bregma: pixels of 25 um of MGv, MGd and MGm on one side, the height above
    which MGd lies along the long axis of the two (0 dorsal, 1 ventral), and whether the optic tract is labelled lateral
    to them."""
    L, ids, out = _nrrd(garcia.fetch(FILES[0])), _tree(), {}
    v, d, m, o = [np.isin(L, ids(a))[:, :, 228:] for a in ("MGv", "MGd", "MGm", "opt")]
    for ap in np.round(np.arange(-2.4, -4.05, -.1), 1):
        k = int(round((BREGMA - ap) / .025))
        core = v[k] | d[k]
        row = dict(MGv=int(v[k].sum()), MGd=int(d[k].sum()), MGm=int(m[k].sum()), border=np.nan, tract=False)
        if core.sum() > 20:
            r, c = np.where(core)
            q = np.c_[c, r] - np.mean([c, r], 1)
            e = np.linalg.eigh(np.cov(q.T))[1][:, 1]
            u = q @ (e * np.sign(e[1]))
            u, is_v = (u - u.min()) / np.ptp(u), v[k][r, c]
            H = np.arange(0, 1.001, .02)
            row["border"] = float(H[np.argmin([np.sum(is_v & (u < h)) + np.sum(~is_v & (u >= h)) for h in H])])
            row["tract"] = bool(o[k].any() and np.where(o[k])[1].max() > c.max() - 3)
        out[float(ap)] = row
    return out


def load():
    """Annotation and template at 25 um, from the Allen Institute into memory."""
    V["label"], template = [_nrrd(garcia.fetch(u)) for u in FILES]
    ids = V["ids"] = _tree()
    t = template.astype(np.float32)
    t = t / np.percentile(t[380:440][t[380:440] > 60], 50)
    V["template"] = np.clip(t, 0, 1.6)
    V["care"] = ~ndi.binary_dilation(np.isin(V["label"], ids("Isocortex", "HPF", "OLF", "CTXsp")), iterations=2)
    V["ic"] = np.isin(V["label"], ids("IC"))
    div = np.zeros(V["label"].shape, np.uint8)
    for k, a in enumerate(("ICc", "ICd", "ICe"), 1):
        div[np.isin(V["label"], ids(a))] = k
    V["division"] = div
    V["planes"] = {(p, a): (plane(V["template"], a, p), plane(V["care"], a, p, 0) > .5) for p in PITCH for a in AP}


def plane(vol, ap, pitch, order=1):
    """An oblique coronal plane, 25 um per pixel, at `ap` mm from bregma at 2.5 mm depth."""
    dv, ml = np.mgrid[0:260, 0:456]
    k = (BREGMA - ap) / .025 + np.tan(np.deg2rad(pitch)) * (100 - dv)
    return ndi.map_coordinates(np.asarray(vol, np.float32), [k, dv, ml], order=order, mode="nearest")


def section_images(experiment, numbers, downsample=3):
    """Images of an experiment of the Allen Mouse Brain Atlas, by their number from the rostral end: um per pixel and
    pixels. They are the sections themselves, the data the claims file names, sent by the Allen API as JPEG only."""
    from PIL import ImageFile
    api = "https://api.brain-map.org/api/v2"
    q = f"{api}/data/query.json?criteria=model::SectionImage,rma::criteria,%5Bdata_set_id%24eq{experiment}%5D,rma::options%5Bnum_rows%24eqall%5D"
    S = sorted(json.loads(garcia.fetch(q))["msg"], key=lambda s: -s["section_number"])
    out = {}
    for i in numbers:
        p = ImageFile.Parser()
        p.feed(garcia.fetch(f"{api}/section_image_download/{S[i - 1]['id']}?downsample={downsample}&quality=80"))
        out[i] = S[i - 1]["resolution"] * 2 ** downsample, np.asarray(p.close())
    return out


def _whole(n):
    return "IC_acq-5x" in n and "psiIC" not in n and "ontraIC" not in n


def _brightness(n, P):
    """Background brightness of a section in blocks of P um, scaled to the median of the tissue; the known blocks."""
    x, px = garcia.IM[n]
    x = x[1 if "_acq-20x" in n or "Alexa594andAlexa488" in n else 0]
    f = max(1, int(round(P / px)))
    h, w = x.shape
    b = x[:h // f * f, :w // f * f].reshape(h // f, f, w // f, f).transpose(0, 2, 1, 3).reshape(h // f, w // f, -1)
    known = (b == 0).mean(-1) < .2
    lo = np.percentile(b, 30, axis=-1).astype(np.float32)
    v = lo[known]
    th = threshold_otsu(np.log(v + 1))
    ts = np.median(v[np.log(v + 1) > th])
    bg = np.median(v[np.log(v + 1) <= th]) if (np.log(v + 1) <= th).mean() > .01 else np.percentile(v, 1)
    F = np.clip((lo - bg) / (ts - bg + 1e-6), 0, 1.6)
    F[~known] = 0
    return F, known, f * px


def to_atlas(p, y, x):
    """Position in the image (um from its centre) to row and column of the atlas plane. p: rotation in degrees, scale
    in x and y, shift in x and y (um), shear."""
    t = np.deg2rad(p[0])
    a, b = np.cos(t) * x - np.sin(t) * y, np.sin(t) * x + np.cos(t) * y
    return (b * p[2] + p[4]) / 25., ((a + p[5] * b) * p[1] + p[3]) / 25.


def _centre(n, ap, pitch):
    """Where the centre of the image should lie (um): on the midline for a whole section, on one inferior colliculus for
    a hemisection."""
    if _whole(n):
        return [(5700., None)]
    m = plane(V["ic"], ap, pitch, 0) > .5
    m[:, :228] = False
    if m.sum() < 20:
        c = [(7700., 2300.), (3700., 2300.)]
    else:
        r, k = np.where(m)
        c = [(k.mean() * 25, r.mean() * 25), (11400 - k.mean() * 25, r.mean() * 25)]
    if "IC_acq-20x" in n:
        c = [q for q in c if (q[0] > 5700) == any(f in n for f in borders.MIRRORED)]
    return c


def _coarse(F, K, px, G, C, cen, rots=(-10, 0, 10), s=1.02):
    """Best shift for a few rotations, by masked normalised correlation in the Fourier domain."""
    best, q = [], px / 25.
    Gd = ndi.zoom(ndi.gaussian_filter(G, q / 2.5), 1 / (q * s), order=1)
    Cd = (ndi.zoom(C.astype(np.float32), 1 / (q * s), order=1) > .5).astype(np.float32)
    for rot in rots:
        Kr = (ndi.rotate(K.astype(np.float32), rot, reshape=True, order=1) > .6).astype(np.float32)
        Fr = ndi.rotate(F, rot, reshape=True, order=1) * Kr
        sh = [sf.next_fast_len(Gd.shape[i] + 2 * Fr.shape[i]) for i in (0, 1)]
        f = lambda a: sf.rfft2(a.astype(np.float64), sh)
        g = lambda a: sf.irfft2(a, sh)
        pad = [(Fr.shape[0] // 2,), (Fr.shape[1] // 2,)]
        GP, CP = np.pad(Gd, pad), np.pad(Cd, pad, constant_values=1)
        a1, a2, a3 = np.conj(f(Kr)), np.conj(f(Fr)), np.conj(f(Fr ** 2))
        b1, b2, b3 = f(CP), f(CP * GP), f(CP * GP ** 2)
        n = np.maximum(g(b1 * a1), 1e-3)
        sF, sG = g(b1 * a2), g(b2 * a1)
        vF, vG = g(b1 * a3) / n - (sF / n) ** 2, g(b3 * a1) / n - (sG / n) ** 2
        H, L = GP.shape[0] - Fr.shape[0] + 1, GP.shape[1] - Fr.shape[1] + 1
        r = np.where((n > .6 * Kr.sum()) & (vF > .004) & (vG > .004),
                     (g(b2 * a2) - sF * sG / n) / n / np.sqrt(np.maximum(vF * vG, 1e-8)), -1)[:H, :L]
        oy, ox = Fr.shape[0] / 2 - Fr.shape[0] // 2, Fr.shape[1] / 2 - Fr.shape[1] // 2
        yy, xx = (np.arange(H) + oy)[:, None] * q * s * 25, (np.arange(L) + ox)[None] * q * s * 25
        r = r - .03 * (rot / 12) ** 2 - .04 * np.min(
            [(((xx - cx) ** 2 + ((yy - cy) ** 2 if cy is not None else 0)) / 500 ** 2) * np.ones(r.shape) for cx, cy in cen], 0)
        i = np.unravel_index(np.argmax(r), r.shape)
        best.append((r[i], (-rot, s, s, (i[1] + ox) * q * s * 25, (i[0] + oy) * q * s * 25, 0.)))
    return sorted(best, key=lambda t: -t[0])


def _refine(F, K, px, G, C, start, cen, evaluations):
    """Six-parameter alignment; the correlation less small penalties for rotation, scale, shear and shift."""
    unit, p0 = np.array([4, .04, .04, 120, 120, .04]), np.array(start, float)
    Cf, Gs = C.astype(np.float32), ndi.gaussian_filter(G, .7)
    r, c = np.mgrid[0:F.shape[0], 0:F.shape[1]]
    y, x = (r - F.shape[0] / 2) * px, (c - F.shape[1] / 2) * px

    def cost(d):
        p = p0 + d * unit
        at = to_atlas(p, y, x)
        W = K * (ndi.map_coordinates(Cf, at, order=1, cval=1) > .5)
        A, s = ndi.map_coordinates(Gs, at, order=1, cval=0), W.sum()
        if s < 50:
            v = -1
        else:
            f, a = F - (W * F).sum() / s, A - (W * A).sum() / s
            v = (W * f * a).sum() / np.sqrt((W * f ** 2).sum() * (W * a ** 2).sum() + 1e-9)
        shape = ((p[1] - 1) / .1) ** 2 + ((p[2] - 1) / .1) ** 2 + ((p[1] - p[2]) / .08) ** 2 + (p[5] / .08) ** 2
        far = min(np.hypot(p[3] - cx, p[4] - cy) if cy is not None else abs(p[3] - cx) for cx, cy in cen)
        return -v + .006 * shape + .03 * (p[0] / 12) ** 2 + .04 * (far / 500) ** 2
    m = op.minimize(cost, np.zeros(6), method="Powell", options=dict(maxfev=evaluations, xtol=.05, ftol=1e-4))
    return -m.fun, tuple(p0 + m.x * unit)


def _scores(n):
    F, K, px = _brightness(n, 80)
    S = np.zeros((len(PITCH), len(AP)))
    for i, p in enumerate(PITCH):
        for j, a in enumerate(AP):
            G, C = V["planes"][p, a]
            cen = _centre(n, a, p)
            S[i, j] = _refine(F, K, px, G, C, _coarse(F, K, px, G, C, cen)[0][1], cen, 90)[0]
    return S


def _align(job):
    n, ap, pitch = job
    F, K, px = _brightness(n, 40)
    F2, K2, px2 = _brightness(n, 80)
    best = (-9,)
    for a in (ap - .03, ap, ap + .03):
        G, C, cen = plane(V["template"], a, pitch), plane(V["care"], a, pitch, 0) > .5, _centre(n, a, pitch)
        for b in _coarse(F2, K2, px2, G, C, cen)[:2]:
            s, p = _refine(F, K, px, G, C, b[1], cen, 160)
            if s > best[0]:
                best = (s, p, a)
    return dict(name=n, ap=ap, pitch=pitch, score=best[0], place=best[1], plane=best[2], shape=F.shape, px=px)


def ordinals(names):
    """Place of a section in its mouse's series, from the slide and section numbers of all images of the dandiset."""
    last = collections.defaultdict(int)
    part = lambda n: (garcia.mouse(n), int((re.search(r"slide(\d+)", n) or [0, 0])[1]), int(re.search(r"section(\d+)", n)[1]))
    for m, s, k in map(part, (n for n in names if "section" in n)):
        last[m, s] = max(last[m, s], k)

    def place(n):
        m, s, k = part(n)
        return k + sum(v for (a, b), v in last.items() if a == m and b < s)
    return place


def _series(Q, X, sign, step, sd=.03, weight=.02):
    """Most likely positions of a mouse's sections: the match of each, less a penalty for uneven spacing."""
    o = np.lexsort((np.arange(len(X)), X))
    S, B = np.zeros((len(X), len(FINE))), np.zeros((len(X), len(FINE)), int)
    for t, i in enumerate(o):
        if t == 0:
            S[t] = Q[i]
            continue
        d = X[i] - X[o[t - 1]]
        W = S[t - 1][:, None] - weight * (((FINE[None] - FINE[:, None]) - sign * step * d) / (sd * max(d, .25) ** .5)) ** 2
        B[t], S[t] = W.argmax(0), W.max(0) + Q[i]
    j, ap = S[-1].argmax(), np.zeros(len(X))
    for t in range(len(X) - 1, -1, -1):
        ap[o[t]] = FINE[j]
        j = B[t][j]
    return S[-1].max(), ap


def positions(names, scores, place, step=.12):
    """Position (mm from bregma) and pitch per section."""
    out = {}
    odd = [n for n in names if "MG220615_sample-slide4" in n]          # one section out of the order of its series
    for m in sorted({garcia.mouse(n) for n in names}):
        L = [n for n in names if garcia.mouse(n) == m and n not in odd]
        X, best = np.array([place(n) for n in L]), None
        for i, p in enumerate(PITCH):
            Q = np.array([np.interp(-FINE, -AP, scores[n][i]) for n in L])
            if m in borders.SC_FIRST:
                for r, n in enumerate(L):
                    k = tuple(int(re.search(w + r"(\d+)", n)[1]) for w in ("slide", "section"))
                    rostral = k <= borders.SC_FIRST[m] if m in borders.REVERSED else k >= borders.SC_FIRST[m]
                    lim = -4.80 + .02 * p
                    Q[r] -= (FINE < lim) if rostral else (FINE > lim + .02)
            s, ap = _series(Q, X, -1 if m in borders.REVERSED else 1, step)
            if best is None or s > best[0]:
                best = s, p, ap
        out.update({n: (round(float(a), 2), best[1]) for n, a in zip(L, best[2])})
    for n in odd:
        i = AP <= -4.6
        out[n] = float(AP[i][scores[n][2][i].argmax()]), 10
    return out


def match(names):
    return dict(zip(names, garcia.parallel(_scores, names)))


def align(where):
    return {r["name"]: r for r in garcia.parallel(_align, [(n, a, p) for n, (a, p) in where.items()])}


def division(r, xy, size, shift=0., border=0.):
    """Division (1 CIC, 2 DCIC, 3 ECIC, 0 none) and side (1 where the atlas's right is) of points in um of an aligned
    image. `shift` reads the plane that many mm further rostral; `border` moves the border of CIC outwards by um."""
    u, v = to_atlas(r["place"], xy[:, 1] - r["shape"][0] * r["px"] / 2, xy[:, 0] - r["shape"][1] * r["px"] / 2)
    L = plane(V["division"], r["plane"] + shift, r["pitch"], 0)
    if border:
        near = ndi.distance_transform_edt((L != 2) & (L != 3), return_indices=True)[1]
        shell = L[near[0], near[1]]
        inside = ndi.distance_transform_edt(L == 1) - ndi.distance_transform_edt(L != 1)
        core = inside > -border / 25
        L = np.where(L == 0, 0, np.where(core, 1, np.where(L == 1, shell, L)))
    return ndi.map_coordinates(L, [u, v], order=0, cval=0).astype(int), v * 25 > 5700
