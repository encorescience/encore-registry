"""Loading and measures for Wu, Zhou, Agrochao & Clark (2025), "Broken time-reversal symmetry in visual
motion detection", doi:10.1073/pnas.2410768122.

Sources
- DANDI:001063, version 0.250125.0601, the version the paper cites (SI Methods, "Data and code
  availability"). Turning velocity of flies shown the 24 edge-tile stimuli. Streamed, never saved.
- github.com/ClarkLabCode/TimeReversalSymmetry at COMMIT, the paper's repository (same passage). It gives the
  names S1 to S24, the edge-tile encodings, the recordings behind Figure 1 and Figure S2, and the
  responses of the authors' trained networks. Read over HTTPS into memory.

Letters (R), (M), (T4), (T5), (L), (N) are the shared methods in the header of claims/wu-2025.yaml.

Where each parameter comes from
- Response window, 0.05 s after onset to 0.05 s after offset: criterion (R); SaveTurningData.m, startTime and
  endTime. On the code's time axis (PlotTimeTraces_Nathan.m, timeX) this is samples onset+2 to onset+181 of a
  3 s stimulus at 60 Hz.
- Trials dropped near the ends of a recording: GetProcessedTrials.m and FilterStartTimes.m. A trial is
  kept when onset - 60 samples is inside the recording and onset + (longest stimulus + 2.5 s) - 30 samples
  is too (LEAD_FIGURE1: XTFlipFigure.m and XTFlipFigureSelfSymmetry.m, ttSnipShift -1000 ms). SaveTurningData.m,
  which made the values of Figures 4 iii, 5, S3 and S4, shifts by -1020 ms, 61 samples (LEAD_TILES). The first
  stimulus of an edge-tile recording starts 60 samples in, so it is dropped; the Figure 4 script keeps it.
- Choice of flies in the repository's recordings: GetResponsiveFlies.m (mean SD of turning over the last
  second of the gray periods above 40 degrees/s, mean walking above 1 mm/s, SD over |mean| above 1.5).
  The paper does not mention it. Files on DANDI hold only flies that passed it (BuildDANDIDataset.m).
- Conversion of the ball sensors to degrees/s and mm/s: ConvertMouseFromDPI.m.
"""
import hashlib
import io
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
import scipy.io
import statsmodels.api as sm
from scipy import stats
from scipy.signal import lfilter
from statsmodels.stats.multitest import multipletests

DANDISET_ID = "001063"
DANDISET_VERSION = "0.250125.0601"
API = "https://api.dandiarchive.org/api"
REPO = "ClarkLabCode/TimeReversalSymmetry"
COMMIT = "7ebd6d636450402f3fb243738fcbc12748122eb1"
RAW = f"https://raw.githubusercontent.com/{REPO}/{COMMIT}/"
LEAD_FIGURE1, LEAD_TILES = 60, 61
RATE = 60  # samples per second, in the files and in the code

# SaveDANDIData.m, all_symmetries: group g (from 0) holds stimuli S(2g+1), named Stim1, and S(2g+2), Stim2.
GROUPS = ["T", "C", "TC", "TX", "CX", "XTC", "C,T,CT", "C,XT,XCT", "T,XC,XCT", "XC,XT,CT", "nosymm_1", "nosymm_2"]
SYMMETRIES = ["T", "C", "CT", "XT", "XC", "XCT"]
VERSIONS = ["S", "S_t", "S_c", "S_ct"]  # order of the epochs, each followed by its mirror image


# --- DANDI --------------------------------------------------------------------

def assets():
    r = requests.get(f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/",
                     params={"page_size": 1000, "metadata": True}, timeout=60)
    r.raise_for_status()
    return r.json()["results"]


def onsets(epochs):
    """First sample of every epoch but the first (GetStartTimes.m)."""
    return np.flatnonzero(np.diff(epochs)) + 1


def keep(start, n, longest, lead):
    """The trials the code keeps (FilterStartTimes.m), for 0-based onsets."""
    return (start + 1 - lead > 0) & (start + 1 + round((longest + 2.5) * RATE) - 30 < n)


