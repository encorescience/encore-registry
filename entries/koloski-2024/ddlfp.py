"""Loading and measures for the temporal discounting recordings of dandiset 000952.

Koloski et al. (2024), Cortico-striatal beta oscillations as a reward-related signal,
doi:10.3758/s13415-024-01208-6.

Each NWB file is one session of one rat. It holds a series of event codes with timestamps and, for
most sessions, a 35-column LFP series given by a start time and a rate of 1000 Hz. The files describe
neither the codes nor the columns. Files are streamed at the pinned version. The LFP is stored
uncompressed and contiguous, so it is read in blocks of samples by range
requests. Nothing is written to disk.

Where the choices come from ("N1" to "N9" are the method notes at the head of
claims/koloski-2024.yaml; "code" is https://github.com/mfrancoeur648/delay-discounting-with-LFP at
commit 23d24b8d4815e89127f8871bc466223c48b9b0f6):

- Event codes: getmarkers_DD2.m. 12 and 14 are the lights of ports 2 and 4 (trial start), 102, 103 and
  104 are entries into ports 2, 3 and 4, 3 is reward onset. In the files a trial that lights one port
  only (12 or 14 alone) is a forced-choice trial; six open almost every block, as the Methods say.
- Choice: the first of ports 2 and 4 entered after trial start (N1). Reading "a" uses the free-choice
  trials (both lights). Reading "b" starts at the 5th event 12, as getmarkers_DD2.m does. The variant
  "any2" calls a trial small when port 2 was entered at all (DD_FTgranger.m).
- Electrodes: evec in DDrewL_ExcelExtraction_v2.m (N2), channel numbers from 1. The list `elecs` in
  DD_FTgranger.m, which names all 32 channels in order, gives the 12 sites the same numbers.
- Epoch -3000 to 4000 ms around reward; trials whose mean over time and the 32 channels lies more than 4
  SD from the mean over the session's trials are dropped; the median over the 32 channels is subtracted
  at each time point (N3; Methods, "Artifact removal", "Median reference").
- Morlet wavelets as newtimef makes them with cycles [2 0.7] and frequencies 2 to 150 Hz (N4): cycles rise
  linearly from 2 at 2 Hz to 2 * 150 / 2 * (1 - 0.7) = 45 at 150 Hz, and the Gaussian has an SD in time of
  cycles / (2 pi f). The 139 frequencies are the Methods' ("200 x 139 x 32"). The 200 time points run over
  the part of the epoch where the longest wavelet (3.5 SD either side, newtimef's default support)
  fits, -2443 to 3443 ms. With these, points 84 to 117 are 0 to 1000 ms, as in the code.
- Clock of the LFP. The files give the LFP a start time and a rate of 1000 Hz and no timestamps. Recordings
  whose length is not a whole number of 300-sample blocks have lost samples (shown in the notebook), so
  later events point at the wrong samples. `track_clock` finds the shift from the burst of high-frequency
  activity that follows each port entry by about 0.16 s. This is the attempt's own check, not the paper's.
  Its settings (300 s windows every 100 s, at least 20 entries, a peak of 8 robust SD, a shift accepted when at
  least 4 windows in a row agree) are standard choices for a detector, and the claims are also run on
  the files' own clock ("file").
- Frozen signal: epochs in which the median channel does not change for 100 samples or more in total are
  dropped, as the recording dropped out there (own check).
- Sessions with 10 epochs or fewer are left out (N7, ERSP_DD2.m).
- Trial numbers (own check). The average over trials has less noise in its baseline when it holds more trials,
  so the z-score of N5 grows with their number. `matched_table` gives the power with the same number of trials for
  both choices of a session ("matched"), and with 10 trials of each choice in every session ("ten"). Each value is
  the mean over 20 random subsets, a standard choice.
- wPLI: 0 to 1000 ms, three dpss tapers for 2 Hz smoothing, debiased estimator over trials (N8).
"""

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import re
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
import scipy.fft
import scipy.signal
import scipy.signal.windows
from scipy.ndimage import uniform_filter1d

DANDISET, VERSION = "000952", "0.240731.1609"
API = f"https://api.dandiarchive.org/api/dandisets/{DANDISET}/versions/{VERSION}"

