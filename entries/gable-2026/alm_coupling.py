"""Loading and population-coupling measures for the reanalysis of DANDI:000010 in Gable et al. (2026).

Gable, Newman, Young, Scheib, Bliese, Miller & Kerlin (2026), "Tuft Dendrite Spikes Are
Accompanied by Selective Input From Distinct Functional Networks", J Neurosci,
doi:10.1523/jneurosci.0974-26.2026, reanalyse the ALM silicon-probe recordings of Li et al. (2015)
for Figure S4 and Table 5. This module streams those recordings from DANDI:000010 (pinned below)
and computes the Figure S4 measures.

Where each parameter comes from. "E1" to "E8" and "O1" to "O5" are the method items and the open
details of the opening comment of claims/gable-2026.yaml, which cite the paper (Methods,
"Secondary analysis of electrophysiology dataset", called SA here; "Population coupling";
"Statistics") and the code at github.com/kerlin-lab/Gable_2026, commit 688e662.

- MIN_UNITS = 18 and MIN_RATE = 0.5 Hz: E1, SA "only sessions that contained at least 18 units with
  a session-wide firing rate >0.5 Hz".
- Units: E2, SA "Only high-quality units, as labeled in the original dataset" (the `quality` column).
- Photostimulation trials excluded: E3, SA "Trials with photostimulation were excluded".
- BIN = 5 ms, Gaussian sigma 2 bins with a 4-bin (20 ms) radius: E4, SA "counting spikes in 5 ms bins
  and smoothed with a Gaussian filter (sigma = 2 bins; 20 ms radius)". Smoothing within each trial's
  window is O4, a standard choice.
- Window from sample onset to GO + 2 s: E4, SA "between the tactile stimulus onset and 2 s after the
  GO signal". Trials whose window runs past the end of the units' observation interval would hold
  missing values and are dropped, as the code drops every trial holding a NaN (E3). The kept
  trials share the shortest of their windows, from sample onset (O5, the standard choice the
  claims file names).
- TSA, the trial-type mean subtracted from each trial: E5, SA "TSA was calculated as described for
  synaptic imaging data"; Methods, Activity extraction, "the trial-averaged activity for each
  trial-type (CL, CR, IR, and IL) was subtracted from activity on corresponding trials".
- Coupling: E6, Pearson correlation of a neuron's flattened TSA with the summed TSA of the other
  neurons of its session; 7 bins at the k/7 percentiles of the pooled values, a value equal to an
  edge in the lower bin.
- Pairs: E7, every pair of neurons within a session, Pearson correlation of their flattened TSA.
- Test: E8, sessions drawn with replacement, independent draws for same- and different-range
  pairs, a draw kept only when its pool holds at least the observed number of pairs, 10,000 kept
  draws, one-tailed add-one p-value, Holm across the 7 bins.
- Readings run, every combination: O1 (which units of a selected session), O2 (which firing rate),
  O3 (trials outside CL, CR, IL, IR), and two details taken here under protocol step 1.6:
  GENOTYPE (whether the Ai32 crosses count as Sim1_KJ18-Cre and Tlx_PL56-Cre mice) and PHOTOSTIM
  (whether sessions that hold no photostimulation record are used). See READINGS.
- D: the files hold some units twice (identical spike times, one copy labelled PT or IT and the
  other Pyr), and one session holds two further pairs that share nearly all their spikes (more than
  NEAR_DUP of the smaller unit's spikes within 0.5 ms of the other's). Reading "a" counts each once,
  as the protocol asks for recordings deposited more than once (author step 1.2), leaving out the
  copy with fewer spikes of a near pair; "b" takes the units as deposited, as the paper may have.
"""
from __future__ import annotations

import itertools
import json
import urllib.request
import warnings
from dataclasses import dataclass, field

import h5py
import numpy as np
import pandas as pd
import remfile
from scipy.ndimage import gaussian_filter1d

DANDISET = "000010"
VERSION = "0.220126.1905"
API = "https://api.dandiarchive.org/api"

MIN_UNITS = 18
MIN_RATE = 0.5
BIN = 0.005
SIGMA_BINS = 2
RADIUS_BINS = 4
POST_GO = 2.0
N_SLICES = 7
N_BOOT = 10_000
NEAR_DUP = 0.9   # share of coincident spikes (0.5 ms) above which two units count as one

