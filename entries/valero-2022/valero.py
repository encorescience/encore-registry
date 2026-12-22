"""Loading and measures for Valero, Zutshi, Yoon & Buzsaki (2022) on DANDI:000568.

The data are streamed from the archive at the pinned version (VERSION). Where a parameter comes from:

- claims: the claims file, claims/valero-2022.yaml (its criteria and the method choices of its header). Its header
  was amended on 2026-12-03 to follow the supplement (cell types, place-field rule, high light-responsive cells,
  theta phase reference).
- suppl: the paper's Materials and Methods in the supplement (paper/10.1126-science.abm1891.txt), cited by
  section.
- code: getuLEDResponse.m of the lab's HippoCookBook at commit 0cbded3 (cited by the claims file).
- standard: a standard choice for a detail that cannot change a result.
"""
from __future__ import annotations

import warnings

import numpy as np
import pandas as pd
import h5py
import remfile
import requests
from scipy import ndimage, signal, stats

DANDISET = "000568"
VERSION = "0.261203.0131"
API = "https://api.dandiarchive.org/api"

FS_LFP = 1250.0
TRACK_CM = 110.0
N_BINS = 50                # claims header: 2.2 cm bins, 50 over 110 cm (suppl, Place field analysis)
SMOOTH_BINS = 2            # claims header and suppl ("smoothing size: 2 bins")
MIN_SPEED = 1.0            # suppl, Place field analysis: "epochs when the animal's speed was > 1 cm/s"
PULSE_WIN = 0.020          # claims header: light windows 0 to 20 ms after onset; control 20 ms before
MIN_PULSES = 1000          # claims header: uLEDs with at least 1000 pulses are tested
MIN_PULSE_DUR = 0.015      # pulses shorter than this are left out (an exclusion of odd entries, a stated choice)
GRID_DT = 0.001            # standard: 1 ms time grid for occupancy

# The epochs of the paper's design (suppl, Fig. S7D); the CNO and DMSO halves of fCamk3 and fCamk5 are not used.
FIRST_HALF = ("BaselinePre", "PreStim", "Maze", "PostStim", "BaselinePost", "PostStim and BaselinePost")


def _s(x):
    return x.decode() if isinstance(x, bytes) else x


