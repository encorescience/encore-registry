"""Behaviour, the normative model, first-level designs and group statistics for McGuire et al. (2014), ds003772.

Letters M1 to M9 and O1 to O9 are those of the header of claims/mcguire-2014.yaml. A parameter with no other source
named is from the criterion of the claim that uses it. Choices made here, none of them in the paper:
  - rows left out of the behavioural regression under O4a: those where trial t or trial t+1 is invalid, since the update
    of row t ends at the prediction of trial t+1. The claims file says only 'invalid trials left out', so two other ways of
    taking that are run as variants: 'p' drops the rows where trial t is invalid, and 'n' those where trial t+1 is;
  - RU of the first trial of a run is 0.5 under O1a (it is multiplied by 1 - CPP = 0 there);
  - the edge term is -sign(q) (q/150)^2, with q the position less 150, so that it is positive towards the centre;
  - the cluster-defining t is that of one-sided p = 0.001 (the usual randomise input), and the null is the largest mass
    of either sign, which makes the corrected p two-tailed; the two-sided threshold is run as a variant.
"""
import io, itertools, re
import numba as nb
import numpy as np
import pandas as pd
from concurrent.futures import ThreadPoolExecutor
from numpy.polynomial import legendre
from scipy import ndimage as ndi, stats
from scipy.stats import gamma

import prep

KEYS = {"outcome noise": "noise", "outcome value": "rew", "isChangeTrial": "cp", "current state": "mu",
        "current outcome": "X", "current prediction": "B"}


def load_events(files):
    names = sorted(n for n in files if n.endswith("_events.tsv"))
    def one(n):
        d = pd.read_csv(io.BytesIO(prep.fetch(files[n]["urls"][0])), sep="\t").rename(columns=KEYS)
        return d.assign(sub=re.search(r"sub-(\w+?)/", n)[1], run=int(re.search(r"run-(\d)", n)[1]))
    with ThreadPoolExecutor(8) as p:
        d = pd.concat(list(p.map(one, names)))
    return d.sort_values(["sub", "run", "onset"]).reset_index(drop=True)


# --- M1 ------------------------------------------------------------------------
def normative(X, sigma, start, H=0.1):
    """Equations 2 to 6 on one run. Returns belief before each outcome, CPP and RU. start is O1: 'a' or 'b'."""
    n = len(X); belief, cpp, ru = np.zeros(n), np.zeros(n), np.zeros(n)
    B, r = 150., .5
    for t in range(n):
        s2 = sigma ** 2 / (1 - r); d = X[t] - B
        belief[t], ru[t] = B, r
        u = H / 300
        c = 1. if (t == 0 and start == "a") else u / (u + (1 - H) * np.exp(-d * d / 2 / s2) / np.sqrt(2 * np.pi * s2))
        cpp[t] = c
        B = B + (c + r * (1 - c)) * d
        V = c * sigma ** 2 + (1 - c) * r * sigma ** 2 + c * (1 - c) * (d * (1 - r)) ** 2
        r = V / (V + sigma ** 2)
    return belief, cpp, ru


def add_model(d):
    """Adds the normative variables for both starts and three hazard rates, the update, delta and the invalid flags (M4)."""
    d = d.copy(); g = d.groupby(["sub", "run"], sort=False)
    for st in "ab":
        for H in (.1, .05, .2):
            o = [normative(x.X.to_numpy(float), float(x.noise.iloc[0]), st, H) for _, x in g]
            tag = "" if H == .1 else f"_{H}"
            for i, k in enumerate(("belief", "cpp", "ru")):
                d[f"{k}_{st}{tag}"] = np.concatenate([q[i] for q in o])
    pB, pX = g.B.shift(), g.X.shift()
    d["err"] = (d.B < np.minimum(pB, pX) - 30) | (d.B > np.maximum(pB, pX) + 30)
    d["invalid"] = d.err | d.groupby(["sub", "run"], sort=False).err.shift(fill_value=False).astype(bool)
    nxt = d.groupby(["sub", "run"], sort=False).invalid.shift(-1)
    d["next_invalid"] = nxt == True; d["skip_row"] = d.invalid | d.next_invalid
    d["update"] = g.B.shift(-1) - d.B
    d["delta"] = d.X - d.B
    d["trial"] = g.cumcount(); d["n"] = g.B.transform("size")
    return d


