"""Loading, calibration and clinical accuracy measures for PhysioNet face-oral-temp-data 1.0.0.

Wang, Zhou, Ghassemi, McBride, Casamento & Pfefer (2022), Sensors 22(1):215,
doi:10.3390/s22010215 ("the paper"). The claims file is claims/wang-2021.yaml.

The project holds six CSV files, one row per subject: facial temperatures from four rounds of
thermal images (26 variables per round, defined in the project's _Table1.pdf), the averages of
two oral readings in the thermometer's fast (`aveOralF`) and monitor (`aveOralM`) modes,
demographics and ambient conditions. FLIR is IRT-1 and ICI is IRT-2. Files are read whole into
memory from the pinned version and checked against the SHA-256 of the archive's SHA256SUMS.txt;
nothing is written to disk.

Where the parameters come from:

- Reference temperature Tref is `aveOralM`. The project page (Methods) says "only data from the
  monitor mode were used in our publications"; `aveOralF` is shown as a variant. The paper's
  Tref is the mean of two readings (Section 2.4 removes subjects whose two readings differ by
  more than 0.5 C); the files hold only the mean, so the claims file's "first reading" cannot
  be run.
- The four sites (paper, Section 2.3) map to columns by the project's _Table1.pdf: TFC is
  T_FHCC, TFCmax T_FHC_Max, TCEmax canthiMax, Tmax T_Max, followed by the round number.
- Round 1 for everything except repeatability, which uses rounds 1 to 3 (paper, Section 3.2,
  paragraph 2). Some subjects have no round 1 values (17 IRT-1, 54 IRT-2) though the paper
  counts them among its 1020 and 1010. `ROUND_READINGS`: "r1" drops them (the paper's statement
  that all analysis used round 1), "first" uses each subject's first round with values (the
  paper's counts). This is an assumption the paper does not settle; both are run.
- Training and testing sets: 60% and 40% of the subjects of each IRT drawn at random (paper,
  Section 2.5), with no seed or list given; the claims file's reading is 100 random splits,
  the same split for all sites and methods within a draw, compared by the median over splits.
- Calibration methods (paper, Section 2.5; readings from the claims file's opening comment):
  constant offset Toral = Tskin + mean(Tref - Tskin); ordinary least squares; Deming with error
  variance ratio 1, and as a variant a ratio of 0.1^2 (the reference SD of about 0.1 C of
  Section 4.3) over the within-subject variance of Tskin across rounds 1 to 3 of the training
  set (an assumption: the paper gives no Tskin error, and this is its repeat-image spread);
  weighted least squares with weight 1 / density (Gaussian kernel density of the training
  Tskin, Scott's bandwidth) and 1 / density^2; binning with equal width bins of (a) Tref
  (`binning_ref_*`) or (b) Tskin (`binning_*`), each 0.1, 0.2 and 0.5 C wide (bin means of Tskin
  and Tref, then least squares on the means; the two readings of the claims file as amended on
  2026-12-01, Section 2.5 paragraph 3 not naming the binned variable); segmented linear regression, continuous at the breakpoints, with (a) three
  segments and two breakpoints chosen by least squares, (b) three segments with breakpoints at
  the training Tskin terciles, (c) two segments and one breakpoint by least squares. The
  least squares breakpoints are searched on a grid of training Tskin quantiles from 5% to 95%
  in steps of 2.5%, with at least 5% of the training subjects in each segment (a standard
  choice). Quadratic least squares for sec31-quadratic-nonmonotonic.
- Metrics (paper, Sections 2.6.1, 2.6.2 and 3.2): over the test set, bias = mean(Toral - Tref),
  its SD (ddof 1), Arms = sqrt(mean((Toral - Tref)^2)), each over all, Tref < 37,
  37 <= Tref <= 38.5 and Tref > 38.5. P is Tref > 37.5, N is Tref < 37.5 (no Tref equals 37.5
  in the files, so the claims file's two readings for it coincide). Se, Sp and
  dSeSp = sqrt((1 - Se)^2 + (1 - Sp)^2) at Tcut = 37.5 with predicted positive Toral > Tcut;
  ROC from 1000 cutoffs equally spaced from 30 to 40 C, AUC by the trapezoid rule; Top.cut the
  cutoff with the smallest dSeSp (the lowest on ties, a standard choice), Tp.op.cut = 37.5 +
  bias over 37 to 38.5 C (paper, Section 3.4, paragraph 2). Repeatability: per subject the SD
  (ddof 1) of Toral from rounds 1 to 3, pooled as the square root of the mean within-subject
  variance over subjects with all three rounds (ISO 80601-2-56, as the paper cites).
"""

