"""Loading and measures for Schoppik et al. (2017), doi:10.1523/jneurosci.1711-17.2017.

Data: Zenodo record 3372782 (doi:10.5281/zenodo.3372782), read in place over HTTP. The four
tar.gz archives cannot be opened at a chosen member, so each is streamed once from start to end
with parallel range requests, decompressed on the fly, and reduced to what the analysis uses.
Nothing is written to disk. The MD5 of each archive is computed on the way and compared with the
record's.

Where the parameters come from ("Methods" is the paper's; "claims file" is claims/schoppik-2017.yaml):

- STEP_NOSE_DOWN, STEP_NOSE_UP: "the first three steps away from the horizontal meridian" (Methods,
  Behavior), steps 1:3 and 13:15 in the deposited makeLesionFigure.m. Their direction is that of the
  recorded table position with "positive values are nose-down" (Methods, Behavior): it goes to +60
  first (data check). The deposited makeBehaviorFigure.m also calls 1:3 down and 13:15 up. The table's
  velocity channel has the opposite sign.
- Tilt velocity: differentiated position, 4-pole Butterworth low-pass at 3 Hz (Methods, Behavior).
  Filter run forwards and backwards (`filtfilt`), as the deposited markNewSteps.m does.
- Peak window 0.375 to 1.0 s after step onset (Methods, Behavior).
- Fish of each figure: the lists in the deposited makeLesionFigure.m, makeChR2lesionsFig.m,
  makeBlueLightRespFigure.m and makeChR2paperfigs.m (Code.zip of the record).
- Light response: peak over the first 2 s; medians of 200 ms after and before (Methods, Optical
  activation and analysis).
- `num pulses` in units of 10 microseconds: checked in the notebook against the recorded light.
- Model: Methods, Model; details the text leaves open are arguments, with the readings of the
  claims file. EPSP length of 10 ms and the time base of the recorded rate function are those of
  the deposited modelpSam2.m and ratefn.mat.
- MLF brightness: branches and gap as laid out in the deposited crunchChr2.m (see `mlf_ratio`).
- Video: 6 micrometres per pixel (Methods, Behavior). The ways the eye is found in a frame are
  this attempt's own (see `eye_track`, `rigid_shift` and `image_rotation`), and are tested in the
  notebook on made-up movements.
"""
import csv
import gzip
import hashlib
import io
import re
import struct
import tarfile
import time
import warnings
import xml.etree.ElementTree as ET
import zipfile
from collections import deque
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from multiprocessing import get_context

import fsspec
import h5py
import imagecodecs
import numpy as np
import pandas as pd
import scipy.io
import tifffile
from isal import isal_zlib
from numba import njit
from scipy import signal, stats
from scipy.ndimage import gaussian_filter, label, map_coordinates, maximum_filter

DATASET_ID = "3372782"        # Zenodo record; the only version of concept 3372781
DATASET_VERSION = "3372782"
URL = "https://zenodo.org/api/records/3372782/files/%s/content"
FILES = {  # size in bytes and MD5, from the record's file list
    "anatomy.tar.gz": (3047861027, "de82dea0de0e3f3bf14cb97d719f8bea"),
    "behavior.tar.gz": (3115105963, "dc99f5c070aee48b615e0dabb72f0069"),
    "chr2.tar.gz": (2065810358, "3ab9a300cb90dbdd98258d0867fc486d"),
    "lesion.tar.gz": (689725008, "0bc8b6cbee7b0b965270083e39f38c25"),
    "Code.zip": (66292, "775fd3862a4fba48f51f6f311522412b"),
    "README.txt": (1334, "eec86bdb3e79cb3ce47066cbce154b9c"),
}

# Recordings (eID in behavDB - Sheet1.csv) of each figure, from the deposited figure code.
VN_PRE = [59, 61, 64, 66, 68, 75, 80, 92, 95, 97, 101, 113, 115, 117, 119, 121, 123]
VN_POST = [60, 62, 65, 67, 69, 76, 81, 93, 96, 98, 102, 114, 116, 118, 120, 122, 124]
FACIAL_PRE = [70, 82, 84, 105, 107, 109]
FACIAL_POST = [71, 83, 85, 106, 108, 110]
NFSB, NFSB_SIBS = [19, 20, 22, 23, 24], [21, 25, 26, 27, 28]
KR, KR_SIBS = [30, 32, 34, 36, 38], [29, 31, 33, 35, 37]
LIGHT_PAIRS = [(127, 129), (137, 140), (142, 144), (146, 148), (150, 152), (154, 156), (160, 162),
               (171, 173), (176, 178), (182, 184)]
PAN_NEURONAL = [202, 203, 204, 205, 206, 207, 208]   # 202 and 203 are one fish, two fibre positions
CHR2_POS = [3, 4, 5, 7, 9, 10, 11, 13, 14, 15]
CHR2_NEG = [6, 8, 12]

STEP_NOSE_DOWN, STEP_NOSE_UP = (1, 2, 3), (13, 14, 15)
# Every step between 30 and -30 degrees, by the direction the table turns.
STEP_NOSE_DOWN_ALL, STEP_NOSE_UP_ALL = (1, 2, 3, 22, 23, 24), (10, 11, 12, 13, 14, 15)
# Sign of the eye movement that counters each step: the table turns nose-down in steps 1 to 6 and 19 to
# 24, which calls for eyes-up (negative), and nose-up in 7 to 18, which calls for eyes-down (positive).
COUNTER = np.array([-1] * 6 + [1] * 12 + [-1] * 6)

T_STEP = -0.25 + 0.005 * np.arange(1051)   # s, behaviour excerpts (200 Hz)
# Raw tilt recordings of the 17 fish of Figure 5B before the lesion, read for the table's position.
RAW_TILTS = ("130703 14.17.29", "130703 14.48.11", "130805 10.06.45", "130805 10.38.45", "130805 13.28.26",
             "130806 10.17.55", "130806 14.31.31", "130819 11.18.28", "130819 14.46.40", "130819 16.19.11",
             "130820 10.40.05", "130821 10.25.54", "130821 10.52.02", "130821 11.17.58", "130821 11.43.25",
             "130821 12.11.17", "130821 12.49.25")
TILT_VIDEO = "130626 17.26.28"   # the eye during a whole tilt sequence, with its raw file
TILT_VIDEO_EYE = (47, 53)        # row and column of the eye's centre in it, read off a frame
RAW_LIGHT_DATES = ("130320", "130506", "130507", "130521")


# ---------------------------------------------------------------- streaming

