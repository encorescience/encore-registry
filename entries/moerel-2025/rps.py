"""Loading and measures for OPENNEURO:ds006761 (Moerel et al. 2025, Rock-Paper-Scissors EEG).

Where the parameters come from. "[S1]", "[S2a]", "[S2b]", "[S3a]", "[S3b]" and "[BF]" are the
scripts of the paper's code (OSF yjxkn), as named in the header of claims/moerel-2025.yaml, and
"Methods" is the paper. FieldTrip is release 20240110 (Methods) and CoSMoMVPA release 1.1.0
(Methods); their rules were read in the source of those releases.

Reading
- Epoch of -410 to +10240 samples around `onset_sample`, counted from 1 (Methods, EEG acquisition
  and pre-processing; [S1], TRL).
- Player 1 is the channels 2-A1 to 2-B32 and player 2 is 1-A1 to 1-B32 ([S1]: the numbering of
  the EEG file does not match that of the behaviour).
- The channel names are those of the BioSemi 64 layout, in the order A1 to A32, B1 to B32 ([S1]).

Temporal steps (linear, the same for every channel, so they are one matrix, `temporal_weights`)
- Down-sampling to 256 Hz (Methods) as ft_resampledata does it: the epoch mean is removed, MATLAB's
  `resample` (a Kaiser window with beta 5, 10 samples each side at the low rate) is applied, and
  the mean is put back.
- Baseline of -200 to 0 ms before each of the three screens, at 0, 2 and 4 s (Methods).
- Means in 250 ms bins without samples on the edges (Methods; [S2a]).

Spatial steps (`spatial_matrix`)
- Common average over the 64 channels, then repair of the noisy channels listed in
  participants.tsv (order of the Methods); the order of the code, [S1] and [S2a], is repair first.
- Repair as ft_channelrepair does it: the mean of the good channels within 0.5 (unit sphere),
  weighted by the inverse of the distance ([S1]; 'weighted' is the function's default).
- Electrode positions: the file the code loads for this step, biosemi64.mat ([S1]), read from the
  paper's OSF project and checked against its sha256. The dataset has no positions. The BioSemi 64
  template of MNE has the same positions to 0.001, except P9 and P10, which differ by 0.06.

Decoding (`Decoder`)
- The first game of every block is left out ([S2a]). Games in which the decoded response is missing
  are left out (Methods).
- 10 folds: the trials of each response are dealt to the folds in turn (cosmo_chunkize, [S2a]).
- 20 pseudo-trials per fold and response, each the mean of 4 trials (Methods), drawn by the rule of
  cosmo_average_samples. Its generator is the Mersenne Twister, seeded as numpy's RandomState
  is, so seed 1 gives the draws of the code.
- LDA with regularisation 0.01 times the mean of the diagonal of the covariance (Methods;
  cosmo_classify_lda).
- Searchlight clusters: the 4 nearest channels in the 2D sensor layout, and a fifth when it is as
  near as the fourth (criterion of fig2-topographies); the variant holds 4 channels with the
  centre, as the toolbox counts them. The layout is FieldTrip's biosemi64.lay, which is the BioSemi
  layout that MNE carries with its horizontal axis stretched by 1.125.

Bayes factors (`BayesFactor`): the JZS t-test of the R package BayesFactor with a Cauchy prior of
scale sqrt(2)/2 cut to an interval, against d = 0 ([S3b], [BF]), computed by numerical integration.
"""
import hashlib
import io
import json
import time
import urllib.request
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np
import pandas as pd
from numba import njit
from scipy import signal, stats
from scipy.interpolate import CubicSpline
from scipy.io import loadmat

DATASET_ID = "ds006761"
SNAPSHOT = "1.0.0"
PAPER_KEY = "moerel-2025"
AGENT = {"User-Agent": "encore-registry"}

