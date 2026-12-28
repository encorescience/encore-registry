"""Loading and measures for PHYSIONET:rr-interval-healthy-subjects, version 1.0.0 (doi:10.13026/51yd-d219).

Labels M1 to M5 and O1 to O9 are those of the opening comment of claims/garavaglia-2021.yaml. "Procedure"
is the methods section of the paper, doi:10.1371/journal.pone.0255894.

Where each parameter comes from:
- time-domain indices: M1 (Procedure, "The following linear indices"), on the complete series, no detrending.
- power laws: M2, least squares on log10(index) against log10(age); separate lines at 12 years.
- DFA: M4 (Procedure, steps 1 to 5); ranges 5 to 10, 10 to 50, 50 to 200; every integer s (O7, standard choice).
- beta: M5 (Procedure, Eq 1 paragraph), 4096-point segments; frequency range by the three readings of O5; no
  taper, incomplete last segment dropped, every FFT bin with equal weight (O6).
- gap rule for the comparison databases: ASSUMPTION. An interval between beats above GAP_S = 3 s is an artifact gap.
  The value is borrowed from Table 1 of the paper (nighttime pauses < 3 s), a clinical criterion for a normal record
  and not a rule for artifacts; the notebook repeats the selection with 2 to 10 s. The limits, at most 8% artifacts
  and none above 20 s, are the archive's statement of the quality criteria (O9 a).
- minimum: the two readings of O8. The vertex of the two joined lines is searched on a grid of 400 points in
  log10(age) between the third lowest and the third highest distinct age, a standard choice (each side keeps at
  least two distinct ages beyond the vertex).
"""

import hashlib
import io
import re
import time
import urllib.request
import warnings
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy import stats

SLUG, VERSION = "rr-interval-healthy-subjects", "1.0.0"
# SHA-256 of each version's SHA256SUMS.txt; that file gives the SHA-256 of every data file.
SUMS = {
    "rr-interval-healthy-subjects": "569d6d3e4f9b33fbe22400341cfbc84e273dd12b90a294c81da431ef5d0e745e",
    "nsr2db": "8c4a45bc0cfcee86ac3427425d3e82d0194242de289d9efa7df99d823d50b4f9",
    "nsrdb": "69d41157fa37a69238772ae737bb1777ebfcaf3b2bdb8ade039d8f88ccaf58f7",
}
RANGES = {"alpha0": (5, 10), "alpha1": (10, 50), "alpha2": (50, 200)}
SEGMENT = 4096
CUT = 12.0
GAP_S = 3.0
BEATS = list("NLRBAaJSVrFejnE/fQ?")  # WFDB beat annotation codes


def fetch(path, slug=SLUG, version=VERSION, tries=4):
    """Bytes of one file of a pinned PhysioNet version, read into memory."""
    for k in range(tries):
        try:
            with urllib.request.urlopen(f"https://physionet.org/files/{slug}/{version}/{path}", timeout=120) as r:
                return r.read()
        except OSError:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def checksums(slug=SLUG, version=VERSION):
    """{path: sha256} of a version, from its SHA256SUMS.txt (itself checked when its hash is pinned above)."""
    raw = fetch("SHA256SUMS.txt", slug, version)
    digest = hashlib.sha256(raw).hexdigest()
    if slug in SUMS and digest != SUMS[slug]:
        raise ValueError(f"SHA256SUMS.txt of {slug} {version} changed: {digest}")
    return {line.split(maxsplit=1)[1].strip(): line.split()[0] for line in raw.decode().splitlines() if line.strip()}


def fetch_checked(path, sums, slug=SLUG, version=VERSION):
    raw = fetch(path, slug, version)
    if hashlib.sha256(raw).hexdigest() != sums[path]:
        raise ValueError(f"SHA-256 of {slug}/{version}/{path} differs from SHA256SUMS.txt")
    return raw


