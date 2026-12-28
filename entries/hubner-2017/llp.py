"""Loading and measures for the visual speller EEG of Zenodo 5831826 (Huebner et al. 2017).

Huebner, Verhoeven, Schmid, Mueller, Tangermann & Kindermans (2017), PLoS ONE 12(4) e0175856.

Each subjectNN.zip holds BrainVision recordings, one per group of 7 characters (3 blocks, one per
spelling of the sentence, of 9 runs). A file is fetched with one request into memory (Zenodo limits
the number of requests), its MD5 is checked, and the zip is read in place. Nothing is written to disk.

Where the parameters come from ("claims header" is the opening comment of claims/hubner-2017.yaml):

- Filter: third order Chebyshev Type II band-pass, 0.5 to 8 Hz [Methods, Preprocessing]. Attenuation
  and direction are open; FILTERS i, ii and iii are the claims header's readings, in which 0.5 and
  8 Hz are the stop-band edges, as the toolbox's cheby2 call takes them. Readings iv (forward) and v
  (forward and backward) take "between 0.5 and 8 Hz" as the pass band (-3 dB points of one pass, 20 dB),
  so v is -6 dB there. OFFLINE (v) and ONLINE (iv) are the readings adopted, as an assumption. The authors'
  own epochs of this study (Zenodo 192684, which the paper cites as its data) are zero phase and keep power
  above 8 Hz that a filter with its stop band from 8 Hz would remove (notebook, The authors' own epochs
  beside Table 1), so the offline analysis filtered both ways and 8 Hz is not the stop-band edge. v also
  keeps less than they do. Online only a forward filter is possible. FILTERS "dep" is
  not a reading of the paper: it is a third order Chebyshev II band-pass whose parameters were fitted
  here to the authors' own epoched data (Zenodo 192684, S1), which are zero phase and pass about 0.5
  to 13 Hz. It is shown as a variant only.
- The first sample of each recording is subtracted before filtering, as the amplifier is DC coupled
  (standard choice). Every tenth sample is kept (standard choice, claims header).
- Epochs -200 to 700 ms, baseline -200 to 0 ms, six intervals, Fp1 and Fp2 dropped [Methods,
  Preprocessing]. Interval ends are both included (claims header, proc_jumpingMeans.m).
- Marker codes are not described in the record. S 21 and S 22 start a highlight of sequence 1 and 2,
  S201 to S242 name the symbols highlighted, and S101 to S142 the symbol to be copied when it is
  highlighted. S 50 and S 51 follow a character that was spelled correctly or wrongly online. The
  notebook's checks support each of these.
- Optical onset: the first "Optic" marker after the software marker. A highlight whose optical marker
  is missing gets the software marker plus the subject's median delay (assumption; count is reported).
- LLP, shrinkage-LDA and Ledoit-Wolf shrinkage: claims header, from Methods, Classification.
- EM decoder: Kindermans et al. 2012 (doi:10.1371/journal.pone.0033758), experiment OA-US, with the channel
  normalisation and the bias term of its Methods, Preprocessing (em_sentence says how, and how ties are broken).
"""
from __future__ import annotations

import hashlib
import io
import re
import time
import zipfile
import zlib

import fsspec
import numpy as np
from scipy import stats
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import fsolve
from scipy.signal import cheby2, sosfilt, sosfiltfilt, sosfreqz

RECORD = "5831826"          # version 1.0.0, the only version of this deposit
EPOCHED_RECORD = "192684"   # the paper's other deposit, cited by the paper
URL = "https://zenodo.org/api/records/{}/files/{}/content"



def stop_edges(att, lo, hi):
    """Stop-band edges (Hz) of a third order Chebyshev II band-pass with its -3 dB points at lo and hi."""
    def miss(p):
        sos = cheby2(3, att, np.exp(p) / 500, "bandpass", output="sos")
        return 20 * np.log10(np.abs(sosfreqz(sos, [lo, hi], fs=1000)[1])) + 3
    return tuple(np.exp(fsolve(miss, np.log([lo / 2, hi * 2]))))