def assets() -> pd.DataFrame:
    """Every NWB asset of the pinned version, with its subject and session."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=200"
    rows = []
    while url:
        page = requests.get(url, timeout=60).json()
        rows += page["results"]
        url = page.get("next")
    df = pd.DataFrame([{"path": a["path"], "asset_id": a["asset_id"], "size": a["size"]} for a in rows])
    df = df[df.path.str.endswith(".nwb")].copy()
    df["raw"] = df.path.str.contains("raw_ecephys")
    df["subject"] = df.path.str.extract(r"sub-([^/]+)/")[0]
    df["session"] = df.path.str.extract(r"_ses-([^_]+?)(?:-raw)?_")[0]
    return df.sort_values("path").reset_index(drop=True)


def open_asset(asset_id: str) -> h5py.File:
    url = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60).url
    return h5py.File(remfile.File(url), "r")


def _table(g, cols):
    return pd.DataFrame({c: [_s(v) for v in g[c][:]] if g[c].dtype == object else g[c][:] for c in cols if c in g})


class Session:
    """What the analyses use from one processed file (not the raw-ecephys file)."""

    def __init__(self, asset_id: str, name: str):
        self.asset_id, self.name = asset_id, name
        f = open_asset(asset_id)
        self.subject = _s(f["general/subject/subject_id"][()])
        el = f["general/extracellular_ephys/electrodes"]
        # rel_y grows towards the brain surface: the sharp wave turns negative at the deepest sites (stratum radiatum)
        self.electrodes = pd.DataFrame({"rel_y": el["rel_y"][:] if "rel_y" in el else np.nan,
                                        "shank": [_s(v) for v in el["group_name"][:]]})
        ep = f["intervals/epochs"]
        self.epochs = _table(ep, ["start_time", "stop_time", "behavioral_paradigm", "manipulation", "environment"])
        u = f["units"]
        idx = u["spike_times_index"][:]
        st = u["spike_times"][:]
        self.spikes = [np.sort(st[a:b]) for a, b in zip(np.r_[0, idx[:-1]], idx)]
        n = len(idx)
        self.units = pd.DataFrame({"unit": np.arange(n)})
        for c in ["cell_type", "light_driven", "shank", "on_non_stimulated_shank", "unit_id"]:
            if c in u:
                self.units[c] = [_s(v) for v in u[c][:]]
        self.light_response_test = u["light_response_test"][:, :12] if "light_response_test" in u else None
        self.has_pulses = "uled_pulses" in f["intervals"]
        if self.has_pulses:
            p = f["intervals/uled_pulses"]
            self.pulses_all = _table(p, ["start_time", "stop_time", "code", "shank", "in_ripple", "theta_phase"])
            # Pulses shorter than 15 ms are left out of every analysis (the paper's pulses last 20 ms); they are
            # few in most sessions and a burst of sub-millisecond entries in fCamk1 sess16 (see the notebook).
            dur = self.pulses_all.stop_time - self.pulses_all.start_time
            self.pulses = self.pulses_all[dur >= MIN_PULSE_DUR].reset_index(drop=True)
            self.pulses_desc = _s(p.attrs.get("description", ""))
        self.has_trials = "trials" in f["intervals"]
        if self.has_trials:
            self.trials = _table(f["intervals/trials"], ["start_time", "stop_time", "stimulated", "visited_arm",
                                                         "block", "recording"])
        b = f["processing/behavior"]
        if "LinearMazePositionTracking" in b and "SpatialSeriesLinearized" in b["LinearMazePositionTracking"]:
            lin = b["LinearMazePositionTracking/SpatialSeriesLinearized"]
            conv = lin["data"].attrs["conversion"]
            self.pos_x = lin["data"][:] * conv * 100.0  # cm
            ts = lin["timestamps"] if "timestamps" in lin else b["LinearMazePositionTracking/SpatialSeriesRaw/timestamps"]
            self.pos_t = ts[:]
        else:
            self.pos_x = self.pos_t = None
        e = f["processing/ecephys"]
        self.ripples = (_table(e["ripples"], ["start_time", "stop_time", "peak_time"]).sort_values("start_time")
                        .reset_index(drop=True) if "ripples" in e else None)
        self.ripple_desc = _s(e["ripples"].attrs.get("description", "")) if "ripples" in e else ""
        self.states = _table(b["SleepStates"], ["start_time", "stop_time", "label"]) if "SleepStates" in b else None
        self.lfp_shape = e["LFP/ElectricalSeriesLFP/data"].shape
        f.close()

    # --- epochs -----------------------------------------------------------------------------------------------
    def intervals(self, *paradigms) -> np.ndarray:
        m = self.epochs.behavioral_paradigm.isin(paradigms) if "behavioral_paradigm" in self.epochs else []
        return self.epochs.loc[m, ["start_time", "stop_time"]].to_numpy()

    def first_epoch(self) -> np.ndarray:
        return self.epochs[["start_time", "stop_time"]].to_numpy()[:1]

    def uses_uled_protocol(self) -> bool:
        return "manipulation" in self.epochs and self.epochs.manipulation.astype(str).str.contains("uLED").any()

    def pyramidal(self, rule: str = "header") -> np.ndarray:
        """Putative pyramidal cells. "header" (claims header): the deposited CellExplorer type (the paper's
        classification, fig. S4A), and only where no type is deposited a rate in the first epoch below 5 Hz.
        "deposited": the deposited type only. "rate<5Hz": the rate rule for every unit."""
        if rule == "header":
            rule = "deposited" if "cell_type" in self.units else "rate<5Hz"
        if rule == "deposited":
            if "cell_type" not in self.units:
                return np.zeros(len(self.units), bool)
            return (self.units.cell_type == "Pyramidal Cell").to_numpy()
        return rates_in(self.spikes, self.first_epoch()) < 5.0


def in_intervals(t: np.ndarray, iv: np.ndarray) -> np.ndarray:
    m = np.zeros(len(t), bool)
    for a, b in iv:
        m |= (t >= a) & (t < b)
    return m


def rates_in(spikes, iv) -> np.ndarray:
    dur = float(np.sum(iv[:, 1] - iv[:, 0]))
    return np.array([in_intervals(s, iv).sum() / dur for s in spikes])


# --- light-response test (code: getuLEDResponse.m, the three-way test) ---------------------------------------
def response_test(spikes, pulses: pd.DataFrame, iv: np.ndarray, rng, n_rep=500, min_pulses=MIN_PULSES):
    """The three-way test of getuLEDResponse.m over the pulses whose onset falls in `iv`.

    For each unit and uLED with at least `min_pulses` pulses: the rate during the pulse (1 ms bins with centres 1 to
    19 ms) is above the 99.9th percentile of a normal fitted to 500 bootstrap rates at random times (drawn from a
    1250 Hz grid over the restricted span, as many as the mean number of pulses per uLED), the 19 bins during
    differ from the 19 bins before (-19 to -1 ms) by a two-sample KS test at p < 0.01, and the mean z-score of the
    bins during, against the bins before, is above 1.96. Returns a dict of arrays (units x 12 uLEDs).
    """
    on = pulses.start_time.to_numpy()
    keep = in_intervals(on, iv)
    on, code = on[keep], pulses.code.to_numpy()[keep].astype(int)
    n_units = len(spikes)
    out = {k: np.full((n_units, 12), np.nan) for k in ["during", "before", "z", "ks_p", "boot_hi", "n"]}
    if len(on) == 0:
        out["driven"] = np.zeros((n_units, 12), bool)
        out["tested"] = np.zeros((n_units, 12), bool)
        return out
    g0 = on.min()
    grid = np.arange(g0, on.max(), 1 / FS_LFP)
    valid = np.where(in_intervals(grid, iv))[0]
    n_boot = int(round(len(on) / len(np.unique(code))))
    # randsample draws without replacement; drawing with replacement here (a standard choice) changes almost
    # nothing, as n_boot is a thousandth of the grid
    draws = valid[rng.integers(0, len(valid), n_rep * n_boot)].reshape(n_rep, n_boot)
    n_code = np.bincount(code, minlength=13)[1:]
    centres = np.arange(-50, 51)
    dur_bins, bef_bins = (centres > 0) & (centres < 20), (centres < 0) & (centres > -20)
    lo_t, hi_t = on.min() - 0.06, on.max() + 0.06

    def below(x, offset):
        # number of spikes before grid[k] + offset, for every grid point k
        k = np.floor((x - g0 - offset) * FS_LFP).astype(np.int64) + 1
        k = k[k < len(grid)]
        return np.cumsum(np.bincount(np.clip(k, 0, None), minlength=len(grid))[:len(grid)])

    for i, s in enumerate(spikes):
        xs = s[(s > g0 - 0.05) & (s < grid[-1] + 0.05)]
        c = below(xs, 0.0195) - below(xs, 0.0005)
        boot = c[draws].sum(1) / (n_boot * 0.019)
        hi = stats.norm.ppf(0.999, boot.mean(), boot.std(ddof=1))
        x = s[(s > lo_t) & (s < hi_t)]
        # spike times relative to every pulse onset within 50.5 ms (pulses of any uLED are at least ~40 ms apart
        # in onset, so the five nearest onsets on each side cover the window)
        j = np.searchsorted(on, x)
        hist = np.zeros((12, len(centres)))
        for k in range(-5, 5):
            jj = j + k
            ok = (jj >= 0) & (jj < len(on))
            rel = x[ok] - on[jj[ok]]
            m = np.abs(rel) < 0.0505
            b = np.rint(rel[m] * 1000).astype(int) + 50
            np.add.at(hist, (code[jj[ok]][m] - 1, b), 1)
        for k in range(12):
            if n_code[k] < min_pulses:   # claims header: "at least 1000 pulses"
                continue
            curve = hist[k] / (n_code[k] * 0.001)
            during, before = curve[dur_bins], curve[bef_bins]
            sdb = before.std(ddof=1)
            z = (during.mean() - before.mean()) / sdb if sdb > 0 else (np.inf if during.mean() > before.mean() else np.nan)
            p = stats.ks_2samp(during, before, method="asymp").pvalue if (during.any() or before.any()) else 1.0
            out["during"][i, k], out["before"][i, k] = during.mean(), before.mean()
            out["z"][i, k], out["ks_p"][i, k], out["boot_hi"][i, k] = z, p, hi
            out["n"][i, k] = n_code[k]
    with np.errstate(invalid="ignore"):
        out["driven"] = (out["during"] > out["boot_hi"]) & (out["ks_p"] < 0.01) & (out["z"] > 1.96)
    out["tested"] = ~np.isnan(out["during"])
    return out


# --- pulse windows ---------------------------------------------------------------------------------------------
def control_onsets(pulses: pd.DataFrame, iv: np.ndarray) -> np.ndarray:
    """Claims header: the 20 ms before each pulse onset of any uLED, kept when no uLED is on in it."""
    on = pulses.start_time.to_numpy()
    off = np.maximum.accumulate(pulses.stop_time.to_numpy())
    prev_off = np.r_[-np.inf, off[:-1]]
    keep = (prev_off <= on - PULSE_WIN) & in_intervals(on, iv)
    return on[keep] - PULSE_WIN


def light_onsets(pulses: pd.DataFrame, codes, iv: np.ndarray) -> np.ndarray:
    on = pulses.start_time.to_numpy()
    m = np.isin(pulses.code.to_numpy(), list(codes)) & in_intervals(on, iv)
    return on[m]


def window_counts(s: np.ndarray, starts: np.ndarray, width=PULSE_WIN) -> np.ndarray:
    return np.searchsorted(s, starts + width) - np.searchsorted(s, starts)


def overlaps(starts: np.ndarray, iv_start: np.ndarray, iv_stop: np.ndarray, width=PULSE_WIN) -> np.ndarray:
    """Whether each window [start, start + width) overlaps one of the sorted, disjoint intervals."""
    j = np.searchsorted(iv_start, starts + width) - 1
    ok = j >= 0
    res = np.zeros(len(starts), bool)
    res[ok] = iv_stop[j[ok]] > starts[ok]
    return res


# --- position, laps and rate maps --------------------------------------------------------------------------------
class TrackMaps:
    """Occupancy and spike counts on the track, per lap, state and 2.2 cm bin.

    Laps are the trials of the Maze epoch; the direction of a lap is its visited_arm. State 0 is control (no uLED on),
    states 1 to 12 are the times inside a pulse of uLED 1 to 12. Times when the speed is not above 1 cm/s (suppl)
    are left out.
    """

    def __init__(self, ses: Session, n_bins: int = N_BINS):
        self.n_bins = n_bins
        maze = ses.intervals("Maze")
        tr = ses.trials
        tr = tr[in_intervals(tr.start_time.to_numpy(), maze)].reset_index(drop=True)
        self.trials = tr
        self.n_laps = len(tr)
        self.direction = tr.visited_arm.to_numpy().astype(int)
        t, x = ses.pos_t, ses.pos_x
        good = np.isfinite(x)
        t, x = t[good], x[good]
        sp = np.abs(np.gradient(ndimage.uniform_filter1d(x, 5), t))  # standard: 5-sample smoothed position
        self._t, self._x, self._sp = t, x, sp
        p = ses.pulses
        self._on = p.start_time.to_numpy()
        self._off = p.stop_time.to_numpy()
        self._offmax = np.maximum.accumulate(self._off)
        self._code = p.code.to_numpy().astype(int)
        lap_parts = []
        for k, (a, b) in enumerate(zip(tr.start_time, tr.stop_time)):
            lap_parts.append(np.arange(a, b, GRID_DT))
        g = np.concatenate(lap_parts) if lap_parts else np.array([])
        lap, b, state, ok = self._label(g)
        self.occ = np.zeros((self.n_laps, 13, n_bins))
        np.add.at(self.occ, (lap[ok], state[ok], b[ok]), GRID_DT)

    def _label(self, t):
        lap = np.searchsorted(self.trials.start_time.to_numpy(), t, side="right") - 1
        inlap = (lap >= 0) & (t < self.trials.stop_time.to_numpy()[np.clip(lap, 0, None)])
        x = np.interp(t, self._t, self._x)
        sp = np.interp(t, self._t, self._sp)
        b = np.clip((x / TRACK_CM * self.n_bins).astype(int), 0, self.n_bins - 1)
        j = np.searchsorted(self._on, t, side="right") - 1
        jj = np.clip(j, 0, None)
        any_on = (j >= 0) & (self._offmax[jj] > t)
        own_on = (j >= 0) & (self._off[jj] > t)
        state = np.where(own_on, self._code[jj], 0)
        # a time inside an earlier, overlapping pulse but not the latest one is neither control nor a clean light time
        ok = inlap & (sp > MIN_SPEED) & ~(any_on & ~own_on)
        return np.clip(lap, 0, None), b, state, ok

    def spike_counts(self, s: np.ndarray) -> np.ndarray:
        lap, b, state, ok = self._label(s)
        c = np.zeros((self.n_laps, 13, self.n_bins))
        np.add.at(c, (lap[ok], state[ok], b[ok]), 1)
        return c

    def map(self, counts, states, laps=None, direction=0, smooth=True):
        """Rate map (Hz) of one direction over the chosen states and laps; NaN where unvisited."""
        m = self.direction == direction
        if laps is not None:
            m &= laps
        occ = self.occ[m][:, states].sum((0, 1))
        cnt = counts[m][:, states].sum((0, 1))
        if smooth:
            occ_s = ndimage.gaussian_filter1d(occ, SMOOTH_BINS, mode="nearest")
            cnt_s = ndimage.gaussian_filter1d(cnt, SMOOTH_BINS, mode="nearest")
        else:
            occ_s, cnt_s = occ, cnt
        with np.errstate(invalid="ignore", divide="ignore"):
            r = cnt_s / occ_s
        r[occ <= 0] = np.nan
        return r


RULES = {
    # claims header (amended), from suppl, Place field analysis: boundaries at 20% of the peak, 8.75 to 75 cm wide,
    # peak at least 3 Hz, spatial coherence above 0.7. The supplement does not say on which map coherence is computed;
    # "Place fields were defined from these rate maps", the smoothed maps of the passage before, so the coherence of
    # the smoothed map is used (an assumption, see the notebook); "header_raw" takes it from the unsmoothed map.
    "header": dict(thr=0.2, min_size=8.75 / (TRACK_CM / N_BINS), max_size=75 / (TRACK_CM / N_BINS), min_peak=3.0,
                   coherence=0.7, coherence_on="smoothed"),
    "header_raw": dict(thr=0.2, min_size=8.75 / (TRACK_CM / N_BINS), max_size=75 / (TRACK_CM / N_BINS), min_peak=3.0,
                       coherence=0.7, coherence_on="raw"),
    # the header's earlier rule, buzcode bz_findPlaceFields1D defaults (a variant)
    "buzcode": dict(thr=0.2, min_size=0.05 * N_BINS, max_size=0.60 * N_BINS, min_peak=2.0, coherence=None),
}


def rule_for_bins(rule: str, n_bins: int) -> dict:
    """A header rule with its field sizes in bins of a track cut in `n_bins` (the 5 cm light maps of the variant)."""
    p = dict(RULES[rule])
    p["min_size"], p["max_size"] = 8.75 / (TRACK_CM / n_bins), 75 / (TRACK_CM / n_bins)
    return p


def coherence(m: np.ndarray) -> float:
    """Spatial coherence: correlation of each bin's rate with the mean of its two neighbours, the usual definition the
    claims header names (the supplement does not define it). Computed on the map it is given."""
    r = np.where(np.isfinite(m), m, np.nan)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        nb = np.nanmean(np.c_[np.r_[np.nan, r[:-1]], np.r_[r[1:], np.nan]], axis=1)
    ok = np.isfinite(r) & np.isfinite(nb)
    if ok.sum() < 3 or np.std(r[ok]) == 0 or np.std(nb[ok]) == 0:
        return np.nan
    return float(np.corrcoef(r[ok], nb[ok])[0, 1])


def find_fields(rmap: np.ndarray, rule="header", raw_map=None):
    """Place fields of a 1D (smoothed) rate map: (first bin, last bin, peak bin, peak rate) for each field.

    The field around the highest bin runs while the rate stays at or above `thr` of that peak; it is kept when its
    size is within the rule's limits and its peak reaches `min_peak` Hz. Further fields are sought, as in buzcode,
    at peaks of at least 0.6 of the first (standard for the secondary-field search). A map whose coherence (of
    `rmap`, or of the unsmoothed `raw_map` under "header_raw") is not above the rule's bound has no field. `rule` is
    a key of RULES or a dict of the same form.
    """
    p = RULES[rule] if isinstance(rule, str) else rule
    if p["coherence"] is not None:
        if not coherence(raw_map if p["coherence_on"] == "raw" else rmap) > p["coherence"]:
            return []
    r = np.where(np.isfinite(rmap), rmap, 0.0).copy()
    top = r.max() if len(r) else 0.0
    fields = []
    while True:
        k = int(np.argmax(r))
        peak = r[k]
        if peak <= 0 or peak < p["min_peak"] or peak < 0.6 * top:
            break
        thr = p["thr"] * peak
        a = k
        while a > 0 and r[a - 1] >= thr:
            a -= 1
        b = k
        while b < len(r) - 1 and r[b + 1] >= thr:
            b += 1
        if p["min_size"] <= b - a + 1 <= p["max_size"]:
            fields.append((a, b, k, float(peak)))
        r[a:b + 1] = 0.0
    return fields


def skaggs_info(rmap: np.ndarray, occ: np.ndarray) -> float:
    """Spatial information in bits per spike (suppl, Place field analysis, second formula)."""
    ok = np.isfinite(rmap) & (occ > 0)
    p = occ[ok] / occ[ok].sum()
    lam = rmap[ok]
    mean = np.sum(p * lam)
    if mean <= 0:
        return np.nan
    with np.errstate(divide="ignore", invalid="ignore"):
        terms = np.where(lam > 0, p * lam / mean * np.log2(lam / mean), 0.0)
    return float(terms.sum())


# --- LFP -------------------------------------------------------------------------------------------------------
def ripple_channel(asset_id: str, t0: float, seconds=200.0) -> tuple[int, np.ndarray]:
    """The LFP channel with the largest ripple-band power (claims, fig2b; band 130-200 Hz from suppl, Ripple
    detection) over `seconds` from t0."""
    f = open_asset(asset_id)
    d = f["processing/ecephys/LFP/ElectricalSeriesLFP/data"]
    a = int(t0 * FS_LFP)
    x = d[a:a + int(seconds * FS_LFP), :].astype(float)
    f.close()
    b, a_ = signal.butter(3, [130, 200], btype="band", fs=FS_LFP)
    pw = (signal.filtfilt(b, a_, x, axis=0) ** 2).mean(0)
    return int(np.argmax(pw)), pw


def theta_phase(asset_id: str, channel: int, t0: float, t1: float, band=(6.0, 12.0)):
    """Theta phase (radians, 0 at the peak, +-pi at the trough) of one LFP channel between t0 and t1: band-pass
    (claims, fig2b, and suppl, Theta phase locking: 6-12 Hz), Hilbert transform. Butterworth order 3 with zero phase
    is a standard choice."""
    f = open_asset(asset_id)
    d = f["processing/ecephys/LFP/ElectricalSeriesLFP/data"]
    a, b = int(t0 * FS_LFP), int(t1 * FS_LFP)
    x = d[a:b, channel].astype(float)
    f.close()
    bb, aa = signal.butter(3, band, btype="band", fs=FS_LFP)
    ph = np.angle(signal.hilbert(signal.filtfilt(bb, aa, x)))
    t = a / FS_LFP + np.arange(len(x)) / FS_LFP
    return t, ph, x


def theta_channel(asset_id: str, t0: float, seconds=200.0, band=(6.0, 12.0)) -> int:
    """The LFP channel with the largest theta power over `seconds` from t0 (suppl, Theta phase locking: "highest theta
    power channel above the CA1 pyramidal layer"; the probe's depth layout is not used, an assumption)."""
    f = open_asset(asset_id)
    d = f["processing/ecephys/LFP/ElectricalSeriesLFP/data"]
    a = int(t0 * FS_LFP)
    x = d[a:a + int(seconds * FS_LFP), :].astype(float)
    f.close()
    b, a_ = signal.butter(3, band, btype="band", fs=FS_LFP)
    return int(np.argmax((signal.filtfilt(b, a_, x, axis=0) ** 2).mean(0)))


def oriens_theta_channel(asset_id: str, electrodes: pd.DataFrame, t_ripple: float, t_theta: float, seconds=200.0,
                         band=(6.0, 12.0)):
    """The stratum oriens channel with the highest theta power above the CA1 pyramidal layer (claims, fig2b; suppl,
    Theta phase locking). On each shank the pyramidal layer is the site with the largest ripple-band power (130-200
    Hz, suppl, Ripple detection) over `seconds` from t_ripple (home cage); the candidates are the sites above it
    (larger rel_y) on the same shank, and the one with the largest theta power over `seconds` from t_theta (track)
    is chosen. Returns (channel, pyramidal-layer site per shank, theta power, ripple power)."""
    f = open_asset(asset_id)
    d = f["processing/ecephys/LFP/ElectricalSeriesLFP/data"]
    xr = d[int(t_ripple * FS_LFP):int((t_ripple + seconds) * FS_LFP), :].astype(float)
    xt = d[int(t_theta * FS_LFP):int((t_theta + seconds) * FS_LFP), :].astype(float)
    f.close()
    b, a = signal.butter(3, [130, 200], btype="band", fs=FS_LFP)
    rpw = (signal.filtfilt(b, a, xr, axis=0) ** 2).mean(0)
    b, a = signal.butter(3, band, btype="band", fs=FS_LFP)
    tpw = (signal.filtfilt(b, a, xt, axis=0) ** 2).mean(0)
    y, sh = electrodes.rel_y.to_numpy(), electrodes.shank.to_numpy()
    pyr, cand = {}, []
    for k in np.unique(sh):
        m = np.where(sh == k)[0]
        p = m[np.argmax(rpw[m])]
        pyr[k] = int(p)
        cand += list(m[y[m] > y[p]])
    if not cand:
        return int(np.argmax(tpw)), pyr, tpw, rpw
    cand = np.array(cand)
    return int(cand[np.argmax(tpw[cand])]), pyr, tpw, rpw


def maxcorr_mse(values: np.ndarray, centres: np.ndarray, rng, train_frac=0.7, ties="random", shuffle=False) -> float:
    """Single-neuron Maximum Correlation Coefficient decoder (suppl, Position prediction analysis).

    `values` is laps x position bins (rate, NaN where unvisited). In each repetition 70% of the laps, drawn at random,
    give the template (mean rate per bin); each bin of the other laps is assigned the bin whose template value is
    closest (minimum squared error), and the squared error of the decoded position is averaged. Repetitions: as
    many as the training laps (the supplement's n-fold). Returns the mean squared error (cm^2).

    `ties`: "random" breaks ties between equal template values at random (the attempt's choice); "first" takes the
    first such bin (numpy's argmin, the variant). `shuffle`: the null of the lab's maxCorrDecoding.m (HippoCookBook),
    which permutes the rates over the bins of each lap so that they carry no position."""
    if shuffle:
        values = np.array([row[rng.permutation(len(row))] for row in values])
    n = values.shape[0]
    n_tr = int(round(train_frac * n))
    if n_tr < 2 or n - n_tr < 1:
        return np.nan
    errs = []
    for _ in range(n_tr):
        perm = rng.permutation(n)
        tr, te = values[perm[:n_tr]], values[perm[n_tr:]]
        with np.errstate(invalid="ignore"), warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            tmpl = np.nanmean(tr, 0)
        ok_t = np.isfinite(tmpl)
        if ok_t.sum() < 2:
            continue
        for row in te:
            ok = np.isfinite(row)
            if not ok.any():
                continue
            err = (row[ok][:, None] - tmpl[ok_t][None, :]) ** 2
            # ties (bins with the same template value, often 0 Hz) are broken at random, or to the first bin
            dec = np.argmin(err + rng.random(err.shape) * 1e-9 * (1 + err.max()) if ties == "random" else err, axis=1)
            errs.append(np.mean((centres[ok_t][dec] - centres[ok]) ** 2))
    return float(np.mean(errs)) if errs else np.nan


def assemblies(counts: np.ndarray, rng_seed: int):
    """Cell assemblies by PCA then ICA (suppl, Assembly analysis; Lopes-dos-Santos et al. 2013): z-scored binned
    counts (cells x bins), components with eigenvalues above the Marchenko-Pastur bound, fast ICA in their subspace;
    members are cells whose weight exceeds the assembly's mean weight by 2 SD. Returns a list of member index arrays."""
    from sklearn.decomposition import FastICA
    from threadpoolctl import threadpool_limits
    keep = counts.std(1) > 0
    z = stats.zscore(counts[keep], axis=1)
    n, t = z.shape
    # one BLAS thread: the members near the 2 SD bound change with the thread count's rounding, so with the machine
    with threadpool_limits(1):
        c = np.corrcoef(z)
        ev, evec = np.linalg.eigh(c)
        lmax = (1 + np.sqrt(n / t)) ** 2
        k = int((ev > lmax).sum())
        if k == 0:
            return []
        proj = evec[:, ev > lmax]
        ica = FastICA(n_components=k, random_state=rng_seed % (2 ** 32 - 1), max_iter=1000, whiten="unit-variance")
        ica.fit((proj.T @ z).T)
        w = proj @ ica.mixing_  # weights in cell space
    idx = np.where(keep)[0]
    out = []
    for j in range(k):
        v = w[:, j] / np.linalg.norm(w[:, j])
        if np.abs(v.min()) > np.abs(v.max()):
            v = -v
        out.append(idx[v > v.mean() + 2 * v.std()])
    return out


def sharp_wave_profile(asset_id: str, electrodes: pd.DataFrame, peaks: np.ndarray, t0: float, seconds=200.0):
    """Per site, the ripple-band power (130-200 Hz, suppl, Ripple detection) and the mean sharp-wave deflection: the
    LFP low-passed below 30 Hz (a standard choice) at the ripple peaks within [t0, t0 + seconds), minus its mean 150 to
    100 ms before them. Returns a table of site, shank, rel_y, ripple power and deflection, and the number of ripples."""
    f = open_asset(asset_id)
    d = f["processing/ecephys/LFP/ElectricalSeriesLFP/data"]
    a = int(t0 * FS_LFP)
    x = d[a:a + int(seconds * FS_LFP), :].astype(float)
    f.close()
    b, a_ = signal.butter(3, [130, 200], btype="band", fs=FS_LFP)
    rpw = (signal.filtfilt(b, a_, x, axis=0) ** 2).mean(0)
    b, a_ = signal.butter(3, 30, btype="low", fs=FS_LFP)
    lo = signal.filtfilt(b, a_, x, axis=0)
    k = np.rint((peaks - t0) * FS_LFP).astype(int)
    k = k[(k > int(0.15 * FS_LFP)) & (k < len(x) - 1)]
    pre = np.arange(-int(0.15 * FS_LFP), -int(0.10 * FS_LFP))
    sw = (lo[k] - lo[k[:, None] + pre].mean(1)).mean(0) if len(k) else np.full(x.shape[1], np.nan)
    return pd.DataFrame({"site": np.arange(x.shape[1]), "shank": electrodes.shank.to_numpy(),
                         "rel_y": electrodes.rel_y.to_numpy(), "ripple_power": rpw, "sharp_wave": sw}), len(k)
