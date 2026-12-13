"""Loading and survey helpers for dandiset 001188 (Kim, Daie & Li 2024, Nature).

The dandiset holds one NWB file per imaging session (subject, field of view and date in the
file name), with Suite2p fluorescence and neuropil traces of all ROIs of five planes, ROI
footprints as voxel masks, and a trial table. Files are streamed with remfile and h5py, never
downloaded.

Parameters and where they come from:
- VERSION, the version the paper cites (Data availability, "10.48324/dandi.001188/0.240912.1925");
  the protocol pins the cited version (author, step 1.3).
- LATER_VERSIONS, the later published versions, read only to see which problems they keep or fix.
- OUTCOME_COLUMNS, the trial outcome flags of the trial table, as named in the files.
- The trial table is read with h5py, as five of its columns are not listed in the table's
  `colnames` attribute and pynwb does not show them (see the notebook's findings).
- N_THREADS, the number of files read at once; a standard choice that cannot change a result.
- FOV_PLANE and the image similarity (image_similarity): the files give no imaging depth or
  position of a field of view, so whether sessions sharing a FOV label image the same tissue is
  checked from the Suite2p mean images of one plane (the second of five). Each image is high-pass
  filtered (minus a Gaussian blur of s.d. 20 pixels, then smoothed with s.d. 1 pixel), cropped by 64
  pixels per side and z-scored; the similarity of two sessions is the peak of their normalized
  cross-correlation over shifts of up to 60 pixels (70 um), to allow for the drift of a FOV between
  days. These are the author's choices for a check; the paper's co-registration (CellReg) is not
  used here.
"""
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile

DANDISET = "001188"
VERSION = "0.240912.1925"
LATER_VERSIONS = ["0.251008.1146", "0.251010.2006", "0.260213.1642"]
API = "https://api.dandiarchive.org/api"
OUTCOME_COLUMNS = ["HitR", "HitL", "ErrR", "ErrL", "NoLickR", "NoLickL", "LickEarly"]
TRIALS = "intervals/trials"
FLUO = "processing/ophys/Fluorescence/ROI Response Series"
NEUROPIL = "processing/ophys/Neuropil/ROI Response Series"
PLANESEG = "processing/ophys/ImageSegmentation/PlaneSegmentation"
IMAGING_PLANE = "general/optophysiology/ImagingPlane"
N_THREADS = 16
FOV_PLANE = 1


def list_assets(version=VERSION):
    """All assets of a version, as a DataFrame with path, size, asset_id, subject, fov and date."""
    url = f"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=1000"
    rows = []
    while url:
        page = json.load(urllib.request.urlopen(url))
        rows += page["results"]
        url = page.get("next")
    df = pd.DataFrame(rows)[["path", "size", "asset_id"]]
    parts = df.path.str.extract(r"sub-(?P<subject>[^/]+)/sub-[^_]+_ses-(?P<fov>FOV\d+)-(?P<date>\d{4}-\d{2}-\d{2})_")
    return pd.concat([df, parts], axis=1).sort_values("path").reset_index(drop=True)


def version_info(version=VERSION):
    """The version's metadata from the archive."""
    return json.load(urllib.request.urlopen(f"{API}/dandisets/{DANDISET}/versions/{version}/info/"))


def open_asset(asset_id):
    """An h5py File streamed from the archive."""
    return h5py.File(remfile.File(f"{API}/assets/{asset_id}/download/"), "r")


def _retry(fn, asset_id, tries=3):
    err = None
    for _ in range(tries):
        try:
            with open_asset(asset_id) as h:
                return fn(h)
        except OSError as e:  # a dropped connection; try again
            err = e
    raise err


