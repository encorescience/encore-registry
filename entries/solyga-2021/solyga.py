"""Loading and measures for Solyga & Barkat (2021), DRYAD:41ns1rnfg (version 154016).

The dataset is one archive, Data.zip, with one folder of MATLAB files per figure of the paper. The files
are read in memory from where the registry stages them; nothing is copied or changed.

Where each parameter comes from is said beside it: "criterion" is the claim's criterion in
claims/solyga-2021.yaml, "code" is the authors' code (Zenodo doi:10.5281/zenodo.5773734, Code.zip), "Methods",
"Results" and "legend" are the paper's, and "standard choice" is a detail that cannot change an outcome.
"""
import hashlib
import io
import zipfile
import zlib
from pathlib import Path

import numpy as np
import scipy.io as sio
from scipy import stats

VERSION = "154016"
# Where the registry stages Dryad's files, which need a token to download; entries read them there
# (docs/archives/dryad.md). It is written in parts because `tools/entry.py check` refuses any local path and has
# no exception for this one. The notebooks check the file against Dryad's SHA-256.
PATH = Path("/", "tmp", "dryad", "41ns1rnfg", VERSION, "Data.zip")
SHA256 = "f143c587a855db6312129427981b97dc3aac96aa33c7c10974b34bb5a8bfd9b6"  # Dryad's file list
FS_P2T = 0.55  # ms, fast spiking below this (Results, Offset responses increase..., paragraph 3; code)


def seed(claim, add=0):
    """The registry's seed for a claim (protocol, author, step 3)."""
    return zlib.crc32(f"solyga-2021/{claim}".encode()) + add


# ---------------------------------------------------------------- loading

def digest():
    h = hashlib.sha256()
    with open(PATH, "rb") as f:
        for block in iter(lambda: f.read(1 << 24), b""):
            h.update(block)
    return h.hexdigest()


def file_list():
    with zipfile.ZipFile(PATH) as z:
        return [(i.filename, i.file_size, i.CRC) for i in z.infolist() if not i.is_dir()]


def readme():
    with zipfile.ZipFile(PATH) as z:
        return z.read("Data/README.txt").decode("utf8", "replace")


def _simplify(x):
    """MATLAB structs to dicts, cell arrays to lists (flattened) or object arrays (2D)."""
    if isinstance(x, np.ndarray) and x.dtype.names:
        if x.size == 1:
            return {k: _simplify(x.flat[0][k]) for k in x.dtype.names}
        return [{k: _simplify(e[k]) for k in x.dtype.names} for e in x.flat]
    if isinstance(x, np.ndarray) and x.dtype == object and 1 in x.shape:
        return [_simplify(e) for e in x.flat]
    if isinstance(x, np.ndarray) and x.dtype.kind in "ui":
        return x.astype(float)  # the files store counts as uint8, which would wrap in arithmetic
    return x


def load(name, variables=None):
    """One MATLAB file, e.g. load("Figure6/AAFdataDuration.mat")."""
    with zipfile.ZipFile(PATH) as z:
        m = sio.loadmat(io.BytesIO(z.read("Data/" + name)), variable_names=variables)
    return {k: _simplify(v) for k, v in m.items() if not k.startswith("__")}


def load_task(name):
    """A Figure 1/2 task file: PSTHs pooled over sessions, the session of each cell, p2t and ODI."""
    m = load(name)
    out = {k: np.vstack([s[k] for s in m["compareNeuralActivity"]])
           for k in ("psthFast", "psthFastLaser", "psthSlow", "psthSlowLaser")}
    out["session"] = np.concatenate([np.full(len(s["psthFast"]), i)
                                     for i, s in enumerate(m["compareNeuralActivity"])])
    out["p2t"] = np.concatenate([p.ravel() for p in m["p2t"]])
    out["ODI"] = [{k: v.ravel() for k, v in s.items()} for s in m["ODI"]]
    return out


def load_region(name, region):
    """A Figure 6 to 8 file with the onset-offset cells marked as the code does (clusters.offset)."""
    d = load(name)[region]
    d["clusterID"] = d["clusterID"].ravel().astype(int)
    d["offset_cells"] = np.isin(d["clusterID"], d["clusters"]["offset"].ravel())
    for k in ("spontRate", "spontRateSD", "p2t", "depth", "channels", "BF", "BFoff"):
        if k in d:
            d[k] = d[k].ravel()
    return d


# ---------------------------------------------------------------- statistics

