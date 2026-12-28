"""Loading and breath measures for PhysioNet pressure-flow-circum-cpap 1.0.0.

Used by the reproduction of Guy, Knopp, Chase, Holder-Pearson and Chase (2023),
Sensors 23(24) 9774, doi:10.3390/s23249774. Every file is streamed from the
pinned version and checked against the version's SHA256SUMS.txt, whose own
SHA-256 is the one recorded in the registry's target list.

Where each parameter comes from:

- Scaling of Equation (1), 0.7 x thoracic + 0.28 x abdominal expansion: the
  paper, Materials and Methods, paragraph 3 (claims file, fig3-scaled-sum-weight-r2).
- Tidal volume as the integral of flow: Materials and Methods, paragraph 3
  ("tidal volume, measured as the integral of flow"). Integration is by the
  trapezoid rule at the files' 100 Hz, a standard choice that cannot change a
  result.
- Breath readings (B1) dataset breath starts (`InspInd`) and (B2) flow
  crossings from negative to positive: claims file, opening comment. For B2 a
  crossing counts only when expiratory flow fell below -EPS_FLOW since the last
  start and inspiratory flow then exceeds +EPS_FLOW. EPS_FLOW = 0.05 L/s is an
  assumption: the literal crossing count at 4 and 8 cmH2O is 82 and 122.5 per
  trial (medians), against 14 to 15 breath starts, from flow noise near zero, so a literal reading does not delimit
  breaths (shown in the notebook). Only complete breaths, from one start to
  the next, are used (a standard choice; the stretch after the last start is
  cut by the end of the file).
- Volume readings (V1) the integral of flow from breath start to the end of
  inspiration, taken as the peak of the running integral, and (V2) maximum
  minus minimum of the running integral within the breath: claims file.
- Expansion readings (P1) maximum within the breath minus the value at breath
  start and (P2) maximum minus minimum within the breath: claims file.
- R2 readings (R1) squared Pearson correlation and (R2) least squares through
  the origin, variant only: claims file.
- Mean breath readings (M1) breaths resampled to a common length (N_RESAMPLE
  points, a standard choice) and averaged, (M2) breaths aligned at their start
  and averaged over the shortest duration: claims file. Each breath's
  circumference is taken relative to its value at breath start before
  averaging; this shifts the mean breath by a constant, so it cannot change a
  peak-to-trough amplitude, a peak time or a loop area (a standard choice).
- Loop closure: loop_area closes a mean breath with a straight chord; close_loop
  removes the end gap as a linear drift (a standard choice, run as a variant).
  self_crossings counts where a loop crosses itself, and enclosed_area counts every part
  of such a loop as positive area (a standard choice, run as a variant).
- B2 hysteresis EPS_FLOW is also run at 0.02 and 0.1 L/s in the notebook.
- Table 1 of the paper (TABLE1) is the paper's published subject table, used
  only to link its subject numbers to the dataset's (claim table1-cohort-link).
"""

import hashlib
import io
import re
import time
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd

SLUG = "pressure-flow-circum-cpap"
VERSION = "1.0.0"
DOI = "10.13026/25q9-y416"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"
# SHA-256 of SHA256SUMS.txt, as recorded in the registry's target list (targets/physionet.json).
SUMS_SHA256 = "e9606a01553e28f53f85c1d3702b8ec8153f1fd3b0891e1609ff8285328d3207"

FS = 100.0  # Hz, README.txt; checked against the time column in the notebook
EPS_FLOW = 0.05  # L/s, hysteresis for reading B2 (assumption, see module docstring)
N_RESAMPLE = 200  # points per breath for mean-breath reading M1 (standard choice)
THORACIC_SCALE, ABDOMINAL_SCALE = 0.7, 0.28  # Equation (1)
TYPES = ("norm", "deep", "pant")
PEEPS = (0, 4, 8)

