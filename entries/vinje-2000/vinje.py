"""Loading and measures for the V1 responses of CRCNS data set pvc-4 (unversioned).

Vinje & Gallant (2000), Science 287, 1273-1276, doi:10.1126/science.287.5456.1273.

The data set is one zip in the public bucket `crcnsarchive`. It is opened in place over range
requests; nothing is written to disk. Each cell has a folder per stimulus class (Nat: natural
vision movies; DGrat: dynamic gratings; NatRev: natural images) with a summary file, response
files and stimulus movies.

Formats, from the data set's own readme and its functions respload.m, openimfile.m and
readfromimfile.m:

- Response file: text. respload.m drops the first two columns (indices). The next column is the
  trial average (PSTH), the rest are single trials, in spikes per movie frame (13.8 ms); -1 marks
  frames without data.
- Stimulus file (.imsm): four little-endian uint32 (0, 1, frames, pixels per frame), then one
  byte per pixel.

Where the parameters come from:

- S, the sparseness statistic: the claims file, fig2-mean-sparseness (paper, page 1273 and note 12).
- Fixation averages and their readings: the claims file, fixation-average-lowers-sparseness.
- CHANGE_THRESHOLD: the paper gives no way to find fixations from a movie, and the scan paths are not
  in the data set. Within a fixation the frames are the same image, apart from
  changes well below one gray level every few frames; during a saccade the mean absolute change is
  mostly tens of gray levels. A standard choice, checked in the notebook against note 9 (fixations of 350 +- 50 ms)
  and varied there.
- MAX_LATENCY: the range searched for a neuron's peak response latency, 1 to 12 frames (14 to 166
  ms). An assumption: note 19 defines the latency for gratings only, by reverse correlation. Here it
  is the lag at which the response follows changes of the movie most strongly. The notebook varies the
  range (8 and 18 frames) and tests each latency against shifted responses (latency_p).
- nominal_size: the paper has patches of one, two, three and four CRF diameters; the files give
  ratios from 1 to 5.8. Each goes to the nearest of the four (above 3.5, to four). An assumption,
  varied in the notebook.
- FOREIGN_TRIALS: trials of another movie, found in the notebook (finding-r0217B-foreign-trials).
"""

from __future__ import annotations

import io
import threading
import zipfile
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import scipy.io

DATASET_ID = "pvc-4"
DATASET_VERSION = "unversioned"
BASE = f"https://crcnsarchive.s3-us-west-2.amazonaws.com/{DATASET_ID}/"
ZIP_URL = BASE + "crcns-pvc4-data.zip"
FRAME_MS = 1000 / 72        # note 10: 72-Hz refresh, one movie frame per refresh
CHANGE_THRESHOLD = 1.0      # gray levels, mean absolute change between frames
MAX_LATENCY = 12            # frames
CROP = 16                   # central pixels compared between movies
STILLS = slice(10, 360, 25) # frames kept whole, to compare movies at different scales
SCALES = np.geomspace(0.2, 1, 22)   # part of a movie's width compared with the whole of another
FOREIGN_TRIALS = {"R217B.review.mountlake.20_pix.50sec.1.all.d-.psth.neg_flag": slice(10, 35)}

_local = threading.local()


def archive() -> zipfile.ZipFile:
    """The data set's zip, opened over HTTP; one handle per thread."""
    if not hasattr(_local, "zip"):
        _local.zip = zipfile.ZipFile(fsspec.open(ZIP_URL, block_size=2**20).open())
    return _local.zip


def read_text(name: str) -> str:
    with fsspec.open(BASE + name) as f:
        return f.read().decode()


def _summary(name: str) -> list[dict]:
    mat = scipy.io.loadmat(io.BytesIO(archive().read(name)), struct_as_record=False, squeeze_me=True)
    folder = name.rsplit("/", 1)[0]
    return [{**{k: getattr(r, k) for k in r._fieldnames}, "folder": folder, "stimclass": folder.split("/")[1]}
            for r in np.atleast_1d(mat["celldata"])]


def load_index() -> list[dict]:
    """Every recording the summary files list, with whether its files are in the zip."""
    names = set(archive().namelist())
    summaries = sorted(n for n in names if n.endswith("summary_file.mat"))
    with ThreadPoolExecutor(6) as pool:
        rows = [r for rs in pool.map(_summary, summaries) for r in rs]
    for r in rows:
        r["resp_name"] = f"{r['folder']}/{r['respfile']}"
        r["stim_name"] = f"{r['folder']}/{r['stimfile']}"
        r["present"] = r["resp_name"] in names and r["stim_name"] in names
        if r["present"]:
            r["file_date"] = "%04d-%02d-%02d" % archive().getinfo(r["resp_name"]).date_time[:3]
            r["movie"] = archive().getinfo(r["stim_name"]).CRC      # identical movies share a CRC
    return rows


