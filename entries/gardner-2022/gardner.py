"""Loading and measures for testing Gardner et al. (2022) on EBRAINS:R5FR-EDG.

Where each parameter comes from is said beside it:
- "criterion" : the claim's criterion in claims/gardner-2022.yaml, which cites the paper;
- "Methods, <section>" : a passage of the paper (Gardner et al. 2022, Nature 602:123),
  taken by the author where the claims file does not give the detail (protocol, author 1.6);
- "assumption" : a choice the paper leaves open, stated as such;
- "standard choice" : a detail that cannot change an outcome.

Data are streamed from the EBRAINS data proxy into memory; MATLAB string objects (MCOS) in
the files are decoded with mat-io, which needs a path, so each file is written into an
anonymous in-memory file (memfd), never to disk.
"""
import io
import os
import zipfile

import fsspec
import numpy as np
from matio import load_from_mat
from scipy import ndimage, sparse
from scipy.spatial.distance import cdist, pdist, squareform

KG_ID = "4080b78d-edc5-4ae4-8144-7f6de79930ea"  # EBRAINS:R5FR-EDG v1
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}/"
FIGSHARE_ZIP = "https://ndownloader.figshare.com/files/35078602"  # figshare 16764508 v6

# The paper's recordings in the dataset, found by the session start and end times that the
# paper's own deposit (figshare 16764508, *_sessions.txt) lists (claim recording-link).
RECORDINGS = {
    "Q": {"of": "navigation/of/25691_1.mat", "ww": "navigation/ww/25691_1.mat", "sleep": "sleep/25691_1.mat"},
    "R day 1": {"of": "navigation/of/25843_1.mat", "ww": "navigation/ww/25843_1.mat"},
    "R day 2": {"of": "navigation/of/25843_2.mat", "sleep": "sleep/25843_2.mat"},
    "S": {"of": "navigation/of/25953_5.mat", "sleep": "sleep/25953_5.mat"},
}
# Paper module -> dataset cluster name, from the link claim (majority of matched cells).
MODULES = {"R1": ("R", "grid_1"), "R2": ("R", "grid_2"), "R3": ("R", "grid_3"),
           "Q1": ("Q", "grid_1"), "Q2": ("Q", "grid_2"), "S1": ("S", "grid_1")}


# ----------------------------------------------------------------------------- loading
def read_bytes(url, tries=5):
    """Read a whole file into memory; the data proxy sometimes fails a request, so retry."""
    import time as _t
    for i in range(tries):
        try:
            with fsspec.open(url, "rb", block_size=2**22) as fh:
                return fh.read()
        except (FileNotFoundError, OSError) as e:
            if i == tries - 1:
                raise
            print(f"retrying {url.split('/')[-1]} after: {type(e).__name__}")
            _t.sleep(10 * (i + 1))


def load_mat(relpath):
    """Stream one .mat file of the dataset into memory and decode it (mat-io)."""
    buf = read_bytes(BASE + "sharing_v4/" + relpath)
    fd = os.memfd_create("mat")
    mv = memoryview(buf)
    n = 0
    while n < len(buf):
        n += os.write(fd, mv[n:])
    del mv, buf
    try:
        return load_from_mat(f"/proc/self/fd/{fd}")
    finally:
        os.close(fd)


def _s(x, default=""):
    x = np.ravel(x)
    return x[0] if x.size else default


def load_session(relpath, keep_wv=False):
    """Reduce a navigation file to what the analyses use."""
    D = load_mat(relpath)["Dsession"][0, 0]
    ses = D["sessions"][0, 0]
    out = {
        "file": relpath,
        "t": D["t"].ravel().astype(float),
        "x": D["x"].ravel().astype(float),
        "y": D["y"].ravel().astype(float),
        "hd": D["hd"].ravel().astype(float),
        "speed": D["speed"].ravel().astype(float),
        "start": float(_s(ses["startTime"])),
        "end": float(_s(ses["endTime"])),
        "session_name": str(_s(ses["name"])),
        "sessions": [(str(n), float(a), float(b)) for n, a, b in
                     zip(np.ravel(ses["name"]), np.ravel(ses["startTime"]), np.ravel(ses["endTime"]))],
        "units": [],
    }
    U = D["units"][0, 0]
    for loc in U.dtype.names:
        for u in U[loc].ravel():
            names = u.dtype.names
            rec = {
                "id": str(_s(u["id"])),
                "location": loc,
                "ks2": str(_s(u["ks2Label"])),
                "meanRate": float(_s(u["meanRate"])),
                "nSpikes": int(_s(u["nSpikes"])),
                "shank": int(_s(u["shank"])),
                "spikes": np.ravel(u["spikeTimes"]).astype(float),
                "module": str(_s(u["acorrClu"])) if "acorrClu" in names else "",
                "isGrid": bool(_s(u["isGrid"], False)) if "isGrid" in names else False,
                "cellType": str(_s(u["cellType"])) if "cellType" in names else "",
            }
            if keep_wv:
                w = u["wv"]
                rec["wv"] = np.asarray(w, dtype=float) if isinstance(w, np.ndarray) and w.dtype != object else None
                rec["wv_class"] = type(w).__name__ if not isinstance(w, np.ndarray) else str(w.dtype)
            out["units"].append(rec)
    try:
        g = D["unitAcorrClus"][0, 0]["grid"].ravel()
        out["clusters"] = {str(_s(c["name"])): {"nUnits": int(_s(c["nUnits"])),
                                                "spacing": float(_s(c["gridSpacingMeters"])),
                                                "gridScore": float(_s(c["gridScore"]))} for c in g}
    except Exception:
        out["clusters"] = {}
    del D
    return out


def load_sleep(relpath):
    D = load_mat(relpath)["Dsleep"][0, 0]
    tt = D["times"][0, 0]
    out = {
        "file": relpath,
        "sws": np.atleast_2d(tt["sws"]).astype(float),
        "rem": np.atleast_2d(tt["rem"]).astype(float),
        "total": {k: float(_s(D["totalTime"][0, 0][k])) for k in ("sws", "rem")},
        "ranges": np.atleast_2d(D["sessionTimeRanges"]).astype(float),
        "units": {str(_s(u["id"])): np.ravel(u["spikeTimes"]).astype(float) for u in D["units"].ravel()},
        "params": _params(D["params"]) if "params" in D.dtype.names else {},
    }
    del D
    return out