from __future__ import annotations

import hashlib
import io
import multiprocessing
from functools import lru_cache

import fsspec
import numpy as np
import pandas as pd
from scipy import stats

SLUG = "face-oral-temp-data"
VERSION = "1.0.0"
DOI = "10.13026/3bhc-9065"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"

# From https://physionet.org/files/face-oral-temp-data/1.0.0/SHA256SUMS.txt
SHA256 = {
    "FLIR_group1.csv": "299bb9fa5d0c8280489fa7f35333d7073bb55f0131b3e343c04839e56567f799",
    "FLIR_group2.csv": "f11acb75db574906502b7c2b888fc8fff1e03ef4f23887ed00c2e8176a881df6",
    "FLIR_groups1and2.csv": "e14b023b146cca78077f1ca8cbc2151db518708604e5b48e82f23813130e83c5",
    "ICI_group1.csv": "360f27685af9d655dfd461b8d320c3307cd27b225885b92dd106a2480997512c",
    "ICI_group2.csv": "f5be364098f08e850f5677a0eeae9e0348ce6c8a844d99d41ff5527ff95a0293",
    "ICI_groups1and2.csv": "2fc7ff21f6f970c2706308c7b77193d09b059c24397763e29cfd27df3c8a0eef",
    "_Table1.pdf": "6af32f83542a74f235eaafa8375b7858ee13c223347302759b6b13fbe0fcedbc",
    "_Table2.pdf": "049720de1f7cec98797cb2b3f729017748778ee2975993511eb3dc859d2a8f1b",
}

CAMERAS = {"IRT-1": "FLIR", "IRT-2": "ICI"}
SITES = {"TFC": "T_FHCC", "TFCmax": "T_FHC_Max", "TCEmax": "canthiMax", "Tmax": "T_Max"}
# Table 3 and 4 locations that _Table1.pdf names; the paper's T̄C, TCmax1 and TCmax2 have no column.
TABLE3_SITES = {"TFC": "T_FHCC", "TFT": "T_FHTC", "TFB": "T_FHBC", "TFL": "T_FHLC",
                "TFR": "T_FHRC", "TFCmax": "T_FHC_Max", "TFEmax": "T_FH_Max",
                "T̄CL": "aveAllL13_", "T̄CR": "aveAllR13_", "TCLmax": "Max1L13_",
                "TCRmax": "Max1R13_", "TCEmax": "canthiMax", "TMmax": "T_OR_Max", "Tmax": "T_Max"}
REF = "aveOralM"
ROUND_READINGS = ("first", "r1")
THRESH = 37.5
ZONE = (37.0, 38.5)
CUTS = np.linspace(30.0, 40.0, 1000)
N_SPLITS = 100
TRAIN_FRACTION = 0.6


# ---------------------------------------------------------------- loading

@lru_cache(maxsize=None)
def read_bytes(path: str) -> bytes:
    with fsspec.open(BASE + path, "rb", block_size=2**20) as fh:
        data = fh.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != SHA256[path]:
        raise ValueError(f"{path}: SHA-256 {digest} does not match SHA256SUMS.txt")
    return data


def load(camera: str, group: str = "groups1and2") -> pd.DataFrame:
    """One CSV (camera FLIR or ICI; group 'group1', 'group2' or 'groups1and2'), row 3 as header."""
    df = pd.read_csv(io.BytesIO(read_bytes(f"{camera}_{group}.csv")), header=2, encoding="utf-8-sig")
    return df.drop(columns=[c for c in df.columns if c.startswith("Unnamed")])


def site_values(df: pd.DataFrame, column: str, reading: str = "r1") -> pd.Series:
    """A site's temperature per subject: round 1 ("r1"), or the first round with a value ("first")."""
    if reading == "r1":
        return df[f"{column}1"]
    return df[[f"{column}{r}" for r in range(1, 5)]].bfill(axis=1).iloc[:, 0]


