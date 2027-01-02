"""Stochastic DCM of two regions without a driving input, after SPM12's spm_LAP.m and the settings that
spm_dcm_estimate.m gives it (github.com/spm/spm12 at commit 03ac9473cad402407b6472228377c0167fdc54b8).
SPM12 switches to this scheme by itself when no region receives a driving input, which is how the SI
Appendix's "Extrinsic parameters were not estimated" reads in SPM12 (claims file O10, input reading a).

Hidden states x (10): neuronal activity, signal, ln flow, ln volume, ln deoxyhaemoglobin, each for lMOG
and rMTG. One cause v, the dissonance input. Generalised coordinates of order 5 (states) and 3 (causes).
Derivatives are finite differences, as in SPM12."""
import multiprocessing as mp
import warnings

import numpy as np
from numba import njit
from numba.core.errors import NumbaPerformanceWarning
from scipy.linalg import expm

from bravo import DT, NSCAN, T, TR, dct

N, D, NX, NY = 5, 3, 10, 2
NE, NU = (NY + 1 + NX) * N, NX * N + D
warnings.filterwarnings("ignore", category=NumbaPerformanceWarning)


def dem_r(n, s):
    """Precision of generalised fluctuations with Gaussian autocorrelation (spm_DEM_R.m)."""
    r = np.zeros(2 * n - 1)
    k = np.arange(n)
    r[::2] = np.cumprod(1 - 2.0 * k) / (np.sqrt(2) * s) ** (2 * k)
    return np.linalg.inv(np.array([r[i:i + n] * (-1) ** i for i in range(n)]))


def embed(y, n, delay=0.0):
    """Generalised coordinates of a series at each scan (spm_DEM_embed.m): scans x order."""
    m = len(y)
    out = np.empty((m, n))
    fact = np.cumprod(np.r_[1, np.arange(1, n)])
    for t in range(1, m + 1):
        s = t - delay
        k = np.arange(1, n + 1) + int(np.fix(s - (n + 1) / 2))
        x = s - k.min() + 1
        e = np.linalg.inv((np.arange(1, n + 1)[:, None] - x) ** np.arange(n) / fact)
        out[t - 1] = e @ y[np.clip(k, 1, m) - 1]
    return out


@njit(cache=False)
def fun(x, v, q, a0, kind, ii, jj):
    """Motion of the states times TR (spm_fx_fmri.m) and BOLD (spm_gx_fmri.m); q: free parameters."""
    a = np.zeros((2, 2))
    a[0, 1], a[1, 0] = a0[0, 1], a0[1, 0]
    tr = np.zeros(2)
    de = ep = 0.0
    for k in range(len(q)):
        if kind[k] == 0:
            a[ii[k], jj[k]] += q[k]
        elif kind[k] == 1:
            a[ii[k], jj[k]] += v * q[k]
        elif kind[k] == 2:
            tr[ii[k]] = q[k]
        elif kind[k] == 3:
            de = q[k]
        else:
            ep = q[k]
    f, g = np.empty(10), np.empty(2)
    for r in range(2):
        z, s, fl, vo, dq = x[r], x[2 + r], np.exp(x[4 + r]), np.exp(x[6 + r]), np.exp(x[8 + r])
        tt = 2 * np.exp(tr[r])
        fv = vo ** (1 / 0.32)
        ff = (1 - 0.6 ** (1 / fl)) / 0.4
        f[r] = (-np.exp(a[r, r]) / 2 * z + a[r, 1 - r] * x[1 - r]) * 2.0
        f[2 + r] = (z - 0.64 * np.exp(de) * s - 0.32 * (fl - 1)) * 2.0
        f[4 + r] = s / fl * 2.0
        f[6 + r] = (fl - fv) / (tt * vo) * 2.0
        f[8 + r] = (ff * fl - fv * dq / vo) / (tt * dq) * 2.0
        e = np.exp(ep)
        k1, k2, k3 = 4.3 * 40.3 * 0.4 * 0.04, e * 25 * 0.4 * 0.04, 1 - e
        g[r] = 4 * (k1 - k1 * dq + k2 - k2 * dq / vo + k3 - k3 * vo)
    return f, g


