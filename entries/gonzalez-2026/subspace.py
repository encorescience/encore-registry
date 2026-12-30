"""Loading and analysis functions for Gonzalez, Voroslakos et al. (2026) on DANDI:001695.

Where the parameters come from. `C` is the claims file's criterion, `P` the paper's Methods, `K` the paper's code
(joaqgonzar/pCCA-Hippocampus at ff57929, partial_CCA 0.1.0), `S` a standard choice and `A` an assumption of this attempt.

- 0.8 ms bins, ridge 1e-3, residuals on the third region by pseudoinverse, normalised weights (K, C).
- KERNEL, a Gaussian with SD 3.125 bins, 2.5 ms (K); the Methods' text gives 10 ms, which the claims file discusses.
- 100 circular shifts, a dimension significant when fewer than 5% exceed it (P, C). Shifted covariances on every fourth bin (A, for time).
- Running above 2.5 cm/s for the subspaces, above 5 cm/s for decoding (P, C). Position bins of 2.5 cm (P).
- Members are the cells with |weight| above the 75th percentile, non-members below the 25th (P, C).
- CLOCK, the offset of one session's behaviour clock, estimated from the data (A, notebook 1).
- Trials split at the turning points of the median-filtered position (A). The hollow Gaussian of `pair_ncc` and its width (S).
- UMAP with 3 dimensions (P), 15 neighbours and min_dist 0.1 (S, package defaults), 200 epochs (A, for time).
- Structure index with 10 bins and 15 neighbours (S). Alignment is 1 minus the Procrustes disparity (A).
- `umap_embed` keeps the rows in time order; identical silent bins then link to their neighbours in time. shuffle=True avoids it
  and is run as a variant (notebook 3).
- `window_fits` fits two halves without overlap, each with its own surrogates and dimensions (A).
- `hill`, the refractory violation estimate of Hill et al. (2011) (S).
"""
import json
from concurrent.futures import ThreadPoolExecutor
import urllib.request
import zlib
import h5py
import numba
import numpy as np
from scipy.linalg import subspace_angles

DANDISET = "001695"
VERSION = "0.260319.2023"
FS = 1250.0


def list_sessions():
    url = f"https://api.dandiarchive.org/api/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=200&metadata=true"
    res = json.load(urllib.request.urlopen(url))["results"]
    out = {}
    for a in res:
        u = [c for c in a["metadata"]["contentUrl"] if "s3" in c][0]
        out[a["path"].split("/")[1].split("_beh")[0].split("_ecep")[0].replace("sub-", "").replace("T100000", "")] = u
    return dict(sorted(out.items()))


def fetch(url, part=10_000_000, threads=4):
    """A file of the dandiset (27 to 240 MB) as an in-memory buffer, read in ranges; a range that stalls is asked for again."""
    import io
    import time
    import requests
    def go(a, n=6):
        for i in range(n):
            try:
                r = requests.get(url, headers={"Range": f"bytes={a}-{a + part - 1}"}, timeout=(10, 20))
                r.raise_for_status()
                return r.content, int(r.headers["Content-Range"].split("/")[1])
            except requests.RequestException:
                if i == n - 1:
                    raise
                time.sleep(2 ** i)
    first, size = go(0)
    with ThreadPoolExecutor(threads) as e:
        rest = list(e.map(lambda a: go(a)[0], range(part, size, part)))
    data = first + b"".join(rest)
    if len(data) != size:
        raise OSError(f"read {len(data)} of {size} bytes")
    USAGE["bytes"] += len(data)
    return io.BytesIO(data)


USAGE = {"bytes": 0}


def usage():
    import resource
    return f"read {USAGE['bytes'] / 1e9:.1f} GB from the archive; peak memory of the notebook's process {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB"


def load(url, lfp=False, interneurons=False):
    """One session. Spike times of interneurons outside RSC-wide units are dropped to save memory unless asked for."""
    f = h5py.File(fetch(url), "r")
    u = f["units"]
    dec = lambda x: np.array([i.decode() if isinstance(i, bytes) else str(i) for i in x])
    st = u["spike_times"][()]
    idx = np.r_[0, u["spike_times_index"][()].astype(int)]
    s = dict(desc=f["session_description"][()].decode(), area=dec(u["cell_area"][()]), type=dec(u["cell_type"][()]),
             x=u["x_position_probe"][()], y=u["y_position_probe"][()], ch=u["maxWaveformCh"][()],
             burst=u["burstIndex_Mizuseki2012"][()], spikes=[])
    drop = (s["type"] == "Narrow Interneuron") | ((s["type"] == "Wide Interneuron") & (s["area"] != "RSC"))
    s["n_spikes"], s["last_spike"] = np.diff(idx), max(st[b - 1] for a, b in zip(idx[:-1], idx[1:]) if b > a)
    s["sorted"] = all((np.diff(st[a:b]) >= 0).all() for a, b in zip(idx[:-1], idx[1:]))
    s["spikes"] = [st[:0].copy() if d and not interneurons else st[a:b].copy() for a, b, d in zip(idx[:-1], idx[1:], drop)]
    del st
    w = u["waveforms"][()].ravel(); wi = np.r_[0, u["waveforms_index"][()].astype(int)]
    s["wave"] = [w[a:b] for a, b in zip(wi[:-1], wi[1:])]
    if "processing/behavior" in f:
        b = f["processing/behavior"]
        s.update(pos=b["AnimalPosition/Position/data"][()], t=b["AnimalPosition/Position/timestamps"][()],
                 speed=b["Speed/data"][()], tspeed=b["Speed/timestamps"][()])
    if "intervals" in f:
        for k, g in f["intervals"].items():
            lab = "state" if "state" in g else "stimulus"
            s[k] = (g["start_time"][()], g["stop_time"][()], dec(g[lab][()]))
    if lfp:
        g = f["processing/ecephys/LFP/Best_Ripple_channel_LFP_CA1"]
        s["lfp"] = g["data"][:, 0]; s["lfp_t0"] = float(g["starting_time"][()])
    f.close()
    return s


