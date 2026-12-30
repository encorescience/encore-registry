"""A compiled version of the spectral parameterization algorithm (fooof 1.x, "fixed" aperiodic mode).

The paper parameterizes one spectrum per trial and electrode, about 650,000 of them for each way of
computing the spectra. The fooof package takes about 50 ms for each on this machine, hours in all. This
module runs the same steps as fooof 1.1.1's FOOOF.fit, in the same order, compiled with numba:

1. a straight line fitted to log power against log frequency, refitted on the points at or below the
   0.025 percentile of the flattened spectrum (`_robust_ap_fit`);
2. up to `max_peaks` peaks found one after another on the flattened spectrum (`_fit_peaks`), with the
   peaks near an edge or overlapping a larger one dropped (`_drop_peak_cf`, `_drop_peak_overlap`);
3. all peaks fitted together by bounded least squares (`_fit_peak_guess`);
4. the straight line refitted after the peaks are removed, and R2 of the whole model.

The straight lines are ordinary least squares, which is what fooof's iterative fit converges to. Step 3
minimizes the same cost from the same start and within the same bounds, with a projected
Levenberg-Marquardt search in place of scipy's trust region search, so the two can stop at slightly
different points. The notebook fits the same real spectra with both and prints the differences.
"""

import numpy as np
from numba import njit

LOG2 = 2 * np.sqrt(2 * np.log(2))


@njit(cache=False, fastmath=True)
def _line(x, y, mask):
    n = 0; sx = 0.0; sy = 0.0
    for i in range(x.size):
        if mask[i]:
            n += 1; sx += x[i]; sy += y[i]
    mx = sx / n; my = sy / n; sxx = 0.0; sxy = 0.0
    for i in range(x.size):
        if mask[i]:
            sxx += (x[i] - mx) ** 2; sxy += (x[i] - mx) * (y[i] - my)
    b = sxy / sxx
    return my - b * mx, b


REACH = 6.5        # a gaussian is taken as zero beyond this many sd (below 1e-9 of its height)


@njit(cache=False, fastmath=True)
def _span(f, c, s):
    df = f[1] - f[0]
    a = int(np.ceil((c - REACH * s - f[0]) / df)); b = int(np.floor((c + REACH * s - f[0]) / df)) + 1
    return max(a, 0), min(b, f.size)


