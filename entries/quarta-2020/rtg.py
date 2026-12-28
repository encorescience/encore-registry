"""Loading and measures for EBRAINS:C8P7-6X0 (Quarta et al.), wide-field imaging during reach-to-grasp.

Files are streamed from the EBRAINS data proxy with fsspec: tables whole, image stacks and videos by
byte range (only the frames the analysis uses). Nothing is written to disk.

Where each parameter comes from is said beside it: "Methods" is the paper's Materials and Methods,
"claims" the header of claims/quarta-2020.yaml (details D1 to D6), "assumption" a choice the paper
leaves open, "standard" a choice that cannot change a result.
"""
import io
import json
import struct
import time

import fsspec
import numpy as np
import pandas as pd
from PIL import Image
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.linalg import eigh
from scipy.ndimage import distance_transform_edt, gaussian_filter, label, uniform_filter
from scipy.signal import butter, filtfilt, lfilter
from scipy.spatial.distance import squareform
from scipy.stats import f as f_dist, rankdata, studentized_range, t as t_dist

DATASET = "ebrains:c8p7-6x0"
VERSION = "v1"
BASE = ("https://data-proxy.ebrains.eu/api/v1/public/datasets/"
        "8b7de843-2a4e-47dc-a71f-3477aeb74f34")

FS = 25.0            # imaging rate, Hz (Methods; checked against the time column)
FS_VIDEO = 200.0     # behaviour camera, frames/s (Methods; checked against the video headers)
PRE, POST = 100, 150  # frames before and after MoveON: -4 to 6 s, 250 frames (Methods)
TIME = np.arange(-PRE, POST) / FS
N_COMPONENTS = 40    # NMF components (Methods)
LOWPASS = 9.0        # Hz (Methods)
FILTER_ORDER = 4     # assumption: the paper names no filter; Butterworth, order 4
PX_PER_MM = 9.6      # video scale: the 10 mm bar of Figure 6A spans 0.273 of the 352-pixel frame

# Allen atlas grid of the parcellation PNG: 25 um per outline pixel (456 x 528, the size of the CCF
# top view at 25 um); one stack pixel is 60 um (12 mm over 200 pixels, Methods). The offset is found
# from the area traces, see `fit_offset`.
ATLAS_UM, STACK_UM = 25.0, 60.0
SCALE = STACK_UM / ATLAS_UM
OFFSET = (35, -12)   # atlas row and column of stack pixel (0, 0); `fit_offset` recovers it
BREGMA = (216, 228)  # row, column on the atlas grid: CCF bregma at AP 5.4 mm, on the midline. The
#                      rings and the bregma dot of Figures 1D and 2 are at this place.
RFA, CFA = (2.3, 0.9), (0.2, 1.7)  # AP, ML in mm (Methods)
FORELIMB_RADIUS = 0.35  # mm. Assumption: outer radius of the rings drawn in Figure 1D

# A point (row, column on the atlas grid) inside each area of the left hemisphere, read off the
# outlines of the PNG. SSp-m and SSp-n follow the CSV columns, see the notebook's finding.
SEEDS = {
    "MOs": (142, 183), "MOp": (174, 144), "SSp-bfd": (267, 85), "SSp-ll": (232, 153),
    "SSp-m": (178, 81), "SSp-n": (219, 70), "SSp-tr": (263, 153), "SSp-ul": (210, 121),
    "SSp-un": (227, 106), "SSs": (258, 46), "RSPagl": (319, 183), "RSPd": (307, 205),
    "VISrl": (311, 98), "VISa": (288, 142), "VISal": (331, 71), "VISam": (306, 159),
    "VISl": (368, 75), "VISli": (367, 62), "VISp": (368, 123), "VISpm": (340, 160)}
AREAS = ["MOs", "RFA", "MOp", "CFA"] + [a for a in SEEDS if a not in ("MOs", "MOp")]
NAMES = [f"{a}_{h}" for h in "LR" for a in AREAS]          # 44 areas (Methods)
SSP = [a for a in AREAS if a.startswith("SSp")]

_fs = fsspec.filesystem("http")


