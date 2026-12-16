"""Loading and measures for Modi et al. (2019) on EBRAINS 9WBS-PK4 and BY0J-9P9.

Both datasets are read anonymously through the EBRAINS data proxy and streamed into memory; nothing
is written to disk. Each dataset has one published version (v1), the one pinned here.

Where each parameter comes from is said next to it:
- [criterion]  the claim's criterion in claims/modi-2019.yaml (which cites the paper);
- [paper]      a passage of the paper (Methods unless said), quoted;
- [assumption] a choice the paper leaves open that could change a result (stated in the record);
- [standard]   a standard choice for a detail that cannot change a result, or a computational one.
"""

import io
import os
import time
import urllib.parse

import fsspec
import numpy as np
import pyabf
import requests
from scipy import signal, stats

PROXY = "https://data-proxy.ebrains.eu/api/v1/public/datasets"

# EBRAINS:BY0J-9P9, "Trans-synaptic signaling and rhythmogenesis in the hippocampus", version v1.
EPHYS_KG_ID = "e7f5f6a2-f549-4169-997a-55423ef04628"
EPHYS_DOI = "10.25493/BY0J-9P9"
EPHYS_ID = "by0j-9p9"            # the registry's name for it (ebrains-by0j-9p9)
EPHYS_VERSION = "v1"
# EBRAINS:9WBS-PK4, "NLG3KO mice exhibit deficits in social behavior", version v1.
BEHAVIOR_KG_ID = "8f64dbb4-6ced-4883-a97b-e64cd8eb3aa5"
BEHAVIOR_DOI = "10.25493/9WBS-PK4"
BEHAVIOR_ID = "9wbs-pk4"         # the registry's name for it (ebrains-9wbs-pk4)
BEHAVIOR_VERSION = "v1"

# Only these two folders belong to the paper (the data descriptor, DataDescriptor.pdf: "Dataset from
# folder 1 and 2 have already been published in the following paper"; the R451C folders are unpublished).
GENOTYPE_FOLDERS = {"NLG3 KO controls": "control", "NLG3 KO": "KO"}

FS = 10_000            # [paper] "Raw LFPs data were sampled at 10 kHz"
BAND_FS = 1_000        # [assumption] bands (up to 120 Hz) are extracted at 1 kHz after anti-alias decimation, where the
                       # paper decomposes the 10 kHz signal; the IMF ladder depends on the rate, so rate_check compares
                       # the first 10 s decomposed whole at 10 kHz with the same 10 s at 1 kHz
BANDS = {"theta": (5, 14), "low_gamma": (25, 55), "high_gamma": (56, 120)}  # [paper] Unsupervised Decomposition

# Spike-triggered average [paper] Spike-Triggered Average LFP Analysis: "high-passed version ... (cut
# frequency was set at 500 Hz). The threshold was set at 5 times the standard deviation of this signal ...
# cut 1 s time segment around the occurrence of each spike using a band-pass-filtered LFP signal (cut
# frequencies were set at 0.2 and 50 Hz). Experiments where multi-unit-activity were either absent or very
# sparse (below 1 Hz) were excluded". The window -1 to +1 s is the Results' ("time window (-1, +1 s)").
STA_HP = 500
STA_SD = 5
STA_LFP = (0.2, 50)
STA_MIN_RATE = 1.0
STA_HALF = 1.0
FILTER_ORDER = 3       # [assumption] the criterion leaves filter type and order open; zero-phase Butterworth of order 3
DEAD_MS = 1.0          # [standard] one event per threshold crossing, at least 1 ms apart

# Spike extraction for Figure 4 [paper] Spike Time Extraction: wave_clus "filters raw signals using
# band-pass filter in the range 300 to 4,500 Hz. Spike detection threshold was set at 5 standard deviations."
# [criterion] the noise SD is wave_clus's median(|x|)/0.6745. From wave_clus's own code (github.com/csn-le/
# wave_clus at commit 3cbc9e7, set_parameters.m and amp_detect.m): the elliptic band-pass ellip(4, 0.1, 40) (0.1 dB ripple,
# 40 dB stop band) applied forwards and backwards, a 1.5 ms dead time, and detection of positive threshold
# crossings by default ('pos'); 'neg' and 'both' are run as readings, as the paper does not say.
WC_BAND = (300, 4500)
WC_SD = 5
WC_REF_MS = 1.5
# wave_clus's artifact ceiling (amp_detect.m): an event is dropped when the filtered signal reaches stdmax (50) noise
# SDs within w_pre (20) samples before and w_post (44) samples after it.
WC_SDMAX = 50
WC_PRE, WC_POST = 20, 44