# Table 1 of the paper: subject, sex, age (years), weight (kg), height (cm), BMI,
# asthmatic, smoker/vaper. Copied from the paper (doi:10.3390/s23249774, Table 1).
TABLE1 = pd.DataFrame(
    [
        (1, "M", 37, 96, 177, 30.6, "N", "N"), (2, "F", 23, 65, 169, 22.8, "N", "N"),
        (3, "F", 21, 63, 171, 21.5, "N", "Y"), (4, "M", 23, 105, 183, 31.4, "N", "N"),
        (5, "M", 26, 79, 178, 24.9, "N", "N"), (6, "M", 23, 65, 183, 19.4, "Y", "N"),
        (7, "F", 20, 60, 170, 20.8, "N", "N"), (8, "M", 23, 75, 182, 22.6, "N", "Y"),
        (9, "F", 21, 60, 165, 22.0, "N", "N"), (10, "M", 23, 75, 172, 25.4, "N", "N"),
        (11, "M", 23, 79, 168, 28.0, "N", "N"), (12, "M", 26, 77, 183, 23.0, "N", "N"),
        (13, "F", 21, 71.5, 179, 22.3, "N", "N"), (14, "F", 20, 72, 167, 25.8, "N", "N"),
        (15, "F", 22, 80, 173, 26.7, "Y", "Y"), (16, "M", 22, 70, 188, 19.8, "N", "N"),
        (17, "F", 19, 50, 165, 18.4, "N", "Y"), (18, "F", 27, 73, 153, 31.2, "N", "N"),
        (19, "F", 23, 57, 158, 22.8, "N", "Y"), (20, "F", 19, 69, 164, 25.7, "N", "N"),
        (21, "M", 21, 90, 176, 29.1, "N", "N"), (22, "M", 22, 76.6, 187, 21.9, "N", "N"),
        (23, "M", 35, 108, 185, 31.6, "N", "N"), (24, "M", 23, 75, 163, 28.2, "N", "N"),
        (25, "M", 23, 80, 186, 23.1, "N", "Y"), (26, "F", 20, 55, 163, 20.7, "N", "N"),
        (27, "F", 22, 97, 169, 34.0, "N", "Y"), (28, "F", 21, 78, 183, 23.3, "N", "Y"),
        (29, "F", 20, 52.8, 160, 20.6, "N", "N"),
    ],
    columns=["t1", "sex", "age", "weight", "height", "bmi", "asthma", "smoker_vaper"],
)


# ---------------------------------------------------------------- reading


def read_bytes(path, sums=None):
    """Read one file of the pinned version whole, checking its SHA-256 when `sums` is given.

    A failed request is retried up to four times (the archive answers an occasional 502);
    the last failure is raised."""
    for attempt in range(5):
        try:
            with fsspec.open(BASE + path, "rb", block_size=2**20) as f:
                data = f.read()
            break
        except Exception:
            if attempt == 4:
                raise
            time.sleep(2 * (attempt + 1))
    if sums is not None:
        got = hashlib.sha256(data).hexdigest()
        if got != sums[path]:
            raise ValueError(f"SHA-256 mismatch for {path}: {got}")
    return data


def checksums():
    """The version's SHA256SUMS.txt as {path: sha256}, after checking its own SHA-256."""
    data = read_bytes("SHA256SUMS.txt")
    got = hashlib.sha256(data).hexdigest()
    if got != SUMS_SHA256:
        raise ValueError(f"SHA256SUMS.txt has SHA-256 {got}, expected {SUMS_SHA256}")
    sums = {}
    for line in data.decode().splitlines():
        if line.strip():
            h, p = line.split(maxsplit=1)
            sums[p.strip()] = h
    return sums


def subject_info(sums):
    """subject-info.csv, which is an Excel workbook despite its name."""
    data = read_bytes("subject-info.csv", sums)
    df = pd.read_excel(io.BytesIO(data))
    df.columns = [c.strip() for c in df.columns]
    return df, data[:4]


PROC_RE = re.compile(r"processed-data/(\d)cmH2O_(norm|deep|pant)/Subject_(\d+)_\dcmH20_\w+_breaths\.csv")


