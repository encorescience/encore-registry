"""Loading and measures for Dard et al. (2022), eLife 11:e78116, on DANDI:000219.

Streams the NWB files of the pinned version with remfile and h5py and reduces each
session, as it loads, to what the analyses use: the DeepCINAC binary raster (active from
onset to peak), the cell types, DF/F computed from the raw traces, the frame timestamps and
the behavioural epochs.

Where each parameter comes from:

- Cell types are the `control_description` of the raster series ('pyramidal',
  'interneuron' for inferred interneurons, 'red_ins' for tdTomato-labelled interneurons), as
  the paper's model code reads them (somatic-inhibition, src/helpers/nwb_utils.py,
  load_cell_types). No cell is labelled noise in the files.
- Movements are every behavioural epoch except the four sleep labels, merged where they
  overlap, as nwb_utils.py does it (load_all_periods, intervals_mvt). Twitch and complex
  movement labels for fig2s1b are mapped in TWITCH_LABELS and COMPLEX_LABELS from the
  label names (Methods, Behavior); the mapping is this attempt's reading of the names.
- PMTH: 20 s window, median over movements per frame, divided by the number of cells, x100;
  group median of session medians; 500 surrogates, each cell rolled by a random integer
  between 1 and the number of frames (Methods, Peri-movement time histograms). Sessions are
  put on a common grid of 1000/(lowest frame rate) ms as cicada_psth_analysis.py does
  (lines 1018-1019, fill_bins). Movements whose window crosses a pause of the imaging
  (intervals/invalid_times) are left out, as cicada_psth_analysis.py removes epochs that
  overlap invalid times (lines 700-760).
- DF/F = (F - median F) / median F per cell, from the raw traces (cicada_psth_analysis.py
  line 626); the files hold no DF/F series. As robustness variants, cells with a low median F
  can be left out, or each cell's DF/F divided by its standard deviation (the z-score option
  of the same code, line 629), through the weights of session_pmth_dff.
- SCE: 99th percentile over 300 surrogates pooled over frames and surrogates
  (cicada sce_stats_utils.get_sce_threshold), find_peaks with distance 5 frames (Methods, SCE
  detection; cicada_sce_description_analysis.py line 635); per cell, SCE frames in which
  it is active, capped at its number of transients, over its number of transients (lines
  640 and 773-780: cells_in_sce = raster_dur[:, sce_times], then np.minimum with the number
  of onsets). A transient that spans two SCE peaks is counted in both, as in the code.
- Activity ratio: onsets after / (before + after) in a 4 s window, the onset frame in the
  after part (cicada_epochs_activity_ratio_analysis.py lines 515-581); windows outside the
  recording or with invalid frames are skipped.
- Immobility cells: onset raster rolled 100 times per cell, 99th percentile of the counts in
  rest frames (cicada_activity_intervals_ratio_analysis.py lines 416-468); the comparison
  with the count (Methods "above", code line 505 ">=") is made in the notebook.
- Cross-correlogram: as somatic-inhibition src/correlations_exp.py, compute_corrs. The
  code's lag axis, linspace(-w/fs, w/fs, 2w) (lines 156-159), has no zero point and puts
  zero lag half a frame to the right; crosscorr_session returns the frame lags (j - w)/fs,
  and the code's axis with lag_axis="code".
- LIF model: the archived C++ extension of somatic-inhibition (src/liblif), built against
  libconfig 1.7.3 compiled from its release tarball (pinned by SHA-256), with -DNDEBUG -O3
  as a setuptools build of its setup.py compiles it (Python's CFLAGS carry -DNDEBUG).
- Plotting bins and the frame-to-time rounding are standard choices that cannot change a
  result.
"""

import io
import math
import zlib
from bisect import bisect_right
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy import optimize, signal, stats

DANDISET = "000219"
VERSION = "0.260826.1155"
PAPER_KEY = "dard-2022"

SLEEP_LABELS = ("wake", "twitches_blumberg", "rem sleep", "wake-sleep-transition")
TWITCH_LABELS = ("twitches", "Twitches", "Xtwitches", "Xtwitch", "twitch_forelimb_left",
                 "twitch_forelimb_right", "twitch_hindlimb_left", "twitch_hindlimb_right",
                 "twitch_tail")
COMPLEX_LABELS = ("long_movement", "Cmplx_movements", "Cmplx_mvts", "Xcomplexe_movements",
                  "Xcplx_mvt", "complex_mvt", "cmplex_movements")
RASTER = "raster dur v26_5_v37_6"

