"""Loading and measures for Joshi et al. (2023) on dandiset 000410.

The dandiset is streamed from the DANDI archive at the pinned version below, with
remfile and h5py; nothing is written to disk. Each NWB file is one recording day of one
rat, and holds the raw 30 kHz voltage of all channels, the epochs of the day (sleep box,
linear track or W-track), a table of tasks, the well-poke events, and, per epoch, one
`SpatialSeries` that holds video frame indices.

The manual plant annotations of Extended Data Figure 1 are not in the dandiset. They are
read from the paper's Zenodo deposit (doi:10.5281/zenodo.7615939, file EDFigure1.mat), as
the claims file names it, and compared as the deposit's validate_plant_times.m does.
"""

import io
import time

import h5py
import numpy as np
import remfile
import requests
import scipy.io

DANDISET = "000410"
# The only published version (2026-09-15). The paper cites the draft, which on
# 2026-12-10 had the same 22 assets and the same size (see the notebook header).
VERSION = "0.260915.1202"
API = "https://api.dandiarchive.org/api"

ZENODO_RECORD = "7615939"
ZENODO_DOI = "10.5281/zenodo.7615939"

# Rat numbers of the paper and the subjects of the dandiset. The claims file takes the
# order from the paper's code (opening comment, "Data the paper used").
RATS = {"Jaq": 1, "Roqui": 2, "Lotus": 3, "Monty": 4, "Peanut": 5}


def _get(url, params=None, tries=6):
    """GET with retries, as the DANDI API answered 503 for some minutes on 2026-12-10."""
    for i in range(tries):
        r = requests.get(url, params=params, timeout=60)
        if r.status_code == 200:
            return r
        time.sleep(10 * (i + 1))
    r.raise_for_status()


def version_info(version=VERSION):
    return _get(f"{API}/dandisets/{DANDISET}/versions/{version}/info/").json()


def list_versions():
    return _get(f"{API}/dandisets/{DANDISET}/versions/").json()["results"]


def list_assets(version=VERSION):
    """Every asset of the version: path, size and asset id."""
    out, url = [], f"{API}/dandisets/{DANDISET}/versions/{version}/assets/"
    params = {"page_size": 200}
    while url:
        page = _get(url, params).json()
        out += page["results"]
        url, params = page["next"], None
    return sorted(out, key=lambda a: a["path"])


def s3_url(asset_id):
    meta = _get(f"{API}/assets/{asset_id}/").json()
    return next(u for u in meta["contentUrl"] if "s3" in u)


def open_nwb(asset_id):
    return h5py.File(remfile.File(s3_url(asset_id)), "r")


def _str(x):
    return x.decode() if isinstance(x, bytes) else str(x)


def survey_file(asset):
    """What one file holds, read from its metadata and small arrays only."""
    f = open_nwb(asset["asset_id"])
    ep = f["intervals/epochs"]
    tags = [_str(t) for t in ep["tags"][:]]
    start, stop = ep["start_time"][:], ep["stop_time"][:]
    tasks = {}
    for k in f["processing/tasks"]:
        g = f["processing/tasks"][k]
        for row in range(g["task_name"].shape[0]):
            for e in g["task_epochs"][row]:
                tasks[int(e)] = _str(g["task_name"][row])
    epochs = []
    for i, (tag, a, b) in enumerate(zip(tags, start, stop)):
        epochs.append({"epoch": i + 1, "tag": tag, "task": tasks.get(i + 1, ""),
                       "start": a, "stop": b, "minutes": (b - a) / 60})
    pos = []
    for k in sorted(f["processing/behavior/position"], key=lambda s: int(s.split("_")[1])):
        g = f["processing/behavior/position"][k]
        d, ts = g["data"], g["timestamps"]
        first = d[:5, 0]
        pos.append({"series": k, "description": _str(g.attrs.get("description", "")),
                    "unit": _str(d.attrs.get("unit", "")),
                    "conversion": float(d.attrs.get("conversion", np.nan)),
                    "shape": d.shape, "dtype": str(d.dtype),
                    "first_values": first.tolist(),
                    "steps_of_one": bool(np.all(np.diff(d[: min(d.shape[0], 20000), 0]) == 1)),
                    "t0": ts[0], "t1": ts[-1],
                    "frame_interval": float(np.median(np.diff(ts[: min(ts.shape[0], 5000)])))})
    events = {}
    for k in f["processing/behavior"]:
        g = f["processing/behavior"][k]
        if _str(g.attrs.get("neurodata_type", "")) == "BehavioralEvents":
            for s in g:
                events[s] = g[s]["timestamps"][:]
    es = f["acquisition/e-series"]
    el = f["general/extracellular_ephys/electrodes"]
    groups = {k: _str(f["general/extracellular_ephys"][k].attrs.get("location", ""))
              for k in f["general/extracellular_ephys"] if k != "electrodes"}
    gname = np.array([_str(x) for x in el["group_name"][:]])
    bad = el["bad_channel"][:]
    group_table = {}
    for k, loc in groups.items():
        sel = gname == k
        group_table[k] = {"location": loc, "channels": int(sel.sum()),
                          "bad": int(bad[sel].sum())}
    # The other processing modules: every group and dataset, with its type, description
    # and shape, so that what they hold is shown and not assumed.
    other = []
    for m in ("analog", "associated_files", "sample_count"):
        if m not in f["processing"]:
            continue

        def visit(name, obj, m=m):
            other.append({"module": m, "path": name,
                          "type": _str(obj.attrs.get("neurodata_type", "")),
                          "description": _str(obj.attrs.get("description", ""))[:120],
                          "shape": getattr(obj, "shape", None),
                          "attributes": sorted(obj.attrs.keys())})

        f["processing"][m].visititems(visit)
    ets = es["timestamps"]
    out = {
        "path": asset["path"], "size_gb": asset["size"] / 1e9,
        "subject": _str(f["general/subject/subject_id"][()]),
        "session_description": _str(f["session_description"][()]),
        "session_start": _str(f["session_start_time"][()]),
        "other_modules": other,
        "epochs": epochs, "position": pos, "events": events,
        "acquisition": list(f["acquisition"].keys()),
        "processing": list(f["processing"].keys()),
        "analysis": list(f["analysis"].keys()),
        "units": "units" in f,
        "eseries_shape": es["data"].shape, "eseries_dtype": str(es["data"].dtype),
        "eseries_unit": _str(es["data"].attrs.get("unit", "")),
        "eseries_conversion": float(es["data"].attrs.get("conversion", np.nan)),
        "eseries_t0": ets[0], "eseries_t1": ets[-1],
        # Over a long span: the float64 timestamps near 1.6e9 s are quantised to 2.4e-7 s,
        # so the median of single differences is not the sampling interval.
        "eseries_interval": float((ets[3_000_000] - ets[0]) / 3_000_000),
        "electrode_locations": sorted(set(_str(x) for x in el["location"][:])),
        "group_locations": sorted(set(groups.values())),
        "n_groups": len(groups),
        "groups": group_table,
        "n_bad_channels": int(np.sum(el["bad_channel"][:])),
    }
    f.close()
    return out