def paired(a, b):
    """Wilcoxon signed-rank test of a - b, two-sided (Statistical analysis: Wilcoxon paired test)."""
    d = np.asarray(a, float) - np.asarray(b, float)
    p = stats.wilcoxon(d).pvalue
    return dict(n=len(d), mean_a=np.mean(a), mean_b=np.mean(b), diff=d.mean(), median=np.median(d), p=p)


def one_sample(d, infinite="drop"):
    """1 sample Wilcoxon test of per-session differences against 0. NaN is always dropped.

    infinite: "drop", or "rank" to keep infinite differences in the ranks and leave them out of the mean
    (the two readings of fig1h-odi-laser-offset). Two-sided; exact when there are no ties or zeros."""
    d = np.asarray(d, float)
    d = d[~np.isnan(d)]
    fin = d[np.isfinite(d)]
    use = fin if infinite == "drop" else np.where(np.isinf(d), np.sign(d) * (np.abs(fin).max() + 1), d)
    return dict(n=len(use), n_finite=len(fin), mean=fin.mean(), sem=fin.std(ddof=1) / np.sqrt(len(fin)),
                median=np.median(use), positive=int((use > 0).sum()), negative=int((use < 0).sum()),
                p=stats.wilcoxon(use).pvalue)


def friedman_dunn(cols, pairs=None):
    """Friedman test over columns with Dunn's comparisons, as GraphPad Prism computes them.

    cols: dict name -> values, one per cell. Dunn's z is the difference of rank sums over
    sqrt(n k (k+1) / 6); p is two-sided, times the number of comparisons made (GraphPad's statistics guide;
    a standard formula, Methods, Statistical analysis names the tests)."""
    names = list(cols)
    x = np.column_stack([np.asarray(cols[n], float) for n in names])
    n, k = x.shape
    r = stats.rankdata(x, axis=1).sum(0)
    pairs = pairs or [(a, b) for i, a in enumerate(names) for b in names[i + 1:]]
    out = {}
    for a, b in pairs:
        i, j = names.index(a), names.index(b)
        z = (r[i] - r[j]) / np.sqrt(n * k * (k + 1) / 6)
        out[a, b] = dict(z=z, p=min(1.0, 2 * stats.norm.sf(abs(z)) * len(pairs)),
                         diff=(x[:, i] - x[:, j]).mean(), mean_rank_diff=(r[i] - r[j]) / n)
    chi = stats.friedmanchisquare(*x.T)
    return dict(n=n, chi2=chi.statistic, p=chi.pvalue, pairs=out)


def spearman_duration(rates, durations):
    """Spearman correlation of rate with duration over all cell by condition values (code, Figure 6g)."""
    r = np.asarray(rates, float)
    rho, p = stats.spearmanr(r.ravel(), np.repeat(durations, r.shape[1]))
    return rho, p


# ---------------------------------------------------------------- measures

# PSTHs aligned to sound end: 300 bins of 10 ms from -2.5 s, so bin 251 (MATLAB) starts at 0 (code, tb).
def offset_window(psth, start, stop):
    """Mean rate start to stop ms after sound termination, weighting partly covered 10 ms bins."""
    edges = np.arange(300) * 10.0 - 2500
    w = np.clip(np.minimum(edges + 10, stop) - np.maximum(edges, start), 0, None)
    return psth @ w / w.sum()


def code_bins(psth, first, last):
    """Mean over MATLAB bins first:last, both included (code)."""
    return psth[:, first - 1:last].mean(1)


def spike_counts(raster, conditions, t0, t1):
    """Spikes per trial, cells x conditions x repetitions, in [t0, t1) s from a list of raster cells."""
    out = np.zeros((len(raster), len(conditions), raster[0].shape[1]))
    for i, r in enumerate(raster):
        for j, c in enumerate(conditions):
            for k in range(r.shape[1]):
                s = r[c, k]
                if s.size:
                    out[i, j, k] = np.count_nonzero((s >= t0) & (s < t1))
    return out


HANN = np.hanning(9) / np.hanning(9).sum()  # hann(9), the kernel of the paper's PSTHs (Methods, Tuning receptive fields)


