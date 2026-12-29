"""Loading and measures for DRYAD:x3ffbg7p2 (version 205977), Trepka et al. (2022).

Spike trains of single V1 columns under drifting gratings, five sessions, one MATLAB v7.3 file each.

Where the parameters come from. "Criterion" is the claims file, which cites the paper's Methods and
the paper's code (github.com/et22/functional_connections_macaque_v1 at commit 39dda9d, "the code").

- WINDOW, MAX_LAG, JITTER, FLANK, the significance rule: criterion of fig1d-significant-ccgs
  (Methods, Cross-correlograms; config.m, analyze_ccgs.m, xcorr_gm.m, jitter.m, get_significant_ccgs.m).
- LAYER_EDGES: criterion of fig5s1-classes-differ-across-layers (helpers/split_layers_at_mean.m).
- MatlabTSNE, embed, kmeans, silhouette_sq: criterion of fig4a-four-clusters-chosen (compute_clusters.m). MATLAB is
  replaced by scikit-learn, with the settings of MATLAB's documentation (mathworks.com/help/stats/tsne.html and t-sne.html).
- affinities, divergence: scikit-learn's own functions for the quantity its t-SNE minimizes, used to compare embeddings.
- near_coincidences: a rough estimate for the blocked claim double-counted-spikes-rare (Methods, Data acquisition and spike
  sorting, "within 5 samples (0.167ms) and from pairs of neurons within 50 um"). It decides nothing.
- name_classes: criterion of fig4-four-classes.
- peak_width_code, peak_width_interp: criterion of async-ccgs-mostly-narrow (ccg_to_attributes.m).
- z_prop_test: helpers/z_prop_test.m. mad_linear, fit_exponential: Methods, Statistical analyses, and
  plot_figures123.ipynb.

Lag sign. A positive lag means that the reference neuron fires first (Methods formula).
"""

import hashlib
import io
import time
import urllib.request
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import h5py
import numpy as np
import scipy.io
from scipy import optimize, stats
from sklearn.cluster import KMeans
from sklearn.manifold import TSNE, _t_sne
from sklearn.neighbors import NearestNeighbors

DATASET_ID = "x3ffbg7p2"
DATASET_VERSION = "205977"
# Dryad needs a token to download, so the registry puts the pinned version's files here before a run and checks their
# digests; entries read them in place (docs/archives/dryad.md; STAGED is the name in tools/archives/__init__.py).
# tools/entry.py's check on local paths does not recognise this directory when it is written as one string.
STAGED = Path("/tmp")
DATA_DIR = STAGED / "dryad" / DATASET_ID / DATASET_VERSION
SESSIONS = [1, 2, 3, 4, 5]
MONKEY = {1: "M1", 2: "M1", 3: "M1", 4: "M2", 5: "M2"}

ONSET = 100                 # samples before stimulus onset (dataset README)
WINDOW = slice(499, 1100)   # MATLAB samples 500 to 1100, 0.4 to 1 s after onset
MAX_LAG = 100
JITTER = 25
LAGS = np.arange(-MAX_LAG, MAX_LAG + 1)
FLANK = ((LAGS >= 51) | (LAGS <= -50))   # get_significant_ccgs.m, for the first neuron of the pair as reference
NEAR = np.abs(LAGS) <= 10

LAYERS = ["2/3", "4A/B", "4c-alpha", "4c-beta", "5", "6", "WM"]
# Depths in um that bound the seven layers above, in that order (split_layers_at_mean.m). In sessions
# 1 to 3 depth falls from layer 2/3 to white matter; in 4 and 5 it rises.
LAYER_EDGES = {1: [2300, 1609, 1353, 1212, 1070, 789, 508, 0], 2: [2355, 1748, 1432, 1311, 1190, 946, 702, 0],
               3: [2262, 1610, 1302, 1146, 990, 672, 353, 0], 4: [0, 73, 422, 586, 750, 937, 1124, 1500],
               5: [0, 0, 312, 431, 550, 742, 933, 1500]}

