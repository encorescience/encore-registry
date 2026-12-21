"""Loading and measures for OSF project nk5z7, the data and code of Teng, Wenliang & Zhang (2026),
"Human learning of probability distributions is biased toward moderate structural complexity",
Nature Communications, doi:10.1038/s41467-026-76247-3.

The project (https://osf.io/nk5z7/, doi:10.17605/OSF.IO/NK5Z7) holds two files in OSF Storage,
both at version 1 (target list built when the project was last modified, 2026-07-04T15:19:47.117830):

- data/data_for_release_exp1-8.zip: one CSV per experiment (Experiments 1 to 8) and two READMEs.
- code/code_release_2026_June8.zip: the paper's code, with the fitted model results
  (results/dfs/*.pkl, results/best_para, results/Exp4..7/Fit[...]) and the parameter-recovery
  refits (results/ModelRecovery_based_on_slow_visual_updated).

Both are read whole into memory with fsspec (size given, as docs/archives/osf.md says), their
SHA-256 is checked against the target list, and nothing is written to disk.

Where the parameters come from. "Claims" is claims/teng-2026.yaml (its header details A to F);
"paper" is the version of record; "code" is code_release_2026_June8.zip, folder
pmr_release_2026_may_31/, which the paper names in its Code availability statement.

- Experiment 1 and 2 positions are in units of screen height (README_data_format_exp123.md);
  HEIGHT2CM = 26.5 converts them to cm (README; code dist/data_processing.py `height2cm`).
- Clusters reported with weight 0 are removed before any measure (paper, Methods, Experiment 1:
  "participants could effectively remove a cluster by setting its weight to zero"; code
  `remove_zero_weight_report_and_sort_by_mean`).
- Earth mover distance (claims detail D): the code's `w_distance_to_true_pdf`, the 1-D
  Wasserstein distance between the reported and true mixture densities evaluated on
  EMD_GRID = linspace(-1.2, 1.2, 1000) and normalised to sum 1.
- Moments (claims detail C): mixture moments of the report, analytic (a standard choice; the code
  computes the skewness numerically on linspace(-1.5, 1.5, 1000), shown to agree in the notebook).
  Sample moments: mean, SD with ddof=1 and the biased skewness scipy.stats.skew, as the code's
  `transform_big_df_features`.
- Overlap ratio (claims detail E): readings (a) and (b) of the claims file, and (c) the code's
  `overlap_area_per_cluster`, the measure Figure 1E plots: for each cluster, the area under the
  minimum of its weighted density and the upper envelope of the other clusters' weighted
  densities, over its own area, averaged over clusters (grid linspace(-1.5, 1.5, 1000)); trials
  with 2 to 5 clusters (Analysis.ipynb of Experiment 1, Figure 1E cell).
- ANOVAs (claims detail A): `rm_anova` reproduces afex's univariate type 3 ANOVA on cell means
  for balanced designs, with the Greenhouse-Geisser epsilon and generalised eta squared. The
  paper prints uncorrected statistics (code, R Anova and Posthoc.ipynb, `nice(..., correction =
  "none")`); both are given.
- Post hoc tests: emmeans on an afex model uses the multivariate model, so a pairwise contrast is
  a paired t-test on per-participant marginal means with n - 1 degrees of freedom; p values and
  95% intervals are Tukey-adjusted over the family of levels compared (R Anova and Posthoc.ipynb
  prints "P value adjustment: tukey method for comparing a family of 4 estimates" with df 20).
  `tukey_pairs` does this with scipy's studentized range distribution.
- Protected exceedance probability: the paper's code groupBMC.py (Rigoux et al. 2014, adapted
  from VBA-toolbox) is read from the code zip and run as it is (`group_bmc`).
"""

from __future__ import annotations

import hashlib
import io
import json
import types
import zipfile
from functools import lru_cache

import fsspec
import numpy as np
import pandas as pd
from scipy import stats

