"""Skin conductance deconvolution and arousal estimation for PhysioNet noneeg 1.0.0.

Loading, cvxEDA, sparse deconvolution of the phasic component (FOCUSS+, GCV-FOCUSS+ and an
interior-point fit of the SCR rise and decay times), and the binary state-space model of
sympathetic arousal with its High Arousal Index (HAI), as in Wickramasuriya, Amin and Faghih
(2019), doi:10.3389/fnins.2019.00780. Section numbers below are that paper's.

Where each parameter comes from:

- Ty = 0.5 s, Tu = 0.25 s, 0.1 <= tau_r <= 1.4, 1.5 <= tau_d <= 6, the 0.01 minimum impulse
  amplitude, FOCUSS+ to initialise u and GCV-FOCUSS+ to finish it, the interior point method
  for tau, random tau initialisations with the smallest squared error kept: paper, Methods
  1.2.2 and Discussion 3.1 (as summarised in the claims file header).
- cvxEDA with the tonic smoothness weight gamma = 0.001 in place of the 0.01 default, other
  settings at their defaults (10 s knots): Discussion 3.1. The cvxEDA code is a transcription of
  Greco et al. (2016)'s published Python function (the QP form).
- cvxEDA input scale: readings "raw" (uS, assumed) and "z" (z-scored over the recording, as
  Greco et al. recommend). The paper does not say; the Figure 2 legend draws the cvxEDA tonic
  over "the raw skin conductance data" and the Introduction gives SCR thresholds in uS (0.01 to
  0.05), so raw uS is adopted.
- x1(0) = 0 and an estimated initial phasic level y0: Methods 1.2.1. y0 is profiled out by
  least squares at every step (an implementation choice that gives the least-squares y0).
- p of the lp penalty: readings 0.5 and 1, p = 0.5 assumed. Methods 1.2.2 contrasts the
  usual l1 penalty with its own ("An l1-norm penalization term is typically added ... We
  consider lp-norm penalization in this particular formulation"), and the paper's Table 3 shows
  its pipeline recovering the impulse counts within 1 to 3 at 25 dB SNR. On synthetic data
  with known truth (check_job) this implementation recovers counts and tau at p = 0.5 and
  over-detects at p = 1 and 0.8, so p = 0.5 is adopted. Against it, Methods 1.2.2 calls the
  u step "a constrained convex optimization formulation", which holds for p >= 1; p = 1 (the
  claims header's standard choice) is run as a reading. 10 random tau initialisations, at most 30 GCV-FOCUSS+ steps when warm-started, stopping of the coordinate descent
  when tau changes by less than 1e-4 s (at most 30 rounds), the FOCUSS+ lambda_max of 1e-3 and
  the IRLS stopping rule: not given by the paper; standard choices, named in the claims
  header as choices the outcomes rest on.
- Arousal model: random walk z_j, Bernoulli s_j with p_j = 1 / (1 + exp(-(alpha + z_j))),
  alpha = log(p0 / (1 - p0)), forward filter with Newton's method, fixed-interval smoother,
  M-step for sigma_eps^2 and z_0, stop when both change by at most 1e-8: Methods 1.3 and
  Smith et al. (2004). At most 20000 EM iterations (a run limit; a fit that reaches it is
  reported as not converged). Starting values sigma_eps^2 = 0.005 and z_0 = 0 are a standard choice
  (the paper gives none). HAI_j = P(z_j > z_T), z_T the median of z_j|J: Methods 1.3.3.
"""
import hashlib
import io
import os
import json
import time
import urllib.error
import urllib.request

import cvxopt as cv
import cvxopt.solvers
import numba
import numpy as np
import pandas as pd
import scipy.optimize
import scipy.sparse
import scipy.sparse.linalg
import scipy.signal
import wfdb

SLUG, VERSION = "noneeg", "1.0.0"
PN_DIR = f"{SLUG}/{VERSION}"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"
FS = 8.0
TY, TU = 0.5, 0.25
TAU_R_BOUNDS, TAU_D_BOUNDS = (0.1, 1.4), (1.5, 6.0)
MIN_AMP = 0.01
N_INIT = 1 if os.environ.get("SCR_DEV") == "1" else 10  # SCR_DEV: development runs only
SUBJECTS = list(range(1, 21))
PAPER_SUBJECTS = [1, 5, 8, 9, 12, 16]  # Table 1, participants 1 to 6


