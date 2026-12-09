"""Loading and simple measures for dandiset 001188 (Kim, Daie & Li 2024, Nature).

The dandiset holds one NWB file per imaging session: Suite2p fluorescence and neuropil of the ROIs
of five imaging planes, their pixel masks, mean images, and a trial table. Files are streamed from
the DANDI archive with remfile and h5py; nothing is written to disk.

Where parameters come from:

- DANDISET_VERSION is the version the paper cites (Data availability, "10.48324/dandi.001188/
  0.240912.1925"). NEWEST_VERSION is the most recent published version, read only to check whether
  a problem found in the pinned version is still there (protocol, Author, step 1.3).
- IMAGING_HZ, 6 Hz per plane, is the rate stated in the files and the claims file (header, "5 planes
  at 6 Hz each").
- Trial alignment: the frames of all planes are stored trial by trial with no gaps between trials;
  `frames per trial` gives each trial's frame count, repeated for the five planes (shown in the
  notebook). A trial's first frame is taken as the trial start, as the paper's code indexes frames
  from trial start (claims file, P3, "at 6 Hz from trial start"). This is checked in the notebook
  by decoding lick direction in time bins around the sample onset.
- The decoder used in the clock check is the paper's coding direction (claims file, P6, main
  method: difference of trial-averaged vectors, averaged over the window, normalized) with the
  decision boundary of P8 (inverse-variance weighted mean of the two training-class projections).
  Its training and testing halves are odd and even trials, a standard choice that needs no random
  generator; the check is not a claim.
- Neuropil correction F - 0.7 F_neuropil and the per-trial baseline (type 1 dF/F0) over the time
  before sample onset follow the Methods ("Preprocessing of two-photon imaging data").
"""

import concurrent.futures as cf
import json
import time
import urllib.request

import h5py
import numpy as np
import remfile

DANDISET_ID = "001188"
DANDISET_VERSION = "0.240912.1925"
NEWEST_VERSION = "0.260213.1642"
API = "https://api.dandiarchive.org/api"
IMAGING_HZ = 6.0
N_PLANES = 5
OUTCOME_COLUMNS = ["HitL", "HitR", "ErrL", "ErrR", "NoLickL", "NoLickR", "LickEarly"]


def _get(url):
    for attempt in range(5):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return json.load(r)
        except Exception:
            if attempt == 4:
                raise
            time.sleep(3)


def version_info(version):
    return _get(f"{API}/dandisets/{DANDISET_ID}/versions/{version}/info/")


def list_versions():
    return [v for v in _get(f"{API}/dandisets/{DANDISET_ID}/versions/?page_size=100")["results"]]


def list_assets(version=DANDISET_VERSION):
    """Every asset of a version, as dicts with path, size and asset_id."""
    out, url = [], f"{API}/dandisets/{DANDISET_ID}/versions/{version}/assets/?page_size=1000"
    while url:
        page = _get(url)
        out += page["results"]
        url = page.get("next")
    return out


def asset_by_path(path, version=DANDISET_VERSION):
    return {a["path"]: a for a in list_assets(version)}[path]


def open_asset(asset):
    """Open an asset as an h5py file, streamed."""
    url = f"{API}/assets/{asset['asset_id']}/download/"
    for attempt in range(4):
        try:
            return h5py.File(remfile.File(url), "r")
        except Exception:
            if attempt == 3:
                raise
            time.sleep(3)


def open_path(path, version=DANDISET_VERSION):
    return open_asset(asset_by_path(path, version))


def _s(x):
    x = x[()] if hasattr(x, "shape") else x
    if isinstance(x, np.ndarray):
        x = x.ravel()[0]
    return x.decode() if isinstance(x, bytes) else x


