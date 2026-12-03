"""Loading and stride measures for PhysioNet taichidb 1.0.2 (Tai Chi, Physiological Complexity, and
Healthy Aging - Gait), for Gow et al. (2017), PLoS ONE 12(10): e0186212.

The files are streamed from https://physionet.org/files/taichidb/1.0.2/ (this project is served by
PhysioNet itself, not the S3 bucket) and checked against the version's SHA256SUMS.txt; nothing is
written to disk. A single-task record is a WFDB format-16 record of 6 channels at 1500 Hz: four EMG
channels and two footswitch channels, "RT FOOT" and "LT FOOT". Subject, group, visit and covariates
are in TCPCHA_Subjects.csv.

Where the parameters come from:

- Heel strikes (claims file, D1, a standard choice; Methods, Assessment of gait: "the initial and
  final foot contact times for each stride were determined"). The footswitch channels hold a few coded
  values, which no file describes, and the coding differs between records (-24573 and 32767;
  -25483, 25487 and 32767; -19661, 19661 and 32767; -16385 and 32767). Their order within each
  stride shows what they code: a negative value above -32767 when the heel alone touches, a
  positive value when the toe alone is loaded, and -32767 both in swing and, in most records,
  while heel and toe are both down (between a heel and a toe value). Swing is therefore a -32767
  run of at least 0.2 s that follows a toe value (toe-off), and a heel strike is the first sample
  of the next contact value after it, heel or toe, so that each stride gives one strike. The
  0.2 s is a choice made on the data (an assumption): the -32767 runs that follow a toe value are
  either toe dropouts within a stance, mostly a few milliseconds, or swing, mostly over 0.4 s;
  the notebook prints their durations (cell finding-footswitch-coding). Runs are not debounced;
  `debounce` merges runs shorter than a threshold into the run before them, and the notebook
  shows 20, 30 and 50 ms and a shortest swing of 0.1 and 0.3 s. The first
  version of this attempt took the first heel value after any toe value; that rule counted
  returns to the heel within a stance as strikes (verifier, round 1), and the notebook compares
  the two. Stride interval is the time between successive left heel strikes (Methods,
  Assessment of gait: "the time between subsequent heel-strikes from each participant's left
  foot").
- Five strides removed at each end (Methods, Assessment of gait: "5 strides at the beginning and
  end of a file were eliminated"); done before the filter, as the claims file reads it (D2).
- Discontinuity filter (Methods, Assessment of gait, paragraph 2): intervals more than 3 SD from
  the median of a centred moving window of 29 points are removed and the rest stitched; the SD
  uses intervals under 2 s. D2 is open: `sd_mode="global"` takes one SD of the walk's intervals
  under 2 s, `sd_mode="window"` the SD of the intervals under 2 s within the same window. At the
  ends of the series the window is truncated (a standard choice). A walk with more than 5% of
  its intervals removed is excluded (same passage).
- DFA (Methods, Detrended fluctuation analysis): non-overlapping boxes from the start of the
  series, a least-squares line in each box, F(n) the root mean square of the residuals, alpha the
  least-squares slope of log F(n) on log n, n from 16 to 58. Open, D3: `integrate="signed"` is
  the cumulative sum of deviations from the mean (refs 14, 15), `integrate="abs"` the sum of
  absolute deviations as printed. Open, D4: `boxes="all"` takes every integer from 16 to 58,
  `boxes="log"` ten sizes evenly spaced in log n, rounded to integers (ten is a standard choice).
- Gait speed (Methods, Detrended fluctuation analysis, last paragraph): the table's distance
  walked over its walking time. Where the table gives no time, speed is missing (an assumption:
  without those visits the cross-sectional result equals the paper's, 1.100 and 1.103 m/s,
  p = 0.929); `visit_table(fill_time=True)` takes 600 s, the 10-minute walk, as a variant.
"""

from __future__ import annotations

import hashlib
import io
import re
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests

SLUG, VERSION = "taichidb", "1.0.2"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"
SHA256SUMS_SHA = "179a4ef6905d98b2789b6ba1f0629967394767dd55fcb5b0c3d9452e014736e2"
FS = 1500

