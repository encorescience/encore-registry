"""Tables, authors' processed series, features, model and tests for Spisak et al. (2020).

Where each parameter comes from is said beside it. "criterion" is the criterion of the claim in
claims/spisak-2020.yaml, "Methods" the paper's Methods, "code" the paper's repository, spisakt/RPN-signature at
commit e000e38 (the claims file names it).
"""

import io
import re
import time
import urllib.request
import warnings
import zlib

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy import stats
from sklearn.decomposition import PCA
from sklearn.feature_selection import SelectKBest, f_regression
from sklearn.linear_model import ElasticNet
from sklearn.metrics import explained_variance_score
from sklearn.model_selection import LeaveOneOut
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import RobustScaler, StandardScaler

COMMIT = "e000e38214479527674c23ed43be8b067bee8023"
REPO = f"https://raw.githubusercontent.com/spisakt/RPN-signature/{COMMIT}/"

FD_LIMIT = 0.15  # mm, mean FD and scrubbing (Methods, fMRI preprocessing)
SCRUB_LIMIT = 30.0  # % of frames (same)
# normative 95% ranges used in connectivity.py (criterion of study1-motion-exclusions)
NORMS = {"CPT": (0, 27.21), "HPT": (36.33, 49.88), "MPT_log_geom": (2.48, 6.35)}
K_GRID = list(range(10, 201, 5))  # Methods, Predictive model training and validation
L1_GRID = [0.1, 0.5, 0.7, 0.9, 0.95, 0.99, 0.999]
ALPHA_GRID = [0.001, 0.005, 0.01, 0.05, 0.1, 0.5]
PAPER_PARAMS = dict(k=25, l1_ratio=0.999, alpha=0.005)


def seed(claim, add=0):
    """The seed the protocol gives a claim."""
    return zlib.crc32(f"spisak-2020/{claim}".encode()) + add


SEED_STEPS = (0, 1000, 2000, 3000, 4000)


def fetch(url, tries=5):
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))


def repo_csv(path, **kw):
    return pd.read_csv(io.BytesIO(fetch(REPO + path)), **kw)


# ------------------------------------------------------------------ tables of the authors' repository

def file_lists():
    """The series and FD files of each study, in the order of its table (PAINTeR/global_vars.py)."""
    text = fetch(REPO + "PAINTeR/global_vars.py").decode()
    out = {}
    for study in ("bochum", "essen", "szeged"):
        lines = [l for l in text.splitlines() if not l.strip().startswith("#")]
        paths = re.findall(rf"data/{study}-sample/[\w/+.-]+", "\n".join(lines))
        out[study] = dict(ts=[p for p in paths if "/regional_timeseries/" in p],
                          fd=[p for p in paths if "/framewise_displacement/" in p])
    return out


def load_table(study):
    """The behavioural table of a study; thresholds of Studies 2 and 3 as in scripts/process_tables.py."""
    t = repo_csv(f"data/{study}-sample/{study}_sample.csv", na_values=["NaN", "NA"])
    if study == "bochum":
        return t
    t["BMI"] = t["weight"] / (t["height"] / 100) ** 2

    def cols(name, runs, ends=("",)):
        return t[[f"qst_{name}_{i}{e}" for i in runs for e in ends]].to_numpy(float)

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        # CPT and HPT are the means of measurements 2 to 6 (Methods, Measures, QST)
        cpt = cols("cpt", range(2, 7))
        t["CPT"] = np.nanmean(cpt, axis=1)
        t["CPT_code"] = np.nanmean(np.where(cpt < 0, -0.1, cpt), axis=1)  # code: negative readings to -0.1
        t["HPT"] = cols("hpt", range(2, 7)).mean(axis=1)
        # MPT is the log of the geometric mean of five ascending and descending runs (Methods); code uses 2 to 5
        ends = ("_pain", "_no_pain")
        t["MPT_log_geom"] = np.log(cols("mpt", range(1, 6), ends)).mean(axis=1)
        t["MPT_log_geom_code"] = np.log(cols("mpt", range(2, 6), ends)).mean(axis=1)
        ends = ("_felt", "_not_felt")
        t["MDT_log_geom"] = np.log(cols("mdt", range(2, 6), ends)).mean(axis=1)  # code
        t["CDT_log_mean"] = np.log(cols("cdt", range(2, 7)).mean(axis=1))
        t["WDT_log_mean"] = np.log(cols("wdt", range(2, 7)).mean(axis=1))
    return t


def norm_of(table):
    """Mean and population SD of Study 1's thresholds, over everyone in its table (criterion)."""
    return {c: (np.nanmean(table[c]), np.nanstd(table[c])) for c in ("HPT", "CPT", "MPT_log_geom")}