OSF_PROJECT = "nk5z7"
PUBLISHED_VERSION = "2026-07-04T15:19:47.117830"   # targets/osf.json, `published_version`
FILES = {
    # path: (download key, version, size, sha256)
    "data/data_for_release_exp1-8.zip": (
        "keumj", 1, 145756397, "91769c24cbcff78bc18dfc912a862e9750ef303bfe714fc2f935b9c6f40e0d67"),
    "code/code_release_2026_June8.zip": (
        "m46rt", 1, 757177974, "06405af7eefaeb682fec9f94b85fc467b6c20e545b5dcc59c94cb4f2dc624e83"),
}
CODE_ROOT = "pmr_release_2026_may_31/"
HEIGHT2CM = 26.5
EMD_GRID = np.linspace(-1.2, 1.2, 1000)
OVERLAP_GRID = np.linspace(-1.5, 1.5, 1000)


# ---------------------------------------------------------------- reading
def _read_whole(path: str) -> bytes:
    key, version, size, sha = FILES[path]
    url = f"https://osf.io/download/{key}/?version={version}"
    with fsspec.filesystem("http").open(url, block_size=2**20, size=size) as f:
        b = f.read()
    got = hashlib.sha256(b).hexdigest()
    if len(b) != size or got != sha:
        raise IOError(f"{path}: read {len(b)} bytes with sha256 {got}, expected {size} and {sha}")
    return b


@lru_cache(maxsize=None)
def data_zip() -> zipfile.ZipFile:
    return zipfile.ZipFile(io.BytesIO(_read_whole("data/data_for_release_exp1-8.zip")))


@lru_cache(maxsize=None)
def code_zip() -> zipfile.ZipFile:
    return zipfile.ZipFile(io.BytesIO(_read_whole("code/code_release_2026_June8.zip")))


def file_table() -> pd.DataFrame:
    return pd.DataFrame([{"path": p, "version": v[1], "size": v[2], "sha256": v[3]} for p, v in FILES.items()])


def read_csv(name: str, **kw) -> pd.DataFrame:
    return pd.read_csv(data_zip().open(name), **kw)


def code_bytes(rel: str) -> bytes:
    return code_zip().read(CODE_ROOT + rel)


def code_csv(rel: str, **kw) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(code_bytes(rel)), **kw)


def code_pickle(rel: str):
    return pd.read_pickle(io.BytesIO(code_bytes(rel)))


def code_passage(rel: str, pattern: str, before: int = 0, after: int = 0, outputs: bool = False) -> str:
    """Lines of a code file in the code zip that match a regular expression, with their line
    numbers and `before`/`after` lines of context. For a notebook, the code cells are searched and
    lines are numbered within the cell; with `outputs`, matching lines of the cells' printed
    outputs are included. Used to show the code passages the notebook cites."""
    import re
    pat = re.compile(pattern)
    raw = code_bytes(rel).decode()
    if rel.endswith(".ipynb"):
        cells = [(f"cell {i}", "".join(c["source"]).split("\n"), c.get("outputs", []))
                 for i, c in enumerate(json.loads(raw)["cells"]) if c["cell_type"] == "code"]
    else:
        cells = [("", raw.split("\n"), [])]
    out = []
    for name, lines, outs in cells:
        hits = [j for j, line in enumerate(lines) if pat.search(line)]
        shown = sorted({k for j in hits for k in range(max(0, j - before), min(len(lines), j + after + 1))})
        for k in shown:
            out.append(f"{rel} {name} line {k + 1}: {lines[k]}")
        if outputs:
            for o in outs:
                text = "".join(o.get("text", "")) or "".join(o.get("data", {}).get("text/plain", ""))
                out += [f"{rel} {name} output: {t}" for t in text.split("\n") if pat.search(t)]
    return "\n".join(out)


def _arr(s):
    return np.asarray(json.loads(s), dtype=float)


