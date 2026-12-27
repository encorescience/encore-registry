"""Loading and measures for the visual speller EEG of Zenodo 5831826 (Huebner et al. 2017).

Huebner, Verhoeven, Schmid, Mueller, Tangermann & Kindermans (2017), PLoS ONE 12(4) e0175856.

Each subjectNN.zip holds BrainVision recordings, one per group of 7 characters (3 blocks, one per
spelling of the sentence, of 9 runs). A file is fetched with one request into memory (Zenodo limits
the number of requests), its MD5 is checked, and the zip is read in place. Nothing is written to disk.

Where the parameters come from ("claims header" is the opening comment of claims/hubner-2017.yaml):

- Filter: third order Chebyshev Type II band-pass, 0.5 to 8 Hz [Methods, Preprocessing]. Attenuation
  and direction are open; FILTERS i, ii and iii are the claims header's readings, in which 0.5 and
  8 Hz are the stop-band edges, as the toolbox's cheby2 call takes them. Readings iv (forward) and v
  (forward and backward) take "between 0.5 and 8 Hz" as the pass band (-3 dB points of one pass, 20 dB).
  OFFLINE (v) and ONLINE (iv) are the readings adopted, as an assumption. The authors' own epochs of
  this study (Zenodo 192684, which the paper cites as its data) are zero phase and have about 6% of their
  power (1 to 13 Hz) above 8 Hz, which a filter with its stop band from 8 Hz would remove, so the offline analysis filtered
  both ways and 8 Hz is not the stop-band edge. Online only a forward filter is possible. FILTERS "dep" is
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
- EM decoder: Kindermans et al. 2012 (doi:10.1371/journal.pone.0033758), experiment OA-US.
"""
from __future__ import annotations

import hashlib
import io
import re
import time
import zipfile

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
    with fsspec.open(f"https://zenodo.org/api/records/{record}") as f:
        return {q["key"]: q["checksum"].split(":")[1] for q in json.load(f)["files"]}


def parse_markers(text):
    return [(d.strip(), int(p)) for d, p in re.findall(r"^Mk\d+=[^,]*,([^,]*),(\d+)", text, re.M)]


def interval_means(ep, times, intervals):
    """epochs x time x channel -> epochs x (channel * interval)."""
    return np.stack([ep[:, (times >= a) & (times <= b)].mean(1) for a, b in intervals], 2).reshape(len(ep), -1)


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
               delay=delay, info=info, online=online, feat={}, feat_sw={}, sums={}, boot={},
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
    return dict(kind=kind, subject=s, target=epo["y"][0].astype(bool), times=(int(t[0]), int(t[-1])), base=base,
                stimuli=epo["stimuli"].ravel(), channels=[str(c[0]) for c in epo["clab"].ravel()],
                raw=interval_means(x, t, AUDITORY_INTERVALS if kind == "auditory" else INTERVALS))


def load_authors_s6():
    """The authors' own epochs of S6 (Zenodo 192684, online_study_1-7.zip): used to check filter and timing."""
    from scipy.io import loadmat
    for i in range(8):
        try:
            with fsspec.open(URL.format(EPOCHED_RECORD, "online_study_1-7.zip"), block_size=2**26,
                             skip_instance_cache=True) as f:
                data = zipfile.ZipFile(f).read("S6.mat")
            break
        except Exception:
            if i == 7:
                raise
            time.sleep(30 + 10 * i)
    epo = loadmat(io.BytesIO(data), variable_names=["epo"])["epo"][0, 0]
    t, x = epo["t"].ravel().astype(int), np.asarray(epo["x"], "f4").transpose(2, 0, 1)
    ch = [str(c[0]) for c in epo["clab"].ravel()]
    keep = [i for i, c in enumerate(ch) if c not in ("Fp1", "Fp2")]
    target = epo["y"][0].astype(bool)
    group = np.arange(len(x)) // N_EV * 2 + ~target
    sums = np.zeros((378,) + x.shape[1:])
    np.add.at(sums, group, x)
    return dict(times=t, channels=ch, target=target, stim=epo["stimuli"].T.astype(bool),
                feat=interval_means(x[:, :, keep], t, INTERVALS), sums=sums.reshape(189, 2, *x.shape[1:]))


def _job(job):
    return dict(online=load_subject, offline=lambda *a: load_offline(a), s6=load_authors_s6)[job[0]](*job[1:])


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
    """All 13 subjects, the ten simulation datasets, and the authors' epochs of S6."""
    md5 = record_files(RECORD)
    jobs = [("online", s, md5[f"subject{s:02d}.zip"]) for s in range(1, 14)]
    jobs += [("offline", k, s) for k in ("auditory", "visual") for s in range(1, 6)] + [("s6",)]
    out = pool(_job, jobs)
    return {s: out[s - 1] for s in range(1, 14)}, {(d["kind"], d["subject"]): d for d in out[13:23]}, out[23], md5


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


def em_sentence(x, stim, target, seeds, bias=True, pairs=10, iters=3, cap=1e3):
    """Kindermans et al. 2012, OA-US: AUC on the epochs so far after each character, one curve per seed.

    Ten pairs of weight vectors w and -w, w ~ N(0, I), beta = 1, alpha = 0; 3 EM iterations per new
    character; alpha capped at 10^3; the pair member with the higher data log likelihood is kept and the
    other restarted from its negative; the reported classifier is the one with the highest likelihood.
    """
    x = x.astype(float)
    if bias:
        x = np.hstack([x, np.ones((len(x), 1))])
    d, k = x.shape[1], len(seeds) * pairs * 2
    w0 = np.concatenate([np.random.default_rng(q).standard_normal((d, pairs)) for q in seeds], 1)
    w = np.stack([w0, -w0], 2).reshape(d, k)                                       # pair members are adjacent
    alpha, beta = np.zeros(k), np.ones(k)
    y = np.where(stim[:, SELECTABLE], 1., -1.).reshape(N_CHAR, N_EV, -1)           # labels each symbol implies
    c = y.shape[2]
    gram = np.zeros((d, d))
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
        new = xt[-N_EV:]
        gram += new.T @ new
        lam, v = np.linalg.eigh(gram)
        ok = lam > lam[-1] * 1e-10                                                  # alpha = 0: minimum norm
        lam, v = lam[ok], v[:, ok]
        xv = xt @ v
        p = xt @ w
        for _ in range(iters):
            r, _ll = estep(p, t)
            ey = np.einsum("tes,tsk->tek", y[:t], r, optimize=True).reshape(-1, k)
            u = (xv.T @ ey) / (lam[:, None] + alpha / beta)
            p = xv @ u
            beta = 1 / np.maximum((p ** 2 - 2 * p * ey + 1).mean(0), 1e-12)
            alpha = np.minimum(d / (u ** 2).sum(0), cap)
        w = v @ u
        _r, ll = estep(p, t)
        g = ll.reshape(len(seeds), -1)
        for j, best in enumerate(g.argmax(1)):
            curves[j, t - 1] = auc(p[:, j * pairs * 2 + best], target[:t * N_EV])
        win = ll.reshape(-1, 2).argmax(1) + 2 * np.arange(k // 2)
        lose = win ^ 1
        w[:, lose], alpha[lose], beta[lose] = -w[:, win], alpha[win], beta[win]
    return curves


def sentence_job(job):
    return llp_sentence(*job)


def em_job(job):
    return em_sentence(*job)


def auc_job(job):
    return supervised_auc(job[0].astype(float), job[1])
