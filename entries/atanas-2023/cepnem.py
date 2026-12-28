"""CePNEM (Atanas, Kim et al. 2023, Equation 1) fitted in Python, with the paper's encoding tests.

Model and priors are those of the paper's code (CePNEM.jl, src/model.jl, `nl10d`, commit e98e8a6;
scale constants from FlavellConstants.jl), as the claims file records. The inference differs. The
paper runs 11,000 steps of an adaptive MCMC in Gen for each neuron. Here five of the ten
parameters (c_v, c_h, c_P, n0, b), in which the model is linear with normal priors, are integrated
out exactly, and Metropolis sampling runs over the other five (c_vT, s, l, sigma_SE, sigma_noise).
Both target the same posterior. log(s) is on a grid of step 0.025 and log(l) on a grid of step
0.125; samples of log(s) are spread uniformly inside their grid cell. The grid is a numerical
choice. The step of log(s) was 0.1 at first, which is fine against the prior (SD 1) but coarse
against the posterior of neurons with little noise, and made c_v and c_h overconfident
(verifier, round 1); the cell `calibration` of the SWF415 notebook shows the rank test.

The tests follow Methods, "Statistical tests to determine encoding properties of neurons" and
"Statistical tests to examine dynamic changes in neural encoding", in the form of
CePNEMAnalysis.jl (src/encoding-categorization.jl, src/encoding-change.jl, commit 69c54cd).
"""
import math
from collections import OrderedDict

import numpy as np
from numba import njit, prange
from scipy.linalg import eigh, toeplitz
from scipy.signal import lfilter
from scipy.special import ndtr

V_STD, H_STD, P_STD = 0.06030961137253011, 0.49429038957075727, 1.2772001409506841
SCALE = np.array([V_STD, H_STD, P_STD])
DS = 0.025                                         # step of the grid of log(s)
S0 = np.round(np.arange(-4, 4.0001, DS), 4)        # log(s / 10)
L0 = np.round(np.arange(-3, 3.001, 0.125), 3)      # log(l / 20)
# order of a stored sample
CVT, CV, CH, CP, N0, LOGS, B, ELL0, SSE0, SN0 = range(10)
THRESH_ARTIFACT, THRESH_WEAK = 0.125, 0.25          # Methods, Statistical encoding tests

_EIG = {}


def _eigs(T):
    """Leading eigenpairs of the squared-exponential kernel for every l, concatenated."""
    if T not in _EIG:
        us, lams, off = [], [], [0]
        for l0 in L0:
            lam, u = eigh(toeplitz(np.exp(-0.5 * (np.arange(T) / (20 * np.exp(l0))) ** 2)))
            keep = lam > 1e-4
            us.append(u[:, keep][:, ::-1]); lams.append(lam[keep][::-1]); off.append(off[-1] + keep.sum())
        _EIG[T] = (np.concatenate(us, 1), np.concatenate(lams), np.array(off))
    return _EIG[T]


def ewma(u, s, a0=0.0):
    """a[t] = u[t]/(s+1) + a[t-1] s/(s+1), a[0-] = a0, along the first axis."""
    r = s / (s + 1)
    u = np.asarray(u, float)
    zi = np.broadcast_to(np.asarray(a0, float) * r, u.shape[1:])[None]
    return lfilter([1 / (s + 1)], [1, -r], u, axis=0, zi=np.array(zi))[0]


def drives(v, h, P):
    """Six inputs: v, h, P (scaled), during forward (v >= 0) and during reverse movement."""
    beh = np.column_stack([v, h, P]) / SCALE
    rev = (v < 0)[:, None]
    return np.hstack([beh * ~rev, beh * rev])


