"""Loading and measures for the attempt on Chehade et al. (2026), DANDI:002042.

Data sources
------------
DANDI:002042, version ``DANDI_VERSION``, holds the raw one-photon videos
(OnePhotonSeries) of the sessions, with subject metadata. It holds no cell
traces, cell labels or reach times. These are in the paper's own Zenodo
deposit, record ``ZENODO_RECORD`` (the version the paper's Key Resource Table
cites), which this module streams: CNMF-E raw traces (one csv per mouse and
age), cell lists with green and red channel status, reach-peak timestamps and
the mouse table.

Where each parameter comes from is said where it is defined:
"claims" is the claims file's criterion or opening comment (which cite the
paper or its code), "paper" a passage of the paper (Methods), "assumption" a
choice the paper leaves open, "standard" a detail that cannot change a result.
"""

import io
import re
import zipfile

import fsspec
import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy import ndimage

DANDISET = "002042"
DANDI_VERSION = "0.261028.2212"
ZENODO_RECORD = "20213678"
ZENODO_FILES = f"https://zenodo.org/api/records/{ZENODO_RECORD}/files/{{}}/content"
AGES = [14, 16, 18, 20]
FS = 20.0  # Hz, paper (Methods, "recorded continuously at 20 Hz"); checked against the time column


# ---------------------------------------------------------------- Zenodo

def zenodo_record():
    """The record's metadata, with each file's key, size and md5."""
    return requests.get(f"https://zenodo.org/api/records/{ZENODO_RECORD}", timeout=60).json()


def _open(key):
    url = ZENODO_FILES.format(key.replace(" ", "%20"))
    return fsspec.open(url, block_size=2**20).open()


def _zip(key):
    return zipfile.ZipFile(io.BytesIO(_open(key).read()))


def _session_key(name):
    m = re.search(r"(\d+)w_ncb(\d+)", name)
    return int(m.group(1)), f"ncb{m.group(2)}"


def load_mice():
    """Mouse table: mouse id (lower case, ncbNNNN), group, cell type, availability by age."""
    df = pd.read_excel(io.BytesIO(_open("Mouse information.xlsx").read()))
    df["mouse"] = df["MouseID"].str.lower().str.replace("ncb-", "ncb", regex=False)
    df = df.rename(columns={"Group": "group", "Co-labeled cells": "celltype"})
    return df


def load_reaches():
    """Reach-peak (grasp onset) times in seconds, per (age, mouse)."""
    zf = _zip("Timestamped reach endpoint.zip")
    out = {}
    for n in zf.namelist():
        if n.endswith(".csv"):
            txt = zf.read(n).decode("latin1").split()
            out[_session_key(n)] = np.array([float(x) for x in txt if x.strip()])
    return out


def load_cell_lists():
    """Cell list per (age, mouse): Name, Status (green channel), Red (tdTomato, 1 or 0)."""
    zf = _zip("Cell properties.zip")
    out = {}
    for n in zf.namelist():
        if n.endswith(".csv"):
            df = pd.read_csv(io.BytesIO(zf.read(n)))
            df.columns = [c.strip() for c in df.columns]
            out[_session_key(n)] = df
    return out


CHUNK = 8 * 2**20
N_CONN = 16  # Zenodo serves about 1 MB/s per connection; ranges are fetched in parallel (standard)


def _range(url, a, b):
    for attempt in range(5):
        try:
            r = requests.get(url, headers={"Range": f"bytes={a}-{b - 1}"}, timeout=300)
            if r.status_code == 206 and len(r.content) == b - a:
                return r.content
        except requests.RequestException:
            pass
    raise IOError(f"range {a}-{b} of {url} failed")


def _member_bytes(url, info, pool):
    """Bytes of one zip member, fetched by parallel range requests and inflated."""
    import zlib
    head = _range(url, info.header_offset, info.header_offset + 30)
    n, m = int.from_bytes(head[26:28], "little"), int.from_bytes(head[28:30], "little")
    a = info.header_offset + 30 + n + m
    b = a + info.compress_size
    parts = list(pool.map(lambda s: _range(url, s, min(s + CHUNK, b)), range(a, b, CHUNK)))
    raw = b"".join(parts)
    if info.compress_type == zipfile.ZIP_STORED:
        return raw
    return zlib.decompress(raw, -15)


