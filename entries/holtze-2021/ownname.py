"""Loading and measures for the own-name competing-speaker EEG of OpenNeuro ds003516.

Holtze, Jaeger, Debener, Adiloglu & Mirkovic (2021), Front. Neurosci. 15:643705,
doi:10.3389/fnins.2021.643705.

Every file is read from the pinned snapshot into memory; nothing is written to disk. One
participant's recording (49 channels, 500 Hz, about 54 min) is reduced to averages as it loads.

Where the parameters come from. "Header" is the opening comment of claims/holtze-2021.yaml, which
cites the Methods and the paper's code (github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction
at commit 6f8f897ce1989ac1465deb5d3c63f2d8d5c32447; "code" below).

- Artifact correction: the deposited ICA weights and rejected components, applied to the
  unfiltered data (header; code bjh_03_iclabel.m).
- Filters: Hamming windowed sinc FIR, zero phase, low-pass then high-pass, with the orders of the
  Methods ("P3 Component": 660 and 16,500; "Speech Envelope Tracking": 440 and 1,650) and the
  -6 dB cut-offs of the header. As the EEGLAB filter plugin the code calls does (firfilt.m), each
  stretch between two `boundary` events is filtered on its own, padded with its first and last
  sample.
- P3: epochs, baseline, 150 uV minimum-to-maximum threshold, the limits of 2 channels and 30% of
  epochs, 100 ms moving average, 500 to 1,200 ms window and +-50 ms (header; Methods, P3
  Component; code bjh_05_tbt.m, bjh_08_get_p3_amp_lat.m). The moving average has 50 samples, an
  even number, and is placed as MATLAB's movmean places it (25 before, the sample, 24 after).
- Tracking: header; code bjh_06_create_struct_seg_xcorr.m, bjh_06_create_struct_seg_xcorr_name.m,
  bjh_07_*.m. For segments relative to the name the code cuts the envelope one sample (2 ms)
  earlier than the EEG; this is followed, and `envelope_offset=1` undoes it.
- Spherical spline interpolation of a bad channel: order m = 4 and 7 Legendre terms, the values of
  EEGLAB's eeg_interp, with the textbook cosine (Perrin et al., 1989). A standard choice; it
  touches only the few epochs with one or two bad channels.
- "15 Hz envelope" variant: the envelope as the Methods describe it (absolute Hilbert transform,
  15 Hz low-pass, first derivative, half-wave rectified, 500 Hz), made from the audio of version
  1.1.0. The Methods give no filter length; a zero-phase Hamming windowed sinc of 0.66 s with its
  -6 dB point at 15 Hz is used, an assumption that touches this variant only.
"""

from __future__ import annotations

import io
import time

import numpy as np
import pandas as pd
import requests
from scipy import fft as sfft
from scipy import stats
from scipy.io import loadmat
from scipy.special import eval_legendre

DATASET = "ds003516"
VERSION = "1.1.3"          # openneuro:ds003516/1.1.3
DOI = "10.18112/openneuro.ds003516.v1.1.3"
FS = 500
TASK = "task-AttendedSpeakerParadigmOwnName"
CONDS = ("omni", "beam")   # higher and lower name intelligibility (events.json; header)

EPOCH = (-250, 750)        # samples around word onset: -500 to 1500 ms
TIMES = np.arange(*EPOCH) * 1000 / FS
P3_WIN = (500, 1200)
MAXLAG = 500
LAGS = np.arange(-MAXLAG, MAXLAG + 1) * 1000 / FS
SEG = 5 * FS
SHIFTS = {"none": 0, "+102 ms": 51, "-102 ms": -51}   # variant: events moved by 102 ms (header)
# tracking variants: shift of the events in samples, and which envelopes
TRACKS = {k: (v, "env") for k, v in SHIFTS.items()} | {"15 Hz envelope": (0, "env15")}
SPLICE = "filter at splices"    # variant: filters stop 51 samples before each boundary event
MAX_BAD = {"methods": 2, "code": 1, "none": 49}       # most bad channels a kept epoch may have

_files: dict[str, dict] = {}


