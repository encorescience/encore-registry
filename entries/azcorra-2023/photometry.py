"""Load the fiber photometry of DANDI:001038 and port the measures of Azcorra, Gaertner et al. (2023).

Where the parameters come from. "Code" is github.com/DombeckLab/Azcorra2023 at commit fad12b2, which
the claims file says settles what the Methods leave open; "Methods" is the paper's Methods section.

- Running (`run_mask`): code, selectSignals_paper.m, sections "Select rest vs movement periods" and
  "Select strict running"; Methods, "Analysis of signaling during locomotion", paragraph 1.
- 405 nm artifacts (`artifact_mask`): code, exclusionCriteria_allFigs.m; Methods, "Criteria for
  recording inclusion", paragraph 3. The Methods and the code differ; both are computed (see the function).
- Cross-correlations (`crosscorr`, `fastsmooth`): code, crossCorr2.m and crossCorr2SNcStr.m; MATLAB's
  crosscorr and T. O'Haver's fastsmooth, which the code calls.
- Triggered averages (`windows`): code, plotAverages_paper.m and alignSignals_paper.m (105 bins on
  either side, more than 2 events, 5-bin smoothing).
- Transients (`transients`): code, selectSignals_paper.m, lines 392 to 489, and removeFluctuations in the same
  file; Methods, "Criteria for recording inclusion", paragraph 1, and "Analysis of signaling during
  locomotion", paragraph 6.
- Accelerations (`select_acc_dec`): code, AccDecSizeAnalysis.m; Methods, same section, paragraph 5.
- Stimulus responses (`WINDOWS`): Methods, "Analysis of responses to rewards and air puffs", and the
  windows of RewardPuffAnalysis.m as a variant.

Nothing is written to disk: each file is streamed, reduced to per-recording measures, and dropped.
"""
import time
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import remfile
import requests
from scipy import ndimage, stats

DANDISET = "001038"
VERSION = "0.261209.0921"
API = "https://api.dandiarchive.org/api"
HZ = 100  # processed series
WIN = 100  # lags of the cross-correlations, 1 s
EDGE = 105  # bins kept on either side of a trigger (code: 100 + 5)
STIM_EXCLUDE = 500  # 5 s after a stimulus
SNR_MIN = 10
RUN_MIN = 100  # s
ACC405_MAX = 0.1
RG405_MAX = 0.12
BAD_MAX = 0.05
SUBTYPES = {"VGlut": "Vglut2", "Calb": "Calb1", "Raldh": "Aldh1a1", "Anxa": "Anxa1", "Dat": "DAT"}
# Response windows in bins relative to the trigger: (before start, before end, after start, after end)
WINDOWS = {"methods": (-50, 0, 5, 55), "code": (-55, -5, 0, 50)}
TABLE = "general/FiberPhotometry/FiberPhotometryTable/"
DFF = "processing/ophys/DfOverFFiberPhotometryResponseSeries"


# ---------------------------------------------------------------- archive

def list_assets(version=VERSION):
    url = f"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=1000"
    out = []
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        page = r.json()
        out += [{"path": a["path"], "asset_id": a["asset_id"], "size": a["size"]} for a in page["results"]]
        url = page["next"]
    return sorted(out, key=lambda a: a["path"])


def open_nwb(asset, chunk=400_000):
    """Open an asset as a stream. The download address is resolved once, which saves a redirect per read."""
    r = requests.head(f"{API}/assets/{asset['asset_id']}/download/", allow_redirects=False, timeout=60)
    r.raise_for_status()
    return h5py.File(remfile.File(r.headers["Location"], _min_chunk_size=chunk), "r")


def _retry(args):
    """Run a reader on one file. Only network errors are retried; any other error stops the run."""
    fn, asset, kw = args
    for attempt in range(5):
        try:
            with open_nwb(asset, kw.get("chunk", 400_000)) as f:
                return fn(f, asset, **{k: v for k, v in kw.items() if k != "chunk"})
        except (requests.RequestException, OSError) as e:
            if attempt == 4:
                raise RuntimeError(f"{asset['path']}: {e!r}") from e
            time.sleep(3 * (attempt + 1))


def map_files(fn, assets, workers=32, **kw):
    """Apply a reader to many files, in parallel processes (most of the time is spent waiting on the network)."""
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_retry, [(fn, a, kw) for a in assets], chunksize=1))


def text(ds):
    return np.array([x.decode() if isinstance(x, bytes) else x for x in ds[()].ravel()], dtype=object)


# ---------------------------------------------------------------- per-file readers

