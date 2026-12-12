"""Loading and measures for dandiset 001203 (Mills et al. 2026, ASt).

The files are streamed from the DANDI archive at the pinned version; nothing is
written to disk. Arrays are read with h5py over remfile.

Where parameters come from:
- 20 s cue baseline, z-scoring of the trial-averaged rate, phasic 0 to 100 ms and
  sustained 0.1 to 19 s windows: STAR Methods, "Analysis of neural responses to cue
  delivery" (claims file, opening comment).
- 50 Hz mean-rate unit filter (spike count over recording duration): the paper's
  code, scripts/utils/discall.py, as cited in the claims file.
- Responsive neurons, Wilcoxon signed-rank at alpha 0.01 with mean z above 2 or
  below -2: STAR Methods, "Statistical analysis" (claims file, opening comment).
- Freezing below 0.08 cm per frame for all body points, darting when the haunch
  ("center point of the mouse rear body") reaches 45 cm/s: STAR Methods,
  "Behavioral analysis of two-tone discrimination task". How missing points and
  "total displacement" are read is in freeze_dart.
- Paired or unpaired imaging mice: the session description of each file.
- Pixel scale: an assumption. The files give pose in pixels and no scale. The
  operant chamber floor is 30 x 40 cm (STAR Methods, same section); the scale is
  taken as 40 cm over the 0.5 to 99.5 percentile extent of all body points along
  the longer image axis. This assumes the mouse reaches the walls and the camera
  sees the whole floor.
- Calcium z: mean fluorescence over trials of a CS type, z-scored on the 10 s
  before cue onset; short 0 to 1 s, long 1 to 10 s (STAR Methods, "Statistical
  analysis of calcium recordings"). The imaged clips start about 9.6 s before cue
  onset, so the baseline holds what the clip has of those 10 s.
- The 1/15 s grid for calcium traces is the files' frame interval (standard
  choice that cannot change a result).
"""

import functools

import h5py
import numpy as np
import pandas as pd
import remfile
import requests

DANDISET = "001203"
VERSION = "0.261103.1719"
API = "https://api.dandiarchive.org/api"

POSE_NODES = [
    "Haunch", "LeftArm", "LeftEarBase", "LeftEarTip", "LeftLeg", "Nose", "RightArm",
    "RightEarBase", "RightEarTip", "RightLeg", "Shoulders", "SkullBase", "TailBase", "TailSeg",
]
CHAMBER_LONG_CM = 40.0
FREEZE_CM_PER_FRAME = 0.08
DART_CM_PER_S = 45.0


@functools.lru_cache(maxsize=1)
def assets():
    """All assets of the pinned version, as a DataFrame of path, asset_id and size."""
    rows, url = [], f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        d = r.json()
        rows += [(a["path"], a["asset_id"], a["size"]) for a in d["results"]]
        url = d.get("next")
    return pd.DataFrame(rows, columns=["path", "asset_id", "size"])


def s3_url(path):
    aid = assets().set_index("path").loc[path, "asset_id"]
    r = requests.head(f"{API}/assets/{aid}/download/", allow_redirects=False, timeout=60)
    return r.headers["location"]


def open_nwb(path):
    return h5py.File(remfile.File(s3_url(path)), "r")


def _str(x):
    return x.decode() if isinstance(x, bytes) else str(x)


# ---------------------------------------------------------------- inventory

def ephys_files():
    """NWB files with ephys, with subject, recording system and the duplicate flag."""
    a = assets()
    a = a[a.path.str.endswith(".nwb") & a.path.str.contains("ecephys")].copy()
    a["subject"] = a.path.str.split("/").str[0].str.replace("sub-", "", regex=False)
    a["system"] = np.where(a.path.str.contains("NPX"), "Neuropixels", "Open Ephys")
    return a.sort_values("path").reset_index(drop=True)


def imaging_files():
    """Imaging NWB files: discrimination sessions and contextual fear sessions."""
    a = assets()
    a = a[a.path.str.endswith(".nwb") & a.path.str.contains("image") & ~a.path.str.contains("ecephys")].copy()
    a["subject"] = a.path.str.split("/").str[0].str.replace("sub-", "", regex=False)
    a["session"] = np.where(a.subject.str.contains("Day4|CFC"), "context", "discrimination")
    return a.sort_values("path").reset_index(drop=True)


