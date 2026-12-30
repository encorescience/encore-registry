"""Loading and measures for the resting-state EEG of OPENNEURO:ds007609, snapshot 1.0.0.

Shalamberidze, Nash & Caplan (2025), Imaging Neuroscience, doi:10.1162/imag.a.44.

Each participant has a continuous 256-channel recording at 500 Hz (EEGLAB .set header and .fdt samples),
raw (Cz reference) and as cleaned by the authors (derivatives/preprocessed: 0.1 to 50 Hz, line noise
removed, bad channels and artifact components removed, average reference, bad channels interpolated).
Files are read into memory from the addresses OpenNeuro's API gives for the snapshot, which are pinned
S3 object versions. Nothing is written to disk.

Where the parameters come from ("claims file" is claims/shalamberidze-2025.yaml, whose opening comment
names the shared measures and the open details A to I):

- Wavelet of 6 cycles, 1 to 32 Hz, 95th percentile power threshold, three-cycle duration threshold,
  theta 4 to 8 Hz, alpha 9 to 14 Hz, 60 s phases less 12 s of shoulders: claims file, shared measures
  (Methods, Oscillation analysis).
- Frequency grids A1 and A2, shoulders B1 and B2, power windows C1 and C2, power scales D1 and D2,
  background fits E1 and E2: claims file, open details A to E.
- The formulas of the wavelet, the background fit (mean over time of log10 power, regressed on log10
  frequency), the threshold (chi-square with 2 df, scaled to the fitted power) and the detection (runs
  above threshold whose length reaches the duration threshold) follow the published BOSC functions
  BOSC_tf, BOSC_bgfit, BOSC_thresholds and BOSC_detect, the method the paper cites (Caplan et al. 2001,
  Whitten et al. 2011), read in https://github.com/jkosciessa/eBOSC at commit
  dded83f88e55a80d33da4b969ce1b39fe050822a, external/BOSC. The paper links no code of its own.
- Sensors: Fz E21, Pz E101, F3 E36, F4 E224, F7 E47, F8 E2, the 10-20 equivalents of the HydroCel
  256 net. Assumption (open detail H): the paper does not list its sensors. The notebook checks them
  against the sensor positions. The sensor nearest the 10-20 position differs for Fz (E15), F7 (E55)
  and F8 (E221); these are run as a second reading, H2.
- Reference F1 is the deposited average reference. F2, Cz, is approximated: Cz itself is not among the
  deposited channels, so the mean of the five sensors nearest the vertex is subtracted. Assumption.
- The Bayes factors use the JZS prior with r scale 0.354 (claims file, pz-alpha-eo-bayes-inconclusive);
  the integral is that of Rouder & Morey (2012), which JASP uses.
"""

from __future__ import annotations

import io
import itertools
import json
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy import fft as sfft
from scipy import integrate, stats
from scipy.io import loadmat
from scipy.signal import butter, sosfiltfilt
from scipy.special import eval_legendre

DATASET_ID = "ds007609"
SNAPSHOT = "1.0.0"
NEWEST = "1.1.0"     # read only to see whether a problem found in 1.0.0 is still there

FS = 500
SENSORS = {"Fz": "E21", "Pz": "E101", "F3": "E36", "F4": "E224", "F7": "E47", "F8": "E2"}
ELECTRODES = list(SENSORS)
NEAREST = {"Fz": "E15", "Pz": "E101", "F3": "E36", "F4": "E224", "F7": "E55", "F8": "E221"}  # reading H2
IDEAL = {"Fz": (0, .256), "Pz": (180, .256), "F3": (-39, .333), "F4": (39, .333),   # 10-20 positions as
         "F7": (-54, .511), "F8": (54, .511)}                      # EEGLAB theta and radius (standard 10-20)
VERTEX = ["E9", "E45", "E81", "E132", "E186"]   # the five sensors nearest Cz, for reading F2