def epoch_voltage_seconds(asset, rate=30000.0):
    """Per epoch, the epoch's duration and the duration of voltage samples inside it.

    The sample indices of each epoch's start and stop are found by bisection on the
    voltage timestamps, which reads a few chunks of the timestamp array, not the whole.
    `rate` is the SpikeGadgets sampling rate (30 kHz; the survey measures 30,000 Hz).
    """
    f = open_nwb(asset["asset_id"])
    ts = f["acquisition/e-series/timestamps"]
    n = ts.shape[0]

    def first_at_or_after(x):
        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if ts[mid] < x:
                lo = mid + 1
            else:
                hi = mid
        return lo

    ep = f["intervals/epochs"]
    out = []
    for i, (a, b, tag) in enumerate(zip(ep["start_time"][:], ep["stop_time"][:], ep["tags"][:])):
        i0, i1 = first_at_or_after(a), first_at_or_after(b)
        out.append({"path": asset["path"], "epoch": i + 1, "tag": _str(tag),
                    "epoch_s": b - a, "voltage_s": (i1 - i0) / rate})
    f.close()
    return out


def zenodo_mat(name):
    """A .mat file of the paper's Zenodo deposit, read into memory."""
    r = _get(f"https://zenodo.org/api/records/{ZENODO_RECORD}/files/{name}/content")
    return scipy.io.loadmat(io.BytesIO(r.content))


def zenodo_text(name):
    return _get(f"https://zenodo.org/api/records/{ZENODO_RECORD}/files/{name}/content").text


def plant_offsets(plant_frames, annotated_frames, max_frames=50):
    """Offsets of algorithm plants from annotated frames, as validate_plant_times.m.

    For each annotated frame, the nearest algorithm plant frame; the offset is plant
    minus annotation, kept when the distance is below `max_frames` (the script's
    `diff<50`). Returns the offsets in frames and a mask of the annotations kept. The
    script stores offsets by annotation index, so in MATLAB an annotation with no plant
    within 50 frames would leave a 0 where a later one is stored; the mask shows whether
    that happens.
    """
    plants = np.asarray(plant_frames).ravel().astype(int)
    ann = np.asarray(annotated_frames).ravel().astype(int)
    d = plants[None, :] - ann[:, None]
    idx = np.argmin(np.abs(d), axis=1)
    off = d[np.arange(len(ann)), idx]
    kept = np.abs(off) < max_frames
    return off, kept


def matlab_iqr(x):
    """IQR as MATLAB's iqr: percentiles of the sorted values at (i - 0.5)/n, linear
    between them (numpy's 'hazen' method). The numpy default is shown beside it."""
    x = np.asarray(x, float)
    q = np.percentile(x, [25, 75], method="hazen")
    return q[1] - q[0]
