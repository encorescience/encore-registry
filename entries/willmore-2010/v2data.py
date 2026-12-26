"""Load the V2 recordings of CRCNS data set v2-1 and reduce their stimuli, for Willmore et al. (2010).

Everything is streamed from the public bucket of the CRCNS archive. The 18 zip files are opened in place
and only the members needed are read. V2Data09 and V2Data18 are tar.gz files, which have no index, so
they are read as a stream from start to end, once for the response files and once for the stimuli. No
file is written to disk; each stimulus movie is reduced to 27 x 27 pixels as it is read.

Where the choices come from (the paper is Willmore, Prenger and Gallant 2010; "criterion" and P1 to P6
are in claims/willmore-2010.yaml):
- Runs: natural image sequences ("NatRev") whose image changes in every 16.7 ms frame (Methods, Data
  collection). These are the movies named index60. The 9 cells with only "indexfast" movies hold each
  image for several frames, and other cells have only 15, 7.5, 30 or 72 Hz movies; they are left out.
- Region: P1 (a), the square of 3 x 3 CRF diameters centred on the image, cropped where the image is
  larger and padded with the image's gray background where it is smaller; P1 (b), the whole image.
- Resampling to 27 x 27: area averaging, a standard choice; the paper does not describe it.
- Pixel order: MATLAB column order (the data set's loadimfile.m), checked by eye: skies are at the top.
"""
import collections
import io
import json
import re
import tarfile
import zipfile
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import fsspec
import numpy as np
import requests
from scipy.io import loadmat

BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/"
TARS = (9, 18)
ZIPS = [i for i in range(1, 21) if i not in TARS]
SIDE = 27  # 729 coefficients (Methods, STRF estimation) are a 27 x 27 grid
NAT60 = re.compile(r"natrev.*\.index60\.(\d|conf)\.pixel\.imsm$")


def url(i):
    return f"{BUCKET}v2-1/V2Data{i:02d}." + ("tar.gz" if i in TARS else "zip")


def open_zip(u, block=2**20):
    return zipfile.ZipFile(fsspec.open(u, block_size=block).open())


def open_tar(i):
    r = requests.get(url(i), stream=True, timeout=120)
    r.raise_for_status()
    return tarfile.open(fileobj=r.raw, mode="r|gz", bufsize=2**20)


def _plain(v):
    if hasattr(v, "_fieldnames"):
        return {k: _plain(getattr(v, k)) for k in v._fieldnames}
    if isinstance(v, np.ndarray) and v.dtype == object:
        return [_plain(x) for x in v.ravel()]
    return v


def read_summary(raw):
    """The rows of a summary file, one per response file."""
    v = _plain(loadmat(io.BytesIO(raw), squeeze_me=True, struct_as_record=False)["celldata"])
    return v if isinstance(v, list) else [v]


def read_response(raw, trials=False):
    """PSTH (spikes per 16.7 ms frame), presentations per frame and header of one response file."""
    m = loadmat(io.BytesIO(raw), squeeze_me=True, struct_as_record=False,
                variable_names=["psth", "r", "h"])
    r = np.asarray(m["r"], float)
    n = (~np.isnan(r)).sum(1)
    out = dict(psth=np.asarray(m["psth"], np.float32), n=n.astype(np.int16), trials=r.shape[1],
               psth_is_mean=float(np.nanmax(np.abs(np.nansum(r, 1)[n > 0] / n[n > 0] - m["psth"][n > 0]))))
    h = m["h"]
    for k in ("subject", "settletimeXms", "lagcorrected", "refreshXhz", "monXppd", "fx", "fy", "centerXx", "centerXy"):
        out[k] = _plain(getattr(h, k, None))
    if trials:
        out["r"] = r.astype(np.float32)
    return out


def list_zip(i):
    return [(i, x.filename, x.file_size, x.CRC) for x in open_zip(url(i)).infolist()
            if not x.is_dir()]


def _mats_zip(i):
    z, out = open_zip(url(i)), {}
    for x in z.infolist():
        if "/NatRev/" in x.filename and x.filename.endswith((".mat", ".neg_flag")):
            out[x.filename] = z.read(x)
    return i, out, []


def _mats_tar(i):
    out, movies = {}, []
    with open_tar(i) as t:
        for m in t:
            if m.isfile() and m.name.endswith(".mat"):
                out[m.name] = t.extractfile(m).read()
            elif m.isfile():
                movies.append((i, m.name, m.size, None))
    return i, out, movies


def _digest(args):
    i, out, movies = args
    rows, resp = [], {}
    for n, raw in out.items():
        if "summary" in n:
            rows += [dict(r, archive=i) for r in read_summary(raw)]
    for r in rows:
        name = next(n for n in out if n.split("/")[-1] == r["respfile"])
        if NAT60.search(r["stimfile"]):
            resp[r["respfile"]] = read_response(out[name], trials="conf" in r["stimfile"])
            resp[r["respfile"]]["crc"] = zlib.crc32(out[name])
    return rows, resp, movies


def _load_one(i):
    return _digest(_mats_tar(i) if i in TARS else _mats_zip(i))


