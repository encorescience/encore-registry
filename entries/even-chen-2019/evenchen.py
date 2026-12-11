"""Loading and measures for dandiset 000121, the delay-period recordings of Even-Chen, Sheffer,
Vyas, Ryu & Shenoy (2019), PLoS Comput Biol 15(2):e1006808, doi:10.1371/journal.pcbi.1006808.

Each NWB file holds one session of one monkey (Jenkins, "J", or Reggie, "R"): a trials table
(target position in mm, go cue, target shown time, target acquisition times, success flag,
save_tag block), threshold crossings of 192 electrodes as 192 units (units 0 to 95 the M1 array,
96 to 191 the PMd array, by their electrode group), and hand position in mm at 1000 Hz (updated
about 60 times per second). Files are streamed from the archive at the pinned version; nothing
is written to disk. Only the PMd units, the trials and the hand x, y are read.

Where the parameters come from:

- Delay activity: threshold crossings of the 96 PMd channels counted in the 200 ms before the go
  cue, as a rate in spikes/s (claims file, opening comment; Methods, "Threshold crossings
  recorded on the array's 96 electrodes ... were binned during the 200 ms prior to the go cue").
- Day baseline (claims file, O1): from each channel's rate its average rate for that day is
  subtracted (Methods, Neural recording, "we subtracted from each channel's instantaneous firing
  rate its average rate (for that day)"). Reading (a), `day_rate`: all spikes of the session over
  its observed duration; reading (b): the mean of the day's analysed delay windows (computed in
  the notebook).
- Delayed trials: the Methods remove trials without delay. Trials whose delay is shorter than
  the 200 ms window (`MIN_DELAY_S`) cannot hold a delay window; in this dataset those are the
  trials with a delay of 0 or 1 ms (shown in the notebook). Choosing 200 ms is a standard choice
  that only separates those two groups from the 300 to 1000 ms delays.
- Hand speed (claims file, O3): reading (a) finite differences between the tracker's frames
  (Methods, "polling at 60 frames/s"). The 1 kHz series holds each frame until the next one, so
  the frames are taken at the samples where the position changes and differenced over their own
  times; reading (b) a Gaussian
  smoothing of SD 20 ms (the claims file's standard choice) of the 1 kHz series before
  differentiating. The maximum is searched from the go cue to the first target
  acquisition after it (claims file, O3).
- Movement onset (claims file, O4): (a) the last time before the peak speed at which speed is
  below 10% of the peak; (b) the first time after the go cue at which speed exceeds 50 mm/s.
- Target-onset aligned counts for the time course (claim plane-timecourse) are kept in 25 ms
  bins from 300 ms before to 800 ms after the target was shown (`TC_EDGES`); the bin width is
  the claims file's step, and the span a standard choice that covers the delays.
"""

from __future__ import annotations

import h5py
import numpy as np
import pandas as pd
import remfile
from dandi.dandiapi import DandiAPIClient
from scipy.ndimage import gaussian_filter1d

DANDISET_ID = "000121"
DANDISET_VERSION = "0.261209.0511"

WINDOW_S = 0.2            # delay window before the go cue (Methods)
MIN_DELAY_S = 0.2         # trials with a shorter delay hold no delay window (see docstring)
HAND_FPS = 60.0           # Methods, Polaris tracker
SMOOTH_SD_MS = 20.0       # claims file, O3 (b)
ONSET_FRACTION = 0.10     # claims file, O4 (a)
ONSET_THRESHOLD = 50.0    # mm/s, claims file, O4 (b)
TC_EDGES = np.round(np.arange(-0.3, 0.8001, 0.025), 3)   # s from target shown

# Sessions and the configuration the paper's Methods give for each date.
METHODS_CONFIG = {
    ("J", "2015-10-09"): "ring", ("J", "2015-10-15"): "ring", ("J", "2015-10-26"): "ring",
    ("J", "2015-10-27"): "ring",
    ("J", "2015-09-24"): "horizontal", ("J", "2015-09-25"): "horizontal",
    ("J", "2015-09-29"): "horizontal", ("J", "2015-09-30"): "horizontal",
    ("J", "2015-10-01"): "vertical", ("J", "2015-10-02"): "vertical",
    ("J", "2015-10-07"): "vertical", ("J", "2015-10-08"): "vertical",
    ("J", "2016-01-27"): "3-rings", ("J", "2016-01-28"): "3-rings",
    ("J", "2016-01-29"): "3-rings", ("J", "2016-02-02"): "3-rings",
    ("R", "2017-01-24"): "ring", ("R", "2017-01-25"): "ring",
    ("R", "2017-01-17"): "horizontal", ("R", "2017-01-18"): "horizontal",
    ("R", "2017-01-15"): "vertical", ("R", "2017-01-16"): "vertical",
    ("R", "2017-01-19"): "3-rings",
}


