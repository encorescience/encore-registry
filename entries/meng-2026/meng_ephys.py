"""Spikes, half-width, spike rate adaptation and onset bursting from the Patch-seq recordings of
dandisets 000020 (mouse visual cortex, "V1") and 000008 (mouse motor cortex, "M1").

Meng et al. (2026), iScience, doi:10.1016/j.isci.2026.117712. Each NWB file holds one cell. A file is
read from the archive into memory, reduced to spike times and spike widths per current step, and
dropped; nothing is written to disk.

Two sets of rules are computed from the same traces.

"methods" follows the paper's Methods, "Electrophysiological measurements", as the claims file fixes
them (its opening comment, E and O):
- detection threshold max(0.8 Vup + 0.2 Vlow, -20), Vup = min(max V, 0), Vlow = median V; upward
  crossings during the step; a spike within 0.5 ms of the one before it is left out;
- spike peak in the 2 ms after the crossing; threshold voltage where dV/dt passes 20 mV/ms; half-width
  at the midpoint of peak and threshold, all by linear interpolation;
- half-width of a cell: mean over all spikes but the first of each sweep, sweeps with fewer than 40;
- f(t) = a + b exp(-ct) fitted by least squares to 1/ISI without the first spike, c up to 50 Hz;
  dAdap = 1 - f(1 s)/f(0); sweep: the lowest current above 1.5 and below 4 times rheobase with the last
  spike after 0.8 s and at least 10 spikes;
- onset bursting: two exponentials fitted with lmfit's algorithm, p of the fast amplitude from its estimate over
  its standard error, on every sweep of at least 10 spikes, Benjamini-Hochberg over the sweeps.

"code" follows the paper's scripts, https://github.com/johnhongyumeng/Patchseq at commit
ca91850bfbd0ca4b4c764a761e537883a707823a: EphysCode/Allen_V1_general_nowaring.py (spikes, half-width) and
EphysCode/Allen_V1_getrheo_09262025.py (dAdap, onset bursting), and Allen_M1_getrheo_no1stAP_06062025.py
for M1.

Details the Methods leave open, taken from those scripts: a spike whose upstroke never passes 20 mV/ms
in the 2 ms before its peak is a false positive and is dropped; the bounds and the starting values of the
fits and what the scripts do with a fit that fails (`fit_bounded`). The lower bound of c in the "methods" fit is 0, as f is a decaying exponential (a standard choice).
The end of a spike is searched up to the next spike, at most 20 ms (standard choice; the scripts stop
3 ms after the peak, too short for the widest spikes at 25 C).

Sweeps of V1. The scripts call ipfx (https://github.com/AllenInstitute/ipfx, read at commit
9f76cda0913a5dc207dd51e2527f6897fd0f8657) to keep "Long Square" current clamp sweeps
(LONG_SQUARE_CODES, from its stimulus ontology) and drop failed ones. In every release of ipfx read
(1.0.0 to 2.0.0) `drop_failed_sweeps` removes only incomplete sweeps; it marks those that fail its
noise and drift criteria (`passed`) and leaves them in. Both sets can be had here: `passed_only`.
"""

from __future__ import annotations

import hashlib
import io
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import requests
from scipy import stats
from scipy.optimize import leastsq, minimize_scalar

API = "https://api.dandiarchive.org/api"
V1_DANDISET, V1_VERSION = "000020", "0.210913.1639"
M1_DANDISET, M1_VERSION = "000008", "0.211014.0809"

# ipfx stimulus ontology: the codes named "Long Square"
LONG_SQUARE_CODES = frozenset("""C1LSCOARSE C1LSCOARSE141203 C1LSCOARSE150112 C1LSCOARSE150216 C1LSCOARSE150217
C1LSCOARSEMICRO C1LSCRESEP C1LSCRESEP170313 C1LSFINEST C1LSFINEST141203 C1LSFINEST150112 C1LSFINESTMICRO
LP_Rheo LSCOARSE LSFINEST PS_SubThresh PS_SupraThresh Rheo_Supra_backu Rheobase STEPS#0 X1PS_SubThresh
X3LP_Rheo X4PS_SupraThresh X5LP_Rheo X6PS_SupraThresh X6PS_SupraThresh_DA_1 X8PS_SupraThresh
Y1PS_SubThresh Y3LP_Rheo Y4PS_SupraThresh Y4PS_SupraThresh_DA_1 Y5LP_Rheo Y6PS_SupraThresh
Y8PS_SupraThresh longsquaretemp subthreshold subthreshold_171""".split())

