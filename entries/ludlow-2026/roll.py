"""Loading and measures for the free-flight kinematics of dandiset 001851.

Ludlow, Dhawan, Whitehead, Teoh, Ehrhardt, Cowan, Dickerson & Cohen (2026), "A multi-muscular,
redundant strategy for free-flight roll stability", eLife, doi:10.7554/elife.112125.

Each NWB file holds one movie (one fly, one flight bout): body pitch, roll and yaw (degrees, lab
frame) and, per wing, stroke, deviation and wing pitch angles (degrees), all sampled at 8000
frames/s from t = -10 ms to t = 40 ms, with t = 0 at LED onset. The genotype is in
`general/subject/genotype`. Nothing marks a magnetic (roll) perturbation; `movie_table` tells the
roll perturbation movies from the free-flight ones by the body roll they show (see
`ROLL_PTP_THRESHOLD`). Files are streamed from the archive at the pinned version; nothing is
written to disk. The MP4 videos beside the files are not read, only their headers (`mp4_header`).

Where the parameters come from (claims file `claims/ludlow-2026.yaml`, "the criterion"; the paper,
`paper/10.7554-elife.112125.txt`, "Methods"; the code the paper links,
https://github.com/itaicohengroup/Fly-Hull-Reconstruction at commit a201b11, "the code"):

- Wing smoothing: Savitzky-Golay, order 7 and 21 frames for stroke, order 5 and 11 frames for
  deviation and wing pitch (Methods, Flight data selection and kinematic extraction). The body
  angles in the files are already smooth (the notebook shows it), so they are used as they are;
  the 100 Hz low-pass of the Methods is applied only before differentiating the roll angle for
  the controller fit (a 2nd-order Butterworth, zero phase: a standard choice).
- Wingbeats run from back flip to back flip, the back flip being the frame where wing pitch
  crosses 90 degrees at the rearmost stroke position (Methods, same section). Here the rearmost
  position is a local maximum of |stroke| (prominence 20 degrees, at least 2 ms apart: standard
  choices that only find the peaks), and the flip is the 90-degree crossing of wing pitch nearest
  to it within 1 ms (the peak itself when there is none).
- Stroke amplitude per wingbeat, reading O1 of the claims file: (a) maximum minus minimum of
  |stroke|; (b) the code's, the stroke-angle difference between successive flips (back, front,
  back), averaged over the two half strokes. Peak wing pitch and wing pitch amplitude, O2: the
  maximum, and maximum minus minimum, of wing pitch within the wingbeat.
- Roll perturbation analysis (Methods, Mechanical perturbation experiments, paragraph 4):
  pre-perturbation wingbeat the last ending before LED onset; peak corrective wingbeat the one
  within t = 22 to 50 ms with the minimum upper-wing stroke amplitude. The files end at 40 ms, so
  the window is 22 to 40 ms. Upper wing: the wing uppermost just after the perturbation
  (Results, paragraph 2), taken from the sign of the roll change (`upper_wing`).
- Free-flight analysis (Methods, Free-flight optogenetic experiments, paragraph 4): pre-stim the
  four wingbeats before LED onset, not the one during onset; stim the fourth to seventh wingbeats
  after onset. The files start at -10 ms, so pre-stim holds the complete wingbeats there are
  (one or two); see `free_flight_changes`.
- Controller fit, the code's (controller fitting/getControllerKinData.m, fitController_dt.m,
  fitControllerGains.m, setControllerFitParams.m): half-stroke amplitudes per wing between
  successive flips, right minus left at aligned times, smoothed over 3 points; delay grid
  linspace(2, 13, 100) ms; gains by least squares at each delay (the model is linear in the
  gains, so this is the minimum Levenberg-Marquardt reaches); the chosen delay is the local
  minimum of the residual norm nearest 4.6 ms, the global minimum when there is none; fit window
  from 10 ms before the magnetic pulse (t = 5 ms) to 50 ms, here to 40 ms where the files end.
- Quasi-steady model (aerodynamics/defineQuasiSteadyParams.m, quasiSteadyForceAll.m,
  calcQuasiSteadyTerms.m, calcWingTipVelocity.m, calcWingRotVel.m, getWingVecsFromAng.m,
  quasiSteadyTorque.m, getForceCoeffs.m): constants as the code sets them; wing area the Methods'
  ellipse (pi R c / 4), the code's area a variant; no added mass (Methods); no body motion (the
  files hold no centre-of-mass track). The wingbeat is resampled to 50 points (Methods, interp1);
  derivatives by central differences on that grid over the wingbeat's duration (the code's spline
  derivative is not in the repository: a standard choice; one time base serves every profile of
  an analysis, so it scales all torques of a heatmap alike).
"""