# ---------------------------------------------------------------- Open Ephys sessions

def load_oe(path, pose=False):
    """One Open Ephys session: curated units, trials table and, optionally, pose."""
    with open_nwb(path) as f:
        U = f["units"]
        idx = U["spike_times_index"][()]
        st = U["spike_times"][()]
        spikes = np.split(st, idx[:-1])
        names = [_str(x) for x in U["unit_name"][()]]
        es = f["acquisition/ElectricalSeries"]
        duration = es["data"].shape[0] / es["starting_time"].attrs["rate"]
        loc = sorted({_str(x) for x in f["general/extracellular_ephys/electrodes/location"][()]})
        T = f["intervals/trials"]
        trials = pd.DataFrame({
            "start": T["start_time"][()], "stop": T["stop_time"][()],
            "type": [_str(x) for x in T["trial_type"][()]],
        })
        out = dict(path=path, subject=_str(f["general/subject/subject_id"][()]),
                   location=loc, spikes=spikes, unit_names=names, duration=duration,
                   trials=trials, identifier=_str(f["identifier"][()]))
        if pose:
            out["pose"] = read_pose(f)
    out["rate"] = np.array([len(s) for s in out["spikes"]]) / out["duration"]
    return out


def read_pose(f):
    """Pose of all 14 nodes as (time, nodes, xy) in pixels, with frame times."""
    g = f["processing/behavior/PoseEstimationTrack0"]
    xy = np.stack([g[f"PoseEstimationSeries{n}/data"][()] for n in POSE_NODES], axis=1)
    with_ts = [n for n in POSE_NODES if "timestamps" in g[f"PoseEstimationSeries{n}"]]
    if with_ts:
        t = g[f"PoseEstimationSeries{with_ts[0]}/timestamps"][()]
    else:
        st = g[f"PoseEstimationSeries{POSE_NODES[0]}/starting_time"]
        t = st[()] + np.arange(xy.shape[0]) / st.attrs["rate"]
    return dict(t=t, xy=xy.astype(np.float32))


def cue_onsets(trials):
    """CS onsets of an Open Ephys session: shock and reward tone starts, and reward tone durations."""
    sh = trials[trials.type == "shock_stimulus_presentation"].sort_values("start")
    rw = trials[trials.type == "reward_stimulus_presentation"].sort_values("start")
    return sh.start.to_numpy(), rw.start.to_numpy(), (rw.stop - rw.start).to_numpy()


def first_entry_latency(trials, onsets):
    """Time from each onset to the first port entry at or after it."""
    pe = np.sort(trials[trials.type == "port_entry"].start.to_numpy())
    i = np.searchsorted(pe, onsets)
    lat = np.full(len(onsets), np.inf)
    ok = i < len(pe)
    lat[ok] = pe[i[ok]] - onsets[ok]
    return lat


def bin_counts(spikes, events, t0, t1, binsize):
    """Spike counts, events x bins, in [t0, t1) around each event."""
    edges = np.arange(t0, t1 + binsize / 2, binsize)
    out = np.empty((len(events), len(edges) - 1))
    for k, e in enumerate(events):
        lo, hi = np.searchsorted(spikes, [e + edges[0], e + edges[-1]])
        out[k] = np.histogram(spikes[lo:hi] - e, edges)[0]
    return out, edges[:-1] + binsize / 2


def z_trace(counts, centers, binsize, base=(-20.0, 0.0)):
    """Trial-averaged rate z-scored on the baseline bins; NaN when the baseline SD is 0."""
    rate = counts.mean(0) / binsize
    b = (centers > base[0]) & (centers < base[1])
    sd = rate[b].std(ddof=1)
    if sd == 0:
        return np.full_like(rate, np.nan)
    return (rate - rate[b].mean()) / sd


def window_mean(z, centers, lo, hi):
    m = (centers > lo) & (centers < hi)
    return np.nanmean(z[..., m], axis=-1)


def signed_rank_class(spikes, events, win, base, mean_z, alpha=0.01, zthr=2.0):
    """Excited (1), inhibited (-1) or neither (0): signed-rank of per-trial rates and mean z."""
    from scipy.stats import wilcoxon
    r = np.array([np.sum((spikes >= e + win[0]) & (spikes < e + win[1])) for e in events]) / (win[1] - win[0])
    b = np.array([np.sum((spikes >= e + base[0]) & (spikes < e + base[1])) for e in events]) / (base[1] - base[0])
    d = r - b
    if np.all(d == 0):
        return 0
    p = wilcoxon(r, b).pvalue
    if p < alpha and mean_z > zthr:
        return 1
    if p < alpha and mean_z < -zthr:
        return -1
    return 0


