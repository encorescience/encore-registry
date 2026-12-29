"""Loading and measures for the sleep scores of DRYAD:x0k6djhn4, version 207467.

Bush et al. (2022), eLife 11, e80206, doi:10.7554/elife.80206.

Each sleep file is an export of Sirenia Sleep: ten header lines, then one row per 10 s epoch with a
clock time, a time stamp (days, UTC), a sleep score (1 wake, 2 NREM, 3 REM, 255 unscored) and the
power in fixed bands of each EEG lead and the EMG. There are no raw signals or spectra. The files are
read in place, where the registry stages them (docs/archives/dryad.md).

Where the parameters come from:

- 10 s epochs: Methods, EEG/LFP recording/scoring ("in 10 s. epochs").
- Restriction from ZT 0 to 6 and recovery from ZT 6 to 24: Methods, Sleep restriction.
- Readings of a NREM bout and of a brief arousal: the criterion of fig4s1b-more-fragmentation-after-defeat.
- `split_plot`: time repeated within a unit and the group between units, the form the criterion of
  fig2c-cno-nrem-six-hours names (a). `within_two_way`: both factors within mouse, its reading (b).
- Pooled error (units and residual together) for the comparisons per bin: the way GraphPad Prism, which
  the paper names (key resources table), compares columns within each row of a repeated measures design.
  The other two usual error terms are shown beside it.
- `two_way` with type III sums of squares: Prism's method for unequal groups. Type II is shown beside it.
"""
import csv
import hashlib
import io
import json
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

VERSION = "207467"
ROOT = Path("/tmp") / "dryad" / "x0k6djhn4" / VERSION  # where the registry stages Dryad files (docs/archives/dryad.md)
FILES_URL = f"https://datadryad.org/api/v2/versions/{VERSION}/files?per_page=100&page="
WAKE, NREM, REM, UNSCORED = 1, 2, 3, 255
HOUR = 360  # epochs of 10 s


def listed_files():
    """The version's public file list on Dryad: name to (size, SHA-256)."""
    out, page, total = {}, 1, None
    while total is None or len(out) < total:
        with urllib.request.urlopen(FILES_URL + str(page), timeout=60) as r:
            d = json.load(r)
        total = d["total"]
        for f in d["_embedded"]["stash:files"]:
            out[f["path"]] = (f["size"], f["digest"])
        page += 1
    return out


