"""Electrophysiology features of one patch-seq cell, from its NWB file.

The features are those of the paper's per-cell tables. The Methods describe them
("Electrophysiology feature analysis": "Feature extraction was implemented using the IPFX
python package; custom code used for chirps and some high-level features will be released in a
future version of IPFX"). That custom code is public: the environment.yml of the paper's
repository (github.com/AllenInstitute/patchseq_human_L1 at 7777857) installs IPFX from
github.com/tmchartrand/ipfx, whose master (commit 6f2c160b8d36d68f32f4bc2bcc78ffa8919823ec,
2022-09-17) defines every one of them. The functions below follow that commit; each names the
function it follows. Unchanged low-level steps (spike detection, filtering) are called from the
released ipfx package. The parameters (20 V/s cutoff, threshold at 5% of the upstroke, -100 mV
sag target, 39 to 61 pA above rheobase for the second suprathreshold sweep, "hero" in the code)
are the defaults of that commit.

Sweep selection. The Methods (Electrophysiology recording) give sweep QC criteria with rms noise
below 0.2 mV (1.5 ms) and 0.5 mV (500 ms). The files do not state which sweeps passed. The QC of the
fork ("Ephys QC Criteria hIVSCC-MET", qc_criteria.json) is wider: 0.3 mV and 2 mV. It is applied
here to every current clamp sweep, because it gives the paper's per-cell values for more cells than
the Methods' thresholds do; the notebook compares the two. Every feature is also computed with the
Methods' thresholds (cell()["features_methods"]), and the notebook repeats the main tests on those.
The series under processing/spikes are
not used to select sweeps, as they include truncated sweeps.
"""
import copy
import io
import json
import time
import warnings
from collections import Counter

import h5py
import numpy as np
import pandas as pd
import requests
import scipy.fftpack as fftpack
from ipfx import spike_detector as spkd
from ipfx import spike_features as spkf
from ipfx import stim_features as stf
from ipfx import subthresh_features as subf
from ipfx import time_series_utils as tsu
from ipfx.stimulus import StimulusOntology
from ipfx.sweep import Sweep, SweepSet
from scipy.signal import savgol_filter

API = "https://api.dandiarchive.org/api"
KINDS = ("Long Square", "Short Square", "Ramp", "Chirp")


def _codes():
    with open(StimulusOntology.DEFAULT_STIMULUS_ONTOLOGY_FILE) as f:
        ont = json.load(f)
    out = {k: set() for k in KINDS}
    coarse = set()
    for stim in ont:
        d = {row[0]: row[1:] for row in stim}
        name = d.get("name", [""])[0]
        if name in out and "code" in d:
            out[name].update(d["code"])
            if name == "Long Square" and d.get("resolution") == ["Coarse"]:
                coarse.update(d["code"])
    return out, coarse


CODES, COARSE = _codes()


def stim_kind(code):
    """Stimulus type of a stimulus_description, by IPFX's stimulus ontology."""
    base = code[:-5] if code[-5:-1] == "_DA_" else code
    for k in KINDS:
        if base in CODES[k] or code in CODES[k]:
            return k
    return None


def is_coarse(code):
    return (code[:-5] if code[-5:-1] == "_DA_" else code) in COARSE


def download(url, tries=8, timeout=300):
    """Bytes at a URL, held in memory. A failed request is repeated with growing pauses (2 minutes in all)."""
    for k in range(tries):
        try:
            r = requests.get(url, timeout=timeout)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(2 ** k)


def fetch(asset_id):
    """An asset's bytes, streamed into memory (the files are at most a few tens of MB)."""
    return download(f"{API}/assets/{asset_id}/download/")


def assets(dandiset, version):
    """Every asset of a published dandiset version: asset_id, path and size."""
    url, out = f"{API}/dandisets/{dandiset}/versions/{version}/assets/?page_size=1000", []
    while url:
        page = json.loads(download(url))
        out += [{k: a[k] for k in ("asset_id", "path", "size")} for a in page["results"]]
        url = page["next"]
    return sorted(out, key=lambda a: a["path"])


def _scalar(f, path):
    if path not in f:
        return None
    x = f[path][()]
    x = x.ravel()[0] if isinstance(x, np.ndarray) else x
    return x.decode() if isinstance(x, bytes) else str(x)