# Supplementary file 1 (main figures): Age, SubjectID, SessionID, N_Cells, then Y/N for
# the panels 1A 1B 1C 2A 2B 2C 2D 3A 3B 4C 4D 5C ("Y*" counts as Y).
SUPP1_COLUMNS = ["1A", "1B", "1C", "2A", "2B", "2C", "2D", "3A", "3B", "4C", "4D", "5C"]
SUPP1 = """\
5 190320_190325 190325_a000 633 NYYYYYYYNNNY
5 190320_190325 190325_a001 919 NYYYYYYYNNNY
5 191205_191210_0 191210_a000 316 YYYYYYYYNNNY
5 191205_191210_0 191210_a001 128 NYYYYYYYNNNY
5 191205_191210_1 191210_a000 512 NYYYYYYYNNNY
5 191205_191210_1 191210_a001 117 NYYYYYYYNNNY
5 200306_200311 200311_a000 388 NYYYYYYYNNNY
5 200306_200311 200311_a001 272 NYYYYYYYNNNN
6 180201_180207 180207_a001 566 NYYYYYYYNNNY
6 180201_180207 180207_a002 405 NYYYYYYYNNNY
6 190921_190927_1 190927_a000 240 NYYYYYNYNNNN
6 191205_191211_1 191211_a000 566 NYYYYYYYNNNY
6 191205_191211_1 191211_a001 395 NYYYYYYYNNNY
7 180201_180208 180208_a000 515 NYYYYYYYNNNY
7 180201_180208 180208_a001 846 NYYYYYYYNNNY
7 180201_180208 180208_a002 742 NYYYYYYYNNNY
7 180201_180208 180208_a003 622 NYYYYYYYNNNY
7 190226_190305 190305_a000 410 NYYYYYYYNNNY
7 190320_190327 190327_a000 824 NYYYYYYYNNNY
7 190320_190327 190327_a001 678 NYYYYYYYNNNY
7 190320_190327 190327_a002 655 NYYYYYYYNNNY
7 200103_200110_0 200110_a000 453 NYYYYYYYNNNY
7 200103_200110_0 200110_a001 486 YYYYYYYYNNNY
7 200206_200213 200213_a000 611 NYYYYYYYNNNY
7 200206_200213 200213_a001 322 NYYYYYYYNNNN
8 181009_181017 181017_a000 627 NYYYYYYYNNNY
8 181009_181017 181017_a001 588 NYYYYYYYNNNY
8 181016_181024 181024_a005 565 NYYYYYYYNNNY
8 190921_190929_1 190929_a000 698 NYYYYYYYNNNY
8 191205_191213 191213_a000 712 NYYYYYYYNNNN
8 191205_191213 191213_a001 297 NYYYYYYYNNNN
8 191212_191220 191220_a001 537 NYYYYYYYNNNY
8 191212_191220 191220_a003 620 NYYYYYYYNNNY
9 171211_171220 171220_a001 372 NYYYYYYNNNNY
9 190211_190220_0 190220_a000 378 NYYYYYYNNNNY
9 190211_190220_0 190220_a001 942 NYYYYYYNNNNY
9 190211_190220_0 190220_a002 813 NYYYYYYNNNNY
9 190211_190220_0 190220_a003 797 NYYYYYYNNNNY
9 190305_190314 190314_a000 443 NYYYYYYNNNNY
9 190305_190314 190314_a001 500 NYYYYYYNNNNY
9 190313_190322 190322_a000 844 NYYYYYYNNNNY
9 190313_190322 190322_a001 696 NYYYYYYNNNNY
9 190921_190930 190930_a001 1050 NYYYYYYNNNNN
9 190921_190930 190930_a003 849 NYYYYYYNNNNN
9 200108_200117_1 200117_a001 34 NNNNNNNNNNYN
9 210226_210307_1 210307_a000 36 NNNNNNNNNYYN
10 190211_190221_0 190221_a003 607 NYYNNNNNNNNN
10 190211_190221_0 190221_a005 928 NYYNNNNNNNNN
10 190226_190308 190308_a000 546 NYYNNNNNNNNN
10 190226_190308 190308_a001 596 NYYNNNNNNNNN
10 190921_191001 191001_a000 486 YYYYYYYNYNNY
10 210226_210308_1 210308_a000 34 NNNNNNNNNNYN
11 190211_190222 190222_a000 606 NYYNNNNNNNNN
11 190921_191002 191002_a001 567 NYYYYYYNYNNY
12 171029_171110 171110_a000 404 NYYYYYYNYNNY
12 171029_171110 171110_a002 654 NYYNNNNNNNNN
12 190828_190909 190909_a000 396 NYYYYYYNYNNN
12 190828_190909 190909_a001 430 NYYYYYYNYNNN
12 190911_190923 190923_a001 413 NYYYYYYNYNNY
12 190921_191003 191003_a001 294 NYYYYYYNYNNN
12 191122_191204 191204_a000 782 NYYYYYYNYNNY
12 191122_191204 191204_a001 650 YYYYYYYNYNNY
"""

# Supplementary file 2 (figure supplements), the same sessions in the same order. Its
# header reads 1S 1A, 1S 1B, 1S 1D, 1S 1E, 2S 1A,B, 2S 1C, 2S 1E, 3S 1A, 3S 1B, 3S 1D,
# 3S 1E, 3S 2A, 3S 2B, 4S 1A: 14 columns. The 2S 1A,B column spans two grid columns, in
# the header and in every row, with one flag; the copy repeats that flag as 2S1A and 2S1B.
SUPP2_COLUMNS = ["1S1A", "1S1B", "1S1D", "1S1E", "2S1A", "2S1B", "2S1C", "2S1E", "3S1A",
                 "3S1B", "3S1D", "3S1E", "3S2A", "3S2B", "4S1A"]