# ---------------------------------------------------------------- Experiments 1 to 3
def _clean_reports(df: pd.DataFrame, has_sd: bool) -> pd.DataFrame:
    df = df.copy()
    for c in ["sti", "true_means_array", "true_weights_array", "true_sds_array",
              "reported_means_array", "reported_weights_array"] + (["reported_sds_array"] if has_sd else []):
        df[c] = df[c].apply(_arr)
    df["k_with_zero"] = df["reported_weights_array"].apply(len)
    m, w, s = [], [], []
    for _, r in df.iterrows():
        keep = r["reported_weights_array"] > 0
        order = np.argsort(r["reported_means_array"][keep])
        m.append(r["reported_means_array"][keep][order])
        w.append(r["reported_weights_array"][keep][order] / r["reported_weights_array"][keep].sum())
        s.append(r["reported_sds_array"][keep][order] if has_sd else np.full(keep.sum(), np.nan))
    df["m"], df["w"], df["s"] = m, w, s
    df["k"] = df["w"].apply(len)          # clusters of non-zero weight
    df["true_k"] = df["true_means_array"].apply(len)
    return df


def load_exp1() -> pd.DataFrame:
    df = _clean_reports(read_csv("Exp_fast_visual_all_data.csv"), True)
    df["sample_size"] = df["sample_size"].astype(int)
    return df


def load_exp2() -> pd.DataFrame:
    df = _clean_reports(read_csv("Exp_slow_visual_all_data.csv"), True)
    df["sample_size"] = df["sample_size"].astype(int)
    df["repeat"] = df["main_session.thisRepN"]
    return df


def load_exp3(main_only: bool = True) -> pd.DataFrame:
    df = _clean_reports(read_csv("Exp_super_slow_number_all_data.csv"), False)
    if main_only:   # code, Exp3/Analysis.ipynb: big_df[big_df['session'] == 'main']
        df = df[df["session"] == "main"].copy()
    df["sample_size"] = df["sample_size"].astype(int)
    df["group"] = np.where(df["condition"] == "Range:0-4000", "5x", "1x")
    df["dist_sd"] = np.where(df["group"] == "5x", 500.0, 100.0)
    df["num_true_cluster"] = df["sti_base_type"].map({1: 1, 2: 2, 3: 2})
    return df


# ---------------------------------------------------------------- mixtures
def mixture_pdf(w, m, s, x):
    w, m, s = np.asarray(w), np.asarray(m), np.asarray(s)
    return (w[:, None] * stats.norm.pdf(x[None, :], m[:, None], s[:, None])).sum(0)


def grid_cdf(w, m, s, x=EMD_GRID):
    p = mixture_pdf(w, m, s, x)
    return np.cumsum(p / p.sum())


def emd_from_cdfs(c1, c2, x=EMD_GRID):
    """scipy.stats.wasserstein_distance(x, x, p1, p2) for p on the grid x."""
    return np.sum(np.abs(c1 - c2)[..., :-1] * np.diff(x), axis=-1)


def mixture_moments(w, m, s):
    w, m, s = np.asarray(w), np.asarray(m), np.asarray(s)
    mu = np.sum(w * m)
    var = np.sum(w * (s**2 + (m - mu) ** 2))
    third = np.sum(w * ((m - mu) ** 3 + 3 * (m - mu) * s**2))
    return mu, np.sqrt(var), third / var**1.5


def numeric_skew(w, m, s, x=OVERLAP_GRID):
    """The code's `compute_skewness` on its grid."""
    p = mixture_pdf(w, m, s, x)
    p = p / p.sum()
    mu = np.sum(p * x)
    return np.sum(p * (x - mu) ** 3) / np.sum(p * (x - mu) ** 2) ** 1.5


def sample_moments(x):
    x = np.asarray(x, float)
    return x.mean(), x.std(ddof=1), stats.skew(x)


def overlap_code(w, m, s, x=OVERLAP_GRID):
    """Reading (c): the code's `overlap_area_per_cluster` (0 for one cluster)."""
    if len(w) < 2:
        return 0.0
    ys = np.asarray(w)[:, None] * stats.norm.pdf(x[None, :], np.asarray(m)[:, None], np.asarray(s)[:, None])
    out = []
    for i in range(len(w)):
        others = np.delete(ys, i, 0).max(0)
        out.append(np.minimum(ys[i], others).sum() / ys[i].sum())
    return float(np.mean(out))


