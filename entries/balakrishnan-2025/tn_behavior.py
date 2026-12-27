"""Behavioral data of Balakrishnan & Haesemeyer (2025): loading, bout calling, swim modes, statistics.

Data: DANDI:000697 to 000708. Each NWB file holds up to two fish, one per swim lane, tracked for 30 min
at 100 Hz (position in mm, heading in radians, temperature at the fish).

Sources of the parameters.
- claims/balakrishnan-2025.yaml, header blocks BOUTS, FISH, EDGE, TRAJECTORIES, MODES, DIRECTION, BINS2,
  BINS07, which cite the paper's Methods and its code.
- "behavior code" is https://github.com/haesemeyer/thermonavi_behavior at c9aa629. Function names given
  below are those of its files. Its routines are written again here (compiled with numba), with the same
  indexing, so that the bout calls are the same as those of the paper's code.
"""
import io
import json
import urllib.request
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from decimal import Decimal, localcontext

import h5py
import numba as nb
import numpy as np
import pandas as pd
from scipy import stats
from scipy.ndimage import correlate1d
from scipy.signal import find_peaks

PAPER = "balakrishnan-2025"
# The versions the paper's Key Resources Table cites; each is the only published version.
UNIFORM = {16: ("000697", "0.250814.1911"), 18: ("000698", "0.250814.1912"),
           20: ("000699", "0.250814.1912"), 22: ("000700", "0.250814.1913"),
           24: ("000701", "0.250814.1913"), 26: ("000702", "0.250814.1914"),
           28: ("000703", "0.250814.1914"), 30: ("000704", "0.250814.1915"),
           32: ("000705", "0.250814.1915"), 34: ("000706", "0.250814.1916")}
GRADIENT = {"cold": ("000707", "0.250814.1908"), "hot": ("000708", "0.250814.1909")}

RATE = 100          # Hz (Methods, Temperature setup)
ALIGNED = 0.71      # |cosine| of an aligned bout (Methods, Defining maneuvers; gradient_analysis.py)
MAX_REVERSAL = 10   # bouts (Methods, Defining maneuvers; gradient_analysis.py)
TURN = 5.0          # degrees, cutoff between straight swims and turns (Methods, Swim bout identification)
EDGE = 4.0          # mm (Methods, Exclusion of swims near the edge)
BURN_IN = 5 * 60 * RATE                        # frames (gradient_analysis.py)
BINS2_GRADIENT = np.arange(19, 32, 2.0)        # kinematics_compare.py
BINS2_UNIFORM = np.arange(15, 36, 2.0)         # kinematics_compare.py
BINS07 = np.linspace(18, 32, 21)               # kinematics_compare.py, gradient_analysis.py
Y_BINS = np.array([25, 75, 125, 150, 175.0])   # kinematics_compare.py


