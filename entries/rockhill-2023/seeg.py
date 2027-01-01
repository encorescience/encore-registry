"""Loading and measures for the sEEG keypress data of OpenNeuro ds004473, snapshot 1.0.2.

Rockhill et al. (2023), J. Neural Eng., doi:10.1088/1741-2552/acae0a.

Files are read over HTTP at the addresses the snapshot lists, into memory; nothing is written to
disk. M1 to M13 and O1 to O7 are the numbered methods and open details in the opening comment of
claims/rockhill-2023.yaml, which cites the paper and its code for each.
Code: github.com/alexrockhill/EMU_analysis at commit 588177d184948ffc2b6d454b3c2ce6986b6f64f1.

Where the parameters come from:

- Channels, reference, epochs, frequencies, boxes, excluded contacts: M1, M3, M4, M10, O1, which
  take them from utils.load_raw, params.py and 4_plotting.py.
- Trials: M2. Trials with the wrong key or no key are dropped, as the Methods (Task) say. The
  published code keeps them, and the legend of Figure 1 also asks for a press "within the cue period";
  accuracies are computed for both of these as variants.
- Spectrogram: M4, with the wavelets of mne.time_frequency.morlet (what tfr_array_morlet uses).
  Each trial is convolved within a segment that holds the whole wavelet on either side, which
  gives the values of a transform of the continuous signal without transforming the gaps.
- SVM: M5. The principal components are computed exactly, from the matrix of inner products
  between epochs, and not with scikit-learn's randomized approximation, so they need no seed. The
  notebook compares the two.
- Cluster test: M8, written out here because it is run about 2000 times; the notebook compares it with
  mne.stats.permutation_cluster_1samp_test.
- CSP: M13, with MNE's formulas (concatenated covariance, mutual-information order, four
  components, log power) computed from one covariance per epoch. The notebook compares it with
  mne.decoding.CSP. The average reference leaves one direction without signal, which current
  MNE removes before the decomposition; so does this.
"""

from __future__ import annotations

import os

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")   # the work is split over processes

import gzip
import io
import json
import multiprocessing as mp
import pickle
import time
import urllib.parse
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor

import mne
import numpy as np
import pandas as pd
import requests
import scipy.fft as sfft
from mne._freesurfer import read_freesurfer_lut
from mne.time_frequency import morlet
from nibabel.freesurfer.mghformat import MGHImage
from scipy import linalg, ndimage, signal, stats
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.svm import SVC

mne.set_log_level("ERROR")
DATASET, TAG = "ds004473", "1.0.2"
SUBJECTS = [1, 2, 5, 6, 9, 10, 11, 12]
TASK = "SlowFast"
ALPHA = 0.01
FREQS = np.concatenate([np.linspace(1, 10, 10), np.logspace(np.log(11), np.log(250), 40, base=np.e)])
ROWS = np.concatenate([[0], FREQS])          # row 0 is the filtered voltage
N_TIMES = 1000
TIMES = {"event": np.linspace(-0.5, 0.5, N_TIMES), "go": np.linspace(0, 1, N_TIMES)}
EPOCHS = {"baseline": ("Fixation", -1.5), "null": ("Fixation", -2.499),
          "event": ("Response", -0.5), "go": ("Go Cue", 0.0)}            # params.EVENTS
N_COMP = 50                                  # Methods, Classification
SPLIT = 99                                   # train_test_split(random_state=99), the paper's own split
N_PERM = 1024
T_THRESH = stats.t.ppf(1 - ALPHA, 978)       # Methods: 99% of a t distribution with 978 df
# params.EXCLUDE_CH, the contacts the code drops as epileptogenic
EXCLUDE = (["sub-1_LENT1", "sub-1_LENT2", "sub-1_LENT5", "sub-1_LENT6"]
           + [f"sub-2_{e}{n}" for e in ("LAMG", "LAHP") for n in range(1, 5)]
           + [f"sub-9_LAMY{n}" for n in range(1, 5)]
           + [f"sub-10_{e}{n}" for e in ("LAH", "LPH") for n in range(1, 5)]
           + [f"sub-11_{e}{n}" for e in ("LAH", "LPH", "LAMY") for n in range(1, 5 if e == "LPH" else 6)]
           + [f"sub-12_LPHGB{n}" for n in list(range(1, 6)) + list(range(8, 15))]
           + [f"sub-12_LSTGPH{n}" for n in range(6, 10)])
# 4_plotting.py `areas`: fmin, fmax (Hz), tmin, tmax (s)
BOXES = {"pre beta": (22, 37, -0.35, -0.05), "delta": (1, 4, -0.5, 0.25), "ERP": (0, 0, -0.5, 0.5),
         "post high beta": (27, 36, 0.05, 0.2), "post low beta": (14, 23, 0.1, 0.25),
         "post gamma": (43, 140, 0.1, 0.23), "pre alpha": (7, 13, -0.25, 0)}
# O3 (b): the abstract's bands in the same windows
BOXES_B = {"pre beta": (13, 30, -0.35, -0.05), "delta": (1, 4, -0.5, 0.25), "ERP": (0, 0, -0.5, 0.5),
           "post high beta": (13, 30, 0.05, 0.2), "post low beta": (13, 30, 0.1, 0.25),
           "post gamma": (60, 90, 0.1, 0.23), "pre alpha": (8, 15, -0.25, 0)}
