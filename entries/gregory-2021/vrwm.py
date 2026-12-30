"""Loading and measures for the virtual reality working memory EEG data of OpenNeuro ds003702.

Gregory, Wang & Kessler (2021), Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsab123.

The snapshot holds, for 47 participants, the authors' own cleaned EEG epochs
(derivatives/EEGPreprocessedDataTableStudy/sub-XX/ProcessedData/data_ica.mat, a FieldTrip structure),
their MATLAB scripts (code/), and, for 49 participants, one table of trials per cue type. Files are
read from the snapshot into memory; nothing is written to disk.

Where the parameters come from ("script" is code/Analysis_MatlabScript_Fieldtrip.txt in the snapshot,
the paper's own analysis code, which the Methods name):

- Cleaned data: the authors' data_ica.mat, reading (a) of E1 in the claims file.
- Wavelets: Morlet, three cycles, 1 Hz steps, 50 ms steps (Methods, Time-frequency analysis; script,
  cfg.width = 3, cfg.toi = -0.7:0.05:6.0). The kernel follows FieldTrip 20191028, the version the
  Methods name (specest/ft_specest_wavelet.m): Gaussian of s.d. 3 / (2 pi f) cut at 3 s.d., no value
  where the kernel passes the end of a trial, each trial's mean removed first (ft_freqanalysis
  default). A time point's average is over the trials that have a value there (ft_freqanalysis).
  Only 3 to 12 Hz are computed, the two bands the claims use.
- Baseline: decibel, -0.5 to -0.1 s, on the trial average (Methods; script). Theta 3 to 7 Hz and
  alpha 8 to 12 Hz, mean of the decibel values over the band (Methods; script, avgoverfreq).
- Cluster test (script; FieldTrip private/clusterstat.m and private/findcluster.m): dependent
  samples t, 5000 permutations within participants, cluster-forming threshold
  "nonparametric_common" at 0.05 two-sided (the 2.5% and 97.5% points of all permuted t values
  pooled), minimum of 2 neighbouring channels (minnbchan = 2), sum of t, neighbours from the
  snapshot's code/neighbours.mat. P of a cluster is that of its own tail. Held against 0.05 (an
  assumption, see the notebook) this is about a 10% test over both tails.
- ERP: baseline 200 to 0 ms before the cue shift at 3 s, electrodes and windows as in the
  supplement (ERP analysis).
"""

from __future__ import annotations

import hashlib
import io
import re
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numba
import numpy as np
import pandas as pd
import requests
import scipy.io as sio
from scipy import signal, stats

DATASET, SNAPSHOT = "ds003702", "1.0.2"
PROCESSED = "derivatives/EEGPreprocessedDataTableStudy/sub-{}/ProcessedData/data_ica.mat"
BEHAVIOUR = "derivatives/BehaviouralData_TableStudyVR/"

FSAMPLE = 500.0
FREQS = np.arange(3, 13)                          # Hz; theta 3-7, alpha 8-12
TOI = np.round(np.arange(-14, 121) * 0.05, 2)     # script: -0.7:0.05:6.0
WIDTH, GWIDTH = 3, 3                              # cycles; kernel half-length in s.d. (FieldTrip default)
BASELINE = (-0.5, -0.1)
BANDS = {"theta": (3, 7), "alpha": (8, 12)}
KEEP_S = (-1.0, 6.75)                             # what the wavelets up to 6 s need
ERP_S = (2.2, 5.6)
CUES = {1: "stick", 2: "avatar"}                  # code/TrialInformationEEGProcessedData.txt, column 6
N_PERM = 5000
KEEP_SINGLE_UV = 30.0                             # trials with a larger s.d. are also kept singly, for `adjust`

ANTERIOR = ("Fp1 Fpz Fp2 AF7 AF3 AF4 AF8 F7 F5 F3 F1 Fz F2 F4 F6 F8 FT7 FC5 FC3 FC1 FCz FC2 FC4 FC6 "
            "FT8").split()                        # Figure 3 legend