def retry(fn, tries=5):
    """Call fn, trying again after a server error (PhysioNet gives occasional 502s)."""
    for k in range(tries):
        try:
            return fn()
        except Exception as e:
            code = getattr(e, "code", None) or getattr(getattr(e, "response", None), "status_code", None)
            if k == tries - 1 or not (isinstance(code, int) and code >= 500):
                raise
            time.sleep(5 * (k + 1))


def read_bytes(path, sha256=None):
    """Read one file of the pinned version whole and check its SHA-256 when one is given."""
    def get():
        with urllib.request.urlopen(BASE + path) as r:
            return r.read()
    data = retry(get)
    digest = hashlib.sha256(data).hexdigest()
    if sha256 is not None and digest != sha256:
        raise ValueError(f"{path}: SHA-256 {digest} differs from the list's {sha256}")
    return data, digest


def checksums():
    """The version's SHA256SUMS.txt as a dict path -> sha256."""
    data, _ = read_bytes("SHA256SUMS.txt")
    out = {}
    for line in data.decode().splitlines():
        h, p = line.split(None, 1)
        out[p.strip()] = h
    return out


def subject_info(sums):
    data, _ = read_bytes("subjectinfo.csv", sums["subjectinfo.csv"])
    return pd.read_csv(io.BytesIO(data))


def load_subject(s, sums):
    """EDA record and annotations of one subject, read with wfdb from the pinned version.

    The .hea, .dat and .atr files are also read whole and checked against SHA256SUMS.txt.
    Returns a dict with the EDA (uS, 8 Hz), the accelerometer, the annotations (onset in s,
    label) and the header comments.
    """
    name = f"Subject{s}_AccTempEDA"
    digests = {}
    for ext in ("hea", "dat", "atr"):
        _, digests[f"{name}.{ext}"] = read_bytes(f"{name}.{ext}", sums[f"{name}.{ext}"])
    rec = retry(lambda: wfdb.rdrecord(name, pn_dir=PN_DIR))
    ann = retry(lambda: wfdb.rdann(name, "atr", pn_dir=PN_DIR))
    sig = {n: rec.p_signal[:, i] for i, n in enumerate(rec.sig_name)}
    return dict(subject=s, fs=rec.fs, units=dict(zip(rec.sig_name, rec.units)), n=rec.sig_len,
                eda=sig["EDA"], acc=np.c_[sig["ax"], sig["ay"], sig["az"]], temp=sig["temp"],
                ann=pd.DataFrame({"onset": ann.sample / ann.fs, "label": ann.aux_note}),
                comments=rec.comments, sha256=digests)


def periods(ann, n_samples, fs=FS):
    """Named periods from the annotation onsets (s).

    The annotations hold eight transitions: Relax, PhysicalStress, Relax, EmotionalStress (the
    40 s instruction period, project page "Mini-emotional stress"), CognitiveStress, Relax,
    EmotionalStress (1 min anticipation then the clip, project page), Relax. The backward
    counting task is the first 180 s of CognitiveStress and the Stroop test the rest (paper,
    Methods 1.1; project page).
    """
    labels = list(ann["label"])
    expect = ["Relax", "PhysicalStress", "Relax", "EmotionalStress", "CognitiveStress", "Relax",
              "EmotionalStress", "Relax"]
    if labels != expect:
        raise ValueError(f"unexpected annotation sequence {labels}")
    on = list(ann["onset"]) + [n_samples / fs]
    names = ["relax1", "physical", "relax2", "instruction", "cognitive", "relax3", "emotional",
             "relax4"]
    p = {k: (on[i], on[i + 1]) for i, k in enumerate(names)}
    c0 = p["cognitive"][0]
    p["counting"] = (c0, c0 + 180.0)
    p["stroop"] = (c0 + 180.0, p["cognitive"][1])
    return p


# ---------------------------------------------------------------- cvxEDA (Greco et al. 2016)

