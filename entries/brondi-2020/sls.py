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

def read_mat(path: str) -> dict | None:
    """The reference segmentation of one SLS trajectory (.mat, MATLAB 5 or 7.3).

    Fields used: numero_neuronas (cells), numero_puntos (ROI pixels per cell), rois_inside
    (ROI pixel coordinates, row then column, 1-based; checked against the A masks in the
    notebook), reference_image, scanlinePeriod. Returns None for a file with no segmentation."""
    b = read_bytes(path)
    if b[:19] == b"MATLAB 7.3 MAT-file":
        with h5py.File(io.BytesIO(b), "r") as h:
            d = h["data"]
            if "numero_neuronas" not in d:
                return None
            n = int(np.ravel(d["numero_neuronas"][()])[0])
            npts = np.ravel(d["numero_puntos"][()]).astype(int)
            ri = d["rois_inside"][()]  # h5py: (max pts, 2, cells)
            rois = [ri[:npts[c], :, c].astype(int) for c in range(n)]
            ref = np.asarray(d["reference_image"][()]).T
            out = {"n_cells": n, "n_pixels": npts, "rois": rois, "reference_image": ref,
                   "line_period": float(np.ravel(d["scanlinePeriod"][()])[0]) if "scanlinePeriod" in d else np.nan,
                   "has_movie": "movie_doc" in d, "format": "7.3"}
            if "A" in d:
                out["A_counts"] = (np.asarray(d["A"][()]) > 0).sum(1) if d["A"].shape[0] == n else (np.asarray(d["A"][()]) > 0).sum(0)
            return out
    m = sio.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)
    if "data" not in m or not hasattr(m["data"], "numero_neuronas"):
        return None
    d = m["data"]
    n = int(d.numero_neuronas)
    npts = np.atleast_1d(d.numero_puntos).astype(int)
    ri = np.asarray(d.rois_inside)
    if ri.ndim == 2:
        ri = ri[None]
    rois = [ri[c, :, :npts[c]].T.astype(int) for c in range(n)]
    A = np.asarray(d.A)
    return {"n_cells": n, "n_pixels": npts, "rois": rois, "reference_image": np.asarray(d.reference_image, float),
            "line_period": float(d.scanlinePeriod), "has_movie": False, "format": "5",
            "A_counts": (A > 0).sum(0) if A.ndim == 2 else None}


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
    return {"window": w, "min_corr_global": float(np.nanmin(ca)), "min_corr_window": float(np.nanmin(cb)),
            "artifact_global": bool(np.nanmin(ca) < thr), "artifact_window": bool(np.nanmin(cb) < thr),
            "first_global_s": float(np.argmax(ca < thr) * line_period) if np.nanmin(ca) < thr else np.nan}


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


def reassignment(Xf: np.ndarray, kind: np.ndarray, cell: np.ndarray, ids: list, gnp: np.ndarray | None,
                 line_period: float, step_s: float = 5.0) -> dict:
    """Pixel reassignment (Methods, Motion correction, last paragraph): "If N pixels were originally
    identified ... we searched for the N pixels with highest SNR within the ROI + surround region
    in a sliding window of 10 s ... and we considered only these reassigned pixels". Done after
    the global neuropil subtraction (0.7 times the global PC1, reading a). Deviation: the window
    is moved by step_s seconds, not one frame, for run time. Per ROI: (a) distinct pixels outside
    the original ROI that are ever among the N best, (b) the mean over windows of such pixels; and
    the signal SNR of the ROI trace before and after (after: at each line, the mean of the pixels
    chosen in the window whose centre is nearest)."""
    w = int(round(10.0 / line_period))
    step = max(int(round(step_s / line_period)), 1)
    T = Xf.shape[0]
    if T < w + step:
        return {}
    res = {"count_a": [], "count_b": [], "snr_before": [], "snr_after": []}
    for c in ids:
        roi = np.flatnonzero((kind == 1) & (cell == c))
        sur = np.flatnonzero((kind == 2) & (cell == c))
        if len(sur) == 0 or len(roi) == 0:
            continue
        pool = np.r_[roi, sur]
        Y = Xf[:, pool].astype(np.float32)
        if gnp is not None:
            Y = Y - 0.7 * gnp[:, None].astype(np.float32)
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
    return res


def corr(a, b) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.std() == 0 or b.std() == 0:
        return np.nan
    return float(np.corrcoef(a, b)[0, 1])


def process(folder: str, xml: dict, X: np.ndarray, seg: dict | None) -> dict:
    """Every measure of one SLS acquisition: PC1 of all pixels and the AR(2) artifact scan
    (fig3b, methods-pc1-variance), and, when the trajectory has a reference segmentation, the
    pixel classes, PC1 of the pixel groups (fig4cd, methods-pc1-variance) and the pairwise ROI
    correlations before and after each neuropil subtraction (fig4f)."""
    lp = xml["line_period"]
    out = {"folder": folder, "lines_used": X.shape[0], "pixels": X.shape[1], "line_period": lp}
    if X.shape[0] < 50:
        out["skipped"] = "fewer than 50 lines"
        return out
    Xf = X.astype(np.float32)
    sc, ve = pc1(Xf)
    out["pc1_ve_all"] = ve
    out.update(artifact_scan(sc, lp))
    if seg is None:
        return out
    kind, cell = classify_pixels(xml["trajectory"], seg["rois"])
    out.update({"n_roi_px": int((kind == 1).sum()), "n_sur_px": int((kind == 2).sum()),
                "n_bg_px": int((kind == 3).sum()), "n_unassigned_px": int((kind == 0).sum()),
                "n_cells_seg": seg["n_cells"]})
    nm = neuropil_measures(Xf, kind, cell, seg["n_cells"])
    ids = nm["roi_ids"]
    out["n_rois_on_traj"] = len(ids)
    out["global_ve"] = nm.get("global_ve", np.nan)
    out["roi_raster_ve"] = nm.get("roi_raster_ve", np.nan)
    out["local_ve_mean"] = float(np.mean(list(nm["local_ve"].values()))) if nm["local_ve"] else np.nan
    out["local_ve_all"] = list(nm["local_ve"].values())
    g = nm.get("global_pc1")
    out["r_local_global"] = [corr(nm["local_pc1"][c], g) for c in nm["local_pc1"]] if g is not None else []
    out["r_roi_global"] = [corr(nm["roi_pc1"][c], g) for c in nm["roi_pc1"]] if g is not None else []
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
    if (kind == 2).any():
        out.update({"reassign_" + k: v for k, v in
                    reassignment(Xf, kind, cell, ids, nm.get("global_np_a"), lp).items()})
    if "roi_weights" in nm:
        out["pairs_weighted"] = pair_corr(F - np.outer(nm["roi_raster_pc1"], nm["roi_weights"]))
    return out