CSP_FREQS = np.logspace(np.log(8), np.log(250), 50, base=np.e)
CSP_WINDOWS = np.arange(0.1, 2, 0.2)         # centres, s from the start of the 2 s epoch


def seed(claim: str, k: int = 0) -> int:
    """The protocol's seed for a claim; k = 1..4 gives the four further seeds."""
    return (zlib.crc32(f"rockhill-2023/{claim}".encode()) + 1000 * k) % 2**32


# --- files --------------------------------------------------------------------

_FILES: dict = {}


def files() -> dict:
    """The snapshot's files, by name: size, id (checksum) and the address pinned to the snapshot."""
    if not _FILES:
        query = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true)'
                 '{filename size annexed directory id urls}}}' % (DATASET, TAG))
        r = _retry(lambda: requests.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=120))
        for f in r.json()["data"]["snapshot"]["files"]:
            if not f["directory"]:
                _FILES[f["filename"]] = f
    return _FILES


def _retry(call, n=5):
    for i in range(n):
        try:
            r = call()
            r.raise_for_status()
            return r
        except requests.RequestException:
            if i == n - 1:
                raise
            time.sleep(2**i)


def _url(name):
    return urllib.parse.quote(files()[name]["urls"][0], safe=":/?=&%")


def read(name: str) -> bytes:
    return _retry(lambda: requests.get(_url(name), timeout=300)).content


def read_range(name: str, start: int, stop: int) -> bytes:
    """Bytes start to stop of a large file, fetched in parallel pieces."""
    url, step = _url(name), 2**24
    parts = [(a, min(a + step, stop)) for a in range(start, stop, step)]
    with ThreadPoolExecutor(8) as ex:
        got = ex.map(lambda p: _retry(lambda: requests.get(
            url, headers={"Range": f"bytes={p[0]}-{p[1] - 1}"}, timeout=300)).content, parts)
        return b"".join(got)


def tsv(name: str) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(read(name)), sep="\t")


def clean(name: str) -> str:
    return name.replace(" ", "")


# --- behaviour and channels ---------------------------------------------------

def behaviour(sub: int) -> tuple[pd.DataFrame, dict]:
    """The behavioural table, with `hit` (the key pressed is the key of the arrow shown)
    and `late` (pressed after the arrow had gone)."""
    base = f"sub-{sub}/beh/sub-{sub}_task-{TASK}_beh"
    beh, meta = tsv(base + ".tsv"), json.loads(read(base + ".json"))
    expected = np.where(beh.left_or_right == "right", meta["rightkey"], meta["leftkey"])
    beh["hit"] = beh.keypressed == expected
    beh["late"] = (beh.keypressed != 0) & (beh.RT > beh.target_duration)     # after the arrow had gone
    return beh, meta


def events(sub: int) -> pd.DataFrame:
    """One row per trial with photodiode timing: samples of the four events, `hit`, and the stored
    5 mV rejection mask."""
    ev = tsv(f"sub-{sub}/ieeg/sub-{sub}_task-{TASK}_events.tsv")
    ev.columns = [c.lstrip("\ufeff") for c in ev.columns]
    out = pd.DataFrame({k: ev.loc[ev.trial_type == k, "sample"].to_numpy()
                        for k in ("Fixation", "ISI Onset", "Go Cue", "Response")})
    beh = behaviour(sub)[0]
    timed = beh[beh.pd_parser_sample.notna()]
    assert (timed.pd_parser_sample.to_numpy() == out["Fixation"].to_numpy()).all()
    out["hit"], out["late"], out["key"], out["RT"] = (
        timed[c].to_numpy() for c in ("hit", "late", "keypressed", "RT"))
    out["stored_keep"] = tsv(f"derivatives/mne-ieeg/sub-{sub}/ieeg/sub-{sub}_reject_mask.tsv")["keep"].to_numpy()
    return out


def channels(sub: int) -> pd.DataFrame:
    """M1: sEEG channels, with `bad` and `located` (listed in the localization file), positions in m."""
    ch = tsv(f"sub-{sub}/ieeg/sub-{sub}_task-{TASK}_channels.tsv")
    ch["row"] = np.arange(len(ch))
    ch = ch[ch.type == "SEEG"].copy()
    ch["key"] = ch.name.map(clean)
    el = tsv(f"sub-{sub}/ieeg/sub-{sub}_space-ACPC_electrodes.tsv").set_index("name")[["x", "y", "z"]]
    el.index = el.index.map(clean)
    ch = ch.join(el, on="key")
    from mne._fiff.meas_info import read_meas_info
    from mne._fiff.open import fiff_open
    f, tree, _ = fiff_open(io.BytesIO(read(
        f"derivatives/mne-ieeg/sub-{sub}/ieeg/sub-{sub}_task-{TASK}_info.fif")), preload=True)
    info = read_meas_info(f, tree)[0]
    listed = {clean(c) for c in info["ch_names"]}
    ch["bad"], ch["located"] = ch.status.eq("bad"), ch.key.isin(listed)
    return ch


# --- recording ----------------------------------------------------------------

