"""Loading and measures for OpenNeuro ds005415 (snapshot 1.0.0), the "Numbers" sEEG dataset of Rockhill et al. (2024).

Where the parameters come from. M1 to M11 are the method items at the top of claims/rockhill-2024.yaml, which cite the
paper's Methods or its code (github.com/alexrockhill/numbers at ccbf710). In this file:
- channels, average reference, 1000 Hz: M1. Trials, rejection epochs of -2.5 to 2 s, linear detrend, the
  rule for channels that cause many rejections: M2 (utils.reject_epochs).
- 50 Morlet frequencies with 7 cycles, the 0.1 to 40 Hz voltage row, median and standard deviation over -2.5 to 2 s: M3.
- stimulus and inter-trial windows: M4, M5. Time zero of a sound is its end (M4; Results, Classification of auditory
  representation formats, paragraph 1; confirmed in questions/rockhill-2024.yaml), its onset a variant. Sound durations: 00_ieeg_preprocessing.py, BEEP_DURATIONS, SOUND_DURATIONS.
- six shuffled folds, 50 whitened components, linear SVC with C = 1: M6. Threshold 27/40: M7. Labels: M8.
- images and cluster tests: M11, with MNE's cluster definition (4-neighbour lattice, positive and negative apart, the
  cluster's sum of t compared with the largest absolute sum of each permutation, the observed data counted as one).
Standard choices that do not come from the paper:
- the spectrograms are read every 4 ms (DECIM), not every 1 ms, for the PCA and the cluster tests, and the median and
  standard deviation every 4 ms too; window edges and event times are rounded to that grid (2 ms at most). The
  notebook compares accuracies at 1 and 4 ms.
- a trial whose amplitude equals the rejection threshold is kept (the code rejects amplitudes above it). autoreject often
  returns the amplitude of one trial as the threshold, so the comparison allows a relative rounding error of 1e-6.
- PCA is computed from the trial by trial Gram matrix, which gives the exact components; the code uses a randomized
  solver. With fewer than 51 training spectrograms the components are limited to the rank (training trials - 1).
- event times are moved to the recording's clock (clock_offset below), because the events files give times from 5 s
  before the first event of a cropped recording. This corrects the files and is not a choice of the paper.
- wavelets are applied in the frequency domain as untruncated Gaussians (MNE cuts them at 5 standard deviations).
"""
import gzip
import io
import json
import multiprocessing as mp
import os
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ[_v] = "1"                            # one thread per process; contacts run in parallel

import numpy as np
import pandas as pd
import requests
import scipy.fft as sfft
from numba import njit
from sklearn.svm import SVC

DATASET, TAG = "ds005415", "1.0.0"
PAPER = "rockhill-2024"
SUBJECTS = "72 73 78 79 80 82 83 84 85 86 90 91 92".split()
FORMATS = ["arabic", "dots", "spoken", "beeps"]
FREQS = np.concatenate([np.linspace(1, 10, 10), np.logspace(np.log(11), np.log(250), 40, base=np.e)])
N_CYCLES = 7.0
FS = 1000
DECIM = 4
BEEP_DURATIONS = [0.130612, 0.600816, 1.071020, 1.541224, 2.011429]
SOUND_DURATIONS = [1.175510, 1.097143, 1.123265, 1.201633, 1.280000, 1.201633, 1.280000, 1.044898, 1.280000]
THRESH = 27 / 40
# Contacts the paper's code lists as epileptogenic (params.py, EXCLUDE_CH, at ccbf710), as electrode:numbers. The code has the
# step that would drop them commented out (09_plot_classifier.py) and the paper reports no exclusion, so they are kept; the
# notebook shows every claim without them. The list has none for sub-84, 85, 86, 90, 91 and 92.
LISTED = {
    "72": "RENT:1-5 RAMY:1-5 RAH:1-5 LPH:1-3 LAH:1-4,10-13 LTP:1-4 LSMA:1-2 LHSESH:6-8",
    "73": "LAHIPP:1-8 LPLANINS:3-9,12-13 LHG:8-10 LPOSTHP:1-5,7-12 LENT:7-9 LAMY:1-7 RPHIPP:1-5 RAHIPP:1-4 RAMY:1-5",
    "78": "RAHIPP:1-6 RITG:1-6 RENT:1-8 RSTGPHIP:2-6 RAMY:1-9 RTPOPCING:1-3 LAHIPP:1-5 ROFC:6-13 RMFGACING:7-15",
    "79": "LITG:9-12 LAMY:1-2 LAH:1-3 LPH:1-3 LTP:1-5 LSMAINS:9-13 LACING:2-8 RAHIPP:1-4 RSTGPH:2-4 RAMY:1-2",
    "80": "LENC:1-7 LENT:6-8 LAH:1-2 LSTGPH:1-4 LAMY:1-2 LPCIN:1-2",
    "82": "LAHIP:1-4 LSTGPHIP:1-5 RSTGAHIP:1-4 RSTGPHIP:1-4 LFUSIENT:1-3 LTP:2-3",
    "83": "LAHIP:1-3 LENT:1-10 LTP:1-7 LPLAN-INS:3-8 LHESCHL:2-8 LSTG-PHIP:1-14 LOFC:1-12 RAMY:1-5,8-12",
}
TIMES = np.arange(-1000, 1001, DECIM) / FS
IGNORE = ("unknown", "unsegmented", "ventricle", "cerebellum", "choroid-plexus", "vessel", "csf", "stem", "vent",
          "wm-hypointensities", "optic-chiasm", "cc_")