class Design:
    """Everything the fits of one time range share: filtered behavior, projected on the kernels."""

    def __init__(self, v, h, P, fits=True):
        """With fits=False the large tables that only the sampler needs are dropped."""
        self.v, self.h, self.P = (np.asarray(x, float) for x in (v, h, P))
        self.T = T = len(v)
        self.U, self.lam, self.off = _eigs(T)
        d = drives(self.v, self.h, self.P)
        t = np.arange(1, T + 1)
        self.X = np.empty((len(S0), T, 8))
        for i, s0 in enumerate(S0):
            s = 10 * np.exp(s0)
            r = (s / (s + 1)) ** t
            self.X[i, :, :6] = ewma(d, s)
            self.X[i, :, 6], self.X[i, :, 7] = r, 1 - r      # n0, b
        self.XX = np.einsum("sti,stj->sij", self.X, self.X, optimize=True)
        if fits:
            self.ZX = np.stack([(x.T @ self.U).astype("f4") for x in self.X])   # s, 8, K
        else:
            self.X = self.U = None
        self._ratios(d)

    def _ratios(self, d):
        """sigma_D/sigma_M per behavior on the s grid (strength.jl): model with one behavior only,
        starting at its mean. With velocity set to 0 the code takes the forward gain throughout."""
        n = len(S0)
        self.vd = np.cov(np.column_stack([d[:, 0], d[:, 3]]).T)
        self.vm = np.empty((n, 2, 2)); self.rh = np.empty(n); self.rp = np.empty(n)
        h, P = self.h, self.P
        for i, s0 in enumerate(S0):
            s = 10 * np.exp(s0)
            f = np.column_stack([ewma(d[:, 0], s, d[:, 0].mean()), ewma(d[:, 3], s, d[:, 3].mean())])
            self.vm[i] = np.cov(f.T)
            self.rh[i] = h.std() / ewma(h, s, h.mean()).std()
            self.rp[i] = P.std() / ewma(P, s, P.mean()).std() if P.std() > 1e-9 else np.inf

    def ranges(self):
        """Behavior values of the deconvolved activity matrix (Methods; compute_range)."""
        v = self.v
        a, b = np.median(v[v < 0]) if (v < 0).any() else np.nan, np.median(v[v > 0]) if (v > 0).any() else np.nan
        return np.array([a, a / 100, b / 100, b]), np.percentile(self.h, [25, 75]), np.percentile(self.P, [25, 75])


@njit(fastmath=True, cache=True)
def _gram(ZX, zy, lam, XX, Xy, yy, a, b, sse2, sn2, T, w, buf, G, g):
    winf = 1.0 / sn2
    ld = (T - (b - a)) * np.log(sn2)
    n = b - a
    for k in range(n):
        w[k] = sse2 * lam[a + k] + sn2
    for k in range(0, n, 16):                     # one logarithm for a product of 16 variances
        d = 1.0
        for i in range(k, min(k + 16, n)):
            d *= w[i]
        ld += np.log(d)
    for k in range(n):
        w[k] = 1.0 / w[k] - winf
    q = buf[:n]
    for i in range(8):
        zi = ZX[i, a:b]
        for k in range(n):
            q[k] = w[k] * zi[k]
        for j in range(i, 8):
            zj = ZX[j, a:b]
            acc = 0.0
            for k in range(n):
                acc += q[k] * zj[k]
            G[i, j] = acc + winf * XX[i, j]; G[j, i] = G[i, j]
        zz = zy[a:b]
        acc = 0.0
        for k in range(n):
            acc += q[k] * zz[k]
        g[i] = acc + winf * Xy[i]
    acc = 0.0
    for k in range(n):
        acc += w[k] * zy[a + k] * zy[a + k]
    return -0.5 * (ld + acc + winf * yy)


@njit(fastmath=True, cache=True)
def _marg(G, g, cvt, M, m, L, z):
    """log|I+G5| and quadratic term after c_v, c_h, c_P, n0, b are integrated out."""
    q = np.sqrt(cvt * cvt + 1); f = (cvt + 1) / q; r = (1 - cvt) / q
    for i in range(3):
        for j in range(i, 3):
            M[i, j] = f * f * G[i, j] + f * r * (G[i, 3 + j] + G[3 + i, j]) + r * r * G[3 + i, 3 + j]
        for j in range(2):
            M[i, 3 + j] = f * G[i, 6 + j] + r * G[3 + i, 6 + j]
        m[i] = f * g[i] + r * g[3 + i]
    M[3, 3] = G[6, 6]; M[3, 4] = G[6, 7]; M[4, 4] = G[7, 7]; m[3] = g[6]; m[4] = g[7]
    out = 0.0
    for i in range(5):
        for j in range(i, 5):
            acc = M[i, j] + (1.0 if i == j else 0.0)
            for k in range(i):
                acc -= L[i, k] * L[j, k]
            if i == j:
                L[i, i] = np.sqrt(acc)
            else:
                L[j, i] = acc / L[i, i]
        acc = m[i]
        for k in range(i):
            acc -= L[i, k] * z[k]
        z[i] = acc / L[i, i]
        out += 0.5 * z[i] * z[i] - np.log(L[i, i])
    return out


