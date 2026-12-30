"""Loading, response derivation and wave V measures for OpenNeuro ds005408 (snapshot 1.0.1).

Polonenko & Maddox (2025), eNeuro 12(4), ENEURO.0561-24.2025, doi:10.1523/eneuro.0561-24.2025.

The dataset holds two-channel EEG at 10 kHz (FCz to each earlobe) of 25 participants listening to
"peaky" speech from 1, 2, 3 or 5 talkers, and each 10 s stimulus file with the sample indices of its
glottal pulses (`pinds`, at 48 kHz). Everything is streamed into memory; nothing is written to disk.

Where the parameters come from. "Claims" is claims/polonenko-2025.yaml, whose opening comment gives
the methods common to the claims (A, B, C). "Code" is github.com/polonenkolab/peaky_snr at commit
0973db8833a380bb4ee626446bdc406e1cb03210 (`CODE_COMMIT`).

- EEG filters, epochs, deconvolution, trial weights, clock correction: claims A (Methods,
  "Preprocessing and ABR TRF calculation"; code, analysis_peaky_snr_eeg_regressors.py).
- Tube delay 0.9 ms: Methods, "Recording". The code uses 0.8 ms, as do the onsets in the dataset's
  events.tsv files. Raw triggers are used here, so that the delay is applied once.
- Files of one participant are joined before filtering, each less its own first sample: code. A trial
  cut short by the end of a file is kept, as the code keeps it; its epoch runs into the next file.
- ABR bandpass 150 to 2000 Hz, causal, first order: claims A. Variant 1500 Hz: code (claims B3).
- Wave V picking from 6.8 to 11.5 ms on the ABR low-passed at 500 Hz, zero phase, first order run
  forward and backward: claims B. Both ends of the window are included, a standard choice; no pick
  can move by more than one sample for it.
- Waveform SNR and its extrapolation to 0 dB: claims, fig5b-waveform-snr and
  fig5a-fast-recording-clean-to-minus3 (Methods, "ABR analysis"; code, derive_cdf).
- Mixed models: claims C. `Lmm` follows the definitions of lme4 (REML, relative covariance factor)
  and lmerTest (Satterthwaite degrees of freedom, type III and type I tests), which the locked
  Python environment cannot install, as they are R packages.
- Behavioural thresholds: claims, fig2-peaky-thresholds-same (Methods, "Behavioral task"; code,
  analysis_peaky_snr_crm.py).
"""

from __future__ import annotations

import io
import json
import re
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from urllib.parse import quote

import h5py
import numpy as np
import pandas as pd
import requests
import scipy.fft as sfft
import scipy.signal as sig
from scipy import optimize, stats

DATASET = "ds005408"
SNAPSHOT = "1.0.1"
CODE_COMMIT = "0973db8833a380bb4ee626446bdc406e1cb03210"
CODE_REPO = "polonenkolab/peaky_snr"

STORIES = ["alice", "peterpan", "pinocchio", "timemachine", "wizardofoz"]
SNRS = ["clean", "0 dB", "-3 dB", "-6 dB"]
N_TALKERS = np.array([1, 2, 3, 5])
LOG2N = np.log2(N_TALKERS)

FS = 10_000            # EEG sampling rate, Hz
FS_STIM = 48_000       # stimulus sampling rate, Hz
DUR = 10               # trial length, s
STAMP_DUR = 9.98       # nominal time from start to end trigger, s (code)
N_PRE = N_POST = FS    # 1 s before the stimulus and 1 s after it (Methods)
N_EPOCH = DUR * FS + N_PRE + N_POST
TUBE_SAMPLES = 9       # 0.9 ms (Methods)
T_MS = np.arange(-N_PRE, N_POST) / FS * 1e3

V_WINDOW = (6.8, 11.5)     # ms (Methods)
V_WINDOW_CODE = (7.0, 10.8)
SNR_WINDOW = (4.0, 12.0)   # ms (Methods)
NOISE_SPAN = (-480.0, -20.0)  # ms (code, derive_cdf)
MIN_PER_CONDITION = 30.0


# ---------------------------------------------------------------- archive

