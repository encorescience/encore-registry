"""Loading and measures for Baker et al. (2024), "Binocular integration of chromatic and
luminance signals" (J Vis 24(12):7, doi:10.1167/jov.24.12.7), on OSF:3vdga.

Where each parameter comes from:

- The paper's analysis code is manuscript.qmd in github.com/bakerdh/colourdippers at commit
  ae68dfafb1731516c6ed313553322cd62c57178c, the commit the claims file read. Chunk names are
  given below as "qmd <chunk>".
- Psychometric fits: psignifit 4 with a cumulative Gaussian, 2AFC, contrasts in dB (Methods,
  "Data analysis and computational modeling", paragraph 1; qmd loaddata: sigmoidName 'norm',
  expType '2AFC', other options at their defaults). Threshold is the fitted threshold (dB), slope
  is 20 log10(10.3 / (width / C)) with C = norminv(0.95) - norminv(0.05) (qmd setup and loaddata;
  Methods: beta = 10.3 / sigma). The paper ran the python-psignifit master branch of 2022 to 2024
  through R; this module uses the released python package psignifit 4.3 of the same group. That
  substitution is a deviation recorded in the attempt.
- Experiment 1 and 3 fits pool the two target-eye staircases (Condition 2c-1 and 2c) and the
  three repeats; the half-binocular and dichoptic zero-pedestal values are copies of the
  monocular one (qmd loaddata).
- The two-stage model, the threshold search by stepping (0.1 up, 0.001 down), the error
  function and the reparameterisation are ported from qmd subfunctions (getmodelresp,
  discriminate, errorfit); the simplex starts from qmd domodellingsimplex.
- The Bayesian models are ported from qmd stanmodelspecification and stanmodelspecification2;
  see bayes.py.
"""
import hashlib
import io
import json
import urllib.request

import fsspec
import numba
import numpy as np
import pandas as pd
from scipy.stats import norm

OSF_NODE = "3vdga"
PUBLISHED_VERSION = "2025-01-03T20:11:50"

# The files read, at the versions of the registry's target list (targets/osf.json, built
# 2026); size, version and sha256 per file.
FILES = {
    "Experiment1.csv": dict(download="https://osf.io/download/g7u2w/", version=1, size=2450480,
                            sha256="1a6db72a32eb76a1c5eff31039d9a71d9a48598de828f0b50a6114eae7ec7501"),
    "Experiment2.csv": dict(download="https://osf.io/download/bjx9z/", version=1, size=2849083,
                            sha256="7e590ae7d857e0d4168c890c54d5a54ea9c8098c786bb953a0e2d64e92818ec9"),
    "Experiment3.csv": dict(download="https://osf.io/download/ekf9h/", version=1, size=864350,
                            sha256="8e830b29581f69481350954a2ea541edaf4cc0cf9168fbe9efc50af0f3a228d4"),
    "isosettings.csv": dict(download="https://osf.io/download/drh2s/", version=1, size=503,
                            sha256="53600668278959a35c84898060fb9b848262fe7b8141530f041eb10f6c4e8cf6"),
    # Outputs of the paper's code, read only to compare with the fits made here.
    "thresholddata.RData": dict(download="https://osf.io/download/wftsa/", version=2, size=7169,
                                sha256="cf9a2f2d837db5f806ce3457534245473302ce80238c6c65ef008cb2de792840"),
    "thresholddataDisc.RData": dict(download="https://osf.io/download/8kjq7/", version=1, size=2563,
                                    sha256="013af94ccb075fc5daebf5319028bcdd3dda2c2b93d8db84a278f93a4b7323ee"),
    "MCSdata.RData": dict(download="https://osf.io/download/ecf75/", version=2, size=3703958,
                          sha256="5cc705f0a5cc065bc6931ab89fbfdead417aeef5145b0c9705b2b4365142d332"),
    "simplexfits.RData": dict(download="https://osf.io/download/65ffeca6c551410178cb5fc5/", version=2,
                              size=24942,
                              sha256="58d2ce8c5d4a2d278a3f79d86b18ae5008d295bdda5f3fc9e1e43b121bb73ea5"),
}