def read_metadata(f, asset):
    """One row per recording (a fiber at one depth), with the file's own quality columns."""
    loc = text(f[TABLE + "location"])
    n = len(loc) // 2  # the table has the 470 nm rows, then the 405 nm rows
    shape = f[DFF + "/data"].shape
    sub = f["general/subject/subject_id"][()].decode()
    has_ev = "processing/behavior/Events" in f
    et = text(f["processing/behavior/Events/event_type"]) if has_ev else np.array([], object)
    rows = []
    for i in range(n):
        row = dict(path=asset["path"], subject=sub, mouse=sub.rstrip("L"), subtype=SUBTYPES[sub.split("-")[0]],
                   session=f["general/session_id"][()].decode(), fiber=i, n_fibers=n, location=loc[i],
                   target=text(f[TABLE + "recording_target_type"])[i],
                   sex=f["general/subject/sex"][()].decode(), samples=shape[0],
                   n_columns=shape[1] if len(shape) > 1 else 1,
                   stimuli="acquisition/Reward/data" in f,
                   raw100="acquisition/FiberPhotometryResponseSeries/data" in f,
                   wheel_events="processing/behavior/WheelEvents/timestamp" in f)
        for k, c in dict(snr="signal_to_noise_ratio", acc405="cross_correlation_with_acceleration",
                         run_s="running_time_in_s", artifact_flag="has_isosbestic_artifacts",
                         depth="fiber_depth_in_mm", norm="normalized_fluorescence").items():
            col = f[TABLE + c][()]
            row[k] = float(col[i])
            row[k + "_405"] = float(col[i + n])
        row["AP"], row["ML"], row["DV"] = f[TABLE + "coordinates"][i].astype(float)
        for k in ("Reward", "RewardAll", "AirPuff", "Light"):
            row["n_" + k] = int((et == k).sum())
        rows.append(row)
    return rows


def load_traces(f):
    """The processed 100 Hz traces of a file, the stimuli as binary vectors, and the stored wheel events."""
    s = {"t0": float(f[DFF + "/starting_time"][()]), "v": f["processing/behavior/Velocity/data"][:],
         "a": f["processing/behavior/Acceleration/data"][:]}
    for k, name in (("dff", DFF), ("iso", DFF + "Isosbestic")):
        x = f[name + "/data"][:]
        s[k] = x.reshape(len(x), -1)
    n = len(s["v"])
    s["norm"] = f[TABLE + "normalized_fluorescence"][:s["dff"].shape[1]]
    s["stim"] = {}
    if "processing/behavior/Events" in f:
        g = f["processing/behavior/Events"]
        et = text(g["event_type"])
        on = np.round((g["start_time"][:] - s["t0"]) * HZ).astype(int)
        off = np.round((g["stop_time"][:] - s["t0"]) * HZ).astype(int)
        tags = text(g["tags"])
        ti = np.r_[0, g["tags_index"][:].astype(int)]
        tagset = [set(tags[ti[i]:ti[i + 1]]) for i in range(len(et))]

        def vec(keep):
            x = np.zeros(n, bool)
            for i in np.flatnonzero(keep):
                x[max(on[i], 0):off[i] + 1] = True
            return x
        is_rew = et == "Reward"
        tag = lambda t: np.array([t in q for q in tagset], bool)
        for k in ("Reward", "RewardAll", "AirPuff", "Light", "Licking", "MovOnOff"):
            s["stim"][k] = vec(et == k)
        s["stim"]["small"] = vec(is_rew & tag("short"))
        s["stim"]["large"] = vec(is_rew & tag("long"))
        s["stim"]["rest"] = vec(is_rew & tag("rest"))
        s["stim"]["not_rest"] = vec(is_rew & ~tag("rest"))
        # by pulse length, for sessions whose rewards form two clear groups (up to 4 and from 5 samples apart)
        d = off - on
        if (is_rew & (d >= 5)).any():
            s["stim"]["small_by_length"], s["stim"]["large_by_length"] = vec(is_rew & (d < 5)), vec(is_rew & (d >= 5))
        else:
            s["stim"]["small_by_length"], s["stim"]["large_by_length"] = s["stim"]["small"], s["stim"]["large"]
    s["acc_on"] = s["dec_on"] = None
    if "processing/behavior/WheelEvents/timestamp" in f:
        ts = np.round((f["processing/behavior/WheelEvents/timestamp"][:] - s["t0"]) * HZ).astype(int)
        names = text(f["processing/behavior/WheelEventTypes/event_name"])
        kind = names[f["processing/behavior/WheelEvents/event_type"][:]]
        for k, name in (("acc_on", "Acceleration onset"), ("dec_on", "Deceleration onset")):
            x = np.zeros(n, bool)
            x[ts[kind == name]] = True
            s[k] = x
    return s