DELAYS = [0.5, 1, 2, 5, 10, 20]
SITES = ["M2", "A32D", "A32V", "vOFC", "LFC", "ALM", "lOFC", "Ains", "VMS", "NAcC", "NAcS", "BLA"]
CHANNELS = [28, 27, 26, 25, 31, 32, 29, 30, 6, 5, 1, 20]  # evec in the code, counted from 1
LOFC = SITES.index("lOFC")
PAIRS = [(i, j) for i in range(12) for j in range(i + 1, 12)]

FS = 1000
PRE, POST = 3000, 4000
FREQS = np.linspace(2, 150, 139)
CYCLES = np.linspace(2, 45, 139)
SD_F = FREQS / CYCLES  # SD of each wavelet in frequency, Hz
EDGE = 3.5 * 1000 / (2 * np.pi * SD_F[0])
TIMES = np.linspace(-PRE + EDGE, POST - EDGE, 200)
BETA_WIDE = np.flatnonzero((FREQS >= 13) & (FREQS <= 30))  # kept for all 12 electrodes
WPLI_HZ = np.arange(13, 31)
READINGS = ("a", "b", "any2")
MIN_EPOCHS = 10


def list_assets():
    """Path, S3 address and size of every file of the pinned version."""
    out, url = [], f"{API}/assets/?page_size=200&metadata=true"
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        page = r.json()
        for a in page["results"]:
            s3 = next(u for u in a["metadata"]["contentUrl"] if "s3.amazonaws.com" in u)
            out.append({"path": a["path"], "url": s3, "size": a["size"]})
        url = page["next"]
    return sorted(out, key=lambda a: a["path"])


def _retry(fn, tries=5):
    for k in range(tries):
        try:
            return fn()
        except (requests.RequestException, OSError):
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def read_session(asset):
    """Events and metadata of one file, and where its LFP lies in the file (no LFP is read)."""

    def read():
        with h5py.File(remfile.File(asset["url"]), "r") as f:
            s = {"path": asset["path"], "url": asset["url"], "rat": "R" + asset["path"][4:7],
                 "date": re.search(r"ses-(\d+)", asset["path"]).group(1),
                 "subject_id": f["general/subject/subject_id"][()].decode(),
                 "description": f["session_description"][()].decode(),
                 "has_electrodes": "extracellular_ephys" in f["general"],
                 "t": None, "code": None, "lfp": None}
            for name, series in f["acquisition"].items():
                data = series["data"]
                if "timestamps" in series:
                    s["event_series"] = name
                    s["t"] = series["timestamps"][()]
                    s["code"] = data[()].ravel().astype(int)
                else:
                    s["lfp"] = {"name": name, "n": data.shape[0], "columns": data.shape[1],
                                "unit": data.attrs["unit"], "start": float(series["starting_time"][()]),
                                "rate": float(series["starting_time"].attrs["rate"]),
                                "offset": data.id.get_offset(), "contiguous": data.chunks is None}
            return s

    return _retry(read)


def read_all_events(assets, workers=16):
    """read_session for every file. Processes, as h5py lets one thread read at a time."""
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(read_session, assets, chunksize=4))


def _first(codes, times, wanted):
    k = np.flatnonzero(np.isin(codes, wanted))
    return (codes[k[0]], times[k[0]]) if len(k) else (0, np.nan)


def trials(session, reading="a"):
    """Trials of a session: start, lights, choice (2, 4 or 0), response and reward times.

    Reading "a" gives a trial per light onset, and `free` marks those with both lights. Reading "b"
    gives one per event 12, from the 5th on, all marked free. `any2` is the choice by the rule of
    DD_FTgranger.m.
    """
    t, code = session["t"], session["code"]
    if t is None:
        return []
    if reading == "b":
        starts = [(i, {12}) for i in np.flatnonzero(code == 12)]
        skip = 4
    else:
        starts, skip = [], 0
        for i in np.flatnonzero((code == 12) | (code == 14)):
            if starts and t[i] - t[starts[-1][0]] < 0.05:
                starts[-1][1].add(int(code[i]))
            else:
                starts.append((i, {int(code[i])}))
    out = []
    for k, (i, lights) in enumerate(starts):
        if k < skip:
            continue
        end = starts[k + 1][0] if k + 1 < len(starts) else len(t)
        c, tt = code[i:end], t[i:end]
        port, response = _first(c, tt, [102, 104])
        _, reward = _first(c, tt, [3])
        out.append({"start": t[i], "lights": "".join(sorted(str(x) for x in lights)),
                    "free": reading == "b" or len(lights) == 2,
                    "choice": int(port) - 100 if port else 0, "response": response, "reward": reward,
                    "any2": 2 if (c == 102).any() else 4 if (c == 104).any() else 0})
    return out


