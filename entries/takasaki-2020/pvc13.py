"""Loading and measures for CRCNS pvc-13 (Takasaki, Tsyboulski and Waters 2020), the data of
Takasaki, Abbasi-Asl and Waters (2020), eNeuro 7(1):ENEURO.0255-19.2019.

Dataset: crcns:pvc-13/unversioned (doi:10.6080/K0NK3C7J). CRCNS data sets are not versioned; the
MD5 sums of the files read, from the data set's checksums.md5, are in MD5 below.

The data set holds three tar.gz archives, one per experiment, each with one TIFF movie per image
plane and excitation (``z350_2p.tif``, ``z350_3p.tif``). They are streamed from the public S3
bucket ``crcnsarchive`` and decompressed as they arrive; at most two movies are held in memory at a time.

Where parameters come from:

- Suite2p "with default settings except for maxregshift which was set to 0.2" (Methods, Image
  analysis, paragraph 3). The search window this gives is kept (see suite2p_settings). The Suite2p version is not given (claims file, header item 3); the
  current release, 1.1.0, is used, with its defaults. Spike deconvolution is switched off, as no
  claim uses it (it cannot change a result). The built-in cell classifier is run so that reading
  (b) of the ROI claims ("those Suite2p classifies as cells") can be shown; it does not change the
  ROIs. The torch device is the CPU (a standard choice; the runner has no GPU).
- Neuropil subtraction with r = 1 (Methods, Image analysis, paragraph 3).
- "traces were extracted from two-photon and three-photon movies using regions of interest
  segmented from three-photon movies" (Methods, Image analysis, paragraph 4).
- Two registrations of the two-photon movie (claims file, header item 4): (a) its own Suite2p
  registration, (b) the three-photon movie's rigid and nonrigid shifts applied to the raw
  two-photon movie. The lines of a pair were acquired alternately (Results, paragraph 2), so the
  two movies share their geometry. Under (a) the two-photon reference image is chosen by Suite2p
  independently of the three-photon one, so the registered images can differ by a constant
  offset. The offset is measured by phase correlation of the two registered mean images and the
  three-photon masks are moved by it (an assumption of this attempt: the paper does not say how
  its masks were carried from one movie to the other, and without it a constant offset would
  misplace every mask).
- Dark current: the files hold no frames without illumination, so no dark current can be
  measured; the stored values are used as they are (see the notebook's data check).
- "each movie was normalized to the same mean brightness" (Methods, Image analysis, paragraph 1):
  every measure used here (contrast, contrast ratio, motion, Suite2p detection, Pearson
  correlation) is unchanged by scaling a movie, so the normalization is not applied (a choice that
  cannot change a result).
"""

import io
import os
import shutil
import tarfile
import tempfile
import time

import numpy as np

BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-13/live"
EXPERIMENTS = ["expt180830", "expt180831", "expt181003"]
# MD5 sums from the data set's checksums.md5, for the files read
MD5 = {
    "expt180830": "fa79181067604e8f46fdf2118d633e06",
    "expt180831": "3e675eff1b89ef2207b622fafd20e2e6",
    "expt181003": "8d071338d273de9036851b1249a8bb6a",
}
FOV_UM = 400.0  # field of view width, data description ("Field of view is 400 x 200 um")


def list_archive():
    """Keys and sizes under pvc-13/ in the bucket."""
    import re
    import urllib.request

    url = "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=pvc-13/"
    s = urllib.request.urlopen(url).read().decode()
    return re.findall(r"<Key>(.*?)</Key>.*?<Size>(\d+)</Size>", s)


def read_text(path):
    import urllib.request

    return urllib.request.urlopen(f"{BUCKET}/{path}").read().decode()


