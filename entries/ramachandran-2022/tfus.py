"""Loading, session layout and correlation measures for dandiset 000173.

Ramachandran, Niu, Yu & He (2022), J. Neural Eng. 19 056002, doi:10.1088/1741-2552/ac889f.

Each NWB file holds one units table with spike times (seconds) and nothing else: no stimulus
or ultrasound times, no electrodes or unit depths, no quality labels. Its `identifier` names the
animal and an SRF followed by "sham" (`BH247_100sham`). The 118 assets are 59 distinct files;
the rest are byte-identical copies under other names. Files are streamed from the archive at the
pinned version; nothing is written to disk.

Layout of a file, as the data show it (the notebook's data check):

- The first part is the ultrasound session named by the SRF. Its peripheral stimulation
  restarts (the stimulus phase jumps) close to 1800 s, and the part lasts about 5400 s, the
  Methods' 30 min of stimulation before and 60 min after ultrasound, without the 5 min of
  ultrasound itself ("stimulation once every five seconds for thirty minutes. Following this,
  ultrasound stimulation was delivered for five minutes. After ultrasound stimulation, pulses of
  peripheral electrical stimulation were delivered for sixty more minutes", Methods, Setup and
  Experimental Design).
- The second part, from the junction on, is the animal's sham session. It is the same recording
  in every file of the animal (population rates correlate after a constant shift), sorted with
  each file's units. `find_junctions` finds it by that match.

Where the parameters come from:

- `US_ONSET_S` = 1800 s after the start of a session: the Methods' 30 min of peripheral
  stimulation before ultrasound. That a session starts at the start of its part of the file,
  and that the 5 min of ultrasound are not in the recording, is an assumption (no times are in
  the files); the notebook checks it against the stimulus phase restarts.
- `WINDOW_S` = 600 s before ultrasound onset and after its offset: Methods, "correlation was
  measured in the 120 trials (ten minutes) before and after ultrasound stimulation".
- `POST_S` = 3600 s: the Methods' "sixty more minutes" after ultrasound.
- `DT_S` = 0.05 s, the STTC tile: Methods, "Δt was chosen to be 50 ms".
- STTC follows equation (1) of the paper and Cutts & Eglen (2014). A pair with no spike from
  one unit in a window has no STTC (NaN); this cannot be avoided and is reported.
- The significant-change threshold (`significant`) is the claims file's header (0.1 and the
  readings S1 to S3 of "the standard deviation of the baseline correlation for the specific
  recording"; Results, Correlation Change, paragraph 1).
- Junction search: 20 s windows of 50 ms population counts, correlation above 0.3 in at least
  80% of the next 30 windows. These are standard choices for finding where two copies of one
  recording start to agree; the shift between the files is exact to 50 ms.
"""

from __future__ import annotations

import re
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations

import h5py
import numpy as np
import remfile
from dandi.dandiapi import DandiAPIClient
from scipy.signal import fftconvolve

DANDISET_ID = "000173"
DANDISET_VERSION = "0.220927.0404"

US_ONSET_S = 1800.0
WINDOW_S = 600.0
POST_S = 3600.0
DT_S = 0.05
SIG_ABS = 0.1
CONDITIONS = ["10", "50", "75", "100", "125", "sham"]

_BIN = 0.05          # population counts for the junction search
_JWIN = 20.0


def asset_table() -> list[dict]:
    """Every asset at the pinned version: path, size, sha256 and streaming URL."""
    with DandiAPIClient() as client:
        ds = client.get_dandiset(DANDISET_ID, DANDISET_VERSION)
        rows = []
        for a in ds.get_assets():
            meta = a.get_raw_metadata()
            rows.append({"path": a.path, "size": a.size,
                         "sha256": meta["digest"]["dandi:sha2-256"],
                         "url": a.get_content_url(follow_redirects=1, strip_query=True)})
    return sorted(rows, key=lambda r: r["path"])


