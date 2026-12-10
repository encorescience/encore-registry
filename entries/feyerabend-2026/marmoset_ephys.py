"""Loading and electrophysiological features for the marmoset patch-clamp data of dandiset 001776.

Feyerabend, Pommer et al. (2026), "Intrinsic neuronal diversity as a substrate for cortical area
specialization in primate vision", Nature Communications, doi:10.1038/s41467-026-73734-5.

Each NWB file holds one cell: current-clamp sweeps (`acquisition/Sweep_*`) with their stimuli
(`stimulus/presentation/Sweep_*`), an IntracellularRecordingsTable whose `protocol_type` marks the
long pulse sweeps ("LP"), the recorded area in the electrode's `location` (PFC or V1), histology in
`processing/misc/histology` (SomaLayerLoc, DendriticType, PyrID) and, for some cells, a
reconstruction in `processing/morphology/SWC`. Files are fetched from the archive at the pinned
version into memory, one at a time per worker, and reduced to features; nothing is written to disk.

Where the parameters come from:

- The features follow the paper's feature-extraction code, MATFX
  (https://github.com/mfeyerab/MATFX at commit b825115519819d559fd941ffe24e8b7a54cff964), as the
  claims file's opening comment directs ("Features (Supplementary Table 2, MATFX LPsummary.m)").
  The parameters are those of its Example_loadParams.m: spike detection at -15 mV, runs shorter
  than 0.125 ms and intervals under 1 ms dropped, threshold at 10% of the maximal dV/dt in the
  2 ms before the peak (dV/dt low-passed at 10 kHz), spikes with peak minus threshold of 5 mV or
  less dropped; highest deflection in the first 0.2 s of the pulse; tau from the sweep with the
  least negative current whose fit has R2 > 0.85 and a deflection between -11 and -2 mV; sag at
  the least negative sweep deflecting by more than 11 mV (subThresFeatures.m, LPsummary.m);
  Rin from the three smallest steps with |I| between 9 and 55 pA and I < 11 pA whose
  deflection lies between -11 and 5.5 mV (getRin.m); rheobase, hero sweep, ISIs, binned
  adaptation ratios and fI-slope as in LPsummary.m and getAPTrainParams.m.
- Sweep quality control follows the criteria of the Methods ("Analysis of electrophysiological
  features"): a long pulse sweep fails when the potential in the pre- or poststimulus window has
  a root-mean-square deviation of 0.65 mV or more, when the two windows differ by more than
  2.5 mV, when the prestimulus potential is above -52.5 mV, or when it deviates by more than 6 mV
  from the median prestimulus potential of the passing sweeps. The windows (375 ms, the
  poststimulus one 4.75 s after the pulse) and the low-pass filter applied before the
  root-mean-square are MATFX's (Example_loadParams.m, lowPassFilt.m). Criterion 5, manual curation
  of the test pulse, cannot be repeated. The dataset holds only cells that passed the paper's QC.
- The exponential fit for tau is a single exponential with an offset (the paper's code fits
  MATLAB's exp1 and falls back on a constrained exp2, which includes this form); tau is the time
  at which the fit has covered 63% of its change from pulse onset to the highest deflection, as
  in subThresFeatures.m, fitted to the low-passed trace. This is a stated simplification.
  Supplementary Table 2 defines tau as the maximum over the hyperpolarizing steps deflecting 2 to
  11 mV, at 66%; MATFX (LPsummary.m) takes the least negative such step, at 63%. The paper's
  per-cell values in the Source Data follow the code (notebook, cell "feature definitions"), so
  `tau` is the code's reading, an assumption; `tau_max66` is Supplementary Table 2's, a variant.
- Vm (Supplementary Table 2: "Mean of all sweep baseline membrane potentials across all
  sweeps"): `Vrest` is the mean prestimulus potential of the long pulse sweeps that pass QC, which
  the Source Data's per-cell values follow most closely (an assumption); `Vrest_all` (all long
  pulse sweeps) and `Vrest_all_protocols` (every sweep of the file) are the variants.
- Burst index, Methods: 1 minus the first ISI over the mean of the remaining ISIs of the hero
  sweep (`burst`); MATFX halves the first ISI (`burst_code`), kept as the claims file's variant.
  `burst_mean_to_hero`, the mean of the Methods burst index over the passing sweeps up to the
  hero sweep, is in no source; it is computed only to show how the Source Data's per-cell
  values were formed.
- Morphology from the SWC table: total length and terminal points per SWC type (2 axon, 3 basal,
  4 apical), surface as the lateral area of frusta between nodes (an assumption named in the
  claims file); path distances from the soma along the tree.
"""

from __future__ import annotations

import hashlib
import io
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import pandas as pd
import requests
from scipy.optimize import curve_fit
from scipy.signal import butter, buttord, sosfiltfilt

DANDISET_ID = "001776"
DANDISET_VERSION = "0.261007.1914"
API = "https://api.dandiarchive.org/api"

# The paper's Source Data file (Nature Communications, Supplementary Information of
# doi:10.1038/s41467-026-73734-5); fixed by its checksum.
SOURCE_DATA_URL = ("https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-73734-5/"
                   "MediaObjects/41467_2026_73734_MOESM4_ESM.xlsx")