from __future__ import annotations

import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
from scipy.interpolate import CubicSpline
from scipy.signal import butter, filtfilt, find_peaks, savgol_filter

DANDISET_ID = "001851"
DANDISET_VERSION = "0.260521.0237"
API = "https://api.dandiarchive.org/api"

FS = 8000.0
SERIES = {
    "pitch_b": "BodyOrientation/SpatialSeriesBodyPitch",
    "roll_b": "BodyOrientation/SpatialSeriesBodyRoll",
    "yaw_b": "BodyOrientation/SpatialSeriesBodyYaw",
    "stroke_L": "WingAngles/SpatialSeriesLeftWingStroke",
    "dev_L": "WingAngles/SpatialSeriesLeftWingDeviation",
    "wpitch_L": "WingAngles/SpatialSeriesLeftWingPitch",
    "stroke_R": "WingAngles/SpatialSeriesRightWingStroke",
    "dev_R": "WingAngles/SpatialSeriesRightWingDeviation",
    "wpitch_R": "WingAngles/SpatialSeriesRightWingPitch",
}
META = {
    "genotype": "general/subject/genotype",
    "session_id": "general/session_id",
    "session_description": "session_description",
    "excitation_lambda": "general/optogenetics/OptogeneticStimulusSite/excitation_lambda",
    "subject_id": "general/subject/subject_id",
    "strain": "general/subject/strain",
    "stim_location": "general/optogenetics/OptogeneticStimulusSite/location",
}
# Genotype as filed -> group. SS010162 is how the files spell the control line SS01062 crossed
# to UAS-CsChrimson (session descriptions and subject ids; the paper has no SS010162).
GROUPS = {
    "SS01062/UAS-GtACR1": ("control", "GtACR1"),
    "SS010162/UAS-CsChrimson": ("control", "CsChrimson"),
    "SS41039/UAS-GtACR1": ("i1", "GtACR1"),
    "SS41039/UAS-CsChrimson": ("i1", "CsChrimson"),
    "SS37246/UAS-GtACR1": ("i2", "GtACR1"),
    "SS37246/UAS-CsChrimson": ("i2", "CsChrimson"),
    "SS98650/UAS-GtACR1": ("b3", "GtACR1"),
    "SS98650/UAS-CsChrimson": ("b3", "CsChrimson"),
}
# An experiment (date and Expr number of the video) is a roll perturbation experiment when the
# median peak-to-peak body roll from 15 to 30 ms over its movies exceeds this (degrees). Free
# flight experiments have medians of 4 to 9 degrees, perturbation experiments 12 to 68 (the
# notebook prints them). A standard choice that separates the two.
ROLL_PTP_THRESHOLD = 10.0

# One experiment of a single movie, filed under both SS37246 and SS98650, falls below the
# threshold (7 degrees). It is counted as a perturbation movie: its experiment number lies among
# the 2025 perturbation experiments (Expr_212 to Expr_216), and the free-flight counts of both
# genotypes then equal the paper's (34 and 139, Figure 2 and its supplement). An assumption.
PERTURBATION_EXTRA = {"08042025/Expr_213"}

PULSE = (0.015, 0.022)      # magnetic pulse, Methods, Mechanical perturbation experiments
CORR_WINDOW = (0.022, 0.050)  # correction period, same section, paragraph 4
T_END = 0.040               # last sample of the files


# ---------------------------------------------------------------- loading

def _get(url):
    with urllib.request.urlopen(url) as r:
        return json.load(r)


def asset_list() -> list[dict]:
    """Every NWB asset at the pinned version: path, asset id, size."""
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000"
    out = []
    while url:
        page = _get(url)
        out += page["results"]
        url = page["next"]
    return sorted([a for a in out if a["path"].endswith(".nwb")], key=lambda a: a["path"])


