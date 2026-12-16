"""Loading and measures for the smart line scan (SLS) dataset EBRAINS 74DX-JVC.

Dataset: "Recordings of mice layer IV barrel cortex activity using two-photon functional
microscopy and Smart Line Scanning" (doi:10.25493/74DX-JVC, version v1, Knowledge Graph id
424f8f13-9d5f-41ac-a225-ba4c8517f19e), the data of Brondi et al. (2020), Cell Reports 30,
doi:10.1016/j.celrep.2020.01.105.

Files are streamed from the EBRAINS data proxy into memory with fsspec; nothing is written to
disk. Where each parameter comes from is said where it is defined:
  - "Methods" means the paper's STAR Methods, quoted at the parameter;
  - "standard choice" marks a detail that cannot change an outcome;
  - "assumption" marks a choice the paper leaves open (said what and why).
"""
from __future__ import annotations

import io
import json
import re
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import fsspec
import h5py
import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import ndimage
import tifffile
from scipy.sparse.linalg import LinearOperator, svds
from scipy.spatial import cKDTree

KG_ID = "424f8f13-9d5f-41ac-a225-ba4c8517f19e"
VERSION = "v1"
DOI = "10.25493/74DX-JVC"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"

# Standard choice: number of parallel HTTP reads (speed only).
N_THREADS = 16


def url(path: str) -> str:
    return BASE + "/" + urllib.parse.quote(path)


def read_bytes(path: str) -> bytes:
    """One file into memory. The proxy occasionally answers 404 for a file it lists (seen once
    in a full run), so a failed read is retried with pauses."""
    for attempt in range(6):
        try:
            with fsspec.open(url(path), "rb") as f:
                return f.read()
        except Exception:  # transient HTTP errors; retry
            if attempt == 5:
                raise
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(path)


def list_files() -> pd.DataFrame:
    """Every object of the dataset version, from the data proxy (pages of 1000)."""
    objs, marker = [], None
    while True:
        u = BASE + "?limit=1000" + ("&marker=" + urllib.parse.quote(marker) if marker else "")
        with urllib.request.urlopen(u) as r:
            page = json.load(r)["objects"]
        objs += page
        if len(page) < 1000:
            break
        marker = page[-1]["name"]
    return pd.DataFrame(objs)


def list_dir(prefix: str) -> tuple[list[dict], list[str]]:
    """Objects and sub-folders directly under a folder (prefix ending in "/"), from the data proxy."""
    objs, subdirs, marker = [], [], None
    while True:
        u = (BASE + "?limit=1000&delimiter=/&prefix=" + urllib.parse.quote(prefix)
             + ("&marker=" + urllib.parse.quote(marker) if marker else ""))
        for attempt in range(6):  # the proxy sometimes answers 500; retry with pauses
            try:
                with urllib.request.urlopen(u, timeout=120) as r:
                    page = json.load(r)["objects"]
                break
            except Exception:
                if attempt == 5:
                    raise
                time.sleep(5 * (attempt + 1))
        objs += [o for o in page if "name" in o]
        subdirs += [o["subdir"] for o in page if "subdir" in o]
        if len(page) < 1000:
            break
        marker = page[-1].get("name") or page[-1].get("subdir")
    return objs, subdirs


def read_summary() -> pd.DataFrame:
    """data_summary.csv: one row per SLS acquisition (state, mouse folder, trajectory, surround)."""
    d = pd.read_csv(io.BytesIO(read_bytes("data_summary.csv")), sep=";")
    d["folder"] = (d["state"] + d["folder name"] + d["reference SLS"] + d["acquisition name"]).str.rstrip("/")
    d["traj_dir"] = (d["state"] + d["folder name"] + d["reference SLS"]).str.rstrip("/")
    d["state"] = d["state"].str.rstrip("/")
    d["mouse"] = d["folder name"].str.rstrip("/").str.split("_").str[0]
    d["trajectory"] = d["reference SLS"].str.rstrip("/")
    return d


# ---------------------------------------------------------------- acquisition metadata (.xml)

def parse_xml(text: str) -> dict:
    """Bruker PrairieView .xml of one SLS acquisition."""
    def val(key):
        m = re.search(rf'<PVStateValue key="{key}" value="([^"]+)"', text)
        return m.group(1) if m else None
    traj = np.array(re.findall(r'<Freehand x="([\d.eE\-]+)" y="([\d.eE\-]+)"', text), float)
    frames = re.findall(
        r'<Frame relativeTime="([\d.eE\-]+)"[^>]*index="(\d+)"[^>]*>\s*<File [^>]*filename="([^"]+)"'
        r'.*?key="linesPerFrame" value="(\d+)".*?key="pixelsPerLine" value="(\d+)"'
        r'.*?key="scanLinePeriod" value="([\d.eE\-]+)"', text, flags=re.S)
    fr = pd.DataFrame(frames, columns=["relative_time", "index", "file", "lines", "pixels", "line_period"])
    for c in ["relative_time", "line_period"]:
        fr[c] = fr[c].astype(float)
    for c in ["index", "lines", "pixels"]:
        fr[c] = fr[c].astype(int)
    seq = re.search(r'<Sequence type="([^"]+)"', text)
    lsd = re.search(r'<PVLinescanDefinition[^>]*mode="([^"]+)"[^>]*SourcePixelsPerLine="(\d+)"'
                    r'[^>]*SourceLinesPerFrame="(\d+)"', text)
    return {
        "date": re.search(r'<PVScan[^>]*date="([^"]+)"', text).group(1),
        "sequence_type": seq.group(1) if seq else None,
        "scan_mode": lsd.group(1) if lsd else None,
        "source_width": int(lsd.group(2)) if lsd else None,
        "source_height": int(lsd.group(3)) if lsd else None,
        "dwell_us": float(val("dwellTime")),
        "bit_depth": int(val("bitDepth")),
        "um_per_px": float(re.search(r'key="micronsPerPixel">\s*<IndexedValue index="XAxis" value="([^"]+)"', text).group(1)),
        "header_frame_period": float(val("framePeriod")),
        "trajectory": traj,  # (n pixels, 2): x (column), y (row) in the source raster image, 1-based
        "frames": fr,
    }