def measured_delay(session):
    """Delay of the large reward: response to reward on free large choices, to the nearest delay.

    Returns the delay (nan when none was delivered), and the share of those trials within 0.1 s of it
    (the files show 0.53 s where the paper says 0.5).
    """
    d = np.array([x["reward"] - x["response"] for x in trials(session) if x["free"] and x["choice"] == 4])
    d = d[np.isfinite(d)]
    if not len(d):
        return np.nan, np.nan
    delay = min(DELAYS, key=lambda v: abs(v - np.median(d)))
    return delay, float(np.mean(np.abs(d - delay) < 0.1))


# --- LFP -----------------------------------------------------------------------------------------

_http = None


def _session():
    global _http
    if _http is None:
        _http = requests.Session()
        _http.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=32))
    return _http


def _read_samples(session, a, b):
    lfp = session["lfp"]
    width = 4 * lfp["columns"]

    def get():
        r = _session().get(session["url"], timeout=60, headers={
            "Range": f"bytes={lfp['offset'] + a * width}-{lfp['offset'] + b * width - 1}"})
        r.raise_for_status()
        if len(r.content) != (b - a) * width:
            raise OSError("short read")
        return np.frombuffer(r.content, "<f4").reshape(b - a, lfp["columns"])

    return _retry(get)


def read_lfp(session, threads=12, block=60000):
    """The whole LFP series of a session, streamed in blocks: (samples, columns)."""
    n = session["lfp"]["n"]
    x = np.empty((n, session["lfp"]["columns"]), np.float32)

    def fill(a):
        x[a:a + block] = _read_samples(session, a, min(n, a + block))

    with ThreadPoolExecutor(threads) as pool:
        list(pool.map(fill, range(0, n, block)))
    return x


def activity(x):
    """Per 10 ms: sample-to-sample change, as the median and mean over the 32 channels (after removing
    their common change) and summed over the last three columns; and the number of frozen samples."""
    m = len(x) // 10
    out = np.zeros((m, 4), np.float32)
    for a in range(0, m, 30000):
        b = min(m, a + 30000)
        d = np.diff(x[max(a * 10 - 1, 0):b * 10], axis=0)
        if a == 0:
            d = np.concatenate([d[:1], d])
        ch = d[:, :32]
        frozen = np.median(np.abs(ch), axis=1) == 0
        rel = np.abs(ch - np.median(ch, axis=1, keepdims=True))
        parts = [np.median(rel, axis=1), rel.mean(axis=1), np.abs(d[:, 32:]).sum(axis=1)]
        out[a:b] = np.c_[tuple(v.reshape(-1, 10).mean(1) for v in parts) + (frozen.reshape(-1, 10).sum(1),)]
    return out


WINDOW, STEP = 300, 100  # seconds
MIN_ENTRIES, MIN_PEAK, MIN_WINDOWS = 20, 8.0, 4


def _standardize(q):
    q = np.log(q + 1e-6)
    q = q - uniform_filter1d(q, 101)
    s = 1.4826 * np.median(np.abs(q))
    return np.clip(q / s, -5, 5) if s > 0 else np.zeros_like(q)


def _lag_peaks(entries, signals):
    """For each window of the session, the lags (s) at which activity follows the port entries.

    `entries` are times on the file's LFP clock. All lags are tried that keep the window's entries
    inside the recording, back to 25 min and forward to 0.6 s.
    """
    x = [_standardize(q) for q in signals]
    n = len(x[0])
    entries = entries[entries >= 0]
    rows = []
    for a in np.arange(0, entries.max() if len(entries) else 0, STEP):
        e = np.round(entries[(entries >= a) & (entries < a + WINDOW)] * 100).astype(int)
        if len(e) < MIN_ENTRIES:
            continue
        low, high = max(-e.min(), -150000), min(60, n - 1 - e.max())
        if high - low < 50:
            continue
        train = np.zeros(e.max() - e.min() + 1)
        np.add.at(train, e - e.min(), 1)
        train = np.minimum(train, 2)
        z = np.zeros(high - low + 1)
        for q in x:
            c = scipy.signal.fftconvolve(q[e.min() + low:e.max() + high + 1], train[::-1], "valid")
            c = c - np.median(c)
            s = 1.4826 * np.median(np.abs(c))
            z += c / s if s > 0 else 0
        z = z / (1.4826 * np.median(np.abs(z - np.median(z))) + 1e-9)
        peaks = []
        for _ in range(4):
            k = int(z.argmax())
            if z[k] < MIN_PEAK:
                break
            peaks.append(((low + k) / 100, float(z[k])))
            z[max(0, k - 30):k + 31] = -np.inf
        rows.append((a + WINDOW / 2, peaks))
    return rows


