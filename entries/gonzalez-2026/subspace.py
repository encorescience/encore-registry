"""Loading and subspace measures for dandiset 001695 (Gonzalez, Voroslakos et al. 2026).

Where each parameter comes from:
- Cells: claims file, opening comment ("Cells"), from the Methods, Preprocessing single unit
  spiking, and the code: putative pyramidal cells (`cell_type == "Pyramidal Cell"`) in the
  hippocampus; in RSC every unit not labelled narrow interneuron (the Methods divide RSC cells
  into pyramidal cells and narrow interneurons only, and this rule gives the paper's 708 and
  119 RSC cells).
- Spike trains: counts in 0.8 ms bins (1250 Hz), convolved with a Gaussian window of 250
  samples and 2.5 ms SD, scaled to rate, zero-variance cells dropped, z-scored; claims file,
  opening comment ("Spike trains"), from the paper's code and Results.
- Maze epoch: the span of the position timestamps, bins with speed above 2.5 cm/s (speed
  repeated from 25 Hz to 1250 Hz); claims file, opening comment ("Maze epoch"), from the code.
  For the two-maze sessions, maze 1 and maze 2 are the position samples before and after the
  one gap of more than 1 s (an assumption: the files carry no maze label; the Extended Data
  Fig. 18a legend describes "a <5-minute intermission" between the mazes).
- pCCA: residual covariances of X and Y after least-squares regression on Z, a ridge of 1e-3
  on the diagonal, eigenvectors of Sxx^-1 Sxy Syy^-1 Syx (claims file, opening comment, "pCCA",
  from partial_CCA 0.1.0). All fits here are computed from one covariance matrix of all cells
  of the epoch (`Gram`), which gives the same residual covariances as regressing the binned
  data, since the data are centred (an identity, not a choice).
- Surrogates: 100 circular shifts of X by a uniform random number of bins in [1, T-1], the
  first canonical correlation of each refit (Methods, Surrogate analysis); a dimension is
  significant when its correlation exceeds the 95th percentile of the surrogates. The range
  of the shift is not given; the uniform range over the whole epoch is a standard choice.
  Circular shifting leaves X'X unchanged, so only the lagged X'Y and X'Z are recomputed.
- Principal angles: weight columns normalised, QR, scipy.linalg.subspace_angles (claims file,
  opening comment, "Principal angles", from the code and the Methods, Rotation between
  subspaces).
- Trials (fig2d): a trial is one run from one water well to the other (claims file,
  fig2d-cross-maze-generalization). The files have no trial table, so a trial is taken from
  position: from the last sample in one end zone of the track to the first sample in the other,
  the end zones being the outer 15% of the 1st to 99th percentile range of position along the
  track (a standard choice; the zones only need to separate the two ends).
"""

from __future__ import annotations

import functools
import os

import h5py
import numpy as np
import remfile
import requests
from scipy import linalg
from scipy.ndimage import convolve1d

DANDISET = "001695"
VERSION = "0.260319.2023"
API = "https://api.dandiarchive.org/api"

FS = 1250.0                 # bins per second (0.8 ms)
SD_MS = 2.5                 # Gaussian kernel SD in ms (code; Results)
WIN = 250                   # kernel length in samples (code)
SPEED_MIN = 2.5             # cm/s (code)
RIDGE = 1e-3                # partial_CCA 0.1.0
N_SURR = 100                # Methods, Surrogate analysis
PYR = "Pyramidal Cell"
NARROW = "Narrow Interneuron"


@functools.lru_cache(maxsize=1)
def assets():
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=200"
    res = requests.get(url, timeout=60)
    res.raise_for_status()
    return {a["path"]: a["asset_id"] for a in res.json()["results"]}


def open_file(path):
    """Stream one NWB file at the pinned version (h5py over remfile; nothing is written to disk)."""
    aid = assets()[path]
    url = requests.head(f"{API}/assets/{aid}/download/", allow_redirects=True, timeout=60).url
    return h5py.File(remfile.File(url), "r")


def _str(a):
    return np.array([x.decode() if isinstance(x, bytes) else str(x) for x in a])


def gaussian_kernel(sd_ms=SD_MS, win=WIN, fs=FS):
    """Gaussian window of `win` samples, SD in ms, normalised to unit sum and scaled to rate (Hz)."""
    sd = sd_ms / 1000 * fs
    x = np.arange(win) - (win - 1) / 2
    k = np.exp(-0.5 * (x / sd) ** 2)
    return k / k.sum() * fs


def trimmed(k):
    """The kernel without the tail entries below float32 resolution (1e-8 of the peak).

    This only removes terms that cannot change a float32 sum; it makes convolution 7 times faster."""
    keep = k > 1e-8 * k.max()
    return k[keep]


