"""Data access and measures for Chen, He et al. (2026) on DANDI:001933.

The fiber photometry (Figure 6, Supplementary Figures 7 and 8) is streamed from the dandiset. The data of
Figures 1 to 5 are streamed from the other archives the paper deposited them in (Zenodo, PRIDE, BioImage Archive).

Where each parameter comes from is said at its definition:
  claims      the opening comment or a criterion of claims/chen-2026.yaml, which cites the paper or its code
  code        the paper's code, github.com/DombeckLab/lrrk2_photometry_analysis at 1b551d1 (Zenodo 10.5281/zenodo.20244434)
  Methods     a passage of the paper's Methods, quoted
  standard    a standard choice that cannot change a result
  assumption  a choice the paper does not make, with the reason
"""

from __future__ import annotations

import functools
import io
import re
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from urllib.parse import quote

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from pynwb import NWBHDF5IO
from python_calamine import CalamineWorkbook
from scipy import stats
from scipy.signal import fftconvolve

import fiji

DANDISET_ID = "001933"
DANDISET_VERSION = "0.261203.1325"
PREVIOUS_VERSION = "0.260825.1457"      # the only other published version, read for one check
API = "https://api.dandiarchive.org/api"

FS = 100                                # Hz, processed series (claims; checked against the timestamps)
POWERS = (0.1, 0.5, 1.0, 4.0)           # mW, the powers the paper analyses (claims)
PER_POWER = 8                           # "repeated eight times per power level" (Methods)
LOW_Z, HIGH_Z = -1.0, 1.0               # double threshold (claims; code)


# --- small network helpers -------------------------------------------------------------------------------------

def get(url: str, tries: int = 5, **kwargs) -> requests.Response:
    """GET with retries; raises when every try fails."""
    for k in range(tries):
        try:
            r = requests.get(url, timeout=180, **kwargs)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


_AHEAD: dict = {}


def fetch_ahead(*urls: str) -> None:
    """Start downloading files that later cells use, all at once. content() waits for them, and raises if one failed."""
    pool = ThreadPoolExecutor(len(urls))
    _AHEAD.update({u: pool.submit(get, u) for u in urls})


def content(url: str) -> bytes:
    return (_AHEAD[url].result() if url in _AHEAD else get(url)).content


# --- the dandiset ----------------------------------------------------------------------------------------------

def list_assets(version: str = DANDISET_VERSION) -> list[dict]:
    r = get(f"{API}/dandisets/{DANDISET_ID}/versions/{version}/assets/?page_size=200").json()
    assert r["next"] is None
    return sorted(r["results"], key=lambda a: a["path"])


def open_nwb(asset: dict):
    url = requests.head(f"{API}/assets/{asset['asset_id']}/download/", allow_redirects=True, timeout=60).url
    h5 = h5py.File(remfile.File(url), "r")
    return h5, NWBHDF5IO(file=h5, load_namespaces=True).read()


def raw_trains(volts: np.ndarray, fs: float, threshold: float = 0.01) -> pd.DataFrame:
    """Stimulation trains in the raw 2 kHz trigger: runs of samples above threshold (0.01 V, the series' own
    description) separated by more than 1 s. Used only to check the epochs table."""
    base = np.median(volts)
    on = np.flatnonzero(volts - base > threshold)
    if not len(on):
        return pd.DataFrame(columns=["start", "stop", "volts", "n_on"])
    cut = np.flatnonzero(np.diff(on) > fs)
    first, last = np.r_[0, cut + 1], np.r_[cut, len(on) - 1]
    return pd.DataFrame([{"start": on[a] / fs, "stop": (on[b] + 1) / fs, "n_on": b - a + 1,
                          "volts": float(np.median(volts[on[a:b + 1]]) - base)} for a, b in zip(first, last)])


