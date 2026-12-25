"""Loading and measures for dandiset 002052: nucleus reuniens recordings during fear conditioning.

Tuna, Totty, Badarnee, Mourao, Peters, Milad & Maren (2025), Communications Biology 8, 1142,
doi:10.1038/s42003-025-08580-0.

Files are streamed from the archive at the pinned version; nothing is written to disk. One file is
one rat and session. Photometry rats (SP1 to SP6, FP-MT3, FP-MT7, FP-MT8) have a 470 nm and an
isosbestic trace, CS intervals, and freezing bouts scored for the context sessions. Electrophysiology
rats have sorted units, tone and shock markers, and in most files a 1 kHz continuous recording.

Where the parameters come from. Names in brackets are those of the common methods at the head of
claims/tuna-2025.yaml, which cites the paper, its code (github.com/marenlab/
Aversive-Coding-in-the-Reuniens at 87cc6d2) and pMAT (github.com/djamesbarker/pMAT at 320c349).

- [FRZ] threshold 5 percent, minimum 1 s, 5 samples per s: Behavior_MedPc_.m. Freezing in an epoch is
  computed from the bouts found inside that epoch, as that script does.
- ASSUMPTION, load cell. The Methods say that freezing came from "load-cell displacement in the chamber
  floors that was directly recorded by the electrophysiological recording software". No channel is
  labelled as the load cell. It is taken to be channel FP64, the one continuous channel beyond the 16 or
  32 of the array: it does not follow the neural channels, it clips at the same values in every rat, and
  it jumps at the shock (notebook, data check). The script's signal is in percent; the clipping range is
  taken as 100 percent (LOADCELL_FULL_SCALE, half the distance between the two clipping values). The channel rests
  within 1.8 percent of zero (notebook, finding-load-cell-channel); "loadcell_centered" subtracts that level.
- ASSUMPTION, sampling. The 5 Hz signal is the absolute value of one sample every 200 ms; the mean of the
  absolute value over each 200 ms is kept as a variant ("mean").
- Shock onset. In the RErec files `shock_onset_selected` follows the tone by 11.1 s, and EVT02 falls 1.0 s
  before it. The load cell and the units respond at EVT02, so EVT02 is the shock onset there (notebook,
  finding-shock-marker).
- Tone onset at extinction retrieval. In the eight 2024 RErec files the tone marker coincides with EVT04,
  which marks the tone's end in the other files that have it, and the units respond 10 s before it. The
  onset is put 10 s before the marker there (notebook, finding-retrieval-tone-marker).
- Habituation of the RErec rats has four tone markers. The first tone is put 40.11 s (their interval)
  before the first marker, as the files' own notes do for cued extinction. ASSUMPTION.
- ASSUMPTION, context sessions of the photometry rats. The time freezing is taken over the first 20 min of
  the recording, the session's length in the Methods; the recordings last 20 to 34 min.
- ASSUMPTION, the US of the photometry rats. It has no marker, and the Methods give its length (1 s) and not its
  onset. It is taken at CS offset, close to where it falls in the electrophysiology rats (10.0 to 10.1 s after CS
  onset) and where the calcium signal jumps; us_shift moves it (notebook, fig2k-us-evoked).
- ASSUMPTIONS where the paper is open; the notebook shows the other readings. Photometry responses: maximum in
  the 2 s after the event, z-scored to the 2 s before it. Units: z on the trial-averaged histogram, against the 5 s
  before each CS. The Methods sentence has the other order (firing "was normalized with z-scores to the baseline
  (CS-free) period and averaged across CS trials"); averaging first was chosen because only it gives numbers of
  responsive units near the paper's, which is a calibration to the result. Freezing termination and CS offset: each window's own first second as baseline. Peak firing:
  maximum outside freezing, minimum inside. Smoothing before the third derivative: sigma 3 samples at 20 Hz.
- [DFF], [PFT], [PCS], [UCS], [UFT], [PEAK], [CLU], [STAT], [COL]: as the claims file gives them, with
  every reading it names as an option of the function.
"""

from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache

import h5py
import numpy as np
import pandas as pd
import remfile
from dandi.dandiapi import DandiAPIClient
from scipy import stats
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import minimize_scalar
from scipy.spatial.distance import pdist