@njit(cache=True)
def _chain(ZX, zy, lam, off, XX, Xy, yy, T, s0g, l0g, n_init, n_burn, n_keep, thin, seed, out):
    np.random.seed(seed)
    nS, nL = len(s0g), len(l0g)
    w = np.empty(T); buf = np.empty(T); G = np.empty((8, 8)); g = np.empty(8); G2 = np.empty((8, 8)); g2 = np.empty(8)
    M = np.zeros((5, 5)); m = np.empty(5); L = np.zeros((5, 5)); z = np.empty(5)
    best = -np.inf; cur = np.zeros(5)
    ds, dl = s0g[1] - s0g[0], l0g[1] - l0g[0]
    jump = int(round(0.2 / ds))                   # largest short move of log(s), 0.2; the long one is 0.8
    for _ in range(n_init):                       # start: best of n_init draws from the prior
        i_s = min(nS - 1, max(0, int(round((np.random.normal() - s0g[0]) / ds))))
        i_l = min(nL - 1, max(0, int(round((np.random.normal() - l0g[0]) / dl))))
        a, b = np.random.normal(), np.random.normal()
        base = _gram(ZX[i_s], zy, lam, XX[i_s], Xy[i_s], yy, off[i_l], off[i_l + 1],
                     0.25 * np.exp(2 * a), 0.015625 * np.exp(b), T, w, buf, G, g)
        for _k in range(4):
            c = np.random.normal()
            lp = base + _marg(G, g, c, M, m, L, z)
            if lp > best:
                best = lp; cur[0] = c; cur[1] = i_s; cur[2] = i_l; cur[3] = a; cur[4] = b
    c = cur[0]; i_s = int(cur[1]); i_l = int(cur[2]); a = cur[3]; b = cur[4]

    base = _gram(ZX[i_s], zy, lam, XX[i_s], Xy[i_s], yy, off[i_l], off[i_l + 1],
                 0.25 * np.exp(2 * a), 0.015625 * np.exp(b), T, w, buf, G, g)
    lp = base + _marg(G, g, c, M, m, L, z) - 0.5 * (c * c + s0g[i_s] ** 2 + l0g[i_l] ** 2 + a * a + b * b)
    step = np.array([0.15, 0.15, 0.15]); n_out = 0; acc2 = 0.0; mu = 0.0
    for it in range(n_burn + n_keep * thin):
        for mv in range(7):
            if mv >= 4 and it % 3 != mv - 4:       # the wide moves take turns
                continue
            i_s2, i_l2, a2, b2, c2 = i_s, i_l, a, b, c
            if mv == 0:
                a2 = a + step[0] * np.random.normal(); b2 = b + step[0] * np.random.normal()
            elif mv == 1:
                k = 1 + np.random.randint(2); k = k if np.random.random() < .5 else -k
                i_l2 = i_l + k; a2 = a + 1.0 * k * dl + step[1] * np.random.normal()
            elif mv == 2:
                k = 1 + np.random.randint(3); k = k if np.random.random() < .5 else -k
                i_l2 = i_l + k; a2 = a + step[2] * np.random.normal()
            elif mv == 3:
                k = 1 + np.random.randint(jump); i_s2 = i_s + (k if np.random.random() < .5 else -k)
            elif mv == 4:
                k = 1 + np.random.randint(4 * jump); i_s2 = i_s + (k if np.random.random() < .5 else -k)
            elif mv == 5:                          # any s, new c_vT from the prior half of the time
                i_s2 = np.random.randint(nS)
                if np.random.random() < .5:
                    c2 = np.random.normal()
            else:
                a2 = np.random.normal(); b2 = b + 0.05 * np.random.normal(); i_l2 = int(round((np.random.normal() - l0g[0]) / dl))
            if i_s2 < 0 or i_s2 >= nS or i_l2 < 0 or i_l2 >= nL:
                continue
            base2 = _gram(ZX[i_s2], zy, lam, XX[i_s2], Xy[i_s2], yy, off[i_l2], off[i_l2 + 1],
                          0.25 * np.exp(2 * a2), 0.015625 * np.exp(b2), T, w, buf, G2, g2)
            lp2 = base2 + _marg(G2, g2, c2, M, m, L, z) - 0.5 * (
                c2 * c2 + s0g[i_s2] ** 2 + l0g[i_l2] ** 2 + a2 * a2 + b2 * b2)
            corr = 0.0
            if c2 != c:
                corr += 0.5 * (c2 * c2 - c * c)    # proposal density of the prior draw
            if mv == 6:
                if i_l2 < 0 or i_l2 >= nL:
                    continue
                corr += 0.5 * (a2 * a2 - a * a + l0g[i_l2] ** 2 - l0g[i_l] ** 2)
            ok = np.log(np.random.random()) < lp2 - lp + corr
            if ok:
                c, i_s, i_l, a, b, lp, base = c2, i_s2, i_l2, a2, b2, lp2, base2
                G, G2 = G2, G; g, g2 = g2, g
            if mv < 3 and it < n_burn:
                step[mv] = min(1.5, max(0.02, step[mv] * (1.1 if ok else 0.93)))
        for mv in range(6):                       # c_vT alone reuses the Gram matrix
            u = mv % 3
            if u == 0:
                c2 = c + 0.2 * np.random.normal(); corr = 0.0
            elif u == 1:
                c2 = c + 1.0 * np.random.normal(); corr = 0.0
            else:
                c2 = np.random.normal(); corr = 0.5 * (c2 * c2 - c * c)
            lp2 = base + _marg(G, g, c2, M, m, L, z) - 0.5 * (
                c2 * c2 + s0g[i_s] ** 2 + l0g[i_l] ** 2 + a * a + b * b)
            if np.log(np.random.random()) < lp2 - lp + corr:
                c, lp = c2, lp2
        if it >= n_burn and (it - n_burn) % thin == 0:
            _marg(G, g, c, M, m, L, z)            # draw the linear parameters given the rest
            for i in range(4, -1, -1):
                acc = z[i] + np.random.normal()
                for k in range(i + 1, 5):
                    acc -= L[k, i] * m[k]
                m[i] = acc / L[i, i]
            o = out[n_out]; n_out += 1
            o[0] = c; o[1] = m[0]; o[2] = m[1]; o[3] = m[2]; o[4] = m[3]; o[6] = m[4]
            o[5] = s0g[i_s] + ds * (np.random.random() - 0.5)
            o[7] = l0g[i_l]; o[8] = a; o[9] = b
            for j in range(3):                    # mean and SD of c_v, c_h, c_P given the other five
                acc2 = 0.0; mu = 0.0
                for i in range(j, 5):             # column j of inv(L)
                    acc = 1.0 if i == j else 0.0
                    for k in range(j, i):
                        acc -= L[i, k] * m[k]
                    m[i] = acc / L[i, i]
                    acc2 += m[i] * m[i]; mu += m[i] * z[i]
                o[10 + j] = mu; o[13 + j] = np.sqrt(acc2)


