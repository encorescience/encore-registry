"""Loading and measures for Belal et al. (2026) on DANDI:001832.

Every method here is a port of the paper's analysis code, github.com/vernonclarke/analysis_Belal2026
at commit ff4ef821be97fed85f690779911ce33df5163451 ("the code" below). The claims file
(claims/belal-2026.yaml) names the code as the source of each measure; the R function each
Python function ports is given in its docstring, with the file it is in.

Data are streamed: each NWB file is read from the archive into memory (it is at most 35 MB) and
reduced at once to averaged traces. Nothing is written to disk.
"""
import io
import json
import zlib

import h5py
import numpy as np
import requests
from scipy import signal, stats
from scipy.optimize import least_squares, brentq

DANDISET = "001832"
VERSION = "0.260611.2102"
API = "https://api.dandiarchive.org/api"
PAPER_KEY = "belal-2026"

_session = requests.Session()


def seed_for(claim_id, offset=0):
    """The claim's seed (protocol, Author step 3): crc32 of "<paper key>/<claim id>"."""
    return zlib.crc32(f"{PAPER_KEY}/{claim_id}".encode()) + offset


# ---------------------------------------------------------------- archive access

def list_assets():
    """All assets of the pinned version, as a dict path -> asset record."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = {}
    while url:
        r = _session.get(url, timeout=120)
        r.raise_for_status()
        j = r.json()
        for a in j["results"]:
            out[a["path"]] = a
        url = j["next"]
    return out


def asset_url(asset):
    return f"{API}/assets/{asset['asset_id']}/download/"


def read_json_asset(asset):
    r = _session.get(asset_url(asset), timeout=300)
    r.raise_for_status()
    return r.json()


def open_h5(asset):
    """The NWB file held in memory (streamed, not saved to disk)."""
    r = _session.get(asset_url(asset), timeout=600)
    r.raise_for_status()
    return h5py.File(io.BytesIO(r.content), "r")


def figure_files(description, key, prefix=None):
    """DANDI paths that FigureMappings in dataset_description.json lists for a figure, as the
    code's "data processing from downloaded dandiset" scripts read them. `prefix` keeps rows
    whose original_path starts with it (Figure 3 holds both 'Figure 3/' and 'Figure 3B/')."""
    rows = description["FigureMappings"][key]
    return [r["dandi_path"] for r in rows
            if r["dandi_path"].endswith("_icephys.nwb")
            and (prefix is None or r["original_path"].startswith(prefix))]


# ---------------------------------------------------------------- icephys loading

def _r_index(v):
    """An R index computed as a double, as R uses it: truncated toward zero, 1-based."""
    return int(np.trunc(v + 1e-9))


def load_icephys(asset):
    """Metadata and level averages of one recording.

    Port of load_nwb_averages (R functions/ABF2NWB_functions.R): sweeps of each level of
    processing/icephys/level_column_mapping are cropped from (stimulation_time - baseline) to
    the end, each is baseline-subtracted (mean of its first `baseline` ms) and they are averaged.
    Traces are converted from amperes to pA. The cropped average starts `baseline` ms before
    the stimulus, so the stimulus is at 100 ms in every average.
    """
    with open_h5(asset) as h:
        pm = h["processing/icephys"]
        base = float(pm["baseline_duration/data"][0])
        stim = float(pm["stimulation_time/data"][0])
        si = float(pm["samplingIntervalInSec/data"][0])
        mapping = json.loads("".join(chr(int(c)) for c in pm["level_column_mapping/data"][:]))
        keys = sorted(h["acquisition"].keys(), key=int)
        traces = np.column_stack([h["acquisition"][k]["data"][:] for k in keys]) * 1e12
        s0 = h["acquisition"][keys[0]]
        meta = dict(
            genotype=h["general/subject/genotype"][()].decode(),
            subject_description=h["general/subject/description"][()].decode(),
            session_description=h["session_description"][()].decode(),
            age=h["general/subject/age"][()].decode() if "age" in h["general/subject"] else None,
            rate=float(s0["starting_time"].attrs["rate"]),
            unit=s0["data"].attrs["unit"],
            stimulation_time=stim, baseline=base, sampling_interval=si,
            n_sweeps=len(keys), n_samples=traces.shape[0], levels=mapping,
            stimulus_description=s0.attrs.get("stimulus_description", ""),
        )
    dt = si * 1000
    i1 = max(_r_index((stim - base) / dt) - 1, 0)
    i2 = _r_index(base / dt)
    avgs = {}
    for level, cols in mapping.items():
        sub = traces[i1:, cols]
        sub = sub - sub[:i2].mean(axis=0)
        avgs[level] = sub.mean(axis=1)
    meta["dt"] = dt
    return meta, avgs


# ---------------------------------------------------------------- peak and charge

def sign_fun(y, k=5):
    """Port of sign_fun(direction_method='smooth'): sign of the larger extreme of a k-point
    running mean."""
    sm = np.convolve(y, np.ones(k) / k, mode="valid")
    return 1 if abs(sm.max()) > abs(sm.min()) else -1


def moving_avg_peak(y, n=5):
    """Port of moving_avg: the extreme of a centred running mean with floor(n/2) samples each
    side (shrinking at the ends), in the direction sign_fun gives."""
    s = sign_fun(y)
    y = y * s
    h = n // 2
    c = np.concatenate([[0.0], np.cumsum(y)])
    idx = np.arange(len(y))
    lo = np.maximum(idx - h, 0)
    hi = np.minimum(idx + h, len(y) - 1) + 1
    return float(((c[hi] - c[lo]) / (hi - lo)).max() * s)


def peak_fun(y, dt=0.1, stimulation_time=100, baseline=100, smooth=5):
    """Port of peak.fun (R functions/nNLS functions.R): crop from stimulation_time - baseline,
    subtract the mean of the first baseline ms, take moving_avg with n = smooth samples."""
    i1 = max(_r_index((stimulation_time - baseline) / dt) - 1, 0)
    i2 = _r_index(baseline / dt)
    y1 = y[i1:]
    y1 = y1 - y1[:i2].mean()
    return moving_avg_peak(y1, n=smooth)


def charge_transfer(y, x, tmax=None, fc=300, dt=0.1, baseline=100, filter=True):
    """Port of charge_transfer_fun and trap_fun: baseline-subtract (first baseline ms), optional
    causal 2nd-order Butterworth low-pass at fc (signal::filter, as scipy lfilter), trapezoid
    integral from sample baseline/dt to tmax/dt (or the end), in pC (pA ms / 1e3). Signed: an
    inward current gives a negative charge, as in the code."""
    i1 = _r_index(baseline / dt)
    y = y - y[:i1].mean()
    if filter:
        b, a = signal.butter(2, fc / ((1000 / dt) / 2))
        y = signal.lfilter(b, a, y)
    i2 = len(x) if tmax is None else _r_index(tmax / dt)
    xs, ys = x[i1 - 1:i2], y[i1 - 1:i2]
    return float(np.sum(np.diff(xs) * (ys[:-1] + ys[1:]) / 2) / 1e3)


# ---------------------------------------------------------------- product-function fits

def _f_norm(t1, t2):
    return (t1 / (t1 + t2)) ** (t1 / t2) * t2 / (t1 + t2)


def product1(p, x):
    """Port of product1: peak amplitude A, tau1, tau2 (decay), delay."""
    A, t1, t2, d = p
    xa = np.maximum(0.0, x - d)
    return A / _f_norm(t1, t2) * (1 - np.exp(-xa / t1)) * np.exp(-xa / t2)


def product_area(A, t1, t2):
    return abs(A / _f_norm(t1, t2) * t2 ** 2 / (t1 + t2))


def rise_time(t1, t2, interval=(0.2, 0.8)):
    """Port of product_rise_and_decay_percent, rise part: time between interval[0] and
    interval[1] of the peak on the rising phase."""
    f = _f_norm(t1, t2)
    tpk = t1 * np.log((t1 + t2) / t1)
    g = lambda x, p: np.exp(-x / t2) - np.exp(-x * (t1 + t2) / (t1 * t2)) - f * p
    try:
        return abs(brentq(g, 0, tpk, args=(interval[0],)) - brentq(g, 0, tpk, args=(interval[1],)))
    except ValueError:
        return np.nan


def _ests(x, y):
    """Port of ests_fun: peak of a ceiling(1/dx)-sample running mean, 20-80% rise and 80-20%
    decay times."""
    dx = x[1] - x[0]
    k = int(np.ceil(1 / dx))
    sm = np.full(len(y), np.nan)
    sm[k // 2:k // 2 + len(y) - k + 1] = np.convolve(y, np.ones(k) / k, mode="valid")
    ipk = int(np.nanargmax(np.abs(sm)))
    A = sm[ipk]
    s = np.nan_to_num(sm)
    def cross(seg, level):
        return np.where(np.diff(np.sign(seg - level)) != 0)[0]
    r20, r80 = cross(s[:ipk + 1], 0.2 * A), cross(s[:ipk + 1], 0.8 * A)
    d80 = cross(s[ipk:], 0.8 * A) + ipk + 1
    d20 = cross(s[ipk:], 0.2 * A) + ipk + 1
    rise = (np.median(x[r80]) - np.median(x[r20])) if len(r20) and len(r80) else 0.5 * x[ipk]
    if not rise or not np.isfinite(rise):
        rise = 0.5 * x[ipk]
    t20 = np.median(x[d20]) if len(d20) else x[-1]
    t80 = np.median(x[d80]) if len(d80) else x[ipk]
    decay = t20 - t80
    if not np.isfinite(decay) or decay <= 0:
        decay = x[-1] - x[ipk]
    return A, abs(rise), abs(decay)


def fit_psc(y, settings, seed, coarse=10, keep=10):
    """Two- (product2N) or one-component (product1N) fit of an averaged PSC, as analyse_PSC,
    nFIT and FITN do it (R functions/nNLS functions.R) with the settings of the figure's fit
    script (belal_settings.py).

    - The trace is cut at fit_limits + stimulation_time - baseline (analyse_PSC), downsampled,
      baseline-subtracted over the first `baseline` ms, sign-flipped by sign_fun, and fitted from
      sample baseline/dt onward with x = 0 there (FITN).
    - Bounds (FITN): with fast_decay_limit or latency_limit given, every parameter is in
      [0, Inf) except tau2 of the first component <= fast_decay_limit[0], of the second <=
      fast_decay_limit[1] (or [0]), and delays <= latency_limit. Otherwise (check_and_set_bounds)
      amplitude <= round_up(6 * A_est, 10) and tau2 <= round_up(6 * decay_est, 10).
    - Starts (start_optimiser): (0.25 A, 0.25 rise, 0.25 decay, 15) and (A, rise, decay, 15),
      capped at the bounds and multiplied by uniform(0, 1) draws; n starts, the fit with the
      smallest residual standard error is kept; with fast_constraint, fits where the faster-
      decaying component has the slower 20-80% rise are skipped (nFIT).
    - Both BF.LM (bounded least squares) and MLE (Gaussian likelihood, L-BFGS-B, RWm FALSE) reach
      the least-squares optimum, so both are fitted here by bounded least squares
      (scipy least_squares, trust-region reflective). The random draws are numpy's, not R's.
    - Components are ordered by tau2: the first is "fast" (FITN).
    Returns a dict with per-component A (signed, pA), tau2 (ms), area (pC), and the fit's rse.
    """
    rng = np.random.default_rng(seed)
    dt0 = settings["dt"]
    stim = settings["stimulation_time"]
    base = settings.get("baseline", 100)
    y = np.asarray(y, float)
    if settings.get("truncate_rows"):
        y = y[:settings["truncate_rows"]]
    x = np.arange(len(y)) * dt0
    y = y[x < settings["fit_limits"] + stim - base]
    ds = settings.get("downsample", 1) or 1
    y = y[::ds]
    dt = dt0 * ds
    i1 = max(_r_index((stim - base) / dt) - 1, 0)
    i2 = _r_index(base / dt)
    yo = y[i1:]
    sgn = sign_fun(yo - yo[:i2].mean())
    yo = sgn * yo
    yo = yo - yo[:i2].mean()
    y2 = yo[i2 - 1:]
    x2 = np.arange(len(y2)) * dt
    two = settings["func"] == "product2N"
    A, rise, decay = _ests(x2, y2)
    A = abs(A)
    npar = 8 if two else 4
    fdl, lat = settings.get("fast_decay_limit"), settings.get("latency_limit")
    lower = np.zeros(npar)
    if fdl is not None or lat is not None:
        upper = np.full(npar, np.inf)
        if fdl is not None:
            fdl = list(np.atleast_1d(fdl))
            upper[2] = fdl[0]
            if two:
                upper[6] = fdl[1] if len(fdl) > 1 else fdl[0]
        if lat is not None:
            upper[3] = lat
            if two:
                upper[7] = lat
    else:
        ru = lambda v: 10 * np.ceil(v / 10)
        comp = [ru(6 * A), np.inf, ru(6 * decay), np.inf]
        upper = np.array(comp * (2 if two else 1), float)
    base_start = ([0.25 * A, 0.25 * rise, 0.25 * decay, 15.0, A, rise, decay, 15.0] if two
                  else [A, rise, decay, 15.0])
    base_start = np.minimum(np.array(base_start), np.where(np.isfinite(upper), upper, np.inf))

    def model(p, xx):
        out = product1(p[:4], xx)
        if two:
            out = out + product1(p[4:], xx)
        return out

    lo = lower.copy()
    lo[[1, 2]] = 1e-4
    if two:
        lo[[5, 6]] = 1e-4
    hi = np.where(np.isfinite(upper), np.maximum(upper, lo + 1e-3), np.inf)

    def ok(p):
        comps = sorted([p[:4], p[4:]] if two else [p[:4]], key=lambda c: c[2])
        if two and settings.get("fast_constraint"):
            rf = rise_time(comps[0][1], comps[0][2], settings.get("interval", (0.2, 0.8)))
            rs = rise_time(comps[1][1], comps[1][2], settings.get("interval", (0.2, 0.8)))
            if rf > rs:
                return None
        return comps

    # Stage 1: every start is fitted to the trace sampled every `coarse` points; stage 2 refits
    # the best solutions to the full trace until `keep` of them meet the fast constraint. This only speeds the search (a standard
    # choice: the full-resolution least-squares fit decides the result).
    xc, yc = x2[::coarse], y2[::coarse]
    found = []
    for _ in range(settings["n"]):
        st = base_start * rng.uniform(size=npar)
        st = np.clip(st, lo + 1e-6, np.where(np.isfinite(hi), hi * (1 - 1e-6), np.inf))
        try:
            r = least_squares(lambda p: model(p, xc) - yc, st, bounds=(lo, hi), method="trf",
                              max_nfev=300, x_scale="jac")
        except ValueError:
            continue
        found.append((float(np.sum(r.fun ** 2)), r.x))
    found.sort(key=lambda f: f[0])
    best, valid = None, 0
    for _, p0 in found:
        if valid == keep:
            break
        r = least_squares(lambda p: model(p, x2) - y2, p0, bounds=(lo, hi), method="trf",
                          max_nfev=300, x_scale="jac")
        comps = ok(r.x)
        if comps is None:
            continue
        valid += 1
        rse = np.sqrt(np.sum(r.fun ** 2) / (len(y2) - npar))
        if best is None or rse < best[0]:
            best = (rse, comps)
    if best is None:
        raise RuntimeError("all fit attempts failed")
    rse, comps = best
    res = dict(rse=float(rse), n_components=len(comps), sign=sgn)
    labels = ["fast", "slow"] if two else ["single"]
    for lab, c in zip(labels, comps):
        res[lab] = dict(A=float(sgn * c[0]), tau1=float(c[1]), tau2=float(c[2]), delay=float(c[3]),
                        area=product_area(c[0], c[1], c[2]) / 1e3)
    return res


def place_components(fit, single_rule):
    """Fast and slow (A, tau2, area) of a fit, as the figure scripts store them. A one-component
    fit goes into the slow slot ('slow'), or into the slow slot when its tau2 exceeds a
    threshold and the fast slot otherwise (a number); the missing component's A and area are 0
    and its tau2 is missing (Figures 3B, 9 and S5 scripts)."""
    if fit["n_components"] == 2:
        return fit["fast"], fit["slow"]
    s = fit["single"]
    empty = dict(A=0.0, tau2=np.nan, area=0.0)
    if single_rule == "slow" or s["tau2"] > single_rule:
        return empty, s
    return s, empty


# ---------------------------------------------------------------- statistics

def rank_sum(a, b):
    """wilcox.test(a, b), two-sided, exact when there are no ties (as R chooses for n < 50).
    Returns (W, p) with W = U of the first sample."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    ties = len(np.unique(np.concatenate([a, b]))) < len(a) + len(b)
    r = stats.mannwhitneyu(a, b, alternative="two-sided",
                           method="asymptotic" if ties else "exact", use_continuity=True)
    return float(r.statistic), float(r.pvalue)


