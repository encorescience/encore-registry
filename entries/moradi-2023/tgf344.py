"""Loading and measures for OpenNeuro ds004598 (Moradi et al. 2023, iScience 26, 107454).

Where each parameter comes from is given beside it. "Methods" is the paper's STAR Methods; "code" is
github.com/Research-lab-KUMS/AD-project at commit 6a903f1; letters (A) to (E) are the shared methods in the
header of claims/moradi-2023.yaml, which cite both.

The recordings are read as a stream from the URLs of snapshot 1.0.0. Spike sorting writes its own working files to a
temporary folder, which is deleted when the sorter returns; no file of the dataset is stored.
"""
import json
import os
import urllib.request
import warnings

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

os.environ.setdefault("PYTHONWARNINGS", "ignore")      # for the worker processes

import numpy as np
from scipy import signal

DATASET, SNAPSHOT = "ds004598", "1.0.0"
API = "https://openneuro.org/crn/graphql"
FS = 10_000                      # Hz, channels.tsv and Methods
FS_LFP = 1_000                   # Hz, Methods, Preprocessing of LFP signals
N_SIGNALS = 17                   # E1 to E16 and the wireless-quality channel
EMG_AND_WIFI = (4, 10, 16)       # 0-based EDF columns removed in preprocessing.m (E5, E11, D_K06x Quality)
OUTSIDE = (6, 8, 13)             # 0-based, of the 14 left: channels 7, 9, 14, "removeing 3 top channels" (PSD.m)
HIPPO = [i for i in range(14) if i not in OUTSIDE]
BANDS = {"delta": (1, 4), "theta": (4, 12), "slow gamma": (30, 50), "fast gamma": (50, 100)}   # Methods; (A)
EXCLUDED = ("WT3_D1", "TG1_D2")  # Methods, Preprocessing of LFP signals

# The paper's rat codes in the order of the dataset's subject numbers. The files do not give this link; the
# notebook checks it against the durations of Table S1.
PAPER_RATS = ["WT3", "WT4", "WT5", "WT6", "TG1", "TG2", "TG3", "TG4", "TG5"]
# Table S1: duration (s) and number of units found by the sorter. Used only to compare with.
TABLE_S1 = {"TG1_D1": (1624, 4), "TG2_D1": (1488, 8), "TG3_D1": (1821, 2), "TG4_D1": (1563, 2),
            "TG5_D1": (1140, 1), "TG2_D2": (1720, 7), "TG3_D2": (1801, 2), "TG4_D2": (1668, 3),
            "TG5_D2": (1592, 2), "TG2_D3": (1801, 3), "TG3_D3": (1610, 2), "WT4_D1": (1049, 2),
            "WT5_D1": (1506, 2), "WT6_D1": (1417, 3), "WT4_D2": (1590, 2), "WT5_D2": (1528, 3),
            "WT6_D2": (1575, 5), "WT4_D3": (1416, 2)}


# --- reading the dataset ------------------------------------------------------------------------------------------

