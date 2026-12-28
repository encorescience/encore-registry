"""Loading and IPFX features for the current-clamp recordings of dandisets 000292 and 000293.

Howard et al. (2022), GigaScience, doi:10.1093/gigascience/giac108. Each NWB file holds one series
of long current steps in one cell. Files are streamed from the archive at the pinned version into
memory, one at a time; nothing is written to disk.

Where the methods come from:

- Features are computed by IPFX 1.0.3 itself, the version the paper's environment.yml pins, called as
  the paper's notebook 07 calls it (github.com/derekhoward/nwb_conversion, commit in CODE_COMMIT).
- The current floor for input resistance and the baseline interval are the claims file's readings
  F1 (-500 pA and 0.05 s for the recordings of the lab's earlier table, -100 pA and 0.0001 s for the
  others), F2 (-100 pA for all) and F3 (-500 pA for all). The claims file sets no interval for F2 and
  F3. They keep the interval of the recording's group; F2s and F3s use 0.0001 s for every recording,
  F2l and F3l 0.05 s for every recording with that much time before the step. The interval enters the
  input resistance only where a single sweep qualifies.
- Stimulus onset and offset follow the paper's code (utils.py, get_stim_info): the first and last
  sample at which the current, rounded to 1 pA, equals its value at sample 5000, taken from the last
  sweep. `half_amplitude_window` is a check on it, not a choice of the paper: the crossing of half
  the largest step.
- Values are taken as stored, in mV and pA. The conversion factors and units in the files are
  inconsistent (see the notebook) and are not applied.
- `harmonics` is a check of the sampling rates added here: 60 Hz is the mains frequency in Toronto,
  and mains interference has its odd harmonics at 180 and 300 Hz. With a rate stored at half its true
  value these three would appear at 30, 90 and 150 Hz.
- `solution_sheet` and `rig_sheet_2019` read sheets that the paper's notebook 01 reads. They are used only
  to check the solution labels and the cell numbers of the files.
- `unscale` corrects the four mouse recordings of 2018 whose voltage scale is wrong. The paper's
  notebooks 02 and 04 choose the voltage gain of a recording by comparing its first sample, times each
  gain of a list, plus the offset typed at the rig, with the typed resting potential. The correction
  halves the gain and reverses the sign of the offset; the notebook tests it on the resting potential.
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
SHEETS = "data/raw/Metadata/"                      # the rig sheets, in the paper's repository
PATIENTS = "data/raw/Demographic_information/"      # the patient sheets, in the same place
LAB_COMMIT = "aff2e23987bb657bae78d43fbc090c49b8ea3feb"
LAB_TABLE = ("https://raw.githubusercontent.com/stripathy/valiante_lab_abf_process/" + LAB_COMMIT
             + "/output_files/cell_final_raw_meta_df.csv")
FEATURES = ["rin", "sag", "width", "rate"]
HARMONICS = [30, 60, 90, 120, 150, 180, 300]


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
        "clampex": " ".join([nwb.experiment_description or ""] + list(nwb.devices)),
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
    if len(on) == len(i):       # a last sweep without a step would give the whole sweep
        raise ValueError(rec["id"] + ": the last sweep has no current step")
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
            "rin_steps": out["subthreshold_membrane_property_sweeps"]["stim_amp"].round().astype(int).tolist(),
            "sag_level": out["vm_for_sag"], "hero": out["hero_sweep"]["stim_amp"],
            "spikes": [len(s) for s in out["spikes_set"]]}


def harmonics(rec, start, end):
    """Peak power within 1 Hz of each frequency in HARMONICS, over the median power 4 to 12 Hz away."""
    fs, n, power = rec["rate_hz"], 2 ** 19, 0
    freq = np.fft.rfftfreq(n, 1 / fs)
    for v in rec["v"]:
        for seg in (v[:int(start * fs) - 5], v[int((end + 0.15) * fs):], v[int((start + 0.25) * fs):int(end * fs) - 5]):
            if len(seg) < 4000 or np.ptp(seg) > 6:      # too short, or holds spikes
                continue
            x = np.arange(len(seg))
            seg = seg - np.polyval(np.polyfit(x, seg, 2), x)
            power = power + np.abs(np.fft.rfft(seg * np.hanning(len(seg)), n)) ** 2
    if np.isscalar(power):
        return {f"hz{h}": np.nan for h in HARMONICS}
    away = lambda h: np.abs(freq - h)
    return {f"hz{h}": power[away(h) <= 1].max() / np.median(power[(away(h) > 4) & (away(h) < 12)]) for h in HARMONICS}


def unscale(v, offset):
    """Undo a gain twice too high and an offset added with the wrong sign (mV)."""
    return (v - offset) / 2 - offset


def process(args):
    """Everything the notebook uses from one recording, without its traces."""
    asset, lab_ids, offsets = args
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
    on = slice(int((s + 0.02) * rec["rate_hz"]), int((e - 0.02) * rec["rate_hz"]))
    out["i_noise"] = rec["i"][-1][on].std()             # noise of the measured current during the last step (pA)
    interval = 0.05 if out["lab_group"] else 0.0001
    f1 = -500.0 if out["lab_group"] else -100.0
    runs = {"F1": (s, e, f1, interval), "F2": (s, e, -100.0, interval), "F3": (s, e, -500.0, interval),
            "half": (hs, he, f1, interval), "qc": (s, e, -100.0, 0.0001)}
    long = 0.05 if s >= 0.05 else 0.0001                # some have no 0.05 s of baseline before the step
    runs.update(F2s=(s, e, -100.0, 0.0001), F2l=(s, e, -100.0, long), F3s=(s, e, -500.0, 0.0001), F3l=(s, e, -500.0, long))
    if s >= 0.05:
        runs["qc50"] = (s, e, -100.0, 0.05)
    done = {}                                           # several readings coincide for a recording
    for name, a in runs.items():
        if a not in done:
            done[a] = analyze(rec, *a)
        for k, v in done[a].items():
            out[name + "_" + k] = v
    out.update(harmonics(rec, s, e))
    if rec["id"] in offsets:
        rec["v"] = [unscale(v, offsets[rec["id"]]) for v in rec["v"]]
        out.update({"fixed_" + k: v for k, v in analyze(rec, s, e, f1, interval).items()})
    return out


def lab_table():
    t = pd.read_csv(io.StringIO(get(LAB_TABLE).text), index_col=0)
    t.index = t.cell_id.str.replace(r"\.abf$", "")
    return t


def paper_csv(path):
    """A table of the paper's repository."""
    return pd.read_csv(io.StringIO(get(CODE + path).text))