NONE = -32767       # the footswitch value during swing (and, in most records, flat foot)
DEBOUNCE = 0.0      # s, runs shorter than this are merged into the run before them (none)
MIN_SWING = 0.2     # s, shortest -32767 run taken as swing

TRIM = 5            # strides removed at each end
WINDOW = 29         # moving median window
N_SD = 3.0
SD_MAX_INTERVAL = 2.0
MAX_DISCONTINUITY = 0.05
BOX_MIN, BOX_MAX = 16, 58

_session = requests.Session()


def fetch(path: str, tries: int = 3) -> bytes:
    """Read one file whole and check its SHA-256 against the version's SHA256SUMS.txt; a failed
    or corrupted transfer is tried again, up to `tries` times, and then raises."""
    for i in range(tries):
        r = _session.get(BASE + path, timeout=600)
        b = r.content
        if path == "SHA256SUMS.txt" and r.ok:
            return b
        if r.ok and hashlib.sha256(b).hexdigest() == checksums()[path]:
            return b
    r.raise_for_status()
    raise ValueError(f"{path}: SHA-256 {hashlib.sha256(b).hexdigest()} differs from {checksums()[path]}")


_SUMS: dict | None = None


def checksums() -> dict:
    global _SUMS
    if _SUMS is None:
        b = fetch("SHA256SUMS.txt")
        if hashlib.sha256(b).hexdigest() != SHA256SUMS_SHA:
            raise ValueError("SHA256SUMS.txt differs from the one in the target list")
        _SUMS = {line.split(maxsplit=1)[1]: line.split()[0] for line in b.decode().splitlines() if line}
    return _SUMS


def load_subjects() -> pd.DataFrame:
    """TCPCHA_Subjects.csv with short column names and stripped labels; one row per visit."""
    t = pd.read_csv(io.BytesIO(fetch("TCPCHA_Subjects.csv")))
    t.columns = [c.strip() for c in t.columns]
    t = t.rename(columns={
        "Subj ID": "subject", "Gender": "gender", "Age": "age", "Visit": "visit",
        "Group (Control, Tai Chi, Master)": "group", "Random (Randomized or Expert/Master)": "random",
        "Height": "height", "Activity": "activity", "Education": "education", "BMI": "bmi",
        "Hallway length (Long, Short)": "hallway", "TrailA": "trail_a", "TrailB": "trail_b",
        "Trail_BARatio": "trail_ba", "Animals_C": "animals", "Supermarket_C": "supermarket",
        "Category_T": "category", "laps": "laps",
        "Enter the distance walked on the last incomplete lap:": "last_lap",
        "1. Distance walked:": "distance", "Time": "time"})
    for c in ("group", "random", "gender", "hallway", "visit"):
        t[c] = t[c].astype(str).str.strip()
    return t


def single_task_records() -> pd.DataFrame:
    """Single-task records, from the headers in SHA256SUMS.txt, with subject, visit and part
    parsed from the name. (RECORDS names two single-task records that are not among the files,
    S0735_ST_master_P1 and _P2, whose files are S0735_ST_V1_P1 and _P2.)

    Names are irregular: `_master` and `_er` for the experts' one visit, lower-case `v1`, and
    `_P1`/`_P2` where one walk is stored in two parts.
    """
    names = sorted(p[:-4] for p in checksums() if p.startswith("Single-task/") and p.endswith(".hea"))
    rows = []
    for r in names:
        m = re.match(r"Single-task/(S\d{4})_ST_(\w+?)(?:_(P\d))?$", r)
        subj, v, part = m.group(1), m.group(2), m.group(3)
        visit = "V1" if v.lower() in ("master", "er") else v.upper()
        rows.append(dict(record=r, subject=subj, visit=visit, part=part or "", label=v))
    return pd.DataFrame(rows)


