"""Streaming access to the NWB files of EBRAINS 6B00-3N8, version v1.

Lensjo et al. (2025), Sci. Adv. 11, eadu9800 (preprint doi:10.1101/2024.10.28.620563).
Files are read anonymously through the EBRAINS data proxy with fsspec, into memory only. An HDF5
file is opened once to learn where its arrays lie (`index_files`, in parallel processes, because
HDF5 reads its metadata in many small steps); the arrays are then fetched as byte ranges, many at a
time, and decompressed here (`Reader.array`).
"""

from __future__ import annotations

import io
import json
import re
import threading
import time
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import fsspec
import h5py
import numpy as np

DATASET = "EBRAINS:6B00-3N8"
DATASET_VERSION = "v1"
KG_ID = "8f36d73a-befc-4aa5-b501-fc546e723f30"   # the version's Knowledge Graph id: pins v1
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
NAME = re.compile(r"sub-(\w+)/ses-\w+_(\d+)_day-(\d+)/.*run-(\d+)_(\w+)\.nwb")

ROI = "processing/ophys/{}/RoiResponseSeries/data"
SEG = "processing/ophys/ImageSegmentation/PlaneSegmentation/"


def _cat(url: str) -> bytes:
    """One whole object. The proxy drops connections now and then: retried, and an error in the end."""
    for attempt in range(6):
        try:
            return fsspec.filesystem("https").cat_file(url)
        except Exception as e:
            error = e
            time.sleep(2 * (attempt + 1))
    raise OSError(f"{url}: {error!r}")


def list_files() -> list[dict]:
    """Every file of the dataset version: name and bytes."""
    return [{"name": o["name"], "bytes": o["bytes"]} for o in json.loads(_cat(f"{BASE}?limit=500"))["objects"]]


def nwb_files(files=None) -> list[dict]:
    """The NWB files with subject, date, day and run read from their names."""
    out = []
    for f in files or list_files():
        m = NAME.search(f["name"])
        if m:
            out.append({**f, "subject": m[1], "date": m[2], "day": int(m[3]), "run": int(m[4]),
                        "kind": "ecephys" if "ecephys" in f["name"] else "ophys"})
    return out


def read_bytes(name: str) -> io.BytesIO:
    return io.BytesIO(_cat(f"{BASE}/{name}"))


def _text(x):
    return x.decode() if isinstance(x, bytes) else x


def _unshuffle(b: bytes, itemsize: int) -> bytes:
    """Undo HDF5's shuffle filter; bytes beyond a whole number of items were left in place."""
    n = len(b) // itemsize * itemsize
    return np.frombuffer(b, np.uint8, n).reshape(itemsize, -1).T.tobytes() + b[n:]


def _where(ds) -> dict:
    """Shape, type and byte ranges of one HDF5 array."""
    d = {"shape": ds.shape, "dtype": ds.dtype.str if ds.dtype.names is None else ds.dtype.descr}
    if ds.chunks is None:
        d["offset"] = ds.id.get_offset()
        return d
    plist = ds.id.get_create_plist()
    # Filters in the order they were applied on writing (1 gzip, 2 shuffle). These files shuffle the
    # bytes after compressing them, the reverse of the usual order.
    d["filters"] = [plist.get_filter(i)[0] for i in range(plist.get_nfilters())]
    assert set(d["filters"]) <= {1, 2}
    d["chunk"] = ds.chunks
    d["chunks"] = [(c.chunk_offset, c.byte_offset, c.size) for c in
                   (ds.id.get_chunk_info(i) for i in range(ds.id.get_num_chunks()))]
    return d


def _index_one(f: dict) -> dict:
    error = None
    for _ in range(4):      # a dropped connection is retried; a file that never opens is an error
        try:
            fs = fsspec.filesystem("https", skip_instance_cache=True)
            with fs.open(f"{BASE}/{f['name']}", block_size=2**20, cache_type="blockcache") as fo, \
                    h5py.File(fo, "r") as h:
                out = dict(f, description=_text(h["session_description"][()]),
                           subject_description=_text(h["general/subject/description"][()]),
                           arrays={})
                out["injection"] = re.search(r"injection: *(\w+)", out["description"])[1]
                for name, g in h["acquisition"].items():
                    out["arrays"][name] = _where(g["data"])
                    if "timestamps" in g:
                        out["arrays"][name + "/t"] = _where(g["timestamps"])
                    else:
                        out["rate"] = float(g["starting_time"].attrs["rate"])
                        out["conversion"] = float(g["data"].attrs["conversion"])
                        out["location"] = [_text(x) for x in
                                           h["general/extracellular_ephys/electrodes/location"][()]]
                if f["kind"] == "ophys":
                    out["imaging_rate"] = float(h["general/optophysiology/ImagingPlane/imaging_rate"][()])
                    out["indicator"] = _text(h["general/optophysiology/ImagingPlane/indicator"][()])
                    for k in ("CellFluorescence", "NeuropilFluorescence", "DeconvolvedFluorescence"):
                        out["arrays"][k] = _where(h[ROI.format(k)])
                    out["arrays"]["pixel_mask"] = _where(h[SEG + "pixel_mask"])
                    out["arrays"]["pixel_mask_index"] = _where(h[SEG + "pixel_mask_index"])
                    out["arrays"]["mean_image"] = _where(
                        h["processing/ophys/FovProjectionImages/MeanProjectionImage"])
                    if "intervals/Trials" in h:
                        t = h["intervals/Trials"]
                        out["trials"] = {"start": t["start_time"][()], "stop": t["stop_time"][()],
                                         "type": np.array([_text(x) for x in t["trial_type"][()]])}
                return out
        except (OSError, RuntimeError, KeyError) as e:
            if isinstance(e, KeyError):
                raise
            error = e
        except Exception as e:      # aiohttp's connection errors
            error = e
    raise OSError(f"{f['name']}: {error!r}")