SUPP2 = """\
YNNNYYNYNNYNYNN
YNNNYYNYNNYNYNN
YNYNYYNYYNYYYNN
YNNYYYNYYNYYYNN
YNNNYYNYYNYYYNN
YNNNYYNYYNYYYNN
YYNYYYYYNNYYYNN
YYNYYYYYYNYYYNY
YNNNYYNYNNYNYNN
YNNNYYNYNNYNYNN
YNNYYYNNNNYYYNN
YNNNYYNYNNYYYNN
YNNNYYNYYNYNYNN
YNNNYYNYNNYNYNN
YNNNYYNYNNYNYNN
YNNNYYNYNNYNYNN
YNNNYYNYNNYNYNN
YNNNYYNYNNYNYNN
YNNNYYNYNNYNYNN
YNNNYYNYNNYNYNN
YNNNYYNYNNYNYNN
YNNYYYNYYNYYYNN
YNYNYYNYYNYYYNN
YNNNYYNYNNYYYNN
YNNNYYNYNYYYYNN
YNNNYYNYNNYNYNN
YNNNYYNYNNYNYNN
YNNNYYNYNNYNYNN
YNNYYYNYYNYYYNN
YNNNYYNYNNYYYNN
YNNNYYNYNNYYYNN
YNNNYYNYYNYYYNN
YNNNYYNYYNYYYNN
YNNNYYNYNNYNNNN
YNNNYYNYNNYNNNN
YNNNYYNYNNYNNNN
YNNNYYNYNNYNNNN
YNNNYYNYNNYNNNN
YNNNYYNYNNYNNNN
YNNNYYNYNNYNNNN
YNNNYYNYNNYNNNN
YNNNYYNYNNYNNNN
YNNNYYNYNNYYNNN
YNNNYYNYNNYYNNN
NNNNNNNNNNNNNNN
NNNNNNNNNNNNNNN
YNNNNNNNNNYNNNN
YNNNNNNNNNYNNNN
YNNNNNNNNNYNNNN
YNNNNNNNNNYNNNN
YNYNYYNYYNYYNYN
NNNNNNNNNNNNNNN
YNNNNNNNNNYNNNN
YNNNYYNYYNYYNYN
YNNNYYNYNYYNNYN
YNNNNNNNNNYNNNN
YNNNYYNYNNYNNYN
YNNNYYNYNNYNNYN
YNNNYYNYNNYNNYN
YNNNYYNYNNYYNYN
YNNNYYNYYNYYNYN
YNYNYYNYYNYYNYY
"""


def session_table():
    """Supplementary files 1 and 2 as one table, one row per session, Y as True."""
    rows = []
    for line, flags2 in zip(SUPP1.splitlines(), SUPP2.splitlines()):
        age, subject, session, n_cells, flags1 = line.split()
        row = {"age": int(age), "subject": subject, "session": session,
               "n_cells_paper": int(n_cells)}
        row.update({c: f == "Y" for c, f in zip(SUPP1_COLUMNS, flags1)})
        row.update({c: f == "Y" for c, f in zip(SUPP2_COLUMNS, flags2)})
        rows.append(row)
    return pd.DataFrame(rows)


def seed(claim_id, offset=0):
    """The claim's seed (protocol, Write the entry); offset 1000..4000 for the seed check."""
    return zlib.crc32(f"{PAPER_KEY}/{claim_id}".encode()) + offset


MANIFEST = f"https://dandiarchive.s3.amazonaws.com/dandisets/{DANDISET}/{VERSION}/assets.jsonld"


def _get(url, method="get", tries=3):
    """A request to the archive, retried with backoff on a server error; a request that still
    fails raises."""
    import time
    for i in range(tries):
        try:
            r = requests.request(method, url, allow_redirects=True, timeout=60)
            if r.status_code < 500:
                r.raise_for_status()
                return r
        except requests.ConnectionError:
            if i == tries - 1:
                raise
        time.sleep(10 * 2 ** i)
    r.raise_for_status()


def list_assets():
    """The assets of the pinned version, from the version's manifest that the archive publishes
    in its bucket (assets.jsonld): path, identifier and public blob URL of each asset. The REST
    API answered 503, and then 403 on its signed download URLs, on 2026-12-10, while the bucket
    stayed readable."""
    manifest = _get(MANIFEST).json()
    assets = [{"path": a["path"], "asset_id": a["identifier"], "size": a["contentSize"],
               "s3": [u for u in a["contentUrl"] if "s3.amazonaws.com" in u][0]} for a in manifest]
    return sorted(assets, key=lambda a: a["path"])


def open_asset(asset):
    """Stream one asset (a dict from list_assets) from its blob URL."""
    return h5py.File(remfile.File(asset["s3"]), "r")


def _str(x):
    v = x[()]
    return v.decode() if isinstance(v, bytes) else str(v)