# The two Cre lines the paper names (SA), as the files spell them.
LINES = {"sim1-cre": "Sim1_KJ18-Cre", "tlx-cre": "Tlx_PL56-Cre"}

READINGS = {
    "D": {"a": "each unit counted once (exact duplicate units left out; protocol, author step 1.2)",
          "b": "units as deposited, duplicates included"},
    "O1": {"a": "all units of a selected session", "b": "only the units above 0.5 Hz"},
    "O2": {"a": "rate over the whole recording (spikes over the summed observation intervals)",
           "b": "rate within the sample-to-GO+2 s windows of the included trials"},
    "O3": {"a": "only CL, CR, IL, IR trials without early licks (no-response and early-lick trials out)",
           "b": "every trial with a response window, early-lick trials in their CL, CR, IL, IR type and "
                "no-response trials as their own types (left and right)"},
    "G": {"a": "Cre-only mice and Ai32 (ChR2) crosses of both lines",
          "b": "Cre-only mice"},
    "P": {"a": "sessions without any photostimulation record used, taken to have none",
          "b": "sessions without any photostimulation record left out"},
}


def all_readings():
    keys = list(READINGS)
    return [dict(zip(keys, v)) for v in itertools.product(*[list(READINGS[k]) for k in keys])]


def reading_label(r):
    return " ".join(f"{k}{r[k]}" for k in READINGS)