def signed_rank(a, b):
    """wilcox.test(a, b, paired=TRUE), two-sided, exact without ties or zeros. Returns (V, p)
    with V the sum of the ranks of the positive differences a - b, as R reports it."""
    d = np.asarray(a, float) - np.asarray(b, float)
    d = d[np.isfinite(d)]
    rk = stats.rankdata(np.abs(d))
    V = float(rk[d > 0].sum())
    exact = len(np.unique(np.abs(d))) == len(d) and not np.any(d == 0)
    r = stats.wilcoxon(d, alternative="two-sided", method="exact" if exact else "approx",
                       correction=not exact)
    return V, float(r.pvalue)


def holm(p):
    """p.adjust(p, 'holm')."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    m = len(p)
    adj = np.maximum.accumulate((m - np.arange(m)) * p[o])
    adj = np.minimum(adj, 1)
    out = np.empty(m)
    out[o] = adj
    return out


# ---------------------------------------------------------------- groups, traces and measures

def group_of(figure, original_path, meta):
    """The analysis group of a recording, by the rules of the code's "data processing from
    downloaded dandiset" scripts (subject genotype, virus and session description)."""
    g, d, s = meta["genotype"], meta["subject_description"], meta["session_description"]
    if figure == "Figure 1":
        return "fig2_ispn" if "Drd2-eGFP" in g else "fig2_dspn" if "Drd1a-tdTomato" in g else None
    if figure == "Figure 3":
        if original_path.startswith("Figure 3B/"):
            return "fig3b"
        return "fig3_kd" if "saCas" in d.split("Virus:")[1].split("|")[0] else "fig3_ctrl"
    if figure == "Figure 8":
        return "fig8_mci" if "Ndufs2" in g else "fig8_ctrl"
    if figure in ("Figure 9", "Figure 10"):
        cell = "ispn" if "Drd2" in g else "dspn" if "Drd1a" in g else None
        cond = "6ohda" if "6-OHDA" in s else "ctrl"
        return f"fig{figure.split()[1]}_{cell}_{cond}"
    if figure == "Figure 11":
        return "fig11_6ohda" if "6-ohda" in s.lower() else "fig11_ctrl"
    if figure == "Figure S5":
        return "figs5_ctrl" if "control hemisphere" in s.lower() else "figs5_6ohda"
    return None