def iter_movies(expt):
    """Stream one experiment's archive; yield (member name, depth in um, '2p' or '3p', movie,
    the TIFF tags of its first page).

    The movie is an int16 array (frames, lines, pixels) held in memory until the next one."""
    import fsspec
    import tifffile

    url = f"{BUCKET}/data/{expt}.tar.gz"
    with fsspec.open(url, block_size=2**24) as f:
        with tarfile.open(fileobj=f, mode="r|gz") as tf:
            for m in tf:
                if not m.isfile():
                    continue
                base = os.path.basename(m.name)
                depth = int(base.split("_")[0][1:])
                mod = base.split("_")[1].split(".")[0]
                b = tf.extractfile(m).read()
                with tifffile.TiffFile(io.BytesIO(b)) as tif:
                    arr = tif.asarray()
                    tags = {t.name: str(t.value)[:200] for t in tif.pages[0].tags.values()}
                del b
                yield m.name, depth, mod, arr, tags


def iter_movies_prefetch(expt):
    """iter_movies, with the next movie decompressed in a thread while the current one is
    analysed (at most two movies in memory)."""
    import queue
    import threading

    q = queue.Queue(maxsize=1)

    def work():
        try:
            for item in iter_movies(expt):
                q.put(item)
        except BaseException as e:  # passed to the consumer
            q.put(e)
        q.put(None)

    threading.Thread(target=work, daemon=True).start()
    while True:
        item = q.get()
        if item is None:
            return
        if isinstance(item, BaseException):
            raise item
        yield item


def suite2p_settings():
    import suite2p

    s = suite2p.default_settings()
    s["torch_device"] = "cpu"
    # Methods, Image analysis, paragraph 3: maxregshift 0.2 "to permit less than or equal to ~70-um
    # motion correction in each transverse axis". The Suite2p of 2019 set the rigid search window
    # to maxregshift x the longer image side (0.2 x 512 = 102 pixels, about 70 um at 0.68 um per
    # pixel); Suite2p 1.1.0 uses the shorter side, so 0.4 here gives the same window (0.4 x 256 =
    # 102 pixels; 96 pixels for the 480 x 240 movies, as 0.2 x 480).
    s["registration"]["maxregshift"] = 0.4
    s["run"]["do_deconvolution"] = False  # not used by any claim
    s["run"]["do_regmetrics"] = False  # registration PCs, not used by any claim
    s["classification"]["use_builtin_classifier"] = True  # for the "classified as cell" reading
    return s


def run_suite2p(arr, workdir):
    """Run Suite2p on one movie; return its outputs and the path of its registered binary."""
    import suite2p
    import tifffile

    os.makedirs(f"{workdir}/in", exist_ok=True)
    tifffile.imwrite(f"{workdir}/in/m.tif", arr)
    db = suite2p.default_db()
    db["data_path"] = [f"{workdir}/in"]
    db["save_path0"] = workdir
    d = f"{workdir}/suite2p/plane0/"
    try:
        suite2p.run_s2p(db=db, settings=suite2p_settings())
    except ValueError as e:
        # Suite2p stops when detection finds no ROI; registration is saved before it
        if "no ROIs were found" not in str(e):
            raise
        reg = np.load(d + "reg_outputs.npy", allow_pickle=True).item()
        n, Ly, Lx = arr.shape
        os.remove(f"{workdir}/in/m.tif")
        return {"stat": [], "iscell": np.zeros((0, 2)), "F": np.zeros((0, n), np.float32),
                "Fneu": np.zeros((0, n), np.float32), "yoff": np.asarray(reg["yoff"]),
                "xoff": np.asarray(reg["xoff"]), "yoff1": np.asarray(reg["yoff1"]),
                "xoff1": np.asarray(reg["xoff1"]), "meanImg": np.asarray(reg["meanImg"], np.float64),
                "Ly": Ly, "Lx": Lx, "nframes": n, "reg_file": d + "data.bin", "no_rois": True}
    os.remove(f"{workdir}/in/m.tif")
    ops = np.load(d + "ops.npy", allow_pickle=True).item()
    out = {
        "stat": list(np.load(d + "stat.npy", allow_pickle=True)),
        "iscell": np.load(d + "iscell.npy"),
        "F": np.load(d + "F.npy"),
        "Fneu": np.load(d + "Fneu.npy"),
        "yoff": np.asarray(ops["yoff"]),
        "xoff": np.asarray(ops["xoff"]),
        "yoff1": np.asarray(ops["yoff1"]),
        "xoff1": np.asarray(ops["xoff1"]),
        "meanImg": np.asarray(ops["meanImg"], dtype=np.float64),
        "Ly": ops["Ly"],
        "Lx": ops["Lx"],
        "nframes": ops["nframes"],
        "reg_file": d + "data.bin",
        "no_rois": False,
    }
    return out


