"""Loading and response measures for the recording dandisets of Garcia et al. (2025).

The paper lists three dandisets of linear probe recordings besides the tracing ones (Data
availability): 001419 (auditory cortex), 001420 (inferior colliculus) and 001421 (MGN), all at
version 0.250521.2343. Each NWB file holds one session: Kilosort units (`spike_times`, the
electrode of each unit, `quality`, a mean waveform), the electrodes table whose `location` names
the layer (A1L1 to A1L6, A2L1 to A2L6), the IC division (ICc, ICd, ICe) or the MGN division (MGv,
MGd, MGm, SG, BIC, MZMG) of each channel, the trial table (click times, or tone frequency,
intensity and LED times), and in cortex the trial-averaged CSD and LFP. Only these datasets are
read, streamed from the S3 blob; the histology images in the files are not read.

Where the parameters come from (Methods, "Analysis of electrophysiology data", unless stated):

- Multi-units: "multi-unit spikes were calculated by aggregating all spikes within each channel",
  each unit assigned to the channel the file gives it.
- Responsive channels: two criteria, the PSTH exceeding a threshold "at the same time bin for more
  than one-third of trials" and the trial-averaged PSTH exceeding 3.7 SD of the baseline. Not
  stated, and taken here as assumptions: 1 ms bins (the bins of the latency analysis; 0.5 ms, the
  Methods' PSTH bins, is a variant), a baseline of the 50 ms before the sound (`BASELINE_MS`), a
  response window of 0 to 50 ms (`RESPONSE_MS`, the 50 ms the Methods use for the best
  frequency). The first criterion could not be given a reading that any channel passes (a single
  trial's bin above the mean plus 3.7 SD of single-trial baseline bins, in more than a third of
  trials); only the second is applied, an assumption.
- First-spike latency: "the first significant deviation of spike rate from spontaneous rate,
  following established methods [101]", 1 ms bins, p = 1e-3. Reference 101 is read as Chase and
  Young (2007): the cumulative spike count from sound onset is compared with a Poisson count at
  the spontaneous rate, and the latency is the first time the probability of the count falls
  below p. Whether the latency is the start or the end of that bin is not stated; both are kept
  (`latency_start`, `latency_end`), 1 ms apart.
- Layer and region latencies: "the time when population CSD or PSTH signals, averaged across
  channels, exceeded the threshold of 3 x standard deviation of the baseline period". The PSTH
  uses the Methods' 0.5 ms bins; the baseline is the 50 ms before the sound (an assumption).
- The CSD is the trial-averaged trace the files hold (`CSDAnalysis/CSDtrace`), aligned to the
  `StimulusEvent` time; a sink is taken as a negative value (checked in the notebook from the
  sign of the early L4 response).
- Clicks: trials with an LED (`led_on_time` set) are left out; the files say LED trials are not
  part of the dataset's analyses.
"""

from __future__ import annotations

import re
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
from scipy import stats

import tracing

BASELINE_MS = 50.0
RESPONSE_MS = 50.0
EXCITATION_SD = 3.7
SUPPRESSION_SD = 1.85
LATENCY_P = 1e-3
LAYER_SD = 3.0


def sessions(dandiset):
    """One row per NWB file: path, subject, session and size."""
    rows = []
    for a in tracing.list_assets(dandiset):
        if not a["path"].endswith(".nwb"):
            continue
        m = re.match(r"sub-([^/_]+)/sub-[^_]+(?:_ses-([^_]+))?_", a["path"])
        rows.append({"dandiset": dandiset, "path": a["path"], "subject": m.group(1),
                     "session": m.group(2) or "", "size_mb": a["size"] / 1e6, "blob": a["blob"]})
    return pd.DataFrame(rows)


def _str(v):
    return v.decode() if isinstance(v, bytes) else str(v)