POSTERIOR = ("TP7 CP5 CP3 CP1 CP2 CP4 CP6 TP8 P7 P5 P3 P1 Pz P2 P4 P6 P8 PO7 PO5 PO3 POz PO4 PO6 PO8 "
             "O1 Oz O2").split()                  # Figure 3 legend
SOCIAL_CLUSTER = "CP1 P3 Pz POz P1 P2 PO3 Oz".split()             # Figure 4 legend
NONSOCIAL_CLUSTER = "Pz POz O1 O2 PO5 PO3 PO4 PO6 Oz".split()     # Figure 4 legend
SCRIPT_OCCIPITAL = ("P7 P5 P3 P1 Pz P2 P4 P6 P8 PO7 PO5 PO3 POz PO4 PO6 PO8 O1 Oz O2").split()  # script
ERP_SETS = {                                      # supplement, ERP analysis: left, right, window (s)
    "EDAN": (["P7", "PO7"], ["P8", "PO8"], (0.2, 0.3)),
    "ADAN": (["F5", "F7", "FC5", "FT7"], ["F6", "F8", "FC6", "FT8"], (0.3, 0.5))}


# ---------------------------------------------------------------- reading the snapshot

def list_files() -> dict[str, dict]:
    """Every file of the snapshot: name -> size, id (checksum) and pinned URL."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, SNAPSHOT))
    reply = requests.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=120)
    reply.raise_for_status()
    files = reply.json()["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files if not f["directory"]}


def read_bytes(entry: dict, tries: int = 4) -> bytes:
    """A file's content, checked against the checksum in its id."""
    for attempt in range(tries):
        try:
            data = requests.get(entry["urls"][0], timeout=300).content
            key = entry["id"]
            if key.startswith("MD5E"):
                ok = hashlib.md5(data).hexdigest() == key.split("--")[1].split(".")[0]
            else:
                ok = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() == key
            if ok:
                return data
            problem = "checksum differs"
        except requests.RequestException as error:
            problem = repr(error)
        time.sleep(3 * (attempt + 1))
    raise OSError(f"{entry['filename']}: {problem}")


def load_behaviour(files: dict) -> pd.DataFrame:
    """Every trial of the 98 trial tables, practice included (block_num 1; the main block is 2)."""
    names = sorted(k for k in files if k.endswith("_trial_results.csv"))

    def one(name):
        table = pd.read_csv(io.BytesIO(read_bytes(files[name])))
        table["sub"] = re.search(r"/sub-(\d+)/", name)[1]
        table["cue"] = "stick" if "_STICK_" in name else "avatar"
        return table

    with ThreadPoolExecutor(12) as pool:
        return pd.concat(pool.map(one, names), ignore_index=True)


def neighbour_matrix(files: dict, labels: list[str]) -> np.ndarray:
    """Which of `labels` are neighbours, from the authors' code/neighbours.mat."""
    mat = sio.loadmat(io.BytesIO(read_bytes(files["code/neighbours.mat"])), squeeze_me=True)
    out = np.zeros((len(labels), len(labels)), bool)
    index = {c: i for i, c in enumerate(labels)}
    for row in mat["neighbours"]:
        for other in np.atleast_1d(row["neighblabel"]):
            if str(row["label"]) in index and str(other) in index:
                out[index[str(row["label"])], index[str(other)]] = True
    return out


def with_po5_po6(neighbours: np.ndarray, labels: list[str]) -> np.ndarray:
    """The matrix with links added for PO5 and PO6, which the authors' file leaves out (a variant).
    A standard choice: the channels next to them in the 10-10 layout."""
    out = neighbours.copy()
    index = {c: i for i, c in enumerate(labels)}
    for channel, near in (("PO5", "P5 P3 PO7 PO3 O1"), ("PO6", "P6 P4 PO8 PO4 O2")):
        for other in near.split():
            if channel in index and other in index:
                out[index[channel], index[other]] = out[index[other], index[channel]] = True
    return out


