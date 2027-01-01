"""Loading and measures for the size-tuning recordings of Nurminen, Bijanzadeh & Angelucci (2026),
DRYAD:hqbzkh1x4, version 427265.

Where each parameter comes from:
- M1 to M12 are the shared methods at the head of claims/nurminen-2026.yaml, which cites the paper and its code.
- "code" is https://github.com/nurminenlab/variability-sizetuning-analysis at commit
  056d7f846c09ed83bdd0173a294c8205aa68ef72. It was read, not imported.
- The rasters hold 1000 bins of 1 ms, and the stimulus starts at bin 400 (README; checked in the notebook).
- The authors' own derived tables, which are in the dataset, are used only as a check of this module.

Import this module before numpy. Which minimum the basin-hopping fits reach depends on the last bits of the arithmetic, and the
linear-algebra library picks its code by processor. Two runs of an earlier version from the same seed ended in other fits, which is
put down to this. The settings below fix that choice. The outcomes use one start from the code's seed, as M4 says; `lowest` takes the best of five starts, as a check.
"""
import os

os.environ["OPENBLAS_CORETYPE"] = "Haswell"
# OpenBLAS 0.3.34 (in numpy 2.5.2 and later) can crash with the Haswell kernels on AMD Zen 4 and 5 processors, unless
# it is given an L2 size other than 1024 KB (OpenMathLib/OpenBLAS#6021). No effect on other processors.
os.environ["OPENBLAS_L2_SIZE"] = "2048"
os.environ["NUMBA_CPU_NAME"] = "generic"

import hashlib
import io
import math
import multiprocessing
import pickle
import warnings
import zipfile
import zlib
from pathlib import Path

import numpy as np
import pandas as pd
from numba import njit
from scipy import stats
from scipy.optimize import OptimizeResult, _lbfgsb, basinhopping, curve_fit
from scipy.special import erf
from threadpoolctl import threadpool_limits

threadpool_limits(1)  # many small fits: one linear-algebra thread each (protocol, "Keep it fast"), whatever was imported first

DATASET = "dryad:hqbzkh1x4/427265"
VERSION = "427265"
ROOT = Path("/", "tmp", "dryad", "hqbzkh1x4", VERSION)  # where the registry stages the files (docs/archives/dryad.md)
READ = {}  # SHA-256 of every file read
PAPER = "nurminen-2026"
ONSET = 400
EPS = 1e-7  # Methods, Fano-factor: "A small constant (0.0000001)"
DIAMETERS = np.array([0.1, 0.2, 0.4, 0.5, 0.6, 0.8, 1, 1.2, 1.5, 1.8, 2, 2.4, 3, 3.5, 5, 10, 15, 20, 26])
LAYERS = ("SG", "G", "IG")
LAYER_NAMES = {"LSG": "SG", "L4C": "G", "LIG": "IG"}
FIT_SEED = 1234  # M4 (code)
NITER = 1000  # M4 (code)


def rng(claim, k=0):
    """The generator of a claim (protocol, Author, step 3); k is 0, or 1000 to 4000 for the other seeds."""
    return np.random.default_rng(zlib.crc32(f"{PAPER}/{claim}".encode()) + k)


# ---------------------------------------------------------------- loading

def _bytes(name):
    data = (ROOT / name).read_bytes()
    READ[name] = hashlib.sha256(data).hexdigest()
    return data


def load_pickle(name):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return pickle.loads(_bytes(name), encoding="latin1")


def load_csv(name):
    return pd.read_csv(io.BytesIO(_bytes(name)))


def load_npy(name):
    return np.load(io.BytesIO(_bytes(name)))


def load_npy_zip(archive, member):
    with zipfile.ZipFile(io.BytesIO(_bytes(archive))) as z:
        return np.load(io.BytesIO(z.read(member)))


def load_units(name):
    """Every unit of a raw file: raster (trials, diameters, ms; spikes per bin) as uint8, diameters, labels and the stored counts."""
    raw = load_pickle(name)
    units = {}
    for u, d in raw.items():
        c, info = d[100.0], d["info"]
        r = c["spkR_NoL"]
        assert (r >= 0).all() and r.max() < 256 and (r == np.round(r)).all()
        units[u] = dict(raster=r.astype(np.uint8), diam=np.round(info["diam"], 3), layer=LAYER_NAMES[info["layer"].item().decode()],
                        animal=info["animal"].item().decode(), pen=info["animal"].item().decode() + info["penetr"].item().decode(),
                        stored_count=c["spkC_NoL"], stored_baseline=c["baseline"],
                        snr=float(np.ravel(info["SNR1"])[0]) if "SNR1" in info else np.nan)
    return units


def count(raster, start, stop):
    """Spikes per trial and diameter between start and stop, in ms from stimulus onset."""
    return raster[..., ONSET + start:ONSET + stop].sum(-1, dtype=np.int64)


def select(units, minimum=3, window=(50, 350), min_snr=None):
    """M1. Spontaneous activity is the stored baseline count (400 ms, taken after the offset, code), scaled to the window."""
    out = []
    for u, d in units.items():
        c = count(d["raster"], *window)
        base = d["stored_baseline"].mean() * (window[1] - window[0]) / 400
        if c.mean(0).max() - base >= minimum and stats.f_oneway(*c.T).pvalue < 0.05 and (min_snr is None or d["snr"] > min_snr):
            out.append(u)
    return out


# ---------------------------------------------------------------- Fano-factor (M2, M3)

