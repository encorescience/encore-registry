"""Loading and measures for EBRAINS dataset VAV5-BXU (version v1), the laboratory 2 recordings of
Bianchi et al. (2022), Biophysical Journal 121, 644-657 (doi:10.1016/j.bpj.2022.01.002).

The dataset holds 35 ABF files (ABF 1.x, exported by FETCHEX), one per cell and repeat: the
digits name the recording day and the slice, the letters a to e the five repeats of the
protocol (data descriptor, "Naming convention"). Each file has 10 sweeps of 7000 samples at
10 kHz of one channel, the membrane potential in mV. The files hold no current channel and no
stimulus protocol, so the injected current of a sweep is taken from its position in the file:
sweep k is k * 50 pA, from the Methods ("0-450 pA (50-pA increments ...) ... for 500-ms
duration", Materials and methods, Laboratory 2). The step's onset and end are found from the
data (`step_window`).

Files are streamed from the EBRAINS data proxy into memory with fsspec and parsed with pyabf;
nothing is written to disk.

Where each parameter comes from:
- DBL of a trace: the mean of the minimum voltage between spikes, over the spikes of the train
  (Methods, Modeling, last sentence; claims file, opening comment). Readings of which minima:
  "a" the N-1 minima between successive spikes, "b" those plus the minimum from the last spike
  to the end of the step (claims file, opening comment).
- Spike detection: the claims file names eFEL's default (an upward crossing of -20 mV) as a
  standard choice. On these data it fails when the voltage between spikes stays above -20 mV
  (cell 170529_2 reaches a DBL near -20 mV after the -10 mV correction), so the
  default is kept as a variant, and the main detection takes every peak in the step with a
  prominence of at least 20 mV (eFEL's `min_spike_height` default, 20 mV). This is a choice
  for a detail the paper does not give; the notebook shows that a 10 mV prominence finds the
  same spikes in every trace.
- Spike threshold: the voltage at an AP's onset, the first sample after the previous trough at
  which dV/dt stays at or above a derivative threshold for 3 samples, as eFEL's
  AP_begin_voltage does (eFEL settings DerivativeThreshold, default 10 mV/ms, and
  DerivativeWindow, default 3). The paper used the eFEL-based EBRAINS tool (Figure 2B legend);
  the claims file names 10 and 20 mV/ms as the readings. The notebook compares the first AP's
  onset with eFEL's AP_begin_voltage at both settings.
- Liquid junction potential: -10 mV for laboratory 2 (Methods, "All traces reported in all
  figures include a -10-mV liquid junction potential correction"). The deposited traces are
  uncorrected (their pre-step mean is -68.0 mV, near the Methods' uncorrected -67.4 mV, and the data
  descriptor gives -74 to -62 mV as "-84 to -72 mV when corrected"); `LJP` is added where an
  absolute level is compared with the paper's figures.
- Resting potential: the mean voltage over the 95 ms before the step onset (claims file, a
  standard choice).
- Input resistance: readings "a" (steady-state deflection in the last 100 ms of the 50 pA step
  over 50 pA) and "b" (slope of steady-state voltage against current over the steps with no
  spike), both from the claims file.
"""
from __future__ import annotations

import io
from unittest import mock

import fsspec
import numpy as np
import pyabf
import pyabf.abf
from scipy.signal import find_peaks

DATASET = "EBRAINS:VAV5-BXU"
VERSION = "v1"  # the only published version, DOI 10.25493/VAV5-BXU
KG_ID = "07554ebd-95a2-46f0-8065-d961d56ce098"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}/"
LIST_URL = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}?limit=500"

CELLS = ["170518_1", "170518_2", "170518_3", "170518_4", "170529_1", "170529_2", "170529_3"]
REPEATS = "abcde"
CURRENTS_PA = np.arange(10) * 50  # sweep k is k * 50 pA (Methods, Laboratory 2)
FS = 10_000.0  # Hz, from the file header; the Methods say 10 kHz
LJP = -10.0  # mV, Methods, Laboratory 2
PROMINENCE = 20.0  # mV, eFEL's min_spike_height default (see module docstring)

# ModelDB 266900, read from its GitHub mirror at a pinned commit (see the notebook's header).
MODELDB_COMMIT = "259055e0059ebe9d2a51c3f7d63edbcac3b35bf1"
MODELDB_RAW = f"https://raw.githubusercontent.com/ModelDBRepository/266900/{MODELDB_COMMIT}/"
MODELDB_CURRENTS_NA = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35]


def file_name(cell: str, repeat: str) -> str:
    return f"{cell}{repeat}.ABF"


def _fromfile(fb, dtype=float, count=-1, **kw):
    """np.fromfile for an in-memory buffer, which pyabf uses to read the samples."""
    dt = np.dtype(dtype)
    raw = fb.read(count * dt.itemsize if count >= 0 else -1)
    return np.frombuffer(raw, dtype=dt).copy()


def read_abf(name: str) -> pyabf.ABF:
    """Stream one ABF file into memory and parse it with pyabf, which otherwise needs a path."""
    with fsspec.open(BASE + name, "rb") as f:
        buf = f.read()
    with mock.patch.object(pyabf.abf, "open", lambda *a, **k: io.BytesIO(buf), create=True), \
            mock.patch("os.path.exists", lambda p: True), mock.patch.object(np, "fromfile", _fromfile):
        return pyabf.ABF(name)