class Recording:
    """The good sEEG channels of one subject from 5 s before the first event to 5 s after the last
    (utils.load_raw), float32 microvolts."""

    def __init__(self, sub: int):
        name = f"sub-{sub}/ieeg/sub-{sub}_task-{TASK}_ieeg.edf"
        head = read_range(name, 0, 2**16)
        ns, size = int(head[252:256]), int(head[184:192])

        def field(offset, width):
            a = 256 + offset * ns
            return [head[a + i * width:a + (i + 1) * width].decode("latin1").strip() for i in range(ns)]
        spr = {int(v) for v in field(216, 8)}
        assert len(spr) == 1
        spr = spr.pop()
        self.sub, self.sf = sub, spr / float(head[244:252])
        self.labels, self.units = field(0, 16), field(96, 8)
        pmin, pmax, dmin, dmax = (np.array(field(o, 8), float) for o in (104, 112, 120, 128))
        self.ev = events(sub)
        cols = ["Fixation", "ISI Onset", "Go Cue", "Response"]
        pad = int(5 * self.sf)
        first = (self.ev[cols].to_numpy().min() - pad) // spr
        last = (self.ev[cols].to_numpy().max() + pad) // spr + 1
        self.start = int(first * spr)
        raw = np.frombuffer(read_range(name, size + first * 2 * ns * spr, size + last * 2 * ns * spr), "<i2")
        raw = raw.reshape(last - first, ns, spr)
        ch = channels(sub)
        ch = ch[~ch.bad & ch.located]
        assert [clean(self.labels[r]) for r in ch.row] == list(ch.key)
        self.ch = ch.reset_index(drop=True)
        self.names = [f"sub-{sub}_{k}" for k in ch.key]
        gain = (pmax - pmin) / (dmax - dmin)
        self.x = np.empty((len(ch), (last - first) * spr), np.float32)
        for i, r in enumerate(ch.row):
            v = raw[:, r, :].reshape(-1)
            self.x[i] = (v - v.mean()) * gain[r]
        del raw
        self.x -= self.x.mean(0)

    def _bipolar(self, max_dist=0.01):
        """utils.bipolar_reference: each contact minus the next on its electrode, within 1 cm."""
        split = self.ch.key.str.extract(r"^(.*?)(\d+)$")
        index = {k: i for i, k in enumerate(self.ch.key)}
        pos, pairs = self.ch[["x", "y", "z"]].to_numpy(), []
        for i, (e, n) in enumerate(split.to_numpy()):
            j = index.get(f"{e}{int(n) + 1}")
            if j is not None and np.linalg.norm(pos[i] - pos[j]) <= max_dist:
                pairs.append((i, j))
        self.pairs = [(self.names[i], self.names[j]) for i, j in pairs]
        self.x = np.stack([self.x[i] - self.x[j] for i, j in pairs])
        self.names = [f"{a}-{b.split('_')[1]}" for a, b in self.pairs]

    def at(self, event, offset):
        """First sample of each trial's window, relative to the loaded part."""
        return self.ev[event].to_numpy() - self.start + int(round(offset * self.sf))

    def keep(self, limit=5000.0):
        """M2: no channel over 5 mV peak to peak, -2.5 to 2 s around Fixation, linearly detrended."""
        n = int(round(2 * self.sf)) - int(round(-2.5 * self.sf)) + 1
        out = []
        for a in self.at("Fixation", -2.5):
            seg = signal.detrend(self.x[:, a:a + n], axis=1)
            out.append(np.ptp(seg, axis=1).max() <= limit)
        return np.array(out)


# --- spectrogram --------------------------------------------------------------

def _segments(x, starts, length):
    """Rows of x from each start, zero where they leave the recording."""
    out = np.zeros((len(starts), length), np.float32)
    for o, a in zip(out, starts):
        lo, hi = max(a, 0), min(a + length, x.size)
        if hi > lo:
            o[lo - a:hi - a] = x[lo:hi]
    return out


_WAVELETS: dict = {}


def _groups(sf):
    """Wavelets by length, so that high frequencies use short segments."""
    if sf not in _WAVELETS:
        w = [v.astype(np.complex64) for v in morlet(sf, FREQS, 7.0, zero_mean=True)]
        _WAVELETS[sf] = [(idx, [w[i] for i in idx]) for idx in
                         (range(0, 2), range(2, 5), range(5, 10), range(10, 25), range(25, 50))]
    return _WAVELETS[sf]