def load_session(asset: dict, checks: bool = True) -> dict:
    """One file, reduced to what the analysis uses."""
    h5, nwb = open_nwb(asset)
    name = nwb.subject.subject_id                         # e.g. 4885-anxa-gs
    mouse, line, group = name.split("-")
    ophys = nwb.processing["ophys"]
    dff = ophys["FiberPhotometryResponseSeriesDfOverF"]
    iso = ophys["FiberPhotometryResponseSeriesDfOverFIsosbesticControl"]
    out = {
        "path": asset["path"], "mouse": int(mouse), "line": line, "group": group.upper(),
        "genotype": nwb.subject.genotype, "subject_description": nwb.subject.description, "sex": nwb.subject.sex,
        "strain": nwb.subject.strain, "age_days": (nwb.session_start_time - nwb.subject.date_of_birth).days,
        "session_start": nwb.session_start_time.isoformat(), "experimenter": nwb.experimenter,
        "location": sorted(set(nwb.lab_meta_data["fiber_photometry"].fiber_photometry_table["location"][:])),
        "t": dff.timestamps[:], "dff": dff.data[:], "iso": iso.data[:], "unit": dff.unit,
        "epochs": nwb.intervals["OptogeneticEpochsTable"].to_dataframe()[
            ["start_time", "stop_time", "pulse_length_in_ms", "period_in_ms", "number_pulses_per_pulse_train",
             "intertrain_interval_in_ms", "power_in_mW", "wavelength_in_nm"]].reset_index(drop=True),
        "series": sorted(nwb.acquisition) + sorted(ophys.data_interfaces),
    }
    if checks:
        opto = nwb.acquisition["RawOptoStimulationVoltage"]
        out["raw_trains"] = raw_trains(opto.data[:], opto.rate)
        cam = nwb.acquisition["RawCameraTriggerVoltage"]
        v = cam.data[:]
        out["camera_edges"] = (np.flatnonzero((v[1:] > 2) & (v[:-1] <= 2)) + 1) / cam.rate      # > 2 V (code)
        raw = nwb.acquisition["FiberPhotometryResponseSeriesRawSignal"]
        rt, rv = raw.timestamps[:], raw.data[:]
        # Bin the raw 470 nm samples in the 10 ms from each camera trigger, as the code does.
        a, b = np.searchsorted(rt, out["t"] - 1e-6), np.searchsorted(rt, out["t"] + 0.01 - 1e-6)
        c = np.r_[0.0, np.cumsum(rv, dtype=float)]
        out["binned470"] = np.where(b > a, (c[b] - c[a]) / np.maximum(b - a, 1), np.nan)
    h5.close()
    return out


def epochs_table(asset: dict) -> tuple[pd.DataFrame, list[str]]:
    """The epochs table of one file and the names of its acquired series, without reading any signal."""
    url = requests.head(f"{API}/assets/{asset['asset_id']}/download/", allow_redirects=True, timeout=60).url
    with h5py.File(remfile.File(url), "r") as h5:
        e = h5["intervals/OptogeneticEpochsTable"]
        d = pd.DataFrame({c: np.asarray(e[c][:], float) for c in (
            "start_time", "stop_time", "pulse_length_in_ms", "period_in_ms", "number_pulses_per_pulse_train",
            "intertrain_interval_in_ms", "power_in_mW")})
        mouse, line, _ = h5["general/subject/subject_id"][()].decode().split("-")
        return d.assign(mouse=int(mouse), line=line), sorted(h5["acquisition"])


def all_epochs(version: str = DANDISET_VERSION, workers: int = 4) -> pd.DataFrame:
    """The epochs tables of every file of a version, one after the other."""
    with ProcessPoolExecutor(workers) as pool:
        return pd.concat([d for d, _ in pool.map(epochs_table, list_assets(version))], ignore_index=True)


def _retry(asset):
    for k in range(4):
        try:
            return load_session(asset)
        except Exception:
            if k == 3:
                raise
            time.sleep(3 * (k + 1))


def load_all(workers: int = 4) -> list[dict]:
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(_retry, list_assets()))


# --- measures on the photometry (the claims file's opening comment, unless said otherwise) ----------------------

def onsets(s: dict) -> np.ndarray:
    """First 100 Hz sample at or after each epoch's start_time."""
    return np.searchsorted(s["t"], s["epochs"].start_time.to_numpy() - 1e-9)


def window(s: dict, onset: int, a: int = -100, b: int = 150) -> np.ndarray:
    """Samples a to b around an onset, NaN where the recording has ended."""
    x = s["dff"][onset + a:onset + b]
    return np.pad(x.astype(float), (0, b - a - len(x)), constant_values=np.nan)


def code_integral(x: np.ndarray) -> float:
    """The code's measure on a 250-sample window: samples 91 to 200 minus the mean of samples 1 to 90, trapezoid in
    samples."""
    return np.trapezoid(x[90:200] - x[:90].mean())


