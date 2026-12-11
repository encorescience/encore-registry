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
    order. Only the samples needed are fetched, by byte range. The trace's
    own timestamps are read at the first sample of every window, and a
    window whose timestamp is not the expected time (within 1 ms) is counted
    in `n_bad` and left out (NaN)."""
    d = f["stimulus/presentation/laser_power/data"]
    ts = f["stimulus/presentation/laser_power/timestamps"]
    off, off_t = d.id.get_offset(), ts.id.get_offset()
    per = 100000
    fs = per / TRIAL_LEN
    start = trials["start_time"].values
    real = requests.get(url, allow_redirects=False).headers.get("Location", url)
    sess = requests.Session()
    out = np.full((len(trials), 2), np.nan)
    n_bad = 0
    for i in np.where(trials["StimTrials"].values)[0]:
        for k, col in enumerate(["PoleInTime", "PoleOutTime"]):
            t = trials[col].values[i]
            if not np.isfinite(t):
                continue
            a = i * per + int(round((t + 0.1) * fs))
            b = a + int(0.03 * fs)
            if b > d.shape[0]:
                n_bad += 1
                continue
            r = sess.get(real, headers={"Range": f"bytes={off_t + 8 * a}-{off_t + 8 * a + 7}"})
            if abs(np.frombuffer(r.content, dtype="<f8")[0] - (start[i] + t + 0.1)) > 0.001:
                n_bad += 1
                continue
            r = sess.get(real, headers={"Range": f"bytes={off + 8 * a}-{off + 8 * b - 1}"})
            v = np.frombuffer(r.content, dtype="<f8")
            out[i, k] = np.nanmax(v) if np.isfinite(v).any() else np.nan
    return out, dict(laser_samples=int(d.shape[0]), laser_expected=per * len(trials), laser_bad_windows=n_bad)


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
        le, chk = _laser_epochs(url, f, trials)
        meta.update(chk)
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
    """Moving average over `width_bins` bins (np.convolve, mode "same"). Output
    bin i averages input bins i - width_bins // 2 to i + (width_bins - 1) // 2,
    so for an even width the window is centred on the left edge of bin i
    (checked on an impulse in the notebook)."""
    k = np.ones(width_bins) / width_bins
    return np.apply_along_axis(lambda v: np.convolve(v, k, mode="same"), -1, x)


# ------------------------------------------------------------ unit tables

def control_mask(trials, stim=False):
    """Trials used for the activity map: GoodTrials (the file says to discard
    the others) and no photostimulation (PhotostimulationType 0). The paper
    says "correct trials" (Methods, Selectivity) and does not say whether the
    photostimulation trials of the Figure 5 sessions were left out; leaving
    them out is an assumption, and `stim=True` keeps them (a variant)."""
    if stim:
        return trials["GoodTrials"].values.copy()
    return trials["GoodTrials"].values & (trials["PhotostimulationType"].values == 0)


def correct_masks(trials, early, stim=False):
    """Correct 'lick right' and 'lick left' control trials. `early` is reading E:
    'exclude' drops early lick trials (a), 'include' keeps them (b)."""
    c = control_mask(trials, stim)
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


def unit_epoch_table(sessions, response_len, early, rng, spikes="SS", stim=False, skip=()):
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
        rr, ll = correct_masks(tr, early, stim)
        ir, il = np.where(rr)[0], np.where(ll)[0]
        for u in s["units"]:
            if spikes not in u or (m["path"], u["unit"]) in skip:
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
    trials left after the 15 + 15 split. Each point is labelled with the
    centre of its 200 ms window."""
    tr = row["trials"]
    _, _, rr, rl = row["split"]
    b, edges = binned(row["spk"], len(tr), tr["PoleInTime"].values, t_from, t_to)
    w = int(round(width / BIN))
    r = boxcar(b / BIN, w)
    # time of each point is the centre of its averaging window (boxcar)
    t = edges[:-1] + (BIN / 2 if w % 2 else 0.0)
    return t, r[rr].mean(0) - r[rl].mean(0)


# ------------------------------------------------------------ regions by site

# The dataset has no unit positions, only each file's craniotomy coordinate
# (posterior, lateral from lambda). Assumption: a unit lies in the lobule the
# craniotomy targeted. The Methods (Electrophysiology) list the targets: lobules
# IV and V at 2.1 mm posterior and 0.5 mm lateral; VI at 3.0, 0.5; VII, VIII and
# IX at 4.1, 0.5; simplex at 2.0, 2.0; Crus 1 at 2.5, 2.5; Crus 2 at 3.0, 3.0.
# Sub-lobules split at 2.5 (SIM), 3.2 (Crus 1) and 2.7 mm (Crus 2) lateral, and
# the regions (conjunction: medial SIM, Crus 1, Crus 2 and lobule VII;
# input-dominant: the lateral parts; output-dominant: lobules II to VI and VIII
# to X) follow the Methods (Definition of lobules and sub-lobules; Definition of
# input-dominant, output-dominant and conjunction regions). Two sites are not
# settled by the coordinates, and the readings differ on them: the vermis site
# at 4.1, 0.5 (lobules VII, VIII and IX), and the site at 2.5, 3.0, as near to
# the Crus 1 target as to the Crus 2 one, medial if Crus 1 (3.0 < 3.2) and
# lateral if Crus 2 (3.0 > 2.7).
#   reading a: vermis site lobule VII (conjunction); 2.5, 3.0 medial Crus 1 (conjunction)
#   reading b: vermis site lobules VIII and IX (output); 2.5, 3.0 lateral Crus 2 (input)
#   reading c: both sites left out
#   reading d: vermis site lobule VII (conjunction), as the Methods (Cerebellar
#     photostimulation: "lobule VII, posterior 4.1 mm and lateral 0.5 mm (a
#     conjunction region)") and the Results ("a spot over the posterior vermis
#     (a conjunction region)", the Fig. 4a spot at 4.1, 0.5) name the
#     photostimulation spot there; 2.5, 3.0 lateral Crus 2 (input)
# Reading b is the one adopted (an assumption); site_lobule labels the 2.5, 3.0
# site Crus 2 to match it.

SPLIT = {"SIM": 2.5, "Crus 1": 3.2, "Crus 2": 2.7}


def site_lobule(post, lat):
    """Lobule targeted by a craniotomy at (post, lat) mm from lambda."""
    if lat < 1.0:
        return {2.0: "IV-V", 2.1: "IV-V", 3.0: "VI", 4.1: "VII-IX"}[round(post, 1)]
    if (round(post, 1), round(lat, 1)) == (2.5, 3.0):
        return "Crus 2"
    return "SIM" if post <= 2.0 else "Crus 1" if post <= 2.5 else "Crus 2"


def site_region(post, lat, reading):
    """'conjunction', 'input', 'output' or None (left out) for a recording site."""
    lob = site_lobule(post, lat)
    if lob == "VII-IX":
        return {"a": "conjunction", "b": "output", "c": None, "d": "conjunction"}[reading]
    if (round(post, 1), round(lat, 1)) == (2.5, 3.0):
        return {"a": "conjunction", "b": "input", "c": None, "d": "input"}[reading]
    if lob in SPLIT:
        return "conjunction" if lat < SPLIT[lob] else "input"
    return "output"
