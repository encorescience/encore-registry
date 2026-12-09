"""Loading and measures for the cerebellar recordings of dandiset 000572.

Zhu, Hasanbegovic, Liu, Gao & Li (2023), Nature Neuroscience, doi:10.1038/s41593-023-01453-x.

Each NWB file holds one session of one mouse: a trial table (outcome flags HitR, HitL, ErrR,
ErrL, NoLickR, NoLickL, LickEarly; GoodTrials; PhotostimulationType; PoleInTime, PoleOutTime and
CueTime relative to the trial start), a units table with spike times only, one SpikeEventSeries
per unit in `analysis` whose name gives the unit number and its kind (`unit12SS`, `unit12CS`),
the laser power trace (one block of 100,000 samples at 20 kHz per trial), and the recording and
photostimulation coordinates (stereotaxic, from lambda) in the electrode group and the
optogenetic site descriptions. Files are streamed from the archive at the pinned version;
nothing is written to disk. Only the trial table, the spike times and, for photostimulation
trials, short slices of the laser trace are read.

Where the parameters come from:

- Epochs. Time zero is pole movement onset (PoleInTime); the sample epoch is 1.3 s and the
  delay epoch 1.3 s, ending at the go cue (Methods, Behavior: "The sample epoch was defined as
  the time between the pole movement onset to 0.1 s after the pole retraction onset (1.3 s
  ...) The delay epoch (1.3 s) followed the sample epoch."). The baseline is the 500 ms before
  the sample epoch (Methods, Ramping activity). The response epoch is 1.3 s (reading W a) or
  1.5 s (reading W b) from the go cue (claims file, opening comment W).
- Trials whose sample or delay epoch in the file is not 1.3 s (within 50 ms) are left out of
  the neural analyses, so that every epoch has the paper's length. This is a choice made here;
  the notebook reports how many trials it drops.
- Trial types. 'lick right' trials are HitR, ErrR and NoLickR, 'lick left' trials HitL, ErrL
  and NoLickL; correct trials are HitR and HitL. The files describe these columns only by
  their names; the reading follows the names (an assumption the notebook states).
- Trials used. GoodTrials true and PhotostimulationType 0 (control). Early lick trials are
  left out (reading E a) or kept when the trial is a hit (reading E b) (claims file, E).
- Selectivity. Two-tailed t-test on epoch spike counts between 'lick right' and 'lick left'
  correct trials, P < 0.01; preference from 15 + 15 randomly drawn correct trials, selectivity
  as preferred minus non-preferred rate on the remaining correct trials (Methods, Selectivity;
  claims file, opening comment). The test uses all correct trials (reading T a) or the
  remaining trials (reading T b).
- Spike counts are binned at 10 ms from 0.5 s before pole onset to 4.1 s after it (baseline to
  the end of a 1.5 s response epoch). The bin width is a standard choice that cannot change a
  result, as every window used is a whole number of bins.
"""

import json
import re
import urllib.request
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile

DANDISET = "000572"
VERSION = "0.230826.0140"
API = "https://api.dandiarchive.org/api"

BIN = 0.01
T0 = -0.5          # first bin edge, relative to pole onset
T1 = 4.1           # last bin edge (go cue at 2.6 s plus 1.5 s)
NBIN = int(round((T1 - T0) / BIN))
SAMPLE = (0.0, 1.3)
DELAY = (1.3, 2.6)
BASELINE = (-0.5, 0.0)
LATE_DELAY = (2.1, 2.6)
RESPONSE = {"W1.3": (2.6, 3.9), "W1.5": (2.6, 4.1)}
LASER_FS = 20000
LASER_BLOCK = 100000


def bins(window):
    """Bin indices [i0, i1) of a window in seconds from pole onset."""
    return int(round((window[0] - T0) / BIN)), int(round((window[1] - T0) / BIN))


