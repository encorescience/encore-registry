"""Loading and shared measures for the Four-Room dataset (EBRAINS 10.25493/7NJQ-ANH, v1).

The dataset holds two MATLAB 7.3 tables: ``Four_Room_bdata_big.mat`` (one row per
sequence and session, behaviour) and ``Four_Room_sdata_big.mat`` (one row per unit
and session, spikes, rate maps, fields, correlation matrices). Both are read whole
into memory through the EBRAINS data proxy and parsed with ``mat-io`` (``matio``),
which decodes MATLAB table objects. Nothing is written to disk.

Where parameters come from:

- Session codes: ``partn`` 1 to 5 are O1, O2, C1, C2, O3; ``phase`` 6 is Closed-Door
  and 7 One-Way (Data/readme_data.txt in the dataset).
- Map geometry: the aligned maps are 85 x 85 bins of 2 cm (Firing rate maps and
  spatial information, STAR Methods). The bin coordinates of doors, box centres and
  dummy doors are derived in the notebook from the dataset's ``positions_map`` and
  ``epoly`` columns (outer frame 156 cm, boxes 60 cm); dummy doors at the middle of
  each box's two outer walls is an assumption (the paper gives no coordinates).
- 25 cm radius regions around doors (Firing rate maps and spatial information;
  Place field overrepresentation), i.e. 12.5 bins.
- Pearson correlations kept only when one map peaks above 1 Hz (Rate map
  correlations).
- Fuhs metric on mean-subtracted maps (Firing rate remapping).
- Statistics: repeated-measures ANOVA with the sequence as subject (statsmodels
  AnovaRM) stands for MATLAB anovan with a random term; Tukey HSD over the
  group x session cells stands for the Tukey-Kramer post hoc on estimated marginal
  means (Quantification and statistical analysis). Both are approximations, stated
  as deviations in the record.
"""
import io
import time

import numpy as np
import pandas as pd
import requests
import fsspec
from scipy import stats

KG_ID = "6ba32f59-e7a0-4cc3-a465-86e1fdf2ffc9"
PROXY = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
SESS = ["O1", "O2", "C1", "C2", "O3"]
SEQ = {6: "Closed-Door", 7: "One-Way"}
BIN_CM = 2.0
R25 = 25.0 / BIN_CM


def resolve(path, tries=8):
    """Ask the data proxy for the object URL of a file (it answers with a redirect).

    The proxy sometimes answers 500 ("Error accessing KG"); it is asked again."""
    for k in range(tries):
        r = requests.get(f"{PROXY}/{path}", allow_redirects=False, timeout=60)
        if r.status_code in (301, 302, 303, 307, 308):
            return r.headers["Location"]
        time.sleep(15 * (k + 1))
    raise RuntimeError(f"data proxy did not resolve {path}: {r.status_code} {r.text[:200]}")


def read_bytes(path):
    """Read a whole file from the archive into memory."""
    with fsspec.open(resolve(path), "rb") as fh:
        return io.BytesIO(fh.read())


def load_table(path, name, drop=()):
    """Load one MATLAB table from a v7.3 file in the dataset as a DataFrame."""
    from matio.v7 import loadmat7

    buf = read_bytes(path)
    t = loadmat7(buf, "<", None, False, False)[name]
    del buf
    t = t.drop(columns=[c for c in t.columns if any(c.startswith(d) for d in drop)])
    for c in ("rat", "uci", "part", "part2", "cell_type_name"):
        if c in t.columns:
            t[c] = [str(np.asarray(v).ravel()[0]) for v in t[c]]
    t["seq"] = t["phase"].map(SEQ)
    t["sess"] = t["partn"].astype(int).map(lambda p: SESS[p - 1])
    return t


def flags(row):
    """Event flags of one bdata row as (values, times)."""
    v = np.array([str(np.asarray(x[0]).ravel()[0]) if np.asarray(x[0]).size else "" for x in row.event_flag_values])
    return v, np.asarray(row.event_flag_times, float).ravel()


def cell(x):
    """Unwrap a MATLAB cell entry (array or empty object) into a python scalar or None."""
    a = np.asarray(x) if not hasattr(x, "classname") else np.array([])
    if a.dtype == object or a.size == 0:
        return None
    v = a.ravel()[0]
    return v.item() if hasattr(v, "item") else v


def corr_maps(m1, m2, min_peak=1.0):
    """Pearson r over bins finite in both maps; NaN unless one map peaks above min_peak Hz."""
    if m1 is None or m2 is None:
        return np.nan
    a, b = np.asarray(m1, float).ravel(), np.asarray(m2, float).ravel()
    ok = np.isfinite(a) & np.isfinite(b)
    if ok.sum() < 3 or max(np.nanmax(a) if np.isfinite(a).any() else 0, np.nanmax(b) if np.isfinite(b).any() else 0) <= min_peak:
        return np.nan
    a, b = a[ok], b[ok]
    if a.std() == 0 or b.std() == 0:
        return np.nan
    return float(np.corrcoef(a, b)[0, 1])