def masks_from_stat(stat, Ly, Lx, dy=0, dx=0):
    """Suite2p cell and neuropil masks for ROIs moved by (dy, dx) pixels. Pixels moved off the
    image are dropped, and an ROI with none left is dropped; the indices of the ROIs kept are
    returned with the masks."""
    from suite2p.extraction import masks

    moved, kept = [], []
    for i, s in enumerate(stat):
        y = np.asarray(s["ypix"]) + dy
        x = np.asarray(s["xpix"]) + dx
        ok = (y >= 0) & (y < Ly) & (x >= 0) & (x < Lx)
        t = dict(s)
        for k, v in s.items():  # per-pixel fields (lam, overlap, soma_crop) follow the pixels kept
            if isinstance(v, np.ndarray) and v.ndim == 1 and len(v) == len(y):
                t[k] = v[ok]
        t["ypix"], t["xpix"] = y[ok], x[ok]
        t["npix"] = int(ok.sum())
        if ok.any():
            t["med"] = [float(np.median(t["ypix"])), float(np.median(t["xpix"]))]
            moved.append(t)
            kept.append(i)
    if not moved:
        return [], [], np.array([], int)
    st = suite2p_settings()["extraction"]
    cm, nm = masks.create_masks(moved, Ly, Lx, lam_percentile=st["lam_percentile"],
                                allow_overlap=st["allow_overlap"], neuropil_extract=True,
                                inner_neuropil_radius=st["inner_neuropil_radius"],
                                min_neuropil_pixels=st["min_neuropil_pixels"],
                                circular_neuropil=st["circular_neuropil"])
    return cm, nm, np.array(kept, int)


def extract(movie, masks, n):
    """F and Fneu of n ROIs from a (frames, Ly, Lx) array or memmap, given masks_from_stat's
    output; an ROI that was dropped gets NaN traces."""
    import torch
    from suite2p.extraction.extract import extract_traces

    cm, nm, kept = masks
    F = np.full((n, movie.shape[0]), np.nan, np.float32)
    N = np.full((n, movie.shape[0]), np.nan, np.float32)
    if len(kept):
        f, fn = extract_traces(movie, cm, nm, batch_size=500, device=torch.device("cpu"))
        F[kept], N[kept] = f, fn
    return F, N


def phase_offset(a, b):
    """Integer (dy, dx) by which image b must be moved to match image a (phase correlation)."""
    fa = np.fft.fft2(a - a.mean())
    fb = np.fft.fft2(b - b.mean())
    r = fa * np.conj(fb)
    r /= np.abs(r) + 1e-12
    c = np.real(np.fft.ifft2(r))
    iy, ix = np.unravel_index(np.argmax(c), c.shape)
    Ly, Lx = a.shape
    dy = iy if iy <= Ly // 2 else iy - Ly
    dx = ix if ix <= Lx // 2 else ix - Lx
    return int(dy), int(dx), float(c.max())