def sweep_qc(s, kind, qc):
    """Reasons a current clamp sweep fails QC (empty: passes). Follows current_clamp_sweep_qc_features,
    check_sweep_integrity and qc_current_clamp_sweep of the fork with its qc_criteria.json ("Ephys QC
    Criteria hIVSCC-MET"): rms noise in 1.5 ms before the stimulus and at the end 0.3 mV, rms in the
    0.5 s before the stimulus 2 mV, change of the resting potential over the sweep 2 mV. Ramps and
    chirps are not checked at their end."""
    hz, v, i, long_end = s.sampling_rate, s.v, s.i, kind in ("Ramp", "Chirp")
    stim = s.epochs.get("stim")
    if not stim:
        return ["no stimulus"]
    a, b = stim
    if not s.epochs.get("experiment"):
        return ["no experiment epoch"]
    end = len(v) - 1
    if end < b + (0 if long_end else int(0.5 * hz)) and not long_end:
        return ["truncated"]
    e0, n = max(a - int(0.5 * hz), 0), int(0.0015 * hz)
    pre = v[max(a - 1 - int(0.5 * hz), 0):a - 1]
    out = []
    if v[e0:e0 + n].std() > qc["noise"]:
        out.append("pre noise")
    if pre.std() > qc["slow"]:
        out.append("slow noise")
    if not long_end:
        if v[end - n:end].std() > qc["noise"]:
            out.append("post noise")
        if abs(pre.mean() - v[end - int(0.5 * hz):end].mean()) > qc["vm_delta"]:
            out.append("vm delta")
    return out


QC_CODE = {"noise": 0.3, "slow": 2.0, "vm_delta": 2.0}  # the fork's qc_criteria.json
QC_METHODS = {"noise": 0.2, "slow": 0.5, "vm_delta": 2.0}  # the Methods' text; its sweeps are a subset


def _start(series):
    """Start time and sampling rate of a series."""
    return float(np.ravel(series["starting_time"][()])[0]), float(series["starting_time"].attrs["rate"])


def read_nwb(raw):
    """Metadata, a table of every sweep, and the selected current clamp sweeps (mV, pA)."""
    f = h5py.File(io.BytesIO(raw), "r")
    src = f["general/source_script"].attrs.get("file_name") if "general/source_script" in f else None
    meta = {
        "session_id": _scalar(f, "general/session_id"),
        "subject_id": _scalar(f, "general/subject/subject_id"),
        "sex": _scalar(f, "general/subject/sex"),
        "age": _scalar(f, "general/subject/age"),
        "start": _scalar(f, "session_start_time"),
        "cell_name": src.decode() if isinstance(src, bytes) else src,
        "institution": _scalar(f, "general/institution"),
    }
    used = None
    if "processing/spikes" in f:
        used = {int(k.split("_")[1]) for k in f["processing/spikes"]}
    stim = {int(o.attrs["sweep_number"]): o for o in f["stimulus/presentation"].values()}
    table, sweeps, checks = [], {k: {} for k in KINDS}, {}
    for o in f["acquisition"].values():
        n, code = int(o.attrs["sweep_number"]), str(o.attrs["stimulus_description"])
        clamp, k = o.attrs["neurodata_type"], stim_kind(code)
        rate = float(o["starting_time"].attrs["rate"])
        ok = used is not None and n in used
        table.append((n, code, clamp, k, rate, o["data"].shape[0] / rate, ok,
                      float(o["starting_time"][()].ravel()[0]) if o["starting_time"].shape else float(o["starting_time"][()]),
                      str(o["data"].attrs.get("unit")), float(o["data"].attrs.get("conversion", np.nan)),
                      n in stim and _start(o) == _start(stim[n])))
        if clamp != "CurrentClampSeries" or k is None or n not in stim:
            continue
        v = o["data"][()].astype(float) * float(o["data"].attrs["conversion"]) * 1e3
        s = stim[n]["data"]
        i = s[()].astype(float) * float(s.attrs["conversion"]) * 1e12
        m = min(len(v), len(i))
        v, i = v[:m], i[:m]
        nz = np.flatnonzero(v)
        if not len(nz):
            continue
        checks[n] = [(nz[-1] + 1) / m, "not read", False]
        v[nz[-1] + 1:] = np.nan  # trailing zeros: not recorded, as in the IPFX NWB reader
        try:
            s = Sweep(np.arange(m) / rate, v, i, "CurrentClamp", rate, n)
        except Exception:
            continue
        s.code, s.fail = code, sweep_qc(s, k, QC_CODE)
        s.strict = not sweep_qc(s, k, QC_METHODS)
        checks[n][1:] = ", ".join(s.fail), s.strict
        if not s.fail:
            sweeps[k][n] = s
    cols = ["sweep", "code", "clamp", "kind", "rate", "dur", "in_spikes", "t0", "unit", "conversion", "same_clock"]
    table = pd.DataFrame(table, columns=cols).sort_values("sweep")
    table["recorded"] = table.sweep.map({n: c[0] for n, c in checks.items()})  # share before trailing zeros
    table["qc_fail"] = table.sweep.map({n: c[1] for n, c in checks.items()})  # empty: passes
    table["passes_methods"] = table.sweep.map({n: c[2] for n, c in checks.items()})
    return meta, table, sweeps


