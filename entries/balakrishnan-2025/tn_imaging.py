"""Calcium imaging of Balakrishnan & Haesemeyer (2025): streaming, preprocessing, screening, clustering.

Data: DANDI:001337 (medulla) and DANDI:001339 (trigeminal ganglion). Each NWB file is one imaging plane with the
Suite2p output (fluorescence, deconvolved activity, iscell) and the temperature stimulus. Parameters from
the header blocks MINE, CLUSTERS and ACTIVITY of claims/balakrishnan-2025.yaml and from "imaging code",
https://github.com/haesemeyer/thermonavi_imaging at f8d6df3.
"""
import re
import urllib.request
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import h5py
import numba as nb
import numpy as np
import remfile
from scipy.ndimage import gaussian_filter1d

from tn_behavior import _get, list_assets

MEDULLA = ("001337", "0.250814.1917")
GANGLION = ("001339", "0.250814.1916")
HIST = 50            # samples of 0.2 s (Methods, Identification of neuron response types)
FRAME = 0.2          # s


def _range(url, start, size, tries=5):
    """Bytes of a remote file, read in parallel parts of 8 MB."""
    def part(a):
        b = min(a + 2 ** 23, start + size) - 1
        for k in range(tries):
            try:
                q = urllib.request.Request(url, headers={"Range": f"bytes={a}-{b}"})
                with urllib.request.urlopen(q, timeout=120) as r:
                    out = r.read()
                if len(out) != b - a + 1:
                    raise OSError("short read")
                return out
            except Exception:
                if k == tries - 1:
                    raise
                import time
                time.sleep(2 * (k + 1))
    with ThreadPoolExecutor(4) as pool:
        return b"".join(pool.map(part, range(start, start + size, 2 ** 23)))


def _columns(f, url, name, cols):
    """The columns `cols` of a (time x neuron) array. The arrays are stored contiguously without
    compression, so they are read by their byte range and nothing is written to disk."""
    d = f[name]
    off = d.id.get_offset()
    if d.chunks is not None or off is None:
        return d[()][:, cols].T.astype(np.float32)
    raw = np.frombuffer(_range(url, off, d.size * d.dtype.itemsize), d.dtype).reshape(d.shape)
    return np.ascontiguousarray(raw[:, cols].T, dtype=np.float32)