RULES = ("methods", "code")

# Cells whose file holds the recording of another cell, every sweep identical (notebooks, "Recordings
# deposited twice"). Which cell of a pair was recorded is not known; the one listed here is left out,
# so that each recording counts once.
SECOND_COPIES = {680897463: 680563483, "20190829_sample_6": "20190829_sample_2",
                 "20181116_sample_4": "20181116_sample_2", "20190731_sample_8": "20190731_sample_5"}


# ---------------------------------------------------------------- reading

def assets(dandiset: str, version: str) -> pd.DataFrame:
    """Path, size and asset id of every file of a published version."""
    url, rows = f"{API}/dandisets/{dandiset}/versions/{version}/assets/?page_size=1000&metadata=false", []
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        j = r.json()
        rows += [(a["path"], a["size"], a["asset_id"], a["blob"]) for a in j["results"]]
        url = j["next"]
    return pd.DataFrame(rows, columns=["path", "size", "asset_id", "blob"])


def open_asset(asset_id: str) -> h5py.File:
    """One file, read into memory (they are 5 to 100 MB) and opened."""
    for attempt in range(5):
        try:
            r = requests.get(f"{API}/assets/{asset_id}/download/", timeout=120)
            r.raise_for_status()
            return h5py.File(io.BytesIO(r.content), "r")
        except (requests.RequestException, OSError):
            if attempt == 4:
                raise
            time.sleep(2 * (attempt + 1))


def _text(x) -> str:
    return x.decode() if isinstance(x, bytes) else str(x)


# ---------------------------------------------------------------- spikes of one sweep

def find_spikes(v: np.ndarray, dt: float, i_on: int, i_off: int, rule: str, marks: list | None = None):
    """Spike times (s from step onset) and half-widths (ms) in a voltage trace in mV.

    `dt` in s; the step runs from sample i_on to i_off. Times are those of the threshold crossing
    ("methods") or of the peak ("code", whose table of spikes holds peak times). A list given as `marks`
    receives, per spike, the detection threshold, peak time, peak, threshold voltage, and the voltage and
    the two times between which the half-width is taken, for figures."""
    vmax, med = float(v.max()), float(np.median(v))
    if rule == "methods":
        thr = max(0.8 * min(vmax, 0.0) + 0.2 * med, -20.0)
        peak_win = int(round(0.002 / dt))
    else:
        thr = max(0.8 * min(vmax, 20.0) + 0.2 * max(med, -40.0), 0.0)
        peak_win = int(round(0.005 / dt))
    seg = v[i_on:i_off + 1]
    idx = np.flatnonzero((seg[:-1] < thr) & (seg[1:] >= thr)) + i_on
    if rule == "methods" and len(idx) > 1:           # no spike within 0.5 ms of the one before
        keep = [idx[0]]
        for k in idx[1:]:
            if (k - keep[-1]) * dt > 0.0005:
                keep.append(k)
        idx = np.array(keep)
    shift, tail = int(round(0.002 / dt)), int(round((0.020 if rule == "methods" else 0.003) / dt))
    times, widths = [], []
    for n, k in enumerate(idx):
        nxt = idx[n + 1] if n + 1 < len(idx) else len(v)
        pk = k + int(np.argmax(v[k:min(k + peak_win, nxt)]))
        w0 = pk - shift
        if w0 < 0:
            continue
        up = v[w0:pk + 2]
        d = np.diff(up) / (dt * 1000)                # mV/ms
        c = np.flatnonzero((d[:-1] <= 20) & (d[1:] > 20))
        if not len(c):
            continue                                 # false positive (paper's script)
        c = c[0]
        vthr = up[c] + (20 - d[c]) * (up[c + 1] - up[c]) / (d[c + 1] - d[c])
        half = 0.5 * (vthr + v[pk])
        r = np.flatnonzero((v[w0:pk] <= half) & (v[w0 + 1:pk + 1] > half))
        end = min(pk + tail, len(v), nxt + 1 if rule == "methods" else len(v))
        f = np.flatnonzero((v[pk:end - 1] >= half) & (v[pk + 1:end] < half))
        if not len(r) or not len(f):
            continue
        r, f = w0 + r[0], pk + f[0]
        t_r = r + (half - v[r]) / (v[r + 1] - v[r])
        t_f = f + (half - v[f]) / (v[f + 1] - v[f])
        times.append(((k if rule == "methods" else pk) - i_on) * dt)
        widths.append((t_f - t_r) * dt * 1000)
        if marks is not None:
            marks.append((thr, (pk - i_on) * dt, v[pk], vthr, half, (t_r - i_on) * dt, (t_f - i_on) * dt))
    return np.array(times), np.array(widths)