def score(table, norm, code_choice=False):
    """Composite pain sensitivity, the mean of the z-scores of -HPT, CPT and -MPT (Methods).

    Two Study 1 participants (34 and 35) have no HPT; their score is the mean of the other two z-scores, as in the
    authors' own score column (mean_QST_pain_sensitivity)."""
    sfx = "_code" if code_choice and "CPT_code" in table else ""
    z = lambda c, name: (table[c] - norm[name][0]) / norm[name][1]
    parts = [-z("HPT", "HPT"), z("CPT" + sfx, "CPT"), -z("MPT_log_geom" + sfx, "MPT_log_geom")]
    return pd.concat(parts, axis=1).mean(axis=1)


def fd_measures(fds, series=None):
    """Mean, median and maximum FD and the percentage of frames above 0.15 mm.

    With `series`, the percentage is the share of FD frames absent from the scrubbed series, as load_timeseries
    in connectivity.py counts it. The two differ only for Study 3, whose deposited series are already shorter
    than their FD."""
    t = pd.DataFrame([dict(meanFD=f.mean(), medianFD=np.median(f), maxFD=f.max(),
                           perc_scrubbed=100 * (f > FD_LIMIT).mean()) for f in fds])
    if series is not None:
        t["perc_scrubbed"] = [100 - 100 * len(drop_frames(s, f)) / len(f) for s, f in zip(series, fds)]
    return t


def drop_frames(series, fd):
    """Drop the frames with FD above 0.15 mm, by position (scrub in connectivity.py).

    The old numpy the authors used ignored positions beyond the end of a shorter series, and so does this."""
    out = np.flatnonzero(fd > FD_LIMIT)
    return np.delete(series, out[out < len(series)], axis=0)


def exclusions(table, code_choice=False):
    """Motion and pain-threshold exclusions (Methods). Returns motion, thresholds and already-excluded flags."""
    motion = (table.meanFD > FD_LIMIT) | (table.perc_scrubbed > SCRUB_LIMIT)
    n = 0
    for c, (lo, hi) in NORMS.items():
        c = c + "_code" if code_choice and c + "_code" in table else c
        n = n + ((table[c] < lo) | (table[c] > hi)).astype(int)
    return motion.to_numpy(), (n >= 2).to_numpy(), (table.Excluded.astype(float) >= 1).to_numpy()


def authors_series(paths):
    """Regional series and FD of the authors' own preprocessing; the FD of frame 1 is 0 (connectivity.py)."""
    def one(ts, fd):
        x = pd.read_csv(io.BytesIO(fetch(REPO + ts)), sep="\t").to_numpy(float)
        f = pd.read_csv(io.BytesIO(fetch(REPO + fd)), sep="\t").to_numpy(float).ravel()
        return x, np.r_[0, f]
    got = Parallel(n_jobs=16, prefer="threads")(delayed(one)(a, b) for a, b in zip(paths["ts"], paths["fd"]))
    return [g[0] for g in got], [g[1] for g in got]


# ------------------------------------------------------------------ features and model

def regions():
    """The 123 signals in the authors' column order: the mean grey matter, then MIST parcels by module."""
    order = repo_csv("data/atlas_relabeled.tsv", sep="\t")[["index", "labels", "modules"]]
    names = repo_csv("data/atlas/MIST/Parcel_Information/MIST_122.csv", sep=";").set_index("roi")["name"]
    r = pd.DataFrame(dict(mist=np.r_[0, order["index"]], label=["mean_GM"] + order["labels"].tolist(),
                          module=["mean_GM"] + order["modules"].tolist()))
    r["name"] = ["mean grey-matter signal"] + [names[i] for i in order["index"]]
    return r


# sym_matrix_to_vec(discard_diagonal=True) reads the lower triangle row by row
PAIRS = np.tril_indices(123, k=-1)


def features(series, fds, scrub=True):
    """Partial correlations of the scrubbed, z-scored series (nilearn defaults, connectivity.py)."""
    from nilearn.connectome import ConnectivityMeasure

    x = [StandardScaler().fit_transform(drop_frames(s, f) if scrub else s) for s, f in zip(series, fds)]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return ConnectivityMeasure(kind="partial correlation", vectorize=True, discard_diagonal=True,
                                   standardize=False).fit_transform(x)


class Scaler(RobustScaler):
    """RobustScaler with its median and quartiles taken over all columns at once, 20 times faster here."""

    def fit(self, X, y=None):
        self._validate_params()
        self.center_ = np.median(X, axis=0)
        lo, hi = np.percentile(X, self.quantile_range, axis=0)
        self.scale_ = np.where(hi - lo < 10 * np.finfo(float).eps, 1.0, hi - lo)
        self.n_features_in_ = X.shape[1]
        return self


def make_model(k, l1_ratio, alpha):
    """Robust scaling, the K best features, elastic net with max_iter 100000 (Methods; model.py)."""
    return Pipeline([("scaler", Scaler()), ("fsel", SelectKBest(f_regression, k=k)),
                     ("model", ElasticNet(alpha=alpha, l1_ratio=l1_ratio, max_iter=100000))])