def iter_traces(only=None):
    """Yield (age, mouse, time, names, status, traces) for each session's raw CNMF-E traces.

    traces is frames x cells, float32, every cell in the file; status is the
    accepted/rejected row under the cell names. One file is held at a time,
    while the next is fetched. ``only``: a set of (age, mouse) to read.
    """
    from concurrent.futures import ThreadPoolExecutor
    key = "Raw cell traces.zip"
    url = ZENODO_FILES.format(key.replace(" ", "%20"))
    zf = zipfile.ZipFile(_open(key))
    infos = [i for i in sorted(zf.infolist(), key=lambda i: i.filename) if i.filename.endswith(".csv")]
    if only is not None:
        infos = [i for i in infos if _session_key(i.filename) in only]
    with ThreadPoolExecutor(N_CONN) as pool, ThreadPoolExecutor(1) as ahead:
        nxt = ahead.submit(_member_bytes, url, infos[0], pool) if infos else None
        for k, info in enumerate(infos):
            data = nxt.result()
            nxt = ahead.submit(_member_bytes, url, infos[k + 1], pool) if k + 1 < len(infos) else None
            f = io.BytesIO(data)
            names = [c.strip() for c in f.readline().decode().split(",")][1:]
            status = [c.strip() for c in f.readline().decode().split(",")][1:]
            arr = pd.read_csv(f, header=None, engine="c").apply(pd.to_numeric, errors="coerce")
            arr = arr.to_numpy(np.float32)
            del data, f
            age, mouse = _session_key(info.filename)
            yield age, mouse, arr[:, 0].astype(float), names, np.array(status), arr[:, 1:]


# ---------------------------------------------------------------- DANDI

def dandi_assets():
    url = f"https://api.dandiarchive.org/api/dandisets/{DANDISET}/versions/{DANDI_VERSION}/assets/"
    out, params = [], {"page_size": 200}
    while url:
        r = requests.get(url, params=params, timeout=60).json()
        out += r["results"]
        url, params = r["next"], None
    return out


def dandi_session(asset):
    """Metadata and the OnePhotonSeries shape of one asset, read by streaming."""
    s3 = requests.head(
        f"https://api.dandiarchive.org/api/assets/{asset['asset_id']}/download/",
        allow_redirects=True, timeout=60).url
    with h5py.File(remfile.File(s3), "r") as f:
        g = f["general"]
        ops = f["acquisition/OnePhotonSeries"]
        dec = lambda d: d[()].decode() if isinstance(d[()], bytes) else str(d[()])
        return dict(
            path=asset["path"],
            subject=dec(g["subject/subject_id"]),
            age=dec(g["subject/age"]),
            genotype=dec(g["subject/genotype"]),
            celltype=dec(g["subject/description"]),
            session_id=dec(g["session_id"]),
            start=dec(f["session_start_time"]),
            n_frames=ops["data"].shape[0],
            frame_shape=ops["data"].shape[1:],
            rate=float(ops["starting_time"].attrs["rate"]),
        )


# ---------------------------------------------------------------- epochs

NONREACH_MIN = 30.0  # s, paper (Methods, Ca2+ events detection: "periods of at least 30 seconds")


def epochs(reach_times, t_end):
    """Non-reach epochs: gaps of at least 30 s without a reach, including the
    stretch before the first and after the last reach. Reach epochs: the rest.
    Returns two lists of (start, stop) in seconds."""
    r = np.sort(reach_times)
    edges = np.concatenate([[0.0], r, [t_end]])
    non = [(a, b) for a, b in zip(edges[:-1], edges[1:]) if b - a >= NONREACH_MIN]
    reach, cur = [], 0.0
    for a, b in non:
        if a > cur:
            reach.append((cur, a))
        cur = b
    if cur < t_end:
        reach.append((cur, t_end))
    return reach, non


def isolated(reach_times, gap=2.0):
    """First reach of each bout: not preceded by another reach within 2 s
    (paper, Methods, Peri-event Analysis)."""
    r = np.sort(reach_times)
    keep = np.ones(len(r), bool)
    keep[1:] = np.diff(r) >= gap
    return r[keep]


# ---------------------------------------------------------------- Ca2+ events

