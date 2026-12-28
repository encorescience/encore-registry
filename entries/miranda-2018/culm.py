"""Loading for the Complex Upper-Limb Movements database (PhysioNet culm, version 1.0.0).

Miranda, Daneault, Vergara-Diaz et al. (2018), Scientific Reports 8, 12918,
doi:10.1038/s41598-018-29470-y.

Each csv file holds one subject and one trial of one task: a header `t;X;Y;Z` and, separated by
semicolons, time in seconds and the x, y and z coordinates in metres of one reflective marker
"utilized in each experiment to represent the hand trajectory of movement" (project page,
Files). Files are read whole into memory from the pinned version and checked against the
SHA-256 sums of the version's SHA256SUMS.txt; nothing is written to disk.

The task names come from the project page (Files): Ellipse, Triangle (pure frequency nu = 3),
Flower (nu = 4/3), SuperMegaCloud (nu = 4/5), Spiral (nu = 0), BostonCU, BostonCA, HarvardCU,
HarvardCA, Can, Randomness, Planned (with targets) and Unplanned (without targets). Circle and
the rotated ellipses of S011 are not in the paper.
"""

from __future__ import annotations

import hashlib
import io
import re
import time
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd

SLUG, VERSION = "culm", "1.0.0"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"

# Project page, Files: file name prefix -> task of the paper.
TASK_OF_PREFIX = {
    "ellipse": "ellipse",
    "triangle": "pf3",
    "flower": "pf4_3",
    "supermegacloud": "pf4_5",
    "spiral": "pf0",
    "bostoncu": "boston_cu",
    "bostonca": "boston_ca",
    "harvardcu": "harvard_cu",
    "harvardca": "harvard_ca",
    "can": "can",
    "randomness": "random",
    "planned": "oned_targets",
    "unplanned": "oned_no_targets",
    "circle": "circle",
}
# The 13 tasks of Table S1, in its order.
TASKS = ["ellipse", "pf3", "pf4_3", "pf4_5", "pf0", "boston_cu", "boston_ca", "harvard_cu",
         "harvard_ca", "can", "random", "oned_targets", "oned_no_targets"]
TASK_LABEL = {
    "ellipse": "Ellipse", "pf3": "Pure freq nu=3", "pf4_3": "Pure freq nu=4/3",
    "pf4_5": "Pure freq nu=4/5", "pf0": "Pure freq nu=0", "boston_cu": "Boston cursive",
    "boston_ca": "Boston capitals", "harvard_cu": "Harvard cursive",
    "harvard_ca": "Harvard capitals", "can": "3D can of soda", "random": "3D random",
    "oned_targets": "1D with targets", "oned_no_targets": "1D without targets",
}


def file_list() -> tuple[pd.DataFrame, str]:
    """The version's SHA256SUMS.txt as a table (path, sha256, subject, name, prefix, task, index),
    and the SHA-256 of SHA256SUMS.txt itself."""
    text = read_bytes("SHA256SUMS.txt").decode()
    rows = []
    for line in text.splitlines():
        if not line.strip():
            continue
        sha, path = line.split(maxsplit=1)
        row = {"path": path, "sha256": sha}
        m = re.fullmatch(r"(S\d+)/(.+)\.csv", path)
        if m:
            subject, name = m.groups()
            mm = re.fullmatch(r"([A-Za-z]+)(\d+-)?(\d+)", name)
            prefix = mm.group(1).lower() + (mm.group(2) or "").rstrip("-")
            row.update(subject=subject, name=name, prefix=prefix,
                       task=TASK_OF_PREFIX.get(prefix), index=int(mm.group(3)))
        rows.append(row)
    return pd.DataFrame(rows), hashlib.sha256(text.encode()).hexdigest()


def read_bytes(path: str, attempts: int = 6) -> bytes:
    """One file whole. PhysioNet sometimes fails a request under load; it is retried, and the
    last failure is raised."""
    for k in range(attempts):
        try:
            with fsspec.open(BASE + path, block_size=2**20) as f:
                return f.read()
        except Exception:  # noqa: BLE001 (HTTP 502 comes as aiohttp.ClientResponseError)
            if k == attempts - 1:
                raise
            time.sleep(3 * (k + 1))