def _params(P):
    """Flatten a MATLAB parameter struct into {name: value} for printing."""
    out = {}
    P = P[0, 0] if isinstance(P, np.ndarray) and P.dtype.names else P
    for k in getattr(P, "dtype", np.dtype([])).names or ():
        v = P[k]
        if isinstance(v, np.ndarray) and v.dtype.names:
            for k2, v2 in _params(v).items():
                out[f"{k}.{k2}"] = v2
        else:
            a = np.ravel(v)
            out[k] = (a.tolist() if a.dtype.kind in "fiub" else [str(x) for x in a])[:6]
    return out


def match_figshare(units, fs_cells, t0, t1, tol=2e-4):
    """For each cell of the paper's figshare deposit, the dataset unit sharing the most spikes
    (within 0.2 ms) in [t0, t1] (claim recording-link). Returns {figshare cell: (unit, shared
    spikes, fraction of the figshare cell's spikes in [t0, t1] shared)}."""
    sp_all = [u["spikes"][(u["spikes"] >= t0 - 1) & (u["spikes"] <= t1 + 1)] for u in units]
    lab = np.repeat(np.arange(len(units)), [len(x) for x in sp_all])
    allsp = np.concatenate(sp_all)
    o = np.argsort(allsp, kind="stable")
    allsp, lab = allsp[o], lab[o]
    out = {}
    for c, sp in fs_cells.items():
        sp = sp[(sp >= t0) & (sp <= t1)]
        lo = np.searchsorted(allsp, sp - tol, "left")
        hi = np.searchsorted(allsp, sp + tol, "right")
        n = hi - lo
        if n.sum() == 0:
            out[c] = (None, 0, 0.0)
            continue
        idx = np.repeat(lo, n) + (np.arange(n.sum()) - np.repeat(np.cumsum(n) - n, n))
        # each figshare spike counts once per unit
        pairs = np.unique(np.c_[np.repeat(np.arange(len(sp)), n), lab[idx]], axis=0)
        cnt = np.bincount(pairs[:, 1], minlength=len(units))
        j = int(np.argmax(cnt))
        out[c] = (units[j], int(cnt[j]), cnt[j] / max(len(sp), 1))
    return out


FIGSHARE_MODULES = {"Q": ("rat_q_grid_modules_1_2.npz", ["Q1", "Q2"]),
                    "R day 1": ("rat_r_day1_grid_modules_1_2_3.npz", ["R1", "R2", "R3"]),
                    "R day 2": ("rat_r_day2_grid_modules_1_2_3.npz", ["R1", "R2", "R3"]),
                    "S": ("rat_s_grid_modules_1.npz", ["S1"])}


def figshare_matched_ids(FS, rec, ses):
    """Dataset unit ids matched to each paper module's figshare cells in recording rec (OF
    session ses), in figshare order, without repeats: {module: [ids]}."""
    npz, mods = FIGSHARE_MODULES[rec]
    out = {}
    for mi, mname in enumerate(mods):
        m = match_figshare(ses["units"], FS[npz][f"spikes_mod{mi+1}"], ses["start"], ses["end"])
        ids = []
        for c, (u, n, f) in m.items():
            if u is not None and u["id"] not in ids:
                ids.append(u["id"])
        out[mname] = ids
    return out


def load_figshare():
    """The paper's own deposit (figshare 16764508, version 6): spike times of each module's
    cells, pure and conjunctive, and the session lists. Read into memory."""
    z = zipfile.ZipFile(io.BytesIO(read_bytes(FIGSHARE_ZIP)))
    out = {}
    for name in z.namelist():
        key = name.split("/")[-1]
        if key.endswith(".txt"):
            out[key] = z.read(name).decode()
        elif key.endswith(".npz"):
            d = np.load(io.BytesIO(z.read(name)), allow_pickle=True)
            out[key] = {m: {c: np.asarray(s, float) for c, s in d[m].item().items()}
                        for m in d.files if m.startswith("spikes_mod")}
    return out


# ----------------------------------------------------------------------------- tuning
def mvl(hd, hd_t, spikes, t):
    """Head-direction mean vector length: 6 degree bins, smoothed with sigma 2 bins, wrapped
    (Methods, Spatial position and direction tuning)."""
    edges = np.linspace(-np.pi, np.pi, 61)
    occ = np.histogram(hd, edges)[0] * 0.01
    idx = np.clip(np.searchsorted(t, spikes), 0, len(t) - 1)
    cnt = np.histogram(hd_t[idx], edges)[0]
    with np.errstate(invalid="ignore", divide="ignore"):
        f = np.where(occ > 0, cnt / occ, 0.0)
    f = ndimage.gaussian_filter1d(f, 2, mode="wrap")
    a = (edges[:-1] + edges[1:]) / 2
    return float(np.abs(np.sum(f * np.exp(1j * a))) / np.sum(f)) if f.sum() > 0 else np.nan


def spike_samples(t, spikes):
    """Index of the tracking sample each spike falls in (spikes are kept by the dataset only
    within the speed-filtered samples)."""
    i = np.searchsorted(t, spikes - 0.005)
    i = np.clip(i, 0, len(t) - 1)
    ok = np.abs(t[i] - spikes) <= 0.0051
    return i[ok]


def rate_map(x, y, spk_idx, edges, dt=0.01, smooth=2.75, mask=None):
    """Rate map with the closing and smoothing of Methods, Spatial position and direction
    tuning: M1 holds visited rates, M2 ones; one closing on M2 with a disk; both smoothed with
    a Gaussian of 2.75 bins; rate = M1 / M2."""
    occ = np.histogram2d(x, y, [edges, edges])[0] * dt
    cnt = np.histogram2d(x[spk_idx], y[spk_idx], [edges, edges])[0]
    vis = occ > 0
    if mask is not None:
        vis = vis & mask
    rm = np.zeros_like(occ)
    rm[vis] = cnt[vis] / occ[vis]
    m2 = np.pad(vis.astype(float), 1)
    disk = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
    m2 = ndimage.binary_closing(m2, structure=disk).astype(float)[1:-1, 1:-1]
    m1 = rm.copy()
    m1s = ndimage.gaussian_filter(m1, smooth, mode="constant")
    m2s = ndimage.gaussian_filter(m2, smooth, mode="constant")
    with np.errstate(invalid="ignore", divide="ignore"):
        out = m1s / m2s
    out[m2 == 0] = np.nan
    return out