def read_text(files: dict, name: str) -> list[str]:
    """The lines of a text file of the snapshot, such as the authors' scripts in code/."""
    return read_bytes(files[name]).decode("utf-8", "replace").splitlines()


# ---------------------------------------------------------------- one participant's EEG

def wavelet_matrix(freq: float, n_keep: int) -> tuple[np.ndarray, np.ndarray, int]:
    """Kernels as columns (one per time of TOI) over the kept samples, the 1-based sample of each
    time, and the kernel length, as ft_specest_wavelet places them."""
    st = WIDTH / (2 * np.pi * freq)
    half = np.arange(0, int(np.floor(2 * GWIDTH * st * FSAMPLE + 1e-9)) + 1) / FSAMPLE - GWIDTH * st
    n = len(half)
    taper = np.exp(-half**2 / (2 * st**2)) / np.sqrt(st * np.sqrt(np.pi))
    kernel = taper * np.exp(1j * 2 * np.pi * freq / FSAMPLE * (np.arange(n) - (n - 1) / 2))
    kernel = kernel * np.sqrt(2 / FSAMPLE)
    boi = np.round(TOI * FSAMPLE).astype(int) + int(round(FSAMPLE)) + 1     # trials start at -1 s
    matrix = np.zeros((n_keep, len(TOI)), complex)
    for j, b in enumerate(boi):
        first = (b - 1) - n // 2
        rows = np.arange(first, first + n)
        ok = (rows >= 0) & (rows < n_keep)
        matrix[rows[ok], j] = kernel[ok]
    return matrix, boi, n


def read_epochs(entry: dict) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """One participant's cleaned trials as `load_participant` uses them (trials x channels x samples from
    -1 to 6.75 s, each channel's trial mean removed, zeros after a trial's end), trialinfo, and lengths."""
    mat = sio.loadmat(io.BytesIO(read_bytes(entry)), squeeze_me=True, struct_as_record=False,
                      variable_names=["trialinfo", "trial"])
    n_keep = int(round((KEEP_S[1] - KEEP_S[0]) * FSAMPLE)) + 1
    trials = mat["trial"]
    X = np.zeros((len(trials), trials[0].shape[0], n_keep))
    for i, x in enumerate(trials):
        m = min(n_keep, x.shape[1])
        X[i, :, :m] = (x - x.mean(1, keepdims=True))[:, :m]
    return X, np.asarray(mat["trialinfo"], float), np.array([x.shape[1] for x in trials])


def _history(cfg):
    """The file's cfg and the steps before it (FieldTrip's cfg.previous), newest first, along the main input."""
    while hasattr(cfg, "_fieldnames"):
        yield cfg
        cfg = getattr(cfg, "previous", None)
        if isinstance(cfg, np.ndarray):
            cfg = cfg[0] if cfg.size else None


def _cleaning(cfg) -> dict:
    """From the file's history: how many independent components the authors removed, and the start sample
    of every trial they rejected by eye (ft_rejectvisual)."""
    components = next((int(np.size(c.component)) for c in _history(cfg) if hasattr(c, "component")), None)
    rejected = np.zeros(0, int)
    for c in _history(cfg):
        for name in getattr(getattr(c, "artfctdef", None), "_fieldnames", []):
            marked = getattr(getattr(c.artfctdef, name), "artifact", None)
            if marked is not None and np.size(marked):
                rejected = np.atleast_2d(marked)[:, 0].astype(int)
    return {"components_removed": components, "rejected_by_eye": rejected}