# ---------------------------------------------------------------- loading
def _retry(get, tries=8):
    """The data proxy sometimes drops a connection or answers with an error: try again, waiting longer each time."""
    for i in range(tries):
        try:
            return get()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(min(2 ** i, 30))


def file_list():
    listing = _retry(lambda: _fs.cat_file(BASE + "?limit=500"))
    return pd.DataFrame(json.loads(listing)["objects"])[["name", "bytes"]]


def read(name):
    return _retry(lambda: _fs.cat_file(f"{BASE}/{name}"))


def _ranges(name, spans):
    out = _retry(lambda: _fs.cat_ranges([f"{BASE}/{name}"] * len(spans), [a for a, _ in spans],
                                        [b for _, b in spans], batch_size=8, on_error="raise"))
    for (a, b), o in zip(spans, out):
        assert len(o) == b - a, "the server did not honour the byte range"
    return out


def npy_shape(name):
    head = _ranges(name, [(0, 128)])[0]
    return np.lib.format.read_array_header_1_0(io.BytesIO(head[8:]))


def frames(rec, starts, n, kind="dfof"):
    """Frames [s, s + n) of a stack for each s in starts, as a list of (n, 200, 200) arrays."""
    suffix, dtype = (".stk.aln.dfof.npy", "<f4") if kind == "dfof" else (".stk.aln.npy", "<u2")
    size = 40000 * np.dtype(dtype).itemsize
    raw = _ranges(f"{rec}/{rec}{suffix}", [(128 + s * size, 128 + (s + n) * size) for s in starts])
    return [np.frombuffer(b, dtype).reshape(n, 200, 200) for b in raw]


def movements(files):
    """One row per coordinate file. MoveON (s) is in the file name (data descriptor)."""
    names = [f for f in files.name if f.endswith("_metacarp_xy_coord.csv")]
    blobs = _retry(lambda: _fs.cat([f"{BASE}/{n}" for n in names]))
    rows = []
    for n in names:
        blob = blobs[f"{BASE}/{n}"]
        folder, base = n.split("/")[0], n.split("/")[-1]
        rows.append({"folder": folder, "named": base.split("_sec_")[0], "mouse": folder.split("_")[0],
                     "onset": float(base.split("_sec_")[1].split("_")[0]), "file": n,
                     "xy": pd.read_csv(io.BytesIO(blob))[["X", "Y"]].to_numpy(float), "blob": blob})
    return pd.DataFrame(rows).sort_values(["folder", "onset"]).reset_index(drop=True)


def area_table(rec):
    return pd.read_csv(io.BytesIO(read(f"{rec}/{rec}_dfof.csv")))


def video_header(rec):
    h = _ranges(f"{rec}/{rec}_behavior.avi", [(0, 4096)])[0]
    i, j = h.find(b"avih") + 8, h.find(b"strh") + 8
    scale, rate = struct.unpack("<2I", h[j + 20:j + 28])
    return {"fps": rate / scale, "frames": struct.unpack("<I", h[i + 16:i + 20])[0],
            "size": struct.unpack("<2I", h[i + 32:i + 40])}


# ---------------------------------------------------------------- parcellation
# The parcellation is deposited only as a PNG, and the video frames are JPEGs. Both are the dataset's own
# files, decoded here with Pillow; no figure of the paper is read.
_decode_image = Image.open


def outlines(rec):
    """The parcellation outlines of the deposited PNG on the 25 um atlas grid (4 PNG pixels each)."""
    return np.array(_decode_image(io.BytesIO(read(f"{rec}/{rec}.stk.aln.png"))).convert("L"))[2::4, 2::4]


def atlas_labels(png):
    """Area index (1 to 20, 0 elsewhere) on the atlas grid: regions enclosed by the outlines of the
    left hemisphere (free of text), outline pixels given to the nearest region, mirrored."""
    lab, _ = label(png[:, :228] < 250)
    ids = [lab[p] for p in SEEDS.values()]
    assert 0 not in ids and len(set(ids)) == len(ids)
    ix = distance_transform_edt(lab == 0, return_distances=False, return_indices=True)
    filled = lab[ix[0], ix[1]]
    out = np.zeros_like(filled)
    for k, i in enumerate(ids, 1):
        out[filled == i] = k
    return np.concatenate([out, out[:, ::-1]], 1)


