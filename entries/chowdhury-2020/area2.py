"""Loading and measures for Chowdhury, Glaser & Miller (2020), area 2 during two reaching tasks.

Data
  DRYAD:nk98sf7q7, version 177788 (one zip). Dryad needs a token to download, so the workflow stages the file
  under /tmp/dryad/nk98sf7q7/177788/ (docs/archives/dryad.md) and it is read there, in place, into memory.
  DANDI:000127, version 0.220113.0359, streamed with remfile and h5py.

Where the choices come from. "(K)", "(W)" and so on are the shared methods in the header of
claims/chowdhury-2020.yaml, which cites the paper and its code (github.com/raeedcho/s1-kinematics at e6363cf, with
limblab/TrialData at 57510b9 and raeedcho/neuron-table at e7cddb4).
  - Marker smoothing (Gaussian, 50 ms SD, cut at 3 SD, edges renormalised, missing samples set to zero while
    smoothing) and central differences: (K); details from TrialData smooth_data.m, smoothSignals.m, getDifferential.m.
  - Analysis window, end="trial": the end of the center hold to the end of the trial, Methods "Behavior" and (W).
    end="next_start" is what the code does: its call of splitTD names 'idx_endTime' as the end of the split segment,
    which replaces the trial's end by the last sample before the next trial's start. It is a variant.
  - Movement onset: (A); TrialData getMoveOnsetAndPeak.m.
  - Direction uniformity: samples are drawn with weights inverse to a circular kernel density of direction
    ("very smooth kernel", getTDClassicalPDs.m, width 10). circ_ksdensity.m is not in the repositories read, so a
    von Mises kernel with concentration 10 is used, a standard choice (the density only sets the weights).
  - Bootstrap samples of direction and rate: 50 per test fold, 1000 for tuning (D). They are drawn separately for
    the actual rates and for each model, and shared over the neurons of a session (a standard choice, for speed).
  - A generator for session s is default_rng([seed, s]), with the seed of the claim (docs/protocol.md).
"""
import os

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")          # many small fits run in parallel processes

import csv
import io
import multiprocessing
import zipfile
import zlib
from pathlib import Path

import numpy as np
import scipy.io
from scipy import ndimage, sparse, special, stats

DRYAD_ID, DRYAD_VERSION = "nk98sf7q7", "177788"
DANDISET_ID, DANDISET_VERSION = "000127", "0.220113.0359"
STAGED = Path("/tmp")                       # where tools/stage_files.py puts the files of archives that need a token
ZIP = STAGED / "dryad" / DRYAD_ID / DRYAD_VERSION / "s1-kinematics.zip"
TRT = ["C_20170907", "C_20170914", "C_20170915", "H_20171101", "H_20171102", "H_20171106", "L_20170921", "L_20170922"]
ACTPAS = ["C_20170912", "C_20170913", "H_20171204", "H_20171207"]
EPS = np.finfo(float).eps
FOLDS, REPEATS = 5, 20                      # (V)
BONFERRONI = 6                              # (T)
WINDOW = 12                                 # 120 ms at 10 ms (A)


def seed_of(claim, extra=0):
    return zlib.crc32(f"chowdhury-2020/{claim}".encode()) + extra


SEED_STEPS = (0, 1000, 2000, 3000, 4000)    # docs/protocol.md: the claim's seed and four more


# --- reading ------------------------------------------------------------------

def read_mat(session):
    """The trial_data structs of one session: a list, as one file holds two recording blocks."""
    task = "TRT" if session in TRT else "COactpas"
    with zipfile.ZipFile(ZIP) as z, z.open(f"reaching_experiments/{session}_{task}_TD.mat") as f:
        td = scipy.io.loadmat(f, squeeze_me=True, struct_as_record=False)["trial_data"]
    return list(np.atleast_1d(td))


def read_csv(name):
    with zipfile.ZipFile(ZIP) as z:
        return list(csv.DictReader(io.StringIO(z.read(f"sensory_mapping/{name}").decode("utf-8-sig"))))


def smooth(x, dt=0.01, sd=0.05):
    half = int(np.ceil(3 * sd / dt))
    k = np.exp(-0.5 * (np.arange(-half, half + 1) * dt / sd) ** 2)
    norm = ndimage.correlate1d(np.ones(len(x)), k, mode="constant")
    return ndimage.correlate1d(x, k, axis=0, mode="constant") / norm[:, None]


def marker_kinematics(td):
    """Smoothed positions (m) and velocities (m/s) of the ten markers, missing samples kept missing."""
    m = np.asarray(td.markers, float)
    gone = np.isnan(m)
    pos = smooth(np.where(gone, 0.0, m))
    pos[gone] = np.nan
    return pos, np.gradient(pos, float(td.bin_size), axis=0)


def columns(td, marker):
    names = list(td.marker_names)
    return [names.index(f"{marker}_{a}") for a in "xyz"]


def spherical(c):
    x, y, z = c.T                            # MATLAB cart2sph: azimuth, elevation, radius
    return np.column_stack([np.arctan2(y, x), np.arctan2(z, np.hypot(x, y)), np.sqrt((c ** 2).sum(1))])


def segments(td):
    """Start and exclusive end of each trial's segment, up to the next trial's start (TrialData splitTD.m)."""
    s = np.atleast_1d(td.idx_startTime).astype(int) - 1
    return s, np.append(s[1:], len(td.pos))