def noise_sd(x, lo=0.25, hi=0.5):
    """Noise SD from the power spectrum between lo and hi of the sampling rate,
    median method (paper, Methods: "median method for estimating pixel noise,
    with a minimum noise frequency of 0.25 and a maximum noise frequency of 0.5";
    implemented as CaImAn's get_noise_fft, which the IDEAS deconvolution is built on:
    assumption about the implementation)."""
    T = x.shape[0]
    ff = np.fft.rfftfreq(T)  # cycles per sample, 0 to 0.5
    ind = (ff > lo) & (ff <= hi)
    psd = (np.abs(np.fft.rfft(x - x.mean(0), axis=0)) ** 2) / T
    return np.sqrt(np.median(psd[ind] / 2, axis=0) * 2)


def baselines(tr):
    """Sliding median over 200 frames (centred), then a 5-frame sliding average, for every
    column of tr (paper, Methods, ref. 60)."""
    med = pd.DataFrame(tr.astype(float)).rolling(200, center=True, min_periods=1).median().to_numpy()
    return ndimage.uniform_filter1d(med, 5, axis=0)


def detect_events(trace, sd_mode="noise", base=None):
    """Ca2+ events in one trace (paper, Methods, Ca2+ events detection, ref. 60).

    Baseline: sliding median over 200 frames, smoothed by a 5-frame sliding
    average, subtracted. An event is a local maximum more than 2 SD above
    baseline, inside a run of at least 10 frames above 2 SD, at least 10 frames
    after the previous event. Which SD is open (claims, opening comment, does not
    say): ``noise``, the noise SD of the trace (the paper estimates it for the
    denoising), or ``trace``, the SD of the baseline-subtracted trace (the literal
    reading of "2 standard deviations (SD) from the baseline"). Both are run;
    where they disagree the literal reading is adopted (assumption). Denoising itself is not
    repeated: the IDEAS workflow is not available, so the raw CNMF-E trace is
    smoothed by the same 5-frame average (assumption).
    Returns peak indices and the AUC of each event (sum above baseline over its
    run, in trace units times seconds).
    """
    x = ndimage.uniform_filter1d(trace.astype(float), 5)
    if base is None:
        base = baselines(trace[:, None])[:, 0]
    d = x - base
    sd = noise_sd(trace) if sd_mode == "noise" else d.std()
    above = d > 2 * sd
    lab, n = ndimage.label(above)
    peaks, aucs = [], []
    last = -10**9
    if n:
        sl = ndimage.find_objects(lab)
        for s in sl:
            a, b = s[0].start, s[0].stop
            if b - a < 10:
                continue
            p = a + int(np.argmax(d[a:b]))
            if p - last < 10:
                continue
            peaks.append(p)
            aucs.append(d[a:b].sum() / FS)
            last = p
    return np.array(peaks, int), np.array(aucs)


def epoch_mask(t, spans):
    m = np.zeros(len(t), bool)
    for a, b in spans:
        m |= (t >= a) & (t < b)
    return m


def mad_keep(v, k=3.0):
    """Outlier removal by the median absolute deviation (paper, Methods); the
    cut-off is not given: k scaled MADs, 3 as MATLAB isoutlier (claims,
    opening comment), 2.5 and 3.5 as variants."""
    v = np.asarray(v, float)
    med = np.nanmedian(v)
    mad = 1.4826 * np.nanmedian(np.abs(v - med))
    if mad == 0:
        return np.isfinite(v)
    return np.abs(v - med) <= k * mad


# ---------------------------------------------------------------- peri-event

WIN = 20  # frames each side: +-1 s at 20 Hz (paper, Methods, Peri-event Analysis)


