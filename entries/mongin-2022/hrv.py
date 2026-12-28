"""Loading, cleaning, detrending and exponential fits for PhysioNet actes-cycloergometer-exercise.

Tests Mongin et al. (2022), doi:10.1371/journal.pone.0273981. Unless said otherwise every
parameter comes from the claims file (claims/mongin-2022.yaml), which cites the paper's Methods
or its R code (https://gitlab.com/dmongin/scientific_articles, folder decrease_HRV_effort, commit
823d02fa1a081c22601693ff2be0323fe21bfd32). R functions the code calls are written again here:

- `rolling_median` is the code's `rollmedian2` (data_management.R), edges included;
- `smooth_spline` is R's stats::smooth.spline with a given `spar`, which doremi's `calculate.fda`
  uses (cubic B-splines, the default number of knots, penalty scaled by the trace ratio);
- `doremi_fit` is doremi 1.0.0 `analyze.1order` for one subject. Its ordinary differential equation
  is solved exactly for a piecewise linear input, where doremi integrates it numerically;
- `fit_exponential` is nls(SDRR ~ b exp(a x)) with R's AIC, BIC and coefficient tests.

Nothing here draws random numbers.
"""

import hashlib
import io
import urllib.request

import numpy as np
import pandas as pd
from scipy import stats
from scipy.interpolate import BSpline
from scipy.linalg import solveh_banded
from scipy.optimize import least_squares

DATASET = "actes-cycloergometer-exercise"
VERSION = "1.0.0"
# PhysioNet's public bucket, to which physionet.org/files/ redirects.
BASE = f"https://physionet-open.s3.amazonaws.com/{DATASET}/{VERSION}/"
# SHA-256 of each file, from the version's SHA256SUMS.txt (the registry's target list).
SHA256 = {
    "subject-info.csv": "5ac7cdd41d9112c48121998f19927318bd6dc2241ead97a6baa5e9ae8b60c203",
    "test_measure.csv": "14a9df027caf00ee1dc39f1493e708c27a7da88794ff69a59442326ef7aa0516",
}
# Outside input: the copy of the data in the paper's code repository, pinned by commit.
CODE_COMMIT = "823d02fa1a081c22601693ff2be0323fe21bfd32"
CODE_BASE = (f"https://gitlab.com/dmongin/scientific_articles/-/raw/{CODE_COMMIT}/"
             "decrease_HRV_effort/physionet_files/")

LN2 = np.log(2)


# Loading -----------------------------------------------------------------------------------------

def _get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "reproduction-notebook"})
    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read()


def read_archive(name):
    """One table of the pinned version, whole, with its SHA-256 checked."""
    data = _get(BASE + name)
    digest = hashlib.sha256(data).hexdigest()
    if digest != SHA256[name]:
        raise ValueError(f"{name}: SHA-256 {digest} is not the published one")
    return pd.read_csv(io.BytesIO(data))


def read_code_copy(name):
    """One table of the paper's code repository at the pinned commit (an outside input)."""
    return pd.read_csv(io.BytesIO(_get(CODE_BASE + name)))


def restore_rr(beats):
    """Fill blank RR values from the time column.

    In this file each beat's RR is the time since the previous beat (the notebook checks it on every
    beat that has both), so a blank RR is the time step, in ms.
    """
    step = (beats.groupby("ID")["time"].diff() * 1000).round()
    out = beats.copy()
    out["RR"] = beats["RR"].fillna(step)
    return out


# Cleaning (Methods, Data cleaning; data_management.R) ----------------------------------------------

def rolling_median(x, k=201, edges="code"):
    """Centred rolling median. `edges="code"` is the code's rollmedian2, whose last (k-1)/2 values
    are in reverse order; `edges="ordered"` puts them in order."""
    x = np.asarray(x, float)
    half = (k - 1) // 2
    begin = [np.median(x[:half + i]) for i in range(1, half + 1)]
    end = [np.median(x[-(half + i):]) for i in range(1, half + 1)]
    if edges == "ordered":
        end = end[::-1]
    center = np.median(np.lib.stride_tricks.sliding_window_view(x, k), axis=1)
    return np.concatenate([begin, center, end])