def load_file(name: str) -> dict:
    """The sweeps of one file, as recorded (mV, no junction correction), and its header facts."""
    abf = read_abf(name)
    sweeps = []
    for s in range(abf.sweepCount):
        abf.setSweep(s, channel=0)
        sweeps.append(abf.sweepY.astype(float).copy())
    return dict(V=np.array(sweeps), fs=float(abf.sampleRate), units=list(abf.adcUnits),
                channels=abf.channelCount, version=abf.abfVersionString, creator=abf.creator,
                sweep_points=abf.sweepPointCount)


def load_all() -> dict:
    """Every cell and repeat: {(cell, repeat): load_file(...)}."""
    return {(c, r): load_file(file_name(c, r)) for c in CELLS for r in REPEATS}


def step_window(data: dict) -> tuple[int, int]:
    """Step onset and end (sample indices), from the mean over all files of sweep 1 minus sweep 0
    (50 pA, no spike): the start of its largest rise and of its largest fall over 0.5 ms. On an
    ideal synthetic step this lands 4 samples (0.4 ms) before the edge; on these files it gives
    samples 1001 and 6001, a 500 ms step from 100.1 ms."""
    d = np.mean([x["V"][1] - x["V"][0] for x in data.values()], axis=0)
    g = d[5:] - d[:-5]
    return int(np.argmax(g)) + 1, int(np.argmin(g)) + 1


def spikes(v: np.ndarray, on: int, off: int, prominence: float = PROMINENCE) -> np.ndarray:
    """Indices of the AP peaks within the step."""
    pk, _ = find_peaks(v[on:off], prominence=prominence)
    return pk + on


def minima(v: np.ndarray, pk: np.ndarray, off: int, reading: str = "a") -> np.ndarray:
    """Minimum voltage between successive peaks; reading "b" adds the minimum from the last peak to
    the step end."""
    m = [v[a:b].min() for a, b in zip(pk[:-1], pk[1:])]
    if reading == "b" and len(pk) >= 1 and pk[-1] + 1 < off:
        m.append(v[pk[-1]:off].min())
    return np.array(m)


def dbl(v: np.ndarray, pk: np.ndarray, off: int, reading: str = "a") -> float:
    """DBL of a trace (Methods, Modeling): NaN when the trace has no minimum under the reading."""
    m = minima(v, pk, off, reading)
    return float(m.mean()) if len(m) else np.nan


def ap_onsets(v: np.ndarray, pk: np.ndarray, on: int, dthr: float = 10.0, window: int = 3,
              fs: float = FS) -> np.ndarray:
    """Voltage at each AP's onset, as eFEL's AP_begin_voltage: searching from the trough before the
    AP (1 ms after the step onset for the first), the first sample at which dV/dt (mV/ms) crosses
    dthr from below and stays at or above it for `window` samples. The 1 ms and the crossing from
    below skip the fast rise at the step onset, which eFEL's value for the first AP also skips (a
    choice that cannot change a result; the notebook compares the first AP's value with eFEL's).
    NaN where none is found."""
    dvdt = np.diff(v) * fs / 1000.0
    out = []
    for i, p in enumerate(pk):
        start = on + int(0.001 * fs) if i == 0 else pk[i - 1] + int(np.argmin(v[pk[i - 1]:p]))
        idx = np.arange(start + 1, p - window + 1)
        ok = dvdt[idx - 1] < dthr
        for k in range(window):
            ok &= dvdt[idx + k] >= dthr
        idx = idx[ok]
        out.append(v[idx[0]] if len(idx) else np.nan)
    return np.array(out)


def efel_first_ap(v: np.ndarray, on: int, off: int, fs: float = FS) -> dict:
    """eFEL's peak_voltage, AP_begin_voltage and AP_amplitude of the first AP, default settings."""
    import efel
    efel.reset()
    t = np.arange(len(v)) * 1000.0 / fs
    tr = {"T": t, "V": v, "stim_start": [t[on]], "stim_end": [t[off]]}
    f = efel.get_feature_values([tr], ["peak_voltage", "AP_begin_voltage", "AP_amplitude"],
                                raise_warnings=False)[0]
    return {k: (float(f[k][0]) if f[k] is not None and len(f[k]) else np.nan) for k in f}


def efel_trace(v: np.ndarray, on: int, off: int, features: list[str], fs: float = FS,
               **settings) -> dict:
    """eFEL features of one trace, with any settings given (eFEL defaults otherwise)."""
    import efel
    efel.reset()
    for k, val in settings.items():
        efel.set_setting(k, val)
    t = np.arange(len(v)) * 1000.0 / fs
    tr = {"T": t, "V": v, "stim_start": [t[on]], "stim_end": [t[off]]}
    return efel.get_feature_values([tr], features, raise_warnings=False)[0]


def resting(v: np.ndarray, on: int, fs: float = FS) -> float:
    """Mean voltage over the 95 ms before the step onset."""
    return float(v[max(on - int(0.095 * fs), 0):on - int(0.005 * fs)].mean())


def steady_state(v: np.ndarray, off: int, fs: float = FS) -> float:
    """Mean voltage over the last 100 ms of the step."""
    return float(v[off - int(0.1 * fs):off].mean())


def load_modeldb_trace(amp_na: float) -> tuple[np.ndarray, np.ndarray]:
    """One experimental trace of laboratory 1 cell 203030003_R from ModelDB 266900 (files named
    20303003_R_HM_<nA>.txt): time in s and voltage in mV, as deposited."""
    with fsspec.open(MODELDB_RAW + f"20303003_R_HM_{amp_na:g}.txt", "rt") as f:
        a = np.loadtxt(f)
    return a[:, 0], a[:, 1]