# M05_ses-20240731: position and speed run about 5.75 s behind the spikes and the LFP (notebook 1, cell
# finding-position-clock); their timestamps are corrected by this much before any analysis.
CLOCK = {"M05_ses-20240731": -5.75}
_URL = {}


def get(k, raw=False, **kw):
    """A session by name, with its behaviour clock corrected unless raw."""
    if not _URL:
        _URL.update(list_sessions())
    s = load(_URL[k], **kw)
    if "t" in s and not raw:
        s["t"] = s["t"] + CLOCK.get(k, 0)
    return s


# ---------------------------------------------------------------- spike trains
KSD = FS * 0.0025
_k = np.arange(-15, 16)
KERNEL = np.exp(-0.5 * (_k / KSD) ** 2)
KERNEL = (KERNEL / KERNEL.sum()).astype(np.float32)


def kernel(sd_s, fs):
    sd = sd_s * fs
    k = np.arange(-int(np.ceil(5 * sd)), int(np.ceil(5 * sd)) + 1)
    g = np.exp(-0.5 * (k / sd) ** 2)
    return (g / g.sum()).astype(np.float32)


def counts(st, t0, n, fs=FS):
    a, b = np.searchsorted(st, [t0, t0 + n / fs])
    i = ((st[a:b] - t0) * fs).astype(np.int64)
    return np.bincount(i[i < n], minlength=n).astype(np.float32)


def smooth(c, k=KERNEL):
    if len(k) > 200 or len(c) < len(k):
        from scipy.signal import fftconvolve
        return fftconvolve(c, k, mode="same").astype(np.float32)
    return np.convolve(c, k, mode="same").astype(np.float32)


def region_cells(s, rsc_rule="code"):
    pyr = s["type"] == "Pyramidal Cell"
    out = {}
    for a in ["CA1", "CA3", "RSC", "CA2", "DG"]:
        m = (s["area"] == a) & (pyr if a != "RSC" else s["type"] != "Narrow Interneuron")
        if m.any():
            out[a] = np.flatnonzero(m)
    return out


def segments(s, epoch):
    """The time spans of an epoch: list of (start, stop)."""
    if epoch in ("maze", "maze1", "maze2"):
        t = s["t"]
        g = np.flatnonzero(np.diff(t) > 10)
        cut = [(t[0], t[g[0]]), (t[g[0] + 1], t[-1])] if len(g) else [(t[0], t[-1])]
        return cut if epoch == "maze" else [cut[int(epoch[-1]) - 1]]
    if epoch in ("pre", "post"):
        a, b, l = s["SleepStates"]
        m = (l == "NREM") & ((b <= s["t"][0]) if epoch == "pre" else (a >= s["t"][-1]))
        return list(zip(a[m], b[m]))
    if epoch == "odor":
        a, b, _ = s["Odor Stimulus"]
        return [(a.min(), b.max())]
    return [(0.0, s["last_spike"])]


def matrix(s, cells, segs, fs=FS, k=KERNEL, vmin=None, spikes=None, dec=1):
    """Smoothed activity (cells x kept bins) over segments; with vmin only bins whose frame speed exceeds it."""
    sp = spikes if spikes is not None else s["spikes"]
    keep = []
    for a, b in segs:
        n = int((b - a) * fs)
        if vmin is not None:
            tt = a + (np.arange(n) + 0.5) / fs
            i = np.clip(np.searchsorted(s["t"], tt, side="right") - 1, 0, len(s["t"]) - 1)
            m = s["speed"][i] > vmin
        else:
            m = np.ones(n, bool)
        m = np.flatnonzero(m)[::dec]
        keep.append((a, n, m))
    T = sum(len(m) for _, _, m in keep)
    A = np.zeros((len(cells), T), np.float32)
    o = 0
    for a, n, m in keep:
        to = np.full(n, -1, np.int64)
        to[m] = np.arange(o, o + len(m))
        o += len(m)
        v = [sp[c][slice(*np.searchsorted(sp[c], [a, a + n / fs]))] for c in cells]
        _splat(A, np.concatenate(v), np.r_[0, np.cumsum([len(x) for x in v])], a, fs, to, np.asarray(k, np.float32))
    return A, keep


