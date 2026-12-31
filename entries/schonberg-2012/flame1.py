"""FLAME stage 1 with automatic outlier de-weighting (Woolrich 2008) for a one-sample group test.

The paper used FSL 4.1.6's `flameo` with outlier de-weighting ("Outliers were automatically de-weighted in the
multi-subject statistics using mixture modeling as implemented in FSL", fMRI Analysis). That program needs hours
for one whole-brain contrast. This is the same computation (gsmanager.cc of FSL 4.1.6: solveforbeta,
flame_stage1_onvoxel, flame_stage1_onvoxel_inferoutliers, flame1_contrasts_with_outliers) for a design of one
column of ones, compiled with numba. The constants (grids, tolerances, iteration counts) are FSL's. The notebook
compares it with `flameo` itself on a random set of voxels.
"""
import math

import numba as nb
import numpy as np
from scipy import stats


@nb.njit(error_model="numpy")
def _energy(b, y, S):
    """Minus the log marginal posterior of the between-subject variance b."""
    if b <= 0:
        return 1e32
    ld = w0 = w1 = w2 = 0.0
    for t in range(len(y)):
        w = 1.0 / (S[t] + b)
        ld += math.log(w)
        w0 += w
        w1 += w * y[t]
        w2 += w * y[t] * y[t]
    return -(0.5 * ld - 0.5 * math.log(w0) - 0.5 * (w2 - w1 * w1 / w0))


@nb.njit(error_model="numpy")
def _solve_beta(y, S):
    """Brent's search for the between-subject variance over log variance, as solveforbeta writes it."""
    cphi, TOL, TINY = 1.0 - 1.0 / 1.6180339887499, 1e-6, 1e-10
    lo, hi, pt = math.log(1e-10), math.log(1e10), 1e-10
    x = w = v = 0.0
    e = d = 0.0
    fx = _energy(math.exp(pt + x), y, S)
    fv = fw = fx
    for _ in range(100):
        xm = 0.5 * (lo + hi)
        tol1 = TOL * abs(x) + TINY
        if abs(x - xm) <= 1e-5 and hi - lo < 4e-5:
            break
        golden = True
        if abs(e) > tol1:
            r = (fx - fv) * (x - w)
            q = (fx - fw) * (x - v)
            p = (x - v) * q - (x - w) * r
            q = 2.0 * (q - r)
            if q > 0.0 and p != 0:
                p = -p
            q = abs(q)
            if not (abs(p) >= abs(0.5 * q * e) or p <= q * (lo - x) or p >= q * (hi - x)):
                golden = False
                e = d
                d = p / q
                u = x + d
                if u - lo < 2 * tol1 or hi - u < 2 * tol1:
                    d = tol1 if xm - x > 0 else -tol1
        if golden:
            e = lo - x if x >= xm else hi - x
            d = cphi * e
        u = x + d if abs(d) >= tol1 else x + (tol1 if d > 0 else -tol1)
        fu = _energy(math.exp(pt + u), y, S)
        if fu <= fx:
            if u >= x:
                lo = x
            else:
                hi = x
            v, w, x = w, x, u
            fv = fw
            fx = fu
        else:
            if u < x:
                lo = u
            else:
                hi = u
            if fu <= fw or w == x:
                v, w = w, u
                fv, fw = fw, fu
            elif fu <= fv or v == x or v == w:
                v, fv = u, fu
    return max(1e-10, math.exp(x))


@nb.njit(error_model="numpy")
def _energy_out(b, bo, y, S, p):
    ld = w0 = w1 = w2 = 0.0
    for t in range(len(y)):
        if p[t] > 0.999:
            continue
        w = 1.0 / ((1 - p[t]) ** 2 * (S[t] + b) + p[t] ** 2 * bo)
        ld += math.log(w)
        w0 += w
        w1 += w * y[t]
        w2 += w * y[t] * y[t]
    return -(0.5 * ld - 0.5 * math.log(w0) - 0.5 * (w2 - w1 * w1 / w0))