@njit(parallel=True, cache=True)
def _fit_all(ZX, Zy, lam, off, XX, Xy, yy, T, s0g, l0g, n_init, n_burn, n_keep, thin, seeds, out):
    N, C = out.shape[0], out.shape[1]
    for j in prange(N * C):
        n, c = j // C, j % C
        _chain(ZX, Zy[n], lam, off, XX, Xy[n], yy[n], T, s0g, l0g, n_init, n_burn, n_keep, thin, seeds[n, c], out[n, c])


def fit(design, Y, rng, n_chains=2, n_keep=500, thin=2, n_burn=300, n_init=150):
    """Posterior samples for traces Y (time x neurons, z-scored): neurons x chains x samples x 16, the
    ten parameters, then mean and SD of c_v, c_h and c_P given the other parameters of the sample."""
    D = design
    Y = np.asarray(Y, float)
    Zy = np.ascontiguousarray((D.U.T @ Y).T)
    Xy = np.ascontiguousarray(np.einsum("sti,tn->nsi", D.X, Y, optimize=True))
    out = np.empty((Y.shape[1], n_chains, n_keep, 16))
    seeds = rng.integers(0, 2 ** 31 - 1, (Y.shape[1], n_chains))
    _fit_all(D.ZX, Zy, D.lam, D.off, D.XX, Xy, (Y ** 2).sum(0), D.T, S0, L0, n_init, n_burn, n_keep, thin, seeds, out)
    return out


