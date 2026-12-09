"""Loading and measures for dandiset 001363 (tFUS of rat S1 recorded with a flexible electrode).

Ramachandran et al. (2026), Microsystems & Nanoengineering, doi:10.1038/s41378-026-01391-1.

The dandiset holds three kinds of NWB file, read here by streaming from the archive at the pinned
version (nothing is written to disk):

- raw: an ElectricalSeries of 32 channels at 24414.0625 Hz (float32, volts) and a trials table,
  no units (subjects BH589, BH625, BH627, BH633, BH643);
- units: spike times of sorted units and a trials table, no waveforms and no raw traces
  (subjects BH670 to BH675 and BH680);
- units_no_trials: spike times only (subjects BH677, BH678 and BH694 to BH703).

Where the parameters come from:

- Response windows, time-locked 0 to 67 ms and delayed 201 to 268 ms after the ultrasound
  trigger, and the baseline, the mean rate in the 0.5 s before it: the claims file header
  (Response), from Materials and methods, Electrophysiology, paragraph 3. The response is the
  window rate as a percent of the baseline rate. Spikes are counted in the exact window
  (reading W1 of the claims file); this module computes W2 (PSTH bins of 35.7 ms from -0.5 s
  that overlap the window, Figure 7 legend) too.
- Trials: the first 500 (reading T1), and all (T2).
- A unit with no baseline spike is left out (claims file header, Units; a standard choice).
- That a trial's `start_time` is the ultrasound trigger is checked in the notebook (population
  PSTH), not assumed.
- Conditions are coded only in each file's `identifier` as PRF_N_VOLTAGE. N is the tone burst
  duration in microseconds in some files and the number of 1.5 MHz cycles per pulse in others
  (`parse_identifier`); the reading kept is the one that gives a duty cycle of the paper's
  design (0.6, 6, 30, 60 or 90%, the last from the dandiset description). For `1500_600` both
  readings do (90% as microseconds, 60% as cycles); it is read as microseconds at 50 V, where the
  other files of the series are in microseconds (4, 40, 200, 400), and as cycles at 10 V, where
  they are in cycles (6, 60, 300, 900). This is an assumption, stated in the notebook.
- Voltage to pressure: 10, 20, 30, 40 and 50 V are taken as 100, 400, 700, 1000 and 1300 kPa,
  in order (an assumption: Materials and methods say pressure was set by the input voltage and
  give the five pressures, but not the voltages).
"""

from __future__ import annotations

import re
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests

DANDISET_ID = "001363"
DANDISET_VERSION = "0.260826.1943"
API = "https://api.dandiarchive.org/api"

F0_HZ = 1.5e6                       # fundamental frequency (Materials and methods)
TIME_LOCKED = (0.0, 0.067)          # s, Electrophysiology paragraph 3
DELAYED = (0.201, 0.268)            # s, Electrophysiology paragraph 3
BASELINE = (-0.5, 0.0)              # s, Electrophysiology paragraph 3
PSTH_BIN = 0.0357                   # s, Figure 7 legend
N_TRIALS_T1 = 500                   # reading T1 of the claims file
VOLT_TO_KPA = {10: 100, 20: 400, 30: 700, 40: 1000, 50: 1300}   # assumption, see docstring
DESIGN_DC = (0.6, 6.0, 30.0, 60.0, 90.0)


def assets() -> pd.DataFrame:
    """Every asset of the pinned version: path, size in bytes, asset id, subject."""
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000"
    rows = []
    while url:
        page = requests.get(url, timeout=60).json()
        rows += [{"path": a["path"], "size": a["size"], "asset_id": a["asset_id"]} for a in page["results"]]
        url = page.get("next")
    df = pd.DataFrame(rows)
    df["subject"] = df.path.str.split("/").str[0].str.replace("sub-", "", regex=False)
    return df


def version_metadata() -> dict:
    return requests.get(f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/", timeout=60).json()


def open_asset(asset_id: str, raw: bool = False) -> h5py.File:
    """Stream one asset. For raw traces, read fixed 1 MB chunks and keep at most 100 MB cached,
    so that reading windows trial by trial neither fetches the whole file nor fills the memory."""
    url = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60).url
    if raw:
        return h5py.File(remfile.File(url, _min_chunk_size=2**20, _chunk_increment_factor=1,
                                      _max_cache_size=10**8), "r")
    return h5py.File(remfile.File(url), "r")