def trace_of(group, avgs):
    """The averaged trace each script analyses (from the data processing scripts): control minus
    gabazine (Figures 1 and 2, 3B), the antagonist level minus gabazine (Figure 8), the
    antagonist level alone (Figure 9), the control level (Figures 10, 11), the first level
    (Figure 3) or the single level 'all' (Figure S5)."""
    if group.startswith("fig2") or group == "fig3b":
        a, b = avgs["control"], avgs["GABAzine"]
        n = min(len(a), len(b))
        return a[:n] - b[:n]
    if group.startswith("fig8"):
        a, b = avgs["AP5+NBQX+CGP55845A"], avgs["GABAzine"]
        n = min(len(a), len(b))
        return a[:n] - b[:n]
    if group.startswith("fig9"):
        return avgs["AP5+NBQX+CGP55845A"]
    if group.startswith("fig10") or group.startswith("fig11"):
        return avgs["control"]
    return avgs[next(iter(avgs))]


def peak_and_charge(group, subject, y, settings):
    """Peak amplitude (pA, signed) and charge transfer (pC, inward positive) of one trace, as each
    figure's fit script computes them (peak.fun and charge_transfer_fun calls listed in
    belal_settings and the claims file header)."""
    dt = 0.1
    x = np.arange(len(y)) * dt
    tl = settings.CHARGE_TLIMITS
    if group.startswith("fig2"):
        return peak_fun(y), -charge_transfer(y, x)
    if group.startswith("fig3_"):
        return peak_fun(y[x < 900]), -charge_transfer(y, x, tmax=900)
    if group == "fig3b":
        return peak_fun(y[x < 2000]), -charge_transfer(y[x < 2000], x[x < 2000])
    if group == "fig8_ctrl":
        return peak_fun(y), -charge_transfer(y, x, tmax=1500)
    if group == "fig8_mci":
        return peak_fun(y), -charge_transfer(y, x, tmax=1000)
    if group in ("fig9_dspn_ctrl", "fig9_ispn_ctrl"):
        return peak_fun(y), -charge_transfer(y, x, tmax=2000)
    if group in ("fig9_dspn_6ohda", "fig9_ispn_6ohda"):
        t = tl[group][subject]
        return peak_fun(y[x < 600]), -charge_transfer(y[x < t], x[x < t])
    if group.startswith("fig10"):
        t = tl.get(group, {}).get(subject, 1000)
        return peak_fun(y), -charge_transfer(y[x < t], x[x < t])
    if group.startswith("fig11"):
        return (peak_fun(y[x <= 350], smooth=50),
                -charge_transfer(y, x, tmax=400, filter=False))
    if group.startswith("figs5"):
        dt, stim = settings.S5_TIMING[group][subject]
        x = np.arange(len(y)) * dt
        pk = peak_fun(y, dt=dt, stimulation_time=stim)
        keep = x >= stim
        # The code integrates the trace cut at the stimulus, so its "baseline" is the first
        # 100 ms after the stimulus (Figure S5 ctrl.R and 6OHDA.R, charge_transfer_fun call);
        # the result is not negated there.
        q = charge_transfer(y[keep], x[keep] - stim, tmax=600, dt=dt)
        return pk, q
    raise ValueError(group)