def first_event(td, name, start, stop):
    """0-based sample of the first event of that name in [start, stop), or -1."""
    e = np.sort(np.atleast_1d(getattr(td, name)).astype(int)) - 1
    i = np.searchsorted(e, start)
    return int(e[i]) if i < len(e) and e[i] < stop else -1


def pca_scores(x, k=5):
    x = x - x.mean(0)
    u, s, vt = np.linalg.svd(x, full_matrices=False)
    return x @ vt[:k].T, float((s[:k] ** 2).sum() / (s ** 2).sum())


def survey(session):
    """What the data check prints for one session: counts, ranges, units and clocks, from the whole recording."""
    blocks = read_mat(session)
    td = blocks[0]
    unit = np.asarray(td.S1_unit_guide)
    keep = unit[:, 1] > 0
    join = lambda k: np.concatenate([np.atleast_2d(getattr(b, k)) for b in blocks])  # noqa: E731
    result = "".join(str(b.result) for b in blocks)
    vel, pos, marker = join("vel"), join("pos"), join("markers")
    spk = join("S1_spikes")[:, keep]
    out = dict(session=session, monkey=str(td.monkey), date=str(td.date_time).split()[0], blocks=len(blocks),
               minutes=len(vel) * float(td.bin_size) / 60, trials=len(result), rewarded=result.count("R"),
               units_all=len(unit), units_sorted=int(keep.sum()))
    ranges = {k: (float(np.nanmin(join(k))), float(np.nanmax(join(k)))) for k in
              ("pos", "vel", "force", "markers", "joint_ang", "joint_vel", "muscle_len", "muscle_vel")}
    # Units and frame: handle position (cm) against the hand marker (m), and velocity against position.
    hand = marker[:, columns(td, "Marker_1")]
    dpos = np.gradient(pos, 0.01, axis=0)
    ok = ~np.isnan(np.column_stack([hand, pos, vel, dpos])).any(1)
    out["cm per marker unit"] = float(np.median([np.polyfit(hand[ok, i], pos[ok, i], 1)[0] for i in (0, 1)]))
    out["vel / dpos"] = float(np.polyfit(dpos[ok, 0], vel[ok, 0], 1)[0])
    out["shoulder marker, largest value"] = float(np.nanmax(np.abs(marker[:, columns(td, "Shoulder_JC")])))
    out["missing marker samples"] = float(np.isnan(marker).any(1).mean())
    # Clocks, on the longest block: lag of the tracked hand against the handle, and of the spikes against the handle.
    b = max(blocks, key=lambda q: len(q.pos))
    mv = np.nan_to_num(marker_kinematics(b)[1][:, columns(b, "Marker_1")[:2]])
    hv = np.nan_to_num(np.asarray(b.vel, float))
    lags = range(-30, 31)
    c = [np.corrcoef(np.roll(mv[:, 0], -q), hv[:, 0])[0, 1] for q in lags]
    out["marker lag ms"], out["marker r"] = 10 * lags[int(np.argmax(c))], float(max(c))
    n = len(hv) // 5
    V = hv[:5 * n].reshape(n, 5, 2).mean(1)
    V = np.column_stack([V, np.hypot(*V.T)])
    V = (V - V.mean(0)) / V.std(0)
    Y = np.asarray(b.S1_spikes)[:5 * n, keep].reshape(n, 5, -1).sum(1).astype(float)
    Y = (Y - Y.mean(0)) / np.maximum(Y.std(0), 1e-9)
    G = np.linalg.inv(V.T @ V / n)
    r2 = {q: float(np.mean([(c @ G * c).sum(1) for c in [np.roll(Y, -q, 0).T @ V / n]])) for q in range(-40, 41)}
    best = max(r2, key=r2.get)
    out["spike lag ms"], out["spike R2"] = 50 * best, r2[best]
    out["spike R2 at 2 s"] = (r2[-40] + r2[40]) / 2
    return out, ranges


def marker_lag(session, marker="Marker_1", span=20):
    """Lag (ms) that best aligns the raw marker velocity to the handle velocity, for x and y, with the correlation
    there and at zero lag. Negative: the marker moves before the handle. No smoothing is applied."""
    td = max(read_mat(session), key=lambda b: len(b.pos))
    out = dict(session=session)
    for axis, col in zip("xy", columns(td, marker)):
        i = "xy".index(axis)
        ok = np.flatnonzero(~np.isnan(td.markers[:, col]) & ~np.isnan(td.pos[:, i]))
        t = np.arange(ok[0], ok[-1])
        m, h = (np.gradient(np.interp(t, ok, v[ok])) for v in (td.markers[:, col], td.pos[:, i]))
        c = [np.corrcoef(m[span + q:len(m) - span + q], h[span:-span])[0, 1] for q in range(-span, span + 1)]
        out[f"{axis} lag ms"], out[f"{axis} r"] = 10 * (int(np.argmax(c)) - span), max(c)
        out[f"{axis} r at 0"] = c[span]
    return out


