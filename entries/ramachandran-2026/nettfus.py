"""Loading and response measures for dandiset 001363 (tFUS in rat S1 recorded with NET electrodes).

Ramachandran, Gao, Lee, Zolotavin, Bray, Yeh, Wang, Luan, Xie, Yu & He (2026), Microsystems &
Nanoengineering, doi:10.1038/s41378-026-01391-1.

Files are streamed from the archive at the pinned version with remfile and h5py; nothing is
written to disk. The dandiset holds three kinds of file (see the notebook's data check):

- raw 32-channel traces at 24414.0625 Hz with a trials table and no units (5 subjects);
- sorted units (spike times only) with a trials table and no traces (7 subjects);
- sorted units (spike times only) with no trials table and no traces (6 subjects).

The stimulation parameters of a recording are written only in its NWB `identifier`, as
`<PRF Hz>_<n>_<input voltage>V` (or `control`). Where the parameters come from:

- PRF is the first field. The second field is the tone-burst duration (TBD) in microseconds in
  some files and the number of 1.5 MHz cycles per pulse in others: `1500_900_10V` gives a duty
  cycle (DC) of 135% if read as microseconds, and 90% as cycles. `parse_identifier` reads it as
  the unit that puts the DC on the set the dataset description names (0.6, 6, 30, 60 and 90%);
  only `1500_600` fits both (90% as microseconds, 60% as cycles), and is resolved by the rest of
  its series: at 50 V the DC series is written in microseconds (`1500_4`, `1500_40`,
  `1500_400`), at 10 V in cycles (`1500_6`, `1500_60`, `1500_900`). This is an assumption,
  stated in the notebook.
- Pressure: the Methods (Ultrasound setup and experimental design, paragraph 2) give five
  pressures set by "altering the input voltage", 100, 400, 700, 1000 and 1300 kPa; the files
  hold 10, 20, 30, 40 and 50 V. `VOLT_TO_KPA` maps them in order (an assumption: no file or
  passage gives the calibration).
- Response windows, baseline and PSTH bin: claims file header (Response), from Materials and
  methods, Electrophysiology, paragraph 3, and the Figure 7 legend.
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

FS_RAW = 24414.0625                 # rate of the raw ElectricalSeries (read from the files)
VOLT_TO_KPA = {10: 100, 20: 400, 30: 700, 40: 1000, 50: 1300}   # assumption, see docstring
F0_HZ = 1.5e6                        # Methods: transducer fundamental frequency
DC_SET = (0.6, 6.0, 30.0, 60.0, 90.0)  # dataset description

BASELINE = (-0.5, 0.0)               # Methods, Electrophysiology, paragraph 3
TIME_LOCKED = (0.0, 0.067)           # idem
DELAYED = (0.201, 0.268)             # idem
PSTH_RANGE = (-0.5, 1.5)             # idem
PSTH_BIN = 0.0357                    # Figure 7 legend (claims file header)


def list_assets() -> pd.DataFrame:
    """All assets of the pinned version: path, asset_id, size, subject."""
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000"
    rows = requests.get(url, timeout=60).json()["results"]
    df = pd.DataFrame([{"path": r["path"], "asset_id": r["asset_id"], "size": r["size"]} for r in rows])
    df["subject"] = df["path"].str.split("/").str[0].str.replace("sub-", "", regex=False)
    return df


def version_metadata() -> dict:
    return requests.get(f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/", timeout=60).json()


def open_asset(asset_id: str) -> h5py.File:
    """Open an asset by streaming it from S3."""
    url = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60).url
    return h5py.File(remfile.File(url), "r")


def _str(x):
    return x.decode() if isinstance(x, bytes) else x


def survey_file(asset_id: str) -> dict:
    """Metadata and array shapes of one file; reads no data arrays."""
    f = open_asset(asset_id)
    out = {
        "identifier": _str(f["identifier"][()]),
        "session_description": _str(f["session_description"][()]),
        "session_start": _str(f["session_start_time"][()][0]) if f["session_start_time"].shape else _str(f["session_start_time"][()]),
        "subject_id": _str(f["general/subject/subject_id"][()]),
        "age": _str(f["general/subject/age"][()]) if "general/subject/age" in f else None,
        "device": ";".join(_str(f["general/devices"][k].attrs.get("description", "")) for k in f["general/devices"]) if "general/devices" in f else "",
        "n_trials": f["intervals/trials/id"].shape[0] if "intervals/trials" in f else 0,
        "trial_columns": ",".join(f["intervals/trials"].attrs["colnames"]) if "intervals/trials" in f else "",
        "n_units": f["units/id"].shape[0] if "units" in f else 0,
        "unit_columns": ",".join(f["units"].attrs["colnames"]) if "units" in f else "",
        "n_spikes": f["units/spike_times"].shape[0] if "units" in f else 0,
        "raw_shape": tuple(f["acquisition/ElectricalSeries/data"].shape) if "acquisition/ElectricalSeries" in f else None,
        "acquisition": ",".join(f["acquisition"].keys()),
        "processing": ",".join(f["processing"].keys()),
        "stimulus": ",".join(f["stimulus/presentation"].keys()),
    }
    if "acquisition/ElectricalSeries" in f:
        es = f["acquisition/ElectricalSeries"]
        out["raw_rate"] = float(es["starting_time"].attrs["rate"])
        out["raw_unit"] = _str(es["data"].attrs["unit"])
    return out


def survey(assets: pd.DataFrame, workers: int = 8) -> pd.DataFrame:
    with ThreadPoolExecutor(workers) as ex:
        rows = list(ex.map(survey_file, assets["asset_id"]))
    out = pd.concat([assets.reset_index(drop=True), pd.DataFrame(rows)], axis=1)
    return out


def parse_identifier(identifier: str) -> dict:
    """Stimulation parameters from an identifier such as `BH670_1500_200_50V` or `1500_200_10V`.

    Returns prf (Hz), field2 (the raw second number), field2_unit ('us' or 'cycles'), tbd_us,
    dc (%), volts, kpa, sham. See the module docstring for how the second field is read.
    """
    s = identifier.split("_", 1)[1] if re.match(r"^BH\d+_", identifier) else identifier
    if s.lower().startswith("control"):
        return {"sham": True, "prf": np.nan, "field2": np.nan, "field2_unit": None, "tbd_us": np.nan,
                "dc": np.nan, "volts": np.nan, "kpa": np.nan, "extra": ""}
    parts = s.split("_")
    prf, n = float(parts[0]), float(parts[1])
    m = re.match(r"(\d+)[vV]", parts[-1])
    volts = float(m.group(1)) if m else np.nan
    extra = "_".join(parts[2:-1])          # BH589 files carry a third field, 67 (the UD in ms)
    dc_us, dc_cyc = prf * n * 1e-6 * 100, prf * n / F0_HZ * 100
    fits_us = any(np.isclose(dc_us, d, rtol=0.02) for d in DC_SET)
    fits_cyc = any(np.isclose(dc_cyc, d, rtol=0.02) for d in DC_SET)
    if fits_us and fits_cyc:            # only 1500_600: resolved by the voltage of its series
        unit = "us" if volts == 50 else "cycles"
    elif fits_us:
        unit = "us"
    elif fits_cyc:
        unit = "cycles"
    else:
        unit = None
    tbd = n if unit == "us" else (n / F0_HZ * 1e6 if unit == "cycles" else np.nan)
    dc = prf * tbd * 1e-6 * 100 if unit else np.nan
    return {"sham": False, "prf": prf, "field2": n, "field2_unit": unit, "tbd_us": tbd,
            "dc": round(dc, 1) if unit else np.nan, "volts": volts,
            "kpa": VOLT_TO_KPA.get(int(volts), np.nan) if volts == volts else np.nan, "extra": extra}


def series_of(p: dict) -> list[str]:
    """The paper's series (Figure 3A to 3C) a recording belongs to; a sham belongs to none here."""
    if p["sham"]:
        return []
    out = []
    prf, dc, kpa = p["prf"], p["dc"], p["kpa"]
    if prf == 1500 and dc == 30 and kpa == kpa:
        out.append("pressure_1500Hz")
    if prf == 30 and dc == 0.6 and kpa == kpa:
        out.append("pressure_30Hz")
    if prf == 1500 and kpa in (1300, 100) and dc in (0.6, 6, 30, 60, 90):
        out.append(f"dc_{int(kpa)}kPa")
    if dc == 30 and kpa in (1300, 100) and prf in (30, 300, 1500, 3000, 4500):
        out.append(f"prf_{int(kpa)}kPa")
    return out