def _sweep_qc(v, i_on, rate) -> bool:
    """ipfx's default sweep criteria: noise before and after, slow noise, drift."""
    n = int(0.0015 * rate)
    s1 = i_on - 1
    s0 = max(s1 - int(0.5 * rate), 0)
    first, last = v[s0:s1], v[-int(0.5 * rate):]
    return bool(v[s1 - n:s1].std() <= 0.07 and v[-n:].std() <= 0.07 and first.std() <= 0.5
                and abs(first.mean() - last.mean()) <= 1.0)


def steps_v1(asset_id: str):
    """Depolarizing long square steps of one V1 file, as the arguments of `_sweep`."""
    f = open_asset(asset_id)
    acq, stim = f["acquisition"], f["stimulus/presentation"]
    for key in acq:
        a = acq[key]
        if _text(a.attrs["neurodata_type"]) != "CurrentClampSeries":
            continue
        code = _text(a.attrs["stimulus_description"])
        code = code[:-5] if code.endswith("_DA_0") else code
        if code not in LONG_SQUARE_CODES:
            continue
        s = stim[key.replace("_AD", "_DA")]
        rate = float(a["starting_time"].attrs["rate"])
        i = s["data"][:].astype(float) * float(s["data"].attrs["conversion"]) * 1e12
        v = a["data"][:].astype(float) * float(a["data"].attrs["conversion"]) * 1e3
        good = np.flatnonzero(~np.isnan(v))
        if not len(good) or np.isnan(i).any():
            continue
        v, i = v[:good[-1] + 1], i[:good[-1] + 1]
        n = min(len(v), len(i))
        v, i = v[:n], i[:n]
        steps = np.flatnonzero(np.diff(i))[2:]       # the first two are the test pulse
        if len(steps) < 2:
            continue
        i_on, i_off = steps[0] + 1, steps[-1]
        if i_off + int(0.5 * rate) > len(v) - 1:     # recording stopped early (ipfx)
            continue
        amp = float(np.median(i[i_on:i_off + 1]))
        if amp <= 0:
            continue
        yield v, rate, i_on, i_off, amp, code, _sweep_qc(v, i_on, rate)


def steps_m1(asset_id: str):
    """Depolarizing steps of one M1 file, as the arguments of `_sweep`.

    The series are declared in volts and amperes with a conversion of 1; the values are mV and pA."""
    f = open_asset(asset_id)
    acq = {int(a.attrs["sweep_number"]): a for a in f["acquisition"].values()}
    for s in f["stimulus/presentation"].values():
        a = acq.get(int(s.attrs["sweep_number"]))
        if a is None:
            continue
        rate = float(a["starting_time"].attrs["rate"])
        i, v = s["data"][:].astype(float), a["data"][:].astype(float)
        steps = np.flatnonzero(np.diff(i))
        if len(steps) != 2:
            continue
        i_on, i_off = steps[0] + 1, steps[1]
        amp = float(np.median(i[i_on:i_off + 1]))
        if amp <= 0 or np.isnan(v).any() or i_off >= len(v):
            continue
        yield v, rate, i_on, i_off, amp, "step", True


def read_v1(asset_id: str) -> list[dict]:
    return [_sweep(*s) for s in steps_v1(asset_id)]


def read_m1(asset_id: str) -> list[dict]:
    return [_sweep(*s) for s in steps_m1(asset_id)]


def m1_cells() -> pd.DataFrame:
    """Files of 000008 by the cell name that is in their path (20190829-sample-6)."""
    a = assets(M1_DANDISET, M1_VERSION)
    a["cell"] = a.path.str.extract(r"_cell-([\w-]+?)_icephys")[0].str.replace("-", "_")
    return a


