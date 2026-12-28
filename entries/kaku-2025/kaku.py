"""Helpers for testing Kaku, Liu et al. (2025), "A brainstem map of orofacial rhythms",
on dandiset 001619.

Most of the procedures here are ports of the paper's analysis code,
github.com/NuoLiLabBCM/KakuEtAl2025 at commit fbc0abe (MIT licence), file process_mat.py,
named "code <function>" below. The claims file (claims/kaku-2025.yaml) names these
functions in its header; where a choice comes from elsewhere, the docstring says where:
  - "claim": the criterion of a claim in the claims file;
  - "paper": a passage of the preprint, cited;
  - "assumption": a choice the paper leaves open, said why;
  - "standard": a choice that cannot change an outcome.

Data layout of the NWB files (one file per probe insertion, both probes of a session share
the behaviour). Trials are 'trial-start aligned': spike times are seconds from trial start,
split per trial by the counts in units/'unit and trial pairs'; airflow is
processing/'processing module'/breathing_behavior/breathing at 25 kHz with per-trial lengths in
data_idx; DLC tracking holds per-frame jaw, tongue and lickport x, y, likelihood per trial for
the side and bottom cameras at 294.1 Hz, 1471 frames per trial. CCF positions are in
units/histology as ccf_x (medial-lateral), ccf_y (dorsal-ventral) and ccf_z
(anterior-posterior), in micrometres; the axis assignment is read from the paper's code
generate_activity_maps.m, which plots ccf_z as AP and ccf_y as DV.
"""
import os
import zlib

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy import optimize, signal, stats

DANDISET = "001619"
VERSION = "0.251027.1953"
API = "https://api.dandiarchive.org/api"
# Allen CCF 2017 structure tree (names without commas), used only to group the region names
# the files give into their parent structures (cerebellum, pons, medulla, IRN, ...).
STRUCTURE_TREE = ("https://raw.githubusercontent.com/cortex-lab/allenCCF/"
                  "e5a57fe7e1c9fb333fec51c29a8471131c233a76/structure_tree_safe_2017.csv")

# Allen CCF 2017 annotation volume at 25 um, used for the extent of the nucleus ambiguus (O3:
# "inside AMB's anterior-posterior and medial-lateral extent"). The Allen Institute serves it
# from its ccf_2017 release directory; the file is checked against its MD5 (the server's ETag)
# so that a changed file stops the notebook.
CCF_ANNOTATION = ("https://download.alleninstitute.org/informatics-archive/current-release/"
                  "mouse_ccf/annotation/ccf_2017/annotation_25.nrrd")
CCF_ANNOTATION_MD5 = "5012b7fa0c0fd23dc455462e9b6298f4"

BIN = 0.0034            # video frame (s); code get_movement_timing
NFRAME = 1471           # frames per trial; code
TRIAL_LEN = NFRAME * BIN  # 5.0014 s; code
BREATH_FS = 25000.0     # airflow sampling rate; Methods, "25 kHz"; checked against timestamps


def seed(paper_claim):
    """Seed of a claim's generator (protocol)."""
    return zlib.crc32(paper_claim.encode())


# ----------------------------------------------------------------------------- archive access
def list_assets():
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        r = requests.get(url, timeout=60).json()
        out += r["results"]
        url = r["next"]
    return sorted(out, key=lambda a: a["path"])


def ccf_annotation():
    """The CCF 2017 annotation volume (25 um), as an array indexed [AP, DV, ML] of structure
    ids, read in memory from CCF_ANNOTATION (about 4 MB, gzip-encoded NRRD) after an MD5 check."""
    import gzip
    import hashlib
    raw = requests.get(CCF_ANNOTATION, timeout=120).content
    if hashlib.md5(raw).hexdigest() != CCF_ANNOTATION_MD5:
        raise ValueError("CCF annotation file differs from the one pinned")
    head, body = raw.split(b"\n\n", 1)
    h = dict(l.split(": ", 1) for l in head.decode().splitlines()[1:] if ": " in l and not l.startswith("#"))
    sizes = [int(x) for x in h["sizes"].split()]
    dt = {"unsigned int": "<u4", "uint32": "<u4", "uint": "<u4"}[h["type"].strip()]
    data = gzip.decompress(body) if h["encoding"].strip() == "gzip" else body
    # NRRD stores the first axis fastest: sizes are (AP, DV, ML) for the Allen volumes
    return np.frombuffer(data, dt).reshape(sizes[::-1]).transpose(2, 1, 0)


def s3_url(asset_id):
    r = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60)
    return r.url


def open_nwb(asset_id):
    return h5py.File(remfile.File(s3_url(asset_id)), "r")


def session_of(path):
    """'sub-DL004/sub-DL004_ses-20210309-..-s2-p2_behavior+core.nwb' -> (session, probe)."""
    base = path.split("/")[-1].split("_behavior")[0]
    ses, probe = base.rsplit("-", 1)
    return ses, probe


def _s(x):
    return x.decode().strip() if isinstance(x, bytes) else str(x).strip()


# ----------------------------------------------------------------------------- reading one file
def read_units(f):
    """Unit metrics, CCF positions and region labels of every unit in a file."""
    m = f["analysis/unit_metrics"]
    h = f["units/histology"]
    d = pd.DataFrame({k: m[k][:] for k in ["id", "amplitude_cutoff", "avg_firing_rate",
                                           "drift_metric", "isi_violation", "presence_ratio",
                                           "unit_amp"]})
    n = len(d)
    lens = {k: h[k].shape[0] for k in ["ccf_x", "ccf_y", "ccf_z", "unit_region", "unit"]}
    d["hist_lengths_ok"] = all(v == n for v in lens.values())
    for k, col in [("ccf_x", "ccf_ml"), ("ccf_y", "ccf_dv"), ("ccf_z", "ccf_ap")]:
        # a column whose length differs from the table's cannot be matched to the units
        d[col] = h[k][:] if lens[k] == n else np.nan
    d["region"] = [_s(x) for x in h["unit_region"][:]] if lens["unit_region"] == n else ""
    d["hist_unit"] = h["unit"][:] if lens["unit"] == n else -1
    return d


def quality(d, drift=False):
    """Code get_good_units: amplitude > 150 uV, ISI violation < 10, rate > 0.2 Hz, presence
    ratio > 0.9, amplitude cutoff < 0.15; with drift=True also drift metric < 0.5 (Methods,
    Preprocessing; variant V1 of the claims file)."""
    ok = ((d.presence_ratio > 0.9) & (d.amplitude_cutoff < 0.15) & (d.avg_firing_rate > 0.2)
          & (d.isi_violation < 10) & (d.unit_amp > 150))
    if drift:
        ok &= d.drift_metric < 0.5
    return ok.values