# windows: (starts in ms from onset, width); baseline windows likewise.
WINDOWS = {
    "methods": ((50, 150, 250, 350), 100, (-400, -300, -200, -100)),   # M2: 50 to 450 ms, M3: -400 to 0 ms
    # The code reads centred sliding windows at 50, 150, 250 and 350 ms, which hold the spikes of 0 to 400 ms;
    # its baseline indices 120 to 520 are windows centred at -280, -180, -80 and 20 ms.
    "code": ((0, 100, 200, 300), 100, (-330, -230, -130, -30)),
    "whole": ((50,), 400, (-400,)),
    "50-350": ((50, 150, 250), 100, (-400, -300, -200, -100)),
}


def fano_ratio(counts):
    """counts: (trials, ..., windows). Variance over trials (numpy default) over mean, averaged over the windows."""
    return (counts.var(0) / (counts.mean(0) + EPS)).mean(-1)


def fano_slope(counts):
    """Slope of a line through zero of variance against mean (Methods, Fano-factor)."""
    m, v = counts.mean(0), counts.var(0)
    return (m * v).sum(-1) / ((m * m).sum(-1) + EPS)


def window_counts(raster, starts, width):
    return np.stack([count(raster, s, s + width) for s in starts], -1)


def measure(units, ids, window="methods", kind="ratio"):
    """Per unit: tested diameters, Fano-factor and rate (Hz) by diameter, baseline Fano-factor and rate by diameter."""
    starts, width, base = WINDOWS[window]
    f = fano_slope if kind == "slope" else fano_ratio
    out = {}
    for u in ids:
        d = units[u]
        c, b = window_counts(d["raster"], starts, width), window_counts(d["raster"], base, width)
        out[u] = dict(x=d["diam"], ff=f(c), rate=c.mean((0, 2)) / width * 1000, bsl=f(b), bsl_rate=b.mean((0, 2)) / width * 1000,
                      layer=d["layer"], animal=d["animal"], pen=d["pen"])
    return out


# ---------------------------------------------------------------- fitted functions (M4)

def rog(x, w1, w2, k1, k2, b=0.0):
    """Ratio of Gaussians (Cavanaugh et al. 2002). The additive term b is reading (a) of M4."""
    return k1 * erf(x / w1) ** 2 / (1 + k2 * erf(x / w2) ** 2) + b


def double_rog(x, p):
    b = p[8] + p[9] if len(p) == 10 else 0.0
    return rog(x, p[0], p[1], p[4], p[5]) + rog(x, p[2], p[3], p[6], p[7]) + b


@njit
def _double_cost(p, x, y):
    """Squared error of double_rog and its gradient."""
    c0 = 2 / math.sqrt(math.pi)
    g, cost = np.zeros(len(p)), 0.0
    for i in range(len(x)):
        t = x[i]
        e0, e1, e2, e3 = math.erf(t / p[0]), math.erf(t / p[1]), math.erf(t / p[2]), math.erf(t / p[3])
        d0 = -c0 * math.exp(-(t / p[0]) ** 2) * t / p[0] ** 2
        d1 = -c0 * math.exp(-(t / p[1]) ** 2) * t / p[1] ** 2
        d2 = -c0 * math.exp(-(t / p[2]) ** 2) * t / p[2] ** 2
        d3 = -c0 * math.exp(-(t / p[3]) ** 2) * t / p[3] ** 2
        A, B = 1 + p[5] * e1 * e1, 1 + p[7] * e3 * e3
        a, b = e0 * e0 / A, e2 * e2 / B
        r = p[4] * a + p[6] * b - y[i]
        if len(p) == 10:
            r += p[8] + p[9]
        cost += r * r
        r *= 2
        g[0] += r * p[4] * 2 * e0 * d0 / A
        g[1] -= r * p[4] * a / A * p[5] * 2 * e1 * d1
        g[2] += r * p[6] * 2 * e2 * d2 / B
        g[3] -= r * p[6] * b / B * p[7] * 2 * e3 * d3
        g[4] += r * a
        g[5] -= r * p[4] * a / A * e1 * e1
        g[6] += r * b
        g[7] -= r * p[6] * b / B * e3 * e3
        if len(p) == 10:
            g[8] += r
            g[9] += r
    return cost, g


# M4 gives the bounds. Their order (widths, gains, offsets) is the one with which this fit returns the authors' stored values.
_BOUNDS = [(1e-4, 1), (1, 30), (1e-4, 30), (1e-4, 30), (1e-4, 100), (0, 100), (0, 100), (0, 100), (0, None), (0, None)]


def fit_rate(x, y, offset=True, maxfev=3000):
    """Least squares, parameters not negative; when curve_fit fails, basin hopping (code). Returns parameters, fallback used.
    The code allows 100000 evaluations, which takes 40 s per unit that fails. 3000 are allowed here; the notebooks compare the
    two limits for every unit of their main tables that reaches the lower one, and give the outcomes with the higher (`limit`)."""
    n = 5 if offset else 4
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            return curve_fit(rog, x, y, p0=np.ones(n), bounds=(0, np.inf), maxfev=maxfev)[0], False
        except RuntimeError:
            bounds = [(1e-4, 30), (1e-4, 30), (0, 100), (0, 100), (0, None)][:n]
            r = basinhopping(lambda p: ((rog(x, *p) - y) ** 2).sum(), np.ones(n), seed=FIT_SEED,
                             minimizer_kwargs=dict(method="L-BFGS-B", bounds=bounds))
            return r.x, True


