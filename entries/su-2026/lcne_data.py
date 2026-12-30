"""Streaming readers for dandisets 001950 and 001893 (nothing is written to disk)."""
import re
import time
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests

API = "https://api.dandiarchive.org/api"
PHYS = ("001950", "0.260928.2230")    # in vivo physiology and behaviour
PATCH = ("001893", "0.260817.1647")   # Patch-seq

P = "(response_cond_laser)"
OPTO = {  # short name -> column of the units table
    "p_max": "maximum_increase_of_p" + P, "lat": "spike_latency_at_maximum_p" + P,
    "eu": "waveform_euclidean_distance_at_maximum_p" + P,
    "corr": "waveform_correlation_at_maximum_p" + P,
    "n_pass": "number_of_pulses_passing_in_opto_tagging", "peak": "peak", "qc": "default_qc",
    "isi": "isi_violations_ratio", "loc": "location_along_probe", "presence": "presence_ratio",
    "ampcut": "amplitude_cutoff", "lratio": "l_ratio", "x": "x_coordinate_in_ccf_space",
    "y": "y_coordinate_in_ccf_space", "z": "z_coordinate_in_ccf_space",
}
TRIAL_COLS = ["start_time", "stop_time", "goCue_start_time", "animal_response", "rewarded_historyL",
              "rewarded_historyR", "reward_outcome_time", "reward_delay", "auto_manual_trial",
              "extra_reward", "trial_type", "ITI_duration", "reward_probabilityL",
              "reward_probabilityR"]


TONGUE_COLS = ["start_time", "end_time", "duration", "has_lick", "total_distance", "peak_velocity", "max_x_from_jaw",
               "max_y_from_jaw", "max_y_from_jaw_x", "startpoint_x", "startpoint_y"]


def get(url, **kw):
    for k in range(8):
        try:
            r = requests.get(url, timeout=60, **kw)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if k == 7:
                raise
            time.sleep(min(2 ** k, 30))


def assets(dandiset, version):
    url = f"{API}/dandisets/{dandiset}/versions/{version}/assets/?page_size=1000"
    out = []
    while url:
        r = get(url).json()
        out += r["results"]
        url = r["next"]
    return sorted(out, key=lambda a: a["path"])


def asset_url(dandiset, version, asset_id):
    # the redirect target is signed for GET only, so it is read from the header and not followed
    u = f"{API}/dandisets/{dandiset}/versions/{version}/assets/{asset_id}/download/"
    r = requests.head(u, allow_redirects=False, timeout=60)
    r.raise_for_status()
    return r.headers["Location"]


def open_nwb(dandiset, version, asset_id):
    return h5py.File(remfile.File(asset_url(dandiset, version, asset_id)), "r")


def _num(d):
    v = d[()]
    if v.dtype == object:
        v = np.array([x.decode() if isinstance(x, bytes) else x for x in v])
        if set(np.unique(v.astype(str))) <= {"True", "False", "1", "0", "nan", "None"}:
            return np.isin(v.astype(str), ["True", "1"]).astype(float)
        return pd.to_numeric(pd.Series(v), errors="coerce").to_numpy()
    return v.astype(float)


def _series(g):
    return g["timestamps"][()].astype(float), g["data"][()].astype(float)


def load_session(a):
    """One file of 001950, reduced to what the claims need."""
    for k in range(4):
        try:
            return _load_session(a)
        except Exception as e:  # network errors surface under several types
            err = repr(e)
            time.sleep(2 ** k)
    return {"path": a["path"], "error": err}


