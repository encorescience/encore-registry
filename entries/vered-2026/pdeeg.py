"""Loading, preprocessing, features, clustering and tests for OPENNEURO:ds007526 (Vered et al. 2026).

Vered et al. (2026), Movement Disorders, doi:10.1002/mds.70348. The dataset holds raw 250 Hz EEG
(64 channels and the reference VREF) of 116 PD patients and 28 controls, seated and walking. Files
are streamed from the pinned snapshot into memory; nothing is written to disk.

Where the parameters come from ("M1" to "M7" are the method notes in claims/vered-2026.yaml):

- Preprocessing (M1) follows the toolkit the paper links (github.com/RonMon1994/
  EEG-Preprocessing-Toolkit at ce58170: remove_chans.m, perform_ica.m,
  flag_and_remove_artifacts.m), written here in Python as MATLAB and EEGLAB cannot be locked:
  * `bandpass`: pop_eegfiltnew 0.5 to 40 Hz (firfilt: Hamming window, order 3.3 / df * fs with
    df = 0.5 Hz, cutoffs 0.25 and 40.25 Hz, zero phase, ends padded with the end value).
  * `bad_channels`: clean_channels.m of clean_rawdata at e8dc8c8 (the version before April 2024,
    the date of the toolkit's main.m), criteria 0.8 and 4, its defaults (5 s windows, 50 random
    subsets of a quarter of the channels, at most half of the recording bad, MATLAB's default
    random stream, which is numpy's RandomState(5489)).
  * `ica_clean`: extended infomax with stop 1e-10 and at most 512 steps, as runica, in MNE's
    implementation (its learning rate and block size), after reduction to the rank of the data as
    pop_runica does; random state 42 as in the toolkit. Components are labelled by ICLabel
    (mne-icalabel's port of the network) and removed at the toolkit's thresholds.
- Features (M2), matrix (M3), models (M4) and tests (M6): the paper's code (github.com/DanielVered/
  EEG-based-PD-Subtyping at e8c6780: FeatureExtraction.py, ClusteringUtilz.py, the notebooks).
  UMAP's version is open (M4): 0.5.7 is assumed. The authors' model files (`published_umap`) hold the
  attributes of releases 0.5.5 to 0.5.7 and not one that 0.5.8 added, and were saved with scikit-learn
  1.6.1 (January 2025), when 0.5.7 was the newest release.
- Cluster names (M5): `match_table` (reading a) and `match_labels` (reading b).
"""

from __future__ import annotations

import hashlib
import io
import json
import os
import multiprocessing
import re
import urllib.request
import warnings
from concurrent.futures import ProcessPoolExecutor

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numba
import numpy as np
import pandas as pd
import scipy.io
import scipy.signal
from scipy.interpolate import pchip_interpolate

DATASET, TAG = "ds007526", "1.0.2"
CODE = "https://raw.githubusercontent.com/DanielVered/EEG-based-PD-Subtyping/e8c6780629c56360123ce0f0dc44e7af41780667/"
FS = 250
BANDS = {"theta": (4, 8), "alpha": (8, 13), "beta": (13, 30), "gamma": (30, 40)}
FEATURES = ["theta", "alpha", "beta", "gamma", "exponent", "LZC", "PermEn"]
PUBLISHED_NAMES = {**{f"{b}_relative_bandpower": b for b in BANDS}, "fooof_exponent": "exponent",
                   "LZC_mean": "LZC", "PermEn_mean": "PermEn"}
NOT_SCALP = ["EOG1", "EOG2", "EOG3", "EOG4", "VREF"]

# Table S1 of the supplement (the same mapping as ELECTRODE_REGION_MAP in FeatureExtraction.py).
REGIONS = {
    "FrontalRight": "F2 F4 F6 F8 F10 FC2 FC4 FC6 AF4 Fp2 FT8", "FrontalMidline": "Fz FCz AFz",
    "FrontalLeft": "F1 F3 F5 F7 F9 FC1 FC3 FC5 AF3 Fp1 FT7", "CentralRight": "C2 C4 C6",
    "CentralLeft": "C1 C3 C5", "ParietalRight": "P2 P4 P6 P8 P10 CP2 CP6 PO4",
    "ParietalMidline": "Pz POz", "ParietalLeft": "P1 P3 P5 P7 P9 CP1 CP5 PO3",
    "TemporalRight": "T8 T10 TP8 TP10", "TemporalLeft": "T7 T9 TP7 TP9",
    "OccipitalRight": "O2", "OccipitalMidline": "Oz", "OccipitalLeft": "O1"}
