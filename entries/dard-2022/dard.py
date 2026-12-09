"""Loading and measures for Dard et al. (2022), eLife 11:e78116, on DANDI:000219.

The files are streamed from the archive at the pinned version (VERSION); nothing is written to
disk. Where each parameter comes from:

- Session table and figure columns: Supplementary files 1 and 2 of the paper (SUPP1, SUPP2
  below, copied from the .docx tables; they are the paper's selection, not results).
- Movement epochs: every BehavioralEpochs series except the vigilance states and the EMG
  twitches ('wake', 'twitches_blumberg', 'rem sleep', 'wake-sleep-transition'), as the paper's
  model code does (somatic-inhibition at 98b243e4, src/helpers/nwb_utils.py, load_all_periods).
  Overlapping epochs of different labels are merged into one movement; this is an assumption
  (the Methods say all kinds of movements were combined, Behavior, and do not say how
  overlaps are counted).
- Twitches and complex movements (fig2s1b): labels holding "twitch" (not twitches_blumberg)
  and labels holding "compl", "cmplx", "cmplex", "cplx" or "long_movement"; the Methods' third class,
  unclassified movements, takes the rest (startles, run/walk, single limbs). The mapping of
  the files' labels onto the Methods' classes is an assumption; the files do not document it.
- Cell types: the `control_description` of the raster series ('pyramidal', 'interneuron',
  'red_ins' = labelled interneuron), as the model code reads them (nwb_utils.load_cell_types).
- SCE detection: Methods, SCE detection (300 circular-shift surrogates, 99th percentile,
  peaks at least 5 frames apart), via the claim's criterion.
- PMTH: Methods, Peri-movement time histograms (20 s window, median over movements divided by
  the number of cells, 500 surrogates rolling each cell by a random integer between 1 and the
  number of frames). Movements whose window leaves the recording are dropped (standard choice).
- DF/F: (F - median F) / median F of the `raw_traces` series, the claims' reading (b); the
  files hold no DF/F series.
- Post-movement activity: Methods, Movement-related inhibition (4 s window centred on onset,
  2 s after), with the two readings of the claim.
- Immobility cells: Methods, Movement- and immobility-associated cells (100 circular shifts
  of onsets, 99th percentile).
- Cross-correlogram: somatic-inhibition src/correlations_exp.py (compute_crosscorr,
  interp_corrs) and nwb_utils.intervals_conseq (2 s margin), resampled at 12 Hz.
"""
import io
import zlib

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy import optimize, signal, stats

DANDISET = "000219"
VERSION = "0.260826.1155"
API = "https://api.dandiarchive.org/api"