# ---------------------------------------------------------------- single spikes and spike trains
def trough_details(v, t, thresholds, peaks, clipped, end, dvdt):
    """spike_features.analyze_trough_details with adp_thresh=0 and adp_max_delta_t=0.030, as
    feature_extractor.py of the fork calls it (an ADP is kept for the last spike too)."""
    end_index = tsu.find_time_index(t, t[-1] if end is None else end)
    heavy = tsu.calculate_dvdt(v, t, 1.0)
    fast, adp, upd = [], [], []
    for peak, nxt in zip(peaks[~clipped], np.append(thresholds[~clipped][1:], end_index)):
        down = dvdt[peak:nxt].argmin() + peak
        term = np.flatnonzero(dvdt[down:nxt] >= 0.01 * dvdt[down])
        if not term.size:
            fast.append(np.nan), adp.append(np.nan), upd.append(True)
            continue
        term = term[0] + down
        upd.append(False)
        a = np.nan
        over = np.flatnonzero(heavy[term:nxt] >= 0)
        if over.size and t[over[0] + term] - t[term] < 0.002:
            cross = over[0] + term
            back = np.flatnonzero(heavy[cross:nxt] <= 0)
            if back.size and v[back[0] + cross] - v[term] <= 10 and t[back[0] + cross] - t[term] <= 0.030:
                a = back[0] + cross
        fast.append(term), adp.append(a)
    extra = [np.nan] * (len(peaks) - len(fast))
    clipped = clipped.copy()
    clipped[~clipped] = upd
    return np.array(fast + extra, float), np.array(adp + extra, float), clipped


def _width(v, t, spk, pk, tr, level):
    """spike_features._widths_from_levels for one spike."""
    a, b = np.flatnonzero(v[pk:spk:-1] <= level), np.flatnonzero(v[pk:int(tr)] <= level)
    return t[pk + b[0]] - t[pk - a[0]] if a.size and b.size else np.nan


def spikes(sw, start=None, end=None, dv_cutoff=20.0, thresh_frac=0.05, min_peak=-30.0):
    """SpikeFeatureExtractor.process of the fork: one row per spike."""
    t, v = sw.t, sw.v
    dvdt = tsu.calculate_dvdt(v, t, 10.0)
    put = spkd.detect_putative_spikes(v, t, start, end, dv_cutoff=dv_cutoff, dvdt=dvdt)
    pk = spkd.find_peak_indexes(v, t, put, end)
    put, pk = spkd.filter_putative_spikes(v, t, put, pk, 2.0, min_peak, dvdt=dvdt)
    if not put.size:
        return pd.DataFrame()
    up = spkd.find_upstroke_indexes(v, t, put, pk, dvdt=dvdt)
    th = spkd.refine_threshold_indexes(v, t, up, thresh_frac, dvdt=dvdt)
    th, pk, up, clipped = spkd.check_thresholds_and_peaks(
        v, t, th, pk, up, start, end, 0.005, dvdt=dvdt, reject_at_stim_start_interval=0)
    if not th.size:
        return pd.DataFrame()
    up = spkd.find_upstroke_indexes(v, t, th, pk, 10.0, dvdt)
    tr = spkd.find_trough_indexes(v, t, th, pk, clipped, end)
    down = spkd.find_downstroke_indexes(v, t, pk, tr, clipped, dvdt=dvdt)
    fast, adp, clipped = trough_details(v, t, th, pk, np.asarray(clipped, bool), end, dvdt)

    def at(x, idx, shift=0):
        idx = np.asarray(idx, float) + shift
        ok = ~np.isnan(idx) & (idx < len(x))
        out = np.full(len(idx), np.nan)
        out[ok] = x[idx[ok].astype(int)]
        return out

    df = pd.DataFrame({"th": th, "threshold_t": t[th], "threshold_v": v[th], "peak_t": t[pk], "peak_v": v[pk],
                       "threshold_i": sw.i[th], "trough_t": at(t, tr), "trough_v": at(v, tr),
                       "fast_trough_v": at(v, fast), "adp_v": at(v, adp),
                       "upstroke": at(dvdt, up), "downstroke": at(dvdt, down),
                       "postap_slope": at(dvdt, fast, int(0.5e-3 / (t[1] - t[0])))})
    w, ws = [], []
    for k in range(len(th)):
        if clipped[k] or np.isnan(fast[k]):
            w.append(np.nan), ws.append(np.nan)
            continue
        half_thr = (v[pk[k]] + v[th[k]]) / 2
        level = (v[pk[k]] + v[int(fast[k])]) / 2
        w.append(_width(v, t, th[k], pk[k], fast[k], half_thr if level < v[th[k]] else level))
        ws.append(_width(v, t, th[k], pk[k], fast[k], half_thr))
    df["width"], df["width_suprathresh"] = w, ws
    df["upstroke_downstroke_ratio"] = df.upstroke / -df.downstroke
    return df


