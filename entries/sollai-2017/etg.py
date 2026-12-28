"""Loading, waveform measures and statistics for the UniCA ElectroTastegram Database (PROP).

Sollai, Melis, Pani, Cosseddu, Usai, Crnjar, Bonfiglio & Tomassini Barbarossa (2017),
Sci. Rep. 7, 40353, doi:10.1038/srep40353, tested on PHYSIONET:unicaprop version 1.0.0
(doi:10.13026/c2bh3h).

Each WFDB record d1 to d39 holds one subject: one channel in mV, 53248 samples at 2048 Hz (26 s),
and a header comment with gender and PROP taster category. The project page says the signals were
already low-pass filtered (86th order equiripple FIR, 6 Hz) and run from about 6 s before PROP
application to about 20 s after it. Records are read with wfdb (pn_dir pinned to the version) and
the bytes of every file are checked against the version's SHA256SUMS.txt. Nothing is written to disk.

Where the parameters come from:

- Filtering. Not repeated: the deposited signals are the filtered ones (project page, "Data
  Collection"); claims file, (O1), says the filter design cannot change the outcome.
- Two-exponential fit f(t) = a exp(bt) + c exp(dt) over 15 s from time zero and the maximum
  absolute value of its first derivative: paper, Methods, "Electrophysiological recordings from
  the tongue", last paragraph. The starting values of the fit are a standard choice (a grid over
  b and d with a and c solved by least squares, then refined); they only find the least-squares fit.
- Time zero, claims file (O2). Reading (a), stimulus application, is not marked in the data; the
  project page's "about 6 seconds" is used (`NOMINAL_ONSET_S`). Reading (b), the onset of the
  negative deflection, needs an onset rule, which the paper does not give; `detect_onset` is an
  assumption: the descent rate (over 50 ms) first reaches `ONSET_CROSS_FRAC` of its peak between
  3 and 12 s, and the onset is the last sample before that where it is under `ONSET_SLOPE_FRAC` of
  the peak. The notebook shows the effect of these fractions.
- Baseline, claims file (O3a): the paper's 15 s baseline is not in the files; the mean from 0.5 s
  (after the edge transient that some records show in their first samples) to 0.25 s before the
  detected onset is used. (O3b): the value at time zero. Amplitude window (O3a): the 15 s after
  time zero; (O3c): to the end of the record (about 20 s after application, not 45 s).
- Depolarization rate at 2.5, 5, 10 and 15 s, claims file (O4): (a) amplitude over time, (b)
  change since the previous time point over the interval, (c) derivative of the fit.
- Statistics: one-way ANOVA, Newman-Keuls and Duncan's tests, and repeated measures ANOVA with
  Greenhouse-Geisser and Huynh-Feldt corrections, as in the Methods, "Statistical analyses"
  (STATISTICA 7). Post hoc p values are those of the studentized range for the number of means a
  pair spans in the ordered set (Newman-Keuls) and Duncan's protection level 1-(1-alpha)^(r-1). For
  the cells of a repeated measures design, STATISTICA orders all group-by-time cell means together;
  `rm_posthoc` does that (`span="all"`) or orders only the means compared within one group or one
  time (`span="within"`); comparisons within a group use the time-by-subject error and comparisons
  between groups the pooled error with Satterthwaite degrees of freedom. These are assumptions on
  how STATISTICA was used, which the paper does not state.
"""

from __future__ import annotations

import hashlib
import re

import fsspec
import numpy as np
import pandas as pd
import wfdb
from scipy import optimize, stats

SLUG, VERSION = "unicaprop", "1.0.0"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"
SHA256SUMS_SHA256 = "c2cab8879eebf031e9eac3b9f4ffe7ec6857a82df7c89b3949a101927a411eb2"  # targets/physionet.json
FS = 2048
NOMINAL_ONSET_S = 6.0      # project page: recorded "from about 6 seconds before the application of the stimulus"
BASELINE_START_S = 0.5     # standard choice: skip the edge transient in the first samples
ONSET_SEARCH_FROM_S = 3.0  # assumption: no deflection starts before 3 s (checked in the notebook)
ONSET_SEARCH_TO_S = 12.0   # assumption: the steepest fall is within 6 s of the nominal application
ONSET_CROSS_FRAC = 0.3     # assumption, see module docstring
ONSET_SLOPE_FRAC = 0.1     # assumption, see module docstring
FIT_S = 15.0               # paper: fit "from the beginning of depolarization up to the next 15 s"
TIMES_S = (2.5, 5.0, 10.0, 15.0)  # paper: values at 2.5, 5, 10 and 15 s
GROUPS = ("NT", "MT", "ST")


