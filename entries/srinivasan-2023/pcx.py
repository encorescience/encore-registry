"""Loading of DANDI:000167 (two-photon imaging of mouse piriform cortex) and its odor responses.

The files are streamed; F and neuropil are kept for the cells only. Reusable by other notebooks:
load_all() returns one dict per mouse, responses() the calls and sizes used by stoch.Responses.

Where the parameters come from:
- cells: Suite2p's `iscell` flag, as in the file (the paper's 285 cells of mouse 164 are 284 here).
- neuropil coefficient 0.7 (Methods, Imaging data processing).
- onset frame 45 (from 1), the frame that holds 10 s at 4.53 frames per second; background frames 1 to 44;
  window (b) of the claims file, 12 frames from the onset frame (the code, simGetTrialDataStats), (a) 10
  frames (Methods, Fig 1), (c) 4.53 s, 21 frames (10 frames at the 0.453 s per frame the Methods state).
  The code (simon_data_analysis.R:59 to 61): odor.onset <- floor(as.numeric(headerfile$stimlat[1])*frame.size ),
  back.frames <- c(1:(odor.onset-1) ), odor.frames <- odor.onset - 1 + c(1:ceiling(frame.size*(stimdur + offset + extratime)))
  (shortened here: each of the three is as.numeric(headerfile$...[1])).
- size: the window mean minus the threshold (simon_data_analysis.R:67 and 75): thresh.base <- backmean + nosds*backsd,
  resp <- resp - thresh.base.
- trace. The criterion of mouse-fig1f-per-trial judges on dF/F, in percent, of F - 0.7 x neuropil (Methods, Imaging
  data processing; the axes of Fig A in S1 Text) and leaves the baseline F0 and any smoothing to the author, as neither
  the paper nor its code states them. Three readings of dF/F are run:
  - "dff", which decides. ASSUMPTION: the signal of a cell over the session is smoothed with a Gaussian of SD 1 frame, and
    F0 is the running minimum followed by the running maximum of the smoothed signal over 271 frames (60 s). Why: with it
    the single-trial sizes agree with those the paper publishes in S12 Data, sheet figs6b (link claim
    mouse-odor-name-link, which also shows other smoothing widths and baselines). The baseline is the "maximin" one of
    Suite2p, which the Methods cite, over its default 60 s; the SD of 1 frame is not Suite2p's default.
  - "suite2p": F0 with the defaults of Suite2p (v0.10.3, preprocess in extraction/dcnv.py and default_ops in run_s2p.py:
    baseline "maximin", win_baseline 60 s, sig_baseline 10, applied in frames), and the signal itself not smoothed.
  - "trial": F0 is the mean of the trial's own background frames, the background of the Methods' significance rule, without
    smoothing. The calls are then those of the undivided signal.
  "undivided" is F - 0.7 x neuropil itself, the variant the criterion names, which does not decide.
"""
from __future__ import annotations

import functools
import io
from concurrent.futures import ThreadPoolExecutor

import av
import h5py
import numpy as np
import remfile
from scipy.ndimage import gaussian_filter1d, maximum_filter1d, minimum_filter1d

import stoch
from web import get

DANDISET_ID = "000167"
DANDISET_VERSION = "0.220928.1306"          # the version the paper cites
NEWEST_VERSION = "0.230720.2001"            # used only to see which problems it still has
API = "https://api.dandiarchive.org/api"
FRAMES, TRIALS, RATE = 136, 80, 4.53
ONSET = 45                                  # floor(10 s x 4.53) = 45, counted from 1
BASE_FRAMES = int(60 * RATE)                  # 271, the 60 s of Suite2p's running baseline
TRACES = ("dff", "suite2p", "trial", "undivided")
WINDOWS = {"b": 12, "a": 10, "c": 21}
MICE = ["164", "163", "7", "8", "9"]
SUPPLEMENT = "https://journals.plos.org/plosbiology/article/file?type=supplementary&id=10.1371/journal.pbio.3002206.s{:03d}"


def asset_list(version=DANDISET_VERSION) -> list:
    """Path and record of every asset of a version."""
    r = get(f"{API}/dandisets/{DANDISET_ID}/versions/{version}/assets/", params={"page_size": 100})
    return [(a["path"], a) for a in r.json()["results"]]