def norm_diff(a):
    """spike_train_features.norm_diff: the adaptation index of the ISIs."""
    if len(a) <= 1:
        return np.nan
    if np.allclose(a[1:] + a[:-1], 0):
        return 0.0
    return np.nanmean((a[1:] - a[:-1]) / (a[1:] + a[:-1]))


def irregularity(isis, times, start):
    """spike_train_features.irregularity_ratio: the largest relative change between successive
    ISIs, over the ISIs that begin more than 0.5 s after the stimulus onset."""
    x = isis[times[:-1] > start]
    if len(x) < 2:
        return np.nan
    return np.max(1 - np.minimum(x[1:] / x[:-1], x[:-1] / x[1:]))


def train(t, sp, start, end):
    if not len(sp):
        return {"avg_rate": 0.0}
    times = t[sp.th.values]
    isi = np.diff(times)
    has = len(isi) >= 1
    n_in = np.sum((times >= start) & (times <= end))
    return {"avg_rate": n_in / (end - start), "adapt": norm_diff(isi), "latency": times[0] - start,
            "isi_cv": isi.std() / isi.mean() if has else np.nan, "mean_isi": isi.mean() if has else np.nan,
            "median_isi": np.median(isi) if has else np.nan, "first_isi": isi[0] if has else np.nan,
            "ir_late": irregularity(isi, times, start + 0.5)}


# --------------------------------------------------------------------------------- long squares
def deflection(t, v, i, start, end):
    """subthresh_features.voltage_deflection of the fork (no smoothing, no transient rejection)."""
    a, b, h = (tsu.find_time_index(t, x) for x in (start, end, (start + end) / 2))
    k = (np.argmax if i[h] >= 0 else np.argmin)(v[a:b]) + a
    return v[k], k


def sag(t, v, i, start, end):
    """subthresh_features.sag of the fork: sag ratio, time of the peak, area and time constant."""
    v_peak, k = deflection(t, v, i, start, end)
    v_avg = tsu.average_voltage(v, t, start=t[k] - 0.0025, end=t[k] + 0.0025)
    v_base = tsu.average_voltage(v, t, start - 0.03, start)
    v_ss = tsu.average_voltage(v, t, start=end - 0.03, end=end)
    sign, area, tau = np.sign(v_peak - v_base), 0.0, np.nan
    if sign * (v_peak - v_ss) > 2:
        x = sign * (v - v_ss)
        area = np.sum(x[x > 0]) * (t[1] - t[0])
        v0, v1 = v_peak - 0.25 * (v_peak - v_ss), v_peak - 0.95 * (v_peak - v_ss)
        t0 = t[sign * v > sign * v0][-1]
        t1 = t[(t > t[k]) & (sign * v < sign * v1)][0]
        if t1 - t0 > 0.005:
            tau = 1 / subf.fit_membrane_time_constant(t, v, t0, t1)[1]
    return {"sag": (v_avg - v_ss) / (v_avg - v_base), "sag_peak_t": t[k] - start, "sag_area": area, "sag_tau": tau}


def time_constant(t, v, start, max_fit_end, end):
    """subthresh_features.time_constant of the fork."""
    a, b = tsu.find_time_index(t, start), tsu.find_time_index(t, end)
    k = min(tsu.find_time_index(t, max_fit_end), np.argmin(v[a:b]) + a)
    v_peak, v_base = v[k], tsu.average_voltage(v, t, start - 0.1, start)
    noise = np.std(v[tsu.find_time_index(t, start - 0.1):a])
    if noise > 0 and abs(v_base - v_peak) / noise < 20:
        return np.nan
    hit = np.flatnonzero(v[a:] <= 0.1 * (v_peak - v_base) + v_base)
    return 1 / subf.fit_membrane_time_constant(t, v, t[hit[0] + a], t[k])[1]