@njit(cache=False, fastmath=True)
def _model(f, p, out):
    out[:] = 0.0
    for k in range(p.size // 3):
        c = p[3 * k]; h = p[3 * k + 1]; w = 1.0 / (2 * p[3 * k + 2] ** 2)
        a, b = _span(f, c, p[3 * k + 2])
        for i in range(a, b):
            out[i] += h * np.exp(-((f[i] - c) ** 2) * w)


@njit(cache=False, fastmath=True)
def _solve(B, b, m):
    """Cholesky solution of B x = b, in place; False when B is not positive definite."""
    for j in range(m):
        d = B[j, j]
        for k in range(j):
            d -= B[j, k] ** 2
        if d <= 0:
            return False
        d = np.sqrt(d); B[j, j] = d
        for i in range(j + 1, m):
            v = B[i, j]
            for k in range(j):
                v -= B[i, k] * B[j, k]
            B[i, j] = v / d
    for i in range(m):
        for k in range(i):
            b[i] -= B[i, k] * b[k]
        b[i] /= B[i, i]
    for i in range(m - 1, -1, -1):
        for k in range(i + 1, m):
            b[i] -= B[k, i] * b[k]
        b[i] /= B[i, i]
    return True


@njit(cache=False, fastmath=True)
def _peakfit(f, y, p, lo, hi, maxit):
    """Bounded least squares fit of a sum of gaussians (centre, height, sd for each)."""
    n = f.size; m = p.size; K = m // 3
    J = np.empty((m, n)); r = np.empty(n); q = np.empty(n); A = np.empty((m, m)); B = np.empty((m, m))
    g = np.empty(m); step = np.empty(m); new = np.empty(m); free = np.ones(m, dtype=np.bool_)
    lo_i = np.empty(K, dtype=np.int64); hi_i = np.empty(K, dtype=np.int64)
    for j in range(m):
        p[j] = min(max(p[j], lo[j]), hi[j])
    _model(f, p, q)
    cost = 0.0
    for i in range(n):
        r[i] = y[i] - q[i]; cost += r[i] ** 2
    lam = 1e-3; small = 0; c2 = cost
    for it in range(maxit):
        for k in range(K):
            c = p[3 * k]; h = p[3 * k + 1]; s = p[3 * k + 2]
            a, b = _span(f, c, s); lo_i[k] = a; hi_i[k] = b
            g0 = 0.0; g1 = 0.0; g2 = 0.0
            for i in range(a, b):
                d = f[i] - c; e = np.exp(-d * d / (2 * s * s)); v = h * e * d / (s * s)
                J[3 * k, i] = v; J[3 * k + 1, i] = e; J[3 * k + 2, i] = v * d / s
                g0 += v * r[i]; g1 += e * r[i]; g2 += v * d / s * r[i]
            g[3 * k] = g0; g[3 * k + 1] = g1; g[3 * k + 2] = g2
        for k in range(K):
            for l in range(k + 1):
                a = max(lo_i[k], lo_i[l]); b = min(hi_i[k], hi_i[l])
                for u in range(3):
                    for w in range(3):
                        v = 0.0
                        for i in range(a, b):
                            v += J[3 * k + u, i] * J[3 * l + w, i]
                        A[3 * k + u, 3 * l + w] = v; A[3 * l + w, 3 * k + u] = v
        for j in range(m):
            free[j] = not ((p[j] <= lo[j] and g[j] < 0) or (p[j] >= hi[j] and g[j] > 0))
        ok = False
        for attempt in range(12):
            for j in range(m):
                step[j] = g[j] if free[j] else 0.0
                for l in range(m):
                    B[j, l] = A[j, l] if free[j] and free[l] else 0.0
                B[j, j] = A[j, j] * (1 + lam) + 1e-12 if free[j] else 1.0
            if _solve(B, step, m):
                for j in range(m):
                    new[j] = min(max(p[j] + step[j], lo[j]), hi[j])
                _model(f, new, q)
                c2 = 0.0
                for i in range(n):
                    c2 += (y[i] - q[i]) ** 2
                if c2 < cost:
                    ok = True; break
            lam *= 4
        if not ok:
            break
        gain = (cost - c2) / cost
        p[:] = new; cost = c2; lam = max(lam / 5, 1e-10)
        for i in range(n):
            r[i] = y[i] - q[i]
        small = small + 1 if gain < 1e-6 else 0
        if small >= 2:
            break
    return p


@njit(cache=False)
def _fit_one(f, lf, y, wmin, wmax, max_peaks, min_height, thresh, maxit, peaks):
    n = f.size; df = f[1] - f[0]; allpts = np.ones(n, dtype=np.bool_)
    a, b = _line(lf, y, allpts)
    flat = y - a - b * lf
    flat[flat < 0] = 0
    t = np.percentile(flat, 0.025)
    a, b = _line(lf, y, flat <= t)
    flat = y - a - b * lf
    it = flat.copy(); G = np.empty((max_peaks, 3)); k = 0
    lo_s = wmin / 2; hi_s = wmax / 2
    while k < max_peaks:
        i = np.argmax(it); h = it[i]
        if h <= thresh * np.std(it) or not h > min_height:
            break
        side = -1
        for v in range(i - 1, 0, -1):
            if it[v] <= 0.5 * h:
                side = i - v; break
        for v in range(i + 1, n):
            if it[v] <= 0.5 * h:
                side = v - i if side < 0 else min(side, v - i); break
        s = (wmin + wmax) / 2 if side < 0 else side * 2 * df / LOG2
        s = min(max(s, lo_s), hi_s)
        G[k, 0] = f[i]; G[k, 1] = h; G[k, 2] = s; k += 1
        it = it - h * np.exp(-((f - f[i]) ** 2) / (2 * s * s))
    G = G[:k]
    keep = (np.abs(G[:, 0] - f[0]) > G[:, 2]) & (np.abs(G[:, 0] - f[-1]) > G[:, 2])
    G = G[keep]; G = G[np.argsort(G[:, 0])]
    keep = np.ones(len(G), dtype=np.bool_)
    for j in range(len(G) - 1):
        if G[j, 0] + 0.75 * G[j, 2] > G[j + 1, 0] - 0.75 * G[j + 1, 2]:
            keep[j if G[j, 1] <= G[j + 1, 1] else j + 1] = False
    G = G[keep]; k = len(G)
    pk = np.zeros(n)
    if k:
        p = G.copy().reshape(-1); lo = np.empty(3 * k); hi = np.empty(3 * k)
        for j in range(k):
            lo[3 * j] = max(G[j, 0] - 3 * G[j, 2], f[0]); hi[3 * j] = min(G[j, 0] + 3 * G[j, 2], f[-1])
            lo[3 * j + 1] = 0; hi[3 * j + 1] = np.inf
            lo[3 * j + 2] = lo_s; hi[3 * j + 2] = hi_s
        p = _peakfit(f, flat, p, lo, hi, maxit)
        _model(f, p, pk)
        for j in range(k):
            peaks[j, 0] = p[3 * j]; peaks[j, 2] = 2 * p[3 * j + 2]
            peaks[j, 1] = pk[np.argmin(np.abs(f - p[3 * j]))]
    a, b = _line(lf, y - pk, allpts)
    full = pk + a + b * lf
    c = np.corrcoef(y, full)[0, 1]
    return a, -b, c * c


@njit(cache=False)
def _fit_all(f, lf, Y, wmin, wmax, max_peaks, min_height, thresh, maxit):
    n = len(Y); out = np.full((n, 3), np.nan); peaks = np.full((n, max_peaks, 3), np.nan)
    for i in range(n):
        if np.all(np.isfinite(Y[i])):
            out[i] = _fit_one(f, lf, Y[i], wmin, wmax, max_peaks, min_height, thresh, maxit, peaks[i])
    return out, peaks


def fit(freqs, power, freq_range=(3, 55), width=(1, 8), max_peaks=8, min_height=0.05, thresh=2.0,
        maxit=200):
    """Parameterize spectra (last axis: frequency). Returns offset, exponent, R2 and the peaks
    (centre frequency, height above the aperiodic fit in log10 units, bandwidth), as fooof does."""
    k = (freqs >= freq_range[0]) & (freqs <= freq_range[1])
    shape = power.shape[:-1]
    Y = np.log10(np.asarray(power[..., k], dtype=float)).reshape(-1, k.sum())
    f = freqs[k].astype(float)
    out, peaks = _fit_all(f, np.log10(f), Y, float(width[0]), float(width[1]), int(max_peaks),
                          float(min_height), float(thresh), int(maxit))
    return (out[:, 0].reshape(shape), out[:, 1].reshape(shape), out[:, 2].reshape(shape),
            peaks.reshape(shape + (max_peaks, 3)))