STIMULI = ["AC", "RG", "BY"]          # qmd loaddata explist, in this order
STIM_NAMES = {"AC": "achromatic", "RG": "L-M", "BY": "S-(L+M)", "DISC": "disc"}
ARRANGEMENTS = ["monocular", "binocular", "half-binocular", "dichoptic"]  # Conditions 1-2, 3-4, 5-6, 7-8
C_WIDTH = norm.ppf(0.95) - norm.ppf(0.05)   # qmd setup: C, psignifit's default width (alpha 0.05)
THD_CRITERION = norm.ppf(0.75) * np.sqrt(2)  # qmd setup: thdcriteria, d' at 75% correct


def read_bytes(name):
    """Read one OSF Storage file into memory at its pinned version and check its sha256."""
    f = FILES[name]
    url = f["download"] + "?version=%d" % f["version"]
    fs = fsspec.filesystem("http")
    with fs.open(url, block_size=2**20, size=f["size"]) as fh:
        data = fh.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != f["sha256"]:
        raise ValueError("sha256 mismatch for %s: %s" % (name, digest))
    return data


def read_csv(name):
    return pd.read_csv(io.BytesIO(read_bytes(name)))


# The paper's analysis code at the commit the claims file read, for printing the chunks the
# ports follow beside the ports (it supplies no data).
QMD_URL = ("https://raw.githubusercontent.com/bakerdh/colourdippers/"
           "ae68dfafb1731516c6ed313553322cd62c57178c/manuscript.qmd")
QMD_SHA256 = "0f183556d074fd77bcb5bdb936989853c771b1ceede075537b1db2d2bf756853"


def qmd_chunk(name):
    """Text of the R chunk `name` of manuscript.qmd at the pinned commit, with line numbers."""
    with urllib.request.urlopen(QMD_URL, timeout=60) as r:
        data = r.read()
    if hashlib.sha256(data).hexdigest() != QMD_SHA256:
        raise ValueError("sha256 mismatch for manuscript.qmd")
    lines = data.decode().splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("```{r " + name + ","))
    end = next(i for i in range(start + 1, len(lines)) if lines[i].startswith("```"))
    return "\n".join(f"{i + 1:5d}  {lines[i]}" for i in range(start, end + 1))


def osf_listing():
    """Current OSF Storage listing (path -> attributes) from the public API, all pages."""
    def get(url):
        with urllib.request.urlopen(url, timeout=60) as r:
            return json.load(r)

    def walk(url):
        while url:
            j = get(url)
            for it in j["data"]:
                a = it["attributes"]
                if a["kind"] == "folder":
                    yield from walk(it["relationships"]["files"]["links"]["related"]["href"])
                else:
                    yield a
            url = j["links"].get("next")

    out = {}
    for p in get("https://api.osf.io/v2/nodes/%s/files/" % OSF_NODE)["data"]:
        if p["attributes"]["provider"] != "osfstorage":
            continue
        for a in walk(p["relationships"]["files"]["links"]["related"]["href"]):
            out[a["materialized_path"].lstrip("/")] = a
    return out


# ---------------------------------------------------------------- psychometric functions

def counts(block):
    """Trials and correct per target contrast, as the psignifit input of qmd loaddata."""
    g = block.groupby("TargetContrast").IsCorrect.agg(["sum", "size"]).sort_index()
    return np.c_[20 * np.log10(g.index.values), g["sum"].values, g["size"].values]


def fit_pf(data):
    """psignifit fit of a cumulative Gaussian (2AFC) to [dB, ncorrect, ntrials] rows.
    Returns threshold (dB) and slope (dB of Weibull beta, 20 log10(10.3 / (width / C)))."""
    import psignifit as ps
    r = ps.psignifit(np.asarray(data, float), sigmoid="norm", experiment_type="2AFC")
    pe = r.parameter_estimate
    return float(pe["threshold"]), float(20 * np.log10(10.3 / (pe["width"] / C_WIDTH)))


