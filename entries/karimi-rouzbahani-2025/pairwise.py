"""The 13 directed connectivity measures of PySpi, rewritten for speed (Karimi-Rouzbahani 2025).

Each function gives, for one 2 s epoch of N contacts, an N x N matrix W with W[i, j] the measure from
contact i to contact j. They follow PySpi v1.1.0 (2024-05-21, the last release before the paper's code
was uploaded on 2024-07-31; its definitions of these measures are the same in v0.4 to v1.1.1) and the
packages it calls: cdt 0.5.23 (ANM, CDS, IGCI, RECI) and spectral_connectivity 1.1.2 (the spectral
measures). The notebook compares them with those packages on one real epoch (reference.py), and checks on
simulated signals that W[i, j] is the influence of i on j.

The compiled functions use strict floating-point arithmetic. With numba's relaxed flags (fastmath) the last
digits depended on which functions came from its cache, and factorisations that do not converge amplified that.

Where the parameters come from:
- z-scoring (ddof 1) and linear detrending of each epoch: PySpi's default (pyspi/data.py).
- CCE and DI: Gaussian estimator and history length 10, from the paper's Text S1 (PySpi's default is 5,
  kept as the variants CCE5 and DI5).
- SGC: nonparametric, mean over frequencies (Text S1 and Methods).
- All spectral measures: full band, averaged over frequency (Methods, Calculation of Directed
  Connectivity Measures). Tapers (time half-bandwidth 3, 5 tapers) are the packages' defaults.
- LMFIT: ridge regression with penalty 1 (Text S1, scikit-learn's default penalty).
"""
import numpy as np
from numba import njit
from scipy.linalg import cho_factor, cho_solve
from scipy.signal import detrend
from scipy.signal.windows import dpss
from scipy.special import ndtr, digamma

T = 512                       # 2 s at 256 Hz
NF = T // 2                   # frequencies 0..255 (the packages drop the Nyquist bin)
MEASURES = ["ANM", "IGCI", "CDS", "RECI", "CCE", "DI", "GD", "PSI", "DTF", "DCOH", "PDCOH", "SGC",
            "LMFIT"]          # the order of the paper's figures
SPECTRAL_T = ["DTF", "DCOH", "PDCOH", "SGC"]   # stored as (target, source) by PySpi before 3.0 (O1)
VARIANTS = ["CDS_raw", "CCE5", "DI5"]


def normalise(x):
    z = (x - x.mean(1, keepdims=True)) / x.std(1, ddof=1, keepdims=True)
    return detrend(z, axis=1)


# ---------------------------------------------------------------- causal-discovery measures (cdt)
@njit(cache=True)
def _rbf_centred(v):
    """cdt's rbf_dot with the median-distance width, centred on both sides."""
    m = v.size
    s = np.sort(v)
    half = m * (m - 1) // 4
    lo, hi = 0.0, s[-1] - s[0]
    for _ in range(30):                  # median of |v_i - v_j| over pairs, by bisection
        t = 0.5 * (lo + hi)
        c, j = 0, 0
        for i in range(m):
            while s[i] - s[j] > t:
                j += 1
            c += i - j
        if c > half:
            hi = t
        else:
            lo = t
    deg2 = 0.5 * (0.5 * (lo + hi)) ** 2
    K = np.empty((m, m))
    for i in range(m):
        K[i, i] = 1.0
        for j in range(i + 1, m):
            K[i, j] = K[j, i] = np.exp(-(v[i] - v[j]) ** 2 / 2.0 / deg2)
    r = np.zeros(m)
    for i in range(m):
        r[i] = K[i].sum() / m
    g = r.mean()
    for i in range(m):
        for j in range(m):
            K[i, j] += g - r[i] - r[j]
    return K


@njit(cache=True)
def _hsic_all(Kx, R):
    out = np.empty(R.shape[0])
    for k in range(R.shape[0]):
        out[k] = (Kx * _rbf_centred(R[k])).sum() / Kx.shape[0]
    return out