def seed(claim, extra=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + extra


# --- files ---------------------------------------------------------------------------------------------------------
_files = {}


def files():
    """The snapshot's files: name -> {size, id, urls}."""
    if not _files:
        q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }' % (DATASET, TAG)
        r = _retry(lambda: requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120))
        _files.update({f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]})
    return _files


def _retry(fn, n=6):
    for k in range(n):
        try:
            r = fn()
            r.raise_for_status()
            return r
        except requests.RequestException:
            if k == n - 1:
                raise
            time.sleep(2 ** k)


def read(name, start=None, stop=None):
    """Bytes of a file of the snapshot, at its pinned address."""
    h = {} if start is None else {"Range": f"bytes={start}-{stop - 1}"}
    return _retry(lambda: requests.get(files()[name]["urls"][0], headers=h, timeout=120)).content


def tsv(name):
    return pd.read_csv(io.StringIO(read(name).decode("utf-8-sig")), sep="\t")


def ieeg_name(sub, what):
    return f"sub-{sub}/ieeg/sub-{sub}_{what}"


def listed(sub):
    """Names of the participant's contacts in the code's list of epileptogenic contacts."""
    out = []
    for item in LISTED.get(sub, "").split():
        electrode, spans = item.split(":")
        for span in spans.split(","):
            a, b = map(int, span.split("-"))
            out += [f"{electrode}{k}" for k in range(a, b + 1)]
    return out


def tables(sub):
    t = {k: tsv(ieeg_name(sub, f"task-numbers_run-1_{k}.tsv")) for k in ("channels", "events")}
    t["electrodes"] = tsv(ieeg_name(sub, "space-ACPC_electrodes.tsv"))
    t["beh"] = tsv(f"sub-{sub}/beh/sub-{sub}_task-numbers_run-1_beh.tsv")
    t["sidecar"] = json.loads(read(ieeg_name(sub, "task-numbers_run-1_ieeg.json")))
    return t


def duration(kind, number):
    if kind == "beeps":
        return BEEP_DURATIONS[int(number) - 1]
    if kind == "spoken":
        return SOUND_DURATIONS[int(number) - 1]
    return 0.0


def trials(sub, t, offset=0.0, late=False, as_filed=False):
    """One row per trial with a photodiode event, times in seconds of the recording: fixation, stimulus onset, `cue`
    (the code's time zero, the end of the sound for auditory trials), format, number, catch flag. `offset` is added to
    the times of the events file (clock_offset). With `late`, the photodiode edge the files call FixationOnset is the
    stimulus (clock_offset), so each trial moves earlier by its fixation to stimulus time (about 1.1 s). Behaviour rows and events are paired in order, as in the code
    (utils.load_df). In sub-84 the events are one trial late against the behaviour rows, so they are paired by the
    photodiode sample (`pd_parser_sample`). With as_filed, times and pairs are those of the files."""
    ev, beh = t["events"], t["beh"]
    if "pd_parser_sample" in beh:
        beh = beh[beh.pd_parser_sample.notna()]
    beh = beh.reset_index(drop=True)
    fix, cue, start = (ev[ev.trial_type == k].onset.values for k in ("FixationOnset", "Cue", "Cue Start"))
    onset = cue.copy()
    for k, (f, c) in enumerate(zip(fix, cue)):
        s = start[(start > f) & (start <= c)]
        if len(s):
            onset[k] = s[0]
    if as_filed:
        offset = 0.0
    elif sub == "84":
        fix, onset, beh = fix[:-1], onset[:-1], beh.iloc[1:].reset_index(drop=True)
        assert np.allclose(fix * 1000, beh.pd_parser_sample, atol=1)
        cue = onset + np.array([duration(k, n) for k, n in zip(beh.trial_type, beh.number)])
    if late and not as_filed:
        lag = np.where(beh.response_trial.astype(bool), np.median(onset - fix), onset - fix)
        fix, onset, cue = fix - lag, onset - lag, cue - lag
    return pd.DataFrame(dict(fixation=fix + offset, onset=onset + offset, cue=cue + offset, format=beh.trial_type,
                             number=beh.number, catch=beh.response_trial.astype(bool)))


def used_channels(t):
    """Good sEEG channels with a position (M1)."""
    pos = t["electrodes"].dropna(subset=["x", "y", "z"]).set_index("name")
    ch = t["channels"]
    names = [n for n in ch[(ch.type == "SEEG") & (ch.status == "good")].name if n in pos.index]
    return names, pos.loc[names, ["x", "y", "z"]].values


def edf_header(sub):
    name = ieeg_name(sub, "task-numbers_run-1_ieeg.edf")
    h = read(name, 0, 256)
    n = int(h[252:256])
    H = read(name, 256, 256 + 256 * n)
    out, p = dict(n=n, nrec=int(h[236:244]), dur=float(h[244:252]), offset=256 * (n + 1)), 0
    for k, w in (("label", 16), ("trans", 80), ("unit", 8), ("pmin", 8), ("pmax", 8), ("dmin", 8), ("dmax", 8),
                 ("prefilter", 80), ("ns", 8)):
        out[k] = [H[p + i * w:p + (i + 1) * w].decode("latin1").strip() for i in range(n)]
        p += n * w
    out["ns"] = np.array(out["ns"], int)
    return out


