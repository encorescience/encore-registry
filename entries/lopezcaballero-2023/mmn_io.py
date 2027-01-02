"""Reading OPENNEURO:ds004837, snapshot 1.0.2, without writing any of its files to disk.

Each recording is read once, as one HTTP stream. Its samples are low-pass filtered and reduced to
250 Hz buffer by buffer, so a 2.3 GB recording never sits in memory. Parameters that the paper does
not give and that cannot change a 20 Hz low-passed average are standard choices: the 250 Hz rate and
the 100 Hz anti-aliasing filter.
"""
import gzip
import io
import json
import struct
import time
from concurrent.futures import ThreadPoolExecutor

import mne
import nibabel as nib
import numpy as np
import pandas as pd
import requests
from mne._fiff.meas_info import read_meas_info
from mne._fiff.open import fiff_open
from mne.chpi import _setup_hpi_amplitude_fitting
from mne._chpi_numba import _fast_fit
from scipy.signal import firwin
from scipy.sparse import csr_matrix

DATASET, VERSION = "ds004837", "1.0.2"
SFREQ = 250.0
_QUERY = '{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
CONDITIONS = {1: "standard", 2: "pitch", 3: "duration"}  # README, "Events"


def _get(url, tries=4, **kw):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=120, **kw)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def list_files(version=VERSION):
    """{filename: {size, id, urls}} of a snapshot."""
    for k in range(4):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": _QUERY % (DATASET, version)},
                          timeout=120)
        if r.ok and r.json().get("data"):
            return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}
        time.sleep(3 * (k + 1))
    raise RuntimeError("OpenNeuro did not return the file list")


def read_text(files, name):
    return _get(files[name]["urls"][0]).content.decode("utf-8-sig")


def participants(files):
    """derivatives/participants.csv, with the columns the claims use under short names."""
    t = pd.read_csv(io.StringIO(read_text(files, "derivatives/participants.csv")),
                    na_values=["#NULL!", "#N/A"], low_memory=False)
    cols = {"SUBTYPE2": "group", "SEX": "sex", "AGE": "age", "SES": "ses", "PSES": "pses", "VOCAB_TS": "vocab",
            "MATRIX_TS": "matrix", "OVERALLTSCR": "mccb", "PSYCH2SCAN": "psych2scan", "MED2SCAN": "med2scan",
            "MEDICATION": "cpz", "panss_total": "panss_total", "panss_positive": "panss_pos",
            "panss_negative": "panss_neg", "SCANdate": "mri_date", "SCANdate.1": "meg_date",
            "gf_role_scole": "gf_role", "gf_social_scale": "gf_social"}
    out = t[list(cols)].rename(columns=cols)
    # the scales of Kay et al. (1987), which the paper cites: sums of the items P1 to P7 and N1 to N7
    out["items_pos"] = t[[f"pos_p{i}" for i in range(1, 8)]].sum(axis=1, min_count=7)
    out["items_neg"] = t[[f"neg_n{i}" for i in range(1, 8)]].sum(axis=1, min_count=7)
    out["group"] = out.group.str.strip().map({"HC": "C", "FESZ": "FEsz", "FEAFF": "FEAff"})
    out.index = [f"{r}A" for r in t.RECID]
    return out


def meg_names(files, sub):
    """The recording's file, and its continuation named run-02 when the recorder split it at 2 GB."""
    stem = f"sub-{sub}/ses-0001/meg/sub-{sub}_ses-0001_task-attnmod_run-%s_meg.fif"
    return [stem % r for r in ("01", "02") if stem % r in files]


class _Range(io.RawIOBase):
    """A seekable remote file read in ranges, for a recording's info alone."""

    def __init__(self, url, size, block=2 ** 18):
        self.url, self.size, self.pos, self.block, self.cache = url, size, 0, block, {}
        self.small = {}
        self._prefetch()

    def _range(self, a, n):
        return _get(self.url, headers={"Range": f"bytes={a}-{min(a + n, self.size) - 1}"}).content

    def _prefetch(self):
        """Files without a tag directory are walked tag by tag: fetch the data buffers' headers together."""
        b = self._range(0, self.block * 4)
        for i in range(4):
            self.cache[i] = b[i * self.block:(i + 1) * self.block]
        p = 0
        while p + 16 <= len(b):
            kind, _, n, _ = struct.unpack(">iIii", b[p:p + 16])
            if kind == 300:
                break
            p += 16 + n
        at = range(p, self.size - 16, 16 + n)
        with ThreadPoolExecutor(16) as ex:
            for a, h in zip(at, ex.map(lambda a: self._range(a, 16), at)):
                if struct.unpack(">iIii", h)[0] == 300:
                    self.small[a] = h

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else self.pos + off if whence == 1 else self.size + off
        return self.pos

    def tell(self):
        return self.pos

    def read(self, n=-1):
        n = self.size - self.pos if n < 0 else min(n, self.size - self.pos)
        if n == 16 and self.pos in self.small:
            self.pos += 16
            return self.small[self.pos - 16]
        out = b""
        while n > 0:
            i, o = divmod(self.pos, self.block)
            if i not in self.cache:
                self.cache[i] = self._range(i * self.block, self.block)
            x = self.cache[i][o:o + n]
            out += x
            self.pos += len(x)
            n -= len(x)
        return out


def header(files, name, n_bytes=2 ** 20):
    """Number of channels, sampling rate and first sample number from the start of a FIF file."""
    b = _get(files[name]["urls"][0], headers={"Range": f"bytes=0-{n_bytes - 1}"}).content
    p, out = 0, {"first_samp": 0}
    while p + 16 <= len(b):
        kind, _, size, _ = struct.unpack(">iIii", b[p:p + 16])
        if kind == 300:
            break
        v = b[p + 16:p + 16 + size]
        if kind == 200:
            out["nchan"] = struct.unpack(">i", v)[0]
        elif kind == 201:
            out["sfreq"] = struct.unpack(">f", v)[0]
        elif kind == 208:
            out["first_samp"] = struct.unpack(">i", v)[0]
        p += 16 + size
    return out


