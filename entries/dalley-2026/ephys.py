"""Read the patch-clamp files of DANDI:002018 and compute the paper's features.

The dataset is DANDI:002018, version 0.261117.2218 (Dalley et al. 2026, doi:10.1016/j.celrep.2026.118269).
Files are streamed from the archive, never saved. Spike and sweep features come from IPFX, the package the
paper names (STAR Methods, Electrophysiology feature generation and analysis).
"""
import json
import logging
import re
import time
import urllib.request
import warnings
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)
from ipfx import qc_feature_extractor as qcx  # noqa: E402
from ipfx import script_utils as su  # noqa: E402
from ipfx import subthresh_features as subf  # noqa: E402
from ipfx.sweep import Sweep, SweepSet  # noqa: E402

DANDISET, VERSION = "002018", "0.261117.2218"
API = "https://api.dandiarchive.org/api"

# Stimulus codes of the acquisition system, by the shape of the current they command.
KINDS = [
    ("long", r"^(C1LS|X1PS_SubThresh|X3LP_Rheo|X4PS_SupraThresh|subthreshold_|Rheo_Supra)"),
    ("short", r"^(C1SS|X6SP_Rheo)"),
    ("ramp", r"^(C1RP|X7R)"),
]
AP = ["upstroke_downstroke_ratio", "threshold_v", "peak_v", "width", "upstroke", "downstroke",
      "trough_v", "fast_trough_v"]
AP_NAME = {"threshold_v": "ap_threshold", "peak_v": "ap_peak"}
AP_COLS = ["combined_" + AP_NAME.get(a, a) for a in AP] + ["combined_ap_height"]
WAVE_T = np.arange(-0.002, 0.005, 2e-5)


def list_files():
    """Asset id, session id, subject id, path and size of every NWB file of the pinned version."""
    out, url = [], f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=200"
    while url:
        with urllib.request.urlopen(url) as r:
            d = json.load(r)
        out += d["results"]
        url = d["next"]
    df = pd.DataFrame([{"asset_id": a["asset_id"], "path": a["path"], "gb": a["size"] / 1e9} for a in out])
    df["session"] = df.path.str.extract(r"ses-(\d+)")[0].astype(int)
    df["subject"] = df.path.str.extract(r"sub-([^/_]+)")[0]
    return df.sort_values("session").reset_index(drop=True)


def text(x):
    x = np.ravel(x)[0] if isinstance(x, np.ndarray) else x
    return x.decode() if isinstance(x, bytes) else str(x)


def read_meta(f):
    """What the file itself says about the cell, with no reference to the paper's tables."""
    sub, src = f["general/subject"], f.get("general/source_script")
    ser = [g for g in f["acquisition"].values() if "neurodata_type" in g.attrs]
    kinds = [text(g.attrs["neurodata_type"]) for g in ser]
    cc = [g for g, k in zip(ser, kinds) if k == "CurrentClampSeries"]
    return {
        "institution": text(f["general/institution"][()]) if "general/institution" in f else "",
        "age_yr": text(sub["age"][()]) if "age" in sub else "",
        "sex": text(sub["sex"][()]) if "sex" in sub else "",
        "start": text(f["session_start_time"][()]),
        "source_name": text(src.attrs.get("file_name", "")) if src is not None else "",
        "session_description": text(f["session_description"][()]),
        "n_current_clamp": len(cc), "n_voltage_clamp": kinds.count("VoltageClampSeries"),
        "rate_khz": float(cc[0]["starting_time"].attrs["rate"]) / 1e3 if cc else np.nan,
        "codes": pd.Series([text(g.attrs.get("stimulus_description", "")) for g in cc], dtype=str).value_counts().to_dict(),
        "nucleated": any("nuc" in text(g.attrs.get("stimulus_description", "")).lower() for g in ser),
    }


SCAN = re.compile(r"depth|lobe|paradigm|cultur|acute|slice|subclass|supertype|cell.?type|layer|cluster|cortex|cortical", re.I)
SAVED = re.compile(r"Saving experiment data in NWB format to [^\r\n]*?[\\/]([^\\/\r\n]+)\.nwb", re.I)