SOURCE_DATA_SHA256 = "d40697610fd50dc2f1db93a5997b549ded0778e65f04b44e4b2b248dd8a4ed0d"

# MATFX Example_loadParams.m
THRESHOLD_V = -15.0
THRES_HF_NOISE_MS = 0.125
MIN_ISI_MS = 1.0
PCENT_MAX_DVDT = 0.1
ABS_DVDT = 2.9
MAX_DIFF_THRES_PEAK_MS = 2.0
MIN_HEIGHT_MV = 5.0
WIN_HD_S = 0.2
GF = 0.85
MAX_DEFL = -11.0
RMSE_LT = 0.65
QC_WIND_S = 0.375
QC_RECOV_S = 4.75
MAX_SWP_BASELINE = -52.5
MAX_DIFF_BEGIN_END = 2.5
BW_SWEEP_MAX = 6.0


def list_assets():
    """Paths and asset ids of the pinned version."""
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000"
    out = []
    while url:
        page = requests.get(url, timeout=60).json()
        out += [{"path": a["path"], "asset_id": a["asset_id"], "size": a["size"]} for a in page["results"]]
        url = page.get("next")
    return out


def version_info():
    return requests.get(f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/info/", timeout=60).json()


def open_asset(asset_id):
    """The NWB file read whole into memory (not to disk) and opened with h5py."""
    for attempt in range(4):
        try:
            r = requests.get(f"{API}/assets/{asset_id}/download/", timeout=600)
            r.raise_for_status()
            return h5py.File(io.BytesIO(r.content), "r")
        except (requests.RequestException, OSError):
            if attempt == 3:
                raise


def _s(ds):
    x = ds[()]
    if isinstance(x, np.ndarray):
        x = x.ravel()[0] if x.size else None
    return x.decode() if isinstance(x, bytes) else x


def metadata(f):
    """Subject, area, histology, device and protocol counts of one file."""
    d = {}
    el = [k for k in f["general/intracellular_ephys"] if k != "intracellular_recordings"]
    e = f["general/intracellular_ephys"][el[0]]
    for k in ("cell_id", "location", "initial_access_resistance", "slice"):
        if k in e:
            d[k] = _s(e[k])
    for k in ("subject_id", "sex", "age", "species"):
        d[k] = _s(f["general/subject"][k])
    h = f["processing/misc/histology"]
    for k in ("SomaLayerLoc", "DendriticType", "PyrID"):
        d[k] = _s(h[k]) if k in h else None
    d["amplifier"] = f["general/devices/Amplifier"].attrs.get("description") if "Amplifier" in f["general/devices"] else None
    d["institution"] = _s(f["general/institution"])
    d["session_start"] = _s(f["session_start_time"])
    d["identifier"] = _s(f["identifier"])
    proto = [p.decode().strip() for p in f["general/intracellular_ephys/intracellular_recordings/protocol_type"][:]]
    d["n_sweeps"] = len(proto)
    d["n_LP"] = sum(p == "LP" for p in proto)
    d["has_swc"] = "morphology" in f["processing"] and "SWC" in f["processing/morphology"]
    return d


# ----------------------------------------------------------------------------------------------
# sweeps

def long_pulse_sweeps(f):
    """Each long pulse sweep: voltage in mV, current amplitude in pA, rate, pulse on and off."""
    ic = f["general/intracellular_ephys/intracellular_recordings"]
    proto = [p.decode().strip() for p in ic["protocol_type"][:]]
    resp = ic["responses/response"][:]
    stim = ic["stimuli/stimulus"][:]
    amps = ic["stimuli/current_amplitude"][:]
    out = []
    for row, p in enumerate(proto):
        if p != "LP":
            continue
        rs = f[resp[row]["timeseries"]]
        ss = f[stim[row]["timeseries"]]
        # the table's idx_start and count mark the pulse within the series (MATFX: StimOn)
        on, n = int(resp[row]["idx_start"]), int(resp[row]["count"])
        conv = float(rs["data"].attrs.get("conversion", 1.0))
        off = float(rs["data"].attrs.get("offset", 0.0))
        v = rs["data"][:] * conv + off
        unit = rs["data"].attrs.get("unit", "volts")
        if isinstance(unit, bytes):
            unit = unit.decode()
        if unit.lower().startswith("volt"):
            v = v * 1000.0
        sconv = float(ss["data"].attrs.get("conversion", 1.0))
        cur_all = ss["data"][:] * sconv * 1e12  # amperes to pA
        cur = cur_all[on:on + n]
        base_cur = float(np.median(cur_all[max(0, on - int(0.1 * float(ss["starting_time"].attrs["rate"]))):on])) if on > 0 else 0.0
        rate = float(rs["starting_time"].attrs["rate"])
        offi = on + n
        if on <= 0 or n <= 0 or offi > len(v):
            on, offi = None, None
        out.append({"name": rs.name.split("/")[-1], "row": row, "amp": float(amps[row]), "v": v,
                    "rate": rate, "on": on, "off": offi,
                    "stim_amp": float(np.median(cur)) - base_cur if len(cur) else np.nan, "stim_base": base_cur,
                    "bias": float(rs["bias_current"][()]) if "bias_current" in rs else np.nan})
    return out


_LP = {}


def lowpass(x, rate):
    """MATFX utilities/lowPassFilt.m: Butterworth low-pass, passband 7.5 kHz, stopband 8.5 kHz,
    1 dB ripple, 60 dB attenuation, applied forwards and backwards; skipped where the stopband
    is above the Nyquist frequency."""
    if 8500 >= rate / 2:
        return x
    if rate not in _LP:
        n, wn = buttord(7500, 8500, 1, 60, fs=rate)
        _LP[rate] = butter(n, wn, fs=rate, output="sos")
    return sosfiltfilt(_LP[rate], x)


def _rmse(x):
    return float(np.sqrt(np.mean((x - x.mean()) ** 2)))


def sweep_qc(sw):
    """Pre- and poststimulus potential and noise of a sweep (MATFX SweepwiseQC.m windows)."""
    v, r, on, off = sw["v"], sw["rate"], sw["on"], sw["off"]
    pre = v[max(0, on - int(QC_WIND_S * r)):on]
    a = off + int(QC_RECOV_S * r)
    post = v[a:a + int(QC_WIND_S * r)]
    if len(post) < int(0.25 * r):
        post = v[-int(QC_WIND_S * r):]
    return float(np.mean(pre)), float(np.mean(post)), _rmse(lowpass(pre, r)), _rmse(lowpass(post, r))


# ----------------------------------------------------------------------------------------------
# spikes

def detect_spikes(v, rate, on, off):
    """Spikes of one sweep, MATFX processSpikes.m, int4APs.m, estimatePeak.m, getSpikeParameter.m."""
    dt_ms = 1000.0 / rate
    seg_end = min(len(v), off + int(round(rate * 0.005)))
    above = np.flatnonzero(v[on:seg_end] >= THRESHOLD_V) + on
    if above.size == 0:
        return []
    brk = np.flatnonzero(np.diff(above) != 1)
    starts = np.r_[0, brk + 1]
    stops = np.r_[brk + 1, above.size]
    runs = [(above[a], above[b - 1]) for a, b in zip(starts, stops) if (b - a) > THRES_HF_NOISE_MS / dt_ms]
    keep = []
    for k, run in enumerate(runs):
        if keep and (run[0] - keep[-1][0]) < MIN_ISI_MS / dt_ms:
            continue
        keep.append(run)
    if not keep:
        return []
    if rate > 20000:
        sos = butter(4, 10000, fs=rate, output="sos")
        dvdt = sosfiltfilt(sos, np.diff(v)) / dt_ms
    else:
        dvdt = np.diff(v) / dt_ms
    n_back = int(MAX_DIFF_THRES_PEAK_MS / dt_ms)
    win_trough = int(15 * rate / 1000)
    peaks = [a + int(np.argmax(v[a:b + 1])) for a, b in keep]
    sp = []
    for i, pk in enumerate(peaks):
        lo = max(0, pk - n_back)
        seg = dvdt[lo:pk + 1]
        if seg.size == 0:
            continue
        imax = lo + int(np.argmax(seg))
        maxd = dvdt[imax]
        vec = dvdt[lo:imax + 1]
        th_t = None
        for crit in (PCENT_MAX_DVDT * maxd, ABS_DVDT, 5.0):
            idx = np.flatnonzero(vec < crit)
            if idx.size:
                th_t = lo + int(idx[-1])
                break
        if th_t is None:
            continue
        thr, peak = v[th_t], v[pk]
        if peak - thr <= MIN_HEIGHT_MV:
            continue
        tr_end = min(len(v), pk + win_trough + 1)
        tr_t = pk + int(np.argmin(v[pk:tr_end]))
        half = peak - (peak - thr) / 2
        up = np.flatnonzero(v[th_t:pk + 1] < half)
        dn = np.flatnonzero(v[pk:tr_t + 1] < half)
        # MATFX: both half-height times are the sample after the crossing
        width = (pk + dn[0] - th_t - up[-1]) * dt_ms if (up.size and dn.size) else np.nan
        ft_end = min(len(v), pk + int(5 / dt_ms) + 1)
        nxt = peaks[i + 1] if i + 1 < len(peaks) else min(len(v), off + int(5 / dt_ms))
        sp.append({"peak_t": pk, "thr_t": th_t, "thr": thr, "peak": peak, "height": peak - thr,
                   "width": width, "fast_trough": float(np.min(v[pk:ft_end])),
                   "slow_trough": float(np.min(v[pk:max(nxt, pk + 1) + 1])),
                   "trough": float(v[tr_t])})
    return sp


# ----------------------------------------------------------------------------------------------
# subthreshold

def _exp_off(x, a, tau, c):
    return a * np.exp(-x / tau) + c


def subthreshold(sw):
    """Highest deflection, steady state, sag, sag ratio and tau of a sweep without spikes."""
    v, r, on, off, amp = sw["v"], sw["rate"], sw["on"], sw["off"], sw["amp"]
    base = float(np.mean(v[:on]))
    win = v[on:on + int(WIN_HD_S * r) + 1]
    k = int(np.argmax(win)) if amp > 0 else int(np.argmin(win))
    vm_hd = float(win[k])
    defl = vm_hd - base
    # tau
    tau, tau66, gof = np.nan, np.nan, np.nan
    y = v[on:on + k + 1]
    if y.size >= 4:
        if y.size > 153:
            y = lowpass(y, r)
        x = np.arange(y.size, dtype=float)
        try:
            p, _ = curve_fit(_exp_off, x, y, p0=(y[0] - y[-1], max(2.0, y.size / 3), y[-1]), maxfev=4000)
            fit = _exp_off(x, *p)
            ssr = np.sum((y - fit) ** 2)
            sst = np.sum((y - y.mean()) ** 2)
            gof = 1 - ssr / sst if sst > 0 else np.nan
            taus = {}
            for frac in (0.63, 0.66):
                temp = frac * abs(fit[0] - fit[-1])
                cross = np.flatnonzero(fit < fit[0] - temp) if amp < 0 else np.flatnonzero(fit > fit[0] + temp)
                taus[frac] = round((cross[0] + 1) * 1000.0 / r, 3) if cross.size else np.nan
            tau, tau66 = taus[0.63], taus[0.66]
        except (RuntimeError, ValueError):
            pass
    # steady state over sliding windows in the last 0.5 s of the pulse
    means, rms = [], []
    for w in range(1, 21):
        a = off - int(round((0.075 + 0.025 * w) * r))
        b = off - int(round(0.025 * w * r))
        seg = v[a:b]
        means.append(seg.mean())
        rms.append(np.sqrt(np.mean((seg - seg.mean()) ** 2)))
    rms = np.array(rms)
    ss = float(means[int(np.flatnonzero(rms == rms.min())[-1])]) if (np.all(rms > 0) and rms.min() < 0.75 * RMSE_LT) else np.nan
    sag = abs(ss - vm_hd)
    sag_ratio = (vm_hd - base) / (ss - base) if np.isfinite(ss) and ss != base else np.nan
    return {"name": sw["name"], "amp": amp, "base": base, "vm_hd": vm_hd, "defl": defl, "tau": tau,
            "tau66": tau66, "gof": gof, "ss": ss, "sag": sag, "sag_ratio": sag_ratio}


def rin(sub, passed):
    """RinHD and RinSS in MOhm, MATFX getRin.m."""
    if sub.empty:
        return np.nan, np.nan
    s = sub[sub.name.isin(passed) & (sub.amp < 11) & (sub.amp != 0)].copy()
    if s.empty:
        return np.nan, np.nan
    s["SS"] = np.where(s.amp < 0, s.defl + s.sag, s.defl - s.sag)
    g = s.groupby(np.round(s.amp)).agg(HD=("defl", "mean"), SS=("SS", "mean")).reset_index()
    g = g.rename(columns={"amp": "X"})
    bad = (g.X > 11) | (g.X.abs() < 9) | (g.X.abs() > 55) | (g.HD < MAX_DEFL) | (g.HD > abs(MAX_DEFL) / 2)
    t = g[~bad]
    def slope(x, y):
        return round(np.polyfit(x, y, 1)[0] * 1000, 1)
    if len(t) > 2:
        o = t.iloc[np.argsort(t.X.abs().values, kind="stable")[:3]]
        tss = t[t.SS.notna()]
        oss = tss.iloc[np.argsort(tss.X.abs().values, kind="stable")[:3]]
        rss = slope(oss.X, oss.SS) if len(oss) >= 2 else np.nan
        return slope(o.X, o.HD), rss
    if len(t) > 0:
        x = np.r_[t.X.values, 0]
        hd = np.r_[t.HD.values, 0]
        ss = np.r_[t.SS.values, 0]
        ok = np.isfinite(ss)
        return slope(x, hd), (slope(x[ok], ss[ok]) if ok.sum() >= 2 else np.nan)
    k = int(np.argmin(np.abs(g.X.values)))
    x = np.r_[g.X.values[k], 0]
    rss = slope(x, np.r_[g.SS.values[k], 0]) if np.isfinite(g.SS.values[k]) else np.nan
    return slope(x, np.r_[g.HD.values[k], 0]), rss


# ----------------------------------------------------------------------------------------------
# features of one cell

def _prctile(x, q):
    return float(np.percentile(x, q, method="hazen"))  # MATLAB prctile


def _robust_slope(x, y):
    import statsmodels.api as sm
    X = sm.add_constant(np.asarray(x, float))
    try:
        return float(sm.RLM(np.asarray(y, float), X, M=sm.robust.norms.TukeyBiweight(4.685)).fit().params[1])
    except Exception:
        return np.nan


def cell_features(sweeps):
    """Features of one cell from its long pulse sweeps (LPsummary.m)."""
    feats = {}
    rows = []
    for sw in sweeps:
        if sw["on"] is None or sw["off"] - sw["on"] < 0.5 * sw["rate"]:
            continue
        pre, post, rms_pre, rms_post = sweep_qc(sw)
        rows.append({"name": sw["name"], "amp": round(sw["amp"]), "pre": pre, "post": post,
                     "rms": max(rms_pre, rms_post), "sw": sw})
    feats["n_LP_with_pulse"] = len(rows)
    if not rows:
        return feats, None
    for r in rows:
        r["pass"] = (r["rms"] < RMSE_LT and r["pre"] < MAX_SWP_BASELINE
                     and abs(r["pre"] - r["post"]) < MAX_DIFF_BEGIN_END)
    if any(r["pass"] for r in rows):
        target = np.median([r["pre"] for r in rows if r["pass"]])
        for r in rows:
            r["pass"] = r["pass"] and abs(r["pre"] - target) <= BW_SWEEP_MAX
    feats["n_LP_fail_rms"] = sum(r["rms"] >= RMSE_LT for r in rows)
    passed = [r for r in rows if r["pass"]]
    feats["n_LP_pass"] = len(passed)
    if not passed:
        return feats, None
    # Vrest over the passing long pulse sweeps (main), and over all long pulse sweeps (variant)
    feats["Vrest"] = round(float(np.mean([r["pre"] for r in passed])), 2)
    feats["Vrest_all"] = round(float(np.mean([r["pre"] for r in rows])), 2)
    sub, supra_all = [], []
    for r in rows:
        sw = r["sw"]
        # runPipeline.m looks for spikes on depolarizing steps only
        sp = detect_spikes(sw["v"], sw["rate"], sw["on"], sw["off"]) if sw["amp"] > 0 else []
        r["spikes"] = sp
        if sp:
            supra_all.append(r)
        else:
            sub.append(subthreshold(sw))
    # runPipeline.m keeps the spike trains of all suprathreshold sweeps; LPsummary.m pools their
    # ISIs and bins without regard to QC, and takes rates, rheobase and hero sweep from passing ones
    supra = [r for r in supra_all if r["pass"]]
    for r in supra_all:
        t = np.array([s_["thr_t"] for s_ in r["spikes"]], float)
        r["isi"] = np.abs(np.diff(t)) * 1000 / r["sw"]["rate"] if len(t) >= 2 else np.array([])
    sub = pd.DataFrame(sub)
    passed_names = {r["name"] for r in passed}
    feats["RinHD"], feats["RinSS"] = rin(sub, passed_names)
    if not sub.empty:
        sp_ = sub[sub.name.isin(passed_names)]
        ok = (sp_.gof > GF) & (sp_.amp < 0) & (sp_.defl > MAX_DEFL) & (sp_.defl < -2)
        if ok.any():
            amax = sp_.amp[ok].max()
            # main: the least negative qualifying step at 63% (subThresFeatures.m, LPsummary.m)
            feats["tau"] = round(float(sp_.tau[sp_.amp == amax].mean()), 2)
            # Supplementary Table 2: the maximum over the qualifying steps at 66% (variant)
            feats["tau_max66"] = round(float(sp_.tau66[ok].max()), 2)
        # sag sweep
        cand = sp_[(sp_.amp < 0) & (sp_.defl < MAX_DEFL)]
        pick = None
        if len(cand) > 1:
            pick = cand.loc[cand.amp.idxmax()]
        else:
            flag = (np.round(sub.amp) != 0) & sub.name.isin(passed_names)
            k = int(np.flatnonzero(~flag.values)[0]) if (~flag).any() else 0
            if sub.amp.iloc[k] <= 0:
                pick = sub.iloc[k]
        if pick is not None:
            feats["sagAmp"] = pick.amp
            feats["sag"] = round(pick.sag, 2)
            feats["sagRat"] = round(pick.sag_ratio, 2)
    # suprathreshold
    if not supra:
        return feats, None
    rates = np.array([len(r["spikes"]) for r in supra], float)
    I = np.array([r["amp"] for r in supra], float)
    feats["maxRt"] = rates.max()
    isis_all = []
    bins = []
    for r in supra_all:
        t = np.array([s_["thr_t"] for s_ in r["spikes"]], float)
        sr = r["sw"]["rate"]
        rel = t - r["sw"]["on"]
        bins.append([np.sum((sr / 13 * (b - 1) < rel) & (rel <= sr / 13 * b)) for b in range(1, 14)])
        isis_all += list(r["isi"])
    isis_all = np.array(isis_all)
    if len(isis_all) > 7 and 1000 / np.median(isis_all) > 2:
        inst = 1000 / isis_all
        feats["medInstaRt"] = round(1000 / np.median(isis_all), 2)
        feats["DFR_P90"] = round(_prctile(inst, 90), 2)
        feats["DFR_P10"] = round(_prctile(inst, 10), 2)
        feats["DFR_IQR"] = round(_prctile(inst, 75) - _prctile(inst, 25), 2)
    bins = np.array(bins)
    max_last = int(np.flatnonzero(rates == rates.max())[-1])
    b1 = bins[:max_last + 1, 0].sum()
    feats["AdaRatB1B2"] = round(bins[:max_last + 1, 1].sum() / b1, 2) if b1 else np.nan
    last = 0
    for c in range(12, -1, -1):
        last = bins[:max_last + 1, c].sum()
        if last:
            break
    feats["AdaRatB1BLast"] = round(last / b1, 2) if b1 else np.nan
    order = np.argsort(I, kind="stable")
    Io, Ro = I[order], rates[order]
    mfirst = int(np.flatnonzero(Ro == Ro.max())[0])
    if mfirst + 1 > 2:
        feats["fIslope"] = round(_robust_slope(Io[:mfirst + 1], Ro[:mfirst + 1]), 3)
    # rheobase sweep (LPsummary.m)
    med = np.median(rates)
    cand = list(np.flatnonzero((rates <= med) & (I <= I.max() / 2)))
    if cand and len(np.unique(rates[cand])) > 1:
        k = int(np.argmax(rates[cand]))
        m = rates[cand][k]
        while m > 1 and np.any(I[rates < m] < I[rates == m].min()):
            del cand[k]
            k = int(np.argmax(rates[cand]))
            m = rates[cand][k]
        ridx = cand[0]
    elif len(rates) == 1:
        ridx = 0
    elif cand:
        ridx = cand[int(np.argmin(I[cand]))]
    else:
        ridx = int(np.argmin(I))
    feats["Rheo"] = round(float(I[rates == rates[ridx]].min()))
    feats["rheoRt"] = rates[ridx]
    rs = supra[ridx]
    s0 = rs["spikes"][0]
    # MATFX indexes samples from 1 and the table's onset from 0, hence the added sample
    feats["lat"] = round((s0["thr_t"] + 1 - rs["sw"]["on"]) * 1000 / rs["sw"]["rate"], 2)
    feats["widTP_LP"] = round(s0["width"], 2)
    feats["thresLP"] = round(s0["thr"], 2)
    feats["peakLP"] = round(s0["peak"], 2)
    feats["htTP_LP"] = round(s0["height"], 2)
    feats["fTrghLP"] = round(s0["fast_trough"], 2)
    feats["sTrghLP"] = round(s0["slow_trough"], 2)
    feats["rheo_sweep_n_spikes"] = len(rs["spikes"])
    feats["rheo_sweep_isi"] = list(np.round(rs["isi"], 3))
    # hero sweep
    if len(rates) > 3 and np.any(rates > 1) and rates.max() > 2:
        mp = int(np.argmax(rates))
        rr = rates[:mp + 1]
        if feats["rheoRt"] < 10:
            tr = rr - rr.min()
            pos = int(np.argmin(np.abs(tr - 0.5 * tr.max())))
        else:
            pos = int(np.argmin(np.abs(rr - 0.65 * (rr.max() - rr.min()))))
    elif rates.max() == 2:
        pos = int(np.flatnonzero(rates == 2)[0])
    else:
        pos = int(np.argmin(np.abs(I - (I.min() + 0.6 * (I.max() - I.min())))))
    h = supra[pos]
    isi = h["isi"]
    feats["HeroAmp"] = I[pos]
    feats["HeroRt"] = rates[pos]
    feats["heroLat"] = round((h["spikes"][0]["thr_t"] + 1 - h["sw"]["on"]) * 1000 / h["sw"]["rate"], 2)
    if len(isi) > 1:
        feats["burst"] = round(1 - isi[0] / isi[1:].mean(), 3)
        feats["burst_code"] = round(1 - (isi[0] / 2) / isi[1:].mean(), 3)
    if len(isi) >= 3:
        numer = (isi[1:] - isi[:-1]) / (isi[1:] + isi[:-1])
        feats["AdaIdx"] = float(numer[1:].sum() / (len(isi) - 2))
    # not in MATFX: the mean burst index of the passing sweeps up to the hero sweep, a diagnostic
    # of the Source Data's per-cell burst indices
    sb = [1 - r["isi"][0] / r["isi"][1:].mean() for r in supra[:pos + 1] if len(r["isi"]) > 1]
    feats["burst_mean_to_hero"] = round(float(np.mean(sb)), 3) if sb else np.nan
    feats["supra_amps"] = list(I)
    feats["supra_bursts"] = [round(1 - r["isi"][0] / r["isi"][1:].mean(), 3) if len(r["isi"]) > 1 else np.nan for r in supra]
    feats["hero_pos"] = pos
    return feats, None


def swc_measures(f):
    """Lengths, endings, surfaces and path lengths from the SWC table, per SWC type."""
    g = f["processing/morphology/SWC"]
    t = pd.DataFrame({k: g[k][:] for k in ("Index", "Type", "X", "Y", "Z", "Radius", "Parent")})
    t = t.set_index("Index")
    par = t.Parent.values
    has_par = np.isin(par, t.index.values)
    pidx = t.index.get_indexer(np.where(has_par, par, t.index.values[0]))
    xyz = t[["X", "Y", "Z"]].values
    seg = np.where(has_par, np.linalg.norm(xyz - xyz[pidx], axis=1), 0.0)
    r1, r2 = t.Radius.values, t.Radius.values[pidx]
    surf = np.where(has_par, np.pi * (r1 + r2) * np.sqrt(seg ** 2 + (r1 - r2) ** 2), 0.0)
    children = pd.Series(par[has_par]).value_counts()
    nchild = children.reindex(t.index.values, fill_value=0).values
    # path distance from the root
    order = np.argsort(t.index.values)
    path = np.zeros(len(t))
    idx_of = {v: i for i, v in enumerate(t.index.values)}
    for i in order:
        p = par[i]
        if p in idx_of:
            path[i] = path[idx_of[p]] + seg[i]
    out = {"n_nodes": len(t), "types": sorted(set(int(x) for x in t.Type.unique())),
           "swc_columns": sorted(g.keys()),
           "swc_name": str(g.attrs.get("description", "")).replace("SWC data from ", "").replace(".swc", "")}
    soma = t.Type.values == 1
    out["soma_xyz"] = xyz[soma].mean(axis=0).tolist() if soma.any() else None
    out["xyz_min"] = xyz.min(axis=0).tolist()
    out["xyz_max"] = xyz.max(axis=0).tolist()
    out["n_soma_nodes"] = int(soma.sum())
    for typ, name in ((2, "axon"), (3, "basal"), (4, "apical")):
        m = t.Type.values == typ
        out[f"{name}_length"] = float(seg[m].sum())
        out[f"{name}_surface"] = float(surf[m].sum())
        ends = m & (nchild == 0)
        out[f"{name}_endings"] = int(ends.sum())
        out[f"{name}_median_path_to_endings"] = float(np.median(path[ends])) if ends.any() else np.nan
        # segments between branch points or ends
        branch_or_end = m & (nchild != 1)
        lens = []
        for i in np.flatnonzero(branch_or_end):
            L, j = 0.0, i
            while True:
                L += seg[j]
                p = par[j]
                if p not in idx_of:
                    break
                j = idx_of[p]
                if nchild[j] != 1 or t.Type.values[j] != typ:
                    break
            lens.append(L)
        out[f"{name}_median_segment"] = float(np.median(lens)) if lens else np.nan
    return out


def clock_check(sweeps):
    """Voltage change at the pulse onset given by the table, and 0.3 s before it, on the most
    negative sweep: a response that follows the table's onset shows only at the true onset."""
    neg = [sw for sw in sweeps if sw["amp"] < 0]
    if not neg:
        return {}
    sw = min(neg, key=lambda s: s["amp"])
    v, r, on = sw["v"], sw["rate"], sw["on"]
    w = int(0.05 * r)
    def step(t):
        return float(np.mean(v[t + w:t + 2 * w]) - np.mean(v[max(0, t - w):t]))
    shifted = on - int(0.3 * r)
    return {"clock_amp": sw["amp"], "clock_dv_onset": step(on),
            "clock_dv_shifted": step(shifted) if shifted - w >= 0 else np.nan,
            "clock_dv_offset": float(np.mean(v[sw["off"] + w:sw["off"] + 2 * w]) - np.mean(v[sw["off"] - w:sw["off"]]))}


def baseline_all_protocols(f):
    """Mean prestimulus potential (mV, MATFX's 375 ms window) of every sweep in the recordings
    table, whatever its protocol: the "all sweeps" reading of Vm in Supplementary Table 2."""
    ic = f["general/intracellular_ephys/intracellular_recordings"]
    resp = ic["responses/response"][:]
    out = []
    for row in range(len(resp)):
        rs = f[resp[row]["timeseries"]]
        on = int(resp[row]["idx_start"])
        if on <= 0:
            continue
        rate = float(rs["starting_time"].attrs["rate"])
        a = max(0, on - int(QC_WIND_S * rate))
        conv = float(rs["data"].attrs.get("conversion", 1.0))
        off = float(rs["data"].attrs.get("offset", 0.0))
        v = rs["data"][a:on] * conv + off
        unit = rs["data"].attrs.get("unit", "volts")
        if isinstance(unit, bytes):
            unit = unit.decode()
        if unit.lower().startswith("volt"):
            v = v * 1000.0
        out.append(float(np.mean(v)))
    return round(float(np.mean(out)), 2) if out else np.nan


def process_asset(asset):
    """Metadata, features and morphology of one file."""
    f = open_asset(asset["asset_id"])
    d = {"path": asset["path"], **metadata(f)}
    d["Vrest_all_protocols"] = baseline_all_protocols(f)
    sweeps = long_pulse_sweeps(f)
    d["LP_amps_table"] = [s["amp"] for s in sweeps]
    d["LP_amps_stim"] = [round(s["stim_amp"], 1) for s in sweeps]
    d["rates"] = sorted(set(s["rate"] for s in sweeps))
    d["pulse_s"] = sorted(set(round((s["off"] - s["on"]) / s["rate"], 3) for s in sweeps if s["on"] is not None))
    good = [sw for sw in sweeps if sw["on"] is not None]
    d["fingerprint"] = hashlib.md5(b"".join(np.round(sw["v"], 3).tobytes() for sw in good[:3])).hexdigest()
    d["stim_vs_table_pA"] = float(np.nanmax(np.abs([sw["stim_amp"] - sw["amp"] for sw in good]))) if good else np.nan
    d["stim_baseline_pA"] = float(np.nanmax(np.abs([sw["stim_base"] for sw in good]))) if good else np.nan
    d.update(clock_check(good))
    feats, _ = cell_features(sweeps)
    d.update(feats)
    if d["has_swc"]:
        d["swc"] = swc_measures(f)
    f.close()
    return d


def process_all(assets, workers=4):
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(process_asset, assets, chunksize=1))