def session_summary(asset):
    """Metadata, trial-table counts and array shapes of one file; reads no fluorescence."""
    for attempt in range(3):
        try:
            f = open_asset(asset)
            T = f["intervals/trials"]
            fpt = f["acquisition/TwoPhotonSeries/frames per trial"][:]
            F = f["processing/ophys/Fluorescence/ROI Response Series"]
            d = dict(
                path=asset["path"],
                subject=_s(f["general/subject/subject_id"]),
                session_id=_s(f["general/session_id"]),
                session_start_time=_s(f["session_start_time"]),
                stimulus=",".join(s.decode() for s in f["general/stimulus"][:]),
                location=_s(f["general/optophysiology/ImagingPlane/location"]),
                age=_s(f["general/subject/age"]),
                sex=_s(f["general/subject/sex"]),
                genotype=_s(f["general/subject/genotype"]),
                n_trials=len(T["id"]),
                n_frames=F["data"].shape[0],
                n_rois=F["data"].shape[1],
                rate=float(F["starting_time"].attrs["rate"]),
                starting_time=float(F["starting_time"][()].ravel()[0]),
                n_fpt=len(fpt),
                fpt_sum=int(fpt.sum()),
                fpt_planes_equal=bool(len(fpt) % N_PLANES == 0
                                      and (fpt.reshape(N_PLANES, -1) == fpt[: len(fpt) // N_PLANES]).all()),
                iscell_sum=float(f["processing/ophys/ImageSegmentation/PlaneSegmentation/iscell"][:, 0].sum()),
                mask_index_dtype=str(f["processing/ophys/ImageSegmentation/PlaneSegmentation/voxel_mask_index"].dtype),
                photostim_values=",".join(str(v) for v in np.unique(T["PhotostimulationType"][:])),
                pole_in=",".join(str(v) for v in np.unique(T["PoleInTime"][:])),
                cue_min=float(T["CueTime"][:, 0].min()),
                trial_dur=",".join(str(v) for v in np.unique(np.round(T["stop_time"][:] - T["start_time"][:], 3))),
                session_span_s=float(T["stop_time"][-1] - T["start_time"][0]),
                contents=";".join(sorted(
                    [f"acquisition/{k}" for k in f["acquisition"]]
                    + [f"processing/{m}/{k}" for m in f["processing"] for k in f["processing"][m]]
                    + [f"analysis/{k}" for k in f["analysis"]]
                    + [f"stimulus/{k}" for k in f["stimulus/presentation"]]
                    + [f"intervals/{k}" for k in f["intervals"]])),
                trial_columns=",".join(sorted(T.keys())),
                twophoton_data_shape=str(f["acquisition/TwoPhotonSeries/data"].shape),
            )
            for c in OUTCOME_COLUMNS + ["GoodTrials", "StimTrials"]:
                d[c] = int(T[c][:].sum())
            f.close()
            return d
        except Exception as e:
            err = repr(e)
            time.sleep(3)
    raise RuntimeError(f"{asset['path']}: {err}")


def survey(version=DANDISET_VERSION, workers=12):
    """session_summary for every asset of a version, read in parallel."""
    assets = list_assets(version)
    with cf.ThreadPoolExecutor(workers) as ex:
        return list(ex.map(session_summary, assets))


def fov_of(session_id):
    return session_id.split("_")[0]


def date_of(session_id):
    return session_id.split("_", 1)[1]


def mean_image(asset, plane=2):
    """The Suite2p mean image of one plane (512 x 512)."""
    f = open_asset(asset)
    img = f[f"processing/ophys/Backgrounds_{plane}/meanImg"][:]
    f.close()
    return img


def aligned_correlation(a, b, max_shift=60):
    """Pearson correlation of two images after the integer shift that maximizes their
    cross-correlation (FFT), searched within max_shift pixels. A standard registration step for
    comparing fields of view; it cannot change an outcome, only the check of FOV identity."""
    a = (a - a.mean()) / a.std()
    b = (b - b.mean()) / b.std()
    xc = np.fft.ifft2(np.fft.fft2(a) * np.conj(np.fft.fft2(b))).real
    n = a.shape[0]
    xc = np.fft.fftshift(xc)
    c = n // 2
    win = xc[c - max_shift: c + max_shift + 1, c - max_shift: c + max_shift + 1]
    dy, dx = np.unravel_index(np.argmax(win), win.shape)
    dy, dx = dy - max_shift, dx - max_shift
    bs = np.roll(np.roll(b, dy, axis=0), dx, axis=1)
    m = max(abs(dy), abs(dx))
    sl = slice(m, n - m) if m else slice(None)
    return float(np.corrcoef(a[sl, sl].ravel(), bs[sl, sl].ravel())[0, 1]), (int(dy), int(dx))


def mask_counts(f):
    """Pixel count of each ROI, recovered from the uint8 voxel_mask_index by unwrapping it modulo
    256 (valid only when every ROI has fewer than 256 pixels, which the total count checks)."""
    idx = f["processing/ophys/ImageSegmentation/PlaneSegmentation/voxel_mask_index"][:].astype(np.int64)
    n_vox = f["processing/ophys/ImageSegmentation/PlaneSegmentation/voxel_mask"].shape[0]
    counts = np.diff(np.r_[0, idx]) % 256
    return counts, n_vox


def first_trace_check(path, n=None):
    """Whether the first row of the pinned version's fluorescence equals the first n frames of ROI 0
    in the newest version, and whether the two matrices agree as stored."""
    f0, f1 = open_path(path), open_path(path, NEWEST_VERSION)
    d0 = f0["processing/ophys/Fluorescence/ROI Response Series/data"]
    d1 = f1["processing/ophys/Fluorescence/ROI Response Series/data"]
    n = d0.shape[1] if n is None else n
    a = d0[0, :n]
    block = d1[:n, :n]  # one read: each dataset is stored as a single chunk
    b, row_new = block[:, 0], block[0, :]
    f0.close(), f1.close()
    return dict(path=path, shape=str(d0.shape), pinned_row0_equals_new_roi0=bool(np.array_equal(a, b)),
                pinned_row0_equals_new_row0=bool(np.array_equal(a, row_new)))


def load_session(asset, unscramble=False):
    """Fluorescence, neuropil (frames x ROIs, float32), frames per trial (one plane) and the trial
    table of one file. With unscramble=True the matrix is reordered as data.reshape(ROIs, frames).T,
    which undoes the layout of the versions before 0.260213.1642 (shown in the notebook)."""
    f = open_asset(asset)
    F = f["processing/ophys/Fluorescence/ROI Response Series/data"][:].astype(np.float32)
    Fn = f["processing/ophys/Neuropil/ROI Response Series/data"][:].astype(np.float32)
    if unscramble:
        T_, N_ = F.shape
        F = F.reshape(N_, T_).T.copy()
        Fn = Fn.reshape(N_, T_).T.copy()
    fpt = f["acquisition/TwoPhotonSeries/frames per trial"][:]
    fpt = fpt[: len(fpt) // N_PLANES]
    T = f["intervals/trials"]
    trials = {c: T[c][:] for c in OUTCOME_COLUMNS + ["start_time", "stop_time"]}
    trials["PoleInTime"] = T["PoleInTime"][:, 0]
    trials["CueTime"] = T["CueTime"][:, 0]
    f.close()
    return F, Fn, fpt, trials


def trial_tensor(F, Fn, fpt, pole_in, n_frames=None, neuropil=0.7):
    """Type 1 dF/F0 per trial (trials x frames x ROIs), F0 the mean over the frames before sample
    onset (Methods: "baseline ... immediately before the start of each trial"; here the frames of
    the trial before the pole comes in). Trials are cut from the concatenated frames by
    `frames per trial`; each keeps its first n_frames frames (default, the shortest trial)."""
    starts = np.r_[0, np.cumsum(fpt)[:-1]]
    n = int(fpt.min()) if n_frames is None else n_frames
    X = F - neuropil * Fn
    out = np.stack([X[s: s + n] for s in starts])
    nb = int(round(pole_in * IMAGING_HZ))
    f0 = out[:, :nb].mean(axis=1, keepdims=True)
    f0 = np.where(np.abs(f0) < 1e-3, np.nan, f0)
    return (out - f0) / f0


def cd_decode(Xa, Xb, train, test):
    """Paper's CD decoder (claims file P6 main method, P8): CD = mean(b) - mean(a) on training
    trials, normalized; decision boundary the inverse-variance weighted mean of the training class
    projections; accuracy on test trials. Xa, Xb are trials x ROIs (activity averaged over the
    window); train and test are dicts of boolean masks for each class."""
    ma, mb = np.nanmean(Xa[train["a"]], 0), np.nanmean(Xb[train["b"]], 0)
    cd = mb - ma
    ok = np.isfinite(cd)
    cd = np.where(ok, cd, 0)
    cd /= np.linalg.norm(cd)
    pa, pb = np.nan_to_num(Xa) @ cd, np.nan_to_num(Xb) @ cd
    va, vb = pa[train["a"]].var(), pb[train["b"]].var()
    db = (pa[train["a"]].mean() / va + pb[train["b"]].mean() / vb) / (1 / va + 1 / vb)
    correct = np.r_[pa[test["a"]] < db, pb[test["b"]] > db]
    return float(correct.mean())
