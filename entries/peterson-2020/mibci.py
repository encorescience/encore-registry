"""Loading and measures for OpenNeuro ds003810 (Peterson et al. 2020, doi:10.1016/j.heliyon.2020.e03425).

Where each parameter comes from. M1 to M7 and O1 to O7 are the method notes in the opening comment
of claims/peterson-2020.yaml, which cite the paper, the code it links (C1, vpeterson/MI-OpenBCI at
57b4c04), the RCSP toolbox (C2) and the first author's GSDA code (C3, vpeterson/gsda at ff7c693).

- Trials, 4-s epochs, 1 to 40 Hz zero-phase filter on each continuous run: M1 to M3.
- 8 to 30 Hz 5th order Butterworth, 3 pairs of CSP filters: M4, O2 (a). Three filters in all, the
  other sense of "The number of spatial filters in CSP was set to 3" (MI detection performance,
  paragraph 3), is run as a variant under three choices of which three (cv_csp, assumed choices).
- 17 sub-bands of 4 Hz, one pair each, window 0.5 to 2.5 s: M5. Five 2-s windows: M6.
- 5th order means butter(5, [low, high]), the call C1 makes in ExtractTrialsMI.m.
- A 2-s window holds 251 samples, both ends included, as C1 cuts its epochs (M3).
- The 0-based first sample of an epoch is round(onset x 125). The 4-s epochs the authors released
  (Database-MIOpenBCI) start at the same sample in most trials and one sample away in some whose cue
  falls near the middle between two samples; the notebook counts them.
- Filter padding at segment edges is scipy's default, a standard choice.
- EMG: the criterion of emg-one-subject-excluded, from the paper's section on corrupted trials and
  C1's EMG code, each cited at the function.
- GSDA: C3's gslda.m, BestBeta.m, larsen.m, kld.m and Example_sda_gsda.m, ported below (O5).
"""

import hashlib
import io
import json
import os
import re
import time
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor

for _name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_name, "1")  # many small fits, run in parallel over folds by numba

import numba as nb
import numpy as np
import scipy.io
from scipy.signal import butter, filtfilt, iircomb, sosfilt, sosfiltfilt

DATASET = "ds003810"
VERSION = "2.0.2"
DOI = "10.18112/openneuro.ds003810.v2.0.2"
FS = 125
# Order of GenerateData.m (C1): the paper's Subject 1 is sub-02, Subject 2 sub-03, Subject 9 sub-10.
SUBJECTS = ["02", "03", "04", "05", "06", "07", "08", "09", "10", "12"]
MI, REST = "OVTK_GDF_Right", "OVTK_GDF_Tongue"  # codes 770 and 772 of C1 (named so in Code/Demo_datause.ipynb of the dataset)
WINDOWS = [0.0, 0.5, 1.0, 1.5, 2.0]
SINGLE = 1  # index in WINDOWS of the 0.5 to 2.5 s window
BANDS = [(low, low + 4) for low in range(4, 37, 2)]
O1 = [("cut, then filter", "zero-phase"), ("cut, then filter", "forward"),
      ("filter, then cut", "zero-phase"), ("filter, then cut", "forward")]


def seed(claim, extra=0):
    """The generator seed the protocol fixes for a claim."""
    return zlib.crc32(f"peterson-2020/{claim}".encode()) + extra


# ---------------------------------------------------------------- loading

def fetch(url, tries=4):
    for attempt in range(tries):
        try:
            request = urllib.request.Request(url, headers={"user-agent": "python"})
            with urllib.request.urlopen(request, timeout=120) as response:
                return response.read()
        except OSError:
            if attempt == tries - 1:
                raise
            time.sleep(3 * (attempt + 1))


