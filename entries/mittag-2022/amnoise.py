"""Load and analyse the amplitude-modulated noise MEG recording of OPENNEURO:ds004229 (1.0.3).

The dataset is the example recording of Mittag, Larson, Taulu, Clarke and Kuhl (2022),
doi:10.3390/ijerph19031180. Everything is streamed from the pinned snapshot into memory; nothing is
written to disk.

Where each parameter comes from ("Methods" are the paper's):
- tSSS window 8 s, correlation limit 0.95; median head position; two magnetometer and two
  gradiometer cardiac projectors: Methods 2.6, paragraph 1.
- Flat channel limits (1e-13 T/m, 1e-15 T): Methods 2.5.
- Wavelets 2 to 80 Hz in 0.5 Hz steps, each of fixed 1 s duration, 40 ms lag, z-score against the
  baseline, the six bands: Methods 2.6, paragraph 4.
- Baseline (-0.2, 0 s): Methods 2.6, paragraph 3, where it is given for the noise covariance
  (reading O2a of the claims file). The second window (-1, 0 s) is reading O2b.
- Stimulus: 0.3 s constant envelope, 6 s of modulation rising linearly from 2 to 80 Hz, 0.3 s
  constant envelope: Methods 2.4.
- Assumption: "fixed duration of 1 s" is n_cycles / frequency = 1 s, the time window of a Morlet
  wavelet in MNE-Python, so that its Gaussian has a standard deviation of 1 / (2 pi) s. The variant
  is a kernel 1 s long in all (standard deviation 0.1 s, cut at 5 standard deviations each side).
- Assumption: the modulation is a full-depth sinusoid and starts at its maximum; the dataset holds no
  copy of the stimulus and the paper gives neither depth nor phase.
- Assumption: temporal sensors beyond MEG2421 (Figure 2B) are MNE-Python's "Left-temporal" and
  "Right-temporal" Vectorview selections.
- Standard choices that cannot change a result: resampling to 400 Hz (then 200 Hz for the
  averages), as nothing above 80 Hz is analysed; removing the head position coil signals (83 to
  323 Hz) and the 60 Hz line by regression before tSSS; processing in padded pieces.
- Not in the paper, added as controls: averages at false triggers, the empty-room recording, the match with
  the modulation by lag, the power ratio to sign-flipped averages, and the detection rate of an added signal.
- The calibration and cross-talk files deposited with the recording are applied. The paper does not
  mention them; MaxFilter uses them by default.
"""
import os

for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

import io
import json
import multiprocessing as mp
import urllib.request
import warnings
from concurrent.futures import ProcessPoolExecutor

warnings.filterwarnings("ignore", message="IProgress not found")

import fsspec
import mne
import numpy as np
import pandas as pd
from mne.transforms import Transform, quat_to_rot
from scipy.fft import fft, ifft, next_fast_len
from scipy.signal import butter, detrend, sosfiltfilt

mne.set_log_level("ERROR")

DATASET = "ds004229"
VERSION = "1.0.3"
API = "https://openneuro.org/crn/graphql"
MEG = "sub-102/meg/sub-102_task-amnoise_meg.fif"
FREQS = np.arange(2, 80.01, 0.5)
BANDS = {"theta 4-7": (4, 7), "alpha 8-12": (8, 12), "low beta 13-25": (13, 25),
         "high beta 25-35": (25, 35), "low gamma 35-50": (35, 50), "high gamma 50-80": (50, 80)}
LAG = 0.04
BASELINES = {"-0.2 to 0 s": (-0.2, 0.0), "-1 to 0 s": (-1.0, 0.0)}
AM_START, AM_LENGTH, STIM_LENGTH = 0.3, 6.0, 6.6
FS_SSS, FS = 400, 200
TMIN, TMAX = -2.5, 8.5
PAD = 8.0
WORKERS = 4


def query(text):
    request = urllib.request.Request(API, data=json.dumps({"query": text}).encode(),
                                     headers={"Content-Type": "application/json"})
    answer = json.load(urllib.request.urlopen(request))
    if answer.get("errors"):
        raise RuntimeError(answer["errors"])
    return answer["data"]