class TarStream(io.RawIOBase):
    """Decompressed bytes of a remote .tar.gz, fetched as parallel 32 MB ranges, with a running MD5."""

    def __init__(self, key, connections=12, chunk=2 ** 25):
        self.fs = fsspec.filesystem("http", block_size=2 ** 20)
        self.url, self.size, self.chunk, self.n = URL % key, FILES[key][0], chunk, connections
        self.pool, self.queue, self.next = ThreadPoolExecutor(connections), deque(), 0
        self.md5, self.buf = hashlib.md5(), memoryview(b"")
        self.inflate = isal_zlib.decompressobj(31)
        self._fill()

    def _fetch(self, start):
        stop = min(start + self.chunk, self.size)
        problem = None
        for attempt in range(9):
            try:
                block = self.fs.cat_file(self.url, start=start, end=stop)
                if len(block) == stop - start:
                    return block
                problem = f"{len(block)} bytes"
            except Exception as error:   # a dropped connection or the archive's rate limit
                problem = error
            time.sleep(2 * 2 ** attempt if attempt < 5 else 60)
        raise IOError(f"{self.url} at {start}: {problem}")

    def _fill(self):
        while len(self.queue) < self.n + 1 and self.next < self.size:
            self.queue.append(self.pool.submit(self._fetch, self.next))
            self.next += self.chunk

    def readable(self):
        return True

    def readinto(self, target):
        while not len(self.buf):
            if not self.queue:
                return 0
            block = self.queue.popleft().result()
            self._fill()
            self.md5.update(block)
            self.buf = memoryview(self.inflate.decompress(block))
        n = min(len(target), len(self.buf))
        target[:n] = self.buf[:n]
        self.buf = self.buf[n:]
        return n


def read_archive(key, connections=12):
    """Stream one archive; return {'store', 'members' (name, size, md5 of files over 5 kB), 'md5'}."""
    handler = {"anatomy": _anatomy, "behavior": _behavior, "chr2": _chr2, "lesion": _lesion}.get(key.split(".")[0])
    stream = TarStream(key, connections)
    store, members = {}, []
    with tarfile.open(fileobj=io.BufferedReader(stream, 2 ** 22), mode="r|", bufsize=2 ** 20) as tar:
        for member in tar:
            if not member.isfile() or "@" in member.name or member.name.endswith(".DS_Store"):
                continue
            name = member.name[2:]
            kept = handler(name, member, tar, store) if handler else None
            if kept is None and member.size > 5000 and not name.endswith(".avi"):
                h = hashlib.md5()
                with tar.extractfile(member) as f:
                    while block := f.read(2 ** 22):
                        h.update(block)
                kept = h.hexdigest()
            members.append((name, member.size, kept))
    while stream.read(2 ** 22):
        pass
    return {"store": store, "members": members, "md5": stream.md5.hexdigest()}


def read_whole(key):
    data = fsspec.filesystem("http", block_size=2 ** 20).cat_file(URL % key)
    return data, hashlib.md5(data).hexdigest()


def load_dataset():
    """Read every file of the record once, the four archives in parallel processes."""
    out = {}
    share = {"behavior.tar.gz": 14, "anatomy.tar.gz": 14, "chr2.tar.gz": 10, "lesion.tar.gz": 4}
    with ProcessPoolExecutor(4) as pool:
        jobs = {key: pool.submit(read_archive, key, n) for key, n in share.items()}
        for key, job in jobs.items():
            out[key.split(".")[0]] = job.result()
    code, code_md5 = read_whole("Code.zip")
    readme, readme_md5 = read_whole("README.txt")
    with zipfile.ZipFile(io.BytesIO(code)) as z:
        names = [n for n in z.namelist() if not n.startswith("__MACOSX")]
        ratefn = next(n for n in names if n.endswith("ratefn.mat"))
        out["ratefn"] = scipy.io.loadmat(io.BytesIO(z.read(ratefn)))["rf"].ravel().astype(float)
        out["code"] = {n.split("/")[-1]: z.read(n).decode("latin-1") for n in names if n.endswith(".m")}
    out["readme"] = readme.decode("latin-1")
    out["md5"] = {k + ".tar.gz": out[k]["md5"] for k in ("anatomy", "behavior", "chr2", "lesion")}
    out["md5"].update({"Code.zip": code_md5, "README.txt": readme_md5})
    return out


# ---------------------------------------------------------------- what is kept of each archive

def _value(dataset):
    if "MATLAB_empty" in dataset.attrs:
        return np.array([])
    value = dataset[()]
    if dataset.attrs.get("MATLAB_class") == b"char":
        return "".join(map(chr, value.ravel()))
    return np.squeeze(value.T)


KEEP = ("exptID", "fishID", "directory", "filename", "gain", "exsm", "n", "rejected", "posSteps", "stepPhase",
        "respsig", "table", "rawdata", "eyeOffset")


def _behavior(name, member, tar, store):
    base = name.split("/")[-1]
    if base.endswith(".mat"):
        data = tar.extractfile(member).read()
        with h5py.File(io.BytesIO(data)) as f:
            rec = {k: _value(v) for k, v in f["data"].items() if k in KEEP}
        store.setdefault("recordings", {})[int(base[:4])] = rec
        return hashlib.md5(data).hexdigest()
    if base.endswith(".csv"):
        store["table"] = pd.read_csv(io.BytesIO(tar.extractfile(member).read()))
        return ""
    if base.endswith(".dlm") and base[:-4] in RAW_TILTS + (TILT_VIDEO,):
        data = tar.extractfile(member).read()
        # columns 1 table position, 3 accelerometer, 4 eye angle, 6 step counter
        raw = pd.read_csv(io.BytesIO(data), sep="\t", header=None, usecols=[0, 2, 3, 5]).to_numpy(float)
        if base[:-4] == TILT_VIDEO:
            store.setdefault("tilt_video", {})["raw"] = raw
        else:
            cut = np.flatnonzero(np.diff(raw[:, 3]))[:25]
            store.setdefault("table_position", {})[base] = np.array(
                [np.median(raw[a + 300:b - 150, :2], 0) for a, b in zip(cut[:-1], cut[1:])])
        return hashlib.md5(data).hexdigest()
    if base == TILT_VIDEO + ".side.avi":
        frames = read_avi(tar.extractfile(member))
        store.setdefault("tilt_video", {}).update(rotation=image_rotation(frames, *TILT_VIDEO_EYE), still=frames[0])
        return ""
    if base.endswith("SideView.png"):
        data = tar.extractfile(member).read()
        # A camera snapshot of the mounted fish, which is raw data of the record and not a figure of results.
        picture = imagecodecs.png_decode(data)
        store.setdefault("side", {})[base[:15]] = picture if picture.ndim == 2 else picture[..., 0]
        return hashlib.md5(data).hexdigest()
    return None