def load_participant(args) -> dict:
    """Condition sums of wavelet power and of the ERP for one participant.

    Cells are cue (stick, avatar) x validity (valid, invalid) x location answer (wrong, correct) for
    power, and cue x direction (left, right) x validity x answer for the ERP. Sums with their trial counts let
    every joining of trials be made later. The first stick trial and trials with a large s.d. are also kept
    singly, so that `adjust` can leave them out or move them to another condition.
    """
    sub, entry = args
    raw = read_bytes(entry)
    mat = sio.loadmat(io.BytesIO(raw), squeeze_me=True, struct_as_record=False,
                      variable_names=["trialinfo", "label", "fsample", "time", "sampleinfo", "cfg", "trial"])
    del raw
    info = np.asarray(mat["trialinfo"], float)
    trials, times = mat.pop("trial"), mat["time"]
    n_keep = int(round((KEEP_S[1] - KEEP_S[0]) * FSAMPLE)) + 1
    n_trials, n_ch = len(trials), trials[0].shape[0]
    X = np.zeros((n_trials, n_ch, n_keep), np.float32)
    lengths = np.array([t.shape[1] for t in trials])
    mean_ref, sds = 0.0, []
    erp = np.zeros((n_trials, n_ch, int(round((ERP_S[1] - ERP_S[0]) * FSAMPLE)) + 1), np.float32)
    e0 = int(round((ERP_S[0] + 1) * FSAMPLE))
    for i in range(n_trials):
        x = np.asarray(trials[i], float)
        mean_ref = max(mean_ref, float(np.abs(x.mean(0)).max()))
        sds.append(x.std())
        erp[i] = x[:, e0:e0 + erp.shape[2]]
        x = x - x.mean(1, keepdims=True)
        m = min(n_keep, x.shape[1])
        X[i, :, :m] = x[:, :m]
        trials[i] = None
    cue, validity = info[:, 5].astype(int) - 1, info[:, 3].astype(int) - 1
    direction, correct = (info[:, 6].astype(int) - 1) % 2, (info[:, 15] == 1).astype(int)
    cell = cue * 4 + validity * 2 + correct
    power = np.zeros((8, n_ch, len(FREQS), len(TOI)))
    count = np.zeros((8, len(FREQS), len(TOI)), int)
    flat = X.reshape(-1, n_keep)
    keep = sorted(set(np.flatnonzero(np.array(sds) > KEEP_SINGLE_UV)) | {int(np.flatnonzero(cue == 0)[0])})
    single = {int(i): {"power": np.zeros((n_ch, len(FREQS), len(TOI))), "count": np.zeros((len(FREQS), len(TOI)), int),
                       "erp": erp[i].astype(float), "cell": (int(cue[i]), int(direction[i]), int(validity[i]), int(correct[i]))}
              for i in keep}
    for f, freq in enumerate(FREQS):
        W, boi, n = wavelet_matrix(freq, n_keep)
        valid = (boi[None] >= n / 2) & (boi[None] < lengths[:, None] - n / 2)
        p = (flat @ W.real.astype(np.float32))**2 + (flat @ W.imag.astype(np.float32))**2
        p = p.reshape(n_trials, n_ch, len(TOI)) * valid[:, None]
        for c in range(8):
            power[c, :, f] = p[cell == c].sum(0, dtype=float)
            count[c, f] = valid[cell == c].sum(0)
        for i in keep:
            single[i]["power"][:, f], single[i]["count"][f] = p[i], valid[i]
    erp_cell = cue * 8 + direction * 4 + validity * 2 + correct
    erp_sum = np.stack([erp[erp_cell == c].sum(0, dtype=float) for c in range(16)])
    return {"sub": sub, "labels": [str(c) for c in mat["label"]], "info": info, "lengths": lengths,
            "start": np.array([t[0] for t in times]), "end": np.array([t[-1] for t in times]),
            "sampleinfo": np.asarray(mat["sampleinfo"]), "fsample": float(mat["fsample"]),
            "max_abs_channel_mean": mean_ref, "sd": float(np.median(sds)), "max_trial_sd": float(max(sds)),
            "trial_sd": np.array(sds), "single": single,
            **_cleaning(mat["cfg"]),
            "power": power.reshape(2, 2, 2, n_ch, len(FREQS), len(TOI)),
            "count": count.reshape(2, 2, 2, len(FREQS), len(TOI)),
            "erp": erp_sum.reshape(2, 2, 2, 2, n_ch, -1),
            "erp_n": np.bincount(erp_cell, minlength=16).reshape(2, 2, 2, 2),
            "fingerprint": hashlib.md5(X[0, :, :2000].tobytes()).hexdigest()}