def load_session(asset, dff=False):
    """Read one file and reduce it to what the analyses use (DF/F only when dff)."""
    f = open_asset(asset)
    g = f["general"]
    s = {"path": asset["path"], "asset_id": asset["asset_id"],
         "subject": _str(g["subject/subject_id"]), "session": _str(g["session_id"]),
         "age_label": _str(g["subject/age"]), "genotype": _str(g["subject/genotype"]),
         "indicator": _str(g["optophysiology/my_imgpln/indicator"]),
         "imaging_rate": float(g["optophysiology/my_imgpln/imaging_rate"][()]),
         "movie_rate": float(f["acquisition/motion_corrected_ci_movie/starting_time"].attrs["rate"]),
         "movie_frames": f["acquisition/motion_corrected_ci_movie/data"].shape[0]}
    s["age"] = int(s["age_label"].strip("PD"))
    fl = f["processing/ophys/fluorescence_all_cells"]
    s["n_rois"] = f["processing/ophys/all_cells/my_plane_seg/id"].shape[0]
    s["has_raster"] = RASTER in fl
    ts_key = RASTER if s["has_raster"] else "raw_traces"
    ts = fl[ts_key + "/timestamps"][:]
    if s["has_raster"]:
        r = fl[RASTER + "/data"][:]
        s["raster_values"] = np.unique(r)
        s["active"] = r.astype(bool)
        s["cell_type"] = np.array([x.decode() if isinstance(x, bytes) else x
                                   for x in fl[RASTER + "/control_description"][:]])
        if ts.size > r.shape[0]:
            ts = ts[: r.shape[0]]
    else:
        s["cell_type"] = np.array(["axon"] * s["n_rois"])
    if dff or not s["has_raster"]:
        F = fl["raw_traces/data"][:].astype(np.float32)
        med = np.median(F, axis=0)
        s["raw_min"] = float(F.min())
        s["raw_median_min"] = float(med.min())
        s["dff"] = ((F - med) / med).astype(np.float32)
        s["med_f"] = med
        s["dff_sd"] = s["dff"].std(axis=0)
        del F
    s["ts"] = ts
    s["n_frames"] = ts.size
    s["ci_ts"] = f["acquisition/ci_frames/timestamps"][:]
    s["raw_unit"] = fl["raw_traces/data"].attrs["unit"]
    inv = f.get("intervals/invalid_times")
    s["invalid"] = (np.c_[inv["start_time"][:], inv["stop_time"][:]] if inv is not None
                    else np.zeros((0, 2)))
    epochs = {}
    if "processing/behavior/BehavioralEpochs" in f:
        be = f["processing/behavior/BehavioralEpochs"]
        for k in be:
            d = be[k]["data"][:]
            t = be[k]["timestamps"][:]
            epochs[k.strip()] = (t.reshape(-1, 2), d)
    s["epochs_raw"] = epochs
    s["epochs"] = {k: v[0] for k, v in epochs.items()}
    s["has_emg"] = "processing/behavior/BehavioralTimeSeries/emg" in f
    f.close()
    return s


def load_all(assets, dff=False, workers=4):
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda a: load_session(a, dff), assets))


# ---------------------------------------------------------------- epochs and frames

def times_to_frames(ts, times):
    """Nearest frame index for each time."""
    i = np.clip(np.searchsorted(ts, times), 1, ts.size - 1)
    left = ts[i - 1]
    return np.where(np.abs(times - left) <= np.abs(ts[i] - times), i - 1, i)


def movement_intervals(s, labels=None):
    """Epochs of the given labels (default: all but sleep labels), (n, 2) in seconds."""
    if labels is None:
        labels = [k for k in s["epochs"] if k not in SLEEP_LABELS]
    arrs = [s["epochs"][k] for k in labels if k in s["epochs"]]
    return np.concatenate(arrs) if arrs else np.zeros((0, 2))


def merged_periods(ts, intervals):
    """Frame periods [begin, end) of the union of the intervals (nwb_utils.intervals_mvt)."""
    mask = np.zeros(ts.size, dtype=bool)
    for a, b in intervals:
        mask |= (ts >= a) & (ts <= b)
    d = np.diff(mask.astype(int))
    begs = list(np.nonzero(d == 1)[0] + 1)
    ends = list(np.nonzero(d == -1)[0] + 1)
    if mask[0]:
        begs.insert(0, 0)
    if mask[-1]:
        ends.append(mask.size)
    return np.array(list(zip(begs, ends)), dtype=int).reshape(-1, 2)


def movement_onsets(s, labels=None):
    """Onset frames of merged movements."""
    p = merged_periods(s["ts"], movement_intervals(s, labels))
    return p[:, 0]


def window_ok(s, onsets, half_s):
    """Onsets whose window of +-half_s seconds lies in the recording and crosses no pause."""
    ts = s["ts"]
    ok = []
    for o in onsets:
        t0, t1 = ts[o] - half_s, ts[o] + half_s
        if t0 < ts[0] or t1 > ts[-1]:
            ok.append(False)
            continue
        bad = np.any((s["invalid"][:, 0] <= t1) & (s["invalid"][:, 1] >= t0))
        ok.append(not bad)
    return np.asarray(onsets)[np.asarray(ok, dtype=bool)]


# ---------------------------------------------------------------- PMTH