def load(row):
    """The parts of one session the analyses use."""
    with h5py.File(remfile.File(tracing.blob_url(row)), "r") as f:
        u = f["units"]
        st = u["spike_times"][:]
        idx = u["spike_times_index"][:]
        starts = np.r_[0, idx[:-1]]
        el = f["general/extracellular_ephys/electrodes"]
        loc = np.array([_str(v).strip() for v in el["location"][:]])
        out = {
            "path": row["path"], "subject": row["subject"], "session": row["session"],
            "spikes": [st[a:b] for a, b in zip(starts, idx)],
            "unit_channel": u["electrodes"][:].astype(int),
            "quality": np.array([_str(q) for q in u["quality"][:]]),
            "waveforms": u["waveforms"][:] if "waveforms" in u else None,
            "location": loc, "x": el["x"][:], "y": el["y"][:],
            "group_location": [_str(f[f"general/extracellular_ephys/{g}"].attrs.get("location", ""))
                               for g in f["general/extracellular_ephys"] if g != "electrodes"],
            "device": [_str(f[f"general/devices/{d}"].attrs.get("description", "")) for d in f["general/devices"]],
            "subject_description": _str(f["general/subject/description"][()]) if "general/subject/description" in f else "",
            "session_description": _str(f["session_description"][()]),
        }
        tr = f["intervals/trials"]
        out["trials"] = pd.DataFrame({k: tr[k][:] for k in tr if k not in ("id",) and not k.endswith("_index")})
        if "processing/CSDAnalysis/CSDtrace" in f:
            ts = f["processing/CSDAnalysis/CSDtrace"]
            out["csd"] = ts["data"][:]
            out["csd_rate"] = float(ts["starting_time"].attrs["rate"])
            out["csd_description"] = _str(ts.attrs.get("description", ""))
        if "stimulus/presentation/StimulusEvent" in f:
            out["stim_onset_s"] = float(f["stimulus/presentation/StimulusEvent/timestamps"][0])
    return out


def load_many(rows, workers=6):
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(load, rows))


def channel_spikes(s):
    """Multi-unit spike times per channel: all spikes of the units on that channel, sorted."""
    out = {}
    for sp, ch in zip(s["spikes"], s["unit_channel"]):
        out.setdefault(int(ch), []).append(sp)
    return {ch: np.sort(np.concatenate(v)) for ch, v in out.items()}


def trial_counts(spikes, onsets, bin_ms, lo_ms, hi_ms):
    """Spike counts per trial (rows) and bin (columns) from lo_ms to hi_ms around each onset."""
    edges = np.arange(lo_ms, hi_ms + bin_ms / 2, bin_ms) / 1000.0
    out = np.zeros((len(onsets), len(edges) - 1), dtype=np.int32)
    for i, t0 in enumerate(onsets):
        a, b = np.searchsorted(spikes, [t0 + edges[0], t0 + edges[-1]])
        if b > a:
            out[i] = np.histogram(spikes[a:b] - t0, edges)[0]
    return out, edges[:-1] * 1000.0


def excited(counts, t_ms):
    """The Methods' two criteria for a significantly excited response (see the module docstring).

    Returns (avg_ok, trial_ok): the trial-averaged PSTH above the baseline mean + 3.7 SD of the
    baseline bins in some bin of the response window; and some bin of the window where more than a
    third of single trials exceed the single-trial baseline mean + 3.7 SD (the reading of the
    first criterion; the notebook shows that no channel passes it, so `avg_ok` alone is used).
    """
    base = counts[:, t_ms < 0]
    resp = (t_ms >= 0) & (t_ms < RESPONSE_MS)
    mean_psth = counts.mean(axis=0)
    thr_avg = base.mean(axis=0).mean() + EXCITATION_SD * base.mean(axis=0).std()
    avg_ok = bool((mean_psth[resp] > thr_avg).any())
    thr_trial = base.mean() + EXCITATION_SD * base.std()
    frac = (counts[:, resp] > thr_trial).mean(axis=0)
    trial_ok = bool((frac > 1 / 3).any())
    return avg_ok, trial_ok


def suppressed(counts, t_ms):
    """Trial-averaged PSTH below baseline mean minus 1.85 SD in the response window."""
    base = counts[:, t_ms < 0].mean(axis=0)
    resp = (t_ms >= 0) & (t_ms < RESPONSE_MS)
    return bool((counts.mean(axis=0)[resp] < base.mean() - SUPPRESSION_SD * base.std()).any())


def first_spike_latency(counts, t_ms, p=LATENCY_P):
    """Chase and Young (2007) latency on 1 ms bins: (start, end) of the first bin whose cumulative
    count from sound onset is improbable (Poisson, spontaneous rate) at level p; NaN when none."""
    n_trials = counts.shape[0]
    lam = counts[:, t_ms < 0].mean()          # spikes per bin per trial
    resp = (t_ms >= 0) & (t_ms < RESPONSE_MS)
    cum = np.cumsum(counts[:, resp].sum(axis=0))
    k = np.arange(1, resp.sum() + 1)
    prob = stats.poisson.sf(cum - 1, lam * k * n_trials)
    hit = np.nonzero(prob < p)[0]
    if hit.size == 0:
        return np.nan, np.nan
    t = t_ms[resp]
    bw = t_ms[1] - t_ms[0]
    return float(t[hit[0]]), float(t[hit[0]] + bw)


