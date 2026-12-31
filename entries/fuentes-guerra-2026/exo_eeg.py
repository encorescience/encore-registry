"""EEG of the exogenous retro-cue experiment of Fuentes-Guerra Toral et al. (2026), eNeuro,
doi:10.1523/eneuro.0076-26.2026: reading OpenNeuro ds007180, snapshot 1.0.0, and the decoding and ERP measures.

Each participant has one BrainVision recording (63 channels, 500 Hz, 32-bit floats). `process` streams one
recording into memory, cuts the epochs and lets the raw data go; nothing is written to disk.

Where the choices come from (each is in the claims' criteria unless another source is named):

- Epochs, demeaning, every second sample, interpolated channels: Methods, EEG data acquisition and preprocessing,
  and get_1 / get_1_1 (`INTERPOLATE` is their list).
- 50 components fitted on the cue epochs of all 804 trials, after a first rejection of trials: get_2.
- Baseline -250 to 0 ms, 30 Hz low-pass, covariance over the training trials plus 1e-6 on its diagonal: get_6 and
  Methods, ERPs. The low-pass is FieldTrip's default, a sixth-order two-pass Butterworth filter on the epoch.
- Balanced draw of trials, leave-one-out Mahalanobis distances, nonmatching minus matching: Methods, MVPA, and get_6.
- Cluster test: Methods, Cluster-based permutation tests, and GA_6 (sign flips, as the test is against zero).

Assumptions, because the authors chose by eye and the lists are not deposited (claims file, "Left open"):

- Eye components: those whose time course correlates at |r| >= EYE_R with the mean of Fp1 and Fp2 (blinks) or with
  F7 minus F8 (horizontal eye movements), both filtered at 1 to 10 Hz (the band MNE uses to find eye components),
  over the trials the ICA was fitted on. There is no EOG channel.
- Rejected trials: see `reject`; one threshold for all participants, set so that the mean number of trials left is the
  770 the Methods report for the cue epochs, and 727 for the probe epochs.
- The first rejection of trials, before the ICA, is by eye in get_2. PRE_Z drops only gross outliers there, and the
  notebook also shows a stricter one (4).
- sub-28: get_1 lists Fp1, C2 and FT9 as noisy but its code replaces FT9 alone, and so does `INTERPOLATE`. Fp1 is part of
  the blink proxy, so the notebook also names the participants in whom a proxy from Fp2 alone would remove other components.
- Picard fits the likelihood that runica (infomax) climbs, with the same nonlinearity, to a stricter tolerance.
"""
import json
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor

import numba as nb
import numpy as np
import pandas as pd
from scipy import signal, stats

DATASET, VERSION = "ds007180", "1.0.0"
FS = 250
POSTERIOR = ["Pz", "P3", "P5", "P7", "P4", "P6", "P8", "Oz", "O1", "O2", "POz", "PO3", "PO4", "PO7", "PO8"]
LEFT_CUE, RIGHT_CUE = (10, 40, 60, 80), (20, 30, 50, 70)
CONGRUENT, INCONGRUENT = (10, 20, 50, 80), (30, 40, 60, 70)
EYE_R = 0.5
CUE_WINDOW, PROBE_WINDOW = (-0.5, 1.5), (-0.5, 2.0)

# get_1_prd_eeg_cutOutAndPreprocess_adapted.m, in its order: participant -> (noisy channel, channels averaged)
INTERPOLATE = {
    4: [("P3", ["P1", "P5"])], 5: [("Fz", ["F1", "F2"])], 7: [("TP10", ["TP8", "T8"])],
    10: [("CP3", ["CP5", "CP1"]), ("TP10", ["TP8", "P8"])], 13: [("F4", ["F2", "F6"])],
    14: [("FT7", ["FT9", "FC5"]), ("PO7", ["O1", "P7"])], 20: [("FT10", ["FT8", "F8"])],
    21: [("F5", ["F3", "F7"]), ("C2", ["CPz", "C4"]), ("F2", ["Fz", "F4"])], 22: [("FC5", ["FT7", "FC3"])],
    23: [("TP7", ["TP9", "CP5"]), ("C3", ["C5", "C1"])],
    24: [("POz", ["Pz", "Oz"]), ("CPz", ["CP1", "CP2"]), ("P1", ["P3", "Pz"])], 28: [("FT9", ["FT7", "F7"])],
    31: [("T7", ["FT7", "TP7"]), ("TP9", ["TP7"]), ("TP8", ["CP6", "P8"]), ("Pz", ["CPz", "P1"])],
    32: [("Oz", ["O1", "O2"]), ("T8", ["C6", "TP8"]), ("FT8", ["FC6", "F8"])]}