def clean(beats, passes=15, edges="code"):
    """The three cleaning steps. Returns the kept beats and the number removed at each step."""
    log = []
    d = beats.reset_index(drop=True)
    bad = (d.RR > 1000) & (d.power > 0)
    log.append(("RR above 1000 ms during effort", int(bad.sum()), len(d)))
    d = d[~bad]
    med = np.concatenate([rolling_median(g.RR.values, edges=edges) for _, g in d.groupby("ID", sort=False)])
    bad = (d.RR.values > 2 * med) | (d.RR.values < 0.5 * med)
    log.append(("outside half to twice the rolling median", int(bad.sum()), len(d)))
    d = d[~bad]
    for i in range(passes):
        flags = []
        for _, g in d.groupby("ID", sort=False):
            jump = np.abs(np.diff(g.RR.values, prepend=g.RR.values[0]))
            m = rolling_median(jump, edges=edges)
            pb = (jump > 10 * m) & (m != 0)
            before = np.concatenate([[False], pb[:-1]])
            flags.append(pb & ~before)
        flags = np.concatenate(flags)
        log.append((f"jump above 10 times the median jump, pass {i + 1}", int(flags.sum()), len(d)))
        d = d[~flags]
    return d.reset_index(drop=True), pd.DataFrame(log, columns=["step", "removed", "of"])


def _runs(values):
    values = np.asarray(values)
    return np.concatenate([[1], 1 + np.cumsum(values[1:] != values[:-1])])


def add_sequence(d):
    """Power step index, part of the test (rest, test, recovery) and HR = 60000/RR, as the code."""
    d = d.copy()
    d["power_idx"] = np.concatenate([_runs(g.power.values) for _, g in d.groupby("ID", sort=False)])
    last = d.groupby("ID").power_idx.transform("max")
    d["test"] = np.where(d.power_idx == 1, "rest", np.where(d.power_idx == last, "recovery", "test"))
    d["HR"] = 60000 / d.RR
    return d


# Fitness indices -----------------------------------------------------------------------------------

def _roll_mean(x, k):
    """zoo::rollmean(x, k, fill = NA), centred; for even k the window has one more point after."""
    out = np.full(len(x), np.nan)
    c = np.convolve(x, np.ones(k) / k, mode="valid")
    first = (k - 1) // 2
    out[first:first + len(c)] = c
    return out


def fitness(d, raw, info):
    """Per participant fitness indices under each reading.

    `d` is the cleaned series and `raw` the series before cleaning, which gives the step durations.
    *_code: maximum of a 100 beat rolling mean (data_management.R), maximum power left after
    cleaning, as that script takes it. MAP_recorded: maximum power in the file, before cleaning.
    *_methods: maximum of the 5 breath mean (Methods, Graded effort test measurement: "the maximum
    values of the HR and VO2 averaged over 5 breaths"). A breath is a run of beats with one VO2 value,
    since VO2 was measured by breath and copied to the beats (PhysioNet page, Data Description).
    Breaths are counted in the cleaned series, an assumption: the paper does not say whether its
    average was taken before or after cleaning. The notebook prints both.
    MAP_methods: "the maximum power achieved during the last completed step" (same section). A step
    is taken as complete when it lasted at least 55 s of its nominal 60 s; the notebook prints
    every last step's duration.
    """
    rows = []
    for i, g in d.groupby("ID"):
        hr100, vo100 = _roll_mean(g.HR.values, 100), _roll_mean(g.VO2.values, 100)
        rec = (g.test == "recovery").values
        t = g.time.values
        t0 = t[rec][0]
        after = rec & (t - t0 > 60)
        breath = g.groupby(_runs(g.VO2.values)).agg(VO2=("VO2", "first"), HR=("HR", "mean"))
        five = breath.rolling(5).mean()
        r = raw[raw.ID == i]
        steps = r.groupby(_runs(r.power.values)).agg(power=("power", "first"), start=("time", "first"))
        steps["duration"] = steps.start.shift(-1) - steps.start
        effort = steps.iloc[1:-1]
        done = effort[effort.duration >= 55]
        rows.append({
            "ID": i, "VO2max_code": np.nanmax(vo100), "VO2max_methods": five.VO2.max(),
            "peakHR_code": np.nanmax(hr100), "peakHR_methods": five.HR.max(),
            "MAP_code": g.power.max(), "MAP_methods": done.power.iloc[-1],
            "MAP_recorded": r.power.max(),
            "last_step_s": effort.duration.iloc[-1],
            "HRR60": hr100[rec][0] - hr100[after][0]})
    out = info.merge(pd.DataFrame(rows), on="ID")
    for r in ("code", "methods"):
        out[f"VO2max_kg_{r}"] = 1000 * out[f"VO2max_{r}"] / out.Weight
    return out