def v1_cells() -> pd.DataFrame:
    """Files of 000020 by the session number in their path."""
    a = assets(V1_DANDISET, V1_VERSION)
    a["cell"] = a.path.str.extract(r"_ses-(\d+)_")[0].astype(int)
    return a


def m1_labels(asset_id: str) -> dict:
    """Name and RNA labels of the cell in one file; an absent label is empty."""
    g = open_asset(asset_id)["general/DandiIcephysMetadata"]
    return {k: _text(g[k][()]) if k in g else "" for k in ("cell_id", "RNA_family", "RNA_type")}


def _sweep(v, rate, i_on, i_off, amp, code, passed) -> dict:
    d = dict(amp=round(amp, 3), dur=(i_off - i_on + 1) / rate, rate=rate, code=code, passed=passed,
             trace=hashlib.blake2b(v.tobytes(), digest_size=8).hexdigest())   # equal for identical traces
    if v[i_on:i_off + 1].max() < -20:                # below both detection thresholds
        for rule in RULES:
            d[rule] = (np.array([]), np.array([]))
    else:
        for rule in RULES:
            d[rule] = find_spikes(v, 1 / rate, i_on, i_off, rule)
    return d


# ---------------------------------------------------------------- fits to the instantaneous rate

STARTS = (10.0, 20.0, 0.1, 1.0)      # slow amplitudes the scripts start from; c starts at 10, a at 2


def _one(t, a, b, c):
    return a + b * np.exp(-c * t)


def fit_one_free(t, y):
    """a + b exp(-ct), least squares, 0 <= c <= 50 (Methods). Returns (a, b, c) or None.

    For a given c the best a and b are a linear regression, so only c is searched (grid, then
    refinement): the least-squares solution curve_fit looks for, without its dependence on the start."""
    grid = np.concatenate([[0.01], np.geomspace(0.05, 50, 40)])

    def linear(c):
        x = np.exp(-np.outer(np.atleast_1d(c), t))
        x0 = x - x.mean(1, keepdims=True)
        b = (x0 @ (y - y.mean())) / np.maximum((x0 ** 2).sum(1), 1e-300)
        a = y.mean() - b * x.mean(1)
        return a, b, ((a[:, None] + b[:, None] * x - y) ** 2).sum(1)

    k = int(np.argmin(linear(grid)[2]))
    lo, hi = grid[max(k - 1, 0)], grid[min(k + 1, len(grid) - 1)]
    c = minimize_scalar(lambda q: float(linear(q)[2][0]), bounds=(lo, hi), method="bounded",
                        options=dict(xatol=1e-4)).x
    a, b, _ = linear(c)
    return (float(a[0]), float(b[0]), float(c)) if a[0] + b[0] > 0 else None


def leastsq_bounded(model, jac, x0, lo, hi, t, y):
    """Least squares with bounds as lmfit does it (its default method, checked against it in
    `check_against_lmfit`): MINPACK leastsq on parameters transformed as in MINUIT, standard errors
    from the covariance scaled by the reduced chi-square. The derivatives are analytic, for speed, and
    a fit that has not converged after 300 steps is taken as it stands."""
    lo, hi, x0 = (np.asarray(q, float) for q in (lo, hi, x0))
    two, w = np.isfinite(hi), np.where(np.isfinite(hi), hi - lo, 1.0)

    def ext(z):
        return np.where(two, lo + (np.sin(z) + 1) * w / 2, lo - 1 + np.sqrt(z * z + 1))

    z0 = np.where(two, np.arcsin(np.clip(2 * (x0 - lo) / w - 1, -1, 1)), np.sqrt((x0 - lo + 1) ** 2 - 1))
    def grad(z):
        return np.where(two, np.cos(z) * w / 2, z / np.sqrt(z * z + 1))

    z, cov, info, _, _ = leastsq(lambda z: model(ext(z), t) - y, z0, full_output=True, col_deriv=True,
                                 Dfun=lambda z: jac(ext(z), t) * grad(z)[:, None],
                                 ftol=1.5e-8, xtol=1.5e-8, maxfev=300)
    p = ext(z)
    if cov is None:
        return p, None
    var = np.diag(cov) * grad(z) ** 2 * np.sum(info["fvec"] ** 2) / max(len(t) - len(x0), 1)
    return p, np.sqrt(np.maximum(var, 0))