# --- M2, M3 --------------------------------------------------------------------
TERMS = ["intercept", "fixed", "cpp", "ru", "reward", "edge"]
BEH_READINGS = ["".join(o) for o in itertools.product("ab", repeat=4)]      # O1, O2, O3, O4


def rows(x, o4):
    """O4: 'a' and 'b' of the claims file, with 'p' and 'n' (see the top of this file) as narrower ways to take 'a'."""
    return x[x["update"].notna() & ~{"a": x.skip_row, "p": x.invalid, "n": x.next_invalid, "b": False}[o4]]


def design(x, o):
    D, C, R = x.delta.to_numpy(), x["cpp_" + o[0]].to_numpy(), x["ru_" + o[0]].to_numpy()
    q = (x.X if o[1] == "a" else x.B).to_numpy(float) - 150
    r = x.rew.to_numpy(float) if o[2] == "a" else 2. * x.rew.to_numpy() - 1
    return np.column_stack([np.ones(len(x)), D, C * D, R * (1 - C) * D, r * D, -np.sign(q) * (q / 150) ** 2])


def ols(A, y):
    b = np.linalg.lstsq(A, y, rcond=None)[0]; e = y - A @ b
    return b, e


def fit_behaviour(d, o):
    """M2 per participant under reading o. Returns coefficients with r2, and the residual aligned to d's rows."""
    res = pd.Series(np.nan, index=d.index); out = {}
    for s, x in d.groupby("sub"):
        x = rows(x, o[3]); y = x["update"].to_numpy(); b, e = ols(design(x, o), y)
        res[x.index] = e; out[s] = [*b, 1 - e @ e / ((y - y.mean()) @ (y - y.mean()))]
    return pd.DataFrame(out, index=TERMS + ["r2"]).T, res


