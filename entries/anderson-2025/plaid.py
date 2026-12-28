"""Loading and bout measures for the thermal plaid experiments of Anderson et al. (2025), on DANDI.

Datasets, each at the version the paper cites (Data Availability statement): Plaid 000888, Replay 000889,
Plaid hyperparameter set 000485, Replay hyperparameter set 000486.

Where each parameter comes from. "Code" is github.com/haesemeyer/plaid_pub at commit
5622720eeef34532c281a56894f0ddc2d6a4b685, and the letters are the shared methods of claims/anderson-2025.yaml.

- Phase codes 0 (habituation), 1 (baseline), 9 (Plaid or Replay), and a burn-in of 5 min of tracked frames dropped
  from phase 9: shared method P (loading.py).
- Temperature from laser power: shared method T (processing.predict_temperature, utility.mean_fill_nan).
- Bouts: vigor window 10 frames, threshold 0.1 rad, 20 to 75 frames, position smoothing 7 frames SD, heading repair
  above 1 rad over up to 10 frames: shared method B (Methods, Swim bout identification; processing.py).
  Displacement and turn angle use 5 frames before the start and 5 after the end (Methods). The code's window after
  the end holds 4 frames; that version is kept beside it (`disp4`, `turn4`).
- Interbout interval: from the previous bout of 20 to 75 frames, before bouts with missing kinematics are dropped
  (shared method B; processing.py).
- The edge distance needs the arena's center; it is applied by `edge_mask` with the center the notebook finds from
  the tracked positions (shared method E).

Standard choices that cannot change a result: every 25th tracked frame is kept for the position map.
"""

import hashlib
import re
from concurrent.futures import ProcessPoolExecutor

import h5py
import numba
import numpy as np
import remfile
import requests
from scipy.ndimage import gaussian_filter1d

VERSION = "0.241014.2127"
DATASETS = {"Plaid": "000888", "Replay": "000889", "HyperPlaid": "000485", "HyperReplay": "000486"}
API = "https://api.dandiarchive.org/api"

FRAME_RATE = 250
BURN_IN = 5 * 60 * FRAME_RATE       # frames (shared method P)
VIGOR_THRESHOLD = 0.1               # rad (Methods)
ARENA_RADIUS, EDGE = 50.0, 4.0      # mm (Methods; shared method E)

BEHAVIOR = "processing/Recorded behavior data/"
POSITION = BEHAVIOR + "Position/Chamber position"
HEADING = BEHAVIOR + "Heading/Fish heading"
TAIL = BEHAVIOR + "Cumulative tail angle/Cumulative tail angle"
LASER = "stimulus/presentation/IR Laser Power at Sample"
PHASE = "processing/Experimental information/Experiment phase"


def list_assets(name):
    """The assets of one dataset, by path. `name` is a key of DATASETS."""
    url = f"{API}/dandisets/{DATASETS[name]}/versions/{VERSION}/assets/?page_size=200"
    reply = requests.get(url, timeout=60)
    reply.raise_for_status()
    return sorted(reply.json()["results"], key=lambda a: a["path"])


def open_asset(asset):
    """Open one NWB file as a stream."""
    return h5py.File(remfile.File(f"{API}/assets/{asset['asset_id']}/download/"), "r")


# --- the paper's processing, ported from processing.py and utility.py ---------------------------------------------

def mean_fill_nan(a):
    """Fill gaps with the mean of the values beside them, and a gap at either end with the mean of the array."""
    a = a.copy()
    missing = np.isnan(a)
    edges = np.diff(np.r_[0, missing.astype(int), 0])
    starts, ends = np.where(edges == 1)[0], np.where(edges == -1)[0]
    mean = np.nanmean(a)
    for s, e in zip(starts, ends):
        a[s:e] = mean if s == 0 or e == a.size else (a[s - 1] + a[e]) / 2
    return a


@numba.njit(cache=True)
def predict_temperature(watts):
    """Temperature (C) from laser power at sample (W) at 250 Hz."""
    temp = np.zeros_like(watts)
    for t in range(1, temp.size):
        temp[t] = (1 - 0.0165) * temp[t - 1] + (1 / 250) * 8.8 * watts[t]
    return temp + 24


