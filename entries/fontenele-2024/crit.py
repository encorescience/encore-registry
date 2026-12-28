"""Loading and measures for Fontenele et al. (2024) on Figshare 25451788 version 1.

Where each choice comes from is said beside it. "Methods" is the Materials and Methods of
doi:10.1126/sciadv.adj9303; letters in brackets are the common methods listed at the top of
claims/fontenele-2024.yaml. The paper says its analysis code is on Figshare 25451788; it is not
there, so nothing here comes from that code.
"""

import hashlib
import io
import json
import urllib.request
import zlib

import fsspec
import numpy as np
import pandas as pd
from numba import njit
from scipy import signal, sparse

ARTICLE = 25451788
VERSION = 1
DATASET = f"figshare:{ARTICLE}/{VERSION}"
API = f"https://api.figshare.com/v2/articles/{ARTICLE}/versions/{VERSION}"

DT = 0.05          # s, "The analyses in all panels were done with dT = 50 ms and an 8% threshold" (Figure 1 legend)
THETA = 8.0        # percentile of the population sum (same legend; "some percentile of X", Methods)
CUTOFF = 1.5       # decades, the critical dimension's cut-off (Figure 1J legend)

# Bounds on the fitted exponent and least number of events. The Methods do not mention any, but the
# fit needs them: as worded, the goodness-of-fit rule also passes exponential data over many decades with
# exponents near 0.3 (the notebook shows it). ASSUMPTION, the bounds of the authors' own routine
# plfit2023.m (github.com/jorge89/hidden-criticality-2026, commit 007fafe), whose steps are those of the
# Methods (all pairs, +-0.03, 10 points per decade): exponents 0.9 to 3.5, more than 20 events.
# Variants: "ref38", 0.7 to 2.0, the bounds of ref. 38, the method the paper says it built on (its
# Methods, and PLfitPLrange.m, doi:10.6084/m9.figshare.21954389.v1); "wide", 0.9 to 5; "literal", none.
BOUNDS = {"authors": (0.9, 3.5), "ref38": (0.7, 2.0), "wide": (0.9, 5.0), "literal": (-50.0, 50.0)}
MIN_EVENTS = {"authors": 21, "ref38": 21, "wide": 21, "literal": 2}

# Bins of Figure 2 in ms: the standard grid of [H], the paper does not list its own.
DT_MS = [1, 2, 3, 5, 7, 10, 15, 20, 30, 50, 100, 200, 500]
# Bins of Figure 3G in mean interspike intervals: log-spaced over its axis, 0.5 to 100; a standard grid.
MULT = [0.5, 1, 2, 3, 5, 7, 10, 15, 20, 30, 50, 70, 100]


def seeds(claim):
    """The claim's seed and the four more the protocol asks for (docs/protocol.md, Author, step 3)."""
    s = zlib.crc32(f"fontenele-2024/{claim}".encode())
    return [s, s + 1000, s + 2000, s + 3000, s + 4000]


# ---------------------------------------------------------------- loading

def list_files():
    """File name -> (id, size, md5) from the archive's record of the pinned version."""
    with urllib.request.urlopen(API) as r:
        record = json.load(r)
    return {f["name"]: (f["id"], f["size"], f["computed_md5"]) for f in record["files"]}


def read_bytes(files, name):
    """One file, streamed into memory and checked against the archive's MD5."""
    fid, size, md5 = files[name]
    with fsspec.open(f"https://ndownloader.figshare.com/files/{fid}", block_size=2**22) as f:
        data = f.read()
    if len(data) != size or hashlib.md5(data).hexdigest() != md5:
        raise OSError(f"{name}: does not match the archive's size and MD5")
    return data


