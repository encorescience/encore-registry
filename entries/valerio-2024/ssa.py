"""Load the figure values of DRYAD:rn8pk0pj5 (version 269976) and run the group tests of Valerio et al. (2024).

The dataset is six semicolon-separated CSV files, one per main figure. Each has two header rows (figure panel, group)
and one column per group, one row per unit (Figure 2A: one row per standard tone).

Where each choice comes from:
- Columns are taken by position, as the dataset's README lists them, because the age labels of Data_Figure3.csv are
  wrong for MGV and A1 (the cell finding-fig3-labels of the notebook shows it).
- anova_pairs: claims file, M3 (Methods, "Statistical analysis": one-way ANOVA with Holm-Sidak's multiple comparisons).
  Pairs use the pooled within-group variance of the ANOVA, the form GraphPad Prism, which the paper names, uses after
  an ordinary ANOVA; "ordinary" is the Figure 1 legend's word. The plain Sidak correction is a variant, because the
  adjusted p-values the paper prints follow it.
- ttest: claims file, M4 (unpaired Student's t test, equal variances, two-sided).
- Tone times: 50 ms tones and 300 ms from offset to onset (Methods, "Auditory stimulations"), so one tone every 0.35 s.
"""

from __future__ import annotations

import hashlib
import io
import itertools
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests

DATASET = "dryad:rn8pk0pj5/269976"
# Dryad files need a token, so the registry stages the pinned version here before a run (docs/archives/dryad.md).
FOLDER = Path("/tmp") / "dryad" / "rn8pk0pj5" / "269976"
# SHA-256 of each file, from https://datadryad.org/api/v2/versions/269976/files
SHA256 = {
    1: "bff1bccfd13568b06d576682e9c3e666af3a1b1305b8ea29f9a0c5c2a745beee",
    2: "62576dfd43cdec297cade33cb89c2742da3e4326f17c456c6adf3d0f4f6e4d51",
    3: "3ec894e6ecf29584dd7641db00ec47617456c9738930739268a8ba3559a8a292",
    4: "65be1da4f0b9489f97579808cdda3891f26f622bfe887bba33b96c2c24df55f3",
    5: "7c15a0a21a83415b25af684942e0ef3733bbbbd0d770f038d67bac071cb1d344",
    6: "60d5c15c23caeb2694e3d31a2cdb879e0fc2998eea2c549e3a21bce4ee8e6132",
}
AREAS = ["ICC", "MGV", "A1"]
AGES = ["P20", "P30", "P40", "P50"]
GROUPS = [(area, age) for area in AREAS for age in AGES]
TONE_PERIOD = 0.35  # s, 50 ms tone + 300 ms to the next onset


def read(figure: int) -> tuple[pd.DataFrame, pd.DataFrame]:
    """The values of one file, by column position, and its two header rows (panel, group) as written."""
    data = (FOLDER / f"Data_Figure{figure}.csv").read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA256[figure]:
        raise ValueError(f"Data_Figure{figure}.csv is not the file of {DATASET}")
    raw = pd.read_csv(io.BytesIO(data), sep=";", header=None, dtype=str)
    values = raw.iloc[2:].reset_index(drop=True).apply(pd.to_numeric)
    header = raw.iloc[:2].T.rename(columns={0: "panel", 1: "group"})
    header["panel"] = header["panel"].ffill()
    return values, header


def clean(x) -> np.ndarray:
    x = np.asarray(x, float)
    return x[np.isfinite(x)]


def anova(groups) -> dict:
    """Ordinary one-way ANOVA. `df` is the total df (units minus 1), the one the paper prints."""
    groups = [clean(g) for g in groups]
    f, p = stats.f_oneway(*groups)
    return {"F": float(f), "df": sum(map(len, groups)) - 1, "p": float(p)}


def anova_pairs(groups: dict, claim_pairs=None) -> pd.DataFrame:
    """Every pair of groups after the ANOVA, with the pooled variance of all groups: the difference of means, the raw p,
    p by Holm-Sidak over all pairs (reading a), over `claim_pairs` only (reading b), and by plain Sidak over all pairs."""
    names = list(groups)
    g = {k: clean(v) for k, v in groups.items()}
    n = sum(map(len, g.values()))
    df = n - len(g)
    mse = sum(((v - v.mean()) ** 2).sum() for v in g.values()) / df
    rows = []
    for a, b in itertools.combinations(names, 2):
        diff = g[a].mean() - g[b].mean()
        t = diff / np.sqrt(mse * (1 / len(g[a]) + 1 / len(g[b])))
        rows.append({"a": a, "b": b, "mean a": g[a].mean(), "mean b": g[b].mean(), "a - b": diff,
                     "raw p": 2 * stats.t.sf(abs(t), df)})
    out = pd.DataFrame(rows)
    out["p (a) all pairs"] = multipletests(out["raw p"], method="holm-sidak")[1]
    if claim_pairs is not None:
        wanted = {frozenset(p) for p in claim_pairs}
        named = np.array([frozenset(p) in wanted for p in zip(out.a, out.b)])
        out["p (b) claim's pairs"] = np.nan
        out.loc[named, "p (b) claim's pairs"] = multipletests(out.loc[named, "raw p"], method="holm-sidak")[1]
    out["p Sidak, all pairs"] = multipletests(out["raw p"], method="sidak")[1]
    return out