def peri_classify(x, events, rng, n_shuffle=1000, alpha=0.05):
    """Classify cells as up (1), down (-1) or non-modulated (0) around events.

    x: frames x cells (the cell's trace). events: frame indices of isolated
    reaches whose +-1 s window fits in the session. Null: the same number of
    event times drawn at random over the session, 1000 times (paper). Two
    readings of the statistic (claims, opening comment): (a) the mean of the
    trial-averaged trace over -1 to +1 s; (b) its mean over 0 to +1 s minus its
    mean over -1 to 0 s. Two-sided at alpha: up above the 1 - alpha/2 quantile
    of the null, down below alpha/2.
    Returns dict reading -> categories, and the trial-averaged traces
    (cells x 2*WIN) and per-trial windows (trials x 2*WIN x cells).
    """
    T = x.shape[0]
    cs = np.vstack([np.zeros((1, x.shape[1])), np.cumsum(x, 0)])
    idx = np.arange(WIN, T - WIN)
    full = (cs[idx + WIN] - cs[idx - WIN]) / (2 * WIN)
    post = (cs[idx + WIN] - cs[idx]) / WIN
    pre = (cs[idx] - cs[idx - WIN]) / WIN
    diff = post - pre
    ev = np.asarray(events) - WIN
    obs = {"a": full[ev].mean(0), "b": diff[ev].mean(0)}
    draws = rng.integers(0, len(idx), size=(n_shuffle, len(ev)))
    out = {}
    for key, series in (("a", full), ("b", diff)):
        null = series[draws].mean(1)  # shuffles x cells
        lo, hi = np.quantile(null, [alpha / 2, 1 - alpha / 2], axis=0)
        cat = np.zeros(x.shape[1], int)
        cat[obs[key] > hi] = 1
        cat[obs[key] < lo] = -1
        out[key] = cat
    trials = np.stack([x[e - WIN:e + WIN] for e in events])  # trials x time x cells
    return out, trials.mean(0).T, trials


def magnitude(avg, reading="a"):
    """Magnitude of modulation, the 'difference in dF/F between the +1 and -1 s
    windows' (paper). (a) mean over 0 to +1 s minus mean over -1 to 0 s of the
    trial-averaged trace; (b) its last sample minus its first (claims)."""
    if reading == "a":
        return avg[:, WIN:].mean(1) - avg[:, :WIN].mean(1)
    return avg[:, -1] - avg[:, 0]


def variability(trials, reading="a"):
    """Trial-to-trial SD between -1 and 0 s (paper). (a) SD across trials at
    each time point, averaged over -1 to 0 s; (b) SD across trials of each
    trial's mean over -1 to 0 s (claims)."""
    pre = trials[:, :WIN, :]
    if reading == "a":
        return pre.std(0, ddof=1).mean(0)
    return pre.mean(1).std(0, ddof=1)


# ---------------------------------------------------------------- statistics

def bh(p):
    p = np.asarray(p, float)
    n = len(p)
    o = np.argsort(p)
    q = p[o] * n / np.arange(1, n + 1)
    q = np.minimum.accumulate(q[::-1])[::-1]
    out = np.empty(n)
    out[o] = np.minimum(q, 1)
    return out


# ---------------------------------------------------------------- reach sources

ZENODO_LATEST = "24798336"  # newest version of the deposit (concept 18295485, cited in the paper's
# Data and code availability statement); its reach files carry the IT cohort's reaches


def load_reaches_latest():
    """Reach times and outcome labels per (age, mouse) from the newest version of the
    deposit ('isolated reaches for PEA with 3 categories')."""
    url = f"https://zenodo.org/api/records/{ZENODO_LATEST}/files/{{}}/content"
    key = "Timestamped reach at grasp onset.zip"
    zf = zipfile.ZipFile(io.BytesIO(fsspec.open(url.format(key.replace(" ", "%20")),
                                                block_size=2**22).open().read()))
    out = {}
    for n in zf.namelist():
        if n.endswith(".csv"):
            df = pd.read_csv(io.BytesIO(zf.read(n)), header=None, names=["t", "outcome"])
            df["outcome"] = df["outcome"].astype(str).str.strip()
            out[_session_key(n)] = df
    return out


PLACEHOLDER_FIRST = 87.7204  # first time of the 10-reach file repeated in 50 sessions of record 20213678


# ---------------------------------------------------------------- RUSBoost (Fig. 2J-K)

def reach_labels(t, reach_times):
    """1 at the frame nearest each reach peak and 3 frames each side (paper; rusboost.m)."""
    idx = np.searchsorted(t, reach_times)
    idx = np.clip(idx, 1, len(t) - 1)
    idx = np.where(np.abs(t[idx - 1] - reach_times) <= np.abs(t[idx] - reach_times), idx - 1, idx)
    y = np.zeros(len(t), int)
    for d in range(-3, 4):
        j = idx + d
        y[j[(j >= 0) & (j < len(t))]] = 1
    return y