# Supplementary file 1 (main figures): Age, SubjectID, SessionID, N_Cells and inclusion per panel.
SUPP1 = """age,subject,session,n_cells,1A,1B,1C,2A,2B,2C,2D,3A,3B,4C,4D,5C
5,190320_190325,190325_a000,633,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
5,190320_190325,190325_a001,919,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
5,191205_191210_0,191210_a000,316,Y,Y,Y,Y,Y,Y,Y,Y*,N,N,N,Y
5,191205_191210_0,191210_a001,128,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
5,191205_191210_1,191210_a000,512,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
5,191205_191210_1,191210_a001,117,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
5,200306_200311,200311_a000,388,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
5,200306_200311,200311_a001,272,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,N
6,180201_180207,180207_a001,566,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
6,180201_180207,180207_a002,405,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
6,190921_190927_1,190927_a000,240,N,Y,Y,Y,Y,Y,N,Y,N,N,N,N
6,191205_191211_1,191211_a000,566,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
6,191205_191211_1,191211_a001,395,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
7,180201_180208,180208_a000,515,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
7,180201_180208,180208_a001,846,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
7,180201_180208,180208_a002,742,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
7,180201_180208,180208_a003,622,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
7,190226_190305,190305_a000,410,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
7,190320_190327,190327_a000,824,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
7,190320_190327,190327_a001,678,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
7,190320_190327,190327_a002,655,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
7,200103_200110_0,200110_a000,453,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
7,200103_200110_0,200110_a001,486,Y,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
7,200206_200213,200213_a000,611,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
7,200206_200213,200213_a001,322,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,N
8,181009_181017,181017_a000,627,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
8,181009_181017,181017_a001,588,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
8,181016_181024,181024_a005,565,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
8,190921_190929_1,190929_a000,698,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
8,191205_191213,191213_a000,712,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,N
8,191205_191213,191213_a001,297,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,N
8,191212_191220,191220_a001,537,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
8,191212_191220,191220_a003,620,N,Y,Y,Y,Y,Y,Y,Y,N,N,N,Y
9,171211_171220,171220_a001,372,N,Y,Y,Y,Y,Y,Y,N,N,N,N,Y
9,190211_190220_0,190220_a000,378,N,Y,Y,Y,Y,Y,Y,N,N,N,N,Y
9,190211_190220_0,190220_a001,942,N,Y,Y,Y,Y,Y,Y,N,N,N,N,Y
9,190211_190220_0,190220_a002,813,N,Y,Y,Y,Y,Y,Y,N,N,N,N,Y
9,190211_190220_0,190220_a003,797,N,Y,Y,Y,Y,Y,Y,N,N,N,N,Y
9,190305_190314,190314_a000,443,N,Y,Y,Y,Y,Y,Y,N,N,N,N,Y
9,190305_190314,190314_a001,500,N,Y,Y,Y,Y,Y,Y,N,N,N,N,Y
9,190313_190322,190322_a000,844,N,Y,Y,Y,Y,Y,Y,N,N,N,N,Y
9,190313_190322,190322_a001,696,N,Y,Y,Y,Y,Y,Y,N,N,N,N,Y
9,190921_190930,190930_a001,1050,N,Y,Y,Y,Y,Y,Y,N,N,N,N,N
9,190921_190930,190930_a003,849,N,Y,Y,Y,Y,Y,Y,N,N,N,N,N
9,200108_200117_1,200117_a001,34,N,N,N,N,N,N,N,N,N,N,Y,N
9,210226_210307_1,210307_a000,36,N,N,N,N,N,N,N,N,N,Y,Y,N
10,190211_190221_0,190221_a003,607,N,Y,Y,N,N,N,N,N,N,N,N,N
10,190211_190221_0,190221_a005,928,N,Y,Y,N,N,N,N,N,N,N,N,N
10,190226_190308,190308_a000,546,N,Y,Y,N,N,N,N,N,N,N,N,N
10,190226_190308,190308_a001,596,N,Y,Y,N,N,N,N,N,N,N,N,N
10,190921_191001,191001_a000,486,Y,Y,Y,Y,Y,Y,Y,N,Y,N,N,Y
10,210226_210308_1,210308_a000,34,N,N,N,N,N,N,N,N,N,N,Y,N
11,190211_190222,190222_a000,606,N,Y,Y,N,N,N,N,N,N,N,N,N
11,190921_191002,191002_a001,567,N,Y,Y,Y,Y,Y,Y,N,Y,N,N,Y
12,171029_171110,171110_a000,404,N,Y,Y,Y,Y,Y,Y,N,Y,N,N,Y
12,171029_171110,171110_a002,654,N,Y,Y,N,N,N,N,N,N,N,N,N
12,190828_190909,190909_a000,396,N,Y,Y,Y,Y,Y,Y,N,Y,N,N,N
12,190828_190909,190909_a001,430,N,Y,Y,Y,Y,Y,Y,N,Y,N,N,N
12,190911_190923,190923_a001,413,N,Y,Y,Y,Y,Y,Y,N,Y,N,N,Y
12,190921_191003,191003_a001,294,N,Y,Y,Y,Y,Y,Y,N,Y,N,N,N
12,191122_191204,191204_a000,782,N,Y,Y,Y,Y,Y,Y,N,Y*,N,N,Y
12,191122_191204,191204_a001,650,Y,Y,Y,Y,Y,Y,Y,N,Y,N,N,Y
"""

# Supplementary file 2 (figure supplements), the same rows in the same order; column labels
# as the .docx header gives them (figure supplement and panel).
SUPP2_COLS = ["1S1A", "1S1B", "1S1D", "1S1E", "2S1A", "2S1B", "2S1C", "2S1E", "3S1A", "3S1B",
              "3S1D", "3S1E", "3S2A", "3S2B", "4S1A"]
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

NOT_MOVEMENT = {"wake", "twitches_blumberg", "rem sleep", "wake-sleep-transition"}