class Session:
    """One NWB file: units, behaviour and sleep states, read once."""

    def __init__(self, path, behaviour_shift=0.0):
        """behaviour_shift: seconds subtracted from the position and speed timestamps (0 in every
        main analysis; 6 for the check of sub-M05 20240731, whose behaviour clock runs about 6 s
        ahead of the spikes, see the finding in maze_subspaces.ipynb)."""
        self.path = path
        f = open_file(path)
        self.subject = path.split("/")[0].replace("sub-", "")
        self.name = path.split("/")[1].split("_")[1].replace("ses-", "")[:8]
        self.description = f["session_description"][()].decode()
        self.groups = {g: sorted(f[g].keys()) for g in ("intervals", "processing", "acquisition", "stimulus")
                       if g in f}
        u = f["units"]
        self.area = _str(u["cell_area"][:])
        self.ctype = _str(u["cell_type"][:])
        self.unit_id = u["id"][:]
        self.y = u["y_position_probe"][:]
        self.x = u["x_position_probe"][:]
        self.burst_index = u["burstIndex_Mizuseki2012"][:]
        self.firing_rate = u["firing_rate"][:]
        idx = u["spike_times_index"][:]
        st = u["spike_times"][:]
        self.spikes = np.split(st, idx[:-1])
        self.waveforms = np.split(u["waveforms"][:, 0], u["waveforms_index"][:][:-1])
        self.pos = self.pos_t = self.speed = None
        if "processing/behavior" in f:
            b = f["processing/behavior"]
            self.pos = b["AnimalPosition/Position/data"][:]
            self.pos_t = b["AnimalPosition/Position/timestamps"][:] - behaviour_shift
            self.speed = b["Speed/data"][:]
            self.speed_t = b["Speed/timestamps"][:] - behaviour_shift
        self.states = None
        if "intervals/SleepStates" in f:
            g = f["intervals/SleepStates"]
            self.states = dict(label=_str(g["state"][:]), start=g["start_time"][:], stop=g["stop_time"][:])
        self.odor = None
        if "intervals/Odor Stimulus" in f:
            g = f["intervals/Odor Stimulus"]
            self.odor = dict(start=g["start_time"][:], stop=g["stop_time"][:], stimulus=_str(g["stimulus"][:]))
        self.t_end = max(s[-1] for s in self.spikes if len(s))
        f.close()

    # ---- session kind and epochs -------------------------------------------------
    @property
    def gaps(self):
        if self.pos_t is None:
            return np.array([], int)
        return np.where(np.diff(self.pos_t) > 1.0)[0]

    @property
    def kind(self):
        d = self.description.lower()
        if "sinaps" in d:
            return "sinaps"
        if "odor" in d:
            return "odor"
        if "maze" in d:
            return "two_maze" if len(self.gaps) == 1 else "novel"
        return "other"

    def maze_spans(self):
        """[(t0, t1)] of each maze: one for novel sessions, two for two-maze sessions."""
        t = self.pos_t
        if len(self.gaps) == 0:
            return [(t[0], t[-1])]
        g = self.gaps[0]
        return [(t[0], t[g]), (t[g + 1], t[-1])]

    def state_intervals(self, label, t0=-np.inf, t1=np.inf):
        s = self.states
        m = (s["label"] == label) & (s["start"] >= t0) & (s["stop"] <= t1)
        return np.c_[s["start"][m], s["stop"][m]]

    def sleep_epochs(self):
        """Pre- and post-maze NREM and the ripples within them (claims file, opening comment, Sleep)."""
        m0, m1 = self.pos_t[0], self.pos_t[-1]
        out = {}
        rip = self.state_intervals("Ripple")
        for name, (a, b) in dict(pre=(-np.inf, m0), post=(m1, np.inf)).items():
            nrem = self.state_intervals("NREM", a, b)
            inside = np.zeros(len(rip), bool)
            for s0, s1 in nrem:
                inside |= (rip[:, 0] >= s0) & (rip[:, 1] <= s1)
            out[name] = dict(nrem=nrem, ripple=rip[inside])
        return out

    def cells(self, area, rule=None):
        """Units of a region. rule None: pyramidal cells, and in RSC every unit not labelled
        narrow interneuron (module docstring, Cells)."""
        if rule is None:
            rule = "not_narrow" if area == "RSC" else "pyr"
        if rule == "pyr":
            return np.where((self.area == area) & (self.ctype == PYR))[0]
        if rule == "not_narrow":
            return np.where((self.area == area) & (self.ctype != NARROW))[0]
        raise ValueError(rule)


# ---- binning ------------------------------------------------------------------------
def bin_mask(intervals, t0, n):
    """Boolean mask over n bins starting at t0 (s) that are inside any interval."""
    m = np.zeros(n, bool)
    for a, b in intervals:
        i0 = max(int(np.ceil((a - t0) * FS)), 0)
        i1 = min(int(np.floor((b - t0) * FS)), n)
        if i1 > i0:
            m[i0:i1] = True
    return m


def speed_mask(ses, t0, t1):
    """Bins of [t0, t1) whose speed (repeated from the 25 Hz samples) is above 2.5 cm/s."""
    n = int(np.floor((t1 - t0) * FS))
    tb = t0 + np.arange(n) / FS
    j = np.clip(np.searchsorted(ses.speed_t, tb, side="right") - 1, 0, len(ses.speed) - 1)
    return ses.speed[j] > SPEED_MIN


def smoothed(spikes, t0, n, kernel):
    """Smoothed rate of one spike train over n bins from t0, float32."""
    i = np.floor((spikes - t0) * FS).astype(np.int64)
    i = i[(i >= 0) & (i < n)]
    c = np.bincount(i, minlength=n).astype(np.float32)
    return convolve1d(c, trimmed(kernel).astype(np.float32), mode="constant")


def activity(ses, units, t0, t1, mask=None, sd_ms=SD_MS, return_sd=False):
    """Matrix (bins x cells) of smoothed rates in [t0, t1), keeping only `mask` bins, z-scored.

    Returns (Z, keep) where keep marks the cells with non-zero variance (dropped otherwise,
    as the code does); with return_sd, also the SD (Hz) of the kept cells' rates."""
    n = int(np.floor((t1 - t0) * FS))
    k = gaussian_kernel(sd_ms)
    nb = int(mask.sum()) if mask is not None else n
    M = np.empty((nb, len(units)), np.float32)
    for j, u in enumerate(units):
        r = smoothed(ses.spikes[u], t0, n, k)
        M[:, j] = r[mask] if mask is not None else r
    mu = np.zeros(M.shape[1])
    sq = np.zeros(M.shape[1])
    for i in range(0, nb, 200000):           # in chunks, to avoid a float64 copy of M
        B = M[i:i + 200000].astype(np.float64)
        mu += B.sum(0)
        sq += (B ** 2).sum(0)
    mu /= nb
    sd = np.sqrt(np.clip(sq / nb - mu ** 2, 0, None))
    keep = sd > 0
    if not keep.all():
        M = M[:, keep]
    M -= mu[keep].astype(np.float32)
    M /= sd[keep].astype(np.float32)
    if return_sd:
        return M, keep, sd[keep]
    return M, keep


# ---- covariance and pCCA ------------------------------------------------------------
class Gram:
    """Covariance of z-scored activity, with chunk sums for refits on sub-windows."""

    def __init__(self, M, n_chunks=200):
        T = M.shape[0]
        self.T = T
        edges = np.linspace(0, T, n_chunks + 1).astype(int)
        self.edges = edges
        self.S = np.empty((n_chunks, M.shape[1], M.shape[1]))
        self.s = np.empty((n_chunks, M.shape[1]))
        for c in range(n_chunks):
            B = M[edges[c]:edges[c + 1]].astype(np.float64)
            self.S[c] = B.T @ B
            self.s[c] = B.sum(0)
        self.C = self.cov(np.arange(n_chunks))

    def cov(self, chunks):
        """Correlation matrix over the given chunks (re-z-scored within them)."""
        chunks = np.asarray(chunks)
        n = (self.edges[chunks + 1] - self.edges[chunks]).sum()
        S = self.S[chunks].sum(0)
        m = self.s[chunks].sum(0) / n
        C = (S - n * np.outer(m, m)) / (n - 1)
        d = np.sqrt(np.clip(np.diag(C), 1e-12, None))
        C = C / np.outer(d, d)
        np.fill_diagonal(C, 1.0)     # a cell silent in these chunks: uncorrelated, unit variance
        return C