def processed_paths(sums):
    """{(subject, peep, type): path} for every processed trial file."""
    out = {}
    for p in sums:
        m = PROC_RE.fullmatch(p)
        if m:
            out[(int(m[3]), int(m[1]), m[2])] = p
    return out


def _load_one(item):
    key, path, sums = item
    df = pd.read_csv(io.BytesIO(read_bytes(path, sums)))
    ins = df["InspInd"].to_numpy()
    n = int((ins > 0).sum())
    return key, {
        "path": path,
        "t": df["Time [s]"].to_numpy(),
        "pressure": df["Pressure [cmH2O]"].to_numpy(),
        "flow": df["Flow [L/s]"].to_numpy(),
        "vtidal": df["V_tidal [L]"].to_numpy(),
        "chest": df["Chest [mm]"].to_numpy(),
        "abd": df["Abd [mm]"].to_numpy(),
        "insp_raw": ins,
        # InspInd holds 1-based (MATLAB) indices in its first rows, then zeros.
        "insp": ins[:n] - 1,
        "columns": tuple(df.columns),
    }


def load_trials(sums, keys=None, workers=8):
    """Stream the processed trial files; returns {(subject, peep, type): dict of arrays}."""
    paths = processed_paths(sums)
    if keys is not None:
        paths = {k: paths[k] for k in keys if k in paths}
    with ThreadPoolExecutor(workers) as ex:
        return dict(ex.map(_load_one, [(k, p, sums) for k, p in sorted(paths.items())]))


def read_raw(subject, trial, sums, adc=False):
    """One file of raw-data/ (units, or ADC counts when adc=True)."""
    path = f"raw-data/{subject:02d}/CPAP2022_Subjecct{subject}_{trial}{'_raw' if adc else ''}.csv"
    return pd.read_csv(io.BytesIO(read_bytes(path, sums)))


RAW_RE = re.compile(r"raw-data/(\d+)/CPAP2022_Subjecct\d+_(\d)cmH2O_(norm|deep|pant)\.csv")


def _raw_one(item):
    path, sums = item
    m = RAW_RE.fullmatch(path)
    df = pd.read_csv(io.BytesIO(read_bytes(path, sums)))
    t = df.iloc[:, 0].to_numpy()
    neg = t < 0
    first_neg = int(np.argmax(neg)) if neg.any() else len(t)
    return {"subject": int(m[1]), "peep": int(m[2]), "type": m[3], "path": path, "rows": len(t),
            "negative-time rows": int(neg.sum()), "negative rows at end": bool(neg[first_neg:].all()),
            "negative time s": float(t[neg].min()) if neg.any() else np.nan,
            "seconds at end": int(neg.sum()) / FS,
            "Chest 108 at negative": int((df["Chest [mm]"][neg] == 108).sum()),
            "Abd 108 at negative": int((df["Abd [mm]"][neg] == 108).sum())}


def raw_summary(sums, workers=8):
    """One row per raw file in units (raw-data/, not the ADC files): row count and the rows
    with negative time."""
    paths = sorted(p for p in sums if RAW_RE.fullmatch(p))
    with ThreadPoolExecutor(workers) as ex:
        return pd.DataFrame(list(ex.map(_raw_one, [(p, sums) for p in paths])))


# ---------------------------------------------------------------- breaths


def starts_b1(tr):
    """Reading B1: the dataset's start-of-inspiration indices (InspInd)."""
    return np.asarray(tr["insp"], dtype=int)


def starts_b2(tr, eps=EPS_FLOW):
    """Reading B2: flow crossing from negative to positive, with hysteresis eps (L/s).

    A start is the last sample with flow <= 0 before flow exceeds +eps, counted
    only when flow fell below -eps since the previous start."""
    f = tr["flow"]
    starts, armed, last_nonpos = [], True, 0
    for i, v in enumerate(f):
        if v <= 0:
            last_nonpos = i
        if v < -eps:
            armed = True
        elif v > eps and armed:
            starts.append(last_nonpos)
            armed = False
    return np.asarray(starts, dtype=int)