# Files of the paper's OSF project (doi:10.17605/OSF.IO/YJXKN): address and sha256
OSF = {
    "biosemi64.mat": ("https://osf.io/download/xekwy/",
                      "a2f17d458f3249238e11b2396dd0dd60f08b19e50235e7b7b715d04d13446a10"),
    "pair-01_player-1": ("https://osf.io/download/2ur4d/",
                         "dcd48a821c4ee1077b778a868dd7f6926e2031b5109b1a1567940d39c857862a"),
    "pair-01_player-2": ("https://osf.io/download/jycsx/",
                         "f4e1689d56b4cef2c96d91aa0554b2089235c5b153bc9b29a8c8060163429345"),
}

FS = 2048
PRE, POST = 410, 10240          # samples before and after the Decision screen [S1]
N_EPOCH = PRE + POST + 1
N_GAMES, GAMES_PER_BLOCK = 480, 40
PHASES = {"Decision": range(0, 8), "Response": range(8, 16), "Feedback": range(16, 20)}
ANALYSES = ["own", "opponent", "own previous", "opponent previous"]
BIN_CENTRES = np.arange(20) * 0.25 + 0.125
RPS = ["Rock", "Paper", "Scissors"]
CHANCE = 1 / 3


# ---------------------------------------------------------------- reading
def _open(request, tries=5):
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                return response.read()
        except Exception:
            if attempt == tries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def list_files():
    """The files of the pinned snapshot: {path: {size, id, urls}}."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET_ID, SNAPSHOT))
    request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json", **AGENT})
    files = json.loads(_open(request))["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files if not f["directory"]}


def read_bytes(files, path, first=None, last=None):
    headers = dict(AGENT)
    if first is not None:
        headers["Range"] = f"bytes={first}-{last}"
    data = _open(urllib.request.Request(files[path]["urls"][0], headers=headers))
    if first is not None and len(data) != last - first + 1:
        raise IOError(f"{path}: asked for {last - first + 1} bytes, got {len(data)}")
    return data


def read_tsv(files, path):
    return pd.read_csv(io.BytesIO(read_bytes(files, path)), sep="\t")


def pairs_of(files):
    return sorted({p[:6] for p in files if p.startswith("sub-")})


def load_behaviour(files):
    """Events of every pair, {pair: DataFrame}, and the participants table."""
    names = pairs_of(files)
    with ThreadPoolExecutor(8) as pool:
        tables = list(pool.map(lambda p: read_tsv(files, f"{p}/eeg/{p}_task-RPS_events.tsv"), names))
    return dict(zip(names, tables)), read_tsv(files, "participants.tsv").set_index("participant_id")


def noisy_channels(participants, pair, player):
    value = participants.loc[pair, f"player{player}_pre_processing_channels_fixed"]
    return [] if pd.isna(value) else [c.strip() for c in str(value).split(",")]


def bdf_header(files, pair):
    path = f"{pair}/eeg/{pair}_task-RPS_eeg.bdf"
    fixed = read_bytes(files, path, 0, 255)
    n = int(fixed[252:256])
    h = read_bytes(files, path, 256, 256 + n * 256 - 1)
    text = lambda start, width: [h[start * n + width * i:start * n + width * (i + 1)].decode("latin1").strip()
                                 for i in range(n)]
    number = lambda start: np.array([float(x) for x in text(start, 8)])
    gain = (number(112) - number(104)) / (number(128) - number(120))
    return {"path": path, "n_channels": n, "labels": text(0, 16), "units": text(96, 8), "gain": gain,
            "samples_per_record": text(216, 8), "n_records": int(fixed[236:244]),
            "record_s": float(fixed[244:252]), "date": fixed[168:176].decode(), "offset": 256 * (n + 1)}


@njit(cache=False, nogil=True)
def _decode(buf, n_channels, channels, first, n, out):
    """24-bit little-endian samples of some channels; `first` counts from the start of buf."""
    for j in range(channels.size):
        base = channels[j] * FS * 3
        for s in range(n):
            t = first + s
            p = (t // FS) * n_channels * FS * 3 + base + (t % FS) * 3
            v = int(buf[p]) | (int(buf[p + 1]) << 8) | (int(buf[p + 2]) << 16)
            out[j, s] = v - (1 << 24) if v >= (1 << 23) else v


@njit(cache=False, nogil=True)
def _status_changes(buf, n_channels, n_records):
    """(sample, value) wherever the low 16 bits of the last channel change."""
    found = []
    last = -1
    for r in range(n_records):
        base = (r * n_channels + n_channels - 1) * FS * 3
        for s in range(FS):
            v = int(buf[base + 3 * s]) | (int(buf[base + 3 * s + 1]) << 8)
            if v != last:
                found.append((r * FS + s, v))
                last = v
    return found


def _resample(x):
    """ft_resampledata from 2048 to 256 Hz, along the first axis."""
    mean = x.mean(0)
    return signal.resample_poly(x - mean, 1, 8, axis=0, window=("kaiser", 5.0)) + mean


def time_axis():
    """Times of the 256 Hz samples as ft_resampledata gives them (s from the Decision screen)."""
    n = int(np.ceil(N_EPOCH / 8))
    return np.arange(n) / 256 + ((POST - PRE) / 2 / FS - (n - 1) / 2 / 256)


def temporal_weights():
    """(epoch samples, 20): raw epoch -> baseline-corrected 250 ms bins."""
    t = time_axis()
    low = np.zeros((20, t.size))
    for onset, bins in ((0, PHASES["Decision"]), (2, PHASES["Response"]), (4, PHASES["Feedback"])):
        nearest = lambda x: int(np.argmin(np.abs(t - x)))
        first, last = nearest(onset - 0.2), nearest(onset)
        for k, b in enumerate(bins):
            inside = (t > onset + k * 0.25) & (t < onset + (k + 1) * 0.25)
            low[b, inside] = 1 / inside.sum()
            low[b, first:last + 1] -= 1 / (last - first + 1)
    out = np.empty((N_EPOCH, 20))
    for start in range(0, N_EPOCH, 1000):   # the matrix of a linear operation, by unit impulses
        stop = min(start + 1000, N_EPOCH)
        impulses = np.zeros((N_EPOCH, stop - start))
        impulses[np.arange(start, stop), np.arange(stop - start)] = 1
        out[start:stop] = (low @ _resample(impulses)).T
    return out


def eeg_channels(labels, player):
    """File indices of a player's 64 channels, in the order A1 to A32, B1 to B32 [S1]."""
    box = {1: "2", 2: "1"}[player]
    return np.array([labels.index(f"{box}-{bank}{i}") for bank in "AB" for i in range(1, 33)])


