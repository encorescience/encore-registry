"""Lazy, safe reading of the processed recordings of Dunn et al. (2025) from Zenodo record 17353307.

The record holds one pickle per recording, 19 to 210 MB each (4.4 GB together), of the lab's
`wbliveDataClass` object. Only a few MB of each are needed: the metadata (stimulation list, command
states, precomputed derivatives), the neuron labels and dF/F. `extract` runs the pickle
through a restricted unpickler that never imports or calls anything the file names (a pickle can run
code), fetches the file in byte ranges, skips every large block of bytes, and stops at the raw
quantification table. Blocks that are wanted (dF/F) are then fetched on their own.
"""
import io
import pickle
import threading
import time
import zipfile
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
import requests

RECORD = "17353307"  # a Zenodo record id pins a version
URL = f"https://zenodo.org/api/records/{RECORD}/files/%s/content"
API = f"https://zenodo.org/api/records/{RECORD}"
_local = threading.local()
bytes_read = [0]


def fetch_range(name, start, stop, tries=25):
    """Bytes start to stop of a file in the record, with retries (Zenodo limits request rates)."""
    if not hasattr(_local, "s"):
        _local.s = requests.Session()
    for k in range(tries):
        wait = 1.0 * (k + 1)
        try:
            r = _local.s.get(URL % name, headers={"Range": f"bytes={start}-{stop - 1}"}, timeout=(20, 60))
            if r.status_code == 206 and len(r.content) == stop - start:
                bytes_read[0] += len(r.content)
                return r.content
            wait = float(r.headers.get("retry-after", wait))
        except (requests.RequestException, ValueError):
            _local.s = requests.Session()
        time.sleep(min(wait, 60))
    raise IOError(f"could not read {name} {start}-{stop}")


class RangeFile(io.RawIOBase):
    """A seekable read-only file over HTTP ranges, with a block cache."""

    def __init__(self, name, size, block=4 * 2**20):
        self.name_, self.size, self.block, self.pos, self.cache = name, size, block, 0, {}

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, o, whence=0):
        self.pos = o if whence == 0 else (self.pos + o if whence == 1 else self.size + o)
        return self.pos

    def _get(self, i):
        if i not in self.cache:
            self.cache[i] = fetch_range(self.name_, i * self.block, min(self.size, (i + 1) * self.block))
        return self.cache[i]

    def read(self, n=-1):
        n = self.size - self.pos if n is None or n < 0 else n
        end, out = min(self.size, self.pos + n), []
        while self.pos < end:
            i = self.pos // self.block
            a = self.pos - i * self.block
            k = min(end - self.pos, self.block - a)
            out.append(self._get(i)[a:a + k])
            self.pos += k
        return b"".join(out)

    def readinto(self, b):
        d = self.read(len(b))
        b[:len(d)] = d
        return len(d)

    def readline(self, *a):
        out = b""
        while not out.endswith(b"\n"):
            c = self.read(1)
            if not c:
                break
            out += c
        return out


class _Blob:
    """A block of bytes left in the file: where it is and how long."""

    def __init__(self, start, n):
        self.start, self.n = start, n

    def __len__(self):
        return self.n


class _Obj:
    """Stands for any object the pickle builds. Nothing named in the file is imported or called."""

    def __init__(self, *a, **k):
        self.args, self.state = a, None

    def __setstate__(self, s):
        self.state = s


class _Stop(Exception):
    pass


class _Lazy(pickle._Unpickler):
    dispatch = dict(pickle._Unpickler.dispatch)

    def __init__(self, f, stop_key, big):
        super().__init__(f)
        self.f, self.stop_key, self.big = f, stop_key, big

    def find_class(self, module, name):
        return type(name, (_Obj,), {"module": module, "__new__": lambda c, *a, **k: object.__new__(c)})

    def _bytes(self, n):
        if n > self.big and self._unframer.current_frame is None:
            self.append(_Blob(self.f.tell(), n))
            self.f.seek(n, 1)
        else:
            self.append(self.read(n))

    def load_binbytes(self):
        self._bytes(int.from_bytes(self.read(4), "little"))

    def load_binbytes8(self):
        self._bytes(int.from_bytes(self.read(8), "little"))

    def _text(self, n):
        s = str(self.read(n), "utf-8", "surrogatepass")
        if s == self.stop_key and self.stack and isinstance(self.stack[0], str) and self.stack[0] == "fname_root":
            if any(isinstance(x, str) and x == "dff" for x in self.stack[0::2]):
                raise _Stop
        self.append(s)

    def load_binunicode(self):
        self._text(int.from_bytes(self.read(4), "little"))

    def load_short_binunicode(self):
        self._text(self.read(1)[0])

    dispatch[pickle.BINBYTES[0]] = load_binbytes
    dispatch[pickle.BINBYTES8[0]] = load_binbytes8
    dispatch[pickle.BINUNICODE[0]] = load_binunicode
    dispatch[pickle.SHORT_BINUNICODE[0]] = load_short_binunicode