def trial_means(x, epochs, seconds, longest, lag=2, lead=LEAD_FIGURE1):
    """Mean turning per kept trial, by epoch. lag=2 is the code's window, lag=0 is onset to offset."""
    start = onsets(epochs)
    start = start[keep(start, len(x), longest, lead)]
    return {int(e): np.array([x[s + lag:s + lag + seconds * RATE].mean() for s in start[epochs[start] == e]])
            for e in np.unique(epochs[start])}


def read_recording(asset):
    """One NWB file, reduced: its metadata, trial means and the mean trace around the onset of each epoch."""
    urls = asset["metadata"]["contentUrl"]
    url = next(u for u in urls if "s3" in u)
    with h5py.File(remfile.File(url, _min_chunk_size=1_000_000), "r") as f:
        series = f["acquisition/TimeSeries"]
        x = series["data"][:].ravel()
        epochs = series["control"][:].astype(int)
        subject = {k: f["general/subject"][k][()].decode() for k in f["general/subject"]}
        out = {
            "path": asset["path"], "subject": subject, "identifier": f["identifier"][()].decode(),
            "session": f["session_description"][()].decode(), "start": f["session_start_time"][0].decode()[:19],
            "names": [n.decode() for n in series["control_description"][:]],
            "unit": series["data"].attrs["unit"], "rate": float(series["starting_time"].attrs["rate"]),
        }
    start = onsets(epochs)
    good = start[keep(start, len(x), 3, LEAD_TILES)]
    out.update(
        n=len(x), nan=int(np.isnan(x).sum()), low=x.min(), high=x.max(),
        digest=hashlib.sha256(x.tobytes() + epochs.tobytes()).hexdigest(),
        trials=trial_means(x, epochs, 3, 3, lead=LEAD_TILES),
        trials_first=trial_means(x, epochs, 3, 3, lead=LEAD_FIGURE1),
        trials_onset=trial_means(x, epochs, 3, 3, lag=0, lead=LEAD_TILES),
        epoch_length={int(e): np.diff(np.r_[start, len(x)])[:-1][epochs[start[:-1]] == e] for e in np.unique(epochs)},
        trace={int(e): np.mean([x[s - 60:s + 240] for s in good[epochs[good] == e]], axis=0)
               for e in np.unique(epochs[good])},
        dropped=len(start) - len(good),
        group=out["session"].split()[0], fly=out["identifier"].split()[-1],
        folder_has_group=not out["path"].split("/")[0][4:].isdigit())
    return out


def load_dandiset(workers=24):
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(read_recording, assets()))


def unique_recordings(recordings):
    """One copy of each recording, the one whose folder names the stimulus group."""
    seen = {}
    for r in sorted(recordings, key=lambda r: not r["folder_has_group"]):
        seen.setdefault(r["digest"], r)
    return sorted(seen.values(), key=lambda r: (GROUPS.index(r["group"]), r["start"], r["fly"]))


def responses(recordings, key="trials"):
    """(R): per fly and stimulus, half the response to S minus half that to its mirror image."""
    rows = []
    for r in recordings:
        g = GROUPS.index(r["group"])
        t = r[key]
        for j in (0, 1):
            first = 3 + 8 * j
            values = [(t[first + 2 * i].mean() - t[first + 2 * i + 1].mean()) / 2 for i in range(4)]
            rows.append([2 * g + 1 + j, r["fly"], r["start"]] + values)
    return pd.DataFrame(rows, columns=["stim", "fly", "start"] + VERSIONS)


# --- the paper's repository ----------------------------------------------------

def fetch(path):
    r = requests.get(RAW + urllib.parse.quote(path), timeout=120)
    r.raise_for_status()
    return r.content


def repo_paths():
    r = requests.get(f"https://api.github.com/repos/{REPO}/git/trees/{COMMIT}", params={"recursive": 1}, timeout=60)
    r.raise_for_status()
    tree = r.json()
    assert not tree["truncated"]
    return [t["path"] for t in tree["tree"]]