GRID_A1 = 2.0 ** (np.arange(21) / 4)            # 20 steps, 21 frequencies
GRID_A2 = np.logspace(0, 5, 20, base=2)         # 20 frequencies
FREQS = np.concatenate([GRID_A1, GRID_A2])
GRIDS = {"A1": slice(0, 21), "A2": slice(21, 41)}
THETA, ALPHA = (4.0, 8.0), (9.0, 14.0)
CYCLES = 6
PERCENTILE = 0.95
MIN_CYCLES = 3
PHASE_S = 60.0
WINDOWS = {"B1": (6.0, 54.0), "B2": (12.0, 60.0), "full": (0.0, 60.0), "B1+18ms": (6.018, 54.018)}
BACKGROUNDS = ["whole", "phases", "condition", "phase"]   # E1, E1 cut to the four phases, E2, E2
# Further single fits for one trace, asked for by the verifier: over which samples log power is averaged
# before the fit, or (last) power averaged before its logarithm. Seconds are relative to each beep.
SINGLE_FITS = ["whole recording (E1)", "first beep to the end", "first beep to 60 s after the last", "four phases, 60 s (E1')",
               "four windows, 6 to 54 s", "four windows, 0 to 48 s", "whole recording, fit up to 25 Hz", "whole recording, log of mean power"]
CONDITIONS = ["EO", "EC", "EO", "EC"]                      # order of the phases (Methods; events.tsv)
BIN_S = 0.1                      # time bins kept for the reliability analysis (Pepisode and log10 power)

_files: dict[str, dict] = {}


# ---- files -------------------------------------------------------------------------------------------

def snapshot_files(tag: str = SNAPSHOT) -> dict:
    """filename -> file record of a snapshot, with its checksum key (id) and pinned address."""
    if tag not in _files:
        query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
                 '{ filename size annexed directory id urls } } }' % (DATASET_ID, tag))
        request = urllib.request.Request("https://openneuro.org/crn/graphql",
                                         data=json.dumps({"query": query}).encode(),
                                         headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(request, timeout=120) as response:
            listing = json.load(response)["data"]["snapshot"]["files"]
        _files[tag] = {f["filename"]: f for f in listing if not f["directory"]}
    return _files[tag]


def read(name: str, tag: str = SNAPSHOT) -> bytes:
    record = snapshot_files(tag)[name]
    for attempt in range(5):
        try:
            with urllib.request.urlopen(record["urls"][0], timeout=300) as response:
                data = response.read()
            if len(data) == record["size"]:
                return data
        except OSError:
            if attempt == 4:
                raise
        time.sleep(2 * (attempt + 1))
    raise OSError(f"{name}: incomplete read")


def table(name: str, tag: str = SNAPSHOT) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(read(name, tag)), sep="\t", na_values="n/a", keep_default_na=True)


def scores() -> pd.DataFrame:
    """The questionnaire scores under the paper's names, one row per participant."""
    bis, stai, tipi = (table(f"phenotype/{n}.tsv").set_index("participant_id") for n in ("bis", "stai", "tipi"))
    out = pd.DataFrame({"BIS": bis.bis_total, "J-BIS": bis.bis_jackson, "J-FFFS": bis.fffs_jackson,
                        "STAI": stai.stai_trait})
    # The file holds emotional stability. The paper's neuroticism (items 4 and 9, item 9 reversed) is
    # its mirror image on the 2 to 14 range.
    out["TIPI"] = 16 - tipi.tipi_emotional_stability
    return out


def subjects() -> list[str]:
    return sorted({n.split("/")[0] for n in snapshot_files() if n.startswith("sub-")})


def path(subject: str, kind: str, ext: str) -> str:
    if kind == "raw":
        return f"{subject}/eeg/{subject}_task-rest_eeg.{ext}"
    return f"derivatives/preprocessed/{subject}/eeg/{subject}_task-rest_desc-preproc_eeg.{ext}"


def header(subject: str, kind: str = "preproc") -> dict:
    m = loadmat(io.BytesIO(read(path(subject, kind, "set"))), squeeze_me=True, struct_as_record=False)
    eeg = m["EEG"] if "EEG" in m else type("EEG", (), m)
    events = np.atleast_1d(eeg.event)
    weights = np.atleast_2d(np.asarray(eeg.icaweights))
    winv = np.atleast_2d(np.asarray(eeg.icawinv))
    beeps = np.array([e.latency for e in events if str(e.type).strip() == "Beep"], float)
    return {"labels": [str(c.labels) for c in eeg.chanlocs],
            "theta": np.array([c.theta for c in eeg.chanlocs], float),
            "radius": np.array([c.radius for c in eeg.chanlocs], float),
            "xyz": np.array([[c.X, c.Y, c.Z] for c in eeg.chanlocs], float),
            "srate": float(eeg.srate), "pnts": int(eeg.pnts), "ref": str(eeg.ref),
            "beeps": beeps, "event_types": [str(e.type) for e in events],
            "ica_channels": int(np.size(eeg.icachansind)), "ica_kept": weights.shape[0] if weights.size else 0,
            "ica_channel_index": np.atleast_1d(np.asarray(eeg.icachansind)).astype(int) if np.size(eeg.icachansind) else np.array([], int),
            "winv_shape": winv.shape, "history": str(getattr(eeg, "history", ""))}