def rhat(x):
    """Split-free Gelman-Rubin statistic; x is (..., chains, samples)."""
    n = x.shape[-1]
    W = x.var(-1, ddof=1).mean(-1); Bv = x.mean(-1).var(-1, ddof=1)
    return np.sqrt(((n - 1) / n * W + Bv) / np.maximum(W, 1e-12))


# ---------------------------------------------------------------- tests on posterior samples

BEH = ("v", "h", "P")
#: tuning quantities per behavior: slope during forward, during reverse, their difference, their sum
Q = ("F", "R", "rect", "all")


def gains(cvt):
    q = np.sqrt(cvt ** 2 + 1)
    return (cvt + 1) / q, (1 - cvt) / q


def tunings(p, ranges):
    """Deconvolved tuning of each sample (Methods, Deconvolved activity matrix): (..., 3, 4)."""
    vr, hr, Pr = ranges
    f, r = gains(p[..., CVT])
    vF, vR = f * p[..., CV] * (vr[3] - vr[2]) / V_STD, r * p[..., CV] * (vr[1] - vr[0]) / V_STD
    hF, hR = (g * p[..., CH] * (hr[1] - hr[0]) / H_STD for g in (f, r))
    PF, PR = (g * p[..., CP] * (Pr[1] - Pr[0]) / P_STD for g in (f, r))
    return np.stack([np.stack([a, b, a - b, a + b], -1) for a, b in ((vF, vR), (hF, hR), (PF, PR))], -2)


def _s_index(p):
    return np.clip(np.round((p[..., LOGS] - S0[0]) / DS).astype(int), 0, len(S0) - 1)


def deconv_ratio(design, p):
    """sigma_D / sigma_M for each sample and behavior."""
    i = _s_index(p)
    f, r = gains(p[..., CVT])
    q = lambda c: f * f * c[..., 0, 0] + 2 * f * r * c[..., 0, 1] + r * r * c[..., 1, 1]
    return np.stack([np.sqrt(q(design.vd) / q(design.vm[i])), design.rh[i], design.rp[i]], -1)


def relative_strength(design, p):
    """MSE between the model and the model with one behavior set to 0, per sample: (..., 3).

    Methods, Encoding strength. As in strength.jl, setting velocity to 0 also sets the gain to the
    forward one at every time point."""
    XX = design.XX / design.T
    i = _s_index(p)
    f, r = gains(p[..., CVT])
    z = np.zeros_like(f)
    cv, ch, cP = p[..., CV], p[..., CH], p[..., CP]
    out = []
    for q in ((f * cv, z, z, r * cv, (r - f) * ch, (r - f) * cP), (z, f * ch, z, z, r * ch, z), (z, z, f * cP, z, z, r * cP)):
        q = np.stack(q, -1)
        out.append(np.einsum("...i,...ij,...j->...", q, XX[i][..., :6, :6], q, optimize=True))
    return np.stack(out, -1)


def bh(p, axis=0):
    """Benjamini-Hochberg adjusted p-values along an axis."""
    p = np.moveaxis(np.asarray(p, float), axis, 0)
    n = len(p); o = np.argsort(p, 0)
    q = np.take_along_axis(p, o, 0) * (n / np.arange(1, n + 1)).reshape((-1,) + (1,) * (p.ndim - 1))
    q = np.minimum(1, np.minimum.accumulate(q[::-1], 0)[::-1])
    out = np.empty_like(q); np.put_along_axis(out, o, q, 0)
    return np.moveaxis(out, 0, axis)