def ttest(x, y) -> dict:
    """Unpaired two-sided Student's t test with equal variances."""
    x, y = clean(x), clean(y)
    r = stats.ttest_ind(x, y)
    return {"n x": len(x), "n y": len(y), "mean x": x.mean(), "mean y": y.mean(), "y - x": y.mean() - x.mean(),
            "t": float(r.statistic), "p": float(r.pvalue)}


def pearson(x, y) -> dict:
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    r = stats.pearsonr(x[ok], y[ok])
    return {"n": int(ok.sum()), "r": float(r.statistic), "p": float(r.pvalue)}


def ratio_table(values: pd.DataFrame, first_column: int) -> dict:
    """Figure 2C (first_column 12) or 2D (132): per group, units by the ten sequence positions, already divided within
    each unit by the first position. Units with no response there hold Inf or NaN and are left out (the criterion)."""
    out = {}
    for g, group in enumerate(GROUPS):
        x = values[[first_column + 10 * g + i for i in range(10)]].replace([np.inf, -np.inf], np.nan).to_numpy(float)
        out[group] = x[np.isfinite(x).all(axis=1)]
    return out


def light_off(diff, on) -> list[dict]:
    """Light-off CSI from light off minus light on (Figure 6C) plus light on (Figure 6D).

    The two columns keep the same order of units but not the same rows. An alignment pairs row i of `on` with row
    i + s of `diff`, where s takes one value up to a break and one from there on, and at most one row of `on` is
    skipped at the break. Every alignment is returned in which all light-off values are above 0 and at most 1, the
    range a CSI has when SI is above 0 for both tones. `off` and `on` hold the paired values. Blank rows are removed first."""
    c, o = clean(diff), clean(on)
    m, extra, found = len(o), len(c) - len(o), []
    rows, sums, prefix, suffix = np.arange(m), {}, {}, {}
    for s in range(extra + 2):
        inside = rows + s < len(c)
        sums[s] = np.where(inside, c[np.minimum(rows + s, len(c) - 1)] + o, np.nan)
        bad = np.flatnonzero(~((sums[s] > 0) & (sums[s] <= 1 + 1e-6)))
        prefix[s] = bad[0] if len(bad) else m  # rows before this one are all in range
        suffix[s] = bad[-1] + 1 if len(bad) else 0  # rows from this one on are all in range
    for s1, s2, skipped in itertools.product(range(extra + 2), range(extra + 2), (0, 1)):
        if s1 == s2 or skipped + s2 - s1 <= -1:  # the second part must start after the first part's last row
            continue
        for b in range(max(1, suffix[s2] - skipped), min(prefix[s1], m - skipped - 1) + 1):
            off = np.r_[sums[s1][:b], sums[s2][b + skipped:]]
            kept = np.r_[o[:b], o[b + skipped:]]
            found.append({"offset before": s1, "offset after": s2, "break at": b, "skipped": skipped, "off": off, "on": kept})
    return found


def exponential_fits(y, times, rng, iterations=1000, share=.8, bounded=True) -> dict:
    """Least-squares fits of (1 - a) exp(-t / tau) + a to tones of `y` drawn with replacement, 80% of them in each of
    1000 iterations (Methods, Data analysis; claims file, figs4-exponential-fits, reading b of what is resampled).

    For a given tau the best a has a closed form, so tau is searched on a fine logarithmic grid (steps below 0.6%, a
    standard choice). `bounded` keeps a from 0 to 1 and tau at most 20 s (reading i); otherwise a is free and tau goes
    up to 10,000 s, far beyond the 25 to 31 s fitted (reading ii). r2 is that of each fit on the tones drawn."""
    n = len(y)
    drawn = rng.integers(0, n, (iterations, int(round(share * n))))
    w = np.zeros((iterations, n))
    np.add.at(w, (np.arange(iterations)[:, None], drawn), 1)
    tau = np.geomspace(.01, 20, 1500) if bounded else np.geomspace(.01, 1e4, 2500)
    decay = np.exp(-np.asarray(times)[:, None] / tau)
    u, v = np.asarray(y)[:, None] - decay, 1 - decay  # the residual is u - a v
    uu, uv, vv = w @ u**2, w @ (u * v), w @ v**2
    a = np.clip(uv / vv, 0, 1) if bounded else uv / vv
    error = uu - 2 * a * uv + a**2 * vv
    best, rows = error.argmin(1), np.arange(iterations)
    total = w @ np.asarray(y)**2 - (w @ y)**2 / w.sum(1)
    return {"a": a[rows, best], "tau": tau[best], "r2": 1 - error[rows, best] / total}