def _lean_lbfgsb(x, y, n):
    """A local minimizer for basinhopping: the loop of scipy.optimize.minimize(method="L-BFGS-B") with its default settings,
    around the same compiled routine, without the wrappers that take most of its time here. The notebook checks that it
    returns what the public function returns. scipy is pinned, as the routine is private."""
    bounds = _BOUNDS[:n]
    low = np.array([b[0] for b in bounds], float)
    high = np.array([b[1] if b[1] is not None else 0 for b in bounds], float)
    m, integer = 10, np.zeros(1, dtype=np.int64 if getattr(_lbfgsb, "HAS_ILP64", False) else np.int32).dtype
    kinds = np.array([2 if b[1] is not None else 1 for b in bounds], dtype=integer)
    top = np.array([b[1] if b[1] is not None else np.inf for b in bounds], float)

    def minimizer(fun, x0, args=(), **unused):
        p = np.array(np.clip(x0, low, top), dtype=np.float64)
        f, g = np.array(0.0), np.zeros(n)
        wa = np.zeros(2 * m * n + 5 * n + 11 * m * m + 8 * m)
        iwa, task, ln_task = np.zeros(3 * n, integer), np.zeros(2, integer), np.zeros(2, integer)
        lsave, isave, dsave = np.zeros(4, integer), np.zeros(44, integer), np.zeros(29)
        calls = 0
        while True:
            _lbfgsb.setulb(m, p, low, high, kinds, f, g, 2.2204460492503131e-09 / np.finfo(float).eps, 1e-5, wa, iwa, task,
                           lsave, isave, dsave, 20, ln_task)
            if task[0] == 3:
                f, g = _double_cost(p, x, y)
                calls += 1
            elif task[0] == 1:
                if calls > 15000:
                    task[0], task[1] = 5, 502
            else:
                break
        return OptimizeResult(x=p, fun=float(f), success=bool(task[0] == 4), nfev=calls, nit=0)

    return minimizer


def fit_double(x, y, offset=True, seed=FIT_SEED, niter=None, lean=True):
    n = 10 if offset else 8
    how = dict(method=_lean_lbfgsb(x, y, n)) if lean else dict(method="L-BFGS-B", args=(x, y), bounds=_BOUNDS[:n], jac=True)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return basinhopping(_double_cost, np.ones(n), seed=seed, niter=niter or NITER, minimizer_kwargs=how)


def _fit_job(job):
    x, rate, y, offset, seed = job
    r = fit_double(x, y, offset, seed)
    return fit_rate(x, rate, offset) + (r.x, r.fun)


def fit_all(jobs):
    """jobs: list of (x, rate, y, offset, seed). Four processes, one unit each."""
    _double_cost(np.ones(10), jobs[0][0], jobs[0][2])
    with multiprocessing.get_context("fork").Pool(4) as pool:
        return pool.map(_fit_job, jobs, chunksize=1)


def fit_rate_limits(jobs):
    """For each (x, rate): the fit with at most 3000 and at most 100000 evaluations, in parallel."""
    with multiprocessing.get_context("fork").Pool(4) as pool:
        r = pool.starmap(fit_rate, [(x, y, True, limit) for x, y in jobs for limit in (3000, 100000)], chunksize=1)
    return list(zip(r[::2], r[1::2]))


def with_rate_fits(t, measured, fits, seed=FIT_SEED):
    """The table t with the rate fits of some units replaced. fits: unit -> what fit_rate returns. The other fit of these units is
    repeated from the seed of t, as the table does not keep its parameters."""
    doubles = [fit_double(measured[u]["x"], measured[u]["ff"], seed=seed) for u in fits]
    new = table({u: measured[u] for u in fits}, [(*fits[u], r.x, r.fun) for u, r in zip(fits, doubles)])
    return pd.concat([t[~t.unit.isin(list(fits))], new]).set_index("unit").loc[t.unit].reset_index()


def lowest(tables):
    """Per unit, the row of the table whose Fano-factor (or shared-variance) fit has the lowest squared error. The tables hold the
    same units in the same order, fitted from different starts. M4 asks for a least-squares fit, and one start often misses it."""
    best = np.argmin([t.cost.to_numpy() for t in tables], 0)
    return pd.DataFrame([tables[b].iloc[i] for i, b in enumerate(best)]).reset_index(drop=True).astype(tables[0].dtypes.to_dict())


def surround_index(grid, rate, i_rf, fraction):
    """M5. The first diameter, from that of the steepest fall on, where the slope is back to `fraction` of the minimum."""
    slope = np.gradient(rate, grid)
    k = i_rf + int(np.argmin(slope[i_rf:]))
    if k == len(grid) - 1 or slope[k] >= 0:
        return len(grid) - 1
    hit = np.flatnonzero(slope[k:] >= fraction * slope[k])
    return k + int(hit[0]) if len(hit) else len(grid) - 1