def track_clock(session, act):
    """Shift between the event clock and the LFP samples over a session.

    Samples can only be lost, so the lag of the activity after a port entry may stay (within 0.06 s) or fall. The
    best such path through the windows' peaks is kept, and stretches of at least 4 windows that agree
    are its segments, cut 50 s inside their first and last window centres unless these are the session's own
    first and last. Returns {"segments": [(from, to, shift, windows)], "windows", "first_lag", "last_lag"},
    where shift is in seconds, relative to the 0.16 s that activity follows an entry by at the start.
    """
    t = session["t"][np.isin(session["code"], [102, 103, 104])] - session["lfp"]["start"]
    rows = _lag_peaks(t, [act[:, 0], act[:, 1], act[:, 2]])
    paths = [(0.0, None, ())]
    for i, (_, peaks) in enumerate(rows):
        grown = []
        for lag, z in peaks:
            options = []
            for score, last, chosen in paths:
                if last is None:
                    cost = 0 if -0.15 < lag < 0.35 else 6
                elif abs(lag - last) <= 0.06:
                    cost = 0
                elif lag < last:
                    cost = 6
                else:
                    continue
                options.append((score + min(z, 30) - 5 - cost, lag, chosen + ((i, lag),)))
            if options:
                grown.append(max(options, key=lambda p: p[0]))
        paths = sorted(paths + grown, key=lambda p: -p[0])[:200]
    groups = []
    for i, lag in paths[0][2]:
        if groups and abs(groups[-1][-1][1] - lag) <= 0.06:
            groups[-1].append((i, lag))
        else:
            groups.append([(i, lag)])
    segments, lags = [], []
    for g in groups:
        if len(g) < MIN_WINDOWS:
            continue
        start = 0.0 if g[0][0] == 0 else rows[g[0][0]][0] + STEP / 2
        end = np.inf if g[-1][0] == len(rows) - 1 else rows[g[-1][0]][0] - STEP / 2
        shift = np.median([v for _, v in g]) - 0.16
        segments.append((start, end, 0.0 if abs(shift) < 0.3 else float(g[0][1] - 0.16), len(g)))
        lags += [v for _, v in g]
    return {"segments": segments, "windows": len(rows), "first_lag": lags[0] if lags else np.nan,
            "last_lag": lags[-1] if lags else np.nan}


def place(session, clock, times):
    """LFP time (s from its start) of each event time under the tracked clock; nan where not established.

    A recording of whole blocks with no accepted shift keeps the file's clock throughout. In any other, only
    events inside an established segment are placed, moved by its shift.
    """
    at = np.asarray(times) - session["lfp"]["start"]
    if session["lfp"]["n"] % 300 == 0 and all(s[2] == 0 for s in clock["segments"]):
        return at
    out = np.full(len(at), np.nan)
    for start, end, shift, _ in clock["segments"]:
        inside = (at >= start) & (at < end)
        out[inside] = at[inside] + shift
    return out


def cut(x, act, at):
    """Epochs around the LFP times `at`: the array, and per event "ok", "outside" or "frozen"."""
    k = np.round(np.where(np.isfinite(at), at, -1e6) * FS).astype(int)
    status = np.where(np.isfinite(at), "ok", "unplaced").astype(object)
    status[(status == "ok") & ((k - PRE < 0) | (k + POST + 1 > len(x)))] = "outside"
    frozen = np.concatenate([[0], np.cumsum(act[:, 3])])
    for i in np.flatnonzero(status == "ok"):
        a, b = (k[i] - PRE) // 10, min((k[i] + POST) // 10, len(act))
        if frozen[b] - frozen[a] >= 100:
            status[i] = "frozen"
    use = np.flatnonzero(status == "ok")
    out = np.empty((len(use), PRE + POST + 1, x.shape[1]), np.float32)
    for j, i in enumerate(use):
        out[j] = x[k[i] - PRE:k[i] + POST + 1]
    return out, status