def shared_spikes(session, floor=0.5):
    """Pairs of sorted units whose 10 ms spike counts correlate above floor, with the share of spike bins they share."""
    blocks = read_mat(session)
    unit = np.asarray(blocks[0].S1_unit_guide)
    keep = unit[:, 1] > 0
    X = np.concatenate([b.S1_spikes for b in blocks])[:, keep].astype(np.float32)
    r = np.corrcoef(X.T)
    ids = [f"ch{c}u{u}" for c, u in unit[keep].tolist()]
    i, j = np.triu_indices(len(r), 1)
    pairs = [(session, ids[a], ids[b], round(float(r[a, b]), 3), int((X[:, a] > 0).sum()), int((X[:, b] > 0).sum()),
              int(((X[:, a] > 0) & (X[:, b] > 0)).sum())) for a, b in zip(i, j) if r[a, b] > floor]
    return pairs, float(np.median(r[i, j]))


# --- the sensory maps ----------------------------------------------------------------

LOCATION_SCORE = dict(torso=1, shoulder=2, humerus=3, elbow=4, forearm=5, wrist=6, hand=7)   # getRFDistalnessTable.m
VIEW = dict(C=-55, H=-30, L=0)               # degrees, plotArrayMap.m


def maps():
    """Per monkey and mapping session: modality counts and the linear model of location score on array position."""
    place = {(r["monkey"], r["label"]): (int(r["colNum"]), int(r["rowNum"])) for r in read_csv("elec_map.csv")}
    sessions = {}
    for r in read_csv("rf_map.csv"):
        sessions.setdefault((r["monkey"], r["date"]), []).append(r)
    out = []
    for (monkey, date), rows in sorted(sessions.items()):
        xy = np.array([place[monkey, r["label"]] for r in rows], float)
        score = np.array([LOCATION_SCORE.get(r["receptive_field"], np.nan) for r in rows])
        ok = ~np.isnan(score)
        A = np.column_stack([np.ones(ok.sum()), xy[ok]])
        b = np.linalg.lstsq(A, score[ok], rcond=None)[0]
        rss, tss = ((score[ok] - A @ b) ** 2).sum(), ((score[ok] - score[ok].mean()) ** 2).sum()
        df = ok.sum() - 3
        F = (tss - rss) / 2 / (rss / df)
        az = np.radians(VIEW[monkey])
        turn = -np.array([[np.cos(az), np.sin(az)], [-np.sin(az), np.cos(az)]])   # MATLAB view(az, 90), then 180 deg
        out.append(dict(monkey=monkey, date=date, electrodes=len({r["label"] for r in rows}),
                        deep=sum(r["modality"] == "deep" for r in rows),
                        cutaneous=sum(r["modality"] == "cutaneous" for r in rows), scored=int(ok.sum()), F=F,
                        p=float(stats.f.sf(F, 2, df)), r2=1 - rss / tss, towards_posterior=float((turn @ b[1:])[0]),
                        towards_medial=float((turn @ b[1:])[1]), xy=xy @ turn.T, score=score))
    return out


# --- the two-workspace experiment -------------------------------------------------

def load_two_workspace(session, end="trial"):
    """Rewarded trials in 50 ms bins, the two workspaces cut to the same number of trials (W)."""
    signals, spikes, trial, space, info = [], [], [], [], dict(rewarded=0, no_target=0, no_markers=0, no_muscles=0,
                                                             no_space=0, near_gap=0)
    n, blocks, kept_blocks = 0, read_mat(session), []
    unit = np.asarray(blocks[0].S1_unit_guide)
    sorted_units = unit[:, 1] > 0            # unit code 0 is the unsorted remainder of a channel
    for b, td in enumerate(blocks):
        if not np.array_equal(unit, td.S1_unit_guide):
            raise ValueError("units differ between blocks")
        pos, vel = marker_kinematics(td)
        hand, elbow = columns(td, "Marker_1"), columns(td, "Pronation_Pt1")
        sph = spherical(pos[:, hand])
        full = dict(hand_pos=pos[:, hand], hand_vel=vel[:, hand], elbow_pos=pos[:, elbow], elbow_vel=vel[:, elbow],
                    sph_rate=np.gradient(sph, float(td.bin_size), axis=0), force=td.force, joint_ang=td.joint_ang,
                    joint_vel=td.joint_vel, muscle_len=td.muscle_len, muscle_vel=td.muscle_vel,
                    os_hand_pos=td.opensim_hand_pos, os_hand_vel=td.opensim_hand_vel,
                    os_elbow_pos=td.opensim_elbow_pos, os_elbow_vel=td.opensim_elbow_vel, vel=td.vel)
        bad_marker = np.isnan(pos).any(1)
        bad_muscle = np.isnan(td.muscle_len).any(1) | np.isnan(td.muscle_vel).any(1)
        near = ndimage.binary_dilation(np.isnan(np.asarray(td.markers, float)).any(1), iterations=15)
        result = list(str(td.result))
        ends = np.atleast_1d(td.idx_endTime).astype(int) - 1
        spk = np.asarray(td.S1_spikes)[:, sorted_units]
        for i, (s, e) in enumerate(zip(*segments(td))):
            if result[i] != "R":
                continue
            info["rewarded"] += 1
            t0 = first_event(td, "idx_targetStartTime", s, e)
            if t0 < 0:
                info["no_target"] += 1
                continue
            t1 = (ends[i] if end == "trial" else e - 1) + 1
            if bad_marker[t0:t1].any():
                info["no_markers"] += 1
                continue
            if bad_muscle[t0:t1].any():
                info["no_muscles"] += 1
                continue
            if td.spaceNum[i] not in (1, 2):
                info["no_space"] += 1
                continue
            bins = (t1 - t0) // 5
            if bins < 1:
                continue
            info["near_gap"] += int(near[t0:t1].any())
            cut = slice(t0, t0 + 5 * bins)
            signals.append({k: np.asarray(v[cut], float).reshape(bins, 5, -1).mean(1) for k, v in full.items()})
            spikes.append(spk[cut].reshape(bins, 5, -1).sum(1) / 0.05)
            trial.append(np.full(bins, n))
            space.append(int(td.spaceNum[i]))
            n += 1
    space = np.array(space)
    per = min((space == 1).sum(), (space == 2).sum())
    use = np.concatenate([np.flatnonzero(space == 1)[:per], np.flatnonzero(space == 2)[:per]])
    info.update(trials_1=int((space == 1).sum()), trials_2=int((space == 2).sum()), used_per_space=int(per))
    d = dict(session=session, monkey=session[0], units=unit[sorted_units], Y=np.concatenate([spikes[u] for u in use]),
             trial=np.repeat(np.tile(np.arange(per), 2), [len(trial[u]) for u in use]),
             space=np.repeat(space[use], [len(trial[u]) for u in use]), per=int(per), info=info)
    s = {k: np.concatenate([signals[u][k] for u in use]) for k in signals[0]}
    d["direction"] = np.arctan2(s["vel"][:, 1], s["vel"][:, 0])
    d["speed"] = np.hypot(*s["vel"].T)
    len_pc, v1 = pca_scores(s["muscle_len"])
    vel_pc, v2 = pca_scores(s["muscle_vel"])
    info.update(pc_len=v1, pc_vel=v2)
    c = np.column_stack
    d["X"] = {"hand": c([s["hand_pos"], s["hand_vel"]]),
              "arm": c([s["hand_pos"], s["elbow_pos"], s["hand_vel"], s["elbow_vel"]]),
              "ego": c([spherical(s["hand_pos"]), spherical(s["hand_vel"])]),
              "ego_rates": c([spherical(s["hand_pos"]), s["sph_rate"]]),
              "force": c([s["hand_pos"], s["hand_vel"], s["force"]]),
              "joint": c([s["joint_ang"], s["joint_vel"]]),
              "muscle": c([len_pc, vel_pc]),
              "opensim": c([s["os_hand_pos"], s["os_elbow_pos"], s["os_hand_vel"], s["os_elbow_vel"]])}
    return d