def anm(z):
    """HSIC between x and the residual of a Gaussian-process fit of y on x (fixed unit RBF, alpha 1e-10)."""
    n = len(z)
    idx = np.floor(np.r_[0:T:float(T - 1) / 199]).astype(int)   # cdt uses at most 200 points
    W = np.zeros((n, n))
    for i in range(n):
        K = np.exp(-0.5 * (z[i][:, None] - z[i][None]) ** 2)
        A = K.copy()
        A[np.diag_indices(T)] += 1e-10
        alpha = cho_solve(cho_factor(A, lower=True, check_finite=False), z.T, check_finite=False)
        r = (K @ alpha - z.T).T
        r = (r - r.mean(1, keepdims=True)) / r.std(1, keepdims=True)
        x = (z[i] - z[i].mean()) / z[i].std()
        W[i] = _hsic_all(_rbf_centred(x[idx]), r[:, idx].copy())
    return W


def igci(z):
    s = np.sort((z - z.mean(1, keepdims=True)) / z.std(1, keepdims=True), axis=1)
    d = np.diff(s, axis=1)
    with np.errstate(divide="ignore"):
        h = np.where(d > 0, np.log(np.where(d > 0, d, 1)), 0).sum(1) / (T - 1) + digamma(T) - digamma(1)
    return h[:, None] - h[None]


@njit(cache=True, error_model="numpy")
def _cds(z):
    n, t = z.shape
    d = np.empty((n, t), np.int64)
    for i in range(n):
        x = (z[i] - z[i].mean()) / z[i].std()
        xf = x[np.abs(x) < 3]
        x = (x - xf.mean()) / xf.std()
        for k in range(t):
            d[i, k] = int(min(6.0, max(-6.0, np.rint(x[k] * 2))))
    W = np.zeros((n, n))
    for i in range(n):
        cnt = np.zeros(13)
        for k in range(t):
            cnt[d[i, k] + 6] += 1
        for j in range(n):
            if i == j:
                continue
            sm = np.zeros(13)
            for k in range(t):
                sm[d[i, k] + 6] += z[j, k]
            sd = z[j].std()
            H = np.zeros((13, 13))
            for k in range(t):
                a = d[i, k] + 6
                v = np.rint((z[j, k] - sm[a] / cnt[a]) / sd * 2)
                H[a, int(min(6.0, max(-6.0, v))) + 6] += 1
            keep = cnt > 12
            m = keep.sum()
            P = np.zeros((m, 13))
            c = 0
            for a in range(13):
                if keep[a]:
                    P[c] = H[a] / cnt[a]
                    c += 1
            for b in range(13):
                P[:, b] -= P[:, b].mean()
            W[i, j] = P.std()
    return W


def reci(z):
    r = z.max(1, keepdims=True) - z.min(1, keepdims=True)
    u = (z - z.min(1, keepdims=True)) / r
    c = u ** 3
    c = c - c.mean(1, keepdims=True)
    y = u - u.mean(1, keepdims=True)
    sxy = c @ y.T
    return ((y ** 2).sum(1)[None] - sxy ** 2 / (c ** 2).sum(1)[:, None]) / T


def lmfit(z):
    y = z - z.mean(1, keepdims=True)
    s = y @ y.T
    b = s / (np.diag(s)[:, None] + 1.0)
    return (np.diag(s)[None] - 2 * b * s + b ** 2 * np.diag(s)[:, None]) / T


# ---------------------------------------------------------------- information theory (Gaussian)
@njit(cache=True, error_model="numpy")
def _last_pivot(A, n):
    """Variance of the last variable given the others, by Cholesky; nan when not positive definite."""
    for j in range(n):
        for k in range(j):
            A[j, j] -= A[j, k] ** 2
        if not A[j, j] > 0:
            return np.nan
        if j == n - 1:
            return A[j, j]
        A[j, j] = np.sqrt(A[j, j])
        for i in range(j + 1, n):
            s = A[i, j]
            for k in range(j):
                s -= A[i, k] * A[j, k]
            A[i, j] = s / A[j, j]
    return np.nan


