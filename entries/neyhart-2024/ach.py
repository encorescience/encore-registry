"""Loading and measures for DANDI:001176 (Neyhart et al. 2024, Cell Reports 43, 114808).

Labels M1 to M6 and O1 to O7 are those of claims/neyhart-2024.yaml, which cites the paper for each.
Where a choice below is not in the claims file, the docstring of the function says where it comes from:
a passage of the paper, an assumption, or a standard choice for a detail that cannot change a result.

Several assumptions follow two public repositories of the paper's authors that the paper does not link:
  LATER: github.com/reimerlab/NE_paper_LSTM_models at 8980d8790d9ce7388435e964ece663d17e75cc20 (utils.py and
    02_behavioral_prediction_lstm.ipynb), the code of a later paper by the same first author on norepinephrine.
  PIPELINE: github.com/cajal/pipeline at b072470b2dafce0fdb36279305bc184446e2b420 (python/pipeline/pupil.py and
    shared.py), the laboratory's processing pipeline.
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
import json
import multiprocessing
import time
import urllib.request
import zlib
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
from scipy import ndimage, signal, stats

DANDISET = "001176"
VERSION = "0.260610.2204"
API = f"https://api.dandiarchive.org/api/dandisets/{DANDISET}/versions/{VERSION}/assets/"
FS = 20.0            # Hz, the common clock: the pupil video's rate (Methods, "20 fps"; 1 min is "1,200 samples")
TAU_SENSOR = 0.58    # s, Methods, Fluorophore impulse response
TAU_RACH_CODE = 0.245  # s, rach_impulse_response in the paper's deconv.py
AREAS = ("VIS", "SS", "MO")


def seed(claim, extra=0):
    """The registry's seed for a claim (docs/protocol.md, Author, step 3)."""
    return zlib.crc32(f"neyhart-2024/{claim}".encode()) + extra


# ---------------------------------------------------------------- loading

def list_assets():
    with urllib.request.urlopen(API + "?page_size=500") as r:
        return sorted(json.load(r)["results"], key=lambda a: a["path"])


def open_asset(asset):
    url = f"https://api.dandiarchive.org/api/assets/{asset['asset_id']}/download/"
    for attempt in range(5):
        try:
            return h5py.File(remfile.File(url), "r")
        except Exception:
            if attempt == 4:
                raise
            time.sleep(2 * (attempt + 1))


def _text(f, path):
    return f[path][()].decode() if path in f else None


def read(asset):
    """One file's traces and the metadata the analysis uses, as stored."""
    for attempt in range(4):
        try:
            return _read(asset)
        except OSError:
            if attempt == 3:
                raise
            time.sleep(2 * (attempt + 1))


def _read(asset):
    f = open_asset(asset)
    d = {"path": asset["path"], "session": _text(f, "general/session_id")}
    for k, p in dict(subject="subject/subject_id", age="subject/age", sex="subject/sex",
                     strain="subject/strain", genotype="subject/genotype",
                     experiment="experiment_description").items():
        d[k] = _text(f, "general/" + p)
    d["start"] = _text(f, "session_start_time")
    planes = f["general/optophysiology"]
    d["depth_um"] = float(planes[sorted(planes)[0]]["origin_coords"][2]) * 1e6
    d["planes"] = [(planes[p]["description"][()].decode(), planes[p]["indicator"][()].decode(),
                    float(planes[p]["excitation_lambda"][()])) for p in sorted(planes)]
    d["imaging_rate"] = [float(planes[p]["imaging_rate"][()]) if "imaging_rate" in planes[p] else np.nan for p in sorted(planes)]
    series = f["processing/ophys/Fluorescence"]
    names = sorted(series)
    d["F"] = [series[n]["data"][:, 0].astype(float) for n in names]
    d["t"] = series[names[0]]["timestamps"][()]
    seg = f["processing/ophys/ImageSegmentation"]
    d["mask_type"] = [seg[s]["mask_type"][0].decode() for s in sorted(seg)]
    d["n_rois"] = [seg[s]["id"].shape[0] for s in sorted(seg)]
    acq = f["acquisition"]
    d["acquisition"] = sorted(acq)
    d["v"], d["tv"] = acq["treadmill_velocity/data"][()], acq["treadmill_velocity/timestamps"][()]
    if "PupilTracking" in acq:
        p = acq["PupilTracking/pupil_raw_radius"]
        d["r"], d["tr"] = p["data"][()], p["timestamps"][()]
    d["eye"] = []
    for g in ("EyeTracking", "PupilTracking"):
        for n, x in (acq[g].items() if g in acq else ()):
            d["eye"].append((g, n, x.attrs.get("description", ""), x["data"].attrs.get("unit", ""), x["data"].shape[1:]))
    d["axon"] = len(names) == 2
    loc = d["session"].rsplit("_", 1)[-1]
    d["area"] = "AX" if d["axon"] else {"V1": "VIS", "SS1": "SS", "M1": "MO"}[loc]
    return d