@njit(cache=False)
def first(x, v, q, a0, kind, ii, jj):
    """Values and first derivatives with respect to states, cause and parameters."""
    h = np.exp(-8.0)
    f, g = fun(x, v, q, a0, kind, ii, jj)
    fx, gx = np.empty((10, 10)), np.empty((2, 10))
    for i in range(10):
        y = x.copy()
        y[i] += h
        a, b = fun(y, v, q, a0, kind, ii, jj)
        fx[:, i], gx[:, i] = (a - f) / h, (b - g) / h
    a, b = fun(x, v + h, q, a0, kind, ii, jj)
    fv = (a - f) / h
    fp, gp = np.empty((10, len(q))), np.empty((2, len(q)))
    for i in range(len(q)):
        y = q.copy()
        y[i] += h
        a, b = fun(x, v, y, a0, kind, ii, jj)
        fp[:, i], gp[:, i] = (a - f) / h, (b - g) / h
    return f, g, fx, gx, fv, fp, gp


@njit(cache=False)
def phi1(a, f):
    """Integral of exp(a t) f over t from 0 to 1 (spm_dx.m with unit time), by scaling and squaring."""
    n = len(f) + 1
    m = np.zeros((n, n))
    m[1:, 0] = f
    m[1:, 1:] = a
    nrm = 0.0
    for i in range(n):
        nrm = max(nrm, np.abs(m[i, 1:]).sum())
    s = max(0, int(np.ceil(np.log2(nrm + 1e-300))) + 1)
    m = m / 2.0 ** s
    c, e, p = 1.0, np.eye(n), np.eye(n)
    dd = np.eye(n)
    for k in range(1, 7):
        c *= (6 - k + 1) / (k * (12 - k + 1))
        p = m @ p
        e += c * p
        dd += c * p if k % 2 == 0 else -c * p
    e = np.linalg.solve(dd, e)
    for _ in range(s):
        e = e @ e
    return e[1:, 0]


@njit(cache=False)
def inv(a):
    return np.linalg.inv(a + np.eye(len(a)) * np.exp(-32.0))


@njit(cache=False)
def logdet(a):
    return np.linalg.slogdet(a)[1]


