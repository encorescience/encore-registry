"""Load the Baden et al. (2016) retinal ganglion cell dataset (DRYAD:d9v38, version 615) and measure it.

The dataset is one MATLAB file. Dryad needs a token to download, so the registry stages the pinned version's files
(docs/archives/dryad.md) and this module reads them there, in place, one set of variables at a time.

Where each parameter comes from is said at its definition: "criterion" is the claim's criterion in
claims/baden-2016.yaml, "Methods" and "legend" are the paper's text, "plotStamp.m" is the plotting code the paper
links, "README" is the dataset's own description, "data" is a value found by matching a stored variable, and
"assumption" is a choice the paper leaves open.
"""
import hashlib
import os
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")   # many small fits: one linear-algebra thread per process

import numpy as np
import scipy.io
from scipy import stats
from sklearn.linear_model import lars_path_gram

DATASET, VERSION = "d9v38", "615"
# The staging directory of docs/archives/dryad.md, "Staged, not streamed": the only place the file can be read.
STAGED = Path("/tmp") / "dryad" / DATASET / VERSION
MAT = "BadenEtAl_RGCs_2016_v1.mat"
MD5 = {MAT: "2d7cc7e901149e04812a4b049cd6a9f3",
       "README_for_BadenEtAl_RGCs_2016_v1.pdf": "47402f04a1bd9b8f3fff6459327ef35a"}   # Dryad's file list

DS_GROUPS = [2, 6, 12, 13, 16, 25, 26, 29]      # Results, Direction and orientation selectivity, paragraph 1
CHIRP_EVENTS = [2, 5, 8, 10, 18, 20, 28, 30, 31.5]   # plotStamp.m, seconds
BAR_EVENTS = [1, 2]                                  # plotStamp.m, seconds
COLOUR_EVENTS = [1, 4, 7, 10]                        # plotStamp.m, seconds
FIELD_UM = 110.0                                     # Results, Reliably recording, paragraph 1
ALPHA = 0.05                                         # Methods, Clustering ("P < 0.05")


def seed(claim, k=0):
    """Seed of the k-th generator for a claim (docs/protocol.md, Author, step 3)."""
    return zlib.crc32(f"baden-2016/{claim}".encode()) + k


def digest(name):
    h = hashlib.md5()
    with open(STAGED / name, "rb") as f:
        for block in iter(lambda: f.read(1 << 24), b""):
            h.update(block)
    return h.hexdigest()


def readme_lines():
    """The lines of text of the dataset's README, a PDF."""
    from pypdf import PdfReader
    return [x.strip() for page in PdfReader(STAGED / "README_for_BadenEtAl_RGCs_2016_v1.pdf").pages for x in page.extract_text().splitlines()]


def variables():
    """(name, shape, class) of every variable in the file, without reading the data."""
    return scipy.io.whosmat(str(STAGED / MAT))


def load(*names):
    """The named variables; a cells x 1 column comes back as a vector."""
    d = scipy.io.loadmat(str(STAGED / MAT), variable_names=list(names))
    return {n: (d[n].ravel() if d[n].ndim == 2 and 1 in d[n].shape else d[n]) for n in names}


PER_CELL = ["cluster_idx", "group_idx", "sel_idx", "cell_id", "cell_area", "cell_dsi", "cell_osi", "cell_dp", "cell_op",
            "cell_oo_idx", "cell_ff_idx", "chirp_qi", "bar_qi", "color_qi", "rf_qi", "rf_size", "rf_gauss_mean",
            "rf_gauss_std", "immuno_gad", "immuno_chat", "immuno_smi", "immuno_melanopsin", "genetics_pv",
            "genetics_pcp"]
TRACES = ["chirp_avg", "chirp_time", "bar_tc", "bar_time", "color_avg", "color_time", "rf_tc", "rf_time"]