def read_spikes(f, rows):
    """Spike times (s from trial start) per unit (rows) and trial: list of lists of arrays.

    In these files units/spike_times_index holds the START of each unit's spikes (its first
    value is 0), not the end as the NWB ragged-array convention has it; the per-trial counts in
    'unit and trial pairs' match the spans [index[u], index[u + 1]) for every unit (shown in the
    notebook, cell finding-spike-index). The spans are read that way here."""
    st = f["units/spike_times"][:]
    idx = f["units/spike_times_index"][:]
    counts = f["units/unit and trial pairs"][:]
    ends = np.r_[idx[1:], len(st)]
    out = []
    for u in rows:
        sp = st[int(idx[u]):int(ends[u])]
        if len(sp) != counts[u].sum():
            raise ValueError("spike counts do not match the index")
        c = np.cumsum(np.r_[0, counts[u]])
        out.append([sp[c[t]:c[t + 1]] for t in range(counts.shape[1])])
    return out


def read_behaviour(f):
    """DLC traces of the side and bottom cameras (trials x frames) and the airflow of every
    trial (first TRIAL_LEN seconds)."""
    dlc = {}
    for cam, key in [("side", "side-facing_camera"), ("bottom", "bottom-facing_camera")]:
        for part in ["jaw", "tongue"]:
            a = f[f"processing/DLC_tracking/{key}/{part}"][:]
            tr = a["trial"]
            trials = np.unique(tr)
            n = len(trials)
            dlc[(cam, part, "trials")] = trials
            for fld in ["x", "y", "likelihood"]:
                dlc[(cam, part, fld)] = a[fld].reshape(n, -1)
    b = f["processing/processing module/breathing_behavior/breathing"]
    lens = b["data_idx"][:]
    data = b["data"][:]
    starts = np.r_[0, np.cumsum(lens)[:-1]]
    return dlc, data, lens, starts


# ----------------------------------------------------------------------------- code ports
def good_trials(dlc):
    """Code get_good_trials: trials tracked by both cameras with no negative jaw likelihood
    (1-based trial numbers)."""
    ts, tb = dlc[("side", "jaw", "trials")], dlc[("bottom", "jaw", "trials")]
    both = np.intersect1d(ts, tb)
    ls = dlc[("side", "jaw", "likelihood")]
    lb = dlc[("bottom", "jaw", "likelihood")]
    keep = []
    for t in both:
        i, j = np.where(ts == t)[0][0], np.where(tb == t)[0][0]
        if not (ls[i] < 0).any() and not (lb[j] < 0).any():
            keep.append(t)
    return np.array(keep)


def butter_phase(x, fs, band, order=5):
    """Code compute_insta_phase_amp: Butterworth band-pass (scipy butter(order)), filtfilt over
    the concatenated trials, Hilbert phase. Returns phase + pi as the code does."""
    shape = x.shape
    b, a = signal.butter(order, band, btype="band", fs=fs)
    y = signal.filtfilt(b, a, x.reshape(-1))
    ph = np.angle(signal.hilbert(y)) + np.pi
    return ph.reshape(shape)


def breathing_3p4(trials_data):
    """Code get_movement_timing / get_breathing: z-score the concatenated airflow of good
    trials (first 5.0014 s each), moving average over one video frame (85 samples), keep every
    85th sample from the 85th."""
    x = stats.zscore(np.concatenate(trials_data), axis=None)
    w = int(round(BIN * BREATH_FS))
    x = np.convolve(x, np.ones(w) / w, "same")
    return x[w::w]


def movement_timing(tongue_l_side, tongue_l_bottom, breath_ds):
    """Code get_movement_timing: tongue present where the likelihood is > 0.95 in both views;
    tongue onsets and offsets; lick bouts (licks at 3 to 9 Hz, at least three in a row);
    inspiration onsets where the Hilbert phase (1-15 Hz, order 5) crosses 0, kept only when the
    trace crosses -0.5 before the next onset. Times are on the concatenated trials, trial k
    starting at k * 5.0014 s, as in the code (including its one-frame offset from [1::1])."""
    thr = 0.95
    tl = ((tongue_l_side > thr) & (tongue_l_bottom > thr)).astype(float).reshape(-1)
    tl = tl[1::1]
    gb = breath_ds
    ph = butter_phase(gb, 1 / BIN, (1, 15), 5)
    cond = (ph < np.pi) & (np.roll(ph, -1) >= np.pi)
    insp = np.argwhere(cond)[:, 0] * BIN
    a_cond = (gb > -0.5) & (np.roll(gb, -1) <= -0.5)
    amp_t = np.argwhere(a_cond)[:, 0] * BIN
    keep = [v for i, v in enumerate(insp[:-1]) if np.any((amp_t > v) & (amp_t < insp[i + 1]))]
    insp = np.array(keep)
    # expiration onsets: phase wrapping from 2 pi to 0 (Hilbert phase pi in the convention
    # where inspiration onset is 0); claim ed1bc's standard choice
    expi = np.argwhere((ph > 1.5 * np.pi) & (np.roll(ph, -1) < 0.5 * np.pi))[:, 0] * BIN

    on = np.argwhere((tl < 0.5) & (np.roll(tl, -1) >= 0.5))[:, 0] * BIN
    off = np.argwhere((tl > 0.5) & (np.roll(tl, -1) <= 0.5))[:, 0] * BIN
    ilf = 1 / np.diff(on)
    on_all, off_all = on.copy(), off.copy()
    on, off = on[:-1], off[:-1]
    ton_idx = np.argwhere((ilf > 3) & (ilf < 9))[:, 0]
    nl = np.diff(ton_idx)
    lick_idx = np.array([t for i, t in enumerate(ton_idx[:-2]) if nl[i] == 1])
    d = np.diff(lick_idx)
    b_on = np.argwhere(np.roll(d, 1) >= 2)[:, 0]
    b_off = np.argwhere(d >= 2)[:, 0]
    if b_on[0] != 0:
        b_on = np.r_[0, b_on]
        b_off = np.r_[b_off, len(lick_idx) - 1]
    bout_on = on[lick_idx[b_on]]
    bout_off = on[lick_idx[b_off] + 2]
    return dict(tongue_on=on, tongue_off=off, tongue_on_all=on_all, tongue_off_all=off_all,
                bout_on=bout_on, bout_off=bout_off, insp=insp, expi=expi, breath_phase=ph)