def _read(url: str) -> dict:
    with h5py.File(remfile.File(url), "r") as f:
        st = f["units/spike_times"][:]
        idx = f["units/spike_times_index"][:]
        out = {"identifier": f["identifier"][()].decode(),
               "session_start": f["session_start_time"][()].decode(),
               "subject_id": f["general/subject/subject_id"][()].decode(),
               "units_columns": list(f["units"].attrs["colnames"]),
               "groups": {g: list(f[g].keys()) for g in
                          ["acquisition", "intervals", "processing", "stimulus/presentation",
                           "general/extracellular_ephys", "general/devices"]},
               "units": [np.asarray(u) for u in np.split(st, idx[:-1])]}
    return out


def load_unique(assets: list[dict]) -> dict:
    """Read each distinct file (by sha256) once; key the result by its identifier."""
    first = {}
    for a in assets:
        first.setdefault(a["sha256"], a)
    with ThreadPoolExecutor(8) as ex:
        files = list(ex.map(lambda a: (a, _read(a["url"])), first.values()))
    out = {}
    for a, f in files:
        f["path"] = a["path"]
        f["copies"] = sorted(b["path"] for b in assets if b["sha256"] == a["sha256"])
        out[f["identifier"]] = f
    return dict(sorted(out.items()))


def parse_identifier(ident: str) -> tuple[str, str]:
    """`BH247_100sham` -> ("BH247", "100")."""
    m = re.fullmatch(r"(BH\d+)_(\d+)sham", ident)
    return m.group(1), m.group(2)


def _pop(units, t_end, w=_BIN):
    allsp = np.concatenate(units)
    h, _ = np.histogram(allsp, bins=np.arange(0.0, t_end + w, w))
    return h.astype(float)


def shift_between(units_a, units_b) -> tuple[float, float]:
    """Shift L (s) that best aligns b onto a (time in a = time in b + L), and the peak correlation."""
    t_end = max(np.concatenate(units_a).max(), np.concatenate(units_b).max()) + 1
    ha, hb = _pop(units_a, t_end), _pop(units_b, t_end)
    ha -= ha.mean()
    hb -= hb.mean()
    c = fftconvolve(ha, hb[::-1], "full") / np.sqrt((ha ** 2).sum() * (hb ** 2).sum())
    m = int(c.argmax())
    return (m - (len(hb) - 1)) * _BIN, float(c[m])


def windowed_match(units_a, units_b, lag, step=_JWIN):
    """Correlation of 50 ms population counts in consecutive windows of a, with b shifted by lag."""
    a = np.concatenate(units_a)
    b = np.concatenate(units_b) + lag
    t0s = np.arange(0.0, a.max() - step, step)
    cs = []
    for t0 in t0s:
        bins = np.arange(t0, t0 + step + 1e-9, _BIN)
        hx = np.histogram(a[(a >= t0) & (a < t0 + step)], bins)[0]
        hy = np.histogram(b[(b >= t0) & (b < t0 + step)], bins)[0]
        cs.append(np.corrcoef(hx, hy)[0, 1] if hx.std() > 0 and hy.std() > 0 else 0.0)
    return t0s, np.array(cs)


def find_junctions(files: dict) -> dict:
    """Per animal with two or more files: the shift of each file onto the first, and where the
    shared (sham) part starts in each file."""
    by = defaultdict(list)
    for ident in files:
        by[parse_identifier(ident)[0]].append(ident)
    out = {}
    for animal, ids in sorted(by.items()):
        ids = sorted(ids)
        if len(ids) < 2:
            continue
        ref = ids[0]
        rec = {"reference": ref, "files": {}}
        starts = []
        for other in ids[1:]:
            lag, peak = shift_between(files[ref]["units"], files[other]["units"])
            t0s, cs = windowed_match(files[ref]["units"], files[other]["units"], lag)
            good = cs > 0.3
            j = next((t0s[i] for i in np.where(good)[0] if good[i:i + 30].mean() > 0.8), np.nan)
            last = t0s[np.where(good)[0][-1]] + _JWIN if good.any() else np.nan
            share = float(good[t0s >= j].mean()) if np.isfinite(j) else np.nan
            rec["files"][other] = {"lag": lag, "peak": peak, "junction_in_ref": j,
                                   "shared_end_in_ref": last, "fraction_matched_after": share,
                                   "median_corr_after": float(np.median(cs[t0s >= j])) if np.isfinite(j) else np.nan,
                                   "median_corr_before": float(np.median(cs[t0s < j - 60])) if np.isfinite(j) else np.nan}
            starts.append(j)
        jref = float(np.nanmin(starts))
        rec["junction"] = {ref: jref}
        for other, r in rec["files"].items():
            rec["junction"][other] = jref - r["lag"]
        out[animal] = rec
    return out