def assets(version=DANDISET_VERSION) -> dict:
    """NWB assets of a version, by subject."""
    return {p.split("/")[0].removeprefix("sub-"): a for p, a in asset_list(version) if p.endswith(".nwb")}


def open_file(asset) -> h5py.File:
    return h5py.File(remfile.File(f"{API}/assets/{asset['asset_id']}/download/"), "r")


def text(v):
    v = v[()] if isinstance(v, h5py.Dataset) else v
    return v.decode() if isinstance(v, bytes) else v


def load(asset) -> dict:
    """One session: F and neuropil of the cells (cells x frames), planes, odor per trial, and the metadata."""
    with open_file(asset) as f:
        ophys, trials = f["processing/ophys"], f["intervals/trials"]
        seg = ophys["ImageSegmentation/PlaneSegmentation"]
        flag = seg["iscell"][:, 0] > 0
        index = seg["voxel_mask_index"][:].astype(np.int64)
        planes = sorted(ophys["Fluorescence"])
        n_rois = [ophys[f"Fluorescence/{p}/data"].shape[0] for p in planes]
        plane = np.repeat(np.arange(len(planes)), n_rois)
        out = dict(
            subject=text(f["general/subject/subject_id"]), path=asset["path"], planes=planes, n_rois=n_rois,
            shapes=[ophys[f"Fluorescence/{p}/data"].shape for p in planes],
            iscell=flag, plane=plane[flag], pixels=np.diff(np.r_[0, index])[flag],
            F=np.concatenate([ophys[f"Fluorescence/{p}/data"][:] for p in planes])[flag].astype(float),
            N=np.concatenate([ophys[f"Neuropil/{p}/data"][:] for p in planes])[flag].astype(float),
            t=np.stack([ophys[f"Fluorescence/{p}/timestamps"][:] for p in planes]),
            start=trials["start_time"][:], stop=trials["stop_time"][:], trial_columns=[text(c) for c in trials.attrs["colnames"]],
            meta={k: text(f[k]) for k in ("general/optophysiology/ImagingPlane/location",
                                          "general/optophysiology/ImagingPlane/indicator",
                                          "general/optophysiology/ImagingPlane/excitation_lambda",
                                          "general/optophysiology/ImagingPlane/imaging_rate",
                                          "general/subject/age", "general/subject/date_of_birth", "session_start_time")},
            unit=text(ophys[f"Fluorescence/{planes[0]}/data"].attrs["unit"]))
        odor, ts = f["stimulus/presentation/odor/data"][:], f["stimulus/presentation/odor/timestamps"][:]
        out["odor_attrs"] = {k: text(v) for k, v in f["stimulus/presentation/odor"].attrs.items() if k in ("description", "comments")}
        where = np.searchsorted(ts, out["start"] + 1e-6)
        ends = np.searchsorted(ts, out["stop"])
        out["odor"] = np.array([int(odor[a]) for a in where])
        out["odor_constant"] = all(len(np.unique(odor[a:b])) == 1 for a, b in zip(where, ends))
    return out


def load_all(version=DANDISET_VERSION) -> dict:
    a = assets(version)
    with ThreadPoolExecutor(len(MICE)) as pool:
        return dict(zip(MICE, pool.map(lambda m: load(a[m]), MICE)))


def percent_dff(x, smooth=1.0, base_smooth=None) -> np.ndarray:
    """Percent dF/F0 of a signal (cells x frames of the session). F0 is the running minimum, then maximum, over
    BASE_FRAMES of the signal smoothed with a Gaussian of SD base_smooth frames, or smooth when that is None."""
    y = gaussian_filter1d(x, smooth, axis=1) if smooth else x
    low = gaussian_filter1d(x, base_smooth, axis=1) if base_smooth else y
    base = maximum_filter1d(minimum_filter1d(low, BASE_FRAMES, axis=1), BASE_FRAMES, axis=1)
    return 100 * (y - base) / base