@njit(cache=False)
def lap(ys, us, a0, kind, ii, jj, pc, rh, pxo, phi_b, nmax):
    ns, n, d, nx, ny = ys.shape[0], 5, 3, 10, 2
    ne, nu, npar = 65, 53, len(pc)
    nb = npar + 2
    pu = np.zeros((nu, nu))
    for i in range(n):
        for j in range(n):
            for k in range(nx):
                pu[i * nx + k, j * nx + k] = pxo[i, j] * np.exp(6.0)
    pp = np.diag(1 / pc)
    dus = np.zeros((nu, nu))
    for k in range(nx * (n - 1)):
        dus[k, k + nx] = 1
    dus[50, 51] = dus[51, 52] = 1
    dy, dc = np.zeros((ne, ny * n)), np.zeros((ne, d))
    for i in range(n):
        dy[3 * i, 2 * i] = dy[3 * i + 1, 2 * i + 1] = 1
    for i in range(d):
        dc[3 * i + 2, i] = -1
    jac = np.zeros((66, 66))
    for k in range(8):
        jac[k, k + 2] = 1
    jac[63, 64] = jac[64, 65] = 1
    x, v = np.zeros((n, nx)), np.zeros(n)
    x1, v1 = x.copy(), v.copy()
    qp, qh, db = np.zeros(npar), np.full(2, 6.0), np.zeros(nb)
    bp, bh = qp.copy(), qh.copy()
    bb = np.zeros((nb, nb))
    have = False
    dt, conv, last = 0.0, -4, -np.inf
    sp, sc = np.zeros((ns, npar)), np.zeros((ns, npar, npar))
    fp_, fc_ = sp.copy(), sc.copy()
    sh, shc = np.zeros((ns, 2)), np.zeros((ns, 2, 2))
    it = 0
    for it in range(1, nmax + 1):
        if it > 1:
            x[:], v[:] = x1, v1
        fsum = 0.0
        gxp, fxp, fvp = np.zeros((npar, 3, nx)), np.zeros((npar, nx, nx)), np.zeros((npar, nx))
        for t in range(ns):
            f, g, fx, gx, fv, fp, gp = first(x[0], v[0], qp, a0, kind, ii, jj)
            if t == 0:                       # second derivatives are taken once per iteration (linear = 4)
                h = np.exp(-8.0)
                for i in range(npar):
                    q = qp.copy()
                    q[i] += h
                    _, _, a, b, c, _, _ = first(x[0], v[0], q, a0, kind, ii, jj)
                    fxp[i], gxp[i, :2], fvp[i] = (a - fx) / h, (b - gx) / h, (c - fv) / h
                x1[:], v1[:] = x, v
            y, u = ys[t], us[t]              # orders x regions; orders
            e = np.zeros(ne)
            e[0], e[1], e[2] = y[0, 0] - g[0], y[0, 1] - g[1], v[0] - u[0]
            for i in range(1, n):
                r = gx @ x[i]
                e[3 * i], e[3 * i + 1] = y[i, 0] - r[0], y[i, 1] - r[1]
                e[3 * i + 2] = v[i] - (u[i] if i < d else 0.0)
            e[15:25] = x[1] - f
            for i in range(1, n - 1):
                e[15 + 10 * i:25 + 10 * i] = x[i + 1] - fx @ x[i] - fv * v[i]
            du, dp = np.zeros((ne, nu)), np.zeros((ne, npar))
            for i in range(n):
                du[3 * i:3 * i + 2, 10 * i:10 * i + 10] = -gx
                du[15 + 10 * i:25 + 10 * i, 10 * i:10 * i + 10] = -fx
                if i < n - 1:
                    for k in range(nx):
                        du[15 + 10 * i + k, 10 * i + 10 + k] += 1
                if i < d:
                    du[3 * i + 2, 50 + i] = 1
                    du[15 + 10 * i:25 + 10 * i, 50 + i] = -fv
                if i == 0:
                    dp[0:2], dp[15:25] = -gp, -fp
                else:
                    for k in range(npar):
                        dp[3 * i:3 * i + 2, k] = -(gxp[k, :2] @ x[i])
                        dp[15 + 10 * i:25 + 10 * i, k] = -(fxp[k] @ x[i] + fvp[k] * v[i])
            prec = np.array([np.exp(qh[0]), np.exp(qh[1]), np.exp(16.0)])
            iS = np.zeros((ne, ne))
            dS = np.zeros((2, ne, ne))
            for i in range(n):
                for j in range(n):
                    for k in range(3):
                        iS[3 * i + k, 3 * j + k] = rh[i, j] * prec[k]
                        if k < 2:
                            dS[k, 3 * i + k, 3 * j + k] = rh[i, j] * prec[k]
                    for k in range(nx):
                        iS[15 + 10 * i + k, 15 + 10 * j + k] = rh[i, j] * np.exp(12.0)
            su, spp = iS @ du, iS @ dp
            eu = np.concatenate((x.copy().reshape(-1), v[:d].copy()))
            eh = qh - 6.0
            lu = su.T @ e + pu @ eu
            lp = spp.T @ e + pp @ qp
            deh = np.stack((dS[0] @ e, dS[1] @ e))
            q2 = np.array([deh[0] @ e, deh[1] @ e])
            lh = q2 / 2 - 2.5 + 128.0 * eh
            luu, lpp = du.T @ su + pu, dp.T @ spp + pp
            lup = su.T @ dp
            lhp = deh @ dp
            aa = np.zeros((nu + npar, nu + npar))
            aa[:nu, :nu], aa[nu:, nu:], aa[:nu, nu:], aa[nu:, :nu] = luu, lpp, lup, lup.T
            bbn = np.zeros((nb, nb))
            bbn[:npar, :npar], bbn[:npar, npar:], bbn[npar:, :npar] = lpp, lhp.T, lhp
            hh = np.diag(q2 / 2 + 128.0)
            bbn[npar:, npar:] = hh
            cup = inv(aa)
            da = np.zeros((ne, nu + npar))
            da[:, :nu], da[:, nu:] = du, dp
            dac = da @ cup
            hdb = np.zeros(nb)
            for k in range(2):
                hdb[npar + k] = np.sum((dS[k] @ da) * dac) / 2
            m = su @ cup[:nu, :nu] + spp @ cup[nu:, :nu]
            for k in range(npar):
                s = 0.0
                for i in range(n):
                    s -= np.sum(gxp[k, :2] * m[3 * i:3 * i + 2, 10 * i:10 * i + 10])
                    s -= np.sum(fxp[k] * m[15 + 10 * i:25 + 10 * i, 10 * i:10 * i + 10])
                    if i < d:
                        s -= np.sum(fvp[k] * m[15 + 10 * i:25 + 10 * i, 50 + i])
                hdb[k] = s
            sp[t], sc[t], sh[t], shc[t] = qp, cup[nu:, nu:], qh, inv(hh)
            # free energy of the states: data errors and the states of order 0 only, as spm_LAP selects them
            l = 0.0
            for i in range(n):
                for j in range(n):
                    for k in range(2):
                        l -= e[3 * i + k] * rh[i, j] * prec[k] * e[3 * j + k] / 2
            p0 = pxo[0, 0] * np.exp(6.0)
            l -= p0 * np.sum(x[0] ** 2) / 2
            l += -n * ny * np.log(2 * np.pi) / 2 + (2 * logdet(rh) + n * (qh[0] + qh[1])) / 2
            l += logdet(p0 * cup[:nx, :nx].copy()) / 2
            fsum += l
            if have:
                bb = bb * (1 - 1 / ns) + bbn / ns
            else:
                bb, have = bbn + 32.0 * np.eye(nb), True
            cb = inv(bb + np.diag(np.diag(bb)) * np.exp(dt))
            lb = cb @ np.concatenate((lp, lh))
            hb = cb @ hdb
            # one scan forward
            yv = y.copy().reshape(-1)
            jac[10:63, :10] = -(su.T @ dy)
            jac[10:63, 10:63] = dus - luu
            jac[10:63, 63:] = -(su.T @ dc)
            fr = np.empty(66)
            fr[:10] = jac[:10, :10].copy() @ yv
            fr[10:63] = dus @ eu - lu
            fr[63], fr[64], fr[65] = u[1], u[2], 0.0
            dq = phi1(jac, fr)[10:63]
            x += dq[:50].copy().reshape(n, nx)
            v[:d] += dq[50:]
            fd = -ns * db - lb - hb
            bstep = phi_b[0, 0] * db + phi_b[0, 1] * fd
            db = db + phi_b[1, 0] * db + phi_b[1, 1] * fd
            qp = qp + bstep[:npar]
            qh = qh + bstep[npar:]
            if not (np.isfinite(qp).all() and np.isfinite(x).all() and np.isfinite(qh).all()):
                return np.full(npar, np.nan), np.full((npar, npar), np.nan), np.nan, it, qh
        qs, es = np.zeros((npar, npar)), np.zeros(npar)
        hs, hm = np.zeros((2, 2)), np.zeros(2)
        for t in range(ns):
            p = inv(sc[t])
            es += p @ sp[t]
            qs += p
            p = inv(shc[t])
            hm += p @ sh[t]
            hs += p
        es, hm = inv(qs) @ es, inv(hs) @ hm - 6.0
        cp, ch = inv(qs + (1 - ns) * pp), inv(hs + (1 - ns) * 128.0 * np.eye(2))
        fe = (fsum - es @ pp @ es / 2 - 128.0 * np.sum(hm ** 2) / 2 + logdet(pp @ cp) / 2 +
              logdet(128.0 * ch) / 2)
        if fe < last and it > 4:
            qp, qh = bp.copy(), bh.copy()
            dt = max(dt + 2, 2.0)
            if dt > 6:
                conv = 1
        else:
            if fe - last < 1:
                conv += 1
            last = fe
            bp, bh = qp.copy(), qh.copy()
            dt = max(dt - 1, -8.0)
        if conv > 0:
            break
        fp_[:], fc_[:] = sp, sc
    qs, es = np.zeros((npar, npar)), np.zeros(npar)
    for t in range(ns):
        p = inv(fc_[t])
        es += p @ fp_[t]
        qs += p
    return inv(qs) @ es, inv(qs + (1 - ns) * pp), last, it, qh