def in_bouts(t, bon, boff, pad=0.2):
    keep = np.zeros(len(t), bool)
    for a, b in zip(bon, boff):
        keep |= (t > a + pad) & (t < b - pad)
    return keep


def breath_cycles(mt):
    """The breath cycles of code get_peak_diff_lick_behv (and volcano_plot_licking):
    inspirations inside bouts (0.2 s after onset to 0.2 s before offset), with at least one
    lick before the next inspiration and one lick before this one; cycles longer than the
    session's longest inter-breath interval dropped. Returns a table with the code's 50 ms
    exclusions marked (column 'keep')."""
    insp, ton = mt["insp"], mt["tongue_on"]
    il = insp[in_bouts(insp, mt["bout_on"], mt["bout_off"])]
    max_ibi = np.max(np.diff(insp))
    rows = []
    for i in range(2, len(il) - 2):
        lick = ton[(ton > il[i - 2]) & (ton < il[i + 2])]
        lin = lick[(lick > il[i]) & (lick < il[i + 1])]
        if lin.size:
            lb = lick[lick < il[i]]
            if len(lb):
                rows.append(dict(t=il[i], ibi=il[i + 1] - il[i], n=lin.size,
                                 bef=lb[-1] - il[i], last=lin[-1] - il[i],
                                 lat=il[i + 1] - lin[-1], licks=lick - il[i]))
    c = pd.DataFrame(rows)
    if not len(c):
        return c
    c = c[c.ibi < max_ibi].reset_index(drop=True)
    rem = ((c.n == 1) & (c.bef > -0.05) & (c.bef < 0)) | ((c.n == 2) & (c.last > c.ibi - 0.05)
                                                         & (c.last < c.ibi))
    c["keep"] = ~rem
    return c


def _peaks(psth, bins, thr_min, dist, lo, hi):
    thr = max(np.mean(psth) + np.std(psth), thr_min)
    p = signal.find_peaks(psth, height=thr, distance=dist)[0]
    pk = bins[p]
    pk = pk[(pk > lo) & (pk < hi)]
    return pk


def peak_diff_lick_behv(c, min_trial=40):
    """Code get_peak_diff_lick_behv: two-lick cycles split at the median IBI; lick PSTHs
    -0.4 to 1 s, 20 ms bins; first peak in 0.12-0.32 s (fast) and 0.16-0.36 s (slow);
    returns slow minus fast (s) or nan, and the numbers of cycles."""
    c = c[c.keep]
    c2 = c[c.n == 2]
    if not len(c2):
        return np.nan, 0, 0
    bound = np.median(c2.ibi)
    fast, slow = c2[c2.ibi < bound], c2[c2.ibi > bound]
    if len(fast) < min_trial or len(slow) < min_trial:
        return np.nan, len(fast), len(slow)
    edges = np.arange(-0.4, 1, 0.02)
    centers = edges[1:] - 0.01
    p1 = np.mean([np.histogram(x, edges)[0] for x in fast.licks], 0) / 0.02
    p2 = np.mean([np.histogram(x, edges)[0] for x in slow.licks], 0) / 0.02
    k1 = _peaks(p1, centers, 5, 0.14 / 0.02, 0.12, 0.32)
    k2 = _peaks(p2, centers, 5, 0.14 / 0.02, 0.16, 0.36)
    if k1.size and k2.size:
        return k2[0] - k1[0], len(fast), len(slow)
    return np.nan, len(fast), len(slow)


def lick_cycles(mt):
    """The lick cycles of code get_peak_diff_breath_behv: tongue onsets inside bouts with an
    inspiration before the next lick; inter-lick intervals at least the session's longest
    inter-breath interval dropped."""
    insp, ton = mt["insp"], mt["tongue_on"]
    tl = ton[in_bouts(ton, mt["bout_on"], mt["bout_off"])]
    max_ili = np.max(np.diff(insp))
    rows = []
    for i in range(2, len(tl) - 2):
        br = insp[(insp > tl[i - 2]) & (insp < tl[i + 2])]
        bin_ = br[(br > tl[i]) & (br < tl[i + 1])]
        if bin_.size:
            rows.append(dict(t=tl[i], ili=tl[i + 1] - tl[i], first=bin_[0] - tl[i],
                             breaths=br - tl[i]))
    c = pd.DataFrame(rows)
    if len(c):
        c = c[c.ili < max_ili].reset_index(drop=True)
    return c


def peak_diff_breath_behv(c, min_trial=100):
    """Code get_peak_diff_breath_behv: split at the median ILI; inspiration PSTHs -0.1 to
    0.6 s, 20 ms bins; first peak in 0-0.22 s (fast) and 0-0.24 s (slow)."""
    if not len(c):
        return np.nan, 0, 0
    bound = np.median(c.ili)
    fast, slow = c[c.ili < bound], c[c.ili > bound]
    if len(fast) < min_trial or len(slow) < min_trial:
        return np.nan, len(fast), len(slow)
    edges = np.arange(-0.1, 0.6, 0.02)
    centers = edges[1:] - 0.01
    p1 = np.mean([np.histogram(x, edges)[0] for x in fast.breaths], 0) / 0.02
    p2 = np.mean([np.histogram(x, edges)[0] for x in slow.breaths], 0) / 0.02
    k1 = _peaks(p1, centers, 7, 0.24 / 0.02, 0, 0.22)
    k2 = _peaks(p2, centers, 7, 0.24 / 0.02, 0, 0.24)
    if k1.size and k2.size:
        return k2[0] - k1[0], len(fast), len(slow)
    return np.nan, len(fast), len(slow)


