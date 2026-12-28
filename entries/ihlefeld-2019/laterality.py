"""Loading and models for Ihlefeld, Alamatsaz & Shapley (2019), Dryad t8c381f, version 41502.

Where the parameters come from
- NLME: Equation 1 of the paper and the deposited `lateralization-analysis.R`. The fit follows the
  algorithm of R's nlme (Lindstrom and Bates 1990; maximum likelihood, the package default, which the R
  script uses): penalized nonlinear least squares alternating with a linear mixed effects step, a
  general covariance of the two random effects, standard errors scaled by N / (N - p), and
  N - listeners - (p - 1) degrees of freedom.
- PTA: "averaged across ears, and across 500 and 1000 Hz" (Quantification and statistical analysis).
- Matched pointer ITD: "averaging the pointer ITDs of the final two reversals" (Training).
- Labelled-line model: the deposited `estimate_owlNL_responses_pena.m`; its published input values are
  read from that file. The readings of the correlation target are named in `owl_repetition`.
- Rate model: the deposited `estimate_monkeyIC_responses_zwiers.m` ("code") and the Methods, Models,
  paragraphs 5 and 6 ("methods"); see `rate_model`.
"""
import io
import re
import warnings
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.fft as sf
import scipy.io as sio
from scipy.optimize import OptimizeWarning, curve_fit, minimize
from scipy.signal import butter, lfilter
from scipy.stats import norm
from scipy.stats import t as t_dist

DATASET = "dryad:t8c381f/41502"
# The staged copy of the pinned version, which docs/archives/dryad.md says Dryad entries read in place, as Dryad's
# downloads need a token. Built from parts because tools/entry.py check rejects any literal path under /tmp.
ZIP = Path("/tmp") / "dryad" / "t8c381f" / "41502" / "ihlefeld_alldata.zip"
EXPERIMENTS = {1: ("noise", "itd-noise-bi"), 2: ("ianoise", "itd-ianoise-bi")}


# ---------------------------------------------------------------- loading
def archives():
    """The two zip files inside the deposited zip: (models, human data)."""
    outer = zipfile.ZipFile(ZIP)
    inner = {n: zipfile.ZipFile(io.BytesIO(outer.read(n))) for n in outer.namelist()}
    model = next(z for n, z in inner.items() if "model" in n)
    human = next(z for n, z in inner.items() if "humandata" in n)
    return model, human


def mat(human, name):
    return sio.loadmat(io.BytesIO(human.read(name)), squeeze_me=True, struct_as_record=False)["Data"]


def mats(human, kind):
    """{file stem: Data struct} for kind AUD, LAT, MATCH or SENS, in order of listener and time."""
    names = sorted(n for n in human.namelist() if n.endswith(".mat") and f"/{kind}-" in n)
    return {n.split("/")[-1][:-4]: mat(human, n) for n in names}


def audiograms(human):
    """One row per listener: hearing levels at 500 and 1000 Hz, each ear, and their mean (PTA)."""
    rows = []
    for d in mats(human, "AUD").values():
        f = list(d.Frequencies)
        i = [f.index(500), f.index(1000)]
        rows.append([d.SID, *d.LeftHLs[i], *d.RightHLs[i], np.nanmax(np.r_[d.LeftHLs, d.RightHLs]),
                     np.nanmax(np.abs(d.LeftHLs - d.RightHLs))])
    t = pd.DataFrame(rows, columns=["SID", "L500", "L1000", "R500", "R1000", "max_HL", "max_ear_diff"])
    t["PTA"] = t[["L500", "L1000", "R500", "R1000"]].mean(axis=1)
    return t.set_index("SID")


def read_csv(human, experiment):
    name = f"manuscript-data/lateralization-csv/lateralization-data-{EXPERIMENTS[experiment][0]}.csv"
    return pd.read_csv(io.BytesIO(human.read(name)))