def read_xml(folder: str) -> dict:
    objs, _ = list_dir(folder + "/")
    name = [o["name"] for o in objs if o["name"].endswith(".xml")]
    if len(name) != 1:
        raise FileNotFoundError(f"{folder}: {len(name)} xml files")
    x = parse_xml(read_bytes(name[0]).decode("utf-8-sig", errors="replace"))
    x["xml"] = name[0]
    x["listing"] = {o["name"].rsplit("/", 1)[-1]: o["bytes"] for o in objs}
    fr = x["frames"]
    x["line_period"] = float(fr.line_period.iloc[0]) if len(fr) else np.nan
    x["n_lines"] = int(fr.lines.sum()) if len(fr) else 0
    x["n_pixels"] = int(fr.pixels.iloc[0]) if len(fr) else 0
    return x


# ---------------------------------------------------------------- SLS pixel data (.ome.tif)

def _read_tif(path: str) -> np.ndarray:
    # first page only: the OME metadata of each file describes the whole multi-file series
    with tifffile.TiffFile(io.BytesIO(read_bytes(path))) as t:
        return t.pages[0].asarray()


def frame_files(folder: str, xml: dict) -> pd.DataFrame:
    """The frames the .xml lists, with whether each file is in the dataset and its size."""
    fr = xml["frames"].sort_values("index").copy()
    fr["present"] = fr.file.map(lambda f: f in xml["listing"])
    fr["bytes"] = fr.file.map(lambda f: xml["listing"].get(f, 0))
    return fr


def read_sls(folder: str, xml: dict, leading_only: bool = True) -> np.ndarray:
    """Lines of one SLS acquisition, (lines, pixels) uint16, frames concatenated in order
    (Data descriptor: "a sequence of Tiff files that must be concatenated ... Each line of the tiff
    files contains the acquisition of a full trajectory").

    Some acquisitions lack files that their .xml lists (shown in the notebook). With
    leading_only, only the frames before the first missing file are read, so that the lines
    returned are contiguous in time (assumption: a gap cannot be bridged for time-series
    measures)."""
    fr = frame_files(folder, xml)
    if leading_only and not fr.present.all():
        fr = fr.iloc[:int(np.argmin(fr.present.values))]
    fr = fr[fr.present]
    if len(fr) == 0:
        return np.empty((0, xml["n_pixels"]), np.uint16)
    paths = [folder + "/" + f for f in fr.file]
    out = np.empty((int(fr.lines.sum()), int(fr.pixels.iloc[0])), np.uint16)
    starts = np.concatenate([[0], np.cumsum(fr.lines.values)[:-1]])
    with ThreadPoolExecutor(N_THREADS) as ex:
        for s, n, a in zip(starts, fr.lines.values, ex.map(_read_tif, paths)):
            a = np.asarray(a)
            if a.ndim == 3:
                a = a.reshape(-1, a.shape[-1])
            if a.shape != (n, out.shape[1]):
                raise ValueError(f"{folder}: tif shape {a.shape} against xml {(n, out.shape[1])}")
            out[s:s + n] = a
    return out


# ---------------------------------------------------------------- reference segmentation (.mat)

def _rois_from_inside(ri: np.ndarray, n: int) -> list[np.ndarray]:
    """ROI pixels from a (cells, 2, max points) rois_inside array padded with zeros: the columns
    whose two coordinates are both above 0 (coordinates are 1-based, so 0 is padding)."""
    return [ri[c][:, (ri[c] > 0).all(0)].T.astype(int) for c in range(n)]


def read_mat(path: str) -> dict | None:
    """The reference segmentation of one SLS trajectory (.mat, MATLAB 5 or 7.3).

    Fields used: numero_neuronas (cells), rois_inside (ROI pixel coordinates, row then column,
    1-based; checked against the A masks and the trajectories in the notebook), reference_image
    (or imagen in the older files of the awake mice m16 and m17, which have no reference_image),
    scanlinePeriod. The ROI pixels of a cell are the non-zero columns of rois_inside. Three
    layouts occur: (i) numero_puntos holds the ROI pixel count per cell and equals the non-zero
    columns; (ii) in the older GUI files (m16, m17) numero_puntos counts the outline points of the
    field roi, not the ROI pixels; (iii) in the file of m15 numero_puntos is a single 0. The
    notebook prints which layout each file has. movie_doc, where present, holds a raster movie
    (movie_ruido, frames x image pixels); its shape is returned, not its data.
    Returns None for a file with no segmentation."""
    b = read_bytes(path)
    if b[:19] == b"MATLAB 7.3 MAT-file":
        with h5py.File(io.BytesIO(b), "r") as h:
            d = h["data"]
            if "numero_neuronas" not in d:
                return None
            n = int(np.ravel(d["numero_neuronas"][()])[0])
            npts_field = np.ravel(d["numero_puntos"][()]).astype(int)
            ri = np.transpose(d["rois_inside"][()], (2, 1, 0))  # h5py gives (max pts, 2, cells)
            rois = _rois_from_inside(ri, n)
            ref = np.asarray(d["reference_image"][()]).T
            movie = None
            if "movie_doc" in d:
                md = d["movie_doc"]
                movie = {k: (tuple(md[k].shape[::-1]), str(md[k].dtype)) for k in md if isinstance(md[k], h5py.Dataset)}
            out = {"n_cells": n, "rois": rois, "reference_image": ref, "npts_field": npts_field,
                   "line_period": float(np.ravel(d["scanlinePeriod"][()])[0]) if "scanlinePeriod" in d else np.nan,
                   "has_movie": "movie_doc" in d, "movie": movie, "format": "7.3"}
            if "A" in d:
                out["A_counts"] = (np.asarray(d["A"][()]) > 0).sum(1) if d["A"].shape[0] == n else (np.asarray(d["A"][()]) > 0).sum(0)
    else:
        m = sio.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)
        if "data" not in m or not hasattr(m["data"], "numero_neuronas"):
            return None
        d = m["data"]
        n = int(d.numero_neuronas)
        ri = np.asarray(d.rois_inside)
        if ri.ndim == 2:
            ri = ri[None]
        rois = _rois_from_inside(ri, n)
        A = np.asarray(d.A) if hasattr(d, "A") else None
        ref = d.reference_image if hasattr(d, "reference_image") else d.imagen
        movie = None
        if hasattr(d, "movie_doc"):
            md = d.movie_doc
            movie = {k: (np.shape(getattr(md, k)), str(getattr(getattr(md, k), "dtype", type(getattr(md, k)).__name__)))
                     for k in md._fieldnames}
        out = {"n_cells": n, "rois": rois, "reference_image": np.asarray(ref, float),
               "npts_field": np.atleast_1d(d.numero_puntos).astype(int),
               "line_period": float(d.scanlinePeriod), "has_movie": hasattr(d, "movie_doc"), "movie": movie, "format": "5",
               "ref_field": "reference_image" if hasattr(d, "reference_image") else "imagen",
               # A: (trajectory pixels x cells) in the m15 file; (image pixels x cells) elsewhere
               "A_counts": (A > 0).sum(0) if A is not None and A.ndim == 2 else None}
    out["n_pixels"] = np.array([len(r) for r in out["rois"]])
    f = out["npts_field"]
    out["npts_layout"] = ("pixel count" if len(f) >= n and np.array_equal(f[:n], out["n_pixels"]) else
                          "single value" if len(f) == 1 and n > 1 else "other count")
    return out


