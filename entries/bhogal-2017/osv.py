"""Loading and measures for PhysioNet osv 1.0.0 (Bhogal & Mani 2017, Front. Physiol. 8:555).

The project holds one hour of pulse oximetry (SpO2, %, 1 sample/s) from each of 36 people, as
WFDB records (`.hea`, `.dat`) and as plain text (`.txt`), with `participants.csv` (sex, smoking
status, BMI, age) and `matlab-script.m`, the authors' MATLAB script for one record. Every file
is read whole from https://physionet.org/files/osv/1.0.0/ into memory and its SHA-256 checked
against the version's SHA256SUMS.txt; nothing is written to disk.

Where the parameters come from:

- Mean and SD of SpO2: the claims file (table1-mean-sd-spo2). The SD uses n - 1, a standard
  choice the claims file names; it cannot change an outcome at 3600 samples.
- Poincare SD1 and SD2: the standard formulas the claims file names, as the paper gives none.
- DFA: `dfa_curve` follows PhysioNet's dfa.c (physionet.org/files/dfa/1.0.0/dfa.c), the
  "Software shared at PhysioNet" of the Methods (Detrended fluctuation analysis) and the
  program that the `dfa` call of the dataset's matlab-script.m runs (the WFDB Toolbox wrapper):
  the series is integrated, each box is detrended with a straight line, F(n)^2 is the summed
  squared residual over the non-overlapping boxes from the start divided by the number of
  points they cover, and box sizes run from 4 to N/4 with ratio 2^(1/8) (`rscale`).
  The split into alpha1 and alpha2 is open in the paper; `ALPHA_READINGS` holds the claims
  file's readings (a) and (b), and (c), the split of matlab-script.m, which fits
  `regression(S(1:24), V(1:24))` and `regression(S(25:end), V(25:end))`, that is box sizes 4
  to 45 and 49 to N/4. The script calls `dfa(A)` with no options, so the wrapper (mcode/dfa.m of
  github.com/ikarosilva/wfdb-app-toolbox at 6e81e0d) passes no flags to dfa.c: linear detrending,
  the series integrated, boxes from 4 to N/4, and log10 n and log10 F(n) returned.
- Sample entropy: `sampen` follows PhysioNet's sampen.m and sampenc.m
  (physionet.org/files/sampen/1.0.0/matlab/1.1-1/), the "MATLAB codes shared at PhysioNet" of
  the Methods: the series is standardised (mean removed, divided by the root mean square,
  sflag 1), matches are |difference| < r, and the function returns the estimates for
  m = 0 to M - 1. The Methods give m 2 and r 0.2.
- Multiscale entropy: `mse` follows PhysioNet's mse.c (physionet.org/physiotools/mse/mse.c),
  which the `msentropy` call of matlab-script.m runs through the WFDB Toolbox: coarse-graining
  by non-overlapping means, scales 1 to 20, m 2, tolerance r times the SD (n - 1) of the
  original series, matches |difference| <= r, and nlin/scale - m templates. Its defaults are
  r 0.15. The script calls `msentropy(A)` with no options, and the wrapper (mcode/msentropy.m,
  same repository and commit) then passes no flags to mse.c, whose defaults (m 2, r 0.15, scales
  1 to 20) apply. The claims file names readings of r (0.2 or 0.15) and of the SD the tolerance uses
  (the original series, or each coarse-grained series as sampen.m would standardise it).
- Artifacts: the visual scan of the Methods cannot be repeated. `clean_artifacts` is the claims
  file's reading (b): values of 0 or above 100 replaced by the mean of the other values, and a
  recording with more than 5% such values dropped.
"""

from __future__ import annotations

import hashlib
import io
import math

import fsspec
import numpy as np
import pandas as pd
import wfdb

SLUG = "osv"
VERSION = "1.0.0"
DOI = "10.13026/c2th47"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"
PN_DIR = f"{SLUG}/{VERSION}"