def list_assets():
    """Every asset of the pinned version (path, asset_id, size)."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=400"
    out = []
    while url:
        with urllib.request.urlopen(url) as r:
            d = json.load(r)
        out += [{"path": a["path"], "asset_id": a["asset_id"], "size": a["size"]} for a in d["results"]]
        url = d["next"]
    return out


def asset_url(asset_id):
    return f"{API}/assets/{asset_id}/download/"


def _open(asset_id):
    import pynwb
    h5 = h5py.File(remfile.File(asset_url(asset_id)), "r")
    io = pynwb.NWBHDF5IO(file=h5, load_namespaces=True)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        nwb = io.read()
    return io, nwb


def _dec(x):
    return x.decode() if isinstance(x, bytes) else x


def read_header(asset):
    """Subject, trial and unit metadata of one file, and its exact duplicate units (read with h5py).

    Two units are exact duplicates when their spike-time arrays are identical."""
    f = h5py.File(remfile.File(asset_url(asset["asset_id"])), "r")
    s = f["general/subject"]
    tr = f["intervals/trials"]
    u = f["units"]
    st = np.asarray(u["spike_times"][:])
    idx = np.asarray(u["spike_times_index"][:])
    trains = np.split(st, idx[:-1])
    ct = np.array([_dec(q) for q in u["cell_type"][:]])
    dups = _exact_duplicates(trains)
    h = {
        "path": asset["path"], "asset_id": asset["asset_id"],
        "subject": _dec(s["subject_id"][()]), "genotype": _dec(s["genotype"][()]),
        "strain": _dec(s["description"][()]), "sex": _dec(s["sex"][()]),
        "date": asset["path"].split("_ses-")[1][:8],
        "n_trials": len(tr["id"]), "n_units": len(u["id"]),
        "quality": pd.Series([_dec(q) for q in u["quality"][:]]).value_counts().to_dict(),
        "cell_type": pd.Series(ct).value_counts().to_dict(),
        "events": sorted(f["acquisition/BehavioralEvents"].keys()),
        "ogen_sites": sorted(f["general/optogenetics"].keys()) if "optogenetics" in f["general"] else [],
        "stimulus": sorted(f["stimulus/presentation"].keys()),
        "task": pd.Series([_dec(q) for q in tr["task"][:]]).value_counts().to_dict(),
        "experiment_description": _dec(f["general/experiment_description"][()]),
        "trial_start": np.asarray(tr["start_time"][:]),
        "trial_columns": sorted(tr.keys()),
        "duplicate_pairs": [(int(i), int(j), ct[i], ct[j], len(trains[i])) for i, j in dups],
        "tagged": int(np.isin(ct, ["PT", "IT"]).sum()),
    }
    f.close()
    return h


def _exact_duplicates(trains):
    """Pairs (i, j), i < j, of units whose spike-time arrays are identical."""
    seen = {}
    pairs = []
    for i, t in enumerate(trains):
        key = (len(t), t[:5].tobytes(), t[-5:].tobytes())
        for j in seen.get(key, []):
            if np.array_equal(trains[j], t):
                pairs.append((j, i))
        seen.setdefault(key, []).append(i)
    return pairs


def duplicate_drop(trains, cell_type):
    """Units to leave out so that each exact duplicate is counted once: of each identical pair,
    the one labelled Pyr when the other carries a tag (PT, IT), otherwise the later one."""
    drop = set()
    for i, j in _exact_duplicates(trains):
        if cell_type[i] == "Pyr" and cell_type[j] != "Pyr":
            drop.add(i)
        else:
            drop.add(j)
    return np.array(sorted(drop), dtype=int)


@dataclass
class Session:
    path: str
    subject: str
    genotype: str
    date: str
    trials: pd.DataFrame          # one row per trial with events (sample, delay, go)
    spikes: list                  # spike times per unit, seconds
    unit_ids: np.ndarray
    quality: np.ndarray
    cell_type: np.ndarray
    obs: np.ndarray               # observation intervals shared by the units (checked)
    obs_shared: bool
    has_photostim_record: bool
    n_trials_table: int
    extra: dict = field(default_factory=dict)

    @property
    def key(self):
        return f"{self.subject}_{self.date}" + (f"_{self.extra['obj']}" if self.extra.get("obj") else "")


def read_session(asset):
    """Trials with their events, photostim flags, unit spike times and observation intervals."""
    io, nwb = _open(asset["asset_id"])
    tr = nwb.trials
    st = np.asarray(tr["start_time"][:]); sp = np.asarray(tr["stop_time"][:])
    be = nwb.acquisition["BehavioralEvents"].time_series
    ev = {k: np.asarray(be[k].timestamps[:]) for k in ("sample", "delay", "go")}
    j = np.searchsorted(st, ev["sample"], side="right") - 1
    assert np.all((ev["sample"] >= st[j]) & (ev["sample"] <= sp[j])) and len(set(j)) == len(j)
    df = pd.DataFrame({
        "trial": j, "start": st[j], "stop": sp[j], "sample": ev["sample"], "delay": ev["delay"], "go": ev["go"],
        "outcome": [_dec(x) for x in np.asarray(tr["outcome"][:])[j]],
        "instruction": [_dec(x) for x in np.asarray(tr["trial_instruction"][:])[j]],
        "early_lick": [_dec(x) for x in np.asarray(tr["early_lick"][:])[j]],
    })
    has_ps = "photostim_start_time" in be
    df["photostim"] = False
    # trials of the trials table without sample, delay and GO events: outcome, early lick, photostim
    no_ev = np.setdiff1d(np.arange(len(st)), j)
    oc_all = np.array([_dec(x) for x in np.asarray(tr["outcome"][:])])
    el_all = np.array([_dec(x) for x in np.asarray(tr["early_lick"][:])])
    noevent = {"trials": int(len(no_ev)), "outcome": pd.Series(oc_all[no_ev]).value_counts().to_dict(),
               "early_lick": pd.Series(el_all[no_ev]).value_counts().to_dict(), "photostim": 0}
    if has_ps:
        t0 = np.asarray(be["photostim_start_time"].timestamps[:])
        k = np.searchsorted(df["start"].to_numpy(), t0, side="right") - 1
        inside = (k >= 0) & (t0 <= df["stop"].to_numpy()[np.clip(k, 0, None)])
        df.loc[k[inside], "photostim"] = True
        df.attrs["photostim_outside_trials"] = int((~inside).sum())
        kt = np.searchsorted(st, t0, side="right") - 1
        noevent["photostim"] = int(np.isin(kt, no_ev).sum())
    u = nwb.units
    n = len(u)
    spikes = [np.asarray(u.get_unit_spike_times(i)) for i in range(n)]
    obs = [np.asarray(u["obs_intervals"][i]) for i in range(n)]
    shared = all(o.shape == obs[0].shape and np.allclose(o, obs[0]) for o in obs)
    o0 = obs[0]
    # observation interval of each event trial
    m = np.searchsorted(o0[:, 0], df["sample"].to_numpy(), side="right") - 1
    ok = (m >= 0) & (df["sample"].to_numpy() <= o0[np.clip(m, 0, None), 1])
    df["obs_start"] = np.where(ok, o0[np.clip(m, 0, None), 0], np.nan)
    df["obs_end"] = np.where(ok, o0[np.clip(m, 0, None), 1], np.nan)
    df["type"] = _types(df)
    obj = asset["path"].split("_obj-")[1].split("_")[0] if "_obj-" in asset["path"] else ""
    s = Session(path=asset["path"], subject=nwb.subject.subject_id, genotype=nwb.subject.genotype,
                date=asset["path"].split("_ses-")[1][:8], trials=df, spikes=spikes,
                unit_ids=np.asarray(u.id[:]), quality=np.array([_dec(q) for q in u["quality"][:]]),
                cell_type=np.array([_dec(q) for q in u["cell_type"][:]]), obs=o0, obs_shared=shared,
                has_photostim_record=has_ps, n_trials_table=len(st), extra={"obj": obj, "noevent": noevent})
    io.close()
    return s


def _types(df):
    """CL, CR, IL, IR from the instruction and the outcome; no-response trials as NL and NR."""
    side = df["instruction"].map({"left": "L", "right": "R"})
    oc = df["outcome"].map({"hit": "C", "miss": "I", "ignore": "N"})
    return (oc + side).where(side.notna() & oc.notna(), None)


def line_of(genotype):
    for k, v in LINES.items():
        if k in genotype:
            return v
    return None


def is_cross(genotype):
    return "chr2" in genotype.lower()


def trial_mask(s, o3):
    """Trials used under reading O3 (photostim and window filters are applied in window_trials)."""
    t = s.trials
    if o3 == "a":
        return t["type"].isin(["CL", "CR", "IL", "IR"]).to_numpy() & (t["early_lick"] == "no early").to_numpy()
    return t["type"].notna().to_numpy()


def window_trials(s, o3, keep_photostim=False):
    """Trials kept for the activity arrays: the O3 set, no photostimulation, the whole window observed.

    keep_photostim keeps the photostimulation trials (a check of their effect, not a reading).
    Returns the trial rows and the common window length in bins (O5)."""
    t = s.trials
    m = trial_mask(s, o3) & (np.ones(len(t), bool) if keep_photostim else ~t["photostim"].to_numpy())
    end = (t["go"] + POST_GO).to_numpy()
    m_obs = m & (end <= t["obs_end"].to_numpy()) & (t["sample"] >= t["obs_start"]).to_numpy()
    kept = t[m_obs]
    L = int(np.floor(((kept["go"] + POST_GO) - kept["sample"]).min() / BIN + 1e-9)) if len(kept) else 0
    info = {"o3_trials": int(m.sum() + (trial_mask(s, o3) & t["photostim"].to_numpy()).sum()),
            "photostim_dropped": int((trial_mask(s, o3) & t["photostim"].to_numpy()).sum()),
            "unobserved_dropped": int(m.sum() - m_obs.sum()), "kept": int(m_obs.sum()), "bins": L}
    return kept, L, info


def counts(s, kept, L):
    """Spike counts, units x trials x bins of 5 ms from sample onset."""
    edges0 = kept["sample"].to_numpy()
    out = np.zeros((len(s.spikes), len(kept), L), dtype=np.float32)
    rel = np.arange(L + 1) * BIN
    for i, sp in enumerate(s.spikes):
        for k, t0 in enumerate(edges0):
            a, b = np.searchsorted(sp, [t0, t0 + L * BIN])
            if b > a:
                out[i, k] = np.histogram(sp[a:b] - t0, bins=rel)[0]
    return out


def smooth(x):
    """Gaussian, sigma 2 bins, radius 4 bins (truncate = radius / sigma), within each trial (O4)."""
    return gaussian_filter1d(x, sigma=SIGMA_BINS, axis=-1, truncate=RADIUS_BINS / SIGMA_BINS, mode="constant")


def tsa(x, types):
    """Subtract each trial type's mean over its trials (E5)."""
    y = x.copy()
    for t in np.unique(types):
        m = types == t
        y[:, m] -= x[:, m].mean(axis=1, keepdims=True)
    return y