def samples(subject: str, kind: str, n_channels: int = 256) -> np.ndarray:
    """All samples of a recording, time by channel, as stored (float32, microvolts)."""
    return np.frombuffer(read(path(subject, kind, "fdt")), "<f4").reshape(-1, n_channels)


# ---- BOSC --------------------------------------------------------------------------------------------

def wavelet_power(x: np.ndarray, freqs: np.ndarray = FREQS, fs: float = FS) -> np.ndarray:
    """BOSC_tf: squared modulus of the convolution with Morlet wavelets, frequency by time."""
    n = len(x)
    st = CYCLES / (2 * np.pi * np.asarray(freqs))
    longest = int(np.ceil(7.2 * st.max() * fs)) + 2
    size = sfft.next_fast_len(n + longest)
    fx = sfft.fft(x, size)
    out = np.empty((len(freqs), n))
    for i, (f, s) in enumerate(zip(freqs, st)):
        t = np.arange(-3.6 * s, 3.6 * s + 1e-12, 1 / fs)
        m = np.exp(-t**2 / (2 * s**2) + 2j * np.pi * f * t) / np.sqrt(s * np.sqrt(np.pi))
        y = sfft.ifft(fx * sfft.fft(m, size))
        start = int(np.ceil(len(m) / 2)) - 1
        out[i] = np.abs(y[start:start + n]) ** 2
    return out


def background(mean_log_power: np.ndarray, freqs: np.ndarray) -> np.ndarray:
    """BOSC_bgfit: fitted background power at each frequency."""
    slope, intercept = np.polyfit(np.log10(freqs), mean_log_power, 1)
    return 10 ** (intercept + slope * np.log10(freqs))


def detect(power: np.ndarray, threshold: float, min_samples: float) -> np.ndarray:
    """BOSC_detect: runs above threshold at least min_samples long. Boolean per sample."""
    above = power > threshold
    edges = np.flatnonzero(np.diff(np.concatenate([[0], above.view(np.int8), [0]])))
    starts, stops = edges[::2], edges[1::2]
    keep = (stops - starts) >= min_samples
    marks = np.zeros(len(power) + 1, np.int32)
    marks[starts[keep]] += 1
    marks[stops[keep]] -= 1
    return np.cumsum(marks[:-1]) > 0


def band_index(freqs: np.ndarray, band: tuple) -> np.ndarray:
    return np.flatnonzero((freqs >= band[0] - 1e-9) & (freqs <= band[1] + 1e-9))


def single_fits(power: np.ndarray, logp: np.ndarray, onsets: np.ndarray) -> np.ndarray:
    """Pepisode [variant, frequency, phase] on grid A1 with shoulders B1, for each background of SINGLE_FITS."""
    f, n = GRID_A1, logp.shape[1]
    first, last = int(onsets[0]), int(onsets[3] + PHASE_S * FS)
    parts = lambda a, b: np.concatenate([logp[:, int(o + a * FS):min(int(o + b * FS), n)] for o in onsets], 1).mean(1)
    whole, low = logp.mean(1), f < 25.5
    slope, intercept = np.polyfit(np.log10(f[low]), whole[low], 1)
    fits = [background(whole, f), background(logp[:, first:].mean(1), f), background(logp[:, first:last].mean(1), f),
            background(parts(0, 60), f), background(parts(6, 54), f), background(parts(0, 48), f),
            10 ** (intercept + slope * np.log10(f)), background(np.log10(power.mean(1)), f)]
    chi = stats.chi2.ppf(PERCENTILE, 2) / 2
    out = np.empty((len(fits), len(f), 4))
    for v, fit in enumerate(fits):
        for i in range(len(f)):
            hits = detect(power[i], fit[i] * chi, MIN_CYCLES * FS / f[i])
            out[v, i] = [hits[int(o + 6 * FS):int(o + 54 * FS)].mean() for o in onsets]
    return out