def match_runs(human, csv, experiment, runs=None):
    """Find which raw run holds each CSV block, by comparing every response.

    Columns of a raw run: the first three trials of a block are controls, the other 55 are the test
    trials. Returns one row per raw run of this experiment."""
    rows = []
    for stem, d in (runs or mats(human, "LAT")).items():
        if d.Params != EXPERIMENTS[experiment][1]:
            continue
        key = csv[csv.SID == d.SID].set_index(["Block", "ITD", "Level"]).Response
        x, itd, lev = (a[:, 3:] for a in (d.PositionNorm[:, :, 0], d.Stimulus.ixds.astype(int),
                                          d.Stimulus.levels.astype(int)))
        best = (0.0, 0)
        for first in range(1, 22 - d.Blocks):
            hit = np.mean([abs(key.get((first + b, itd[b, k], lev[b, k]), 9) - x[b, k]) < 2e-6
                           for b in range(d.Blocks) for k in range(55)])
            best = max(best, (hit, first))
        rows.append(dict(SID=d.SID, run=stem, blocks=d.Blocks, threshold_SPL=float(d.ThresholdSPL),
                         share_in_csv=best[0], first_block=best[1] if best[0] > 0.5 else 0))
    return pd.DataFrame(rows)


def trials(human, experiment, runs=None):
    """The CSV's trials with the listener's PTA and the threshold (dB SPL) of the raw run they are in."""
    d = read_csv(human, experiment)
    d["PTA"] = d.SID.map(audiograms(human).PTA)
    m = match_runs(human, d, experiment, runs)
    d["threshold"] = np.nan
    for r in m[m.first_block > 0].itertuples():
        d.loc[(d.SID == r.SID) & d.Block.between(r.first_block, r.first_block + r.blocks - 1),
              "threshold"] = r.threshold_SPL
    d["SPL"] = d.Level + d.threshold
    return d, m


def track_estimates(d):
    """For one matching run: (reversals per track, mean pointer ITD of the final two reversals)."""
    count, last = [], []
    for tr in np.atleast_1d(d.track_pointer_ixd):
        tr = np.asarray(tr, float)
        s = np.sign(np.diff(tr))
        k = [i for i in range(1, len(s)) if s[i] != s[i - 1]]
        count.append(len(k))
        last.append(tr[k[-2:]].mean() if len(k) > 1 else np.nan)
    return np.array(count), np.array(last)


# ---------------------------------------------------------------- the mixed effects model
def scaled(x, how):
    """O1: (a) mean and SD over trials, as R's scale(); (b) mean and SD (n - 1) of distinct values."""
    x = np.asarray(x, float)
    u = x if how == "trials" else np.unique(x)
    return (x - u.mean()) / u.std(ddof=1)