def session_table():
    """Supplementary files 1 and 2 as one table, one row per session, panels as booleans."""
    t = pd.read_csv(io.StringIO(SUPP1), dtype=str)
    t["age"] = t["age"].astype(int)
    t["n_cells"] = t["n_cells"].astype(int)
    for c in t.columns[4:]:
        t[c] = t[c].str.startswith("Y")
    rows = SUPP2.split()
    for j, c in enumerate(SUPP2_COLS):
        t[c] = [r[j] == "Y" for r in rows]
    t["key"] = t["subject"] + "/" + t["session"]
    return t


def assets():
    """Asset paths and download URLs of the pinned version."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=200"
    out = []
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        d = r.json()
        out += d["results"]
        url = d["next"]
    return pd.DataFrame([{"path": a["path"], "asset_id": a["asset_id"], "size": a["size"]}
                         for a in out])


def _s(x):
    x = x[()]
    return x.decode() if isinstance(x, bytes) else str(x)


def movement_class(label):
    """Methods class of a BehavioralEpochs label: twitch, complex, unclassified, or None."""
    lab = label.strip().lower()
    if label in NOT_MOVEMENT:
        return None
    if "twitch" in lab:
        return "twitch"
    if any(k in lab for k in ("compl", "cmplx", "cmplex", "cplx", "long_movement")):
        return "complex"
    return "unclassified"


def load(asset_id, traces=False):
    """Stream one NWB file and return what the analyses use, as a dict.

    raster: (frames, cells) bool, DeepCINAC binary activity; ts: its timestamps (s);
    types: cell type per cell; epochs: {label: (n, 2) array of start and stop times (s)};
    invalid: (n, 2) invalid_times; fs: imaging rate from the movie series;
    dff: (frames, cells) float32 when traces=True.
    """
    url = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True,
                        timeout=60).url
    f = h5py.File(remfile.File(url), "r")
    s = {"session": _s(f["general/session_id"]), "subject": _s(f["general/subject/subject_id"]),
         "age_label": _s(f["general/subject/age"]),
         "indicator": _s(f["general/optophysiology/my_imgpln/indicator"]),
         "fs": float(f["acquisition/motion_corrected_ci_movie/starting_time"].attrs["rate"])}
    fl = f["processing/ophys/fluorescence_all_cells"]
    s["n_rois"] = int(f["processing/ophys/all_cells/my_plane_seg/id"].shape[0])
    s["series"] = list(fl.keys())
    rk = "raster dur v26_5_v37_6"
    if rk in fl:
        g = fl[rk]
        s["raster"] = g["data"][:].astype(bool)
        s["ts"] = g["timestamps"][:]
        s["types"] = np.array([_s(np.array(x)) if not isinstance(x, (str, bytes)) else
                               (x.decode() if isinstance(x, bytes) else x)
                               for x in g["control_description"][:]])
    else:
        s["raster"] = None
        s["ts"] = fl["raw_traces"]["timestamps"][:]
        s["types"] = None
    s["acquisition"] = {k: f["acquisition"][k].attrs.get("neurodata_type", "") for k in f["acquisition"]}
    s["acquisition"] = {k: v.decode() if isinstance(v, bytes) else str(v) for k, v in s["acquisition"].items()}
    s["ci_ts"] = f["acquisition/ci_frames/timestamps"][:]
    if s["raster"] is not None and len(s["ts"]) > s["raster"].shape[0]:
        # one file has more timestamps than raster frames; the model code keeps the first
        # ones (nwb_utils.load_raster), and so does this loader
        s["ts_extra"] = len(s["ts"]) - s["raster"].shape[0]
        s["ts"] = s["ts"][:s["raster"].shape[0]]
    ep = {}
    if "processing/behavior/BehavioralEpochs" in f:
        be = f["processing/behavior/BehavioralEpochs"]
        for k in be:
            t = be[k]["timestamps"][:]
            d = be[k]["data"][:]
            on, off = t[d > 0], t[d < 0]
            n = min(len(on), len(off))
            ep[k] = np.column_stack([on[:n], off[:n]]) if n else np.zeros((0, 2))
            if len(on) != len(off) or (n and np.any(off[:n] < on[:n])):
                s.setdefault("epoch_problems", []).append(k)
    s["epochs"] = ep
    s["epoch_desc"] = ({k: str(f["processing/behavior/BehavioralEpochs"][k].attrs.get("description", ""))
                        for k in ep} if ep else {})
    s["location"] = _s(f["general/optophysiology/my_imgpln/location"])
    s["plane_description"] = _s(f["general/optophysiology/my_imgpln/description"])
    s["behaviour_series"] = (list(f["processing/behavior/BehavioralTimeSeries"].keys())
                             if "processing/behavior/BehavioralTimeSeries" in f else [])
    if "intervals/invalid_times" in f:
        s["invalid"] = np.column_stack([f["intervals/invalid_times/start_time"][:],
                                        f["intervals/invalid_times/stop_time"][:]])
    else:
        s["invalid"] = np.zeros((0, 2))
    if traces:
        F = fl["raw_traces"]["data"][:].astype(np.float32)
        med = np.median(F, axis=0)
        s["dff"] = ((F - med) / med).astype(np.float32)
        del F
    f.close()
    return s


# ---------- movements ----------

def movement_epochs(s, classes=("twitch", "complex", "unclassified"), labels=None):
    """Movement epochs (start, stop) in seconds, overlapping epochs merged."""
    iv = [v for k, v in s["epochs"].items()
          if (labels is None and movement_class(k) in classes) or (labels is not None and k in labels)]
    if not iv:
        return np.zeros((0, 2))
    iv = np.concatenate(iv)
    if not len(iv):
        return np.zeros((0, 2))
    iv = iv[np.argsort(iv[:, 0])]
    out = [list(iv[0])]
    for a, b in iv[1:]:
        if a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return np.array(out)


def onset_frames(s, epochs):
    """Frame index of each movement onset (first frame at or after the onset time)."""
    return np.searchsorted(s["ts"], epochs[:, 0])


# ---------- activity ----------

def transients(col):
    """(onset, end) frame pairs of the runs of 1 in one cell's binary raster (end exclusive)."""
    d = np.diff(np.concatenate([[0], col.astype(np.int8), [0]]))
    return np.flatnonzero(d == 1), np.flatnonzero(d == -1)