def measure_subject(x: np.ndarray, onsets: np.ndarray, keep_bins: bool = False) -> dict:
    """Every reading of Pepisode and power for one trace.

    x: samples; onsets: sample index (from 0) of each phase's beep. Returns pep [frequency, background,
    window, phase] and power [frequency, window, phase, (mean of power, mean of log10 power)].
    """
    n = len(x)
    power = wavelet_power(x)
    logp = np.log10(power)
    phase_at = [slice(int(o), min(int(o + PHASE_S * FS), n)) for o in onsets]
    chi = stats.chi2.ppf(PERCENTILE, 2) / 2
    windows = [[slice(int(round(o + a * FS)), min(int(round(o + b * FS)), n)) for o in onsets]
               for a, b in WINDOWS.values()]
    pep = np.zeros((len(FREQS), len(BACKGROUNDS), len(WINDOWS), 4))
    pw = np.zeros((len(FREQS), len(WINDOWS), 4, 2))
    per_phase = np.stack([logp[:, s].mean(1) for s in phase_at], 1)
    condition = np.stack([per_phase[:, [0, 2]].mean(1), per_phase[:, [1, 3]].mean(1)], 1)
    means = {"whole": np.repeat(logp.mean(1)[:, None], 4, 1),
             "phases": np.repeat(per_phase.mean(1)[:, None], 4, 1),
             "condition": condition[:, [0, 1, 0, 1]], "phase": per_phase}
    bins = {}
    width, nb = int(BIN_S * FS), int(PHASE_S / BIN_S)
    if keep_bins:         # band means in time bins: Pepisode for every grid and background, power for grid A1
        bins = {"pep": np.zeros((len(GRIDS), len(BACKGROUNDS), 2, 4, nb)), "power": np.zeros((2, 4, nb))}

    def in_bins(trace, o):
        seg = trace[o:o + nb * width].astype(float)
        return np.pad(seg, (0, nb * width - len(seg)), constant_values=np.nan).reshape(nb, width).mean(1)

    for w, slices in enumerate(windows):
        for p, s in enumerate(slices):
            pw[:, w, p, 0] = power[:, s].mean(1)
            pw[:, w, p, 1] = logp[:, s].mean(1)
    for g, grid in enumerate(GRIDS.values()):
        index = np.arange(len(FREQS))[grid]
        f = FREQS[grid]
        groups = [band_index(f, band) for band in (THETA, ALPHA)]
        members = {int(k): (band, len(group)) for band, group in enumerate(groups) for k in group}
        for b, name in enumerate(BACKGROUNDS):
            fits = np.stack([background(means[name][grid, p], f) for p in range(4)], 1)
            for k, i in enumerate(index):
                done = {}
                for p in range(4):
                    level = fits[k, p] * chi
                    if level not in done:
                        done[level] = detect(power[i], level, MIN_CYCLES * FS / f[k])
                    hits = done[level]
                    for w in range(len(WINDOWS)):
                        pep[i, b, w, p] = hits[windows[w][p]].mean()
                    if keep_bins and k in members:
                        band, size = members[k]
                        bins["pep"][g, b, band, p] += in_bins(hits, int(onsets[p])) / size
                        if g == 0 and b == 0:
                            bins["power"][band, p] += in_bins(logp[i], int(onsets[p])) / size
    fits = single_fits(power[GRIDS["A1"]], logp[GRIDS["A1"]], onsets) if keep_bins else None
    return {"pep": pep, "power": pw, "bins": bins, "single_fits": fits}