def pcca_from_cov(C, ix, iy, iz=None, ridge=RIDGE, Cxy=None, Cxz=None):
    """pCCA of X (cells ix) and Y (cells iy) given Z (cells iz) from a covariance matrix.

    Returns (rho, Wx, Wy) with dimensions ordered by canonical correlation and unit-norm
    weight columns. iz None or empty gives standard CCA. Cxy, Cxz replace the X-Y and X-Z
    blocks (lagged blocks for surrogates)."""
    Cxx = C[np.ix_(ix, ix)]
    Cyy = C[np.ix_(iy, iy)]
    Cxy = C[np.ix_(ix, iy)] if Cxy is None else Cxy
    if iz is not None and len(iz):
        Czz = C[np.ix_(iz, iz)]
        Cxz = C[np.ix_(ix, iz)] if Cxz is None else Cxz
        Cyz = C[np.ix_(iy, iz)]
        P = np.linalg.pinv(Czz)
        Cxx = Cxx - Cxz @ P @ Cxz.T
        Cyy = Cyy - Cyz @ P @ Cyz.T
        Cxy = Cxy - Cxz @ P @ Cyz.T
    Cxx = Cxx + ridge * np.eye(len(ix))
    Cyy = Cyy + ridge * np.eye(len(iy))
    # symmetric form: whiten X and Y, SVD of the whitened cross-covariance
    Lx = np.linalg.cholesky(Cxx)
    Ly = np.linalg.cholesky(Cyy)
    K = linalg.solve_triangular(Lx, linalg.solve_triangular(Ly, Cxy.T, lower=True).T, lower=True)
    U, s, Vt = np.linalg.svd(K, full_matrices=False)
    Wx = linalg.solve_triangular(Lx.T, U, lower=False)
    Wy = linalg.solve_triangular(Ly.T, Vt.T, lower=False)
    Wx /= np.linalg.norm(Wx, axis=0)
    Wy /= np.linalg.norm(Wy, axis=0)
    # sign: make the largest-magnitude X weight of each dimension positive, Y to match
    sg = np.sign(Wx[np.abs(Wx).argmax(0), np.arange(Wx.shape[1])])
    return s, Wx * sg, Wy * sg


def lagged_cross(X, W, shift):
    """X_shifted' W / (T - 1) for a circular shift of the rows of X by `shift` bins."""
    T = X.shape[0]
    out = X[: T - shift].T @ W[shift:] + X[T - shift:].T @ W[:shift]
    return out.astype(np.float64) / (T - 1)


def surrogate_first_rho(M, C, pairs, rng, n=N_SURR):
    """First canonical correlation under n circular shifts of X, for several fits that share X.

    pairs: dict name -> (ix, iy, iz) with the same ix, a contiguous range of columns (the
    matrices are built region by region). iz None is CCA. Returns (dict name -> array (n,),
    shifts). X is a view of M, so that no copy of the data is made."""
    ix = next(iter(pairs.values()))[0]
    assert np.all(np.diff(ix) == 1)
    X = M[:, ix[0]:ix[-1] + 1]
    T = M.shape[0]
    out = {k: np.empty(n) for k in pairs}
    shifts = rng.integers(1, T, size=n)
    # only the Y and Z columns are needed; they form contiguous runs of M (views, no copy)
    need = np.unique(np.concatenate([np.r_[iy, iz] if iz is not None and len(iz) else iy
                                     for _, iy, iz in pairs.values()]))
    runs = np.split(need, np.where(np.diff(need) != 1)[0] + 1)
    L = np.zeros((len(ix), M.shape[1]))
    for i, sh in enumerate(shifts):
        for r in runs:
            L[:, r[0]:r[-1] + 1] = lagged_cross(X, M[:, r[0]:r[-1] + 1], int(sh))
        for k, (_, iy, iz) in pairs.items():
            Cxz = L[:, iz] if iz is not None and len(iz) else None
            out[k][i] = pcca_from_cov(C, ix, iy, iz, Cxy=L[:, iy], Cxz=Cxz)[0][0]
    return out, shifts


def n_significant(rho, surr):
    return int(np.sum(rho > np.percentile(surr, 95)))


def max_angle(A, B, which="max"):
    """Largest (or smallest) principal angle in degrees between the column spaces of A and B."""
    qa = np.linalg.qr(A / np.linalg.norm(A, axis=0))[0]
    qb = np.linalg.qr(B / np.linalg.norm(B, axis=0))[0]
    ang = np.degrees(linalg.subspace_angles(qa, qb))
    return ang.max() if which == "max" else ang.min()


def magnitude(W, k, rule="abs_max"):
    """Weight magnitude of each cell over the first k dimensions.

    abs_max: largest absolute weight (Figure 1e legend); code: |max of signed weights|."""
    W = W[:, : max(k, 1)]
    if rule == "abs_max":
        return np.abs(W).max(1)
    return np.abs(W.max(1))


def gini(x):
    """Gini coefficient times N/(N-1) (Methods, Subspace weight magnitude inequality)."""
    x = np.sort(np.asarray(x, float))
    N = len(x)
    i = np.arange(1, N + 1)
    G = np.sum((2 * i - N - 1) * x) / (N ** 2 * x.mean())
    return G * N / (N - 1)


def members(w, q_hi=75, q_lo=25):
    """Members (|w| above the 75th percentile) and non-members (below the 25th)."""
    a = np.abs(w)
    return a > np.percentile(a, q_hi), a < np.percentile(a, q_lo)


def set_threads(n=None):
    """Number of BLAS threads (all CPUs by default)."""
    from threadpoolctl import threadpool_limits
    threadpool_limits(n or os.cpu_count())


# ---- per-session analyses -------------------------------------------------------------
NP_PAIRS = {  # name: (X, Y, Z); Z is the third region (claims file, opening comment, pCCA)
    "CA1-CA3": ("CA1", "CA3", "RSC"),
    "CA1-RSC": ("CA1", "RSC", "CA3"),
    "CA3-RSC": ("CA3", "RSC", "CA1"),
}


def raw_cov(G, chunks):
    """Covariance over the given chunks of the session-z-scored data (not re-normalised)."""
    chunks = np.asarray(chunks)
    n = (G.edges[chunks + 1] - G.edges[chunks]).sum()
    S = G.S[chunks].sum(0)
    m = G.s[chunks].sum(0) / n
    return (S - n * np.outer(m, m)) / (n - 1)