def load_eeg(files: dict, subs: list[str] | None = None, workers: int = 3) -> list[dict]:
    """Every participant with processed EEG, a few at a time (about 1.5 GB each while loading)."""
    if subs is None:
        subs = sorted(re.search(r"sub-(\d+)/Proc", k)[1] for k in files if k.endswith("data_ica.mat"))
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(load_participant, [(s, files[PROCESSED.format(s)]) for s in subs]))


def adjust(person: dict, drop=(), recode: dict[int, int] | None = None) -> dict:
    """The participant with some trials left out, or moved to the condition of another code.

    drop: trial numbers from 0. recode: trial number -> code 1 to 8 (trialinfo column 3; 1 to 4 valid, and
    1, 2, 5, 6 cue left, as code/TrialInformationEEGProcessedData.txt says). Only trials in `single`.
    """
    new = dict(person, **{k: person[k].copy() for k in ("power", "count", "erp", "erp_n")})
    moves = [(i, None) for i in drop] + list((recode or {}).items())
    for i, code in moves:
        one = person["single"][i]
        c, d, v, a = one["cell"]
        places = [(-1, d, v)]
        if code is not None:
            places.append((1, ((code - 1) % 4) // 2, (code - 1) // 4))
        for sign, d, v in places:
            new["power"][c, v, a] += sign * one["power"]
            new["count"][c, v, a] += sign * one["count"]
            new["erp"][c, d, v, a] += sign * one["erp"]
            new["erp_n"][c, d, v, a] += sign
    return new


# ---------------------------------------------------------------- time-frequency measures

def decibel(power: np.ndarray) -> np.ndarray:
    """Decibel change from the mean power of the baseline (last axis is TOI)."""
    base = (TOI >= BASELINE[0] - 1e-9) & (TOI <= BASELINE[1] + 1e-9)
    return 10 * np.log10(power / np.nanmean(power[..., base], axis=-1, keepdims=True))


def band_power(people: list[dict], band: str, cue: str, validity: str = "pooled",
               answers: str = "correct") -> np.ndarray:
    """Band power in dB, participants x channels x times.

    validity: 'valid', 'invalid', 'pooled' (all trials averaged together, as the script does) or
    'mean' (the mean of the valid and the invalid averages). answers: 'correct' or 'all'.
    """
    if validity == "mean":
        return (band_power(people, band, cue, "valid", answers)
                + band_power(people, band, cue, "invalid", answers)) / 2
    c = list(CUES.values()).index(cue)
    v = {"valid": [0], "invalid": [1], "pooled": [0, 1]}[validity]
    a = [1] if answers == "correct" else [0, 1]
    low, high = BANDS[band]
    freqs = (FREQS >= low) & (FREQS <= high)
    out = []
    for p in people:
        total = p["power"][c][np.ix_(v, a)].sum((0, 1))
        n = p["count"][c][np.ix_(v, a)].sum((0, 1))
        with np.errstate(invalid="ignore", divide="ignore"):
            out.append(decibel(total / n)[:, freqs].mean(1))
    return np.stack(out)


def window(low: float, high: float) -> np.ndarray:
    return np.flatnonzero((TOI >= low - 1e-9) & (TOI <= high + 1e-9))


# ---------------------------------------------------------------- cluster permutation test

@numba.njit(cache=False)
def _label(on, neighbours, min_neighbours):
    """Clusters of a channels x times mask: same channel at adjacent times, or neighbouring channels
    at the same time. Points with too few neighbouring channels are first removed, repeatedly."""
    n_ch, n_t = on.shape
    on = on.copy()
    if min_neighbours > 0:
        removed = True
        while removed:
            drop = np.zeros_like(on)
            removed = False
            for t in range(n_t):
                for c in range(n_ch):
                    if on[c, t]:
                        k = 0
                        for d in range(n_ch):
                            if neighbours[c, d] and on[d, t]:
                                k += 1
                        if k < min_neighbours:
                            drop[c, t] = True
                            removed = True
            for t in range(n_t):
                for c in range(n_ch):
                    if drop[c, t]:
                        on[c, t] = False
    labels = np.zeros((n_ch, n_t), np.int64)
    stack = np.empty((n_ch * n_t, 2), np.int64)
    current = 0
    for c0 in range(n_ch):
        for t0 in range(n_t):
            if on[c0, t0] and labels[c0, t0] == 0:
                current += 1
                labels[c0, t0] = current
                stack[0] = (c0, t0)
                top = 1
                while top:
                    top -= 1
                    c, t = stack[top]
                    for s in (t - 1, t + 1):
                        if 0 <= s < n_t and on[c, s] and labels[c, s] == 0:
                            labels[c, s] = current
                            stack[top] = (c, s)
                            top += 1
                    for d in range(n_ch):
                        if neighbours[c, d] and on[d, t] and labels[d, t] == 0:
                            labels[d, t] = current
                            stack[top] = (d, t)
                            top += 1
    return labels, current


@numba.njit(cache=False)
def _extremes(t_maps, low, high, neighbours, min_neighbours):
    """Largest positive and most negative cluster sum of each permuted map."""
    n = t_maps.shape[0]
    out = np.zeros((n, 2))
    for i in range(n):
        for side in range(2):
            on = t_maps[i] >= high if side == 0 else t_maps[i] <= low
            labels, k = _label(on, neighbours, min_neighbours)
            sums = np.zeros(k + 1)
            for c in range(on.shape[0]):
                for t in range(on.shape[1]):
                    if labels[c, t]:
                        sums[labels[c, t]] += t_maps[i, c, t]
            if k:
                out[i, side] = sums[1:].max() if side == 0 else sums[1:].min()
    return out


def _t(diff: np.ndarray) -> np.ndarray:
    return diff.mean(0) / (diff.std(0, ddof=1) / np.sqrt(len(diff)))


def cluster_test(a: np.ndarray, b: np.ndarray, neighbours: np.ndarray, seed: int,
                 min_neighbours: int = 2, threshold: str = "common", n_perm: int = N_PERM) -> dict:
    """a against b (participants x channels x times), paired. Clusters are sorted by P; `p` is the
    P of the cluster's own tail, (count + 1) / (n + 1), and is not doubled."""
    diff = a - b
    if not np.isfinite(diff).all():
        raise ValueError("missing values in the window")
    n, n_ch, n_t = diff.shape
    link = neighbours | neighbours.T
    observed = _t(diff)
    signs = np.random.default_rng(seed).integers(0, 2, (n_perm, n)) * 2.0 - 1
    flat = diff.reshape(n, -1)
    mean = signs @ flat / n
    var = ((flat**2).sum(0) - n * mean**2) / (n - 1)       # the sum of squares does not change
    maps = (mean / np.sqrt(var / n)).reshape(n_perm, n_ch, n_t)
    if threshold == "common":
        ordered = np.sort(maps, axis=None)
        low = ordered[int(round(0.025 * ordered.size)) - 1]
        high = ordered[int(round(0.975 * ordered.size)) - 1]
    else:
        high = stats.t.ppf(0.975, n - 1)
        low = -high
    null = _extremes(maps, low, high, link, min_neighbours)
    clusters = []
    for sign, on in ((1, observed >= high), (-1, observed <= low)):
        labels, k = _label(on, link, min_neighbours)
        for j in range(1, k + 1):
            mask = labels == j
            total = observed[mask].sum()
            hits = (null[:, 0] >= total).sum() if sign > 0 else (null[:, 1] <= total).sum()
            clusters.append({"sign": sign, "p": (hits + 1) / (n_perm + 1), "sum_t": float(total),
                             "mask": mask, "size": int(mask.sum())})
    clusters.sort(key=lambda c: (c["p"], -abs(c["sum_t"])))
    return {"t": observed, "clusters": clusters, "critical": (float(low), float(high))}


def smallest(result: dict, sign: int = 0) -> float:
    """Smallest cluster P, of one sign or of either; 1 when there is no cluster."""
    return min([c["p"] for c in result["clusters"] if sign in (0, c["sign"])], default=1.0)


# ---------------------------------------------------------------- 2 x 2 repeated measures

def anova_2x2(a1: np.ndarray, a2: np.ndarray, b1: np.ndarray, b2: np.ndarray) -> pd.DataFrame:
    """Repeated-measures ANOVA with factors A (a, b) and B (1, 2); one value per participant and cell.
    With two levels each effect is the square of a paired t."""
    rows = {}
    for name, x in (("A", a1 + a2 - b1 - b2), ("B", a1 + b1 - a2 - b2), ("AxB", a1 - a2 - b1 + b2)):
        x = np.asarray(x, float)
        t = x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))
        df = len(x) - 1
        rows[name] = {"F": t**2, "df": df, "p": 2 * stats.t.sf(abs(t), df), "eta_p2": t**2 / (t**2 + df),
                      "contrast": x.mean() / (1 if name == "AxB" else 2)}
    return pd.DataFrame(rows).T