def read_trial(path: str, sha256: str) -> pd.DataFrame:
    """One csv file, checked against its SHA-256: columns t (s), x, y, z (m)."""
    data = read_bytes(path)
    got = hashlib.sha256(data).hexdigest()
    if got != sha256:
        raise ValueError(f"{path}: SHA-256 {got} differs from SHA256SUMS.txt {sha256}")
    df = pd.read_csv(io.BytesIO(data), sep=";")
    df.columns = [c.strip().lower() for c in df.columns]
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Drop rows whose three positions are all exactly 0: a missing sample, not a position (one
    in the dataset, the last row of S02/Triangle02.csv; finding `zero-row`)."""
    return df[~(df[["x", "y", "z"]] == 0).all(axis=1)].reset_index(drop=True)


def read_all(files: pd.DataFrame, workers: int = 8) -> dict[str, pd.DataFrame]:
    """Every csv file in `files`, by path."""
    csv = files[files.path.str.endswith(".csv")]
    with ThreadPoolExecutor(workers) as ex:
        out = ex.map(read_trial, csv.path, csv.sha256)
        return dict(zip(csv.path, out))


# ---------------------------------------------------------------------------------------------
# The element pipeline (Methods, Data Processing; claims file, opening comment).

FS = 120.0          # Hz, Supplementary Information page 2 ("120 Hz ... the sampling rate of the
                    # actual recordings"); the files' time column steps by 1/120 s.
CUTOFF_HZ = 10.0    # Methods, Data Processing: "low-pass filter with cut-off frequency equal to 10 Hz"

# Methods, Data Processing: minimum displacement (m) and duration (s) per task; minimum
# velocity 1 cm/s for all tasks.
MIN_VEL = 0.01
THRESHOLDS = {t: (0.005, 0.100) for t in ["ellipse", "pf3", "pf4_3", "pf4_5", "pf0", "boston_cu",
                                         "boston_ca", "harvard_cu", "harvard_ca", "circle"]}
THRESHOLDS.update({"can": (0.003, 0.100), "random": (0.003, 0.100),
                   "oned_targets": (0.02, 0.200), "oned_no_targets": (0.02, 0.200)})


def lowpass(pos: np.ndarray, order: int = 4) -> np.ndarray:
    """Zero-phase Butterworth low-pass at 10 Hz along axis 0. The design is open (claims O1):
    order 4 is the standard reading, order 2 the variant."""
    from scipy.signal import butter, filtfilt
    b, a = butter(order, CUTOFF_HZ / (FS / 2))
    return filtfilt(b, a, pos, axis=0)


def velocity(pos: np.ndarray, method: str = "central") -> np.ndarray:
    """Velocity (m/s) along axis 0. Central difference (MATLAB gradient) is the standard choice
    (claims O2); `forward` is the variant."""
    if method == "central":
        return np.gradient(pos, 1 / FS, axis=0)
    v = np.diff(pos, axis=0) * FS
    return np.vstack([v, v[-1:]])


def hoff_profile(n: int, D: float, tf: float) -> np.ndarray:
    """Equation 5 (Equation S1) sampled at n equally spaced times from 0 to tf."""
    t = np.linspace(0, tf, n)
    return D * (30 * t**4 / tf**5 - 60 * t**3 / tf**4 + 30 * t**2 / tf**3)


def elements(p: np.ndarray, v: np.ndarray) -> list[tuple[int, int]]:
    """Segments between consecutive zero crossings of one axis' velocity. The incomplete
    segments before the first and after the last crossing are dropped (claims O5, a standard
    choice). Each segment runs from the sample after a crossing to the sample of the next."""
    s = np.sign(v)
    cross = np.flatnonzero(s[:-1] * s[1:] <= 0) + 1   # first sample of each new sign run
    cross = cross[np.diff(np.r_[-2, cross]) > 1] if len(cross) else cross
    return [(a, b) for a, b in zip(cross[:-1], cross[1:])]


def element_table(df: pd.DataFrame, task: str, axes: tuple[str, ...], order: int = 4,
                  vel_method: str = "central") -> pd.DataFrame:
    """All elements of one trial on the given axes, before the thresholds: axis, start, n,
    D (m), tf (s), vmean (mean |v|, m/s), vpeak (m/s), r (Pearson r of |v| with Equation 5),
    K = tf^6 / (60 D)^2 (Equation 4 solved for K, D in m)."""
    pos = lowpass(df[list(axes)].to_numpy(float), order)
    vel = velocity(pos, vel_method)
    rows = []
    for k, ax in enumerate(axes):
        p, v = pos[:, k], vel[:, k]
        for a, b in elements(p, v):
            seg = np.abs(v[a:b + 1])
            n = len(seg)
            D = abs(p[b] - p[a])
            tf = (n - 1) / FS
            if n < 3 or D == 0:
                continue
            prof = hoff_profile(n, D, tf)
            r = np.corrcoef(seg, prof)[0, 1]
            rows.append((ax, a, n, D, tf, seg.mean(), seg.max(), r))
    out = pd.DataFrame(rows, columns=["axis", "start", "n", "D", "tf", "vmean", "vpeak", "r"])
    out["K"] = out.tf**6 / (60 * out.D) ** 2
    return out


def keep(el: pd.DataFrame, task: str, vel_rule: str = "mean") -> pd.Series:
    """Methods, Data Processing thresholds. The 1 cm/s minimum is applied to the mean absolute
    velocity (`mean`) or to the peak (`peak`); the paper does not say which (claims O4)."""
    dmin, tmin = THRESHOLDS[task]
    vel = el.vmean if vel_rule == "mean" else el.vpeak
    return (el.D >= dmin) & (el.tf >= tmin) & (vel >= MIN_VEL)


def scaling(el: pd.DataFrame) -> tuple[float, float, float]:
    """Slope and Pearson r of log10 mean |v| on log10 D over the elements, and the element count."""
    x, y = np.log10(el.D.to_numpy()), np.log10(el.vmean.to_numpy())
    if len(x) < 3:
        return np.nan, np.nan, len(x)
    slope = np.polyfit(x, y, 1)[0]
    return slope, np.corrcoef(x, y)[0, 1], len(x)


# ---------------------------------------------------------------------------------------------
# Trials, axes and readings.

# The dataset's columns against the paper's axes. The paper's x is medio-lateral and y
# antero-posterior (Methods, Experimental Procedures). In the files the ruler movements, which
# the paper says are "in the x-direction" (Results, One-Dimensional Movements, paragraph 1),
# run along the column Y, and words are written along Y: the files' Y is the paper's x and the
# files' X the paper's y (shown in the notebook, finding `axes-swapped`).
PAPER_X, PAPER_Y, PAPER_Z = "y", "x", "z"


def task_axes(task: str) -> tuple[str, ...]:
    """Axes of the element pipeline: x and y for the two-dimensional tasks (Results, Drawing
    Ellipses, paragraph 3; Table S2), x, y and z for the three-dimensional tasks (Results,
    Three-Dimensional Movements; Table S3), x alone for the one-dimensional tasks (Results,
    One-Dimensional Movements, paragraph 1). Given as the files' columns."""
    if task in ("can", "random"):
        return (PAPER_X, PAPER_Y, PAPER_Z)
    if task.startswith("oned"):
        return (PAPER_X,)
    return (PAPER_X, PAPER_Y)