# get_6_cr_topography_decoding_animatevsinanimate_adapted.m, in channel order (Cz is the reference and has no data)
NEIGHBOURS = """AF3|F1 F2|F1 F5|F5|FT7|FT7 FC3|C1 F1|C5 C1|C5|TP7|TP7 CP3|CP3 CPz|P1 P2|P1 P5|P5|PO3|POz|PO4|P2 P6|P6|TP8|
CP4 TP8|CPz CP4|C2 C6|C6|FT8|FC4 FT8|FC4|F2 F6|F6|AF4|Fp1 F7|Fp1|Fz|F3 Fz|F7 F3|FT9 FC5|FC5 FC1|C3 Cz|T7 C3|TP9 CP5|CP5 CP1|
P3 Pz|P7 P3|O1 P7|O1|Pz Oz|O2|O2 P8|P4 P6|POz CPz|Cz Pz|CP2 CP6|CP6 TP10|C4 T8|Cz C4|FC2 FC6|FC6 FT10|F4 F8|Fp2 F8|Fp2 F4|
Fz F4|FC1 FC2""".replace("\n", "").split("|")


def snapshot():
    """The files of the pinned snapshot: name -> size, id and the address pinned to the snapshot."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
             % (DATASET, VERSION))
    request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json", "User-Agent": "python"})
    with urllib.request.urlopen(request) as response:
        files = json.load(response)["data"]["snapshot"]["files"]
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0]} for f in files}


def text(files, name):
    with urllib.request.urlopen(files[name]["url"]) as response:
        return response.read().decode()


def stem(sub):
    return f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-exo_run-01_"


def events(files, sub):
    """Sample (from 1) and trigger code of every stimulus marker."""
    table = pd.read_csv(files[stem(sub) + "events.tsv"]["url"], sep="\t")
    table = table[table.trial_type.str.fullmatch(r"S\d+")].copy()
    table["code"] = table.trial_type.str[1:].astype(int)
    return table.reset_index(drop=True)


def channel_names(files, sub):
    return pd.read_csv(files[stem(sub) + "channels.tsv"]["url"], sep="\t").name.tolist()


def _range(url, first, last, tries=5):
    for attempt in range(tries):
        try:
            request = urllib.request.Request(url, headers={"Range": f"bytes={first}-{last}"})
            with urllib.request.urlopen(request, timeout=60) as response:
                data = response.read()
            if len(data) == last - first + 1:
                return data
        except OSError:
            if attempt == tries - 1:
                raise
    raise OSError("short read")


def read_raw(files, sub, connections=6, block=8 << 20):
    """The whole recording, samples by channels, in microvolts (32-bit floats, resolution 1 in the header)."""
    entry = files[stem(sub) + "eeg.eeg"]
    out = np.empty(entry["size"] // 4, np.float32)
    view = memoryview(out).cast("B")

    def fetch(first):
        last = min(first + block, entry["size"]) - 1
        view[first:last + 1] = _range(entry["url"], first, last)

    with ThreadPoolExecutor(connections) as pool:
        list(pool.map(fetch, range(0, entry["size"], block)))
    return out.reshape(-1, 63)


def epochs(raw, samples, window, names, sub):
    """Trials by channels by time at 250 Hz, demeaned, noisy channels replaced. `samples` count from 1."""
    first, last = int(round(window[0] * 500)), int(round(window[1] * 500))
    out = np.empty((len(samples), 63, (last - first + 1) // 2), np.float32)
    for i, s in enumerate(samples):
        piece = raw[s - 1 + first:s - 1 + last].T.astype(np.float64)
        out[i] = (piece - piece.mean(1, keepdims=True))[:, ::2]
    at = {n: i for i, n in enumerate(names)}
    for bad, good in INTERPOLATE.get(sub, []):
        out[:, at[bad]] = out[:, [at[g] for g in good]].mean(1)
    return out, window[0] + np.arange(out.shape[2]) / FS


def lowpass(x, cut=30):
    b, a = signal.butter(6, cut / (FS / 2))
    return signal.filtfilt(b, a, x, axis=-1).astype(np.float32)


def bandpass(x, low, high):
    sos = signal.butter(4, [low / (FS / 2), high / (FS / 2)], "bandpass", output="sos")
    return signal.sosfiltfilt(sos, x, axis=-1).astype(np.float32)


def baseline(x, times, window=(-0.25, 0.0)):
    inside = (times >= window[0] - 1e-9) & (times <= window[1] + 1e-9)
    return x - x[..., inside].mean(-1, keepdims=True)


def outlyingness(x):
    """How far a trial's variance lies above the participant's typical trial: the largest, over channels, of the
    robust z of the log variance (median and 1.4826 MAD over trials, per channel)."""
    v = np.log(x.var(-1) + 1e-12)
    centre = np.median(v, 0)
    spread = 1.4826 * np.median(np.abs(v - centre), 0)
    return ((v - centre) / spread).max(1)


def ica(x, components=50):
    """Infomax components of trials by channels by time. Returns the unmixing matrix (from channels) and the mixing."""
    from picard import picard
    flat = x.transpose(1, 0, 2).reshape(63, -1).astype(np.float64)
    flat = flat[:, ::2]                                     # 125 Hz is enough to estimate 50 components
    flat -= flat.mean(1, keepdims=True)
    values, vectors = np.linalg.eigh(np.cov(flat))
    order = np.argsort(values)[::-1][:components]
    white = (vectors[:, order] / np.sqrt(values[order])).T
    _, w, _ = picard(white @ flat, ortho=False, extended=False, whiten=False, centering=False, max_iter=300, tol=1e-4,
                     w_init=np.eye(components))              # starts at the identity, as runica does: no random draw
    unmix = w @ white
    return unmix, np.linalg.pinv(unmix)


def eye_components(x, unmix, names, threshold=EYE_R, blink=("Fp1", "Fp2")):
    """Correlation of each component with the blink and horizontal eye movement proxies, and those over threshold."""
    at = {n: i for i, n in enumerate(names)}
    flat = bandpass(x, 1, 10).transpose(1, 0, 2).reshape(63, -1).astype(np.float64)
    source = unmix @ flat
    proxies = np.stack([flat[[at[b] for b in blink]].mean(0), flat[at["F7"]] - flat[at["F8"]]])
    r = np.abs(np.corrcoef(np.vstack([source, proxies]))[:-2, -2:])
    return r, np.flatnonzero((r >= threshold).any(1))


def remove(x, unmix, mix, parts):
    if len(parts) == 0:
        return x
    clean = np.eye(63) - mix[:, parts] @ unmix[parts]
    return np.einsum("ij,njt->nit", clean.astype(np.float32), x, optimize=True)


@nb.njit(cache=False, fastmath=True)
def _loo_time(d, labels):
    """Leave-one-out Mahalanobis distances of every trial at one time point: to the other class minus to its own.
    The covariance is that of all training trials (class means not removed), as get_6 computes it."""
    n, c = d.shape
    out = np.empty(n)
    total = np.zeros(c); sums = np.zeros((2, c)); counts = np.zeros(2)
    for i in range(n):
        for j in range(c):
            total[j] += d[i, j]
            sums[labels[i], j] += d[i, j]
        counts[labels[i]] += 1
    scatter = np.zeros((c, c))
    grand = total / n
    for i in range(n):
        for j in range(c):
            for k in range(j + 1):
                scatter[j, k] += (d[i, j] - grand[j]) * (d[i, k] - grand[k])
    low = np.empty((c, c))
    for i in range(n):
        own = labels[i]
        f = n / (n - 1.0)
        for j in range(c):
            dj = d[i, j] - grand[j]
            for k in range(j + 1):
                low[j, k] = (scatter[j, k] - f * dj * (d[i, k] - grand[k])) / (n - 2.0)
            low[j, j] += 1e-6
        for j in range(c):                                   # Cholesky factor in place
            for k in range(j + 1):
                s = low[j, k]
                for m in range(k):
                    s -= low[j, m] * low[k, m]
                low[j, k] = np.sqrt(s) if j == k else s / low[k, k]
        dist = np.zeros(2)
        for g in range(2):
            y = np.empty(c)
            for j in range(c):
                centre = (sums[g, j] - (d[i, j] if g == own else 0.0)) / (counts[g] - (1 if g == own else 0))
                s = d[i, j] - centre
                for m in range(j):
                    s -= low[j, m] * y[m]
                y[j] = s / low[j, j]
                dist[g] += y[j] * y[j]
        out[i] = np.sqrt(dist[1 - own]) - np.sqrt(dist[own])
    return out


@nb.njit(cache=False, parallel=True)
def decode(d, labels):
    """Mean over trials of the distance difference, at each time. `d` is trials by channels by time (float64)."""
    out = np.empty(d.shape[2])
    for t in nb.prange(d.shape[2]):
        out[t] = _loo_time(d[:, :, t].copy(), labels).mean()
    return out


def laplacian(names, order=2, smoothing=1e-5, terms=20):
    """Surface Laplacian by spherical splines (Perrin et al., 1989), as ft_scalpcurrentdensity computes it with the
    order 2 of get_6_cr_topography. Electrode positions from MNE's easycap-M1 template. Channels by channels."""
    import mne
    place = mne.channels.make_standard_montage("easycap-M1").get_positions()["ch_pos"]
    xyz = np.array([place[n] for n in names])
    xyz = xyz / np.linalg.norm(xyz, axis=1, keepdims=True)
    cosine = np.clip(xyz @ xyz.T, -1, 1)
    k = np.arange(1, terms + 1)
    legendre = np.stack([np.polynomial.legendre.Legendre.basis(n)(cosine) for n in k])
    g = np.tensordot((2 * k + 1) / (k * (k + 1.0)) ** order, legendre, 1) / (4 * np.pi)
    h = np.tensordot((2 * k + 1) / (k * (k + 1.0)) ** (order - 1), legendre, 1) / (4 * np.pi)
    inverse = np.linalg.inv(g + smoothing * np.eye(len(names)))
    ones = inverse.sum(0)
    weights = inverse - np.outer(inverse.sum(1), ones) / ones.sum()
    return (h @ weights).astype(np.float32)