def _fold(X, y, train, test, ks, l1s, alphas):
    sc = Scaler().fit(X[train])
    a, b = sc.transform(X[train]), sc.transform(X[test])
    f = np.nan_to_num(f_regression(a, y[train])[0], nan=-1)
    best = np.argsort(f, kind="mergesort")[::-1]
    out = np.empty((len(ks), len(l1s), len(alphas), len(test)))
    for i, k in enumerate(ks):
        keep = np.sort(best[:k])
        p, q = np.asfortranarray(a[:, keep]), b[:, keep]
        for j, l1 in enumerate(l1s):
            for m, al in enumerate(alphas):
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    out[i, j, m] = ElasticNet(alpha=al, l1_ratio=l1, max_iter=100000).fit(p, y[train]).predict(q)
    return out


def grid_predictions(X, y, ks=K_GRID, l1s=L1_GRID, alphas=ALPHA_GRID, n_jobs=4, subset=None):
    """Leave-one-out predictions at every grid point, array (K, ratio, alpha, participant).

    The same fits as GridSearchCV over the pipeline; scaling and the feature ranking are done once per fold."""
    idx = np.arange(len(y)) if subset is None else np.asarray(subset)
    X, y = X[idx], np.asarray(y)[idx]
    r = Parallel(n_jobs=n_jobs)(delayed(_fold)(X, y, tr, te, ks, l1s, alphas)
                                for tr, te in LeaveOneOut().split(X))
    return np.concatenate(r, axis=-1)


def best_of(pred, y, ks=K_GRID, l1s=L1_GRID, alphas=ALPHA_GRID):
    mse = ((pred - np.asarray(y)) ** 2).mean(axis=-1)
    i, j, m = np.unravel_index(np.argmin(mse), mse.shape)
    return dict(k=ks[i], l1_ratio=l1s[j], alpha=alphas[m]), mse[i, j, m], mse


def loo_predict(X, y, params):
    y = np.asarray(y)
    p = np.empty(len(y))
    for tr, te in LeaveOneOut().split(X):
        p[te] = make_model(**params).fit(X[tr], y[tr]).predict(X[te])
    return p


def performance(y, p, base=None):
    y, p = np.asarray(y), np.asarray(p)
    mse = ((y - p) ** 2).mean()
    base = y.mean() if base is None else base
    return dict(MSE=mse, EV=100 * (1 - mse / ((y - base) ** 2).mean()),
                EV_sklearn=100 * explained_variance_score(y, p), r=np.corrcoef(y, p)[0, 1], MAE=np.abs(y - p).mean())


def weights(model, regs):
    """The non-zero connections of a fitted model, largest absolute weight first."""
    keep = np.flatnonzero(model["fsel"].get_support())
    c = model["model"].coef_
    a, b = PAIRS[0][keep], PAIRS[1][keep]
    w = pd.DataFrame(dict(feature=keep, a=regs.mist.to_numpy()[a], b=regs.mist.to_numpy()[b],
                          label_a=regs.label.to_numpy()[a], label_b=regs.label.to_numpy()[b], weight=c))
    w = w[w.weight != 0]
    return w.reindex(w.weight.abs().sort_values(ascending=False).index).reset_index(drop=True)


def feature_of(a, b, regs):
    """The feature that joins two MIST regions (0 is the mean grey-matter signal)."""
    pos = {m: i for i, m in enumerate(regs.mist)}
    hi, lo = max(pos[a], pos[b]), min(pos[a], pos[b])
    return hi * (hi - 1) // 2 + lo


# ------------------------------------------------------------------ tests

NEG_MSE = lambda x, y: -((x - y) ** 2).mean(-1)
NEG_MAE = lambda x, y: -np.abs(x - y).mean(-1)


def corr(x, y):
    x, y = x - x.mean(-1, keepdims=True), y - y.mean(-1, keepdims=True)
    return (x * y).sum(-1) / np.sqrt((x**2).sum(-1) * (y**2).sum(-1))


def pooled_permutation(x, y, func, rounds=10000, seed=0):
    """mlxtend's permutation_test, method "approximate", vectorised: pool both samples, shuffle, split again.

    It draws from RandomState(seed) and counts shuffles at or above the observed value, as mlxtend 0.14 does; from
    0.21 on mlxtend adds 1 to the count and the rounds, so its p is never 0. The first form is the paper's (its
    note prints p = 0.0)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    rng, both = np.random.RandomState(seed), np.r_[x, y]
    m, ref, n = len(x), func(x, y), 0
    z = both.copy()
    draws = np.empty((rounds, len(both)))
    for i in range(rounds):
        rng.shuffle(z)
        draws[i] = z
    d = func(draws[:, :m], draws[:, m:])
    return float(((d > ref) | np.isclose(d, ref, rtol=1e-12, atol=0)).mean())


def pairing_permutation(x, y, func, rounds=10000, seed=0):
    """The variant that shuffles only which observed value goes with which prediction."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    rng = np.random.default_rng(seed)
    d = func(np.stack([rng.permutation(x) for _ in range(rounds)]), y)
    return float((d >= func(x, y)).mean())