def published_responses(paths):
    """The per-fly responses behind Figures 4 and 5 (analysis/indfly_turning/S*.csv)."""
    names = {int(p.split("/")[-1][1:].split("_")[0]): p for p in paths
             if p.startswith("analysis/indfly_turning/S") and p.endswith(".csv")}
    return pd.concat([pd.read_csv(io.BytesIO(fetch(names[s]))).assign(stim=s) for s in sorted(names)],
                     ignore_index=True)


def encodings():
    """The unit cell of S1 to S24 (tiled_edge_stimuli.csv): array [time, space, (polarity, direction)]."""
    table = pd.read_csv(io.BytesIO(fetch("tiled_edge_stimuli.csv")))
    out = {}
    for i, row in table.iterrows():
        shape = [int(v) for v in row["Shape"].split(",")]
        out[i + 1] = np.array([int(v) for v in row["stimulus code"].strip("[]").split(",")]).reshape(*shape, 2)
    return out


def read_run(folder):
    """One run of the rig, five flies (LoadData.m, ConvertMouseFromDPI.m): turning, walking, epochs, fly id."""
    resp = scipy.io.loadmat(io.BytesIO(fetch(folder + "/respdata.mat")))["respData"].astype(float)
    stim = scipy.io.loadmat(io.BytesIO(fetch(folder + "/stimdata.mat")), variable_names=["stimData"])["stimData"]
    fly = int(scipy.io.loadmat(io.BytesIO(fetch(folder + "/runDetails.mat")))["flyId"][0, 0])
    resp[:-3, 2:] = resp[3:, 2:]          # flipToMouseDelay = 3 samples (defaultConfig.csv)
    resp, epochs = resp[:-3], stim[:-3, 2].astype(int)
    seconds = resp[:, 17][:, None] * 0.0026
    turn = lfilter([.5, .5], 1, resp[:, 2:7] / seconds / (1000 / 4 * np.pi / 360), axis=0)
    walk = lfilter([.5, .5], 1, resp[:, 7:12] / seconds / (1000 * .03937), axis=0)
    return turn, walk, epochs, fly


def responsive(turn, walk, epochs):
    """GetResponsiveFlies.m."""
    last = np.flatnonzero(np.diff(np.r_[0, (epochs == 1).astype(int)]) == -1)
    length = min(60, last[0] + 1)
    windows = [slice(i - length + 1, i + 1) for i in last]
    walking = np.mean([walk[w].mean(0) for w in windows], axis=0)
    mean = np.mean([turn[w].mean(0) for w in windows], axis=0)
    sd = np.mean([turn[w].std(0, ddof=1) for w in windows], axis=0)
    with np.errstate(divide="ignore", invalid="ignore"):
        return (sd > 40) & (walking > 1) & (sd / np.abs(mean) > 1.5)


def repo_flies(paths, experiment):
    """The flies of one experiment of raw_data/, the runs of a fly joined end to end (GetUniqueFlies.m): those the
    code keeps, those and the ones it drops, and the number of runs."""
    folders = sorted(p.rsplit("/", 1)[0] for p in paths
                     if p.startswith(f"raw_data/{experiment}/") and p.endswith("/respdata.mat"))
    with ThreadPoolExecutor(8) as pool:
        runs = list(pool.map(read_run, folders))
    kept, every = {}, {}
    for turn, walk, epochs, fly in runs:
        ok = responsive(turn, walk, epochs)
        for k in range(5):
            if walk[:, k].any():                      # a ball without a fly gives zeros throughout
                every.setdefault((fly, k), []).append((turn[:, k], epochs))
            if ok[k]:
                kept.setdefault((fly, k), []).append((turn[:, k], epochs))
    join = lambda flies: {f: (np.concatenate([a for a, _ in v]), np.concatenate([b for _, b in v]), len(v))
                          for f, v in flies.items()}
    return join(kept), join(every), len(folders)


def epoch_table(paths, experiment, fields=("epochName", "duration")):
    """What the stimulus parameters of an experiment say about its epochs (chosenparams.mat of its first run)."""
    first = min(p for p in paths if p.startswith(f"raw_data/{experiment}/") and p.endswith("/chosenparams.mat"))
    params = scipy.io.loadmat(io.BytesIO(fetch(first)), squeeze_me=True)["params"]
    return pd.DataFrame({f: list(params[f]) for f in fields if f in params.dtype.names},
                        index=np.arange(1, len(params) + 1))