def list_files(version=VERSION):
    """Every file of a snapshot, indexed by path, with its size, id and version-pinned URL."""
    data = query('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
                 '{ filename size annexed id urls } } }' % (DATASET, version))
    table = pd.DataFrame(data["snapshot"]["files"])
    table["url"] = table.urls.str[0]
    return table.drop(columns="urls").set_index("filename").sort_index()


def read_bytes(url):
    with urllib.request.urlopen(url) as response:
        return response.read()


def read_tsv(url):
    return pd.read_csv(io.BytesIO(read_bytes(url)), sep="\t", encoding="utf-8-sig")


def load_raw(url):
    """The whole recording (1.7 GB, 3.4 GB as float64), streamed into memory."""
    with fsspec.filesystem("https").open(url, block_size=2**24, cache_type="readahead") as f:
        raw = mne.io.read_raw_fif(f, preload=True, allow_maxshield="yes")
    raw.fix_mag_coil_types()
    return raw


def read_calibration(url):
    """The fine calibration file as the dict MNE-Python takes (one row per sensor)."""
    names, locs, imb = [], [], []
    for line in read_bytes(url).decode().splitlines():
        v = line.split()
        if not v or v[0].startswith("#"):
            continue
        names.append(v[0])
        locs.append([float(x) for x in v[1:13]])
        imb.append([float(x) for x in v[13:]])
    return dict(ch_names=names, locs=np.array(locs), imb_cals=imb)


def read_crosstalk(url):
    """The cross-talk matrix, parsed from memory with MNE-Python's own tag reader."""
    from mne._fiff.open import fiff_open
    from mne._fiff.proc_history import _read_mf_data
    f, tree, _ = fiff_open(io.BytesIO(read_bytes(url)), preload=True)
    with f as fid:
        ctc = _read_mf_data(fid, tree, kind="sss_ctc")
    # The file holds the transpose of the matrix, and a dict must hold the matrix itself.
    ctc["decoupler"] = ctc["decoupler"].T.tocsc()
    return ctc


_SHARED = {}


def _pieces(raw, n):
    """Cut the recording at multiples of 8 s, the tSSS window."""
    end = raw.n_times / raw.info["sfreq"]
    step = np.ceil(end / n / 8) * 8
    cuts = [a for a in np.arange(0, end, step) if a == 0 or end - a >= 8] + [end]
    return list(zip(cuts[:-1], cuts[1:]))


def _crop(raw, a, b, pad=0.0):
    """A copy of one piece only: copying the whole recording in each worker exhausts the memory."""
    fs = raw.info["sfreq"]
    start, stop = int(round(max(a - pad, 0) * fs)), min(int(round((b + pad) * fs)), raw.n_times)
    piece = mne.io.RawArray(raw.get_data(start=start, stop=stop), raw.info.copy(),
                            first_samp=raw.first_samp + start)
    return piece, start / fs


def _position_piece(span):
    raw, _ = _crop(_SHARED["raw"], *span)
    amplitudes = mne.chpi.compute_chpi_amplitudes(raw, t_step_min=0.05, t_window="auto")
    locs = mne.chpi.compute_chpi_locs(raw.info, amplitudes)
    return mne.chpi.compute_head_pos(raw.info, locs)


def _piece_positions(pos, raw):
    """The head positions inside a piece, the last one before it moved to its first sample."""
    first = raw.first_samp / raw.info["sfreq"] + 1e-3
    last = first + raw.times[-1] - 2e-3
    inside = pos[(pos[:, 0] > first) & (pos[:, 0] < last)]
    before = pos[pos[:, 0] <= first][-1:].copy()
    before[:, 0] = first
    return np.concatenate([before, inside])


def _sss_piece(span):
    raw, start = _crop(_SHARED["raw"], *span, PAD)
    raw = mne.chpi.filter_chpi(raw, include_line=True).pick(["meg", "ecg"])
    raw.resample(FS_SSS)
    if _SHARED["sss"]:
        raw = mne.preprocessing.maxwell_filter(
            raw, st_duration=8.0, st_correlation=0.95, head_pos=_piece_positions(_SHARED["pos"], raw),
            destination=_SHARED["destination"], calibration=_SHARED["cal"], cross_talk=_SHARED["ctc"])
    i0 = int(round((span[0] - start) * FS_SSS))
    n = int(round((span[1] - span[0]) * FS_SSS))
    return raw.get_data()[:, i0:i0 + n].astype(np.float32), raw.info