def autocorr2d(rm):
    """Spatial autocorrelogram (Pearson r at each lag, over overlapping valid bins), as in
    Sargolini et al. 2006 (ref. 28)."""
    v = np.isfinite(rm).astype(float)
    r = np.where(np.isfinite(rm), rm, 0.0)
    from scipy.signal import fftconvolve
    fl = lambda a: a[::-1, ::-1]
    n = fftconvolve(v, fl(v))
    sx = fftconvolve(r, fl(v))
    sy = fftconvolve(v, fl(r))
    sxy = fftconvolve(r, fl(r))
    sxx = fftconvolve(r * r, fl(v))
    syy = fftconvolve(v, fl(r * r))
    with np.errstate(invalid="ignore", divide="ignore"):
        num = n * sxy - sx * sy
        den = np.sqrt(np.clip(n * sxx - sx ** 2, 0, None)) * np.sqrt(np.clip(n * syy - sy ** 2, 0, None))
        ac = num / den
    ac[n < 20] = np.nan
    return ac


def grid_score(ac, mode="peaks"):
    """Grid score of an autocorrelogram (Sargolini et al. 2006): min(r60, r120) minus
    max(r30, r90, r150) of the correlation of the annulus with its rotations.
    mode 'peaks': the annulus spans the six inner peaks (inner radius from the central peak's
    edge, outer radius 1.25 times the mean peak distance, standard choice);
    mode 'sweep': the maximum over annuli of outer radius from 0.4 to 1.0 of the map's half
    width, inner radius from the central field (the expanding-annulus variant)."""
    from scipy.ndimage import rotate
    n = ac.shape[0]
    c = (n - 1) / 2
    yy, xx = np.mgrid[:n, :n]
    rr = np.hypot(xx - c, yy - c)
    acf = np.where(np.isfinite(ac), ac, 0)
    # central field radius: first radius where the mean of the ring drops below 0.1... or minimum
    prof = np.array([np.nanmean(ac[(rr >= k) & (rr < k + 1)]) for k in range(int(c))])
    below = np.where(prof < 0.1)[0]
    r_in = below[0] if below.size else 2
    rots = {a: rotate(acf, a, reshape=False, order=1) for a in (30, 60, 90, 120, 150)}

    def score(r_out):
        m = (rr >= r_in) & (rr <= r_out) & np.isfinite(ac)
        if m.sum() < 20:
            return np.nan
        rs = {a: np.corrcoef(acf[m], rots[a][m])[0, 1] for a in rots}
        return min(rs[60], rs[120]) - max(rs[30], rs[90], rs[150])

    if mode == "peaks":
        mx = ndimage.maximum_filter(acf, size=5)
        pk = np.argwhere((acf == mx) & (rr > r_in) & (acf > 0))
        if len(pk) < 3:
            return np.nan
        d = np.sort(np.hypot(pk[:, 1] - c, pk[:, 0] - c))[:6]
        return score(min(1.25 * d.mean(), c))
    s = [score(f * c) for f in np.linspace(0.4, 1.0, 13) if f * c > r_in + 2]
    return np.nanmax(s) if len(s) else np.nan


# ----------------------------------------------------------------------------- population rates
def smoothed_rates(spikes_list, t0, t1, sigma, dt=0.01):
    """Spike counts in dt bins from t0 to t1, convolved with a Gaussian of sd sigma (s)."""
    nb = int(np.ceil((t1 - t0) / dt))
    R = np.zeros((nb, len(spikes_list)), np.float32)
    for j, s in enumerate(spikes_list):
        s = s[(s >= t0) & (s < t1)]
        R[:, j] = np.bincount(((s - t0) / dt).astype(int), minlength=nb)[:nb]
    if sigma > 0:
        R = ndimage.gaussian_filter1d(R, sigma / dt, axis=0, mode="constant")
    return R / dt


def awake_rates(ses, units, sigma=0.05, step=5):
    """Population vectors of awake data: 10 ms bins over the session, smoothed with sigma
    (Methods, Preprocessing of population activity: 50 ms), kept where the dataset has a
    tracking sample (speed above 5 cm/s, the dataset's own filter), sampled every `step`th
    kept 10 ms bin (5 -> 50 ms)."""
    t = ses["t"]
    t0 = t[0] - 0.005
    R = smoothed_rates([u["spikes"] for u in units], t0, t[-1] + 0.01, sigma)
    idx = np.clip(np.round((t - t[0]) / 0.01).astype(int), 0, len(R) - 1)
    keep = idx[::step]
    return R[keep], keep


def epoch_rates(spikes_list, epochs, sigma, step_s=0.05):
    """Sleep population vectors: per epoch, smoothed with sigma and sampled every 50 ms,
    epochs of a type concatenated (Methods, Preprocessing of population activity)."""
    out = []
    for a, b in epochs:
        R = smoothed_rates(spikes_list, a, b, sigma)
        out.append(R[::int(round(step_s / 0.01))])
    return np.concatenate(out) if out else np.zeros((0, len(spikes_list)))


# ----------------------------------------------------------------------------- topology
def zscore(X):
    X = np.asarray(X, float)
    sd = X.std(0)
    sd[sd == 0] = 1
    return (X - X.mean(0)) / sd


def pca(X, dim=6):
    Xc = X - X.mean(0)
    U, S, Vt = np.linalg.svd(Xc, full_matrices=False)
    ev = S ** 2 / np.sum(S ** 2)
    return Xc @ Vt[:dim].T, ev, Vt[:dim]


def _knn_cosine(X, k, block=2000):
    """k nearest neighbours by cosine distance, each point included as its own first
    neighbour (as the authors' argsort over the full matrix gives)."""
    Xn = X / np.linalg.norm(X, axis=1, keepdims=True)
    n = len(X)
    idx = np.zeros((n, k), np.int64)
    dst = np.zeros((n, k), np.float64)
    for a in range(0, n, block):
        D = 1 - Xn[a:a + block] @ Xn.T
        D[np.arange(D.shape[0]), np.arange(a, a + D.shape[0])] = 0
        np.clip(D, 0, None, out=D)
        p = np.argpartition(D, k - 1, axis=1)[:, :k]
        dp = np.take_along_axis(D, p, 1)
        o = np.argsort(dp, 1)
        idx[a:a + block] = np.take_along_axis(p, o, 1)
        dst[a:a + block] = np.take_along_axis(dp, o, 1)
    return idx, dst