# CEEMDAN [criterion]: "standard values used, 100 realizations and noise 0.2 SD". Run here with fewer
# realizations on 5 s segments, as 100 on whole files does not fit the run (see the record's deviations).
CEEMDAN_EPS = 0.2
SEGMENT_S = 5


def list_files(kg_id, tries=8):
    """Every object the data proxy lists for a dataset version: name and size (retried as read_bytes is)."""
    for attempt in range(tries):
        try:
            r = requests.get(f"{PROXY}/{kg_id}?limit=500", timeout=60)
            r.raise_for_status()
            return [(o["name"], o["bytes"]) for o in r.json()["objects"]]
        except requests.RequestException:
            if attempt == tries - 1:
                raise
            time.sleep(10 * (attempt + 1))


def read_bytes(kg_id, name, nbytes=None, tries=8):
    """Stream a file, or its first nbytes, into memory.

    The proxy sometimes fails a request (on 2026-12-15 one file was reported missing once and read the next
    time; on 2026-12-16 one was reported missing four times in a row), so a failed read is tried again, up to
    `tries` times over about five minutes, before the error is raised.
    """
    for attempt in range(tries):
        try:
            with fsspec.open(f"{PROXY}/{kg_id}/{urllib.parse.quote(name)}", "rb") as f:
                return f.read() if nbytes is None else f.read(nbytes)
        except (FileNotFoundError, OSError):
            if attempt == tries - 1:
                raise
            time.sleep(10 * (attempt + 1))


def ephys_files():
    """The paper's .abf files (NLG3 KO and its controls) with genotype, region and animal key."""
    out = []
    for name, size in list_files(EPHYS_KG_ID):
        folder, _, base = name.partition("/")
        if folder not in GENOTYPE_FOLDERS or not base.endswith(".abf"):
            continue
        region = "CA2" if "CA2" in base else "CA3" if "CA3" in base else "?"
        # The descriptor: "Each file name contains date and region ... Each date is a separate animal."
        # The date code is the first five characters (YYMDD with month as digit or letter).
        out.append({"path": name, "genotype": GENOTYPE_FOLDERS[folder], "region": region,
                    "date": base[:5], "animal": f"{GENOTYPE_FOLDERS[folder]}-{base[:5]}", "bytes": size})
    return out


def load_abf(path):
    """Read an ABF file from the proxy into memory and return its first channel and header.

    pyabf opens files by path; the bytes are put in an anonymous in-memory file (memfd), not on disk.
    """
    data = read_bytes(EPHYS_KG_ID, path)
    fd = os.memfd_create("abf")
    try:
        os.write(fd, data)
        abf = pyabf.ABF(f"/proc/self/fd/{fd}")
        abf.setSweep(0, channel=0)
        x = abf.sweepY.astype(np.float64)
        info = {"fs": abf.sampleRate, "sweeps": abf.sweepCount, "channels": abf.channelCount,
                "names": list(abf.adcNames), "units": list(abf.adcUnits), "start": str(abf.abfDateTime)[:19],
                "protocol": abf.protocol, "comments": list(abf.tagComments), "duration_s": len(x) / abf.sampleRate}
    finally:
        os.close(fd)
    return x, info


def _sos(kind, f, fs):
    return signal.butter(FILTER_ORDER, f, kind, fs=fs, output="sos")


def threshold_events(y, thr, polarity, fs, dead_ms):
    """Sample indices where y crosses the threshold, one per crossing, at least dead_ms apart."""
    if polarity == "neg":
        above = y < -thr
    elif polarity == "pos":
        above = y > thr
    else:
        above = np.abs(y) > thr
    onsets = np.flatnonzero(above[1:] & ~above[:-1]) + 1
    if len(onsets) == 0:
        return onsets
    keep = [onsets[0]]
    dead = int(dead_ms * fs / 1000)
    for i in onsets[1:]:
        if i - keep[-1] >= dead:
            keep.append(i)
    return np.asarray(keep)