# ---------------------------------------------------------------- preprocessing

def lowpass(x, fs, cut):
    """M3: Butterworth of order 3 run forward and backward, the filter of deconv.py (get_lp, lp)."""
    if cut is None or cut >= fs / 2:
        return x
    b, a = signal.butter(3, cut, fs=fs, btype="lowpass")
    return signal.filtfilt(b, a, x)


def hamming_lowpass(x, fs, cut=1.0):
    """The pupil filter. The Methods say "1hz lowpass filtered" and not how. ASSUMPTION: a Hamming window of
    2 fs/cut + 1 samples, zero phase, mirrored ends, the filter PIPELINE lists for the pupil radius ("1Hz Hamming
    Lowpass") and LATER repeats (lowpass_hamming). The Butterworth of deconv.py is run as the other reading."""
    h = np.hamming(2 * int(round(fs / cut)) + 1)
    return np.convolve(np.pad(x, len(h) // 2, mode="reflect"), h / h.sum(), "valid")


def detrend4(x):
    """M3: subtract a 4th-order polynomial. The median is put back, as dF/F needs a baseline (as LATER does)."""
    u = np.linspace(-1, 1, len(x))
    return x - np.polyval(np.polyfit(u, x, 4), u) + np.median(x)


def rolling_p5(x, fs):
    """M3: 20 min non-causal rolling 5th percentile. The ends are mirrored, as in LATER (rolling_percentile)."""
    step = max(1, int(round(fs / 4)))          # the trace is lowpassed at 1 or 2 Hz: 4 Hz is enough for a percentile
    y = x[::step]
    n = min(int(20 * 60 * fs / step), 2 * len(y))
    b = pd.Series(np.r_[y[::-1], y, y[::-1]]).rolling(n, center=True).quantile(0.05).to_numpy()[len(y):2 * len(y)]
    return np.interp(np.arange(len(x)), np.arange(len(x))[::step], b)


def kernel(n, fs, tau=TAU_SENSOR):
    k = np.exp(-np.arange(n) / fs / tau)
    return k / k.sum()


def wiener(x, fs, form="printed", tau=TAU_SENSOR):
    """M6. Returns the deconvolved trace (mean kept) and lambda.

    printed: F(F) / (F(k) + lambda^2), lambda where the mean absolute reconstruction error of the
      standardized trace is 10% of its value for a trace that has gone flat (mean |z|). Found by bisection.
    code: deconv.py, conj(K) / (|K|^2 + W), W the grid value (0 to 20, 200 steps) whose min-max scaled error
      is nearest 0.1, with the code's kernel (1/tau exp(-t/tau), not scaled by the sampling interval).
    """
    m, sd = x.mean(), x.std()
    z = (x - m) / sd
    n = len(z)
    Z = np.fft.rfft(z)
    if form == "printed":
        K = np.fft.rfft(kernel(n, fs, tau))
        target = 0.1 * np.mean(np.abs(z))
        lo, hi = -6.0, 3.0                     # log10 of lambda^2
        for _ in range(24):
            mid = (lo + hi) / 2
            err = np.mean(np.abs(z - np.fft.irfft(Z * K / (K + 10 ** mid), n)))
            lo, hi = (mid, hi) if err < target else (lo, mid)
        l2 = 10 ** ((lo + hi) / 2)
        out, lam = np.fft.irfft(Z / (K + l2), n), np.sqrt(l2)
    else:
        K = np.fft.rfft(np.exp(-np.arange(n) / fs / tau) / tau)
        P = (K * np.conj(K)).real
        W = np.linspace(0, 20, 200)
        def err(w):
            return np.mean(np.abs(z - np.fft.irfft(Z * P / (P + w), n))[100:-100])
        lo, hi = 0, len(W) - 1                 # the error grows with W, so the grid is searched by halving
        e0, e1 = err(W[lo]), err(W[hi])
        while hi - lo > 1:
            mid = (lo + hi) // 2
            lo, hi = (mid, hi) if (err(W[mid]) - e0) / (e1 - e0) < 0.1 else (lo, mid)
        w = min((W[lo], W[hi]), key=lambda x: abs((err(x) - e0) / (e1 - e0) - 0.1))
        out, lam = np.fft.irfft(Z * np.conj(K) / (P + w), n) * fs, w
    return out * sd + m, lam


def dff(x, fs):
    b = rolling_p5(x, fs)
    return 100 * (x - b) / b, b


def bouts(mask):
    """Start and stop (exclusive) of each stretch of True."""
    d = np.diff(np.r_[0, mask.astype(int), 0])
    return np.c_[np.flatnonzero(d == 1), np.flatnonzero(d == -1)]


def find_runs(speed, fs, order="join first"):
    """M1: speed of at least 1 cm/s for at least 1 s; periods less than 3 s apart are one period.

    The Methods do not say which rule comes first. "join first" joins the periods and then asks for 1 s; it is
    the order under which the quartile edges of run speed and duration printed in Figure S1 come out (shown in
    the notebook), and is adopted as an assumption. "1 s first" is the order in which the rules are printed.
    """
    b = [[a, z] for a, z in bouts(speed >= 1.0)]
    if order == "1 s first":
        b = [x for x in b if (x[1] - x[0]) / fs >= 1.0]
    out = []
    for a, z in b:
        if out and (a - out[-1][1]) / fs < 3.0:
            out[-1][1] = z
        else:
            out.append([a, z])
    return np.array([x for x in out if (x[1] - x[0]) / fs >= 1.0], float).reshape(-1, 2)


def preprocess(d, extra=True):
    """Reduce a file to traces on one 20 Hz clock, from 20 s after the first imaging frame (M3)."""
    t = d["t"]
    fs = 1 / np.median(np.diff(t))
    keep = t >= t[0] + 20
    t = t[keep]
    tg = np.arange(t[0], t[-1], 1 / FS)
    rec = {k: d[k] for k in ("path", "session", "subject", "area", "axon", "depth_um", "start", "age", "sex",
                             "strain", "genotype", "experiment", "imaging_rate", "planes", "acquisition", "mask_type", "n_rois", "eye")}
    rec.update(fs=fs, t=tg, minutes=(t[-1] - t[0]) / 60)
    # treadmill: speed is the magnitude of the velocity, then the 0.5 s median filter (M1; LATER takes the
    # magnitude first too). The velocity is negative while the mouse runs in some files.
    ok = np.isfinite(d["tv"])
    tv, v = d["tv"][ok], d["v"][ok]
    fv = 1 / np.median(np.diff(tv))
    v = np.interp(tv, tv[np.isfinite(v)], v[np.isfinite(v)])
    sp = ndimage.median_filter(np.abs(v), size=int(round(0.5 * fv)) | 1)
    rec["fs_treadmill"], rec["v_range"] = fv, (float(v.min()), float(v.max()))
    rec["v_seconds"] = (float((v > 1).sum() / fv), float((v < -1).sum() / fv))
    rec["speed"] = np.interp(tg, tv, sp)
    for key, order in (("runs", "join first"), ("runs_1s_first", "1 s first")):
        r = find_runs(sp, fv, order)
        rec[key] = np.c_[tv[r[:, 0].astype(int)], tv[np.minimum(r[:, 1].astype(int), len(tv) - 1)]]
    # pupil
    if "r" in d:
        g = np.isfinite(d["tr"])
        tr, rr = d["tr"][g], d["r"][g]
        j = np.clip(np.searchsorted(tr, tg), 1, len(tr) - 1)
        j -= (tg - tr[j - 1]) < (tr[j] - tg)
        raw = rr[j].copy()
        raw[(np.abs(tr[j] - tg) > 0.1)] = np.nan
        rec["pupil_raw"] = raw
        if np.isfinite(raw).sum() > 200:
            ri = np.interp(tg, tg[np.isfinite(raw)], raw[np.isfinite(raw)])
            rec["pupil"], rec["pupil_lp"], rec["pupil_bw"] = ri, hamming_lowpass(ri, FS), lowpass(ri, FS, 1.0)
    # fluorescence, sensor last in the axon files (channel 2)
    chans = dict(zip(("axon_", "ach_") if d["axon"] else ("ach_",), d["F"]))
    for c, F in chans.items():
        x = detrend4(F[keep])
        rec[c + "raw"] = np.interp(tg, t, x)
        for name, cut in (("", 1.0), ("2hz", 2.0)):
            y = lowpass(x, fs, cut)
            z, b = dff(y, fs)
            rec[c + "dff" + name] = np.interp(tg, t, z).astype(np.float32)
            if not name:
                rec[c + "df"] = np.interp(tg, t, y - b).astype(np.float32)
                p5 = np.percentile(y, 5)
                rec[c + "base_min"], rec[c + "ratio"] = b.min(), np.ptp(y) / p5 if p5 > 0 else np.inf
        if c == "axon_" and extra:
            s = nnd(F[keep])                   # the raw fluorescence of the axon mask, at its own rate (Methods)
            hit = (s >= np.percentile(s, 96)) & (s > 0)
            rec["spikes"] = t[hit]             # "every sample point at or above" the 96th percentile
            running = np.interp(t, tg, (~quiescent(rec, 0, 0)).astype(float)) > 0.5
            rec["spike_rate_running"] = hit[running].sum() / max(running.sum() / fs, 1e-9)
            rec["spike_rate_rest"] = hit[~running].sum() / (~running).sum() * fs
            rec["axon_nnd"] = np.interp(tg, t, lowpass(s, fs, 1.0)).astype(np.float32)
        rec[c + "ok"] = bool(rec[c + "base_min"] > 0 and rec[c + "ratio"] <= 5)
        if c == "ach_" and extra:
            for name, form, tau in (("dec", "printed", TAU_SENSOR), ("dec_code", "code", TAU_SENSOR),
                                    ("dec_245", "printed", TAU_RACH_CODE)):
                if name == "dec_245" and not d["axon"]:
                    continue
                y, lam = wiener(x, fs, form, tau)
                rec[c + name] = np.interp(tg, t, dff(lowpass(y, fs, 1.0), fs)[0]).astype(np.float32)
                rec["lam_" + name] = lam
                if name == "dec":
                    rec[c + "dec_raw"] = np.interp(tg, t, dff(y, fs)[0]).astype(np.float32)
            for lab, after in (("lam_q_", 3.0), ("lam_q0_", 0.0)):
                q = np.interp(t, tg, quiescent(rec, after=after).astype(float)) > 0.5
                if q.sum() > 60 * fs:
                    rec[lab + "dec"] = wiener(x[q], fs, "printed")[1]
                    rec[lab + "dec_code"] = wiener(x[q], fs, "code")[1]
    return rec


def quiescent(rec, before=3.0, after=3.0):
    """M1: the recording without the running periods and 3 s on each side (after=0 is the claims file's variant)."""
    q = np.ones(len(rec["t"]), bool)
    for a, z in rec["runs"]:
        q[(rec["t"] >= a - before) & (rec["t"] <= z + after)] = False
    return q


def model_trace(rec, c):
    """The trace the models of Figures 5 and 7 take, for files that the dF/F rule would drop too. dF/F, or where the
    baseline is negative (dF/F would divide by it) F less the baseline. Both models scale each recording to its own
    range, so the two differ only by the slow change of the baseline. ASSUMPTION, as the paper does not say what it
    did with these files: its recording counts for the two models (104 and 25) are met only when they are kept."""
    return rec[c + "dff"] if rec[c + "base_min"] > 0 else rec[c + "df"]


def _load_one(asset):
    return preprocess(read(asset))


def _load_light(asset):
    return preprocess(read(asset), extra=False)


def load_all(workers=12, only=None, light=False):
    """Every recording, streamed and reduced in worker processes (h5py serialises reads within a process)."""
    assets = [a for a in list_assets() if only is None or only(a["path"])]
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn")) as ex:
        return list(ex.map(_load_light if light else _load_one, assets))


# ---------------------------------------------------------------- pupil events

def pupil_events(rec, sign=1, min_speed=0.0, margin=2.0, clean=True, trace="pupil_lp", after=3.0):
    """M2: stretches of rising (sign=1) or falling (sign=-1) lowpassed radius longer than 1 s, wholly in
    quiescence, with at most 15% NaNs, mean speed above min_speed (pixels/s). With clean, events with a NaN within
    margin s of onset are left out (Methods: "Peri-dilation events containing NaNs in the radius trace were
    excluded"). Columns: onset, stop (samples), magnitude, magnitude within 2 s, mean speed (pixels, seconds).
    """
    if "pupil_lp" not in rec:
        return np.zeros((0, 5))
    r, q, nan = rec[trace], quiescent(rec, after=after), np.isnan(rec["pupil_raw"])
    out, m, n = [], int(margin * FS), len(rec["t"])
    for a, z in bouts(np.diff(r) * sign > 0):
        z = min(z, n - 1)
        dur = (z - a) / FS
        if dur <= 1 or not q[a:z + 1].all() or nan[a:z + 1].mean() > 0.15:
            continue
        if a < m or a + m >= n or (clean and nan[a - m:a + m + 1].any()):
            continue
        mag = sign * (r[z] - r[a])
        if mag / dur > min_speed:
            out.append((a, z, mag, (sign * (r[a:a + m + 1] - r[a])).max(), mag / dur))
    return np.array(out).reshape(-1, 5)


# ---------------------------------------------------------------- peri-event traces and measures

def peri(rec, key, times, pre, post):
    """Peri-event traces (events x samples) on the 20 Hz clock, NaN outside the recording. times in seconds."""
    y = rec[key]
    k = np.arange(-int(round(pre * FS)), int(round(post * FS)) + 1)
    i0 = np.round((np.asarray(times, float) - rec["t"][0]) * FS).astype(int)
    idx = i0[:, None] + k[None]
    out = np.where((idx >= 0) & (idx < len(y)), y[np.clip(idx, 0, len(y) - 1)], np.nan)
    return k / FS, out.astype(float)


def zero(k, Y, lo=None):
    """M4: subtract each event's mean over the pre-event window."""
    m = (k < 0) if lo is None else (k < 0) & (k >= lo)
    return Y - Y[:, m].mean(1, keepdims=True)


def rise_time(k, Y, how="a"):
    """O1. a: time of the minimum in the window. b: last upward crossing of the pre-event mean before the
    trace's maximum. c: time of the steepest rise. Y is baseline-subtracted, without NaNs."""
    if how == "a":
        return k[np.argmin(Y, 1)]
    if how == "c":
        return k[np.argmax(np.gradient(Y, axis=1), 1)]
    out = np.full(len(Y), np.nan)
    pk = np.argmax(Y, 1)
    for i, y in enumerate(Y):
        up = np.flatnonzero((y[:pk[i]] < 0) & (y[1:pk[i] + 1] >= 0))
        if len(up):
            out[i] = k[up[-1] + 1]
    return out


_TAUS = np.geomspace(0.05, 1000, 1200)


def decay_tau(k, Y, offset=True, rising="drop"):
    """O3. Least-squares exponential over the first 10 s after offset: A exp(-t/tau) + C, or without C.

    For each tau on a fine grid A and C have a closed form, so the grid gives the global optimum of the fit;
    an optimum on an end of the grid (0.05 or 1000 s) counts as a fit that did not converge (NaN). A fit with a
    negative A describes a trace that rises after offset, not a decay. ASSUMPTION: it is dropped too (the paper does
    not say how such fits were treated); rising="keep" gives the other reading, and rising="only" marks these fits.
    """
    m = (k >= 0) & (k <= 10)
    t, y = k[m], Y[:, m]
    E = np.exp(-t[:, None] / _TAUS[None])
    if offset:
        E, y = E - E.mean(0), y - y.mean(1, keepdims=True)
    proj = y @ E
    j = np.argmax(proj ** 2 / (E ** 2).sum(0), 1)
    tau = _TAUS[j]
    tau[(j == 0) | (j == len(_TAUS) - 1)] = np.nan
    up = proj[np.arange(len(j)), j] < 0
    if rising == "only":
        return up & np.isfinite(tau)
    if rising == "drop":
        tau[up] = np.nan
    return tau


def kw(*groups):
    """M5: Kruskal-Wallis p-value on the groups, NaNs dropped."""
    g = [np.asarray(x, float)[np.isfinite(np.asarray(x, float))] for x in groups]
    return stats.kruskal(*g).pvalue


def pairs(groups):
    n = len(groups)
    return {(i, j): kw(groups[i], groups[j]) for i in range(n) for j in range(i + 1, n)}


def quartile(x):
    """0 to 3, by the quartiles of x."""
    return np.searchsorted(np.percentile(x, [25, 50, 75]), x, side="right")


def sem(Y, axis=0):
    return np.nanstd(Y, axis=axis) / np.sqrt(np.isfinite(Y).sum(axis))


def match_nearest(values, n):
    """O4 (a). values: one array per area. Each event of the smallest group is paired, in turn, with the nearest
    unused event of each other group; the n closest matches (sum of distances) are kept. Index arrays."""
    base = int(np.argmin([len(v) for v in values]))
    used = [np.zeros(len(v), bool) for v in values]
    rows = []
    for i, x in enumerate(values[base]):
        row, cost = [0] * len(values), 0.0
        for g, v in enumerate(values):
            if g == base:
                row[g] = i
                continue
            d = np.where(used[g], np.inf, np.abs(v - x))
            j = int(np.argmin(d))
            used[g][j] = True
            row[g], cost = j, cost + d[j]
        rows.append((cost, row))
    rows.sort(key=lambda r: r[0])
    keep = np.array([r[1] for r in rows[:n]])
    return [keep[:, g] for g in range(len(values))]


def match_bins(values, n, rng, nbins=10):
    """O4 (b). Equal numbers drawn per bin (deciles of the pooled values, a standard choice), to n at most."""
    edges = np.percentile(np.concatenate(values), np.linspace(0, 100, nbins + 1))[1:-1]
    lab = [np.searchsorted(edges, v, side="right") for v in values]
    picks = [[] for _ in values]
    for b in range(nbins):
        m = min((x == b).sum() for x in lab)
        for g, x in enumerate(lab):
            picks[g].append(rng.permutation(np.flatnonzero(x == b))[:m])
    total = sum(len(p) for p in picks[0])
    sub = rng.permutation(total)[:n]
    return [np.concatenate(p)[sub] for p in picks]


def run_table(recs, key="ach_dff", runs="runs", pre=5.0, post=20.0, off_post=15.0):
    """One row per run whose onset window (5 s before) and offset lie in the preprocessed recording.

    Holds the run's speeds and duration, the gaps to its neighbours, and its traces: onset traces less the mean of
    the 5 s before onset (M4); offset traces less the mean of the 5 s before offset, and less the onset baseline,
    as LATER does (get_run_psth). The free-offset fit of tau is the same for both; the fit that decays to zero and
    the "mean dF/F in the last 5 s" of Figure 2E use the onset baseline."""
    rows, on, off, absoff = [], [], [], []
    for i, r in enumerate(recs):
        R = r[runs]
        if not len(R):
            continue
        t = r["t"]
        k, Y = peri(r, key, R[:, 0], pre, post)
        ko, Z = peri(r, key, R[:, 1], 5.0, off_post)
        for j, (a, z) in enumerate(R):
            if a - pre < t[0] or z > t[-1] - 0.1:
                continue
            m = (t >= a) & (t < z)
            sp = r["speed"]
            b = Y[j, k < 0].mean()
            x = r[key][m]
            row = dict(rec=i, session=r["session"], subject=r["subject"], area=r["area"], onset=a, offset=z,
                       duration=z - a, speed=sp[m].mean(), speed_first5=sp[m & (t < a + 5)].mean(),
                       speed_last5=sp[m & (t >= z - 5)].mean(),
                       gap_before=a - (R[j - 1, 1] if j else -np.inf),
                       gap_after=(R[j + 1, 0] if j + 1 < len(R) else np.inf) - z,
                       end_level=r[key][m & (t >= z - 5)].mean() - b,
                       peak_run=x.max() - b, peak_20=Y[j, k >= 0].max() - b if np.isfinite(Y[j]).all() else np.nan,
                       argmax_time=np.nan)
            rows.append(row)
            on.append(Y[j] - b)
            off.append(Z[j] - Z[j, ko < 0].mean())
            absoff.append(Z[j] - b)
    return pd.DataFrame(rows), k, np.array(on), ko, np.array(off), np.array(absoff)


def dilation_table(recs, thr, key="ach_dff", clean=True, keys=None, trace="pupil_lp", after=3.0):
    """One row per dilation in quiescence, with its 2 s traces (baseline-subtracted, M4) for each key.

    thr(rec) is (mm per pixel, minimum speed in mm/s)."""
    keys = keys or [key]
    rows, Y = [], {q: [] for q in keys}
    for i, r in enumerate(recs):
        mm, vmin = thr(r)
        e = pupil_events(r, 1, vmin / mm, clean=clean, trace=trace, after=after)
        if not len(e):
            continue
        for q in keys:
            k, y = peri(r, q, r["t"][e[:, 0].astype(int)], 2.0, 2.0)
            Y[q].append(zero(k, y))
        for a, z, mag, mag2, spd in e:
            rows.append(dict(rec=i, session=r["session"], subject=r["subject"], area=r["area"], onset=a / FS,
                             i0=int(a), i1=int(z), duration=(z - a) / FS, mag=mag * mm, mag2=mag2 * mm,
                             speed=spd * mm))
    return pd.DataFrame(rows), k, {q: np.vstack(Y[q]) for q in keys}


# ---------------------------------------------------------------- coherence and cross-correlation

def _segments(x, y, starts, n, tapers):
    X = np.lib.stride_tricks.sliding_window_view(x, n)[starts]
    Y = np.lib.stride_tricks.sliding_window_view(y, n)[starts]
    X, Y = X - X.mean(1, keepdims=True), Y - Y.mean(1, keepdims=True)
    fx = np.fft.rfft(X[:, None] * tapers[None], axis=-1)
    fy = np.fft.rfft(Y[:, None] * tapers[None], axis=-1)
    return (np.abs(fx) ** 2), (np.abs(fy) ** 2), fx * np.conj(fy)


def coherence(x, y, keep=None, n=1200, overlap=1100, nw=4, min_segments=1):
    """Methods, Coherence and cross-correlation: 1 min DPSS window (the first taper of half-bandwidth 4), overlap
    1,100 samples, averaged over windows. keep: windows must lie wholly inside it. Returns f, coherence, windows."""
    starts = np.arange(0, len(x) - n + 1, n - overlap)
    if keep is not None:
        c = np.r_[0, np.cumsum(keep)]
        starts = starts[(c[starts + n] - c[starts]) == n]
    f = np.fft.rfftfreq(n, 1 / FS)
    if len(starts) < min_segments:
        return f, np.full(len(f), np.nan), len(starts)
    a, b, c = _segments(x, y, starts, n, signal.windows.dpss(n, nw)[None])
    return f, np.abs(c.mean((0, 1))) ** 2 / (a.mean((0, 1)) * b.mean((0, 1))), len(starts)


def coherence_matched(x, y, keep, joined=False, n=1200, overlap=1100, nw=4, min_segments=1, shifts=40):
    """Coherence of the full recording from as many windows as its quiescence gives. With few windows the estimate is
    biased upwards (1 for a single window), so full scans and quiescence are compared at the same number of windows in
    the same arrangement: the windows wholly inside keep (or, joined, as many consecutive windows as the joined
    samples give) are moved round the recording in 40 even steps, and the coherences averaged."""
    step = n - overlap
    starts = np.arange(0, len(x) - n + 1, step)
    if joined:
        idx = np.arange(max((keep.sum() - n) // step + 1, 0))
    else:
        c = np.r_[0, np.cumsum(keep)]
        idx = np.flatnonzero((c[starts + n] - c[starts]) == n)
    f = np.fft.rfftfreq(n, 1 / FS)
    if len(idx) < min_segments:
        return f, np.full(len(f), np.nan), len(idx)
    a, b, c = [z[:, 0] for z in _segments(x, y, starts, n, signal.windows.dpss(n, nw)[None])]
    out = []
    for s in np.unique(np.linspace(0, len(starts), shifts, endpoint=False).astype(int)):
        i = (idx + s) % len(starts)
        out.append(np.abs(c[i].mean(0)) ** 2 / (a[i].mean(0) * b[i].mean(0)))
    return f, np.mean(out, 0), len(idx)


def event_coherence(x, y, centres, n, nw=4):
    """Coherence of one window per centre (samples), averaged over the 2 nw - 1 DPSS tapers."""
    st = np.asarray(centres) - n // 2
    good = (st >= 0) & (st + n <= len(x))
    out = np.full((len(st), n // 2 + 1), np.nan)
    if good.any():
        a, b, c = _segments(x, y, st[good], n, signal.windows.dpss(n, nw, 2 * nw - 1))
        out[good] = np.abs(c.mean(1)) ** 2 / (a.mean(1) * b.mean(1))
    return np.fft.rfftfreq(n, 1 / FS), out


def crosscorr(radius, fluo, maxlag=2.0):
    """Methods: both normalized, peak within 2 s of zero lag. A negative lag means fluorescence leads."""
    a = (radius - radius.mean()) / (radius.std() * len(radius))
    b = (fluo - fluo.mean()) / fluo.std()
    L = int(maxlag * FS)
    lags = np.arange(-L, L + 1)
    n = len(a)
    c = np.array([np.dot(a[max(0, -l):n - max(0, l)], b[max(0, l):n - max(0, -l)]) for l in lags])
    return lags / FS, c


# ---------------------------------------------------------------- axon spikes and the axon-to-ACh model

def nnd(x):
    """The spike trace of the non-negative deconvolution (Methods, reference 55), OASIS with its defaults: an AR(1)
    decay, noise and baseline estimated from the trace, L1 penalty."""
    from oasis.functions import deconvolve
    return deconvolve(np.asarray(x, float), penalty=1)[1]


def axon_model(p, ax, fs):
    """Methods, Axonal to ACh predictive modeling, without the scale A. p: theta, sigma, tau_r, tau_d."""
    th, sg, tr, td = p
    s = 1 / (1 + np.exp(np.clip(-(ax - th) / sg, -60, 60)))
    t = np.arange(int(80 * fs)) / fs
    rel = (1 - np.exp(-t / tr)) * np.exp(-t / td)
    off = np.exp(-t / TAU_SENSOR)
    n = len(ax) + 2 * len(t)
    n = 2 ** int(np.ceil(np.log2(n)))
    K = np.fft.rfft(rel / rel.sum(), n) * np.fft.rfft(off / off.sum(), n)
    return np.fft.irfft(np.fft.rfft(s, n) * K, n)[:len(ax)]


BOUNDS = ((0.0, 1.0), (0.01, 1.0), (1e-3, 5.0), (0.1, 60.0))
STARTS = [(th, sg, 0.01, td) for th in (0.2, 0.5, 0.8) for sg in (0.05, 0.2) for td in (2.0, 12.0)]


def fit_axon_model(ax, ach, scale="minmax", step=2, bounds=BOUNDS):
    """The five parameters by bounded quasi-Newton search (150 iterations, as the Methods), several starts, lowest
    RMSE kept. A has a closed form given the others. Fitted at 10 Hz (every second sample; both are lowpassed at 1 Hz)."""
    from scipy.optimize import minimize
    ax, ach, fs = np.asarray(ax, float)[::step], np.asarray(ach, float)[::step], FS / step
    ax = (ax - ax.min()) / np.ptp(ax) if scale == "minmax" else ax / ax.max()
    sd = ach.std()

    def predict(p):
        m = axon_model(p, ax, fs)
        return m * max(m @ ach / (m @ m + 1e-12), 0)

    lo, hi = np.array(bounds).T
    f = lambda u: np.sqrt(np.mean((predict(lo + u * (hi - lo)) - ach) ** 2)) / sd
    best = min((minimize(f, (np.array(s) - lo) / (hi - lo), method="L-BFGS-B", bounds=[(0, 1)] * 4,
                         options=dict(maxiter=150, eps=1e-4)) for s in STARTS), key=lambda r: r.fun)
    p = lo + best.x * (hi - lo)
    y = predict(p)
    return dict(theta=p[0], sigma=p[1], tau_r=p[2], tau_d=p[3], rmse=best.fun * sd, r=np.corrcoef(y, ach)[0, 1],
                at_bound=bool(((best.x < 1e-3) | (best.x > 1 - 1e-3))[[0, 1, 3]].any()))


def _fit_job(a):
    return fit_axon_model(*a)


def pmap(fn, jobs, workers=4):
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn")) as ex:
        return list(ex.map(fn, jobs))


# ---------------------------------------------------------------- pupil scale (an assumption)

def rig(rec):
    """The files group by the size of the pupil in pixels: the 2024 recordings of mice 16 to 34449, the
    multi-field scans, and the single-field scans of 2022 with the axon scans."""
    if rec["strain"] is None:
        return "single field, 2024"
    return "multi-field" if "field" in rec["planes"][0][0] else "single field, 2022"


def pupil_scales(recs, largest_mm=1.1):
    """mm per pixel for each group. ASSUMPTION: the files give the radius in pixels and not the eyelid distance
    (2.757 mm, Methods, Locomotion and pupillometry) that the paper converts it with. One scale per group is
    assumed (the camera had a fixed telecentric lens, same passage), and the largest radius of a group (99th
    percentile of a recording) is taken as a fully dilated mouse pupil, about 1.1 mm in radius. The notebook compares
    the event counts under several minimum speeds with the paper's, as the scale and the stated speed act together."""
    top = {}
    for r in recs:
        if "pupil_lp" in r:
            top.setdefault(rig(r), []).append(np.nanpercentile(r["pupil_raw"], 99))
    return {g: largest_mm / max(v) for g, v in top.items()}