def _parallel(function, items):
    with ProcessPoolExecutor(WORKERS, mp_context=mp.get_context("fork")) as pool:
        return list(pool.map(function, items))


def head_positions(raw):
    _SHARED["raw"] = raw
    return np.concatenate(_parallel(_position_piece, _pieces(raw, 16)))


def median_transform(pos):
    """The median head position over the recording, as a device to head transform."""
    q = np.median(pos[:, 1:7], axis=0)
    t = np.eye(4)
    t[:3, :3] = quat_to_rot(q[:3])
    t[:3, 3] = q[3:]
    return Transform("meg", "head", t)


def maxwell(raw, pos, cal, ctc, sss=True):
    """tSSS with movement compensation to the median head position, at 400 Hz (sss=False leaves
    that step out, and only removes the head position coil signals and the line)."""
    _SHARED.update(sss=sss, raw=raw, pos=pos, destination=median_transform(pos), cal=cal, ctc=ctc)
    parts = _parallel(_sss_piece, _pieces(raw, 12))
    out = mne.io.RawArray(np.concatenate([p[0] for p in parts], axis=1), parts[0][1])
    _SHARED.clear()
    return out


def cardiac_projectors(raw):
    """Two magnetometer and two gradiometer projectors on the average heartbeat (Methods 2.6).

    The heartbeats are found in the magnetometers, as the ECG channel holds none."""
    meg = raw.copy().pick("meg")
    projs, events = mne.preprocessing.compute_proj_ecg(
        meg, n_grad=2, n_mag=2, n_eeg=0, average=True, no_proj=True, reject=None, flat=None)
    return [p for p in projs if "ECG" in p["desc"]], events


def sensor_data(raw):
    """The 306 MEG channels at 200 Hz, and their info.

    In fT (magnetometers) and fT/cm (gradiometers), so that power does not underflow in float32."""
    low = raw.copy().pick("meg").resample(FS)
    data = low.get_data()
    data *= np.where([n.endswith("1") for n in low.ch_names], 1e15, 1e13)[:, None]
    return data, low.info


def epochs_array(data, onsets):
    """Epochs (n, sensors, time) from TMIN to TMAX around onsets in seconds, of 200 Hz data."""
    n = int(round((TMAX - TMIN) * FS)) + 1
    starts = np.round((np.asarray(onsets) + TMIN) * FS).astype(int)
    keep = (starts >= 0) & (starts + n <= data.shape[1])
    epochs = np.stack([data[:, s:s + n] for s in starts[keep]])
    return detrend(epochs, axis=-1).astype(np.float32), keep


def empty_room(url, raw, cal, ctc):
    """The empty-room recording, with the tSSS settings of the infant's and no movement to correct.

    MNE-Python gives it the head position and the coils of the infant's recording (raw), so that the same
    expansion is applied to both. Also returns the number of samples with a trigger."""
    room = load_raw(url)
    triggers = int(np.count_nonzero(room.get_data("STI101")))
    empty = mne.preprocessing.maxwell_filter_prepare_emptyroom(room, raw=_crop(raw, 0, 1)[0],
                                                               emit_warning=False)
    empty.notch_filter([60, 120, 180], picks="meg")
    empty.pick("meg").resample(FS_SSS)
    return mne.preprocessing.maxwell_filter(empty, st_duration=8.0, st_correlation=0.95,
                                            calibration=cal, cross_talk=ctc), triggers


def epoch_noise(epochs):
    """Artefact size of each epoch: median over sensors of the peak-to-peak of the 2 to 80 Hz signal,
    gradiometers only (every sensor but the third of each triplet)."""
    sos = butter(4, [2, 80], "bandpass", fs=FS, output="sos")
    return np.array([np.median(np.ptp(sosfiltfilt(sos, e, axis=-1)[..., 100:-100], axis=-1))
                     for e in epochs])