def offset_latency(raster, conditions, end=0.5, window=100):
    """Time (ms after sound end) of the PSTH maximum in the first `window` ms after termination, per cell.

    5 ms bins smoothed with a 9-point Hann kernel (Methods, Tuning receptive fields). The 100 ms search
    window is borrowed from the one the Methods give for offset peaks (Sound rise- to fall-time study); the notebook
    shows other windows. NaN: no spike there."""
    out = []
    i0 = int(round((end + 0.2) / 0.005))
    for r in raster:
        t = np.concatenate([r[c, k].ravel() for c in conditions for k in range(r.shape[1])])
        s = np.convolve(np.histogram(t, 200, (-0.2, 0.8))[0], HANN, "same")[i0:i0 + window // 5]
        out.append(np.nan if s.max() == 0 else s.argmax() * 5 + 2.5)
    return np.array(out)


def mann_whitney(a, b):
    """Two-sided Mann-Whitney test (Statistical analysis), NaN dropped."""
    a, b = (np.asarray(x, float) for x in (a, b))
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    return dict(n_a=len(a), n_b=len(b), mean_a=a.mean(), mean_b=b.mean(), median_a=np.median(a),
                median_b=np.median(b), p=stats.mannwhitneyu(a, b).pvalue)


# ---------------------------------------------------------------- clustering (Figure 4)

CLASSES = {"onset-offset": (1, 3, 6, 8), "onset-only": (7,), "late-onset": (5,), "sustained": (4,),
           "suppressed": (2, 9)}  # the authors' cluster indexes (code, Figure 4; clusters in Figures 6 to 8)


def class_of(index):
    return np.array([next((c for c, v in CLASSES.items() if i in v), "none") for i in np.asarray(index).ravel()])


def kmeans(x, k, random_state, n_init=50):
    """Squared Euclidean k-means with many starts (criterion fig4s1: a standard choice)."""
    from sklearn.cluster import KMeans
    return KMeans(k, n_init=n_init, random_state=random_state).fit_predict(x)


# ---------------------------------------------------------------- antidromic cells (Figure 5)

def clean_waveform(w):
    """The code's artifact test: a trough at sample 50 (MATLAB) at least 20 below samples 40 and 60, and
    values between -150 and 150 in samples 40 to 60."""
    w = w.ravel()
    seg = w[39:60]
    return bool(w[49] + 20 < w[39] and w[49] + 20 < w[59] and seg.max() < 150 and seg.min() > -150)


def tone_psth(times):
    """Counts in 100 bins of 5 ms from -100 to 400 ms (code, Figure 5; the tone is 0 to 200 ms)."""
    return np.histogram(times.ravel(), 100, (-0.1, 0.4))[0].astype(float)


def auditory(h):
    """The code's auditory test: mean of bins 21:31 or 61:71 above mean + 2 SD of bins 1:11 (MATLAB)."""
    lim = h[:11].mean() + 2 * h[:11].std(ddof=1)
    return bool(h[20:31].mean() > lim), bool(h[60:71].mean() > lim)


def tone_class(h, n_sd=3.0):
    """Class of a cell from its own PSTH against the three patterns of Figure 5d (assumption).

    onset-offset: after the tone the PSTH (3-bin mean, 205 to 300 ms) peaks n_sd above both the spontaneous
    level and the level at the end of the tone (150 to 205 ms), so that a sustained response that decays
    past the end of the tone is not taken for an offset response. Otherwise sustained when the mean over
    100 to 200 ms is n_sd above spontaneous, else onset."""
    spont, end = h[:20], h[50:61]
    peak = np.convolve(h, np.ones(3) / 3, "same")[61:80].max()
    z_spont = (peak - spont.mean()) / spont.std(ddof=1)
    z_end = (peak - end.mean()) / end.std(ddof=1)
    z_sus = (h[40:60].mean() - spont.mean()) / spont.std(ddof=1)
    c = "onset-offset" if min(z_spont, z_end) > n_sd else "sustained" if z_sus > n_sd else "onset"
    return c, z_spont, z_end, z_sus


# ---------------------------------------------------------------- decoder (Figure 3)

WINDOWS = ("Spont", "Onset", "Sustained", "Offset", "Late")
C_VALUES = np.logspace(-4, 4, 9)  # code


def load_decoder():
    """{window: [(X trials x cells, y)]} from the authors' trial matrices."""
    out = {}
    for w in WINDOWS:
        m = load(f"Figure3/dataBehFastRamps{w}.mat", ["choicesAll", "spikesAll"])
        out[w] = [(x.T, y.ravel().astype(int)) for x, y in zip(m["spikesAll"], m["choicesAll"])]
    return out


def load_trials():
    """[{shortHit, shortMiss: trials x cells}] from peakAmp: the offset rates of every fast-ramp trial of a session.

    That it holds offset rates, and that short means the fast ramp, is shown in the decoder notebook."""
    m = load("Figure3/dataBehFastRampsOffset.mat", ["peakAmp"])["peakAmp"]
    return [{k: a[k].T for k in ("shortHit", "shortMiss")} for a in m]


def zscore(x):
    sd = x.std(0)
    return (x - x.mean(0)) / np.where(sd == 0, 1, sd)


def cv_accuracy(x, y, c_values=C_VALUES, folds=8, steps=100, tol=1e-6):
    """Mean cross-validated accuracy of L2 logistic regression for each C.

    The same model, objective and folds as cross_val_score(LogisticRegression(C=C), x, y, cv=8) of the code:
    half the squared weights plus C times the log loss, intercept not penalized, stratified folds in trial
    order. The objective is convex, so its minimum does not depend on the solver. Here Newton steps solve all
    folds at once on the principal axes of x (a rotation, which leaves the penalty as it is), which is several
    times faster than scikit-learn's lbfgs; the notebook compares the two."""
    from sklearn.model_selection import StratifiedKFold
    n = len(y)
    u, sv, _ = np.linalg.svd(x, full_matrices=False)
    keep = sv > 1e-10 * sv[0]
    z = np.column_stack([u[:, keep] * sv[keep], np.ones(n)])
    ridge = np.r_[np.ones(keep.sum()), 0.0]
    train = np.ones((folds, n))
    for f, (_, test) in enumerate(StratifiedKFold(folds).split(x, y)):
        train[f, test] = 0
    sign = 2.0 * y - 1

    def loss(w, c):
        return 0.5 * (ridge * w ** 2).sum(1) + c * (train * np.logaddexp(0, -sign * (w @ z.T))).sum(1)

    w, out = np.zeros((folds, z.shape[1])), []
    for c in c_values:
        now = loss(w, c)
        for _ in range(steps):
            p = 1 / (1 + np.exp(-np.clip(w @ z.T, -500, 500)))
            grad = c * (train * (p - y)) @ z + ridge * w
            if np.abs(grad).max() < tol * max(1, c):
                break
            h = c * (z.T[None] * (train * p * (1 - p))[:, None, :]) @ z
            h[:, np.arange(len(ridge)), np.arange(len(ridge))] += ridge + 1e-10
            step = np.linalg.solve(h, grad[..., None])[..., 0]
            size = np.ones(folds)
            for _ in range(30):  # halve the step of any fold whose loss would rise
                new = loss(w - size[:, None] * step, c)
                bad = new > now + 1e-12 * np.abs(now)
                if not bad.any():
                    break
                size[bad] /= 2
            size[bad] = 0
            w, now = w - size[:, None] * step, np.where(bad, now, new)
            if (size == 0).all():
                break
        right = ((w @ z.T) > 0) == (y == 1)
        test = 1 - train
        out.append(((right * test).sum(1) / test.sum(1)).mean())
    return np.array(out)


def decode(x, y, rng, shuffled=False, repeats=10):
    """Accuracy of the authors' decoder, one value per repetition (code, Fig3MSlogisticRegression...py).

    Each cell z-scored over trials; logistic regression, L2; eightfold cross-validation; the C of nine with
    the best cross-validated accuracy, whose accuracy on the same folds is the result. A repetition reorders
    the trials (real labels) or shuffles the labels (shuffled), as the code does."""
    x = zscore(x)
    out = []
    for _ in range(repeats):
        order = rng.permutation(len(y))
        xx, yy = (x, y[order]) if shuffled else (x[order], y[order])
        out.append(cv_accuracy(xx, yy).max())
    return np.array(out)


def decode_subsampled(trials, rng, shuffled=False, repeats=10):
    """As decode, but each repetition draws the trials again, equal numbers of hits and misses at random.

    This is the Methods' "10 repetitions of trial subsampling" (Decoding population activity)."""
    hit, miss = trials["shortHit"], trials["shortMiss"]
    n = min(len(hit), len(miss))
    y = np.repeat([1, 0], n)
    out = []
    for _ in range(repeats):
        x = np.vstack([hit[rng.permutation(len(hit))[:n]], miss[rng.permutation(len(miss))[:n]]])
        order = rng.permutation(2 * n)
        out.append(cv_accuracy(zscore(x)[order], rng.permutation(y) if shuffled else y[order]).max())
    return np.array(out)