def load_subject(subject: str) -> dict:
    """Header facts and all measures of one participant, from the authors' cleaned data."""
    h = header(subject)
    data = samples(subject, "preproc", len(h["labels"]))
    at = {label: i for i, label in enumerate(h["labels"])}
    traces = {e: data[:, at[s]].astype(float) for e, s in SENSORS.items()}
    nearest = {e: data[:, at[s]].astype(float) for e, s in NEAREST.items() if s != SENSORS[e]}
    vertex = data[:, [at[v] for v in VERTEX]].astype(float).mean(1)
    facts = {"samples": len(data), "finite": bool(np.isfinite(data[::50]).all()),
             "sd_uv": {e: float(t.std()) for e, t in traces.items()},
             "sd_above_1hz": {e: float(sosfiltfilt(butter(4, 1, "highpass", fs=FS, output="sos"), traces[e] - traces[e].mean()).std()) for e in ("Fz", "Pz")},
             "spline_residual": spline_residuals(h, data), **raw_check(subject, h, data)}
    del data
    onsets = h["beeps"] - 1       # EEGLAB latencies count from 1
    result = {"subject": subject, "header": h, **facts, "pep": {}, "power": {}, "bins": {}, "single_fits": {}}
    for ref in ("F1", "F2", "H2"):
        pep, power = [], []
        for e in ELECTRODES:
            if ref == "H2" and e not in nearest:       # same sensor as in F1
                pep.append(result["pep"]["F1"][ELECTRODES.index(e)])
                power.append(result["power"]["F1"][ELECTRODES.index(e)])
                if e in ("Fz", "Pz"):
                    result["bins"][ref, e] = result["bins"]["F1", e]
                continue
            x = {"F1": traces[e], "F2": traces[e] - vertex, "H2": nearest.get(e)}[ref]
            m = measure_subject(x - x.mean(), onsets, keep_bins=e in ("Fz", "Pz"))
            pep.append(m["pep"])
            power.append(m["power"])
            if m["bins"]:
                result["bins"][ref, e] = m["bins"]
            if ref == "F1" and m["bins"]:
                result["single_fits"][e] = m["single_fits"]
        result["pep"][ref] = np.stack(pep)
        result["power"][ref] = np.stack(power)
    return result


def raw_check(subject: str, h: dict, clean: np.ndarray) -> dict:
    """Does the cleaned file hold the same recording as the raw one? Correlation of the two at 8 to 13 Hz
    in every sensor kept for the ICA, both referenced to the mean of those sensors, over the 100 s
    after the first beep of each file; the median over sensors, and the same with the cleaned data shifted by 5 s."""
    sos = butter(4, [8, 13], "bandpass", fs=FS, output="sos")
    keep = h["ica_channel_index"] - 1
    raw_beeps = header(subject, "raw")["beeps"]       # each file by its own beeps: five cleaned files start later
    raw = samples(subject, "raw")
    first = int(raw_beeps[0])
    out = {"raw_samples": len(raw), "raw_beeps": raw_beeps, "raw_head": raw[first:first + 2000, :20].astype(float).mean(1),
           "flat_channels": int((raw[::25].std(0) == 0).sum())}
    z = []
    for data, beeps in ((raw, raw_beeps), (clean, h["beeps"])):
        x = data[int(beeps[0]):int(beeps[0]) + 100 * FS][:, keep].astype(float)
        x = sosfiltfilt(sos, x - x.mean(1, keepdims=True), axis=0)
        z.append((x - x.mean(0)) / x.std(0))
    out["raw_r"] = float(np.median((z[0] * z[1]).mean(0)))
    out["raw_r_shifted"] = float(np.median((z[0] * np.roll(z[1], 5 * FS, 0)).mean(0)))
    return out


def spline_residuals(h: dict, data: np.ndarray, electrodes: list[str] = ELECTRODES) -> dict:
    """How far each electrode of the cleaned data is from the spherical spline of the sensors kept for the
    ICA, as EEGLAB's eeg_interp computes it (method spherical: order 4, 7 terms): SD of the difference over
    SD of the signal. 0 means the sensor was interpolated."""
    xyz = h["xyz"] / np.linalg.norm(h["xyz"], axis=1, keepdims=True)
    keep = h["ica_channel_index"] - 1
    first = int(h["beeps"][0])
    data = data[first:first + 20000:10].astype(float)

    def g(a, b):
        cosine = 1 - np.sqrt(((a[:, None] - b[None]) ** 2).sum(-1))      # as EEGLAB has it
        return sum((2 * n + 1) / (n**4 * (n + 1) ** 4) * eval_legendre(n, cosine) for n in range(1, 8)) / (4 * np.pi)

    out = {}
    for e in electrodes:
        i = int(SENSORS[e][1:]) - 1
        base = keep[keep != i]
        v = data[:, base]
        mean = v.mean(1, keepdims=True)
        A = np.vstack([g(xyz[base], xyz[base]), np.ones(len(base))])
        C = np.linalg.pinv(A) @ np.vstack([(v - mean).T, np.zeros(len(v))])
        estimate = (g(xyz[[i]], xyz[base]) @ C)[0] + mean[:, 0]
        out[e] = float((data[:, i] - estimate).std() / data[:, i].std())
    return out


def load_all(names: list[str] | None = None, workers: int = 4) -> list[dict]:
    names = names or subjects()
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(load_subject, names))