def r2_permutation(v, p, rounds=10000, seed=0):
    """R2 of a linear model of the prediction on one variable, its permutation p and its parametric p."""
    v, p = np.asarray(v, float), np.asarray(p, float)
    ok = np.isfinite(v) & np.isfinite(p)
    v, p = v[ok], p[ok]
    if ok.sum() < 4 or np.std(v) == 0:
        return dict(n=int(ok.sum()), R2=np.nan, p_perm=np.nan, p_param=np.nan)
    rng = np.random.default_rng(seed)
    r2 = corr(v, p) ** 2
    d = corr(np.stack([rng.permutation(p) for _ in range(rounds)]), v[None]) ** 2
    return dict(n=int(ok.sum()), R2=r2, p_perm=(d >= r2 - 1e-12).mean(), p_param=stats.pearsonr(v, p)[1])


# ------------------------------------------------------------------ fast features for the simulations

def ledoit_wolf_partial(x):
    """Partial correlations of one participant's z-scored signals (frames, signals), the vector `features` gives.

    The same estimator as nilearn's default (Ledoit-Wolf covariance), written out because the simulations of
    Supplementary Note 2 need it tens of thousands of times."""
    from scipy.linalg import lapack

    n, p = x.shape
    x = x - x.mean(0)
    s = x.T @ x / n
    mu = np.trace(s) / p
    d2 = (s**2).sum() / p - mu**2
    b2 = ((x**2).sum(1) ** 2).sum() / n / n / p - (s**2).sum() / n / p
    k = min(max(b2, 0), d2) / d2 if d2 > 0 else 0
    s = (1 - k) * s
    s.flat[:: p + 1] += k * mu
    c, _ = lapack.dpotrf(s, lower=1)
    inv, _ = lapack.dpotri(c, lower=1)
    d = np.sqrt(np.diag(inv))
    return -inv[PAIRS] / (d[PAIRS[0]] * d[PAIRS[1]])


def zscore(x):
    sd = x.std(0)
    return (x - x.mean(0)) / np.where(sd > 1e-12 * np.abs(x).max(initial=1), sd, 1)


def omega_total(c):
    """McDonald's omega total of three variables from a one-factor least-squares fit, communalities at most 1.

    In place of omega() of the R package psych, which is not run here. Variables are first turned to one direction,
    as psych does."""
    from scipy.optimize import minimize

    s = np.sign(np.linalg.eigh(c)[1][:, -1])
    c = c * np.outer(s, s)
    off = ~np.eye(len(c), dtype=bool)
    fits = [minimize(lambda l: ((np.outer(l, l) - c)[off] ** 2).sum(), np.array(v), bounds=[(-1, 1)] * 3, tol=1e-12)
            for v in ([0.5] * 3, [0.9, 0.5, 0.2], [0.5, 0.9, 0.2])]
    l = min(fits, key=lambda f: f.fun).x
    return 1 - (1 - l**2).sum() / c.sum(), l


def linear_form(model):
    """A fitted pipeline as features, weights and offset on the raw features."""
    keep = np.flatnonzero(model["fsel"].get_support())
    c, sc = model["model"].coef_, model["scaler"]
    nz = c != 0
    f, w = keep[nz], c[nz] / sc.scale_[keep[nz]]
    return f, w, model["model"].intercept_ - (w * sc.center_[f]).sum()


def bootstrap_weights(X, y, model, n, seed):
    """Weights of the pre-selected features over bootstrap samples; scaling and elastic net refitted."""
    keep = np.flatnonzero(model["fsel"].get_support())
    x, m = X[:, keep], model["model"]
    rng = np.random.default_rng(seed)
    out = np.empty((n, len(keep)))
    for i in range(n):
        b = rng.integers(0, len(y), len(y))
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            out[i] = ElasticNet(alpha=m.alpha, l1_ratio=m.l1_ratio, max_iter=100000).fit(
                Scaler().fit_transform(x[b]), y[b]).coef_
    return out


def learning_curve(X, y, params, sizes, draws, seed):
    """Median over folds, then over draws, of the training and test squared error (model.py, learning_curve)."""
    rng = np.random.default_rng(seed)
    rows = []
    for n in sizes:
        tr, te = [], []
        for _ in range(draws):
            i = rng.permutation(len(y))[:n]
            a, b = [], []
            for f, g in LeaveOneOut().split(i):
                m = make_model(**params).fit(X[i[f]], y[i[f]])
                a.append(((m.predict(X[i[f]]) - y[i[f]]) ** 2).mean())
                b.append(((m.predict(X[i[g]]) - y[i[g]]) ** 2).mean())
            tr.append(np.median(a))
            te.append(np.median(b))
        rows.append((n, np.median(tr), np.median(te)))
    return pd.DataFrame(rows, columns=["n", "train", "test"])