def seed(claim, extra=0):
    """The seed of a claim's generator (docs/protocol.md, author, step 3)."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + extra


# ---------------------------------------------------------------------------------------------- loading

def _get(url, tries=5):
    import time
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def list_assets(dandiset, version):
    """Path, size and S3 address of every file of a dandiset version, from the DANDI API."""
    url = f"https://api.dandiarchive.org/api/dandisets/{dandiset}/versions/{version}/assets/?page_size=1000"
    out = []
    while url:
        page = json.loads(_get(url))
        for a in page["results"]:
            b = a["blob"]
            out.append({"path": a["path"], "size": a["size"], "asset_id": a["asset_id"],
                        "url": f"https://dandiarchive.s3.amazonaws.com/blobs/{b[:3]}/{b[3:6]}/{b}"})
        url = page["next"]
    return sorted(out, key=lambda a: a["path"])


@nb.njit(cache=False)
def _median_jumps(x, y, thresh):
    """pre_process_fish_data: 5-frame median where the position jumps by more than 250 mm/s."""
    for i in range(2, x.size - 2):
        n_nan = 0
        for j in range(i - 2, i + 3):
            n_nan += np.isnan(x[j])
        if n_nan > 2:
            continue
        ok = True
        for j in range(i - 2, i + 2):
            if not ((x[j + 1] - x[j]) ** 2 + (y[j + 1] - y[j]) ** 2 < thresh):
                ok = False
        if ok:
            continue
        x[i] = np.nanmedian(x[i - 2:i + 3])
        y[i] = np.nanmedian(y[i - 2:i + 3])


@nb.njit(cache=False)
def _fix_angles(angles, dist, thresh, ahead):
    """fix_angle_trace: hold the heading across jumps above 1 rad that return within 10 frames."""
    out = np.full(angles.size, np.nan)
    i = 0
    while i < dist.size:
        d = dist[i]
        if np.isnan(d) or d < thresh:
            out[i] = angles[i]
            i += 1
            continue
        first = i + 1
        for k in range(ahead):
            if first + k >= dist.size:
                break
            if dist[first + k] >= thresh:
                out[i:first + k + 1] = out[i - 1]
                i = first + k
                break
        i += 1
    return out


@nb.njit(cache=False)
def _walk(speed, peaks, height, drop):
    """find_bout_start_end_by_peak: walk from each peak until the mean speed drop over 5 frames is below
    `drop` (mm/s per frame) and the speed is below `height`."""
    starts = np.zeros(peaks.size, np.int64) - 1
    ends = starts.copy()
    for i in range(peaks.size):
        s = peaks[i]
        while True:
            d = (speed[s] - speed[s - 5]) / 5
            s -= 1
            if np.isnan(d):
                s = -1
                break
            if d < drop and speed[s] < height:
                break
        e = peaks[i]
        while True:
            if e + 5 >= speed.size:
                break
            d = (speed[e] - speed[e + 5]) / 5
            e += 1
            if np.isnan(d):
                e = -1
                break
            if d < drop and speed[e] < height:
                break
        starts[i] = s
        ends[i] = e
    return starts, ends


@nb.njit(cache=False)
def _features(starts, stops, speed, x, y, heading, temp):
    n = starts.size
    out = np.full((n, 9), np.nan)
    for i in range(n):
        s, e = starts[i], stops[i]
        a = max(s - 5, 0)
        b = e + 5 if e + 5 < speed.size else speed.size - 1   # frames e+1 to e+4, as in identify_bouts
        px, py = np.nanmean(x[a:s]), np.nanmean(y[a:s])
        qx, qy = np.nanmean(x[e + 1:b]), np.nanmean(y[e + 1:b])
        h0 = np.arctan2(np.nanmean(np.sin(heading[a:s])), np.nanmean(np.cos(heading[a:s])))
        h1 = np.arctan2(np.nanmean(np.sin(heading[e + 1:b])), np.nanmean(np.cos(heading[e + 1:b])))
        d = h1 - h0
        if d > np.pi:
            d -= 2 * np.pi
        elif d < -np.pi:
            d += 2 * np.pi
        out[i] = np.array([np.nanmax(speed[s:e + 1]), np.hypot(qx - px, qy - py), np.degrees(d),
                           np.nanmean(temp[a:s]), qx - px, qy - py, px, py, h0])
    return out


COLUMNS = ["peak", "disp", "angle", "temp", "dx", "dy", "x", "y", "heading"]


def _weights():
    """Weights of gaussian_filter1d(v, 2) with a correctly rounded exponential. NumPy's exp can differ from it in
    the last digit, depending on the processor. Many smoothed positions tie with the limit of the edge zone, so that
    digit decides whether some bouts count (see OTHER); these weights give the same bouts on every machine."""
    with localcontext(prec=50):
        w = np.array([float((Decimal(-k * k) / 8).exp()) for k in range(-8, 9)])
    return w / w.sum()


SMOOTH = _weights()
# The weights NumPy's exp gives on some processors (seen on a Xeon Platinum 8573C): those of the frames next to the
# centre are one unit lower in the last digit
OTHER = np.where(np.abs(np.arange(-8, 9)) == 1, np.nextafter(SMOOTH, 0), SMOOTH)


def preprocess(x, y, heading, weights=SMOOTH):
    """pre_process_fish_data. Returns filtered x and y (mm), speed (mm/s) and heading (rad)."""
    x, y = x.copy(), y.copy()
    _median_jumps(x, y, (250.0 / RATE) ** 2)
    x, y = correlate1d(x, weights), correlate1d(y, weights)
    speed = np.r_[0, np.hypot(np.diff(x), np.diff(y))] * RATE
    c, s = np.cos(heading), np.sin(heading)
    with np.errstate(invalid="ignore"):
        dist = np.r_[0, np.arccos(1 - (np.diff(c) ** 2 + np.diff(s) ** 2) / 2)]
    return x, y, speed, _fix_angles(heading, dist, 1.0, 10)


def call_bouts(x, y, speed, heading, temp, drop=0.1):
    """identify_bouts. `drop` is the acceleration threshold in mm/s per frame: 0.1 in the code (reading
    B-a); the 0.1 mm/s2 the Methods print is 0.001 mm/s per frame (reading B-b)."""
    with np.errstate(invalid="ignore"):
        peaks = find_peaks(speed, height=5.0, width=5)[0]
    if peaks.size == 0:
        return pd.DataFrame(columns=["orig", "start", "stop"] + COLUMNS + ["ibi", "dT", "prev_angle", "x0", "y0"],
                            dtype=float)
    starts, ends = _walk(speed, peaks, 5.0, drop)
    for i in np.where(np.r_[0, starts[1:] - ends[:-1]] <= 0)[0]:
        starts[i] = ends[i - 1] + 1
    ok = (starts != -1) & (ends != -1) & (ends - starts > 0)
    starts, ends = starts[ok], ends[ok]
    length = ends - starts + 1
    ok = (length >= 8) & (length <= 50) & (ends < speed.size - 1)
    starts, ends = starts[ok], ends[ok]
    df = pd.DataFrame(_features(starts, ends, speed, x, y, heading, temp), columns=COLUMNS)
    df.insert(0, "orig", np.arange(starts.size))
    df.insert(1, "start", starts)
    df.insert(2, "stop", ends)
    df["ibi"] = np.r_[np.nan, (starts[1:] - ends[:-1]) / RATE * 1000]
    df["dT"] = np.r_[np.nan, np.diff(df.temp)]
    df["prev_angle"] = np.r_[np.nan, df.angle.values[:-1]]
    keep = np.isfinite(df[["peak", "disp", "angle", "ibi", "prev_angle"]]).all(axis=1)
    df = df[keep].copy()
    # edge filtering uses the position at the start frame (utils.edge_filter_bouts)
    df["x0"], df["y0"] = x[df.start], y[df.start]
    return df


def _hist(v, bins):
    return np.histogram(v[np.isfinite(v)], bins=bins)[0]


OCC_BINS = np.linspace(18, 32, 57)                                        # gradient_analysis.py
KL_BINS = {"cold": np.linspace(18.5, 25.5, 50), "hot": np.linspace(24.5, 31.5, 50)}  # simulation_compare.py


def load_file(args):
    """Read one NWB file into memory and reduce it to its fish: bouts under both readings, histograms of
    temperature and position, and the temperature at 5 Hz and at 100 Hz (float32). Fish in the gradients also
    get `other_rounding`: their bouts and extreme positions with the weights OTHER."""
    asset, condition = args
    raw = _get(asset["url"])
    out = []
    with h5py.File(io.BytesIO(raw), "r") as f:
        meta = {"front": float(f["scratch/Front Temperature"][()]) if "scratch/Front Temperature" in f else np.nan,
                "back": float(f["scratch/Back Temperature"][()]) if "scratch/Back Temperature" in f else np.nan,
                "start_time": f["session_start_time"][()].decode(),
                "subject_id": f["general/subject/subject_id"][()].decode(),
                "session": f["session_description"][()].decode()}
        for lane, side in enumerate(("left", "right"), 1):
            names = [k for k in f["processing"] if k.endswith(f"behavior {side} lane")]
            for name in names:
                g = f["processing"][name]
                pos = g["Position/Chamber position/data"][()]
                heading = g["Heading/Fish heading/data"][()]
                temp = g["Temperature/Temperatures/data"][()]
                ts = g["Position/Chamber position/timestamps"][()]
                same = all(np.array_equal(ts, g[k][()], equal_nan=True) for k in
                           ("Heading/Fish heading/timestamps", "Temperature/Temperatures/timestamps"))
                x, y, speed, head = preprocess(pos[:, 0], pos[:, 1], heading)
                ok = np.isfinite(temp) & np.isfinite(pos[:, 1])
                slope, icpt = np.polyfit(pos[ok, 1], temp[ok], 1) if np.ptp(temp[ok]) > 1 else (0.0, temp[ok].mean())
                gap, miss = np.diff(ts), np.isnan(pos[:, 0])
                other = None
                if condition in GRADIENT:
                    x_, y_, speed_, head_ = preprocess(pos[:, 0], pos[:, 1], heading, OTHER)
                    other = {"a": call_bouts(x_, y_, speed_, head_, temp, 0.1), "xr": (np.nanmin(x_), np.nanmax(x_)),
                             "yr": (np.nanmin(y_), np.nanmax(y_))}
                out.append({
                    "other_rounding": other, "jumps": [(int(i) + 1, float(gap[i])) for i in np.where(np.abs(gap) > 1)[0]],
                    "nan_first": int(miss[:12000].sum()),
                    **meta, "file": asset["path"].split("/")[-1], "lane": lane, "condition": condition,
                    "fish_type": name.split(":  behavior")[0].split(": behavior")[0], "n_frames": len(temp),
                    "dt_ms": np.median(np.diff(ts)) * 1000, "max_gap_ms": np.max(np.diff(ts)) * 1000,
                    "same_clock": same, "nan_frames": int(np.isnan(pos[:, 0]).sum()),
                    "heading_range": (np.nanmin(heading), np.nanmax(heading)),
                    "temp_range": (np.nanmin(temp), np.nanmax(temp)), "slope": slope, "icpt": icpt,
                    "temp_resid": np.nanmax(np.abs(temp[ok] - slope * pos[ok, 1] - icpt)),
                    "raw_x": (np.nanmin(pos[:, 0]), np.nanmax(pos[:, 0])),
                    "raw_y": (np.nanmin(pos[:, 1]), np.nanmax(pos[:, 1])),
                    "xr": (np.nanmin(x), np.nanmax(x)), "yr": (np.nanmin(y), np.nanmax(y)),
                    "fingerprint": zlib.crc32(pos[~np.isnan(pos[:, 0])].tobytes()),
                    "a": call_bouts(x, y, speed, head, temp, 0.1),
                    "b": call_bouts(x, y, speed, head, temp, 0.001),
                    "occ_burn": _hist(temp[BURN_IN:], OCC_BINS), "occ_all": _hist(temp, OCC_BINS),
                    "kl_cold": _hist(temp, KL_BINS["cold"]), "kl_hot": _hist(temp, KL_BINS["hot"]),
                    "y": y[BURN_IN:][::10].astype(np.float32) if condition not in GRADIENT else None,
                    "temp100": temp.astype(np.float32) if condition in GRADIENT else None})
    return out


def load_all(workers=4, gradient_only=False):
    """Every fish of the 12 behavioral dandisets (or of the two gradient ones), in file order (subject id,
    then lane)."""
    jobs = []
    for cond, (d, v) in [*GRADIENT.items(), *([] if gradient_only else UNIFORM.items())]:
        jobs += [(a, cond) for a in list_assets(d, v)]
    with ProcessPoolExecutor(workers) as pool:
        fish = [f for r in pool.map(load_file, jobs, chunksize=2) for f in r]
    order = {c: i for i, c in enumerate([*GRADIENT, *UNIFORM])}
    return sorted(fish, key=lambda f: (order[f["condition"]], f["file"], f["lane"]))


def mark_repeats(fish):
    """Flag every fish whose track is identical, sample by sample, to that of an earlier fish."""
    seen = set()
    for f in fish:
        key = (f["fingerprint"], f["n_frames"], f["nan_frames"])
        f["repeat"] = key in seen and len(f["a"]) > 0
        seen.add(key)


# ------------------------------------------------------------------------- filters, trajectories, modes

def passes(fish, call="a"):
    """FISH: at least 1 bout/s in gradients, 1 per 1.5 s in uniform temperature (Methods, Quantification)."""
    per = 100 if fish["condition"] in GRADIENT else 150
    return len(fish[call]) >= fish["n_frames"] / per


def chamber(fish, call="a"):
    """EDGE: extreme filtered positions pooled over passing fish."""
    ok = [f for f in fish if passes(f, call)]
    return (min(f["xr"][0] for f in ok), max(f["xr"][1] for f in ok),
            min(f["yr"][0] for f in ok), max(f["yr"][1] for f in ok))


@nb.njit(cache=False)
def _states(al, tid, max_len, first_aligned):
    """utils.augment_state_info.label_states: 1 persistent, -1 reversal, 0 general, per trajectory."""
    n = al.size
    st = np.zeros(n, np.int64)
    for i in range(1, n):
        if tid[i] == tid[i - 1] and al[i] != 0 and al[i] == al[i - 1]:
            st[i] = 1
            if first_aligned:
                st[i - 1] = 1
    last = -1
    for i in range(n):
        if i > 0 and tid[i] != tid[i - 1]:
            last = -1
        if al[i] != 0:
            if last >= 0 and al[last] != al[i] and i - last < max_len:
                st[last + 1:i + 1] = -1
            last = i
    return st


def tabulate(fish, call="a", all_fish=False, gap="ibi", max_len=MAX_REVERSAL, first_aligned=False):
    """All non-edge bouts of the passing fish of one group (gradient or uniform) in one table, with fish
    number, trajectory number, length of the trajectory, gradient direction and swim mode.

    gap="ibi": a trajectory breaks at an interbout interval of 2 s or more (Methods, Definition of
    continuous trajectories). gap="start": at more than 2 s between bout starts (code, variant).
    max_len=11 counts 10 bouts without the first aligned one (variant). first_aligned=True labels the
    first aligned bout of a stretch persistent (variant)."""
    x0, x1, y0, y1 = chamber(fish, call)
    parts = []
    for k, f in enumerate(fish):
        if len(f[call]) == 0 or not (all_fish or passes(f, call)):
            continue
        b = f[call].copy()
        b["next_ibi"] = np.where(np.r_[np.diff(b.orig), 0] == 1, np.r_[b.ibi.values[1:], np.nan], np.nan)
        b["last_disp"] = np.where(np.r_[0, np.diff(b.orig)] == 1, np.r_[np.nan, b.disp.values[:-1]], np.nan)
        b = b[(b.x0 - x0 > EDGE) & (x1 - b.x0 > EDGE) & (b.y0 - y0 > EDGE) & (y1 - b.y0 > EDGE)].copy()
        b.insert(0, "fish", k)
        b.insert(1, "condition", f["condition"])
        parts.append(b)
    t = pd.concat(parts, ignore_index=True)
    new = np.r_[True, np.diff(t.fish) != 0] | (np.r_[1, np.diff(t.orig)] > 1)
    if gap == "ibi":
        new |= t.ibi.values >= 2000
    else:
        new |= np.r_[0, np.diff(t.start)] > 2 * RATE
    t["traj"] = np.cumsum(new) - 1
    t["len"] = t.groupby("traj").traj.transform("size")
    t["gdir"] = np.cos(np.arctan2(t.dx, t.dy))      # positive towards high y, the cold end
    t["al"] = np.where(t.gdir >= ALIGNED, 1, np.where(t.gdir <= -ALIGNED, -1, 0))
    t["state"] = _states(t.al.values, t.traj.values, max_len, first_aligned)
    return t


def first_of_traj(t):
    return np.r_[True, np.diff(t.traj) != 0]


# ------------------------------------------------------------------------------- stretches and reversals

def persistent_stretches(t):
    """PERSISTENT STRETCHES. Runs of successive bouts aligned the same way, at least two bouts long, that
    the mode labels leave persistent (kinematics_compare.persistence_analysis). Returns one row per stretch.

    `length` is the number of aligned bouts (Methods). `length_code` is the code's count, from the second
    aligned bout to the first bout after the stretch. The temperature, y and direction are those of the
    first aligned bout (`temp`, `y`) and, for the code's variant, of the second (`temp2`)."""
    st = (t.state.values == 1)
    traj = t.traj.values
    al = t.al.values
    n = len(t)
    brk = np.r_[True, (np.diff(traj) != 0)]
    start = st & (brk | ~np.r_[False, st[:-1]])
    s = np.where(start)[0]
    stop = np.where(st & np.r_[brk[1:] | ~st[1:], True])[0]
    # a stretch starts at the aligned bout before the first persistent one
    ends_traj = np.r_[brk[1:], True][stop]
    first = s - 1
    size = stop - s + 1
    return pd.DataFrame({"fish": t.fish.values[s], "traj": traj[s], "dir": al[s], "length": size + 1,
                         "length_code": size + (~ends_traj), "temp": t.temp.values[first],
                         "temp2": t.temp.values[s], "y": t.y.values[first], "y2": t.y.values[s]})