def _grid(offset):
    ii, jj = np.mgrid[:200, :200]
    return SCALE * ii + offset[0], SCALE * jj + offset[1]


def masks(labels, offset=OFFSET, radius=FORELIMB_RADIUS, exclusive=False):
    """Boolean 200 x 200 mask of each area. RFA and CFA are discs. exclusive=False: their pixels also
    count in the larger areas (D4 a); True: they are taken out of them (D4 b)."""
    r, c = _grid(offset)
    ri, ci = np.rint(r).astype(int), np.rint(c).astype(int)
    ok = (ri >= 0) & (ri < labels.shape[0]) & (ci >= 0) & (ci < labels.shape[1])
    v = np.zeros((200, 200), int)
    v[ok] = labels[ri[ok], ci[ok]]
    out = {}
    for k, a in enumerate(SEEDS, 1):
        out[a + "_L"], out[a + "_R"] = (v == k) & (c < 228), (v == k) & (c >= 228)
    ap, ml = (BREGMA[0] - r) * ATLAS_UM / 1000, (c - BREGMA[1]) * ATLAS_UM / 1000
    discs = {f"{n}_{h}": (np.hypot(ap - p[0], ml - s * p[1]) <= radius) & (v > 0)
             for n, p in (("RFA", RFA), ("CFA", CFA)) for h, s in (("L", -1), ("R", 1))}
    if exclusive:
        small = np.any(list(discs.values()), 0)
        out = {k: m & ~small for k, m in out.items()}
    out.update(discs)
    return {k: out[k] for k in NAMES}


def ml_mm(offset=OFFSET):
    return (_grid(offset)[1] - BREGMA[1]) * ATLAS_UM / 1000


def fit_offset(labels, stack, table):
    """Offset of the stack on the atlas grid that best gives the CSV's area means."""
    best = []
    flat = stack.reshape(len(stack), -1)
    for oy in range(OFFSET[0] - 4, OFFSET[0] + 5):
        for ox in range(OFFSET[1] - 4, OFFSET[1] + 5):
            m = masks(labels, (oy, ox))
            best.append((np.mean([np.abs(flat[:, v.ravel()].mean(1) - table[k].to_numpy()).mean()
                                  for k, v in m.items() if k in table]), oy, ox))
    return sorted(best)


# ---------------------------------------------------------------- denoising (Methods; D1 to D3)
def exact_nndsvd(X, k):
    """Deterministic NNDSVD start (Boutsidis and Gallopoulos 2008) from an exact SVD, so that the
    factorization needs no random seed. The paper names no initialisation (assumption). The
    eigenvectors are found in double precision with SciPy."""
    X = X.astype(np.float64)
    val, V = eigh(X.T @ X, driver="evd")
    idx = np.argsort(val)[::-1][:k]
    S, V = np.sqrt(np.maximum(val[idx], 0)), V[:, idx]
    U = X @ V / S
    W, H = np.zeros((X.shape[0], k)), np.zeros((k, X.shape[1]))
    W[:, 0], H[0] = np.sqrt(S[0]) * np.abs(U[:, 0]), np.sqrt(S[0]) * np.abs(V[:, 0])
    for j in range(1, k):
        u, v = U[:, j], V[:, j]
        up, vp, un, vn = np.maximum(u, 0), np.maximum(v, 0), np.maximum(-u, 0), np.maximum(-v, 0)
        a, b = np.linalg.norm(up) * np.linalg.norm(vp), np.linalg.norm(un) * np.linalg.norm(vn)
        if a < b:
            up, vp, a = un, vn, b
        f = np.sqrt(S[j] * a)
        W[:, j], H[j] = f * up / np.linalg.norm(up), f * vp / np.linalg.norm(vp)
    return W, H