def scan_metadata(f):
    """The metadata fields of a file, the words in them that could name a cell's depth, lobe, slice paradigm or
    type, the name of the last file that the acquisition log says the recording was saved to, and every number
    of nine or ten digits in them (the length of the paper's cell_id).

    Read is all of the file's top level and of `general`, but not the lab notebook, the stimulus sets and the
    test pulses, which hold the settings of the amplifier, or the index of the sweep table."""
    found = {}

    def add(name, o):
        found[re.sub(r"\d+", "#", name)] = "\n".join(text(v) for v in np.ravel(o[()])) if (
            isinstance(o, h5py.Dataset) and o.dtype.kind in "OSU" and o.size <= 20000 and "sweep_table" not in name) else ""

    for k in f:
        if isinstance(f[k], h5py.Dataset):
            add(k, f[k])
    for k, o in f["general"].items():
        if k not in ("labnotebook", "stimsets", "testpulse"):
            add(k, o)
            if isinstance(o, h5py.Group):
                o.visititems(lambda n, q, k=k: add(f"{k}/{n}", q))
    words = set()
    for k, v in found.items():
        for t in (k, v):
            for m in SCAN.finditer(t):
                a, b = m.span()
                while a and (t[a - 1].isalnum() or t[a - 1] == "_"):
                    a -= 1
                while b < len(t) and (t[b].isalnum() or t[b] == "_"):
                    b += 1
                words.add((k, t[a:b]))
    saved = SAVED.findall(found.get("data_collection", ""))
    return {"fields": sorted(found), "words": sorted(words), "saved_name": saved[-1] if saved else "",
            "numbers": sorted({int(n) for v in found.values() for n in re.findall(r"(?<!\d)\d{9,10}(?!\d)", v)})}


def read_sweeps(f):
    """Current-clamp sweeps of the three stimulus shapes: number, kind, Sweep, bridge (MOhm), bias (pA)."""
    stim = {k.split("_")[1]: k for k in f["stimulus/presentation"]}
    out = []
    for k in sorted(f["acquisition"]):
        g = f["acquisition"][k]
        if text(g.attrs["neurodata_type"]) != "CurrentClampSeries":
            continue
        code, n = text(g.attrs["stimulus_description"]), k.split("_")[1]
        kind = next((a for a, p in KINDS if re.match(p, code)), None)
        if kind is None or n not in stim:
            continue
        fs = float(g["starting_time"].attrs["rate"])
        s = f["stimulus/presentation"][stim[n]]
        v = g["data"][()].astype(float) * float(g["data"].attrs["conversion"]) * 1e3
        i = s["data"][()].astype(float) * float(s["data"].attrs["conversion"]) * 1e12
        used = np.flatnonzero(v)
        if len(used):
            v[used[-1] + 1:] = np.nan  # an interrupted sweep is padded with zeros
        m = min(len(v), len(i))
        try:
            sw = Sweep(np.arange(m) / fs, v[:m], i[:m], "CurrentClamp", fs, int(n))
        except Exception:
            continue
        out.append((int(n), kind, sw, *(float(np.ravel(g[q])[0]) if q in g else np.nan
                                        for q in ("bridge_balance", "bias_current"))))
    return out


def passes_qc(kind, sw, bridge, bias):
    """STAR Methods, Patch clamp recording: bridge below 20 MOhm, bias current within 100 pA of zero,
    noise below 0.07 mV rms (1.5 ms) and 0.5 mV rms (500 ms), sweep complete."""
    if bridge >= 20 or abs(bias) > 100:
        return False
    e = sw.epochs
    if e["recording"] is None or e["stim"] is None or e["experiment"] is None:
        return False
    if kind != "ramp" and e["recording"][1] < e["experiment"][1]:
        return False
    sw.select_epoch("recording")
    try:
        q = qcx.current_clamp_sweep_qc_features(sw, kind == "ramp")
    except Exception:
        return False
    return (q["pre_noise_rms_mv"] < 0.07 and q["slow_noise_rms_mv"] < 0.5
            and (kind == "ramp" or q["post_noise_rms_mv"] < 0.07))