def until_reversal(t):
    """utils.split_reversal_trajectories: stretches from the first aligned bout to the first bout aligned
    the opposite way, both counted, within a trajectory; and, for the same passages, the reversal itself,
    from the last bout aligned the old way (gradient_analysis.py, "Length of actual reversals")."""
    al, traj = t.al.values, t.traj.values
    ix = np.where(al != 0)[0]
    change = np.where((traj[ix[1:]] == traj[ix[:-1]]) & (al[ix[1:]] != al[ix[:-1]]))[0]
    last_old, first_new = ix[change], ix[change + 1]
    # start: the previous passage's end in the same trajectory, or the trajectory's first aligned bout
    first_al = pd.Series(ix).groupby(traj[ix]).first()
    begin = first_al.loc[traj[last_old]].values.copy()
    same = np.r_[False, traj[last_old[1:]] == traj[last_old[:-1]]]
    begin[same] = np.r_[0, first_new[:-1]][same]
    gd, ang = t.gdir.values, t.angle.values
    hand_a, hand_b = [], []
    for a, b in zip(last_old, first_new):
        sg = np.sign(ang[a + 1:b + 1])          # the bouts that turn the fish, after the last old one
        m = np.sign(sg.sum()) or 1
        hand_a.append(np.mean(sg == m))
        d = np.sign(np.diff(gd[a:b + 1]))
        hand_b.append(np.mean(d == np.sign(d.sum())))
    return pd.DataFrame({"fish": t.fish.values[begin], "dir": al[last_old],
                         "until": first_new - begin + 1, "temp": t.temp.values[begin], "y": t.y.values[begin],
                         "rev": first_new - last_old + 1, "temp_end": t.temp.values[first_new],
                         "hand_angle": hand_a, "hand_code": hand_b})