def proj_corr(C, ix, iy, wx, wy):
    """Pearson correlation of the projections wx'X and wy'Y from a covariance matrix."""
    a = wx @ C[np.ix_(ix, iy)] @ wy
    return a / np.sqrt((wx @ C[np.ix_(ix, ix)] @ wx) * (wy @ C[np.ix_(iy, iy)] @ wy))


def build(ses, regions, t0, t1, mask, rule=None, sd_ms=SD_MS, return_sd=False):
    """Z-scored activity of the regions' cells in [t0, t1) over `mask`; labels and unit indices
    (and the cells' rate SDs with return_sd)."""
    units = np.concatenate([ses.cells(a, rule) for a in regions])
    lab = np.concatenate([[a] * len(ses.cells(a, rule)) for a in regions])
    M, keep, sd = activity(ses, units, t0, t1, mask, sd_ms, return_sd=True)
    out = (M, lab[keep], units[keep], int((~keep).sum()))
    return out + (sd,) if return_sd else out


def fit_all(M, C, lab, pairs, rng, n_surr=N_SURR, cca=True):
    """pCCA (and CCA) of every pair with surrogate tests. pairs: name -> (X, Y, Zlist)."""
    idx = {a: np.where(lab == a)[0] for a in np.unique(lab)}
    fits = {}
    groups = {}
    for name, (x, y, z) in pairs.items():
        iz = np.concatenate([idx[a] for a in z]) if z else None
        rho, Wx, Wy = pcca_from_cov(C, idx[x], idx[y], iz)
        fits[name] = dict(X=x, Y=y, ix=idx[x], iy=idx[y], iz=iz, rho=rho, Wx=Wx, Wy=Wy)
        groups.setdefault(x, {})[name] = (idx[x], idx[y], iz)
        if cca:
            rho, Wx, Wy = pcca_from_cov(C, idx[x], idx[y], None)
            fits[name + " CCA"] = dict(X=x, Y=y, ix=idx[x], iy=idx[y], iz=None, rho=rho, Wx=Wx, Wy=Wy)
            groups[x][name + " CCA"] = (idx[x], idx[y], None)
    for x, g in groups.items():
        surr, _ = surrogate_first_rho(M, C, g, rng, n_surr)
        for name, s in surr.items():
            fits[name]["surr"] = s
            fits[name]["k"] = n_significant(fits[name]["rho"], s)
    return fits


def weights_of(fit, region, W=None):
    """The weight matrix of `region` in a fit (X or Y side)."""
    if fit["X"] == region:
        return fit["Wx"] if W is None else W[0]
    return fit["Wy"] if W is None else W[1]


def window_angles(G, fits, pair_regions, n_starts=100, which=("max", "min")):
    """Within-subspace angles (Methods, Rotation between subspaces).

    pCCA refitted on windows of half the epoch from n_starts starting points (chunks of the
    Gram), keeping the session's number of significant dimensions k. For each window, the
    angle of a region's weights to (a) the fit on the complementary half and (b) the fit on
    the whole epoch; (c) is the first against the second half. Returns
    {(pair, region): {reading: {which: angles}}}, and under the keys (which, d) the same angles
    over the first d dimensions only, d = 1 to k (to compare with across angles of d
    dimensions)."""
    nch = len(G.edges) - 1
    half = nch // 2
    out = {}
    for pair, regions in pair_regions.items():
        f = fits[pair]
        k = max(f["k"], 1)       # the first dimension when none is significant (a variant)
        keys = list(which) + [(w, d) for w in which for d in range(1, k + 1)]
        res = {r: {rd: {key: [] for key in keys} for rd in "abc"} for r in regions}

        def add(r, rd, A, B):
            for w in which:
                res[r][rd][w].append(max_angle(A, B, w))
                for d in range(1, k + 1):
                    res[r][rd][(w, d)].append(max_angle(A[:, :d], B[:, :d], w))
        cache = {}

        def fitw(chunks):
            key = tuple(chunks)
            if key not in cache:
                C = G.cov(np.array(chunks))
                _, Wx, Wy = pcca_from_cov(C, f["ix"], f["iy"], f["iz"])
                cache[key] = (Wx[:, :k], Wy[:, :k])
            return cache[key]

        starts = np.linspace(0, nch - half, n_starts).astype(int)
        for s in starts:
            win = list(range(s, s + half))
            comp = [c for c in range(nch) if c < s or c >= s + half]
            Ww, Wc = fitw(win), fitw(comp)
            for r in regions:
                full = weights_of(f, r)[:, :k]
                add(r, "a", weights_of(f, r, Ww), weights_of(f, r, Wc))
                add(r, "b", weights_of(f, r, Ww), full)
        W1, W2 = fitw(list(range(half))), fitw(list(range(half, nch)))
        for r in regions:
            add(r, "c", weights_of(f, r, W1), weights_of(f, r, W2))
        for r in regions:
            out[(pair, r)] = {rd: {w: np.array(v) for w, v in d.items()} for rd, d in res[r].items()}
    return out


def sine_median(a):
    """Median of the sines, then arcsine (Methods, Rotation between subspaces), degrees."""
    return np.degrees(np.arcsin(np.median(np.sin(np.radians(a)))))


def matched_angles(C, lab, fits, rng, n_sub=100):
    """Extended Data Fig. 5c: each region subsampled to the smallest region's count, pCCA refitted,
    the largest angle between a region's two subspaces, with the full fits' k dimensions.

    When a subspace has as many dimensions as the subsample has cells, it fills the whole
    space and the angle is 0 whatever the data; such a comparison is left out (NaN)."""
    idx = {a: np.where(lab == a)[0] for a in ("CA1", "CA3", "RSC")}
    nmin = min(len(v) for v in idx.values())
    two = {"CA1": ("CA1-CA3", "CA1-RSC"), "CA3": ("CA1-CA3", "CA3-RSC"), "RSC": ("CA1-RSC", "CA3-RSC")}
    out = {r: [] for r in two}
    out1 = {r: [] for r in two}          # variant: at least the first dimension when k is 0
    for _ in range(n_sub):
        sub = {a: np.sort(rng.choice(v, nmin, replace=False)) for a, v in idx.items()}
        W = {}
        for name, (x, y, z) in NP_PAIRS.items():
            _, Wx, Wy = pcca_from_cov(C, sub[x], sub[y], sub[z])
            W[name] = dict(X=x, Wx=Wx, Wy=Wy)
        for r, (p1, p2) in two.items():
            k1, k2 = fits[p1]["k"], fits[p2]["k"]
            if max(k1, k2, 1) >= nmin:
                out[r].append(np.nan)
                out1[r].append(np.nan)
                continue
            w1 = weights_of(W[p1], r)[:, :max(k1, 1)]
            w2 = weights_of(W[p2], r)[:, :max(k2, 1)]
            a = max_angle(w1, w2)
            out[r].append(a if (k1 >= 1 and k2 >= 1) else np.nan)
            out1[r].append(a)
    return {r: np.array(v) for r, v in out.items()}, {r: np.array(v) for r, v in out1.items()}, nmin