# ---------------------------------------------------------------- ERP

def erp_means(people: list[dict], component: str, answers: str = "correct",
              reference_s: float = 3.0) -> dict[tuple[str, str], np.ndarray]:
    """Mean amplitude per participant, by cue and laterality ('ipsi', 'contra' to the cued side).

    ipsi: left electrodes for leftward cues with right electrodes for rightward cues; contra: the
    opposite pairing (supplement, ERP analysis). Baseline 200 to 0 ms before the cue shift.
    """
    left, right, (start, stop) = ERP_SETS[component]
    t = ERP_S[0] + np.arange(people[0]["erp"].shape[-1]) / FSAMPLE - reference_s
    base = (t >= -0.2 - 1e-9) & (t <= 1e-9)
    span = (t >= start - 1e-9) & (t <= stop + 1e-9)
    a = [1] if answers == "correct" else [0, 1]
    out = {}
    for c, cue in enumerate(CUES.values()):
        ipsi, contra = [], []
        for p in people:
            index = {ch: i for i, ch in enumerate(p["labels"])}
            waves = [p["erp"][c, d][:, a].sum((0, 1)) / p["erp_n"][c, d][:, a].sum() for d in (0, 1)]
            amp = [w[:, span].mean(1) - w[:, base].mean(1) for w in waves]
            L, R = [index[x] for x in left], [index[x] for x in right]
            ipsi.append((amp[0][L].mean() + amp[1][R].mean()) / 2)
            contra.append((amp[0][R].mean() + amp[1][L].mean()) / 2)
        out[cue, "ipsi"], out[cue, "contra"] = np.array(ipsi), np.array(contra)
    return out