def literal_crossings(tr):
    """Number of samples where flow goes from < 0 to >= 0 (B2 without hysteresis)."""
    f = tr["flow"]
    return int(np.sum((f[:-1] < 0) & (f[1:] >= 0)))


STARTS = {"B1": starts_b1, "B2": starts_b2}


def running_volume(flow):
    """Integral of flow (L) from the first sample, trapezoid rule at FS."""
    return np.concatenate([[0.0], np.cumsum((flow[1:] + flow[:-1]) / 2.0) / FS])


def breath_rows(tr, starts):
    """Per-breath measures for complete breaths between consecutive starts."""
    rows = []
    for k in range(len(starts) - 1):
        a, b = int(starts[k]), int(starts[k + 1])
        if b - a < 2:
            continue
        vol = running_volume(tr["flow"][a:b + 1])
        ch = tr["chest"][a:b + 1]
        ab = tr["abd"][a:b + 1]
        rows.append({
            "breath": k,
            "start": a,
            "n": b - a,
            "dur": (b - a) / FS,
            "V1": vol.max(),
            "V2": vol.max() - vol.min(),
            "vtidal_max": tr["vtidal"][a:b].max(),
            "chest_P1": ch.max() - ch[0],
            "chest_P2": ch.max() - ch.min(),
            "abd_P1": ab.max() - ab[0],
            "abd_P2": ab.max() - ab.min(),
            "chest_tpk": np.argmax(ch) / FS,
            "abd_tpk": np.argmax(ab) / FS,
        })
    return rows


def breath_table(trials, reading):
    """All complete breaths of all trials under breath reading 'B1' or 'B2'."""
    rows = []
    for (s, peep, typ), tr in trials.items():
        for r in breath_rows(tr, STARTS[reading](tr)):
            r.update(subject=s, peep=peep, type=typ)
            rows.append(r)
    return pd.DataFrame(rows)


def scaled(chest, abd):
    """Equation (1): 0.7 x thoracic + 0.28 x abdominal expansion."""
    return THORACIC_SCALE * chest + ABDOMINAL_SCALE * abd


# ---------------------------------------------------------------- statistics


def r2(x, y):
    """Reading R1: squared Pearson correlation (R2 of a least-squares line with intercept)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    if ok.sum() < 3:
        return np.nan
    return float(np.corrcoef(x[ok], y[ok])[0, 1] ** 2)


def r2_origin(x, y):
    """Reading R2 (variant only): R2 of y on x by least squares through the origin,
    1 - SSres / SStot about the mean of y."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    b = (x @ y) / (x @ x)
    return float(1 - np.sum((y - b * x) ** 2) / np.sum((y - y.mean()) ** 2))