def evoked(sessions: list[dict]) -> pd.DataFrame:
    """Evoked integrals in % dF/F times s, one row per train. main: the light-on period. code: the window of the code
    as intended (-0.1 to 1.0 s). as_written: the window chunking_index.m computes, which starts 1 s after onset."""
    rows = []
    for s in sessions:
        for o, e in zip(onsets(s), s["epochs"].itertuples()):
            last = np.searchsorted(s["t"], e.stop_time + 1e-9, "right")
            assert s["t"][-1] >= e.stop_time
            base = s["dff"][o - 100:o - 10].mean()
            rows.append({"mouse": s["mouse"], "line": s["line"], "group": s["group"], "power": e.power_in_mW,
                         "period": round(e.period_in_ms), "main": np.trapezoid(s["dff"][o:last] - base) / FS,
                         "code": code_integral(window(s, o)) / FS,
                         "as_written": code_integral(window(s, o, 100, 350)) / FS})
    return pd.DataFrame(rows)


def transients(s: dict, a: int = -100, b: int = 150) -> pd.DataFrame:
    """Spontaneous transients: samples a to b around every onset removed, the rest concatenated and z-scored; runs
    above z = -1 that reach z = 1. integral: % dF/F times s. per_duration: the published values' measure (source-data-link),
    the integral divided by the run's number of samples and scaled to 0.5 s."""
    keep = np.ones(len(s["dff"]), bool)
    for o in onsets(s):
        keep[max(0, o + a):o + b] = False
    v = s["dff"][keep]
    z = (v - v.mean()) / v.std(ddof=1)
    step = np.diff((z > LOW_Z).astype(int))
    up, down = np.flatnonzero(step == 1) + 1, np.flatnonzero(step == -1) + 1
    down = down[np.searchsorted(down, up[0]):] if len(up) else down        # a run touching either end is dropped
    rows = [(np.trapezoid(v[i:j]), j - i) for i, j in zip(up, down) if (z[i:j] > HIGH_Z).any()]
    d = pd.DataFrame(rows, columns=["samples_sum", "n"])
    d["integral"], d["per_duration"] = d.samples_sum / FS, d.samples_sum / d.n * 0.5
    return d.assign(mouse=s["mouse"], line=s["line"], group=s["group"])


# --- statistics -------------------------------------------------------------------------------------------------

READINGS = {"a Welch one-tailed": (False, "less"), "b Welch two-tailed": (False, "two-sided"),
            "c Student two-tailed": (True, "two-sided"), "d Student one-tailed": (True, "less")}


def cohens_d(wt, gs) -> float:
    """(WT mean - G2019S mean) / pooled SD."""
    wt, gs = np.asarray(wt, float), np.asarray(gs, float)
    s2 = ((len(wt) - 1) * wt.var(ddof=1) + (len(gs) - 1) * gs.var(ddof=1)) / (len(wt) + len(gs) - 2)
    return (wt.mean() - gs.mean()) / np.sqrt(s2)


def compare(d: pd.DataFrame, col: str) -> dict:
    """Pooled one-tailed Student t-test, G2019S lower. Windows cut by the end of a recording are dropped and counted."""
    wt, gs = d[d.group == "WT"][col].dropna(), d[d.group == "GS"][col].dropna()
    return {"n GS": len(gs), "n WT": len(wt), "dropped": int(d[col].isna().sum()), "mean GS": gs.mean(), "mean WT": wt.mean(),
            "p": stats.ttest_ind(gs, wt, alternative="less").pvalue, "d": cohens_d(wt, gs)}


def per_mouse(d: pd.DataFrame, col: str) -> tuple[pd.DataFrame, pd.Series]:
    """Each G2019S mouse against all WT values under the four readings; significant: mean lower and p < 0.05/n mice."""
    wt = d[d.group == "WT"][col].dropna()
    rows = {}
    for m, x in d[d.group == "GS"].groupby("mouse")[col]:
        x = x.dropna()
        rows[m] = {"n": len(x), "mean": x.mean(), "WT mean": wt.mean(), "d": cohens_d(wt, x),
                   **{k: stats.ttest_ind(x, wt, equal_var=ev, alternative=alt).pvalue
                      for k, (ev, alt) in READINGS.items()}}
    t = pd.DataFrame(rows).T
    lower = t["mean"] < t["WT mean"]
    return t, pd.Series({k: int((lower & (t[k] < 0.05 / len(t))).sum()) for k in READINGS})


def sidak_contrast(a, b, s2: float, df: int, pairs: int) -> tuple[float, float]:
    """Difference of means a - b and its Sidak-adjusted two-sided p on a pooled variance."""
    d = np.mean(a) - np.mean(b)
    p = 2 * stats.t.sf(abs(d) / np.sqrt(s2 * (1 / len(a) + 1 / len(b))), df)
    return d, 1 - (1 - p) ** pairs