def whole_rates(s):
    """Spikes over the summed observation intervals, per unit (O2 a)."""
    dur = float(np.sum(s.obs[:, 1] - s.obs[:, 0]))
    return np.array([len(x) for x in s.spikes]) / dur, dur


def window_rates(c):
    """Mean rate in the windows of the kept trials, from the counts (O2 b)."""
    return c.sum(axis=(1, 2)) / (c.shape[1] * c.shape[2] * BIN)


def coupling_and_pairs(T):
    """Population coupling of each unit and the pairwise correlation matrix, from TSA (E6, E7).

    T: units x trials x bins. Units with no variance are returned with NaN."""
    F = T.reshape(T.shape[0], -1).astype(np.float64)
    tot = F.sum(axis=0)
    coup = np.full(F.shape[0], np.nan)
    for i in range(F.shape[0]):
        a = F[i]; b = tot - a
        if a.std() > 0 and b.std() > 0:
            coup[i] = np.corrcoef(a, b)[0, 1]
    with np.errstate(invalid="ignore", divide="ignore"):
        C = np.corrcoef(F)
    return coup, C


def bin_edges(values):
    return np.percentile(values, [100 * k / N_SLICES for k in range(1, N_SLICES)])


def assign_bins(values, edges):
    """Bin 0..6; a value equal to an edge goes to the lower bin."""
    return np.searchsorted(edges, values, side="left")


