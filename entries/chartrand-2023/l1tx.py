"""Transcriptomic side of the attempt: Allen reference matrices and the discriminants.

The negative binomial and zero-inflated negative binomial discriminants follow
patchseq_utils/dprime.py and zinb_fit.py of the paper's code (AllenInstitute/patchseq_human_L1,
commit 7777857). The ZINB curve fits of the paper are not public and are refitted here.
"""
import io
import itertools
import json
import re
import warnings
import zipfile

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.csv as pacsv
from scipy.interpolate import make_smoothing_spline
from scipy.optimize import curve_fit
from scipy.special import expit, gammaln
from scipy.stats import norm
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import KFold

from l1ephys import download

ALLEN = "https://celltypes.brain-map.org/api/v2/well_known_file_download/"
FILES = {"human": ("694416044", "human_MTG_2018-06-14"), "mouse": ("694413985", "mouse_VISp_2018-06-14")}


def reference(species, keep, raw=None):
    """Read one Allen Smart-seq reference from memory.

    keep(samples) returns a boolean mask of the samples whose expression is wanted. Returns the
    sample table (all samples), and the exon + intron counts of the kept samples (genes x samples).
    """
    file_id, stem = FILES[species]
    if raw is None:
        raw = download(ALLEN + file_id, timeout=600)
    z = zipfile.ZipFile(io.BytesIO(raw))
    samples = pd.read_csv(z.open(f"{stem}_samples-columns.csv"), low_memory=False)
    genes = pd.read_csv(z.open(f"{stem}_genes-rows.csv"), low_memory=False)
    symbol = genes.set_index("entrez_id" if "entrez_id" in genes else "gene_entrez_id")[
        "gene" if "gene" in genes else "gene_symbol"]
    names = samples.sample_name[keep(samples)].tolist()
    total = None
    for part in ("exon", "intron"):
        with z.open(f"{stem}_{part}-matrix.csv") as f:
            first = f.readline().decode().strip().split(",")
        idcol = first[0].strip('"')
        reader = pacsv.open_csv(
            z.open(f"{stem}_{part}-matrix.csv"),
            read_options=pacsv.ReadOptions(block_size=1 << 25),
            convert_options=pacsv.ConvertOptions(
                include_columns=[idcol] + names,
                column_types={idcol: pa.int64(), **{n: pa.float32() for n in names}}))
        ids, blocks = [], []
        for batch in reader:
            ids.append(batch.column(0).to_numpy(zero_copy_only=False))
            blocks.append(np.column_stack([c.to_numpy(zero_copy_only=False) for c in batch.columns[1:]]))
        ids, values = np.concatenate(ids), np.vstack(blocks)
        if total is None:
            total, order = values, ids
        else:
            assert (ids == order).all()
            total += values
    return samples, pd.DataFrame(total, index=symbol.reindex(order).values, columns=names)


def short_name(cluster):
    """A human cluster name without its class and layer prefix ("Inh L1-2 PAX6 CDH12" to "PAX6 CDH12")."""
    return " ".join(re.sub(r" \(.*", "", cluster).split(" ")[2:])


def type_names(conversion, clusters):
    """The paper's names of the 2018 MTG clusters, by the repository's human_MTG_cluster_conversion.csv."""
    up = {}
    for a, b, c in zip(conversion.old_FACS_cluster, conversion.current_FACS_cluster, conversion.patchseq_cluster):
        up[short_name(a)] = up[short_name(c)] = short_name(b)
    return clusters.map(lambda c: up.get(short_name(c), short_name(c)) if c.startswith("Inh") else c)


def type_shares(samples, types, in_l1):
    """For each type, its share of the L1 nuclei and the share of its own nuclei that are from L1."""
    return pd.DataFrame({"share_of_L1": types[in_l1].value_counts(normalize=True),
                         "share_in_L1": in_l1.groupby(types).mean()}).fillna(0.0)