def detect_swallows(breath_ds, tongue_on, n_trials, fs=1 / BIN):
    """Code get_breathing and detect_swallows: negated z-scored airflow at 3.4 ms, Hilbert phase
    of the whole concatenated trace; per trial a 5-sample moving average, peaks (distance 10)
    with phase in (1.2, 1.7); at least 5 licks in the 1.5 s before and 1 in the 0.25 s after,
    last lick within 0.5 s, last four lick frequencies in (3.5, 13) Hz; inside a pause where the
    velocity stays within +-0.07 for >= 50 ms. Returns (trial index, onset frame) pairs; the
    onset is the pause start.

    The code (process_mat.py, detect_swallows, lines 1112-1172 at fbc0abe), in part:
        breath = np.convolve(breathing[i], np.ones(5)/5, mode='same')
        _peaks, _ = scipy.signal.find_peaks(breath, distance=10)
        _peaks = _peaks[(peak_phase>a) & (peak_phase<b)]          # a, b = 1.2, 1.7
        if (_bef.size >= 5) & (_after.size >= 1):    # 5 licks in 1.5 s before, 1 in 0.25 s after
            if (_peak - _tongue_on[_bef[-1]] < 0.5):
                ilf = 1/np.diff(_tongue_on[_bef])[-4:]
                if ((ilf > 3.5) & (ilf < 13)).all():
        if (velocity[j] >= -0.07) & (velocity[j] <= 0.07): ...
        results = results[results[:,2] >= min_vel_duration]          # 0.05 s
        results[:,0] = results[:,0]+1
        ix = np.where((phase_lick_restricted_peaks[i] >= peak_on) & (... <= peak_off))[0]
        if ix.size: val.append(int(peak_on))
    """
    g = breath_ds * -1
    res = np.zeros(g.shape[0] + 1)
    res[:-1] = g
    res[-1] = g[-1]
    br = res.reshape(n_trials, -1)
    ph = np.angle(signal.hilbert(res)).reshape(n_trials, -1)
    ev = []
    for i in range(n_trials):
        b = np.convolve(br[i], np.ones(5) / 5, mode="same")
        pk, _ = signal.find_peaks(b, distance=10)
        pp = ph[i][pk]
        pk = pk[(pp > 1.2) & (pp < 1.7)]
        t0 = TRIAL_LEN * i
        to = tongue_on[(tongue_on >= t0) & (tongue_on <= t0 + TRIAL_LEN)] - t0
        lr = []
        if to.size:
            for p in pk / fs:
                bef = np.where((to <= p) & (to >= p - 1.5))[0]
                aft = np.where((to >= p) & (to <= p + 0.25))[0]
                if bef.size >= 5 and aft.size >= 1 and p - to[bef[-1]] < 0.5:
                    ilf = 1 / np.diff(to[bef])[-4:]
                    if ((ilf > 3.5) & (ilf < 13)).all():
                        lr.append(int(p * fs))
        lr = np.array(lr)
        v = np.diff(b)
        inb = (v >= -0.07) & (v <= 0.07)
        runs, count, start = [], 0, None
        for j in range(len(v)):
            if inb[j]:
                count += 1
                if start is None:
                    start = j
            else:
                if count >= 10:
                    runs.append((start, start + count, count / fs))
                count, start = 0, None
        if count >= 2:
            runs.append((start, start + count, count / fs))
        for on, offr, dur in runs:
            if dur >= 0.05 and lr.size and np.any((lr >= on + 1) & (lr <= offr)):
                ev.append((i, on + 1))
    return ev


def events_around(times, ev):
    """Code get_licks_around_event / get_breaths_around_event: event times within the event's
    trial, relative to the event (s)."""
    out = []
    for i, fr in ev:
        s = i * TRIAL_LEN
        out.append(times[(times >= s) & (times <= s + TRIAL_LEN)] - fr * BIN - s)
    return out


def swallow_intervals(aligned, max_ili, min_ili=1 / 15):
    """Code plot_licking_swallow_summary / plot_breath_swallow_summary: events with >= 4 events
    before and >= 2 after; cycle 0 (spanning the swallow) in (min_ili, max_ili); rows sorted by
    cycle 0, longest first. Returns cycle -1, 0, 1 and the latency to the first event after
    the swallow. Cycle 1 has no bound in the code.

    The code (generate_figures.py, plot_licking_swallow_summary, lines 350-386 at fbc0abe):
        if (lick[lick>=0].size >= num_after) & (lick[lick<0].size >= num_before):
            ...
            _ili = after_1 - before_1
            if (_ili < max_ili) & (_ili > min_ili):
        sorted_ix = np.argsort(ili)
        sorted_ix = sorted_ix[::-1]
        ...
            ili_0.append(after_1 - before_1)
            ili_1.append(after_2 - after_1)
            ili_neg1.append(before_1 - before_2)
        boundary = ili_0.size // split
        #bottom 1/3rd
        del_0neg1 = ili_0[:boundary] - ili_neg1[:boundary]
        del_1neg1 = ili_1[:boundary] - ili_neg1[:boundary]
    """
    rows = []
    for x in aligned:
        x = np.atleast_1d(x)
        a, b = x[x >= 0], x[x < 0]
        if a.size >= 2 and b.size >= 4:
            c0 = a[0] - b[-1]
            if min_ili < c0 < max_ili:
                rows.append(dict(c_neg1=b[-1] - b[-2], c0=c0, c1=a[1] - a[0], lat=a[0]))
    d = pd.DataFrame(rows, columns=["c_neg1", "c0", "c1", "lat"])
    return d


# ----------------------------------------------------------------------------- phase tuning
_MU = np.linspace(0, 2 * np.pi, 36, endpoint=False)
_SD = np.geomspace(0.1, np.pi / 2, 12)


def _grid_basis(x):
    d = np.abs(x[None, None, :] - _MU[:, None, None]) % (2 * np.pi)
    d = np.minimum(d, 2 * np.pi - d)
    g = np.exp(-0.5 * (d / _SD[None, :, None]) ** 2)
    return g.reshape(-1, len(x)), np.repeat(_MU, len(_SD)), np.tile(_SD, len(_MU))