# ---------------------------------------------------------------- pixel classes along the trajectory

def classify_pixels(traj: np.ndarray, rois: list[np.ndarray]) -> tuple[np.ndarray, np.ndarray]:
    """Assign each SLS pixel to a ROI, a ROI surround, or the background.

    Methods, Segmentation and ROIs detection: "pixels belonging to ROIs (if the distance between
    the pixel and a reference ROI was smaller than 1 pixel); ii) pixels in the surround of a ROI
    (if the distance between the pixel and a reference ROI was larger than 2 pixels and smaller
    than 4 pixels); iii) pixels in the background (if the distance between the pixel and all
    reference ROIs was larger than 4 pixels). If a pixel fell into more than one group or did
    not belong to any class, that pixel was not assigned to any of the groups."

    traj: (P, 2) x (column), y (row); rois: list of (n, 2) row, column arrays (1-based).
    Distances are Euclidean, from the trajectory point to the nearest pixel centre of each ROI.
    Returns (kind, cell): kind 1 ROI, 2 surround, 3 background, 0 unassigned; cell the ROI index
    for kinds 1 and 2, else -1. A pixel within 1 of one ROI and 2 to 4 of another falls in two
    groups and is unassigned; one in the surround of two ROIs is unassigned (it belongs to two
    surrounds)."""
    P = len(traj)
    pts = np.c_[traj[:, 1], traj[:, 0]]  # row, column
    allp = np.concatenate(rois)
    lab = np.concatenate([np.full(len(r), i) for i, r in enumerate(rois)])
    tree = cKDTree(allp)
    near = tree.query_ball_point(pts, r=4.0)
    kind = np.zeros(P, np.int8)
    cell = np.full(P, -1)
    dmin_all, _ = tree.query(pts)
    for i in range(P):
        if dmin_all[i] > 4:
            kind[i] = 3
            continue
        idx = np.asarray(near[i])
        if len(idx) == 0:
            continue
        d = np.hypot(*(allp[idx] - pts[i]).T)
        cells = lab[idx]
        per = {c: d[cells == c].min() for c in np.unique(cells)}
        in_roi = [c for c, v in per.items() if v < 1]
        in_sur = [c for c, v in per.items() if 2 < v < 4]
        groups = len(in_roi) + len(in_sur)
        if groups == 1:
            kind[i] = 1 if in_roi else 2
            cell[i] = (in_roi or in_sur)[0]
    return kind, cell


# ---------------------------------------------------------------- reference patch (Figure 3F)

def reference_box(traj: np.ndarray, min_rows: int = 5) -> np.ndarray:
    """Indices of the trajectory points of the reference patch, or an empty array.

    The dataset does not describe the patch; data_summary.csv flags it ("reference box") and the
    paper names it ("NoRMCorre on the reference patch", Figure 3F legend). In the trajectories it
    is a small raster scanned back and forth at the end of the trajectory: rows at whole-pixel y,
    y rising row by row, within the x range of the last row. The suffix of the trajectory with
    these properties is taken; it is a patch when it spans at least min_rows rows (a standard
    choice; the notebook compares the detection with the "reference box" column)."""
    x, y = traj[:, 0], traj[:, 1]
    onrow = np.abs(y - np.round(y)) < 0.05
    i = len(traj) - 1
    ry = np.round(y[i])
    while i > 0 and onrow[i - 1] and np.round(y[i - 1]) == ry:
        i -= 1
    xmin, xmax = x[i:].min(), x[i:].max()
    j = i
    while j > 0 and y[j - 1] <= y[j] + 0.05 and xmin - 1.5 <= x[j - 1] <= xmax + 1.5:
        j -= 1
    idx = np.arange(j, len(traj))
    rows = np.unique(np.round(y[idx][onrow[idx]]))
    return idx if len(rows) >= min_rows and xmax - xmin >= 4 else np.array([], int)


def patch_grid(traj: np.ndarray, box: np.ndarray) -> tuple[np.ndarray, np.ndarray, tuple[int, int]]:
    """Map the patch points that lie on its rows to an image grid: (points used, flat grid index,
    grid shape). Points between rows are left out; several points on one grid pixel are averaged."""
    p = traj[box]
    onrow = np.abs(p[:, 1] - np.round(p[:, 1])) < 0.05
    r = np.round(p[onrow, 1]).astype(int)
    c = np.round(p[onrow, 0]).astype(int)
    r -= r.min()
    c -= c.min()
    shape = (r.max() + 1, c.max() + 1)
    return box[onrow], r * shape[1] + c, shape