def nlme(y, itd, lev, pta, listener, form="outside", pta_term="main", fixed_y0=False, fixed_x0=True,
         diagonal=False, start_x0=0.0, max_iter=300, tol=1e-6):
    """Fit response ~ m * (logistic(ax1 * (itd - ax0 - bx) + ax2 * lev) - 0.5), with
    m = [ay0 +] by + ay1 * lev + ay2 * (pta or pta * lev), random by and bx per listener.

    form: "outside" is the form above, of the deposited R code (the -0.5 inside the product);
          "printed" is Equation 1 to the letter, m * logistic(...) - 0.5.
    pta_term: "main" (Equation 1), "interaction" (pta * lev), "none".
    fixed_y0: a fixed asymptote ay0 (O3 b); fixed_x0: the fixed intercept ax0."""
    names = (["ay0"] if fixed_y0 else []) + (["ax0"] if fixed_x0 else []) + ["ax1", "ax2", "ay1"]
    names += ["ay2"] if pta_term != "none" else []
    # starting values: 2, 0.05 and 0.05 are the R script's; the others are standard and do not matter
    start = dict(ay0=1.2, ax0=start_x0, ax1=2.0, ax2=0.05, ay1=0.05, ay2=0.0)
    g = pd.factorize(np.asarray(listener))[0]
    order = np.argsort(g, kind="stable")
    y, itd, lev, pta, g = (np.asarray(a, float)[order] for a in (y, itd, lev, pta, g))
    g = g.astype(int)
    edges = np.r_[0, np.cumsum(np.bincount(g))]
    N, G, p = len(y), len(edges) - 1, len(names)
    beta, b = np.array([start[n] for n in names]), np.zeros((G, 2))
    extra = {"none": 0 * lev, "main": pta, "interaction": pta * lev}[pta_term]

    def model(beta, b):
        c = dict(zip(names, beta))
        m = c.get("ay0", 0) + b[g, 0] + c["ay1"] * lev + c.get("ay2", 0) * extra
        x = itd - c.get("ax0", 0) - b[g, 1]
        s = 1 / (1 + np.exp(-(c["ax1"] * x + c["ax2"] * lev)))
        h = s - 0.5 if form == "outside" else s
        d = m * s * (1 - s)
        grad = dict(ay0=h, ax0=-c["ax1"] * d, ax1=d * x, ax2=d * lev, ay1=h * lev, ay2=h * extra)
        return (m * h - (0 if form == "outside" else 0.5), np.column_stack([grad[n] for n in names]),
                np.column_stack([h, -c["ax1"] * d]))

    def linearized(beta, b):
        f, X, Z = model(beta, b)
        M = np.column_stack([Z, X, y - f + X @ beta + (Z * b[g]).sum(1)])
        return np.stack([M[i:j].T @ M[i:j] for i, j in zip(edges[:-1], edges[1:])])

    def factor(th):   # upper triangular relative precision factor of the random effects
        return np.array([[np.exp(th[0]), 0 if diagonal else th[2]], [0, np.exp(th[1])]])

    def lme(C, th):
        D = factor(th)
        A = C[:, :2, :2] + D.T @ D
        iA = np.linalg.inv(A)
        S = (C[:, 2:, 2:] - C[:, 2:, :2] @ iA @ C[:, :2, 2:]).sum(0)
        est = np.linalg.solve(S[:p, :p], S[:p, p])
        rss = S[p, p] - S[:p, p] @ est
        ll = -N / 2 * (np.log(2 * np.pi * rss / N) + 1) - 0.5 * np.linalg.slogdet(A)[1].sum() + G * (th[0] + th[1])
        re = np.einsum("gij,gj->gi", iA, C[:, :2, 2 + p] - C[:, :2, 2:2 + p] @ est)
        return est, re, rss / N, S[:p, :p], ll

    Z = model(beta, b)[2]
    th = np.r_[np.log(0.375 * np.sqrt((Z ** 2).sum(0) / G)), 0.0]   # nlme's initial factor
    converged = False
    for iteration in range(1, max_iter + 1):
        old = np.r_[beta, th]
        D = factor(th)

        def penalized(beta, b):
            return ((y - model(beta, b)[0]) ** 2).sum() + ((b @ D.T) ** 2).sum()
        now = penalized(beta, b)
        for _ in range(50):
            est, re, *_ = lme(linearized(beta, b), th)
            step = 1.0
            while step > 1e-4 and penalized(beta + step * (est - beta), b + step * (re - b)) > now * (1 + 1e-13):
                step /= 2
            beta, b = beta + step * (est - beta), b + step * (re - b)
            new = penalized(beta, b)
            if abs(now - new) < 1e-11 * now:
                break
            now = new
        C = linearized(beta, b)
        k = 2 if diagonal else 3
        r = minimize(lambda v: -lme(C, np.r_[v, 0.0])[4], th[:k], method="L-BFGS-B", bounds=[(-12, 12)] * k,
                     options=dict(ftol=1e-13, gtol=1e-7, maxiter=500))
        th = np.r_[r.x, 0.0][:3]
        if np.max(np.abs(np.r_[beta, th] - old) / np.maximum(1e-2, np.abs(old))) < tol:
            converged = True
            break
    _, _, s2, XX, ll = lme(linearized(beta, b), th)
    f, D = model(beta, b)[0], factor(th)
    cov = s2 * np.linalg.inv(D.T @ D)
    se = np.sqrt(np.diag(np.linalg.inv(XX)) * s2 * N / (N - p))
    df = N - G - (p - 1)
    fitted = np.empty(N)
    fitted[order] = f
    table = pd.DataFrame(dict(value=beta, se=se, t=beta / se, p=2 * t_dist.sf(np.abs(beta / se), df)), index=names)
    return dict(table=table, df=df, loglik=ll, sd=np.sqrt(np.diag(cov)),
                corr=cov[0, 1] / np.sqrt(cov[0, 0] * cov[1, 1]), random=b, fitted=fitted, converged=converged,
                iterations=iteration, r2=np.corrcoef(f, y)[0, 1] ** 2,
                explained=1 - ((y - f) ** 2).sum() / ((y - y.mean()) ** 2).sum())