def load_cells():
    """Per-cell tables and mean traces, with the parts of cell_id named (README: year, month, day, experiment number,
    global scan number, scan number, cell number)."""
    d = load(*PER_CELL, *TRACES)
    d["cell_id"] = d["cell_id"].astype(int)
    d["retina"], d["field"], d["cell"] = d["cell_id"][:, 3], d["cell_id"][:, 4], d["cell_id"][:, 6]
    d["g"], d["c"] = d["group_idx"].astype(int), d["cluster_idx"].astype(int)
    d["sel"] = d["sel_idx"].astype(bool)
    d["ds"], d["os"] = d["cell_dp"] < ALPHA, d["cell_op"] < ALPHA   # plotStamp.m
    d["rgc"] = (d["g"] >= 1) & (d["g"] <= 32)                       # plotStamp.m: groups above 32 are ACs
    d["dac"] = d["g"] > 32
    d["gad"] = (d["immuno_gad"] - 0.5) * 4   # stored 0..1 (README) to the Methods' -2 (absent) .. 2 (present)
    return d


# --- direction and orientation tuning -------------------------------------------------------------------------------

def quality(x):
    """Methods, Response quality index: x is time x repeats (x cells); Var_t[mean_r] / mean_r[Var_t]."""
    return np.nanvar(np.nanmean(x, 1), axis=0, ddof=1) / np.nanmean(np.nanvar(x, axis=0, ddof=1), axis=0)


def tuning(trials, ref):
    """First direction component of the SVD of the 32 x 8 median response (Methods, Direction and orientation
    selectivity), signed so that its time course follows `ref`. trials: 32 x 8 x repeats."""
    u, _, vt = np.linalg.svd(np.median(trials, 2), full_matrices=False)
    return vt[0] * (np.sign(u[:, 0] @ ref) or 1)


def permutation_p(trials, ref, rng, n=1000):
    """p for direction and orientation tuning: trial labels permuted 1,000 times (Methods). The time course is held at
    the stored one, so each trial gives one projection."""
    a = np.arange(8) * np.pi / 4
    pr = (ref / np.linalg.norm(ref)) @ trials.reshape(32, -1)
    n_rep = trials.shape[2]
    perm = np.array([rng.permutation(len(pr)) for _ in range(n)])
    out = []
    for k in (1, 2):
        e = np.exp(1j * k * a)
        out.append((np.abs(pr[perm].reshape(n, 8, n_rep).mean(2) @ e) >= abs(pr.reshape(8, n_rep).mean(1) @ e)).mean())
    return out


# --- features and clustering ------------------------------------------------------------------------------------------

def spca(x, k_max, nonzero, ridge=np.inf, per_bin=False, max_steps=300, tol=1e-9):
    """Sparse PCA as in SpaSM's spca.m (sequential; loadings with a fixed number of non-zero bins).

    ridge: the L2 term, which the paper does not give. inf is soft thresholding, the value the authors' later code
    passes (ret2p-matlab, +ret2p/FeatBasis.m). per_bin: scale every time bin to unit variance first, as that code
    does; the default only centres the bins (assumption, tested in the notebook against the Fig. E10 legend)."""
    x = x - x.mean(0)
    x = x / np.linalg.norm(x, axis=0) if per_bin else x / np.sqrt((x ** 2).sum(0).mean())
    gram = x.T @ x
    p = len(gram)
    a = np.linalg.eigh(gram)[1][:, ::-1][:, :k_max].copy()
    b = np.zeros((p, k_max))
    for k in range(k_max):
        for _ in range(max_steps):
            old, c = b[:, k].copy(), gram @ a[:, k]
            if np.isinf(ridge):
                new = np.sign(c) * np.maximum(0, np.abs(c) - np.sort(np.abs(c))[::-1][nonzero])
            else:
                coef = lars_path_gram(Xy=c, Gram=gram + ridge * np.eye(p), n_samples=len(x), method="lasso",
                                      max_iter=nonzero * 4)[2]
                n = (np.abs(coef) > 0).sum(0)
                j = np.where(n <= nonzero)[0]
                new = coef[:, j[n[j] == n[j].max()][-1]]
            b[:, k] = new = new / (np.linalg.norm(new) or 1)
            t = gram @ new
            t = t - a[:, :k] @ (a[:, :k].T @ t)
            a[:, k] = t / np.linalg.norm(t)
            if ((old - new) ** 2).sum() < tol:
                break
    b = b * np.where(b.sum(0) < 0, -1, 1)   # sign: a larger response gives a larger feature
    return x @ b, b