def parallel_load(end):
    """The eight two-workspace sessions with one window, three files at a time."""
    with multiprocessing.get_context("fork").Pool(3) as pool:
        return pool.starmap(load_two_workspace, [(s, end) for s in TRT], chunksize=1)


# --- the active/passive experiment --------------------------------------------------

def movement_onset(speed, start, offset, stop, min_ds=1.0, divisor=10, s_thresh=10.0):
    """Onset from the first local peak of the change of speed (getMoveOnsetAndPeak.m, method 'peak').
    Returns the sample, and whether the fallback on the first speed above 10 cm/s was used."""
    ds = np.append(0.0, np.diff(speed))
    dds = np.append(0.0, np.diff(ds))
    i = np.arange(len(speed))
    move = (i >= start + offset) & (i <= stop)
    peak = np.append((dds[:-1] > 0) & (dds[1:] < 0), False)
    hit = np.flatnonzero(peak & (i > start + offset) & (ds > min_ds) & move)
    if len(hit):
        before = np.flatnonzero((ds < ds[hit[0]] / divisor) & (i < hit[0]) & move)
        if len(before):
            return int(before[-1]), False
    above = np.flatnonzero((speed > s_thresh) & move)
    return (int(above[0]) if len(above) else -1), True


def _balance(rows, session, max_lag=3, both=False):
    """Split into active and passive, find onsets, drop passive trials with a late onset, cut to equal numbers."""
    info = dict(fallback=0, no_onset_active=0, late_passive=0)
    active, passive = [], []
    for r in rows:
        if not r["passive"] or both:
            on, fell = movement_onset(r["speed"], r["go"], 20, len(r["speed"]) - 1)
            if on < 0 or on + WINDOW > len(r["speed"]):
                info["no_onset_active"] += 1
            else:
                info["fallback"] += int(fell)
                active.append({**r, "on": on, "passive": False})
        if r["passive"]:
            on, fell = movement_onset(r["speed"], r["bump"], -5, r["go"])
            if on < 0 or abs(on - r["bump"]) > max_lag:
                info["late_passive"] += 1
            else:
                info["fallback"] += int(fell)
                passive.append({**r, "on": on, "passive": True})
    n = min(len(active), len(passive))
    info.update(active=len(active), passive=len(passive), used_each=n)
    return active[:n], passive[:n], info