def cvxeda(y, delta, tau0=2.0, tau1=0.7, delta_knot=10.0, alpha=8e-4, gamma=1e-3):
    """cvxEDA, QP form, transcribed from Greco et al. (2016). gamma = 1e-3 per Discussion 3.1.

    Returns phasic r, sparse driver p, tonic t.
    """
    n = len(y)
    yv = cv.matrix(np.asarray(y, float))
    a1 = 1.0 / min(tau1, tau0)
    a0 = 1.0 / max(tau1, tau0)
    ar = np.array([(a1 * delta + 2.0) * (a0 * delta + 2.0), 2.0 * a1 * a0 * delta ** 2 - 8.0,
                   (a1 * delta - 2.0) * (a0 * delta - 2.0)]) / ((a1 - a0) * delta ** 2)
    ma = np.array([1.0, 2.0, 1.0])
    i = np.arange(2, n)
    A = cv.spmatrix(np.tile(ar, (n - 2, 1)), np.c_[i, i, i], np.c_[i, i - 1, i - 2], (n, n))
    M = cv.spmatrix(np.tile(ma, (n - 2, 1)), np.c_[i, i, i], np.c_[i, i - 1, i - 2], (n, n))
    dks = int(round(delta_knot / delta))
    spl = np.r_[np.arange(1.0, dks), np.arange(dks, 0.0, -1.0)]
    spl = np.convolve(spl, spl, "full")
    spl /= max(spl)
    ii = np.c_[np.arange(-(len(spl) // 2), (len(spl) + 1) // 2)] + np.r_[np.arange(0, n, dks)]
    nB = ii.shape[1]
    j = np.tile(np.arange(nB), (len(spl), 1))
    pp = np.tile(spl, (nB, 1)).T
    valid = (ii >= 0) & (ii < n)
    B = cv.spmatrix(pp[valid], ii[valid], j[valid])
    C = cv.matrix(np.c_[np.ones(n), np.arange(1.0, n + 1.0) / n])
    nC = C.size[1]
    old = cv.solvers.options.copy()
    cv.solvers.options.clear()
    cv.solvers.options.update({"reltol": 1e-9, "show_progress": False})
    Mt, Ct, Bt = M.T, C.T, B.T
    H = cv.sparse([[Mt * M, Ct * M, Bt * M], [Mt * C, Ct * C, Bt * C],
                   [Mt * B, Ct * B, Bt * B + gamma * cv.spmatrix(1.0, range(nB), range(nB))]])
    f = cv.matrix([(cv.matrix(alpha, (1, n)) * A).T - Mt * yv, -(Ct * yv), -(Bt * yv)])
    res = cv.solvers.qp(H, f, cv.spmatrix(-A.V, A.I, A.J, (n, len(f))), cv.matrix(0.0, (n, 1)))
    cv.solvers.options.clear()
    cv.solvers.options.update(old)
    lv = res["x"][-nB:]
    d = res["x"][n:n + nC]
    t = B * lv + C * d
    q = res["x"][:n]
    return (np.array(M * q).ravel(), np.array(A * q).ravel(), np.array(t).ravel())


def phasic_2hz(eda, reading, scale="raw"):
    """Phasic component at Ty = 0.5 s under the two resampling readings of the claims header.

    "a": cvxEDA at the recorded 8 Hz, phasic then decimated by 4 (FIR anti-alias filter,
    zero phase: a standard choice). "b": EDA decimated by 4 first, cvxEDA at 2 Hz.
    scale "z": the input is z-scored over the whole recording first (a reading; see above).
    Returns (phasic, tonic, eda) at 2 Hz.
    """
    if scale == "z":
        eda = (eda - np.mean(eda)) / np.std(eda)
    if reading == "a":
        r, _, t = cvxeda(eda, 1.0 / FS)
        dec = lambda x: scipy.signal.decimate(x, 4, ftype="fir", zero_phase=True)
        return dec(r), dec(t), dec(eda)
    e2 = scipy.signal.decimate(eda, 4, ftype="fir", zero_phase=True)
    r, _, t = cvxeda(e2, TY)
    return r, t, e2


# ---------------------------------------------------------------- deconvolution (1.2)

def kernel_matrix(tau_r, tau_d, m, ty=TY, tu=TU):
    """B_tau (m x n, dense) with n = m * ty / tu: column i is the SCR of an impulse at i*Tu,
    sampled at k*Ty for k = 1..m (Methods 1.2.1, b_k), and a_k = exp(-k Ty / tau_d)."""
    n = int(round(m * ty / tu))
    t = (np.arange(1, m + 1) * ty)[:, None] - (np.arange(n) * tu)[None, :]
    tc = np.clip(t, 0, None)
    h = np.where(t > 0, (np.exp(-tc / tau_r) - np.exp(-tc / tau_d)) / (tau_r - tau_d), 0.0)
    a = np.exp(-np.arange(1, m + 1) * ty / tau_d)
    return h, a


def design(tau_r, tau_d, m, ty=TY, tu=TU, cut=1e-9):
    """Sparse [a, B_tau] (m x (n + 1)): column 0 multiplies y0, column i + 1 the impulse at
    i*Tu. Kernel values below cut times the peak are dropped (a numerical choice, far below the
    0.01 amplitude threshold)."""
    n = int(round(m * ty / tu))
    r = int(ty / tu)
    lags = np.arange(1, int(np.ceil(tau_d * np.log(1 / cut) / tu)) + 40)
    hv = (np.exp(-lags * tu / tau_r) - np.exp(-lags * tu / tau_d)) / (tau_r - tau_d)
    keep = hv > cut * hv.max()
    lags, hv = lags[keep], hv[keep]
    cols = np.arange(n)
    I, J, V = [], [], []
    for d, v in zip(lags, hv):          # sample k (1-based) sees impulse i when k*r - i = d
        c = cols[(cols + d) % r == 0]
        k = (c + d) // r
        ok = k <= m
        I.append(k[ok] - 1); J.append(c[ok] + 1); V.append(np.full(ok.sum(), v))
    a = np.exp(-np.arange(1, m + 1) * ty / tau_d)
    ka = np.flatnonzero(a > cut)
    I.append(ka); J.append(np.zeros(len(ka), int)); V.append(a[ka])
    A = scipy.sparse.csc_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))),
                                shape=(m, n + 1))
    return A