class _Set:
    """The one method of an IPFX data set that its preprocessing calls."""

    def __init__(self, sweeps):
        self.sweeps = sweeps

    def sweep_set(self, numbers):
        return SweepSet([self.sweeps[n] for n in numbers])


def long_square(sweeps, r):
    """Features of the 1 s current steps, named as in the paper's feature table."""
    sset, b, _, timing = su.preprocess_long_square_sweeps(_Set(sweeps), sorted(sweeps))
    spiking = b["spiking_sweeps"].sort_values("stim_amp", kind="stable")
    rheo, hero, spikes, allsw = b["rheobase_sweep"], b["hero_sweep"], b["spikes_set"], b["sweeps"]
    first = spikes[rheo.name].iloc[0]
    r.update(rheobase_i=b["rheobase_i"], fi_slope_all=b["fi_fit_slope"], combined_tau=b["tau"],
             combined_sag=b["sag"], sag_at_mv=b["vm_for_sag"], combined_baseline=b["v_baseline"],
             latency=rheo["latency"], avg_rate=hero["avg_rate"], mean_isi=hero["mean_isi"],
             first_isi_inv=1 / hero["first_isi"], hero_above_rheo=hero["stim_amp"] - b["rheobase_i"],
             n_long=len(sweeps), n_spiking=len(spiking))
    for a in AP:
        r["combined_" + AP_NAME.get(a, a)] = first.get(a, np.nan)
    r["combined_ap_height"] = first["peak_v"] - first["threshold_v"]
    r["trough_slowdeltav"] = first["trough_v"] - first["fast_trough_v"]
    r["adapt_mean"] = np.nanmean(spiking.adapt) if spiking.adapt.notna().any() else np.nan
    # F-I slope: the Methods name the spiking sweeps up to rheobase + 80 pA. IPFX's own fit takes every
    # spiking sweep (fi_slope_all), and that is what the paper's table holds.
    near = spiking[spiking.stim_amp <= b["rheobase_i"] + 80.5].groupby("stim_amp").avg_rate.mean()
    r["fi_fit_slope"] = np.polyfit(near.index, near.values, 1)[0] if len(near) > 1 else np.nan
    # steady-state input resistance: end-of-step voltage against current, -90 pA to below 0
    amp, vss = [], []
    for j in allsw.index[(allsw.stim_amp < 0) & (allsw.stim_amp >= -90.5) & (allsw.avg_rate == 0)]:
        z, end = sset.sweeps[j], np.searchsorted(sset.sweeps[j].t, timing[j].end)
        amp.append(allsw.stim_amp[j])
        vss.append(np.nanmean(z.v[end - int(0.1 * z.sampling_rate):end]))
    r["combined_input_resistance_SS"] = (np.polyfit(amp, vss, 1)[0] * 1e3
                                         if len(set(np.round(amp))) > 1 else np.nan)
    # intervals of the sweeps with at least four spikes, from the lowest current up
    r["isis"] = [(float(x.stim_amp), np.diff(spikes[x.name].threshold_t.values).tolist())
                 for _, x in spiking.iterrows() if len(spikes[x.name]) >= 4][:4]
    r["fi"] = [(float(a), float(c)) for a, c in zip(spiking.stim_amp, spiking.avg_rate)]
    z = sset.sweeps[rheo.name]
    r["wave"] = np.interp(z.t[int(first.peak_index)] + WAVE_T, z.t, z.v)