def _str(h, key):
    if key not in h:
        return None
    v = h[key][()]
    if isinstance(v, np.ndarray):
        v = v[0]
    return v.decode() if isinstance(v, bytes) else str(v)


def parse_identifier(ident: str) -> dict:
    """PRF (Hz), duty cycle (%), voltage and pressure from an identifier such as BH670_1500_200_50V.

    Returns kind 'sham' for 'control'. N is read as microseconds or as cycles of 1.5 MHz, whichever
    gives a duty cycle of the design; `n_unit` says which. See the module docstring.
    """
    s = ident.lower()
    if s.endswith("control"):
        return {"stim": "sham", "prf": np.nan, "n": np.nan, "volt": np.nan, "dc": np.nan, "n_unit": None,
                "kpa": np.nan}
    # PRF_N_VOLTAGE; the voltage is the last number, its "V" is missing in one file
    # (BH625_1500_200_40), and BH589 files carry the 67 ms duration as a third number.
    parts = re.findall(r"\d+", re.sub(r"^bh\d+_", "", s))
    prf, n, volt = int(parts[0]), int(parts[1]), int(parts[-1])
    dc_us = round(100 * n * 1e-6 * prf, 1)
    dc_cyc = round(100 * n / F0_HZ * prf, 1)
    ok_us = any(abs(dc_us - d) < 0.05 * d for d in DESIGN_DC)
    ok_cyc = any(abs(dc_cyc - d) < 0.05 * d for d in DESIGN_DC)
    if ok_us and ok_cyc:          # 1500_600: microseconds at 50 V, cycles at 10 V (docstring)
        unit = "us" if volt == 50 else "cycles"
    elif ok_us:
        unit = "us"
    elif ok_cyc:
        unit = "cycles"
    else:
        unit = None
    dc = dc_us if unit == "us" else dc_cyc if unit == "cycles" else np.nan
    return {"stim": "us", "prf": prf, "n": n, "volt": volt, "n_unit": unit, "dc": dc,
            "dc_if_us": dc_us, "dc_if_cycles": dc_cyc, "kpa": VOLT_TO_KPA.get(volt, np.nan)}


def file_info(row) -> dict:
    """Metadata and shapes of one file, without reading its arrays."""
    h = open_asset(row.asset_id)
    info = {"path": row.path, "subject": row.subject, "size_mb": row.size / 1e6,
            "identifier": _str(h, "identifier"), "session_start": _str(h, "session_start_time"),
            "session_description": _str(h, "session_description"),
            "device": "; ".join(str(h["general/devices"][k].attrs.get("description", k))
                                for k in h["general/devices"]) if "general/devices" in h else None,
            "n_trials": h["intervals/trials/id"].shape[0] if "intervals/trials" in h else None,
            "n_units": h["units/id"].shape[0] if "units" in h else None,
            "unit_columns": ",".join(h["units"].attrs.get("colnames", [])) if "units" in h else None,
            "raw_shape": tuple(h["acquisition/ElectricalSeries/data"].shape)
            if "acquisition/ElectricalSeries" in h else None,
            "has_electrodes": "general/extracellular_ephys/electrodes" in h}
    if "intervals/trials" in h:
        st = h["intervals/trials/start_time"][:]
        sp = h["intervals/trials/stop_time"][:]
        info.update(trial_len=float(np.median(sp - st)), iti_median=float(np.median(np.diff(st))),
                    iti_min=float(np.diff(st).min()), iti_max=float(np.diff(st).max()))
    if "general/extracellular_ephys/electrodes" in h:
        e = h["general/extracellular_ephys/electrodes"]
        info["electrode_x_values"] = len(np.unique(e["x"][:]))
    info["kind"] = ("raw" if info["raw_shape"] else "units" if info["n_trials"] else "units_no_trials")
    return info


def survey(df: pd.DataFrame, workers: int = 12) -> pd.DataFrame:
    with ThreadPoolExecutor(workers) as ex:
        rows = list(ex.map(file_info, df.itertuples()))
    out = pd.DataFrame(rows)
    cond = pd.DataFrame([parse_identifier(i) for i in out.identifier])
    return pd.concat([out, cond], axis=1)


