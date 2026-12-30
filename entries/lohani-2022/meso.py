"""Loading and measures for the dual-color mesoscopic imaging of DANDI:001172.

Lohani, Moberly et al. (2022), Nature Neuroscience, doi:10.1038/s41593-022-01202-6.

Each NWB file is one session of one mouse: ACh3.0 and jRCaMP1b dF/F movies registered to the Allen
CCF, the same signals averaged over the 56 Allen parcels of the paper's code, wheel speed, FaceMap
motion components, pupil area, the LED and camera pulses, and tables of locomotion epochs, air puffs
or visual stimuli. Files are streamed from the archive; nothing is written to disk.

Where the parameters come from ("code" is github.com/cardin-higley-lab/Lohani_Moberly_et_al_2022 at
commit c337686fb3776112f1609ec1a19256d277c930fd):

- Sessions, timing, areas, anterior-posterior rank: the header of the claims file.
- Sustained states: getSustainedStates.m and changepoints.m of the code, with the parameters of
  SustainedStatesCorrelation.m (Methods, "State Transitions and Sustained States" and
  "Preprocessing of behavior data").
- Face onsets: extractFacePupilTStamps.m with the parameters of faceStateTransition.m.
- Locomotion onsets: the `is_transition` rows of WheelActivation, kept when they lie more than 10 s
  after the first and 5 s before the last dF/F frame (smrxExtractionPreProcessing.m, timestamps.wheelOn).
- Trials around onsets: TrialTimeArrangeDff.m (one frame per 0.1 s bin).
- Ridge penalty: marginal maximum likelihood as in ridgeMML (Karabatsos 2018), named in the Methods,
  "Regression with behavioral variables". Behaviour is interpolated linearly at the imaging frame
  times: a standard choice, as the Methods say only "zero-lagged analog behavioral variables".
- Cross-correlation: calcMaxCrossCorr.m. Permutation test: permuteEpochLabels.m and permutePval.m.
  FDR: fdr_bh.m with 'dep' (Benjamini-Yekutieli).
"""

from __future__ import annotations

import io
import zlib
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
import scipy.io
from dandi.dandiapi import DandiAPIClient
from scipy import stats
from scipy.optimize import minimize_scalar

DANDISET_ID = "001172"
DANDISET_VERSION = "draft"
CODE = ("https://raw.githubusercontent.com/cardin-higley-lab/Lohani_Moberly_et_al_2022/"
        "c337686fb3776112f1609ec1a19256d277c930fd/")
PARCELS_MAT = CODE + "Figure3ExtractStatesCorrelation/Functions/parcells_updated121519.mat"
MASK_MAT = (CODE + "PreProcessingCode/Functions/parcellation/AllenParcellationLan/"
            "allanParcellationTiffs/brainMask.mat")
FIG2_MAT = CODE + "Figure2Regression/Fig2RawData.mat"
RANK_MAT = CODE + "Figure3ExtractStatesCorrelation/Functions/ParcellRank.mat"

PAPER_KEY = "lohani-2022"
FS_WHEEL = 5000.0
FIRST_FRAME = 499                # dF/F frame 0 is raw frame 499 (claims file header; detrending in the code)
LATE_SESSION = ("grabAM07", "11262019-airpuffs")   # the claims file leaves it out (see the notebook)

# Methods, "Post-processing analysis": the 23 parcels from anterior to posterior.
AP_ORDER = ["MOs", "MOp", "SSp-m", "SSp-ul", "SSp-n", "SSp-ll", "SSp-un", "SSp-tr", "SSp-bfd", "SSs",
            "PTLp", "VISam", "AUD", "RSPagl", "RSPd", "VISal", "VISpm", "TEa", "VISli", "VISl", "VISp",
            "VISpor", "VISpl"]
RANK = np.arange(1, 24)
VISUAL = ["VISp", "VISpm", "VISam", "VISl", "VISli", "VISpl", "VISpor", "VISal"]
GROUPS = {"visual": VISUAL, "retrosplenial": ["RSPagl", "RSPd"], "auditory": ["TEa", "AUD"],
          "posterior parietal": ["PTLp"],
          "somatosensory": ["SSp-bfd", "SSs", "SSp-tr", "SSp-n", "SSp-un", "SSp-ul", "SSp-ll", "SSp-m"],
          "frontal-motor": ["MOp", "MOs"]}      # the code's Idx groups in SustainedStatesCorrelation.m