@njit(cache=True)
def _lagcov(z, L):
    """S[a, b, i, j] = sum over t = L-1 .. T-1 of z_i[t-a] z_j[t-b], plus lag-trimmed means."""
    n, t = z.shape
    S = np.empty((L, L, n, n))
    for a in range(L):
        for b in range(L):
            S[a, b] = z[:, L - 1 - a:t - a].copy() @ z[:, L - 1 - b:t - b].copy().T
    return S


def cce_di(z, n_hist=(5, 10)):
    """Causally conditioned entropy and directed information, Gaussian, for each history length."""
    nmax = max(n_hist)
    N = len(z)
    cce = np.zeros((N, N))
    ent = np.zeros(N)
    out = {}
    for L in range(1, nmax + 1):
        S = _lagcov(z, L)
        m = np.stack([z[:, L - 1 - a:T - a].mean(1) for a in range(L)])
        nt = T - L + 1
        C = (S - nt * m[:, None, :, None] * m[None, :, None, :]) / (nt - 1)
        h, e = _cce_step(C)
        cce = cce + h
        ent = ent + e / L
        if L in n_hist:
            out[L] = (cce.copy(), ent[None] - cce)
    return out


@njit(cache=True)
def _cce_step(C):
    """H(y_t | y past L-1, x past L with the present) for x=i, y=j; and H of y's L-long embedding."""
    L, _, N, _ = C.shape
    c0 = np.log(2 * np.pi * np.e)
    h = np.zeros((N, N))
    e = np.zeros(N)
    for j in range(N):
        A = np.empty((L, L))
        for a in range(L):
            for b in range(L):
                A[a, b] = C[a, b, j, j]
        s = 0.0
        for k in range(1, L + 1):      # chain rule over the embedding
            s += 0.5 * (c0 + np.log(_last_pivot(A[:k, :k].copy(), k)))
        e[j] = s
    B = np.empty((2 * L, 2 * L))
    for i in range(N):
        for j in range(N):
            if i == j:
                continue
            for a in range(L):
                for b in range(L):
                    B[a, b] = C[a, b, i, i]
                    if a > 0 and b > 0:
                        B[L + a - 1, L + b - 1] = C[a, b, j, j]
                    if a > 0:
                        B[L + a - 1, b] = C[a, b, j, i]
                        B[b, L + a - 1] = B[L + a - 1, b]
            n = 2 * L
            for b in range(L):
                B[n - 1, b] = B[b, n - 1] = C[0, b, j, i]
                if b > 0:
                    B[n - 1, L + b - 1] = B[L + b - 1, n - 1] = C[0, b, j, j]
            B[n - 1, n - 1] = C[0, 0, j, j]
            h[i, j] = 0.5 * (c0 + np.log(_last_pivot(B.copy(), n)))
    return h, e


# ---------------------------------------------------------------- spectral measures
_w, _r = dpss(T, 3, 5, return_ratios=True)
TAPERS = _w[_r > 0.9]
N_TAPERS = len(TAPERS)


