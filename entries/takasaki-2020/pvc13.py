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
  ROIs. The torch device is the CPU (a standard choice; the runner has no GPU), with one thread per
  CPU (torch's default is one per physical core; on one movie both gave identical shifts, mean image
  and traces).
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
- Dark current, "the mean of several images acquired with no laser illumination, was measured
  in each movie and subtracted" (Methods, Image analysis, paragraph 1). Three movie pairs hold
  such frames (blank_frames): expt180831 at 500 um (the first 96 frames) and expt181003 at 450 and
  600 um (the last 6 to 29). Their dark level is measured as the paper says (dark_levels). The other
  movies hold none, so their dark level is an assumption: the level measured in another movie of
  the same experiment (the same detector and digitizer on the same day; the 2p and 3p levels of a
  pair agree to 0.1 units), and for expt180830, which has no blank frame, each of the two levels
  measured in the other experiments, as two readings. The stored values without subtraction are
  shown as a variant.
- Frames without illumination are not part of the image: every movie pair is cut to the longest
  run of frames illuminated in both movies (keep_frames) before Suite2p. The full three-photon
  movies of the three pairs with blank frames are also run, with the two-photon traces under
  registration (b), to show what the blank frames do.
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


def frame_stats(arr):
    """Mean and spatial SD of every frame (float32, in chunks to keep memory low)."""
    m = np.empty(len(arr))
    sd = np.empty(len(arr))
    for i in range(0, len(arr), 200):
        f = arr[i:i + 200].reshape(min(200, len(arr) - i), -1).astype(np.float32)
        m[i:i + 200] = f.mean(1)
        sd[i:i + 200] = f.std(1)
    return m, sd


def blank_frames(frame_sd):
    """Frames acquired with no laser illumination: spatial SD below a third of the movie's median
    frame SD. Such frames hold only detector noise (SD 7 to 11 units against 37 to 84 for imaged
    frames; notebook, finding-blank-frames), so the threshold is not critical."""
    frame_sd = np.asarray(frame_sd)
    return frame_sd < np.median(frame_sd) / 3


def keep_frames(blank):
    """Boolean mask of the longest run of frames that are not blank."""
    blank = np.asarray(blank, bool)
    best, start, run = (0, 0), None, 0
    for i, b in enumerate(np.append(blank, True)):
        if not b and start is None:
            start = i
        if b and start is not None:
            if i - start > best[1] - best[0]:
                best = (start, i)
            start = None
    keep = np.zeros(len(blank), bool)
    keep[best[0]:best[1]] = True
    return keep


def stream_to_disk(expt, tmp):
    """Stream an experiment's movies in a thread that writes each to tmp/<depth>_<mod>/raw.npy, with
    its frame statistics, blank frames and dark level, so that decompression goes on while Suite2p
    runs; yields (member, depth, mod, path, info). Only one movie is in memory in the thread."""
    import queue
    import threading

    q = queue.Queue()
    stop = threading.Event()

    def work():
        try:
            for name, depth, mod, arr, tags in iter_movies(expt):
                if stop.is_set():
                    return
                wd = f"{tmp}/{depth}_{mod}"
                os.makedirs(wd, exist_ok=True)
                fm, fsd = frame_stats(arr)
                bl = blank_frames(fsd)
                info = {"member": name, "tags": tags, "frameMean": fm, "frameSD": fsd, "blank": bl,
                        "dark": float(np.median(fm[bl])) if bl.any() else None, "frames_stored": len(arr)}
                np.save(f"{wd}/raw.npy", arr)
                del arr
                q.put((name, depth, mod, f"{wd}/raw.npy", info))
        except BaseException as e:  # passed to the consumer
            q.put(e)
        q.put(None)

    threading.Thread(target=work, daemon=True).start()  # starts at once, before the first item is asked for

    def items():
        try:
            while True:
                item = q.get()
                if item is None:
                    return
                if isinstance(item, BaseException):
                    raise item
                yield item
        finally:
            stop.set()

    return items()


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
    import torch

    torch.set_num_threads(os.cpu_count())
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