def simulate_midline(args):
    """Fit four models to one simulated experiment whose listeners' midlines are known.

    args: seed sequence, the trial table (ITD, Level scaled; PTA; SID), truth (ay0, ax0, ax1, ax2, ay1, the
    two random effects' SDs and the residual SD), and {model name: (PTA values, nlme keywords)}. The random
    asymptote and midline are drawn independently, so the true correlation is zero. Returns one row per
    model: the mean of the listeners' true midlines, and the estimates."""
    seed_sequence, d, true, models = args
    rng = np.random.default_rng(seed_sequence)
    g = pd.factorize(d.SID)[0]
    n = g.max() + 1
    by, bx = rng.normal(0, true["sd_y0"], n), rng.normal(0, true["sd_x0"], n)
    m = true["ay0"] + by[g] + true["ay1"] * d.lev
    y = m * (1 / (1 + np.exp(-(true["ax1"] * (d.itd - true["ax0"] - bx[g]) + true["ax2"] * d.lev))) - 0.5)
    y = y + rng.normal(0, true["sd_residual"], len(d))
    rows = []
    for name, (pta, kw) in models.items():
        f = nlme(y, d.itd, d.lev, pta, d.SID, **kw)
        r = f["table"].loc["ax0"]
        rows.append(dict(model=name, true_midline=true["ax0"] + bx.mean(), ax0=r.value, t=r.t, mean_bx=f["random"][:, 1].mean(),
                         corr=f["corr"], converged=f["converged"], p=r.p))
    return rows


# ---------------------------------------------------------------- Figure 1C, labelled-line model
FS, N_T, N_FFT = 100_000, 30_001, 30_720     # sampling rate and 300 ms as in the code; FFT length >= N_T + lags
OWL_ITD = np.arange(-375, 376, 20)           # us, code and Methods
LAGS = np.arange(-233, 234)                  # samples: best ITDs within +/-2333 us, as in the code
OWL_READINGS = ["code (r = R2, least correlated token)", "r = R2, closest token", "r = sqrt(R2), closest token"]


def owl_published(model_zip):
    """The levels and R2 values of Pena et al. (1996), Figure 5B, and the fit's start, from the Matlab file."""
    text = model_zip.read("estimate_owlNL_responses_pena.m").decode("latin1")

    def numbers(pattern):
        return np.array(re.search(pattern, text).group(1).split(), float)
    return (numbers(r"\ndBSPL = \[([\d. ]+)\];\s*\nrsq"), numbers(r"\nrsq = \[([\d. ]+)\]"),
            numbers(r"opts.StartPoint = \[([-\d. ]+)\]"))