def rusboost_fit_predict(Xtr, ytr, Xte, rng, n_cycles=100, lr=0.1):
    """RUSBoost (Seiffert et al. 2008), as fitcensemble 'RUSBoost' in rusboost.m: 100 cycles,
    learning rate 0.1, trees of at most 20 splits (21 leaves). Each cycle undersamples the
    majority class to the size of the minority class, fits a tree with the boosting weights,
    and reweights as AdaBoost.M1. A cycle whose weighted error is 0.5 or more ends training;
    when it is the first, that tree is kept alone (assumption: the implementation detail
    cannot be read from the paper; MATLAB likewise stops adding learners)."""
    from sklearn.tree import DecisionTreeClassifier
    n = len(ytr)
    w = np.full(n, 1.0 / n)
    pos, neg = np.flatnonzero(ytr == 1), np.flatnonzero(ytr == 0)
    small, big = (pos, neg) if len(pos) <= len(neg) else (neg, pos)
    score = np.zeros(len(Xte))
    for m in range(n_cycles):
        sel = np.concatenate([small, rng.choice(big, len(small), replace=False)])
        tree = DecisionTreeClassifier(max_leaf_nodes=21, random_state=int(rng.integers(2**31)))
        tree.fit(Xtr[sel], ytr[sel], sample_weight=w[sel] / w[sel].sum())
        miss = tree.predict(Xtr) != ytr
        err = w[miss].sum() / w.sum()
        if err >= 0.5 or err <= 0:
            if m == 0:
                score += 2 * tree.predict(Xte) - 1
            break
        alpha = lr * np.log((1 - err) / err)
        score += alpha * (2 * tree.predict(Xte) - 1)
        w = w * np.exp(alpha * miss)
        w /= w.sum()
    return (score > 0).astype(int)


def rusboost_f1(z, y, seed):
    """F1 of the reach class on 25% held-out frames, the split stratified on the label
    (cvpartition HoldOut 0.25 in rusboost.m)."""
    from sklearn.metrics import f1_score
    from sklearn.model_selection import train_test_split
    Xtr, Xte, ytr, yte = train_test_split(z, y, test_size=0.25, stratify=y, random_state=seed)
    pred = rusboost_fit_predict(Xtr, ytr, Xte, np.random.default_rng(seed))
    return f1_score(yte, pred, zero_division=0)


# ---------------------------------------------------------------- logistic regression (Fig. 7)

def firth_logit(X, y, max_iter=1000, tol=1e-6):
    """Logistic regression with the Jeffreys-prior (Firth) penalty, as fitglm with
    'LikelihoodPenalty','jeffreys-prior' (binomial_logistic_regression.mlx). X without intercept."""
    Xc = np.column_stack([np.ones(len(X)), X])
    b = np.zeros(Xc.shape[1])
    for _ in range(max_iter):
        p = 1 / (1 + np.exp(-np.clip(Xc @ b, -30, 30)))
        W = p * (1 - p)
        XtWX = Xc.T @ (Xc * W[:, None])
        inv = np.linalg.pinv(XtWX)
        h = np.einsum("ij,jk,ik->i", Xc * np.sqrt(W)[:, None], inv, Xc * np.sqrt(W)[:, None])
        U = Xc.T @ (y - p + h * (0.5 - p))
        step = inv @ U
        mx = np.max(np.abs(step))
        if mx > 10:
            step *= 10 / mx
        b += step
        if np.max(np.abs(step)) < tol:
            break
    return b


def segments(z, centers):
    """2-s segments, samples -20 to +19 around each center frame (binomial_logistic_regression.mlx),
    flattened time-major per cell as seg(:) in MATLAB (cells x time, column-major)."""
    return np.stack([z[c - WIN:c + WIN].T.ravel() for c in centers])  # n x (cells*40), cell-major


def nonreach_centers(T, forbidden_mask, n, rng):
    """n random non-overlapping 2-s windows whose frames are all allowed (not in forbidden_mask)."""
    ok = ~forbidden_mask
    cs = np.concatenate([[0], np.cumsum(ok)])
    starts = np.arange(0, T - 2 * WIN)
    valid = (cs[starts + 2 * WIN] - cs[starts]) == 2 * WIN
    cand = list(rng.permutation(starts[valid]))
    taken = np.zeros(T, bool)
    out = []
    for s in cand:
        if len(out) == n:
            break
        if not taken[s:s + 2 * WIN].any():
            taken[s:s + 2 * WIN] = True
            out.append(s + WIN)
    return np.array(out, int)