def load_recording(files, r):
    spk = pd.read_csv(io.BytesIO(read_bytes(files, f"SPK_Rec_{r}.csv")))
    ws = pd.read_csv(io.BytesIO(read_bytes(files, f"WS_Rec_{r}.csv")))
    ids, unit = np.unique(spk["id"].to_numpy(), return_inverse=True)
    return dict(rec=r, ids=ids, unit=unit.astype(np.int32), ts=spk["ts"].to_numpy(),
                T=float(spk["ts"].iloc[-1]), wt=ws["time"].to_numpy(), ws=ws["ws"].to_numpy())


def load_all():
    files = list_files()
    n = sum(name.startswith("SPK") for name in files)
    return [load_recording(files, r) for r in range(n)]


def mean_isi(rec):
    """<ISI>: mean interval between the pooled spikes of all units [G]."""
    return float(np.mean(np.diff(rec["ts"])))


# ---------------------------------------------------------------- counts and PCA

class Counts:
    """Spike counts of one recording at one bin, with PCA [A, B].

    The population sum of a reconstruction Z V V' is Z w with w = V V' 1, so it is summed spike by
    spike and the bins by units matrix is never made dense. PCA is the eigendecomposition of the
    covariance matrix of Z (Methods, PCA), which is what sklearn's decomposition.PCA returns.
    `start` and `stop` select a part of the recording (s).
    """

    def __init__(self, rec, dt, start=0.0, stop=None, units=None):
        stop = rec["T"] if stop is None else stop
        self.dt, self.M = dt, int(np.floor((stop - start) / dt + 1e-9))      # whole bins only
        b = np.floor((rec["ts"] - start) / dt).astype(np.int64)
        keep = (b >= 0) & (b < self.M)
        u, n = rec["unit"], len(rec["ids"])
        if units is not None:                                # a subset of the units, renumbered
            new = np.full(n, -1, np.int32)
            new[units] = np.arange(len(units))
            u, n = new[u], len(units)
            keep &= u >= 0
        self.b, self.u, self.N = b[keep], u[keep], n
        self.X = np.bincount(self.b, minlength=self.M).astype(float)
        self._pca = None

    @property
    def Z(self):
        return sparse.csr_matrix((np.ones(len(self.b)), (self.b, self.u)), shape=(self.M, self.N))

    @property
    def cov(self):
        self.pca()
        return self._cov

    def pca(self):
        if self._pca is None:
            Z = self.Z
            mean = np.asarray(Z.mean(0)).ravel()
            self._cov = ((Z.T @ Z).toarray() - self.M * np.outer(mean, mean)) / (self.M - 1)
            lam, V = np.linalg.eigh(self._cov)
            self._pca = lam[::-1].clip(0), V[:, ::-1]
        return self._pca

    def weights(self, first, last, V=None):
        """w = V V' 1 for PCs first..last (counted from 1, inclusive)."""
        V = (self.pca()[1] if V is None else V)[:, first - 1:last]
        return V @ V.sum(0)

    def project(self, w):
        return np.bincount(self.b, weights=w[self.u], minlength=self.M)

    def psum(self, first=None, last=None):
        """Population sum of the counts, or of the counts rebuilt from PCs first..last."""
        if first is None or (first == 1 and last == self.N):     # all PCs give the counts back
            return self.X
        return self.project(self.weights(first, last))


# ---------------------------------------------------------------- avalanches [C]