def pair_markers(expr, labels, types, n):
    """Up to n markers in each direction for each pair of types, from CPM (genes x cells).

    Methods, Patch-seq data curation and mapping: "up to 50 markers in each direction per branch point,
    limited to robust markers only as defined by select_markers_pair_group". Assumption, as
    the settings of that R function are not given, and pairs stand in for branch points: a marker is above 1 CPM in more
    than half of one type and in less than 0.7 times that share of the other, ranked by the
    difference of mean log2(CPM + 1).
    """
    lg, labels = np.log2(expr + 1), np.asarray(labels)
    mean = {a: lg.loc[:, labels == a].mean(axis=1) for a in types}
    share = {a: (expr.loc[:, labels == a] > 1).mean(axis=1) for a in types}
    out = set()
    for a, b in itertools.permutations(types, 2):
        ok = (share[a] > 0.5) & (share[b] < 0.7 * share[a])
        out |= set((mean[a] - mean[b])[ok].sort_values(ascending=False).index[:n])
    return sorted(out)


def saved_output(notebook, cell):
    """The text output saved in a cell (counted from 0) of a notebook of the paper's repository, at the pinned commit."""
    url = ("https://raw.githubusercontent.com/AllenInstitute/patchseq_human_L1/"
           f"7777857c1b89b19735e45fd9c9bd7493cc1d805c/notebooks/{notebook}.ipynb")
    outputs = json.loads(download(url))["cells"][cell]["outputs"]
    return "\n".join("".join(o["text"] if "text" in o else o["data"]["text/plain"]) for o in outputs)


def published_dprime():
    """The d' matrix of the human reference t-types saved in the authors' notebook l1_dprime.ipynb (the
    output of the cell `facs_dprime`), read from the paper's repository at the pinned commit."""
    url = ("https://raw.githubusercontent.com/AllenInstitute/patchseq_human_L1/"
           "7777857c1b89b19735e45fd9c9bd7493cc1d805c/notebooks/l1_dprime.ipynb")
    cell = next(c for c in json.loads(download(url))["cells"] if "".join(c["source"]).strip() == "facs_dprime")
    html = "".join(cell["outputs"][0]["data"]["text/html"])
    rows = [re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S) for r in re.findall(r"<tr.*?</tr>", html, re.S)]
    rows = [r for r in rows if len(r) == len(rows[0])]
    return pd.DataFrame([r[1:] for r in rows if r[0]], index=[r[0] for r in rows if r[0]], columns=rows[0][1:]).astype(float)


def linked(matrix, below):
    """Groups of types joined by any pair with d' below the threshold."""
    group = {a: {a} for a in matrix.index}
    for a, b in itertools.combinations(matrix.index, 2):
        if matrix.loc[a, b] < below and group[a] is not group[b]:
            both = group[a] | group[b]
            for x in both:
                group[x] = both
    return sorted({tuple(sorted(g)) for g in group.values() if len(g) > 1})


def homology(coords, human, mouse):
    """Similarity of cell groups in the integrated space: the mean of the two mean distances within
    groups over the mean distance between them. human and mouse map a group to its sample names."""
    from sklearn.metrics import pairwise_distances
    inner = {k: pairwise_distances(coords.loc[v]).mean() for k, v in {**human, **mouse}.items()}
    return pd.DataFrame({j: {i: (inner[i] + inner[j]) / 2
                             / pairwise_distances(coords.loc[human[i]], coords.loc[mouse[j]]).mean()
                             for i in human} for j in mouse})


def cpm(counts):
    return counts / counts.sum(axis=0) * 1e6


def _auc_dprime(ll1, ll2):
    y = np.r_[np.zeros(len(ll1)), np.ones(len(ll2))]
    area = roc_auc_score(y, np.r_[ll1, ll2])
    n = len(y)
    area = min(max(area, 1 / n), (n - 1) / n) if area in (0, 1) else area
    return abs(np.sqrt(2) * norm.ppf(area))