def line(x, y):
    """Least-squares slope and intercept of y on x."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    slope, icept = np.polyfit(x[ok], y[ok], 1)
    return float(slope), float(icept)


def iqr(v):
    """Interquartile range of the finite values (NaN and infinite values are dropped)."""
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(np.subtract(*np.percentile(v, [75, 25]))) if len(v) else np.nan


def iqr_keep_inf(v):
    """Interquartile range with infinite values kept as the largest (or smallest) ranks.

    NaN values are dropped. A quartile that falls on, or is interpolated towards, an
    infinite value makes the range infinite."""
    v = np.asarray(v, float)
    v = v[~np.isnan(v)]
    if not len(v):
        return np.nan
    big = 1e300
    q1, q3 = np.percentile(np.clip(v, -big, big), [25, 75])
    return np.inf if q3 > big / 10 or q1 < -big / 10 else float(q3 - q1)


# ---------------------------------------------------------------- mean breaths


def mean_breath(tr, starts, method):
    """Mean breath of a trial: dict of chest, abd (mm, relative to breath start),
    volume (L) and time axis (s). method 'M1' resamples each breath to
    N_RESAMPLE points over its own duration; 'M2' truncates to the shortest."""
    segs = [(int(a), int(b)) for a, b in zip(starts[:-1], starts[1:]) if b - a >= 2]
    if not segs:
        return None
    out = {}
    for name in ("chest", "abd"):
        pieces = [tr[name][a:b + 1] - tr[name][a] for a, b in segs]
        out[name] = _average(pieces, method)
    out["volume"] = _average([running_volume(tr["flow"][a:b + 1]) for a, b in segs], method)
    durs = np.array([b - a for a, b in segs]) / FS
    dur = durs.mean() if method == "M1" else durs.min()
    out["t"] = np.linspace(0, dur, len(out["chest"]))
    out["n_breaths"] = len(segs)
    return out


def _average(pieces, method):
    if method == "M1":
        grid = np.linspace(0, 1, N_RESAMPLE)
        return np.mean([np.interp(grid, np.linspace(0, 1, len(p)), p) for p in pieces], axis=0)
    m = min(len(p) for p in pieces)
    return np.mean([p[:m] for p in pieces], axis=0)


def close_loop(x):
    """Subtract the straight line from 0 to x[-1] - x[0], so that the curve ends where it starts.

    A mean breath need not end at its start value; the shoelace formula of loop_area then
    closes it with a straight chord. This variant removes the end gap as a linear drift
    over the breath (a standard choice, shown in the notebook as a variant)."""
    x = np.asarray(x, float)
    return x - np.linspace(0, x[-1] - x[0], len(x))


def loop_area(x, y):
    """Area enclosed by the curve (x, y), closed by a straight chord from its end to its
    start, shoelace formula, absolute value."""
    x, y = np.append(x, x[0]), np.append(y, y[0])
    return float(abs(np.sum(x[:-1] * y[1:] - x[1:] * y[:-1])) / 2.0)


def self_crossings(x, y):
    """Number of points where the closed curve (x, y) crosses itself (segments that are not
    neighbours and intersect). A loop that crosses itself, a figure eight, has parts of
    opposite sign that cancel in loop_area."""
    x, y = np.append(x, x[0]), np.append(y, y[0])
    p, r = np.c_[x[:-1], y[:-1]], np.c_[np.diff(x), np.diff(y)]
    n = len(p)
    i, j = np.triu_indices(n, 2)
    keep = ~((i == 0) & (j == n - 1))
    i, j = i[keep], j[keep]
    cross = r[i, 0] * r[j, 1] - r[i, 1] * r[j, 0]
    d = p[j] - p[i]
    ok = cross != 0
    t = np.where(ok, (d[:, 0] * r[j, 1] - d[:, 1] * r[j, 0]) / np.where(ok, cross, 1), -1)
    u = np.where(ok, (d[:, 0] * r[i, 1] - d[:, 1] * r[i, 0]) / np.where(ok, cross, 1), -1)
    return int(np.sum(ok & (t >= 0) & (t < 1) & (u >= 0) & (u < 1)))


def enclosed_area(x, y, n=400):
    """Area enclosed by the closed curve (x, y) with each part counted positive: the
    integral of the absolute winding number, on an n x n grid over the curve's range.
    Equal to loop_area for a loop that does not cross itself."""
    x, y = np.append(x, x[0]), np.append(y, y[0])
    gx = np.linspace(x.min(), x.max(), n + 1)
    gy = np.linspace(y.min(), y.max(), n + 1)
    cx, cy = (gx[:-1] + gx[1:]) / 2, (gy[:-1] + gy[1:]) / 2
    px, py = np.meshgrid(cx, cy)
    w = np.zeros(px.shape)
    for k in range(len(x) - 1):
        a = np.arctan2(y[k] - py, x[k] - px)
        b = np.arctan2(y[k + 1] - py, x[k + 1] - px)
        w += (b - a + np.pi) % (2 * np.pi) - np.pi
    w = np.rint(w / (2 * np.pi))
    return float(np.abs(w).sum() * (gx[1] - gx[0]) * (gy[1] - gy[0]))