def _fuzzy(knn_idx, knn_dst, n):
    """UMAP fuzzy membership strengths, symmetrized (Methods, Preprocessing of population
    activity; the formula given there, with local connectivity 0 as in the authors' code)."""
    from umap.umap_ import smooth_knn_dist, compute_membership_strengths
    sig, rho = smooth_knn_dist(knn_dst.astype(np.float32), float(knn_idx.shape[1]), local_connectivity=0)
    r = compute_membership_strengths(knn_idx.astype(np.int32), knn_dst.astype(np.float32), sig, rho)
    rows, cols, vals = r[0], r[1], r[2]
    M = sparse.coo_matrix((vals, (rows, cols)), shape=(n, n)).tocsr()
    M.eliminate_zeros()
    Mt = M.T.tocsr()
    return (M + Mt - M.multiply(Mt)).tocsr()


def sample_denoising(X, k=1500, n_points=1200):
    """Iteratively pick the point with the strongest summed membership of the remaining
    points' neighbourhoods (Methods, Preprocessing of population activity; k = 1,500,
    1,200 points; cosine distance)."""
    n = len(X)
    idx, dst = _knn_cosine(X, k)
    M = _fuzzy(idx, dst, n)
    F = np.asarray(M.sum(1)).ravel()
    left = np.ones(n, bool)
    inds = np.zeros(n_points, int)
    for j in range(n_points):
        Fm = np.where(left, F, -np.inf)
        i = int(np.argmax(Fm))
        inds[j] = i
        left[i] = False
        row = M.getrow(i)
        F[row.indices] -= row.data
    return inds


def fuzzy_distance(Y, nbs=800):
    """Distance matrix of the reduced cloud: negative log of the fuzzy membership at
    k = 800 (Methods, Preprocessing of population activity)."""
    n = len(Y)
    D = squareform(pdist(Y, "cosine"))
    knn = np.argsort(D, 1)[:, :nbs]
    kd = np.take_along_axis(D, knn, 1)
    M = _fuzzy(knn, kd, n).toarray()
    with np.errstate(divide="ignore"):
        d = -np.log(M)
    np.fill_diagonal(d, 0)
    return d


def barcode(R, n_active=15000, dim=6, k=1500, n_points=1200, nbs=800, maxdim=2, cocycles=False,
            return_all=False):
    """The persistence pipeline of the Methods (Preprocessing of population activity;
    Persistent cohomology): the n_active vectors of highest mean rate, z-scored, six PCs,
    denoised to 1,200 points, fuzzy distances, Ripser with Z47 coefficients."""
    from ripser import ripser
    act = np.sort(np.argsort(R.mean(1))[-n_active:])
    Z = zscore(R[act])
    Y, ev, _ = pca(Z, dim)
    ind = sample_denoising(Y, k, n_points)
    d = fuzzy_distance(Y[ind], nbs)
    fin = d[np.isfinite(d)]
    d[~np.isfinite(d)] = fin.max() * 2
    res = ripser(d, maxdim=maxdim, coeff=47, do_cocycles=cocycles, distance_matrix=True,
                 thresh=fin.max())
    if return_all:
        return res, dict(active=act, ind=ind, dist=d, Z=Z, ev=ev)
    return res["dgms"]


def lifetimes(dgms):
    out = []
    for D in dgms:
        L = D[:, 1] - D[:, 0]
        L = np.where(np.isfinite(L), L, np.inf)
        out.append(np.sort(L)[::-1])
    return out


def roll_shuffle(R, rng):
    """Each cell's rate array rolled by an independent random length (Methods, Persistent
    cohomology)."""
    n = len(R)
    S = np.empty_like(R)
    for j in range(R.shape[1]):
        S[:, j] = np.roll(R[:, j], rng.integers(0, n))
    return S


def toroidal_count(L, thr):
    """Readings of fig1e: (a) exactly two H1 bars and one H2 bar above the shuffle threshold
    (a single 0D bar being the infinite one); (b) at least the two longest H1 and the longest
    H2 bar above it."""
    n1 = int(np.sum(L[1] > thr[1]))
    n2 = int(np.sum(L[2] > thr[2])) if len(L) > 2 else 0
    a = (n1 == 2) and (n2 == 1)
    b = (n1 >= 2) and (n2 >= 1)
    return n1, n2, a, b


# ----------------------------------------------------------------------------- decoding
def decode_coords(res, info, n_points=1200, coeff=47, bars=(0, 1)):
    """Cohomological decoding of the two longest H1 bars (Methods, Cohomological decoding):
    the complex at birth + 0.99 lifetime of the second longest bar, cocycles lifted to
    integers, smoothed by least squares (lsmr), giving circular coordinates on the 1,200
    points. bars: the ranks of the two bars decoded (0 the longest); another pair than the
    two longest is a variant only (the verifier's question whether the third bar was the
    torus's), with the complex taken at the shorter bar of the pair."""
    from scipy.sparse.linalg import lsmr
    d = info["dist"]
    dg = res["dgms"][1]
    L = dg[:, 1] - dg[:, 0]
    order = np.argsort(L)[::-1][list(bars)]
    thr = dg[order[1], 0] + 0.99 * (dg[order[1], 1] - dg[order[1], 0])
    coords = np.zeros((2, n_points))
    iu = np.triu_indices(n_points, 1)
    for c, o in enumerate(order):
        cyc = np.array(res["cocycles"][1][o], dtype=np.int64)
        v = cyc[:, 2].copy()
        v[coeff - v < v] -= coeff
        E = {}
        for (a, b), val in zip(cyc[:, :2], v):
            E[(min(a, b), max(a, b))] = val if a > b else -val  # orientation as authors' d[i1,i0]
        ii, jj = iu
        ok = (d[ii, jj] <= thr) & (d[ii, jj] > 0)
        ii, jj = ii[ok], jj[ok]
        vals = np.array([E.get((a, b), 0) for a, b in zip(ii, jj)], float)
        ne = len(ii)
        A = sparse.coo_matrix((np.r_[-np.ones(ne), np.ones(ne)], (np.r_[np.arange(ne), np.arange(ne)], np.r_[ii, jj])),
                              shape=(ne, n_points)).tocsr()
        f = lsmr(A, vals)[0] % 1
        coords[c] = f
    return coords * 2 * np.pi