def trials(ses, t0, t1, zone=0.15):
    """Runs from one end of the track to the other within [t0, t1] (module docstring, Trials):
    (start, stop) from the last position sample in one end zone to the first in the other."""
    m = (ses.pos_t >= t0) & (ses.pos_t <= t1) & ~np.isnan(ses.pos[:, 0])
    t, x = ses.pos_t[m], ses.pos[m, 0]
    lo, hi = np.percentile(x, [1, 99])
    u = (x - lo) / (hi - lo)
    z = np.where(u < zone, 0, np.where(u > 1 - zone, 1, -1))
    out, last_z, last_t = [], None, None
    for ti, zi in zip(t, z):
        if zi < 0:
            continue
        if last_z is not None and zi != last_z:
            out.append((last_t, ti))
        last_z, last_t = zi, ti
    return np.array(out).reshape(-1, 2)


def segment_covs(M, rows, groups):
    """Correlation matrices of M over groups of row segments, re-z-scored within each group, and
    the variance of each column there (M is z-scored over all its rows).

    rows: list of (i0, i1) row ranges; groups: list of lists of indices into rows."""
    N = M.shape[1]
    S = np.zeros((len(rows), N, N))
    s = np.zeros((len(rows), N))
    n = np.zeros(len(rows))
    for j, (i0, i1) in enumerate(rows):
        B = M[i0:i1].astype(np.float64)
        S[j], s[j], n[j] = B.T @ B, B.sum(0), len(B)
    out = []
    for g in groups:
        nn = n[g].sum()
        m = s[g].sum(0) / nn
        C = (S[g].sum(0) - nn * np.outer(m, m)) / (nn - 1)
        var = np.diag(C).copy()
        d = np.sqrt(np.clip(var, 1e-12, None))
        C = C / np.outer(d, d)
        np.fill_diagonal(C, 1.0)
        out.append((C, var))
    return out


def trial_covs(ses, M, t0, mask, tr):
    """Correlations over trials of the running bins: (first half, second half) and (odd, even)
    trials, with each column's variance there. mask: the running-bin mask from t0."""
    cs = np.r_[0, np.cumsum(mask)]
    rows = []
    for a, b in tr:
        i0 = min(max(int(np.ceil((a - t0) * FS)), 0), len(mask))
        i1 = min(max(int(np.floor((b - t0) * FS)), 0), len(mask))
        rows.append((cs[i0], cs[i1]))
    keep = [j for j, (r0, r1) in enumerate(rows) if r1 > r0]
    rows = [rows[j] for j in keep]
    h = len(rows) // 2
    groups = [list(range(h)), list(range(h, len(rows))), list(range(0, len(rows), 2)), list(range(1, len(rows), 2))]
    c = segment_covs(M, rows, groups)
    return dict(half=c[:2], alt=c[2:], n_trials=len(rows), n_bins=int(sum(r1 - r0 for r0, r1 in rows)))


CLOCK_SHIFTS_PF = (-30.0, -5.0, -1.0, -0.25, 0.0, 0.25, 1.0, 5.0, 30.0)
CLOCK_SHIFTS_EV = (-2.0, -0.5, -0.1, -0.03, 0.0, 0.03, 0.1, 0.5, 2.0)


def spatial_info(ses, units, t0, t1, shift, nbins=40, min_spikes=50):
    """Median spatial information (bits per spike) of the units' rate maps along the track,
    running samples of [t0, t1], with every spike time shifted by `shift` s (a check that spikes
    and position share one clock: the information should peak at shift 0)."""
    m = (ses.pos_t >= t0) & (ses.pos_t <= t1) & ~np.isnan(ses.pos[:, 0])
    t, x = ses.pos_t[m], ses.pos[m, 0]
    j = np.clip(np.searchsorted(ses.speed_t, t, side="right") - 1, 0, len(ses.speed) - 1)
    run = ses.speed[j] > SPEED_MIN
    lo, hi = np.percentile(x, [1, 99])
    b = np.clip(((x - lo) / (hi - lo) * nbins).astype(int), 0, nbins - 1)
    occ = np.bincount(b[run], minlength=nbins).astype(float)
    p = occ / occ.sum()
    out = []
    for u in units:
        sp = ses.spikes[u] + shift
        sp = sp[(sp >= t[0]) & (sp <= t[-1])]
        k = np.clip(np.searchsorted(t, sp) - 1, 0, len(t) - 1)
        k = k[run[k]]
        if len(k) < min_spikes:
            continue
        lam = np.bincount(b[k], minlength=nbins) / np.maximum(occ, 1)
        lm = np.sum(p * lam)
        ok = (lam > 0) & (p > 0)
        out.append(np.sum(p[ok] * lam[ok] / lm * np.log2(lam[ok] / lm)))
    return float(np.median(out)) if out else np.nan, len(out)


def event_rate_ratio(spikes, intervals, shift, t_end):
    """Rate of the pooled spikes inside the intervals shifted by `shift` s, over the mean rate
    (a clock check of an event table against spikes: the ratio should peak at shift 0)."""
    iv = intervals + shift
    n = np.sum(np.searchsorted(spikes, iv[:, 1]) - np.searchsorted(spikes, iv[:, 0]))
    return (n / np.sum(iv[:, 1] - iv[:, 0])) / (len(spikes) / t_end)