def files(version: str = VERSION) -> dict:
    """Every file of a snapshot: size, checksum id and pinned address, by path."""
    if version not in _files:
        q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, version))
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
        r.raise_for_status()
        _files[version] = {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}
    return _files[version]


def read(path: str, version: str = VERSION) -> bytes:
    """A whole file of the snapshot, in memory, with its size checked."""
    f = files(version)[path]
    for attempt in range(4):
        try:
            r = requests.get(f["urls"][0], timeout=300)
            r.raise_for_status()
            if len(r.content) == f["size"]:
                return r.content
        except requests.RequestException:
            if attempt == 3:
                raise
            time.sleep(2 * 3 ** attempt)     # 2, 6, 18 s
    raise OSError(f"{path}: size differs from the snapshot's")


def read_tsv(path: str) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(read(path)), sep="\t")


def read_mat(path: str) -> dict:
    return loadmat(io.BytesIO(read(path)), squeeze_me=True, struct_as_record=False)


def participants() -> pd.DataFrame:
    return read_tsv("participants.tsv").set_index("participant_id")


def name_reports() -> pd.DataFrame:
    """name_quest.mat: names reported per block, by condition, and name length in ms."""
    q = read_mat("stimuli/name_quest.mat")["name_quest"]
    df = pd.DataFrame([{k: int(getattr(x, k)) for k in ("subj", "both", "omni", "beam", "len")} for x in q])
    df.index = [f"sub-{s:03d}" for s in df.subj]
    return df


def stimuli() -> dict:
    s = {"env": {(k, b): read_mat(f"stimuli/sig{k}_{b}.mat")[f"sig{k}"].astype(float)
                 for k in (1, 2) for b in range(1, 6)}}
    n, c = read_mat("stimuli/name_time.mat"), read_mat("stimuli/control_time.mat")
    # c1 and c2 hold the times of words in story 1 and story 2, seconds from block start
    s["name"] = {k: n[f"name_time_c{k}"] for k in (1, 2)}
    s["control"] = {k: c[f"control_time_c{k}"] for k in (1, 2)}
    s["control_order"] = read_mat("stimuli/control_envelope_order.mat")["rand_array"].astype(int)
    return s


def audio(block: int) -> tuple[int, np.ndarray]:
    """Rate and samples x (left, right) of a block's audio, which only version 1.1.0 holds."""
    from scipy.io import wavfile
    return wavfile.read(io.BytesIO(read(f"stimuli/Block_{block}_32k.wav", "1.1.0")))


def recording(sub: str) -> tuple[np.ndarray, pd.DataFrame, np.ndarray, list[str]]:
    """EEG (channels x samples, uV), events (0-based `sample`), channel positions and names."""
    base = f"sub-{sub[-3:]}/eeg/sub-{sub[-3:]}_{TASK}_eeg"
    eeg = read_mat(base + ".set")["EEG"]
    x = np.frombuffer(read(base + ".fdt"), "<f4").reshape(int(eeg.pnts), int(eeg.nbchan)).T
    ev = pd.DataFrame([{"type": e.type, "sample": e.latency - 1} for e in eeg.event])
    xyz = np.array([[c.X, c.Y, c.Z] for c in eeg.chanlocs], float)   # x forward, y left, z up
    return x, ev, xyz, [c.labels for c in eeg.chanlocs]


def ica(sub: str):
    m = read_mat(f"sourcedata/{sub}_ica_weights_and_badcomps.mat")["icaw_badcomps"]
    return m.icawinv, m.icaweights @ m.icasphere, np.atleast_1d(m.badcomps).astype(int) - 1


def clean(x: np.ndarray, winv, w, bad) -> np.ndarray:
    """Back-project all but the rejected components."""
    keep = np.setdiff1d(np.arange(w.shape[0]), bad)
    return ((winv[:, keep] @ w[keep]).astype("f4") @ x).astype("f4")


