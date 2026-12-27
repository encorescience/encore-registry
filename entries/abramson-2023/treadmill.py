"""Loading and measures for DRYAD:ngf1vhhxp (Kraus et al. 2013 treadmill sessions), after Abramson et al. (2023).

Two procedures are implemented.

* The text procedure (`features`, `readings`): the paper's Methods, with the claims file's criterion
  "cells-analysed" for every parameter. 100 ms bins from treadmill start to 5 s after its stop (Methods,
  paragraphs 2 and 10), onset after at least 1 s of silence (Methods, paragraph 2), at least 10 valid runs
  and 0.5 Hz (Results, paragraph 4).
* The code procedure (`code_table`, `code_valid`): a port of NeuronFiringTimeVsDistance.m and AnalyzePopulation.m
  of https://github.com/derdikman/Abramson_code at commit CODE_COMMIT, including the behaviour the text does not
  describe.

Details the text leaves open and the code settles, taken from NeuronFiringTimeVsDistance.m: a spike at time t
falls in bin round(t / width) (bins are centred on multiples of the width, so the first is half as wide); the
runs are those of the `treadmill` table; the tuning curves of three speed groups are smoothed twice with
MATLAB's smoothdata "gaussian", the second time with a window of 100 bins.
A run without a spike counts as a peak rate of 0 in the mean of the runs' peaks (reading 1a), a choice of this
attempt: the text does not say. The notebook shows that leaving such runs out changes nothing.
The first of the two smoothings has MATLAB's automatic window, whose rule is not documented exactly. It is left
out (`first=1`), as the second, 100 bins wide, dominates it; the notebook shows what first windows of 10 and 50
bins would change.
"""
import functools
import io
import json
import os
import time
import urllib.request

import numpy as np
import xlrd
from scipy import signal, stats
from scipy.io import loadmat

DATASET, VERSION = "ngf1vhhxp", "288013"       # DRYAD:ngf1vhhxp, version id in Dryad's API
# Where the registry stages the files of a Dryad version for every run (docs/archives/dryad.md, "Staged, not streamed").
ROOT = os.path.join(os.sep, "tmp", "dryad", DATASET, VERSION)
FILES_URL = f"https://datadryad.org/api/v2/versions/{VERSION}/files"
CODE_COMMIT = "943dead3e093eea9c105ae83cebdd94b9011268c"
EARLIER_COMMIT = "a70d30fe86da125afe6530bc3950cba50f3f8fe3"      # the commit before it, with another smoothing

# Sessions in the order of RunAllSessionsTimeVsDistance.m: 1 to 9 fixed distance, 10 to 18 fixed time.
PAPER_SESSIONS = [
    "bk26-0323", "bk26-0326", "bk26-0401", "bk33-0723", "bk35-0827", "bk41-0317", "bk41-0406", "bk49-0217",
    "bk49-0222", "bk35-0831", "bk35-0902", "bk41-0325", "bk41-0331", "bk45-0803", "bk45-0812", "bk45-0826",
    "bk49-0210", "bk49-0214"]
MIN_RUNS, MIN_PEAK, MIN_SILENCE = 10, 0.5, 1.0   # Results, paragraph 4; Methods, paragraph 2
EXTRA = 5.0                                      # s after treadmill stop (Methods, paragraph 10)
MAX_RATE, MIN_MEAN_TIME = 15.0, 1.0              # AnalyzePopulation.m only (reading 3a)


def available():
    return [s for s in PAPER_SESSIONS if os.path.exists(f"{ROOT}/{s}.mat")]


def load_session(name):
    """Spike times and the treadmill tables of one session, with the tracking used by the data checks."""
    x = loadmat(f"{ROOT}/{name}.mat", squeeze_me=True, struct_as_record=False)[name.replace("-", "_")]
    st = x.session.settings.treadmill
    return dict(
        name=name, rat=name[:4], tbeg=float(x.tbeg), tend=float(x.tend),
        spikes=[np.atleast_1d(np.asarray(u.timestamps, float)) for u in x.neurons],
        units=[str(u.name) for u in x.neurons],
        treadmill=np.asarray(x.treadmill, float), alltreadmill=np.asarray(x.alltreadmill, float),
        path=np.asarray(x.path, float), pxpercm=float(x.pxpercm),
        fixed=str(st.fixed), set_times=np.atleast_1d(st.times).astype(float),
        set_distances=np.atleast_1d(st.distances).astype(float), set_speeds=np.atleast_1d(st.speeds).astype(float),
        comment=str(x.session.comment))