# ---------------------------------------------------------------- ports of the paper's MATLAB functions

def mround(x):
    return int(np.floor(x + 0.5))


def fastsmooth(x, w):
    """Centered sliding mean, rectangular, with zeros at the ends (fastsmooth's defaults)."""
    x = np.asarray(x, float)
    half = mround(w / 2)
    c = np.cumsum(np.r_[0.0, x])
    s = np.zeros(len(x))
    m = (c[w:] - c[:-w]) / w  # m[k] is the mean of x[k:k+w]
    s[half - 1:half - 1 + len(m)] = m
    return s


def smooth5(x):
    """The code's smoothing: 5 bins, the ends left as they were."""
    s = fastsmooth(x, 5)
    return np.where(s == 0, x, s)


def crosscorr(y1, y2, win):
    """MATLAB's crosscorr: at a positive lag, y2 follows y1. Returns lags -win to win."""
    a, b = y1 - y1.mean(), y2 - y2.mean()
    n = len(a)
    size = 1 << int(np.ceil(np.log2(2 * n)))
    c = np.fft.irfft(np.conj(np.fft.rfft(a, size)) * np.fft.rfft(b, size), size)
    return np.r_[c[-win:], c[:win + 1]] / np.sqrt((a @ a) * (b @ b))


def fill_next(x):
    """Replace NaN samples by the sample after them, as the code does."""
    x = x.copy()
    for i in np.flatnonzero(np.isnan(x))[::-1]:
        x[i] = x[i + 1] if i + 1 < len(x) else x[i - 1]
    return x


def _runs(x):
    d = np.diff(np.r_[0, x.astype(int), 0])
    return np.flatnonzero(d == 1), np.flatnonzero(d == -1)  # start, stop (exclusive)


def moving_mask(v, thresh1=0.0237, thresh2=0.0101, rest=51):
    """MovOnOff: hysteresis on speed, single-bin movements dropped, rests shorter than 0.5 s filled."""
    n = len(v)
    e = np.full(n, -1)
    with np.errstate(invalid="ignore"):
        e[np.abs(v) > thresh1] = 1
        e[np.abs(v) < thresh2] = 0
        e[0] = 0 if abs(v[0]) < thresh2 else 1
    last = np.maximum.accumulate(np.where(e >= 0, np.arange(n), 0))
    pre = e[last]
    st = pre.copy()
    k = np.convolve(pre, np.ones(5, int), "same")
    lone = (pre == 1) & (k == 1)
    lone[:2] = lone[-2:] = False
    st[lone] = 0
    if not st.any():
        return np.zeros(n, bool)
    out = np.ones(n, bool)
    first, final = np.flatnonzero(st)[[0, -1]]
    out[:first] = False
    out[final + 1:] = False
    a, b = _runs(st == 0)
    for i, j in zip(a, b):
        if j - i >= rest:
            out[i:j] = False
    return out


def run_mask(v, stim):
    """Run: bouts longer than 0.5 s with a mean velocity above 0.2 m/s, trimmed by 0.1 s, outside the 5 s
    after a stimulus. `stim` is the binary vector of all stimuli, or None."""
    m = moving_mask(v).astype(int)
    d = np.diff(m)
    on = np.flatnonzero(d == 1)  # last sample at rest
    off = np.r_[np.flatnonzero(d == -1), len(v) - 1]
    run = np.zeros(len(v), bool)
    for o in on:
        e = off[off > o]
        if not len(e):
            continue
        e = e[0]
        if e - o > 50 and np.nanmean(v[o:e + 1]) > 0.2:
            run[o + 10:e - 10] = True
    return exclude_after(run, stim)


def exclude_after(x, stim):
    if stim is None or not stim.any():
        return x
    x = x.copy()
    a, b = _runs(stim)
    for i, j in zip(a, b):
        x[i:j - 1 + STIM_EXCLUDE + 1] = False
    return x