@njit(cache=True)
def _runs(X, theta):
    n = len(X)
    S, T = np.empty(n // 2 + 1), np.empty(n // 2 + 1)
    k, s, t = 0, 0.0, 0
    started = X[0] <= theta                   # a run already open at the start is cut: left out
    for i in range(n):
        if X[i] > theta:
            if started:
                s += X[i] - theta
                t += 1
        else:
            if t > 0:
                S[k], T[k] = s, t
                k += 1
            started, s, t = True, 0.0, 0
    return S[:k], T[:k]                       # a run still open at the end is left out


def avalanches(X, pct=THETA, theta=None):
    """Sizes (sum of X minus threshold) and durations (bins) of the excursions above threshold."""
    theta = np.percentile(X, pct) if theta is None else theta
    return _runs(X, float(theta))


# ---------------------------------------------------------------- truncated power-law fit [D]

@njit(cache=True)
def _mean_u(b, R):
    """Mean of u = log(x/xm) under a density proportional to exp(b u) on 0..R; b = 1 - tau."""
    z = b * R
    if abs(z) < 1e-4:
        return R / 2 + b * R * R / 12
    return R / (-np.expm1(-z)) - 1 / b


@njit(cache=True)
def _fit_cont(m, R):
    lo, hi = -60.0 / R, 60.0 / R
    for _ in range(45):
        mid = (lo + hi) / 2
        if _mean_u(mid, R) < m:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


@njit(cache=True)
def _sums(a, m, M):
    """Sum of k^-a and of k^-a log k for k = m..M; direct, then Euler-Maclaurin for the long part.
    Terms are taken relative to m^-a, so that large exponents do not underflow."""
    s0 = s1 = 0.0
    lm = np.log(m)
    end = M if M - m < 24 else m + 11
    for k in range(m, end + 1):
        lk = np.log(k)
        f = np.exp(-a * (lk - lm))
        s0 += f
        s1 += f * lk
    if end < M:
        p, q = float(end + 1), float(M)
        lp, lq = np.log(p), np.log(q)
        fp, fq = np.exp(-a * (lp - lm)), np.exp(-a * (lq - lm))
        c = 1 - a
        if abs(c) < 1e-6:
            sc = np.exp(a * lm)
            i0, i1 = sc * (lq - lp), sc * (lq * lq - lp * lp) / 2
        else:
            i0 = (fq * q - fp * p) / c
            i1 = (fq * q * (lq - 1 / c) - fp * p * (lp - 1 / c)) / c
        s0 += i0 + (fp + fq) / 2 + (-a * fq / q + a * fp / p) / 12
        s1 += i1 + (fp * lp + fq * lq) / 2 + (fq / q * (1 - a * lq) - fp / p * (1 - a * lp)) / 12
    return s0, s1


@njit(cache=True)
def _fit_disc(mlog, m, M):
    lo, hi = -5.0, 25.0
    for _ in range(40):
        mid = (lo + hi) / 2
        s0, s1 = _sums(mid, m, M)
        if s1 / s0 > mlog:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


@njit(cache=True)
def _search(x, cum, los, his, discrete, tol, need, per_decade, tlo, thi, nmin, best):
    """Largest log10(xM/xm) over the candidate pairs whose fit passes. x sorted; los and his are
    candidate values, ascending. `best` is the fit to beat. Returns range, tau, xm, xM, n, F."""
    n = len(x)
    for a in range(len(los)):
        xm = los[a]
        i = np.searchsorted(x, xm)
        for c in range(len(his) - 1, -1, -1):
            xM = his[c]
            if xM <= xm:
                break
            r10 = np.log10(xM / xm)
            if r10 <= best[0]:
                break
            j = np.searchsorted(x, xM, side="right")
            k = j - i
            if k < nmin:
                break                         # fewer events still for a smaller xM
            mlog = (cum[j] - cum[i]) / k
            R = np.log(xM / xm)
            if discrete:
                tau = min(max(_fit_disc(mlog, int(xm), int(xM)), tlo), thi)
                tot = _sums(tau, int(xm), int(xM))[0]
            else:
                tau = min(max(1 - _fit_cont(mlog - np.log(xm), R), tlo), thi)
            # the data's CDF at 10 log-spaced values per decade from xm to xM (as plfit2023.m spaces them)
            p = max(2, int(per_decade * r10 + 1e-9))
            ok = 0
            for q in range(p):
                v = xm * np.exp(R * q / (p - 1))
                if discrete:
                    v = np.floor(v + 1e-9)
                    th = _sums(tau, int(xm), int(v))[0] / tot
                else:
                    z = (1 - tau) * R
                    th = q / (p - 1) if abs(z) < 1e-9 else np.expm1(z * q / (p - 1)) / np.expm1(z)
                emp = (np.searchsorted(x, v * (1 + 1e-12), side="right") - i) / k
                if abs(emp - th) <= tol:
                    ok += 1
            if ok / p >= need:
                best = (r10, tau, xm, xM, k, ok / p)
                break
    return best


def candidates(x, grid=40):
    """Observed values used as xm and xM: all of them, or the ones nearest a log grid of `grid`
    values per decade when there are more ([D] allows the grid when it is checked)."""
    v = np.unique(x)
    if grid is None or len(v) <= 1:
        return v
    g = np.arange(np.log10(v[0]), np.log10(v[-1]) + 1 / grid, 1 / grid)
    if len(v) <= len(g):
        return v
    i = np.clip(np.searchsorted(v, 10**g), 0, len(v) - 1)
    return np.unique(np.concatenate([v[i], v[[0, -1]]]))


def fit_power_law(x, discrete=False, grid=40, bounds="authors", tol=0.03, need=0.8, per_decade=10):
    """Methods, Avalanche analysis: the truncated power law with the largest range for which at
    least 0.8 of the resampled CDF points lie within 0.03 of the fit. Range 0 when none does or
    when there are fewer than two distinct values. The likelihood is concave in tau, so the bounded
    maximum is the unbounded one clipped to BOUNDS[bounds]."""
    x = np.sort(x[x > 0])
    if len(x) < 2 or x[0] == x[-1]:
        return dict(range=0.0, tau=np.nan, xm=np.nan, xM=np.nan, n=0, F=np.nan)
    cum = np.concatenate([[0.0], np.cumsum(np.log(x))])
    r = (0.0, np.nan, np.nan, np.nan, 0, np.nan)
    for g in ((40, None) if grid is None else (grid,)):      # all pairs start from the grid's fit, to skip shorter ranges
        v = candidates(x, g)
        r = _search(x, cum, v, v, discrete, tol, need, per_decade, *BOUNDS[bounds], MIN_EVENTS[bounds], r)
    return dict(zip(("range", "tau", "xm", "xM", "n", "F"), r))


@njit(cache=True)
def _plfit2023(x, cum, edges, whole, need, nmin):
    best = (0.0, np.nan, np.nan, np.nan, 0, np.nan)
    for a in range(len(edges) - 1):
        i = np.searchsorted(x, edges[a])
        for c in range(a + 1, len(edges)):
            xm, xM = edges[a], edges[c]
            j = np.searchsorted(x, xM, side="right")
            k = j - i
            if k < nmin or x[i] == x[j - 1]:
                continue
            if whole:
                xm, xM = x[i], x[j - 1]
            r10 = np.log10(xM / xm)
            if r10 <= best[0]:
                continue
            mlog, R = (cum[j] - cum[i]) / k, np.log(xM / xm)
            tau = _fit_disc(mlog, int(xm), int(xM)) if whole else 1 - _fit_cont(mlog - np.log(xm), R)
            tau = np.round(min(max(tau, 0.9), 3.5), 2)          # its list of exponents, 0.9:0.01:3.5
            if not whole and tau == 1:
                tau = 1 + 1e-9
            lo, hi = np.log(x[i]), np.log(x[j - 1])             # it resamples from the smallest to the largest event kept
            p = int(10 * r10 + 1e-9)
            if p < 1:
                continue
            tot = _sums(tau, int(xm), int(xM))[0] if whole else np.expm1((1 - tau) * R)
            ok = 0
            for q in range(p):
                v = np.exp(hi if q == p - 1 else lo + (hi - lo) * q / (p - 1)) * (1 + 1e-12)
                th = _sums(tau, int(xm), int(v))[0] / tot if whole else np.expm1((1 - tau) * np.log(v / xm)) / tot
                ok += abs((np.searchsorted(x, v, side="right") - i) / k - th) <= 0.03
            if ok / p >= need:
                best = (r10, tau, xm, xM, k, ok / p)
    return best


def plfit2023(x):
    """A port of plfit2023.m itself (commit above), all its choices together: cut-offs on a grid of 10
    log-spaced values per decade, exponents 0.9 to 3.5 in steps of 0.01, more than 20 events, and a discrete
    likelihood when the data are whole numbers. The share of points needed is the Methods' F >= 0.8."""
    x = np.sort(x[x > 0])
    none = dict(range=0.0, tau=np.nan, xm=np.nan, xM=np.nan, n=0, F=np.nan)
    if len(x) < 2 or x[0] == x[-1]:
        return none
    n = int(10 * np.log10(x[-1] / x[0]) + 1e-9)
    if n < 2:
        return none
    edges = np.logspace(np.log10(x[0]), np.log10(x[-1]), n)
    edges[0], edges[-1] = x[0], x[-1]                           # free of rounding
    r = _plfit2023(x, np.concatenate([[0.0], np.cumsum(np.log(x))]), edges, bool(np.all(x == np.round(x))), 0.8, 21)
    return dict(zip(("range", "tau", "xm", "xM", "n", "F"), r))


def analyse(X, pct=THETA, theta=None, grid=40, durations=True, max_avalanches=None, bounds="authors"):
    """Avalanches of X with the size fit (continuous), the duration fit with a discrete (Dd) and a
    continuous (Dc) likelihood, and the slopes of log S on log T [E], for single avalanches (`one`)
    and for the mean size at each duration (`avg`), within each fitted duration range."""
    S, T = avalanches(X, pct, theta)
    if max_avalanches is not None:
        S, T = S[:max_avalanches], T[:max_avalanches]
    out = dict(n=len(S), S=fit_power_law(S, grid=grid, bounds=bounds))
    if durations:
        out["Dd"] = fit_power_law(T, discrete=True, grid=grid, bounds=bounds)
        out["Dc"] = fit_power_law(T, discrete=False, grid=grid, bounds=bounds)
        for k in ("Dd", "Dc"):
            f = out[k]
            keep = (T >= f["xm"]) & (T <= f["xM"]) if f["n"] else np.zeros(len(T), bool)
            if len(np.unique(T[keep])) > 1:
                lt, ls = np.log(T[keep]), np.log(S[keep])
                f["one"] = np.polyfit(lt, ls, 1)[0]
                d, inv = np.unique(T[keep], return_inverse=True)
                f["avg"] = np.polyfit(np.log(d), np.log(np.bincount(inv, S[keep]) / np.bincount(inv)), 1)[0]
            else:
                f["one"] = f["avg"] = np.nan
    return out


def predicted(tau, tau_t, slope):
    """Predicted (tau, tau_t) from the crackling noise law (Methods, Crackling noise scaling law)."""
    return 1 - (1 - tau_t) / slope, 1 - (1 - tau) * slope


# ---------------------------------------------------------------- critical dimension [F]

def removal_ranges(counts, removed, **kw):
    """Size range of the population sum rebuilt from PCs d+1..N, for each d in `removed`."""
    return np.array([fit_power_law(avalanches(counts.psum(d + 1, counts.N))[0], **kw)["range"]
                     for d in removed])


def critical_dimension(ranges):
    """dc from the size range after removing d = 0, 1, 2, ... PCs [F]: (a) the first d below 1.5
    decades; (b) the d from which every larger number removed stays below. nan when the range
    starts below 1.5 or never falls below it."""
    low = np.asarray(ranges) < CUTOFF
    if low[0] or not low.any():
        return np.nan, np.nan
    a = int(np.argmax(low))
    b = int(np.nonzero(~low)[0][-1] + 1) if low[-1] else np.nan
    return a, b


# ---------------------------------------------------------------- Figure 4

def highpass(x, dt=DT, axis=0):
    """Methods, Decorrelated subspace: 0.1 to 100 Hz. At 50 ms the Nyquist frequency is 10 Hz, so only
    the lower edge acts. Zero-phase Butterworth of order 2, a standard choice: type and order are
    not in the paper."""
    sos = signal.butter(2, 0.1, "highpass", fs=1 / dt, output="sos")
    return signal.sosfiltfilt(sos, x, axis=axis)


def autocorrelation(x, nlag):
    x = x - x.mean()
    n = len(x)
    f = np.fft.rfft(x, 2 * n)
    c = np.fft.irfft(np.abs(f) ** 2)[:nlag + 1]
    return c / c[0]


def drop_lag(ac, level=0.1):
    """First lag (in bins) at which the autocorrelation is below `level`."""
    low = ac < level
    return int(np.argmax(low)) if low.any() else np.nan


# ---------------------------------------------------------------- likelihood comparison, Fig. S5

def aic_table(x, discrete):
    """AIC of power law, exponential and log-normal over all avalanches, from the smallest one up
    (Supplementary Text, Temporal coarse-graining reveals power-laws; no upper cut-off). Continuous
    densities on [min, inf), or their discrete forms on the integers from min for durations."""
    from scipy import optimize, special, stats
    x = np.asarray(x, float)
    n, m = len(x), x.min()
    lx = np.log(x)
    if discrete:
        nll_pl = lambda a: a * lx.sum() + n * np.log(special.zeta(a, m))
        r = optimize.minimize_scalar(nll_pl, bounds=(1.0001, 20), method="bounded")
        ll_pl = -r.fun
        p = 1 / (1 + x.mean() - m)
        ll_ex = n * np.log(p) + (x - m).sum() * np.log1p(-p) if p < 1 else 0.0
    else:
        a = 1 + n / np.sum(np.log(x / m))
        ll_pl = n * np.log((a - 1) / m) - a * np.sum(np.log(x / m))
        scale = x.mean() - m
        ll_ex = -n * np.log(scale) - n
    v, c = np.unique(x, return_counts=True)
    lv = np.log(v)

    def nll_ln(q):
        mu, s = q[0], np.exp(q[1])
        if discrete:                # mass between k - 1/2 and k + 1/2, above m - 1/2
            hi, lo = stats.norm.logsf((np.log(v - 0.5) - mu) / s), stats.norm.logsf((np.log(v + 0.5) - mu) / s)
            lp = hi + np.log(-np.expm1(np.minimum(lo - hi, -1e-300)))
            tail = stats.norm.logsf((np.log(m - 0.5) - mu) / s)
        else:
            lp = -lv - np.log(s) - 0.5 * np.log(2 * np.pi) - (lv - mu)**2 / (2 * s * s)
            tail = stats.norm.logsf((np.log(m) - mu) / s)
        val = -np.sum(c * (lp - tail))
        return val if np.isfinite(val) else 1e300

    fits = [optimize.minimize(nll_ln, q0, method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-5, fatol=1e-6))
            for q0 in ([lx.mean(), np.log(lx.std())], [lx.mean() - 2 * lx.std(), np.log(2 * lx.std())])]
    ll_ln = -min(f.fun for f in fits)
    aic = lambda ll, k: 2 * k - 2 * ll + (2 * k * k + 2 * k) / (n - k - 1)
    return dict(n=n, pl=aic(ll_pl, 1), exp=aic(ll_ex, 1), ln1=aic(ll_ln, 1), ln2=aic(ll_ln, 2))