ICEPHYS_FIGURES = ["Figure 1", "Figure 3", "Figure 8", "Figure 9", "Figure 10", "Figure 11", "Figure S5"]


def load_all_icephys(assets, description, workers=8):
    """Every icephys recording FigureMappings lists for the figures the claims test, read in
    parallel. Returns a table of recordings (one row per file and figure) and the level averages
    by DANDI path."""
    rows = []
    for fig in ICEPHYS_FIGURES:
        for r in description["FigureMappings"][fig]:
            if r["dandi_path"].endswith("_icephys.nwb"):
                rows.append(dict(figure=fig, path=r["dandi_path"], original_path=r["original_path"]))
    paths = sorted({r["path"] for r in rows})
    with __import__("concurrent.futures").futures.ThreadPoolExecutor(workers) as ex:
        loaded = dict(zip(paths, ex.map(lambda p: load_icephys(assets[p]), paths)))
    for r in rows:
        meta = loaded[r["path"]][0]
        r["subject"] = r["path"].split("/")[0]
        r["group"] = group_of(r["figure"], r["original_path"], meta)
        r.update({k: v for k, v in meta.items() if k != "levels"})
        r["levels"] = json.dumps({k: len(v) for k, v in meta["levels"].items()})
    import pandas as pd
    return pd.DataFrame(rows), {p: v[1] for p, v in loaded.items()}