def _s3_url(asset_id: str) -> str:
    """The S3 address of an asset's blob, from its metadata at the pinned version."""
    meta = _get(f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/{asset_id}/")
    return next(u for u in meta["contentUrl"] if "s3.amazonaws.com" in u)


def _text(v):
    if isinstance(v, bytes):
        return v.decode()
    if isinstance(v, np.ndarray):
        return [x.decode() if isinstance(x, bytes) else x for x in v]
    return v


def load_movie(asset: dict) -> dict:
    """Stream one file and return its metadata, time base and the nine angle series."""
    err = None
    for _ in range(4):
        try:
            with h5py.File(remfile.File(_s3_url(asset["asset_id"])), "r") as f:
                rec = {"path": asset["path"], "asset_id": asset["asset_id"]}
                for k, p in META.items():
                    rec[k] = _text(f[p][()])
                rec["videos"] = [k for k in f["acquisition"].keys() if k.startswith("Video")]
                rec["t"] = f[f"acquisition/{SERIES['pitch_b']}/timestamps"][:]
                rec["same_clock"] = all(
                    np.array_equal(f[f"acquisition/{p}/timestamps"][:], rec["t"])
                    for p in SERIES.values())
                for k, p in SERIES.items():
                    rec[k] = f[f"acquisition/{p}/data"][:]
                rec["units"] = sorted({_text(f[f"acquisition/{p}/data"].attrs["unit"])
                                       for p in SERIES.values()})
                rec["descriptions"] = {k: _text(f[f"acquisition/{p}"].attrs["description"])
                                       for k, p in SERIES.items()}
                if rec["videos"]:
                    v = f[f"acquisition/{rec['videos'][0]}"]
                    rec["video_rate"] = float(v["starting_time"].attrs["rate"])
                    rec["video_start"] = float(v["starting_time"][()])
                    rec["video_file"] = _text(v["external_file"][0])
                o = f["acquisition/OptogeneticSeries"]
                rec["opto"] = o["data"][:]
                rec["opto_unit"] = _text(o["data"].attrs["unit"])
                rec["opto_rate"] = float(o["starting_time"].attrs["rate"])
                return rec
        except Exception as e:  # network hiccups: retry
            err = e
    raise RuntimeError(f"{asset['path']}: {err!r}")


def video_assets() -> list[dict]:
    """Every MP4 asset at the pinned version."""
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000&glob=*.mp4"
    out = []
    while url:
        page = _get(url)
        out += page["results"]
        url = page["next"]
    return sorted(out, key=lambda a: a["path"])


def _range(url, a, b):
    req = urllib.request.Request(url, headers={"Range": f"bytes={a}-{b}"})
    with urllib.request.urlopen(req) as r:
        return r.read()


def mp4_header(asset: dict) -> dict:
    """Frame count, frame size and playback rate of one MP4, read from its moov box by range
    requests (the file itself is not downloaded)."""
    import struct
    for _ in range(4):
        try:
            url = _s3_url(asset["asset_id"])
            pos, size = 0, asset["size"]
            while pos < size:
                h = _range(url, pos, pos + 15)
                n, typ = struct.unpack(">I4s", h[:8])
                if n == 1:
                    n = struct.unpack(">Q", h[8:16])[0]
                if typ == b"moov":
                    b = _range(url, pos, pos + n - 1)
                    k = b.find(b"stsz")
                    frames = struct.unpack(">I", b[k + 12:k + 16])[0]
                    k = b.find(b"tkhd")
                    w, hh = struct.unpack(">II", b[k + 80:k + 88])
                    k = b.find(b"mdhd")
                    ts, dur = struct.unpack(">II", b[k + 16:k + 24]) if b[k + 4] == 0 else struct.unpack(">IQ", b[k + 24:k + 36])
                    return {"path": asset["path"], "frames": frames, "width": w >> 16, "height": hh >> 16,
                            "playback_fps": frames / (dur / ts)}
                pos += n
            return {"path": asset["path"], "frames": np.nan}
        except Exception:
            continue
    return {"path": asset["path"], "frames": np.nan}


def load_all(assets: list[dict], workers: int = 16) -> list[dict]:
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(load_movie, assets))


