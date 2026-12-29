"""Loading and measures for Ramachandran, Niu, Yu & He (2022) on dandiset 000173.

The dandiset holds, per NWB file, only a units table of spike times. It has no stimulus
times, no ultrasound times, no electrode positions and no condition labels other than the
file's identifier ("BH249_100sham"). This module recovers what the analysis needs from the
spike times themselves, and says so at each step:

- Copies. Each recording is deposited two or three times under different asset paths
  (identical spike times). `distinct_recordings` keeps one asset per recording.
- Session layout. Each file holds the file's own ultrasound session followed by the
  animal's sham session, which is also held, sorted separately, in the animal's other
  files (`shared_region`). Within a session the 30 min before and the 60 min after
  ultrasound were recorded as separate blocks and joined, so the peripheral stimulus
  train (one pulse every 5 s, Methods, Setup and Experimental Design) changes phase where
  they join (`phase_change_points`). That join is taken as the end of ultrasound.
- Stimulus times. The EMG artifact times the paper used (Methods, Setup and Experimental
  Design: "the artifact from the electrical stimulus onset was recorded and detected") are
  not in the dandiset. Within each block the stimulus is taken as strictly periodic, as the
  paper reports ("observed exactly 5 seconds apart"), and its phase is set at the onset of
  the population response (`stimulus_times`). This is an assumption; a shift of the
  stimulus time by a few ms moves only a few ms of baseline-subtracted activity in or out
  of the 0.5 s windows.

Parameters and where they come from:
- 120 trials (10 min) before and after ultrasound: Methods, Electrophysiological
  Preprocessing and Analysis, paragraph 1 (claims file header, Windows).
- 0.5 s baseline before and 0.5 s response after each stimulus: same paragraph.
- STTC with delta t = 50 ms on continuous spike trains: Methods, paragraph 2 (Cutts &
  Eglen 2014, equation 1).
- Analysis windows of 60 s for the phase track, the 10 min either side of a candidate join,
  the 2 ms bins of the response onset and the 0.05 s phase step: standard choices of this
  module for locating blocks, not from the paper; the notebook prints the located
  boundaries and their distance from the nominal 30 min.
"""

from __future__ import annotations

import hashlib
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import remfile
import requests
from scipy.signal import fftconvolve

DANDISET = "000173"
VERSION = "0.220927.0404"
API = "https://api.dandiarchive.org/api"
FS = 24414.0625          # the spike times are whole samples at this rate (checked in the notebook)
PERIOD = 5.0             # peripheral stimulation every 5 s (Methods, Setup and Experimental Design)
TRIALS = 120             # 120 trials = 10 min before and after ultrasound (Methods, paragraph 1)
WIN = 0.5                # 0.5 s baseline and response windows (Methods, paragraph 1)
DT_STTC = 0.05           # STTC delta t (Methods, paragraph 2)


# --- the archive -----------------------------------------------------------------

def list_assets() -> list[dict]:
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=400"
    out = []
    while url:
        page = requests.get(url, timeout=60).json()
        out += page["results"]
        url = page.get("next")
    return out


def _s3_url(asset_id: str) -> str:
    meta = requests.get(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/{asset_id}/", timeout=60).json()
    return [u for u in meta["contentUrl"] if "s3" in u][0]


def read_file(asset: dict) -> dict:
    """Stream one NWB file and return its identifier, start time, subject and spike times."""
    with h5py.File(remfile.File(_s3_url(asset["asset_id"])), "r") as f:
        st = f["units/spike_times"][:]
        idx = f["units/spike_times_index"][:]
        rec = dict(
            path=asset["path"], asset_id=asset["asset_id"],
            identifier=f["identifier"][()].decode(),
            start=f["session_start_time"][()].decode(),
            subject=f["general/subject/subject_id"][()].decode(),
            unit_columns=sorted(f["units"].keys()),
            groups={k: sorted(f[k].keys()) for k in ("acquisition", "processing", "intervals", "stimulus/presentation")
                    if k in f},
            has_electrodes="extracellular_ephys" in f["general"] and "electrodes" in f["general/extracellular_ephys"],
        )
    rec["units"] = [np.asarray(u) for u in np.split(st, idx[:-1])]
    rec["digest"] = hashlib.md5(st.tobytes()).hexdigest()
    return rec


def read_all(assets: list[dict], workers: int = 8) -> list[dict]:
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(read_file, assets))