KEEP = (-0.25, 1.5)           # get_6: epoch_lat
MAP = (0.07, 0.58)            # 128 to 520 ms with the 50 ms the moving mean needs on each side
PRE_Z = 6.0                   # first rejection, before the ICA (by eye in get_2): only gross outliers


def process(files, sub, eye=(EYE_R, 0.3, 0.7), pre_z=(PRE_Z, 4.0)):
    """One recording: cleaned epochs reduced to what the claims use, and each trial's outlyingness in the three bands.
    The first of `eye` and of `pre_z` is the main reading. The others give the variants "eye0.3", "eye0.7" (components
    at another threshold) and "pre4.0" (ICA after a stricter first rejection of trials)."""
    names, table = channel_names(files, sub), events(files, sub)
    cue, probe = table[table.code % 10 == 2], table[table.code % 10 == 3]
    raw = read_raw(files, sub)
    info = {"sub": sub, "samples": len(raw), "nan": int(np.isnan(raw).sum()), "sd_uV": float(np.median(raw[::50].std(0))),
            "digest": zlib.crc32(raw[100_000:110_000].tobytes())}
    x, times = epochs(raw, cue["sample"].to_numpy(), CUE_WINDOW, names, sub)
    y, ptimes = epochs(raw, probe["sample"].to_numpy(), PROBE_WINDOW, names, sub)
    del raw
    single = np.flatnonzero(cue.code.to_numpy() < 90)
    post = [names.index(c) for c in POSTERIOR]
    inside = (times >= KEEP[0] - 1e-9) & (times <= KEEP[1] + 1e-9)
    mapped = (times >= MAP[0] - 1e-9) & (times <= MAP[1] + 1e-9)
    finish = lambda z: baseline(lowpass(z), times)
    spread = lambda z: np.stack([outlyingness(z), outlyingness(bandpass(z, 4, 7)), outlyingness(bandpass(z, 8, 30))], 1)
    out = {"info": info, "cue_code": cue.code.to_numpy() - 2, "probe_code": probe.code.to_numpy() - 3, "names": names,
           "times": times[inside], "map_times": times[mapped], "probe_times": ptimes}
    size = outlyingness(x)
    for z in pre_z:
        first = size < z
        unmix, mix = ica(x[first])
        r, parts = eye_components(x[first], unmix, names, eye[0])
        chosen = {"" if z == pre_z[0] else f"pre{z}": parts}
        if z == pre_z[0]:
            fp2 = eye_components(x[first], unmix, names, eye[0], blink=("Fp2",))[1]
            info |= {"ica_trials": int(first.sum()), "r_blink": float(r[:, 0].max()), "r_horizontal": float(r[:, 1].max()),
                     "removed": parts.tolist(), "removed_n": len(parts),
                     "removed_other": [int((r >= e).any(1).sum()) for e in eye[1:]], "removed_fp2": fp2.tolist()}
            chosen |= {f"eye{e}": np.flatnonzero((r >= e).any(1)) for e in eye[1:]}
            lap = laplacian(names)
            out["laplacian"] = finish(remove(np.einsum("ij,njt->nit", lap, x[single], optimize=True), unmix, mix, parts))[..., mapped]
        else:
            info |= {f"ica_trials_pre{z}": int(first.sum()), f"removed_n_pre{z}": len(parts)}
        for name, these in chosen.items():
            tail = "_" + name if name else ""
            clean, probes = remove(x, unmix, mix, these), remove(y, unmix, mix, these)
            if not name.startswith("eye"):                   # the variants of the eye threshold keep the main trials
                out["out_cue" + tail], out["out_probe" + tail] = spread(clean), spread(probes)
            clean = finish(clean[single])
            out["posterior" + tail] = clean[:, post][..., inside]
            if not name.startswith("pre"):
                out["scalp" + tail] = clean[..., mapped]
            out["probe" + tail] = baseline(lowpass(probes[:, post].mean(1)), ptimes)
    return out