@numba.njit(parallel=True, cache=False)
def _splat(A, st, off, t0, fs, to, k):
    """Adds the kernel around every spike, at the bins that are kept: the same as convolving the counts."""
    R, n = len(k) // 2, len(to)
    for r in numba.prange(len(off) - 1):
        for i in range(off[r], off[r + 1]):
            c = int((st[i] - t0) * fs)
            if c < n:
                for j in range(max(0, c - R), min(n, c + R + 1)):
                    if to[j] >= 0:
                        A[r, to[j]] += k[j - c + R]


def zscore(A):
    """In place, by row; returns the rows with variance."""
    ok = np.ones(len(A), bool)
    for r in range(len(A)):
        x = A[r]
        sd = x.std(dtype=np.float64)
        ok[r] = sd > 0
        x -= x.mean(dtype=np.float64)
        if ok[r]:
            x /= sd
    return ok


# ---------------------------------------------------------------- pCCA from covariances
def _resid(Cxx, Cxy, Cyy, Cxz, Cyz, Czz, reg):
    if Cxz is not None:
        P = np.linalg.pinv(Czz, hermitian=True)
        Cxx = Cxx - Cxz @ P @ np.swapaxes(Cxz, -1, -2)
        Cxy = Cxy - Cxz @ P @ Cyz.T
        Cyy = Cyy - Cyz @ P @ Cyz.T
    return Cxx + reg * np.eye(Cxx.shape[-1]), Cxy, Cyy + reg * np.eye(Cyy.shape[-1])


def pcca(C, ix, iy, iz=None, reg=1e-3):
    """partial_CCA 0.1.0's solution, from the covariance C of the z-scored activity."""
    z = iz is not None and len(iz) > 0
    Sxx, Sxy, Syy = _resid(C[np.ix_(ix, ix)], C[np.ix_(ix, iy)], C[np.ix_(iy, iy)],
                           C[np.ix_(ix, iz)] if z else None, C[np.ix_(iy, iz)] if z else None,
                           C[np.ix_(iz, iz)] if z else None, reg)
    Lx, Ly = np.linalg.cholesky(Sxx), np.linalg.cholesky(Syy)
    M = np.linalg.solve(Ly, np.linalg.solve(Lx, Sxy).T).T
    U, r, Vt = np.linalg.svd(M, full_matrices=False)
    Wx = np.linalg.solve(Lx.T, U)
    Wy = np.linalg.solve(Ly.T, Vt.T)
    return r, Wx / np.linalg.norm(Wx, axis=0), Wy / np.linalg.norm(Wy, axis=0)


def null_first(C, B, ix, iy, iz=None, reg=1e-3):
    """First canonical correlation when X is shifted; B[shift, x cell, any cell] is the shifted cross-covariance."""
    z = iz is not None and len(iz) > 0
    Bxy = B[:, ix][:, :, iy].astype(float)
    Bxz = B[:, ix][:, :, iz].astype(float) if z else None
    Sxx, Sxy, Syy = _resid(C[np.ix_(ix, ix)], Bxy, C[np.ix_(iy, iy)], Bxz,
                           C[np.ix_(iy, iz)] if z else None, C[np.ix_(iz, iz)] if z else None, reg)
    if Sxx.ndim == 2:
        Sxx = np.broadcast_to(Sxx, (len(B),) + Sxx.shape)
    iLy = np.linalg.inv(np.linalg.cholesky(Syy))
    G = Sxy @ iLy.T
    if G.shape[1] <= G.shape[2]:
        iLx = np.linalg.inv(np.linalg.cholesky(Sxx))
        H = iLx @ G
        e = np.linalg.eigvalsh(H @ np.swapaxes(H, 1, 2))[:, -1]
    else:
        e = np.linalg.eigvalsh(np.swapaxes(G, 1, 2) @ np.linalg.solve(Sxx, G))[:, -1]
    return np.sqrt(np.clip(e, 0, None))


def nsig(r, null):
    return int(sum((null > c).mean() < 0.05 for c in r))


def shifted(X, A, shifts):
    """Covariance of X rolled by each shift with every row of A."""
    T = A.shape[1]
    out = np.empty((len(shifts), len(X), len(A)), np.float32)
    for i, s in enumerate(shifts):
        s = int(s) % T
        out[i] = X[:, :T - s] @ A[:, s:].T
        if s:
            out[i] += X[:, T - s:] @ A[:, :s].T
    return out / T


NP_PAIRS = {"CA1-CA3": ("CA1", "CA3", ("RSC",)), "CA1-RSC": ("CA1", "RSC", ("CA3",)), "CA3-RSC": ("CA3", "RSC", ("CA1",))}
SI_PAIRS = {f"CA1-{b}": ("CA1", b, tuple(c for c in ("CA2", "CA3", "DG") if c != b)) for b in ("CA2", "CA3", "DG")}
SI_ONE = [{p: (x, y, z[j:j + 1]) for p, (x, y, z) in SI_PAIRS.items()} for j in (0, 1)]      # conditioned on one other region (claims file, reading b)


