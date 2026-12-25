"""Loading and measures for CRCNS fly-1 (Aimon et al. 2019, PLoS Biol 17:e2006732).

Every file is streamed from the public S3 bucket crcnsarchive, under fly-1/live/
(docs/archives/crcns.md). Nothing is written to disk.

Where each parameter comes from:
- File layout and the meaning of the behaviour columns: the data descriptor
  (fly-1/live/docs/crcns_fly-1_data_description.pdf) and Renaming_notes.txt.
  The data contradict the descriptor's column order (see the notebook's
  finding cells); both orders are kept as readings.
- Turning-component selection (joint OLS on the z-scored left and right
  regressors, coefficient above 0.85 of the largest) and the lag from
  np.correlate(a, b, 'full'): the claims file, citing the paper's code
  (sophie63/FlyLFM bd25fcf, Notebooks/Utils/100106_for_turning_components.ipynb).
- Map thresholding at z = 3 for display: the claims file (fig4 criterion) and
  the paper's Methods (maps "thresholded at 3 standard deviations").
- R2 of an ordinary least-squares fit with intercept: the claims file
  (walk-global-r2 criterion).
- Sample interval of the preprocessed series and the component time series of
  the behaving flies: 0.01 s, the interval the paper's code uses for fly 100106
  (GSB2) and the 100 Hz of the behaviour camera (Methods, Behavior), since the
  preprocessed series of these flies have the length of the behaviour series
  (assumption checked in the notebook against frame counts).
- Photobleaching windows (the first second, and 30 s, 5 s and 35 s on): the claims
  file (methods-photobleaching criterion, readings a and b). Frame rates of the raw
  volumes: Renaming_notes.txt (the headers give none).
- Sample interval of GSB7: 1/98 s, its acquisition rate in Renaming_notes.txt, as
  its preprocessed series has as many frames as its raw volumes and the paper's
  code names it without `int` (not interpolated, Methods, Analysis, paragraph 3).
- Block size for streaming: a standard choice that cannot change a result.
"""
import gzip
import io
import re
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import fsspec
import h5py
import nibabel as nib
import numpy as np
import requests
import scipy.io

BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/"
DATASET_ID = "fly-1"
DATASET_VERSION = "unversioned"  # CRCNS data sets are not versioned (docs/archives/crcns.md)
ROOT = "fly-1/live/"


def list_files():
    """All keys under fly-1/ with their sizes in bytes, from the bucket listing."""
    out, token = {}, None
    while True:
        params = {"list-type": "2", "prefix": "fly-1/"}
        if token:
            params["continuation-token"] = token
        t = requests.get(BUCKET, params=params, timeout=60).text
        for k, s in re.findall(r"<Key>(.*?)</Key>.*?<Size>(\d+)</Size>", t):
            out[k] = int(s)
        m = re.search(r"<NextContinuationToken>(.*?)</NextContinuationToken>", t)
        if not m:
            return out
        token = m.group(1)


def read_text(key):
    return requests.get(BUCKET + key, timeout=60).text


def checksums():
    """MD5 sums from fly-1/live/checksums.md5, keyed by the full bucket key."""
    out = {}
    for line in read_text(ROOT + "checksums.md5").splitlines():
        parts = line.split(None, 1)
        if len(parts) == 2:
            out[ROOT + parts[1].strip()] = parts[0]
    return out


def load_mat(key):
    """A MATLAB file read into memory (scipy for v5, h5py for v7.3)."""
    with fsspec.open(BUCKET + key, block_size=2**20) as f:
        b = f.read()
    try:
        d = scipy.io.loadmat(io.BytesIO(b))
        return {k: v for k, v in d.items() if not k.startswith("__")}
    except NotImplementedError:
        h = h5py.File(io.BytesIO(b), "r")
        return {k: np.array(h[k]).T for k in h.keys()}


