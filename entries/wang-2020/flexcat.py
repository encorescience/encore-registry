"""Data access and measures for DRYAD:1c59zw3rs (Wang, Liu & Yao 2020, eLife 9:e54474).

Every parameter comes from the claims file (claims/wang-2020.yaml, shared methods S1 to S10, which
cite the paper), from the passage of the paper named beside it, or is marked here as an
ASSUMPTION (with the reason) or a STANDARD CHOICE (a detail that cannot change a result, or that
the paper leaves to its software).

Contents: loading (the zip is read in place), periods, reversal and psychometric fits, the
dynamic-DC and RL models with their cross-validated fits, simulation, ROC preferences, the linear
SVM decoder, and repeated-measures ANOVA.
"""
import io
import re
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numba as nb
import numpy as np
import scipy.io as sio
from scipy import optimize, stats

DATASET, VERSION = "1c59zw3rs", "74099"
# Dryad files need a token to download, so the registry stages the pinned version where its docs say
# (docs/archives/dryad.md; the same root and layout as STAGED in tools/archives/__init__.py).
STAGED = Path("/tmp")
ZIP = STAGED / "dryad" / DATASET / VERSION / "Shared_data.zip"
SHA256 = "302f51e6a004df5a857cc92df08765526dc01645d39cc2517932fa6825534ff2"
LOGIT70, LOGIT80 = np.log(0.7 / 0.3), np.log(0.8 / 0.2)
PERIOD = 15      # trials in the stable and the switching period (S1)
THREADS = 4


def seed_of(claim, k=0):
    """Seed of a claim's generator (docs/protocol.md): crc32 of '<paper>/<claim>', plus k."""
    return zlib.crc32(f"wang-2020/{claim}".encode()) + k


# ------------------------------------------------------------------ loading

GROUPS = {"Example mice": ("fig1", ""),
          "M2 DREADD manipulation mice/Saline": ("m2", "saline"), "M2 DREADD manipulation mice/CNO": ("m2", "cno"),
          "M2 GFP control mice/Saline": ("gfp", "saline"), "M2 GFP control mice/CNO": ("gfp", "cno"),
          "mPFC DREADD manipulation mice/Saline": ("mpfc", "saline"), "mPFC DREADD manipulation mice/CNO": ("mpfc", "cno"),
          "OFC DREADD manipulation mice/Saline": ("ofc", "saline"), "OFC DREADD manipulation mice/CNO": ("ofc", "cno"),
          "M2 recording mice": ("rec", "")}


def load_sessions():
    """Every behaviour file: group, treatment, mouse, code per trial, latency per trial, SFs."""
    out = []
    with zipfile.ZipFile(ZIP) as z:
        for n in sorted(z.namelist()):
            if not n.endswith(".mat") or "/Behavior/" not in n:
                continue
            log = sio.loadmat(io.BytesIO(z.read(n)), squeeze_me=True, struct_as_record=False)["log"]
            folder, f = "/".join(n.split("/")[2:-1]), n.split("/")[-1]
            group, treatment = GROUPS[folder]
            # mouse id: 'C57#179-d042', 'C57#259_CNO-d...', or 'N-11-2018-01-04'
            mouse = re.match(r"(N-\d+|C57#\d+)", f).group(1)
            sfs = tuple(float(re.search(r"\\([\d.]+)(?:sf)?\\C100", p).group(1)) for p in log.pic_Fname[0])
            out.append(dict(group=group, treatment=treatment, mouse=mouse, file=f, sfs=sfs,
                            code=np.asarray(log.res_vector_cw).astype(np.int64),
                            latency=np.asarray(log.rsp_vector_cw).astype(float)))
    return out


def decode(code):
    """Trial codes (README: sign = correct, tens = block, ones = stimulus) to arrays.

    Choice follows from the rule: in low-boundary blocks SF4 and above are 'right', in
    high-boundary blocks SF5 and above."""
    code = np.asarray(code).astype(np.int64)
    block, stim, ok = np.abs(code) // 10, np.abs(code) % 10, code > 0
    right_is_correct = np.where(block == 1, stim >= 4, stim >= 5)
    return block, stim, ok, right_is_correct == ok


def trial_table(codes, latencies=None):
    """Concatenate sessions into one dict of per-trial arrays, with block bookkeeping.

    pos: 0-based position in the block; left: trials remaining to the block's end (1 = last);
    closed: the block ended in a switch (it is not the last of its session); blk: block number."""
    cols = {k: [] for k in ("sess", "block", "stim", "ok", "right", "pos", "left", "closed", "blk", "first", "bidx", "lat")}
    nblk = 0
    for s, code in enumerate(codes):
        block, stim, ok, right = decode(code)
        starts = np.r_[0, np.flatnonzero(np.diff(block)) + 1]
        ends = np.r_[starts[1:], len(block)]
        for j, (a, e) in enumerate(zip(starts, ends)):
            n = e - a
            cols["pos"].append(np.arange(n)); cols["left"].append(np.arange(n, 0, -1))
            cols["closed"].append(np.full(n, e < len(block))); cols["blk"].append(np.full(n, nblk))
            cols["bidx"].append(np.full(n, j)); nblk += 1
        first = np.zeros(len(block), bool); first[0] = True
        cols["sess"].append(np.full(len(block), s)); cols["first"].append(first)
        for k, v in (("block", block), ("stim", stim), ("ok", ok), ("right", right)):
            cols[k].append(v)
        cols["lat"].append(np.full(len(block), np.nan) if latencies is None else latencies[s])
    t = {k: np.concatenate(v) for k, v in cols.items()}
    t["prev"] = np.r_[0, t["stim"][:-1]] * ~t["first"]                       # 0 where there is none
    t["prev2"] = np.r_[0, t["prev"][:-1]] * ~t["first"]
    t["stable"] = t["closed"] & (t["left"] <= PERIOD)                       # S1
    t["switching"] = (t["bidx"] > 0) & (t["pos"] < PERIOD)                  # S1
    return t