def _chr2(name, member, tar, store):
    base = name.split("/")[-1]
    if base == "allData.mat":
        store["fish"] = _all_data(io.BytesIO(tar.extractfile(member).read()))
        return ""
    if base.endswith(".csv"):
        store["table"] = pd.read_csv(io.BytesIO(tar.extractfile(member).read()))
        return ""
    if base.endswith(".avi"):
        store.setdefault("video", {})[base[:-4]] = eye_track(read_avi(tar.extractfile(member)))
        return ""
    if base.endswith(".dlm") and base.startswith(RAW_LIGHT_DATES):
        data = tar.extractfile(member).read()
        raw = pd.read_csv(io.BytesIO(data), sep="\t", header=None).to_numpy(float)
        # column 5 light monitor, third from last the trial counter, last the time in ms
        seconds, light = (raw[:, -1] - raw[0, -1]) / 1000, raw[:, 4] > 2
        store.setdefault("raw", {})[base] = {
            "light_on": seconds[np.flatnonzero(np.diff(light.astype(int)) == 1) + 1],
            "trial_on": seconds[np.flatnonzero(np.diff(raw[:, -3])) + 1], "duration": seconds[-1]}
        return hashlib.md5(data).hexdigest()
    return None


def _all_data(buffer):
    """allData.mat: one struct per fish; resp and light are cells of trials by samples, one per stimulus."""
    out = []
    with h5py.File(buffer) as f:
        g = f["allData"]
        for i in range(g["ID"].shape[0]):
            get = lambda k: _value(f[g[k][i, 0]])
            fish = {"ID": int(get("ID")), "genotype": get("genotype"), "ref": get("ref")}
            for k in ("IPI", "loc", "numpulses"):
                fish[k] = np.atleast_1d(get(k)).astype(float)
            for k in ("resp", "light"):
                cells, node = [], f[g[k][i, 0]]
                if node.dtype == h5py.ref_dtype:
                    for ref in node[()].ravel():
                        a = f[ref]
                        ok = "MATLAB_empty" not in a.attrs and a.ndim == 2 and a.shape[0] > 50
                        cells.append(a[()].T.astype(np.float64 if k == "resp" else np.float32) if ok else None)
                fish[k] = cells
            out.append(fish)
    return out


def _anatomy(name, member, tar, store):
    base = name.split("/")[-1]
    if base == "processed.mat":
        store["cells"] = _cells(io.BytesIO(tar.extractfile(member).read()))
        return ""
    if base == "traceDB.csv":
        store["traceDB"] = pd.read_csv(io.BytesIO(tar.extractfile(member).read()))
        return ""
    if base.startswith("Intensities") and base.endswith(".csv"):
        store["intensities"] = pd.read_csv(io.BytesIO(tar.extractfile(member).read()))
        return ""
    if "analysis MIPs" in name and re.fullmatch(r"c\d+\.tif", base):
        data = tar.extractfile(member).read()
        with tifffile.TiffFile(io.BytesIO(data)) as t:
            image = t.asarray()
        store.setdefault("mips", {})[int(base[1:-4])] = image if image.ndim == 2 else image[0]
        return hashlib.md5(data).hexdigest()
    if base in RAW_STACKS:
        data = tar.extractfile(member).read()
        stack = np.squeeze(tifffile.TiffFile(io.BytesIO(data)).series[0].asarray())
        if base == "c189 pSam inj islet 69.lsm":   # the one image of the Intensities table whose raw stack is here
            store["raw189"] = {"shape": stack.shape, "sum": stack[29:65, 2].sum(0, dtype=np.int64), "max": stack[29:65, 2].max(0),
                               # rows 120 to 420, columns 380 to 768: the process that crosses the axon of cell 26 in projection
                               "upper": stack[15:46, 2, 120:420, 380:].max(0), "lower": stack[48:76, 2, 120:420, 380:].max(0),
                               "profile": stack[:, 2, 279:293, 500:530].max(1)}
        channel, um, dz, views = RAW_STACKS[base]
        for label, _, elbow in views:
            store.setdefault("crossings", {})[label] = _crossing(stack[:, channel], um, dz, elbow) | {"file": base}
        return hashlib.md5(data).hexdigest()
    if base in ("c099.tif", "c101.tif"):   # the only images in the folders of cells 24 and 25
        data = tar.extractfile(member).read()
        image = tifffile.TiffFile(io.BytesIO(data)).asarray()
        store.setdefault("masks", {})[base] = {"shape": image.shape, "values": np.unique(image), "lit": np.argwhere(image)[:, ::-1]}
        return hashlib.md5(data).hexdigest()
    if base.endswith(".traces"):
        data = tar.extractfile(member).read()
        store.setdefault("traces", {})[name] = _trace_paths(data)
        store.setdefault("voxels", {})[base] = _trace_paths(data, "xyz")
        return ""
    return None