@nb.njit(error_model="numpy")
def _voxel(y, S, outliers):
    """Returns mean, its variance, the between-subject variance, the outlier share and the weights."""
    n = len(y)
    beta = _solve_beta(y, S)
    w = 1.0 / (S + beta)
    gam = (w * y).sum() / w.sum()
    if not outliers:
        return gam, 1 / w.sum(), beta, 0.0, w
    marg = _energy(beta, y, S)
    # starting share of outliers: two-means clustering of the absolute residuals
    r = y - gam
    r = np.abs(r - r.mean())
    m1, m2 = r.mean(), 4 * r.mean()
    k = 0
    for _ in range(100):
        s1 = s2 = 0.0
        k = 0
        for t in range(n):
            if (r[t] - m2) ** 2 < (r[t] - m1) ** 2:
                s2 += r[t]
                k += 1
            else:
                s1 += r[t]
        if k == 0:
            break
        m1, m2 = s1 / (n - k) if k < n else np.nan, s2 / k
    gpo = min(k / n, 0.25)
    if gpo == 0:                       # no outlier can enter from here: the plain result stands
        return gam, 1 / w.sum(), beta, 0.0, w
    lb0, lb1, lr0, lr1 = math.log(beta * 1e-6), math.log(beta * 1e2), math.log(100.0), math.log(1e9)
    smax = 100 * S.max()
    b, bo, g, old = beta, 1e4, gam, 0.0
    p = np.full(n, gpo)
    wo = w.copy()
    vo = 1 / w.sum()
    for it in range(1, 13):
        nb_, nr = (100, 30) if it == 12 else (15 + 2 * (it - 1), 15 + it - 1)
        for t in range(n):
            d2 = (y[t] - g) ** 2
            pin = (1 - gpo) * math.exp(-0.5 * d2 / (S[t] + b)) / math.sqrt(2 * math.pi * (S[t] + b))
            pout = gpo * math.exp(-0.5 * d2 / bo) / math.sqrt(2 * math.pi * bo)
            p[t] = 0.5 if pin + pout == 0 else pout / (pin + pout)
            if p[t] < 0.1:
                p[t] = 0.0
        gpo = min(p.mean(), 0.25)
        if gpo == 0:
            break
        best_b, best_r, ib, ir = np.inf, np.inf, 0, 0
        mr = np.zeros(nr)
        for i in range(nb_):
            bi = math.exp(lb0 + i * (lb1 - lb0) / (nb_ - 1))
            ld = w0 = w1 = w2 = 0.0
            for t in range(n):
                if p[t] == 0:
                    q = 1.0 / (S[t] + bi)
                    ld += math.log(q)
                    w0 += q
                    w1 += q * y[t]
                    w2 += q * y[t] * y[t]
            mb = 0.0
            for j in range(nr):
                boj = math.exp(lr0 + j * (lr1 - lr0) / (nr - 1)) * (bi + smax)
                prod, a0, a1, a2 = 1.0, w0, w1, w2
                for t in range(n):
                    if 0 < p[t] <= 0.999:
                        q = 1.0 / ((1 - p[t]) ** 2 * (S[t] + bi) + p[t] ** 2 * boj)
                        prod *= q
                        a0 += q
                        a1 += q * y[t]
                        a2 += q * y[t] * y[t]
                E = -(0.5 * (ld + math.log(prod)) - 0.5 * math.log(a0) - 0.5 * (a2 - a1 * a1 / a0))
                mb += E
                mr[j] += E
            if mb < best_b:
                best_b, ib = mb, i
        for j in range(nr):
            if mr[j] < best_r:
                best_r, ir = mr[j], j
        b = math.exp(lb0 + ib * (lb1 - lb0) / (nb_ - 1))
        bo = math.exp(lr0 + ir * (lr1 - lr0) / (nr - 1)) * (b + smax)
        for t in range(n):
            wo[t] = 0.0 if p[t] > 0.999 else 1.0 / ((1 - p[t]) ** 2 * (S[t] + b) + p[t] ** 2 * bo)
        vo = 1 / wo.sum()
        g = (wo * y).sum() * vo
        E = _energy_out(b, bo, y, S, p)
        done = it > 6 and abs((E - old) / old) < 1e-3
        old = E
        if done:
            break
    if gpo <= 1.0 / n / 10 or marg < _energy_out(b, bo, y, S, p):   # outliers do not improve the fit
        return gam, 1 / w.sum(), beta, 0.0, w
    return g, vo, b, gpo, wo


@nb.njit(error_model="numpy")
def _all(Y, V, outliers):
    out = np.zeros((4, Y.shape[1]))
    for i in range(Y.shape[1]):
        a, b, c, d, _ = _voxel(Y[:, i].copy(), V[:, i].copy(), outliers)
        out[0, i], out[1, i], out[2, i], out[3, i] = a, b, c, d
    return out


def flame1(cope, varcope, outliers=True):
    """cope and varcope: participants x voxels. Returns the group mean, its variance, the z value (t to z with
    N - 1 degrees of freedom less the share of outliers, rounded), the between-subject variance and that share."""
    n = len(cope)
    m, v, b, gpo = _all(np.asarray(cope, "f8"), np.asarray(varcope, "f8"), outliers)
    t = m / np.sqrt(v)
    dof = np.floor((1 - gpo) * n - 1 + 0.5)
    z = np.sign(t) * stats.norm.isf(stats.t.sf(np.abs(t), dof))
    return dict(cope=m, var=v, z=z, beta=b, share=gpo)