def load_responses(workers=4):
    """Summary rows of every NatRev run, the responses of the 60 Hz runs, and the list of movies."""
    nat = [i for i in ZIPS if i >= 7]
    with ThreadPoolExecutor(8) as ex:
        files = sum(ex.map(list_zip, ZIPS), [])
    rows, resp = [], {}
    with ProcessPoolExecutor(workers) as ex:
        for a, b, c in ex.map(_load_one, list(TARS) + nat[::-1]):
            rows += a
            resp.update(b)
            files += c
    return rows, resp, files


def bins(side, crf):
    """27 x side weights of area averaging over 3 CRF diameters (crf: image size in CRF diameters);
    the part of a bin outside the image is returned as the weight of the gray background."""
    width = side if crf is None else 3 * side / crf
    e = side / 2 + width * (np.arange(SIDE + 1) / SIDE - 0.5)
    lo = np.maximum(e[:-1, None], np.arange(side)[None])
    hi = np.minimum(e[1:, None], np.arange(1, side + 1)[None])
    return (np.clip(hi - lo, 0, None) / (width / SIDE)).astype(np.float32)


def reduce_movie(f, crfs, chunk=400):
    """Movie to 27 x 27 images (y, x), one array per CRF ratio, with each frame's pixel mean and SD.
    The gray background is subtracted."""
    h = np.frombuffer(f.read(24), "<u4")
    if h[0] != 0 or h[1] != 3 or h[3] != 2:
        raise ValueError(f"unexpected movie header {h}")
    n, side = int(h[2]), int(h[4])
    ws = np.array([bins(side, c) for c in crfs])  # ratios x 27 x side
    out = {c: np.empty((n, SIDE, SIDE), np.float16) for c in crfs}
    mean, sd, same, k = np.empty(n, np.float32), np.empty(n, np.float32), 0, 0
    gray = None
    while k < n:
        raw = f.read(min(chunk, n - k) * side * side)
        a = np.frombuffer(raw, np.uint8)
        a = a[: len(a) // (side * side) * side * side].reshape(-1, side, side)  # frame, x, y (column order)
        m = len(a)
        if m == 0:  # the movie is cut short in the archive
            break
        if gray is None:
            gray = float(a[0, 0, 0])
        same += int((a[1:, ::7, ::7] == a[:-1, ::7, ::7]).all((1, 2)).sum())
        x = a.astype(np.float32)
        x -= gray
        flat = x.reshape(m, -1)
        mean[k:k + m] = flat.mean(1)
        sd[k:k + m] = np.sqrt(np.maximum(np.einsum("ij,ij->i", flat, flat) / side ** 2 - mean[k:k + m] ** 2, 0))
        y = (x.reshape(-1, side) @ ws.reshape(-1, side).T).reshape(m, side, len(crfs), SIDE)
        for q, c in enumerate(crfs):
            z = ws[q] @ y[:, :, q].transpose(1, 0, 2).reshape(side, -1)  # x bin by (frame, y bin)
            out[c][k:k + m] = z.reshape(SIDE, m, SIDE).transpose(1, 2, 0)
        k += m
    return dict(img={c: v[:k] for c, v in out.items()}, mean=mean[:k], sd=sd[:k], gray=gray,
                frames=n, read=k, repeats=same, side=side)


def _movies_zip(args):
    i, todo = args
    z = open_zip(url(i), 2**22)
    return {name: reduce_movie(z.open(path), c) for name, path, c in todo}


def _movies_tar(args):
    i, todo = args
    want, out = {path: (name, c) for name, path, c in todo}, {}
    with open_tar(i) as t:
        for m in t:
            if m.name in want:
                name, c = want[m.name]
                out[name] = reduce_movie(t.extractfile(m), c)
                if len(out) == len(want):
                    break
    return out


def _movies(a):
    return _movies_tar(a) if a[0] in TARS else _movies_zip(a)


def load_movies(runs, files, workers=4):
    """Each 60 Hz movie once, reduced for the CRF ratios of the cells that saw it (None: whole image)."""
    crfs = collections.defaultdict(lambda: {None})
    for r in runs:
        crfs[r["stimfile"]].add(float(r["stimfilecrf"]))
    where = {}
    for i, path, size, crc in sorted(files, key=lambda x: (x[0] in TARS, x[1])):
        name = path.split("/")[-1]
        if "/NatRev/" in path and name in crfs and name not in where:
            where[name] = (i, path, size)
    jobs = collections.defaultdict(list)
    for name, (i, path, size) in where.items():
        jobs[i if i in TARS else (i, name)].append((name, path, sorted(crfs[name], key=lambda c: c or 0)))
    size = {k: sum(where[n][2] for n, _, _ in v) for k, v in jobs.items()}
    order = sorted(jobs, key=lambda k: (k not in TARS, -size[k]))
    out = {}
    with ProcessPoolExecutor(workers) as ex:
        for part in ex.map(_movies, [(k if k in TARS else k[0], jobs[k]) for k in order]):
            out.update(part)
    return out