def load_pair(args):
    """Stream one recording. Returns the 250 ms bins of every game (microvolt, before the spatial
    steps), the mean epoch at 256 Hz, the standard deviation of each channel, and the triggers."""
    files, pair, onsets, weights = args
    header = bdf_header(files, pair)
    channels = np.concatenate([eeg_channels(header["labels"], p) for p in (1, 2)])
    gain = header["gain"][channels][:, None]
    record_bytes = header["n_channels"] * FS * 3
    starts = np.asarray(onsets) - 1 - PRE
    bins = np.empty((N_GAMES, 128, 20), np.float32)
    total = np.zeros((128, N_EPOCH))
    spread = np.empty((N_GAMES, 128), np.float32)
    raw = np.empty((128, N_EPOCH), np.float32)
    triggers, game = [], 0
    per_read = max(1, int(8e7 // (5 * record_bytes)))
    while game < N_GAMES:
        stop = min(game + per_read, N_GAMES)
        r0 = int(starts[game]) // FS
        r1 = min((int(starts[stop - 1]) + N_EPOCH - 1) // FS, header["n_records"] - 1)
        first = header["offset"] + r0 * record_bytes
        buf = np.frombuffer(read_bytes(files, header["path"], first, first + (r1 - r0 + 1) * record_bytes - 1), np.uint8)
        triggers += [(s + r0 * FS, v) for s, v in _status_changes(buf, header["n_channels"], r1 - r0 + 1)]
        for g in range(game, stop):
            _decode(buf, header["n_channels"], channels, int(starts[g]) - r0 * FS, N_EPOCH, raw)
            x = raw * gain.astype(np.float32)
            bins[g] = (x - x[:, :1]) @ weights.astype(np.float32)   # the weights of a bin sum to 0
            total += x
            spread[g] = x.std(1)
        game = stop
        del buf
    return {"pair": pair, "bins": bins.reshape(N_GAMES, 2, 64, 20), "mean_epoch": _resample((total / N_GAMES).T).T.reshape(2, 64, -1).astype(np.float32),
            "spread": spread.reshape(N_GAMES, 2, 64), "triggers": np.array(triggers),
            "header": {k: header[k] for k in ("n_channels", "n_records", "record_s", "date")}
            | {"units": sorted({header["units"][c] for c in channels}), "gain": sorted(set(header["gain"][channels])),
               "rate": sorted(set(header["samples_per_record"]))}}


def load_eeg(files, events, workers=4, pairs=None, log=print):
    weights = temporal_weights()
    jobs = [(files, p, events[p].onset_sample.to_numpy(), weights) for p in (pairs or events)]
    out, began = {}, time.time()
    with ProcessPoolExecutor(workers) as pool:
        for result in pool.map(load_pair, jobs):
            out[result["pair"]] = result
            log(f"{result['pair']} {time.time() - began:.0f} s", end="; ")
    return out


# ---------------------------------------------------------------- spatial steps
def osf_file(key):
    """A file of the paper's OSF project, read into memory and checked against its sha256."""
    url, sha = OSF[key]
    data = _open(urllib.request.Request(url, headers=AGENT))
    if hashlib.sha256(data).hexdigest() != sha:
        raise IOError(f"{key} on OSF is not the file this entry was written for")
    return loadmat(io.BytesIO(data), simplify_cells=True)


def sensors():
    """Names, unit-sphere positions (biosemi64.mat of [S1]) and 2D layout of the 64 channels, in the
    order A1 to A32, B1 to B32."""
    import mne
    layout = mne.channels.read_layout("biosemi", scale=False)
    return list(layout.names[:64]), osf_file("biosemi64.mat")["biosemi64"], layout.pos[:64, :2] * [1.125, 1]


def spatial_matrix(names, xyz, bad, order="methods"):
    """(64, 64) matrix of the average reference and the channel repair."""
    average = np.eye(64) - 1 / 64
    repair = np.eye(64)
    distance = np.linalg.norm(xyz[:, None] - xyz[None], axis=-1)
    bad_index = [names.index(b) for b in bad]
    for k in bad_index:
        near = [j for j in range(64) if distance[k, j] <= 0.5 and j not in bad_index]
        weight = 1 / distance[k, near]
        repair[k] = 0
        repair[k, near] = weight / weight.sum()
    return repair @ average if order == "methods" else average @ repair


def clusters(xy, n_neighbours=4, tie=0.01):
    """Each channel with its n nearest, and any other within `tie` (relative) of the n-th."""
    d = np.linalg.norm(xy[:, None] - xy[None], axis=-1)
    out = []
    for k in range(len(xy)):
        order = np.argsort(d[k], kind="stable")
        cut = d[k, order[n_neighbours]] * (1 + tie)
        out.append(np.flatnonzero(d[k] <= cut))
    return out


# ---------------------------------------------------------------- decoding
def claim_seed(claim):
    """The registry's seed of a claim (docs/protocol.md, Author, step 3)."""
    return zlib.crc32(f"{PAPER_KEY}/{claim}".encode())


def draw_samples(n, seed, size=4, count=20):
    """cosmo_sample_unique: `count` sets of `size` different trials out of n, used evenly."""
    values = np.random.RandomState(seed).random_sample(n * (count + 1)).reshape(count + 1, n)
    queue = np.argsort(values, axis=1, kind="stable").ravel()
    used = np.zeros(queue.size, bool)
    sets = np.empty((count, size), int)
    first = 0
    for c in range(count):
        taken, pos = set(), first
        for r in range(size):
            while used[pos] or queue[pos] in taken:
                pos += 1
            taken.add(queue[pos])
            used[pos] = True
            sets[c, r] = queue[pos]
        while used[first]:
            first += 1
    return sets


def targets_of(events, player):
    """(480, 4): own, opponent's, own previous and opponent's previous response; 0 is missing."""
    own = events[f"player{player}_resp"].to_numpy()
    other = events[f"player{3 - player}_resp"].to_numpy()
    before = lambda x: np.r_[0, x[:-1]]
    return np.c_[own, other, before(own), before(other)]


def pseudo_trials(x, target, seed):
    """(bins, response, fold, 20, channels) from x (games, channels, bins)."""
    keep = np.flatnonzero((np.arange(N_GAMES) % GAMES_PER_BLOCK != 0) & (target > 0))
    fold = np.empty(keep.size, int)
    dealt = 0
    for response in (1, 2, 3):              # cosmo_chunkize: the count runs on across responses
        rows = np.flatnonzero(target[keep] == response)
        fold[rows] = (dealt + np.arange(rows.size)) % 10
        dealt += rows.size
    out = np.empty((3, 10, 20, x.shape[1], x.shape[2]))
    cache = {}
    for r in range(3):
        for f in range(10):
            rows = keep[(target[keep] == r + 1) & (fold == f)]
            if rows.size not in cache:
                cache[rows.size] = draw_samples(rows.size, seed)
            out[r, f] = x[rows[cache[rows.size]]].mean(1)
    return out.transpose(4, 0, 1, 2, 3)


def _fit_parts(p):
    """Training means (bins, folds, 3, channels) and covariances (bins, folds, channels, channels)."""
    sums = p.sum(3)                                         # bins, response, fold, channels
    products = np.matmul(p.transpose(0, 1, 2, 4, 3), p).sum(1)  # bins, fold, channels, channels
    n = p.shape[3] * 9
    means = ((sums.sum(2, keepdims=True) - sums) / n).transpose(0, 2, 1, 3)
    scatter = products.sum(1, keepdims=True) - products - n * np.matmul(means.transpose(0, 1, 3, 2), means)
    return means, scatter / (3 * n)


def _accuracy(means, covariance, tests):
    """means (..., 3, c), covariance (..., c, c), tests (..., 3, n, c) -> accuracy (...)."""
    c = covariance.shape[-1]
    trace = np.trace(covariance, axis1=-2, axis2=-1)[..., None, None]
    regular = covariance + 0.01 * trace / c * np.eye(c)
    w = np.linalg.solve(regular, np.swapaxes(means, -1, -2))            # ..., c, 3
    offset = np.einsum("...kc,...ck->...k", means, w)
    score = np.matmul(tests, w[..., None, :, :]) - 0.5 * offset[..., None, None, :]
    return (score.argmax(-1) == np.arange(3)[:, None]).mean((-1, -2))


def decode(x, target, seed, chan_clusters=None):
    """Accuracy per bin (20,), and per channel cluster and bin (64, 20) when clusters are given."""
    p = pseudo_trials(x, target, seed)
    p = p - p.mean((1, 2, 3), keepdims=True)                # for numerical precision only
    means, cov = _fit_parts(p)
    tests = p.transpose(0, 2, 1, 3, 4)                       # bins, fold, response, 20, channels
    whole = _accuracy(means, cov, tests).mean(1)
    if chan_clusters is None:
        return whole
    light = np.empty((64, 20))
    for k, c in enumerate(chan_clusters):
        light[k] = _accuracy(means[..., c], cov[..., c[:, None], c], tests[..., c]).mean(1)
    return whole, light


_shared = {}


def _start(data):
    from threadpoolctl import threadpool_limits
    _shared["limit"] = threadpool_limits(1)
    _shared["data"] = data


def _job(job):
    who, analysis, seed, chan_clusters = job
    x, targets = _shared["data"][who]
    return decode(x, targets[:, analysis], seed, chan_clusters)


def decode_all(data, analyses=range(4), seed=1, chan_clusters=None, workers=4, pool=None):
    """data: list of (bins (games, channels, 20), targets). (participants, analyses, 20), and the
    searchlight (participants, analyses, 64, 20) when clusters are given."""
    jobs = [(w, a, seed, chan_clusters) for w in range(len(data)) for a in analyses]
    own = pool is None
    pool = pool or decoder_pool(data, workers)
    results = list(pool.map(_job, jobs, chunksize=8))
    if own:
        pool.shutdown()
    shape = (len(data), len(list(analyses)))
    if chan_clusters is None:
        return np.array(results).reshape(*shape, 20)
    return (np.array([r[0] for r in results]).reshape(*shape, 20),
            np.array([r[1] for r in results]).reshape(*shape, 64, 20))


def decoder_pool(data, workers=4):
    return ProcessPoolExecutor(workers, initializer=_start, initargs=(data,))


# ---------------------------------------------------------------- Bayes factors
class BayesFactor:
    """Evidence for an effect size in `interval` (or outside it) against d = 0, one-sample t-test."""
    scale = np.sqrt(2) / 2

    def __init__(self, n, parts=((0.5, np.inf),)):
        self.n = n
        self.grid = np.linspace(-20, 20, 1001)
        nodes, weights = np.polynomial.legendre.leggauss(20)
        prior = stats.cauchy(scale=self.scale)
        null = stats.t.logpdf(self.grid, n - 1)
        numerator, mass = np.zeros(self.grid.size), 0
        for low, high in parts:
            a, b = prior.cdf(low), prior.cdf(high)
            # pieces in d, fine where the likelihood is narrow; beyond d = 6 the likelihood of |t| < 20 is 0
            edges = np.unique(np.clip(np.linspace(-6, 6, 49), max(low, -6), min(high, 6)))
            for u, v in zip(edges[:-1], edges[1:]):
                d = (u + v) / 2 + (v - u) / 2 * nodes
                like = np.array([stats.nct.pdf(self.grid, n - 1, x * np.sqrt(n)) for x in d])
                like = np.nan_to_num(like)
                numerator += ((v - u) / 2 * weights * prior.pdf(d)) @ like
            mass += b - a
        self.log = CubicSpline(self.grid, np.log(np.maximum(numerator / mass, 1e-300)) - null)

    def __call__(self, x):
        """x: (participants, ...) differences from the null value."""
        x = np.asarray(x)
        t = x.mean(0) / (x.std(0, ddof=1) / np.sqrt(self.n))
        return np.exp(self.log(np.clip(t, -20, 20)))


# ---------------------------------------------------------------- the criteria of Figures 2 and 3
LOW, HIGH = 4.5, 7.5                    # the two readings of the cut ([CUT] in the claims file)


class Evidence:
    """All Bayes factors of one decoding run. `winner` is 0 or 1 per pair, the player who won more."""

    def __init__(self, accuracy, winner, tests):
        rows = np.arange(len(winner)) * 2
        self.accuracy = accuracy
        self.w, self.l = accuracy[rows + winner], accuracy[rows + 1 - winner]
        everyone, group, difference = tests
        self.all = everyone(accuracy - CHANCE)           # analyses, bins
        self.win, self.lose = group(self.w - CHANCE), group(self.l - CHANCE)
        self.diff = difference(self.w - self.l)

    def top(self, who, analysis, *phases):
        bins = [b for p in (phases or PHASES) for b in PHASES[p]]
        return float(getattr(self, who)[ANALYSES.index(analysis)][bins].max())


def _by_cut(rule):
    """Apply a rule at both cuts; where they differ the low cut is adopted ([CUT])."""
    low, high = rule(LOW), rule(HIGH)
    return {"outcome": low, "low": low, "high": high, "assumed": low != high}


def _single(outcome):
    return {"outcome": outcome, "low": outcome, "high": outcome, "assumed": False}


def judge(claim, e):
    """The criterion of a claim on Figure 2 (except the maps) or 3, applied to an Evidence."""
    yes, part, no = "reproduced", "partially_reproduced", "not_reproduced"
    present = {"fig2a-own-response-decision": ("own", "Decision"),
               "fig2a-own-response-response": ("own", "Response"),
               "fig2a-own-response-feedback": ("own", "Feedback"),
               "fig2b-opponent-response-feedback": ("opponent", "Feedback"),
               "fig2c-own-previous-decision": ("own previous", "Decision"),
               "fig2d-opponent-previous-decision": ("opponent previous", "Decision")}
    only_losers = {"fig3c-own-previous-losers-only": ("own previous", "Response"),
                   "fig3d-opponent-previous-losers-only": ("opponent previous", "Decision")}
    if claim in present:
        top = e.top("all", *present[claim])
        return {"top": top, **_by_cut(lambda cut: yes if top >= cut else no)}
    if claim == "fig2b-opponent-response-absent-before-feedback":
        top = e.top("all", "opponent", "Decision", "Response")
        return {"top": top, **_single(no if top >= LOW else yes)}
    if claim == "fig2c-own-previous-response-anecdotal":
        top = e.top("all", "own previous", "Response")
        return {"top": top, **_single(no if top <= 1 else part if top >= HIGH else yes)}
    if claim == "fig3a-own-response-both-groups":
        tops = [e.top(g, "own", p) for g in ("win", "lose") for p in ("Response", "Feedback")]
        def rule(cut):
            passing = sum(t >= cut for t in tops)
            return yes if passing == 4 else part if passing else no
        return {"top": tops, **_by_cut(rule)}
    if claim == "fig3b-opponent-response-feedback-only":
        tops = [(e.top(g, "opponent", "Feedback"), e.top(g, "opponent", "Decision", "Response")) for g in ("win", "lose")]
        return {"top": tops, **_by_cut(lambda cut: [no, part, yes][sum(a >= cut and b < cut for a, b in tops)])}
    if claim in only_losers:
        analysis, phase = only_losers[claim]
        losers, winners = e.top("lose", analysis, phase), e.top("win", analysis, phase)
        # winners without any passing bin implies none in this phase, so reading (i) covers (ii)
        return {"top": [losers, winners, e.top("win", analysis)],
                **_by_cut(lambda cut: no if losers < cut else part if winners >= cut else yes)}
    if claim == "fig3-no-group-difference":
        top, below = float(e.diff.max()), int((e.diff < 1).sum())
        return {"top": [top, below], **_single(yes if top < LOW and below > 40 else no)}
    raise KeyError(claim)


# ---------------------------------------------------------------- behaviour
def markov_accuracy(resp, windows=range(5, 101)):
    """Accuracy of the Markov chain of [S2b] for each window, over games 3 to 480."""
    return np.array([_markov(np.asarray(resp, np.int64), w) for w in windows])


@njit(cache=False)
def _markov(resp, window):
    n = resp.size
    follow = np.zeros((n, 3, 3))            # counts up to and including game i
    played = np.zeros((n, 3))
    follow[0] = 1
    played[0] = 3
    for i in range(1, n):
        follow[i] = follow[i - 1]
        played[i] = played[i - 1]
        if resp[i - 1] > 0:
            played[i, resp[i - 1] - 1] += 1
            follow[i, resp[i - 1] - 1, resp[i] - 1 if resp[i] in (1, 2) else 2] += 1
    right, counted = 0, 0
    predicted = 0                           # an unset prediction stays what it was, as in the code
    for i in range(2, n):
        if i + 1 < window + 1:
            f, m = follow[i - 1], played[i - 1]
        else:
            f, m = follow[i - 1] - follow[i - window], played[i - 1] - played[i - window]
        last = 0
        if resp[i - 1] > 0:
            last = resp[i - 1]
        elif resp[i - 2] > 0:
            last = resp[i - 2]
        elif i >= 3:
            last = resp[i - 3]
        if last > 0:
            row = f[last - 1] / m[last - 1] if m[last - 1] > 0 else np.ones(3) / 3
            predicted = np.argmax(row) + 1
        else:
            predicted = 0
        if predicted > 0:
            counted += 1
            right += predicted == resp[i]
    return right / counted