def estimate(a, b, y, diss, nmax=32):
    """a, b: lists of (to, from) for the intrinsic and the modulated connections. y: scans x 2.
    diss: dissonance input in microtime. Returns posterior means, covariance and free energy."""
    y = y - y.mean(0)
    y = y * 4 / max(y.max() - y.min(), 4)
    u = dct(NSCAN, NSCAN) * np.sqrt(1 / T) @ (dct(NSCAN * T, NSCAN).T @ diss)
    par = ([("A", i, i) for i in range(2)] + [("A",) + k for k in a] + [("B",) + k for k in b] +
           [("transit", 0, 0), ("transit", 1, 0), ("decay", 0, 0), ("epsilon", 0, 0)])
    kind = np.array([("A", "B", "transit", "decay", "epsilon").index(q[0]) for q in par])
    pc = np.array([1 / 64, 1.0, 1 / 256, 1 / 256, 1 / 256])[kind]
    a0 = np.zeros((2, 2))
    for k in a:
        a0[k] = 1 / 128
    ys = np.stack([embed(y[:, r], N, 0.5) for r in range(2)], 2)
    j = np.zeros((4, 4))                     # the parameters move as b' = d, d' = -b - ns d
    j[0, 1], j[1, 0], j[1, 1], j[0, 2], j[1, 3] = 1, -1, -NSCAN, 1, 1
    m, c, f, it, h = lap(ys, embed(u, D), a0, kind, np.array([q[1] for q in par]), np.array([q[2] for q in par]),
                         pc, dem_r(N, 0.5), dem_r(N, 2.0), expm(j)[:2, 2:], nmax)
    ep = {q: float(v) + (a0[q[1], q[2]] if q[0] == "A" else 0.0) for q, v in zip(par, m)}
    return {"Ep": ep, "Cp": c, "F": float(f), "it": it, "h": h}