def patch_movie(X: np.ndarray, line_period: float, traj: np.ndarray, box: np.ndarray, rate_hz: float) -> np.ndarray:
    """The reference patch as a movie downsampled to rate_hz: lines averaged in bins of
    1 / rate_hz s (Figure 3F legend: "Data from the reference patch were downsampled in time
    before applying NoRMCorre"), each bin's points placed on the patch grid. Grid pixels
    without a point take the mean of the frame. Returns (frames, rows, columns)."""
    pts, flat, shape = patch_grid(traj, box)
    k = max(int(round(1.0 / (rate_hz * line_period))), 1)
    T = (X.shape[0] // k) * k
    B = X[:T, pts].astype(np.float32).reshape(-1, k, len(pts)).mean(1)
    npix = shape[0] * shape[1]
    cnt = np.bincount(flat, minlength=npix)
    M = np.zeros((B.shape[0], npix), np.float32)
    for j in range(len(pts)):
        M[:, flat[j]] += B[:, j]
    filled = cnt > 0
    M[:, filled] /= cnt[filled]
    M[:, ~filled] = M[:, filled].mean(1, keepdims=True)
    return M.reshape(-1, *shape)


def _xcorr_shift(frames: np.ndarray, tmpl: np.ndarray, max_shift: int) -> np.ndarray:
    """Shift (dy, dx) of the content of each frame (frames, rows, columns) relative to tmpl that
    maximises their normalised correlation over the overlap, for whole-pixel shifts up to
    max_shift, refined to subpixel by a parabola through the peak and its neighbours. Returns
    (frames, 2). Computed for all frames at once."""
    T, H, W = frames.shape
    n = 2 * max_shift + 1
    best = np.full((T, n, n), -np.inf)
    for i, dy in enumerate(range(-max_shift, max_shift + 1)):
        for j, dx in enumerate(range(-max_shift, max_shift + 1)):
            a = frames[:, max(dy, 0):H + min(dy, 0), max(dx, 0):W + min(dx, 0)].reshape(T, -1).astype(np.float64)
            b = tmpl[max(-dy, 0):H + min(-dy, 0), max(-dx, 0):W + min(-dx, 0)].ravel().astype(np.float64)
            a, b = a - a.mean(1, keepdims=True), b - b.mean()
            den = np.sqrt((a * a).sum(1) * (b @ b))
            with np.errstate(invalid="ignore", divide="ignore"):
                best[:, i, j] = np.where(den > 0, (a @ b) / den, -np.inf)
    k = best.reshape(T, -1).argmax(1)
    i, j = np.divmod(k, n)
    t = np.arange(T)

    def sub(v0, v1, v2, inner):
        den = v0 - 2 * v1 + v2
        ok = inner & np.isfinite(den) & (den < 0)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(ok, 0.5 * (v0 - v2) / np.where(ok, den, -1.0), 0.0)
    iy, jx = (i > 0) & (i < n - 1), (j > 0) & (j < n - 1)
    oy = sub(best[t, np.clip(i - 1, 0, n - 1), j], best[t, i, j], best[t, np.clip(i + 1, 0, n - 1), j], iy)
    ox = sub(best[t, i, np.clip(j - 1, 0, n - 1)], best[t, i, j], best[t, i, np.clip(j + 1, 0, n - 1)], jx)
    return np.c_[i - max_shift + oy, j - max_shift + ox]


def rigid_shifts(M: np.ndarray, max_shift: int = 3, iterations: int = 2) -> np.ndarray:
    """Rigid motion of a movie (frames, rows, columns): per frame the (dy, dx) displacement of
    its content relative to a template, in pixels, positive along increasing row and column.
    Deviation from the paper, which ran NoRMCorre: a reimplementation of NoRMCorre's rigid step
    (Pnevmatikakis and Giovannucci 2017: cross-correlation of each frame with a template, peak
    refined to subpixel, template rebuilt from the aligned frames), since NoRMCorre is MATLAB
    and its Python port (CaImAn) is distributed through conda. Template: the mean frame, then the
    mean of the frames moved back by their whole-pixel shifts (standard choices). max_shift of 3
    pixels: the surround is at most 3 pixels, and SLS assumes smaller motion (Results)."""
    tmpl = M.mean(0)
    for it in range(iterations):
        sh = _xcorr_shift(M, tmpl, max_shift)
        if it < iterations - 1:
            r = np.round(sh).astype(int)
            tmpl = np.mean([np.roll(f, (-dy, -dx), (0, 1)) for f, (dy, dx) in zip(M, r)], 0)
    return sh


def synthetic_shift_test(M: np.ndarray, rng: np.random.Generator, sd: float, max_shift: int = 3,
                         noise: bool = True) -> dict:
    """Check of rigid_shifts on a patch movie of the data (verifier round 2): the mean frame moved
    by known shifts (content displacement, drawn per frame from a normal of SD sd pixels, clipped
    to +/- 2.5), plus the frames' residuals from the mean in shuffled order, so that the image, the
    patch size and the noise are those of the acquisition. Returns, per axis, the Pearson r and the
    least-squares slope of the estimated on the true shift (1 when recovered, positive when the sign
    convention is the content displacement), and the fraction of frames at the bound. noise=False
    leaves the residuals out (a check that the method recovers shifts on the patch's image)."""
    tmpl = M.mean(0)
    resid = M - tmpl
    true = np.clip(rng.normal(0, sd, (len(M), 2)), -2.5, 2.5)
    S = np.stack([ndimage.shift(tmpl, t, order=1, mode="nearest") for t in true]) + resid[rng.permutation(len(M))] * noise
    est = rigid_shifts(S, max_shift)
    out = {"at_bound": float((np.abs(est) >= max_shift - 1e-3).any(1).mean())}
    for k, name in [(0, "y"), (1, "x")]:
        out[f"r_{name}"] = corr(true[:, k], est[:, k])
        out[f"slope_{name}"] = float(np.polyfit(true[:, k], est[:, k], 1)[0])
    return out


# ---------------------------------------------------------------- PCA (MATLAB pca convention)

def pc1(X: np.ndarray) -> tuple[np.ndarray, float]:
    """First principal component of a [frames x pixels] array, pixels as variables.

    Methods: "the time vector of the first term in the SVD of the [num SLS pixel] x [num frames]
    raster" with MATLAB "pca", which centres each variable. Returns the PC1 score over time
    (time vector times singular value) and the fraction of variance it explains."""
    X = np.asarray(X, np.float32)
    T, P = X.shape
    mu = X.mean(0)
    total = float(((X - mu) ** 2).sum()) if T * P < 5e7 else float(sum(((X[:, j:j + 2000] - mu[j:j + 2000]) ** 2).sum() for j in range(0, P, 2000)))
    if P == 1:
        return (X[:, 0] - mu[0]).astype(float), 1.0
    if min(T, P) <= 500:
        Xc = (X - mu).astype(np.float64)
        u, s, vt = np.linalg.svd(Xc, full_matrices=False)
        score = u[:, 0] * s[0]
        return (-score if vt[0].sum() < 0 else score), float(s[0] ** 2 / total)
    ones = np.ones(T, np.float32)
    op = LinearOperator((T, P), dtype=np.float32,
                        matvec=lambda v: X @ v.ravel().astype(np.float32) - float(mu @ v.ravel()),
                        rmatvec=lambda u: X.T @ u.ravel().astype(np.float32) - mu * float(ones @ u.ravel()))
    # deterministic start vector (no random seed is needed); not constant, since a constant
    # vector is in the null space of the centred operator
    v0 = np.cos(np.arange(min(T, P), dtype=np.float32) * 0.7) + 1.5
    u, s, vt = svds(op, k=1, v0=v0, tol=1e-4)
    score = (u[:, 0] * s[0]).astype(float)
    # sign convention: positive loading sum, so that the score follows the mean fluorescence
    if vt[0].sum() < 0:
        score = -score
    return score, float(s[0] ** 2 / total)


# ---------------------------------------------------------------- AR(2) motion artifact detection

def _rolling_sum(x: np.ndarray, w: int) -> np.ndarray:
    c = np.concatenate([[0.0], np.cumsum(x, dtype=np.float64)])
    return c[w:] - c[:-w]


def rolling_corr(a: np.ndarray, b: np.ndarray, w: int) -> np.ndarray:
    """Pearson correlation of a and b in every window of w samples, moved one sample at a time."""
    n = float(w)
    sa, sb = _rolling_sum(a, w), _rolling_sum(b, w)
    saa, sbb, sab = _rolling_sum(a * a, w), _rolling_sum(b * b, w), _rolling_sum(a * b, w)
    cov = sab - sa * sb / n
    va, vb = saa - sa * sa / n, sbb - sb * sb / n
    with np.errstate(invalid="ignore", divide="ignore"):
        return cov / np.sqrt(va * vb)


def ar2_fit_global(x: np.ndarray) -> np.ndarray:
    """One-step predictions of an AR(2) model with intercept fitted by least squares over the whole
    series (reading a of the claim). The first two samples have no prediction (NaN)."""
    y = x[2:]
    Z = np.c_[np.ones(len(y)), x[1:-1], x[:-2]]
    coef, *_ = np.linalg.lstsq(Z, y, rcond=None)
    pred = np.full(len(x), np.nan)
    pred[2:] = Z @ coef
    return pred


def ar2_window_corr(x: np.ndarray, w: int) -> np.ndarray:
    """Correlation of x with the one-step predictions of an AR(2) model with intercept fitted
    within each window of w samples (reading b), windows moved one sample at a time. Computed
    from rolling sums of the normal equations."""
    y, z1, z2 = x[2:], x[1:-1], x[:-2]
    m = w - 2  # samples with a prediction in a window of w
    R = lambda v: _rolling_sum(v, m)
    S1, S2, Sy = R(z1), R(z2), R(y)
    S11, S22, S12 = R(z1 * z1), R(z2 * z2), R(z1 * z2)
    S1y, S2y, Syy = R(z1 * y), R(z2 * y), R(y * y)
    n = float(m)
    # Normal equations of y on [1, z1, z2], solved per window
    G = np.stack([np.stack([np.full_like(S1, n), S1, S2], -1),
                  np.stack([S1, S11, S12], -1),
                  np.stack([S2, S12, S22], -1)], -2)
    rhs = np.stack([Sy, S1y, S2y], -1)
    coef = np.linalg.solve(G + 1e-9 * np.eye(3), rhs[..., None])[..., 0]
    c0, c1, c2 = coef[:, 0], coef[:, 1], coef[:, 2]
    # yhat = c0 + c1 z1 + c2 z2; correlation of y and yhat from the sums
    Sh = c0 * n + c1 * S1 + c2 * S2
    Shh = (c0 * c0 * n + c1 * c1 * S11 + c2 * c2 * S22 + 2 * c0 * c1 * S1 + 2 * c0 * c2 * S2 + 2 * c1 * c2 * S12)
    Shy = c0 * Sy + c1 * S1y + c2 * S2y
    cov = Shy - Sh * Sy / n
    vh, vy = Shh - Sh * Sh / n, Syy - Sy * Sy / n
    with np.errstate(invalid="ignore", divide="ignore"):
        return cov / np.sqrt(np.clip(vh, 0, None) * vy)


def artifact_scan(score: np.ndarray, line_period: float, window_s: float = 10.0, thr: float = 0.3) -> dict:
    """Methods, Motion correction: "We fitted the time vector using an autoregressive model with
    order p = 2 (AR(2)) ... and computed the correlation between the time vector and its fit using
    a sliding window of ~10 s (the sliding window was moved in the temporal axis by one frame at a
    time). If the correlation coefficient dropped below a threshold value set to 0.3, a large
    motion artifact was detected". One SLS line is one frame of the [pixels x frames] raster."""
    w = max(int(round(window_s / line_period)), 5)
    pred = ar2_fit_global(score)
    ca = rolling_corr(score[2:], pred[2:], w)
    cb = ar2_window_corr(score, w)
    sec = max(int(round(1.0 / line_period)), 1)
    return {"window": w, "min_corr_global": float(np.nanmin(ca)), "min_corr_window": float(np.nanmin(cb)),
            "artifact_global": bool(np.nanmin(ca) < thr), "artifact_window": bool(np.nanmin(cb) < thr),
            "first_global_s": float(np.argmax(ca < thr) * line_period) if np.nanmin(ca) < thr else np.nan,
            "frac_below_global": float(np.mean(ca < thr)), "frac_below_window": float(np.mean(cb < thr)),
            "p05_corr_global": float(np.nanpercentile(ca, 5)), "median_corr_global": float(np.nanmedian(ca)),
            # the correlation trace of reading (a), one value per second (window start), for plotting
            "corr_trace_global": ca[::sec].astype(np.float32)}


# ---------------------------------------------------------------- neuropil strategies (Figure 4)

def neuropil_measures(X: np.ndarray, kind: np.ndarray, cell: np.ndarray, n_cells: int, alpha: float = 0.7) -> dict:
    """PC1 of the pixel groups and the three neuropil subtractions of the Methods (Motion
    correction and neuropil decontamination). X: [frames x pixels] float32.

    - global np: PC1 time vector of the background pixels, times 0.7, subtracted from each ROI.
    - local np: per ROI, PC1 of its surround pixels, times 0.7 (only with surround pixels).
    - weighted ROI PC1: PC1 of the [ROIs x frames] raster of ROI (and surround) means, each ROI
      weighted by its loading on PC1.
    The scale of a PC time vector is open (claim fig4f-neuropil-reduces-correlation); readings
    (a) the rank-one reconstruction averaged over the pixels, in fluorescence units, and (b) the
    PC score divided by the square root of the pixel count. Both are returned."""
    out = {}
    T = X.shape[0]
    roi_ids = [c for c in range(n_cells) if ((kind == 1) & (cell == c)).any()]
    F = np.stack([X[:, (kind == 1) & (cell == c)].mean(1) for c in roi_ids], 1) if roi_ids else np.zeros((T, 0))
    out["roi_ids"] = roi_ids
    out["F"] = F

    def rank1(Xs):
        Xs = np.asarray(Xs, np.float32)
        mu = Xs.mean(0)
        sc, ve = pc1(Xs)
        # loadings from the score: v = Xc^T u / s  (u s = score)
        v = (Xs - mu).T @ (sc / (sc @ sc)) if sc @ sc > 0 else np.zeros(Xs.shape[1])
        recon = np.outer(sc, v).mean(1)  # rank-one reconstruction averaged over pixels
        return sc, ve, recon, v

    bg = kind == 3
    out["n_bg"] = int(bg.sum())
    if bg.sum() >= 2:
        sc_g, ve_g, rec_g, _ = rank1(X[:, bg])
        out["global_pc1"], out["global_ve"] = sc_g, ve_g
        out["global_np_a"], out["global_np_b"] = rec_g, sc_g / np.sqrt(bg.sum())
    # local np, per ROI
    loc_sc, loc_ve, loc_a, loc_b = {}, {}, {}, {}
    for c in roi_ids:
        sel = (kind == 2) & (cell == c)
        if sel.sum() >= 2:
            sc, ve, rec, _ = rank1(X[:, sel])
            loc_sc[c], loc_ve[c], loc_a[c], loc_b[c] = sc, ve, rec, sc / np.sqrt(sel.sum())
    out["local_pc1"], out["local_ve"], out["local_np_a"], out["local_np_b"] = loc_sc, loc_ve, loc_a, loc_b
    # PC1 of each ROI's own pixels (Figure 4D)
    roi_pc = {}
    for c in roi_ids:
        sel = (kind == 1) & (cell == c)
        if sel.sum() >= 2:
            roi_pc[c] = pc1(X[:, sel])[0]
    out["roi_pc1"] = roi_pc
    # ROI raster (ROI and its surround averaged), PC1 and loadings
    if len(roi_ids) >= 2:
        R = np.stack([X[:, ((kind == 1) | (kind == 2)) & (cell == c)].mean(1) for c in roi_ids], 1)
        sc_r, ve_r, rec_r, v_r = rank1(R)
        out["roi_raster_ve"] = ve_r
        out["roi_raster_pc1"] = sc_r
        out["roi_weights"] = v_r
    return out


def pair_corr(F: np.ndarray) -> np.ndarray:
    """Pearson correlation of every pair of columns (upper triangle)."""
    if F.shape[1] < 2:
        return np.array([])
    C = np.corrcoef(F.T)
    iu = np.triu_indices(F.shape[1], 1)
    return C[iu]


# ---------------------------------------------------------------- one acquisition, all measures

def signal_snr(f: np.ndarray) -> float:
    """Methods, Calcium activity extraction: "The SNR was defined as the absolute maximum
    fluorescence value in each ROI ... divided by the standard deviation of the fluorescence values
    of all the no activity periods", these being "fluorescence values below the 25th percentile of
    the average trace"."""
    f = np.asarray(f, float)
    base = f[f < np.percentile(f, 25)]
    return float(np.abs(f).max() / base.std()) if base.size > 1 and base.std() > 0 else np.nan


def window_pixel_snr(Y: np.ndarray, w: int, step: int) -> np.ndarray:
    """Pixel SNR (Methods, Semi-automatic FOV segmentation: the maximum over the interval divided
    by the SD of the values below the 25th percentile) of each column of Y in windows of w lines
    starting every step lines. Returns (windows, pixels)."""
    V = np.lib.stride_tricks.sliding_window_view(Y, w, axis=0)[::step]  # (W, p, w)
    mx = V.max(-1)
    q = np.percentile(V, 25, axis=-1, keepdims=True)
    low = np.where(V < q, V, np.nan)
    sd = np.nanstd(low, -1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return mx / sd


def dff_snr(f: np.ndarray) -> float:
    """Signal SNR on dF/F0 (open detail S, reading b): F0 is the mean of the no-activity values,
    those below the 25th percentile of the trace (Methods, Calcium activity extraction: events
    "on dF/F0 (F0 from the no-activity periods)")."""
    f = np.asarray(f, float)
    f0 = f[f < np.percentile(f, 25)].mean() if f.size else np.nan
    return signal_snr((f - f0) / f0) if np.isfinite(f0) and f0 != 0 else np.nan


def reassignment(Xf: np.ndarray, kind: np.ndarray, cell: np.ndarray, ids: list, np_of: dict | None,
                 line_period: float, step_s: float = 5.0, traj: np.ndarray | None = None,
                 rngs: list | None = None, all_px: np.ndarray | None = None) -> dict:
    """Pixel reassignment (Methods, Motion correction, last paragraph): "If N pixels were originally
    identified ... we searched for the N pixels with highest SNR within the ROI + surround region
    in a sliding window of 10 s ... and we considered only these reassigned pixels". Done "after
    the neuropil decontamination": np_of maps each ROI to the neuropil trace subtracted from its
    pixels (the strategy is open detail S; the notebook runs global, local and weighted PC1). ROIs
    missing from np_of are left out. Deviation: the window is moved by step_s seconds, not one
    frame, for run time. Per ROI: (a) distinct pixels outside the original ROI that are ever among
    the N best, (b) the mean over windows of such pixels; and the signal SNR of the ROI trace
    before and after, on the trace (S reading a) and on dF/F0 (S reading b). After: at each line,
    the mean of the pixels chosen in the window whose centre is nearest.

    With traj (Figure 3F), the mean x and y position of the chosen pixels in each window,
    averaged over ROIs, and of two random controls, drawn with each generator of rngs (the
    claim's seed and four more): (a) N pixels from the ROI plus surround, (b) N pixels from
    all_px, the whole SLS without the reference patch."""
    w = int(round(10.0 / line_period))
    step = max(int(round(step_s / line_period)), 1)
    T = Xf.shape[0]
    if T < w + step:
        return {}
    res = {"count_a": [], "count_b": [], "snr_before": [], "snr_after": [], "dff_snr_before": [], "dff_snr_after": []}
    pos, pos_ra, pos_rb = [], [], []
    for c in ids:
        if np_of is not None and c not in np_of:
            continue
        roi = np.flatnonzero((kind == 1) & (cell == c))
        sur = np.flatnonzero((kind == 2) & (cell == c))
        if len(sur) == 0 or len(roi) == 0:
            continue
        pool = np.r_[roi, sur]
        Y = Xf[:, pool].astype(np.float32)
        if np_of is not None:
            Y = Y - np.asarray(np_of[c], np.float32)[:, None]
        snr = window_pixel_snr(Y, w, step)
        N = len(roi)
        top = np.argsort(-np.nan_to_num(snr, nan=-np.inf), axis=1)[:, :N]
        outside = top >= len(roi)
        res["count_a"].append(int(len(np.unique(top[outside]))))
        res["count_b"].append(float(outside.sum(1).mean()))
        centres = np.arange(top.shape[0]) * step + w // 2
        nearest = np.clip(np.searchsorted(centres, np.arange(T)), 0, len(centres) - 1)
        before = Y[:, :N].mean(1)
        sel = np.zeros((top.shape[0], len(pool)), bool)
        np.put_along_axis(sel, top, True, axis=1)
        after = (Y * sel[nearest]).sum(1) / N
        res["snr_before"].append(signal_snr(before))
        res["snr_after"].append(signal_snr(after))
        res["dff_snr_before"].append(dff_snr(before))
        res["dff_snr_after"].append(dff_snr(after))
        if traj is not None:
            P = traj[pool]
            W = top.shape[0]
            pos.append(P[top].mean(1))  # (windows, 2): x, y
            pos_ra.append([[P[g.choice(len(pool), N, replace=False)].mean(0) for _ in range(W)] for g in rngs])
            pos_rb.append([[traj[all_px[g.choice(len(all_px), N, replace=False)]].mean(0) for _ in range(W)] for g in rngs])
    if traj is not None and pos:
        res["win_start"] = np.arange(len(pos[0])) * step
        res["win_len"] = w
        # averaged over ROIs: pos (windows, 2); random controls (seeds, windows, 2)
        res["pos"], res["pos_rand_a"], res["pos_rand_b"] = (np.mean(np.asarray(v, float), 0) for v in (pos, pos_ra, pos_rb))
    return res


def fig3f_corr(X: np.ndarray, line_period: float, traj: np.ndarray, box: np.ndarray, re: dict,
               rates=(0.5, 1.0, 2.0, 5.0), rng: np.random.Generator | None = None) -> dict:
    """Figure 3F: per downsampling rate, rigid shifts of the reference patch (rigid_shifts), their
    mean over each reassignment window (assumption: the window's chosen pixels reflect the
    motion during that window), and the Pearson correlation of the X and Y shifts with the mean x
    and y position of the reassigned pixels and of the random controls. With rng, rigid_shifts is
    also checked on the patch movie with known shifts of SD 0.25 and 1 pixel, and of SD 1 pixel
    without noise (synthetic_shift_test)."""
    out = {}
    starts, w = re["win_start"], re["win_len"]
    for rate in rates:
        M = patch_movie(X, line_period, traj, box, rate)
        if len(M) < 10:
            continue
        sh = rigid_shifts(M)
        k = max(int(round(1.0 / (rate * line_period))), 1)
        t_bin = np.arange(len(M)) * k + k / 2  # bin centres, in lines
        win = np.array([sh[(t_bin >= s) & (t_bin < s + w)].mean(0) if ((t_bin >= s) & (t_bin < s + w)).any()
                        else [np.nan, np.nan] for s in starts])
        ok = np.isfinite(win).all(1)
        for axis, name in [(1, "x"), (0, "y")]:
            col = 0 if name == "x" else 1  # positions are (x, y)
            good = ok.sum() > 3
            out[f"r_{name}_reassigned_{rate}"] = corr(re["pos"][ok, col], win[ok, axis]) if good else np.nan
            for key in ["random_a", "random_b"]:
                # one value per seed
                out[f"r_{name}_{key}_{rate}"] = [corr(P[ok, col], win[ok, axis]) if good else np.nan for P in re["pos_" + key.replace("random", "rand")]]
        out[f"shift_sd_y_{rate}"], out[f"shift_sd_x_{rate}"] = float(sh[:, 0].std()), float(sh[:, 1].std())
        out[f"shift_maxabs_{rate}"] = float(np.abs(sh).max())
        out[f"n_windows_{rate}"] = int(ok.sum())
        if rng is not None:
            for sd, noise, lab in [(0.25, True, "0.25"), (1.0, True, "1.0"), (1.0, False, "clean")]:
                out.update({f"synth_{k}_{lab}_{rate}": v for k, v in synthetic_shift_test(M, rng, sd, noise=noise).items()})
    return out


def corr(a, b) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.std() == 0 or b.std() == 0:
        return np.nan
    return float(np.corrcoef(a, b)[0, 1])


def process(folder: str, xml: dict, X: np.ndarray, seg: dict | None, seeds: list | None = None,
            fine_step: bool = False, reassign: bool = True) -> dict:
    """Every measure of one SLS acquisition: PC1 of all pixels and the AR(2) artifact scan
    (fig3b, methods-pc1-variance), with and without the reference patch; and, when the trajectory
    has a reference segmentation, the pixel classes (the patch excluded from every class), PC1 of
    the pixel groups (fig4cd, methods-pc1-variance), the pairwise ROI correlations before and
    after each neuropil subtraction (fig4f), pixel reassignment after each neuropil strategy
    (fig3de), and, where the trajectory has a reference patch, the comparison of reassigned pixel
    positions with the patch's rigid motion (fig3f; random controls under each of seeds).
    fine_step also runs the global-strategy reassignment with a window step of 1 s. reassign=False
    skips pixel reassignment and Figure 3F (the notebook passes it for surround-0 acquisitions,
    which those claims do not use, to save run time)."""
    lp = xml["line_period"]
    traj = xml["trajectory"]
    out = {"folder": folder, "lines_used": X.shape[0], "pixels": X.shape[1], "line_period": lp}
    if X.shape[0] < 50:
        out["skipped"] = "fewer than 50 lines"
        return out
    Xf = X.astype(np.float32)
    sc, ve = pc1(Xf)
    out["pc1_ve_all"] = ve
    out.update(artifact_scan(sc, lp))
    box = reference_box(traj)
    out["box_px"] = len(box)
    if len(box):
        out["box_shape"] = patch_grid(traj, box)[2]
        keep = np.setdiff1d(np.arange(X.shape[1]), box)
        sc2, ve2 = pc1(Xf[:, keep])
        out["pc1_ve_nobox"] = ve2
        out.update({k + "_nobox": v for k, v in artifact_scan(sc2, lp).items() if k in
                    ("min_corr_global", "min_corr_window", "artifact_global", "artifact_window")})
    if seg is None:
        return out
    kind, cell = classify_pixels(traj, seg["rois"])
    kind[box] = 4  # reference patch: in no class
    cell[box] = -1
    out.update({"n_roi_px": int((kind == 1).sum()), "n_sur_px": int((kind == 2).sum()),
                "n_bg_px": int((kind == 3).sum()), "n_unassigned_px": int((kind == 0).sum()),
                "n_cells_seg": seg["n_cells"]})
    nm = neuropil_measures(Xf, kind, cell, seg["n_cells"])
    ids = nm["roi_ids"]
    out["n_rois_on_traj"] = len(ids)
    out["roi_ids"] = ids
    out["global_ve"] = nm.get("global_ve", np.nan)
    out["roi_raster_ve"] = nm.get("roi_raster_ve", np.nan)
    out["local_ve_mean"] = float(np.mean(list(nm["local_ve"].values()))) if nm["local_ve"] else np.nan
    out["local_ve_all"] = list(nm["local_ve"].values())
    g = nm.get("global_pc1")
    out["r_local_global"] = [corr(nm["local_pc1"][c], g) for c in nm["local_pc1"]] if g is not None else []
    out["r_local_global_ids"] = list(nm["local_pc1"])
    # local neuropil pixels per ROI (surround band 2 to 4 pixels from the ROI), for the same ROIs
    out["local_npx"] = [int(((kind == 2) & (cell == c)).sum()) for c in nm["local_pc1"]]
    out["r_roi_global"] = [corr(nm["roi_pc1"][c], g) for c in nm["roi_pc1"]] if g is not None else []
    out["r_roi_global_ids"] = list(nm["roi_pc1"])
    F = nm["F"]
    out["pairs_raw"] = pair_corr(F)
    if g is not None:
        out["pairs_global_a"] = pair_corr(F - 0.7 * nm["global_np_a"][:, None])
        out["pairs_global_b"] = pair_corr(F - 0.7 * nm["global_np_b"][:, None])
    loc = [i for i, c in enumerate(ids) if c in nm["local_np_a"]]
    if len(loc) >= 2:
        Fl = F[:, loc]
        out["pairs_raw_localset"] = pair_corr(Fl)
        out["pairs_local_a"] = pair_corr(Fl - 0.7 * np.stack([nm["local_np_a"][ids[i]] for i in loc], 1))
        out["pairs_local_b"] = pair_corr(Fl - 0.7 * np.stack([nm["local_np_b"][ids[i]] for i in loc], 1))
    if "roi_weights" in nm:
        out["pairs_weighted"] = pair_corr(F - np.outer(nm["roi_raster_pc1"], nm["roi_weights"]))
    if reassign and (kind == 2).any():
        # neuropil before reassignment, open detail S: global (scale reading a), local, weighted
        strategies = {}
        if g is not None:
            strategies["global"] = {c: 0.7 * nm["global_np_a"] for c in ids}
        strategies["local"] = {c: 0.7 * nm["local_np_a"][c] for c in ids if c in nm["local_np_a"]}
        if "roi_weights" in nm:
            strategies["weighted"] = {c: nm["roi_weights"][i] * nm["roi_raster_pc1"] for i, c in enumerate(ids)}
        with_box = len(box) > 0 and "global" in strategies and seeds is not None
        for name, npo in strategies.items():
            if not npo:
                continue
            fig3f = with_box and name == "global"
            r = reassignment(Xf, kind, cell, ids, npo, lp,
                             traj=traj if fig3f else None,
                             rngs=[np.random.default_rng(s) for s in seeds] if fig3f else None,
                             all_px=np.flatnonzero(kind != 4) if fig3f else None)
            prefix = "reassign_" if name == "global" else f"reassign_{name}_"
            out.update({prefix + k: v for k, v in r.items() if not k.startswith(("pos", "win_"))})
            if fig3f and "pos" in r:
                # second generator of the claim fig3f-reassignment-tracks-y: its seed + 1
                out.update(fig3f_corr(Xf, lp, traj, box, r, rng=np.random.default_rng(seeds[0] + 1)))
        if fine_step and "global" in strategies:
            r = reassignment(Xf, kind, cell, ids, strategies["global"], lp, step_s=1.0)
            out.update({"reassign_fine_" + k: v for k, v in r.items()})
    return out


# ---------------------------------------------------------------- electrophysiology (.abf)

def read_abf(path: str, load_data: bool = True):
    """One .abf file with pyabf. pyabf reads only from a path, so the bytes are put in an
    anonymous in-memory file (memfd, Linux), not on disk."""
    import os
    import pyabf
    b = read_bytes(path)
    fd = os.memfd_create("abf")
    try:
        os.write(fd, b)
        return pyabf.ABF(f"/proc/self/fd/{fd}", loadData=load_data)
    finally:
        os.close(fd)