def noisy_series_r(series, y, form, weight, reps, seed):
    """Correlation of predicted and observed scores with noise added to every regional series, per repetition."""
    f, w, b = form
    rng = np.random.default_rng(seed)
    out = np.empty(reps)
    for k in range(reps):
        p = [ledoit_wolf_partial(zscore(s + weight * rng.normal(s.mean(0), s.std(0), s.shape)))[f] @ w + b for s in series]
        out[k] = np.corrcoef(p, y)[0, 1]
    return out


def dropped_regions_r(series, y, form, nodes, count, reps, seed):
    """The same with `count` of the model's regions set to zero."""
    f, w, b = form
    rng = np.random.default_rng(seed)
    out = np.empty(reps)
    for k in range(reps):
        gone = rng.choice(nodes, count, replace=False)
        p = []
        for s in series:
            z = zscore(s)
            z[:, gone] = 0
            p.append(ledoit_wolf_partial(z)[f] @ w + b)
        out[k] = np.corrcoef(p, y)[0, 1] if np.std(p) > 1e-12 else np.nan
    return out


def noisy_features_r(x, y, form, levels, reps, seed):
    """Mean correlation with noise on the features, and on the prediction (the reference), at each weight.

    Supplementary Note 2, Step 1, as its code does it (criterion of suppfig14, reading b)."""
    f, w, b = form
    rng, x = np.random.RandomState(seed), x[:, f]
    mu, sd = x.mean(0), x.std(0)
    base = x @ w + b
    out, ref = np.empty((len(levels), reps)), np.empty((len(levels), reps))
    for i, lv in enumerate(levels):
        for k in range(reps):
            out[i, k] = np.corrcoef(y, (x + lv * rng.normal(mu, sd, x.shape)) @ w)[0, 1]
            ref[i, k] = np.corrcoef(y, base + lv * rng.normal(base.mean(), base.std(), len(base)))[0, 1]
    return out.mean(1), ref.mean(1)


def dropped_connections_r(x, y, form, seed, reps=50):
    """Mean correlation with 0 to 21 of the model's connections set to zero (criterion of suppfig15, reading b)."""
    f, w, b = form
    rng, x = np.random.RandomState(seed), x[:, f]
    out = np.full((22, reps), np.nan)
    for i in range(min(22, len(f) + 1)):
        for k in range(reps):
            u = w.copy()
            u[rng.choice(len(f), i, replace=False)] = 0
            if u.any():
                out[i, k] = np.corrcoef(y, x @ u)[0, 1]
    return np.nanmean(out, 1)


def last_above(v):
    """The largest number dropped up to which every mean is above 0.206."""
    bad = np.flatnonzero(~(v > 0.206))
    return int(bad[0] - 1) if len(bad) else len(v) - 1


def modality_bias(df, seed, n=1000):
    """Share of simulated scores that correlate less with each threshold than the prediction (Supplementary Note 1, Q4)."""
    rng = np.random.RandomState(seed)
    s, r = df.score.to_numpy(), np.corrcoef(df.score, df.prediction)[0, 1]
    e = rng.normal(size=(n, len(s)))
    c0 = s - s.mean()
    e = e - e.mean(1, keepdims=True)
    e = e - (e @ c0 / (c0 @ c0))[:, None] * c0
    sim = r * e.std(1, ddof=1)[:, None] * s + e * s.std(ddof=1) * np.sqrt(1 - r**2)
    out = {"r with composite": r}
    for k in ("HPT", "CPT", "MPT"):
        obs, null = np.corrcoef(df[k], df.prediction)[0, 1], corr(sim, df[k].to_numpy()[None])
        out[k] = ((null < obs) if k == "CPT" else (null > obs)).mean()
    return out


NOISE_LEVELS = np.linspace(0, 4, 10)  # criterion of suppfig14
LEARNING_SIZES = [20, 22, 24, 26, 28, 30, 32, 34, 35]  # criterion of fig2a


def scrubbed_others(studies):
    """Scrubbed series of the participants kept in Studies 2 and 3, one list."""
    return [drop_frames(studies[s]["ts"][i], studies[s]["fd"][i]) for s in ("essen", "szeged") for i in np.flatnonzero(studies[s]["kept"])]


# ------------------------------------------------------------------ the image-based claims for one set of features

KEY_NODES = {"PO/SII": [119], "posterior putamen": [25], "SI": [102, 116], "habenula": [36], "pgACC": [115],
             "anterior insula": [12], "dlPFC": [58, 105]}  # criterion of fig3-key-nodes
