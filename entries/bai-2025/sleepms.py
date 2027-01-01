"""Loading, cleaning and microstate measures for OpenNeuro ds004902 (resting EEG, sleep deprivation).

Bai et al. (2025), Brain Sciences 15(4):423, doi:10.3390/brainsci15040423. "SC" (sleep control) is
session 1 of the dataset and "SD" (sleep deprivation) session 2 (dataset README).

Files are read into memory from the pinned snapshot's own URLs; nothing is written to disk.

Where the parameters come from. P0 to P7 are the shared points at the top of claims/bai-2025.yaml.

- Band-pass 2 to 20 Hz, ICA, removal of ocular and muscle components, average reference: Methods 2.4
  (P3). Filters are EEGLAB's default design (pop_eegfiltnew: zero-phase Hamming-windowed FIR, its
  transition-band rule), a standard choice named in P3.
- The manual steps of Methods 2.4 cannot be repeated from the text. ASSUMPTIONS, automatic rules in
  place of them: bad electrodes by amplitude, high-frequency noise and correlation with the other
  electrodes (`bad_channels`, after the PREP pipeline's criteria); noisy data by 1 s windows
  (`noisy_windows`); components by the ICLabel classifier that EEGLAB 2021 carries
  (`ICLABEL_THRESHOLD`). Interpolation of bad electrodes is by spherical splines (EEGLAB's default).
- ICA: extended infomax solved by Picard from an identity start, so no random numbers are drawn. The
  paper does not name an algorithm; extended infomax is EEGLAB's default, and the one recording the
  dataset holds with an author's ICA in its history (sub-06, session 1) used it.
- The clustering of a recording has several local optima, and the group maps built from it can turn on
  the last digits of a number. BLAS and numpy choose their code by the processor, so two machines gave
  different group maps from the same code and seed. The lines below the imports make every machine use
  the same code (AVX2), with one thread. Import this module before numpy.
- Clustering, combination of maps, backfitting and parameters follow MICROSTATELAB
  (github.com/ThomasKoenigBern/microstates at commit af25c6e), as P4 to P6 say: eeg_kMeans.m,
  PermutedMeanMaps.m, AssignMStates.m, QuantifyMSDynamics.m.
- Welch spectra: 8192-point FFT, and theta as FFT bins 67 to 132 (3.97 to 8.00 Hz) of the power in
  dB, from the script the dataset carries for its own spectra (code/FIGURE4and5.m). The window (4 s
  Hamming, half overlapping) is given nowhere and is a standard choice.
- The electrode order of each recording: see `orders`.
"""

from __future__ import annotations

import io
import itertools
import json
import os
import time
import urllib.request
import warnings
from concurrent.futures import ProcessPoolExecutor
from functools import partial

os.environ.setdefault("OPENBLAS_CORETYPE", "Haswell")
# OpenBLAS 0.3.34 (in numpy 2.5.2 and later) can crash with the Haswell kernels on AMD Zen 4 and 5 processors, unless
# it is given an L2 size other than 1024 KB (OpenMathLib/OpenBLAS#6021). No effect on other processors.
os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("NPY_DISABLE_CPU_FEATURES", "X86_V4 AVX512_ICL AVX512_SPR")

import numpy as np
import pandas as pd
import scipy.io
import scipy.linalg
from scipy import signal, stats
from scipy.optimize import linear_sum_assignment

DATASET, TAG = "ds004902", "1.0.8"          # openneuro:ds004902/1.0.8
TOOLBOX = "https://raw.githubusercontent.com/ThomasKoenigBern/microstates/af25c6e/"
FS = 500
CLASSES = "ABCD"
CONDITIONS = ("SC", "SD")                   # ses-1, ses-2
ICLABEL_THRESHOLD = 0.9                     # EEGLAB's default for flagging (pop_icflag), muscle and eye
WINDOW = FS                                 # 1 s windows for noisy data
NOISY = {"strict": 1.1}                     # robust z above which a window is noisy after the ICA; 3 for the
                                            # other readings. ASSUMPTIONS; 1.1 is tuned to the paper's kept length
NFFT = 8192


# ---------------------------------------------------------------- reading

def fetch(url: str, tries: int = 5) -> bytes:
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if attempt == tries - 1:
                raise
            time.sleep(2 ** attempt)