def signed_rank(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    return stats.wilcoxon(x).pvalue if np.any(x != 0) else 1.


def iqr(x):
    return "%.3f [%.3f, %.3f]" % tuple(np.percentile(x, [50, 25, 75]))


def nested_z(A, extra, y):
    """z-transformed F of adding `extra` to A, and the last coefficient."""
    _, e0 = ols(A, y); b, e1 = ols(np.column_stack([A, extra]), y)
    df = len(y) - A.shape[1] - 1
    F = (e0 @ e0 - e1 @ e1) / (e1 @ e1 / df)
    return -stats.norm.ppf(np.clip(stats.f.sf(F, 1, df), 1e-15, 1 - 1e-15)), b[-1]


# --- M6 ------------------------------------------------------------------------
_t = np.arange(0, 40, .01)
def _box(h):
    """A 1 s event convolved with h, scaled to a peak of 1."""
    y = np.convolve(h, np.ones(100))[:len(_t)]; return y / y.max()
HRF = {"BLOCK": _box(_t ** 4 * np.exp(-_t)),                                             # O5a, AFNI BLOCK(1,1)
       "GAM": _box(_t ** 8.6 * np.exp(-_t / .547)),                                      # O5a, AFNI GAM
       "DG": _box(gamma.pdf(_t, 6) - gamma.pdf(_t, 16) / 6)}                             # O5b, double gamma


def kernel(onsets, hrf):
    """(226, trials): response to each trial at the middle of each acquisition, the time slices were aligned to."""
    lag = (np.arange(prep.NVOL) * prep.TR + prep.TR / 2)[:, None] - np.asarray(onsets)[None]
    return np.interp(lag, _t, HRF[hrf], left=0, right=0)


def zscore(v, use):
    m = use & np.isfinite(v); z = (v - v[m].mean()) / v[m].std(ddof=1)
    return np.where(np.isfinite(v), z, 0.)


class First:
    """First-level pieces of one participant: kernels, baseline and nuisance regressors, and design columns."""
    def __init__(self, x, motion):
        self.x = x.reset_index(drop=True); self.motion = motion
        x = self.x
        self.nuis = ((x.trial == 0) | (x.trial == x.n - 1) | x.invalid).to_numpy()
        T = prep.NVOL
        L = legendre.legvander(np.linspace(-1, 1, T), 4)
        self.base = np.zeros((4 * T, 44))
        for r in range(4):
            m = motion[r] - motion[r].mean(0)
            self.base[r * T:(r + 1) * T, r * 11:(r + 1) * 11] = np.column_stack([L, m / (m.std(0) + 1e-12)])
        self.K, self.Q = {}, {}
        for h in HRF:
            K = np.zeros((4 * T, len(x)))
            for r in range(4):
                i = np.flatnonzero(x.run == r + 1); K[r * T:(r + 1) * T, i] = kernel(x.onset[i], h)
            self.K[h] = K
            self.Q[h] = np.linalg.qr(np.column_stack([self.base, K[:, self.nuis]]))[0]

    def clean(self, A, h):
        return A - self.Q[h] @ (self.Q[h].T @ A)

    def reg(self, v, h, o9):
        """A modulator, z-scored over all trials (O9a) or the valid ones (O9b), on the trials the main regressor holds."""
        z = zscore(np.asarray(v, float), np.ones(len(self.x), bool) if o9 == "a" else ~self.nuis)
        return self.K[h][:, ~self.nuis] @ z[~self.nuis]

    def main(self, h):
        return self.K[h][:, ~self.nuis].sum(1)


def residual_reading(res, delta, o6):
    """O6: residual times sign of delta, residual over delta (0 where delta is 0), or the residual itself."""
    res, delta = np.asarray(res, float), np.asarray(delta, float)
    return {"a": res * np.sign(delta), "b": np.divide(res, delta, out=np.where(np.isnan(res), np.nan, 0.), where=delta != 0),
            "c": res}[o6]


MAP_READINGS = list(itertools.product("ab", HRF, "abc", "ab"))                          # O1, O5, O6, O9
RES_READINGS = list(itertools.product("ab", HRF, "abc", "ab", "ab", "ab"))              # the same, with O2 and O4
ROW_VARIANTS = list(itertools.product("a", HRF, "abc", "a", "a", "pn"))                 # variants of O4a, not readings


def first_level(x, motion, resid, Y):
    """Coefficient maps of M6 for every reading. resid: {(O1, O2, O4): residual aligned to x}; Y (904, voxels).
    Returns CPP, RU and reward maps per MAP_READINGS (with O2a and O4a) and the residual map per RES_READINGS, then
    per ROW_VARIANTS."""
    f = First(x, motion); d = f.x
    cols, index = [], {}
    def col(key, v):
        if key not in index:
            index[key] = len(cols); cols.append(v())
        return index[key]
    def need(o1, h, o6, o9, o2, o4):
        return [col(("main", h), lambda: f.clean(f.main(h), h)),
                col(("X", h, o9), lambda: f.clean(f.reg(d.X, h, o9), h)),
                col(("cpp", o1, h, o9), lambda: f.clean(f.reg(d["cpp_" + o1], h, o9), h)),
                col(("ru", o1, h, o9), lambda: f.clean(f.reg(d["ru_" + o1], h, o9), h)),
                col(("rew", h, o9), lambda: f.clean(f.reg(d.rew, h, o9), h)),
                col(("res", o1, h, o6, o9, o2, o4),
                    lambda: f.clean(f.reg(residual_reading(resid[o1, o2, o4], d.delta, o6), h, o9), h))]
    every = RES_READINGS + ROW_VARIANTS; plan = {r: need(*r) for r in every}
    A = np.array(cols).T
    XY = A.T.astype(np.float32) @ Y; G = A.T @ A
    main = np.empty((len(MAP_READINGS), 3, Y.shape[1]), np.float32); res = np.empty((len(every), Y.shape[1]), np.float32)
    for i, r in enumerate(every):
        k = plan[r]; iG = np.linalg.inv(G[np.ix_(k, k)]).astype(np.float32)
        res[i] = iG[5] @ XY[k]
        if r[4:] == ("a", "a"):
            main[MAP_READINGS.index(r[:4])] = iG[2:5] @ XY[k]
    return main, res


def roi_glm(f, y, mods, h, o9):
    """Coefficients of the modulators in `mods` (trial vectors) for time courses y (904, regions), with the main effect."""
    A = f.clean(np.column_stack([f.main(h)] + [f.reg(v, h, o9) for v in mods]), h)
    return np.linalg.lstsq(A, y, rcond=None)[0][1:]


def single_trials(f, y, h, o1, o9, method, remove=True):
    """M9: amplitudes per trial from time courses y (904, regions). `remove` takes out baseline, CPP, RU and reward first
    (baseline alone when False). LSS fits one model per trial (that trial, all others); LSA one model with every trial."""
    N = f.base
    if remove:
        N = np.column_stack([N] + [f.reg(v, h, o9) for v in (f.x["cpp_" + o1], f.x["ru_" + o1], f.x.rew)])
    Q = np.linalg.qr(N)[0]; K = f.K[h]; K = K - Q @ (Q.T @ K); y = y - Q @ (Q.T @ y)
    if method == "LSA":
        return np.linalg.lstsq(K, y, rcond=None)[0]
    tot = K.sum(1); kk = (K * K).sum(0); kt = K.T @ tot; tt = tot @ tot
    ko = kt - kk; oo = tt - 2 * kt + kk                      # with the sum of the other trials
    ky = K.T @ y; oy = tot @ y - ky
    return (oo[:, None] * ky - ko[:, None] * oy) / (kk * oo - ko ** 2)[:, None]


# --- M7 ------------------------------------------------------------------------
def neighbours(mask):
    """(voxels, 13): indices of the earlier half of the 26 neighbours inside the mask, -1 where there is none."""
    idx = -np.ones(np.array(mask.shape) + 2, np.int64); idx[1:-1, 1:-1, 1:-1][mask] = np.arange(mask.sum())
    v = np.array(np.nonzero(mask)) + 1
    off = [o for o in itertools.product((-1, 0, 1), repeat=3) if o < (0, 0, 0)]
    return np.column_stack([idx[v[0] + a, v[1] + b, v[2] + c] for a, b, c in off])


@nb.njit(parallel=True, fastmath=True)
def _max_mass(S, Z, ss, nbr, thr):
    """Largest cluster mass of either sign for each row of sign flips S; Z (subjects, voxels), ss their sums of squares."""
    P, n = S.shape; V = Z.shape[1]; out = np.zeros(P); rt = np.sqrt(n * (n - 1.)); blk = 50
    # |t| > thr exactly where |sum| exceeds a per-voxel bound
    bound = np.empty(V, np.float32)
    for v in range(V):
        bound[v] = np.sqrt(ss[v] * thr * thr * n / (n - 1. + thr * thr))
    for b in nb.prange((P + blk - 1) // blk):
        lo = b * blk; hi = min(P, lo + blk)
        M = np.dot(S[lo:hi], Z)
        par = np.full(V, -1, np.int64); mass = np.zeros(V); hit = np.empty(V, np.int64)
        for p in range(hi - lo):
            k = 0
            for v in range(V):
                if abs(M[p, v]) > bound[v]:
                    s = M[p, v]; par[v] = v; hit[k] = v; k += 1
                    mass[v] = abs(s) * np.sqrt((n - 1.) / (n * ss[v] - s * s))
                    for j in range(nbr.shape[1]):
                        u = nbr[v, j]
                        if u >= 0 and par[u] >= 0 and (M[p, u] > 0) == (s > 0):
                            a = v
                            while par[a] != a: a = par[a]
                            while par[u] != u: u = par[u]
                            if a != u:
                                if a < u: par[u] = a; mass[a] += mass[u]
                                else: par[a] = u; mass[u] += mass[a]
            m = 0.
            for i in range(k):
                v = hit[i]
                if mass[v] > m: m = mass[v]
            for i in range(k):
                par[hit[i]] = -1; mass[hit[i]] = 0.
            out[lo + p] = m
    return out


def tmap(Z):
    return Z.mean(0) / (Z.std(0, ddof=1) / np.sqrt(len(Z)) + 1e-20)


class Group:
    def __init__(self, mask, n=32):
        self.mask, self.n, self.nbr = mask, n, neighbours(mask)
        self.ijk = np.array(np.nonzero(mask)); self.xyz = (prep.GRID_AFFINE[:3, :3] @ self.ijk + prep.GRID_AFFINE[:3, 3:]).T
        self.flips = {}

    def signs(self, seed, nperm=5000):
        if (seed, nperm) not in self.flips:
            self.flips[seed, nperm] = np.random.default_rng(seed).choice(np.array([-1., 1.], np.float32), (nperm, self.n))
        return self.flips[seed, nperm]

    def label(self, keep):
        v = np.zeros(self.mask.shape, bool); v[self.mask] = keep
        lab, n = ndi.label(v, np.ones((3, 3, 3))); return lab[self.mask], n

    def corrected(self, Z, seed, thr=None, nperm=5000):
        """t map, and the map kept at corrected two-tailed p < 0.05 by cluster mass (0 elsewhere)."""
        Z = np.ascontiguousarray(Z, np.float32)
        thr = stats.t.isf(.001, self.n - 1) if thr is None else thr
        t = tmap(Z)
        null = _max_mass(self.signs(seed, nperm), Z, (Z.astype(float) ** 2).sum(0) + 1e-20, self.nbr, thr)
        kept = np.zeros_like(t); ps = []
        for sg in (1, -1):
            lab, n = self.label(sg * t > thr)
            if n:
                m = np.bincount(lab, np.abs(t), n + 1)[1:]
                p = (1 + (null[:, None] >= m[None]).sum(0)) / (nperm + 1)
                k = np.r_[False, p < .05][lab]; kept[k] = t[k]; ps += list(p[p < .2])
        return t, kept, sorted(ps)

    def conjunction(self, maps, sign, extent=10):
        """Voxels that survive with the given sign in every map, in clusters of `extent` or more; minimum |t| there."""
        m = np.min([sign * k for k in maps], 0); keep = m > 0
        lab, n = self.label(keep)
        size = np.bincount(lab, minlength=n + 1); size[0] = 0
        keep = size[lab] >= extent
        return np.where(keep, sign * m, 0.)

    def near(self, kept, peak, sign, radius=15., side=None):
        """Surviving voxels of the right sign within `radius` mm of a printed peak: number, distance of the nearest, top t."""
        d = np.linalg.norm(self.xyz - np.array(peak, float), axis=1); k = sign * kept > 0
        if side:
            k &= (self.xyz[:, 0] > 0) if side == "R" else (self.xyz[:, 0] < 0)
        i = k & (d <= radius)
        return int(i.sum()), float(d[k].min()) if k.any() else np.inf, float(sign * (sign * kept[i]).max()) if i.any() else np.nan

    def clusters(self, kept, minimum=1):
        """Table of clusters: size, peak t, peak position, and the label map."""
        out = []
        full = np.zeros(len(kept), int); c = 0
        for sg in (1, -1):
            lab, n = self.label(sg * kept > 0)
            for i in range(1, n + 1):
                w = np.flatnonzero(lab == i)
                if len(w) >= minimum:
                    c += 1; full[w] = c; k = w[np.abs(kept[w]).argmax()]
                    out.append((c, len(w), round(float(kept[k]), 2), *self.xyz[k].astype(int)))
        return pd.DataFrame(out, columns=["label", "voxels", "peak_t", "x", "y", "z"]), full
