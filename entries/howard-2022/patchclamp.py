"""Loading and IPFX features for the current-clamp recordings of dandisets 000292 and 000293.

Howard et al. (2022), GigaScience, doi:10.1093/gigascience/giac108. Each NWB file holds one series
of long current steps in one cell. Files are streamed from the archive at the pinned version into
memory, one at a time; nothing is written to disk.

Where the methods come from:

- Features are computed by IPFX 1.0.3 itself, the version the paper's environment.yml pins, called as
  the paper's notebook 07 calls it (github.com/derekhoward/nwb_conversion, commit in CODE_COMMIT).
  Later IPFX versions compute input resistance and sag differently, so the version matters.
- The current floor for input resistance and the baseline interval are the claims file's readings
  F1 (-500 pA and 0.05 s for the recordings of the lab's earlier table, -100 pA and 0.0001 s for the
  others), F2 (-100 pA for all) and F3 (-500 pA for all).
- Stimulus onset and offset follow the paper's code (utils.py, get_stim_info): the first and last
  sample at which the current, rounded to 1 pA, equals its value at sample 5000, taken from the last
  sweep. `half_amplitude_window` is a check on it, not a choice of the paper: the crossing of half
  the largest step.
- Values are taken as stored, in mV and pA. The conversion factors and units in the files are
  inconsistent (see the notebook) and are not applied.
- `mains_peak` is a check of the sampling rates added here: 60 Hz is the mains frequency in Toronto.
"""
import hashlib
import io
import json
import logging
import re
import warnings
from multiprocessing import Pool

import h5py
import numpy as np
import pandas as pd
import pynwb
import remfile
import requests
from scipy import stats

import ipfx.stimulus_protocol_analysis as spa
from ipfx.feature_extractor import SpikeFeatureExtractor, SpikeTrainFeatureExtractor
from ipfx.sweep import Sweep, SweepSet

MOUSE, HUMAN = "000292", "000293"
VERSION = "0.220708.1652"          # the version the paper cites, for both dandisets
API = "https://api.dandiarchive.org/api/dandisets/{}/versions/" + VERSION + "/"
CODE_COMMIT = "4d96fd5fc31438c5110c0521b53012f1e7d6c6e6"
CODE = "https://raw.githubusercontent.com/derekhoward/nwb_conversion/" + CODE_COMMIT + "/"
LAB_COMMIT = "aff2e23987bb657bae78d43fbc090c49b8ea3feb"
LAB_TABLE = ("https://raw.githubusercontent.com/stripathy/valiante_lab_abf_process/" + LAB_COMMIT
             + "/output_files/cell_final_raw_meta_df.csv")
FEATURES = ["rin", "sag", "width", "rate"]


def get(url):
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    return r


def list_assets(dandiset):
    url, out = API.format(dandiset) + "assets/?page_size=1000&metadata=true", []
    while url:
        page = get(url).json()
        out += [(dandiset, a) for a in page["results"]]
        url = page["next"]
    return out


def recording_id(path):
    """The ABF file name, as the paper's table writes it: 2019_11_26_0094 or 18320021."""
    return re.search(r"(\d{4}-\d\d-\d\d-\d{4}|[0-9o]{8})_icephys", path).group(1).replace("-", "_")