def trace(s, kind="dff") -> np.ndarray:
    """Cells x trials x frames, for the kinds of TRACES (module docstring)."""
    x = s["F"] - 0.7 * s["N"]
    if kind == "dff":
        x = percent_dff(x)
    elif kind == "suite2p":
        x = percent_dff(x, smooth=0, base_smooth=10)
    x = x.reshape(len(x), TRIALS, FRAMES)
    if kind == "trial":
        back = x[:, :, :ONSET - 1].mean(2, keepdims=True)
        x = 100 * (x - back) / back
    return x


def sizes(x, window="b", z=stoch.Z01, size="threshold"):
    """Calls and sizes of every cell and trial. size: "threshold" is the window mean minus the threshold (the
    code), "mean" the window mean, "background" the window mean minus the background mean."""
    back = x[:, :, :ONSET - 1]
    mean, sd = back.mean(2), back.std(2, ddof=1)
    resp, level = x[:, :, ONSET - 1:ONSET - 1 + WINDOWS[window]].mean(2), mean + z * sd
    value = {"threshold": resp - level, "mean": resp, "background": resp - mean}[size]
    return resp > level, value


def responses(s, x, window="b", z=stoch.Z01, size="threshold") -> stoch.Responses:
    sig, value = sizes(x, window, z, size)
    return stoch.Responses(sig, value, s["odor"] - 1, [f"odor {k}" for k in range(1, 11)])


def video_shifts(asset, step=4) -> dict:
    """The video of the newest version (one .mkv, H.264), read in memory: its title, number and size of frames, and the
    displacement in x and y, in pixels of the video, of every step-th frame from the mean of these frames.

    The displacement is the peak of the phase correlation, on frames taken at half resolution under a Hann window, smoothed with
    a Gaussian of SD 2 pixels, with a parabola through the peak for fractions of a pixel. These are standard choices for a check
    that decides no outcome. The decoder's plane is luminance; a coloured outline changes few pixels."""
    with av.open(io.BytesIO(get(f"{API}/assets/{asset['asset_id']}/download/").content)) as f:
        stream, frames, n = f.streams.video[0], [], 0
        stream.codec_context.thread_type = "AUTO"
        size, title = (stream.codec_context.width, stream.codec_context.height), f.metadata.get("title")
        for frame in f.decode(stream):
            if n % step == 0:
                frames.append(frame.to_ndarray()[:size[1], :size[0]][::2, ::2].astype("f4"))
            n += 1
    mean = np.mean(frames, 0)
    window = np.outer(np.hanning(mean.shape[0]), np.hanning(mean.shape[1]))
    blur = np.exp(-(np.fft.fftfreq(mean.shape[0])[:, None] ** 2 + np.fft.rfftfreq(mean.shape[1])[None] ** 2) * 2 * (2 * np.pi) ** 2)

    def transform(a):
        return np.fft.rfft2((a - a.mean()) * window)

    reference = np.conj(transform(mean))

    def shift(a):
        c = transform(a) * reference
        z = np.fft.irfft2(c / (np.abs(c) + 1e-6) * blur, s=mean.shape)
        peak, out = np.unravel_index(z.argmax(), z.shape), []
        for axis in (1, 0):                                             # x, y
            line, i, m = np.moveaxis(z, axis, 0)[:, peak[1 - axis]], peak[axis], z.shape[axis]
            low, top, high = line[i - 1], line[i], line[(i + 1) % m]
            v = i + 0.5 * (low - high) / (low - 2 * top + high)
            out.append(2 * (v - m if v > m / 2 else v))
        return out

    with ThreadPoolExecutor(4) as pool:
        shifts = np.array(list(pool.map(shift, frames)))
        moved = np.array(list(pool.map(shift, [np.roll(a, (3, -2), (0, 1)) for a in frames[:50]]))) - shifts[:50]
    return dict(title=title, frames=n, size=size, shifts=shifts, test=moved)


@functools.lru_cache(maxsize=None)
def _supplement(number: int) -> bytes:
    return get(SUPPLEMENT.format(number + 1)).content


def supplement_rows(number: int, sheet: str) -> list:
    """Rows of a sheet of the paper's S<n> Data (file s<n + 1> of the article), read in memory."""
    import openpyxl
    return list(openpyxl.load_workbook(io.BytesIO(_supplement(number)), read_only=True)[sheet].iter_rows(values_only=True))