def load_units(row) -> dict:
    """Spike trains (list of arrays, s) and trial start times (s) of one units file."""
    h = open_asset(row.asset_id)
    st = h["units/spike_times"][:] if "units" in h else np.array([])
    ix = h["units/spike_times_index"][:] if "units" in h else np.array([], dtype=int)
    trains = np.split(st, ix[:-1].astype(int)) if len(ix) else []
    trials = h["intervals/trials/start_time"][:] if "intervals/trials" in h else None
    return {"path": row.path, "subject": row.subject, "identifier": _str(h, "identifier"),
            "trains": trains, "trials": trials}


def load_all_units(df: pd.DataFrame, workers: int = 12) -> list[dict]:
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(load_units, df.itertuples()))


def window_counts(train: np.ndarray, trials: np.ndarray, window: tuple[float, float]) -> np.ndarray:
    """Spikes of one unit in [t + a, t + b) for each trial start t."""
    a, b = window
    lo = np.searchsorted(train, trials + a)
    hi = np.searchsorted(train, trials + b)
    return hi - lo


def _bins_window(window):
    """W2: the 35.7 ms PSTH bins from -0.5 s that overlap the window, as one interval."""
    edges = BASELINE[0] + PSTH_BIN * np.arange(0, int(2.0 / PSTH_BIN) + 2)
    i0 = np.searchsorted(edges, window[0], side="right") - 1
    i1 = np.searchsorted(edges, window[1], side="left")
    return float(edges[i0]), float(edges[i1])


def responses(rec: dict, n_trials: int | None = N_TRIALS_T1, bins: bool = False) -> pd.DataFrame:
    """Per unit: baseline rate (Hz) and time-locked and delayed responses (% of baseline)."""
    tr = rec["trials"][:n_trials] if n_trials else rec["trials"]
    wl = _bins_window(TIME_LOCKED) if bins else TIME_LOCKED
    wd = _bins_window(DELAYED) if bins else DELAYED
    rows = []
    for i, train in enumerate(rec["trains"]):
        base = window_counts(train, tr, BASELINE).sum() / (len(tr) * (BASELINE[1] - BASELINE[0]))
        tl = window_counts(train, tr, wl).sum() / (len(tr) * (wl[1] - wl[0]))
        dl = window_counts(train, tr, wd).sum() / (len(tr) * (wd[1] - wd[0]))
        rows.append({"unit": i, "n_spikes": len(train), "baseline_hz": base,
                     "time_locked": 100 * tl / base if base > 0 else np.nan,
                     "delayed": 100 * dl / base if base > 0 else np.nan})
    df = pd.DataFrame(rows)
    df["path"], df["subject"], df["identifier"] = rec["path"], rec["subject"], rec["identifier"]
    df["n_trials_used"] = len(tr)
    return df


def population_psth(rec: dict, edges: np.ndarray, shift: float = 0.0) -> np.ndarray:
    """Summed rate over the units of one file (Hz), aligned to trial start + shift."""
    tr = rec["trials"] + shift
    c = np.zeros(len(edges) - 1)
    for train in rec["trains"]:
        for k in range(len(edges) - 1):
            c[k] += (np.searchsorted(train, tr + edges[k + 1]) - np.searchsorted(train, tr + edges[k])).sum()
    return c / (len(tr) * np.diff(edges))


def raw_windows(asset_id: str, window: tuple[float, float], n_trials: int | None = None,
                shift: float = 0.0) -> tuple[np.ndarray, float, np.ndarray]:
    """Raw traces (trials x samples x 32, volts) in a window around each trial start + shift.

    The data are stored contiguous (unchunked), so each window is one byte range.
    """
    h = open_asset(asset_id)
    es = h["acquisition/ElectricalSeries"]
    fs = float(es["starting_time"].attrs["rate"])
    d = es["data"]
    tr = h["intervals/trials/start_time"][:]
    tr = tr[:n_trials] if n_trials else tr
    n = int(round((window[1] - window[0]) * fs))
    out = []
    for t in tr + shift:
        i = int(round((t + window[0]) * fs))
        if i < 0 or i + n > d.shape[0]:
            continue
        out.append(d[i:i + n])
    return np.asarray(out), fs, tr