def pair_tables(sessions_bins, sessions_C):
    """Per session and bin, the sum and count of same-range and different-range pair correlations.

    A pair is same-range for bin k when both units are in k, and different-range for bin k when
    one is in k and the other is not (so a different-range pair is counted in two bins)."""
    S = len(sessions_bins)
    ss = np.zeros((S, N_SLICES)); sc = np.zeros((S, N_SLICES), int)
    ds = np.zeros((S, N_SLICES)); dc = np.zeros((S, N_SLICES), int)
    for si, (b, C) in enumerate(zip(sessions_bins, sessions_C)):
        n = len(b)
        iu, ju = np.triu_indices(n, 1)
        r = C[iu, ju]
        for k in range(N_SLICES):
            same = (b[iu] == k) & (b[ju] == k)
            diff = ((b[iu] == k) ^ (b[ju] == k))
            ss[si, k] = r[same].sum(); sc[si, k] = same.sum()
            ds[si, k] = r[diff].sum(); dc[si, k] = diff.sum()
    return ss, sc, ds, dc


def _boot_means(sums, cnts, rng, n_boot=N_BOOT, batch=4000):
    """Session bootstrap of the pooled mean, keeping draws that hold at least the observed pairs."""
    S = len(sums)
    need = cnts.sum()
    kept = []
    drawn = 0
    while sum(len(k) for k in kept) < n_boot:
        idx = rng.integers(0, S, size=(batch, S))
        c = cnts[idx].sum(axis=1)
        sm = sums[idx].sum(axis=1)
        drawn += batch
        ok = (c >= need) & (c > 0)
        kept.append(sm[ok] / c[ok])
    allk = np.concatenate(kept)
    return allk[:n_boot], len(allk) / drawn


def holm(p):
    p = np.asarray(p, float)
    order = np.argsort(p)
    m = len(p)
    adj = np.empty(m)
    run = 0.0
    for r, i in enumerate(order):
        run = max(run, (m - r) * p[i])
        adj[i] = min(run, 1.0)
    return adj


def bootstrap_test(ss, sc, ds, dc, rng):
    """E8 for the 7 bins: mean difference of the draws, one-tailed add-one p, Holm across bins."""
    rows = []
    for k in range(N_SLICES):
        a, acc_a = _boot_means(ss[:, k], sc[:, k], rng)
        b, acc_b = _boot_means(ds[:, k], dc[:, k], rng)
        d = a - b
        p = (np.sum(d <= 0) + 1) / (len(d) + 1)
        rows.append({"bin": k + 1, "same_pairs": int(sc[:, k].sum()), "diff_pairs": int(dc[:, k].sum()),
                     "same_mean": ss[:, k].sum() / max(sc[:, k].sum(), 1),
                     "diff_mean": ds[:, k].sum() / max(dc[:, k].sum(), 1),
                     "mean_diff": float(d.mean()), "p_raw": float(p),
                     "accept_rate_same": acc_a, "accept_rate_diff": acc_b})
    df = pd.DataFrame(rows)
    df["p_holm"] = holm(df["p_raw"])
    return df