def to_array(o, name):
    """The numpy array behind a stubbed ndarray, fetching its bytes when they were skipped."""
    _, shape, dt, fortran, raw = o.state
    if isinstance(raw, list):
        return np.array([x if isinstance(x, str) else np.nan for x in raw], object).reshape(shape)
    if isinstance(raw, _Blob):
        raw = fetch_range(name, raw.start, raw.start + raw.n)
    code = dt.args[0]
    order = dt.state[1] if dt.state and dt.state[1] in "<>" else "<"
    return np.frombuffer(raw, np.dtype(order + code)).reshape(shape, order="F" if fortran else "C").copy()


def read_attributes(name, size, stop_key="wbstruct", big=50_000):
    """The attributes of the recording object before `stop_key`, large arrays left unread."""
    f = RangeFile(name, size)
    u = _Lazy(f, stop_key, big)
    try:
        o = u.load()
        return o.state if isinstance(o.state, dict) else o.__dict__
    except _Stop:
        s = u.stack
        return dict(zip(s[0::2], s[1::2]))


# ---------------------------------------------------------------- what the analysis needs
def files():
    """{file name: (size, MD5)} of the record, from the Zenodo API."""
    for k in range(12):
        try:
            r = requests.get(API, timeout=(10, 30)).json()
            return {f["key"]: (f["size"], f["checksum"].removeprefix("md5:")) for f in r["files"]}
        except (requests.RequestException, ValueError, KeyError):  # Zenodo stalls or sends an error page
            time.sleep(5 * (k + 1))
    raise IOError("the Zenodo API did not answer")


def _skipped(o):
    """True for an array the lazy reader left in the file or stubbed."""
    return isinstance(getattr(o, "state", None), tuple)


def extract(name, size):
    """One recording reduced to what the analysis uses: dF/F, labels, metadata with command states and
    stored derivatives, stimulations, time of the last frame, and where the position tracks lie."""
    a = read_attributes(name, size)
    o = {k: to_array(a[k], name) for k in ("dff", "ID1") if _skipped(a.get(k))}
    for k in "xyz":
        if _skipped(a.get(k)):
            o[k + "_loc"] = (a[k].state[1], getattr(a[k].state[4], "start", None))
    md = a["md"]
    post = md.get("postprocessing") or {}
    d = post.get("precomputed_trace_derivatives")
    if d:
        o["md_derivs"], o["deriv_params"] = np.array(d.pop("derivs"), "f4"), d["params"]
    if isinstance(post.get("moco"), dict):
        post["moco"].pop("registration_global_offset", None)
    o["t_last"] = (md.pop("frame_time_list", None) or [None])[-1]
    o["md"], o["stim_param_list"], o["bytes"] = md, a["stim_param_list"], bytes_read[0]
    return o


def load(names_sizes, workers=16):
    """{recording name: extract} for several files, read in parallel (the time is all network). Zenodo limits
    the request rate, so more workers are not faster; a file that failed is read again at the end."""
    out, again = {}, []
    with ProcessPoolExecutor(workers) as pool:
        jobs = {n: pool.submit(extract, n, s) for n, s in names_sizes.items()}
        for n, j in jobs.items():
            try:
                out[n] = j.result()
            except IOError:
                again.append(n)
    for n in again:
        out[n] = extract(n, names_sizes[n])
    return {n.removesuffix(".pkl"): out[n] for n in names_sizes}


def tables(size, drop=("trace_", "projection_", "xvals_", "minimize_")):
    """The CSV tables of intermediate_datafiles.zip the analysis compares with, without per-frame columns."""
    out = {}
    with zipfile.ZipFile(io.BufferedReader(RangeFile("intermediate_datafiles.zip", size, 2**23), 2**20)) as z:
        out["files in the zip"] = [i.filename for i in z.infolist()]
        for i in z.infolist():
            n = i.filename.split("/")[-1]
            if n.endswith(".csv") and not n.startswith("."):
                keep = lambda c: not c.startswith(drop) or c in ("trace_rev", "xvals_rev")
                with z.open(i) as f:
                    t = pd.read_csv(f, usecols=keep, low_memory=False)
                if "trace_rev" in t:  # keep the example traces of the projection only
                    t.loc[t.neuron_id != "PC_DV", ["trace_rev", "xvals_rev"]] = None
                out[n.removesuffix(".csv")] = t
    return out