def artifact_mask(iso, norm, how="code"):
    """Samples of a 405 nm trace marked as movement artifact.

    "code": exclusionCriteria_allFigs.m as published. The noise bound is the 99.5th percentile of the
    absolute noise (line 210), and two edge conditions (lines 237 and 240) are inverted against the code's
    own comment ("If some bad sections are too close to edge, remove even if short"): the samples from the
    last onset to the end are marked when that onset is NOT near the end, and those from the start to the
    first offset when that is NOT near the start.
    "edges": the code's bound, with the edge conditions as that comment describes them.
    "bound": the maximum absolute noise as the bound, as the Methods state, with the published edge conditions.
    "methods": both, the maximum as the bound and the edge conditions as described."""
    x = fill_next(iso * norm)
    n = len(x)
    noise = np.abs(x - fastsmooth(x, 10))
    bound = noise.max() if how in ("bound", "methods") else np.sort(noise)[mround(n * (1 - 0.005)) - 1]
    very = np.abs(x) > 3 * bound
    bad = (np.abs(x) > bound).astype(int)
    d = np.diff(bad)
    on, off = np.flatnonzero(d == 1), np.flatnonzero(d == -1)  # 0-based index of the sample before the change
    if len(on) and len(off):
        if on[0] < off[0] and len(on) > len(off):
            on = on[:-1]
        elif on[0] > off[0] and len(on) < len(off):
            off = off[1:]
        elif on[0] > off[0] and len(on) == len(off):
            off, on = off[1:], on[:-1]
        if len(on) and len(off):
            late, early = on[-1] + 1 <= n - 20, off[0] + 1 >= 20
            if how in ("edges", "methods"):
                late, early = not late, not early
            if late:
                very[on[-1]:] = True
            if early:
                very[:off[0] + 1] = True
            for i, j in zip(on, off):
                if j - i >= 20:
                    very[max(i - 10, 0):min(j + 10, n - 1) + 1] = True
    return very


def zero_crossings(y):
    """ZeroX.m, 0-based: the sample nearest each crossing."""
    n = len(y)
    with np.errstate(invalid="ignore"):
        k = np.flatnonzero(y * np.roll(y, -1) <= 0)
        k = k[k < n - 1]
        near = np.where(np.abs(y[k]) < np.abs(y[k + 1]), k, k + 1)
    return np.unique(near)


def select_acc_dec(a, thresh=2.0, min_bins=5, guard=25):
    """Isolated large accelerations and decelerations: onset masks and the peak of each. Returns the onset
    index and the peak (positive for accelerations, negative for decelerations)."""
    z = zero_crossings(a)[1:]
    on, pk = [], []
    for i, j in zip(z[:-1], z[1:]):
        if j - i > min_bins:
            seg = a[i:j + 1]
            p = seg[np.nanargmax(np.abs(seg))]
            if abs(p) > thresh:
                on.append(i)
                pk.append(p)
    on, pk = np.array(on, int), np.array(pk, float)
    if len(on) < 2:
        return on, pk
    gap = np.diff(on)
    alone = (np.r_[np.inf, gap] > guard) & (np.r_[gap, np.inf] > guard)
    return on[alone], pk[alone]


def transients(dff, norm):
    """Well-isolated transients of one 470 nm trace (selectSignals_paper.m, lines 392 to 489): a rise of more than 0.03
    dF/F followed by a decay of more than 0.005, in the trace less its running 8th percentile (251 bins).
    Returns a mask of the peaks and the signal-to-noise ratio the code computes from them. The code sets the ratio
    to 0 below 0.0222 transients per sample (line 399); the stored ratios do not follow that, so it is left out."""
    x = fill_next(dff * norm)
    n, half = len(x), 125
    noise = (x - fastsmooth(x, 10)).std(ddof=1)
    base = ndimage.rank_filter(x, rank=mround(251 * 0.08) - 1, size=251)
    for i in [*range(min(half, n)), *range(max(n - half, 0), n)]:  # shorter windows at the ends
        w = np.sort(x[max(i - half, 0):i + half + 1])
        base[i] = w[mround(len(w) * 0.08) - 1]
    flat = x - base
    smooth = fastsmooth(flat, 20)
    slope = fastsmooth(np.diff(smooth), 20)
    z = zero_crossings(slope)
    peaks = np.zeros(n, bool)
    for i, j, k in zip(z[:-2], z[1:-1], z[2:]):
        seg = slope[i:j + 1]
        if seg.max() > abs(seg.min()) and smooth[j] - smooth[i] > 0.03 and smooth[k] - smooth[j] < -0.005:
            peaks[j] = True
    amp = np.sort(flat[peaks])
    return peaks, amp[mround(len(amp) * 0.8) - 1] / noise if len(amp) else 0.0