def sta(x, fs=FS, polarity="neg"):
    """Spike-triggered average LFP of one recording (paper, Spike-Triggered Average LFP Analysis).

    Returns the MUA rate, the number of spikes used, the STA (-1 to +1 s) and its mean over 0 to 250 ms
    and -250 to 0 ms after the spike (Results, Figure 2D legend).
    """
    hp = signal.sosfiltfilt(_sos("highpass", STA_HP, fs), x)
    thr = STA_SD * hp.std()
    spikes = threshold_events(hp, thr, polarity, fs, DEAD_MS)
    rate = len(spikes) / (len(x) / fs)
    lfp = signal.sosfiltfilt(_sos("bandpass", STA_LFP, fs), x)
    half = int(STA_HALF * fs)
    ok = spikes[(spikes >= half) & (spikes < len(x) - half)]
    if len(ok) == 0:
        return {"rate": rate, "n": 0, "sta": None, "post": np.nan, "pre": np.nan}
    seg = np.stack([lfp[i - half:i + half] for i in ok])
    curve = seg.mean(0)
    q = int(0.25 * fs)
    return {"rate": rate, "n": len(ok), "sta": curve, "post": curve[half:half + q].mean(),
            "pre": curve[half - q:half].mean()}


def wave_clus_spikes(x, fs=FS, polarity="neg"):
    """Spike times (samples) as wave_clus detects them: band-pass 300 to 4500 Hz, threshold 5 noise SDs."""
    y = signal.sosfiltfilt(signal.ellip(4, 0.1, 40, WC_BAND, "bandpass", fs=fs, output="sos"), x)
    noise = np.median(np.abs(y)) / 0.6745
    ev = threshold_events(y, WC_SD * noise, polarity, fs, WC_REF_MS)
    ev = ev[(ev >= WC_PRE) & (ev < len(y) - WC_POST)]
    peak = np.array([np.abs(y[i - WC_PRE:i + WC_POST + 1]).max() for i in ev])
    return ev[peak < WC_SDMAX * noise] if len(ev) else ev