# attenuation (dB), stop-band edges (Hz), forward and backward
FILTERS = {"i": (20, .5, 8, False), "ii": (50, .5, 8, False), "iii": (20, .5, 8, True),
           "iv": (20, *stop_edges(20, .5, 8), False), "v": (20, *stop_edges(20, .5, 8), True),
           "dep": (80, .036, 160, True)}
OFFLINE, ONLINE = "v", "iv"
TIMES = np.arange(-200, 701, 10)
INTERVALS = [(50, 120), (121, 200), (201, 280), (281, 380), (381, 530), (531, 700)]
AUDITORY_INTERVALS = [(100, 180), (181, 300), (301, 400), (401, 600), (601, 850), (851, 1200)]
SYMBOLS = "AB#C#DE#FGHIJ#KLM#NOPQ#RSTU#VWXY#Z_#.#,!?<"      # 6 x 7 grid, row by row ("_" is the space)
SELECTABLE = np.array([c != "#" for c in SYMBOLS])
PI = np.array([[3 / 8, 5 / 8], [2 / 18, 16 / 18]])
N_EV, N_CHAR = 68, 63


def fetch(record, key, md5=None, tries=8):
    """One file of a Zenodo record, whole and in memory, with its MD5 checked."""
    for i in range(tries):
        try:
            data = fsspec.filesystem("http", skip_instance_cache=True).cat_file(URL.format(record, key))
            digest = hashlib.md5(data).hexdigest()
            if md5 is None or digest == md5:
                return data
        except Exception:                                     # a rate limit clears within a minute
            if i == tries - 1:
                raise
        time.sleep(30 + 10 * i)
    raise IOError(f"{key}: MD5 does not match the record's")


def record_files(record):
    """{file name: MD5} as the record lists them."""
    import json
    for i in range(8):
        try:
            with fsspec.open(f"https://zenodo.org/api/records/{record}", skip_instance_cache=True) as f:
                return {q["key"]: q["checksum"].split(":")[1] for q in json.load(f)["files"]}
        except Exception:                                     # the archive times out now and then
            if i == 7:
                raise
            time.sleep(30 + 10 * i)


def parse_markers(text):
    return [(d.strip(), int(p)) for d, p in re.findall(r"^Mk\d+=[^,]*,([^,]*),(\d+)", text, re.M)]


def interval_means(ep, times, intervals):
    """epochs x time x channel -> epochs x (channel * interval)."""
    return np.stack([ep[:, (times >= a) & (times <= b)].mean(1) for a, b in intervals], 2).reshape(len(ep), -1)


def clipped_seconds(raw, labels, shortest=100):
    """{channel: seconds at the limit of the 16-bit range}, stretches of at least 100 ms, of one 1 kHz recording."""
    out = {}
    for j, c in enumerate(labels):
        e = np.flatnonzero(np.diff(np.r_[0, (np.abs(raw[:, j].astype(int)) >= 32767).astype(int), 0]))
        n = e[1::2] - e[::2]
        if (n >= shortest).any():
            out[c] = float(n[n >= shortest].sum() / 1000)
    return out


def bootstrap_test(ep, seq, target, keep):
    """Methods, Bootstrapping: distances of each sequence 1 epoch to both sequence means, over 0 to 700 ms."""
    out = {}
    e = ep[:, TIMES >= 0]
    for name, cls in (("target", target), ("non-target", ~target)):
        for label, ch in (("29", keep), ("31", slice(None))):
            a, b = e[cls & (seq == 1)][:, :, ch].astype(float), e[cls & (seq == 2)][:, :, ch].astype(float)
            n = len(a)
            m1 = (a.sum(0)[None] - a) / (n - 1)
            d1, d2 = ((a - m1) ** 2).sum((1, 2)), ((a - b.mean(0)) ** 2).sum((1, 2))
            out[name, label] = dict(paired=stats.ttest_rel(d1, d2).pvalue, two_sample=stats.ttest_ind(d1, d2).pvalue,
                                    diff=float((d1 - d2).mean() / d1.mean()), n1=n, n2=len(b))
    return out