REGION_OF = {e: r for r, es in REGIONS.items() for e in es.split()}


# ---------------------------------------------------------------- reading the snapshot
def fetch(url, tries=4):
    for i in range(tries):
        try:
            return urllib.request.urlopen(url, timeout=180).read()
        except Exception:
            if i == tries - 1:
                raise


def list_files(tag=TAG):
    """Files of a snapshot: {path: {size, id, urls}}; urls[0] is pinned to the snapshot."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    req = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                 {"Content-Type": "application/json"})
    files = json.load(urllib.request.urlopen(req, timeout=180))["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files if not f["directory"]}


def read_text(files, name):
    return fetch(files[name]["urls"][0]).decode("utf-8-sig")


def read_tsv(files, name):
    return pd.read_csv(io.StringIO(read_text(files, name)), sep="\t")


def load_set(url):
    """An EEGLAB .set file: data (channels, samples; microvolts), labels, positions (m; x right, y front)."""
    m = scipy.io.loadmat(io.BytesIO(fetch(url)), squeeze_me=True, struct_as_record=False)
    data = m["data"]
    ch = [str(c.labels) for c in m["chanlocs"]]
    # EEGLAB's X points to the nose and Y to the left ear.
    pos = np.array([[-c.Y, c.X, c.Z] for c in m["chanlocs"]], float)
    return np.asarray(data, float), ch, pos, float(m["srate"])


# ---------------------------------------------------------------- preprocessing (M1)
def _fir(x, b):
    """Zero-phase FIR with both ends padded by their end value (firfilt.m)."""
    g = (len(b) - 1) // 2
    padded = np.concatenate([np.repeat(x[:, :1], g, 1), x, np.repeat(x[:, -1:], g, 1)], 1)
    return scipy.signal.oaconvolve(padded, b[None, :], mode="valid", axes=1)


def _lowpass_kernel(order, cutoff):
    n = np.arange(order + 1) - order / 2
    k = 2 * cutoff / FS * np.sinc(2 * cutoff / FS * n) * np.hamming(order + 1)
    return k / k.sum()


def _invert(k):
    k = -k
    k[len(k) // 2] += 1
    return k


def bandpass(x):
    """pop_eegfiltnew(0.5, 40). As in firws.m each kernel has unit gain at 0 Hz before it is inverted,
    so that the band-pass has none there: the raw traces drift by thousands of microvolts."""
    order = int(np.ceil(3.3 / (0.5 / FS) / 2) * 2)
    b = _invert(_lowpass_kernel(order, 0.25) + _invert(_lowpass_kernel(order, 40.25)))
    return _fir(x - x.mean(1, keepdims=True), b)


def _lowpass45(x):
    """filtfilt_fast with design_fir(100, [0 45 50 Nyquist], [1 1 0 0]) of clean_rawdata."""
    n, nfft = 100, 512
    f = pchip_interpolate(np.round(np.array([0, 2 * 45 / FS, 2 * 50 / FS, 1]) * nfft), [1, 1, 0, 0], np.arange(nfft + 1))
    f = f * np.exp(-(0.5 * n) * 1j * np.pi * np.arange(nfft + 1) / nfft)
    b = np.real(np.fft.ifft(np.concatenate([f, np.conj(f[-2:0:-1])])))[:n + 1]
    b = b * (0.54 - 0.46 * np.cos(2 * np.pi * np.arange(n + 1) / n))
    return scipy.signal.filtfilt(b, [1.0], x, axis=1, padlen=n + 1)


def _spline_g(cos, order=4, terms=60):
    n = np.arange(1, terms)
    c = np.concatenate([[0.0], (2 * n + 1) / (n * n + n) ** order]) / (4 * np.pi)
    return np.polynomial.legendre.legval(cos, c)


def _spline_interpolate(src, dest, lam=1e-5):
    """sphericalSplineInterpolate.m: (destinations, sources) weights."""
    src, dest = (p / np.linalg.norm(p, axis=1, keepdims=True) for p in (src, dest))
    k = len(src)
    c = np.ones((k + 1, k + 1))
    c[:k, :k] = _spline_g(np.clip(src @ src.T, -1, 1)) + lam * np.eye(k)
    c[k, k] = 0
    return np.hstack([_spline_g(np.clip(dest @ src.T, -1, 1)), np.ones((len(dest), 1))]) @ np.linalg.pinv(c)[:, :k]


def _mad(a):
    return np.median(np.abs(a - np.median(a, 1, keepdims=True)), 1)


def bad_channels(x, pos, corr=0.8, noise=4.0):
    """clean_channels.m. Returns (bad by prediction from other channels, over the line noise limit).

    The last channel is VREF, all zero and without a position. It takes no part in the prediction.
    The toolkit has VREF in the data at this step (it removes it after re-referencing), so
    clean_channels.m computes 0/0 for its noise ratio, MATLAB's median over channels is then NaN,
    and the line noise criterion rejects nothing. The second output is the criterion without VREF;
    `process` does not use it to reject channels, and the notebook checks this reading against the
    electrodes in the paper's own feature table.
    """
    c_all, s = x.shape
    low = _lowpass45(x)
    x, low, pos = x[:-1], low[:-1], pos[:-1]
    n = len(x)
    ratio = _mad(x - low) / _mad(low)
    dev = ratio - np.median(ratio)
    by_noise = dev / (np.median(np.abs(dev)) * 1.4826) > noise
    size, k = int(np.floor(0.25 * c_all + 0.5)), 50
    rand = np.random.RandomState(5489)
    weights = [None] * k
    for i in range(k - 1, -1, -1):
        pool, pick = list(range(n)), []
        while len(pick) < size:
            pick.append(pool.pop(int(np.floor((len(pool) - 1) * rand.random_sample() + 0.5))))
        weights[i] = (pick, _spline_interpolate(pos[pick], pos).astype(np.float32))
    win = 5 * FS
    offsets = np.arange(0, s - win, win)
    low = low.astype(np.float32)
    flagged = np.zeros(n)
    for o in offsets:
        xx = low[:, o:o + win]
        est = np.stack([w @ xx[p] for p, w in weights])
        # sort(...)(:,:,round(end/2)): the 25th of 50 values
        yy = np.partition(est, k // 2 - 1, axis=0)[k // 2 - 1]
        with np.errstate(invalid="ignore", divide="ignore"):
            r = (xx * yy).sum(1) / (np.sqrt((xx ** 2).sum(1)) * np.sqrt((yy ** 2).sum(1)))
        flagged += r < corr
    by_corr = flagged * win > 0.5 * s
    pad = np.zeros(c_all - n, bool)
    return np.concatenate([by_corr, pad]), np.concatenate([by_noise, pad])


def ica_clean(x, ch, pos, seed=42):
    """Extended ICA, ICLabel, removal of artifact components (toolkit thresholds). x in microvolts."""
    import mne
    from mne_icalabel.iclabel import iclabel_label_components
    mne.set_log_level("ERROR")
    info = mne.create_info(ch, FS, "eeg")
    raw = mne.io.RawArray(x * 1e-6, info, verbose="ERROR")
    raw.set_montage(mne.channels.make_dig_montage(dict(zip(ch, pos)), nasion=[0, 0.0984, 0], lpa=[-0.0984, 0, 0],
                                                  rpa=[0.0984, 0, 0], coord_frame="head"))
    # The average reference leaves the EOG channels out, so the rank is one below the channel count.
    rank = int(np.linalg.matrix_rank(np.cov(x)))
    ica = mne.preprocessing.ICA(rank, method="infomax", fit_params=dict(extended=True, w_change=1e-10),
                                max_iter=512, random_state=seed)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        ica.fit(raw, verbose="ERROR")
        prob = iclabel_label_components(raw, ica, inplace=False)
    # brain, muscle, eye, heart, line noise, channel noise, other: pop_icflag thresholds
    drop = np.flatnonzero((prob >= np.array([9, 0.8, 0.5, 0.8, 0.8, 0.8, 9])).any(1))
    out = ica.apply(raw.copy(), exclude=list(drop), verbose="ERROR").get_data() * 1e6
    return out, {"rank": rank, "n_iter": int(ica.n_iter_), "removed": len(drop), "eye": int((prob[:, 2] >= 0.5).sum()),
                 "muscle": int((prob[:, 1] >= 0.8).sum())}


# ---------------------------------------------------------------- features (M2)
@numba.njit(cache=False)
def _lz76(s):
    """Number of phrases of the Lempel-Ziv (1976) parsing of a 0/1 sequence, by a suffix automaton."""
    n = len(s)
    nxt = np.full((2 * n + 2, 2), -1, np.int32)
    link = np.full(2 * n + 2, -1, np.int32)
    length = np.zeros(2 * n + 2, np.int32)
    first = np.zeros(2 * n + 2, np.int32)      # end of the first occurrence of the state's strings
    size, last = 1, 0
    for i in range(n):
        c, cur = s[i], size
        size += 1
        length[cur], first[cur] = length[last] + 1, i
        p = last
        while p != -1 and nxt[p, c] == -1:
            nxt[p, c] = cur
            p = link[p]
        if p == -1:
            link[cur] = 0
        else:
            q = nxt[p, c]
            if length[p] + 1 == length[q]:
                link[cur] = q
            else:
                k = size
                size += 1
                length[k], first[k], link[k] = length[p] + 1, first[q], link[q]
                nxt[k, 0], nxt[k, 1] = nxt[q, 0], nxt[q, 1]
                while p != -1 and nxt[p, c] == q:
                    nxt[p, c] = k
                    p = link[p]
                link[q] = link[cur] = k
        last = cur
    phrases, state, open_phrase = 0, 0, False
    for j in range(n):
        state, open_phrase = nxt[state, s[j]], True
        if first[state] == j:                  # not seen before position j: the phrase ends here
            phrases, state, open_phrase = phrases + 1, 0, False
    return phrases + open_phrase


def lzc(c):
    """antropy.lziv_complexity(c > mean, normalize=True), same value, linear time."""
    s = (c > c.mean()).astype(np.uint8)
    return _lz76(s) / (len(s) / np.log2(len(s)))


def features(x):
    """Seven features per channel, with absolute band power and the 4 to 40 Hz total (FeatureExtraction.py)."""
    import antropy
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        from fooof import FOOOFGroup
    f, p = scipy.signal.welch(x, fs=FS, nperseg=1000)
    keep = (f > 4) & (f < 40)
    f, p = f[keep], p[:, keep]
    total = np.trapezoid(p, f, axis=1)
    out = {"total": total}
    for b, (lo, hi) in BANDS.items():
        m = (f >= lo) & (f <= hi)
        out["abs_" + b] = np.trapezoid(p[:, m], f[m], axis=1)
        out[b] = out["abs_" + b] / total
    fg = FOOOFGroup(peak_width_limits=[1, 12], min_peak_height=0, max_n_peaks=np.inf, aperiodic_mode="fixed", verbose=False)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        fg.fit(f, p, [4, 40])
    out["exponent"] = fg.get_params("aperiodic_params", "exponent")
    out["LZC"] = np.array([lzc(c) for c in x])
    # EntropyHub's PermEn(m=3)[1][-1] is the entropy in bits divided by m - 1 (M2)
    out["PermEn"] = np.array([antropy.perm_entropy(c, order=3, delay=1, normalize=False) for c in x]) / 2
    return pd.DataFrame(out)


def process(job):
    """One recording, from its URL to its feature table (a row per kept electrode) and a log."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        x, ch, pos, srate = load_set(job["url"])
        log = {k: job[k] for k in ("subject", "condition")}
        log.update(srate=srate, channels=len(ch), seconds=x.shape[1] / FS, vref_max=float(np.abs(x[-1]).max()),
                   sd_uv=float(np.median(x[:-1].std(1))),
                   start=hashlib.sha1(x[:60, :2500].tobytes()).hexdigest()[:12],
                   end=hashlib.sha1(x[:60, -2500:].tobytes()).hexdigest()[:12])
        f, raw_psd = scipy.signal.welch(x[:60, :60000], fs=FS, nperseg=1000)
        mains = (f > 45) & (f < 55)
        log["mains_hz"] = float(f[mains][np.median(raw_psd[:, mains], 0).argmax()])
        x = bandpass(x)
        bad, noisy = bad_channels(x, pos)
        log.update(bad=" ".join(c for c, b in zip(ch, bad) if b), noisy=" ".join(c for c, b in zip(ch, noisy) if b))
        keep = [i for i, c in enumerate(ch) if not bad[i] and c != "VREF"]
        x, names, pos = x[keep], [ch[i] for i in keep], pos[keep]
        scalp = np.array([n not in NOT_SCALP for n in names])
        x[scalp] -= x[scalp].mean(0)
        x, info = ica_clean(x, names, pos)
        log.update(info)
        table = features(x[scalp])
        table.insert(0, "electrode", [n for n, s in zip(names, scalp) if s])
        table.insert(0, "condition", job["condition"])
        table.insert(0, "subject", job["subject"])
        return table, log