def onsets(s, kind="clicks"):
    """Trial onsets without LED trials."""
    tr = s["trials"]
    if "led_on_time" in tr:
        tr = tr[tr["led_on_time"].isna()]
    return tr["start_time"].to_numpy(), tr


def channel_table(s, on=None, resp_bin_ms=1.0):
    """One row per channel with spikes: its location, excitation (on `resp_bin_ms` bins),
    suppression and first-spike latency (1 ms bins)."""
    if on is None:
        on, _ = onsets(s)
    rows = []
    for ch, sp in channel_spikes(s).items():
        c, t = trial_counts(sp, on, 1.0, -BASELINE_MS, RESPONSE_MS)
        cr, tr = (c, t) if resp_bin_ms == 1.0 else trial_counts(sp, on, resp_bin_ms, -BASELINE_MS, RESPONSE_MS)
        ex_avg, ex_trial = excited(cr, tr)
        lat0, lat1 = first_spike_latency(c, t)
        rows.append({"subject": s["subject"], "session": s["session"], "channel": ch,
                     "location": s["location"][ch] if ch < len(s["location"]) else "",
                     "excited": ex_avg, "excited_trial": ex_trial,
                     "suppressed": suppressed(cr, tr), "latency_start": lat0, "latency_end": lat1,
                     "n_spikes": len(sp), "spont_rate_hz": c[:, t < 0].mean() * 1000.0})
    return pd.DataFrame(rows)


def population_latency(counts_sum, t_ms, sd=LAYER_SD):
    """First time after onset when a channel-averaged signal exceeds baseline mean + sd x SD."""
    base = counts_sum[t_ms < 0]
    thr = base.mean() + sd * base.std()
    after = np.nonzero((t_ms >= 0) & (counts_sum > thr))[0]
    return float(t_ms[after[0]]) if after.size else np.nan


def layer_psth_latency(s, layer, on=None, bin_ms=0.5):
    """Latency of the PSTH averaged over the channels of one layer (Methods, 3 SD of baseline)."""
    if on is None:
        on, _ = onsets(s)
    chans = [ch for ch, sp in channel_spikes(s).items()
             if ch < len(s["location"]) and s["location"][ch].endswith(layer)]
    if not chans:
        return np.nan, 0
    sp = channel_spikes(s)
    tot = None
    for ch in chans:
        c, t = trial_counts(sp[ch], on, bin_ms, -BASELINE_MS, RESPONSE_MS)
        tot = c.sum(axis=0) if tot is None else tot + c.sum(axis=0)
    return population_latency(tot / len(chans), t), len(chans)


def csd_rows(s):
    """The CSD as (time, row) and, for each electrode, its CSD row (None outside the CSD).

    The files store the CSD as (time, channel) in some sessions and (channel, time) in others;
    time is the longer axis. Cambridge probe files have one CSD row per electrode. Neuropixels files
    have one row per depth (the Methods average the CSD of the probe's columns), so an electrode's
    row is the rank of its depth.
    """
    csd = s["csd"]
    csd = csd if csd.shape[0] > csd.shape[1] else csd.T
    n_rows = csd.shape[1]
    if n_rows == len(s["location"]):
        row_of = np.arange(len(s["location"]))
    else:
        depths = np.unique(s["y"])
        row_of = np.searchsorted(depths, s["y"]) if len(depths) == n_rows else np.full(len(s["y"]), -1)
    return csd, row_of


def layer_csd_latency(s, layer):
    """Latency of the sink (negative CSD) averaged over the CSD rows of one layer, and the number
    of rows."""
    csd, row_of = csd_rows(s)
    rate = s["csd_rate"]
    onset = s.get("stim_onset_s", 0.05)
    t_ms = (np.arange(csd.shape[0]) / rate - onset) * 1000.0
    rows = sorted({int(row_of[i]) for i, l in enumerate(s["location"]) if l.endswith(layer) and row_of[i] >= 0})
    if not rows:
        return np.nan, 0
    sig = -csd[:, rows].mean(axis=1)
    keep = (t_ms >= -BASELINE_MS) & (t_ms < RESPONSE_MS)
    return population_latency(sig[keep], t_ms[keep]), len(rows)