def table(measured, fits):
    """One row per unit: the sizes and values the claims use, read from the fitted curves (M4, M5) on 1000 log-spaced diameters."""
    rows = []
    for (u, m), (pr, fallback, pf, cost) in zip(measured.items(), fits):
        x = m["x"]
        g = np.geomspace(x[0], x[-1], 1000)
        R, F = rog(g, *pr), double_rog(g, pf)
        i = int(np.argmax(R))
        near = lambda k: int(np.argmin(np.abs(g - k * g[i])))
        sa, sb = surround_index(g, R, i, 0.9), surround_index(g, R, i, 0.1)
        at = lambda j: (R[i] - R[j]) / R[i]
        rows.append(dict(unit=u, layer=m["layer"], animal=m["animal"], pen=m["pen"], RF=g[i], RF_tested=x[np.argmax(m["rate"])],
                         SML=F[0], F_RF=F[i], F2=F[near(2)], F3=F[near(3)], F4=F[near(4)], F8=F[near(8)], LAR=F[-1], BSL=np.mean(m["bsl"]),
                         SUR_a=F[sa], SUR_b=F[sb], d_a=g[sa], d_b=g[sb], SI=at(-1), SI2=at(near(2)), SI_a=at(sa), SI_b=at(sb),
                         SI_meas=(m["rate"].max() - m["rate"][-1]) / m["rate"].max(), d_min=g[np.argmin(F)],
                         d_max=g[i + int(np.argmax(F[i:]))], fallback=fallback, cost=cost))
    t = pd.DataFrame(rows)
    for name, col in (("c_RF", None), ("c2", "F2"), ("cL", "LAR"), ("c_a", "SUR_a"), ("c_b", "SUR_b")):  # M7
        t[name] = 100 * (t.F_RF / t.BSL - 1) if col is None else 100 * (t[col] - t.F_RF) / t.F_RF
    return t


# ---------------------------------------------------------------- tests

def median_test(values, generator, side=None, n=9999, absolute=False):
    """M6. Returns the median, the one-sided p in the direction of the median (or of `side`), and the bootstrap SE."""
    v = np.asarray(values, float)
    med = np.median(v)
    b = np.median(generator.choice(v - med, (n, len(v))), 1)
    if absolute:
        return med, np.mean(b > abs(med)), b.std()
    up = med > 0 if side is None else side > 0
    return med, (np.mean(b > med) if up else np.mean(b < med)), b.std()


def median_ci(values, generator, level=0.99, n=9999):
    """M12: scipy's bootstrap, default method (BCa), as the code; the percentile interval where BCa is not defined."""
    v = np.asarray(values, float)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        r = stats.bootstrap((v,), np.median, confidence_level=level, n_resamples=n, random_state=generator).confidence_interval
        if not np.isfinite(r.low + r.high):
            r = stats.bootstrap((v,), np.median, confidence_level=level, n_resamples=n, random_state=generator, method="percentile").confidence_interval
    return r.low, r.high


def resampled_moments(counts, generator, n=3000):
    """Mean and variance over trials of n resamples of the trials. counts: (trials, windows) -> two arrays (n, windows)."""
    t = len(counts)
    w = generator.multinomial(t, np.full(t, 1 / t), n).astype(np.float32)
    x = counts.astype(np.float32)
    m = w @ x / t
    return m, np.maximum(w @ (x * x) / t - m * m, 0)


def from_moments(m, v, kind="ratio"):
    """fano_ratio or fano_slope of each row of means and variances (resamples, windows)."""
    return (m * v).sum(1) / ((m * m).sum(1) + EPS) if kind == "slope" else (v / (m + EPS)).mean(1)


def resampled_fano(counts, generator, n=3000, kind="ratio"):
    return from_moments(*resampled_moments(counts, generator, n), kind)


def surround_effect(units, measured, t, generator, window="methods", target="LAR", kind="ratio"):
    """M9 for each unit. target: 'LAR' (26 degrees), 'F2' or a surround-diameter column of t. Returns class and percent change."""
    starts, width, _ = WINDOWS[window]
    rows = []
    for (u, m), (_, row) in zip(measured.items(), t.iterrows()):
        x, i = m["x"], int(np.argmax(m["rate"]))
        j = len(x) - 1 if target == "LAR" else int(np.argmin(np.abs(x - (2 * x[i] if target == "F2" else row[target]))))
        if i == j:  # no larger grating to compare with
            rows.append((u, row.layer, "no change", 0.0))
            continue
        c = window_counts(units[u]["raster"], starts, width)
        d = resampled_fano(c[:, j], generator, kind=kind) - resampled_fano(c[:, i], generator, kind=kind)
        lo, hi = np.percentile(d - d.mean(), [5, 95])
        delta = m["ff"][j] - m["ff"][i]
        rows.append((u, row.layer, "increase" if delta > hi else "decrease" if delta < lo else "no change", 100 * delta / m["ff"][i]))
    return pd.DataFrame(rows, columns=["unit", "layer", "effect", "change"])