def logistic_session(X, y, n_cells, rng, kfold=5, var=85.0):
    """5-fold stratified CV; PCA on the training fold keeping the first k PCs with cumulative
    explained variance >= 85%; Firth logistic regression; class 1 when p > 0.5; balanced accuracy
    (mean of class recalls) per fold; |back-projected weights| (cells x 40) per fold; k and the
    number of components PCA returns (binomial_logistic_regression.mlx)."""
    from sklearn.model_selection import StratifiedKFold
    skf = StratifiedKFold(kfold, shuffle=True, random_state=int(rng.integers(2**31)))
    bal, ks, ncomp, ntrain, weights = [], [], [], [], []
    for tr, te in skf.split(X, y):
        mu = X[tr].mean(0)
        U, S, Vt = np.linalg.svd(X[tr] - mu, full_matrices=False)
        ev = S ** 2
        keep = ev > ev.max() * 1e-12
        expl = 100 * ev[keep] / ev[keep].sum()
        k = int(np.searchsorted(np.cumsum(expl), var - 1e-9) + 1)
        V = Vt[:k].T
        b = firth_logit((X[tr] - mu) @ V, y[tr])
        p = 1 / (1 + np.exp(-np.clip(b[0] + ((X[te] - mu) @ V) @ b[1:], -30, 30)))
        yh = p > 0.5
        rec = [np.mean(yh[y[te] == c] == c) for c in (0, 1)]
        bal.append(np.mean(rec))
        ks.append(k)
        ncomp.append(int(keep.sum()))
        ntrain.append(len(tr))
        w = np.abs(V @ b[1:]).reshape(n_cells, 2 * WIN)
        weights.append(w)
    return dict(bal=np.mean(bal), k=np.mean(ks), pc_a=np.mean(100 * np.array(ks) / np.array(ncomp)),
                pc_b=np.mean(100 * np.array(ks) / np.array(ntrain)), weights=np.stack(weights))


# ---------------------------------------------------------------- spectral clustering (Fig. 6)

def spectral_embedding(traces, n_pcs=6, frac=0.2):
    """spectral_clustering_allages.mlx: z-score each row; PCA, first 6 PCs; k = round(0.2 N)
    nearest neighbours (the point itself included, as knnsearch); affinity
    exp(-d^2 / (2 sigma_i^2)) with sigma_i the distance to the k-th neighbour of point i;
    A = max(A, A'); L = D - A; the 6 eigenvectors with the smallest eigenvalues."""
    from scipy.sparse import csr_matrix, diags
    from scipy.sparse.linalg import eigsh
    from sklearn.neighbors import NearestNeighbors
    Z = (traces - traces.mean(1, keepdims=True)) / traces.std(1, ddof=1, keepdims=True)
    Zc = Z - Z.mean(0)
    U, S, Vt = np.linalg.svd(Zc, full_matrices=False)
    score = U[:, :n_pcs] * S[:n_pcs]
    N = len(Z)
    k = int(round(frac * N))
    dist, idx = NearestNeighbors(n_neighbors=k).fit(score).kneighbors(score)
    sigma = dist[:, -1:]
    aff = np.exp(-(dist ** 2) / (2 * sigma ** 2))
    A = csr_matrix((aff.ravel(), (np.repeat(np.arange(N), k), idx.ravel())), shape=(N, N))
    A = A.maximum(A.T)
    d = np.asarray(A.sum(1)).ravel()
    L = diags(d) - A
    c = 2 * d.max()
    vals, vecs = eigsh(diags(np.full(N, c)) - L, k=n_pcs, which="LA", tol=1e-10)
    order = np.argsort(c - vals)
    explained = 100 * S ** 2 / np.sum(S ** 2)
    return vecs[:, order], c - vals[order], score, explained


# ---------------------------------------------------------------- one session

SEED_OFFSETS = (0, 1000, 2000, 3000, 4000)  # the claim's seed and four more (protocol)