def decimate(x):
    """Anti-aliased decimation from 10 kHz to 1 kHz (zero-phase FIR) [standard]."""
    return signal.decimate(x, FS // BAND_FS, ftype="fir", zero_phase=True)


def mean_inst_freq(imf, fs=BAND_FS):
    """Mean instantaneous frequency of an IMF, from the phase of its analytic signal."""
    phase = np.unwrap(np.angle(signal.hilbert(imf)))
    return np.mean(np.diff(phase)) * fs / (2 * np.pi)


def segment_bands(args):
    """Decompose one segment and sum its IMFs into bands by mean instantaneous frequency.

    args = (segment, method, trials, seed[, fs]). method is "ceemdan", "eemd" or "emd".
    """
    seg, method, trials, seed, *rest = args
    fs = rest[0] if rest else BAND_FS
    from PyEMD import CEEMDAN, EEMD, EMD
    if method == "ceemdan":
        dec = CEEMDAN(trials=trials, epsilon=CEEMDAN_EPS, parallel=False)
        dec.noise_seed(seed)
        imfs = dec.ceemdan(seg)
    elif method == "eemd":
        dec = EEMD(trials=trials, noise_width=CEEMDAN_EPS, parallel=False)
        dec.noise_seed(seed)
        imfs = dec.eemd(seg)
    else:
        imfs = EMD().emd(seg)
    out = np.zeros((len(BANDS), len(seg)), dtype=np.float32)
    freqs = [mean_inst_freq(m, fs) for m in imfs]
    for k, (lo, hi) in enumerate(BANDS.values()):
        for m, f in zip(imfs, freqs):
            if lo <= f <= hi:
                out[k] += m
    return out, freqs


def segments(x1k, seconds=SEGMENT_S):
    n = int(seconds * BAND_FS)
    return [x1k[i:i + n] for i in range(0, len(x1k) - n + 1, n)]


def band_signals(x1k, pool, method="ceemdan", trials=20, seed=0, max_s=None):
    """Band signals (3 x samples, 1 kHz) of a recording, decomposed segment by segment."""
    segs = segments(x1k if max_s is None else x1k[:int(max_s * BAND_FS)])
    res = pool.map(segment_bands, [(s, method, trials, seed + i) for i, s in enumerate(segs)])
    return np.concatenate([r[0] for r in res], axis=1), [r[1] for r in res]


def relative_power(bands, raw_var, raw_fs=FS):
    """Relative power of each band under the criterion's readings (fig3b-ca2-gamma-power-reduced).

    (a) band centred, divided by the raw LFP SD, squared, summed and divided by the length in samples
        (paper, Average Relative Power: "z-score of individual bands, with standard deviation of raw LFP
        ... square of relative amplitude and dividing it by the length of the signal");
    (b) as (a), with the length in seconds of the raw 10 kHz signal (= (a) times 10,000);
    (c) the mean square of the band in the file's units (mV2 where the file says mV).
    """
    c = bands - bands.mean(1, keepdims=True)
    a = (c ** 2).mean(1) / raw_var
    return {"a": a, "b": a * raw_fs, "c": (c ** 2).mean(1)}


def welch_relative_power(x, fs=FS):
    """(d) band power of the Welch spectrum over total power (paper, PSD Analysis: Hanning 2048, 50% overlap)."""
    f, p = signal.welch(x - x.mean(), fs=fs, window="hann", nperseg=2048, noverlap=1024)
    return np.array([p[(f >= lo) & (f <= hi)].sum() / p.sum() for lo, hi in BANDS.values()])


def occurrence(bands, fs=BAND_FS):
    """Band occurrence frequency (paper, Band Occurrence Frequency) under the criterion's two readings.

    (a) peaks of the z-scored band above 2; (b) peaks of the z-scored band inside excursions of its Hilbert
    envelope above 2; and, as a variant the criterion does not name, (c) peaks and troughs whose absolute
    value exceeds 2. Each count is divided by the duration in seconds.
    """
    dur = bands.shape[1] / fs
    out = {"a": [], "b": [], "c": []}
    for b in bands:
        z = stats.zscore(b)
        peaks, _ = signal.find_peaks(z)
        out["a"].append(np.sum(z[peaks] > 2) / dur)
        env = np.abs(signal.hilbert(z))
        out["b"].append(np.sum(env[peaks] > 2) / dur)
        troughs, _ = signal.find_peaks(-z)
        out["c"].append((np.sum(z[peaks] > 2) + np.sum(z[troughs] < -2)) / dur)
    return {k: np.array(v) for k, v in out.items()}


def prespike_power(bands, x1k, spikes_10k, raw_var, fs=BAND_FS):
    """Relative power per 100 ms bin in the 1 s before and after each spike (paper, Power During Spikes).

    Returns arrays (spikes x bands x 20 bins; bins 0..9 are -1.0 to 0 s, 10..19 are 0 to +1 s) under the
    criterion's normalizations: (i) by the variance of the whole raw recording, the bands centred on the
    recording's mean; (ii) by the variance of the raw (1 kHz) LFP within the bin, the band centred in the bin.
    Spikes within 1 s of either end are left out.
    """
    t = (np.asarray(spikes_10k) * fs) // FS
    t = t[(t >= fs) & (t < bands.shape[1] - fs)]
    nb = fs // 10
    c = bands - bands.mean(1, keepdims=True)
    idx = t[:, None] + np.arange(-fs, fs)[None, :]                     # spikes x 2000
    seg = c[:, idx].reshape(c.shape[0], len(t), 20, nb)                # bands x spikes x bins x samples
    raw = x1k[idx].reshape(len(t), 20, nb)
    p_i = (seg ** 2).mean(-1) / raw_var
    segc = seg - seg.mean(-1, keepdims=True)
    p_ii = (segc ** 2).mean(-1) / raw.var(-1)[None]
    return np.transpose(p_i, (1, 0, 2)), np.transpose(p_ii, (1, 0, 2)), len(t)


POLARITIES = ("pos", "neg", "abs")


def process_file(f, pool, seed, trials=20, check_s=10, check_seeds=(1000, 2000, 3000, 4000), check_trials=100):
    """Everything the Figure 2 to 4 claims need from one recording, reduced to small arrays.

    seed is the claim's seed for the CEEMDAN noise (segment i uses seed + i). The first check_s seconds
    are also decomposed under the four further seeds, with check_trials realizations, with EEMD, and
    with plain EMD, to show how much those choices move the result.
    """
    x, info = load_abf(f["path"])
    raw_var = x.var()
    out = dict(f, **info, raw_sd=np.sqrt(raw_var), raw_mean=x.mean())
    out["sta"] = {p: sta(x, polarity=p) for p in ("neg", "abs")}
    out["welch"] = welch_relative_power(x)
    x1k = decimate(x)
    bands, freqs = band_signals(x1k, pool, "ceemdan", trials, seed)
    out["imf_freqs"] = freqs
    out["relpow"] = relative_power(bands, raw_var)
    out["occ"] = occurrence(bands)
    out["spikes"], out["prespike"] = {}, {}
    for p in POLARITIES:
        sp = wave_clus_spikes(x, polarity=p)
        out["spikes"][p] = len(sp)
        p_i, p_ii, n = prespike_power(bands, x1k, sp, raw_var)
        out["prespike"][p] = (p_i.astype(np.float32), p_ii.astype(np.float32), n)
    emd_bands, _ = band_signals(x1k, pool, "emd")
    out["relpow_emd"] = relative_power(emd_bands, raw_var)
    out["occ_emd"] = occurrence(emd_bands)
    # The check on the first check_s seconds: the claim's seed and four more, 100 realizations, EEMD.
    n = check_s * BAND_FS
    out["check"] = {"seed+0": relative_power(bands[:, :n], raw_var)["a"]}
    # All check decompositions in one map, so that the pool's workers stay busy (segment i uses seed + i, as in
    # band_signals).
    variants = ([(f"seed+{s}", "ceemdan", trials, seed + s) for s in check_seeds]
                + [(f"trials={check_trials}", "ceemdan", check_trials, seed), ("eemd", "eemd", trials, seed)])
    segs = segments(x1k[:n])
    done = pool.map(segment_bands, [(sg, m, t, sd + i) for _, m, t, sd in variants for i, sg in enumerate(segs)])
    for j, (name, *_) in enumerate(variants):
        b = np.concatenate([done[j * len(segs) + i][0] for i in range(len(segs))], axis=1)
        out["check"][name] = relative_power(b, raw_var)["a"]
    return out


def szv_header(name, nbytes=4096):
    """The first bytes of an ANY-maze .szv video, and whether any known video container signature is in them."""
    b = read_bytes(BEHAVIOR_KG_ID, name, nbytes)
    signatures = {"AVI (RIFF)": b"RIFF", "MP4/MOV (ftyp)": b"ftyp", "Matroska": b"\x1aE\xdf\xa3",
                  "JPEG": b"\xff\xd8\xff", "MPEG-1/2": b"\x00\x00\x01\xb3", "H.264 NAL": b"\x00\x00\x00\x01\x67"}
    return b, {k: (v in b) for k, v in signatures.items()}


def band_freqs(freqs):
    """Mean of the mean instantaneous frequencies of the IMFs assigned to each band (one list of IMF frequencies
    per segment), and the number of IMFs per band per segment."""
    out = {}
    for b, (lo, hi) in BANDS.items():
        f = [v for seg in freqs for v in seg if lo <= v <= hi]
        out[b] = (np.mean(f) if f else np.nan, len(f) / len(freqs))
    return out


def rate_check(args, rate_s=5, segment_s=10, trials=20):
    """Two checks of the main analysis's choices, with the same seed and number of realizations.

    Rate: the first rate_s seconds (one 5 s segment) decomposed at 10 kHz, the paper's rate, and at 1 kHz as in
    the main analysis. Segmenting: the first segment_s seconds at 1 kHz decomposed whole and in 5 s segments (the
    main analysis). Each gives relative power (reading a, by the whole file's raw variance), occurrence (readings
    a and b) and the band IMF frequencies. The 10 kHz band signals are decimated to 1 kHz before power and
    occurrence, so that only the decomposition differs. Runs in a worker process: args = (file, seed).
    """
    f, seed = args
    x, _ = load_abf(f["path"])
    raw_var = x.var()
    x1k = decimate(x)
    segs = [segment_bands((s, "ceemdan", trials, seed + i)) for i, s in enumerate(segments(x1k[:segment_s * BAND_FS]))]
    runs = {"rate: 10 kHz": segment_bands((x[:rate_s * FS], "ceemdan", trials, seed, FS)),
            "rate: 1 kHz": segs[0],
            "segmenting: whole": segment_bands((x1k[:segment_s * BAND_FS], "ceemdan", trials, seed)),
            "segmenting: 5 s segments": (np.concatenate([r[0] for r in segs], axis=1), [r[1] for r in segs])}
    out = {"path": f["path"]}
    for k, (bands, freqs) in runs.items():
        if k == "rate: 10 kHz":
            bands = np.stack([decimate(b.astype(np.float64)) for b in bands])
        freqs = freqs if isinstance(freqs[0], list) else [freqs]
        occ = occurrence(bands)
        out[k] = {"power": relative_power(bands, raw_var)["a"], "occ_a": occ["a"], "occ_b": occ["b"],
                  "freqs": band_freqs(freqs)}
    return out