def _weights(p, ranges):
    """Tuning per unit of c_v, c_h, c_P: tunings are w * c_b, with w set by c_vT and the behavior."""
    u = p.copy(); u[..., [CV, CH, CP]] = 1.0
    return tunings(u, ranges)


def encoding_p(design, p, signal):
    """Uncorrected p-values per neuron, behavior, tuning and sign: (neurons, 3, 4, 2).

    p is the posterior probability that the tuning does not pass the threshold (Methods). The paper
    counts 10,001 samples; here the probability given (c_vT, s, l, sigmas) is exact, each tuning being
    normal then, and is averaged over the samples."""
    w = _weights(p, design.ranges())
    thr = np.maximum(THRESH_ARTIFACT / signal[:, None, None], THRESH_WEAK * deconv_ratio(design, p))[..., None]
    m, sd = w * p[..., 10:13, None], np.maximum(np.abs(w) * p[..., 13:16, None], 1e-12)
    return np.stack([ndtr((thr - m) / sd).mean(1), ndtr((thr + m) / sd).mean(1)], -1)


@njit(parallel=True, cache=True)
def _pairs_below(m1, s1, m2, s2, thr):
    """P(x2 - x1 < thr) for normal x1, x2 over all pairs of samples; neurons x samples x quantities."""
    N, S, K = m1.shape
    out = np.empty((N, K))
    for n in prange(N):
        for k in range(K):
            tot = 0.0
            for i in range(S):
                for j in range(m2.shape[1]):
                    z = (thr[n] - m2[n, j, k] + m1[n, i, k]) / np.sqrt(s1[n, i, k] ** 2 + s2[n, j, k] ** 2 + 1e-24)
                    if z > 6:
                        tot += 1.0
                    elif z > -6:
                        tot += 0.5 * math.erfc(-z * 0.7071067811865476)
            out[n, k] = tot / (S * m2.shape[1])
    return out


def change_p(d1, p1, d2, p2, signal, n_use=200):
    """The same for the change of tuning between two fits, over all pairs of `n_use` samples of each.

    Both fits are evaluated at the overlap of the two ranges of behavior (encoding-change.jl; the
    text does not say). Also returns the p-values for a rise and a fall of s."""
    a, b = d1.ranges(), d2.ranges()
    vr = np.array([max(a[0][0], b[0][0]), max(a[0][1], b[0][1]), min(a[0][2], b[0][2]), min(a[0][3], b[0][3])])
    lap = lambda x, y: (lambda lo, hi: np.array([lo, hi]) if lo <= hi else np.array([(lo + hi) / 2] * 2))(max(x[0], y[0]), min(x[1], y[1]))
    rng = (vr, lap(a[1], b[1]), lap(a[2], b[2]))
    N = len(p1); q = [p[:, np.linspace(0, p.shape[1] - 1, min(n_use, p.shape[1])).astype(int)] for p in (p1, p2)]
    w = [_weights(x, rng) for x in q]
    m = [np.ascontiguousarray((u * x[..., 10:13, None]).reshape(N, -1, 12)) for u, x in zip(w, q)]
    s = [np.ascontiguousarray((np.abs(u) * x[..., 13:16, None]).reshape(N, -1, 12)) for u, x in zip(w, q)]
    thr = THRESH_ARTIFACT / signal
    pos, neg = _pairs_below(m[0], s[0], m[1], s[1], thr), _pairs_below(m[1], s[1], m[0], s[0], thr)
    up = np.array([(np.searchsorted(np.sort(y), x) / len(y)).mean() for x, y in zip(p1[..., LOGS], p2[..., LOGS])])
    return np.stack([pos, neg], -1).reshape(N, 3, 4, 2), up, 1 - up