def spectral_ratio(segments: np.ndarray, fs: float, f: float = 1500.0) -> float:
    """Amplitude at f (largest bin within 5 Hz) over the median amplitude from 1000 to 2000 Hz.

    The segments (trials x samples, one channel) are concatenated before the single-sided
    amplitude spectrum (reading F2 of claim fig1m-vibration-peak).
    """
    x = segments.reshape(-1)
    x = x - x.mean()
    amp = 2 * np.abs(np.fft.rfft(x)) / len(x)
    fr = np.fft.rfftfreq(len(x), 1 / fs)
    peak = amp[(fr >= f - 5) & (fr <= f + 5)].max()
    ref = np.median(amp[(fr >= 1000) & (fr <= 2000)])
    return float(peak / ref)


def population_times(rec: dict) -> np.ndarray:
    return np.sort(np.concatenate(rec["trains"])) if rec["trains"] else np.array([])


def fine_correlation(a: np.ndarray, b: np.ndarray, width: float = 0.005) -> float:
    """Correlation of two files' population spike counts in bins of `width` s, from time 0.

    Two different recordings share at most the slow trend and the trial-locked responses; one
    recording deposited twice gives a high value even when it was sorted twice.
    The 5 ms bin is a standard choice.
    """
    if len(a) < 100 or len(b) < 100:
        return np.nan
    edges = np.arange(0, min(a.max(), b.max()), width)
    return float(np.corrcoef(np.histogram(a, edges)[0], np.histogram(b, edges)[0])[0, 1])


def coincidence(a: np.ndarray, b: np.ndarray, tol: float = 5e-5, shift: float = 0.0) -> float:
    """Fraction of spikes of `a` (+ shift) with a spike of `b` within `tol` s."""
    x = a + shift
    k = np.clip(np.searchsorted(b, x), 1, len(b) - 1)
    return float((np.minimum(np.abs(b[k] - x), np.abs(b[k - 1] - x)) < tol).mean())


def duplicate_scan(recs: list[dict], screen: float = 0.85, threshold: float = 0.4) -> pd.DataFrame:
    """Pairs of files that hold the same recording.

    Screen every pair on the correlation of population counts in 1 s bins (above `screen`), then
    keep the pairs whose 5 ms correlation exceeds `threshold`. The thresholds are a standard
    choice; the notebook prints the values of every screened pair, so the gap between the two
    groups can be seen. The 1 s screen misses a pair when one file holds only a few units (see
    the notebook).
    """
    pops = [population_times(r) for r in recs]
    edges = np.arange(0, 1000, 1.0)
    H = np.array([np.histogram(p, edges)[0] for p in pops], float)
    Z = (H - H.mean(1, keepdims=True)) / (H.std(1, keepdims=True) + 1e-9)
    C = Z @ Z.T / H.shape[1]
    rows = []
    for i in range(len(recs)):
        for j in range(i + 1, len(recs)):
            if C[i, j] > screen:
                rows.append({"file_1": recs[i]["path"], "id_1": recs[i]["identifier"],
                             "file_2": recs[j]["path"], "id_2": recs[j]["identifier"],
                             "r_1s": C[i, j], "r_5ms": fine_correlation(pops[i], pops[j])})
    df = pd.DataFrame(rows)
    df["same_recording"] = df.r_5ms > threshold
    return df


def raw_trial_segments(asset_id: str, window: tuple[float, float] = (-0.5, 0.067),
                       keep: dict | None = None) -> dict:
    """Stream one raw file trial by trial and keep only the named sub-windows (s from trigger).

    Returns, per sub-window, an array trials x samples x channels (float32, volts).
    """
    keep = keep or {"baseline": (-0.5, -0.433), "control": (-0.2, -0.133),
                    "time_locked": TIME_LOCKED}
    h = open_asset(asset_id, raw=True)
    es = h["acquisition/ElectricalSeries"]
    fs = float(es["starting_time"].attrs["rate"])
    d = es["data"]
    tr = h["intervals/trials/start_time"][:]
    n = int(round((window[1] - window[0]) * fs))
    out = {k: [] for k in keep}
    for t in tr:
        i = int(round((t + window[0]) * fs))
        if i < 0 or i + n > d.shape[0]:
            continue
        x = d[i:i + n]
        for k, (a, b) in keep.items():
            ia = int(round((a - window[0]) * fs))
            out[k].append(x[ia:ia + int(round((b - a) * fs))])
    res = {k: np.asarray(v) for k, v in out.items()}
    res["fs"], res["n_trials"] = fs, len(tr)
    return res