# The recordings behind Figure 1 and Figure S2 (figure1.m: folder, stimulus duration in s, pairs of mirrored epochs).
EXPERIMENTS = {
    "sinusoid": ("Nathan_IsoD1/all_gliders", 1, [(2, 3)]),
    "sawtooth": ("IsoD1_margarida/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3", 2,
                 [(4, 5), (6, 7)]),                                    # stationary, jittered
    "drifting sawtooth": ("w_+;+;+(empty single)/sawtoothSpatial_stat_mov_lam45_C1_sinewave_5sec_moreVels_2_numDeg1",
                          5, [(16, 5), (4, 17)]),                      # one drift direction and its reversal
    "edges": ("Nathan_IsoD1/movingEdges_spatialTemporalIntegration", 3,
              [(6, 7), (4, 5), (10, 11), (8, 9)]),                     # light, dark, opposing, alternating
    "uneven square": ("Nathan_IsoD1/UnevenSquareGratingScreen_60px_medium_1s", 1, [(2, 3), (6, 7)]),
}


def displayed(paths, experiment):
    """What the screen showed in an experiment, by epoch: intensity 0 to 1 [frame, degree of space], from the frames
    the rig recorded (raw_data/xtplot, xtPlot.xtp: time, frame, epoch, then one value per degree; GetXtPlot.m and
    AnalyzeXtPlot.m, which plot space from left to right). Also the frame rate."""
    stimulus = EXPERIMENTS[experiment][0].split("/")[-1]
    path = next(p for p in paths if p.startswith(f"raw_data/xtplot/{stimulus}/") and p.endswith("xtPlot.xtp"))
    table = pd.read_csv(io.BytesIO(fetch(path)), header=None).to_numpy(float)
    epoch, frames = table[:, 2].astype(int), table[:, 3:]
    out = {int(e): frames[epoch == e] for e in np.unique(epoch)}
    time = table[epoch == epoch.max(), 0]          # the last epoch, shown once and without a break
    return {e: x[:, ~np.isnan(x).any(axis=0)] for e, x in out.items()}, round((len(time) - 1) / (time[-1] - time[0]))


def experiment_trials(flies, seconds, lag=2):
    """Trial means of every fly, by epoch."""
    return [trial_means(x, epochs, seconds, seconds, lag=lag) for x, epochs, _ in flies.values()]


def mirrored(trials, a, b):
    return (trials[a].mean() - trials[b].mean()) / 2


def split_metric(trials_by_fly, a, b, sign, rng):
    """XTFlipFigureSelfSymmetry.m: each fly's trials split at random into two halves, the mirrored response of
    one plus (sign=1, a stimulus equal to its reversal) or minus (sign=-1, a reversal equal to the mirror image)
    that of the other."""
    out = []
    for trials in trials_by_fly:
        halves = np.zeros((2, 2))
        for j, e in enumerate((a, b)):
            order, half = rng.permutation(trials[e]), len(trials[e]) // 2
            halves[:, j] = order[:half].mean(), order[half:2 * half].mean()
        r = (halves[:, 0] - halves[:, 1]) / 2
        out.append(r[0] + sign * r[1])
    return np.array(out)


# --- metrics and tests ---------------------------------------------------------

def ttest(values):
    values = np.asarray(values)
    return {"n": len(values), "mean": values.mean(), "sem": stats.sem(values),
            "p": stats.ttest_1samp(values, 0).pvalue}


METRICS = {  # (M): the two values of each metric, and the version of S each starts from
    "time": [("S", "S", "S_t", 1), ("S_c", "S_c", "S_ct", 1)],
    "contrast": [("S", "S", "S_c", -1), ("S_t", "S_t", "S_ct", -1)],
    "contrast-time": [("S", "S", "S_ct", 1), ("S_c", "S_c", "S_t", 1)],
}