def count_bias(ep, seq, target, seeds, draws=2000, subsets=20):
    """What the unequal epoch counts of the two sequences do to the paired bootstrapping test (31 channels).

    The mean of fewer epochs is noisier, so it lies farther from any epoch even when both sequences hold the same
    responses. Two checks, neither of them in the paper: (1) the sequence labels are permuted within the class,
    which keeps the counts and makes the sequences homogeneous. It gives a p-value for the observed t (two-sided,
    twice the smaller tail) and how often the test as written rejects at 0.05/13. (2) Both means are taken from
    equally many epochs, none of them tested: p is the median over random subsets. One generator per seed.
    """
    e = ep[:, TIMES >= 0].reshape(len(ep), -1).astype("f4")
    out = {}
    for name, cls in (("target", target), ("non-target", ~target)):
        x, one = e[cls], seq[cls] == 1
        x = x - x.mean(0)                                        # distances do not change; less rounding
        n, n1 = len(x), one.sum()
        n2, sq, c = n - n1, (x ** 2).sum(1), (n1 / (n1 - 1)) ** 2

        def t_values(g):                                         # g: labellings x epochs, True for sequence 1
            m1, m2 = g.astype("f4") @ x / n1, (~g).astype("f4") @ x / n2
            d = c * (sq - 2 * m1 @ x.T + (m1 ** 2).sum(1)[:, None]) - (sq - 2 * m2 @ x.T + (m2 ** 2).sum(1)[:, None])
            mean = (d * g).sum(1) / n1
            return mean / np.sqrt((((d - mean[:, None]) * g) ** 2).sum(1) / (n1 - 1) / n1)

        seen, res = t_values(one[None])[0], []
        limit = stats.t.isf(.05 / 13 / 2, n1 - 1)
        for q in seeds:
            rng = np.random.default_rng(q)
            t = np.concatenate([t_values(rng.permuted(np.tile(one, (100, 1)), axis=1)) for _ in range(draws // 100)])
            tail = min((t <= seen).sum(), (t >= seen).sum())
            p, k = [], min(n1 // 2, n2)
            for _ in range(subsets):
                a = rng.permutation(np.flatnonzero(one))
                m1, m2 = x[a[:k]].mean(0), x[rng.permutation(np.flatnonzero(~one))[:k]].mean(0)
                y = x[a[k:]]
                p.append(stats.ttest_rel(((y - m1) ** 2).sum(1), ((y - m2) ** 2).sum(1)).pvalue)
            res.append((min(1, 2 * (tail + 1) / (draws + 1)), float((np.abs(t) > limit).mean()), float(np.median(p))))
        out[name] = dict(t=float(seen), k=int(k), perm=[r[0] for r in res], false=[r[1] for r in res], matched=[r[2] for r in res])
    return out


def load_subject(s, md5):
    """Everything the analysis needs from one subject, in a few tens of MB."""
    z = zipfile.ZipFile(io.BytesIO(fetch(RECORD, f"subject{s:02d}.zip", md5)))
    names = z.namelist()
    runs, table, online, info = [], [], [], []
    for block in (1, 2, 3):
        for run in range(1, 10):
            stem = [n[:-5] for n in names if re.search(rf"matrixSpeller_Block{block}_Run{run}\.vmrk$", n)]
            assert len(stem) == 1, (s, block, run, stem)
            marks = parse_markers(z.read(stem[0] + ".vmrk").decode("utf8", "replace"))
            opt = np.array([p for d, p in marks if d == "O  1"])
            ev = []
            for d, p in marks:
                if d in ("S 21", "S 22"):
                    ev.append([p, int(d[1:]) - 20, 0, np.zeros(42, bool)])
                elif re.fullmatch(r"S[12]\d\d", d) and ev:   # S12 Block2_Run3 has one stray code before its first highlight
                    ev[-1][3][int(d[2:]) - 1] = True
                    if d[1] == "1":
                        ev[-1][2] = int(d[2:])
                elif d in ("S 50", "S 51"):                   # follows the character it belongs to
                    online.append(((block - 1) * 63 + (run - 1) * 7 + (len(ev) - 1) // N_EV, d == "S 50"))
            for p, q, t, m in ev:
                a = opt[opt > p]
                table.append((block, run, p, a[0] if len(a) and a[0] - p <= 200 else -1, q, t, m))
            runs.append(stem[0])
            info.append((stem[0], len(ev), len(opt)))
    block, run, sw, op, seq, tgt = (np.array([r[i] for r in table]) for i in range(6))
    stim = np.array([r[6] for r in table])
    delay = int(np.median((op - sw)[op > 0]))
    onset = np.where(op > 0, op, sw + delay)
    character = np.arange(len(sw)) // N_EV
    target = tgt > 0
    out = dict(subject=s, block=block, run=run, seq=seq, target=target, stim=stim, char=character, sw=sw, op=op,
               delay=delay, info=info, online=online, clipped={}, feat={}, feat_sw={}, sums={}, boot={},
               attended=np.array([tgt[character == c].max() for c in range(189)]))
    epochs = {k: [] for k in FILTERS}
    software = {k: [] for k in FILTERS}
    for i, stem in enumerate(runs):
        head = z.read(stem + ".vhdr").decode("utf8", "replace")
        ch = re.findall(r"^Ch\d+=([^,]*),[^,]*,([\d.]+)", head, re.M)
        eeg = [j for j, c in enumerate(ch) if not c[0].startswith(("x_", "EOG"))]
        raw = np.frombuffer(z.read(stem + ".eeg"), "<i2").reshape(-1, len(ch))[:, eeg]
        labels = [ch[j][0] for j in eeg]
        if i == 0:
            out["channels"] = labels
            keep = np.array([c not in ("Fp1", "Fp2") for c in labels])
        assert labels == out["channels"] and "SamplingInterval=1000" in head
        out["clipped"][stem.split("matrixSpeller_")[-1]] = clipped_seconds(raw, labels)
        x = (raw - raw[0].astype(float)) * np.array([float(ch[j][1]) for j in eeg])
        sel = (block - 1) * 9 + run - 1 == i
        for k, (att, lo, hi, both) in FILTERS.items():
            sos = cheby2(3, att, np.array([lo, hi]) / 500, "bandpass", output="sos")
            y = (sosfiltfilt if both else sosfilt)(sos, x, axis=0)
            for store, t0 in ((epochs, onset[sel]), (software, sw[sel])):
                e = y[t0[:, None] - 1 + TIMES[None]]
                e -= e[:, TIMES <= 0].mean(1, keepdims=True)
                store[k].append(e.astype("f4") if store is epochs else
                                interval_means(e[:, :, keep], TIMES, INTERVALS).astype("f4"))
    out["files"] = [(i.filename, i.file_size, i.CRC) for i in z.infolist()]
    del z
    for k in FILTERS:
        e = np.concatenate(epochs.pop(k))
        out["feat"][k] = interval_means(e[:, :, keep], TIMES, INTERVALS).astype("f4")
        out["feat_sw"][k] = np.concatenate(software.pop(k))
        g = character * 4 + (seq - 1) * 2 + (~target)         # character x sequence x (target, non-target)
        sums = np.zeros((189 * 4,) + e.shape[1:], "f8")
        np.add.at(sums, g, e)
        out["sums"][k] = sums.reshape(189, 2, 2, *e.shape[1:]).astype("f4")
        out["counts"] = np.bincount(g, minlength=756).reshape(189, 2, 2)
        out["boot"][k] = bootstrap_test(e, seq, target, keep)
        if k == OFFLINE:
            base = zlib.crc32(b"hubner-2017/homogeneity-bootstrap")
            out["bias"] = count_bias(e, seq, target, [[base + q, s] for q in (0, 1000, 2000, 3000, 4000)])
            frontal = np.abs(e[:, :, [out["channels"].index(c) for c in ("Fp1", "Fp2")]]).max((1, 2))
            out["blinks"] = 100 * (frontal > 75).mean()
    return out


def load_offline(task):
    """Features and labels of one simulation dataset of Zenodo 192684. task is ("visual" or "auditory", 1 to 5).

    The zips are stored uncompressed, so one member is read with a few range requests; zipfile checks its CRC.
    """
    from scipy.io import loadmat
    kind, s = task
    for i in range(8):
        try:
            with fsspec.open(URL.format(EPOCHED_RECORD, f"offline_{kind}.zip"), block_size=2**26,
                             skip_instance_cache=True) as f:
                data = zipfile.ZipFile(f).read(f"T{s}_{kind[0]}.mat")
            break
        except Exception:
            if i == 7:
                raise
            time.sleep(30 + 10 * i)
    epo = loadmat(io.BytesIO(data), variable_names=["epo"])["epo"][0, 0]
    del data
    t = epo["t"].ravel().astype(int)
    x = np.asarray(epo["x"], "f4").transpose(2, 0, 1)
    base = x[:, t <= 0].mean(1)                                # the files are not baseline corrected
    names = [str(c[0]) for c in epo["clab"].ravel()]
    y = x[:, (t >= 0) & (t <= 700)] - base[:, None]
    frontal = np.abs(y[:, :, [names.index(c) for c in ("Fp1", "Fp2")]]).max((1, 2))
    return dict(kind=kind, subject=s, target=epo["y"][0].astype(bool), times=(int(t[0]), int(t[-1])), base=base,
                stimuli=epo["stimuli"].ravel(), channels=names, blinks=100 * (frontal > 75).mean(),
                raw=interval_means(x, t, AUDITORY_INTERVALS if kind == "auditory" else INTERVALS))


def load_authors(s):
    """The authors' own epochs of one online subject (Zenodo 192684, Ss.mat): used to check filter and timing.

    The order of the sequences is that of the raw recordings and the same for all subjects (notebook, data check).
    """
    from scipy.io import loadmat
    for i in range(8):
        try:
            with fsspec.open(URL.format(EPOCHED_RECORD, "online_study_1-7.zip" if s < 8 else "online_study_8-13.zip"),
                             block_size=2**26, skip_instance_cache=True) as f:
                data = zipfile.ZipFile(f).read(f"S{s}.mat")
            break
        except Exception:
            if i == 7:
                raise
            time.sleep(30 + 10 * i)
    epo = loadmat(io.BytesIO(data), variable_names=["epo"])["epo"][0, 0]
    del data
    t, x = epo["t"].ravel().astype(int), np.asarray(epo["x"], "f4").transpose(2, 0, 1)
    ch = [str(c[0]) for c in epo["clab"].ravel()]
    target, stim = epo["y"][0].astype(bool), epo["stimuli"].T.astype(bool)
    del epo
    keep = np.array([c not in ("Fp1", "Fp2") for c in ch])
    seq = 1 + (stim[:, ~SELECTABLE].sum(1) > 0)                 # blanks are highlighted in sequence 2 only
    group = np.arange(len(x)) // N_EV * 2 + ~target
    sums = np.zeros((378,) + x.shape[1:])
    np.add.at(sums, group, x)
    offset = float(np.abs(x[:, t <= 0].mean(1)).max())
    full = np.concatenate([np.zeros_like(x[:, :1]), x], 1)       # the files start at -190 ms, TIMES at -200 ms
    return dict(subject=s, times=t, channels=ch, target=target, stim=stim, seq=seq, offset=offset,
                feat=interval_means(x[:, :, keep], t, INTERVALS), sums=sums.reshape(189, 2, *x.shape[1:]),
                boot=bootstrap_test(full, seq, target, keep))


def _job(job):
    return dict(online=load_subject, offline=lambda *a: load_offline(a), authors=load_authors)[job[0]](*job[1:])


def pool(function, jobs, workers=4, chunksize=1):
    """Map over jobs in worker processes, each with one linear-algebra thread."""
    import multiprocessing
    import os
    from concurrent.futures import ProcessPoolExecutor
    for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = "1"
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn")) as p:
        return list(p.map(function, jobs, chunksize=chunksize))


def load_everything():
    """All 13 subjects, the ten simulation datasets, and the authors' epochs of all 13 subjects."""
    md5 = record_files(RECORD)
    jobs = [("online", s, md5[f"subject{s:02d}.zip"]) for s in range(1, 14)]
    jobs += [("offline", k, s) for k in ("auditory", "visual") for s in range(1, 6)] + [("authors", s) for s in range(1, 14)]
    out = pool(_job, jobs)
    return {s: out[s - 1] for s in range(1, 14)}, {(d["kind"], d["subject"]): d for d in out[13:23]}, dict(enumerate(out[23:], 1)), md5


# ------------------------------------------------------------------------------- simulation (Figure 2)

MATRICES = {"P1": [[3 / 8, 5 / 8], [0, 1]], "P2": [[3 / 8, 5 / 8], [2 / 18, 16 / 18]],
            "P3": [[3 / 8, 5 / 8], [2 / 10, 8 / 10], [2 / 18, 16 / 18]], "P4": [[2 / 10, 8 / 10], [2 / 18, 16 / 18]]}
N_EPOCHS = [500, 800, 1200, 1700, 2400, 3200, 4000, 4860]      # 500 to 4860 [Methods]; steps between are a standard choice
DRAWS = 20                                                     # random assignments averaged (standard choice)


def group_sizes(pi, n_target, n_non, reading):
    """Target and non-target epochs per sequence. (a) equal sequences, (b) all epochs used."""
    pi = np.array(pi)
    if reading == "a":
        size = np.full(len(pi), min(n_target / pi[:, 0].sum(), n_non / pi[:, 1].sum()))
    else:                                                      # for P3, the sizes closest to equal
        have = np.array([n_target, n_non])
        equal = np.full(len(pi), have.sum() / len(pi))
        size = equal + np.linalg.pinv(pi.T) @ (have - pi.T @ equal)
    return [np.floor(size * pi[:, i] + 1e-9).astype(int) for i in (0, 1)]


def assign(rng, target, pi, reading):
    label = np.full(len(target), -1)
    n = group_sizes(pi, target.sum(), (~target).sum(), reading)
    for cls, k in zip((target, ~target), n):
        for g, part in enumerate(np.split(rng.permutation(np.flatnonzero(cls))[:k.sum()], np.cumsum(k)[:-1])):
            label[part] = g
    return label


def simulate(job):
    """AUC per number of epochs, matrix and reading, for one dataset. job: (features, target, seed list).

    Assignment "whole": sequences are drawn over all epochs taken, then split in folds; "train": drawn within
    each training set, which then follows the matrix exactly. The pooled covariance is that of the training
    epochs, surplus epochs of reading (a) included, as it needs no labels or sequences.
    """
    x_all, y_all, seed = job
    rng = np.random.default_rng(seed)
    x_all, out = x_all.astype(float), []
    for n in N_EPOCHS:
        x, y = x_all[:n], y_all[:n]
        whole = {(m, r): [assign(rng, y, MATRICES[m], r) for _ in range(DRAWS)] for m in MATRICES for r in "ab"}
        for te in np.array_split(np.arange(n), 5):
            tr = np.setdiff1d(np.arange(n), te)
            out.append((n, "supervised", "", "", auc(x[te] @ lda_weights(x[tr], y[tr]), y[te])))
            proj = cho_solve(cho_factor(shrunk_cov(x[tr] - x[tr].mean(0))), x[te].T).T
            for m, pi in MATRICES.items():
                co = np.linalg.pinv(np.array(pi))
                co = co[0] - co[1]
                for r in "ab":
                    for how in ("whole", "train"):
                        w = np.zeros((n, DRAWS))
                        for j in range(DRAWS):
                            lab = np.full(n, -1)
                            lab[tr] = whole[m, r][j][tr] if how == "whole" else assign(rng, y[tr], pi, r)
                            for g, k in enumerate(co):
                                w[lab == g, j] = k / (lab == g).sum()
                        score = proj @ (x.T @ w)
                        out.append((n, m, r, how, np.mean([auc(score[:, j], y[te]) for j in range(DRAWS)])))
    return out


# ---------------------------------------------------------------------------------------------- classifiers

def auc(score, target):
    r = stats.rankdata(score)
    n = target.sum()
    return 100 * (r[target].sum() - n * (n + 1) / 2) / (n * (len(target) - n))


def shrunk_cov(xc):
    """Ledoit-Wolf shrinkage of centred data towards mean variance times identity (clsutil_shrinkage.m)."""
    n, d = xc.shape
    g = xc.T @ xc
    c = g / (n - 1)
    nu = np.trace(c) / d
    var = ((np.einsum("ij,ij->i", xc, xc) ** 2).sum() - (g ** 2).sum() / n) / (n - 1)   # summed variance of x_i x_j
    gamma = n / (n - 1) ** 2 * var / ((c - nu * np.eye(d)) ** 2).sum()
    gamma = float(np.clip(gamma, 0, 1))
    return (1 - gamma) * c + gamma * nu * np.eye(d)


def llp_means(m, pi=PI):
    """Class means (target, non-target) from the sequence means."""
    return np.tensordot(np.linalg.pinv(pi), m, 1)


def llp_weights(x, seq):
    mu = llp_means(np.stack([x[seq == 1].mean(0), x[seq == 2].mean(0)]))
    return cho_solve(cho_factor(shrunk_cov(x - x.mean(0))), mu[0] - mu[1])


def lda_weights(x, target):
    m1, m0 = x[target].mean(0), x[~target].mean(0)
    return cho_solve(cho_factor(shrunk_cov(x - np.where(target[:, None], m1, m0))), m1 - m0)


def supervised_auc(x, target, folds=5):
    """5-fold chronological cross-validation: mean of the fold AUCs, and AUC of the pooled outputs."""
    out, per = np.zeros(len(x)), []
    for te in np.array_split(np.arange(len(x)), folds):
        tr = np.setdiff1d(np.arange(len(x)), te)
        out[te] = x[te] @ lda_weights(x[tr], target[tr])
        per.append(auc(out[te], target[te]))
    return np.mean(per), auc(out, target)


def choose(score, stim):
    """Symbol with the highest summed output, blanks excluded. score: chars*68, stim: chars*68 x 42."""
    s = np.einsum("tes,te->ts", stim.reshape(-1, N_EV, 42).astype(float), score.reshape(-1, N_EV))
    s[:, ~SELECTABLE] = -np.inf
    return s.argmax(1) + 1


def llp_sentence(x, seq, stim, target):
    """One sentence spelled online: selections under both readings, post hoc selections, AUC curves."""
    x = x.astype(float)
    a, b, curve, whole = np.zeros(N_CHAR, int), np.zeros(N_CHAR, int), np.zeros(N_CHAR), np.zeros(N_CHAR)
    prev = None
    for c in range(N_CHAR):
        n, now = (c + 1) * N_EV, slice(c * N_EV, (c + 1) * N_EV)
        w = llp_weights(x[:n], seq[:n])
        a[c] = choose(x[now] @ w, stim[now])[0]
        b[c] = choose(x[now] @ prev, stim[now])[0] if prev is not None else 0      # no classifier yet
        curve[c], whole[c] = auc(x[:n] @ w, target[:n]), auc(x @ w, target)
        prev = w
    return dict(a=a, b=b, curve=curve, whole=whole, posthoc=choose(x @ w, stim))


def normalise(x, channels):
    """Epochs x (channel * interval): each channel to zero mean and unit variance over the epochs given."""
    z = x.reshape(len(x), channels, -1)
    z = z - z.mean((0, 2), keepdims=True)
    sd = z.std((0, 2), keepdims=True)
    return (z / np.where(sd > 1e-6, sd, 1)).reshape(len(x), -1)      # O1 of S3 is flat for five characters: left at zero


def first_best(ll, tie=.01):
    """The first candidate, in the order drawn, whose log likelihood is within `tie` of the highest."""
    return (ll >= ll.max(1, keepdims=True) - tie).argmax(1)


def em_sentence(x, stim, target, seeds, bias=True, norm=None, pairs=10, iters=3, cap=1e3, channels=29,
                tie=.01, floor=1e-10):
    """Kindermans et al. 2012, OA-US: AUC on the epochs so far after each character, one curve per seed.

    Ten pairs of weight vectors w and -w, w ~ N(0, I), beta = 1, alpha = 0; 3 EM iterations per new
    character; alpha capped at 10^3; the pair member with the higher data log likelihood is kept and the
    other restarted from its negative; the reported classifier is the one with the highest likelihood.

    norm: that paper's preprocessing ends with "Normalization of each EEG channel to zero mean and unit variance",
    the subsampling and the "Addition of a bias term", and "The EEG is processed character by character". "character"
    normalises each channel over the epochs of one character, as that says; "so far" over all epochs up to the
    current character; None leaves the features in uV. No choice uses later epochs. The features given to EM are
    normalised, not the continuous signal (standard choice: the features are what enters the decoder).

    Ties: with one or two characters there are fewer epochs than weights, every start fits its own labels exactly
    and the noise variance goes to zero, so all likelihoods are equal and rounding error would choose. The variance
    has a floor, and among likelihoods within `tie` the first start drawn is taken, so the seed decides (assumption;
    the paper does not mention ties).
    """
    x = x.astype(float)
    if norm == "character":
        x = np.concatenate([normalise(q, channels) for q in np.split(x, N_CHAR)])
    d, k = x.shape[1] + bias, len(seeds) * pairs * 2
    w0 = np.concatenate([np.random.default_rng(q).standard_normal((d, pairs)) for q in seeds], 1)
    w = np.stack([w0, -w0], 2).reshape(d, k)                                       # pair members are adjacent
    alpha, beta = np.zeros(k), np.ones(k)
    y = np.where(stim[:, SELECTABLE], 1., -1.).reshape(N_CHAR, N_EV, -1)           # labels each symbol implies
    c = y.shape[2]
    curves = np.zeros((len(seeds), N_CHAR))

    def estep(p, t):
        q = p.reshape(t, N_EV, k)
        sq = (q ** 2).sum(1)[:, None] - 2 * np.einsum("tes,tek->tsk", y[:t], q, optimize=True) + N_EV
        ll = -beta / 2 * sq + N_EV / 2 * np.log(beta / (2 * np.pi)) - np.log(c)
        top = ll.max(1, keepdims=True)
        r = np.exp(ll - top)
        z = r.sum(1, keepdims=True)
        return r / z, (top + np.log(z))[:, 0].sum(0)

    for t in range(1, N_CHAR + 1):
        xt = x[:t * N_EV]
        if norm == "so far":
            xt = normalise(xt, channels)
        if bias:
            xt = np.hstack([xt, np.ones((len(xt), 1))])
        lam, v = np.linalg.eigh(xt.T @ xt)
        ok = lam > lam[-1] * 1e-10                                                  # alpha = 0: minimum norm
        lam, v = lam[ok], v[:, ok]
        xv = xt @ v
        p = xt @ w
        for _ in range(iters):
            r, _ll = estep(p, t)
            ey = np.einsum("tes,tsk->tek", y[:t], r, optimize=True).reshape(-1, k)
            u = (xv.T @ ey) / (lam[:, None] + alpha / beta)
            p = xv @ u
            beta = 1 / np.maximum((p ** 2 - 2 * p * ey + 1).mean(0), floor)
            alpha = np.minimum(d / (u ** 2).sum(0), cap)
        w = v @ u
        _r, ll = estep(p, t)
        for j, best in enumerate(first_best(ll.reshape(len(seeds), -1), tie)):
            curves[j, t - 1] = auc(p[:, j * pairs * 2 + best], target[:t * N_EV])
        win = first_best(ll.reshape(-1, 2), tie) + 2 * np.arange(k // 2)
        lose = win ^ 1
        w[:, lose], alpha[lose], beta[lose] = -w[:, win], alpha[win], beta[win]
    return curves


def sentence_job(job):
    return llp_sentence(*job)


def em_job(job):
    return em_sentence(*job)


def auc_job(job):
    return supervised_auc(job[0].astype(float), job[1])