def _get(url: str, headers: dict | None = None, tries: int = 6) -> bytes:
    for attempt in range(tries):
        try:
            r = requests.get(url, headers=headers or {}, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if attempt == tries - 1:
                raise
            time.sleep(2 ** attempt)


def list_files(tag: str = SNAPSHOT) -> pd.DataFrame:
    """Every file of a snapshot, by default the pinned one: size, id (checksum) and the URL pinned to it."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    for attempt in range(6):
        try:
            r = requests.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=120)
            r.raise_for_status()
            files = r.json()["data"]["snapshot"]["files"]
            break
        except (requests.RequestException, KeyError, TypeError):
            if attempt == 5:
                raise
            time.sleep(2 ** attempt)
    rows = [{"filename": f["filename"], "size": int(f["size"]), "id": f["id"], "url": f["urls"][0]}
            for f in files if not f["directory"]]
    return pd.DataFrame(rows).set_index("filename").sort_index()


def read_tsv(files: pd.DataFrame, name: str) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(_get(files.url[name])), sep="\t", keep_default_na=False,
                       encoding="utf-8-sig")


def read_text(files: pd.DataFrame, name: str) -> str:
    return _get(files.url[name]).decode("utf-8-sig")


class _HeadAndTail(io.RawIOBase):
    """The first and last bytes of a remote file as a seekable file; reading between them fails."""

    def __init__(self, url: str, size: int, part: int = 2 ** 14):
        self.size, self.pos, self.tail_start = size, 0, size - part
        self.head = _get(url, {"Range": f"bytes=0-{part - 1}"})
        self.tail = _get(url, {"Range": f"bytes={self.tail_start}-{size - 1}"})

    def readable(self):
        return True

    def seekable(self):
        return True

    def seek(self, offset, whence=0):
        self.pos = offset + (0, self.pos, self.size)[whence]
        return self.pos

    def tell(self):
        return self.pos

    def readinto(self, buffer):
        n = min(len(buffer), self.size - self.pos)
        if self.pos + n <= len(self.head):
            data = self.head[self.pos:self.pos + n]
        elif self.pos >= self.tail_start:
            data = self.tail[self.pos - self.tail_start:self.pos - self.tail_start + n]
        else:
            raise OSError("bytes outside the parts fetched")
        buffer[:n] = data
        self.pos += n
        return n


def load_pulses(files: pd.DataFrame, workers: int = 32) -> dict[str, np.ndarray]:
    """Glottal pulse indices (48 kHz samples from trial onset) of every speech file, by file name.

    A file is 11.5 MB of audio and model regressor with the pulse indices at its end, so only its
    first and last 16 kB are fetched.
    """
    names = [n for n in files.index if n.startswith("stimuli/speech/") and n.endswith(".hdf5")]
    with ThreadPoolExecutor(workers) as pool:
        parts = list(pool.map(lambda n: _HeadAndTail(files.url[n], files["size"][n]), names))
    out = {}
    for name, part in zip(names, parts):
        with h5py.File(part, "r") as h:
            out[name.removeprefix("stimuli/")] = h["expyfun/key_pinds"][:]
    return out


# ---------------------------------------------------------------- EEG

def eeg_filter() -> np.ndarray:
    """1 to 2000 Hz first-order Butterworth, then notches at 60, 180 ... 1740 Hz, 5 Hz wide."""
    sos = [sig.butter(1, [1.0, 2000.0], btype="bandpass", fs=FS, output="sos")]
    for f in np.arange(60, 1801, 120):
        b, a = sig.iirnotch(f, f / 5.0, fs=FS)
        sos.append(np.r_[b, a][None])
    return np.concatenate(sos)


def bandpass(w: np.ndarray, high: float = 2000.0, low: float = 150.0) -> np.ndarray:
    b, a = sig.butter(1, [low, high], btype="bandpass", fs=FS)
    return sig.lfilter(b, a, w, axis=-1)


def lowpass500(w: np.ndarray) -> np.ndarray:
    b, a = sig.butter(1, 500.0, btype="lowpass", fs=FS)
    return sig.filtfilt(b, a, w, axis=-1)


def read_triggers(text: str) -> np.ndarray:
    """(0-based sample, value) of every trigger in a .vmrk file; values are 1, 2, 4 and 8."""
    found = re.findall(r"^Mk\d+=Stimulus,S\s*(\d+),(\d+),", text, flags=re.M)
    return np.array([(int(pos) - 1, int(value)) for value, pos in found], dtype=np.int64)


def decode_triggers(trig: np.ndarray, flip: bool) -> pd.DataFrame:
    """Trial information in the triggers after each start (code, convert_eeg_bids.py; 4 is 0, 8 is 1).

    One bit says clicks or speech, two the condition, then nine per story its file number (511 for
    none). In speech trials from participant 7 on a last bit says whether the audio's polarity was inverted.
    """
    rows = []
    n_bits = 1 + 2 + 9 * 5
    for i in np.flatnonzero(trig[:, 1] == 1):
        bits = trig[i + 1:i + 1 + n_bits, 1]
        ok = len(bits) == n_bits and np.isin(bits, [4, 8]).all()
        row = {"sample": trig[i, 0], "complete": ok, "flip": -1}
        if ok:
            b = (bits >> 3).astype(int)
            num = lambda x: int("".join(map(str, x)), 2)
            row.update(speech=b[0], cond=num(b[1:3]), **{f"tok{s}": num(b[3 + 9 * s:12 + 9 * s]) for s in range(5)})
            last = trig[i + 1 + n_bits, 1] if i + 1 + n_bits < len(trig) else 0
            if flip and b[0] == 1 and last in (4, 8):
                row["flip"] = int(last >> 3)
        rows.append(row)
    return pd.DataFrame(rows)


def read_eeg(url: str, size: int, workers: int = 4, block: int = 2 ** 25) -> np.ndarray:
    """A .eeg file (little-endian float32, two channels interleaved, microvolts) as samples x 2."""
    out = np.empty(size // 4, dtype="<f4")
    view = memoryview(out).cast("B")

    def fetch(start):
        stop = min(start + block, size)
        data = _get(url, {"Range": f"bytes={start}-{stop - 1}"})
        assert len(data) == stop - start
        view[start:stop] = data

    with ThreadPoolExecutor(workers) as pool:
        list(pool.map(fetch, range(0, size, block)))
    return out.reshape(-1, 2)


def filter_in_place(eeg: np.ndarray, zi: np.ndarray | None, block: int = 2 ** 21):
    """Causal filtering of one run, less its first sample, carrying the filter state across runs."""
    sos = eeg_filter()
    if zi is None:
        zi = np.zeros((len(sos), 2, 2))
    first = eeg[0].astype(float)
    for start in range(0, len(eeg), block):
        y, zi = sig.sosfilt(sos, eeg[start:start + block].astype(float) - first, axis=0, zi=zi)
        eeg[start:start + block] = y
    return zi


def pulse_spectrum(pinds: np.ndarray, clock_adjust: float) -> np.ndarray:
    x = np.zeros(N_EPOCH)
    x[((pinds / FS_STIM / clock_adjust + N_PRE / FS) * FS).astype(int)] = 1.0
    return sfft.rfft(x)


class Accumulator:
    """Weighted sums over trials for one response: sum of conj(X) Y / var(Y), and mean |X|^2."""

    def __init__(self):
        nf = N_EPOCH // 2 + 1
        self.num, self.den = np.zeros((2, nf), complex), np.zeros(nf)
        self.weight, self.n = np.zeros(2), 0

    def add(self, X, Y, w):
        self.num += np.conj(X) * Y * w[:, None]
        self.den += X.real ** 2 + X.imag ** 2
        self.weight += w
        self.n += 1

    def response(self) -> np.ndarray:
        """-1 to 1 s response, averaged over the two channels, in microvolts."""
        W = self.num / self.weight[:, None] / (self.den / self.n)
        w = sfft.irfft(W, n=N_EPOCH, axis=-1).mean(0)
        return np.r_[w[-N_PRE:], w[:N_POST]]


def process_participant(sub: int, files: pd.DataFrame, pulses: dict, step: int = 3) -> dict:
    """Stream one participant's EEG and derive the responses of the four speech conditions.

    Responses are not yet bandpass filtered. `w`: one per condition, averaged over talker slots
    (main). `w_story`: one per condition and story. `w_shuffled`: as `w`, with each trial's pulses
    taken from the trial two before it in the condition (code), a noise reference. `growing`: the
    waveform SNR in dB after every `step` trials, in the order they were presented.
    """
    prefix = f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-peakysnr_run-"
    names = sorted(n for n in files.index if n.startswith(prefix) and n.endswith("_eeg.eeg"))
    runs, zi, offset = [], None, 0
    trig_all, events_all, info = [], [], {"sub": sub, "runs": len(names)}
    for name in names:
        base = name.removesuffix("_eeg.eeg")
        ev = read_tsv(files, base + "_events.tsv")
        vmrk = read_text(files, base + "_eeg.vmrk")
        trig = read_triggers(vmrk)
        info.setdefault("recorded", []).append(re.search(r"New Segment.*,(\d{14})", vmrk)[1])
        eeg = read_eeg(files.url[name], files["size"][name])
        info.setdefault("raw_sd_uv", []).append(eeg[:: 1000].std(0).round(1).tolist())
        if offset == 0:
            info["head"] = eeg[200_000:260_000, 0].copy()
        zi = filter_in_place(eeg, zi)
        ev["sample_in_run"], ev["run_offset"] = ev["sample"].astype(int), offset
        trig_run = trig.copy()
        trig[:, 0] += offset
        trig_all.append(trig)
        dec = decode_triggers(trig_run, flip=sub >= 7)
        events_all.append(pd.concat([ev.reset_index(drop=True), dec.add_prefix("trig_")], axis=1))
        info.setdefault("n_starts", []).append(len(dec))
        info.setdefault("n_events", []).append(len(ev))
        cut = dec["sample"] + DUR * FS > len(eeg)
        info.setdefault("cut_short", []).extend(
            f"run {len(runs) + 1}, {snr}, {(len(eeg) - at) / FS:.1f} s recorded"
            for snr, at in zip(ev.snr[cut], dec["sample"][cut]))
        offset += len(eeg)
        runs.append(eeg)
    eeg = runs[0] if len(runs) == 1 else np.concatenate(runs)
    del runs
    trig, ev = np.concatenate(trig_all), pd.concat(events_all, ignore_index=True)

    # Clock correction from the start and end triggers (code).
    starts, ends = trig[trig[:, 1] == 1, 0], trig[trig[:, 1] == 2, 0]
    diff = (ends[:, None] - starts[None]).ravel()
    lengths = diff[(diff > 0) & (diff < np.median(np.diff(starts)))]
    clock_adjust = float(np.mean(STAMP_DUR * FS / lengths))
    info.update(n_lengths=len(lengths), lengths=lengths, length_range=(int(lengths.min()), int(lengths.max())),
                clock_ppm=(clock_adjust - 1) * 1e6, minutes=len(eeg) / FS / 60)

    # events.tsv against the triggers
    speech = (ev.trial_type == "speech").to_numpy()
    tsv_tok = np.array([[511 if f in ("n/a", "") else int(f.split("_")[-4]) for f in ev[f"file_story{s + 1}"]]
                        for s in range(5)]).T
    trig_tok = ev[[f"trig_tok{s}" for s in range(5)]].to_numpy()
    info["tsv_minus_trigger"] = np.unique(ev.sample_in_run - ev.trig_sample).tolist()
    info["mismatched_trials"] = int(((tsv_tok != trig_tok).any(1) | (ev.snr != np.array(SNRS)[
        ev.trig_cond.astype(int)]) | (ev.trig_speech != speech))[speech].sum())
    info["incomplete_triggers"] = int((~ev.trig_complete.astype(bool)).sum())
    info["n_clicks"] = int((~speech).sum())

    w = np.zeros((4, N_PRE + N_POST))
    w_shuffled, w_story = np.zeros_like(w), np.zeros((4, 5, N_PRE + N_POST))
    n_trials, growing, story_minutes, dropped = [], [], np.zeros((4, 5)), 0
    weight_share = []
    for c, snr in enumerate(SNRS):
        rows = ev[speech & (ev.snr == snr).to_numpy()]
        tokens = [[f for f in r if f not in ("n/a", "")] for r in
                  rows[[f"file_story{s + 1}" for s in range(5)]].to_numpy()]
        onset = (rows.trig_sample + rows.run_offset).to_numpy().astype(int) + TUBE_SAMPLES
        keep = (onset - N_PRE >= 0) & (onset - N_PRE + N_EPOCH <= len(eeg))
        dropped += int((~keep).sum())
        tokens, onset = [t for t, k in zip(tokens, keep) if k], onset[keep]
        assert all(len(t) == N_TALKERS[c] for t in tokens)
        slots = [Accumulator() for _ in range(N_TALKERS[c])]
        shuffled = [Accumulator() for _ in range(N_TALKERS[c])]
        story = [Accumulator() for _ in range(5)]
        recent, first_two, snr_curve, weights = [], [], [], []
        last_two = [[pulse_spectrum(pulses[f], clock_adjust) for f in t] for t in tokens[-2:]]
        recent = list(last_two)
        for i, (t, on) in enumerate(zip(tokens, onset)):
            y = eeg[on - N_PRE:on - N_PRE + N_EPOCH].T.astype(float)
            tw = 1.0 / y.var(-1)
            Y = sfft.rfft(y, axis=-1)
            Y[:, 0] = 0
            X = [pulse_spectrum(pulses[f], clock_adjust) for f in t]
            for k in range(len(t)):
                slots[k].add(X[k], Y, tw)
                shuffled[k].add(recent[0][k], Y, tw)
                s = STORIES.index(t[k].split("/")[1])
                story[s].add(X[k], Y, tw)
                story_minutes[c, s] += DUR / 60
            recent = [recent[1], X]
            weights.append(tw)
            if (i + 1) % step == 0:
                now = np.mean([a.response() for a in slots], 0)
                snr_curve.append(waveform_snr(bandpass(now))[0])
        w[c] = np.mean([a.response() for a in slots], 0)
        w_shuffled[c] = np.mean([a.response() for a in shuffled], 0)
        w_story[c] = [a.response() for a in story]
        weights = np.array(weights)
        weight_share.append(float((weights.max(0) / weights.sum(0)).max()))
        n_trials.append(len(tokens))
        growing.append(np.array(snr_curve))
    info.update(n_trials=n_trials, dropped=dropped, max_weight_share=max(weight_share),
                story_minutes=story_minutes, flips=int((ev.trig_flip[speech] == 1).sum()))
    return {"info": info, "w": w, "w_shuffled": w_shuffled, "w_story": w_story, "growing": growing}


def process_all(files: pd.DataFrame, pulses: dict, workers: int = 4) -> list[dict]:
    """`process_participant` for all 25 participants, four at a time (about 1.7 GB each at most)."""
    with ProcessPoolExecutor(workers) as pool:
        jobs = [pool.submit(process_participant, sub, files, pulses) for sub in range(1, 26)]
        return [j.result() for j in jobs]


# ---------------------------------------------------------------- measures

def ms_index(ms: float) -> int:
    return N_PRE + int(round(ms * FS / 1e3))


def pick_wave_v(abr: np.ndarray, picked_on: np.ndarray, window=V_WINDOW) -> dict[str, np.ndarray]:
    """Peak (maximum) and trough (minimum) in the window of `picked_on`, for arrays of responses.

    `amp_b1` is peak minus trough of `picked_on`; `amp_b2` reads `abr` at the same two latencies.
    """
    a, b = ms_index(window[0]), ms_index(window[1]) + 1
    ip = a + picked_on[..., a:b].argmax(-1)
    it = a + picked_on[..., a:b].argmin(-1)
    at = lambda x, i: np.take_along_axis(x, i[..., None], -1)[..., 0]
    return {"lat": T_MS[ip], "lat_trough": T_MS[it],
            "amp_b1": at(picked_on, ip) - at(picked_on, it), "amp_b2": at(abr, ip) - at(abr, it),
            "at_edge": (ip == a) | (ip == b - 1), "trough_first": it < ip}


def code_waveforms(w: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """The ABR as the deposited plotting code filters it (150 to 1500 Hz), and the further zero-phase
    150 to 500 Hz bandpass of it on which that code picks wave V (analysis_peaky_snr_plotting.py)."""
    abr = bandpass(w, 1500.0)
    b, a = sig.butter(1, [150.0, 500.0], btype="bandpass", fs=FS)
    return abr, sig.filtfilt(b, a, abr, axis=-1)


def pick_as_code(w: np.ndarray, end_ms: float | None = None, delay_ms: float = 0.9) -> dict[str, np.ndarray]:
    """Variant B3: wave V as the deposited plotting code picks it (analysis_peaky_snr_plotting.py).

    Picks on `code_waveforms`, from 7 ms up to but not including 10.8 ms; amplitude read from the ABR.
    `end_ms` shortens the window. `w` has the Methods' 0.9 ms tube delay; with `delay_ms=0.8`, the
    code's, the window and the latencies are on the code's time axis, 0.1 ms later than that of `w`.
    """
    abr, picked_on = code_waveforms(w)
    shift = TUBE_SAMPLES * 1e3 / FS - delay_ms
    end = V_WINDOW_CODE[1] - 1e3 / FS if end_ms is None else end_ms
    v = pick_wave_v(abr, picked_on, (V_WINDOW_CODE[0] - shift, end - shift))
    return {**v, "lat": v["lat"] + shift, "lat_trough": v["lat_trough"] + shift}


def early_wave(w: np.ndarray, window: tuple[float, float], shoulder: bool) -> tuple[float, str]:
    """Latency and kind of an early wave in one response: the highest local maximum in the window or,
    with `shoulder`, else the point of least slope between two steeper ones (claims,
    fig3-waves-i-and-iii-visible). NaN and 'none' when there is neither."""
    i = np.arange(ms_index(window[0]), ms_index(window[1]) + 1)
    peaks = i[(w[i] > w[i - 1]) & (w[i] >= w[i + 1])]
    if len(peaks):
        return float(T_MS[peaks[w[peaks].argmax()]]), "maximum"
    if shoulder:
        d = (w[2:] - w[:-2]) / 2        # d[k] is the slope at sample k + 1
        dips = i[(d[i - 1] < d[i - 2]) & (d[i - 1] <= d[i])]
        if len(dips):
            return float(T_MS[dips[d[dips - 1].argmin()]]), "shoulder"
    return np.nan, "none"


def waveform_snr(abr: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Waveform SNR in dB (floored at -10 dB, as the code does) and minutes to reach 0 dB.

    Minutes to 0 dB are 30 min over the linear SNR (code, derive_cdf); a response whose variance does
    not exceed the noise gets a very long time.
    """
    n = int(round((SNR_WINDOW[1] - SNR_WINDOW[0]) * FS / 1e3))
    a, b = ms_index(NOISE_SPAN[0]), ms_index(NOISE_SPAN[1])
    segs = np.round(np.linspace(a, b - n, (b - a) // n)).astype(int)
    noise = np.mean([abr[..., s:s + n].var(-1) for s in segs], 0)
    i = ms_index(SNR_WINDOW[0])
    linear = np.maximum((abr[..., i:i + n].var(-1) - noise) / noise, 1e-6)
    return np.maximum(10 * np.log10(linear), -10), MIN_PER_CONDITION / linear


def slopes(values: np.ndarray, x: np.ndarray = LOG2N) -> np.ndarray:
    """Least-squares slope and intercept per participant (rows) against log2 of the talkers."""
    return np.array([np.polyfit(x, v, 1) for v in values])


# ---------------------------------------------------------------- mixed models

class Lmm:
    """value ~ x * male + (1 + x | participant), REML, as lme4 and lmerTest define it.

    `values` is participants x conditions. With `correlated=False` the random terms are
    (1 + x || participant). Coefficients are intercept, slope, male change of intercept, male change
    of slope, with female participants as the reference.
    """

    names = ["intercept", "slope", "male intercept", "male slope"]

    def __init__(self, values, male, x=LOG2N, correlated=True):
        values, male, x = np.asarray(values, float), np.asarray(male, float), np.asarray(x, float)
        self.scale = values.std()
        self.y = values / self.scale
        self.X = np.stack([np.stack([np.ones_like(x), x, m * np.ones_like(x), m * x], 1) for m in male])
        self.Z = np.stack([np.ones_like(x), x], 1)
        self.n, self.p, self.male = values.size, 4, male
        self.correlated = correlated
        starts = ([[1, 0, 1], [0.5, -0.2, 0.2], [1, -0.4, 0.05], [2, 0, 0.5]] if correlated
                  else [[1, 1], [0.5, 0.2], [1, 0.05], [2, 0.5]])
        # Relative standard deviations up to 1000; a larger one makes the covariance numerically singular.
        bounds = [(0, 1e3), (-1e3, 1e3), (0, 1e3)] if correlated else [(0, 1e3), (0, 1e3)]
        fits = [optimize.minimize(self._profiled, s, method="L-BFGS-B", bounds=bounds,
                                  options={"ftol": 1e-14, "gtol": 1e-9, "maxiter": 5000}) for s in starts]
        fits += [optimize.minimize(self._profiled, f.x, method="Nelder-Mead",
                                   bounds=bounds,
                                   options={"xatol": 1e-9, "fatol": 1e-12, "maxiter": 8000}) for f in fits]
        best = min(fits, key=lambda f: f.fun)
        self.theta, self.deviance = best.x, best.fun
        diag = self.theta[[0, 2]] if correlated else self.theta
        self.singular = bool((diag < 1e-4).any())
        rss, _, XtX, beta, blup = self._solve(self.theta)
        self.sigma2 = rss / (self.n - self.p)
        self.beta_s, self.vcov_s = beta, self.sigma2 * np.linalg.inv(XtX)
        self.beta = beta * self.scale
        self.se = np.sqrt(np.diag(self.vcov_s)) * self.scale
        L = self._factor(self.theta)
        self.random_sd = np.sqrt(np.diag(L @ L.T) * self.sigma2) * self.scale
        self.participant_slope_column = self.beta[1] + blup[:, 1] * self.scale
        self.participant_slope = self.participant_slope_column + male * self.beta[3]
        self._satterthwaite_setup()

    def _factor(self, theta):
        return (np.array([[theta[0], 0], [theta[1], theta[2]]]) if self.correlated
                else np.diag(theta))

    def _solve(self, theta):
        L = self._factor(theta)
        V = np.eye(len(self.Z)) + self.Z @ L @ L.T @ self.Z.T     # same for every participant
        Vi = np.linalg.inv(V)
        XtX = np.einsum("ija,jk,ikb->ab", self.X, Vi, self.X)
        beta = np.linalg.solve(XtX, np.einsum("ija,jk,ik->a", self.X, Vi, self.y))
        r = self.y - self.X @ beta
        rss = np.einsum("ij,jk,ik->", r, Vi, r)
        blup = r @ Vi @ self.Z @ L @ L.T
        logdet = len(self.y) * np.linalg.slogdet(V)[1] + np.linalg.slogdet(XtX)[1]
        return rss, logdet, XtX, beta, blup

    def _profiled(self, theta):
        rss, logdet, *_ = self._solve(theta)
        df = self.n - self.p
        return logdet + df * (1 + np.log(2 * np.pi * rss / df))

    def _deviance(self, par):
        """REML deviance as a function of theta and sigma (lmerTest, devfun_vp)."""
        rss, logdet, *_ = self._solve(par[:-1])
        s2 = par[-1] ** 2
        return logdet + rss / s2 + (self.n - self.p) * np.log(2 * np.pi * s2)

    def _satterthwaite_setup(self):
        par = np.r_[self.theta, np.sqrt(self.sigma2)]
        k, h = len(par), 1e-4
        f, E = self._deviance, np.eye(len(par)) * h
        H = np.array([[(f(par + E[i] + E[j]) - f(par + E[i] - E[j]) - f(par - E[i] + E[j])
                        + f(par - E[i] - E[j])) / (4 * h * h) for j in range(k)] for i in range(k)])
        val, vec = np.linalg.eigh((H + H.T) / 2)
        pos = val > 1e-6 * val.max()
        self.par_vcov = 2 * (vec[:, pos] / val[pos]) @ vec[:, pos].T

        def vcov(p):
            return p[-1] ** 2 * np.linalg.inv(self._solve(p[:-1])[2])
        self.jac = np.array([(vcov(par + E[i]) - vcov(par - E[i])) / (2 * h) for i in range(k)])

    def test(self, contrast) -> dict:
        """F test of one contrast of the coefficients, with 1 and Satterthwaite degrees of freedom."""
        c = np.asarray(contrast, float)
        var = c @ self.vcov_s @ c
        g = np.array([c @ J @ c for J in self.jac])
        df = 2 * var ** 2 / (g @ self.par_vcov @ g)
        F = (c @ self.beta_s) ** 2 / var
        return {"F": F, "df": df, "p": stats.f.sf(F, 1, df), "eta2p": F / (F + df)}

    def anova(self, kind=3) -> pd.DataFrame:
        """Type III (lmerTest's default) or type I tests of SNR, gender and their interaction.

        Type III: the slope averaged evenly over the genders, the gender difference at x = 0 (one
        talker), and the interaction. lmerTest treats gender as not contained in its interaction with
        a covariate, so its type II test of gender is the type III one, and its type II test of SNR
        is the type I one.
        """
        if kind == 3:
            L = {"SNR": [0, 1, 0, .5], "gender": [0, 0, 1, 0], "interaction": [0, 0, 0, 1]}
        else:
            A = np.einsum("ija,ijb->ab", self.X, self.X)
            U = np.linalg.cholesky(A).T
            U = U / np.diag(U)[:, None]
            L = {"SNR": U[1], "gender": U[2], "interaction": U[3]}
        return pd.DataFrame({k: self.test(v) for k, v in L.items()}).T

    def table(self) -> pd.DataFrame:
        return pd.DataFrame({"estimate": self.beta, "SEM": self.se}, index=self.names)


# ---------------------------------------------------------------- behaviour

def list_behaviour() -> list[dict]:
    """The behavioural files of the paper's code repository at the pinned commit."""
    url = f"https://api.github.com/repos/{CODE_REPO}/git/trees/{CODE_COMMIT}?recursive=1"
    tree = json.loads(_get(url))["tree"]
    return [{"path": t["path"], "sha": t["sha"], "sub": int(re.search(r"crm_(\d{3})_", t["path"])[1])}
            for t in tree if t["path"].startswith("data_beh_crm/") and t["path"].endswith(".tab")]


def read_thresholds(path: str) -> dict:
    """Thresholds of the adaptive tracks in one behavioural file (tracks x [unaltered, peaky]).

    Each pair of tracks is one dealer; its first tracker is unaltered speech and its second peaky
    (code: the stimuli are listed as 'unaltered', 'broadband'). A track's threshold is the mean of the
    levels at its reversals after the first three.
    """
    text = _get(f"https://raw.githubusercontent.com/{CODE_REPO}/{CODE_COMMIT}/{quote(path)}").decode()
    kinds, stops, dealers, header = {}, {}, [], json.loads(text.split("\n", 1)[0].lstrip("# "))
    for line in text.split("\n")[1:]:
        parts = line.split("\t", 2)
        if len(parts) < 3:
            continue
        key, value = parts[1], parts[2]
        if key == "tracker_identify":
            v = json.loads(value)
            kinds[str(v["tracker_id"])] = v["tracker_type"]
        elif m := re.fullmatch(r"tracker_(.+)_stop", key):
            stops[m[1]] = json.loads(value)
        elif m := re.fullmatch(r"dealer_(.+)_init", key):
            dealers.append([str(t) for t in json.loads(value)["trackers"]])
    out, n_rev = [], []
    for pair in dealers:
        if all(kinds.get(t) == "TrackerUD" and t in stops for t in pair):
            row = []
            for t in pair:
                rev, x = np.array(stops[t]["reversals"]), np.array(stops[t]["x"], float)
                at = np.flatnonzero(rev > 0)
                n_rev.append(len(at))
                row.append(x[at[3:]].mean())
            out.append(row)
    return {"participant": header.get("participant"), "date": header.get("date"),
            "tracks": np.array(out).reshape(-1, 2), "n_dealers": len(dealers), "n_reversals": n_rev}