def grid_mi(Y, x):
    """Least-squares fit of the code's circular Gaussian (amplitude, preferred phase, width,
    baseline; widths up to pi/2, amplitude and baseline >= 0) to many tuning curves at once:
    phase on a 10 degree grid, width on 12 log-spaced values from 0.1 to pi/2, amplitude and
    baseline exactly by least squares. Used for the resampled curves, where the code's
    curve_fit (two starts) per curve would take hours; an assumption about speed, not method.
    Returns MI = (r(phi) - r(phi - pi)) / r(phi) and the preferred phase."""
    Y = np.atleast_2d(Y)
    G, mu, sd = _grid_basis(x)
    n = Y.shape[1]
    gm = G.mean(1)
    Gc = G - gm[:, None]
    ssg = (Gc ** 2).sum(1)
    ym = Y.mean(1, keepdims=True)
    Yc = Y - ym
    sst = (Yc ** 2).sum(1, keepdims=True)
    amp = (Yc @ Gc.T) / ssg
    base = ym - amp * gm
    sse = sst - amp ** 2 * ssg
    g2 = (G ** 2).sum(1)
    amp0 = (Y @ G.T) / g2
    sse0 = (Y ** 2).sum(1, keepdims=True) - np.clip(amp0, 0, None) ** 2 * g2
    neg_b = base < 0
    sse = np.where(neg_b, sse0, sse)
    amp = np.where(neg_b, np.clip(amp0, 0, None), amp)
    base = np.where(neg_b, 0, base)
    neg_a = amp < 0
    sse = np.where(neg_a, sst, sse)
    amp = np.where(neg_a, 0, amp)
    base = np.where(neg_a, ym, base)
    k = np.argmin(sse, 1)
    r = np.arange(len(k))
    A, B, S = amp[r, k], base[r, k], sd[k]
    rmax = A + B
    rmin = A * np.exp(-0.5 * (np.pi / S) ** 2) + B
    with np.errstate(invalid="ignore", divide="ignore"):
        mi = np.where(rmax > 0, (rmax - rmin) / rmax, 0.0)
    return mi, mu[k]


def _vm(x, std, mean, amp, baseline):
    d = np.abs(x - mean) % (2 * np.pi)
    d = np.minimum(d, 2 * np.pi - d)
    return amp * np.exp(-0.5 * (d / std) ** 2) + baseline


def curvefit_mi(x, y):
    """Code compute_phase_tuning: scipy curve_fit of the circular Gaussian from two starting
    phases (the peak bin and 0), the fit with the better r2 kept; MI = (r(phi) - r(phi+pi)) /
    r(phi)."""
    ymax, ymin = np.max(y), np.min(y)
    im = int(np.argmax(y))
    best, best_r2 = None, -np.inf
    for mu0 in (x[im], 0.0):
        p0 = [1, mu0, ymax - ymin, ymin]
        try:
            p, _ = optimize.curve_fit(_vm, x, y, p0=p0,
                                      bounds=(0, [np.pi / 2, 2 * np.pi, ymax + ymin + 1e-9,
                                                  ymax + 1e-9]))
        except Exception:
            p = [1, x[im], ymax - ymin, ymin]
        res = y - _vm(x, *p)
        sst = np.sum((y - y.mean()) ** 2)
        r2 = 1 - np.sum(res ** 2) / sst if sst > 0 else -np.inf
        if r2 > best_r2 or best is None:
            best, best_r2 = p, r2
    p = best
    rmax = _vm(np.array([p[1]]), *p)[0]
    rmin = _vm(np.array([p[1] + np.pi]), *p)[0]
    return ((rmax - rmin) / rmax if rmax > 0 else 0.0), float(p[1])


def tuning(spike_idx, phase, fs, rngs, nres=1000, mi_thr=0.6):
    """Phase tuning of one unit (code get_unit_jaw_tuning / get_unit_breath_tuning): spike
    phases in 20 bins divided by the phase occupancy, times fs; MI by curve_fit. For units with
    MI above mi_thr, significance under the claims file's readings of V3:
      (a) the code's scheme with 1000 resamples: MIs of 1000 resamples of the unit's spike
          phases and of 1000 draws of the same number of random session phases, one-sided
          Mann-Whitney U (greater);
      (b) the grid-fit MI of the unit against the 1000 random-phase MIs, p = (k + 1) / 1001,
          k the number at least as large;
      (code) the code's scheme with 100 of each (the first 100), shown as a variant.
    Drawing n phases from the session (or the unit's) phases and binning them is a multinomial
    draw on the 20 bins, which is how they are drawn here. One set of p-values per generator in
    rngs (the claim's seed and the seed plus 1000 to 4000, protocol); suffix _s0 to _s4."""
    phs = phase.reshape(-1)
    edges = np.linspace(phs.min(), phs.max(), 21)
    base = np.histogram(phs, edges)[0].astype(float)
    x = edges[:-1] + (edges[1] - edges[0]) / 2
    allph = np.concatenate([phase[t][s] for t, s in spike_idx]) if spike_idx else np.array([])
    n = allph.size
    out = dict(n_spk=n, mi=np.nan, pref=np.nan, mi_grid=np.nan)
    if n < 2:
        return out, None
    h = np.histogram(allph, edges)[0].astype(float)
    y = h / base * fs
    mi, pref = curvefit_mi(x, y)
    out.update(mi=mi, pref=pref)
    if not (mi > mi_thr):
        return out, (x, y)
    mg, _ = grid_mi(y[None], x)
    out["mi_grid"] = mg[0]
    for j, rng in enumerate(rngs):
        own = rng.multinomial(n, h / h.sum(), size=nres) / base * fs
        rnd = rng.multinomial(n, base / base.sum(), size=nres) / base * fs
        mo, _ = grid_mi(own, x)
        mr, _ = grid_mi(rnd, x)
        out[f"p_a_s{j}"] = stats.mannwhitneyu(mo, mr, alternative="greater").pvalue
        out[f"p_b_s{j}"] = (np.sum(mr >= mg[0]) + 1) / (nres + 1)
        out[f"p_code_s{j}"] = stats.mannwhitneyu(mo[:100], mr[:100], alternative="greater").pvalue
    return out, (x, y)