def parse_series(raw):
    """RR intervals in ms, one per line, and the tokens that are not numbers."""
    tokens = raw.decode("latin1").split()
    good = [t for t in tokens if re.fullmatch(r"\d+(\.\d+)?", t)]
    return np.array(good, dtype=float), [t for t in tokens if not re.fullmatch(r"\d+(\.\d+)?", t)]


def load_volunteers():
    """info (file, age, sex), {id: RR in ms}, {id: tokens that are not numbers}, {id: sha256}. Every file is checked."""
    sums = checksums()
    info = pd.read_csv(io.BytesIO(fetch_checked("patient-info.csv", sums)))
    info.columns = ["file", "age", "sex"]
    names = sorted(p for p in sums if re.fullmatch(r"\d+\.txt", p))
    with ThreadPoolExecutor(8) as pool:
        raws = list(pool.map(lambda p: fetch_checked(p, sums), names))
    series, odd = {}, {}
    for name, raw in zip(names, raws):
        series[int(name[:-4])], odd[int(name[:-4])] = parse_series(raw)
    return info, series, odd, {int(n[:-4]): sums[n] for n in names}


def _load_beats(job):
    import wfdb

    slug, record, ext, sums = job
    for suffix in (".hea", "." + ext):
        fetch_checked(record + suffix, sums, slug)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FutureWarning)
        header = wfdb.rdheader(record, pn_dir=f"{slug}/1.0.0")
        ann = wfdb.rdann(record, ext, pn_dir=f"{slug}/1.0.0")
    comment = " ".join(header.comments)
    age = re.search(r"\d+(\.\d+)?", comment)
    sex = re.search(r"\b([MF])\b", comment)
    beat = np.isin(np.array(ann.symbol), BEATS)
    rr = np.diff(np.asarray(ann.sample)[beat]) / header.fs * 1000
    rr = rr[rr > 0]
    return {"db": slug, "record": record, "comment": comment, "age": float(age.group()) if age else np.nan,
            "sex": sex.group(1) if sex else np.nan, "hours": rr.sum() / 3.6e6, "rr_all": rr, **cut_gaps(rr)}


def cut_gaps(rr, gap_s=GAP_S):
    """The series without its gaps, the share of time in gaps and the longest interval."""
    gap = rr > 1000 * gap_s
    return {"gap_pct": 100 * rr[gap].sum() / rr.sum(), "longest_s": rr.max() / 1000, "rr": rr[~gap]}


def load_comparison():
    """RR series of the two PhysioNet databases of the paper (its references 55 and 56), gaps cut out."""
    jobs = []
    for slug, ext in (("nsr2db", "ecg"), ("nsrdb", "atr")):
        sums = checksums(slug, "1.0.0")
        jobs += [(slug, r, ext, sums) for r in fetch_checked("RECORDS", sums, slug, "1.0.0").decode().split()]
    with ThreadPoolExecutor(8) as pool:
        return list(pool.map(_load_beats, jobs))


# ---- Measures of one series -------------------------------------------------------------------------------------

def time_domain(rr):
    d = np.diff(rr)
    return {"rr": rr.mean(), "sdrr": rr.std(ddof=1), "rmssd": np.sqrt(np.mean(d**2)), "pnn50": np.mean(np.abs(d) > 50)}


def fluctuation(profile, s, m):
    """F_m(s) of DFA: floor(N/s) windows from the start, polynomial of degree m in each, root of the mean variance."""
    n = len(profile) // s
    y = profile[: n * s].reshape(n, s)
    y = y - y.mean(axis=1, keepdims=True)
    q, _ = np.linalg.qr(np.vander(np.linspace(-1, 1, s), m + 1))
    return np.sqrt(np.mean((y - (y @ q) @ q.T) ** 2))


def loglog_slope(x, y):
    r = stats.linregress(np.log10(x), np.log10(y))
    return r.slope, r.rvalue