def rolled_counts(active_frames, active_cells, shifts, T):
    """Per-frame number of active cells after rolling each cell by its shift."""
    return np.bincount((active_frames + shifts[active_cells]) % T, minlength=T)


def sce_frames(raster, rng, n_surr=300, pct=99, distance=5, inclusive=False):
    """SCE frames (Methods, SCE detection): peaks of the co-active count above the 99th
    percentile of the counts of n_surr surrogates (independent circular shift of each cell),
    at least `distance` frames apart; inclusive=True takes peaks at the threshold too, as
    scipy's find_peaks(height=threshold) in the CICADA code does. Returns (frames, threshold)."""
    T, N = raster.shape
    fr, ce = np.nonzero(raster)
    counts = raster.sum(axis=1)
    surr = np.empty((n_surr, T), dtype=np.int32)
    for i in range(n_surr):
        surr[i] = rolled_counts(fr, ce, rng.integers(0, T, N), T)
    thr = np.percentile(surr, pct)
    peaks, _ = signal.find_peaks(counts, height=thr if inclusive else thr + 1e-9, distance=distance)
    return peaks, thr


def fraction_in_sce(raster, sce):
    """Per cell, the fraction of its transients (onset to peak) that span an SCE frame."""
    is_sce = np.zeros(raster.shape[0] + 1, dtype=np.int64)
    is_sce[sce] = 1
    cum = np.concatenate([[0], np.cumsum(is_sce[:-1])])
    out = np.full(raster.shape[1], np.nan)
    for c in range(raster.shape[1]):
        on, end = transients(raster[:, c])
        if len(on):
            out[c] = np.mean((cum[end] - cum[on]) > 0)
    return out


def onset_counts(raster):
    """Number of transient onsets per cell."""
    r = raster.astype(np.int8)
    return (np.diff(np.vstack([np.zeros((1, r.shape[1]), np.int8), r]), axis=0) == 1).sum(axis=0)


def onset_matrix(raster):
    """Boolean (frames, cells): True at each transient onset."""
    r = raster.astype(np.int8)
    return np.diff(np.vstack([np.zeros((1, r.shape[1]), np.int8), r]), axis=0) == 1