def cell_features(sweeps):
    by = {}
    for n, kind, sw, *_ in sweeps:
        by.setdefault(kind, {})[n] = sw
    r = {}
    if "long" in by:
        try:
            long_square(by["long"], r)
        except Exception as e:
            r["error_long"] = repr(e)[:150]
    for kind, fn in (("short", su.preprocess_short_square_sweeps), ("ramp", su.preprocess_ramp_sweeps)):
        if kind in by:
            try:
                an = fn(_Set(by[kind]), sorted(by[kind]))[2]
                for a, v in an.mean_features_first_spike(an._spikes_set, AP).items():
                    r[f"{kind}_{AP_NAME.get(a, a)}"] = v
                r[f"{kind}_ap_height"] = r[f"{kind}_ap_peak"] - r[f"{kind}_ap_threshold"]
            except Exception as e:
                r["error_" + kind] = repr(e)[:150]
    if r.get("isis"):
        # Methods: first against third, on the lowest sweep with at least four spikes. The paper's table holds
        # the fourth interval over the first, on the lowest sweep with at least five spikes.
        k = r["isis"][0][1]
        r["isi_adapt_ratio"] = k[2] / k[0]
        r["isi_ratio_4th"] = next((k[3] / k[0] for _, k in r["isis"] if len(k) >= 4), np.nan)
    return r


def one_cell(row):
    """All features of one file; `qc` holds the features from the sweeps that pass the Methods' QC."""
    out = {"session": row["session"]}
    for attempt in range(4):
        try:
            url = f"{API}/assets/{row['asset_id']}/download/"
            with h5py.File(remfile.File(url), "r") as f:
                out.update(read_meta(f))
                out.update(scan_metadata(f))
                sweeps = read_sweeps(f)
            break
        except Exception as e:
            out["error_read"] = repr(e)[:150]
            time.sleep(5 * (attempt + 1))
    else:
        return out
    out.pop("error_read", None)
    if sweeps:
        first = sweeps[0][2]
        first.select_epoch("recording")
        stim = first.epochs["stim"]
        out["rmp_first"] = float(np.nanmean(first.v[: stim[0] if stim else None]))
    out.update(cell_features(sweeps))
    good = [s for s in sweeps if passes_qc(s[1], *s[2:])]
    out["n_sweeps"], out["n_pass"] = len(sweeps), len(good)
    out["qc"] = {k: v for k, v in cell_features(good).items() if np.isscalar(v)}
    return out


def open_file(asset_id):
    return h5py.File(remfile.File(f"{API}/assets/{asset_id}/download/"), "r")


def example(asset_id):
    """The sweeps behind rheobase, sag and time constant of one file, with what IPFX detected on them."""
    with open_file(asset_id) as f:
        sweeps = {n: sw for n, kind, sw, *_ in read_sweeps(f) if kind == "long"}
    sset, b, an, timing = su.preprocess_long_square_sweeps(_Set(sweeps), sorted(sweeps))
    tab, rheo, j = b["sweeps"], b["rheobase_sweep"].name, 0
    out = {"rheobase": (sset.sweeps[rheo].t, sset.sweeps[rheo].v, b["rheobase_i"]), "spikes": b["spikes_set"][rheo],
           "start": timing[rheo].start, "end": timing[rheo].end, "sag": b["sag"], "tau": b["tau"], "fits": []}
    sub = b["subthreshold_membrane_property_sweeps"]
    j = (sub["peak_deflect"].apply(lambda x: x[0]) + 100).abs().idxmin()  # the sweep IPFX takes sag from
    z = sset.sweeps[j]
    v0, vmin, (t0, t1) = tab.v_baseline[j], sub.peak_deflect[j], (timing[j].start, timing[j].end)
    late = (z.t > t1 - 0.03) & (z.t < t1)
    out["sag_sweep"] = (z.t, z.v, tab.stim_amp[j], v0, vmin[0], z.t[vmin[1]], np.nanmean(z.v[late]))
    for k in sub.index[np.isfinite(sub.tau.astype(float))]:
        z, i0 = sset.sweeps[k], np.searchsorted(sset.sweeps[k].t, timing[k].start)
        base, (pk, ip) = tab.v_baseline[k], sub.peak_deflect[k]
        i1 = i0 + int(np.flatnonzero(z.v[i0:] <= base + 0.1 * (pk - base))[0])  # IPFX fits from a tenth of the deflection
        a, inv, y0 = subf.fit_membrane_time_constant(z.t, z.v, z.t[i1], z.t[ip])
        x = z.t[i1:ip]
        out["fits"].append((x - timing[k].start, z.v[i1:ip], y0 + a * np.exp(-inv * (x - x[0])), 1 / inv, tab.stim_amp[k]))
    return out