def load(asset):
    """One recording: metadata, and voltage (mV) and current (pA) per sweep in sweep order."""
    dandiset, a = asset
    url = [u for u in a["metadata"]["contentUrl"] if "s3" in u][0]
    # The files are 1 to 6 MB and are read whole, so one request each.
    f = h5py.File(remfile.File(url, _min_chunk_size=a["size"] + 1, size=a["size"]), "r")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        nwb = pynwb.NWBHDF5IO(path=f.filename, file=f, mode="r").read()
    resp = {int(s.sweep_number): s for s in nwb.acquisition.values()}
    stim = {int(s.sweep_number): s for s in nwb.stimulus.values()}
    if sorted(resp) != sorted(stim):
        raise ValueError(a["path"] + ": responses and stimuli differ in sweep numbers")
    order = sorted(resp)
    first_v, first_i = resp[order[0]], stim[order[0]]
    try:
        note = json.loads(first_v.description).get("comments") or [""]
    except ValueError:
        note = [""]
    return {
        "id": recording_id(a["path"]), "dandiset": dandiset, "path": a["path"],
        "subject_id": nwb.subject.subject_id, "age": nwb.subject.age, "sex": nwb.subject.sex,
        "species": nwb.subject.species, "description": nwb.subject.description,
        "start": nwb.session_start_time, "rate_hz": float(first_v.rate),
        "comment": (note[0] if isinstance(note, list) else note or "").strip(),
        "v_label": "{} x{:g} {}".format(type(first_v).__name__, first_v.conversion, first_v.unit),
        "i_label": "{} x{:g} {}".format(type(first_i).__name__, first_i.conversion, first_i.unit),
        "sweeps": order, "v": [resp[k].data[:] for k in order], "i": [stim[k].data[:] for k in order]}


def code_window(rec):
    """Onset and offset (s) by the rule of the paper's utils.get_stim_info."""
    start = end = None
    for i in rec["i"]:
        rounded = np.round(i)
        on = np.flatnonzero(rounded == rounded[5000])
        start, end = on[0] / rec["rate_hz"], on[-1] / rec["rate_hz"]
    return start, end


def half_amplitude_window(rec):
    """Onset and offset (s) where the largest step crosses half its size, and each sweep's step (pA)."""
    start, end = code_window(rec)
    a, b = int(start * rec["rate_hz"]) + 50, int(end * rec["rate_hz"]) - 50
    steps = np.array([np.median(i[a:b]) - np.median(i[:200]) for i in rec["i"]])
    k = int(np.argmax(np.abs(steps)))
    on = np.flatnonzero((rec["i"][k] - np.median(rec["i"][k][:200])) / steps[k] > 0.5)
    return on[0] / rec["rate_hz"], on[-1] / rec["rate_hz"], steps


def analyze(rec, start, end, floor, baseline_interval):
    """IPFX LongSquareAnalysis as notebook 07 runs it, and the features the paper compares."""
    sweeps = SweepSet([Sweep(t=np.arange(len(v)) / rec["rate_hz"], v=v, i=i, clamp_mode="CurrentClamp",
                             sampling_rate=rec["rate_hz"], sweep_number=n)
                       for v, i, n in zip(rec["v"], rec["i"], rec["sweeps"])])
    sweeps.select_epoch("recording")
    out = spa.LongSquareAnalysis(
        SpikeFeatureExtractor(start=start, end=end, filter=1),
        SpikeTrainFeatureExtractor(start=start, end=end, baseline_interval=baseline_interval),
        subthresh_min_amp=floor).analyze(sweeps)
    spike = out["spikes_set"][out["rheobase_sweep"].name].iloc[0]
    baseline = out["sweeps"]["v_baseline"]
    return {"rin": out["input_resistance"], "sag": out["sag"], "width": spike["width"] * 1000,
            "rate": out["hero_sweep"]["avg_rate"], "rheobase": out["rheobase_sweep"]["stim_amp"],
            "peak": spike["peak_v"], "threshold": spike["threshold_v"], "v0": baseline.iloc[0],
            "drift": (baseline - baseline.iloc[0]).abs().max(),
            "n_rin": len(out["subthreshold_membrane_property_sweeps"]),
            "spikes": [len(s) for s in out["spikes_set"]]}