def dfa(rr, m=1, scales=range(5, 201)):
    profile = np.cumsum(rr - rr.mean())
    return np.array(list(scales)), np.array([fluctuation(profile, s, m) for s in scales])


def alphas(s, f):
    out = {}
    for name, (lo, hi) in RANGES.items():
        k = (s >= lo) & (s <= hi)
        out[name] = loglog_slope(s[k], f[k])[0]
    return out


def spectrum(rr):
    """Mean power spectrum of successive 4096-point segments of the zero-mean series; frequency per beat."""
    x = rr - rr.mean()
    n = len(x) // SEGMENT
    p = np.abs(np.fft.rfft(x[: n * SEGMENT].reshape(n, SEGMENT), axis=1)) ** 2
    return np.fft.rfftfreq(SEGMENT)[1:], p.mean(axis=0)[1:]


def beta_fit(f, p, lo, hi):
    k = (f >= lo) & (f <= hi)
    slope, r = loglog_slope(f[k], p[k])
    return -slope, r


def betas(rr):
    f, p = spectrum(rr)
    out = {}
    out["beta_a"], out["beta_a_r"] = beta_fit(f, p, 2e-4, 5e-2)                       # O5 (a), per beat
    sec = rr.mean() / 1000
    out["beta_b"], _ = beta_fit(f, p, 2e-4 * sec, 5e-2 * sec)                          # O5 (b), Hz
    uppers = f[(f >= 1e-2) & (f <= 1e-1)]
    fits = [beta_fit(f, p, 2e-4, hi) for hi in uppers]                                 # O5 (c), best |R|
    best = int(np.argmax([abs(r) for _, r in fits]))
    out["beta_c"], out["beta_c_upper"] = fits[best][0], uppers[best]
    k = (f >= 2e-4) & (f <= 5e-2)                                                      # O6 variant, log bins
    b = np.floor(np.log10(f[k]) / 0.0167)
    g = pd.DataFrame({"b": b, "f": np.log10(f[k]), "p": p[k]}).groupby("b").agg({"f": "mean", "p": "mean"})
    out["beta_logbin"] = -stats.linregress(g.f, np.log10(g.p)).slope
    return out


def measure(rr):
    """Every index of one series. The suffix _m2 is DFA with m = 2, _log the O7 variant with about 20 log-spaced s."""
    out = {"n": len(rr), "hours": rr.sum() / 3.6e6, **time_domain(rr), **betas(rr)}
    s, f1 = dfa(rr, 1)
    out.update(alphas(s, f1))
    out.update({k + "_m2": v for k, v in alphas(*dfa(rr, 2)).items()})
    for name in ("alpha1", "alpha2"):
        lo, hi = RANGES[name]
        few = np.unique(np.round(np.geomspace(lo, hi, 20)).astype(int))
        out[name + "_log"] = loglog_slope(few, f1[few - 5])[0]
    return out


def measure_all(series, workers=4):
    keys = list(series)
    with ProcessPoolExecutor(workers) as pool:
        rows = list(pool.map(measure, [series[k] for k in keys], chunksize=4))
    return pd.DataFrame(rows, index=keys)


# ---- Fits over people -------------------------------------------------------------------------------------------

def ols(columns, y):
    """Least squares with an intercept. Returns coefficients (intercept first), two-sided p, SSE, residual df."""
    x = np.column_stack([np.ones(len(y)), *columns])
    coef, *_ = np.linalg.lstsq(x, y, rcond=None)
    sse, df = float(np.sum((y - x @ coef) ** 2)), len(y) - x.shape[1]
    se = np.sqrt(np.diag(np.linalg.inv(x.T @ x)) * sse / df)
    return coef, 2 * stats.t.sf(np.abs(coef / se), df), sse, df