def _read(path: str) -> bytes:
    with fsspec.open(BASE + path, "rb", block_size=2**20) as f:
        return f.read()


def checksums() -> dict[str, str]:
    """SHA-256 of every file of the version, from its SHA256SUMS.txt (itself checked)."""
    data = _read("SHA256SUMS.txt")
    got = hashlib.sha256(data).hexdigest()
    if got != SHA256SUMS_SHA256:
        raise ValueError(f"SHA256SUMS.txt has SHA-256 {got}, not {SHA256SUMS_SHA256}")
    return {p: h for h, p in (line.split(maxsplit=1) for line in data.decode().splitlines() if line.strip())}


def load() -> tuple[pd.DataFrame, np.ndarray, pd.DataFrame]:
    """Read every record. Returns (subjects table, signals in mV of shape (n, samples), file hashes)."""
    sums = checksums()
    names = _read("RECORDS").decode().split()
    files = [("RECORDS", _read("RECORDS"))]
    rows, signals = [], []
    for name in names:
        for ext in (".hea", ".dat"):
            files.append((name + ext, _read(name + ext)))
        rec = wfdb.rdrecord(name, pn_dir=f"{SLUG}/{VERSION}")
        comment = " ".join(rec.comments)
        m = re.search(r"Gender:\s*(\S+)\s*-\s*Prop Taster Category:\s*(\S+)", comment)
        rows.append({"record": name, "gender": m.group(1), "category": m.group(2), "fs": rec.fs,
                     "n_samples": rec.sig_len, "units": rec.units[0], "n_channels": rec.n_sig,
                     "comment": comment})
        signals.append(rec.p_signal[:, 0])
    hashes = pd.DataFrame([{"file": p, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest(),
                            "matches_SHA256SUMS": hashlib.sha256(b).hexdigest() == sums.get(p)}
                           for p, b in files])
    return pd.DataFrame(rows), np.vstack(signals), hashes


# ---------------------------------------------------------------- waveform measures

