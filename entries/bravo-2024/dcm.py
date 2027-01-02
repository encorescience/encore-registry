"""Dynamic causal modelling of two regions, after SPM12's code (github.com/spm/spm12 at commit
03ac9473cad402407b6472228377c0167fdc54b8; the file is named in each function). Region 0 is the left
middle occipital gyrus (lMOG) and region 1 the right middle temporal gyrus (rMTG); A[i, j] is the
connection from j to i. All priors and options are SPM12's defaults, which the paper does not state
(claims file O10): bilinear, one state per region, no centring of the inputs, slice delay TR / 2."""
import multiprocessing as mp

import numpy as np
from scipy.linalg import expm
from scipy import stats
from scipy.special import digamma

from bravo import DT, NSCAN, T, TR

# from -> to of the three models: 1 rMTG to lMOG, 2 lMOG to rMTG, 3 both
CONN = {1: [(0, 1)], 2: [(1, 0)], 3: [(0, 1), (1, 0)]}
BOTH = CONN[3]


class Model:
    """a: intrinsic connections; b: those dissonance modulates; c: regions the film drives."""

    def __init__(self, a, b, c):
        self.par = ([("A", i, i) for i in range(2)] + [("A",) + k for k in a] + [("B",) + k for k in b] +
                    [("C", i) for i in c] + [("transit", 0), ("transit", 1), ("decay",), ("epsilon",)])
        # spm_dcm_fmri_priors.m
        self.pe = np.array([1 / 128 if q[0] == "A" and q[1] != q[2] else 0.0 for q in self.par])
        self.pc = np.array([{"A": 1 / 64, "B": 1.0, "C": 1.0}.get(q[0], 1 / 256) for q in self.par])

    def matrices(self, p):
        """Batch of parameter vectors -> A, B, C, transit, decay, epsilon."""
        n = len(p)
        a, b, c, tr = np.zeros((n, 2, 2)), np.zeros((n, 2, 2)), np.zeros((n, 2)), np.zeros((n, 2))
        de, ep = np.zeros(n), np.zeros(n)
        for k, q in enumerate(self.par):
            v = p[:, k]
            if q[0] == "A":
                a[:, q[1], q[2]] = v
            elif q[0] == "B":
                b[:, q[1], q[2]] = v
            elif q[0] == "C":
                c[:, q[1]] = v
            elif q[0] == "transit":
                tr[:, q[1]] = v
            elif q[0] == "decay":
                de = v
            else:
                ep = v
        return a, b, c, tr, de, ep


def bilinear(a, b, c, tr, de):
    """Bilinear approximation of the neuronal and haemodynamic equations at rest (spm_fx_fmri.m,
    spm_bireduce.m). States: 1, then x, s, ln f, ln v, ln q for the two regions in turn."""
    n = len(a)
    m0, mu, mb = (np.zeros((n, 11, 11)) for _ in range(3))
    for r in range(2):
        x, s, f, v, q = (1 + r + 2 * k for k in range(5))
        m0[:, x, x] = -np.exp(a[:, r, r]) / 2
        m0[:, x, 2 - r] = a[:, r, 1 - r]
        mb[:, x, 2 - r] = b[:, r, 1 - r]
        mu[:, x, 0] = c[:, r] / 16
        tt = 2 * np.exp(tr[:, r])
        m0[:, s, x], m0[:, s, s], m0[:, s, f] = 1, -0.64 * np.exp(de), -0.32
        m0[:, f, s] = 1
        m0[:, v, f], m0[:, v, v] = 1 / tt, -1 / (0.32 * tt)
        m0[:, q, f] = (1 + 0.6 * np.log(0.6) / 0.4) / tt
        m0[:, q, v], m0[:, q, q] = -(1 / 0.32 - 1) / tt, -1 / tt
    return m0, mu, mb