def corrected(pu, feeding, up=None, down=None):
    """Multiple-comparison corrections of categorize_neurons: Bonferroni within opposed pairs,
    Benjamini-Hochberg over tunings, then over neurons. Returns adjusted p-values:
    `tuning` (neurons, 3, 4, 2) and one per neuron for v, h, P and any behavior (`all`)."""
    two = np.minimum(1, 2 * pu.min(-1))            # neurons, 3, 4
    any_ = lambda cols: bh(np.column_stack(cols), 1).min(1)
    v = any_([two[:, 0, 0], two[:, 0, 1], two[:, 0, 2], two[:, 1, 2], two[:, 2, 2], two[:, 0, 3]])
    h = any_([two[:, 1, q] for q in range(4)])
    P = any_([two[:, 2, q] for q in range(4)]) if feeding else np.ones(len(pu))
    cols = [two[:, b, q] for b in range(3 if feeding else 2) for q in range(4)]
    if up is not None:
        cols.append(np.minimum(1, 2 * np.minimum(up, down)))
    out = {"tuning": bh(pu), "v": bh(v), "h": bh(h), "P": bh(P), "all": bh(any_(cols))}
    if not feeding:
        out["tuning"][:, 2] = 1.0
    return out


def half_decay(logs, dt):
    s = 10 * np.exp(logs)
    return np.log(0.5) / np.log(s / (s + 1)) * dt


@njit(parallel=True, cache=True)
def _model_medians(P, v, h, pu, n0_from):
    """Median over samples of the model trace, per neuron. P: neurons x samples x 10."""
    N, S, T = P.shape[0], P.shape[1], len(v)
    out = np.empty((N, T))
    for n in prange(N):
        buf = np.empty((S, T))
        for i in range(S):
            c = P[n, i, 0]; q = np.sqrt(c * c + 1); f = (c + 1) / q; r = (1 - c) / q
            s = 10 * np.exp(P[n, i, 5]); k = 1 / (s + 1); a = P[n, i, 4]; b = P[n, i, 6]
            for t in range(T):
                g = r if v[t] < 0 else f
                a = g * (P[n, i, 1] * v[t] + P[n, i, 2] * h[t] + P[n, i, 3] * pu[t]) * k + (a - b) * (1 - k) + b
                buf[i, t] = a
        for t in range(T):
            out[n, t] = np.median(buf[:, t])
    return out