def baseline_effects(units, ids, generator, version="methods", n=3000, window="methods", kind="ratio", control=False):
    """M8 for each unit and tested diameter: the difference of the Fano-factor from baseline, and whether it is significant.

    methods: windows of M2 and M3; the trials of a diameter are resampled, and Fano-factor, baseline and their difference
        computed for each resample ("the distribution of the difference between Fano-factor and baseline at each stimulus size
        was resampled"). The baseline is that of the same diameter's trials.
    stimulus only: as methods, resampling only the stimulus Fano-factor (code).
    code: prepare_amplification_analysis_division.py. Fano-factor over three windows centred at 50, 150 and 250 ms; baseline
        averaged over windows centred at every ms from -280 to 20 ms; only the stimulus Fano-factor resampled, as the
        ratio of its mean variance and mean count over windows centred at 50 to 350 ms (here every 10 ms).
    window and kind choose the variants of M2, for `methods` and `stimulus only`.
    control: no stimulus. The counts from the stimulus are replaced by the baseline counts of the trials of another diameter, so that
        both sides hold as many windows and trials as in the test, and nothing differs between them.
    """
    rows, f_of = [], fano_slope if kind == "slope" else fano_ratio
    for u in ids:
        d = units[u]
        r = d["raster"]
        if version == "code":
            cum = np.concatenate([np.zeros(r.shape[:2] + (1,), np.int64), np.cumsum(r, 2, dtype=np.int64)], 2)
            sliding = cum[..., 100:] - cum[..., :-100]  # index = first bin of the window
            c, b, dense = sliding[..., [400, 500, 600]], sliding[..., 70:370], sliding[..., 400:700:10]
        else:
            starts, width, base = WINDOWS[window]
            c, b = window_counts(r, starts, width), window_counts(r, base, width)
            if control:  # each diameter takes the baseline of the next one in a random order
                order = generator.permutation(b.shape[1])
                c = b[:, order[np.argsort(order)[np.arange(len(order))] - 1]]
        for s, x in enumerate(d["diam"]):
            f, fb = f_of(c[:, s]), f_of(b[:, s])
            if version == "methods":
                both = np.concatenate([c[:, s], b[:, s]], 1)
                m, v = resampled_moments(both, generator, n)
                k = c.shape[-1]
                boot = from_moments(m[:, :k], v[:, :k], kind) - from_moments(m[:, k:], v[:, k:], kind)
            elif version == "stimulus only":
                boot = resampled_fano(c[:, s], generator, n, kind)
            else:
                m, v = resampled_moments(dense[:, s], generator, n)
                boot = v.mean(1) / (m.mean(1) + EPS)
            lo, hi = np.percentile(boot - boot.mean(), [5, 95])
            hz = 10 if version == "code" else 1000 / width
            rows.append((u, d["layer"], d["pen"], x, f, fb, b[:, s].mean() * hz, f - fb, bool(f - fb > hi), bool(f - fb < lo), c[:, s].mean() * hz))
    return pd.DataFrame(rows, columns=["unit", "layer", "pen", "diam", "ff", "bsl", "bsl_rate", "delta", "up", "down", "rate"])


def _baseline_job(job):
    generator, options = job
    return baseline_effects(*_baseline_job.data, generator, **options)


def baseline_effects_all(units, ids, jobs):
    """baseline_effects for each (generator, options), in parallel."""
    _baseline_job.data = units, ids  # inherited by the forked workers
    with multiprocessing.get_context("fork").Pool(4) as pool:
        return pool.map(_baseline_job, jobs, chunksize=1)


def amplifiers(effects, t):
    """Per unit: the largest significant increase and decrease, whether it amplifies, and its baseline (M3: over all diameters)."""
    rows = []
    rf = t.set_index("unit")
    for u, e in effects.groupby("unit", sort=False):
        up, down = e[e.up], e[e.down]
        rows.append(dict(unit=u, layer=e.layer.iloc[0], pen=e.pen.iloc[0], amplifies=len(up) > 0, quenches=len(down) > 0,
                         amplifies_below_rf=bool((up.diam < rf.RF[u]).any()), max_up=up.delta.max() if len(up) else np.nan,
                         max_down=-down.delta.min() if len(down) else np.nan, d_up=up.diam[up.delta.idxmax()] if len(up) else np.nan,
                         bsl=e.bsl.mean(), bsl_rate=e.bsl_rate.mean(), RF=rf.RF[u], RF_tested=e.diam[e.rate.idxmax()]))
    return pd.DataFrame(rows)


def drop_outliers(v, k=2.5):
    """Results, Amplification, paragraph 5: points "at least 2.5 absolute median deviations above or below the median"."""
    v = np.asarray(v, float)
    v = v[~np.isnan(v)]
    dev = np.abs(v - np.median(v))
    return v[dev < k * np.median(dev)]


# ---------------------------------------------------------------- mean matching (M11)

@njit
def _match_time(b1, b2, f1, f2, n_rep, seed, out1, out2, used):
    """Adds to out1 and out2, for each repeat, the mean Fano-factor of the units left after matching at one time step."""
    np.random.seed(seed)
    order1, order2 = np.argsort(b1, kind="mergesort"), np.argsort(b2, kind="mergesort")
    # the bins that hold units of both conditions, as places in the two orders
    start1, start2 = np.empty(len(b1), np.int64), np.empty(len(b1), np.int64)
    size1, size2 = np.empty(len(b1), np.int64), np.empty(len(b1), np.int64)
    bins = total = i = j = 0
    while i < len(b1) and j < len(b2):
        x, y = b1[order1[i]], b2[order2[j]]
        n1 = n2 = 0
        while i + n1 < len(b1) and b1[order1[i + n1]] == x:
            n1 += 1
        while j + n2 < len(b2) and b2[order2[j + n2]] == y:
            n2 += 1
        if x == y:
            start1[bins], start2[bins], size1[bins], size2[bins] = i, j, n1, n2
            bins += 1
            total += min(n1, n2)
        if x <= y:
            i += n1
        if y <= x:
            j += n2
    if total == 0:
        return 0
    idx1, idx2 = np.empty(len(b1), np.int64), np.empty(len(b2), np.int64)
    for r in range(n_rep):
        s1 = s2 = 0.0
        for b in range(bins):
            n1, n2 = size1[b], size2[b]
            for i in range(n1):
                idx1[i] = order1[start1[b] + i]
            for i in range(n2):
                idx2[i] = order2[start2[b] + i]
            for j in range(min(n1, n2)):
                q = j + np.random.randint(0, n1 - j)
                idx1[j], idx1[q] = idx1[q], idx1[j]
                s1 += f1[idx1[j]]
                q = j + np.random.randint(0, n2 - j)
                idx2[j], idx2[q] = idx2[q], idx2[j]
                s2 += f2[idx2[j]]
        out1[r] += s1 / total
        out2[r] += s2 / total
    used[0] += 1
    return total


