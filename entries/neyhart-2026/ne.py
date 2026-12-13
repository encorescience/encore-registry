"""Loading and peri-event measures for DANDI:001865 (Neyhart et al. 2026).

Every file of the dandiset is small (4 to 24 MB), so each is fetched from the archive into memory
(never to disk) and reduced at once to a 20 Hz grid: the preprocessed dF/F of every fluorescence
series, running speed, pupil radius and the deposited LSTM predictions.

Where each parameter comes from:

- Preprocessing (``preprocess``): discard the first 20 s, detrend with a 4th-order polynomial,
  low-pass at 1 Hz, dF/F against a rolling 5th-percentile baseline over a 20-minute centred window
  (claims file header, from the Methods, "Fluorescence trace preprocessing"). The filter is a
  4th-order zero-phase Butterworth: a standard choice the claims header says should not change
  outcomes. The detrend subtracts the polynomial and adds back the trace mean, so that a baseline
  remains for dF/F; the Methods do not say how (assumption, standard practice). The trace is
  filtered at its native rate and then interpolated to the 20 Hz grid; the Methods use 20 fps as
  the common timebase for modelling ("Hemodynamic predictive modelling").
- Scan exclusions (``exclusion_flags``): negative baseline; range over the 5th-percentile baseline
  above 5; jumps of at least 20 times the average derivative (Methods, same section). The
  derivative test is run on the raw trace at its native rate (assumption: the Methods do not say
  on which trace). The bleedthrough exclusion of dual-channel static scans is not applied.
- Runs (``find_runs``): speed (absolute treadmill velocity) of at least 1 cm/s sustained for at
  least 1 s (Methods, "Locomotion and pupillometry"). The Methods do not say whether the speed is
  smoothed first; they refer to Neyhart et al. 2024 for details, and low-pass (1 Hz) and median
  filter the speed for the models ("Hemodynamic predictive modelling"). Assumption: the speed is
  median filtered over 5 s and low-passed at 1 Hz (``RUN_MEDIAN_S``, ``RUN_LOWPASS``). On the raw
  speed, runs are fragmented and far shorter than the paper's duration quartiles (Supplemental
  Figure 3A, 5.42, 10.53 and 16.51 s); the notebook shows the raw-speed reading as a variant.
- Dilations (``find_dilations``): periods of increasing pupil radius lasting over 1 s with average
  speed over 0.02 mm/s (Methods, same section). The radius is low-passed at 1 Hz before the
  derivative is taken (assumption: without smoothing, frame-to-frame tracking noise breaks every
  rise into pieces shorter than 1 s; the Methods low-pass locomotion at 1 Hz). The files give the
  radius in pixels with no conversion to mm; the scale is a parameter (see the notebook).
- Quiescence (``quiescent_mask``): not running, excluding 5 s before each run onset and 15 s after
  each offset (Methods, "Correction of hemodynamic artifact").
- Peri-event windows: run onset 5 s before (Methods, axon traces) to 10 s after, run offset 0 to 20
  s after, dilation 2 s before to 2 s after (readings of the claims file header). Baseline: the mean
  of the full pre-event window; for axon peri-run traces the first 3 s of the 5 s pre-onset window;
  offset traces use the pre-onset baseline of the same run (Methods, "Peri-dilation, peri-run").
- Correction (``correct``): beta by linear regression over quiescent frames, the control shifted by
  the mean quiescent offset, F_corr = F_sensor - beta * F_control_aligned, shifted by the median of
  quiescent sensor frames and low-passed at 1 Hz (claims header, from the Methods). Direction
  ``"sensor_on_control"`` is reading (a) of the header, ``"control_on_sensor"`` reading (b).
"""
import io
import json
import urllib.request

import h5py
import numpy as np
import pandas as pd
from scipy import ndimage, signal

DANDISET = "001865"
VERSION = "0.260610.2136"
# Neyhart et al. 2024 (the paper's reference 23), the source of Supplemental Figure 1D: GRAB-ACh and
# rACh scans, used for supp1d-ach-artifact-small (data: elsewhere in the claims file)
ACH_DANDISET = "001176"
ACH_VERSION = "0.260610.2204"
API = "https://api.dandiarchive.org/api"
FS = 20.0  # common timebase, Methods "Hemodynamic predictive modelling"


def _get(url):
    for attempt in range(5):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if attempt == 4:
                raise


def list_assets(dandiset=DANDISET, version=VERSION):
    url = f"{API}/dandisets/{dandiset}/versions/{version}/assets/?page_size=1000"
    out = []
    while url:
        page = json.loads(_get(url))
        out += page["results"]
        url = page["next"]
    return sorted(out, key=lambda a: a["path"])


def open_asset(asset):
    """The file read from the archive into memory, as an h5py File."""
    data = _get(f"{API}/assets/{asset['asset_id']}/download/")
    return h5py.File(io.BytesIO(data), "r")