def threshold_for(outlying, target):
    """The one threshold, for all participants, at which the mean number of trials left is `target`."""
    worst = [o.max(1) for o in outlying]
    lo, hi = 0.0, 50.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if np.mean([(w < mid).sum() for w in worst]) < target else (lo, mid)
    return hi


def decode_trials(d, labels):
    """Each trial's distance difference, averaged over the times given."""
    return np.mean([_loo_time(d[:, :, t].copy(), labels) for t in range(d.shape[2])], 0)


def balanced(groups, rng):
    """Equal numbers of trials drawn without replacement from each group of trial indices, sorted."""
    n = min(len(g) for g in groups)
    return np.sort(np.concatenate([rng.choice(g, n, replace=False) for g in groups]))


def moving_mean(x, ms=100, fs=FS):
    """MATLAB's smoothdata(..., 'movmean', k): a centred window that shrinks at the edges (GA_6)."""
    k = int(round(ms / (1000 / fs)))
    before, after = k // 2, (k - 1) // 2                     # for even k the window holds one more sample before
    n = x.shape[-1]
    total = np.concatenate([np.zeros(x.shape[:-1] + (1,)), np.cumsum(x, -1)], -1)
    lo, hi = np.maximum(np.arange(n) - before, 0), np.minimum(np.arange(n) + after + 1, n)
    return (total[..., hi] - total[..., lo]) / (hi - lo)