def onsets(x, n_before=EDGE, n_after=EDGE):
    """Rising edges far enough from the ends (alignSignals_paper.m), 0-based."""
    i = np.flatnonzero(np.diff(x.astype(int)) > 0) + 1
    return i[(i + 1 >= n_before) & (i + 1 <= len(x) - n_after)]


def windows(x, idx, n_before=EDGE, n_after=EDGE):
    """Events by samples. The trigger is column n_before - 1."""
    return x[idx[:, None] + np.arange(-n_before + 1, n_after + 1)]


def trapz(y):
    return ((y[..., 1:] + y[..., :-1]) / 2).sum(-1) / HZ


def response(ev, which):
    """Integral after minus integral before the trigger, per event, on the 0 to 100 scale."""
    c = EDGE - 1
    a, b, s, e = WINDOWS[which]
    ev = ev.copy()
    prev = np.roll(ev, 1, axis=1)
    ev[np.isnan(ev)] = prev[np.isnan(ev)]
    return 100 * (trapz(ev[:, c + s:c + e + 1]) - trapz(ev[:, c + a:c + b + 1]))


# ---------------------------------------------------------------- one file, reduced to measures

def stim_vector(s, reward="RewardAll"):
    """All stimuli: every reward, consumed or not, every air puff and every light. The Methods exclude 5 s "after
    any stimulus"; the code (excludeRew in selectSignals_paper.m) uses only the consumed rewards (`Reward`),
    which `reward` can choose."""
    if not s["stim"]:
        return None
    return s["stim"][reward] | s["stim"]["AirPuff"] | s["stim"]["Light"]


def running_cc(acc, x, run, keep, win=WIN):
    ok = keep & ~np.isnan(x) & ~np.isnan(acc) & run
    return crosscorr(acc[ok], x[ok], win) if ok.sum() > 2 * win else np.full(2 * win + 1, np.nan)


def quintile_amplitudes(x, a, stim):
    """AccDecSizeAnalysis.m for one recording: per direction, the amplitude of the averaged dF/F in each
    quintile of peak size. The first row is the largest excursion of either sign (code), the second the maximum.
    Artifact samples are not removed here, as AccDecSizeAnalysis.m does not remove them."""
    on, pk = select_acc_dec(a)
    keep = exclude_after(np.ones(len(a), bool), stim)[on] if len(on) else np.zeros(0, bool)
    on, pk = on[keep], pk[keep]
    out = {}
    for name, sel in (("acc", pk > 0), ("dec", pk < 0)):
        i, p = on[sel], np.abs(pk[sel])
        srt = np.sort(p)
        amp = np.full((2, 5), np.nan)
        if len(srt) >= 5:
            for q in range(5):
                lo = srt[mround(q / 5 * len(srt))]
                hi = srt[mround((q + 1) / 5 * len(srt)) - 1]
                j = i[(p >= lo) & (p <= hi)]
                j = j[(j + 1 >= 100) & (j + 1 <= len(a) - 100)]
                if len(j) > 2:
                    m = smooth5(np.nanmean(windows(x, j, 100, 100), 0))[99:]
                    up, down = m.max() - m[0], m.min() - m[0]
                    amp[0, q] = up if abs(up) >= abs(down) else down
                    amp[1, q] = up
        out[name] = amp
        out["n_" + name] = len(i)
    return out


def measures(s, x, iso, keep, run, run_all, peaks):
    """The measures of one recording with the artifact samples (~keep) removed from every trace, as the
    code does. `run` leaves out the 5 s after a stimulus and `run_all` does not. `peaks` marks the transients."""
    r = {}
    both = keep & ~np.isnan(x) & ~np.isnan(iso)
    for k, m in (("", run), ("_all", run_all)):
        r["cc" + k] = smooth5(running_cc(s["a"], x, m, both))
    r["cc_iso"] = smooth5(running_cc(s["a"], iso, run, both))
    xk, ik, c0 = x[keep], iso[keep], EDGE - 1
    for k in ("acc_on", "dec_on"):
        i = onsets(s[k][keep]) if s[k] is not None else np.zeros(0, int)
        r["n_" + k] = len(i)
        if len(i) > 2:
            ev = windows(xk, i)
            r["avg_" + k] = smooth5(np.nanmean(ev, 0))
            d = ev[:, c0:c0 + 76] - ev[:, [c0]]
            r["p_" + k] = 100 * float((trapz(d) > 0).mean())
    i = onsets((peaks & run)[keep])  # acceleration around the transients while running (code: peaksGRun)
    r["n_peaks"] = len(i)
    if len(i) > 2:
        r["avg_peaks"] = smooth5(np.nanmean(windows(s["a"][keep], i), 0))
    for k in ("Reward", "RewardAll", "AirPuff", "small", "large", "small_by_length", "large_by_length", "rest",
              "not_rest") if s["stim"] else ():
        i = onsets(s["stim"][k][keep])
        r["n_" + k] = len(i)
        if len(i) > 2:
            ev = windows(xk, i)
            for w in WINDOWS:
                r[f"{k}_{w}"] = float(np.nanmean(response(ev, w)))
                r[f"{k}_{w}_iso"] = float(np.nanmean(response(windows(ik, i), w)))
            if k in ("Reward", "AirPuff"):
                r["trace_" + k] = 100 * smooth5(np.nanmean(ev, 0))
    return r