def decoder_weights(coords, Zsel):
    """Each cell's distribution over the 1,200 toroidal coordinates, weighted by its z-scored
    rate at those points (Methods, Cohomological decoding)."""
    return np.cos(coords)[None] * Zsel.T[:, None], np.sin(coords)[None] * Zsel.T[:, None]


def decode(Zt, wc, ws, leave_out=None):
    """Toroidal coordinates of z-scored activity vectors Zt (time x cells): the mass centre of
    the summed distributions weighted by the activity."""
    C = np.einsum("tn,nck->tc", Zt, wc)
    S = np.einsum("tn,nck->tc", Zt, ws)
    return np.arctan2(S, C) % (2 * np.pi)


def decode_matrices(coords, Zsel):
    """Per-cell sums of cos and sin of the 1,200 coordinates, weighted by the cell's z-scored
    rate; decoding is then a matrix product."""
    Cc = Zsel.T @ np.cos(coords).T  # cells x 2
    Cs = Zsel.T @ np.sin(coords).T
    return Cc, Cs


def decode_fast(Zt, Cc, Cs, drop=None):
    C = Zt @ Cc
    S = Zt @ Cs
    if drop is not None:
        C = C - Zt[:, [drop]] * Cc[drop]
        S = S - Zt[:, [drop]] * Cs[drop]
    return np.arctan2(S, C) % (2 * np.pi)


def decode_rates(ses, units, sigma=0.015):
    """Activity for decoding: 15 ms Gaussian, 10 ms samples, z-scored, bins with no spike
    from any cell excluded (Methods, Cohomological decoding). Returns z-scored rates, the
    tracking-sample index of each kept bin, and raw counts."""
    t = ses["t"]
    t0 = t[0] - 0.005
    nb = int(np.ceil((t[-1] + 0.01 - t0) / 0.01))
    C = np.zeros((nb, len(units)), np.float32)
    for j, u in enumerate(units):
        s = u["spikes"]
        s = s[(s >= t0) & (s < t0 + nb * 0.01)]
        C[:, j] = np.bincount(((s - t0) / 0.01).astype(int), minlength=nb)[:nb]
    R = ndimage.gaussian_filter1d(C, sigma / 0.01, axis=0, mode="constant")
    idx = np.clip(np.round((t - t[0]) / 0.01).astype(int), 0, nb - 1)
    R, C = R[idx], C[idx]
    keep = C.sum(1) > 0
    return zscore(R[keep]), np.where(keep)[0], C[keep]


# ----------------------------------------------------------------------------- toroidal maps
def torus_map(th, counts, nb=50, smooth=2.75):
    """Toroidal rate map: nb x nb bins of the two angles, 'straightened' by shifting rows by
    (y mod 2)/2 bins (Methods, Toroidal rate map visualization), tiled 3 x 3, smoothed with a
    Gaussian of 2.75 bins (the authors' code, as the claims file gives), centre tile cut out."""
    e = np.linspace(0, 2 * np.pi, nb + 1)
    occ = np.histogram2d(th[:, 0], th[:, 1], [e, e])[0]
    cnt = np.histogram2d(th[:, 0], th[:, 1], [e, e], weights=counts)[0]
    with np.errstate(invalid="ignore", divide="ignore"):
        m = np.where(occ > 0, cnt / occ, 0)
    v = (occ > 0).astype(float)
    T = np.tile(m, (3, 3))
    V = np.tile(v, (3, 3))
    Ts = ndimage.gaussian_filter(T, smooth)
    Vs = ndimage.gaussian_filter(V, smooth)
    with np.errstate(invalid="ignore", divide="ignore"):
        out = (Ts / Vs)[nb:2 * nb, nb:2 * nb]
    return np.nan_to_num(out)


def centre_of_mass(th, counts, nb=50):
    """Preferred toroidal location: the circular mean of the binned toroidal coordinates
    weighted by the cell's mean spike count in each bin (Methods, Preservation of toroidal
    tuning)."""
    e = np.linspace(0, 2 * np.pi, nb + 1)
    c = (e[:-1] + e[1:]) / 2
    occ = np.histogram2d(th[:, 0], th[:, 1], [e, e])[0]
    cnt = np.histogram2d(th[:, 0], th[:, 1], [e, e], weights=counts)[0]
    y = np.where(occ > 0, cnt / np.maximum(occ, 1), 0)
    a1 = np.angle(np.sum(y.sum(1) * np.exp(1j * c)))
    a2 = np.angle(np.sum(y.sum(0) * np.exp(1j * c)))
    return np.array([a1, a2]) % (2 * np.pi)


def torus_distance(c1, c2):
    """L2 norm of the wrapped angular differences (Methods, Preservation of toroidal
    tuning; get_corr_dist in the authors' code), in degrees."""
    d = np.abs(c1 - c2) % (2 * np.pi)
    d = np.minimum(d, 2 * np.pi - d)
    return np.degrees(np.sqrt(np.sum(d ** 2, axis=-1)))