# ---------------------------------------------------------------- one recording, all signals and bins

# The fits run on every signal: label -> (bounds, likelihood of durations, likelihood of sizes).
# "main" is reading (a) of [D], sizes continuous and durations discrete, with the authors' bounds;
# "cont" is reading (b), both continuous; "auto" takes sizes as discrete when they are whole numbers, as
# plfit2023.m does; "plfit2023" is a port of that routine with all its choices; the last three change the bounds.
FITS = {"main": ("authors", True, False), "cont": ("authors", False, False), "auto": ("authors", True, None), "plfit2023": ("port", None, None),
        "ref38": ("ref38", True, False), "wide": ("wide", True, False), "literal": ("literal", True, False)}


def fit_all(X, pct=THETA, theta=None, fits=FITS, max_avalanches=None, grid=40):
    """One row per entry of FITS: number of avalanches, size and duration ranges, exponents, events in
    the fits, and the two slopes [E]."""
    S, T = avalanches(X, pct, theta)
    if max_avalanches is not None:
        S, T = S[:max_avalanches], T[:max_avalanches]
    whole = len(S) > 0 and bool(np.all(S == np.round(S)))
    done, rows = {}, []
    for name in fits:
        bounds, disc_t, disc_s = FITS[name]
        ks, kt = ("S", bounds, whole if disc_s is None else disc_s), ("T", bounds, disc_t)
        if ks not in done:
            done[ks] = plfit2023(S) if bounds == "port" else fit_power_law(S, ks[2], grid, bounds)
        if kt not in done:
            f = plfit2023(T) if bounds == "port" else fit_power_law(T, disc_t, grid, bounds)
            f["one"] = f["avg"] = np.nan
            if f["n"]:
                k = (T >= f["xm"]) & (T <= f["xM"])
                d, inv = np.unique(T[k], return_inverse=True)
                f["one"] = np.polyfit(np.log(T[k]), np.log(S[k]), 1)[0]
                f["avg"] = np.polyfit(np.log(d), np.log(np.bincount(inv, S[k]) / np.bincount(inv)), 1)[0]
            done[kt] = f
        s, t = done[ks], done[kt]
        rows.append(dict(fit=name, n=len(S), rS=s["range"], tau=s["tau"], nS=s["n"], rT=t["range"],
                         tau_t=t["tau"], nT=t["n"], one=t["one"], avg=t["avg"]))
    return rows


