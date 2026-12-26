"""Loading and measures for Fischer et al. (2020), DRYAD:8gtht76k8, version 49922.

The deposit is one zip file, staged by the registry at ZIP_PATH (docs/archives/dryad.md) and read
in place, in memory. It holds six sessions: three mice, each imaged naive and expert.

Where the parameters come from
- "criterion": the claim's criterion in claims/fischer-2020.yaml, which cites the paper or MTH3.m.
- "Methods": a passage of the paper's Materials and methods.
- "standard": a choice that the paper leaves open and that is said to be one here or in the notebook.

Behaviour columns (claims file header, from the program MTH3.m): time (s), position (cm), frame
interval (s), velocity (cm/s), world, valve (1 lick-triggered reward, 2 default reward), trial
counter, licks in the frame, wheel velocity in open loop (-1 in closed loop). Worlds 3 and 4 are
the short and the long track, by their reward positions; world 5 is the black box.
"""
import hashlib
import io
import zipfile
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import stats
from scipy.ndimage import uniform_filter1d

DATASET = "8gtht76k8"
VERSION = "49922"
ZIP_NAME = "Fischer_RSC_revision_data.zip"
ZIP_PATH = Path("/tmp") / "dryad" / DATASET / VERSION / ZIP_NAME  # where the registry stages it (docs/archives/dryad.md)
ZIP_SHA256 = "ae0004f7b0593a30de8f3a62925139c49b56786300c770995f5ec30c7f84e2eb"  # Dryad's file list

# mouse -> (naive, expert) session folder. The files do not say which is which: the earlier date is
# naive (paper: naive mice were on the track for the first time), as the licking confirms.
MICE = {
    "LF191022_3": ("LF191022_3/20191119", "LF191022_3/20191204"),
    "LF191023_blue": ("LF191023_blue/20191119", "LF191023_blue/20191204"),
    "LF191024_1": ("LF191024_1/20191115", "LF191024_1/20191204"),
}
SESSIONS = [s for pair in MICE.values() for s in pair]
STAGE = {s: stage for pair in MICE.values() for s, stage in zip(pair, ("naive", "expert"))}
TIME, POS, DT, SPEED, WORLD, VALVE, TRIAL, LICKS, WHEEL = range(9)
WORLDS = {"short": 3, "long": 4}
BLACK_BOX = 5
LANDMARK = 220.0      # cm, the landmark's centre: 0 on the paper's axis (claims file header)
LANDMARK_END = 240.0  # cm
ZONE_START = {"short": 320.0, "long": 380.0}  # cm, criterion (MTH3.m)
BIN_CM = 5.0          # Methods, Population plot and population vector analysis
FIRST_BIN = -120.0    # cm from the landmark's centre: 100 cm before the landmark (criterion)
N_ROT = 500           # Methods, Neuron and axonal bouton classification
SEED_STEPS = (0, 1000, 2000, 3000, 4000)  # docs/protocol.md: the claim's seed and four more


def seed_of(claim):
    return zlib.crc32(f"fischer-2020/{claim}".encode())


# --- loading ------------------------------------------------------------------