# ---- readings ----------------------------------------------------------------------------------------

BASE = {"grid": "A1", "window": "B1", "power_window": "C1", "scale": "D1", "background": "whole", "ref": "F1"}
READINGS = {
    "base (A1 B1 C1 D1 E1 F1)": {},
    "A2 20 frequencies": {"grid": "A2"},
    "B2 shoulders at start": {"window": "B2"},
    "C2 power over 60 s": {"power_window": "C2"},
    "D1' log before averaging": {"scale": "D1'"},
    "D1'' log of each phase mean": {"scale": "D1''"},
    "D2 power untransformed": {"scale": "D2"},
    "E1' fit over the 4 phases": {"background": "phases"},
    "E2 fit per condition": {"background": "condition"},
    "E2 fit per phase": {"background": "phase"},
    "F2 Cz reference (approx.)": {"ref": "F2"},
    "H2 sensors by position": {"ref": "H2"},
    "beep + 18 ms": {"window": "B1+18ms"},
}
# The power reading adopted (notebook, "Which power reading"): C2, the whole 60 s, as the legend of Figure 3
# says for power; and D1', the logarithm taken before averaging over time, frequencies and phases.
# Assumption, identified by its fit to printed coefficients of the same regressions the claims test. D1'' averages
# over time first, then takes the logarithm at each frequency and phase, then averages those.
ADOPTED = {"power_window": "C2", "scale": "D1'"}
POWER_ADOPTED = {
    "ADOPTED (A1 C2 D1' F1)": ADOPTED,
    "adopted, A2": {**ADOPTED, "grid": "A2"},
    "adopted, F2": {**ADOPTED, "ref": "F2"},
    "adopted, H2": {**ADOPTED, "ref": "H2"},
}
PEP_READINGS = [r for r in READINGS if r[:2] not in ("C2", "D1", "D2")]
POWER_READINGS = [r for r in READINGS if r[:2] not in ("E1", "E2")]


def spectra(data: list[dict], measure: str, **reading) -> np.ndarray:
    """Pepisode, or power, per participant, electrode, frequency and phase, under one reading."""
    r = {**BASE, **reading}
    g = GRIDS[r["grid"]]
    names = list(WINDOWS)
    if measure == "pep":
        w, b = names.index(r["window"]), BACKGROUNDS.index(r["background"])
        return np.stack([d["pep"][r["ref"]][:, g, b, w, :] for d in data])
    w = names.index("full" if r["power_window"] == "C2" else r["window"])
    values = np.stack([d["power"][r["ref"]][:, g, w, :, 1 if r["scale"] == "D1'" else 0] for d in data])
    return np.log10(values) if r["scale"] == "D1''" else values


def band_table(data: list[dict], measure: str, **reading) -> pd.DataFrame:
    """One row per participant, columns such as 'Fz theta EO'. A condition is the mean of its two phases."""
    r = {**BASE, **reading}
    s = spectra(data, measure, **reading)
    f = FREQS[GRIDS[r["grid"]]]
    columns = {}
    for e, electrode in enumerate(ELECTRODES):
        for name, band in (("theta", THETA), ("alpha", ALPHA)):
            values = s[:, e][:, band_index(f, band)].mean(1)
            for c, phases in (("EO", [0, 2]), ("EC", [1, 3])):
                v = values[:, phases].mean(1)
                if measure == "power" and r["scale"] == "D1":
                    v = np.log10(v)
                columns[f"{electrode} {name} {c}"] = v
    return pd.DataFrame(columns, index=[d["subject"] for d in data])


def single_fit_tables(data: list[dict]) -> dict[str, pd.DataFrame]:
    """Band Pepisode at Fz and Pz under each background of SINGLE_FITS."""
    out = {}
    for v, name in enumerate(SINGLE_FITS):
        columns = {}
        for e in ("Fz", "Pz"):
            x = np.stack([d["single_fits"][e][v] for d in data])
            for label, band in (("theta", THETA), ("alpha", ALPHA)):
                values = x[:, band_index(GRID_A1, band)].mean(1)
                for c, phases in (("EO", [0, 2]), ("EC", [1, 3])):
                    columns[f"{e} {label} {c}"] = values[:, phases].mean(1)
        out[name] = pd.DataFrame(columns, index=[d["subject"] for d in data])
    return out


def predictors(*electrodes: str) -> list[str]:
    return [f"{e} {b} {c}" for e in electrodes for b in ("theta", "alpha") for c in ("EO", "EC")]