def analysis_frame(df: pd.DataFrame, reading: str = "r1", ref: str = REF) -> pd.DataFrame:
    """Tref, the four sites (the analysis value), and rounds 1 to 3 of each site for repeatability.

    Subjects without a value for all four sites under the reading are dropped.
    """
    out = pd.DataFrame({"SubjectID": df.SubjectID, "Tref": df[ref], "T_atm": df.T_atm})
    for name, col in SITES.items():
        out[name] = site_values(df, col, reading)
        for r in (1, 2, 3):
            out[f"{name}_r{r}"] = df[f"{col}{r}"]
    return out.dropna(subset=["Tref", *SITES]).reset_index(drop=True)


# ---------------------------------------------------------------- calibration

def _line(a, b):
    return lambda x: a + b * np.asarray(x, float)


def fit_offset(x, y):
    return _line(np.mean(y - x), 1.0)


def fit_ols(x, y, w=None):
    X = np.column_stack([np.ones_like(x), x])
    if w is None:
        coef = np.linalg.lstsq(X, y, rcond=None)[0]
    else:
        sw = np.sqrt(w)
        coef = np.linalg.lstsq(X * sw[:, None], y * sw, rcond=None)[0]
    return _line(*coef)


def deming_coef(x, y, lam=1.0):
    """Deming slope and intercept; lam is the ratio of error variances, var(y error) / var(x error)."""
    mx, my = x.mean(), y.mean()
    sxx, syy = np.var(x, ddof=1), np.var(y, ddof=1)
    sxy = np.cov(x, y, ddof=1)[0, 1]
    b = (syy - lam * sxx + np.sqrt((syy - lam * sxx) ** 2 + 4 * lam * sxy ** 2)) / (2 * sxy)
    return my - b * mx, b


def fit_deming(x, y, lam=1.0):
    return _line(*deming_coef(x, y, lam))


def density_weights(x, power=1.0):
    kde = stats.gaussian_kde(x)  # Scott's bandwidth
    return 1.0 / kde(x) ** power


def fit_weighted(x, y, power=1.0):
    return fit_ols(x, y, density_weights(x, power))


def bin_means(x, y, width, on="x"):
    key = x if on == "x" else y
    idx = np.floor(key / width).astype(int)
    g = pd.DataFrame({"i": idx, "x": x, "y": y}).groupby("i").mean()
    return g.x.to_numpy(), g.y.to_numpy()


def fit_binning(x, y, width=0.2, on="x"):
    bx, by = bin_means(x, y, width, on)
    return fit_ols(bx, by)


def _hinge(x, knots):
    return np.column_stack([np.ones_like(x), x] + [np.clip(x - k, 0, None) for k in knots])


def segmented_knots(x, y, kind="3ls"):
    """Breakpoints of a continuous piecewise linear fit; see the module docstring."""
    if kind == "3terc":
        return list(np.quantile(x, [1 / 3, 2 / 3]))
    grid = np.quantile(x, np.arange(0.05, 0.9501, 0.025))
    xs = np.sort(x)
    n_min = int(np.ceil(0.05 * len(x)))
    if kind == "2ls":
        cands = np.array([(i,) for i in range(len(grid))])
    else:
        cands = np.array([(i, j) for i in range(len(grid)) for j in range(i + 1, len(grid))])
    edges = np.searchsorted(xs, grid[cands])
    sizes = np.diff(np.column_stack([np.zeros(len(cands)), edges, np.full(len(cands), len(xs))]), axis=1)
    cands = cands[sizes.min(axis=1) >= n_min]
    # The sum of squared errors of every candidate from one Gram matrix of [1, x, hinge at each grid knot].
    Z = _hinge(x, grid)
    gram, zy = Z.T @ Z, Z.T @ y
    cols = np.column_stack([np.zeros(len(cands), int), np.ones(len(cands), int), cands + 2])
    A = gram[cols[:, :, None], cols[:, None, :]]
    b = zy[cols]
    coef = np.linalg.solve(A, b[..., None])[..., 0]
    sse = y @ y - np.einsum("ij,ij->i", coef, b)
    return list(grid[cands[np.argmin(sse)]])


def fit_segmented(x, y, kind="3ls"):
    knots = segmented_knots(x, y, kind)
    coef = np.linalg.lstsq(_hinge(x, knots), y, rcond=None)[0]
    return lambda z: _hinge(np.asarray(z, float), knots) @ coef