# The raw stack each neuron was traced in: channel of the traced fluorescence, um per pixel, um per slice, and for each
# neuron its label (cell, or cell and age in dpf), its .traces file and the voxel (x, y, z) at which its axon turns
# rostrally after the midline. Where a stack is there twice (.lsm and .tif) this is the copy the trace lies on: the one
# in which the traced voxels are bright (shown in the notebook). Cells 24 (c099) and 25 (c101) have no raw stack, only a mask of the tracing.
RAW_STACKS = {
    "c013 pSam-gal4 inj chr2 Med dendrite.lsm": (0, 0.621, 0.974, [("1", "c013a dendrite.traces.traces", (425, 283, 40))]),
    "c043 psam-gal4 uas-chr2 islet-gfp 2x1 multiple cells 5dpf bilat 3.lsm": (0, 0.621, 1.0, [("2", "c043.traces.traces", (555, 228, 40))]),
    "c045 corrected.tif": (1, 0.621, 1.0, [("3", "c045.traces.traces", (500, 248, 38))]),
    "c046 shifted.tif": (1, 0.621, 1.0, [("4", "c046.traces.traces", (510, 259, 90))]),
    "c047 psam 3 color 1.tif": (1, 0.554, 1.009, [("5", "c047a.traces.traces", (546, 383, 80))]),
    "c049 psam 3 color 3.tif": (1, 0.615, 1.009, [("6", "c049a.traces.traces", (496, 364, 143))]),
    "c050 psam 2x1 c.lsm": (0, 0.621, 1.0, [("7", "c050.traces.traces.traces", (630, 228, 73))]),
    "c051 psam 3 color 4.tif": (1, 0.692, 1.009, [("8", "c051.traces.traces.traces", (430, 391, 81))]),
    "c052 psam 1x1 dim tan.lsm": (0, 0.621, 1.0, [("9", "c052.traces.traces", (411, 233, 38))]),
    "c053 psam 3 color 5 great tan.tif": (1, 0.692, 0.988, [("10", "c053a.traces.traces", (557, 354, 109))]),
    "c063 same good tan fish 10dpf full.tif": (1, 0.346, 0.994, [("10, 11 dpf", "c063.traces.traces", (803, 520, 111))]),
    "c057 psam-gal4 inj uas chr2 isl many cells.lsm": (0, 0.414, 1.0, [("11", "c057.traces.traces.traces", (716, 312, 84))]),
    "c065 psam gal4 inj uas cyt islet gret tan.lsm": (0, 0.621, 0.751, [
        ("12", "c065a.traces.traces", (674, 246, 84)), ("13", "c065b.traces.traces", (651, 264, 84)), ("14", "c065c.traces.traces", (768, 262, 89))]),
    "c075 islet and psam 3.tif": (0, 0.621, 1.494, [("15", "c075a.traces.traces", (421, 255, 57))]),
    "c075 islet and psam 3 8dpf.lsm": (1, 0.519, 1.49, [("15, 8 dpf", "c075a 8dpf.traces.traces", (714, 515, 59))]),
    "c076 islet and psam 4.lsm": (2, 0.554, 0.669, [("16", "c076a.traces.traces", (645, 345, 158)), ("17", "c076b.traces.traces", (570, 335, 135))]),
    "c081 islet and psam 8.lsm": (2, 0.461, 0.827, [("18 and 19", "c081.traces.traces", (609, 315, 100))]),
    "c081 islet and psam 8 8dpf.lsm": (2, 0.395, 1.49, [("18 and 19, 8 dpf", "c081 8dpf.traces.traces", (862, 395, 48))]),
    "c081 islet and psam 8 11dpf.lsm": (2, 0.519, 0.988, [("18 and 19, 11 dpf", "c081 11dpf.traces.traces.traces", (695, 480, 132))]),
    "c084 islet and psam 11.lsm": (2, 0.554, 1.5, [("20", "c084.traces.traces", (605, 370, 70))]),
    "c085 psam cytobow inj.lsm": (1, 0.692, 1.0, [("21", "c085.traces.traces", (492, 358, 133))]),
    "c086 psam cytobow inj.lsm": (1, 0.692, 1.0, [("22", "c086.traces.traces", (487, 265, 57))]),
    "c088 psam-gal4 and cyt inj islet.lsm": (1, 0.615, 1.0, [("23", "c088.traces.traces", (523, 243, 75))]),
    "c189 pSam inj islet 69.lsm": (2, 0.692, 0.988, [("26", "c189.traces", (493, 357, 57))]),
    "c272 PSAM INJ ISLET ATH5MRFP.tif": (1, 0.830, 1.068, [("27", "c272.traces", (375, 231, 62))]),
}


def _crossing(stack, um, dz, elbow, reach=((40, 110), (40, 40), (36, 36))):
    """The part of a raw stack (z, y, x) around the elbow: 40 um rostral to 110 um caudal, 40 um to each side, 36 um up and down."""
    box = []
    for at, size, (less, more), n in zip(elbow, (um, um, dz), reach, stack.shape[::-1]):
        box.append((max(0, round(at - less / size)), min(n, round(at + more / size) + 1)))
    (x0, x1), (y0, y1), (z0, z1) = box
    return {"stack": stack[z0:z1, y0:y1, x0:x1].copy(), "origin": np.array([x0, y0, z0]), "elbow": np.array(elbow),
            "size": np.array([um, um, dz]), "mean": float(stack.mean())}


def trace_in_crossing(crossing, paths):
    """The traced voxels (x, y, z) that fall in the cut-out, counted from its corner."""
    q = (np.vstack(paths) - crossing["origin"]).astype(int)
    return q[((q >= 0) & (q < crossing["stack"].shape[::-1])).all(1)]


def joined_level(crossing, paths, caudal=30, depth=8, side=15):
    """How bright the dimmest point is on the brightest way from the traced axon at the elbow to a plane `caudal` um behind it.

    Only voxels within `depth` um above or below and `side` um beside the elbow count. In units of the noise (scaled median
    absolute deviation) over the median of that box, after a light blur. Also the median level of the trace itself.
    """
    x, y, z = crossing["elbow"] - crossing["origin"]
    um, _, dz = crossing["size"]
    x0, x1 = max(0, round(x - 10 / um)), round(x + caudal / um) + 1
    y0, y1 = max(0, round(y - side / um)), round(y + side / um) + 1
    z0, z1 = max(0, round(z - depth / dz)), round(z + depth / dz) + 1
    v = gaussian_filter(crossing["stack"][z0:z1, y0:y1, x0:x1].astype(np.float32), (0.6, 0.8, 0.8))
    centre = np.median(v)
    v = (v - centre) / (1.4826 * np.median(np.abs(v - centre)) + 0.3)
    q = trace_in_crossing(crossing, paths) - [x0, y0, z0]
    q = q[((q >= 0) & (q < v.shape[::-1])).all(1) & (np.abs(q[:, 0] + x0 - x) * um < 10)]
    low, high = 0.0, 300.0
    for _ in range(14):
        middle = (low + high) / 2
        labels, _n = label(v > middle)
        joined = set(labels[q[:, 2], q[:, 1], q[:, 0]]) & set(np.unique(labels[:, :, -1])) - {0}
        low, high = (middle, high) if joined else (low, middle)
    return low, float(np.median(v[q[:, 2], q[:, 1], q[:, 0]]))


def slab(crossing, paths, above, below):
    """Largest value over a range of depth (um from the elbow, negative is a lower slice number), scaled for display, and the trace in it."""
    um, _, dz = crossing["size"]
    z = crossing["elbow"][2] - crossing["origin"][2]
    a, b = max(0, round(z + above / dz)), max(1, round(z + below / dz) + 1)
    v = gaussian_filter(crossing["stack"][a:b].astype(np.float32), (0.6, 0.7, 0.7)).max(0)
    low, high = np.percentile(v, [25, 99.3])
    q = trace_in_crossing(crossing, paths)
    q = q[(q[:, 2] >= a) & (q[:, 2] < b)]
    x, y = crossing["elbow"][:2] - crossing["origin"][:2]
    n, m = v.shape
    return np.clip((v - low) / (high - low + 1e-6), 0, 1) ** 0.6, (-x * um, (m - x) * um, (n - y) * um, -y * um), (q[:, :2] - [x, y]) * um


TRIAL_SECONDS = 5.02   # interval between trials, from the raw trial counter
LESION_VIEWS = ("130820b-pre", "130820b-MLFpre", "130829e-pre", "130821a-pre", "130821a-MLFpre")


def _lesion(name, member, tar, store):
    folder, base = name.split("/")[-2:]
    if folder in LESION_VIEWS and base.endswith("_0.tif"):
        data = tar.extractfile(member).read()
        stack = tifffile.TiffFile(io.BytesIO(data)).asarray()
        store.setdefault("stacks", {})[folder] = {"shape": stack.shape, "projection": stack.max(0)}
        return hashlib.md5(data).hexdigest()
    return None