def process_session(key, t, tr, reach_all, seeds):
    """Every per-session measure, from one session's accepted-cell traces.

    key: (age, mouse) index; t: frame times (s); tr: frames x accepted cells (raw CNMF-E
    traces, NaN rows removed); reach_all: the reach times used for epochs and RUSBoost labels;
    seeds: dict of the claims' seeds ('peri', 'rus', 'log'), each session's generators
    derived from the claim's seed and the session index.
    """
    k = (key[0], int(key[1][3:]))  # session index for the generators: age and mouse number
    T, N = tr.shape
    out = {"n_frames": T, "n_cells": N}
    t_end = t[-1] + 1 / FS
    reach_sp, non_sp = epochs(reach_all, t_end)
    out["reach_epochs"], out["non_epochs"] = reach_sp, non_sp
    m_reach, m_non = epoch_mask(t, reach_sp), epoch_mask(t, non_sp)
    dur_reach, dur_non = m_reach.sum() / FS, m_non.sum() / FS
    out["dur_reach"], out["dur_non"] = dur_reach, dur_non
    cells = {}
    base = baselines(tr)
    for mode in ("noise", "trace"):
        fr, fn, ar, an = (np.full(N, np.nan) for _ in range(4))
        for j in range(N):
            pk, auc = detect_events(tr[:, j], mode, base[:, j])
            inr, inn = m_reach[pk], m_non[pk]
            if dur_reach > 0:
                fr[j] = inr.sum() / dur_reach * 60
                ar[j] = auc[inr].mean() if inr.any() else np.nan
            if dur_non > 0:
                fn[j] = inn.sum() / dur_non * 60
                an[j] = auc[inn].mean() if inn.any() else np.nan
        cells[f"freq_reach_{mode}"], cells[f"freq_non_{mode}"] = fr, fn
        cells[f"auc_reach_{mode}"], cells[f"auc_non_{mode}"] = ar, an
    # peri-event, isolated reaches (2 s), on the 5-frame smoothed trace
    xs = ndimage.uniform_filter1d(tr, 5, axis=0)
    ev = np.searchsorted(t, isolated(reach_all))
    ev = ev[(ev >= WIN) & (ev < T - WIN)]
    out["n_isolated"] = len(ev)
    if len(ev) >= 2:
        for off in SEED_OFFSETS:
            cats, avg, trials = peri_classify(xs, ev, np.random.default_rng((seeds["peri"] + off, *k)))
            sfx = "" if off == 0 else f"_s{off}"
            cells["cat_a" + sfx], cells["cat_b" + sfx] = cats["a"], cats["b"]
        cells["mag_a"], cells["mag_b"] = magnitude(avg, "a"), magnitude(avg, "b")
        cells["var_a"], cells["var_b"] = variability(trials, "a"), variability(trials, "b")
        out["avg"] = avg.astype(np.float32)
        # clock check: the same classification with every event moved 30 s later
        sh = ev + 600
        sh = sh[sh < T - WIN]
        if len(sh) >= 2:
            cs, _, _ = peri_classify(xs, sh, np.random.default_rng((seeds["peri"] + 1, *k)))
            cells["cat_a_shift30"] = cs["a"]
    out["cells"] = pd.DataFrame(cells)
    # RUSBoost on z-scored raw traces, all reach frames +-3
    z = np.nan_to_num((tr - tr.mean(0)) / tr.std(0, ddof=1))
    y = reach_labels(t, reach_all)
    out["n_reach_frames"] = int(y.sum())
    if y.sum() >= 8:
        res = {}
        for off in (0,):  # the claim's seed only: the four more seeds did not fit the time limit
            g = np.random.default_rng((seeds["rus"] + off, *k))
            zs = np.take_along_axis(z, np.argsort(g.random((T, N)), axis=0), 0)  # each cell shuffled
            row = (rusboost_f1(z, y, seeds["rus"] + off), rusboost_f1(zs, y, seeds["rus"] + off))
            if off == 0:  # the code's variant, all cells by one permutation
                row = row + (rusboost_f1(z[g.permutation(T)], y, seeds["rus"] + off),)
            res[off] = row
        out["rus"] = res
    # logistic regression: isolated reaches, z-scored traces (NaN set to 0)
    if len(ev) >= 5:
        Xr = segments(z, ev)
        reach_seg = np.zeros(T, bool)
        for c in ev:
            reach_seg[c - WIN:c + WIN] = True
        res = {}
        for reading, forbid in (("a", ~m_non | reach_seg), ("b", reach_seg)):
            for off in (0,):  # the claim's seed only (time limit)
                g = np.random.default_rng((seeds["log"] + off, *k))
                cen = nonreach_centers(T, forbid, len(ev), g)
                if len(cen) < len(ev):
                    res[(reading, off)] = None
                    continue
                X = np.vstack([Xr, segments(z, cen)])
                yy = np.r_[np.ones(len(ev)), np.zeros(len(cen))]
                r = logistic_session(X, yy, N, g)
                if off != 0:
                    r.pop("weights")
                res[(reading, off)] = r
        out["logit"] = res
    return out


