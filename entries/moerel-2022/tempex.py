"""Loading, preprocessing, decoding and statistics for OpenNeuro ds004043 (Moerel et al. 2022).

Where each parameter comes from ("claims header" is the opening comment of claims/moerel-2022.yaml; OSF is the paper's
code, 10.17605/OSF.IO/5B8K6, folder code/):

- Filters, reference, 250 Hz, epochs from -100 to 800 ms: Methods, "EEG acquisition and pre-processing". The filter
  orders are the defaults of EEGLAB's pop_eegfiltnew, which step1_preprocessing.m calls: transition band of 0.1 Hz
  (order 33000, -6 dB at 0.05 Hz) for the high pass and 25 Hz (order 132, -6 dB at 112.5 Hz) for the low pass.
- The anti-aliasing filter of the downsampling is the default of EEGLAB's pop_resample, which step1 calls: a Kaiser
  window (beta 5), cutoff 0.9 and transition 0.2 of the new Nyquist frequency, order 130. The Methods do not state it.
  It is checked against the authors' preprocessed files in the notebook.
- Epoch alignment: pop_epoch takes the sample at or before the (fractional) marker latency, and leaves out the end of
  the interval, so an epoch holds 225 samples from -100 to 796 ms. The notebook checks this against the authors' epochs.
- Classifier: cosmo_classify_lda with its default regularisation of 0.01 (claims header), one sequence left out.
- Bayes factors: ttestBF of the R package BayesFactor with the priors of step4_stats.m (claims header).

The authors' decoding outputs (OSF, folder results/) are read by `authors_accuracy` to check the decoder. No outcome uses
them.
"""
import hashlib
import io
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache

import fsspec
import h5py
import numpy as np
import pandas as pd
from scipy import integrate, optimize, signal, stats

DATASET, TAG = "ds004043", "1.1.0"
SUBJECTS = range(1, 21)
FS_RAW, FS = 1000, 250
PRE, POST = 25, 200                       # samples at 250 Hz before and from the stimulus onset
TIMES = np.arange(-PRE, POST) * 1000 // FS  # -100 to 796 ms

# Files of the paper's OSF project, 10.17605/OSF.IO/5B8K6: (identifier, start of the SHA-256). OSF has no commits, so the
# checksum pins the content.
OSF_CODE = {"step1_preprocessing.m": ("gxmca", "8c8cfbdfdc"), "step2_run_decoding.m": ("mdhf9", "8a02849ca7"),
            "step4_stats.m": ("v9ekr", "a470152f24")}
OSF_RESULTS = {1: ("ec7xa", "a5b9aae9fd"), 2: ("jyaqn", "a2df428884"), 3: ("zyxep", "12b9f0a055"), 4: ("hw7xd", "1adc2ecadc"),
               5: ("3cwb8", "26072c28a8"), 6: ("m94nj", "5ce12a9117"), 7: ("svbk8", "9faf6e00cb"), 8: ("2fzas", "3e92c49271"),
               9: ("2f4ng", "2486a1040c"), 10: ("9bgmz", "8c1b3bb18f"), 11: ("t57kr", "a6cc76be8b"), 12: ("esa3m", "98c2053ea1"),
               13: ("rnd2v", "0c5aeac22d"), 14: ("37scv", "63d739db81"), 15: ("wuaxr", "ab86da4739"), 16: ("8xy6e", "bfc9f595c0"),
               17: ("7xb4m", "c53dfffe59"), 18: ("p24jm", "9f04307216"), 19: ("mkuys", "51546897c2"), 20: ("jb9xf", "62a6bacdf1")}


# ---------------------------------------------------------------- reading the pinned snapshot
@lru_cache(maxsize=None)
def files(tag=TAG):
    """{path: {size, id, url}} for every file of a snapshot, from OpenNeuro's GraphQL API."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    req = urllib.request.Request("https://openneuro.org/crn/graphql", data=json.dumps({"query": query}).encode(),
                                 headers={"content-type": "application/json"})
    listing = json.loads(_open(req))["data"]["snapshot"]["files"]
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0]) for f in listing if not f["directory"]}


def snapshots():
    """{version: time it was made} for every snapshot of the dataset, from OpenNeuro's GraphQL API."""
    query = '{ dataset(id: "%s") { snapshots { tag created } } }' % DATASET
    req = urllib.request.Request("https://openneuro.org/crn/graphql", data=json.dumps({"query": query}).encode(),
                                 headers={"content-type": "application/json"})
    return {s["tag"]: s["created"] for s in json.loads(_open(req))["data"]["dataset"]["snapshots"]}


