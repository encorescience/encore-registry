"""Loading and statistics for Li et al. (2021), eLife 10:e67638, on Dryad dataset 8931zcrq7.

The dataset is the paper's source data: one Excel workbook per figure or figure supplement,
each holding one value per animal (behaviour percentages, ratios, distances, and the mean
dF/F before and after a behaviour for the photometry). Dryad downloads need a token, so the
files of the pinned version are staged, checked against Dryad's SHA-256 digests, in
``DATA_DIR`` before a run (docs/archives/dryad.md); they are read there in place.

Where each method comes from:

- Independent and paired t-tests, two-way (repeated measures) ANOVA, Tukey post hoc tests:
  Methods, Data analysis ("Comparisons between two groups were performed by unpaired or paired
  t- tests ... Two-way ANOVAs or two-way repeated measures ANOVAs ... Post-hoc comparisons were
  conducted using Tukey"), and the claims file's procedures IT, RM, CG, PH and FP.
- Sums of squares of type III: JASP's default, the software the Methods name (JASP 14.0). With one
  between and one two-level within factor, the interaction F is the one-way ANOVA of the
  difference scores and does not depend on the type.
- Tukey tests after a repeated measures ANOVA (``mixed_posthoc``): the paper says only "Tukey".
  Assumption: JASP's default, which compares every pair of cell means with the standard error of
  the multivariate model (the within-subject covariance pooled over groups, residual df = animals
  minus groups) and adjusts with the studentized range over all cells. A variant without pooling
  (a paired t-test within the group, Tukey-adjusted over the same family) is also returned.
- Tukey tests after a between-subjects two-way ANOVA (``between_posthoc``): Tukey HSD over the
  four cells with the pooled residual mean square, the standard procedure.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

DATASET = "8931zcrq7"
VERSION = "124618"
DOI = "10.5061/dryad.8931zcrq7"
DATA_DIR = Path("/tmp") / "dryad" / DATASET / VERSION   # where the files are staged (docs/archives/dryad.md)


def path(name: str) -> Path:
    return DATA_DIR / name


def sha256(name: str) -> str:
    return hashlib.sha256(path(name).read_bytes()).hexdigest()


def book(name: str) -> dict[str, pd.DataFrame]:
    """Every sheet of a workbook, without headers."""
    return pd.read_excel(path(name), sheet_name=None, header=None)


def sheet(name: str, sheet_name: str) -> pd.DataFrame:
    return pd.read_excel(path(name), sheet_name=sheet_name, header=None)


def _num(v):
    if isinstance(v, (int, float, np.integer, np.floating)) and not pd.isna(v):
        return float(v)
    return None


NUMBER_TEXT = re.compile(r"\s*-?\d+(\.\d+)?\s*")


def _num_or_text(v):
    """A number, or a number stored as text (45 cells of Figure 3 supplement 2C are)."""
    if isinstance(v, str) and NUMBER_TEXT.fullmatch(v):
        return float(v)
    return _num(v)


def _cells(df, r, c):
    return df.iat[r, c] if r < df.shape[0] and c < df.shape[1] else np.nan


# ---------------------------------------------------------------- layouts


def groups(df: pd.DataFrame) -> dict[str, np.ndarray]:
    """A sheet with an 'Animals' header row and one column per group (Figure 1G, 2C ...)."""
    r, c = next((r, c) for r in range(df.shape[0]) for c in range(df.shape[1])
                if df.iat[r, c] == "Animals")
    out = {}
    for cc in range(c + 1, df.shape[1]):
        name = df.iat[r, cc]
        if not isinstance(name, str):
            continue
        vals = [_num(df.iat[rr, cc]) for rr in range(r + 1, df.shape[0])]
        out[name.strip()] = np.array([v for v in vals if v is not None])
    return out


def off_on(df: pd.DataFrame) -> list[dict]:
    """Blocks of (Animals, OFF, ON) columns, each titled in the row above (Figure 1I to 1L ...).

    Returns one dict per block: title, animals, off, on (row-aligned per animal).
    """
    blocks = []
    for r in range(df.shape[0]):
        for c in range(df.shape[1]):
            if df.iat[r, c] == "Animals" and _cells(df, r, c + 1) == "OFF":
                title = df.iat[r - 1, c] if r > 0 else ""
                animals, off, on = [], [], []
                rr = r + 1
                while rr < df.shape[0] and isinstance(df.iat[rr, c], str) and df.iat[rr, c].strip():
                    animals.append(df.iat[rr, c].strip())
                    off.append(_num(df.iat[rr, c + 1]))
                    on.append(_num(df.iat[rr, c + 2]))
                    rr += 1
                blocks.append({"title": str(title).strip(), "row": r, "col": c, "animals": animals,
                               "off": np.array(off, float), "on": np.array(on, float)})
    return blocks


def chemo(df: pd.DataFrame) -> pd.DataFrame:
    """Figure 3 layout: triples of (Treatment, Name, value). One row per animal and treatment."""
    rows = []
    for r in range(1, df.shape[0]):
        for c in range(df.shape[1] - 2):
            t, n, v = df.iat[r, c], df.iat[r, c + 1], _num_or_text(df.iat[r, c + 2])
            if t in ("Saline", "CNO") and isinstance(n, str) and v is not None:
                m = re.match(r"(Female|Male)_([A-Za-z]+)(\d+)$", n.strip())
                rows.append({"treatment": t, "name": n.strip(), "sex": m.group(1),
                             "group": m.group(2).upper().replace("GI", "Gi").replace("GQ", "Gq")
                             .replace("DIO", "Dio"), "value": v})
    return pd.DataFrame(rows)


def chemo_wide(df: pd.DataFrame) -> pd.DataFrame:
    """Figure 3 in wide form: one row per animal with its saline and CNO values (paired by name)."""
    long = chemo(df)
    w = long.pivot_table(index=["sex", "group", "name"], columns="treatment", values="value",
                         aggfunc="first").reset_index()
    return w[["sex", "group", "name", "Saline", "CNO"]]


DRUG_COLUMNS = {  # sheet -> {(sex, measure): column}; male values left, female right
    4: {("Male", 0): 1, ("Female", 0): 3},
    5: {("Male", 0): 1, ("Female", 0): 4},
    6: {("Male", 0): 1, ("Male", 1): 2, ("Female", 0): 4, ("Female", 1): 5},
}
CONDITIONS = ["Vehicle + Saline", "Vehicle + CNO", "8-OH-DPAT + Saline", "8-OH-DPAT + CNO",
              "MDL 100907 + Saline", "MDL 100907 + CNO"]


def drug(df: pd.DataFrame, measure: int = 0) -> pd.DataFrame:
    """Figure 6 layout: blocks titled by condition, male values left and female right.

    Rows are kept in their order in the sheet (``row`` = position within the block, 1-based), which
    is what links an animal's saline and CNO values (checked against Figure 6 figure supplement 1).
    """
    cols = DRUG_COLUMNS[df.shape[1]]
    starts = [(r, str(df.iat[r, 0]).strip()) for r in range(df.shape[0])
              if str(df.iat[r, 0]).strip() in CONDITIONS]
    rows = []
    for i, (r0, cond) in enumerate(starts):
        r1 = starts[i + 1][0] if i + 1 < len(starts) else df.shape[0]
        drug_name, treat = [s.strip() for s in cond.split("+")]
        for sex in ("Male", "Female"):
            c = cols[(sex, measure)]
            k = 0
            for r in range(r0 + 1, r1):
                v = _num(df.iat[r, c])
                if v is None:
                    continue
                k += 1
                rows.append({"sex": sex, "drug": drug_name, "treatment": treat, "row": k, "value": v})
    return pd.DataFrame(rows)


def differences(df: pd.DataFrame) -> dict[tuple[str, str], np.ndarray]:
    """Figure 6 figure supplement 1: (title, sex) -> the listed Saline minus CNO differences."""
    out = {}
    titles = [(r, c, str(df.iat[r, c]).strip()) for r in range(df.shape[0]) for c in range(df.shape[1])
              if isinstance(df.iat[r, c], str) and df.iat[r, c].strip().startswith("(")]
    for r, c, title in titles:
        hdr = r + 1
        for cc in range(df.shape[1]):
            h = df.iat[hdr, cc]
            if isinstance(h, str) and h.strip() in ("Male", "Female", "Femle"):
                sex = "Male" if h.strip() == "Male" else "Female"
                vals = []
                for rr in range(hdr + 1, df.shape[0]):
                    v = _num(df.iat[rr, cc])
                    if v is None:
                        if isinstance(df.iat[rr, cc], str) or (rr + 1 < df.shape[0] and
                                                               _num(df.iat[rr + 1, cc]) is None):
                            break
                        continue
                    vals.append(v)
                out[(re.sub(r"\s+", " ", title), sex)] = np.array(vals)
    return out


def photometry(df: pd.DataFrame) -> dict[tuple[str, str], pd.DataFrame]:
    """Photometry layout (Figures 4 and 5 and their supplements).

    A block starts with a behaviour name in column 0 and 'Female' / 'Male' beside it; the next row
    names the 'After' and 'Before' columns of each sex. Returns (behaviour, sex) -> frame with
    columns animal, before, after. A section title (DMSO, Anti-5-HT) above a block is prefixed.
    """
    out = {}
    section = ""
    for r in range(df.shape[0]):
        lab = df.iat[r, 0]
        if not isinstance(lab, str) or not lab.strip():
            continue
        row = [df.iat[r, c] for c in range(df.shape[1])]
        if "Female" not in row and "Male" not in row:
            section = lab.strip()
            continue
        hdr = r + 1
        afters = [c for c in range(df.shape[1]) if df.iat[hdr, c] == "After"]
        befores = [c for c in range(df.shape[1]) if df.iat[hdr, c] == "Before"]
        sexes = [(c, df.iat[r, c]) for c in range(df.shape[1]) if df.iat[r, c] in ("Female", "Male")]
        for (sc, sex), ca, cb in zip(sexes, afters, befores):
            recs = []
            rr = hdr + 1
            while rr < df.shape[0] and _num(df.iat[rr, ca]) is not None:
                recs.append({"animal": df.iat[rr, sc], "after": _num(df.iat[rr, ca]),
                             "before": _num(df.iat[rr, cb])})
                rr += 1
            name = lab.strip() if not section else f"{section}/{lab.strip()}"
            out[(name, sex)] = pd.DataFrame(recs)
    return out


def day_after(df: pd.DataFrame) -> pd.DataFrame:
    """24 h test layout (Figure 1 supplement 5, Figure 2 supplement 2): one row per animal and day.

    Names look like Male_eNPHR3_on_1 / Female_eNPHR_Off_8; 'on' is the light-on test day and
    'off' the test 24 h later without light. Columns: sex, day, animal, and the four measures.
    """
    hdr = next(r for r in range(df.shape[0]) if "Animals" in list(df.iloc[r]))
    cols = {}
    for c in range(df.shape[1]):
        h = df.iat[hdr, c]
        if isinstance(h, str):
            for key in ("Allogrooming_time", "Allogrooming_Frequency", "Chasing_time", "Chasing_Frequency"):
                if h.startswith(key):
                    cols[key.lower()] = c
    name_col = list(df.iloc[hdr]).index("Animals")
    rows = []
    for r in range(hdr + 1, df.shape[0]):
        n = df.iat[r, name_col]
        if not isinstance(n, str):
            continue
        m = re.match(r"(Female|Male)_[A-Za-z0-9]+_(on|off)_(\d+)$", n.strip(), re.I)
        if not m:
            continue
        rows.append({"sex": m.group(1), "day": m.group(2).lower(), "animal": int(m.group(3)),
                     **{k: _num(df.iat[r, c]) for k, c in cols.items()}})
    return pd.DataFrame(rows)


def numeric_runs(df: pd.DataFrame, min_len: int = 4) -> list[dict]:
    """Every vertical run of numeric cells in a sheet, at full precision (for the duplicate checks)."""
    runs = []
    for c in range(df.shape[1]):
        r = 0
        while r < df.shape[0]:
            if _num(df.iat[r, c]) is None:
                r += 1
                continue
            r0 = r
            while r < df.shape[0] and _num(df.iat[r, c]) is not None:
                r += 1
            if r - r0 >= min_len:
                runs.append({"col": c, "row0": r0, "values": np.array([_num(df.iat[k, c]) for k in range(r0, r)])})
    return runs


# ---------------------------------------------------------------- statistics


def ttest_ind(a, b, alternative="two-sided"):
    """Student's independent samples t-test (equal variances, as JASP's default)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    t, p = stats.ttest_ind(a, b, alternative=alternative)
    return {"t": float(t), "df": len(a) + len(b) - 2, "p": float(p),
            "mean_a": float(a.mean()), "mean_b": float(b.mean()), "n_a": len(a), "n_b": len(b)}