def load_source_data():
    """The paper's Source Data workbook, checked against its pinned checksum."""
    b = requests.get(SOURCE_DATA_URL, timeout=120).content
    h = hashlib.sha256(b).hexdigest()
    if h != SOURCE_DATA_SHA256:
        raise ValueError(f"Source Data checksum {h} differs from the pinned one")
    return pd.read_excel(io.BytesIO(b), sheet_name=None, header=None)


def sheet_table(sheets, name, first_col, last_col, header_row=0):
    """A block of columns of a Source Data sheet as a table, with quotes stripped from strings."""
    x = sheets[name].iloc[:, first_col:last_col + 1]
    t = x.iloc[header_row + 1:].copy()
    t.columns = [str(c) for c in x.iloc[header_row]]
    t = t.dropna(how="all").reset_index(drop=True)
    for c in t.columns:
        t[c] = t[c].map(lambda s: s.strip("'") if isinstance(s, str) else s)
    return t


# ----------------------------------------------------------------------------------------------
# link to the Source Data's per-cell rows

# Source Data column, dataset feature, kind of tolerance, tolerance. Pass 1 asks for agreement
# within rounding, pass 2 for close agreement; these tolerances are standard choices of this
# attempt (the Source Data hold no cell identifier, so cells are matched on their values).
MATCH_STRICT = [("RestingMembranePotential", "Vrest", "abs", 0.015), ("Rin", "RinHD", "rel", 0.005),
                ("Rheo", "Rheo", "abs", 0.5), ("Tau", "tau", "abs", 0.015), ("latency", "lat", "abs", 0.015),
                ("AP_half_width", "widTP_LP", "abs", 0.005), ("SagRatio", "sagRat", "abs", 0.005),
                ("MedianInstantaneousFiringRate", "medInstaRt", "abs", 0.015), ("fI_slope", "fIslope", "abs", 0.0005)]