def median_model(p, v, h, P, n_use=200):
    """Median CePNEM fit (Methods, Median model fits) over any stretch of behavior."""
    step = max(1, p.shape[1] // n_use)
    return _model_medians(np.ascontiguousarray(p[:, ::step]), v / V_STD, h / H_STD, P / P_STD, 0)


# ---------------------------------------------------------------- one recording

def zscore(F):
    return (F - F.mean(0)) / F.std(0, ddof=1)


_DESIGNS = OrderedDict()


def design(x, a, b, keep=3):
    """Design of points a to b. The last `keep` are kept for the next seed (each takes about 0.1 GB); the
    arrays are kept with them, so that their ids stay unique."""
    B = x["v"], x["h"], x["P"]
    key = tuple(map(id, B)) + (a, b)
    if key not in _DESIGNS:
        _DESIGNS[key] = Design(*(q[a:b] for q in B)), B
        while len(_DESIGNS) > keep:
            _DESIGNS.popitem(last=False)
    _DESIGNS.move_to_end(key)
    return _DESIGNS[key][0]


def fit_ranges(x, ranges, rng, Y=None, **kw):
    """CePNEM posterior of every neuron on each time range: designs and samples (neurons, samples, 16)."""
    Z = zscore(x["F"]) if Y is None else Y
    des = [design(x, a, b) for a, b in ranges]
    ps = [fit(d, Z[a:b], rng, **kw) for d, (a, b) in zip(des, ranges)]
    rh = np.array([np.stack([rhat(p[..., j]) for j in (CVT, CV, CH, CP, LOGS)], -1) for p in ps])
    return des, [p.reshape(len(p), -1, p.shape[-1]) for p in ps], rh


def analyse(x, rng, ranges=None, signal=None, Y=None, n_keep=500, **kw):
    """Fits of the two time ranges with the encoding and encoding-change tests.

    enc[j]: adjusted p-values of range j; changed: neurons whose encoding changes (Methods,
    Statistical tests to examine dynamic changes; code, encoding-change.jl): the change test passes,
    the neuron encodes in at least one range, and in both when only s changes."""
    ranges = ranges or x["ranges"]
    sig = x["F"].std(0, ddof=1) / x["F"].mean(0) if signal is None else signal
    des, ps, rh = fit_ranges(x, ranges, rng, Y=Y, n_keep=n_keep, thin=1, **kw)
    r = dict(signal=sig, dt=x["dt"], ranges=ranges, rhat=rh)
    r["feed"] = [float(np.ptp(d.ranges()[2])) for d in des]
    r["behavior"] = [d.ranges() for d in des]
    r["enc"] = [corrected(encoding_p(d, p, sig), f > 0) for d, p, f in zip(des, ps, r["feed"])]
    r["tau"] = [np.median(half_decay(p[..., LOGS], x["dt"]), 1) for p in ps]
    es = [relative_strength(d, p) for d, p in zip(des, ps)]
    r["strength"] = [np.median(e / e.sum(-1, keepdims=True), 1) for e in es]
    r["slopes"] = [np.median(tunings(p, d.ranges()) / deconv_ratio(d, p)[..., None], 1) * sig[:, None, None] for d, p in zip(des, ps)]
    if len(ps) > 1:
        cp, up, down = change_p(des[0], ps[0], des[1], ps[1], sig)
        c = r["change"] = corrected(cp, False, up, down)
        e = np.array([q["all"] for q in r["enc"]]) < .05
        r["encodes"] = e.any(0)
        r["changed"] = (c["all"] < .05) & e.any(0) & ((c["v"] < .05) | (c["h"] < .05) | e.all(0))
    q = [CVT, CV, CH, CP, LOGS]
    r["mean"] = [p[..., q].mean(1) for p in ps]
    r["cov"] = [np.stack([np.cov(z.T) for z in p[..., q]]) for p in ps]
    r["samples"] = [p[:, ::max(1, p.shape[1] // 500), :10].astype("f4") for p in ps]
    return r


def whole(r, pump_iqr=-1.0):
    """Encoding of v, h, P over the recording (Methods, Time ranges): Benjamini-Hochberg over the two
    ranges per behavior, then over the behaviors; feeding only on ranges whose pumping IQR exceeds
    `pump_iqr`. Returns significance (ranges, neurons, 3)."""
    n = len(r["signal"]); q = np.ones((len(r["enc"]), n, 3))
    for b, k in enumerate(BEH[:2]):
        q[..., b] = bh(np.array([e[k] for e in r["enc"]]))
    ok = [j for j, f in enumerate(r["feed"]) if f > pump_iqr]
    if ok:
        q[ok, :, 2] = bh(np.array([r["enc"][j]["P"] for j in ok]))
    return np.array([bh(q[j] if j in ok else q[j][:, :2], 1) < .05 if j in ok else
                     np.column_stack([bh(q[j][:, :2], 1) < .05, np.zeros(n, bool)]) for j in range(len(q))])


def n_encoding(r):
    """Neurons that encode behavior in at least one time range, corrected over ranges and behaviors: the
    denominator of the percentages of changing neurons (code, CePNEM-plots.ipynb, cell 39, and
    CePNEM-auxiliary.ipynb, cell 22, `enc_stat_dict`; Methods, Time ranges)."""
    return int(whole(r).any(2).any(0).sum())


def appended(p, segments):
    """For one parameter set p (10,) and the behaviors (v, h, P) of all fits of a class appended together:
    behavior ranges, and sigma_D / sigma_M per behavior (Methods, Forwardness; the model of one behavior
    alone, as in strength.jl)."""
    s = 10 * np.exp(p[LOGS]); f, r = gains(p[CVT]); D, M = [], []
    for v, h, P in segments:
        d = np.column_stack([np.where(v < 0, r, f) * v, h, P])
        D.append(d); M.append(ewma(d, s, d.mean(0)))
    sd, sm = np.concatenate(D).std(0), np.concatenate(M).std(0)
    v, h, P = (np.concatenate(q) for q in zip(*segments))
    a, b = np.median(v[v < 0]), np.median(v[v > 0])
    return (np.array([a, a / 100, b / 100, b]), np.percentile(h, [25, 75]), np.percentile(P, [25, 75])), sd / np.maximum(sm, 1e-12)
