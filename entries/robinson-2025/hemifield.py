"""Loading and measures for OpenNeuro ds005087 (snapshot 1.0.1), rapid lateralised object EEG.

Where the parameters come from
------------------------------
Paper: Robinson et al. (2025), doi:10.1126/sciadv.adq0889. Code: github.com/amandakrobinson/hemifield-eeg
at commit bf4b5d6c71af2fc26306ce53baacc595896ba971. M1 to M7 are the shared methods in the header of
claims/robinson-2025.yaml, which cite both.

* Continuous data. derivatives/eeglab/*.set in the dataset is the file run_preprocessing.m writes after
  interpolation, average reference and the two filters, and the file it starts from when it exists.
* CSD. Weights from the deposited derivatives/CSD_montage.mat (G, H), smoothing 1e-5 and unit head radius,
  the defaults of the CSD toolbox that run_preprocessing.m leaves in place (M1).
* Epochs of -100 to 799 ms (Methods, EEG recording and preprocessing; pop_epoch excludes the last sample).
* Clusters. Methods, Neural decoding; larger and frontal ones from the claims file (supplement).
* LDA. cosmo_classify_lda of CoSMoMVPA with its default shrinkage of 0.01 times the mean variance (M2).
  Centring the features ('demean', M6) cannot change an LDA prediction, so there is no switch for it.
* Balancing. For each pair and fold the larger class of the training set is subsampled at random without
  replacement to the size of the smaller one; the test set is left as it is (run_decoding.m, M2).
* Bayes factor. R BayesFactor ttestBF, rscale 0.707, complement of the null interval against the point
  null (bayesfactor_R_wrapper.m, returnindex 2, M3), computed here by quadrature.
* Bad channels, checked only. Kurtosis beyond 5 SD over the 63 recorded channels (Methods, EEG recording and
  preprocessing; run_preprocessing.m, pop_rejchan with 'norm' on). The mean and SD are taken without the lowest and
  highest tenth of the channels, which is how EEGLAB normalizes there; the code does not say it.
* Onset. First of 10 consecutive time points with BF > 10 (Methods, Statistical testing; M4).
"""
import io
import json
import time
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor

import h5py
import numba as nb
import numpy as np
import pandas as pd
import scipy.io
from scipy import stats

DATASET, TAG = "ds005087", "1.0.1"
SUBJECTS = list(range(1, 21))
TIMES = np.arange(-100, 800)
CONDS = {2: "single", 3: "dual"}
VFS = ("LVF", "RVF")
HEMIS = ("LH", "RH")
CLUSTERS = {
    "main": (["O1", "PO3", "PO7", "P3", "P5", "P7"], ["O2", "PO4", "PO8", "P4", "P6", "P8"]),
    "large": (["O1", "PO3", "PO7", "P3", "P5", "P7", "CP3", "CP5", "TP7", "TP9", "C3", "C5", "T7"],
              ["O2", "PO4", "PO8", "P4", "P6", "P8", "CP4", "CP6", "TP8", "TP10", "C4", "C6", "T8"]),
    "frontal": (["AF7", "F5", "F7", "FC5", "FT7", "FT9"], ["AF8", "F6", "F8", "FC6", "FT8", "FT10"]),
}
PAIRS = np.array([(a, b) for a in range(36) for b in range(a + 1, 36)])
# class index 0-3 fish, 4-7 bird, 8-11 face, 12-15 boat, 16-19 tree, 20-23 tool, 24-35 words (lower, upper)
FACE = np.arange(8, 12)
NONFACE = np.r_[0:8, 12:24]
WORDS = np.arange(24, 36)
CATEGORY = np.r_[np.repeat(np.arange(6), 4), np.repeat(np.arange(6), 2)]


def pairs_within(classes):
    return np.isin(PAIRS, classes).all(1)


def claim_seed(claim, extra=0):
    return zlib.crc32(f"robinson-2025/{claim}".encode()) + extra


# ---------------------------------------------------------------- reading the snapshot
def list_files():
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (DATASET, TAG))
    r = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                               {"Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=120) as f:
        return {x["filename"]: x for x in json.load(f)["data"]["snapshot"]["files"]}


def fetch(url, tries=5, headers=None):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers or {}), timeout=300) as f:
                return f.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def read_file(files, name):
    b = fetch(files[name]["urls"][0])
    assert len(b) == files[name]["size"], name
    return b


class Remote(io.RawIOBase):
    """A file of the snapshot read by byte ranges, for h5py."""
    def __init__(self, entry, block=2 ** 16):
        self.url, self.size, self.pos, self.block, self.got = entry["urls"][0], entry["size"], 0, block, {}

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, offset, whence=0):
        self.pos = (0, self.pos, self.size)[whence] + offset
        return self.pos

    def readinto(self, out):
        n = min(len(out), self.size - self.pos)
        if n <= 0:
            return 0
        first, last = self.pos // self.block, (self.pos + n - 1) // self.block
        for k in range(first, last + 1):
            if k not in self.got:
                stop = min((k + 1) * self.block, self.size) - 1
                self.got[k] = fetch(self.url, headers={"Range": f"bytes={k * self.block}-{stop}"})
        o = self.pos - first * self.block
        out[:n] = b"".join(self.got[k] for k in range(first, last + 1))[o:o + n]
        self.pos += n
        return n