Y0_WEIGHT = 1e3   # IRLS weight of the y0 column: large, so y0 is in effect unpenalised
PRUNE = 1e-6      # IRLS entries below this are set to zero (numerical choice, << 0.01)


def _weights(x, p):
    act = x > PRUNE
    act[0] = True
    w = np.abs(x[act]) ** (1 - p / 2)
    w[0] = Y0_WEIGHT
    return act, w


def focuss_plus(A, y, p=1.0, lam_max=1e-3, iters=60, tol=1e-6):
    """FOCUSS+ (Murray 2005): nonnegative IRLS, lambda = lam_max (1 - ||y - Ax|| / ||y||).
    x[0] is y0 and is not constrained or penalised."""
    m, n = A.shape
    x = np.ones(n)
    lam = lam_max
    eye = scipy.sparse.identity(m, format="csc")
    for _ in range(iters):
        act, w = _weights(x, p)
        Aw = A[:, act] @ scipy.sparse.diags(w)
        v = scipy.sparse.linalg.splu((Aw @ Aw.T + lam * eye).tocsc()).solve(y)
        xn = np.zeros(n)
        xn[act] = w * (Aw.T @ v)
        neg = xn < 0
        neg[0] = False
        xn[neg] = 0
        lam = lam_max * max(1 - np.linalg.norm(y - A @ xn) / np.linalg.norm(y), 1e-12)
        done = np.linalg.norm(xn - x) <= tol * max(np.linalg.norm(x), 1e-12)
        x = xn
        if done:
            break
    return x