def tables(sessions, group, treatment="", min_blocks=1):
    """{mouse: trial_table} for a group; min_blocks=2 keeps the sessions Results asks for."""
    out = {}
    for m in sorted({s["mouse"] for s in sessions if s["group"] == group}):
        use = [s for s in sessions if s["group"] == group and s["mouse"] == m and s["treatment"] == treatment]
        use = [s for s in use if 1 + np.count_nonzero(np.diff(np.abs(s["code"]) // 10)) >= min_blocks]
        out[m] = trial_table([s["code"] for s in use], [s["latency"] for s in use])
    return out


# ------------------------------------------------------------------ behaviour (S1 to S4, S8)

def block_measures(t):
    """Mean length of closed blocks, of all blocks, and switches per session."""
    last = t["left"] == 1
    size, closed = t["pos"][last] + 1, t["closed"][last]
    return size[closed].mean(), size.mean(), closed.sum() / (t["sess"].max() + 1)


def reversal_curve(t, reading, nmax=60):
    """Correct rate for SF4 after a switch, averaged over blocks (S3).
    reading 'a': n = position among all trials after the switch; 'b': position among SF4 trials."""
    use = (t["bidx"] > 0) & (t["stim"] == 4)
    if reading == "a":
        n = t["pos"][use] + 1
    else:
        blk = t["blk"][use]
        start = np.r_[True, np.diff(blk) != 0]
        idx = np.arange(len(blk)); n = idx - np.maximum.accumulate(np.where(start, idx, 0)) + 1
    ok = t["ok"][use]
    keep = n <= nmax
    tot = np.bincount(n[keep], minlength=nmax + 1)[1:]
    hit = np.bincount(n[keep], weights=ok[keep], minlength=nmax + 1)[1:]
    x = np.arange(1, nmax + 1)[tot > 0]
    return x, (hit[tot > 0] / tot[tot > 0]), tot[tot > 0]


def exp_fit(x, y, w=None):
    """Least squares of f(n) = A(1 - exp(-n/tau)) + I; A and I are linear given tau, so tau is
    searched (log grid 0.1 to 1000 trials, then refined). STANDARD CHOICE of fitting method (S3)."""
    w = np.ones(len(x)) if w is None else np.sqrt(w)

    def solve(lt):
        B = np.c_[1 - np.exp(-x / np.exp(lt)), np.ones(len(x))]
        c = np.linalg.lstsq(B * w[:, None], y * w, rcond=None)[0]
        return ((B @ c - y) * w) @ ((B @ c - y) * w), c
    grid = np.linspace(np.log(0.1), np.log(1000), 120)
    sse = [solve(g)[0] for g in grid]
    i = int(np.argmin(sse))
    r = optimize.minimize_scalar(lambda g: solve(g)[0], bounds=(grid[max(i - 1, 0)], grid[min(i + 1, 119)]), method="bounded")
    A, I = solve(r.x)[1]
    return A, np.exp(r.x), I


def trials_to_reverse(t, reading, weighted=False):
    """n at which the fitted curve crosses 50% (S3); nan when it never does."""
    x, y, n = reversal_curve(t, reading)
    A, tau, I = exp_fit(x, y, n if weighted else None)
    q = 1 - (0.5 - I) / A
    return -tau * np.log(q) if q > 0 else np.nan


def crossing_range(t, reading):
    """(1, last n) within which a crossing of the fitted curve is backed by data: n counts from 1, and
    the last n is 60 for reading 'a' (blocks have at least 60 trials) and, for 'b', the number of SF4
    trials that half of the blocks after a switch reach. trials_to_reverse extrapolates outside it."""
    if reading == "a":
        return 1, 60
    use = (t["bidx"] > 0) & (t["stim"] == 4)
    return 1, min(60, int(np.median(np.unique(t["blk"][use], return_counts=True)[1])))


def without_history(t, rng):
    """The same trials with every SF4 choice drawn anew from the mouse's own mean correct rate at that
    position: by trials since the switch in the first 30 trials of a block that follows one, by trials
    left in the last 30 of a block that ended in one, and one mean rate for all other trials. The rate
    recovers after a switch as the mouse's does, and the previous trial has no influence. Used as a null
    for the right choice bias (S8); not a method of the paper."""
    rev = t["stim"] == 4
    key = np.where((t["bidx"] > 0) & (t["pos"] < 30), 1 + t["pos"], np.where(t["closed"] & (t["left"] <= 30), 100 + t["left"], 0))
    n = np.bincount(key[rev], minlength=200); k = np.bincount(key[rev], weights=t["ok"][rev], minlength=200)
    ok = np.where(rev, rng.random(len(rev)) < (k / np.maximum(n, 1))[key], t["ok"])
    return dict(t, ok=ok, right=np.where(rev, (t["block"] == 1) == ok, t["right"]))


def right_counts(t, skip=30):
    """Right choices and trials per block type and SF, without the first `skip` trials after a
    switch (S4); shape (2 block types, 7 SFs)."""
    use = (t["bidx"] == 0) | (t["pos"] >= skip)
    k, n = np.zeros((2, 7)), np.zeros((2, 7))
    np.add.at(n, (t["block"][use] - 1, t["stim"][use] - 1), 1)
    np.add.at(k, (t["block"][use] - 1, t["stim"][use] - 1), t["right"][use])
    return k, n


# boundary readings: x scale (S4 a: log SF, b: SF) and the range of the asymptotes gamma and lambda.
# The paper names psignifit and gives no range. 'free' lets both run over 0 to 0.5; 'tight' is
# 0 to 0.05, a range commonly used with that toolbox. Both are shown (ASSUMPTION where they differ).
BOUNDARY_READINGS = {"log, free": ("log", 0.5), "log, tight": ("log", 0.05),
                     "SF, free": ("sf", 0.5), "SF, tight": ("sf", 0.05)}


def boundary(k, n, sfs, scale="log", lapse=0.5):
    """alpha of gamma + (1-gamma-lambda)/(1+exp(-(x-alpha)/beta)), maximum likelihood, in
    cycles per degree. x is rescaled to -1..1 for the fit; nine starting points."""
    x = np.log(sfs) if scale == "log" else np.asarray(sfs, float)
    mid, half = (x[0] + x[-1]) / 2, (x[-1] - x[0]) / 2
    u = (x - mid) / half
    a = _psy_fit(u, k.astype(float), n.astype(float), lapse)[0] * half + mid
    return np.exp(a) if scale == "log" else a


def right_choice_bias(t, period, base="period", trials="own"):
    """Right choice bias after a lower and after a higher SF, on SF4 trials of a period (S8).
    base: 'period' (a) or 'block' (b); trials: 'own' (c, low-SF history in low-boundary blocks and
    high in high-boundary) or 'both' (d)."""
    rev = t["stim"] == 4
    out = []
    for side, blk in ((((t["prev"] >= 1) & (t["prev"] <= 3)), 1), ((t["prev"] >= 5), 2)):
        sel = rev & t[period] & side & ((t["block"] == blk) if trials == "own" else True)
        ref = rev & (t["block"] == blk) & (t[period] if base == "period" else True)
        out.append(t["right"][sel].mean() - t["right"][ref].mean())
    return out


# ------------------------------------------------------------------ compiled fits

@nb.njit(cache=True, nogil=True, fastmath=False)
def _dc(th, D, w, g, H):
    """Weighted negative log likelihood, gradient and Fisher information of the dynamic-DC model.
    th = alpha1, alpha2, beta, gamma1, gamma2. D columns: S, right, rewarded, start flag, DC0."""
    f = 0.0; dc = 0.0
    d = np.zeros(5); dz = np.zeros(5)
    g[:] = 0; H[:] = 0
    a1, a2, b, g1, g2 = th[0], th[1], th[2], th[3], th[4]
    for t in range(D.shape[0]):
        S = D[t, 0]
        if D[t, 3] > 0:
            dc = D[t, 4]; d[:] = 0
        else:
            Sp = D[t - 1, 0]; r = D[t - 1, 1]; k = D[t - 1, 2]; q = 1 - b
            d[0] *= q; d[1] *= q; d[4] *= q
            d[2] = q * d[2] - dc
            dc = q * dc
            if Sp == 0.0:
                s = 1.0 if r == 0 else -1.0            # + for left, - for right
                if k > 0:
                    dc += a1 * s; d[0] += s
                else:
                    dc -= a2 * s; d[1] -= s
            else:
                dc += g2 * Sp; d[4] += Sp
            if dc > 1e4 or dc < -1e4:
                dc = 1e4 if dc > 0 else -1e4; d[:] = 0
        if w[t] == 0:
            continue
        z = g1 * S - dc
        y = D[t, 1]
        e = np.exp(-abs(z)); f += np.log1p(e) + (max(z, 0) - y * z)
        p = 1 / (1 + e) if z > 0 else e / (1 + e)
        for i in range(5):
            dz[i] = -d[i]
        dz[3] = S
        v = p * (1 - p) + 1e-12
        for i in range(5):
            g[i] += (p - y) * dz[i]
            for j in range(i + 1):
                H[i, j] += v * dz[i] * dz[j]
    for i in range(5):
        for j in range(i):
            H[j, i] = H[i, j]
    return f


@nb.njit(cache=True, nogil=True)
def _rl(th, D, w, g, H):
    """The same for the RL model (S7). th = alpha, gamma. D column 4 is a code for the starting
    values: 0 -> Vl = Vr = 0; c != 0 -> Vl, Vr = 0.5 -+ d, with gamma*d = the log odds c of a right
    choice for SF4 (c = 1e-9 gives d = 0). S runs 0 to 1 here, (S + 1)/2."""
    f = 0.0; g[:] = 0; H[:] = 0
    a, G = th[0], th[1]
    Vl = Vr = la = lg = ra = rg = 0.0
    for t in range(D.shape[0]):
        if D[t, 3] > 0:
            c = D[t, 4]; la = lg = ra = rg = 0.0
            if c == 0:
                Vl = Vr = 0.0
            else:
                Vl = 0.5 - c / G; Vr = 0.5 + c / G
                lg = c / G ** 2; rg = -c / G ** 2
        s = (D[t, 0] + 1) / 2; y = D[t, 1]; k = D[t, 2]
        Ql = G * (1 - s) * Vl; Qr = G * s * Vr
        qla = G * (1 - s) * la; qlg = (1 - s) * Vl + G * (1 - s) * lg
        qra = G * s * ra; qrg = s * Vr + G * s * rg
        z = Qr - Ql
        if w[t] != 0:
            e = np.exp(-abs(z)); f += np.log1p(e) + (max(z, 0) - y * z)
            p = 1 / (1 + e) if z > 0 else e / (1 + e)
            za = qra - qla; zg = qrg - qlg; v = p * (1 - p) + 1e-12
            g[0] += (p - y) * za; g[1] += (p - y) * zg
            H[0, 0] += v * za * za; H[1, 1] += v * zg * zg; H[0, 1] += v * za * zg
        if y > 0:
            ra = ra + (k - Qr) - a * qra; rg = rg - a * qrg; Vr = Vr + a * (k - Qr)
            if abs(Vr) > 1e4:
                Vr = 1e4 * np.sign(Vr); ra = rg = 0.0
        else:
            la = la + (k - Ql) - a * qla; lg = lg - a * qlg; Vl = Vl + a * (k - Ql)
            if abs(Vl) > 1e4:
                Vl = 1e4 * np.sign(Vl); la = lg = 0.0
    H[1, 0] = H[0, 1]
    return f


@nb.njit(cache=True, nogil=True)
def _psy(th, D, w, g, H):
    """Psychometric function; th = alpha, log beta, gamma, lambda; D columns: x, right, trials."""
    f = 0.0; g[:] = 0; H[:] = 0
    b = np.exp(th[1]); d = np.zeros(4)
    for i in range(D.shape[0]):
        if D[i, 2] == 0:
            continue
        u = (D[i, 0] - th[0]) / b
        F = 1 / (1 + np.exp(-u)) if u > -700 else 0.0
        A = 1 - th[2] - th[3]
        p = min(max(th[2] + A * F, 1e-9), 1 - 1e-9)
        k = D[i, 1]; n = D[i, 2]
        f -= k * np.log(p) + (n - k) * np.log(1 - p)
        dF = A * F * (1 - F)
        d[0] = -dF / b; d[1] = -dF * u; d[2] = 1 - F; d[3] = -F
        for a in range(4):
            g[a] -= (k / p - (n - k) / (1 - p)) * d[a]
            for c in range(4):
                H[a, c] += n / (p * (1 - p)) * d[a] * d[c]
    return f


@nb.njit(cache=True, nogil=True)
def _eval(kind, th, D, w, g, H):
    if kind == 0:
        return _dc(th, D, w, g, H)
    if kind == 1:
        return _rl(th, D, w, g, H)
    return _psy(th, D, w, g, H)


@nb.njit(cache=True, nogil=True)
def _minimize(kind, x0, lo, hi, D, w, maxit=200):
    """Bound-constrained minimum by a sequence of quadratic programs: each step minimises the
    quadratic model built from the Fisher information, within the bounds (parameters held at a
    bound the gradient pushes against), damped until the likelihood improves. Same optimum as
    Matlab's fmincon 'sqp' (Methods); checked against scipy's SLSQP in the notebook.
    A parameter with lo == hi is fixed. Returns the point, value and 1 if converged."""
    m = len(x0); x = x0.copy(); g = np.zeros(m); H = np.zeros((m, m)); g2 = np.zeros(m); H2 = np.zeros((m, m))
    f = _eval(kind, x, D, w, g, H); lam = 1e-3
    for it in range(maxit):
        free = np.zeros(m, nb.boolean)
        for i in range(m):
            free[i] = hi[i] > lo[i] and not (x[i] <= lo[i] and g[i] > 0) and not (x[i] >= hi[i] and g[i] < 0)
        idx = np.flatnonzero(free)
        if len(idx) == 0:
            return x, f, 1
        if np.max(np.abs(g[idx])) < 1e-6 * max(1.0, f):
            return x, f, 1
        improved = False
        for _ in range(30):
            A = np.zeros((len(idx), len(idx))); r = np.zeros(len(idx))
            for i in range(len(idx)):
                r[i] = -g[idx[i]]
                for j in range(len(idx)):
                    A[i, j] = H[idx[i], idx[j]]
                A[i, i] += lam * (H[idx[i], idx[i]] + 1e-6)
            step = np.linalg.solve(A, r)
            y = x.copy()
            for i in range(len(idx)):
                y[idx[i]] = min(max(x[idx[i]] + step[i], lo[idx[i]]), hi[idx[i]])
            fy = _eval(kind, y, D, w, g2, H2)
            if fy < f:
                improved = True; break
            lam = max(lam * 8, 1e-6)
        if not improved:
            return x, f, 1                                # no downhill step left at any damping
        done = f - fy < 1e-9 * max(1.0, f)
        x, f = y, fy; g[:] = g2; H[:] = H2; lam = max(lam / 10, 1e-9)
        if done:
            return x, f, 1
    return x, f, 0


@nb.njit(cache=True, nogil=True)
def _psy_fit(u, k, n, lapse):
    D = np.empty((len(u), 3)); D[:, 0] = u; D[:, 1] = k; D[:, 2] = n
    lo = np.array([-1.5, np.log(0.01), 0.0, 0.0]); hi = np.array([1.5, np.log(5.0), lapse, lapse])
    best = np.inf; out = np.zeros(4); w = np.ones(len(u))
    for a in (-0.4, 0.0, 0.4):
        for b in (0.05, 0.2, 0.6):
            x, f, ok = _minimize(2, np.array([a, np.log(b), lapse / 5, lapse / 5]), lo, hi, D, w, 300)
            if f < best:
                best = f; out = x
    return out


# ------------------------------------------------------------------ models (S5 to S7)

PARAMS = ["alpha1", "alpha2", "beta", "gamma1", "gamma2"]
_LO, _HI = np.array([-50.0, -50, -5, 0, -50]), np.array([50.0, 50, 1, 100, 50])  # wide; gamma1 >= 0, beta <= 1 (S5)
_FIXED = {1: {}, 2: {0: 0.0}, 3: {1: 0.0}, 4: {0: 0.0, 1: 0.0}, 5: {2: 0.0}, 6: {3: 1.0}, 7: {4: 0.0}}
FREE = {m: [i for i in range(5) if i not in _FIXED[m]] for m in _FIXED}


def model_setup(model):
    """(kind, starts, lower, upper). STANDARD CHOICE of starting points: beta, the only parameter
    in which the DC model is not a convex logistic regression, starts at 0.1 and 0.7."""
    if model == "RL":
        return 1, np.array([[0.1, 3.0], [0.5, 2.0], [0.03, 8.0]]), np.array([1e-6, 1e-3]), np.array([1 - 1e-6, 100.0])
    lo, hi = _LO.copy(), _HI.copy()
    starts = np.array([[0.0, 0, 0.1, 2, 0.1], [0.0, 0, 0.7, 2, 0.1]])
    for i, v in _FIXED[model].items():
        lo[i] = hi[i] = v; starts[:, i] = v
    return 0, starts, lo, hi


def design(t, period, p_switch=0.3, init="a", model=1):
    """Trials of a period as the array the fits read, with the block of each trial.

    period 'stable' or 'switching': every block's first trial gets the DC for 70% (stable) or
    p_switch (switching) correct on SF4 (Methods, Behavioral models). 'all': DC runs through a
    session; at its first trial it is 0 (init 'a') or the value for 70% correct (init 'b').
    For the RL model init is 'a' (both values 0) or 'b' (0.5 -+ d, S7); for 'all' it is 'a', 'b0'
    (both 0.5, d = 0) or 'b' (d for 70% correct)."""
    if period == "all":
        use = np.ones(len(t["stim"]), bool); start = t["first"].copy(); odds = LOGIT70
    else:
        use = t[period]; start = (t["pos"] == 0) if period == "switching" else (t["left"] == PERIOD)
        odds = LOGIT70 if period == "stable" else np.log(p_switch / (1 - p_switch))
    # log odds of a right choice on SF4: right is correct in low-boundary blocks (block 1)
    right_odds = np.where(t["block"] == 1, odds, -odds)
    if model == "RL":
        x0 = {"a": np.zeros(len(start)), "b": right_odds, "b0": np.full(len(start), 1e-9)}[init]
    else:
        x0 = -right_odds if (period != "all" or init == "b") else np.zeros(len(start))
    D = np.c_[(t["stim"] - 4) / 3, t["right"], t["ok"], start, np.where(start, x0, 0)].astype(float)[use]
    _, blk = np.unique(t["blk"][use], return_inverse=True)
    first = np.r_[True, np.diff(blk) != 0]
    return D, blk.astype(np.int64), t["block"][use][first]


def make_folds(block_types, rng, runs=200, k=5, drop=False):
    """Fold of every block in every run: blocks of each type are dealt evenly to the folds, which
    keeps low- and high-boundary blocks balanced (S5: folds of whole blocks). drop=True is a
    variant that also leaves out, at random in each run, the excess blocks of the commoner type."""
    out = np.empty((runs, len(block_types)), np.int64)
    for r in range(runs):
        for b in (1, 2):
            i = np.flatnonzero(block_types == b)
            out[r, i] = (rng.permutation(len(i)) + rng.integers(k)) % k
            if drop:
                excess = len(i) - min(np.sum(block_types == 1), np.sum(block_types == 2))
                out[r, rng.permutation(i)[:excess]] = -1
    return out


@nb.njit(cache=True, nogil=True)
def _cv(kind, starts, lo, hi, D, blk, folds, k):
    R = folds.shape[0]; m = starts.shape[1]; T = D.shape[0]
    P = np.empty((R * k, m)); L = np.empty(R * k); bad = 0
    w = np.empty(T); v = np.empty(T); g = np.zeros(m); H = np.zeros((m, m))
    for r in range(R):
        for q in range(k):
            nt = 0
            for t in range(T):
                test = folds[r, blk[t]] == q
                used = folds[r, blk[t]] >= 0                 # -1: block left out of this run
                w[t] = 1.0 if used and not test else 0.0; v[t] = 1.0 if test else 0.0; nt += test
            best = np.inf; x = starts[0]; ok = 1
            for s in range(starts.shape[0]):
                y, f, c = _minimize(kind, starts[s], lo, hi, D, w)
                if f < best - 1e-9:
                    best = f; x = y; ok = c
            P[r * k + q] = x; bad += 1 - ok
            L[r * k + q] = -_eval(kind, x, D, v, g, H) / nt
    return P, L, bad


def fit(D, blk, folds, model, warm=True):
    """Cross-validated fit (S5, S6). Returns the median parameters over the runs and folds, the CV
    log likelihood per trial (reading a) and its exponential taken per fold (reading b).

    warm: each fold starts from the best of the standard starting points on all the data, which is
    faster; the notebook checks that starting every fold from all of them gives the same fits."""
    kind, starts, lo, hi = model_setup(model)
    if warm:
        full = [_minimize(kind, s, lo, hi, D, np.ones(len(D))) for s in starts]
        starts = min(full, key=lambda r: r[1])[0][None]
    P, L, bad = _cv(kind, starts, lo, hi, D, blk, folds, 5)
    at = (np.isclose(P, lo) | np.isclose(P, hi)) & (hi > lo)
    return dict(par=np.median(P, 0), cvll=L.mean(), cvlik=np.exp(L).mean(), bad=bad,
                bound=int(at.any(1).sum()), at_bound=at.sum(0), fits=len(P))


def fit_many(jobs, runs=200):
    """jobs: {key: (D, blk, folds, model)} -> {key: fit}, on THREADS threads."""
    keys = list(jobs)
    with ThreadPoolExecutor(THREADS) as ex:
        res = list(ex.map(lambda k: fit(jobs[k][0], jobs[k][1], jobs[k][2][:runs], jobs[k][3]), keys))
    return dict(zip(keys, res))


def fit_group(tabs, specs, rng, p_switch=0.3, runs=200, folding="blocks"):
    """Fit models to every mouse. tabs {mouse: table}; specs list of (period, model, init).
    The folds of a mouse and period are shared by its models, so that they are compared on the
    same held-out blocks. folding: 'blocks' (S5), or the variants 'balanced' (excess blocks of one
    type left out of each run) and 'trials' (single trials dealt to the folds).
    Returns {(mouse, period, model, init): fit}."""
    jobs = {}
    periods = list(dict.fromkeys(p for p, _, _ in specs))
    for m, t in tabs.items():
        for p in periods:
            _, _, types = design(t, p, p_switch)
            if folding == "trials":
                folds = make_folds(t["block"][t[p]], rng, runs)
            else:
                folds = make_folds(types, rng, runs, drop=folding == "balanced")
            for pp, model, init in specs:
                if pp == p:
                    D, blk, _ = design(t, p, p_switch, init, model)
                    jobs[m, p, model, init] = (D, np.arange(len(D)) if folding == "trials" else blk, folds, model)
    return fit_many(jobs, runs)


@nb.njit(cache=True, nogil=True)
def _dc_path(th, D):
    out = np.empty(D.shape[0]); dc = 0.0
    for t in range(D.shape[0]):
        if D[t, 3] > 0:
            dc = D[t, 4]
        else:
            Sp = D[t - 1, 0]; dc = (1 - th[2]) * dc
            if Sp == 0:
                s = 1.0 if D[t - 1, 1] == 0 else -1.0
                dc += th[0] * s if D[t - 1, 2] > 0 else -th[1] * s
            else:
                dc += th[4] * Sp
        out[t] = dc
    return out


def dc_curve(t, period, par, p_switch):
    """Mean DC at each of the 15 trials, by block type (2 x 15), on the mouse's own trials."""
    D, blk, types = design(t, period, p_switch)
    dc = _dc_path(np.asarray(par), D)
    pos = np.arange(len(blk)) - np.flatnonzero(np.r_[True, np.diff(blk) != 0])[blk]
    return np.array([[dc[(pos == i) & (types[blk] == b)].mean() for i in range(PERIOD)] for b in (1, 2)])


# ------------------------------------------------------------------ simulation (Methods, Behavioral models)

STIM_P = np.array([[0.45, 0.02, 0.02, 0.45, 0.02, 0.02, 0.02], [0.02, 0.02, 0.02, 0.45, 0.02, 0.02, 0.45]])


@nb.njit(cache=True, nogil=True)
def _simulate(th, rng, mode, dc_low, nblocks, maxlen, lead):
    """mode 0: whole session of alternating blocks; a block ends at >= 60 trials with >= 7 of the
    last 10 SF4 trials correct, DC carried over. mode 1: blocks of 15 trials. DC starts at dc_low
    (low-boundary block) or -dc_low, at the first trial of the session (mode 0) or of every block
    (mode 1). The first `lead` trials after a switch show SF4; with 0 every stimulus is drawn from
    STIM_P. Returns signed codes and block ends."""
    cum = np.empty((2, 7))
    for b in range(2):
        c = 0.0
        for i in range(7):
            c += STIM_P[b, i]; cum[b, i] = c
    code = np.empty(nblocks * maxlen, np.int64); n = 0; capped = 0
    b = 0 if rng.random() < 0.5 else 1
    dc = dc_low if b == 0 else -dc_low; ends = np.empty(nblocks, np.int64); last = np.zeros(10)
    for j in range(nblocks):
        if mode == 1:
            dc = dc_low if b == 0 else -dc_low
        nrev = 0; last[:] = 0; L = 0
        while True:
            u = rng.random(); s = 0
            while s < 6 and u >= cum[b, s]:
                s += 1
            if L < lead and (j > 0 or mode == 1):
                s = 3
            S = (s - 3) / 3
            right = rng.random() < 1 / (1 + np.exp(-(th[3] * S - dc)))
            ok = right == ((s >= 3) if b == 0 else (s >= 4))
            code[n] = (10 * (b + 1) + s + 1) * (1 if ok else -1); n += 1; L += 1
            dc *= 1 - th[2]
            if s == 3:
                sg = -1.0 if right else 1.0
                dc += th[0] * sg if ok else -th[1] * sg
                last[nrev % 10] = ok; nrev += 1
            else:
                dc += th[4] * S
            if mode == 1:
                if L == 15:
                    break
            elif L >= 60 and nrev >= 10 and last.sum() >= 7:
                break
            if L == maxlen:
                capped += 1; break
        ends[j] = n; b = 1 - b
    return code[:n], ends, capped


def simulate_session(par, rng, maxlen=2000, init="a", lead=0):
    """100 blocks as one session, first block type random; returns a trial table and the number of
    blocks stopped at maxlen because 70% was never reached. DC at the first trial of the session is
    0 (init 'a') or the value for 70% correct (init 'b'), as in design (S5). lead: number of trials
    after each switch that show SF4. The paper describes none (0); the files have 2, which the
    notebook runs as a variant."""
    code, _, capped = _simulate(np.asarray(par), rng, 0, -LOGIT70 if init == "b" else 0.0, 100, maxlen, lead)
    return trial_table([code]), capped


def simulate_period(par, rng, period, p_correct, lead=0):
    """50 low- and 50 high-boundary blocks of 15 trials, as the (D, blk, types) that design gives.
    lead: number of first trials of each block that show SF4 (see simulate_session)."""
    dc_low = -np.log(p_correct / (1 - p_correct))
    code, ends, _ = _simulate(np.asarray(par), rng, 1, dc_low, 100, PERIOD, lead)
    block, stim, ok, right = decode(code)
    blk = np.repeat(np.arange(100), PERIOD); start = np.tile(np.arange(PERIOD) == 0, 100)
    D = np.c_[(stim - 4) / 3, right, ok, start, np.where(start, np.where(block == 1, dc_low, -dc_low), 0)].astype(float)
    return D, blk, block[::PERIOD]


# ------------------------------------------------------------------ statistics

def signrank(x, y=0.0):
    """Two-sided Wilcoxon signed rank test p, exact for these sample sizes without ties."""
    d = np.asarray(x, float) - y
    d = d[np.isfinite(d)]
    return 1.0 if np.all(d == 0) else stats.wilcoxon(d).pvalue


def rm_anova2(Y):
    """Two-way repeated-measures ANOVA; Y is subject x A x B. Each effect is tested against its own
    interaction with subject. Returns {effect: (F, df1, df2, p)} and the A x B x subject mean square."""
    n, a, b = Y.shape
    m = Y.mean()
    s, A, B = Y.mean((1, 2)), Y.mean((0, 2)), Y.mean((0, 1))
    sA, sB, AB = Y.mean(2), Y.mean(1), Y.mean(0)
    ssA, ssB = n * b * ((A - m) ** 2).sum(), n * a * ((B - m) ** 2).sum()
    ssAB = n * ((AB - A[:, None] - B[None] + m) ** 2).sum()
    eA = b * ((sA - s[:, None] - A[None] + m) ** 2).sum()
    eB = a * ((sB - s[:, None] - B[None] + m) ** 2).sum()
    r = Y - sA[:, :, None] - sB[:, None, :] - AB[None] + s[:, None, None] + A[None, :, None] + B[None, None, :] - m
    eAB = (r ** 2).sum()
    out = {}
    for name, ss, df, e, dfe in (("A", ssA, a - 1, eA, (a - 1) * (n - 1)), ("B", ssB, b - 1, eB, (b - 1) * (n - 1)),
                                 ("AxB", ssAB, (a - 1) * (b - 1), eAB, (a - 1) * (b - 1) * (n - 1))):
        F = (ss / df) / (e / dfe)
        out[name] = (F, df, dfe, stats.f.sf(F, df, dfe))
    return out, (eAB / ((a - 1) * (b - 1) * (n - 1)), (a - 1) * (b - 1) * (n - 1)), (eA / ((a - 1) * (n - 1)), (a - 1) * (n - 1)), (eAB + eA)


def sidak_treatment(Y, error="residual"):
    """Sidak-corrected p of treatment (axis 1) within each level of period (axis 2) after the
    two-way RM ANOVA. error 'residual': the treatment x period x subject mean square; 'pooled':
    treatment x subject pooled with it; 'paired': each comparison's own paired t test."""
    n, _, b = Y.shape
    diff = Y[:, 1] - Y[:, 0]
    _, (ms, df), (msA, dfA), sse = rm_anova2(Y)
    if error == "pooled":
        ms, df = sse / (df + dfA), df + dfA
    ps = []
    for j in range(b):
        if error == "paired":
            p = stats.ttest_1samp(diff[:, j], 0).pvalue
        else:
            p = 2 * stats.t.sf(abs(diff[:, j].mean()) / np.sqrt(2 * ms / n), df)
        ps.append(1 - (1 - p) ** b)
    return np.array(ps), diff.mean(0)


# ------------------------------------------------------------------ neurons (S9)

def load_units():
    """Tracked units (>= 2 sessions): mouse, trial table, and spike times per trial as flat arrays."""
    units, survey = [], []
    with zipfile.ZipFile(ZIP) as z:
        for n in sorted(z.namelist()):
            if not n.endswith(".mat") or "/Recording/" not in n:
                continue
            mouse = re.search(r"Res-(C57#\d+)", n).group(1)
            m = sio.loadmat(io.BytesIO(z.read(n)), squeeze_me=True, struct_as_record=False,
                            variable_names=["BasicIn", "res_block_num_each_unit", "res_block_size_each_unit",
                                            "res_vector_cw_each_unit", "res_spk_train", "id", "wmean"])
            nsess = [np.size(b) for b in m["res_block_num_each_unit"]]
            waves = [[] for _ in nsess]                      # mean waveform of each unit in each of its sessions
            for ids, w in zip(m["id"], m["wmean"]):
                for u, x in zip(np.atleast_1d(ids), w if np.size(ids) > 1 else [w]):
                    waves[int(u) - 1].append(np.asarray(x, float))
            survey.append(dict(mouse=mouse, units=len(nsess), tracked=sum(k >= 2 for k in nsess),
                               t_pre=m["BasicIn"].t_pre, t_post=m["BasicIn"].t_post))
            for u, k in enumerate(nsess):
                if k < 2:
                    continue
                code = np.asarray(m["res_vector_cw_each_unit"][u]).astype(np.int64)
                ends = np.cumsum(np.asarray(m["res_block_size_each_unit"][u]).astype(int))
                sess_end = ends[np.cumsum(np.asarray(m["res_block_num_each_unit"][u]).astype(int)) - 1]
                codes = np.split(code, sess_end[:-1])
                tr = [np.atleast_1d(np.asarray(x, float)) for x in m["res_spk_train"][u]]
                cnt = np.array([len(x) for x in tr])
                units.append(dict(mouse=mouse, unit=u, codes=codes, t=trial_table(codes), waves=waves[u],
                                  spk=np.concatenate(tr), tri=np.repeat(np.arange(len(tr)), cnt)))
            del m
    return units, survey


CONDS = [("correct", "stable"), ("correct", "switching"), ("wrong", "stable"), ("wrong", "switching")]


def counts(u, lo, hi):
    """Spikes per trial with lo <= t < hi (ms from the Go signal)."""
    k = (u["spk"] >= lo) & (u["spk"] < hi)
    return np.bincount(u["tri"][k], minlength=len(u["t"]["stim"]))


def groups(u, kind):
    """Trial indices per condition: [(group 0, group 1)] x 4. kind 'choice': left, right; 'prev' or
    'prev2': SF one or two trials back lower, higher than SF4 (S9). SF4 trials only."""
    t = u["t"]; out = []
    for outcome, period in CONDS:
        base = (t["stim"] == 4) & t[period] & (t["ok"] == (outcome == "correct"))
        if kind == "choice":
            g = (base & ~t["right"], base & t["right"])
        else:
            g = (base & (t[kind] >= 1) & (t[kind] <= 3), base & (t[kind] >= 5))
        out.append((np.flatnonzero(g[0]), np.flatnonzero(g[1])))
    return out


def select(units, kind, min_trials=10, min_rate=0.5):
    """Units with at least 10 trials of each type in each condition and more than 0.5 spikes/s over
    0 to 700 ms after port entry in at least one condition (Methods, Analysis of neuronal responses)."""
    keep = []
    for i, u in enumerate(units):
        g = groups(u, kind)
        if min(len(x) for pair in g for x in pair) < min_trials:
            continue
        c = counts(u, -700, 0)
        if max(c[np.r_[a, b]].mean() / 0.7 for a, b in g) > min_rate:
            keep.append(i)
    return keep


def preference(c, g0, g1):
    """2(auROC - 0.5), positive when counts are higher in g1."""
    r = stats.rankdata(np.r_[c[g0], c[g1]])
    U = r[len(g0):].sum() - len(g1) * (len(g1) + 1) / 2
    return 2 * (U / (len(g0) * len(g1)) - 0.5)


# ------------------------------------------------------------------ decoding (S10)

@nb.njit(cache=True, nogil=True)
def _svm(K, y, idx, m, C, tol, al, G):
    """Linear SVM dual by SMO on the training rows idx[:m]; returns the bias. Box constraint 1 and
    gap tolerance 1e-3 are the defaults of Matlab's fitcsvm."""
    for i in range(m):
        al[i] = 0.0; G[i] = -1.0
    b = 0.0
    for it in range(20000):
        up = -np.inf; lo = np.inf; i = -1; j = -1
        for t in range(m):
            v = -y[idx[t]] * G[t]
            if (y[idx[t]] > 0 and al[t] < C) or (y[idx[t]] < 0 and al[t] > 0):
                if v > up:
                    up = v; i = t
            if (y[idx[t]] > 0 and al[t] > 0) or (y[idx[t]] < 0 and al[t] < C):
                if v < lo:
                    lo = v; j = t
        b = (up + lo) / 2
        if up - lo < tol:
            break
        # second-order choice of j
        best = 0.0
        for t in range(m):
            if (y[idx[t]] > 0 and al[t] > 0) or (y[idx[t]] < 0 and al[t] < C):
                d = up + y[idx[t]] * G[t]
                if d > 0:
                    e = max(K[idx[i], idx[i]] + K[idx[t], idx[t]] - 2 * K[idx[i], idx[t]], 1e-12)
                    if d * d / e > best:
                        best = d * d / e; j = t
        yi, yj = y[idx[i]], y[idx[j]]
        e = max(K[idx[i], idx[i]] + K[idx[j], idx[j]] - 2 * K[idx[i], idx[j]], 1e-12)
        s = (-yi * G[i] + yj * G[j]) / e
        s = min(s, C - al[i] if yi > 0 else al[i]); s = min(s, al[j] if yj > 0 else C - al[j])
        al[i] += yi * s; al[j] -= yj * s
        for t in range(m):
            G[t] += y[idx[t]] * s * (K[idx[t], idx[i]] - K[idx[t], idx[j]])
    return b


@nb.njit(cache=True, nogil=True)
def _decode(X, off, n0, n1, rng, nres, nrep):
    """X: z-scored counts of all units' trials, concatenated (bins x trials); unit u's group 0
    trials start at off[u], followed by its group 1. Draws 10 trials of each type per unit, once per
    resampled dataset and shared by the bins; 4-fold cross-validation repeated nrep times.
    Folds hold 3+2, 3+2, 2+3 and 2+3 trials of the two types (stratified, 5 per fold)."""
    B = X.shape[0]; U = len(off); acc = np.empty((nres, B))
    y = np.ones(20); y[:10] = -1.0
    f0 = np.array([0, 0, 0, 1, 1, 1, 2, 2, 3, 3]); f1 = np.array([0, 0, 1, 1, 2, 2, 2, 3, 3, 3])
    pick = np.empty((U, 20), np.int64); Z = np.empty((U, 20)); fold = np.empty(20, np.int64)
    idx = np.empty(20, np.int64); al = np.empty(20); G = np.empty(20)
    F = np.empty((nrep, 20), np.int64)
    for r in range(nres):
        for u in range(U):
            for part, n, o in ((0, n0[u], off[u]), (1, n1[u], off[u] + n0[u])):
                perm = np.arange(n)
                for i in range(10):
                    j = i + int(rng.random() * (n - i))
                    perm[i], perm[j] = perm[j], perm[i]
                    pick[u, part * 10 + i] = o + perm[i]
        for q in range(nrep):
            F[q, :10] = f0[np.argsort(rng.random(10))]; F[q, 10:] = f1[np.argsort(rng.random(10))]
        for b in range(B):
            for u in range(U):
                for i in range(20):
                    Z[u, i] = X[b, pick[u, i]]
            K = Z.T @ Z
            hit = 0
            for q in range(nrep):
                fold[:] = F[q]
                for k in range(4):
                    m = 0
                    for i in range(20):
                        if fold[i] != k:
                            idx[m] = i; m += 1
                    bias = _svm(K, y, idx, m, 1.0, 1e-3, al, G)
                    for i in range(20):
                        if fold[i] == k:
                            s = bias
                            for t in range(m):
                                s += al[t] * y[idx[t]] * K[idx[t], i]
                            hit += (s > 0) == (y[i] > 0)
            acc[r, b] = hit / (20 * nrep)
    return acc


def decode_input(units, kind, windows, zscore="a", conds=range(4)):
    """{condition: [(z-scored counts, windows x trials with group 0 first; number of group 0 trials)]},
    one entry per unit. zscore 'a': over the unit's trials used in the four conditions; 'b': over those
    of the condition decoded (S10)."""
    out = {c: [] for c in conds}
    for u in units:
        g, x = groups(u, kind), np.array([counts(u, lo, hi) for lo, hi in windows], float)
        for c in conds:
            tr = np.concatenate(g[c]); ref = tr if zscore == "b" else np.concatenate([np.concatenate(p) for p in g])
            sd = x[:, ref].std(1, ddof=1); sd[sd == 0] = 1
            out[c].append(((x[:, tr] - x[:, ref].mean(1)[:, None]) / sd[:, None], len(g[c][0])))
    return out


def decode_z(inputs, seed, nres=1500, nrep=100):
    """Accuracy per condition (S10), {condition: nres x windows}, from decode_input. Each condition and
    chunk of resamples has its own child of the seed, so the result does not depend on the threads."""
    chunk = max(1, nres // 8); jobs = []
    seqs = np.random.SeedSequence(seed).spawn(4)
    for c, us in inputs.items():
        n = np.array([x.shape[1] for x, _ in us]); n0 = np.array([a for _, a in us])
        X = np.ascontiguousarray(np.concatenate([x for x, _ in us], 1)); off = np.r_[0, np.cumsum(n)[:-1]]
        sizes = [chunk] * (nres // chunk) + ([nres % chunk] if nres % chunk else [])
        for ss, k in zip(seqs[c].spawn(len(sizes)), sizes):
            jobs.append((c, X, off, n0, n - n0, np.random.default_rng(ss), k, nrep))
    with ThreadPoolExecutor(THREADS) as ex:
        res = list(ex.map(lambda j: _decode(*j[1:]), jobs))
    return {c: np.concatenate([r for j, r in zip(jobs, res) if j[0] == c]) for c in inputs}


def decode_all(units, kind, windows, seed, zscore="a", nres=1500, nrep=100, conds=range(4)):
    """decode_z of decode_input."""
    return decode_z(decode_input(units, kind, windows, zscore, conds), seed, nres, nrep)


def shuffle_labels(inputs, rng):
    """decode_input's result with the two groups' labels shuffled among each unit's trials of a condition."""
    return {c: [(x[:, rng.permutation(x.shape[1])], a) for x, a in us] for c, us in inputs.items()}


BIN_STARTS = np.arange(-700, 151, 25)                        # 50 ms bins, 25 ms steps, 0 to 900 ms after port entry
BINS = [(s, s + 50) for s in BIN_STARTS]
CENTERS = BIN_STARTS + 25                                    # ms from the Go signal


def sidak_bins(a, b):
    """Ordinary two-way ANOVA (condition x time bin) on accuracies a, b (datasets x bins), then
    Sidak's test of a against b in each bin with the ANOVA's residual (Figure 6 legend)."""
    n, k = a.shape
    df = 2 * k * (n - 1)
    ms = (((a - a.mean(0)) ** 2).sum() + ((b - b.mean(0)) ** 2).sum()) / df
    d = a.mean(0) - b.mean(0)
    p = 2 * stats.t.sf(np.abs(d) / np.sqrt(2 * ms / n), df)
    return d, 1 - (1 - p) ** k