def movie_table(movies: list[dict]) -> pd.DataFrame:
    """One row per file: group, effector, experiment, length, roll excursion, duplicates."""
    rows = []
    for i, m in enumerate(movies):
        group, effector = GROUPS[m["genotype"]]
        sid = m["session_id"]
        expr = m["videos"][0].split("_movie")[0].replace("Video ", "") if m["videos"] else ""
        t = m["t"]
        w = (t >= 0.015) & (t <= 0.030)
        rows.append(dict(
            idx=i, path=m["path"], genotype=m["genotype"], group=group, effector=effector,
            date=sid.split("_")[0], expr=expr, n=len(t), t0=t[0], t1=t[-1],
            full=bool(len(t) == 401 and abs(t[0] + 0.010) < 1e-9 and abs(t[-1] - T_END) < 1e-9),
            roll_ptp=float(np.ptp(m["roll_b"][w])) if w.sum() > 5 else np.nan,
            key=_trace_key(m)))
    df = pd.DataFrame(rows)
    df["experiment"] = df.date + "/" + df.expr
    med = df.groupby(["genotype", "experiment"]).roll_ptp.transform("median")
    df["experiment_roll_ptp"] = med
    # Roll perturbations were made with GtACR1 flies only (Methods, Mechanical perturbation
    # experiments, paragraph 3); CsChrimson experiments are free flight.
    df["perturbation"] = (df.effector == "GtACR1") & ((med > ROLL_PTP_THRESHOLD)
                                                      | df.experiment.isin(PERTURBATION_EXTRA))
    df["n_copies"] = df.groupby("key").idx.transform("size")
    return df


def _trace_key(m) -> bytes:
    return np.round(np.concatenate([m["roll_b"][:40], m["stroke_L"][:40]]), 6).tobytes()


# ---------------------------------------------------------------- wing kinematics