def sliding_psth(raster, window="methods"):
    """Mean and variance over trials in 100 ms windows at every ms: windows inside 50 to 450 ms (methods) or 50 to 350 ms, or
    centred in 50 to 450 ms (code); `whole` is one window of 400 ms."""
    cum = np.concatenate([np.zeros(raster.shape[:2] + (1,), np.int64), np.cumsum(raster, 2, dtype=np.int64)], 2)
    first, last, width = {"methods": (50, 351, 100), "code": (0, 400, 100), "50-350": (50, 251, 100), "whole": (50, 51, 400)}[window]
    starts = np.arange(ONSET + first, ONSET + last)
    c = cum[..., starts + width] - cum[..., starts]
    return c.mean(0), c.var(0)


def pooled_test(x, y, n, generator, draws=1000):
    """M11: two samples of n drawn from the pooled values; p is the share of differences beyond the observed one, in its direction."""
    obs = np.mean(x) - np.mean(y)
    pool = np.concatenate([x, y])
    d = generator.choice(pool, (draws, n)).mean(1) - generator.choice(pool, (draws, n)).mean(1)
    return np.mean(d > obs) if obs > 0 else np.mean(d < obs)


def _match_job(job):
    m1, v1, m2, v2, n_rep, seed = job
    o1, o2, used = np.zeros(n_rep), np.zeros(n_rep), np.zeros(1)
    left = [_match_time(np.floor(m1[:, t]).astype(np.int64), np.floor(m2[:, t]).astype(np.int64), v1[:, t] / (m1[:, t] + EPS),
                        v2[:, t] / (m2[:, t] + EPS), n_rep, seed + t, o1, o2, used) for t in range(m1.shape[1])]
    return o1 / used[0], o2 / used[0], float(np.mean(left))


def match_fano(pairs, generator, n_rep=9999):
    """pairs: list of (mean1, var1, mean2, var2), each (units, time). Bins of 1 spike (code)."""
    jobs = [(*p, n_rep, int(generator.integers(2 ** 31 - 10 ** 4))) for p in pairs]
    with multiprocessing.get_context("fork").Pool(4) as pool:
        done = pool.map(_match_job, jobs, chunksize=1)
    rows = []
    for a, b, left in done:
        q = lambda v: np.percentile(v, [0.5, 99.5]) - v.mean()
        rows.append(dict(mean1=a.mean(), mean2=b.mean(), p=pooled_test(a, b, max(int(round(left)), 1), generator),
                         ci1=q(a).round(3).tolist(), ci2=q(b).round(3).tolist(), units_left=left))
    return pd.DataFrame(rows)


@njit
def _rematch(m1, f1, m2, f2, index, swap, seed):
    """One matching for each row of index (which units enter) and of swap (whose two conditions change places): the difference
    of the matched means, second minus first, averaged over time."""
    out, B = np.empty(len(index)), index.shape[1]
    b1, b2, g1, g2 = np.empty(B, np.int64), np.empty(B, np.int64), np.empty(B), np.empty(B)
    for r in range(len(index)):
        o1, o2, used = np.zeros(1), np.zeros(1), np.zeros(1)
        for t in range(m1.shape[1]):
            for q in range(B):
                i = index[r, q]
                if swap[r, q]:
                    b1[q], g1[q], b2[q], g2[q] = m2[i, t], f2[i, t], m1[i, t], f1[i, t]
                else:
                    b1[q], g1[q], b2[q], g2[q] = m1[i, t], f1[i, t], m2[i, t], f2[i, t]
            _match_time(b1, b2, g1, g2, 1, seed + 1000 * r + t, o1, o2, used)
        out[r] = (o2[0] - o1[0]) / used[0] if used[0] else np.nan
    return out


def _unit_job(job):
    m1, v1, m2, v2, index, swap, flips, seed = job
    d = _rematch(m1, v1 / (m1 + EPS), m2, v2 / (m2 + EPS), index, swap, seed)
    g, ps = np.random.default_rng(seed), []
    for f in flips:  # the test of M11 after the two conditions of some units, drawn at random, have changed places
        f = f[:, None]
        a, b, left = _match_job((np.where(f, m2, m1), np.where(f, v2, v1), np.where(f, m1, m2), np.where(f, v1, v2), 200, seed))
        ps.append(pooled_test(a, b, max(int(round(left)), 1), g))
    return d, np.array(ps)


def match_between_units(pairs, generator, draws=1000, nulls=100):
    """What the test of M11 leaves out, the variation between units. Units are resampled with replacement and matched again: the
    99% interval of the difference of the matched means (second minus first) and its two-sided p. `false positives` is the share
    of comparisons without any difference, made by swapping the two conditions in a random half of the units, in which the test
    of M11 gives p < 0.05."""
    jobs = []
    for m1, v1, m2, v2 in pairs:
        n = len(m1)
        jobs.append((m1, v1, m2, v2, generator.integers(0, n, (draws, n)), np.zeros((draws, n), bool), generator.random((nulls, n)) < 0.5,
                     int(generator.integers(2 ** 30))))
    with multiprocessing.get_context("fork").Pool(4) as pool:
        done = pool.map(_unit_job, jobs, chunksize=1)
    rows = []
    for d, ps in done:
        d = d[~np.isnan(d)]
        p = min(1.0, 2 * min((d <= 0).mean(), (d >= 0).mean()))
        rows.append(dict(low=np.percentile(d, 0.5), high=np.percentile(d, 99.5), p_units=p, false_positives=np.mean(ps < 0.05)))
    return pd.DataFrame(rows)