def power_law(age, index):
    """y = A x^b by least squares on log10 values (M2). Values of 0 have no logarithm and are left out (O2)."""
    age, index = np.asarray(age, float), np.asarray(index, float)
    k = index > 0
    r = stats.linregress(np.log10(age[k]), np.log10(index[k]))
    n = int(k.sum())
    sse = float(np.sum((np.log10(index[k]) - r.intercept - r.slope * np.log10(age[k])) ** 2))
    return {"A": 10**r.intercept, "b": r.slope, "b_se": r.stderr, "R": r.rvalue, "p": r.pvalue, "N": n,
            "dropped": int((~k).sum()), "sd": np.sqrt(sse / (n - 2)), "SSE": sse}


def ancova(age, y, sex, product=False, quadratic=False):
    """Gender effect (male minus female) with log10(age) as covariate (O4). With the age by gender product, the F test
    of gender and product together."""
    la, male = np.log10(np.asarray(age, float)), (np.asarray(sex) == "M").astype(float)
    y = np.asarray(y, float)
    base = [la, la**2] if quadratic else [la]
    if not product:
        coef, p, _, df = ols([*base, male], y)
        half = stats.t.ppf(0.975, df) * abs(coef[-1]) / stats.t.isf(p[-1] / 2, df)
        return {"effect": coef[-1], "lo": coef[-1] - half, "hi": coef[-1] + half, "p": p[-1],
                "males": int(male.sum()), "females": int((1 - male).sum())}
    _, _, s0, d0 = ols(base, y)
    _, _, s1, d1 = ols([*base, male, la * male], y)
    f = (s0 - s1) / (d0 - d1) / (s1 / d1)
    return {"F": f, "p": stats.f.sf(f, d0 - d1, d1)}


def vertex_lines(age, y):
    """O8 (a): two joined lines in log10(age) with a free vertex, by least squares over a grid of vertices.

    p_before and p_after take the vertex as fixed, so they are somewhat too small. p_before_max and p_after_max are the
    largest p of each slope over every vertex in the 95% range."""
    la, y = np.log10(np.asarray(age, float)), np.asarray(y, float)
    distinct = np.unique(la)
    grid = np.linspace(distinct[2], distinct[-3], 400)
    sse = [ols([np.minimum(la - v, 0), np.maximum(la - v, 0)], y)[2] for v in grid]
    v = grid[int(np.argmin(sse))]
    coef, p, best, df = ols([np.minimum(la - v, 0), np.maximum(la - v, 0)], y)
    ok = grid[np.array(sse) <= best * (1 + stats.f.ppf(0.95, 1, df - 1) / (df - 1))]
    ps = np.array([ols([np.minimum(la - w, 0), np.maximum(la - w, 0)], y)[1][1:] for w in ok])
    return {"p_before_max": ps[:, 0].max(), "p_after_max": ps[:, 1].max(), "vertex": 10**v, "lo": 10 ** ok.min(), "hi": 10 ** ok.max(), "before": coef[1], "p_before": p[1],
            "after": coef[2], "p_after": p[2], "SSE": best}


def quadratic(age, y):
    """O8 (b): a quadratic in log10(age)."""
    la, y = np.log10(np.asarray(age, float)), np.asarray(y, float)
    coef, p, sse, _ = ols([la, la**2], y)
    return {"vertex": 10 ** (-coef[1] / (2 * coef[2])), "square": coef[2], "p_square": p[2], "SSE": sse,
            "residual_sd": np.sqrt(sse / (len(y) - 3))}


def minimum_grade(lines, quad):
    """The criterion of the three minimum claims, for each reading of O8. Partial allows one failure, not more."""
    def grade(minimum, *conditions):
        failed = sum(not c for c in conditions)
        return "not_reproduced" if not minimum or failed > 1 else ("partially_reproduced" if failed else "reproduced")

    return (grade(lines["before"] < 0 < lines["after"], lines["p_before"] < 0.05, lines["p_after"] < 0.05,
                  0.5 <= lines["vertex"] <= 2),
            grade(quad["square"] > 0, quad["p_square"] < 0.05, 0.5 <= quad["vertex"] <= 2))