def reduce_file(f, asset):
    """Every per-recording measure the notebook uses, for the fibers of one file with a signal-to-noise
    ratio of 10 or more. Traces are not returned."""
    s = load_traces(f)
    n = len(s["v"])
    stim = stim_vector(s)
    run, run_all = run_mask(s["v"], stim), run_mask(s["v"], None)
    snr = f[TABLE + "signal_to_noise_ratio"][:s["dff"].shape[1]]
    loc = text(f[TABLE + "location"])
    file_out = {"path": asset["path"], "run_s": run.sum() / HZ, "run_all_s": run_all.sum() / HZ,
                "run_consumed_s": run_mask(s["v"], stim_vector(s, "Reward")).sum() / HZ, "t0": s["t0"], "samples": n,
                "nan_v": int(np.isnan(s["v"]).sum()), "v_range": (np.nanmin(s["v"]), np.nanmax(s["v"])),
                "a_range": (np.nanmin(s["a"]), np.nanmax(s["a"]))}
    # stored acceleration against the velocity, stored bouts and stored onsets against the ports
    v0 = fill_next(s["v"])
    acc = np.r_[0, np.diff(fastsmooth(v0, 6)) * HZ]
    ok = ~np.isnan(s["a"])
    ok[:10] = ok[-10:] = False
    file_out["acc_r"] = np.corrcoef(acc[ok], s["a"][ok])[0, 1] if s["a"][ok].std() > 0 else np.nan
    if s["stim"] and s["stim"]["MovOnOff"].any():
        file_out["mov_agree"] = float((moving_mask(s["v"]) == s["stim"]["MovOnOff"]).mean())
    if s["acc_on"] is not None:
        on, pk = select_acc_dec(s["a"])
        k = exclude_after(np.ones(n, bool), stim)[on]
        mine = (set(on[k & (pk > 0)]), set(on[k & (pk < 0)]))
        st = (set(np.flatnonzero(s["acc_on"])), set(np.flatnonzero(s["dec_on"])))
        file_out["wheel"] = [(len(x), len(y), len(x & y)) for x, y in zip(st, mine)]
    if s["stim"]:
        lick = s["stim"]["Licking"]
        i = onsets(s["stim"]["Reward"])
        file_out["lick"] = windows(lick.astype(float), i).mean(0) if len(i) > 2 else None
        i = onsets(s["stim"]["AirPuff"])
        file_out["puff_acc"] = np.nanmean(np.abs(windows(s["a"], i)), 0) if len(i) > 2 else None

    recs, masks = {}, {}
    for c in range(s["dff"].shape[1]):
        if not snr[c] >= SNR_MIN:
            continue
        x, iso = s["dff"][:, c], s["iso"][:, c]
        r = {"path": asset["path"], "fiber": c, "nan": int(np.isnan(x).sum()),
             "dff_max": float(np.nanmax(x)), "dff_median": float(np.nanmedian(x))}
        for k, m in (("", run), ("_all", run_all)):
            r["acc405_again" + k] = float(np.abs(running_cc(s["a"], iso, m, ~np.isnan(x), 50)).max())
        for h in ("code", "edges", "bound", "methods"):
            masks[c, h] = artifact_mask(iso, s["norm"][c], h)
            r["bad_" + h] = float(masks[c, h].mean())
        peaks, r["snr_again"] = transients(x, s["norm"][c])
        r["transient_rate"] = float(peaks.mean())
        r["quintiles"] = quintile_amplitudes(x, s["a"], stim)
        for h in ("code", "methods"):
            r[h] = measures(s, x, iso, ~masks[c, h], run, run_all, peaks)
        recs[c] = r

    dual = None
    if len(recs) == 2 and sorted(l == "SNc" for l in loc[:2]) == [False, True]:
        a, b = (0, 1) if loc[0] == "SNc" else (1, 0)  # soma, axon
        g, r_, gi, ri = s["dff"][:, a], s["dff"][:, b], s["iso"][:, a], s["iso"][:, b]
        ok = ~(np.isnan(g) | np.isnan(r_) | np.isnan(gi) | np.isnan(ri))
        # exclusionCriteria_allFigs.m: the mean of (R405, G) and (R, G405)
        iso_cc = (crosscorr(ri[ok], g[ok], 50) + crosscorr(r_[ok], gi[ok], 50)) / 2
        ccs = {}
        for h in ("code", "methods"):
            k = ok & ~masks[a, h] & ~masks[b, h]
            ccs[h] = smooth5(crosscorr(g[k], r_[k], WIN))
        dual = {"path": asset["path"], "soma": a, "axon": b, "rg405": float(np.abs(iso_cc).max()),
                "cc": ccs["code"], "peak": float(ccs["code"].max()),
                "peak_methods": float(ccs["methods"].max()), "peak_lag": (int(ccs["code"].argmax()) - WIN) / HZ}
    return {"file": file_out, "recordings": list(recs.values()), "dual": dual}