def fit_quadratic(x, y):
    c = np.polyfit(x, y, 2)
    return c  # highest power first


def _inverse(g, lo, hi):
    """Toral = g^-1(Tskin) for an increasing fitted Tskin = g(Tref), by interpolation on a grid."""
    t = np.linspace(lo, hi, 4001)
    s = g(t)
    if not np.all(np.diff(s) > 0):
        return None
    return lambda z: _extrap(np.asarray(z, float), s, t)


def _extrap(z, s, t):
    out = np.interp(z, s, t)
    lo, hi = z < s[0], z > s[-1]
    out[lo] = t[0] + (z[lo] - s[0]) * (t[1] - t[0]) / (s[1] - s[0])
    out[hi] = t[-1] + (z[hi] - s[-1]) * (t[-1] - t[-2]) / (s[-1] - s[-2])
    return out


def method_fitters(lam_ref=None):
    """Every calibration (Tskin -> Toral) the claims use, by name; lam_ref is the variant Deming ratio."""
    f = {
        "offset": fit_offset,
        "ordinary": fit_ols,
        "deming": lambda x, y: fit_deming(x, y, 1.0),
        "weighted": lambda x, y: fit_weighted(x, y, 1.0),
        "weighted_d2": lambda x, y: fit_weighted(x, y, 2.0),
        "binning_0.1": lambda x, y: fit_binning(x, y, 0.1),
        "binning_0.2": lambda x, y: fit_binning(x, y, 0.2),
        "binning_0.5": lambda x, y: fit_binning(x, y, 0.5),
        "binning_ref_0.1": lambda x, y: fit_binning(x, y, 0.1, on="y"),
        "binning_ref_0.2": lambda x, y: fit_binning(x, y, 0.2, on="y"),
        "binning_ref_0.5": lambda x, y: fit_binning(x, y, 0.5, on="y"),
        "segmented_3ls": lambda x, y: fit_segmented(x, y, "3ls"),
        "segmented_3terc": lambda x, y: fit_segmented(x, y, "3terc"),
        "segmented_2ls": lambda x, y: fit_segmented(x, y, "2ls"),
    }
    if lam_ref is not None:
        f["deming_ref"] = lambda x, y, lam=lam_ref: fit_deming(x, y, lam)
    return f


def inverse_fitters():
    """Fits of Tskin = f(Tref) on the training set, inverted to give Toral (paper, Section 4.1)."""
    def inv(fit):
        def make(x, y):
            g = fit(y, x)
            lo, hi = min(y.min(), 30.0), max(y.max(), 42.0)
            return _inverse(g, lo, hi)
        return make
    return {
        "inv_ordinary": inv(fit_ols),
        "inv_deming": inv(lambda a, b: fit_deming(a, b, 1.0)),
        "inv_weighted": inv(lambda a, b: fit_weighted(a, b, 1.0)),
        "inv_weighted_d2": inv(lambda a, b: fit_weighted(a, b, 2.0)),
        # a is Tref and b is Tskin here: each inverse fit bins the same variable as the forward
        # fit of the same name (binning_* bins Tskin, binning_ref_* bins Tref)
        "inv_binning_0.1": inv(lambda a, b: fit_binning(a, b, 0.1, on="y")),
        "inv_binning_0.2": inv(lambda a, b: fit_binning(a, b, 0.2, on="y")),
        "inv_binning_0.5": inv(lambda a, b: fit_binning(a, b, 0.5, on="y")),
        "inv_binning_ref_0.1": inv(lambda a, b: fit_binning(a, b, 0.1)),
        "inv_binning_ref_0.2": inv(lambda a, b: fit_binning(a, b, 0.2)),
        "inv_binning_ref_0.5": inv(lambda a, b: fit_binning(a, b, 0.5)),
        "inv_segmented_3ls": inv(lambda a, b: fit_segmented(a, b, "3ls")),
        "inv_segmented_3terc": inv(lambda a, b: fit_segmented(a, b, "3terc")),
        "inv_segmented_2ls": inv(lambda a, b: fit_segmented(a, b, "2ls")),
    }


# ---------------------------------------------------------------- metrics