def invalid_duration(s):
    """Seconds of invalid_times within the recording (intervals merged)."""
    iv = s["invalid"]
    if not len(iv):
        return 0.0
    iv = np.clip(iv, s["ts"][0], s["ts"][-1])
    iv = iv[np.argsort(iv[:, 0])]
    tot, cur = 0.0, list(iv[0])
    for a, b in iv[1:]:
        if a <= cur[1]:
            cur[1] = max(cur[1], b)
        else:
            tot += cur[1] - cur[0]
            cur = [a, b]
    return tot + cur[1] - cur[0]


# ---------- PMTH ----------

def window_index(onsets, half, T):
    """Frame index matrix (movements, 2*half+1) for windows inside the recording."""
    keep = (onsets - half >= 0) & (onsets + half < T)
    return onsets[keep][:, None] + np.arange(-half, half + 1)[None, :], int((~keep).sum())


def pmth_active(raster, onsets, half, rng, n_surr=500):
    """Session median PMTH of the % of active cells, and its n_surr surrogates.

    Returns (pmth (bins,), surrogates (n_surr, bins), movements used, dropped)."""
    T, N = raster.shape
    idx, dropped = window_index(onsets, half, T)
    if len(idx) == 0:
        return None, None, 0, dropped
    counts = raster.sum(axis=1)
    pm = np.median(counts[idx], axis=0) / N * 100
    fr, ce = np.nonzero(raster)
    sur = np.empty((n_surr, idx.shape[1]))
    for i in range(n_surr):
        c = rolled_counts(fr, ce, rng.integers(1, T + 1, N), T)
        sur[i] = np.median(c[idx], axis=0) / N * 100
    return pm, sur, len(idx), dropped


def pmth_dff(dff, onsets, half, rng, n_surr=100):
    """Session median PMTH of the summed DF/F divided by the number of cells, and surrogates."""
    T, N = dff.shape
    idx, dropped = window_index(onsets, half, T)
    if len(idx) == 0:
        return None, None, 0, dropped
    pm = np.median(dff.sum(axis=1)[idx], axis=0) / N
    u, inv = np.unique(idx.ravel(), return_inverse=True)
    sur = np.empty((n_surr, idx.shape[1]))
    cols = np.arange(N)
    for i in range(n_surr):
        sh = rng.integers(1, T + 1, N)
        acc = np.zeros(u.size, dtype=np.float64)
        for c0 in range(0, N, 128):
            cc = cols[c0:c0 + 128]
            acc += dff[(u[:, None] - sh[None, cc]) % T, cc[None, :]].sum(axis=1)
        sur[i] = np.median(acc[inv].reshape(idx.shape), axis=0) / N
    return pm, sur, len(idx), dropped


def to_grid(pm, fs, grid):
    """Resample a session PMTH (bins centred on onset at the session's rate) onto `grid` (s)."""
    half = (len(pm) - 1) // 2
    t = np.arange(-half, half + 1) / fs
    return np.interp(grid, t, pm)


def group_pmth(items, grid):
    """Group median PMTH and the group median of each surrogate, on the common grid.

    items: list of (pmth, surrogates, fs)."""
    P = np.array([to_grid(p, fs, grid) for p, _, fs in items])
    n = min(s.shape[0] for _, s, _ in items)
    S = np.array([[to_grid(s[i], fs, grid) for i in range(n)] for _, s, fs in items])
    return np.median(P, axis=0), np.median(S, axis=0)


def common_grid(fs_list, half_s=10.0):
    """Bins of 1/(lowest frame rate) s from -half_s to half_s, centred on onset."""
    dt = 1.0 / min(fs_list)
    k = int(np.floor(half_s / dt))
    return np.arange(-k, k + 1) * dt


# ---------- post-movement activity ----------

def post_movement_activity(raster, onsets, fs):
    """Per movement, two readings of the activity in the 2 s after onset over the 4 s window
    centred on onset, times 100: (a) distinct cells active; (b) transient onsets, with the
    onset frame in the after part. NaN where the window leaves the recording or holds no
    activity."""
    T = raster.shape[0]
    h = int(round(2 * fs))
    om = onset_matrix(raster)
    a = np.full(len(onsets), np.nan)
    b = np.full(len(onsets), np.nan)
    for i, o in enumerate(onsets):
        if o - h < 0 or o + h > T:
            continue
        before, after = raster[o - h:o], raster[o:o + h]
        tot = (before.any(axis=0) | after.any(axis=0)).sum()
        if tot:
            a[i] = after.any(axis=0).sum() / tot * 100
        nb, na = om[o - h:o].sum(), om[o:o + h].sum()
        if nb + na:
            b[i] = na / (nb + na) * 100
    return a, b