def features(d, mask, ridge=np.inf, per_bin=False):
    """The 40 features of Methods, Feature extraction, for the cells in mask, standardised. Also the chirp loadings."""
    bar = d["bar_tc"][:, mask].T
    parts, chirp = [], None
    for x, k, nz in ((d["chirp_avg"][:, mask].T, 20, 10), (d["color_avg"][:, mask].T, 6, 10), (bar, 8, 5),
                     (np.gradient(bar, axis=1), 4, 6)):
        f, b = spca(x, k, nz, ridge, per_bin)
        chirp = b if chirp is None else chirp
        parts.append(f)
    r = d["rf_tc"][:, mask].T
    r = r - r.mean(0)
    parts.append(r @ np.linalg.svd(r, full_matrices=False)[2][:2].T)
    f = np.hstack(parts)
    return (f - f.mean(0)) / f.std(0, ddof=1), chirp


def em(x, c, rng, max_iter=100, tol=1e-6, reg=1e-5):
    """Diagonal Gaussian mixture by EM (Methods, Clustering: 1e-5 added to the diagonal). Start, tolerance and
    iteration limit are the defaults of Matlab's gmdistribution.fit, which the Methods name: c random cells as means,
    the data's variance, equal weights, 1e-6, 100."""
    n, dim = x.shape
    xx = np.hstack([x * x, x])   # squares and values side by side: one matrix product per step
    mu, var, w = x[rng.choice(n, c, replace=False)], np.tile(x.var(0, ddof=1) + reg, (c, 1)), np.full(c, 1 / c)
    old = np.inf
    for _ in range(max_iter):
        iv = 1 / var
        r = xx @ np.hstack([-0.5 * iv, mu * iv]).T
        r += np.log(w) - 0.5 * ((mu * mu * iv).sum(1) + np.log(var).sum(1) + dim * np.log(2 * np.pi))
        top = r.max(1, keepdims=True)
        np.exp(np.subtract(r, top, out=r), out=r)
        tot = r.sum(1)
        ll = (top[:, 0] + np.log(tot)).sum()
        if abs(ll - old) < tol * abs(ll):
            break
        old = ll
        r /= tot[:, None]
        nk = r.sum(0) + 1e-300
        w = np.maximum(nk / n, 1e-300)
        s = r.T @ xx
        mu = s[:, dim:] / nk[:, None]
        var = np.maximum(s[:, :dim] / nk[:, None] - mu * mu, 0) + reg
    return ll, mu, var, w


def best_fit(x, c, s, restarts=20):
    """The largest likelihood of 20 restarts (Methods, Clustering)."""
    return max((em(x, c, np.random.default_rng([s, c, i])) for i in range(restarts)), key=lambda f: f[0])


def posterior_labels(x, fit):
    _, mu, var, w = fit
    iv = 1 / var
    return (-0.5 * ((x * x) @ iv.T - 2 * x @ (mu * iv).T + (mu * mu * iv).sum(1) + np.log(var).sum(1))
            + np.log(w)).argmax(1)


def bic(ll, c, n, dim=40):
    return -2 * ll + ((2 * dim + 1) * c - 1) * np.log(n)   # Methods: M = 81 C - 1 for 40 features


def _bic_job(job):
    x, c, s = job
    return bic(best_fit(x, c, s)[0], c, len(x), x.shape[1])


def _fit_job(job):
    x, c, s = job
    return best_fit(x, c, s)


def _surrogate_job(job):
    """Median over clusters of the correlation with the best match among the original cluster means."""
    x, c, original, s = job
    keep = np.random.default_rng([s, 0]).choice(len(x), int(round(0.9 * len(x))), replace=False)
    return float(np.median(best_match(best_fit(x[keep], c, s + 1)[1], original)))