def shift_with(raw, ref):
    """Apply the rigid and nonrigid Suite2p shifts of movie `ref` to the raw movie `raw`."""
    import torch
    from suite2p.registration import nonrigid, register

    Ly, Lx = raw.shape[1:]
    bs = suite2p_settings()["registration"]["block_size"]
    blocks = nonrigid.make_blocks(Ly, Lx, block_size=bs)
    out = np.empty(raw.shape, dtype=np.float32)
    for i in range(0, len(raw), 200):
        sl = slice(i, i + 200)
        fr = torch.from_numpy(raw[sl].astype(np.float32))
        out[sl] = register.shift_frames(fr, ref["yoff"][sl].astype(int), ref["xoff"][sl].astype(int),
                                        ref["yoff1"][sl], ref["xoff1"][sl], blocks=blocks,
                                        device=torch.device("cpu"))
    return out


def summarize(out, raw):
    """The small part of a Suite2p run that the claims use."""
    keep = {k: out[k] for k in ["stat", "iscell", "F", "Fneu", "yoff", "xoff", "meanImg", "Ly", "Lx",
                                "nframes", "no_rois"]}
    keep["rawMean"] = raw.mean(0, dtype=np.float64)
    keep["rawMin"] = int(raw.min())
    keep["frameMean"] = raw.reshape(len(raw), -1).mean(1)
    # ROI masks, for matching
    keep["stat"] = [{k: s[k] for k in ["ypix", "xpix", "lam", "med", "npix"]} for s in out["stat"]]
    return keep