def _fit_job(args):
    key, data = args
    return key, fit_pf(data)


def run_fits(jobs, workers=4):
    """Fit a dict key -> data in parallel processes; returns key -> (threshold, slope)."""
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as ex:
        return dict(ex.map(_fit_job, list(jobs.items()), chunksize=4))


def dipper_jobs(df, stimuli):
    """Psignifit inputs per subject, stimulus, arrangement and pedestal for Experiments 1 and 3.
    The two target eyes (Conditions 2c-1, 2c) and the repeats are pooled (qmd loaddata)."""
    jobs = {}
    for (subj, stim, arr, ped), g in df.assign(arr=(df.Condition + 1) // 2).groupby(
            ["Subject", "Experiment", "arr", "PedestalContrast"]):
        if stim in stimuli:
            jobs[(subj, stim, int(arr), float(ped))] = counts(g)
    return jobs


def dipper_arrays(fits, subjects, stimuli):
    """Arrays [subject, stimulus, arrangement, pedestal level] of thresholds and slopes (dB),
    with the half-binocular and dichoptic zero-pedestal values copied from the monocular one
    (qmd loaddata, "shift hbin and dich conditions up one", "duplicate the mon threshold")."""
    th = np.full((len(subjects), len(stimuli), 4, 8), np.nan)
    sl = th.copy()
    for (subj, stim, arr, ped), (t, s) in fits.items():
        if subj not in subjects or stim not in stimuli:
            continue
        i, j = subjects.index(subj), stimuli.index(stim)
        peds = sorted(p for (a, b, c, p) in fits if a == subj and b == stim and c == arr)
        lev = peds.index(ped) + (1 if arr in (3, 4) else 0)
        th[i, j, arr - 1, lev] = t
        sl[i, j, arr - 1, lev] = s
    th[:, :, 2:4, 0] = th[:, :, :1, 0]
    sl[:, :, 2:4, 0] = sl[:, :, :1, 0]
    return th, sl


def lm_slope(x, y):
    """Least-squares slope of y on x (R lm)."""
    return float(np.polyfit(np.asarray(x, float), np.asarray(y, float), 1)[0])


def factor(db):
    return 10 ** (np.asarray(db) / 20)


# ---------------------------------------------------------------- two-stage model, simplex

def model_resp(p, L, R):
    """qmd getmodelresp; p = (numerator exponent, q, m, S, Z, w, k)."""
    Lr = L ** p[2] / (p[3] + L + p[5] * R)
    Rr = R ** p[2] / (p[3] + R + p[5] * L)
    bs = Lr + Rr
    return bs ** p[0] / (p[4] + bs ** p[1])


@numba.njit(cache=False)
def _resp(p, L, R):
    Lr = L ** p[2] / (p[3] + L + p[5] * R)
    Rr = R ** p[2] / (p[3] + R + p[5] * L)
    bs = Lr + Rr
    return bs ** p[0] / (p[4] + bs ** p[1])


@numba.njit(cache=False)
def _resp_cond(p, ped, inc, cond):
    if cond == 1:
        return _resp(p, ped + inc, 0.0)
    if cond == 2:
        return _resp(p, ped + inc, ped + inc)
    if cond == 3:
        return _resp(p, ped + inc, ped)
    return _resp(p, ped, inc)


@numba.njit(cache=False)
def _discriminate(p, ped, cond, max_steps):
    if cond == 1 or cond == 4:
        base = _resp(p, ped, 0.0)
    else:
        base = _resp(p, ped, ped)
    if not base > -999:
        return 99.0
    k = p[6]
    resp = -10.0
    inc = 0.0
    n = 0
    # while ((modelresp - baseline) < k): increment += 0.1
    while (resp - base) < k:
        inc += 0.1
        n += 1
        resp = _resp_cond(p, ped, inc, cond)
        if n > max_steps:
            return np.nan
    # while ((modelresp - baseline) > k): increment -= 0.001
    m = 0
    while (resp - base) > k:
        inc -= 0.001
        m += 1
        resp = _resp_cond(p, ped, inc, cond)
        if m > max_steps:
            return np.nan
    return inc