def client_assets():
    """The dandiset's NWB assets at the pinned version, sorted by path."""
    ds = DandiAPIClient().get_dandiset(DANDISET_ID, DANDISET_VERSION)
    return sorted(ds.get_assets(), key=lambda a: a.path)


def open_asset(asset):
    url = asset.get_content_url(follow_redirects=1, strip_query=True)
    return h5py.File(remfile.File(url), "r")


def session_key(path):
    """(monkey, date) from an asset path such as sub-Reggie/sub-Reggie_ses-20170119T123128_..."""
    monkey = "J" if "Jenkins" in path else "R"
    s = path.split("_ses-")[1][:8]
    return monkey, f"{s[:4]}-{s[4:6]}-{s[6:8]}"


def ragged(group, name):
    data = group[name][:]
    index = group[name + "_index"][:]
    return np.split(data, index[:-1])


def classify_layout(xy):
    """Configuration read from the distinct target positions (mm) of a session."""
    r = np.round(np.hypot(xy[:, 0], xy[:, 1]))
    if np.all(np.abs(xy[:, 1]) < 1e-6):
        return "x-axis line"
    if np.all(np.abs(xy[:, 0]) < 1e-6):
        return "y-axis line"
    radii = sorted(set(r))
    if len(radii) == 1:
        return f"ring {len(xy)} at {radii[0]:.0f} mm"
    if len(radii) == 3 and all(np.sum(r == v) == 16 for v in radii):
        return "3 rings of 16"
    return "mixed"


def first_after(times, t0):
    t = times[np.isfinite(times) & (times >= t0)] if np.isfinite(t0) else np.array([])
    return t[0] if len(t) else np.nan


def hand_kinematics(hand_xy, t_go, t_acq, t_held):
    """Speed readings, maximum speed, its position, onset and times for one trial.

    hand_xy is the session's 1 kHz hand position (mm) with sample i at time i / 1000 s.
    Returns a dict; values are NaN when the window holds missing samples.
    """
    out = {}
    if not (np.isfinite(t_go) and np.isfinite(t_acq)) or t_acq <= t_go:
        return out
    i0 = int(round((t_go - 0.3) * 1000))
    i1 = int(round((t_acq + 0.1) * 1000))
    i0 = max(i0, 0)
    seg = hand_xy[i0:i1]
    if len(seg) < 50 or np.isnan(seg).any():
        return out
    t = (i0 + np.arange(len(seg))) / 1000.0
    # (a) finite differences between the tracker's frames: the samples where the held position
    # changes are the frame times (about 60 per second)
    fr = np.flatnonzero(np.r_[True, np.any(np.diff(seg, axis=0) != 0, axis=1)])
    if len(fr) < 3:
        return out
    tf = t[fr]
    vf = np.hypot(*np.gradient(seg[fr], tf, axis=0).T)
    speed_a = np.interp(t, tf, vf)
    # (b) Gaussian smoothing, SD 20 ms, then differences at 1 kHz
    sm = gaussian_filter1d(seg, SMOOTH_SD_MS, axis=0, mode="nearest")
    speed_b = np.hypot(*np.gradient(sm, 0.001, axis=0).T)
    win = (t >= t_go) & (t <= t_acq)
    for lab, sp, pos in (("a", speed_a, seg), ("b", speed_b, sm)):
        iw = np.flatnonzero(win)
        k = iw[np.argmax(sp[iw])]
        peak = sp[k]
        out[f"vmax_{lab}"] = peak
        out[f"xmax_{lab}"], out[f"ymax_{lab}"] = pos[k, 0] / 10.0, pos[k, 1] / 10.0   # cm
        below = np.flatnonzero((sp[:k] < ONSET_FRACTION * peak) & (t[:k] >= t_go - 0.1))
        out[f"onset_frac_{lab}"] = t[below[-1]] if len(below) else np.nan
        above = np.flatnonzero((sp > ONSET_THRESHOLD) & (t >= t_go))
        out[f"onset_thr_{lab}"] = t[above[0]] if len(above) else np.nan
    return out