def load_active_passive(session):
    """One average per trial over the 120 ms after movement onset (A)."""
    (td,) = read_mat(session)
    pos, vel = marker_kinematics(td)
    hand, elbow = columns(td, "Marker_3"), columns(td, "Pronation_Pt1")
    X_all = np.column_stack([pos[:, hand], pos[:, elbow], vel[:, hand], vel[:, elbow]])
    hand1 = columns(td, "Marker_1")
    X_alt = np.column_stack([pos[:, hand1], pos[:, elbow], vel[:, hand1], vel[:, elbow]])
    unit = np.asarray(td.S1_unit_guide)
    keep = unit[:, 1] > 0
    spk = np.asarray(td.S1_spikes)[:, keep]
    speed = np.hypot(*np.asarray(td.vel).T)
    bad_marker = np.isnan(pos).any(1)
    bad_muscle = np.isnan(td.muscle_len).any(1) | np.isnan(td.muscle_vel).any(1)
    drop = dict(rewarded=0, no_target_dir=0, bad_bump_dir=0, no_markers=0, no_muscles=0, no_event=0)
    rows, result = [], list(str(td.result))
    for i, (s, e) in enumerate(zip(*segments(td))):
        if result[i] != "R":
            continue
        drop["rewarded"] += 1
        passive = bool(td.ctrHoldBump[i])
        if np.isnan(td.tgtDir[i]):
            drop["no_target_dir"] += 1
            continue
        if passive and abs(td.bumpDir[i]) > 360:
            drop["bad_bump_dir"] += 1
            continue
        if bad_marker[s:e].any():
            drop["no_markers"] += 1
            continue
        if bad_muscle[s:e].any():
            drop["no_muscles"] += 1
            continue
        go, bump = first_event(td, "idx_goCueTime", s, e), first_event(td, "idx_bumpTime", s, e)
        if go < 0 or (passive and bump < 0):
            drop["no_event"] += 1
            continue
        rows.append(dict(passive=passive, go=go - s, bump=bump - s, speed=speed[s:e], start=s, trial=i,
                         tgt=float(td.tgtDir[i]), bdir=float(td.bumpDir[i])))
    # In this session every trial holds a bump and then a reach, and serves as both (A).
    active, passive, info = _balance(rows, session, both=session == "C_20170912")
    return _per_trial(session, unit[keep], active, passive, {**drop, **info},
                      lambda r: X_all[r["start"] + r["on"]:r["start"] + r["on"] + WINDOW].mean(0),
                      lambda r: spk[r["start"] + r["on"]:r["start"] + r["on"] + WINDOW].sum(0),
                      lambda r: X_alt[r["start"] + r["on"]:r["start"] + r["on"] + WINDOW].mean(0))


def _per_trial(session, units, active, passive, info, kin, count, kin_alt=None):
    use = active + passive
    Y = np.array([count(r) for r in use]) / (WINDOW * 0.01)
    cond = np.array([r["passive"] for r in use])
    low = Y.mean(0) < 1
    silent = ~low & ((Y[cond].mean(0) == 0) | (Y[~cond].mean(0) == 0))
    ok = ~(low | silent)
    info.update(units_sorted=len(units), units_low=int(low.sum()), units_silent=int(silent.sum()), units=int(ok.sum()))
    d = dict(session=session, monkey=session[0], units=np.asarray(units)[ok], Y=Y[:, ok], passive=cond,
             per=len(active), info=info, onset=np.array([r["start"] + r["on"] for r in use]),
             source=np.array([r["trial"] for r in use]),
             bump_dirs=np.array([r["bdir"] for r in passive]), tgt_dirs=np.array([r["tgt"] for r in active]),
             profile=np.array([r["speed"][r["on"]:r["on"] + WINDOW] for r in use]))
    if kin is not None:
        d["X"] = {"arm": np.array([kin(r) for r in use])}
        d["X"]["hand"] = d["X"]["arm"][:, [0, 1, 2, 6, 7, 8]]
        alt = np.array([kin_alt(r) for r in use])
        d["X"]["arm_marker1"], d["X"]["hand_marker1"] = alt, alt[:, [0, 1, 2, 6, 7, 8]]
    return d


def open_dandi(part="train"):
    import h5py
    import remfile
    import requests
    api = "https://api.dandiarchive.org/api"
    assets = requests.get(f"{api}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/", timeout=60).json()
    asset, = [a for a in assets["results"] if f"desc-{part}" in a["path"]]
    url = requests.head(f"{api}/assets/{asset['asset_id']}/download/", allow_redirects=True, timeout=60).url
    return h5py.File(remfile.File(url), "r")