def snapshot_files(tag: str = TAG) -> dict[str, dict]:
    """Every file of a snapshot: name -> size, checksum id and pinned URL."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, tag))
    request = urllib.request.Request("https://openneuro.org/crn/graphql",
                                     json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=120) as r:
        files = json.load(r)["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files}


def read_tsv(files: dict, name: str) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(fetch(files[name]["urls"][0])), sep="\t")


def stem(subject: str, condition: str, task: str = "eyesopen") -> str:
    s = f"ses-{1 + CONDITIONS.index(condition)}"
    return f"{subject}/{s}/eeg/{subject}_{s}_task-{task}"


def electrode_table(files: dict) -> pd.DataFrame:
    """Electrode positions (x to the front, y to the left, mm). All 142 tables are the same file."""
    t = read_tsv(files, "sub-01/ses-1/eeg/sub-01_ses-1_electrodes.tsv").set_index("name")
    return t[["x", "y", "z"]].astype(float)


# ---------------------------------------------------------------- electrode order

def unit(p):
    return p / np.linalg.norm(p, axis=1, keepdims=True)


def orders(table: list[str]) -> dict[str, list[str]]:
    """The electrode orders tried for a recording's rows, given the order of channels.tsv.

    `table` is the order of every channels.tsv. `cap` is the other order found in the .set files.
    The rest are what a wrong assumption about the recorder's order makes of the labels:
    "end4": recorded in the cap order with Fpz, CPz, POz, Oz last, but relabelled as if in the cap order;
    "twice": already in the table's order, but reordered from the cap order once more;
    "blocks": the cap's two connector blocks exchanged, then relabelled as if in the cap order.
    """
    cap = ("Fp1 Fp2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 Fz Cz Pz Oz FC1 FC2 CP1 CP2 FC5 FC6 CP5 "
           "CP6 TP9 TP10 POz F1 F2 C1 C2 P1 P2 AF3 AF4 FC3 FC4 CP3 CP4 PO3 PO4 F5 F6 C5 C6 P5 P6 AF7 "
           "AF8 FT7 FT8 TP7 TP8 PO7 PO8 Fpz CPz").split()
    end4 = [c for c in cap if c not in ("POz", "Oz")] + ["POz", "Oz"]
    first, second = cap[:cap.index("Pz") + 1], cap[cap.index("FC1"):cap.index("TP10") + 1]
    third = cap[cap.index("F1"):cap.index("PO8") + 1]
    blocks = third + ["POz", "Oz", "CPz"] + first + ["Fpz"] + second
    relabel = lambda recorded: [recorded[cap.index(c)] for c in table]
    return {"table": list(table), "cap": cap, "end4": relabel(end4), "twice": relabel(table),
            "blocks": relabel(blocks)}


def layout_fit(data: np.ndarray, names: list[str], positions: pd.DataFrame) -> float:
    """Correlation, over electrode pairs, of the signals' correlation with the cosine of the angle
    between the electrodes. Near 0 when the names do not belong to the rows. Electrodes with an
    amplitude over 4 times or under 0.1 times the median are left out."""
    sd = data.std(1)
    ok = (sd < 4 * np.median(sd)) & (sd > 0.1 * np.median(sd))
    c = np.corrcoef(data[ok])
    p = unit(positions.loc[[n for n, k in zip(names, ok) if k]].to_numpy())
    i = np.triu_indices(len(p), 1)
    return float(np.corrcoef((p @ p.T)[i], c[i])[0, 1])


# ---------------------------------------------------------------- filters, splines

def eeglab_fir(low: float, high: float, fs: float) -> np.ndarray:
    """Band-pass of EEGLAB's pop_eegfiltnew: transition width from its default rule, -6 dB cutoffs
    half a transition outside the pass band, Hamming window, order 3.3 / (width / fs)."""
    width = min(max(low * 0.25, 2), low)
    order = int(np.ceil(3.3 / (width / fs) / 2) * 2)
    return signal.firwin(order + 1, [low - width / 2, high + width / 2], pass_zero=False,
                         window="hamming", fs=fs)


def zero_phase(x: np.ndarray, taps: np.ndarray) -> np.ndarray:
    pad = len(taps) // 2
    padded = np.pad(x, ((0, 0), (pad, pad)), mode="reflect")
    return signal.oaconvolve(padded, taps[None].astype(x.dtype), mode="valid", axes=1)


def spline_matrix(source: np.ndarray, target: np.ndarray, stiffness: int = 4, terms: int = 50) -> np.ndarray:
    """Spherical spline interpolation (Perrin et al. 1989) from unit vectors `source` to `target`."""
    n = np.arange(1, terms + 1)
    factors = np.r_[0, (2 * n + 1) / (n ** stiffness * (n + 1) ** stiffness * 4 * np.pi)]
    g = lambda a, b: np.polynomial.legendre.legval(np.clip(a @ b.T, -1, 1), factors)
    k = len(source)
    c = np.zeros((k + 1, k + 1))
    c[:k, :k] = g(source, source) + 1e-5 * np.eye(k)
    c[:k, k] = c[k, :k] = 1
    return (np.c_[g(target, source), np.ones(len(target))] @ np.linalg.pinv(c))[:, :k]


# ---------------------------------------------------------------- automatic stand-ins for manual steps

def robust_z(v):
    m = np.median(v)
    return (v - m) / (1.4826 * np.median(np.abs(v - m)) + 1e-12)


def bad_channels(band: np.ndarray, wide: np.ndarray, wide_fs: int) -> np.ndarray:
    """Electrodes to interpolate: amplitude, noise and correlation criteria of the PREP pipeline.

    Median-referenced data in 1 s windows. Bad when the robust z of the log median amplitude in the
    analysis band is beyond 5, or that of the ratio of 30 to 45 Hz to band amplitude is above 5, or
    when in more than a quarter of the windows no other electrode correlates above 0.6 with it.
    """
    b = band - np.median(band, 0)
    n = b.shape[1] // WINDOW
    w = b[:, :n * WINDOW].reshape(len(b), n, WINDOW)
    amplitude = np.median(w.std(2), 1)
    sos = signal.butter(4, [30, 45], "band", fs=wide_fs, output="sos")
    h = signal.sosfiltfilt(sos, wide - np.median(wide, 0), axis=1)
    noise = 1.4826 * np.median(np.abs(h), 1) / (amplitude + 1e-9)
    low = np.zeros(len(b))
    for k in range(n):
        c = np.abs(np.corrcoef(w[:, k] + 1e-9 * np.arange(WINDOW)))
        np.fill_diagonal(c, 0)
        low += np.nan_to_num(c).max(1) < 0.6
    return ((np.abs(robust_z(np.log(amplitude + 1e-9))) > 5) | (robust_z(np.log(noise)) > 5)
            | (low / n > 0.25))


def window_z(x: np.ndarray) -> np.ndarray:
    """Per 1 s window, the larger of two robust z (of the log), that of the largest absolute value over
    electrodes and that of the median amplitude over electrodes. A window above a limit is noisy."""
    n = x.shape[1] // WINDOW
    w = x[:, :n * WINDOW].reshape(len(x), n, WINDOW)
    peak = np.log(np.abs(w).max(2).max(0) + 1e-9)
    level = np.log(np.median(w.std(2), 0) + 1e-9)
    return np.maximum(robust_z(peak), robust_z(level))


class _Tanh:
    """Picard's tanh density with the functions of each value in single precision (twice as fast; the
    sums over samples stay in double precision)."""

    def log_lik(self, y):
        a = np.abs(y.astype(np.float32))
        return (a + np.log(1 + np.exp(-2 * a))).astype(float)

    def score_and_der(self, y):
        s = np.tanh(y.astype(np.float32)).astype(float)
        return s, 1 - s * s


def unmix(x: np.ndarray) -> tuple[np.ndarray, np.ndarray, bool]:
    """Extended infomax (Picard, identity start). Returns unmixing, mixing, converged."""
    from picard._core_picard import core_picard
    x = x - x.mean(1, keepdims=True)
    u, s, _ = np.linalg.svd(x @ x.T / x.shape[1])
    keep = s > s[0] * 1e-9
    white = (u[:, keep] / np.sqrt(s[keep])).T
    _, w, done = core_picard(white @ x, density=_Tanh(), extended=True, max_iter=300, tol=1e-4)
    weights = w @ white
    return weights, np.linalg.pinv(weights), bool(done["converged"])


def component_images(raw, maps: np.ndarray, names: list[str]) -> np.ndarray:
    """ICLabel's 32 x 32 image of each component map: mne_icalabel's _eeg_topoplot (biharmonic spline,
    as EEGLAB's topoplotFast), solved for all components at once."""
    from mne_icalabel.iclabel import features as f
    rd, th = f._mne_to_eeglab_locs(raw, names)
    x, y = f.pol2cart(np.pi / 180 * th, rd)
    squeeze = 0.5 / max(min(1, np.max(rd) * 1.02), 0.5)
    at = np.ravel(x * squeeze).astype(float) + 1j * np.ravel(y * squeeze).astype(float)
    green = lambda d: np.where(np.isclose(d, 0), 0, d ** 2 * (np.log(np.maximum(d, 1e-300)) - 1))
    weights = np.linalg.lstsq(green(np.abs(at[:, None] - at)), maps, rcond=None)[0]
    gx, gy = (np.linspace(min(-0.5, v.min()), max(0.5, v.max()), 32) for v in (at.real, at.imag))
    grid = gx[None, :] + 1j * gy[:, None]
    z = (green(np.abs(grid.reshape(-1, 1) - at)) @ weights).reshape(32, 32, -1).transpose(1, 0, 2)
    z[~(np.abs(grid) <= 0.5)] = 0
    return (z / np.abs(z).max((0, 1)))[:, :, None].astype(np.float32)


def iclabel(wide: np.ndarray, fs: float, weights: np.ndarray, mixing: np.ndarray, names: list[str],
            positions: pd.DataFrame) -> np.ndarray:
    """ICLabel probabilities (brain, muscle, eye, heart, line, channel, other) per component, from the
    activations on 1 to 100 Hz data and the average-referenced component maps."""
    import mne
    from mne_icalabel.iclabel import features as f
    from mne_icalabel.iclabel.network import run_iclabel
    mne.set_log_level("ERROR")
    p = positions.loc[names].to_numpy() / 1000
    montage = mne.channels.make_dig_montage({n: [-y, x, z] for n, (x, y, z) in zip(names, p)}, coord_frame="head")
    info = mne.create_info(names, fs, "eeg")
    activations = weights @ wide
    raw = mne.io.RawArray(np.zeros_like(wide), info).set_montage(montage)
    stub = type("ICA", (), {"n_components_": len(weights)})()
    topo = component_images(raw, mixing - mixing.mean(0), names)
    psd = f._eeg_rpsd(raw, stub, activations)
    auto = f._eeg_autocorr_welch(raw, stub, activations)
    return run_iclabel(topo * 0.99, psd * 0.99, auto * 0.99, backend="onnx")


# ---------------------------------------------------------------- one recording

READINGS = ("filter_first", "ica_first", "likely", "strict")


def gfp_peaks(gfp: np.ndarray) -> np.ndarray:
    return np.flatnonzero((gfp[:-2] < gfp[1:-1]) & (gfp[1:-1] > gfp[2:])) + 1


def load_raw(files: dict, subject: str, condition: str) -> dict:
    """One eyes-open recording at 500 Hz (rows as stored), with what its .set header says."""
    k = stem(subject, condition)
    m = scipy.io.loadmat(io.BytesIO(fetch(files[k + "_eeg.set"]["urls"][0])), squeeze_me=True, struct_as_record=False)
    get = (lambda n: getattr(m["EEG"], n)) if "EEG" in m else (lambda n: m[n])
    names = [str(c.labels) for c in get("chanlocs")]
    blob = fetch(files[k + "_eeg.fdt"]["urls"][0])
    n = len(blob) // 4 // len(names)
    x = np.frombuffer(blob, "<f4", count=n * len(names)).reshape(n, len(names)).T
    rate = int(get("srate"))
    out = dict(names=names, rate=rate, header_samples=int(get("pnts")), samples=n,
               partial_values=len(blob) // 4 - n * len(names), events=int(np.size(get("event"))),
               offset=float(np.median(np.abs(x.mean(1)))), sd=float(np.median(x.std(1))))
    x = x - x.mean(1, keepdims=True)
    out["data"] = (signal.decimate(x, rate // FS, ftype="fir", axis=1) if rate != FS else x).astype(np.float32)
    return out


def segments(good: np.ndarray, length: int) -> list[tuple[int, int]]:
    """Runs of kept 1 s windows, as sample ranges."""
    edge = np.flatnonzero(np.diff(np.r_[0, good.astype(int), 0]))
    return [(a * WINDOW, min(b * WINDOW, length)) for a, b in zip(edge[::2], edge[1::2])]


def process(files: dict, subject: str, condition: str, positions: pd.DataFrame, order: str = "resolved",
            readings=READINGS, spectra: bool = True) -> dict:
    """Clean one recording and keep what the claims need: the maps at the GFP peaks and the spectra.

    order: "resolved" names the rows by the best fitting of `orders`, and keeps the .set file's names
    unless they fit below 0.2 and another order fits above 0.5; "stored" always keeps the .set names.
    readings (P3): "filter_first" fits the ICA to the 2 to 20 Hz data, "ica_first" to 1 to 100 Hz data
    before the band-pass, "likely" is filter_first with every component removed whose most probable
    ICLabel class is eye or muscle, whatever its probability, and "strict" is filter_first with a lower
    limit for noisy windows, to keep about as much data as the paper. Each gives results without FCz (61 electrodes) and with FCz put back (62).
    """
    raw = load_raw(files, subject, condition)
    table = list(positions.index)
    x = raw.pop("data")
    band = zero_phase(x, eeglab_fir(2, 20, FS))
    centred = band - np.median(band, 0)
    stored = raw.pop("names")
    fits = {k: layout_fit(centred, v, positions) for k, v in orders(table).items()}
    raw["stored_order"] = "table" if stored == table else "cap"
    best = max(fits, key=fits.get)
    changed = order == "resolved" and fits[raw["stored_order"]] < 0.2 and fits[best] > 0.5
    raw["used_order"] = best if changed else raw["stored_order"]
    raw.update({"fit_" + k: v for k, v in fits.items()})
    raw["gfp_signature"] = band.std(0)[::25].astype(np.float32)     # does not depend on the names
    names = orders(table)[raw["used_order"]]
    index = [names.index(c) for c in table]
    x, band = x[index], band[index]

    down = signal.decimate(x, 2, ftype="fir", axis=1)
    wide = zero_phase(down, eeglab_fir(1, 100, FS // 2)).astype(np.float32)
    bad = bad_channels(band, wide, FS // 2)
    if raw["used_order"] == "blocks":
        bad[table.index("CPz")] = True      # the row that must be CPz does not follow its neighbours
    good = ~bad
    kept = [c for c, g in zip(table, good) if g]
    n = band.shape[1] // WINDOW
    gross = window_z(band[good] - np.median(band[good], 0)) > 6
    p = unit(positions.to_numpy())
    fill = np.eye(len(table))
    out = dict(subject=subject, condition=condition, info=raw, bad=[c for c, b in zip(table, bad) if b],
               seconds=n, gross=int(gross.sum()), readings={})
    psd_band = zero_phase(x, eeglab_fir(0.2, 45, FS)).astype(np.float32) if spectra else None
    use500 = np.repeat(~gross, WINDOW)
    fits_done = {}
    for reading in readings:
        source = "ica_first" if reading == "ica_first" else "filter_first"
        if source not in fits_done:
            fit = band[good][:, :n * WINDOW][:, use500][:, ::5] if source == "filter_first" else \
                wide[good][:, :n * WINDOW // 2][:, use500[::2]][:, ::2]
            weights, mixing, converged = unmix(fit.astype(np.float64))
            fits_done[source] = (weights, mixing, converged,
                                 iclabel(wide[good], FS / 2, weights, mixing, kept, positions))
        weights, mixing, converged, prob = fits_done[source]
        if reading == "likely":
            drop = np.isin(prob.argmax(1), (1, 2))
        else:
            drop = (prob[:, 1] >= ICLABEL_THRESHOLD) | (prob[:, 2] >= ICLABEL_THRESHOLD)
        clean = np.eye(len(kept)) - mixing[:, drop] @ weights[drop]
        # back to all 61 electrodes, the bad ones by spherical splines (reference FCz throughout)
        full = np.zeros((len(table), len(kept)))
        full[good] = clean
        if bad.any():
            full[bad] = spline_matrix(p[good], p[bad]) @ clean
        y = (full @ band[good]).astype(np.float32)
        res = dict(components=len(weights), converged=converged, removed=int(drop.sum()),
                   removed_list=[f"{i}{'me'[int(prob[i, 2] > prob[i, 1])]}" for i in np.flatnonzero(drop)], eye=int((prob[:, 2] >= ICLABEL_THRESHOLD).sum()),
                   muscle=int((prob[:, 1] >= ICLABEL_THRESHOLD).sum()),
                   eye_or_muscle_likely=int(np.isin(prob.argmax(1), (1, 2)).sum()))
        for label, z in (("61", y), ("62", np.vstack([y, np.zeros((1, y.shape[1]), np.float32)]))):
            if reading == "strict" and label == "62":
                continue
            z = z - z.mean(0)
            noisy = gross | (window_z(z) > NOISY.get(reading, 3))
            maps, at, seg, gfps = [], [], [], []
            spans = segments(~noisy, z.shape[1])
            for s, (a, b) in enumerate(spans):
                g = z[:, a:b].std(0)
                k = gfp_peaks(g)
                maps.append(z[:, a + k].T), at.append(k), seg.append(np.full(len(k), s)), gfps.append(g[k])
            res[label] = dict(maps=np.concatenate(maps).astype(np.float32), at=np.concatenate(at),
                              seg=np.concatenate(seg), lengths=[b - a for a, b in spans],
                              retained=float((~noisy).sum()), peak_uv=float(np.median(np.concatenate(gfps))))
            if spectra and label == "61" and reading != "strict":
                q = (full @ psd_band[good]).astype(np.float32)
                q -= q.mean(0)
                win = signal.get_window("hamming", 4 * FS)
                total, count = 0, 0
                for a, b in spans:
                    for start in range(a, b - 4 * FS + 1, 2 * FS):
                        piece = q[:, start:start + 4 * FS]
                        total = total + np.abs(np.fft.rfft((piece - piece.mean(1, keepdims=True)) * win, NFFT)) ** 2
                        count += 1
                density = 2 * total / max(count, 1) / (FS * (win ** 2).sum())
                res["db"] = 10 * np.log10(density[:, :740] + 1e-12).astype(np.float32)   # up to 45 Hz
                res["psd_windows"] = count
        out["readings"][reading] = res
    return out


# ---------------------------------------------------------------- microstates (MICROSTATELAB)

def normed(m):
    return m / np.maximum(np.linalg.norm(m, axis=-1, keepdims=True), 1e-12)


def first_axis(cov: np.ndarray) -> np.ndarray:
    return scipy.linalg.eigh(cov, subset_by_index=[len(cov) - 1] * 2)[1][:, 0]


def first_axes(cov: np.ndarray, start: np.ndarray) -> np.ndarray:
    """First principal axis of each matrix, by power iteration from `start` (faster than
    `first_axis` inside the clustering, where the start is the axis of the previous step)."""
    v = start.astype(float)[:, :, None]
    for _ in range(60):
        previous = v
        for _ in range(5):
            v = cov @ v
        v = v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-300)
        if np.abs(v - previous).max() < 1e-6:
            break
    return v[:, :, 0]


def kmeans(maps: np.ndarray, k: int, rng: np.random.Generator, restarts: int = 20):
    """eeg_kMeans.m with the toolbox's defaults: normalized maps, polarity ignored, random starting
    maps, each class the first principal axis of its members, best of `restarts` by the summed fit.
    Returns the maps, the explained variance of each class and the mean fit (the score) per peak."""
    maps = maps - maps.mean(1, keepdims=True)
    x = normed(maps).astype(np.float32)
    best = (-1, None)
    for _ in range(restarts):
        model = normed(x[rng.integers(len(x), size=k)])
        label = np.abs(x @ model.T).argmax(1)
        cov = np.array([(lambda m: m.T @ m)(x[label == i]) for i in range(k)], np.float64)
        for _ in range(1000):
            model = np.array([m if c.any() else x[rng.integers(len(x))] for m, c in zip(first_axes(cov, model), cov)],
                             np.float32)
            previous, label = label, np.abs(x @ model.T).argmax(1)
            moved = np.flatnonzero(label != previous)
            if not len(moved):
                break
            for i in range(k):                      # only the maps that changed class
                come, go = x[moved[label[moved] == i]], x[moved[previous[moved] == i]]
                cov[i] += come.T @ come - go.T @ go
        fit = np.abs(maps @ model.T)
        score = fit.max(1).sum()
        if score > best[0]:
            best = (score, model, fit)
    score, model, fit = best
    label = fit.argmax(1)
    explained = np.array([(fit[label == i, i] ** 2).sum() for i in range(k)]) / (maps ** 2).sum()
    return model.astype(float), explained, float(score / len(maps))


def mean_maps(sets: np.ndarray, rng: np.random.Generator, restarts: int = 200) -> dict:
    """PermutedMeanMaps.m: mean maps over sets (sets x classes x electrodes), permuting each set's
    classes for the best mean absolute correlation with the mean, from random starts. The toolbox
    updates the mean after each set and stops 20 starts after the last improvement; here all sets are
    assigned, then the mean is updated, and 200 starts are made.

    Returns the maps with the best score (that mean correlation), the score, the numbers of starts
    that reached it and that ended within 0.001 of it, and "rival", the best score of an end that is another solution: one with a map that
    correlates below 0.9 with its counterpart, in the best pairing with the best solution."""
    sets = normed(sets - sets.mean(2, keepdims=True))
    n, k, _ = sets.shape
    ends = []
    for _ in range(restarts):
        mean = np.array([sets[rng.integers(n), rng.integers(k)] for _ in range(k)])
        previous = None
        for _ in range(100):
            fit = np.abs(np.einsum("ske,me->smk", sets, mean))          # set, mean class, own class
            order = np.array([linear_sum_assignment(-f)[1] for f in fit])
            if previous is not None and (order == previous).all():
                break
            previous = order
            chosen = np.take_along_axis(sets, order[:, :, None], 1)
            mean = normed(np.array([first_axis(chosen[:, i].T @ chosen[:, i]) for i in range(k)]))
        score = np.take_along_axis(fit, order[:, :, None], 2).mean()
        ends.append((float(score), mean))
    ends.sort(key=lambda e: -e[0])
    score, maps = ends[0]

    def other(m):
        c = np.abs(maps @ m.T)
        return c[linear_sum_assignment(-c)].min() < 0.9
    rival = next((e for e in ends if other(e[1])), (np.nan, None))
    return dict(maps=maps, score=score, reached=sum(score - e[0] < 1e-6 for e in ends),
                near=sum(score - e[0] < 1e-3 for e in ends), rival=rival[0], rival_maps=rival[1])


def match(maps: np.ndarray, template: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """The order of `maps` that fits `template` best (ArrangeMapsBasedOnMean.m), and |correlation|
    of every template class (rows) with every map (columns)."""
    a, b = normed(maps - maps.mean(1, keepdims=True)), normed(template - template.mean(1, keepdims=True))
    c = np.abs(b @ a.T)
    return linear_sum_assignment(-c)[1], c


def koenig2002() -> tuple[np.ndarray, list[str], np.ndarray]:
    """The toolbox's published template with four classes: maps (A to D), electrodes, unit positions."""
    m = scipy.io.loadmat(io.BytesIO(fetch(TOOLBOX + "Templates/Koenig2002.set")), squeeze_me=True, struct_as_record=False)
    e = m["EEG"] if "EEG" in m else type("EEG", (), m)
    four = next(s for s in np.atleast_1d(e.msinfo.MSMaps) if np.shape(s.Maps)[0:1] == (4,))
    assert list(four.Labels) == list(CLASSES)
    return (np.asarray(four.Maps, float), [str(c.labels) for c in e.chanlocs],
            unit(np.array([[c.X, c.Y, c.Z] for c in e.chanlocs], float)))


def backfit(rec: dict, maps: np.ndarray) -> dict:
    """AssignMStates.m and QuantifyMSDynamics.m, with the defaults: classes at the GFP peaks, the
    nearer peak's class between peaks (linear interpolation), no smoothing, the states cut by the ends
    of a run of kept data left out. As in the toolbox a duration runs from the first to the last
    sample of a state, and occurrence is per second of the summed durations."""
    k = len(maps)
    m = normed(maps - maps.mean(1, keepdims=True))
    fit = np.abs(rec["maps"] @ m.T)
    label = fit.argmax(1)
    top = fit.max(1) ** 2
    power = (rec["maps"].astype(float) ** 2).sum()
    explained = np.array([top[label == i].sum() for i in range(k)]) / power
    duration, hits, points = np.zeros(k), np.zeros(k), np.zeros(k)
    at, seg = rec["at"], rec["seg"]
    change = np.flatnonzero(np.diff(seg)) + 1
    for a, b in zip(np.r_[0, change], np.r_[change, len(seg)]):
        lab, t = label[a:b], at[a:b]
        c = np.flatnonzero(np.diff(lab)) + 1                 # peaks that begin a new class
        if len(c) < 2:
            continue
        i, mid = lab[c - 1] < lab[c], (t[c - 1] + t[c]) / 2
        # at an exact midpoint both classes have weight 0.5 and max() takes the lower class number
        start = np.where((mid % 1 == 0) & i, mid + 1, np.ceil(mid)).astype(int)
        length = np.diff(start)
        cls = lab[c[:-1]]
        np.add.at(duration, cls, (length - 1) / FS)
        np.add.at(hits, cls, 1)
        np.add.at(points, cls, length)
    with np.errstate(invalid="ignore", divide="ignore"):
        return dict(duration=1000 * duration / hits, occurrence=hits / duration.sum(),
                    coverage=100 * points / points.sum(), explained=explained)


# ---------------------------------------------------------------- all recordings

WORKERS = 4


def _limit():
    import threadpoolctl
    _limit.keep = threadpoolctl.threadpool_limits(1)


def _process(job, files, positions):
    subject, condition, order, readings, spectra = job
    return process(files, subject, condition, positions, order, readings, spectra)


def clean_all(files, positions, subjects) -> tuple[list[dict], list[dict]]:
    """Every eyes-open recording cleaned (subject by subject, SC then SD), and the recordings whose
    electrode order was corrected cleaned once more with the names stored in the files."""
    jobs = [(a, c, "resolved", READINGS, True) for a in subjects for c in CONDITIONS]
    with ProcessPoolExecutor(WORKERS, initializer=_limit) as pool:
        work = partial(_process, files=files, positions=positions)
        resolved = list(pool.map(work, jobs))
        again = [(o["subject"], o["condition"], "stored", READINGS, False) for o in resolved
                 if o["info"]["used_order"] != o["info"]["stored_order"]]
        redone = {(o["subject"], o["condition"]): o for o in pool.map(work, again)}
    stored = [redone.get((o["subject"], o["condition"]), o) for o in resolved]
    return resolved, stored


def _cluster(job):
    maps, k, seed = job
    return kmeans(maps, k, np.random.default_rng(seed))


def cluster_all(records, reading, montage, seed, ks=(4,), known=None) -> dict[int, list]:
    """Clustering of each recording by itself; its generator is seeded by (seed, recording, classes).
    `known` is (records, result) of an earlier call with the same settings: a recording that is the same
    object in both would give the same result, which is taken from there."""
    same = [known is not None and o is q for o, q in zip(records, known[0] if known else records)]
    todo = [(k, i) for k in ks for i in range(len(records)) if not same[i]]
    jobs = ((records[i]["readings"][reading][montage]["maps"], k, [seed, i, k]) for k, i in todo)
    with ProcessPoolExecutor(WORKERS, initializer=_limit) as pool:
        done = dict(zip(todo, pool.map(_cluster, jobs, chunksize=4)))
    return {k: [known[1][k][i] if same[i] else done[k, i] for i in range(len(records))] for k in ks}


def group_maps(clusters: list, seed: int, template: np.ndarray | None = None) -> dict:
    """Mean maps of SC and SD and the grand mean of the two (pop_CombMSMaps). With a template (four
    classes) all are put in its order, A to D; otherwise the condition means follow the grand mean.
    "fits" holds what `mean_maps` says of each solution."""
    each = np.array([c[0] for c in clusters])
    rng = np.random.default_rng([seed, 10_000])
    fits = {c: mean_maps(each[j::2], rng) for j, c in enumerate(CONDITIONS)}
    fits["grand"] = mean_maps(np.array([fits[c]["maps"] for c in CONDITIONS]), rng)
    grand, *means = (fits[c]["maps"] for c in ("grand", *CONDITIONS))
    if template is not None:
        grand = grand[match(grand, template)[0]]
        means = [m[match(m, template)[0]] for m in means]
    else:
        means = [m[match(m, grand)[0]] for m in means]
    return dict(each=each, SC=means[0], SD=means[1], grand=grand, fits=fits)


def _group(job):
    clusters, seed, template = job
    return group_maps(clusters, seed, template)


def seeded_groups(records, reading, montage, seeds, template) -> list[dict]:
    """The group maps of four classes under each of several seeds: the same as `cluster_all` and
    `group_maps` one seed at a time, with the work of all seeds shared between the processes."""
    n = len(records)
    jobs = ((r["readings"][reading][montage]["maps"], 4, [s, i, 4]) for s in seeds for i, r in enumerate(records))
    with ProcessPoolExecutor(WORKERS, initializer=_limit) as pool:
        clusters = list(pool.map(_cluster, jobs, chunksize=4))
        return list(pool.map(_group, [(clusters[n * j:n * j + n], s, template) for j, s in enumerate(seeds)]))


def parameters(records, reading, montage, group: dict, maps: str, template=None) -> dict[str, np.ndarray]:
    """Microstate parameters, participants x (SC, SD) x classes, under a reading of P5: maps is
    "grand", "condition", "own" (each recording's, in the grand mean's order) or "template"."""
    rows = []
    for i, o in enumerate(records):
        if maps == "own":
            m = group["each"][i][match(group["each"][i], group["grand"])[0]]
        else:
            m = {"grand": group["grand"], "condition": group[CONDITIONS[i % 2]], "template": template}[maps]
        rows.append(backfit(o["readings"][reading][montage], m))
    return {k: np.array([r[k] for r in rows]).reshape(len(records) // 2, 2, -1) for k in rows[0]}


def paired(sc, sd) -> dict:
    """Paired-sample t-test, two-sided, sign SC minus SD as the paper prints it (P1)."""
    ok = ~(np.isnan(sc) | np.isnan(sd))
    r = stats.ttest_rel(sc[ok], sd[ok])
    return dict(n=int(ok.sum()), SC=float(sc[ok].mean()), SD=float(sd[ok].mean()), t=float(r.statistic), p=float(r.pvalue))


def pearson(a, b) -> dict:
    ok = ~(np.isnan(a) | np.isnan(b))
    r = stats.pearsonr(a[ok], b[ok])
    ci = r.confidence_interval()
    return dict(n=int(ok.sum()), r=float(r.statistic), p=float(r.pvalue), low=float(ci.low), high=float(ci.high))