def match_shared(m1, s1, m2, s2, generator, n_rep=1000, width=5.0):
    """Mean matching without a time course: bins of 5 spikes per second (code); the median p over the matchings decides."""
    b1, b2 = (m1 // width).astype(int), (m2 // width).astype(int)
    common = [(np.flatnonzero(b1 == b), np.flatnonzero(b2 == b)) for b in np.intersect1d(b1, b2)]
    a1, a2, p = [], [], []
    for _ in range(n_rep):
        i, j = [], []
        for x, y in common:
            k = min(len(x), len(y))
            i.extend(generator.permutation(x)[:k])
            j.extend(generator.permutation(y)[:k])
        a1.append(s1[i].mean())
        a2.append(s2[j].mean())
        p.append(pooled_test(s1[i], s2[j], len(i), generator))
    return dict(mean1=np.mean(a1), mean2=np.mean(a2), p=np.median(p), p_below_05=np.mean(np.array(p) < 0.05), units_left=len(i))


# ---------------------------------------------------------------- Factor Analysis (M10)

@njit
def fit_fa(X, start, tol=1e-8, max_iter=100000):
    """Expectation maximisation as fastfa.m of the toolbox of Yu et al. (2009): start L random, tolerance 1e-8 on the
    log likelihood, private variances not below 1% of the unit's variance. X: (units, observations), start: (units, factors)."""
    n, N = X.shape
    q = start.shape[1]
    d = np.zeros(n)
    for i in range(n):
        d[i] = X[i].mean()
    Y = X - d.reshape(-1, 1)
    S = Y @ Y.T / N
    ev = np.linalg.eigvalsh(S)
    keep = ev[ev > ev.max() * 1e-12]
    scale = math.exp(np.log(keep).mean())
    L = start * math.sqrt(scale / q)
    ph = np.diag(S).copy()
    floor = 0.01 * ph
    base = old = 0.0
    I = np.eye(q)
    for it in range(1, max_iter + 1):
        iL = L / ph.reshape(-1, 1)
        G = np.linalg.inv(I + L.T @ iL)
        beta = G @ iL.T  # factors x units
        cb = S @ beta.T
        # log likelihood per observation, by the determinant and inverse lemmas
        ld = np.log(ph).sum() - math.log(np.linalg.det(G))
        tr = (np.diag(S) / ph).sum() - (iL * cb).sum()
        ll = -0.5 * (ld + tr)
        Ezz = I - beta @ L + beta @ cb
        L = cb @ np.linalg.inv(Ezz)
        ph = np.maximum(np.diag(S) - (cb * L).sum(1), floor)
        if it <= 2:
            base = ll
        elif ll < old:
            pass
        elif (ll - base) < (1 + tol) * (old - base):
            break
        old = ll
    return L, ph, d


def shared_variance(X, generator, factors=1):
    ok = X.var(1) > 0  # a unit without spikes in any trial has no shared variance
    out = np.zeros(len(X))
    if ok.sum() > 1:
        L = fit_fa(X[ok].astype(float), generator.standard_normal((ok.sum(), factors)))[0]
        out[ok] = (L ** 2).sum(1)
    return out


# M10 readings: (bin width, stimulus start and stop, baseline start and stop, square root)
FA_READINGS = {
    "a-raw": (300, (50, 350), (-300, 0), False),
    "a-sqrt": (300, (50, 350), (-300, 0), True),
    "b-raw": (80, (50, 450), (-400, 0), False),
    "b-sqrt": (80, (50, 450), (-400, 0), True),
    # do_FA.m reads the deposited rasters (from -100 ms) from sample 150, that is 49 ms, and the baseline rasters from
    # -350 ms; the toolbox cuts them into bins from the start, and one bin of 300 ms fits.
    "code": (300, (49, 349), (-350, -50), True),
}


def fa_input(raster, start, stop, width, root):
    """(units, trials, ms) -> (units, observations). Bins of 80 ms are smoothed along the trial with a Gaussian of 20 ms."""
    x = raster[..., ONSET + start:ONSET + stop]
    k = x.shape[-1] // width
    x = x.reshape(*x.shape[:2], k, width).sum(-1).astype(float)
    if root:
        x = np.sqrt(x)
    if k > 1:
        t = np.arange(k) * width
        w = np.exp(-((t[:, None] - t) ** 2) / (2 * 20.0 ** 2))
        x = x @ (w / w.sum(1, keepdims=True)).T
    return x.reshape(len(x), -1)


def measure_shared(units, ids, reading, generator):
    """As measure(), with the shared variance of one factor, fitted per penetration, layer and diameter, in place of ff."""
    width, stim, base, root = FA_READINGS[reading]
    out = {}
    groups = pd.DataFrame([(u, units[u]["pen"], units[u]["layer"]) for u in ids], columns=["unit", "pen", "layer"])
    for _, g in groups.groupby(["pen", "layer"], sort=False):
        us = g.unit.tolist()
        r = np.stack([units[u]["raster"] for u in us])
        n = r.shape[2]
        sv = np.stack([shared_variance(fa_input(r[:, :, s], *stim, width, root), generator) for s in range(n)], 1)
        sb = np.stack([shared_variance(fa_input(r[:, :, s], *base, width, root), generator) for s in range(n)], 1)
        rate = r[..., ONSET + stim[0]:ONSET + stim[1]].sum(-1).mean(1) / (stim[1] - stim[0]) * 1000
        for i, u in enumerate(us):
            d = units[u]
            out[u] = dict(x=d["diam"], ff=sv[i], rate=rate[i], bsl=sb[i], layer=d["layer"], animal=d["animal"], pen=d["pen"])
    return {u: out[u] for u in ids}


def _shared_job(job):
    claim, k, reading = job
    return measure_shared(*_shared_job.data, reading, rng(claim, k))


def measure_shared_all(units, ids, claim, runs):
    """measure_shared for each run (k, reading), in parallel, each with the generator of the claim plus k."""
    _shared_job.data = units, ids  # inherited by the forked workers
    with multiprocessing.get_context("fork").Pool(4) as pool:
        return pool.map(_shared_job, [(claim, *r) for r in runs], chunksize=1)


def _cv_job(job):
    """Fivefold cross-validated leave-neuron-out error (Yu et al. 2009): each unit of the held-out trials is predicted from the
    others with the model fitted to the training trials. Error averaged over folds."""
    X, factors, seed, folds, tol = job
    g = np.random.default_rng(seed)
    order = g.permutation(X.shape[1])
    errors = []
    for f in range(folds):
        test = order[f::folds]
        train = np.setdiff1d(order, test)
        A = X[:, train]
        ok = A.var(1) > 0
        L = np.zeros((len(X), factors))
        ph = np.full(len(X), 1e-6)
        d = A.mean(1)
        if ok.sum() > 1:
            q = min(factors, ok.sum())
            l, p, _ = fit_fa(A[ok], g.standard_normal((ok.sum(), q)), tol, 20000)
            L[np.ix_(ok, np.arange(q))] = l
            ph[ok] = p
        C = L @ L.T + np.diag(ph)
        Y = X[:, test] - d[:, None]
        e = np.empty_like(Y)
        for i in range(len(X)):
            o = np.arange(len(X)) != i
            e[i] = Y[i] - C[i, o] @ np.linalg.solve(C[np.ix_(o, o)], Y[o])
        errors.append(np.sqrt(np.mean(e ** 2)))
    return np.mean(errors)


def cross_validate(units, ids, reading, seed, max_factors, folds=5, tol=1e-8, same_folds=True):
    """Error by layer: array (penetration, diameter, factors), diameters aligned on DIAMETERS.

    same_folds: every number of factors is tested on the same division of the trials, as in the toolbox of Yu et al. (2009), whose
    neuralTraj.m resets the state of the random numbers before it draws the folds (public copy named in M10)."""
    width, stim, _, root = FA_READINGS[reading]
    groups = pd.DataFrame([(u, units[u]["pen"], units[u]["layer"]) for u in ids], columns=["unit", "pen", "layer"])
    pens = sorted(groups.pen.unique())
    jobs, where = [], []
    for (pen, layer), g in groups.groupby(["pen", "layer"]):
        r = np.stack([units[u]["raster"] for u in g.unit])
        n = r.shape[2]
        for s in range(n):
            X = fa_input(r[:, :, s], *stim, width, root)
            first = len(jobs)
            for q in range(1, min(max_factors[layer], len(X)) + 1):
                jobs.append((X, q, seed + 1000 * (first if same_folds else len(jobs)), folds, tol))
                where.append((layer, pens.index(pen), s + len(DIAMETERS) - n, q - 1))
    with multiprocessing.get_context("fork").Pool(4) as pool:
        done = pool.map(_cv_job, jobs, chunksize=20)
    out = {l: np.full((len(pens), len(DIAMETERS), max_factors[l]), np.nan) for l in max_factors}
    for (l, i, j, k), v in zip(where, done):
        out[l][i, j, k] = v
    return out


# ---------------------------------------------------------------- judging a claim under several tables

SEEDS = (0, 1000, 2000, 3000, 4000)


OUTCOMES = {}  # (claim, reading) -> outcome by table, for the overview at the end of a notebook


def judge_all(claim, judge, tables, label=""):
    """Runs judge(table, generator) for every table and prints one column per table. A table named 'seed+k' gets the claim's
    seed plus k (its fits were started from 1234 + k); all others get the claim's own seed."""
    out = {}
    for name, t in tables.items():
        k = int(name.split("+")[1]) if name.startswith("seed+") else 0
        verdict, numbers = judge(t, rng(claim, k))
        out[name] = {"OUTCOME": verdict, **numbers}
    OUTCOMES[claim, label] = {name: v["OUTCOME"] for name, v in out.items()}
    print(pd.DataFrame(out).to_string())


def overview():
    """Every outcome computed in the notebook, by claim, reading and table."""
    t = pd.DataFrame(OUTCOMES).T.fillna("")
    t.index.names = ["claim", "reading"]
    print(t.replace({"reproduced": "repr.", "NOT": "NOT", "partial": "part."}).to_string())


def by_layer(t, column):
    return {l: t.loc[t.layer == l, column].to_numpy(float) for l in LAYERS if (t.layer == l).any()}


def fmt(p):
    """A p-value of 0 comes from a bootstrap in which none of the 9999 or 10000 resamples was beyond the observed value."""
    return f"{p:.4f}" if p >= 1e-4 else f"{p:.0e}" if p > 0 else "<0.0001"


def close(values, expected, tolerance):
    return [bool(abs(v - e) <= tol + 1e-12) for v, e, tol in zip(values, expected, tolerance)]


def grade(full, partial):
    return "reproduced" if full else "partial" if partial else "NOT"