def sha256(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()


def header(name):
    """The header's start and end, as (time stamp, clock time)."""
    with open(ROOT / name, encoding="utf-8-sig") as f:
        rows = [next(f).split(",") for _ in range(4)]
    return tuple(rows[2][1:3]), tuple(rows[3][1:3])


def load(name):
    """One sleep file: a table with the file's columns and `score`, `stamp` (days, UTC) and `utc_hour`."""
    lines = (ROOT / name).read_text(encoding="utf-8-sig").split("\n")
    d = pd.read_csv(io.StringIO("\n".join(lines[10:])), low_memory=False)
    d["score"] = pd.to_numeric(d.iloc[:, 4]).astype(int)
    d["stamp"] = pd.to_numeric(d["Time Stamp"])
    d["utc_hour"] = d["stamp"] % 1 * 24
    return d


def band_columns(d):
    """The power columns of the EEG leads and the EMG, in file order."""
    return [c for c in d.columns if c.startswith(("EEG", "EMG"))]


def minutes(score, state, bins):
    """Minutes in a state in each of `bins` equal parts of the recording."""
    return (score.reshape(bins, -1) == state).sum(1) / 6


def split_plot(y, group):
    """ANOVA of y (units by times) with time within unit and group between units. For complete data the
    group effect and the interaction do not depend on the type of sums of squares."""
    y, group = np.asarray(y, float), np.asarray(group)
    n, t = y.shape
    levels = np.unique(group)
    a = len(levels)
    gm = y.mean()
    ss_unit = t * ((y.mean(1) - gm) ** 2).sum()
    ss_group = sum(t * (group == g).sum() * (y[group == g].mean() - gm) ** 2 for g in levels)
    ss_time = n * ((y.mean(0) - gm) ** 2).sum()
    ss_cells = sum((group == g).sum() * ((y[group == g].mean(0) - gm) ** 2).sum() for g in levels)
    ss_int = ss_cells - ss_group - ss_time
    ss_error = ((y - gm) ** 2).sum() - ss_unit - ss_time - ss_int
    ss_within_group = ss_unit - ss_group
    d1, d2, d3, d4 = a - 1, n - a, (a - 1) * (t - 1), (n - a) * (t - 1)
    f_group = (ss_group / d1) / (ss_within_group / d2)
    f_int = (ss_int / d3) / (ss_error / d4)
    return {"F_group": f_group, "df_group": (d1, d2), "p_group": stats.f.sf(f_group, d1, d2),
            "F_int": f_int, "df_int": (d3, d4), "p_int": stats.f.sf(f_int, d3, d4),
            "ms_pooled": (ss_within_group + ss_error) / (d2 + d4), "df_pooled": d2 + d4,
            "ms_error": ss_error / d4, "df_error": d4}


def within_two_way(y):
    """ANOVA of y (mice by conditions by times) with both factors within mouse."""
    y = np.asarray(y, float)
    n, a, b = y.shape
    gm = y.mean()
    m, c, t = y.mean((1, 2)), y.mean((0, 2)), y.mean((0, 1))
    mc, mt, ct = y.mean(2), y.mean(1), y.mean(0)
    ss_c = n * b * ((c - gm) ** 2).sum()
    ss_mc = b * ((mc - m[:, None] - c[None] + gm) ** 2).sum()
    ss_ct = n * ((ct - c[:, None] - t[None] + gm) ** 2).sum()
    resid = (y - mc[:, :, None] - mt[:, None, :] - ct[None] + m[:, None, None] + c[None, :, None]
             + t[None, None, :] - gm)
    d1, d2, d3, d4 = a - 1, (a - 1) * (n - 1), (a - 1) * (b - 1), (a - 1) * (b - 1) * (n - 1)
    fc, fi = (ss_c / d1) / (ss_mc / d2), (ss_ct / d3) / ((resid ** 2).sum() / d4)
    return {"F_cond": fc, "df_cond": (d1, d2), "p_cond": stats.f.sf(fc, d1, d2),
            "F_int": fi, "df_int": (d3, d4), "p_int": stats.f.sf(fi, d3, d4)}


def two_way(y, a, b, kind=3):
    """F, p and error degrees of freedom of the main effect of a in an ordinary two by two ANOVA."""
    y = np.asarray(y, float)
    u, v = np.where(a, 1.0, -1.0), np.where(b, 1.0, -1.0)
    x = np.c_[np.ones(len(y)), v, u * v, u]

    def rss(cols):
        z = x[:, cols]
        return ((y - z @ np.linalg.lstsq(z, y, rcond=None)[0]) ** 2).sum()

    df = len(y) - 4
    error = rss([0, 1, 2, 3]) / df
    ss = rss([0, 1, 2]) - rss([0, 1, 2, 3]) if kind == 3 else rss([0, 1]) - rss([0, 1, 3])
    f = ss / error
    return f, stats.f.sf(f, 1, df), df


def holm_sidak(p):
    p = np.asarray(p, float)
    order = np.argsort(p)
    m = len(p)
    adj = np.maximum.accumulate(1 - (1 - p[order]) ** (m - np.arange(m)))
    out = np.empty(m)
    out[order] = np.minimum(adj, 1)
    return out


def runs(score):
    """The runs of equal score: a list of (state, length in epochs)."""
    edges = np.r_[0, np.where(np.diff(score) != 0)[0] + 1, len(score)]
    return [(int(score[i]), int(j - i)) for i, j in zip(edges[:-1], edges[1:])]


def fragmentation(score):
    """Bout number under both readings, stage shifts, and brief arousals under both readings."""
    r = runs(score)
    nrem = [n for s, n in r if s == NREM]
    wake = [r[i][1] for i in range(1, len(r) - 1)
            if r[i][0] == WAKE and r[i - 1][0] in (NREM, REM) and r[i + 1][0] in (NREM, REM)]
    return {"bouts_a": len(nrem), "bouts_b": sum(n >= 2 for n in nrem), "shifts": len(r) - 1,
            "arousals_a": sum(n == 1 for n in wake), "arousals_b": sum(n <= 2 for n in wake)}


FIG1_FILES = {"before": "FIG1_Chronic_sleep_dep_study_-_BSLN.csv",
              "after": "FIG_1_Chronic_sleep_dep_study-_post_defeat_and_sleep_restriction.csv"}


def avoidance_fig1(second=False):
    """Seconds in each zone per mouse, defeat (before, after) and session (1 empty cage, 2 CD1 mouse).
    The two trials of a mouse are taken in file order: the Methods give the empty cage first.
    Each file has two sets of zone columns for the same trials; `second` reads the second (`Arena2` and on)."""
    zones = {"before": {"nose interact": "For nose-point in Interaction 1", "center interact": "For center-point in Interaction 1",
                        "nose approach": "For nose-point in approach", "center approach": "For center-point in approach"},
             "after": {"nose interact": "For nose-point in Interact", "center interact": "For center-point in Interact",
                       "nose approach": "nose-point in Approach", "center approach": "For center-point in Approach"}}
    if second:
        zones = {"before": {f"{p} {z}": f"For {p}-point in {c} 2" for p in ("nose", "center") for z, c in (("interact", "Interaction"), ("approach", "approach"))},
                 "after": {f"{p} {z}": f"For {p}-point in {c}2" for p in ("nose", "center") for z, c in (("interact", "Interact"), ("approach", "Approach"))}}
    out = []
    for when, name in FIG1_FILES.items():
        d = pd.read_csv(ROOT / name).rename(columns=str.strip)
        d["session"] = d.groupby("animal #").cumcount() + 1
        t = d[["animal #", "session"]].rename(columns={"animal #": "mouse"}).assign(when=when)
        out.append(t.assign(**{z: d[c].values for z, c in zones[when].items()}))
    return pd.concat(out, ignore_index=True)


def avoidance_fig2():
    """Seconds in each zone per experiment, pair of trials (taken as a mouse) and session."""
    rows, exp = [], None
    with open(ROOT / "FIG2_Social_Avoidance_.csv", encoding="utf-8-sig") as f:
        for r in list(csv.reader(f))[2:]:
            if r[0].startswith("Exp"):
                exp = r[0]
            elif r[0].startswith("Trial"):
                k = int(r[0].split()[1])
                rows.append({"exp": exp, "mouse": (k + 1) // 2, "session": 2 - k % 2, "nose approach": float(r[3]),
                             "nose interact": float(r[4]), "center approach": float(r[9]), "center interact": float(r[10])})
    return pd.DataFrame(rows)


def ratios(d, keys):
    """Interaction ratio (session 2 over session 1) per mouse, under each zone a file could mean."""
    z = {k: d[k] for k in ("nose interact", "center interact", "nose approach", "center approach")}
    z["nose both"] = d["nose interact"] + d["nose approach"]
    z["center both"] = d["center interact"] + d["center approach"]
    w = pd.DataFrame(z).set_index([d[k] for k in keys] + [d["session"]]).unstack("session")
    return pd.DataFrame({k: w[k][2] / w[k][1] for k in z})