class Inputs:
    """Piecewise constant inputs and the times at which the response is read (spm_int.m)."""

    def __init__(self, film, diss):
        u = np.column_stack([film, diss])
        n = len(u)
        d = int(round(TR / 2 / DT))
        read = np.arange(NSCAN) * T + d - 1
        change = np.r_[0, np.flatnonzero(np.any(np.diff(u, axis=0), axis=1)) + 1]
        t = np.unique(np.r_[read, change])
        t = t[t < n]
        dt = np.r_[np.diff(t), 0]
        uu = np.column_stack([u[t], dt])
        self.kinds, self.kind = np.unique(uu, axis=0, return_inverse=True)
        self.scan = np.full(len(t), -1)
        self.scan[np.searchsorted(t, read)] = np.arange(NSCAN)


def predict(model, p, inp):
    """BOLD of both regions for a batch of parameter vectors: batch x scans x 2 (spm_int.m, spm_gx_fmri.m)."""
    a, b, c, tr, de, ep = model.matrices(p)
    m0, mu, mb = bilinear(a, b, c, tr, de)
    step = [expm((m0 + k[0] * mu + k[1] * mb) * k[2] * DT) for k in inp.kinds]
    x = np.zeros((len(p), 11, 1))
    x[:, 0] = 1
    st = np.empty((len(p), NSCAN, 4))
    for kind, scan in zip(inp.kind, inp.scan):
        if scan >= 0:
            st[:, scan] = x[:, 7:11, 0]
        x = step[kind] @ x
        x[~(np.abs(x).sum(1)[:, 0] <= 1e6)] = 0     # an unstable system: spm_int.m stops and leaves zeros
    v, q = np.exp(st[..., :2]), np.exp(st[..., 2:])
    e = np.exp(ep)[:, None, None]
    k1, k2, k3 = 4.3 * 40.3 * 0.4 * 0.04, e * 25 * 0.4 * 0.04, 1 - e
    return 4 * (k1 - k1 * q + k2 - k2 * q / v + k3 - k3 * v)


def spm_dx(h, g, v):
    """Regularised ascent for a negative definite curvature h (spm_dx.m)."""
    w, u = np.linalg.eigh(h)
    t = np.exp(v - np.sum(np.log(np.abs(w))) / len(w))
    return u @ (np.where(np.abs(w) * t > 1e-12, np.expm1(w * t) / w, t) * (u.T @ g))