def load_response(row: dict) -> tuple[np.ndarray, np.ndarray]:
    """The file's PSTH column and its trials (frames x trials), NaN where there are no data."""
    a = np.loadtxt(io.BytesIO(archive().read(row["resp_name"])), ndmin=2)[:, 2:]
    a[a < 0] = np.nan
    return a[:, 0], (a[:, 1:] if a.shape[1] > 1 else a[:, :1])


def _movie(name: str) -> dict:
    change, crops, stills, previous = [], [], [], None
    with archive().open(name) as f:
        zero, _, frames, pixels = np.frombuffer(f.read(16), "<u4").astype(int)
        side = int(round(pixels ** 0.5))
        edge = (side - CROP) // 2
        for start in range(0, frames, 200):
            block = np.frombuffer(f.read(min(200, frames - start) * pixels), np.uint8)
            block = block.reshape(-1, side, side).astype(np.float32)
            joined = block if previous is None else np.concatenate([previous, block])
            step = np.abs(np.diff(joined, axis=0)).mean((1, 2))
            change.append(np.r_[np.nan, step] if previous is None else step)
            if start < 400:
                crops.append(block[:, edge:edge + CROP, edge:edge + CROP])
                stills.append(block.astype(np.uint8))
            previous = block[-1:]
    return {"frames": int(frames), "side": side, "change": np.concatenate(change),
            "crop": np.concatenate(crops)[:360], "stills": np.concatenate(stills)[STILLS].copy()}


def load_all() -> tuple[list[dict], list[dict], dict]:
    """(index of all recordings, natural vision movie recordings with responses, movies by CRC)."""
    index = load_index()
    present = [r for r in index if r["present"]]
    with ThreadPoolExecutor(6) as pool:
        for r, (psth, trials) in zip(present, pool.map(load_response, present)):
            r["file_psth"], r["trials"] = psth, trials
        nat = [r for r in present if r["stimclass"] == "Nat"]
        names = {r["movie"]: r["stim_name"] for r in nat}
        movies = dict(zip(names, pool.map(_movie, names.values())))
    for r in nat:
        r["crf"] = float(r["stimfilecrf"])
        r["size"] = nominal_size(r["crf"])
        keep = np.ones(r["trials"].shape[1], bool)
        if r["respfile"] in FOREIGN_TRIALS:
            keep[FOREIGN_TRIALS[r["respfile"]]] = False
        r["trials"], r["trials_in_file"] = r["trials"][:, keep], r["trials"]
        with np.errstate(all="ignore"):
            r["r"] = nanmean(r["trials"], 1)                 # response averaged across trials
        counts = np.isfinite(r["trials"]).sum(1)
        r["repeats"] = float(np.median(counts[counts > 0]))
        r["fixations"] = fixations(movies[r["movie"]]["change"])
    return index, nat, movies


def nanmean(a: np.ndarray, axis: int) -> np.ndarray:
    n = np.isfinite(a).sum(axis)
    return np.where(n > 0, np.nansum(a, axis) / np.maximum(n, 1), np.nan)


def nominal_size(crf: float) -> int:
    return 4 if crf >= 3.5 else int(np.floor(crf + 0.5))


def sparseness(r) -> float:
    """S = (1 - A) / (1 - 1/n), A = mean(r)^2 / mean(r^2). NaN for a response that is all zero."""
    r = np.asarray(r, float)
    r = r[np.isfinite(r)]
    if len(r) < 2 or not np.any(r):
        return np.nan
    return (1 - r.mean() ** 2 / np.mean(r ** 2)) / (1 - 1 / len(r))


def fixations(change: np.ndarray, threshold: float = CHANGE_THRESHOLD) -> list[tuple[int, int, int]]:
    """(first saccade frame, first fixation frame, end) of each stationary period of a movie."""
    still = np.nan_to_num(change, nan=np.inf) <= threshold
    out, i, previous_end = [], 0, 0
    while i < len(still):
        if still[i]:
            end = i
            while end < len(still) and still[end]:
                end += 1
            out.append((previous_end, i - 1, end))     # frame i - 1 already shows the image that stays
            previous_end = i = end
        else:
            i += 1
    return out