SIGNALS = ["ACh", "Calcium"]
STATES = ["low", "high", "loc"]


def seed(claim: str, extra: int = 0) -> int:
    """The protocol's seed for a claim."""
    return zlib.crc32(f"{PAPER_KEY}/{claim}".encode()) + extra


def canonical(label: str) -> str:
    """The lab's parcel labels in Allen spelling: 'L-VlSp' -> 'L-VISp', 'L-SSP-m' -> 'L-SSp-m', 'L-Tea' -> 'L-TEa'."""
    return label.replace("VlS", "VIS").replace("SSP", "SSp").replace("Tea", "TEa")


LEFT = ["L-" + a for a in AP_ORDER]
RIGHT = ["R-" + a for a in AP_ORDER]


# ---------------------------------------------------------------- loading

def assets() -> pd.DataFrame:
    """The NWB files of the version: path, mouse, session, kind, size, modification time, URL."""
    rows = []
    with DandiAPIClient() as client:
        for a in client.get_dandiset(DANDISET_ID, DANDISET_VERSION).get_assets():
            if a.path.endswith(".nwb"):
                name = a.path.split("/")[-1]
                session = name.split("_ses-")[1].split("_")[0]
                rows.append({"path": a.path, "mouse": name.split("_")[0].replace("sub-", ""), "session": session,
                             "kind": session.split("-", 1)[1], "GB": a.size / 1e9, "modified": str(a.modified)[:19],
                             "url": a.get_content_url(follow_redirects=1, strip_query=True)})
    return pd.DataFrame(rows).sort_values("path").reset_index(drop=True)


def draft_modified() -> str:
    with DandiAPIClient() as client:
        return str(client.get_dandiset(DANDISET_ID, DANDISET_VERSION).version.modified)


def open_nwb(url: str) -> h5py.File:
    return h5py.File(remfile.File(url), "r")


def _table(group) -> pd.DataFrame:
    out = {}
    for c in group.attrs["colnames"]:
        c = c.decode() if isinstance(c, bytes) else c
        if c != "HED" and group[c].ndim == 1:      # leaves out screen_coordinates, four values per row
            out[c] = group[c][()]
    return pd.DataFrame(out)


def _times(series, n):
    if "timestamps" in series:
        return series["timestamps"][()]
    start = series["starting_time"]
    return start[()] + np.arange(n) / start.attrs["rate"]


def load_session(row: dict) -> dict:
    """The behaviour, tables and parcel traces of one session. dF/F in percent, as in the code."""
    f = open_nwb(row["url"])
    beh, oph = f["processing/behavior"], f["processing/ophys"]
    s = {k: row[k] for k in ("mouse", "session", "kind", "url")}
    s["session_start"] = f["session_start_time"][()].decode()
    for led in ("Blue", "Green", "Violet"):
        s["pulses_" + led] = f[f"events/TTLSignal{led}LED/timestamp"][()]
    s["pulses_camera"] = f["events/TTLSignalPupilCamera/timestamp"][()]
    table = oph["ImageSegmentation/PlaneSegmentationAllenParcelsACh"]
    s["parcels"] = [canonical(x.decode()) for x in table["area"][()]]
    for sig in SIGNALS:
        r = oph[f"Fluorescence/DfOverFAllenParcels{sig}"]
        s[sig] = r["data"][()] * 100.0
        s["t_" + sig] = _times(r, len(s[sig]))
        s["t_movie_" + sig] = _times(oph["DfOverF" + sig], oph[f"DfOverF{sig}/data"].shape[0])
    s["raw_frames"] = {c: f[f"acquisition/OnePhotonSeries{c}/data"].shape[0] for c in ("ACh", "Calcium", "Control")}
    n = len(s["ACh"])
    s["t"] = s["pulses_Blue"][FIRST_FRAME:FIRST_FRAME + n]       # claims file: dF/F frame i at blue pulse i + 499
    svd = beh["MotionSVDSeriesFace"]
    s["face"] = svd["data"][:, :25]
    s["t_face_file"] = svd["timestamps"][()]
    s["pupil"] = beh["PupilTracking/pupil_area/data"][()].ravel()
    s["t_cam"] = s["pulses_camera"][:len(s["face"])]             # FaceMap frame i at camera pulse i
    s["wheel"] = beh["WheelSpeed/data"][()]
    s["locomotion"] = _table(f["intervals/WheelActivation"])
    s["puffs"] = _table(f["intervals/Airpuff"]) if "Airpuff" in f["intervals"] else None
    s["stimuli"] = _table(f["intervals/VisualStimulus"]) if "VisualStimulus" in f["intervals"] else None
    s["subject"] = {k: f["general/subject/" + k][()].decode() for k in ("subject_id", "species", "sex", "age")}
    pc1 = s["face"][:, 0].astype(float)                          # AdjustFacePCNormalizeVideoVars.m
    s["face_sign"] = -1 if stats.skew(pc1) < 0 else 1
    pc1 *= s["face_sign"]
    low = np.sort(pc1)[:int(np.ceil(len(pc1) * 0.1))]
    s["pc1"] = (pc1 - low.mean()) / low.std(ddof=1)
    w = np.arange(1, len(s["wheel"]) + 1) / FS_WHEEL
    s["speed_at_frames"] = np.interp(s["t"], w, s["wheel"])
    return s