def mains_peak(rec, start, end):
    """The strongest spectral peak between 35 and 90 Hz (Hz, and its ratio to the median power)."""
    fs, n, power = rec["rate_hz"], 2 ** 19, 0
    freq = np.fft.rfftfreq(n, 1 / fs)
    for v in rec["v"]:
        for seg in (v[int((end + 0.15) * fs):], v[int((start + 0.25) * fs):int(end * fs) - 5]):
            if len(seg) < 4000 or np.ptp(seg) > 6:      # too short, or holds spikes
                continue
            x = np.arange(len(seg))
            seg = seg - np.polyval(np.polyfit(x, seg, 2), x)
            power = power + np.abs(np.fft.rfft(seg * np.hanning(len(seg)), n)) ** 2
    if np.isscalar(power):
        return np.nan, np.nan
    band = (freq > 35) & (freq < 90)
    k = np.argmax(power[band])
    return freq[band][k], power[band][k] / np.median(power[band])


def process(args):
    """Everything the notebook uses from one recording, without its traces."""
    asset, lab_ids = args
    logging.disable(logging.CRITICAL)
    warnings.simplefilter("ignore")
    rec = load(asset)
    out = {k: v for k, v in rec.items() if k not in ("v", "i")}
    out["n_sweeps"], out["lab_group"] = len(rec["v"]), rec["id"] in lab_ids
    out["v_min"] = min(v.min() for v in rec["v"])
    out["v_max"] = max(v.max() for v in rec["v"])
    out["hash"] = hashlib.md5(b"".join(v.tobytes() for v in rec["v"])).hexdigest()
    s, e = code_window(rec)
    hs, he, steps = half_amplitude_window(rec)
    out.update(start_s=s, end_s=e, half_start=hs, half_end=he, steps=steps)
    interval = 0.05 if out["lab_group"] else 0.0001
    f1 = -500.0 if out["lab_group"] else -100.0
    runs = {"F1": (s, e, f1, interval), "F2": (s, e, -100.0, interval), "F3": (s, e, -500.0, interval),
            "half": (hs, he, f1, interval), "qc": (s, e, -100.0, 0.0001)}
    if s >= 0.05:                                       # else no 0.05 s of baseline before the step
        runs["qc50"] = (s, e, -100.0, 0.05)
    done = {}                                           # several readings coincide for a recording
    for name, a in runs.items():
        if a not in done:
            done[a] = analyze(rec, *a)
        for k, v in done[a].items():
            out[name + "_" + k] = v
    out["mains_hz"], out["mains_ratio"] = mains_peak(rec, s, e)
    return out


def lab_table():
    t = pd.read_csv(io.StringIO(get(LAB_TABLE).text), index_col=0)
    t.index = t.cell_id.str.replace(r"\.abf$", "")
    return t


def load_all(processes=4):
    lab = lab_table()
    assets = list_assets(MOUSE) + list_assets(HUMAN)
    with Pool(processes) as pool:
        rows = pool.map(process, [(a, set(lab.index)) for a in assets], chunksize=3)
    return pd.DataFrame(rows).set_index("id"), lab, assets


def paper_table():
    """The paper's per-recording metadata (its reference 37)."""
    t = pd.read_csv(io.StringIO(get(CODE + "data/processed/meta/metadata.csv").text), dtype={"file_id": str})
    t["key"] = t.dandi_id.str.replace(r"[_.]", "-")
    return t


def paper_patient_map():
    """Recording to patient number, from the dictionaries of the paper's notebook 01."""
    cells = get(CODE + "01-clean_metadata.ipynb").json()["cells"]
    src = [s for s in ("".join(c["source"]) for c in cells) if "idmap_h19 = {" in s][0]
    return {k: v for k, v in re.findall(r'"([0-9o_]+)": (\d{4})', src)}


def welch(a, b):
    """R's t.test(a, b): two-sided, unequal variances."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    df = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    diff, half = a.mean() - b.mean(), stats.t.ppf(0.975, df) * np.sqrt(va + vb)
    t = diff / np.sqrt(va + vb)
    return {"mean_a": a.mean(), "sd_a": a.std(ddof=1), "n_a": len(a), "mean_b": b.mean(),
            "sd_b": b.std(ddof=1), "n_b": len(b), "diff": diff, "lo": diff - half, "hi": diff + half,
            "t": t, "df": df, "p": 2 * stats.t.sf(abs(t), df)}