def erp_wave(people: list[dict], channels: list[str], cue: str, direction: int,
             reference_s: float = 3.0) -> tuple[np.ndarray, np.ndarray]:
    """Time from the reference and each participant's mean wave over `channels`, all clean trials,
    baseline 200 to 0 ms before the reference. direction: 0 left, 1 right."""
    c = list(CUES.values()).index(cue)
    t = ERP_S[0] + np.arange(people[0]["erp"].shape[-1]) / FSAMPLE - reference_s
    base = (t >= -0.2 - 1e-9) & (t <= 1e-9)
    index = [people[0]["labels"].index(x) for x in channels]
    waves = np.stack([p["erp"][c, direction].sum((0, 1))[index].mean(0) / p["erp_n"][c, direction].sum()
                      for p in people])
    return t, waves - waves[:, base].mean(1, keepdims=True)


# ---------------------------------------------------------------- raw recordings and OSF tables

def read_markers(files: dict, sub: str) -> tuple[str, pd.DataFrame]:
    """The data file a raw recording's header names, and its markers (value, sample)."""
    stem = f"sub-{sub}/eeg/sub-{sub}_task-SocialMemoryCuing_eeg"
    header = read_bytes(files[stem + ".vhdr"]).decode("utf-8", "replace")
    text = read_bytes(files[stem + ".vmrk"]).decode("utf-8", "replace")
    rows = re.findall(r"Mk\d+=[^,]*,\s*([^,]*),(\d+)", text)
    return (re.search(r"DataFile=(\S+)", header)[1],
            pd.DataFrame({"value": [r[0].strip() for r in rows], "sample": [int(r[1]) for r in rows]}))