def spectrograms(rec: Recording, i: int, trials: np.ndarray, which=("baseline", "null", "event", "go")):
    """M4 for one channel: {epoch: trials x 51 x 1000}, each row of each trial less its median and
    over its SD from -2.5 to 2 s around that trial's Fixation."""
    x, sf = rec.x[i], rec.sf
    full_a = rec.at("Fixation", -2.5)[trials]
    full_n = int(round(2 * sf)) - int(round(-2.5 * sf)) + 1
    begin = {k: rec.at(*EPOCHS[k])[trials] for k in which}
    end = np.max([full_a + full_n] + [b + N_TIMES for b in begin.values()], axis=0)
    span = int((end - full_a).max())
    out = {k: np.empty((len(full_a), len(ROWS), N_TIMES), np.float32) for k in which}
    take = {k: (b - full_a)[:, None] + np.arange(N_TIMES) for k, b in begin.items()}

    def put(row, seg):
        ref = seg[:, :full_n]
        med, sd = np.median(ref, axis=1)[:, None], ref.std(axis=1)[:, None]
        for k in which:
            out[k][:, row] = (np.take_along_axis(seg, take[k], axis=1) - med) / sd

    volt = mne.filter.filter_data(x.astype(float), sf, 0.1, 40.0).astype(np.float32)
    put(0, _segments(volt, full_a, span))
    for idx, waves in _groups(sf):
        pad = max(w.size for w in waves) // 2
        n = sfft.next_fast_len(span + 2 * pad)
        spec = sfft.fft(_segments(x, full_a - pad, span + 2 * pad), n, axis=1)
        for f, w in zip(idx, waves):
            half = w.size // 2
            kernel = np.zeros(n, np.complex64)
            kernel[:half + 1], kernel[-half:] = w[half:], w[:half]
            z = sfft.ifft(spec * sfft.fft(kernel), axis=1, overwrite_x=True)[:, pad:pad + span]
            put(f + 1, z.real**2 + z.imag**2)
    return out


# --- SVM ----------------------------------------------------------------------

def _split(n, random_state):
    """train_test_split on the stacked (baseline, other) epochs: row numbers and labels."""
    y = np.repeat([0, 1], n)
    tr, te = train_test_split(np.arange(2 * n), test_size=0.2, random_state=random_state)
    return tr, te, y


def _pca(K, tr, te, n_comp):
    """Whitened component scores of train and test rows from the inner products K."""
    ktr = K[np.ix_(tr, tr)].astype(float)
    row = ktr.mean(1)
    kc = ktr - row[:, None] - row[None] + row.mean()
    val, vec = linalg.eigh(kc, subset_by_index=[len(tr) - n_comp, len(tr) - 1])
    val, vec = val[::-1], vec[:, ::-1]
    s = np.sqrt(val)
    kte = K[np.ix_(te, tr)].astype(float)
    kte = kte - kte.mean(1)[:, None] - row[None] + row.mean()
    root = np.sqrt(len(tr) - 1)
    return vec * root, kte @ vec / val * root, vec / s, val.sum() / np.trace(kc)


def svm(K, n, random_state=SPLIT, n_comp=N_COMP, X=None):
    """M5 from the inner products of the stacked (baseline, other) epochs. Returns the test
    accuracy, the variance explained, and with X the coefficient map (M7)."""
    tr, te, y = _split(n, random_state)
    a, b, load, var = _pca(K, tr, te, n_comp)
    clf = SVC(kernel="precomputed").fit(a @ a.T, y[tr])     # the linear kernel, computed once
    coef = clf.dual_coef_[0] @ a[clf.support_]
    score = ((b @ coef + clf.intercept_[0] > 0) == y[te]).mean()
    if X is None:
        return score, var
    weight = np.zeros(2 * n, np.float32)
    weight[tr] = load @ coef
    return score, var, weight[:n] @ X[0] + weight[n:] @ X[1]


# --- cluster permutation ------------------------------------------------------

def _sums(s, limit, q, n):
    """Clusters of the signed sums s beyond the threshold, each sign apart: labels and summed t."""
    res = []
    for sign in (1, -1):
        mask = sign * s > limit
        at = np.flatnonzero(mask)
        lab, k = ndimage.label(mask)
        v = s.ravel()[at]
        q_at = q[at]
        t = v / np.sqrt((q_at - v * v / n) / (n - 1) * n)
        res.append((lab, np.bincount(lab.ravel()[at], t, k + 1)[1:]))
    return res


def clusters(diff, seeds, n_perm=N_PERM):
    """M8 on trials x 51 x 1000: for each seed, the sign of the significant cluster each point is in,
    or 0. When no cluster's p under the first seed lies between 0.002 and 0.03, another 1023 sign
    flips cannot move one across 0.01 (chance below 1 in 10,000), and the first result is repeated."""
    n, shape = len(diff), diff.shape[1:]
    d = diff.reshape(n, -1)
    q = np.einsum("ij,ij->j", d, d)
    # |t| > T_THRESH, written for the sum over trials, whose sum of squares a sign flip leaves alone
    limit = np.sqrt(T_THRESH**2 * n * q / (n - 1 + T_THRESH**2)).reshape(shape)
    biggest = lambda res: max([np.abs(v).max() for _, v in res if v.size] or [0])
    observed = _sums(d.sum(0).reshape(shape), limit, q, n)
    out = []
    for s in seeds:
        rng, null = np.random.default_rng(s), [biggest(observed)]
        for a in range(0, n_perm - 1, 128):
            m = min(128, n_perm - 1 - a)
            sums = (rng.integers(0, 2, (m, n)) * 2 - 1).astype(np.float32) @ d
            null += [biggest(_sums(v.reshape(shape), limit, q, n)) for v in sums]
        null, sig, close = np.array(null), np.zeros(shape, np.int8), False
        for sign, (lab, stat) in zip((1, -1), observed):
            p = np.array([(null >= abs(v)).mean() for v in stat])
            close |= ((p > 0.002) & (p < 0.03)).any()
            for c in np.where(p <= ALPHA)[0]:
                sig[lab == c + 1] = sign
        out.append(sig)
        if not close and len(out) == 1:
            return out * len(seeds)
    return out