# ----------------------------------------------------------------------------- swallow tuning
def swallow_tuning(aligned, rngs, n_boot=1000):
    """Code get_swallow_tuning: rates in -0.3 to -0.1, -0.05 to 0.05 and 0.1 to 0.3 s around
    swallow onset; MI against the window before and after, each divided by the larger of the
    two window rates (reading V4 (a)); bootstrap of events (1000), p the fraction of resamples
    in which the difference has the other sign. Reading V4 (b) divides by the peak of the
    50 ms-smoothed swallow PSTH within +-50 ms (claims file). Also returns the time of the PSTH
    peak within -0.15 to 0.15 s (claim ed6e). Needs >= 20 events (code). The bootstrap is run
    once per generator in rngs; p-values carry the suffix _s0 to _s4."""
    n = len(aligned)
    out = dict(n_sw=n, mi1=np.nan, mi2=np.nan, mi1_b=np.nan, mi2_b=np.nan, peak_t=np.nan)
    for j in range(len(rngs)):
        out[f"p1_s{j}"] = 1.0
        out[f"p2_s{j}"] = 1.0
    if n < 20:
        return out
    r = np.array([[np.sum((t > -0.3) & (t < -0.1)) / 0.2, np.sum((t > -0.05) & (t < 0.05)) / 0.1,
                   np.sum((t > 0.1) & (t < 0.3)) / 0.2] for t in aligned])
    m = r.mean(0)
    for s_, rng in enumerate(rngs):
        idx = rng.integers(0, n, (n_boot, n))
        rb = r[idx].mean(1)
        for j, key in [(0, "p1"), (2, "p2")]:
            d = m[1] - m[j]
            if d > 0:
                out[f"{key}_s{s_}"] = np.mean((rb[:, 1] - rb[:, j]) < 0)
            elif d < 0:
                out[f"{key}_s{s_}"] = np.mean((rb[:, 1] - rb[:, j]) > 0)
            else:
                out[f"{key}_s{s_}"] = 1.0
    out["mi1"] = (m[1] - m[0]) / max(m[1], m[0], 1e-12)
    out["mi2"] = (m[1] - m[2]) / max(m[1], m[2], 1e-12)
    edges = np.arange(-1, 1 + 0.001, 0.001)
    h = np.sum([np.histogram(t, edges)[0] for t in aligned], 0) / n
    psth = np.convolve(h, np.ones(50) / 0.05, mode="same")
    tt = edges[:-1]
    w = (tt >= -0.05) & (tt <= 0.05)
    pk = psth[w].max()
    if pk > 0:
        out["mi1_b"] = (m[1] - m[0]) / pk
        out["mi2_b"] = (m[1] - m[2]) / pk
    w2 = (tt >= -0.15) & (tt <= 0.15)
    out["peak_t"] = tt[w2][np.argmax(psth[w2])]
    return out


# ----------------------------------------------------------------------------- unit peak diffs
def peak_diff_lick_unit(c, spikes_cat, n_trial=40, nearest_median=True):
    """Code get_peak_diff_lick_unit: two-lick cycles split at the median IBI; spike PSTHs
    aligned to inspiration, -0.4 to 1 s, 20 ms bins; peaks above max(mean + SD, 10 spikes/s),
    first in 0.1-0.3 s (fast) and 0.16-0.36 s (slow). The code sorts the cycles by IBI, longest
    first, and keeps psth_1_i[:40] of the fast half and psth_2_i[-40:] of the slow half, which
    are the 40 cycles on each side nearest the median (nearest_median=True, the code as it
    runs). The claims file's header describes them as the 40 fastest and 40 slowest
    (nearest_median=False), run as a variant.

    The code (process_mat.py, get_peak_diff_lick_unit, lines 960-974 at fbc0abe):
        sorted_indexes=sorted_indexes[::-1]          # argsort(ibi) reversed: longest first
        ...
        psth_1_i= np.where((ibi<d_bound) & (n_licks==2))[0]
        psth_2_i= np.where((ibi>d_bound) & (n_licks==2))[0]
        if len(psth_1_i)>n_trial:
            psth_1_i=psth_1_i[:n_trial]
        if len(psth_2_i)>n_trial:
            psth_2_i=psth_2_i[-n_trial:]
    """
    c = c[c.keep]
    c2 = c[c.n == 2].sort_values("ibi", ascending=False)
    if not len(c2):
        return np.nan
    bound = np.median(c2.ibi)
    fast, slow = c2[c2.ibi < bound], c2[c2.ibi > bound]
    if nearest_median:
        fast, slow = fast.iloc[:n_trial], slow.iloc[-n_trial:]
    else:
        fast, slow = fast.iloc[-n_trial:], slow.iloc[:n_trial]
    if len(fast) < n_trial or len(slow) < n_trial:
        return np.nan
    edges = np.arange(-0.4, 1, 0.02)
    centers = edges[1:] - 0.01

    def ps(tt):
        return np.mean([np.histogram(spikes_cat[(spikes_cat > t - 0.4) & (spikes_cat < t + 1)] - t,
                                     edges)[0] for t in tt], 0) / 0.02
    k1 = _peaks(ps(fast.t.values), centers, 10, 7, 0.1, 0.3)
    k2 = _peaks(ps(slow.t.values), centers, 10, 7, 0.16, 0.36)
    return k2[0] - k1[0] if (k1.size and k2.size) else np.nan


def peak_diff_breath_unit(c, spikes_cat, min_trial=100):
    """Code get_peak_diff_breath_unit: lick cycles split at the median ILI, spike PSTHs aligned to
    the lick, -0.1 to 0.6 s; peaks above max(mean + SD, 10), first in 0-0.24 s (fast) and
    0.02-0.26 s (slow)."""
    if not len(c):
        return np.nan
    bound = np.median(c.ili)
    fast, slow = c[c.ili < bound], c[c.ili > bound]
    if len(fast) < min_trial or len(slow) < min_trial:
        return np.nan
    edges = np.arange(-0.1, 0.6, 0.02)
    centers = edges[1:] - 0.01

    def ps(tt):
        return np.mean([np.histogram(spikes_cat[(spikes_cat > t - 0.1) & (spikes_cat < t + 0.6)] - t,
                                     edges)[0] for t in tt], 0) / 0.02
    k1 = _peaks(ps(fast.t.values), centers, 10, 12, 0, 0.24)
    k2 = _peaks(ps(slow.t.values), centers, 10, 12, 0.02, 0.26)
    return k2[0] - k1[0] if (k1.size and k2.size) else np.nan


# ----------------------------------------------------------------------------- cross-correlation
def binned(spk_trials, trials, width):
    """Spike counts per trial (rows) in bins of `width` s over the first 5.0014 s."""
    nb = int(np.floor(TRIAL_LEN / width))
    edges = np.arange(nb + 1) * width
    return np.array([np.histogram(spk_trials[t], edges)[0] for t in trials], float)


def unit_ffts(binned_trials, nfft):
    """FFT over time (per trial) and then over trials, for xcorr_shuffle."""
    F = np.fft.rfft(binned_trials, nfft, axis=1)
    return F, np.fft.fft(F, axis=0)