def load_units(asset_id: str) -> tuple[list[np.ndarray], np.ndarray, np.ndarray]:
    """Spike times per unit, trial start and stop times (empty arrays when there is no table)."""
    f = open_asset(asset_id)
    idx = f["units/spike_times_index"][:]
    t = f["units/spike_times"][:]
    units = np.split(t, idx[:-1].astype(int))
    if "intervals/trials" in f:
        start = f["intervals/trials/start_time"][:]
        stop = f["intervals/trials/stop_time"][:]
    else:
        start = stop = np.array([])
    return units, start, stop


def window_counts(spikes: np.ndarray, onsets: np.ndarray, window: tuple[float, float]) -> np.ndarray:
    """Spike count of one unit in [onset + window[0], onset + window[1]) for each onset."""
    lo = np.searchsorted(spikes, onsets + window[0])
    hi = np.searchsorted(spikes, onsets + window[1])
    return hi - lo


def unit_responses(units: list[np.ndarray], onsets: np.ndarray, windows: dict | None = None) -> pd.DataFrame:
    """Per unit: baseline rate (Hz) and each window's rate as a percent of baseline (reading W1,
    spikes in the exact window). Units with no baseline spike get NaN responses."""
    windows = windows or {"time_locked": TIME_LOCKED, "delayed": DELAYED}
    rows = []
    for i, u in enumerate(units):
        u = np.sort(u)
        base = window_counts(u, onsets, BASELINE).sum() / (len(onsets) * (BASELINE[1] - BASELINE[0]))
        row = {"unit": i, "n_spikes": len(u), "baseline_hz": base}
        for name, w in windows.items():
            r = window_counts(u, onsets, w).sum() / (len(onsets) * (w[1] - w[0]))
            row[name + "_hz"] = r
            row[name] = 100 * r / base if base > 0 else np.nan
        rows.append(row)
    return pd.DataFrame(rows)