def removal_curve(counts, upto=None, pct=THETA, stop_below=False, fit=fit_power_law, **kw):
    """Size range after removing PCs 1..d for d = 0..upto (default N - 1)."""
    upto = counts.N - 1 if upto is None else upto
    out = []
    for d in range(upto + 1):
        out.append(fit(avalanches(counts.psum(d + 1, counts.N), pct)[0], **kw)["range"])
        if stop_below and out[-1] < CUTOFF:
            break
    return np.array(out)


def bin_job(args):
    """Every avalanche measure and PCA measure of one recording at one bin. dca and dcb are the
    critical dimensions at 50 ms by readings (a) and (b) of [F], held fixed (reading a of [H]); dcH is
    found again at this bin by reading (a) of [F] (reading b of [H])."""
    rec, dt, dca, dcb, label, thresholds = args
    c = Counts(rec, dt)
    lam, V = c.pca()
    N, C = c.N, c.cov
    curve = removal_curve(c, stop_below=True)
    dcH = len(curve) - 1 if curve[-1] < CUTOFF and len(curve) > 1 else np.nan
    base = dict(rec=rec["rec"], label=label, dt=dt)
    pca = dict(base, dcH=dcH, var5=lam[:5].sum() / lam.sum())
    one = np.ones(N)
    cor = lambda a, b: (a @ C @ b) / np.sqrt((a @ C @ a) * (b @ C @ b))
    pca["corr5"] = cor(one, c.weights(1, 5))
    for name, d in (("dca", dca), ("dcH", dcH)):
        if np.isfinite(d):
            d = int(d)
            w = c.weights(1, d)
            var = w @ C @ w
            raw = (C @ w) / np.sqrt(np.diag(C) * var)
            Cr = (V[:, :d] * lam[:d]) @ V[:, :d].T
            reb = (Cr @ w) / np.sqrt(np.diag(Cr).clip(1e-300) * var)
            pca[f"engaged_raw_{name}"], pca[f"engaged_reb_{name}"] = int((raw > 0.2).sum()), int((reb > 0.2).sum())
    pca["N"] = N
    rows = []

    def add(signal, X, pct=THETA, theta=None, tag=None, fits=FITS):
        for r in fit_all(X, pct, theta, fits):
            rows.append(dict(base, signal=signal, pct=pct if tag is None else tag, **r))

    few = ("main", "cont", "plfit2023", "ref38", "literal")
    add("full", c.X)
    add("PC1-5", c.psum(1, 5))
    add("PC6-N", c.psum(6, N))
    signals = {"dca": dca, "dcb": dcb, "dcH": dcH}
    for name, d in signals.items():
        if np.isfinite(d):
            add(f"PC1-{name}", c.psum(1, int(d)))
            if d < N:
                add(f"PC{name}+1-N", c.psum(int(d) + 1, N), fits=few)
    if thresholds:
        for pct in (2, 4, 6, 10):
            add("full", c.X, pct, fits=few)
        add("full", c.X, theta=0.0, tag="zero count", fits=few)
        add("full", c.X, pct=0, tag="zero percentile", fits=few)
        for pct in (2, 4, 6, 10, 20, 30, 40):
            for name, d in signals.items():
                if np.isfinite(d):
                    add(f"PC1-{name}", c.psum(1, int(d)), pct, fits=few)
    return pca, rows