# ----------------------------------------------------------------------------- alignment
def fit_cosine(x, y, theta, box=1.5, nbin=100, rng=None):
    """Fit cos(omega t + k) on a grid rotated by angle th to cos of the mean decoded angle in
    100 x 100 bins of the box, smoothed with sd 1 bin (Methods, Toroidal alignment): grid
    search over omega in [1, 6], phase in [0, 360), angle in [0, 180), 10 steps each, then
    SLSQP. The grid t is the bin centres in units of the box side, so omega is cycles per box
    and the period 1.5 m / omega. Orientation (Methods, Toroidal alignment): sign +1 when
    omega t + k fits the circular mean of the coordinate better than 360 - (omega t + k), else
    -1. Returns omega, phase, angle (degrees), mse, period and sign."""
    from scipy.optimize import minimize
    e = np.linspace(-box / 2, box / 2, nbin + 1)
    S = np.histogram2d(x, y, [e, e], weights=np.sin(theta))[0]
    C = np.histogram2d(x, y, [e, e], weights=np.cos(theta))[0]
    S = ndimage.gaussian_filter(S, 1)
    C = ndimage.gaussian_filter(C, 1)
    occ = np.histogram2d(x, y, [e, e])[0]
    ok = ndimage.gaussian_filter(occ, 1) > 0
    mean_ang = np.arctan2(S, C)[ok]
    target = np.cos(mean_ang)
    g = (np.arange(nbin) + 0.5) / nbin  # bin centres, box in units of its side
    X, Y = np.meshgrid(g, g, indexing="ij")
    X, Y = X[ok], Y[ok]

    def phase(p):
        om, ph, th = p
        u = X * np.cos(np.radians(th)) + Y * np.sin(np.radians(th))
        return 2 * np.pi * om * u + np.radians(ph)

    def f(p):
        return np.mean((np.cos(phase(p)) - target) ** 2)
    grid = [(om, ph, th) for om in np.linspace(1, 6, 10) for ph in np.linspace(0, 360, 10, endpoint=False)
            for th in np.linspace(0, 180, 10, endpoint=False)]
    p0 = min(grid, key=f)
    r = minimize(f, p0, method="SLSQP")
    for _ in range(3):  # SLSQP can stop early on this surface; restart it from where it stopped
        r2 = minimize(f, r.x, method="SLSQP")
        if r2.fun >= r.fun - 1e-6:
            break
        r = r2
    om, ph, th = r.x
    ps = phase(r.x)
    sign = 1 if np.mean(np.cos(mean_ang - ps)) >= np.mean(np.cos(mean_ang + ps)) else -1
    # the wave's direction is reported as an angle in [0, 180) with a positive omega; a negative
    # omega, or an angle moved by an odd multiple of 180 degrees, reverses it
    if om < 0:
        sign = -sign
    if int(np.floor(th / 180)) % 2:
        sign = -sign
    return dict(omega=abs(om), phase=ph, angle=th % 180, mse=r.fun, period=box / abs(om), sign=sign)


def canonical_map(f1, f2):
    """The Methods' realignment of a parametrization from the cosine fits of its two coordinates
    (Methods, Toroidal alignment): each coordinate reoriented to the same (clockwise) orientation,
    the coordinate with the larger cos(theta) taken as the first, and when the two directions
    differ by more than 90 degrees the second replaced by the sum of the two (the 60 degree
    partner). Returns the integer matrix M with canonical coordinates = (theta @ M.T) mod 2 pi."""
    M = np.diag([f1["sign"], f2["sign"]]).astype(int)
    a = [f1["angle"], f2["angle"]]
    if np.cos(np.radians(a[1])) > np.cos(np.radians(a[0])):
        M = M[::-1]
        a = a[::-1]
    if abs(a[0] - a[1]) > 90:
        M = np.array([M[0], M[1] + M[0]])
    return M


def methods_align(ref_on_data, own_on_data, M_ref, M_own):
    """Origin of a parametrization's canonical coordinates aligned to the reference OF
    parametrization by subtracting the mean angular difference between the two decoded from the
    same activity (Methods, Toroidal alignment). Returns the transforms of the reference and of
    the other parametrization's coordinates into the common frame, and the mean residual
    1 - cos."""
    r = (ref_on_data @ M_ref.T) % (2 * np.pi)
    o = (own_on_data @ M_own.T) % (2 * np.pi)
    off = np.angle(np.mean(np.exp(1j * (r - o)), 0))
    res = float(np.mean(1 - np.cos(r - o - off)))
    return (lambda x: (x @ M_ref.T) % (2 * np.pi)), (lambda x: (x @ M_own.T + off) % (2 * np.pi)), res


def rhombus(fit1, fit2):
    """Angle between the two decoded axes and the side lengths (periods). An angle above 90
    degrees is mapped to its 60 degree partner (Methods, Toroidal alignment)."""
    d = abs(fit1["angle"] - fit2["angle"]) % 180
    d = min(d, 180 - d)
    return d, fit1["period"], fit2["period"]


# ----------------------------------------------------------------------------- information
def skaggs_info(cov, counts, edges, dt=0.01):
    """Information per spike over 15 x 15 bins (Methods, Information content; Skaggs)."""
    occ = np.histogram2d(cov[:, 0], cov[:, 1], edges)[0]
    cnt = np.histogram2d(cov[:, 0], cov[:, 1], edges, weights=counts)[0]
    p = occ / occ.sum()
    with np.errstate(invalid="ignore", divide="ignore"):
        f = np.where(occ > 0, cnt / (occ * dt), 0)
    fm = counts.sum() / (len(counts) * dt)
    with np.errstate(invalid="ignore", divide="ignore"):
        term = np.where(f > 0, p * f / fm * np.log2(f / fm), 0)
    return float(np.nansum(term))



# ----------------------------------------------------------------------------- deviance explained
def bin_index(cov, edges, nb=15):
    """Bin of each sample on an nb x nb grid (Methods, Deviance explained: 15 x 15 bins of the
    covariate), samples on or outside the edges put in the border bins."""
    i = np.clip(np.digitize(cov[:, 0], edges) - 1, 0, nb - 1)
    j = np.clip(np.digitize(cov[:, 1], edges) - 1, 0, nb - 1)
    return i * nb + j


def grid_pairs(nb=15, periodic=False):
    """Neighbour pairs of the nb x nb bins (4-neighbourhood) for the smoothness penalty; on the
    torus the grid wraps (assumption: the torus has no edge, so its border bins are neighbours)."""
    idx = np.arange(nb * nb).reshape(nb, nb)
    if periodic:
        a = np.r_[idx.ravel(), idx.ravel()]
        b = np.r_[np.roll(idx, -1, 0).ravel(), np.roll(idx, -1, 1).ravel()]
    else:
        a = np.r_[idx[:-1].ravel(), idx[:, :-1].ravel()]
        b = np.r_[idx[1:].ravel(), idx[:, 1:].ravel()]
    return a, b


def glm_fit(K, n, gamma, pairs):
    """Poisson GLM on one-hot bins with a smoothness penalty (Methods, Deviance explained):
    minimizes sum_t (mu_t - k_t log mu_t) + gamma * sum over neighbour pairs (beta_i - beta_j)^2,
    mu_t = exp(beta of the sample's bin). With one-hot bins the likelihood depends on the data
    only through each bin's spike count K and sample count n, so the fit uses those. Initialized
    at zero and fitted with L-BFGS-B (gtol 1e-5), as the Methods say; the two gradient-descent
    iterations before and after are left out (a standard choice: the cost is convex, so they do
    not move the optimum)."""
    from scipy.optimize import minimize
    a, b = pairs

    def f(beta):
        e = np.exp(beta)
        d = beta[a] - beta[b]
        cost = np.sum(n * e - K * beta) + gamma * np.sum(d * d)
        g = n * e - K
        g = g + 2 * gamma * (np.bincount(a, d, len(beta)) - np.bincount(b, d, len(beta)))
        return cost, g

    r = minimize(f, np.zeros(len(K)), jac=True, method="L-BFGS-B", options=dict(gtol=1e-5, maxiter=2000))
    return r.x