def pairwise(data, labels, types, estimate, llr, folds, seed=0, genes=None):
    """Cross-validated log-likelihood-ratio d' of every pair of types (cv_dprime in dprime.py).

    An AUC of 1 is set to (n - 1)/n as in the code, so d' then depends on the number of cells only. The
    result's attrs give, per pair, the AUC before that step (`auc`, above 0.5) and a d' without this
    ceiling (`parametric`): the difference of the mean log-likelihood ratios over their pooled standard
    deviation, which the Methods name as the typical form ("the separation of means divided by the
    standard deviation"). genes, if given, holds the columns to use in each fold.
    """
    labels = np.asarray(labels)
    out = pd.DataFrame(0.0, index=types, columns=types)
    auc, par = out.copy(), out.copy()
    kf = KFold(n_splits=folds, random_state=seed, shuffle=True)
    for a, b in itertools.combinations(types, 2):
        ia, ib = np.flatnonzero(labels == a), np.flatnonzero(labels == b)
        la, lb = [], []
        for k, ((tra, tea), (trb, teb)) in enumerate(zip(kf.split(ia), kf.split(ib))):
            g = slice(None) if genes is None else genes[k]
            pa_, pb_ = estimate(data[ia[tra]][:, g]), estimate(data[ib[trb]][:, g])
            la += list(llr(data[ia[tea]][:, g], pa_, pb_))
            lb += list(llr(data[ib[teb]][:, g], pa_, pb_))
        out.loc[a, b] = out.loc[b, a] = _auc_dprime(la, lb)
        area = roc_auc_score(np.r_[np.zeros(len(la)), np.ones(len(lb))], np.r_[la, lb])
        auc.loc[a, b] = auc.loc[b, a] = max(area, 1 - area)
        par.loc[a, b] = par.loc[b, a] = abs(np.mean(la) - np.mean(lb)) / np.sqrt((np.var(la) + np.var(lb)) / 2)
    out.attrs = {"auc": auc.values, "parametric": par.values}
    return out


def fold_markers(expr, labels, types, n, folds, seed):
    """pair_markers from the training cells of each fold of pairwise() with the same seed, as columns of
    the cells x genes matrix of expr. The test cells then take no part in choosing the genes."""
    labels = np.asarray(labels)
    kf = KFold(n_splits=folds, random_state=seed, shuffle=True)
    train = [[] for _ in range(folds)]
    for a in types:
        i = np.flatnonzero(labels == a)
        for k, (tr, _) in enumerate(kf.split(i)):
            train[k].append(i[tr])
    unique = expr.loc[~expr.index.duplicated()]
    out = []
    for t in train:
        t = np.concatenate(t)
        out.append(np.flatnonzero(unique.index.isin(pair_markers(unique.iloc[:, t], labels[t], types, n))))
    return unique, out


def nb_dprime(data, labels, types, folds=5, r=1.0, reg_num=1e-4, code_mean=False, seed=0, genes=None):
    """Negative binomial d' with fixed dispersion r on cells x genes.

    code_mean=True divides the summed expression by the number of genes, not of cells, as
    _regularized_nb_prob of the paper's code does (train_data.shape[1]).
    """
    def estimate(x):
        n = x.shape[1] if code_mean else x.shape[0]
        mu = (reg_num + x.sum(axis=0)) / (1 + n)
        return mu / (r + mu)

    def llr(x, p1, p2):
        return x @ (np.log(p1) - np.log(p2)) + r * (np.log1p(-p1) - np.log1p(-p2)).sum()
    return pairwise(data, labels, types, estimate, llr, folds, seed, genes)


# ---- zero-inflated negative binomial with parameters tied to the mean -------------------------