def _cells(buffer):
    """processed.mat: per cell and age, the traced points, the soma and the motor nuclei (micrometres)."""
    out = []
    with h5py.File(buffer) as f:
        g = f["data"]
        for i in range(g["IV"].shape[0]):
            node = lambda k: f[g[k][i, 0]][()]
            for s, (iv, age) in enumerate(zip(node("IV").ravel(), node("age").ravel())):
                ids = f[node("ID").ravel()[s]][()].ravel()
                nuclei = f[node("centered").ravel()[s]][()]
                out.append({"cell": i + 1, "view": s, "nIV": int(iv), "age": int(age),
                            "trace": f[node("stackpts").ravel()[s]][()],
                            "soma": node("cell").reshape(-1, 3)[s],
                            "nIII_pts": nuclei[np.isin(ids, [1, 5])], "nIV_pts": nuclei[np.isin(ids, [2, 6])]})
    return out


def _trace_paths(data, names=("xd", "yd", "zd")):
    text = gzip.decompress(data) if data[:2] == b"\x1f\x8b" else data
    root = ET.fromstring(re.sub(rb"<!DOCTYPE.*?\]>", b"", text, flags=re.S))
    return [np.array([[float(p.get(c)) for c in names] for p in path.findall("point")])
            for path in root.findall("path") if path.find("point") is not None and path.find("point").get("xd")]


# ---------------------------------------------------------------- videos

def read_avi(f):
    """Green channel of an uncompressed 32-bit AVI, as (frames, height, width)."""
    head = f.read(32768)
    i = head.find(b"avih")
    h = struct.unpack("<14I", head[i + 8:i + 64])
    n, width, height = h[4], h[8], h[9]
    out, k = np.zeros((n, height, width), np.uint8), 0
    while k < n:
        chunk = f.read(8)
        if len(chunk) < 8:
            break
        kind, size = chunk[:4], struct.unpack("<I", chunk[4:])[0]
        if kind in (b"00db", b"00dc") and size == width * height * 4:
            out[k] = np.frombuffer(f.read(size), np.uint8).reshape(height, width, 4)[::-1, :, 1]
            k += 1
        elif kind in (b"LIST", b"RIFF"):
            f.read(4)
        else:
            f.read(size + (size & 1))
    return out[:k]


def image_rotation(frames, cy, cx, radii=np.arange(8, 17), nth=720, limit=30):
    """Rotation of the eye in the picture itself, degrees, counterclockwise on the screen positive.

    Independent of the tracker. A ring of the iris around (cy, cx) is unrolled into angle by radius and
    shifted along the angle until it best matches the video's median ring (circular cross-correlation).
    """
    angle = np.arange(nth) * 2 * np.pi / nth
    y, x = cy - radii[:, None] * np.sin(angle), cx + radii[:, None] * np.cos(angle)
    ring = np.array([map_coordinates(f.astype(np.float32), [y, x], order=1) for f in frames])
    ring -= ring.mean(2, keepdims=True)
    k = limit * nth // 360
    lags, spectrum = np.r_[0:k, -k:0], np.fft.rfft(ring, axis=2)
    reference = np.median(ring, 0)
    for _ in range(2):
        match = np.fft.irfft((spectrum * np.conj(np.fft.rfft(reference, axis=1))).sum(1), nth, axis=1)
        lag = lags[np.argmax(match[:, lags], 1)]
        reference = np.median([np.roll(r, -q, axis=1) for r, q in zip(ring, lag)], 0)
    return lag * 360 / nth


def rigid_shift(before, after, cy, cx, radius=19, steps=12):
    """Shift (rows, columns; pixels) and turn of the eye between two pictures, by least squares.

    The pixels within `radius` of the eye's centre are matched under a shift, a turn, a gain and an
    offset (Gauss-Newton), so that torsion is not read as a shift. The tracker's drawn box (250 and
    over) is left out. This attempt's own measure, tested in the notebook on known displacements.
    """
    y, x = np.mgrid[:before.shape[0], :before.shape[1]].astype(float)
    use = (np.hypot(y - cy, x - cx) <= radius) & (maximum_filter(np.maximum(before, after), 3) < 250)
    a, b = gaussian_filter(before.astype(float), 1), gaussian_filter(after.astype(float), 1)
    gy, gx = np.gradient(b)
    dy = dx = turn = 0.0
    for _ in range(steps):
        c, d = np.cos(turn), np.sin(turn)
        v, u = y[use] - cy, x[use] - cx
        at = [cy + dy + c * v + d * u, cx + dx + c * u - d * v]
        now, sy, sx = (map_coordinates(z, at, order=1, mode="nearest") for z in (b, gy, gx))
        design = np.stack([sy, sx, sy * (c * u - d * v) - sx * (d * u + c * v), -a[use], -np.ones(use.sum())], 1)
        move = np.linalg.lstsq(design, -now, rcond=None)[0]
        dy, dx, turn = dy + np.clip(move[0], -2, 2), dx + np.clip(move[1], -2, 2), turn + np.clip(move[2], -0.1, 0.1)
    return dy, dx, np.degrees(turn)


def flash_onsets(flash):
    """First frames of the flashes, at least 200 frames apart."""
    threshold = max(4 * 1.48 * np.median(np.abs(flash)), 0.3 * np.percentile(flash, 99.7))
    on = np.flatnonzero((flash[1:] > threshold) & (flash[:-1] <= threshold)) + 1
    return [k for i, k in enumerate(on) if i == 0 or k - on[i - 1] > 200], threshold