def distinct_recordings(files: list[dict]) -> tuple[list[dict], dict]:
    """One file per distinct set of spike times (the first asset path in sorted order); and the copies of each."""
    copies: dict[str, list[str]] = {}
    for f in sorted(files, key=lambda r: r["path"]):
        copies.setdefault(f["digest"], []).append(f["path"])
    keep = {paths[0] for paths in copies.values()}
    return [f for f in sorted(files, key=lambda r: r["path"]) if f["path"] in keep], copies


def condition_of(identifier: str) -> str:
    """'BH249_100sham' -> '100' (the SRF of the file's ultrasound session, in Hz)."""
    return identifier.split("_")[1].replace("sham", "")


# --- shared recordings between an animal's files -----------------------------------

def _samples(rec: dict) -> np.ndarray:
    return np.unique(np.round(np.concatenate(rec["units"]) * FS).astype(np.int64))


def shared_region(a: dict, b: dict, bw: float = 0.01, minute: float = 60.0) -> dict:
    """Find the offset at which file b holds the same spikes as file a, and where in a.

    The population trains are cross-correlated in 10 ms bins; the best lag is refined to the
    exact sample by counting spikes of a that fall on a spike of b. Returns the lag (s), the
    fraction of a's spikes per minute that coincide exactly with b's at that lag, and the
    same fraction at a lag 1 s away (chance).
    """
    A, B = _samples(a), _samples(b)
    ha = np.bincount((A / FS / bw).astype(int)).astype(float)
    hb = np.bincount((B / FS / bw).astype(int)).astype(float)
    xc = fftconvolve(hb, ha[::-1], mode="full")
    lag_bins = np.argmax(xc) - (len(ha) - 1)
    lag0 = int(lag_bins * bw * FS)
    sub = A[:: max(1, len(A) // 3000)]
    lo = np.searchsorted(B, sub + lag0 - int(2 * bw * FS))
    hi = np.searchsorted(B, sub + lag0 + int(2 * bw * FS))
    diffs = np.concatenate([B[i:j] - s for s, i, j in zip(sub, lo, hi)] + [np.array([lag0])])
    vals, counts = np.unique(diffs, return_counts=True)
    best = int(vals[np.argmax(counts)])
    hit = np.isin(A + best, B)
    chance = np.isin(A + best + int(FS), B)
    edges = np.arange(0, A.max() / FS + minute, minute)
    tot = np.histogram(A / FS, edges)[0]
    frac = np.histogram(A[hit] / FS, edges)[0] / np.maximum(tot, 1)
    frac_chance = np.histogram(A[chance] / FS, edges)[0] / np.maximum(tot, 1)
    return dict(lag=best / FS, edges=edges, frac=frac, chance=frac_chance, overall=hit.mean(),
                overall_chance=chance.mean())


# --- stimulus phase and session layout --------------------------------------------

def fold(t: np.ndarray, t0: float, t1: float, bw: float = 0.01, period: float = PERIOD) -> np.ndarray:
    """Spikes of the sorted train t in [t0, t1) folded at the period, in bins of bw."""
    s = t[np.searchsorted(t, t0):np.searchsorted(t, t1)]
    n = int(round(period / bw))
    return np.bincount(((s % period) / bw).astype(int) % n, minlength=n).astype(float)


def _peak(h: np.ndarray, bw: float) -> tuple[float, float]:
    hs = np.convolve(np.r_[h[-2:], h, h[:2]], np.ones(5) / 5, "valid")
    k = int(np.argmax(hs))
    return k * bw, (hs[k] - hs.mean()) / (hs.std() + 1e-12)


def phase_of(t: np.ndarray, t0: float, t1: float, bw: float = 0.01) -> tuple[float, float]:
    """Phase (s, modulo 5 s) of the peak of the folded population response, and its z-score."""
    return _peak(fold(t, t0, t1, bw), bw)


def _circ(d: float) -> float:
    return abs((d + PERIOD / 2) % PERIOD - PERIOD / 2)


def cycle_matrix(t: np.ndarray, bw: float = 0.01) -> np.ndarray:
    """Spike counts per 5 s cycle (rows, cycle k covers [5k, 5k+5)) and 10 ms phase bin (columns)."""
    n = int(round(PERIOD / bw))
    k = (t // PERIOD).astype(int)
    b = ((t % PERIOD) / bw).astype(int) % n
    m = np.zeros((k.max() + 1, n))
    np.add.at(m, (k, b), 1)
    return m


def phase_change_points(t: np.ndarray, side: float = 600.0, step: float = 30.0, zmin: float = 4.0,
                        jump: float = 0.05, bw: float = 0.01) -> list[dict]:
    """Times where the stimulus phase in the 10 min before differs from that in the 10 min after.

    A candidate every 30 s. Consecutive candidates whose phase difference exceeds 0.05 s, with
    the response locked on both sides (z of the folded response >= 4), form a run; the phases
    are taken in the 10 min before the run's first candidate and after its last, and the join is
    the 5 s cycle in the run (+-10 min) at which responses at the new phase overtake those at
    the old one (minimum of a cumulative sum).
    """
    m = cycle_matrix(t, bw)
    cs = np.vstack([np.zeros(m.shape[1]), np.cumsum(m, axis=0)])
    nc = m.shape[0]
    w = int(side / PERIOD)

    def ph(k0, k1):
        k0, k1 = max(0, k0), min(nc, k1)
        return _peak(cs[k1] - cs[k0], bw)

    cands = []
    for c in np.arange(side, nc * PERIOD - 60, step):
        k = int(c / PERIOD)
        p0, z0 = ph(k - w, k)
        p1, z1 = ph(k, k + w)
        d = _circ(p1 - p0) if (z0 >= zmin and z1 >= zmin) else 0.0
        cands.append((k, d))
    out, i = [], 0
    while i < len(cands):
        if cands[i][1] > jump:
            j = i
            while j + 1 < len(cands) and cands[j + 1][1] > jump:
                j += 1
            ka, kb = cands[i][0], cands[j][0]
            p0, z0 = ph(ka - w, ka)
            p1, z1 = ph(kb, kb + w)
            lo, hi = max(0, ka - w), min(nc, kb + w)
            half = int(0.05 / bw)
            b0 = (np.arange(-half, half + 1) + int(round(p0 / bw))) % m.shape[1]
            b1 = (np.arange(-half, half + 1) + int(round(p1 / bw))) % m.shape[1]
            d = m[lo:hi][:, b1].sum(1) - m[lo:hi][:, b0].sum(1)
            cum = np.cumsum(d - d.mean())
            kk = lo + int(np.argmin(cum)) + 1
            if _circ(p1 - p0) > jump:
                out.append(dict(t=float(kk * PERIOD), phase_before=p0, phase_after=p1, z_before=z0, z_after=z1))
            i = j + 1
        else:
            i += 1
    return out


def stimulus_times(t: np.ndarray, t0: float, t1: float, bw: float = 0.002) -> tuple[np.ndarray, dict]:
    """Stimulus times in [t0, t1): strictly periodic (period fitted to 5 s +- 0.2 ms), phase at the
    half-maximum rise of the folded population response, less 5 ms (an assumption, module docstring).
    Each block is phased on its own response, so a change of response latency between the blocks
    before and after ultrasound is absorbed into the stimulus times; with 0.5 s windows this moves
    only a few ms of activity."""
    best = None
    for P in np.arange(PERIOD - 0.0002, PERIOD + 0.00021, 0.00001):
        h = fold(t - t0, 0, t1 - t0, 0.01, P)
        z = (h.max() - h.mean()) / (h.std() + 1e-12)
        if best is None or z > best[0]:
            best = (z, P)
    z, P = best
    h = fold(t - t0, 0, t1 - t0, bw, P)
    hs = np.convolve(np.r_[h[-2:], h, h[:2]], np.ones(5) / 5, "valid")
    k = int(np.argmax(hs))
    base = np.median(hs)
    half = base + 0.5 * (hs[k] - base)
    j = k
    while j > k - int(0.1 / bw) and hs[j % len(hs)] > half:
        j -= 1
    onset = ((j + 1) * bw - 0.005) % P
    first = t0 + onset
    times = np.arange(first, t1, P)
    return times, dict(period=P, z=z, onset=onset)


# --- measures --------------------------------------------------------------------------

def elicited(unit: np.ndarray, stims: np.ndarray) -> float:
    """Average elicited spikes per trial: the PSTH divided by the number of trials, less its
    baseline (the mean of the bins in the 0.5 s before), summed over the 0.5 s after. This equals
    (spikes in the 0.5 s after - spikes in the 0.5 s before) / trials, whatever the bin width
    (Methods, paragraph 1; claims file header, Elicited spikes)."""
    if len(stims) == 0:
        return np.nan
    after = np.searchsorted(unit, stims + WIN) - np.searchsorted(unit, stims)
    before = np.searchsorted(unit, stims) - np.searchsorted(unit, stims - WIN)
    return float((after.sum() - before.sum()) / len(stims))


def psth(unit: np.ndarray, stims: np.ndarray, bw: float) -> np.ndarray:
    """Spikes per trial per bin from -0.5 s to +0.5 s around each stimulus."""
    edges = np.arange(-WIN, WIN + bw / 2, bw)
    d = []
    for s in stims:
        lo, hi = np.searchsorted(unit, s - WIN), np.searchsorted(unit, s + WIN)
        d.append(unit[lo:hi] - s)
    d = np.concatenate(d) if d else np.array([])
    return np.histogram(d, edges)[0] / max(len(stims), 1)


def _tiled(train: np.ndarray, t0: float, t1: float, dt: float) -> float:
    """Fraction of [t0, t1) within dt of a spike of the sorted train (all spikes inside the window)."""
    if len(train) == 0:
        return 0.0
    cover = np.minimum(np.diff(train), 2 * dt).sum() + 2 * dt
    cover -= max(0.0, t0 - (train[0] - dt)) + max(0.0, train[-1] + dt - t1)
    return cover / (t1 - t0)


def _prop_near(a: np.ndarray, b: np.ndarray, dt: float) -> float:
    """Fraction of spikes of a within dt of a spike of b."""
    if len(a) == 0 or len(b) == 0:
        return 0.0
    i = np.clip(np.searchsorted(b, a), 1, len(b) - 1)
    d = np.minimum(np.abs(b[i] - a), np.abs(b[i - 1] - a))
    return float(np.mean(d <= dt))


def sttc_matrix(units: list[np.ndarray], t0: float, t1: float, dt: float = DT_STTC) -> np.ndarray:
    """STTC (Cutts & Eglen 2014, equation 1) of every pair of units on [t0, t1); NaN where a unit
    has no spike in the window (the coefficient is undefined)."""
    trains = [u[(u >= t0) & (u < t1)] for u in units]
    T = [_tiled(x, t0, t1, dt) for x in trains]
    n = len(units)
    m = np.full((n, n), np.nan)
    for i in range(n):
        for j in range(i + 1, n):
            a, b = trains[i], trains[j]
            if len(a) == 0 or len(b) == 0:
                continue
            pa, pb = _prop_near(a, b, dt), _prop_near(b, a, dt)
            ta, tb = T[i], T[j]
            m[i, j] = m[j, i] = 0.5 * ((pa - tb) / (1 - pa * tb) + (pb - ta) / (1 - pb * ta))
    return m


def shared_start(rec: dict, siblings: list[dict], run: int = 10) -> tuple[float | None, list]:
    """Start (s) of the part of rec that another file of the same animal also holds: the first
    minute, in the first 10-minute stretch where the mean fraction of rec's spikes that fall
    exactly on a sibling's spike exceeds 0.04 and three times its chance level (the same
    fraction at a lag 1 s away), whose own fraction does. None when no sibling shares spikes
    this way. The 0.04 and the 10 minutes are standard choices of this module."""
    starts, maps = [], []
    for sib in siblings:
        m = shared_region(rec, sib)
        maps.append((sib["identifier"], m))
        f = np.convolve(m["frac"], np.ones(run) / run, "valid")
        c = np.convolve(m["chance"], np.ones(run) / run, "valid")
        ok = np.nonzero((f > 0.04) & (f > 3 * c))[0]
        if len(ok):
            first = [i for i in range(ok[0], ok[0] + run) if m["frac"][i] > 0.04 and m["frac"][i] > 3 * m["chance"][i]]
            starts.append(float(m["edges"][first[0]]))
    return (min(starts) if starts else None), maps


def session_layout(rec: dict, shared: float | None = None, nominal: float = 1800.0, post: float = 3600.0,
                   tol: float = 600.0) -> dict:
    """Ultrasound and sham sessions of one file, and the end of ultrasound in each.

    The file's own (ultrasound) session starts at 0, and its end of ultrasound is the phase join
    nearest to 30 min (Methods: 30 min of stimulation, then ultrasound, then 60 min), within
    +-10 min (a standard choice of this module; the notebook prints every join found). The sham session starts at the join nearest to the start of the part shared with
    the animal's other files (`shared_start`), or, without one, nearest to 60 min after the end
    of ultrasound (the end of the 60 min block); within +-10 min. Its end of ultrasound is the
    join nearest to 30 min after its start. A session without such a join is left without one.
    """
    t = np.sort(np.concatenate(rec["units"]))
    T = float(t.max())
    cps = phase_change_points(t)

    def nearest(target, lo, hi):
        near = [c["t"] for c in cps if abs(c["t"] - target) <= tol and lo < c["t"] < hi]
        return min(near, key=lambda x: abs(x - target)) if near else None

    us_off = nearest(nominal, 0, T)
    sham_start = None
    if us_off is not None:
        target = shared if shared is not None else us_off + post
        sham_start = nearest(target, us_off + 60, T)
    sham_off = nearest(sham_start + nominal, sham_start + 60, T) if sham_start is not None else None
    sessions = {"us": dict(start=0.0, end=sham_start if sham_start is not None else T, offset=us_off)}
    if sham_start is not None:
        sessions["sham"] = dict(start=sham_start, end=T, offset=sham_off)
    return {"T": T, "change_points": cps, "sessions": sessions, "shared_start": shared}


def session_trials(t: np.ndarray, s0: float, s1: float, offset: float, cps: list[dict]) -> dict:
    """Stimulus trains of the block before and the block after the end of ultrasound."""
    later = [c["t"] for c in cps if offset + 60 < c["t"] < s1]
    earlier = [c["t"] for c in cps if s0 < c["t"] < offset - 60]
    pre0 = max([s0] + earlier)
    post1 = min([s1] + later)
    pre, pre_info = stimulus_times(t, pre0, offset)
    post, post_info = stimulus_times(t, offset, post1)
    return dict(pre=pre, post=post, pre_info=pre_info, post_info=post_info, pre_block=(pre0, offset),
                post_block=(offset, post1))


# --- sessions ----------------------------------------------------------------------------

BIN5, BIN10 = 300.0, 600.0     # 5-min (Figure 3C, 4C-E legends) and 10-min (Methods, paragraph 2) time bins
PRE, POST = 1800.0, 3600.0      # 30 min before and 60 min after ultrasound (Methods, Setup and Experimental Design)


def _bins(offset: float, width: float, lo: float, hi: float) -> list[tuple[float, float]]:
    """Time bins of the given width: those of the 30 min before the end of ultrasound, then those
    of the 60 min after; a bin outside the session's block [lo, hi) is None."""
    edges = [(offset - PRE + k * width, offset - PRE + (k + 1) * width) for k in range(int(PRE / width))]
    edges += [(offset + k * width, offset + (k + 1) * width) for k in range(int(POST / width))]
    return [(a, b) if (a >= lo - 1e-6 and b <= hi + 1e-6) else None for a, b in edges]


def analyse_session(rec: dict, layout: dict, kind: str) -> dict | None:
    """Every per-unit and per-pair measure of one session (kind 'us' or 'sham') of one file.

    Returns None when the session's end of ultrasound was not found."""
    s = layout["sessions"].get(kind)
    if s is None or s["offset"] is None:
        return None
    units = rec["units"]
    t = np.sort(np.concatenate(units))
    tr = session_trials(t, s["start"], s["end"], s["offset"], layout["change_points"])
    off = s["offset"]
    pre_all, post_all = tr["pre"], tr["post"]
    before = pre_all[pre_all < off][-TRIALS:]
    after = post_all[post_all >= off][:TRIALS]
    out = dict(file=rec["path"], identifier=rec["identifier"], subject=rec["subject"], kind=kind,
               condition="sham" if kind == "sham" else condition_of(rec["identifier"]),
               start=s["start"], end=s["end"], offset=off, n_units=len(units),
               pre_block=tr["pre_block"], post_block=tr["post_block"],
               pre_info=tr["pre_info"], post_info=tr["post_info"],
               n_before=len(before), n_after=len(after))
    out["el_before"] = np.array([elicited(u, before) for u in units])
    out["el_after"] = np.array([elicited(u, after) for u in units])
    out["el_change"] = out["el_after"] - out["el_before"]
    # 5-min bins of elicited spikes over the session (Figure 3C)
    lo, hi = tr["pre_block"][0], tr["post_block"][1]
    b5 = _bins(off, BIN5, lo, hi)
    stims = np.concatenate([pre_all, post_all])
    el5 = np.full((len(units), len(b5)), np.nan)
    for k, b in enumerate(b5):
        if b is None:
            continue
        st = stims[(stims >= b[0]) & (stims < b[1])]
        if len(st) >= 30:
            el5[:, k] = [elicited(u, st) for u in units]
    out["el5"] = el5
    out["psth_before"] = {bw: np.array([psth(u, before, bw) for u in units]) for bw in (0.005, 0.01, 0.02)}
    # STTC before and after, and in 5- and 10-min bins; the 10-min windows are clipped to the
    # session's two blocks, so a short block gives a shorter window, never one from another block
    out["sttc_before"] = sttc_matrix(units, max(off - BIN10, lo), off)
    out["sttc_after"] = sttc_matrix(units, off, min(off + BIN10, hi))
    for name, width in (("sttc5", BIN5), ("sttc10", BIN10)):
        bins = _bins(off, width, lo, hi)
        out[name] = [None if b is None else sttc_matrix(units, b[0], b[1]) for b in bins]
    return out


def pair_values(sess: dict) -> dict:
    """Upper-triangle pair values of a session: STTC before, after, change, and the binned series."""
    n = sess["n_units"]
    iu = np.triu_indices(n, 1)
    d = dict(i=iu[0], j=iu[1], before=sess["sttc_before"][iu], after=sess["sttc_after"][iu])
    d["change"] = d["after"] - d["before"]
    for name in ("sttc5", "sttc10"):
        d[name] = np.array([np.full(len(iu[0]), np.nan) if m is None else m[iu] for m in sess[name]]).T
    return d


def significant(sess: dict, reading: str, base: str) -> np.ndarray:
    """Sign (+1, -1, 0) of each pair's significant change: |change| > 0.1 and > the reading's SD
    (claims file header, Significant correlation change; S1 per pair, S2 session mean, S3 over pairs;
    base '10' or '5' for the baseline time bins over the 30 min before ultrasound)."""
    p = pair_values(sess)
    series = p["sttc10"] if base == "10" else p["sttc5"]
    nb = int(PRE / (BIN10 if base == "10" else BIN5))
    pre = series[:, :nb]
    if reading == "S1":
        sd = np.nanstd(pre, axis=1, ddof=1)
    elif reading == "S2":
        sd = np.full(len(p["change"]), np.nanstd(np.nanmean(pre, axis=0), ddof=1))
    else:
        sd = np.full(len(p["change"]), np.nanstd(p["before"], ddof=1))
    c = p["change"]
    ok = np.isfinite(c) & (np.abs(c) > 0.1) & (np.abs(c) > sd)
    return np.where(ok, np.sign(c), 0)


def group_tests(groups: dict, pairs: list[tuple[str, str]], family: int) -> tuple[float, list[dict]]:
    """Kruskal-Wallis across the groups, then a rank-sum test (the 'Wilcoxon' test of two
    independent samples) for each pair, Bonferroni-corrected by multiplying by `family`
    (Methods, Statistical Analysis)."""
    from scipy.stats import kruskal, mannwhitneyu
    vals = {k: np.asarray(v)[np.isfinite(v)] for k, v in groups.items()}
    kw = kruskal(*[v for v in vals.values() if len(v)]).pvalue
    rows = []
    for a, b in pairs:
        p = mannwhitneyu(vals[a], vals[b], alternative="two-sided").pvalue
        rows.append(dict(a=a, b=b, mean_a=vals[a].mean(), mean_b=vals[b].mean(), median_a=np.median(vals[a]),
                         median_b=np.median(vals[b]), n_a=len(vals[a]), n_b=len(vals[b]), p=p,
                         p_corr=min(1.0, p * family)))
    return kw, rows