def _quiet():
    """Worker start: numba, onnxruntime and fooof print import notices on stderr."""
    os.dup2(os.open(os.devnull, os.O_WRONLY), 2)
    warnings.filterwarnings("ignore")


def pool(workers=4):
    """Worker processes, started afresh (forking after OpenMP has run is unsafe)."""
    return ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn"), initializer=_quiet)


def extract_all(files, people, workers=4):
    """Every recording of the dataset: the per-electrode feature table and one log row per recording."""
    jobs = []
    for pid, sid in zip(people.participant_id, people.subject_id):
        for task, condition in (("rest", "sit"), ("walk", "walk")):
            name = f"{pid}/eeg/{pid}_task-{task}_eeg.set"
            if name in files:
                jobs.append({"subject": sid, "condition": condition, "url": files[name]["urls"][0], "size": files[name]["size"]})
    jobs.sort(key=lambda j: -j["size"])                       # the few long recordings first
    with pool(workers) as ex:
        results = list(ex.map(process, jobs))
    table = pd.concat([t for t, _ in results], ignore_index=True).sort_values(["subject", "condition", "electrode"], ignore_index=True)
    return table, pd.DataFrame([l for _, l in results]).sort_values(["subject", "condition"], ignore_index=True)


def published_features():
    """The authors' per-electrode feature table (EEG Data/EEGFeatures.csv), in the layout of `extract_all`."""
    t = pd.read_csv(io.BytesIO(fetch(CODE + "EEG%20Data/EEGFeatures.csv")), usecols=["Electrode", "FeatureName", "RawValue", "Condition", "Subject"])
    t = t[t.FeatureName.isin(PUBLISHED_NAMES)]
    t = t.assign(feature=t.FeatureName.map(PUBLISHED_NAMES), condition=t.Condition.str.replace("rest_", ""))
    w = t.pivot(index=["Subject", "condition", "Electrode"], columns="feature", values="RawValue").reset_index()
    w.columns.name = None
    return w.rename(columns={"Subject": "subject", "Electrode": "electrode"})