# ---- statistics --------------------------------------------------------------------------------------

def ols(X: pd.DataFrame, y: pd.Series) -> dict:
    """Ordinary least squares with an intercept; two-sided t tests and the overall F test."""
    ok = X.notna().all(axis=1) & np.isfinite(X).all(axis=1) & y.notna()
    A, b = X[ok].to_numpy(float), y[ok].to_numpy(float)
    n, k = A.shape
    D = np.column_stack([np.ones(n), A])
    coef, *_ = np.linalg.lstsq(D, b, rcond=None)
    resid = b - D @ coef
    df = n - k - 1
    sse, sst = resid @ resid, ((b - b.mean()) ** 2).sum()
    se = np.sqrt(np.diag(np.linalg.inv(D.T @ D)) * sse / df)
    r2 = 1 - sse / sst
    F = (r2 / k) / ((1 - r2) / df)
    t = coef[1:] / se[1:]
    terms = pd.DataFrame({"b": coef[1:], "beta": coef[1:] * A.std(0, ddof=1) / b.std(ddof=1), "t": t,
                          "p": 2 * stats.t.sf(np.abs(t), df)}, index=X.columns)
    return {"n": n, "df": df, "R2": r2, "adjR2": 1 - (1 - r2) * (n - 1) / df, "F": F,
            "p": stats.f.sf(F, k, df), "terms": terms}


def jzs_log_bf(r2: float, n: int, k: int, rscale: float = 0.354) -> float:
    """log Bayes factor of a regression with k predictors against the intercept (Rouder & Morey 2012)."""
    if k == 0:
        return 0.0
    scale = rscale**2 * n / 2

    def log_f(u):                      # g = exp(u)
        g = np.exp(u)
        prior = 0.5 * np.log(scale) - 0.5 * np.log(np.pi) - 1.5 * u - scale / g
        return 0.5 * (n - k - 1) * np.log1p(g) - 0.5 * (n - 1) * np.log1p(g * (1 - r2)) + prior + u

    grid = np.linspace(-10, 25, 3501)
    top = log_f(grid).max()
    value = integrate.simpson(np.exp(log_f(grid) - top), x=grid)
    return float(np.log(value) + top)


def inclusion_bf(X: pd.DataFrame, y: pd.Series, model_prior: str = "beta-binomial") -> pd.Series:
    """Inclusion Bayes factor of each predictor over all subsets, as JASP's Bayesian linear regression."""
    ok = X.notna().all(axis=1) & np.isfinite(X).all(axis=1) & y.notna()
    A, b = X[ok].to_numpy(float), y[ok].to_numpy(float)
    n, k = A.shape
    A = A - A.mean(0)
    b = b - b.mean()
    members, logs, priors = [], [], []
    from math import comb
    for size in range(k + 1):
        for subset in itertools.combinations(range(k), size):
            r2 = 0.0
            if size:
                S = A[:, subset]
                coef, *_ = np.linalg.lstsq(S, b, rcond=None)
                r2 = 1 - ((b - S @ coef) ** 2).sum() / (b @ b)
            members.append([j in subset for j in range(k)])
            logs.append(jzs_log_bf(r2, n, size))
            priors.append(1 / ((k + 1) * comb(k, size)) if model_prior == "beta-binomial" else 0.5**k)
    members, logs, priors = np.array(members), np.array(logs), np.array(priors)
    post = np.exp(logs - logs.max()) * priors
    post /= post.sum()
    odds = lambda w: np.array([w[members[:, j]].sum() / w[~members[:, j]].sum() for j in range(k)])
    return pd.Series(odds(post) / odds(priors), index=X.columns)


def pearson(x: pd.Series, y: pd.Series) -> tuple[float, float, int]:
    ok = np.isfinite(x.to_numpy(float)) & y.notna().to_numpy()
    r = stats.pearsonr(x[ok], y[ok])
    return float(r.statistic), float(r.pvalue), int(ok.sum())


# ---- reliability analysis (Figure 3) -----------------------------------------------------------------

SEGMENT_BINS = 10       # 1 s segments for draw (i). Assumption: the paper gives no segment length.
PERCENTAGES = np.arange(10, 101, 10)


