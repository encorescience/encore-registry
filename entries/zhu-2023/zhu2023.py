"""Loading and measures for Zhu et al. (2023), Nat Neurosci, on dandiset 000572.

Data are streamed from the DANDI archive at a pinned version; nothing is
written to disk. Each NWB file holds one penetration: a units table (spike
times only), SpikeEventSeries in /analysis named unit<k>SS and unit<k>CS whose
`comments` give the cell type, a trial table, and the laser power trace.

Where parameters come from:
- Epochs. The sample epoch runs from PoleInTime to PoleOutTime and the delay
  epoch from PoleOutTime to the go cue (CueTime), the trial table's own
  markers; the paper gives 1.3 s each (Methods, Behavior), and the data check
  shows the markers are 1.3 s apart in the trials used. The response epoch
  length is open (claims file, reading W): 1.3 s or 1.5 s from the cue.
- Baseline: the 500 ms before the sample epoch (Methods, Ramping activity).
- Selectivity test: two-tailed t-test on spike counts, P < 0.01 (Methods,
  Selectivity). Preference from 15 + 15 correct trials drawn at random,
  selectivity on the rest (Methods, Selectivity); the random draw is a
  standard choice (claims file, reading T) and uses the claim's seed.
- Population time courses: 200 ms averaging window (Fig. 2e legend), here a
  boxcar over 10 ms bins, a standard choice for the step.
"""

from __future__ import annotations

import json
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy import stats

DANDISET = "000572"
VERSION = "0.230826.0140"
API = "https://api.dandiarchive.org/api"

BIN = 0.01            # s, spike count bins for time courses (standard choice)
T_BEFORE = 0.57       # s, PoleInTime is 0.57 s after trial start in every file (data check)
TRIAL_LEN = 5.0       # s, every trial window is 5 s long (data check)
N_BINS = int(round(TRIAL_LEN / BIN))