def random_start(X, k, seed):
    """Random start: absolute normal values scaled to the mean of X, as scikit-learn's "random"."""
    rng, s = np.random.default_rng(seed), np.sqrt(X.mean() / k)
    return s * np.abs(rng.standard_normal((X.shape[0], k))), s * np.abs(rng.standard_normal((k, X.shape[1])))


def factorize(epochs, max_iter=200, tol=1e-4, seed=None, dtype=np.float32):
    """NMF of one mouse. epochs: (trials, 250, pixels) DF/F0 in %. Each trial is offset by its minimum
    when that is below 0 (Methods). seed None: the NNDSVD start; a number: a random start. Returns W
    (pixels, 40), H (40, trials, 250), relative error, iterations.

    The paper gives neither start nor stopping rule. Coordinate descent, NNDSVD, 200 iterations and a
    tolerance of 1e-4 are the defaults scikit-learn had in 2020 (assumption). dtype is the precision of
    the iterations. The factorization has many near-equal solutions, so the notebook also runs other
    starts, more iterations, double precision and an input changed by one part in a million."""
    from sklearn.decomposition import non_negative_factorization
    n, t, p = epochs.shape
    low = epochs.reshape(n, -1).min(1)
    X = np.ascontiguousarray((epochs - np.minimum(low, 0)[:, None, None]).reshape(n * t, p).T, dtype)
    W, H = exact_nndsvd(X, N_COMPONENTS) if seed is None else random_start(X, N_COMPONENTS, seed)
    W, H, it = non_negative_factorization(X, W=np.ascontiguousarray(W, dtype), H=np.ascontiguousarray(H, dtype),
                                          n_components=N_COMPONENTS, init="custom", solver="cd",
                                          max_iter=max_iter, tol=tol)
    err = np.linalg.norm(X - W @ H) / np.linalg.norm(X - X.mean(1, keepdims=True))
    return W, H.reshape(N_COMPONENTS, n, t), err, it


def vessel_map(raw_mean, cortex):
    """Superficial vessels in the raw image: pixels darker than their surround (difference of
    Gaussians, 1 and 5 pixels, relative), the darkest 15% of the cortex. Assumption (D1)."""
    f = raw_mean.astype(float)
    w = cortex.astype(float)
    smooth = lambda s: gaussian_filter(f * w, s) / np.maximum(gaussian_filter(w, s), 1e-6)
    d = smooth(1) / np.maximum(smooth(5), 1e-6) - 1
    return cortex & (d < np.quantile(d[cortex], 0.15))


def judge_components(W, H, cortex, vessels, ml, share=0.5, noise=None):
    """The three rules of the Methods as repeatable measures (D1 a, assumption). The "highest
    activation" is the 2% of cortical pixels with the largest weight. share: the fraction of them a rule
    asks for (0.5; the notebook also shows 0.4 and 0.6).
    vessel: more than half of them on the vessels.
    edge: more than half of them within 0.3 mm of the cortex mask's edge and lateral (over 2.5 mm from
    the midline), where the temporal bones start.
    noisy: over half of the cortex has more than half of the component's 98th percentile weight
    (widespread), and its peak contribution is below the median of the 40 (low). noise: the share of the
    cortex this rule asks for (default: share); 0.25 is a variant."""
    edge = distance_transform_edt(cortex) * STACK_UM / 1000
    e, v, m = edge[cortex], vessels[cortex], np.abs(ml[cortex])
    sd = H.reshape(len(H), -1).std(1)
    rows = []
    for k in range(W.shape[1]):
        w = W[:, k]
        top = w >= np.quantile(w, 0.98)
        rows.append({"vessel_frac": v[top].mean(), "edge_frac": ((e[top] <= 0.3) & (m[top] > 2.5)).mean(),
                     "spread": (w > 0.5 * np.quantile(w, 0.98)).mean(), "peak": np.quantile(w, 0.98) * sd[k]})
    q = pd.DataFrame(rows)
    q["vessel"], q["edge"] = q.vessel_frac > share, q.edge_frac > share
    q["noisy"] = (q.spread > (share if noise is None else noise)) & (q.peak < q.peak.median())
    q["removed"] = q.vessel | q.edge | q.noisy
    return q