def fuhs(m1, m2):
    """Fuhs et al. difference metric on mean-subtracted maps (0 identical, 1 different)."""
    a, b = np.asarray(m1, float).ravel(), np.asarray(m2, float).ravel()
    ok = np.isfinite(a) & np.isfinite(b)
    a, b = a[ok] - a[ok].mean(), b[ok] - b[ok].mean()
    d = np.abs(a).sum() + np.abs(b).sum()
    return float(np.abs(a - b).sum() / d) if d > 0 else np.nan


def rm_anova(df, dv, subject, within):
    """Repeated-measures ANOVA (statsmodels AnovaRM) on complete subjects; returns the table."""
    from statsmodels.stats.anova import AnovaRM

    d = df.dropna(subset=[dv])
    n_cells = np.prod([d[w].nunique() for w in within])
    keep = d.groupby(subject)[dv].count()
    d = d[d[subject].isin(keep[keep == n_cells].index)]
    return AnovaRM(d, dv, subject, within=within, aggregate_func="mean").fit().anova_table


def tukey_pairs(df, dv, factor, by):
    """Tukey HSD over all factor x by cells; returns the adjusted p of the factor contrast within each level of by."""
    from statsmodels.stats.multicomp import pairwise_tukeyhsd

    d = df.dropna(subset=[dv])
    lab = d[factor].astype(str) + "|" + d[by].astype(str)
    res = pairwise_tukeyhsd(d[dv].values, lab.values)
    tab = pd.DataFrame(res._results_table.data[1:], columns=res._results_table.data[0])
    out = {}
    for lev in d[by].unique():
        sel = tab[tab.group1.str.endswith("|" + str(lev)) & tab.group2.str.endswith("|" + str(lev))]
        if len(sel):
            out[lev] = (float(sel["meandiff"].iloc[0]), float(sel["p-adj"].iloc[0]), sel.group1.iloc[0], sel.group2.iloc[0])
    return out


def tukey_model(df, dv, subject, factor, by):
    """Tukey-Kramer contrasts of factor within each level of by, on the cell means of an
    OLS model dv ~ subject + factor * by (subject as a blocking term, as anovan's random
    term removes between-subject variance). The p-value is from the studentized range over
    all factor x by cells with the model's residual degrees of freedom.
    Returns {level: (difference second - first level, p)}."""
    import statsmodels.formula.api as smf

    d = df.dropna(subset=[dv]).copy()
    f = f"{dv} ~ C({factor}) * C({by})" + (f" + C({subject})" if subject else "")
    m = smf.ols(f, d).fit()
    mse, dfr = m.mse_resid, m.df_resid
    k = d[factor].nunique() * d[by].nunique()
    levs = sorted(d[factor].unique())
    out = {}
    for lev in d[by].unique():
        g = [d[(d[by] == lev) & (d[factor] == fl)][dv] for fl in levs]
        diff = g[1].mean() - g[0].mean()
        se = np.sqrt(mse / 2 * (1 / len(g[0]) + 1 / len(g[1])))
        q = abs(diff) / se
        out[lev] = (float(diff), float(stats.studentized_range.sf(q, k, dfr)))
    return out


def holm(p):
    """Holm-Bonferroni adjusted p-values."""
    from statsmodels.stats.multitest import multipletests

    p = np.asarray(p, float)
    out = np.full(p.shape, np.nan)
    ok = np.isfinite(p)
    if ok.any():
        out[ok] = multipletests(p[ok], method="holm")[1]
    return out


def chi2_equal(counts):
    """Chi-square test of equal proportions over the given counts."""
    c = np.asarray(counts, float)
    return stats.chisquare(c)


def dist_to(xy, pts):
    """Distance in bins from each point of xy (N x 2) to each point of pts (M x 2)."""
    xy, pts = np.atleast_2d(xy), np.atleast_2d(pts)
    return np.sqrt(((xy[:, None, :] - pts[None, :, :]) ** 2).sum(-1))


def detect_fields(rmap, connectivity=8, thresh=0.2, min_bins=9, min_peak=1.0):
    """Place fields per the STAR Methods (Place fields): regions of the map above 20% of its
    maximum, larger than 9 contiguous bins, with a peak above 1 Hz. Connectivity is the
    reading under test (8 is the MATLAB regionprops default, 4 the alternative).
    Returns a list of (area, mean rate, weighted centroid x, y)."""
    from scipy import ndimage

    m = np.asarray(rmap, float)
    if not np.isfinite(m).any() or np.nanmax(m) <= 0:
        return []
    mask = np.nan_to_num(m) > thresh * np.nanmax(m)
    st = np.ones((3, 3)) if connectivity == 8 else ndimage.generate_binary_structure(2, 1)
    lab, n = ndimage.label(mask, structure=st)
    out = []
    yy, xx = np.indices(m.shape)
    for k in range(1, n + 1):
        sel = lab == k
        v = np.nan_to_num(m[sel])
        if sel.sum() > min_bins and v.max() > min_peak:
            w = v / v.sum()
            out.append((int(sel.sum()), float(v.mean()), float((xx[sel] * w).sum()) + 1, float((yy[sel] * w).sum()) + 1))
    return out