# --- one contact --------------------------------------------------------------

_REC = None
SPLITS = [SPLIT] + [seed("fig3-accuracy-above-null", k) for k in range(1, 5)]


def _contact(job):
    i, trials, hit, late, perm_seeds, kinds = job
    sp = spectrograms(_REC, i, trials, ("baseline",) + kinds)
    n = len(trials)
    flat = np.concatenate([sp[k].reshape(n, -1) for k in ("baseline",) + kinds])
    K = flat @ flat.T
    h = np.where(hit)[0]
    res = {"name": _REC.names[i]}
    for j, kind in enumerate(kinds, 1):
        every = np.r_[np.arange(n), np.arange(n) + j * n]
        main = np.r_[h, h + j * n]
        Km = K[np.ix_(main, main)]
        if perm_seeds is None:                     # bipolar: accuracies only
            res[kind] = [svm(Km, len(h), rs)[0] for rs in SPLITS]
            continue
        X = (sp["baseline"][h].reshape(len(h), -1), sp[kind][h].reshape(len(h), -1))
        score, var, maps = [], [], []
        for rs in SPLITS:
            s, v, m = svm(Km, len(h), rs, X=X)
            score.append(s), var.append(v)
            if kind != "go":
                maps.append(m.reshape(len(ROWS), N_TIMES).astype(np.float16))
        res[kind], res[kind + "_var"], res[kind + "_maps"] = score, var[0], maps
        # accuracies on other trials: those the code uses (wrong and missing keys kept), with 50 and
        # with 46 components, and those of the Figure 1 legend (right key before the arrow had gone)
        if kind != "go":
            Ke = K[np.ix_(every, every)]
            t = np.where(hit & ~late)[0]
            t2 = np.r_[t, t + j * n]
            res[kind + "_variants"] = [svm(Ke, n)[0], svm(Ke, n, n_comp=46)[0], svm(K[np.ix_(t2, t2)], len(t))[0]]
        if kind != "null":
            diff = sp[kind][h] - sp["baseline"][h]
            res[kind + "_clusters"] = clusters(diff, [[s, _REC.sub, i] for s in perm_seeds])
    return res


def run_contacts(rec, trials, hit, late, perm_seeds, kinds=("null", "event", "go"), pick=None, procs=4):
    """Every channel of a recording, in parallel processes that share it."""
    global _REC
    _REC = rec
    jobs = [(i, trials, hit, late, perm_seeds, kinds) for i in (range(len(rec.names)) if pick is None else pick)]
    with mp.get_context("fork").Pool(procs) as pool:
        out = list(pool.imap(_contact, jobs, chunksize=1))
    _REC = None
    return out


# --- number of components -----------------------------------------------------

def _components(job):
    """Median validation accuracy for numbers of components from 1 to two below the rows in a fold, in
    steps of `step`, by unshuffled 5-fold cross-validation within the training rows (the code's search)."""
    i, trials, step = job
    sp = spectrograms(_REC, i, trials, ("baseline", "event"))
    n = len(trials)
    flat = np.concatenate([sp[k].reshape(n, -1) for k in ("baseline", "event")])
    K = flat @ flat.T
    tr, _, y = _split(n, SPLIT)
    folds = np.array_split(np.arange(len(tr)), 5)
    size = len(tr) - max(len(f) for f in folds)
    acc = []
    for f in folds:
        fit = np.setdiff1d(np.arange(len(tr)), f)
        a, b, _, _ = _pca(K, tr[fit], tr[f], len(fit) - 1)
        yf, yv = y[tr[fit]], y[tr[f]]
        ka, kb, one = np.zeros((len(fit), len(fit))), np.zeros((len(f), len(fit))), []
        for c in range(size - 2):                  # components are nested, so the kernel grows by one term
            ka += np.outer(a[:, c], a[:, c])
            kb += np.outer(b[:, c], a[:, c])
            if c % step == 0:
                one.append(SVC(kernel="precomputed").fit(ka, yf).score(kb, yv))
        acc.append(one)
    return _REC.names[i], np.arange(1, size - 1, step), np.median(acc, axis=0), svm(K, n)[1]


def run_components(rec, trials, picks, steps, procs=4):
    """`_components` for the channels in `picks`, each with its own step."""
    global _REC
    _REC = rec
    with mp.get_context("fork").Pool(procs) as pool:
        out = list(pool.imap(_components, [(i, trials, k) for i, k in zip(picks, steps)], chunksize=1))
    _REC = None
    return out


def component_draws():
    """Five contacts per patient, drawn with replacement as the code does, under the claim's five seeds
    and under the code's own seed (33): {draw: {subject: channel rows}}."""
    size = {s: int((~c.bad & c.located).sum()) for s, c in ((s, channels(s)) for s in SUBJECTS)}
    out = {}
    for name, sd in [(k, seed("pca-optimal-components", k)) for k in range(5)] + [("code", 33)]:
        rng = np.random.default_rng(sd)
        out[name] = {s: rng.choice(np.arange(size[s]), 5).tolist() for s in SUBJECTS}
    return out


# --- CSP ----------------------------------------------------------------------

_CSP = None


