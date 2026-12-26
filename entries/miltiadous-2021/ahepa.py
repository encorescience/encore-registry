"""Loading and features for OpenNeuro ds004504, for the claims of Miltiadous et al. (2021).

M1 to M7 are the method items in the header of claims/miltiadous-2021.yaml, which cites the paper for each.

- MONTAGE (M1): the double banana of Section 2.1, computed from the referential recordings the dataset holds (a
  difference of two channels does not depend on their common reference). Section 2.2 counts 17 channels
  and does not list them. Readings: m1, the 16 lateral derivations and Fz-Cz; m2, the 16 and Cz-Pz.
- FS_OUT, BAND (M3): 500 to 250 Hz, then a Butterworth band-pass of 0.5 to 48 Hz (Section 2.2, paragraph 1).
  ORDER = 4 and zero phase are standard choices; the paper gives neither.
- EPOCHS (M4): 5 s with 2.5 s overlap; 2 s with 1 s and 10 s with 5 s were also tried (Section 2.2, paragraph 2).
- BANDS and features (M5): mean, variance, interquartile range and five band energies (Section 2.2, paragraph 2).
  How energy is computed is open. e1, mean FFT amplitude in the band; e2, mean FFT power in the band; e3, sum
  of squares after a band-pass filter of the band (same order, zero phase).
- Artifacts (M2): the raw recordings carry no marks, so nothing is removed (a2). The dataset's own cleaned
  recordings (derivatives/) are a variant.
"""
import concurrent.futures
import hashlib
import io
import itertools
import json
import time
import urllib.request

import numpy as np
import pandas as pd
import scipy.io
import scipy.signal

DATASET = "ds004504"
VERSION = "1.0.9"  # doi:10.18112/openneuro.ds004504.v1.0.9
FS_OUT = 250
BAND = (0.5, 48.0)
ORDER = 4
EPOCHS = {"5s": (5.0, 2.5), "2s": (2.0, 1.0), "10s": (10.0, 5.0)}
BANDS = {"delta": (0.5, 4), "theta": (4, 8), "alpha": (8, 12), "beta": (12, 25), "gamma": (25, 48)}
LATERAL = ["Fp1-F7", "F7-T3", "T3-T5", "T5-O1", "Fp1-F3", "F3-C3", "C3-P3", "P3-O1",
           "Fp2-F8", "F8-T4", "T4-T6", "T6-O2", "Fp2-F4", "F4-C4", "C4-P4", "P4-O2"]
MONTAGE = LATERAL + ["Fz-Cz", "Cz-Pz"]
MONTAGES = {"m1": LATERAL + ["Fz-Cz"], "m2": LATERAL + ["Cz-Pz"], "all18": MONTAGE}
STATS = ["mean", "variance", "iqr"]
FEATURES = STATS + [f"{e}_{b}" for e in ("e1", "e2", "e3") for b in BANDS]


def _get(url, data=None, tries=5):
    headers = {"User-Agent": "registry-client", "Content-Type": "application/json"}
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data, headers), timeout=180) as r:
                return r.read()
        except OSError:
            if k == tries - 1:
                raise
            time.sleep(2 ** k)


def snapshot(tag=VERSION):
    """{path: {size, id, url}} of a snapshot; every url is pinned to it."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size id urls } } }'
             % (DATASET, tag))
    reply = json.loads(_get("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode()))
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0] if f["urls"] else None}
            for f in reply["data"]["snapshot"]["files"]}


def participants(files):
    table = pd.read_csv(io.BytesIO(_get(files["participants.tsv"]["url"])), sep="\t")
    table["Group"] = table.Group.map({"A": "AD", "F": "FTD", "C": "CN"})
    return table


def read_json(files, path):
    return json.loads(_get(files[path]["url"]))


def set_path(subject, derivative=False):
    return ("derivatives/" if derivative else "") + f"{subject}/eeg/{subject}_task-eyesclosed_eeg.set"


def read_set(files, subject, derivative=False):
    """One EEGLAB .set file, read into memory: the EEG structure and whether its checksum is the snapshot's."""
    f = files[set_path(subject, derivative)]
    raw = _get(f["url"])
    ok = hashlib.sha256(raw).hexdigest() == f["id"].split("--")[1].split(".")[0]
    m = scipy.io.loadmat(io.BytesIO(raw), squeeze_me=True, struct_as_record=False)
    if "EEG" in m:
        m = {k: getattr(m["EEG"], k) for k in m["EEG"]._fieldnames}
    return m, ok


def bandpass(x, lo, hi, fs):
    sos = scipy.signal.butter(ORDER, [lo, hi], "bandpass", fs=fs, output="sos")
    return scipy.signal.sosfiltfilt(sos, x, axis=-1)


def preprocess(x, fs, filter_first=False):
    """Bipolar signals at 250 Hz, band-passed (M3). filter_first is the order drawn in the paper's Figure 1."""
    if fs != 2 * FS_OUT:
        raise ValueError(f"sampling rate {fs}")
    if filter_first:
        return scipy.signal.resample_poly(bandpass(x, *BAND, fs), 1, 2, axis=-1)
    return bandpass(scipy.signal.resample_poly(x, 1, 2, axis=-1), *BAND, FS_OUT)