def claim_seed(claim, k=0):
    return zlib.crc32(f"gonzalez-2026/{claim}".encode()) + 1000 * k


def cat(I, names):
    return np.concatenate([I[n] for n in names]) if names else None


def bank(A, I, pairs, shifts):
    """For each region that is shifted, its rolled covariance with the other regions, as [shift, all, all]."""
    n = len(A)
    out = {}
    for x in {p[0] for p in pairs.values()}:
        ix = I[x]
        full = np.zeros((len(shifts), n, n), np.float32)
        for lo, hi in ((0, ix[0]), (ix[-1] + 1, n)):        # the cells before and after the shifted region
            if hi > lo:
                full[:, ix[0]:ix[-1] + 1, lo:hi] = shifted(A[ix[0]:ix[-1] + 1], A[lo:hi], shifts)
        out[x] = full
    return out


class Fit:
    """pCCA of one session and epoch: C, r, wx, wy, nulls and significant dimensions for each pair of regions."""

    def __init__(self, s, segs, vmin, seeds=(0,), pairs=NP_PAIRS, dec=1, null_dec=(4, 4), spikes=None, fs=FS, k=KERNEL,
                 n_shift=100, keep_A=False, cca=False, seed_claim="fig1e-weight-overlap", cells=None):
        R = cells or region_cells(s)
        names = [a for a in ("CA1", "CA3", "RSC", "CA2", "DG") if a in R and any(a in (p[0], p[1]) + p[2] for p in pairs.values())]
        A, self.keep = matrix(s, np.concatenate([R[a] for a in names]), segs, fs, k, vmin, spikes, dec)
        sd = A.std(axis=1, dtype=np.float64) if A.shape[1] < 3e5 else np.array([a.std(dtype=np.float64) for a in A])
        ok = sd > 0
        self.unit, self.region = np.concatenate([R[a] for a in names])[ok], np.concatenate([[a] * len(R[a]) for a in names])[ok]
        self.dropped = int((~ok).sum())
        if not ok.all():
            A = A[ok]
        zscore(A)
        self.sd, self.T, self.pairs = sd[ok] * fs, A.shape[1], pairs
        self.I = {a: np.flatnonzero(self.region == a) for a in names}
        self.C = (A @ A.T / self.T).astype(float)
        self.B, self.null, self.null_cca, self.r, self.wx, self.wy = {}, {}, {}, {}, {}, {}
        for q in seeds:
            sh = np.random.default_rng(claim_seed(seed_claim, q)).integers(1, self.T, n_shift)
            d = null_dec[0] if q == 0 else null_dec[1]
            Ad = A if d == 1 else np.ascontiguousarray(A[:, ::d])
            B = bank(Ad, self.I, pairs, np.maximum(sh // d, 1))
            if q == 0:
                self.B = B
            for p, (x, y, z) in pairs.items():
                self.null[p, q] = null_first(self.C, B[x], self.I[x], self.I[y], cat(self.I, z))
                if cca:
                    self.null_cca[p, q] = null_first(self.C, B[x], self.I[x], self.I[y])
        for p, (x, y, z) in pairs.items():
            self.r[p], self.wx[p], self.wy[p] = pcca(self.C, self.I[x], self.I[y], cat(self.I, z))
        self.A = A if keep_A else None

    def nd(self, p, q=0):
        return nsig(self.r[p], self.null[p, q])

    def w(self, p, region, q=0, dims=None):
        """The region's weights in subspace p over its significant dimensions (or the first `dims`)."""
        W = self.wx[p] if self.pairs[p][0] == region else self.wy[p]
        return W[:, :self.nd(p, q) if dims is None else dims]

    def mag(self, p, region, q=0, dims=None):
        W = self.w(p, region, q, dims)
        return np.abs(W).max(1) if W.shape[1] else np.full(len(W), np.nan)


def angles(U, V):
    """Principal angles in degrees, largest first (paper's code)."""
    if U.shape[1] == 0 or V.shape[1] == 0:
        return np.array([np.nan])
    return np.rad2deg(subspace_angles(np.linalg.qr(U)[0], np.linalg.qr(V)[0]))


def block_moments(A, edges):
    """Sum, sum of outer products and length for each block of columns."""
    M = np.array([A[:, a:b].sum(1, dtype=np.float64) for a, b in zip(edges[:-1], edges[1:])])
    S = np.stack([A[:, a:b] @ A[:, a:b].T for a, b in zip(edges[:-1], edges[1:])]).astype(np.float64)
    return M, S, np.diff(edges)


def corr_of(M, S, n, pick):
    """Correlation matrix and SD over the picked blocks (cells silent in those blocks get zeros, hence weight 0)."""
    N, m = n[pick].sum(), M[pick].sum(0) / n[pick].sum()
    C = S[pick].sum(0) / N - np.outer(m, m)
    sd = np.sqrt(np.clip(np.diag(C), 0, None))
    g = sd > 1e-3
    q = np.where(g, 1 / np.where(g, sd, 1), 0)
    return C * np.outer(q, q), sd


def spectrum(C, B, ix, iy, iz):
    """All canonical correlations for each shift in B (as null_first, which keeps the first)."""
    S = _resid(C[np.ix_(ix, ix)], B[:, ix][:, :, iy].astype(float), C[np.ix_(iy, iy)], B[:, ix][:, :, iz].astype(float),
               C[np.ix_(iy, iz)], C[np.ix_(iz, iz)], 1e-3)
    G = np.linalg.inv(np.linalg.cholesky(S[0])) @ S[1] @ np.linalg.inv(np.linalg.cholesky(S[2])).T
    return np.linalg.svd(G, compute_uv=False)


LAGS = np.arange(-50, 51)      # samples of 0.8 ms: -40 to 40 ms


def lag_curves(f, dec=4):
    """Canonical correlations of each pair when X is delayed by each lag: positive lag = X leads Y."""
    A = np.ascontiguousarray(f.A)
    n, T = A.shape
    keep = np.arange(50, T - 50, dec)
    Ad = np.ascontiguousarray(A[:, keep])
    B = {}
    for x in {p[0] for p in f.pairs.values()}:
        ix = f.I[x]
        X = A[ix[0]:ix[-1] + 1]
        B[x] = np.zeros((len(LAGS), n, n), np.float32)
        for i, l in enumerate(LAGS):
            Xl = np.ascontiguousarray(X[:, 50 - l:T - 50 - l:dec])[:, :len(keep)]
            for lo, hi in ((0, ix[0]), (ix[-1] + 1, n)):
                if hi > lo:
                    B[x][i, ix[0]:ix[-1] + 1, lo:hi] = Xl @ Ad[lo:hi].T / len(keep)
    return {p: spectrum(f.C, B[x], f.I[x], f.I[y], cat(f.I, z)) for p, (x, y, z) in f.pairs.items()}


def within_angles(f, dims, n_blocks=200, n_start=100):
    """Largest and smallest angle (degrees) between a subspace fitted on half of the bins and (a) on the other half,
    (b) on all bins, for windows starting at n_start evenly spaced points; dims[p] is the set of dimensionalities."""
    e = np.linspace(0, f.T, n_blocks + 1).astype(int)
    M, S, n = block_moments(f.A, e)
    out, half = {}, n_blocks // 2
    for i in range(n_start):
        w = np.zeros(n_blocks, bool)
        w[i:i + half] = True
        C1, C2 = corr_of(M, S, n, w)[0], corr_of(M, S, n, ~w)[0]
        for p, (x, y, z) in f.pairs.items():
            iz = cat(f.I, z)
            a, b = pcca(C1, f.I[x], f.I[y], iz), pcca(C2, f.I[x], f.I[y], iz)
            for d in dims[p]:
                for r, u, v, full in ((x, a[1], b[1], f.wx[p]), (y, a[2], b[2], f.wy[p])):
                    for lab, o in (("a", v), ("b", full)):
                        g = angles(u[:, :d], o[:, :d])
                        out.setdefault((p, r, lab, d), []).append((g[0], g[-1]))
    med = lambda v: np.rad2deg(np.arcsin(np.median(np.sin(np.deg2rad(v)), axis=0)))
    res = {k: med(np.array(v)) for k, v in out.items()}
    res.update({(p, r, "c", d): np.array(v[0]) for (p, r, lab, d), v in out.items() if lab == "a"})
    return res


def window_fits(f, starts=(0,), n_blocks=200, claim="fig1g-rotation-within-vs-across", n_shift=100, dec=4):
    """Subspaces of a half-session window and of its complement, each with its own significant dimensions: for every
    start, a pair of {pair: (x weights, y weights)} cut to the dimensions that pass the surrogates of that half."""
    e, out = np.linspace(0, f.T, n_blocks + 1).astype(int), []
    M, S, n = block_moments(f.A, e)
    Ad = np.ascontiguousarray(f.A[:, ::dec])
    block = np.searchsorted(e, np.arange(0, f.T, dec), side="right") - 1
    for i in starts:
        w, both = np.zeros(n_blocks, bool), []
        w[i:i + n_blocks // 2] = True
        for h, pick in enumerate((w, ~w)):
            C, A = corr_of(M, S, n, pick)[0], np.ascontiguousarray(Ad[:, pick[block]])
            A[~zscore(A)] = 0
            sh = np.random.default_rng(claim_seed(claim) + 2 * i + h).integers(1, A.shape[1], n_shift)
            B, r, Cs = bank(A, f.I, f.pairs, sh), {}, (A @ A.T / A.shape[1]).astype(float)      # Cs from the same bins as B, so that every surrogate covariance is valid
            for p, (x, y, z) in f.pairs.items():
                iz = cat(f.I, z)
                c, wx, wy = pcca(C, f.I[x], f.I[y], iz)
                d = nsig(c, null_first(Cs, B[x], f.I[x], f.I[y], iz))
                r[p] = wx[:, :d], wy[:, :d]
            both.append(r)
        out.append(both)
    return out


# ---------------------------------------------------------------- behaviour
def track(s, maze="maze"):
    """Position along the track (cm), speed and frame times of a maze (frames are 40 ms)."""
    a, b = segments(s, maze)[0][0], segments(s, maze)[-1][1]
    m = (s["t"] >= a) & (s["t"] <= b)
    x = s["pos"][m, 0].copy()
    x = np.interp(np.arange(len(x)), np.flatnonzero(np.isfinite(x)), x[np.isfinite(x)])
    if np.ptp(x) < 5:           # M05_ses-20240729 is in metres, the other files in centimetres
        x = x * 100
    v = np.nan_to_num(s["speed"][m].ravel())
    return s["t"][m], x - np.percentile(x, 0.1), v


def trials(x, lo=0.15, hi=0.85):
    """Trial of every frame and its direction (+1 toward large x). A trial is one run from one water well to the
    other (claims file): the animal has to reach the end zone opposite to the last one, and trials are split where it
    turns, at the extreme position between two arrivals. The end zones (15% of the track) are a standard choice."""
    from scipy.ndimage import median_filter
    y = median_filter(x, 25)
    L = np.percentile(y, 99.9)
    side = np.where(y < lo * L, -1, np.where(y > hi * L, 1, 0))
    i = np.flatnonzero(side)
    ch = i[1:][side[i[1:]] != side[i[:-1]]]
    end = np.append(ch[1:], len(x))
    turn = np.array([a + np.argmax(y[a:b] * side[a]) for a, b in zip(ch, end)])
    tr = np.searchsorted(turn, np.arange(len(x)), side="right")
    return tr, -side[i[0]] * np.where(tr % 2 == 0, 1, -1)


def frame_counts(s, cells, t, spikes=None):
    """Spikes of each cell in each 40 ms frame."""
    sp = spikes if spikes is not None else s["spikes"]
    e = np.append(t, t[-1] + 0.04)
    g = np.append(np.diff(t) < 0.1, True)
    return np.stack([np.diff(np.searchsorted(sp[c], e)) * g for c in cells]).astype(np.float32)


def tuning(N, x, ok, n_bins, length, sd_cm=12.5):
    """Smoothed spikes over smoothed-free occupancy per position bin (rate in Hz); cells x bins."""
    b = np.clip((x / length * n_bins).astype(int), 0, n_bins - 1)
    O = np.zeros((n_bins, len(x)), np.float32)
    O[b[ok], np.flatnonzero(ok)] = 1
    occ = O.sum(1) * 0.04
    R = (N @ O.T) / np.where(occ > 0, occ, np.nan)
    R = np.where(np.isfinite(R), R, 0)
    from scipy.ndimage import gaussian_filter1d
    return gaussian_filter1d(R, sd_cm / (length / n_bins), axis=1, mode="nearest")


def par(f, items, n=4):
    with ThreadPoolExecutor(n) as e:
        return list(e.map(f, items))


# ---------------------------------------------------------------- one pass over a maze session
def bin_frames(f, t):
    """Frame (index into t) of every kept bin of a fit."""
    return np.concatenate([np.clip(np.searchsorted(t, a + (m + 0.5) / FS, side="right") - 1, 0, len(t) - 1) for a, n, m in f.keep])


def rho(C, wx, ix, wy, iy):
    a, b = wx, wy
    return a @ C[np.ix_(ix, iy)] @ b / np.sqrt((a @ C[np.ix_(ix, ix)] @ a) * (b @ C[np.ix_(iy, iy)] @ b))


def halves(f, s):
    """Within-maze cross-validation: fit on half of the trials, project on the other half, minus the MUA correlation."""
    t, x, v = track(s)
    tr = trials(x)[0][bin_frames(f, t)]
    e = np.r_[0, np.flatnonzero(np.diff(tr)) + 1, len(tr)]
    M, S, n = block_moments(f.A, e)
    lab = tr[e[:-1]]
    out = {}
    # consecutive runs have opposite directions, so (b) also separates the directions; (b2) alternates pairs of runs
    for name, g in (("a halves", lab < (lab.max() + 1) / 2), ("b alternate", lab % 2 == 0), ("b2 alternate pairs of runs", lab // 2 % 2 == 0)):
        part = [corr_of(M, S, n, g), corr_of(M, S, n, ~g)]
        for p, (rx, ry, rz) in f.pairs.items():
            ix, iy, v = f.I[rx], f.I[ry], []
            for (C1, _), (C2, sd2) in (part, part[::-1]):
                _, wx, wy = pcca(C1, ix, iy, cat(f.I, rz))
                m = rho(C2, sd2[ix] * f.sd[ix], ix, sd2[iy] * f.sd[iy], iy)
                v.append((rho(C2, wx[:, 0], ix, wy[:, 0], iy), m))
            out[name, p] = np.mean(v, 0)
    return out


def quick(s, segs, vmin, fs, k, spikes=None, dec=1, pairs=NP_PAIRS):
    """pCCA without surrogates."""
    return Fit(s, segs, vmin, seeds=(), fs=fs, k=k, spikes=spikes, dec=dec, pairs=pairs)


def thin(st, target, rng):
    """Random subsample of a spike train to `target` spikes; shorter trains are kept whole."""
    return st if len(st) <= target else np.sort(rng.choice(st, int(target), replace=False))


def thinned_fits(s, claim, seeds, qs=(25, 50, 75), dec=4):
    """ED Fig. 12: every pyramidal cell's maze spikes thinned to the q-th percentile of the cells' spike counts.
    The surrogates are computed for the first seed's thinning and reused for the others, to save time."""
    segs = segments(s, "maze")
    cells = np.concatenate(list(region_cells(s).values()))
    sp = {c: np.concatenate([s["spikes"][c][slice(*np.searchsorted(s["spikes"][c], ab))] for ab in segs]) for c in cells}
    n = np.array([len(sp[c]) for c in cells])
    out = {}
    for j in seeds:
        rng = np.random.default_rng(claim_seed(claim, j))
        for q in qs:
            tgt = np.percentile(n, q)
            g = out[q, j] = Fit(s, segs, 2.5, seeds=(0,) if j == seeds[0] else (), null_dec=(1, 1), dec=dec, spikes={c: thin(sp[c], tgt, rng) for c in cells})
            g.B = None
            if j != seeds[0]:
                g.null = out[q, seeds[0]].null
    return out


# ---------------------------------------------------------------- cells, sleep and replay (notebook 2)
def first_weights(f, p, region):
    """|weight| on the first dimension, by unit."""
    return dict(zip(f.unit[f.I[region]], np.abs(f.w(p, region, dims=1))[:, 0]))


def members(w):
    """Members and non-members: units above the 75th and below the 25th percentile of |weight| of their region."""
    u, x = np.array(list(w)), np.array(list(w.values()))
    return u[x > np.quantile(x, .75)], u[x < np.quantile(x, .25)]


def in_segments(st, segs):
    return [st[slice(*np.searchsorted(st, ab))] for ab in segs]


def project_1d(s, w, segs):
    """Projection of the activity z-scored within the epoch on weights {unit: signed weight}, one array per segment
    at 1250 Hz (the mean is left in, as it does not change a correlation)."""
    out = [np.zeros(int((b - a) * FS)) for a, b in segs]
    N = sum(map(len, out))
    for u, x in w.items():
        c = [smooth(counts(s["spikes"][u], a, len(o))) for (a, b), o in zip(segs, out)]
        m = sum(v.sum(dtype=float) for v in c) / N
        sd = np.sqrt(max(sum((v.astype(float) ** 2).sum() for v in c) / N - m * m, 0))
        if sd > 0:
            for o, v in zip(out, c):
                o += x / sd * v
    return out


def ripples_in(s, segs):
    a, b, l = s["SleepStates"]
    a, b = a[l == "Ripple"], b[l == "Ripple"]
    return [(x, y) for x, y in zip(a, b) if any(x >= p and y <= q for p, q in segs)]


@numba.njit(cache=False)
def _pairs(ts, js, n_src, tt, jt, n_tgt, h, lo):
    out = np.zeros((n_src, n_tgt, h.shape[0]))
    p, L = 0, h.shape[1]
    for i in range(len(ts)):
        while p < len(tt) and tt[p] < ts[i] + lo * 1e-3:
            p += 1
        q = p
        while q < len(tt):
            k = int(np.floor((tt[q] - ts[i]) * 1e3)) - lo
            if k >= L:
                break
            if k >= 0:
                for w in range(h.shape[0]):
                    out[js[i], jt[q], w] += h[w, k]
            q += 1
    return out


def hollow_filter(windows, sd=10, hollow=0.6, lo=-60, hi=160):
    """Lag weights that give the sum over a window (ms) of CCG minus its slow part (partially hollow Gaussian)."""
    k = np.arange(-50, 51)
    g = np.exp(-0.5 * (k / sd) ** 2)
    g[50] *= 1 - hollow
    g /= g.sum()
    lag = np.arange(lo, hi)
    return np.array([(m := ((lag >= a) & (lag < b)).astype(float)) - np.convolve(m, g, "same") for a, b in windows]), lo


def pair_ncc(s, src, tgt, segs, windows=((0, 30), (0, 50))):
    """(CCG - slow) / n summed over each window, for every source x target pair, over the segments."""
    h, lo = hollow_filter(windows)
    def merge(cells):
        v = [np.concatenate(in_segments(s["spikes"][c], segs)) for c in cells]
        t, j = np.concatenate(v), np.repeat(np.arange(len(cells)), [len(x) for x in v])
        o = np.argsort(t, kind="stable")
        return t[o], j[o], np.array([len(x) for x in v])
    ts, js, n = merge(src)
    tt, jt, _ = merge(tgt)
    return _pairs(ts, js, len(src), tt, jt, len(tgt), h, lo) / np.where(n > 0, n, np.nan)[:, None, None]


def wcorr(P):
    """Weighted correlation of time and position for posteriors P (time x position)."""
    t, x = np.arange(P.shape[0])[:, None], np.arange(P.shape[1])[None]
    s = P.sum()
    mt, mx = (P * t).sum() / s, (P * x).sum() / s
    return (P * (t - mt) * (x - mx)).sum() / np.sqrt((P * (t - mt) ** 2).sum() * (P * (x - mx) ** 2).sum())


@numba.njit(parallel=True, cache=False)
def seq_scores(N, starts, stops, logf, sumf, dt, shifts):
    """Weighted correlation of every event under the true (row 0) and 100 shifted tunings. N: bins x cells."""
    E, S, C, B = len(starts), shifts.shape[1], N.shape[1], logf.shape[1]
    out = np.full((E, S + 1), np.nan)
    for e in numba.prange(E):
        T = stops[e] - starts[e]
        for s in range(S + 1):
            ll = np.zeros((T, B))
            sf = np.zeros(B)
            for c in range(C):
                k = 0 if s == 0 else shifts[e, s - 1, c]
                for b in range(B):
                    sf[b] += sumf[c, (b - k) % B]
            for c in range(C):
                k = 0 if s == 0 else shifts[e, s - 1, c]
                for t in range(T):
                    n = N[starts[e] + t, c]
                    if n > 0:
                        for b in range(k):
                            ll[t, b] += n * logf[c, b - k + B]
                        for b in range(k, B):
                            ll[t, b] += n * logf[c, b - k]
            w = mt = mx = 0.0
            for t in range(T):
                m = -1e300
                for b in range(B):
                    ll[t, b] -= dt * sf[b]
                    m = max(m, ll[t, b])
                z = 0.0
                for b in range(B):
                    ll[t, b] = np.exp(ll[t, b] - m)
                    z += ll[t, b]
                for b in range(B):
                    ll[t, b] /= z
                    w += ll[t, b]; mt += ll[t, b] * t; mx += ll[t, b] * b
            mt /= w; mx /= w
            a = u = v = 0.0
            for t in range(T):
                for b in range(B):
                    a += ll[t, b] * (t - mt) * (b - mx); u += ll[t, b] * (t - mt) ** 2; v += ll[t, b] * (b - mx) ** 2
            if u > 0 and v > 0:
                out[e, s] = a / np.sqrt(u * v)
    return out


def smi(R):
    """Spatial modulation index and normalised entropy of tuning curves (cells x bins)."""
    p = R / np.maximum(R.sum(-1, keepdims=True), 1e-12)
    H = -(p * np.log(np.where(p > 0, p, 1))).sum(-1) / np.log(R.shape[-1])
    return np.where(R.sum(-1) > 0, 1 - H, np.nan), np.where(R.sum(-1) > 0, H, np.nan)


def hill(st, T, tr=0.0015):
    """Fraction of contaminating spikes from refractory violations (Hill et al. 2011), 0.5 when it has no solution."""
    n = len(st)
    k = (np.diff(st) < tr).sum() * T / (2 * tr * n * n) if n else np.nan
    return 0.5 if k > 0.25 else 0.5 * (1 - np.sqrt(1 - 4 * k))


# ---------------------------------------------------------------- manifolds (notebook 3)
def umap_embed(X, seed, epochs=200, shuffle=False):
    """The embedding of the rows of X. With shuffle, the rows are put in random order first and back after. Identical rows
    (bins in which every cell is silent) otherwise get neighbours in row order, which is time order, and the embedding of
    an almost silent population then shows a temporal structure that is not in the spikes (notebook 3 shows this)."""
    import warnings
    import umap
    warnings.filterwarnings("ignore")
    o = np.random.default_rng(seed).permutation(len(X)) if shuffle else np.arange(len(X))
    E = umap.UMAP(n_components=3, n_neighbors=15, min_dist=0.1, n_epochs=epochs, random_state=seed, n_jobs=1).fit_transform(X[o])
    out = np.empty_like(E)
    out[o] = E
    return out


def structure_index(X, f, n_bins=10, k=15):
    """Structure index (Methods; reference 105): 1 - 2/(n^2-n) times the summed overlaps, where the overlap of bins i
    and j is the share of i's k nearest neighbours, within the two bins' points, that belong to j."""
    from scipy.spatial import cKDTree
    b = np.clip(((f - f.min()) / np.ptp(f) * n_bins).astype(int), 0, n_bins - 1)
    g = [X[b == i] for i in range(n_bins)]
    g = [x for x in g if len(x) > k]
    n, tot = len(g), 0.0
    for i in range(n):
        for j in range(i + 1, n):
            t = cKDTree(np.vstack([g[i], g[j]]))
            m = len(g[i])
            tot += (t.query(g[i], k + 1)[1][:, 1:] >= m).mean() + (t.query(g[j], k + 1)[1][:, 1:] < m).mean()
    return 1 - 2 * tot / (n * n - n)


def manifold_scores(E, full, x, tr):
    from scipy.spatial import procrustes
    return 1 - procrustes(full, E)[2], structure_index(E, x), structure_index(E, tr)