BASE = ["upstroke_downstroke_ratio", "threshold_v", "peak_v", "width", "upstroke", "downstroke", "width_suprathresh"]
ADAPT = ["isi", "width", "upstroke", "downstroke", "threshold_v", "peak_v"]


def adapt_ratios(sets, amps, nth, min_spikes, suffix):
    """Ratio of the nth spike's (or ISI's) feature to the first one's, on the lowest depolarizing
    step with at least min_spikes spikes. features_from_output_json.py has nth=4, min_spikes=5
    and that order (nth over first); the Methods say "between the first and third spike (on the
    lowest amplitude stimulus to elicit at least 4 spikes)"."""
    order = [k for k in np.argsort(amps, kind="stable") if amps[k] > 0 and len(sets[k]) >= min_spikes]
    out = {f"{f}_adapt_ratio{suffix}": np.nan for f in ADAPT}
    if not order:
        return out, None
    sp = sets[order[0]].copy()
    sp["isi"] = sp.peak_t.shift(-1) - sp.peak_t
    for f in ADAPT:
        out[f"{f}_adapt_ratio{suffix}"] = sp[f].iloc[nth - 1] / sp[f].iloc[0]
    return out, sp


def ahp_delay(sp):
    if sp is None or len(sp) < 2:
        return np.nan
    a, b = sp.iloc[-2], sp.iloc[-1]
    return (a.trough_t - a.peak_t) / (b.peak_t - a.peak_t)