def overlap_adjacent(w, m, s, x=OVERLAP_GRID, normalize=False):
    """Readings (a) (normalize=False: shared area of the weighted components over the smaller weight)
    and (b) (normalize=True: shared area of the unit-mass components), mean over adjacent pairs in
    order of mean. NaN for one cluster."""
    if len(w) < 2:
        return np.nan
    o = np.argsort(m)
    w, m, s = np.asarray(w)[o], np.asarray(m)[o], np.asarray(s)[o]
    dx = x[1] - x[0]
    vals = []
    for i in range(len(w) - 1):
        if normalize:
            a = stats.norm.pdf(x, m[i], s[i]); b = stats.norm.pdf(x, m[i + 1], s[i + 1])
            vals.append(np.minimum(a, b).sum() * dx)
        else:
            a = w[i] * stats.norm.pdf(x, m[i], s[i]); b = w[i + 1] * stats.norm.pdf(x, m[i + 1], s[i + 1])
            vals.append(np.minimum(a, b).sum() * dx / min(w[i], w[i + 1]))
    return float(np.mean(vals))


# ---------------------------------------------------------------- statistics
def _contrasts(n):
    """Orthonormal contrasts (n x n-1), orthogonal to the constant."""
    h = np.linalg.qr(np.column_stack([np.ones(n), np.eye(n)[:, : n - 1]]))[0]
    return h[:, 1:]


def rm_anova(df, dv, subject, within, between=None):
    """Univariate split-plot ANOVA on cell means (afex aov_ez with fun_aggregate = mean), for designs
    balanced within subjects. Returns one row per effect: df1, df2, F, p, GG epsilon, GG p, ges.
    Subjects missing a cell are dropped (afex does the same) and counted in `n`."""
    within = list(within)
    cell = df.groupby([subject] + ([between] if between else []) + within, observed=True)[dv].mean()
    wide = cell.unstack(within)
    wide = wide.dropna()
    if isinstance(wide.columns, pd.MultiIndex):
        nlev = [wide.columns.get_level_values(i).nunique() for i in range(len(within))]
    else:
        nlev = [wide.shape[1]]
    assert np.prod(nlev) == wide.shape[1], "unbalanced within-subject design"
    Y = wide.to_numpy()
    groups = wide.index.get_level_values(between).to_numpy() if between else np.zeros(len(wide))
    gl = pd.unique(groups)
    N, G = len(Y), len(gl)
    ncell = Y.shape[1]
    rows = []
    err_ss = {}
    # between-subject part
    subj_mean = Y.mean(1)
    gm = {g: subj_mean[groups == g].mean() for g in gl}
    ng = {g: (groups == g).sum() for g in gl}
    grand = subj_mean.mean()   # weighted grand mean: one between factor, type I = type III
    ss_sg = ncell * sum(((subj_mean[groups == g] - gm[g]) ** 2).sum() for g in gl)
    err_ss["S"] = ss_sg
    if between:
        ss_g = ncell * sum(ng[g] * (gm[g] - grand) ** 2 for g in gl)
        rows.append(dict(effect=between, df1=G - 1, df2=N - G, ss=ss_g, ss_err=ss_sg, eps=1.0))
    # within-subject effects: all non-empty subsets of within factors
    from itertools import combinations
    for r in range(1, len(within) + 1):
        for sub in combinations(range(len(within)), r):
            mats = []
            for i, n in enumerate(nlev):
                mats.append(_contrasts(n) if i in sub else np.ones((n, 1)) / np.sqrt(n))
            C = mats[0]
            for M in mats[1:]:
                C = np.kron(C, M)
            Z = Y @ C
            dfe = C.shape[1]
            zg = {g: Z[groups == g].mean(0) for g in gl}
            zbar = np.mean([zg[g] for g in gl], axis=0)          # unweighted mean of group means (type III)
            ss_e = np.sum(zbar**2) / (np.sum([1 / ng[g] for g in gl]) / G**2)
            zw = sum(ng[g] * zg[g] for g in gl) / N
            resid = np.vstack([Z[groups == g] - zg[g] for g in gl])
            ss_err = np.sum(resid**2)
            S = resid.T @ resid / (N - G)
            eps = 1.0 if dfe == 1 else np.trace(S) ** 2 / (dfe * np.trace(S @ S))
            name = ":".join(within[i] for i in sub)
            err_ss[name] = ss_err
            rows.append(dict(effect=name, df1=dfe, df2=(N - G) * dfe, ss=ss_e, ss_err=ss_err, eps=min(eps, 1.0)))
            if between:
                ss_int = sum(ng[g] * np.sum((zg[g] - zw) ** 2) for g in gl)
                rows.append(dict(effect=between + ":" + name, df1=(G - 1) * dfe, df2=(N - G) * dfe,
                                 ss=ss_int, ss_err=ss_err, eps=min(eps, 1.0)))
    out = pd.DataFrame(rows)
    total_err = sum(err_ss.values())
    out["F"] = (out.ss / out.df1) / (out.ss_err / out.df2)
    out["p"] = stats.f.sf(out.F, out.df1, out.df2)
    out["p_GG"] = stats.f.sf(out.F, out.df1 * out.eps, out.df2 * out.eps)
    out["ges"] = out.ss / (out.ss + total_err)
    out["n"] = N
    out["n_dropped"] = cell.index.get_level_values(subject).nunique() - N
    return out[["effect", "df1", "df2", "F", "p", "eps", "p_GG", "ges", "n", "n_dropped"]]