def discriminate(p, ped, cond, max_steps=200000):
    """qmd discriminate: step the increment up by 0.1 until the Stage 2 difference reaches k,
    then down by 0.001 until it is at or below k, as the R loops. Where the difference is NaN
    the two differ: here the comparison is false and the loop ends, while R's `while (NA)` stops
    with an error, which would end that start's fit (and the code's foreach run). The R loops
    have no limit (the qmd setup notes that the simplex "sometimes gets stuck"); here a loop that
    runs past max_steps returns NaN, which the error function turns into 999, as qmd errorfit
    does for NA."""
    return _discriminate(np.asarray(p, float), float(ped), int(cond), int(max_steps))


@numba.njit(cache=False)
def _predict(p, peds, max_steps):
    out = np.empty((4, peds.shape[0]))
    for cond in range(1, 5):
        for i in range(peds.shape[0]):
            out[cond - 1, i] = _discriminate(p, peds[i], cond, max_steps)
    return out


def unpack_params(x):
    """qmd errorfit reparameterisation of the log10 parameter vector."""
    p = 10 ** np.asarray(x, float)
    p[1] = min(p[1] + 1, 16)
    p[0] = min(1 + p[0] + p[1], 20)
    p[2] = 1 + p[2]
    return p


def predict_thresholds(p, pedlist_db):
    """Model thresholds (dB) for the 4 arrangements by pedestal list (dB, first is zero)."""
    peds = 10 ** (np.asarray(pedlist_db) / 20)
    peds[0] = 0.0
    out = _predict(np.asarray(p, float), peds, 200000)
    with np.errstate(divide="ignore", invalid="ignore"):
        return 20 * np.log10(out)


def errorfit(x, pedlist_db, data_db):
    """qmd errorfit: RMS error (dB) between model and mean thresholds; NaN gives 999."""
    pred = predict_thresholds(unpack_params(x), pedlist_db)
    rms = np.sqrt(np.mean((pred - data_db) ** 2))
    return 999.0 if not np.isfinite(rms) else float(rms)


# Starting point of the simplex, in log10 units (qmd domodellingsimplex):
# rnorm(7, sd = 0.1) + log10(c(0.5, 5.5, 0.3, 1, 0.01, 1, 0.2)).
START_CENTRE = np.log10([0.5, 5.5, 0.3, 1, 0.01, 1, 0.2])


def simplex_starts(rng, n=100):
    """n random starting vectors, as qmd domodellingsimplex (100 per data set, Methods)."""
    return rng.normal(0, 0.1, (n, 7)) + START_CENTRE


def _nm_job(args):
    from scipy.optimize import minimize
    x0, ped, data = args
    # pracma::nelder_mead as called in the code (its defaults): an adaptive Nelder-Mead from
    # an initial simplex of unit steps, tolerance 1e-8, at most 5000 evaluations. scipy's
    # implementation with these settings is used; it is a different implementation of the
    # same algorithm (a deviation recorded in the attempt).
    sim = np.vstack([x0] + [x0 + np.eye(7)[i] for i in range(7)])
    r = minimize(errorfit, x0, args=(ped, data), method="Nelder-Mead",
                 options=dict(adaptive=True, xatol=1e-8, fatol=1e-8, maxfev=5000,
                              initial_simplex=sim))
    return errorfit(r.x, ped, data), r.x


def simplex_fit(starts, ped, data, workers=4, job=None):
    """Fit from every start; returns the RMSE and the log10 parameters of each, in order.
    job is _nm_job (scipy, the default) or _pracma_job (the port of pracma::nelder_mead)."""
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as ex:
        out = list(ex.map(job or _nm_job, [(x, ped, data) for x in starts], chunksize=5))
    return np.array([o[0] for o in out]), np.array([o[1] for o in out])