def session_type(s):
    """NeuronFiringTimeVsDistance.m: fixed distance when run durations differ by more than 1 s."""
    d = s["treadmill"][:, 1] - s["treadmill"][:, 0]
    return "distance" if d.max() - d.min() > 1 else "time"


def mround(x):
    """MATLAB's round for non-negative numbers."""
    return np.floor(np.asarray(x) + 0.5).astype(int)


# ---------------------------------------------------------------- tuning curves of the three speed groups

def gauss_smooth(a, window=100):
    """MATLAB smoothdata(a, "gaussian", window): sigma = window / 5, truncated window, renormalised at the ends."""
    before, after = (window // 2, window // 2 - 1) if window % 2 == 0 else (window // 2, window // 2)
    x = np.arange(-after, before + 1)            # kernel index = output index - input index
    k = np.exp(-0.5 * (x / (window / 5)) ** 2)
    n = a.shape[-1]
    full = signal.fftconvolve(a, k[None, :], axes=-1)[:, after:after + n]
    norm = np.convolve(np.ones(n), k)[after:after + n]
    return np.maximum(full, 0) / norm


def speed_groups(speed):
    """Run indices of the three speed groups, as NeuronFiringTimeVsDistance.m cuts them (they can share a run)."""
    order, n = np.argsort(speed, kind="stable"), len(speed)
    return [order[mround(1 + u / 3 * n) - 1:mround((u + 1) * n / 3)] for u in range(3)]


def group_curves(times, speed, width, window=100, first=1):
    """Smoothed rate by time and by distance for the three speed groups."""
    n_time, n_dist, dist_width = mround(50 / width), mround(1500 / (width * 20)), width * 20
    ct, cd = np.zeros((3, n_time)), np.zeros((3, n_dist))
    for u, group in enumerate(speed_groups(speed)):
        for r in group:
            ct[u] += np.bincount(mround(times[r] / width), minlength=n_time)[:n_time]
            cd[u] += np.bincount(mround(times[r] * speed[r] / dist_width), minlength=n_dist)[:n_dist]
    f = 3 / len(speed) / width
    ct, cd = ct * f, cd * f
    if first > 1:
        ct, cd = gauss_smooth(ct, first), gauss_smooth(cd, first)
    return gauss_smooth(ct, window), gauss_smooth(cd, window)


def curve_peaks(curves):
    """The first two peaks of each group: at least 0.5 Hz, at least 3 bins wide (findpeaks in the code)."""
    out = []
    for c in curves:
        c = c.copy()
        c[0] = 0
        p, _ = signal.find_peaks(c, height=MIN_PEAK, width=3, distance=2)
        out.append(p[:2] + 1)                    # MATLAB indices
    return out


def peak_reject(ct, cd, stype, width, duration, speed):
    """The code's rule on where the tuning curves peak. Returns (number of peaks, rejected)."""
    peaks = curve_peaks(cd if stype == "distance" else ct)
    n = max(len(p) for p in peaks)
    if n == 0:
        return 0, False
    loc = min(p[n - 1] for p in peaks if len(p) >= n)
    if stype == "distance":
        return n, bool(loc * width * 20 > mround((duration * speed).min() + 40))
    return n, bool(loc * width > mround(duration.min() + 1))


# ---------------------------------------------------------------- onset and per-cell statistics

def bin_of(t, width, centred=True):
    """Bin of each time (from 0): centred on multiples of the width, as in the code, or cut from 0."""
    return mround(t / width) if centred else np.floor(t / width).astype(int)


def run_onset(t, width, code_window=False, centred=True):
    """(peak bin, onset time) of one run's spikes; None without spikes or when the peak is in the first bin.
    With code_window the walk back starts, as in the code, from the last spike before one and a half bins after
    the peak bin; otherwise from the last spike in the peak bin."""
    if len(t) == 0:
        return None
    b = bin_of(t, width, centred)
    peak = int(np.argmax(np.bincount(b)))
    if peak == 0:
        return None
    last = (np.searchsorted(t, (peak + 2) * width) if code_window else np.searchsorted(b, peak, "right")) - 1
    gaps = np.flatnonzero(np.diff(t[:last + 1]) >= MIN_SILENCE)
    return peak, t[gaps[-1] + 1] if len(gaps) else t[0]


def gesd_keep(x, alpha=0.05):
    """MATLAB ~isoutlier(x, "gesd"): generalized ESD test for up to ceil(10%) outliers. The values flagged are all
    those beyond the limits (mean and critical deviation) of the last significant step, which can be more than the
    number of steps. This is inferred from the authors' table, whose slopes it gives in every cell; the notebook
    shows it beside `gesd_capped`, which flags only the values taken out in the steps."""
    return _gesd(x, alpha)[0]


def gesd_capped(x, alpha=0.05):
    """The same test, flagging only the values removed up to the last significant step."""
    return _gesd(x, alpha)[1]


def _gesd(x, alpha):
    x = np.asarray(x, float)
    n, left, order = len(x), np.ones(len(x), bool), []
    keep, capped = left.copy(), left.copy()
    for i in range(1, int(np.ceil(0.1 * n)) + 1):
        idx = np.flatnonzero(left)
        mean, sd = x[idx].mean(), x[idx].std(ddof=1)
        if not sd > 0:
            break
        dev = np.abs(x[idx] - mean)
        j = idx[np.argmax(dev)]
        order.append(j)
        t = stats.t.ppf(1 - alpha / (2 * (n - i + 1)), n - i - 1)
        limit = (n - i) * t / np.sqrt((n - i - 1 + t * t) * (n - i + 1)) * sd
        if dev.max() > limit:
            keep = np.abs(x - mean) <= limit
            capped[order] = False
        left[j] = False
    return keep, capped


def linfit(x, y):
    """Slope, intercept, R2 and p of the regression of y on x (the F-test of a one-variable regression)."""
    n, dx, dy = len(x), x - x.mean(), y - y.mean()
    sxx, syy, sxy = dx @ dx, dy @ dy, dx @ dy
    if n < 3 or sxx <= 0 or syy <= 0:
        return np.nan, np.nan, np.nan, np.nan
    r2 = min(sxy ** 2 / (sxx * syy), 1.0)
    p = stats.f.sf(r2 * (n - 2) / (1 - r2), 1, n - 2) if r2 < 1 else 0.0
    return sxy / sxx, y.mean() - sxy / sxx * x.mean(), r2, p


def cell_stats(t, v):
    """The quantities of Equations 1 to 4 for onset times t (s) and speeds v (cm/s) of a cell's valid runs."""
    s = t * v
    out = dict(n=len(t), mean_t=t.mean(), mean_s=s.mean())
    B, A = ((t - t.mean()) ** 2).sum(), (((s - s.mean()) / v) ** 2).sum()
    A_mult, A_print = (((s - s.mean()) * v) ** 2).sum(), (v * (s - s.mean()) ** 2).sum()
    out["celltype"] = (A - B) / (A + B) if A + B > 0 else np.nan             # Equation 3, reading (a)
    out["celltype_mult"] = (A_mult - B) / (A_mult + B) if A_mult + B > 0 else np.nan    # reading (b)
    out["celltype_print"] = (A_print - B) / (A_print + B) if A_print + B > 0 else np.nan   # (b), speed outside the square
    m, _, _, p_sv = linfit(v, s)
    k, _, _, p_tv = linfit(1 / v, t)
    out.update(ratio_time=m / t.mean(), ratio_dist=k / s.mean(), p_sv=p_sv, p_tv=p_tv)
    o = gesd_keep(s)
    out.update(ratio_time_gesd=linfit(v[o], s[o])[0] / t.mean(), ratio_dist_gesd=linfit(1 / v[o], t[o])[0] / s.mean(),
               n_outliers=int((~o).sum()))
    return out


def features(s, width=0.1, truncate=None, window=100, first=1, centred=True):
    """One row per cell with everything the readings of the text procedure need.
    truncate=16 gives the shuffle's setting: the first 16 s of each run and nothing after treadmill stop."""
    T, stype = s["treadmill"], session_type(s)
    start, dur, speed = T[:, 0], T[:, 1] - T[:, 0], T[:, 2]
    end = dur + EXTRA if truncate is None else np.minimum(dur, truncate)
    shortest = dur.min() if truncate is None else min(dur.min(), truncate)
    rows = []
    for c, sp in enumerate(s["spikes"]):
        lo, hi = np.searchsorted(sp, start), np.searchsorted(sp, start + end)
        times = [sp[a:b] - t0 for a, b, t0 in zip(lo, hi, start)]
        row = dict(session=s["name"], rat=s["rat"], stype=stype, cell=c, runs=len(T))
        ct, cd = group_curves(times, speed, width, window, first)
        row["max_rate"] = ct.max()                                       # Hz, time curves
        row["max_curve"] = max(ct.max(), cd.max())                       # reading 1b
        row["n_curve_peaks"], row["curve_reject"] = peak_reject(ct, cd, stype, width, dur, speed)
        mean_rate = np.bincount(np.concatenate([bin_of(t, width, centred) for t in times]).astype(int), minlength=1)
        row["mean_peak_ok"] = bool(mean_rate.sum() and np.argmax(mean_rate) * width <= shortest)     # reading 2a
        peak_rates = [np.bincount(mround(t / width)).max() / width if len(t) else 0.0 for t in times]
        row["mean_peak_rate"] = float(np.mean(peak_rates))               # reading 1a, silent runs count as 0
        # average rate: to the run's last spike (Spk.Avg), and over the whole analysed period
        avg = [len(t) / ((mround(t[-1] / width) + 1) * width) if len(t) else 0.0 for t in times]
        row["avg_rate"], row["avg_rate_last"] = float(np.mean(avg)), avg[-1]
        row["avg_rate_period"] = float(np.mean([len(t) / e for t, e in zip(times, end)]))
        res = [run_onset(t, width, centred=centred) for t in times]
        for tag, ok in (("", [r is not None for r in res]),
                        ("_on", [r is not None and r[0] * width <= d for r, d in zip(res, dur)])):   # reading 2c
            ok = np.array(ok)
            row["valid" + tag] = int(ok.sum())
            if ok.sum() >= MIN_RUNS:
                on = np.array([r[1] for r, k in zip(res, ok) if k])
                pk = np.array([(r[0] + 1) * width for r, k in zip(res, ok) if k])   # MATLAB index x width
                row.update({f"onset{tag}_{k}": x for k, x in cell_stats(on, speed[ok]).items()})
                row.update({f"peak{tag}_{k}": x for k, x in cell_stats(pk, speed[ok]).items()})
        rows.append(row)
    return rows


READINGS = [(r1, r2, r3) for r1 in "ab" for r2 in "abc" for r3 in "ab"]


def readings(F, r1, r2, r3, on="onset"):
    """Apply one combination of the readings of cells-analysed to a table from `features` (as a DataFrame).
    Returns the kept cells with columns n, mean_t, celltype, ratio_time, ..., for onset or peak."""
    tag = "_on" if r2 == "c" else ""
    keep = F["valid" + tag] >= MIN_RUNS
    keep &= (F["mean_peak_rate"] >= MIN_PEAK) if r1 == "a" else (F["max_curve"] > MIN_PEAK)
    if r2 == "a":
        keep &= F["mean_peak_ok"]
    elif r2 == "b":
        keep &= (F["n_curve_peaks"] > 0) & ~F["curve_reject"]
    if r3 == "a":
        keep &= (F[f"{on}{tag}_mean_t"] > MIN_MEAN_TIME) & (F["max_rate"] < MAX_RATE)
    base = ["session", "rat", "stype", "cell", "runs", "max_rate", "avg_rate", "avg_rate_last", "avg_rate_period"]
    pre = f"{on}{tag}_"
    cols = [c for c in F.columns if c.startswith(pre) and not (tag == "" and c.startswith(f"{on}_on_"))]
    return F.loc[keep, base + cols].rename(columns={c: c[len(pre):] for c in cols}).reset_index(drop=True)


# ---------------------------------------------------------------- classification and tests

def classify(C, metric, thr=0.5, gesd=False, printed=False, rounded=False):
    """Boolean (time, distance) arrays for a metric: "celltype", "celltype_mult", "celltype_print", "fit" or "pvalue"."""
    if metric.startswith("celltype"):
        return (C[metric] > 0).to_numpy(), (C[metric] < 0).to_numpy()
    if metric == "fit":
        g = "_gesd" if gesd else ""
        rt, rd = C["ratio_time" + g], C["ratio_dist" + g]
        t, d = (rt > thr).to_numpy(), (rd > thr).to_numpy()
        if thr == 0.75:                           # the code's upper limit, 2 x ratio - 1 < 100
            t, d = t & (rt < 50.5).to_numpy(), d & (rd < 50.5).to_numpy()
    else:
        ps, pt = C["p_sv"], C["p_tv"]
        if rounded:
            ps, pt = mround(ps * 100) / 100, mround(pt * 100) / 100
        s_dep, t_dep = np.asarray(ps < 0.05), np.asarray(pt < 0.05)
        if printed:                               # Methods as printed; both significant counts in both
            return t_dep, s_dep
        t, d = s_dep & ~t_dep, t_dep & ~s_dep
    return (d, t) if printed else (t, d)


def table(C, time, dist):
    """2 x 2 counts: rows fixed distance, fixed time; columns distance cells, time cells."""
    fd = (C["stype"] == "distance").to_numpy()
    return np.array([[(dist & fd).sum(), (time & fd).sum()], [(dist & ~fd).sum(), (time & ~fd).sum()]])


def chi2(tab):
    """Pearson's chi-square of a 2 x 2 table without continuity correction."""
    tab = np.asarray(tab, float)
    if (tab.sum(0) == 0).any() or (tab.sum(1) == 0).any():
        return np.nan, np.nan
    e = tab.sum(1, keepdims=True) * tab.sum(0, keepdims=True) / tab.sum()
    x = ((tab - e) ** 2 / e).sum()
    return x, stats.chi2.sf(x, 1)


def chi2_ref(dist, time, p_dist):
    """One animal's two counts against reference proportions, 1 degree of freedom."""
    n = dist + time
    x = (dist - n * p_dist) ** 2 / (n * p_dist) + (time - n * (1 - p_dist)) ** 2 / (n * (1 - p_dist))
    return x, stats.chi2.sf(x, 1)


def association(tab):
    """Outcome rule of figs1-fit-metric for a 2 x 2 table."""
    x, p = chi2(tab)
    (dd, dt), (td, tt) = tab
    if p < 0.001 and dd > dt and tt > td:
        return "reproduced"
    if p < 0.05 and dd / (dd + dt) > td / (td + tt):
        return "partially_reproduced"
    return "not_reproduced"


def kstest2(a, b):
    """MATLAB kstest2: two-sample distance and its asymptotic p."""
    a, b = np.sort(a), np.sort(b)
    g = np.concatenate([a, b])
    d = np.abs(np.searchsorted(a, g, "right") / len(a) - np.searchsorted(b, g, "right") / len(b)).max()
    n = len(a) * len(b) / (len(a) + len(b))
    lam = (np.sqrt(n) + 0.12 + 0.11 / np.sqrt(n)) * d
    j = np.arange(1, 102)
    return d, float(np.clip(2 * ((-1.0) ** (j - 1) * np.exp(-2 * lam ** 2 * j ** 2)).sum(), 0, 1))


def hist10(x):
    """MATLAB histcounts(x, 10) as fractions: ten equal bins from a round left edge, of a rounded width."""
    lo, hi = x.min(), x.max()
    raw = (hi - lo) / 10
    p10 = 10 ** np.floor(np.log10(raw))
    w = p10 * np.floor(raw / p10)
    left = min(w * np.floor(lo / w), lo)
    ll, ul = (hi - left) / 10, (hi - left) / 9
    q = 10 ** np.floor(np.log10(ul - ll))
    edges = left + np.arange(11) * q * np.ceil(ll / q)
    return np.histogram(x, edges)[0] / len(x)


def dryad_files():
    """Name and SHA-256 of each file Dryad lists for the pinned version (public metadata)."""
    req = urllib.request.Request(FILES_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return {f["path"]: f["digest"] for f in json.load(r)["_embedded"]["stash:files"]}


def results_summary():
    """ResultsSummary.xls of the dataset: {analysis: {metric: 2 x 2 counts as `table` gives them}}."""
    sheet = xlrd.open_workbook(os.path.join(ROOT, "ResultsSummary.xls")).sheet_by_index(0)
    out = {}
    for r in range(3, sheet.nrows):
        v = sheet.row_values(r)
        out[v[0]] = {m: np.array([[v[i + 2], v[i + 1]], [v[i + 4], v[i + 3]]]).astype(int)
                     for m, i in (("celltype", 0), ("fit", 4), ("pvalue", 8))}
    return out


def results_summary_text():
    """Every text cell of ResultsSummary.xls, all sheets."""
    book = xlrd.open_workbook(os.path.join(ROOT, "ResultsSummary.xls"))
    return [str(c.value) for sheet in book.sheets() for r in range(sheet.nrows) for c in sheet.row(r)
            if c.ctype == xlrd.XL_CELL_TEXT and str(c.value).strip()]


def dataset_readme():
    """The dataset's README.md."""
    with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
        return f.read()


# ---------------------------------------------------------------- tests over sessions

def roc(C):
    """Threshold sweep of ROC.m: thresholds, true and false positive rates (cells with CellType below it)."""
    ct, fd = C["celltype"].to_numpy(), (C["stype"] == "distance").to_numpy()
    thr = np.round(np.arange(1, -1.005, -0.01), 2)
    return thr, np.array([(ct[fd] < x).mean() for x in thr]), np.array([(ct[~fd] < x).mean() for x in thr])


def tdi_shuffle(stype, session, classes, rng, by, n=1000):
    """Actual and shuffled TDI = (distance - time) / (distance + time), per metric and session type.
    by="session" permutes the types of the sessions (reading 1a), by="cell" the type labels of cells (1b).
    Returns {(metric, type): (actual, two-sided p, one-sided p, shuffled values)}; two-sided counts shuffles at
    least as far from the shuffles' mean."""
    fd = np.asarray(stype) == "distance"
    names, idx = np.unique(np.asarray(session), return_inverse=True)
    types = np.array([fd[idx == i][0] for i in range(len(names))])
    lab = np.array([rng.permutation(types)[idx] if by == "session" else rng.permutation(fd) for _ in range(n)])
    out = {}
    for m, (t, d) in classes.items():
        w, b = d.astype(int) - t.astype(int), d.astype(int) + t.astype(int)
        for k, act_on, L, sign in (("distance", fd, lab, 1), ("time", ~fd, ~lab, -1)):
            act, q = w[act_on].sum() / b[act_on].sum(), (L @ w) / (L @ b)
            far = np.abs(q - q.mean()) >= abs(act - q.mean()) - 1e-12
            out[m, k] = act, far.mean(), (sign * q >= sign * act - 1e-12).mean(), q
    return out


# ---------------------------------------------------------------- the authors' scripts and their published table

@functools.lru_cache(maxsize=None)
def repository_file(name, commit=CODE_COMMIT):
    """The bytes of a file of the authors' repository at a commit, from GitHub's raw host or, when that answers 503,
    from its API."""
    path = name.replace("+", "%2B")
    routes = [(f"https://raw.githubusercontent.com/derdikman/Abramson_code/{commit}/{path}", {}),
              (f"https://api.github.com/repos/derdikman/Abramson_code/contents/{path}?ref={commit}",
               {"Accept": "application/vnd.github.raw+json"})]
    for wait in (1, 3, 10, 30, 60, 0):
        for url, headers in routes:
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
                    return r.read()
            except OSError as e:
                error = e
        time.sleep(wait)
    raise error


@functools.lru_cache(maxsize=None)
def published(name):
    """A results table (R) of the authors' repository: a row per cell, columns as AnalyzeAllData.m writes them."""
    return loadmat(io.BytesIO(repository_file(name)))["R"]


def code_table(s, number, width=0.2, extra=EXTRA, max_time=40.0, peak=False, overwrite=True):
    """Port of NeuronFiringTimeVsDistance.m: the rows of R for one session (columns 1 to 32 of the published table).
    `overwrite` keeps the script's reuse of MaxTimeToAnalyze: once a cell has passed the first test, the limit on
    the analysed part of every later cell's runs is the duration of the session's last run plus the extra time."""
    T, stype = s["treadmill"], session_type(s)
    start, dur, v = T[:, 0], T[:, 1] - T[:, 0], T[:, 2]
    n, limit, rows = len(T), max_time, np.zeros((len(s["spikes"]), 32))
    for c, sp in enumerate(s["spikes"]):
        row = rows[c]
        row[0], row[1] = number, c + 1
        end = np.minimum(limit, dur) + extra
        times = [sp[a:b] - t0 for a, b, t0 in zip(np.searchsorted(sp, start), np.searchsorted(sp, start + end), start)]
        times = [t if len(t) else np.array([0.1]) for t in times]        # the artificial spike
        ct, cd = group_curves(times, v, width)
        npk, reject = peak_reject(ct, cd, stype, width, dur, v)
        row[2] = n
        if not (ct.max() > MIN_PEAK or cd.max() > MIN_PEAK):
            row[2] = 0
            continue
        if overwrite:
            limit = dur[-1] + extra
        res = [run_onset(t, width, True) for t in times]
        ok = np.array([r is not None for r in res])
        if npk == 0 or reject:
            ok[:] = False
        row[3] = ok.sum() / n
        if ok.sum() < MIN_RUNS:
            continue
        on = np.array([(r[0] + 1) * width if peak else r[1] for r, k in zip(res, ok) if k])
        pos = np.array([r[0] + 1 if peak else mround(r[1] / width + 1) for r, k in zip(res, ok) if k])
        V, S, idx = v[ok], on * v[ok], np.flatnonzero(ok) + 1.0
        o = gesd_keep(S)
        fs, ft = linfit(V[o], S[o]), linfit(1 / V[o], on[o])
        resid = np.abs(fs[0] * V + fs[1] - pos * V)
        _, _, r2e, pe = linfit(resid, idx)
        row[6], row[7], row[9], row[11] = fs[0], ft[0], on.mean(), S.mean()
        row[15], row[21] = [mround(linfit(a, b)[3] * 100) / 100 for a, b in ((V, S), (1 / V, on))]
        row[19] = (((S - S.mean()) / V) ** 2).sum()
        row[23] = ((on - on.mean()) ** 2).sum()
        row[27], row[28] = mround(r2e * 100) / 100, mround(pe * 100) / 100
        row[29:32] = ct.max(1)
    return rows


def code_valid(R, cols=slice(27, 30)):
    """AnalyzePopulation.m's filter. Its columns 28 to 30 (MATLAB) hold two residual statistics and one peak rate."""
    top = R[:, cols].max(1)
    return (R[:, 3] > 0.1) & (top > MIN_PEAK) & (top < MAX_RATE) & (R[:, 9] > MIN_MEAN_TIME)


def code_classes(R):
    """(time, distance) by the three metrics, as AnalyzePopulation.m has them."""
    with np.errstate(divide="ignore", invalid="ignore"):
        ct = (R[:, 19] - R[:, 23]) / (R[:, 19] + R[:, 23])
        ft, fd = 2 * R[:, 6] / R[:, 9] - 1, 2 * R[:, 7] / R[:, 11] - 1
    ps, pt = R[:, 15], R[:, 21]
    return {"celltype": (ct > 0, ct <= 0), "fit": ((ft > .5) & (ft < 100), (fd > .5) & (fd < 100)),
            "pvalue": ((ps < .05) & (pt >= .05), (ps >= .05) & (pt < .05))}