def xcorr_shuffle(FA, FB, width, nfft, maxlag=0.25, nshift=50):
    """Cross-correlogram of unit A against unit B summed over trials (counts of B spikes at lag
    tau after A spikes), and the trial-shifted correlograms (A on trial i with B on trial
    i + k, k = 1..nshift, circular over trials), claim O6. FA, FB are unit_ffts outputs.
    The sum over trials for every shift at once is a circular correlation along the trial axis,
    done by FFT. Returns lags (s), measured, the shifted ones."""
    (Fa, Ga), (Fb, Gb) = FA, FB
    nt = Fa.shape[0]
    L = int(round(maxlag / width))
    S = np.fft.ifft(np.conj(Ga) * Gb, axis=0)  # S[k, f] = sum_i conj(Fa_i) Fb_{i+k}
    ks = np.r_[0, np.arange(1, min(nshift, nt - 1) + 1)]
    x = np.fft.irfft(S[ks], nfft, axis=1)
    cc = np.concatenate([x[:, -L:], x[:, :L + 1]], axis=1)
    return np.arange(-L, L + 1) * width, cc[0], cc[1:]


# ----------------------------------------------------------------------------- one session
def process_session(files, claim_seeds, k, xcorr=True):
    """Everything this attempt measures in one session. `files` is a list of (path, asset_id)
    for the session's probe files (one or two); behaviour is read from the first and compared
    with the second. `k` is the session's place in the sorted list of sessions: the session's
    generators for a claim are seeded with the claim's seed + k (protocol: a further generator
    for the same claim adds 1), and + k + 1000, ..., + k + 4000 for the seed check.
    Returns a dict of plain arrays and DataFrames."""
    import time
    t0 = time.time()
    out = dict(session=session_of(files[0][0])[0], files=[p for p, _ in files])
    fh = [open_nwb(a) for _, a in files]
    f = fh[0]
    out["subject"] = _s(f["general/subject/subject_id"][0])
    dlc, bdata, blens, bstarts = read_behaviour(f)
    out["n_trials_file"] = len(f["intervals/trials/id"])
    tr = f["intervals/trials"]
    out["trial_start_stop"] = (tr["start_time"][:], tr["stop_time"][:])
    out["trial_duration"] = tr["trial_duration"][:]
    out["breath_len"] = blens
    out["breath_ts_check"] = None
    # timestamps of the first and the last trial, to check 25 kHz and trial-relative time
    ts = f["processing/processing module/breathing_behavior/breathing/timestamps"]
    a0 = ts[0:1000]
    a1 = ts[int(bstarts[-1]):int(bstarts[-1]) + 1000]
    out["breath_ts_check"] = (a0[:3], np.median(np.diff(a0)), a1[:3], np.median(np.diff(a1)))
    # second probe: same behaviour?
    same = []
    for g in fh[1:]:
        b2 = g["processing/processing module/breathing_behavior/breathing/data"]
        x2 = b2[:200000]
        l2 = g["processing/DLC_tracking/side-facing_camera/tongue"][:20000]["likelihood"]
        same.append(dict(breath_equal=bool(np.array_equal(x2, bdata[:200000])),
                         len_equal=bool(b2.shape[0] == bdata.shape[0]),
                         tongue_equal=bool(np.array_equal(
                             l2, dlc[("side", "tongue", "likelihood")].reshape(-1)[:20000]))))
    out["probe_same_behaviour"] = same
    out["breath_hash"] = zlib.crc32(np.ascontiguousarray(bdata[:100000]).tobytes())

    gt = good_trials(dlc)
    out["good_trials"] = gt
    ntr = len(gt)
    s_tr = dlc[("side", "tongue", "trials")]
    b_tr = dlc[("bottom", "tongue", "trials")]
    si = np.array([np.where(s_tr == t)[0][0] for t in gt])
    bi = np.array([np.where(b_tr == t)[0][0] for t in gt])
    nsamp = int(np.ceil(TRIAL_LEN * BREATH_FS - 1e-6))  # ts < 5.0014 s
    btr = [bdata[int(bstarts[t - 1]):int(bstarts[t - 1]) + nsamp] for t in gt]
    short = [t for t, x in zip(gt, btr) if len(x) < nsamp]
    out["short_breath_trials"] = short
    bds = breathing_3p4(btr)
    mt = movement_timing(dlc[("side", "tongue", "likelihood")][si],
                         dlc[("bottom", "tongue", "likelihood")][bi], bds)
    out["mt"] = {k: v for k, v in mt.items() if k != "breath_phase"}
    bc = breath_cycles(mt)
    lc = lick_cycles(mt)
    out["breath_cycles"] = bc.drop(columns=["licks"]) if len(bc) else bc
    out["lick_cycles_n"] = len(lc)
    out["pd_lick"] = peak_diff_lick_behv(bc) if len(bc) else (np.nan, 0, 0)
    out["pd_breath"] = peak_diff_breath_behv(lc)
    ev = detect_swallows(bds, mt["tongue_on_all"], ntr)
    out["swallows"] = ev
    out["sw_licks"] = events_around(mt["tongue_on_all"], ev)
    out["sw_breaths"] = events_around(mt["insp"], ev)

    # phases for tuning
    jaw = dlc[("side", "jaw", "y")][si]
    vfs = 1 / BIN
    jaw_ph = {o: butter_phase(jaw, vfs, (3, 15), o) for o in (5, 4, 2)}
    bt5 = np.vstack([x[:125000][::100] for x in btr])  # code: ts < 5 s, every 100th, 250 Hz
    br_ph = {o: butter_phase(bt5, 250.0, (1, 10), o) for o in (5, 4, 2)}
    # phase of the tuning filters at inspiration onsets (claim ed8bc): circular mean per filter
    ti = mt["insp"]
    kk = (ti // TRIAL_LEN).astype(int)
    jj = ((ti - kk * TRIAL_LEN) * 250).astype(int)
    ok = (jj < 1250) & (kk < ntr)
    out["insp_phase"] = {o: float(np.angle(np.mean(np.exp(1j * br_ph[o][kk[ok], jj[ok]]))) % (2 * np.pi))
                         for o in br_ph}
    # jaw phase at full protrusion (claim ed8e): frame of the largest 2D bottom-view tongue
    # distance from its onset position within each tongue protrusion
    tx = dlc[("bottom", "tongue", "x")][bi].reshape(-1)
    ty = dlc[("bottom", "tongue", "y")][bi].reshape(-1)
    prot = {o: [] for o in (5, 4, 2)}
    on_f = np.round(mt["tongue_on_all"] / BIN).astype(int) + 1
    off_f = np.round(mt["tongue_off_all"] / BIN).astype(int) + 1
    for a in on_f:
        later = off_f[off_f > a]
        if not later.size:
            continue
        b = later[0]
        if b - a < 2 or b - a > 60 or (a // NFRAME) != ((b - 1) // NFRAME):
            continue
        seg = np.arange(a + 1, b)
        dd = np.hypot(tx[seg] - tx[a + 1], ty[seg] - ty[a + 1])
        k = seg[np.argmax(dd)]
        for o in prot:
            prot[o].append(jaw_ph[o].reshape(-1)[k])
    out["protrusion_phase"] = {o: np.array(v) for o, v in prot.items()}

    units, curves, xc = [], [], []
    rng_t = [np.random.default_rng(claim_seeds["tuning"] + k + o) for o in (0, 1000, 2000, 3000, 4000)]
    rng_s = [np.random.default_rng(claim_seeds["swallow"] + k + o) for o in (0, 1000, 2000, 3000, 4000)]
    probe_units = []
    for (path, _), g in zip(files, fh):
        ses, probe = session_of(path)
        d = read_units(g)
        d["path"], d["probe"], d["session"], d["subject"] = path, probe, ses, out["subject"]
        d["qc"] = quality(d)
        d["qc_drift"] = quality(d, drift=True)
        d["n_trials"] = g["units/unit and trial pairs"].shape[1]
        rows = np.where(d.qc.values)[0]
        spk = read_spikes(g, rows) if len(rows) else []
        dur = g["intervals/trials/trial_duration"][:]
        d["rate_trials"] = np.nan
        tot = np.array([sum(len(x) for x in s) for s in spk]) if spk else np.array([])
        d.loc[d.index[rows], "rate_trials"] = tot / dur.sum() if len(rows) else []
        recs = []
        keep_spk = {}
        for r, s in zip(rows, spk):
            rec = dict(row=r)
            sg = [s[t - 1] for t in gt]
            for o in (5, 4, 2):
                ji = [(k, (x * vfs).astype(int)[(x * vfs).astype(int) < 1470]) for k, x in enumerate(sg)]
                tj, _ = tuning(ji, jaw_ph[o], vfs, rng_t)
                bi_ = [(k, (x * 250).astype(int)[(x * 250).astype(int) < 1250]) for k, x in enumerate(sg)]
                tb, _ = tuning(bi_, br_ph[o], 250.0, rng_t)
                for key, v in tj.items():
                    rec[f"jaw{o}_{key}"] = v
                for key, v in tb.items():
                    rec[f"br{o}_{key}"] = v
            cat = np.concatenate([x[x < TRIAL_LEN] + TRIAL_LEN * k for k, x in enumerate(sg)])
            al = []
            for i, fr in ev:
                al.append(sg[i][sg[i] < TRIAL_LEN] - fr * BIN)
            rec.update(swallow_tuning(al, rng_s))
            cand_l = max(rec["jaw5_mi"], rec["jaw4_mi"], rec["jaw2_mi"]) > 0.6
            cand_b = max(rec["br5_mi"], rec["br4_mi"], rec["br2_mi"]) > 0.6
            if cand_l and len(bc):
                rec["pdl_unit"] = peak_diff_lick_unit(bc, cat)
                rec["pdl_unit_extreme"] = peak_diff_lick_unit(bc, cat, nearest_median=False)
            if cand_b and len(lc):
                rec["pdb_unit"] = peak_diff_breath_unit(lc, cat)
            recs.append(rec)
            keep_spk[r] = sg
        R = pd.DataFrame(recs)
        if len(R):
            d = d.merge(R, left_index=True, right_on="row", how="left").set_index("row", drop=False)
        units.append(d)
        probe_units.append((probe, d, keep_spk))
    out["units"] = pd.concat(units, ignore_index=True)

    # cross-correlograms between probes: every unit with breathing MI > 0.6 (any filter) on one
    # probe against every quality unit on the other probe (claims O6, fig4d-h)
    if xcorr and len(probe_units) == 2:
        for ia, ib in [(0, 1), (1, 0)]:
            pa, da, sa = probe_units[ia]
            pb, db, sb = probe_units[ib]
            if "br5_mi" not in da:
                continue
            brs = da.index[(da[["br5_mi", "br4_mi", "br2_mi"]].max(1) > 0.6).values]
            for w in (0.005, 0.010):
                nb = int(np.floor(TRIAL_LEN / w))
                nfft = int(2 ** np.ceil(np.log2(2 * nb)))
                Bb = {u: unit_ffts(binned(sb[u], range(ntr), w), nfft) for u in sb}
                for ub in brs:
                    Ab = unit_ffts(binned(sa[ub], range(ntr), w), nfft)
                    for uo, Bo in Bb.items():
                        lags, meas, sh = xcorr_shuffle(Bo, Ab, w, nfft)
                        xc.append(dict(breath_probe=pa, breath_row=ub, other_probe=pb,
                                       other_row=uo, width=w, lags=lags, meas=meas,
                                       sh_lo=np.percentile(sh, 2.5, 0),
                                       sh_hi=np.percentile(sh, 97.5, 0),
                                       sh_mean=sh.mean(0), sh_sd=sh.std(0), nshift=len(sh)))
    out["xcorr"] = xc
    for g in fh:
        g.close()
    out["seconds"] = time.time() - t0
    return out


# ----------------------------------------------------------------------------- whole dataset
def sessions(assets):
    """Probe files grouped by session (sorted)."""
    ses = {}
    for a in assets:
        ses.setdefault(session_of(a["path"])[0], []).append((a["path"], a["asset_id"]))
    return {k: sorted(v) for k, v in sorted(ses.items())}


def _job(args):
    files, seeds, k = args
    for attempt in range(3):
        try:
            return process_session(files, seeds, k)
        except Exception as e:  # network hiccup while streaming, or a file that breaks
            err = e
    return dict(session=session_of(files[0][0])[0], files=[p for p, _ in files], error=repr(err))


def run_all(sess, seeds, workers=4, progress=True, cache=None):
    """process_session over every session, `workers` processes at a time. `cache`, a directory,
    keeps each session's result as it comes (used only while developing the entry)."""
    from concurrent.futures import ProcessPoolExecutor
    import time
    jobs = [(files, seeds, k) for k, files in enumerate(sess.values())]
    out, t0 = [], time.time()
    with ProcessPoolExecutor(workers) as ex:
        for i, r in enumerate(ex.map(_job, jobs)):
            out.append(r)
            if cache:
                import pickle
                with open(os.path.join(cache, f"{i:03d}.pkl"), "wb") as fh:
                    pickle.dump(r, fh)
            if progress and (i + 1) % 20 == 0:
                print(f"{i + 1} of {len(jobs)} sessions, {time.time() - t0:.0f} s", flush=True)
    return out