def ttest_rel(a, b, alternative="two-sided"):
    """Paired t-test of a against b (t > 0 when a exceeds b)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    t, p = stats.ttest_rel(a, b, alternative=alternative)
    return {"t": float(t), "df": len(a) - 1, "p": float(p), "mean_a": float(a.mean()),
            "mean_b": float(b.mean()), "n": len(a)}


def mixed_anova(y: np.ndarray, g: np.ndarray) -> dict:
    """Two-way mixed ANOVA, one between factor g and one within factor with two levels.

    y: array (n, 2), the two within levels per animal; g: group label per animal.
    Type III: the within main effect tests the unweighted mean of the group mean differences.
    """
    y = np.asarray(y, float)
    g = np.asarray(g)
    labels = list(dict.fromkeys(g))
    k, n = len(labels), len(y)
    d = y[:, 1] - y[:, 0]
    s = y.mean(axis=1)
    dm = [d[g == L].mean() for L in labels]
    ns = np.array([(g == L).sum() for L in labels])
    sse_d = sum(((d[g == L] - d[g == L].mean()) ** 2).sum() for L in labels)
    df_e = n - k
    mse_d = sse_d / df_e
    # interaction: one-way ANOVA of the differences between groups (type III: unweighted means)
    f_int, p_int = _oneway_unweighted([d[g == L] for L in labels])
    # within main effect: unweighted mean of the group mean differences against 0
    um = np.mean(dm)
    var_um = mse_d * np.sum(1 / ns) / k ** 2
    f_w = um ** 2 / var_um
    p_w = stats.f.sf(f_w, 1, df_e)
    # between main effect: one-way ANOVA of the animal means (unweighted)
    f_b, p_b = _oneway_unweighted([s[g == L] for L in labels])
    return {"groups": labels, "n": dict(zip(labels, ns.tolist())), "df_effect_group": k - 1,
            "df_error": df_e, "F_group": f_b, "p_group": p_b, "F_within": float(f_w),
            "p_within": float(p_w), "F_interaction": f_int, "p_interaction": p_int}


def _oneway_unweighted(samples):
    """One-way ANOVA F with type III (unweighted means) hypothesis, which for one factor equals the
    usual F when tested as a set of contrasts among cell means."""
    k = len(samples)
    ns = np.array([len(x) for x in samples])
    means = np.array([np.mean(x) for x in samples])
    sse = sum(((np.asarray(x) - np.mean(x)) ** 2).sum() for x in samples)
    df_e = ns.sum() - k
    mse = sse / df_e
    # contrasts: means equal. Hypothesis SS = m' C' (C D C')^-1 C m with D = diag(1/n)
    C = np.hstack([np.ones((k - 1, 1)), -np.eye(k - 1)])
    D = np.diag(1 / ns)
    cm = C @ means
    ssh = float(cm @ np.linalg.solve(C @ D @ C.T, cm))
    f = ssh / (k - 1) / mse
    return float(f), float(stats.f.sf(f, k - 1, df_e))


def mixed_posthoc(y: np.ndarray, g: np.ndarray, levels=("A", "B")) -> pd.DataFrame:
    """Tukey comparisons of the two within levels inside each group, after a mixed ANOVA.

    'pooled' (assumed JASP default): the 2x2 within covariance pooled over groups, df = n - groups,
    studentized range over all 2 x groups cells. 'unpooled': the group's own paired SE, df = n_g - 1,
    same family.
    """
    y = np.asarray(y, float)
    g = np.asarray(g)
    labels = list(dict.fromkeys(g))
    k = len(labels)
    ncell = 2 * k
    resid = np.vstack([y[g == L] - y[g == L].mean(axis=0) for L in labels])
    df_e = len(y) - k
    S = resid.T @ resid / df_e
    var_d = S[0, 0] + S[1, 1] - 2 * S[0, 1]
    out = []
    for L in labels:
        yy = y[g == L]
        n = len(yy)
        diff = yy[:, 1].mean() - yy[:, 0].mean()
        se = np.sqrt(var_d / n)
        t = diff / se
        p = float(stats.studentized_range.sf(abs(t) * np.sqrt(2), ncell, df_e))
        dd = yy[:, 1] - yy[:, 0]
        se_u = dd.std(ddof=1) / np.sqrt(n)
        t_u = diff / se_u
        p_u = float(stats.studentized_range.sf(abs(t_u) * np.sqrt(2), ncell, n - 1))
        p_raw = float(stats.ttest_rel(yy[:, 1], yy[:, 0]).pvalue)
        out.append({"group": L, "n": n, f"mean_{levels[0]}": yy[:, 0].mean(),
                    f"mean_{levels[1]}": yy[:, 1].mean(), "diff": diff, "t_pooled": t,
                    "p_tukey_pooled": p, "t_unpooled": t_u, "p_tukey_unpooled": p_u,
                    "p_paired_uncorrected": p_raw})
    return pd.DataFrame(out)


def cell_contrast_mixed(y: np.ndarray, g: np.ndarray, a: tuple, b: tuple) -> dict:
    """Tukey-adjusted comparison of any two cells (group, level index) of a 2-level mixed design,
    with the multivariate (pooled covariance) standard error."""
    y = np.asarray(y, float)
    g = np.asarray(g)
    labels = list(dict.fromkeys(g))
    k = len(labels)
    resid = np.vstack([y[g == L] - y[g == L].mean(axis=0) for L in labels])
    df_e = len(y) - k
    S = resid.T @ resid / df_e
    ma = y[g == a[0]][:, a[1]].mean()
    mb = y[g == b[0]][:, b[1]].mean()
    if a[0] == b[0]:
        n = (g == a[0]).sum()
        c = np.zeros(2)
        c[a[1]] += 1
        c[b[1]] -= 1
        var = c @ S @ c / n
    else:
        var = S[a[1], a[1]] / (g == a[0]).sum() + S[b[1], b[1]] / (g == b[0]).sum()
    t = (ma - mb) / np.sqrt(var)
    p = float(stats.studentized_range.sf(abs(t) * np.sqrt(2), 2 * k, df_e))
    return {"mean_a": ma, "mean_b": mb, "t": float(t), "p_tukey": p, "df": df_e}


def between_anova(y, f1, f2) -> dict:
    """Two-way between-subjects ANOVA (2 x 2), type III, with Tukey HSD over the four cells."""
    y = np.asarray(y, float)
    f1, f2 = np.asarray(f1), np.asarray(f2)
    l1, l2 = list(dict.fromkeys(f1)), list(dict.fromkeys(f2))
    cells = [(a, b) for a in l1 for b in l2]
    means = np.array([y[(f1 == a) & (f2 == b)].mean() for a, b in cells])
    ns = np.array([((f1 == a) & (f2 == b)).sum() for a, b in cells])
    sse = sum(((y[(f1 == a) & (f2 == b)] - y[(f1 == a) & (f2 == b)].mean()) ** 2).sum() for a, b in cells)
    df_e = len(y) - 4
    mse = sse / df_e
    D = np.diag(1 / ns)
    res = {"df_error": df_e, "cells": {f"{a} + {b}": (float(m), int(n)) for (a, b), m, n in zip(cells, means, ns)}}
    for name, c in (("F1", [1, 1, -1, -1]), ("F2", [1, -1, 1, -1]), ("interaction", [1, -1, -1, 1])):
        c = np.array(c, float)
        est = c @ means
        f = est ** 2 / (mse * c @ D @ c)
        res[f"F_{name}"] = float(f)
        res[f"p_{name}"] = float(stats.f.sf(f, 1, df_e))
    res["mse"] = mse
    res["_means"] = dict(zip([f"{a} + {b}" for a, b in cells], means))
    res["_ns"] = dict(zip([f"{a} + {b}" for a, b in cells], ns))
    return res


def between_tukey(res: dict, a: str, b: str) -> float:
    """Tukey HSD p for two cells of ``between_anova``."""
    ma, mb = res["_means"][a], res["_means"][b]
    na, nb = res["_ns"][a], res["_ns"][b]
    q = abs(ma - mb) / np.sqrt(res["mse"] / 2 * (1 / na + 1 / nb))
    return float(stats.studentized_range.sf(q, 4, res["df_error"]))


def offon_sets(df: pd.DataFrame) -> list[list[dict]]:
    """The OFF/ON blocks of a sheet grouped by header row, each set in column order:
    [male control, male opsin, female control, female opsin] (the layout of every such sheet)."""
    blocks = off_on(df)
    rows = sorted({b["row"] for b in blocks})
    return [sorted([b for b in blocks if b["row"] == r], key=lambda b: b["col"]) for r in rows]


def offon_design(control: dict, opsin: dict):
    """Stack a control and an opsin block into (y, g) for ``mixed_anova``; animals missing a value
    (left blank in the sheet, the exclusions for immobility) are dropped."""
    y = np.vstack([np.c_[control["off"], control["on"]], np.c_[opsin["off"], opsin["on"]]])
    g = np.array(["control"] * len(control["off"]) + ["opsin"] * len(opsin["off"]))
    ok = ~np.isnan(y).any(axis=1)
    return y[ok], g[ok]


def fmt_p(p: float) -> str:
    return f"{p:.3g}" if p >= 0.001 else f"{p:.1e}"


def listed_digests(version: str = VERSION) -> dict[str, str]:
    """SHA-256 of each file as Dryad's public file list for the version gives it (docs/archives/dryad.md)."""
    import json
    import urllib.request

    url = f"https://datadryad.org/api/v2/versions/{version}/files"
    with urllib.request.urlopen(url, timeout=60) as r:
        files = json.load(r)["_embedded"]["stash:files"]
    return {f["path"]: f["digest"] for f in files if f["digestType"] == "sha-256"}