def judge_frame(W, H, cortex, vessels, ml, share=0.5):
    """The same rules for maps of the whole 200 x 200 frame. The highest activation is the 2% of the frame's
    pixels with the largest weight. The Methods draw no mask before the factorization, so "the edge of the
    mask where the skull starts to form the temporal bones" is read as the edge of the 44 areas and all that
    lies beyond it (assumption): a component is also removed when more than half of these pixels are outside
    the areas (outside). edge: outside, or by the lateral edge as in `judge_components`."""
    c = cortex.ravel()
    near = ((distance_transform_edt(cortex) * STACK_UM / 1000 <= 0.3) & (np.abs(ml) > 2.5)).ravel() & c
    sd, rows = H.reshape(len(H), -1).std(1), []
    for k in range(W.shape[1]):
        w = W[:, k]
        q98 = np.quantile(w, 0.98)
        top = w >= q98
        rows.append({"outside_frac": (~c)[top].mean(), "vessel_frac": (vessels.ravel() & c)[top].mean(),
                     "edge_frac": (~c | near)[top].mean(), "spread": (w[c] > 0.5 * q98).mean(), "peak": q98 * sd[k]})
    q = pd.DataFrame(rows)
    q["outside"], q["vessel"], q["edge"] = q.outside_frac > share, q.vessel_frac > share, q.edge_frac > share
    q["noisy"] = (q.spread > share) & (q.peak < q.peak.median())
    q["removed"] = q.vessel | q.edge | q.noisy
    return q


def window(t0, t1):
    """Frames from t0 to t1 s, both included."""
    return (TIME >= t0 - 1e-6) & (TIME <= t1 + 1e-6)


def finish(x, phase="zero"):
    """Subtract each trace's mean in -2 to -0.5 s (Methods; D2), then low-pass at 9 Hz (Methods).
    phase: "zero" (D3 a) or "causal" (D3 b). x: (..., 250)."""
    x = x - x[..., window(-2, -0.5)].mean(-1, keepdims=True)
    b, a = butter(FILTER_ORDER, LOWPASS / (FS / 2))
    return filtfilt(b, a, x, axis=-1) if phase == "zero" else lfilter(b, a, x, axis=-1)


# ---------------------------------------------------------------- response measures (Methods)
BASELINE = (-2, -1)
SEARCH = (-2, 1.5)   # PeakMax window


def threshold(x):
    b = x[..., window(*BASELINE)]
    return b.mean(-1) + 1.96 * b.std(-1, ddof=1)


def response(trace, t1=SEARCH[1], crossing="first"):
    """PeakMax, latency to it and to half of it, slope from 50% to 90%. crossing: "first" sample at or
    above the level in the search window up to the peak, or "last" upward crossing before the peak."""
    s = window(SEARCH[0], t1)
    x, t = trace[s], TIME[s]
    p = int(np.argmax(x))
    out = {"peak": x[p], "t_peak": t[p], "t_half": np.nan, "slope": np.nan}
    if x[p] <= 0:
        return out

    def reach(f):
        up = x[:p + 1] >= f * x[p]
        if crossing == "first":
            return int(np.argmax(up))
        below = np.flatnonzero(~up)
        return int(below[-1] + 1) if len(below) else 0
    i50, i90 = reach(0.5), reach(0.9)
    out["t_half"] = t[i50]
    # (90% - 50% of PeakMax) / (time at 90% - time at 50%); undefined when both fall in one sample
    if i90 > i50:
        out["slope"] = 0.4 * x[p] / (t[i90] - t[i50])
    return out


def crossing_time(trace, how):
    """First threshold crossing, s from MoveON: how="after" the baseline window, from -1 s on; "run"
    the start of the unbroken run above threshold that holds the peak."""
    th = threshold(trace)
    s = window(-1 + 1 / FS, SEARCH[1])
    if how == "after":
        up = np.flatnonzero(trace[s] > th)
        return TIME[s][up[0]] if len(up) else np.nan
    s = window(*SEARCH)
    x, t = trace[s], TIME[s]
    p = int(np.argmax(x))
    if x[p] <= th:
        return np.nan
    below = np.flatnonzero(x[:p] <= th)
    return t[below[-1] + 1] if len(below) else t[0]