def latency_scores(recordings: list[dict], movies: dict, longest: int = MAX_LATENCY, shifts=None) -> np.ndarray:
    """Covariance of the response with changes of the movie, for lags of 1 to `longest` frames.

    `shifts` (rows of one fraction of the length per recording) first rotates each response in time,
    which breaks its relation to the movie and keeps its own structure. One row of scores for each.
    """
    shifts = np.zeros((1, len(recordings))) if shifts is None else np.atleast_2d(shifts)
    score = np.zeros((len(shifts), longest))
    for i, rec in enumerate(recordings):
        change, r = np.nan_to_num(movies[rec["movie"]]["change"][:len(rec["r"])]), rec["r"]
        y = np.stack([np.roll(r, int(s * len(r))) for s in shifts[:, i]])[:, :len(change)]
        ok = np.isfinite(y).astype(float)
        y = np.nan_to_num(y)
        for lag in range(1, longest + 1):
            x, yy, w = change[:len(change) - lag], y[:, lag:], ok[:, lag:]
            score[:, lag - 1] += yy @ x - (w @ x) * yy.sum(1) / w.sum(1)
    return score


def latency(recordings: list[dict], movies: dict, longest: int = MAX_LATENCY) -> int:
    """Lag, in frames, at which a neuron's response follows changes of the movie most strongly."""
    return int(np.argmax(latency_scores(recordings, movies, longest)[0])) + 1


def latency_p(recordings: list[dict], movies: dict, rng, n: int = 200) -> float:
    """Share of time-shifted responses (by 10 to 90% of their length) whose best lag scores as high."""
    observed = latency_scores(recordings, movies).max()
    null = latency_scores(recordings, movies, shifts=rng.uniform(0.1, 0.9, (n, len(recordings)))).max(1)
    return (1 + np.sum(null >= observed)) / (n + 1)


def thin(rec: dict, k: int, rng) -> dict:
    """The recording with k of the trials that have data drawn at random for each frame."""
    order = np.where(np.isfinite(rec["trials"]), rng.random(rec["trials"].shape), np.inf).argsort(1)[:, :k]
    return {**rec, "r": nanmean(np.take_along_axis(rec["trials"], order, 1), 1)}


def fixation_means(rec: dict, delay: int = 0, with_saccade: bool = False) -> tuple[np.ndarray, np.ndarray]:
    """Mean response of each fixation, and the number of frames with data it is taken over."""
    means, frames = [], []
    for saccade, start, end in rec["fixations"]:
        x = rec["r"][(saccade if with_saccade else start) + delay:end + delay]
        x = x[np.isfinite(x)]
        if len(x):
            means.append(x.mean())
            frames.append(len(x))
    return np.array(means), np.array(frames, int)


def fixation_sparseness(recordings, delay=0, with_saccade=False, per_frame=False, per_movie=False) -> float:
    """S of fixation averages; per_frame counts every frame, giving it the mean of its fixation."""
    parts = []
    for rec in recordings:
        means, frames = fixation_means(rec, delay, with_saccade)
        parts.append(np.repeat(means, frames) if per_frame else means)
    if per_movie:
        return float(np.nanmean([sparseness(p) for p in parts])) if any(p.any() for p in parts) else np.nan
    return sparseness(np.concatenate(parts))


def frame_sparseness(recordings, per_movie=False) -> float:
    if per_movie:
        s = [sparseness(rec["r"]) for rec in recordings]
        return float(np.nanmean(s)) if np.isfinite(s).any() else np.nan
    return sparseness(np.concatenate([rec["r"] for rec in recordings]))


def paired_p(a, b, rng, n=1000) -> float:
    """Two-sided randomization test (note 13): the two values of a neuron are exchanged."""
    d = np.asarray(a) - np.asarray(b)
    null = (rng.choice([-1, 1], (n, len(d))) * d).mean(1)
    return (1 + np.sum(np.abs(null) >= abs(d.mean()) - 1e-12)) / (n + 1)


def label_p(a, b, rng, n=1000) -> float:
    """Two-sided randomization test (note 13): labels are permuted across all values."""
    x, k = np.r_[a, b], len(a)
    observed = abs(np.mean(a) - np.mean(b))
    null = []
    for _ in range(n):
        y = rng.permutation(x)
        null.append(abs(y[:k].mean() - y[k:].mean()))
    return (1 + np.sum(np.array(null) >= observed - 1e-12)) / (n + 1)


def kurtosis(x) -> float:
    """Fourth moment over squared variance of values reflected about the origin (note 21)."""
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    return np.mean(x ** 4) / np.mean(x ** 2) ** 2