# Detrending with the first order differential equation (doremi) --------------------------------------

def _n_knots(n):
    """R's .nknots.smspl."""
    if n < 50:
        return n
    a1, a2, a3, a4 = np.log2([50, 100, 140, 200])
    if n < 200:
        return int(2 ** (a1 + (a2 - a1) * (n - 50) / 150))
    if n < 800:
        return int(2 ** (a2 + (a3 - a2) * (n - 200) / 600))
    if n < 3200:
        return int(2 ** (a3 + (a4 - a3) * (n - 800) / 2400))
    return int(200 + (n - 3200) ** 0.2)


class SplineBasis:
    """The parts of smooth.spline that depend only on the times."""

    def __init__(self, x):
        self.span = x[-1] - x[0]
        u = (x - x[0]) / self.span
        idx = np.floor(np.linspace(1, len(u), _n_knots(len(u))) + 1e-9).astype(int) - 1
        inner = u[idx]
        knots = np.r_[[inner[0]] * 3, inner, [inner[-1]] * 3]
        nk = len(knots) - 4
        self.B = BSpline.design_matrix(np.clip(u, 0, 1), knots, 3).tocsr()
        identity = np.eye(nk)
        self.dB = BSpline(knots, identity, 3).derivative(1)(u) / self.span
        # Second derivatives are linear between knots, so two Gauss points integrate exactly.
        h = np.diff(inner)
        gauss = np.array([-1, 1]) / np.sqrt(3)
        points = (inner[:-1, None] + h[:, None] * (gauss + 1) / 2).ravel()
        weights = np.repeat(h / 2, 2)
        second = BSpline(knots, identity, 3).derivative(2)(points)
        self.penalty = second.T @ (second * weights[:, None])
        self.gram = (self.B.T @ self.B).toarray()
        inside = slice(2, nk - 3)
        self.ratio = np.diag(self.gram)[inside].sum() / np.diag(self.penalty)[inside].sum()

    def smooth(self, y, spar):
        """Fitted values and first derivative of each column of y."""
        lam = self.ratio * 256 ** (3 * spar - 1)
        m = self.gram + lam * self.penalty
        nk = len(m)
        band = np.zeros((4, nk))
        for k in range(4):
            band[k, :nk - k] = np.diag(m, k)
        coef = solveh_banded(band, self.B.T @ y, lower=True)
        return self.B @ coef, self.dB @ coef


def smooth_spline(x, y, spar):
    return SplineBasis(np.asarray(x, float)).smooth(np.asarray(y, float), spar)


def _solve_first_order(t, u, tau, yeq, y0):
    """tau y' = -y + u(t) + yeq, u linear between samples, solved exactly step by step."""
    y = np.empty(len(t))
    y[0] = y0
    f = u + yeq
    dt = np.diff(t)
    e = np.exp(-dt / tau)
    slope = np.diff(f) / dt
    for k in range(len(dt)):
        y[k + 1] = (f[k + 1] - slope[k] * tau) + (y[k] - (f[k] - slope[k] * tau)) * e[k]
    return y


def doremi_fit(g, spars=(0.4, 0.5, 0.6, 0.7, 0.8, 0.9)):
    """detrending_doremi.R for one participant: HR driven by one input per power step."""
    t, hr = g.time.values, g.HR.values
    n_step = g.power_idx.max()
    inputs = np.column_stack([
        np.where(g.power_idx == k, 1.0 if k == n_step else g.power.values, 0.0) for k in range(2, n_step + 1)])
    basis = SplineBasis(t)
    best = None
    for spar in spars:
        smooth, slope = basis.smooth(np.column_stack([hr, inputs]), spar)
        X = np.column_stack([np.ones(len(t)), smooth])
        coef = np.linalg.lstsq(X, slope[:, 0], rcond=None)[0]
        tau = -1 / coef[1]
        est = _solve_first_order(t, inputs @ coef[2:] * tau, tau, coef[0] * tau, smooth[0, 0])
        r2 = 1 - np.sum((hr - est) ** 2) / np.sum((hr - hr.mean()) ** 2)
        if best is None or r2 > best["R2"]:
            best = {"spar": spar, "R2": r2, "tau": tau, "HR_est": est}
    return best