def csp_band(b):
    """Pass band of CSP frequency b (2_decoding.py: halfway to the neighbours)."""
    f = CSP_FREQS
    lo = f[0] - (f[1] - f[0]) / 2 if b == 0 else (f[b] + f[b - 1]) / 2
    hi = f[-1] + (f[-1] - f[-2]) / 2 if b == len(f) - 1 else (f[b] + f[b + 1]) / 2
    return lo, hi


def csp_window(b, w, sf, first):
    """Samples of window w in an epoch whose first sample is `first`, as Epochs.crop takes them."""
    lo, hi = csp_band(b)
    size = 7.0 / ((lo + hi) / 2)
    t0 = first / sf + 0.5 + CSP_WINDOWS[w] - size / 2
    return int(round(t0 * sf)) - first, int(round((t0 + size) * sf)) - first + 1


def _auc(y, s):
    r = stats.rankdata(s)
    n1 = y.sum()
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * (len(y) - n1))


def csp_scores(C, y, folds):
    """AUC and accuracy per fold from one second-moment matrix per epoch."""
    auc, acc = [], []
    for tr, te in folds:
        c0, c1 = C[tr[y[tr] == 0]].mean(0, dtype=float), C[tr[y[tr] == 1]].mean(0, dtype=float)
        _, basis = linalg.eigh((c0 + c1) / 2, subset_by_index=[1, len(c0) - 1])   # drop the reference direction
        r0, r1 = basis.T @ c0 @ basis, basis.T @ c1 @ basis
        val, vec = linalg.eigh(r0, r0 + r1)
        order = np.argsort(np.abs(val - 0.5))[::-1][:4]
        W = (basis @ vec[:, order]).astype(np.float32)
        power = np.log(np.einsum("eik,ik->ek", C @ W, W))
        lda = LinearDiscriminantAnalysis().fit(power[tr], y[tr])
        d = lda.decision_function(power[te])
        auc.append(_auc(y[te], d)), acc.append(((d > 0) == y[te]).mean())
    return auc, acc


def _csp_moments(b):
    rec, n_ep, pad, n, spec = _CSP
    lo, hi = csp_band(b)
    h = mne.filter.create_filter(None, rec.sf, lo, hi, fir_design="firwin")
    kernel = np.zeros(n)
    half = len(h) // 2
    kernel[:half + 1], kernel[-half:] = h[half:], h[:half]
    gain = sfft.rfft(kernel).real.astype(np.float32)
    t = np.linspace(-1, 1, n_ep, dtype=np.float32)
    t /= np.sqrt((t**2).sum())
    wins = [csp_window(b, w, rec.sf, 0) for w in range(10)]
    C = np.empty((10, len(spec), rec.x.shape[0], rec.x.shape[0]), np.float32)
    for e in range(len(spec)):
        x = sfft.irfft(spec[e] * gain, n, axis=1)[:, pad:pad + n_ep]
        x -= x.mean(1)[:, None]
        x -= (x @ t)[:, None] * t
        for w, (a, z) in enumerate(wins):
            C[w, e] = x[:, a:z] @ x[:, a:z].T / (z - a)
    return C


def _csp(job):
    b, seeds = job
    C = _csp_moments(b)
    n = C.shape[1] // 2
    y = np.repeat([0, 1], n)
    out = np.empty((10, len(seeds), 2, 5))
    for w in range(10):
        for k, s in enumerate(seeds):
            folds = list(StratifiedKFold(5, shuffle=True, random_state=(s + b * 10 + w) % 2**32).split(y, y))
            out[w, k] = csp_scores(C[w], y, folds)
    return out


