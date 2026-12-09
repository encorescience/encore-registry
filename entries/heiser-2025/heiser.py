"""Loading and per-session measures for Heiser et al. (2025) on DANDI:001184.

Heiser, Kiessler, Roggenbach, Ibanez, Wieckhorst, Helmchen, Gjorgjieva & Wahl (2025), "Brain-wide
microstrokes affect the stability of memory circuits in the hippocampus", Nature Communications,
doi:10.1038/s41467-025-58688-4.

Each NWB file of the dandiset holds one session of one mouse: dF/F of the CaImAn ROIs (frames x ROIs,
on the 8 ms behaviour clock), ROI masks, VR position and speed (125 Hz), lick, reward-zone and running
intervals, trials (one corridor traversal each) and the session's lick spatial information (`si_perf`).
The session's phase and day after injection are in `session_description`. The files hold no
cross-session cell matches, no CASCADE spike probabilities, no raw movie and no histology.

Where each parameter comes from:
- Bins: 80 bins of 5 cm over the 4 m corridor; running frames only, a frame running when the mean
  speed since the previous frame is above 5 cm/s (Methods, Linear corridor analysis; code
  hheise_placecell.Synchronization, running_thresh 5.0).
- Spatial maps: per trial, the mean dF/F of the running frames in each bin, then the mean over trials
  (code pc_classifier.bin_activity_to_vr and BinnedActivity.get_trial_avg).
- Place cells (Methods, Linear corridor analysis, paragraph 1; claims header): smoothing with a
  Gaussian of sigma 5 cm (1 bin), putative fields above 25% of max minus baseline (mean of the lowest
  quarter of bins), at least 15 cm (3 bins), mean dF/F in the field 6 times that outside all putative
  fields, significant transients (at least 0.5 s above 3 sigma, sigma from the FWHM of a Gaussian KDE
  of the trace) for at least 20% of the running frames in the field, p_pf <= 0.05 from 1000 shuffles
  of 50-frame pieces. How the pieces are shuffled (within each trial), that the transient trace is not
  shuffled, and the order of the criteria are from the code (pc_classifier.perform_bootstrapping,
  run_classifier, apply_pf_criteria). The code's parameter file
  (place_cell_params.txt: boxcar smoothing of 3 bins each side, 4 sigma, 7 times) is run as the
  variant `code`.
- The KDE of the noise estimate is computed on the code's grid of 1000 points from a histogram of the
  trace convolved with the Gaussian kernel of Scott's bandwidth (scipy's default), a standard numerical
  shortcut for scipy.stats.gaussian_kde that cannot change a transient by more than one grid step.
- Within-session stability (Methods, paragraph 2): Pearson r of the trial-averaged maps (smoothed,
  sigma 1 bin) between first and second halves of the trials and between odd and even trials, Fisher
  z, averaged. The code computes it on CASCADE spike rates, which the dandiset does not hold; the
  Methods' dF/F maps are used.
- Bayesian decoder (Methods, Bayesian decoder; code hheise_decoder.py and decoder_params.txt): top 100
  cells by within-session stability, running frames only, per-trial maps smoothed with a Gaussian of
  1 bin, per-bin SD floored at the cell's mean SD, mean dF/F over t +- 0.5 s, occupancy prior from the
  training trials, leave one trial out. Accuracy is the fraction of decoded frames whose bin is exact;
  reward-zone sensitivity is the fraction of in-zone frames predicted in a zone, zones widened by one
  bin each side (hheise_decoder.quantify_error). Frames within 0.5 s of either end of the test trial
  are not decoded (estimate_position leaves them NaN); they are left out of both metrics.
- Pairwise activity (Methods, Analysis of pairwise firing activity; claims header): Pearson r of the
  dF/F traces of all pairs of imaged cells per session; a pair is highly correlated when its r is
  above the session's 95th percentile.
- Reward zones: 40 cm wide, centred at 30, 137, 243 and 350 cm (Methods, Virtual environment and task).
- Groups: Table S2 of the paper. Sham-operated mice (no injection): 91, 111, 115, 122 (code
  hheise_grouping.BehaviorGrouping, hard-coded).
"""
from __future__ import annotations

import ast
import datetime
import json
import urllib.request

import h5py
import numpy as np
import remfile
from scipy.ndimage import gaussian_filter1d

DANDISET = "001184"
VERSION = "0.240829.1458"
API = "https://api.dandiarchive.org/api"

N_BINS = 80
BIN_CM = 5.0
RZ_CENTRES_CM = np.array([30.0, 137.0, 243.0, 350.0])
RZ_HALF_CM = 20.0

# Table S2 of the paper (ID, sex, group). Mouse 121 is in the dandiset but not in Table S2.
TABLE_S2 = {
    33: ("M", "Sham"), 41: ("F", "No Recovery"), 63: ("F", "No Recovery"), 69: ("M", "No Recovery"),
    83: ("F", "Sham"), 85: ("F", "Recovery"), 86: ("F", "Recovery"), 89: ("F", "Recovery"),
    90: ("F", "Recovery"), 91: ("M", "Sham"), 93: ("M", "Sham"), 95: ("F", "Sham"), 108: ("F", "Sham"),
    110: ("F", "No Recovery"), 111: ("F", "Sham"), 113: ("F", "Recovery"), 114: ("F", "Sham"),
    115: ("F", "Sham"), 116: ("M", "Sham"), 122: ("F", "Sham"),
}
SHAM_OPERATED = [91, 111, 115, 122]
# Methods, Training protocol: mice with anticipatory licking.
ANTICIPATORY = [33, 69, 91, 93, 110, 122]