def cv_loglik(bins, k, folds, gammas, pairs, nbins=225):
    """Cross-validated Poisson log likelihoods (summed over the held-out folds) of the fitted
    model for each gamma, of the null model (training mean) and of the saturated model (mu = k).
    folds: fold number of each sample (three folds, Methods)."""
    from scipy.special import gammaln
    k = k.astype(float)
    lf = gammaln(k + 1)
    ll_p = np.zeros(len(gammas))
    ll_0 = 0.0
    for f_ in np.unique(folds):
        tr, te = folds != f_, folds == f_
        K = np.bincount(bins[tr], k[tr], nbins)
        n = np.bincount(bins[tr], minlength=nbins).astype(float)
        Kt = np.bincount(bins[te], k[te], nbins)
        nt = np.bincount(bins[te], minlength=nbins).astype(float)
        for gi, g in enumerate(gammas):
            beta = glm_fit(K, n, g, pairs)
            ll_p[gi] += np.sum(Kt * beta - nt * np.exp(beta))
        m0 = max(k[tr].mean(), 1e-12)
        ll_0 += k[te].sum() * np.log(m0) - te.sum() * m0
    with np.errstate(divide="ignore", invalid="ignore"):
        ll_s = np.sum(np.where(k > 0, k * np.log(np.where(k > 0, k, 1)), 0) - k)
    s_lf = lf.sum()
    return ll_p - s_lf, ll_0 - s_lf, ll_s - s_lf


def deviance_explained(ll_p, ll_0, ll_s):
    """(ll_p - ll_0) / (ll_s - ll_0) (Methods, Deviance explained)."""
    return (ll_p - ll_0) / (ll_s - ll_0)


# ----------------------------------------------------------------------------- spike trains
def temporal_acorr(spikes, window=0.2, bin=0.001, sigma_ms=4.0):
    """Temporal autocorrelogram of lags 0..window in 1 ms bins, divided by the zero-lag bin
    which is then set to zero, Gaussian smoothed (Methods, Classification of grid cells)."""
    s = np.sort(spikes)
    nb = int(round(window / bin))
    h = np.zeros(nb + 1)
    for k in range(1, 200):
        if k >= len(s):
            break
        d = s[k:] - s[:-k]
        d = d[d <= window + bin / 2]
        if d.size == 0:
            break
        h += np.bincount(np.round(d / bin).astype(int), minlength=nb + 1)[:nb + 1]
    # zero-lag bin: the paper divides by it then sets it to zero; with distinct spikes the
    # zero-lag count is the number of spikes (each spike with itself).
    h[0] = len(s)
    h = h / h[0]
    h[0] = 0
    if sigma_ms > 0:
        h = ndimage.gaussian_filter1d(h, sigma_ms * 0.001 / bin, mode="nearest")
    return h


def first_peak(a):
    """Latency (ms, 1 ms bins) of the first local maximum of an autocorrelogram after lag 0
    (Fig. 4g, 'latency of first autocorrelogram peak'); the global maximum when there is none."""
    d = np.diff(a[1:])
    k = np.where((d[:-1] > 0) & (d[1:] <= 0))[0]
    return float(k[0] + 2) if k.size else float(np.argmax(a[1:]) + 1)


# ----------------------------------------------------------------------------- parallel barcodes
_JOBS = {}


def _run_job(args):
    key, shuffle_seed, maxdim = args
    import time as _t
    t = _t.time()
    R = _JOBS[key]
    if shuffle_seed is not None:
        R = roll_shuffle(R, np.random.default_rng(list(shuffle_seed) if isinstance(shuffle_seed, tuple) else shuffle_seed))
    L = lifetimes(barcode(R, maxdim=maxdim))
    return key, shuffle_seed, L, _t.time() - t


def run_barcodes(jobs, shuffles, workers=4):
    """Barcode of each job's rate matrix (dimensions 0 to 2) and of its rolled shuffles, in
    parallel processes (fork). shuffles[key] is a list of (seed, maxdim): each shuffle rolls
    every cell by a length drawn from np.random.default_rng(seed) and is run to maxdim (2, or 1
    for time: a dimension-2 run takes about 70 s, a dimension-1 run about 10 s). Returns
    {key: {"real": lifetimes, seed: lifetimes}} and run times."""
    import multiprocessing as mp
    _JOBS.clear()
    _JOBS.update(jobs)
    tasks = [(k, None, 2) for k in jobs] + [(k, s, d) for k in jobs for s, d in shuffles[k]]
    tasks.sort(key=lambda x: -x[2])
    out = {k: {} for k in jobs}
    times = []
    with mp.get_context("fork").Pool(workers) as pool:
        for key, s, L, dt in pool.imap_unordered(_run_job, tasks):
            out[key]["real" if s is None else s] = L
            times.append(dt)
    _JOBS.clear()
    return out, times


# ----------------------------------------------------------------------------- parametrizations
def parametrize(R, n_active=15000, bars=(0, 1)):
    """Toroidal parametrization of one module and condition: the persistence pipeline with
    cocycles up to dimension 1 (the decoding uses only the H1 bars, as the authors' decoding
    notebook does, maxdim = 1), cohomological decoding of the two longest H1 bars, and each
    cell's cos and sin sums over the 1,200 points weighted by its z-scored rate there
    (Methods, Cohomological decoding)."""
    res, info = barcode(R, n_active=n_active, maxdim=1, cocycles=True, return_all=True)
    coords = decode_coords(res, info, bars=bars)
    Zsel = zscore(R[info["active"]][info["ind"]])
    Cc, Cs = decode_matrices(coords, Zsel)
    L = lifetimes(res["dgms"])
    return dict(Cc=Cc, Cs=Cs, h1=L[1][:3])


def parametrize_pairs(R, pairs, n_active=15000):
    """As parametrize, from one persistence run, for each pair of H1 bar ranks in pairs
    (variant: whether another pair than the two longest bars gives the torus)."""
    res, info = barcode(R, n_active=n_active, maxdim=1, cocycles=True, return_all=True)
    Zsel = zscore(R[info["active"]][info["ind"]])
    L = lifetimes(res["dgms"])
    out = {}
    for bars in pairs:
        Cc, Cs = decode_matrices(decode_coords(res, info, bars=bars), Zsel)
        out[tuple(bars)] = dict(Cc=Cc, Cs=Cs, h1=L[1][:3])
    return out