def engaged_job(args):
    """Units correlated above 0.2 with the critical population sum (fig2b-engaged-neurons), as in bin_job,
    with dc held at `d` and found again at this bin with the given bounds; raw is by the units' original
    counts, reb by their rebuilt ones."""
    rec, ms, d, bounds = args
    c = Counts(rec, ms / 1000)
    lam, V = c.pca()
    curve = removal_curve(c, stop_below=True, bounds=bounds)
    found = len(curve) - 1 if curve[-1] < CUTOFF and len(curve) > 1 else np.nan
    out = dict(rec=rec["rec"], ms=ms)
    for name, k in (("held", d), ("found", found)):
        out[f"raw_{name}"] = out[f"reb_{name}"] = np.nan
        if np.isfinite(k):
            k = int(k)
            w = c.weights(1, k)
            var = w @ c.cov @ w
            Cr = (V[:, :k] * lam[:k]) @ V[:, :k].T
            out[f"raw_{name}"] = int(((c.cov @ w) / np.sqrt(np.diag(c.cov) * var) > 0.2).sum())
            out[f"reb_{name}"] = int(((Cr @ w) / np.sqrt(np.diag(Cr).clip(1e-300) * var) > 0.2).sum())
    return out


def run_jobs(func, jobs, workers=4):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(func, jobs))