def load_all(table: pd.DataFrame, workers: int = 8) -> list[dict]:
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(load_session, table.to_dict("records")))


def fetch_mat(url: str) -> dict:
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    return scipy.io.loadmat(io.BytesIO(r.content), squeeze_me=True, struct_as_record=False)


def code_parcels() -> tuple[list[str], np.ndarray, np.ndarray]:
    """Names, masks (56, 256, 256) in the code's orientation, and brainMask.mat."""
    p = fetch_mat(PARCELS_MAT)["parcells_new"]
    masks = np.moveaxis(np.asarray(p.indicators) > 0, 2, 0)
    return [canonical(str(n)) for n in p.names], masks, fetch_mat(MASK_MAT)["mask"] > 0


def dihedral(image: np.ndarray) -> dict[str, np.ndarray]:
    """The eight rotations and reflections of a square image."""
    out = {}
    for flip in (False, True):
        base = image.T if flip else image
        for k in range(4):
            out[("transpose + " if flip else "") + f"rot{90 * k}"] = np.rot90(base, k)
    return out


def stored_masks(f: h5py.File) -> np.ndarray:
    """The file's own parcel masks as (56, x, y); the movies are stored as (frame, x, y)."""
    t = f["processing/ophys/ImageSegmentation/PlaneSegmentationAllenParcelsACh"]
    px, end = t["pixel_mask"][()], t["pixel_mask_index"][()].astype(int)
    out = np.zeros((len(end), 256, 256), bool)
    for i, (a, b) in enumerate(zip(np.r_[0, end[:-1]], end)):
        out[i, px["x"][a:b], px["y"][a:b]] = True
    return out