def rig_sheet_2018():
    """Gain, offset (mV) and resting potential (mV) typed at the rig for the current steps of 2018."""
    h, m = paper_csv(SHEETS + "Human18_Metadata.csv"), paper_csv(SHEETS + "Mouse18_Metadata.csv")
    h = h[h["Stimulus type"] == "Long_Square"].rename(columns={"ABF File": "id"})
    m = m[m.stimulus_type == "longsquare"].rename(columns={"Cell Name": "id"})
    t = pd.concat([h, m], sort=False).drop_duplicates("id").set_index("id")[["Data Type", "Gain", "Offset", "RMP"]]
    return t.rename(columns={"RMP": "typed_rmp"})


def rig_sheet_2019():
    """The cell number typed in the rig sheet for the human recordings of 2019."""
    return paper_csv(SHEETS + "Human19_Metadata.csv").drop_duplicates("ABF File").set_index("ABF File")["Cell #"]


def solution_sheet():
    """The recording solution of each recording in the sheet the paper's notebook 01 reads its solutions from."""
    t = paper_csv(SHEETS + "extracted_features_Solutions.csv")
    t.index = t.nwb.str.replace(r"\.nwb$", "")
    return t["Extra-Solution"]


def surgeries():
    """The lab's lists of patients of 2018 and 2019, with the day of the resection."""
    t = pd.concat([paper_csv(PATIENTS + f"Human_tissue-{y}-Demographic_information.csv") for y in (2018, 2019)], sort=False)
    t = t[t.PatientId.notna()].copy()
    t["day"] = pd.to_datetime(t["Resection Date"]).dt.strftime("%Y-%m-%d")
    t["patient"] = t.PatientId.astype(float).astype(int).astype(str)
    return t.rename(columns={"Age At OR ": "age", "Sex": "sex", "Years of Seizure history": "years"})


def paper_source(name, cell=None):
    """The text of one file of the paper's code, or of the notebook cell that holds a string."""
    r = get(CODE + name)
    if cell is None:
        return r.text
    return [s for s in ("".join(c["source"]) for c in r.json()["cells"]) if cell in s][0]


def load_all(processes=4):
    lab = lab_table()
    sheet = rig_sheet_2018()
    offsets = sheet[sheet["Data Type"] == "Mouse"].Offset.to_dict()
    assets = list_assets(MOUSE) + list_assets(HUMAN)
    with Pool(processes) as pool:
        rows = pool.map(process, [(a, set(lab.index), offsets) for a in assets], chunksize=3)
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