def _open(req, tries=5):
    for k in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise


def read(path, tag=TAG):
    """A whole (small) file, as bytes."""
    return _open(files(tag)[path]["url"])


def read_big(path, start=0, stop=None, block=2 ** 24, workers=12):
    """Bytes start:stop of a large file, read into memory by parallel range requests."""
    f = files()[path]
    stop = f["size"] if stop is None else stop
    out = bytearray(stop - start)

    def part(a):
        b = min(a + block, stop)
        got = _open(urllib.request.Request(f["url"], headers={"Range": f"bytes={a}-{b - 1}"}))
        assert len(got) == b - a
        out[a - start:b - start] = got

    with ThreadPoolExecutor(workers) as pool:
        list(pool.map(part, range(start, stop, block)))
    return out


def eeg_path(sub, suffix):
    return f"sub-{sub:02}/eeg/sub-{sub:02}_task-tempex_{suffix}"


def load_events():
    """The events.tsv of all participants in one table, with the participant in `sub`."""
    def one(sub):
        return pd.read_csv(io.BytesIO(read(eeg_path(sub, "events.tsv"))), sep="\t").assign(sub=sub)
    with ThreadPoolExecutor(8) as pool:
        return pd.concat(list(pool.map(one, SUBJECTS)), ignore_index=True)


def load_sourcedata():
    """The sourcedata CSV tables of all participants, the stimulus program's own log, in one table."""
    def one(sub):
        return pd.read_csv(io.BytesIO(read(f"sourcedata/sub-{sub:02}_task-tempex_events.csv"))).assign(sub=sub)
    with ThreadPoolExecutor(8) as pool:
        return pd.concat(list(pool.map(one, SUBJECTS)), ignore_index=True)


def read_osf(name, sha256):
    """A file of the paper's OSF project, checked against the start of its SHA-256."""
    got = _open(f"https://osf.io/download/{name}/")
    assert hashlib.sha256(got).hexdigest().startswith(sha256), f"OSF file {name} has changed"
    return got


def authors_accuracy(sub):
    """The authors' stored decoding accuracy of one participant (6 x 225, order of CONDITIONS)."""
    out = {}
    with h5py.File(io.BytesIO(read_osf(*OSF_RESULTS[sub]))) as f:
        for name in ("dec_att", "dec_att_pred"):
            for ref in f[name][()].ravel():
                r = f[ref]
                assert r["sa/subjectnr"][0, 0] == sub
                key = ({1: "cued", 2: "uncued"}[int(r["sa/att_cond"][0, 0])],
                       {1: "constant", 2: "varied", 3: "all"}[int(r["sa/pred_cond"][0, 0])])
                out[key] = r["samples"][()].ravel()
    return np.array([out[c] for c in CONDITIONS])


def stored_epochs(sub, n_times=3):
    """The first time points of the authors' stored epochs: events x 64 channels x n_times."""
    url = files()[f"derivatives/cosmomvpa/sub-{sub:02}_task-tempex_cosmomvpa.mat"]["url"]
    with fsspec.open(url, block_size=2 ** 20) as f, h5py.File(f) as mat:
        x = mat["ds/samples"][:64 * n_times]           # channels vary fastest, then time; events in columns
    return x.reshape(n_times, 64, -1).transpose(2, 1, 0)


def header(sub):
    """Channel names, units and sampling interval of a BrainVision header."""
    text = read(eeg_path(sub, "eeg.vhdr")).decode("utf-8", "replace")
    section = {name: dict(line.split("=", 1) for line in body.splitlines() if "=" in line and line[0] != ";")
               for name, body in (part.split("]", 1) for part in text.split("\n[")[1:] if "]" in part)}
    info = {**section["Common Infos"], **section["Binary Infos"]}
    ch = [section["Channel Infos"][f"Ch{i}"].split(",") for i in range(1, int(info["NumberOfChannels"]) + 1)]
    return dict(names=[c[0] for c in ch], resolution=[float(c[2]) for c in ch], unit=[c[3].strip() for c in ch],
                interval_us=float(info["SamplingInterval"]), format=info["BinaryFormat"],
                orientation=info["DataOrientation"])