DANDISET_ID = "002052"
DANDISET_VERSION = "0.261116.2107"

LOADCELL_CHANNEL = "FP64"
LOADCELL_CLIP = (-11720.0, 13240.0)          # raw int16 values where the channel clips
LOADCELL_FULL_SCALE = (LOADCELL_CLIP[1] - LOADCELL_CLIP[0]) / 2
FREEZE_THRESHOLD, FREEZE_MIN_S, FREEZE_HZ = 5.0, 1.0, 5      # Behavior_MedPc_.m
CS_S = 10.0
BIN = 0.05                                    # Methods, Data analysis
Z_CRIT, EVOKED_S = 3.0, 0.25                  # Methods, Data analysis
CONTEXT = ("contextextinction", "contextextinctionretrieval")


# ---------------------------------------------------------------- loading

@lru_cache
def asset_urls() -> dict[tuple[str, str], str]:
    """(subject, session) -> streaming URL, at the pinned version."""
    out = {}
    with DandiAPIClient() as client:
        for a in client.get_dandiset(DANDISET_ID, DANDISET_VERSION).get_assets():
            stem = a.path.split("/")[-1].removesuffix(".nwb").removesuffix("_ecephys")
            subject, session = stem.removeprefix("sub-").split("_ses-")
            out[subject, session] = a.get_content_url(follow_redirects=1, strip_query=True)
    return dict(sorted(out.items()))


def open_file(subject, session) -> h5py.File:
    """One file of the dandiset, streamed."""
    return h5py.File(remfile.File(asset_urls()[subject, session]), "r")


def _s(x):
    return x.decode() if isinstance(x, bytes) else str(x)