@numba.njit(cache=True)
def tail_vigor(tail, window=10):
    """SD of the tail angle in the window of frames ending at each frame."""
    out = np.ones(tail.size)
    for i in range(window, tail.size):
        out[i] = np.nanstd(tail[i - window + 1:i + 1])
    return out


@numba.njit(cache=True)
def _repair(angles, steps, threshold, ahead):
    out = np.full(angles.size, np.nan)
    i = 0
    while i < steps.size:
        if np.isnan(steps[i]) or steps[i] < threshold:
            out[i] = angles[i]
        else:
            first = i + 1
            for k in range(ahead):
                if k + first >= steps.size:
                    break
                if steps[k + first] >= threshold:
                    out[i:k + first + 1] = out[i - 1]
                    i = k + first
                    break
        i += 1
    return out


def repair_heading(angles, threshold=1.0, ahead=10):
    """Fill short stretches between two heading jumps above `threshold` with the heading before them."""
    d2 = np.diff(np.cos(angles)) ** 2 + np.diff(np.sin(angles)) ** 2
    return _repair(angles, np.r_[0, np.arccos(np.clip(1 - d2 / 2, -1, 1))], threshold, ahead)


def _window_means(values, first, last):
    """Mean of the finite values in values[first:last] for each pair, NaN when there is none.

    The code averages pandas series, which skip missing values, so a bout beside a dropped frame keeps its kinematics
    as long as one frame of each window is there.
    """
    out = np.full(first.size, np.nan)
    for i, (a, b) in enumerate(zip(first, last)):
        part = values[a:b]
        part = part[np.isfinite(part)]
        if part.size:
            out[i] = part.mean()
    return out


def find_bouts(x, y, heading, tail):
    """Every bout of 20 to 75 frames, with its kinematics (NaN when missing). x, y are smoothed, in mm."""
    vigor = tail_vigor(tail)
    step = np.r_[0, np.diff((vigor > VIGOR_THRESHOLD).astype(float))]
    starts, stops = np.where(step > 0)[0], np.where(step < 0)[0]
    if stops.size > starts.size or stops[0] < starts[0]:
        stops = stops[1:]
    starts = starts[:stops.size]
    length = stops - starts + 1
    n_candidates = starts.size
    keep = (length >= 20) & (length <= 75) & (stops < tail.size - 1)
    starts, stops = starts[keep], stops[keep]
    cos, sin = np.cos(heading), np.sin(heading)
    b = {"start": starts, "stop": stops}
    before = np.maximum(starts - 5, 0), starts
    for name, n_after in (("", 5), ("4", 4)):
        after = stops + 1, np.minimum(stops + 1 + n_after, tail.size)
        dx = _window_means(x, *after) - _window_means(x, *before)
        dy = _window_means(y, *after) - _window_means(y, *before)
        turn = (np.arctan2(_window_means(sin, *after), _window_means(cos, *after))
                - np.arctan2(_window_means(sin, *before), _window_means(cos, *before)))
        b["disp" + name] = np.hypot(dx, dy)
        b["turn" + name] = (turn + np.pi) % (2 * np.pi) - np.pi
    b["ibi"] = np.r_[np.nan, (starts[1:] - stops[:-1]) / FRAME_RATE]
    speed = np.r_[0, np.hypot(np.diff(x), np.diff(y))]
    has_speed = np.array([np.isfinite(speed[s:e + 1]).any() for s, e in zip(starts, stops)], bool)
    b["valid"] = has_speed & np.isfinite(b["disp"]) & np.isfinite(b["turn"])
    b["valid4"] = has_speed & np.isfinite(b["disp4"]) & np.isfinite(b["turn4"])
    return b, n_candidates


def autocorrelation(x, n_lags):
    """As fft_autocorr in overview_plots.py."""
    r2 = np.fft.ifft(np.abs(np.fft.fft(x)) ** 2).real
    return ((r2 / x.size - x.mean() ** 2) / x.std() ** 2)[:n_lags]