def detect_onset(x: np.ndarray, cross_frac: float = ONSET_CROSS_FRAC, slope_frac: float = ONSET_SLOPE_FRAC) -> float:
    """Onset of the negative deflection in seconds (assumption; see module docstring)."""
    i0, i1 = int(ONSET_SEARCH_FROM_S * FS), int(ONSET_SEARCH_TO_S * FS)
    lag = int(0.05 * FS)
    rate = np.zeros_like(x)
    rate[lag:] = -(x[lag:] - x[:-lag]) / 0.05          # descent rate over 50 ms, mV/s, positive when falling
    rate = np.roll(rate, -lag // 2)                    # centre the 50 ms difference on its midpoint
    peak = rate[i0:i1].max()
    cross = i0 + int(np.flatnonzero(rate[i0:i1] >= cross_frac * peak)[0])
    j = cross
    while j > i0 and rate[j] >= slope_frac * peak:
        j -= 1
    return j / FS


def baseline(x: np.ndarray, onset_s: float) -> float:
    """Mean from BASELINE_START_S to 0.25 s before the detected onset (O3a)."""
    return float(x[int(BASELINE_START_S * FS):int((onset_s - 0.25) * FS)].mean())


def fit_exp2(x: np.ndarray, t0_s: float, span_s: float = FIT_S) -> dict:
    """Least-squares fit of a exp(bt) + c exp(dt) to x over span_s from t0_s (t in s from t0_s).

    Returns the parameters, the fit's maximum absolute derivative (mV/s) and where it falls."""
    i0 = int(round(t0_s * FS))
    y = x[i0:i0 + int(span_s * FS) + 1]
    t = np.arange(len(y)) / FS

    def lin(b, d):
        A = np.column_stack([np.exp(b * t), np.exp(d * t)])
        coef, *_ = np.linalg.lstsq(A, y, rcond=None)
        return coef, float(((A @ coef - y) ** 2).sum())

    best = None
    grid = [-20, -8, -4, -2, -1, -0.5, -0.2, -0.05, 0.0, 0.02, 0.05]
    for b in grid:
        for d in grid:
            if d <= b:
                continue
            coef, sse = lin(b, d)
            if best is None or sse < best[0]:
                best = (sse, coef[0], b, coef[1], d)

    def f(tt, a, b, c, d):
        return a * np.exp(b * tt) + c * np.exp(d * tt)

    p0 = best[1:]
    try:
        p, _ = optimize.curve_fit(f, t, y, p0=p0, maxfev=20000)
        sse = float(((f(t, *p) - y) ** 2).sum())
        if not np.isfinite(sse) or sse > best[0]:
            p, sse = np.array(p0), best[0]
    except RuntimeError:
        p, sse = np.array(p0), best[0]
    a, b, c, d = p
    deriv = a * b * np.exp(b * t) + c * d * np.exp(d * t)
    k = int(np.argmax(np.abs(deriv)))
    r2 = 1 - sse / float(((y - y.mean()) ** 2).sum())
    return {"a": a, "b": b, "c": c, "d": d, "max_abs_deriv": float(abs(deriv[k])),
            "t_max_deriv": float(t[k]), "r2": r2}


def measures(x: np.ndarray, t0_s: float, onset_s: float, base_reading: str) -> dict:
    """Amplitudes (positive mV for a fall) for one time zero and baseline reading.

    base_reading "a": baseline mean (O3a); "b": value at time zero (O3b)."""
    ref = baseline(x, onset_s) if base_reading == "a" else float(x[int(round(t0_s * FS))])
    i0 = int(round(t0_s * FS))
    amp15 = ref - x[i0:i0 + int(15 * FS) + 1].min()
    amp_end = ref - x[i0:].min()
    at = {s: float(ref - x[i0 + int(round(s * FS))]) for s in (0.0,) + TIMES_S}
    return {"amp_15s": float(amp15), "amp_to_end": float(amp_end), "amp_at": at}


def peak_descent_rate(x: np.ndarray, t0_s: float, span_s: float = FIT_S) -> tuple[float, float]:
    """Largest descent rate (mV/s, over 50 ms) of the deposited signal within span_s from t0_s,
    and where it falls (s from t0_s). Model-free check of the fit's maximum derivative."""
    lag = int(0.05 * FS)
    i0 = int(round(t0_s * FS))
    seg = x[i0:i0 + int(span_s * FS) + 1 + lag]
    rate = -(seg[lag:] - seg[:-lag]) / 0.05
    k = int(np.argmax(rate))
    return float(rate[k]), float((k + lag / 2) / FS)


def fit_deriv(fit: dict, s: float) -> float:
    """Derivative of a fit at s seconds after the fit's start."""
    return float(fit["a"] * fit["b"] * np.exp(fit["b"] * s) + fit["c"] * fit["d"] * np.exp(fit["d"] * s))


def rates(amp_at: dict, fit: dict, reading: str, shift_s: float = 0.0) -> dict:
    """Depolarization rate (mV/s) at 2.5, 5, 10 and 15 s under (O4) reading a, b or c.

    amp_at holds the amplitudes at time zero (key 0.0) and at TIMES_S.

    shift_s is the time zero of the time points minus the start of the fit (reading O2c)."""
    if reading == "a":
        return {s: amp_at[s] / s for s in TIMES_S}
    if reading == "b":
        out = {}
        for s, s_prev in zip(TIMES_S, (0.0,) + TIMES_S[:-1]):
            out[s] = (amp_at[s] - amp_at[s_prev]) / (s - s_prev)   # from the amplitude at time zero
        return out
    return {s: -fit_deriv(fit, s + shift_s) for s in TIMES_S}   # a fall gives a positive rate


def subject_table(X: np.ndarray, onsets: np.ndarray, o2: str, o3: str, records=None) -> pd.DataFrame:
    """Per-subject measures under one reading of time zero (O2 a, b, c) and amplitude (O3 a, b, c).

    O2: a, fit and time points from NOMINAL_ONSET_S; b, both from the detected onset; c, fit from
    the onset and time points from NOMINAL_ONSET_S. O3: a, baseline mean and 15 s window; b,
    value at time zero and 15 s window; c, baseline mean and window to the end of the record."""
    rows = []
    for i, x in enumerate(X):
        fit0 = NOMINAL_ONSET_S if o2 == "a" else onsets[i]
        tp0 = onsets[i] if o2 == "b" else NOMINAL_ONSET_S
        fit = fit_exp2(x, fit0)
        m = measures(x, tp0, onsets[i], "b" if o3 == "b" else "a")
        row = {"record": None if records is None else records[i], "onset_s": onsets[i], "fit_start_s": fit0,
               "time_zero_s": tp0, "amplitude": m["amp_to_end"] if o3 == "c" else m["amp_15s"],
               "max_deriv": fit["max_abs_deriv"], "t_max_deriv": fit["t_max_deriv"], "fit_r2": fit["r2"],
               "fit_a": fit["a"], "fit_b": fit["b"], "fit_c": fit["c"], "fit_d": fit["d"]}
        row["peak_rate"], row["t_peak_rate"] = peak_descent_rate(x, fit0)
        for s in TIMES_S:
            row[f"amp_{s:g}"] = m["amp_at"][s]
        for r in "abc":
            for s, v in rates(m["amp_at"], fit, r, tp0 - fit0).items():
                row[f"rate{r}_{s:g}"] = v
        rows.append(row)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- statistics

def oneway(values: pd.Series, groups: pd.Series) -> dict:
    """One-way ANOVA with Levene's test of homogeneity (mean-centred, which decides the post hoc
    test in the notebook) and the median-centred Brown-Forsythe variant (reported only)."""
    levels = [g for g in GROUPS if g in set(groups)] or sorted(set(groups))
    samples = [values[groups == g].to_numpy(float) for g in levels]
    F, p = stats.f_oneway(*samples)
    n = sum(len(s) for s in samples)
    lev = stats.levene(*samples, center="mean")
    bf = stats.levene(*samples, center="median")
    return {"F": float(F), "p": float(p), "df": (len(samples) - 1, n - len(samples)),
            "levene_p": float(lev.pvalue), "brown_forsythe_p": float(bf.pvalue),
            "means": {g: float(s.mean()) for g, s in zip(levels, samples)},
            "n": {g: len(s) for g, s in zip(levels, samples)}}


def _range_p(q: float, r: int, df: float, method: str) -> float:
    p = float(stats.studentized_range.sf(q, r, df)) if r >= 2 else 1.0
    if method == "duncan":
        return 1 - (1 - p) ** (1 / (r - 1))
    return p


def _stepdown(rows: list[dict], pos: dict) -> None:
    """Newman-Keuls / Duncan stopping rule: a pair is not significant when a pair that spans it
    in the ordered set is not, so each p becomes the largest p of the pairs that contain it.
    pos maps each mean's key to its rank in the ordered set; rows have keys "k1", "k2", "p"."""
    for r in rows:
        r["p_raw"] = r["p"]
    for r in rows:
        lo, hi = sorted((pos[r["k1"]], pos[r["k2"]]))
        r["p"] = max(q["p_raw"] for q in rows
                     if min(pos[q["k1"]], pos[q["k2"]]) <= lo and max(pos[q["k1"]], pos[q["k2"]]) >= hi)


def posthoc(values: pd.Series, groups: pd.Series, method: str = "snk") -> pd.DataFrame:
    """Pairwise Newman-Keuls ("snk") or Duncan ("duncan") p values after a one-way ANOVA, with the
    step-down stopping rule applied (p_raw is the p before it)."""
    levels = [g for g in pd.unique(groups)]
    means = values.groupby(groups).mean()
    ns = values.groupby(groups).size()
    resid = values - groups.map(means)
    df = len(values) - len(levels)
    mse = float((resid ** 2).sum() / df)
    order = list(means.sort_values().index)
    out = []
    for i, g1 in enumerate(order):
        for g2 in order[i + 1:]:
            r = order.index(g2) - order.index(g1) + 1
            se = np.sqrt(mse / 2 * (1 / ns[g1] + 1 / ns[g2]))
            q = abs(means[g2] - means[g1]) / se
            out.append({"pair": f"{g1} vs {g2}", "k1": g1, "k2": g2, "mean_1": means[g1], "mean_2": means[g2],
                        "diff": means[g2] - means[g1], "r": r, "q": q, "p": _range_p(q, r, df, method)})
    _stepdown(out, {g: i for i, g in enumerate(order)})
    return pd.DataFrame(out).drop(columns=["k1", "k2"])


def pair_p(table: pd.DataFrame, g1: str, g2: str) -> float:
    m = table[(table.pair == f"{g1} vs {g2}") | (table.pair == f"{g2} vs {g1}")]
    return float(m.p.iloc[0])


def rm_anova(Y: np.ndarray, groups: np.ndarray) -> dict:
    """Mixed ANOVA: Y (subjects x times), one between factor. Returns the group, time and
    interaction tests with Greenhouse-Geisser and Huynh-Feldt corrections."""
    groups = np.asarray(groups)
    levels = [g for g in pd.unique(groups)]
    N, k = Y.shape
    a = len(levels)
    grand = Y.mean()
    ss_total = ((Y - grand) ** 2).sum()
    subj_means = Y.mean(axis=1)
    ss_subjects = k * ((subj_means - grand) ** 2).sum()
    ss_group = sum(k * (groups == g).sum() * (Y[groups == g].mean() - grand) ** 2 for g in levels)
    ss_s_g = ss_subjects - ss_group
    time_means = Y.mean(axis=0)
    ss_time = N * ((time_means - grand) ** 2).sum()
    ss_cells = sum((groups == g).sum() * ((Y[groups == g].mean(axis=0) - grand) ** 2).sum() for g in levels)
    ss_gxt = ss_cells - ss_group - ss_time
    ss_within = ss_total - ss_subjects
    ss_txs = ss_within - ss_time - ss_gxt
    df_g, df_sg = a - 1, N - a
    df_t, df_gt, df_ts = k - 1, (a - 1) * (k - 1), (N - a) * (k - 1)
    ms_sg, ms_ts = ss_s_g / df_sg, ss_txs / df_ts
    # Pooled within-group covariance of the repeated measures, for epsilon.
    S = sum(np.cov(Y[groups == g].T, ddof=1) * ((groups == g).sum() - 1) for g in levels) / (N - a)
    C = np.eye(k) - 1 / k
    Sc = C @ S @ C
    eps_gg = np.trace(Sc) ** 2 / ((k - 1) * np.trace(Sc @ Sc))
    eps_hf = min(1.0, (N * (k - 1) * eps_gg - 2) / ((k - 1) * (N - a - (k - 1) * eps_gg)))
    # Mauchly's test of sphericity on orthonormal contrasts.
    Q = np.linalg.qr(np.column_stack([np.ones(k), np.eye(k)[:, :k - 1]]))[0][:, 1:]
    T = Q.T @ S @ Q
    p_ = k - 1
    W = np.linalg.det(T) / (np.trace(T) / p_) ** p_
    nu = N - a
    f = 1 - (2 * p_ ** 2 + p_ + 2) / (6 * p_ * nu)
    chi2 = -nu * f * np.log(W)
    mauchly_p = float(stats.chi2.sf(chi2, p_ * (p_ + 1) / 2 - 1))
    F_g = (ss_group / df_g) / ms_sg
    F_t = (ss_time / df_t) / ms_ts
    F_gt = (ss_gxt / df_gt) / ms_ts
    out = {"group": {"F": F_g, "df": (df_g, df_sg), "p": float(stats.f.sf(F_g, df_g, df_sg))},
           "eps_gg": float(eps_gg), "eps_hf": float(eps_hf), "mauchly_W": float(W), "mauchly_p": mauchly_p,
           "ms_sg": ms_sg, "ms_ts": ms_ts, "df_sg": df_sg, "df_ts": df_ts}
    for name, F, df1 in (("time", F_t, df_t), ("interaction", F_gt, df_gt)):
        d = {"F": float(F), "df": (df1, df_ts), "p": float(stats.f.sf(F, df1, df_ts))}
        for label, e in (("gg", eps_gg), ("hf", eps_hf)):
            d[f"df_{label}"] = (df1 * e, df_ts * e)
            d[f"p_{label}"] = float(stats.f.sf(F, df1 * e, df_ts * e))
        out[name] = d
    return out


def rm_posthoc(Y: np.ndarray, groups: np.ndarray, times=TIMES_S, span: str = "all",
               method: str = "snk") -> pd.DataFrame:
    """Newman-Keuls (or Duncan) tests on the group-by-time cells of a mixed design.

    Within a group (successive times) the error is the time-by-subject mean square; between
    groups at one time it is the pooled within-cell mean square with Satterthwaite degrees of
    freedom. span "all" counts the means a pair spans among all cell means (STATISTICA's ordering);
    span "within" among the means of that group (times) or that time (groups). The step-down
    stopping rule is applied under "within", where every pair in the ordered set has the same
    error term; under "all" the pairs that enclose a comparison include cells that differ in both
    group and time, which have no error term in this scheme, so p is the pair's own (p_raw = p)."""
    groups = np.asarray(groups)
    levels = [g for g in GROUPS if g in set(groups)] or list(pd.unique(groups))
    aov = rm_anova(Y, groups)
    k = Y.shape[1]
    ms_ts, df_ts, ms_sg, df_sg = aov["ms_ts"], aov["df_ts"], aov["ms_sg"], aov["df_sg"]
    ms_pool = (ms_sg + (k - 1) * ms_ts) / k
    df_pool = (ms_sg + (k - 1) * ms_ts) ** 2 / (ms_sg ** 2 / df_sg + ((k - 1) * ms_ts) ** 2 / df_ts)
    cells = {(g, ti): Y[groups == g, j].mean() for g in levels for j, ti in enumerate(times)}
    n = {g: int((groups == g).sum()) for g in levels}
    order_all = sorted(cells, key=cells.get)
    rows = []

    def span_r(c1, c2, pool):
        o = sorted(pool, key=cells.get)
        return abs(o.index(c1) - o.index(c2)) + 1

    def pairs(pool, label, se_of, df):
        """Every pair of cells in pool; the step-down rule is applied within pool under span "within"."""
        o = sorted(pool, key=cells.get)
        out = []
        for i, c1 in enumerate(o):
            for c2 in o[i + 1:]:
                r = span_r(c1, c2, order_all if span == "all" else pool)
                q = abs(cells[c2] - cells[c1]) / se_of(c1, c2)
                out.append({"k1": c1, "k2": c2, "r": r, "q": q, "p": _range_p(q, r, df, method)})
        if span == "within":
            _stepdown(out, {c: i for i, c in enumerate(o)})
        return {frozenset((x["k1"], x["k2"])): x for x in out}

    for g in levels:
        got = pairs([(g, t) for t in times], g, lambda c1, c2: np.sqrt(ms_ts / n[g]), df_ts)
        for t1, t2 in zip(times[:-1], times[1:]):
            c1, c2 = (g, t1), (g, t2)
            x = got[frozenset((c1, c2))]
            rows.append({"kind": "time", "group": g, "a": t1, "b": t2, "mean_a": cells[c1], "mean_b": cells[c2],
                         "r": x["r"], "q": x["q"], "df": df_ts, "p": x["p"], "p_raw": x.get("p_raw", x["p"])})
    for ti in times:
        got = pairs([(g, ti) for g in levels], ti,
                    lambda c1, c2: np.sqrt(ms_pool / 2 * (1 / n[c1[0]] + 1 / n[c2[0]])), df_pool)
        for i, g1 in enumerate(levels):
            for g2 in levels[i + 1:]:
                c1, c2 = (g1, ti), (g2, ti)
                x = got[frozenset((c1, c2))]
                rows.append({"kind": "group", "group": ti, "a": g1, "b": g2, "mean_a": cells[c1],
                             "mean_b": cells[c2], "r": x["r"], "q": x["q"], "df": df_pool, "p": x["p"],
                             "p_raw": x.get("p_raw", x["p"])})
    return pd.DataFrame(rows)