def _zinb_negll(theta, y, y0, lg):
    pi, mu, phi = expit(theta[0]), np.exp(np.clip(theta[1], -30, 30)), theta[2]
    if phi <= 1e-6:
        return 1e12
    r = 1 / phi
    p0 = pi + (1 - pi) * np.exp(-r * np.log1p(mu * phi))
    ll = y0 * np.log(max(p0, 1e-300))
    ll += (np.log(max(1 - pi, 1e-300)) + gammaln(y + r) - gammaln(r) - lg
           + y * (np.log(mu) - np.log(r + mu)) + r * (np.log(r) - np.log(r + mu))).sum()
    return -ll


def fit_gene(y):
    """Nelder-Mead ZINB fit of one gene (mu, phi, pi), as fit_single_gene in zinb_fit.py."""
    from scipy.optimize import minimize
    nz = y[y > 0]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        res = minimize(_zinb_negll, [10.0, np.log(y.mean()), 1.0], args=(nz, (y == 0).sum(), gammaln(nz + 1)),
                       method="Nelder-Mead", options=dict(maxiter=1000))
    return np.exp(np.clip(res.x[1], -30, 30)), res.x[2], expit(res.x[0])


_densities = {}


def _density(x, bw, jobs):
    """Gaussian kernel density of x at its own points, as scikit-learn's KernelDensity gives it. It does not
    depend on the seed, so it is computed once for each data set."""
    from joblib import Parallel, delayed
    from sklearn.neighbors import KernelDensity
    key = (x.tobytes(), float(bw))
    if key not in _densities:
        kde = KernelDensity(bandwidth=bw).fit(x[:, None])
        _densities[key] = np.exp(np.concatenate(Parallel(jobs)(delayed(kde.score_samples)(part[:, None])
                                                              for part in np.array_split(x, 4 * jobs))))
    return _densities[key]


def zinb_curves(data, seed, n_genes=2000, min_cells=5, jobs=4):
    """Curves of phi and pi against the NB mean, from cells x genes, and the gene fits behind them.

    Methods, Discriminant analysis: "We parametrized these curves (phi with a spline fit, pi with a
    sigmoid)". Returns two sets of curves with the same pi. "spline" is a cubic smoothing spline, its
    penalty chosen by generalized cross-validation (a standard choice, as the Methods give none).
    "kernel" is the local linear kernel regression that zinb_fit.py uses. Both are fitted to
    log10(1 + mu phi) as in zinb_fit.py. n_genes=2000 is that file's default (n_genes_for_reg).
    """
    from joblib import Parallel, delayed
    from scipy.signal import argrelmax
    from scipy.stats import iqr
    rng = np.random.default_rng(seed)
    data = data[:, (data > 0).sum(axis=0) >= min_cells]
    lm = np.log10(data.mean(axis=0))
    bw = 1.06 * len(lm) ** (-1 / 5) * min(np.std(lm), iqr(lm) * 1.34)
    if n_genes < data.shape[1]:
        dens = _density(lm, bw, jobs)
        pick = rng.choice(data.shape[1], n_genes, replace=False, p=(1 / dens) / (1 / dens).sum())
        data = data[:, pick]
    fits = np.array(Parallel(jobs, batch_size=25)(delayed(fit_gene)(data[:, i].astype(float))
                                                  for i in range(data.shape[1])))
    ok = np.isfinite(fits).all(axis=1) & (fits[:, 1] > 0) & (fits[:, 0] > 1e-6) & (fits[:, 0] < 1e8)
    mu, phi, pi = fits[ok].T
    x = np.log10(mu)
    grid = np.linspace(x.min(), x.max(), 2000)
    disp = np.log10(1 + mu * phi)
    # local linear regression with a Gaussian kernel, statsmodels KernelReg's default
    smooth = []
    for g in grid:
        w = np.exp(-0.5 * ((x - g) / bw) ** 2)
        s0, s1, s2 = w.sum(), (w * (x - g)).sum(), (w * (x - g) ** 2).sum()
        den = s0 * s2 - s1 ** 2
        smooth.append(((s2 - s1 * (x - g)) * w * disp).sum() / den if den > 1e-12 else np.nan)
    smooth = pd.Series(smooth).interpolate(limit_direction="both").to_numpy()
    # genes with nearly the same mean make the spline's equations ill-conditioned: average within 0.01 log10 units
    _, inverse = np.unique(np.round(x, 2), return_inverse=True)
    count = np.bincount(inverse)
    ux = np.bincount(inverse, x) / count
    spline = make_smoothing_spline(ux, np.bincount(inverse, disp) / count, w=count.astype(float))(grid)
    order = np.argsort(x)
    run = np.convolve(pi[order], np.ones(200), mode="same") / 200
    peak = argrelmax(run, order=200)[0]
    start = x[order][peak[-1]] if len(peak) else x.min()
    (a, x0), _ = curve_fit(lambda v, a, x0: expit(-a * (v - x0)), x[x > start], pi[x > start],
                           p0=[1, 1], bounds=([0, -np.inf], [np.inf, np.inf]))
    out = {}
    for name, y in (("spline", spline), ("kernel", smooth)):
        y = np.maximum(y, np.percentile(disp, 5))
        out[name] = dict(mu=10 ** grid, phi=(10 ** y - 1) / 10 ** grid, pi=expit(-a * (grid - x0)), a=a, x0=x0,
                         n=int(ok.sum()), tried=len(ok))
    return out