def _tags(url, size):
    """Yield (position, kind, 16-byte tag header, payload) for every tag, in file order."""
    r = _get(url, stream=True).raw
    pos = 0

    def take(n):
        buf = bytearray(n)
        view, got = memoryview(buf), 0
        while got < n:
            k = r.readinto(view[got:])
            if not k:
                raise EOFError("the stream ended early")
            got += k
        return buf

    while pos + 16 <= size:
        head = take(16)
        kind, _, n, _ = struct.unpack(">iIii", head)
        yield pos, kind, head, take(n)
        pos += 16 + n


def _decimate(taps, y, q, cache={}):
    """Every q-th sample of y filtered with taps, where the filter lies wholly inside y."""
    if (y.shape[1], q) not in cache:
        n = (y.shape[1] - len(taps)) // q + 1
        at = np.arange(n)[:, None] * q + np.arange(len(taps))
        cache[y.shape[1], q] = csr_matrix((np.tile(taps[::-1], n), at.ravel(), np.arange(n + 1) * len(taps)),
                                          shape=(n, y.shape[1]))
    return (cache[y.shape[1], q] @ y.T).T


def _stream_once(files, sub):
    names = meg_names(files, sub)
    url, size = files[names[0]]["urls"][0], files[names[0]]["size"]
    # the info is read first: in files written by the anonymiser parts of it follow the data
    fid, tree, _ = fiff_open(_Range(url, size), preload=False)
    info, _ = read_meas_info(fid, tree, clean_bads=True)
    sf, nch = info["sfreq"], info["nchan"]
    keep = [i for i, t in enumerate(info.get_channel_types()) if t != "stim"]
    cal = np.array([c["cal"] * c["range"] for c in info["chs"]], np.float32)[keep][:, None]
    trig = info["ch_names"].index("STI101")
    q = int(round(sf / SFREQ))
    taps = firwin(40 * q + 1, 100.0, fs=sf).astype(np.float32)
    half = len(taps) // 2
    hpi = _setup_hpi_amplitude_fitting(info, t_window=1.0, ext_order=1)
    meg = [keep.index(i) for i in hpi["meg_picks"]]

    block = int(10 * sf)  # samples filtered at a time
    tail = np.zeros((len(keep), 2 * half), np.float32)
    pend, n_pend, out, stim = [], 0, [], []
    slopes, slope_t, done = [], [], 0

    def flush(x, last=False):
        nonlocal tail, done
        if done % (5 * int(sf)) == 0 and x.shape[1] >= hpi["n_window"]:
            for st in range(0, x.shape[1] - hpi["n_window"] + 1, int(5 * sf)):  # one second in five
                d = np.ascontiguousarray(x[meg, st:st + hpi["n_window"]].astype(np.float64))
                slopes.append(_fast_fit(d, hpi["proj_op"], len(hpi["freqs"]), hpi["model"], hpi["inv_model_reord"]))
                slope_t.append((done + st + hpi["n_window"] / 2) / sf)
        y = np.concatenate([tail, x] + ([np.zeros((len(keep), half), np.float32)] if last else []), 1)
        out.append(_decimate(taps, y, q))
        tail = y[:, -2 * half:]
        done += x.shape[1]

    for name in names:
        for pos, kind, _, b in _tags(files[name]["urls"][0], files[name]["size"]):
            if kind != 300:
                continue
            x = np.frombuffer(b, ">i4").reshape(-1, nch)
            stim.append(x[:, trig].astype(np.int32))
            pend.append(x[:, keep].T.astype(np.float32) * cal)
            n_pend += x.shape[0]
            if n_pend >= block:
                x = np.concatenate(pend, 1)
                flush(x[:, :block])
                pend, n_pend = [x[:, block:]], x.shape[1] - block
    flush(np.concatenate(pend, 1), last=True)
    data = np.concatenate(out, 1)[:, half // q:]  # remove the filter's delay
    stim = np.concatenate(stim)
    on = np.flatnonzero((stim[1:] != 0) & (stim[:-1] == 0)) + 1
    ev = np.c_[on, stim[on + int(0.002 * sf)]]
    small = mne.pick_info(info, keep)
    with small._unlock():
        small["sfreq"], small["lowpass"] = SFREQ, 100.0
    return {"sub": sub, "info": small, "data": data, "sfreq_raw": sf, "n_raw": len(stim),
            "events": np.c_[np.round(ev[:, 0] / q).astype(int), ev[:, 1]], "event_times": ev[:, 0] / sf,
            "stim_values": sorted(set(np.unique(stim).tolist())),
            "chpi": {"times": np.array(slope_t), "slopes": np.array(slopes), "proj": hpi["proj"]},
            "info_raw": info}


def stream(files, sub, tries=3):
    """One subject's recording at 250 Hz, its trigger onsets and its head position indicator signals."""
    for k in range(tries):
        try:
            return _stream_once(files, sub)
        except (requests.RequestException, EOFError, OSError):
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def t1(files, sub):
    """The T1-weighted image, read into memory."""
    b = _get(files[f"sub-{sub}/ses-0001/anat/sub-{sub}_ses-0001_T1w.nii.gz"]["urls"][0]).content
    im = nib.as_closest_canonical(nib.Nifti1Image.from_bytes(gzip.decompress(b)))
    return np.asarray(im.dataobj, np.float32).squeeze(), im.affine