def pracma_nelder_mead(fn, x0, tol=1e-8, maxfeval=5000):
    """Line-by-line port of pracma::nelder_mead with its defaults (adapt = TRUE, unit steps),
    from R/neldermead.R of pracma 2.4.6 (github.com/cran/pracma). It is O'Neill's ASA047 with
    adaptive coefficients: convergence when the variance of the simplex's values is at most
    tol * n, tested every maxfeval / 100 iterations, then a factorial test with restarts. The
    shrink step is kept as pracma writes it, scoeff * (p[, j] + p[, ilo]), applied column by
    column. Returns (xmin, fmin, evaluations, restarts)."""
    start = np.array(x0, float)
    n = len(start)
    step = np.ones(n)
    kcount, konvge = maxfeval, maxfeval / 100
    rcoeff, ecoeff, ccoeff, scoeff, eps = 1.0, 1.0 + 2.0 / n, 0.75 - 1.0 / (2 * n), 1.0 - 1.0 / n, 0.001
    jcount, dn, nn, dnn, delta, rq = konvge, n, n + 1, n + 1, 1.0, tol * n
    y = np.zeros(nn)
    p = np.zeros((n, nn))
    icount, numres = 0, 0
    while True:
        p[:, n] = start
        y[n] = fn(start)
        icount += 1
        for j in range(n):
            x = start[j]
            start[j] = start[j] + step[j] * delta
            p[:, j] = start
            y[j] = fn(start)
            icount += 1
            start[j] = x
        ilo = int(np.argmin(y))
        ylo = y[ilo]
        while icount < kcount:
            ihi = int(np.argmax(y))
            pbar = np.delete(p, ihi, axis=1).sum(1) / dn
            pstar = pbar + rcoeff * (pbar - p[:, ihi])
            ystar = fn(pstar)
            icount += 1
            if ystar < ylo:
                p2star = pbar + ecoeff * (pstar - pbar)
                y2star = fn(p2star)
                icount += 1
                if ystar < y2star:
                    p[:, ihi], y[ihi] = pstar, ystar
                else:
                    p[:, ihi], y[ihi] = p2star, y2star
            else:
                l = int(np.sum(ystar < y))
                if l > 1:
                    p[:, ihi], y[ihi] = pstar, ystar
                elif l == 0:
                    p2star = pbar + ccoeff * (p[:, ihi] - pbar)
                    y2star = fn(p2star)
                    icount += 1
                    if y[ihi] < y2star:
                        for j in range(nn):
                            p[:, j] = scoeff * (p[:, j] + p[:, ilo])
                            y[j] = fn(p[:, j].copy())
                            icount += 1
                        ilo = int(np.argmin(y))
                        ylo = y[ilo]
                        continue
                    p[:, ihi], y[ihi] = p2star, y2star
                else:
                    p2star = pbar + ccoeff * (pstar - pbar)
                    y2star = fn(p2star)
                    icount += 1
                    if y2star <= ystar:
                        p[:, ihi], y[ihi] = p2star, y2star
                    else:
                        p[:, ihi], y[ihi] = pstar, ystar
            if y[ihi] < ylo:
                ylo, ilo = y[ihi], ihi
            jcount -= 1
            if 0 < jcount:
                continue
            if icount <= kcount:
                jcount = konvge
                if np.sum((y - y.sum() / dnn) ** 2) <= rq:
                    break
        xmin = p[:, ilo].copy()
        ynewlo = y[ilo]
        if kcount < icount:
            break
        ifault = 0
        for i in range(n):
            delta = step[i] * eps
            xmin[i] += delta
            z = fn(xmin)
            icount += 1
            if z < ynewlo:
                ifault = 2
                break
            xmin[i] -= 2 * delta
            z = fn(xmin)
            icount += 1
            if z < ynewlo:
                ifault = 2
                break
            xmin[i] += delta
        if ifault == 0:
            break
        start = xmin.copy()
        delta = eps
        numres += 1
    return xmin, ynewlo, icount, numres


def _pracma_job(args):
    x0, ped, data = args
    xmin, _, _, _ = pracma_nelder_mead(lambda x: errorfit(x, ped, data), x0)
    return errorfit(xmin, ped, data), xmin