def tukey_pairs(wide: pd.DataFrame, level=0.95):
    """Pairwise contrasts of the columns of `wide` (participants x levels), as emmeans pairs() on
    an afex model (multivariate): paired t on n - 1 df, Tukey-adjusted p and confidence interval
    for a family of len(columns) means."""
    cols = list(wide.columns)
    k, n = len(cols), len(wide)
    q = stats.studentized_range.ppf(level, k, n - 1) / np.sqrt(2)
    rows = []
    for i in range(k):
        for j in range(i + 1, k):
            d = (wide[cols[i]] - wide[cols[j]]).to_numpy()
            est, se = d.mean(), d.std(ddof=1) / np.sqrt(n)
            t = est / se
            rows.append(dict(contrast=f"{cols[i]} - {cols[j]}", estimate=est, SE=se, df=n - 1, t=t,
                             p_tukey=stats.studentized_range.sf(abs(t) * np.sqrt(2), k, n - 1),
                             p_uncorrected=2 * stats.t.sf(abs(t), n - 1),
                             lower=est - q * se, upper=est + q * se, d=est / d.std(ddof=1)))
    return pd.DataFrame(rows)


def ttest1(x, popmean=0.0):
    x = np.asarray(x, float)
    r = stats.ttest_1samp(x, popmean)
    ci = r.confidence_interval()
    return dict(mean=x.mean() - popmean, t=r.statistic, df=len(x) - 1, p=r.pvalue, ci_low=ci.low - popmean,
                ci_high=ci.high - popmean, d=(x.mean() - popmean) / x.std(ddof=1), n=len(x))


@lru_cache(maxsize=None)
def _groupbmc_module():
    mod = types.ModuleType("groupBMC")
    exec(compile(code_bytes("groupBMC.py").decode(), "groupBMC.py", "exec"), mod.__dict__)
    return mod


def group_bmc(aic: pd.DataFrame):
    """Protected exceedance probability as the paper's code: GroupBMC(-AIC / 2) with models in rows
    and participants in columns (Visualize DEE.ipynb, 'AIC results (PXP)')."""
    res = _groupbmc_module().GroupBMC(-aic.to_numpy() / 2).get_result()
    return pd.DataFrame({"freq": res.frequency_mean, "xp": res.exceedance_probability,
                         "pxp": res.protected_exceedance_probability}, index=aic.index)


# ---------------------------------------------------------------- model results (code zip)
ABLATION_LABELS = {  # code, Figure S6.ipynb `label_dict`, from the flags that differ from the CRP
    (1, 1): "DEE", (1, 0): "Economic Only", (0, 1): "Distorted Only"}
FLAG_LABELS = {"rom": "Merge Cluster", "tlm": "Local MAP", "cs": "Constant Variance", "fm": "Fixed Mean",
               "tl": "Fixed Mean Confidence", "vn": "No Visual Noise", "pt": "No Counting Prior",
               "lt": "No Distribution Prior"}