def simulate(a, b, diss, rng, noise=0.05, drive=0.015):
    """BOLD of two regions with smooth random neuronal fluctuations (Gaussian, 2 s), for tests of recovery.
    a, b: dicts (to, from) -> strength. Euler steps of one microtime bin, sampled at mid scan."""
    n = len(diss)
    k = np.exp(-np.arange(-64, 65) ** 2 / (2 * 16 ** 2))
    k = k / np.sqrt(np.sum(k ** 2)) * drive
    w = np.column_stack([np.convolve(rng.normal(size=n), k, "same") for _ in range(2)])
    a0 = np.zeros((2, 2))
    for key, val in a.items():
        a0[key] = val
    keys = list(b)
    q, kind = np.array([b[i] for i in keys], float), np.ones(len(keys), int)
    ii, jj = np.array([i[0] for i in keys]), np.array([i[1] for i in keys])
    x, out = np.zeros(NX), np.empty((NSCAN, 2))
    for t in range(n):
        f, g = fun(x, float(diss[t]), q, a0, kind, ii, jj)
        if t % T == T // 2 - 1:
            out[t // T] = g
        f = f / TR
        f[:2] += w[t]
        x = x + DT * f
    return out + rng.normal(size=out.shape) * noise


def _job(a):
    return a[0], estimate(*a[1:])


def estimate_all(jobs, workers=4):
    """jobs: (key, a, b, y, diss). The compiled code is made once, here, and shared by the forked workers."""
    estimate(*jobs[0][1:], nmax=1)
    with mp.get_context("fork").Pool(workers) as p:
        return dict(p.imap_unordered(_job, jobs, chunksize=2))