def epoch_decode_rates(spikes_list, epochs, sigma=0.015):
    """Sleep activity for decoding: 15 ms Gaussian, 10 ms samples within each epoch, epochs
    concatenated, z-scored, bins with no spike from any cell excluded. Returns z-scored rates
    and raw counts."""
    Rs, Cs = [], []
    for a, b in epochs:
        nb = int(np.ceil((b - a) / 0.01))
        C = np.zeros((nb, len(spikes_list)), np.float32)
        for j, s in enumerate(spikes_list):
            s = s[(s >= a) & (s < a + nb * 0.01)]
            C[:, j] = np.bincount(((s - a) / 0.01).astype(int), minlength=nb)[:nb]
        Rs.append(ndimage.gaussian_filter1d(C, sigma / 0.01, axis=0, mode="constant"))
        Cs.append(C)
    R = np.concatenate(Rs)
    C = np.concatenate(Cs)
    keep = C.sum(1) > 0
    return zscore(R[keep]), C[keep]


def leave_one_out_coords(Z, P, j):
    """Decoded coordinates without cell j (Methods, Cohomological decoding)."""
    C = Z @ P["Cc"] - Z[:, [j]] * P["Cc"][j]
    S = Z @ P["Cs"] - Z[:, [j]] * P["Cs"][j]
    return np.arctan2(S, C) % (2 * np.pi)


def _torus_maps():
    out = []
    for swap in (False, True):
        for s1 in (1, -1):
            for s2 in (1, -1):
                for k in (-1, 0, 1):
                    for kpos in (0, 1):
                        M = np.array([[0, 1], [1, 0]]) if swap else np.eye(2, dtype=int)
                        M = np.diag([s1, s2]) @ M
                        Sh = np.eye(2, dtype=int)
                        Sh[kpos, 1 - kpos] = k
                        out.append(Sh @ M)
    uniq = []
    for M in out:
        if not any((M == U).all() for U in uniq):
            uniq.append(M)
    return uniq


TORUS_MAPS = _torus_maps()


def align(ref, th):
    """Alignment of one parametrization's coordinates to a reference frame (assumption; the
    Methods align origins by the mean angular difference to the reference OF parametrization
    applied to the same data, Toroidal alignment): over the automorphisms of the torus that
    swap the axes, reverse them and shear one by the other, and a translation, choose the one
    that best matches the reference coordinates of the same activity. Returns a function and
    the mean residual 1 - cos."""
    best = None
    for M in TORUS_MAPS:
        t2 = (th @ M.T) % (2 * np.pi)
        off = np.angle(np.mean(np.exp(1j * (ref - t2)), 0))
        res = float(np.mean(1 - np.cos(ref - t2 - off)))
        if best is None or res < best[0]:
            best = (res, M, off)
    res, M, off = best
    return (lambda x: (x @ M.T + off) % (2 * np.pi)), res


# ----------------------------------------------------------------------------- cell classes
def class_cells(OF, mods):
    """Cells of the classification (Methods, Classification of grid cells): the pure and
    conjunctive grid cells of the six modules in the OF of day 2 for rat R and the OF of rats Q
    and S. mods: {module: (recording, cluster)}. Returns [(module, recording, unit)]."""
    return [(mname, rec, u) for mname, (rec, m) in mods.items() for u in OF[rec]["units"]
            if u["module"] == m and u["isGrid"]]


def tomato_classes(A, k=80, n_clusters=None, symmetric=False):
    """ToMATo (Gudhi) on autocorrelograms A (Methods, Classification of grid cells): cosine
    distances, the 80 nearest neighbours as graph, density exp(-sum of neighbour distances).
    The number of clusters is at the largest gap of the prominence diagram (criterion) unless
    given. symmetric: the k-NN graph made symmetric (each edge in both lists), a variant.
    Returns labels, number of clusters, prominences and the number of raw modes."""
    from gudhi.clustering.tomato import Tomato
    D = cdist(A, A, "cosine")
    nn = np.argsort(D, 1)[:, 1:k + 1]
    dens = np.exp(-np.take_along_axis(D, nn, 1).sum(1))
    graph = [list(r) for r in nn]
    if symmetric:
        sets = [set(r) for r in graph]
        for i, r in enumerate(graph):
            for j in r:
                sets[j].add(i)
        graph = [sorted(s) for s in sets]
    tm = Tomato(graph_type="manual", density_type="manual")
    tm.fit(graph, weights=dens)
    dg = tm.diagram_
    prom = np.sort(dg[:, 0] - dg[:, 1])[::-1] if len(dg) else np.array([])
    n_raw = int(tm.n_leaves_)
    if n_clusters is None:
        n_clusters = int(np.argmax(-np.diff(prom)) + 2) if len(prom) > 1 else 1 + len(prom)
    tm.n_clusters_ = min(n_clusters, n_raw)
    return tm.labels_, n_clusters, prom, n_raw


def name_classes(A, lab, window):
    """T: the cluster with the highest theta modulation (mean at 100-140 ms over mean at 50-80 ms;
    85-100 over 50-70 ms for the 100 ms window); B: of the others, the highest short-lag peak
    (mean of lags 1-10 ms over the mean of the autocorrelogram); N: any remaining one (standard
    choice: the classes are named from their autocorrelograms, Fig. 4e)."""
    lags = np.arange(A.shape[1])
    k = sorted(set(lab))
    burst = {c: A[lab == c][:, 1:11].mean() / A[lab == c].mean() for c in k}
    if window >= 0.14:
        hi, lo = (lags >= 100) & (lags <= 140), (lags >= 50) & (lags <= 80)
    else:
        hi, lo = (lags >= 85) & (lags <= 100), (lags >= 50) & (lags <= 70)
    theta = {c: A[lab == c][:, hi].mean() / A[lab == c][:, lo].mean() for c in k}
    tcl = max(k, key=theta.get)
    rest = [c for c in k if c != tcl]
    b = max(rest, key=burst.get) if rest else None
    names = {c: "T" if c == tcl else ("B" if c == b else "N") for c in k}
    return names, burst, theta