def half_frames(rate, seconds=10.0):
    """CICADA psth_range_in_frames = ceil(range_ms / frame_ms)."""
    return math.ceil(seconds * 1000 / (1000 / rate))


def common_bins(lowest_rate, seconds=10.0):
    step = 1000 / lowest_rate
    edges = np.arange(-seconds * 1000, seconds * 1000 + step, step)
    edges[-1] = seconds * 1000
    centres = (edges[:-1] + edges[1:]) / 2 / 1000
    return edges, centres


def fill_bins(edges, values, times_ms):
    """cicada_psth_analysis.fill_bins: values put in the bins of their times (mean if two)."""
    out = np.full(len(edges) - 1, np.nan)
    for v, t in zip(values, times_ms):
        i = min(bisect_right(edges, t) - 1, len(out) - 1)
        out[i] = v if np.isnan(out[i]) else np.mean((out[i], v))
    return out


def count_trace(t_idx, c_idx, shifts, T):
    """Per-frame number of active cells after rolling cell c by shifts[c]."""
    return np.bincount((t_idx + shifts[c_idx]) % T, minlength=T)


def session_pmth_counts(s, onsets, cells, rng, n_surr=500, K=None):
    """Median PMTH (% of cells active) of one session, and of each surrogate.

    Returns the frame offsets, the median PMTH and an (n_surr, 2K+1) array.
    """
    T = s["n_frames"]
    K = K or half_frames(s["movie_rate"])
    act = s["active"][:, cells]
    n = act.shape[1]
    t_idx, c_idx = np.nonzero(act)
    win = onsets[:, None] + np.arange(-K, K + 1)[None, :]
    real = np.median(count_trace(t_idx, c_idx, np.zeros(n, int), T)[win], axis=0) / n * 100
    surr = np.empty((n_surr, 2 * K + 1))
    for i in range(n_surr):
        sh = rng.integers(1, T, size=n)
        surr[i] = np.median(count_trace(t_idx, c_idx, sh, T)[win], axis=0) / n * 100
    return np.arange(-K, K + 1), real, surr


def session_pmth_dff(s, onsets, cells, rng, n_surr=500, K=None, surr_s=2.0, weights=None):
    """Median PMTH of the summed DF/F divided by the number of cells, and the surrogate
    median PMTHs in the bins from onset to surr_s seconds after it (each cell rolled by its
    own random integer). The surrogates are computed only where the criterion tests them,
    to keep the run short. weights (per cell, optional) multiply each cell's DF/F first."""
    T = s["n_frames"]
    K = K or half_frames(s["movie_rate"])
    X = s["dff"][:, cells]
    if weights is not None:
        X = X * weights[cells][None, :].astype(np.float32)
    n = X.shape[1]
    win = onsets[:, None] + np.arange(-K, K + 1)[None, :]
    real = np.median(X.sum(axis=1)[win], axis=0) / n
    Ks = half_frames(s["movie_rate"], surr_s)
    soff = np.arange(0, Ks + 1)
    wins = (onsets[:, None] + soff[None, :]).ravel().astype(np.int64)
    flat = np.ascontiguousarray(X.T).ravel()
    base = np.arange(n, dtype=np.int64)[:, None] * T
    surr = np.empty((n_surr, soff.size))
    for i in range(n_surr):
        sh = rng.integers(1, T, size=n)
        idx = wins[None, :] - sh[:, None]
        idx %= T
        idx += base
        vals = np.take(flat, idx).sum(axis=0).reshape(len(onsets), -1)
        surr[i] = np.median(vals, axis=0) / n
    return np.arange(-K, K + 1), real, soff, surr


def group_pmth(sessions_out, lowest_rate):
    """Put session PMTHs on the common grid; group median and surrogate group PMTHs.

    sessions_out: list of (rate, offsets, real, surr_offsets, surr).
    Returns centres (s), per-session binned real (n_ses, n_bins), group median,
    surrogate group medians (n_surr, n_bins) and, per session, surrogate binned arrays.
    """
    edges, centres = common_bins(lowest_rate)
    reals, surrs = [], []
    for rate, off, real, soff, surr in sessions_out:
        reals.append(fill_bins(edges, real, off * 1000 / rate))
        surrs.append(np.array([fill_bins(edges, x, soff * 1000 / rate) for x in surr]))
    reals = np.array(reals)
    surrs = np.array(surrs)  # n_ses, n_surr, n_bins
    group = np.nanmedian(reals, axis=0)
    with np.errstate(all="ignore"):
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            sgroup = np.nanmedian(surrs, axis=0)
    return centres, reals, group, sgroup, surrs


def surrogate_lines(sgroup, surrs, centres):
    """The readings of the chance lines of a group PMTH.

    (a) 5th and 95th percentiles over all bins of all surrogate group PMTHs;
    (b) 5th and 95th percentiles across surrogates at each bin;
    (c) the code's line: 95th percentile of the maxima of each session's surrogate
        median PMTHs, pooled over sessions (cicada_psth_analysis.py lines 925-930, 1191),
        and the 5th percentile of the minima as its counterpart.
    """
    vals = sgroup[np.isfinite(sgroup)]
    a = (np.percentile(vals, 5), np.percentile(vals, 95))
    b = (np.nanpercentile(sgroup, 5, axis=0), np.nanpercentile(sgroup, 95, axis=0))
    mx = np.nanmax(surrs, axis=2).ravel()
    mn = np.nanmin(surrs, axis=2).ravel()
    c = (np.percentile(mn, 5), np.percentile(mx, 95))
    return {"a": a, "b": b, "c": c}