def _s(x):
    x = x[()]
    return x.decode() if isinstance(x, bytes) else x


def read_raw(f):
    """Everything the analysis uses from one file, as numpy arrays."""
    d = {"description": _s(f["general/experiment_description"]) if "experiment_description" in f["general"] else "",
         "session_id": _s(f["general/session_id"]),
         "subject": _s(f["general/subject/subject_id"]),
         "age": _s(f["general/subject/age"])}
    series = {}
    for name, ts in f["processing/ophys/Fluorescence"].items():
        seg = ts["rois"].attrs["table"]
        plane = f[seg]["imaging_plane"]
        series[name] = {"t": ts["timestamps"][()], "F": ts["data"][:, 0].astype(float),
                        "indicator": _s(plane["indicator"]), "location": _s(plane["location"])}
    d["series"] = series
    acq = f["acquisition"]
    d["tread"] = (acq["treadmill_velocity/timestamps"][()], acq["treadmill_velocity/data"][()])
    d["pupil"] = ((acq["pupil_radius/timestamps"][()], acq["pupil_radius/data"][()])
                  if "pupil_radius" in acq else None)
    d["pred"] = {}
    if "predicted_fluorescence" in f["processing"]:
        for k, v in f["processing/predicted_fluorescence"].items():
            d["pred"][k] = (v["timestamps"][()], v["data"][()])
    return d


def lowpass(x, fs, fc=1.0, order=4):
    if fs <= 2 * fc * 1.05:
        return x
    b, a = signal.butter(order, fc / (fs / 2))
    return signal.filtfilt(b, a, x)


def _interp(t, x, grid):
    ok = np.isfinite(t) & np.isfinite(x)
    return np.interp(grid, t[ok], x[ok], left=np.nan, right=np.nan)


def preprocess(t, F, grid):
    """dF/F of one trace on ``grid`` (see module docstring); returns (dff, baseline, raw kept)."""
    keep = t >= t[0] + 20.0
    t, F = t[keep], F[keep]
    fs = 1.0 / np.median(np.diff(t))
    tt = (t - t.mean()) / (t.std() + 1e-12)
    F = F - np.polyval(np.polyfit(tt, F, 4), tt) + F.mean()
    F = lowpass(F, fs)
    Fg = _interp(t, F, grid)
    w = int(20 * 60 * FS)
    base = pd.Series(Fg).rolling(w, center=True, min_periods=1).quantile(0.05).to_numpy()
    return (Fg - base) / base, base, F


def exclusion_flags(F_raw_t, F_raw, dff, base):
    """The Methods' scan exclusions: negative baseline, range/baseline > 5, jump >= 20x mean |dF|."""
    ok = np.isfinite(base)
    Fg = (dff * base)[ok] + base[ok]
    d = np.abs(np.diff(F_raw[F_raw_t >= F_raw_t[0] + 20.0]))
    return {"negative_baseline": bool(np.nanmin(base) <= 0),
            "range_ratio": float((np.nanmax(Fg) - np.nanmin(Fg)) / np.nanmedian(base[ok])),
            "jump_ratio": float(d.max() / d.mean())}


def reduce_session(raw):
    """All series of one file on one 20 Hz grid spanning the fluorescence."""
    s0 = next(iter(raw["series"].values()))
    t0, t1 = s0["t"][0] + 20.0, s0["t"][-1]
    grid = np.arange(t0, t1, 1 / FS)
    out = {k: raw[k] for k in ("description", "session_id", "subject", "age")}
    out["t"] = grid
    out["dff"], out["flags"], out["indicator"], out["location"] = {}, {}, {}, {}
    # raw head and frame count of each series, for the duplicate and clock checks
    out["raw_head"] = {k: s["F"][:3000] for k, s in raw["series"].items()}
    out["n_frames"] = {k: len(s["F"]) for k, s in raw["series"].items()}
    out["frame_dt"] = {k: float(np.median(np.diff(s["t"]))) for k, s in raw["series"].items()}
    for name, s in raw["series"].items():
        dff, base, _ = preprocess(s["t"], s["F"], grid)
        out["dff"][name] = dff
        out["flags"][name] = exclusion_flags(s["t"], s["F"], dff, base)
        out["indicator"][name] = s["indicator"]
        out["location"][name] = s["location"]
    tt, v = raw["tread"]
    out["speed"] = _interp(tt, np.abs(v), grid)
    out["pupil"] = None
    if raw["pupil"] is not None:
        tp, r = raw["pupil"]
        ok = np.isfinite(tp) & np.isfinite(r)
        if ok.sum() > 100:
            fsp = 1.0 / np.median(np.diff(tp[ok]))
            out["pupil"] = _interp(tp[ok], lowpass(r[ok], fsp), grid)
    out["pred"] = {k: _interp(t, x, grid) for k, (t, x) in raw["pred"].items()}
    out["fluo_span"] = (float(s0["t"][0]), float(s0["t"][-1]))
    out["tread_span"] = (float(np.nanmin(tt)), float(np.nanmax(tt)))
    out["n_tread_nan_t"] = int(np.isnan(tt).sum())
    out["pred_span"] = ({k: (float(t[0]), float(t[-1])) for k, (t, x) in raw["pred"].items()})
    return out