def long_square(sws):
    """LongSquareAnalysis and features_from_output_json.get_complete_long_square_features."""
    nums = sorted(sws)
    ss = SweepSet([sws[n] for n in nums])
    ss.align_to_start_of_epoch("experiment")
    ss.select_epoch("recording")
    start, dur = stf.get_stim_characteristics(ss.sweeps[0].i, ss.sweeps[0].t)[:2]
    end = start + dur
    rows, sets = [], []
    for s in ss.sweeps:
        sp = spikes(s, start, end)
        t, v, i = s.t, s.v, s.i
        r = {"sweep": s.sweep_number, "amp": i[tsu.find_time_index(t, start) + 1], "nspk": len(sp),
             "v_baseline": tsu.average_voltage(v, t, start - 0.1, start), **train(t, sp, start, end)}
        if not len(sp):
            r["v_peak"], r["k_peak"] = deflection(t, v, i, start, end)
            r["v_ss"] = tsu.average_voltage(v, t, start=end - 0.03, end=end)
            try:
                r.update(sag(t, v, i, start, end))
            except Exception:
                r.update(dict(sag=np.nan, sag_peak_t=np.nan, sag_area=np.nan, sag_tau=np.nan))
        rows.append(r)
        sets.append(sp)
    d = pd.DataFrame(rows)
    f = {"v_baseline": d.v_baseline.mean(), "stim_start": start, "stim_dur": dur}
    sub, spk = d[d.avg_rate == 0], d[d.avg_rate > 0]
    if not len(sub) or not len(spk) or not (spk.amp > 0).any():
        raise ValueError("no subthreshold or no spiking long square sweep")
    # subthreshold
    near = sub.loc[(sub.v_peak + 100).abs().idxmin()]
    f.update({k: near[k] for k in ["sag", "sag_peak_t", "sag_area", "sag_tau"]}, vm_for_sag=near.v_peak)
    coarse = np.unique(np.round(np.diff(np.sort([r.amp for r, s in zip(d.itertuples(), ss.sweeps) if is_coarse(s.code)]))))
    coarse = coarse[coarse > 0]
    min_amp = -200.0 if len(coarse) and coarse.min() == 40 else -100.0
    hyp = sub[(sub.amp < 0) & (sub.amp > min_amp)]
    if len(hyp):
        tmax = np.median([ss.sweeps[0].t[min(int(k), len(ss.sweeps[0].t) - 1)] for k in hyp.k_peak])
        taus, vs, cs = [], [], []
        for k in hyp.index:
            s = ss.sweeps[k]
            try:
                taus.append(time_constant(s.t, s.v, start, tmax, end))
            except Exception:
                taus.append(np.nan)
            a, b = tsu.find_time_index(s.t, start), tsu.find_time_index(s.t, end)
            m = np.argmin(s.v[a:b]) + a
            vs.append(s.v[m]), cs.append(s.i[m])
        if len(vs) == 1:
            vs.append(hyp.v_baseline.iloc[0]), cs.append(0.0)
        f["tau"] = np.nanmean(taus) if not np.all(np.isnan(taus)) else np.nan
        f["input_resistance"] = np.polyfit(cs, vs, 1)[0] * 1e3
        f["input_resistance_ss"] = np.polyfit(hyp.amp, hyp.v_ss, 1)[0] * 1e3 if len(hyp) > 1 else np.nan
    top = sub.sort_values("amp", ascending=False).iloc[0]
    if top.amp > 0:
        f.update({k + "_depol": top[k] for k in ["sag", "sag_peak_t", "sag_area", "sag_tau"]})
    # spiking
    pos = spk[spk.amp > 0].sort_values("amp", kind="stable")
    rheo = pos.iloc[0]
    f["rheobase_i"] = rheo.amp
    f["fi_fit_slope"] = np.polyfit(spk.amp, spk.avg_rate, 1)[0] if spk.amp.nunique() > 1 else np.nan
    srt = spk.sort_values("amp", kind="stable")
    rng = srt[(srt.amp > rheo.amp + 39) & (srt.amp < rheo.amp + 61)]
    hero = rng.iloc[0] if len(rng) else spk.loc[(rheo.amp + 39 - srt.amp).abs().idxmin()]
    f["hero_offset"] = hero.amp - rheo.amp
    for tag, s, cols in [("rheo", rheo, ["latency", "avg_rate", "mean_isi", "first_isi"]),
                         ("hero", hero, ["adapt", "avg_rate", "latency", "first_isi", "mean_isi", "median_isi",
                                         "isi_cv", "ir_late"])]:
        sp = sets[s.name]
        f.update({f"{c}_{tag}": s[c] for c in cols})
        f.update({f"{c}_{tag}": sp[c].iloc[0] for c in BASE + ["trough_v", "fast_trough_v", "postap_slope"]})
        f[f"trough_slowdeltav_{tag}"] = f[f"trough_v_{tag}"] - f[f"fast_trough_v_{tag}"]
        f[f"fast_trough_deltav_{tag}"] = f[f"fast_trough_v_{tag}"] - f[f"threshold_v_{tag}"]
        f[f"peak_deltav_{tag}"] = f[f"peak_v_{tag}"] - f[f"threshold_v_{tag}"]
        f[f"first_isi_inv_{tag}"] = 1 / f.pop(f"first_isi_{tag}")
    f["fast_trough_v_last_rheo"], f["adp_v_last_rheo"] = sets[rheo.name][["fast_trough_v", "adp_v"]].iloc[-1]
    f["ahp_delay_ratio_hero"] = ahp_delay(sets[hero.name])
    f.update(adapt_mean=spk.adapt.mean(), isi_cv_mean=spk.isi_cv.mean(), ir_late_mean=spk.ir_late.mean(),
             avg_rate_max=spk.avg_rate.max())
    sp_sets, amps = [sets[k] for k in spk.index], spk.amp.values
    r, sp = adapt_ratios(sp_sets, amps, 4, 5, "")
    f.update(r, ahp_delay_ratio_5spike=ahp_delay(sp))
    f.update(adapt_ratios(sp_sets, amps, 3, 4, "_methods")[0])
    f["n_long_square"], f["n_spiking"] = len(d), len(spk)
    return f


# ------------------------------------------------------------------- short squares, ramps, chirps
def _first_spikes(sets, feats, suffix):
    out = {}
    for c in feats:
        x = [s[c].iloc[0] for s in sets if len(s)]
        out[c] = np.nanmean(x) if len(x) and not np.all(np.isnan(x)) else np.nan
    out["peak_deltav"] = out.pop("peak_v") - out["threshold_v"]
    if "fast_trough_v" in out:
        out["fast_trough_deltav"] = out.pop("fast_trough_v") - out["threshold_v"]
    return {k + suffix: x for k, x in out.items()}


def short_square(sws):
    """extract_cell_short_square_features: first spikes at the most common spiking amplitude."""
    ss = SweepSet([sws[n] for n in sorted(sws)])
    ss.align_to_start_of_epoch("experiment")
    ss.select_epoch("recording")
    start = stf.get_stim_characteristics(ss.sweeps[0].i, ss.sweeps[0].t)[0]
    cut, frac = spkf.estimate_adjusted_detection_parameters(ss.v, ss.t, start, start + 0.001)
    sets = [spikes(s, None, None, dv_cutoff=cut, thresh_frac=max(0.1, frac)) for s in ss.sweeps]
    amps = [s.i[tsu.find_time_index(s.t, start) + 1:].max() for s in ss.sweeps]
    c = Counter(a for a, s in zip(amps, sets) if len(s))
    if not c:
        raise ValueError("no spiking short square sweep")
    amp = min(a for a, n in c.items() if n == max(c.values()))
    return _first_spikes([s for a, s in zip(amps, sets) if a == amp], BASE, "_short_square")