def binned(data: list[dict], measure: str, **reading) -> np.ndarray:
    """Band values in 0.1 s bins: participant, (Fz, Pz), (theta, alpha), phase, bin. Pepisode over the 48 s
    left by the shoulders, under any reading of details A, B, E, F and H; log10 power over the 60 s (Figure 3 legend)."""
    r = {**BASE, **reading}
    if measure == "power":
        return np.stack([np.stack([d["bins"][r["ref"], e]["power"] for e in ("Fz", "Pz")]) for d in data])
    g, b = list(GRIDS).index(r["grid"]), BACKGROUNDS.index(r["background"])
    start, stop = (int(round(t / BIN_S)) for t in WINDOWS[r["window"]])
    return np.stack([np.stack([d["bins"][r["ref"], e]["pep"][g, b] for e in ("Fz", "Pz")]) for d in data])[..., start:stop]


def batched_betas(X: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Standardised betas of many regressions. X: draw, participant, predictor; y: draw, participant."""
    X = (X - X.mean(1, keepdims=True)) / X.std(1, ddof=1, keepdims=True)
    y = (y - y.mean(1, keepdims=True)) / y.std(1, ddof=1, keepdims=True)
    return np.linalg.solve(np.einsum("dpi,dpj->dij", X, X), np.einsum("dpi,dp->di", X, y)[..., None])[..., 0]


def reliability(x: np.ndarray, y: np.ndarray, rng: np.random.Generator, draw: str = "segments",
                resample: bool = False, n_boot: int = 100, segment_bins: int = SEGMENT_BINS) -> dict:
    """Betas [percentage, draw, predictor] for the models of Fz, Pz and both.

    draw: 'segments', segments of segment_bins bins (1 s unless stated) drawn with replacement from each
    phase, or 'block', one contiguous stretch of each phase. resample: participants drawn with replacement too. Every participant and phase
    has its own draw, shared by the electrodes and bands. Predictors in the order of `predictors`.
    """
    n, _, _, phases, bins = x.shape
    out = {"Fz": [], "Pz": [], "Fz+Pz": []}
    segs = x.reshape(n, 2, 2, phases, bins // segment_bins, segment_bins).mean(-1)
    total = np.concatenate([np.zeros((n, 2, 2, phases, 1)), np.cumsum(x, -1)], -1)
    who = np.arange(n)[None, :, None]
    ph = np.arange(phases)[None, None, :]
    for pct in PERCENTAGES:
        if draw == "segments":
            m = max(1, int(round(segs.shape[-1] * pct / 100)))
            pick = rng.integers(0, segs.shape[-1], (n_boot, n, phases, m))
            v = segs[who[..., None], :, :, ph[..., None], pick].mean(3)            # draw, who, phase, el, band
        else:
            m = int(round(bins * pct / 100))
            start = rng.integers(0, bins - m + 1, (n_boot, n, phases))
            v = (total[who, :, :, ph, start + m] - total[who, :, :, ph, start]) / m
        cond = np.stack([v[:, :, [0, 2]].mean(2), v[:, :, [1, 3]].mean(2)], -1)    # draw, who, el, band, cond
        Y = np.repeat(y[None], n_boot, 0)
        if resample:
            boot = rng.integers(0, n, (n_boot, n))
            cond = cond[np.arange(n_boot)[:, None], boot]
            Y = y[boot]
        flat = cond.reshape(n_boot, n, 8)
        out["Fz"].append(batched_betas(flat[:, :, :4], Y))
        out["Pz"].append(batched_betas(flat[:, :, 4:], Y))
        out["Fz+Pz"].append(batched_betas(flat, Y))
    return {k: np.stack(v) for k, v in out.items()}


def levelled(betas: np.ndarray, rule: str, start: int, interval: str) -> bool:
    """Has one predictor levelled off? betas: percentage by draw. Rules (a) and (b), start and intervals as
    in the criterion of fig3-reliability-plateau."""
    mean = betas.mean(1)
    if interval == "betas":
        lo, hi = np.percentile(betas, [2.5, 97.5], axis=1)
    else:
        half = 1.96 * betas.std(1, ddof=1) / np.sqrt(betas.shape[1])
        lo, hi = mean - half, mean + half
    use = PERCENTAGES >= start
    eps = 1e-9
    if rule == "a":
        return bool(np.all((mean[use] >= lo[-1] - eps) & (mean[use] <= hi[-1] + eps)))
    return bool(np.all((lo[use] - eps <= mean[-1]) & (mean[-1] <= hi[use] + eps)))