def published_clusters(subjects):
    """The authors' assignments (Models/*_clusters.csv) for the given patients."""
    names = {"K-Means": "Kmeans", "GMM": "GMM", "DBSCAN": "DBSCAN"}
    return {k: pd.read_csv(io.BytesIO(fetch(f"{CODE}Models/{v}_clusters.csv"))).set_index("Subject").clusterID.reindex(subjects).values
            for k, v in names.items()}


def published_umap(name, components, patients=116):
    """What the authors' model file Models/UMAP_<name>.pkl holds: its short strings (attribute names, settings and
    versions) and the stored UMAP embedding. The file is read as bytes and never unpickled, as a pickle can run code."""
    b = fetch(f"{CODE}Models/UMAP_{name}.pkl")
    words = []
    for m in re.finditer(rb"\x8c([\x01-\x40])", b):          # opcode SHORT_BINUNICODE and the length
        w = b[m.end():m.end() + m.group(1)[0]]
        if re.fullmatch(rb"[\x20-\x7e]+", w):
            words.append(w.decode())
    # joblib writes an array after its wrapper as one byte with the length of the padding, the padding, the values
    k = b.index(b"\x8c\x0aembedding_")
    m = re.compile(rb"ub([\x01-\x10])\xff").search(b, k)
    start = m.end(1) + m.group(1)[0]
    return words, np.frombuffer(b[start:start + 4 * patients * components], "<f4").reshape(patients, components)