def digest_ok():
    """Whether the staged file has the SHA-256 that Dryad lists."""
    with open(ZIP_PATH, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest() == ZIP_SHA256


def names():
    with zipfile.ZipFile(ZIP_PATH) as z:
        return [(i.filename, i.file_size) for i in z.infolist()]


def read_member(name):
    with zipfile.ZipFile(ZIP_PATH) as z:
        return z.read(name)


def member(session, suffix):
    found = [n for n, _ in names() if n.startswith(session + "/") and n.endswith(suffix)]
    if len(found) != 1:
        raise ValueError(f"{session}: {len(found)} files end in {suffix}")
    return found[0]


def load(session):
    """Behaviour, dF/F and ROI tables of one session, as deposited."""
    a = sio.loadmat(io.BytesIO(read_member(f"{session}/aligned_data.mat")))
    e = sio.loadmat(io.BytesIO(read_member(member(session, ".extra"))))
    return {
        "session": session, "mouse": session.split("/")[0], "stage": STAGE[session],
        "beh": a["behaviour_aligned"], "dF": a["dF_aligned"].astype(np.float32),
        "brightness_aligned": a["bri_aligned"].ravel(),
        "roi_ids": e["roiIDs"].ravel().astype(int),
        # roiSizes is a square matrix whose first column alone is filled
        "roi_sizes": e["roiSizes"][:, 0].astype(int), "roi_sizes_matrix": e["roiSizes"],
        "roi_coordinates": e["roiCoordinates"],
        "brightness": e["meanBrightness"].ravel(), "timestamps": e["timestamps"].ravel(),
    }


def raw_behaviour(session):
    return np.genfromtxt(io.BytesIO(read_member(member(session, ".csv"))), delimiter=";")


def raw_signal(session):
    """The .sig table: one row per imaging frame, ROI columns then neuropil columns."""
    return pd.read_csv(io.BytesIO(read_member(member(session, ".sig"))), header=None).to_numpy()


def trials(beh):
    """One row per track traversal, with frame ranges. `complete`: it ended in a reward."""
    cut = np.r_[0, np.flatnonzero(np.diff(beh[:, TRIAL]) != 0) + 1, len(beh)]
    rows = []
    for k, (a, e) in enumerate(zip(cut[:-1], cut[1:])):
        world = beh[a, WORLD]
        if world not in WORLDS.values():
            continue
        kind = "short" if world == WORLDS["short"] else "long"
        pos, valve, licks = beh[a:e, POS], beh[a:e, VALVE], beh[a:e, LICKS]
        lick_pos = pos[licks > 0]
        after = lick_pos[lick_pos >= LANDMARK_END]
        rewarded = np.flatnonzero(valve > 0)
        passed = np.flatnonzero(pos >= LANDMARK)
        zone = np.flatnonzero(pos >= ZONE_START[kind])
        box_end = cut[k + 2] if k + 2 < len(cut) and beh[e, WORLD] == BLACK_BOX else e
        rows.append({
            "kind": kind, "start": a, "end": e, "box_end": box_end, "complete": len(rewarded) > 0,
            "start_pos": pos[0], "end_pos": pos.max(), "duration": beh[a:e, DT].sum(),
            "valve": valve[rewarded[0]] if len(rewarded) else 0,
            "landmark": a + passed[0] if len(passed) else -1,
            "reward": a + rewarded[0] if len(rewarded) else -1,
            "zone": a + zone[0] if len(zone) else -1,
            "first_lick": lick_pos[0] if len(lick_pos) else np.nan,
            "first_lick_after_landmark": after[0] if len(after) else np.nan,
        })
    return pd.DataFrame(rows)


def task_score(t, column="first_lick", average="median"):
    """First lick location, long minus short trials (task-score-expert)."""
    value = t.groupby("kind")[column].agg(average)
    return value["long"] - value["short"]


# --- selection of neurons (criterion of task-engaged-neurons) -------------------

def transient_rate(dF, dt, baseline="a"):
    """Transients per minute: dF/F above six SD for at least 500 ms (Methods, Image processing).

    baseline (a): mean plus six SD of the points at or below the 70th percentile; (b) six SD of the
    whole trace, above zero.
    """
    minutes = dt.sum() / 60
    rate = np.zeros(dF.shape[1])
    for i, x in enumerate(dF.T.astype(float)):
        if baseline == "a":
            low = x[x <= np.percentile(x, 70)]
            level = low.mean() + 6 * low.std()
        else:
            level = 6 * x.std()
        up = np.r_[False, x > level, False]
        d = np.diff(up.astype(int))
        starts, ends = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
        clock = np.r_[0, np.cumsum(dt)]
        rate[i] = np.sum(clock[ends] - clock[starts] >= 0.5) / minutes
    return rate


def _average_runs(anchor, start, end):
    """The frames of each trial that go into the average, for bins (one frame) with >= 50% of trials."""
    ok = anchor >= 0
    anchor, start, end = anchor[ok], start[ok], end[ok]
    before, after = (anchor - start).max(), (end - anchor).max()
    lags = np.arange(-before, after)
    frames = anchor[:, None] + lags[None, :]
    inside = (frames >= start[:, None]) & (frames < end[:, None])
    n = inside.sum(0)
    keep = n >= 0.5 * len(anchor)
    frames, inside = frames[:, keep], inside[:, keep]
    # each trial is one unbroken run of frames: (first bin, first frame, length)
    runs = [(int(r.argmax()), int(f[r.argmax()]), int(r.sum())) for f, r in zip(frames, inside) if r.any()]
    return runs, n[keep], lags[keep]


def _average(wrapped, runs, n, shift):
    """Trial average of dF/F rotated by `shift` frames; `wrapped` is dF/F followed by itself."""
    m = np.zeros((len(n), wrapped.shape[1]), np.float32)
    for bin0, frame0, length in runs:
        m[bin0:bin0 + length] += wrapped[frame0 + shift:frame0 + shift + length]
    return m / n[:, None].astype(np.float32)


READINGS = {
    "base": {},
    "threshold (b): 3 SD": {"threshold": "b"},
    "z-score (b): all values": {"z": "b"},
    "alignment (b): largest peak": {"align": "b"},
    "reward point (b): zone entry": {"reward": "b"},
    "trial end (b): with black box": {"end": "b"},
    "active (b): 6 SD of whole trace": {"active": "b"},
}
# Not a reading of the criterion: every deposited ROI counts as active. The Methods say that ROIs with
# few transients were excluded before analysis, so the deposit may already be the active neurons.
NO_ACTIVITY_RULE = "variant: no activity rule"
READINGS_ALL = {**READINGS, NO_ACTIVITY_RULE: {"active": "none"}}


def _alignment_statistics(dF, t, seed, reward="a", end="a", n_rot=N_ROT):
    """Mean traces of each alignment and their peaks against rotations of dF/F."""
    rng = np.random.default_rng(seed)
    T, N = dF.shape
    # One rotation is drawn per repetition and shared by the neurons of a session: each neuron's own
    # null distribution is as if it were rotated alone. (standard)
    shifts = rng.integers(1, T, n_rot)
    wrapped = np.concatenate([dF, dF])
    out = {}
    for kind in WORLDS:
        q = t[(t.kind == kind) & t.complete]
        start = q.start.to_numpy()
        stop = q["end" if end == "a" else "box_end"].to_numpy()
        for name, column in (("onset", "start"), ("landmark", "landmark"),
                             ("reward", "reward" if reward == "a" else "zone")):
            runs, n, lags = _average_runs(q[column].to_numpy(), start, stop)
            mean = _average(wrapped, runs, n, 0)
            peaks = np.empty((n_rot, N), np.float32)
            total, square = np.zeros(N), np.zeros(N)
            for r, s in enumerate(shifts):
                m = _average(wrapped, runs, n, s)
                peaks[r] = m.max(0)
                total += m.sum(0, dtype=float)
                square += np.einsum("ij,ij->j", m, m, dtype=float)
            count = n_rot * len(n)
            mu = total / count
            sd = np.sqrt(square / count - mu ** 2)
            peak = mean.max(0)
            out[kind, name] = {
                "peak": peak, "range": peak - mean.min(0), "bins": len(n),
                "z_a": (peak - peaks.mean(0)) / peaks.std(0), "z_b": (peak - mu) / sd,
                "peak_lag": lags[mean.argmax(0)],
            }
    return out


def _exceeds(dF, t, kind, threshold, end):
    """Fraction of a type's trials in which dF/F passes three SD of the neuron's overall activity."""
    q = t[(t.kind == kind) & t.complete]
    level = 3 * dF.std(0) + (dF.mean(0) if threshold == "a" else 0)
    stops = q["end" if end == "a" else "box_end"]
    return np.mean([dF[a:e].max(0) > level for a, e in zip(q.start, stops)], axis=0)


def select(session, step=0, readings=("base",), n_rot=N_ROT):
    """Engagement and alignment of every neuron of a session, one table per reading and trial type.

    The rotations take the seed of task-engaged-neurons, the claim that fixes the selection, plus
    `step`. Rotations are computed only for neurons that pass an activity rule in use; the others
    cannot be engaged, and their z-score is left missing.
    """
    s = load(session)
    dF, t = s["dF"], trials(s["beh"])
    options = {label: {"threshold": "a", "z": "a", "align": "a", "reward": "a", "end": "a", "active": "a",
                       **READINGS_ALL[label]} for label in readings}
    rates = {k: transient_rate(dF, s["beh"][:, DT], "a" if k == "none" else k)
             for k in {o["active"] for o in options.values()}}
    N, cache, tables = dF.shape[1], {}, []
    for label, o in options.items():
        rate = rates[o["active"]]
        active = np.full(N, True) if o["active"] == "none" else rate > 0.5
        use = np.flatnonzero(active)
        key = (o["reward"], o["end"], o["active"])
        if key not in cache and len(use):
            cache[key] = _alignment_statistics(dF[:, use], t, seed_of("task-engaged-neurons") + step,
                                               o["reward"], o["end"], n_rot)
        for kind in WORLDS:
            z, peak, height = (np.full((3, N), np.nan) for _ in range(3))
            if len(use):
                for j, name in enumerate(("onset", "landmark", "reward")):
                    x = cache[key][kind, name]
                    z[j, use], peak[j, use], height[j, use] = x["z_" + o["z"]], x["peak"], x["range"]
            ok = (z > 3) & (height > 0.2)
            best = np.nan_to_num(peak, nan=-np.inf).argmax(0)
            passes = ok.any(0) if o["align"] == "a" else ok[best, np.arange(N)]
            robust = _exceeds(dF, t, kind, o["threshold"], o["end"])
            tables.append(pd.DataFrame({
                "session": session, "mouse": s["mouse"], "stage": s["stage"], "reading": label, "step": step,
                "kind": kind, "neuron": np.arange(N), "roi": s["roi_ids"], "rate": rate, "active": active,
                "robust": robust, "z_max": z.max(0), "peak_landmark": peak[1],
                "best": np.array(["onset", "landmark", "reward"])[best],
                "engaged": active & passes & (robust >= 0.25)}))
    return pd.concat(tables, ignore_index=True)


def _task(args):
    return select(*args)


def select_all(workers=4):
    """All sessions: every reading under the claim's seed, and the base reading under four more seeds."""
    jobs = [(s, 0, (NO_ACTIVITY_RULE,)) for s in SESSIONS] + [(s, 0, tuple(READINGS)) for s in SESSIONS]
    jobs += [(s, step, ("base",)) for step in SEED_STEPS[1:] for s in SESSIONS]
    with ProcessPoolExecutor(workers) as pool:
        return pd.concat(pool.map(_task, jobs), ignore_index=True)


def _bin_session(session):
    s = load(session)
    t = trials(s["beh"])
    return session, {(k, a): binned(s["dF"], s["beh"], t, k, a) for k in WORLDS for a in ("landmark", "onset")}


def bin_all(workers=4):
    with ProcessPoolExecutor(workers) as pool:
        return dict(pool.map(_bin_session, SESSIONS))


def clock_lag(session, parts=8):
    """Lag (s) of dF_aligned behind or ahead of the raw fluorescence, per eighth of the session.

    The raw ROI minus neuropil signal (.sig) is put on the behaviour rows by the imaging time stamps,
    taking both clocks to start together; the lag is where it correlates best with dF_aligned.
    """
    s = load(session)
    g, n = raw_signal(session), s["dF"].shape[1]
    raw = g[:, :n] - g[:, n:]
    t = s["beh"][:, TIME] - s["beh"][0, TIME]
    stamp = s["timestamps"][:len(raw)] - s["timestamps"][0]

    def flat(x):  # remove slow drift, smooth over 5 rows (standard)
        x = uniform_filter1d(x, 5, axis=0)
        return x - uniform_filter1d(x, 601, axis=0)
    cols = np.arange(0, n, 5)
    a = flat(np.stack([np.interp(t, stamp, raw[:, i]) for i in range(n)], 1))
    d = flat(s["dF"].astype(float))
    step, lags, out = np.median(s["beh"][:, DT]), np.arange(-30, 31), []
    for part in np.array_split(np.arange(100, len(t) - 100), parts):
        r = [np.median([np.corrcoef(a[part + k, i], d[part, i])[0, 1] for i in cols]) for k in lags]
        out.append((lags[int(np.argmax(r))] * step, max(r)))
    return {"session": session, "imaging_s": stamp[-1], "behaviour_s": t[-1],
            "lag_s": [round(x[0], 2) for x in out], "min_r": round(min(x[1] for x in out), 2)}


def clock_lags(workers=3):
    with ProcessPoolExecutor(workers) as pool:
        return pd.DataFrame(pool.map(clock_lag, SESSIONS))


# --- population vectors (criterion of fig3h-landmark-lower-error) ---------------

def binned(dF, beh, t, kind, anchor="landmark"):
    """dF/F of each complete trial in 5 cm bins: sums and frame counts, trials x bins (x neurons).

    anchor "landmark": the first bin starts at -120 cm from the landmark's centre; "onset": position
    is the distance from the trial's start.
    """
    q = t[(t.kind == kind) & t.complete]
    n_bins = 80
    total = np.zeros((len(q), n_bins, dF.shape[1]), np.float32)
    count = np.zeros((len(q), n_bins), np.float32)
    for k, (a, e, p0) in enumerate(zip(q.start, q.end, q.start_pos)):
        zero = LANDMARK + FIRST_BIN if anchor == "landmark" else p0
        b = np.floor((beh[a:e, POS] - zero) / BIN_CM).astype(int)
        ok = (b >= 0) & (b < n_bins)
        np.add.at(total[k], b[ok], dF[a:e][ok])
        np.add.at(count[k], b[ok], 1)
    return total, count


def n_present(count):
    """Number of leading bins that hold data in at least 50% of trials."""
    ok = (count > 0).mean(0) >= 0.5
    return len(ok) if ok.all() else int(np.argmin(ok))


def _mean(total, count, idx, pool):
    if pool == "points":  # variant: all data points of a bin averaged at once
        with np.errstate(invalid="ignore", divide="ignore"):
            return total[idx].sum(0) / count[idx].sum(0)[:, None]
    with np.errstate(invalid="ignore", divide="ignore"):
        per_trial = total[idx] / count[idx][:, :, None]
    here = count[idx] > 0
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.nansum(per_trial, 0) / here.sum(0)[:, None]


def scale(v, how):
    if how == "a":
        low = np.nanmin(v, 0)
        return (v - low) / (np.nanmax(v, 0) - low)
    return v / np.nanmax(v, 0)


def correlation_map(v1, v2):
    """Pearson correlation across neurons between every bin of v1 (rows) and of v2 (columns).

    A bin that no trial of a recording's half reached is missing for that recording's neurons; each
    correlation uses the neurons that have both bins. (standard) Also returns the smallest number used.
    """
    m1, m2 = np.isfinite(v1).astype(float), np.isfinite(v2).astype(float)
    a, b = np.nan_to_num(v1).astype(float), np.nan_to_num(v2).astype(float)
    n = m1 @ m2.T
    sa, sb = a @ m2.T, m1 @ b.T
    with np.errstate(invalid="ignore", divide="ignore"):
        cov = a @ b.T - sa * sb / n
        va, vb = (a ** 2) @ m2.T - sa ** 2 / n, m1 @ (b ** 2).T - sb ** 2 / n
        r = cov / np.sqrt(va * vb)
    r[n < 3] = np.nan
    return r, int(n.min())


def _error(m):
    """Distance (cm) of each row's highest correlation from the true bin; missing for an empty row."""
    empty = np.isnan(m).all(1)
    best = np.where(np.isnan(m), -np.inf, m).argmax(1)
    return np.where(empty, np.nan, np.abs(best - np.arange(len(m))) * BIN_CM)


def halves(sets, rng, limit=None):
    """Random halves of the trials of each recording; `limit` caps the trials used per recording."""
    out = []
    for total, _ in sets:
        order = rng.permutation(len(total))
        if limit is not None:
            order = order[:limit[len(out)]]
        out.append((order[:len(order) // 2], order[len(order) // 2:]))
    return out


def population(sets1, sets2, n_bins, seed, scaling="a", pool="trials", n_split=10, limit=None):
    """Error (cm) and diagonal per bin, over random halves.

    sets1, sets2: per recording, (total, count) restricted to the neurons used. When they are the
    same object the two vectors come from the two halves of the same trials; otherwise the first
    vector is a half of sets1's trials and the second a half of sets2's.
    """
    rng = np.random.default_rng(seed)
    errors, diagonals, maps, used = [], [], [], []
    for _ in range(n_split):
        h1 = halves(sets1, rng, limit)
        h2 = h1 if sets2 is sets1 else halves(sets2, rng, limit)
        v1 = np.hstack([_mean(x, c, h[0], pool)[:n_bins] for (x, c), h in zip(sets1, h1)])
        v2 = np.hstack([_mean(x, c, h[1], pool)[:n_bins] for (x, c), h in zip(sets2, h2)])
        m, n = correlation_map(scale(v1, scaling), scale(v2, scaling))
        used.append(n)
        errors.append(_error(m))
        diagonals.append(np.diag(m))
        maps.append(m)
    mean_map = np.nanmean(maps, 0)
    return {"error": np.nanmean(errors, 0), "diagonal": np.nanmean(diagonals, 0), "map": mean_map,
            "error_of_mean_map": _error(mean_map), "neurons": v1.shape[1], "fewest": min(used)}


def t_test(a, b):
    return stats.ttest_ind(a, b).pvalue