def roc(score, tref, cuts=CUTS):
    """Se and Sp at each cutoff: P is Tref > 37.5, N is Tref < 37.5, predicted positive score > cut."""
    pos, neg = tref > THRESH, tref < THRESH
    s = np.asarray(score)
    se = (s[pos][None, :] > cuts[:, None]).mean(axis=1)
    sp = (s[neg][None, :] < cuts[:, None]).mean(axis=1)
    return se, sp


def auc(score, tref):
    se, sp = roc(score, tref)
    fpr = 1 - sp
    order = np.lexsort((se, fpr))
    x = np.concatenate([[0.0], fpr[order], [1.0]])
    y = np.concatenate([[0.0], se[order], [1.0]])
    return float(np.trapezoid(y, x))


def range_masks(tref):
    return {"all": np.ones_like(tref, bool), "lt37": tref < ZONE[0],
            "zone": (tref >= ZONE[0]) & (tref <= ZONE[1]), "gt385": tref > ZONE[1]}


def pooled_repeatability(rounds: np.ndarray) -> float:
    """rounds: subjects x 3 Toral; sqrt of the mean within-subject variance over complete rows."""
    ok = ~np.isnan(rounds).any(axis=1)
    return float(np.sqrt(np.mean(np.var(rounds[ok], axis=1, ddof=1))))


def _linreg(x, y):
    """Least squares line of y on x: intercept, slope, Pearson r and the two-sided p of r (t test)."""
    xm, ym = x - x.mean(), y - y.mean()
    sxx, sxy, syy = xm @ xm, xm @ ym, ym @ ym
    b = sxy / sxx
    r = sxy / np.sqrt(sxx * syy)
    n = len(x)
    t = r * np.sqrt((n - 2) / max(1 - r * r, 1e-300))
    return y.mean() - b * x.mean(), b, r, 2 * stats.t.sf(abs(t), n - 2)


def accuracy_metrics(toral, tref):
    d = toral - tref
    out = {}
    for name, m in range_masks(tref).items():
        dd = d[m]
        out[f"bias_{name}"] = dd.mean() if len(dd) else np.nan
        out[f"sd_{name}"] = dd.std(ddof=1) if len(dd) > 1 else np.nan
        out[f"arms_{name}"] = np.sqrt(np.mean(dd ** 2)) if len(dd) else np.nan
        out[f"n_{name}"] = int(m.sum())
    pos, neg = tref > THRESH, tref < THRESH
    se = np.mean(toral[pos] > THRESH)
    sp = np.mean(toral[neg] < THRESH)
    out.update(se=se, sp=sp, dsesp=np.hypot(1 - se, 1 - sp), n_pos=int(pos.sum()))
    se_c, sp_c = roc(toral, tref)
    ds = np.hypot(1 - se_c, 1 - sp_c)
    out["top_cut"] = CUTS[np.argmin(ds)]
    out["tp_op_cut"] = THRESH + out["bias_zone"]
    out["cut_diff"] = abs(out["top_cut"] - out["tp_op_cut"])
    fpr = 1 - sp_c
    order = np.lexsort((se_c, fpr))
    out["auc"] = np.trapezoid(np.r_[0, se_c[order], 1], np.r_[0, fpr[order], 1])
    a, b, r, _ = _linreg(tref, toral)
    out["r2"] = r ** 2
    out["trend_slope"] = b
    grid = np.linspace(tref.min(), tref.max(), 200)
    out["trend_identity_dist"] = np.mean(np.abs(a + (b - 1) * grid))
    out["resid_sd"] = np.sqrt(np.sum((toral - (a + b * tref)) ** 2) / (len(tref) - 2))
    _, out["ba_slope"], _, out["ba_p"] = _linreg((toral + tref) / 2, d)
    _, _, out["d_tref_r"], out["d_tref_p"] = _linreg(tref, d)
    return out


# ---------------------------------------------------------------- splits

def splits(n: int, seed: int, n_splits: int | None = None):
    """Random 60/40 subject splits from one seeded generator; yields (train, test) index arrays."""
    n_splits = n_splits or N_SPLITS
    rng = np.random.default_rng(seed)
    n_train = int(round(TRAIN_FRACTION * n))
    for _ in range(n_splits):
        p = rng.permutation(n)
        yield np.sort(p[:n_train]), np.sort(p[n_train:])