def phase_offset(a, b, center=None, radius=None):
    """Integer (dy, dx) by which image b must be moved to match image a (phase correlation); with
    center and radius, the peak is sought only within radius pixels of center (dy, dx)."""
    fa = np.fft.fft2(a - a.mean())
    fb = np.fft.fft2(b - b.mean())
    r = fa * np.conj(fb)
    r /= np.abs(r) + 1e-12
    c = np.real(np.fft.ifft2(r))
    Ly, Lx = a.shape
    if center is not None:
        yy = (np.arange(Ly) + Ly // 2) % Ly - Ly // 2  # signed shift of each row index
        xx = (np.arange(Lx) + Lx // 2) % Lx - Lx // 2
        ok = (np.abs(yy[:, None] - center[0]) <= radius) & (np.abs(xx[None, :] - center[1]) <= radius)
        c = np.where(ok, c, -np.inf)
    iy, ix = np.unravel_index(np.argmax(c), c.shape)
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
    """The small part of a Suite2p run that the claims use; raw is the movie Suite2p was given."""
    keep = {k: out[k] for k in ["stat", "iscell", "F", "Fneu", "yoff", "xoff", "meanImg", "Ly", "Lx",
                                "nframes", "no_rois"]}
    keep["rawMean"] = raw.mean(0, dtype=np.float64)
    keep["rawMin"] = int(raw.min())
    # ROI masks, for matching
    keep["stat"] = [{k: s[k] for k in ["ypix", "xpix", "lam", "med", "npix"]} for s in out["stat"]]
    return keep


def process_all(experiments, log=print):
    """process_experiment for each experiment in turn; the next experiment's archive is streamed
    while the current one is processed. Returns {expt: result}."""
    tmps = {e: tempfile.mkdtemp(prefix=f"pvc13_{e}_") for e in experiments}
    res = {}
    try:
        nxt = stream_to_disk(experiments[0], tmps[experiments[0]])
        for i, e in enumerate(experiments):
            cur = nxt
            if i + 1 < len(experiments):
                nxt = stream_to_disk(experiments[i + 1], tmps[experiments[i + 1]])
            res[e] = process_experiment(e, log, stream=cur, tmp=tmps[e])
    finally:
        for t in tmps.values():
            shutil.rmtree(t, ignore_errors=True)
    return res


def process_experiment(expt, log=print, stream=None, tmp=None):
    """Run Suite2p on every movie of an experiment and extract two-photon traces with the
    three-photon ROIs, under both registrations. The two movies of a plane are cut to the frames
    illuminated in both (keep_frames) once both have arrived. Returns {depth: {'2p': ..., '3p': ...,
    'pair': ...}}, with 'full' holding, for a pair with blank frames, the uncut three-photon movie
    and the two-photon traces under registration (b)."""
    tmp = tmp or tempfile.mkdtemp(prefix=f"pvc13_{expt}_")
    stream = stream or stream_to_disk(expt, tmp)
    res = {}
    pending = {}  # depth -> (modality, raw movie path, frame information)
    t0 = time.time()
    try:
        for name, depth, mod, rawp, info in stream:
            if depth not in pending:
                pending[depth] = (mod, rawp, info)
                continue
            omod, oraw, oinfo = pending.pop(depth)
            infos, paths = {mod: info, omod: oinfo}, {mod: rawp, omod: oraw}
            keep = keep_frames(infos["2p"]["blank"] | infos["3p"]["blank"])
            cut = not keep.all()
            res[depth] = {}
            outs = {}
            for m in ["2p", "3p"]:
                raw = np.load(paths[m], mmap_mode="r")
                movie = np.asarray(raw[keep])
                outs[m] = run_suite2p(movie, f"{tmp}/{depth}_{m}/s2p")
                res[depth][m] = {**summarize(outs[m], movie), **infos[m], "kept": keep}
                del movie, raw
                log(f"{infos[m]['member']}: {keep.sum()} of {len(keep)} frames, {len(outs[m]['stat'])} ROIs, "
                    f"{time.time() - t0:.0f} s")
            raw2p = np.asarray(np.load(paths["2p"], mmap_mode="r")[keep])
            res[depth]["pair"] = pair_traces(outs["2p"], outs["3p"], raw2p)
            del raw2p
            if cut:
                # the uncut three-photon movie, to show what the blank frames do
                movie = np.load(paths["3p"])
                o3 = run_suite2p(movie, f"{tmp}/{depth}_3p/full")
                full = {"3p": summarize(o3, movie)}
                del movie
                shifted = shift_with(np.load(paths["2p"]), o3)
                Fb, Nb = extract(shifted, masks_from_stat(o3["stat"], o3["Ly"], o3["Lx"]), len(o3["stat"]))
                del shifted
                full["pair"] = {"F2b": Fb, "N2b": Nb}
                res[depth]["full"] = full
                log(f"{expt} {depth} um, uncut movies: {len(full['3p']['stat'])} 3p ROIs, {time.time() - t0:.0f} s")
            shutil.rmtree(f"{tmp}/{depth}_2p", ignore_errors=True)
            shutil.rmtree(f"{tmp}/{depth}_3p", ignore_errors=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return res


def pair_traces(p2, p3, raw2p):
    """Two-photon traces from the three-photon ROIs: (a) on the two-photon movie's own
    registration, masks moved by the offset between the two registrations (see below); (b) on the raw
    two-photon movie shifted with the three-photon shifts."""
    Ly, Lx, n = p3["Ly"], p3["Lx"], p3["nframes"]
    # The two movies share their geometry, so the offset between the registered images is close to
    # the difference of the two movies' rigid shifts (Suite2p moves frame pixel p to p - shift),
    # taken as the median over frames. That misses the nonrigid part (a pixel or two), so the offset
    # used is the phase-correlation peak of the two registered mean images within 10 pixels of it;
    # an unrestricted peak can fall anywhere when the two-photon image has little structure.
    sy = int(round(np.median(np.asarray(p3["yoff"]) - np.asarray(p2["yoff"]))))
    sx = int(round(np.median(np.asarray(p3["xoff"]) - np.asarray(p2["xoff"]))))
    dy, dx, peak = phase_offset(p2["meanImg"], p3["meanImg"], (sy, sx), 10)
    pdy, pdx, _ = phase_offset(p2["meanImg"], p3["meanImg"])
    reg2 = np.memmap(p2["reg_file"], dtype="int16", mode="r", shape=(p2["nframes"], Ly, Lx))
    n3 = len(p3["stat"])
    Fa, Na = extract(reg2, masks_from_stat(p3["stat"], Ly, Lx, dy, dx), n3)
    del reg2
    shifted = shift_with(np.asarray(raw2p), p3)
    Fb, Nb = extract(shifted, masks_from_stat(p3["stat"], Ly, Lx), n3)
    meanb = shifted.mean(0, dtype=np.float64)
    del shifted
    return {"offset": (dy, dx), "offset_shifts": (sy, sx), "offset_phase": (pdy, pdx), "offset_peak": peak, "dropped_a": int(np.isnan(Fa[:, 0]).sum()), "F2a": Fa, "N2a": Na, "F2b": Fb, "N2b": Nb,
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


def dark_levels(R):
    """Dark level per movie under each reading: {'none': ..., 'lo': ..., 'hi': ...}, each a dict
    {(expt, depth, mod): level}. A movie with blank frames takes its own level (Methods, Image
    analysis, paragraph 1). Another movie takes the mean level measured in its experiment, an
    assumption (module docstring); in an experiment with none measured, 'lo' and 'hi' take the
    lowest and highest experiment level. 'none' subtracts nothing (the stored values)."""
    own = {(e, d, m): R[e][d][m]["dark"] for e in R for d in R[e] for m in ["2p", "3p"]}
    per_expt = {e: np.mean([v for (e2, _, _), v in own.items() if e2 == e and v is not None])
                for e in R if any(v is not None for (e2, _, _), v in own.items() if e2 == e)}
    out = {"none": {k: 0.0 for k in own}}
    for name, pick in [("lo", min), ("hi", max)]:
        out[name] = {k: (v if v is not None else per_expt.get(k[0], pick(per_expt.values())))
                     for k, v in own.items()}
    return out


def movie_table(R, darks):
    """One row per movie: ROI counts, motion SD (pixels and um), contrast under each reading and
    each dark level of dark_levels."""
    import pandas as pd

    rows = []
    for expt, planes in R.items():
        for depth, d in sorted(planes.items()):
            for mod in ["2p", "3p"]:
                q = d[mod]
                row = {"expt": expt, "depth": depth, "mod": mod, "frames": q["nframes"],
                       "frames_stored": q["frames_stored"], "blank": int(q["blank"].sum()),
                       "Ly": q["Ly"], "Lx": q["Lx"], "rois_all": len(q["stat"]),
                       "rois_cell": int(q["iscell"][:, 0].sum())}
                for r in "ab":
                    sd = motion_sd(q["yoff"], q["xoff"], r)
                    row[f"sd_{r}_px"] = sd
                    for pr in ["desc", "maxreg"]:
                        row[f"sd_{r}_{pr}"] = sd * px_um(q["Lx"], q["Ly"], pr)
                for dk, lev in darks.items():
                    k = lev[(expt, depth, mod)]
                    row[f"dark_{dk}"] = k
                    for proj, img in [("raw", q["rawMean"]), ("reg", q["meanImg"])]:
                        row[f"min_{proj}_{dk}"] = float(img.min() - k)
                        for b in "abc":
                            row[f"contrast_{b}_{proj}_{dk}"] = block_contrast(img - k, b)
                rows.append(row)
    return pd.DataFrame(rows)


def pair_table(R, darks):
    """One row per image plane: ECR (each dark level), ROI match and 2p-3p trace correlation under
    each reading."""
    import pandas as pd

    rows = []
    roi_rows = []
    for expt, planes in R.items():
        for depth, d in sorted(planes.items()):
            p2, p3, pr = d["2p"], d["3p"], d["pair"]
            row = {"expt": expt, "depth": depth, "offset_dy": pr["offset"][0],
                   "offset_dx": pr["offset"][1], "offset_peak": pr["offset_peak"]}
            for dk, lev in darks.items():
                k2, k3 = lev[(expt, depth, "2p")], lev[(expt, depth, "3p")]
                for part in [False, True]:
                    tag = "partial" if part else "drop"
                    row[f"ecr_own_{tag}_{dk}"] = ecr(p2["meanImg"] - k2, p3["meanImg"] - k3, part)
                    row[f"ecr_3pgrid_{tag}_{dk}"] = ecr(pr["meanImg2b"] - k2, p3["meanImg"] - k3, part)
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


# ---------- model of in-focus and out-of-focus fluorescence ----------
# Methods, "Modeling in-focus and out-of-focus fluorescence" and "Proportion of fluorescence
# originating from the focal plane". The displayed equations are lost from the text under paper/;
# they are taken from the version of record's JATS XML (Europe PMC, PMC6984806), equations 1 to 5
# and the inline definitions, which the claims file names as the source to use.

def model_foof(z0, k=2, lam=0.9, na=0.8, n=1.33, ls=200.0, g=0.9, delta=40.0, dz=4.0,
               z_beyond=800.0):
    """Out-of-focus fluorescence Foof for k-photon excitation with the focus z0 um deep, P0 = 1.

    Ballistic intensity (Eq. 3): Ib = 2 P0 / (pi w^2) exp(-2 rho^2 / w^2) exp(-a s(z, rho)), with
    s = z sqrt(1 + rho^2 / (z0 - z)^2) (Eq. 2), w(z) = 2 sqrt(lam ((z0 - z)^2 + zR^2) / (4 pi n zR)),
    zR = lam / (n pi tan^2 theta), sin theta = NA / n. Scattered intensity (Eq. 5), the angular
    integral done in closed form (2 pi I0), beta = 3 n / (a s0^3 <Theta^2>), s0 = z sqrt(1 + eta^2 / z0^2),
    <Theta^2> = 2 (1 - g), w0 = w(0). Foof = integral over |z - z0| > delta of (Ib + Is)^k dA dz
    (Eq. 1). The volume beyond the focus is integrated to z0 + z_beyond, and the grids (dz, rho, eta)
    are standard choices; the notebook shows that halving dz or extending z_beyond changes CR by
    0.001 or less."""
    from scipy.special import i0e

    a = 1.0 / ls
    th = np.arcsin(na / n)
    zr = lam / (n * np.pi * np.tan(th) ** 2)
    w2 = lambda z: 4 * lam * ((z0 - z) ** 2 + zr ** 2) / (4 * np.pi * n * zr)
    w0 = np.sqrt(w2(0.0))
    t2 = 2 * (1 - g)
    z = np.r_[np.arange(dz / 2, z0 - delta, dz), np.arange(z0 + delta + dz / 2, z0 + z_beyond, dz)]
    rho = np.r_[0.0, np.geomspace(0.01, 4 * w0 + 2000.0, 400)]
    eta = np.linspace(0.0, 3.5 * w0, 300)
    deta = eta[1] - eta[0]
    R, E = np.meshgrid(rho, eta, indexing="ij")
    total = np.zeros(len(z))
    for i, zz in enumerate(z):
        wz2 = w2(zz)
        s = zz * np.sqrt(1 + rho ** 2 / (z0 - zz) ** 2)
        ib = 2 / (np.pi * wz2) * np.exp(-2 * rho ** 2 / wz2) * np.exp(-a * s)
        s0 = zz * np.sqrt(1 + eta ** 2 / z0 ** 2)
        B = (3 * n / (a * s0 ** 3 * t2))[None, :]
        c = (z0 - zz) / z0
        x = 2 * B * R * c * E
        # exp(-beta (rho^2 + c^2 eta^2 - 2 rho c eta cos phi)) integrated over phi, = 2 pi exp(..) I0(x)
        ang = 2 * np.pi * np.exp(-B * (R - c * E) ** 2 + x - np.abs(x)) * i0e(x)
        f = (2 * B / (np.pi ** 2 * w0 ** 2)) * np.exp(-2 * E ** 2 / w0 ** 2) * ang * (1 - np.exp(-a * s0))[None, :] * E
        is_ = f.sum(1) * deta
        total[i] = np.trapezoid((ib + is_) ** k * 2 * np.pi * rho, rho)
    return float(total.sum() * dz)


def model_fi(z0, k=2, lam=0.9, na=0.8, n=1.33, ls=200.0, fi="paper", p_focus="axis"):
    """In-focus fluorescence Fi, P0 = 1.

    fi: 'paper', Fi = P_z0^2 pi / lam as printed (two-photon only); 'beam', Fi = P_z0^k times the
    integral over all z of the k-th power of an unscattered Gaussian beam's intensity (pi n / lam for
    k = 2, the printed form with n; 2 pi n^2 / (3 lam^2 zR) for k = 3), the form that also serves
    three-photon excitation (the paper's "equivalent formulation", Figure 4 legend).
    p_focus: P_z0 = 2 pi int Ib(z0, rho) rho drho, but s(z0, rho) of Eq. 2 diverges off the axis, so
    it is read as 'axis', exp(-a z0) (the on-axis path), or 'cap', each ray of the Gaussian far field
    at its own angle, capped at the focusing half-angle theta, weighted by the beam profile."""
    a = 1.0 / ls
    th = np.arcsin(na / n)
    zr = lam / (n * np.pi * np.tan(th) ** 2)
    if p_focus == "axis":
        pz = np.exp(-a * z0)
    else:
        r = np.linspace(0, 3, 300)
        wgt = np.exp(-2 * r ** 2) * r
        ang = np.minimum(r * np.tan(th), np.tan(th))
        pz = np.sum(wgt * np.exp(-a * z0 * np.sqrt(1 + ang ** 2))) / wgt.sum()
    if fi == "paper":
        return float(pz ** 2 * np.pi / lam)
    if k == 2:
        return float(pz ** 2 * np.pi * n / lam)
    return float(pz ** 3 * 2 * np.pi * n ** 2 / (3 * lam ** 2 * zr))