def load(asset):
    with open_asset(asset) as f:
        raw = read_raw(f)
    r = reduce_session(raw)
    r["path"] = asset["path"]
    return r


# ---------------------------------------------------------------- events

def _segments(mask):
    m = np.concatenate([[False], mask, [False]]).astype(int)
    d = np.diff(m)
    return np.flatnonzero(d == 1), np.flatnonzero(d == -1)  # start, stop (exclusive)


RUN_MEDIAN_S = 5.0  # assumption, see the module docstring; 0 for the raw-speed reading
RUN_LOWPASS = True


def run_speed(speed):
    x = np.nan_to_num(speed)
    if RUN_MEDIAN_S:
        x = ndimage.median_filter(x, size=int(RUN_MEDIAN_S * FS))
    if RUN_LOWPASS:
        x = lowpass(x, FS)
    return x


def find_runs(speed, thr=1.0, min_dur=1.0):
    """(onset, offset) indices of runs: speed >= 1 cm/s for >= 1 s (Methods)."""
    on, off = _segments(run_speed(speed) >= thr)
    keep = (off - on) >= min_dur * FS
    return on[keep], off[keep]


def quiescent_mask(n, runs, pre=5.0, post=15.0):
    q = np.ones(n, bool)
    for a, b in zip(*runs):
        q[max(0, a - int(pre * FS)):min(n, b + int(post * FS))] = False
    return q


def find_dilations(pupil, px_per_mm, min_dur=1.0, min_speed=0.02):
    """(onset, offset, amplitude in mm) of periods of rising radius > 1 s at > 0.02 mm/s (Methods)."""
    if pupil is None:
        return np.array([], int), np.array([], int), np.array([])
    r = pupil / px_per_mm
    dr = np.gradient(r) * FS
    on, off = _segments(np.nan_to_num(dr) > 0)
    dur = (off - on) / FS
    amp = np.array([r[b - 1] - r[a] for a, b in zip(on, off)]) if len(on) else np.array([])
    keep = (dur > min_dur) & (amp / np.maximum(dur, 1e-9) > min_speed)
    return on[keep], off[keep], amp[keep]


def snippets(x, idx, pre, post):
    """Rows of x from idx-pre to idx+post seconds; events whose window leaves the data are dropped."""
    a, b = int(round(pre * FS)), int(round(post * FS))
    rows, kept = [], []
    for k, i in enumerate(idx):
        if i - a < 0 or i + b > len(x):
            continue
        w = x[i - a:i + b]
        if np.isnan(w).any():
            continue
        rows.append(w)
        kept.append(k)
    return np.array(rows).reshape(-1, a + b), np.array(kept, int)


def correct(sensor, control, quiet, direction="sensor_on_control"):
    """Two-channel hemodynamic correction (Methods, "Correction of hemodynamic artifact")."""
    ok = quiet & np.isfinite(sensor) & np.isfinite(control)
    s, c = sensor[ok], control[ok]
    if direction == "sensor_on_control":
        beta = np.polyfit(c, s, 1)[0]
    else:
        beta = np.polyfit(s, c, 1)[0]
    aligned = control + (s.mean() - c.mean())
    out = sensor - beta * aligned
    out = out - np.nanmedian(out[ok]) + np.median(s)
    good = np.isfinite(out)
    res = np.full_like(out, np.nan)
    res[good] = lowpass(out[good], FS)
    return res, beta


def mean_sem(rows):
    rows = np.asarray(rows)
    if len(rows) == 0:
        return np.array([]), np.array([])
    return rows.mean(0), rows.std(0, ddof=1) / np.sqrt(len(rows)) if len(rows) > 1 else rows.std(0)