def tif_shape(key):
    """The array shape of a TIFF volume in the bucket (the template alignment's background volume)."""
    import tifffile
    with fsspec.open(BUCKET + key, block_size=2**20) as f:
        with tifffile.TiffFile(io.BytesIO(f.read())) as t:
            return t.series[0].shape


def nii_header(key):
    """The NIfTI header of a .nii.gz in the bucket, reading only its first bytes."""
    f = fsspec.open(BUCKET + key, block_size=2**16).open()
    g = gzip.GzipFile(fileobj=f)
    return nib.Nifti1Header.from_fileobj(g)


def stream_frame_stats(key, frames_per_block=200, max_frames=None):
    """Stream a 4-D .nii.gz (x, y, z, t; t slowest) and return, per frame, the
    mean over all voxels and the mean over voxels that are nonzero in the first
    frame (the brain mask of the preprocessed data), with the frame shape.
    Reads the gzip stream once from the start; holds one block of frames."""
    f = fsspec.open(BUCKET + key, block_size=2**24).open()
    g = gzip.GzipFile(fileobj=f)
    hdr = nib.Nifti1Header.from_fileobj(g)
    shape = hdr.get_data_shape()
    dt = hdr.get_data_dtype()
    slope, inter = hdr.get_slope_inter()
    nvox = int(np.prod(shape[:3]))
    nt = shape[3] if max_frames is None else min(shape[3], max_frames)
    g.seek(int(hdr["vox_offset"]))
    means, means_mask, mask = [], [], None
    done = 0
    while done < nt:
        n = min(frames_per_block, nt - done)
        buf = g.read(n * nvox * dt.itemsize)
        a = np.frombuffer(buf, dtype=dt).reshape(n, nvox).astype(np.float64)
        if slope not in (None, 1.0) or inter not in (None, 0.0):
            a = a * (slope or 1.0) + (inter or 0.0)
        if mask is None:
            mask = a[0] != 0
        means.append(a.mean(1))
        means_mask.append(a[:, mask].mean(1))
        done += n
    return {"shape": shape, "dtype": str(dt), "mean_all": np.concatenate(means),
            "mean_mask": np.concatenate(means_mask), "mask_voxels": int(mask.sum()),
            "n_voxels": nvox}


def stream_many(keys, workers=3, **kw):
    """stream_frame_stats on several files, a few at a time (each thread holds
    one block of frames, so memory stays at a few hundred MB)."""
    t0 = time.time()
    with ThreadPoolExecutor(workers) as ex:
        res = dict(zip(keys, ex.map(lambda k: stream_frame_stats(k, **kw), keys)))
    return res, time.time() - t0


def raw_window_means(key, hz, windows_s, chunk=2**22):
    """Per-frame mean over all voxels of a raw reconstructed volume series, for
    the frames inside the given time windows (seconds, [start, end)) only.

    The gzip stream is decompressed from the start up to the last byte needed
    (a gzip stream cannot be entered in the middle); bytes outside the windows
    are decompressed and dropped, so memory stays at one frame. Handles both
    layouts found in the raw files: (x, y, z, t) and (x, y, t, z) with the 40
    layers last (the latter needs the whole file). Returns {frame: mean}."""
    r = requests.get(BUCKET + key, stream=True, timeout=120)
    r.raise_for_status()
    try:
        return window_means_from_chunks(r.iter_content(chunk), hz, windows_s)
    finally:
        r.close()