def _fit_job(args):
    group, subject, y, st, seed = args
    try:
        return group, subject, seed, fit_psc(y, st, seed)
    except Exception as e:  # recorded and reported as a failed fit
        return group, subject, seed, dict(error=repr(e))


def fit_all(jobs, processes=4):
    """Run fit_psc over (group, subject, trace, settings, seed) jobs in parallel processes, with
    one linear-algebra thread each."""
    import os
    from concurrent.futures import ProcessPoolExecutor
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    with ProcessPoolExecutor(processes) as ex:
        return list(ex.map(_fit_job, jobs, chunksize=1))


# ---------------------------------------------------------------- Figure 7 imaging

def _remote_h5(asset):
    import remfile
    return h5py.File(remfile.File(asset_url(asset)), "r")


def load_grab_trial(path, asset):
    """The GRAB-ACh3.0 ROI trace of one trial (processing/ophys/Fluorescence) with its time base
    and stimulus time from the trials table, read by range requests without the image stacks.
    As load_nwb_fluorescence in the code's Python functions/master_functions.py."""
    with _remote_h5(asset) as h:
        fl = h["processing/ophys/Fluorescence"]
        name = [k for k in fl.keys() if "GRABCh" in k][0]
        s = fl[name]
        f = s["data"][:]
        rate = float(s["starting_time"].attrs["rate"])
        t0 = float(s["starting_time"][()])
        tr = h["intervals/trials"]
        names = [x.decode() if isinstance(x, bytes) else x for x in tr["roi_series_name"][:]]
        i = names.index(name)
        stim = float(tr["stimulus_start_time"][i])
        group = tr["group"][i]
        group = group.decode() if isinstance(group, bytes) else group
        img_rate = float(h["acquisition"][[k for k in h["acquisition"].keys() if "GRABCh" in k][0]]
                         ["starting_time"].attrs["rate"])
    subj = path.split("/")[0].replace("sub-", "")
    cond, animal, slc, roi = subj.split("-")
    return dict(path=path, group=group, subject_group=cond, animal=animal, slice=slc, roi=roi,
                rate=rate, image_rate=img_rate, t=t0 + np.arange(len(f)) / rate, f=f, stim=stim,
                start=t0)