BIN_LABELS = ["0.00-14.29%", "14.29-28.57%", "28.57-42.86%", "42.86-57.14%",
              "57.14-71.43%", "71.43-85.71%", "85.71-100.00%"]


# ---------------------------------------------------------------------------------------------
# Session summaries and readings
#
# Each session is reduced as it loads to what the readings need: for each O3 reading, the
# covariance matrix of the units' flattened TSA (from which the coupling of a unit within any
# subset of units, and every pair correlation, follow exactly), the window rates and the trial
# counts. The spike times are then let go.

def coupling_from_cov(S, units):
    """Coupling of each unit in `units` with the sum of the others in `units`, from the covariance."""
    U = np.asarray(units)
    sub = S[np.ix_(U, U)]
    tot_row = sub.sum(axis=1)
    tot = sub.sum()
    out = np.full(len(U), np.nan)
    for a in range(len(U)):
        cov_ab = tot_row[a] - sub[a, a]
        var_b = tot - 2 * tot_row[a] + sub[a, a]
        if sub[a, a] > 0 and var_b > 0:
            out[a] = cov_ab / np.sqrt(sub[a, a] * var_b)
    return out


def corr_from_cov(S, units):
    U = np.asarray(units)
    sub = S[np.ix_(U, U)]
    d = np.sqrt(np.diag(sub))
    with np.errstate(invalid="ignore", divide="ignore"):
        return sub / np.outer(d, d)


def summarize(s, decode_windows=None):
    """Reduce one session to the per-reading quantities (see above)."""
    out = {"key": s.key, "subject": s.subject, "genotype": s.genotype, "line": line_of(s.genotype),
           "cross": is_cross(s.genotype), "date": s.date, "path": s.path,
           "has_photostim_record": s.has_photostim_record, "n_units": len(s.spikes),
           "quality": dict(zip(*np.unique(s.quality, return_counts=True))),
           "obs_shared": s.obs_shared, "n_trials_table": s.n_trials_table, "n_event_trials": len(s.trials),
           "n_photostim": int(s.trials["photostim"].sum()),
           "types": s.trials["type"].value_counts(dropna=False).to_dict(),
           "early": int((s.trials["early_lick"] == "early").sum())}
    out["dup_exact"] = duplicate_drop(s.spikes, s.cell_type)
    out["noevent"] = s.extra["noevent"]
    out["cell_type"] = s.cell_type
    out["whole_rate"], out["obs_duration"] = whole_rates(s)
    n_out = 0
    for sp in s.spikes:
        k = np.searchsorted(s.obs[:, 0], sp, side="right") - 1
        n_out += int(np.sum((k < 0) | (sp > s.obs[np.clip(k, 0, None), 1])))
    out["spikes_outside_obs"] = n_out
    for o3 in ("a", "b", "a_ps"):
        if o3 == "a_ps" and not s.has_photostim_record:
            continue
        kept, L, info = window_trials(s, o3[0], keep_photostim=(o3 == "a_ps"))
        c = counts(s, kept, L)
        x = smooth(c)
        T = tsa(x, kept["type"].to_numpy())
        F = T.reshape(T.shape[0], -1).astype(np.float64)
        out[f"cov_{o3}"] = np.cov(F)
        out[f"window_rate_{o3}"] = window_rates(c)
        out[f"info_{o3}"] = info
        out[f"types_{o3}"] = kept["type"].value_counts().to_dict()
        del c, x, T, F
    t = s.trials
    if decode_windows is not None:
        # population counts in windows from sample onset, for the clock check
        X = np.zeros((len(t), len(s.spikes), len(decode_windows)))
        for i, sp in enumerate(s.spikes):
            for w, (a, b) in enumerate(decode_windows):
                lo = np.searchsorted(sp, t["sample"].to_numpy() + a)
                hi = np.searchsorted(sp, t["sample"].to_numpy() + b)
                X[:, i, w] = hi - lo
        out["decode_X"] = X
        out["decode_y"] = t["instruction"].to_numpy()
        out["decode_ok"] = (t["type"].isin(["CL", "CR", "IL", "IR"]) & ~t["photostim"]).to_numpy()
    # near-identical units: share of spikes with a partner spike within 0.5 ms
    n = len(s.spikes)
    co = np.zeros((n, n))
    for i in range(n):
        for j in range(i + 1, n):
            a, b = s.spikes[i], s.spikes[j]
            if len(a) == 0 or len(b) == 0:
                continue
            short, long_ = (a, b) if len(a) <= len(b) else (b, a)
            k = np.searchsorted(long_, short)
            d = np.minimum(np.abs(short - long_[np.clip(k - 1, 0, len(long_) - 1)]),
                           np.abs(short - long_[np.clip(k, 0, len(long_) - 1)]))
            co[i, j] = co[j, i] = np.mean(d <= 0.0005)
    out["coincidence"] = co
    # near duplicates: pairs beyond NEAR_DUP that are not exact copies; the copy with fewer spikes goes
    near = set()
    out["near_dup_pairs"] = []
    for i, j in zip(*np.nonzero(np.triu(co, 1) > NEAR_DUP)):
        if i in out["dup_exact"] or j in out["dup_exact"]:
            continue
        ni, nj = len(s.spikes[i]), len(s.spikes[j])
        near.add(int(j) if nj <= ni else int(i))
        out["near_dup_pairs"].append((int(i), int(j), s.cell_type[i], s.cell_type[j], ni, nj, float(co[i, j])))
    out["dup_drop"] = np.array(sorted(set(out["dup_exact"].tolist()) | near), dtype=int)
    return out