def _slow(p, t):
    return p[0] * np.exp(-p[1] * t) + p[2]


def _both(p, t):
    return p[0] * np.exp(-p[1] * t) + p[2] * np.exp(-p[3] * t) + p[4]


def _d_slow(p, t):
    e = np.exp(-p[1] * t)
    return np.array([e, -p[0] * t * e, np.ones_like(t)])


def _d_both(p, t):
    e, f = np.exp(-p[1] * t), np.exp(-p[3] * t)
    return np.array([e, -p[0] * t * e, f, -p[2] * t * f, np.ones_like(t)])


SLOW_BOUNDS = ([-100, 1, 0], [500, 50, np.inf])                      # b, c, a
BOTH_BOUNDS = ([0, 50, 0, 1, 0], [2000, 500, 100, 50, np.inf])       # b1, c1, b2, c2, a


def fit_bounded(t, y, script=False):
    """The scripts' `multi_fitting`: one and two exponentials from four starts, keeping the fit with the
    smallest relative error below 0.5.

    Returns (one, two): one = (a, b, c) or None; two = (b1, c1, b2, c2, a, p of b1) or None.

    A two-exponential fit for which lmfit gives no standard error has no p-value. In both scripts the
    division by it raises an error, the start is passed over, with its one-exponential fit, and a sweep
    left without either fit has no dAdap (`script=True`). The Methods say nothing of this case; there the
    fit is kept with p = 1, as an amplitude that cannot be told from 0 (standard choice)."""
    one = two = None
    if script and len(t) < 5:                        # lmfit needs as many points as parameters
        return None, None
    e1 = e2 = 0.5
    with np.errstate(all="ignore"):
        for b0 in STARTS:
            if script:
                q, se = leastsq_bounded(_both, _d_both, (500, 100, b0, 10, 2), *BOTH_BOUNDS, t, y)
                if se is None:
                    continue
            p, _ = leastsq_bounded(_slow, _d_slow, (b0, 10, 2), *SLOW_BOUNDS, t, y)
            e = np.sqrt(np.mean((1 - y / _slow(p, t)) ** 2))
            if e < e1 and p[0] + p[2] >= 0:
                one, e1 = (p[2], p[0], p[1]), e
            if script:
                p = q
            elif len(t) < 6:
                continue
            else:
                p, se = leastsq_bounded(_both, _d_both, (500, 100, b0, 10, 2), *BOTH_BOUNDS, t, y)
            e = np.sqrt(np.mean((1 - y / _both(p, t)) ** 2))
            if e < e2:
                q = 1.0
                if se is not None and se[0] > 0 and len(t) > 5:
                    q = float(2 * stats.t.sf(abs(p[0] / se[0]), len(t) - 5))
                two, e2 = (*p, q), e
    if script and (one is None or two is None):
        return None, None
    return one, two


def check_against_lmfit(t, y):
    """b1 and its standard error of the two-exponential fit from this module and from lmfit."""
    import lmfit

    pars = lmfit.Parameters()
    for name, x0, lo, hi in zip(("b1", "c1", "b2", "c2", "a"), (500, 100, 10, 10, 2), *BOTH_BOUNDS):
        pars.add(name, value=x0, min=lo, max=hi)
    r = lmfit.minimize(lambda q, t, y: _both(list(q.valuesdict().values()), t) - y, pars, args=(t, y))
    p, se = leastsq_bounded(_both, _d_both, (500, 100, 10, 10, 2), *BOTH_BOUNDS, t, y)
    return (p[0], None if se is None else se[0]), (r.params["b1"].value, r.params["b1"].stderr)


def _dadap(fit, t_end):
    if fit is None:
        return np.nan
    f0, f1 = _one(0.0, *fit), _one(t_end, *fit)
    return 1 - f1 / f0 if f0 > 0 else np.nan


