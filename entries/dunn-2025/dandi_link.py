"""Pixels of DANDI:001623 at the neuron positions stored with the Zenodo recordings of Dunn et al. (2025).

Each DANDI file holds a CalciumImageSeries (time, x, y, z) and no traces. `pixel_check` streams the
images around a neuron at a few time points and correlates their brightness with the dF/F the
authors deposited for that neuron, reading the z axis as labelled (planes) and as time.
"""
import time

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


def _position(name, o, n):
    """Pixel position (x, y, z) of neuron n in the middle of the recording."""
    T = len(o["dff"])
    pos = []
    for axis in "xyz":
        start = o[axis + "_loc"][1] + (n * T + T // 2) * 8  # stored neuron by neuron, in float64
        pos.append(np.frombuffer(zenodo_recs.fetch_range(name + ".pkl", start, start + 8), "<f8")[0])
    return [int(round(p)) for p in pos]


def pixel_check(asset_id, name, o, columns, n_times=20, radius=8, brightest=40, own_plane=False):
    """For each neuron column of recording o (zenodo_recs.extract), the correlation of ROI brightness
    (mean of the brightest pixels within radius of the mid-recording position) with its dF/F:
    r_planes, at the stored plane with frame = time index; r_time, with frame = 12 * time index + z.
    own_plane: read only the stored plane, for files whose z axis is z. frames, brightness: the samples
    behind the correlation that fits the file."""
    f, _ = open_file(asset_id)
    data = f["acquisition/CalciumImageSeries/data"]
    chunk, shape = data.chunks, data.shape
    T = len(o["dff"])
    out = []
    times = np.unique(np.linspace(0, shape[0] - chunk[0], n_times).astype(int) // chunk[0] * chunk[0])
    for n in columns:
        x, y, z = pos = _position(name, o, n)
        cx, cy = x // chunk[1] * chunk[1], y // chunk[2] * chunk[2]
        z = min(z, shape[3] - 1)
        # the slice stays inside one chunk in x and y; h5py looks chunks up directly, where asking for a chunk's
        # address scans the whole index
        box = [slice(max(q // c * c, q - radius), min((q // c + 1) * c, q + radius + 1)) for q, c in ((x, chunk[1]), (y, chunk[2]))]
        planes = slice(z, z + 1) if own_plane else slice(0, shape[3])
        roi = np.concatenate([data[int(k):int(k) + chunk[0], box[0], box[1], planes] for k in times])
        roi = np.sort(roi.transpose(0, 3, 1, 2).reshape(len(roi), roi.shape[3], -1).astype(float), -1)[..., -brightest:].mean(-1)
        t = (times[:, None] + np.arange(chunk[0])).ravel()
        dff = o["dff"][:, n]
        flat = (t[:, None] * roi.shape[1] + np.arange(roi.shape[1])).ravel()
        ok = flat < T
        row = dict(recording=name, neuron=o["ID1"][n], position=pos, shape=shape, volumes=T, samples=len(t),
                   r_planes=round(float(np.corrcoef(roi[t < T, 0 if own_plane else z], dff[t[t < T]])[0, 1]), 3),
                   r_time=round(float(np.corrcoef(roi.ravel()[ok], dff[flat[ok]])[0, 1]), 3) if T > shape[0] and not own_plane else None)
        row.update(frames=flat[ok], brightness=roi.ravel()[ok]) if row["r_time"] is not None else row.update(
            frames=t[t < T], brightness=roi[t < T, 0 if own_plane else z])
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
    dimension = tuple(images["dimension"][()].tolist()) if "dimension" in images else None
    rate = images["starting_time"].attrs["rate"] if "starting_time" in images else np.nan
    return dict(acquisition=" + ".join(sorted(f["acquisition"])), other=", ".join(other), shape=images["data"].shape, dimension=dimension, rate=float(rate),
                strain=text("general/subject/strain"), sex=text("general/subject/sex"), date_of_birth=text("general/subject/date_of_birth"),
                subject_description=text("general/subject/description"), session_description=text("session_description"))
