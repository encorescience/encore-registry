"""Load SPARC dataset 124 (version 2) and detect action potentials in its voltage-imaging traces.

The dataset goes with Filzmayer, Elfers, Michel et al. (2020), doi:10.1038/s41598-020-70216-6. Each
workbook under files/primary/<stimulus>/ holds the traces of one ganglion: a stimulus mark, a frame
number, and one column of fluorescence for each neuron. Files are read into memory from the archive's
public bucket at the object versions of the pinned manifest, and checked against its SHA-256.

Where each parameter comes from:

- FRAME_HZ: paper, Methods, "Ultrafast neuroimaging technique" ("a framerate of 1.25 kHz").
- Burst frequency: paper, Methods, "Data analysis and statistics" ("number of action potentials divided
  by overall duration of spike discharge"). The duration runs from the first to the last spike, the
  reading of the claims file (fig1b-compression-burst-by-region). It needs two spikes.
- Spike detection: the paper gives no rule, and neither do the dataset's two protocols
  (doi:10.17504/protocols.io.bpcamise and its fork btv3nn8n, whose steps are the same). Everything in `standardise` and `spikes` is this attempt's
  ASSUMPTION, not the paper's: slow signals are removed with a running median, and a spike is an upward
  peak of 2 to 20 frames (1.6 to 16 ms) above a multiple of the noise. The noise is the larger of the whole
  trace's and the local one, because tissue vibration during stretch otherwise passes for spikes. Movement
  during a compression still passes for spikes, so burst frequencies from this rule are not measurements.
  The notebook varies the filter and the threshold, and leaves out detections near the stimulus.
"""

import base64
import hashlib
import io
import json
import re
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter1d, median_filter
from scipy.signal import find_peaks

DATASET_ID = "124"
DATASET_VERSION = "2"
DATASET_DOI = "10.26275/0khe-2os4"
BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com"
MANIFESTS = {"1": "5FEJ6WfFb6NBWcxbpbflP9eaivTmWlBf", "2": "rcu0BffGi8FRY6ZtOTw21wNtFV5rzKC5"}
FRAME_HZ = 1250.0


def read_bytes(path, s3_version):
    url = f"{BUCKET}/{DATASET_ID}/{urllib.parse.quote(path)}?versionId={urllib.parse.quote(s3_version)}"
    with fsspec.open(url, block_size=2**20) as f:
        return f.read()


def manifest(version=DATASET_VERSION):
    """The files of a published version, by path."""
    found = json.loads(read_bytes("manifest.json", MANIFESTS[version]))
    if str(found["version"]) != version:
        raise ValueError(f"manifest is of version {found['version']}, not {version}")
    return {f["path"]: f for f in found["files"]}


def fetch(files, paths):
    """Read files into memory and check each against the manifest's SHA-256."""
    with ThreadPoolExecutor(8) as pool:
        blobs = list(pool.map(lambda p: read_bytes(p, files[p]["s3VersionId"]), paths))
    for path, blob in zip(paths, blobs):
        if base64.b64encode(hashlib.sha256(blob).digest()).decode() != files[path]["sha256"]:
            raise ValueError(f"SHA-256 of {path} differs from the manifest")
    return dict(zip(paths, blobs))


def sheet(blob, name=0, header=0):
    return pd.read_excel(io.BytesIO(blob), sheet_name=name, header=header, engine="calamine")


def trace_paths(files):
    return sorted(p for p in files if re.match(r"files/primary/(compression|stretch)/.*\.xlsx$", p))


def subjects(blob):
    """subjects.xlsx, one row per subject_id, with the age in weeks."""
    table = sheet(blob).dropna(subset=["subject_id"]).dropna(axis=1, how="all").copy()
    table["weeks"] = table["age"].str.extract(r"(\d+) weeks")[0].astype(int)
    return table.reset_index(drop=True)


def ganglion(path, blob):
    """One workbook: its folder's subject, its file name, the stimulus mark, and the traces."""
    raw = sheet(blob, "responses")
    mark = raw.iloc[:, 0]
    neurons = [c for c in raw.columns[2:] if raw[c].notna().any()]
    traces = raw[neurons].dropna(how="all").to_numpy(float)
    marked = np.flatnonzero(mark.notna().to_numpy())
    return {"stimulus": path.split("/")[2], "subject": path.split("/")[3],
            "file": path.split("/")[-1][len("ISP_"):-len(".xlsx")], "columns": neurons, "traces": traces.T,
            "frames": raw.iloc[:, 1].dropna().to_numpy(), "mark_values": mark.dropna().value_counts().to_dict(),
            "mark_first": int(marked[0]) + 1, "mark_last": int(marked[-1]) + 1}


def standardise(trace, window=25):
    """Trace without slow signals, in units of its noise (assumption, see the module docstring)."""
    fast = gaussian_filter1d(trace - median_filter(trace, window), 1)
    # A running median reproduces monotonic stretches exactly; those samples carry no noise.
    varying = fast[np.abs(fast) > 1e-6 * np.median(trace)]
    whole = 1.4826 * np.median(np.abs(varying - np.median(varying)))
    local = 1.4826 * median_filter(np.abs(fast - np.median(fast)), 251, mode="nearest")
    return fast / np.maximum(whole, local)


def spikes(z, threshold=5.0):
    """Frames (from 0) of upward peaks in a standardised trace (assumption, see the module docstring)."""
    return find_peaks(z, height=threshold, prominence=threshold, distance=8, width=(2, 20))[0]


def burst_frequency(frames):
    """Spikes divided by the time from the first to the last, in spikes/s; undefined below two spikes."""
    return len(frames) / ((frames[-1] - frames[0]) / FRAME_HZ) if len(frames) > 1 else np.nan