# The paper's three series (Materials and methods, Ultrasound setup and experimental design), as
# conditions of the files. Pressure series: 1500 Hz with 200 us bursts (30%) and 30 Hz with
# 300-cycle bursts (0.6%), at each voltage. DC series: 1500 Hz at 50 V (bursts named in us) and
# at 10 V (named in cycles). PRF series: 30% DC at 50 V and at 10 V (10 V: the files named in
# cycles, the series recorded on the same days as the 10 V DC series).
SERIES = {
    "pressure_1500Hz": ("kpa", lambda s: (s.prf == 1500) & (s.n == 200) & (s.n_unit == "us")),
    "pressure_30Hz": ("kpa", lambda s: (s.prf == 30) & (s.n == 300)),
    "dc_1300kPa": ("dc", lambda s: (s.prf == 1500) & (s.volt == 50) & (s.n_unit == "us") & s.dc.isin([0.6, 6, 30, 60])),
    "dc_100kPa": ("dc", lambda s: (s.prf == 1500) & (s.volt == 10) & (s.n_unit == "cycles") & s.dc.isin([0.6, 6, 30, 60])),
    "prf_1300kPa": ("prf", lambda s: (s.volt == 50) & (s.dc.round(0) == 30)),
    "prf_100kPa": ("prf", lambda s: (s.volt == 10) & (s.n_unit == "cycles") & (s.dc.round(0) == 30)),
}


def series_table(R: pd.DataFrame, name: str, pooled_sham: bool = False) -> pd.DataFrame:
    """Unit responses of one series, with the sham, labelled by `level` ('sham' or the value).

    The sham is that of the animals in the series (reading S1 of the claims file), or every sham
    recording (S2) with `pooled_sham`.
    """
    key, sel = SERIES[name]
    d = R[sel(R)].copy()
    d["level"] = d[key].map(lambda v: f"{v:g}")
    sham = R[(R.stim == "sham") & (pooled_sham | R.subject.isin(d.subject.unique()))].copy()
    sham["level"] = "sham"
    return pd.concat([sham, d])


def group_tests(d: pd.DataFrame, measure: str, order: list[str]) -> dict:
    """Kruskal-Wallis across the groups (with and without the sham), then two-sided rank-sum
    tests between every pair, Bonferroni-corrected (claims file header, Group tests; B1 is
    p < 0.05 / pairs, B2 is p < 0.005)."""
    from itertools import combinations
    from scipy import stats
    groups = {g: d.loc[d.level == g, measure].dropna().to_numpy() for g in order}
    groups = {g: v for g, v in groups.items() if len(v)}
    names = list(groups)
    kw = stats.kruskal(*groups.values()).pvalue if len(groups) > 1 else np.nan
    kw_ns = stats.kruskal(*[v for g, v in groups.items() if g != "sham"]).pvalue if len(groups) > 2 else np.nan
    pairs = list(combinations(names, 2))
    rows = []
    for a, b in pairs:
        p = stats.mannwhitneyu(groups[a], groups[b], alternative="two-sided").pvalue
        rows.append({"a": a, "b": b, "p": p, "mean_a": groups[a].mean(), "mean_b": groups[b].mean(),
                     "B1": p < 0.05 / len(pairs), "B2": p < 0.005})
    summary = pd.DataFrame([{"level": g, "n": len(v), "mean": v.mean(), "median": np.median(v)}
                            for g, v in groups.items()])
    return {"kw": kw, "kw_no_sham": kw_ns, "pairs": pd.DataFrame(rows), "summary": summary}


def load_units_path(path: str) -> dict:
    """`load_units` for one file named by its path in the dandiset."""
    a = assets().set_index("path").loc[path]
    return load_units(pd.Series({"asset_id": a.asset_id, "path": path, "subject": a.subject}))