def features(x, length, step, fs=FS_OUT):
    """Epochs x derivations x FEATURES for signals (derivations x samples)."""
    n, h = int(length * fs), int(step * fs)
    cut = lambda s: np.lib.stride_tricks.sliding_window_view(s, n, axis=-1)[:, ::h].swapaxes(0, 1)
    ep = cut(x)
    q75, q25 = np.percentile(ep, [75, 25], axis=-1)
    out = [ep.mean(-1), ep.var(-1), q75 - q25]
    amplitude, f = np.abs(np.fft.rfft(ep, axis=-1)), np.fft.rfftfreq(n, 1 / fs)
    masks = [(f >= lo) & (f < hi) for lo, hi in BANDS.values()]
    out += [amplitude[..., m].mean(-1) for m in masks]
    out += [(amplitude[..., m] ** 2).mean(-1) for m in masks]
    out += [(cut(bandpass(x, lo, hi, fs)) ** 2).sum(-1) for lo, hi in BANDS.values()]
    return np.stack(out, -1)


def load_subject(files, subject, derivative=False, settings=tuple(EPOCHS)):
    """Features of one recording for the epoch settings asked for ("figure1_order" is 5 s, filtered before resampling), and a description of the file."""
    m, ok = read_set(files, subject, derivative)
    names = [str(c.labels).strip() for c in m["chanlocs"]]
    data = np.asarray(m["data"], float)
    fs = float(m["srate"])
    pairs = [d.split("-") for d in MONTAGE]
    bipolar = np.stack([data[names.index(a)] - data[names.index(b)] for a, b in pairs])
    x = preprocess(bipolar, fs)
    info = {"participant_id": subject, "checksum_ok": ok, "srate": fs, "channels": len(names),
            "samples": data.shape[1], "minutes": data.shape[1] / fs / 60, "events": int(np.size(m["event"])),
            "ref": str(m["ref"]).strip(), "subject_field": str(m["subject"]), "group_field": str(m["group"]),
            "original": str(m["comments"]).split("\\")[-1], "sd_uv": float(np.median(data.std(1))),
            "max_uv": float(np.abs(data).max()), "nan": int(np.isnan(data).sum()),
            "flat_channels": int((data.std(1) < 0.1).sum()), "bipolar_sd_uv": float(np.median(x.std(1))),
            "head": data[:, 5000:5000 + 500].astype("float32")}
    feats = {k: features(x, *EPOCHS[k]) for k in settings if k in EPOCHS}
    if "figure1_order" in settings:
        feats["figure1_order"] = features(preprocess(bipolar, fs, True), *EPOCHS["5s"])
    return info, feats


def load_all(files, subjects, derivative=False, settings=tuple(EPOCHS), workers=4):
    with concurrent.futures.ThreadPoolExecutor(workers) as pool:
        got = list(pool.map(lambda s: load_subject(files, s, derivative, settings), subjects))
    return pd.DataFrame([g[0] for g in got]), {s: g[1] for s, g in zip(subjects, got)}


def matrix(feats, montage="m1", energy="e1"):
    """Rows of 8 features x channels for one recording."""
    chan = [MONTAGE.index(c) for c in MONTAGES[montage]]
    col = [FEATURES.index(f) for f in STATS + [f"{energy}_{b}" for b in BANDS]]
    return feats[:, chan][:, :, col].reshape(len(feats), -1)


# Table 1 of the paper: men, women, mean age, SD, mean MMSE, SD, and the range of recording lengths (Section 2.1).
TABLE1 = {"AD": (6, 4, 70.5, 7.1, 19.7, 2.76, (11, 17)), "FTD": (6, 4, 67.5, 4.5, 21.5, 1.83, (11, 17)),
          "CN": (4, 4, 68.5, 7.2, 30.0, 0.0, (20, 23))}


def subsets_matching_table1(table, group, minutes=None, loosen=1):
    """How many subsets of a group have the sexes of Table 1 and its means and SDs of age and MMSE as printed
    (SD with divisor N or N - 1). With `minutes`, only participants whose recording length is in the paper's range.
    `loosen` multiplies the rounding error allowed."""
    men, women, age, age_sd, mmse, mmse_sd, (lo, hi) = TABLE1[group]
    g = table[table.Group == group]
    if minutes is not None:
        g = g[g.participant_id.map(minutes).between(lo, hi)]
    n = men + women

    def sums(sex, k):
        v = g[g.Gender == sex][["Age", "MMSE"]].to_numpy(float)
        if len(v) < k:
            return None
        idx = np.array(list(itertools.combinations(range(len(v)), k)))
        return np.stack([v[idx, 0].sum(1), (v[idx, 0] ** 2).sum(1), v[idx, 1].sum(1), (v[idx, 1] ** 2).sum(1)], 1)
    m, f = sums("M", men), sums("F", women)
    total, both, ages = 0, 0, 0
    if m is None or f is None:
        return {"group": group, "candidates": len(g), "subsets": 0, "age mean and SD match": 0, "age and MMSE match": 0}
    near = lambda x, value, digits: np.abs(x - value) <= loosen * 0.5 * 10.0 ** -digits + 1e-9
    for row in m:
        s = row + f
        am, mm = s[:, 0] / n, s[:, 2] / n
        av, mv = np.maximum(s[:, 1] / n - am ** 2, 0), np.maximum(s[:, 3] / n - mm ** 2, 0)
        sd = lambda v, value, d: near(np.sqrt(v), value, d) | near(np.sqrt(v * n / (n - 1)), value, d)
        a = near(am, age, 1) & sd(av, age_sd, 1)
        total += len(s)
        ages += int(a.sum())
        both += int((a & near(mm, mmse, 1) & sd(mv, mmse_sd, 2)).sum())
    return {"group": group, "candidates": len(g), "subsets": total, "age mean and SD match": ages,
            "age and MMSE match": both}