def k_currents(asset_id):
    """Potassium currents (pA) of a nucleated patch at the highest step that can be used, +70 mV where possible
    (STAR Methods, Patch clamp recording).

    Total current is the family of steps from -90 mV, the delayed rectifier current IK the same family after a
    prepulse, and the A-type current IA their difference. Leak is the response to the -10 mV steps, scaled. The
    paper does not say where on the trace the currents are read: here the largest value from 2 ms after the step
    (IA within its first 200 ms), a standard choice that decides no outcome. Also lists fields for a patch size.
    """
    fam = {"total": {}, "prepulse": {}, "leak": []}
    with open_file(asset_id) as f:
        stim, size = {k.split("_")[1]: k for k in f["stimulus/presentation"]}, []
        f.visit(lambda n: size.append(n) if any(w in n.lower() for w in ("area", "surface", "diameter")) else None)
        for k in sorted(f["acquisition"]):
            g = f["acquisition"][k]
            m = re.match(r"Nuc_?VC_?(LS_DA|LS0|LS_Leak|LS1Leak|prepulse)", text(g.attrs.get("stimulus_description", "")))
            if not m or k.split("_")[1] not in stim:
                continue
            s, fs = f["stimulus/presentation"][stim[k.split("_")[1]]], float(g["starting_time"].attrs["rate"])
            cmd = s["data"][()].astype(float) * float(s["data"].attrs["conversion"]) * 1e3
            cur = g["data"][()].astype(float) * float(g["data"].attrs["conversion"]) * 1e12
            jump = np.flatnonzero(np.abs(np.diff(cmd)) > 1) + 1
            if len(cmd) != len(cur) or not np.isfinite(cur).all() or len(jump) < 4:
                continue
            on = jump[-1] - int(round(fs))  # every test step lasts 1 s and ends with the last jump
            pre = on - int(0.13 * fs)  # before the 100 to 125 ms prepulse
            hold, step = cmd[pre], cmd[on + 5] - cmd[pre]
            x = cur[on:on + int(fs * .99)] - np.median(cur[pre - int(0.05 * fs):pre])
            kind = "leak" if "Leak" in m[1] else "prepulse" if "pre" in m[1] else "total"
            if kind == "leak":
                fam["leak"].append(np.median(x[len(x) // 2:]) / step)
            else:
                fam[kind][round(step)] = (x, fs)
    leak = np.median(fam["leak"]) if fam["leak"] else np.nan
    for top in sorted(set(fam["total"]) & set(fam["prepulse"]), reverse=True):
        (a, fs), (b, _) = fam["total"][top], fam["prepulse"][top]
        lo, hi, w = int(.002 * fs), int(.2 * fs), max(1, int(.001 * fs))
        tot, ik, ia = (np.convolve(y, np.ones(w) / w, "same") for y in (a - leak * top, b - leak * top, a - b))
        tot, ik, ia = tot[lo:-w].max(), ik[lo:-w].max(), ia[lo:hi].max()
        if 0 < ik <= tot and ia > 0:  # after the seal is lost, the later family (prepulse) exceeds the total
            return {"step to mV": top - 90, "I total": tot, "IK": ik, "IA": ia, "IA/IK": ia / ik, "leak nS": leak, "size fields": size}
    return {"leak nS": leak, "size fields": size}


def extract(files, workers=4):
    """One record per file. A fresh process per few files keeps the memory bounded."""
    rows = files[["asset_id", "session"]].to_dict("records")
    with ProcessPoolExecutor(workers, max_tasks_per_child=4) as p:
        return list(p.map(one_cell, rows))