def symmetry_names(stim):
    """The symmetries of S1 to S24 as the group name gives them, with the names of Figure 3 (TC is CT, ...)."""
    group = GROUPS[(stim - 1) // 2]
    alias = {"TC": "CT", "TX": "XT", "CX": "XC", "XTC": "XCT"}
    return set() if group.startswith("nosymm") else {alias.get(s, s) for s in group.split(",")}


def pooling(metric, stim):
    """(T5), Figure 5 legend and figure5.ipynb cell 10: sign of the second value when both are pooled, 0 if not."""
    have = symmetry_names(stim)
    same, flipped = {"time": (("C", "CT"), ("XC", "XCT")),
                     "contrast": (("T", "XCT"), ("CT", "XT")),
                     "contrast-time": (("C", "T"), ("XC", "XT"))}[metric]
    return 1 if have & set(same) else -1 if have & set(flipped) else 0


def figure4_tests(resp, stim):
    """(T4): six metrics of one stimulus, Holm-Bonferroni over the six."""
    r = resp[resp.stim == stim]
    rows = [{"metric": m, "base": base, **ttest(r[a] + sign * r[b])}
            for m, pairs in METRICS.items() for base, a, b, sign in pairs]
    out = pd.DataFrame(rows)
    out["p_holm"] = multipletests(out.p, method="holm")[1]
    return out


def holm_six(p):
    """Holm-Bonferroni with the number of tests set to 6, reading (ii) of (T5)."""
    p = np.asarray(p, float)
    order = np.argsort(p)
    adjusted = np.minimum(np.maximum.accumulate(p[order] * (6 - np.arange(len(p)))), 1)
    out = np.empty(len(p))
    out[order] = adjusted
    return out


def measurements(resp, counts, average_within_fly=False):
    """(T5) and (L): the 32 measurements of each metric, with their tests, net edge counts and values."""
    rows = []
    for stim in range(1, 25):
        r = resp[resp.stim == stim]
        light, dark = counts[stim]
        base_counts = {"S": (light, dark), "S_c": (dark, light), "S_t": (-dark, -light)}
        for metric, pairs in METRICS.items():
            values = [np.asarray(r[a] + sign * r[b]) for _, a, b, sign in pairs]
            pool = pooling(metric, stim)
            if pool:
                both = [values[0], pool * values[1]]
                merged = np.mean(both, axis=0) if average_within_fly else np.concatenate(both)
                parts = [("S", merged)]
            else:
                parts = [(pairs[0][0], values[0]), (pairs[1][0], values[1])]
            for base, v in parts:
                rows.append({"stim": stim, "base": base, "metric": metric, "pooled": bool(pool), **ttest(v),
                             "net_light": base_counts[base][0], "net_dark": base_counts[base][1], "values": v,
                             **{s: int(s in symmetry_names(stim)) for s in SYMMETRIES}})
    out = pd.DataFrame(rows)
    out["label"] = "S" + out.stim.astype(str) + out.base.str[1:]
    out["p_i"] = out["p_ii"] = np.nan
    for stim, idx in out.groupby("stim").groups.items():
        out.loc[idx, "p_i"] = multipletests(out.loc[idx, "p"], method="holm")[1]
        out.loc[idx, "p_ii"] = holm_six(out.loc[idx, "p"])
    return out


def linear_model(m, kind, on="values"):
    """(L): ordinary least squares on the individual values (or on="means"), and the r2 the figures print."""
    m = m.reset_index(drop=True)
    columns = ["net_light", "net_dark"] if kind == "edges" else SYMMETRIES
    X = m[columns].astype(float)
    sign = np.ones(len(m)) if kind == "edges" else np.where(m["mean"] < 0, -1.0, 1.0)
    if kind == "symmetries":
        X = sm.add_constant(X)
    if on == "values":
        n = m["values"].map(len).to_numpy()
        fit = sm.OLS(np.concatenate([s * v for s, v in zip(sign, m["values"])]),
                     X.loc[np.repeat(np.arange(len(m)), n)].reset_index(drop=True)).fit()
    else:
        fit = sm.OLS(sign * m["mean"], X).fit()
    r2 = stats.linregress(fit.predict(X), sign * m["mean"]).rvalue ** 2
    return fit, r2


# --- edge-tile stimuli -----------------------------------------------------------

def net_edges(cell):
    """Net (rightward minus leftward) light and dark edges of a unit cell."""
    return tuple(int(cell[..., 1][cell[..., 0] == p].sum()) for p in (1, -1))


def transform(cell, name):
    """Reversals of an encoding (SI Methods, Making a suite of stimuli)."""
    out = cell.copy()
    if "C" in name:
        out[..., 0] *= -1
    if "T" in name:                      # order in time, polarity and direction all reverse
        out = -out[::-1]
    if "X" in name:                      # order in space and direction reverse
        out = out[:, ::-1].copy()
        out[..., 1] *= -1
    return out


def symmetries_of(cell):
    """The reversals that return the same stimulus at some shift of the unit cell."""
    shifts = [np.roll(cell, (i, j), axis=(0, 1)) for i in range(cell.shape[0]) for j in range(cell.shape[1])]
    return {n for n in ["T", "C", "X", "CT", "XT", "XC", "XCT"]
            if any(np.array_equal(transform(cell, n), s) for s in shifts)}


def movie(cell, size=16):
    """One period of the stimulus as contrast +-1, [time, space], size x size samples per tile, an edge crossing
    its tile in the time of the tile. Samples are taken at tile positions (i + 0.5) / size, with a tie on the
    edge itself avoided, so that reversing the array reverses the stimulus exactly."""
    m, n, _ = cell.shape
    u = (np.arange(size) + 0.5) / size
    v = (np.arange(2 * size) + 0.5) / (2 * size)     # twice as fine in space: no sample falls on an edge
    out = np.zeros((m * size, n * 2 * size))
    for i in range(m):
        for j in range(n):
            polarity, direction = cell[i, j]
            position = v if direction == 1 else 1 - v
            passed = position[None, :] < u[:, None]
            out[i * size:(i + 1) * size, j * 2 * size:(j + 1) * 2 * size] = np.where(passed, polarity, -polarity)
    return out


# --- trained networks: the authors' stored outputs ----------------------------------

TRAINING = ["natural", "contrast reversed", "phase randomized", "Gaussian"]
STIMULI = ["light edges", "sawtooth", "S14"]
CONTRASTS = {"light edges": [.02, .05, .1, .2, .4], "sawtooth": [.05, .08, .1, .12, .16, .18, .2],
             "S14": [.05, .1, .2, .3, .4]}


def network_outputs():
    """Mean responses of the authors' 500 networks per architecture and training set, and the r2 of those kept
    (raw_data/variables; figure6.ipynb and figure7.ipynb read the same files). As in figure7.ipynb, networks
    trained on phase randomized scenes are read from the *_test_phase_randomized files."""
    names = {"light edges": "moving_edges_results_all", "sawtooth": "sawtooth_results_all",
             "S14": "stimulus_1420_results_all_xtess12"}
    keys = {"natural": "natural", "contrast reversed": "inverted", "phase randomized": "phase_random",
            "Gaussian": "gaussian"}
    wanted = {(s, k): f"{n}{k}.npy" for s, n in names.items() for k in ("", "_test_phase_randomized")}
    wanted |= {(t, c, l): f"R_performance_array_{k}_C{c}_D{l}_thres0.8.npy"
               for t, k in keys.items() for c in (2, 4) for l in (1, 2, 3, 4)}
    with ThreadPoolExecutor(8) as pool:
        content = pool.map(lambda f: np.load(io.BytesIO(fetch("raw_data/variables/" + f))), wanted.values())
    return dict(zip(wanted, content))


def network_metric(outputs, stimulus, training="natural", channels=2, layers=1, contrast=.05, kept=True):
    """(N): R_M[S] + R_M[S_t] of each network with test r2 of 0.8 or more. For edges, the reversal of light edges is
    dark edges the other way, so the metric is the light minus the dark response, at 60 degrees/s. The sawtooth
    and S14 equal their reversal, so it is twice the response."""
    d, c, l = TRAINING.index(training), (2, 4).index(channels), layers - 1
    if training == "phase randomized":
        assert contrast == .05               # the only contrast stored for these networks
        a = outputs[stimulus, "_test_phase_randomized"][0, c, l]
        a = a[1, 0] if stimulus == "light edges" else a[0]
    else:
        a = outputs[stimulus, ""][d, c, l, CONTRASTS[stimulus].index(contrast)]
        a = a[5] if stimulus == "light edges" else a
    metric = a[:, 0] - a[:, 1] if stimulus == "light edges" else 2 * a[:, 0]
    return metric[outputs[training, channels, layers][:, 0].astype(int) - 1] if kept else metric


# --- motion estimators of SI Appendices 1 and 2 ---------------------------------------
# Stimuli are one period of an edge-tile movie [time, space], so all filters are circular and the averages are
# over a whole period. The widths and time constants are standard choices; the result does not depend on them.

SIGMA, OFFSET, TAU = 4, 4, 8   # samples: Gaussian width, half the distance between the two inputs, time constant


def _filter(movie, offset, temporal, sigma=SIGMA, tau=TAU):
    """H(x, t) = g(x + offset) f(t), Appendix 2: g a Gaussian, f a first-order high or low pass filter."""
    k = 2 * np.pi * np.fft.fftfreq(movie.shape[1])
    w = 2 * np.pi * np.fft.fftfreq(movie.shape[0])
    low = 1 / (1 + 1j * w * tau)
    f = {"high": 1 - low, "low": low}[temporal]
    H = f[:, None] * np.exp(-(k * sigma) ** 2 / 2 + 1j * k * offset)[None, :]
    if movie.shape[0] % 2 == 0:              # keep the output of the filter real
        H[movie.shape[0] // 2] = H[movie.shape[0] // 2].real
    return np.fft.ifft2(np.fft.fft2(movie) * H).real


def correlator(movie):
    """Hassenstein-Reichardt correlator with the example kernel of Appendix 2, rightward positive."""
    h11, h22 = _filter(movie, -OFFSET, "high"), _filter(movie, OFFSET, "low")
    h21, h12 = _filter(movie, OFFSET, "high"), _filter(movie, -OFFSET, "low")
    return np.mean(h21 * h12 - h11 * h22)


def motion_energy(movie):
    """Motion energy model built from the same four filters, Appendix 2, rightward positive."""
    h11, h22 = _filter(movie, -OFFSET, "high"), _filter(movie, OFFSET, "low")
    h21, h12 = _filter(movie, OFFSET, "high"), _filter(movie, -OFFSET, "low")
    return np.mean((h11 - h22) ** 2 + (h12 + h21) ** 2 - (h11 + h22) ** 2 - (h12 - h21) ** 2)


def _gradients(movie, sigma):
    """Space derivative and time derivative, both by central differences (symmetric in time)."""
    if sigma:
        k = 2 * np.pi * np.fft.fftfreq(movie.shape[1])
        movie = np.fft.ifft(np.fft.fft(movie, axis=1) * np.exp(-(k * sigma) ** 2 / 2), axis=1).real
    return [(np.roll(movie, -1, axis) - np.roll(movie, 1, axis)) / 2 for axis in (1, 0)]


def optimized_gradient(movie, constant=0.1):
    """Potters and Bialek's estimate as Appendix 1 writes it, with W the spatially smoothed stimulus; the sign is
    set so that rightward is positive."""
    dx, dt = _gradients(movie, SIGMA)
    return np.mean(-(dx * dt).sum(1) / (constant + (dx ** 2).sum(1)))


def lucas_kanade(movie):
    """Lucas-Kanade in one dimension, Appendix 1. A frame without any spatial gradient has no estimate."""
    dx, dt = _gradients(movie, 0)
    power = (dx ** 2).sum(1)
    ok = power > 0
    return np.mean(-(dx * dt).sum(1)[ok] / power[ok]) if ok.any() else np.nan


def triple_correlator(movie, dx=8, dt=8):
    """A mirror antisymmetric third-order estimator: the mean product of three points, two at one time and one of
    the two places again dt later, minus the same with space mirrored. Appendix 2 gives no example; this form is
    chosen here."""
    def product(m):
        right = np.roll(m, -dx, 1)
        return np.mean(m * right * np.roll(right, -dt, 0))
    return product(movie) - product(movie[:, ::-1])