def fit_sweeps(sweeps: list[dict], region: str) -> pd.DataFrame:
    """One row per sweep with at least one spike under either rule, with the fits.

    Columns ending in _m follow the Methods, in _c the scripts. V1 fits need 10 spikes; for M1 the
    script's 6 is used and the count is kept, so that either limit can be applied."""
    rows, need = [], 10 if region == "V1" else 6
    for k, s in enumerate(sweeps):
        d = dict(k=k, amp=s["amp"], dur=s["dur"], passed=s["passed"], trace=s["trace"])
        for rule, x in zip(RULES, "mc"):
            t, w = s[rule]
            d[f"n_{x}"], d[f"last_{x}"] = len(t), t[-1] if len(t) else np.nan
            d[f"hw_sum_{x}"], d[f"hw_n_{x}"] = float(w[1:].sum()), max(len(w) - 1, 0)
            for q in ("dadap", "p_ob", "b1", "c1", "ob_rec"):
                d[f"{q}_{x}"] = np.nan
            d[f"dadap06_{x}"] = np.nan
            if len(t) < need:
                continue
            isi = np.diff(t)
            if rule == "code":                       # script: drop a spike less than 1 ms before the next
                t = t[np.append(isi >= 0.001, True)]
            if rule == "methods" or region == "M1":  # without the first spike of the sweep
                t = t[1:]
            y, x0 = 1 / np.diff(t), t[:-1]
            if len(y) < 4:
                continue
            one, two = fit_bounded(x0, y, script=rule == "code")
            if rule == "methods":
                one = fit_one_free(x0, y)
            d[f"dadap_{x}"], d[f"dadap06_{x}"] = _dadap(one, 1.0), _dadap(one, 0.6)
            if two is not None and len(y) > 5:
                b1, c1, b2, c2, a, p = two
                d[f"p_ob_{x}"], d[f"b1_{x}"], d[f"c1_{x}"] = p, b1, c1
                d[f"ob_rec_{x}"] = 1 / isi[0] - (b2 * np.exp(-c2 * x0[0]) + a)
        rows.append(d)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- many cells

def _cell(job):
    region, key, asset_id = job
    try:
        df = fit_sweeps((read_v1 if region == "V1" else read_m1)(asset_id), region)
        df.insert(0, "cell", key)
        return key, df, None
    except Exception as err:                         # reported by the caller, never dropped silently
        return key, None, f"{type(err).__name__}: {err}"


def load_cells(region: str, jobs: pd.DataFrame, workers: int = 5):
    """Every sweep of the cells in `jobs` (columns cell, asset_id); returns (sweeps, errors)."""
    out, errors = [], {}
    with ProcessPoolExecutor(workers) as pool:
        for key, df, err in pool.map(_cell, [(region, c, a) for c, a in zip(jobs.cell, jobs.asset_id)], chunksize=4):
            if err:
                errors[key] = err
            elif len(df):
                out.append(df)
            else:
                errors[key] = "no complete depolarizing step"
    return pd.concat(out, ignore_index=True), errors


def shared_traces(sweeps: pd.DataFrame) -> pd.DataFrame:
    """Pairs of cells with a depolarizing step in common, sample by sample (equal digest of the voltage)."""
    one = sweeps.drop_duplicates(["cell", "trace"])
    n = one.groupby("cell").size()
    both = one[one.trace.duplicated(keep=False)][["cell", "trace"]]
    both = both.merge(both, on="trace")
    both = both[both.cell_x < both.cell_y].groupby(["cell_x", "cell_y"]).size().rename("identical").reset_index()
    return both.assign(steps_x=both.cell_x.map(n), steps_y=both.cell_y.map(n))


def differences(asset_a: str, asset_b: str) -> pd.DataFrame:
    """Everything two files hold that is not equal, apart from the sweeps' voltage and current (`data` of a series),
    dates of the file itself and object ids: the name of each field or attribute and its two values."""
    def fields(f):
        out = {}

        def visit(name, o):
            out.update({f"{name}@{k}": str(v) for k, v in o.attrs.items() if k != "object_id"})
            if isinstance(o, h5py.Dataset) and not (name.endswith("/data") and name.startswith(("acquisition", "stimulus"))):
                out[name] = o[()].tobytes() if o.size > 1000 and o.dtype != object else str(o[()])

        f.visititems(visit)
        return {k: v for k, v in out.items() if k not in ("file_create_date", "identifier")}

    a, b = fields(open_asset(asset_a)), fields(open_asset(asset_b))
    rows = [(k, a.get(k, "absent"), b.get(k, "absent")) for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]
    d = pd.DataFrame(rows, columns=["field", "first", "second"])
    d.attrs["compared"] = len(set(a) | set(b))
    return d