def list_files():
    """Files of the pinned snapshot, by name, from OpenNeuro's GraphQL API."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, VERSION))
    request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                     {"content-type": "application/json", "user-agent": "python"})
    with urllib.request.urlopen(request, timeout=120) as response:
        files = json.load(response)["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files}


def read_edf(raw):
    """Signals, annotations and header of an EDF+ file held in memory."""
    n_signals, n_records = int(raw[252:256]), int(raw[236:244])
    record_s, header_bytes = float(raw[244:252]), int(raw[184:192])
    head, pos, fields = raw[256:header_bytes], 0, {}
    for name, width in [("label", 16), ("transducer", 80), ("unit", 8), ("pmin", 8), ("pmax", 8),
                        ("dmin", 8), ("dmax", 8), ("prefilter", 80), ("samples", 8)]:
        fields[name] = [head[pos + i * width:pos + (i + 1) * width].decode("latin1").strip() for i in range(n_signals)]
        pos += n_signals * width
    per = np.array(fields["samples"], int)
    values = np.frombuffer(raw[header_bytes:], "<i2")[:n_records * per.sum()].reshape(n_records, per.sum())
    edges = np.r_[0, np.cumsum(per)]
    signals, events = [], []
    for i, label in enumerate(fields["label"]):
        block = values[:, edges[i]:edges[i + 1]]
        if label == "EDF Annotations":
            for text in block.tobytes().split(b"\x00"):
                match = re.match(rb"([+-][\d.]+)(?:\x15[\d.]+)?\x14(.+)\x14$", text, re.S)
                if match:
                    events += [(float(match[1]), name.decode()) for name in match[2].split(b"\x14")]
        else:
            pmin, pmax, dmin, dmax = (float(fields[k][i]) for k in ("pmin", "pmax", "dmin", "dmax"))
            signals.append((block.ravel() - dmin) * (pmax - pmin) / (dmax - dmin) + pmin)
    keep = [i for i, label in enumerate(fields["label"]) if label != "EDF Annotations"]
    return {"x": np.array(signals), "events": sorted(events), "channels": [fields["label"][i] for i in keep],
            "fs": per[keep[0]] / record_s, "start": raw[168:184].decode(),
            "units": sorted({fields["unit"][i] for i in keep}),
            "prefilter": sorted({fields["prefilter"][i] for i in keep})}


def load_recordings(files):
    """Every EDF of the snapshot, keyed by (subject, run), each checked against the MD5 in its id."""
    names = sorted(n for n in files if n.endswith("_eeg.edf"))

    def load(name):
        raw = fetch(files[name]["urls"][0])
        if hashlib.md5(raw).hexdigest() not in files[name]["id"]:
            raise ValueError(f"checksum of {name} differs")
        subject, run = re.search(r"sub-(\d+)_.*run-(\d)", name).groups()
        return (subject, int(run)), read_edf(raw)

    with ThreadPoolExecutor(6) as pool:
        return dict(pool.map(load, names))


def cues(recording):
    """Onsets (s) of the task period and labels, 1 for imagery and 0 for rest (M1)."""
    found = [(t, int(name == MI)) for t, name in recording["events"] if name in (MI, REST)]
    return np.array([t for t, _ in found]), np.array([label for _, label in found])


def clean(x):
    """The 1 to 40 Hz backward-forward 5th order Butterworth filter of M2."""
    return sosfiltfilt(butter(5, [1, 40], "bandpass", fs=FS, output="sos"), x, axis=-1)


def epochs(recordings, subject, noisy=False):
    """4-s epochs (trials x channels x 501) of RUN1 to RUN4 and their labels (M3)."""
    xs, ys = [], []
    for run in range(1, 5):
        recording = recordings[subject, run]
        x = recording["x"] if noisy else clean(recording["x"])
        onsets, labels = cues(recording)
        starts = np.round(onsets * FS).astype(int)
        xs.append(np.stack([x[:, i:i + 4 * FS + 1] for i in starts]))
        ys.append(labels)
    return np.concatenate(xs), np.concatenate(ys)


# ---------------------------------------------------------------- covariances per band and window

def covariances(x, low, high, starts, reading):
    """Trace-normalised covariance (for CSP) and variance matrix (for features), per window and trial."""
    order, phase = O1[reading]
    sos = butter(5, [low, high], "bandpass", fs=FS, output="sos")
    apply = (lambda z: sosfiltfilt(sos, z, axis=-1)) if phase == "zero-phase" else (lambda z: sosfilt(sos, z, axis=-1))
    whole = apply(x) if order == "filter, then cut" else None
    norm, var = [], []
    for start in starts:
        i = int(np.floor(start * FS + 0.5))
        z = whole[..., i:i + 2 * FS + 1] if whole is not None else apply(x[..., i:i + 2 * FS + 1])
        c = z @ z.transpose(0, 2, 1)
        norm.append(c / np.trace(c, axis1=1, axis2=2)[:, None, None])
        d = z - z.mean(-1, keepdims=True)
        var.append(d @ d.transpose(0, 2, 1) / (z.shape[-1] - 1))
    return np.stack(norm), np.stack(var)


def prepare(x, reading, filter_bank=True):
    """Covariances for CSP (8 to 30 Hz) and, window by window, for the 17 sub-bands."""
    out = {"csp": covariances(x, 8, 30, [WINDOWS[SINGLE]], reading)}
    if filter_bank:
        parts = [covariances(x, low, high, WINDOWS, reading) for low, high in BANDS]
        # order: window, then band, so that the single window is one contiguous block
        out["bank"] = tuple(np.stack([p[k] for p in parts], axis=1).reshape(-1, *parts[0][k].shape[1:]).copy()
                            for k in (0, 1))
    return out


def folds(y, rng, stratified):
    """Fold number of each trial for 10 repetitions of 10 folds (O6), repetitions x trials."""
    out = np.empty((10, len(y)), np.int64)
    for rep in range(10):
        if stratified:
            order = np.concatenate([rng.permutation(np.flatnonzero(y == c)) for c in (1, 0)])
        else:
            order = rng.permutation(len(y))
        out[rep, order] = np.arange(len(y)) % 10
    return out


# ---------------------------------------------------------------- CSP

@nb.njit(cache=True)
def csp(norm, y, train):
    """learnCSP.m (C2): class means of normalised covariances, whitening, eigendecomposition.
    Rows of the result are filters, first those with the largest imagery variance."""
    p = norm.shape[1]
    c1, c0 = np.zeros((p, p)), np.zeros((p, p))
    n1 = n0 = 0
    for t in range(len(y)):
        if train[t]:
            if y[t] == 1:
                c1 += norm[t]
                n1 += 1
            else:
                c0 += norm[t]
                n0 += 1
    c1 /= n1
    c0 /= n0
    values, vectors = np.linalg.eigh(c1 + c0)
    white = (vectors / np.sqrt(values)).T.copy()
    lam, u = np.linalg.eigh(white @ c1 @ white.T)
    return (u.T.copy() @ white)[::-1].copy(), lam[::-1].copy()


@nb.njit(cache=True, fastmath={"reassoc", "contract", "nsz"})  # lets loops vectorise
def projected_variance(w, var):
    """Variance of each trial projected on each filter, trials x filters."""
    trials, p = var.shape[0], w.shape[1]
    out = np.empty((trials, w.shape[0]))
    for f in range(w.shape[0]):
        a = w[f]
        for t in range(trials):
            total = 0.0
            for i in range(p):
                row, s = var[t, i], 0.0
                for j in range(p):
                    s += row[j] * a[j]
                total += s * a[i]
            out[t, f] = total
    return out


@nb.njit(cache=True)
def lda_weights(f, y, train):
    """LDA_Train.m (C2): mean of the two class covariances, equal priors."""
    k = f.shape[1]
    mu, cov, n = np.zeros((2, k)), np.zeros((2, k, k)), np.zeros(2)
    for t in range(len(y)):
        if train[t]:
            mu[y[t]] += f[t]
            n[y[t]] += 1
    mu[0] /= n[0]
    mu[1] /= n[1]
    for t in range(len(y)):
        if train[t]:
            d = f[t] - mu[y[t]]
            cov[y[t]] += np.outer(d, d)
    pooled = (cov[0] / (n[0] - 1) + cov[1] / (n[1] - 1)) / 2
    scale = np.sqrt(np.diag(pooled))
    w = np.linalg.solve(pooled / np.outer(scale, scale), (mu[1] - mu[0]) / scale) / scale
    return w, np.dot(w, (mu[0] + mu[1]) / 2)


# ---------------------------------------------------------------- GSDA (C3)

@nb.njit(cache=True)
def symmetric_kld(a, b, bins=100):
    """kld.m and compare.m: histograms over the joint range, bins empty in either class dropped."""
    low, high = min(a.min(), b.min()), max(a.max(), b.max())
    p, q = np.zeros(bins), np.zeros(bins)
    for v in a:
        p[min(int((v - low) / (high - low) * bins), bins - 1)] += 1
    for v in b:
        q[min(int((v - low) / (high - low) * bins), bins - 1)] += 1
    good = (p > 0) & (q > 0)
    if not good.any():
        return 0.0
    p, q = p[good] / p[good].sum(), q[good] / q[good].sum()
    return max(0.0, np.sum((p - q) * np.log(p / q)) / 2)


@nb.njit(cache=True)
def anisotropy(f1, f0):
    """D1 and D2 of Example_sda_gsda.m, as vectors of their diagonals."""
    k = f1.shape[1]
    eps = 2.220446049250313e-16
    kl = np.array([symmetric_kld(f1[:, j], f0[:, j]) for j in range(k)]) + eps
    omega = np.exp(np.mean(np.log(kl))) / kl
    alpha = (omega.max() - omega) / (omega.max() - omega.min())
    return (1 - alpha) + alpha * omega, omega


@nb.njit(cache=True, fastmath={"reassoc", "contract", "nsz"})  # lets loops vectorise
def best_beta(gram, xty, yy, d1, d2, deltas, stop):
    """BestBeta.m over larsen.m, on Gram matrices. Returns the coefficients with the smallest residual
    over the l2 weights and the steps of each LARS-EN path. stop > 0 bounds the l1 norm, stop < 0 is
    minus the number of nonzero coefficients."""
    p = len(xty)
    best, best_res = np.zeros(p), np.inf
    for delta in deltas:
        g = gram / np.outer(d1, d1)
        for j in range(p):
            g[j, j] += delta * d2[j] / d1[j] ** 2
        c0 = xty / d1
        b, gb = np.zeros(p), np.zeros(p)
        active = np.empty(p, np.int64)
        is_active = np.zeros(p, np.bool_)
        chol = np.zeros((p, p))  # lower factor of g[active][:, active]
        k, step, dropped, finished = 0, 1, False, False
        while k < p and not finished and step < 8 * p:
            c = c0 - gb
            cmax, best_j = -1.0, -1
            for j in range(p):
                if not is_active[j] and abs(c[j]) > cmax:
                    cmax, best_j = abs(c[j]), j
            if not dropped:
                for i in range(k):
                    s = g[best_j, active[i]]
                    for m in range(i):
                        s -= chol[k, m] * chol[i, m]
                    chol[k, i] = s / chol[i, i]
                s = g[best_j, best_j]
                for m in range(k):
                    s -= chol[k, m] ** 2
                chol[k, k] = np.sqrt(max(s, 1e-300))
                active[k] = best_j
                is_active[best_j] = True
                k += 1
            else:
                dropped = False
            # least squares on the active set
            z = np.empty(k)
            for i in range(k):
                s = c0[active[i]]
                for m in range(i):
                    s -= chol[i, m] * z[m]
                z[i] = s / chol[i, i]
            for i in range(k - 1, -1, -1):
                s = z[i]
                for m in range(i + 1, k):
                    s -= chol[m, i] * z[m]
                z[i] = s / chol[i, i]
            g_ols = np.zeros(p)
            for i in range(k):
                row, coef = g[active[i]], z[i]
                for j in range(p):
                    g_ols[j] += coef * row[j]
            drop_gamma, drop_i = np.inf, -1
            for i in range(k - 1):
                old = b[active[i]]
                if old != z[i]:
                    ratio = old / (old - z[i])
                    if 0 < ratio < drop_gamma:
                        drop_gamma, drop_i = ratio, i
            gamma = 1.0
            if k < p:
                gamma = np.inf
                for j in range(p):
                    if not is_active[j]:
                        cd = g_ols[j] - gb[j]
                        for v in ((c[j] - cmax) / (cd - cmax), (c[j] + cmax) / (cd + cmax)):
                            if 0 < v < gamma:
                                gamma = v
                if gamma == np.inf:
                    break
            if drop_gamma < gamma:
                dropped, gamma = True, drop_gamma
            b_old, gb_old = b.copy(), gb.copy()
            for i in range(k):
                b[active[i]] += gamma * (z[i] - b[active[i]])
            gb += gamma * (g_ols - gb)
            step += 1
            if stop > 0:
                t2 = np.abs(b).sum()
                if t2 >= stop:
                    t1 = np.abs(b_old).sum()
                    s = (stop - t1) / (t2 - t1)
                    b, gb = b_old + s * (b - b_old), gb_old + s * (gb - gb_old)
                    finished = True
            # residual of the back-transformed, rescaled solution on the original data
            beta = b / d1
            fit2 = np.dot(b, gb) - delta * np.sum(d2 * beta ** 2)
            res = yy - 2 * (1 + delta) * np.dot(beta, xty) + (1 + delta) ** 2 * fit2
            if res < best_res:
                best_res, best = res, (1 + delta) * beta
            if dropped:
                j = active[drop_i]
                b[j] = 0.0
                is_active[j] = False
                for i in range(drop_i, k - 1):
                    active[i] = active[i + 1]
                k -= 1
                for r in range(drop_i, k):  # refactor from the removed row on
                    for i in range(r + 1):
                        s = g[active[r], active[i]]
                        for m in range(i):
                            s -= chol[r, m] * chol[i, m]
                        chol[r, i] = np.sqrt(max(s, 1e-300)) if i == r else s / chol[i, i]
            if stop < 0 and k >= -stop:
                finished = True
    return best


@nb.njit(cache=True)
def gsda(f, y, train, setting):
    """Coefficients for features centred and scaled to unit length on the training trials, and the
    decision value of every trial (positive for imagery). setting 0 is O5 (a), 1 is O5 (b).
    With two classes the optimal scores of gslda.m are fixed after its first pass at
    (sqrt(n0/n1), -sqrt(n1/n0)), so one call of BestBeta gives the converged solution. The LDA on the
    projection is BasicLDA.m (C3): pooled covariance divided by the number of trials, and priors
    from the class counts."""
    k = f.shape[1]
    tr = np.flatnonzero(train)
    mean, length = np.empty(k), np.empty(k)
    for j in range(k):
        col = f[tr, j]
        mean[j] = col.mean()
        length[j] = np.sqrt(np.sum((col - mean[j]) ** 2))
    x = (f - mean) / length
    xt = x[tr]
    yt = y[tr]
    n1, n0 = float(np.sum(yt == 1)), float(np.sum(yt == 0))
    target = np.where(yt == 1, np.sqrt(n0 / n1), -np.sqrt(n1 / n0))
    d1, d2 = anisotropy(xt[yt == 1], xt[yt == 0])
    if setting == 0:
        deltas, stop = 10.0 ** np.linspace(0, -6, 10), int(np.floor(0.2 * k + 0.5))
    else:
        deltas, stop = np.array([1e-6]), -int(np.ceil(k / 2))
    beta = best_beta(xt.T @ xt, xt.T @ target, np.sum(target ** 2), d1, d2, deltas, stop)
    score = x @ beta
    s1, s0 = score[tr][yt == 1], score[tr][yt == 0]
    m1, m0 = s1.mean(), s0.mean()
    pooled = (np.sum((s1 - m1) ** 2) + np.sum((s0 - m0) ** 2)) / (n1 + n0)
    return beta, (score - (m1 + m0) / 2) * (m1 - m0) / pooled + np.log(n1 / n0)


# ---------------------------------------------------------------- cross-validation

@nb.njit(cache=True)
def kept_filters(lam, choice):
    """Which CSP filters give the features, from the eigenvalues in descending order (see cv_csp)."""
    order = np.arange(len(lam))
    if choice == 0:
        return np.concatenate((order[:3], order[-3:]))
    if choice < 3:
        return np.concatenate((order[:3 - choice], order[-choice:]))
    return np.argsort(-np.abs(lam - 0.5))[:3]


@nb.njit(parallel=True, cache=True)
def cv_csp(norm, var, y, fold, filters_on_all=False, choice=0):
    """Accuracy per repetition and fold for CSP and LDA, for both features of O3 (variance, log
    variance). choice 0 is 3 pairs of filters, O2 (a). The others are three filters in all: 1 is two
    from the imagery end and one from the rest end, 2 is one and two, 3 is the three whose eigenvalue
    is furthest from 0.5. filters_on_all learns the filters on all trials, test trials included,
    which is not cross-validation of the whole pipeline and serves only as a diagnostic."""
    acc = np.empty((2, 10, 10))
    for job in nb.prange(100):
        rep, k = job // 10, job % 10
        train = fold[rep] != k
        w, lam = csp(norm, y, train | filters_on_all)
        v = projected_variance(w[kept_filters(lam, choice)], var)
        for o3 in range(2):
            f = np.log(v) if o3 else v
            weights, bias = lda_weights(f, y, train)
            right = ((f @ weights > bias) == (y == 1)) & ~train
            acc[o3, rep, k] = right.sum() / (~train).sum()
    return acc


@nb.njit(cache=True)
def bank_features(norm, var, y, train):
    """First and last CSP filter of every band and window: trials x (2 x blocks)."""
    blocks, trials = norm.shape[0], norm.shape[1]
    out = np.empty((trials, 2 * blocks))
    for b in range(blocks):
        w, _ = csp(norm[b], y, train)
        pair = np.stack((w[0], w[-1]))
        out[:, 2 * b:2 * b + 2] = projected_variance(pair, var[b])
    return out


@nb.njit(parallel=True, cache=True)
def cv_bank(norm, var, y, fold, n_bands, single, methods, o3s, o5s, filters_on_all=False):
    """Accuracy per method (0 PFBCSP, 1 PTFBCSP), O3, O5, repetition and fold. Entries not asked for
    are nan. filters_on_all as in cv_csp."""
    acc = np.full((2, 2, 2, 10, 10), np.nan)
    for job in nb.prange(100):
        rep, k = job // 10, job % 10
        train = fold[rep] != k
        first, last = single * n_bands, (single + 1) * n_bands
        many = (methods == 1).any()
        v = bank_features(norm if many else norm[first:last], var if many else var[first:last], y,
                          train | filters_on_all)
        for method in methods:
            part = v[:, 2 * first:2 * last] if (many and method == 0) else v
            for o3 in o3s:
                f = np.log(part) if o3 else part.copy()
                for o5 in o5s:
                    _, score = gsda(f, y, train, o5)
                    right = ((score > 0) == (y == 1)) & ~train
                    acc[method, o3, o5, rep, k] = right.sum() / (~train).sum()
    return acc


# ---------------------------------------------------------------- Figure 8 and Figure 10

@nb.njit(parallel=True, cache=True)
def held_out_variances(norm, var, y, fold):
    """Variance of the held-out trials on the two filters of each end: repetition x trial x filter.
    Filters 0 and 1 are the last two (largest rest variance in training), 2 and 3 the first two."""
    out = np.empty((10, len(y), 4))
    for job in nb.prange(100):
        rep, k = job // 10, job % 10
        test = np.flatnonzero(fold[rep] == k)
        w, _ = csp(norm, y, fold[rep] != k)
        p = w.shape[0]
        out[rep][test] = projected_variance(w[np.array([p - 1, p - 2, 0, 1])], var[test])
    return out


def top_maps(prepared, y, train, multiple=True, n_bands=len(BANDS)):
    """Most significant filter and pattern of each method on one training set (Figure 10).
    Patterns are the columns of the transposed inverse of the filter matrix (MI detection
    performance, paragraph 1). Returns {(method, O3, choice): (filter, pattern, block)}."""
    out = {}
    norm, var = prepared["csp"][0][0], prepared["csp"][1][0]
    w, lam = csp(norm, y, train)
    patterns = np.linalg.inv(w)
    keep = np.array([0, 1, 2, -3, -2, -1])
    top = int(np.argmax(np.abs(lam - 0.5)))
    v = projected_variance(w[keep], var)
    for o3 in (0, 1):
        out["CSP", o3, "eigenvalue"] = (w[top], patterns[:, top], -1)
        f = np.log(v) if o3 else v
        f = f / f[train].std(0, ddof=1)
        i = keep[int(np.argmax(np.abs(lda_weights(f, y, train)[0])))]
        out["CSP", o3, "LDA weight"] = (w[i], patterns[:, i], -1)
    norm, var = prepared["bank"]
    single = slice(SINGLE * n_bands, (SINGLE + 1) * n_bands)
    for method, blocks in (("PFBCSP", single), ("PTFBCSP", slice(None)))[:2 if multiple else 1]:
        v = bank_features(norm[blocks], var[blocks], y, train)
        for o3 in (0, 1):
            for o5 in (0, 1):
                beta, _ = gsda(np.log(v) if o3 else v, y, train, o5)
                j = int(np.argmax(np.abs(beta)))
                w, _ = csp(norm[blocks][j // 2], y, train)
                i = 0 if j % 2 == 0 else -1
                out[method, o3, "GSDA " + "ab"[o5]] = (w[i], np.linalg.inv(w)[:, i], j // 2)
    return out


# ---------------------------------------------------------------- outside inputs

C1 = "https://raw.githubusercontent.com/vpeterson/MI-OpenBCI/57b4c04fd9f3d02bac85380cd86ddbad74973000/"
RELEASED = ("https://raw.githubusercontent.com/NiCALab-IMAL/Database-MIOpenBCI/"
            "d3367b617bbc5b15aba87d8e9ac1d61397c59cfe/")
FS_EMG = 200


def load_emg(subjects):
    """The two EMG channels of RUN0 to RUN4 from the "EMG Data" folder of C1, keyed by (subject, run)."""
    def load(key):
        raw = fetch(f"{C1}EMG%20Data/S{key[0]}/OpenBCI-RAW-S{key[0]}_S1R{key[1]}.txt")
        lines = [line for line in raw.split(b"\n") if line.strip() and not line.startswith(b"%")]
        return key, np.array([line.split(b",")[1:3] for line in lines], dtype=float)

    with ThreadPoolExecutor(6) as pool:
        return dict(pool.map(load, [(s, r) for s in subjects for r in range(5)]))


def emg_filtered(x):
    """50 Hz comb notch (Q 35) and 5th order 10 Hz high-pass, both zero phase (filterRawEMG.m, C1)."""
    b, a = iircomb(50, 35, ftype="notch", fs=FS_EMG)
    return sosfiltfilt(butter(5, 10, "highpass", fs=FS_EMG, output="sos"), filtfilt(b, a, x, axis=0), axis=0)


def emg_envelope(x, order=3):
    """Mean removed, rectified, 40 Hz zero-phase low-pass (order 3 in the paper, 4 in EnvelopeEMG.m)."""
    return sosfiltfilt(butter(order, 40, "lowpass", fs=FS_EMG, output="sos"), np.abs(x - x.mean(0)), axis=0)


def emg_limit(run0, order=3, start=10.2):
    """5 x the SD of the envelope of a 0.25-s rest segment of RUN0, cut before the envelope is computed."""
    i = int(round(start * FS_EMG))
    return 5 * emg_envelope(emg_filtered(run0)[i:i + 50], order).std(0, ddof=1)


def grasp_contrast(envelope, onsets, labels, lags):
    """How much more EMG there is in the 4 s after imagery cues (grasps in RUN0) than after rest cues, when
    the cues are moved by each lag in seconds. In SD of the log envelope, averaged over the two channels;
    nan where fewer than 4 trials of either kind lie inside the recording."""
    z = np.log(np.clip(envelope, 1e-3, None))
    total = np.vstack([np.zeros(2), np.cumsum((z - z.mean(0)) / z.std(0), axis=0)])
    n, out = 4 * FS_EMG, np.full(len(lags), np.nan)
    for i, lag in enumerate(lags):
        a = np.round((onsets + lag) * FS_EMG).astype(int)
        ok = (a >= 0) & (a + n < len(total))
        if min((ok & (labels == 1)).sum(), (ok & (labels == 0)).sum()) >= 4:
            level = np.full(len(a), np.nan)
            level[ok] = ((total[a[ok] + n] - total[a[ok]]) / n).mean(1)
            out[i] = np.nanmean(level[labels == 1]) - np.nanmean(level[labels == 0])
    return out


def active_windows(envelope, limit, onsets, before=0.5, length=5.0):
    """Active 0.05-s windows per trial and channel; trials that run past an end are nan."""
    n = int(round(length * FS_EMG))
    out = np.full((len(onsets), 2), np.nan)
    for t, onset in enumerate(onsets):
        i = int(round((onset - before) * FS_EMG))
        if 0 <= i and i + n <= len(envelope):
            out[t] = (envelope[i:i + n].reshape(-1, 10, 2).mean(1) > limit).sum(0)
    return out


def released_epochs(subject):
    """The epochs and labels (1 imagery, 0 rest) the authors released for a subject (Database-MIOpenBCI)."""
    content = scipy.io.loadmat(io.BytesIO(fetch(f"{RELEASED}S{subject}.mat")))
    name = [k for k in content if not k.startswith("_")][0]
    data = content[name]
    while data.dtype == object:
        data = data[0, 0]

    def field(key):
        value = data[key]
        while value.dtype == object:
            value = value[0, 0]
        return value
    return name, field("x").transpose(2, 1, 0), (field("y").ravel() == 1).astype(int)


def match_released(x, released):
    """Per trial, the largest absolute difference from the released epoch over all channels and samples, and the
    same after moving one of the two by one sample where that fits better."""
    here = np.abs(x - released).max((1, 2))
    moved = np.minimum(np.abs(x[..., 1:] - released[..., :-1]).max((1, 2)), np.abs(x[..., :-1] - released[..., 1:]).max((1, 2)))
    return here, np.minimum(here, moved)


def search(url, titles):
    """Titles a public search returns, or the error, printed as such, when it fails."""
    try:
        return titles(json.loads(fetch(url)))
    except (OSError, ValueError, KeyError) as error:
        return f"SEARCH FAILED: {error}"


def search_all(url, read, tries=5):
    """A public search as text, one record a line. `read` gives the stated total and the records of the answer.

    An answer can hold fewer records than the total it states (DataCite did, on one run), so such a search is
    repeated and the fullest answer kept. The first line says how many of the total are listed.
    """
    best = None
    for attempt in range(tries):
        found = search(url, read)
        if not isinstance(found, str) and (best is None or len(found[1]) > len(best[1])):
            best = found
        if best is not None and len(best[1]) >= best[0]:
            break
        time.sleep(2 * (attempt + 1))
    if best is None:
        return found
    total, records = best
    return "\n   ".join([f"total {total}, listed {len(records)}" + ("" if len(records) >= total else ", INCOMPLETE")] + records)