def edf_sizes(sub):
    """Bytes per data record, records the header announces, records the file holds."""
    h = edf_header(sub)
    per = int(h["ns"].sum()) * 2
    return per, h["nrec"], (files()[ieeg_name(sub, "task-numbers_run-1_ieeg.edf")]["size"] - h["offset"]) / per, h["dur"]


def load_recording(sub, t, names, threads=8):
    """The whole recording in memory, read as ranges of the EDF file: the used channels in microvolts at 1000 Hz,
    average referenced (float32); the eight auxiliary channels (EKG and reserve inputs, one or two of which carry the
    photodiode), at 1000 Hz; and the original sampling rate."""
    from scipy.signal import resample_poly
    name, h = ieeg_name(sub, "task-numbers_run-1_ieeg.edf"), edf_header(sub)
    ch = list(t["channels"].name)
    lab = [x.replace(" ", "") for x in h["label"][:-1]]        # the EDF labels are cut to 16 characters: "LTP1-20000"
    assert len(lab) == len(ch) and all(x.startswith(c.replace(" ", "") + "-2000"[:max(0, 16 - len(c.replace(" ", "")))])
                                       for x, c in zip(lab, ch)), "channel order"
    aux = [c for c in ch if c.upper().startswith(("EKG", "RES"))]
    idx = np.array([ch.index(n) for n in list(names) + aux])
    spr = h["ns"][0]
    assert (h["ns"][:-1] == spr).all()
    fs = round(spr / h["dur"])
    rec_bytes = int(h["ns"].sum()) * 2
    raw = np.empty((len(idx), h["nrec"] * spr), "int16")
    step = max(1, 32_000_000 // rec_bytes)

    def fetch(a):
        b = min(a + step, h["nrec"])
        buf = np.frombuffer(read(name, h["offset"] + a * rec_bytes, h["offset"] + b * rec_bytes), "<i2")
        d = buf.reshape(b - a, -1)[:, :(h["n"] - 1) * spr].reshape(b - a, h["n"] - 1, spr)[:, idx]
        raw[:, a * spr:b * spr] = d.transpose(1, 0, 2).reshape(len(idx), -1)
    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(fetch, range(0, h["nrec"], step)))
    n = len(names)
    x = np.empty((n, raw.shape[1] * FS // fs), "float32")

    def convert(k):
        i = idx[k]
        g = (float(h["pmax"][i]) - float(h["pmin"][i])) / (float(h["dmax"][i]) - float(h["dmin"][i]))
        row = raw[k].astype("float32") * np.float32(g)
        x[k] = row if fs == FS else resample_poly(row, FS, fs)
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(convert, range(n)))
    y = raw[n:, ::fs // FS].astype("float32")
    del raw
    x -= x.mean(0, keepdims=True)
    return x, dict(zip(aux, y)), fs


def photodiode_scores(aux, fixation):
    """For every offset (2 ms steps) that could be added to the fixation times, the size of the step in each auxiliary
    channel at the shifted times (mean of the 100 ms after minus the 100 ms before, in standard deviations, summed over
    trials and divided by the square root of their number). Returns offsets, {channel: scores}."""
    f, k = np.round(fixation * 500).astype(int), 50
    out = {}
    for c, y in aux.items():
        y = y[::2].astype(float)
        cs = np.concatenate([[0], np.cumsum(y - y.mean())])
        st = np.zeros(len(y))
        st[k:len(y) - k] = (cs[2 * k:len(y)] - 2 * cs[k:len(y) - k] + cs[:len(y) - 2 * k]) / k
        if st.std() == 0:
            continue
        st /= st.std()
        offs = np.arange(0, max(1, len(y) - f.max() - 150))
        out[c] = sum(st[e + offs] for e in f) / np.sqrt(len(f))
    return offs / 500, out


def step_times(y, marks, reach=500, width=30):
    """For each marked time (s), the lag (ms, within `reach`) at which channel y has its largest step in the direction of the
    median step at the marks (mean of the `width` ms after minus the `width` ms before)."""
    cs = np.concatenate([[0], np.cumsum(y.astype(float) - y.mean())])
    lags = np.arange(-reach, reach + 1)
    m = np.round(marks * FS).astype(int)
    m = m[(m > reach + width) & (m < len(y) - reach - width)]
    st = np.stack([(cs[k + lags + width] - 2 * cs[k + lags] + cs[k + lags - width]) / width for k in m])
    near = np.median(st[:, np.abs(lags) < 60], 0)
    return lags[(np.sign(near[np.abs(near).argmax()]) * st).argmax(1)]


EDGE = 0.020


def clock_offset(sub, t, aux, fs):
    """Seconds to add to the times of the events file to put them on the recording's clock, with its evidence.
    From the photodiode sample of the behaviour table where it exists (it is in samples of the original recording),
    else from the photodiode channel: the offset at which the fixation times meet its steps, less EDGE, the median lag
    of that measure behind the photodiode sample in the participants that have both (printed in the notebook)."""
    fix = t["events"].query("trial_type == 'FixationOnset'").onset.values
    offs, sc = photodiode_scores(aux, fix)
    ch = max(sc, key=lambda c: np.abs(sc[c]).max())
    k = np.abs(sc[ch]).argmax()
    away = np.abs(offs - offs[k]) > 1
    r = dict(sub=sub, channel=ch, photodiode=offs[k], score=abs(sc[ch][k]), next_best=np.abs(sc[ch][away]).max(), as_filed=abs(sc[ch][0]))
    if "pd_parser_sample" in t["beh"]:
        p = t["beh"].pd_parser_sample.dropna().values / fs
        r["sample"] = float(np.median(p - fix)) if sub != "84" else float(np.median(p[1:] - fix[:-1]))
        r["offset"] = r["sample"]
        # the channel at the known offset, for participants where another step scores higher
        near = np.abs(offs - r["sample"]) < 0.1
        ch2 = max(sc, key=lambda c: np.abs(sc[c][near]).max())
        r.update(channel=ch2, photodiode=offs[near][np.abs(sc[ch2][near]).argmax()], score=np.abs(sc[ch2][near]).max(),
                 next_best=np.abs(sc[ch2][np.abs(offs - r["sample"]) > 1]).max(), as_filed=abs(sc[ch2][0]))
    else:
        r["offset"] = float(offs[k]) - EDGE
    # The photodiode is lit from fixation to stimulus (about 1.1 s). Steps of the channel 1.1 s before and after the marked
    # fixation, in units of the step at the mark; a step of the opposite sign before it means that the mark is the end
    # of the pulse, which is the stimulus.
    here = sc[r["channel"]][np.abs(offs - r["photodiode"]).argmin()]
    y = aux[r["channel"]]
    plain = ~trials(sub, t)["catch"].values
    f = trials(sub, t).fixation.values[plain] + r["photodiode"]
    f = f[(f > 2.5) & (f < len(y) / FS - 3)]

    def step(lag):
        a = np.round((f + lag) * FS).astype(int)
        return np.median([y[k + 10:k + 90].mean() - y[k - 90:k - 10].mean() for k in a])
    ref = step(0)
    r["before"], r["after"] = (max(-step(sg * (1.1 + d)) / ref for d in np.arange(-0.04, 0.041, 0.01)) for sg in (-1, 1))
    r["late"] = bool(r["before"] > 0.3 and r["before"] > 3 * r["after"])
    r["score"] = abs(here)
    lag = step_times(y, fix + r["offset"])          # trial by trial, on the corrected clock
    r["step_ms"] = np.percentile(lag, [5, 25, 50, 75, 95]).round().astype(int).tolist()
    r["within_20ms"] = float((np.abs(lag - np.median(lag)) <= 20).mean())
    return r


# --- rejection (M2) ------------------------------------------------------------------------------------------------
def rejection(x, fixation, names):
    """utils.reject_epochs with autoreject's global threshold. Returns the kept trials, the threshold (uV), the
    channels the rule marks bad and each trial's largest peak-to-peak amplitude over the channels (uV). The epochs are read every 4 ms (standard choice, to fit in memory)."""
    import mne
    from autoreject import get_rejection_threshold
    mne.set_log_level("ERROR")
    first = np.round(fixation * FS).astype(int) - 2500
    inside = (first >= 0) & (first + 4501 <= x.shape[1])
    n = np.arange(0, 4501, DECIM)
    A = np.stack([np.ones(4501), np.linspace(-1, 1, 4501)], 1)
    P = np.linalg.pinv(A)
    ep = np.empty((inside.sum(), len(x), len(n)), "float32")
    for k, s in enumerate(first[inside]):
        seg = x[:, s:s + 4501]
        ep[k] = seg[:, n] - ((seg @ P.T.astype("float32")) @ A[n].T.astype("float32"))
    ptp = np.ptp(ep, axis=2)
    ok = np.ones(len(names), bool)
    for step in range(2):
        info = mne.create_info([str(i) for i in np.flatnonzero(ok)], FS / DECIM, "seeg")
        e = mne.EpochsArray(ep[:, ok].astype("float64") * 1e-6, info, verbose=False)
        thr = get_rejection_threshold(e, random_state=0, verbose=False)["seeg"] * 1e6
        over = ptp > thr * (1 + 1e-6)
        over[:, ~ok] = False
        good = ~over.any(1)
        bad = over.sum(0) > good.sum() / 4
        if step == 1 or not bad.any():
            break
        ok &= ~bad
    keep = np.zeros(len(fixation), bool)
    keep[np.flatnonzero(inside)[good]] = True
    return keep, thr, [names[i] for i in np.flatnonzero(~ok)], ptp.max(1)


# --- spectrograms (M3 to M5) ---------------------------------------------------------------------------------------
class Spectrogram:
    """Power of one channel at the 50 frequencies, every `step` samples, with the voltage row first."""

    def __init__(self, x, xf, step=DECIM):
        self.step, self.xf = step, xf
        self.m = sfft.next_fast_len(-(-(len(x) + 6 * FS) // step))
        self.n = self.m * step
        self.X = sfft.fft(x, self.n)[:self.n // 2]
        self.nu = np.arange(self.n // 2) * FS / self.n

    def rows(self):
        """Yields (row, signal). Folding the spectrum before the inverse transform gives every step-th sample of the
        full-rate signal exactly."""
        yield 0, self.xf[::self.step]
        for k, f in enumerate(FREQS):
            s = f / N_CYCLES
            lo, hi = np.searchsorted(self.nu, [f - 6 * s, f + 6 * s])
            Y = self.X[lo:hi] * np.exp(-0.5 * ((self.nu[lo:hi] - f) / s) ** 2).astype("float32")
            Z = np.zeros(self.m, "complex64")
            for a in range(lo - lo % self.m, hi, self.m):
                p, q = max(lo, a), min(hi, a + self.m)
                Z[p - a:q - a] += Y[p - lo:q - lo]
            y = sfft.ifft(Z, overwrite_x=True) / self.step
            yield k + 1, y.real ** 2 + y.imag ** 2


def index(times, a, b, step=DECIM):
    """Indices into the rows (trials x points) of windows a..b (ms) around times (s), on the grid of `step` ms."""
    return np.round(times * FS / step).astype(int)[:, None] + np.arange(round(a / step), round(b / step) + 1)[None]


def mirror(n, times):
    """Indices that repeat an n-point period, each time reversed in time, `times` times."""
    fwd = np.arange(n)
    return np.concatenate([fwd if k % 2 == 0 else fwd[::-1] for k in range(times)])


ALL = ("stim", "iti_a", "iti_b", "stim_code", "iti_code", "stim_onset")


def spectrograms(x, xf, tables_, want=(ALL,), step=DECIM):
    """Normalised spectrograms (float32, trials x 51 x time) for each table of kept trials, a dict per table.
    stim: -1 to 1 s around `cue`; stim_onset: around stimulus onset; iti_a: M5 reading (a); iti_b: M5 reading (b);
    stim_code, iti_code: the final code's windows."""
    plan = []
    for tr, w in zip(tables_, want):
        fix, cue, on = tr.fixation.values, tr.cue.values, tr.onset.values
        base = index(fix, -510, -10, step)
        n = base.shape[1]
        ix = {"stim": index(cue, -1000, 1000, step), "stim_onset": index(on, -1000, 1000, step),
              "iti_a": base[:, mirror(n, 4)[:2000 // step + 1]], "iti_b": index(fix, -2010, -10, step)[:, -(2000 // step + 1):],
              "stim_code": index(cue, -250, 750, step), "iti_code": base[:, mirror(n, 2)[:1000 // step + 1]]}
        ix = {k: ix[k] for k in w}
        plan.append((index(fix, -2500, 2000, step), ix, {k: np.empty((len(fix), 51, v.shape[1]), "float32") for k, v in ix.items()}))
    for r, y in Spectrogram(x, xf, step).rows():
        for norm, ix, out in plan:
            z = y[norm]
            sd = z.std(1, keepdims=True)
            mid = z.shape[1] // 2
            med = np.partition(z, mid, axis=1)[:, mid:mid + 1] if z.shape[1] % 2 else np.median(z, 1, keepdims=True)
            for k, v in ix.items():
                out[k][:, r] = (y[v] - med) / sd
    return [p[2] for p in plan]


# --- classifier (M6) -----------------------------------------------------------------------------------------------
def folds(n, rng, k=6):
    """Shuffled K folds, as scikit-learn's KFold (the first n % k folds have one more)."""
    p = rng.permutation(n)
    return np.array_split(p, k)


def classify(G, y, n_comp, rng, image=False):
    """Mean accuracy over six folds from the Gram matrix G of the spectrograms (trials x trials). With image, also the
    weights that turn the training spectrograms of the last fold into the coefficient image."""
    acc, n = [], len(y)
    for test in folds(n, rng):
        train = np.setdiff1d(np.arange(n), test)
        K = G[np.ix_(train, train)]
        m = K.mean(0)
        Kc = K - m[None] - m[:, None] + m.mean()
        Kt = G[np.ix_(test, train)]
        Kt = Kt - Kt.mean(1, keepdims=True) - m[None] + m.mean()
        lam, U = np.linalg.eigh(Kc)
        q = min(n_comp, len(train) - 1)
        lam, U = lam[::-1][:q], U[:, ::-1][:, :q]
        s = np.sqrt(len(train) - 1)
        clf = SVC(kernel="linear").fit(U * s, y[train])
        acc.append((clf.predict(Kt @ U / lam * s) == y[test]).mean())
    if not image:
        return np.mean(acc)
    w = U @ (clf.coef_[0] / np.sqrt(lam))           # sum of coefficient x component, over training spectrograms
    full = np.zeros(n)
    full[train] = w - w.mean()                      # centring of the training data
    return np.mean(acc), full


def gram(a, b):
    X = np.concatenate([a, b]).reshape(len(a) + len(b), -1)
    return (X @ X.T).astype("float64"), np.repeat([0, 1], [len(a), len(b)])


# --- cluster tests (M11) -------------------------------------------------------------------------------------------
@njit(cache=False, nogil=True)
def _label(mask_val, nf, nt, thr, lab, parent, sums):
    """Labels clusters of values above thr (label > 0) and below -thr; returns the largest absolute sum."""
    k = 0
    for i in range(nf):
        for j in range(nt):
            p = i * nt + j
            v = mask_val[p]
            s = 1 if v > thr else (-1 if v < -thr else 0)
            if s == 0:
                lab[p] = 0
                continue
            a = 0
            if j > 0 and lab[p - 1] and mask_val[p - 1] * s > 0:
                a = lab[p - 1]
                while parent[a] != a:
                    a = parent[a]
            if i > 0 and lab[p - nt] and mask_val[p - nt] * s > 0:
                b = lab[p - nt]
                while parent[b] != b:
                    b = parent[b]
                if a == 0:
                    a = b
                elif a != b:
                    if b < a:
                        a, b = b, a
                    parent[b] = a
                    sums[a] += sums[b]
            if a == 0:
                k += 1
                a = k
                parent[a] = a
                sums[a] = 0.0
            lab[p] = a
            sums[a] += v
    best = 0.0
    for c in range(1, k + 1):
        if parent[c] == c and abs(sums[c]) > best:
            best = abs(sums[c])
    return best


@njit(cache=False, nogil=True)
def _max_stats(T, nf, nt, thr):
    n, m = T.shape
    lab, parent, sums = np.zeros(m, np.int32), np.zeros(m + 1, np.int32), np.zeros(m + 1)
    out = np.empty(n)
    for k in range(n):
        out[k] = _label(T[k], nf, nt, thr, lab, parent, sums)
    return out


def _clusters(t, thr):
    nf, nt = t.shape
    v = t.ravel().astype("float32")
    lab, parent, sums = np.zeros(v.size, np.int32), np.zeros(v.size + 1, np.int32), np.zeros(v.size + 1)
    _label(v, nf, nt, thr, lab, parent, sums)
    root = parent.copy()
    for c in range(1, len(root)):
        r = c
        while root[r] != r:
            r = root[r]
        root[c] = r
    L = root[lab]
    return L.reshape(nf, nt), sums


def one_sample_clusters(d, thr, seeds, n_perm=1024, alpha=0.01):
    """MNE's permutation_cluster_1samp_test on d (trials x freqs x times): one mask per seed, clusters at p <= alpha."""
    n, nf, nt = d.shape
    X = d.reshape(n, -1)
    ss = (X ** 2).sum(0)

    def tmap(S):
        return S / np.sqrt(np.maximum(ss - S ** 2 / n, 1e-12) * n / (n - 1))
    t = tmap(X.sum(0))
    L, sums = _clusters(t.reshape(nf, nt), thr)
    out = []
    for s in seeds:
        rng = np.random.default_rng(s)
        H = [np.abs(sums[np.unique(L[L > 0])]).max() if (L > 0).any() else 0.0]
        for a in range(0, n_perm - 1, 128):
            m = min(128, n_perm - 1 - a)
            signs = rng.choice(np.array([-1, 1], "float32"), size=(m, n))
            H.extend(_max_stats(tmap(signs @ X).astype("float32"), nf, nt, thr))
        H = np.sort(H)
        p = 1 - np.searchsorted(H, np.abs(sums) * (1 - 1e-6), side="left") / len(H)
        p[0] = 1
        out.append((p <= alpha)[L] & (L > 0))
    return out


def two_sample_clusters(a, b, thr, seed_, n_perm=1024, alphas=(0.01, 0.05)):
    """MNE's permutation_cluster_test (one-way F) on two groups of trials: a mask per alpha."""
    X = np.concatenate([a, b]).reshape(len(a) + len(b), -1)
    X = X - X.mean(0)
    n, na, nb = len(X), len(a), len(b)
    ss = (X ** 2).sum(0)

    def fmap(S):                                   # S: sum over group a of the centred data
        between = S ** 2 * (1 / na + 1 / nb)
        return between / np.maximum(ss - between, 1e-12) * (n - 2)
    g = np.zeros(n, "float32")
    g[:na] = 1
    L, sums = _clusters(fmap(g @ X).reshape(a.shape[1:]), thr)
    rng = np.random.default_rng(seed_)
    H = [sums[np.unique(L[L > 0])].max() if (L > 0).any() else 0.0]
    for k in range(0, n_perm - 1, 128):
        m = min(128, n_perm - 1 - k)
        G = np.stack([rng.permutation(g) for _ in range(m)])
        H.extend(_max_stats(fmap(G @ X).astype("float32"), *a.shape[1:], thr))
    H = np.sort(H)
    p = 1 - np.searchsorted(H, sums * (1 - 1e-6), side="left") / len(H)
    p[0] = 1
    return [(p <= al)[L] & (L > 0) for al in alphas]


# --- anatomy (M8) --------------------------------------------------------------------------------------------------
def labels(sub, xyz, radius=3.0):
    """The wmparc label of each contact, as 02_find_ch_pos.py: the label with the largest distance-weighted voxel count
    within 3 mm. Positions are scanner RAS in meters (ACPC)."""
    from mne._freesurfer import read_freesurfer_lut
    import nibabel as nib
    lut = {v: k for k, v in read_freesurfer_lut()[0].items()}
    img = nib.MGHImage.from_bytes(gzip.decompress(read(f"derivatives/freesurfer/sub-{sub}/mri/wmparc.mgz")))
    seg = np.asarray(img.dataobj).astype(int)
    inv = np.linalg.inv(img.affine)
    out = []
    g = np.stack(np.meshgrid(*[np.arange(-4, 5)] * 3, indexing="ij"), -1).reshape(-1, 3)
    for p in xyz * 1000:
        v = inv[:3, :3] @ p + inv[:3, 3]
        c = np.round(v).astype(int) + g
        c = c[((c >= 0) & (c < seg.shape)).all(1)]
        d = np.linalg.norm(c - v, axis=1)
        c, d = c[d < radius], d[d < radius]
        s = seg[tuple(c.T)]
        w = {r: ((1 - d[s == r] / 3) ** 3).sum() for r in np.unique(s) if r > 0}
        out.append(lut[max(w, key=w.get)] if w else "none")
    return out


# --- one participant -----------------------------------------------------------------------------------------------
SEEDS = [seed("fig3-significant-contact-counts", k) for k in (0, 1000, 2000, 3000, 4000)]
PERM_SEEDS = [seed("fig9-theta-to-beta-well-represented", k) for k in (0, 1000, 2000, 3000, 4000)]
_shared = {}


def _rng(seed_, sub, i, f):
    """The claim's seed, with a stream for each participant, contact and format."""
    return np.random.default_rng([seed_, int(sub), i, f])


def _contact(i):
    import mne
    from scipy import stats
    s = _shared
    sub, tr, tf, tm = s["sub"], s["tr"], s["filed"], s["marks"]
    x = s["x"][i]
    xf = mne.filter.filter_data(x.astype(float), FS, 0.1, 40, verbose=False).astype("float32")
    sp, so, *sm = spectrograms(x, xf, [tr, tf] + ([tm] if tm is not None else []),
                               (ALL, ("stim", "iti_a", "stim_onset"), ("stim", "iti_a", "stim_onset")))
    thr = stats.t.ppf(0.99, len(tr) - 1)
    ok = ~tr["catch"].values
    fmt = tr.format.values
    res = dict(name=s["names"][i], acc=np.full((5, 2, 5), np.nan), items={}, variants={})
    masks = [ok & (fmt == f) for f in FORMATS] + [ok & np.isin(fmt, FORMATS)]
    for r, base in enumerate(("iti_a", "iti_b")):
        for f, m in enumerate(masks):
            a, b = sp[base][m], sp["stim"][m]
            G, y = gram(a, b)
            w = {}
            for k in range(5 if r == 0 and f < 4 else 1):   # reading (b) of M5, and all formats pooled: the claim's own seed only
                want = f < 4
                out = classify(G, y, 50, _rng(SEEDS[k], sub, i, f), image=want)
                res["acc"][k, r, f] = out[0] if want else out
                if want and out[0] > THRESH:
                    w[k] = out[1]
            if r == 0 and f < 4:
                res["variants"]["20 components", FORMATS[f]] = classify(G, y, 20, _rng(SEEDS[0], sub, i, f))
            if not w:
                continue
            X = np.concatenate([a, b]).reshape(len(y), -1)
            one = dict(zip(w, one_sample_clusters(b - a, thr, [PERM_SEEDS[k] for k in w])))
            two = two_sample_clusters(b, a, stats.f.ppf(0.95, 1, len(y) - 2), PERM_SEEDS[0]) if r == 0 else None
            for k, wk in w.items():
                im = (wk.astype("float32") @ X).reshape(a.shape[1:])
                res["items"][k, "ab"[r], FORMATS[f]] = dict(
                    positive=np.packbits(im > 0), a=np.packbits(one[k]),
                    b=np.packbits(two[0]) if two else None, b05=np.packbits(two[1]) if two else None,
                    c=np.packbits(np.abs(im) > 0.025), image=im.astype("float16") if k == 0 and r == 0 and res["acc"][k, r, f] > .8 else None)
    G, y = gram(sp["iti_a"][masks[4]], sp["stim_onset"][masks[4]])     # M9 (b) with the sounds taken from their onset
    res["variants"]["sound onset as time zero", "all formats"] = classify(G, y, 50, _rng(SEEDS[0], sub, i, 4))
    m = ok & (fmt == "written")
    G, y = gram(sp["iti_a"][m], sp["stim"][m])
    res["variants"]["main", "written"] = classify(G, y, 50, _rng(SEEDS[0], sub, i, 5))
    m = ok & np.isin(fmt, FORMATS + ["written"])
    G, y = gram(sp["iti_a"][m], sp["stim"][m])
    res["variants"]["main", "all five"] = classify(G, y, 50, _rng(SEEDS[0], sub, i, 6))
    for f, name in enumerate(FORMATS + ["written"]):
        m = ok & (fmt == name)
        G, y = gram(sp["iti_code"][m], sp["stim_code"][m])
        res["variants"]["final code", name] = classify(G, y, 20, _rng(SEEDS[0], sub, i, f))
        if name in ("spoken", "beeps"):
            G, y = gram(sp["iti_a"][m], sp["stim_onset"][m])
            out = classify(G, y, 50, _rng(SEEDS[0], sub, i, f), image=True)
            res["variants"]["sound onset as time zero", name] = out[0]
            if out[0] > THRESH:                     # the variant's clusters: M5 (a), M11 (a) and (c), the claim's own seed
                a, b = sp["iti_a"][m], sp["stim_onset"][m]
                im = (out[1].astype("float32") @ np.concatenate([a, b]).reshape(len(y), -1)).reshape(a.shape[1:])
                res["items"][0, "a", name + ", sound onset"] = dict(
                    positive=np.packbits(im > 0), a=np.packbits(one_sample_clusters(b - a, thr, [PERM_SEEDS[0]])[0]),
                    b=None, b05=None, c=np.packbits(np.abs(im) > 0.025), image=None)
    hg = np.flatnonzero((FREQS >= 70) & (FREQS <= 150)) + 1
    h = sp["stim_onset"][:, hg].mean(1)
    aud, vis = ok & np.isin(fmt, ["spoken", "beeps"]), ok & np.isin(fmt, ["arabic", "dots", "written"])
    res["hg"] = np.stack([h[aud].mean(0), h[vis].mean(0), np.sqrt(h[aud].var(0) / aud.sum() + h[vis].var(0) / vis.sum())])
    # "as filed": times and pairs of the files. "marks as fixation": the recording's clock, but with every photodiode mark
    # taken as fixation, as the files have it (the same as the main analysis where the mark is the fixation).
    for key, table, z in (("as filed", tf, so), ("marks as fixation", tm, sm[0] if sm else None)):
        if z is None:
            for name in FORMATS:
                res["variants"][key, name] = res["acc"][0, 0, FORMATS.index(name)]
            for name in ("spoken", "beeps"):
                res["variants"][key + ", sound onset", name] = res["variants"]["sound onset as time zero", name]
            continue
        okf, ff = ~table["catch"].values, table.format.values
        for f, name in enumerate(FORMATS):
            m = okf & (ff == name)
            G, y = gram(z["iti_a"][m], z["stim"][m])
            res["variants"][key, name] = classify(G, y, 50, _rng(SEEDS[0], sub, i, f))
            if name in ("spoken", "beeps") and key != "as filed":
                G, y = gram(z["iti_a"][m], z["stim_onset"][m])
                res["variants"][key + ", sound onset", name] = classify(G, y, 50, _rng(SEEDS[0], sub, i, f))
        h = z["stim_onset"][:, hg].mean(1)
        aud, vis = okf & np.isin(ff, ["spoken", "beeps"]), okf & np.isin(ff, ["arabic", "dots", "written"])
        res["hg " + key] = np.stack([h[aud].mean(0), h[vis].mean(0), np.sqrt(h[aud].var(0) / aud.sum() + h[vis].var(0) / vis.sum())])
    if i % 48 == 0:                                 # the same accuracies from every sample (1 ms)
        s1 = spectrograms(x, xf, [tr], (("stim", "iti_a"),), 1)[0]
        res["fine"] = [classify(*gram(s1["iti_a"][masks[f]], s1["stim"][masks[f]]), 50, _rng(SEEDS[0], sub, i, f)) for f in range(4)]
    return res


def warm_up():
    """Compiles the cluster functions before the processes are forked."""
    d = np.random.default_rng(0).normal(size=(6, 4, 5)).astype("float32")
    one_sample_clusters(d, 1.0, [0], 3)
    two_sample_clusters(d, d + 1, 1.0, 0, 3)


def participant(sub, only=None, processes=4):
    """Loads one participant and runs every contact. Returns a summary and a list of per-contact results."""
    clock = [time.time()]
    t = tables(sub)
    names, xyz = used_channels(t)
    x, aux, fs = load_recording(sub, t, names)
    shift = clock_offset(sub, t, aux, fs)
    tr = trials(sub, t, shift["offset"], shift["late"])
    clock.append(time.time())
    keep, thr, bad, largest = rejection(x, tr.fixation.values, names)
    filed = trials(sub, t, as_filed=True)
    filed = filed[np.isin(np.arange(len(filed)), np.flatnonzero(keep)) & (filed.fixation > 2.5)].reset_index(drop=True)
    lab = labels(sub, xyz)
    clock.append(time.time())
    kept = tr[keep].reset_index(drop=True)
    marks = trials(sub, t, shift["offset"])[keep].reset_index(drop=True) if shift["late"] else None
    _shared.update(sub=sub, tr=kept, x=x, names=names, filed=filed, marks=marks)
    warm_up()
    todo = list(range(len(names)))[:only] if only is None or only > 0 else list(range(0, len(names), -only))
    with mp.get_context("fork").Pool(processes) as pool:
        res = pool.map(_contact, todo, chunksize=2)
    clock.append(time.time())
    drop = set(listed(sub))
    for r in res:
        k = names.index(r["name"])
        r.update(sub=sub, label=lab[k], xyz=xyz[k], flagged=r["name"] in bad, listed=r["name"] in drop)
    info = dict(largest_uV=largest, table=tr.assign(kept=keep), sub=sub, fs=fs, shift=shift, contacts=len(names), trials=len(tr), kept=int(keep.sum()), threshold_uV=round(thr), flagged=bad,
                sd_uV=np.percentile(x.std(1), [0, 50, 100]).round(1).tolist(),
                per_format=kept[~kept["catch"]].format.value_counts().to_dict(), catch=int(kept["catch"].sum()),
                seconds=np.diff(clock).round(1).tolist())
    _shared.clear()
    return info, res