def window_means_from_chunks(it, hz, windows_s):
    """raw_window_means on an iterator of gzip-compressed chunks."""
    d = zlib.decompressobj(31)
    head = b""
    while len(head) < 352:
        head += d.decompress(next(it))
    hdr = nib.Nifti1Header.from_fileobj(io.BytesIO(head[:352]))
    shape = hdr.get_data_shape()
    dt = hdr.get_data_dtype()
    off = int(hdr["vox_offset"])
    nx, ny = shape[0], shape[1]
    t_axis = 2 if (shape[3] == 40 and shape[2] != 40) else 3
    nt, nz = (shape[2], shape[3]) if t_axis == 2 else (shape[3], shape[2])
    frames = sorted({f for a, b in windows_s for f in range(int(round(a * hz)), int(round(b * hz))) if f < nt})
    isz = dt.itemsize
    pieces = []   # (start byte in the decompressed stream, length, frame)
    if t_axis == 3:
        for f in frames:
            pieces.append((off + f * nx * ny * nz * isz, nx * ny * nz * isz, f))
    else:
        for z in range(nz):
            for f in frames:
                pieces.append((off + (z * nt + f) * nx * ny * isz, nx * ny * isz, f))
    pieces.sort()
    sums = dict.fromkeys(frames, 0.0)
    buf, pos, i, cur = head, 0, 0, bytearray()
    while i < len(pieces):
        start, length, f = pieces[i]
        end = pos + len(buf)
        if end <= start + len(cur):
            pos, buf = end, d.decompress(next(it))
            continue
        a = max(start + len(cur) - pos, 0)
        take = buf[a: a + length - len(cur)]
        cur += take
        if len(cur) == length:
            sums[f] += float(np.frombuffer(bytes(cur), dtype=dt).sum(dtype=np.float64))
            cur = bytearray()
            i += 1
            # the remainder of buf may hold the next piece: keep buf and pos
            continue
        pos, buf = end, d.decompress(next(it))
    nvox = nx * ny * nz
    return {"shape": shape, "t_axis": t_axis, "n_frames": nt,
            "means": {f: s / nvox for f, s in sums.items()}}


def load_maps(key, components):
    """The 3-D maps of the given component indices (0-based) from a 4-D map
    .nii.gz (x, y, z, component), reading the stream only up to the last one."""
    f = fsspec.open(BUCKET + key, block_size=2**24).open()
    g = gzip.GzipFile(fileobj=f)
    hdr = nib.Nifti1Header.from_fileobj(g)
    shape = hdr.get_data_shape()
    dt = hdr.get_data_dtype()
    nvox = int(np.prod(shape[:3]))
    g.seek(int(hdr["vox_offset"]))
    want = sorted(set(components))
    out, i = {}, 0
    for c in want:
        if c > i:
            skip = (c - i) * nvox * dt.itemsize
            while skip > 0:
                skip -= len(g.read(min(skip, 2**26)))
        a = np.frombuffer(g.read(nvox * dt.itemsize), dtype=dt).astype(np.float32)
        out[c] = a.reshape(shape[:3], order="F")
        i = c + 1
    return out, shape


def zmap(m):
    """A component map in z-scores over its voxels."""
    return (m - m.mean()) / m.std()


def r2_ols(y, x):
    """R2 of the ordinary least-squares fit of y on x with an intercept."""
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    X = np.column_stack([np.ones_like(x), x])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ beta
    return 1 - res.var() / y.var()


def zscore(x):
    return (x - x.mean()) / x.std()


def turning_selection(ts, left, right, frac=0.85):
    """The rule of 100106_for_turning_components.ipynb: each component's time
    series regressed (OLS, intercept) jointly on the z-scored left and right
    regressors; components whose left (right) coefficient exceeds frac times
    the largest left (right) coefficient are taken."""
    X = np.column_stack([np.ones(len(left)), zscore(left), zscore(right)])
    beta, *_ = np.linalg.lstsq(X, ts, rcond=None)
    bl, br = beta[1], beta[2]
    sel_l = np.where(bl > frac * bl.max())[0]
    sel_r = np.where(br > frac * br.max())[0]
    return sel_l, sel_r, bl, br


def pearson(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def xcorr_peak_lag(a, b):
    """Lag (in samples) of the maximum of np.correlate(a, b, 'full'), as in
    100106_for_turning_components.ipynb (argmax minus the length of the
    series, there written as Center). A positive value means that b leads a."""
    c = np.correlate(a, b, "full")
    return int(np.argmax(c)) - (len(a) - 1)