MATCH_LOOSE = [("RestingMembranePotential", "Vrest", "abs", 1.0), ("Rin", "RinHD", "rel", 0.05),
               ("Rheo", "Rheo", "abs", 0.5), ("Tau", "tau", "rel", 0.1), ("latency", "lat", "rel", 0.05),
               ("AP_half_width", "widTP_LP", "abs", 0.03), ("SagRatio", "sagRat", "abs", 0.03),
               ("MedianInstantaneousFiringRate", "medInstaRt", "rel", 0.05), ("fI_slope", "fIslope", "rel", 0.1)]


def _score(T, D, pairs):
    S = np.zeros((len(T), len(D)), int)
    for a, b, kind, tol in pairs:
        x = T[a].astype(float).values[:, None]
        y = D[b].astype(float).values[None, :]
        d = np.abs(x - y)
        lim = tol * np.abs(x) if kind == "rel" else tol
        S += np.nan_to_num(d <= lim).astype(int)
    return S


def match_rows(T, D, min_strict=3, min_loose=4, strict=MATCH_STRICT, loose=MATCH_LOOSE):
    """One-to-one assignment of Source Data rows (T) to dataset cells (D), in two passes (the
    second is skipped when `loose` is None).

    Returns a table with the row of T, the row of D, the pass and the number of features that
    agree."""
    from scipy.optimize import linear_sum_assignment
    out = []
    S = _score(T, D, strict)
    r, c = linear_sum_assignment(-S)
    for i, j in zip(r, c):
        if S[i, j] >= min_strict:
            out.append((i, j, 1, int(S[i, j])))
    if loose is None:
        return pd.DataFrame(out, columns=["t_row", "d_row", "pass", "n_agree"])
    used_t = {o[0] for o in out}
    used_d = {o[1] for o in out}
    rt = [i for i in range(len(T)) if i not in used_t]
    rd = [j for j in range(len(D)) if j not in used_d]
    S2 = _score(T.iloc[rt], D.iloc[rd], loose)
    r2, c2 = linear_sum_assignment(-S2)
    for i, j in zip(r2, c2):
        if S2[i, j] >= min_loose:
            out.append((rt[i], rd[j], 2, int(S2[i, j])))
    return pd.DataFrame(out, columns=["t_row", "d_row", "pass", "n_agree"])