def _gcv_lambda(s, uy, m, rest):
    """lambda minimising GCV(l) = ||(I - A A+_l) y||^2 / trace(I - A A+_l)^2 (Golub et al.
    1979), from the singular values s of A and U'y. rest is ||y||^2 outside the range of A."""
    s2 = s ** 2
    extra = m - len(s)

    def g(loglam):
        lam = np.exp(loglam)
        f = lam / (s2 + lam)
        return (np.sum((f * uy) ** 2) + rest) / (np.sum(f) + extra) ** 2

    top = np.log(max(s2.max(), 1e-300))
    grid = np.linspace(top - 35, top + 5, 81)
    k = int(np.argmin([g(v) for v in grid]))
    r = scipy.optimize.minimize_scalar(g, bounds=(grid[max(k - 1, 0)], grid[min(k + 1, 80)]),
                                       method="bounded")
    return float(np.exp(r.x))


def gcv_focuss_plus(A, y, x0, p=1.0, iters=100, tol=1e-6):
    """GCV-FOCUSS+ (Zdunek and Cichocki 2008): the FOCUSS+ step with lambda chosen by GCV at
    each step, computed from the eigendecomposition of the active Gram matrix.
    Returns x and the lambda of the last step."""
    m, n = A.shape
    x = x0.copy()
    for _ in range(iters):
        act, w = _weights(x, p)
        Aw = (A[:, act] @ scipy.sparse.diags(w)).tocsc()
        e, V = np.linalg.eigh((Aw.T @ Aw).toarray())
        keep = e > 1e-12 * e.max()
        e, V = e[keep], V[:, keep]
        s = np.sqrt(e)
        uy = (V.T @ (Aw.T @ y)) / s
        lam = _gcv_lambda(s, uy, m, max(float(y @ y - uy @ uy), 0.0))
        xn = np.zeros(n)
        xn[act] = w * (V @ (s / (e + lam) * uy))
        neg = xn < 0
        neg[0] = False
        xn[neg] = 0
        done = np.linalg.norm(xn - x) <= tol * max(np.linalg.norm(x), 1e-12)
        x = xn
        if done:
            break
    return x, lam


def recover_u(y, tau_r, tau_d, x0=None, p=1.0):
    """Sparse recovery of u for fixed tau (step 1 of the coordinate descent): FOCUSS+
    initialisation (unless a previous solution x0 is given), GCV-FOCUSS+, then impulses below
    0.01 removed (Methods 1.2.2) and y0 refitted by least squares.
    Returns u (length n), y0, fitted y and the last GCV lambda."""
    A = design(tau_r, tau_d, len(y))
    if x0 is None:
        x, lam = gcv_focuss_plus(A, y, focuss_plus(A, y, p=p), p=p)
    else:
        x, lam = gcv_focuss_plus(A, y, np.r_[1.0, x0], p=p, iters=30)
    u = x[1:]
    u[u < MIN_AMP] = 0
    a = A[:, 0].toarray().ravel()
    hu = A[:, 1:] @ u
    y0 = a @ (y - hu) / (a @ a)
    return u, y0, hu + a * y0, lam


def sse_tau(tau, y, u):
    """Squared error for tau given u, y0 at its least-squares value."""
    h, a = kernel_matrix(tau[0], tau[1], len(y))
    r = y - h @ u
    r = r - a * (a @ r) / (a @ a)
    return float(r @ r)


def fit_tau(y, u, tau0):
    """Step 2: tau = argmin over the box of the squared error, interior point (trust-constr)."""
    bounds = scipy.optimize.Bounds([TAU_R_BOUNDS[0], TAU_D_BOUNDS[0]],
                                   [TAU_R_BOUNDS[1], TAU_D_BOUNDS[1]])
    lin = scipy.optimize.LinearConstraint(np.eye(2), [TAU_R_BOUNDS[0], TAU_D_BOUNDS[0]],
                                          [TAU_R_BOUNDS[1], TAU_D_BOUNDS[1]])
    r = scipy.optimize.minimize(sse_tau, tau0, args=(y, u), method="trust-constr",
                                constraints=[lin], options={"maxiter": 200, "gtol": 1e-8,
                                                            "xtol": 1e-8, "verbose": 0})
    return np.clip(r.x, bounds.lb, bounds.ub)