# ---------------------------------------------------------------- the raw and the processed clock

def clock_offset(f, asset):
    """Where the processed 470 nm dF/F lies in the raw 100 Hz fluorescence of the same file: the lag that
    best aligns their sample-to-sample changes, less the stated starting time. 0 s means one clock."""
    n4 = f["acquisition/Fluorescence/data"].shape[0]
    d = f[DFF + "/data"]
    out = {"path": asset["path"], "t0": float(f[DFF + "/starting_time"][()]), "processed_s": d.shape[0] / HZ,
           "raw_s": n4 / 40 / HZ, "raw_rate": float(f["acquisition/Fluorescence/starting_time"].attrs["rate"]),
           "offset_s": np.nan, "r": np.nan}
    raw = "acquisition/FiberPhotometryResponseSeries/data"
    if raw not in f:
        return out
    x, y = f[raw][:], d[:]
    x, y = x.reshape(len(x), -1), y.reshape(len(y), -1)
    best = (np.nan, -1)
    for c in range(y.shape[1]):
        a, b = (np.diff(np.nan_to_num(z[:, c])) for z in (x, y))
        if len(b) < 3000:  # short series: r at every lag, since a product alone favors stretches of high variance
            z = (b - b.mean()) / b.std()
            r = np.array([(w - w.mean()) @ z / (len(b) * w.std()) if w.std() > 0 else -1
                          for w in np.lib.stride_tricks.sliding_window_view(a, len(b))])
            if r.max() > best[1]:
                best = (int(r.argmax()) / HZ - out["t0"], r.max())
            continue
        a, b = (np.clip(z, *np.percentile(z, [0.5, 99.5])) for z in (a, b))
        n = 1 << int(np.ceil(np.log2(len(a) + len(b))))
        k = int(np.fft.irfft(np.fft.rfft(a, n) * np.conj(np.fft.rfft(b, n)), n).argmax())
        k = k - n if k > n // 2 else k
        i, j = max(k, 0), max(-k, 0)
        m = min(len(a) - i, len(b) - j)
        r = np.corrcoef(a[i:i + m], b[j:j + m])[0, 1] if m > 100 else -1
        if r > best[1]:
            best = (k / HZ - out["t0"], r)
    out["offset_s"], out["r"] = best
    return out