def crossings(group, centres, lines, t0=0.0, t1=2.0):
    """Whether the group median goes above the high line, or below the low line, in [t0, t1]."""
    w = (centres >= t0) & (centres <= t1)
    out = {}
    for k, (lo, hi) in lines.items():
        lo_w = lo[w] if np.ndim(lo) else lo
        hi_w = hi[w] if np.ndim(hi) else hi
        out[k] = (bool(np.any(group[w] > hi_w)), bool(np.any(group[w] < lo_w)))
    return out


# ---------------------------------------------------------------- transients

def onsets_matrix(active):
    """Onset frames of each transient (a 0 to 1 step of the active raster)."""
    a = active.astype(np.int8)
    on = np.zeros_like(a, dtype=bool)
    on[0] = a[0] == 1
    on[1:] = (a[1:] == 1) & (a[:-1] == 0)
    return on


def sce_fraction(s, rng, n_surr=300, pct=99, distance=5):
    """Per cell fraction of transients in SCEs, the threshold and the number of SCEs."""
    act = s["active"]
    T, n = act.shape
    t_idx, c_idx = np.nonzero(act)
    counts = act.sum(axis=1)
    sur = np.empty((n_surr, T), dtype=np.int32)
    for i in range(n_surr):
        sur[i] = count_trace(t_idx, c_idx, rng.integers(1, T, size=n), T)
    thr = np.percentile(sur.ravel(), pct)
    peaks = signal.find_peaks(counts, height=thr, distance=distance)[0]
    n_tr = onsets_matrix(act).sum(axis=0)
    in_sce = np.minimum(act[peaks].sum(axis=0), n_tr)
    with np.errstate(invalid="ignore", divide="ignore"):
        frac = in_sce / n_tr
    return frac, thr, len(peaks)


def activity_ratio(s, onsets, cells, reading):
    """Post-movement activity (%) per movement, NaN where it has no value.

    reading 'b' (code): onsets after / (before + after), 2 s each side, onset frame after.
    reading 'a' (Methods wording): distinct cells active after / distinct cells active in
    the 4 s window.
    """
    ts = s["ts"]
    act = s["active"][:, cells]
    on = onsets_matrix(act)
    out = []
    for o in onsets:
        t = ts[o]
        if t - 2 < ts[0] or t + 2 > ts[-1]:
            out.append(np.nan)
            continue
        if np.any((s["invalid"][:, 0] <= t + 2) & (s["invalid"][:, 1] >= t - 2)):
            out.append(np.nan)
            continue
        a = times_to_frames(ts, np.array([t - 2]))[0]
        b = times_to_frames(ts, np.array([t + 2]))[0]
        if reading == "b":
            before = on[a:o].sum()
            after = on[o:b + 1].sum()
        else:
            before_after = act[a:b + 1].any(axis=0)
            after_c = act[o:b + 1].any(axis=0)
            before = before_after.sum() - after_c.sum()
            after = after_c.sum()
        tot = before + after
        out.append(after / tot * 100 if tot > 0 else np.nan)
    return np.array(out)


def immobility_cells(s, rng, n_surr=100, pct=99):
    """Real and threshold counts of onsets in rest frames, per cell."""
    T = s["n_frames"]
    on = onsets_matrix(s["active"])
    rest = np.ones(T, dtype=bool)
    for a, b in movement_intervals(s):
        fa, fb = times_to_frames(s["ts"], np.array([a, b]))
        rest[fa:fb] = False
    real = on[rest].sum(axis=0)
    thr = np.empty(on.shape[1])
    for c in range(on.shape[1]):
        t = np.nonzero(on[:, c])[0]
        if t.size == 0:
            thr[c] = 0
            continue
        sh = rng.integers(1, T, size=n_surr)
        cnt = rest[(t[None, :] + sh[:, None]) % T].sum(axis=1)
        thr[c] = np.percentile(cnt, pct)
    return real, thr


# ---------------------------------------------------------------- fits

def boltzmann(x, bottom, top, v50, slope):
    return bottom + (top - bottom) / (1 + np.exp((v50 - x) / slope))


def fit_sigmoid(x, y, fixed=False):
    """Least-squares Boltzmann sigmoid (GraphPad's). fixed: bottom 0, top 100."""
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    if fixed:
        f = lambda x, v50, slope: boltzmann(x, 0, 100, v50, slope)  # noqa: E731
        p0 = [9, 0.5]
    else:
        f = boltzmann
        p0 = [np.min(y), np.max(y), 9, 0.5]
    p, _ = optimize.curve_fit(f, x, y, p0=p0, maxfev=20000)
    pred = f(x, *p)
    r2 = 1 - np.sum((y - pred) ** 2) / np.sum((y - y.mean()) ** 2)
    names = ["v50", "slope"] if fixed else ["bottom", "top", "v50", "slope"]
    return dict(zip(names, p)), r2