def deconvolve(y, rng, p=1.0, n_init=None, max_rounds=30, tol=1e-4):
    """Coordinate descent from n_init random tau (uniform in the box); keeps the run with the
    smallest squared error (Discussion 3.1). u is initialised once by FOCUSS+ and then updated
    by GCV-FOCUSS+ started from the previous u (Methods 1.2.2: "randomly initializing tau and
    performing the initialization step for u using FOCUSS+. Thereafter, we proceed with
    coordinate descent using GCV-FOCUSS+ and the interior point method"). Returns dict with
    tau, u, y0, fit, sse, R2 (both readings) and the per-initialisation results."""
    n_init = n_init or N_INIT
    runs = []
    for _ in range(n_init):
        tau = np.array([rng.uniform(*TAU_R_BOUNDS), rng.uniform(*TAU_D_BOUNDS)])
        tau_start = tau.copy()
        u, y0, fit, lam = recover_u(y, *tau, p=p)
        for k in range(max_rounds):
            tau_new = fit_tau(y, u, tau)
            u, y0, fit, lam = recover_u(y, *tau_new, x0=np.where(u > 0, u, 0.0), p=p)
            done = np.max(np.abs(tau_new - tau)) < tol
            tau = tau_new
            if done:
                break
        sse = float(np.sum((y - fit) ** 2))
        runs.append(dict(tau_start=tau_start, tau=tau, u=u, y0=y0, fit=fit, sse=sse, lam=lam,
                         rounds=k + 1, converged=bool(done)))
    best = min(runs, key=lambda r: r["sse"])
    out = dict(best)
    out.update(r2_sse=r2_sse(y, best["fit"]), r2_corr=r2_corr(y, best["fit"]),
               n_imp=int(np.sum(best["u"] > 0)), runs=runs)
    return out


def r2_sse(y, f):
    """R2 reading (a): 1 - SSE/SST."""
    return float(1 - np.sum((y - f) ** 2) / np.sum((y - np.mean(y)) ** 2))


def r2_corr(y, f):
    """R2 reading (b): squared Pearson correlation."""
    return float(np.corrcoef(y, f)[0, 1] ** 2)


def simulate(tau_r, tau_d, u, m, snr_db, rng, y0=0.0):
    """Phasic signal of m samples from tau and u (y0 = 0), Gaussian noise at snr_db relative to
    the signal power (claims, table3-simulated-recovery)."""
    h, a = kernel_matrix(tau_r, tau_d, m)
    clean = h @ u + a * y0
    sd = np.sqrt(np.mean(clean ** 2) / 10 ** (snr_db / 10))
    return clean + rng.normal(0, sd, m), clean


# ---------------------------------------------------------------- arousal (1.3)

@numba.njit(cache=True)
def _estep(s, alpha, sig2e, z0):
    J = len(s)
    zp = np.empty(J); vp = np.empty(J); zf = np.empty(J); vf = np.empty(J)
    zprev, vprev = z0, 0.0
    for j in range(J):
        zp[j] = zprev
        vp[j] = vprev + sig2e
        z = zp[j]
        for _ in range(100):  # Newton's method for z_j|j
            pj = 1.0 / (1.0 + np.exp(-(alpha + z)))
            g = z - zp[j] - vp[j] * (s[j] - pj)
            dg = 1.0 + vp[j] * pj * (1.0 - pj)
            step = g / dg
            z -= step
            if abs(step) < 1e-12:
                break
        pj = 1.0 / (1.0 + np.exp(-(alpha + z)))
        zf[j] = z
        vf[j] = 1.0 / (1.0 / vp[j] + pj * (1.0 - pj))
        zprev, vprev = zf[j], vf[j]
    zs = np.empty(J); vs = np.empty(J); cov = np.zeros(J)
    zs[J - 1] = zf[J - 1]; vs[J - 1] = vf[J - 1]
    for j in range(J - 2, -1, -1):
        A = vf[j] / vp[j + 1]
        zs[j] = zf[j] + A * (zs[j + 1] - zp[j + 1])
        vs[j] = vf[j] + A * A * (vs[j + 1] - vp[j + 1])
        cov[j + 1] = A * vs[j + 1]  # Cov(z_j, z_j+1 | J)
    return zs, vs, cov