# Files the authors put on OSF, by their OSF file id, with the SHA-256 of the version read (each has one).
OSF = {"experiment2": ("g87vm", "82246264ca20"),    # osf.io/s9xmu, ProcessedData_TablestudyOnline.csv
       "godspeed": ("8e6dw", "08303efea6c2"),       # osf.io/h89tz, DataCollatedAvatarRatings_Godspeed.csv
       "godspeed_readme": ("wnt56", "a014f896cd31")}   # osf.io/h89tz, ReadMeData.txt


def read_osf(name: str) -> pd.DataFrame | str:
    """One table from OSF (or the text of a read-me), checked against the start of its SHA-256."""
    file_id, sha = OSF[name]
    for attempt in range(5):
        reply = requests.get(f"https://osf.io/download/{file_id}/", timeout=120)
        if reply.ok and hashlib.sha256(reply.content).hexdigest().startswith(sha):
            if name.endswith("readme"):
                return reply.content.decode("utf-8", "replace")
            return pd.read_csv(io.BytesIO(reply.content), encoding="utf-8-sig")
        time.sleep(5 * (attempt + 1))
    raise OSError(f"OSF file {file_id}: status {reply.status_code} or a changed checksum")


def raw_lateral(args) -> dict:
    """Left minus right ADAN electrodes in one raw recording, cut to trials with no filter and again
    after the Methods' 0.5 to 36 Hz band-pass (Butterworth, order 4, two-pass, the FieldTrip default).

    Returns, per version, mean waves by direction (left, right) x validity from 2.2 to 4.6 s,
    baseline 2.8 to 3.0 s. `info` is the participant's trialinfo, which holds each cue's sample.
    """
    files, sub, info = args
    stem = f"sub-{sub}/eeg/sub-{sub}_task-SocialMemoryCuing_eeg"
    header = read_bytes(files[stem + ".vhdr"]).decode("utf-8", "replace")
    names = re.findall(r"^Ch\d+=([^,]*),", header, re.M)
    data = np.frombuffer(read_bytes(files[stem + ".eeg"]), "<f4").reshape(-1, len(names))
    left, right = ([names.index(x) for x in side] for side in ERP_SETS["ADAN"][:2])
    x = data[:, left].mean(1, dtype=float) - data[:, right].mean(1, dtype=float)
    del data
    sos = signal.butter(4, [0.5, 36], "bandpass", fs=FSAMPLE, output="sos")
    t = np.arange(int(2.2 * FSAMPLE), int(4.6 * FSAMPLE)) / FSAMPLE
    out = {"t": t}
    for name, y in (("unfiltered", x), ("band-passed", signal.sosfiltfilt(sos, x - x.mean()))):
        start = info[:, 8].astype(int) - 1
        cut = np.stack([y[s + int(2.2 * FSAMPLE):s + int(4.6 * FSAMPLE)] for s in start])
        cut = cut - cut[:, (t >= 2.8) & (t <= 3.0)].mean(1, keepdims=True)
        d, v = (info[:, 6].astype(int) - 1) % 2, info[:, 3].astype(int) - 1
        out[name] = np.array([[np.median(cut[(d == i) & (v == j)], 0) for j in (0, 1)] for i in (0, 1)])
    return out