def list_assets():
    """All assets of the pinned version, from the DANDI API."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        page = json.load(urllib.request.urlopen(url))
        out += page["results"]
        url = page["next"]
    return out


def asset_url(asset_id):
    return f"{API}/assets/{asset_id}/download/"


def _s(x):
    x = x[()]
    if isinstance(x, np.ndarray):
        x = x.tolist()
        return [v.decode() if isinstance(v, bytes) else v for v in x]
    return x.decode() if isinstance(x, bytes) else x


def _coords(text, key):
    m = re.search(key + r":\s*\[?([-\d.\s]+)", text)
    return [float(v) for v in m.group(1).split()] if m else None


def _laser_epochs(url, f, trials):
    """Peak laser power (mW) in 30 ms at 0.1 s after the onset of the sample
    and the delay epoch, for each photostimulation trial.

    The laser trace holds 100,000 samples (5 s at 20 kHz) per trial, in trial
    order (data check). Only the samples needed are fetched, by byte range."""
    d = f["stimulus/presentation/laser_power/data"]
    off = d.id.get_offset()
    per = d.shape[0] // len(trials)
    fs = per / TRIAL_LEN
    real = requests.get(url, allow_redirects=False).headers.get("Location", url)
    sess = requests.Session()
    out = np.full((len(trials), 2), np.nan)
    for i in np.where(trials["StimTrials"].values)[0]:
        for k, col in enumerate(["PoleInTime", "PoleOutTime"]):
            t = trials[col].values[i]
            if not np.isfinite(t):
                continue
            a = i * per + int((t + 0.1) * fs)
            b = a + int(0.03 * fs)
            r = sess.get(real, headers={"Range": f"bytes={off + 8 * a}-{off + 8 * b - 1}"})
            v = np.frombuffer(r.content, dtype="<f8")
            out[i, k] = np.nanmax(v) if np.isfinite(v).any() else np.nan
    return out


def load_session(asset, laser=False):
    """One NWB file: metadata, trial table and spikes of every unit.

    Each spike is assigned to the trial whose start precedes it, up to the
    next trial's start (at most 30 s), as (trial index, time from trial
    start), so that a response epoch running past the 5 s trial window keeps
    its spikes. Units are grouped by their number, so unit<k>SS and
    unit<k>CS are one Purkinje cell."""
    url = asset_url(asset["asset_id"])
    for attempt in range(4):
        try:
            f = h5py.File(remfile.File(url), "r")
            break
        except Exception:
            if attempt == 3:
                raise
    meta = dict(path=asset["path"], asset_id=asset["asset_id"])
    meta["subject"] = _s(f["general/subject/subject_id"])
    meta["genotype"] = _s(f["general/subject/genotype"])
    meta["session"] = _s(f["general/session_id"])
    meta["experiment"] = _s(f["general/experiment_description"]).split("\n")[0]
    grp = [k for k in f["general/extracellular_ephys"] if k != "electrodes"][0]
    gd = f["general/extracellular_ephys"][grp].attrs["description"]
    meta["rec_xyz"] = _coords(gd, "recordingCoordinates")
    meta["penetration"] = int(re.search(r"penetrationN:\s*(\d+)", gd).group(1))
    meta["hemisphere_location"] = f["general/extracellular_ephys"][grp].attrs["location"]
    meta["stim_xy"] = _coords(_s(f["general/optogenetics/photostim/description"]), "photostimCoordinates")
    meta["stim_location"] = _s(f["general/optogenetics/photostim/location"])

    tr = f["intervals/trials"]
    cols = ["HitR", "HitL", "ErrR", "ErrL", "NoLickR", "NoLickL", "LickEarly", "StimTrials",
            "GoodTrials", "PoleInTime", "PoleOutTime", "PhotostimulationType", "start_time", "stop_time"]
    trials = pd.DataFrame({c: tr[c][:] for c in cols})
    meta["ptype_description"] = tr["PhotostimulationType"].attrs["description"]
    cue = tr["CueTime"][:]
    trials["CueTime"] = cue[:, 1]
    trials["CueTime0"] = cue[:, 0]
    if laser:
        le = _laser_epochs(url, f, trials)
        trials["laser_sample"] = le[:, 0]
        trials["laser_delay"] = le[:, 1]

    start = trials["start_time"].values
    stop = np.minimum(np.append(start[1:], np.inf), start + 30.0)
    units = {}
    for name in f["analysis"]:
        m = re.match(r"unit(\d+)(SS|CS)$", name)
        g = f["analysis"][name]
        ts = g["timestamps"][:]
        i = np.searchsorted(start, ts, side="right") - 1
        ok = (i >= 0) & (ts < stop[np.clip(i, 0, None)])
        k = int(m.group(1))
        u = units.setdefault(k, dict(unit=k, label=None))
        u[m.group(2)] = (i[ok].astype(np.int32), (ts[ok] - start[i[ok]]).astype(np.float32))
        u[m.group(2) + "_n_all"] = len(ts)
        u[m.group(2) + "_first"] = ts[:20].tolist()
        u[m.group(2) + "_label"] = g.attrs.get("comments", "")
    # the units table holds the same spikes (checked on its first unit)
    meta["n_units_table"] = len(f["units/id"])
    f.close()
    return dict(meta=meta, trials=trials, units=[units[k] for k in sorted(units)])


def load_all(assets, laser=False, workers=12):
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda a: load_session(a, laser=laser), assets))


# ---------------------------------------------------------------- measures

def counts_in(spk, n_trials, t0, t1):
    """Spike counts per trial in [t0, t1) (arrays of per-trial times from trial start)."""
    ti, tt = spk
    t0 = np.broadcast_to(t0, (n_trials,))
    t1 = np.broadcast_to(t1, (n_trials,))
    sel = (tt >= t0[ti]) & (tt < t1[ti])
    return np.bincount(ti[sel], minlength=n_trials).astype(float)


def binned(spk, n_trials, align, t_from, t_to, bin=BIN):
    """Spike counts in bins from t_from to t_to (s) around `align` (per-trial time from trial start)."""
    ti, tt = spk
    rel = tt - align[ti]
    edges = np.arange(t_from, t_to + bin / 2, bin)
    keep = (rel >= edges[0]) & (rel < edges[-1]) & np.isfinite(rel)
    j = ((rel[keep] - t_from) / bin).astype(int)
    out = np.zeros((n_trials, len(edges) - 1))
    np.add.at(out, (ti[keep], np.clip(j, 0, len(edges) - 2)), 1)
    return out, edges


def epoch_bounds(trials, response_len):
    """Per trial (start, end) of baseline, sample, delay and response epochs (s from trial start)."""
    pin = trials["PoleInTime"].values
    pout = trials["PoleOutTime"].values
    cue = trials["CueTime"].values
    return {"baseline": (pin - 0.5, pin), "sample": (pin, pout), "delay": (pout, cue),
            "response": (cue, cue + response_len)}


def epoch_rates(spk, trials, response_len):
    eb = epoch_bounds(trials, response_len)
    n = len(trials)
    return {k: counts_in(spk, n, a, b) / (b - a) for k, (a, b) in eb.items()}


def selectivity_test(x_r, x_l, alpha=0.01):
    """Two-tailed t-test on spike counts or rates, P < alpha (Methods, Selectivity)."""
    if len(x_r) < 2 or len(x_l) < 2 or (np.var(x_r) == 0 and np.var(x_l) == 0):
        return np.nan, False
    p = stats.ttest_ind(x_r, x_l).pvalue
    return p, bool(p < alpha)


def boxcar(x, width_bins):
    k = np.ones(width_bins) / width_bins
    return np.apply_along_axis(lambda v: np.convolve(v, k, mode="same"), -1, x)


# ------------------------------------------------------------ unit tables

def control_mask(trials):
    """Trials used for the activity map: GoodTrials (the file says to discard
    the others) and no photostimulation (PhotostimulationType 0)."""
    return trials["GoodTrials"].values & (trials["PhotostimulationType"].values == 0)


def correct_masks(trials, early):
    """Correct 'lick right' and 'lick left' control trials. `early` is reading E:
    'exclude' drops early lick trials (a), 'include' keeps them (b)."""
    c = control_mask(trials)
    if early == "exclude":
        c = c & ~trials["LickEarly"].values
    return c & trials["HitR"].values, c & trials["HitL"].values


def split_15(rng, idx_r, idx_l, n=15):
    """15 + 15 trials to set preference, the rest to measure selectivity
    (Methods, Selectivity). None when a type has fewer than n + 1 trials."""
    if len(idx_r) <= n or len(idx_l) <= n:
        return None
    pr = rng.permutation(idx_r)
    pl = rng.permutation(idx_l)
    return pr[:n], pl[:n], pr[n:], pl[n:]


def unit_epoch_table(sessions, response_len, early, rng, spikes="SS"):
    """One row per cell of the cerebellar task files: per epoch, the
    two-tailed t-test P on all correct trials (reading T a) and on the trials
    left after the 15 + 15 split (reading T b), the preference from the 15 +
    15 trials, and the selectivity (preferred minus non-preferred rate) on the
    remaining trials."""
    rows = []
    for s in sessions:
        m = s["meta"]
        if "Pcp2" not in m["genotype"]:
            continue
        tr = s["trials"]
        rr, ll = correct_masks(tr, early)
        ir, il = np.where(rr)[0], np.where(ll)[0]
        for u in s["units"]:
            if spikes not in u:
                continue
            rates = epoch_rates(u[spikes], tr, response_len)
            sp = split_15(rng, ir, il)
            row = dict(path=m["path"], subject=m["subject"], session=m["session"],
                       penetration=m["penetration"], unit=u["unit"], is_pc="CS" in u,
                       n_r=len(ir), n_l=len(il))
            for ep in ["sample", "delay", "response"]:
                x = rates[ep]
                row[f"p_all_{ep}"] = selectivity_test(x[ir], x[il])[0]
                if sp is None:
                    row[f"p_rest_{ep}"] = np.nan
                    row[f"pref_{ep}"] = np.nan
                    row[f"sel_{ep}"] = np.nan
                    continue
                pr, pl, rr_, rl_ = sp
                pref = 1.0 if x[pr].mean() >= x[pl].mean() else -1.0
                row[f"p_rest_{ep}"] = selectivity_test(x[rr_], x[rl_])[0]
                row[f"pref_{ep}"] = pref
                row[f"sel_{ep}"] = pref * (x[rr_].mean() - x[rl_].mean())
                row[f"base_{ep}"] = rates["baseline"][np.r_[rr_, rl_]].mean()
            row["split"] = sp
            row["spk"] = u[spikes]
            row["cs_spk"] = u.get("CS")
            row["trials"] = tr
            rows.append(row)
    return pd.DataFrame(rows)


def selectivity_timecourse(row, t_from=-0.5, t_to=4.1, width=0.2):
    """Selectivity (preferred minus non-preferred rate, Hz) of one unit in 10 ms
    steps aligned to PoleInTime, 200 ms boxcar (Fig. 2e legend), on the
    trials left after the 15 + 15 split, with the preference of `pref`."""
    tr = row["trials"]
    _, _, rr, rl = row["split"]
    b, edges = binned(row["spk"], len(tr), tr["PoleInTime"].values, t_from, t_to)
    r = boxcar(b / BIN, int(round(width / BIN)))
    return edges[:-1] + BIN / 2, r[rr].mean(0) - r[rl].mean(0)