def clock_checks(ses):
    """Spikes against position (CA1 spatial information) for each maze, spikes against the ripple
    table (CA1 rate in ripples) and against the odor table (rate of all units during odors)."""
    out = {}
    ca1 = ses.cells("CA1")
    if ses.pos_t is not None:
        for i, (t0, t1) in enumerate(ses.maze_spans()):
            out[f"maze {i + 1} spatial info"] = {s: spatial_info(ses, ca1, t0, t1, s) for s in CLOCK_SHIFTS_PF}
    pooled = lambda units: np.sort(np.concatenate([ses.spikes[u] for u in units]))
    if ses.states is not None and np.any(ses.states["label"] == "Ripple"):
        sp, rip = pooled(ca1), ses.state_intervals("Ripple")
        out["ripple CA1 rate ratio"] = {s: event_rate_ratio(sp, rip, s, ses.t_end) for s in CLOCK_SHIFTS_EV}
    if ses.odor is not None:
        sp = pooled(range(len(ses.spikes)))
        iv = np.c_[ses.odor["start"], ses.odor["stop"]]
        out["odor all-unit rate ratio"] = {s: event_rate_ratio(sp, iv, s, ses.t_end) for s in CLOCK_SHIFTS_EV}
    return out


def epoch_rate(spikes, intervals):
    n = sum(np.searchsorted(spikes, b) - np.searchsorted(spikes, a) for a, b in intervals)
    return n / max(np.sum(intervals[:, 1] - intervals[:, 0]), 1e-9)


def burst_measures(spikes, intervals, isi_ms):
    """Within the intervals: (a) fraction of spikes in bursts (an ISI below isi_ms to a
    neighbour), (b) bursts (runs of such ISIs) per second."""
    nsp = nin = nb = 0
    for a, b in intervals:
        s = spikes[np.searchsorted(spikes, a):np.searchsorted(spikes, b)]
        nsp += len(s)
        if len(s) < 2:
            continue
        short = np.diff(s) < isi_ms / 1000
        inb = np.zeros(len(s), bool)
        inb[:-1] |= short
        inb[1:] |= short
        nin += inb.sum()
        nb += np.sum(np.diff(np.r_[0, short.astype(int)]) == 1)
    dur = np.sum(intervals[:, 1] - intervals[:, 0])
    return (nin / nsp if nsp else np.nan), nb / dur


def hill_fp(spikes, duration, tau=0.0015):
    """Refractory violation rate by Hill et al. (2011), low-contamination form with no censor
    period: fp = r T / (2 N^2 tau). Assumption: the paper names Hill's method with a 1.5 ms
    threshold (Methods, Sorting quality metrics) but not its form; this is SpikeInterface's
    isi_violations_ratio at its defaults (isi_threshold_ms=1.5, min_isi_ms=0; version 0.102.3,
    qualitymetrics/misc_metrics.py), which cites Hill et al. (2011)."""
    r = np.sum(np.diff(spikes) < tau)
    N = len(spikes)
    return r * duration / (2 * N ** 2 * tau) if N else np.nan


def isi_violation_fraction(spikes, tau=0.0015):
    """Fraction of inter-spike intervals shorter than tau, a variant of the refractory measure
    (assumption: the paper does not give the form of Hill's measure)."""
    return np.mean(np.diff(spikes) < tau) if len(spikes) > 1 else np.nan


def presence_ratio(spikes, t_end, bin_s=500):
    edges = np.arange(0, t_end + bin_s, bin_s)
    return np.mean(np.histogram(spikes, edges)[0] > 0)


def sleep_covs(ses, units_kept, epochs):
    """For pre and post: the NREM correlation matrix (activity z-scored within the NREM epoch),
    the covariance over ripple bins of the same z-scored data, and the counts of bins."""
    out = {}
    for name, ep in epochs.items():
        nrem, rip = ep["nrem"], ep["ripple"]
        if len(nrem) == 0:
            out[name] = None
            continue
        t0, t1 = nrem[0, 0], nrem[-1, 1]
        n = int(np.floor((t1 - t0) * FS))
        mn = bin_mask(nrem, t0, n)
        M, keep = activity(ses, units_kept, t0, t1, mn)
        mr = bin_mask(rip, t0, n)[mn]
        Cn = np.full((len(units_kept),) * 2, np.nan)
        Cr = Cn.copy()
        G = Gram(M, n_chunks=20)
        kk = np.where(keep)[0]
        Cn[np.ix_(kk, kk)] = G.C
        if mr.sum() > 10:
            R = M[mr].astype(np.float64)
            R -= R.mean(0)
            Cr[np.ix_(kk, kk)] = R.T @ R / (len(R) - 1)
        out[name] = dict(C_nrem=Cn, C_rip=Cr, n_nrem=int(mn.sum()), n_rip=int(mr.sum()), keep=keep)
        del M
    return out


def sleep_pcca_fits(Cs, lab, keep):
    """pCCA of CA1-CA3 and CA1-RSC on a sleep correlation matrix (cells with variance in sleep)."""
    lab2 = lab[keep]
    sub = np.where(keep)[0]
    C = Cs[np.ix_(sub, sub)]
    out = {}
    for name in ("CA1-CA3", "CA1-RSC"):
        x, y, z = NP_PAIRS[name]
        ix, iy, iz = (np.where(lab2 == a)[0] for a in (x, y, z))
        rho, Wx, Wy = pcca_from_cov(C, ix, iy, iz)
        out[name] = dict(rho=rho, Wx=Wx, Wy=Wy, cells_x=sub[ix], cells_y=sub[iy])
    return out


LAGS = np.arange(-50, 51)     # bins of 0.8 ms, -40 to 40 ms (Extended Data Fig. 3f window)


def lag_profiles(M, C, fits, lags):
    """Time-lagged pCCA (Methods, Partial canonical correlation analysis, paragraph 4): X shifted
    by each lag against Y and Z (positive lag: X earlier than Y) and pCCA refitted; canonical
    correlations of the first 10 dimensions at each lag. The shift is circular; the bins that
    wrap around are at most 40 ms of the epoch."""
    T = M.shape[0]
    out = {name: np.full((len(lags), 10), np.nan) for name in NP_PAIRS}
    by_x = {}
    for name in NP_PAIRS:
        by_x.setdefault(tuple(fits[name]["ix"]), []).append(name)
    for ixt, names in by_x.items():
        ix = np.array(ixt)
        X = M[:, ix[0]:ix[-1] + 1]
        for j, lg in enumerate(lags):
            L = lagged_cross(X, M, int(lg) % T)
            for name in names:
                f = fits[name]
                rho = pcca_from_cov(C, ix, f["iy"], f["iz"], Cxy=L[:, f["iy"]], Cxz=L[:, f["iz"]])[0][:10]
                out[name][j, :len(rho)] = rho
    return out