CRP_DEFAULT = dict(ma=0, ppc=0, rom=0, tlm=0, cs=0, fm=0, tl=1, vn=1, pt=0, lt=0)
EXP_CODE = {1: "fast_visual", 2: "slow_visual", 3: "super_slow_number"}


def model_label(row) -> str:
    diff = [f for f, v in CRP_DEFAULT.items() if row[f] != v]
    if not diff:
        return "CRP"
    if set(diff) <= {"ma", "ppc"}:
        return ABLATION_LABELS[(int(row["ma"]), int(row["ppc"]))]
    if len(diff) == 1:
        return FLAG_LABELS[diff[0]]
    return "+".join(diff)


@lru_cache(maxsize=None)
def ablation(exp: int) -> pd.DataFrame:
    d = code_pickle(f"results/dfs/Exp_{EXP_CODE[exp]}_crp_cgmm_ablation.pkl")
    d = d.copy()
    d["model"] = d.apply(model_label, axis=1)
    return d


@lru_cache(maxsize=None)
def variational(exp: int) -> pd.DataFrame:
    v = code_pickle(f"results/dfs/Exp_{EXP_CODE[exp]}_var.pkl").copy()
    v["model"] = "Variational-GMM PT" + v["pt"].astype(str)
    return v


# ---------------------------------------------------------------- torch checkpoints without torch
_PT_DTYPES = {"FloatStorage": np.float32, "DoubleStorage": np.float64, "LongStorage": np.int64,
              "IntStorage": np.int32, "BoolStorage": np.bool_, "HalfStorage": np.float16}


def _rebuild_tensor(storage, offset, size, stride, *args):
    size = tuple(size)
    if len(size) == 0:
        return storage[offset].copy()
    return np.lib.stride_tricks.as_strided(storage[offset:], size, [s * storage.itemsize for s in stride]).copy()


def load_pt(b: bytes):
    """Read a torch.save() checkpoint (zip format) into numpy arrays, without torch: the
    parameter-recovery refits (results/ModelRecovery_based_on_slow_visual_updated/Refitting/*.pt)
    hold a dict with `state_dict`, `train_lls` and `test_lls`."""
    import collections
    import pickle
    z = zipfile.ZipFile(io.BytesIO(b))
    pk = [n for n in z.namelist() if n.endswith("data.pkl")][0]
    pre = pk[: -len("data.pkl")]

    class _U(pickle.Unpickler):
        def find_class(self, mod, name):
            if name == "_rebuild_tensor_v2":
                return _rebuild_tensor
            if mod == "torch" and name.endswith("Storage"):
                return name
            if mod == "torch" and name == "Size":
                return tuple
            if mod == "collections" and name == "OrderedDict":
                return collections.OrderedDict
            if mod.startswith("torch"):
                return lambda *a, **k: (mod, name, a)
            return super().find_class(mod, name)

        def persistent_load(self, pid):
            return np.frombuffer(z.read(f"{pre}data/{pid[2]}"), _PT_DTYPES[pid[1]])

    return _U(io.BytesIO(z.read(pk))).load()


def recovery_params(state_dict) -> dict:
    """The code's `clean_up_state_dict` (Final model recovery checking.ipynb): alpha = exp(log_alpha[0]),
    alpha2 = log_alpha[1] (the decay rate r), the others exp of their logs."""
    sd = state_dict
    return dict(alpha=float(np.exp(sd["crp.log_α"][0])), alpha2=float(sd["crp.log_α"][1]),
                sigma0=float(np.exp(sd["cgmm.log_σ0"])), lam0=float(np.exp(sd["cgmm.log_λ0"])),
                a0=float(np.exp(sd["cgmm.log_a0"])), vn_std=float(np.exp(sd["log_visual_noise"])),
                cc_scale=float(np.exp(sd["log_cc_scale"])), prior_cc_power=float(np.exp(sd["crp.log_prior_cc_power"])),
                K_sparse=float(np.exp(sd["log_K_sparse"])), split_sd_shrink=float(np.exp(sd["log_split_sd_shrink"])),
                split_m_drift=float(np.exp(sd["log_split_m_drift"])))