def markers(sub):
    """The marker file as a table: type, description, position (1-based sample at 1000 Hz)."""
    rows = [line.split("=", 1)[1].split(",") for line in read(eeg_path(sub, "eeg.vmrk")).decode("utf-8").splitlines()
            if line.startswith("Mk")]
    return pd.DataFrame([(r[0], r[1], int(r[2])) for r in rows], columns=["type", "description", "position"])


# ---------------------------------------------------------------- preprocessing
def _firws(order, cutoff, window):
    """Windowed-sinc low pass, cutoff in units of the Nyquist frequency, unit gain at 0 Hz (firfilt's firws)."""
    n = np.arange(order + 1) - order / 2
    b = np.sinc(cutoff * n) * window
    return b / b.sum()


def _kernel():
    """High pass, low pass and anti-aliasing filters of step1_preprocessing.m, convolved into one linear-phase FIR."""
    high = -_firws(33000, 0.05 / (FS_RAW / 2), np.hamming(33001))
    high[16500] += 1
    low = _firws(132, 112.5 / (FS_RAW / 2), np.hamming(133))
    alias = _firws(130, 0.9 / 4, np.kaiser(131, 5))
    return np.convolve(high, np.convolve(low, alias))


def preprocess(raw, workers=4):
    """raw: samples x 63 channels at 1000 Hz (reference Cz). Returns 64 channels (Cz last) x samples at 250 Hz."""
    n, n_ch = raw.shape
    mean = np.empty(n, np.float32)
    for a in range(0, n, 2 ** 18):                    # average reference with Cz (all zero) as the 64th channel
        mean[a:a + 2 ** 18] = raw[a:a + 2 ** 18].sum(1, dtype=np.float64) / (n_ch + 1)
    kernel = _kernel()
    half = len(kernel) // 2

    def one(c):
        x = -mean if c == n_ch else raw[:, c] - mean
        x = np.pad(x.astype(np.float64), half, mode="edge")
        return signal.oaconvolve(x, kernel, mode="valid")[::FS_RAW // FS].astype(np.float32)

    with ThreadPoolExecutor(workers) as pool:
        return np.stack(list(pool.map(one, range(n_ch + 1))))


def load_raw(sub):
    """The raw recording in microvolts (stored value times the header's resolution), samples x channels, float32."""
    h = header(sub)
    raw = np.frombuffer(read_big(eeg_path(sub, "eeg.eeg")), "<f4").reshape(-1, len(h["names"]))
    raw *= np.array(h["resolution"], np.float32)
    return raw


def load_derivative(sub):
    """The authors' preprocessed continuous data (EEGLAB .fdt), 64 channels x samples at 250 Hz."""
    path = f"derivatives/eeglab/sub-{sub:02}_task-tempex_continuous.fdt"
    return np.frombuffer(read_big(path), "<f4").reshape(-1, 64).T


def epochs(cont, onset):
    """trials x channels x 225 samples. `onset` is the 1-based latency at 250 Hz of events.tsv."""
    at = np.floor(onset).astype(int) - 1
    return np.stack([cont[:, k - PRE:k + POST] for k in at])


# ---------------------------------------------------------------- decoding
def lda_loso(x, y, seq, reg=0.01, step=25):
    """Leave-one-sequence-out accuracy of a two-class regularised LDA at each time point.

    x: trials x channels x times; y: labels; seq: sequence of each trial. As cosmo_classify_lda: the within-class
    covariance is divided by the number of training trials, and reg times its mean variance is added to the diagonal.
    Training statistics are the totals less those of the left-out sequence. Returns correct (trials x times).
    """
    classes = np.unique(y)
    assert len(classes) == 2
    seqs = np.unique(seq)
    n_ch = x.shape[1]
    of = np.searchsorted(seqs, seq)
    count = np.array([[np.sum((of == f) & (y == c)) for f in range(len(seqs))] for c in classes])  # class x fold
    n_train = count.sum(1, keepdims=True) - count
    assert (n_train[0] == n_train[1]).all(), "CoSMoMVPA needs balanced classes"
    correct = np.empty((len(y), x.shape[2]), bool)
    for a in range(0, x.shape[2], step):
        z = np.ascontiguousarray(x[:, :, a:a + step].transpose(2, 0, 1), dtype=np.float64)     # time x trial x ch
        z -= z.mean(1, keepdims=True)                                                # for precision only
        t = len(z)
        m2 = np.stack([z[:, of == f].transpose(0, 2, 1) @ z[:, of == f] for f in range(len(seqs))], 1)
        s = np.stack([np.stack([z[:, (of == f) & (y == c)].sum(1) for f in range(len(seqs))], 1) for c in classes])
        m = (s.sum(2, keepdims=True) - s) / n_train[:, None, :, None]                # class x time x fold x ch
        cov = m2.sum(1, keepdims=True) - m2
        for k in range(2):
            cov -= n_train[k][None, :, None, None] * m[k][..., :, None] * m[k][..., None, :]
        cov /= n_train.sum(0)[None, :, None, None]
        cov += reg * (np.trace(cov, axis1=2, axis2=3) / n_ch)[..., None, None] * np.eye(n_ch)
        w = np.linalg.solve(cov, (m[1] - m[0])[..., None])[..., 0]                   # time x fold x ch
        b = 0.5 * np.sum(w * (m[1] + m[0]), -1)
        score = np.einsum("tnc,tnc->tn", z, w[:, of]) - b[:, of]
        correct[:, a:a + step] = ((score > 0) == (y == classes[1])[None]).T
    return correct


CONDITIONS = [(att, isi) for isi in ("all", "constant", "varied") for att in ("cued", "uncued")]


def decode(x, ev):
    """Accuracy (6 conditions x times) in the order of CONDITIONS, the mean over the two orientation pairs."""
    out = []
    for att, isi in CONDITIONS:
        col = dict(cued="att_ori", uncued="unatt_ori")[att]
        pairs = []
        for pair in (1, 2):
            use = (ev.ori_pair_num == pair).to_numpy(copy=True)
            if isi != "all":
                use &= (ev.timing_predictability == dict(constant=1, varied=2)[isi]).values
            pairs.append(lda_loso(x[use], ev[col].values[use], ev.stream_number.values[use]).mean(0))
        out.append(np.mean(pairs, 0))
    return np.array(out)


# ---------------------------------------------------------------- Bayes factors
def _bf(t, n, intervals, r=np.sqrt(2) / 2):
    """One-sample JZS Bayes factor for a Cauchy(0, r) prior cut to `intervals`, against d = 0."""
    df = n - 1
    null = stats.t.pdf(t, df)
    centre = t / np.sqrt(n)
    num = mass = 0.0
    for lo, hi in intervals:
        # the likelihood is negligible more than 12 standard errors away from the observed effect
        cuts = [lo] + sorted(c for c in (centre - 1.5, centre, centre + 1.5, -5, -1, 0, 1, 5) if lo < c < hi) + [hi]
        f = lambda d: np.nan_to_num(stats.nct.pdf(t, df, d * np.sqrt(n))) * stats.cauchy.pdf(d, 0, r)
        for a, b in zip(cuts[:-1], cuts[1:]):
            num += integrate.quad(f, max(a, -30), min(b, 30), limit=200)[0] if a < 30 and b > -30 else 0
        mass += stats.cauchy.cdf(hi, 0, r) - stats.cauchy.cdf(lo, 0, r)
    return num / mass / null


def bayes_factor(x, kind="directional"):
    """BF10 per column of x (participants x times). `directional`: d > 0.5. `two-sided`: d < -0.5 or d > 0.5."""
    intervals = dict(directional=[(0.5, np.inf)], **{"two-sided": [(-np.inf, -0.5), (0.5, np.inf)]},
                     full=[(-np.inf, np.inf)], negative=[(-np.inf, 0)])[kind]
    x = np.asarray(x, float)
    t = x.mean(0) / (x.std(0, ddof=1) / np.sqrt(len(x)))
    return np.array([_bf(v, len(x), intervals) for v in np.atleast_1d(t)])


def onset(bf, start=0):
    """Second consecutive time point with BF > 10 (ms), searching from `start` ms; None when there is none."""
    use = TIMES >= start
    hit, times = np.asarray(bf)[use] > 10, TIMES[use]
    both = np.flatnonzero(hit[1:] & hit[:-1])
    return int(times[both[0] + 1]) if len(both) else None


def runs(mask):
    """(start ms, end ms) of each run of two or more consecutive true time points."""
    edge = np.flatnonzero(np.diff(np.r_[0, np.asarray(mask).astype(int), 0]))
    return [(int(TIMES[a]), int(TIMES[b - 1])) for a, b in zip(edge[::2], edge[1::2]) if b - a > 1]


def critical_t(threshold=10, n=20):
    """The t value above which the directional Bayes factor of n participants exceeds the threshold (it rises with t)."""
    return optimize.brentq(lambda t: np.log(_bf(t, n, [(0.5, np.inf)]) / threshold), 1, 15)


# ---------------------------------------------------------------- one participant, and the button presses
def participant(sub, ev):
    """Everything the notebook needs of one participant: accuracies from the raw recording and from the authors'
    preprocessed file (each 6 x 225, order of CONDITIONS), and checks of the recording."""
    ev = ev[ev["sub"] == sub]
    use = ev[ev.is_target == 0].reset_index(drop=True)
    m = markers(sub)
    at = m.position[m.description == "E  1"].values
    raw = load_raw(sub)
    seconds = len(raw) / FS_RAW
    cont = preprocess(raw, workers=1)
    del raw
    x = epochs(cont, use.onset.values)
    out = dict(sub=sub, minutes=seconds / 60, markers=len(at), events=len(ev),
               onset_mismatch=np.abs((at - 1) / 4 + 1 - ev.onset.values).max(),
               clock_ms=_clock_residual(at, ev.time_stimon.values),
               clock_ms_off_by_one=_clock_residual(at[1:], ev.time_stimon.values[:-1]), acc=decode(x, use))
    theirs = load_derivative(sub)
    fit = np.array([(np.corrcoef(a, b)[0, 1], np.polyfit(b, a, 1)[0], np.std(a - b) / np.std(b), np.abs(a - b).max())
                    for a, b in zip(cont, theirs)])     # per channel: ours against theirs
    out["min_r"] = fit[:, 0].min()
    out["slope_min"], out["slope_max"] = fit[:, 1].min(), fit[:, 1].max()
    out["max_sd_ratio"], out["max_diff_uv"] = fit[:, 2].max(), fit[:, 3].max()
    task = slice(int(ev.onset.min()) - PRE, int(ev.onset.max()) + POST)
    out["max_diff_task_uv"] = np.abs(cont[:, task] - theirs[:, task]).max()
    out["stored_epoch_diff_uv"] = np.abs(epochs(theirs, ev.onset.values)[:, :, :3] - stored_epochs(sub)).max()
    ptp = np.ptp(x, axis=2)
    del cont, x
    out["acc_theirs"] = decode(epochs(theirs, use.onset.values), use)
    out["median_ptp_uv"] = np.median(ptp)
    out["trials_over_1mv"] = int((ptp.max(1) > 1000).sum())
    out["worst_channel"] = (header(sub)["names"] + ["Cz"])[int(ptp.max(0).argmax())]
    return out


def _clock_residual(position, seconds):
    """Largest deviation (ms) between the EEG markers and the stimulus computer's times after a straight-line fit."""
    fit = np.polyfit(position / FS_RAW, seconds, 1)
    return 1000 * np.abs(np.polyval(fit, position / FS_RAW) - seconds).max()


def presses(ev):
    """One row per button press: the last target or foil before it (`kind` 1 or 2, `event` its row) and the time from
    that event's onset to the onset of the stimulus on which the press was logged (`since`, s)."""
    rows = []
    for (sub, seq), g in ev.groupby(["sub", "stream_number"]):
        on, kind = g.time_stimon.values, g.is_target.values
        special = np.flatnonzero((kind == 1) | (kind == 2))
        for i in np.flatnonzero(g.response.values == 1):
            before = special[special <= i]
            j = before[-1] if len(before) else None
            rows.append(dict(sub=sub, isi=g.timing_predictability.values[0], correct=g.correct.values[i],
                             rt=g.rt.values[i], kind=0 if j is None else kind[j],
                             event=-1 if j is None else g.index[j], since=np.inf if j is None else on[i] - on[j]))
    return pd.DataFrame(rows)


def rates(ev, press, counted):
    """Percent of targets and of foils with a counted press, and the presses not counted, per participant and ISI."""
    size = ev.groupby(["sub", "timing_predictability"]).is_target.value_counts().unstack()
    out = {}
    for name, kind in (("hit", 1), ("foil", 2)):
        p = press[counted & (press.kind == kind)].drop_duplicates("event").groupby(["sub", "isi"]).size()
        out[name] = 100 * p.reindex(size.index, fill_value=0) / size[kind]
    out["other presses"] = press[~counted].groupby(["sub", "isi"]).size().reindex(size.index, fill_value=0)
    out["analysed non-targets"], out["all non-targets"] = size[0], size[0] + size[3]
    return pd.DataFrame(out)