def curve_table(curves, at=(1, 10, 100, 1000)):
    """phi and pi of a set of curves at a few NB means."""
    i = [min(np.searchsorted(curves["mu"], m), len(curves["mu"]) - 1) for m in at]
    return {f"mean {m}": (round(float(curves["phi"][k]), 2), round(float(curves["pi"][k]), 2)) for m, k in zip(at, i)}


def saturation(matrix):
    """Over the pairs of a d' matrix of pairwise(): number of pairs, those with an AUC of exactly 1 (d'
    set by the number of cells), and the medians of the AUC and of the d' without a ceiling."""
    up = np.triu_indices(len(matrix), 1)
    auc, par = matrix.attrs["auc"][up], matrix.attrs["parametric"][up]
    return dict(pairs=len(auc), auc_1=int((auc == 1).sum()), auc_median=round(float(np.median(auc)), 4),
                auc_min=round(float(auc.min()), 3), parametric_median=round(float(np.median(par)), 2),
                parametric_mean=round(float(par.mean()), 2))


def zinb_dprime(data, labels, types, curves, folds=5, reg_num=1.0, reg_den=1.0, seed=0):
    """zinb_dprime_fit_phi in dprime.py: each gene's mean looks up mu, phi and pi on the curves."""
    observed = (1 - curves["pi"]) * curves["mu"]

    def estimate(x):
        m = (reg_num + x.sum(axis=0)) / (reg_den + len(x))
        i = np.minimum(np.searchsorted(observed, m), len(observed) - 1)
        r = 1 / curves["phi"][i]
        return curves["mu"][i] / (r + curves["mu"][i]), curves["pi"][i], r

    def llr(x, one, two):
        (p1, w1, r1), (p2, w2, r2) = one, two
        zero = (np.log(w1 + (1 - w1) * np.exp(r1 * np.log1p(-p1)))
                - np.log(w2 + (1 - w2) * np.exp(r2 * np.log1p(-p2))))
        pos = (gammaln(x + r1) - gammaln(x + r2) - (gammaln(r1) - gammaln(r2))
               + x * (np.log(p1) - np.log(p2)) + r1 * np.log1p(-p1) - r2 * np.log1p(-p2)
               + np.log1p(-w1) - np.log1p(-w2))
        return np.where(x == 0, zero, pos).sum(axis=1)
    return pairwise(data, labels, types, estimate, llr, folds, seed)