# ---------- immobility cells ----------

def immobility_cells(raster, mov_mask, rng, n_shift=100, pct=99):
    """Per cell, whether its count of transient onsets in immobility frames is above (and at
    or above) the 99th percentile of the counts after circularly shifting its onsets."""
    T, N = raster.shape
    om = onset_matrix(raster)
    imm = ~mov_mask
    above = np.zeros(N, bool)
    at_or_above = np.zeros(N, bool)
    for c in range(N):
        on = np.flatnonzero(om[:, c])
        if not len(on):
            continue
        obs = imm[on].sum()
        sh = rng.integers(0, T, n_shift)
        null = imm[(on[None, :] + sh[:, None]) % T].sum(axis=1)
        thr = np.percentile(null, pct)
        above[c] = obs > thr
        at_or_above[c] = obs >= thr
    return above, at_or_above


def movement_mask(ts, epochs, margin=0.0):
    """Boolean per frame: inside any epoch widened by margin (s)."""
    m = np.zeros(ts.size, bool)
    for a, b in epochs:
        m |= (ts >= a - margin) & (ts <= b + margin)
    return m


# ---------- fits ----------

def boltzmann(x, bottom, top, v50, slope):
    return bottom + (top - bottom) / (1 + np.exp((v50 - x) / slope))


def fit_sigmoid(x, y, fixed=False):
    """Least-squares Boltzmann sigmoid; fixed=True holds bottom 0 and top 100. Returns
    (v50, slope, bottom, top, r2) or NaNs when the fit fails."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    try:
        if fixed:
            f = lambda x, v50, slope: boltzmann(x, 0.0, 100.0, v50, slope)
            p, _ = optimize.curve_fit(f, x, y, p0=[9.0, 0.5], maxfev=20000)
            yh = f(x, *p)
            par = (p[0], p[1], 0.0, 100.0)
        else:
            p, _ = optimize.curve_fit(boltzmann, x, y, p0=[y.min(), y.max(), 9.0, 0.5],
                                      maxfev=20000)
            yh = boltzmann(x, *p)
            par = (p[2], p[3], p[0], p[1])
    except RuntimeError:
        return (np.nan,) * 5
    r2 = 1 - np.sum((y - yh) ** 2) / np.sum((y - y.mean()) ** 2)
    return (*par, r2)


def seed(paper_claim):
    """Seed of a claim's generator (protocol: zlib.crc32 of '<paper>/<claim>')."""
    return zlib.crc32(paper_claim.encode())


# ---------- cross-correlogram (somatic-inhibition code) ----------

def crosscorr_session(s, max_lag=11.0, margin=2.0):
    """E-I cross-correlogram of one session during non-movement periods, as
    src/correlations_exp.py compute_corrs does: E the mean over pyramidal cells, I over all
    other cells, each centred on its non-movement mean; periods longer than 2*w+1 frames;
    correlate(E[w:-w], I, 'valid') summed. Returns (lags in s, correlogram)."""
    fs = s["fs"]
    w = int(fs * max_lag) + 1
    pyr = s["types"] == "pyramidal"
    E = s["raster"][:, pyr].mean(axis=1).astype(float)
    I = s["raster"][:, ~pyr].mean(axis=1).astype(float)
    ep = np.concatenate([v for k, v in s["epochs"].items() if k not in NOT_MOVEMENT]) \
        if any(k not in NOT_MOVEMENT for k in s["epochs"]) else np.zeros((0, 2))
    mask = ~movement_mask(s["ts"], ep, margin)
    begs = np.flatnonzero(~mask[:-1] & mask[1:]) + 1
    ends = np.flatnonzero(mask[:-1] & ~mask[1:]) + 1
    if mask[0]:
        begs = np.insert(begs, 0, 0)
    if mask[-1]:
        ends = np.append(ends, mask.size)
    Ec, Ic = E - E[mask].mean(), I - I[mask].mean()
    cc = np.zeros(2 * w)
    for a, b in zip(begs, ends):
        if b - a < 2 * w + 1:
            continue
        cc += signal.correlate(Ec[a:b][w:-w], Ic[a:b], mode="valid")[:2 * w]
    n = cc.size
    lags = np.linspace(-(n // 2) / fs, (n // 2) / fs, n)
    return lags, cc