@numba.njit(cache=True)
def _em(s, alpha, sig2e, z0, tol, max_iter):
    it = 0
    for it in range(max_iter):
        zs, vs, cov = _estep(s, alpha, sig2e, z0)
        J = len(s)
        z0n = zs[0]
        acc = vs[0] + zs[0] * zs[0] - 2 * zs[0] * z0n + z0n * z0n
        for j in range(1, J):
            acc += (vs[j] + zs[j] ** 2) - 2 * (cov[j] + zs[j - 1] * zs[j]) + (vs[j - 1] + zs[j - 1] ** 2)
        sn = acc / J
        d = max(abs(sn - sig2e), abs(z0n - z0))
        sig2e, z0 = sn, z0n
        if d <= tol:
            break
    zs, vs, cov = _estep(s, alpha, sig2e, z0)
    return zs, vs, sig2e, z0, it + 1


def arousal(s, p0, sig2e0=0.005, z00=0.0, tol=1e-8, max_iter=20000):
    """EM for the binary arousal model; returns dict with z_j|J, sigma2_j|J, HAI, z_T, the
    fitted sigma_eps^2 and z_0, iterations and whether it converged."""
    from scipy.stats import norm
    alpha = np.log(p0 / (1 - p0))
    zs, vs, sig2e, z0, it = _em(np.asarray(s, float), alpha, sig2e0, z00, tol, max_iter)
    zt = np.median(zs)
    hai = 1 - norm.cdf((zt - zs) / np.sqrt(vs))
    return dict(z=zs, v=vs, hai=hai, zt=zt, sig2e=sig2e, z0=z0, iters=it,
                converged=it < max_iter, alpha=alpha)


def pmap(fn, jobs, workers=4):
    """Run fn over jobs in worker processes, one BLAS thread each, results in job order."""
    import concurrent.futures as cf
    import multiprocessing as mp
    with cf.ProcessPoolExecutor(workers, mp_context=mp.get_context("fork"),
                                initializer=_one_thread) as ex:
        return list(ex.map(fn, jobs))


def _one_thread():
    import threadpoolctl
    threadpoolctl.threadpool_limits(1)


# ---------------------------------------------------------------- jobs for pmap

def tau_job(job):
    """Deconvolution of one 3 min segment: job = (y, seed, p). Drops the per-run arrays."""
    y, seed, p = job
    r = deconvolve(y, np.random.default_rng(seed), p=p)
    r["runs"] = [dict(tau_start=q["tau_start"], tau=q["tau"], sse=q["sse"], rounds=q["rounds"],
                      lam=q["lam"],
                      converged=q["converged"], n_imp=int(np.sum(q["u"] > 0))) for q in r["runs"]]
    return r


def sim_job(job):
    """Table 3: simulate from (tau, u) at 25 dB and deconvolve again; job = (tau, u, m, seed, p).
    One generator per draw, used first for the noise and then for the tau initialisations."""
    tau, u, m, seed, p = job
    rng = np.random.default_rng(seed)
    ysim, clean = simulate(tau[0], tau[1], u, m, 25.0, rng)
    r = deconvolve(ysim, rng, p=p)
    return dict(tau=r["tau"], n_imp=r["n_imp"], r2_sse=r["r2_sse"], r2_corr=r["r2_corr"],
                true_n=int(np.sum(u > 0)), snr_check=float(10 * np.log10(
                    np.mean(clean ** 2) / np.mean((ysim - clean) ** 2))))


def check_job(job):
    """Check of the deconvolution on synthetic data with known truth: k impulses at random grid
    points with amplitudes uniform in 0.05 to 0.5 (a standard choice, in the range of the
    phasic data), tau given, 25 dB SNR as in Table 3; job = (tau, k, m, seed, p)."""
    tau, k, m, seed, p = job
    rng = np.random.default_rng(seed)
    n = int(round(m * TY / TU))
    u = np.zeros(n)
    u[rng.choice(n, k, replace=False)] = rng.uniform(0.05, 0.5, k)
    ysim, _ = simulate(tau[0], tau[1], u, m, 25.0, rng)
    r = deconvolve(ysim, rng, p=p)
    return dict(tau=r["tau"], n_imp=r["n_imp"], r2_sse=r["r2_sse"], true_n=k)