def trials(files: pd.DataFrame, s07_boston: str = "relabel") -> pd.DataFrame:
    """The trials of the 13 tasks. S07 has six files named Bostonca and none named Bostoncu;
    Bostonca04 to 06 have the pen lifts of cursive writing (finding `s07-boston-labels`).
    `relabel` (the assumption) takes them as Boston cursive, `drop` leaves S07 out of both
    Boston tasks."""
    t = files.dropna(subset=["task"])
    t = t[t.task.isin(TASKS)].copy()
    s07 = (t.subject == "S07") & (t.prefix == "bostonca")
    if s07_boston == "relabel":
        t.loc[s07 & (t["index"] >= 4), "task"] = "boston_cu"
    else:
        t = t[~(t.subject == "S07") | ~t.task.isin(["boston_ca", "boston_cu"])]
    return t.reset_index(drop=True)


def all_elements(data: dict, tr: pd.DataFrame, order: int = 4, vel_method: str = "central",
                 axes_of=task_axes) -> pd.DataFrame:
    """Element tables of every trial, with subject, task, file, and the two threshold rules."""
    out = []
    for r in tr.itertuples():
        el = element_table(data[r.path], r.task, axes_of(r.task), order, vel_method)
        el["subject"], el["task"], el["file"] = r.subject, r.task, r.name
        el["keep_mean"] = keep(el, r.task, "mean")
        el["keep_peak"] = keep(el, r.task, "peak")
        out.append(el)
    return pd.concat(out, ignore_index=True)


def per_subject(el: pd.DataFrame, vel_rule: str = "mean") -> pd.DataFrame:
    """Per subject and task: element count, mean and median shape r (claims O6 a and b), mean K
    (D in m), and the slope and r of the log-log regression over all the task's elements."""
    k = el[el[f"keep_{vel_rule}"]]
    rows = []
    for (task, subject), d in k.groupby(["task", "subject"]):
        slope, rr, n = scaling(d)
        rows.append(dict(task=task, subject=subject, n=n, r_mean=d.r.mean(), r_median=d.r.median(),
                         K=d.K.mean(), slope=slope, reg_r=rr))
    return pd.DataFrame(rows)


def group(per: pd.DataFrame, cols=("r_mean", "r_median", "slope", "reg_r", "K")) -> pd.DataFrame:
    """Mean and SD over subjects, by task, in Table S1 order."""
    g = per.groupby("task")[list(cols)].agg(["mean", "std"])
    g.insert(0, ("n_subjects", ""), per.groupby("task").size())
    return g.reindex([t for t in TASKS if t in g.index])


def element_profiles(data: dict, tr: pd.DataFrame, vel_rule: str = "mean", order: int = 4,
                     npts: int = 20) -> pd.DataFrame:
    """Amplitude-normalized |v| of every retained element (|v| / max |v|), sampled at `npts`
    points of normalized time, at the midpoints (i + 0.5) / npts (claims O9; the midpoints, a
    standard choice, avoid the zeros at the ends). One row per element: subject, task, axis,
    then the profile."""
    grid = (np.arange(npts) + 0.5) / npts
    rows = []
    for r in tr.itertuples():
        axes = task_axes(r.task)
        pos = lowpass(data[r.path][list(axes)].to_numpy(float), order)
        vel = velocity(pos)
        el = element_table(data[r.path], r.task, axes, order)
        el = el[keep(el, r.task, vel_rule)]
        for e in el.itertuples():
            k = axes.index(e.axis)
            seg = np.abs(vel[e.start:e.start + e.n, k])
            prof = np.interp(grid, np.linspace(0, 1, e.n), seg / seg.max())
            rows.append((r.subject, r.task, e.axis, *prof))
    return pd.DataFrame(rows, columns=["subject", "task", "axis", *range(npts)])