# ----------------------------------------------------------------------------------------------
# statistics (Methods, Statistical analysis; Table 1 legend)

def rank_biserial(v1, lpfc, method="auto"):
    """Two-sided rank-sum test of V1 against LPFC and the rank-biserial correlation, positive
    when V1 values are larger (the sign of Table 1 and Supplementary Table 1)."""
    from scipy import stats
    v1, lpfc = np.asarray(v1, float), np.asarray(lpfc, float)
    res = stats.mannwhitneyu(v1, lpfc, alternative="two-sided", method=method)
    return res.pvalue, 2 * res.statistic / (len(v1) * len(lpfc)) - 1


def area_compare(df, feat, labels=("EXC", "NFSI", "FSI"), method="auto"):
    """LPFC against V1 per e-type for one feature, Benjamini-Hochberg across the e-types
    (the family the claims file infers from Supplementary Table 1)."""
    from statsmodels.stats.multitest import multipletests
    rows = []
    for lab in labels:
        a = df[(df.label == lab) & (df.area == "PFC")][feat].dropna().astype(float)
        b = df[(df.label == lab) & (df.area == "V1")][feat].dropna().astype(float)
        if len(a) and len(b):
            p, r = rank_biserial(b, a, method)
        else:
            p, r = np.nan, np.nan
        rows.append({"label": lab, "feature": feat, "n_LPFC": len(a), "n_V1": len(b),
                     "median_LPFC": a.median(), "median_V1": b.median(), "p": p, "r_rb": r})
    t = pd.DataFrame(rows)
    ok = t.p.notna()
    t["p_BH"] = np.nan
    t.loc[ok, "p_BH"] = multipletests(t.p[ok], method="fdr_bh")[1]
    return t