def estimate(model, y, x0, inp, nmax=128):
    """Variational Laplace (spm_nlsi_GN.m, with the settings of spm_dcm_estimate.m).
    Returns posterior means, their covariance and the free energy."""
    y = y - y.mean(0)
    y = y * 4 / max(y.max() - y.min(), 4)
    ns, k0 = len(y), x0.shape[1]
    yv = y.T.reshape(-1)
    du = np.kron(np.eye(2), x0)
    npar = len(model.pe)
    ipc = np.diag(np.r_[1 / model.pc, np.full(2 * k0, 1e-8)])
    p = np.r_[np.zeros(npar), np.linalg.pinv(du) @ yv]
    he, ihc = np.full(2, 6.0), np.eye(2) * 128.0
    h = he.copy()
    best, v, crit = {"F": -np.inf}, -4.0, [False] * 4
    reg = np.repeat([0, 1], ns)
    def jac(p):
        b = model.pe + p[:npar] + np.vstack([np.zeros(npar), np.eye(npar) * np.exp(-8)])
        f = predict(model, b, inp).transpose(0, 2, 1).reshape(npar + 1, -1)
        return f[0], ((f[1:] - f[0]) / np.exp(-8)).T
    for it in range(nmax):
        with np.errstate(all="ignore"):
            f, d = jac(p)
        bad = not np.isfinite(d).all() or np.abs(d).sum(1).max() > np.exp(32)
        for _ in range(4):
            if not bad or it == 0:
                break
            v = min(v - 2, -4)
            p = best["p"] + spm_dx(hpp, gp, v)
            with np.errstate(all="ignore"):
                f, d = jac(p)
            bad = not np.isfinite(d).all() or np.abs(d).sum(1).max() > np.exp(32)
        if bad:
            raise FloatingPointError("no convergence")
        e = yv - f - du @ p[npar:]
        j = -np.column_stack([d, du])
        jj = [j[reg == r].T @ j[reg == r] for r in (0, 1)]
        ee = np.array([e[reg == r] @ e[reg == r] for r in (0, 1)])
        for _ in range(8):
            w = np.exp(h) + np.exp(-32)
            cp = np.linalg.inv(w[0] * jj[0] + w[1] * jj[1] + ipc)
            dh = h - he
            gh = ns / 2 - np.exp(h) * ee / 2 - np.exp(h) * np.array([np.sum(cp * a) for a in jj]) / 2 - ihc @ dh
            hh = -np.eye(2) * ns / 2 - ihc
            ch = np.linalg.inv(-hh)
            st = np.clip(spm_dx(hh, gh, 4), -1, 1)
            h = h + st
            if gh @ st < 1e-2:
                break
        with np.errstate(invalid="ignore"):
            fe = (ns * np.log(w).sum() / 2 - w @ ee / 2 - len(yv) * np.log(2 * np.pi) / 2
                  + np.linalg.slogdet(ipc @ cp)[1] / 2 - p @ ipc @ p / 2
                  + np.linalg.slogdet(ihc @ ch)[1] / 2 - dh @ ihc @ dh / 2)
        if fe > best["F"] or (it < 2 and np.isfinite(fe)):
            wt = w[reg]
            best = {"F": fe, "p": p.copy(), "h": h.copy(), "cp": cp, "f": f}
            gp, hpp = -j.T @ (wt * e) - ipc @ p, -(j.T * wt) @ j - ipc
            v = min(v + 0.5, 4)
        else:
            p, h = best["p"].copy(), best["h"].copy()
            v = min(v - 2, -4)
        dp = spm_dx(hpp, gp, v)
        p = p + dp
        crit = [gp @ dp < 1e-1] + crit[:3]
        if all(crit):
            break
    ep = model.pe + best["p"][:npar]
    r = yv - best["f"] - du @ best["p"][npar:]
    r0 = yv - du @ (np.linalg.pinv(du) @ yv)
    return {"Ep": dict(zip(model.par, ep)), "Cp": best["cp"][:npar, :npar], "F": float(best["F"]), "it": it + 1,
            "r2": 1 - (r @ r) / (r0 @ r0)}


def bms(lme, rng, nsamp=1_000_000):
    """Random effects model selection (spm_BMS.m): expected and exceedance probabilities, and
    each subject's posterior over models."""
    lme = np.asarray(lme, float)
    al = np.ones(lme.shape[1])
    for _ in range(10000):
        u = lme + digamma(al) - digamma(al.sum())
        g = np.exp(u - u.max(1, keepdims=True))
        g /= g.sum(1, keepdims=True)
        new = 1 + g.sum(0)
        done = np.linalg.norm(new - al) < 1e-3
        al = new
        if done:
            break
    r = rng.gamma(al, size=(nsamp, len(al)))
    return al / al.sum(), np.bincount(r.argmax(1), minlength=len(al)) / nsamp, g


def exceedance(al):
    """The exceedance probabilities without sampling, from the gamma variates behind the Dirichlet."""
    x = np.linspace(0, al.max() + 15 * np.sqrt(al.max()), 200001)
    c, d = stats.gamma.cdf(x[:, None], al), stats.gamma.pdf(x[:, None], al)
    return np.array([np.trapezoid(d[:, k] * np.prod(np.delete(c, k, 1), 1), x) for k in range(len(al))])


def _job(a):
    return a[0], estimate(*a[1:])


def estimate_all(jobs, workers=4):
    """jobs: (key, model, y, x0, inputs)."""
    with mp.get_context("fork").Pool(workers) as p:
        return dict(p.imap_unordered(_job, jobs, chunksize=4))