def deming_ref_ratio(frame: pd.DataFrame, site: str, idx) -> float:
    """Variant Deming ratio: 0.1^2 / within-subject variance of Tskin over rounds 1 to 3 (training)."""
    r = frame.loc[idx, [f"{site}_r{k}" for k in (1, 2, 3)]].to_numpy()
    ok = ~np.isnan(r).any(axis=1)
    return 0.1 ** 2 / np.mean(np.var(r[ok], axis=1, ddof=1))


def _one_split(args):
    s, tr, te, frame, sites, methods, inverse, keep_values = args
    rows, values = [], {}
    tref_all = frame.Tref.to_numpy()
    for site in sites:
        x = frame[site].to_numpy()
        fitters = inverse_fitters() if inverse else method_fitters(deming_ref_ratio(frame, site, tr))
        if methods is not None:
            fitters = {k: v for k, v in fitters.items() if k in methods}
        rounds = frame[[f"{site}_r{k}" for k in (1, 2, 3)]].to_numpy()
        for name, fit in fitters.items():
            f = fit(x[tr], tref_all[tr])
            if f is None:
                rows.append({"split": s, "site": site, "method": name, "failed": True})
                continue
            toral = f(x[te])
            m = accuracy_metrics(toral, tref_all[te])
            rr = f(rounds.reshape(-1)).reshape(rounds.shape)
            m["rep_test"] = pooled_repeatability(rr[te])
            m["rep_all"] = pooled_repeatability(rr)
            rows.append({"split": s, "site": site, "method": name, "failed": False, **m})
            if keep_values:
                values[(s, site, name)] = (toral, tref_all[te])
    return rows, values


def run_splits(frame: pd.DataFrame, seed: int, sites=tuple(SITES), methods=None,
               inverse=False, n_splits: int | None = None, keep_values=False, workers: int = 4):
    """Fit each method on the training set and score the test set, for every split and site.

    Returns a long table of metrics (one row per split, site and method) and, with keep_values,
    the test-set Toral and Tref of each row for plots and per-subject tests. The splits come
    from one generator seeded with `seed`; workers only share out the fits.
    """
    tasks = [(s, tr, te, frame, tuple(sites), methods, inverse, keep_values)
             for s, (tr, te) in enumerate(splits(len(frame), seed, n_splits))]
    if workers > 1:
        ctx = multiprocessing.get_context("fork")
        with ctx.Pool(workers) as pool:
            results = pool.map(_one_split, tasks, chunksize=max(1, len(tasks) // (4 * workers)))
    else:
        results = [_one_split(t) for t in tasks]
    rows = [r for res in results for r in res[0]]
    values = {k: v for res in results for k, v in res[1].items()}
    out = pd.DataFrame(rows)
    if "failed" in out:
        out["failed"] = out["failed"].astype(bool)
    return (out, values) if keep_values else out


def summarize(table: pd.DataFrame, cols) -> pd.DataFrame:
    """Median and 2.5 / 97.5 percentiles over splits, per site and method."""
    g = table[~table.failed].groupby(["site", "method"])[cols]
    med = g.median().add_suffix("")
    lo = g.quantile(0.025).add_suffix("_lo")
    hi = g.quantile(0.975).add_suffix("_hi")
    return pd.concat([med, lo, hi], axis=1)


def kde_mode(v) -> float:
    v = np.asarray(v, float)
    kde = stats.gaussian_kde(v)
    grid = np.linspace(v.min(), v.max(), 1001)
    return float(grid[np.argmax(kde(grid))])


def concurrency_point(x, y):
    """Mean of the three pairwise intersections of the offset, ordinary and Deming (ratio 1) lines."""
    lines = [(np.mean(y - x), 1.0), tuple(np.linalg.lstsq(np.column_stack([np.ones_like(x), x]), y, rcond=None)[0]),
             deming_coef(x, y, 1.0)]
    pts = []
    for i in range(3):
        for j in range(i + 1, 3):
            (a1, b1), (a2, b2) = lines[i], lines[j]
            xi = (a2 - a1) / (b1 - b2)
            pts.append((xi, a1 + b1 * xi))
    p = np.array(pts)
    return p[:, 0].mean(), p[:, 1].mean(), np.array([l[1] for l in lines])