# ---------------------------------------------------------------- stimulus phase (data check)

def stim_phase_restart(units, t, half=300.0, step=10.0, search=300.0, period=5.0, bw=0.02):
    """Where, within t +- search, the 5 s stimulus-locked spike pattern changes phase.

    For each split s, compares the histogram of spike times modulo the stimulation period in
    [s - half, s) with that in [s, s + half). Returns the split with the lowest zero-shift
    similarity, that similarity, the best circular shift (s) and the similarity at that shift.
    The period is the Methods' "every 5 seconds"; the drift over 10 min is a few tens of ms.
    """
    allsp = np.concatenate(units)
    nb = int(round(period / bw))
    edges = np.linspace(0, period, nb + 1)

    def h(a, b):
        x = np.histogram(allsp[(allsp >= a) & (allsp < b)] % period, edges)[0].astype(float)
        x -= x.mean()
        return x

    best = None
    for s in np.arange(t - search, t + search + 1e-9, step):
        h1, h2 = h(s - half, s), h(s, s + half)
        n = np.linalg.norm(h1) * np.linalg.norm(h2)
        if n == 0:
            continue
        cc = np.real(np.fft.ifft(np.fft.fft(h2) * np.conj(np.fft.fft(h1)))) / n
        k = int(cc.argmax())
        row = (s, cc[0], (k * bw) if k * bw <= period / 2 else k * bw - period, cc[k])
        if best is None or row[1] < best[1]:
            best = row
    return {"split": best[0], "sim_zero": best[1], "shift": best[2], "sim_best": best[3]}


# ---------------------------------------------------------------- STTC

def _tiled(spikes, t0, t1, dt):
    """Fraction of [t0, t1) within dt of a spike."""
    if len(spikes) == 0:
        return 0.0
    lo = np.clip(spikes - dt, t0, t1)
    hi = np.clip(spikes + dt, t0, t1)
    # merge overlapping intervals (spikes are sorted): a new block starts where an interval
    # does not overlap the running maximum of the earlier ones
    run_hi = np.maximum.accumulate(hi)
    new = np.concatenate([[True], lo[1:] > run_hi[:-1]])
    block_hi = np.maximum.reduceat(hi, np.where(new)[0])
    return float((block_hi - lo[new]).sum()) / (t1 - t0)


def _prop_near(a, b, dt):
    """Fraction of spikes of a within dt of a spike of b."""
    if len(a) == 0 or len(b) == 0:
        return 0.0
    i = np.searchsorted(b, a)
    left = np.abs(a - b[np.clip(i - 1, 0, len(b) - 1)])
    right = np.abs(b[np.clip(i, 0, len(b) - 1)] - a)
    return float((np.minimum(left, right) <= dt).mean())


def sttc_matrix(units, t0, t1, dt=DT_S) -> np.ndarray:
    """STTC of every pair of units on the spikes in [t0, t1); NaN where a unit has no spike."""
    sp = [u[(u >= t0) & (u < t1)] for u in units]
    T = [_tiled(s, t0, t1, dt) for s in sp]
    n = len(sp)
    m = np.full((n, n), np.nan)
    for i, j in combinations(range(n), 2):
        if len(sp[i]) == 0 or len(sp[j]) == 0:
            continue
        pa, pb = _prop_near(sp[i], sp[j], dt), _prop_near(sp[j], sp[i], dt)
        ta, tb = T[i], T[j]
        m[i, j] = m[j, i] = 0.5 * ((pa - tb) / (1 - pa * tb) + (pb - ta) / (1 - pb * ta))
    return m