def eye_track(frames):
    """Vertical position of the eye in every frame, and the light flash (this attempt's own measures).

    The tracker drew its template box on the saved frames in saturated pixels (250 and over). `box` is
    the mean row of those pixels within 38 pixels of the box's median centre; `iris` the brightness
    weighted mean row (and `iris_x` column) of the eye's pixels above their 70th percentile, box pixels
    left out. `flash` is the mean brightness to the right of the eye, less its running median.
    `centre` is the box's median centre. `turn` is the rotation of the picture (`image_rotation`).
    `rigid` holds, for each flash, the `rigid_shift` of the mean picture of the 200 ms after it, and of
    each 50 ms over 2 s, from the mean picture of the 200 ms before.
    """
    n, height, width = frames.shape
    y, x = np.mgrid[:height, :width]
    sat = frames >= 250
    some = sat[::50].reshape(-1, height * width).astype(float)
    count = some.sum(1).clip(1)
    if some.sum() == 0:
        return {"frames": n, "box": None}
    cy, cx = np.median(some @ y.ravel() / count), np.median(some @ x.ravel() / count)
    near = np.zeros((height, width), bool)
    near[max(0, int(cy) - 38):int(cy) + 38, max(0, int(cx) - 38):int(cx) + 38] = True
    box = ((sat & near).reshape(n, -1) @ y.ravel().astype(float)) / (sat & near).sum((1, 2)).clip(1)
    side = frames[:, :, min(int(cx) + 40, width - 2):].reshape(n, -1).mean(1).astype(float)
    flash = side - np.array([np.median(side[max(0, i - 150):i + 150]) for i in range(n)])
    iris, iris_x = np.zeros(n), np.zeros(n)
    for s in range(0, n, 500):
        part, o = frames[s:s + 500].astype(np.float32), sat[s:s + 500]
        wide = o.copy()
        wide[:, 1:] |= o[:, :-1]; wide[:, :-1] |= o[:, 1:]
        wide[:, :, 1:] |= o[:, :, :-1]; wide[:, :, :-1] |= o[:, :, 1:]
        w = np.clip(part - np.percentile(part[:, near], 70), 0, None) * near * ~wide
        total = w.sum((1, 2))
        iris[s:s + 500], iris_x[s:s + 500] = (w * y).sum((1, 2)) / total, (w * x).sum((1, 2)) / total
    out = {"frames": n, "box": box, "iris": iris, "iris_x": iris_x, "flash": flash, "centre": (cy, cx),
           "still": np.median(frames[:200], 0)}
    on, threshold = flash_onsets(flash)
    if len(on) < 3:
        return out
    fps = np.median(np.diff(on)) / TRIAL_SECONDS
    short, part, rigid = int(0.2 * fps), fps / 20, []
    for k in on:
        if k - short < 0 or k + int(2 * fps) >= n:
            continue
        before = frames[k - short:k].mean(0)
        course = [rigid_shift(before, frames[k + 1 + int(q * part):k + 1 + int((q + 1) * part)].mean(0), cy, cx) for q in range(40)]
        rigid.append((rigid_shift(before, frames[k + 1:k + 1 + short].mean(0), cy, cx), np.array(course)))
    lit = [np.argmax(flash[k:k + 200] <= threshold) / fps for k in on]
    return {**out, "rigid": rigid, "turn": image_rotation(frames, cy, cx), "flash_s": float(np.median(lit))}


def video_displacement(v, um_per_pixel=6.0, interval=TRIAL_SECONDS):
    """Median displacement after a flash, micrometres, up positive. The frame rate is not in the files'
    headers in usable form; it is taken from the median number of frames between flashes and the
    interval between trials (5.02 s, raw trial counter)."""
    if v["box"] is None:
        return None
    on, _ = flash_onsets(v["flash"])
    if len(on) < 3:
        return None
    fps = np.median(np.diff(on)) / interval
    short, long, rows, turns = int(0.2 * fps), int(2 * fps), [], []
    for k in on:
        if k - short < 0 or k + long >= v["frames"]:
            continue
        row = []
        for key, sign in (("box", -1), ("iris", -1), ("iris_x", 1)):
            z = v[key]
            z0 = np.median(z[k - short:k])
            q = z[k + 1:k + 1 + long] - z0
            row += [sign * um_per_pixel * (np.median(z[k + 1:k + 1 + short]) - z0),
                    sign * um_per_pixel * q[np.argmax(np.abs(q))]]
        rows.append(row)
        turns.append(np.median(v["turn"][k + 1:k + 1 + short]) - np.median(v["turn"][k - short:k]))
    names = ["box_200ms", "box_peak2s", "iris_200ms", "iris_peak2s", "horizontal_200ms", "horizontal_peak2s"]
    out = dict(zip(names, np.median(rows, 0)), flashes=len(rows), fps=fps, flash_s=v["flash_s"], turn_ccw=np.median(turns))
    for axis, name, sign in ((0, "rigid", -1), (1, "rigid_x", 1)):
        out[name + "_200ms"] = sign * um_per_pixel * np.median([a[axis] for a, _ in v["rigid"]])
        out[name + "_peak2s"] = sign * um_per_pixel * np.median([_extreme(c[:, axis]) for _, c in v["rigid"]])
    return out