def dimension_job(rec):
    """Size range after removing PCs 1..d, for every d, and for PCs 1..d kept, at 50 ms and 8%."""
    c = Counts(rec, DT)
    c.pca()
    out = {}
    for name in ("authors", "ref38", "literal"):
        out["removed", name] = removal_curve(c, bounds=name)
        out["kept", name] = np.array([fit_power_law(avalanches(c.psum(1, d))[0], bounds=name)["range"]
                                      for d in range(1, c.N + 1)])
    # the candidate grid of plfit2023.m itself, 10 log-spaced cut-offs per decade
    out["removed", "grid10"] = removal_curve(c, grid=10)
    out["rest duration", "grid10"] = fit_power_law(avalanches(c.psum(6, c.N))[1], True, grid=10)["range"]
    out["removed", "plfit2023"] = removal_curve(c, fit=plfit2023)
    out["kept", "plfit2023"] = np.array([plfit2023(avalanches(c.psum(1, d))[0])["range"] for d in range(1, c.N + 1)])
    # every pair of observed values as cut-offs, as the Methods say, up to the first range below 1.5 decades
    out["removed", "all pairs"] = removal_curve(c, stop_below=True, grid=None)
    out["all pairs"] = [dict(r, fit="all pairs" + r["fit"].replace("main", "").replace("cont", " cont"), signal=s, rec=rec["rec"], at=50, grid="ms", pct="8")
                        for s, X in (("full", c.X), ("PC1-5", c.psum(1, 5)), ("PC6-N", c.psum(6, c.N)))
                        for r in fit_all(X, fits=("main", "cont"), grid=None)]
    return out