def session_sttc(units, start, end, us, bin_s):
    """STTC matrices in consecutive bins of bin_s seconds before ultrasound (from `start` to
    `us`) and after it (from `us` to `end`), and in the before and after windows."""
    pre = np.arange(us - bin_s, start - 1e-9, -bin_s)[::-1]
    post = np.arange(us, end - bin_s + 1e-9, bin_s)
    return {"pre_starts": pre, "post_starts": post,
            "pre": np.array([sttc_matrix(units, a, a + bin_s) for a in pre]),
            "post": np.array([sttc_matrix(units, a, a + bin_s) for a in post])}


def significant(change, baseline_bins, before, reading):
    """Significant changes (claims file header). `baseline_bins`: STTC matrices of the baseline
    time bins; `before`: STTC matrix of the before window. Returns a boolean matrix."""
    iu = np.triu_indices(change.shape[0], 1)
    if reading == "S1":
        sd = np.nanstd(baseline_bins, axis=0, ddof=1)
    elif reading == "S2":
        sd = np.nanstd([np.nanmean(b[iu]) for b in baseline_bins], ddof=1)
    elif reading == "S3":
        sd = np.nanstd(before[iu], ddof=1)
    else:
        raise ValueError(reading)
    a = np.abs(change)
    return (a > SIG_ABS) & (a > sd)


# ---------------------------------------------------------------- sessions

def us_onset(units, nominal, use_restart=True):
    """Ultrasound onset: the stimulus phase restart within 300 s of `nominal` when it is clear
    (zero-shift similarity below 0.3 and best-shift similarity above 0.4, standard choices),
    else `nominal` (1800 s after the session start, the Methods' 30 min). Returns (time, source)."""
    if not use_restart:
        return nominal, "protocol"
    r = stim_phase_restart(units, nominal)
    if r["sim_zero"] < 0.3 and r["sim_best"] > 0.4:
        return float(r["split"]), "restart"
    return nominal, "protocol"


def build_sessions(files: dict, junctions: dict, use_restart=True, sham_copy=0) -> list[dict]:
    """One record per ultrasound session (the first part of each file) and one per sham session
    (the shared part, taken from the animal's file number `sham_copy` in sorted order).

    Animals with one file have no partner to locate the sham, so their sham is not used and their
    ultrasound session is taken to end at 5400 s (30 + 60 min of the Methods)."""
    out = []
    for ident, f in files.items():
        animal, srf = parse_identifier(ident)
        j = junctions[animal]["junction"][ident] if animal in junctions else np.nan
        end_part = j if np.isfinite(j) else US_ONSET_S + POST_S
        t_us, src = us_onset(f["units"], US_ONSET_S, use_restart)
        out.append({"animal": animal, "condition": srf, "file": ident, "units": f["units"],
                    "start": 0.0, "us": t_us, "us_source": src,
                    "end": min(end_part, t_us + POST_S)})
    for animal, rec in junctions.items():
        ident = sorted(rec["junction"])[sham_copy] if sham_copy < len(rec["junction"]) else None
        if ident is None:
            continue
        units = files[ident]["units"]
        j = rec["junction"][ident]
        t_end = max(u.max() for u in units if len(u))
        t_us, src = us_onset(units, j + US_ONSET_S, use_restart)
        out.append({"animal": animal, "condition": "sham", "file": ident, "units": units,
                    "start": j, "us": t_us, "us_source": src, "end": min(t_end, t_us + POST_S)})
    return out


def analyse_session(s: dict) -> dict:
    """STTC before and after ultrasound (10 min each) and in 5 and 10 min bins over the 30 min
    before and the (up to) 60 min after ultrasound."""
    start = max(s["start"], s["us"] - US_ONSET_S)
    r = {"bins5": session_sttc(s["units"], start, s["end"], s["us"], 300.0),
         "bins10": session_sttc(s["units"], start, s["end"], s["us"], 600.0)}
    r["before"] = sttc_matrix(s["units"], s["us"] - WINDOW_S, s["us"])
    r["after"] = sttc_matrix(s["units"], s["us"], s["us"] + WINDOW_S)
    r["change"] = r["after"] - r["before"]
    return r


def pair_values(m: np.ndarray) -> np.ndarray:
    """Upper-triangle values of a pair matrix, NaN pairs dropped."""
    v = m[np.triu_indices(m.shape[0], 1)]
    return v[np.isfinite(v)]