def smooth_wings(m: dict) -> dict:
    """Savitzky-Golay smoothing of the wing angles (Methods)."""
    out = {}
    for s in "LR":
        n = len(m[f"stroke_{s}"])
        w1 = min(21, n // 2 * 2 - 1)
        w2 = min(11, n // 2 * 2 - 1)
        out[f"stroke_{s}"] = savgol_filter(m[f"stroke_{s}"], w1, 7) if w1 > 7 else m[f"stroke_{s}"]
        out[f"dev_{s}"] = savgol_filter(m[f"dev_{s}"], w2, 5) if w2 > 5 else m[f"dev_{s}"]
        out[f"wpitch_{s}"] = savgol_filter(m[f"wpitch_{s}"], w2, 5) if w2 > 5 else m[f"wpitch_{s}"]
    return out


def flips(t, stroke, wpitch):
    """Back flip times (rearmost stroke, pitch crossing 90) and front flip times."""
    a = np.abs(stroke)
    back_pk, _ = find_peaks(a, prominence=20, distance=int(0.002 * FS))
    front_pk, _ = find_peaks(-a, prominence=20, distance=int(0.002 * FS))
    cross = np.nonzero(np.diff(np.sign(wpitch - 90.0)) != 0)[0]
    tc = t[cross] + (90.0 - wpitch[cross]) / (wpitch[cross + 1] - wpitch[cross]) * (t[cross + 1] - t[cross])
    back = []
    for k in back_pk:
        if len(tc):
            j = np.argmin(np.abs(tc - t[k]))
            back.append(tc[j] if abs(tc[j] - t[k]) <= 0.001 else t[k])
        else:
            back.append(t[k])
    return np.array(back), t[front_pk]


def wingbeats(t, stroke, wpitch, dev):
    """Per wing, one row per complete wingbeat (back flip to back flip) with its measures."""
    back, front = flips(t, stroke, wpitch)
    cs = CubicSpline(t, stroke)
    rows = []
    for a, b in zip(back[:-1], back[1:]):
        if b - a < 0.0025 or b - a > 0.007:   # not one wingbeat (frequency 140 to 400 Hz)
            continue
        sel = (t >= a) & (t <= b)
        ab = np.abs(stroke[sel])
        fr = front[(front > a) & (front < b)]
        if len(fr) == 1:
            amp_b = 0.5 * (abs(cs(a) - cs(fr[0])) + abs(cs(fr[0]) - cs(b)))
        else:
            amp_b = np.nan
        rows.append(dict(start=a, end=b, amp_a=ab.max() - ab.min(), amp_b=float(amp_b),
                         pitch_peak=wpitch[sel].max(), pitch_min=wpitch[sel].min(),
                         pitch_amp=wpitch[sel].max() - wpitch[sel].min(),
                         dev_mean=dev[sel].mean()))
    return pd.DataFrame(rows, columns=["start", "end", "amp_a", "amp_b", "pitch_peak", "pitch_min",
                                       "pitch_amp", "dev_mean"])


def movie_wingbeats(m: dict) -> dict:
    sm = smooth_wings(m)
    return {s: wingbeats(m["t"], sm[f"stroke_{s}"], sm[f"wpitch_{s}"], sm[f"dev_{s}"]) for s in "LR"}


# ---------------------------------------------------------------- roll perturbations

def roll_change(m: dict) -> float:
    """Roll after the pulse (22 to 26 ms) minus roll before it (12 to 15 ms), degrees."""
    t, r = m["t"], m["roll_b"]
    return float(r[(t >= 0.022) & (t <= 0.026)].mean() - r[(t >= 0.012) & (t <= 0.015)].mean())


def upper_wing(m: dict) -> str:
    """The wing uppermost after the perturbation.

    The files do not document the sign of the roll angle. The notebook (cell `roll-sign`) finds
    it from the data: the quasi-steady roll torque of the labelled wings, in the code's geometry
    (body +y the left side), falls as the measured roll acceleration rises, so a rising roll
    angle in the files lowers the left side. A positive roll change therefore puts the right wing
    up. This is the opposite of the code's convention (util/eulerRotationMatrix.m).
    """
    return "R" if roll_change(m) > 0 else "L"


def roll_correction(m: dict, measure: str = "amp_a") -> dict | None:
    """Pre-perturbation and peak corrective wingbeats, per wing role (upper, lower)."""
    wb = movie_wingbeats(m)
    up = upper_wing(m)
    lo = "R" if up == "L" else "L"
    out = {"upper": up, "roll_change": roll_change(m)}
    pre_u = wb[up][wb[up].end <= 0.0]
    pre_l = wb[lo][wb[lo].end <= 0.0]
    cor_u = wb[up][(wb[up].start >= CORR_WINDOW[0]) & (wb[up].end <= min(CORR_WINDOW[1], T_END))]
    if len(pre_u) == 0 or len(pre_l) == 0 or len(cor_u) == 0 or cor_u[measure].isna().all():
        return None
    pk = cor_u.loc[cor_u[measure].idxmin()]
    # the lower wing's wingbeat is the one overlapping most with the upper wing's
    ov = np.minimum(wb[lo].end, pk.end) - np.maximum(wb[lo].start, pk.start)
    if len(ov) == 0 or ov.max() <= 0:
        return None
    pk_l = wb[lo].loc[ov.idxmax()]
    out.update(pre_upper=pre_u.iloc[-1], pre_lower=pre_l.iloc[-1], cor_upper=pk, cor_lower=pk_l)
    return out


# ---------------------------------------------------------------- free flight

def free_flight_changes(m: dict, n_pre: int = 4) -> dict | None:
    """Per wing, stim (4th to 7th wingbeats after onset) minus pre-stim (up to n_pre before onset).

    Body angles: (a) the change from LED onset to t = 40 ms, the last sample of a full file (NaN
    for the files that end earlier), (b) the mean over the
    stim period (start of the 4th to end of the 7th wingbeat after onset, left wing) minus the
    mean over the pre-stim period (start of the first pre-stim wingbeat to onset).
    """
    wb = movie_wingbeats(m)
    out = {}
    for s in "LR":
        w = wb[s]
        pre = w[w.end <= 0.0].tail(n_pre)
        stim = w[w.start >= 0.0].iloc[3:7]
        if len(pre) == 0 or len(stim) < 4:
            return None
        for k in ["amp_a", "amp_b", "pitch_peak", "pitch_min", "pitch_amp"]:
            out[f"{k}_{s}"] = stim[k].mean() - pre[k].mean()
        out[f"n_pre_{s}"] = len(pre)
        out[f"pre_start_{s}"] = pre.start.min()
        out[f"stim_start_{s}"], out[f"stim_end_{s}"] = stim.start.min(), stim.end.max()
    t = m["t"]
    pre_w = (t >= out["pre_start_L"]) & (t < 0)
    st = (t >= out["stim_start_L"]) & (t <= out["stim_end_L"])
    i0 = int(np.argmin(np.abs(t)))
    i1 = int(np.argmin(np.abs(t - T_END)))
    for b in ["pitch_b", "roll_b", "yaw_b"]:
        x = np.unwrap(np.deg2rad(m[b])) * 180 / np.pi if b in ("roll_b", "yaw_b") else m[b]
        out[f"{b}_end"] = x[i1] - x[i0] if t[-1] >= T_END - 1e-6 else np.nan
        out[f"{b}_period"] = x[st].mean() - x[pre_w].mean()
    return out


# ---------------------------------------------------------------- controller fit

def _lowpass(x, fc=100.0):
    b, a = butter(2, fc / (FS / 2))
    return filtfilt(b, a, x)


def half_stroke_amplitudes(t, stroke, wpitch):
    back, front = flips(t, stroke, wpitch)
    ft = np.sort(np.concatenate([back, front]))
    cs = CubicSpline(t, stroke)
    v = cs(ft)
    return ft[:-1] + np.diff(ft) / 2, np.abs(np.diff(v))


def controller_fit(m: dict, subtract_initial: bool = True, window=(0.005, 0.050)) -> dict:
    """PI roll controller fit, delta Phi_LR(t) = K_i (rho(t-dT) [- rho_0]) + K_p rho'(t-dT)."""
    sm = smooth_wings(m)
    t = m["t"]
    tR, aR = half_stroke_amplitudes(t, sm["stroke_R"], sm["wpitch_R"])
    tL, aL = half_stroke_amplitudes(t, sm["stroke_L"], sm["wpitch_L"])
    # align right and left half strokes (nearest within 1 ms), as alignFlipTimes does
    pairs = []
    for i, x in enumerate(tR):
        j = np.argmin(np.abs(tL - x)) if len(tL) else None
        if j is not None and abs(tL[j] - x) < 0.001:
            pairs.append((0.5 * (x + tL[j]), aR[i] - aL[j]))
    if len(pairs) < 5:
        return {"ok": False, "at_lower_bound": False}
    tt, dphi = map(np.array, zip(*pairs))
    sel = (tt >= window[0]) & (tt <= min(window[1], T_END))
    tt, dphi = tt[sel], dphi[sel]
    if len(tt) < 4:
        return {"ok": False, "at_lower_bound": False}
    dphi = pd.Series(dphi).rolling(3, center=True, min_periods=1).mean().to_numpy()
    # The files' roll angle has the opposite sign to the code's (see upper_wing), so it is
    # negated here, which makes the gains positive for a stable system as the Methods say.
    rho = -_lowpass(m["roll_b"])
    cr = CubicSpline(t, rho)
    rho0 = float(cr(PULSE[0])) if subtract_initial else 0.0
    grid = np.linspace(0.002, 0.013, 100)
    res = np.full(len(grid), np.nan)
    gains = np.full((len(grid), 2), np.nan)
    for k, dT in enumerate(grid):
        X = np.column_stack([cr(tt - dT) - rho0, cr(tt - dT, 1)])
        g, *_ = np.linalg.lstsq(X, dphi, rcond=None)
        gains[k] = g
        res[k] = np.sum((X @ g - dphi) ** 2)
    mins, _ = find_peaks(-res)
    if len(mins) == 0:
        best = int(np.argmin(res))
    else:
        best = int(mins[np.argmin(np.abs(grid[mins] - 0.0046))])
    return {"ok": True, "K_i": gains[best, 0], "K_p": gains[best, 1], "dT": grid[best],
            "at_lower_bound": best == 0, "n_points": len(tt)}


# ---------------------------------------------------------------- quasi-steady model

def qs_params(area: str = "ellipse") -> dict:
    span = 0.002125
    chord = 0.0007
    r22 = 0.313
    r2 = np.sqrt(r22)
    r1 = (r2 / 0.929) ** (1 / 0.732)
    p = r1 * ((r1 * (1 - r1)) / (r22 - r1 ** 2) - 1)
    q = (1 - r1) * ((r1 * (1 - r1)) / (r22 - r1 ** 2) - 1)
    from scipy.special import beta, gamma
    B = beta(p, q)
    c2_r_int = ((1 / B ** 2) * gamma(2 * p) * gamma(2 * q - 1)) / gamma(2 * p + 2 * q - 1)
    S = np.pi * (span / 2) * (chord / 2) if area == "ellipse" else 2.023e-6 + span * 1.748e-3
    return dict(rho=1.2041, span=span, chord=chord, mean_chord=chord / 1.2681, S=S, r22=r22,
                c2_r_int=c2_r_int, beta0=np.pi / 4, r_hinge=0.000219,
                C_rot=np.pi * (0.75 - 0.25), CL=1.8, CD0=0.4, CDmax=3.4)


def _euler(phi, theta, psi):
    theta = -theta
    cph, sph, cth, sth, cps, sps = np.cos(phi), np.sin(phi), np.cos(theta), np.sin(theta), np.cos(psi), np.sin(psi)
    return np.array([[cth * cph, cth * sph, -sth],
                     [sps * sth * cph - cps * sph, sps * sth * sph + cps * cph, cth * sps],
                     [cps * sth * cph + sps * sph, cps * sth * sph - sps * cph, cth * cps]])


def wing_torque(phi, theta, eta, T, side, P):
    """Wingbeat-averaged torque (body frame x, y, z; N m) of one wing.

    phi, theta, eta: arrays (..., 50) of stroke, deviation and wing pitch in degrees in the
    files' convention (|stroke| from the front; wing pitch below 90 on the forward sweep, both
    wings). They are put into the code's convention: the right wing's stroke negative, the left
    wing's positive and its pitch mirrored (pi - eta), as quasiSteadyForceAll.m does.
    """
    d2r = np.pi / 180
    phi = np.abs(phi) * d2r * (-1 if side == "R" else 1)
    theta = theta * d2r
    eta = eta * d2r
    dt = T / phi.shape[-1]
    dphi, dth, deta = (np.gradient(x, dt, axis=-1) for x in (phi, theta, eta))
    if side == "L":
        eta_m = np.pi - eta
        deta_m = -deta
    else:
        eta_m, deta_m = eta, deta
    # span and chord (getWingVecsFromAng.m)
    span = np.stack([np.cos(phi) * np.cos(theta), np.sin(phi) * np.cos(theta), np.sin(theta)], -1)
    tm = -theta
    chord = np.stack([np.sin(eta_m) * np.sin(tm) * np.cos(phi) - np.cos(eta_m) * np.sin(phi),
                      np.sin(eta_m) * np.sin(tm) * np.sin(phi) + np.cos(eta_m) * np.cos(phi),
                      np.cos(tm) * np.sin(eta_m)], -1)
    # angular velocities (calcWingRotVel.m)
    cph, sph = np.cos(phi), np.sin(phi)
    cth, sth = np.cos(-theta), np.sin(-theta)
    cps, sps = np.cos(eta_m), np.sin(eta_m)
    mtd = -dth
    om_ww_x = deta_m - dphi * sth
    om_wb = np.stack([deta_m * cth * cph - mtd * sph, deta_m * cth * sph + mtd * cph,
                      dphi - deta_m * sth], -1)
    U = np.cross(om_wb, P["span"] * span)
    Usq = np.sum(U * U, -1)
    Un = np.sqrt(Usq)
    Uhat = U / Un[..., None]
    alpha = np.arccos(np.clip(np.sum(Uhat * chord, -1), -1, 1))
    CL = P["CL"] * np.sin(2 * alpha)
    CD = (P["CDmax"] + P["CD0"]) / 2 * (1 - np.cos(2 * alpha))
    fL = 0.5 * P["rho"] * P["S"] * P["r22"] * Usq * CL
    fD = 0.5 * P["rho"] * P["S"] * P["r22"] * Usq * CD
    Lhat = np.cross(Uhat, span)
    Lhat = Lhat / np.linalg.norm(Lhat, axis=-1, keepdims=True)
    Lhat = np.where(Lhat[..., 2:3] < 0, -Lhat, Lhat)
    Ft = fL[..., None] * Lhat - fD[..., None] * Uhat
    fRot = P["C_rot"] * P["rho"] * Un * np.abs(om_ww_x) * P["mean_chord"] ** 2 * P["span"] * P["c2_r_int"]
    nrm = np.cross(span, chord)
    nrm = nrm / np.linalg.norm(nrm, axis=-1, keepdims=True)
    sgn = np.sign(np.sum(nrm * Ft, -1))
    F = Ft + (fRot * sgn)[..., None] * nrm
    sp2body = _euler(0, P["beta0"], 0)
    F = F @ sp2body.T
    M2 = _euler(0, -P["beta0"], 0)
    CoP = (0.7 * P["span"] * span) @ M2  # (M2' * CoP')' = CoP @ M2
    CoP = CoP + np.array([P["r_hinge"], 0, 0])
    tq = np.cross(CoP, F)
    return tq.mean(-2), F.mean(-2)


def resample(t, x, a, b, n=50):
    """A wingbeat from a to b resampled to n points (interp1, Methods)."""
    tn = np.linspace(a, b, n, endpoint=False)
    return np.interp(tn, t, x)


def wingbeat_profiles(m: dict, side: str, start: float, end: float) -> dict:
    sm = smooth_wings(m)
    t = m["t"]
    # |stroke|, so that profiles of the two wings (stroke negative on the left in the files)
    # can be averaged or swapped between slots; the model takes |stroke| in any case.
    out = {v: resample(t, sm[f"{v}_{side}"], start, end) for v in ["stroke", "dev", "wpitch"]}
    out["stroke"] = np.abs(out["stroke"])
    return out


def contrasts(pre: dict, post: dict, T: float, yvar: tuple, xvars: list,
              P: dict | None = None, n: int = 50) -> dict:
    """Torque contrasts of one heatmap.

    pre and post map (wing slot, variable) -> 50-point profile, slots 'R' and 'L'. yvar is the
    (slot, variable) varied along y; xvars are varied together along x; every other profile is
    held at pre (Figure 4). The wingbeat-averaged torque is computed on the n x n grid of
    fractions from 0 (pre) to 1 (post), and the contrasts of reading O6 are returned, for roll
    (body x) and z torque: the change from y = 0 to y = 1 averaged over x, at x = 0 and at x = 1,
    the change along x averaged over y, and the change with every variable at 1.
    """
    P = P or qs_params()
    fr = np.linspace(0, 1, n)
    Y, X = fr[:, None, None], fr[None, :, None]
    total = 0
    for s in "RL":
        prof = {}
        for v in ("stroke", "dev", "wpitch"):
            key = (s, v)
            d = (post[key] - pre[key])[None, None, :]
            if key == yvar:
                prof[v] = pre[key][None, None, :] + Y * d + 0 * X
            elif key in xvars:
                prof[v] = pre[key][None, None, :] + X * d + 0 * Y
            else:
                prof[v] = np.broadcast_to(pre[key][None, None, :], (n, n, len(pre[key])))
        tq, _ = wing_torque(prof["stroke"], prof["dev"], prof["wpitch"], T, s, P)
        total = total + tq  # (n, n, 3), [y, x, axis]
    out = {"grid": total}
    for name, ax in (("roll", 0), ("z", 2)):
        g = total[:, :, ax]
        out[f"{name}_y_mean"] = float(np.mean(g[-1, :] - g[0, :]))
        out[f"{name}_y_x0"] = float(g[-1, 0] - g[0, 0])
        out[f"{name}_y_x1"] = float(g[-1, -1] - g[0, -1])
        out[f"{name}_x_mean"] = float(np.mean(g[:, -1] - g[:, 0]))
        out[f"{name}_x_y0"] = float(g[0, -1] - g[0, 0])
        out[f"{name}_x_y1"] = float(g[-1, -1] - g[-1, 0])
        out[f"{name}_all"] = float(g[-1, -1] - g[0, 0])
    return out


def mean_force(prof: dict, T: float, P: dict | None = None) -> np.ndarray:
    """Wingbeat-mean total force of both wings (body frame), for the weight check."""
    P = P or qs_params()
    F = 0
    for s in "RL":
        _, f = wing_torque(prof[(s, "stroke")], prof[(s, "dev")], prof[(s, "wpitch")], T, s, P)
        F = F + f
    return F


# ---------------------------------------------------------------- statistics

def kw_against_control(values: dict, control: str, n_comparisons: int | None = None) -> pd.DataFrame:
    """Reading O3(a): each group against the control by a two-group Kruskal-Wallis test,
    Bonferroni over the number of comparisons (by default the groups tested)."""
    from scipy.stats import kruskal
    others = [g for g in values if g != control]
    k = n_comparisons or len(others)
    rows = []
    for g in others:
        x, c = np.asarray(values[g], float), np.asarray(values[control], float)
        x, c = x[~np.isnan(x)], c[~np.isnan(c)]
        if len(x) < 2:
            rows.append(dict(group=g, n=len(x), median=np.nan, p=np.nan, p_bonf=np.nan))
            continue
        p = kruskal(x, c).pvalue
        rows.append(dict(group=g, n=len(x), median=np.median(x), control_median=np.median(c),
                         p=p, p_bonf=min(1.0, p * k)))
    return pd.DataFrame(rows)


def kw_omnibus(values: dict, n_panels: int = 1) -> tuple[float, float]:
    """Reading O3(b): one Kruskal-Wallis test over all groups, Bonferroni over the panels."""
    from scipy.stats import kruskal
    arrs = [np.asarray(v, float) for v in values.values()]
    arrs = [a[~np.isnan(a)] for a in arrs if np.sum(~np.isnan(a)) >= 2]
    p = kruskal(*arrs).pvalue
    return p, min(1.0, p * n_panels)


def bootstrap_mean_ci(x, rng, n_boot: int = 10000, level: float = 0.95):
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    means = rng.choice(x, (n_boot, len(x)), replace=True).mean(1)
    a = (1 - level) / 2
    return float(np.quantile(means, a)), float(np.quantile(means, 1 - a))