def pooled(groups) -> tuple[float, int]:
    """Residual variance and degrees of freedom of the cell-means model (one-way, or two-way with interaction)."""
    df = sum(len(g) for g in groups) - len(groups)
    return sum(((np.asarray(g) - np.mean(g)) ** 2).sum() for g in groups) / df, df


# --- the paper's other deposits (claims with data: elsewhere) ---------------------------------------------------

SOURCE_DATA = "https://zenodo.org/api/records/19930567/files/Source%20data.xlsx/content"      # 10.5281/zenodo.19930567
SUPPLEMENT = "https://zenodo.org/api/records/19930567/files/Supplementary%20files.zip/content"
PAPER_CODE = "https://raw.githubusercontent.com/DombeckLab/lrrk2_photometry_analysis/1b551d1/"
PRIDE = "https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/05/"
PHOSPHO = PRIDE + "PXD065006/020623-Loukia-mouse-synaptosome-phos-quant_phosphopeptides.xlsx"
PULLDOWN = PRIDE + "PXD065125/FilteredDataset.pg_matrix.Brain_Rab3A.csv"
SDRF = PRIDE + "PXD065006/PXD065006_community_annotated.sdrf.tsv"
LIMMA = PRIDE + "PXD065125/Brain_Rab3A.DifferentialAbundance_volcano.csv"


def sheets(content: bytes) -> dict[str, list]:
    """Every sheet of a workbook as a list of rows; empty cells are ''."""
    wb = CalamineWorkbook.from_filelike(io.BytesIO(content))
    return {n: wb.get_sheet_by_name(n).to_python(skip_empty_area=False) for n in wb.sheet_names}


def column(rows: list, first: int, last: int, col: int) -> np.ndarray:
    """The numbers in a column of a source data sheet, rows first to last - 1 (counted from 0)."""
    return np.array([r[col] for r in rows[first:last] if col < len(r) and isinstance(r[col], (int, float))], float)


def image_list(accession: str) -> list[dict]:
    """Files of a BioImage Archive study, with path and size."""
    out = []
    while True:
        for k in range(5):
            r = requests.post(f"https://www.ebi.ac.uk/biostudies/api/v1/files/{accession}",
                              data={"start": len(out), "length": 100}, timeout=120)
            if r.ok and "data" in r.json():                 # now and then the service answers without the list
                break
            time.sleep(4 * (k + 1))
        r.raise_for_status()
        j = r.json()
        out += j["data"]
        if len(out) >= j["recordsTotal"] or not j["data"]:
            assert len(out) == j["recordsTotal"]
            return out


def _image(f: dict) -> bytes:
    acc = "S-BIAD2074"
    url = f"://ftp.ebi.ac.uk/biostudies/fire/S-BIAD/074/{acc}/Files/{quote(f['path'])}"
    why = ""
    # The server drops some connections at random, and for minutes at a time serves a copy cut to 4096 bytes of some
    # images. A short copy is never used: the file is asked for again, by https and http in turn (one of the two often
    # answers when the other does not), and after 30 tries the run fails.
    for k in range(30):
        try:
            r = requests.get(("https", "http")[k % 2] + url, timeout=(20, 40))
            if r.ok and len(r.content) == f["Size"]:
                return r.content
            why = f"status {r.status_code}, {len(r.content)} of {f['Size']} bytes"
        except requests.RequestException as e:
            why = repr(e)
        time.sleep(min(2 * (k + 1), 15))
    raise IOError(f"{f['path']}: {why}")


def synaptosome_images(files: list[dict], workers: int = 4) -> pd.DataFrame:
    """fiji.analyse on every image: 12 downloads at once (the server refuses many more), 4 processes."""
    rows = []
    with ThreadPoolExecutor(12) as net, ProcessPoolExecutor(workers) as cpu:
        def one(f):
            return f, cpu.submit(fiji.analyse, _image(f)).result()
        for f, r in net.map(one, files):
            _, folder, name = f["path"].split("/")
            m = re.match(r"Export_(ki|wt)(\d+)_BSN(\d+)", name, re.I)
            r.pop("levels")
            rows.append({"folder": folder, "group": {"ki": "GS", "wt": "WT"}[m[1].lower()], "mouse": int(m[2]),
                         "area": int(m[3]), **r})
    return pd.DataFrame(rows)


@functools.lru_cache(maxsize=1)
def source_data() -> dict[str, list]:
    """The paper's Source Data workbook (28 MB), read once per session."""
    return sheets(content(SOURCE_DATA))