def best_match(means, reference):
    k = len(means)
    return np.corrcoef(means, reference)[:k, k:].max(1)


def pool(function, jobs, workers=4):
    with ProcessPoolExecutor(workers) as p:
        return list(p.map(function, jobs))


def bic_curve(x, counts, s):
    order = np.argsort(counts)[::-1]   # largest first, so the four processes finish together
    out = np.empty(len(counts))
    out[order] = pool(_bic_job, [(x, int(counts[i]), s) for i in order])
    return out


def last_strong(counts, b):
    """Reading (b) of the optimum: the smallest number for which no larger one has 2 x (drop in BIC) above 6."""
    for i in range(len(b)):
        if i == len(b) - 1 or 2 * (b[i] - b[i + 1:].min()) <= 6:
            return int(counts[i])


# --- positions ----------------------------------------------------------------------------------------------------------

def roi_table(d, rois):
    """Per cell: pixel count of the ROI labelled with its cell number, of the ROI of the same rank, and its centroid.

    In most fields the label in `rois` is the cell number and the pixel count matches cell_area; in some it is not.
    In each field the centroid uses the label or the rank, whichever gives more cells an ROI of their area. A cell
    whose ROI still has another area gets no position, and neither does a field where fewer than half its cells match."""
    px = np.median(d["cell_area"][d["field"] == 100] / np.maximum(1, [
        (rois[:, :, 99] == n).sum() for n in d["cell"][d["field"] == 100]]))
    n = len(d["cell"])
    by_label, by_rank, centre = np.zeros(n), np.full(n, np.nan), np.full((n, 2), np.nan)
    for f in np.unique(d["field"]):
        r, idx = rois[:, :, f - 1].astype(int), np.where(d["field"] == f)[0]
        labels = np.unique(r[r > 0])
        by_label[idx] = [(r == k).sum() for k in d["cell"][idx]]
        for i, k in zip(idx, labels):
            by_rank[i] = (r == k).sum()
        area = d["cell_area"][idx] / px
        ok_label, ok_rank = np.abs(by_label[idx] - area) < 0.5, np.abs(by_rank[idx] - area) < 0.5
        use_label = ok_label.sum() >= ok_rank.sum()
        ok = ok_label if use_label else ok_rank
        if ok.mean() < 0.5:
            continue
        for i, k, fits in zip(idx, d["cell"][idx] if use_label else labels, ok):
            if fits:
                y, x = np.where(r == k)
                centre[i] = y.mean(), x.mean()
    return by_label, by_rank, (centre - 31.5) * FIELD_UM / 64, px


def montage(d, centre, min_cells=5):
    """Soma positions across a retina's fields. The file gives no field positions (`offsets` is empty), so each field
    is placed by the median offset between its cells' receptive field centres (fit quality above 0.5) and somata."""
    pos = np.full(centre.shape, np.nan)
    for f in np.unique(d["field"]):
        m = d["field"] == f
        h = m & (d["rf_qi"] > 0.5) & np.isfinite(centre[:, 0])
        if h.sum() >= min_cells:
            pos[m] = centre[m] + np.median(d["rf_gauss_mean"][h] - centre[h], 0)
    return pos


def nearest(pos, retina, lab, a, b):
    """Distance from each cell of type a to the nearest cell of type b in the same retina."""
    out = []
    for e in np.unique(retina):
        m = retina == e
        p, q = pos[m & (lab == a)], pos[m & (lab == b)]
        if len(p) == 0 or len(q) == 0 or (a == b and len(p) < 2):
            continue
        dist = np.linalg.norm(p[:, None] - q[None], axis=2)
        if a == b:
            np.fill_diagonal(dist, np.inf)
        out.append(dist.min(1))
    return np.concatenate(out) if out else np.array([])


def permute_within(lab, blocks, rng):
    """Labels shuffled among the cells of the same field, so each field keeps its cells and its group counts."""
    out = lab.copy()
    for f in np.unique(blocks):
        i = np.where(blocks == f)[0]
        out[i] = lab[rng.permutation(i)]
    return out