def bin_raw(x):
    """A raw 4 kHz series averaged to 100 Hz."""
    return x[:len(x) // 40 * 40].reshape(-1, 40).mean(1)


def clock_check(f, asset):
    """For a file whose processed series is off the raw clock: whether the velocity and the reward events are off by
    the same amount as dF/F. Gives r of the processed with the raw velocity at the stated and at the shifted time,
    the range over reward events of the nearest raw reward pulse minus the event time, and the descriptions and
    comments of the raw and processed series."""
    c = clock_offset(f, asset)
    raw, vel = bin_raw(f["acquisition/Velocity/data"][:]), f["processing/behavior/Velocity/data"][:]

    def r_at(t):
        i = round(t * HZ)
        a, b = raw[max(i, 0):i + len(vel)], vel[max(-i, 0):]
        n = min(len(a), len(b))
        ok = np.isfinite(a[:n]) & np.isfinite(b[:n])
        return np.corrcoef(a[:n][ok], b[:n][ok])[0, 1]
    out = {"path": asset["path"], "starting_time": c["t0"], "offset_s": c["offset_s"], "r_dff": c["r"],
           "r_velocity_stated": r_at(c["t0"]), "r_velocity_shifted": r_at(c["t0"] + c["offset_s"]),
           "past_raw_end_s": max(c["t0"] + c["processed_s"] - c["raw_s"], 0), "rewards": 0,
           "texts": tuple(sorted({str(f[k].attrs[n]) for k in (DFF, "processing/behavior/Velocity", "acquisition/Velocity",
                                                               "acquisition/FiberPhotometryResponseSeries")
                                  for n in ("description", "comments")}))}
    if "processing/behavior/Events" in f and "acquisition/Reward/data" in f:
        x = bin_raw(f["acquisition/Reward/data"][:])
        pulse = (np.flatnonzero(np.diff((x > 0.05).astype(int)) == 1) + 1) / HZ
        ev = f["processing/behavior/Events"]
        t = ev["start_time"][:][text(ev["event_type"]) == "RewardAll"]
        if len(t) and len(pulse):
            d = pulse[np.abs(pulse[None] - t[:, None] - c["offset_s"]).argmin(1)] - t
            out.update(rewards=len(t), pulse_minus_event_min=d.min(), pulse_minus_event_max=d.max())
    return out


def reward_rows(f, asset):
    """(onset, last sample, tags) of every consumed reward event of a file, in samples of 10 ms."""
    if "processing/behavior/Events" not in f:
        return []
    g, t0 = f["processing/behavior/Events"], float(f[DFF + "/starting_time"][()])
    on, off = (np.round((g[k][:] - t0) * HZ).astype(int) for k in ("start_time", "stop_time"))
    tags, ti = text(g["tags"]), np.r_[0, g["tags_index"][:].astype(int)]
    return [(asset["path"], int(on[i]), int(off[i]), sorted(set(tags[ti[i]:ti[i + 1]]) - {""}))
            for i in np.flatnonzero(text(g["event_type"]) == "Reward")]


# ---------------------------------------------------------------- statistics

def signrank(x, y=None):
    d = np.asarray(x, float) if y is None else np.asarray(x, float) - np.asarray(y, float)
    return stats.wilcoxon(d[~np.isnan(d)]).pvalue


def ranksum(x, y):
    x, y = (np.asarray(z, float) for z in (x, y))
    return stats.mannwhitneyu(x[~np.isnan(x)], y[~np.isnan(y)]).pvalue


def positive_integral(cc):
    """Integral of a cross-correlation over lags 0 to 1 s."""
    return trapz(np.asarray(cc)[..., WIN:])


def pca_uncentered(X):
    """Loadings (columns; the largest loading of each is positive, as in MATLAB) and percent variance."""
    _, s, vt = np.linalg.svd(X, full_matrices=False)
    vt = vt * np.sign(vt[np.arange(len(vt)), np.abs(vt).argmax(1)])[:, None]
    return vt.T, 100 * s ** 2 / (s ** 2).sum()


def pc_angles(scores):
    z = scores[:, :2] / scores[:, :2].std(0, ddof=1)
    return np.degrees(np.arctan2(z[:, 1], z[:, 0])) % 360


def in_overlap(df, radius=0.5):
    """Within 0.5 mm of the code's circle centers, in mm as the claims file converts them."""
    out = np.zeros(len(df), bool)
    for ap, ml, dv in ((0.86, 1.51, 3.50), (0.50, 1.84, 3.51)):
        out |= ((df.AP - ap).abs() < 0.01) & (np.hypot(df.ML - ml, df.DV - dv) <= radius)
    return out


# ---------------------------------------------------------------- infinite values in the raw voltages

def infinite_samples(f, asset):
    """Infinite samples of the raw 4 kHz voltages, and how many of the air puff ones fall in an air puff event."""
    out = {"path": asset["path"]}
    for k in ("Velocity", "Licking", "Reward", "AirPuff"):
        name = f"acquisition/{k}/data"
        if name in f:
            x = f[name][:]
            bad = np.isinf(x)
            out[k], out[k + "_max"] = int(bad.sum()), float(np.abs(x[~bad]).max())
            if k == "AirPuff" and bad.any():
                ev = f["processing/behavior/Events"]
                puff = text(ev["event_type"]) == "AirPuff"
                t = np.flatnonzero(bad) / f[f"acquisition/{k}/starting_time"].attrs["rate"]
                a, b = ev["start_time"][:][puff], ev["stop_time"][:][puff]
                out["in_puff"] = int(((t[:, None] > a - 0.15) & (t[:, None] < b + 0.15)).any(1).sum()) if len(a) else 0
    return out