def read_events(files, sub, ext="tsv"):
    b = read_file(files, f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-rsvp_events.{ext}")
    return pd.read_csv(io.BytesIO(b), sep="\t" if ext == "tsv" else ",")


def class_index(code):
    """Stimulus code 0-47 to class 0-35: the 'italic' twins (odd codes from 25) join the code before (M2)."""
    code = np.asarray(code)
    return np.where(code < 24, code, 24 + (code - 24) // 2)


def read_continuous(files, sub):
    """Deposited continuous data (64 channels by samples, uV, float32), channel names and positions."""
    b = read_file(files, f"derivatives/eeglab/sub-{sub:02d}_task-rsvp_continuous.set")
    m = scipy.io.loadmat(io.BytesIO(b), struct_as_record=False, squeeze_me=True,
                         variable_names=["data", "chanlocs", "event", "srate"])
    names = [c.labels for c in m["chanlocs"]]
    xyz = np.array([[c.X, c.Y, c.Z] for c in m["chanlocs"]], float)
    onsets = np.array([e.latency for e in m["event"] if e.type == "E  1"], int)
    return m["data"], names, xyz, onsets, float(m["srate"])


def csd_matrix(files, lam=1e-5):
    """Linear operator of the CSD toolbox (Perrin et al. 1989 as in CSD.m) from the deposited G and H."""
    m = scipy.io.loadmat(io.BytesIO(read_file(files, "derivatives/CSD_montage.mat")), squeeze_me=True)
    G, H = m["G"], m["H"]
    n = len(G)
    gi = np.linalg.inv(G + lam * np.eye(n))
    tc = gi.sum(0)
    centre = np.eye(n) - 1.0 / n
    cp = gi @ centre
    c = cp - np.outer(tc, cp.sum(0)) / tc.sum()
    return H @ c, [str(x) for x in m["Montage"]["lab"].item()]


def epoch(cont, onsets, op, sel, tsel=TIMES):
    """CSD epochs, trials by selected channels by time (float32). onsets are 1-based samples."""
    out = np.empty((len(onsets), len(sel), len(tsel)), np.float32)
    w = op[sel].astype(np.float64)
    rel = np.asarray(tsel)
    for i, o in enumerate(onsets):
        out[i] = w @ cont[:, o - 1 + rel[0]: o + rel[-1]].astype(np.float64)
    return out


# ---------------------------------------------------------------- decoding
@nb.njit(parallel=True, fastmath=True, cache=False)
def _decode(X, y, fold, nfold, pairs, seed):
    """Correct test predictions per pair and time point. X trials x features x time."""
    n, F, T = X.shape
    P = F * (F + 1) // 2
    K = 36
    S = np.zeros((K, nfold, F, T), np.float32)
    C = np.zeros((K, nfold, P, T), np.float32)
    cnt = np.zeros((K, nfold), np.int64)
    shrink, half = np.float32(0.01 / F), np.float32(0.5)
    order = np.argsort(y, kind="mergesort")
    start = np.zeros(K + 1, np.int64)
    for i in range(n):
        start[y[i] + 1] += 1
        cnt[y[i], fold[i]] += 1
    for k in range(K):
        start[k + 1] += start[k]
    for k in nb.prange(K):
        for ii in range(start[k], start[k + 1]):
            i = order[ii]
            f = fold[i]
            p = 0
            for a in range(F):
                for t in range(T):
                    S[k, f, a, t] += X[i, a, t]
                for b in range(a + 1):
                    for t in range(T):
                        C[k, f, p, t] += X[i, a, t] * X[i, b, t]
                    p += 1
    St = np.zeros((K, F, T), np.float32)
    Ct = np.zeros((K, P, T), np.float32)
    for k in range(K):
        for f in range(nfold):
            St[k] += S[k, f]
            Ct[k] += C[k, f]
    correct = np.zeros((len(pairs), T), np.int32)
    total = np.zeros(len(pairs), np.int64)
    for q in nb.prange(len(pairs)):
        np.random.seed((seed + 7919 * q) % 4294967296)
        M = np.zeros((2, F, T), np.float32)
        A = np.zeros((P, T), np.float32)
        w = np.zeros((F, T), np.float32)
        thr = np.zeros(T, np.float32)
        tr = np.zeros(T, np.float32)
        s = np.zeros(T, np.float32)
        idx = np.zeros(n, np.int64)
        for f in range(nfold):
            k0, k1 = pairs[q, 0], pairs[q, 1]
            ntest = cnt[k0, f] + cnt[k1, f]
            if ntest == 0:
                continue
            n0 = start[k0 + 1] - start[k0] - cnt[k0, f]
            n1 = start[k1 + 1] - start[k1] - cnt[k1, f]
            m = min(n0, n1)
            fm = np.float32(m)
            A[:] = 0.0
            for c in range(2):
                k = k0 if c == 0 else k1
                nc = n0 if c == 0 else n1
                for a in range(F):
                    for t in range(T):
                        M[c, a, t] = St[k, a, t] - S[k, f, a, t]
                for p in range(P):
                    for t in range(T):
                        A[p, t] += Ct[k, p, t] - C[k, f, p, t]
                if nc > m:  # drop nc - m random training samples of the larger class
                    j = 0
                    for ii in range(start[k], start[k + 1]):
                        if fold[order[ii]] != f:
                            idx[j] = order[ii]
                            j += 1
                    for d in range(nc - m):
                        r = d + np.random.randint(0, nc - d)
                        idx[d], idx[r] = idx[r], idx[d]
                        i = idx[d]
                        p = 0
                        for a in range(F):
                            for t in range(T):
                                M[c, a, t] -= X[i, a, t]
                            for b in range(a + 1):
                                for t in range(T):
                                    A[p, t] -= X[i, a, t] * X[i, b, t]
                                p += 1
                for a in range(F):
                    for t in range(T):
                        M[c, a, t] /= fm
                p = 0
                for a in range(F):
                    for b in range(a + 1):
                        for t in range(T):
                            A[p, t] -= fm * M[c, a, t] * M[c, b, t]
                        p += 1
            # shrinkage 0.01 * trace / nfeatures (cosmo_classify_lda default), scale free
            tr[:] = 0.0
            for a in range(F):
                p = a * (a + 1) // 2 + a
                for t in range(T):
                    tr[t] += A[p, t]
            for a in range(F):
                p = a * (a + 1) // 2 + a
                for t in range(T):
                    A[p, t] += shrink * tr[t]
            # Cholesky, all time points together
            for a in range(F):
                pa = a * (a + 1) // 2
                for b in range(a + 1):
                    pb = b * (b + 1) // 2
                    for c in range(b):
                        for t in range(T):
                            A[pa + b, t] -= A[pa + c, t] * A[pb + c, t]
                    if a == b:
                        for t in range(T):
                            A[pa + a, t] = np.sqrt(A[pa + a, t])
                    else:
                        for t in range(T):
                            A[pa + b, t] /= A[pb + b, t]
            for a in range(F):
                pa = a * (a + 1) // 2
                for t in range(T):
                    w[a, t] = M[0, a, t] - M[1, a, t]
                for c in range(a):
                    for t in range(T):
                        w[a, t] -= A[pa + c, t] * w[c, t]
                for t in range(T):
                    w[a, t] /= A[pa + a, t]
            for a in range(F - 1, -1, -1):
                for c in range(a + 1, F):
                    pc = c * (c + 1) // 2
                    for t in range(T):
                        w[a, t] -= A[pc + a, t] * w[c, t]
                pa = a * (a + 1) // 2
                for t in range(T):
                    w[a, t] /= A[pa + a, t]
            thr[:] = 0.0
            for a in range(F):
                for t in range(T):
                    thr[t] += half * w[a, t] * (M[0, a, t] + M[1, a, t])
            for c in range(2):
                k = k0 if c == 0 else k1
                for ii in range(start[k], start[k + 1]):
                    i = order[ii]
                    if fold[i] != f:
                        continue
                    for t in range(T):
                        s[t] = -thr[t]
                    for a in range(F):
                        for t in range(T):
                            s[t] += w[a, t] * X[i, a, t]
                    if c == 0:
                        for t in range(T):
                            correct[q, t] += s[t] > 0
                    else:
                        for t in range(T):
                            correct[q, t] += s[t] <= 0
            total[q] += ntest
    return correct, total


def decode(X, y, fold, seed, pairs=PAIRS):
    """Pairwise cross-validated LDA: correct test predictions (pairs x time) and test trials per pair."""
    u, f = np.unique(fold, return_inverse=True)
    X = X - X.mean(0, dtype=np.float64)
    X = np.ascontiguousarray(X / X.std(), np.float32)   # shift and overall scale do not change an LDA prediction
    return _decode(X, y.astype(np.int64), f.astype(np.int64), len(u), pairs, int(seed) % 4294967296)


def draw_words(y, rng, fold=None, n=48):
    """Keep all images and n random repeats of each word (Methods, Stimuli and design). With fold given, the
    draw is spread evenly over folds as far as the counts allow (variant)."""
    keep = y < 24
    for k in range(24, 36):
        i = np.flatnonzero(y == k)
        if fold is None:
            keep[rng.choice(i, n, replace=False)] = True
        else:
            i = rng.permutation(i)
            f = fold[i]
            rank = np.zeros(len(i))
            for g in np.unique(f):
                m = f == g
                rank[m] = (np.arange(m.sum()) + rng.random()) / m.sum()
            keep[i[np.argsort(rank)[:n]]] = True
    return keep


def nearest(xyz, k=4):
    """Each electrode with its nearest neighbours, k channels in all (run_ch_searchlight_multiclass.m), by
    distance on an azimuthal equidistant projection of the deposited positions (a standard 2-D layout)."""
    u = xyz / np.linalg.norm(xyz, axis=1, keepdims=True)
    ang = np.arccos(np.clip(u[:, 2], -1, 1))
    az = np.arctan2(u[:, 1], u[:, 0])
    p = np.c_[ang * np.cos(az), ang * np.sin(az)]
    return np.argsort(((p[:, None] - p[None]) ** 2).sum(-1), axis=1, kind="stable")[:, :k], p


def searchlight(X, y, seq, nb_idx, rng):
    """36-class LDA accuracy per electrode and time (cosmo_classify_lda; six folds of two sequence numbers,
    training and test sets balanced over classes by random subsampling, as in the paper's script)."""
    chunk = np.unique(seq, return_inverse=True)[1] % 6
    X = (X - X.mean(0)).astype(np.float64)
    nch, T = X.shape[1:]
    ok, tot = np.zeros((nch, T)), 0

    def balanced(mask):
        idx = [np.flatnonzero(mask & (y == k)) for k in range(36)]
        m = min(len(i) for i in idx)
        return np.stack([rng.choice(i, m, replace=False) for i in idx])

    for f in range(6):
        tr, te = balanced(chunk != f), balanced(chunk == f)
        M = X[tr].mean(1)                                       # class x channel x time
        R = (X[tr] - M[:, None]).reshape(-1, nch, T)
        nbx = R[:, nb_idx]                                      # trial x centre x k x time
        W = np.einsum("nckt,nclt->ctkl", nbx, nbx, optimize=True)
        k = W.shape[-1]
        W += (np.trace(W, axis1=2, axis2=3) * 0.01 / k)[..., None, None] * np.eye(k)
        W /= tr.size
        m = M[:, nb_idx].transpose(1, 3, 2, 0)                  # centre x time x k x class
        w = np.linalg.solve(W, m)
        off = 0.5 * (w * m).sum(2)
        if te.size:
            z = X[te.ravel()][:, nb_idx].transpose(1, 3, 0, 2)  # centre x time x trial x k
            pred = (z @ w - off[:, :, None]).argmax(-1)
            ok += (pred == np.repeat(np.arange(36), te.shape[1])).sum(-1)
            tot += te.size
    return ok / tot


MAP_TIMES = np.concatenate([np.arange(c - 5, c + 6) for c in (90, 180, 270)])
READINGS = ("a", "b")


def halves(e, reading):
    """Two halves of the sequences (M6). a: even and odd sequence numbers. b: alternate sequences in order of
    presentation (streamnumber), as in run_half_decoding.m. Folds are sequence numbers in both."""
    if reading == "a":
        return e.sequencenumber.to_numpy() % 2
    return np.unique(e.streamnumber, return_inverse=True)[1] % 2


def decode_halves(X, y, seq, half, seed):
    o = [decode(X[half == h], y[half == h], seq[half == h], seed + h) for h in range(2)]
    return np.stack([c for c, _ in o]), np.stack([n for _, n in o])


def participant(files, sub, loaded, op, rngs, seeds):
    """All decodings of one participant. rngs and seeds: lists of 5 for 'full', 'half_a', 'half_b', 'large',
    'frontal' and 'search'. Returns counts of correct predictions (uint8) with their totals, or means over pairs
    for the larger and frontal clusters."""
    cont, names, xyz, onsets, _ = loaded
    ev = read_events(files, sub)
    assert (ev["sample"].to_numpy() == onsets).all()
    ix = {c: i for i, c in enumerate(names)}
    nbi, _ = nearest(xyz)
    nd = len(seeds["full"])
    sh = (2, 2, 2)
    out = {"full": np.zeros((nd,) + sh + (630, 900), np.uint8), "full_n": np.zeros((nd,) + sh + (630,), np.uint8),
           "even": np.zeros(sh + (630, 900), np.uint8), "even_n": np.zeros(sh + (630,), np.uint8),
           "all": np.zeros(sh + (630, 900), np.uint8), "all_n": np.zeros(sh + (630,), np.uint8),
           "large": np.zeros((nd,) + sh + (900,)), "frontal": np.zeros((nd,) + sh + (900,)),
           "large_all": np.zeros(sh + (900,)), "frontal_all": np.zeros(sh + (900,)),
           "search": np.zeros((nd, 2, 2, len(names), len(MAP_TIMES)))}
    for r in READINGS:
        out["half_" + r] = np.zeros((nd,) + sh + (2, 630, 900), np.uint8)
        out["half_n_" + r] = np.zeros((nd,) + sh + (2, 630), np.uint8)
        out["halfall_" + r] = np.zeros((1,) + sh + (2, 630, 900), np.uint8)
        out["halfall_n_" + r] = np.zeros((1,) + sh + (2, 630), np.uint8)
    allch = sorted({c for v in CLUSTERS.values() for h in v for c in h}, key=ix.get)
    pos = {c: i for i, c in enumerate(allch)}
    for ci, cond in enumerate(CONDS):
        for vi, col in enumerate(("stimL", "stimR")):
            e = ev[(ev.condition == cond) & (ev[col] != -1)]
            y = class_index(e[col].to_numpy())
            seq = e.sequencenumber.to_numpy()
            on = e["sample"].to_numpy()
            X = epoch(cont, on, op, [ix[c] for c in allch])
            keep = {k: [draw_words(y, g) for g in rngs[k]] for k in ("full", "half_a", "half_b", "large", "frontal")}
            even = draw_words(y, rngs["even"], seq)
            for hi in range(2):
                Xm = X[:, [pos[c] for c in CLUSTERS["main"][hi]]]
                for d in range(nd):
                    k = keep["full"][d]
                    out["full"][d, ci, vi, hi], out["full_n"][d, ci, vi, hi] = decode(Xm[k], y[k], seq[k], seeds["full"][d])
                    for r in READINGS:
                        k0 = keep["half_" + r][d]
                        half = halves(e, r)
                        for h in range(2):
                            k = k0 & (half == h)
                            c, n = decode(Xm[k], y[k], seq[k], seeds["half_" + r][d] + h)
                            out["half_" + r][d, ci, vi, hi, h], out["half_n_" + r][d, ci, vi, hi, h] = c, n
                    for cl in ("large", "frontal"):
                        k = keep[cl][d]
                        c, n = decode(X[k][:, [pos[q] for q in CLUSTERS[cl][hi]]], y[k], seq[k], seeds[cl][d])
                        out[cl][d, ci, vi, hi] = (c / n[:, None]).mean(0)
                for cl in ("large", "frontal"):          # variant, all 96 repeats of each word
                    c, n = decode(X[:, [pos[q] for q in CLUSTERS[cl][hi]]], y, seq, seeds[cl][0])
                    out[cl + "_all"][ci, vi, hi] = (c / n[:, None]).mean(0)
                c, n = decode(Xm[even], y[even], seq[even], seeds["full"][0])
                out["even"][ci, vi, hi], out["even_n"][ci, vi, hi] = c, n
                for r in READINGS:          # the code's choice, all 96 repeats of each word
                    c, n = decode_halves(Xm, y, seq, halves(e, r), seeds["half_" + r][0])
                    out["halfall_" + r][0, ci, vi, hi], out["halfall_n_" + r][0, ci, vi, hi] = c, n
                c, n = decode(Xm, y, seq, seeds["full"][0])
                out["all"][ci, vi, hi], out["all_n"][ci, vi, hi] = c, n
            Xs = np.empty((len(e), len(names), len(MAP_TIMES)), np.float32)
            for i in range(3):
                Xs[:, :, 11 * i:11 * i + 11] = epoch(cont, on, op, list(range(len(names))), MAP_TIMES[11 * i:11 * i + 11])
            for d in range(nd):
                out["search"][d, ci, vi] = searchlight(Xs, y, seq, nbi, rngs["search"][d])
    out["names"], out["xyz"] = names, xyz
    return out


DRAWS = 5
SEED_CLAIM = {"full": ("fig2a-single-left-hemisphere", 0), "even": ("fig2a-single-left-hemisphere", 1),
              "half_a": ("fig5b-shared-representations", 0), "half_b": ("fig5b-shared-representations", 1),
              "large": ("figs3s4-larger-clusters", 0), "frontal": ("figs5-frontal-minimal-decoding", 0),
              "search": ("figs2-searchlight-contralateral", 0)}


def kurtosis_rule(raw, limit=5):
    """Channels whose kurtosis lies more than `limit` SD from the mean, both taken without the extreme tenths."""
    k = np.empty(raw.shape[1])
    for c in range(raw.shape[1]):
        v = raw[:, c].astype(float)
        v -= v.mean()
        v *= v
        k[c] = (v * v).mean() / v.mean() ** 2 - 3
    cut = round(0.1 * len(k))
    q = np.sort(k)[max(cut, 1) - 1:len(k) - cut]
    return np.flatnonzero(np.abs(k - q.mean()) / q.std(ddof=1) > limit)


CSD_CHECK = [(ch, t) for ch in ("O1", "P7", "PO8", "P6") for t in (100, 200)]


def compare_csd(files, sub, cont, onsets, names, op):
    """This module's CSD epochs against the authors' epoched CSD file, for all trials at the channels and times of
    CSD_CHECK. Returns the channel labels' agreement, the lowest correlation and the largest difference over the SD."""
    with h5py.File(Remote(files[f"derivatives/cosmomvpa/sub-{sub:02d}_task-rsvp_cosmomvpa_CSD.mat"]), "r") as f:
        fdim = f["ds/a/fdim/values"]
        labels = ["".join(map(chr, np.ravel(f[k][()]))) for k in np.ravel(f[fdim[0, 0]][()])]
        rr, dd = [], []
        for ch, t in CSD_CHECK:
            theirs = f["ds/samples"][labels.index(ch) + len(labels) * (t + 100)]        # channels vary fastest
            mine = op[names.index(ch)] @ cont[:, onsets - 1 + t].astype(float)
            rr.append(np.corrcoef(theirs, mine)[0, 1])
            dd.append(np.abs(theirs - mine).max() / theirs.std())
    return labels == names, min(rr), max(dd)


def load_and_check(files, sub, op):
    """Deposited continuous data of one participant with its checks: 40 s near the start, the middle and the end
    compared with the raw recording (both relative to Cz, the recording reference, so the average reference drops
    out), the kurtosis rule on the whole raw recording, and the CSD epochs against the authors' file."""
    loaded = read_continuous(files, sub)
    cont, names, _, onsets, srate = loaded
    raw = np.frombuffer(read_file(files, f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-rsvp_eeg.eeg"), "<f4").reshape(-1, 63)
    assert len(raw) == cont.shape[1]
    k, rr, dd, sd = slice(40_000, 80_000), [], [], []
    for share in (0.05, 0.5, 0.9):
        s0 = int(share * (len(raw) - 120_000))
        r = eeglab_filters(raw[s0:s0 + 120_000].T.astype(float) * RAW_SCALE)[:, k]
        z = cont[:, s0 + k.start:s0 + k.stop].astype(float)
        z = z[:63] - z[63]
        rr.append([np.corrcoef(a, b)[0, 1] for a, b in zip(r, z)])
        dd.append(np.abs(r - z).max(1))
        sd.append(z.std(1))
    rr, dd = np.array(rr), np.array(dd)
    differs = (rr < 0.999).any(0)
    rule = [names[i] for i in kurtosis_rule(raw)]
    bad = [names[i] for i in np.flatnonzero(differs)]
    same, r_csd, d_csd = compare_csd(files, sub, cont, onsets, names, op)
    return loaded, dict(sub=sub, samples=cont.shape[1], srate=srate, sd_uV=float(np.median(sd)),
                        max_diff_uV=float(np.median(dd[:, ~differs])), min_r=float(rr[:, ~differs].min()),
                        interpolated=bad, kurtosis_rule_agrees=rule == bad, csd_labels_agree=same,
                        csd_min_r=r_csd, csd_max_diff_sd=d_csd)


def run_all(files, subjects=SUBJECTS, log=print):
    """Every decoding for every participant, one recording in memory at a time and the next one loading. The
    decodings are shared by many claims, so each family of random draws takes the seed of the first claim
    that uses it (SEED_CLAIM), and that seed plus 1000, 2000, 3000 and 4000."""
    seeds = {k: [claim_seed(c, e + 1000 * d) for d in range(DRAWS)] for k, (c, e) in SEED_CLAIM.items()}
    rngs = {k: [np.random.default_rng(s) for s in v] for k, v in seeds.items()}
    rngs["even"] = rngs["even"][0]
    op, montage = csd_matrix(files)
    parts, checks, t0 = [], [], time.time()
    threads = nb.get_num_threads()
    nb.set_num_threads(max(1, threads - 1))     # one core stays free for the loader; the results do not depend on it
    with ThreadPoolExecutor(1) as ex:
        nxt = ex.submit(load_and_check, files, subjects[0], op)
        for i, sub in enumerate(subjects):
            loaded, chk = nxt.result()
            assert loaded[1] == montage, "channel order differs from the CSD montage"
            chk["montage_agrees"] = loaded[1] == montage
            nxt = ex.submit(load_and_check, files, subjects[i + 1], op) if i + 1 < len(subjects) else None
            parts.append(participant(files, sub, loaded, op, rngs, seeds))
            checks.append(chk)
            del loaded
            log(f"sub-{sub:02d} done, {time.time() - t0:.0f} s")
    nb.set_num_threads(threads)
    D = {k: np.stack([p[k] for p in parts]) for k in parts[0] if k not in ("names", "xyz")}
    D["names"], D["xyz"] = parts[0]["names"], parts[0]["xyz"]
    return D, pd.DataFrame(checks)


# ---------------------------------------------------------------- behaviour (GitHub repository of the paper)
REPO = "amandakrobinson/hemifield-eeg"
COMMIT = "bf4b5d6c71af2fc26306ce53baacc595896ba971"
OBJECTS = ["fish", "bird", "face", "boats", "tree", "tools"]


def stimulus_index(path):
    """Class index 0-35 of a triplet stimulus file name, in the order of the EEG codes."""
    name = path.split("/")[-1]
    if name.startswith("stim0"):
        return int(name[4:7]) - 1
    obj, case = name.split(".")[0].split("_")
    return 24 + 2 * OBJECTS.index(obj) + ["lowercase", "uppercase"].index(case)


def read_triplets(task):
    """Triplet trials of one task ('image' or 'concept'): one frame per file with more than one row."""
    url = f"https://api.github.com/repos/{REPO}/contents/behavioural_experiments/{task}_similarity/data?ref={COMMIT}"
    names = sorted(x["name"] for x in json.loads(fetch(url)) if x["name"].endswith(".csv"))
    base = f"https://raw.githubusercontent.com/{REPO}/{COMMIT}/behavioural_experiments/{task}_similarity/data/"
    with ThreadPoolExecutor(8) as ex:
        raw = list(ex.map(lambda n: fetch(base + n), names))
    frames = [pd.read_csv(io.BytesIO(b)) for b in raw]
    return names, [f[f.test_part == "triplet"] for f in frames]


def behavioural_rdm(frames):
    """Mean over trials in which a pair appeared of 1 when either was the odd one out (M7)."""
    s, n = np.zeros((36, 36)), np.zeros((36, 36))
    for f in frames:
        t = np.stack([f[f"stim{i}"].map(stimulus_index) for i in range(3)], 1)
        ch = pd.to_numeric(f.button_pressed).astype(int).to_numpy()
        for row, c in zip(t, ch):
            for i in range(3):
                for j in range(3):
                    if i != j:
                        n[row[i], row[j]] += 1
                        s[row[i], row[j]] += c in (i, j)
    s, n = s[PAIRS[:, 0], PAIRS[:, 1]], n[PAIRS[:, 0], PAIRS[:, 1]]
    return s / n, n


# ---------------------------------------------------------------- check of the deposited data against the raw
RAW_SCALE = 0.0488281                       # uV per unit, from the .vhdr files


def eeglab_filters(x, fs=1000):
    """High-pass 0.1 Hz then low-pass 100 Hz, Hamming windowed sinc with the EEGLAB default orders."""
    from scipy.signal import firwin, oaconvolve
    hp = -firwin(33001, 0.05, window="hamming", fs=fs)    # spectral inversion of a unit-gain low-pass, as firws
    hp[16500] += 1.0
    lp = firwin(133, 112.5, window="hamming", fs=fs)
    return oaconvolve(oaconvolve(x, hp[None], mode="same", axes=1), lp[None], mode="same", axes=1)


# ---------------------------------------------------------------- statistics
def _bf_table(n, kind, r=0.707, tmax=80.0):
    """log Bayes factor on a grid of t for a one-sample test with n observations."""
    nu = n - 1
    d = np.concatenate([np.linspace(0, 4, 4001), np.linspace(4, 60, 5601)[1:]])
    d = np.concatenate([-d[::-1][:-1], d])
    prior = stats.cauchy.pdf(d, scale=r)
    keep = d >= 0.5 if kind == "greater" else np.abs(d) >= 0.5
    mass = stats.cauchy.sf(0.5, scale=r) * (1 if kind == "greater" else 2)
    wd = np.zeros(len(d))
    seg = [(d >= 0.5)] if kind == "greater" else [(d >= 0.5), (d <= -0.5)]
    for s in seg:
        x = d[s]
        ww = np.zeros(len(x))
        ww[1:] += np.diff(x) / 2
        ww[:-1] += np.diff(x) / 2
        wd[s] = ww
    d, wd = d[keep], (wd * prior)[keep] / mass
    # I(mu) = int_0^inf y^nu exp(-(y-mu)^2/2) dy, the noncentral t kernel, on a grid of mu
    mu_grid = np.linspace(-300, 300, 6001)
    yy = np.linspace(-12, 12, 1201)
    logI = np.empty(len(mu_grid))
    for i, mu in enumerate(mu_grid):
        peak = (mu + np.sqrt(mu * mu + 4 * nu)) / 2
        y = peak + yy
        y = y[y > 0]
        g = nu * np.log(y) - (y - mu) ** 2 / 2
        logI[i] = g.max() + np.log(np.exp(g - g.max()).sum() * (yy[1] - yy[0]))
    from scipy.interpolate import CubicSpline
    fI = CubicSpline(mu_grid, logI)
    tg = np.sinh(np.linspace(-np.arcsinh(tmax), np.arcsinh(tmax), 2001))
    out = np.empty(len(tg))
    for i, t in enumerate(tg):
        nc = d * np.sqrt(n)
        lr = -nu * nc ** 2 / (2 * (t * t + nu)) + fI(np.clip(nc * t / np.sqrt(t * t + nu), -300, 300)) - fI(0)
        m = lr.max()
        out[i] = m + np.log((np.exp(lr - m) * wd).sum())
    return CubicSpline(tg, out)


_TABLES = {}


def bayes(x, kind, mu=0.0):
    """Bayes factors over the first axis (participants). kind 'greater' takes effect sizes above 0.5 (decoding
    against chance, null interval -Inf to 0.5); 'outside' those beyond -0.5 and 0.5 (differences and
    correlations)."""
    x = np.asarray(x, float)
    n = x.shape[0]
    if (n, kind) not in _TABLES:
        _TABLES[n, kind] = _bf_table(n, kind)
    sd = x.std(0, ddof=1)
    t = np.divide((x.mean(0) - mu) * np.sqrt(n), sd, out=np.zeros(x.shape[1:]), where=sd > 0)
    return np.exp(_TABLES[n, kind](np.clip(t, -80, 80)))


def runs(mask, times=TIMES):
    """(first time, length) of each run of True."""
    m = np.r_[False, np.asarray(mask, bool), False].astype(int)
    a, b = np.flatnonzero(np.diff(m) == 1), np.flatnonzero(np.diff(m) == -1)
    return [(int(times[i]), int(j - i)) for i, j in zip(a, b)]


def onset(bf, times=TIMES, thr=10, length=10):
    """First time of the first run of `length` time points with BF > thr (whole epoch, as in the code)."""
    for t, n in runs(np.asarray(bf) > thr, times):
        if n >= length:
            return t
    return None


def effect(x, mu=0.0, kind="outside", sign=1):
    """Rules (a) and (b) of M5 after stimulus onset, for an effect in the direction `sign`."""
    bf = bayes(x, kind, mu)
    m = np.asarray(x).mean(0) - mu
    post = TIMES > 0
    pos = post & (sign * m > 0)
    r10 = [r for r in runs(pos & (bf > 10)) if r[1] >= 10]
    p3 = pos & (bf > 3)
    k = np.flatnonzero(post)[np.argmax(sign * m[post])]
    return dict(sustained=bool(r10), pointwise=bool(p3.any()), runs10=r10,
                longest=max([r[1] for r in runs(pos & (bf > 10))], default=0),
                n3=int(p3.sum()), n10=int((pos & (bf > 10)).sum()), nnull=int((post & (bf < 1 / 3)).sum()),
                first3=int(TIMES[p3][0]) if p3.any() else None, maxbf=float(bf[pos].max()) if pos.any() else 0.0,
                maxdiff=float(m[k]), at=int(TIMES[k]), bf=bf, mean=m)


@nb.njit(parallel=True)
def _ranks(a):
    n, m = a.shape
    out = np.empty((n, m), np.float32)
    for j in nb.prange(m):
        v = a[:, j].copy()
        o = np.argsort(v)
        i = 0
        while i < n:
            k = i
            while k + 1 < n and v[o[k + 1]] == v[o[i]]:
                k += 1
            for q in range(i, k + 1):
                out[o[q], j] = 0.5 * (i + k)
            i = k + 1
    return out


def rank_z(a):
    """Rank over the first axis (ties averaged), centred, unit length: a.T @ b is then Spearman's rho."""
    r = _ranks(np.asarray(a, np.float64))
    r -= r.mean(0)
    s = np.sqrt((r ** 2).sum(0))
    return r / np.where(s > 0, s, 1)


def hemisphere_rsa(D, draw, reading, pairs=None, words="half"):
    """Split-half correlations between and within hemispheres (M6), per participant.
    cross: condition x hemifield x participant x contralateral time x ipsilateral time;
    contra, ipsi: condition x hemifield x participant x time, odd against even half of one cluster.
    words: 'half' for 48 drawn repeats of each word (Methods), 'halfall' for all 96 (code, draw 0 only)."""
    pairs = np.arange(630) if pairs is None else np.flatnonzero(pairs)
    cnt, tot = D[words + "_" + reading][:, draw], D[words + "_n_" + reading][:, draw]
    ns = len(cnt)
    cross = np.zeros((2, 2, ns, 900, 900), np.float32)
    con, ips = np.zeros((2, 2, ns, 900)), np.zeros((2, 2, ns, 900))
    for s in range(ns):
        for c in range(2):
            for v in range(2):
                hc, hi = 1 - v, v        # LVF (v = 0): contralateral is the right cluster (1)
                z = [[rank_z(cnt[s, c, v, h, q][pairs] / tot[s, c, v, h, q][pairs, None]) for q in range(2)]
                     for h in range(2)]
                cross[c, v, s] = (z[hc][0].T @ z[hi][1] + z[hc][1].T @ z[hi][0]) / 2
                con[c, v, s] = (z[hc][0] * z[hc][1]).sum(0)
                ips[c, v, s] = (z[hi][0] * z[hi][1]).sum(0)
    return cross, con, ips


def delay_difference(cross, scope):
    """Mean correlation along the diagonal at each delay of 1 to 100 ms, contralateral earlier minus
    ipsilateral earlier (participants x delays). scope a: both times in 0 to 500 ms; b: contralateral time in
    0 to 500 ms, ipsilateral time wherever the delay puts it."""
    i0 = int(np.flatnonzero(TIMES == 0)[0])
    out = np.empty((cross.shape[0], 100))
    for d in range(1, 101):
        if scope == "a":
            t = np.arange(i0, i0 + 501 - d)
            pos, neg = cross[:, t, t + d], cross[:, t + d, t]
        else:
            t = np.arange(i0, i0 + 501)
            pos, neg = cross[:, t, t + d], cross[:, t, t - d]
        out[:, d - 1] = pos.mean(1) - neg.mean(1)
    return out


def commonality(Y, x1, x2, perm, nperm, rng):
    """Unique and common variance (R2) of two predictors for each column of Y (pairs x series), averaged over the
    last axis when Y is pairs x time x participants. Returns observed (3 x time: unique 1, unique 2, common),
    the maximum over permutations and their mean, which is the R2 expected from noise. perm 'labels' permutes the
    stimuli of the RDM, 'cells' its 630 cells."""
    Y = Y.reshape(630, 900, -1).astype(np.float64)
    Y = Y - Y.mean(0)
    Y /= np.sqrt((Y ** 2).sum(0))
    z = lambda x: (x - x.mean()) / np.sqrt(((x - x.mean()) ** 2).sum())
    x1, x2 = z(x1), z(x2)
    rho = x1 @ x2
    index = np.zeros((36, 36), int)
    index[PAIRS[:, 0], PAIRS[:, 1]] = index[PAIRS[:, 1], PAIRS[:, 0]] = np.arange(630)
    orders = [np.arange(630)]
    for _ in range(nperm):
        if perm == "labels":
            p = rng.permutation(36)
            orders.append(index[p[PAIRS[:, 0]], p[PAIRS[:, 1]]])
        else:
            orders.append(rng.permutation(630))
    orders = np.array(orders)
    X1, X2 = x1[orders].astype(np.float32), x2[orders].astype(np.float32)   # permuting the models is permuting Y
    est = np.zeros((3, nperm + 1, 900))
    for s in range(Y.shape[2]):
        y = Y[:, :, s].astype(np.float32)
        a, b = X1 @ y, X2 @ y
        both = (a * a + b * b - 2 * rho * a * b) / (1 - rho ** 2)
        est += np.stack([both - b * b, both - a * a, a * a + b * b - both])
    est /= Y.shape[2]
    return est[:, 0], est[:, 1:].max(1), est[:, 1:].mean(1)