PAPER_FOUR = {(119, 25): 0.270, (75, 48): 0.245, (9, 28): -0.200, (62, 93): 0.150}  # Table 2
STUDY1_VARIABLES = {"median FD": "medianFD", "maximum FD": "maxFD", "% scrubbed": "perc_scrubbed", "age": "Age", "sex": "Male", "BMI": "BMI",
                    "days since menses": "day_menses", "alcohol": "alk_per_w", "education": "edu", "PCS": "pcs_catastrophizing", "PSQ": "psq",
                    "ADS-K": "ads_k", "STAI state": "anx_state", "STAI trait": "anx_trait", "CDT": "CDT_log_mean", "WDT": "WDT_log_mean",
                    "T50": "t50", "GABA": "GABA_mean", "GLX": "Glx_mean"}
NOTE_NORM = dict(HPT=(44.21297, 2.799718), CPT=(14.35385, 7.595601), MPT=(3.617695, 0.801178))  # printed in Supplementary Note 1


def share_of(model, x, features, w):
    """The three readings of the share of the predicted score that some connections explain (criterion)."""
    full = model.predict(x)
    a = np.column_stack([np.ones(len(x)), x[:, features]])
    left = full - a @ np.linalg.lstsq(a, full, rcond=None)[0]
    sel = {f: c for f, c in zip(np.flatnonzero(model["fsel"].get_support()), model["model"].coef_)}
    v = np.array([sel.get(f, 0.0) for f in features])
    part = model["scaler"].transform(x)[:, features] @ v
    return [1 - (left**2).sum() / ((full - full.mean()) ** 2).sum(),
            np.corrcoef(full, part)[0, 1] ** 2 if np.std(part) > 1e-12 else 0.0, np.abs(v).sum() / np.abs(model["model"].coef_).sum()]


def modality_targets(df):
    """Two-modality composites and single thresholds of the pooled participants (Supplementary Note 1)."""
    zz = {k: (df[k] - mu) / sd * (1 if k == "CPT" else -1) for k, (mu, sd) in NOTE_NORM.items()}
    return {"HPT and CPT": (zz["HPT"] + zz["CPT"]) / 2, "HPT and MPT": (zz["HPT"] + zz["MPT"]) / 2, "CPT and MPT": (zz["CPT"] + zz["MPT"]) / 2,
            "HPT": df.HPT, "CPT": df.CPT, "MPT": df.MPT}


def key_values(X, y, regs, table, others, grid=None):
    """The numbers that decide the claims on the images, for one set of Study 1 features.

    `table` is the Study 1 table of the same participants with the FD measures; `others` the pooled thresholds and
    features of Studies 2 and 3; `grid` the result of `grid_predictions(X, y)` if there is one. Permutation seed 0 or
    the claim's own, as in the main notebook."""
    at = lambda p: (K_GRID.index(p["k"]), L1_GRID.index(p["l1_ratio"]), ALPHA_GRID.index(p["alpha"]))
    out = {}
    grid = grid_predictions(X, y) if grid is None else grid
    best, _, mse = best_of(grid, y)
    p = grid[at(best)]
    d = performance(y, p)
    out["grid search"] = "K %d, %.3f, %.3f" % tuple(best.values())
    out["left-out MSE"], out["left-out EV"], out["left-out r"] = d["MSE"], d["EV"], d["r"]
    out["p of MSE"], out["p of r"] = pooled_permutation(y, p, NEG_MSE), pooled_permutation(y, p, corr)
    out["MSE at paper's values"] = mse[at(PAPER_PARAMS)]
    m = make_model(**PAPER_PARAMS).fit(X, y)
    w = weights(m, regs)
    nodes = set(w.a) | set(w.b)
    out["connections"], out["links per node"] = len(w), 2 * len(w) / len(nodes)
    out["links per node, without grey matter"] = (2 * len(w) - ((w.a == 0) | (w.b == 0)).sum()) / len(nodes - {0})
    weight = dict(zip(w.feature, w.weight))
    for a, b in PAPER_FOUR:
        out[f"weight {a}-{b}"] = weight.get(feature_of(a, b, regs), 0.0)
    out["the four are the strongest"] = "yes" if set(w.feature[:4]) == {feature_of(a, b, regs) for a, b in PAPER_FOUR} else "no"
    for k, v in zip("abc", share_of(m, X, w.feature.to_numpy()[:4], None)):
        out[f"own four, ({k})"] = v
    out["paper's four, (a)"] = share_of(m, X, [feature_of(a, b, regs) for a, b in PAPER_FOUR], None)[0]
    out["grey matter with L IPL"] = weight.get(feature_of(114, 0, regs), 0.0)
    out["other grey-matter connections"] = sum(1 for a, b in zip(w.a, w.b) if 0 in (a, b) and 114 not in (a, b))
    coef = m["model"].coef_
    bw = bootstrap_weights(X, y, m, 10000, seed("supp-table4-bootstrap-weights"))[:, coef != 0]
    out["bootstrap p < 0.05"] = sum((1 - (np.sign(v[v != 0]) == np.sign(c)).mean()) < 0.05 for v, c in zip(bw.T, coef[coef != 0]))
    out["key regions of 7"] = sum(any(i in nodes for i in v) for v in KEY_NODES.values())
    c = {n: r2_permutation(table[col], p, seed=seed("table1-study1-no-confounds")) for n, col in STUDY1_VARIABLES.items()}
    out["confounders"] = ", ".join(n for n, v in c.items() if v["p_perm"] < 0.05) or "none"
    out["R2 menses"], out["R2 GLX"] = c["days since menses"]["R2"], c["GLX"]["R2"]
    ext = {s: m.predict(o["X"]) for s, o in others.items()}
    for s, o in others.items():
        out["r in " + s] = np.corrcoef(ext[s], o["pool"].score)[0, 1]
    first = pd.DataFrame(dict(HPT=table.HPT, CPT=table.CPT, MPT=table.MPT_log_geom, score=table.score))
    df = pd.concat([first.assign(prediction=p)] + [o["pool"].assign(prediction=ext[s]) for s, o in others.items()]).dropna()
    for n, v in modality_targets(df).items():
        r = np.corrcoef(v, df.prediction)[0, 1]
        out[f"pooled r, {n}"] = r
        out[f"pooled p, {n}"] = pooled_permutation(v, df.prediction, lambda a, b: np.sign(r) * corr(a, b))
    return out