# ---------------------------------------------------------------- figures

def plot_spikes(ax, step, title=""):
    """The voltage of one step with the spikes of the rules of the Methods: detection threshold (dashed),
    peaks (dots), threshold voltage (crosses) and half-width (bars). The second axis shows one spike."""
    v, rate, i_on, i_off, amp, *_ = step
    marks = []
    _, widths = find_spikes(v, 1 / rate, i_on, i_off, "methods", marks)
    t, m = (np.arange(len(v)) - i_on) / rate, marks[len(marks) // 2]
    for a, s in zip(ax, (1, 1000)):
        a.plot(t * s, v, lw=.6, color="0.3")
        a.axhline(m[0], ls="--", lw=.8, color="tab:orange")
        a.plot([q[1] * s for q in marks], [q[2] for q in marks], ".", color="tab:red", ms=4)
        for q in marks:
            a.plot([q[5] * s, q[6] * s], [q[4]] * 2, color="tab:blue", lw=2)
        a.set_ylabel("mV")
    ax[1].axhline(m[3], ls=":", lw=.8, color="tab:green")
    ax[0].set(xlim=(-.05, (i_off - i_on) / rate + .05), xlabel="time from step onset (s)", title=title)
    ax[1].set(xlim=(m[1] * 1000 - 2, m[1] * 1000 + 4), xlabel="time from step onset (ms)", title="one spike")
    print(f"{title}, {amp:.0f} pA: {len(marks)} spikes, detection threshold {m[0]:.1f} mV; peaks {min(q[2] for q in marks):.0f} to "
          f"{max(q[2] for q in marks):.0f} mV; threshold voltage {min(q[3] for q in marks):.0f} to {max(q[3] for q in marks):.0f} mV; "
          f"half-width {widths.min():.3f} to {widths.max():.3f} ms, mean without the first {widths[1:].mean():.3f} ms")


def plot_rate_fit(ax, sweep, title=""):
    """1/ISI of one sweep (as `read_v1` gives it) with the two-exponential fit and its slow part."""
    t = sweep["methods"][0][1:]
    x, y = t[:-1], 1 / np.diff(t)
    b1, c1, b2, c2, a, p = fit_bounded(x, y)[1]
    g = np.linspace(x[0], x[-1], 400)
    ax.plot(x, y, "k.", ms=4)
    ax.plot(g, _both((b1, c1, b2, c2, a), g), color="tab:red", lw=1)
    ax.plot(g, _slow((b2, c2, a), g), "--", color="tab:blue", lw=1)
    ax.set(xlabel="time from step onset (s)", ylabel="1/ISI (Hz)", title=f"{title}\nb1 {b1:.0f} Hz, p {p:.1g}")
    print(f"{title}, {sweep['amp']:.0f} pA: first rates {np.round(y[:4]).astype(int).tolist()} Hz, last {y[-1]:.0f}; fast b1 {b1:.0f} Hz, c1 {c1:.0f}/s, "
          f"p {p:.2g}, worth {b1 * np.exp(-c1 * x[0]):.0f} Hz at the first interval ({x[0] * 1000:.0f} ms); slow b2 {b2:.0f}, c2 {c2:.1f}, a {a:.0f}")


# ---------------------------------------------------------------- from sweeps to cells

def _bh(p):
    return stats.false_discovery_control(np.clip(p, 0, 1))


def cell_table(sw: pd.DataFrame, region="V1", rule="methods", reading="a", passed_only=False, tie="first", hw_to_peak=False) -> pd.DataFrame:
    """One row per cell that spikes: rheobase, largest current over rheobase, hw, dadap, p_ob, rate_ob.

    V1: rule "methods" or "code" (module docstring). M1: reading "a", the paper's M1 script (last spike
    after 0.5 s, 6 spikes, f(0.6 s), dAdap above -0.2), or "b", the Methods where a 0.6 s step can meet
    them (last spike after 0.5 s, 10 spikes, f(1 s)); the spikes follow `rule` in both.
    p_ob is the lowest p of the fast amplitude over the sweeps of the cell, rate_ob the rate and c1_ob the
    fast decay rate of that sweep. "methods": every sweep of 10 spikes, Benjamini-Hochberg over them, rate b1. "code": the
    sweeps that meet the dAdap criteria (above 1.5 times rheobase, in M1 also below 4 times), no
    correction in V1 and times the number of sweeps in M1, first instantaneous rate minus the slow
    component. Both scripts fit no sweep that comes after the one with the most spikes, in order of current.

    More than half of the V1 cells have several sweeps of the same current. The Methods take "the first"
    sweep that meets the criteria: the lowest current and, of equal ones, the first recorded (`tie`
    "first"). The V1 script orders the sweeps by current with a sort that leaves equal ones in no fixed
    order. `tie` "last" takes the last recorded, to show how much this matters.

    `hw_to_peak` takes the half-width only from sweeps up to the one with the most spikes, the limit both scripts put
    on the sweeps they fit. The Methods name no such limit for half-width. It is a variant for M1 (notebook 02, "peak")."""
    x = rule[0]
    if passed_only:
        sw = sw[sw.passed]
    sw = sw.assign(order=sw.k if tie == "first" else -sw.k).sort_values(["cell", "amp", "order"], ignore_index=True)
    n = sw[f"n_{x}"]
    top = 50 if rule == "code" else 39
    to_peak = sw.index <= sw.cell.map(n.groupby(sw.cell).idxmax())        # up to the first sweep with the most spikes
    w = sw[(n >= 2) & (n <= top) & (to_peak | (not hw_to_peak))].groupby("cell")[[f"hw_sum_{x}", f"hw_n_{x}"]].sum()
    out = pd.DataFrame(dict(rheobase=sw[n > 0].groupby("cell").amp.min(), max_amp=sw.groupby("cell").amp.max()))
    out = out.dropna()
    out["max_ratio"] = out.max_amp / out.rheobase
    out["hw"] = w.iloc[:, 0] / w.iloc[:, 1]
    ratio = sw.amp / sw.cell.map(out.rheobase)
    if region == "V1":
        dad, last, need, top_ratio = sw[f"dadap_{x}"], 0.8, 10, np.inf if rule == "code" else 4
        good = dad.notna()
    else:
        dad = sw[f"dadap06_{x}"] if reading == "a" else sw[f"dadap_{x}"]
        last, need, top_ratio = 0.5, 6 if reading == "a" else 10, 4
        good = dad > -0.2 if reading == "a" else dad.notna()
    ok = good & (ratio > 1.5) & (ratio < top_ratio) & (n >= need) & (sw[f"last_{x}"] > last)
    if rule == "code":
        ok &= to_peak
    hero = sw[ok].groupby("cell").k.first()
    out["dadap"] = sw.assign(d=dad)[ok].groupby("cell").d.first()
    out["hero"] = hero
    if rule == "code":
        s = sw[ok]
        rate = "ob_rec_c"
    else:
        s, rate = sw[n >= need], "b1_m"
    s = s[s[f"p_ob_{x}"].notna()].copy()
    if rule == "methods":
        s["p"] = s.groupby("cell")[f"p_ob_{x}"].transform(lambda p: _bh(p.values))
    elif region == "M1":
        s["p"] = (s[f"p_ob_{x}"] * s.groupby("cell").k.transform("size")).clip(upper=1)
    else:
        s["p"] = s[f"p_ob_{x}"]
    s = s.sort_values(["p", f"p_ob_{x}", "amp", "order"]).groupby("cell").first()
    out["p_ob"], out["rate_ob"], out["c1_ob"], out["ob_sweep"] = s["p"], s[rate], s[f"c1_{x}"], s["k"]
    return out


def onset_bursting(cells: pd.DataFrame, group: pd.Series) -> pd.Series:
    """True where q < 0.05 (Benjamini-Hochberg over the cells of each `group`) and the rate exceeds 10 Hz."""
    q = cells.p_ob.fillna(1).groupby(group).transform(lambda p: _bh(p.values))
    return (q < 0.05) & (cells.rate_ob > 10)


def m1_label_table(files: pd.DataFrame, workers=8) -> pd.DataFrame:
    """cell_id, RNA_family and RNA_type stored in every file of 000008."""
    with ThreadPoolExecutor(workers) as pool:
        return pd.DataFrame(list(pool.map(m1_labels, files.asset_id)), index=files.cell)