def list_assets():
    """All assets of the pinned version, with their paths, sizes and ids."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        with urllib.request.urlopen(url) as r:
            page = json.load(r)
        out += page["results"]
        url = page["next"]
    return out


def version_metadata():
    with urllib.request.urlopen(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/") as r:
        return json.load(r)


def _open(asset_id):
    return h5py.File(remfile.File(f"{API}/assets/{asset_id}/download/"), "r")


def _s(x):
    x = x[()]
    return x.decode() if isinstance(x, bytes) else x


def _coords(text, key):
    m = re.search(key + r":\s*\[?\s*([-\d.]+)\s+([-\d.]+)", text)
    return (float(m.group(1)), float(m.group(2))) if m else (np.nan, np.nan)


def read_metadata(asset):
    """Session metadata and trial table, without spikes."""
    h = _open(asset["asset_id"])
    g = h["general"]
    eg = [v for k, v in g["extracellular_ephys"].items() if k != "electrodes"][0]
    egd = eg.attrs["description"]
    og = g["optogenetics/photostim"]
    ogd = _s(og["description"])
    t = h["intervals/trials"]
    trials = pd.DataFrame({c: t[c][:] for c in t.keys()
                           if c not in ("timeseries", "timeseries_index", "CueTime")})
    cue = t["CueTime"][:]
    trials["CueTime0"], trials["CueTime1"] = cue[:, 0], cue[:, 1]
    an = list(h["analysis"].keys())
    meta = dict(
        path=asset["path"], asset_id=asset["asset_id"],
        subject=_s(g["subject/subject_id"]), genotype=_s(g["subject/genotype"]),
        sex=_s(g["subject/sex"]), session=_s(g["session_id"]),
        experiment=_s(g["experiment_description"]).split("\n")[0],
        rec_ap_ml=_coords(egd, "recordingCoordinates"),
        rec_depth=float(re.search(r"recordingCoordinates:\s*\S+\s+\S+\s+([-\d.]+)", egd).group(1)),
        penetration=int(re.search(r"penetrationN:\s*(\d+)", egd).group(1)),
        rec_location=eg.attrs["location"],
        stim_location=_s(og["location"]), stim_ap_ml=_coords(ogd, "photostimCoordinates"),
        n_units_rows=len(h["units/id"]), analysis_names=an,
    )
    h.close()
    return meta, trials


def unit_kinds(h):
    """Match each units-table row to its SpikeEventSeries by spike count.

    The units table has no column saying which unit or spike kind (SS or CS) a row is; the
    analysis series names say it. Rows are matched to series by their spike counts, and the
    match must be one to one."""
    idx = h["units/spike_times_index"][:]
    counts = np.diff(np.r_[0, idx])
    series = {k: h[f"analysis/{k}/data"].shape[0] for k in h["analysis"].keys()}
    rows = []
    for c in counts:
        names = [k for k, n in series.items() if n == c]
        if len(names) != 1:
            raise ValueError(f"spike count {c} matches {names}")
        m = re.match(r"unit(\d+)(SS|CS)$", names[0])
        rows.append((int(m.group(1)), m.group(2)))
        del series[names[0]]
    return idx, rows


def epoch_ok(trials, tol=0.05):
    """Trials with the paper's 1.3 s sample and 1.3 s delay epochs."""
    s = trials.PoleOutTime - trials.PoleInTime
    d = trials.CueTime1 - trials.PoleOutTime
    return ((s - 1.3).abs() < tol) & ((d - 1.3).abs() < tol)


def trial_labels(trials):
    tr = trials
    right = tr.HitR | tr.ErrR | tr.NoLickR
    left = tr.HitL | tr.ErrL | tr.NoLickL
    lab = pd.DataFrame(index=tr.index)
    lab["type"] = np.where(right, "R", np.where(left, "L", ""))
    lab["hit"] = tr.HitR | tr.HitL
    lab["err"] = tr.ErrR | tr.ErrL
    lab["nolick"] = tr.NoLickR | tr.NoLickL
    lab["early"] = tr.LickEarly.astype(bool)
    lab["good"] = tr.GoodTrials.astype(bool)
    lab["stim"] = tr.PhotostimulationType == 1
    lab["control"] = tr.PhotostimulationType == 0
    lab["epoch_ok"] = epoch_ok(tr)
    return lab


