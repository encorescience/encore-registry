"""Loading and checks for dandiset 000410 (Joshi et al. 2023, Nature, doi:10.1038/s41586-023-05928-6).

Each NWB file holds one recording day of one rat: the raw broadband signal of all channels
(`acquisition/e-series`, int16, 1e-6 V per unit, about 30 kHz, one timestamp per sample), a
9-column analog series from the headstage (magnetometer, gyroscope, accelerometer), the epoch
table (sleep and run epochs), a task table naming the track of each epoch, reward-well events,
and one `SpatialSeries` per epoch under `processing/behavior/position` that holds the index of
each video frame (described as `video_frame_ind`) and its timestamp. Files are streamed from the
archive at the pinned version; nothing is written to disk.

Where the parameters come from:

- `SUBJECT_RAT`: the rat numbers of the paper for the dandiset's subject names, from the claims
  file's opening comment (the paper's code names rats 1 to 5 Jaq, Roqui, Lotus, Monty and Peanut).
- `RATE_HZ`: the e-series sampling rate, read from the timestamps (median interval) and checked
  in the notebook.
- `epoch_contrast`: a check of the clocks (protocol, Author, step 2), not a claim's method. It
  takes `CONTRAST_WINDOWS` windows of `CONTRAST_SECONDS` of one channel spread over each epoch
  and finds the frequency of peak power between 5 and 12 Hz of their median spectrum (movement
  theta is expected near 8 to 10 Hz, sleep theta lower), and counts nonzero values of the
  headstage analog sensors. The windows, the band, and the channel (the first channel not marked bad in a group located in CA1 or hippocampus) are
  standard choices that cannot change a claim's outcome.
- `ed1_offsets`: the offsets of validate_plant_times.m in the Zenodo deposit of the paper's code
  (doi:10.5281/zenodo.7615939): for each annotated frame, the nearest algorithm plant frame
  within 50 frames, offset = (plant frame - annotated frame) / est_framerate. MATLAB's `iqr` is
  the difference of `prctile` at 75 and 25, which interpolates at (i - 0.5)/n, numpy's
  `method="hazen"`.
"""

from __future__ import annotations

import io
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import remfile
import requests
import scipy.io
from dandi.dandiapi import DandiAPIClient
from scipy import signal

DANDISET_ID = "000410"
DANDISET_VERSION = "0.260915.1202"
ZENODO_RECORD = "7615939"
ZENODO_DOI = "10.5281/zenodo.7615939"

SUBJECT_RAT = {"Jaq": 1, "Roqui": 2, "Lotus": 3, "Monty": 4, "Peanut": 5}
RATE_HZ = 30000.0
HIPPOCAMPUS = ("CA1", "hippocampus")   # electrode group locations used in the files
CONTRAST_SECONDS = 4.0
CONTRAST_WINDOWS = 6
ANALOG_COLUMNS = ["MagY", "GyroX", "AccelZ", "MagX", "GyroY", "GyroZ", "AccelY", "AccelX", "MagZ"]


def assets(version: str = DANDISET_VERSION):
    client = DandiAPIClient()
    ds = client.get_dandiset(DANDISET_ID, version)
    return sorted(ds.get_assets(), key=lambda a: a.path)


def open_asset(asset) -> h5py.File:
    url = asset.get_content_url(follow_redirects=1, strip_query=True)
    return h5py.File(remfile.File(url), "r")


def _s(x):
    x = x[()] if isinstance(x, h5py.Dataset) else x
    return x.decode() if isinstance(x, bytes) else x


def _strings(ds):
    return [_s(v) for v in ds[:]]