# --- statistics -----------------------------------------------------------------------------------------------------------

def cramers_v(a, b):
    """Chi-squared of the a x b count table and Cramer's V."""
    t = np.zeros((a.max() + 1, b.max() + 1))
    np.add.at(t, (a, b), 1)
    e = t.sum(1, keepdims=True) * t.sum(0) / t.sum()
    x2 = ((t - e) ** 2 / e).sum()
    return x2, np.sqrt(x2 / t.sum() / (min(t.shape) - 1))


def lr_test(k1, n1, k2, n2):
    """Likelihood-ratio p of the logistic regression of a binary outcome on two cell types (the criterion's test when a
    group is all positive or all negative)."""
    def ll(k, n):
        return sum(x * np.log(x / n) for x in (k, n - k) if x > 0)
    return float(stats.chi2.sf(2 * (ll(k1, n1) + ll(k2, n2) - ll(k1 + k2, n1 + n2)), 1))


def boot_share(x, rng, n=1000):
    """95% bootstrap interval of a share, 1,000 samples (Methods, Identification of alpha-RGCs)."""
    x = np.asarray(x, float)
    return np.percentile(rng.choice(x, (n, len(x))).mean(1), [2.5, 97.5])


def pair_concentration(angle, retina, k=1):
    """Mean cosine between preferred angles of pairs of cells in the same retina: 1 when all agree, 0 when spread. It
    does not change when a retina is rotated, so it needs no retinal orientation."""
    num = den = 0.0
    for e in np.unique(retina):
        z = np.exp(1j * k * angle[retina == e])
        num += abs(z.sum()) ** 2 - len(z)
        den += len(z) * (len(z) - 1)
    return num / den if den else np.nan


def close_pairs(pos, retina, field, lab, pairs, rng, n=200):
    """For each (a, b): median nearest distance, and its null from labels shuffled within fields. p is the share of
    shuffles with a median at least as large, small when cells are spaced more regularly than chance."""
    real = {p: np.median(nearest(pos, retina, lab, *p)) for p in pairs}
    null = {p: [] for p in pairs}
    for _ in range(n):
        shuffled = permute_within(lab, field, rng)
        for p in pairs:
            x = nearest(pos, retina, shuffled, *p)
            null[p].append(np.median(x) if len(x) else np.nan)
    return {p: (float(real[p]), np.nanpercentile(null[p], [2.5, 50, 97.5]),
                float((1 + np.sum(np.array(null[p]) >= real[p])) / (n + 1))) for p in pairs}


def simulated_mosaic(pos, retina, share, wrong, rng):
    """Labels of a regular type that makes up `share` of the cells: in each retina the cells nearest to the nodes of a
    jittered hexagonal lattice, of which a fraction `wrong` is moved to random cells. For the power of close_pairs."""
    lab = np.zeros(len(pos), int)
    for e in np.unique(retina):
        i = np.where(retina == e)[0]
        p = pos[i]
        lo, hi = p.min(0), p.max(0)
        if len(i) < 20:
            continue
        area = len(np.unique(np.round(p / FIELD_UM), axis=0)) * FIELD_UM ** 2
        step = np.sqrt(2 / np.sqrt(3) * area / max(share * len(i), 1))
        n = int(np.ptp(p, axis=0).max() / step) + 3
        gx, gy = np.meshgrid(np.arange(-1, n), np.arange(-1, int(n / 0.86) + 2))
        nodes = np.c_[(gx + 0.5 * (gy % 2)).ravel(), (gy * np.sqrt(3) / 2).ravel()] * step
        nodes = nodes + lo + rng.uniform(-step, 0, 2) + rng.normal(0, 0.1 * step, nodes.shape)
        dist = np.linalg.norm(nodes[:, None] - p[None], axis=2)
        hit = np.unique(dist.argmin(1)[dist.min(1) < 15])
        swap = rng.random(len(hit)) < wrong
        chosen = np.where(swap, rng.integers(0, len(i), len(hit)), hit)
        lab[i[chosen]] = 1
    return lab