def windowed_sinc(order: int, cutoff: float, highpass: bool = False) -> np.ndarray:
    n = np.arange(order + 1) - order / 2
    b = np.sinc(2 * cutoff / FS * n) * np.hamming(order + 1)
    b /= b.sum()
    if highpass:
        b = -b
        b[order // 2] += 1
    return b


def splices(x: np.ndarray, ev: pd.DataFrame) -> list[int]:
    """Where the recording jumps near each boundary event, in samples from the first sample after
    the event: the largest sample-to-sample change, summed over channels, within 200 samples."""
    out = []
    for a, _ in segments(ev, x.shape[1])[1:]:
        if a >= 201:
            jump = np.abs(np.diff(x[:, a - 201:a + 200].astype(float), axis=1)).sum(0)
            out.append(int(jump.argmax()) - 200)
    return out


def segments(ev: pd.DataFrame, n: int, move: int = 0) -> list[tuple[int, int]]:
    """Continuous stretches between boundary events (half samples round up, as in firfilt)."""
    cut = np.floor(ev.loc[ev.type == "boundary", "sample"].to_numpy(float) + 0.5).astype(int) + move
    edges = np.unique(np.r_[0, cut[(cut > 0) & (cut < n)], n])
    return list(zip(edges[:-1], edges[1:]))


def filt(x: np.ndarray, b: np.ndarray, segs) -> np.ndarray:
    y = np.empty_like(x)
    h = (len(b) - 1) // 2
    for a, z in segs:
        n = sfft.next_fast_len(z - a + 2 * h + len(b), real=True)
        fb = sfft.rfft(b, n)
        for c in range(x.shape[0]):
            s = np.pad(x[c, a:z].astype(float), h, mode="edge")
            y[c, a:z] = sfft.irfft(sfft.rfft(s, n) * fb, n)[2 * h:2 * h + z - a]
    return y


def spline_matrix(xyz: np.ndarray, good: np.ndarray, bad: np.ndarray) -> np.ndarray:
    """Weights that give the bad channels from the good ones."""
    u = xyz / np.linalg.norm(xyz, axis=1, keepdims=True)

    def g(c):
        return sum((2 * n + 1) / (n * (n + 1)) ** 4 * eval_legendre(n, np.clip(c, -1, 1))
                   for n in range(1, 8)) / (4 * np.pi)
    k = good.size
    inv = np.linalg.pinv(np.vstack([g(u[good] @ u[good].T), np.ones(k)]))[:, :k]
    centre = np.eye(k) - 1 / k
    return g(u[bad] @ u[good].T) @ inv @ centre + 1 / k


def erps(ep: np.ndarray, types: np.ndarray, xyz: np.ndarray, rule: str) -> tuple[dict, dict]:
    """Average ERPs per word type after the channel and epoch rejection rule."""
    ep = ep.copy()
    bad = (np.ptp(ep, axis=2) > 150) if rule != "none" else np.zeros(ep.shape[:2], bool)
    always = bad.mean(0) > 0.30
    bad[:, always] = False
    nbad = bad.sum(1)
    keep = nbad <= MAX_BAD[rule]
    for i in np.flatnonzero(keep & ((nbad > 0) | always.any())):
        b = np.flatnonzero(bad[i] | always)
        g = np.setdiff1d(np.arange(ep.shape[1]), b)
        ep[i, b] = spline_matrix(xyz, g, b) @ ep[i, g]
    out = {}
    for name, sel in {"name": ("omni", "beam"), "control": ("c_omni", "c_beam"), "omni": ("omni",),
                      "beam": ("beam",), "c_omni": ("c_omni",), "c_beam": ("c_beam",)}.items():
        k = keep & np.isin(types, sel)
        out[name] = ep[k].mean(0).astype("f4")
    info = {"rejected": int((~keep).sum()), "interpolated_1": int((keep & (nbad == 1)).sum()),
            "interpolated_2": int((keep & (nbad == 2)).sum()), "channels_always": int(always.sum()),
            "kept_name": int((keep & np.isin(types, CONDS)).sum()),
            "kept_control": int((keep & ~np.isin(types, CONDS)).sum())}
    return out, info


def xcorr_mean(eeg: np.ndarray, envs: dict[str, np.ndarray], groups: dict[str, np.ndarray]) -> dict:
    """Mean normalised cross-correlation over segments.

    eeg: segments x channels x samples, segment mean removed; envs: segments x samples. A positive
    lag means that the EEG follows the envelope; each pair is divided by the root of the product
    of the energies (MATLAB xcorr, 'coeff'). Returns {envelope: {group: channels x lags}}.
    """
    n = sfft.next_fast_len(eeg.shape[2] + MAXLAG + 1, real=True)
    fe = sfft.rfft(eeg.astype(float), n, axis=2)
    ee = np.sqrt((eeg.astype(float) ** 2).sum(2))
    out = {}
    for k, v in envs.items():
        cc = sfft.irfft(fe * np.conj(sfft.rfft(v, n, axis=1))[:, None], n, axis=2)
        cc = np.concatenate([cc[..., -MAXLAG:], cc[..., :MAXLAG + 1]], axis=2)
        cc /= (ee * np.sqrt((v ** 2).sum(1))[:, None])[..., None]
        out[k] = {g: cc[s].mean(0) for g, s in groups.items()}
    return out


def participant(sub: str, order_index: int, attended: int, stim: dict) -> dict:
    """Everything the claims need from one participant.

    attended: 1 or 2, the attended story. order_index: the participant's row in
    control_envelope_order (the included participants in order, code bjh_07_create_struct_xcorr.m).
    """
    ignored = 3 - attended
    raw, ev, xyz, labels = recording(sub)
    winv, w, bad = ica(sub)
    out = {"sub": sub, "labels": labels, "xyz": xyz, "n_samples": raw.shape[1], "badcomps": len(bad),
           "raw_sd": float(np.median(raw[:, ::50].std(1))),
           "ica_error": float(np.abs(winv @ w - np.eye(len(w))).max())}
    out["splices"] = splices(raw, ev)                            # the calibration's end, then the five blocks
    out["first_boundary"] = segments(ev, raw.shape[1])[0][1]     # samples before the first boundary event
    x = clean(raw, winv, w, bad)
    del raw
    cuts = {"boundary": segments(ev, x.shape[1]), "splice": segments(ev, x.shape[1], -51)}
    starts = ev.loc[ev.type == "StartTrigger", "sample"].to_numpy(int)
    names = ev[ev.type.isin(CONDS)]
    nm, cond = names["sample"].to_numpy(int), names.type.to_numpy(str)
    out |= {"starts": starts, "cond": cond, "names": nm}
    # names in the events against the deposited name times of the ignored story
    expected = np.concatenate([starts[b + 1] + np.floor(stim["name"][ignored][b] * FS + 0.5) for b in range(4)])
    out["name_error"] = nm - expected if len(nm) == len(expected) else None
    # control words: block start plus the control time in the ignored story (bjh_05_add_control_events.m)
    ctl = np.concatenate([starts[b + 1] + np.floor(stim["control"][ignored][b] * FS + 0.5)
                          for b in range(4)]).astype(int)
    ctl_cond = np.array(["c_" + c for c in cond])     # same condition per block of ten

    # P3
    types = np.r_[cond, ctl_cond]
    out["erp"], out["erp_info"] = {}, {}
    lp, hp = windowed_sinc(660, 11.25), windowed_sinc(16500, 0.05, True)

    def word_erps(y, label, shift, rules):
        at = np.r_[nm, ctl] + shift
        ep = np.stack([y[:, t + EPOCH[0]:t + EPOCH[1]] for t in at]).astype(float)
        ep -= ep[:, :, TIMES <= 0].mean(2, keepdims=True)     # -500 to 0 ms, both ends included
        for rule in rules:
            out["erp"][label, rule], out["erp_info"][label, rule] = erps(ep, types, xyz, rule)

    y = filt(filt(x, lp, cuts["splice"]), hp, cuts["splice"])
    word_erps(y, SPLICE, 0, ("methods",))
    # response to the start of the sound, at the five block starts (no rejection)
    ep = np.stack([y[:, t + EPOCH[0]:t + EPOCH[1]] for t in starts]).astype(float)
    base = (TIMES >= -90) & (TIMES <= 0)                      # after the splice at -102 ms
    out["block_onset"] = (ep - ep[:, :, base].mean(2, keepdims=True)).astype("f4")
    y = filt(filt(x, lp, cuts["boundary"]), hp, cuts["boundary"])
    for label, shift in SHIFTS.items():
        word_erps(y, label, shift, MAX_BAD if shift == 0 else ("methods",))
    del y

    # tracking
    x -= x.mean(0, keepdims=True)
    lp, hp = windowed_sinc(440, 16.875), windowed_sinc(1650, 0.5, True)
    order = stim["control_order"][order_index] - 1    # segments x blocks
    out["track"], out["name_track"] = {}, {}
    def track(y, label, shift, env):
        blocks = {k: [] for k in ("attended", "ignored", "control")}
        for b in range(5):
            t0 = starts[b] + shift
            e = y[:, t0:t0 + 120 * SEG].reshape(49, 120, SEG).transpose(1, 0, 2)
            e = e - e.mean(2, keepdims=True)
            a, i = (env[k, b + 1][:120 * SEG].reshape(120, SEG) for k in (attended, ignored))
            cc = xcorr_mean(e, {"attended": a, "ignored": i, "control": a[order[:, b]]}, {"all": slice(None)})
            for k in blocks:
                blocks[k].append(cc[k]["all"])
        out["track"][label] = {k: np.stack(v).astype("f4") for k, v in blocks.items()}
        for offset in (0, 1) if label == "none" else (0,):
            res = {}
            for when, first in (("before", -SEG), ("after", 300)):
                e = np.stack([y[:, t + shift + first:t + shift + first + SEG] for t in nm])
                e = e - e.mean(2, keepdims=True)
                n0 = (nm - np.repeat(starts[1:], 10)) - 1 + offset + first     # the code's index
                envs = {role: np.stack([env[k, 2 + j // 10][n0[j]:n0[j] + SEG] for j in range(40)])
                        for role, k in (("attended", attended), ("ignored", ignored))}
                cc = xcorr_mean(e, envs, {"all": slice(None), "omni": cond == "omni", "beam": cond == "beam"})
                for role in cc:
                    for g in cc[role]:
                        res[role, g, when] = cc[role][g].astype("f4")
            out["name_track"][label, offset] = res

    y = filt(filt(x, lp, cuts["splice"]), hp, cuts["splice"])
    track(y, SPLICE, 0, stim["env"])
    y = filt(filt(x, lp, cuts["boundary"]), hp, cuts["boundary"])
    del x
    for label, (shift, which) in TRACKS.items():
        track(y, label, shift, stim[which])
    return out


def block_envelopes(block: int) -> dict:
    """Envelopes made from a block's audio (1.1.0), one per side: with the order 4 filter of the
    code's extract_envelope.m ("code") and with a true 15 Hz low-pass ("env15"); and when the sound
    starts, in ms (first sample above 1% of the side's largest)."""
    fs, w = audio(block)
    out = {"code": {}, "env15": {}, "sound_start": {}}
    for k in (1, 2):
        x = w[:, k - 1].astype(float)
        out["code"][k, block] = envelope(x, fs, sinc_lowpass(4, 15, fs))
        out["env15"][k, block] = envelope(x, fs, sinc_lowpass(21120, 15, fs))
        out["sound_start"][k, block] = float(np.argmax(np.abs(x) > 0.01 * np.abs(x).max()) / fs * 1000)
    return out


def audio_envelopes(workers: int = 4) -> dict:
    """`block_envelopes` of the five blocks, in parallel processes (up to 2 GB each)."""
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context

    with ProcessPoolExecutor(workers, mp_context=get_context("spawn")) as pool:
        parts = list(pool.map(block_envelopes, range(1, 6)))
    return {name: {k: v for p in parts for k, v in p[name].items()} for name in parts[0]}


def load_all(subs: list[str], attended: dict[str, int], stim: dict, workers: int = 4) -> list[dict]:
    """`participant` for each, in parallel processes with one linear-algebra thread each (about
    1.2 GB and 12 s per participant)."""
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context

    with ProcessPoolExecutor(workers, mp_context=get_context("spawn")) as pool:
        jobs = [pool.submit(participant, s, i, attended[s], stim) for i, s in enumerate(subs)]
        return [j.result() for j in jobs]


# Measures

def movmean(x: np.ndarray, k: int = 50) -> np.ndarray:
    """MATLAB movmean along the last axis: k/2 samples before, k/2 - 1 after, shrinking at the ends."""
    c = np.concatenate([np.zeros(x.shape[:-1] + (1,)), np.cumsum(x, -1, dtype=float)], -1)
    i = np.arange(x.shape[-1])
    a, z = np.maximum(i - k // 2, 0), np.minimum(i + k // 2, x.shape[-1])
    return (c[..., z] - c[..., a]) / (z - a)


def in_window(lo: float, hi: float, axis: np.ndarray = TIMES) -> np.ndarray:
    return (axis >= lo) & (axis <= hi)


def p3(erp_pz: np.ndarray) -> tuple[float, float]:
    """Latency (ms) and amplitude (uV) of the P3 of one smoothed ERP."""
    w = np.flatnonzero(in_window(*P3_WIN))
    lat = TIMES[w[np.argmax(erp_pz[w])]]
    return float(lat), float(erp_pz[in_window(lat - 50, lat + 50)].mean())


def magnitude(cc: np.ndarray) -> np.ndarray:
    """SD over channels (divided by N) at each lag; channels are the second-last axis."""
    return cc.std(axis=-2)


def tracking_value(cc: np.ndarray) -> np.ndarray:
    return magnitude(cc)[..., in_window(0, 500, LAGS)].mean(-1)


def signrank(d, tail: str = "both") -> dict:
    """Wilcoxon signed-rank test by the normal approximation, as MATLAB's signrank (header).

    Zero differences are dropped and the variance adjusted for ties. `z`, `p` are the main form (a
    continuity correction of 0.5 for a one-sided test, none for a two-sided one); `z_other`,
    `p_other` the other form.
    """
    d = np.asarray(d, float)
    d = d[d != 0]
    n = d.size
    r = stats.rankdata(np.abs(np.round(d, 12)))
    _, t = np.unique(r, return_counts=True)
    dev = r[d > 0].sum() - n * (n + 1) / 4
    sd = np.sqrt((n * (n + 1) * (2 * n + 1) - (t ** 3 - t).sum() / 2) / 24)

    def zp(correct):
        c = 0.0
        if correct:
            c = {"right": 0.5, "left": -0.5, "both": 0.5 * np.sign(dev)}[tail]
        z = (dev - c) / sd
        return z, {"right": stats.norm.sf(z), "left": stats.norm.cdf(z), "both": 2 * stats.norm.sf(abs(z))}[tail]
    (z, p), (z2, p2) = zp(tail != "both"), zp(tail == "both")
    return {"z": float(z), "p": float(p), "z_other": float(z2), "p_other": float(p2), "n": n,
            "median": float(np.median(d)) if n else 0.0}


# Checks of the files

def snippet(sub: str, channel: int = 0, start: int = 365054, seconds: int = 60) -> np.ndarray:
    """One channel for some seconds of a recording (start of block 2), by a range request."""
    f = files()[f"{sub}/eeg/{sub}_{TASK}_eeg.fdt"]
    row = 49 * 4
    a = start * row
    r = requests.get(f["urls"][0], timeout=300,
                     headers={"Range": f"bytes={a}-{a + row * FS * seconds - 1}"})
    r.raise_for_status()
    return np.frombuffer(r.content, "<f4").reshape(-1, 49)[:, channel]


def sinc_lowpass(order: int, cutoff: float, fs: float) -> np.ndarray:
    n = np.arange(order + 1) - order / 2
    b = np.sinc(2 * cutoff / fs * n) * np.hamming(order + 1)
    return b / b.sum()


def envelope(audio: np.ndarray, fs: int, b: np.ndarray) -> np.ndarray:
    """The steps of the code's extract_envelope.m, with low-pass filter b, centred."""
    from scipy.signal import fftconvolve, hilbert, resample_poly
    n = sfft.next_fast_len(len(audio))
    d = np.r_[np.diff(fftconvolve(np.abs(hilbert(audio, n)[:len(audio)]), b, "same")), 0]
    return resample_poly(np.maximum(d, 0), FS, fs)