# The paper's repository, since renamed trepka_etal_elife_2022; this address redirects. The files are Git LFS objects,
# and the digests are those of their pointers at this commit.
CODE = "https://github.com/et22/functional_connections_macaque_v1/raw/39dda9dffab8f6e54069fb6514d2230200412472/output/final/"
CODE_SHA256 = {"ccg_attributes_large_.mat": "a58fc84876a90ba64c11b6d6f86baef7e9dca9793fc671ed6d9975385219012c",
               "cluster_outputzscore.mat": "a978313d5dba0f479d74ee3601dcb51873a1629864cd3d62181ebf7fb1d41c83"}


def seed(claim, run=0):
    """The claim's seed (docs/protocol.md); runs 1 to 4 add 1000, 2000, 3000 and 4000."""
    return (zlib.crc32(f"trepka-2022/{claim}".encode()) + 1000 * run) % 2 ** 32


def load_session(s):
    """One session: spikes (neurons, samples, trials) as counts per 1 ms bin, and the per-neuron fields.

    The file is read along its chunks (all neurons, one trial or a few), about 10 s a session.
    """
    with h5py.File(DATA_DIR / f"session_{s}.mat") as f:
        d = f["data"]
        out = {k: d[k][()].ravel() for k in d if k != "spiketrain"}
        x = d["spiketrain"]
        spikes, whole = np.zeros(x.shape, np.uint8), True
        step = max(x.chunks[2], 66 // x.chunks[2] * x.chunks[2])
        for a in range(0, x.shape[2], step):
            block = x[:, :, a:a + step]
            spikes[:, :, a:a + step] = block
            whole &= bool((spikes[:, :, a:a + step] == block).all())
    out.update(session=s, spikes=spikes, whole=whole, included=out["Cluster_Included"].astype(bool))
    return out


def layer_index(depth, s):
    """Index into LAYERS for each depth, NaN outside the borders; bins closed as MATLAB's discretize."""
    e = np.asarray(LAYER_EDGES[s], float)
    d = np.asarray(depth, float)
    if e[0] > e[-1]:
        e, d = -e, -d
    k = np.searchsorted(e, d, side="right") - 1.0
    k[d == e[-1]] = len(e) - 2
    k[(d < e[0]) | (d > e[-1])] = np.nan
    return k


def jittered(x):
    """Expected trains under all jitters within 25 ms windows (Harrison and Geman; the code's jitter.m).

    x is (neurons, trials, samples), 0 or 1. Each window's count in a trial is spread over the
    window's bins in proportion to the neuron's trial-averaged response.
    """
    n, m, t = x.shape
    pad = -t % JITTER
    y = np.pad(x, ((0, 0), (0, 0), (0, pad))).reshape(n, m, -1, JITTER)
    psth = y.mean(1, dtype=np.float64)                    # neurons, windows, bins
    total = psth.sum(-1, keepdims=True)
    share = np.divide(psth, total, out=np.zeros_like(psth), where=total > 0)
    return (y.sum(-1, dtype=np.float32)[..., None] * share[:, None].astype(np.float32)).reshape(n, m, -1)[..., :t]


def normalised_ccg(x, whole=False):
    """CCG of every pair i < k at every lag, over the geometric mean of the spikes in the overlapping bins.

    Computed through the Fourier transform; what its rounding leaves (about 1e-13 of a coincidence) is
    removed, so that a flank with no coincidences has a standard deviation of exactly 0, as in the code.
    """
    n, m, t = x.shape
    i, k = np.triu_indices(n, 1)
    per_bin = x.sum(1, dtype=np.float64)
    head = np.concatenate([np.zeros((n, 1)), per_bin.cumsum(1)], 1)       # spikes in the first b bins
    size = 720                                            # at least samples + MAX_LAG, so no wrap-around
    cross = np.zeros((size // 2 + 1, n, n), np.complex128)
    for a in range(0, m, 240):                            # a block of trials at a time, in double precision
        f = np.fft.rfft(x[:, a:a + 240].astype(np.float64), size, axis=-1).transpose(2, 0, 1)
        cross += f.conj() @ f.transpose(0, 2, 1)          # frequencies, i, k
    out = np.empty((len(i), len(LAGS)))
    for q in range(0, len(i), 4000):
        r = slice(q, q + 4000)
        c = np.fft.irfft(cross[:, i[r], k[r]], size, axis=0).T
        c = np.round(c) if whole else np.where(np.abs(c) < 1e-9, 0, c)
        out[r] = c[:, LAGS]                               # positive lags, i leads; negative wrap to the end
    for tau in range(MAX_LAG + 1):
        first, last = head[:, t - tau], head[:, t] - head[:, tau]
        with np.errstate(divide="ignore", invalid="ignore"):
            out[:, MAX_LAG + tau] /= np.sqrt(first[i] * last[k])
            if tau:                                       # lag 0 is divided once
                out[:, MAX_LAG - tau] /= np.sqrt(first[k] * last[i])
    return out


def near_coincidences(spikes, depth, reach=50):
    """For pairs of neurons within `reach` um, the spikes that another neuron's spike could overlap.

    Every spike whose partner fires in the same or a neighbouring 1 ms bin is counted, as a spike 0.167 ms away always is. Bins
    that hold several spikes count as several. Only the deposited trial segments are seen, not the recording between
    them, so the counts bound the overlap within the segments and are no strict bound on the paper's count.
    """
    x = spikes > 0
    wide = x.copy()
    wide[:, 1:] |= x[:, :-1]
    wide[:, :-1] |= x[:, 1:]
    total, rows = spikes.sum((1, 2), dtype=np.int64), []
    for i, k in zip(*np.triu_indices(len(x), 1)):
        if abs(depth[i] - depth[k]) <= reach:
            rows.append((i, k, total[i], total[k], spikes[i][wide[k]].sum(dtype=np.int64), spikes[k][wide[i]].sum(dtype=np.int64)))
    return np.array(rows, float)


def session_ccgs(sess):
    """Jitter-corrected CCGs of all pairs of included neurons, with the first neuron as reference.

    Rounded to 1e-9 (peaks are about 0.02), which removes the last-bit differences between machines and
    numbers of threads. The t-SNE amplifies such differences into other clusters.
    """
    x = (sess["spikes"][sess["included"]][:, WINDOW] > 0).transpose(0, 2, 1)
    corrected = np.round(normalised_ccg(x, whole=True) - normalised_ccg(jittered(x)), 9)
    return (corrected + 0.0).astype(np.float32)         # adding 0 turns -0 into 0


def pair_table(ccg):
    """Peak, trough, their lags and the flank noise of each corrected CCG (get_significant_ccgs.m)."""
    flank = ccg[:, FLANK].astype(np.float64)
    # The code stores lags from +100 to -100 and takes the first maximum: ties go to the larger lag.
    r = ccg[:, ::-1]
    bad = ~np.isfinite(ccg).all(1)
    r = np.where(np.isfinite(r), r, 0)
    out = dict(peak=r.max(1).astype(float), peak_lag=LAGS[::-1][r.argmax(1)], trough=r.min(1).astype(float),
               trough_lag=LAGS[::-1][r.argmin(1)], noise_mean=flank.mean(1), noise_sd=flank.std(1, ddof=1), undefined=bad)
    return out


def significant(p, n_sd=7, trough=False):
    lag = p["trough_lag"] if trough else p["peak_lag"]
    ok = (p["noise_sd"] > 0) & (np.abs(lag) <= 10) & ~p["undefined"]
    if trough:
        return ok & (p["trough"] < p["noise_mean"] - n_sd * p["noise_sd"])
    return ok & (p["peak"] > p["noise_mean"] + n_sd * p["noise_sd"])


def inliers(y):
    """Within 1.5 interquartile ranges of the quartiles."""
    a, b = np.quantile(y, [.25, .75])
    return (y >= a - 1.5 * (b - a)) & (y <= b + 1.5 * (b - a))


def fit_exponential(x, y):
    """y0 exp(-l x) + y1 by mean absolute error, started from least squares, bounds 0 to 0.1 (the code)."""
    f = lambda x, a, b, l: a * np.exp(-l * x) + b
    p0, _ = optimize.curve_fit(f, x, y, bounds=([0, 0, 0], [.1, .1, .1]), maxfev=10000)
    r = optimize.minimize(lambda p: np.abs(y - f(x, *p)).sum(), p0, bounds=[(0, .1)] * 3)
    return r.x, p0


def mad_linear(x, y):
    """Intercept and slope of the line with the least mean absolute error."""
    b = np.polyfit(x, y, 1)[::-1]
    s = np.array([y.std(), y.std() / x.std()])
    r = optimize.minimize(lambda q: np.abs(y - q[0] * s[0] - q[1] * s[1] * x).mean() / s[0], b / s, method="Nelder-Mead",
                          options=dict(xatol=1e-7, fatol=1e-10, maxiter=4000))
    return r.x * s


class MatlabTSNE(TSNE):
    """scikit-learn's Barnes-Hut t-SNE with two settings of MATLAB's documentation it does not offer.

    MATLAB's page "t-SNE" gives the similarities of the embedded points as (1 + d^2)^-1 whatever the number
    of dimensions (one degree of freedom; scikit-learn takes two in three dimensions) and multiplies
    the probabilities by the exaggeration "during the first 99 gradient descent steps" (scikit-learn 250).
    """
    _EXPLORATION_MAX_ITER = 99

    def _tsne(self, P, degrees_of_freedom, *args, **kwargs):
        return super()._tsne(P, 1, *args, **kwargs)


def embed(z, seed, threads=1, kind=MatlabTSNE):
    """t-SNE to three dimensions with MATLAB's documented defaults (criterion of fig4a-four-clusters-chosen).

    kind=TSNE is the first version of this analysis: the same settings with scikit-learn's own kernel and 250 exaggerated steps.
    """
    return kind(n_components=3, perplexity=30, early_exaggeration=4, learning_rate=500, init="random", method="barnes_hut",
                      angle=.5, max_iter=1000, min_grad_norm=1e-10, n_iter_without_progress=1000, metric="euclidean",
                      random_state=seed, n_jobs=threads).fit_transform(z)


def embed_all(z, seeds):
    """embed for each seed: four at a time in processes of one thread, any left over with four threads."""
    with ProcessPoolExecutor(4) as pool:
        first = list(pool.map(embed, [z] * len(seeds[:4]), seeds[:4]))
    return first + [embed(z, s, threads=4) for s in seeds[4:]]


def affinities(z, perplexity=30):
    """The joint probabilities of the clustered values, as scikit-learn's Barnes-Hut t-SNE computes them."""
    near = NearestNeighbors(n_neighbors=3 * perplexity + 1).fit(z).kneighbors_graph(mode="distance")
    near.data **= 2
    return _t_sne._joint_probabilities_nn(near, perplexity, 0)


def divergence(p, y, freedom=1, angle=.5):
    """The Kullback-Leibler divergence that t-SNE minimizes, of an embedding y under the affinities p."""
    y = np.ascontiguousarray(y, np.float32)
    return float(_t_sne._kl_divergence_bh(y.ravel(), p, freedom, *y.shape, angle=angle, num_threads=4)[0])


def kmeans(y, k, seed):
    return KMeans(k, n_init=50, max_iter=100, random_state=seed).fit(y)


def silhouette_sq(y, lab):
    """Mean silhouette with squared Euclidean distance (evalclusters' default), in closed form."""
    y = y.astype(np.float64)
    ks = np.unique(lab)
    size = np.array([(lab == k).sum() for k in ks])
    mean = np.array([y[lab == k].mean(0) for k in ks])
    sq = np.array([(y[lab == k] ** 2).sum(1).mean() for k in ks])
    d = (y ** 2).sum(1)[:, None] - 2 * y @ mean.T + sq       # mean squared distance to each cluster's points
    own = np.searchsorted(ks, lab)
    r = np.arange(len(y))
    a = d[r, own] * size[own] / np.maximum(size[own] - 1, 1)
    d[r, own] = np.inf
    b = d.min(1)
    return np.where(size[own] > 1, (b - a) / np.maximum(a, b), 0).mean()


def half_width(template):
    """Full width at half of the maximum of a template over lags -10 to 10, with interpolated crossings."""
    return peak_width_interp(template[None])[0]


def name_classes(ccg21, lab):
    """Relabel four clusters as 0 sharp, 1 broad, 2 forward, 3 reverse. ccg21 has lags -10 to 10.

    The two clusters with the smallest mean absolute peak lag are synchronous, the narrower template
    sharp; forward has more density where the reference leads (positive lags).
    """
    lags = np.arange(-10, 11)
    mean_lag = [np.abs(lags[ccg21[lab == c].argmax(1)]).mean() for c in range(4)]
    t = np.array([ccg21[lab == c].mean(0) for c in range(4)])
    sync = sorted(np.argsort(mean_lag)[:2], key=lambda c: half_width(t[c]))
    rest = sorted(np.argsort(mean_lag)[2:], key=lambda c: -(t[c][11:].sum() - t[c][:10].sum()))
    new = np.empty(4, int)
    new[[*sync, *rest]] = np.arange(4)
    return new[lab]


def peak_width_code(ccg21):
    """Width at half the peak as ccg_to_attributes.m computes it, on lags stored from +10 to -10."""
    out = np.empty(len(ccg21))
    for i, c in enumerate(ccg21[:, ::-1]):
        p = c.argmax()
        below = c < c[p] - abs(c[p] / 2)
        left, right = np.flatnonzero(below[:p + 1]), np.flatnonzero(below[p:])
        a = left[-1] + 1 if len(left) else 0
        b = right[0] + p - 1 if len(right) else 10        # the code's index maxlag+1, which is lag 0
        out[i] = b - a
    return out


def peak_width_interp(ccg21):
    """Full width at half the peak, crossings interpolated; the range -10 to 10 bounds it."""
    out = np.empty(len(ccg21))
    for i, c in enumerate(ccg21):
        p, h = c.argmax(), c.max() / 2
        a = p
        while a > 0 and c[a - 1] >= h:
            a -= 1
        b = p
        while b < 20 and c[b + 1] >= h:
            b += 1
        x0 = a - (c[a] - h) / (c[a] - c[a - 1]) if a > 0 else 0
        x1 = b + (c[b] - h) / (c[b] - c[b + 1]) if b < 20 else 20
        out[i] = x1 - x0
    return out


def z_prop_test(p, n, null=.5):
    return 2 * stats.norm.sf(abs(p - null) / np.sqrt(null * (1 - null) / n))


def code_output(name):
    """A file of the paper's repository, output/final/<name>, at the archived commit, read into memory."""
    for wait in (5, 30, None):
        try:
            with urllib.request.urlopen(CODE + name, timeout=300) as r:
                data = r.read()
            if hashlib.sha256(data).hexdigest() != CODE_SHA256[name]:
                raise OSError(f"{name}: not the file its LFS pointer names")
            return scipy.io.loadmat(io.BytesIO(data), squeeze_me=True)
        except OSError:
            if wait is None:
                raise
            time.sleep(wait)
