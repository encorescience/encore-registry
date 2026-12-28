"""Pixels of DANDI:001623 at the neuron positions stored with the Zenodo recordings of Dunn et al. (2025).

Each DANDI file holds a CalciumImageSeries (time, x, y, z) and no traces. `pixel_check` streams the
image chunks around a neuron at a few time points and correlates their brightness with the dF/F the
authors deposited for that neuron, reading the z axis as labelled (planes) and as time.
"""
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import remfile
import requests

import zenodo_recs

DANDISET, VERSION = "001623", "0.251015.0312"
API = "https://api.dandiarchive.org/api"


def assets():
    """{recording name: (path, asset id)} of the pinned version."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=200"
    out = {}
    while url:
        r = requests.get(url, timeout=60).json()
        for a in r["results"]:
            out[a["path"].split("/")[0].removeprefix("sub-")] = (a["path"], a["asset_id"])
        url = r["next"]
    return out


def open_file(asset_id):
    """The h5py file, streamed, and its resolved URL."""
    url = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60).url
    return h5py.File(remfile.File(url), "r"), url


def _get(url, start, n, tries=6):
    for k in range(tries):
        try:
            r = requests.get(url, headers={"Range": f"bytes={start}-{start + n - 1}"}, timeout=(10, 60))
            if len(r.content) == n:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(1 + k)
    raise IOError("could not read an image chunk")


def pixel_check(asset_id, name, o, columns, n_times=20, radius=8, brightest=40):
    """For each neuron column of recording o (zenodo_recs.extract), the correlation of ROI brightness
    (mean of the brightest pixels within radius of the mid-recording position) with its dF/F:
    r_planes, at the stored plane with frame = time index; r_time, with frame = 12 * time index + z."""
    f, url = open_file(asset_id)
    data = f["acquisition/CalciumImageSeries/data"]
    chunk, shape = data.chunks, data.shape
    T, N = o["dff"].shape
    out = []
    times = np.unique(np.linspace(0, shape[0] - chunk[0], n_times).astype(int) // chunk[0] * chunk[0])
    for n in columns:
        pos = []
        for axis in "xyz":
            start = o[axis + "_loc"][1] + (n * T + T // 2) * 8  # stored neuron by neuron, in float64
            pos.append(int(round(np.frombuffer(zenodo_recs.fetch_range(name + ".pkl", start, start + 8), "<f8")[0])))
        x, y, z = pos
        cx, cy = x // chunk[1] * chunk[1], y // chunk[2] * chunk[2]
        planes = range(0, shape[3], chunk[3])
        info = [data.id.get_chunk_info_by_coord((int(t), cx, cy, q)) for t in times for q in planes]
        with ThreadPoolExecutor(8) as pool:
            raw = list(pool.map(lambda i: _get(url, i.byte_offset, i.size), info))
        a = np.stack([np.frombuffer(zlib.decompress(b), data.dtype).reshape(chunk) for b in raw])
        a = a.reshape(len(times), len(planes), *chunk).transpose(0, 2, 3, 4, 1, 5)
        a = a.reshape(len(times) * chunk[0], chunk[1], chunk[2], -1)[..., :shape[3]]
        lx, ly = x - cx, y - cy
        roi = a[:, max(0, lx - radius):lx + radius + 1, max(0, ly - radius):ly + radius + 1]
        roi = np.sort(roi.transpose(0, 3, 1, 2).reshape(len(a), shape[3], -1).astype(float), -1)[..., -brightest:].mean(-1)
        t = (times[:, None] + np.arange(chunk[0])).ravel()
        dff = o["dff"][:, n]
        flat = (t[:, None] * shape[3] + np.arange(shape[3])).ravel()
        ok = flat < T
        row = dict(recording=name, neuron=o["ID1"][n], position=pos, shape=shape, volumes=T, samples=len(t),
                   r_planes=round(float(np.corrcoef(roi[t < T, min(z, shape[3] - 1)], dff[t[t < T]])[0, 1]), 3),
                   r_time=round(float(np.corrcoef(roi.ravel()[ok], dff[flat[ok]])[0, 1]), 3) if T > shape[0] else None)
        out.append(row)
    return out


def contents(asset_id):
    """What one NWB file holds: acquisition objects, any other non-empty group, image shape and rate, metadata."""
    for k in range(4):
        try:
            f, _ = open_file(asset_id)
            break
        except Exception:  # a dropped connection
            time.sleep(3 * (k + 1))
    text = lambda p: (lambda v: v.decode()[:60] if isinstance(v, bytes) else str(v))(f[p][()]) if p in f else None
    images = f["acquisition/CalciumImageSeries"]
    other = [g + "/" + k for g in ("processing", "stimulus/presentation", "stimulus/templates", "analysis", "intervals")
             if g in f for k in f[g]]
    rate = images["starting_time"].attrs["rate"] if "starting_time" in images else np.nan
    return dict(acquisition=" + ".join(sorted(f["acquisition"])), other=", ".join(other), shape=images["data"].shape, rate=float(rate),
                strain=text("general/subject/strain"), sex=text("general/subject/sex"), date_of_birth=text("general/subject/date_of_birth"),
                subject_description=text("general/subject/description"), session_description=text("session_description"))