def more_values(X, y, series, fds, table, studies, grid):
    """The same for the learning curve, the absence of modality bias, noise and drop-out, which `key_values` leaves out.

    `series` and `fds` are those X was computed from. Seeds as in the main notebook's first run of each claim."""
    others, out = pooled_others(studies), {}
    best = best_of(grid, y)[0]
    left = grid[K_GRID.index(best["k"]), L1_GRID.index(best["l1_ratio"]), ALPHA_GRID.index(best["alpha"])]
    m = make_model(**PAPER_PARAMS).fit(X, y)
    form = linear_form(m)
    # modality bias (seed 1 in the criterion)
    first = pd.DataFrame(dict(HPT=table.HPT, CPT=table.CPT, MPT=table.MPT_log_geom, score=table.score, prediction=left))
    df = pd.concat([first] + [o["pool"].assign(prediction=m.predict(o["X"])) for o in others.values()]).dropna()
    for k, v in modality_bias(df, 1).items():
        out["bias, " + (k if k.startswith("r ") else "p of " + k)] = v
    # noise, drop-out and the learning curve
    ser = [drop_frames(s, f) for s, f in zip(series, fds)] + scrubbed_others(studies)
    x = np.vstack([X] + [o["X"] for o in others.values()])
    obs = np.concatenate([np.asarray(y)] + [o["pool"].score.to_numpy() for o in others.values()])
    nodes = np.unique(np.r_[PAIRS[0][form[0]], PAIRS[1][form[0]]])
    jobs = [delayed(learning_curve)(X, y, best, LEARNING_SIZES, 10, seed("fig2a-learning-curve"))]
    jobs += [delayed(noisy_series_r)(ser, obs, form, NOISE_LEVELS[i], 100, [0, i]) for i in range(1, 10)]
    jobs += [delayed(dropped_regions_r)(ser, obs, form, nodes, i, 50, [0, i]) for i in range(22)]
    got = Parallel(n_jobs=4)(jobs)
    c, gap = got[0], got[0].test - got[0].train
    out["test error at 20"], out["test error at 35"] = c.test.iloc[0], c.test.iloc[-1]
    out["gap at 20"], out["gap at 35"] = gap.iloc[0], gap.iloc[-1]
    features_, ref = noisy_features_r(x, obs, form, NOISE_LEVELS, 100, 0)
    out["noise, weights above reference, (a) series"] = int((np.array([g.mean() for g in got[1:10]]) > ref[1:]).sum())
    out["noise, weights above reference, (b) features"] = int((features_[1:] > ref[1:]).sum())
    for k, v in (("(a) regions", np.array([np.nanmean(g) for g in got[10:]])), ("(b) connections", dropped_connections_r(x, obs, form, 0))):
        out[f"drop-out, last above 0.206, {k}"], out[f"drop-out, r at 19, {k}"], out[f"drop-out, r at 0, {k}"] = last_above(v), v[19], v[0]
    return out


def more_outcomes(v):
    """The outcome each criterion gives for the numbers of `more_values`."""
    three = lambda full, part: "reproduced" if full else "partially_reproduced" if part else "not_reproduced"
    lower, smaller = v["test error at 35"] < v["test error at 20"], v["gap at 35"] < v["gap at 20"]
    above = max(v[f"noise, weights above reference, {k}"] for k in ("(a) series", "(b) features"))
    # "up to one within tolerance of 19" is up to 18 or more
    drop = any(v[f"drop-out, last above 0.206, {k}"] >= 18 and v[f"drop-out, r at 19, {k}"] < v[f"drop-out, r at 0, {k}"] for k in ("(a) regions", "(b) connections"))
    return {"fig2a-learning-curve": three(lower and smaller, lower or smaller),
            "suppfig13-no-modality-bias": three(all(v[f"bias, p of {k}"] >= 0.05 for k in ("HPT", "CPT", "MPT")), False),
            "suppfig14-robust-to-noise": three(above == 9, above >= 5), "suppfig15-robust-to-dropout": three(drop, False)}