def sign_flips(n, count, rng):
    """Random signs, half plus and half minus, that keep the noise of an average and cancel what is
    locked to the stimulus."""
    signs = np.where(np.arange(n) < n // 2, 1.0, -1.0)
    return np.stack([rng.permutation(signs) for _ in range(count)]).astype(np.float32)


TIMES = TMIN + np.arange(int(round((TMAX - TMIN) * FS)) + 1) / FS


def wavelets(sd=1 / (2 * np.pi), cut=5.0):
    """Morlet kernels of one fixed duration at every frequency, with zero mean (admissible), so that
    slow drifts and offsets do not leak into the low frequencies."""
    t = np.arange(-int(cut * sd * FS), int(cut * sd * FS) + 1) / FS
    g = np.exp(-t**2 / (2 * sd**2))
    w = (np.exp(2j * np.pi * FREQS[:, None] * t) - np.exp(-2 * (np.pi * FREQS[:, None] * sd) ** 2)) * g
    return w / np.sqrt((g**2).sum())


def tfr(x, sd=1 / (2 * np.pi), step=4):
    """Wavelet power of x (..., time) as (..., frequency, time), kept every step samples."""
    w = wavelets(sd)
    n = x.shape[-1]
    size = next_fast_len(n + w.shape[1] - 1)
    kernel = fft(w, size, axis=-1).astype(np.complex64)
    first = (w.shape[1] - 1) // 2   # the centre of the kernel, so that the output keeps the time of x
    flat = x.reshape(-1, n).astype(np.float32)
    rows = np.empty((len(flat), len(FREQS), len(range(0, n, step))), np.float32)
    for i, row in enumerate(flat):
        rows[i] = np.abs(ifft(fft(row, size)[None] * kernel, axis=-1)[:, first:first + n:step]) ** 2
    return rows.reshape(x.shape[:-1] + rows.shape[1:])


def modulation_rate(t):
    return 2 + 78 * (np.asarray(t) - AM_START) / AM_LENGTH


def envelope(t, flank=1.0):
    """The stimulus envelope of Methods 2.4: constant, 2 to 80 Hz sweep, constant, silence."""
    u = np.asarray(t) - AM_START
    out = np.zeros_like(u)
    out[(np.asarray(t) >= 0) & (np.asarray(t) < STIM_LENGTH)] = flank
    on = (u >= 0) & (u < AM_LENGTH)
    out[on] = 0.5 + 0.5 * np.cos(2 * np.pi * (2 * u[on] + 78 * u[on] ** 2 / (2 * AM_LENGTH)))
    return out


def zscore(power, times, window):
    """Each frequency against the mean and standard deviation of its baseline samples."""
    b = (times >= window[0] - 1e-9) & (times <= window[1] + 1e-9)
    m, s = power[..., b].mean(-1, keepdims=True), power[..., b].std(-1, keepdims=True)
    return (power - m) / s


def ridge(z, times, lag=LAG):
    """Values along the modulation rate, shifted by the lag: (..., sweep time)."""
    t = np.arange(AM_START, AM_START + AM_LENGTH + 1e-9, 0.02)
    fi = np.clip(np.round((modulation_rate(t) - FREQS[0]) / 0.5).astype(int), 0, len(FREQS) - 1)
    ti = np.clip(np.round((t + lag - times[0]) / (times[1] - times[0])).astype(int), 0, len(times) - 1)
    return z[..., fi, ti], modulation_rate(t)


def band_mask(times, low, high, crop_times=False, lag=LAG):
    """Samples of the TFR in a band; over the whole sweep, or only while the rate is in the band."""
    f = (FREQS >= low) & (FREQS <= high)
    u = times - lag
    on = (u >= AM_START) & (u <= AM_START + AM_LENGTH)
    if crop_times:
        on &= (modulation_rate(u) >= low) & (modulation_rate(u) <= high)
    return f, on


def correlation(z, stim, f, on):
    """Pearson r of each sensor's TFR with the stimulus TFR over the samples of a band."""
    a = z[..., f, :][..., on].reshape(z.shape[:-2] + (-1,)).astype(float)
    b = stim[f][:, on].ravel().astype(float)
    a = a - a.mean(-1, keepdims=True)
    b = b - b.mean()
    return (a @ b) / np.sqrt((a**2).sum(-1) * (b**2).sum())


def multiple_r2(z, stim, f, on):
    """Variance of the stimulus TFR explained by all sensors together (sensor, frequency, time)."""
    a = z[:, f][:, :, on].reshape(len(z), -1).astype(float)
    b = stim[f][:, on].ravel().astype(float)
    a = a - a.mean(1, keepdims=True)
    a /= np.maximum(np.linalg.norm(a, axis=1, keepdims=True), 1e-300)
    b = b - b.mean()
    u, s, vt = np.linalg.svd(a, full_matrices=False)
    basis = vt[s > 1e-6 * s[0]]
    return float(((basis @ b) ** 2).sum() / (b @ b)), len(basis), a.shape[1]



def _power_sum(ks):
    return sum(tfr(_SHARED["epochs"][k], step=_SHARED["step"]).astype(np.float64) for k in ks)


def single_trial_power(epochs, step=8):
    """Mean over epochs of each epoch's wavelet power (reading O1b)."""
    _SHARED.update(epochs=epochs, step=step)
    total = sum(_parallel(_power_sum, np.array_split(np.arange(len(epochs)), WORKERS)))
    _SHARED.clear()
    return (total / len(epochs)).astype(np.float32)


def sensor_sets(info):
    """Indices of MEG2421, the temporal selections, and the two hemispheres, by sensor type."""
    names = [n.replace(" ", "") for n in info["ch_names"]]
    kinds = np.array(["mag" if n.endswith("1") else "grad" for n in names])
    x = np.array([ch["loc"][0] for ch in info["chs"]])
    out = {"MEG2421": np.array([names.index("MEG2421")])}
    for side in ("Left", "Right"):
        chosen = {n.replace(" ", "") for n in mne.read_vectorview_selection(f"{side}-temporal")}
        out[f"{side} temporal"] = np.array([i for i, n in enumerate(names) if n in chosen])
        out[f"{side} hemisphere"] = np.where(x < 0 if side == "Left" else x > 0)[0]
    return out, kinds


def summarise(power, stim, sets, times):
    """The two readings of the claim for each sensor set and baseline, from sensor TFRs.

    Reading (a): the z-scored TFR along the modulation rate, 4 to 80 Hz, at the 40 ms lag.
    Reading (b): Pearson r of each sensor's TFR with the stimulus TFR over 4 to 80 Hz and the whole
    sweep; the z-score is a linear change per frequency, so it depends on the baseline.
    Both are averaged over the sensors of the set."""
    f, on = band_mask(times, 4, 80)
    rows = {}
    for label, window in BASELINES.items():
        z = zscore(power, times, window)
        line, rate = ridge(z, times)
        line = line[:, rate >= 4].mean(1)
        r = correlation(z, stim, f, on)
        for name, index in sets.items():
            rows[label, name] = (line[index].mean(), r[index].mean())
    return rows


def _flip_stats(signs):
    x, stim, sets, sd, amplitude = (_SHARED[k] for k in ("epochs", "stim", "sets", "sd", "amplitude"))
    times = TIMES[::4]
    out = []
    for row in signs:
        power = tfr(np.tensordot(row, x, 1) / len(x), sd)
        out.append(summarise(np.sqrt(power) if amplitude else power, stim, sets, times))
    return out


def evoked_test(epochs, sets, seeds, count=200, sd=1 / (2 * np.pi), amplitude=False):
    """Statistics of the average over epochs, and the same for sign-flipped averages, per seed.

    epochs holds only the sensors that sets index."""
    stim = tfr(envelope(TIMES)[None], sd)[0]
    if amplitude:
        stim = np.sqrt(stim)
    power = tfr(epochs.mean(0), sd)
    observed = summarise(np.sqrt(power) if amplitude else power, stim, sets, TIMES[::4])
    _SHARED.update(epochs=epochs, stim=stim, sets=sets, sd=sd, amplitude=amplitude)
    nulls = {}
    for seed in seeds:
        signs = sign_flips(len(epochs), count, np.random.default_rng(seed))
        parts = _parallel(_flip_stats, np.array_split(signs, WORKERS))
        nulls[seed] = [row for part in parts for row in part]
    _SHARED.clear()
    rows = []
    for (label, name), value in observed.items():
        for k, reading in enumerate(("(a) z along the sweep", "(b) r with the stimulus")):
            for seed in seeds:
                null = np.array([n[label, name][k] for n in nulls[seed]])
                rows.append(dict(reading=reading, baseline=label, sensors=name, seed=seed,
                                 value=value[k], null_mean=null.mean(), null_95=np.quantile(null, .95),
                                 null_above_zero=(null > 0).mean(),
                                 p=(1 + (null >= value[k]).sum()) / (1 + len(null))))
    return pd.DataFrame(rows)


def _locking_piece(signs):
    x, stim, hemis = (_SHARED[k] for k in ("epochs", "stim", "hemis"))
    return [locking_table(np.tensordot(row, x, 1) / len(x), stim, hemis) for row in signs]


def locking_table(average, stim, hemis):
    """Variance of the stimulus TFR explained per hemisphere, band and cropping (O3), (-1, 0) s."""
    times = TIMES[::8]
    z = zscore(tfr(average, step=8), times, BASELINES["-1 to 0 s"])
    return np.array([[[multiple_r2(z[index], stim, *band_mask(times, lo, hi, crop))[0]
                       for crop in (False, True)] for lo, hi in BANDS.values()] for index in hemis])


def locking_null(epochs, hemis, count, seed):
    stim = tfr(envelope(TIMES)[None], step=8)[0]
    _SHARED.update(epochs=epochs, stim=stim, hemis=hemis)
    signs = sign_flips(len(epochs), count, np.random.default_rng(seed))
    null = np.array([v for part in _parallel(_locking_piece, np.array_split(signs, WORKERS)) for v in part])
    _SHARED.clear()
    return locking_table(epochs.mean(0), stim, hemis), null


def ridge_bands(line, rate):
    """Mean along the ridge within each band: (..., sweep time) to (..., band)."""
    return np.stack([line[..., (rate >= lo) & (rate <= hi)].mean(-1) for lo, hi in BANDS.values()], -1)


def _pseudo_piece(onset_sets):
    data, stim, sets = (_SHARED[k] for k in ("data", "stim", "sets"))
    times = TIMES[::4]
    out = []
    for onsets in onset_sets:
        power = tfr(epochs_array(data, onsets)[0].mean(0))
        bands = {}
        for label, window in BASELINES.items():
            values = ridge_bands(*ridge(zscore(power, times, window), times))
            bands.update({(label, name): values[index].mean(0) for name, index in sets.items()})
        out.append((summarise(power, stim, sets, times), bands))
    return out


def pseudo_onsets(onsets, count, rng, last):
    """The real onsets, each moved by its own random time of up to 5 s either way (the stimuli are 8.6
    to 10.6 s apart), kept where a whole epoch fits."""
    moved = np.asarray(onsets) + rng.uniform(-5, 5, (count, len(onsets)))
    return np.clip(moved, -TMIN, last - TMAX - 0.01)


def pseudo_test(data, onsets, sets, count, seed):
    """The measures of evoked_test, and z per band, for the real onsets and for pseudo-triggers."""
    stim = tfr(envelope(TIMES)[None])[0]
    moved = pseudo_onsets(onsets, count, np.random.default_rng(seed), data.shape[1] / FS)
    _SHARED.update(data=data, stim=stim, sets=sets)
    real = _pseudo_piece([onsets])[0]
    null = [row for part in _parallel(_pseudo_piece, np.array_split(moved, WORKERS)) for row in part]
    _SHARED.clear()
    return real, null, moved


def _ridge_power_piece(signs):
    x = _SHARED["epochs"]
    return [ridge_bands(*ridge(tfr(np.tensordot(row, x, 1) / len(x)), TIMES[::4])) for row in signs]


def ridge_snr(epochs, count, seed):
    """Power of the average along the modulation rate, per sensor and band, over the mean power there of
    sign-flipped averages: 1 is noise alone. Returns the ratio, and that of each sign-flipped average."""
    signs = sign_flips(len(epochs), count, np.random.default_rng(seed))
    real = ridge_bands(*ridge(tfr(epochs.mean(0)), TIMES[::4]))
    _SHARED.update(epochs=epochs)
    null = np.array([v for part in _parallel(_ridge_power_piece, np.array_split(signs, WORKERS)) for v in part])
    _SHARED.clear()
    return real / null.mean(0), null / null.mean(0)


def detection_rate(epochs, wave, sizes, count, seed):
    """How often evoked_test's rule finds a wave of a given size, in averages that hold no response.

    Each of count sign-flipped averages gets the wave added at each size, and is compared with the 95th
    percentile of count other sign-flipped averages."""
    rng = np.random.default_rng(seed)
    times, stim = TIMES[::4], tfr(envelope(TIMES)[None])[0]
    sets = {"set": np.arange(epochs.shape[1])}
    averages = lambda: np.tensordot(sign_flips(len(epochs), count, rng), epochs, 1) / len(epochs)
    measure = lambda x: np.array([list(summarise(tfr(a), stim, sets, times).values()) for a in x])
    level = np.quantile(measure(averages()), 0.95, axis=0)      # (baseline, reading)
    hosts, rows = averages(), []
    for size in sizes:
        found = measure(hosts + (size * wave).astype(np.float32))
        found = (found > level) & (found > 0)
        rows.append(dict(size=size, **{f"({'ab'[k]}) {label}": found[:, b, k].mean()
                                       for b, label in enumerate(BASELINES) for k in (0, 1)},
                         all_four=found.all((1, 2)).mean()))
    return pd.DataFrame(rows)


def moved_reference(z, times, stim, sets):
    """Both measures of each sensor set, and the same with the ridge and the stimulus TFR moved by 1 to
    5 s within the sweep, wrapping round, in 0.25 s steps."""
    f, on = band_mask(times, 4, 80)
    t = np.arange(AM_START, AM_START + AM_LENGTH - 1e-9, 0.02)
    use = modulation_rate(t) >= 4
    fi = np.round((modulation_rate(t[use]) - FREQS[0]) / 0.5).astype(int)
    part = stim[f][:, on]
    step = times[1] - times[0]

    def at(shift):
        u = AM_START + (t[use] - AM_START + shift) % AM_LENGTH
        line = z[:, fi, np.round((u + LAG - times[0]) / step).astype(int)]
        other = stim.copy()
        other[np.ix_(f, on)] = np.roll(part, int(round(shift / step)), axis=1)
        return line.mean(1), correlation(z, other, f, on)
    real, moved = at(0), [at(s) for s in np.arange(1, 5.01, .25)]
    return {name: [(real[k][i].mean(), np.mean([m[k][i].mean() for m in moved]),
                    np.max([m[k][i].mean() for m in moved])) for k in (0, 1)] for name, i in sets.items()}


LAGS = np.arange(-0.2, 0.3001, 0.01)


def chirp_match(averages, lags=LAGS):
    """Power of each average (..., time) at the phase of the modulation, 4 to 80 Hz, by lag: (lag, ...).

    The average is multiplied by the complex modulation (Methods 2.4) moved by the lag, and summed. The
    rate changes by 13 Hz per second, so the match falls off within about 20 ms of the true lag, far
    more sharply than the TFR. A constant phase between sound and response does not matter."""
    u = TIMES - AM_START
    use = np.where((u >= 0) & (u < AM_LENGTH) & (modulation_rate(TIMES) >= 4))[0]
    wave = np.exp(-2j * np.pi * (2 * u[use] + 78 * u[use] ** 2 / (2 * AM_LENGTH))) * np.sqrt(np.hanning(len(use)))
    out = []
    for shift in np.round(np.asarray(lags) * FS).astype(int):
        x = averages[..., use + shift]
        out.append(np.abs((x - x.mean(-1, keepdims=True)) @ wave) ** 2)
    return np.array(out)


def lag_profile(epochs, groups, count, seed):
    """chirp_match of the average, over the mean of sign-flipped averages (1 is noise alone), averaged over
    the sensors of each group; and the 95th percentile of the largest value over lags when flipped."""
    signs = sign_flips(len(epochs), count, np.random.default_rng(seed))
    null = np.stack([chirp_match(np.tensordot(row, epochs, 1) / len(epochs)) for row in signs])
    noise = null.mean((0, 1))
    real = chirp_match(epochs.mean(0)) / noise
    return {name: (real[:, i].mean(1), np.quantile((null[:, :, i] / noise[i]).mean(2).max(1), .95))
            for name, i in groups.items()}
