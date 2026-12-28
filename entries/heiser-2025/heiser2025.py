"""Loading and measures for Heiser et al. (2025) on DANDI:001184.

Paper: Heiser, Kiessler, Roggenbach, Ibanez, Wieckhorst, Helmchen, Gjorgjieva and Wahl (2025),
"Brain-wide microstrokes affect the stability of memory circuits in the hippocampus", Nature
Communications, doi:10.1038/s41467-025-58688-4. Claims: claims/heiser-2025.yaml.

Each NWB file is one imaging session of one mouse. It holds dF/F of all accepted ROIs, the ROI
masks, the VR position and speed (125 Hz), lick, reward-zone and running epochs, the trials and
the session's SI task performance (`si_perf`). It holds no cross-session cell matches, no
CASCADE spike probabilities, no histology and no sensorimotor tests.

Where each parameter comes from:
- "Methods" means the paper's Methods section named after it; "code" means the paper's repository
  github.com/Wahl-lab/Heiser_BrainwideMicrostrokes at commit 2bc9f982a7805f62087403634660c4a9a51cc74b
  (Code availability), file named after it; "claims" means claims/heiser-2025.yaml.
- A detail neither fixes is marked "standard choice" when it cannot change a result, and
  "assumption" otherwise.
"""

import ast
import re
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy import sparse, stats
from scipy.ndimage import gaussian_filter1d

DANDISET = "001184"
# The version the paper cites (Data availability: 10.48324/dandi.001184/0.240829.1458); it is
# also the only published version.
VERSION = "0.240829.1458"
API = "https://api.dandiarchive.org/api"

# Groups of the 20 mice the paper analyses (Supplementary Table S2). Stroke = Recovery + No Recovery.
GROUPS = {
    33: "Sham", 83: "Sham", 91: "Sham", 93: "Sham", 95: "Sham", 108: "Sham", 111: "Sham",
    114: "Sham", 115: "Sham", 116: "Sham", 122: "Sham",
    85: "Recovery", 86: "Recovery", 89: "Recovery", 90: "Recovery", 113: "Recovery",
    41: "No Recovery", 63: "No Recovery", 69: "No Recovery", 110: "No Recovery",
}
GROUP_ORDER = ["Sham", "Recovery", "No Recovery"]
PHASE_ORDER = ["healthy", "early", "late"]
# Sham-operated mice (no injection), hard-coded in the code, experimental_groups/hheise_grouping.py
# (claims, fig3a-outcome-groups).
SHAM_OPERATED = [91, 111, 115, 122]
# Mice with anticipatory licking (Methods, Training protocol).
ANTICIPATORY = [33, 69, 91, 93, 110, 122]
# Male mice from Table S2 (the files' general/subject/sex is checked against it in the notebook).
MALE = [33, 69, 91, 93, 116]

# VR corridor (Methods, Virtual environment and task): 4 m, reward zones 40 cm wide centred at
# 30, 137, 243 and 350 cm.
TRACK_CM = 400.0
RZ_CENTRES_CM = np.array([30.0, 137.0, 243.0, 350.0])
RZ_WIDTH_CM = 40.0
# Reward zones of the training corridor in the code (vr_behavior/hheise_behav.py, CorridorPattern
# 'training'), in VR units from -10 to 110 over the 4 m corridor: 10 units = 33.3 cm wide, with the
# same centres as the Methods. The files' reward_zones epochs are entered and left at these borders
# (notebook, finding-zone-width).
CODE_RZ_VR = np.array([[-6.0, 4.0], [26.0, 36.0], [58.0, 68.0], [90.0, 100.0]])
CODE_RZ_CM = (CODE_RZ_VR + 10.0) / 120.0 * TRACK_CM

# Place cells (Methods, Linear corridor analysis). "code" values from
# linear_corridor_analysis/place_cell_params.txt and pc_classifier.py, run as a variant.
BIN_CM = 5.0
N_BINS = 80
RUN_THRESH_CM_S = 5.0
PC_MAIN = dict(name="methods", trans_sigma=3.0, infield=6.0, smooth="gauss", trans_count=True)
PC_CODE = dict(name="code", trans_sigma=4.0, infield=7.0, smooth="boxcar", trans_count=False)
MIN_FIELD_BINS = 3        # 15 cm
BASE_FRAC = 0.25          # baseline = mean of the lowest quartile of bins
FIELD_THRESH = 0.25       # 25% of max minus baseline
TRANS_LEN_S = 0.5
TRANS_TIME = 0.2
SPLIT = 50                # shuffle pieces, frames
N_SHUFFLE = 1000
P_PF = 0.05


# ----------------------------------------------------------------------------------------------
# Listing and loading
# ----------------------------------------------------------------------------------------------

def list_sessions(version=VERSION):
    """One row per NWB asset, with mouse, date, phase and day after injection from the file's
    session_description, read from the archive's asset metadata through the file itself."""
    url = f"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=1000"
    assets = requests.get(url, timeout=60).json()["results"]
    rows = []
    for a in assets:
        m = re.match(r"sub-(\d+)/sub-\d+_ses-session-hheise-M\d+-(\d{4}-\d{2}-\d{2})-(\d+)_", a["path"])
        rows.append(dict(mouse=int(m.group(1)), date=m.group(2), asset_id=a["asset_id"],
                         path=a["path"], size=a["size"]))
    return pd.DataFrame(rows).sort_values(["mouse", "date"]).reset_index(drop=True)


def s3_url(asset_id):
    r = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60)
    return r.url


def open_nwb(asset_id):
    return h5py.File(remfile.File(s3_url(asset_id)), "r")


def parse_description(text):
    """session_description holds a Python dict literal with Mouse, Date, Phase and
    'Days after microsphere injection'."""
    text = re.sub(r"datetime\.date\((\d+), (\d+), (\d+)\)", r"'\1-\2-\3'", text)
    d = ast.literal_eval(text)
    return dict(phase_label=d["Phase"], day=int(d["Days after microsphere injection"]),
                desc_mouse=int(d["Mouse"]))


def _intervals(f, name):
    """Onset and offset times of an IntervalSeries (data +1 at onset, -1 at offset)."""
    g = f[f"processing/behavior/BehavioralEpochs/{name}"]
    d = g["data"][:]
    t = g["timestamps"][:]
    return t[d > 0], t[d < 0]


def load_behavior(f):
    """Behaviour on its own 125 Hz clock, and the imaging frame times."""
    b = "processing/behavior/"
    out = dict(
        pos_t=f[b + "Position/SpatialSeries/timestamps"][:],
        pos_cm=f[b + "Position/SpatialSeries/data"][:, 0] * 100.0,      # metres -> cm
        speed_cm_s=f[b + "BehavioralTimeSeries/speed/data"][:, 0] * 100.0,
        trial_start=f["intervals/trials/start_time"][:],
        trial_stop=f["intervals/trials/stop_time"][:],
        si_perf=f["intervals/trials/si_perf"][:],
        frame_t=f["processing/ophys/DfOverF/RoiResponseSeries/timestamps"][:],
        rate=float(f["general/optophysiology/CA1/imaging_rate"][()]),
        grid_spacing=f["general/optophysiology/CA1/grid_spacing"][:],
    )
    out["lick_on"], out["lick_off"] = _intervals(f, "licking")
    out["rz_on"], out["rz_off"] = _intervals(f, "reward_zones")
    out["run_on"], out["run_off"] = _intervals(f, "running")
    return out