def cluster_test(x, times, window, seed, permutations=10_000, alpha=0.05):
    """Clusters of a one-sample test against zero (participants by time), sum of t, null of the largest cluster
    from sign flips. p is one-sided per tail, (count + 1) / (permutations + 1)."""
    inside = (times >= window[0] - 1e-9) & (times <= window[1] + 1e-9)
    y, at = x[:, inside], times[inside]
    n = len(y)
    limit = stats.t.ppf(1 - alpha / 2, n - 1)
    flips = np.random.default_rng(seed).integers(0, 2, (permutations, n)) * 2.0 - 1
    total = flips @ y
    square = (y ** 2).sum(0)
    t_null = total / n / np.sqrt((square - total ** 2 / n) / (n - 1) / n)
    mass = _largest(t_null, limit)
    t = y.mean(0) / (y.std(0, ddof=1) / np.sqrt(n))
    out = []
    for sign, name in ((1, "positive"), (-1, "negative")):
        over = np.concatenate([[0], (sign * t > limit).astype(int), [0]])
        starts, ends = np.flatnonzero(np.diff(over) == 1), np.flatnonzero(np.diff(over) == -1) - 1
        for i, j in zip(starts, ends):
            m = np.abs(t[i:j + 1].sum())
            out.append({"sign": name, "start_ms": at[i] * 1000, "end_ms": at[j] * 1000, "sum_t": sign * m,
                        "p": ((mass[:, 0 if sign > 0 else 1] >= m).sum() + 1) / (permutations + 1)})
    return pd.DataFrame(out, columns=["sign", "start_ms", "end_ms", "sum_t", "p"]).sort_values("p", ignore_index=True)