def ramp(sws):
    """extract_cell_ramp_features: mean of the first spike of each ramp."""
    ss = SweepSet([sws[n] for n in sorted(sws)])
    ss.align_to_start_of_epoch("experiment")
    ss.select_epoch("recording")
    start = stf.get_stim_characteristics(ss.sweeps[0].i, ss.sweeps[0].t)[0]
    sets = [spikes(s, start, None) for s in ss.sweeps]
    if not any(len(s) for s in sets):
        raise ValueError("no spike on a ramp")
    return _first_spikes(sets, BASE + ["trough_v", "threshold_i", "fast_trough_v", "postap_slope"], "_ramp")


def _downsample(x, width):
    pad = int(width * np.ceil(len(x) / width) - len(x))
    return np.nanmean(np.pad(x, (pad, 0), constant_values=np.nan).reshape(-1, width), axis=1)


def chirp(sws, lo=0.4, hi=40.0):
    """chirp_features.extract_chirp_fft: features of the mean impedance and phase."""
    prof = []
    for n in sorted(sws):
        s = sws[n]
        s.select_epoch("stim")
        if np.isnan(s.v).any() or np.all(s.v[-10:] == 0):
            continue
        width = max(int(len(s.v) / 10000), 1)
        v, i, dt = _downsample(s.v, width), _downsample(s.i, width), s.t[width] - s.t[0]
        m = len(v) // 2
        fr = np.linspace(0, 1 / (2 * dt), m)
        z = fftpack.fft(v)[:m] / fftpack.fft(i)[:m]
        if fr[-1] < hi:
            continue
        a, b = tsu.find_time_index(fr, lo), tsu.find_time_index(fr, hi)
        k = int(np.rint(0.5 / (fr[1] - fr[0]))) * 2 + 1
        prof.append((savgol_filter(np.abs(z)[a:b], k, 1), savgol_filter(np.angle(z)[a:b], k, 1), fr[a:b]))
    if not prof:
        raise ValueError("no valid chirp")
    size = Counter(len(p[0]) for p in prof).most_common(1)[0][0]
    prof = [p for p in prof if len(p[0]) == size]
    amp, ph, fr = np.mean([p[0] for p in prof], 0), np.mean([p[1] for p in prof], 0), prof[0][2]
    k, low = np.argmax(amp), np.mean(amp[fr < lo + 0.1])
    pos = np.flatnonzero(ph > 0)
    out = {"peak_ratio": amp[k] / low, "peak_freq": fr[k], "3db_freq": fr[np.flatnonzero(amp > amp[k] / np.sqrt(2))[-1]],
           "peak_impedance": amp[k], "low_freq_impedance": low, "sync_freq": fr[pos[-1]] if len(pos) else fr[0],
           "phase_peak": ph[k], "phase_low": ph[0],
           "total_inductive_phase": np.mean(ph[pos]) * (fr[1] - fr[0]) if len(pos) else 0.0}
    return {c + "_chirp": x for c, x in out.items()}