def compute_dff(f, t, stim, pmt_background=144.0, baseline_window=1.0):
    """Port of compute_dff (Python functions/master_functions.py): F0 is the mean of the
    background-subtracted trace over the baseline_window s before the stimulus."""
    f = np.asarray(f, float) - pmt_background
    m = (t >= stim - baseline_window) & (t < stim)
    f0 = f[m].mean()
    return (f - f0) / f0


# ---------------------------------------------------------------- RNAscope counts

def load_rnascope(assets):
    """The experimenter's Chrnb2 counts table (processing/rnascope_analysis_metadata/
    experimenter_chrnb2_counts) of every RNAscope file, read without the images."""
    import pandas as pd
    rows = []
    for p in sorted(a for a in assets if a.startswith("sub-L")):
        with _remote_h5(assets[p]) as h:
            tb = h["processing/rnascope_analysis_metadata/experimenter_chrnb2_counts"]
            d = {}
            for k in tb.keys():
                v = tb[k][:]
                if v.dtype.kind in "OS":
                    v = [x.decode() if isinstance(x, bytes) else x for x in v]
                d[k] = v
            df = pd.DataFrame(d)
            df["file"] = p
            rows.append(df)
    return pd.concat(rows, ignore_index=True)


# ---------------------------------------------------------------- linear mixed models