def analyse_maze(ses, span, rng_surr, rng_sub, regions=("CA1", "CA3", "RSC"), sleep=True,
                 windows=True, cca=True, lags=False):
    """Everything the maze claims use from one maze epoch of one Neuropixels session."""
    t0, t1 = span
    mask = speed_mask(ses, t0, t1)
    M, lab, units, dropped, sd = build(ses, regions, t0, t1, mask, return_sd=True)
    G = Gram(M)
    pairs = {k: (x, y, [z]) for k, (x, y, z) in NP_PAIRS.items()}
    fits = fit_all(M, G.C, lab, pairs, rng_surr, cca=cca)
    lag = lag_profiles(M, G.C, fits, LAGS) if lags else None
    tr = trials(ses, t0, t1)
    tc = trial_covs(ses, M, t0, mask, tr) if windows else None
    del M
    R = dict(lag=lag, session=f"{ses.subject} {ses.name}", subject=ses.subject, kind=ses.kind, lab=lab,
             units=units, dropped=dropped, n_bins=G.T, C=G.C, fits=fits, sd=sd, n_trials=len(tr))
    nch = len(G.edges) - 1
    halves = [np.arange(nch // 2), np.arange(nch // 2, nch)]
    alts = [np.arange(0, nch, 2), np.arange(1, nch, 2)]
    R["C_half"] = [G.cov(c) for c in halves]
    R["C_alt"] = [G.cov(c) for c in alts]
    # rate SD within each part (Hz), for the raw multiunit sums of fig2d
    R["sd_half"] = [sd * np.sqrt(np.clip(np.diag(raw_cov(G, c)), 0, None)) for c in halves]
    R["sd_alt"] = [sd * np.sqrt(np.clip(np.diag(raw_cov(G, c)), 0, None)) for c in alts]
    if tc is not None:
        R["n_trial_bins"] = tc["n_bins"]
        R["n_trials_used"] = tc["n_trials"]
        R["C_trial_half"] = [c for c, _ in tc["half"]]
        R["C_trial_alt"] = [c for c, _ in tc["alt"]]
        R["sd_trial_half"] = [sd * np.sqrt(np.clip(v, 0, None)) for _, v in tc["half"]]
        R["sd_trial_alt"] = [sd * np.sqrt(np.clip(v, 0, None)) for _, v in tc["alt"]]
    if windows:
        R["win"] = window_angles(G, fits, {"CA1-CA3": ("CA1", "CA3"), "CA1-RSC": ("CA1", "RSC"),
                                           "CA3-RSC": ("CA3", "RSC")})
        R["matched"], R["matched_k1"], R["n_matched"] = matched_angles(G.C, lab, fits, rng_sub)
    if sleep:
        ep = ses.sleep_epochs()
        R["sleep_n"] = {k: (len(v["nrem"]), len(v["ripple"]),
                            float(np.sum(v["nrem"][:, 1] - v["nrem"][:, 0])) if len(v["nrem"]) else 0.0)
                        for k, v in ep.items()}
        sc = sleep_covs(ses, units, ep)
        R["sleep"] = sc
        R["rate"] = {k: np.array([epoch_rate(ses.spikes[u], v["nrem"]) for u in units]) for k, v in ep.items()}
        pre_all = np.array([[0.0, ses.pos_t[0]]])
        post_all = np.array([[ses.pos_t[-1], ses.t_end]])
        R["rate_all"] = {"pre": np.array([epoch_rate(ses.spikes[u], pre_all) for u in units]),
                         "post": np.array([epoch_rate(ses.spikes[u], post_all) for u in units])}
        R["burst"] = {thr: np.array([burst_measures(ses.spikes[u], ep["pre"]["nrem"], thr) for u in units])
                      for thr in (6, 9)}
    R["y"] = ses.y[units]
    R["shank"] = (ses.x[units] // 250).astype(int)
    pyr_all = {a: ses.cells(a) for a in regions}
    R["midplane"] = {(a, s): ses.y[pyr_all[a]][(ses.x[pyr_all[a]] // 250).astype(int) == s].mean()
                     for a in regions for s in np.unique((ses.x[pyr_all[a]] // 250).astype(int))}
    R["hill"] = np.array([hill_fp(ses.spikes[u], ses.t_end) for u in units])
    R["isi_frac"] = np.array([isi_violation_fraction(ses.spikes[u]) for u in units])
    R["presence"] = np.array([presence_ratio(ses.spikes[u], ses.t_end) for u in units])
    R["amp"] = np.array([np.ptp(ses.waveforms[u]) for u in units])
    return R


def analyse_two_maze(ses, rng_surr, regions=("CA1", "CA3", "RSC")):
    """Two-maze session: pCCA per maze on the cells with variance in both mazes."""
    spans = ses.maze_spans()
    units = np.concatenate([ses.cells(a) for a in regions])
    lab = np.concatenate([[a] * len(ses.cells(a)) for a in regions])
    Ms, keeps, sds = [], [], []
    for t0, t1 in spans:
        M, keep, sd = activity(ses, units, t0, t1, speed_mask(ses, t0, t1), return_sd=True)
        full = np.zeros((M.shape[0], len(units)), np.float32)
        full[:, keep] = M
        del M
        Ms.append(full)
        keeps.append(keep)
        sd_full = np.zeros(len(units))
        sd_full[keep] = sd
        sds.append(sd_full)
    common = keeps[0] & keeps[1]
    pairs = {k: (x, y, [z]) for k, (x, y, z) in NP_PAIRS.items()}
    out = dict(session=f"{ses.subject} {ses.name}", subject=ses.subject, lab=lab[common],
               units=units[common], dropped=int((~common).sum()), mazes=[])
    for (t0, t1), M, sd in zip(spans, Ms, sds):
        M = np.ascontiguousarray(M[:, common])
        G = Gram(M, n_chunks=20)
        fits = fit_all(M, G.C, lab[common], pairs, rng_surr, cca=False)
        del M
        rate = np.array([epoch_rate(ses.spikes[u], np.array([[t0, t1]])) for u in units[common]])
        out["mazes"].append(dict(span=(t0, t1), n_bins=G.T, C=G.C, fits=fits, rate=rate, sd=sd[common],
                                 n_trials=len(trials(ses, t0, t1))))
    return out


SINAPS_REGIONS = ("CA1", "CA2", "CA3", "DG")


def analyse_sinaps(ses, rng_surr):
    """SiNAPS session, whole recording (no position or speed in the files). CA1 with each
    partner; Z is (a) all other hippocampal regions, (b) one other region (each in turn)."""
    t0, t1 = 0.0, ses.t_end
    M, lab, units, dropped = build(ses, SINAPS_REGIONS, t0, t1, None)
    G = Gram(M)
    pairs = {}
    for y in ("DG", "CA3", "CA2"):
        rest = [a for a in ("DG", "CA3", "CA2") if a != y]
        pairs[f"CA1-{y}"] = ("CA1", y, rest)
        for z in rest:
            pairs[f"CA1-{y} | {z}"] = ("CA1", y, [z])
    fits = fit_all(M, G.C, lab, pairs, rng_surr, cca=False)
    del M
    R = dict(session=f"{ses.subject} {ses.name}", subject=ses.subject, kind="sinaps", lab=lab,
             units=units, dropped=dropped, n_bins=G.T, C=G.C, fits=fits)
    R["win"] = window_angles(G, fits, {f"CA1-{y}": ("CA1",) for y in ("DG", "CA3", "CA2")})
    return R


def analyse_odor(ses, rng_surr, regions=("CA1", "CA3", "RSC")):
    """Head-fixed odor session: pCCA over the odor block (first odor start to last odor stop),
    all bins, as no speed rule is given for head-fixed data (claims file, ed10-odor-vs-maze)."""
    t0, t1 = float(ses.odor["start"].min()), float(ses.odor["stop"].max())
    M, lab, units, dropped = build(ses, regions, t0, t1, None)
    G = Gram(M, n_chunks=20)
    pairs = {k: (x, y, [z]) for k, (x, y, z) in NP_PAIRS.items()}
    fits = fit_all(M, G.C, lab, pairs, rng_surr, cca=False)
    del M
    R = dict(session=f"{ses.subject} {ses.name}", subject=ses.subject, kind="odor", lab=lab,
             units=units, dropped=dropped, n_bins=G.T, span=(t0, t1), fits=fits)
    R["y"] = ses.y[units]
    R["shank"] = (ses.x[units] // 250).astype(int)
    pyr_all = {a: ses.cells(a) for a in regions}
    R["midplane"] = {(a, s): ses.y[pyr_all[a]][(ses.x[pyr_all[a]] // 250).astype(int) == s].mean()
                     for a in regions for s in np.unique((ses.x[pyr_all[a]] // 250).astype(int))}
    return R


def summary_row(ses):
    """What the file holds: kind, unit counts by region and type, maze and sleep epochs."""
    row = dict(path=ses.path, subject=ses.subject, session=ses.name, kind=ses.kind,
               description=ses.description, n_units=len(ses.area), t_end=round(ses.t_end, 1))
    for a in np.unique(ses.area):
        row[f"{a} pyr"] = int(np.sum((ses.area == a) & (ses.ctype == PYR)))
        row[f"{a} not narrow"] = int(np.sum((ses.area == a) & (ses.ctype != "Narrow Interneuron")))
    row["types"] = ", ".join(sorted(set(ses.ctype)))
    row["groups"] = "; ".join(f"{g}: {', '.join(v)}" for g, v in ses.groups.items())
    if ses.pos_t is not None:
        row["maze s"] = round(ses.pos_t[-1] - ses.pos_t[0], 1)
        row["gaps"] = ", ".join(f"{ses.pos_t[g]:.0f} s for {ses.pos_t[g + 1] - ses.pos_t[g]:.0f} s"
                                for g in ses.gaps)
        row["pos x range"] = f"{np.nanmin(ses.pos[:, 0]):.2f} to {np.nanmax(ses.pos[:, 0]):.2f}"
        row["pos NaN"] = int(np.isnan(ses.pos).sum())
        row["speed median"] = round(float(np.nanmedian(ses.speed)), 2)
    if ses.states is not None:
        for lab in ("NREM", "REM", "WAKE", "Ripple"):
            m = ses.states["label"] == lab
            row[f"{lab} n"] = int(m.sum())
    if ses.odor is not None:
        row["odor trials"] = len(ses.odor["start"])
        row["odor block"] = f"{ses.odor['start'].min():.0f} to {ses.odor['stop'].max():.0f}"
    return row


def session_job(path, index, mode, seeds, behaviour_shift=0.0):
    """One file's analysis, for a worker process. mode: maze, sleep, ref (maze fits only), lags
    or odor.

    seeds: dict of base seeds; each generator is seeded with [base, index] (index of the file in
    the sorted asset list), so a session's draws do not depend on the other sessions."""
    nthreads = os.environ.get("SUBSPACE_THREADS")
    if nthreads:
        set_threads(int(nthreads))
    ses = Session(path, behaviour_shift)
    row = summary_row(ses)
    if mode in ("maze", "odor"):
        row["clock"] = clock_checks(ses)
    kind, R = _job(ses, index, mode, seeds)
    return kind, R, row


def _job(ses, index, mode, seeds):
    rng_surr = np.random.default_rng([seeds["surrogates"], index])
    rng_sub = np.random.default_rng([seeds["subsample"], index])
    kind = ses.kind
    if mode == "maze":
        if kind == "novel":
            return kind, analyse_maze(ses, ses.maze_spans()[0], rng_surr, rng_sub, sleep=False)
        if kind == "two_maze":
            return kind, analyse_two_maze(ses, rng_surr)
        if kind == "sinaps":
            return kind, analyse_sinaps(ses, rng_surr)
    if mode == "ref" and kind == "novel":
        return kind, analyse_maze(ses, ses.maze_spans()[0], rng_surr, rng_sub, sleep=False,
                                  windows=False, cca=False)
    if mode == "sleep" and kind == "novel":
        return kind, analyse_maze(ses, ses.maze_spans()[0], rng_surr, rng_sub, sleep=True,
                                  windows=False, cca=False)
    if mode == "lags" and kind == "novel":
        return kind, analyse_maze(ses, ses.maze_spans()[0], rng_surr, rng_sub, sleep=False,
                                  windows=False, cca=False, lags=True)
    if mode == "odor" and kind == "odor":
        return kind, analyse_odor(ses, rng_surr)
    return kind, None


def run_jobs(paths, all_paths, mode, seeds, workers=2, threads=2):
    """Run session_job over files in `workers` processes (spawned), in the order of `paths`."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    os.environ["SUBSPACE_THREADS"] = str(threads)
    ctx = mp.get_context("spawn")
    with ProcessPoolExecutor(max_workers=workers, mp_context=ctx) as ex:
        futs = [ex.submit(session_job, p, all_paths.index(p), mode, seeds) for p in paths]
        return [f.result() for f in futs]