def load_plane(args):
    asset, cutoff, centers = args
    url = asset["url"]
    with h5py.File(remfile.File(url), "r") as f:
        o = f["processing/ophys"]
        seg = o["ImageSegmentation/PlaneSegmentation"]
        prob = seg["iscell"][()]
        cols = np.where(prob[:, 1] >= cutoff if cutoff < 0.5 else prob[:, 1] > cutoff)[0]
        series = f["stimulus/presentation"]
        s = series[list(series)[0]]
        temp, stim_rate = s["data"][()].astype(float), float(s["starting_time"].attrs["rate"])
        rate = float(o["Fluorescence/plane0/starting_time"].attrs["rate"])
        starts = [float(x["starting_time"][()]) for x in (s, o["Fluorescence/plane0"], o["Deconvolved/plane0"])]
        med = None
        if centers:
            pm, end = seg["pixel_mask"][()], seg["pixel_mask_index"][()].astype(np.int64)
            beg = np.r_[0, end[:-1]]
            med = np.array([[np.median(pm["y"][beg[c]:end[c]]), np.median(pm["x"][beg[c]:end[c]])] for c in cols])
        F = _columns(f, url, "processing/ophys/Fluorescence/plane0/data", cols)
        S = _columns(f, url, "processing/ophys/Deconvolved/plane0/data", cols)
    n_frames = F.shape[1]
    subject = asset["path"].split("/")[-1].split("_ses-")[0]
    m = re.match(r"sub-(\d+)-Fish(\d+)", subject)
    t = np.arange(F.shape[1]) / rate
    ti = np.arange((t[-1] * 1000) // 200) * FRAME
    smooth = gaussian_filter1d(temp, 2)
    return {"file": asset["path"].split("/")[-1], "fish": f"{m[1]}_Fish{m[2]}",
            "z": int(re.search(r"-Z-(\d+)", subject)[1]), "ids": cols, "n_roi": len(prob), "rate": rate,
            "prob": prob[cols, 1], "stim_rate": stim_rate, "starts": starts, "n_frames": n_frames,
            "flag": int(prob[:, 0].sum()), "above_half": int((prob[:, 1] > 0.5).sum()), "med": med, "temp_raw": temp,
            "stim": np.interp(ti, np.arange(temp.size) / stim_rate, smooth), "m": smooth.mean(), "s": smooth.std(),
            "F": resample(F, t, ti), "S": resample(S, t, ti)}


def resample(y, t, ti):
    """Linear interpolation of every row from times t to ti."""
    j = np.clip(np.searchsorted(t, ti, side="right") - 1, 0, t.size - 2)
    w = ((ti - t[j]) / (t[j + 1] - t[j])).astype(np.float32)
    return y[:, j] * (1 - w) + y[:, j + 1] * w


def load_dandiset(which, cutoff, centers=False, workers=12):
    """All planes, read by 12 processes: the time goes into waiting for many small requests."""
    from multiprocessing import get_context
    assets = list_assets(*which)
    with ProcessPoolExecutor(workers, mp_context=get_context("forkserver")) as pool:
        planes = list(pool.map(load_plane, [(a, cutoff, centers) for a in assets]))
    return sorted(planes, key=lambda p: (p["fish"], p["z"], p["file"]))


def zscore(x):
    x = x - x.mean(1, keepdims=True)
    return x / (x.std(1, keepdims=True) + 1e-9)


# ------------------------------------------------------------------------------------------- screening

def screen(stim, Y, train_frac=2 / 3, n_feat=1000, seed=0, ridge=(1e1, 1e2, 1e3, 1e4)):
    """Test correlation of a cheap stand-in for MINE: ridge regression on the 10 s stimulus history and on
    `n_feat` fixed random swish units of it. All neurons of a plane share the design, so the fit is one
    linear solve. The penalty of each neuron is the best on the last fifth of the training period."""
    from tn_mine import windows
    X = windows(stim, HIST)
    rng = np.random.default_rng(seed)
    # random units look at the history through smooth random kernels
    K = gaussian_filter1d(rng.normal(size=(HIST, n_feat)), 3, axis=0)
    K /= np.linalg.norm(K, axis=0) * np.sqrt(HIST) / 3
    Z = X @ K.astype(np.float32) + rng.uniform(-2, 2, n_feat).astype(np.float32)
    A = np.hstack([X / np.sqrt(HIST), Z / (1 + np.exp(-Z))]).astype(np.float32)
    R = Y[:, HIST - 1:].T
    k = int(train_frac * Y.shape[1]) - HIST + 1
    v = int(0.8 * k)

    def solve(n, lam):
        mu, r0 = A[:n].mean(0), R[:n].mean(0)
        G = (A[:n] - mu).T @ (A[:n] - mu)
        B = (A[:n] - mu).T @ (R[:n] - r0)
        w, V = np.linalg.eigh(G.astype(np.float64))
        VB = V.T @ B
        return [((A - mu) @ (V @ (VB / (np.maximum(w, 0) + l)[:, None])).astype(np.float32) + r0) for l in lam]

    def corr(a, b):
        a, b = a - a.mean(0), b - b.mean(0)
        return (a * b).sum(0) / np.sqrt((a * a).sum(0) * (b * b).sum(0) + 1e-20)
    val = np.array([((P[v:k] - R[v:k]) ** 2).mean(0) for P in solve(v, ridge)])
    best = val.argmin(0)
    test = np.array([corr(P[k:], R[k:]) for P in solve(k, ridge)])
    return test[best, np.arange(R.shape[1])]


# ------------------------------------------------------------------------------------------- clustering

@nb.njit(parallel=True, cache=False)
def _greedy(G, stop):
    """Merge the best correlated pair until no correlation reaches `stop`. G is the Gram matrix of the
    standardised traces, so that a merged cluster (sum of its traces) is the sum of its rows."""
    n = G.shape[0]
    label = np.arange(n)
    alive = np.ones(n, np.bool_)
    norm = np.zeros(n)
    for i in range(n):
        norm[i] = 1 / np.sqrt(max(G[i, i], 1e-12))
    best, arg = np.full(n, -np.inf), np.zeros(n, np.int64)

    def scan(i):
        b, a = -np.inf, 0
        for j in range(n):
            if j != i and alive[j]:
                c = G[i, j] * norm[j]
                if c > b:
                    b, a = c, j
        return b * norm[i], a
    for i in nb.prange(n):
        best[i], arg[i] = scan(i)
    levels = np.zeros((n, 3))
    m = 0
    while True:
        i = np.argmax(best)
        if best[i] < stop:
            break
        a, b = min(i, arg[i]), max(i, arg[i])
        levels[m, 0], levels[m, 1], levels[m, 2] = a, b, best[i]
        m += 1
        alive[b] = False
        best[b] = -np.inf
        G[a] += G[b]
        for j in nb.prange(n):
            G[j, a] += G[j, b]
        norm[a] = 1 / np.sqrt(max(G[a, a], 1e-12))
        for j in range(n):
            if label[j] == b:
                label[j] = a
        best[a], arg[a] = scan(a)
        for j in nb.prange(n):
            if alive[j] and j != a:
                c = G[j, a] * norm[a] * norm[j]
                if c >= best[j]:
                    best[j], arg[j] = c, a
                elif arg[j] == a or arg[j] == b:         # its best partner changed for the worse
                    best[j], arg[j] = scan(j)
    return label


def cluster(Z, stop, size=25, planes=None, min_planes=0):
    """Greedy correlation clustering (utilities.greedy_corr_cluster) of standardised traces. The code
    recomputes the correlations only once none is above 0.98; here they are always current. Returns
    cluster numbers, -1 for neurons in clusters below `size` neurons or `min_planes` planes."""
    label = _greedy((Z @ Z.T / Z.shape[1]).astype(np.float32), stop)
    out = np.full(len(Z), -1)
    k = 0
    for c in np.unique(label):
        m = label == c
        if m.sum() >= size and (planes is None or np.unique(planes[m]).size >= min_planes):
            out[m] = k
            k += 1
    return out


def ganglion_fits(planes, seed, least=0.35):
    """MINE with 150 epochs on the units of the ganglion planes whose screening score is above `least`; the others
    get a test correlation of zero (a unit scored that low does not reach the cutoffs of 0.5 and 0.6; the choice
    saves half of the time). Returns standardised traces, plane number, fish, iscell probability, test correlation
    and the mean stimulus at 5 Hz."""
    from tn_mine import fit_many
    n = min(p["F"].shape[1] for p in planes) - 1
    plane = np.repeat(np.arange(len(planes)), [len(p["ids"]) for p in planes])
    z = zscore(np.concatenate([p["F"][:, :n] for p in planes]))
    stim = np.stack([(p["stim"][:n] - p["m"]) / p["s"] for p in planes]).astype(np.float32)
    score = np.concatenate([screen(stim[k], z[plane == k]) for k in range(len(planes)) if np.any(plane == k)])
    go, r = np.where(score > least)[0], np.zeros(len(z))
    seeds = np.random.default_rng(seed).integers(1, 2 ** 31, len(z))
    r[go] = fit_many(stim, plane[go], z[go], epochs=150, seed=seeds[go])[3]
    return {"z": z, "plane": plane, "fish": np.array([p["fish"] for p in planes])[plane], "fitted": len(go), "r": r,
            "prob": np.concatenate([p["prob"] for p in planes]), "T": mean_stimulus(planes)[1][:n]}


# ----------------------------------------------------------------------------------- types of response

COLD, HOT = ("CA", "C", "CC", "CH"), ("H", "HC", "HH")
TYPES = ("CA", "H", "HC", "C", "CC", "HH", "CH")


def mean_stimulus(planes):
    """Temperature averaged over planes, as the imaging code uses it, at 20 Hz and at 5 Hz."""
    n = min(len(p["temp_raw"]) for p in planes)
    t = np.mean([p["temp_raw"][:n] for p in planes], axis=0)
    return t, t[::4]


def templates(stim):
    """One expected trace per type the paper describes, made from the stimulus (5 Hz): the distance from 25 C
    on the cold or hot side (C, H), times the speed of cooling or heating (CC, CH, HC, HH), and for the cold
    adapting type the cold side minus its own running mean of the past minute."""
    s = gaussian_filter1d(stim, 5)
    v = gaussian_filter1d(np.gradient(s) / FRAME, 5)
    cold, hot, dn, up = np.maximum(25 - s, 0), np.maximum(s - 25, 0), np.maximum(-v, 0), np.maximum(v, 0)
    slow, a = np.zeros_like(cold), FRAME / 60
    for i in range(1, slow.size):
        slow[i] = slow[i - 1] + a * (cold[i] - slow[i - 1])
    return {"CA": np.maximum(cold - slow, 0), "H": hot, "HC": hot * dn, "C": cold, "CC": cold * dn, "HH": hot * up, "CH": cold * up}


def template_fit(averages, stim):
    """Correlation of every cluster average (rows) with the template of every type (columns, TYPES)."""
    T = templates(stim[:averages.shape[1]])
    return np.corrcoef(averages, np.array([T[k] for k in TYPES]))[:len(averages), len(averages):]


def name_types(r, least=0.4):
    """Name each cluster after its best template. Where two clusters share one, the better fit keeps the name
    and the next is numbered (CH, CH2). Clusters that fit no template at `least` are called "?"."""
    names, used = [""] * len(r), {}
    for k in np.argsort(-r.max(1)):
        t = TYPES[r[k].argmax()] if r[k].max() >= least else "?"
        used[t] = used.get(t, 0) + 1
        names[k] = t if used[t] == 1 else f"{t}{used[t]}"
    return names


def activity_by_condition(avg, stim):
    """Mean activity (scaled to 0 to 1) below and above 25 C, and within each for falling and rising temperature."""
    v = gaussian_filter1d(np.gradient(stim) / FRAME, 5)
    a = (avg - avg.min()) / np.ptp(avg)
    c = stim < 25
    dn, up = v < -0.01, v > 0.01
    return {"cold": a[c].mean(), "hot": a[~c].mean(), "cold falling": a[c & dn].mean(), "cold rising": a[c & up].mean(),
            "hot falling": a[~c & dn].mean(), "hot rising": a[~c & up].mean()}


# ------------------------------------------------------------------------------- spatial organisation

def _ratios(xyz, a, b, k=5):
    """Distance to the k nearest neurons outside the group over that inside, from the group's neurons:
    with mean distances (Methods) and with mean inverse distances (code; larger still means clustered)."""
    from scipy.spatial import cKDTree
    A, B = xyz[a], xyz[b]
    din = cKDTree(A).query(A, k + 1)[0][:, 1:]
    out = cKDTree(B).query(A, k)[0]
    return out.mean() / din.mean(), (1 / np.maximum(din, .5)).mean() / (1 / np.maximum(out, .5)).mean()


def spatial_metric(xyz, group, rng, n=1000, among_clustered=False):
    """Spatial clustering of groups 0 and 1 (-1: neither) in one fish, relative to shuffled identities.
    The shuffle runs over all segmented neurons (code) or only over clustered ones. Returns
    (group x [distance, inverse distance]) or None when a group has fewer than 6 neurons."""
    if min((group == 0).sum(), (group == 1).sum()) < 6:
        return None
    pool = np.where(group >= 0)[0] if among_clustered else np.arange(len(group))
    out = np.zeros((2, 2))
    n0, n1 = (group == 0).sum(), (group == 1).sum()
    real = [_ratios(xyz, group == g, group == 1 - g) for g in (0, 1)]
    draws = [rng.permutation(pool)[:n0 + n1] for _ in range(n)]

    def one(d):
        a, b = d[:n0], d[n0:]
        return _ratios(xyz, a, b), _ratios(xyz, b, a)
    with ThreadPoolExecutor(4) as pool_:
        sh = np.mean(list(pool_.map(one, draws)), axis=0)
    for g in (0, 1):
        out[g] = np.array(real[g]) / sh[g]
    return out


# ----------------------------------------------------------- predicted activity in the behavior gradient

def predict_activity(params, temp100, mu, sd, hist=10):
    """Activity of every type along the temperature trace of one fish (frames at 100 Hz), from networks that
    see the last 2 s of temperature at 5 Hz. NaN while the fish is not tracked."""
    from tn_mine import predict, sizes, windows
    x = windows((temp100[::20] - mu) / sd, hist)
    ok = np.isfinite(x).all(1)
    f, frames = np.arange(len(temp100)), (np.arange(len(x)) + hist - 1) * 20
    out = np.full((len(temp100), len(params)), np.nan)
    for k, p in enumerate(params):
        y = np.full(len(x), np.nan)
        y[ok] = predict(p, np.ascontiguousarray(x[ok]), sizes(hist))
        out[:, k] = np.interp(f, frames, y, left=np.nan)
    return out


def bout_activity(act, starts):
    """Mean of the activity at the bout start and 0.5 and 1 s before (imaging code)."""
    s = np.asarray(starts, int)
    return (act[s] + act[np.maximum(s - 50, 0)] + act[np.maximum(s - 100, 0)]) / 3