def read_header(record: str) -> dict:
    lines = [ln for ln in fetch(record + ".hea").decode().splitlines() if ln and not ln.startswith("#")]
    rec = lines[0].split()
    names = [" ".join(ln.split()[8:]) for ln in lines[1:]]
    fmts = {ln.split()[1] for ln in lines[1:]}
    assert fmts == {"16"}, fmts
    return dict(nsig=int(rec[1]), fs=float(rec[2]), nsamp=int(rec[3]), names=names)


def read_feet(record: str) -> dict:
    """Both footswitch channels of a record as raw int16 values, with header information."""
    h = read_header(record)
    a = np.frombuffer(fetch(record + ".dat"), "<i2").reshape(-1, h["nsig"])
    assert a.shape[0] == h["nsamp"], (record, a.shape, h["nsamp"])
    out = dict(record=record, fs=h["fs"], nsamp=h["nsamp"])
    out["left"] = a[:, h["names"].index("LT FOOT")].copy()
    out["right"] = a[:, h["names"].index("RT FOOT")].copy()
    out["sha256"] = checksums()[record + ".dat"]
    return out


def runs(foot: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """First sample and value of each run of equal values."""
    starts = np.r_[0, np.flatnonzero(np.diff(foot)) + 1]
    return starts, foot[starts]


def debounce(starts: np.ndarray, levels: np.ndarray, nsamp: int, min_s: float = DEBOUNCE,
             fs: float = FS) -> tuple[np.ndarray, np.ndarray]:
    """Drop runs shorter than `min_s` and merge the neighbours that then have the same value."""
    dur = np.diff(np.r_[starts, nsamp])
    keep = dur >= min_s * fs
    s, lv = starts[keep], levels[keep]
    m = np.r_[True, lv[1:] != lv[:-1]]
    return s[m], lv[m]


def heel_strikes(starts: np.ndarray, levels: np.ndarray, nsamp: int, min_s: float = DEBOUNCE,
                 min_swing: float = MIN_SWING, fs: float = FS) -> np.ndarray:
    """Heel strike times (s): after debouncing, the first sample of the contact run (any value
    other than -32767) that follows a toe value and then a -32767 run of at least `min_swing`
    (toe-off, swing)."""
    s, lv = debounce(starts, levels, nsamp, min_s, fs) if min_s else (starts, levels)
    dur = np.diff(np.r_[s, nsamp])
    i = np.flatnonzero((lv[2:] != NONE) & (lv[1:-1] == NONE) & (lv[:-2] > 0)
                       & (dur[1:-1] >= min_swing * fs)) + 2
    return s[i] / fs


def strikes_heel_after_toe(starts: np.ndarray, levels: np.ndarray, fs: float = FS) -> np.ndarray:
    """The first version's rule, kept for comparison: the first heel value after any toe value,
    with no swing required in between."""
    strikes, armed = [], False
    for s, lv in zip(starts, levels):
        if lv > 0:
            armed = True
        elif armed and NONE < lv < 0:
            strikes.append(s)
            armed = False
    return np.asarray(strikes) / fs


def walk_intervals(parts: list[np.ndarray]) -> np.ndarray:
    """Left-foot stride intervals of one walk; a walk stored in parts is joined part by part
    (the interval across the break is not formed)."""
    return np.concatenate([np.diff(p) for p in parts])


def moving_median(x: np.ndarray, w: int = WINDOW) -> np.ndarray:
    h = w // 2
    return np.array([np.median(x[max(0, i - h): i + h + 1]) for i in range(len(x))])


def filter_intervals(x: np.ndarray, sd_mode: str = "global") -> tuple[np.ndarray, float]:
    """Trim 5 strides at each end, then remove discontinuities (Methods, Assessment of gait).

    Returns the stitched series and the fraction removed."""
    x = np.asarray(x, float)[TRIM: len(x) - TRIM]
    med = moving_median(x)
    if sd_mode == "global":
        sd = np.full(len(x), np.std(x[x < SD_MAX_INTERVAL], ddof=1))
    elif sd_mode == "window":
        h = WINDOW // 2
        sd = np.empty(len(x))
        for i in range(len(x)):
            seg = x[max(0, i - h): i + h + 1]
            sd[i] = np.std(seg[seg < SD_MAX_INTERVAL], ddof=1)
    else:
        raise ValueError(sd_mode)
    keep = np.abs(x - med) <= N_SD * sd
    return x[keep], 1 - keep.mean()


def box_sizes(boxes: str = "all") -> np.ndarray:
    if boxes == "all":
        return np.arange(BOX_MIN, BOX_MAX + 1)
    if boxes == "log":
        return np.unique(np.round(np.geomspace(BOX_MIN, BOX_MAX, 10)).astype(int))
    raise ValueError(boxes)


def dfa_alpha(x: np.ndarray, integrate: str = "signed", boxes: str = "all") -> float:
    x = np.asarray(x, float)
    dev = x - x.mean()
    y = np.cumsum(dev if integrate == "signed" else np.abs(dev))
    ns = box_sizes(boxes)
    F = []
    for n in ns:
        k = len(y) // n
        seg = y[: k * n].reshape(k, n)
        t = np.arange(n)
        tc = t - t.mean()
        slope = (seg - seg.mean(1, keepdims=True)) @ tc / (tc @ tc)
        trend = seg.mean(1, keepdims=True) + slope[:, None] * tc
        F.append(np.sqrt(np.mean((seg - trend) ** 2)))
    return float(np.polyfit(np.log(ns), np.log(F), 1)[0])


READINGS = [(sd, integ, bx) for sd in ("global", "window") for integ in ("signed", "abs")
            for bx in ("all", "log")]


def walk_strikes(records: list[str], threads: int = 4) -> dict:
    """Read the records and keep, per record, the runs of the left footswitch (first sample and
    value), the left heel strikes, the record length, the time of the last change of each
    footswitch and the count of samples at each footswitch value of both feet."""
    def one(r):
        f = read_feet(r)
        out = dict(nsamp=f["nsamp"], fs=f["fs"], sha256=f["sha256"])
        out["left_runs"] = runs(f["left"])
        out["left"] = heel_strikes(*out["left_runs"], f["nsamp"], fs=f["fs"])
        for side in ("left", "right"):
            out[side + "_last_change"] = runs(f[side])[0][-1] / f["fs"]
            v, c = np.unique(f[side], return_counts=True)
            out[side + "_values"] = dict(zip(v.tolist(), c.tolist()))
        return r, out
    with ThreadPoolExecutor(threads) as ex:
        return dict(ex.map(one, records))


# ---------------------------------------------------------------- models (Methods, Statistical analysis)

def visit_table(subjects: pd.DataFrame, walks: pd.DataFrame, fill_time: bool = False) -> pd.DataFrame:
    """Subject table rows joined with the walk measures (subject and visit); adds the arm, the
    baseline age, gait speed and the executive function score parts. A missing walking time
    leaves speed missing, or is taken as 600 s with `fill_time`."""
    d = subjects.merge(walks, on=["subject", "visit"], how="left")
    d["arm"] = d["group"].map({"Master": "expert", "Control": "usual care", "Tai-Chi": "tai chi"})
    d["expert"] = (d["arm"] == "expert").astype(int)
    d["tc"] = (d["arm"] == "tai chi").astype(int)
    d["male"] = (d["gender"] == "M").astype(int)
    d["short"] = (d["hallway"] == "S").astype(int)
    base_age = d[d.visit == "V1"].set_index("subject")["age"]
    d["age0"] = d["subject"].map(base_age)
    d["agecat"] = pd.cut(d["age0"], [49, 59, 69, 79], labels=["50-59", "60-69", "70-79"]).astype(str)
    d["time_s"] = d["time"].fillna(600.0) if fill_time else d["time"]
    d["speed"] = d["distance"] / d["time_s"]
    d["vidx"] = d["visit"].str[1].astype(int) - 1
    return d


def ef_score(d: pd.DataFrame, reading: str = "sum") -> pd.Series:
    """Executive function Z-score from Category Fluency (category total) and the Trail Making B/A
    ratio (Table 1, footnote c). Ref 41 (Walsh et al. 2015, Global Adv Health Med 4:38-48), which
    the paper cites for the method, standardizes each measure on "the overall mean and pooled
    standard deviation among TC expert and TC-naïve groups combined", reverses the sign of the
    Trail Making scores, and sums the z-scores. Here each part is standardized on the 87 baseline
    visits; higher is better, so the ratio enters with a minus sign. Readings:
    `sum` of the two z-scores, `mean` of them, `restd` the sum standardized again."""
    b = d[d.visit == "V1"]
    zc = (d["category"] - b["category"].mean()) / b["category"].std()
    zt = -(d["trail_ba"] - b["trail_ba"].mean()) / b["trail_ba"].std()
    s = zc + zt
    if reading == "sum":
        return s
    if reading == "mean":
        return s / 2
    if reading == "restd":
        sb = s[d.visit == "V1"]
        return (s - sb.mean()) / sb.std()
    raise ValueError(reading)


XS_TERMS = {1: [], 2: ["C(hallway)"], 3: ["C(hallway)", "AGE", "C(gender)"],
            4: ["C(hallway)", "AGE", "C(gender)", "bmi", "activity"],
            5: ["C(hallway)", "AGE", "C(gender)", "bmi", "activity", "ef"]}
CLASS_VARS = {"C(hallway)": ("hallway", ["L", "S"]), "C(gender)": ("gender", ["F", "M"]),
              "C(agecat)": ("agecat", ["50-59", "60-69", "70-79"])}


def _terms(model: int, age: str, terms=XS_TERMS) -> list[str]:
    return [("age0" if age == "continuous" else "C(agecat)") if t == "AGE" else t for t in terms[model]]


def _vars(terms):
    out = []
    for t in terms:
        out.append(CLASS_VARS[t][0] if t in CLASS_VARS else t)
    return out


def design(rows: pd.DataFrame, lead: list[str], terms: list[str]) -> pd.DataFrame:
    """Design matrix: intercept, the `lead` columns as numbers, then each term; a class term
    gives one indicator per level after the first."""
    X = pd.DataFrame({"Intercept": 1.0}, index=rows.index)
    for c in lead:
        X[c] = rows[c].astype(float)
    for t in terms:
        if t in CLASS_VARS:
            var, levels = CLASS_VARS[t]
            for lv in levels[1:]:
                X[f"{var}[{lv}]"] = (rows[var] == lv).astype(float)
        else:
            X[t] = rows[t].astype(float)
    return X


def adjusted_row(data: pd.DataFrame, lead: list[str], terms: list[str], fixed: dict,
                 means: str) -> np.ndarray:
    """Averaged design row for an adjusted mean (D7). `lsmeans`: class variables balanced over
    their levels, numbers at their sample means (SAS LS-means); `sample`: every covariate,
    class indicators too, at its sample mean."""
    if means == "lsmeans":
        base = {t: data[t].mean() for t in terms if t not in CLASS_VARS}
        base.update(fixed)
        grid = [dict()]
        for t in terms:
            if t in CLASS_VARS:
                var, levels = CLASS_VARS[t]
                grid = [dict(g, **{var: lv}) for g in grid for lv in levels]
        rows = pd.DataFrame([dict(base, **g) for g in grid])
        return design(rows, lead, terms).values.mean(0)
    if means == "sample":
        return design(data.assign(**fixed), lead, terms).values.mean(0)
    raise ValueError(means)


def xs_fit(d: pd.DataFrame, y: str, model: int, age: str = "continuous", means: str = "lsmeans",
           terms=XS_TERMS) -> dict:
    """Linear model of `y` on expert and the model's covariates (Table 2), fitted by least
    squares (the ML estimates of the coefficients); the deviance is -2 log likelihood under ML,
    and k counts the coefficients and the residual variance."""
    import statsmodels.api as sm
    tl = _terms(model, age, terms)
    data = d.dropna(subset=[y, "expert"] + _vars(tl)).copy()
    X = design(data, ["expert"], tl)
    fit = sm.OLS(data[y].astype(float), X).fit()
    out = dict(n=len(data), n_expert=int(data.expert.sum()), fit=fit, data=data,
               p=float(fit.pvalues["expert"]), t=float(fit.tvalues["expert"]),
               diff=float(fit.params["expert"]), deviance=-2 * fit.llf, k=len(fit.params) + 1)
    out["aic"] = out["deviance"] + 2 * out["k"]
    for g, name in ((0, "naive"), (1, "expert")):
        L = adjusted_row(data, ["expert"], tl, {"expert": g}, means)
        ci = fit.t_test(np.atleast_2d(L)).conf_int(0.05)[0]
        out[name] = float(L @ fit.params.values)
        out[name + "_ci"] = (float(ci[0]), float(ci[1]))
    return out


def lrt(small: dict, big: dict) -> tuple[float, int, float]:
    """Likelihood ratio test of nested ML fits on the same rows."""
    from scipy import stats
    chi = small["deviance"] - big["deviance"]
    ddf = big["k"] - small["k"]
    return chi, ddf, float(stats.chi2.sf(chi, ddf))


RCT_TERMS = {1: [], 2: ["C(hallway)"], 3: ["C(hallway)", "AGE", "C(gender)"]}


def rct_fit(d: pd.DataFrame, y: str, model: int, time: str = "visit", age: str = "continuous",
            means: str = "lsmeans") -> dict:
    """Linear mixed model with random intercepts and slopes (unstructured), fixed time and
    time x treatment and no treatment main effect (shared baseline), fitted by ML (Methods,
    Statistical analysis, paragraph 2). Model 2 adds hallway and time x hallway, Model 3 also age,
    time x age, gender and time x gender. Time (D9): `visit` 0, 1, 2 or `halfyear` 0, 0.5, 1.
    The slope of an arm is the change in its adjusted mean per unit of time, with the covariates
    as in `adjusted_row` (D7)."""
    import warnings
    import statsmodels.api as sm
    tl = _terms(model, age, RCT_TERMS)
    data = d.dropna(subset=[y] + _vars(tl)).copy()
    data["t"] = data["vidx"] * (1.0 if time == "visit" else 0.5)
    X0 = design(data, [], tl)
    X = X0.copy()
    X["t"] = data["t"]
    X["t:tc"] = data["t"] * data["tc"]
    for c in X0.columns[1:]:
        X[f"t:{c}"] = data["t"] * X0[c]
    Z = np.column_stack([np.ones(len(data)), data["t"].values])
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        m = sm.MixedLM(data[y].astype(float).values, X, groups=data["subject"].values, exog_re=Z)
        fit = m.fit(reml=False, method=["lbfgs", "powell", "nm"])
    names = list(X.columns)
    fe = np.asarray(fit.fe_params)
    cov = np.asarray(fit.cov_params())[: len(names), : len(names)]
    Lrow = adjusted_row(data, [], tl, {}, means)          # covariate weights, intercept first
    L = np.zeros(len(names))
    L[names.index("t")] = 1
    for j, c in enumerate(X0.columns[1:], start=1):
        L[names.index(f"t:{c}")] = Lrow[j]
    Ltc = L.copy()
    Ltc[names.index("t:tc")] = 1
    i = names.index("t:tc")
    out = dict(fit=fit, data=data, n=len(data), n_subjects=data.subject.nunique(),
               converged=bool(fit.converged), deviance=-2 * fit.llf,
               k=len(names) + 4,  # fixed effects, 3 random-effect covariance parameters, residual
               diff=float(fe[i]), se=float(np.sqrt(cov[i, i])))
    from scipy import stats
    out["z"] = out["diff"] / out["se"]
    out["p"] = float(2 * stats.norm.sf(abs(out["z"])))
    out["aic"] = out["deviance"] + 2 * out["k"]
    for name, Lv in (("uc", L), ("tc", Ltc)):
        m_ = float(Lv @ fe)
        se = float(np.sqrt(Lv @ cov @ Lv))
        out[name] = m_
        out[name + "_ci"] = (m_ - 1.96 * se, m_ + 1.96 * se)
    return out