def list_files():
    """Every file of the pinned snapshot: name, size, id (checksum) and pinned URL."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, SNAPSHOT))
    req = urllib.request.Request(API, json.dumps({"query": query}).encode(), {"content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        files = json.load(r)["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files}


def sessions(files):
    """The EDF recordings, named as the paper names them (rat code and day)."""
    out = []
    for name in sorted(files):
        if name.endswith("_eeg.edf"):
            sub, ses = int(name[4:6]), int(name.split("ses-")[1][0])
            rat = PAPER_RATS[sub - 1]
            out.append({"session": f"{rat}_D{ses}", "rat": rat, "group": rat[:2], "subject": f"sub-{sub:02d}",
                        "ses": ses, "file": name, "size": files[name]["size"], "id": files[name]["id"],
                        "url": files[name]["urls"][0]})
    return out


def read_header(url):
    """The EDF header as a dictionary, with the fields of every signal."""
    req = urllib.request.Request(url, headers={"Range": "bytes=0-8191"})
    with urllib.request.urlopen(req, timeout=120) as r:
        h = r.read(8192).decode("latin1")
    ns = int(h[252:256])
    out = {"start": h[168:184], "bytes": int(h[184:192]), "records": int(h[236:244]),
           "record_s": float(h[244:252]), "ns": ns}
    pos = 256
    for key, width in (("label", 16), ("transducer", 80), ("unit", 8), ("pmin", 8), ("pmax", 8), ("dmin", 8),
                       ("dmax", 8), ("prefilter", 80), ("samples", 8)):
        out[key] = [h[pos + i * width: pos + (i + 1) * width].strip() for i in range(ns)]
        pos += ns * width
    out["samples"] = [int(s) for s in out["samples"]]
    out["seconds"] = out["records"] * out["record_s"]
    return out


def read_recording(url, columns=None):
    """Stream one EDF into memory. Returns int16 samples (time, 14) of the intracranial channels, in the order of
    preprocessing.m, or the given EDF columns."""
    h = read_header(url)
    columns = [c for c in range(N_SIGNALS) if c not in EMG_AND_WIFI] if columns is None else columns
    spr = h["samples"][0]
    words = sum(h["samples"])                       # int16 values in one data record
    out = np.empty((h["records"] * spr, len(columns)), np.int16)
    done, rest = 0, b""
    for attempt in range(5):
        try:
            start = h["bytes"] + done * words * 2
            req = urllib.request.Request(url, headers={"Range": f"bytes={start}-"})
            rest = b""
            with urllib.request.urlopen(req, timeout=120) as r:
                while done < h["records"]:
                    block = r.read(words * 2 * 100 - len(rest))
                    if not block:
                        break
                    rest += block
                    n = len(rest) // (words * 2)
                    if n:
                        a = np.frombuffer(rest[: n * words * 2], "<i2").reshape(n, words)
                        a = a[:, : N_SIGNALS * spr].reshape(n, N_SIGNALS, spr)[:, columns]
                        out[done * spr:(done + n) * spr] = a.transpose(0, 2, 1).reshape(n * spr, -1)
                        done += n
                        rest = rest[n * words * 2:]
        except OSError:
            pass
        if done == h["records"]:
            return out
    raise OSError(f"read {done} of {h['records']} records")


MV_PER_BIT = 25.0 / 65536        # EDF header: -12.5 to 12.49962 mV over the int16 range


# --- low-frequency signal -----------------------------------------------------------------------------------------

def lfp(raw, sos=True):
    """(A): drop the first and last 60 s, 3rd-order Butterworth 0.1 to 300 Hz forward and backward, keep every 10th
    sample (preprocessing.m, in that order; Methods). `raw` is (time, channels) in bits; returns mV at 1 kHz,
    (channels, time). `sos` uses second-order sections in place of the code's transfer function."""
    x = raw[60 * FS - 1: len(raw) - 60 * FS]
    wn = np.array([0.1, 300]) / (FS / 2)
    out = []
    for c in range(x.shape[1]):
        v = x[:, c] * MV_PER_BIT
        if sos:
            y = signal.sosfiltfilt(signal.butter(3, wn, "bandpass", output="sos"), v)
        else:
            y = signal.filtfilt(*signal.butter(3, wn, "bandpass"), v, padlen=18)   # MATLAB's filtfilt pads 3 x order
        out.append(y[::10].copy())
    return np.array(out)


def spectrum(x):
    """single_channel_spectrum.m: Welch, 2 s symmetric Hann window, 500 samples of overlap, 100000-point FFT, no
    detrending (as MATLAB's pwelch). Returns frequencies (0.01 Hz steps) and density up to 100 Hz.

    The zero-padded transform is computed through the mean autocorrelation of the windowed segments, which gives the
    same values as averaging 100000-point periodograms."""
    n, step, nfft = 2 * FS_LFP, 2 * FS_LFP - 500, 100 * FS_LFP
    w = 0.5 - np.cos(2 * np.pi * np.linspace(0, 1, n)) / 2
    seg = np.lib.stride_tricks.sliding_window_view(x, n)[::step] * w
    p = np.mean(np.abs(np.fft.rfft(seg, 2 * n, axis=1)) ** 2, axis=0)
    ac = np.fft.irfft(p, 2 * n)
    full = np.zeros(nfft)
    full[:n], full[-(n - 1):] = ac[:n], ac[-(n - 1):]
    psd = np.fft.rfft(full).real * 2 / (FS_LFP * np.sum(w ** 2))
    return np.arange(10_001) / 100, psd[:10_001]


def normalized_spectrum(x):
    """PSD divided by its mean from 0.5 to 1 Hz (Methods; bar_plot_PSD.m)."""
    f, p = spectrum(x)
    return p / p[50:101].mean()


def band_power(norm):
    """Mean of the normalized PSD in each band, edges included (bar_plot_PSD.m)."""
    return {b: norm[lo * 100: hi * 100 + 1].mean() for b, (lo, hi) in BANDS.items()}