def read_metadata(asset) -> dict:
    """Small fields of one file: epochs, tasks, electrodes, and the position series."""
    f = open_asset(asset)
    g = f["general"]
    out = {"path": asset.path, "asset_id": asset.identifier, "size": asset.size,
           "session_id": _s(g["session_id"]), "session_description": _s(f["session_description"]),
           "session_start": _s(f["session_start_time"]),
           "subject": {k: _s(g["subject"][k]) for k in g["subject"]}}
    ep = f["intervals/epochs"]
    out["epochs"] = [{"start": s, "stop": e, "tag": t} for s, e, t in
                     zip(ep["start_time"][:], ep["stop_time"][:], _strings(ep["tags"]))]
    tasks = []
    for k in f["processing/tasks"]:
        T = f["processing/tasks"][k]
        tasks.append({"name": _strings(T["task_name"])[0],
                      "description": _strings(T["task_description"])[0],
                      "environment": _strings(T["task_environment"])[0],
                      "epochs": T["task_epochs"][0].tolist(), "camera": int(T["camera_id"][0][0])})
    out["tasks"] = tasks
    pos = []
    for k in f["processing/behavior/position"]:
        S = f["processing/behavior/position"][k]
        d, ts = S["data"][:], S["timestamps"][:]
        pos.append({"series": k, "description": _s(S.attrs["description"]), "shape": d.shape,
                    "dtype": str(d.dtype), "unit": _s(S["data"].attrs["unit"]),
                    "conversion": float(S["data"].attrs["conversion"]),
                    "reference_frame": _s(S["reference_frame"]), "first": d[:3, 0].tolist(),
                    "min": int(d.min()), "max": int(d.max()),
                    "steps_of_one": float(np.mean(np.diff(d[:, 0]) == 1)),
                    "t0": float(ts[0]), "t1": float(ts[-1]), "dt_median": float(np.median(np.diff(ts))),
                    "n": int(len(ts))})
    out["position"] = pos
    el = f["general/extracellular_ephys/electrodes"]
    groups = _strings(el["group_name"])
    out["electrodes"] = {"n": int(el["id"].shape[0]), "location": _strings(el["location"]),
                         "group_name": groups, "bad": el["bad_channel"][:].tolist(),
                         "ntrode_id": el["ntrode_id"][:].tolist()}
    eg = f["general/extracellular_ephys"]
    out["group_location"] = {k: _s(eg[k].attrs.get("location", "")) for k in eg
                             if k != "electrodes" and isinstance(eg[k], h5py.Group)}
    out["group_description"] = {k: _s(eg[k].attrs.get("description", "")) for k in eg
                                if k != "electrodes" and isinstance(eg[k], h5py.Group)}
    E = f["acquisition/e-series/data"]
    ts = f["acquisition/e-series/timestamps"]
    out["eseries"] = {"shape": E.shape, "dtype": str(E.dtype), "unit": _s(E.attrs["unit"]),
                      "conversion": float(E.attrs["conversion"]), "t0": float(ts[0]),
                      "t1": float(ts[-1]), "rate_first_s_hz": float(30000 / (ts[30000] - ts[0]))}
    has_analog = "analog" in f["processing"]
    out["analog_shape"] = f["processing/analog/analog/analog/data"].shape if has_analog else None
    out["analog_description"] = (_s(f["processing/analog/analog/analog"].attrs["description"])
                                 if has_analog else None)
    out["modules"] = sorted(f["processing"].keys())
    out["acquisition"] = sorted(f["acquisition"].keys())
    out["has_units"] = "units" in f
    out["analysis"] = sorted(f["analysis"].keys())
    return out


def read_all_metadata(asset_list, workers: int = 6) -> list[dict]:
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(read_metadata, asset_list))


def is_wtrack(tag: str) -> bool:
    return "wtrack" in tag.lower()


def _index_at(ts: h5py.Dataset, t: float, guess: int) -> int:
    """Sample index whose timestamp is at or just after t, starting from a guess."""
    n = ts.shape[0]
    i = int(min(max(guess, 0), n - 1))
    for _ in range(6):
        d = t - ts[i]
        if abs(d) < 1.0 / RATE_HZ:
            break
        i = int(min(max(i + round(d * RATE_HZ), 0), n - 1))
    lo = max(i - 2000, 0)
    seg = ts[lo:lo + 4000]
    return lo + int(np.searchsorted(seg, t))


def _spectrum(x: np.ndarray):
    y = signal.decimate(signal.decimate(x.astype(float), 10), 3)   # 30 kHz to 1 kHz
    return signal.welch(y, fs=RATE_HZ / 30, nperseg=2000)