def index_files(files: list[dict], processes: int = 24) -> list[dict]:
    """Open each file and record its text, trial table and where its arrays lie."""
    with ProcessPoolExecutor(processes) as ex:
        return list(ex.map(_index_one, files))


class Reader:
    """Fetch arrays of indexed files as byte ranges."""

    PART = 8_000_000

    def __init__(self, connections: int = 24):
        self.fs = fsspec.filesystem("https")
        self.connections = connections
        self.pool = ThreadPoolExecutor(6)
        self.bytes = 0
        self.lock = threading.Lock()

    def map(self, fn, files: list[dict], workers: int = 8) -> list:
        """fn(reader, file) for many small files at a time, in the order given."""
        with ThreadPoolExecutor(workers) as ex:
            return list(ex.map(lambda f: fn(self, f), files))

    def _get(self, name, ranges):
        url = f"{BASE}/{name}"
        out, todo = [None] * len(ranges), list(range(len(ranges)))
        for attempt in range(8):        # dropped connections are retried; anything else missing fails
            got = self.fs.cat_ranges([url] * len(todo), [ranges[i][0] for i in todo],
                                     [ranges[i][1] for i in todo], batch_size=self.connections,
                                     on_error="return")
            for i, g in zip(todo, got):
                if isinstance(g, bytes) and len(g) == ranges[i][1] - ranges[i][0]:
                    out[i] = g
            todo = [i for i in todo if out[i] is None]
            if not todo:
                with self.lock:
                    self.bytes += sum(map(len, out))
                return out
            time.sleep(2 * (attempt + 1))
        raise OSError(f"{name}: {len(todo)} byte ranges could not be read, last answer {got[-1]!r:.200}")

    def array(self, f: dict, key: str, rows=None) -> np.ndarray:
        """One array. `rows` (start, stop) takes part of the first axis of a contiguous array."""
        w = f["arrays"][key]
        dtype = np.dtype([tuple(x) for x in w["dtype"]] if isinstance(w["dtype"], list) else w["dtype"])
        shape = tuple(w["shape"])
        if "offset" in w:
            a, n = w["offset"], int(np.prod(shape)) * dtype.itemsize
            if rows is not None:
                step = n // shape[0]
                a, n, shape = a + rows[0] * step, (rows[1] - rows[0]) * step, (rows[1] - rows[0],) + shape[1:]
            parts = self._get(f["name"], [(a + i, a + min(i + self.PART, n)) for i in range(0, n, self.PART)])
            return np.frombuffer(b"".join(parts), dtype).reshape(shape)
        out = np.zeros(shape, dtype)
        chunks = sorted(w["chunks"], key=lambda c: c[1])
        groups, cur = [], [chunks[0]]
        for c in chunks[1:]:          # neighbouring chunks travel in one request
            if c[1] - (cur[-1][1] + cur[-1][2]) < 65536 and c[1] + c[2] - cur[0][1] < self.PART:
                cur.append(c)
            else:
                groups.append(cur)
                cur = [c]
        groups.append(cur)
        got = self._get(f["name"], [(g[0][1], g[-1][1] + g[-1][2]) for g in groups])

        def put(args):
            g, raw = args
            for (off, start, size) in g:
                b = raw[start - g[0][1]: start - g[0][1] + size]
                for code in reversed(w["filters"]):
                    b = zlib.decompress(b) if code == 1 else _unshuffle(b, dtype.itemsize)
                block = np.frombuffer(b, dtype).reshape(w["chunk"])
                sel = tuple(slice(o, min(o + c, s)) for o, c, s in zip(off, w["chunk"], shape))
                out[sel] = block[tuple(slice(0, s.stop - s.start) for s in sel)]
        list(self.pool.map(put, zip(groups, got)))
        return out