def csp_setup(rec, trials):
    """Spectra of the padded epochs, -3 to 0 s around Fixation and -1.5 to 1.5 s around Response."""
    global _CSP
    first = {"Fixation": int(round(-3.0 * rec.sf)), "Response": int(round(-1.5 * rec.sf))}
    n_ep, pad = int(round(3.0 * rec.sf)) + 1, 900
    n = sfft.next_fast_len(n_ep + 2 * pad, real=True)
    starts = np.concatenate([rec.ev[e].to_numpy()[trials] - rec.start + first[e] for e in first])
    spec = np.empty((len(starts), rec.x.shape[0], n // 2 + 1), np.complex64)
    for s, a in zip(spec, starts):
        lo = a - pad
        seg = np.zeros((rec.x.shape[0], n_ep + 2 * pad), np.float32)
        hi = min(lo + seg.shape[1], rec.x.shape[1])
        seg[:, max(-lo, 0):hi - lo] = rec.x[:, max(lo, 0):hi]
        s[:] = sfft.rfft(seg, n, axis=1)
    _CSP = (rec, n_ep, pad, n, spec)


def run_csp(rec, trials, seeds, bands=range(50), procs=4):
    """M13: bands x windows x seeds x (AUC, accuracy) x folds."""
    global _CSP
    csp_setup(rec, trials)
    with mp.get_context("fork").Pool(procs) as pool:
        out = np.array(pool.map(_csp, [(b, seeds) for b in bands], chunksize=1))
    _CSP = None
    return out


# --- one subject --------------------------------------------------------------

def used_trials(rec):
    """M2: rows of the trials within 5 mV, and which of them have the right key and a late press."""
    keep = rec.keep()
    trials = np.where(keep)[0]
    return keep, trials, rec.ev.hit.to_numpy()[trials], rec.ev.late.to_numpy()[trials]


def clock_check(rec):
    """Strength of the average response from 3 s before to 3 s after the keypress (F over trials, mean
    over contacts, 10 ms bins), with the stored response times and with the response times exchanged
    between trials, and the two channels that are most alike."""
    n = rec.x.shape[1] // 10
    x = rec.x[:, :n * 10].reshape(len(rec.x), n, 10).mean(2)
    x = signal.sosfiltfilt(signal.butter(2, 0.5, "high", fs=rec.sf / 10, output="sos"), x, axis=1)
    ok = (rec.ev.hit & rec.ev.stored_keep).to_numpy()
    go, r = (rec.ev[k].to_numpy()[ok] - rec.start for k in ("Go Cue", "Response"))
    rng, out = np.random.default_rng(seed("sanity-clock")), {}
    for k, at in (("stored", r), ("exchanged", go + rng.permutation(r - go))):
        e = np.stack([x[:, a // 10 - 300:a // 10 + 300] for a in at if 300 <= a // 10 <= n - 300])
        out[k] = (len(e) * e.mean(0)**2 / e.var(0, ddof=1)).mean(0)
    c = np.corrcoef(x)
    np.fill_diagonal(c, 0)
    i, j = np.unravel_index(c.argmax(), c.shape)
    out["alike"] = (rec.names[i], rec.names[j], c.max())
    return out


def run_subject(sub: int, procs: int = 4) -> dict:
    """SVM, cluster test and CSP of one recording, which is then let go."""
    t0 = time.time()
    rec = Recording(sub)
    keep, trials, hit, late = used_trials(rec)
    out = {"sub": sub, "sf": rec.sf, "keep": keep, "events": rec.ev, "ch": rec.ch,
           "sd_uV": rec.x[:, ::97].std(1), "units": sorted(set(rec.units)), "samples": rec.x.shape[1],
           "clock": clock_check(rec)}
    res = run_contacts(rec, trials, hit, late, [seed("fig8-svm-clusters-agree", k) for k in range(5)], procs=procs)
    out["names"] = [r["name"] for r in res]
    for kind in ("null", "event", "go"):
        out[kind] = np.array([r[kind] for r in res])                      # contacts x splits
        out[kind + "_var"] = np.array([r[kind + "_var"] for r in res])
    for kind in ("null", "event"):
        out[kind + "_variants"] = np.array([r[kind + "_variants"] for r in res])
        out[kind + "_maps"] = np.array([r[kind + "_maps"] for r in res])  # contacts x splits x 51 x 1000
    for kind in ("event", "go"):
        out[kind + "_clusters"] = np.array([r[kind + "_clusters"] for r in res])
    t1 = time.time()
    out["csp"] = run_csp(rec, trials[hit], [seed("fig6-csp-beta-five-patients", k) for k in range(5)], procs=procs)
    out["seconds"] = (round(t1 - t0), round(time.time() - t1))
    return out


def run_reference(sub: int, reference: str, procs: int = 4) -> dict:
    """Movement and null accuracies (contacts x splits) under one reference. Trials are those of the
    average reference in both, as the stored rejection masks are."""
    rec = Recording(sub)
    _, trials, hit, late = used_trials(rec)
    if reference == "bipolar":
        rec._bipolar()                  # the average cancels in a difference of two contacts
    res = run_contacts(rec, trials, hit, late, None, ("null", "event"), procs=procs)
    return {"names": rec.names, "pairs": getattr(rec, "pairs", None),
            "null": np.array([r["null"] for r in res]), "event": np.array([r["event"] for r in res])}


# --- anatomy ------------------------------------------------------------------

NOT_GRAY = ("unknown", "-vent", "choroid-plexus", "vessel", "white-matter", "wm-", "cc_",
            "cerebellum", "brain-stem")                     # 4_plotting.py ignore_keywords


def is_gray(label: str) -> bool:
    return not any(k in label.lower() for k in NOT_GRAY)


def labels(sub: int, ch: pd.DataFrame, dist: float = 2.0) -> pd.DataFrame:
    """M12 for the contacts of `ch`: the closest gray matter label with a voxel centre within 2 mm of
    the contact, else the closest other label, else ''. `all` has every label within 2 mm.
    `code_all` has those the code's function finds, whose 2 mm are measured from the contact's voxel."""
    img = MGHImage.from_bytes(gzip.decompress(read(
        f"derivatives/freesurfer-7.3.2/sub-{sub}/mri/aparc+aseg.mgz")))
    vol = np.asarray(img.dataobj)
    lut = {v: k for k, v in read_freesurfer_lut()[0].items()}
    inv = np.linalg.inv(img.affine)
    grid = np.stack(np.meshgrid(*[np.arange(-3, 4)] * 3, indexing="ij"), -1).reshape(-1, 3)
    rows = []
    for p in ch[["x", "y", "z"]].to_numpy() * 1000:
        v = (inv @ np.r_[p, 1])[:3]
        c = np.rint(v).astype(int)
        vox = c + grid
        vox = vox[((vox >= 0) & (vox < vol.shape)).all(1)]
        names = np.array([lut[int(k)] for k in vol[tuple(vox.T)]])

        def near(d):
            order = np.argsort(d, kind="stable")
            order = order[d[order] <= dist]
            return [n for n in dict.fromkeys(names[order]) if "unknown" not in n.lower()]
        mm = near(np.linalg.norm(vox - v, axis=1))           # voxels are 1 mm
        gray = [n for n in mm if is_gray(n)]
        rows.append({"label": (gray or mm or [""])[0], "all": gray or mm,
                     "code_all": near(np.linalg.norm(vox - c, axis=1))})
    return pd.DataFrame(rows, index=ch.index)


def area(label: str) -> str:
    """A label with the hemispheres combined (4_plotting.py format_label_dk, combine_hemi)."""
    for k in ("ctx-lh-", "ctx-rh-", "Left-", "Right-"):
        label = label.replace(k, "")
    return label


FRONTAL = ["superiorfrontal", "rostralmiddlefrontal", "caudalmiddlefrontal", "parsopercularis",
           "parstriangularis", "parsorbitalis", "lateralorbitofrontal", "medialorbitofrontal", "frontalpole"]
TEMPORAL = ["superiortemporal", "middletemporal", "inferiortemporal", "transversetemporal", "bankssts",
            "fusiform", "entorhinal", "parahippocampal", "temporalpole"]
SUBCORTICAL = ["Thalamus", "Thalamus-Proper", "Caudate", "Putamen", "Pallidum", "Hippocampus", "Amygdala",
               "Accumbens-area", "VentralDC"]
LOBES = {"a": {"sensorimotor": ["precentral", "postcentral"], "frontal": FRONTAL, "temporal": TEMPORAL},
         "b": {"sensorimotor": ["precentral", "postcentral", "paracentral"],
               "frontal": [a for a in FRONTAL if a != "caudalmiddlefrontal"],
               "temporal": TEMPORAL + ["Hippocampus", "Amygdala"]}}
for _l in LOBES.values():
    _l["parietal"] = ["superiorparietal", "inferiorparietal", "supramarginal", "precuneus"]
    _l["subcortical"] = SUBCORTICAL


# --- feature maps -------------------------------------------------------------

def box(b, event="event"):
    """Slices of a box: nearest computed frequency and sample (M10)."""
    f0, f1, t0, t1 = b
    near = lambda v, x: int(np.argmin(np.abs(v - x)))
    return (slice(near(ROWS, f0), near(ROWS, f1) + 1),
            slice(near(TIMES[event], t0), near(TIMES[event], t1) + 1))


def feature_maps(signs, score):
    """M9 from contacts x 51 x 1000 signs (-1, 0, 1) of significant points: the proportion of
    contacts over the map's maximum, the share positive and the mean accuracy (NaN where none)."""
    count = (signs != 0).sum(0).astype(float)
    pos = (signs > 0).sum(0)
    acc = np.tensordot(score, (signs != 0), axes=(0, 0))
    with np.errstate(invalid="ignore"):
        return count / count.max(), pos / count, acc / count, count


def features(clust, boxes=BOXES):
    """M11: contacts x boxes, the signed share of each box in significant clusters."""
    return pd.DataFrame({k: clust[(slice(None),) + box(b)].mean((1, 2), dtype=float) for k, b in boxes.items()})


# --- the authors' stored results ----------------------------------------------

class _Ranged(io.RawIOBase):
    """A remote file as a seekable stream."""

    def __init__(self, name, block=2**24):
        self.name_, self.n, self.block, self.p, self.buf = name, files()[name]["size"], block, 0, (0, b"")

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.p

    def seek(self, o, w=0):
        self.p = (0, self.p, self.n)[w] + o
        return self.p

    def readinto(self, b):
        a, c = self.buf
        if not a <= self.p < a + len(c):
            if self.p >= self.n:
                return 0
            c = read_range(self.name_, self.p, min(self.n, self.p + self.block))
            a = self.p
            self.buf = (a, c)
        k = c[self.p - a:self.p - a + len(b)]
        b[:len(k)] = k
        self.p += len(k)
        return len(k)


class _NumpyOnly(pickle.Unpickler):
    """The stored files are pickles; allow nothing but numpy arrays in them."""

    def find_class(self, module, name):
        if module.split(".")[0] == "numpy" and name in ("_reconstruct", "ndarray", "dtype", "scalar", "_frombuffer"):
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"{module}.{name} is not allowed")


def stored(name: str, member: str):
    """One array of an .npz under derivatives/analysis_data, read from the archive."""
    path = f"derivatives/analysis_data/{name}.npz"
    block = 2**25 if files()[path]["size"] > 2**26 and member in ("images", "clusters") else 2**20
    with zipfile.ZipFile(io.BufferedReader(_Ranged(path, block), 2**20)) as z, z.open(member + ".npy") as f:
        version = np.lib.format.read_magic(f)
        read_header = np.lib.format.read_array_header_1_0 if version == (1, 0) else np.lib.format.read_array_header_2_0
        shape, _, dtype = read_header(f)
        if dtype.hasobject:
            out = _NumpyOnly(f).load()
            return out.item() if isinstance(out, np.ndarray) and out.ndim == 0 else out
        return np.frombuffer(f.read(), dtype).reshape(shape)