def run_events(sess, x, pre=5.0, post=10.0, post_off=20.0, base_slice=None,
               require_quiet_after=None):
    """Baselined onset rows, offset rows, and the runs kept, for one trace of one session.

    Onset rows span -pre..+post s; offset rows 0..post_off s after offset. Both are baselined to the
    mean of the pre-onset window, or of ``base_slice`` (seconds from window start) for axons.
    ``require_quiet_after`` keeps only runs without running in that many seconds after offset.
    """
    on, off = find_runs(sess["speed"])
    a = int(pre * FS)
    bs = slice(0, a) if base_slice is None else slice(int(base_slice[0] * FS), int(base_slice[1] * FS))
    n = len(x)
    rows_on, rows_off, durs, runs = [], [], [], []
    for i, (o, e) in enumerate(zip(on, off)):
        if o - a < 0 or e + int(post_off * FS) > n or o + int(post * FS) > n:
            continue
        if require_quiet_after is not None:
            nxt = on[i + 1] if i + 1 < len(on) else n
            if nxt < e + int(require_quiet_after * FS):
                continue
        w_on = x[o - a:o + int(post * FS)]
        w_off = x[e:e + int(post_off * FS)]
        if np.isnan(w_on).any() or np.isnan(w_off).any():
            continue
        b = w_on[bs].mean()
        rows_on.append(w_on - b)
        rows_off.append(w_off - b)
        durs.append((e - o) / FS)
        runs.append((o, e))
    L1, L2 = a + int(post * FS), int(post_off * FS)
    return (np.array(rows_on).reshape(-1, L1), np.array(rows_off).reshape(-1, L2),
            np.array(durs), runs)


def dilation_events(sess, x, px_per_mm, pre=2.0, post=2.0, reading="a"):
    """Baselined dilation rows outside running. Reading (a): onset not inside a run; (b): onset in
    the quiescent mask (5 s before and 15 s after runs also excluded)."""
    on, off, amp = find_dilations(sess["pupil"], px_per_mm)
    runs = find_runs(sess["speed"])
    n = len(x)
    if reading == "a":
        running = ~quiescent_mask(n, runs, 0.0, 0.0)
        ok = ~running[on] if len(on) else np.array([], bool)
    else:
        ok = quiescent_mask(n, runs)[on] if len(on) else np.array([], bool)
    on, off, amp = on[ok], off[ok], amp[ok]
    rows, kept = snippets(x, on, pre, post)
    if len(rows):
        rows = rows - rows[:, :int(pre * FS)].mean(1, keepdims=True)
    return rows, on[kept], off[kept], amp[kept]


# ---------------------------------------------------------------- deconvolution (supp5)

def wiener_deconvolve(x, t_off, lam):
    """Wiener deconvolution with a single falling-exponential kernel exp(-t/t_off) of unit area
    (Methods, "Deconvolution"). ``lam`` is the regularization, relative to the kernel's power at
    zero frequency (1); the paper chose it per scan by eye, so the notebook spans two decades."""
    good = np.isfinite(x)
    y = np.where(good, x, np.nanmean(x))
    n = len(y)
    t = np.arange(n) / FS
    h = np.exp(-t / t_off)
    h /= h.sum()
    nfft = 2 * n
    H = np.fft.rfft(h, nfft)
    Y = np.fft.rfft(y - y.mean(), nfft)
    out = np.fft.irfft(Y * np.conj(H) / (np.abs(H) ** 2 + lam), nfft)[:n] + y.mean()
    out[~good] = np.nan
    return out


def oasis_ar1(y, g):
    """Non-negative AR(1) deconvolution by the OASIS algorithm (Friedrich et al. 2017), the temporal
    step CNMF uses (CaImAn), with no sparsity penalty. Substitution for CNMF on a single FOV trace:
    the files hold one axon trace per scan, so there is no spatial factorization to run."""
    pools = []  # value, weight, start, length
    for k, yk in enumerate(y):
        pools.append([yk, 1.0, k, 1])
        while len(pools) > 1 and pools[-2][0] * g ** pools[-2][3] > pools[-1][0]:
            v1, w1, t1, l1 = pools[-2]
            v2, w2, t2, l2 = pools[-1]
            gl = g ** l1
            w = w1 + gl * gl * w2
            pools[-2] = [(w1 * v1 + gl * w2 * v2) / w, w, t1, l1 + l2]
            pools.pop()
    c = np.empty(len(y))
    for v, w, t, l in pools:
        c[t:t + l] = max(v, 0.0) * g ** np.arange(l)
    s = np.r_[0.0, c[1:] - g * c[:-1]]
    return c, s


def ar1_coefficient(y):
    """AR(1) coefficient from the autocovariance (lags 1 and 2), as CaImAn estimates it for p=1."""
    y = y - y.mean()
    c1, c2 = np.dot(y[1:], y[:-1]), np.dot(y[2:], y[:-2])
    return float(np.clip(c2 / c1, 0.5, 0.999)) if c1 > 0 else 0.9


def cnmf_like(x):
    """Axon trace deconvolved by OASIS AR(1), then low-passed at 1 Hz (Methods)."""
    good = np.isfinite(x)
    out = np.full_like(x, np.nan)
    y = x[good]
    c, s = oasis_ar1(y - np.percentile(y, 5), ar1_coefficient(y))
    out[good] = lowpass(s, FS)
    return out