def plaid_power(x, y, x0=0.0, y0=0.0, trough=500.0, peak=2000.0, period=15.0):
    """Laser power (mW) of Equation 1 at a position in mm, with an optional offset of the pattern."""
    mid, half = (peak + trough) / 2, (peak - trough) / 2
    return mid + half * (np.sin(2 * np.pi * (x + x0) / period) + np.sin(2 * np.pi * (y + y0) / period)) / 2


def _number(text, key):
    found = re.search(rf"{key}\s+([\d.]+)\s*\[", text)
    return float(found.group(1)) if found else np.nan


def load_fish(asset):
    """Stream one file and reduce it to what the analysis needs.

    Arrays named `*_stim` are over the tracked frames of phase 9, burn-in included (300,000 frames at 250 Hz); bouts
    carry their start and stop as an index into them (`s`, `e`).
    """
    with open_asset(asset) as f:
        pos = f[POSITION + "/data"][()]
        raw_heading = f[HEADING + "/data"][()].ravel()
        tail = f[TAIL + "/data"][()]
        laser = f[LASER + "/data"][()]
        phase = f[PHASE + "/data"][()]
        clocks = [(f[p + "/timestamps"].shape[0], f[p + "/timestamps"][0], f[p + "/timestamps"][-1])
                  for p in (POSITION, HEADING, TAIL, LASER, PHASE)]
        text = f["general/experiment_description"][()].decode()
        subject = f["general/subject/subject_id"][()].decode()
        born = f["general/subject/date_of_birth"][()].decode()[:10]
        started = f["session_start_time"][()].decode()[:19]

    tracked = np.isfinite(phase)
    stim_frames = np.where(phase == 9)[0]
    index = np.full(phase.size, -1)
    index[stim_frames] = np.arange(stim_frames.size)
    temperature = predict_temperature(mean_fill_nan(laser) / 1000)

    # The code smooths the pixel positions; the files hold the same positions divided by 8 pixels per mm.
    x, y = gaussian_filter1d(pos[:, 0], 7), gaussian_filter1d(pos[:, 1], 7)
    heading = repair_heading(raw_heading)
    b, n_candidates = find_bouts(x, y, heading, tail)
    b["phase"] = phase[b["start"]]
    b["s"], b["e"] = index[b["start"]], index[b["stop"]]
    for name, frame in (("sx", b["start"]), ("ex", b["stop"])):
        b[name] = x[frame]
    for name, frame in (("sy", b["start"]), ("ey", b["stop"])):
        b[name] = y[frame]

    # Clock check: mean speed (mm/s) in the frames of bouts, and in the same frames moved by 1 s.
    speed = np.r_[0, np.hypot(np.diff(x), np.diff(y))] * FRAME_RATE
    inside = np.concatenate([np.arange(s, e + 1) for s, e in zip(b["start"], b["stop"])])
    moved = np.minimum(inside + FRAME_RATE, speed.size - 1)
    bout_speed = float(np.nanmean(speed[inside])), float(np.nanmean(speed[moved]))

    # The 5 Hz inputs of save_virtres_input_data.get_data: bins of 50 camera frames, those lying wholly in the stimulus
    # phase after the burn-in, with no dropped frame.
    late = np.zeros(phase.size, bool)
    late[stim_frames[BURN_IN:]] = True
    n5 = phase.size // 50
    whole = late[:n5 * 50].reshape(n5, 50).all(1)
    index5 = np.full(n5 + 1, -1)
    index5[:n5][whole] = np.arange(whole.sum())
    b["bin5"] = index5[np.minimum(b["start"] // 50, n5)]
    temp5 = temperature[:n5 * 50].reshape(n5, 50).mean(1)[whole]

    px, py, power = pos[stim_frames, 0], pos[stim_frames, 1], laser[stim_frames]
    # Only the text before "Original info file data" describes a Replay file itself.
    own = text.split("Original info file data")[0]
    offset = np.array([_number(text, "Plaid offset X"), _number(text, "Plaid offset Y")]) / 8
    thin = slice(None, None, 25)
    in_stim = temperature[stim_frames]
    return {
        "path": asset["path"], "subject": subject, "born": born, "started": started, "text": text, "own_text": own,
        "offset": offset, "period": _number(text, "Plaid period"),
        "trough": _number(text, "Trough power at sample"), "peak": _number(text, "Peak power at sample"),
        "n_frames": phase.size, "clocks": clocks,
        "n_tracked": int(tracked.sum()), "n_lead_missing": int(np.argmax(tracked)),
        "n_dropped_later": int((~tracked[np.argmax(tracked):]).sum()),
        "tail_missing": float(np.isnan(tail[tracked]).mean()),
        "tail_missing_stim": float(np.isnan(tail[stim_frames]).mean()),
        "position_range": np.r_[np.nanmin(pos, 0), np.nanmax(pos, 0)],
        "heading_range": (np.nanmin(raw_heading), np.nanmax(raw_heading)),
        "tail_range": (np.nanmin(tail), np.nanmax(tail)),
        "phase_frames": {int(p): int((phase == p).sum()) for p in np.unique(phase[tracked])},
        "phase_power": {int(p): tuple(np.percentile(laser[phase == p], [0, 50, 100]))
                        for p in np.unique(phase[tracked])},
        "error_no_offset": float(np.median(np.abs(plaid_power(px, py) - power) / power)),
        "xy_thin": np.c_[px, py][thin].astype(np.float32), "temp_thin": in_stim[thin].astype(np.float32),
        "power_stim": power.astype(np.float32), "bout_speed": bout_speed,
        "position_hash": hashlib.sha1(pos.tobytes()).hexdigest(), "power_hash": hashlib.sha1(power.tobytes()).hexdigest(),
        "temp_stim": in_stim.astype(np.float32),
        "gap_stim": np.diff(stim_frames, prepend=stim_frames[0] - 1).astype(np.int32),
        "autocorr": autocorrelation(in_stim[BURN_IN:], 10 * FRAME_RATE).astype(np.float32),
        "temp5": temp5, "bouts": b, "n_candidates": n_candidates,
    }


def load_dataset(name, workers=4, limit=None):
    """Every fish of one dataset, in the order of the files' paths."""
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(load_fish, list_assets(name)[:limit]))


# --- bout selection -------------------------------------------------------------------------------------------------

def edge_mask(bouts, center, reading):
    """Bouts at least 4 mm from the edge, by the position at the start ('start'), at start and end ('both'), or all
    bouts ('none', the code's variant). Shared method E."""
    if reading == "none":
        return np.ones(bouts["start"].size, bool)
    limit = ARENA_RADIUS - EDGE
    inside = np.hypot(bouts["sx"] - center[0], bouts["sy"] - center[1]) <= limit
    if reading == "both":
        inside &= np.hypot(bouts["ex"] - center[0], bouts["ey"] - center[1]) <= limit
    return inside


def arena_center(*groups):
    """Middle of the range of the tracked positions of all the fish given (shared method E)."""
    ranges = np.array([f["position_range"] for g in groups for f in g])
    return (ranges[:, :2].min(0) + ranges[:, 2:].max(0)) / 2


def select_bouts(fish, center, edge="start", phase=9, burn_in=True, ibi="before", valid="valid"):
    """One fish's bouts of a phase, as a dict of arrays. `ibi` says whether intervals are taken before edge bouts
    are dropped, or recomputed after ('after')."""
    b = fish["bouts"]
    keep = b[valid] & edge_mask(b, center, edge)
    interval = b["ibi"]
    if ibi == "after":
        interval = np.full(b["start"].size, np.nan)
        kept = np.where(keep)[0]
        interval[kept[1:]] = (b["start"][kept[1:]] - b["stop"][kept[:-1]]) / FRAME_RATE
    keep = keep & (b["phase"] == phase)
    if phase == 9:
        keep &= (b["e"] >= 0) & (b["s"] >= (BURN_IN if burn_in else 0))
    out = {k: v[keep] for k, v in b.items()}
    out["ibi"] = interval[keep]
    return out


# --- the bootstrapped KS test (shared method K) -----------------------------------------------------------------------

def ks_by_fish(sample1, sample2, rng, n_boot=10_000, max_grid=None):
    """KS statistic between two lists of per-fish values, and its p from resampling whole fish of both groups.

    As utility.ks_bootstrap_test_by_fish. The statistic of each resample is computed from per-fish cumulative counts
    on the sorted distinct values (exact), or on `max_grid` quantiles of them when that is given. Returns the
    statistic, p, whether p is the code's normal approximation, and the null's 95th percentile.
    """
    from scipy.stats import norm
    fish = [np.sort(v[np.isfinite(v)]) for v in list(sample1) + list(sample2)]
    grid = np.unique(np.concatenate(fish))
    if max_grid and grid.size > max_grid:
        grid = np.unique(np.quantile(grid, np.linspace(0, 1, max_grid)))
    n1, n = len(sample1), len(fish)
    size = np.array([v.size for v in fish], float)

    def weights(draws):
        w = np.zeros((draws.shape[0], n))
        np.add.at(w, (np.arange(draws.shape[0])[:, None], draws), 1)
        return w

    w1 = np.vstack([weights(np.arange(n1)[None]), weights(rng.integers(0, n, (n_boot, n1)))])
    w2 = np.vstack([weights(np.arange(n1, n)[None]), weights(rng.integers(0, n, (n_boot, n - n1)))])
    difference = (w1 / (w1 @ size)[:, None] - w2 / (w2 @ size)[:, None]).astype(np.float32)
    stat = np.zeros(n_boot + 1)
    for first in range(0, grid.size, 8192):
        part = grid[first:first + 8192]
        counts = np.stack([np.searchsorted(v, part, side="right") for v in fish]).astype(np.float32)
        stat = np.maximum(stat, np.abs(difference @ counts).max(1))
    observed, null = stat[0], stat[1:]
    exceed = np.mean(null >= observed)
    p = exceed if exceed > 0 else norm.sf((observed - null.mean()) / null.std())
    return float(observed), float(p), bool(exceed == 0), float(np.quantile(null, 0.95))


def ks_many(sample1, sample2, rng, n_boot=1_000_000, batch=10_000, coarse=4_000, margin=0.002):
    """The test of `ks_by_fish` with many more resamples, to settle a p close to a threshold.

    The statistic of a resample is first taken on `coarse` quantiles of the pooled values, where it can only be too
    small. The resamples that miss the observed statistic by less than `margin` are computed again on every distinct
    value. With one batch the draws are those of `ks_by_fish`, so the two can be compared. Returns the statistic, p and
    the standard error of p from the number of resamples."""
    fish = [np.sort(v[np.isfinite(v)]) for v in list(sample1) + list(sample2)]
    pooled = np.concatenate(fish)
    grid = np.unique(pooled)
    n1, n = len(sample1), len(fish)
    size = np.array([v.size for v in fish], float)

    def counts(points):
        return np.stack([np.searchsorted(v, points, side="right") for v in fish]).astype(np.float32)

    def difference(first, second):
        w = []
        for draws in (first, second):
            w.append(np.zeros((len(draws), n)))
            np.add.at(w[-1], (np.arange(len(draws))[:, None], draws), 1)
        return (w[0] / (w[0] @ size)[:, None] - w[1] / (w[1] @ size)[:, None]).astype(np.float32)

    def exact(d):
        stat = np.zeros(len(d))
        for part in blocks:
            stat = np.maximum(stat, np.abs(d @ part).max(1))
        return stat

    blocks = [counts(grid[first:first + 8192]) for first in range(0, grid.size, 8192)]
    rough = counts(np.unique(np.quantile(pooled, np.linspace(0, 1, coarse), method="nearest")))
    observed = exact(difference(np.arange(n1)[None], np.arange(n1, n)[None]))[0]
    exceed = 0
    for _ in range(n_boot // batch):
        d = difference(rng.integers(0, n, (batch, n1)), rng.integers(0, n, (batch, n - n1)))
        stat = np.abs(d @ rough).max(1)
        close = (stat < observed) & (stat >= observed - margin)
        exceed += (stat >= observed).sum() + (exact(d[close]) >= observed).sum()
    p = exceed / (n_boot // batch * batch)
    return float(observed), float(p), float(np.sqrt(p * (1 - p) / (n_boot // batch * batch)))