def psth(units: list[np.ndarray], onsets: np.ndarray, bin_s: float = PSTH_BIN,
         rng: tuple[float, float] = PSTH_RANGE) -> tuple[np.ndarray, np.ndarray]:
    """Mean rate (Hz per unit) over units and trials, in bins from rng[0]."""
    edges = np.arange(rng[0], rng[1] + 1e-9, bin_s)
    h = np.zeros(len(edges) - 1)
    for u in units:
        u = np.sort(u)
        for s in onsets:
            a, b = np.searchsorted(u, [s + rng[0], s + rng[1]])
            h += np.histogram(u[a:b] - s, edges)[0]
    return edges, h / (len(onsets) * max(len(units), 1) * bin_s)


def pulse_phase(units: list[np.ndarray], onsets: np.ndarray, prf: float,
                window: tuple[float, float]) -> np.ndarray:
    """Phase (0 to 1) within the pulse period 1/prf of every spike in the window, all units."""
    ph = []
    for u in units:
        u = np.sort(u)
        for s in onsets:
            a, b = np.searchsorted(u, [s + window[0], s + window[1]])
            ph.append(((u[a:b] - s) * prf) % 1.0)
    return np.concatenate(ph) if ph else np.array([])


def vector_strength(phase: np.ndarray) -> float:
    if len(phase) == 0:
        return np.nan
    return float(np.abs(np.mean(np.exp(2j * np.pi * phase))))


def raw_windows(f: h5py.File, onsets: np.ndarray, window: tuple[float, float]) -> np.ndarray:
    """Raw trace segments (trials x samples x channels, volts) around each onset."""
    d = f["acquisition/ElectricalSeries/data"]
    n = int(round((window[1] - window[0]) * FS_RAW))
    out = []
    for s in onsets:
        i = int(round((s + window[0]) * FS_RAW))
        if i >= 0 and i + n <= d.shape[0]:
            out.append(d[i:i + n, :])
    return np.asarray(out, dtype=np.float64)


def amplitude_spectrum(x: np.ndarray, fs: float = FS_RAW) -> tuple[np.ndarray, np.ndarray]:
    """Single-sided amplitude spectrum of each column of x (samples x channels), channel mean."""
    x = x - x.mean(0)
    a = np.abs(np.fft.rfft(x, axis=0)) / x.shape[0] * 2
    return np.fft.rfftfreq(x.shape[0], 1 / fs), a.mean(1)


def peak_ratio(freq: np.ndarray, amp: np.ndarray, f0: float = 1500.0) -> float:
    """Claim fig1m-vibration-peak: largest amplitude within 5 Hz of f0 over the median amplitude
    between 1000 and 2000 Hz."""
    k = np.abs(freq - f0) <= 5
    ref = (freq >= 1000) & (freq <= 2000)
    return float(amp[k].max() / np.median(amp[ref]))