def firls(order, edges, gains):
    """Linear-phase least-squares FIR (MATLAB's firls), also for odd orders, which scipy.signal.firls refuses."""
    n = order + 1
    k = np.arange(n // 2 + n % 2) + (0 if n % 2 else 0.5)
    rows, want = [], []
    for (a, b), (ga, gb) in zip(zip(edges[::2], edges[1::2]), zip(gains[::2], gains[1::2])):
        w = np.linspace(a, b, max(int((b - a) * 40 * n), 50))
        weight = np.sqrt((b - a) / len(w))
        rows.append(np.cos(np.pi * np.outer(w, k)) * weight)
        want.append((ga + (gb - ga) * (w - a) / (b - a)) * weight)
    c = np.linalg.lstsq(np.vstack(rows), np.concatenate(want), rcond=None)[0]
    if n % 2:
        return np.concatenate([c[:0:-1] / 2, c[:1], c[1:] / 2])
    return np.concatenate([c[::-1] / 2, c / 2])


_EEGFILT = {}


def eegfilt(x, lo, hi, fs=FS_LFP):
    """EEGLAB's eegfilt at its defaults: firls of order 3 * fix(fs / lo), 15% transition bands, filtfilt."""
    if (lo, hi) not in _EEGFILT:
        nyq = fs / 2
        order = max(3 * int(fs / lo), 15)
        edges = [0, 0.85 * lo / nyq, lo / nyq, hi / nyq, 1.15 * hi / nyq, 1]
        _EEGFILT[lo, hi] = firls(order, edges, [0, 0, 1, 1, 0, 0])
    b = _EEGFILT[lo, hi]
    pad = 3 * (len(b) - 1)
    y = np.concatenate([2 * x[0] - x[pad:0:-1], x, 2 * x[-1] - x[-2:-pad - 2:-1]])
    y = signal.oaconvolve(y, b)[: len(y)]
    y = signal.oaconvolve(y[::-1], b)[: len(y)][::-1]
    return y[pad:-pad]


def _good_length(n):
    from scipy.fft import next_fast_len
    m = n
    while next_fast_len(m, True) != m:
        m -= 1
    return m


def coupling(x, theta, seeds, n_surrogates=200):
    """Modulation index of Canolty et al. as in MI_index.m, for slow and fast gamma. For each band: raw index, its
    phase (0 at the theta peak, positive after it), mean amplitude, and the z-scored index under each of `seeds[band]`.

    Every surrogate is the length of the mean of the rotated amplitude times exp(i phase). All rotations are computed
    at once as a circular cross-correlation, and the 200 lags are then drawn as MI_index.m draws them. The series is
    cut by at most a few samples to a length the FFT handles quickly."""
    from scipy import fft
    n = _good_length(len(x))
    x = x[:n]
    phase = np.exp(1j * np.angle(signal.hilbert(eegfilt(x, *theta))))
    fp = np.conj(fft.fft(np.conj(phase)))
    out = {}
    for name in ("slow gamma", "fast gamma"):
        amp = np.abs(signal.hilbert(eegfilt(x, *BANDS[name])))
        r = fft.ifft(fft.fft(amp) * fp) / n         # r[k] is the mean of amp shifted by k times phase
        z = []
        for s in seeds[name]:
            skip = np.ceil(n * np.random.default_rng(s).random(4 * n_surrogates)).astype(int)
            skip = skip[(skip <= n - FS_LFP) & (skip >= FS_LFP)][:n_surrogates]
            sur = np.abs(r[skip - 1])
            z.append((np.abs(r[0]) - sur.mean()) / sur.std(ddof=1))
        out[name] = {"raw": np.abs(r[0]), "phase": np.angle(r[0]), "amp": amp.mean(), "z": np.array(z)}
    return out


# --- spike sorting ------------------------------------------------------------------------------------------------

BAD_SD = 1.0                     # mV; only the channels of TG3 are above it (the notebook's data check)
STAGES = {}                      # filled by the last sort: what Tridesclous had at each step


def _watch(tdc):
    """Make Tridesclous note in STAGES the noise level of each channel, the number of peaks, and the clusters before and
    after its automatic cleaning. Nothing it computes is changed."""
    C = tdc.CatalogueConstructor
    if hasattr(C, "_watched"):
        return
    C._watched = True

    def wrap(name, before, after):
        run = getattr(C, name)

        def wrapped(self, *a, **k):
            before(self)
            r = run(self, *a, **k)
            after(self)
            return r
        setattr(C, name, wrapped)

    def nothing(cc):
        pass

    def count(cc):
        return int((np.unique(cc.all_peaks["cluster_label"]) >= 0).sum())
    wrap("estimate_signals_noise", nothing, lambda cc: STAGES.update(mad=np.array(cc.signals_mads)))
    wrap("run_signalprocessor", nothing, lambda cc: STAGES.update(peaks=len(cc.all_peaks)))
    wrap("find_clusters", nothing, lambda cc: STAGES.update(clusters=count(cc)))
    wrap("trash_low_extremum", lambda cc: STAGES.update(merged=count(cc), amplitude=[
        float(abs(c["extremum_amplitude"])) for c in cc.clusters if c["cluster_label"] >= 0]), lambda cc: STAGES.update(left=count(cc)))


def _repair(cleancluster):
    """Keep Tridesclous from stopping on a cluster that it cannot test. Before splitting clusters it runs a dip test on each
    (cleancluster.auto_split) and asks whether p < 0.1. For a cluster whose waveforms are all equal or not finite its test
    returns None, and the comparison raises a TypeError that ends the sort. Such a cluster is left unsplit here. Each one is
    noted in STAGES["untested"]: its peaks, the first and last (s), how many have a waveform of zeros only, and whether all
    waveforms are finite. A sort with no such cluster is not changed."""
    run = cleancluster._compute_one_dip_test
    if hasattr(run, "repaired"):
        return

    def test(cc, dirname, chan_grp, label, *a):
        p = run(cc, dirname, chan_grp, label, *a)
        if p is not None:
            return p
        if cc is None:
            from tridesclous.catalogueconstructor import CatalogueConstructor
            from tridesclous.dataio import DataIO
            cc = CatalogueConstructor(dataio=DataIO(dirname), chan_grp=chan_grp)
        i = np.flatnonzero(cc.all_peaks["cluster_label"] == label)
        w, t = cc.get_some_waveforms(i), cc.all_peaks["index"][i] / FS
        STAGES.setdefault("untested", []).append({"peaks": len(i), "first (s)": float(t.min()), "last (s)": float(t.max()),
                                                  "waveforms all zero": int((w == 0).all((1, 2)).sum()), "finite": bool(np.isfinite(w).all())})
        return np.nan
    test.repaired = True
    cleancluster._compute_one_dip_test = test


def sort_spikes(raw14, variant="auto", seed=0):
    """(D): Tridesclous through SpikeInterface. Returns a list of spike-time arrays in samples from the start.

    auto      the 11 hippocampal channels; band-pass 300 to 4900 Hz and common reference removal, applied "using the
              Tridesclous toolbox", and a detection threshold of 4 MAD (Methods, Spike sorting and unit extraction);
              negative peaks (Spike_sorting.ipynb). Everything else is what Tridesclous chooses by itself when
              SpikeInterface runs it, which for more than 4 channels is its "geometrical" peak detector.
    global    the same with "the global peak detection algorithm used in Tridesclous sorter" (Methods). Tridesclous
              refuses it in its "sparse" mode, which it chooses for more than 4 channels, so it is made to choose its
              "dense" mode, with everything that it sets for that mode. The paper does not mention the mode.
    mixed     the global detector and the dense mode, with the features and clustering of the sparse mode.
    clean     as auto, without the channels whose SD is above 1 mV (only TG3 has any), which the paper does not mention.
    global clean   as global, without those channels.
    notebook  Spike_sorting.ipynb as run: 14 channels, high-pass at 300 Hz and common reference before the sorter,
              and the sorter's default parameters (threshold 5, since the notebook does not pass its 4).
    The channels are placed 100 um apart in the order of the files (Spike_sorting.ipynb, cell 2). `seed` seeds the
    sorter's random sampling of peaks and waveforms. Tridesclous is kept to one process: the processes it would start
    draw random numbers of their own, and the same seed would not give the same units twice."""
    import contextlib
    import io
    import tempfile
    warnings.filterwarnings("ignore")
    import spikeinterface as si
    import spikeinterface.preprocessing as spre
    import spikeinterface.sorters as ss
    from probeinterface import generate_linear_probe
    x = raw14 if variant == "notebook" else raw14[:, HIPPO]
    if variant.endswith("clean"):
        x = x[:, quality(x)["sd"] < BAD_SD]
    rec = si.NumpyRecording([x], FS)
    probe = generate_linear_probe(num_elec=x.shape[1], ypitch=100)
    probe.set_device_channel_indices(np.arange(x.shape[1]))
    rec = rec.set_probe(probe)
    if variant == "notebook":
        rec = spre.common_reference(spre.highpass_filter(rec, freq_min=300, dtype="float32"))
        y = np.empty(x.shape, np.float32)            # filled in pieces of 60 s, to keep memory low
        for a in range(0, len(x), 60 * FS):
            y[a:a + 60 * FS] = rec.get_traces(start_frame=a, end_frame=min(a + 60 * FS, len(x)))
        rec = si.NumpyRecording([y], FS).set_probe(probe)
        params = {"nested_params": {"n_jobs": 1}}
    else:
        params = dict(freq_min=300., freq_max=4900., detect_sign=-1, detect_threshold=4, common_ref_removal=True)
        params["nested_params"] = {"n_jobs": 1}
        if variant.startswith("global"):
            params["nested_params"] = {"n_jobs": 1, "peak_detector": {"method": "global", "engine": "numpy"}}
        if variant == "mixed":
            params["nested_params"] = {"n_jobs": 1, "mode": "dense", "peak_detector": {"method": "global", "engine": "numpy"},
                                       "peak_sampler": {"mode": "rand", "nb_max": 20000}}
    # Template matching goes through the recording in order, spike by spike, and is by far the slowest step. Only spikes
    # before 960 s are used (VRD.ipynb, truncate()), so it stops there. The templates are made as without this.
    import tridesclous as tdc
    if not hasattr(tdc.Peeler, "run_all"):
        tdc.Peeler.run_all = tdc.Peeler.run
        tdc.Peeler.run = lambda self, duration=None, **kw: self.run_all(duration=T1 / FS, **kw)
    _watch(tdc)
    from tridesclous import cleancluster
    _repair(cleancluster)
    STAGES.clear()
    from tridesclous import autoparams
    limit = autoparams.limit_dense_sparse            # 4 channels: up to this number Tridesclous chooses the dense mode
    if variant.startswith("global"):
        autoparams.limit_dense_sparse = x.shape[1]
    np.random.seed(seed % 2 ** 32)
    said = io.StringIO()
    with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(said), \
            contextlib.redirect_stderr(io.StringIO()):
        try:
            sorting = ss.run_sorter("tridesclous", rec, output_folder=os.path.join(tmp, "s"), n_jobs=1,
                                    remove_existing_folder=True, verbose=False, **params)
        except Exception as e:
            raise RuntimeError(said.getvalue().strip()[-3000:] or f"{type(e).__name__}: {e}") from e
        finally:
            autoparams.limit_dense_sparse = limit
        return [np.array(sorting.get_unit_spike_train(u)) for u in sorting.unit_ids]


T0, T1 = 60 * FS, 960 * FS       # VRD.ipynb, ISI.ipynb: truncate(); Methods, "for 900 s of recordings"
MIN_SPIKES, MAX_SPIKES = 600, 360_000        # Methods; more than and fewer than (VRD.ipynb)


def keep_units(units):
    """Spikes after 60 s and before 960 s, in seconds, of the units with more than 600 and fewer than 360000 of them."""
    cut = [u[(u > T0) & (u < T1)] / FS for u in units]
    return [u for u in cut if MIN_SPIKES < len(u) < MAX_SPIKES]


def high_band(raw14):
    """The 11 hippocampal channels as the sorter sees them (uV): 300 to 4900 Hz, less the median over channels."""
    y = np.empty((len(raw14), len(HIPPO)), np.float32)
    sos = signal.butter(3, [300, 4900], "bandpass", fs=FS, output="sos")
    for i, c in enumerate(HIPPO):
        y[:, i] = signal.sosfilt(sos, raw14[:, c] * (1000 * MV_PER_BIT))
    for a in range(0, len(y), 60 * FS):
        y[a:a + 60 * FS] -= np.median(y[a:a + 60 * FS], axis=1)[:, None]
    return y


def describe_units(y, units):
    """For each unit that passes the limits: its spikes from 60 to 960 s, mean rate, lowest and highest rate over the nine
    100 s pieces, share of intervals under 2 ms (none are possible for one neuron), and, from the mean waveform of up to
    1000 spikes evenly spread, the channel (0 to 10) with the deepest trough for its noise (1.4826 MAD), the depth (uV), the
    depth over that noise, and the time from trough to the peak after it (ms). `y` is from high_band."""
    noise = 1.4826 * np.median(np.abs(y[::50]), axis=0)
    out = []
    for u in units or []:
        cut = np.sort(u[(u > T0) & (u < T1)]).astype(int)
        if not MIN_SPIKES < len(cut) < MAX_SPIKES:
            continue
        pick = cut[np.linspace(0, len(cut) - 1, min(1000, len(cut))).astype(int)]
        w = np.mean([y[t - 15:t + 25] for t in pick], axis=0)               # -1.5 to 2.5 ms
        t, c = np.unravel_index(np.argmin(w / noise), w.shape)
        rate = np.histogram(cut, np.linspace(T0, T1, 10))[0] / 100
        out.append({"spikes": len(cut), "Hz": len(cut) / 900, "min Hz": rate.min(), "max Hz": rate.max(),
                    "ISI < 2 ms (%)": 100 * np.mean(np.diff(cut) < 0.002 * FS), "channel": int(c), "trough (uV)": w[t, c],
                    "trough / noise": -w[t, c] / noise[c], "trough to peak (ms)": 1000 * np.argmax(w[t:, c]) / FS})
    return out


# --- one session --------------------------------------------------------------------------------------------------

def lfp_measures(raw, mi_seeds):
    """Band powers, normalized spectra and coupling of the 11 hippocampal channels of one session ("bands14" has the
    band powers of all 14 intracranial channels, for a variant)."""
    x = lfp(raw)
    norm = np.array([normalized_spectrum(c) for c in x])
    bands = np.array([list(band_power(n).values()) for n in norm])
    x = x[HIPPO]
    out = {"bands": bands[HIPPO], "bands14": bands, "spectrum": norm[HIPPO].mean(0)}
    # Stretch of recording: (a) everything left; (b) the first 15 min of it, which start 60 s into the recording.
    for key, y, theta in (("whole", x, (4, 12)), ("15 min", x[:, : 900 * FS_LFP], (4, 12)),
                          ("whole, theta 5-12", x, (5, 12))):
        out[key] = [coupling(c, theta, mi_seeds) for c in y]
    return out


def quality(raw):
    """Share of samples at the limits of the converter, share of seconds in which a channel is flat (under 1 uV SD) or
    at a limit, and the SD of each channel (mV)."""
    n = len(raw) // FS
    out = {"at_limit": [], "bad_seconds": [], "sd": []}
    for c in range(raw.shape[1]):                    # one channel at a time, to keep memory low
        sec = raw[: n * FS, c].reshape(n, FS)
        limit = (sec >= 32766) | (sec <= -32767)
        sec = sec.astype(float)
        out["at_limit"].append(limit.mean())
        out["bad_seconds"].append(((sec.std(1) * MV_PER_BIT < 0.001) | (limit.mean(1) > 0.01)).mean())
        out["sd"].append(sec.std() * MV_PER_BIT)
    return {k: np.array(v) for k, v in out.items()}


def process(job):
    """Read one session once and take the measures asked for. `job` is (session, options); "sorts" lists (variant, seed)
    pairs. A sort that fails gives None, with the sorter's last message under "failed"."""
    s, opt = job
    warnings.filterwarnings("ignore")
    raw = read_recording(s["url"])
    out = {"session": s["session"], "units": {}, "failed": {}, "stages": {}, "described": {}}
    if opt.get("lfp"):
        out.update(seconds=len(raw) / FS, quality=quality(raw), first=raw[:2000, 0].copy(),
                   **lfp_measures(raw, opt["mi_seeds"]))
        with np.errstate(all="ignore"):              # the filter of preprocessing.m as written there, on one channel
            out["transfer_function_max"] = np.abs(lfp(raw[:, :1], sos=False)).max()
    for key in opt.get("sorts", []):
        try:
            out["units"][key] = sort_spikes(raw, *key)
        except RuntimeError as e:
            out["units"][key], out["failed"][key] = None, str(e).strip().splitlines()[-1]
        out["stages"][key] = dict(STAGES)
    if "lfp" in opt or opt.get("describe"):
        y = high_band(raw)
        n = len(y) // (30 * FS)
        out["high_sd"] = np.array([y[i * 30 * FS:(i + 1) * 30 * FS].std(0) for i in range(n)])     # per 30 s and channel, uV
        out["described"] = {k: describe_units(y, u) for k, u in out["units"].items()}
    if opt.get("sorts"):                             # the clustering leaves idle joblib processes, for which this one would wait minutes at its end
        from joblib.externals.loky import get_reusable_executor
        get_reusable_executor().shutdown(wait=True, kill_workers=True)
    return out


NOISY = ("TG2_D2",)              # noise from about 360 s on gives some 5000 detections/s: minutes for each sort


def _alone(job):
    """process() in a process of its own, so that the memory of a sort is given back when it ends. If the process dies,
    for example for lack of memory, it is tried once more."""
    import multiprocessing
    from concurrent.futures import ProcessPoolExecutor
    from concurrent.futures.process import BrokenProcessPool
    for attempt in range(2):
        try:
            with ProcessPoolExecutor(1, mp_context=multiprocessing.get_context("spawn")) as ex:
                return ex.submit(process, job).result()
        except BrokenProcessPool:
            if attempt:
                raise


def run_all(S, mi_seeds, sort_seeds, workers=4):
    """Every measure of every session, each recording read as few times as the time limit allows. "auto" and "global" are
    run under all sorting seeds and the other variants under the first; "clean" only where a channel is above 1 mV SD
    (TG3). The two sessions the paper left out get the low-frequency measures only. A sort of TG2_D2 takes many minutes,
    so each of its sorts is a job of its own."""
    from concurrent.futures import ThreadPoolExecutor
    first = [(v, sort_seeds[0]) for v in ("auto", "notebook", "global", "mixed")]
    more = [(v, k) for k in sort_seeds[1:] for v in ("auto", "global")]
    slow, fast, short = [], [], []
    for s in S:
        lf = {"lfp": True, "mi_seeds": mi_seeds}
        if s["session"] in EXCLUDED:
            short.append((s, lf))
        elif s["session"] in NOISY:
            slow += [(s, {"sorts": [k], "describe": True}) for k in first + more]
            short.append((s, lf))
        else:
            clean = [(v, sort_seeds[0]) for v in ("clean", "global clean")] if s["rat"] == "TG3" else []
            fast += [(s, {"sorts": more}), (s, {**lf, "sorts": first + clean})]
    out = {s["session"]: {"units": {}, "failed": {}, "stages": {}, "described": {}} for s in S}
    with ThreadPoolExecutor(workers) as ex:
        for r in ex.map(_alone, slow + fast + short):
            o = out[r["session"]]
            for key in ("units", "failed", "stages", "described"):
                o[key].update(r.pop(key))
            o.update(r)
    return out


# --- spike-train distances (Data S2) ------------------------------------------------------------------------------

import numba


@numba.njit(cache=False)
def _kernel_sum(a, b, tau):
    """Sum over all pairs of exp(-|a_i - b_j| / tau), in one pass over both trains."""
    i = j = 0
    sa = sb = total = 0.0
    last = min(a[0], b[0])
    while i < len(a) or j < len(b):
        take_a = j >= len(b) or (i < len(a) and a[i] <= b[j])
        t = a[i] if take_a else b[j]
        d = np.exp(-(t - last) / tau)
        sa *= d
        sb *= d
        last = t
        if take_a:
            total += sb
            sa += 1
            i += 1
        else:
            total += sa
            sb += 1
            j += 1
    return total


@numba.njit(cache=False)
def _isi_distance(a, b, t0, t1):
    """Time average from t0 to t1 of |isi_a - isi_b| / max(isi_a, isi_b). Before the first and after the last spike the
    interval is the longer of the distance to the edge and the nearest interval, as PySpike does."""
    def isi(x, k):
        n = len(x)
        if k == 0:
            return max(x[0] - t0, x[1] - x[0])
        if k == n:
            return max(t1 - x[n - 1], x[n - 1] - x[n - 2])
        return x[k] - x[k - 1]
    i = j = 0
    t, total = t0, 0.0
    while t < t1:
        na = a[i] if i < len(a) else t1
        nb = b[j] if j < len(b) else t1
        nxt = min(na, nb, t1)
        x, y = isi(a, i), isi(b, j)
        total += (nxt - t) * abs(x - y) / max(x, y)
        t = nxt
        if i < len(a) and a[i] <= t:
            i += 1
        if j < len(b) and b[j] <= t:
            j += 1
        if i == len(a) and j == len(b) and t < t1:
            x, y = isi(a, i), isi(b, j)
            total += (t1 - t) * abs(x - y) / max(x, y)
            break
    return total / (t1 - t0)


@numba.njit(cache=False)
def _coincidences(a, b):
    """c(a|b) + c(b|a) of Data S2: pairs of spikes closer than half the shortest of the four intervals around them. A
    pair counts once, in the direction of the later spike; two spikes at the same time count 0.5 in each."""
    count, j = 0, 0
    for i in range(len(a)):
        while j + 1 < len(b) and abs(b[j + 1] - a[i]) <= abs(b[j] - a[i]):
            j += 1
        tau = np.inf
        if i > 0:
            tau = min(tau, a[i] - a[i - 1])
        if i + 1 < len(a):
            tau = min(tau, a[i + 1] - a[i])
        if j > 0:
            tau = min(tau, b[j] - b[j - 1])
        if j + 1 < len(b):
            tau = min(tau, b[j + 1] - b[j])
        if abs(a[i] - b[j]) <= tau / 2:
            count += 1
    return count


TAUS = {"0.05 s": 0.05, "10 s": 10.0, "10 ms": 0.010}        # the three readings of tau, (E)


def distance_matrices(trains):
    """All distances between the spike trains (s): VR-d at each tau, ISI-d and ES-d as Data S2 prints them, and the
    code's two departures (square root of VR-d; PySpike's spike synchronization, a similarity)."""
    n = len(trains)
    out = {}
    for name, tau in TAUS.items():
        k = np.array([[_kernel_sum(trains[min(i, j)], trains[max(i, j)], tau) if i != j else 0.0
                       for j in range(n)] for i in range(n)])
        own = np.array([_self_sum(t, tau) for t in trains])
        # (1/tau) * integral of the squared difference; the integral of two kernels tau apart is tau/2 exp(-|d|/tau)
        d = (own[:, None] + own[None] - 2 * k) / 2
        np.fill_diagonal(d, 0)
        out["VR " + name] = d
        out["VR root " + name] = np.sqrt(np.maximum(d, 0))
    isi, es, sync = np.zeros((n, n)), np.zeros((n, n)), np.zeros((n, n))
    for i in range(n):
        for j in range(i):
            a, b = trains[i], trains[j]
            c = _coincidences(a, b)
            isi[i, j] = isi[j, i] = _isi_distance(a, b, T0 / FS, T1 / FS)
            es[i, j] = es[j, i] = 1 - c / np.sqrt(len(a) * len(b))
            sync[i, j] = sync[j, i] = 2 * c / (len(a) + len(b))
    out["ISI"], out["ES"], out["ES sync"] = isi, es, sync
    return out


@numba.njit(cache=False)
def _self_sum(a, tau):
    """Sum over all pairs of one train of exp(-|a_i - a_j| / tau), each spike with itself included."""
    total, s = float(len(a)), 0.0
    for i in range(1, len(a)):
        s = (s + 1) * np.exp(-(a[i] - a[i - 1]) / tau)
        total += 2 * s
    return total


# --- classifiers --------------------------------------------------------------------------------------------------

def classifier(name, scale, seed=0, k=5, criterion="gini"):
    """Methods, Machine learning classifiers: RF defaults with 100 trees, SVM defaults with an rbf kernel, k-NN with
    k = 5. `scale` standardizes on the training set for SVM and k-NN (classification.ipynb), not for HFS (VRD.ipynb)."""
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.svm import SVC, LinearSVC
    if name == "RF":
        return RandomForestClassifier(n_estimators=100, criterion=criterion, random_state=seed % 2 ** 32)
    m = {"SVM": lambda: SVC(kernel="rbf"), "LinearSVC": lambda: LinearSVC(random_state=0),
         "k-NN": lambda: KNeighborsClassifier(k)}[name]()
    return make_pipeline(StandardScaler(), m) if scale else m


def leave_out(X, y, fold, make, prob=False):
    """Predict each fold from a model fitted on the others: labels, or the probability of class 1."""
    out = np.empty(len(y))
    for f in dict.fromkeys(fold):
        test = fold == f
        if len(set(y[~test])) == 1:              # every unit of a genotype is in the session left out
            out[test] = y[~test][0]
            continue
        m = make().fit(X[~test], y[~test])
        out[test] = m.predict_proba(X[test])[:, list(m.classes_).index(1)] if prob else m.predict(X[test])
    return out


MODELS = ("RF", "SVM", "k-NN")


def pool(units):
    """Units of all sessions that pass the limits: spike trains (s), genotype and session of each."""
    rows = [(t, s) for s in TABLE_S1 for t in keep_units(units.get(s) or [])]
    names = np.array([s for _, s in rows], dtype="U6")
    return [t for t, _ in rows], np.array([s[:2] for s in names], dtype="U2"), names


def features(D, group):
    """(E): the first three principal components of each genotype's own distance matrix, and the share of variance they
    explain (%). `D` is the matrix over all units; `group` the genotype of each."""
    from sklearn.decomposition import PCA
    X, share = np.zeros((len(group), 3)), {}
    for g in ("TG", "WT"):
        i = np.flatnonzero(group == g)
        p = PCA(n_components=3, svd_solver="full")
        X[i] = p.fit_transform(D[np.ix_(i, i)])
        share[g] = 100 * p.explained_variance_ratio_.sum()
    return X, share


def session_accuracy(pred, y, session):
    """Mean over sessions of the share of units classified correctly (VRD.ipynb), in %: total, TG, WT."""
    acc = {s: np.mean(pred[session == s] == y[session == s]) for s in dict.fromkeys(session)}
    part = [[a for s, a in acc.items() if s[:2] in g] for g in (("TG", "WT"), ("TG",), ("WT",))]
    return [100 * np.mean(p) for p in part]


def hfs(units, state=0, matrices=None, metrics=None, joint=False, by_rat=False, models=MODELS):
    """(E) for one set of sorted units: for every distance, the explained variance, and for every classifier the
    predictions (WT is 1) and the accuracies in % (total, TG, WT). `joint` fits one PCA on all units together; `by_rat`
    leaves out all sessions of a rat."""
    from sklearn.decomposition import PCA
    trains, group, session = pool(units)
    if min((group == g).sum() for g in ("TG", "WT")) < 3:
        return None
    D = distance_matrices(trains) if matrices is None else matrices
    y = (group == "WT").astype(int)
    fold = np.array([s[:3] for s in session]) if by_rat else session
    out = {"group": group, "session": session, "D": D, "trains": trains, "acc": {}, "pred": {}, "var": {}, "X": {}}
    for key in metrics or D:
        if joint:
            out["X"][key] = PCA(n_components=3, svd_solver="full").fit_transform(D[key])
        else:
            out["X"][key], out["var"][key] = features(D[key], group)
        for m in models:
            pred = leave_out(out["X"][key], y, fold, lambda: classifier(m, scale=False, seed=state))
            out["pred"][key, m] = pred
            out["acc"][key, m] = session_accuracy(pred, y, session)
    return out