def detrend(d):
    """Add the estimated RR and the detrended RR; return the fits' summary too."""
    parts, rows = [], []
    for i, g in d.groupby("ID", sort=False):
        fit = doremi_fit(g)
        est = 60000 / fit["HR_est"]
        parts.append(g.assign(RR_est=est, RR_d=g.RR - est))
        r2_rr = 1 - np.sum((g.RR - est) ** 2) / np.sum((g.RR - g.RR.mean()) ** 2)
        rows.append({"ID": i, "spar": fit["spar"], "tau_s": fit["tau"], "R2_HR": fit["R2"], "R2_RR": r2_rr})
    return pd.concat(parts), pd.DataFrame(rows)


# SDRR windows (analysis.R) -----------------------------------------------------------------------------

def windows(d, vo2max):
    """SDRR, mean HR, power and intensity in each window. `vo2max`: absolute, by ID."""
    out = []
    for i, g in d.groupby("ID", sort=False):
        last = g.power_idx.max()
        idx = np.zeros(len(g), int)
        early, rec = (g.power_idx < 3).values, (g.power_idx == last).values
        t = g.time.values
        idx[early] = _runs((t[early] - t[early][0]) // 60)
        n1 = idx[early].max()
        mid = ~early & ~rec
        idx[mid] = g.power_idx.values[mid] + n1 - 2
        idx[rec] = idx[mid].max() + _runs((t[rec] - t[rec][0]) // 60)
        w = g.assign(var_idx=idx, Intensity=100 * g.VO2 / vo2max[i]).groupby("var_idx").agg(
            SDRR=("RR_d", "std"), HR=("HR", "mean"), power=("power", "mean"), intensity=("Intensity", "mean"),
            beats=("RR_d", "size"), test=("test", "last"))
        out.append(w.assign(ID=i).reset_index())
    return pd.concat(out, ignore_index=True)


# Fits and correlations -------------------------------------------------------------------------------------

def fit_exponential(x, y, start=(2000, -0.05), bounds=None):
    """Least squares y = b exp(a x). Returns a, b, p values, tau = -ln(2)/a, AIC and BIC, or None
    when the search fails. b is scaled in the search only, for conditioning."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    n = len(x)
    if n < 3:
        return None
    lo, hi = ((-np.inf, -np.inf), (np.inf, np.inf)) if bounds is None else bounds

    def residual(p):
        return p[0] * np.exp(np.clip(p[1] * x, -700, 700)) - y

    def jacobian(p):
        e = np.exp(np.clip(p[1] * x, -700, 700))
        return np.column_stack([e, p[0] * x * e])

    try:
        s = least_squares(residual, start, jac=jacobian, bounds=(lo, hi), x_scale="jac",
                          method="lm" if bounds is None else "trf", xtol=1e-12, ftol=1e-12, gtol=1e-12, max_nfev=2000)
    except ValueError:
        return None
    if not s.success:
        return None
    rss = 2 * s.cost
    sigma2 = rss / (n - 2)
    J = jacobian(s.x)
    with np.errstate(all="ignore"):
        try:
            se = np.sqrt(np.diag(np.linalg.inv(J.T @ J)) * sigma2)
        except np.linalg.LinAlgError:
            return None
        p = 2 * stats.t.sf(np.abs(s.x / se), n - 2)
        loglik = -n / 2 * (np.log(2 * np.pi) + np.log(rss / n) + 1)
        tau = -LN2 / s.x[1]
    return {"b": s.x[0], "a": s.x[1], "tau": tau, "p_b": p[0], "p_a": p[1], "n": n,
            "AIC": 6 - 2 * loglik, "BIC": 3 * np.log(n) - 2 * loglik}


def individual_fits(w):
    """Model 1 for each participant."""
    rows = [{"ID": i, **(fit_exponential(g.HR, g.SDRR) or {})} for i, g in w.groupby("ID")]
    return pd.DataFrame(rows)


def correlate(x, y, kind="pearson"):
    """r and p over the participants with both values, as Hmisc::rcorr (t test, on ranks for Spearman)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    if ok.sum() < 3:
        return np.nan, np.nan, int(ok.sum())
    r = (stats.pearsonr if kind == "pearson" else stats.spearmanr)(x[ok], y[ok])
    return float(r[0]), float(r[1]), int(ok.sum())


def partial_correlation(x, y, z):
    """Pearson r of x and y given z, and its p (t test, n - 3 degrees of freedom). Not in the paper:
    the notebook uses it to describe the part of body weight, and it decides no outcome."""
    xy, xz, yz = correlate(x, y)[0], correlate(x, z)[0], correlate(y, z)[0]
    r = (xy - xz * yz) / np.sqrt((1 - xz ** 2) * (1 - yz ** 2))
    df = len(x) - 3
    return float(r), float(2 * stats.t.sf(abs(r) * np.sqrt(df / (1 - r ** 2)), df))


# Sensitivity analysis (detrending_local_pol.R, sensibility.R) ------------------------------------------------

def local_trend(t, y, order, width):
    """Local polynomial estimate at each beat, with the code's one-sided windows at the edges."""
    n, half = len(y), (width - 1) // 2

    def at(ts, ys, t0):
        """Value at t0 of the least squares polynomial of each row."""
        if order == 0:
            return ys.mean(axis=1)
        s = ts - t0[:, None]
        scale = np.abs(s).max(axis=1, keepdims=True)
        s = s / scale
        power = [np.ones_like(s), s, s * s][:order + 1]
        A = np.stack([[np.einsum("ij,ij->i", p, q) for q in power] for p in power]).transpose(2, 0, 1)
        r = np.stack([np.einsum("ij,ij->i", p, ys) for p in power], axis=1)
        return np.linalg.solve(A, r[..., None])[:, 0, 0]

    view = np.lib.stride_tricks.sliding_window_view
    out = np.empty(n)
    out[half:n - half] = at(view(t, width), view(y, width), t[half:n - half])
    for i in range(1, half + 1):
        out[i - 1] = at(t[None, :half + i], y[None, :half + i], t[[i - 1]])[0]
        out[n - i] = at(t[None, n - half - i - 1:], y[None, n - half - i - 1:], t[[n - i]])[0]
    return out


def sensitivity_fits(d, order, width, block, origin="code"):
    """Individual fits of model 1 for one order and window size.

    `origin="code"`: SDRR windows are cut at multiples of `width` of the row number in the code's long
    table (rleid(.I %/% w)), in which this order and size are the block numbered `block`, so a
    participant's first window can be short. `origin="first"`: windows start at the first beat, as
    the Methods write them (Heart rate variability).
    """
    rows = []
    row0 = block * len(d)
    for i, g in d.groupby("ID", sort=False):
        n = len(g)
        rr_d = g.RR.values - local_trend(g.time.values, g.RR.values, order, width)
        number = np.arange(row0 + 1, row0 + n + 1) if origin == "code" else np.arange(n)
        row0 += n
        cut = number // width
        cut = cut - cut[0]
        count = np.bincount(cut)
        first = np.concatenate([[0], np.cumsum(count)[:-1]])
        mean = np.bincount(cut, rr_d) / count
        with np.errstate(all="ignore"):
            sd = np.sqrt(np.bincount(cut, (rr_d - mean[cut]) ** 2) / (count - 1))
        hr = np.bincount(cut, g.HR.values) / count
        keep = g.test.values[first] != "recovery"
        fit = fit_exponential(hr[keep], sd[keep], start=(1000, -0.05), bounds=((1, -2), (10000, 0)))
        rows.append({"ID": i, "order": order, "width": width, "origin": origin, **(fit or {})})
    return rows


# The whole main analysis ----------------------------------------------------------------------------------------

def analyse(beats, info):
    """Clean, detrend, cut windows and fit, for a series with no blank RR. Returns a dict of tables."""
    kept, log = clean(beats)
    kept = add_sequence(kept)
    fit = fitness(kept, beats, info)
    detrended, ode = detrend(kept)
    w = windows(detrended, fit.set_index("ID").VO2max_code)
    fits = {"pre-effort and effort": individual_fits(w[w.test != "recovery"]), "all windows": individual_fits(w)}
    return {"kept": kept, "log": log, "fitness": fit, "detrended": detrended, "ode": ode, "windows": w, "fits": fits}


def pooled_models(w):
    """Models 1 to 3 (mean HR, power, work intensity) on all windows and on effort windows."""
    rows = []
    for part, sub in (("all windows", w), ("effort only", w[w.test == "test"])):
        for k, x in enumerate(("HR", "power", "intensity"), 1):
            rows.append({"fit on": part, "model": k, "x": x, **fit_exponential(sub[x], sub.SDRR)})
    return pd.DataFrame(rows)