# ---------------------------------------------------------------- behavior from pose

def pixel_scale(xy):
    """cm per pixel, from the chamber's long side (40 cm) and the extent of all body points."""
    pts = xy.reshape(-1, 2)
    pts = pts[np.isfinite(pts).all(1)]
    ext = np.percentile(pts, 99.5, axis=0) - np.percentile(pts, 0.5, axis=0)
    return CHAMBER_LONG_CM / ext.max(), ext


def freeze_dart(pose, cm_per_px, mode="each"):
    """Per frame: freezing and darting (haunch >= 45 cm/s; a missing haunch is not darting).

    Freezing, "total displacement of ALL mouse body points was less than 0.08 cm per frame"
    (STAR Methods), read three ways:
    - "each": every one of the 14 points moves less than 0.08 cm. A frame with a missing point
      (here or in the frame before) is not scored: NaN, left out of the shares.
    - "sum": the summed displacement of the 14 points is below 0.08 cm; missing points as "each".
    - "lenient": the first attempt's reading, kept as a variant: missing points count as still,
      with at least 7 points present.
    Freezing is returned as float (1, 0 or NaN), darting as bool.
    """
    xy, t = pose["xy"], pose["t"]
    disp = np.linalg.norm(np.diff(xy, axis=0), axis=2) * cm_per_px  # frames-1 x nodes
    valid = np.isfinite(disp)
    if mode == "lenient":
        still = np.where(valid, disp < FREEZE_CM_PER_FRAME, True)
        freeze = (still.all(1) & (valid.sum(1) >= len(POSE_NODES) // 2)).astype(float)
    else:
        if mode == "each":
            freeze = (disp < FREEZE_CM_PER_FRAME).all(1).astype(float)
        else:
            freeze = (disp.sum(1) < FREEZE_CM_PER_FRAME).astype(float)
        freeze[~valid.all(1)] = np.nan
    dt = np.diff(t)
    speed = disp[:, POSE_NODES.index("Haunch")] / dt
    dart = np.nan_to_num(speed, nan=0.0) >= DART_CM_PER_S
    return np.r_[np.nan, freeze], np.r_[False, dart]


def zero_motion_share(pose):
    """Share of frame pairs in which every point present in both frames has exactly the same position."""
    d = np.linalg.norm(np.diff(pose["xy"], axis=0), axis=2)
    ok = np.isfinite(d).any(1)
    return float((np.nan_to_num(d, nan=0.0) == 0).all(1)[ok].mean())


def fraction_in(t, flag, starts, dur):
    """Fraction of scored frames flagged within [start, start + dur) for each start (NaN frames left out)."""
    flag = np.asarray(flag, dtype=float)
    out = np.full(len(starts), np.nan)
    for k, s in enumerate(starts):
        lo, hi = np.searchsorted(t, [s, s + dur])
        if hi > lo and np.isfinite(flag[lo:hi]).any():
            out[k] = np.nanmean(flag[lo:hi])
    return out


def transient_count(x, k):
    """Calcium transients: upward crossings of mean + k SD, each excursion above the threshold counted once."""
    above = x > x.mean() + k * x.std()
    return int(np.sum(above[1:] & ~above[:-1]) + above[0])


def bout_onsets(t, flag, min_dur, min_gap=1.0):
    """Onset times of runs of flagged frames lasting at least min_dur s, at least min_gap s apart."""
    f = np.r_[False, flag, False].astype(int)
    d = np.diff(f)
    on, off = np.where(d == 1)[0], np.where(d == -1)[0]
    keep = (t[np.minimum(off, len(t) - 1)] - t[on]) >= min_dur
    ons = t[on[keep]]
    if len(ons) == 0:
        return ons
    sel = [ons[0]]
    for x in ons[1:]:
        if x - sel[-1] >= min_gap:
            sel.append(x)
    return np.array(sel)


# ---------------------------------------------------------------- imaging

def load_imaging(path, pose=False, deconvolved=False):
    """One imaging session: raw fluorescence (frames x ROIs) with times, trials, CS and port events."""
    with open_nwb(path) as f:
        if "processing/ophys/Fluorescence/RoiResponseSeries" not in f:
            F, ts = np.empty((0, 0)), np.empty(0)
        else:
            R = f["processing/ophys/Fluorescence/RoiResponseSeries"]
            F = R["data"][()]
        if F.size == 0:
            pass
        elif "timestamps" in R:
            ts = R["timestamps"][()]
        else:
            st = R["starting_time"]
            ts = st[()] + np.arange(F.shape[0]) / st.attrs["rate"]
        desc = _str(f["session_description"][()])
        out = dict(path=path, F=F, t=ts, genotype=_str(f["general/subject/genotype"][()]),
                   subject=_str(f["general/subject/subject_id"][()]), session_description=desc,
                   group=imaging_group(desc))
        if deconvolved:
            out["D"] = f["processing/ophys/Fluorescence/Deconvolved/data"][()]
        T = f["intervals/trials"]
        cols = {"start": T["start_time"][()], "stop": T["stop_time"][()]}
        for c in ("trial_type", "timing_correction_status"):
            if c in T:
                cols[c] = [_str(x) for x in T[c][()]]
        out["trials"] = pd.DataFrame(cols)
        if "processing/behavior/stimulus_events" in f:
            S = f["processing/behavior/stimulus_events"]
            out["cs"] = pd.DataFrame({"onset": S["start_time"][()],
                                      "type": [_str(x) for x in S["trial_type"][()]]})
            out["port"] = f["processing/behavior/port_entries/start_time"][()]
        if pose:
            out["pose"] = read_pose(f)
    return out


def imaging_group(description):
    """Paired or unpaired, from the session description ("CS-tone paired with US delivery" or
    "CS-tone an US delivery are unpaired"); None for the contextual fear sessions."""
    d = description.lower()
    if "unpaired" in d:
        return "unpaired"
    if "paired with" in d:
        return "paired"
    return None


def imaged_trials(s, corrected_only=True):
    """CS onsets of the imaged trials: each trial's first CS event of its type inside the clip."""
    tr = s["trials"]
    rows = []
    for _, r in tr.iterrows():
        if r.get("trial_type") not in ("Reward", "Shock"):
            continue
        if corrected_only and r.get("timing_correction_status") != "corrected":
            continue
        cs = s["cs"]
        m = (cs.onset > r.start) & (cs.onset < r.stop) & (cs.type == r.trial_type)
        if m.any():
            rows.append((cs.onset[m].iloc[0], r.trial_type))
    return pd.DataFrame(rows, columns=["onset", "type"])


def ca_traces(F, t, onsets, t0=-10.0, t1=10.0, dt=1 / 15):
    """Fluorescence on a common grid around each onset: trials x time x ROIs (NaN outside the clip)."""
    grid = np.arange(t0, t1 + dt / 2, dt)
    out = np.full((len(onsets), len(grid), F.shape[1]), np.nan)
    for k, e in enumerate(onsets):
        lo, hi = np.searchsorted(t, [e + t0 - 0.2, e + t1 + 0.2])
        if hi - lo < 3:
            continue
        tt = t[lo:hi] - e
        # clips are separate; keep only the contiguous run containing the onset
        gap = np.where(np.diff(tt) > 1.0)[0]
        seg_lo, seg_hi = 0, len(tt)
        for g in gap:
            if tt[g] < 0:
                seg_lo = g + 1
            else:
                seg_hi = g + 1
                break
        tt = tt[seg_lo:seg_hi]
        ff = F[lo + seg_lo:lo + seg_hi]
        inside = (grid >= tt[0]) & (grid <= tt[-1])
        for j in range(F.shape[1]):
            out[k, inside, j] = np.interp(grid[inside], tt, ff[:, j])
    return out, grid


def ca_z(traces, grid, base=(-10.0, 0.0)):
    """Per ROI, trial-averaged trace z-scored on the baseline: ROIs x time."""
    m = np.nanmean(traces, axis=0).T
    b = (grid >= base[0]) & (grid < base[1])
    mu = np.nanmean(m[:, b], axis=1, keepdims=True)
    sd = np.nanstd(m[:, b], axis=1, ddof=1, keepdims=True)
    return (m - mu) / sd