AGE_CUT = 35          # Methods, Study population: "young" under 35, "old" 35 and over
SAMPEN_M, SAMPEN_R = 2, 0.2   # Methods, Sample entropy
MAX_SCALE = 20        # mse.c default; claims file (scale df 19)
ALPHA_READINGS = {
    "a: 4-16 / 16-64": ((4, 16), (16, 64)),
    "b: 4-16 / 16-N/4": ((4, 16), (16, None)),
    "c: script, 4-45 / 49-N/4": ((4, 45), (49, None)),
}
MSE_READINGS = {   # (r, tolerance SD from the original series or from each coarse-grained one)
    "a-i: r 0.2, original SD": (0.2, "original"),
    "a-ii: r 0.2, per-scale SD": (0.2, "scale"),
    "b-i: r 0.15, original SD": (0.15, "original"),
    "b-ii: r 0.15, per-scale SD": (0.15, "scale"),
}


def read_bytes(path: str) -> bytes:
    with fsspec.open(BASE + path, "rb", block_size=2**20) as f:
        return f.read()


def checksums() -> dict[str, str]:
    """The version's SHA256SUMS.txt, as {path: sha256}."""
    text = read_bytes("SHA256SUMS.txt").decode()
    return {line.split()[1]: line.split()[0] for line in text.splitlines() if line.strip()}


def read_checked(path: str, sums: dict[str, str]) -> tuple[bytes, str]:
    data = read_bytes(path)
    digest = hashlib.sha256(data).hexdigest()
    if digest != sums[path]:
        raise ValueError(f"SHA-256 of {path} is {digest}, the version lists {sums[path]}")
    return data, digest


def load():
    """Read every file of the version, checked against SHA256SUMS.txt.

    Returns (participants table, {record: dict}, {path: sha256}). Each record holds the WFDB
    signal (`x`, % SpO2), its header fields, and the `.txt` series (`txt`).
    """
    sums = checksums()
    read = {}
    records_txt, read["RECORDS"] = read_checked("RECORDS", sums)
    names = records_txt.decode().split()
    csv, read["participants.csv"] = read_checked("participants.csv", sums)
    participants = pd.read_csv(io.BytesIO(csv))
    participants.columns = [c.strip() for c in participants.columns]
    script, read["matlab-script.m"] = read_checked("matlab-script.m", sums)
    recs = {}
    for name in names:
        for ext in (".hea", ".dat", ".txt"):
            data, read[name + ext] = read_checked(name + ext, sums)
            if ext == ".txt":
                txt = np.array([float(v) for v in data.decode().split()])
        rec = wfdb.rdrecord(name, pn_dir=PN_DIR)
        comments = dict(c.split(": ", 1) for c in rec.comments if ": " in c)
        recs[name] = {
            "x": rec.p_signal[:, 0].astype(float),
            "fs": rec.fs, "units": rec.units[0], "sig_name": rec.sig_name[0],
            "gain": rec.adc_gain[0], "baseline": rec.baseline[0], "header": comments,
            "txt": txt,
        }
    unread = sorted(set(sums) - set(read))
    return participants, recs, read, unread, script.decode()


def series(rec) -> np.ndarray:
    """The WFDB signal rounded to the 0.1 % of the text files (the 16-bit storage adds < 2e-4)."""
    return np.round(rec["x"], 1)


def clean_artifacts(x: np.ndarray):
    """Reading (b): values of 0 or above 100 % replaced by the mean of the rest.

    Returns (cleaned series, fraction replaced)."""
    bad = (x <= 0) | (x > 100)
    y = x.copy()
    if bad.any():
        y[bad] = x[~bad].mean()
    return y, bad.mean()


def poincare(x: np.ndarray) -> tuple[float, float]:
    d = np.diff(x)
    s = x[1:] + x[:-1]
    return float(np.std(d / math.sqrt(2), ddof=1)), float(np.std(s / math.sqrt(2), ddof=1))


def rscale(minbox: int, maxbox: int, ratio: float = 2 ** (1 / 8)) -> list[int]:
    """Box sizes as dfa.c's rscale() makes them."""
    rslen = int(math.log10(maxbox / minbox) / math.log10(ratio) + 1.5)
    rs, ir = [minbox], 1
    while len(rs) < rslen and rs[-1] < maxbox:
        rw = int(minbox * ratio ** ir + 0.5)
        if rw > rs[-1]:
            rs.append(rw)
        ir += 1
    if rs[-1] > maxbox:
        rs.pop()
    return rs