def load_session(key, url) -> dict:
    subject, session = key
    f = h5py.File(remfile.File(url), "r")
    acq = f["acquisition"]
    d = dict(subject=subject, session=session, sex=_s(f["general/subject/sex"][()]),
             species=_s(f["general/subject/species"][()]),
             start=_s(f["session_start_time"][()]), kind="photometry" if "photometry_470nm" in acq else "ephys",
             source=_s(f["scratch/source_pl2_filename"][()]) if "scratch/source_pl2_filename" in f else "",
             sorting=_s(f["scratch/sorting_status"][()]) if "scratch/sorting_status" in f else "")
    if d["kind"] == "photometry":
        iso = "photometry_410nm" if "photometry_410nm" in acq else "photometry_415nm"
        n = min(len(acq["photometry_470nm/data"]), len(acq[iso]["data"]))
        d.update(iso_name=iso[-5:], t=acq["photometry_470nm/timestamps"][:n], t_iso=acq[iso]["timestamps"][:n],
                 g=acq["photometry_470nm/data"][:n], iso=acq[iso]["data"][:n], events={}, cs=np.empty((0, 2)))
        for k in acq:
            if k.startswith("behavior_event"):
                label = _s(acq[k].attrs["description"]).split("label:")[1].split(".")[0].strip()
                d["events"][label] = acq[k]["timestamps"][()]
        if "intervals/session_events" in f:
            g = f["intervals/session_events"]
            lab = np.array([_s(x) for x in g["event_label"][()]])
            t0, t1 = g["start_time"][()], g["stop_time"][()]
            d["cs"] = np.c_[t0, t1][lab == "CS"]
            for k in set(lab) - {"BL", "CS", "ITI"}:
                d["events"][k] = t0[lab == k]
        d["bouts"], d["n_unpaired"] = scored_bouts(d["events"])
        return d

    ev = {k: acq[k]["timestamps"][()] for k in acq if k.startswith("EVT") or k.endswith("_selected")}
    d["markers"] = ev
    tones = ev.get("tone_onset_selected", ev.get("EVT05"))
    d["first_tone_added"] = session == "habituation" and len(tones) == 4
    if d["first_tone_added"]:
        tones = np.r_[tones[0] - np.median(np.diff(tones)), tones]
    d["tones"] = d["tone_marker"] = tones
    d["tone_marker_at_offset"] = (session == "retrieval" and "EVT04" in ev and len(ev["EVT04"]) == len(tones)
                                  and bool(np.all(np.abs(ev["EVT04"] - tones) < 0.1)))
    if d["tone_marker_at_offset"]:
        d["tones"] = tones - CS_S
    if "shock_onset_selected" in ev:
        d["shock_marker"] = ev["shock_onset_selected"]
        late = np.median(d["shock_marker"] - tones) > 10.6
        d["shock"] = ev["EVT02"] if late else d["shock_marker"]
    if "units" in f:
        st, ix = f["units/spike_times"][()], f["units/spike_times_index"][()].astype(int)
        d["units"] = [np.asarray(x) for x in np.split(st, ix[:-1])]
        d["unit_label"] = [_s(x) for x in f["units/sorter_label"][()]]
    else:
        d["units"], d["unit_label"] = None, []
    # Continuous 1 kHz recording: `acquisition`, or the LFP of the files that hold 40 kHz data.
    es = None
    if "processing/ecephys/LFP/ElectricalSeries" in f:
        es = f["processing/ecephys/LFP/ElectricalSeries"]
    elif "ElectricalSeries" in acq:
        es = acq["ElectricalSeries"]
    d["loadcell"] = None
    if es is not None:
        names = f["general/extracellular_ephys/electrodes/channel_name"][()][es["electrodes"][()]]
        names = [_s(x) for x in names]
        d["n_channels"], d["conversion"] = len(names), float(es["data"].attrs["conversion"])
        d["t0"], fs = float(es["starting_time"][()]), float(es["starting_time"].attrs["rate"])
        d["duration"] = es["data"].shape[0] / fs
        assert fs == 1000
        if LOADCELL_CHANNEL in names:
            c, data = names.index(LOADCELL_CHANNEL), es["data"]
            step, x, r = data.chunks[0], [], []
            for a in range(0, data.shape[0], step):
                block = data[a:a + step]
                x.append(block[:, c])
                if a == 0:                      # correlation with the neural channels, first minutes
                    cc = np.corrcoef(block[:, :].T.astype(float))
                    r = np.delete(cc[c], c)
                    others = np.delete(np.delete(cc, c, 0), c, 1)
                    d["lc_r"] = float(np.nanmedian(np.abs(r)))
                    d["neural_r"] = float(np.nanmedian(np.abs(others[np.triu_indices(len(others), 1)])))
            x = np.concatenate(x)
            d["lc_range"] = (int(x.min()), int(x.max()))
            w = x[:len(x) // 1000 * 1000].reshape(-1, 1000).astype(float)      # resting level: median raw value of the
            sd = w.std(1)                                                      # stillest tenth of the 1 s windows
            d["lc_rest"] = float(np.median(w[sd <= np.quantile(sd, 0.1)]))
            a = np.abs(x.astype(float)) / LOADCELL_FULL_SCALE * 100
            n = len(a) // 200
            d["loadcell"] = a[:n * 200:200].astype("f4")
            d["loadcell_centered"] = (np.abs(x[:n * 200:200] - d["lc_rest"]) / LOADCELL_FULL_SCALE * 100).astype("f4")
            d["loadcell_mean"] = a[:n * 200].reshape(n, 200).mean(1).astype("f4")
            d["loadcell_50ms"] = a[:n * 200].reshape(-1, 50).mean(1).astype("f4")
    return d


def _load(args):
    for attempt in range(3):
        try:
            return load_session(*args)
        except OSError:
            if attempt == 2:
                raise


def load_all(keys=None, workers=8) -> dict:
    urls = asset_urls()
    items = [(k, u) for k, u in urls.items() if keys is None or k in keys]
    with ProcessPoolExecutor(workers) as ex:
        return {(d["subject"], d["session"]): d for d in ex.map(_load, items)}


# ---------------------------------------------------------------- freezing

def scored_bouts(events) -> tuple[np.ndarray, int]:
    """Bouts scored in a photometry file: each start with the first stop before the next start.

    Labels are Freezing/End (context sessions) and Frz_start/Frz_stop and Freeze_start/Freeze_stop
    (habituation of FP-MT3, FP-MT7 and FP-MT8), pooled and merged where they overlap. SP1's
    habituation has Freeze_start alone and gives no bout."""
    out, unpaired = [], 0
    for a, b in (("Freezing", "End"), ("Frz_start", "Frz_stop"), ("Freeze_start", "Freeze_stop")):
        if a not in events:
            continue
        start, stop = np.sort(events[a]), np.sort(events.get(b, np.array([])))
        for i, s in enumerate(start):
            nxt = start[i + 1] if i + 1 < len(start) else np.inf
            e = stop[(stop > s) & (stop <= nxt)]
            if len(e):
                out.append((s, e[0]))
            else:
                unpaired += 1
    merged = []
    for s, e in sorted(out):
        if merged and s <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    return np.array(merged).reshape(-1, 2), unpaired


def runs(signal, threshold=FREEZE_THRESHOLD):
    """Start and end sample of each run at or below threshold lasting FREEZE_MIN_S (ZeroOnesCount.m)."""
    edge = np.diff(np.r_[0, (np.asarray(signal) <= threshold).astype(int), 0])
    s, e = np.where(edge == 1)[0], np.where(edge == -1)[0]
    keep = e - s >= FREEZE_MIN_S * FREEZE_HZ
    return s[keep], e[keep]


def lc_bouts(d, threshold=FREEZE_THRESHOLD, signal="loadcell") -> np.ndarray:
    """Freezing bouts of an electrophysiology session (s, on the clock of the spikes)."""
    s, e = runs(d[signal], threshold)
    return np.c_[s, e] / FREEZE_HZ + d["t0"]


def shift_bouts(bouts, start, duration, rng) -> np.ndarray:
    """The bouts moved together by one random time of at least 30 s, wrapped around the recording (a chance control)."""
    on = (bouts[:, 0] - start + rng.uniform(30, duration - 30)) % duration + start
    return np.c_[on, on + np.diff(bouts, axis=1)[:, 0]]


def lc_freezing(d, t0, t1, threshold=FREEZE_THRESHOLD, signal="loadcell") -> float:
    """Percent of an epoch spent in the bouts found inside it (Behavior_MedPc_.m)."""
    a, b = (int(round((x - d["t0"]) * FREEZE_HZ)) for x in (t0, t1))
    x = d[signal][max(a, 0):b]
    s, e = runs(x, threshold)
    return 100 * (e - s).sum() / len(x)


def freezing_by_trial(d, whole_trial=False, **kw) -> np.ndarray:
    """BL (180 s before the first tone) and each trial: the 10 s CS, or the CS and the interval."""
    t = d["tones"]
    iti = np.median(np.diff(t))
    end = d["t0"] + len(d["loadcell"]) / FREEZE_HZ
    return np.array([lc_freezing(d, max(t[0] - 180, d["t0"]), t[0], **kw)]
                    + [lc_freezing(d, x, min(x + (iti if whole_trial else CS_S), end), **kw) for x in t])


def bout_percent(bouts, a, b) -> float:
    """Percent of the time from a to b inside the scored bouts."""
    return 100 * np.clip(np.minimum(bouts[:, 1], b) - np.maximum(bouts[:, 0], a), 0, None).sum() / (b - a)


def context_blocks(d, **kw) -> np.ndarray:
    """Five 4-minute blocks of a context session."""
    return np.array([lc_freezing(d, d["t0"] + i * 240, d["t0"] + (i + 1) * 240, **kw) for i in range(5)])


# ---------------------------------------------------------------- photometry

def pmat_events(times, window):
    """pMAT's removal of events closer together than the window (TrialPETHDeltaF.m)."""
    times, keep = np.asarray(times), []
    if not len(times):
        return times
    cur = times[0]
    for x in times[1:]:
        if x - cur > window:
            keep.append(cur)
            cur = x
    keep.append(times[-1])
    return np.array(keep)


def dff(g, iso):
    """(470 - fit) / fit, first point zero. pMAT's lowess (span 0.002) spans one sample here: no effect."""
    b = np.polyfit(iso, g, 1)
    fit = np.polyval(b, iso)
    y = (g - fit) / fit
    return y - y[0], (g - fit) - (g - fit)[0]


def session_dff(d):
    """DeltaF.m: one fit over the session after lowess of span 0.002 (tricube-weighted local line)."""
    half = max(int(np.ceil(0.002 * len(d["g"]))) // 2, 1)
    w = (1 - np.abs(np.arange(-half, half + 1) / (half + 1)) ** 3) ** 3
    sm = lambda y: np.convolve(np.pad(y, half, mode="edge"), w / w.sum(), "valid")
    g, iso = sm(d["g"]), sm(d["iso"])
    fit = np.polyval(np.polyfit(iso, g, 1), iso)
    return (g - fit) / fit


def photo_windows(d, times, pre, post, session_fit=False, raw=False):
    """dF/F around each event (events x samples), and the time axis. Events too near an end are dropped."""
    fs = 1 / np.median(np.diff(d["t"]))
    a, b, out = int(round(pre * fs)), int(round(post * fs)), []
    whole = session_dff(d) if session_fit else None
    for x in times:
        i = int(np.argmin(np.abs(d["t"] - x)))
        if i - a < 0 or i + b >= len(d["t"]) or abs(d["t"][i] - x) > 0.1:
            continue
        sl = slice(i - a, i + b + 1)
        out.append(whole[sl] if session_fit else dff(d["g"][sl], d["iso"][sl])[1 if raw else 0])
    return np.array(out).reshape(-1, a + b + 1), np.arange(-a, b + 1) / fs


def z_half(trace):
    """z by the first half of the window (Fiber_photometry_zscore.m)."""
    h = len(trace) // 2
    return (trace - trace[:h].mean()) / trace[:h].std(ddof=1)


def transition(d, which, min_bout=0.0, session_fit=False, drop_close=True, keep=None):
    """[PFT] z-scored mean trace around freezing "start" or "stop", its mean over 0 to 2 s, and n events."""
    b = d["bouts"]
    b = b[(b[:, 1] - b[:, 0]) >= min_bout]
    t = b[:, 0 if which == "start" else 1]
    if keep is not None:
        t = t[keep(t)]
    if drop_close:
        t = pmat_events(t, 4.0)
    w, tt = photo_windows(d, t, 2, 2, session_fit)
    if not len(w):
        return None, np.nan, 0
    z = z_half(w.mean(0))
    return z, z[len(z) // 2:].mean(), len(w)


def cs_response(d, trials, event="onset", baseline="a", measure="max", by_trial=False, session_fit=False, us_shift=0.0):
    """[PCS] response at CS "onset", "offset" or "us" (taken at CS offset, moved by us_shift s) over the given trials.

    baseline "a": the 2 s before the event; "b": the 5 s before CS onset; "c": pMAT's z (470 - fit,
    median and mean absolute deviation of the 5 s before CS onset). measure: "max" or "mean" of 0 to 2 s."""
    cs = d["cs"][trials] + [0, us_shift if event == "us" else 0.0]
    if baseline == "a":
        w, tt = photo_windows(d, cs[:, 0] if event == "onset" else cs[:, 1], 2, 2, session_fit)
        base, post = slice(0, len(tt) // 2), slice(len(tt) // 2, None)
    else:
        w, tt = photo_windows(d, cs[:, 0], 5, 15, session_fit, raw=baseline == "c")
        at = 0 if event == "onset" else CS_S + (us_shift if event == "us" else 0.0)
        base, post = tt < -1e-9, (tt >= at - 1e-9) & (tt <= at + 2 + 1e-9)
    assert len(w) == len(cs), (d["subject"], d["session"], len(w), len(cs))

    def z(y):
        if baseline == "c":
            m = np.median(y[base])
            return (y - m) / np.mean(np.abs(y[base] - y[base].mean()))
        return (y - y[base].mean()) / y[base].std(ddof=1)
    f = np.max if measure == "max" else np.mean
    if by_trial:
        return np.array([f(z(y)[post]) for y in w])
    if baseline == "c":
        return f(np.mean([z(y) for y in w], 0)[post])
    return f(z(w.mean(0))[post])


def slope_times(z, sigma, fs=20.0):
    """Around freezing termination (z from -2 to 2 s): the lead of activation, the time of the largest
    slope and its height. Lead: time before 0 of the largest third derivative in the second before 0, so it is
    positive for any trace, and has to be compared with shift_bouts.
    sigma: Gaussian smoothing in samples (0 for none)."""
    y = gaussian_filter1d(z, sigma) if sigma else z
    t = (np.arange(len(z)) - len(z) // 2) / fs
    d1 = np.gradient(y) * fs
    d3 = np.gradient(np.gradient(d1)) * fs ** 2
    before, near = (t >= -1) & (t < 0), (t >= -1) & (t <= 1)
    return -t[before][np.argmax(d3[before])], t[near][np.argmax(d1[near])], d1[near].max()


# ---------------------------------------------------------------- units

def counts(spikes, t0s, a, b, width):
    """Spike counts, events x bins, from a to b s around each time."""
    n = int(round((b - a) / width))
    edges = np.asarray(t0s)[:, None] + a + np.arange(n + 1) * width
    return np.diff(np.searchsorted(spikes, edges), axis=1)


def cs_free_counts(d, spikes, width, reading):
    """Counts in the baseline bins of readings (b) 180 s before the first CS and (c) all CS-free time."""
    t = d["tones"]
    start = d.get("t0", max(t[0] - 180, 0.0))
    if reading == "b":
        lo, hi = max(t[0] - 180, start), t[0]
        return counts(spikes, [lo], 0, np.floor((hi - lo) / width) * width, width)[0]
    end = max(d["t0"] + d["duration"], 0) if "duration" in d else max(x[-1] for x in d["units"] if len(x))
    e = np.arange(start, end, width)
    c, mid = np.diff(np.searchsorted(spikes, e)), e[:-1] + width / 2
    free = np.ones(len(mid), bool)
    for x in t:
        free &= ~((mid > x) & (mid < x + CS_S))
    for x in d.get("shock", []):
        free &= ~((mid > x) & (mid < x + 1))
    return c[free]


def cs_free_histogram(d, spikes, trials, width, sham=0.0):
    """Counts of the CS-free bins of the peri-CS histogram, averaged over trials: baseline (c) with order (ii).

    The bins run from the end of the previous CS (and shock) to the CS, over the session's shortest interval, so
    that every trial has them."""
    gap = np.diff(d["tones"]).min() - CS_S - (1.2 if "shock" in d else 0)
    n = int((gap + min(sham, 0)) / width)
    return counts(spikes, d["tones"][trials] + sham, -n * width, 0, width).mean(0)


UNIT_READINGS = {"a-i": "5 s before each CS, z per trial then mean", "a-ii": "5 s before each CS, mean then z",
                 "b": "180 s before the first CS", "c-i": "all CS-free time, z per trial then mean",
                 "c-ii": "all CS-free time, mean then z"}


def unit_z(d, spikes, trials, event="onset", reading="a-ii", width=BIN, a=0.0, b=EVOKED_S, sham=0.0):
    """[UCS] z-scored firing, averaged over trials, in bins from a to b s after the event.

    `sham` moves the events and the 5 s baseline by that many seconds, for a rate of false responses.
    With baseline (b), and with (c) in order (i), one mean and SD of single bins serve every trial. Baseline (b) is one
    stretch of time and has no trial average. For (c) the trial average of the CS-free bins has a smaller SD than single
    bins, so order (ii) is a reading of its own ("c-ii", cs_free_histogram)."""
    tones = d["tones"][trials] + sham
    ref = {"onset": tones, "offset": tones + CS_S, "us": d["shock"][trials] if "shock" in d else None,
           "us_marker": d["shock_marker"][trials] if "shock_marker" in d else None}[event]
    y = counts(spikes, ref, a, b, width).astype(float)
    if reading in ("b", "c-i", "c-ii"):
        base = (cs_free_histogram(d, spikes, trials, width, sham) if reading == "c-ii"
                else cs_free_counts(d, spikes, width, reading[0]))
        m, s = base.mean(), base.std()
        return (y.mean(0) - m) / s if s > 0 else np.full(y.shape[1], np.nan)
    base = counts(spikes, tones, -5, 0, width).astype(float)
    if reading == "a-ii":
        m, s = base.mean(0).mean(), base.mean(0).std()
        return (y.mean(0) - m) / s if s > 0 else np.full(y.shape[1], np.nan)
    m, s = base.mean(1, keepdims=True), base.std(1, keepdims=True)
    ok = s[:, 0] > 0                                   # a trial with a silent baseline has no z
    return ((y[ok] - m[ok]) / s[ok]).mean(0) if ok.any() else np.full(y.shape[1], np.nan)


def is_responsive(z) -> bool:
    return bool(np.any(np.nan_to_num(z, nan=-np.inf) >= Z_CRIT))


def transition_rates(d, spikes, bouts):
    """[UFT] mean rate (Hz), 40 bins of 50 ms from -1 to 1 s around freezing initiation and termination."""
    lo, hi = d["t0"], d["t0"] + d["duration"]
    out = []
    for c in (0, 1):
        t = bouts[:, c]
        t = t[(t - 1 >= lo) & (t + 1 <= hi)]
        out.append(counts(spikes, t, -1, 1, BIN).mean(0) / BIN)
    return out


def normalize_pair(first, second, second_baseline="own", smooth=True):
    """log(1 + x), z by the first second of the first window, Gaussian smoothing with sigma 3 bins.

    second_baseline: "first" uses the first window's baseline for both (Methods); "own" each window's own
    first second (notebook). Returns None when a baseline has zero SD (dropped, notebook)."""
    x, y = np.log1p(first), np.log1p(second)
    h = len(x) // 2
    bx, by = x[:h], (x[:h] if second_baseline == "first" else y[:h])
    if bx.std() == 0 or by.std() == 0:
        return None
    x, y = (x - bx.mean()) / bx.std(), (y - by.mean()) / by.std()
    return (gaussian_filter1d(x, 3), gaussian_filter1d(y, 3)) if smooth else (x, y)


def cluster(pairs, whole=False, cut=0.30):
    """[CLU] Ward clusters of the joined windows; 0 marks units in clusters of fewer than three."""
    m = np.array([np.r_[a, b] for a, b in pairs])
    c = m.shape[1]
    z = linkage(pdist(m if whole else m[:, c // 2 - c // 4:c // 2 + c // 4]), "ward")
    lab = fcluster(z, cut * z[:, 2].max(), "distance")
    for k in np.unique(lab):
        if (lab == k).sum() < 3:
            lab[lab == k] = 0
    return lab


def epochs(pair, reading, rises=False):
    """[PEAK] non-freezing and freezing value at initiation, then freezing and non-freezing at termination.

    reading "a": maximum in non-freezing, minimum in freezing (reversed when `rises`); "b": the value of
    largest magnitude; "c": the maximum; "mean": the mean."""
    x, y = pair
    h = len(x) // 2
    parts = [(x[:h], False), (x[h:], True), (y[:h], True), (y[h:], False)]
    f = {"b": lambda v, fr: v[np.argmax(np.abs(v))], "c": lambda v, fr: v.max(), "mean": lambda v, fr: v.mean(),
         "a": lambda v, fr: v.min() if fr != rises else v.max()}[reading]
    return np.array([f(v, fr) for v, fr in parts])


# ---------------------------------------------------------------- statistics

def rm_anova(y, group=None) -> pd.DataFrame:
    """Repeated-measures ANOVA on subjects x levels, with an optional two-level between factor (type III).

    Gives uncorrected and Geisser-Greenhouse corrected p. Subjects with a missing value are dropped."""
    y = np.asarray(y, float)
    ok = ~np.isnan(y).any(1)
    y = y[ok]
    n, k = y.shape
    X = np.ones((n, 1))
    if group is not None:
        g = np.asarray(group)[ok]
        X = np.c_[X, np.where(g == sorted(set(g))[0], 1.0, -1.0)]
    C = np.linalg.qr(np.c_[np.ones(k), np.eye(k)[:, 1:]])[0]
    xtx = np.linalg.inv(X.T @ X)
    dfe = n - X.shape[1]
    rows = []

    def terms(Y, names, within):
        B = xtx @ X.T @ Y
        R = Y - X @ B
        E = R.T @ R
        q = Y.shape[1]
        eps = np.trace(E) ** 2 / (q * np.sum(E * E)) if within else 1.0
        for i, name in enumerate(names):
            F = (np.sum(B[i] ** 2) / xtx[i, i] / q) / (np.trace(E) / (dfe * q))
            rows.append(dict(effect=name, F=F, df1=q, df2=dfe * q, p=stats.f.sf(F, q, dfe * q), eps=eps,
                             p_gg=stats.f.sf(F, q * eps, dfe * q * eps)))
    terms(y @ C[:, 1:], ["within"] + (["interaction"] if group is not None else []), True)
    if group is not None:
        yb = (y @ C[:, :1])
        B = xtx @ X.T @ yb
        R = yb - X @ B
        F = float(B[1, 0] ** 2 / xtx[1, 1] / ((R ** 2).sum() / dfe))
        rows.append(dict(effect="between", F=F, df1=1, df2=dfe, p=stats.f.sf(F, 1, dfe), eps=1.0,
                         p_gg=stats.f.sf(F, 1, dfe)))
    return pd.DataFrame(rows).set_index("effect")


def tukey_rm(y, pairs=None, pooled=False) -> dict:
    """Tukey's test after a repeated-measures ANOVA: {(i, j): (mean difference i - j, p)}.

    Each comparison uses the SD of its own differences (what Prism does with the Geisser-Greenhouse
    correction), or the pooled error of the ANOVA when `pooled`."""
    y = np.asarray(y, float)
    y = y[~np.isnan(y).any(1)]
    n, k = y.shape
    r = y - y.mean(1, keepdims=True) - y.mean(0) + y.mean()
    mse, out = (r ** 2).sum() / ((n - 1) * (k - 1)), {}
    for i, j in pairs or [(i, j) for i in range(k) for j in range(i + 1, k)]:
        diff = y[:, i] - y[:, j]
        se, df = (np.sqrt(mse / n), (n - 1) * (k - 1)) if pooled else (diff.std(ddof=1) / np.sqrt(2 * n), n - 1)
        out[i, j] = (diff.mean(), float(stats.studentized_range.sf(abs(diff.mean()) / se, k, df)))
    return out


def mixed_model(table) -> tuple[float, float, dict]:
    """Session fixed, rat random, for a rats x sessions table with missing values (REML).

    The covariance of a rat's values is s2 (I + ratio J); the ratio is found by bounded search over the
    profile REML likelihood, and 0 is allowed. Returns F and p of the session effect and Tukey post-hocs
    {(a, b): (difference a - b, p)}, with values - rats - (sessions - 1) error degrees of freedom."""
    names, k = list(table.columns), table.shape[1]
    rats = [(np.eye(k)[~np.isnan(r)], r[~np.isnan(r)]) for r in table.values.astype(float) if (~np.isnan(r)).any()]
    n = sum(len(y) for _, y in rats)

    def solve(ratio):
        A, c, q, logdet = np.zeros((k, k)), np.zeros(k), 0.0, 0.0
        for X, y in rats:
            W = np.linalg.inv(np.eye(len(y)) + ratio)
            A, c, q, logdet = A + X.T @ W @ X, c + X.T @ W @ y, q + y @ W @ y, logdet - np.linalg.slogdet(W)[1]
        b = np.linalg.solve(A, c)
        s2 = (q - c @ b) / (n - k)
        return (n - k) * np.log(s2) + logdet + np.linalg.slogdet(A)[1], b, s2 * np.linalg.inv(A)
    best = minimize_scalar(lambda u: solve(np.exp(u))[0], bounds=(-12, 8), method="bounded").x
    _, b, V = min(solve(0.0), solve(np.exp(best)), key=lambda r: r[0])
    df = n - len(rats) - (k - 1)
    L = np.c_[np.ones(k - 1), -np.eye(k - 1)]
    F = (L @ b) @ np.linalg.solve(L @ V @ L.T, L @ b) / (k - 1)
    post = {}
    for i in range(k):
        for j in range(i + 1, k):
            se = np.sqrt(V[i, i] + V[j, j] - 2 * V[i, j])
            post[names[i], names[j]] = (b[i] - b[j], float(
                stats.studentized_range.sf(np.sqrt(2) * abs(b[i] - b[j]) / se, k, df)))
    return F, float(stats.f.sf(F, k - 1, df)), post


def freezing_effect(E) -> tuple[float, float, dict]:
    """Two-way within ANOVA on subjects x 4 (epochs(): non-freezing, freezing, freezing, non-freezing).

    F and p of Non-freezing v Freezing, and Tukey's test over the four cells."""
    t = stats.ttest_1samp(E[:, 0] + E[:, 3] - E[:, 1] - E[:, 2], 0)
    return t.statistic ** 2, t.pvalue, tukey_rm(E)