def made_up_video(still, down=0.0, right=0.0, clockwise=0.0, flashes=6, fps=100, seed=0):
    """A video of a still picture whose eye moves by known amounts (pixels, degrees) at each flash, to test
    the measures. The movement lasts 1 s. The picture gets pixel noise (fixed seed) and a flash of 100 ms."""
    rng, gap = np.random.default_rng(seed), int(TRIAL_SECONDS * fps)
    cy, cx = np.argwhere(still >= 250).mean(0)
    y, x = np.mgrid[:still.shape[0], :still.shape[1]].astype(float)
    c, d = np.cos(np.radians(clockwise)), np.sin(np.radians(clockwise))
    v, u = y - cy - down, x - cx - right
    moved = map_coordinates(still, [cy + c * v - d * u, cx + c * u + d * v], order=1, mode="nearest")
    out = np.zeros((gap * (flashes + 1), *still.shape), np.uint8)
    for i in range(len(out)):
        since = i % gap if i >= gap else gap
        picture = (moved if since < fps else still) + (12 * (x > cx + 40) if since < fps // 10 else 0)
        out[i] = np.clip(picture + np.where(picture < 245, rng.normal(0, 2, still.shape), 0), 0, 255)
    return out


# ---------------------------------------------------------------- statistics

def mad(x):
    x = np.asarray(x, float)
    return float(np.nanmedian(np.abs(x - np.nanmedian(x))))


def signed_rank(x):
    """Two-sided signed rank p; exact when there are no ties or zeros (scipy's rule)."""
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    return float(stats.wilcoxon(x).pvalue) if len(x) and np.any(x != 0) else 1.0


def rank_sum(x, y):
    """Two-sided rank sum (Mann-Whitney) p; exact for small samples without ties (scipy's rule)."""
    return float(stats.mannwhitneyu(x, y, alternative="two-sided").pvalue)


# ---------------------------------------------------------------- tilts

def step_gains(rec, cutoff=3, window=(0.375, 1.0), gate=False, denominator=35.0, steps=range(1, 25), clean=None,
               signed=False):
    """Gain of each step phase: peak eye speed away from zero of the mean response, over 35 deg/s.

    `rejected` marks the authors' exclusions. The eye's angle is made positive by its absolute value
    per step phase (both directions then rise when the eye follows the table), as in the deposited code.
    `window` is in s after step onset. `gate` sets trials without a significant response (`respsig`)
    to zero, as the deposited code does. `clean` (deg) drops trials with a jump larger than it between
    samples 25 ms apart. `denominator` 'table' divides by the measured peak table speed of the step.
    The absolute value gives an eye that moves the wrong way the same gain as one that counters the
    step. `signed` takes the velocity in the direction that counters it (COUNTER) in its place.
    """
    b, a = signal.butter(4, cutoff / 100)
    phase = np.asarray(rec["stepPhase"]).astype(int)
    k = len(phase)
    pos, bad = rec["posSteps"][:k], np.asarray(rec["rejected"])[:k].astype(bool)
    bad = bad | ~np.isfinite(pos).all(1)
    if clean:
        bad = bad | (np.abs(pos[:, 5:] - pos[:, :-5]).max(1) > clean)
    # Samples of the differentiated trace within the window, with T_STEP = 0 at step onset.
    t = T_STEP[1:]
    inside = (t >= window[0] - 1e-9) & (t <= window[1] + 1e-9)
    out = []
    for s in steps:
        rows = np.flatnonzero((phase == s) & ~bad)
        if not len(rows):
            out.append(np.nan)
            continue
        v = np.diff(COUNTER[s - 1] * pos[rows] if signed else np.abs(pos[rows]), axis=1) * 200
        v = signal.filtfilt(b, a, np.pad(v, ((0, 0), (100, 100))), axis=1)[:, 100:-100]
        if gate:
            v = v * np.asarray(rec["respsig"])[rows][:, None]
        d = np.abs(rec["table"][s - 1]).max() if denominator == "table" else denominator
        out.append(v.mean(0)[inside].max() / d)
    return np.array(out)


def steady_range(rec, seconds=2.0):
    """Most eccentric nose-up less nose-down steady state: mean position over the step's last `seconds`.
    `posSteps` is relative to the position before the step, so each trial's `eyeOffset` is added back."""
    phase = np.asarray(rec["stepPhase"]).astype(int)
    k = len(phase)
    pos, bad = rec["posSteps"][:k], np.asarray(rec["rejected"])[:k].astype(bool)
    bad = bad | ~np.isfinite(pos).all(1)
    pos = pos + np.asarray(rec["eyeOffset"])[:k, None]
    last = T_STEP >= T_STEP[-1] - seconds
    means = [pos[(phase == s) & ~bad][:, last].mean() for s in range(1, 25) if np.any((phase == s) & ~bad)]
    return float(np.max(means) - np.min(means))


# ---------------------------------------------------------------- light

def fish_time(fish):
    """Allowed by the sample counts: 261 samples at 50 Hz (fish 1 to 18), 1041 at 200 Hz (others)."""
    n = next(r.shape[1] for r in fish["resp"] if r is not None)
    return -0.2 + np.arange(n) * (0.02 if n < 500 else 0.005)


def _extreme(x):
    return float(x[np.argmax(np.abs(x))])


def light_response(trials, t, shift=0.0):
    """Response measures of one fish to one stimulus. Positive is eyes-down. `shift` moves time zero.

    `speed` is the peak eye velocity of the fish's mean trace over the first 2 s, filtered as for the
    tilts (4-pole, 3 Hz, forwards and backwards); `speed_once` runs the filter forwards only and
    `speed_5hz` uses the deposited code's 5 Hz; `speed_raw` is not filtered."""
    t = t - shift
    after, before = (t > 1e-9) & (t <= 0.2 + 1e-9), (t < -1e-9) & (t >= -0.2 - 1e-9)
    long = (t > 1e-9) & (t <= 2 + 1e-9)
    mean = trials.mean(0) - trials.mean(0)[before].mean()
    middle = np.median(trials, 0)
    m1, m0 = np.median(trials[:, after], 1), np.median(trials[:, before], 1)
    single = [_extreme(r[long] - np.median(r[before])) for r in trials]
    dt = t[1] - t[0]
    v, inside = np.diff(mean) / dt, long[1:]
    (b, a), (b5, a5) = signal.butter(4, 3 / (0.5 / dt)), signal.butter(4, 5 / (0.5 / dt))
    return {"n": len(trials), "peak": _extreme(mean[long]), "peak_pos": float(mean[long].max()),
            "peak_trials": float(np.median(single)), "peak_200ms": _extreme(middle[after]),
            "d": float(np.median(m1 - m0)), "p_signed_rank": signed_rank(m1 - m0),
            "p_rank_sum": rank_sum(m1, m0), "speed": _extreme(signal.filtfilt(b, a, v)[inside]), "speed_raw": _extreme(v[inside]),
            "speed_once": _extreme(signal.lfilter(b, a, v)[inside]),
            "speed_5hz": _extreme(signal.filtfilt(b5, a5, v)[inside]),
            "t_peak": float(t[long][np.argmax(np.abs(mean[long]))])}


def light_trials(rec):
    """Accepted trials of a light recording in the behaviour archive."""
    x = rec["rawdata"]
    keep = ~np.asarray(rec["rejected"])[:len(x)].astype(bool) & np.isfinite(x).all(1)
    return x[keep]


def mlf_ratio(image, box):
    """Mean brightness of the two MLF branches (outer thirds of the box) over the gap between them
    (middle third, its first 20/150 of columns), as laid out in the deposited crunchChr2.m."""
    x, y, w, h = (int(v) for v in box)
    roi = image[y:y + h, x:x + w].astype(float)
    a, b = round(roi.shape[0] / 3), round(2 * roi.shape[0] / 3)
    gap = roi[a:b, :round(20 * roi.shape[1] / 150)]
    return (roi[:a].mean() + roi[b:].mean()) / 2 / gap.mean()


# ---------------------------------------------------------------- model

SIZES = (30, 42, 70, 105, 140, 168, 180)
INPUTS = tuple(range(2, 31))


@njit(cache=False)
def _refractory(s, dead):
    rows, n = s.shape
    for i in range(rows):
        j = 0
        while j < n:
            if s[i, j]:
                for k in range(j + 1, min(j + 1 + dead, n)):
                    s[i, k] = 0
                j += dead + 1
            else:
                j += 1
    return s


@njit(cache=False)
def _convolve(s, decay, length):
    """Sum of decaying exponentials; `length` samples long, or endless when length is 0."""
    rows, n = s.shape
    out = np.zeros((rows, n), np.float32)
    tail = decay ** length if length else 0.0
    for i in range(rows):
        a = 0.0
        for j in range(n):
            a = a * decay + s[i, j]
            if length and j >= length:
                a -= tail * s[i, j - length]
            out[i, j] = a
    return out


@njit(cache=False)
def _pool(x, subsets, threshold):
    m, c = subsets.shape
    n = x.shape[1]
    out = np.zeros((m, n), np.uint8)
    for i in range(m):
        total = np.zeros(n, np.float32)
        for q in range(c):
            total += x[subsets[i, q]]
        for j in range(n):
            out[i, j] = total[j] > threshold
    return out


def _r2(a, b):
    return np.corrcoef(a, b)[0, 1] ** 2 if a.std() > 0 and b.std() > 0 else np.nan


def _pair_corr(spikes, width):
    n = spikes.shape[1] // width * width
    x = spikes[:, :n].reshape(len(spikes), -1, width).sum(2).astype(np.float32)
    x = x[x.std(1) > 0]
    if len(x) < 2:
        return np.nan
    z = (x - x.mean(1, keepdims=True)) / x.std(1, keepdims=True)
    k = len(z)
    return float(((z.sum(0) ** 2).mean() - k * 1.0) / (k * (k - 1)))


@njit(cache=False)
def _summed(x, subsets):
    m, c = subsets.shape
    out = np.zeros((m, x.shape[1]), np.float32)
    for i in range(m):
        for q in range(c):
            out[i] += x[subsets[i, q]]
    return out


def simulate(rate, positive, size, inputs, rng, tau_ms=1.5, threshold="larger", basal_pre=0.0, basal_post=0.0,
             pairs=False, quantile_of="population"):
    """One run of the paper's model (Methods, Model): returns the measures the claims use.

    rate: spikes/s at 1 kHz; positive: samples where the rate function is positive (before basal
    activity). basal_pre, a fraction of the peak rate, is added to the rate. basal_post adds random
    spikes to the postsynaptic neurons, at that fraction of their mean peak rate in 10 ms bins.
    `pairs` also computes the pairwise correlations. The 95th percentile is taken over the run, with
    `quantile_of` "population" of the input averaged over the population times the number of inputs, as
    in modelpSam2.m. The claims file words it as the percentile of the summed input (MODEL-THRESHOLD),
    which is "summed" when each postsynaptic neuron has the percentile of its own input, and "pooled" when
    one percentile is taken over the inputs of all 80.
    """
    basal_pre = basal_pre * rate.max()
    n = len(rate)
    spikes = _refractory((rng.random((size, n)) < (rate + basal_pre) * 1e-3).astype(np.uint8), 2)
    trace = _convolve(spikes, np.exp(-1 / tau_ms), 10 if tau_ms < 100 else 0)
    subsets = np.argsort(rng.random((80, size)), axis=1)[:, :inputs]
    pick = max if threshold == "larger" else min
    if quantile_of == "population":
        out = _pool(trace, subsets, pick(1.8, np.quantile(trace.mean(0) * inputs, 0.95)))
    else:
        total = _summed(trace, subsets)
        level = np.array([pick(1.8, q) for q in np.quantile(total, 0.95, axis=1)]) if quantile_of == "summed" else np.full(80, pick(1.8, np.quantile(total, 0.95)))
        out = (total > level[:, None]).astype(np.uint8)
    out = _refractory(out, 2)
    if basal_post:
        peak = 1000 * out.mean(0)[:n // 10 * 10].reshape(-1, 10).mean(1).max()
        out |= (rng.random(out.shape) < basal_post * peak * 1e-3).astype(np.uint8)
        out = _refractory(out, 2)
    total = out.sum(0).astype(float)
    k = n // 10 * 10
    ten = lambda z: z[:k].reshape(-1, 10).mean(1)
    pos10 = positive[:k].reshape(-1, 10).mean(1) > 0.5
    return (1000 * out[:, positive].sum() / 80 / positive.sum(), _r2(rate[positive], total[positive]),
            _r2(rate, total), _r2(ten(rate)[pos10], ten(total)[pos10]), _r2(ten(rate), ten(total)),
            *((_pair_corr(out, 10), _pair_corr(out, 1)) if pairs else (np.nan, np.nan)))


MEASURES = ("output", "r2_step_1ms", "r2_all_1ms", "r2_step_10ms", "r2_all_10ms", "corr_10ms", "corr_1ms")


def raised_cosine(peak=35.0):
    """MODEL-PROFILE (b): 1 s raised cosine of the given peak, 0.25 s of rest on each side (standard choice)."""
    t = np.arange(1500) / 1000 - 0.25
    return np.where((t > 0) & (t < 1), peak * 0.5 * (1 - np.cos(2 * np.pi * t)), 0.0)


def model_grid(args):
    """Mean of each measure over `repeats` runs, for every population size and number of inputs."""
    velocity, scale, options, seed, repeats = args
    warnings.filterwarnings("ignore")
    rate = np.clip(velocity, 0, None) * scale
    positive = velocity > 0
    rng = np.random.default_rng(seed)
    out = np.zeros((len(SIZES), len(INPUTS), len(MEASURES)))
    for i, size in enumerate(SIZES):
        for j, inputs in enumerate(INPUTS):
            runs = np.array([simulate(rate, positive, size, inputs, rng, **options) for _ in range(repeats)])
            out[i, j] = np.nanmean(runs, 0)
    return out


def run_grids(jobs):
    """Run model_grid for a dict of jobs in four processes."""
    simulate(np.full(100, 50.0), np.ones(100, bool), 30, 5, np.random.default_rng(0), pairs=True)  # compile once
    with ProcessPoolExecutor(4, mp_context=get_context("fork")) as pool:
        return dict(zip(jobs, pool.map(model_grid, jobs.values())))


def encodes_better(r2):
    """The rule of fig8d-larger-population-encodes-better on a sizes by inputs table of R squared."""
    by_size = np.nanmean(r2, 1)
    rho, p = stats.spearmanr(SIZES, by_size)
    wins = int(np.sum(r2[-1] > r2[0]))
    growth, more = bool(rho > 0 and p < 0.05), wins > len(INPUTS) / 2
    verdict = "reproduced" if growth and more else "partially" if more else "not"
    return {"r2_30": by_size[0], "r2_180": by_size[-1], "rho": rho, "p": p, "wins": wins, "verdict": verdict}


# ---------------------------------------------------------------- side views (swim bladder)

def last_side_view(side, filename, hours=1.5):
    """The side view image taken last before a recording: (name, minutes before) or None. File names are times."""
    when = lambda s: pd.to_datetime(s[:15], format="%y%m%d %H.%M.%S")
    before = [(when(filename) - when(k)).total_seconds() / 60 for k in side]
    early = [(m, k) for m, k in zip(before, side) if 0 <= m <= 60 * hours]
    return (min(early)[1], min(early)[0]) if early else None


def bladder_contrast(image):
    """Where the swim bladder shows in a side view (this attempt's own measure, used beside the picture).

    Local contrast is the standard deviation of brightness within a Gaussian of 8 pixels. The eye is its
    largest value; the bladder is the largest value 120 to 330 pixels towards the tail, within 60 pixels
    in height. `ratio` divides it by the median local contrast of that same strip.
    """
    from scipy.ndimage import gaussian_filter
    x = image.astype(float)
    m = gaussian_filter(x, 8)
    c = np.sqrt(np.clip(gaussian_filter(x * x, 8) - m * m, 0, None))
    ey, ex = np.unravel_index(np.argmax(c), c.shape)
    y0, x0 = max(0, ey - 60), min(ex + 120, x.shape[1] - 60)
    strip = c[y0:ey + 60, x0:min(ex + 330, x.shape[1] - 10)]
    by, bx = np.unravel_index(np.argmax(strip), strip.shape)
    return {"eye": (int(ex), int(ey)), "bladder": (int(bx + x0), int(by + y0)),
            "ratio": float(strip.max() / np.median(strip)), "contrast": float(strip.max())}