def load_session(asset, kinematics=True):
    """Trials, PMd delay counts, target-aligned counts, day rates and hand measures of a session.

    Returns a dict: `trials` (DataFrame of the outward trials, target in cm), `counts` (trials x 96
    spike counts in the 200 ms before the go cue, NaN where there is no go cue), `tc` (trials x 96
    x bins, counts in TC_EDGES bins from target shown, -1 after the go cue or where missing),
    `day_rate` (96 rates, spikes/s over the observed time) and `n_center` (trials to the
    center target).
    """
    monkey, date = session_key(asset.path)
    f = open_asset(asset)
    tr = f["intervals/trials"]
    pos = np.array(tr["target_pos"][:]).reshape(-1, 3)
    out = np.hypot(pos[:, 0], pos[:, 1]) > 0
    go = tr["go_cue_time"][:]
    shown = tr["target_shown_time"][:]
    acq_lists = ragged(tr, "target_acquire_times")
    acq = np.array([first_after(a, g) for a, g in zip(acq_lists, go)])
    df = pd.DataFrame({
        "monkey": monkey, "date": date, "trial": np.arange(len(go)),
        "tx": pos[:, 0] / 10.0, "ty": pos[:, 1] / 10.0,
        "succ": tr["is_successful"][:].astype(bool), "go": go, "shown": shown,
        "delay": go - shown, "acq": acq, "held": tr["target_held_time"][:],
        "start": tr["start_time"][:], "save_tag": tr["save_tag"][:],
        "decode_on": tr["decode_on"][:].astype(bool),
        "is_delay_task": tr["is_delay_task"][:].astype(bool),
    })
    n_center = int((~out).sum())
    df = df[out].reset_index(drop=True)
    df["dist"] = np.hypot(df.tx, df.ty)
    df["layout"] = classify_layout(np.unique(pos[out, :2], axis=0))
    df["methods_task"] = METHODS_CONFIG.get((monkey, date), "not in paper")

    # PMd units: electrode group whose location names the premotor cortex
    groups = [f[r].name for r in f["units/electrode_group"][:]]
    locs = {g: f[g].attrs["location"] for g in set(groups)}
    pmd = np.array(["pre-motor" in locs[g].lower() or "pmd" in locs[g].lower() for g in groups])
    units = np.flatnonzero(pmd)
    assert len(units) == 96, len(units)
    idx = f["units/spike_times_index"][:]
    starts = np.concatenate([[0], idx[:-1]])
    lo, hi = starts[units[0]], idx[units[-1]]
    assert np.all(np.diff(units) == 1)
    st_all = f["units/spike_times"][lo:hi]
    obs = f["units/obs_intervals"][:]
    obs_idx = f["units/obs_intervals_index"][:]
    go_o = df.go.to_numpy()
    sh_o = df.shown.to_numpy()
    counts = np.full((len(df), 96), np.nan)
    nb = len(TC_EDGES) - 1
    tc = np.full((len(df), 96, nb), -1, dtype=np.int16)
    day_rate = np.zeros(96)
    ok = np.isfinite(go_o)
    for j, u in enumerate(units):
        st = st_all[starts[u] - lo: idx[u] - lo]
        o0 = obs_idx[u - 1] if u > 0 else 0
        dur = np.sum(obs[o0:obs_idx[u], 1] - obs[o0:obs_idx[u], 0])
        day_rate[j] = len(st) / dur
        counts[ok, j] = (np.searchsorted(st, go_o[ok]) - np.searchsorted(st, go_o[ok] - WINDOW_S))
        edges = sh_o[ok, None] + TC_EDGES[None, :]
        c = np.searchsorted(st, edges.ravel()).reshape(edges.shape)
        cc = np.diff(c, axis=1).astype(np.int16)
        valid = edges[:, 1:] <= go_o[ok, None] + 1e-9
        cc[~valid] = -1
        tc[ok, j] = cc
    counts_rate = counts / WINDOW_S

    if kinematics:
        hand = f["processing/behavior/Position/Hand/data"][:, :2]
        rate = f["processing/behavior/Position/Hand/starting_time"].attrs["rate"]
        t0 = f["processing/behavior/Position/Hand/starting_time"][()]
        assert abs(rate - 1000) < 1e-6 and abs(t0) < 1e-9
        rows = []
        for g, a, h in zip(df.go, df.acq, df.held):
            rows.append(hand_kinematics(hand, g, a, h))
        kin = pd.DataFrame(rows, index=df.index)
        df = pd.concat([df, kin], axis=1)
        # where the hand is at the first acquisition, to check that target_pos is in hand mm
        ia = np.round(df.acq.to_numpy() * 1000)
        good = np.isfinite(ia) & (ia < len(hand))
        hx = np.full(len(df), np.nan)
        hy = np.full(len(df), np.nan)
        hx[good] = hand[ia[good].astype(int), 0]
        hy[good] = hand[ia[good].astype(int), 1]
        df["hand_acq_x"], df["hand_acq_y"] = hx / 10.0, hy / 10.0
        del hand
    f.close()
    return {"trials": df, "rate": counts_rate, "tc": tc, "day_rate": day_rate,
            "n_center": n_center}