# ---------------------------------------------------------------- functional connectivity
def trial_correlations(x):
    """x: (trials, areas, samples) -> zero-lag Pearson matrices (trials, areas, areas)."""
    z = x - x.mean(-1, keepdims=True)
    z = z / np.linalg.norm(z, axis=-1, keepdims=True)
    return z @ z.transpose(0, 2, 1)


def combine(c, how):
    if how == "mean":
        return c.mean(0)
    z = np.arctanh(np.clip(c, -1 + 1e-7, 1 - 1e-7)).mean(0)
    return np.tanh(z)


def ward(c, how):
    """how="rows": Euclidean distance between rows of the matrix; "1-r": 1 minus the correlation."""
    if how == "rows":
        return linkage(c, "ward")
    d = np.clip(1 - (c + c.T) / 2, 0, None)
    np.fill_diagonal(d, 0)
    return linkage(squareform(d, checks=False), "ward")


def clusters(Z, height):
    return fcluster(Z, height, "distance")


# ---------------------------------------------------------------- kinematics (Methods)
def moving_mean(x, width):
    pad = np.pad(x, ((width // 2,) * 2,) + ((0, 0),) * (x.ndim - 1), "edge")
    if x.ndim == 1:
        return np.convolve(pad, np.ones(width) / width, "valid")
    return np.stack([np.convolve(pad[:, i], np.ones(width) / width, "valid") for i in range(x.shape[1])], 1)


def kinematics(xy, smooth=0, what="position"):
    """Seven parameters of the Methods from metacarpus coordinates at 200 frames/s, in mm and s.
    smooth: width in frames of a centred moving mean (0: none) of the positions, or of the speed (the
    path length is then that of the raw positions). The paper names no filter: the width is an
    assumption and the notebook shows several."""
    p = xy / PX_PER_MM
    if smooth and what == "position":
        p = moving_mean(p, smooth)
    step = np.hypot(*np.diff(p, axis=0).T)
    speed = step * FS_VIDEO
    if smooth and what == "speed":
        speed = moving_mean(speed, smooth)
    acc = np.abs(np.diff(speed)) * FS_VIDEO
    d = np.diff(speed)
    nz = np.flatnonzero(np.abs(d) > 1e-9)          # a flat top is one local maximum
    peaks = [b for a, b in zip(nz[:-1], nz[1:]) if d[a] > 0 and d[b] < 0]
    return {"mean speed": speed.mean(), "max speed": speed.max(), "duration": len(step) / FS_VIDEO,
            "pathlength": step.sum(), "speed peaks": int(sum(speed[i] > speed.mean() for i in peaks)),
            "mean acceleration": acc.mean(), "max acceleration": acc.max()}


def correlate(X, y, how="spearman"):
    """Correlation of each column of X (movements x areas) with y, leaving out undefined values.
    Returns r and the two-sided p of the t distribution."""
    r, n = np.full(X.shape[1], np.nan), np.isfinite(X).sum(0)
    for k in range(X.shape[1]):
        ok = np.isfinite(X[:, k])
        if ok.sum() < 5:
            continue
        a, b = (X[ok, k], y[ok]) if how == "pearson" else (rankdata(X[ok, k]), rankdata(y[ok]))
        if a.std() > 0 and b.std() > 0:
            r[k] = np.corrcoef(a, b)[0, 1]
    t = r * np.sqrt((n - 2) / np.maximum(1 - r ** 2, 1e-12))
    return r, 2 * t_dist.sf(np.abs(t), n - 2)


# ---------------------------------------------------------------- ANOVA and post hoc test
def mixed_anova(Y):
    """Two-way mixed ANOVA. Y: (movements, areas, windows). The unit is a movement and area pair, area
    is between units and window within (claims, fig4c-anova-window-area), Greenhouse-Geisser corrected."""
    n, a, k = Y.shape
    cell, win, gm = Y.mean(0), Y.mean((0, 1)), Y.mean()
    area = cell.mean(1, keepdims=True)
    ms_e = (((Y - Y.mean(2, keepdims=True)) - (cell - area)) ** 2).sum() / (a * (n - 1) * (k - 1))
    S = np.einsum("nai,naj->ij", Y - cell, Y - cell) / (a * (n - 1))
    P = np.eye(k) - 1 / k
    Sc = P @ S @ P
    eps = np.trace(Sc) ** 2 / ((k - 1) * (Sc ** 2).sum())
    dfe = a * (n - 1) * (k - 1) * eps
    out = {"epsilon": eps, "df_error": dfe, "ms_within": ms_e}
    for name, ss, df in (("window", n * a * ((win - gm) ** 2).sum(), k - 1),
                         ("interaction", n * ((cell - area - win + gm) ** 2).sum(), (a - 1) * (k - 1))):
        F = ss / df / ms_e
        out[name] = {"F": F, "df": df * eps, "p": f_dist.sf(F, df * eps, dfe)}
    return out


def tukey(Y, pairs, ms=None, df=None):
    """Adjusted p of Tukey's HSD over all areas x windows cells of Y for the cell pairs asked for, each
    ((area, window), (area, window)). ms, df: the error term; by default the pooled variance within
    cells, one standard error for all pairs (claims, header)."""
    n, a, k = Y.shape
    m = Y.mean(0)
    if ms is None:
        ms, df = ((Y - m) ** 2).sum() / (a * k * (n - 1)), a * k * (n - 1)
    d = np.array([m[p] - m[q] for p, q in pairs])
    return d, studentized_range.sf(np.abs(d) / np.sqrt(ms / n), a * k, df), np.sqrt(ms / n), df


# ---------------------------------------------------------------- behaviour video (clock check)
def video_index(rec, size):
    """(offset, length) of every frame of the MJPEG AVI, from its idx1 chunk at the end of the file."""
    name, n = f"{rec}/{rec}_behavior.avi", video_header(rec)["frames"]
    tail = _ranges(name, [(size - 16 * n - 8, size)])[0]
    assert tail[:4] == b"idx1"
    idx = np.frombuffer(tail[8:], "<u4").reshape(n, 4)
    movi = _ranges(name, [(0, 8192)])[0].find(b"movi")
    return idx[:, 2].astype(np.int64) + movi + 8, idx[:, 3].astype(np.int64)


def video_frames(rec, index, first, last):
    """Frames [first, last) of a recording's video, gray, read as one byte range."""
    off, length = index
    last = min(last, len(off))
    a, b = int(off[first]), int(off[last - 1] + length[last - 1])
    blob = _ranges(f"{rec}/{rec}_behavior.avi", [(a, b)])[0]
    return np.stack([np.asarray(_decode_image(io.BytesIO(blob[o - a:o - a + n])).convert("L"), np.float32)
                     for o, n in zip(off[first:last], length[first:last])])


def paw_lag(rec, index, onset, xy, margin=60, half=8):
    """Lag (video frames) at which the image moves most along the tracked path. Motion is the absolute
    difference of frames 4 apart, each pixel less its mean over the frames read and over its SD; the
    score is its mean in a 17 x 17 patch around the coordinate of each frame. About 0 when coordinates
    and video share a clock. Returns the lag and the score at lags -margin to margin."""
    first = int(round(onset * FS_VIDEO)) - margin
    vid = video_frames(rec, index, first - 2, first + len(xy) + 2 * margin + 2)
    mot = np.abs(vid[4:] - vid[:-4])
    mot = uniform_filter(mot, (1, 2 * half + 1, 2 * half + 1))
    mot = (mot - mot.mean(0)) / (mot.std(0) + 1)
    x, y = np.rint(xy).astype(int).T
    i = np.arange(len(x))
    score = np.array([mot[np.minimum(margin + g + i, len(mot) - 1), y, x].mean()
                      for g in range(-margin, margin + 1)])
    return int(np.argmax(score)) - margin, score