# ------------------------------------------------------------- nucleated patches (voltage clamp)
def _steps(f, code):
    """Voltage clamp sweeps of one stimulus code: {step in mV from the holding potential: [current, pA]}.
    The step is the command at 1.6 s; every sweep has a +10 mV test pulse at 45 ms and its step from 1.1 s
    to 2.1 s."""
    stim = {int(o.attrs["sweep_number"]): o for o in f["stimulus/presentation"].values()}
    out = {}
    for o in f["acquisition"].values():
        n = int(o.attrs["sweep_number"])
        if not str(o.attrs["stimulus_description"]).startswith(code + "_DA_") or n not in stim:
            continue
        hz = float(o["starting_time"].attrs["rate"])
        d = stim[n]["data"]
        v = d[()] * float(d.attrs["conversion"]) * 1e3
        y = o["data"][()].astype(float) * float(o["data"].attrs["conversion"]) * 1e12
        if min(len(v), len(y)) < 2.1 * hz or not np.any(y[int(2.0 * hz):int(2.1 * hz)]):
            continue
        y = y - np.median(y[int(0.9 * hz):int(0.99 * hz)])
        k = int(hz / 5000)  # to 5 kHz, by the mean
        y = y[:len(y) // k * k].reshape(-1, k).mean(axis=1)
        out.setdefault(int(round(v[int(1.6 * hz)])), []).append(y[:10500])
    return {step: np.mean(t, axis=0) for step, t in out.items()}


def nucleated(f):
    """Peak A-type and D-type K+ currents of a nucleated patch at each voltage (Methods, Voltage clamp
    experiments), in pA. No surface area is in the files, so these are currents, not densities.

    NucVCLS0 steps from -90 mV to -50 ... +70 mV (total current). NucVCprepulse is the same after 100 ms
    at -20 mV, which inactivates the A-type current. NucVCSus0 steps from -20 mV (sustained current).
    NucVCLS1Leak and NucVCSus1Leak are -10 mV steps. "Linear leakage and capacitive currents were
    digitally subtracted by scaling traces at smaller command voltages": the mean -10 mV trace, scaled by
    the step (and shifted for the prepulse), is subtracted. A = total - prepulse, D = prepulse -
    sustained, each the peak of the difference trace. Standard choices, as the Methods do not give them:
    traces averaged to 5 kHz, a running mean of 1 ms, and the peak taken from 2 ms after the step (the
    rest of the capacitive transient is left out) to 200 ms for A and to its end for D.

    The resistance of the patch in MOhm is from the end of the -10 mV leak step. The Methods measure
    patches "with a high nucleated patch resistance (>1000 MOhm)".
    """
    ls, pre, sus = (_steps(f, c) for c in ("NucVCLS0", "NucVCprepulse", "NucVCSus0"))
    leak, leak_sus = (_steps(f, c).get(-10) for c in ("NucVCLS1Leak", "NucVCSus1Leak"))
    if not ls or leak is None:
        return None
    smooth = lambda x: np.convolve(x, np.ones(5) / 5, mode="same")
    earlier = np.r_[leak[500:], np.full(500, leak[-600:-500].mean())]  # the leak step 100 ms sooner
    drop = -np.median(leak[8000:10400])  # pA for 10 mV
    a, rows, resistance = 5500, [], 1e4 / drop if drop > 0 else np.nan
    for step, y in ls.items():
        row = {"mV": step - 90, "resistance": resistance, "total": smooth(y + step / 10 * leak)[a + 10:a + 5000].max()}
        if step in pre:
            after = pre[step] + 7 * earlier + (step - 70) / 10 * leak
            row["A"] = smooth(y + step / 10 * leak - after)[a + 10:a + 1000].max()
            if step - 70 in sus and leak_sus is not None:
                row["D"] = smooth(after - (sus[step - 70] + (step - 70) / 10 * leak_sus))[a + 10:a + 5000].max()
        rows.append(row)
    return pd.DataFrame(rows).sort_values("mV").reset_index(drop=True)


def _features(sweeps):
    feats, errors = {}, {}
    for k, fn in zip(KINDS, (long_square, short_square, ramp, chirp)):
        if not sweeps[k]:
            errors[k] = "no sweeps"
            continue
        try:
            feats.update(fn({n: copy.copy(s) for n, s in sweeps[k].items()}))  # fn moves a sweep's time and epoch
        except Exception as e:
            errors[k] = f"{type(e).__name__}: {e}"
    return feats, errors


def cell(asset):
    """Everything the notebook uses from one file: metadata, sweep table, features with the sweep QC of
    the fork and with that of the Methods, and the K+ currents of a nucleated patch."""
    warnings.filterwarnings("ignore")
    np.seterr(all="ignore")
    raw = fetch(asset["asset_id"])
    meta, table, sweeps = read_nwb(raw)
    meta["path"], meta["asset_id"] = asset["path"], asset["asset_id"]
    feats, errors = _features(sweeps)
    strict = {k: {n: s for n, s in v.items() if s.strict} for k, v in sweeps.items()}
    same = all(len(strict[k]) == len(sweeps[k]) for k in KINDS)
    feats_m, errors_m = (feats, errors) if same else _features(strict)
    nuc = None
    if table.code.str.startswith("NucVC").any():
        with h5py.File(io.BytesIO(raw), "r") as f:
            nuc = nucleated(f)
    return {"meta": meta, "sweeps": table, "features": feats, "errors": errors, "features_methods": feats_m,
            "errors_methods": errors_m, "nucleated": nuc}


def cells(asset_list, jobs=4):
    """cell() over many files, in parallel processes; each file is held in memory only while read."""
    from joblib import Parallel, delayed
    return Parallel(jobs, batch_size=1)(delayed(cell)(a) for a in asset_list)