# ---------------------------------------------------------------- cross-correlogram

def pmth_group(sessions, onsets_of, cells_of, rng, kind="counts", n_surr=500, weights_of=None):
    """Group PMTH over sessions. onsets_of(s) gives the onset frames (before the window
    check), cells_of(s) a boolean mask of cells, weights_of(s) optional per-cell weights of
    DF/F. Sessions with no movement or no cell are skipped and counted."""
    outs, n_mov, used, skipped = [], [], [], []
    for s in sessions:
        on = window_ok(s, onsets_of(s), 10.0)
        cells = cells_of(s)
        if len(on) == 0 or cells.sum() == 0:
            skipped.append(s["session"])
            continue
        if kind == "counts":
            off, real, surr = session_pmth_counts(s, on, cells, rng, n_surr)
            outs.append((s["movie_rate"], off, real, off, surr))
        else:
            wts = weights_of(s) if weights_of is not None else None
            off, real, soff, surr = session_pmth_dff(s, on, cells, rng, n_surr, weights=wts)
            outs.append((s["movie_rate"], off, real, soff, surr))
        n_mov.append(len(on))
        used.append(s)
    lowest = min(o[0] for o in outs)
    centres, reals, group, sgroup, surrs = group_pmth(outs, lowest)
    return {"centres": centres, "reals": reals, "group": group, "sgroup": sgroup,
            "surrs": surrs, "n_movements": n_mov, "sessions": used, "skipped": skipped,
            "lowest_rate": lowest}