# Where each published table sits: sheet, first row, column of the mouse; then group, power, 250 samples at 100 Hz.
PUBLISHED_TRACES = {"6C": ("Fig. 6c-d", 2, 0), "S7B": ("Suppl. Fig. 7b-c", 1, 1), "S8D": ("Suppl. Fig. 8b-e", 1, 12)}


def published_traces(panel: str) -> pd.DataFrame:
    """Published triggered traces: mouse, group, power, rank within mouse and power, trace."""
    sheet, first, c = PUBLISHED_TRACES[panel]
    rows = [r for r in source_data()[sheet][first:] if len(r) > c and r[c] != ""]
    d = pd.DataFrame({"mouse": [int(r[c]) for r in rows], "group": [r[c + 1] for r in rows],
                      "power": [float(r[c + 2]) for r in rows],
                      "trace": [np.array(r[c + 3:c + 253], float) for r in rows]})
    d["rank"] = d.groupby(["mouse", "power"]).cumcount()
    return d


def published_evoked(traces: pd.DataFrame, sessions: dict[int, dict]) -> pd.DataFrame:
    """Published traces integrated as evoked() does the dandiset's signals: main over the light-on period of the train
    each is matched to (by power and rank), code over the code's intended window. A trace starts 100 samples before
    the onset."""
    rows = []
    for r in traces.itertuples():
        s = sessions[r.mouse]
        k = np.flatnonzero(np.isclose(s["epochs"].power_in_mW, r.power))[r.rank]
        n = np.searchsorted(s["t"], s["epochs"].stop_time[k] + 1e-9, "right") - onsets(s)[k]
        rows.append({"mouse": r.mouse, "group": r.group, "power": r.power,
                     "main": np.trapezoid(r.trace[100:100 + n] - r.trace[:90].mean()) / FS,
                     "code": code_integral(r.trace) / FS})
    return pd.DataFrame(rows)


def published_values(sheet: str, first: int, mouse: int, group: int, value: int, power: int | None = None) -> pd.DataFrame:
    """Published integrals: mouse, group, value, and power where the table has one."""
    rows = [r for r in source_data()[sheet][first:] if len(r) > value and r[mouse] != ""]
    d = pd.DataFrame({"mouse": [int(r[mouse]) for r in rows], "group": [r[group] for r in rows],
                      "value": [float(r[value]) for r in rows]})
    return d if power is None else d.assign(power=[float(r[power]) for r in rows])


def smooth470(s: dict) -> np.ndarray:
    """The raw 470 nm signal binned at the camera triggers and smoothed as the dF/F is (20-sample moving mean): the
    recording without the baseline correction."""
    x = np.nan_to_num(s["binned470"], nan=np.nanmedian(s["binned470"]))
    return np.convolve(x, np.ones(20) / 20, "same")


def best_match(signal: np.ndarray, trace: np.ndarray) -> tuple[float, int]:
    """Highest correlation of a trace with any stretch of a signal, and where that stretch starts."""
    x, n = trace - trace.mean(), len(trace)
    c = fftconvolve(signal, x[::-1], "valid")
    s1, s2 = np.cumsum(np.r_[0, signal]), np.cumsum(np.r_[0, signal ** 2])
    var = (s2[n:] - s2[:-n]) - (s1[n:] - s1[:-n]) ** 2 / n
    r = c / np.sqrt(np.maximum(var, 1e-9) * (x ** 2).sum())
    return float(r.max()), int(r.argmax())


def load_mouse(mouse: int, version: str = DANDISET_VERSION) -> dict:
    return _retry(next(a for a in list_assets(version) if f"{mouse}-" in a["path"]))


def trigger_by_power(mouse: int, version: str) -> pd.Series:
    """Median voltage of the raw LED trigger's trains (from DANDISET_VERSION, the only one that holds the trigger) at
    each power as a version labels it."""
    (h5, new), (old_h5, labelled) = (open_nwb(next(a for a in list_assets(v) if f"{mouse}-" in a["path"]))
                                     for v in (DANDISET_VERSION, version))
    trigger = new.acquisition["RawOptoStimulationVoltage"]
    trains = raw_trains(trigger.data[:], trigger.rate)
    trains = trains[(trains.stop - trains.start).between(0.2, 1)]
    epochs = labelled.intervals["OptogeneticEpochsTable"]
    power, start = epochs["power_in_mW"][:], epochs["start_time"][:]
    h5.close(), old_h5.close()
    assert len(trains) == len(power) and np.abs(trains.start.to_numpy() - start).max() < 0.05
    return trains.volts.groupby(np.asarray(power)).median()