def _load_session(a):
    f = open_nwb(*PHYS, a["asset_id"])
    m = re.match(r"sub-(.*?)/.*_ses-(.*?)_(.*)\.nwb", a["path"])
    s = {"path": a["path"], "mouse": m[1], "ses": m[2], "kind": m[3], "tt": m[1].startswith("ZS"),
         "sex": f["general/subject/sex"][()].decode(), "bytes": a["size"]}
    if "intervals/trials" in f:
        t = f["intervals/trials"]
        d = {}
        for c in TRIAL_COLS:
            if c in t:
                v = t[c][()]
                d[c] = [x.decode() if isinstance(x, bytes) else x for x in v] if v.dtype == object else v
        s["trials"] = pd.DataFrame(d)
    acq = f["acquisition"]
    s["licks"] = {k: np.sort(acq[f"{n}_lick_time/timestamps"][()].astype(float))
                  if f"{n}_lick_time" in acq else np.array([]) for k, n in (("L", "left"), ("R", "right"))}
    for name, key in (("fp", "G_PL-L_tri-exp_mc"), ("iso", "Iso_PL-L_tri-exp_mc")):
        if key in acq:
            s[name] = _series(acq[key])
    beh = f.get("processing/behavior", {})
    if "pupil_diameter" in beh:
        s["pupil"] = _series(beh["pupil_diameter"])
    if "tongue_movements" in beh:
        g = beh["tongue_movements"]
        s["tongue"] = pd.DataFrame({c: _num(g[c]) for c in TONGUE_COLS})
    # descriptions and columns, for the data check
    text = lambda x: x.decode() if isinstance(x, bytes) else str(x)
    if "right_lick_time" in acq:
        s["right_lick_text"] = text(acq["right_lick_time"].attrs.get("description", ""))
    if "intervals/trials/reward_outcome_time" in f:
        s["outcome_text"] = text(f["intervals/trials/reward_outcome_time"].attrs.get("description", ""))
    if "units" in f:
        s["unit_columns"] = [text(c) for c in f["units"].attrs["colnames"]]
        s["units"], s["n_units"] = _units(f["units"], a.get("also", ()))
        meta = f["general/aind_metadata/json_data"][()] if "general/aind_metadata/json_data" in f else b""
        s["probe"] = sorted(set(re.findall(r'Neuropixels \d[^"\\]*', text(meta))))    # the rig's own metadata
        s["objects"] = sorted([f"{k}/{x}" for k in ("acquisition", "processing/behavior", "intervals") if k in f for x in f[k]])
    f.close()
    return s


def _units(u, also=()):
    """Optotagged units of one file; `also` names units to read whatever their tagging columns say
    (the authors' list, for a comparison), which are marked tagged = False when they fail."""
    n = u["id"].shape[0]
    ident = [x.decode() if isinstance(x, bytes) else (f"{x:g}" if isinstance(x, (float, np.floating)) else str(x))
             for x in u["unit_id"][()]]
    d = pd.DataFrame({"unit": ident})
    for k, c in OPTO.items():
        d[k] = _num(u[c]) if c in u else np.nan
    # optotagged by the code's loosest set (metrics/basic_ephys.json and waveform_all.json)
    keep = (d.p_max.between(.55, 1) & d.lat.between(.002, .02) & d.eu.between(0, .35)
            & d["corr"].between(.95, 1) & (d.qc == 1) & d.n_pass.between(4.5, 6)
            & ~(d.isi > .5) & (d["loc"] >= 0))
    d["tagged"] = keep
    dev = "device_name"
    d["device"] = [x.decode() if isinstance(x, bytes) else str(x) for x in u[dev][()]] if dev in u else "not given"
    d = d[keep | d.unit.isin(also)].copy()
    if len(d):
        idx = np.r_[0, u["spike_times_index"][()].astype(np.int64)]
        d["spikes"] = [np.sort(u["spike_times"][idx[i]:idx[i + 1]].astype(float)) for i in d.index]
        wf = []
        for i in d.index:
            w = u["waveform_mean"][i]          # samples x channels, uV
            wf.append(w[:, np.nanargmax(np.ptp(w, axis=0))] if np.isfinite(w).any() else w[:, 0])
        d["wave"] = wf
        # 90-sample waveform on the peak channel, peak at sample 30, as the code's wf_raw
        k, q = "peak_waveform_aligned_fake_raw", "peak_of_fake_raw_waveform"
        d["wraw"] = [u[k][i].astype(float) for i in d.index] if k in u and u[k].shape[1:] == (90,) else [None] * len(d)
        d["wpeak"] = _num(u[q])[d.index] if q in u else np.nan
    return d.reset_index(drop=True), n


def load_all(asset_list, fn, workers=8):
    # largest files first, so that no worker ends on a long one
    order = np.argsort([-a["size"] for a in asset_list])
    with ProcessPoolExecutor(workers) as ex:
        out = list(ex.map(fn, [asset_list[i] for i in order]))
    res = [None] * len(order)
    for i, o in zip(order, out):
        res[i] = o
    return res