def aligned_bouts(t):
    """kinematics_compare.reversal_analysis: every aligned bout, and whether a reversal follows it."""
    st, brk = t.state.values, first_of_traj(t)
    nxt = np.r_[(st[1:] == -1) & ~brk[1:], False]
    start = nxt & (st != -1)
    # a reversal that follows another directly starts at the last bout of the first (a new opposite bout);
    # the code finds starts where the reversal label switches on, so those are not counted
    a = t.al.values != 0
    return pd.DataFrame({"fish": t.fish.values[a], "dir": t.al.values[a], "start": start[a],
                         "start_any": nxt[a] & np.r_[t.al.values[1:] != 0, False][a] | start[a],
                         "temp": t.temp.values[a], "y": t.y.values[a]})


# ------------------------------------------------------------------------------------------- statistics

def pair_corr(t, a, b, ok, bins, min_pairs, key="temp"):
    """Pearson correlation of columns a and b per fish (rows) and bin of `key` (columns)."""
    d = t[ok]
    k = np.digitize(d[key], bins) - 1
    out = {}
    for (f, c), g in d.groupby([d.fish.values, k]):
        if 0 <= c < len(bins) - 1 and len(g) >= min_pairs:
            with np.errstate(invalid="ignore", divide="ignore"):
                out[f, c] = np.corrcoef(g[a], g[b])[0, 1]
    return pd.Series(out).unstack().reindex(columns=range(len(bins) - 1))