def lmm_reml(y, x, groups, coef=1):
    """Random-intercept linear mixed model fitted by REML, as lme4::lmer with sum contrasts:
    y ~ 1 + x + (1 | g1) [+ (1 | g2) ...], x coded +1 for the reference level and -1 for the
    other (contr.sum). `groups` is a list of integer label arrays, one per random intercept.
    `x` may be a matrix of several fixed-effect columns. Returns the coefficient `coef` (for a
    single x, half the difference reference minus other)."""
    from scipy.optimize import minimize
    y = np.asarray(y, float)
    X = np.column_stack([np.ones_like(y), x])
    n, p = X.shape
    # The first grouping factor holds the others (slices, or fields within animals), so V is
    # block diagonal by its levels; each block is handled on its own.
    blocks = []
    for b in np.unique(groups[0]):
        m = groups[0] == b
        ZZ = [(g[m][:, None] == g[m][None, :]).astype(float) for g in groups]
        blocks.append((X[m], y[m], ZZ))

    def solve(lt):
        XtX = np.zeros((p, p))
        Xty = np.zeros(p)
        yty = 0.0
        logdet = 0.0
        th = np.exp(lt)
        for Xb, yb, ZZ in blocks:
            V = np.eye(len(yb)) + sum(t * M for t, M in zip(th, ZZ))
            c = np.linalg.cholesky(V)
            Xi = np.linalg.solve(c, Xb)
            yi = np.linalg.solve(c, yb)
            XtX += Xi.T @ Xi
            Xty += Xi.T @ yi
            yty += yi @ yi
            logdet += 2 * np.log(np.diag(c)).sum()
        beta = np.linalg.solve(XtX, Xty)
        rss = yty - Xty @ beta
        ll = (n - p) * np.log(rss / (n - p)) + logdet + np.linalg.slogdet(XtX)[1]
        return ll, beta

    r = minimize(lambda lt: solve(lt)[0], np.zeros(len(groups)), method="L-BFGS-B",
                 bounds=[(-15, 8)] * len(groups))
    return float(solve(r.x)[1][coef])