def same_scan(a: dict, b: dict) -> float:
    """Correlation of the central pixels of two movies, frame by frame."""
    n = min(len(a["crop"]), len(b["crop"]))
    return float(np.corrcoef(a["crop"][:n:7].ravel(), b["crop"][:n:7].ravel())[0, 1])


def view(stills: np.ndarray, part: float = 1.0, n: int = 24) -> np.ndarray:
    """The central `part` of a movie's width on an n x n grid, less each pixel's mean over the frames.

    Taking out the mean removes what all patches share, the blend into the background at the edge.
    """
    side = stills.shape[-1]
    centre = (np.arange(n) + 0.5) / n - 0.5
    offset = side * part / n / 4
    total = 0.0
    for dy in (-offset, offset):
        for dx in (-offset, offset):
            y, x = (np.clip(centre * side * part + side / 2 - 0.5 + d, 0, side - 1.001) for d in (dy, dx))
            y0, x0 = y.astype(int), x.astype(int)
            wy, wx = (y - y0)[:, None], x - x0
            a = stills[:, y0] * (1 - wy)[None] + stills[:, y0 + 1] * wy[None]
            total = total + a[:, :, x0] * (1 - wx) + a[:, :, x0 + 1] * wx
    out = (total - total.mean(0)).ravel()
    return out / np.linalg.norm(out)


def scan_match(a: np.ndarray, b: np.ndarray) -> float:
    """Best correlation of one movie's stills with the central part of the other's, over SCALES."""
    n = min(len(a), len(b))
    a, b = a[:n], b[:n]
    return float(max(max(view(a, f) @ view(b) for f in SCALES), max(view(b, f) @ view(a) for f in SCALES)))


def saccade_match(a: np.ndarray, b: np.ndarray, length: int = 340) -> tuple[float, int]:
    """Correlation of two movies' saccade onsets at the best offset of the shorter in the longer, and the offset.

    Each onset is spread over 3 frames to either side: movies of one scan path can differ by that much
    (r0065A colorpasta against r0023B).
    """
    def onsets(change):
        moved = np.nan_to_num(change) > CHANGE_THRESHOLD
        return np.convolve(moved & ~np.r_[False, moved[:-1]], np.bartlett(9), "same")

    a, b = sorted((a, b), key=len)
    a, b = onsets(a), onsets(b)
    a = a[:length] - a[:length].mean()
    w = np.lib.stride_tricks.sliding_window_view(b, len(a))
    w = w - w.mean(1, keepdims=True)
    c = w @ a / np.sqrt((w ** 2).sum(1) * (a @ a) + 1e-12)
    return float(c.max()), int(c.argmax())


def grating_fit(name: str) -> tuple[float, float]:
    """Median R2 of one sinusoidal grating fitted to the patch of a grating movie, and to compound frames.

    Uses every 29th of the first 600 frames and the inner 80% of the patch, away from its blended edge.
    The compound frames, a control, put the centre of one frame inside the annulus of the one before.
    """
    with archive().open(name) as f:
        _, _, frames, pixels = np.frombuffer(f.read(16), "<u4").astype(int)
        n, side = min(600, frames), int(round(pixels ** 0.5))
        block = np.frombuffer(f.read(n * pixels), np.uint8).reshape(-1, side, side)[20::29].astype(float)
    c = (np.arange(side) + 0.5) / side * 2 - 1
    y, x = np.meshgrid(c, c, indexing="ij")
    disc, centre = np.hypot(x, y) < 0.8, np.hypot(x, y) < 0.8 / 2 ** 0.5
    freqs = np.arange(-side / 2, side / 2 + 0.01, 0.25) / 2
    wave = np.exp(-2j * np.pi * np.outer(freqs, c))

    def r2(frame):
        q = frame[disc] - frame[disc].mean()
        if q.std() < 1:
            return np.nan
        z = np.zeros((side, side))
        z[disc] = q
        power, best = np.abs(wave @ z @ wave.T), 0.0
        for i, j in zip(*np.unravel_index(power.argsort(None)[::-1][:12], power.shape)):
            phase = 2 * np.pi * (freqs[i] * y[disc] + freqs[j] * x[disc])
            design = np.c_[np.ones(len(q)), np.cos(phase), np.sin(phase)]
            best = max(best, 1 - np.sum((q - design @ np.linalg.lstsq(design, q, rcond=None)[0]) ** 2) / np.sum(q ** 2))
        return best

    compound = np.where(centre, block, np.roll(block, 1, 0))
    return tuple(float(np.nanmedian([r2(f) for f in frames_])) for frames_ in (block, compound))