# In 18 sessions (mouse 63 days 1 to 12, mouse 89 days -13 to -6 but -11, mouse 95 days -13 to -6)
# the position runs from 0 to 1.7 m in place of 0 to 4 m, and the reward zones are entered at the
# same fraction of that range (notebook, finding-short-position). Their position is rescaled by
# 4.0 / 1.7 (assumption: a scale error, since the zone layout is the same).
SHORT_POS_MAX_CM = 170.0


def rescale_position(beh):
    """Rescales a session's position to 0-400 cm when its maximum is 170 cm (see above)."""
    pmax = np.nanmax(beh["pos_cm"])
    beh["pos_rescaled"] = bool(abs(pmax - SHORT_POS_MAX_CM) < 1.0)
    if beh["pos_rescaled"]:
        beh["pos_cm"] = beh["pos_cm"] * (TRACK_CM / SHORT_POS_MAX_CM)
    return beh


def epoch_state(on, off, t):
    """State (inside an epoch or not) of an IntervalSeries at times t, from its onsets and offsets
    taken in time order (a series may start with an offset)."""
    ev_t = np.concatenate([on, off])
    ev_v = np.concatenate([np.ones(len(on), bool), np.zeros(len(off), bool)])
    o = np.argsort(ev_t, kind="stable")
    ev_t, ev_v = ev_t[o], ev_v[o]
    i = np.searchsorted(ev_t, t, side="right") - 1
    first = (not ev_v[0]) if len(ev_v) else False
    return np.where(i >= 0, ev_v[np.clip(i, 0, None)] if len(ev_v) else False, first)