def stim_epoch(h, trials, lab):
    """For photostimulation trials, the epoch the laser was on, from the laser power trace.

    The mean power over 0.1 to 0.4 s after sample onset and after delay onset is read from the
    trial's block of the trace; the epoch with power above 10% of the larger is the stimulated
    one (NaN samples count as 0 here). Returns the epoch per trial ('sample', 'delay', 'both',
    'none', or '' for control trials) and the mean power over the non-NaN samples of the
    stimulated window."""
    d = h["stimulus/presentation/laser_power/data"]
    n = d.shape[0]
    ep = np.array([""] * len(trials), dtype=object)
    pw = np.full(len(trials), np.nan)
    for i in np.where(lab.stim.values)[0]:
        out = []
        for t0 in (trials.PoleInTime.iloc[i], trials.PoleOutTime.iloc[i]):
            if not np.isfinite(t0):
                out.append(np.nan)
                continue
            a = i * LASER_BLOCK + int((t0 + 0.1) * LASER_FS)
            b = a + int(0.3 * LASER_FS)
            if b > n:
                out.append(np.nan)
                continue
            x = d[a:b]
            out.append((np.nanmean(np.nan_to_num(x, nan=0.0)),
                        np.nanmean(x) if np.isfinite(x).any() else np.nan))
        if len(out) < 2 or not all(isinstance(o, tuple) for o in out):
            ep[i] = "none"
            continue
        (s, s_nn), (dl, dl_nn) = out
        m = np.nanmax([s, dl, 0])
        if not m > 0:
            ep[i] = "none"
        elif s > 0.1 * m and not dl > 0.1 * m:
            ep[i], pw[i] = "sample", s_nn
        elif dl > 0.1 * m and not s > 0.1 * m:
            ep[i], pw[i] = "delay", dl_nn
        else:
            ep[i] = "both"
    return ep, pw


def load_session(asset, with_laser=False):
    """Trial table, labels and binned spike counts of every unit of one session.

    counts has shape (units, trials, NBIN), uint8, 10 ms bins from 0.5 s before pole onset;
    trials without a pole onset time get no spikes. units lists (unit number, 'SS' or 'CS').
    tenure (units, trials) marks the trials from the first to the last trial id that the
    units table's `trials` column gives for the unit's spikes: the trials over which the unit
    was recorded (an assumption; the files do not say so, and the paper does not say how a
    unit's trials were chosen)."""
    meta, trials = read_metadata(asset)
    lab = trial_labels(trials)
    h = _open(asset["asset_id"])
    idx, kinds = unit_kinds(h)
    st = h["units/spike_times"][:]
    spike_trial = h["units/trials"][:]
    if with_laser and lab.stim.any():
        lab["stim_epoch"], lab["stim_power"] = stim_epoch(h, trials, lab)
    h.close()
    pole = (trials.start_time + trials.PoleInTime).values
    ok = np.isfinite(pole)
    counts = np.zeros((len(kinds), len(trials), NBIN), dtype=np.uint8)
    starts = np.r_[0, idx[:-1]]
    # tenure: the trials from the first to the last trial id that the units table gives
    # for the unit's spikes
    ids = trials.id.values
    tenure = np.zeros((len(kinds), len(trials)), dtype=bool)
    for u, (a, b) in enumerate(zip(starts, idx)):
        t = spike_trial[a:b]
        t = t[np.isfinite(t)]
        if len(t):
            tenure[u] = (ids >= t.min()) & (ids <= t.max())
    order = np.argsort(np.where(ok, pole, np.inf))
    pole_sorted = pole[order]
    for u, (a, b) in enumerate(zip(starts, idx)):
        s = st[a:b]
        # nearest preceding pole onset; a spike belongs to it if within [T0, T1)
        j = np.searchsorted(pole_sorted, s - T0, side="right") - 1
        valid = j >= 0
        j, s = j[valid], s[valid]
        rel = s - pole_sorted[j]
        keep = (rel >= T0) & (rel < T1) & np.isfinite(rel)
        tri = order[j[keep]]
        bi = ((rel[keep] - T0) / BIN).astype(int)
        np.add.at(counts[u], (tri, np.minimum(bi, NBIN - 1)), 1)
    return dict(meta=meta, trials=trials, lab=lab, units=kinds, counts=counts, tenure=tenure)


def _load_retry(args):
    a, with_laser = args
    for k in range(3):
        try:
            return load_session(a, with_laser)
        except OSError:
            if k == 2:
                raise


def load_sessions(assets, with_laser=False, workers=8):
    """Load many sessions in parallel processes (h5py serialises threads; the work is network
    bound, so more processes than CPUs help)."""
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_load_retry, [(a, with_laser) for a in assets]))


def epoch_rate(counts, window):
    """Spike rate (Hz) per unit and trial in a window."""
    i0, i1 = bins(window)
    return counts[..., i0:i1].sum(-1) / (window[1] - window[0])


def correct_mask(lab, early="E_a"):
    m = lab.hit & lab.good & lab.control & lab.epoch_ok
    if early == "E_a":
        m &= ~lab.early
    return m.values