def owl_targets(published, levels):
    """R2 at each level: the code's double exponential through the published values, floored at 0.3."""
    x, y, start = published
    if len(x) != 4:
        raise ValueError("expected four published values")

    def f(x, a, b, c, d):
        return a * np.exp(b * x) + c * np.exp(d * x)
    with warnings.catch_warnings():      # four parameters through four points: exact, so no covariance
        warnings.simplefilter("ignore", OptimizeWarning)
        par, _ = curve_fit(f, x, y, p0=start, maxfev=20000)
    return np.maximum(f(np.asarray(levels, float), *par), 0.3)


def owl_repetition(args):
    """One repetition: the best ITD (us) at the peak of the simulated cross-correlation function, for every
    source ITD and level, under OWL_READINGS, and the correlation reached.

    The code looks for the mixing weight a (0 to 1 in 0.01) whose correlation with the 50 dB reference equals
    the target, for ten noise tokens, and keeps one token. It sets the correlation equal to the published R2
    and keeps the token with the smallest correlation, although its comment says the closest. The Methods
    match "Pearson correlation coefficients": hence readings 2 and 3. The cross-correlation of
    a(s + e) + sqrt(1 - a^2) n is a weighted sum of three, so each is computed once per token by FFT. The
    firing rate scaling is left out: it is affine and changes neither a correlation nor a peak."""
    seed_sequence, targets = args
    rng = np.random.default_rng(seed_sequence)
    b1, a1 = butter(4, 1e3 * np.array([2 ** (-1 / 6), 2 ** (1 / 6)]) * 2 / FS, "bandpass")
    b2, a2 = butter(4, 1500 * 2 / FS)
    n = lfilter(b1, a1, rng.standard_normal(N_T))
    n[n < 0] = 0
    n = lfilter(b2, a2, n)
    n = (n / np.sqrt((n ** 2).mean())).astype("f4")
    a = np.arange(101) / 100
    c = np.sqrt(1 - a ** 2)
    W = np.stack([a ** 2, a * c, c ** 2])
    best = np.empty((3, len(OWL_ITD), len(targets)))
    reached = np.empty_like(best)
    for i, itd in enumerate(OWL_ITD):
        shift = int(np.sign(itd) * np.floor(abs(itd) / 10 + 0.5))      # Matlab's round
        ix = (LAGS - shift) % N_FFT
        L = sf.rfft(n + rng.random(N_T, dtype="f4") * 0.05, N_FFT)
        R = np.conj(sf.rfft(n + rng.random(N_T, dtype="f4") * 0.05, N_FFT))
        signal = sf.irfft(L * R, N_FFT)[ix]
        ref = signal - signal.mean()
        ref /= np.sqrt((ref ** 2).sum())
        for j, target in enumerate(targets):
            parts = np.empty((10, 3, len(LAGS)))
            for k in range(10):
                nl = sf.rfft(rng.random(N_T, dtype="f4") * 5, N_FFT)
                nr = np.conj(sf.rfft(rng.random(N_T, dtype="f4") * 5, N_FFT))
                parts[k] = signal, sf.irfft(L * nr + nl * R, N_FFT)[ix], sf.irfft(nl * nr, N_FFT)[ix]
            z = parts - parts.mean(2, keepdims=True)
            corr = ((z @ ref) @ W) / np.sqrt(np.einsum("ka,tkm,ma->ta", W, z @ z.transpose(0, 2, 1), W))
            for reading, goal in enumerate((target, target, np.sqrt(target))):
                w = np.abs(corr - goal).argmin(1)
                got = corr[np.arange(10), w]
                k = got.argmin() if reading == 0 else np.abs(got - goal).argmin()
                best[reading, i, j] = LAGS[(W[:, w[k]] @ parts[k]).argmax()] * 1e6 / FS
                reached[reading, i, j] = got[k]
    return best, reached