def clean(x):
    """Artifact rule and median reference (N3). Returns 32-channel epochs and the mask of kept trials."""
    x = x[:, :, :32]
    value = x.mean(axis=(1, 2), dtype=np.float64)
    keep = np.abs(value - value.mean()) <= 4 * value.std(ddof=1) if len(value) > 1 else np.ones(len(value), bool)
    x = x[keep]
    return x - np.median(x, axis=2, keepdims=True), keep


_N, _M = 8192, 512  # padded length, and length of the decimated inverse transform (16 ms steps)


def amplitude(x, freq_index):
    """Analytic amplitude of signals (n, 7001) at FREQS[freq_index], sampled at TIMES: (n, f, 200).

    The product of the spectrum with a wavelet's Gaussian is narrow, so its inverse transform is taken
    on 512 points (62.5 Hz wide, at least 18 SD of the widest wavelet), and the envelope, whose SD in time is
    47 ms or more, is read at TIMES by linear interpolation.
    """
    x = x - x.mean(axis=1, keepdims=True)
    spectrum = scipy.fft.fft(x.astype(np.complex64), _N, axis=1)
    out = np.empty((len(x), len(freq_index), len(TIMES)), np.float32)
    grid = np.arange(_M) * _N / _M * 1000 / FS - PRE
    j = np.searchsorted(grid, TIMES) - 1
    w = ((TIMES - grid[j]) / (grid[1] - grid[0])).astype(np.float32)
    for k, fi in enumerate(freq_index):
        centre = int(round(FREQS[fi] * _N / FS))
        bins = np.arange(centre - _M // 2, centre + _M // 2)
        gain = np.exp(-0.5 * ((bins * FS / _N - FREQS[fi]) / SD_F[fi]) ** 2).astype(np.float32)
        y = np.abs(scipy.fft.ifft(spectrum[:, bins % _N] * gain, axis=1)) * (_M / _N)
        out[:, k] = y[:, j] * (1 - w) + y[:, j + 1] * w
    return out


_TAPERS = scipy.signal.windows.dpss(FS, 2, 3)


def imaginary_csd(x):
    """Imaginary cross-spectrum per epoch, averaged over tapers: (epochs, 66 pairs, WPLI_HZ)."""
    x = x - x.mean(axis=2, keepdims=True)
    f = scipy.fft.rfft(x[:, None] * _TAPERS[None, :, None].astype(np.float32), axis=3)[..., WPLI_HZ]
    i, j = np.array(PAIRS).T
    return np.imag(f[:, :, i] * np.conj(f[:, :, j])).mean(axis=1)


def wpli(im):
    """Debiased and plain weighted phase-lag index over epochs, per pair and frequency."""
    total, size, square = im.sum(0), np.abs(im).sum(0), (im ** 2).sum(0)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (total ** 2 - square) / (size ** 2 - square), np.abs(total) / size


SEEDS = (0, 1000, 2000, 3000, 4000)
SCHEMES, SUBSETS, TEN = ("matched", "ten"), 20, 10
BASE_ENDS = (-1500, -2000)  # the second for the 2 s sessions (N5)


def subset_weights(choice, base_seed):
    """Weights that average random subsets of the trials: (scheme, seed, subset, choice 2 or 4, trial).

    "matched" takes as many trials of each choice as the rarer one has, "ten" takes 10 of each. All weights are 0 where a
    choice has too few trials."""
    where = [np.flatnonzero(choice == c) for c in (2, 4)]
    W = np.zeros((len(SCHEMES), len(SEEDS), SUBSETS, 2, len(choice)), np.float32)
    for j, extra in enumerate(SEEDS):
        rng = np.random.default_rng(base_seed + extra)
        for i, m in enumerate((min(map(len, where)), TEN)):
            for c, index in enumerate(where):
                if 0 < m <= len(index):
                    for k in range(SUBSETS):
                        W[i, j, k, c, rng.choice(index, m, replace=False)] = 1 / m
    return W


def subset_z(total):
    """z-score per frequency of averaged amplitude (scheme, seed, subset, choice, f, 200) over the first second of
    reward, averaged over subsets: (scheme, seed, choice, baseline, f)."""
    out = []
    for end in BASE_ENDS:
        base = total[..., (TIMES >= -2500) & (TIMES <= end)]
        with np.errstate(invalid="ignore", divide="ignore"):
            out.append(((total[..., REWARD].mean(-1) - base.mean(-1)) / base.std(-1, ddof=1)).mean(2))
    return np.stack(out, axis=3)


def _measures(raw, rewards, use, base_seed=None):
    """The measures of lfp_measures from epochs `raw` at the event times `rewards`. With `base_seed`, also the power of
    random subsets of trials (see matched_table)."""
    out = {"n_epochs": len(raw), "sets": {}}
    if len(raw) <= MIN_EPOCHS:
        return out
    x, keep = clean(raw)
    out["n_artifact"] = int((~keep).sum())
    rewards = rewards[keep]
    y = x[::4, ::5].reshape(-1, 32)
    out["corr"] = np.corrcoef(y.T).astype(np.float32)
    sites = x[:, :, [c - 1 for c in CHANNELS]].transpose(0, 2, 1)
    out["flat"] = [s for s, e in zip(SITES, range(12)) if sites[:, e, ::50].std() < 1e-3]
    del x, y
    im = imaginary_csd(sites[:, :, PRE:PRE + FS])
    groups = {(reading, choice): np.array([use[r].get(reading) == choice for r in rewards])
              for reading in READINGS for choice in (2, 4)}
    out["sets"] = {g: {"n": int(m.sum())} for g, m in groups.items()}
    for g, m in groups.items():
        if m.sum() >= 2:
            out["sets"][g]["wpli"], out["sets"][g]["wpli_plain"] = wpli(im[m])
        if m.sum():
            for key in ("amp", "db"):
                out["sets"][g][key] = np.empty((12, len(BETA_WIDE), 200), np.float32)
    if base_seed is not None:
        W = subset_weights(np.array([use[r].get("a", 0) for r in rewards]), base_seed)
        out["subsets"] = {}
    for e in range(12):
        index = np.arange(139) if e == LOFC else BETA_WIDE
        total = {g: 0.0 for g in groups}
        log = {g: 0.0 for g in groups}
        subsets = 0.0
        for a in range(0, len(sites), 64):
            amp = amplitude(sites[a:a + 64, e], index)
            with np.errstate(divide="ignore"):
                db = 20 * np.log10(amp)
            if base_seed is not None:
                subsets = subsets + np.tensordot(W[..., a:a + 64], amp, 1)
            for g, m in groups.items():
                total[g] = total[g] + amp[m[a:a + 64]].sum(0, dtype=np.float64)
                log[g] = log[g] + db[m[a:a + 64]].sum(0, dtype=np.float64)
        if base_seed is not None:
            out["subsets"][SITES[e]] = subset_z(subsets).astype(np.float32)
        for g, m in groups.items():
            if not m.sum():
                continue
            s = out["sets"][g]
            for key, value in (("amp", total[g]), ("db", log[g])):
                value = (value / m.sum()).astype(np.float32)
                if e == LOFC:
                    s[key + "_lofc"] = value
                    value = value[BETA_WIDE]
                s[key][e] = value
    return out


def after_entry(act, at):
    """Mean activity 0.1 to 0.3 s after the LFP times `at` over that 0.5 to 2 s away (own check of the clock)."""
    k = np.round(at[np.isfinite(at)] * 100).astype(int)
    k = k[(k > 250) & (k < len(act) - 250)]
    if len(k) < MIN_ENTRIES:
        return np.nan
    near = np.mean([act[k + j, 0].mean() for j in range(10, 30)])
    away = np.mean([act[k + j, 0].mean() for j in [*range(-200, -50), *range(50, 200)]])
    return near / away


def clock_check(session, act, clock):
    """after_entry for the port entries on the file's clock and on the tracked one, and, as a reference, the mean and SD
    over 20 false clocks, the tracked one moved by 10 to 100 s either way. The same entries are used throughout, those `place` can
    place."""
    t = session["t"][np.isin(session["code"], [102, 103, 104])]
    at = place(session, clock, t)
    known = np.isfinite(at)
    false = [after_entry(act, at[known] + sign * m) for m in range(10, 101, 10) for sign in (-1, 1)]
    return {"entries": int(known.sum()), "file": after_entry(act, (t - session["lfp"]["start"])[known]),
            "tracked": after_entry(act, at[known]), "false_mean": float(np.nanmean(false)) if known.any() else np.nan,
            "false_sd": float(np.nanstd(false, ddof=1)) if known.any() else np.nan}


def lfp_measures(session, base_seed=None):
    """Everything the LFP claims use, for one session, from one pass over its LFP.

    Under "aligned" (events placed by track_clock) and "file" (the file's start time and rate), and for each
    reading of the trials and each choice: the trial-averaged amplitude and log power, (139, 200) at lOFC
    and (12, BETA_WIDE, 200) at all electrodes, and the wPLI of 0 to 1000 ms, after the artifact rule and
    the median reference. Where the clock has no shift the two are the same. `base_seed` seeds the random subsets of trials,
    which are drawn on the aligned clock only.
    """
    use = {}
    for reading in ("a", "b"):
        for x in trials(session, reading):
            if x["free"] and x["choice"] and np.isfinite(x["reward"]):
                d = use.setdefault(x["reward"], {})
                d[reading] = x["choice"]
                if reading == "a":
                    d["any2"] = x["any2"]
    rewards = np.array(sorted(use))
    x = read_lfp(session)
    act = activity(x)
    clock = track_clock(session, act)
    out = {"path": session["path"], "rat": session["rat"], "n_reward": len(rewards), "clock": clock,
           "check": clock_check(session, act, clock), "frozen": float(act[:, 3].sum() / (10 * len(act))),
           "sd": np.median(x[::1000, :32].std(0)), "aux_range": [float(x[::1000, 32:].min()), float(x[::1000, 32:].max())]}
    at_file = rewards - session["lfp"]["start"]
    at = place(session, clock, rewards)
    for name, where in (("aligned", at), ("file", at_file)):
        if name == "file" and np.array_equal(at, at_file):
            out["file"] = out["aligned"]
            continue
        raw, status = cut(x, act, where)
        out[name] = _measures(raw, rewards[status == "ok"], use, base_seed if name == "aligned" else None)
        out[name]["status"] = {k: int((status == k).sum()) for k in ("ok", "unplaced", "outside", "frozen")}
        del raw
    return out


def all_lfp(sessions, base_seed, workers=4, report=40):
    """lfp_measures for many sessions, longest recordings first, in `workers` processes. The subsets of the i-th session
    given are drawn from base_seed + i."""
    seeds = {s["path"]: base_seed + i for i, s in enumerate(sessions)}
    sessions = sorted(sessions, key=lambda s: -s["lfp"]["n"])
    done, began = {}, time.time()
    with ProcessPoolExecutor(workers) as pool:
        for future in as_completed([pool.submit(lfp_measures, s, seeds[s["path"]]) for s in sessions]):
            r = future.result()
            done[r["path"]] = r
            if len(done) % report == 0 or len(done) == len(sessions):
                print(f"{len(done)} of {len(sessions)} sessions, {time.time() - began:.0f} s", flush=True)
    return [done[p] for p in sorted(done)]


# --- measures from the averaged maps ---------------------------------------------------------------

BANDS_RESULTS = {"delta": (1, 4), "theta": (4, 8), "alpha": (8, 12), "beta": (15, 30),
                 "low gamma": (30, 50), "high gamma": (50, 70)}  # reading (a) of N6
BANDS_METHODS = {**BANDS_RESULTS, "low gamma": (40, 70), "high gamma": (70, 150)}  # reading (b)
BANDS_CODE = {"delta": (0, 4), "theta": (4, 8), "alpha": (8, 13), "beta": (13, 30),
              "low gamma": (30, 50), "high gamma": (70, 120)}
REWARD = (TIMES >= 0) & (TIMES <= 1000)


def normalized_power(sets, group, site, band, delay, kind="main"):
    """One value for a session, electrode and choice (N5, N6): mean over the band and 0 to 1000 ms.

    kind "main": averaged amplitude, z-scored per frequency against -2500 to -1500 ms (to -2000 ms in 2 s
    sessions). "epoch": the same against the whole epoch. "code": averaged log power, averaged over the
    band, then z-scored on the band's time course (the code's divisions and subtractions before that are
    constants over time and cancel). The Methods' subtraction of the pre-trial mean is also a constant over time
    and cancels in the z-score, so it is left out.
    """
    s = sets.get(group)
    if not s or not s["n"]:
        return np.nan
    key = "db" if kind == "code" else "amp"
    if site == "lOFC":
        m, freqs = s[key + "_lofc"], FREQS
    else:
        m, freqs = s[key][SITES.index(site)], FREQS[BETA_WIDE]
    m = m[(freqs >= band[0]) & (freqs <= band[1])].astype(float)
    if kind == "code":
        m = m.mean(0, keepdims=True)
    base = (TIMES >= -2500) & (TIMES <= (-2000 if delay == 2 else -1500))
    if kind == "epoch":
        base = np.ones(200, bool)
    z = (m - m[:, base].mean(1, keepdims=True)) / m[:, base].std(1, ddof=1, keepdims=True)
    return float(z[:, REWARD].mean())


def power_table(use, lfp, clock="aligned", reading="a", kind="main", bands=None, sites=("lOFC",)):
    """Long table of normalized power: one row per session, electrode, band and choice.

    `use` has the columns path, rat and delay; `lfp` maps a path to its lfp_measures. Bands other than beta are
    kept for lOFC only."""
    rows = []
    for b in use.itertuples():
        r = lfp.get(b.path)
        if r is None or not r[clock]["sets"]:
            continue
        for site in sites:
            for name, band in (bands or {"beta": (15, 30)}).items():
                for choice in (2, 4):
                    v = normalized_power(r[clock]["sets"], (reading, choice), site, band, b.delay, kind)
                    if np.isfinite(v):
                        rows.append((b.path, b.rat, b.delay, site, name, choice, v))
    return pd.DataFrame(rows, columns=["path", "rat", "delay", "site", "band", "choice", "z"])


def matched_table(use, lfp, scheme, seed_index=0, bands=None, sites=("lOFC",)):
    """power_table with equal trial numbers (see the module's docstring): `scheme` is "matched" or "ten"."""
    rows = []
    for b in use.itertuples():
        r = lfp.get(b.path)
        if r is None or not r["aligned"]["sets"]:
            continue
        for site in sites:
            z = r["aligned"]["subsets"][site][SCHEMES.index(scheme), seed_index, :, int(b.delay == 2)]
            freqs = FREQS if site == "lOFC" else FREQS[BETA_WIDE]
            for name, band in (bands or {"beta": (15, 30)}).items():
                for c, choice in enumerate((2, 4)):
                    v = z[c, (freqs >= band[0]) & (freqs <= band[1])].mean()
                    if np.isfinite(v):
                        rows.append((b.path, b.rat, b.delay, site, name, choice, float(v)))
    return pd.DataFrame(rows, columns=["path", "rat", "delay", "site", "band", "choice", "z"])


def wpli_table(use, lfp, clock="aligned", reading="a", key="wpli", band=(15, 30), min_trials=2):
    """One row per session with its large-reward wPLI per pair (`w`, mean over the band) and the fraction of
    large choices. Sessions with a flat channel among the 12 are left out, as DD_FTgranger.m does."""
    hz, rows = (WPLI_HZ >= band[0]) & (WPLI_HZ <= band[1]), []
    for b in use.itertuples():
        r = lfp.get(b.path)
        if r is None or not r[clock]["sets"] or r[clock]["flat"]:
            continue
        s = r[clock]["sets"][(reading, 4)]
        if s["n"] >= max(2, min_trials):
            rows.append({"path": b.path, "rat": b.rat, "delay": b.delay, "n": s["n"],
                         "fraction": getattr(b, "pc_" + reading) / 100, "w": s[key][:, hz].mean(axis=1)})
    return pd.DataFrame(rows)


def session_table(sessions):
    """One row per file: delay, choices under each reading, and what the file holds."""
    rows = []
    for s in sessions:
        row = {"path": s["path"], "rat": s["rat"], "date": s["date"], "has_lfp": s["lfp"] is not None,
               "has_events": s["t"] is not None}
        a = trials(s)
        free = [x for x in a if x["free"]]
        delay, share = measured_delay(s) if s["t"] is not None else (np.nan, np.nan)
        rewarded = sum(np.isfinite(x["reward"]) for x in free)
        row.update(delay=delay, delay_share=share, n_free=len(free), n_forced=len(a) - len(free),
                   n_rewarded=rewarded)
        for name, tr, key in (("a", free, "choice"), ("b", trials(s, "b"), "choice"), ("any2", free, "any2")):
            c = np.array([x[key] for x in tr])
            row["large_" + name], row["small_" + name] = int((c == 4).sum()), int((c == 2).sum())
        rows.append(row)
    return pd.DataFrame(rows)