# Place cell parameter sets: the Methods (main) and the code's parameter file (variant).
PC_PARAMS = {
    "methods": dict(smooth="gauss", trans_thresh=3.0, fluo_infield=6.0),
    "code": dict(smooth="box", trans_thresh=4.0, fluo_infield=7.0),
}
PC_COMMON = dict(place_thresh=0.25, bin_base=0.25, min_bins=3, trans_time=0.2, trans_length_s=0.5,
                 split=50, n_iter=1000, p_max=0.05)


def _get_json(url):
    with urllib.request.urlopen(url) as r:
        return json.load(r)


def list_assets():
    """All assets of the pinned version, with mouse, date, phase and day parsed from the path."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        page = _get_json(url)
        out += page["results"]
        url = page["next"]
    return sorted(out, key=lambda a: a["path"])


def s3_url(asset_id):
    """The asset's S3 location, from its metadata (contentUrl), for streaming."""
    meta = _get_json(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/{asset_id}/")
    return next(u for u in meta["contentUrl"] if "s3" in u and "amazonaws" in u)


def open_nwb(asset_id):
    return h5py.File(remfile.File(s3_url(asset_id)), "r")


def session_info(f):
    """Mouse, date, phase and day after injection from the file's session_description."""
    d = eval(f["session_description"][()].decode(), {"datetime": datetime})
    return dict(mouse=int(d["Mouse"]), date=str(d["Date"]), phase=d["Phase"],
                day=int(d["Days after microsphere injection"]))


def _intervals(f, name):
    g = f[f"processing/behavior/BehavioralEpochs/{name}"]
    return g["data"][:], g["timestamps"][:]


def load_behaviour(f):
    """Behaviour of one session: position (cm) and speed (cm/s) at 125 Hz, lick onsets, trials."""
    b = "processing/behavior/"
    t = f[b + "Position/SpatialSeries/timestamps"][:]
    if not np.all(np.isfinite(t)):
        raise ValueError("behaviour timestamps are not finite; the session cannot be aligned")
    pos = f[b + "Position/SpatialSeries/data"][:, 0] * 100.0
    # 18 sessions store position on a 0 to 170 cm scale, with the reward zones scaled by 170/400
    # (finding-short-corridor). The code bins VR position in VR units, independent of the length
    # (hheise_placecell.Synchronization: np.linspace(-10, 110, n_bins)), so position is rescaled to the
    # 400 cm corridor.
    length = 170.0 if np.nanmax(pos) < 175.0 else 400.0
    pos = pos * 400.0 / length
    speed = f[b + "BehavioralTimeSeries/speed/data"][:, 0] * 100.0
    d, ts = _intervals(f, "licking")
    licks = ts[d == 1]
    tr = f["intervals/trials"]
    return dict(t=t, pos=pos, speed=speed, licks=licks, lick_pos=np.interp(licks, t, pos),
                trial_start=tr["start_time"][:], trial_stop=tr["stop_time"][:],
                si=float(tr["si_perf"][0]), length=length, rate=float(f["general/optophysiology/CA1/imaging_rate"][()]))


def frame_alignment(f, beh):
    """Frame times, position, trial and running mask per imaging frame.

    The frame timestamps lie on the 125 Hz behaviour clock. A frame is running when the mean speed of the
    behaviour samples from the previous frame up to it is above 5 cm/s (code Synchronization.make); the
    first frame of each trial counts as running, as in the code.
    """
    ft = f["processing/ophys/DfOverF/RoiResponseSeries/timestamps"][:]
    idx = np.searchsorted(beh["t"], ft)
    idx = np.clip(idx, 0, len(beh["t"]) - 1)
    trial = np.searchsorted(beh["trial_start"], ft, side="right") - 1
    csum = np.concatenate([[0.0], np.cumsum(beh["speed"])])
    run = np.ones(len(ft), dtype=bool)
    same = np.r_[False, trial[1:] == trial[:-1]]
    lo, hi = idx[:-1], idx[1:]
    mean_speed = (csum[hi] - csum[lo]) / np.maximum(hi - lo, 1)
    run[1:] = np.where(same[1:], mean_speed > 5.0, True)
    pos = beh["pos"][idx]
    bins = np.clip((pos / BIN_CM).astype(int), 0, N_BINS - 1)
    return dict(ft=ft, trial=trial, run=run, pos=pos, bin=bins, n_trials=len(beh["trial_start"]))


def rz_mask_cm(x):
    return np.any(np.abs(np.asarray(x)[..., None] - RZ_CENTRES_CM) <= RZ_HALF_CM, axis=-1)


# ---------------------------------------------------------------- spatial maps and place cells

class Binner:
    """Per-trial bin means of running frames, as code bin_activity_to_vr, for many traces at once."""

    def __init__(self, al):
        sel = np.where(al["run"])[0]
        key = al["trial"][sel] * N_BINS + al["bin"][sel]
        order = np.argsort(key, kind="stable")
        self.frames = sel[order]
        k = key[order]
        self.starts = np.r_[0, np.where(np.diff(k) != 0)[0] + 1]
        self.keys = k[self.starts]
        self.counts = np.diff(np.r_[self.starts, len(k)])
        self.n_trials = al["n_trials"]
        self.trial_of_frame = al["trial"]
        # running frames per bin over all trials (occupancy)
        self.occ = np.bincount(self.keys % N_BINS, weights=self.counts, minlength=N_BINS)

    def per_trial(self, X, frames=None):
        """X: (frames, cells). Returns (cells, bins, trials) of per-trial bin means, NaN where empty."""
        fr = self.frames if frames is None else frames
        sums = np.add.reduceat(X[fr], self.starts, axis=0)
        means = sums / self.counts[:, None]
        out = np.full((X.shape[1], N_BINS * self.n_trials), np.nan, dtype=np.float32)
        tr, b = self.keys // N_BINS, self.keys % N_BINS
        out[:, b * self.n_trials + tr] = means.T
        return out.reshape(X.shape[1], N_BINS, self.n_trials)

    def trial_avg(self, X, frames=None):
        with np.errstate(invalid="ignore"):
            return np.nanmean(self.per_trial(X, frames), axis=2)


def smooth_map(m, kind):
    """Gaussian of 1 bin (Methods) or the code's boxcar of 3 bins each side (pc_classifier.smooth_trace)."""
    if kind == "gauss":
        return gaussian_filter1d(m, 1, axis=-1)
    n = m.shape[-1]
    out = np.empty_like(m)
    for i in range(n):
        out[..., i] = np.mean(m[..., max(i - 3, 0):min(i + 3, n)], axis=-1)
    return out


def noise_sigma(X):
    """Noise level per cell from the FWHM of a Gaussian KDE of its dF/F (code TransientOnly.make)."""
    n = X.shape[0]
    sig = np.empty(X.shape[1])
    for j in range(X.shape[1]):
        x = X[:, j]
        lo, hi = float(x.min()), float(x.max())
        grid = np.linspace(lo, hi, 1000)
        step = grid[1] - grid[0]
        h, _ = np.histogram(x, bins=1000, range=(lo - step / 2, hi + step / 2))
        bw = np.std(x, ddof=1) * n ** (-1 / 5)
        y = gaussian_filter1d(h.astype(float), max(bw / step, 1e-3), mode="constant")
        ym = y.argmax()
        above = np.abs(y[ym:] - y.max() / 2).argmin()
        below = np.abs(y[:ym] - y.max() / 2).argmin() if ym > 0 else 0
        sig[j] = (grid[above + ym] - grid[below]) / 2.3548
    return sig


def transient_mask(X, sigma, thresh, min_frames):
    """Frames in runs of at least min_frames above thresh*sigma, per cell (code TransientOnly)."""
    above = X >= (thresh * sigma)[None, :]
    out = np.zeros_like(above)
    for j in range(X.shape[1]):
        a = above[:, j]
        if not a.any():
            continue
        d = np.diff(np.r_[0, a.astype(np.int8), 0])
        s, e = np.where(d == 1)[0], np.where(d == -1)[0]
        for s0, e0 in zip(s, e):
            if e0 - s0 >= min_frames:
                out[s0:e0, j] = True
    return out


def find_fields(smooth, trans_frac_num, occ, fluo_infield, min_bins=3, place_thresh=0.25, bin_base=0.25,
                trans_time=0.2):
    """Vectorised code run_classifier on smoothed maps (cells, bins).

    trans_frac_num: (cells, bins) running frames with a significant transient per bin; occ: running
    frames per bin. Returns a bool per cell (any field passes all three criteria) and the list of
    (cell, first bin, last bin) of passing fields.
    """
    n, nb = smooth.shape
    fmax = smooth.max(axis=1)
    k = int(np.round(nb * bin_base))
    fbase = np.sort(smooth, axis=1)[:, :k].mean(axis=1)
    thr = (fmax - fbase) * place_thresh + fbase
    M = smooth >= thr[:, None]
    starts = M & ~np.c_[np.zeros((n, 1), bool), M[:, :-1]]
    lab = (np.cumsum(starts.ravel()) * M.ravel()).reshape(n, nb)
    nl = lab.max()
    if nl == 0:
        return np.zeros(n, bool), []
    L = lab.ravel()
    length = np.bincount(L, minlength=nl + 1)
    s_in = np.bincount(L, weights=smooth.ravel(), minlength=nl + 1)
    t_in = np.bincount(L, weights=trans_frac_num.ravel(), minlength=nl + 1)
    o_in = np.bincount(L, weights=np.broadcast_to(occ, (n, nb)).ravel(), minlength=nl + 1)
    row = np.zeros(nl + 1, int)
    row[L] = np.repeat(np.arange(n), nb)
    first = np.full(nl + 1, nb)
    last = np.full(nl + 1, -1)
    cols = np.tile(np.arange(nb), n)
    np.minimum.at(first, L, cols)
    np.maximum.at(last, L, cols)
    out_mask = ~M
    n_out = out_mask.sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        mean_out = np.where(n_out > 0, (smooth * out_mask).sum(axis=1) / np.maximum(n_out, 1), np.nan)
        mean_in = s_in / np.maximum(length, 1)
        frac = t_in / np.maximum(o_in, 1)
    ok = (length >= min_bins) & (mean_in >= fluo_infield * mean_out[row]) & (frac >= trans_time)
    ok[0] = False
    passed = np.zeros(n, bool)
    passed[row[ok]] = True
    fields = [(int(row[i]), int(first[i]), int(last[i])) for i in np.where(ok)[0]]
    return passed, fields


def place_cells(X, al, binner, rngs, variants=("methods", "code"), n_iter=1000):
    """Place cell classification under each parameter set and each random generator.

    Returns {(rng index, variant): dict(is_pc, fields, p)} and the raw trial-averaged maps.
    """
    rate = al["rate"]
    min_frames = int(PC_COMMON["trans_length_s"] / (1.0 / rate))
    sig = noise_sigma(X)
    raw = binner.trial_avg(X)
    run_frames = binner.frames
    run_bin = al["bin"][run_frames]
    trial = al["trial"]
    bounds = np.r_[0, np.where(np.diff(trial) != 0)[0] + 1, len(trial)]
    prep = {}
    for v in variants:
        P = PC_PARAMS[v]
        tm = transient_mask(X, sig, P["trans_thresh"], min_frames)
        tnum = np.zeros((X.shape[1], N_BINS))
        for b in range(N_BINS):
            tnum[:, b] = tm[run_frames[run_bin == b]].sum(axis=0)
        passed, fields = find_fields(smooth_map(raw, P["smooth"]), tnum, binner.occ, P["fluo_infield"])
        prep[v] = (tnum, passed, fields)
    cand = np.where(np.any([prep[v][1] for v in variants], axis=0))[0]
    Xc = np.ascontiguousarray(X[:, cand])
    out = {}
    for k, rng in enumerate(rngs):
        counts = {v: np.zeros(len(cand)) for v in variants}
        for it in range(n_iter if len(cand) else 0):
            src = np.arange(len(trial))
            for a, b in zip(bounds[:-1], bounds[1:]):
                n = b - a
                clean = n - n % PC_COMMON["split"]
                pieces = [np.arange(a + i, a + i + PC_COMMON["split"]) for i in range(0, clean, PC_COMMON["split"])]
                pieces.append(np.arange(a + clean, b))
                order = rng.permutation(len(pieces))
                src[a:b] = np.concatenate([pieces[o] for o in order])
            sh = binner.trial_avg(Xc, frames=src[binner.frames])
            for v in variants:
                P = PC_PARAMS[v]
                p, _ = find_fields(smooth_map(sh, P["smooth"]), prep[v][0][cand], binner.occ, P["fluo_infield"])
                counts[v] += p
        for v in variants:
            tnum, passed, fields = prep[v]
            pval = np.full(X.shape[1], np.nan)
            pval[cand] = counts[v] / n_iter
            is_pc = passed & (np.nan_to_num(pval, nan=1.0) <= PC_COMMON["p_max"])
            out[(k, v)] = dict(is_pc=is_pc, fields=[fd for fd in fields if is_pc[fd[0]]], p=pval)
    return out, raw


def com_cm(smap, first, last):
    """Centre of mass of a field on the smoothed map, in cm (code PlaceCell.make, compute_pf_com)."""
    w = np.clip(smap[first:last + 1], 0, None)
    b = np.arange(first, last + 1)
    c = (w * b).sum() / w.sum() if w.sum() > 0 else b.mean()
    return (c + 0.5) * BIN_CM


def within_session_stability(per_trial):
    """Fisher-z mean of first/second-half and odd/even correlations of smoothed maps (Methods)."""
    sm = gaussian_filter1d(np.nan_to_num(per_trial), 1, axis=1)
    nt = sm.shape[2]
    h = int(np.round(nt / 2))

    def rows_r(a, b):
        a = a - a.mean(1, keepdims=True)
        b = b - b.mean(1, keepdims=True)
        with np.errstate(invalid="ignore", divide="ignore"):
            return (a * b).sum(1) / np.sqrt((a * a).sum(1) * (b * b).sum(1))

    r1 = rows_r(sm[:, :, :h].mean(2), sm[:, :, h:].mean(2))
    r2 = rows_r(sm[:, :, ::2].mean(2), sm[:, :, 1::2].mean(2))
    with np.errstate(divide="ignore"):
        z = np.arctanh(np.clip(np.vstack([r1, r2]), -0.999999, 0.999999))
    return np.mean(z, axis=0)


# ---------------------------------------------------------------- decoder

def rz_bins_widened():
    lo = (RZ_CENTRES_CM - RZ_HALF_CM) / BIN_CM - 1
    hi = (RZ_CENTRES_CM + RZ_HALF_CM) / BIN_CM + 1
    return np.stack([lo, hi], 1)


def in_rz_bins(y):
    b = rz_bins_widened()
    return np.any((b[:, 0][:, None] <= y[None, :]) & (y[None, :] < b[:, 1][:, None]), axis=0)


def decode_within(X, al, binner, stability, n_cells=100, rate=29.96):
    """Leave-one-trial-out Bayesian decoder (Methods; code BayesianDecoderWithinSession).

    Returns mean accuracy and reward-zone sensitivity over test trials, and the number of trials.
    """
    order = np.argsort(-np.nan_to_num(stability, nan=-np.inf))
    cells = order[:n_cells]
    per_trial = binner.per_trial(X[:, cells])          # (cells, bins, trials)
    run = al["run"]
    trial_run = al["trial"][run]
    bin_run = al["bin"][run]
    Xr = X[run][:, cells]
    win = int(np.round(rate * 0.5))
    occ_trial = np.zeros((binner.n_trials, N_BINS))
    np.add.at(occ_trial, (binner.keys // N_BINS, binner.keys % N_BINS), binner.counts)
    accs, sens = [], []
    for tt in range(binner.n_trials):
        test = trial_run == tt
        if test.sum() <= 2 * win + 1:
            continue
        train = np.arange(binner.n_trials) != tt
        sm = gaussian_filter1d(np.nan_to_num(per_trial[:, :, train]), 1, axis=1)
        mu = sm.mean(2)
        sd = sm.std(2)
        msd = sd.mean(1, keepdims=True)
        sd = np.where(sd < msd, msd, sd)
        occ = occ_trial[train].sum(0)
        occ = occ / occ.sum()
        y = Xr[test]
        cs = np.cumsum(np.vstack([np.zeros((1, y.shape[1])), y]), axis=0)
        t_idx = np.arange(win, len(y) - win)
        wm = (cs[t_idx + win + 1] - cs[t_idx - win]) / (2 * win + 1)   # (t, cells)
        lp = -0.5 * np.log(2 * np.pi * sd ** 2)[None] - (wm[:, :, None] - mu[None]) ** 2 / (2 * sd[None] ** 2)
        lp = lp - lp.max(axis=2, keepdims=True)
        with np.errstate(divide="ignore"):
            tot = np.nansum(lp, axis=1) + np.log(occ)[None]
        pred = tot.argmax(1)
        true = bin_run[test][t_idx]
        accs.append(np.mean(pred == true))
        rz_t = in_rz_bins(true)
        if rz_t.any():
            sens.append(np.mean(in_rz_bins(pred)[rz_t]))
    return float(np.mean(accs)) if accs else np.nan, float(np.mean(sens)) if sens else np.nan, len(accs)


# ---------------------------------------------------------------- one session

def lick_si(beh, n_bins=120, length_cm=400.0):
    """Spatial information of the lick histogram (Methods, Training protocol, equation 1)."""
    nt = len(beh["trial_start"])
    lick_tr = np.searchsorted(beh["trial_start"], beh["licks"], side="right") - 1
    lb = np.clip((beh["lick_pos"] / (length_cm / n_bins)).astype(int), 0, n_bins - 1)
    hit = np.zeros((nt, n_bins), bool)
    hit[lick_tr, lb] = True
    lam = hit.mean(0)
    occ = np.bincount(np.clip((beh["pos"] / (length_cm / n_bins)).astype(int), 0, n_bins - 1), minlength=n_bins)
    p = occ / occ.sum()
    lbar = (p * lam).sum()
    with np.errstate(divide="ignore", invalid="ignore"):
        terms = p * lam / lbar * np.log2(lam / lbar)
    return float(np.nansum(terms))


def process_session(asset, seeds, n_iter=1000, variants=("methods", "code")):
    """All per-session measures used by the notebooks. Streams one file.

    seeds: one seed per generator of the place cell shuffles; each gives its own place cell measures.
    Returns a dict of session measures, with the place cell measures under "pc" keyed by
    (seed index, variant).
    """
    f = open_nwb(asset["asset_id"])
    info = session_info(f)
    beh = load_behaviour(f)
    al = frame_alignment(f, beh)
    al["rate"] = beh["rate"]
    X = f["processing/ophys/DfOverF/RoiResponseSeries/data"][:].astype(np.float32)
    f.close()
    n_cells = X.shape[1]
    binner = Binner(al)
    rngs = [np.random.default_rng(s) for s in seeds]
    pcs, raw = place_cells(X, al, binner, rngs, variants=variants, n_iter=n_iter)
    per_trial = binner.per_trial(X)
    stab = within_session_stability(per_trial)
    acc, sens, n_dec = decode_within(X, al, binner, stab, rate=beh["rate"])
    C = np.corrcoef(X.T)
    iu = np.triu_indices(n_cells, 1)
    r = C[iu]
    del C
    r95 = np.nanpercentile(r, 95)
    hi = r > r95
    S = np.corrcoef(smooth_map(raw, "gauss"))
    rs = S[iu]
    del S
    his = rs > np.nanpercentile(rs, 95)
    edges = np.linspace(-0.2, 1.0, 241)
    res = dict(info, path=asset["path"], corridor_cm=beh["length"], n_cells=n_cells, n_frames=X.shape[0], n_trials=al["n_trials"],
               si=beh["si"], si_recomputed=lick_si(beh), rate=beh["rate"],
               n_licks=len(beh["licks"]),
               licks_in_rz=float(np.mean(rz_mask_cm(beh["lick_pos"]))) if len(beh["licks"]) else np.nan,
               licks_per_trial=len(beh["licks"]) / al["n_trials"],
               speed_mean=float(np.mean(beh["speed"])),
               speed_running=float(np.mean(beh["speed"][beh["speed"] > 5])),
               frac_running_frames=float(al["run"].mean()),
               stab_mean_all=float(np.nanmean(stab)),
               dec_acc=acc, dec_sens=sens, dec_trials=n_dec,
               mean_r=float(np.nanmean(r)), r95=float(r95),
               spatial_r95=float(np.nanpercentile(rs, 95)),
               hist_all=np.histogram(r, edges)[0], pc={})
    for (k, v), pc in pcs.items():
        is_pc = pc["is_pc"]
        a, b = is_pc[iu[0]], is_pc[iu[1]]
        pcpc, ncnc = a & b, ~a & ~b
        smv = smooth_map(raw, PC_PARAMS[v]["smooth"])
        hi_cells = set(np.r_[iu[0][pcpc & hi], iu[1][pcpc & hi]].tolist())
        his_cells = set(np.r_[iu[0][pcpc & his], iu[1][pcpc & his]].tolist())
        fields = [(c, com_cm(smv[c], a0, b0)) for (c, a0, b0) in pc["fields"]]
        res["pc"][(k, v)] = dict(
            pc_ratio=float(is_pc.mean()), n_pc=int(is_pc.sum()),
            stab_mean_pc=float(np.nanmean(stab[is_pc])) if is_pc.any() else np.nan,
            n_pcpc=int(pcpc.sum()),
            frac_pcpc_above=float(hi[pcpc].mean()) if pcpc.any() else np.nan,
            frac_ncnc_above=float(hi[ncnc].mean()) if ncnc.any() else np.nan,
            share_pcpc_among_above=float(pcpc[hi].mean()),
            share_pcpc_all=float(pcpc.mean()),
            hist_pcpc=np.histogram(r[pcpc], edges)[0], hist_ncnc=np.histogram(r[ncnc], edges)[0],
            fields_hi=[x for x in fields if x[0] in hi_cells],
            fields_hispatial=[x for x in fields if x[0] in his_cells],
            fields_all=fields)
    return res


# ---------------------------------------------------------------- the whole dandiset

def _worker(args):
    import os
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    asset, seeds, n_iter, variants = args
    try:
        return process_session(asset, seeds, n_iter=n_iter, variants=variants)
    except Exception as e:  # reported, never replaced by a default
        return dict(path=asset["path"], error=repr(e))


def process_all(assets, seeds_of, n_iter=1000, workers=4, variants=("methods", "code")):
    """Run process_session on every asset in parallel. seeds_of(i) gives the seeds of the i-th asset."""
    from concurrent.futures import ProcessPoolExecutor
    jobs = [(a, seeds_of(i), n_iter, variants) for i, a in enumerate(assets)]
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_worker, jobs, chunksize=1))


# ---------------------------------------------------------------- tables and statistics

PHASES = ["healthy", "early post-stroke", "late post-stroke"]
GROUPS3 = ["Sham", "Recovery", "No Recovery"]


def session_table(results, pc_key=(0, "methods")):
    """One row per session of the 20 mice of Table S2, with group and the place cell measures of pc_key."""
    import pandas as pd
    rows = []
    for r in results:
        if "error" in r:
            continue
        row = {k: v for k, v in r.items() if k not in ("pc", "hist_all")}
        row.update({k: v for k, v in r["pc"][pc_key].items() if not k.startswith(("hist", "fields"))})
        rows.append(row)
    df = pd.DataFrame(rows)
    df = df[df.mouse.isin(TABLE_S2)].copy()
    df["group"] = df.mouse.map(lambda m: TABLE_S2[m][1])
    df["group2"] = np.where(df.group == "Sham", "Sham", "Stroke")
    df["code_phase"] = np.select([df.day <= 0, df.day <= 6], ["healthy", "early post-stroke"], "late post-stroke")
    return df.sort_values(["mouse", "day"]).reset_index(drop=True)


def last_healthy(df, n=3):
    """The last n healthy sessions of each mouse (code: avg_over_columns last3, hheise_grouping pre_days=3)."""
    h = df[df.phase == "healthy"].sort_values(["mouse", "day"])
    return h.groupby("mouse").tail(n)


def per_mouse_phase(df, value, phase_col="phase", healthy_last3=False, group_col="group"):
    """Mean of value per mouse and phase (Methods: analyses per session, averaged across days of each phase)."""
    d = df.copy()
    if healthy_last3:
        keep = last_healthy(d).index
        d = d[(d[phase_col] != "healthy") | d.index.isin(keep)]
    return d.groupby(["mouse", group_col, phase_col], as_index=False)[value].mean().rename(
        columns={phase_col: "phase", group_col: "group"})


def mixed_cells(long, value, between="group", within="phase", subject="mouse"):
    """Linear mixed model value ~ between x within cell means + random intercept per subject (REML).

    Stands in for Prism's two-way repeated-measures ANOVA / mixed-effects model, which the paper ran
    with missing values. Returns cell labels, estimates, covariance and residual df.
    """
    import statsmodels.formula.api as smf
    d = long.dropna(subset=[value]).copy()
    d["cell"] = d[between].astype(str) + " | " + d[within].astype(str)
    m = smf.mixedlm(f"{value} ~ C(cell) - 1", d, groups=d[subject]).fit(reml=True)
    names = [n for n in m.params.index if n.startswith("C(cell)")]
    est = m.params[names].values
    cov = m.cov_params().loc[names, names].values
    labels = [n[len("C(cell)["):-1] for n in names]
    dfree = len(d) - len(labels) - (d[subject].nunique() - d[between].nunique())
    if not m.converged:
        print(f"note: the mixed model of {value} did not converge; its comparisons are approximate")
    return labels, est, cov, max(dfree, 1)


def pairwise(long, value, between="group", within="phase", subject="mouse", pairs=None):
    """Pairwise comparisons of cell means from mixed_cells.

    p_tukey_all: Tukey-Kramer over all cell means (claims header, reading a); p_tukey_slice: Tukey over
    the means of one slice (groups within a phase, or phases within a group; reading b); p_bonf_slice:
    Bonferroni over the comparisons of the slice family.
    pairs: list of ((between, within), (between, within)).
    """
    import pandas as pd
    from scipy.stats import studentized_range, t as tdist
    labels, est, cov, dfree = mixed_cells(long, value, between, within, subject)
    idx = {l: i for i, l in enumerate(labels)}
    nb, nw = long[between].nunique(), long[within].nunique()
    out = []
    for (a, b) in pairs:
        la, lb = f"{a[0]} | {a[1]}", f"{b[0]} | {b[1]}"
        if la not in idx or lb not in idx:
            continue
        i, j = idx[la], idx[lb]
        diff = est[i] - est[j]
        se = np.sqrt(cov[i, i] + cov[j, j] - 2 * cov[i, j])
        tval = diff / se
        k_slice = nb if a[1] == b[1] else nw
        n_slice_pairs = k_slice * (k_slice - 1) // 2 * (nw if a[1] == b[1] else nb)
        out.append(dict(a=la, b=lb, mean_a=est[i], mean_b=est[j], diff=diff, t=tval, df=dfree,
                        p_tukey_all=float(studentized_range.sf(abs(tval) * np.sqrt(2), len(labels), dfree)),
                        p_tukey_slice=float(studentized_range.sf(abs(tval) * np.sqrt(2), k_slice, dfree)),
                        p_bonf_slice=float(min(1.0, 2 * tdist.sf(abs(tval), dfree) * n_slice_pairs))))
    return pd.DataFrame(out)


def group_summary(long, value, groups=None, phases=PHASES):
    """Mean, SD, SEM and n per group and phase."""
    g = long.groupby(["group", "phase"])[value].agg(["mean", "std", "sem", "count"])
    return g


def between_pairs(groups, phases):
    return [((g1, p), (g2, p)) for p in phases for i, g1 in enumerate(groups) for g2 in groups[i + 1:]]


def within_pairs(groups, phases):
    return [((g, p1), (g, p2)) for g in groups for i, p1 in enumerate(phases) for p2 in phases[i + 1:]]


def pearson_ci(x, y):
    """Pearson r, p and the 95% confidence interval from the Fisher transform."""
    from scipy.stats import pearsonr
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    r, p = pearsonr(x[ok], y[ok])
    n = ok.sum()
    z, se = np.arctanh(r), 1 / np.sqrt(n - 3)
    return dict(r=r, p=p, n=int(n), lo=np.tanh(z - 1.96 * se), hi=np.tanh(z + 1.96 * se))


def field_location(com, reading):
    """'in', 'close' or 'far' for a place field centre (cm), under the readings of fig5g-sham-reward-zones.

    a: close within 20 cm of a zone border; b: within 40 cm; c: the corridor outside zones split into the
    nearer and farther halves by distance to the nearest zone.
    """
    d = np.min(np.abs(com - RZ_CENTRES_CM)) - RZ_HALF_CM
    if d <= 0:
        return "in"
    if reading == "a":
        return "close" if d <= 20 else "far"
    if reading == "b":
        return "close" if d <= 40 else "far"
    grid = np.arange(0, 400, 0.5)
    dg = np.min(np.abs(grid[:, None] - RZ_CENTRES_CM), axis=1) - RZ_HALF_CM
    med = np.median(dg[dg > 0])
    return "close" if d <= med else "far"


# ---------------------------------------------------------------- claim measures used by both notebooks

def fig1g_table(df):
    """Per mouse and phase means of task performance and neural metrics; Pearson r with 95% CI per phase."""
    import pandas as pd
    m = df.groupby(["mouse", "phase"], as_index=False)[["si", "pc_ratio", "stab_mean_all", "stab_mean_pc"]].mean()
    rows = []
    for ph in PHASES:
        d = m[m.phase == ph]
        for metric in ["pc_ratio", "stab_mean_all", "stab_mean_pc"]:
            rows.append(dict(phase=ph, metric=metric, **pearson_ci(d.si, d[metric])))
    return pd.DataFrame(rows)


def fig5c_measures(results, df, key):
    """Healthy pooled CDFs of pairwise dF/F r for place cell and noncoding pairs (last three healthy sessions)."""
    byp = {r["path"]: r for r in results if "error" not in r}
    h = last_healthy(df)
    edges = np.linspace(-0.2, 1.0, 241)
    hp = sum(byp[p]["pc"][key]["hist_pcpc"] for p in h.path)
    hn = sum(byp[p]["pc"][key]["hist_ncnc"] for p in h.path)
    ha = sum(byp[p]["hist_all"] for p in h.path)
    cp, cn, ca = np.cumsum(hp) / hp.sum(), np.cumsum(hn) / hn.sum(), np.cumsum(ha) / ha.sum()
    gap = cn - cp
    i = int(gap.argmax())
    per_mouse = h.groupby("mouse")[["share_pcpc_among_above", "frac_pcpc_above", "frac_ncnc_above"]].mean()
    return dict(max_gap=float(gap[i]), r_at_max_gap=float(edges[i + 1]), pct_at_max_gap=float(ca[i] * 100),
                gap_at_95=float(gap[np.searchsorted(ca, 0.95)]), n_pcpc=int(hp.sum()), n_ncnc=int(hn.sum()),
                share_pcpc_among_above=float(per_mouse.share_pcpc_among_above.mean()),
                mice_share_above_half=int((per_mouse.share_pcpc_among_above > 0.5).sum()),
                frac_pcpc_above=float(per_mouse.frac_pcpc_above.mean()),
                frac_ncnc_above=float(per_mouse.frac_ncnc_above.mean()), n_mice=len(per_mouse),
                cdf=(edges[1:], cp, cn, ca))


def location_table(results, df, key, reading, which="fields_hi", phase_col="phase"):
    """Percent of place fields in, close to and far from reward zones, per mouse, phase and location."""
    import pandas as pd
    byp = {r["path"]: r for r in results if "error" not in r}
    rows = []
    for _, s in df.iterrows():
        fl = byp[s.path]["pc"][key][which]
        if not fl:
            continue
        locs = [field_location(c, reading) for _, c in fl]
        for loc in ("in", "close", "far"):
            rows.append(dict(mouse=s.mouse, group=s.group, phase=s[phase_col], location=loc,
                             pct=100.0 * locs.count(loc) / len(locs), n_fields=len(locs)))
    d = pd.DataFrame(rows)
    return d.groupby(["mouse", "group", "phase", "location"], as_index=False)[["pct", "n_fields"]].mean()


def location_pairs(loc, phase):
    """Comparisons of fig5g within one phase: locations within each group, groups within each location."""
    d = loc[loc.phase == phase].copy()
    pairs = within_pairs(GROUPS3, ["in", "close", "far"])
    pairs += [((g1, l), (g2, l)) for l in ["in", "close", "far"] for i, g1 in enumerate(GROUPS3)
              for g2 in GROUPS3[i + 1:]]
    return pairwise(d, "pct", between="group", within="location", pairs=pairs)


def fig5g_decisions(loc):
    """The numbers fig5g-sham-reward-zones and fig5g-recovery-close-fields are judged on, for one reading."""
    out = {}
    m = loc.groupby(["phase", "group", "location"]).pct.mean()
    h = location_pairs(loc, "healthy").set_index(["a", "b"])
    lt = location_pairs(loc, "late post-stroke").set_index(["a", "b"])

    def p(tab, a, b):
        for k in [(a, b), (b, a)]:
            if k in tab.index:
                return float(tab.loc[k, "p_tukey_slice"])
        return np.nan

    out["sham_healthy_in"] = m.get(("healthy", "Sham", "in"), np.nan)
    out["sham_healthy_far"] = m.get(("healthy", "Sham", "far"), np.nan)
    out["p_sham_in_far"] = p(h, "Sham | in", "Sham | far")
    for loc_ in ["close", "in", "far"]:
        out[f"rec_late_{loc_}"] = m.get(("late post-stroke", "Recovery", loc_), np.nan)
    out["p_rec_close_in"] = p(lt, "Recovery | in", "Recovery | close")
    out["p_rec_close_far"] = p(lt, "Recovery | close", "Recovery | far")
    out["p_close_rec_sham"] = p(lt, "Sham | close", "Recovery | close")
    for g in ["Sham", "No Recovery"]:
        vals = {l: m.get(("late post-stroke", g, l), np.nan) for l in ["in", "close", "far"]}
        largest = max(vals, key=vals.get)
        sig = largest == "close" and all(p(lt, f"{g} | close", f"{g} | {o}") < 0.05 for o in ["in", "far"]
                                         if not np.isnan(p(lt, f"{g} | close", f"{g} | {o}")))
        out[f"close_largest_sig_{g}"] = bool(sig)
        out[f"largest_late_{g}"] = largest
    return out


def seed_summary(results, key):
    """The measures of the place-cell claims under one generator, for the seed comparison."""
    df = session_table(results, key)
    s = {}
    t = fig1g_table(df).set_index(["phase", "metric"])
    for ph in ["early post-stroke", "late post-stroke"]:
        s[f"fig1g_r_pc_{ph.split()[0]}"] = t.loc[(ph, "pc_ratio"), "r"]
        s[f"fig1g_lo_pc_{ph.split()[0]}"] = t.loc[(ph, "pc_ratio"), "lo"]
    c = fig5c_measures(results, df, key)
    s.update(fig5c_pct_at_max_gap=c["pct_at_max_gap"], fig5c_share_among_above=100 * c["share_pcpc_among_above"],
             fig5c_pcpc_above=100 * c["frac_pcpc_above"], fig5c_ncnc_above=100 * c["frac_ncnc_above"])
    for v, name in [("frac_pcpc_above", "fig5d"), ("frac_ncnc_above", "figs5b")]:
        l = per_mouse_phase(df, v, healthy_last3=True)
        l[v] = 100 * l[v]
        mm = l.groupby(["group", "phase"])[v].mean()
        for g, ph in [("Sham", "early post-stroke"), ("No Recovery", "early post-stroke"), ("Recovery", "early post-stroke"),
                      ("Recovery", "late post-stroke"), ("Sham", "late post-stroke"), ("No Recovery", "late post-stroke")]:
            s[f"{name}_{g}_{ph.split()[0]}"] = mm.get((g, ph), np.nan)
        pw = pairwise(l, v, pairs=[(("Sham", "early post-stroke"), ("No Recovery", "early post-stroke")),
                                   (("Sham", "late post-stroke"), ("No Recovery", "late post-stroke")),
                                   (("Recovery", "early post-stroke"), ("Recovery", "late post-stroke"))])
        for _, r in pw.iterrows():
            s[f"{name}_p_{r.a.split(' |')[0]}_{r.a.split('| ')[1].split()[0]}_vs_{r.b.split(' |')[0]}_{r.b.split('| ')[1].split()[0]}"] = r.p_tukey_slice
    for reading in ["a", "c"]:
        d = fig5g_decisions(location_table(results, df, key, reading))
        for k, v in d.items():
            s[f"fig5g{reading}_{k}"] = v
    return s