def describe_file(asset):
    """Descriptions of the trials table's columns, the electrode group of each unit range and the
    hand series' rate, unit and frame interval.

    The frame interval is the median time between changes of the held position, over 60 s from
    the middle of the session (the span is a standard choice).
    """
    f = open_asset(asset)
    tr = f["intervals/trials"]
    cols = {k: tr[k].attrs.get("description", "") for k in tr.keys() if isinstance(tr[k], h5py.Dataset)}
    groups = [f[r].name for r in f["units/electrode_group"][:]]
    ranges = []
    for g in dict.fromkeys(groups):
        k = [i for i, x in enumerate(groups) if x == g]
        ranges.append((g, f[g].attrs["location"], k[0], k[-1], len(k)))
    h = f["processing/behavior/Position/Hand"]
    n = h["data"].shape[0]
    seg = h["data"][n // 2: n // 2 + 60000, :2]
    ch = np.flatnonzero(np.any(np.diff(seg, axis=0) != 0, axis=1))
    hand = {"rate (Hz)": float(h["starting_time"].attrs["rate"]), "unit": h["data"].attrs.get("unit"),
            "conversion": float(h["data"].attrs.get("conversion", np.nan)),
            "frame interval (ms)": float(np.median(np.diff(ch))) if len(ch) > 1 else np.nan}
    f.close()
    return cols, ranges, hand


def load_all(assets=None, kinematics=True, verbose=True):
    """load_session over every asset; returns a list of the session dicts."""
    import time
    assets = assets if assets is not None else client_assets()
    sessions = []
    for a in assets:
        t = time.time()
        s = load_session(a, kinematics=kinematics)
        s["path"] = a.path
        sessions.append(s)
        if verbose:
            print(f"{a.path.split('/')[1][:32]}: {len(s['trials'])} outward trials, "
                  f"{time.time() - t:.0f} s", flush=True)
    return sessions


# ---------------------------------------------------------------- measures

def task_of(df):
    """The task as the data show it, named with the paper's terms where the layout fixes it."""
    lay = df.layout
    return np.select([lay.str.startswith("ring"), lay == "x-axis line", lay == "y-axis line",
                      lay == "3 rings of 16"], ["ring", "horizontal", "vertical", "3-rings"],
                     "mixed")


def condition_means(X, labels):
    """Mean of the rows of X for each label; returns (unique labels, means)."""
    u, inv = np.unique(labels, return_inverse=True)
    sums = np.zeros((len(u), X.shape[1]))
    np.add.at(sums, inv, X)
    n = np.bincount(inv)
    return u, sums / n[:, None]


def pca(M, d=None):
    """PCA of the rows of M, mean-centred; returns (mean, components d x n, explained fractions)."""
    mu = M.mean(0)
    U, S, Vt = np.linalg.svd(M - mu, full_matrices=False)
    ev = S ** 2 / np.sum(S ** 2)
    return mu, (Vt if d is None else Vt[:d]), ev


def fit_plane(Z, xy):
    """Sequential regression of target x then y on scores Z (Eq 1, no intercept), y in the null
    space of the x coefficients. Returns beta_x, beta_y (in Z coordinates)."""
    bx = np.linalg.lstsq(Z, xy[:, 0], rcond=None)[0]
    P = np.eye(Z.shape[1]) - np.outer(bx, bx) / (bx @ bx)
    by = np.linalg.lstsq(Z @ P, xy[:, 1], rcond=None)[0]
    by = P @ by
    return bx, by


def orthonormal(*vecs):
    Q, _ = np.linalg.qr(np.column_stack(vecs))
    return Q


def on_off(dev, axis_dir):
    """Split deviations (n x 2) into on-axis and off-axis components along unit vectors (n x 2)."""
    on = np.sum(dev * axis_dir, 1)
    perp = np.column_stack([-axis_dir[:, 1], axis_dir[:, 0]])
    off = np.sum(dev * perp, 1)
    return on, off