def long_job(job):
    """Sparse recovery over a long signal with fixed tau; job = (y, tau, p). Returns u, R2."""
    y, tau, p = job
    u, y0, fit, lam = recover_u(y, tau[0], tau[1], p=p)
    return dict(u=u, y0=y0, r2=r2_sse(y, fit), lam=lam)


# ---------------------------------------------------------------- Figure 4 measures

def bins_in(t, period):
    """Mask of bins (start times t, s) inside a period (start, end)."""
    return (t >= period[0]) & (t < period[1])


def cog_mask(t, P, reading):
    """Cognitive-task bins: "a" counting and Stroop; "b" with the 40 s instruction period."""
    m = bins_in(t, P["cognitive"])
    return m | bins_in(t, P["instruction"]) if reading == "b" else m


def episodes(x, thr):
    """Number of separate runs of x >= thr."""
    above = np.r_[False, x >= thr]
    return int(np.sum(above[1:] & ~above[:-1]))


def local_maxima(x, min_height):
    """Local maxima of x at least min_height (scipy find_peaks, no other condition)."""
    pk, _ = scipy.signal.find_peaks(x, height=min_height)
    return pk


def fig4_parts(t, hai, P, cog, keep, win):
    """Per-participant measures used by the Figure 4 criteria.

    cog: cognitive-task reading ("a" or "b"); keep: "all" or "half" (readings of "remains above
    90%"); win: length in s of the start-of-emotional-stress window (60 or 150). Relaxation is
    the period between the cognitive tasks and emotional stress.
    """
    c = cog_mask(t, P, cog)
    rel = bins_in(t, P["relax3"])
    emo = bins_in(t, P["emotional"])
    e0 = P["emotional"][0]
    first = bins_in(t, (e0, e0 + win))
    last_rel = bins_in(t, (P["relax3"][1] - 60, P["relax3"][1]))
    frac = float(np.mean(hai[c] > 0.9))
    rel_mean = float(np.mean(hai[rel]))
    base = float(np.mean(hai[last_rel]))
    rise = float(np.max(hai[first]) - base)
    r0, r1 = P["relax3"]
    mid = bins_in(t, (r0 + (r1 - r0) / 3, r0 + 2 * (r1 - r0) / 3))
    hr = hai.copy()
    pk_rel = local_maxima(np.where(rel, hr, -1.0), -0.5)
    pk_mid = [k for k in pk_rel if mid[k] and hai[k] >= rel_mean + 0.2 and hai[k] < 0.9]
    pk_emo = [k for k in local_maxima(np.where(emo, hr, -1.0), base + 0.2) if emo[k]]
    half = int(emo.sum() // 2)
    emo_idx = np.flatnonzero(emo)
    return dict(
        cog_frac_above=frac,
        cog_high=bool(frac == 1.0) if keep == "all" else bool(frac > 0.5),
        cog_episodes=episodes(hai[c], 0.9),
        cog_dip=bool(np.any(hai[c] < 0.9)),
        relax_mean=rel_mean, relax_low=bool(rel_mean < 0.5),
        relax_end_mean=base, emo_rise=rise, emo_start_max=float(np.max(hai[first])),
        emo_increase=bool(rise > 0),
        emo_first_above=bool(np.any(hai[first] > 0.9)),
        emo_first_frac_above=float(np.mean(hai[first] > 0.9)),
        mid_relax_peak=bool(len(pk_mid) > 0),
        mid_relax_peak_max=float(max([hai[k] for k in pk_mid], default=np.nan)),
        emo_max=float(np.max(hai[emo])), emo_peaks=len(pk_emo),
        cog_mean=float(np.mean(hai[c])), emo_mean=float(np.mean(hai[emo])),
        emo_last_half_mean=float(np.mean(hai[emo_idx[half:]])),
        emo_first60_mean=float(np.mean(hai[bins_in(t, (e0, e0 + 60))])),
    )


def em_job(job):
    """Arousal EM on a binary series; job = (s, p0). Returns the dict of arousal()."""
    s, p0 = job
    return arousal(s, p0)