def selectivity_table(rates, typ, mask, rng, test="T_a", n_pref=15, alpha=0.01):
    """Per unit: significance and selectivity in one epoch.

    rates: (units, trials) epoch rates; typ: array of 'R'/'L'; mask: trials used (correct).
    The preference is set on n_pref + n_pref randomly drawn trials; selectivity is preferred
    minus non-preferred on the rest. A unit with fewer than n_pref + 1 trials of a type has no
    selectivity value (nan) and, under reading T b, no test."""
    from scipy import stats
    R = np.where(mask & (typ == "R"))[0]
    L = np.where(mask & (typ == "L"))[0]
    nu = rates.shape[0]
    out = dict(p=np.full(nu, np.nan), pref=np.zeros(nu), sel=np.full(nu, np.nan))
    if len(R) <= n_pref or len(L) <= n_pref:
        if test == "T_a" and len(R) >= 2 and len(L) >= 2:
            out["p"] = stats.ttest_ind(rates[:, R], rates[:, L], axis=1).pvalue
        return out, (R, L, None, None)
    pr = rng.choice(R, n_pref, replace=False)
    pl = rng.choice(L, n_pref, replace=False)
    rr, rl = np.setdiff1d(R, pr), np.setdiff1d(L, pl)
    pref = np.sign(rates[:, pr].mean(1) - rates[:, pl].mean(1))
    pref[pref == 0] = 1
    out["pref"] = pref
    out["sel"] = pref * (rates[:, rr].mean(1) - rates[:, rl].mean(1))
    if test == "T_a":
        out["p"] = stats.ttest_ind(rates[:, R], rates[:, L], axis=1).pvalue
    else:
        out["p"] = stats.ttest_ind(rates[:, rr], rates[:, rl], axis=1).pvalue
    return out, (R, L, (pr, pl), (rr, rl))


def smooth(x, width_bins, axis=-1):
    """Centred boxcar average over width_bins bins (the 200 ms window of Fig. 2e)."""
    k = np.ones(width_bins) / width_bins
    return np.apply_along_axis(lambda v: np.convolve(v, k, mode="same"), axis, x)


EPOCHS = ("sample", "delay", "response")


def epoch_windows(W="W1.3"):
    return {"sample": SAMPLE, "delay": DELAY, "response": RESPONSE[W]}


def unit_selectivity(S, rng, test="T_a", early="E_a", W="W1.3", kind="SS", timecourse=False,
                     use_tenure=True):
    """Selectivity of every unit of one kind (SS rows: all single units; CS rows: complex
    spikes) in each epoch, on correct control trials within the unit's tenure (use_tenure) or
    on all trials of the session.

    Sessions, units and epochs (sample, delay, response) are taken in order, so that the draws
    of rng are fixed. Returns a DataFrame with one row per unit (session index, row in the
    units table, unit number, p, pref and sel per epoch, correct trials of each type), the
    trial split of each unit and epoch, and, with timecourse, an array (units, epochs, NBIN)
    of the selectivity time course (Hz, 200 ms boxcar) on the trials not used to set the
    preference, with the preference of that epoch."""
    rows, splits, tcs = [], [], []
    win = epoch_windows(W)
    for si, s in enumerate(S):
        lab = s["lab"]
        typ = lab.type.values
        base = correct_mask(lab, early)
        for u, (num, k) in enumerate(s["units"]):
            if k != kind:
                continue
            mask = base & s["tenure"][u] if use_tenure else base
            c = s["counts"][u:u + 1]
            row = dict(session=si, row=u, unit=num, nR=int((mask & (typ == "R")).sum()),
                       nL=int((mask & (typ == "L")).sum()))
            sp = {}
            tc = np.full((len(EPOCHS), NBIN), np.nan, dtype=np.float32)
            for e, ep in enumerate(EPOCHS):
                o, parts = selectivity_table(epoch_rate(c, win[ep]), typ, mask, rng, test)
                row[f"p_{ep}"], row[f"pref_{ep}"], row[f"sel_{ep}"] = o["p"][0], o["pref"][0], o["sel"][0]
                sp[ep] = parts
                if timecourse and parts[3] is not None:
                    rr, rl = parts[3]
                    d = (c[0, rr].mean(0) - c[0, rl].mean(0)) / BIN
                    tc[e] = smooth(d * o["pref"][0], 20)
            rows.append(row)
            splits.append(sp)
            tcs.append(tc)
    df = pd.DataFrame(rows)
    if timecourse:
        return df, splits, np.stack(tcs)
    return df, splits