def lmm(df, y, fixed, groups="mouse", nested=True):
    """Linear mixed model y ~ fixed + (1 | mouse) [+ (1 | mouse:age)], REML (statsmodels
    MixedLM). The paper fits lmerTest with Kenward-Roger df, which is not available in
    Python: p-values here are Wald z tests (deviation). When the nested model cannot be fitted
    (a singular variance component), it is refitted without the mouse:age term, and, if that
    fails too, by ordinary least squares; ``LMM_FALLBACKS`` lists each."""
    import statsmodels.formula.api as smf
    import warnings
    df = df.reset_index(drop=True)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for vc in (({"age": "0 + C(age)"},) if nested else ()) + (None,):
            m = smf.mixedlm(f"{y} ~ {fixed}", df, groups=df[groups], vc_formula=vc, re_formula="1")
            for method in (["lbfgs", "powell"], "nm"):
                try:
                    r = m.fit(reml=True, method=method, maxiter=5000)
                    np.linalg.cholesky(r.cov_params().to_numpy()[:len(r.fe_params), :len(r.fe_params)])
                    if nested and vc is None:
                        LMM_FALLBACKS.append(f"{y} ~ {fixed}")
                    return r
                except Exception:
                    continue
        r = smf.ols(f"{y} ~ {fixed}", df).fit()
        r.fe_params = r.params
        LMM_FALLBACKS.append(f"OLS: {y} ~ {fixed}")
        return r


LMM_FALLBACKS = []


def contrast(res, terms):
    """Sum of the named fixed effects (a contrast), its estimate, SE and two-sided Wald p."""
    from scipy import stats
    names = list(res.fe_params.index)
    L = np.zeros(len(res.fe_params))
    for t in terms:
        L[names.index(t)] = 1
    est = float(L @ res.fe_params.to_numpy())
    V = res.cov_params().to_numpy()[:len(L), :len(L)]
    se = float(np.sqrt(L @ V @ L))
    return est, se, 2 * stats.norm.sf(abs(est / se))


def age_contrasts(res, factor, level, ages=AGES, extra=""):
    """Contrast of factor=level against its reference at each age, in a model with
    C(factor) * C(age) (and optionally an extra interaction suffix), BH across the ages."""
    rows = []
    for a in ages:
        terms = [f"C({factor})[T.{level}]{extra}"]
        if a != ages[0]:
            terms.append(f"C({factor})[T.{level}]:C(age)[T.{a}]{extra}")
        rows.append((a,) + contrast(res, terms))
    out = pd.DataFrame(rows, columns=["age", "estimate", "se", "p"])
    out["p_bh"] = bh(out["p"])
    return out


def source_cluster_profiles():
    """The paper's mean profile of each cluster (control, 14 weeks; sheet Fig6.B of the main
    figures' Source Data in record ZENODO_RECORD), used only to number clusters as the paper."""
    x = pd.read_excel(_open("Source data of main figures.xlsx"), sheet_name="Fig6.B", header=None)
    rows = x.iloc[3:].dropna(subset=[0])
    centers = rows[0].astype(float).to_numpy()
    prof = np.stack([rows[1 + 6 * c].astype(float).to_numpy() for c in range(7)])
    return centers, prof


def window_profile(avg_z, centers, width=0.3):
    """Mean of a -1..+1 s profile (40 samples from -1 s) in 0.3-s windows at the given centers
    (the paper's sliding-window AUC, legend of Fig. 6B-E; up to a constant factor)."""
    tt = -1 + np.arange(2 * WIN) / FS
    return np.stack([avg_z[:, (tt >= c - width / 2) & (tt < c + width / 2)].mean(1) for c in centers], 1)