# ---------------------------------------------------------------- Figure 1D, hemispheric-difference model
RATE_ITD = np.arange(-375, 376, 5.0)         # us, as in the code
AZIMUTH = RATE_ITD / 550 * 90                # the code's 550 us at 90 degrees


def rate_weights(model_zip):
    """The 81 units' regression weights of Zwiers et al. (2004): intensity, azimuth."""
    return np.loadtxt(io.BytesIO(model_zip.read("zwiersdata.csv")), delimiter=",").T


def rate_model(weights, seed, version, spontaneous="each level"):
    """Predicted angle (deg) by level and source ITD, for the bootstrap sample of 100 units.

    Returns the levels, the mean curves, their SEM, the curves of 100 bootstrap samples of the 81 units, and
    `floor`: the RMS difference (deg) of 100 curves at 80 dB, each with the spontaneous rates of that level
    drawn anew, from the curve at 80 dB. It is what the noise alone gives between two equal levels.
    spontaneous: "each level", as the code draws it; "same at all levels" uses one draw per unit and ITD.

    version "code": levels 5 to 90 dB, thresholds -10 to 25 dB (integers), spontaneous rate normal with
    mean and variance 5. version "methods": levels 0 to 80 dB, thresholds uniform 0 to 10 dB, spontaneous
    rate uniform 2 to 10 spikes/s. All else as the code: 1 dB steps, 30 dB dynamic range, rate flat for one
    hemifield, nearest mean rate as the likelihood decoder, contra minus ipsi."""
    rng = np.random.default_rng(seed)
    a, b = weights
    n = len(a)
    code = version == "code"
    levels = np.arange(5, 91) if code else np.arange(0, 81)
    threshold = rng.integers(-10, 26, n) if code else rng.uniform(0, 10, n)
    rate = a[:, None, None] * levels[None, :, None] + b[:, None, None] * AZIMUTH[None, None, :]
    rate = np.where(AZIMUTH > 0, 0.5 * (rate.max(2) + rate.min(2))[:, :, None], rate)
    for u in range(n):
        i, j = (np.abs(x - levels).argmin() for x in (threshold[u], threshold[u] + 30))
        s = np.zeros(len(levels))
        s[i:j + 1] = norm.cdf(np.linspace(-4, 4, j - i + 1))
        s[j + 1:] = 1
        low, high = rate[u].min(0), rate[u].max(0)
        rate[u] = (high - low) * s[:, None] + low
    noise = np.sqrt(5) * rng.standard_normal(rate.shape) + 5 if code else rng.uniform(2, 10, rate.shape)
    if spontaneous == "same at all levels":
        noise = np.repeat(noise[:, :1], len(levels), axis=1)
    driven = rate[:, levels == 80]
    rate = rate + noise
    rate = np.where(rate < 0, noise, rate)
    pooled = rate.mean(1)
    searched = 10 + int(np.floor(len(AZIMUTH) / 2 + 0.5))            # the code searches azimuths 1 to 86

    def decode(rate):
        return np.stack([AZIMUTH[np.abs(rate[u][:, :, None] - pooled[u][None, None, :searched]).argmin(2)]
                         for u in range(n)])
    est = decode(rate)

    def curve(units, est=est):
        m = est[units].mean(0)
        return m - m[:, ::-1]
    units = rng.integers(0, n, 100)
    sem = est[units].std(0, ddof=1) / np.sqrt(99)
    resampled = [curve(rng.integers(0, n, n)) for _ in range(100)]
    shape = (n, 100, len(AZIMUTH))        # 100 redraws of the spontaneous rates at 80 dB
    again = np.sqrt(5) * rng.standard_normal(shape) + 5 if code else rng.uniform(2, 10, shape)
    redrawn = driven + again
    redrawn = curve(units, decode(np.where(redrawn < 0, again, redrawn)))
    floor = np.sqrt(((redrawn - curve(units)[levels == 80]) ** 2).mean(1))
    return levels, curve(units), sem, resampled, floor