def process_experiment(expt, log=print):
    """Run Suite2p on every movie of an experiment and extract two-photon traces with the
    three-photon ROIs, under both registrations. Returns {depth: {'2p': ..., '3p': ..., 'pair': ...}}."""
    tmp = tempfile.mkdtemp(prefix=f"pvc13_{expt}_")
    res = {}
    pending = {}  # depth -> (modality, suite2p output, raw movie memmap path)
    t0 = time.time()
    try:
        for name, depth, mod, arr, tags in iter_movies_prefetch(expt):
            wd = f"{tmp}/{depth}_{mod}"
            out = run_suite2p(arr, wd)
            res.setdefault(depth, {})[mod] = summarize(out, arr)
            res[depth][mod]["member"] = name
            res[depth][mod]["tags"] = tags
            rawp = f"{wd}/raw.npy"
            np.save(rawp, arr)
            del arr
            log(f"{name}: {out['nframes']} frames, {len(out['stat'])} ROIs, {time.time() - t0:.0f} s")
            if depth in pending:
                omod, oout, oraw = pending.pop(depth)
                p2, p3 = (out, oout) if mod == "2p" else (oout, out)
                raw2p = np.load(rawp if mod == "2p" else oraw, mmap_mode="r")
                res[depth]["pair"] = pair_traces(p2, p3, raw2p)
                del raw2p
                shutil.rmtree(f"{tmp}/{depth}_2p", ignore_errors=True)
                shutil.rmtree(f"{tmp}/{depth}_3p", ignore_errors=True)
            else:
                pending[depth] = (mod, out, rawp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return res


def pair_traces(p2, p3, raw2p):
    """Two-photon traces from the three-photon ROIs: (a) on the two-photon movie's own
    registration, masks moved by the offset between the registered mean images; (b) on the raw
    two-photon movie shifted with the three-photon shifts."""
    Ly, Lx, n = p3["Ly"], p3["Lx"], p3["nframes"]
    dy, dx, peak = phase_offset(p2["meanImg"], p3["meanImg"])
    reg2 = np.memmap(p2["reg_file"], dtype="int16", mode="r", shape=(p2["nframes"], Ly, Lx))
    n3 = len(p3["stat"])
    Fa, Na = extract(reg2, masks_from_stat(p3["stat"], Ly, Lx, dy, dx), n3)
    del reg2
    shifted = shift_with(np.asarray(raw2p), p3)
    Fb, Nb = extract(shifted, masks_from_stat(p3["stat"], Ly, Lx), n3)
    meanb = shifted.mean(0, dtype=np.float64)
    del shifted
    return {"offset": (dy, dx), "offset_peak": peak, "dropped_a": int(np.isnan(Fa[:, 0]).sum()), "F2a": Fa, "N2a": Na, "F2b": Fb, "N2b": Nb,
            "meanImg2b": meanb}


# ---------- measures ----------

def motion_sd(yoff, xoff, reading):
    """SD of Suite2p's rigid motion correction, in pixels. Claim fig3c-superficial-motion:
    (a) SD over frames of the per-frame mean of the x and y corrections; (b) mean of the SDs of the
    x and of the y corrections."""
    yoff = np.asarray(yoff, float)
    xoff = np.asarray(xoff, float)
    if reading == "a":
        return float(np.std((yoff + xoff) / 2))
    return float((np.std(yoff) + np.std(xoff)) / 2)


def block_contrast(img, reading):
    """Contrast of Methods, Image analysis, paragraph 2: per block 1 - min/max, mean over blocks.
    Blocks (claim fig3b-two-photon-contrast-decline): (a) 22 or (b) 23 pixels square, remainders
    dropped; (c) 22.5 pixels, by doubling the image (nearest neighbour) and using 45-pixel blocks."""
    img = np.asarray(img, float)
    if reading == "c":
        img = np.repeat(np.repeat(img, 2, 0), 2, 1)
        b = 45
    else:
        b = {"a": 22, "b": 23}[reading]
    ny, nx = img.shape[0] // b, img.shape[1] // b
    blk = img[: ny * b, : nx * b].reshape(ny, b, nx, b)
    mn = blk.min(axis=(1, 3))
    mx = blk.max(axis=(1, 3))
    return float(np.mean(1 - mn / mx))


def gamma_blocks(img, partial):
    """gamma = (mean - min) / mean per 32 x 32 subregion (Methods, Proportion of fluorescence
    originating from the focal plane). partial: keep the partial subregions at the edges."""
    img = np.asarray(img, float)
    Ly, Lx = img.shape
    g = []
    for y in range(0, Ly, 32):
        for x in range(0, Lx, 32):
            blk = img[y:y + 32, x:x + 32]
            if not partial and blk.shape != (32, 32):
                continue
            g.append((blk.mean() - blk.min()) / blk.mean())
    return np.array(g)


def ecr(img2, img3, partial=False):
    """Empirical contrast ratio: mean over subregions of gamma_2p / gamma_3p."""
    return float(np.mean(gamma_blocks(img2, partial) / gamma_blocks(img3, partial)))


def roi_sets(stat, dy=0, dx=0):
    return [set(zip((np.asarray(s["ypix"]) + dy).tolist(), (np.asarray(s["xpix"]) + dx).tolist()))
            for s in stat]


def match_flags(stat3, stat2, dy, dx, keep2=None, reading="iou"):
    """For each three-photon ROI, whether a two-photon ROI (iou) overlaps it with intersection over
    union >= 0.5 or (centroid) has its median pixel inside the three-photon mask (claim
    fig3e-superficial-roi-match). Two-photon ROIs are moved by (dy, dx) into the three-photon
    frame; keep2 selects the two-photon ROIs that count."""
    i2 = np.arange(len(stat2)) if keep2 is None else np.flatnonzero(keep2)
    s3 = roi_sets(stat3)
    s2 = roi_sets([stat2[i] for i in i2], dy, dx)
    c2 = [(int(round(np.median(np.asarray(stat2[i]["ypix"]) + dy))),
           int(round(np.median(np.asarray(stat2[i]["xpix"]) + dx)))) for i in i2]
    flags = np.zeros(len(s3), bool)
    for k, a in enumerate(s3):
        for b, c in zip(s2, c2):
            if reading == "iou":
                inter = len(a & b)
                if inter and inter / len(a | b) >= 0.5:
                    flags[k] = True
                    break
            elif c in a:
                flags[k] = True
                break
    return flags


def trace_corr(F3, N3, F2, N2):
    """Pearson r per ROI between neuropil-subtracted (r = 1) three- and two-photon traces."""
    from scipy.stats import pearsonr

    a = F3 - N3
    b = F2 - N2
    r = np.full(len(a), np.nan)
    for i in range(len(a)):
        if np.std(a[i]) > 0 and np.std(b[i]) > 0:
            r[i] = pearsonr(a[i], b[i])[0]
    return r


def px_um(Lx, Ly, reading):
    """Pixel size in um (claims file, header item 2): 'desc', the data description's 400 um field
    of view over the image width; 'maxreg', the paper's maxregshift 0.2 allowing about 70 um
    (Methods, Image analysis, paragraph 3), i.e. 70 / (0.2 x the longer side)."""
    if reading == "desc":
        return FOV_UM / Lx
    return 70.0 / (0.2 * max(Lx, Ly))


def movie_table(R):
    """One row per movie: ROI counts, motion SD (pixels and um), contrast under each reading."""
    import pandas as pd

    rows = []
    for expt, planes in R.items():
        for depth, d in sorted(planes.items()):
            for mod in ["2p", "3p"]:
                q = d[mod]
                row = {"expt": expt, "depth": depth, "mod": mod, "frames": q["nframes"],
                       "Ly": q["Ly"], "Lx": q["Lx"], "rois_all": len(q["stat"]),
                       "rois_cell": int(q["iscell"][:, 0].sum())}
                for r in "ab":
                    sd = motion_sd(q["yoff"], q["xoff"], r)
                    row[f"sd_{r}_px"] = sd
                    for pr in ["desc", "maxreg"]:
                        row[f"sd_{r}_{pr}"] = sd * px_um(q["Lx"], q["Ly"], pr)
                for proj, img in [("raw", q["rawMean"]), ("reg", q["meanImg"])]:
                    for b in "abc":
                        row[f"contrast_{b}_{proj}"] = block_contrast(img, b)
                rows.append(row)
    return pd.DataFrame(rows)


def pair_table(R):
    """One row per image plane: ECR, ROI match and 2p-3p trace correlation under each reading."""
    import pandas as pd

    rows = []
    roi_rows = []
    for expt, planes in R.items():
        for depth, d in sorted(planes.items()):
            p2, p3, pr = d["2p"], d["3p"], d["pair"]
            row = {"expt": expt, "depth": depth, "offset_dy": pr["offset"][0],
                   "offset_dx": pr["offset"][1], "offset_peak": pr["offset_peak"]}
            for part in [False, True]:
                tag = "partial" if part else "drop"
                row[f"ecr_own_{tag}"] = ecr(p2["meanImg"], p3["meanImg"], part)
                row[f"ecr_3pgrid_{tag}"] = ecr(pr["meanImg2b"], p3["meanImg"], part)
            flags = {}
            for rd in ["iou", "centroid"]:
                for sel in ["all", "cell"]:
                    k3 = np.ones(len(p3["stat"]), bool) if sel == "all" else p3["iscell"][:, 0] > 0
                    k2 = None if sel == "all" else p2["iscell"][:, 0] > 0
                    f = match_flags(p3["stat"], p2["stat"], -pr["offset"][0], -pr["offset"][1], k2, rd)
                    flags[(rd, sel)] = f
                    row[f"match_{rd}_{sel}"] = 100.0 * f[k3].mean() if k3.any() else np.nan
            for reg in "ab":
                r = trace_corr(p3["F"], p3["Fneu"], pr[f"F2{reg}"], pr[f"N2{reg}"])
                for i, v in enumerate(r):
                    roi_rows.append({"expt": expt, "depth": depth, "roi": i, "reg": reg, "r": v,
                                     "cell": bool(p3["iscell"][i, 0] > 0),
                                     "matched_iou": bool(flags[("iou", "all")][i]),
                                     "matched_centroid": bool(flags[("centroid", "all")][i])})
            rows.append(row)
    return pd.DataFrame(rows), pd.DataFrame(roi_rows)