def cluster_bootstrap(df, value, cond_col, ref_level, cluster_col, nested_col, B, seed):
    """Cluster bootstrap of the fixed effect (Figure 7 analysis and stats.R, RNAscope_analysis.R):
    whole clusters are resampled with replacement, each copy relabelled, and the model refitted;
    p = 2 x min(share of estimates < 0, share > 0). Resamples holding one condition only are
    dropped, as there the effect cannot be estimated. Returns (estimates, p, dropped)."""
    rng = np.random.default_rng(seed)
    clusters = list(df[cluster_col].unique())
    parts = [df[df[cluster_col] == c] for c in clusters]
    est, dropped = [], 0
    for _ in range(B):
        pick = rng.integers(0, len(parts), len(parts))
        d = [parts[i] for i in pick]
        xs = np.concatenate([np.where(p[cond_col].values == ref_level, 1.0, -1.0) for p in d])
        if np.all(xs == xs[0]):
            dropped += 1
            continue
        ys = np.concatenate([p[value].values for p in d])
        g1 = np.concatenate([np.full(len(p), j) for j, p in enumerate(d)])
        groups = [g1]
        if nested_col is not None:
            lab = np.concatenate([[f"{j}_{v}" for v in p[nested_col].values] for j, p in enumerate(d)])
            groups.append(np.unique(lab, return_inverse=True)[1])
        est.append(lmm_reml(ys, xs, groups))
    est = np.array(est)
    p = 2 * min(np.mean(est < 0), np.mean(est > 0))
    return est, float(p), dropped