def select(summaries, r):
    """Sessions and units under reading r. Returns a list of (summary, units) and the dropped counts."""
    chosen = []
    for sm in summaries:
        if sm["line"] is None:
            continue
        if r["G"] == "b" and sm["cross"]:
            continue
        if r["P"] == "b" and not sm["has_photostim_record"]:
            continue
        rate = sm["whole_rate"] if r["O2"] == "a" else sm[f"window_rate_{r['O3']}"]
        pool = np.arange(sm["n_units"])
        if r["D"] == "a":
            pool = np.setdiff1d(pool, sm["dup_drop"])
        above = pool[rate[pool] > MIN_RATE]
        if len(above) < MIN_UNITS:
            continue
        units = pool if r["O1"] == "a" else above
        chosen.append((sm, units))
    return chosen


def reading_result(summaries, r, cov_key=None, chosen=None):
    """Selection, coupling, bins and pair tables under one reading.

    cov_key names another covariance (as "cov_a_ps", photostimulation trials kept) where a session
    has it; a check, not a reading. chosen, a list of (summary, units) as select returns, replaces
    the selection (a check that holds the sessions fixed, not a reading)."""
    def cov(sm):
        return sm[cov_key] if cov_key and cov_key in sm else sm[f"cov_{r['O3']}"]
    if chosen is None:
        chosen = select(summaries, r)
    coups, kept_units = [], []
    no_var = 0
    for sm, units in chosen:
        S = cov(sm)
        c = coupling_from_cov(S, units)
        good = ~np.isnan(c)
        no_var += int((~good).sum())
        # coupling recomputed without units that have no variance (they add nothing to the sum)
        u2 = units[good]
        c2 = coupling_from_cov(S, u2)
        coups.append(c2); kept_units.append(u2)
    allc = np.concatenate(coups) if coups else np.array([])
    edges = bin_edges(allc) if len(allc) else None
    bins = [assign_bins(c, edges) for c in coups]
    Cs = [corr_from_cov(cov(sm), u) for (sm, _), u in zip(chosen, kept_units)]
    ss, sc, ds, dc = pair_tables(bins, Cs) if chosen else (None,) * 4
    mice = {}
    for sm, _ in chosen:
        mice.setdefault(sm["line"], set()).add(sm["subject"])
    return {"reading": r, "label": reading_label(r), "sessions": [sm["key"] for sm, _ in chosen],
            "n_sessions": len(chosen), "mice": {k: sorted(v) for k, v in mice.items()},
            "n_mice": sum(len(v) for v in mice.values()), "n_units": int(sum(len(u) for u in kept_units)),
            "no_variance_units": no_var, "couplings": allc, "edges": edges,
            "tables": (ss, sc, ds, dc), "bins": bins, "units": kept_units,
            "same_pairs": int(sc.sum()) if chosen else 0, "diff_pairs": int(dc.sum()) if chosen else 0}


def open_path(path):
    """Stream one file of the pinned version, by its path in the dandiset, with h5py."""
    a = next(x for x in list_assets() if x["path"] == path)
    return h5py.File(remfile.File(asset_url(a["asset_id"])), "r")