def crosscorr_session(s, max_lag=11.0, margin=2.0, lag_axis="frames"):
    """somatic-inhibition correlations_exp.compute_corrs, cross-correlogram E (pyramidal
    mean) against I (all other cells), summed over non-movement periods. Positive lag is E
    after I. lag_axis "frames": (j - w) / fs for output index j, zero lag at j = w; "code":
    the code's linspace, shifted by half a frame (see the module docstring)."""
    fs = s["movie_rate"]
    w = int(fs * max_lag) + 1
    ras = s["active"].T.astype(float)
    pyr = s["cell_type"] == "pyramidal"
    e = ras[pyr].mean(axis=0)
    i = ras[~pyr].mean(axis=0)
    ts = s["ts"]
    mask_mvt = np.zeros(ts.size, dtype=bool)
    for a, b in movement_intervals(s):
        mask_mvt |= (ts >= a - margin) & (ts <= b + margin)
    mask = ~mask_mvt
    d = np.diff(mask.astype(int))
    begs = list(np.nonzero(d == 1)[0] + 1)
    ends = list(np.nonzero(d == -1)[0] + 1)
    if mask[0]:
        begs.insert(0, 0)
    if mask[-1]:
        ends.append(mask.size)
    periods = np.array(list(zip(begs, ends)), dtype=int).reshape(-1, 2)
    ec = e - e[mask].mean()
    ic = i - i[mask].mean()
    cc = np.zeros(2 * w)
    used = 0
    for a, b in periods:
        if b - a < 2 * w + 1:
            continue
        x = ec[a:b][w:-w]
        y = ic[a:b]
        cc += signal.correlate(x, y, mode="valid")[: 2 * w]
        used += 1
    if lag_axis == "code":
        lags = np.linspace(-(cc.size // 2) / fs, (cc.size // 2) / fs, cc.size)
    else:
        lags = (np.arange(cc.size) - w) / fs
    return lags, cc, used


def lognorm_fit(durations, max_lag=15.0, n_bins=50):
    """correlations_exp.movement_inter_hist: weighted fit of the log-normal pdf."""
    bins = np.linspace(0, max_lag, n_bins)
    ctr = (bins[:-1] + bins[1:]) / 2
    vals, _ = np.histogram(durations, bins=bins)
    norm = np.sum(vals) * (bins[1] - bins[0])
    err = np.sqrt(vals + 1) / norm
    f = lambda t, sigma, mu: stats.lognorm.pdf(t, s=sigma, scale=np.exp(mu))  # noqa: E731
    (sigma, mu), _ = optimize.curve_fit(f, ctr, vals / norm, sigma=err, p0=[1.0, 0])
    return mu, sigma


# ---------------------------------------------------------------- LIF model

LIBCONFIG_URL = "https://github.com/hyperrealm/libconfig/archive/refs/tags/v1.7.3.tar.gz"
LIBCONFIG_SHA256 = "68757e37c567fd026330c8a8449aa5f9cac08a642f213f2687186b903bd7e94e"


def build_lif(files, workdir):
    """Build the LIF extension of somatic-inhibition in workdir and return the directory that
    holds the module. files maps the archive's paths to their bytes. libconfig is compiled
    from its release tarball, checked against LIBCONFIG_SHA256, as a static library; the
    extension is compiled as its setup.py does (-O3 -march=native), with -DNDEBUG as a
    setuptools build adds it: without it the assertion in gen_conmat (utils.cpp line 190)
    stops every run in which a neuron draws itself as a presynaptic partner."""
    import hashlib
    import os
    import subprocess
    import sysconfig
    import tarfile
    os.makedirs(workdir, exist_ok=True)
    blob = _get(LIBCONFIG_URL).content
    digest = hashlib.sha256(blob).hexdigest()
    if digest != LIBCONFIG_SHA256:
        raise RuntimeError(f"libconfig tarball has SHA-256 {digest}")
    with tarfile.open(fileobj=io.BytesIO(blob)) as tf:
        tf.extractall(workdir, filter="data")
    src = os.path.join(workdir, "libconfig-1.7.3")
    prefix = os.path.join(workdir, "libconfig")
    run = lambda cmd: subprocess.run(cmd, check=True, capture_output=True, text=True)  # noqa: E731
    run(["cmake", "-S", src, "-B", os.path.join(src, "build"), "-DCMAKE_POLICY_VERSION_MINIMUM=3.5",
         f"-DCMAKE_INSTALL_PREFIX={prefix}", "-DBUILD_EXAMPLES=OFF", "-DBUILD_TESTS=OFF",
         "-DBUILD_SHARED_LIBS=OFF", "-DCMAKE_POSITION_INDEPENDENT_CODE=ON"])
    run(["cmake", "--build", os.path.join(src, "build"), "-j4"])
    run(["cmake", "--install", os.path.join(src, "build")])
    lif_src = os.path.join(workdir, "liblif")
    os.makedirs(lif_src, exist_ok=True)
    for k, v in files.items():
        if k.startswith("src/liblif/"):
            with open(os.path.join(lif_src, os.path.basename(k)), "wb") as fh:
                fh.write(v)
    out = os.path.join(workdir, "lifsimu" + sysconfig.get_config_var("EXT_SUFFIX"))
    run(["g++", "-DNDEBUG", "-O3", "-march=native", "-shared", "-fPIC",
         f"-I{sysconfig.get_paths()['include']}", f"-I{np.get_include()}",
         f"-I{os.path.join(prefix, 'include')}",
         os.path.join(lif_src, "simlifmodule.cpp"), os.path.join(lif_src, "utils.cpp"),
         os.path.join(prefix, "lib", "libconfig++.a"), "-o", out])
    return workdir


def lif_set_inh(conf, inh):
    """lif_simulation.run_twitch and model_corrs: the parameters of an inhibition strength."""
    d = conf["dynamics"]
    for k in ("j_ei", "he0", "hi0", "je_twi", "ji_twi"):
        d[k] = d[f"{k}_{inh}"]


def lif_run(args):
    """One call of lifsimu.simu, for a process pool. args: (module directory, conf, t_stop
    key, stimulus duration in s or None for no input, seed). Returns the binned output
    (time in ms, E and I active fractions, ...), as lif_simulation.py gets it."""
    import os
    import sys
    mod_dir, conf, t_key, dur, rng_seed = args
    # the extension prints its parameters on each call; keep them out of the notebook
    devnull = os.open(os.devnull, os.O_WRONLY)
    os.dup2(devnull, 1)
    if mod_dir not in sys.path:
        sys.path.insert(0, mod_dir)
    import lifsimu
    sp = conf["simu"]
    tspan = np.arange(-sp["pre_time"], sp[t_key], sp["dt"])
    ff = np.zeros(tspan.size)
    if dur is not None:
        ff[(tspan > 0) & (tspan < dur * 1000)] = 1
    sp["rng_seed"] = int(rng_seed)
    return lifsimu.simu(tspan, ff, conf)


def lif_calcium(conf, x):
    """lif_simulation.calcium_ker and its convolution ('same')."""
    tau, wb = conf["simu"]["tau_calcium"], conf["simu"]["w_bin"]
    r = np.arange(-20000.0, 20000.0, wb)
    ker = np.exp(-r / tau) / tau * wb
    ker[r < 0] = 0
    return signal.convolve(x, ker, mode="same")


def lif_cross(conf, bin_resp):
    """lif_simulation.model_corrs after the simulation: E-I cross-correlogram of the
    calcium-convolved, mean-centred population activities. Returns the lag (s, positive: E
    after I, from the output index) and the code's own axis (tspan_cross reversed, as
    compute_corrs plots it), with the correlogram divided by its maximum."""
    mask = bin_resp[:, 0] >= 0
    pe = bin_resp[mask, 1] - np.mean(bin_resp[mask, 1])
    pi = bin_resp[mask, 2] - np.mean(bin_resp[mask, 2])
    pe = lif_calcium(conf, pe)
    pi = lif_calcium(conf, pi)
    t = bin_resp[mask, 0] * 1e-3
    win = conf["simu"]["corr_window"]
    lr = (t > win) & (t < t[-1] - win)
    cc = signal.correlate(pi, pe[lr], mode="valid")
    cc /= np.max(cc)
    m0 = int(np.nonzero(lr)[0][0])
    dt = conf["simu"]["w_bin"] * 1e-3
    lags = (m0 - np.arange(cc.size)) * dt
    code_t = np.copy(t[: cc.size])
    code_t -= code_t[-1] // 2
    return lags, code_t[::-1], cc