def movie_check(args) -> dict:
    """For one session, from sampled blocks of the two dF/F movies: the pixels with a finite, non-zero dF/F,
    how the other pixels are filled, the parcel means over the given masks (in the movie's orientation), and
    the same frames of the stored parcel traces. In percent."""
    url, masks, fractions = args
    f = open_nwb(url)
    out = {"masks": stored_masks(f)}
    for sig in SIGNALS:
        d = f[f"processing/ophys/DfOverF{sig}/data"]
        stored = f[f"processing/ophys/Fluorescence/DfOverFAllenParcels{sig}/data"]
        size = d.chunks[0]
        blocks, rows = [], []
        for frac in fractions:
            a = int(frac * (d.shape[0] // size - 1)) * size
            blocks.append(d[a:a + size])
            rows.append(stored[a:a + size])
        x = np.concatenate(blocks).reshape(-1, 65536)
        active = np.any(np.isfinite(x) & (x != 0), 0)
        means = np.stack([x[:, k].mean(1) if (k := m.ravel() & active).any() else np.full(len(x), np.nan)
                          for m in masks], 1)
        out[sig] = {"active": active.reshape(256, 256), "nan": int(np.isnan(x).all(0).sum()),
                    "zero": int((x == 0).all(0).sum()), "means": means * 100, "stored": np.concatenate(rows) * 100}
    return out


def columns(session: dict, names: list[str]) -> list[int]:
    return [session["parcels"].index(n) for n in names]


# ---------------------------------------------------------------- behavioural states

def _sort2(on, off):
    return np.sort(on), np.sort(off)


def _cut_events(on, off, events, margin=10.0):
    """Split epochs at events +- margin and drop the pieces inside (getSustainedStates.m)."""
    if len(events) == 0 or len(on) == 0:
        return on, off
    pre, post = np.sort(events) - margin, np.sort(events) + margin
    on = np.sort(np.concatenate([on, pre, post]))
    off = np.sort(np.concatenate([off, pre, post]))
    inside = ((on[:, None] >= pre) & (off[:, None] <= post)).any(1)
    return on[~inside], off[~inside]


def _clip(on, off, t):
    keep = (on < t[-1]) & (off > t[0])
    on, off = on[keep].copy(), off[keep].copy()
    off[(on < t[-1]) & (off > t[-1])] = t[-1] - 1
    on[(on < t[0]) & (off > t[0])] = t[0] + 1
    return on, off


def quiescence(s: dict, puffs: np.ndarray, drop_last: bool):
    """Quiet periods before the minimum-duration rule. `drop_last` as in extractFacePupilTStamps.m."""
    wheel_on, wheel_off = s["locomotion"].start_time.values, s["locomotion"].stop_time.values
    t = s["t"]
    if drop_last:
        on, off = np.r_[0.0, wheel_off[:-1]], wheel_on
    else:
        on, off = np.r_[0.0, wheel_off], np.r_[wheel_on, t[-1]]
    on, off = _clip(on, off, t)
    fast = (np.flatnonzero(np.abs(s["wheel"]) > 0.03) + 1) / FS_WHEEL       # speedThres in the code, m/s
    new_on, new_off = list(on), list(off)
    for i in range(len(on)):
        a, b = np.searchsorted(fast, on[i], "right"), np.searchsorted(fast, off[i], "left")
        if b > a:
            new_off[i] = fast[a] - 0.1
            new_off.append(off[i])
            new_on.append(fast[b - 1] + 0.1)
    on, off = _sort2(np.array(new_on), np.array(new_off))
    return _cut_events(on, off, puffs)


def matlab_smooth(x: np.ndarray, span: int) -> np.ndarray:
    """MATLAB's smooth(): moving average, an even span reduced by one, shrinking at the ends."""
    span = span - 1 if span % 2 == 0 else span
    half = span // 2
    c = np.r_[0.0, np.cumsum(x, dtype=float)]
    i = np.arange(len(x))
    h = np.minimum(np.minimum(i, len(x) - 1 - i), half)
    return (c[i + h + 1] - c[i - h]) / (2 * h + 1)


def changepoints(x: np.ndarray, threshold: float, times: np.ndarray, rate: float = 10.0):
    """changepoints.m: 1 s smoothing, gaps under 0.2 s merged, states of 0.5 s or less removed."""
    above = matlab_smooth(x, int(rate)) > threshold
    above = np.r_[False, above]
    above[-1] = False
    d = np.diff(above.astype(int))
    on, off = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
    merge = np.flatnonzero((on[1:] - off[:-1]) < 0.2 * rate)
    on2, off2 = np.delete(on, merge + 1), np.delete(off, merge)
    keep = (off2 - on2) > round(0.5 * rate)
    return times[on2[keep]], times[off2[keep]]


def _face_states(s, sit_on, sit_off):
    inside = np.zeros(len(s["t_cam"]), bool)
    for a, b in zip(sit_on, sit_off):
        inside |= (s["t_cam"] > a) & (s["t_cam"] < b)
    quiet = s["pc1"][inside]
    high, low = np.quantile(quiet, 0.6, method="hazen"), np.quantile(quiet, 0.4, method="hazen")
    return changepoints(s["pc1"], high, s["t_cam"]), changepoints(-s["pc1"], -low, s["t_cam"])


def _within(on, off, outer_on, outer_off):
    if len(outer_on) == 0:
        return np.zeros(len(on), bool)
    return ((on[:, None] >= outer_on) & (off[:, None] <= outer_off)).any(1)


def puff_times(s: dict, which: str = "code") -> np.ndarray:
    """Air puffs removed with 10 s on each side. 'code': timing.airpuffstart, the puffs without locomotion
    (process_spike2_two_cams.m), which is the table's `without_locomotion`; 'all': every puff."""
    if s["puffs"] is None:
        return np.array([])
    p = s["puffs"]
    return p.start_time.values[p.without_locomotion.values.astype(bool)] if which == "code" else p.start_time.values


def sustained_states(s: dict, puffs: str = "code", drop_last: bool = False) -> dict:
    """getSustainedStates.m: sustained locomotion and sustained high and low face states. `drop_last` leaves out
    the quiet period after the last locomotion epoch, which the code's state script keeps and its transient
    script does not; Supplemental Table 1 is matched better without it."""
    ev, t = puff_times(s, puffs), s["t"]
    on, off = _clip(s["locomotion"].start_time.values, s["locomotion"].stop_time.values, t)
    on, off = _cut_events(on, off, ev)
    keep = (off - on) >= 5 + 3 + 3
    loc = (on[keep] + 3, off[keep] - 3)
    sit_on, sit_off = quiescence(s, ev, drop_last=drop_last)
    keep = (sit_off - sit_on) >= 5 + 10 + 10
    q_on, q_off = sit_on[keep] + 10, sit_off[keep] - 10
    (h_on, h_off), (l_on, l_off) = _face_states(s, sit_on, sit_off)
    out = {"loc": loc}
    for name, a, b in (("high", h_on, h_off), ("low", l_on, l_off)):
        k = ((b - a) >= 5) & _within(a, b, q_on, q_off)
        out[name] = (a[k], b[k])
    out["quiescence"] = (q_on, q_off)
    return out


def matched_epochs(states: dict):
    """SustainedStatesCorrelation.m: the same number of epochs per state in a session, longest first, each
    cut to the shortest of the three. Returns {state: [(on, off), ...]} or None."""
    n = min(len(states[k][0]) for k in STATES)
    if n == 0:
        return None
    picked, dur = {}, []
    for k in STATES:
        on, off = states[k]
        order = np.argsort(-(off - on), kind="stable")[:n]
        picked[k] = on[order]
        dur.append((off - on)[order])
    dur = np.min(dur, 0)
    return {k: list(zip(picked[k], picked[k] + dur)) for k in STATES}


def face_onsets(s: dict, puffs: str = "code") -> np.ndarray:
    """extractFacePupilTStamps.m: a high face state in sustained quiescence that follows, within 0.5 s, a
    low face state of at least 4 s."""
    ev = puff_times(s, puffs)
    sit_on, sit_off = quiescence(s, ev, drop_last=True)
    keep = (sit_off - sit_on) >= 25
    q_on, q_off = sit_on[keep] + 10, sit_off[keep] - 10
    (h_on, h_off), (l_on, l_off) = _face_states(s, sit_on, sit_off)
    k = _within(h_on, h_off, q_on, q_off)
    h_on = h_on[k]
    k = _within(l_on, l_off, q_on, q_off)
    l_on, l_off = l_on[k], l_off[k]
    out = []
    for on in h_on:
        near = np.flatnonzero((on - l_off >= 0) & (on - l_off <= 0.5))
        if len(near) == 1 and l_off[near[0]] - l_on[near[0]] >= 4:
            out.append(on)
    return np.array(out)


def locomotion_onsets(s: dict) -> np.ndarray:
    k = s["locomotion"].is_transition.values.astype(bool)
    on = s["locomotion"].start_time.values[k]
    return on[(on > s["t"][0] + 10) & (on < s["t"][-1] - 5)]


def wheel_changepoints(speed: np.ndarray, fs: float = FS_WHEEL):
    """wheel_changepoints.m applied to the stored speed: 2 s windows, moving SD threshold 0.005, epochs
    of 1 s or less, or with a mean speed at or below 0.02 m/s, removed."""
    v = speed.astype(np.float64)
    n, w = len(v), int(2 * fs)
    half = w // 2
    c1, c2 = np.r_[0.0, np.cumsum(v)], np.r_[0.0, np.cumsum(v * v)]
    i = np.arange(n)                              # conv2(..., 'same') with an even window: i - w/2 + 1 ... i + w/2
    a, b = np.maximum(i - half + 1, 0), np.minimum(i + half, n - 1) + 1
    dof = b - a
    total = c1[b] - c1[a]
    sd = np.sqrt(np.maximum((c2[b] - c2[a] - total ** 2 / dof) / (dof - 1), 0))
    mean = total / dof
    fwd, bwd = np.full(n, np.nan), np.full(n, np.nan)
    with np.errstate(divide="ignore", invalid="ignore"):
        fwd[w:n - w] = mean[w + half:n - half] / sd[half - 1:n - half - w - 1]
        bwd[w:n - w] = mean[half - 1:n - half - w - 1] / sd[w + half - 1:n - half - 1]
    sig = sd > 0.005
    sig[[0, -1]] = False
    d = np.diff(sig.astype(int))
    on, off = np.flatnonzero(d == 1), np.flatnonzero(d == -1) + 1
    refined = []
    for idx, z in ((on, fwd), (off, bwd)):
        new = []
        for k in idx:
            lo, hi = max(k - half, 0), min(k + half, n - 1)
            seg = z[lo:hi + 1]
            new.append(k - half + (int(np.nanargmax(seg)) if np.isfinite(seg).any() else 0))
        refined.append(np.array(new, int))
    on, off = refined
    k = (off - on) > half
    on, off = np.maximum(on[k], 0), np.maximum(off[k], 0)
    k = np.array([np.abs(v[x:y + 1]).mean() > 0.02 for x, y in zip(on, off)], bool)
    return (on[k] + 1) / fs, (off[k] + 1) / fs


# ---------------------------------------------------------------- measures

def trials(s: dict, signal: str, onsets: np.ndarray, before: float, after: float, cols) -> np.ndarray:
    """(trial, bin, parcel), bins of 0.1 s from -before to +after; the first frame in each bin, empty bins
    filled linearly (TrialTimeArrangeDff.m and fillmissing in the code)."""
    n = int(round((before + after) * 10))
    t, x = s["t"], s[signal][:, cols]
    out = np.full((len(onsets), n, len(cols)), np.nan)
    for i, on in enumerate(onsets):
        edges = np.round(on - before + np.arange(n + 1) / 10, 4)
        k = np.searchsorted(t, edges)
        ok = (k[:-1] < len(t)) & (k[:-1] < k[1:])
        if not ok.any():
            continue
        good = np.flatnonzero(ok)
        vals = x[k[:-1][ok]]
        for c in range(len(cols)):
            out[i, :, c] = np.interp(np.arange(n), good, vals[:, c])
    return out


def epoch_data(s: dict, signal: str, epochs, cols) -> list[np.ndarray]:
    return [s[signal][(s["t"] > a) & (s["t"] < b)][:, cols] for a, b in epochs]


def max_crosscorr(x: np.ndarray, y: np.ndarray, lags: int = 5) -> np.ndarray:
    """calcMaxCrossCorr.m: for each pair of columns, the cross-correlation (MATLAB crosscorr, normalised by
    the whole series) of largest absolute value over +-lags frames."""
    n = len(x)
    x, y = (x - x.mean(0)) / x.std(0), (y - y.mean(0)) / y.std(0)
    stack = []
    for k in range(-lags, lags + 1):
        stack.append((x[:n - k].T @ y[k:] if k >= 0 else x[-k:].T @ y[:n + k]) / n)
    stack = np.stack(stack)
    pick = np.abs(stack).argmax(0)
    return np.take_along_axis(stack, pick[None], 0)[0]


def fdr_by(p: np.ndarray, q: float = 0.01) -> tuple[np.ndarray, np.ndarray]:
    """fdr_bh.m, method 'dep': rejections and adjusted p-values."""
    m = len(p)
    order = np.argsort(p)
    c = (1.0 / np.arange(1, m + 1)).sum()
    adj = np.minimum.accumulate((p[order] * m * c / np.arange(1, m + 1))[::-1])[::-1]
    out = np.empty(m)
    out[order] = np.minimum(adj, 1)
    return out <= q, out


def permutation_test(first: list[np.ndarray], second: list[np.ndarray], rng, n_perm: int = 10000):
    """Stratified permutation of epoch labels within mice (permuteEpochLabels.m, permutePval.m).
    first, second: per mouse, (epoch, measure) arrays of Fisher z. Returns the difference and p-values."""
    observed = np.nanmean([a.mean(0) - b.mean(0) for a, b in zip(first, second)], 0)
    null = np.zeros((n_perm, len(observed)))
    for a, b in zip(first, second):
        both, n = np.concatenate([a, b]), len(a)
        order = np.argsort(rng.random((n_perm, 2 * n)), 1)
        sign = np.full((n_perm, 2 * n), -1.0 / n)
        np.put_along_axis(sign, order[:, :n], 1.0 / n, 1)
        null += sign @ both
    null /= len(first)
    p = (np.abs(null) >= np.abs(observed) - 1e-12).mean(0)
    return observed, np.where(p == 0, 1 / n_perm, p)


def rm_anova2(y: np.ndarray) -> dict:
    """Two-way repeated measures ANOVA (rm_anova2.m) of y[mouse, state, area]."""
    n, a, b = y.shape
    g = y.mean()
    ss_s = a * b * ((y.mean((1, 2)) - g) ** 2).sum()
    ss_a = n * b * ((y.mean((0, 2)) - g) ** 2).sum()
    ss_b = n * a * ((y.mean((0, 1)) - g) ** 2).sum()
    ss_as = b * ((y.mean(2) - g) ** 2).sum() - ss_s - ss_a
    ss_bs = a * ((y.mean(1) - g) ** 2).sum() - ss_s - ss_b
    df_a, df_b = a - 1, b - 1
    ms_as, ms_bs = ss_as / (df_a * (n - 1)), ss_bs / (df_b * (n - 1))
    fa, fb = ss_a / df_a / ms_as, ss_b / df_b / ms_bs
    out = {"F_state": fa, "df_state": (df_a, df_a * (n - 1)), "p_state": stats.f.sf(fa, df_a, df_a * (n - 1)),
           "F_area": fb, "df_area": (df_b, df_b * (n - 1)), "p_area": stats.f.sf(fb, df_b, df_b * (n - 1)),
           "ms_error_state": ms_as}

    def lsd(i, j):
        diff = y[:, i].mean() - y[:, j].mean()
        t = diff / np.sqrt(2 * ms_as / (n * b))
        return diff, 2 * stats.t.sf(abs(t), df_a * (n - 1))
    out["lsd"] = lsd
    return out


def state_means(epochs: dict, signal: str, how: str = "session") -> np.ndarray:
    """(mouse, state, parcel) from epochs[mouse] = [session dict of {state: [arrays]}]. 'session': mean per
    epoch, then over epochs in a session, then over sessions (the criterion); 'epoch': all epochs of a mouse
    pooled; 'frame': all frames of a session pooled, then sessions (SustainedStatesAmplitudes.m)."""
    out = []
    for sessions in epochs.values():
        row = []
        for k in STATES:
            data = [e[signal][k] for e in sessions]
            if how == "session":
                row.append(np.mean([np.mean([x.mean(0) for x in d], 0) for d in data], 0))
            elif how == "epoch":
                row.append(np.mean([x.mean(0) for d in data for x in d], 0))
            else:
                row.append(np.mean([np.concatenate(d).mean(0) for d in data], 0))
        out.append(row)
    return np.array(out)


# ---------------------------------------------------------------- ridge regression

def predictors(s: dict) -> np.ndarray:
    """(frame, 27): FaceMap PC 1 to 25, pupil area, wheel speed at the imaging frame times."""
    cols = [np.interp(s["t"], s["t_cam"], s["face"][:, i]) for i in range(25)]
    cols += [np.interp(s["t"], s["t_cam"], s["pupil"]), s["speed_at_frames"]]
    return np.stack(cols, 1).astype(float)


FACE_ALL, FACE_PC1, PUPIL, WHEEL = list(range(25)), [0], [25], [26]


def ridge_cv_r2(x: np.ndarray, y: np.ndarray, folds: int = 10, pooled: bool = False) -> np.ndarray:
    """Cross-validated R2 per column of y: ten contiguous blocks, 1 - SSE/SST in each test block, averaged
    over blocks (Methods). The penalty is chosen per column on the training data by marginal likelihood.
    `pooled` gives one R2 over all test blocks together, a variant shown in the notebook."""
    edges = np.linspace(0, len(x), folds + 1).astype(int)
    r2, sse = np.zeros((folds, y.shape[1])), np.zeros(y.shape[1])
    for f in range(folds):
        test = np.zeros(len(x), bool)
        test[edges[f]:edges[f + 1]] = True
        xt, yt = x[~test], y[~test]
        mu, sd, my = xt.mean(0), xt.std(0, ddof=1), yt.mean(0)
        z, yc = (xt - mu) / sd, yt - my
        d2, v = np.linalg.eigh(z.T @ z)
        d2 = np.maximum(d2, 0)
        a = v.T @ (z.T @ yc)
        yy, n, p = (yc ** 2).sum(0), len(z), len(d2)
        zt = ((x[test] - mu) / sd) @ v
        for c in range(y.shape[1]):
            a2 = a[:, c] ** 2

            def nll(log_l):
                lam = np.exp(log_l)
                return -(p * log_l - np.log(d2 + lam).sum() - n * np.log(yy[c] - (a2 / (d2 + lam)).sum()))
            grid = np.linspace(-5, 20, 51)
            g = grid[int(np.argmin([nll(q) for q in grid]))]
            lam = np.exp(minimize_scalar(nll, bounds=(g - 0.5, g + 0.5), method="bounded").x)
            pred = zt @ (a[:, c] / (d2 + lam)) + my[c]
            obs = y[test, c]
            err = ((obs - pred) ** 2).sum()
            sse[c] += err
            r2[f, c] = 1 - err / ((obs - obs.mean()) ** 2).sum()
    return 1 - sse / ((y - y.mean(0)) ** 2).sum(0) if pooled else r2.mean(0)


def regression(args) -> dict:
    """The models of Figure 2 for one session, for the 23 left parcels in anterior-posterior order.
    `seeds` gives one generator per seed for the time shuffles."""
    x, y, seeds = args
    out = {"full": ridge_cv_r2(x, y), "face": ridge_cv_r2(x[:, FACE_PC1], y), "pupil": ridge_cv_r2(x[:, PUPIL], y),
           "wheel": ridge_cv_r2(x[:, WHEEL], y)}
    for name, cols in (("face", FACE_PC1), ("pupil", PUPIL), ("wheel", WHEEL)):
        out[name + " pooled"] = ridge_cv_r2(x[:, cols], y, pooled=True)
    for sd in seeds:
        rng = np.random.default_rng(sd)
        for name, cols in (("no_face", FACE_PC1), ("no_pupil", PUPIL), ("no_wheel", WHEEL)):
            z = x.copy()
            z[:, cols] = z[rng.permutation(len(z))][:, cols]
            out[(name, sd)] = ridge_cv_r2(z, y)
    return out


# ---------------------------------------------------------------- analyses of the notebook

def without_late_session(sessions: list[dict]) -> list[dict]:
    return [s for s in sessions if (s["mouse"], s["session"]) != LATE_SESSION]


def onset_peaks(sessions: list[dict], signal: str, onset: str, puffs: str = "code") -> tuple[np.ndarray, np.ndarray, list]:
    """Per mouse, the trial-averaged response of the 23 left parcels and its peak in 0 to 1 s (claims file:
    baseline -4 to -2 s for face onsets, -5 to -3 s for locomotion onsets). Returns peaks (mouse, parcel),
    traces (mouse, bin, parcel) from -4 to +4 s, and trial counts."""
    before = 4 if onset == "face" else 5
    peaks, traces, counts = [], [], []
    for mouse in sorted({s["mouse"] for s in sessions}):
        x = []
        for s in sessions:
            if s["mouse"] == mouse:
                on = face_onsets(s, puffs) if onset == "face" else locomotion_onsets(s)
                x.append(trials(s, signal, on, before, 5, columns(s, LEFT)))
        x = np.concatenate(x)
        x = (x - x[:, :20].mean(1, keepdims=True)).mean(0)
        peaks.append(x[before * 10:before * 10 + 10].max(0))
        traces.append(x[(before - 4) * 10:(before + 4) * 10])
        counts.append(sum(len(face_onsets(s, puffs) if onset == "face" else locomotion_onsets(s))
                          for s in sessions if s["mouse"] == mouse))
    return np.array(peaks), np.array(traces), counts


def collect_epochs(sessions: list[dict], puffs: str = "code", drop_last: bool = False) -> dict:
    """{mouse: [one dict per session with matched epochs: {signal: {state: [frames x 46 parcels]}}]}."""
    out = {}
    for s in sessions:
        e = matched_epochs(sustained_states(s, puffs, drop_last))
        if e:
            out.setdefault(s["mouse"], []).append(
                {g: {k: epoch_data(s, g, e[k], columns(s, LEFT + RIGHT)) for k in STATES} for g in SIGNALS})
    return out


PAIRS = np.triu_indices(23, 1)


def fisher_z(epochs: dict, which: str) -> dict:
    """{state: per mouse (epoch, measure)} Fisher z of the peak cross-correlation, for the 253 pairs of left
    parcels of a signal, or for 'between', ACh with calcium in each of the 23 left parcels."""
    out = {}
    for k in STATES:
        out[k] = []
        for sessions in epochs.values():
            rows = []
            for e in sessions:
                for a, c in zip(e["ACh"][k], e["Calcium"][k]):
                    a, c = a[:, :23].astype(float), c[:, :23].astype(float)
                    if which == "between":
                        rows.append(np.diag(max_crosscorr(a, c)))
                    else:
                        x = a if which == "ACh" else c
                        rows.append(max_crosscorr(x, x)[PAIRS])
            out[k].append(np.arctanh(np.array(rows)))
    return out
