"""Heights read from Figures S3 and S4 of the paper's supplement, which are vector graphics on one page of its PDF (the
file that Table S2 is read from). The paper does not print the template height of its slices. Each figure draws, beside
the curves of active voxels along the cord, one bar for each probabilistic segment C5 to C8. The darkest row of the bars
of C5, C6 and C7 is matched to the template height where that segment's map is largest, and a straight line through the
three turns page coordinates into template heights. C8 is left out, as its bar is cut by the field of view."""
import io

import numpy as np
import pypdf
import requests

import cordfmri as cf
import template as tp

BARS = {"/Im28": "C5", "/Im27": "C6", "/Im26": "C7"}          # from left to right in both figures


def _walk(page):
    """The long polylines (each over 8 points) and the placed images of a page, in page coordinates (upward)."""
    M = np.eye(3)
    stack, path, lines, images = [], [], [], []
    at = lambda a: (np.array([float(a[0]), float(a[1]), 1.0]) @ M)[:2]
    for a, op in pypdf.generic.ContentStream(page.get_contents(), page.pdf).operations:
        if op == b"q":
            stack.append(M.copy())
        elif op == b"Q":
            M = stack.pop()
        elif op == b"cm":
            v = [float(x) for x in a]
            M = np.array([[v[0], v[1], 0], [v[2], v[3], 0], [v[4], v[5], 1]]) @ M
        elif op == b"m":
            path.append([at(a)])
        elif op == b"l":
            path[-1].append(at(a))
        elif op in (b"S", b"s", b"n", b"f"):
            lines += [np.array(q) for q in path if op in (b"S", b"s") and len(q) > 8]
            path = []
        elif op == b"Do":
            images.append((a[0], M.copy()))
    return lines, images


def curves():
    """{figure: {"curves": [(heights, counts on the page's scale)], "residual": largest misfit of the three bars}}"""
    pdf = pypdf.PdfReader(io.BytesIO(requests.get(cf.SUPPLEMENT, headers=cf.AGENT, timeout=180).content))
    page = next(p for p in pdf.pages if "Figure S3." in p.extract_text() and "Figure S4." in p.extract_text())
    lines, images = _walk(page)
    levels = tp.pam50()["levels"]
    dark = {}
    for im in page.images:
        name = "/" + im.name.split(".")[0]
        if name in BARS:
            v = np.asarray(im.image.convert("RGB"), float).sum(2)
            v = v[:, v.shape[1] // 2]
            dark[name] = (np.flatnonzero(v <= v.min() + 0.01 * np.ptp(v)).mean() + 0.5) / len(v)      # from the top
    split = np.mean([M[2, 1] for _, M in images])
    out = {}
    for fig, top in (("S3", True), ("S4", False)):
        bars = [(M[2, 1] + (1 - dark[n]) * M[1, 1], int(levels[BARS[n]].sum((0, 1)).argmax()))
                for n, M in images if n in BARS and (M[2, 1] > split) == top]
        k = np.polyfit(*zip(*bars), 1)
        parts = {}
        for q in lines:
            if (q[:, 1].mean() > split) == top:
                parts.setdefault("next", []).append(q)
        joined = []                                    # a curve is stored in pieces that follow each other
        for q in parts["next"]:
            if joined and np.abs(joined[-1][-1] - q[0]).max() < 0.5:
                joined[-1] = np.vstack([joined[-1], q])
            else:
                joined.append(q)
        out[fig] = {"curves": [(np.polyval(k, q[:, 1]), q[:, 0] - q[:, 0].min()) for q in joined],
                    "residual": max(abs(np.polyval(k, y) - z) for y, z in bars)}
    return out