def outcomes_of(v):
    """The outcome each criterion gives for the numbers of `key_values`."""
    near = lambda x, c, t: abs(x - c) <= t
    three = lambda full, part: "reproduced" if full else "partially_reproduced" if part else "not_reproduced"
    o = {}
    sig = v["p of MSE"] < 0.05 and v["p of r"] < 0.05
    o["study1-optimal-hyperparameters"] = three(v["grid search"] == "K 25, 0.999, 0.005", False)
    o["fig2b-internal-validation"] = three(sig and near(v["left-out MSE"], 0.316, 0.032) and near(v["left-out EV"], 39.2, 3.9) and near(v["left-out r"], 0.63, 0.063), sig and v["left-out r"] > 0)
    o["rpn-21-connections"] = three(near(v["connections"], 21, 2.1), False)
    o["rpn-links-per-node"] = three(near(v["links per node"], 1.2, 0.12) or near(v["links per node, without grey matter"], 1.2, 0.12), False)
    got, tol = [v[f"weight {a}-{b}"] for a, b in PAPER_FOUR], (0.11, 0.125, 0.17, 0.13)
    signs = all(np.sign(x) == np.sign(c) for x, c in zip(got, PAPER_FOUR.values()))
    o["rpn-four-strongest-connections"] = three(signs and v["the four are the strongest"] == "yes" and all(near(x, c, t) for x, c, t in zip(got, PAPER_FOUR.values(), tol)), signs)
    o["rpn-four-strongest-half-of-variance"] = three(any(near(v[f"own four, ({k})"], 0.5, 0.05) for k in "abc"), False)
    g = v["grey matter with L IPL"]
    o["rpn-global-signal"] = three(g < 0 and near(g, -0.086, 0.082), v["other grey-matter connections"] > 0)
    o["supp-table4-bootstrap-weights: count"] = "in tolerance" if near(v["bootstrap p < 0.05"], 16, 1.6) else "out of tolerance"
    o["fig3-key-nodes"] = three(v["key regions of 7"] == 7, v["key regions of 7"] >= 4)
    o["table1-study1-no-confounds"] = three(v["confounders"] == "none", False)
    a, b = near(v["R2 menses"], 0.26, 0.026), near(v["R2 GLX"], 0.089, 0.0089)
    o["table1-study1-largest-effects"] = three(a and b, a or b or (round(v["R2 menses"], 2) >= 0.09 and round(v["R2 GLX"], 2) >= 0.09))
    paper = {"HPT and CPT": (0.458, 0.046), "HPT and MPT": (0.429, 0.043), "CPT and MPT": (0.4, 0.04), "HPT": (-0.436, 0.044), "CPT": (0.356, 0.036), "MPT": (-0.24, 0.024)}
    s6 = all(v[f"pooled p, {n}"] < 0.05 and np.sign(v[f"pooled r, {n}"]) == np.sign(c) for n, (c, _) in paper.items())
    o["suppfig11-12-prediction-by-modality"] = three(s6 and all(near(v[f"pooled r, {n}"], c, t) for n, (c, t) in paper.items()), s6)
    return o


def pooled_others(studies):
    """Thresholds, score and features of the participants kept in Studies 2 and 3."""
    out = {}
    for s in ("essen", "szeged"):
        t, k = studies[s]["table"], studies[s]["kept"]
        out[s] = dict(X=studies[s]["X"], pool=pd.DataFrame(dict(HPT=t.HPT[k], CPT=t.CPT[k], MPT=t.MPT_log_geom[k], score=t.score[k])))
    return out


def load_studies():
    """The three studies' tables, series, FD, features and the participants kept, from the authors' repository."""
    lists, norm, studies = file_lists(), norm_of(load_table("bochum")), {}
    for s in ("bochum", "essen", "szeged"):
        ts, fd = authors_series(lists[s])
        t = pd.concat([load_table(s), fd_measures(fd, ts)], axis=1)
        t["score"], t["score_code"] = score(t, norm), score(t, norm, code_choice=True)
        motion, thresholds, before = exclusions(t)
        kept = ~(motion | thresholds | before)
        i = np.flatnonzero(kept)
        studies[s] = dict(table=t, ts=ts, fd=fd, kept=kept, motion=motion, thresholds=thresholds, before=before,
                          X=features([ts[j] for j in i], [fd[j] for j in i]))
    return studies