@nb.njit(cache=False)
def _largest(t, limit):
    out = np.zeros((len(t), 2))
    for i in range(len(t)):
        run = 0.0; side = 0
        for v in t[i]:
            now = 1 if v > limit else -1 if v < -limit else 0
            run = run + abs(v) if now == side and now != 0 else (abs(v) if now else 0.0)
            side = now
            if now:
                k = 0 if now > 0 else 1
                out[i, k] = max(out[i, k], run)
    return out


def seed_of(claim):
    return zlib.crc32(b"fuentes-guerra-2026/" + claim.encode())


# --- the claims' measures over participants ------------------------------------------------------

ANIMATE = ((1, 900), (2001, 2183), (5001, 5209))


def cued_animacy(rows):
    """1 when the image on the cued side is animate, 0 when inanimate (ranges of get_6), for single-cue trials."""
    image = np.where(rows.leftRight == 1, rows.image_right, rows.image_left)
    return np.any([(image >= a) & (image <= b) for a, b in ANIMATE], 0).astype(np.int64)


def draw(person, keep, rng):
    """Balanced draw over animate or inanimate by left or right cue, among the single-cue trials in `keep`."""
    groups = [np.flatnonzero(keep & (person["animate"] == a) & (person["right"] == r)) for a in (1, 0) for r in (0, 1)]
    return balanced(groups, rng)


def decoding_curves(people, keep, seed, data="posterior", by_side=False, rate=FS, span=None):
    """Participants by time, and the times: animacy decoding of the cued item, in units of distance. `span` limits the
    decoding to some times (s); each time is decoded by itself, so the values are those of the whole. `by_side=True`
    decodes left-cue and right-cue trials apart and averages them; `(0,)` or `(1,)` gives one side of the same draw."""
    rng = np.random.default_rng(seed)
    rows = []
    for person, k in zip(people, keep):
        x, times = person[data], person["times"]
        if rate != FS:                                       # get_6 resamples to 128 Hz
            x = signal.resample_poly(x, 64, 125, axis=-1, padtype="line")
            times = times[0] + np.arange(x.shape[-1]) / rate
        if span:
            use = (times >= span[0] - 1e-9) & (times <= span[1] + 1e-9)
            x, times = x[..., use], times[use]
        chosen = draw(person, k, rng)
        sides = (0, 1) if by_side is True else by_side       # the sides decoded apart and averaged, 0 left and 1 right
        parts = [chosen[person["right"][chosen] == r] for r in sides] if sides else [chosen]
        rows.append(np.mean([decode(x[p].astype(np.float64), person["animate"][p]) for p in parts], 0))
    return np.array(rows), times


def searchlight(people, keep, seed, data="scalp", by_side_balance=True, rate=FS):
    """Participants by electrodes by time, with the neighbour list of get_6_cr_topography."""
    rng = np.random.default_rng(seed)
    out = []
    for person, k in zip(people, keep):
        names = person["names"]
        if by_side_balance:
            chosen = draw(person, k, rng)
        else:
            chosen = balanced([np.flatnonzero(k & (person["animate"] == a)) for a in (1, 0)], rng)
        x, y = person[data][chosen].astype(np.float64), person["animate"][chosen]
        if rate != FS:
            x = signal.resample_poly(x, 64, 125, axis=-1, padtype="line")
        if data == "laplacian":                              # the 1e-6 on the diagonal is meant for microvolts
            x = x / x.std()
        rows = []
        for i, name in enumerate(names):
            use = [j for j, other in enumerate(names) if j == i or other in NEIGHBOURS[i].split()]
            rows.append(decode(x[:, use], y))
        out.append(rows)
    return np.array(out)


def best_cluster(table, sign, start, end):
    """The cluster of this sign with the smallest p among those that overlap start to end, or None."""
    hit = table[(table.sign == sign) & (table.end_ms >= start) & (table.start_ms <= end)]
    return None if hit.empty else hit.sort_values("p").iloc[0]


def judge(table, sign, start, end, tol_start, tol_end, level=0.05):
    """The criteria's rule for a cluster claim."""
    c = best_cluster(table, sign, start, end)
    if c is None or c.p >= level:
        return "not_reproduced"
    inside = abs(c.start_ms - start) <= tol_start and abs(c.end_ms - end) <= tol_end
    return "reproduced" if inside else "partially_reproduced"