def session_metadata(h):
    """Metadata and array shapes of one file, without reading its traces."""
    t = h[TRIALS]
    fpt = h["acquisition/TwoPhotonSeries/frames per trial"][:]
    vmi = h[PLANESEG + "/voxel_mask_index"]
    r = {
        "n_trials": t["id"].shape[0],
        "trial_columns": " ".join(sorted(k for k in t.keys() if k != "id")),
        "trial_colnames": " ".join(t.attrs["colnames"]),
        "stim_trials": int(t["StimTrials"][:].sum()),
        "good_trials": int(t["GoodTrials"][:].sum()),
        "photostim_types": " ".join(str(x) for x in np.unique(t["PhotostimulationType"][:])),
        "pole_in_s": " ".join(f"{x:.2f}" for x in np.unique(np.round(t["PoleInTime"][:], 2))),
        "trial_duration_s": " ".join(f"{x:.2f}" for x in np.unique(np.round(t["stop_time"][:] - t["start_time"][:], 2))),
        "first_trial_start_s": float(t["start_time"][0]),
        "last_trial_stop_s": float(t["stop_time"][-1]),
        "stimulus": " ".join(x.decode() for x in h["general/stimulus"][:]),
        "session_id": h["general/session_id"][()].decode(),
        "session_description": h["session_description"][()].decode(),
        "location": h[IMAGING_PLANE + "/location"][()].decode(),
        "excitation_nm": float(h[IMAGING_PLANE + "/excitation_lambda"][()]),
        "imaging_rate_hz": float(h[IMAGING_PLANE + "/imaging_rate"][()]),
        "fluo_rate_hz": float(h[FLUO + "/starting_time"].attrs["rate"]),
        "fluo_start_s": float(h[FLUO + "/starting_time"][()].ravel()[0]),
        "fluo_unit": h[FLUO + "/data"].attrs["unit"],
        "fluo_description": h[FLUO].attrs["description"],
        "n_frames": h[FLUO + "/data"].shape[0],
        "n_rois": h[FLUO + "/data"].shape[1],
        "n_iscell": int(h[PLANESEG + "/iscell"][:, 0].sum()),
        "frames_per_trial_len": int(fpt.shape[0]),
        "frames_per_trial_sum": int(fpt.sum()),
        "n_voxels": int(h[PLANESEG + "/voxel_mask"].shape[0]),
        "voxel_mask_index_dtype": str(vmi.dtype),
        "voxel_mask_index_last": int(vmi[-1]),
        "voxel_mask_index_decreases": int((np.diff(vmi[:].astype(np.int64)) < 0).sum()),
        "subject_id": h["general/subject/subject_id"][0].decode(),
        "genotype": h["general/subject/genotype"][0].decode(),
    }
    planes = fpt.reshape(5, -1) if fpt.shape[0] % 5 == 0 else None
    r["planes_identical"] = bool(planes is not None and (planes == planes[0]).all())
    if planes is not None and planes.shape[1] == r["n_trials"]:
        # do the frame counts follow the trial table's trial spacing?
        r["r_frames_vs_trial_spacing"] = float(np.corrcoef(planes[0][:-1], np.diff(t["start_time"][:]))[0, 1])
        r["median_trial_frames_s"] = float(np.median(planes[0]) / r["imaging_rate_hz"])
        r["median_trial_spacing_s"] = float(np.median(np.diff(t["start_time"][:])))
    for c in OUTCOME_COLUMNS:
        r[c] = int(t[c][:].sum())
    return r


def outcome_counts(h):
    """Number of trials flagged in each outcome column of one file, and the metadata the notebook
    compares across versions."""
    t = h[TRIALS]
    r = {c: int(t[c][:].sum()) for c in OUTCOME_COLUMNS}
    r["n_trials"] = t["id"].shape[0]
    r["location"] = h[IMAGING_PLANE + "/location"][()].decode()
    r["excitation_nm"] = float(h[IMAGING_PLANE + "/excitation_lambda"][()])
    r["voxel_mask_index_dtype"] = str(h[PLANESEG + "/voxel_mask_index"].dtype)
    r["stimulus"] = " ".join(x.decode() for x in h["general/stimulus"][:])
    r["experiment_description"] = h["general/experiment_description"][()].decode()
    r["trial_columns"] = " ".join(sorted(k for k in t.keys() if k != "id"))
    return r


def survey(assets, fn=session_metadata):
    """Apply fn to every asset's file, N_THREADS at a time; one row per asset."""
    def one(aid):
        return _retry(fn, aid)
    with ThreadPoolExecutor(N_THREADS) as ex:
        rows = list(ex.map(one, assets.asset_id))
    return pd.concat([assets.reset_index(drop=True), pd.DataFrame(rows)], axis=1)


def mean_image(h, plane=FOV_PLANE):
    """The Suite2p mean image of one plane of a session."""
    return {"mean_image": h[f"processing/ophys/Backgrounds_{plane}/meanImg"][:].astype(np.float32)}


def _prep(x):
    from scipy import ndimage
    x = x - ndimage.gaussian_filter(x, 20)
    x = ndimage.gaussian_filter(x, 1)[64:-64, 64:-64]
    return (x - x.mean()) / x.std()


def image_similarity(images, max_shift=60):
    """Peak normalized cross-correlation, over shifts up to max_shift pixels, of every pair of
    images; a symmetric matrix with 1 on the diagonal."""
    f = [np.fft.rfft2(_prep(x)) for x in images]
    shape = _prep(images[0]).shape
    c = np.array(shape) // 2
    n = len(images)
    m = np.eye(n)
    for i in range(n):
        for j in range(i + 1, n):
            xc = np.fft.fftshift(np.fft.irfft2(f[i] * np.conj(f[j]), s=shape)) / (shape[0] * shape[1])
            m[i, j] = m[j, i] = xc[c[0] - max_shift:c[0] + max_shift + 1, c[1] - max_shift:c[1] + max_shift + 1].max()
    return m


def frames_per_trial(h):
    """Frames of each trial in one plane. The file's `frames per trial` holds 5 x n_trials values,
    the five planes in blocks, which the notebook shows are identical."""
    fpt = h["acquisition/TwoPhotonSeries/frames per trial"][:]
    return fpt.reshape(5, -1)


def trial_table(h):
    """The trial table with every column the file holds, read with h5py."""
    t = h[TRIALS]
    d = {}
    for k in t.keys():
        x = t[k][:]
        if x.ndim == 2:
            for j in range(x.shape[1]):
                d[k if x.shape[1] == 1 else f"{k}_{j}"] = x[:, j]
        else:
            d[k] = x
    return pd.DataFrame(d).set_index("id")