def load_dandi():
    """The train file of DANDI:000127, reduced to 10 ms bins, and the trials of (A) that it holds."""
    f = open_dandi()
    g = f["intervals/trials"]
    t = {k: g[k][:] for k in g}
    beh = f["processing/behavior"]
    vel = beh["hand_vel/data"][:]
    n = len(vel) // 10
    vel10 = vel[:10 * n].reshape(n, 10, 2).mean(1)
    muscles_gone = np.isnan(beh["muscle_len/data"][:10 * n:10, 0])
    st, ix = f["units/spike_times"][:], f["units/spike_times_index"][:]
    trains = np.split(st, ix[:-1].astype(int))
    ids = f["units/id"][:]
    spk = np.column_stack([np.bincount(np.clip((s * 100 + 1e-6).astype(int), 0, n - 1), minlength=n) for s in trains])
    speed = np.hypot(*vel10.T)
    drop, rows = dict(rewarded=0, no_target_dir=0, no_muscles=0, no_event=0), []
    starts = np.round(t["start_time"] * 100).astype(int)
    stops = np.append(starts[1:], n)
    for i in range(len(starts)):
        if t["result"][i] != b"R":
            continue
        drop["rewarded"] += 1
        s, passive = starts[i], bool(t["ctr_hold_bump"][i])
        e = min(stops[i], int(np.round(t["stop_time"][i] * 100)) + 50)    # held-out trials leave gaps after a trial
        if np.isnan(t["target_dir"][i]):
            drop["no_target_dir"] += 1
            continue
        if np.isnan(t["go_cue_time"][i]) or (passive and np.isnan(t["bump_time"][i])) or np.isnan(speed[s:e]).any():
            drop["no_event"] += 1
            continue
        if muscles_gone[s:e].any():
            drop["no_muscles"] += 1
            continue
        go = int(np.floor(t["go_cue_time"][i] * 100)) - s
        bump = int(np.floor(t["bump_time"][i] * 100)) - s if passive else -1
        rows.append(dict(passive=passive, go=go, bump=bump, speed=speed[s:e], start=s, trial=i,
                         tgt=float(t["target_dir"][i]), bdir=float(t["bump_dir"][i])))
    active, passive, info = _balance(rows, "H_20171207")
    d = _per_trial("H_20171207", np.column_stack([ids // 100, ids % 100]), active, passive, {**drop, **info}, None,
                   lambda r: spk[r["start"] + r["on"]:r["start"] + r["on"] + WINDOW].sum(0))
    d["table"], d["counts10"], d["ids"], d["vel10"] = t, spk, ids, vel10
    return d


# --- models, folds and tests ----------------------------------------------------------

def fold_labels(rng, n):
    return rng.permutation(np.arange(n) % FOLDS)


class Glm:
    """Poisson regression with a log link and an offset, by maximum likelihood, for all neurons at once (G).

    The held-out fits start from the fit to all rows and are iterated to convergence. The likelihood is concave, so
    the start does not change the solution, only the number of iterations."""

    def __init__(self, X, Y):
        self.mu, self.sd = X.mean(0), X.std(0)
        self.X = np.column_stack([np.ones(len(X)), (X - self.mu) / self.sd])
        self.Y = Y
        p = self.X.shape[1]
        self.i, self.j = np.triu_indices(p)
        self.Z = self.X[:, self.i] * self.X[:, self.j]
        self.p, self.unconverged, self.fits = p, 0, 0
        b = np.zeros((p, Y.shape[1]))
        b[0] = np.log(np.maximum(Y.mean(0), 1e-12))
        self.b, _ = self._newton(b, self.X, self.Z, Y)

    def _hessians(self, h):
        H = np.empty((h.shape[1], self.p, self.p))
        H[:, self.i, self.j] = H[:, self.j, self.i] = h.T
        return H

    def _step(self, h, g):
        H = self._hessians(h)
        try:
            return np.linalg.solve(H, g.T[..., None])[..., 0].T
        except np.linalg.LinAlgError:
            return np.stack([np.linalg.lstsq(H[k], g[:, k], rcond=None)[0] for k in range(len(H))], 1)

    def _newton(self, b, X, Z, Y, limit=100, tol=1e-4):
        """Newton steps until the last step is below tol times the largest coefficient. Convergence is quadratic,
        so the error left after a last step of 1e-4 is of order 1e-8. Returns the neurons that did not get there."""
        todo, b = np.arange(Y.shape[1]), b.copy()
        y = Y
        eta = np.clip(X @ b, -50, 50)
        m = np.exp(eta)
        ll = (y * eta - m).sum(0)
        for _ in range(limit):
            step = self._step(Z.T @ m, X.T @ (y - m))
            new = b[:, todo] + step
            eta = np.clip(X @ new, -50, 50)
            m = np.exp(eta)
            l2 = (y * eta - m).sum(0)
            for _ in range(30):                                   # halve steps that lower the likelihood
                worse = np.flatnonzero(l2 < ll - 1e-9 * np.abs(ll) - 1e-9)
                if not len(worse):
                    break
                step[:, worse] /= 2
                new[:, worse] = b[:, todo[worse]] + step[:, worse]
                eta = np.clip(X @ new[:, worse], -50, 50)
                m[:, worse] = np.exp(eta)
                l2[worse] = (y[:, worse] * eta - m[:, worse]).sum(0)
            b[:, todo] = new
            go = np.abs(step).max(0) > tol * np.maximum(1, np.abs(new).max(0))
            if not go.any():
                return b, todo[:0]
            if not go.all():
                todo, m, ll, y = todo[go], m[:, go], l2[go], y[:, go]
            else:
                ll = l2
        return b, todo

    def held_out(self, fold):
        """Predictions for every row from a model trained without the row's fold."""
        eta = self.X @ self.b
        m = np.exp(np.clip(eta, -50, 50))
        rows = [fold == k for k in range(FOLDS)]
        h = np.stack([self.Z[r].T @ m[r] for r in rows])
        g = np.stack([self.X[r].T @ (self.Y[r] - m[r]) for r in rows])
        out = np.empty_like(self.Y)
        for k, r in enumerate(rows):
            train = ~r
            start = self.b + self._step(h.sum(0) - h[k], g.sum(0) - g[k])
            b, todo = self._newton(start, self.X[train], self.Z[train], self.Y[train])
            self.unconverged += len(todo)
            self.fits += self.Y.shape[1]
            out[r] = np.exp(np.clip(self.X[r] @ b, -700, 700))
        return out


def pseudo_r2(Y, F, groups, n_groups):
    """(R): one row per group of test rows, one column per neuron. The mean-only model has the test rows' mean."""
    G = sparse.csr_matrix((np.ones(len(Y)), (groups, np.arange(len(Y)))), shape=(n_groups, len(Y)))
    n = np.asarray(G.sum(1))
    mean = (G @ Y) / n
    sat = G @ (Y * np.log(EPS + Y) - Y)
    fit = G @ (Y * np.log(EPS + F) - F)
    null = (G @ Y) * np.log(EPS + mean) - n * mean
    with np.errstate(divide="ignore", invalid="ignore"):
        return 1 - (sat - fit) / (sat - null)


def tuning_curves(Y, cell, n_cells):
    G = sparse.csr_matrix((np.ones(len(Y)), (cell, np.arange(len(Y)))), shape=(n_cells, len(Y)))
    n = np.asarray(G.sum(1))
    with np.errstate(divide="ignore", invalid="ignore"):
        return (G @ Y) / n


def column_corr(a, b):
    ok = ~np.isnan(a[:, 0])
    a, b = a[ok] - a[ok].mean(0), b[ok] - b[ok].mean(0)
    with np.errstate(divide="ignore", invalid="ignore"):
        return (a * b).sum(0) / np.sqrt((a ** 2).sum(0) * (b ** 2).sum(0))


def direction_weights(theta, kappa=10.0, terms=40):
    """Weights inverse to a von Mises kernel density of direction, summing to one."""
    m = np.arange(1, terms)
    a = special.ive(m, kappa) / special.ive(0, kappa)
    e = np.exp(1j * np.outer(theta, m))
    pdf = 1 + 2 * (e * (a * e.mean(0).conj())).real.sum(1)
    w = 1 / pdf
    return w / w.sum()


def draw(rng, cum, boots):
    """Samples of size n with replacement and weights, in ascending order (sorted uniforms, for speed)."""
    n = len(cum)
    e = np.cumsum(rng.standard_exponential((boots, n + 1)), 1)
    return np.minimum(np.searchsorted(cum, e[:, :-1] / e[:, -1:] * cum[-1]), n - 1)


def cosine_fit(S, T):
    """Least squares of rate on 1, cos, sin from sums of products. S: boots x 3 x 3, T: boots x 3 x neurons."""
    b = np.linalg.solve(S, T)
    return b[:, 1] + 1j * b[:, 2]


def preferred_directions(rng, theta, Y, boots=50):
    """(D): circular mean over bootstrap samples of the PD, from the cosine fit (Methods) and from the circular
    mean of direction weighted by rate (code)."""
    cum = np.cumsum(direction_weights(theta))
    n = len(theta)
    idx = draw(rng, cum, boots) + n * np.arange(boots)[:, None]
    C = np.bincount(idx.ravel(), minlength=n * boots).reshape(boots, n).astype(float)
    D = np.column_stack([np.ones(n), np.cos(theta), np.sin(theta)])
    S = np.stack([C @ (D * D[:, [k]]) for k in range(3)], 1)
    T = np.stack([C @ (Y * D[:, [k]]) for k in range(3)], 1)
    z = cosine_fit(S, T)
    w = T[:, 1] + 1j * T[:, 2]
    # A neuron without a spike in the sample has direction 0, as MATLAB's atan2(0, 0) gives the code.
    return tuple(np.angle(np.exp(1j * np.angle(v)).mean(0)) for v in (z, w))


def tuned(args):
    """Whether each neuron is tuned in each workspace: observed depth above the 95th percentile of shuffled depths.
    Two depths: the amplitude of the cosine fit (Methods) and the mean resultant length (code)."""
    k, seed, boots, state = args
    d = STATE[state][k]
    rng = np.random.default_rng([seed, k])
    out = {}
    for s in (1, 2):
        rows = d["space"] == s
        theta, Y = d["direction"][rows], d["Y"][rows]
        cum = np.cumsum(direction_weights(theta))
        D = np.column_stack([np.ones(len(theta)), np.cos(theta), np.sin(theta)])
        depth = np.empty((2, 2, boots, Y.shape[1]))
        for b in range(boots):
            i = draw(rng, cum, 1)[0]
            Di = D[i]
            S = Di.T @ Di
            for q, y in enumerate((Y[i], Y[rng.permutation(i)])):
                T = Di.T @ y
                c = np.linalg.solve(S, T)
                depth[0, q, b] = np.hypot(c[1], c[2])
                depth[1, q, b] = np.hypot(T[1], T[2]) / np.maximum(T[0], EPS)
        out[s] = depth[:, 0].mean(1) > np.percentile(depth[:, 1], 95, axis=1)
    return out[1], out[2]


def wrap(a):
    return (a + np.pi) % (2 * np.pi) - np.pi


def cross_validate(args):
    """All fold-wise measures of one two-workspace session for some models. Arrays are 100 x neurons."""
    k, seed, models, want, state = args
    d = STATE[state][k]
    rng = np.random.default_rng([seed, k])
    Y, space, per, theta = d["Y"], d["space"], d["per"], d["direction"]
    glm = {m: Glm(d["X"][m], Y) for m in models}
    inside = {s: Glm(d["X"]["arm"][space == s], Y[space == s]) for s in (1, 2)} if "within" in want else {}
    octant = np.rint(theta / (np.pi / 8)).astype(int) % 16              # getTuningCurves.m: bins centred on k*22.5
    out = {}

    def add(key, value):
        out.setdefault(key, []).append(value)

    for _ in range(REPEATS):
        fold = fold_labels(rng, per)[d["trial"]]                       # the same split in both workspaces (V)
        F = {m: g.held_out(fold) for m, g in glm.items()}
        for m in models:
            add(("pr2", m), pseudo_r2(Y, F[m], fold, FOLDS))
        if "within" in want:
            for s, g in inside.items():
                r = space == s
                add(("both", s), pseudo_r2(Y[r], F["arm"][r], fold[r], FOLDS))
                add(("within", s), pseudo_r2(Y[r], g.held_out(fold[r]), fold[r], FOLDS))
        if "corr" in want:
            cell = fold * 32 + (space - 1) * 16 + octant
            real = tuning_curves(Y, cell, 32 * FOLDS).reshape(FOLDS, 32, -1)
            for m in models:
                c = tuning_curves(F[m], cell, 32 * FOLDS).reshape(FOLDS, 32, -1)
                add(("corr", m), np.stack([column_corr(c[q], real[q]) for q in range(FOLDS)]))
        if "shift" in want:
            for name, V in [("actual", Y)] + [(m, F[m]) for m in models]:
                s1, s2 = [], []
                for q in range(FOLDS):
                    pd = [preferred_directions(rng, theta[r], V[r])
                          for r in ((fold == q) & (space == s) for s in (1, 2))]
                    s1.append(wrap(pd[1][0] - pd[0][0]))
                    s2.append(wrap(pd[1][1] - pd[0][1]))
                add(("shift", name), np.stack(s1))
                add(("shift_code", name), np.stack(s2))
    out = {key: np.concatenate(v) for key, v in out.items()}
    allg = list(glm.values()) + list(inside.values())
    out["fits"], out["unconverged"] = sum(g.fits for g in allg), sum(g.unconverged for g in allg)
    return out


def lda_accuracy(X, cls, fold):
    """Share of test rows classed correctly in each fold, for one or many single-feature classifiers.
    X: rows x features (one classifier) or rows x 1 x neurons. Pooled covariance, equal priors."""
    acc = []
    for q in range(FOLDS):
        tr, te = fold != q, fold == q
        a, b = X[tr & ~cls], X[tr & cls]
        ma, mb = a.mean(0), b.mean(0)
        if X.ndim == 2:
            r = np.concatenate([a - ma, b - mb])
            w = np.linalg.solve(r.T @ r / (len(r) - 2), mb - ma)
            acc.append((((X[te] - (ma + mb) / 2) @ w > 0) == cls[te]).mean())
        else:
            s = (X[te][:, 0] - (ma + mb)[0] / 2) * (mb - ma)[0]
            acc.append(((s > 0) == cls[te][:, None]).mean(0))
    return np.array(acc)


def active_passive_cv(args):
    """Fold-wise measures of one active/passive session."""
    k, seed, want, state = args
    d = STATE[state][k]
    rng = np.random.default_rng([seed, k])
    Y, cls, per = d["Y"], d["passive"], d["per"]
    trial = np.tile(np.arange(per), 2)
    suffix = "_marker1" if "marker1" in want else ""
    glm = {m: Glm(d["X"][m + suffix], Y) for m in ("hand", "arm") if m in want}
    inside = {c: Glm(d["X"]["arm" + suffix][cls == c], Y[cls == c]) for c in (False, True)} if "within" in want else {}
    out = {}

    def add(key, value):
        out.setdefault(key, []).append(value)

    for _ in range(REPEATS):
        fold = fold_labels(rng, per)[trial]                            # the same split in both conditions (V)
        for m, g in glm.items():
            F = g.held_out(fold)
            add(("pr2", m), pseudo_r2(Y, F, fold, FOLDS))
            for c, name in ((False, "active"), (True, "passive")):
                add((name, m), pseudo_r2(Y[cls == c], F[cls == c], fold[cls == c], FOLDS))
        for c, name in ((False, "active"), (True, "passive")):
            if inside:
                r = cls == c
                add((name, "within"), pseudo_r2(Y[r], inside[c].held_out(fold[r]), fold[r], FOLDS))
        if "kinematics" in want:
            add("kinematics", lda_accuracy(d["X"]["arm" + suffix], cls, fold))
        if "neurons" in want:
            add("neurons", lda_accuracy(Y[:, None, :], cls, fold))
    out = {key: np.concatenate(v) for key, v in out.items()}
    allg = list(glm.values()) + list(inside.values())
    out["fits"], out["unconverged"] = sum(g.fits for g in allg), sum(g.unconverged for g in allg)
    return out


def interval(d, level=0.95):
    """(T): mean and half-width of the interval of 100 cross-validation samples (first axis)."""
    n = len(d)
    se = np.sqrt((1 / n + 1 / (FOLDS - 1)) * d.var(0, ddof=1))
    return d.mean(0), stats.t.ppf(0.5 + level / 2, n - 1) * se


def winner(a, b, factor=BONFERRONI):
    """1 where a is significantly above b, -1 where b is, 0 where neither or where a sample is not finite."""
    good = np.isfinite(a) & np.isfinite(b)
    d = np.where(good, np.where(good, a, 0) - np.where(good, b, 0), np.nan)
    m, h = interval(d, 1 - 0.05 / factor)
    return np.where(m - h > 0, 1, np.where(m + h < 0, -1, 0))


STATE = {}                                                             # sessions, inherited by the forked workers


def parallel(f, jobs, processes=4):
    """f over jobs in forked processes, which inherit STATE."""
    with multiprocessing.get_context("fork").Pool(processes) as pool:
        return pool.map(f, jobs, chunksize=1)