def dfa_curve(x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """dfa.c with its defaults (linear detrending, boxes 4 to N/4): box sizes n and F(n)."""
    y = np.cumsum(x)
    npts = len(y)
    sizes = rscale(4, npts // 4)
    f = []
    for n in sizes:
        nb = npts // n
        boxes = y[: nb * n].reshape(nb, n)
        t = np.arange(1, n + 1, dtype=float)
        tc = t - t.mean()
        bc = boxes - boxes.mean(axis=1, keepdims=True)
        slope = bc @ tc / (tc @ tc)
        resid = bc - slope[:, None] * tc[None, :]
        f.append(math.sqrt((resid ** 2).sum() / (nb * n)))
    return np.array(sizes), np.array(f)


def alpha(sizes: np.ndarray, f: np.ndarray, lo: int, hi: int | None) -> float:
    """Least-squares slope of log10 F on log10 n over lo <= n <= hi (hi None: the largest)."""
    hi = sizes.max() if hi is None else hi
    sel = (sizes >= lo) & (sizes <= hi)
    return float(np.polyfit(np.log10(sizes[sel]), np.log10(f[sel]), 1)[0])


def _runs_by_lag(y: np.ndarray, tol: float, strict: bool):
    """For each lag d, the boolean match of y[i] and y[i+d]."""
    for d in range(1, len(y)):
        diff = np.abs(y[d:] - y[:-d])
        yield d, (diff < tol) if strict else (diff <= tol)


def sampen(x: np.ndarray, M: int, r: float) -> np.ndarray:
    """PhysioNet sampen.m (sflag 1) and sampenc.m: estimates for m = 0, ..., M - 1."""
    y = x - x.mean()
    y = y / math.sqrt(np.mean(y ** 2))
    n = len(y)
    A = np.zeros(M)
    B = np.zeros(M)
    for d, eq in _runs_by_lag(y, r, strict=True):
        # eq[i] is the match of y[i] and y[i+d]; the run ending at i counts consecutive matches.
        e = eq.astype(int)
        # run length of consecutive ones ending at each position
        idx = np.where(e == 0, np.arange(len(e)), -1)
        last_zero = np.maximum.accumulate(idx)
        run = np.where(e == 1, np.arange(len(e)) - last_zero, 0)
        j_is_last = (np.arange(len(e)) + d) == n - 1
        for m in range(1, M + 1):
            hit = run >= m
            A[m - 1] += hit.sum()
            B[m - 1] += (hit & ~j_is_last).sum()
    N = n * (n - 1) / 2
    Bprev = np.concatenate([[N], B[: M - 1]])
    with np.errstate(divide="ignore"):
        return -np.log(A / Bprev)


def _mse_sampen(y: np.ndarray, m: int, tol: float) -> float:
    """mse.c SampleEntropy for one coarse-grained series y and absolute tolerance tol."""
    nt = len(y) - m
    cm = cm1 = 0
    for d in range(1, nt):
        eq = np.abs(y[d:] - y[:-d]) <= tol      # pairs (i, i + d)
        k = nt - d                                # templates i with i + d < nt
        ok = np.ones(k, dtype=bool)
        for s in range(m):
            ok &= eq[s: s + k]
        cm += ok.sum()
        cm1 += (ok & eq[m: m + k]).sum()
    if cm == 0 or cm1 == 0:
        return -math.log(1 / (nt * (nt - 1)))
    return -math.log(cm1 / cm)


def coarse(x: np.ndarray, scale: int) -> np.ndarray:
    n = len(x) // scale
    return x[: n * scale].reshape(n, scale).mean(axis=1)


def mse(x: np.ndarray, r: float, sd_from: str, m: int = 2, max_scale: int = MAX_SCALE) -> np.ndarray:
    """Multiscale entropy, scales 1 to max_scale, as mse.c computes it.

    sd_from "original": tolerance r * SD (n - 1) of the original series (mse.c).
    sd_from "scale": r * the root mean square of each mean-removed coarse-grained series
    (sampen.m's standardisation applied at each scale)."""
    sd0 = np.std(x, ddof=1)
    out = []
    for s in range(1, max_scale + 1):
        y = coarse(x, s)
        sd = sd0 if sd_from == "original" else math.sqrt(np.mean((y - y.mean()) ** 2))
        out.append(_mse_sampen(y, m, r * sd))
    return np.array(out)


def measures(x: np.ndarray) -> dict:
    """Every per-participant measure the claims use, for one series."""
    sizes, f = dfa_curve(x)
    sd1, sd2 = poincare(x)
    out = {"n": len(x), "mean": float(x.mean()), "sd": float(np.std(x, ddof=1)), "sd1": sd1, "sd2": sd2}
    for name, ((l1, h1), (l2, h2)) in ALPHA_READINGS.items():
        out[f"alpha1 {name}"] = alpha(sizes, f, l1, h1)
        out[f"alpha2 {name}"] = alpha(sizes, f, l2, h2)
    e = sampen(x, 3, SAMPEN_R)
    out["sampen m0"], out["sampen m1"], out["sampen m2"] = (float(v) for v in e)
    for name, (r, sd_from) in MSE_READINGS.items():
        out[f"mse {name}"] = mse(x, r, sd_from)
    return out


def mixed_anova(values: np.ndarray, group: np.ndarray) -> dict:
    """Two-way ANOVA, group between subjects and scale within (split-plot), on values
    (subjects x scales). Returns F and p for group, scale and their interaction. With unequal
    groups the scale and interaction sums of squares use subject-weighted means (a sequential
    decomposition); the group test, the one the claim uses, does not depend on this."""
    from scipy import stats
    n, k = values.shape
    groups = np.unique(group)
    gm = values.mean()
    subj = values.mean(axis=1)
    ss_total = ((values - gm) ** 2).sum()
    ss_between = k * ((subj - gm) ** 2).sum()
    ss_group = sum(k * (group == g).sum() * (values[group == g].mean() - gm) ** 2 for g in groups)
    ss_subj = ss_between - ss_group
    ss_scale = n * ((values.mean(axis=0) - gm) ** 2).sum()
    cell = sum((group == g).sum() * ((values[group == g].mean(axis=0) - gm) ** 2).sum() for g in groups)
    ss_inter = cell - ss_group - ss_scale
    ss_res = ss_total - ss_between - ss_scale - ss_inter
    df_g, df_s, df_sc = len(groups) - 1, n - len(groups), k - 1
    df_i, df_r = df_g * df_sc, df_s * df_sc
    f_g = (ss_group / df_g) / (ss_subj / df_s)
    f_sc = (ss_scale / df_sc) / (ss_res / df_r)
    f_i = (ss_inter / df_i) / (ss_res / df_r)
    return {
        "F_group": f_g, "df_group": (df_g, df_s), "p_group": stats.f.sf(f_g, df_g, df_s),
        "F_scale": f_sc, "df_scale": (df_sc, df_r), "p_scale": stats.f.sf(f_sc, df_sc, df_r),
        "F_inter": f_i, "df_inter": (df_i, df_r), "p_inter": stats.f.sf(f_i, df_i, df_r),
    }


def anova_no_replication(table: np.ndarray) -> dict:
    """Two-way ANOVA without replication on a rows x columns table (one value per cell).
    Rows are groups, columns scales."""
    from scipy import stats
    a, b = table.shape
    gm = table.mean()
    ss_r = b * ((table.mean(axis=1) - gm) ** 2).sum()
    ss_c = a * ((table.mean(axis=0) - gm) ** 2).sum()
    ss_e = ((table - gm) ** 2).sum() - ss_r - ss_c
    df_r, df_c, df_e = a - 1, b - 1, (a - 1) * (b - 1)
    f_r = (ss_r / df_r) / (ss_e / df_e)
    f_c = (ss_c / df_c) / (ss_e / df_e)
    return {"F_group": f_r, "df_group": (df_r, df_e), "p_group": stats.f.sf(f_r, df_r, df_e),
            "F_scale": f_c, "df_scale": (df_c, df_e), "p_scale": stats.f.sf(f_c, df_c, df_e)}