def epoch_contrast(asset, meta: dict) -> list[dict]:
    """Theta peak frequency and headstage sensor values in windows spread over each epoch.

    `CONTRAST_WINDOWS` windows of `CONTRAST_SECONDS`, evenly placed from 10% to 90% of the epoch.
    The epoch's spectrum is the median of the windows' Welch spectra (0.5 Hz resolution); its
    theta peak is the frequency of maximum power within 5 to 12 Hz.
    """
    f = open_asset(asset)
    ts = f["acquisition/e-series/timestamps"]
    E = f["acquisition/e-series/data"]
    A = f["processing/analog/analog/analog/data"] if "analog" in f["processing"] else None
    el = meta["electrodes"]
    channel = next(i for i, (g, b) in enumerate(zip(el["group_name"], el["bad"]))
                   if not b and meta["group_location"].get(g) in HIPPOCAMPUS)
    n = int(CONTRAST_SECONDS * RATE_HZ)
    rows, cum = [], 0.0
    for e in meta["epochs"]:
        dur = e["stop"] - e["start"]
        spectra, inside, nonzero = [], [], 0
        for frac in np.linspace(0.1, 0.9, CONTRAST_WINDOWS):
            start_t = e["start"] + frac * dur
            i0 = _index_at(ts, start_t, int((cum + frac * dur) * RATE_HZ))
            t_first, t_last = float(ts[i0]), float(ts[i0 + n - 1])
            inside.append(bool(e["start"] <= t_first and t_last <= e["stop"]
                               and abs(t_last - t_first - CONTRAST_SECONDS) < 0.01))
            fr, p = _spectrum(E[i0:i0 + n, channel])
            spectra.append(p)
            if A is not None:
                nonzero += int(np.count_nonzero(A[i0:i0 + n:300, :]))
        p = np.median(spectra, axis=0)
        band = (fr >= 5) & (fr <= 12)
        rows.append({"path": asset.path, "tag": e["tag"], "channel": channel,
                     "windows_inside": int(np.sum(inside)),
                     "theta_peak_hz": float(fr[band][np.argmax(p[band])]),
                     "analog_nonzero": nonzero if A is not None else None})
        cum += dur
    return rows


def epoch_sample_seconds(asset) -> list[dict]:
    """Per epoch, the seconds of samples between its start and stop (sample count / RATE_HZ)."""
    f = open_asset(asset)
    ts = f["acquisition/e-series/timestamps"]
    n = ts.shape[0]

    def first_at_or_after(t):
        lo, hi = 0, n - 1
        while hi - lo > 1:
            m = (lo + hi) // 2
            if ts[m] < t:
                lo = m
            else:
                hi = m
        return hi

    ep = f["intervals/epochs"]
    rows = []
    for s, e, tag in zip(ep["start_time"][:], ep["stop_time"][:], _strings(ep["tags"])):
        rows.append({"tag": tag, "epoch_s": e - s,
                     "sample_s": (first_at_or_after(e) - first_at_or_after(s)) / RATE_HZ})
    return rows


def zenodo_file(name: str) -> bytes:
    url = f"https://zenodo.org/api/records/{ZENODO_RECORD}/files/{name}/content"
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    return r.content


def load_ed1() -> dict:
    m = scipy.io.loadmat(io.BytesIO(zenodo_file("EDFigure1.mat")))
    return {"rate": float(m["est_framerate"][0, 0]),
            "plants": m["n_frames_left_limb"].ravel().astype(int),
            "plant_times": m["left_limb_plant_times"].ravel(),
            "splay": m["hand_splay_left_limb"].ravel().astype(int),
            "mirror": m["mirror_plants_left_limb"].ravel().astype(int)}


def ed1_offsets(plants: np.ndarray, annotated: np.ndarray, rate: float, max_frames: int = 50):
    """validate_plant_times.m: offset of the nearest plant frame for each annotated frame.

    Returns the offsets in seconds of matched annotations, and the array MATLAB builds, in which
    an unmatched annotation before the last matched one is left as 0 (the array grows by index).
    """
    matched, matlab = [], []
    for k, a in enumerate(annotated):
        j = int(np.argmin(np.abs(plants - a)))
        d = plants[j] - a
        if abs(d) < max_frames:
            matched.append(d / rate)
            matlab.extend([0.0] * (k - len(matlab)))
            matlab.append(d / rate)
    return np.array(matched), np.array(matlab)


def matlab_iqr(x: np.ndarray) -> float:
    return float(np.percentile(x, 75, method="hazen") - np.percentile(x, 25, method="hazen"))