@njit(cache=True)
def _fft_tables(n):
    rev = np.zeros(n, np.int64)
    bits = int(np.round(np.log2(n)))
    for i in range(n):
        r = 0
        for b in range(bits):
            if i >> b & 1:
                r |= 1 << (bits - 1 - b)
        rev[i] = r
    return rev, np.exp(-2j * np.pi * np.arange(n // 2) / n)


REV, TW = _fft_tables(T)


@njit(cache=True)
def _fft(x, rev, tw, inverse):
    n = x.size
    for i in range(n):
        j = rev[i]
        if j > i:
            x[i], x[j] = x[j], x[i]
    size = 2
    while size <= n:
        half = size // 2
        step = n // size
        for s in range(0, n, size):
            for k in range(half):
                w = tw[k * step]
                if inverse:
                    w = np.conj(w)
                a = x[s + k]
                b = x[s + k + half] * w
                x[s + k] = a + b
                x[s + k + half] = a - b
        size *= 2
    if inverse:
        c = 1.0 / n
        for i in range(n):
            x[i] *= c


@njit(cache=True, error_model="numpy")
def _wilson(s11, s22, s12, rev, tw, tol=1e-8, maxit=60):
    """Minimum-phase factor of a 2 x 2 cross-spectrum (Wilson), as spectral_connectivity computes it.

    s11, s22 (real) and s12 are given at all T frequencies. Returns psi (T, 4), its zero-lag
    coefficients, and whether it converged.
    """
    n = s11.size
    nh = n // 2 + 1                       # the spectra of real signals: f and -f are conjugates
    psi = np.empty((nh, 4), np.complex128)
    a, d, b = s11.mean(), s22.mean(), s12.real.mean()
    l11 = np.sqrt(a)
    l21 = b / l11
    l22 = np.sqrt(d - l21 * l21)
    for f in range(nh):
        psi[f, 0], psi[f, 1], psi[f, 2], psi[f, 3] = l11, l21, 0.0, l22
    u = np.empty(n, np.complex128)
    v = np.empty(n, np.complex128)
    half = (n + 1) // 2
    c21 = np.empty(half)
    conv = False
    for it in range(maxit):
        for f in range(nh):
            p0, p1, p2, p3 = psi[f, 0], psi[f, 1], psi[f, 2], psi[f, 3]
            det = p0 * p3 - p1 * p2
            det = np.conj(det) * (1.0 / (det.real ** 2 + det.imag ** 2))
            i0, i1, i2, i3 = p3 * det, -p1 * det, -p2 * det, p0 * det
            sa, sd, sb = s11[f], s22[f], s12[f]
            t0 = i0 * sa + i1 * np.conj(sb)
            t1 = i0 * sb + i1 * sd
            t2 = i2 * sa + i3 * np.conj(sb)
            t3 = i2 * sb + i3 * sd
            g11 = (t0 * np.conj(i0) + t1 * np.conj(i1)).real + 1.0
            g22 = (t2 * np.conj(i2) + t3 * np.conj(i3)).real + 1.0
            u[f] = complex(g11, g22)
            v[f] = t0 * np.conj(i2) + t1 * np.conj(i3)
        for f in range(1, n - nh + 1):
            u[n - f] = u[f]
            v[n - f] = np.conj(v[f])
        _fft(u, rev, tw, True)           # lag coefficients: u = c11 + i c22, v = c12 (real)
        _fft(v, rev, tw, True)
        for k in range(half):
            c21[k] = v[(n - k) % n].real
        u[0] = complex(u[0].real * 0.5, u[0].imag * 0.5)
        v[0] = complex(v[0].real * 0.5, 0.0)
        for k in range(1, half):
            v[k] = complex(v[k].real, c21[k])
        u[half:] = 0
        v[half:] = 0
        _fft(u, rev, tw, False)
        _fft(v, rev, tw, False)
        err = 0.0
        for f in range(nh):
            m = (n - f) % n
            um, vm = np.conj(u[m]), np.conj(v[m])
            a11 = 0.5 * (u[f] + um)
            a22 = -0.5j * (u[f] - um)
            a12 = 0.5 * (v[f] + vm)
            a21 = -0.5j * (v[f] - vm)
            p0, p1, p2, p3 = psi[f, 0], psi[f, 1], psi[f, 2], psi[f, 3]
            q0 = p0 * a11 + p1 * a21
            q1 = p0 * a12 + p1 * a22
            q2 = p2 * a11 + p3 * a21
            q3 = p2 * a12 + p3 * a22
            for d in (q0 - p0, q1 - p1, q2 - p2, q3 - p3):
                e2 = d.real ** 2 + d.imag ** 2
                if not e2 <= err:
                    err = e2
            psi[f, 0], psi[f, 1], psi[f, 2], psi[f, 3] = q0, q1, q2, q3
        if not np.isfinite(err):
            break
        if err < tol * tol:
            conv = True
            break
    z0 = np.zeros(4)
    for f in range(nh):
        for k in range(4):
            z0[k] += psi[f, k].real / n * (1.0 if f == 0 or 2 * f == n else 2.0)
    return psi, z0, conv


@njit(cache=True)
def _sq(x):
    return x.real ** 2 + x.imag ** 2


@njit(cache=True, error_model="numpy")
def _into_first(p1, p2, x12, rev, tw, both):
    """DTF, DCOH and PDCOH from the second channel into the first, from the factor of the pair in this
    order; with `both`, also SGC into the first and into the second channel."""
    nf = rev.size // 2
    m = nf - 1
    res = np.full(5, np.nan)
    psi, z0, conv = _wilson(p1, p2, x12, rev, tw)
    det = z0[0] * z0[3] - z0[1] * z0[2]
    if not np.isfinite(det) or det == 0:
        return res, conv
    b0, b1, b2, b3 = z0[3] / det, -z0[1] / det, -z0[2] / det, z0[0] / det
    c11 = z0[0] ** 2 + z0[1] ** 2
    c22 = z0[2] ** 2 + z0[3] ** 2
    c12 = z0[0] * z0[2] + z0[1] * z0[3]
    rot_1 = c22 - c12 ** 2 / c11            # into the first channel
    rot_2 = c11 - c12 ** 2 / c22
    acc = np.zeros(3)
    g = np.zeros(2)
    ng = np.zeros(2)
    for f in range(1, nf):
        q0, q1, q2, q3 = psi[f, 0], psi[f, 1], psi[f, 2], psi[f, 3]
        h11 = _sq(q0 * b0 + q1 * b2)
        h12 = _sq(q0 * b1 + q1 * b3)
        acc[0] += h12 / (h11 + h12)
        acc[1] += h12 / np.sqrt(h11 + h12)
        acc[2] += h12 / (h12 + h11)         # |A12| = |H12/det|, |A22| = |H11/det|
        if both:
            h21 = _sq(q2 * b0 + q3 * b2)
            q = p1[f] - rot_1 * h12
            if q > 0:
                q = np.log(p1[f]) - np.log(q)
                if q > 0:
                    g[0] += q
                    ng[0] += 1
            q = p2[f] - rot_2 * h21
            if q > 0:
                q = np.log(p2[f]) - np.log(q)
                if q > 0:
                    g[1] += q
                    ng[1] += 1
    res[:3] = acc / m
    for k in range(2):
        if ng[k] >= 0.5 * m:
            res[3 + k] = g[k] / ng[k]
    return res, conv


@njit(cache=True, error_model="numpy")
def _directed(P, X, rev, tw):
    """DTF, DCOH, PDCOH and SGC of every pair; out[m, i, j] is i to j (source, target).

    As PySpi does, DTF, DCOH and PDCOH into a contact come from the factor of the pair with that contact
    first, so each pair is factorised in both orders (the factor depends a little on the order), and SGC
    takes both directions from the order of the contacts. Returns also the factorisations that converged.
    """
    n = P.shape[0]
    out = np.full((4, n, n), np.nan)
    nconv = 0
    for i in range(n):
        for j in range(i + 1, n):
            r, conv = _into_first(P[i], P[j], X[i, j], rev, tw, True)
            out[:3, j, i] = r[:3]
            out[3, j, i], out[3, i, j] = r[3], r[4]
            nconv += conv
            r, conv = _into_first(P[j], P[i], X[j, i], rev, tw, False)
            out[:3, i, j] = r[:3]
            nconv += conv
    return out, nconv


@njit(cache=True)
def _group_delay(sig, ph, df, step=6, mingroup=3):
    """|slope / 2 pi| of phase on frequency over the longest significant run, at independent bins."""
    P, F = sig.shape
    out = np.zeros(P)
    for p in range(P):
        best, bs, run = 0, 0, 0
        for f in range(F):
            if sig[p, f]:
                run += 1
                if run > best:
                    best, bs = run, f - run + 1
            else:
                run = 0
        k = (best + step - 1) // step
        if best == 0 or k < mingroup:
            continue
        sx = sy = sxx = sxy = 0.0
        for q in range(k):
            x = (bs + q * step) * df
            y = ph[p, bs + q * step]
            sx += x; sy += y; sxx += x * x; sxy += x * y
        out[p] = abs((sxy - sx * sy / k) / (sxx - sx * sx / k) / (2 * np.pi))
    return out


def spectral(z):
    """DTF, DCOH, PDCOH, SGC (source, target) and |PSI|, with what GD needs for any subset."""
    n = len(z)
    y = z - z.mean(1, keepdims=True)
    J = np.fft.fft(y[:, None] * TAPERS[None], axis=-1)
    P = (np.abs(J) ** 2).mean(1)
    X = np.einsum("ikf,jkf->ijf", J, J.conj()) / N_TAPERS
    D, nconv = _directed(P, X, REV, TW)
    iu, ju = np.triu_indices(n, 1)
    C = X[iu, ju, 1:NF] / np.sqrt(P[iu, 1:NF] * P[ju, 1:NF])
    c = C[:, ::6]
    cum = np.cumsum(c.conj(), axis=1)
    psi = np.zeros((n, n))
    psi[iu, ju] = psi[ju, iu] = np.abs((cum[:, :-1] * c[:, 1:]).sum(1).imag)
    bias = 1.0 / (2 * N_TAPERS - 2)
    mag = np.minimum(np.abs(C), 1 - np.finfo(float).eps)
    pval = 1 - ndtr((np.arctanh(mag) - bias) / np.sqrt(bias))
    return dict(zip(SPECTRAL_T, D)), psi, (pval, np.unwrap(np.angle(C), axis=1)), nconv


def group_delay(gd, n_all, sel):
    """GD of the contacts `sel`; its multiple-comparison threshold spans the pairs analysed together."""
    pval, ph = gd
    pos = np.full((n_all, n_all), -1)
    iu, ju = np.triu_indices(n_all, 1)
    pos[iu, ju] = np.arange(len(iu))
    a, b = np.triu_indices(len(sel), 1)
    k = pos[sel[a], sel[b]]
    p = pval[k]
    s = np.sort(p, axis=None)
    ok = np.nonzero(s <= 0.05 * np.arange(1, s.size + 1) / s.size)[0]
    thr = s[ok[-1]] if len(ok) else -1
    d = _group_delay(p <= thr, ph[k], 1.0 / T)
    W = np.zeros((len(sel),) * 2)
    W[a, b] = W[b, a] = d
    return W


def all_measures(x):
    """Every measure on one epoch (contacts x 512): raw matrices, GD's ingredients, factorisations converged."""
    z = normalise(x)
    it = cce_di(z)
    M = {"ANM": anm(z), "IGCI": igci(z), "CDS": _cds(z), "RECI": reci(z), "CCE": it[10][0],
         "DI": it[10][1], "LMFIT": lmfit(z), "CCE5": it[5][0], "DI5": it[5][1]}
    sp, M["PSI"], gd, nconv = spectral(z)
    M.update(sp)
    return M, gd, nconv


def to_weights(M):
    """The paper's conversion before the network step (Pap_method_visulisation.m), undefined as 0."""
    out = {}
    for k, W in M.items():
        W = np.array(W, float)
        np.fill_diagonal(W, 0)
        if k in ("CCE", "CCE5", "GD", "PSI"):
            W = np.abs(W)
        elif k in ("IGCI", "LMFIT", "CDS", "RECI"):
            if k == "CDS":
                out["CDS_raw"] = np.abs(W)
            W = np.abs(W)
            W = np.divide(1.0, W, out=np.zeros_like(W), where=W > 0)
        W[~np.isfinite(W)] = 0
        out[k] = W
    return out