def frame_behavior(beh):
    """Position, speed and trial of each imaging frame. Frame times lie on the 125 Hz behaviour
    clock (checked in the notebook), so the behaviour sample at or before each frame is used."""
    idx = np.clip(np.searchsorted(beh["pos_t"], beh["frame_t"], side="right") - 1, 0, len(beh["pos_t"]) - 1)
    pos = beh["pos_cm"][idx]
    speed = beh["speed_cm_s"][idx]
    trial = np.full(len(idx), -1)
    for i, (a, b) in enumerate(zip(beh["trial_start"], beh["trial_stop"])):
        trial[(beh["frame_t"] >= a) & (beh["frame_t"] <= b)] = i
    bins = np.clip((pos // BIN_CM).astype(int), 0, N_BINS - 1)
    running = (speed > RUN_THRESH_CM_S) & (trial >= 0)
    return dict(pos=pos, speed=speed, trial=trial, bins=bins, running=running)


# ----------------------------------------------------------------------------------------------
# Behaviour measures
# ----------------------------------------------------------------------------------------------

def rz_borders_cm():
    """Reward zone borders from the Methods (centre +- 20 cm)."""
    return np.stack([RZ_CENTRES_CM - RZ_WIDTH_CM / 2, RZ_CENTRES_CM + RZ_WIDTH_CM / 2], axis=1)


def in_rz(pos_cm, borders=None):
    borders = rz_borders_cm() if borders is None else borders
    return np.any([(pos_cm >= a) & (pos_cm < b) for a, b in borders], axis=0)


def lick_si(beh, n_bins=120, occupancy="all"):
    """SI of the lick histogram (Methods, Training protocol, equation 1): licks binned in 120
    spatial bins, lick probability per bin = fraction of trials with at least one lick there,
    p_i = occupancy fraction of bin i. Occupancy over all behaviour samples within trials
    ("all"), over samples with speed > 5 cm/s ("running"), or uniform ("uniform"); the Methods
    do not say, and the value is only compared with the file's si_perf."""
    edges = np.linspace(0, TRACK_CM, n_bins + 1)
    lick_pos = np.interp(beh["lick_on"], beh["pos_t"], beh["pos_cm"])
    n_tr = len(beh["trial_start"])
    hit = np.zeros((n_tr, n_bins), bool)
    occ = np.zeros(n_bins)
    for i, (a, b) in enumerate(zip(beh["trial_start"], beh["trial_stop"])):
        sel = (beh["lick_on"] >= a) & (beh["lick_on"] <= b)
        hb = np.clip(np.digitize(lick_pos[sel], edges) - 1, 0, n_bins - 1)
        hit[i, hb] = True
        m = (beh["pos_t"] >= a) & (beh["pos_t"] <= b)
        if occupancy == "running":
            m &= beh["speed_cm_s"] > RUN_THRESH_CM_S
        occ += np.histogram(beh["pos_cm"][m], edges)[0]
    if occupancy == "uniform":
        occ = np.ones(n_bins)
    lam = hit.mean(axis=0)
    p = occ / occ.sum()
    lbar = np.sum(p * lam)
    with np.errstate(divide="ignore", invalid="ignore"):
        terms = p * (lam / lbar) * np.log2(lam / lbar)
    return float(np.nansum(terms))


def behavior_summary(beh):
    lick_pos = np.interp(beh["lick_on"], beh["pos_t"], beh["pos_cm"])
    n_tr = len(beh["trial_start"])
    within = (beh["pos_t"] >= beh["trial_start"][0]) & (beh["pos_t"] <= beh["trial_stop"][-1])
    # Reward zones as the file's reward_zones epochs place them: position at each entry and exit.
    rz_entry = np.interp(beh["rz_on"], beh["pos_t"], beh["pos_cm"])
    rz_exit = np.interp(beh["rz_off"], beh["pos_t"], beh["pos_cm"])
    return dict(
        n_trials=n_tr,
        n_licks=len(lick_pos),
        licks_per_trial=len(lick_pos) / n_tr,
        pct_licks_in_rz=100.0 * np.mean(in_rz(lick_pos)) if len(lick_pos) else np.nan,
        pct_licks_in_rz_code=100.0 * np.mean(in_rz(lick_pos, CODE_RZ_CM)) if len(lick_pos) else np.nan,
        mean_speed=float(np.mean(beh["speed_cm_s"][within])),
        si_perf=float(beh["si_perf"][0]),
        si_perf_unique=len(np.unique(beh["si_perf"])),
        si_mine=lick_si(beh), si_mine_run=lick_si(beh, occupancy="running"),
        si_mine_uniform=lick_si(beh, occupancy="uniform"),
        rz_entry=rz_entry, rz_exit=rz_exit,
        pos_min=float(beh["pos_cm"].min()), pos_max=float(beh["pos_cm"].max()),
        speed_min=float(beh["speed_cm_s"].min()), speed_max=float(beh["speed_cm_s"].max()),
    )


# ----------------------------------------------------------------------------------------------
# Spatial maps, place cells, stability
# ----------------------------------------------------------------------------------------------

def trial_maps(F, fb):
    """Mean dF/F per 5-cm bin and trial over running frames (code, pc_classifier.bin_activity_to_vr),
    shape (cells, bins, trials); NaN where a trial has no running frame in a bin."""
    n_tr = fb["trial"].max() + 1
    out = np.full((F.shape[1], N_BINS, n_tr), np.nan, np.float32)
    for t in range(n_tr):
        m = fb["running"] & (fb["trial"] == t)
        b = fb["bins"][m]
        cnt = np.bincount(b, minlength=N_BINS)
        s = np.zeros((N_BINS, F.shape[1]), np.float64)
        np.add.at(s, b, F[m])
        ok = cnt > 0
        out[:, ok, t] = (s[ok] / cnt[ok, None]).T
    return out


def map_weights(fb):
    """Weights such that W @ F gives the trial average of per-trial bin means (the map that
    trial_maps() then nanmean over trials gives), for the running frames. Returns frame indices,
    their bins and weights."""
    m = np.where(fb["running"])[0]
    tr, b = fb["trial"][m], fb["bins"][m]
    n_tr = fb["trial"].max() + 1
    cnt = np.zeros((n_tr, N_BINS))
    np.add.at(cnt, (tr, b), 1)
    n_tr_bin = (cnt > 0).sum(axis=0)
    w = 1.0 / (cnt[tr, b] * n_tr_bin[b])
    return m, b, w


def smooth_maps(maps, kind):
    """Methods: Gaussian, sigma 5 cm = 1 bin. Code (pc_classifier.smooth_trace, bin_window_avg=3):
    mean over bins i-3 .. i+2."""
    if kind == "gauss":
        return gaussian_filter1d(maps, 1.0, axis=-1)
    cs = np.concatenate([np.zeros(maps.shape[:-1] + (1,)), np.cumsum(maps, axis=-1)], axis=-1)
    n = maps.shape[-1]
    i = np.arange(n)
    lo = np.clip(i - 3, 0, n)
    hi = np.clip(i + 3, 0, n)
    return (cs[..., hi] - cs[..., lo]) / (hi - lo)


def noise_sigma(F):
    """Noise level of each trace from the FWHM of its dF/F distribution (Methods; code,
    hheise_placecell.TransientOnly, Gaussian KDE on 1000 points). The KDE is evaluated by binning
    each trace into 1000 bins and smoothing with the Scott bandwidth (standard choice; it
    approximates the code's scipy gaussian_kde)."""
    out = np.empty(F.shape[1])
    for c in range(F.shape[1]):
        x = F[:, c].astype(np.float64)
        lo, hi = x.min(), x.max()
        h, edges = np.histogram(x, 1000, (lo, hi))
        dx = edges[1] - edges[0]
        bw = x.std() * len(x) ** (-1 / 5)
        y = gaussian_filter1d(h.astype(float), max(bw / dx, 1e-6), mode="constant")
        xc = (edges[:-1] + edges[1:]) / 2
        k = y.argmax()
        half = y[k] / 2
        above = np.abs(y[k:] - half).argmin() + k
        below = np.abs(y[:k] - half).argmin() if k > 0 else 0
        out[c] = (xc[above] - xc[below]) / 2.3548
    return out


def transient_mask(F, sigma, k, rate):
    """Frames within significant transients: at least 0.5 s above k * sigma (Methods; code
    hheise_placecell.TransientOnly; threshold from 0, run length int(0.5 * rate) frames)."""
    above = F >= (k * sigma)[None, :]
    dur = int(TRANS_LEN_S / (1.0 / rate))
    out = np.zeros_like(above)
    for c in np.where(above.any(axis=0))[0]:
        a = np.concatenate([[False], above[:, c], [False]])
        d = np.diff(a.astype(np.int8))
        s, e = np.where(d == 1)[0], np.where(d == -1)[0]
        for i, j in zip(s, e):
            if j - i >= dur:
                out[i:j, c] = True
    return out


def detect_fields(S, tcount, occ, infield, frac_thresh=TRANS_TIME):
    """Vectorised place-field criteria for smoothed maps S (cells, bins).
    tcount (cells, bins): transient measure per bin over running frames (count of transient frames
    for the Methods, sum of transient-only dF/F for the code); occ (bins,): running frames per bin.
    Outside the field excludes all potential fields of the cell (code, pc_classifier.is_strong_enough).
    Returns pass flag per cell and the list of passing fields (cell, start, end)."""
    n_c, n_b = S.shape
    fmax = S.max(axis=1)
    fbase = np.sort(S, axis=1)[:, : int(round(n_b * BASE_FRAC))].mean(axis=1)
    thr = fbase + FIELD_THRESH * (fmax - fbase)
    M = S >= thr[:, None]
    pad = np.zeros((n_c, 1), bool)
    d = np.diff(np.concatenate([pad, M, pad], axis=1).astype(np.int8), axis=1)
    cs_, ss = np.nonzero(d == 1)
    ce_, ee = np.nonzero(d == -1)
    width = ee - ss
    csum = np.concatenate([np.zeros((n_c, 1)), np.cumsum(S, axis=1)], axis=1)
    tsum = np.concatenate([np.zeros((n_c, 1)), np.cumsum(tcount, axis=1)], axis=1)
    osum = np.concatenate([[0], np.cumsum(occ)])
    infield_mean = (csum[cs_, ee] - csum[cs_, ss]) / width
    all_w = M.sum(axis=1)
    all_s = np.where(M, S, 0).sum(axis=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        out_mean = (csum[:, -1] - all_s) / (n_b - all_w)
        frac = (tsum[cs_, ee] - tsum[cs_, ss]) / (osum[ee] - osum[ss])
    ok = (width >= MIN_FIELD_BINS) & (infield_mean >= infield * out_mean[cs_]) & (frac >= frac_thresh)
    passed = np.zeros(n_c, bool)
    passed[cs_[ok]] = True
    return passed, np.stack([cs_[ok], ss[ok], ee[ok]], axis=1)


def shuffle_index(fb, rng):
    """Within each trial, split the frames into 50-frame pieces (and the remainder) and shuffle
    the pieces (Methods; code, pc_classifier.perform_bootstrapping). Returns, for each frame, the
    frame whose dF/F it receives."""
    idx = []
    for t in range(fb["trial"].max() + 1):
        fr = np.where(fb["trial"] == t)[0]
        n = len(fr) - len(fr) % SPLIT
        pieces = [fr[i:i + SPLIT] for i in range(0, n, SPLIT)]
        if len(fr) % SPLIT:
            pieces.append(fr[n:])
        order = rng.permutation(len(pieces))
        idx.append(np.concatenate([pieces[i] for i in order]))
    return np.concatenate(idx)


def classify_place_cells(F, fb, rate, rng, variants=(PC_MAIN, PC_CODE), n_shuffle=N_SHUFFLE):
    """Place cells per the Methods (and the code's parameters as a variant). In the shuffles the
    dF/F trace is shuffled and the transient trace is kept, as in the code
    (pc_classifier.perform_bootstrapping passes the unshuffled pc_trans_only to run_classifier);
    the Methods do not say which. A cell needs p_pf <= 0.05; shuffling of a cell stops once more
    than 50 shuffles passed, since its p_pf can no longer be <= 0.05 (no change of result)."""
    sigma = noise_sigma(F)
    fidx, fbin, fw = map_weights(fb)
    occ = np.bincount(fbin, minlength=N_BINS).astype(float)
    # sparse (bins x running frames) weight matrix; a bin without running frames gets 0
    W = sparse.csr_matrix((fw, (fbin, np.arange(len(fidx)))), shape=(N_BINS, len(fidx)))
    maps = np.asarray(W @ F[fidx]).T  # (cells, bins)
    res = {}
    for v in variants:
        T = transient_mask(F, sigma, v["trans_sigma"], rate)
        Tv = T.astype(np.float32) if v["trans_count"] else np.where(T, F, 0).astype(np.float32)
        tcount = np.zeros((N_BINS, F.shape[1]))
        np.add.at(tcount, fbin, Tv[fidx])
        tcount = tcount.T
        S = smooth_maps(maps, v["smooth"])
        passed, fields = detect_fields(S, tcount, occ, v["infield"])
        res[v["name"]] = dict(passed=passed, fields=fields, tcount=tcount, n_trans_cells=int(T.any(axis=0).sum()))
    cand = np.where(np.any([res[v["name"]]["passed"] for v in variants], axis=0))[0]
    counts = {v["name"]: np.zeros(len(cand)) for v in variants}
    active = np.ones(len(cand), bool)
    Fc = F[:, cand]
    for i in range(n_shuffle):
        if not active.any():
            break
        a = np.where(active)[0]
        sidx = shuffle_index(fb, rng)
        src = sidx[fidx]
        smap = np.asarray(W @ Fc[src][:, a]).T
        still = np.zeros(len(a), bool)
        for v in variants:
            S = smooth_maps(smap, v["smooth"])
            p, _ = detect_fields(S, res[v["name"]]["tcount"][cand[a]], occ, v["infield"])
            counts[v["name"]][a] += p
            still |= counts[v["name"]][a] <= P_PF * n_shuffle
        active[a] = still
    out = dict(maps=maps, sigma=sigma, n_candidates=len(cand), n_empty_bins=int((occ == 0).sum()))
    for v in variants:
        p = np.ones(F.shape[1])
        p[cand] = counts[v["name"]] / n_shuffle
        is_pc = res[v["name"]]["passed"] & (p <= P_PF)
        flds = res[v["name"]]["fields"]
        out[v["name"]] = dict(is_pc=is_pc, p=p, fields=flds[is_pc[flds[:, 0]]] if len(flds) else flds,
                              n_trans_cells=res[v["name"]]["n_trans_cells"])
    return out


def within_session_stability(tmaps):
    """Pearson r of the Gaussian-smoothed (sigma 1 bin) maps between first and second half of the
    trials and between odd and even trials, Fisher z, averaged (Methods; code,
    hheise_placecell.compute_within_session_stability)."""
    sm = gaussian_filter1d(np.nan_to_num(tmaps, nan=0.0), 1.0, axis=1)
    n = sm.shape[2]
    h = int(np.round(n / 2))

    def rows_r(a, b):
        a = a - a.mean(axis=1, keepdims=True)
        b = b - b.mean(axis=1, keepdims=True)
        with np.errstate(divide="ignore", invalid="ignore"):
            return (a * b).sum(1) / np.sqrt((a * a).sum(1) * (b * b).sum(1))

    r1 = rows_r(sm[:, :, :h].mean(2), sm[:, :, h:].mean(2))
    r2 = rows_r(sm[:, :, ::2].mean(2), sm[:, :, 1::2].mean(2))
    z = np.arctanh(np.clip(np.stack([r1, r2]), -0.999999, 0.999999))
    return z.mean(axis=0)


# ----------------------------------------------------------------------------------------------
# Bayesian decoder (Methods, Bayesian decoder; code, bayesian_decoder/hheise_decoder.py)
# ----------------------------------------------------------------------------------------------

def rz_bins_code():
    """Reward-zone bins of the decoder as the code computes them (hheise_decoder.quantify_error):
    the CorridorPattern borders rescaled to 80 bins (hheise_behav.rescale_borders, not rounded),
    widened by one bin on each side, and bin y in a zone when start <= y < end. This gives 35 of 80
    bins, so a uniform guess has the paper's chance of 43.75% (Figure 3E legend)."""
    b = (CODE_RZ_VR + 10.0) / (120.0 / N_BINS)
    b[:, 0] -= 1
    b[:, 1] += 1
    y = np.arange(N_BINS)
    return np.any([(lo <= y) & (y < hi) for lo, hi in b], axis=0)


def rz_bins_widened():
    """Variant: the Methods zones (40 cm) in bins, widened by one bin on each side (floor and
    ceiling of the borders). 42 of 80 bins."""
    b = rz_borders_cm() / BIN_CM
    lo = np.floor(b[:, 0]).astype(int) - 1
    hi = np.ceil(b[:, 1]).astype(int) + 1
    m = np.zeros(N_BINS, bool)
    for a, c in zip(lo, hi):
        m[max(a, 0):min(c, N_BINS)] = True
    return m


def _decode(act, mean, sd, occ, win):
    """Code, hheise_decoder.estimate_position: window mean of activity over +-win frames, Gaussian
    log-likelihood per neuron and bin, normalised to each neuron's maximum, summed over neurons,
    plus log occupancy; argmax. Frames closer than win to the trial edges are not predicted."""
    n = act.shape[1]
    pred = np.full(n, -1)
    if n <= 2 * win:
        return pred
    cs = np.concatenate([np.zeros((act.shape[0], 1)), np.cumsum(act, axis=1)], axis=1)
    t = np.arange(win, n - win)
    wm = (cs[:, t + win + 1] - cs[:, t - win]) / (2 * win + 1)          # (neurons, frames)
    off = -0.5 * np.log(2 * np.pi * sd ** 2)                              # (neurons, bins)
    lp = off[None] - (wm.T[:, :, None] - mean[None]) ** 2 / (2 * sd[None] ** 2)  # (frames, neurons, bins)
    lp = lp - lp.max(axis=2, keepdims=True)
    with np.errstate(divide="ignore"):
        tot = lp.sum(axis=1) + np.log(occ)[None]
    pred[t] = tot.argmax(axis=1)
    return pred


def within_session_decoder(F, fb, tmaps, stab, rate, rng, n_chance=10, n_cells=100):
    """Leave-one-trial-out decoding with the top 100 neurons by within-session stability, dF/F,
    running frames only (code, decoder_params.txt). Accuracy: fraction of predicted frames whose bin
    is right. Sensitivity: of the frames in a reward zone, the fraction predicted in a reward zone,
    with the code's zones (rz_bins_code, 35 bins); the Methods zones widened by one bin
    (rz_bins_widened, 42 bins) are a variant (suffix _mw). Chance: the same decoding with the
    80 bins of the training maps permuted, n_chance times per session (the Methods shuffle the
    training position bins 500 times and average over sessions of all animals; fewer shuffles per
    session is a standard choice for a mean over ~300 sessions).
    The cells are ranked by stability over all trials of the session, as the code ranks them
    (hheise_decoder, neuron_subset 'stability' from SpatialInformation.ROI). As that includes the
    held-out trial, a variant (suffix _nl) ranks them on the training trials of each fold only."""
    order = np.argsort(-np.nan_to_num(stab, nan=-np.inf))
    cells = order[: min(n_cells, len(order))]
    win = int(np.round(rate * 0.5))
    masks = {"": rz_bins_code(), "_mw": rz_bins_widened()}
    n_tr = tmaps.shape[2]
    run = fb["running"]
    tr_run = fb["trial"][run]
    F_run = F[run]
    bins_run = fb["bins"][run]
    cnt = np.zeros((n_tr, N_BINS))
    np.add.at(cnt, (tr_run, bins_run), 1)
    sm_all = gaussian_filter1d(np.nan_to_num(tmaps, nan=0.0), 1.0, axis=1)
    res = {k: [] for k in ["acc", "acc_nl", "cacc"] + [p + s for s in masks for p in ["sens", "sens_nl", "csens"]]}

    def fit(cs, train):
        sm = sm_all[cs]
        mean = sm[:, :, train].mean(axis=2)
        sd = sm[:, :, train].std(axis=2)
        msd = sd.mean(axis=1, keepdims=True)
        sd = np.where(sd < msd, msd, sd)
        sd = np.where(sd <= 0, 1e-6, sd)
        return mean, sd

    for test in range(n_tr):
        train = np.arange(n_tr) != test
        occ = cnt[train].sum(0) / cnt[train].sum()
        occ = np.where(occ <= 0, 1e-12, occ)
        sel = tr_run == test
        y = bins_run[sel]

        def score(pred, acc_key, sens_key):
            ok = pred >= 0
            p, yt = pred[ok], y[ok]
            res[acc_key].append(np.mean(p == yt) if ok.any() else np.nan)
            for s, rzm in masks.items():
                inz = rzm[yt]
                res[sens_key + s].append(np.mean(rzm[p[inz]]) if inz.any() else np.nan)

        mean, sd = fit(cells, train)
        a = F_run[sel][:, cells].T.astype(np.float64)
        score(_decode(a, mean, sd, occ, win), "acc", "sens")
        for _ in range(n_chance):
            perm = rng.permutation(N_BINS)
            score(_decode(a, mean[:, perm], sd[:, perm], occ, win), "cacc", "csens")
        # variant without the held-out trial in the ranking
        st = within_session_stability(tmaps[:, :, train])
        cells_nl = np.argsort(-np.nan_to_num(st, nan=-np.inf))[: len(cells)]
        mean, sd = fit(cells_nl, train)
        a = F_run[sel][:, cells_nl].T.astype(np.float64)
        score(_decode(a, mean, sd, occ, win), "acc_nl", "sens_nl")
    out = dict(dec_n_cells=len(cells), dec_acc=np.nanmean(res["acc"]), dec_acc_nl=np.nanmean(res["acc_nl"]),
               dec_chance_acc=np.nanmean(res["cacc"]))
    for s in masks:
        out["dec_sens" + s] = np.nanmean(res["sens" + s])
        out["dec_sens_nl" + s] = np.nanmean(res["sens_nl" + s])
        out["dec_chance_sens" + s] = np.nanmean(res["csens" + s])
    return out


# ----------------------------------------------------------------------------------------------
# Pairwise activity (Methods, Analysis of pairwise firing activity between neurons)
# ----------------------------------------------------------------------------------------------

R_EDGES = np.linspace(-1, 1, 801)


def rz_category(centre_cm, close_cm, borders=None):
    """'in' a reward zone (Methods borders, or the given ones), 'close' within close_cm of a zone
    border, else 'far'. Neither the paper nor the code defines 'close' (claims,
    fig5g-sham-reward-zones, readings a, b)."""
    b = rz_borders_cm() if borders is None else borders
    if in_rz(np.array([centre_cm]), b)[0]:
        return "in"
    dist = np.min(np.minimum(np.abs(centre_cm - b[:, 0]), np.abs(centre_cm - b[:, 1])))
    return "close" if dist <= close_cm else "far"


def rz_category_half(centre_cm):
    """Reading (c): the non-zone bins split into nearer and farther halves by distance to the
    nearest zone border. The split distance is the median distance of the non-zone bin centres."""
    b = rz_borders_cm()
    centres = (np.arange(N_BINS) + 0.5) * BIN_CM
    out = ~in_rz(centres)
    d_all = np.min(np.minimum(np.abs(centres[out, None] - b[None, :, 0]), np.abs(centres[out, None] - b[None, :, 1])), axis=1)
    split = np.median(d_all)
    if in_rz(np.array([centre_cm]))[0]:
        return "in"
    d = np.min(np.minimum(np.abs(centre_cm - b[:, 0]), np.abs(centre_cm - b[:, 1])))
    return "close" if d <= split else "far"


def field_centres(fields, maps_s):
    """Centre of mass (cm) of each field (cell, start, end) on the smoothed map (claims,
    fig5g, reading 'field centre of mass')."""
    out = []
    for c, s, e in fields:
        w = np.clip(maps_s[c, s:e], 0, None)
        x = (np.arange(s, e) + 0.5) * BIN_CM
        out.append((c, float(np.sum(w * x) / np.sum(w)) if w.sum() > 0 else float(x.mean())))
    return out


def pairwise_summary(F, maps_s, is_pc, fields, centroids_um):
    """Per session: dF/F correlation of all pairs of imaged cells, its 95th percentile, the
    fraction of place cell (PC-PC) and noncoding (NC-NC) pairs above it, histograms of r per pair
    class, the 95th percentile of the spatial map correlations, the place fields of highly
    correlated place cells by reward-zone category, and the distance against r sums."""
    n = F.shape[1]
    R = np.corrcoef(F.T, dtype=np.float32)
    iu = np.triu_indices(n, 1)
    r = R[iu]
    del R
    q95 = np.quantile(r, 0.95)
    above = r > q95
    pci, pcj = is_pc[iu[0]], is_pc[iu[1]]
    cls = pci.astype(int) + pcj.astype(int)          # 0 NC-NC, 1 PC-NC, 2 PC-PC
    out = dict(mean_r=float(np.mean(r)), q95=float(q95), n_pairs=len(r))
    for k, name in [(2, "pcpc"), (0, "ncnc"), (1, "pcnc")]:
        m = cls == k
        out[f"n_{name}"] = int(m.sum())
        out[f"frac_{name}_above"] = float(above[m].mean()) if m.any() else np.nan
        out[f"share_{name}_of_above"] = float((m & above).sum() / above.sum())
        out[f"hist_{name}"] = np.histogram(r[m], R_EDGES)[0]
    out["hist_all"] = np.histogram(r, R_EDGES)[0]
    # place fields of the place cells in PC-PC pairs above the percentile
    sel = (cls == 2) & above
    cells = np.unique(np.concatenate([iu[0][sel], iu[1][sel]]))
    fl = fields[np.isin(fields[:, 0], cells)] if len(fields) else fields
    cents = field_centres(fl, maps_s)
    for lab, fn in [("c20", lambda x: rz_category(x, 20)), ("c40", lambda x: rz_category(x, 40)),
                    ("half", rz_category_half), ("fz20", lambda x: rz_category(x, 20, CODE_RZ_CM))]:
        cat = [fn(x) for _, x in cents]
        for k in ["in", "close", "far"]:
            out[f"fld_{lab}_{k}"] = cat.count(k)
    out["n_fields_sync"] = len(cents)
    # same with pairs of high spatial correlation (variant, claims fig5g)
    Rs = np.corrcoef(maps_s)
    rs = Rs[iu]
    del Rs
    out["q95_spatial"] = float(np.nanquantile(rs, 0.95))
    sel2 = (cls == 2) & (rs > np.nanquantile(rs, 0.95))
    cells2 = np.unique(np.concatenate([iu[0][sel2], iu[1][sel2]]))
    fl2 = fields[np.isin(fields[:, 0], cells2)] if len(fields) else fields
    cat2 = [rz_category(x, 20) for _, x in field_centres(fl2, maps_s)]
    for k in ["in", "close", "far"]:
        out[f"fldsp_c20_{k}"] = cat2.count(k)
    # distance against dF/F correlation (claims figs5a, reading b)
    if centroids_um is not None:
        d = np.sqrt(((centroids_um[iu[0]] - centroids_um[iu[1]]) ** 2).sum(1))
        out.update(dist_n=len(d), dist_sx=d.sum(), dist_sy=r.sum(), dist_sxx=(d * d).sum(),
                   dist_syy=(r * r).sum(), dist_sxy=(d * r).sum(), dist_r=float(np.corrcoef(d, r)[0, 1]))
    return out


def roi_centroids(f, spacing, batch=100):
    """Weighted centre of each ROI mask in micrometres (image_mask x grid_spacing)."""
    im = f["processing/ophys/ImageSegmentation/PlaneSegmentation/image_mask"]
    n, h, w = im.shape
    yy, xx = np.mgrid[0:h, 0:w]
    out = np.zeros((n, 2))
    for i in range(0, n, batch):
        m = im[i:i + batch].astype(np.float32)
        s = m.sum(axis=(1, 2))
        out[i:i + batch, 0] = (m * yy).sum(axis=(1, 2)) / s * spacing[1] * 1e6
        out[i:i + batch, 1] = (m * xx).sum(axis=(1, 2)) / s * spacing[0] * 1e6
    return out


# ----------------------------------------------------------------------------------------------
# One session
# ----------------------------------------------------------------------------------------------

def session_rng(seed, asset_id):
    """Generator of a claim's seed, combined with the asset so that each session has its own
    stream (the claim's seed stays the first entropy word)."""
    return np.random.default_rng([seed, int(asset_id.replace("-", "")[:12], 16)])


def file_layout(f, depth=3):
    """Paths of the groups under processing/ and analysis/ down to the given depth, and the name
    and shape of each reference image, for the survey of what the files hold."""
    groups = []

    def walk(g, path, d):
        for k in g:
            o = g[k]
            if isinstance(o, h5py.Group):
                groups.append(f"{path}/{k}")
                if d < depth:
                    walk(o, f"{path}/{k}", d + 1)

    for top in ["processing", "analysis"]:
        if top in f:
            groups.append(top)
            walk(f[top], top, 1)
    ri = "processing/ophys/ImageSegmentation/PlaneSegmentation/reference_images"
    refs = []
    if ri in f:
        def visit(name, o):
            if isinstance(o, h5py.Dataset) and o.ndim >= 2:
                refs.append(f"{name} {o.shape}")
        f[ri].visititems(visit)
    return "; ".join(groups), "; ".join(refs)


def _text(v):
    return v.decode() if isinstance(v, bytes) else str(v)


def process_session(asset_id, seed_pc, seed_dec, with_centroids=True, n_shuffle=N_SHUFFLE, max_abs_dff=None):
    """All per-session measures used by the notebook. seed_pc is the seed of the first claim that
    uses place cells (fig1g-performance-neural-correlations) and drives the place-field shuffles;
    seed_dec is that of fig3d-decoder-healthy-above-chance and drives the decoder's chance shuffles.
    max_abs_dff, when given, leaves out the ROIs whose |dF/F| exceeds it (variant for the
    artefact ROIs, notebook finding-extreme-dff); the main analysis keeps every ROI."""
    rng = session_rng(seed_pc, asset_id)
    rng_dec = session_rng(seed_dec, asset_id)
    f = open_nwb(asset_id)
    meta = parse_description(_text(f["session_description"][()]))
    beh = load_behavior(f)
    out = dict(asset_id=asset_id, **meta, rate=beh["rate"])
    out["sex"] = _text(f["general/subject/sex"][()])
    out["layout"], out["reference_images"] = file_layout(f)
    out["pos_max_raw"] = float(np.nanmax(beh["pos_cm"]))
    out["nan_timestamps"] = int(np.isnan(beh["frame_t"]).sum() + np.isnan(beh["pos_t"]).sum())
    if out["nan_timestamps"]:
        out["n_cells"] = f["processing/ophys/DfOverF/RoiResponseSeries/data"].shape[1]
        f.close()
        return out          # session cannot be aligned (notebook, finding-nan-timestamps)
    beh = rescale_position(beh)
    out["pos_rescaled"] = beh["pos_rescaled"]
    out.update(behavior_summary(beh))
    fb = frame_behavior(beh)
    frame_on_grid = np.isin(np.round(beh["frame_t"] * 1000).astype(np.int64),
                            np.round(beh["pos_t"] * 1000).astype(np.int64)).mean()
    out.update(frame_on_grid=float(frame_on_grid), n_frames=len(beh["frame_t"]),
               frame_dt_median=float(np.median(np.diff(beh["frame_t"]))),
               frames_per_s=len(beh["frame_t"]) / (beh["frame_t"][-1] - beh["frame_t"][0]),
               frac_running=float(fb["running"].mean()),
               frames_outside_trials=int((fb["trial"] < 0).sum()))
    F = f["processing/ophys/DfOverF/RoiResponseSeries/data"][:].astype(np.float32)
    out["n_cells_file"] = F.shape[1]
    if max_abs_dff is not None:
        F = F[:, np.abs(F).max(axis=0) <= max_abs_dff]
    out.update(n_cells=F.shape[1], dff_min=float(F.min()), dff_max=float(F.max()),
               dff_median=float(np.median(F)), dff_nan=int(np.isnan(F).sum()))
    # speed check of the running epochs: fraction of frames inside 'running' epochs with speed > 5 cm/s
    run_ep = epoch_state(beh["run_on"], beh["run_off"], beh["frame_t"])
    out["run_epoch_agree"] = float(np.mean(run_ep == (fb["speed"] > RUN_THRESH_CM_S)))
    tm = trial_maps(F, fb)
    stab = within_session_stability(tm)
    pc = classify_place_cells(F, fb, beh["rate"], rng, n_shuffle=n_shuffle)
    maps_s = gaussian_filter1d(pc["maps"], 1.0, axis=1)
    is_pc = pc["methods"]["is_pc"]
    out.update(
        n_pc=int(is_pc.sum()), pc_ratio=100 * is_pc.mean(),
        n_pc_code=int(pc["code"]["is_pc"].sum()), pc_ratio_code=100 * pc["code"]["is_pc"].mean(),
        n_candidates=pc["n_candidates"], n_trans_cells=pc["methods"]["n_trans_cells"],
        stab_all=float(np.nanmean(stab)), stab_pc=float(np.nanmean(stab[is_pc])) if is_pc.any() else np.nan,
        stab_pc_code=float(np.nanmean(stab[pc["code"]["is_pc"]])) if pc["code"]["is_pc"].any() else np.nan,
        sigma_median=float(np.median(pc["sigma"])), n_empty_bins=pc["n_empty_bins"],
    )
    out.update(within_session_decoder(F, fb, tm, stab, beh["rate"], rng_dec))
    cen = roi_centroids(f, beh["grid_spacing"]) if with_centroids and max_abs_dff is None else None
    out.update(pairwise_summary(F, maps_s, is_pc, pc["methods"]["fields"], cen))
    # the same pairwise measures with the code's place cells (variant)
    pv = pairwise_summary(F, smooth_maps(pc["maps"], "boxcar"), pc["code"]["is_pc"], pc["code"]["fields"], None)
    out.update({f"code_{k}": v for k, v in pv.items() if k.startswith(("frac_", "share_", "fld_"))})
    f.close()
    return out


def process_all(asset_ids, seed_pc, seed_dec, workers=4, **kw):
    """Runs process_session over sessions in parallel processes, keeping the input order."""
    with ProcessPoolExecutor(workers) as ex:
        futs = [ex.submit(_safe_process, a, seed_pc, seed_dec, **kw) for a in asset_ids]
        return [fu.result() for fu in futs]


def _safe_process(asset_id, seed_pc, seed_dec, attempts=4, **kw):
    """process_session, tried again after a network error (up to `attempts` times, waiting 30 s
    more each time). A session that still fails returns its error in place of the result, so that
    the notebook can report it; the notebook stops if any remain. The result does not depend on
    the try, as each session's generators are made afresh from the seeds."""
    import time
    import traceback
    err = None
    for i in range(attempts):
        try:
            out = process_session(asset_id, seed_pc, seed_dec, **kw)
            out["attempts"] = i + 1
            return out
        except Exception:
            err = traceback.format_exc()
            time.sleep(30 * (i + 1))
    return dict(asset_id=asset_id, error=err, attempts=attempts)


# ----------------------------------------------------------------------------------------------
# Phases, groups and statistics
# ----------------------------------------------------------------------------------------------

def phase_methods(day):
    """Methods, Experimental stages & groups: healthy before injection (day <= 0), early <= 7 days,
    late > 7 to 28 days."""
    return "healthy" if day <= 0 else ("early" if day <= 7 else "late")


def phase_code_fig5(day):
    """Kiessler_Gjorgjieva utilities (claims header): early days 1 to 6, late from day 7."""
    return "healthy" if day <= 0 else ("early" if day <= 6 else "late")


def align_day(days):
    """Code, place_cell_transitions.quantify_place_cell_transitions(align_days=True): post-injection
    days to the 3-day grid; the last five sessions up to day 0 renumbered -4 .. 0."""
    d = np.array(days, dtype=int).copy()
    if 3 not in d:
        d[(d == 2) | (d == 4)] = 3
    for lo, hi, v in [(5, 7, 6), (8, 10, 9), (11, 13, 12), (14, 16, 15), (17, 19, 18), (20, 22, 21), (23, 25, 24)]:
        d[(d >= lo) & (d <= hi)] = v
    if 28 not in d:
        d[(d >= 26) & (d <= 28)] = 27
    pre = np.where(np.array(days) <= 0)[0]
    last5 = pre[-5:]
    d[last5] = np.arange(-len(last5) + 1, 1)
    d[pre[:-5]] = -99
    return d


def rm_anova(df, dv, between="group", within="phase", subject="mouse"):
    """Two-way mixed (repeated-measures) ANOVA with Greenhouse-Geisser correction (pingouin).
    Mice missing a phase are dropped (Prism would fit a mixed-effects model; assumption)."""
    import pingouin as pg
    d = df.dropna(subset=[dv])
    full = d.groupby(subject)[within].nunique()
    d = d[d[subject].isin(full[full == d[within].nunique()].index)]
    return pg.mixed_anova(data=d, dv=dv, within=within, between=between, subject=subject, correction=True)


def posthoc(df, dv, between="group", within="phase", subject="mouse"):
    """Pairwise comparisons for a two-way RM design. Which comparisons form the Tukey family is not
    stated (claims header): reading (a) Tukey-Kramer over all group x phase cell means; reading (b)
    Tukey-Kramer between groups within each phase, and Tukey-Kramer for phases within a group on
    the RM ANOVA's within-subject error (tukey_rm_within_group); paired t-tests with Bonferroni over
    the three phase pairs are a variant; and Bonferroni-corrected t-tests between groups over all
    between-group comparisons of all phases. The between-group Tukey tests and reading (a) treat
    cells as independent (assumption; Prism uses the RM ANOVA's error terms)."""
    from statsmodels.stats.multicomp import pairwise_tukeyhsd
    d = df.dropna(subset=[dv]).copy()
    rows = []
    d["cell"] = d[between].astype(str) + "|" + d[within].astype(str)
    if d["cell"].nunique() > 1:
        tk = pairwise_tukeyhsd(d[dv], d["cell"])
        tab = pd.DataFrame(tk._results_table.data[1:], columns=tk._results_table.data[0])
        for _, r in tab.iterrows():
            rows.append(dict(a=r["group1"], b=r["group2"], test="tukey_all_cells", p=float(r["p-adj"])))
    groups = [g for g in GROUP_ORDER if g in set(d[between])] + sorted(set(d[between]) - set(GROUP_ORDER))
    phases = [p for p in PHASE_ORDER if p in set(d[within])]
    n_between = 0
    tt = []
    for ph in phases:
        dp = d[d[within] == ph]
        if dp[between].nunique() > 1:
            tk = pairwise_tukeyhsd(dp[dv], dp[between])
            tab = pd.DataFrame(tk._results_table.data[1:], columns=tk._results_table.data[0])
            for _, r in tab.iterrows():
                rows.append(dict(a=f"{r['group1']}|{ph}", b=f"{r['group2']}|{ph}", test="tukey_within_phase",
                                 p=float(r["p-adj"])))
        for i, g1 in enumerate(groups):
            for g2 in groups[i + 1:]:
                x, y = dp[dp[between] == g1][dv], dp[dp[between] == g2][dv]
                if len(x) > 1 and len(y) > 1:
                    tt.append((f"{g1}|{ph}", f"{g2}|{ph}", stats.ttest_ind(x, y).pvalue))
                    n_between += 1
    for a, b, p in tt:
        rows.append(dict(a=a, b=b, test="bonferroni_between", p=min(1.0, p * n_between)))
    # Reading (b), phases within a group, as Tukey-Kramer on the RM ANOVA's within-subject error
    # (Prism's comparisons within each group of a two-way RM design): mice with every phase, error
    # SS pooled over groups with df sum (n_g - 1)(k - 1), q = |difference| / sqrt(MS / n_g) on the
    # studentized range of k phases.
    wide = d.pivot_table(index=[subject, between], columns=within, values=dv)[phases].dropna()
    k = len(phases)
    if k > 1 and len(wide):
        gl = wide.index.get_level_values(between)
        ss, df_err = 0.0, 0
        for g in groups:
            x = wide[gl == g].to_numpy()
            if len(x) > 1:
                e = x - x.mean(axis=1, keepdims=True) - x.mean(axis=0, keepdims=True) + x.mean()
                ss += float((e ** 2).sum())
                df_err += (len(x) - 1) * (k - 1)
        ms = ss / df_err if df_err else np.nan
        for g in groups:
            x = wide[gl == g]
            if len(x) > 1 and df_err:
                for i, p1 in enumerate(phases):
                    for p2 in phases[i + 1:]:
                        q = abs(x[p1].mean() - x[p2].mean()) / np.sqrt(ms / len(x))
                        rows.append(dict(a=f"{g}|{p1}", b=f"{g}|{p2}", test="tukey_rm_within_group",
                                         p=float(stats.studentized_range.sf(q, k, df_err))))
    for g in groups:
        dg = d[d[between] == g].pivot_table(index=subject, columns=within, values=dv)
        pairs = [(p1, p2) for i, p1 in enumerate(phases) for p2 in phases[i + 1:]]
        for p1, p2 in pairs:
            if p1 in dg and p2 in dg:
                m = dg[[p1, p2]].dropna()
                if len(m) > 1:
                    p = stats.ttest_rel(m[p1], m[p2]).pvalue
                    rows.append(dict(a=f"{g}|{p1}", b=f"{g}|{p2}", test="paired_bonferroni_within_group",
                                     p=min(1.0, p * len(pairs))))
    return pd.DataFrame(rows)


def get_p(ph, a, b, test):
    """p of the comparison a against b (either order) under a test of posthoc()."""
    m = ph[(ph.test == test) & (((ph.a == a) & (ph.b == b)) | ((ph.a == b) & (ph.b == a)))]
    return float(m.p.iloc[0]) if len(m) else np.nan


# Imaged neurons per session (Supplementary Table S2), in session order, for the data check.
TABLE_S2_NEURONS = {
    33: [407, 385, 426, 382, 347, 312, 379, 352, 359, 307],
    41: [1313, 1116, 1048, 1321, 1282, 948, 880, 1298, 776, 873, 905, 952],
    63: [89, 115, 105, 96, 113, 56, 54, 40, 36, 88, 160, 210, 168, 199],
    69: [812, 880, 1220, 679, 936, 1092, 945, 1092, 759, 1065, 1251, 1586, 1323, 1230, 901],
    83: [564, 585, 545, 547, 577, 655, 543, 490, 532, 485, 661, 534, 570, 781, 702, 628, 609, 654, 636],
    85: [537, 687, 653, 423, 524, 443, 424, 653, 688, 728, 615, 618, 491, 699, 754, 444],
    86: [682, 773, 795, 804, 717, 809, 726, 785, 708, 689, 708, 733, 708, 713, 727, 783],
    89: [163, 170, 167, 152, 150, 169, 116, 103, 88, 117, 155, 65, 96, 168, 160, 166, 176, 185, 199],
    90: [769, 711, 605, 767, 651, 706, 480, 845, 765, 753, 937, 573, 739, 663, 770, 747],
    91: [1197, 1224, 1143, 1183, 1298, 1113, 1082, 1176, 1252, 1204, 999, 1650, 1258, 1620, 1278],
    93: [1372, 1264, 1272, 1520, 1482, 1440, 1408, 1485, 1452, 1530, 1592, 1497, 1538, 1447, 1515],
    95: [550, 710, 678, 712, 624, 755, 860, 690, 596, 781, 884, 811, 991, 1098, 1028, 767, 951, 821],
    108: [941, 1241, 688, 958, 863, 1097, 848, 1251, 1264, 1403, 1249, 947, 1430, 1023, 1236],
    110: [407, 460, 486, 411, 443, 555, 544, 423, 491, 346, 620, 471, 534, 422, 483],
    111: [415, 508, 460, 512, 622, 659, 631, 663, 572, 779, 707, 849, 711, 569, 737],
    113: [1076, 1006, 994, 747, 738, 515, 719, 769, 788, 857, 900, 809, 609, 821, 640],
    114: [634, 825, 751, 601, 506, 561, 523, 627, 701, 805, 703, 703, 557, 591],
    115: [380, 415, 421, 338, 298, 331, 302, 443, 257, 393, 434, 464, 470, 432, 396],
    116: [947, 931, 860, 849, 894, 872, 734, 969, 969, 652, 1051, 978, 1006, 868, 928],
    122: [439, 413, 398, 434, 390, 401, 391, 451, 455, 486, 520, 476, 342, 414, 432],
}


def pearson_ci(x, y):
    """Pearson r, p and the 95% confidence interval from the Fisher z transform."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    r, p = stats.pearsonr(x, y)
    z, se = np.arctanh(r), 1 / np.sqrt(len(x) - 3)
    return dict(r=r, p=p, lo=np.tanh(z - 1.96 * se), hi=np.tanh(z + 1.96 * se), n=len(x))


def per_mouse_phase(df, cols, phase_col="phase"):
    """Session values averaged per mouse and phase (Methods, Data management and statistical
    analysis: analyses per session, averaged across days of each phase)."""
    g = df.groupby(["mouse", "group", phase_col])[cols].mean().reset_index()
    return g.rename(columns={phase_col: "phase"})