def per_fish_bin(t, value, bins, key="temp", mask=None):
    """One mean per fish and bin (rows fish, columns bins), NaN where a fish has no bout in the bin."""
    m = np.isfinite(t[value].values) & np.isfinite(t[key].values)
    if mask is not None:
        m &= np.asarray(mask)
    d = pd.DataFrame({"fish": t.fish.values[m], "v": t[value].values[m],
                      "bin": np.digitize(t[key].values[m], bins) - 1})
    d = d[(d.bin >= 0) & (d.bin < len(bins) - 1)]
    return d.groupby(["fish", "bin"]).v.mean().unstack().reindex(columns=range(len(bins) - 1))


def ranksum(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    return stats.ranksums(a, b).pvalue if len(a) and len(b) else np.nan


def boot_mean(v, rng, n=1000, fun=np.mean):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return np.array([fun(v[rng.integers(0, v.size, v.size)]) for _ in range(n)])


def bin_mean(x, v, bins):
    c = np.histogram(x, bins)[0]
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.histogram(x, bins, weights=v)[0] / c, c


def perm_bin_test(xa, va, xb, vb, bins, rng, n_boot):
    """utils.compute_weighted_histogram_p: permutation of (position, value) pairs between two groups;
    p of the absolute difference of bin means, times the number of bins."""
    nb_ = len(bins) - 1
    ia, ib = np.digitize(xa, bins) - 1, np.digitize(xb, bins) - 1
    i, v = np.r_[ia, ib], np.r_[va, vb].astype(float)
    na = len(xa)
    true = np.abs(bin_mean(xa, va, bins)[0] - bin_mean(xb, vb, bins)[0])
    ok = (i >= 0) & (i < nb_)
    i = np.where(ok, i, nb_)
    tot_c, tot_v = np.bincount(i, minlength=nb_ + 1)[:nb_], np.bincount(i, v, nb_ + 1)[:nb_]
    count = np.zeros(nb_)
    for _ in range(n_boot):
        sel = rng.permutation(i.size)[:na]
        c = np.bincount(i[sel], minlength=nb_ + 1)[:nb_]
        s = np.bincount(i[sel], v[sel], nb_ + 1)[:nb_]
        with np.errstate(invalid="ignore", divide="ignore"):
            count += np.abs(s / c - (tot_v - s) / (tot_c - c)) >= true
    return count / n_boot * nb_
